#!/usr/bin/env python3
"""Deterministically build site/data/explorer.json from data/catalog.json, data/papers.json, and data/snapshots/*.json.

Uses only the Python 3 standard library. Outputs a single canonical JSON payload
conforming to the explorer frontend contract.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

REPO_URL = "https://github.com/factory-davidgu/awesome-agentic-languages"

CATEGORIES = [
    {"id": "token-efficient-ai-first", "label": "Token-Efficient & AI-First", "short": "Token-Efficient", "group": "core"},
    {"id": "formally-verifiable", "label": "Formally Verifiable & Contract-First", "short": "Verifiable", "group": "core"},
    {"id": "capability-effect-sandbox", "label": "Capabilities, Effects & Sandboxes", "short": "Cap / Effects", "group": "core"},
    {"id": "llm-integrated", "label": "LLM-Integrated & Semantic-Typed", "short": "LLM-Integrated", "group": "core"},
    {"id": "agentic-workflow-dsl", "label": "Agentic Workflow & Multi-Agent DSLs", "short": "Workflow DSL", "group": "core"},
    {"id": "constrained-decoding", "label": "Constrained Decoding & Grammars", "short": "Constrained", "group": "core"},
    {"id": "verification-ecosystem", "label": "Verification Ecosystems", "short": "Verif. Ecosystem", "group": "ecosystem"},
    {"id": "pl-design-inspiration", "label": "PL Design Inspirations", "short": "PL Inspiration", "group": "ecosystem"},
    {"id": "adjacent-programming-model", "label": "Adjacent Programming Models", "short": "Adjacent Model", "group": "secondary"},
    {"id": "classical-aop", "label": "Classical AOP Lineage", "short": "Classical AOP", "group": "secondary"},
]

CLASSIFICATIONS = [
    {"id": "built-for-agents", "label": "Built for Agents"},
    {"id": "ai-adopted-or-inspiration", "label": "AI-Adopted / Inspiration"},
    {"id": "adjacent", "label": "Adjacent Model"},
    {"id": "classical-aop", "label": "Classical AOP"},
]

THEMES = [
    {"id": "language-designs-calculi", "label": "Language Designs & Calculi"},
    {"id": "token-efficiency-empirical", "label": "Token Efficiency & Empirical PL Studies"},
    {"id": "constrained-type-directed-decoding", "label": "Constrained & Type-Directed Decoding"},
    {"id": "formal-verification-vericoding", "label": "Formal Verification & Vericoding"},
    {"id": "capabilities-effects-ifc-sandboxing", "label": "Capabilities, Effects, IFC & Sandboxing"},
    {"id": "aop-classics", "label": "Classical AOP Foundations"},
    {"id": "surveys-vision", "label": "Surveys & Vision Papers"},
    {"id": "essays-manifestos", "label": "Essays & Manifestos"},
]

FV_TAGS = {
    "formal-verification", "smt", "lean", "coq-rocq", "verus", "dafny", "bmc",
    "dependent-types", "refinement-types", "contracts", "spec-completeness", "proof-carrying",
}
CAP_TAGS = {"effects", "capabilities", "capture-checking", "ifc-taint", "provenance", "policy-dsl"}
TOK_TAGS = {"token-efficient", "ast-first", "graph-native", "canonical-syntax", "dual-view"}
CD_TAGS = {"constrained-decoding", "grammar", "type-directed-decoding"}
SBX_TAGS = {"sandbox", "code-mode", "deterministic-replay", "audit-trail"}


def parse_iso_date(value: Optional[str]) -> Optional[date]:
    if not value or not isinstance(value, str):
        return None
    s = value.strip()
    if len(s) >= 10:
        try:
            return date.fromisoformat(s[:10])
        except ValueError:
            return None
    return None


def compute_reference_timestamp(
    catalog_doc: Dict[str, Any],
    papers_doc: Dict[str, Any],
    snapshot_dates: List[str],
) -> Tuple[date, str]:
    """Derive a deterministic reference date and ISO-8601 UTC timestamp from input data."""
    timestamps: List[str] = []
    for e in catalog_doc.get("entries", []):
        m = e.get("metrics") or {}
        ft = m.get("fetched_at")
        if isinstance(ft, str) and len(ft) >= 19:
            timestamps.append(ft)
    for p in papers_doc.get("entries", []):
        c = p.get("citations") or {}
        ft = c.get("fetched_at")
        if isinstance(ft, str) and len(ft) >= 19:
            timestamps.append(ft)

    if timestamps:
        latest_ts = max(timestamps)
        ref_d = parse_iso_date(latest_ts) or date.today()
        return ref_d, latest_ts

    date_candidates = [
        d for d in [
            parse_iso_date(str(catalog_doc.get("generated_at") or "")),
            parse_iso_date(str(papers_doc.get("generated_at") or "")),
            *(parse_iso_date(s) for s in snapshot_dates),
        ]
        if d is not None
    ]
    ref_d = max(date_candidates) if date_candidates else date.today()
    return ref_d, f"{ref_d.isoformat()}T00:00:00Z"


def compute_activity(
    repo: Optional[str],
    pushed_at: Optional[str],
    archived: bool,
    ref_date: date,
) -> Tuple[Optional[int], str]:
    days_since: Optional[int] = None
    pd = parse_iso_date(pushed_at)
    if pd is not None:
        days_since = max(0, (ref_date - pd).days)

    if archived:
        return days_since, "archived"
    if not repo or days_since is None:
        return days_since, "no-repo"
    if days_since <= 30:
        return days_since, "active-30d"
    if days_since <= 90:
        return days_since, "active-90d"
    if days_since <= 365:
        return days_since, "active-1y"
    return days_since, "stale"


def load_snapshots(snapshots_dir: Path) -> Tuple[List[str], Dict[str, List[Dict[str, Any]]]]:
    """Return sorted snapshot dates and per-project chronological star_history."""
    if not snapshots_dir.exists():
        return [], {}
    snap_files = sorted(p for p in snapshots_dir.glob("*.json") if parse_iso_date(p.stem) is not None)
    snap_dates: List[str] = []
    history: Dict[str, List[Dict[str, Any]]] = {}

    for sf in snap_files:
        sdate = sf.stem
        snap_dates.append(sdate)
        doc = json.loads(sf.read_text(encoding="utf-8"))
        entries_map = doc.get("entries") if isinstance(doc, dict) else None
        if not isinstance(entries_map, dict):
            continue
        for pid, rec in entries_map.items():
            if not isinstance(rec, dict):
                continue
            stars = rec.get("stars")
            if isinstance(stars, int) and not isinstance(stars, bool):
                history.setdefault(pid, []).append({"date": sdate, "stars": stars})

    return snap_dates, history


def compute_star_delta(
    current_stars: Optional[int],
    star_history: List[Dict[str, Any]],
    ref_date: date,
    target_days: int,
    min_days: int,
    max_days: int,
) -> Optional[int]:
    if current_stars is None or not star_history:
        return None
    best: Optional[Tuple[int, int]] = None  # (abs_diff_from_target, stars)
    for pt in star_history:
        d = parse_iso_date(pt.get("date"))
        if d is None:
            continue
        age = (ref_date - d).days
        if min_days <= age <= max_days:
            diff = abs(age - target_days)
            if best is None or diff < best[0]:
                best = (diff, int(pt["stars"]))
    if best is None:
        return None
    return current_stars - best[1]


def compute_citations_per_year(
    count: Optional[int],
    submitted: Optional[str],
    year: int,
    ref_date: date,
) -> Optional[float]:
    if count is None:
        return None
    pub_date = parse_iso_date(submitted) or date(int(year), 7, 1)
    age_years = max((ref_date - pub_date).days / 365.25, 0.25)
    return round(count / age_years, 1)


def build_explorer_payload(root: Path) -> Dict[str, Any]:
    catalog_doc = json.loads((root / "data" / "catalog.json").read_text(encoding="utf-8"))
    papers_doc = json.loads((root / "data" / "papers.json").read_text(encoding="utf-8"))
    snapshot_dates, star_histories = load_snapshots(root / "data" / "snapshots")

    ref_date, generated_at = compute_reference_timestamp(catalog_doc, papers_doc, snapshot_dates)

    cat_entries = catalog_doc.get("entries", [])
    pap_entries = papers_doc.get("entries", [])

    # Build symmetric bidirectional project <-> paper link maps
    proj_to_papers: Dict[str, Set[str]] = {e["id"]: set(e.get("papers") or []) for e in cat_entries}
    paper_to_projs: Dict[str, Set[str]] = {p["id"]: set(p.get("related") or []) for p in pap_entries}

    for e in cat_entries:
        for pid in e.get("papers") or []:
            if pid in paper_to_projs:
                paper_to_projs[pid].add(e["id"])
    for p in pap_entries:
        for cid in p.get("related") or []:
            if cid in proj_to_papers:
                proj_to_papers[cid].add(p["id"])

    paper_cites_by_id: Dict[str, Optional[int]] = {}
    for p in pap_entries:
        c = p.get("citations")
        paper_cites_by_id[p["id"]] = int(c["count"]) if isinstance(c, dict) and c.get("count") is not None else None

    proj_stars_by_id: Dict[str, Optional[int]] = {}
    for e in cat_entries:
        m = e.get("metrics") or {}
        st = m.get("stars")
        proj_stars_by_id[e["id"]] = int(st) if isinstance(st, int) and not isinstance(st, bool) else None

    tag_counts: Dict[str, int] = {}
    projects_out: List[Dict[str, Any]] = []

    for e in cat_entries:
        cid = e["id"]
        m = e.get("metrics") or {}
        hn = e.get("hn") or {}
        stories = hn.get("stories") if isinstance(hn.get("stories"), list) else []
        top_story_id = stories[0]["id"] if stories and isinstance(stories[0], dict) and stories[0].get("id") else None

        stars = proj_stars_by_id[cid]
        forks = int(m["forks"]) if isinstance(m.get("forks"), int) and not isinstance(m.get("forks"), bool) else None
        open_issues = (
            int(m["open_issues"])
            if isinstance(m.get("open_issues"), int) and not isinstance(m.get("open_issues"), bool)
            else None
        )
        pushed_at = m.get("pushed_at") if isinstance(m.get("pushed_at"), str) else None
        archived = bool(m.get("archived")) or e.get("status") == "archived"

        days_since_push, activity_band = compute_activity(e.get("repo"), pushed_at, archived, ref_date)
        fork_star_ratio = round(forks / stars, 4) if (stars is not None and stars > 0 and forks is not None) else None

        hist = list(star_histories.get(cid, []))
        stars_delta_7d = compute_star_delta(stars, hist, ref_date, target_days=7, min_days=4, max_days=14)
        stars_delta_30d = compute_star_delta(stars, hist, ref_date, target_days=30, min_days=20, max_days=45)

        linked_pids = sorted(proj_to_papers.get(cid, set()))
        linked_cite_vals = [paper_cites_by_id[pid] for pid in linked_pids if paper_cites_by_id.get(pid) is not None]
        linked_citations = sum(linked_cite_vals) if linked_cite_vals else None
        top_paper_citations = max(linked_cite_vals) if linked_cite_vals else None

        tags = list(e.get("tags") or [])
        tag_set = set(tags)
        for t in tags:
            tag_counts[t] = tag_counts.get(t, 0) + 1

        cat = e["category"]
        signals = {
            "formal_verification": cat in ("formally-verifiable", "verification-ecosystem") or bool(tag_set & FV_TAGS),
            "capabilities_effects": cat == "capability-effect-sandbox" or bool(tag_set & CAP_TAGS),
            "token_efficient": cat == "token-efficient-ai-first" or bool(tag_set & TOK_TAGS),
            "constrained_decoding": cat == "constrained-decoding" or bool(tag_set & CD_TAGS),
            "sandbox": bool(tag_set & SBX_TAGS),
        }

        projects_out.append(
            {
                "id": cid,
                "name": e["name"],
                "category": cat,
                "classification": e["classification"],
                "tier": e.get("tier", "featured"),
                "status": e["status"],
                "year": int(e["year"]),
                "license": e["license"],
                "org_or_author": e["org_or_author"],
                "url": e["url"],
                "repo": e.get("repo"),
                "homepage": e.get("homepage"),
                "docs": e.get("docs"),
                "summary": e["summary"],
                "notes": e.get("notes"),
                "tags": tags,
                "papers": linked_pids,
                "stars": stars,
                "forks": forks,
                "open_issues": open_issues,
                "pushed_at": pushed_at,
                "archived": archived,
                "days_since_push": days_since_push,
                "activity_band": activity_band,
                "fork_star_ratio": fork_star_ratio,
                "stars_delta_7d": stars_delta_7d,
                "stars_delta_30d": stars_delta_30d,
                "star_history": hist,
                "hn_story_count": int(hn.get("story_count") or 0),
                "hn_max_points": int(hn.get("max_points") or 0),
                "hn_total_comments": int(hn.get("total_comments") or 0),
                "hn_top_url": f"https://news.ycombinator.com/item?id={top_story_id}" if top_story_id else None,
                "hn_stories": stories,
                "paper_count": len(linked_pids),
                "linked_citations": linked_citations,
                "top_paper_citations": top_paper_citations,
                "signals": signals,
            }
        )

    papers_out: List[Dict[str, Any]] = []
    for p in pap_entries:
        pid = p["id"]
        c = p.get("citations") if isinstance(p.get("citations"), dict) else None
        cite_count = int(c["count"]) if c and c.get("count") is not None else None
        cites_per_year = compute_citations_per_year(cite_count, p.get("submitted"), int(p["year"]), ref_date)

        hn = p.get("hn") or {}
        stories = hn.get("stories") if isinstance(hn.get("stories"), list) else []
        top_story_id = stories[0]["id"] if stories and isinstance(stories[0], dict) and stories[0].get("id") else None

        rel_cids = sorted(paper_to_projs.get(pid, set()))
        rel_stars = [proj_stars_by_id[cid] for cid in rel_cids if proj_stars_by_id.get(cid) is not None]
        related_max_stars = max(rel_stars) if rel_stars else None

        papers_out.append(
            {
                "id": pid,
                "kind": p["kind"],
                "title": p["title"],
                "authors": list(p.get("authors") or []),
                "year": int(p["year"]),
                "submitted": p.get("submitted"),
                "venue": p["venue"],
                "url": p["url"],
                "arxiv_id": p.get("arxiv_id"),
                "primary_category": p.get("primary_category"),
                "theme": p["theme"],
                "tags": list(p.get("tags") or []),
                "related": rel_cids,
                "takeaway": p["takeaway"],
                "citations": cite_count,
                "citations_per_year": cites_per_year,
                "citation_source": c.get("source") if c else None,
                "citation_url": c.get("source_url") if c else None,
                "hn_story_count": int(hn.get("story_count") or 0),
                "hn_max_points": int(hn.get("max_points") or 0),
                "hn_total_comments": int(hn.get("total_comments") or 0),
                "hn_top_url": f"https://news.ycombinator.com/item?id={top_story_id}" if top_story_id else None,
                "hn_stories": stories,
                "related_project_count": len(rel_cids),
                "related_max_stars": related_max_stars,
            }
        )

    tags_out = [{"id": t, "count": cnt} for t, cnt in sorted(tag_counts.items(), key=lambda kv: (-kv[1], kv[0]))]

    stats = {
        "total_projects": len(projects_out),
        "featured_projects": sum(1 for x in projects_out if x["tier"] == "featured"),
        "watchlist_projects": sum(1 for x in projects_out if x["tier"] == "watchlist"),
        "total_stars": sum(x["stars"] for x in projects_out if x["stars"] is not None),
        "active_30d_projects": sum(1 for x in projects_out if x["activity_band"] == "active-30d"),
        "active_90d_projects": sum(1 for x in projects_out if x["activity_band"] in ("active-30d", "active-90d")),
        "archived_projects": sum(1 for x in projects_out if x["archived"]),
        "total_works": len(papers_out),
        "total_papers": sum(1 for x in papers_out if x["kind"] == "paper"),
        "total_essays": sum(1 for x in papers_out if x["kind"] == "essay"),
        "arxiv_papers": sum(1 for x in papers_out if x["arxiv_id"]),
        "total_citations": sum(x["citations"] for x in papers_out if x["citations"] is not None),
        "papers_with_citations": sum(1 for x in papers_out if x["citations"] is not None),
        "hn_matched_projects": sum(1 for x in projects_out if x["hn_story_count"] > 0),
        "hn_matched_works": sum(1 for x in papers_out if x["hn_story_count"] > 0),
        "snapshot_dates": snapshot_dates,
    }

    return {
        "generated_at": generated_at,
        "repo_url": REPO_URL,
        "stats": stats,
        "taxonomy": {
            "categories": CATEGORIES,
            "classifications": CLASSIFICATIONS,
            "themes": THEMES,
            "tags": tags_out,
        },
        "projects": projects_out,
        "papers": papers_out,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build site/data/explorer.json from canonical catalog and papers JSON.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--out", default="site/data/explorer.json", help="Output JSON path relative to root")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    payload = build_explorer_payload(root)
    out_path = root / args.out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    st = payload["stats"]
    print(
        f"Built {out_path.relative_to(root)} ({out_path.stat().st_size:,} bytes): "
        f"{st['total_projects']} projects ({st['featured_projects']} featured, {st['watchlist_projects']} watchlist, "
        f"{st['total_stars']:,} stars, {st['active_30d_projects']} active <=30d, {st['active_90d_projects']} active <=90d, "
        f"{st['archived_projects']} archived), "
        f"{st['total_works']} works ({st['total_papers']} papers, {st['total_essays']} essays, "
        f"{st['papers_with_citations']} cited / {st['total_citations']:,} total citations)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
