#!/usr/bin/env python3
"""Export data/catalog.json and data/papers.json to CSV files for spreadsheets and charting."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any, Dict, Optional, Set, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_site import (
    compute_activity,
    compute_citations_per_year,
    compute_reference_timestamp,
    load_snapshots,
)


def export_csvs(root: Path) -> Tuple[int, int]:
    catalog_doc = json.loads((root / "data" / "catalog.json").read_text(encoding="utf-8"))
    papers_doc = json.loads((root / "data" / "papers.json").read_text(encoding="utf-8"))
    snapshot_dates, _ = load_snapshots(root / "data" / "snapshots")
    ref_date, _ = compute_reference_timestamp(catalog_doc, papers_doc, snapshot_dates)

    cat_entries = catalog_doc.get("entries", [])
    pap_entries = papers_doc.get("entries", [])

    # Symmetric bidirectional project <-> paper link map
    proj_to_papers: Dict[str, Set[str]] = {e["id"]: set(e.get("papers") or []) for e in cat_entries}
    for p in pap_entries:
        for cid in p.get("related") or []:
            if cid in proj_to_papers:
                proj_to_papers[cid].add(p["id"])

    paper_cites: Dict[str, Optional[int]] = {
        p["id"]: (int(p["citations"]["count"]) if isinstance(p.get("citations"), dict) else None)
        for p in pap_entries
    }

    catalog_fieldnames = [
        "id",
        "name",
        "category",
        "classification",
        "tier",
        "year",
        "status",
        "license",
        "org_or_author",
        "url",
        "repo",
        "homepage",
        "docs",
        "tags",
        "papers",
        "stars",
        "forks",
        "open_issues",
        "pushed_at",
        "archived",
        "days_since_push",
        "activity_band",
        "fork_star_ratio",
        "paper_count",
        "linked_citations",
        "metrics_fetched_at",
        "hn_story_count",
        "hn_max_points",
        "hn_total_comments",
        "summary",
        "notes",
    ]
    out_catalog_csv = root / "data" / "catalog.csv"
    with out_catalog_csv.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=catalog_fieldnames)
        writer.writeheader()
        for e in cat_entries:
            m = e.get("metrics") or {}
            hn = e.get("hn") or {}
            stars = m.get("stars") if isinstance(m.get("stars"), int) and not isinstance(m.get("stars"), bool) else None
            forks = m.get("forks") if isinstance(m.get("forks"), int) and not isinstance(m.get("forks"), bool) else None
            pushed_at = m.get("pushed_at") if isinstance(m.get("pushed_at"), str) else None
            archived = bool(m.get("archived")) or e.get("status") == "archived"

            days_since_push, activity_band = compute_activity(e.get("repo"), pushed_at, archived, ref_date)
            fork_star_ratio = round(forks / stars, 4) if (stars is not None and stars > 0 and forks is not None) else None

            linked_pids = sorted(proj_to_papers.get(e["id"], set()))
            linked_cite_vals = [paper_cites[pid] for pid in linked_pids if paper_cites.get(pid) is not None]
            linked_citations = sum(linked_cite_vals) if linked_cite_vals else None

            writer.writerow(
                {
                    "id": e["id"],
                    "name": e["name"],
                    "category": e["category"],
                    "classification": e["classification"],
                    "tier": e.get("tier", "featured"),
                    "year": e["year"],
                    "status": e["status"],
                    "license": e["license"],
                    "org_or_author": e["org_or_author"],
                    "url": e["url"],
                    "repo": e.get("repo") or "",
                    "homepage": e.get("homepage") or "",
                    "docs": e.get("docs") or "",
                    "tags": ";".join(e.get("tags", [])),
                    "papers": ";".join(linked_pids),
                    "stars": "" if stars is None else stars,
                    "forks": "" if forks is None else forks,
                    "open_issues": m.get("open_issues", ""),
                    "pushed_at": pushed_at or "",
                    "archived": m.get("archived", ""),
                    "days_since_push": "" if days_since_push is None else days_since_push,
                    "activity_band": activity_band,
                    "fork_star_ratio": "" if fork_star_ratio is None else fork_star_ratio,
                    "paper_count": len(linked_pids),
                    "linked_citations": "" if linked_citations is None else linked_citations,
                    "metrics_fetched_at": m.get("fetched_at") or "",
                    "hn_story_count": hn.get("story_count", ""),
                    "hn_max_points": hn.get("max_points", ""),
                    "hn_total_comments": hn.get("total_comments", ""),
                    "summary": e["summary"],
                    "notes": e.get("notes") or "",
                }
            )

    papers_fieldnames = [
        "id",
        "kind",
        "title",
        "authors",
        "year",
        "venue",
        "url",
        "arxiv_id",
        "submitted",
        "primary_category",
        "theme",
        "tags",
        "related",
        "citations",
        "citations_per_year",
        "citation_source",
        "hn_story_count",
        "hn_max_points",
        "hn_total_comments",
        "takeaway",
    ]
    out_papers_csv = root / "data" / "papers.csv"
    with out_papers_csv.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=papers_fieldnames)
        writer.writeheader()
        for e in pap_entries:
            hn = e.get("hn") or {}
            c = e.get("citations") if isinstance(e.get("citations"), dict) else None
            cite_count = int(c["count"]) if c and c.get("count") is not None else None
            cites_per_year = compute_citations_per_year(cite_count, e.get("submitted"), int(e["year"]), ref_date)
            writer.writerow(
                {
                    "id": e["id"],
                    "kind": e["kind"],
                    "title": e["title"],
                    "authors": "; ".join(e.get("authors", [])),
                    "year": e["year"],
                    "venue": e["venue"],
                    "url": e["url"],
                    "arxiv_id": e.get("arxiv_id") or "",
                    "submitted": e.get("submitted") or "",
                    "primary_category": e.get("primary_category") or "",
                    "theme": e["theme"],
                    "tags": ";".join(e.get("tags", [])),
                    "related": ";".join(e.get("related", [])),
                    "citations": "" if cite_count is None else cite_count,
                    "citations_per_year": "" if cites_per_year is None else cites_per_year,
                    "citation_source": c.get("source") if c else "",
                    "hn_story_count": hn.get("story_count", ""),
                    "hn_max_points": hn.get("max_points", ""),
                    "hn_total_comments": hn.get("total_comments", ""),
                    "takeaway": e["takeaway"],
                }
            )

    return len(cat_entries), len(pap_entries)


def main() -> int:
    parser = argparse.ArgumentParser(description="Export catalog.json and papers.json to CSV.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    c_rows, p_rows = export_csvs(root)
    print(f"Exported {c_rows} rows to data/catalog.csv and {p_rows} rows to data/papers.csv.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
