#!/usr/bin/env python3
"""Report-only arXiv polling script using data/arxiv-queries.json.

Queries the public arXiv Atom API with polite rate limiting (~3 seconds between
requests), deduplicates results by base arXiv ID, filters out papers already
tracked in data/papers.json, and prints new candidate papers for human review.
Never auto-adds entries to data/papers.json.
"""

from __future__ import annotations

import argparse
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

ATOM_NS = "{http://www.w3.org/2005/Atom}"
ARXIV_NS = "{http://arxiv.org/schemas/atom}"
ARXIV_ID_RE = re.compile(r"(\d{4}\.\d{4,5})(?:v\d+)?$")
USER_AGENT = "awesome-agentic-languages-poller/1.0 (+https://github.com/factory-davidgu/awesome-agentic-languages)"


def base_arxiv_id(raw: str) -> Optional[str]:
    m = ARXIV_ID_RE.search(raw.strip())
    return m.group(1) if m else None


def fetch_atom_feed(endpoint: str, query: str, max_results: int, sort_by: str, timeout: float = 30.0) -> bytes:
    params = urllib.parse.urlencode(
        {
            "search_query": query,
            "start": 0,
            "max_results": max_results,
            "sortBy": sort_by,
            "sortOrder": "descending",
        }
    )
    url = f"{endpoint}?{params}"
    ctx = ssl.create_default_context()
    headers = {"User-Agent": USER_AGENT, "Accept": "application/atom+xml,application/xml"}

    last_err: Optional[Exception] = None
    for attempt in range(3):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(4.0 * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            last_err = e
            time.sleep(3.0 * (attempt + 1))
    raise RuntimeError(f"arXiv API request failed after retries: {last_err}")


def parse_atom_entries(xml_bytes: bytes) -> List[Dict[str, Any]]:
    root = ET.fromstring(xml_bytes)
    results: List[Dict[str, Any]] = []
    for entry in root.findall(f"{ATOM_NS}entry"):
        raw_id = (entry.findtext(f"{ATOM_NS}id") or "").strip()
        aid = base_arxiv_id(raw_id)
        if not aid:
            continue
        title = re.sub(r"\s+", " ", (entry.findtext(f"{ATOM_NS}title") or "").strip())
        published = (entry.findtext(f"{ATOM_NS}published") or "").strip()[:10]
        authors = [
            re.sub(r"\s+", " ", (a.findtext(f"{ATOM_NS}name") or "").strip())
            for a in entry.findall(f"{ATOM_NS}author")
            if (a.findtext(f"{ATOM_NS}name") or "").strip()
        ]
        pcat_el = entry.find(f"{ARXIV_NS}primary_category")
        primary_category = pcat_el.attrib.get("term", "") if pcat_el is not None else ""
        if not primary_category:
            cat_el = entry.find(f"{ATOM_NS}category")
            primary_category = cat_el.attrib.get("term", "") if cat_el is not None else ""
        summary = re.sub(r"\s+", " ", (entry.findtext(f"{ATOM_NS}summary") or "").strip())
        results.append(
            {
                "arxiv_id": aid,
                "title": title,
                "authors": authors,
                "submitted": published,
                "primary_category": primary_category,
                "url": f"https://arxiv.org/abs/{aid}",
                "abstract_preview": summary[:220] + ("..." if len(summary) > 220 else ""),
            }
        )
    return results


def load_known_arxiv_ids(papers_path: Path) -> Set[str]:
    doc = json.loads(papers_path.read_text(encoding="utf-8"))
    known: Set[str] = set()
    for e in doc.get("entries", []):
        aid = e.get("arxiv_id")
        if isinstance(aid, str) and aid.strip():
            known.add(aid.split("v")[0])
    return known


def main() -> int:
    parser = argparse.ArgumentParser(description="Poll arXiv for uncataloged candidate papers (report-only).")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--per-query", type=int, default=10, help="Max results per arXiv query (default: 10)")
    parser.add_argument("--max-queries", type=int, default=0, help="Limit number of queries run (0 = all)")
    parser.add_argument("--limit", type=int, default=30, help="Max uncataloged candidates to display (default: 30)")
    parser.add_argument("--delay", type=float, default=3.2, help="Delay in seconds between arXiv requests (default: 3.2)")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    queries_doc = json.loads((root / "data" / "arxiv-queries.json").read_text(encoding="utf-8"))
    known_ids = load_known_arxiv_ids(root / "data" / "papers.json")

    endpoint = queries_doc.get("api_endpoint", "https://export.arxiv.org/api/query")
    delay = max(args.delay, float(queries_doc.get("rate_limit_seconds", 3.0)))
    queries = queries_doc.get("queries", [])
    if args.max_queries > 0:
        queries = queries[: args.max_queries]

    candidates: Dict[str, Dict[str, Any]] = {}
    errors: List[Tuple[str, str]] = []

    for idx, q in enumerate(queries):
        qid = q.get("id") or f"query-{idx}"
        poll_q = q.get("poll_query") or q.get("search_query")
        if not poll_q:
            continue
        sort_by = q.get("sortBy", "submittedDate")
        max_res = min(args.per_query, int(q.get("max_results", args.per_query)))
        if idx > 0:
            time.sleep(delay)
        try:
            xml_bytes = fetch_atom_feed(endpoint, poll_q, max_res, sort_by)
            items = parse_atom_entries(xml_bytes)
        except Exception as e:
            errors.append((qid, str(e)))
            continue

        for item in items:
            aid = item["arxiv_id"]
            if aid in known_ids:
                continue
            if aid not in candidates:
                item["matched_queries"] = [qid]
                candidates[aid] = item
            else:
                if qid not in candidates[aid]["matched_queries"]:
                    candidates[aid]["matched_queries"].append(qid)

    ranked = sorted(
        candidates.values(),
        key=lambda x: (len(x["matched_queries"]), x.get("submitted", ""), x["arxiv_id"]),
        reverse=True,
    )
    shown = ranked[: args.limit]

    if args.as_json:
        print(
            json.dumps(
                {
                    "queries_run": len(queries),
                    "known_arxiv_papers": len(known_ids),
                    "total_candidates": len(ranked),
                    "errors": errors,
                    "candidates": shown,
                },
                indent=2,
            )
        )
        return 0

    print(
        f"Ran {len(queries)} arXiv queries against {len(known_ids)} cataloged arXiv papers; "
        f"found {len(ranked)} uncataloged candidates (showing top {len(shown)}):"
    )
    if errors:
        print(f"Query errors ({len(errors)}):")
        for qid, msg in errors:
            print(f"  [WARN] {qid}: {msg}")
    print()
    for c in shown:
        qlist = ", ".join(c["matched_queries"])
        authors_str = ", ".join(c["authors"][:3]) + (" et al." if len(c["authors"]) > 3 else "")
        print(f"- arXiv:{c['arxiv_id']} ({c['submitted']}, {c['primary_category']}) [{qlist}]")
        print(f"  {c['title']} - {authors_str}")
        print(f"  {c['url']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
