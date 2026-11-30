#!/usr/bin/env python3
"""Zero-dependency validator for data/catalog.json, data/papers.json, README.md, and docs/papers.md."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.parse
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
URL_RE = re.compile(r"^https?://")
ARXIV_RE = re.compile(r"^[0-9]{4}\.[0-9]{4,5}(?:v[0-9]+)?$")
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")

README_BULLET_RE = re.compile(r"^\s*-\s+\[([^\]]+)\]\((https?://[^)\s]+)\)")
PAPERS_ITEM_RE = re.compile(r"^\s*\d+\.\s+\*\*\[([^\]]+)\]\((https?://[^)\s]+)\)\*\*")
ARXIV_MD_ITEM_RE = re.compile(r"^\s*-\s+\*\*\[([^\]]+)\]\((https?://arxiv\.org/abs/[^)\s]+)\)\*\*")

# Map README ## / ### headings to catalog.json category enums
README_SECTION_TO_CATEGORY = {
    "Token-Efficient, AST-First & AI-First General-Purpose Languages": "token-efficient-ai-first",
    "Formally Verifiable & Contract-First Agent Languages": "formally-verifiable",
    "Capability, Effect, Information-Flow & Sandboxed Agent Languages": "capability-effect-sandbox",
    "LLM-Integrated & Semantic-Typed Programming Languages": "llm-integrated",
    "Agentic Workflow & Multi-Agent DSLs": "agentic-workflow-dsl",
    "Constrained Decoding & Grammar-Guided Generation": "constrained-decoding",
    "Verification Backends & Ecosystems": "verification-ecosystem",
    "PL Design Inspirations": "pl-design-inspiration",
    "Adjacent Programming Models": "adjacent-programming-model",
    "Classical Agent-Oriented Programming (AOP) Lineage": "classical-aop",
}

SKIP_README_SECTIONS = {
    "Contents",
    "Core Research Papers (Highlights)",
    "arXiv Papers",
    "Influential Essays, Manifestos & Meta-Indexes",
    "Related Lists",
    "Contributing",
    "License",
    "Machine-Readable Data & Automation",
}


def validate_citations(citations: Any, ctx: str, errors: List[str]) -> None:
    if citations is None:
        return
    if not isinstance(citations, dict):
        errors.append(f"{ctx}: citations must be an object or null")
        return
    req = {"count", "source", "source_id", "source_url", "fetched_at"}
    if set(citations.keys()) != req:
        errors.append(f"{ctx}: citations keys mismatch {sorted(citations.keys())}")
        return
    cnt = citations["count"]
    if not isinstance(cnt, int) or isinstance(cnt, bool) or cnt < 0:
        errors.append(f"{ctx}: citations.count must be a non-negative int")
    if citations["source"] not in ("openalex", "semanticscholar"):
        errors.append(f"{ctx}: citations.source must be 'openalex' or 'semanticscholar'")
    for k in ("source_id", "fetched_at"):
        v = citations[k]
        if not isinstance(v, str) or not v.strip():
            errors.append(f"{ctx}: citations.{k} must be a non-empty string")
    surl = citations["source_url"]
    if not isinstance(surl, str) or not URL_RE.match(surl):
        errors.append(f"{ctx}: citations.source_url must be a valid http(s) URL")


def validate_hn(hn: Any, ctx: str, errors: List[str]) -> None:
    if hn is None:
        return
    if not isinstance(hn, dict):
        errors.append(f"{ctx}: hn must be an object")
        return
    req = {"story_count", "max_points", "total_comments", "stories"}
    if set(hn.keys()) != req:
        errors.append(f"{ctx}: hn keys mismatch {sorted(hn.keys())}")
        return
    for k in ("story_count", "max_points", "total_comments"):
        v = hn[k]
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            errors.append(f"{ctx}: hn.{k} must be a non-negative int")
    stories = hn["stories"]
    if not isinstance(stories, list):
        errors.append(f"{ctx}: hn.stories must be a list")
        return
    req_s = {"id", "title", "url", "points", "num_comments", "created_at"}
    for si, st in enumerate(stories):
        if not isinstance(st, dict) or set(st.keys()) != req_s:
            errors.append(f"{ctx}: hn.stories[{si}] keys mismatch")
            continue
        if not isinstance(st["id"], int) or isinstance(st["id"], bool) or st["id"] < 1:
            errors.append(f"{ctx}: hn.stories[{si}].id must be positive int")
        if not isinstance(st["title"], str) or not st["title"].strip():
            errors.append(f"{ctx}: hn.stories[{si}].title must be non-empty string")
        if st["url"] is not None and not isinstance(st["url"], str):
            errors.append(f"{ctx}: hn.stories[{si}].url must be string or null")
        for k in ("points", "num_comments"):
            if not isinstance(st[k], int) or isinstance(st[k], bool) or st[k] < 0:
                errors.append(f"{ctx}: hn.stories[{si}].{k} must be non-negative int")
        if not isinstance(st["created_at"], str) or not st["created_at"]:
            errors.append(f"{ctx}: hn.stories[{si}].created_at must be non-empty string")


def norm_url(url: str) -> str:
    p = urllib.parse.urlsplit(url.strip())
    path = p.path.rstrip("/") or "/"
    return urllib.parse.urlunsplit((p.scheme.lower(), p.netloc.lower(), path, p.query, ""))


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def extract_readme_entries(readme_path: Path) -> List[Tuple[int, str, str, str]]:
    """Return list of (line_no, category, label, url) from README catalog sections."""
    entries: List[Tuple[int, str, str, str]] = []
    current_h2: str = ""
    current_cat: str = ""
    in_fence = False

    for idx, line in enumerate(readme_path.read_text(encoding="utf-8").splitlines(), start=1):
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("## "):
            current_h2 = line[3:].strip()
            if current_h2 in SKIP_README_SECTIONS:
                current_cat = ""
            else:
                current_cat = README_SECTION_TO_CATEGORY.get(current_h2, "")
            continue
        if line.startswith("### "):
            h3 = line[4:].strip()
            if current_h2 in SKIP_README_SECTIONS:
                current_cat = ""
            elif h3 in README_SECTION_TO_CATEGORY:
                current_cat = README_SECTION_TO_CATEGORY[h3]
            continue
        if not current_cat:
            continue
        m = README_BULLET_RE.match(line)
        if m:
            entries.append((idx, current_cat, m.group(1), m.group(2)))
    return entries


def extract_papers_md_entries(papers_md_path: Path) -> List[Tuple[int, str, str]]:
    """Return list of (line_no, title, url) for all numbered entries in docs/papers.md."""
    entries: List[Tuple[int, str, str]] = []
    in_fence = False
    for idx, line in enumerate(papers_md_path.read_text(encoding="utf-8").splitlines(), start=1):
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = PAPERS_ITEM_RE.match(line)
        if m:
            entries.append((idx, m.group(1), m.group(2)))
    return entries


def validate_catalog(
    catalog: Dict[str, Any],
    schema: Dict[str, Any],
    paper_ids: Set[str],
    errors: List[str],
) -> Tuple[Set[str], Dict[str, Dict[str, Any]]]:
    entry_def = schema["$defs"]["CatalogEntry"]
    required = set(entry_def["required"])
    allowed_fields = set(entry_def["properties"].keys())
    allowed_cats = set(entry_def["properties"]["category"]["enum"])
    allowed_cls = set(entry_def["properties"]["classification"]["enum"])
    allowed_tiers = set(entry_def["properties"]["tier"]["enum"])
    allowed_status = set(entry_def["properties"]["status"]["enum"])
    allowed_tags = set(schema["$defs"]["Tag"]["enum"])

    if catalog.get("schema_version") != "1.0.0":
        errors.append("catalog.json: schema_version must be '1.0.0'")
    entries = catalog.get("entries")
    if not isinstance(entries, list) or not entries:
        errors.append("catalog.json: entries must be a non-empty list")
        return set(), {}

    ids: Set[str] = set()
    by_url: Dict[str, Dict[str, Any]] = {}

    for i, item in enumerate(entries):
        ctx = f"catalog.json[{i}] ({item.get('id', '?')})"
        if not isinstance(item, dict):
            errors.append(f"{ctx}: entry is not an object")
            continue

        missing = required - set(item.keys())
        extra = set(item.keys()) - allowed_fields
        if missing:
            errors.append(f"{ctx}: missing required fields: {sorted(missing)}")
        if extra:
            errors.append(f"{ctx}: unknown extra fields: {sorted(extra)}")

        eid = item.get("id")
        if not isinstance(eid, str) or not SLUG_RE.match(eid):
            errors.append(f"{ctx}: invalid kebab-case id '{eid}'")
        elif eid in ids:
            errors.append(f"{ctx}: duplicate id '{eid}'")
        else:
            ids.add(eid)

        if item.get("category") not in allowed_cats:
            errors.append(f"{ctx}: invalid category '{item.get('category')}'")
        if item.get("classification") not in allowed_cls:
            errors.append(f"{ctx}: invalid classification '{item.get('classification')}'")
        if item.get("tier") not in allowed_tiers:
            errors.append(f"{ctx}: invalid tier '{item.get('tier')}'")
        notes = item.get("notes")
        if notes is not None and (not isinstance(notes, str) or not notes.strip()):
            errors.append(f"{ctx}: notes must be null or a non-empty string")
        if item.get("status") not in allowed_status:
            errors.append(f"{ctx}: invalid status '{item.get('status')}'")

        tags = item.get("tags")
        if not isinstance(tags, list) or not tags:
            errors.append(f"{ctx}: tags must be a non-empty list")
        else:
            if len(tags) != len(set(tags)):
                errors.append(f"{ctx}: duplicate tags")
            bad_tags = [t for t in tags if t not in allowed_tags]
            if bad_tags:
                errors.append(f"{ctx}: unknown tags {bad_tags}")

        url = item.get("url")
        if not isinstance(url, str) or not URL_RE.match(url):
            errors.append(f"{ctx}: invalid url '{url}'")
        else:
            nu = norm_url(url)
            if nu in by_url:
                errors.append(f"{ctx}: duplicate primary url '{url}' (also in {by_url[nu]['id']})")
            by_url[nu] = item

        repo = item.get("repo")
        if repo is not None and (not isinstance(repo, str) or not REPO_RE.match(repo)):
            errors.append(f"{ctx}: invalid repo '{repo}'")

        for opt_url in ("homepage", "docs"):
            v = item.get(opt_url)
            if v is not None and (not isinstance(v, str) or not URL_RE.match(v)):
                errors.append(f"{ctx}: invalid {opt_url} '{v}'")

        year = item.get("year")
        if not isinstance(year, int) or isinstance(year, bool) or not (1990 <= year <= 2035):
            errors.append(f"{ctx}: invalid year '{year}'")

        for sfield in ("name", "license", "org_or_author", "summary"):
            v = item.get(sfield)
            if not isinstance(v, str) or not v.strip():
                errors.append(f"{ctx}: field '{sfield}' must be a non-empty string")

        papers = item.get("papers")
        if not isinstance(papers, list):
            errors.append(f"{ctx}: papers must be a list")
        else:
            for pid in papers:
                if pid not in paper_ids:
                    errors.append(f"{ctx}: unknown paper id '{pid}' in papers")

        metrics = item.get("metrics")
        if metrics is not None:
            if not isinstance(metrics, dict):
                errors.append(f"{ctx}: metrics must be an object or null")
            else:
                req_m = {"stars", "forks", "open_issues", "pushed_at", "archived", "fetched_at"}
                if set(metrics.keys()) != req_m:
                    errors.append(f"{ctx}: metrics keys mismatch {sorted(metrics.keys())}")
                else:
                    for k in ("stars", "forks", "open_issues"):
                        if not isinstance(metrics[k], int) or isinstance(metrics[k], bool) or metrics[k] < 0:
                            errors.append(f"{ctx}: metrics.{k} must be a non-negative int")
                    if not isinstance(metrics["archived"], bool):
                        errors.append(f"{ctx}: metrics.archived must be bool")
                    if metrics["pushed_at"] is not None and not isinstance(metrics["pushed_at"], str):
                        errors.append(f"{ctx}: metrics.pushed_at must be string or null")
                    if not isinstance(metrics["fetched_at"], str) or not metrics["fetched_at"]:
                        errors.append(f"{ctx}: metrics.fetched_at must be non-empty string")

        if "hn" in item:
            validate_hn(item.get("hn"), ctx, errors)

    return ids, by_url


def validate_papers(
    papers_doc: Dict[str, Any],
    schema: Dict[str, Any],
    catalog_ids: Set[str],
    errors: List[str],
) -> Tuple[Set[str], Dict[str, Dict[str, Any]]]:
    entry_def = schema["$defs"]["PaperEntry"]
    required = set(entry_def["required"])
    allowed_fields = set(entry_def["properties"].keys())
    allowed_kinds = set(entry_def["properties"]["kind"]["enum"])
    allowed_themes = set(entry_def["properties"]["theme"]["enum"])
    allowed_tags = set(schema["$defs"]["Tag"]["enum"])

    if papers_doc.get("schema_version") != "1.0.0":
        errors.append("papers.json: schema_version must be '1.0.0'")
    entries = papers_doc.get("entries")
    if not isinstance(entries, list) or not entries:
        errors.append("papers.json: entries must be a non-empty list")
        return set(), {}

    ids: Set[str] = set()
    by_url: Dict[str, Dict[str, Any]] = {}
    arxiv_seen: Dict[str, str] = {}

    for i, item in enumerate(entries):
        ctx = f"papers.json[{i}] ({item.get('id', '?')})"
        if not isinstance(item, dict):
            errors.append(f"{ctx}: entry is not an object")
            continue

        missing = required - set(item.keys())
        extra = set(item.keys()) - allowed_fields
        if missing:
            errors.append(f"{ctx}: missing required fields: {sorted(missing)}")
        if extra:
            errors.append(f"{ctx}: unknown extra fields: {sorted(extra)}")

        pid = item.get("id")
        if not isinstance(pid, str) or not SLUG_RE.match(pid):
            errors.append(f"{ctx}: invalid kebab-case id '{pid}'")
        elif pid in ids:
            errors.append(f"{ctx}: duplicate id '{pid}'")
        else:
            ids.add(pid)

        if item.get("kind") not in allowed_kinds:
            errors.append(f"{ctx}: invalid kind '{item.get('kind')}'")
        if item.get("theme") not in allowed_themes:
            errors.append(f"{ctx}: invalid theme '{item.get('theme')}'")

        authors = item.get("authors")
        if not isinstance(authors, list) or not authors or not all(isinstance(a, str) and a.strip() for a in authors):
            errors.append(f"{ctx}: authors must be a non-empty list of strings")

        year = item.get("year")
        if not isinstance(year, int) or isinstance(year, bool) or not (1990 <= year <= 2035):
            errors.append(f"{ctx}: invalid year '{year}'")

        url = item.get("url")
        if not isinstance(url, str) or not URL_RE.match(url):
            errors.append(f"{ctx}: invalid url '{url}'")
        else:
            nu = norm_url(url)
            if nu in by_url:
                errors.append(f"{ctx}: duplicate url '{url}' (also in {by_url[nu]['id']})")
            by_url[nu] = item

        arxiv_id = item.get("arxiv_id")
        if arxiv_id is not None:
            if not isinstance(arxiv_id, str) or not ARXIV_RE.match(arxiv_id):
                errors.append(f"{ctx}: invalid arxiv_id '{arxiv_id}'")
            else:
                base_id = arxiv_id.split("v")[0]
                if base_id in arxiv_seen:
                    errors.append(f"{ctx}: duplicate arxiv_id '{base_id}' (also in {arxiv_seen[base_id]})")
                arxiv_seen[base_id] = str(pid)

        submitted = item.get("submitted")
        if submitted is not None and (not isinstance(submitted, str) or not DATE_RE.match(submitted)):
            errors.append(f"{ctx}: invalid submitted date '{submitted}'")

        pcat = item.get("primary_category")
        if pcat is not None and (not isinstance(pcat, str) or not pcat.strip()):
            errors.append(f"{ctx}: invalid primary_category '{pcat}'")

        if arxiv_id is not None:
            if not submitted:
                errors.append(f"{ctx}: arXiv entry missing 'submitted' date")
            if not pcat:
                errors.append(f"{ctx}: arXiv entry missing 'primary_category'")

        tags = item.get("tags")
        if not isinstance(tags, list) or not tags:
            errors.append(f"{ctx}: tags must be a non-empty list")
        else:
            if len(tags) != len(set(tags)):
                errors.append(f"{ctx}: duplicate tags")
            bad = [t for t in tags if t not in allowed_tags]
            if bad:
                errors.append(f"{ctx}: unknown tags {bad}")

        related = item.get("related")
        if not isinstance(related, list):
            errors.append(f"{ctx}: related must be a list")
        else:
            for cid in related:
                if cid not in catalog_ids:
                    errors.append(f"{ctx}: unknown catalog id '{cid}' in related")

        for sfield in ("title", "venue", "takeaway"):
            v = item.get(sfield)
            if not isinstance(v, str) or not v.strip():
                errors.append(f"{ctx}: field '{sfield}' must be non-empty string")

        if "hn" in item:
            validate_hn(item.get("hn"), ctx, errors)
        if "citations" in item:
            validate_citations(item.get("citations"), ctx, errors)

    return ids, by_url


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate catalog.json, papers.json, README.md, and docs/papers.md.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    catalog_path = root / "data" / "catalog.json"
    papers_path = root / "data" / "papers.json"
    catalog_schema_path = root / "data" / "schema" / "catalog.schema.json"
    papers_schema_path = root / "data" / "schema" / "papers.schema.json"
    readme_path = root / "README.md"
    papers_md_path = root / "docs" / "papers.md"

    catalog = load_json(catalog_path)
    papers = load_json(papers_path)
    catalog_schema = load_json(catalog_schema_path)
    papers_schema = load_json(papers_schema_path)

    errors: List[str] = []

    raw_catalog_ids = {e.get("id") for e in catalog.get("entries", []) if isinstance(e, dict) and isinstance(e.get("id"), str)}
    raw_paper_ids = {e.get("id") for e in papers.get("entries", []) if isinstance(e, dict) and isinstance(e.get("id"), str)}

    catalog_ids, catalog_by_url = validate_catalog(catalog, catalog_schema, raw_paper_ids, errors)
    paper_ids, papers_by_url = validate_papers(papers, papers_schema, raw_catalog_ids, errors)

    # Check README <-> catalog.json (tier=featured) 1-to-1 parity
    featured_by_url = {nu: c for nu, c in catalog_by_url.items() if c.get("tier") == "featured"}
    watchlist_by_url = {nu: c for nu, c in catalog_by_url.items() if c.get("tier") == "watchlist"}

    readme_entries = extract_readme_entries(readme_path)
    readme_by_url: Dict[str, Tuple[int, str, str]] = {}
    for line_no, cat, label, url in readme_entries:
        nu = norm_url(url)
        if nu in readme_by_url:
            errors.append(f"README.md:{line_no} ({label}): duplicate catalog entry URL {url}")
        readme_by_url[nu] = (line_no, cat, label)
        if nu not in featured_by_url:
            errors.append(f"README.md:{line_no} ({label}): missing from featured entries in data/catalog.json ({url})")
        else:
            c_item = featured_by_url[nu]
            if c_item.get("category") != cat:
                errors.append(
                    f"README.md:{line_no} ({label}): category mismatch: README='{cat}' vs catalog.json='{c_item.get('category')}'"
                )

    for nu, c_item in featured_by_url.items():
        if nu not in readme_by_url:
            errors.append(f"catalog.json ({c_item['id']}): featured entry missing from README.md ({c_item['url']})")

    # Check docs/watchlist.md <-> catalog.json (tier=watchlist) 1-to-1 parity
    watchlist_md_path = root / "docs" / "watchlist.md"
    watchlist_md_by_url: Dict[str, Tuple[int, str]] = {}
    if not watchlist_md_path.exists():
        errors.append("docs/watchlist.md: file is missing")
    else:
        for idx, line in enumerate(watchlist_md_path.read_text(encoding="utf-8").splitlines(), start=1):
            m = README_BULLET_RE.match(line)
            if m:
                nu = norm_url(m.group(2))
                if nu in watchlist_md_by_url:
                    errors.append(f"docs/watchlist.md:{idx} ({m.group(1)}): duplicate URL {m.group(2)}")
                watchlist_md_by_url[nu] = (idx, m.group(1))
        for nu, (ln, lbl) in watchlist_md_by_url.items():
            if nu not in watchlist_by_url:
                errors.append(f"docs/watchlist.md:{ln} ({lbl}): missing from watchlist entries in data/catalog.json ({nu})")
        for nu, c_item in watchlist_by_url.items():
            if nu not in watchlist_md_by_url:
                errors.append(f"catalog.json ({c_item['id']}): watchlist entry missing from docs/watchlist.md ({c_item['url']})")

    # Check data/discovery/seen.json
    seen_path = root / "data" / "discovery" / "seen.json"
    if not seen_path.exists():
        errors.append("data/discovery/seen.json: file is missing")
    else:
        seen_doc = load_json(seen_path)
        if not isinstance(seen_doc.get("excluded"), list) or not isinstance(seen_doc.get("longtail"), list):
            errors.append("data/discovery/seen.json: excluded and longtail must be lists")

    # Check data/discovery/hn_overrides.json
    hn_ov_path = root / "data" / "discovery" / "hn_overrides.json"
    if not hn_ov_path.exists():
        errors.append("data/discovery/hn_overrides.json: file is missing")
    else:
        hn_ov_doc = load_json(hn_ov_path)
        if not isinstance(hn_ov_doc.get("reject"), dict) or not isinstance(hn_ov_doc.get("reject_all"), list):
            errors.append("data/discovery/hn_overrides.json: reject must be object and reject_all must be list")

    # Check data/discovery/related-lists.json
    rel_lists_path = root / "data" / "discovery" / "related-lists.json"
    if not rel_lists_path.exists():
        errors.append("data/discovery/related-lists.json: file is missing")
    else:
        rl_doc = load_json(rel_lists_path)
        rl_items = rl_doc.get("lists")
        if not isinstance(rl_items, list) or not rl_items:
            errors.append("data/discovery/related-lists.json: lists must be a non-empty list")
        else:
            seen_rl: Set[str] = set()
            for rli, item in enumerate(rl_items):
                if not isinstance(item, dict) or not REPO_RE.match(str(item.get("repo", ""))):
                    errors.append(f"data/discovery/related-lists.json[{rli}]: invalid repo")
                elif item["repo"].lower() in seen_rl:
                    errors.append(f"data/discovery/related-lists.json[{rli}]: duplicate repo '{item['repo']}'")
                else:
                    seen_rl.add(item["repo"].lower())
                if item.get("role") not in ("related", "discovery"):
                    errors.append(f"data/discovery/related-lists.json[{rli}]: role must be 'related' or 'discovery'")

    # Check docs/papers.md <-> papers.json 1-to-1 parity
    papers_md_entries = extract_papers_md_entries(papers_md_path)
    papers_md_by_url: Dict[str, Tuple[int, str]] = {}
    for line_no, title, url in papers_md_entries:
        nu = norm_url(url)
        if nu in papers_md_by_url:
            errors.append(f"docs/papers.md:{line_no} ({title}): duplicate URL {url}")
        papers_md_by_url[nu] = (line_no, title)
        if nu not in papers_by_url:
            errors.append(f"docs/papers.md:{line_no} ({title}): missing from data/papers.json ({url})")

    for nu, p_item in papers_by_url.items():
        if nu not in papers_md_by_url:
            errors.append(f"papers.json ({p_item['id']}): missing from docs/papers.md ({p_item['url']})")

    # Check docs/arxiv.md <-> papers.json arXiv entries 1-to-1 parity
    arxiv_md_path = root / "docs" / "arxiv.md"
    arxiv_md_by_url: Dict[str, Tuple[int, str]] = {}
    if not arxiv_md_path.exists():
        errors.append("docs/arxiv.md: file is missing")
    else:
        for idx, line in enumerate(arxiv_md_path.read_text(encoding="utf-8").splitlines(), start=1):
            m = ARXIV_MD_ITEM_RE.match(line)
            if m:
                nu = norm_url(m.group(2))
                if nu in arxiv_md_by_url:
                    errors.append(f"docs/arxiv.md:{idx} ({m.group(1)}): duplicate arXiv URL {m.group(2)}")
                arxiv_md_by_url[nu] = (idx, m.group(1))
        expected_arxiv = {
            norm_url(f"https://arxiv.org/abs/{p['arxiv_id'].split('v')[0]}"): p
            for p in papers.get("entries", [])
            if isinstance(p, dict) and p.get("arxiv_id")
        }
        for nu, (ln, title) in arxiv_md_by_url.items():
            if nu not in expected_arxiv:
                errors.append(f"docs/arxiv.md:{ln} ({title}): missing from data/papers.json ({nu})")
        for nu, p_item in expected_arxiv.items():
            if nu not in arxiv_md_by_url:
                errors.append(f"papers.json ({p_item['id']}): arXiv paper missing from docs/arxiv.md ({p_item['url']})")

    # Check data/arxiv-queries.json
    arxiv_queries_path = root / "data" / "arxiv-queries.json"
    if not arxiv_queries_path.exists():
        errors.append("data/arxiv-queries.json: file is missing")
    else:
        aq_doc = load_json(arxiv_queries_path)
        aq_list = aq_doc.get("queries")
        if not isinstance(aq_list, list) or not aq_list:
            errors.append("data/arxiv-queries.json: queries must be a non-empty list")
        else:
            for qi, q in enumerate(aq_list):
                if not isinstance(q, dict) or not q.get("poll_query"):
                    errors.append(f"data/arxiv-queries.json[{qi}]: missing poll_query")

    # Summary counts
    cat_counts: Dict[str, int] = {}
    for e in catalog.get("entries", []):
        c = e.get("category", "?")
        cat_counts[c] = cat_counts.get(c, 0) + 1

    papers_count = sum(1 for e in papers.get("entries", []) if e.get("kind") == "paper")
    essays_count = sum(1 for e in papers.get("entries", []) if e.get("kind") == "essay")
    arxiv_count = sum(1 for e in papers.get("entries", []) if e.get("arxiv_id"))
    cited_count = sum(1 for e in papers.get("entries", []) if isinstance(e.get("citations"), dict))
    total_cites = sum(int(e["citations"]["count"]) for e in papers.get("entries", []) if isinstance(e.get("citations"), dict))

    print(f"Catalog entries: {len(catalog_ids)} ({len(featured_by_url)} featured / README bullets: {len(readme_entries)}; {len(watchlist_by_url)} watchlist / docs/watchlist.md bullets: {len(watchlist_md_by_url)})")
    for k in sorted(cat_counts):
        print(f"  - {k}: {cat_counts[k]}")
    print(f"Bibliography entries: {len(paper_ids)} ({papers_count} papers, {essays_count} essays, {arxiv_count} with arxiv_id, {cited_count} cited / {total_cites:,} total citations; docs/papers.md items: {len(papers_md_entries)})")
    print(f"Validation errors: {len(errors)}")
    for err in errors:
        print(f"  [ERROR] {err}")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
