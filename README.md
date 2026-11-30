# Awesome Agentic Programming Languages [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated library of nascent programming languages, DSLs, formal-verification and capability systems, constrained-decoding grammars, academic papers, and consolidated design ideas built for AI agents.

Programming languages were historically co-designed for two audiences: human authors and deterministic machines. Coding and tool-using AI agents introduce a third audience with radically different economics, strengths, and failure modes. This repository tracks the emerging PL landscape (concentrated in 2024-2026) alongside the formal methods, capability systems, and classical Agent-Oriented Programming (AOP) lineage shaping it.

> **Start Here**
> - **[Consolidated Library of Design Ideas](docs/design-ideas.md)** - Synthesis of the core patterns, trade-offs, and open problems across token efficiency, vericoding, capabilities/effects/IFC, Code Mode, semantic types, constrained decoding, and the pretraining cold-start problem.
> - **[Structured Comparison Matrices](docs/comparison-matrix.md)** - Side-by-side tables comparing languages, DSLs, verification backends, capability models, runtimes, licenses, and maturity across five clusters.
> - **[Watchlist of Emerging & Borderline Projects](docs/watchlist.md)** - 303 early-stage, dormant, and borderline agentic language projects tracked in `data/catalog.json` (`tier: "watchlist"`) and monitored weekly for promotion alongside 168 featured entries in this README (471 tracked projects total).
> - **[arXiv Papers Catalog](docs/arxiv.md)** - Dedicated chronological index of all 393 verified arXiv entries (391 papers and 2 arXiv manifestos, newest first) with submission dates, primary categories, venues, and automated report-only polling (`scripts/poll_arxiv.py`).
> - **[Annotated Paper & Essay Bibliography](docs/papers.md)** - All 394 verified academic papers (1993-2026, including 391 on arXiv) and 52 influential essays/manifestos (446 total works) with authors, venues, HN discussion counts, and key takeaways.
> - **[Taxonomy, Inclusion Criteria & Disambiguation](docs/taxonomy.md)** - Multi-axis classification, inclusion boundaries, name-collision guide (e.g., `Tacit` vs. `TACIT`, `PACT` vs. `Pact`, `Marvin` vs. `Marvin (Prefect)`, `Sigil`), and archived/renamed tracking.
> - **[Machine-Readable Catalog & Polling Scripts](data/README.md)** - Structured `data/catalog.json`, `data/papers.json`, JSON Schemas, CSV exports (with GitHub and Hacker News metrics), dated GitHub snapshots, related-list diffing, and stdlib Python polling/discovery/chart scripts.

## Contents

