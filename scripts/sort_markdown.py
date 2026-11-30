#!/usr/bin/env python3
"""Deterministically sort project listings in README.md, docs/watchlist.md, and docs/comparison-matrix.md.

Sort policy (all project sections except Classical AOP Lineage, which stays chronological):
  Bucket 0 (active-30d): not archived/superseded and days_since_push <= 30 -> stars desc, pushed_at desc, name A-Z
  Bucket 1 (active-90d): not archived/superseded and 31 <= days_since_push <= 90 -> stars desc, pushed_at desc, name A-Z
  Bucket 2 (active-1y):  not archived/superseded and 91 <= days_since_push <= 365 -> stars desc, pushed_at desc, name A-Z
  Bucket 3 (no-repo):    active/research entries without a GitHub repo -> year desc, hn_max_points desc, name A-Z
  Bucket 4 (stale):      not archived/superseded and days_since_push > 365 -> stars desc, pushed_at desc, name A-Z
  Bucket 5 (archived):   archived === true or status in ("archived", "superseded") -> stars desc, name A-Z

Reuses shared reference-date and activity-band helpers from scripts/build_site.py so ordering matches
site/data/explorer.json identically.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import urllib.parse
from datetime import date, datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_site import compute_activity, compute_reference_timestamp, load_snapshots

BULLET_RE = re.compile(r"^\s*-\s+\[([^\]]+)\]\((https?://[^)\s]+)\)")
TABLE_ROW_RE = re.compile(r"^\|\s*\[([^\]]+)\]\((https?://[^)\s]+)\)")

README_SORTED_HEADINGS = {
    "Token-Efficient, AST-First & AI-First General-Purpose Languages",
    "Formally Verifiable & Contract-First Agent Languages",
    "Capability, Effect, Information-Flow & Sandboxed Agent Languages",
    "LLM-Integrated & Semantic-Typed Programming Languages",
    "Agentic Workflow & Multi-Agent DSLs",
    "Constrained Decoding & Grammar-Guided Generation",
    "Verification Backends & Ecosystems",
    "PL Design Inspirations",
    "Adjacent Programming Models",
}

README_SKIP_H2 = {
    "Contents",
    "arXiv Papers",
    "Core Research Papers (Highlights)",
    "Influential Essays, Manifestos & Meta-Indexes",
    "Classical Agent-Oriented Programming (AOP) Lineage",
    "Related Lists",
    "Contributing",
    "License",
}

BAND_TO_BUCKET = {
    "active-30d": 0,
    "active-90d": 1,
    "active-1y": 2,
    "no-repo": 3,
    "stale": 4,
    "archived": 5,
}


def norm_url(url: str) -> str:
    p = urllib.parse.urlsplit(url.strip())
    path = p.path.rstrip("/") or "/"
    return urllib.parse.urlunsplit((p.scheme.lower(), p.netloc.lower(), path, p.query, ""))


def parse_pushed_epoch(pushed_at: Optional[str]) -> int:
    if not pushed_at or not isinstance(pushed_at, str):
        return 0
    s = pushed_at.strip()
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
        return int(dt.timestamp())
    except ValueError:
        try:
            d = date.fromisoformat(s[:10])
            return int(datetime(d.year, d.month, d.day).timestamp())
        except ValueError:
            return 0


def entry_sort_key(entry: Dict[str, Any], ref_date: date) -> Tuple[Any, ...]:
    m = entry.get("metrics") or {}
    hn = entry.get("hn") or {}
    stars = m.get("stars") if isinstance(m.get("stars"), int) and not isinstance(m.get("stars"), bool) else -1
    pushed_at = m.get("pushed_at") if isinstance(m.get("pushed_at"), str) else None
    pushed_epoch = parse_pushed_epoch(pushed_at)
    is_archived = bool(m.get("archived")) or entry.get("status") in ("archived", "superseded")

    _, band = compute_activity(entry.get("repo"), pushed_at, is_archived, ref_date)
    bucket = BAND_TO_BUCKET[band]
    name_key = str(entry.get("name", "")).casefold()
    id_key = str(entry.get("id", ""))

    if bucket == 3:  # no-repo: year desc, hn_max_points desc, name A-Z
        year = int(entry.get("year") or 0)
        hn_pts = int(hn.get("max_points") or 0)
        return (bucket, -year, -hn_pts, name_key, id_key)
    if bucket == 5:  # archived / superseded: stars desc, name A-Z
        return (bucket, -stars, 0, name_key, id_key)
    # active-30d, active-90d, active-1y, stale: stars desc, pushed_at desc, name A-Z
    return (bucket, -stars, -pushed_epoch, name_key, id_key)


def build_lookup(root: Path) -> Tuple[Dict[str, Dict[str, Any]], Dict[str, Dict[str, Any]], date]:
    catalog_doc = json.loads((root / "data" / "catalog.json").read_text(encoding="utf-8"))
    papers_doc = json.loads((root / "data" / "papers.json").read_text(encoding="utf-8"))
    snapshot_dates, _ = load_snapshots(root / "data" / "snapshots")
    ref_date, _ = compute_reference_timestamp(catalog_doc, papers_doc, snapshot_dates)

    by_url: Dict[str, Dict[str, Any]] = {}
    by_name: Dict[str, Dict[str, Any]] = {}
    for e in catalog_doc.get("entries", []):
        by_url[norm_url(e["url"])] = e
        by_name[str(e["name"]).casefold()] = e
    return by_url, by_name, ref_date


def resolve_entry(
    label: str,
    url: str,
    by_url: Dict[str, Dict[str, Any]],
    by_name: Dict[str, Dict[str, Any]],
    ctx: str,
) -> Dict[str, Any]:
    nu = norm_url(url)
    if nu in by_url:
        return by_url[nu]
    nk = label.strip().casefold()
    if nk in by_name:
        return by_name[nk]
    raise KeyError(f"{ctx}: could not match entry '{label}' ({url}) in data/catalog.json")


def sort_run(
    lines: List[str],
    regex: re.Pattern[str],
    by_url: Dict[str, Dict[str, Any]],
    by_name: Dict[str, Dict[str, Any]],
    ref_date: date,
    ctx: str,
) -> List[str]:
    keyed: List[Tuple[Tuple[Any, ...], str]] = []
    for line in lines:
        m = regex.match(line)
        if not m:
            raise ValueError(f"{ctx}: unexpected non-matching line in run: {line!r}")
        entry = resolve_entry(m.group(1), m.group(2), by_url, by_name, ctx)
        keyed.append((entry_sort_key(entry, ref_date), line))
    keyed.sort(key=lambda pair: pair[0])
    return [line for _, line in keyed]


def sort_readme(text: str, by_url: Dict[str, Dict[str, Any]], by_name: Dict[str, Dict[str, Any]], ref_date: date) -> str:
    lines = text.splitlines(keepends=True)
    out: List[str] = []
    in_fence = False
    current_h2 = ""
    sorting_section = False
    run: List[str] = []

    def flush() -> None:
        nonlocal run
        if run:
            out.extend(sort_run(run, BULLET_RE, by_url, by_name, ref_date, f"README.md ({current_h2})"))
            run = []

    for line in lines:
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            flush()
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        if line.startswith("## "):
            flush()
            current_h2 = line[3:].strip()
            sorting_section = current_h2 in README_SORTED_HEADINGS and current_h2 not in README_SKIP_H2
            out.append(line)
            continue
        if line.startswith("### "):
            flush()
            h3 = line[4:].strip()
            if current_h2 in README_SKIP_H2:
                sorting_section = False
            elif h3 in README_SORTED_HEADINGS:
                sorting_section = True
            out.append(line)
            continue
        if sorting_section and BULLET_RE.match(line):
            run.append(line)
        else:
            flush()
            out.append(line)
    flush()
    return "".join(out)


def sort_watchlist(text: str, by_url: Dict[str, Dict[str, Any]], by_name: Dict[str, Dict[str, Any]], ref_date: date) -> str:
    lines = text.splitlines(keepends=True)
    out: List[str] = []
    in_fence = False
    current_h2 = ""
    sorting_section = False
    run: List[str] = []

    def flush() -> None:
        nonlocal run
        if run:
            out.extend(sort_run(run, BULLET_RE, by_url, by_name, ref_date, f"docs/watchlist.md ({current_h2})"))
            run = []

    for line in lines:
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            flush()
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        if line.startswith("## "):
            flush()
            current_h2 = line[3:].strip()
            sorting_section = (
                current_h2 != "Coverage Summary"
                and not current_h2.startswith("Classical Agent-Oriented Programming (AOP) Lineage")
            )
            out.append(line)
            continue
        if sorting_section and BULLET_RE.match(line):
            run.append(line)
        else:
            flush()
            out.append(line)
    flush()
    return "".join(out)


def sort_comparison_matrix(
    text: str,
    by_url: Dict[str, Dict[str, Any]],
    by_name: Dict[str, Dict[str, Any]],
    ref_date: date,
) -> str:
    lines = text.splitlines(keepends=True)
    out: List[str] = []
    in_fence = False
    current_h2 = ""
    in_table_section = False
    run: List[str] = []

    def flush() -> None:
        nonlocal run
        if run:
            out.extend(sort_run(run, TABLE_ROW_RE, by_url, by_name, ref_date, f"docs/comparison-matrix.md ({current_h2})"))
            run = []

    for line in lines:
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            flush()
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        if line.startswith("## "):
            flush()
            current_h2 = line[3:].strip()
            in_table_section = current_h2.startswith("Table ")
            out.append(line)
            continue
        if in_table_section and TABLE_ROW_RE.match(line):
            run.append(line)
        else:
            flush()
            out.append(line)
    flush()
    return "".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deterministically sort README.md, docs/watchlist.md, and docs/comparison-matrix.md by activity band then stars."
    )
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--check", action="store_true", help="Check ordering without modifying files; exit non-zero if out of order")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    by_url, by_name, ref_date = build_lookup(root)

    targets = [
        (root / "README.md", sort_readme),
        (root / "docs" / "watchlist.md", sort_watchlist),
        (root / "docs" / "comparison-matrix.md", sort_comparison_matrix),
    ]

    dirty: List[Path] = []
    for path, sorter in targets:
        original = path.read_text(encoding="utf-8")
        updated = sorter(original, by_url, by_name, ref_date)
        if updated != original:
            dirty.append(path)
            if args.check:
                rel = path.relative_to(root)
                print(f"[OUT OF ORDER] {rel}")
                diff = list(
                    difflib.unified_diff(
                        original.splitlines(),
                        updated.splitlines(),
                        fromfile=f"a/{rel}",
                        tofile=f"b/{rel}",
                        lineterm="",
                        n=1,
                    )
                )
                for dline in diff[:40]:
                    print(f"  {dline}")
                if len(diff) > 40:
                    print(f"  ... ({len(diff) - 40} more diff lines)")
            else:
                path.write_text(updated, encoding="utf-8")
                print(f"Sorted {path.relative_to(root)} (ref_date={ref_date.isoformat()})")
        else:
            print(f"Up to date: {path.relative_to(root)} (ref_date={ref_date.isoformat()})")

    if args.check and dirty:
        print(f"Sort check failed: {len(dirty)} file(s) out of order. Run `python3 scripts/sort_markdown.py`.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
