#!/usr/bin/env python3
"""Search GitHub for candidate agentic PL repositories not yet in data/catalog.json or data/discovery/seen.json."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Set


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


def search_github(query: str, per_page: int, token: Optional[str], timeout: float = 20.0) -> List[Dict[str, Any]]:
    params = urllib.parse.urlencode({"q": query, "sort": "stars", "order": "desc", "per_page": per_page})
    url = f"https://api.github.com/search/repositories?{params}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-agentic-languages-discover/1.1",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    for attempt in range(3):
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return list(data.get("items", []))
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and attempt < 2:
                retry_after = e.headers.get("Retry-After")
                wait_s = min(65, int(retry_after)) if retry_after else 15 * (attempt + 1)
                time.sleep(wait_s)
                continue
            print(f"[WARN] Search query failed ({e.code}): {query}", file=sys.stderr)
            return []
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if attempt < 2:
                time.sleep(3 * (attempt + 1))
                continue
            print(f"[WARN] Search query error ({e}): {query}", file=sys.stderr)
            return []
    return []


def load_seen_repos(seen_path: Path) -> Set[str]:
    if not seen_path.exists():
        return set()
    doc = json.loads(seen_path.read_text(encoding="utf-8"))
    seen: Set[str] = set()
    for bucket in ("excluded", "longtail"):
        for slug in doc.get(bucket, []):
            if isinstance(slug, str) and slug.strip():
                seen.add(slug.strip().lower())
    return seen


def main() -> int:
    parser = argparse.ArgumentParser(description="Discover candidate GitHub repos not yet in catalog.json or seen.json.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--per-query", type=int, default=15, help="Results per query (max 100)")
    parser.add_argument("--max-queries", type=int, default=0, help="Limit number of queries run (0 = all)")
    parser.add_argument("--min-stars", type=int, default=5, help="Minimum stars filter")
    parser.add_argument("--delay", type=float, default=2.2, help="Seconds between search API calls")
    parser.add_argument("--limit", type=int, default=40, help="Maximum candidates to print")
    parser.add_argument("--include-seen", action="store_true", help="Do not filter out data/discovery/seen.json slugs")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Output JSON instead of text table")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    catalog = json.loads((root / "data" / "catalog.json").read_text(encoding="utf-8"))
    queries_doc = json.loads((root / "data" / "discovery-queries.json").read_text(encoding="utf-8"))

    known_repos: Set[str] = {
        e["repo"].lower() for e in catalog.get("entries", []) if e.get("repo")
    }
    seen_repos: Set[str] = set() if args.include_seen else load_seen_repos(root / "data" / "discovery" / "seen.json")

    token = get_github_token()
    if not token:
        print("[WARN] No GITHUB_TOKEN or `gh auth token`; GitHub Search API rate limit is 10 req/min.", file=sys.stderr)

    candidates: Dict[str, Dict[str, Any]] = {}
    queries = queries_doc.get("queries", [])
    if args.max_queries > 0:
        queries = queries[: args.max_queries]

    for idx, q_obj in enumerate(queries):
        q = q_obj["query"] if isinstance(q_obj, dict) else str(q_obj)
        label = q_obj.get("name", q) if isinstance(q_obj, dict) else q
        if idx > 0:
            time.sleep(args.delay)
        items = search_github(q, args.per_query, token)
        for item in items:
            full_name = item.get("full_name", "")
            if not full_name:
                continue
            key = full_name.lower()
            if key in known_repos or key in seen_repos or item.get("archived"):
                continue
            stars = int(item.get("stargazers_count", 0))
            if stars < args.min_stars:
                continue
            if key not in candidates:
                candidates[key] = {
                    "repo": full_name,
                    "url": item.get("html_url"),
                    "stars": stars,
                    "pushed_at": item.get("pushed_at"),
                    "language": item.get("language"),
                    "description": (item.get("description") or "").strip(),
                    "matched_queries": [label],
                }
            else:
                if label not in candidates[key]["matched_queries"]:
                    candidates[key]["matched_queries"].append(label)

    ranked = sorted(candidates.values(), key=lambda x: (-x["stars"], x["repo"].lower()))[: args.limit]

    if args.as_json:
        print(
            json.dumps(
                {
                    "queries_run": len(queries),
                    "catalog_repos": len(known_repos),
                    "seen_skipped": len(seen_repos),
                    "candidates_count": len(ranked),
                    "candidates": ranked,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return 0

    print(
        f"Ran {len(queries)} queries (skipping {len(known_repos)} cataloged + {len(seen_repos)} seen repos); "
        f"found {len(candidates)} unique uncataloged candidates (showing top {len(ranked)}):\n"
    )
    for c in ranked:
        desc = c["description"][:110] + ("..." if len(c["description"]) > 110 else "")
        qs = ", ".join(c["matched_queries"])
        print(f"- {c['repo']} ({c['stars']} stars, {c['language'] or 'n/a'}) [{qs}]")
        print(f"  {c['url']} | {desc}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
