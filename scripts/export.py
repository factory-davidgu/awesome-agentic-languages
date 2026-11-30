#!/usr/bin/env python3
"""Export data/catalog.json and data/papers.json to CSV files for spreadsheets and charting."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path


def export_catalog_csv(catalog_path: Path, out_csv: Path) -> int:
    doc = json.loads(catalog_path.read_text(encoding="utf-8"))
    entries = doc.get("entries", [])
    fieldnames = [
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
        "metrics_fetched_at",
        "hn_story_count",
        "hn_max_points",
        "hn_total_comments",
        "summary",
        "notes",
    ]
    with out_csv.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for e in entries:
            m = e.get("metrics") or {}
            hn = e.get("hn") or {}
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
                    "papers": ";".join(e.get("papers", [])),
                    "stars": m.get("stars", ""),
                    "forks": m.get("forks", ""),
                    "open_issues": m.get("open_issues", ""),
                    "pushed_at": m.get("pushed_at") or "",
                    "archived": m.get("archived", ""),
                    "metrics_fetched_at": m.get("fetched_at") or "",
                    "hn_story_count": hn.get("story_count", ""),
                    "hn_max_points": hn.get("max_points", ""),
                    "hn_total_comments": hn.get("total_comments", ""),
                    "summary": e["summary"],
                    "notes": e.get("notes") or "",
                }
            )
    return len(entries)


def export_papers_csv(papers_path: Path, out_csv: Path) -> int:
    doc = json.loads(papers_path.read_text(encoding="utf-8"))
    entries = doc.get("entries", [])
    fieldnames = [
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
        "hn_story_count",
        "hn_max_points",
        "hn_total_comments",
        "takeaway",
    ]
    with out_csv.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for e in entries:
            hn = e.get("hn") or {}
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
                    "hn_story_count": hn.get("story_count", ""),
                    "hn_max_points": hn.get("max_points", ""),
                    "hn_total_comments": hn.get("total_comments", ""),
                    "takeaway": e["takeaway"],
                }
            )
    return len(entries)


def main() -> int:
    parser = argparse.ArgumentParser(description="Export catalog.json and papers.json to CSV.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    c_rows = export_catalog_csv(root / "data" / "catalog.json", root / "data" / "catalog.csv")
    p_rows = export_papers_csv(root / "data" / "papers.json", root / "data" / "papers.csv")
    print(f"Exported {c_rows} rows to data/catalog.csv and {p_rows} rows to data/papers.csv.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
