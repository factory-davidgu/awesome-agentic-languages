# AGENTS.md

Repository guide for AI coding agents working in `awesome-agentic-languages`.

## Repository Layout

- `README.md` - Reader-facing curated awesome list of featured projects, highlights, essays, and related lists.
- `docs/` - Deep-dive companion documentation:
  - `docs/design-ideas.md` - Consolidated PL design patterns, trade-offs, and open problems.
  - `docs/comparison-matrix.md` - Side-by-side feature tables across core clusters.
  - `docs/watchlist.md` - Tracked emerging, dormant, and borderline projects (`tier: "watchlist"`).
  - `docs/papers.md` - Complete annotated bibliography of papers and essays.
  - `docs/arxiv.md` - Chronological arXiv-only index (newest first).
  - `docs/taxonomy.md` - Multi-axis taxonomy, inclusion rules, and name-collision disambiguation.
  - `docs/charts/` - Generated SVG summary charts.
- `data/` - Canonical structured data, JSON Schemas, CSV exports, snapshots, and discovery registries (see `data/README.md`).
- `scripts/` - Zero-dependency Python 3 stdlib scripts (compatible with Python 3.9+; use `from __future__ import annotations`, avoid `match/case`).
- `site/` - Static GitHub Pages Interactive Explorer (`index.html`, `styles.css`, `data-logic.js`, `charts.js`, `app.js`, `test_site.mjs`) and its compiled dataset (`site/data/explorer.json`).
- `.github/workflows/` - Weekly polling automation (`poll.yml`) and GitHub Pages deployment (`pages.yml`).

## Single-Source-of-Truth Architecture

`data/catalog.json` and `data/papers.json` are the canonical structured records. Derived artifacts must be regenerated from them rather than hand-edited:

- `data/catalog.csv` and `data/papers.csv` <- `python3 scripts/export.py`
- `docs/charts/*.svg` <- `python3 scripts/charts.py`
- `site/data/explorer.json` <- `python3 scripts/build_site.py`
- Deterministic project ordering in `README.md`, `docs/watchlist.md`, and `docs/comparison-matrix.md` <- `python3 scripts/sort_markdown.py` (activity bands: `<=30d`, `<=90d`, `<=1y`, non-GitHub `no-repo`, `stale`, `archived`/`superseded`, then stars descending; Classical AOP stays chronological).

## Documentation Boundary Rule

`README.md` must stay strictly reader-facing:

- Never mention internal data paths (`data/catalog.json`, `data/papers.json`, `data/discovery/*`, `data/README.md`), internal tier names (`tier: "featured"`, `tier: "watchlist"`), script paths (`scripts/*`), or CLI commands in `README.md`.
- Never hardcode dynamic listing, project, paper, or essay counts in `README.md` or in Markdown heading anchors; live counts belong in the Interactive Explorer and generated data files so prose and cross-document anchors stay permanently static as the catalog evolves.
- Put all schema details, contributor workflows, and automation instructions in `CONTRIBUTING.md`, `data/README.md`, and this `AGENTS.md`.

## Validation & Parity Invariants

`python3 scripts/validate_data.py` enforces strict invariants that must pass with `Validation errors: 0`:

1. **Featured parity:** 1-to-1 URL and category match between `data/catalog.json` entries with `tier: "featured"` and catalog bullets in `README.md`.
2. **Watchlist parity:** 1-to-1 URL match between `data/catalog.json` entries with `tier: "watchlist"` and bullets in `docs/watchlist.md`.
3. **Bibliography parity:** 1-to-1 URL match between `data/papers.json` and numbered items in `docs/papers.md`.
4. **arXiv parity:** 1-to-1 arXiv URL match between `data/papers.json` entries with non-null `arxiv_id` and bullets in `docs/arxiv.md` (every arXiv entry requires `submitted` and `primary_category`).
5. **Cross-reference integrity:** Every ID in `catalog.json[].papers` must exist in `papers.json`, and every ID in `papers.json[].related` must exist in `catalog.json`.
6. **Controlled vocabulary & schemas:** All tags must belong to the schema tag enum; optional `metrics`, `hn`, and `citations` objects must match `data/schema/*.schema.json`.
7. **Discovery registries:** `data/discovery/seen.json`, `data/discovery/hn_overrides.json`, `data/discovery/related-lists.json`, and `data/arxiv-queries.json` must be present and well-formed.

## Exact Commands

```bash
# Refresh derived artifacts and deterministic listing order (offline)
python3 scripts/sort_markdown.py
python3 scripts/build_site.py
python3 scripts/export.py
python3 scripts/charts.py

# Validate data integrity, sort order, site logic, and links
python3 scripts/sort_markdown.py --check
python3 scripts/validate_data.py
python3 scripts/verify_links.py --offline
python3 scripts/verify_links.py              # Full live HTTP check
node --check site/data-logic.js site/charts.js site/app.js site/test_site.mjs && node --test site/test_site.mjs

# Refresh live external metadata (network required)
python3 scripts/poll_github.py
python3 scripts/poll_citations.py
python3 scripts/hn_mine.py . --refresh-hn

# Discovery & diffing (report-only)
python3 scripts/discover.py
python3 scripts/poll_arxiv.py
python3 scripts/diff_lists.py --role related
python3 scripts/hn_mine.py . --report-summary --limit 20
```

## Editorial & Verification Rules

- **Verify every external claim live:** Never invent URLs, repository slugs, star counts, citation counts, HN points, submission dates, or benchmark metrics. Use `null` (never fake `0`) when a metric or citation count is unavailable.
- **Disambiguate colliding names:** Assign distinct kebab-case IDs in `data/catalog.json` (e.g., `tacit-ast` vs. `tacit-epfl`, `pact-agent` vs. `pact-kadena` vs. `pact-akitaonrails`) and document collisions in `docs/taxonomy.md`.
- **Maintain discovery registries:** Record reviewed-and-rejected GitHub repos in `data/discovery/seen.json` (`excluded`) and false-positive HN matches in `data/discovery/hn_overrides.json` (`reject` / `reject_all`).
- **Prose style:** Direct, factual, scannable prose with zero em dashes (U+2014). Use hyphens (` - `), commas, parentheses, or separate sentences.
