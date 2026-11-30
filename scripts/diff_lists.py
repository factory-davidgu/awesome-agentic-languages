#!/usr/bin/env python3
"""Report-only diff of curated external awesome lists against data/catalog.json, data/papers.json, and data/discovery/seen.json.

Uses only the Python 3 standard library. Reads list definitions from
data/discovery/related-lists.json, fetches each repository's README (and any
configured extra_paths such as aallan/agentlanguages's src/content/languages)
via the GitHub API, extracts github.com/owner/repo links and arXiv IDs, and
reports entries not yet covered by the catalog, bibliography, or seen.json.
"""

from __future__ import annotations

import argparse
import base64
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

GH_REPO_RE = re.compile(
    r"https?://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?(?=[/\s#?)\]>\"',;]|$)"
)
FRONTMATTER_REPO_RE = re.compile(
    r"(?m)^\s*repo:\s*[\"']?([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)[\"']?\s*$"
)
ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf|html)/([0-9]{4}\.[0-9]{4,5})(?:v[0-9]+)?")

IGNORED_OWNERS = {
    "topics", "search", "explore", "marketplace", "sponsors", "orgs", "users",
    "settings", "features", "pricing", "about", "security", "site", "login",
    "join", "new", "apps", "collections", "events", "trending", "notifications",
    "pulls", "issues", "codespaces", "actions", "badges", "sindresorhus",
}
IGNORED_REPOS = {
    "awesome", "awesome-list", "badges",
}


def resolve_github_token() -> Optional[str]:
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        return tok.strip()
    try:
        out = subprocess.check_output(["gh", "auth", "token"], stderr=subprocess.DEVNULL, text=True)
        return out.strip() or None
    except Exception:
        return None


def gh_api_json(path: str, token: Optional[str], timeout: int = 20) -> Optional[Any]:
    url = f"https://api.github.com/{path.lstrip('/')}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-agentic-languages/diff_lists",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def fetch_raw_url(url: str, token: Optional[str], timeout: int = 20) -> str:
    headers = {"User-Agent": "awesome-agentic-languages/diff_lists"}
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError):
        return ""


def extract_links_from_text(text: str, self_repo: str) -> Tuple[Set[str], Set[str]]:
    repos: Set[str] = set()
    self_lower = self_repo.lower()
    for m in GH_REPO_RE.finditer(text):
        slug = m.group(1).rstrip(".")
        parts = slug.split("/")
        if len(parts) != 2:
            continue
        owner, name = parts[0].lower(), parts[1].lower()
        if owner in IGNORED_OWNERS or name in IGNORED_REPOS:
            continue
        if slug.lower() == self_lower:
            continue
        repos.add(slug)
    for m in FRONTMATTER_REPO_RE.finditer(text):
        slug = m.group(1).rstrip(".")
        if slug.lower() != self_lower:
            repos.add(slug)
    arxiv_ids = {m.group(1) for m in ARXIV_RE.finditer(text)}
    return repos, arxiv_ids


def fetch_list_content(entry: Dict[str, Any], token: Optional[str], timeout: int) -> Tuple[str, Set[str], Set[str], Optional[str]]:
    slug = entry["repo"]
    readme = gh_api_json(f"repos/{slug}/readme", token, timeout=timeout)
    if not isinstance(readme, dict):
        return slug, set(), set(), "failed to fetch README"
    chunks: List[str] = []
    if readme.get("content") and readme.get("encoding") == "base64":
        try:
            chunks.append(base64.b64decode(readme["content"]).decode("utf-8", errors="replace"))
        except Exception:
            pass
    elif readme.get("download_url"):
        chunks.append(fetch_raw_url(readme["download_url"], token, timeout=timeout))

    for extra in entry.get("extra_paths") or []:
        listing = gh_api_json(f"repos/{slug}/contents/{extra.lstrip('/')}", token, timeout=timeout)
        if isinstance(listing, list):
            for item in listing:
                if isinstance(item, dict) and item.get("type") == "file" and item.get("download_url"):
                    chunks.append(fetch_raw_url(item["download_url"], token, timeout=timeout))

    repos, arxiv_ids = extract_links_from_text("\n".join(chunks), slug)
    return slug, repos, arxiv_ids, None


