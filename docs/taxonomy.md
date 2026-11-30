# Taxonomy, Inclusion Criteria & Disambiguation Guide

> **Companion docs:** [README](../README.md) | [Design Ideas](design-ideas.md) | [Comparison Matrices](comparison-matrix.md) | [Watchlist](watchlist.md) | [arXiv Papers](arxiv.md) | [Annotated Papers & Essays](papers.md)

The agentic programming-language space has expanded rapidly between 2024 and late 2026, producing overlapping terminology, colliding project names, and fast project churn. This document defines our classification axes, inclusion boundaries, name disambiguations, and status changes.

## 1. Multi-Axis Taxonomy

Rather than forcing every project into a single linear spectrum, this repository classifies agentic PLs across four orthogonal axes (while placing each entry in **one canonical primary section** in `README.md`):

### Axis A: Authoring Target & Representation
- **Graph / AST-Native Representations:** Source text is demoted to a human projection; agents query and patch typed semantic graphs or JSON ASTs directly (**Zerolang**, **X07**, **Edict**, **SEMAPRAX**, **Tacit**, inspired by **Unison**).
- **Token-Efficient & Canonical Surface Languages:** Text-based languages engineered to reduce BPE fragmentation, remove stylistic ambiguity, or fit their entire specification into a single LLM context window (**NERD**, **Codong**, **Magpie**, **ilo**, **Axis**, **TL**, **Ion**, **Tersel**).
- **Dual-Audience & Familiar Subsets:** Languages keeping Python, TypeScript, Rust, or Scala syntax to exploit pretraining priors while removing ambient authority or adding contracts (**Pydantic Monty**, **Starlark**, **Quasar**, **Jac**, **BAML**, **Thermite**, **EPFL TACIT**).

### Axis B: Execution Paradigm
- **General-Purpose Compiled Targets:** Native (LLVM, Cranelift, QBE, C) or WebAssembly binaries authored by coding agents (**Zerolang**, **MoonBit**, **NanoLang**, **Vera**, **Aver**, **Mog**, **Hale**, **TML**).
- **LLM-Integrated / Neuro-Symbolic Languages:** Languages where LLM calls, semantic types, or prompt layouts are native syntax (**BAML**, **Jac/byLLM**, **SGLang**, **POML**, **LMQL**, **PDL**, **Prompty**, **Dotprompt**, **PromptL**, **Lumen**).
- **Declarative Agent / Multi-Agent Workflow DSLs:** Graph, statechart, YAML, Markdown, or categorical wiring specs governing multi-step agent control flow (**gh-aw**, **Fabro**, **Attractor**, **Open Agent Spec**, **Salesforce Agent Script**, **Starness**, **Plumbing**).
- **Decode-Time Constraint Engines:** Grammar, automaton, SMC, and type-soundness samplers operating directly on token logits (**LLGuidance**, **XGrammar**, **Outlines**, **GBNF**, **Type-Constrained Code Gen**, **GenLM Control**, **CRANE**).

### Axis C: Trust, Verification & Security Mechanism
- **Formal Proofs & Auto-Active Contracts:** SMT solvers (Z3, CVC5), bounded model checkers (ESBMC), or proof-assistant kernels (Lean 4, Coq, Verus) verifying correctness before execution (**NanoLang**, **Vera**, **Aver**, **Thermite**, **Kōdo**, **Vow**, **Intent**, **Muro**, **Quod**).
- **Capabilities & Algebraic Effects:** Explicit effect rows, lexical capture types, host-injected functions, or authority manifests eliminating ambient authority (**EPFL TACIT**, **Jacquard**, **AILANG**, **Nova**, **Mog**, **Boruna**, **Lumen**, **Pydantic Monty**).
- **Information-Flow Control (IFC) & Provenance:** Compile-time or runtime taint labels separating trusted instructions from untrusted external/model content (**Sipar**, **Sigil**, **Shio**, **LLMbda**, **CaMeL**, **FIDES**, **APPA**).
- **Runtime Policy & ECA Guardrails:** Declarative trigger-check-enforce rules, budgets, and human approval gates (**AgentSpec**, **Lugh**, **Progent**).

