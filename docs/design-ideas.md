# Consolidated Library of Design Ideas & Patterns for Agentic Programming Languages

> **Scope:** Cross-cutting architectural synthesis of 111 curated languages, DSLs, grammars, and ecosystems, 70 academic papers, and 16 essays/manifestos surveyed through November 2026.  
> **Companion docs:** [README](../README.md) | [Comparison Matrices](comparison-matrix.md) | [Annotated Papers & Essays](papers.md) | [Taxonomy & Disambiguation](taxonomy.md)

## Contents

1. [The Shift: From Human Ergonomics to Agentic Ergonomics](#1-the-shift-from-human-ergonomics-to-agentic-ergonomics)
2. [Token Efficiency vs. Trajectory Cost](#2-token-efficiency-vs-trajectory-cost)
3. [Formal Verifiability, Vericoding & Spec-Completeness](#3-formal-verifiability-vericoding--spec-completeness)
4. [Capabilities, Algebraic Effects & Provable Information-Flow Control](#4-capabilities-algebraic-effects--provable-information-flow-control)
5. [Code Mode & Hermetic Sandboxed Execution](#5-code-mode--hermetic-sandboxed-execution)
6. [Semantic / Meaning Types & Neuro-Symbolic Boundaries](#6-semantic--meaning-types--neuro-symbolic-boundaries)
7. [Constrained, Type-Directed & Semantic Decoding](#7-constrained-type-directed--semantic-decoding)
8. [Machine-First Diagnostics & Queryable Program Databases](#8-machine-first-diagnostics--queryable-program-databases)
9. [The Central Tension: Pretraining Distribution & the Cold-Start Problem](#9-the-central-tension-pretraining-distribution--the-cold-start-problem)
10. [Open Research Questions & Design Checklist for New Agentic Languages](#10-open-research-questions--design-checklist-for-new-agentic-languages)

---

## 1. The Shift: From Human Ergonomics to Agentic Ergonomics

For seventy years, programming languages were co-designed for two audiences: human authors (limited working memory, typing speed, aversion to boilerplate) and deterministic machines (efficient compilation and execution). Large Language Models and autonomous coding agents introduce a third audience with an inverted cost curve:

- **Typing is cheap; ambiguity is expensive.** Humans appreciate syntactic sugar, implicit conversions, type inference shortcuts, macros, and terse error messages. LLMs generate verbose explicit annotations effortlessly, yet stumble on implicit re-exports, macro expansion, shadowing, and hidden control flow ([Armin Ronacher, *A Language For Agents*, 2026](https://lucumr.pocoo.org/2026/2/9/a-language-for-agents/)).
- **Review replaces authoring as the human bottleneck.** When agents author 90%+ of implementation code, human attention shifts from reading function bodies to auditing **intent**, **signatures**, **capabilities**, and **machine-checked proofs** ([Roychoudhury et al., *Programming with Trust*, CACM 2026](https://cacm.acm.org/opinion/agentic-ai-software-engineers-programming-with-trust/); [de Halleux, Syme & Zorn, SIGPLAN Blog 2026](https://blog.sigplan.org/2026/04/21/repositories-are-human-agent-knowledge-factories/)).
- **Dual-audience projections emerge.** Purely "machine-only" unreadable languages struggle to win production trust. Instead, leading 2026 designs store one canonical machine-checked representation and project separate views for agents and human reviewers: **Zerolang** (`zero.graph` vs. `.0`), **Tacit** (dense AI view vs. lossless human inspection view), **TL** (token-minimal vs. VS Code projection), **Jacquard** (content-addressed semantic diffs and authority manifests), and **Aver** (readable intent plus Lean-checked sidecar certificates).
- **Classical AOP comes full circle.** Three decades of Agent-Oriented Programming (**AGENT-0**, **AgentSpeak(L)/Jason/JaCaMo**, **2APL**, **SARL**) modeled explicit beliefs, commitments, capacities/skills, environment artifacts, and plan-repair rules because symbolic systems lacked open-ended reasoning. Modern LLM agents invert the stack: the model supplies deliberation while nascent languages restore deterministic guardrails, capability boundaries, and structured repair loops around it ([Bădică et al., 2025](https://arxiv.org/abs/2509.02515); [Agiollo & Omicini, 2025](https://arxiv.org/abs/2510.20641)).

---

## 2. Token Efficiency vs. Trajectory Cost

Early agentic PL experiments targeted **static per-program token compression** to save context window space and API latency, revealing a nuanced trade-off between surface terseness and end-to-end trajectory cost.

### Surface Compression & Tokenizer Alignment
- **AST-isomorphic syntax compression:** *SimPy* ([Sun et al., ISSTA 2024](https://arxiv.org/abs/2404.16333)) strips formatting and redundant tokens from Python while preserving an isomorphic AST (10.4-13.5% fewer tokens). *Token Sugar* ([Sun et al., ASE 2025](https://arxiv.org/abs/2512.08266)) mines 799 frequent idioms for up to 15.1% compression, and *ShortCoder* ([Liu et al., 2026](https://arxiv.org/abs/2601.09703)) combines AST-preserving simplification with conciseness fine-tuning for 18.1-37.8% generation savings.
- **Keyword-vs.-symbol alignment:** **NERD** replaces multi-character punctuation with single-token English keywords; **ilo** benchmarks short fixed aliases empirically against tokenizers; **Tersel** uses a 1-token S-expression vocabulary; **TL** and **Ion** strip boilerplate before compiling to JS/TS/Python/Java.
- **Diminishing returns of naive symbol golfing:** *Tokka-Bench* ([Gubler, 2026](https://arxiv.org/abs/2610.08794)) shows frontier BPE tokenizers have largely converged on programming-language bytes-per-token efficiency. Meanwhile, Jason Hall's **B-IR / TBIR / Loom** series ([2026](https://github.com/ImJasonH/ImJasonH/blob/main/articles/llm-programming-language.md)) found that aggressive Unicode/control-character compression actively fights LLM pretraining priors (models spontaneously rewrote control characters back into English keywords).

### Trajectory Cost & Structural Editing Beat Surface Golfing
- **Compile-retry loops dominate total token spend:** *The Best Programming Language for Tokenmaxxing* ([Wu, Anderson & Guha, 2026](https://arxiv.org/abs/2607.22807)) analyzes full agent trajectories across Python, Java, Rust, and OCaml, showing that repeated failed compile-edit cycles, redundant post-pass edits, and hidden prototyping in Python dwarf final program length.
- **AST, graph, and algebraic edits yield 10x-100x larger savings:**
  - *CODESTRUCT* ([Kim et al., ACL 2026](https://arxiv.org/abs/2604.05407)) replaces brittle line-based text diffs with syntax-validated AST edits, cutting SWE-Bench Verified token consumption by 12-38% while improving Pass@1.
  - *Beyond Text Editing: Algebraic Manipulation of Source Code* ([Pulo, ICSME 2026](https://arxiv.org/abs/2607.18742)) shows composable algebraic source operators use 1-2 orders of magnitude fewer tokens on cross-file refactorings than plain-text diffs.
  - Production and nascent PLs bake this directly into the language representation: **Zerolang** (`zero.graph` + hash-checked `zero patch`), **X07** (`x07AST` + RFC 6902 JSON Patch), **Edict** (parser-free JSON AST over MCP), **SEMAPRAX** (persistent declaration IDs), and **Tacit** (BLAKE3 content-addressed AST inspired by **Unison**).

**Design takeaway:** Optimize for **trajectory-level token efficiency** (first-attempt validity, single canonical forms as in **Codong** and **Magpie**, local context footprints, and structural/graph patching) rather than cryptic single-character compression.

---

## 3. Formal Verifiability, Vericoding & Spec-Completeness

The strongest consensus across academia and industry in 2025-2026 is that **formal verification is becoming the scalable replacement for human code review**.

### The Economic Inversion of "Vericoding"
For decades, formal methods stayed niche because authoring proofs required 5-20x more human effort than writing code. LLMs invert this asymmetry: proof search is cheap to parallelize across stochastic models, while proof checkers (Lean, Coq/Rocq, Z3, Verus, Dafny) remain mechanically incorruptible ([Martin Kleppmann, Dec 2025](https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html); [Noam Zilberstein, SIGPLAN Blog Nov 2026](https://blog.sigplan.org/2026/11/17/whats-going-on-with-program-verification/)). Production milestones include [Anthropic & Theorem (2026)](https://www.anthropic.com/research/formal-verification) verifying memory and crash safety at the RISC-V assembly level across 123 open-source libraries, **AutoVerus** ([OOPSLA 2025](https://arxiv.org/abs/2409.13082)) proving >90% of Rust/Verus benchmarks, **AutoRocq** ([FSE 2026](https://arxiv.org/abs/2511.17330)) verifying Linux kernel modules, and **DafnyBench** ([2024](https://arxiv.org/abs/2406.08467)) rising from 68% to 96% within one year.

### SMT Contracts vs. Dependent Types
Language choice strongly governs agent proof automation. On the 12,504-task **Vericoding Benchmark** ([Bursuc et al., 2025](https://arxiv.org/abs/2509.22908)), identical off-the-shelf LLMs reached **82% in Dafny, 44% in Verus/Rust, and 27% in Lean** (mirroring **VERINA**'s 4.9% one-shot Lean proof rate in early 2025, [arXiv:2505.23135](https://arxiv.org/abs/2505.23135)). Nascent 2025-2026 languages navigate this spectrum in four distinct ways:

| Pattern | Languages | Mechanism |
| :--- | :--- | :--- |
| **Auto-active SMT / BMC contracts** | **Vera**, **Intent**, **Kōdo**, **Edict**, **Vow**, **Quod** | Mandatory `requires`/`ensures` and loop invariants discharged by Z3 or ESBMC bounded model checking, returning structured JSON counterexamples for CEGIS loops |
| **Proof-carrying export to trusted kernels** | **Aver**, **Thermite**, **NanoLang** | Simple agent-facing syntax exporting proof obligations to **Lean 4**, **Verus**, or a **Coq-proved core** (NanoCore's 193 zero-axiom theorems), binding certificates to compiled WASM/native bytes |
| **Fully explicit dependent/linear types** | **Muro**, **Cobblestone / Codex** | Eliminating fragile type-inference heuristics so agents write every type, motive, and proof explicitly behind a checked `spec`/`evidence`/`run` erasure wall |
| **Compiler-enforced human trust gates** | **Kōdo**, **Prove** | Provenance annotations (`@authored_by`, `@confidence`, `@reviewed_by`) that refuse compilation until low-confidence AI code is human-reviewed |

### Defeating Specification Reward-Hacking & the Intent Gap
Once LLMs reliably prove contracts, the dominant failure mode shifts from *failing to prove* to **proving trivial or vacuous specifications** (`ensures true`) ([Lahiri, *Intent Formalization*, 2026](https://arxiv.org/abs/2603.17150); [AlphaVerus, 2024](https://arxiv.org/abs/2412.06176)). Emerging countermeasures include:
- **Compiler-enforced specification completeness:** **Quod** rejects any postcondition that fails to uniquely determine the output unless the author supplies an explicit `loose` equivalence relation.
- **Compiler self-auditing of checks:** **Vera** runs internal compiler checks (`E541`/`E543`) guaranteeing no claimed contract is silently omitted during code generation.
- **Triangular consistency:** *Clover* ([Sun et al., 2023](https://arxiv.org/abs/2310.17807)) cross-checks code, formal Dafny specs, and natural-language docstrings, achieving 0% false positives on adversarial incorrect programs.
- **Skill/manifest verification:** [Metere (2026)](https://arxiv.org/abs/2605.23951) applies abstract interpretation, refinement types, and Z3 directly to `SKILL.md` agent manifests to emit mechanically checkable capability-containment proofs.

---

## 4. Capabilities, Algebraic Effects & Provable Information-Flow Control

Autoregressive LLMs process instructions and untrusted data in a single flat token stream, meaning prompt-based guardrails cannot structurally defeat indirect prompt injection when an agent holds Simon Willison's **Lethal Trifecta**: private data, untrusted content, and external communication ([Willison, Jun 2025](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/); [Bhattarai & Vu, 2026](https://arxiv.org/abs/2602.09947)). PL researchers and language authors have converged on four deterministic mechanisms:

1. **Algebraic Effect Rows & Authority Manifests (inspired by Koka & Roc):**
   - **Jacquard**, **AILANG**, **Vera**, **Nova**, **Lumen**, **Sakura Lang**, **Sigil**, and **PACT** lift side effects (`IO`, `FS`, `Net`, `Db`, `AI`, `Clock`) into mandatory function signatures.
   - **Jacquard** and **AILANG** enforce those rows at launch as a runtime CLI authority manifest; **Sigil** fails compilation unless inferred effects match declared effects exactly; **Lumen** attaches declarative `grants` (token budgets, timeouts, allowed domains); **Thermite** compiles `fx` clauses directly into Linux `seccomp` filters.
2. **Type-Tracked Object Capabilities & Capture Checking (inspired by Austral):**
   - **EPFL TACIT** ([Odersky et al., 2026](https://arxiv.org/abs/2603.00991), CAIS '26 Best Paper) uses Scala 3 capture checking to track tool capabilities as lexical type variables, statically proving that code handling confidential values cannot capture network/exfiltration capabilities.
   - **Mog** enforces host-granted capabilities in an embeddable native runtime; **Boruna** policy-gates every VM side effect and logs tamper-evident hash-chained evidence bundles; **Progent** ([Shi et al., 2025](https://arxiv.org/abs/2504.11703)) uses an SMT solver to verify monotonic privilege narrowing on dynamic policy updates.
3. **Deterministic Information-Flow Control (IFC) & Taint Tracking:**
   - **The LLMbda Calculus** ([Garby, Gordon & Sands, 2026](https://arxiv.org/abs/2602.20064)) proves termination-insensitive probabilistic noninterference in Lean directly over an executable agent harness, blocking 1,294 of 1,296 prompt-injection attacks on AgentDojo banking.
   - **CaMeL** ([Debenedetti et al., 2025](https://arxiv.org/abs/2503.18813)), **FIDES** ([Costa et al., 2025](https://arxiv.org/abs/2505.23643)), and **ACE** ([NDSS 2026](https://arxiv.org/abs/2504.20984)) separate trusted planning from untrusted data parsing while propagating confidentiality/integrity lattice labels.
   - **APPA** ([Kravchenko et al., 2026](https://arxiv.org/abs/2607.24625)) solves "monotone taint poisoning" via gradual security typing and disposable tainted child trajectories that exit only through schema-attested channels.
   - Standalone languages embed these rules directly into syntax and runtime: **Sipar** (`untrusted:ai` / `untrusted:mcp` taint labels, `allow` allowlists, mandatory `trust`/`approve` gates, MCP tool pinning), **Sigil** (`Secret` static IFC types), **Shio** (plan-before-read provenance gating), and **Lugh** (policy/budget/approval syntax plus MCP proxy).
4. **The Semantic-Taint Frontier:**
   - *Ghost in the Agent* (**NeuroTaint**, [Cai et al., 2026](https://arxiv.org/abs/2604.23374)) shows that when untrusted data is paraphrased by an LLM or written to cross-session memory, implicit semantic flows can bypass purely syntactic taint tracking, establishing hybrid syntactic + causal/semantic IFC as a key open problem.

---

## 5. Code Mode & Hermetic Sandboxed Execution

A major 2025-2026 architectural inflection replaces turn-by-turn JSON tool calling (one full LLM round-trip per tool call) with **programmatic tool calling ("Code Mode")**, where the agent emits a compact script composing loops, conditionals, filtering, and parallel tool calls in one shot.

Running AI-written scripts inside Docker containers or microVMs incurs ~500-1,500ms cold starts and heavy operational complexity. Language-level sandboxing solves this at microsecond-to-millisecond latency:

- **Pydantic Monty** (9.2k stars in 2026): A minimal Python 3.14 subset written from scratch in Rust with <1ms startup, zero ambient OS/filesystem/network access, strict resource budgets, WebAssembly compilation, and serializable VM snapshots across async external tool pauses.
- **Cloudflare Code Mode & Dynamic Workers:** Synthesizes typed TypeScript `.d.ts` APIs from large MCP catalogs (cutting token usage by up to 81%) and executes generated scripts inside disposable V8 isolates with capability-scoped RPC stubs.
- **Starlark (and Larkin / Starness):** Repurposes Bazel's hermetic, deterministic Python-dialect language for zero-ambient-I/O agent execution, including "blinded" opaque-handle patterns (**Larkin**) and statically checked statecharts (**Starness**).
- **Quasar** ([COLM 2026](https://arxiv.org/abs/2506.12202)): Lets LLMs author a familiar Python subset transpiled into an effect-separated IR that automatically parallelizes independent external calls, enforces human approval gates, and computes conformal-prediction reliability bounds.
- **OS-level complements:** **Sandlock** ([Wang & Zheng, 2026](https://arxiv.org/abs/2605.26298)) pairs unprivileged Linux primitives with reversible filesystem effects (~5ms startup) when full shell/binary execution cannot be avoided.

**Design takeaway:** Retaining a familiar high-resource surface subset (Python or TypeScript) while **removing ambient authority at the language/VM boundary** achieves immediate adoption without waiting for new pretraining corpora.

---

## 6. Semantic / Meaning Types & Neuro-Symbolic Boundaries

How should deterministic host code compose with stochastic LLM inference? Four distinct PL abstractions have emerged:

1. **Typed Prompt Functions & Schema-Aligned Extraction:** **BAML** treats LLM prompts as statically typed functions (no `any`, runtime-persistent types, typed errors) backed by Schema-Aligned Parsing and multi-language SDK generation; **Prompty**, **Dotprompt**, **POML**, **PromptL**, and **LLMON** standardize portable, statically validated prompt markup and I/O schemas.
2. **Meaning-Typed Programming & Logical Transduction:** **Jac / byLLM** ([MTP, OOPSLA 2025](https://arxiv.org/abs/2405.08965); [Agent-Native by Design, 2026](https://arxiv.org/abs/2611.21298)) eliminates manual prompt strings via `by llm()` and `visit ... by llm()`, letting the compiler extract semantic intent from AST types, field names, and graph walkers (1.8-8.7x less AI integration code). **Agentics** ([Gliozzo et al., 2025](https://arxiv.org/abs/2508.15610)) similarly models LLM calls as typed logical transductions over algebraic data types.
3. **Recursive Program Holes & Probabilistic Flows:** **LACUNA** ([Odersky et al., 2026](https://arxiv.org/abs/2605.28617)) models every agent step as a typed recursive program hole `agent[T](task)` filled on-demand and statically type- and capability-checked before execution. **PPDL** ([ICML 2026](https://arxiv.org/abs/2608.05234)) elevates **PDL** into a probabilistic programming language so inference-time scaling (sampling, beam/tree search, majority voting) is decoupled from workflow logic.
4. **Inversion of Control ("LLM-as-Code" & Deterministic Statecharts):** **LLM-as-Code** ([Qi et al., 2026](https://arxiv.org/abs/2606.15874)), **Salesforce Agent Script**, **Fabro / Attractor**, **Starness**, **AgentSpec** ([ICSE 2026](https://arxiv.org/abs/2503.18666)), and **Plumbing** ([arXiv:2602.13275](https://arxiv.org/abs/2602.13275)) argue that deterministic host programs, statecharts, or categorical wiring diagrams should own control flow, termination, and inter-agent topology while confining the LLM to bounded reasoning steps.

---

## 7. Constrained, Type-Directed & Semantic Decoding

Instead of repairing invalid outputs after generation, constrained decoding pushes language rules directly into the token sampler, evolving rapidly across three generations:

- **Generation 1: Fast Syntax & CFG Masking.** **Outlines** ([2023](https://arxiv.org/abs/2307.09702)), **GBNF**, **Guidance**, **SynCode** ([2024](https://arxiv.org/abs/2403.01632)), **DOMINO** ([ICML 2024](https://arxiv.org/abs/2403.06988)), **XGrammar** ([MLSys 2025](https://arxiv.org/abs/2411.15100)), **GreatGramma** ([2025](https://arxiv.org/abs/2502.05111)), **Formatron** ([2025](https://arxiv.org/abs/2506.01151)), and **LLGuidance** (~50us/token, shipped in OpenAI, vLLM, SGLang, and llama.cpp) reduced regex, JSON Schema, and CFG enforcement to near-zero latency.
- **Generation 2: Distributional Fidelity, Reasoning Windows & Backtracking.**
  - *Grammar-Aligned Decoding* ([NeurIPS 2024](https://arxiv.org/abs/2405.21047)) and **GenLM Control** (Sequential Monte Carlo) fix the probability distortion caused by greedy per-token masking.
  - **CRANE** ([2025](https://arxiv.org/abs/2502.09061)) proves strict grammar constraints can reduce constant-depth Transformer reasoning expressivity and solves this by alternating unconstrained reasoning windows with strictly constrained output segments.
  - **IterGen** ([ICLR 2025](https://arxiv.org/abs/2410.07295)) adds KV-cached symbol-level `forward`/`backward`/`view` navigation for mid-stream semantic rollback.
- **Generation 3: Static Type-, Environment-, and Semantic-Constrained Decoding.**
  - *Type-Constrained Code Generation* ([Mündler et al., PLDI 2025](https://arxiv.org/abs/2504.09246)) builds prefix automata from TypeScript typing rules, cutting type/compilation errors by >50%.
  - *Decode-Time Grammars* (`gproj`, [Zhang et al., 2026](https://arxiv.org/abs/2607.18357)) dynamically instantiates environment-indexed grammar fragments as declarations appear, proving *No-Ghost soundness* (zero hallucinated identifiers or flags in low-resource DSLs).
  - *Semantic Prefix Oracles* ([Kronlund-Drouault, 2026](https://arxiv.org/abs/2609.35425)) enforces scope and typing during Earley descent under formally verified safe-pruning contracts (+15.2pt over syntax-only decoding), while *Projectional Decoding* ([FSE 2026](https://arxiv.org/abs/2605.30054)) maintains a live partial semantic graph during generation.

**Design takeaway:** Languages designed with **LL(1)/LR(1) grammars, prefix-friendly syntax, and left-to-right scope/type resolution** (such as **Axis**, **Kōdo**, **Pel**, and **MoonBit**) unlock far stronger, faster decode-time enforcement than context-sensitive grammars.

---

## 8. Machine-First Diagnostics & Queryable Program Databases

Empirical studies in 2026 directly overturn classical human-factors wisdom for compiler UX:

- **Richer, verbose compiler diagnostics outperform terse human errors:** Krishnamurthi & Flatt (*Type-Error Ablation and AI Coding Agents*, [2026](https://arxiv.org/abs/2606.01522)) prove via controlled ablations that coding agents repair failures substantially better when given *more* diagnostic detail (such as full unification stacks), because agents do not suffer human cognitive overload. Similarly, Deo et al. (*AI Coding Agents Need Better Compiler Remarks*, [CoDAIM 2026](https://arxiv.org/abs/2604.13927)) achieve a **3.3x higher success rate** by replacing ambiguous human-oriented optimization remarks with structured machine-actionable remarks.
- **Structured repair contracts as a language primitive:** **X07** ships 646 structured diagnostic codes with deterministic quickfixes; **Lom** centers on a confidence-graded auto-fix engine (`lom fix`) governed by a formal auto-apply safety axiom; **Edict**, **Codong**, and **Vow** emit structured JSON errors and SMT/BMC counterexamples explicitly formatted for autonomous CEGIS retry loops.
- **Queryable program databases & runtime observability over interactive LSPs:** [José Valim (*Evolving programming languages in the AI era*, Sep 2026)](https://dashbit.co/blog/evolving-ai-era) notes that LSPs and step-debuggers were built for human cursor navigation; agents instead want **queryable program databases** (call graphs, types, symbol references) and structured runtime traces. **Zerolang** (`zero query`/`zero inspect`), **MoonBit** (semantic compiler search in MoonBit Pilot), **TML**, **PACT**, and **Edict** (native MCP servers embedded inside the compiler binary) directly implement this pattern.

---

## 9. The Central Tension: Pretraining Distribution & the Cold-Start Problem

Every greenfield agentic programming language confronts a harsh empirical gravity well: frontier models have seen trillions of tokens of Python, TypeScript, Java, and Rust, and zero tokens of a brand-new 2026 language.

- **Measuring the cliff:** *AgentScript-Eval* ([NeurIPS 2026 Workshop](https://arxiv.org/abs/2611.13183)) evaluated frontier models on 100 real tasks in Salesforce's proprietary AgentScript DSL and observed **0% zero-shot authoring from scratch** across all tested models. Likewise, *Chess Engines* ([Acher & Jézéquel, 2026](https://arxiv.org/abs/2606.13763)) and *Tokenmaxxing* ([2026](https://arxiv.org/abs/2607.22807)) confirm that high-resource compiled languages remain cheaper and faster for agents today.
- **How agents adapt unexpectedly:** *Frontier Coding Agents Use Metaprogramming to Adapt to Unfamiliar Programming Languages* ([Sharma, Thorat & Chopra, 2026](https://arxiv.org/abs/2606.10933)) found that agents given an unfamiliar language plus a local compiler spontaneously write Python code generators to emit the target syntax rather than authoring it directly.

Successful 2025-2026 languages mitigate the cold-start tax through five concrete strategies:

1. **Familiar syntax subsets:** Restricting or extending Python/TypeScript/Rust (**Pydantic Monty**, **Starlark**, **Quasar**, **Jac**, **BAML**, **Thermite**, **EPFL TACIT** on Scala 3) captures existing pretraining fluency immediately.
2. **Context-window-sized specifications:** Keeping the entire grammar and semantics compact enough to inject cleanly into context (**Codong** <2,000 words, **Mog** ~3,200 tokens, **Quod**, `llms.txt` in **Muro**).
3. **Compiler-bundled agent skills & native MCP servers:** Shipping version-matched skills or MCP tools directly inside the compiler binary (**Zerolang** `zero skills`, **Vow** auto-generated skill, **TML**, **Edict**, **PACT**, **AILANG**).
4. **Decode-time grammars & logit masks:** Enforcing syntax and live symbol tables at sampling time without retraining (**Axis** LL(1) logit masks, **Pel**, **Decode-Time Grammars `gproj`**).
5. **Tight compile-verify-repair loops:** *AgentScript-Eval* showed that an agentic compile-and-edit loop plus crisp domain docs delivers a ~2x gain regardless of model scale, while *AlphaVerus* showed verifier-guided translation bootstraps verified corpora automatically.

---

## 10. Open Research Questions & Design Checklist for New Agentic Languages

### Five Open Research Frontiers
1. **Breaking the pretraining moat:** Can a genuinely novel language beat Python/TypeScript/Rust on total end-to-end reliability and cost on day one through decode-time grammars, structured AST patching, and verifiable specs?
2. **Closing the intent-formalization gap:** How do we design specification languages and human-review workflows where humans effortlessly verify *intent* without reading implementations and without falling prey to specification gaming?
3. **Closing semantic & cross-session information flows:** How can language runtimes reconcile deterministic syntactic IFC (**LLMbda**, **FIDES**, **APPA**, **Sipar**) with implicit semantic leaks through LLM paraphrasing and persistent agent memory (**NeuroTaint**)?
4. **Language structure vs. model-native RL:** As outcome-driven RL internalizes planning and tool use into model weights ([Sang et al., *Beyond Pipelines*, 2025](https://arxiv.org/abs/2510.16720)), which guarantees belong permanently in deterministic language runtimes (capabilities, proofs, transactions) versus learned policies?
5. **Unified vs. dual-projection source code:** Will production teams adopt dual-view canonical AST/graph databases (**Zerolang**, **Unison**, **Tacit**, **X07**) or converge on human-readable static languages upgraded with program databases, effects, and proof checkers?

### Practical Design Checklist for New Agentic PLs
If you are designing or evaluating a programming language for AI agents today, use this evidence-backed checklist:

- [ ] **Canonical, unambiguous syntax (or AST/graph edit API):** Eliminate stylistic forks, precedence traps, implicit conversions, and macro magic; prefer LL(1)/LR(1) grammars that unlock fast constrained decoding.
- [ ] **Local reasoning by default:** Make every function's types, errors (`Result`/sum types), and side effects visible in its signature so neither agents nor human reviewers must chase global context.
- [ ] **No ambient authority:** Require explicit capability grants, algebraic effect rows, or host-injected functions; deny filesystem, network, and secret access by default.
- [ ] **Built-in provenance or taint boundaries (for tool-using agents):** Separate trusted instructions from untrusted external/model data deterministically rather than relying on prompt guardrails.
- [ ] **Checkable specs & anti-vacuity guards:** Pair lightweight auto-active SMT/contract verification (or proof export to Lean/Verus) with checks against vacuous specs and silently dropped assertions.
- [ ] **Machine-first diagnostics & queryable compiler API:** Emit structured JSON diagnostics with rich context (unification stacks, counterexamples, deterministic quickfixes) and expose a queryable symbol/type graph or compiler MCP server.
- [ ] **Cold-start onboarding package:** Ship a self-contained context-sized spec (<4k tokens), conformance examples, and version-matched agent skill directly alongside the compiler binary.
- [ ] **Human-auditable projection:** Ensure humans can inspect canonical semantic diffs, authority manifests, or proof certificates without reading opaque machine representations.