def main() -> int:
    parser = argparse.ArgumentParser(description="Report-only diff of related awesome lists against catalog and papers.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--role", choices=["related", "discovery", "all"], default="related",
                        help="Which lists from related-lists.json to diff (default: related)")
    parser.add_argument("--repo", help="Diff a single owner/repo slug from related-lists.json")
    parser.add_argument("--limit", type=int, default=20, help="Max uncovered repos/arXiv IDs to print per list")
    parser.add_argument("--workers", type=int, default=6, help="Concurrent fetch workers")
    parser.add_argument("--timeout", type=int, default=20, help="HTTP request timeout in seconds")
    parser.add_argument("--json", action="store_true", help="Emit JSON report instead of plain text")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    lists_doc = json.loads((root / "data" / "discovery" / "related-lists.json").read_text(encoding="utf-8"))
    catalog_doc = json.loads((root / "data" / "catalog.json").read_text(encoding="utf-8"))
    papers_doc = json.loads((root / "data" / "papers.json").read_text(encoding="utf-8"))
    seen_doc = json.loads((root / "data" / "discovery" / "seen.json").read_text(encoding="utf-8"))

    covered_repos: Set[str] = {
        (e.get("repo") or "").lower()
        for e in catalog_doc.get("entries", [])
        if e.get("repo")
    }
    seen_repos: Set[str] = {
        s.lower() for s in (seen_doc.get("excluded", []) + seen_doc.get("longtail", []))
    }
    covered_arxiv: Set[str] = {
        p["arxiv_id"].split("v")[0]
        for p in papers_doc.get("entries", [])
        if p.get("arxiv_id")
    }

    target_lists = lists_doc.get("lists", [])
    if args.repo:
        target_lists = [x for x in target_lists if x["repo"].lower() == args.repo.lower()]
    elif args.role != "all":
        target_lists = [x for x in target_lists if x.get("role") == args.role]

    token = resolve_github_token()
    results: List[Dict[str, Any]] = []
    agg_repos: Dict[str, List[str]] = {}
    agg_arxiv: Dict[str, List[str]] = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(fetch_list_content, item, token, args.timeout) for item in target_lists]
        for item, fut in zip(target_lists, futs):
            slug, repos, arxiv_ids, err = fut.result()
            new_repos = sorted(r for r in repos if r.lower() not in covered_repos and r.lower() not in seen_repos)
            in_cat_repos = sum(1 for r in repos if r.lower() in covered_repos)
            in_seen_repos = sum(1 for r in repos if r.lower() in seen_repos and r.lower() not in covered_repos)
            new_arxiv = sorted(a for a in arxiv_ids if a not in covered_arxiv)
            in_pap_arxiv = sum(1 for a in arxiv_ids if a in covered_arxiv)

            for r in new_repos:
                agg_repos.setdefault(r.lower(), []).append(slug)
            for a in new_arxiv:
                agg_arxiv.setdefault(a, []).append(slug)

            results.append({
                "repo": slug,
                "role": item.get("role"),
                "error": err,
                "total_repos": len(repos),
                "cataloged_repos": in_cat_repos,
                "seen_repos": in_seen_repos,
                "uncovered_repos": new_repos,
                "total_arxiv": len(arxiv_ids),
                "cataloged_arxiv": in_pap_arxiv,
                "uncovered_arxiv": new_arxiv,
            })

    if args.json:
        print(json.dumps({
            "role": args.role,
            "lists_checked": len(results),
            "unique_uncovered_repos": len(agg_repos),
            "unique_uncovered_arxiv": len(agg_arxiv),
            "results": results,
        }, indent=2))
        return 0

    print(
        f"Related Lists Diff (role={args.role}, lists={len(results)}, "
        f"unique uncovered repos={len(agg_repos)}, unique uncovered arXiv={len(agg_arxiv)}):"
    )
    for r in results:
        if r["error"]:
            print(f"\n- {r['repo']} [{r['role']}]: ERROR ({r['error']})")
            continue
        print(
            f"\n- {r['repo']} [{r['role']}]: "
            f"repos {r['cataloged_repos']}/{r['total_repos']} cataloged (+{r['seen_repos']} seen, {len(r['uncovered_repos'])} new); "
            f"arXiv {r['cataloged_arxiv']}/{r['total_arxiv']} cataloged ({len(r['uncovered_arxiv'])} new)"
        )
        if r["uncovered_repos"]:
            shown = r["uncovered_repos"][: args.limit]
            more = len(r["uncovered_repos"]) - len(shown)
            suffix = f" (+{more} more)" if more > 0 else ""
            print(f"    new repos: {', '.join(shown)}{suffix}")
        if r["uncovered_arxiv"]:
            shown = r["uncovered_arxiv"][: args.limit]
            more = len(r["uncovered_arxiv"]) - len(shown)
            suffix = f" (+{more} more)" if more > 0 else ""
            print(f"    new arXiv: {', '.join(shown)}{suffix}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