### Axis D: Historical Lineage
- **Established Verification & PL Ancestors:** Pre-LLM languages serving as proof backends (**Lean 4**, **Verus**, **Dafny**, **F\***, **Quint**, **Rocq**, **TLA+**, **Isabelle**) or architectural blueprints (**Koka**, **Effekt**, **Unison**, **Roc**, **Austral**, **Flix**, **Vale**, **Endo / SES**, **Kadena Pact**).
- **Classical Agent-Oriented Programming (AOP, 1993-2010s):** Pre-LLM mentalistic, BDI, situation-calculus, and holonic agent languages (**AGENT-0**, **AgentSpeak(L)/Jason/JaCaMo**, **Golog**, **3APL/2APL**, **GOAL**, **JADE/Jadex**, **SARL**).

---

## 2. Inclusion & Exclusion Criteria

| Bucket | Included? | Criteria | Examples |
| :--- | :---: | :--- | :--- |
| **Core Agentic PLs, DSLs & Grammars** | Yes (Sections 1-6) | Standalone language, superset, canonical AST/graph format, declarative workflow/policy DSL, hermetic Code Mode subset, or grammar-constrained decoding engine with a public spec, repo, or peer-reviewed paper | Zerolang, Vera, Pydantic Monty, EPFL TACIT, BAML, gh-aw, LLGuidance |
| **Established Verification & PL Inspirations** | Yes (Section 9, labeled) | Pre-AI languages actively serving as proof-checking backends for agentic PLs or repeatedly cited as direct design ancestors | Lean 4, Verus, Dafny, Koka, Unison, Roc, Austral |
| **Adjacent Programming Models** | Yes (Section 10, labeled) | Host-language libraries (Python/TS) whose programming model acts as a distinct compiler, AST-closure, or signature-optimization paradigm | DSPy, Instructor, TypeChat, Ell, AdalFlow, SymbolicAI |
| **Classical AOP Lineage** | Yes (Section 11, labeled) | Foundational 1993-2010s AOP languages establishing beliefs, commitments, capacities/skills, and plan-repair semantics | AGENT-0, Jason/JaCaMo, Golog, 2APL, GOAL, SARL |
| **Generic Agent SDKs & Chat Frameworks** | **No** | Imperative host-language libraries wrapping LLM APIs, tool loops, or prompt strings without a distinct language, grammar, type system, or compiler paradigm | LangGraph, CrewAI, AutoGen, Agno, OpenAI Agents SDK |
| **Watchlist (Emerging, Dormant & Borderline)** | Yes (`docs/watchlist.md`) | Verified public repos/artifacts meeting domain relevance but below the featured promotion bar (early-stage <15 stars without a peer-reviewed paper or major launch, dormant >12 months, or borderline DSL/protocol overlap) | Stigi, Sever, Memelang, 303 tracked entries |
| **Unverified / Spec-Only Vaporware** | **No** | Landing pages or announcements without a verifiable public repository, working artifact, specification, or technical paper | *(Excluded)* |

### Two-Tier Model: `featured` vs. `watchlist`

To balance broad ecosystem coverage with a clean, scannable `README.md`, every entry in `data/catalog.json` carries a `tier` field:

- **`featured` (168 entries in `README.md`):** Projects with strong community traction, peer-reviewed academic backing, a canonical public specification/compiler, or distinct architectural significance (e.g., `Bend 2`, `Truss`, `ATC`, `ProofOfThought`, `Scallop`, `SudoLang`, `NeMo Guardrails (Colang)`, `Rocq`, `TLA+`).
- **`watchlist` (303 entries in `docs/watchlist.md`):** Verified public projects that are early-stage, lightly starred without a paper or notable community launch (e.g., `Stigi`, `Ken`), dormant for more than 12 months (e.g., `Sever`, `jsonformer`), or borderline against our language/framework boundary. Weekly GitHub polling (`scripts/poll_github.py`) and Hacker News mining (`scripts/hn_mine.py`) track their activity so rising projects (such as `ProofOfThought` and `Scallop`) can be promoted cleanly to `featured`.
- **`seen` (`data/discovery/seen.json`, 1,411 slugs):** Previously reviewed-and-excluded repositories (92) and unreviewed long-tail discovery candidates (1,319) recorded so `scripts/discover.py` and `scripts/diff_lists.py` do not repeatedly resurface noise while keeping review history auditable.

