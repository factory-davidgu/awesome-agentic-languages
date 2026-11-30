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

## Formatting Guidelines

1. **One canonical entry per project in `README.md`.** If a language spans multiple axes (for example, formal verification and capabilities), place its full entry in its primary category and add at most a brief cross-reference note in secondary sections.
2. **Entry format:**
   ```markdown
   - [Project Name](https://canonical-url) `(YYYY)` - Crisp 1-2 sentence technical description focusing on what the language or system actually does.
   ```
   Add concise status tags only when helpful: `` `[Research]` ``, `` `[Archived]` ``, `` `[Superseded]` ``, `` `[Source-Available]` ``, or `` `[Experiment]` ``.
3. **Disambiguate colliding names.** If a project shares a name with another language in this list (e.g., `Tacit` vs. `TACIT`, `PACT` vs. `Pact`), clarify the distinction in both `README.md` and `docs/taxonomy.md`.
4. **Keep Markdown and structured data in sync (required):**
   - Every new language, DSL, grammar engine, ecosystem, model, or AOP entry **must** be added to [data/catalog.json](data/catalog.json) with `"tier": "featured"` (plus a matching bullet in `README.md`) or `"tier": "watchlist"` (plus a matching bullet in [docs/watchlist.md](docs/watchlist.md)). See [data/README.md](data/README.md) for field definitions and the controlled tag vocabulary; `scripts/validate_data.py` enforces 1-to-1 parity for both tiers.
   - Every new paper or essay **must** be added to both [docs/papers.md](docs/papers.md) and [data/papers.json](data/papers.json) (and arXiv papers must also be added to [docs/arxiv.md](docs/arxiv.md) with `arxiv_id`, `submitted`, and `primary_category`).
   - Add new core languages/DSLs/engines to the matching cluster table in [docs/comparison-matrix.md](docs/comparison-matrix.md), and update [docs/design-ideas.md](docs/design-ideas.md) when a new entry shifts a substantive design pattern.
5. **Style:** Keep prose direct, factual, and free of marketing hype. Avoid em dashes; use hyphens (` - `), commas, colons, or separate sentences.

## Verification Before Submitting

Run the built-in zero-dependency verification scripts from the repository root:

```bash
python3 scripts/validate_data.py
python3 scripts/verify_links.py
```

Ensure there are zero schema/parity errors, zero broken internal file links or `#heading-anchor` references, zero duplicate primary external URLs in `README.md`, and zero dead (404) external URLs. To refresh live GitHub metrics, CSV exports, and SVG charts locally, run `python3 scripts/poll_github.py && python3 scripts/export.py && python3 scripts/charts.py`.
