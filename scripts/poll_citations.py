#!/usr/bin/env python3
"""Fetch deterministic citation counts for data/papers.json from OpenAlex (primary) and Semantic Scholar (optional fallback).

Uses only the Python 3 standard library. Never fabricates counts: unmatched entries get citations=null.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

OPENALEX_BASE = "https://api.openalex.org/works"
S2_BATCH_URL = "https://api.semanticscholar.org/graph/v1/paper/batch"
USER_AGENT = "awesome-agentic-languages/1.0 (mailto:research@example.org)"

LATEX_RE = re.compile(r"\$[^$]*\$")
NON_ALNUM_RE = re.compile(r"[^a-z0-9]+")


def norm_title(title: str) -> str:
    s = LATEX_RE.sub(" ", title)
    s = s.lower().replace("&", " and ")
    s = NON_ALNUM_RE.sub(" ", s).strip()
    return re.sub(r"\s+", " ", s)


def titles_strictly_match(a: str, b: str) -> bool:
    na, nb = norm_title(a), norm_title(b)
    if not na or not nb:
        return False
    if na == nb:
        return True
    # Allow exact match on main title before colon only when sufficiently distinctive (>= 5 words)
    if ":" in a or ":" in b:
        ma = norm_title(a.split(":", 1)[0])
        mb = norm_title(b.split(":", 1)[0])
        if ma and ma == mb and len(ma.split()) >= 5:
            return True
    return False


def http_get_json(url: str, timeout: int = 25) -> Optional[Any]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def http_post_json(url: str, payload: Any, timeout: int = 25) -> Optional[Any]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={
            "User-Agent": USER_AGENT,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def openalex_short_id(raw_id: str) -> str:
    return raw_id.rstrip("/").rsplit("/", 1)[-1]


def make_citation_record(
    count: int,
    source: str,
    source_id: str,
    source_url: str,
    fetched_at: str,
) -> Dict[str, Any]:
    return {
        "count": int(count),
        "source": source,
        "source_id": source_id,
        "source_url": source_url,
        "fetched_at": fetched_at,
    }


def batch_openalex_by_arxiv_doi(
    entries: List[Dict[str, Any]],
    fetched_at: str,
    delay: float,
    timeout: int,
) -> Dict[str, Dict[str, Any]]:
    """Batch up to 50 arXiv DOIs per OpenAlex request."""
    arxiv_items: List[Tuple[str, str]] = []
    for e in entries:
        aid = e.get("arxiv_id")
        if aid:
            base = aid.split("v")[0].strip()
            arxiv_items.append((e["id"], base))

    matched: Dict[str, Dict[str, Any]] = {}
    base_to_entry_id = {base.lower(): eid for eid, base in arxiv_items}

    for i in range(0, len(arxiv_items), 50):
        batch = arxiv_items[i : i + 50]
        doi_filter = "|".join(f"https://doi.org/10.48550/arXiv.{base}" for _, base in batch)
        qs = urllib.parse.urlencode(
            {
                "filter": f"doi:{doi_filter}",
                "per-page": "50",
                "select": "id,doi,title,cited_by_count,publication_year",
            }
        )
        data = http_get_json(f"{OPENALEX_BASE}?{qs}", timeout=timeout)
        if isinstance(data, dict):
            for work in data.get("results") or []:
                doi = (work.get("doi") or "").lower()
                if "10.48550/arxiv." not in doi:
                    continue
                base = doi.split("10.48550/arxiv.", 1)[1].split("v")[0].strip()
                eid = base_to_entry_id.get(base)
                if not eid:
                    continue
                count = work.get("cited_by_count")
                raw_id = work.get("id") or ""
                if count is None or not raw_id:
                    continue
                short_id = openalex_short_id(raw_id)
                rec = make_citation_record(
                    count=int(count),
                    source="openalex",
                    source_id=short_id,
                    source_url=f"https://openalex.org/{short_id}",
                    fetched_at=fetched_at,
                )
                prev = matched.get(eid)
                if prev is None or rec["count"] > prev["count"]:
                    matched[eid] = rec
        if i + 50 < len(arxiv_items):
            time.sleep(delay)
    return matched


def openalex_title_lookup(
    entry: Dict[str, Any],
    fetched_at: str,
    timeout: int,
) -> Optional[Dict[str, Any]]:
    """Strict normalized-title lookup in OpenAlex to recover published venue or non-arXiv works."""
    title = entry.get("title") or ""
    year = int(entry.get("year") or 0)
    clean_q = re.sub(r"\$[^$]*\$", " ", title)
    clean_q = re.sub(r"[^\w\s:-]", " ", clean_q)
    clean_q = re.sub(r"\s+", " ", clean_q).strip()
    if len(clean_q) < 6:
        return None

    qs = urllib.parse.urlencode(
        {
            "search": clean_q,
            "per-page": "5",
            "select": "id,doi,title,cited_by_count,publication_year",
        }
    )
    data = http_get_json(f"{OPENALEX_BASE}?{qs}", timeout=timeout)
    if not isinstance(data, dict):
        return None

    best: Optional[Dict[str, Any]] = None
    for work in data.get("results") or []:
        w_title = work.get("title") or ""
        w_year = work.get("publication_year")
        if not titles_strictly_match(title, w_title):
            continue
        if year and isinstance(w_year, int) and abs(w_year - year) > 2:
            continue
        count = work.get("cited_by_count")
        raw_id = work.get("id") or ""
        if count is None or not raw_id:
            continue
        short_id = openalex_short_id(raw_id)
        rec = make_citation_record(
            count=int(count),
            source="openalex",
            source_id=short_id,
            source_url=f"https://openalex.org/{short_id}",
            fetched_at=fetched_at,
        )
        if best is None or rec["count"] > best["count"]:
            best = rec
    return best


def batch_semantic_scholar_fallback(
    entries: List[Dict[str, Any]],
    fetched_at: str,
    delay: float,
    timeout: int,
) -> Dict[str, Dict[str, Any]]:
    """Optional rate-limited Semantic Scholar batch lookup for unmatched arXiv works."""
    arxiv_items = [
        (e["id"], e["arxiv_id"].split("v")[0].strip())
        for e in entries
        if e.get("arxiv_id")
    ]
    matched: Dict[str, Dict[str, Any]] = {}
    qs = urllib.parse.urlencode({"fields": "citationCount,externalIds,url,title"})

    for i in range(0, len(arxiv_items), 100):
        batch = arxiv_items[i : i + 100]
        ids = [f"ARXIV:{base}" for _, base in batch]
        resp = http_post_json(f"{S2_BATCH_URL}?{qs}", {"ids": ids}, timeout=timeout)
        if not isinstance(resp, list):
            # Rate limited (429) or unreachable; gracefully stop fallback without failing
            break
        for (eid, _), item in zip(batch, resp):
            if not isinstance(item, dict):
                continue
            count = item.get("citationCount")
            pid = item.get("paperId")
            url = item.get("url") or (f"https://www.semanticscholar.org/paper/{pid}" if pid else "")
            if count is None or not pid:
                continue
            matched[eid] = make_citation_record(
                count=int(count),
                source="semantic_scholar",
                source_id=str(pid),
                source_url=str(url),
                fetched_at=fetched_at,
            )
        if i + 100 < len(arxiv_items):
            time.sleep(delay)
    return matched


def main() -> int:
    parser = argparse.ArgumentParser(description="Poll citation counts for data/papers.json via OpenAlex / Semantic Scholar.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--delay", type=float, default=0.2, help="Delay in seconds between API requests")
    parser.add_argument("--timeout", type=int, default=25, help="HTTP timeout in seconds")
    parser.add_argument("--no-s2", action="store_true", help="Skip optional Semantic Scholar fallback")
    parser.add_argument("--dry-run", action="store_true", help="Report counts without writing data/papers.json")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    papers_path = root / "data" / "papers.json"
    doc = json.loads(papers_path.read_text(encoding="utf-8"))
    entries = doc.get("entries", [])

    eligible = [e for e in entries if e.get("kind") == "paper" or e.get("arxiv_id")]
    fetched_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Pass 1: OpenAlex batch lookup by arXiv DOI
    results = batch_openalex_by_arxiv_doi(eligible, fetched_at, args.delay, args.timeout)
    pass1_count = len(results)

    # Pass 2: OpenAlex strict title lookup for:
    # (a) all eligible works not matched in Pass 1 (non-arXiv papers + arXiv works indexed under venue DOI), and
    # (b) pre-2026 arXiv works whose arXiv-DOI record showed 0 citations (often the conference DOI holds the citations).
    title_candidates = [
        e
        for e in eligible
        if (e["id"] not in results)
        or (
            e["id"] in results
            and results[e["id"]]["count"] == 0
            and int(e.get("year") or 2026) <= 2025
        )
    ]
    pass2_new = 0
    pass2_upgraded = 0
    for idx, e in enumerate(title_candidates):
        rec = openalex_title_lookup(e, fetched_at, args.timeout)
        if rec is not None:
            prev = results.get(e["id"])
            if prev is None:
                results[e["id"]] = rec
                pass2_new += 1
            elif rec["count"] > prev["count"]:
                results[e["id"]] = rec
                pass2_upgraded += 1
        if idx + 1 < len(title_candidates):
            time.sleep(min(args.delay, 0.15))

    # Pass 3: Optional Semantic Scholar fallback for remaining unmatched arXiv entries
    s2_new = 0
    if not args.no_s2:
        unmatched_arxiv = [e for e in eligible if e["id"] not in results and e.get("arxiv_id")]
        if unmatched_arxiv:
            s2_hits = batch_semantic_scholar_fallback(unmatched_arxiv, fetched_at, max(args.delay, 0.5), args.timeout)
            for eid, rec in s2_hits.items():
                if eid not in results:
                    results[eid] = rec
                    s2_new += 1

    # Write results back onto entries (never fabricate counts for unmatched works)
    eligible_ids = {e["id"] for e in eligible}
    for e in entries:
        if e["id"] in results:
            e["citations"] = results[e["id"]]
        elif e["id"] in eligible_ids:
            # Preserve previously fetched citation record if an API transiently failed, else null
            if not isinstance(e.get("citations"), dict):
                e["citations"] = None
        else:
            e.pop("citations", None)

    matched_entries = [e for e in eligible if isinstance(e.get("citations"), dict)]
    total_citations = sum(int(e["citations"]["count"]) for e in matched_entries)
    top5 = sorted(matched_entries, key=lambda e: (-int(e["citations"]["count"]), e["title"]))[:5]

    if not args.dry_run:
        papers_path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(
        f"Citation poll complete: {len(matched_entries)}/{len(eligible)} eligible works matched "
        f"(OpenAlex DOI: {pass1_count}, OpenAlex title: +{pass2_new} new / {pass2_upgraded} upgraded, "
        f"Semantic Scholar: +{s2_new}); total citations: {total_citations:,}."
    )
    print("Top 5 most-cited works:")
    for e in top5:
        c = e["citations"]
        print(f"  - {c['count']:,} cites | {e['year']} | {e['title']} ({c['source']}:{c['source_id']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
