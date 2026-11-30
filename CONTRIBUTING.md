# Contributing to Awesome Agentic Programming Languages

Thank you for helping grow and maintain this curated library of programming languages, DSLs, grammars, papers, and design ideas for AI agents.

## Inclusion Criteria

Please review [docs/taxonomy.md](docs/taxonomy.md) for the full multi-axis classification. In brief:

- **In scope (Core Sections):**
  - Standalone programming languages, supersets, or canonical AST/graph representations designed explicitly for AI agents or LLMs to author, edit, verify, or execute.
  - LLM-integrated languages and prompt-native DSLs/markup languages with first-class syntax or type-system constructs for LLM calls, semantic types, or prompt structure.
  - Declarative agent workflow, orchestration, policy-enforcement, and multi-agent coordination DSLs.
  - Minimal hermetic execution subsets ("Code Mode") and constrained/type-directed decoding grammar engines.
  - Peer-reviewed papers, preprints, and high-signal technical essays with concrete PL, compiler, type-system, verification, or security contributions.
- **Secondary / Clearly Labeled Sections:**
  - Established verification ecosystems and PL design inspirations actively used as backends or architectural blueprints by agentic PLs.
  - Host-language libraries whose programming model acts as an embedded language/compiler paradigm (placed under *Adjacent Programming Models*).
  - Classical pre-LLM Agent-Oriented Programming (AOP) languages and papers.
- **Out of scope:**
  - General-purpose host-language agent SDKs, chat wrappers, or prompt-string helper libraries without a distinct language, grammar, type system, or compiler paradigm (e.g., generic orchestration SDKs).
  - Unverified vaporware without a public specification, working artifact, or paper.

## Documentation Boundary Rule

Keep `README.md` strictly reader-facing and timeless:

- Do **not** mention internal data files (`data/catalog.json`, `data/papers.json`, `data/discovery/*`), internal tier keys (`tier: "featured"`, `tier: "watchlist"`), automation scripts (`scripts/*`), or CLI commands in `README.md`.
- Do **not** hardcode dynamic project, paper, or essay counts in `README.md` or in Markdown heading anchors; counts belong in the live Interactive Explorer and generated data files so prose and cross-document links stay static as listings change.
- Put all data architecture, schema details, and maintainer workflows in this file, [data/README.md](data/README.md), and [AGENTS.md](AGENTS.md).

## Tiers and Promotion Criteria

Every tracked project in [data/catalog.json](data/catalog.json) has a `tier` field:

- **`"featured"` (rendered in `README.md`):** Actively maintained or historically foundational projects with clear scope fit and verifiable signal (for example, >=50 GitHub stars with active development, a peer-reviewed paper or major lab release, or a notable technical launch).
- **`"watchlist"` (rendered in [docs/watchlist.md](docs/watchlist.md)):** Early-stage projects (<15 stars without a paper or notable launch), dormant repositories (>12 months since last push), or borderline projects near the language/framework boundary. Weekly polling tracks watchlist momentum so breakout projects can be promoted to `"featured"`.

## Formatting Guidelines

1. **One canonical entry per project in `README.md`.** If a language spans multiple axes (for example, formal verification and capabilities), place its full entry in its primary category and add at most a brief cross-reference note in secondary sections.
2. **Entry format:**
   ```markdown
   - [Project Name](https://canonical-url) `(YYYY)` - Crisp 1-2 sentence technical description focusing on what the language or system actually does.
   ```
   Add concise status tags only when helpful: `` `[Research]` ``, `` `[Archived]` ``, `` `[Superseded]` ``, `` `[Source-Available]` ``, or `` `[Experiment]` ``.
3. **Disambiguate colliding names.** If a project shares a name with another language in this list (e.g., `Tacit` vs. `TACIT`, `PACT` vs. `Pact`, `Marvin` vs. `Marvin (Prefect)`), assign distinct kebab-case IDs in `data/catalog.json` and clarify the distinction in both `README.md` and `docs/taxonomy.md`.
4. **Keep Markdown and structured data in sync (required):**
   - Every project **must** be added to [data/catalog.json](data/catalog.json) with `"tier": "featured"` (plus a matching bullet in `README.md`) or `"tier": "watchlist"` (plus a matching bullet in [docs/watchlist.md](docs/watchlist.md)). See [data/README.md](data/README.md) for full field definitions, JSON Schemas, and the controlled tag vocabulary.
   - Every paper or essay **must** be added to both [docs/papers.md](docs/papers.md) and [data/papers.json](data/papers.json). Every arXiv paper or arXiv manifesto must also include `arxiv_id`, `submitted`, and `primary_category`, and appear in [docs/arxiv.md](docs/arxiv.md).
   - Add new core featured languages, DSLs, and decoding engines to the matching cluster table in [docs/comparison-matrix.md](docs/comparison-matrix.md), and update [docs/design-ideas.md](docs/design-ideas.md) when a new entry shifts a substantive design pattern.
   - Record reviewed-and-rejected GitHub repos in [data/discovery/seen.json](data/discovery/seen.json) so discovery scripts do not repeatedly re-surface them, and record false-positive Hacker News story IDs in [data/discovery/hn_overrides.json](data/discovery/hn_overrides.json).
