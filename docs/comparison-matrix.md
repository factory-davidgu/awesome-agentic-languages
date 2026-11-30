# Structured Comparison Matrices

> **Companion docs:** [README](../README.md) | [Design Ideas](design-ideas.md) | [Annotated Papers & Essays](papers.md) | [Taxonomy & Disambiguation](taxonomy.md)

Side-by-side comparison of the 86 core nascent programming languages, DSLs, sandboxed subsets, and constrained-decoding engines cataloged in `README.md`, grouped into five scannable clusters. All facts, licenses, and maturity labels were verified from primary sources as of November 30, 2026.

## Contents

- [Table 1: Token-Efficient, AST-First & AI-First General-Purpose Languages](#table-1-token-efficient-ast-first--ai-first-general-purpose-languages)
- [Table 2: Formally Verifiable & Contract-First Agent Languages](#table-2-formally-verifiable--contract-first-agent-languages)
- [Table 3: Capability, Effect, Information-Flow & Sandboxed Agent Languages](#table-3-capability-effect-information-flow--sandboxed-agent-languages)
- [Table 4: LLM-Integrated Languages & Agentic Workflow DSLs](#table-4-llm-integrated-languages--agentic-workflow-dsls)
- [Table 5: Constrained Decoding & Grammar-Guided Engines](#table-5-constrained-decoding--grammar-guided-engines)

---

## Table 1: Token-Efficient, AST-First & AI-First General-Purpose Languages

| Language | Year | Primary Mechanism | Verification / Safety | Capability / Effect Model | Runtime / Target | License | Maturity |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| [Zerolang](https://github.com/vercel-labs/zerolang) | 2026 | Semantic graph DB (`zero.graph`) + `.0` text projection | Hash-checked structural patches, static types, ownership | Explicit capabilities & effects in graph | Native (ELF/Mach-O/PE), Wasm | Apache-2.0 | Experimental / Active |
| [MoonBit](https://www.moonbitlang.com/) | 2022 | Flat-block AI-native PL + MoonBit Pilot agent | Sound static types, exhaustive match, executable specs | Structured concurrency, WASI Component isolation | Wasm-GC, JS, Native (C / LLVM) | Apache-2.0 (core) | Production / Active |
| [NERD](https://github.com/Nerd-Lang/nerd-lang-core) | 2026 | Single-BPE-token English keywords replacing punctuation | Static compilation via C bootstrap + LLVM | Built-in MCP & LLM runtime primitives (no static effect rows) | LLVM IR -> Native (`clang`) | Apache-2.0 | Alpha / Working |
| [Codong](https://github.com/brettinhere/Codong) | 2026 | Single canonical form + <2,000-word AI spec | Static typing, explicit `?` errors, JSON repair hints | None statically enforced | Go IR -> Native (`go build`) | MIT | Early / Working |
| [Magpie](https://github.com/magpie-lang/magpie) | 2026 | SSA-as-source-syntax + BLAKE3 monomorphization | Static SSA typing, ownership/ARC, MPIR verifier | Deterministic build focus | LLVM (Native), Wasm, GPU (SPIR-V/MSL/PTX/HIP/WGSL) | MIT | Early / Working (v0.1) |
| [With](https://github.com/withlang-dev/with) | 2026 | Self-hosted systems PL with scaffolded agent guidance | Ownership memory safety, borrow checking | Explicit mutability (`[]mut T`) | LLVM -> Native | MIT | Active / Self-hosted |
| [SEMAPRAX](https://github.com/wavect/semaprax) | 2026 | Typed semantic graph map + revision-bound patches | Ownership safety, static types, runtime contracts | Explicit capabilities in PL & runtime | Native (C11), Core Wasm, Browser | Apache-2.0 | Beta (v0.10.1) |
| [Edict](https://github.com/Sowiedu/Edict) | 2026 | Parser-free JSON AST authored over MCP | Refinement types + Z3 SMT contracts + JSON counterexamples | Static effect rows (`pure`/`reads`/`writes`/`io`/`fails`) + Wasm sandbox | Wasm (sandboxed Node.js VM) | MIT | Alpha / Working |
| [ilo](https://github.com/ilo-lang/ilo) | 2026 | Empirically token-minimal fixed aliases | Static typing, agent-session regression suite | None statically enforced | Cranelift JIT / Native + Rust VM | MIT | Experimental / Working |
| [X07](https://github.com/x07lang/x07) | 2026 | Canonical JSON AST (`x07AST`) + RFC 6902 Patch | XTAL spec-first tests, `x07 verify`, trust certificates | Deterministic record/replay solve worlds & budgets | Native (via C), Wasm | Apache-2.0 / MIT | Active / Working |
| [Tacit (AST-First)](https://github.com/weetster/tacit) | 2026 | Content-addressed AST + dual AI/human views + De Bruijn | Strong static typing, typed `Hole` nodes | Explicit effects in function signatures | LLVM IR -> Native (x86_64 Linux) | Apache-2.0 / MIT | Working (v0.7.10) |
| [Lom](https://github.com/lom-lang/lom) | 2026 | Repair-loop PL + axiom-governed `lom fix` | Auto-apply safety axiom, byte-identical dual backends | Dynamic (no static effect system) | Rust interpreter + Wasm | Apache-2.0 | Active (v1.7.0) |
| [Axis](https://github.com/vmelnic/axis) | 2026 | 12-construct LL(1) prefix grammar + logit masks | Zero-syntax-error constrained decoding + schema checks | Declarative `REALM`, `CAPABILITY`, `POLICY` | Rust `axum`/`sqlx` interpreter + SQL/OpenAPI codegen | MIT | Early / Working |
| [TML](https://github.com/hivellm/tml) | 2026 | Unambiguous C++20/LLVM PL + embedded compiler MCP | Formal contracts, integrated test/fuzz/coverage | Deterministic compilation & stable refactoring IDs | Embedded LLVM -> Native | Apache-2.0 | Active / Working |
| [TL](https://github.com/krdanny/tl-lang) | 2026 | 30-60% token-reduced JS + readable VS Code projection | Transpilation syntax/semantic checks | None | JavaScript (Node.js) | Unspecified | Experimental |
| [Ion](https://github.com/robertkarlsson2-design/ION) | 2026 | Compact structural primitives (`data`, `match`, `|>`) | Static structural type checking | None | Transpiles to TS, JS, Python, Java | License file present | Experimental |
| [Tersel](https://github.com/JohnnyYang7/tersel) | 2026 | Canonical 1-token S-expression vocabulary | Static types, built-in contracts & unit tests | Pure-by-default effect tracking | Ref-counted bytecode VM + C++17 AOT | MIT | Experimental |
| [B-IR / TBIR / Loom](https://github.com/ImJasonH/ImJasonH/blob/main/articles/llm-programming-language.md) | 2026 | 3-iteration probe: Unicode IR -> control chars -> contracts | Evolved to pre/postconditions & stable error codes | None | Python bootstrap -> ARM64 asm | Article / Prototype | Experiment |

---

## Table 2: Formally Verifiable & Contract-First Agent Languages

| Language | Year | Primary Verification Engine | Contract / Proof Mechanism | Capability / Effect Model | Runtime / Target | License | Maturity |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| [NanoLang](https://github.com/jordanhubbard/nanolang) | 2025 | Coq (NanoCore: 193 zero-axiom theorems) | Mandatory shadow test blocks per function | Process-isolated NanoISA VM, unforgeable capabilities, trap journal | C, NanoISA VM, Wasm, LLVM, PTX, RISC-V | Apache-2.0 | Active (v4.x) |
| [Vera](https://github.com/aallan/vera) | 2026 | Z3 SMT + verified runtime-trap fallback | Mandatory `requires`/`ensures`, nameless De Bruijn slots (`@Int.0`), `E541`/`E543` audits | Explicit algebraic effects incl. typed LLM inference | Wasm (core, browser, WASI P2) | MIT | Active (PyPI) |
| [Aver](https://github.com/jasisz/aver) | 2026 | Lean 4 proof export | Colocated `verify` blocks + Lean-checked sidecar certificates bound to WASM-GC | Explicit signature effects + deterministic record/replay | Bytecode VM, Rust, Wasm-GC, Lean 4 | MIT | Active / Working |
| [Thermite](https://github.com/Corvidae-Coding-Projects/Thermite) | 2026 | Verus + Lean 4 / CVC5 + bounded checking | Mandatory `req`, `ens`, `inv`, `dec`, assurance manifests | Mandatory `fx` clauses compiled into Linux `seccomp` filters | Rust -> Native Linux / freestanding | MIT | Research Prototype |
| [Cobblestone / Codex](https://github.com/damiant3/Cobblestone) | 2026 | Dependent, linear & effect types + inline proofs | Byte-identical self-compilation fixed-point CI gate | Effect types + bare-metal capability security | Bare-metal x86-64/ARM64/RISC-V, PTX, SPIR-V, Wasm | Unspecified | Active / Self-hosted |
| [Kōdo](https://github.com/rfunix/kodo) | 2026 | Z3 SMT + LL(1) grammar | `requires`/`ensures` + compiler-enforced `@confidence`/`@reviewed_by` human gates | Linear ownership (`own`/`ref`), explicit intent blocks | Native binaries (self-hosted parser) | MIT | Alpha (v1.13.0) |
| [Vow](https://github.com/vow-lang/vow) | 2026 | ESBMC bounded model checking | Function contracts & invariants emitting JSON counterexamples for CEGIS loops | Contract-centric | Cranelift -> Native (C for ESBMC) | MIT | Working (v0.11.0, self-hosted) |
| [Intent](https://github.com/lhaig/intent) | 2026 | Z3 SMT (`intentc verify`) | Mandatory contracts, entity invariants, linked `intent` blocks, stage3 fixpoint | Contract & invariant centric | Rust native, JS, Wasm | Apache-2.0 | Working (v0.4.0, self-hosted) |
| [Muro](https://github.com/murolang/muro) | 2026 | Explicit affine dependent type theory | Zero-inference explicit types/motives/proofs + `spec`/`evidence`/`run` erasure wall | Affine resources + explicit host-effect crossings | Elixir (BEAM), C, JS | MIT | Active / Early (v0.22.x) |
| [Quod](https://github.com/quod-lang/quodlang) | 2026 | Bundled Z3 SMT | Contracts, termination + **spec-completeness checker** (`loose` clauses) | Pure-by-default; explicit passed capability values | Python, C# | Apache-2.0 | Early / Working (v0.7) |
| [Prove](https://prove-lang.org/) | 2026 | Refinement types + static contracts | Intent verbs separating pure/IO + checked `explain` blocks *(anti-AI license)* | Verb-encoded IO & structured concurrency | Python bootstrap -> C -> Native | Prove Source v1.0 (anti-AI) / Apache-2.0 | Stable (v1.3.2) |

---

## Table 3: Capability, Effect, Information-Flow & Sandboxed Agent Languages

| Language | Year | Primary Safety Mechanism | Effect / Capability / IFC Model | Verification / Auditability | Runtime / Target | License | Maturity |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| [Pydantic Monty](https://github.com/pydantic/monty) | 2026 | Sub-ms Rust Python 3.14 subset sandbox | Zero ambient authority; host-injected capability functions & mounts | Memory-safe Rust VM, resource caps, serializable snapshots | Rust, Python, JS/TS, Wasm | MIT | Active / Production-oriented |
| [EPFL TACIT](https://github.com/lampepfl/tacit) | 2026 | Scala 3 static capture checking (MCP harness) | Capture-checked lexical capabilities, deny-by-default, budgets | Static compiler soundness preventing forgery & exfiltration | JVM / Scala 3 via MCP | Apache-2.0 | Research / Active (CAIS '26 Best Paper) |
| [Mog](https://github.com/voltropy/mog) | 2026 | Embeddable typed native plugin sandbox | Host-granted capabilities governing all async I/O | Static typing, ~3,200-token reference spec | Native via safe-Rust QBE (`rqbe`) | MIT | Active / Working |
| [Jacquard](https://github.com/FriendMachine/jacquard-lang) | 2026 | Algebraic effect rows + content-addressed diffs | Runtime CLI authority manifest denying undeclared effects | Exact probabilistic simulation via handlers, canonical approvals | OCaml checker + Native via C | Apache-2.0 | Active / Working |
| [Hale](https://github.com/hale-lang/hale) | 2026 | Closed component hypergraph (`locus` + `topic`) | Isolated state ownership + declared typed pub/sub channels | Compiler-checked architecture, race-free, GenMC-checked substrate | LLVM 18 -> Native, Wasm | Apache-2.0 | Active (v0.36+) |
| [AILANG](https://github.com/sunholo-data/ailang) | 2025 | Row-polymorphic pure functional Hindley-Milner | Capability-gated effects (`IO`, `FS`, `Net`, `Clock`, `AI`) via `--caps` | Inline `requires`/`ensures`, deterministic replay, per-effect traces | Go runtime -> Native, Wasm | Apache-2.0 | Active (v0.64.1) |
| [Nova](https://github.com/nv-lang/nova) | 2026 | Signature-visible algebraic effects + `consume` | Algebraic effects (`Db`, `Net`, `Io`, `Time`) in signatures | Static effect checking + deterministic resource cleanup | C -> Native (M:N fibers) | MIT / Apache-2.0 | Early / Working |
| [Boruna](https://github.com/escapeboy/boruna) | 2026 | Deterministic capability-safe `.ax` bytecode VM | Policy-gated LLM/HTTP/DB/FS effects + human approval gates | Hash-chained, tamper-evident offline-verifiable evidence bundles | Custom Rust bytecode VM | MIT | Stable (v4.2.0) |
| [Kujo](https://github.com/kujolang/kujo) | 2026 | Local-first automation VM + replayable AI calls | Runtime capability controls enforced by VM | Deterministic replay of recorded AI calls + machine diagnostics | Rust bytecode VM + interpreter | MIT | Active (v1.10.0) |
| [Sakura Lang](https://github.com/icantcodefyi/sakuralang) | 2026 | "Signature is the contract" explicit effects | Explicit signature effect system | Static signature/contract checking + structured diagnostics | Rust toolchain (npm) | MIT / Apache-2.0 | Early / Active |
| [Sigil](https://github.com/goodnasubi/sigil) | 2026 | Exact-match effect inference + `Secret` IFC | Mandatory `intent`/`requires`/`ensures`/`effects` + static `Secret` taint | Compiler rejects any inferred/declared effect mismatch | Cranelift -> Linux x86-64 + SIR | MIT | Working / Early |
| [PACT (Agent Backend)](https://github.com/KikotVit/pact-lang) | 2026 | Single-binary backend PL + `needs` headers | Explicit `intent` & `needs` effect lists + sum-typed errors | Typed errors-as-values + embedded 5-tool MCP server | Rust interpreter (HTTP + SQLite + LSP) | MIT | Working / Early |
| [Lumen](https://github.com/alliecatowo/lumen) | 2026 | Markdown-native `.lm.md` + `@deterministic` | Algebraic effects + handlers + declarative `grants` (tokens/domains) | Static types + compile-time determinism checks | LIR bytecode -> Rust VM, Wasm | MIT | Working / Early |
| [Sipar](https://github.com/osimmoapies/sipar) | 2026 | Deterministic runtime IFC / taint tracking | Origin labels (`untrusted:ai`, `untrusted:mcp`), `allow` lists, `trust`/`approve` | Blocks tainted sinks deterministically + MCP tool pinning | Python 3.12+ interpreter / Wasm | MIT / Apache-2.0 | Prototype / Working |
| [Shio](https://github.com/pratikkp24/shio) | 2026 | Plan-before-read provenance gating | Signed `run`/`hold`/`deny` decisions on tool-argument provenance | Blocks untrusted/hallucinated URLs, recipients, IBANs | Compiles to Python (MCP/SDKs) | MIT | Early / Working |
| [Lugh](https://github.com/Ashutosh3142857/lugh-lang) | 2026 | Language-level policies, budgets & approvals | First-class spend/action budgets & MCP policy proxy | Enforces deterministic tool gating in IDE agents | Node/TS runtime + MCP proxy | MIT | Early / Working |
| [Pel](https://arxiv.org/abs/2505.13453) | 2025 | Grammar-level capability restriction | Capabilities encoded directly into constrained-decoding Lisp grammar | Auto-parallelization + Common Lisp-style REPeL restart recovery | Academic research runtime | Paper-only | Research |
| [Quasar](https://arxiv.org/abs/2506.12202) | 2025 | Effect-separated Python-subset IR | Pure internal logic separated from external tool/LLM effects | Auto-parallelization, conformal-prediction bounds, approval gates | Research transpiler/interpreter (COLM '26) | CC-BY-4.0 (artifact) | Research |
| [Cloudflare Code Mode](https://blog.cloudflare.com/code-mode/) | 2025 | Typed TS API synthesis + ephemeral V8 isolates | Capability-scoped RPC stubs, no ambient network credentials | Millisecond V8 memory isolation, up to 81% token reduction | Cloudflare Dynamic Workers | MIT (agents SDK) | Production / Active |
| [Starlark](https://github.com/bazelbuild/starlark) | 2018 | Hermetic, deterministic Python dialect | Zero ambient OS/FS/network I/O, frozen modules, step budgets | Optional static typecheck (`starlark-rust`), blinded handles (Larkin) | Go, Rust, Java, Python | Apache-2.0 | Mature / Production |

---

## Table 4: LLM-Integrated Languages & Agentic Workflow DSLs

| Language / DSL | Year | Cluster | Paradigm & Syntax | Type / Schema System | Execution / Verification | Runtime / Target | License | Maturity |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [BAML](https://github.com/BoundaryML/baml) | 2023 | LLM-Integrated PL | Typed prompt-function & full agent PL | Static types, no `any`, runtime-persistent types, typed errors | Schema-Aligned Parsing (SAP), compile-time checks, eval harness | Rust compiler -> 7 SDK targets | Apache-2.0 | Production / Active |
| [Jac & byLLM](https://github.com/jaseci-labs/jac) | 2023 | LLM-Integrated PL | Python superset: Object-Spatial + Meaning-Typed (`by llm()`) | Python types + `sem` semantic metadata | Compiler-synthesized prompts & typed parsers | Python bytecode, JS, Native | MIT | Active |
| [SGLang](https://github.com/sgl-project/sglang) | 2023 | LLM-Integrated PL | Embedded structured generation (`gen`/`select`/`fork`/`join`) | Regex, JSON Schema, choices, EBNF | RadixAttention KV reuse + XGrammar/LLGuidance masking | SGLang Runtime (SRT) / APIs | Apache-2.0 | Production / Active |
| [Microsoft POML](https://github.com/microsoft/poml) | 2025 | LLM-Integrated PL | HTML/XML prompt markup + CSS-like stylesheets | Component schemas & output schema bindings | Static markup validation & deterministic rendering | Node.js, Python, VS Code | MIT | Active / Research |
| [LMQL](https://github.com/eth-sri/lmql) | 2023 | LLM-Integrated PL | SQL/Python prompt query language with `where` clauses | Variable regex, `INT`, `LEN`, set & custom predicates | Eager logit masking & speculative follow-maps | Python (HF, llama.cpp, OpenAI) | Apache-2.0 | Maintenance |
| [Priompt](https://github.com/anysphere/priompt) | 2023 | LLM-Integrated PL | JSX/TSX priority-weighted prompt component tree | TypeScript/JSX props | Binary-search hard token-budget packing | TypeScript / Node.js | MIT | Maintenance |
| [Prompty](https://github.com/microsoft/prompty) | 2024 | LLM-Integrated PL | Markdown + YAML frontmatter `.prompty` asset | Typed YAML I/O schemas + conformance vectors | Cross-runtime schema validation | Python, TS, Rust, C#, VS Code | MIT | Active (v2.1) |
| [Dotprompt](https://github.com/google/dotprompt) | 2024 | LLM-Integrated PL | YAML frontmatter + Handlebars `.prompt` files | Picoschema + JSON Schema | Host-runtime schema validation | JS/TS, Python, Go, Dart, Java | Apache-2.0 | Active |
| [PDL](https://github.com/IBM/prompt-declaration-language) | 2024 | LLM-Integrated PL | Declarative YAML with implicit context accumulation | JSON Schema / Python `spec` fields | Schema-checked blocks, trace viewer, AutoPDL | Python (`pdl`) / LiteLLM / Watsonx | Apache-2.0 | Active |
| [APPL](https://github.com/appl-team/appl) | 2024 | LLM-Integrated PL | Python-embedded `@ppl` lexical prompt scopes | Python type annotations -> tool schemas | Implicit future parallelism & trace caching | Python (`applang`) | MIT | Research / Low Activity |
| [PromptL](https://github.com/latitude-dev/promptl) | 2024 | LLM-Integrated PL | YAML + message tags + `<step>` multi-turn chains | YAML config & output schema blocks | Static AST compilation before run | TS, Python, Universal Wasm | MIT | Active |
| [LLMON](https://arxiv.org/abs/2603.22519) | 2026 | LLM-Integrated PL | LLM-native semantic markup at I/O boundary | Composable tag-based semantic schemas | Explicit formal boundary grammar | Specification / Paper | Academic Paper | Research |
| [GenAIScript](https://github.com/microsoft/genaiscript) | 2024 | LLM-Integrated PL | JS/TS prompt & file-automation scripting DSL | JSON Schema (`defSchema`) & TS types | Schema validation, diff extraction, containers | Node.js, VS Code, CI | MIT | Archived (Jul 2026) |
| [GitHub Agentic Workflows](https://github.com/github/gh-aw) | 2025 | Agent Workflow DSL | Markdown + YAML frontmatter for CI Continuous AI | Strict frontmatter schema (permissions, MCP, safe outputs) | Static compilation (`gh aw compile`), read-only defaults | GitHub Actions `.yml` | MIT | Production (GA Oct 2026) |
| [Fabro](https://github.com/fabro-sh/fabro) | 2026 | Agent Workflow DSL | Graphviz DOT `digraph` + CSS model-routing sheets | Node-shape handler typing & edge conditions | Graph validation, sandboxed runs, full traces | Single Rust binary + React UI | MIT | Active |
| [StrongDM Attractor](https://github.com/strongdm/attractor) | 2026 | Agent Workflow DSL | `NLSpec` specs-as-source + DOT pipeline DSL | Structured Markdown contracts & DOT schemas | Conformance-oriented spec validation | Implementation-agnostic specs | Apache-2.0 | Active Spec |
| [Open Agent Spec](https://github.com/oracle/agent-spec) | 2025 | Agent Workflow DSL | Framework-agnostic JSON/YAML agent & Flow IR | Formal typed components, data/control edges | Conformance verification across adapters | `pyagentspec` (WayFlow/LangGraph/etc.) | Apache-2.0 / UPL-1.0 | Active (v26.3.1) |
| [PromptScript](https://github.com/mrwogu/promptscript) | 2025 | Agent Workflow DSL | Prompt-as-Code policy & skill compilation DSL | Schema-validated blocks, skills, variants | Linting, Unicode/security checks, multi-target emit | Compiles to 50+ coding agents | MIT | Active |
| [Salesforce Agent Script](https://github.com/salesforce/agentscript) | 2025 | Agent Workflow DSL | Hybrid declarative/imperative single-file agent PL | Typed state variables, topics, actions, dialects | Formal `SPEC.md`, static linter, compiler, LSP | Agentforce & general orchestrators | Apache-2.0 | Active |
| [MS Declarative Workflows](https://learn.microsoft.com/en-us/agent-framework/workflows/declarative) | 2025 | Agent Workflow DSL | Declarative YAML multi-agent workflow DSL | Schema-validated YAML actions & typed state | Deterministic workflow-engine state transitions | .NET/C#, Python, Go | MIT | Active |
| [AgentSpec](https://github.com/haoyuwang99/AgentSpec) | 2025 | Agent Workflow DSL | ANTLR4 event-condition-action runtime safety DSL | Typed triggers, symbolic predicates, enforcement actions | Deterministic pre-action interception (ICSE '26) | Python enforcement engine | No license file | Research / Active |
| [AgentLang](https://github.com/agentlang-ai/agentlang) | 2025 | Agent Workflow DSL | Declarative entity-event-agent enterprise modeling PL | Strongly typed entities, relationships, events | RBAC policies, schema validation, auto-MCP server | AgentLang runtime (HTTP/MCP) | Sustainable Use 1.0 | Active (Source-Available) |
| [Starness](https://github.com/starness-dev/starness) | 2026 | Agent Workflow DSL | Typed Starlark Harel statechart DSL | Statically checked states, transitions, payloads | Pre-run static statechart verification + hermetic eval | Native Rust engine + visualizer | Apache-2.0 | Early / Active |
| [PayPal Agent Workflow DSL](https://arxiv.org/abs/2512.19769) | 2025 | Agent Workflow DSL | Polyglot declarative orchestration DSL | Typed tool/message contracts & step schemas | Safe behavioral updates, <100ms overhead | Java, Python, Go services | Industry Paper | Research |
| [Plumbing](https://arxiv.org/abs/2602.13275) | 2026 | Agent Workflow DSL | Categorical inter-agent wiring (symmetric monoidal) | Strongly typed channels & control ports | Structural compartmentalization by type system | Native binaries (Linux/macOS) | Non-commercial free | Early / Research |

---

## Table 5: Constrained Decoding & Grammar-Guided Engines

| Engine / Grammar | Year | Core Algorithm | Constraint Expressiveness | Reasoning / Distribution Handling | Target / Integration | License | Maturity |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| [LLGuidance](https://github.com/guidance-ai/llguidance) | 2024 | Rust Earley parser + lexer derivatives + token trie | Lark CFGs, full JSON Schema, regex, sub-grammars | Fast-forward token forcing, ~50us/token (128k vocab) | OpenAI, vLLM, SGLang, llama.cpp, Guidance | MIT | Production / Active |
| [XGrammar](https://github.com/mlc-ai/xgrammar) | 2024 | Context-independent mask cache + persistent PDA | EBNF/GBNF CFGs, JSON Schema, regex, structural tags | Structural tags switch into grammar only on tool prefixes | vLLM, SGLang, TensorRT-LLM, MLC LLM | Apache-2.0 | Production / Active |
| [Outlines & Outlines-Core](https://github.com/dottxt-ai/outlines) | 2023 | Precomputed FSM vocabulary index (Rust core) | Regex, JSON Schema, Pydantic, Lark CFGs | Pluggable backends (`outlines-core`, `llguidance`, `xgrammar`) | Transformers, vLLM, SGLang, llama.cpp, MLX | Apache-2.0 | Production / Active |
| [Guidance](https://github.com/guidance-ai/guidance) | 2023 | Python interleaved control DSL over LLGuidance | Regex, choices, JSON Schema, composable `@guidance` CFGs | Token healing, stateful interleaving, fast-forward | Transformers, llama.cpp, vLLM, SGLang, APIs | MIT | Active |
| [GBNF (`llama.cpp`)](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md) | 2023 | Token-by-token CFG stack sampler | Standalone `.gbnf` CFGs, character classes, quantifiers | Trigger-word activation for tool calls | `llama.cpp` C/C++ CLI, server & bindings | MIT | Production / Active |
| [SynCode](https://github.com/structuredllm/syncode) | 2024 | Incremental LR/LALR parser + offline DFA Mask Store | Full PL Lark CFGs (Python, Go, Java, SQL) | Resolves tokenizer-vs-lexer boundary mismatches | Python (Transformers, llama.cpp) | MIT | Research / Maintenance |
| [Formatron](https://github.com/Dan-wanna-M/formatron) | 2024 | Rust `kbnf` Earley dynamic pruning | KBNF CFGs, regex, JSON Schema, Pydantic, callables | Lightweight fluent interleaved plugin API | Transformers, vLLM, ExLlamaV2, RWKV | MIT | Research / Active |
| [GenLM Control](https://github.com/genlm/genlm-control) | 2025 | Sequential Monte Carlo (SMC) particle inference | Hard CFGs/FSAs + arbitrary soft semantic `Potential`s | Statistically calibrated posterior (avoids greedy distortion) | Python (vLLM, Transformers) | Apache-2.0 | Active |
| [Type-Constrained Code Gen](https://github.com/eth-sri/type-constrained-code-generation) | 2025 | Prefix automata + type-inhabitation search | Static TypeScript typing rules (generics, scope, subtypes) | Cuts type/compile errors >50% without fine-tuning | Rust/Python research engine (PLDI '25) | MIT | Research |
| [IterGen](https://github.com/structuredllm/itergen) | 2024 | KV-cached symbol-level bidirectional CFG parser | Lark EBNF CFGs with navigable AST non-terminals | `forward`/`backward`/`view` rollback on semantic failure | Python (over SynCode / HF) | MIT | Research |
| [CRANE](https://github.com/uiuc-focal-lab/CRANE) | 2025 | Adaptive hybrid unconstrained + constrained decoding | Augmented CFGs with reasoning/output delimiters | Preserves constant-depth LLM CoT reasoning expressivity | Python research wrapper | MIT | Research |
| [Microsoft AICI](https://github.com/microsoft/aici) | 2024 | Sandboxed Wasm controllers in token loop | Arbitrary programmable masks, regex, JSON, Yacc CFGs | `fork`, backtracking, dynamic prompt edits | Wasmtime in vLLM / rLLM / llama.cpp | MIT | Superseded (by LLGuidance) |