---

## 3. Name Disambiguation Guide

Several projects in the 2025-2026 wave share identical or near-identical names. Every entry in this repository uses explicit qualifiers where collisions exist:

| Colliding Name | Project A | Project B (and Others) | Key Difference |
| :--- | :--- | :--- | :--- |
| **Tacit / TACIT / ATC** | **[Tacit (AST-First)](https://github.com/weetster/tacit)** (`weetster/tacit`, 2026) | **[EPFL TACIT](https://github.com/lampepfl/tacit)** (`lampepfl/tacit`, CAIS '26 Best Paper) & **[ATC](https://github.com/lampepfl/atc)** (`lampepfl/atc`, 2026) | `weetster/tacit` is a standalone AST-first LLVM language with BLAKE3 hashing and dual views; EPFL TACIT is a Scala 3 capture-checking MCP safety harness, and EPFL ATC is its derivative terminal coding agent. |
| **PACT / Pact** | **[PACT (Agent Backend)](https://github.com/KikotVit/pact-lang)** (`KikotVit/pact-lang`, Apr 2026) | **[Pact (Kadena)](https://github.com/kadena-io/pact)** (`kadena-io/pact`, 2016) & **[Pact (akitaonrails)](https://github.com/akitaonrails/pact-lang)** (`akitaonrails/pact-lang`, 2026) | `KikotVit/pact-lang` is a single-binary Rust backend language with `intent`/`needs` headers and embedded MCP; Kadena Pact is an archived Turing-incomplete Lisp smart-contract language with Z3 verification; `akitaonrails/pact-lang` is Fabio Akita's AI-opinionated machine-first language experiment. |
| **Aether** | **[Aether (Google Cloud)](https://github.com/GoogleCloudPlatform/aether)** (`GoogleCloudPlatform/aether`, 2025) | Watchlist entries `masonwyatt23/aether` and `sowadalmughni/aether-lang` | Google Cloud's `aether` is an experimental LLM-first systems language, distinct from independent community experiments sharing the Aether name in `docs/watchlist.md`. |
| **Sigil** | **[Sigil](https://github.com/goodnasubi/sigil)** (`goodnasubi/sigil`, Oct 2026) | **[Sigil-Lang](https://github.com/nichobbs/sigil-lang)** (`nichobbs/sigil-lang`, 2026) | Takashi Ikeda's `goodnasubi/sigil` is a Cranelift-compiled language with exact effect-inference matching and static `Secret` IFC; `nichobbs/sigil-lang` is a separate TypeScript/WASM prototype pairing `.feature` intent specs with S-expression agent implementations. |
| **Agent Spec / AgentSpec** | **[Open Agent Specification (Agent Spec)](https://github.com/oracle/agent-spec)** (Oracle Labs, 2025) | **[AgentSpec](https://github.com/haoyuwang99/AgentSpec)** (Wang, Poskitt & Sun, ICSE 2026) | Oracle's Open Agent Spec is a portable JSON/YAML workflow/agent IR ("ONNX for agents"); ICSE 2026's AgentSpec is an ANTLR4 event-condition-action DSL for runtime safety enforcement. |
| **Loom / Lom / Lumen** | **[Lom](https://github.com/lom-lang/lom)** (Aug 2026) | **[B-IR / TBIR / Loom](https://github.com/ImJasonH/ImJasonH/blob/main/articles/llm-programming-language.md)** (Jan 2026) & **[Lumen](https://github.com/alliecatowo/lumen)** (Feb 2026) | `Lom` is a repair-native Rust/Wasm language (`lom fix`); `Loom` is the 3rd iteration of Jason Hall's experimental series; `Lumen` is a Markdown-native `.lm.md` language with algebraic effects and `grants`. |
| **Codex** | **[Cobblestone / Codex](https://github.com/damiant3/Cobblestone)** (`damiant3/Cobblestone`, Mar 2026) | OpenAI Codex (coding agent/model) | `Cobblestone / Codex` is a self-hosting literate bare-metal language with dependent/linear/effect types (canonical repo `damiant3/Cobblestone`; `damiant3/codex` is 404), unrelated to OpenAI's Codex coding agent. |
| **Marvin** | **[Marvin (Prefect)](https://github.com/PrefectHQ/marvin)** (`PrefectHQ/marvin`, 2023, featured) | **[Marvin](https://github.com/Jamination/Marvin)** (`Jamination/Marvin`, watchlist) | Prefect's `Marvin (Prefect)` (`id: "prefect-marvin"`) is a Python library for typed AI functions and structured extraction in `adjacent-programming-model`; `Jamination/Marvin` (`id: "marvin"`) is an independent experimental language tracked on `docs/watchlist.md`. |

---

## 4. Archived, Superseded & Evolving Projects (Status Log as of Nov 2026)

Fast churn is a defining feature of nascent 2024-2026 agentic languages. We track notable archival, supersession, and architectural pivots transparently:

- **[GenAIScript](https://github.com/microsoft/genaiscript)** `[Archived]` - Officially archived by Microsoft on July 24, 2026, as focus shifted toward coding agents and GitHub Agentic Workflows (`gh-aw`).
- **[X07](https://github.com/x07lang/x07)** `[Archived]` - GitHub repository marked archived (last push July 2026), detected by live GitHub polling.
- **[Pact (Kadena)](https://github.com/kadena-io/pact)** `[Archived]` - GitHub repository marked archived (last push October 2025), detected by live GitHub polling.
- **[Aether (Google Cloud)](https://github.com/GoogleCloudPlatform/aether)** `[Archived]` - GitHub repository marked archived (last push May 2026), detected by live GitHub polling.
- **[GPTScript](https://github.com/gptscript-ai/gptscript)** `[Archived]` - Acorn Labs natural-language scripting language; upstream repository is marked archived on GitHub (last push May 2026).
- **[B-IR / TBIR / Loom](https://github.com/ImJasonH/ImJasonH/blob/main/articles/llm-programming-language.md)** `(Companion Repo Linked)` - Companion prototype repository [`imjasonh/loom`](https://github.com/imjasonh/loom) linked in `data/catalog.json`.
- **[Microsoft AICI](https://github.com/microsoft/aici)** `[Superseded]` - Research prototype (last commit Jan 2025); its maintainers now point to **[LLGuidance](https://github.com/guidance-ai/llguidance)** as the actively maintained production engine.
- **[Zerolang](https://github.com/vercel-labs/zerolang)** `(Architectural Shift)` - Evolved from text-first experiments to a graph-native semantic database (`zero.graph`) with bidirectional `.0` text projections.
- **[Aver](https://github.com/jasisz/aver)** `(Backend Consolidation)` - Previously experimented with a Dafny proof backend, which was removed in favor of Lean 4 proof export bound to WASM-GC artifacts.
- **[Jacquard](https://github.com/FriendMachine/jacquard-lang)** `(Repository Move)` - Moved to `FriendMachine/jacquard-lang` (with docs at `jacquardlang.org`).
- **[Prove](https://prove-lang.org/)** `[Anti-AI Counter-Example]` - Included intentionally as an illuminating mirror: adopts the exact same formal-contract and purity-verb PL design while applying an anti-AI-training source license (Prove Source License v1.0).
- **Maintenance / Low-Activity 2023-2024 Pioneers:** **[LMQL](https://github.com/eth-sri/lmql)** (last commit May 2025), **[Priompt](https://github.com/anysphere/priompt)** (last commit Feb 2025), **[APPL](https://github.com/appl-team/appl)** (last commit Feb 2025), **[Ell](https://github.com/MadcowD/ell)** (last commit Jun 2025), **[SynCode](https://github.com/structuredllm/syncode)** (last commit Sep 2025), and **[IterGen](https://github.com/structuredllm/itergen)** (last commit Feb 2025) remain foundational references even as ecosystem momentum shifted toward production engines (**LLGuidance**, **XGrammar**, **BAML**, **Pydantic Monty**, **gh-aw**).