- [Token-Efficient, AST-First & AI-First General-Purpose Languages](#token-efficient-ast-first--ai-first-general-purpose-languages)
- [Formally Verifiable & Contract-First Agent Languages](#formally-verifiable--contract-first-agent-languages)
- [Capability, Effect, Information-Flow & Sandboxed Agent Languages](#capability-effect-information-flow--sandboxed-agent-languages)
- [LLM-Integrated & Semantic-Typed Programming Languages](#llm-integrated--semantic-typed-programming-languages)
- [Agentic Workflow & Multi-Agent DSLs](#agentic-workflow--multi-agent-dsls)
- [Constrained Decoding & Grammar-Guided Generation](#constrained-decoding--grammar-guided-generation)
- [arXiv Papers](#arxiv-papers)
- [Core Research Papers (Highlights)](#core-research-papers-highlights)
- [Influential Essays, Manifestos & Meta-Indexes](#influential-essays-manifestos--meta-indexes)
- [Established Verification Ecosystems & PL Design Inspirations](#established-verification-ecosystems--pl-design-inspirations)
- [Adjacent Programming Models](#adjacent-programming-models)
- [Classical Agent-Oriented Programming (AOP) Lineage](#classical-agent-oriented-programming-aop-lineage)
- [Watchlist (Emerging & Borderline Projects)](docs/watchlist.md)
- [Related Lists](#related-lists)
- [Contributing](#contributing)
- [License](#license)

---

## Token-Efficient, AST-First & AI-First General-Purpose Languages

Languages explicitly designed to be authored, inspected, patched, or compiled by AI agents, optimizing for canonical syntax, direct AST or semantic-graph editing, tokenizer alignment, and deterministic machine-readable repair loops.

- [Zerolang](https://github.com/vercel-labs/zerolang) `(2026)` - Graph-native language from Vercel Labs where a checked semantic graph database (`zero.graph`) replaces source text as the primary editing surface; agents submit hash-checked structural patches (`zero patch`) while humans review bidirectional `.0` text projections.
- [MoonBit](https://www.moonbitlang.com/) `(2022)` - AI-native language and Wasm/native toolchain featuring flat top-level block syntax, sound static typing, fast incremental builds, semantics-aware token sampling research, and a compiler-integrated coding agent (MoonBit Pilot).
- [NERD](https://github.com/Nerd-Lang/nerd-lang-core) `(2026)` - *No Effort Required, Done*; replaces punctuation operators with terse English keywords aligned to single BPE tokens, compiling via LLVM IR to native binaries with built-in HTTP, JSON, MCP, and LLM primitives.
- [Codong](https://github.com/brettinhere/Codong) `(2026)` - Canonical "one correct way to write everything" language whose entire specification fits under 2,000 words for zero-shot LLM authoring, emitting native binaries via Go IR with structured JSON `fix`/`retry` diagnostics.
- [Magpie](https://github.com/magpie-lang/magpie) `(2026)` - Surfaces Static Single Assignment (SSA) directly as canonical source syntax with explicit ownership/ARC, BLAKE3-keyed monomorphization, MCP tooling, and CPU/Wasm/GPU (SPIR-V, MSL, PTX, HIP, WGSL) backends.
- [With](https://github.com/withlang-dev/with) `(2026)` - Self-hosted LLVM systems language combining ownership-based memory safety, C interoperability, reproducible SDK digests, and automatically scaffolded project-level agent guidance.
- [SEMAPRAX](https://github.com/wavect/semaprax) `(2026)` - Graph-native language providing agents a typed semantic map with persistent declaration IDs and revision-bound semantic patches, backed by ownership safety, runtime contracts, and explicit capabilities targeting C11 and Wasm.
- [Edict](https://github.com/Sowiedu/Edict) `(2026)` - Parser-free language whose canonical representation is a JSON AST emitted over MCP tool calls, combining refinement types, static effect checking, Z3 SMT contract verification with structured JSON counterexamples, and a sandboxed Wasm VM.
- [ilo](https://github.com/ilo-lang/ilo) `(2026)` - Token-minimal compiled language (Cranelift JIT and Rust bytecode VM) with short fixed builtin aliases whose syntax evolves directly from measured tokenizer cost and scripted coding-agent failure sessions.
- [X07](https://github.com/x07lang/x07) `(2026)` `[Archived]` - Deterministic substrate for 100% agentic coding using canonical JSON ASTs (`x07AST`) edited via RFC 6902 JSON Patch, 646 quickfix-backed diagnostic codes, record/replay capability solve worlds, and verifiable trust certificates.
- [Tacit (AST-First)](https://github.com/weetster/tacit) `(2026)` - AST-first LLVM language with BLAKE3 content-addressed definitions, De Bruijn indices, typed `Hole` nodes for partial edits, explicit function effects, and lossless dual views (dense AI authoring view and readable human view). *(Distinct from EPFL TACIT.)*
- [Lom](https://github.com/lom-lang/lom) `(2026)` - *Language of Machine*; built specifically around the LLM generate-diagnose-repair loop with stable diagnostic codes, an axiom-governed mechanical auto-fix engine (`lom fix`), and byte-identical Rust interpreter and Wasm backends.
- [Axis](https://github.com/vmelnic/axis) `(2026)` - 12-construct backend API language designed for small local LLMs (1B-7B) using a strict LL(1) prefix-expression grammar with per-state logit masks for zero-syntax-error constrained decoding and declarative `REALM`/`CAPABILITY`/`POLICY` rules.
- [TML](https://github.com/hivellm/tml) `(2026)` - *To Machine Language*; C++20/LLVM compiled language pairing unambiguous syntax, stable refactoring IDs, and formal contracts with a native MCP server and persistent compilation daemon embedded inside the compiler binary.
- [TL](https://github.com/krdanny/tl-lang) `(2026)` - *Token Language*; token-minimal authoring syntax benchmarked at 30-60% fewer tokens than JavaScript, compiling to Node.js while a companion VS Code extension projects files as ordinary readable code for humans.
- [Ion](https://github.com/robertkarlsson2-design/ION) `(2026)` - Compact structural-primitive language (`data`, `match`, `|>`) eliminating cross-ecosystem boilerplate and transpiling with zero runtime overhead to idiomatic TypeScript, JavaScript, Python, or Java.
- [Tersel](https://github.com/JohnnyYang7/tersel) `(2026)` - *Terse + Expression Language*; pairs a canonical 1-token S-expression vocabulary with pure-by-default effect tracking, built-in contracts, a deterministic reference-counted bytecode VM, and C++17 AOT compilation.
- [B-IR / TBIR / Loom](https://github.com/ImJasonH/ImJasonH/blob/main/articles/llm-programming-language.md) `(2026)` `[Experiment]` - Influential three-iteration experiment by Jason Hall probing Unicode opcodes, control-character IR, and finally contract-oriented syntax (Loom), empirically demonstrating why naive symbol compression fights model priors.
- [Tov](https://github.com/richiemcilroy/Tov) `(2026)` - TypeScript-shaped compiled language designed for coding agents that compiles to small, fast native binaries with agent-friendly semantics.
- [Sui](https://github.com/TakatoHonda/sui-lang) `(2025)` - Token-efficient programming language optimized specifically for reliable LLM code generation with compact, regular syntax.
- [Mochi](https://github.com/mochilang/mochi) `(2025)` - Small statically typed embeddable language designed for agents, data, and AI with built-in tests and a compact bytecode VM.
- [Revia](https://github.com/regrevia/Revia) `(2026)` - Graph-first executable language and Rust toolchain for AI-native development where agents build programs and humans govern verifiable semantic graphs.
- [iyi](https://github.com/iyilang/iyi) `(2026)` - Fast statically typed language built for co-authorship between people and coding agents with concise, unambiguous syntax.
- [GlyphLang](https://github.com/GlyphLang/GlyphLang) `(2025)` - AI-optimized backend language designed for minimal token overhead and structured agent code generation.
- [Pact (akitaonrails)](https://github.com/akitaonrails/pact-lang) `(2026)` `[Experiment]` - AI-opinionated experimental language by Fabio Akita explicitly dropping human-friendliness conventions in favor of compact machine-first syntax. *(Distinct from `KikotVit/pact-lang` and Kadena Pact.)*
- [Rul](https://github.com/rul-lang/rul) `(2026)` - 128-bit binary programming language and intermediate representation for AI agents backed by a versioned specification and Zenodo DOI.
- [SLOP](https://github.com/slop-lang/slop) `(2025)` - Symbolic LLM-Optimized Programming language using terse S-expression syntax designed for LLM generation and automated verification.
- [Aether (Google Cloud)](https://github.com/GoogleCloudPlatform/aether) `(2025)` `[Archived]` - Experimental modern systems programming language from Google Cloud Platform built with LLM-first design principles.
- [Anka](https://github.com/BleBlo/Anka) `(2025)` `[Research]` - Explicit, low-ambiguity DSL for data pipelines designed for reliable zero-shot LLM code generation ([arXiv:2512.23214](https://arxiv.org/abs/2512.23214)), reporting 99.9% parse validity and +40pp multi-step accuracy over Python.

---

## Formally Verifiable & Contract-First Agent Languages

Nascent languages architected around SMT solvers (Z3, CVC5), bounded model checkers (ESBMC), proof assistants (Coq, Lean 4, Verus), and mandatory executable contracts so agents can mechanically prove correctness before code is trusted.

- [NanoLang](https://github.com/jordanhubbard/nanolang) `(2025)` - Minimal unambiguous language mandating shadow test blocks on every function, backed by a Coq-proved core (NanoCore, 193 zero-axiom theorems) and a process-isolated NanoISA bytecode VM with unforgeable capabilities.
- [Vera](https://github.com/aallan/vera) `(2026)` - Nameless typed De Bruijn slot syntax (`@Int.0`) eliminating variable-shadowing bugs, with mandatory Z3-discharged `requires`/`ensures` contracts, explicit algebraic effects (including typed LLM inference), and Wasm/WASI P2 compilation.
- [Aver](https://github.com/jasisz/aver) `(2026)` - Pairs explicit signature effects, inline decision blocks, and colocated `verify` blocks with Lean 4 proof export, binding kernel-checked sidecar certificates cryptographically to compiled WebAssembly GC artifacts.
- [Thermite](https://github.com/Corvidae-Coding-Projects/Thermite) `(2026)` - Rust-based contract-first systems language requiring `req`, `ens`, `fx`, `inv`, and `dec` clauses verified across Verus and Lean 4/CVC5 tiers, compiling `fx` effect declarations directly into Linux `seccomp` runtime confinement.
- [Cobblestone / Codex](https://github.com/damiant3/Cobblestone) `(2026)` - Self-hosting literate bare-metal language (x86-64 without OS/libc, ARM64, RISC-V, Wasm) with dependent, linear, and effect types, inline proof blocks, capability security, and a byte-identical bootstrap fixed-point gate.
- [Kōdo](https://github.com/rfunix/kodo) `(2026)` - Unambiguous LL(1) language combining Z3 SMT contracts and linear ownership with compiler-enforced provenance gates (`@authored_by`, `@confidence`, `@reviewed_by`) that block compilation of low-confidence AI code until human sign-off.
- [Vow](https://github.com/vow-lang/vow) `(2026)` - Self-hosted Cranelift-compiled language discharging preconditions, postconditions, and loop invariants via ESBMC bounded model checking, emitting structured JSON counterexamples for CEGIS repair loops alongside a compiler-synced agent skill.
- [Intent](https://github.com/lhaig/intent) `(2026)` - Self-hosted contract-explicit language linking natural-language `intent` blocks to Z3-verified function contracts and entity invariants, compiling a single `.intent` file to Rust native binaries, JavaScript, and WebAssembly.
- [Muro](https://github.com/murolang/muro) `(2026)` - Explicit affine dependent type theory where AI agents write every type, motive, and proof without fragile inference heuristics, enforcing a compiler-checked `spec`/`evidence`/`run` erasure wall targeting Elixir (BEAM), C, and JS.
- [Quod](https://github.com/quod-lang/quodlang) `(2026)` - Z3-verified pure-by-default language that prevents LLM specification reward-hacking (`ensures true`) through a compiler-enforced specification-completeness checker requiring explicit `loose` equivalence clauses for intentional nondeterminism.
- [Prove](https://prove-lang.org/) `(2026)` `[Anti-AI Counter-Example]` - Human-authored formal-contract language using intent verbs to enforce purity/IO separation, refinement types, and checked `explain` blocks, notable as an architectural mirror applying an anti-AI-training source license.
- [Bend 2](https://github.com/bendlang/bend) `(2023 / 2026)` - Massively parallel dependently typed language (HVM/CPU/GPU lineage; moved from `HigherOrderCO/Bend`) repositioned to block AI mistakes via `LAWS.bend` invariants that the compiler demands proofs for on every edit.
- [Truss](https://github.com/finiteloop/truss) `(2026)` - Prototype language by Bret Taylor designed for agent-written software where packages declare formally verified behavioral and effect contracts and providers ship `package.proof` evidence checked during compilation.
- [Fai](https://github.com/Krzysztof-Cieslak/fai) `(2026)` - Strict pure ML/F#-family language designed for humans and AI agents with explicit effects, contracts, and native compilation.
- [ProofOfThought](https://github.com/DebarghaG/proofofthought) `(2024)` `[Research]` - Neurosymbolic reasoning DSL and compiler ([arXiv:2409.17270](https://arxiv.org/abs/2409.17270)) translating natural-language problems via LLMs into a JSON-based Z3 specification checked by the Z3 SMT solver.

---

## Capability, Effect, Information-Flow & Sandboxed Agent Languages

Languages, type-checked harnesses, and hermetic execution subsets enforcing least-privilege authority: algebraic effects, capture checking, deterministic taint/information-flow control (IFC) against prompt injection, budget grants, and sub-millisecond sandboxes.

- [Pydantic Monty](https://github.com/pydantic/monty) `(2026)` - Minimal, secure Python 3.14 subset interpreter written from scratch in Rust for Code Mode agent execution with sub-millisecond startup, zero ambient OS/FS/network authority, serializable execution snapshots, and Wasm support.
- [EPFL TACIT](https://github.com/lampepfl/tacit) `(2026)` - *Tracked Agent Capabilities In Types* (CAIS '26 Best Paper); MCP safety harness where agents write Scala 3 with experimental capture checking so the compiler statically prevents capability forgery, budget overruns, and pure-scope data exfiltration. *(See also the TACIT-derived terminal coding agent [ATC](https://github.com/lampepfl/atc) below.)*
- [Mog](https://github.com/voltropy/mog) `(2026)` - Statically typed, embeddable native language ("typed Lua with async I/O and host-controlled capabilities") compiling in-process via safe-Rust QBE (`rqbe`), with a complete ~3,200-token reference spec for safe agent plugins and hooks.
- [Jacquard](https://github.com/FriendMachine/jacquard-lang) `(2026)` - Content-addressed language requiring algebraic effect rows on every function signature, enforced at runtime as a CLI authority manifest so human reviewers audit canonical diffs and capabilities rather than full implementations.
- [Hale](https://github.com/hale-lang/hale) `(2026)` - Organizes software as a closed hypergraph of isolated state-owning `locus` components communicating only over declared typed `topic` buses, delivering lock-free, race-free native/Wasm concurrency with compiler-checked architectural invariants.
- [AILANG](https://github.com/sunholo-data/ailang) `(2025)` - Purely functional, row-polymorphic Hindley-Milner language with capability-gated effects (`IO`, `FS`, `Net`, `Clock`, `AI`) enabled via CLI `--caps`, inline contracts, deterministic replay, and per-effect failure traces for agent self-repair.
- [Nova](https://github.com/nv-lang/nova) `(2026)` - Native C-compiled language placing algebraic side effects (`Db`, `Net`, `Io`, `Time`) in function signatures for human review, paired with `consume` deterministic resource cleanup and structured M:N fibers without `async`/`await` coloring.
- [Boruna](https://github.com/escapeboy/boruna) `(2026)` - Deterministic capability-safe `.ax` language and Rust bytecode VM for auditable AI workflows where every side effect is policy-gated, replayable, and logged into offline-verifiable, hash-chained tamper-evident evidence bundles.
- [Kujo](https://github.com/kujolang/kujo) `(2026)` - Local-first Rust scripting language and bytecode VM built for AI-native automation, featuring runtime capability controls, replayable AI calls, and machine-readable diagnostics for coding agents.
- [Sakura Lang](https://github.com/icantcodefyi/sakuralang) `(2026)` - Rust-implemented agent-first language centered on "the signature is the contract," pairing an explicit signature effect system with structured diagnostics optimized for edit-check loops.
- [Sigil](https://github.com/goodnasubi/sigil) `(2026)` - Cranelift-compiled language requiring `intent`, `requires`, `ensures`, and exact-match `effects` headers on every function, plus a static `Secret` type for information-flow control against data exfiltration. *(Distinct from `nichobbs/sigil-lang`.)*
- [PACT (Agent Backend)](https://github.com/KikotVit/pact-lang) `(2026)` - Single-binary Rust language combining mandatory `intent` and `needs` effect headers and sum-typed errors (`-> User or NotFound`) with bundled HTTP, WAL SQLite, LSP, and an embedded 5-tool MCP server. *(Distinct from Kadena Pact.)*
- [Lumen](https://github.com/alliecatowo/lumen) `(2026)` - Markdown-native (`.lm.md`) statically typed Rust/Wasm language combining algebraic effects, declarative `grants` (token budgets, timeouts, allowed domains), compile-time `@deterministic` checking, and first-class `pipeline`/`machine`/`memory` constructs.
- [Sipar](https://github.com/osimmoapies/sipar) `(2026)` - Deterministic runtime information-flow control (taint tracking) language labeling every model/web/MCP value with its origin (`untrusted:ai`, `untrusted:mcp`), enforcing `allow` capability allowlists, mandatory `trust`/`approve` sanitization, and MCP tool pinning.
- [Shio](https://github.com/pratikkp24/shio) `(2026)` - Python-compiling agent governance language enforcing a plan-before-read architecture and data-provenance checks on tool arguments, producing signed `run`/`hold`/`deny` decisions against indirect prompt injection.
- [Lugh](https://github.com/Ashutosh3142857/lugh-lang) `(2026)` - Policy-, budget-, and human-approval-enforcing agent language shipping an MCP policy proxy (`npx lugh-lang protect`) for gating coding-agent tool calls in Claude Code, Cursor, and VS Code.
- [Pel](https://arxiv.org/abs/2505.13453) `(2025)` `[Research]` - CMU Lisp-family orchestration language enforcing capability control directly at the constrained-decoding grammar level, paired with static dependency auto-parallelization and Common Lisp-style REPeL restart recovery.
- [Quasar](https://arxiv.org/abs/2506.12202) `(2025)` `[Research]` - UPenn (COLM 2026) code-action language transpiling a familiar Python subset into an effect-separated IR that unlocks automatic tool parallelization, conformal-prediction reliability bounds, and approval-gated side effects.
- [Cloudflare Code Mode & Dynamic Workers](https://blog.cloudflare.com/code-mode/) `(2025)` - Industry "Code Mode" paradigm synthesizing typed TypeScript `.d.ts` APIs from large MCP catalogs and executing LLM-written orchestration scripts inside disposable millisecond-startup V8 isolates with capability-scoped bindings.
- [Starlark](https://github.com/bazelbuild/starlark) `(2018)` - Hermetic, deterministic Python-dialect language (originally for Bazel; also [starlark-rust](https://github.com/meta/starlark-rust)) widely adopted in 2025-2026 agent sandboxes such as [Larkin](https://github.com/jakewins/larkin) for zero-ambient-I/O and blinded opaque-handle execution.
- [Dogwood](https://github.com/dogwood-policy/dogwood) `(2026)` - Governance policy language for AI agents and tool calls combining Cedar-compatible authorization policies with temporal conditions (`since`, `formerly`, `once`) and aggregations.
- [Guardians](https://github.com/metareflection/guardians) `(2026)` `[Research]` - Reference implementation of Erik Meijer's "Guardians of the Agents" model where an LLM emits a symbolic plan checked by static taint analysis and security-label verifiers before execution.
- [Zapcode](https://github.com/TheUncharted/zapcode) `(2026)` - Minimal sandboxed TypeScript interpreter written in Rust (~2 microsecond cold start) for executing AI-generated Code Mode tool scripts safely.
- [ATC (Agent with Tracked Capabilities)](https://github.com/lampepfl/atc) `(2026)` `[Research]` - EPFL LAMP terminal coding agent derived from **EPFL TACIT**: the agent writes Scala 3 snippets against a capability-typed API compiled under capture checking and safe mode before execution.
- [Endo / SES (Hardened JavaScript)](https://github.com/endojs/endo) `(2019)` - Hardened JavaScript (SES) and Compartment runtime enforcing object-capability confinement for untrusted modules, providing the language-level ocap baseline underlying JavaScript agent sandboxes.

---

## LLM-Integrated & Semantic-Typed Programming Languages

Standalone languages, supersets, and prompt-native DSLs/markup languages where LLM inference, semantic types, prompt structures, or multi-turn generation are first-class syntactic primitives. *(See also: [Lumen](#capability-effect-information-flow--sandboxed-agent-languages) for Markdown-native effect-checked workflows.)*

- [BAML](https://github.com/BoundaryML/baml) `(2023)` - Statically typed prompt-function DSL evolved into a full agentic language with no `any`, runtime-persistent types, typed errors, green threads, Schema-Aligned Parsing (SAP), and native SDK codegen for 7 host languages.
- [Jac & byLLM](https://github.com/jaseci-labs/jac) `(2023)` - Python-superset language introducing Object-Spatial Programming (`node`, `edge`, `walker`) and Meaning-Typed Programming (`by llm()`), where the compiler derives prompts and typed parsers directly from AST and type semantics.
- [SGLang](https://github.com/sgl-project/sglang) `(2023)` - Structured Generation Language co-designing an embedded multi-call frontend (`gen`, `select`, `fork`, `join`) with a high-throughput serving runtime featuring RadixAttention prefix-tree KV-cache reuse and compressed FSM decoding.
- [Microsoft POML](https://github.com/microsoft/poml) `(2025)` - *Prompt Orchestration Markup Language*; HTML/XML-inspired prompt markup (`<role>`, `<task>`, `<table>`, `<img>`) with decoupled CSS-like presentation stylesheets, templating control flow, and VS Code diagnostics.
- [LMQL](https://github.com/eth-sri/lmql) `(2023)` - Pioneering ETH Zurich SQL/Python-inspired query language interleaving prompt holes, Python control flow, and declarative `where` decoding constraints compiled into eager token masks.
- [Priompt](https://github.com/anysphere/priompt) `(2023)` - JSX/TSX declarative prompt-layout DSL from Anysphere (Cursor) assigning numeric priorities to prompt components so a binary-search renderer packs the highest-priority context into a hard token budget.
- [Prompty](https://github.com/microsoft/prompty) `(2024)` - Portable Markdown-plus-YAML-frontmatter `.prompty` asset format from Microsoft bundling model config, typed I/O schemas, tools, and Jinja2/Mustache templates with v2 cross-language runtimes (Python, TS, Rust, C#).
- [Dotprompt](https://github.com/google/dotprompt) `(2024)` - Google's polyglot `.prompt` executable template language combining YAML frontmatter, Handlebars helpers (`{{role}}`, `{{media}}`, `{{history}}`), and Picoschema shorthand for JSON Schema.
- [PDL](https://github.com/IBM/prompt-declaration-language) `(2024)` - *Prompt Declaration Language*; IBM Research YAML-based declarative language keeping prompt text explicit while tracking implicit conversation context accumulation, typed block schemas, and embedded code/tool execution.
- [APPL](https://github.com/appl-team/appl) `(2024)` - Python-embedded prompt programming language using `@ppl` lexical prompt scopes, automatic string-to-prompt accumulation, asynchronous `StringFuture` parallelism, and docstring-to-tool schema conversion.
- [PromptL](https://github.com/latitude-dev/promptl) `(2024)` - Purpose-built prompt templating and chaining language combining YAML headers, message tags, JS-like control flow, and `<step>` multi-turn chains compiled via a universal WebAssembly module.
- [LLMON](https://arxiv.org/abs/2603.22519) `(2026)` `[Research]` - IBM Research LLM-native semantic markup language formalizing composable structural tags at both input and output model boundaries to make prompt-response interfaces statically analyzable.
- [GenAIScript](https://github.com/microsoft/genaiscript) `(2024)` `[Archived]` - Microsoft's JS/TS prompt and file-automation scripting DSL (`$`, `def`, `defTool`, `defSchema`, `defAgent`), archived in July 2026 in favor of coding agents and GitHub Agentic Workflows.
- [Grace](https://github.com/Gabriella439/grace) `(2024)` - Typed functional prompt-engineering programming language by Gabriella Gonzalez for composing model prompts, structured schemas, and automated prompt chains.
- [Marsha](https://github.com/alantech/marsha) `(2023)` - Functional, higher-level English-based specification language compiled into tested Python programs via LLMs.
- [Chaos](https://github.com/Cattmonkey/ChaosIntelligence) `(2026)` `[Source-Available]` - Agent-native functional language treating AI agents as first-class callable values with a CLI, Web IDE, and goal-driven execution.
- [Corvid](https://github.com/Micrurus-Ai/Corvid-lang) `(2026)` - Full-stack language where humans and AI agents share statically checked typed actions across UI, backend, and model calls.
- [BlendSQL](https://github.com/parkervg/blendsql) `(2023)` - Query language blending SQLite/SQL with local language models over structured and unstructured data under constrained output types.
- [FACET](https://github.com/rokoss21/facet-compiler) `(2025)` - Rust compiler and runtime for the FACET specification: a deterministic DSL replacing ad-hoc prompt assembly with typed schemas and a policy engine.
- [Convo-Lang](https://github.com/convo-lang/convo-lang) `(2024)` - Conversational prompt programming language with npm runtime and VS Code tooling for authoring multi-turn LLM interactions and tool workflows.
- [MOL](https://github.com/crux-ecosystem/mol-lang) `(2026)` - Cognitive programming language with auto-tracing pipelines designed for AI and RAG workflows.
- [Sema](https://github.com/sema-lisp/sema) `(2026)` - Rust-implemented Lisp dialect integrating first-class LLM primitives directly into the language evaluator.
- [Dana](https://github.com/aitomatic/dana) `(2025)` - Domain-Aware Neurosymbolic Agent (Dana): an agent-native programming language combining symbolic workflows with domain-specialized LLM reasoning.
- [SudoLang](https://github.com/paralleldrive/sudolang) `(2023)` - Natural-language-inspired pseudocode programming language for collaborating with LLMs using interfaces, constraints, and structured state blocks.
- [LOTUS](https://github.com/lotus-data/lotus) `(2024)` `[Research]` - Stanford/UC Berkeley declarative semantic-operator programming model extending DataFrames with LLM-powered `sem_filter`, `sem_join`, `sem_agg`, and `sem_map` primitives.
- [LLaMPPL](https://github.com/genlm/llamppl) `(2023)` `[Research]` - MIT Probabilistic Computing language embedded in Python for steering LLM generation with hard constraints and Sequential Monte Carlo inference ([arXiv:2306.03081](https://arxiv.org/abs/2306.03081)); sibling of GenLM Control.

---

## Agentic Workflow & Multi-Agent DSLs

Declarative agent specifications, graph/statechart workflow languages, runtime policy-enforcement DSLs, and typed multi-agent coordination languages. *(See also: [Boruna](#capability-effect-information-flow--sandboxed-agent-languages) and [Pel](#capability-effect-information-flow--sandboxed-agent-languages) for capability-enforced workflow/orchestration languages.)*

- [GitHub Agentic Workflows (`gh-aw`)](https://github.com/github/gh-aw) `(2025)` - Markdown-plus-YAML-frontmatter DSL for "Continuous AI" repository automation declaring triggers, least-privilege permissions, MCP allowlists, and safe outputs, compiled into hardened GitHub Actions workflows.
- [Fabro](https://github.com/fabro-sh/fabro) `(2026)` - Open-source Rust coding-agent harness using Graphviz `digraph` workflows (node shapes select agent, shell, or human-approval handlers) paired with CSS-like stylesheets for per-node model routing and budgets.
- [StrongDM Attractor](https://github.com/strongdm/attractor) `(2026)` - Popularized structured `NLSpec` specifications-as-source and a Graphviz DOT pipeline DSL for non-interactive software-factory coding agents, defining composable pipeline, coding-loop, and LLM-client specs.
- [Open Agent Specification (Agent Spec)](https://github.com/oracle/agent-spec) `(2025)` - Oracle Labs framework-agnostic declarative JSON/YAML IR ("ONNX for agents") defining portable ReAct agents, typed data/control Flows, and MCP tools runnable across WayFlow, LangGraph, CrewAI, and AutoGen.
- [PromptScript](https://github.com/mrwogu/promptscript) `(2025)` - "Prompt-as-Code" policy and instruction DSL with inheritance, linting, and security checks compiling one auditable source of rules, skills, and MCP configs to 50+ coding agents.
- [Salesforce Agent Script](https://github.com/salesforce/agentscript) `(2025)` - Open schema-driven hybrid declarative/imperative language with persistent state variables, topics, actions, deterministic lifecycle hooks, formal spec, linters, compilers, and LSP tooling.
- [Microsoft Agent Framework Declarative Workflows](https://learn.microsoft.com/en-us/agent-framework/workflows/declarative) `(2025)` - Schema-validated YAML workflow DSL uniting Semantic Kernel and AutoGen multi-agent patterns (handoffs, approvals, typed state, tool bindings) across .NET, Python, and Go runtimes.
- [AgentSpec](https://github.com/haoyuwang99/AgentSpec) `(2025)` `[Research]` - ICSE 2026 ANTLR4-parsed event-condition-action DSL (`rule ... trigger ... check ... enforce ...`) for deterministic runtime safety enforcement over LLM tool-use, code-execution, and embodied actions.
- [AgentLang](https://github.com/agentlang-ai/agentlang) `(2025)` `[Source-Available]` - Declarative enterprise modeling language co-defining strongly typed data entities, events, RBAC policies, and LLM agents with automatic MCP server/tool generation.
- [Starness](https://github.com/starness-dev/starness) `(2026)` - Code-first typed Starlark statechart DSL in Rust enabling pre-run static verification and visual inspection of deterministic agent harnesses with native MCP and ACP integrations.
- [PayPal Declarative Agent Workflow Language](https://arxiv.org/abs/2512.19769) `(2025)` `[Research]` - Industry-specified polyglot declarative workflow DSL decoupling tool routing, data sources, and control flow from host code across Java, Python, and Go backends at sub-100ms orchestration overhead.
- [Plumbing](https://arxiv.org/abs/2602.13275) `(2026)` `[Research]` - Categorical wiring language based on symmetric monoidal categories that types communication channels and control ports *between* opaque agents to enforce institutional compartmentalization and adversarial review topologies.
- [Weft](https://github.com/WeaveMindAI/weft) `(2026)` - Programming language and framework for AI orchestrations modeling tasks as compiler-checked graphs of scoped LLM, agent, human, and API nodes.
- [OpenProse](https://github.com/openprose/prose) `(2026)` - Structured natural-language workflow DSL for authoring repeatable, reviewable multi-step AI agent procedures.
- [Pipelex](https://github.com/Pipelex/pipelex) `(2025)` `[Source-Available]` - Declarative language (`.plx`/MTHDS, Elastic-2.0) for repeatable typed AI workflows authored by coding agents and exposed as runnable MCP methods.
- [AINL](https://github.com/sbhooley/ainativelang) `(2026)` - AI Native Language turning open-ended model conversations into structured, repeatable typed workflows.
- [Barnum](https://github.com/barnum-circus/barnum) `(2026)` - Parallel asynchronous workflow language orchestrating AI agents as explicit state machines with scoped context.
- [Skillscript](https://github.com/sshwarts/skillscript) `(2026)` - Small declarative language, compiler, and sandboxed runtime for authoring composable AI agent workflows.
- [Agen](https://github.com/BlinkDL/Agen) `(2026)` `[Experiment]` - Minimalist rule-based language by BlinkDL (RWKV) using compact UTF-8 symbol syntax for agent loops and state machines.
- [Turn](https://github.com/ekizito96/Turn) `(2026)` `[Research]` - Compiled programming language and sovereign runtime for secure distributed AI agents, backed by [arXiv:2603.08755](https://arxiv.org/abs/2603.08755).
- [NeMo Guardrails (Colang)](https://github.com/NVIDIA-NeMo/Guardrails) `(2023)` - NVIDIA programmable guardrails toolkit shipping Colang (1.0 and 2.0), an event-driven modeling language for dialog rails, action gating, and multi-agent flows.
- [GPTScript](https://github.com/gptscript-ai/gptscript) `(2024)` `[Archived]` - Acorn Labs natural-language scripting language mixing plain-English LLM instructions with executable tool blocks, parameter schemas, and CLI invocations.

---

## Constrained Decoding & Grammar-Guided Generation

Token-level grammar, regex, context-free grammar (CFG), probabilistic, and static-type decoding engines that enforce formal language structure directly during LLM sampling.

- [LLGuidance](https://github.com/guidance-ai/llguidance) `(2024)` - High-speed Rust Earley-parser and lexer-derivative decoding engine (~50us/token on 128k vocabularies) supporting Lark CFGs, full JSON Schema, and regexes; powers Guidance, vLLM, SGLang, llama.cpp, and OpenAI structured outputs.
- [XGrammar](https://github.com/mlc-ai/xgrammar) `(2024)` - Production C++/Python pushdown-automaton CFG and structural-tag engine overlapping adaptive token-mask caches with GPU execution across vLLM, SGLang, TensorRT-LLM, and MLC LLM.
- [Outlines & Outlines-Core](https://github.com/dottxt-ai/outlines) `(2023)` - Pioneered O(1) FSM-indexed constrained decoding over subword vocabularies for regexes, JSON Schema, Pydantic models, and Lark CFGs, backed by its Rust core ([outlines-core](https://github.com/dottxt-ai/outlines-core)) and pluggable engines.
- [Guidance](https://github.com/guidance-ai/guidance) `(2023)` - Pythonic interleaved generation language combining stateful prompt strings, `select()`, regexes, token healing, and composable `@guidance` grammars backed by LLGuidance.
- [GBNF (`llama.cpp`)](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md) `(2023)` - *GGML Backus-Naur Form*; de facto standalone `.gbnf` context-free grammar format extending BNF with character classes and quantifiers for local sampler-level enforcement in `llama.cpp`.
- [SynCode](https://github.com/structuredllm/syncode) `(2024)` `[Research]` - Sound and complete CFG decoding framework using an offline DFA Mask Store to resolve tokenizer-vs-lexer boundary mismatches across full programming-language grammars (Python, Go, Java, SQL).
- [Formatron](https://github.com/Dan-wanna-M/formatron) `(2024)` - Embeddable Rust/Python constrained-decoding plugin (`kbnf` Earley dynamic pruning) providing a fluent formatter DSL over Transformers, vLLM, ExLlamaV2, and RWKV.
- [GenLM Control](https://github.com/genlm/genlm-control) `(2025)` - MIT Probabilistic Computing library reframing constrained decoding as Sequential Monte Carlo (SMC) posterior inference over composable hard syntactic and soft semantic `Potential` functions.
- [Type-Constrained Code Generation](https://github.com/eth-sri/type-constrained-code-generation) `(2025)` `[Research]` - ETH Zurich SRI & UC Berkeley (PLDI 2025) engine constructing prefix automata from formal TypeScript typing rules to enforce static type soundness during decoding, cutting type errors by over 50%.
- [IterGen](https://github.com/structuredllm/itergen) `(2024)` `[Research]` - Symbol-level bidirectional CFG generation (`forward`, `backward`, `view`) over KV caches, allowing agent programs to verify partial parse trees semantically and rewind cleanly to prior grammar symbols.
- [CRANE](https://github.com/uiuc-focal-lab/CRANE) `(2025)` `[Research]` - Adaptive hybrid decoding strategy alternating between unconstrained chain-of-thought reasoning windows and strictly grammar-constrained output segments to preserve reasoning expressivity.
- [Microsoft AICI](https://github.com/microsoft/aici) `(2024)` `[Superseded]` - *Artificial Intelligence Controller Interface*; pioneered sandboxed WebAssembly controllers running inside inference servers between every token step; superseded in production by LLGuidance.
- [Constrained Diffusion (ETH SRI)](https://github.com/eth-sri/constrained-diffusion) `(2025)` `[Research]` - ETH SRI research engine enforcing context-free grammar constraints during diffusion LLM generation.
- [LM Format Enforcer](https://github.com/noamgat/lm-format-enforcer) `(2023)` - Character-level parser and token-masking library enforcing JSON Schema, regex, and CFG constraints across vLLM, TGI, and Hugging Face Transformers.
- [transformers-CFG](https://github.com/epfl-dlab/transformers-CFG) `(2023)` `[Research]` - EPFL DLAB EBNF context-free grammar constrained decoding extension for Hugging Face Transformers supporting incremental Earley parsing.
- [GrammarLLM](https://github.com/misaelmongiovi/grammarllm) `(2025)` `[Research]` - Grammar-constrained natural-language and structured generation library backed by an ACL Findings 2025 paper.

*Notable algorithmic landmarks (paper-only): [DOMINO](https://arxiv.org/abs/2403.06988) (ICML 2024, subword-aligned speculative constrained decoding) and [GreatGramma](https://arxiv.org/abs/2502.05111) (2025, 17.7x faster CFG preprocessing via grammar-aware token-prefix indexing).*

---

## arXiv Papers

This repository maintains a dedicated chronological catalog of **393 verified arXiv entries** (391 academic papers and 2 arXiv manifestos) across `cs.PL`, `cs.SE`, `cs.AI`, `cs.CL`, `cs.CR`, `cs.LO`, and `cs.LG` in **[docs/arxiv.md](docs/arxiv.md)** (newest first, with submission dates, primary categories, venues, and takeaways), synchronized with [`data/papers.json`](data/papers.json) and monitored via [`scripts/poll_arxiv.py`](scripts/poll_arxiv.py) (43 curated queries).

Below are 20 standout arXiv breakthroughs complementing the 20 landmark highlights in the next section:

- [Airlock: Robust Sandboxing and Governance of Rogue Agents](https://arxiv.org/abs/2611.31010) `(2026-11-23, cs.CR)` - Pairs each agent VM with an Arm-CCA hardware-isolated Airlock VM mediating all storage and network I/O with tamper-proof audit logs.
- [Cache the Knowledge, Not Just the Prompt: Dynamic Datalog as the Action Language for LLM Agents](https://arxiv.org/abs/2611.29709) `(2026-11-22, cs.PL, AICCC 2026)` - Uses a dynamic Datalog REPL as the agent action language, combining prompt caching with incremental rule reuse to cut output tokens by 23-82% over SQL and Python.
- [Sightline: Calibrated Data-Flow Summaries for LLM-Integrated Applications](https://arxiv.org/abs/2611.26221) `(2026-11-19, cs.PL)` - Static taint and data-flow summaries for LLM-integrated programs calibrated against empirically measured LLM semantic propagation.
- [Tether: Verified Stateful Policy Engine for System-Level Monitoring of Agents](https://arxiv.org/abs/2611.25599) `(2026-11-19, cs.CR)` - Compiles temporal safety policies into a formally verified stateful monitor intercepting agent syscalls and tool invocations.
- [CompCert4Lean: Porting a Verified C Compiler to Lean in Six Weeks with Parallel Coding Agents](https://arxiv.org/abs/2611.21084) `(2026-11-16, cs.PL)` - Demonstrates parallel coding agents translating a large formally verified C compiler into Lean 4 under machine-checked proof obligations.
- [Verified but Vacuous: Three Failure Surfaces of LLM-Driven Verified Code Generation](https://arxiv.org/abs/2611.05590) `(2026-11-03, cs.AI)` - Classifies vacuous specifications, assumed axioms, and mismatched problem semantics that let broken LLM code pass formal verifiers.
- [AGDecode: Semantic Attribute Grammar Derivatives for Safety-Constrained Decoding of Large Language Models](https://arxiv.org/abs/2610.36105) `(2026-10-26, cs.SE)` - Enforces context-sensitive semantic and safety constraints at decode time via derivatives of attribute grammars.
- [FlashScript: Compiling Recurring Agent Workflows into Reusable Neuro-Symbolic Programs](https://arxiv.org/abs/2610.33876) `(2026-10-24, cs.HC)` - Distills recurring agent trajectories into deterministic reusable neuro-symbolic programs that cut input tokens by ~70x and eliminate drift.
- [Agents as Software: A Programming Languages Agenda for Agent Reliability](https://arxiv.org/abs/2609.32198) `(2026-09-26, cs.PL, Onward! at SPLASH 2026)` - Lays out a PL research roadmap treating agents as software artifacts requiring effect systems, contracts, and compositional verification.
- [Djinnlang: Higher-Level Programming by Unambiguous Specification with an LLM in the Compiler](https://arxiv.org/abs/2609.23954) `(2026-09-21, cs.PL)` - Self-hosting specification language where an LLM inside the compiler synthesizes Dafny implementations plus proofs of correctness and unambiguity.
- [ETAS: An Effect-Typed Language for Agent Systems](https://arxiv.org/abs/2607.17780) `(2026-07-20, cs.PL)` - Rust-implemented effect-typed agent language with compiler-checked trace specs and static effect summaries cutting input tokens by 67.8%.
- [Token Budgets: An Empirical Catalog of 63 LLM-Agent Budget-Overrun Incidents, with an Affine-Typed Rust Mitigation as a Case Study](https://arxiv.org/abs/2606.04056) `(2026-06-02, cs.SE)` - Catalogs 63 real-world token-budget runaway failures and demonstrates affine types in Rust for compile-time resource-budget enforcement.
- [$\lambda_A$: A Typed Lambda Calculus for LLM Agent Composition](https://arxiv.org/abs/2604.11767) `(2026-04-13, cs.PL)` - Coq-mechanized typed lambda calculus with oracle calls and bounded ReAct fixpoints that embeds five agent frameworks and catches structural bugs across 835 GitHub repos.
- [Statically Contextualizing Large Language Models with Typed Holes](https://arxiv.org/abs/2409.00921) `(2024-09-02, cs.PL, OOPSLA 2024)` - Pairs Hazel's typed-hole live language server with ChatLSP to feed token-efficient, semantically local static type context to coding LLMs.
- [Language-Based Agent Control](https://arxiv.org/abs/2605.12863) `(2026-05-13, cs.PL)` - Introduces Language-Based Agent Control (LBAC), applying programming-language semantics and language-based security to govern agent execution.
- [XGrammar-2: Dynamic and Efficient Structured Generation Engine for Agentic LLMs](https://arxiv.org/abs/2601.04426) `(2026-01-07, cs.AI, ACM CAIS 2026)` - Adds first-class tag-triggered structure switching and fine-grained mask reuse across heterogeneous agentic output structures.
- [Open Agent Specification (Agent Spec): A Unified Representation for AI Agents](https://arxiv.org/abs/2510.04173) `(2025-10-05, cs.AI)` - Defines Oracle Labs' portable declarative agent and workflow IR enabling cross-framework agent reuse and interoperability.
- [AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents](https://arxiv.org/abs/2503.18666) `(2025-03-24, cs.AI, ICSE 2026)` - Introduces a lightweight trigger-check-enforce DSL for deterministic runtime safety interception across tool-using and embodied agents.
- [Prompt Orchestration Markup Language](https://arxiv.org/abs/2508.13948) `(2025-08-19, cs.HC)` - Formalizes Microsoft POML, separating structured prompt components, data bindings, and presentation styling for maintainable LLM orchestration.
- [Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030) `(2024-02-01, cs.CL, ICML 2024)` - Introduces CodeAct, unifying agent tool calling into executable Python code actions for up to 20% higher task success over JSON/text formats.

See **[docs/arxiv.md](docs/arxiv.md)** for all **393 verified arXiv entries** grouped by theme (newest first).

---

## Core Research Papers (Highlights)

Twenty landmark papers illustrating the major technical trajectories. For the complete **394-paper annotated bibliography** (446 total works including 52 essays), see **[docs/papers.md](docs/papers.md)**; for the chronological **393-entry arXiv catalog**, see **[docs/arxiv.md](docs/arxiv.md)**.

### Language Designs & Agent Calculi
- [The LLMbda Calculus: AI Agents, Conversations, and Information Flow](https://arxiv.org/abs/2602.20064) `(2026)` - Call-by-value agent calculus with first-class conversations, dynamic IFC labels, and a machine-checked Lean noninterference proof over an executable harness blocking 1,294/1,296 prompt-injection attacks.
- [LACUNA: Safe Agents as Recursive Program Holes](https://arxiv.org/abs/2605.28617) `(2026)` - Models agent steps as typed recursive holes `agent[T](task)` statically checked for types, capabilities, and data-flow bounds before execution.
- [MTP: A Meaning-Typed Language Abstraction for AI-Integrated Programming](https://arxiv.org/abs/2405.08965) `(OOPSLA 2025)` - Formalizes Meaning-Typed Programming (`by llm()`) in Jac, showing 3.2x faster task completion and 45% fewer LOC without manual prompt strings.
- [PPDL: LLM-Based Flows as Probabilistic Programs](https://arxiv.org/abs/2608.05234) `(ICML 2026)` - Extends PDL into a probabilistic programming language separating workflow logic from inference-time scaling strategies.
- [LLM-as-Code: Agentic Programming for Agent Harness](https://arxiv.org/abs/2606.15874) `(KDD 2026 AgenticSE)` - Inverts control so host programs own deterministic looping/branching while confining LLMs to scoped adaptive calls in a call-tree DAG.

### Token Efficiency, Diagnostics & Empirical PL Studies
- [AI Coders Are Among Us: Rethinking Programming Language Grammar Towards Efficient Code Generation](https://arxiv.org/abs/2404.16333) `(ISSTA 2024)` - Introduces AI-oriented AST-isomorphic grammar (`SimPy`), cutting Python token usage by 10.4-13.5% with lossless round-tripping.
- [CODESTRUCT: Code Agents over Structured Action Spaces](https://arxiv.org/abs/2604.05407) `(ACL 2026)` - Replaces brittle text diffs with syntax-validated AST edits, cutting SWE-Bench Verified token use by 12-38% while boosting Pass@1.
- [The Best Programming Language for Tokenmaxxing](https://arxiv.org/abs/2607.22807) `(2026)` - Full-trajectory study across Python, Java, Rust, and OCaml proving failed compile-retry loops dominate total token cost far more than surface verbosity.
- [Type-Error Ablation and AI Coding Agents](https://arxiv.org/abs/2606.01522) `(2026)` - Controlled ablation by Krishnamurthi & Flatt proving agents repair code significantly better with *more* detailed compiler diagnostics (e.g., unification stacks) than terse human-oriented errors.
- [AgentScript-Eval: Benchmarking LLMs and Agents for Code Generation in an Enterprise DSL](https://arxiv.org/abs/2611.13183) `(NeurIPS 2026 Workshop)` - Quantifies the zero-pretraining cold-start cliff (0% zero-shot authoring from scratch) and shows compile-edit loops plus concise domain docs drive ~2x gains.

### Formal Verification, Vericoding & Semantic Decoding
- [A benchmark for vericoding: formally verified program synthesis](https://arxiv.org/abs/2509.22908) `(2025)` - Coins "vericoding" across 12,504 specs (Dafny 82%, Verus/Rust 44%, Lean 27%) and tracks DafnyBench jumping from 68% to 96% in one year.
- [AutoVerus: Automated Proof Generation for Rust Code](https://arxiv.org/abs/2409.13082) `(OOPSLA 2025)` - Multi-agent proof synthesis automatically verifying >90% of 150 non-trivial Verus/Rust tasks.
- [Intent Formalization: A Grand Challenge for Reliable Coding in the Age of AI Agents](https://arxiv.org/abs/2603.17150) `(2026)` - Identifies translating human intent into validated formal specs (without circularity or spec gaming) as the decisive bottleneck once proof generation scales.
- [Decode-Time Grammars (`gproj`)](https://arxiv.org/abs/2607.18357) `(2026)` - Dynamically instantiates environment-indexed grammar fragments mid-stream to prove *No-Ghost soundness* and eliminate hallucinated identifiers in low-resource DSLs.
- [Semantic Prefix Oracles for LLM Decoding](https://arxiv.org/abs/2609.35425) `(2026)` - Enforces scope and typing rules inside Earley decoding under formally validated safe-pruning contracts (+15.2pt over syntax-only decoding).

### Capabilities, Information-Flow Control & Vision
- [Defeating Prompt Injections by Design (CaMeL)](https://arxiv.org/abs/2503.18813) `(2025)` - Compiles user queries into restricted Python plans with runtime provenance capabilities isolating untrusted data in a tool-less quarantined LLM.
- [Securing AI Agents with Information-Flow Control (FIDES)](https://arxiv.org/abs/2505.23643) `(2025)` - Formalizes dynamic confidentiality/integrity lattice IFC with selective variable hiding for LLM agent planners.
- [APPA: Recoverable Information-Flow Control for Real-World LLM Agents](https://arxiv.org/abs/2607.24625) `(2026)` - Solves monotone taint poisoning at MCP gateways via gradual security typing and disposable tainted child trajectories exiting through schema-attested channels.
- [Ghost in the Agent (NeuroTaint)](https://arxiv.org/abs/2604.23374) `(2026)` - Exposes implicit semantic taint and cross-session memory leaks missed by purely syntactic IFC, introducing TaintBench (400 scenarios).
- [Agentic AI Software Engineers: Programming with Trust](https://cacm.acm.org/opinion/agentic-ai-software-engineers-programming-with-trust/) `(CACM 2026)` - Frames "programming with trust" via combined LLM agents, static analysis, and formal verification as software engineering's post-scale paradigm.

---

## Influential Essays, Manifestos & Meta-Indexes

Selected essays shaping the agentic PL debate. See **[docs/papers.md](docs/papers.md#part-2-essays-manifestos--technical-posts-52-works)** for all 52 verified essays, manifestos, and technical posts.

- [agentlanguages.dev](https://agentlanguages.dev/) `(2026)` - Community catalog tracking 50+ nascent agent-designed languages across syntactic/representational, verification/semantic, and orchestration camps.
- [A Language For Agents](https://lucumr.pocoo.org/2026/2/9/a-language-for-agents/) `(Armin Ronacher, Feb 2026)` - Enumerates concrete PL traits coding agents thrive on (local reasoning, greppable context-free syntax, `Result` types, minimal diffs) and traits they fight (heavy macros, implicit re-exports).
- [Evolving programming languages in the AI era](https://dashbit.co/blog/evolving-ai-era) `(José Valim, Sep 2026)` - Argues agents shift PL priorities toward stronger compiler guarantees, queryable program databases over human LSPs, and rich runtime observability over step-debuggers.
- [Prediction: AI will make formal verification go mainstream](https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html) `(Martin Kleppmann, Dec 2025)` - Explains how LLMs invert formal-methods economics: proof generation becomes cheap while proof checking stays mechanically incorruptible.
- [LLMs are making formal software verification feasible at a much larger scale](https://www.anthropic.com/research/formal-verification) `(Anthropic & Theorem, 2026)` - Production evidence proving crash/memory safety at RISC-V assembly level across 123 open-source libraries (239 entry points), finding bugs missed by trillions of test runs.
- [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) `(Simon Willison, Jun 2025)` - Formulates the security invariant (private data + untrusted content + external communication) driving PL-level capability and IFC designs.
- [AI Models Need a Virtual Machine](https://blog.sigplan.org/2025/08/29/ai-models-need-a-virtual-machine/) `(ACM SIGPLAN Blog, Aug 2025)` - Calls for replacing ad-hoc agent harnesses with a standardized governed VM treating LLM inference as one instruction under OS-grade isolation.
- [Prompts are Programs](https://blog.sigplan.org/2024/10/22/prompts-are-programs/) `(ACM SIGPLAN Blog, Oct 2024)` - Early SIGPLAN call to bring typing, modularity, versioning, and compiler toolchains to LLM prompts.
- [What's going on with program verification?](https://blog.sigplan.org/2026/11/17/whats-going-on-with-program-verification/) `(Noam Zilberstein, ACM SIGPLAN Blog, Nov 2026)` - Examines the 2026 industrial surge in AI-driven formal verification across Theorem, Harmonic, and Anthropic.
- [What Makes a Programming Language AI-First? My Case for Clojure](https://adamtornhill.substack.com/p/what-makes-a-programming-language) `(Adam Tornhill, Nov 2026)` - Counterpoint to the static-types-first camp advocating homoiconic S-expressions, immutability, compact context footprints, and instant REPL feedback.
- [So You Want to Build a Mainstream Formally Verifiable Language](https://danilafe.com/blog/verifiable_language/) `(danilafe, Nov 2026)` - Engineering guide mapping logical foundations (SMT vs. dependent types vs. separation logic), proof automation, and gradual verification adoption.
- [What's the Best Programming Language for Coding Agents? (pl-tokens)](https://danluu.com/pl-tokens/) `(Dan Luu, 2026)` - Empirical measurement of token efficiency versus correctness across mainstream languages, weighing surface token count against retry and debugging cost.
- [Why Go Is an Ideal Language for AI-Assisted Software Engineering](https://developers.googleblog.com/why-go-is-an-ideal-language-for-ai-assisted-software-engineering/) `(Google Go Team, 2026)` - Mainstream-vendor counterpoint arguing that Go's small orthogonal spec, canonical formatting, fast compilation, and explicit errors already deliver what coding agents need.
- [OCaml's Module Language Is the Perfect Fit for Agentic Programming](https://anil.recoil.org/notes/ocaml-modules-agentic) `(Anil Madhavapeddy, 2026)` - Argues that OCaml module signatures (`.mli`) and functors provide clean, machine-checkable specification boundaries for delegating implementation modules to coding agents.
- [I Built a Programming Language That LLMs Can't Use](https://blog.picheta.me/post/killswitch-lang/) `(Dominik Picheta, 2026)` - Companion essay to KillSwitch demonstrating which syntactic and semantic inversions systematically defeat LLM priors, illuminating what makes languages agent-friendly by contrast.

---

## Established Verification Ecosystems & PL Design Inspirations

Mature verification languages anchoring the 2024-2026 "vericoding" wave (and serving as proof backends for nascent agentic languages), alongside pre-AI PL designs repeatedly borrowed for effects, content-addressed ASTs, and capability isolation.

### Verification Backends & Ecosystems
- [Lean 4](https://github.com/leanprover/lean4) - Dependently typed functional language and minimal trusted proof kernel anchoring VERINA, LeanCopilot, Lean4Agent, and proof export from Aver and Thermite.
- [Verus](https://github.com/verus-lang/verus) - Z3 SMT formal verification directly in Rust (`spec`/`proof`/`exec` modes), powering AutoVerus, AlphaVerus, VeruSAGE-Bench, and Thermite's systems backend.
- [Dafny](https://github.com/dafny-lang/dafny) - Auto-active Boogie/Z3 contract language leading LLM vericoding pass rates (82% on Vericoding Benchmark, 96% on DafnyBench) and inspiring Quod's completeness checks.
- [F\*](https://github.com/FStarLang/FStar) - Unifies dependent types, refinement types, Z3 automation, and Dijkstra monads for effectful verification; theoretical blueprint for combining refinements and effects.
- [Quint](https://github.com/quint-co/quint) - Typed modern TLA+ specification language and Apalache model checker; Informal Systems ships the Quint LLM Kit and MCP Server for verified distributed protocols.
- [Rocq (formerly Coq)](https://github.com/rocq-prover/rocq) - Interactive theorem prover and dependently typed functional language widely targeted by LLM proof synthesis, Cobblestone, CoqPilot, and verified Rust pipelines.
- [TLA+ (TLC & Toolbox)](https://github.com/tlaplus/tlaplus) - Formal specification language and TLC model checker for concurrent and distributed systems, increasingly targeted by LLM spec generation and protocol repair agents.
- [Isabelle](https://github.com/isabelle-prover/mirror-isabelle) - Generic interactive proof assistant (Isabelle/HOL, [isabelle.in.tum.de](https://isabelle.in.tum.de/)) used as a primary verification backend for whole-proof LLM synthesis systems such as Baldur.

### PL Design Inspirations
- [Koka](https://github.com/koka-lang/koka) - Pioneered practical row-polymorphic algebraic effects and handlers; the single most borrowed effect-system blueprint across Vera, Jacquard, AILANG, Nova, and Lumen.
- [Unison](https://github.com/unisonweb/unison) - Immutable content-addressed AST database with algebraic abilities; direct inspiration for Zerolang, Tacit, Jacquard, and SEMAPRAX eliminating fragile text diffs.
- [Roc](https://github.com/roc-lang/roc) - Enforces a strict pure-application vs. host-platform capability split with fast compilation and structured diagnostics; widely cited as an accidental blueprint for sandboxed agent code.
- [Austral](https://github.com/austral/austral) - Combines linear types with a linear `RootCapability` passed explicitly down the call tree to eliminate ambient authority without GC or borrow-checker complexity.
- [Flix](https://github.com/flix/flix) - Pairs algebraic effects and Boolean effect formulas with first-class Datalog constraints and local regions; academic reference for combining static effect inference with policy logic.
- [Vale](https://github.com/ValeLang/Vale) - Explores generational references, region borrowing, and "Fearless FFI" isolation as a lower-friction systems memory model for untrusted or agent-authored code.
- [Pact (Kadena)](https://github.com/kadena-io/pact) `[Archived]` - Turing-incomplete Lisp smart-contract language combining built-in Z3 formal verification with scoped managed capabilities (`defcap`/`require-capability`). *(Distinct from `KikotVit/pact-lang` and `akitaonrails/pact-lang`.)*
- [KillSwitch](https://github.com/dom96/KillSwitch) `(2026)` `[Counter-Example]` - Deliberately anti-LLM esoteric programming language built to expose model priors and break coding agents; useful design counterexample paired with Dominik Picheta's analysis essay.
- [Effekt](https://github.com/effekt-lang/effekt) `(2020)` - University of Tübingen research language pairing lexical effect handlers, capability-passing style, and lightweight effect polymorphism; cited alongside Koka and Flix for capability-safe effect tracking.

---

## Adjacent Programming Models

> *Scope note: These projects are implemented as libraries inside Python or TypeScript rather than standalone languages with independent syntax, but each defines a distinct language-like programming model (declarative signatures, AST closure hashing, compiler-in-the-loop repair, or differentiable graphs) that heavily influences agentic PLs.*

- [DSPy](https://github.com/stanfordnlp/dspy) - Stanford declarative programming model replacing prompt strings with typed Signatures, composable Modules (`ReAct`, `CodeAct`), and metric-driven Optimizers that compile prompts and weights.
- [Instructor](https://github.com/567-labs/instructor) - Turns Pydantic/Zod data schemas and custom validators into executable LLM output contracts with automated validation-error retry loops across six host languages.
- [TypeChat](https://github.com/microsoft/TypeChat) - Microsoft library using native TypeScript interfaces (and a JSON mini-program AST, `TypeChatJsonProgram`) with `tsc` compiler diagnostics in a bounded repair loop.
- [Ell](https://github.com/MadcowD/ell) - Python Language Model Program decorator paradigm performing static and dynamic AST lexical-closure hashing for automatic Git-like prompt versioning.
- [AdalFlow](https://github.com/SylphAI-Inc/AdalFlow) - PyTorch-inspired `Component`/`Parameter` computation-graph model supporting textual auto-differentiation (`LLM-AutoDiff`) across multi-step agent pipelines.
- [SymbolicAI](https://github.com/ExtensityAI/symbolicai) - Neuro-symbolic Python expression language overloading algebraic and logical operators over `Symbol` objects with `@contract` pre/post-condition verification.
- [Flint](https://github.com/microsoft/flint-chart) `(2026)` - Microsoft declarative visualization language and MCP server enabling AI agents to author expressive, human-editable chart specifications.
- [Marvin (Prefect)](https://github.com/PrefectHQ/marvin) `(2023)` - Prefect Python library turning typed function signatures and Pydantic models into LLM-backed AI functions and structured extractors. *(Distinct from the watchlist Marvin language, `Jamination/Marvin`.)*
- [magentic](https://github.com/jackmpcollins/magentic) `(2023)` - Decorator-based Python programming model (`@prompt`, `@chatprompt`) turning typed function signatures into structured LLM calls and tool-using streams.
- [TOON](https://github.com/toon-format/toon) `(2025)` - *Token-Oriented Object Notation*; compact indentation-and-tabular data format engineered to cut LLM prompt token usage versus JSON and widely benchmarked in token-efficiency studies.
- [Scallop](https://github.com/scallop-lang/scallop) `(2023)` `[Research]` - PLDI 2023 neurosymbolic differentiable Datalog programming language combining discrete symbolic reasoning with neural/LLM perception pipelines.

---

## Classical Agent-Oriented Programming (AOP) Lineage

> *Historical context (1993-2010s): Three decades before LLMs, AI and PL researchers built dedicated AOP languages with first-class beliefs, commitments, speech acts, capabilities, and organizational norms. Many 2024-2026 agentic abstractions rediscover and neuralize these foundations.*

- [AGENT-0](https://www.sciencedirect.com/science/article/pii/0004370293900349) `(1993)` - Yoav Shoham's founding AOP paper and prototype introducing agents defined by explicit beliefs, capabilities, commitments (`COMMIT`), and speech-act messaging (`INFORM`, `REQUEST`).
- [AgentSpeak(L) / Jason & JaCaMo](https://github.com/jason-lang/jason) `(1996 / 2004)` - Operationalizes Belief-Desire-Intention (BDI) reasoning as reactive Prolog-like plans with provenance-annotated beliefs and plan-failure recovery; [JaCaMo](https://github.com/jacamo-lang/jacamo) adds CArtAgO tool artifacts and Moise organizational norms.
- [Golog / ConGolog / IndiGolog](https://github.com/ai-krml-uoft/indigolog) `(1997)` - Situation-calculus cognitive robotics languages mixing imperative control with non-deterministic logical plan search, prioritized concurrency, and online sensing.
- [3APL & 2APL](https://link.springer.com/article/10.1007/s10458-008-9036-y) `(1999 / 2008)` - Utrecht BDI languages separating declarative beliefs/goals from imperative plans via explicit plan-generation (`PG-rules`) and runtime plan-repair (`PR-rules`) rules.
- [GOAL](https://www.goalapl.dev/) `(2000)` - Declarative rule-based cognitive agent language conditioning action-selection rules directly on beliefs and persistent achievement goals with explicit action pre/postconditions.
- [JADE & Jadex](https://github.com/actoron/jadex) `(1998)` - Industrial FIPA-ACL multi-agent middleware ([JADE](https://gitlab.com/jade-project/jade)) and BDI Active Components runtime (Jadex / [Jadex V](https://github.com/actoron/jadex-v)) standardizing agent discovery and interaction protocols.
- [SARL](https://github.com/sarl/sarl) `(2014)` - Statically typed JVM agent-oriented language cleanly separating abstract `capacity` interfaces, pluggable `skill` implementations, `event` buses, and holonic `space` contexts.

---

## Related Lists

Curated external catalogs and topic-specific awesome lists that complement this repository (monitored via `data/discovery/related-lists.json` and `scripts/diff_lists.py`):

- [aallan/agentlanguages](https://github.com/aallan/agentlanguages) ([agentlanguages.dev](https://agentlanguages.dev/)) - Community catalog of languages designed for AI agents.
- [robertdevore/awesome-ai-programming-languages](https://github.com/robertdevore/awesome-ai-programming-languages) - Curated index of AI programming languages, DSLs, and adjacent programming models.
- [Saibo-creator/Awesome-LLM-Constrained-Decoding](https://github.com/Saibo-creator/Awesome-LLM-Constrained-Decoding) - Papers and libraries on grammar-guided and constrained LLM decoding.
- [JGalego/awesome-vericoding](https://github.com/JGalego/awesome-vericoding) - Formally verified code authored by humans and AI agents: provers, tools, and papers.
- [dckc/awesome-ocap](https://github.com/dckc/awesome-ocap) - Canonical list of object-capability languages, runtimes, and capability security resources.
- [imaurer/awesome-llm-json](https://github.com/imaurer/awesome-llm-json) - Reference index of structured JSON generation libraries and constrained models for LLMs.
- [arjan/awesome-agent-sandboxes](https://github.com/arjan/awesome-agent-sandboxes) - Code-execution sandboxes, microVMs, and Wasm runtimes for AI agents.

---

## Contributing

Contributions, corrections, newly launched languages, and recent papers are welcome. Featured entries must be added to both `README.md` and `data/catalog.json` (`tier: "featured"`), watchlist entries to `docs/watchlist.md` and `data/catalog.json` (`tier: "watchlist"`), and papers/essays to `docs/papers.md` (and `docs/arxiv.md` if on arXiv) plus `data/papers.json`, enforced by `python3 scripts/validate_data.py`. Please read [CONTRIBUTING.md](CONTRIBUTING.md), [data/README.md](data/README.md), and [docs/taxonomy.md](docs/taxonomy.md) before opening a pull request.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related or neighboring rights to this work under [CC0 1.0 Universal](LICENSE).
