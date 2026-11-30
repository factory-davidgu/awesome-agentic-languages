#!/usr/bin/env python3
"""Poll live GitHub API metrics for data/catalog.json and write a dated snapshot."""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

GITHUB_URL_RE = re.compile(r"^https?://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?/?$", re.IGNORECASE)


def get_github_token() -> Optional[str]:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and token.strip():
        return token.strip()
    try:
        proc = subprocess.run(
            ["gh", "auth", "token"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip()
    except (FileNotFoundError, subprocess.SubprocessError):
        pass
    return None


def fetch_repo(repo: str, token: Optional[str], timeout: float = 20.0) -> Tuple[Optional[Dict[str, Any]], int, str]:
    url = f"https://api.github.com/repos/{repo}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-agentic-languages-poller/1.1",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    for attempt in range(3):
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                remaining = resp.headers.get("X-RateLimit-Remaining")
                reset = resp.headers.get("X-RateLimit-Reset")
                data = json.loads(resp.read().decode("utf-8"))
                if remaining is not None and int(remaining) <= 5 and reset:
                    sleep_s = max(1, min(60, int(reset) - int(time.time()) + 1))
                    time.sleep(sleep_s)
                return data, getattr(resp, "status", 200), "OK"
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                retry_after = e.headers.get("Retry-After")
                reset = e.headers.get("X-RateLimit-Reset")
                if retry_after:
                    wait_s = min(60, int(retry_after))
                elif reset:
                    wait_s = max(2, min(60, int(reset) - int(time.time()) + 1))
                else:
                    wait_s = 2 * (attempt + 1)
                if attempt < 2:
                    time.sleep(wait_s)
                    continue
                return None, e.code, f"Rate limited (HTTP {e.code})"
            if e.code == 404:
                return None, 404, "Not Found (HTTP 404)"
            if e.code >= 500 and attempt < 2:
                time.sleep(2 * (attempt + 1))
                continue
            return None, e.code, f"HTTP {e.code}"
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if attempt < 2:
                time.sleep(1.5 * (attempt + 1))
                continue
            return None, 0, str(e)
    return None, 0, "Exhausted retries"


def main() -> int:
    parser = argparse.ArgumentParser(description="Poll live GitHub metrics for catalog.json.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--dry-run", action="store_true", help="Fetch metrics without writing files")
    parser.add_argument("--update-renames", action="store_true", help="Update repo and GitHub url fields when GitHub reports a rename/redirect")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent GitHub API workers (default: 8)")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    catalog_path = root / "data" / "catalog.json"
    snapshots_dir = root / "data" / "snapshots"

    token = get_github_token()
    if not token:
        print("[WARN] No GITHUB_TOKEN or `gh auth token` found; unauthenticated API rate limit is 60 req/hr.", file=sys.stderr)

    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    today_str = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    entries = catalog.get("entries", [])
    repo_entries = [(i, e) for i, e in enumerate(entries) if e.get("repo")]
    polled = len(repo_entries)
    updated = 0
    redirects: List[str] = []
    case_renames: List[str] = []
    archived_flips: List[str] = []
    archived_all: List[str] = []
    not_found: List[str] = []
    errors: List[str] = []
    snapshot: Dict[str, Dict[str, Any]] = {}

    workers = max(1, min(args.workers, 16))
    results: Dict[int, Tuple[Optional[Dict[str, Any]], int, str]] = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {pool.submit(fetch_repo, e["repo"], token): i for i, e in repo_entries}
        for fut in concurrent.futures.as_completed(futs):
            idx = futs[fut]
            results[idx] = fut.result()

    for idx, entry in repo_entries:
        repo = entry["repo"]
        data, code, msg = results[idx]
        if data is None:
            if code == 404:
                not_found.append(f"{entry['id']} ({repo})")
            else:
                errors.append(f"{entry['id']} ({repo}): {msg}")
            continue

        canonical_full_name = data.get("full_name", repo)
        canonical_html_url = data.get("html_url") or f"https://github.com/{canonical_full_name}"
        if canonical_full_name.lower() != repo.lower():
            redirects.append(f"{entry['id']}: {repo} -> {canonical_full_name}")
            if args.update_renames:
                entry["repo"] = canonical_full_name
                if GITHUB_URL_RE.match(entry.get("url", "")):
                    entry["url"] = canonical_html_url
        elif canonical_full_name != repo:
            case_renames.append(f"{entry['id']}: {repo} -> {canonical_full_name} (case change)")
            if args.update_renames:
                entry["repo"] = canonical_full_name
                if GITHUB_URL_RE.match(entry.get("url", "")):
                    entry["url"] = canonical_html_url

        # Also check if entry.url is a GitHub repo URL whose slug differs from canonical_full_name
        url_m = GITHUB_URL_RE.match(entry.get("url", ""))
        if url_m and url_m.group(1).lower() != canonical_full_name.lower():
            redirects.append(f"{entry['id']} (url mismatch): {url_m.group(1)} -> {canonical_full_name}")
            if args.update_renames:
                entry["url"] = canonical_html_url

        prev_metrics = entry.get("metrics") or {}
        prev_archived = prev_metrics.get("archived")
        is_archived = bool(data.get("archived", False))
        if is_archived:
            archived_all.append(f"{entry['id']} ({canonical_full_name})")
        if (prev_archived is not None and prev_archived != is_archived) or (
            is_archived and entry.get("status") != "archived"
        ):
            archived_flips.append(
                f"{entry['id']} ({canonical_full_name}): archived={is_archived} (status={entry.get('status')})"
            )

        metrics = {
            "stars": int(data.get("stargazers_count", 0)),
            "forks": int(data.get("forks_count", 0)),
            "open_issues": int(data.get("open_issues_count", 0)),
            "pushed_at": data.get("pushed_at"),
            "archived": is_archived,
            "fetched_at": now_iso,
        }
        entry["metrics"] = metrics
        updated += 1

        snapshot[entry["id"]] = {
            "repo": canonical_full_name,
            "stars": metrics["stars"],
            "forks": metrics["forks"],
            "open_issues": metrics["open_issues"],
            "pushed_at": metrics["pushed_at"],
            "archived": metrics["archived"],
        }

    catalog["generated_at"] = now_iso

    if not args.dry_run:
        catalog_path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        snapshots_dir.mkdir(parents=True, exist_ok=True)
        snap_path = snapshots_dir / f"{today_str}.json"
        snap_doc = {
            "date": today_str,
            "fetched_at": now_iso,
            "entries_count": len(snapshot),
            "metrics": snapshot,
        }
        snap_path.write_text(json.dumps(snap_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(
        f"Polled {polled} GitHub repos: {updated} updated, {len(redirects)} redirects/renames "
        f"(+{len(case_renames)} case-only), {len(archived_all)} archived ({len(archived_flips)} status/flip notes), "
        f"{len(not_found)} 404s, {len(errors)} errors."
    )
    if redirects:
        print("\nRedirects / renames:")
        for r in redirects:
            print(f"  [REDIRECT] {r}")
    if case_renames:
        print("\nCase-only renames:")
        for r in case_renames:
            print(f"  [CASE] {r}")
    if archived_all:
        print("\nArchived repositories:")
        for a in archived_all:
            print(f"  [ARCHIVED] {a}")
    if archived_flips:
        print("\nArchived flips / status mismatches:")
        for f in archived_flips:
            print(f"  [ARCHIVED_NOTE] {f}")
    if not_found:
        print("\n404 Not Found:")
        for n in not_found:
            print(f"  [404] {n}")
    if errors:
        print("\nOther errors:")
        for e in errors:
            print(f"  [ERROR] {e}")

    return 1 if (not_found or errors) else 0


if __name__ == "__main__":
    sys.exit(main())