5. **Style:** Keep prose direct, factual, and free of marketing hype. Avoid em dashes; use hyphens (` - `), commas, colons, or separate sentences. Never invent URLs, star counts, citation counts, or benchmark claims.

## Machine-Readable Data & Maintainer Scripts

All structured datasets and schemas live under [data/](data/README.md):

- `data/catalog.json` and `data/papers.json` (canonical JSON sources validated against `data/schema/*.schema.json`)
- `data/catalog.csv` and `data/papers.csv` (flat CSV exports including derived activity, citation, and HN columns)
- `data/snapshots/YYYY-MM-DD.json` (dated GitHub star/activity snapshots)
- `data/discovery/seen.json`, `data/discovery/hn_overrides.json`, `data/discovery/related-lists.json`, `data/discovery-queries.json`, and `data/arxiv-queries.json`
- `site/data/explorer.json` (compiled deterministic dataset powering the GitHub Pages Interactive Explorer)

All automation scripts under `scripts/` use the Python 3 standard library only:

```bash
python3 scripts/validate_data.py             # Enforce schemas, tags, cross-refs, discovery registries, and 1-to-1 Markdown parity
python3 scripts/verify_links.py --offline    # Check internal file links, heading anchors, and duplicate URLs (omit --offline for live HTTP checks)
python3 scripts/poll_github.py               # Refresh live GitHub metrics in data/catalog.json and write data/snapshots/YYYY-MM-DD.json
python3 scripts/poll_citations.py            # Refresh live paper citation counts in data/papers.json via OpenAlex (and optional S2 fallback)
python3 scripts/hn_mine.py . --refresh-hn    # Refresh per-entry Hacker News metrics in data/catalog.json and data/papers.json
python3 scripts/hn_mine.py . --report-summary --limit 20  # Report-only HN candidate mining
python3 scripts/diff_lists.py --role related # Report-only diff against curated external awesome lists
python3 scripts/discover.py                  # Search GitHub (45 queries) for uncataloged candidate repos
python3 scripts/poll_arxiv.py                # Poll arXiv API (43 queries) for uncataloged candidate papers (report-only)
python3 scripts/export.py                    # Regenerate data/catalog.csv and data/papers.csv
python3 scripts/charts.py                    # Regenerate SVG summary charts under docs/charts/
python3 scripts/build_site.py                # Regenerate site/data/explorer.json for the GitHub Pages explorer
python3 scripts/sort_markdown.py             # Re-sort README.md, docs/watchlist.md, and docs/comparison-matrix.md by activity band then stars (pass --check to verify)
```

## Listing Sort Order

All project sections in `README.md`, `docs/watchlist.md`, and `docs/comparison-matrix.md` (except Classical AOP Lineage, which stays chronological by founding year) are sorted deterministically by `scripts/sort_markdown.py` using the same activity bands as the Interactive Explorer:

1. Active within 30 days (`active-30d`): GitHub stars descending, last push descending, name A-Z
2. Active within 31-90 days (`active-90d`): GitHub stars descending, last push descending, name A-Z
3. Active within 91-365 days (`active-1y`): GitHub stars descending, last push descending, name A-Z
4. Non-GitHub active/research entries (`no-repo`): year descending, peak HN points descending, name A-Z
5. Stale (>365 days since last push): GitHub stars descending, last push descending, name A-Z
6. Archived or superseded: GitHub stars descending, name A-Z

## Verification Before Opening a Pull Request

Run from the repository root:

```bash
python3 scripts/sort_markdown.py --check
python3 scripts/build_site.py
python3 scripts/export.py
python3 scripts/charts.py
python3 scripts/validate_data.py
python3 scripts/verify_links.py
```

Ensure there are zero schema or parity errors, zero broken internal links or `#heading-anchor` references, zero duplicate primary external URLs, and zero dead (404) external URLs.
