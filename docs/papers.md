# Annotated Bibliography: Academic Papers & Essays on Agentic Programming Languages

A verified reference bibliography of **291 academic papers** (1993-2026, including **288 on arXiv**) and **35 influential essays, manifestos, and technical posts** shaping programming languages for AI agents. For a dedicated arXiv-only catalog with submission dates and primary categories sorted newest first, see **[docs/arxiv.md](arxiv.md)**.

Every entry is synchronized 1-to-1 with [`data/papers.json`](../data/papers.json) and exported to [`data/papers.csv`](../data/papers.csv).

## Contents

- [Part 1: Academic Papers (291 Works)](#part-1-academic-papers-291-works)
  - [1. Language Designs & Calculi for LLMs and Agents (59 papers)](#1-language-designs--calculi-for-llms-and-agents-59-papers)
  - [2. Token Efficiency, Syntax Design & Empirical PL-for-LLM Studies (45 papers)](#2-token-efficiency-syntax-design--empirical-pl-for-llm-studies-45-papers)
  - [3. Formal Verification, Type-Directed & Proof-Carrying Agent Coding (89 papers)](#3-formal-verification-type-directed--proof-carrying-agent-coding-89-papers)
    - [3A. Constrained, Type-Directed & Semantic Decoding (37 papers)](#3a-constrained-type-directed--semantic-decoding-37-papers)
    - [3B. Formal Verification, Vericoding & Proof-Carrying Agent Coding (52 papers)](#3b-formal-verification-vericoding--proof-carrying-agent-coding-52-papers)
  - [4. Agent Capability, Effect Management, Information-Flow & Sandboxing (69 papers)](#4-agent-capability-effect-management-information-flow--sandboxing-69-papers)
  - [5. Surveys, Vision Papers, Workshops & Foundational AOP Classics (29 works)](#5-surveys-vision-papers-workshops--foundational-aop-classics-29-works)
    - [5A. Foundational Agent-Oriented Programming (AOP) Classics (3 works)](#5a-foundational-agent-oriented-programming-aop-classics-3-works)
    - [5B. Modern Surveys & Vision Papers (26 papers)](#5b-modern-surveys--vision-papers-26-papers)
- [Part 2: Essays, Manifestos & Technical Posts (35 Works)](#part-2-essays-manifestos--technical-posts-35-works)

---

## Part 1: Academic Papers (291 Works)

### 1. Language Designs & Calculi for LLMs and Agents (59 papers)

1. **[Cache the Knowledge, Not Just the Prompt: Dynamic Datalog as the Action Language for LLM Agents](https://arxiv.org/abs/2611.29709)**
   - **Authors:** Bruno Rucy Carneiro Alves de Lima, Victor Henrique Cabral Pinheiro | **Venue:** AICCC 2026, 2026 | `arXiv:2611.29709` (2026-11-22, `cs.PL`)
   - **Takeaway:** Equips LLM agents with a dynamic Datalog REPL as their action language, pairing prompt caching with incremental rule/fact reuse to cut output tokens by 23-82% over SQL and Python baselines.

2. **[Agent-Native by Design: A Programming Language for Agentic Applications](https://arxiv.org/abs/2611.21298)**
   - **Authors:** Jayanaka Dantanarayana, Savini Kashmira, Xiaoyu Ma et al. (6 authors) | **Venue:** 2026 | `arXiv:2611.21298` (2026-11-16, `cs.PL`)
   - **Takeaway:** Extends Jac into an Agent-Native language unifying by llm(), Object-Spatial graph walkers, and model-guided routing, cutting AI-integration code by 1.8-8.7x.

3. **[MORTIS: Compiler-Guided KV-Cache Management for LLM Agent Programs](https://arxiv.org/abs/2611.08638)**
   - **Authors:** Xiaoyu Ma, Jayanaka L. Dantanarayana, Savini Kashmira et al. (6 authors) | **Venue:** 2026 | `arXiv:2611.08638` (2026-11-05, `cs.OS`)
   - **Takeaway:** We present MORTIS, a compiler-serving co-design that combines this analysis with runtime observations to improve KV-cache management.

4. **[Concordat: Typed Sessions for LLM Agents](https://arxiv.org/abs/2610.37461)**
   - **Authors:** Milad Sikaroudi | **Venue:** 2026 | `arXiv:2610.37461` (2026-10-27, `cs.AI`)
   - **Takeaway:** We present Concordat, a Python library that treats an agent as an object whose interface is a finite-state protocol, in the spirit of typestate and session types, and enforces that protocol on the model at run time.

5. **[FlashScript: Compiling Recurring Agent Workflows into Reusable Neuro-Symbolic Programs](https://arxiv.org/abs/2610.33876)**
   - **Authors:** Sadra Sabouri, Hosein Hasanbeig, Adam Sage et al. (9 authors) | **Venue:** 2026 | `arXiv:2610.33876` (2026-10-24, `cs.HC`)
   - **Takeaway:** Compiles recurring agent trajectories into deterministic reusable neuro-symbolic programs that localize model judgment calls, cutting input tokens by ~70x and eliminating run-to-run drift.

6. **[Beyond Natural Language: An Agent-Native Language for Autonomous Science](https://arxiv.org/abs/2609.25421)**
   - **Authors:** Yifeng He, Jiachen Liu | **Venue:** 2026 | `arXiv:2609.25421` (2026-09-21, `cs.PL`)
   - **Takeaway:** Introduces Lara, a Lean-4-mechanized machine-checkable language and protocol encoding scientific claims, assumptions, and objections as executable artifacts auditable in milliseconds.

7. **[Djinnlang: Higher-Level Programming by Unambiguous Specification with an LLM in the Compiler](https://arxiv.org/abs/2609.23954)**
   - **Authors:** Simon Henniger, Stephen Chong, Nada Amin | **Venue:** 2026 | `arXiv:2609.23954` (2026-09-21, `cs.PL`)
   - **Takeaway:** Introduces Djinnlang, a self-hosting specification-only programming language where an LLM inside the compiler synthesizes Dafny implementations and proofs of both correctness and semantic unambiguity.

8. **[OpenAI4S: Code as Action, Science as Sessions](https://arxiv.org/abs/2609.15096)**
   - **Authors:** Gongbo Zhang, Hao Li, Yu Wang et al. (18 authors) | **Venue:** 2026 | `arXiv:2609.15096` (2026-09-14, `cs.AI`)
   - **Takeaway:** We evaluate OpenAI4S on 36 research scenarios spanning retrosynthesis, molecular dynamics, protein binder design, protein mutation, catalyst screening, and mineral spectroscopy, measuring scientific task accuracy, workflow completeness, and reproducibility of the resulting repositories.

9. **[Direct Manipulation and Natural Language Programming, Together at Last?](https://arxiv.org/abs/2608.26359)**
   - **Authors:** Parker Ziegler, David Minh-Duy Cao, Justin Lubin, Sarah E. Chasins | **Venue:** OOPSLA 2026, 2026 | `arXiv:2608.26359` (2026-08-26, `cs.PL`)
   - **Takeaway:** How can we develop unified programming systems that bridge the gap between these approaches, supporting multiple editing paradigms in concert?

10. **[PPDL: LLM-Based Flows as Probabilistic Programs](https://arxiv.org/abs/2608.05234)**
   - **Authors:** Louis Mandel, Guillaume Baudart, Mandana Vaziri, Martin Hirzel | **Venue:** ICML 2026, 2026 | `arXiv:2608.05234` (2026-08-05, `cs.LG`)
   - **Takeaway:** Lifts IBM's PDL into a probabilistic programming language propagating uncertainty across multi-call flows so inference-time scaling swaps orthogonally to workflow logic.

11. **[ETAS: An Effect-Typed Language for Agent Systems](https://arxiv.org/abs/2607.17780)**
   - **Authors:** Huiri Tan, Yikun Wang, Puyang Zhang et al. (5 authors) | **Venue:** 2026 | `arXiv:2607.17780` (2026-07-20, `cs.PL`)
   - **Takeaway:** Introduces ETAS, a Rust-implemented effect-typed language elevating agents, tools, workflows, and trace specs to compiler-checked constructs with static effect summaries and token-saving compiler passes (-67.8% input tokens).

12. **[Compile, Then Page: Executable SOP Programs and a Capability-Gated Runtime for Procedural LLM Agents](https://arxiv.org/abs/2607.11346)**
   - **Authors:** Chenglin Yu, Li Yin, Qingxin Fan et al. (6 authors) | **Venue:** 2026 | `arXiv:2607.11346` (2026-07-13, `cs.AI`)
   - **Takeaway:** Compiles enterprise standard operating procedures into executable pseudo-code run on a program-guided stack machine that pages active frames while gating runtime guidance by model discipline.

13. **[Imprompt: A Language Framework for Prompt Programming](https://arxiv.org/abs/2607.22683)**
   - **Authors:** Chentian Wu, Shengyuan Yang, Adithya Murali | **Venue:** 2026 | `arXiv:2607.22683` (2026-07-13, `cs.AI`)
   - **Takeaway:** Develops Imprompt, a foundational prompt programming framework separating task descriptions from execution via formal prompt compilers and a correspondence between static typing and constrained decoding.

14. **[From Prompts to Contracts: Harness Engineering for Auditable Enterprise LLM Agents](https://arxiv.org/abs/2607.08028)**
   - **Authors:** Joongho Ahn, Moonsoo Kim | **Venue:** 2026 | `arXiv:2607.08028` (2026-07-09, `cs.AI`)
   - **Takeaway:** We present a harness-engineering approach that reconstructs this pattern into a traceable, auditable LLM-agent architecture: deterministic behavior moves into code, manifests, schemas, and validation artifacts around a replaceable composition boundary, while source-backed claims...

15. **[LLM-as-Code: Agentic Programming for Agent Harness](https://arxiv.org/abs/2606.15874)**
   - **Authors:** Junjia Qi, Zichuan Fu, Jingtong Gao et al. (7 authors) | **Venue:** KDD 2026 Workshop (AgenticSE), 2026 | `arXiv:2606.15874` (2026-06-14, `cs.AI`)
   - **Takeaway:** Inverts agent control so an explicit host program owns deterministic looping and branching while invoking the LLM strictly as a scoped adaptive component.

16. **[XFlow: An Executable Protocol Programming System for Reliable Multi-Agent Workflows](https://arxiv.org/abs/2606.14790)**
   - **Authors:** Hanqi Li, Jing Peng, Zijian Wang et al. (5 authors) | **Venue:** 2026 | `arXiv:2606.14790` (2026-06-11, `cs.PL`)
   - **Takeaway:** Introduces XFlow and its literate compiled protocol language XPF, formalizing the prompt-harness boundary with lifecycle-governed typed state cells that mediate actor outputs before committing shared state.

17. **[LACUNA: Safe Agents as Recursive Program Holes](https://arxiv.org/abs/2605.28617)**
   - **Authors:** Yaoyu Zhao, Yichen Xu, Oliver Bračevac et al. (6 authors) | **Venue:** 2026 | `arXiv:2605.28617` (2026-05-27, `cs.AI`)
   - **Takeaway:** Models every agent action as a typed recursive program hole `agent[T](task)` statically verified for types, capabilities, and data-flow bounds before execution.

18. **[$\lambda_A$: A Typed Lambda Calculus for LLM Agent Composition](https://arxiv.org/abs/2604.11767)**
   - **Authors:** Qin Liu | **Venue:** 2026 | `arXiv:2604.11767` (2026-04-13, `cs.PL`)
   - **Takeaway:** Presents lambda_A, a Coq-mechanized typed lambda calculus with oracle calls, bounded ReAct fixpoints, and mutable environments that embeds five major agent frameworks and detects structural config bugs across 835 GitHub repos.

19. **[Compiled AI: Deterministic Code Generation for LLM-Based Workflow Automation](https://arxiv.org/abs/2604.05150)**
   - **Authors:** Geert Trooskens, Aaron Karlsberg, Anmol Sharma et al. (9 authors) | **Venue:** 2026 | `arXiv:2604.05150` (2026-04-06, `cs.SE`)
   - **Takeaway:** We study compiled AI, a paradigm in which large language models generate executable code artifacts during a compilation phase, after which workflows execute deterministically without further model invocation.

20. **[DriftScript: A Domain-Specific Language for Programming Non-Axiomatic Reasoning Agents](https://arxiv.org/abs/2604.00043)**
   - **Authors:** Seamus Brady | **Venue:** 2026 | `arXiv:2604.00043` (2026-03-29, `cs.PL`)
   - **Takeaway:** We present DriftScript, a Lisp-like domain-specific language that compiles to Narsese.

21. **[Formal Semantics for Agentic Tool Protocols: A Process Calculus Approach](https://arxiv.org/abs/2603.24747)**
   - **Authors:** Andreas Schlapbach | **Venue:** 2026 | `arXiv:2603.24747` (2026-03-25, `cs.AI`)
   - **Takeaway:** We present the first process calculus formalization of SGD and MCP, proving they are structurally bisimilar under a well-defined mapping Phi.

22. **[LLMON: An LLM-native Markup Language to Leverage Structure and Semantics at the LLM Interface](https://arxiv.org/abs/2603.22519)**
   - **Authors:** Michael Hind, Basel Shbita, Bo Wu et al. (8 authors) | **Venue:** 2026 | `arXiv:2603.22519` (2026-03-23, `cs.SE`)
   - **Takeaway:** Textual Large Language Models (LLMs) provide a simple and familiar interface: a string of text is used for both input and output.

23. **[The $\mathbf{Y}$-Combinator for LLMs: Solving Long-Context Rot with $λ$-Calculus](https://arxiv.org/abs/2603.20105)**
   - **Authors:** Amartya Roy, Rasul Tutunov, Xiaotong Ji et al. (5 authors) | **Venue:** 2026 | `arXiv:2603.20105` (2026-03-20, `cs.LG`)
   - **Takeaway:** We introduce $λ$-RLM, a framework for long-context reasoning that replaces free-form recursive code generation with a typed functional runtime grounded in $λ$-calculus.

24. **[Turn: A Language for Agentic Computation](https://arxiv.org/abs/2603.08755)**
   - **Authors:** Muyukani Kizito | **Venue:** 2026 | `arXiv:2603.08755` (2026-03-07, `cs.PL`)
   - **Takeaway:** We present Turn, a compiled, actor-based programming language -- statically typed for schema inference, dynamically typed at the value level -- for agentic software: programs that reason and act autonomously by delegating inference to large language models (LLMs).

25. **[Structured Prompt Language: Declarative Context Management for LLMs](https://arxiv.org/abs/2602.21257)**
   - **Authors:** Wen G. Gong | **Venue:** 2026 | `arXiv:2602.21257` (2026-02-23, `cs.CL`)
   - **Takeaway:** We present SPL (Structured Prompt Language), a declarative SQL-inspired language that treats large language models as generative knowledge bases and their context windows as constrained resources.

26. **[The LLMbda Calculus: AI Agents, Conversations, and Information Flow](https://arxiv.org/abs/2602.20064)**
   - **Authors:** Zac Garby, Andrew D. Gordon, David Sands | **Venue:** 2026 | `arXiv:2602.20064` (2026-02-23, `cs.PL`)
   - **Takeaway:** Defines a call-by-value agent lambda calculus with forkable conversations and dynamic IFC labels, proving probabilistic noninterference in Lean over an executable harness.

27. **[Artificial Organisations](https://arxiv.org/abs/2602.13275)**
   - **Authors:** William Waites | **Venue:** 2026 | `arXiv:2602.13275` (2026-02-05, `cs.AI`)
   - **Takeaway:** We demonstrate this approach through the Perseverance Composition Engine, a multi-agent system for document composition.

28. **[Anka: A Domain-Specific Language for Reliable LLM Code Generation](https://arxiv.org/abs/2512.23214)**
   - **Authors:** Saif Khalfan Saif Al Mazrouei | **Venue:** 2025 | `arXiv:2512.23214` (2025-12-29, `cs.CL`)
   - **Takeaway:** Designs Anka, an explicit, low-ambiguity DSL for data pipelines that zero-shot LLMs learn in-context with 99.9% parse validity and a +40pp multi-step accuracy gain over Python.

29. **[A Declarative Language for Building And Orchestrating LLM-Powered Agent Workflows](https://arxiv.org/abs/2512.19769)**
   - **Authors:** Ivan Daunis | **Venue:** 2025 | `arXiv:2512.19769` (2025-12-22, `cs.SE`)
   - **Takeaway:** We present a declarative system that separates agent workflow specification from implementation, enabling the same pipeline definition to execute across multiple backend languages (Java, Python, Go) and deployment environments (cloud-native, on-premises).

30. **[Memelang: An Axial Grammar for LLM-Generated Vector-Relational Queries](https://arxiv.org/abs/2512.17967)**
   - **Authors:** Bri Holt | **Venue:** 2025 | `arXiv:2512.17967` (2025-12-18, `cs.DB`)
   - **Takeaway:** This paper introduces axial grammar: linear token sequences that recover multi-dimensional structure from the placement of rank-specific separator tokens.

31. **[Prompt Less, Smile More: Semantic Engineering in Lieu of Prompt Engineering](https://arxiv.org/abs/2511.19427)**
   - **Authors:** Jayanaka L. Dantanarayana, Savini Kashmira, Xiaoyu Ma et al. (6 authors) | **Venue:** 2025 | `arXiv:2511.19427` (2025-11-24, `cs.SE`)
   - **Takeaway:** We introduce Semantic Engineering, a methodology for identifying such missing intent and selectively adding and refining model guidance.

32. **[Towards Automated Governance: A DSL for Human-Agent Collaboration in Software Projects](https://arxiv.org/abs/2510.14465)**
   - **Authors:** Adem Ait, Gwendal Jouneaux, Javier Luis Cánovas Izquierdo, Jordi Cabot | **Venue:** ASE 2025, 2025 | `arXiv:2510.14465` (2025-10-16, `cs.SE`)
   - **Takeaway:** This paper presents the vision and foundational concepts for a novel Domain-Specific Language (DSL) designed to define and enforce rich governance policies in systems involving diverse stakeholders, including agents.

33. **[Open Agent Specification (Agent Spec): A Unified Representation for AI Agents](https://arxiv.org/abs/2510.04173)**
   - **Authors:** Soufiane Amini, Yassine Benajiba, Cesare Bernardis et al. (19 authors) | **Venue:** 2025 | `arXiv:2510.04173` (2025-10-05, `cs.AI`)
   - **Takeaway:** We introduce Open Agent Specification (Agent Spec), a declarative language that defines AI agents and agentic workflows in a way that is compatible across frameworks, promoting reusability, portability and interoperability of AI agents.

34. **[XML Prompting as Grammar-Constrained Interaction: Fixed-Point Semantics, Convergence Guarantees, and Human-AI Protocols](https://arxiv.org/abs/2509.08182)**
   - **Authors:** Faruk Alpay, Taylan Alpay | **Venue:** 2025 | `arXiv:2509.08182` (2025-09-09, `cs.PL`)
   - **Takeaway:** We develop a logic-first treatment of XML prompting that unifies (i) grammar-constrained decoding, (ii) fixed-point semantics over lattices of hierarchical prompts, and (iii) convergent human-AI interaction loops.

35. **[Transduction is All You Need for Structured Data Workflows](https://arxiv.org/abs/2508.15610)**
   - **Authors:** Alfio Gliozzo, Naweed Khan, Christodoulos Constantinides et al. (7 authors) | **Venue:** 2025 | `arXiv:2508.15610` (2025-08-21, `cs.AI`)
   - **Takeaway:** Introduces Agentics, a data-centric paradigm embedding LLM agents inside algebraic data types composed via typed logical transductions between schemas.

36. **[Prompt Orchestration Markup Language](https://arxiv.org/abs/2508.13948)**
   - **Authors:** Yuge Zhang, Nan Chen, Jiahang Xu, Yuqing Yang | **Venue:** 2025 | `arXiv:2508.13948` (2025-08-19, `cs.HC`)
   - **Takeaway:** To address these gaps, we introduce POML (Prompt Orchestration Markup Language).

37. **[Type-Driven Prompt Programming: From Typed Interfaces to a Calculus of Constraints](https://arxiv.org/abs/2508.12475)**
   - **Authors:** Abhijit Paul | **Venue:** TyDe 2025 (ICFP Workshop), 2025 | `arXiv:2508.12475` (2025-08-17, `cs.PL`)
   - **Takeaway:** Surveys typed prompt programming systems and outlines Lambda Prompt, a dependently typed calculus with probabilistic refinements and constraint-preserving optimizations for prompt compilers.

38. **[Composable Effect Handling for Programming LLM-integrated Scripts](https://arxiv.org/abs/2507.22048)**
   - **Authors:** Di Wang | **Venue:** 2025 | `arXiv:2507.22048` (2025-07-29, `cs.PL`)
   - **Takeaway:** This paper proposes using composable effect handling to separate workflow logic from effectful operations, such as LLM calls, I/O, and concurrency, enabling modularity without sacrificing the opportunity for performance optimization.

39. **[Representing Prompting Patterns with PDL: Compliance Agent Case Study](https://arxiv.org/abs/2507.06396)**
   - **Authors:** Mandana Vaziri, Louis Mandel, Yuji Watanabe et al. (6 authors) | **Venue:** ICML 2025 Workshop on Programmatic Representations for Agent Learning, 2025 | `arXiv:2507.06396` (2025-07-08, `cs.AI`)
   - **Takeaway:** We present the Prompt Declaration Language (PDL), a novel approach to prompt representation that tackles this fundamental complexity by bringing prompts to the forefront, enabling manual and automatic prompt tuning while capturing the composition of LLM calls together with rule-based...

40. **[Quasar: A Programming Language Specialized for LLM Code Actions](https://arxiv.org/abs/2506.12202)**
   - **Authors:** Stephen Mell, Botong Zhang, David Mell et al. (8 authors) | **Venue:** COLM 2026, 2025 | `arXiv:2506.12202` (2025-06-13, `cs.PL`)
   - **Takeaway:** Introduces Quasar, a programming language specialized for LLM code actions that separates internal logic from effect-annotated external tool calls to enable access control, autoparallelization, and conformal uncertainty tracking.

41. **[AutoPDL: Automatic Prompt Optimization for LLM Agents](https://arxiv.org/abs/2504.04365)**
   - **Authors:** Claudio Spiess, Mandana Vaziri, Louis Mandel, Martin Hirzel | **Venue:** AutoML 2025 Methods Track, 2025 | `arXiv:2504.04365` (2025-04-06, `cs.LG`)
   - **Takeaway:** Frames agentic prompt optimization as source-to-source compilation over PDL programs, searching jointly over agentic patterns and emitting human-editable PDL (+9.2pp accuracy).

42. **[Pel, A Programming Language for Orchestrating AI Agents](https://arxiv.org/abs/2505.13453)**
   - **Authors:** Behnam Mohammadi | **Venue:** 2025 | `arXiv:2505.13453` (2025-04-03, `cs.PL`)
   - **Takeaway:** Proposes a minimal homoiconic Lisp-family orchestration language enforcing capability control directly at the constrained-decoding grammar level with REPeL restarts.

43. **[LLM-AutoDiff: Auto-Differentiate Any LLM Workflow](https://arxiv.org/abs/2501.16673)**
   - **Authors:** Li Yin, Zhangyang Wang | **Venue:** 2025 | `arXiv:2501.16673` (2025-01-28, `cs.CL`)
   - **Takeaway:** We introduce LLM-AutoDiff: a novel framework for Automatic Prompt Engineering (APE) that extends textual gradient-based methods (such as Text-Grad) to multi-component, potentially cyclic LLM architectures.

44. **[Effective LLM-Driven Code Generation with Pythoness](https://arxiv.org/abs/2501.02138)**
   - **Authors:** Kyla H. Levin, Kyle Gwilt, Emery D. Berger, Stephen N. Freund | **Venue:** 2025 | `arXiv:2501.02138` (2025-01-03, `cs.PL`)
   - **Takeaway:** We propose an embedded domain-specific language (DSL), Pythoness, to address those challenges. In Pythoness, developers program with LLMs at a higher level of abstraction.

45. **[PDL: A Declarative Prompt Programming Language](https://arxiv.org/abs/2410.19135)**
   - **Authors:** Mandana Vaziri, Louis Mandel, Claudio Spiess, Martin Hirzel | **Venue:** 2024 | `arXiv:2410.19135` (2024-10-24, `cs.AI`)
   - **Takeaway:** Introduces IBM's YAML-based declarative prompt language keeping prompt text explicit while composing model calls, tool invocations, JSON-Schema checks, and control flow.

46. **[Statically Contextualizing Large Language Models with Typed Holes](https://arxiv.org/abs/2409.00921)**
   - **Authors:** Andrew Blinn, Xiang Li, June Hyung Kim, Cyrus Omar | **Venue:** OOPSLA 2024, 2024 | `arXiv:2409.00921` (2024-09-02, `cs.PL`)
   - **Takeaway:** Integrates LLMs with Hazel's typed-hole live language server and proposes ChatLSP to supply token-efficient, semantically local static type and binding context during code synthesis.

47. **[Toward Programming Languages for Reasoning: Humans, Symbolic Systems, and AI Agents](https://arxiv.org/abs/2407.06356)**
   - **Authors:** Mark Marron | **Venue:** 2024 | `arXiv:2407.06356` (2024-07-08, `cs.PL`)
   - **Takeaway:** Argues that humans, symbolic tools, and AI agents share the same semantic-reasoning bottleneck and proposes radical language simplification via the Bosque platform to eliminate reasoning anti-features.

48. **[APPL: A Prompt Programming Language for Harmonious Integration of Programs and Large Language Model Prompts](https://arxiv.org/abs/2406.13161)**
   - **Authors:** Honghua Dong, Qidong Su, Yubo Gao et al. (8 authors) | **Venue:** 2024 | `arXiv:2406.13161` (2024-06-19, `cs.AI`)
   - **Takeaway:** Embeds lexical prompt scopes, automatic context accumulation, asynchronous future parallelism, and deterministic trace replay natively into Python.

49. **[Opportunistically Parallel Lambda Calculus](https://arxiv.org/abs/2405.11361)**
   - **Authors:** Stephen Mell, Konstantinos Kallas, Steve Zdancewic, Osbert Bastani | **Venue:** Proc. ACM Program. Lang. 9, OOPSLA2, Article 365 (October 20, 2024 | `arXiv:2405.11361` (2024-05-18, `cs.PL`)
   - **Takeaway:** To address this, we propose a novel opportunistic evaluation strategy for scripting languages based on a core lambda calculus that automatically dispatches independent external calls in parallel and streams their results.

50. **[MTP: A Meaning-Typed Language Abstraction for AI-Integrated Programming](https://arxiv.org/abs/2405.08965)**
   - **Authors:** Jayanaka L. Dantanarayana, Yiping Kang, Kugesan Sivasothynathan et al. (9 authors) | **Venue:** OOPSLA 2025, 2025 | `arXiv:2405.08965` (2024-05-14, `cs.PL`)
   - **Takeaway:** Introduces Meaning-Typed Programming in Jac (by llm()), extracting semantic intent from AST types and names via MT-IR to cut LOC by 45% and speed completion by 3.2x.

51. **[Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030)**
   - **Authors:** Xingyao Wang, Yangyi Chen, Lifan Yuan et al. (7 authors) | **Venue:** ICML 2024, 2024 | `arXiv:2402.01030` (2024-02-01, `cs.CL`)
   - **Takeaway:** Proposes CodeAct, consolidating LLM agent tool use and multi-turn environment interaction into executable Python code actions rather than rigid JSON/text formats for up to 20% higher task success.

52. **[SymbolicAI: A framework for logic-based approaches combining generative models and solvers](https://arxiv.org/abs/2402.00854)**
   - **Authors:** Marius-Constantin Dinu, Claudiu Leoveanu-Condrei, Markus Holzleitner et al. (5 authors) | **Venue:** 2024 | `arXiv:2402.00854` (2024-02-01, `cs.LG`)
   - **Takeaway:** We introduce SymbolicAI, a versatile and modular framework employing a logic-based approach to concept learning and flow management in generative processes.

53. **[DSPy Assertions: Computational Constraints for Self-Refining Language Model Pipelines](https://arxiv.org/abs/2312.13382)**
   - **Authors:** Arnav Singhvi, Manish Shetty, Shangyin Tan et al. (7 authors) | **Venue:** 2023 | `arXiv:2312.13382` (2023-12-20, `cs.CL`)
   - **Takeaway:** We introduce LM Assertions, a programming construct for expressing computational constraints that LMs should satisfy.

54. **[SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104)**
   - **Authors:** Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie et al. (12 authors) | **Venue:** NeurIPS 2024, 2024 | `arXiv:2312.07104` (2023-12-12, `cs.AI`)
   - **Takeaway:** Co-designs a multi-call structured generation DSL with RadixAttention prefix-tree KV-cache reuse and compressed FSM decoding for up to 6.4x higher throughput.

55. **[An LLM Compiler for Parallel Function Calling](https://arxiv.org/abs/2312.04511)**
   - **Authors:** Sehoon Kim, Suhong Moon, Ryan Tabrizi et al. (7 authors) | **Venue:** ICML 2024, 2023 | `arXiv:2312.04511` (2023-12-07, `cs.CL`)
   - **Takeaway:** To address this, we introduce LLMCompiler, which executes functions in parallel to efficiently orchestrate multiple function calls.

56. **[DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714)**
   - **Authors:** Omar Khattab, Arnav Singhvi, Paridhi Maheshwari et al. (13 authors) | **Venue:** ICLR 2024, 2024 | `arXiv:2310.03714` (2023-10-05, `cs.CL`)
   - **Takeaway:** Reframes LLM pipelines as declarative graphs of typed signatures and parameterized modules compiled automatically via teleprompter optimizers against target metrics.

57. **[AskIt: Unified Programming Interface for Programming with Large Language Models](https://arxiv.org/abs/2308.15645)**
   - **Authors:** Katsumi Okuda, Saman Amarasinghe | **Venue:** CGO 2024, 2023 | `arXiv:2308.15645` (2023-08-29, `cs.PL`)
   - **Takeaway:** Introduces AskIt, a TypeScript/Python DSL unifying direct LLM task invocation and LLM-driven code generation through type-guided output control and template-based function definitions.

58. **[Scallop: A Language for Neurosymbolic Programming](https://arxiv.org/abs/2304.04812)**
   - **Authors:** Ziyang Li, Jiani Huang, Mayur Naik | **Venue:** 2023 | `arXiv:2304.04812` (2023-04-10, `cs.PL`)
   - **Takeaway:** We present Scallop, a language which combines the benefits of deep learning and logical reasoning.

59. **[Prompting Is Programming: A Query Language for Large Language Models](https://arxiv.org/abs/2212.06094)**
   - **Authors:** Luca Beurer-Kellner, Marc Fischer, Martin Vechev | **Venue:** PLDI 2023, 2023 | `arXiv:2212.06094` (2022-12-12, `cs.CL`)
   - **Takeaway:** Introduces Language Model Programming (LMP) and LMQL, compiling declarative where constraints and control flow into eager token masks cutting API costs by 26-85%.

### 2. Token Efficiency, Syntax Design & Empirical PL-for-LLM Studies (45 papers)

60. **[AgentScript-Eval: Benchmarking LLMs and Agents for Code Generation in an Enterprise DSL](https://arxiv.org/abs/2611.13183)**
   - **Authors:** Dipin Khati, Shubham Mehrotra, Bin Bi et al. (8 authors) | **Venue:** NeurIPS 2026 Workshop (AABA4ET), 2026 | `arXiv:2611.13183` (2026-11-09, `cs.SE`)
   - **Takeaway:** Benchmarks 100 tasks in Salesforce's unseen AgentScript DSL: all models score 0% zero-shot from scratch, while compile-edit loops (~2x gain) and crisp docs dominate.

61. **[FlowPlan: Reducing the Token Cost of Coding Agents with Abstraction-Guided Planning and Verification](https://arxiv.org/abs/2611.13241)**
   - **Authors:** Melika Sepidband, Jiho Shin, Song Wang, Hadi Hemmati | **Venue:** 2026 | `arXiv:2611.13241` (2026-11-09, `cs.SE`)
   - **Takeaway:** Reduces coding-agent token consumption by 24-68% across SWE-bench and SecBench without hurting resolution rates by planning and verifying edits over per-function control- and data-flow graph deltas.

62. **[DSL-Bench: Evaluating and Explaining LLM Code Generation Across Domain-Specific Languages](https://arxiv.org/abs/2611.05168)**
   - **Authors:** Zihan Zhou, Mingxi Ye, Yan Gao et al. (5 authors) | **Venue:** 2026 | `arXiv:2611.05168` (2026-11-03, `cs.SE`)
   - **Takeaway:** Evaluates 7 LLMs across 18 executable DSLs with syntax and semantic oracles, finding 31.4% syntax vs. 11.6% semantic pass rates with 77% of variance driven by DSL knowledge demand rather than model choice.

63. **[Predicting Program Exit Code with LLMs and Programming Language Semantics](https://arxiv.org/abs/2609.00579)**
   - **Authors:** Lara Marinov, Aditya Thimmaiah, Jayanth Srinivasa et al. (5 authors) | **Venue:** LMPL 2026, 2026 | `arXiv:2609.00579` (2026-09-01, `cs.PL`)
   - **Takeaway:** We study if LLMs lean on priors or given semantics with a novel task--Program Executability Prediction (PrEx)--that asks models to predict whether a program is semantically valid or invalid (and, if invalid, which formal rule it violates) given the program's syntax and operational...

64. **[BC-Bench: Evaluating Agentic Engineering in a Domain-Specific Language for ERP](https://arxiv.org/abs/2608.20851)**
   - **Authors:** Haoran Sun, Klaus Marius Hansen | **Venue:** 2026 | `arXiv:2608.20851` (2026-08-21, `cs.SE`)
   - **Takeaway:** We introduce BC-Bench, a benchmark designed to evaluate agentic engineering on real-world tasks in AL, the DSL for Microsoft Dynamics 365 Business Central.

65. **[LangChoiceBench: Measuring and Explaining Programming-Language Choice in LLMs](https://arxiv.org/abs/2608.06041)**
   - **Authors:** Lukas Twist, Twm Stone, Helen Yannakoudakis, Jie M. Zhang | **Venue:** EACL 2027, 2026 | `arXiv:2608.06041` (2026-08-06, `cs.SE`)
   - **Takeaway:** Benchmarks 25 LLMs across 28 project areas where Python is a poor default, revealing pervasive automatic Python over-selection, 'phantom evidence' rationalizations, and reasoning-implementation contradictions.

66. **[The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](https://arxiv.org/abs/2607.22807)**
   - **Authors:** Zixuan Wu, Carolyn Jane Anderson, Arjun Guha | **Venue:** 2026 | `arXiv:2607.22807` (2026-07-24, `cs.SE`)
   - **Takeaway:** Full-trajectory analysis across Python, Java, Rust, and OCaml proving total token cost is dominated by failed compile-edit loops rather than surface code verbosity.

67. **[Beyond Text Editing: Algebraic Manipulation of Source Code](https://arxiv.org/abs/2607.18742)**
   - **Authors:** Kevin Pulo | **Venue:** ICSME 2026, 2026 | `arXiv:2607.18742` (2026-07-21, `cs.SE`)
   - **Takeaway:** Proposes source code algebra using composable algebraic transformation operators instead of text diffs, cutting cross-file refactoring token cost by 1-2 orders of magnitude.

68. **[Teaching LLMs a Low-Resource Language: Enhancing Code Completion in Pharo](https://arxiv.org/abs/2607.04939)**
   - **Authors:** Kilian Kier, Alessandro Giagnorio, Omar AbedelKader et al. (8 authors) | **Venue:** hal-05669775, 2026 | `arXiv:2607.04939` (2026-07-06, `cs.SE`)
   - **Takeaway:** Second, we introduce a set of Pharo code completion benchmarks designed to evaluate whether models (i) learn Pharo's syntax and (ii) accurately complete masked Pharo code from real-world GitHub repositories.

69. **[MirrorCode: AI can rebuild entire programs from behavior alone](https://arxiv.org/abs/2606.30182)**
   - **Authors:** Tom Adamczewski, David Owen, David Rein et al. (7 authors) | **Venue:** 2026 | `arXiv:2606.30182` (2026-06-29, `cs.AI`)
   - **Takeaway:** To address these challenges, we introduce MirrorCode, a long-horizon coding benchmark based on reimplementing entire software projects.

70. **[Text2DSL: LLM-Based Code Generation for Domain-Specific Languages](https://arxiv.org/abs/2606.22586)**
   - **Authors:** Alexander V. Kozachok, Alexander M. Nazimov, Shamil G. Magomedov | **Venue:** KES 2026, 2026 | `arXiv:2606.22586` (2026-06-21, `cs.AI`)
   - **Takeaway:** We introduce the PolkitBench dataset comprising 4,204 verified natural-language-to-Polkit-rule pairs, each validated through a three-level AST-based pipeline.

71. **[No Resource, No Benchmarks, No Problem? Evaluating and Improving LLMs for Code Generation in No-Resource Languages](https://arxiv.org/abs/2606.16827)**
   - **Authors:** Alessandro Giagnorio, Alberto Martin-Lopez, Gabriele Bavota | **Venue:** IEEE TSE 2026, 2026 | `arXiv:2606.16827` (2026-06-15, `cs.SE`)
   - **Takeaway:** Large Language Models (LLMs) have significantly advanced the automation of software engineering tasks.

72. **[Do programming languages still matter to your AI coding agent teammate? Evidence at scale from chess engines](https://arxiv.org/abs/2606.13763)**
   - **Authors:** Mathieu Acher, Jean-Marc Jézéquel | **Venue:** 2026 | `arXiv:2606.13763` (2026-06-11, `cs.SE`)
   - **Takeaway:** Evaluates coding agents building 34 chess engines across 17 languages, showing agents are polyglot yet language choice still governs performance, cost, and verification rigor.

73. **[Frontier Coding Agents Use Metaprogramming to Adapt to Unfamiliar Programming Languages](https://arxiv.org/abs/2606.10933)**
   - **Authors:** Aman Sharma, Sushrut Thorat, Paras Chopra | **Venue:** 2026 | `arXiv:2606.10933` (2026-06-09, `cs.AI`)
   - **Takeaway:** Discovers frontier coding agents avoid authoring unfamiliar esoteric syntax directly, instead writing Python code generators debugged against the target interpreter.

74. **[Type-Error Ablation and AI Coding Agents](https://arxiv.org/abs/2606.01522)**
   - **Authors:** Shriram Krishnamurthi, Matthew Flatt | **Venue:** 2026 | `arXiv:2606.01522` (2026-06-01, `cs.PL`)
   - **Takeaway:** Controlled type-error ablations prove agents repair code better with more detailed compiler diagnostics (such as full unification stacks), overturning terse human-factors rules.

75. **[From Text to DSL: Evaluating Grammar-Based Model Generation Using Open LLMs](https://arxiv.org/abs/2605.15865)**
   - **Authors:** Junaid Baber, Nicolas Hili, Didier Schwab et al. (5 authors) | **Venue:** 2026 | `arXiv:2605.15865` (2026-05-15, `cs.SE`)
   - **Takeaway:** In this paper, we evaluate whether open-source LLMs of varying sizes (0.5B to 32B parameters) can generate DSL-conformant models using only few-shot prompting, without any fine-tuning.

76. **[Syntax Without Semantics: Teaching Large Language Models to Code in an Unseen Language](https://arxiv.org/abs/2605.15607)**
   - **Authors:** Vinayshekhar Bannihatti Kumar, Disha Makhija, Manoj Ghuhan Arivazhagan, Rashmi Gangadharaiah | **Venue:** COLM 2026, 2026 | `arXiv:2605.15607` (2026-05-15, `cs.CL`)
   - **Takeaway:** Evaluates frontier and fine-tuned models on PyLang, a minimal language absent from pretraining, uncovering an 'implementation fidelity gap' where models learn syntax and select correct algorithms yet trail Python by up to 19%.

77. **[Co-Located Tests, Better AI Code: How Test Syntax Structure Affects Foundation Model Code Generation](https://arxiv.org/abs/2604.19826)**
   - **Authors:** Éric Jacopin | **Venue:** 2026 | `arXiv:2604.19826` (2026-04-20, `cs.SE`)
   - **Takeaway:** We investigate whether this choice affects AI code generation quality. We conduct a large-scale empirical study (830+ generated files, 12 models, 3 providers) using SEGA, a three-dimensional evaluation framework measuring Determinism, Preservation, and Correctness.

78. **[AI Coding Agents Need Better Compiler Remarks](https://arxiv.org/abs/2604.13927)**
   - **Authors:** Akash Deo, Simone Campanoni, Tommy McMichen | **Venue:** CoDAIM 2026, 2026 | `arXiv:2604.13927` (2026-04-15, `cs.PL`)
   - **Takeaway:** Shows ambiguous human-oriented compiler optimization remarks induce semantic hallucinations, whereas structured machine-actionable remarks achieve a 3.3x higher success rate.

79. **[Compact Constraint Encoding for LLM Code Generation: An Empirical Study of Token Economics and Constraint Compliance](https://arxiv.org/abs/2604.07192)**
   - **Authors:** Hanzhang Tang | **Venue:** 2026 | `arXiv:2604.07192` (2026-04-08, `cs.SE`)
   - **Takeaway:** Measures compact structured constraint headers across 11 models and 830+ runs, achieving 71% constraint-token and 25-30% total-prompt savings with unchanged compliance while counter-intuitive constraints remain brittle.

80. **[CODESTRUCT: Code Agents over Structured Action Spaces](https://arxiv.org/abs/2604.05407)**
   - **Authors:** Myeongsoo Kim, Joe Hsu, Dingmin Wang et al. (6 authors) | **Venue:** ACL 2026, 2026 | `arXiv:2604.05407` (2026-04-07, `cs.AI`)
   - **Takeaway:** Replaces line-matching text diffs with syntax-validated AST edits, raising SWE-Bench Verified Pass@1 by 1.2-5.0% while cutting token use by 12-38%.

81. **[Tokka-Bench: Evaluating Tokenizers Across 100 Natural and 20 Programming Languages](https://arxiv.org/abs/2610.08794)**
   - **Authors:** Ben Gubler | **Venue:** 2026 | `arXiv:2610.08794` (2026-03-25, `cs.CL`)
   - **Takeaway:** Benchmarks seven BPE tokenizers across 100 natural and 20 programming languages, finding frontier tokenizers have largely converged on PL tokenization efficiency.

82. **[CangjieBench: Benchmarking LLMs on a Low-Resource General-Purpose Programming Language](https://arxiv.org/abs/2603.14501)**
   - **Authors:** Junhang Cheng, Fang Liu, Jia Li et al. (6 authors) | **Venue:** ESEM 2026, 2026 | `arXiv:2603.14501` (2026-03-15, `cs.SE`)
   - **Takeaway:** Evaluates direct, syntax-constrained, RAG, and agentic generation on the low-resource general-purpose language Cangjie (248 tasks), finding syntax constraints optimize cost-accuracy while agents maximize accuracy at high token cost.

83. **[EsoLang-Bench: Evaluating Genuine Reasoning in Large Language Models via Esoteric Programming Languages](https://arxiv.org/abs/2603.09678)**
   - **Authors:** Aman Sharma, Paras Chopra | **Venue:** 2026 | `arXiv:2603.09678` (2026-03-10, `cs.AI`)
   - **Takeaway:** Introduces EsoLang-Bench across five Turing-complete esoteric languages, showing frontier models drop from 100% in Python/JS to 0-11% on identical algorithms outside their pretraining distribution.

84. **[SWE-AGI: Benchmarking Specification-Driven Software Construction with MoonBit in the Era of Autonomous Agents](https://arxiv.org/abs/2602.09447)**
   - **Authors:** Zhirui Zhang, Hongbo Zhang, Haoxiang Fei et al. (14 authors) | **Venue:** 2026 | `arXiv:2602.09447` (2026-02-10, `cs.SE`)
   - **Takeaway:** We introduce SWE-AGI, an open-source benchmark for evaluating end-to-end, specification-driven construction of software systems written in MoonBit.

85. **[Token-Oriented Object Notation vs JSON: A Benchmark of Plain and Constrained Decoding Generation](https://arxiv.org/abs/2603.03306)**
   - **Authors:** Ivan Matveev | **Venue:** 2026 | `arXiv:2603.03306` (2026-02-08, `cs.CL`)
   - **Takeaway:** Recently presented Token-Oriented Object Notation (TOON) aims to replace JSON as a serialization format for passing structured data to LLMs with significantly reduced token usage.

86. **[Bridging the Knowledge Void: Inference-time Acquisition of Unfamiliar Programming Languages for Coding Tasks](https://arxiv.org/abs/2602.06976)**
   - **Authors:** Chen Shen, Wei Cheng, Jingyue Yang et al. (6 authors) | **Venue:** 2026 | `arXiv:2602.06976` (2026-01-16, `cs.CL`)
   - **Takeaway:** Investigates Inference-time Language Acquisition via ILA-agent, equipping LLMs with documentation-exploration and execution-verification tools to master the unfamiliar statically typed language Cangjie.

87. **[ShortCoder: Knowledge-Augmented Syntax Optimization for Token-Efficient Code Generation](https://arxiv.org/abs/2601.09703)**
   - **Authors:** Sicong Liu, Yanxian Huang, Mingwei Liu et al. (9 authors) | **Venue:** 2026 | `arXiv:2601.09703` (2026-01-14, `cs.SE`)
   - **Takeaway:** Combines ten AST-preserving Python simplification rules with ShorterCodeBench and conciseness-aware fine-tuning for 18.1-37.8% generation-efficiency gains.

88. **[Token Sugar: Making Source Code Sweeter for LLMs through Token-Efficient Shorthand](https://arxiv.org/abs/2512.08266)**
   - **Authors:** Zhensu Sun, Chengran Yang, Xiaoning Du et al. (6 authors) | **Venue:** ASE 2025, 2025 | `arXiv:2512.08266` (2025-12-09, `cs.SE`)
   - **Takeaway:** Mines 799 high-frequency token-heavy code idioms into reversible shorthand, yielding up to 15.1% source compression and 11.2% generation-token savings.

89. **[LLMs Lean on Priors, Not Programming Language Semantics](https://arxiv.org/abs/2510.03415)**
   - **Authors:** Aditya Thimmaiah, Jiyang Zhang, Jayanth Srinivasa et al. (5 authors) | **Venue:** ICML 2026, 2025 | `arXiv:2510.03415` (2025-10-03, `cs.PL`)
   - **Takeaway:** Introduces PLSemanticsBench to test small-step and K semantics execution under mutated operators, showing frontier LLM accuracy plunges 40-60pp when supplied formal semantics conflict with pretrained priors.

90. **[CodeChemist: Test-Time Scaling for Low-Resource Code Generation via Functional Knowledge Transfer](https://arxiv.org/abs/2510.00501)**
   - **Authors:** Kaixin Wang, Tianlin Li, Xiaoyu Zhang et al. (9 authors) | **Venue:** ICML 2026, 2025 | `arXiv:2510.00501` (2025-10-01, `cs.SE`)
   - **Takeaway:** In this work, we introduce CodeChemist, a simple yet effective, training-free test-time scaling framework that transfers the model's functional knowledge from high-resource to low-resource PLs via synthesized test cases, without relying on external models.

91. **[The Hidden Cost of Readability: How Code Formatting Silently Consumes Your LLM Budget](https://arxiv.org/abs/2508.13666)**
   - **Authors:** Dangfeng Pan, Zhensu Sun, Cenyuan Zhang et al. (5 authors) | **Venue:** ICSE 2026, 2025 | `arXiv:2508.13666` (2025-08-19, `cs.SE`)
   - **Takeaway:** To figure out the role played by formatting elements, we conduct a comprehensive empirical study to evaluate the impact of code formatting on LLM performance and efficiency.

92. **[Agnostics: Learning to Code in Any Programming Language via Reinforcement with a Universal Learning Environment](https://arxiv.org/abs/2508.04865)**
   - **Authors:** Aleksander Boruch-Gruszecki, Yangtian Zi, Zixuan Wu et al. (7 authors) | **Venue:** ICLR 2026, 2025 | `arXiv:2508.04865` (2025-08-06, `cs.LG`)
   - **Takeaway:** We introduce Agnostics, a language-agnostic post-training pipeline that eliminates this per-language engineering.

93. **[cAST: Enhancing Code Retrieval-Augmented Generation with Structural Chunking via Abstract Syntax Tree](https://arxiv.org/abs/2506.15655)**
   - **Authors:** Yilin Zhang, Xinran Zhao, Zora Zhiruo Wang et al. (6 authors) | **Venue:** 2025 | `arXiv:2506.15655` (2025-06-18, `cs.SE`)
   - **Takeaway:** We propose chunking via Abstract Syntax Trees (\ourwork), a structure-aware method that recursively breaks large AST nodes into smaller chunks and merges sibling nodes while respecting size limits.

94. **[A Study of LLMs' Preferences for Libraries and Programming Languages](https://arxiv.org/abs/2503.17181)**
   - **Authors:** Lukas Twist, Mark Harman, Don Syme et al. (7 authors) | **Venue:** ACL 2026 Findings, 2025 | `arXiv:2503.17181` (2025-03-21, `cs.SE`)
   - **Takeaway:** The LLMs we study also show a significant preference toward Python as their default language. For high-performance project initialisation tasks where Python is not the optimal language, it remains the dominant choice in 58% of cases, and Rust is not used once.

95. **[Programming Language Confusion: When Code LLMs Can't Keep their Languages Straight](https://arxiv.org/abs/2503.13620)**
   - **Authors:** Micheline Bénédicte Moumoula, Serge Lionel Nikiema, Abdoul Kader Kabore et al. (5 authors) | **Venue:** SANER 2026, 2025 | `arXiv:2503.13620` (2025-03-17, `cs.SE`)
   - **Takeaway:** Identifies and measures Programming Language Confusion across 10 LLMs and six datasets, showing systematic defaults toward Python, cross-syntax drift (C#/Java), and amplification under quantization.

96. **[Grammar-Based Code Representation: Is It a Worthy Pursuit for LLMs?](https://arxiv.org/abs/2503.05507)**
   - **Authors:** Qingyuan Liang, Zhao Zhang, Zeyu Sun et al. (12 authors) | **Venue:** 2025 | `arXiv:2503.05507` (2025-03-07, `cs.PL`)
   - **Takeaway:** To explore this, we develop a series of billion-scale GrammarCoder models, incorporating grammar rules in the code generation process.

97. **[Enhancing Code Generation for Low-Resource Languages: No Silver Bullet](https://arxiv.org/abs/2501.19085)**
   - **Authors:** Alessandro Giagnorio, Alberto Martin-Lopez, Gabriele Bavota | **Venue:** 2025 | `arXiv:2501.19085` (2025-01-31, `cs.SE`)
   - **Takeaway:** We present an empirical study investigating the effectiveness of several approaches for boosting LLMs' performance on low-resource languages, namely: (i) a classic fine-tuning, which is however capped in size by the scarcity of training data; (ii) three variants of in-context...

98. **[A Comparative Study of DSL Code Generation: Fine-Tuning vs. Optimized Retrieval Augmentation](https://arxiv.org/abs/2407.02742)**
   - **Authors:** Nastaran Bassamzadeh, Chhaya Methani | **Venue:** 2024 | `arXiv:2407.02742` (2024-07-03, `cs.SE`)
   - **Takeaway:** In this paper, we present optimizations for using Retrieval Augmented Generation (or RAG) with LLMs for DSL generation along with an ablation study comparing these strategies.

99. **[Synthetic Programming Elicitation for Text-to-Code in Very Low-Resource Programming and Formal Languages](https://arxiv.org/abs/2406.03636)**
   - **Authors:** Federico Mora, Justin Wong, Haley Lepe et al. (9 authors) | **Venue:** 2024 | `arXiv:2406.03636` (2024-06-05, `cs.PL`)
   - **Takeaway:** Inspired by a technique called natural programming elicitation, we propose designing an intermediate language that LLMs "naturally" know how to use and which can be automatically compiled to a target VLPL.

100. **[AI Coders Are Among Us: Rethinking Programming Language Grammar Towards Efficient Code Generation](https://arxiv.org/abs/2404.16333)**
   - **Authors:** Zhensu Sun, Xiaoning Du, Zhou Yang et al. (5 authors) | **Venue:** ISSTA 2024, 2024 | `arXiv:2404.16333` (2024-04-25, `cs.SE`)
   - **Takeaway:** Introduces AI-oriented AST-isomorphic grammar via SimPy, reducing Python token usage by 10.4-13.5% with lossless round-tripping.

101. **[Compiler generated feedback for Large Language Models](https://arxiv.org/abs/2403.14714)**
   - **Authors:** Dejan Grubisic, Chris Cummins, Volker Seeker, Hugh Leather | **Venue:** 2024 | `arXiv:2403.14714` (2024-03-18, `cs.PL`)
   - **Takeaway:** Evaluates feeding compiler verification and instruction-count feedback back to an LLM optimizing LLVM IR code size, finding modest gains over -Oz compared to multi-sample generation.

102. **[AST-T5: Structure-Aware Pretraining for Code Generation and Understanding](https://arxiv.org/abs/2401.03003)**
   - **Authors:** Linyuan Gong, Mostafa Elhoushi, Alvin Cheung | **Venue:** ICML 2024, 2024 | `arXiv:2401.03003` (2024-01-05, `cs.SE`)
   - **Takeaway:** We introduce AST-T5, a novel pretraining paradigm that leverages the Abstract Syntax Tree (AST) for enhanced code generation, transpilation, and understanding.

103. **[Knowledge Transfer from High-Resource to Low-Resource Programming Languages for Code LLMs](https://arxiv.org/abs/2308.09895)**
   - **Authors:** Federico Cassano, John Gouwar, Francesca Lucchetti et al. (10 authors) | **Venue:** 2023 | `arXiv:2308.09895` (2023-08-19, `cs.PL`)
   - **Takeaway:** This paper presents an effective approach for boosting the performance of Code LLMs on low-resource languages using semi-synthetic data.

104. **[The potential of LLMs for coding with low-resource and domain-specific programming languages](https://arxiv.org/abs/2307.13018)**
   - **Authors:** Artur Tarassow | **Venue:** 2023 | `arXiv:2307.13018` (2023-07-24, `cs.CL`)
   - **Takeaway:** This paper presents a study on the feasibility of using large language models (LLM) for coding with low-resource and domain-specific programming languages that typically lack the amount of data required for effective LLM processing techniques.

### 3. Formal Verification, Type-Directed & Proof-Carrying Agent Coding (89 papers)

#### 3A. Constrained, Type-Directed & Semantic Decoding (37 papers)

105. **[From Grammar Deltas to Token Masks: Incremental Constrained Decoding under Runtime Grammar Evolution](https://arxiv.org/abs/2611.32807)**
   - **Authors:** Hantao Hua, Jiming Su, Yonggang Che, Feng Zhu | **Venue:** 2026 | `arXiv:2611.32807` (2026-11-24, `cs.CL`)
   - **Takeaway:** We introduce GramDelta, an incremental framework for constrained decoding with append-only runtime grammar updates.

106. **[Grammar-as-a-Drafter: More Tokens per Speculative Decoding Step on Grammar-Constrained Structured Outputs](https://arxiv.org/abs/2611.28349)**
   - **Authors:** John Zhang, Silky Arora | **Venue:** 2026 | `arXiv:2611.28349` (2026-11-20, `cs.CL`)
   - **Takeaway:** We present Grammar-as-a-Drafter (GaaD), which makes the grammar a second drafter.

107. **[Symbolic Synthesis with Token-Level LLM Guidance](https://arxiv.org/abs/2611.11057)**
   - **Authors:** Derek Egolf, Stavros Tripakis | **Venue:** 2026 | `arXiv:2611.11057` (2026-11-08, `cs.PL`)
   - **Takeaway:** We propose a synergistic combination of classical program synthesis techniques and contemporary large language models (LLMs) to solve the problem of recursive program synthesis from first-order logic specifications.

108. **[No More Import Errors: Constrained Decoding for Guaranteed Valid Imports in LLM-Generated Tests](https://arxiv.org/abs/2610.41878)**
   - **Authors:** Konstantinos Kitsios, Matteo Biagiola, Guido Salvaneschi, Alberto Bacchelli | **Venue:** 2026 | `arXiv:2610.41878` (2026-10-30, `cs.SE`)
   - **Takeaway:** We propose Constrained Beam Decoding with Lookup (CBDL), a novel method that guarantees import validity while addressing import streaks by avoiding premature commitment to tokens that lead to repetitive imports.

109. **[AGDecode: Semantic Attribute Grammar Derivatives for Safety-Constrained Decoding of Large Language Models](https://arxiv.org/abs/2610.36105)**
   - **Authors:** Rajan Maghera, Asher Tempest Arya, Aren A. Babikian et al. (5 authors) | **Venue:** 2026 | `arXiv:2610.36105` (2026-10-26, `cs.SE`)
   - **Takeaway:** Introduces AGDecode, a Rocq-mechanized semantic constrained decoding framework using attribute-grammar derivatives over partial ASTs discharged by SMT/CHC solvers to guarantee null-pointer and div-by-zero safety.

110. **[GrammarRL: Effective Grammar-Constrained Decoding via Reinforcement Learning](https://arxiv.org/abs/2609.39869)**
   - **Authors:** Gabriele Tuccio, Antonino Furnari, Aldo Gangemi, Misael Mongiovì | **Venue:** 2026 | `arXiv:2609.39869` (2026-09-30, `cs.AI`)
   - **Takeaway:** We introduce GrammarRL, a label-free reinforcement learning method that adapts language models to grammar constraints without requiring annotated data.

111. **[Semantic Prefix Oracles for LLM Decoding: Contracts and Differential Validation](https://arxiv.org/abs/2609.35425)**
   - **Authors:** Paul Kronlund-Drouault | **Venue:** 2026 | `arXiv:2609.35425` (2026-09-28, `cs.PL`)
   - **Takeaway:** Executes declarative semantic scope and typing rules during Earley parsing under formally validated safe-pruning contracts (+15.2pt over syntax-only decoding).

112. **[Constrained Decoding Eliminates Structural Failures in Small LLMs but Reveals a Scale-Dependent Semantic Gap](https://arxiv.org/abs/2609.23742)**
   - **Authors:** Akash Chavan | **Venue:** 2026 | `arXiv:2609.23742` (2026-09-20, `cs.CL`)
   - **Takeaway:** We introduce a two-axis evaluation that separates structural correctness (schema validity) from semantic correctness (content accuracy).

113. **[Trie Automata for Constrained Decoding over Large Finite Sets](https://arxiv.org/abs/2608.12574)**
   - **Authors:** Xingzi Xu, Karim Bouyarmane | **Venue:** 2026 | `arXiv:2608.12574` (2026-08-12, `cs.AI`)
   - **Takeaway:** We introduce the trie automaton, a specialized mechanism that exploits finite-set structure (shared prefixes, bounded depth, known cardinality) via Aho-Corasick multi-pattern matching to precompute per-node token masks.

114. **[Learning Context-Free Grammars for Grammar-Constrained Decoding via Declarative Agentic Programming with Guarantees](https://arxiv.org/abs/2608.05493)**
   - **Authors:** Kevin Cheang, Geoff Hulette, Rahul Kumar et al. (8 authors) | **Venue:** 2026 | `arXiv:2608.05493` (2026-08-06, `cs.PL`)
   - **Takeaway:** Introduces Autogrammar, an LTL-constrained declarative agent that automatically learns high-precision CFGs for low-resource enterprise DSLs from execution traces to power grammar-constrained decoding.

115. **[Efficient Grammar-Constrained Decoding via Parser Stack Classification](https://arxiv.org/abs/2608.03065)**
   - **Authors:** Yongmin Li, Yihong Dong, Jia Li, Ge Li | **Venue:** ISSTA 2026, 2026 | `arXiv:2608.03065` (2026-08-04, `cs.SE`)
   - **Takeaway:** To address this issue, we propose PSC, a novel grammar-constrained decoding method.

116. **[Decode-Time Grammars: Constrained LLM Generation over a Refinement Order of Grammar Fragments](https://arxiv.org/abs/2607.18357)**
   - **Authors:** Shuoming Zhang, Ruiyuan Xu, Haofeng Li et al. (10 authors) | **Venue:** 2026 | `arXiv:2607.18357` (2026-07-20, `cs.PL`)
   - **Takeaway:** Dynamically instantiates environment-indexed grammar fragments as declarations appear, proving No-Ghost soundness to eliminate hallucinated symbols in low-resource DSLs.

117. **[The Alignment Problem in Constrained Code Generation](https://arxiv.org/abs/2606.21619)**
   - **Authors:** Matteo Biagiola, Jahrim Gabriele Cesario, Luca Di Grazia et al. (5 authors) | **Venue:** 2026 | `arXiv:2606.21619` (2026-06-19, `cs.SE`)
   - **Takeaway:** Demonstrates empirically across seven LLMs that incomplete syntax/type constrainers push models into low-probability regions and can slash functional correctness by up to 97% versus unconstrained decoding.

118. **[Accelerating Constrained Decoding with Token Space Compression](https://arxiv.org/abs/2605.29986)**
   - **Authors:** Michael Sullivan, Alexander Koller | **Venue:** EMNLP 2026, 2026 | `arXiv:2605.29986` (2026-05-28, `cs.AI`)
   - **Takeaway:** In this paper, we introduce CFGzip, an offline technique for compressing the token search space, which massively reduces CFG engine overhead.

119. **[Projectional Decoding: Towards Semantic-Aware LLM Generation](https://arxiv.org/abs/2605.30054)**
   - **Authors:** Boqi Chen, José Antonio Hernández López, Aren A. Babikian | **Venue:** FSE 2026, 2026 | `arXiv:2605.30054` (2026-05-28, `cs.SE`)
   - **Takeaway:** Adapts projectional editing to LLM decoding by maintaining a live partial semantic graph alongside text for incremental semantic validation and early pruning.

120. **[Attention Meets Reachability: Structural Equivalence and Efficiency in Grammar-Constrained LLM Decoding](https://arxiv.org/abs/2603.05540)**
   - **Authors:** Faruk Alpay, Bilge Senturk | **Venue:** 2026 | `arXiv:2603.05540` (2026-03-04, `cs.CL`)
   - **Takeaway:** We study grammar-constrained decoding (GCD) as a coupling between an autoregressive next-token distribution and a reachability oracle over a pushdown system compiled from a context-free grammar (CFG).

121. **[Lookahead-then-Verify: Reliable Constrained Decoding for Diffusion LLMs under Context-Free Grammars](https://arxiv.org/abs/2602.00612)**
   - **Authors:** Yitong Zhang, Yongmin Li, Yuetong Liu et al. (7 authors) | **Venue:** 2026 | `arXiv:2602.00612` (2026-01-31, `cs.CL`)
   - **Takeaway:** To address these challenges, we present LAVE, a constrained decoding approach specifically designed for dLLMs.

122. **[XGrammar-2: Dynamic and Efficient Structured Generation Engine for Agentic LLMs](https://arxiv.org/abs/2601.04426)**
   - **Authors:** Linzhang Li, Yixin Dong, Guanjie Wang et al. (6 authors) | **Venue:** ACM CAIS 2026, 2026 | `arXiv:2601.04426` (2026-01-07, `cs.AI`)
   - **Takeaway:** We present XGrammar-2, a structured generation engine for dynamic agentic workloads. Our design is based on two key ideas: first-class support for tag-triggered structure switching, and fine-grained reuse across requests with different output structures.

123. **[AdapTrack: Constrained Decoding without Distorting LLM's Output Intent](https://arxiv.org/abs/2510.17376)**
   - **Authors:** Yongmin Li, Jia Li, Ge Li, Zhi Jin | **Venue:** ICSE 2026, 2025 | `arXiv:2510.17376` (2025-10-20, `cs.SE`)
   - **Takeaway:** In response to this challenge, we propose AdapTrack. By incorporating backtracking into the generation process, AdapTrack avoids distorting the output intent of the model, thereby producing results that are not only constraint-compliant but also more semantically aligned with model's...

124. **[TypePilot: Leveraging the Scala Type System for Secure LLM-generated Code](https://arxiv.org/abs/2510.11151)**
   - **Authors:** Alexander Sternfeld, Andrei Kucharavy, Ljiljana Dolamic | **Venue:** 2025 | `arXiv:2510.11151` (2025-10-13, `cs.CL`)
   - **Takeaway:** Presents TypePilot, an agentic pipeline pairing Scala's static type system with Stainless formal verification to systematically prevent input-validation and injection bugs in LLM-generated code.

125. **[Learning to Guarantee Type Correctness in Code Generation through Type-Guided Program Synthesis](https://arxiv.org/abs/2510.10216)**
   - **Authors:** Zhechong Huang, Zhao Zhang, Ruyi Ji et al. (9 authors) | **Venue:** 2025 | `arXiv:2510.10216` (2025-10-11, `cs.PL`)
   - **Takeaway:** Introduces TyFlow, representing code as type-derivation-isomorphic synthesis decision sequences so language models internalize type reasoning rather than relying solely on external rejection masking.

126. **[Correctness-Guaranteed Code Generation via Constrained Decoding](https://arxiv.org/abs/2508.15866)**
   - **Authors:** Lingxiao Li, Salar Rahili, Yiwei Zhao | **Venue:** COLM 2025, 2025 | `arXiv:2508.15866` (2025-08-20, `cs.PL`)
   - **Takeaway:** Introduces a dynamic Tree of Parsers (ToP) context-sensitive constrained decoder enforcing scoping, typing, and runtime API invariants for one-shot correct code generation in strongly typed sLua.

127. **[Constrained Decoding of Diffusion LLMs with Context-Free Grammars](https://arxiv.org/abs/2508.10111)**
   - **Authors:** Niels Mündler, Jasper Dekoninck, Martin Vechev | **Venue:** 2025 | `arXiv:2508.10111` (2025-08-13, `cs.LG`)
   - **Takeaway:** Large language models (LLMs) have shown promising performance across diverse domains. Many practical applications of LLMs, such as code completion and structured data extraction, require adherence to syntactic constraints specified by a formal language.

128. **[Earley-Driven Dynamic Pruning for Efficient Structured Decoding](https://arxiv.org/abs/2506.01151)**
   - **Authors:** Xintong Sun, Chi Wei, Minghao Tian, Shiwen Ni | **Venue:** ICML 2025, 2025 | `arXiv:2506.01151` (2025-06-01, `cs.LG`)
   - **Takeaway:** To address this challenge, we propose $ZapFormat$, a novel $dynamic pruning$ strategy based on the Earley algorithm that identifies and eliminates invalid or redundant Earley states in real-time, significantly reducing memory occupation of the Earley algorithm's states.

129. **[Syntactic and Semantic Control of Large Language Models via Sequential Monte Carlo](https://arxiv.org/abs/2504.13139)**
   - **Authors:** João Loula, Benjamin LeBrun, Li Du et al. (15 authors) | **Venue:** 2025 | `arXiv:2504.13139` (2025-04-17, `cs.CL`)
   - **Takeaway:** In this work, we develop an architecture for controlled LM generation based on sequential Monte Carlo (SMC).

130. **[Type-Constrained Code Generation with Language Models](https://arxiv.org/abs/2504.09246)**
   - **Authors:** Niels Mündler, Jingxuan He, Hao Wang et al. (6 authors) | **Venue:** PLDI 2025, 2025 | `arXiv:2504.09246` (2025-04-12, `cs.LG`)
   - **Takeaway:** Enforces static TypeScript type soundness during decoding via prefix automata and type-inhabitation search, cutting compilation errors by over half.

131. **[CRANE: Reasoning with constrained LLM generation](https://arxiv.org/abs/2502.09061)**
   - **Authors:** Debangshu Banerjee, Tarun Suresh, Shubham Ugare et al. (5 authors) | **Venue:** ICML 2025, 2025 | `arXiv:2502.09061` (2025-02-13, `cs.PL`)
   - **Takeaway:** Explains theoretically why overly restrictive grammars degrade LLM reasoning and introduces CRANE to augment grammars with reasoning windows, improving constrained accuracy by up to 10pp.

132. **[Flexible and Efficient Grammar-Constrained Decoding](https://arxiv.org/abs/2502.05111)**
   - **Authors:** Kanghee Park, Timothy Zhou, Loris D'Antoni | **Venue:** 2025 | `arXiv:2502.05111` (2025-02-07, `cs.CL`)
   - **Takeaway:** Introduces a flexible CFG constrained-decoding algorithm cutting offline grammar-tokenizer preprocessing time by 17.7x while preserving state-of-the-art online token masking speed.

133. **[JSONSchemaBench: A Rigorous Benchmark of Structured Outputs for Language Models](https://arxiv.org/abs/2501.10868)**
   - **Authors:** Saibo Geng, Hudson Cooper, Michał Moskal et al. (9 authors) | **Venue:** 2025 | `arXiv:2501.10868` (2025-01-18, `cs.CL`)
   - **Takeaway:** We present an evaluation framework to assess constrained decoding approaches across three critical dimensions: efficiency in generating constraint-compliant outputs, coverage of diverse constraint types, and quality of the generated outputs.

134. **[XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models](https://arxiv.org/abs/2411.15100)**
   - **Authors:** Yixin Dong, Charlie F. Ruan, Yaxing Cai et al. (7 authors) | **Venue:** MLSys 2025, 2025 | `arXiv:2411.15100` (2024-11-22, `cs.CL`)
   - **Takeaway:** Splits vocabulary into precheckable context-independent tokens and persistent-stack context-dependent tokens overlapped with GPU execution for up to 100x speedup.

135. **[IterGen: Iterative Semantic-aware Structured LLM Generation with Backtracking](https://arxiv.org/abs/2410.07295)**
   - **Authors:** Shubham Ugare, Rohan Gumaste, Tarun Suresh et al. (5 authors) | **Venue:** ICLR 2025, 2025 | `arXiv:2410.07295` (2024-10-09, `cs.SE`)
   - **Takeaway:** Maps grammar symbols directly to the KV cache so programs step forward and backward across AST non-terminals mid-generation when semantic checks fail.

136. **[Grammar-Aligned Decoding](https://arxiv.org/abs/2405.21047)**
   - **Authors:** Kanghee Park, Jiayu Wang, Taylor Berg-Kirkpatrick et al. (5 authors) | **Venue:** NeurIPS 2024, 2024 | `arXiv:2405.21047` (2024-05-31, `cs.AI`)
   - **Takeaway:** Proves greedy per-token grammar masking distorts conditional LLM probabilities and introduces ASAp to converge to the true grammar-conditioned distribution.

137. **[SynCode: LLM Generation with Grammar Augmentation](https://arxiv.org/abs/2403.01632)**
   - **Authors:** Shubham Ugare, Tarun Suresh, Hangoo Kang et al. (5 authors) | **Venue:** TMLR 2025, 2025 | `arXiv:2403.01632` (2024-03-03, `cs.LG`)
   - **Takeaway:** Presents a sound and complete CFG-constrained decoding framework with an offline DFA mask store removing 100% of JSON and 96.07% of Python/Go syntax errors.

138. **[Constrained Decoding for Fill-in-the-Middle Code Language Models via Efficient Left and Right Quotienting of Context-Sensitive Grammars](https://arxiv.org/abs/2402.17988)**
   - **Authors:** Daniel Melcer, Nathan Fulton, Sanjay Krishna Gouda, Haifeng Qian | **Venue:** 2024 | `arXiv:2402.17988` (2024-02-28, `cs.PL`)
   - **Takeaway:** To validate our theoretical contributions -- and the effectiveness of certain design decisions -- we evaluate our method on the particularly difficult case of FIM completion for Python 3, with syntax-correctness constraints.

139. **[Guiding LLMs The Right Way: Fast, Non-Invasive Constrained Generation](https://arxiv.org/abs/2403.06988)**
   - **Authors:** Luca Beurer-Kellner, Marc Fischer, Martin Vechev | **Venue:** ICML 2024, 2024 | `arXiv:2403.06988` (2024-02-07, `cs.LG`)
   - **Takeaway:** Introduces DOMINO, combining subword-aligned prefix trees with speculative decoding to eliminate tokenization distortion at up to ~2x speedup.

140. **[Efficient Guided Generation for Large Language Models](https://arxiv.org/abs/2307.09702)**
   - **Authors:** Brandon T. Willard, Rémi Louf | **Venue:** 2023 | `arXiv:2307.09702` (2023-07-19, `cs.CL`)
   - **Takeaway:** Formulates constrained decoding as O(1) vocabulary-indexed finite-state machine transitions (Outlines), establishing the foundation for low-latency structured generation.

141. **[Grammar Prompting for Domain-Specific Language Generation with Large Language Models](https://arxiv.org/abs/2305.19234)**
   - **Authors:** Bailin Wang, Zi Wang, Xuezhi Wang et al. (6 authors) | **Venue:** 2023 | `arXiv:2305.19234` (2023-05-30, `cs.CL`)
   - **Takeaway:** Introduces grammar prompting, having LLMs predict minimal task-specific BNF grammar subsets before generating constrained DSL programs for semantic parsing and PDDL planning.

#### 3B. Formal Verification, Vericoding & Proof-Carrying Agent Coding (52 papers)

142. **[CompCert4Lean: Porting a Verified C Compiler to Lean in Six Weeks with Parallel Coding Agents](https://arxiv.org/abs/2611.21084)**
   - **Authors:** Cong Wang, Zhiyang Chen, Fan Long, Martin Rinard | **Venue:** 2026 | `arXiv:2611.21084` (2026-11-16, `cs.PL`)
   - **Takeaway:** Ports CompCert 3.17's verified C-to-x86-64 compiler core from Rocq to Lean in six weeks using parallel coding agents, discharging all 4,908 proof obligations without project-specific axioms.

143. **[LLM-Assisted Verification in Dafny](https://arxiv.org/abs/2611.16886)**
   - **Authors:** Wieger Wesselink, Kees Huizing, Huub van de Wetering | **Venue:** 2026 | `arXiv:2611.16886` (2026-11-12, `cs.LO`)
   - **Takeaway:** This paper presents a systematic ten-step workflow for LLM-assisted verification of scientific algorithms using the Dafny verification system.

144. **[Verified but Vacuous: Three Failure Surfaces of LLM-Driven Verified Code Generation](https://arxiv.org/abs/2611.05590)**
   - **Authors:** Aditya Vempaty, Himaneesh Sompalle, Manan Tayal et al. (7 authors) | **Venue:** 2026 | `arXiv:2611.05590` (2026-11-03, `cs.AI`)
   - **Takeaway:** Separates verified code generation into verifier acceptance, syntactic spec binding, and semantic fidelity, showing a 99.1%-verified Dafny pipeline had only 1.9% non-vacuous spec-bound proofs.

145. **[VerusWeave: A Benchmark for Proof Repair in Concurrent Verus Programs](https://arxiv.org/abs/2611.00287)**
   - **Authors:** Pedro Ribeiro, Martim Afonso, André Vasconcelos, João F. Ferreira | **Venue:** 2026 | `arXiv:2611.00287` (2026-10-30, `cs.SE`)
   - **Takeaway:** To address this gap, we introduce VerusWeave, the first benchmark dedicated to concurrent proof repair, derived from four open-source projects.

146. **[How Stable Are LLM-Generated Proofs Under Program Refactoring? A Stress Test for Verifiable Code Generation](https://arxiv.org/abs/2610.36328)**
   - **Authors:** Aravind Mandiga, Guoming Li | **Venue:** NeurIPS 2026 Workshop on AI for Verifiable Coding, 2026 | `arXiv:2610.36328` (2026-10-26, `cs.AI`)
   - **Takeaway:** We introduce RefactorProof, which derives 458 Lean-certified variants from the 185 VERINA tasks that compile in our pinned environment while holding the specification and evaluated proof fixed byte-for-byte.

147. **[Metamodel-Guided LLM Decoding for Consistent DSL Generation](https://arxiv.org/abs/2610.29749)**
   - **Authors:** Boqi Chen, Aren A. Babikian, José Antonio Hernández López | **Venue:** 2026 | `arXiv:2610.29749` (2026-10-21, `cs.SE`)
   - **Takeaway:** We present MeMoDecode: a decoding framework that enforces a DSL's concrete syntax, abstract syntax, and well-formedness constraints jointly.

148. **[VeruSteer: Learning What to Repair Next in Verus](https://arxiv.org/abs/2610.29755)**
   - **Authors:** Chao Jiang, Ding Wang, Chaohua Yang et al. (10 authors) | **Venue:** 2026 | `arXiv:2610.29755` (2026-10-21, `cs.SE`)
   - **Takeaway:** We present VeruSteer, which learns to select error types from the outcomes of alternative repair trajectories.

149. **[VerusEval: Evaluating LLM-Generated Verus Specifications Beyond Verifier Acceptance](https://arxiv.org/abs/2610.26464)**
   - **Authors:** Ding Wang, Chao Jiang, Dugang Liu et al. (9 authors) | **Venue:** 2026 | `arXiv:2610.26464` (2026-10-19, `cs.SE`)
   - **Takeaway:** We present VerusEval, a framework that evaluates generated contracts along six dimensions, including Verus-native checks for semantic triviality, validated input-output (I/O) suites, and contract equivalence, and that relates them so that the strength and blind spots of each become...

150. **[Fix, Not Just Resample: Bounded Compiler-Guided Repair in Lean 4](https://arxiv.org/abs/2610.26942)**
   - **Authors:** Haotian Deng, Chris Farber, Sonal Narasimha et al. (5 authors) | **Venue:** 2026 | `arXiv:2610.26942` (2026-10-18, `cs.AI`)
   - **Takeaway:** To overcome this, we introduce a bounded, online step-level repair module. Our search samples $K$ candidate tactics at each step and repairs a failed tactic at most $R$ times.

151. **[When Correctness Feedback Erases Evidence: Phase-Separated Completeness Auditing in Verus](https://arxiv.org/abs/2610.20676)**
   - **Authors:** Adarsh Agrawal | **Venue:** NeurIPS 2026 Workshop on AI for Verifiable Coding, 2026 | `arXiv:2610.20676` (2026-10-14, `cs.AI`)
   - **Takeaway:** We demonstrate this objective reversal on 12 Verus/Rust tasks across four model families under matched call budgets.

152. **[TLA-Verus: Generating and Solving Temporal Proof Obligations with LLM Agents](https://arxiv.org/abs/2610.14923)**
   - **Authors:** Kseniia Strelbytska, Balázs Szilágyi, Anna Mészáros, Ferenc Huszár | **Venue:** 2026 | `arXiv:2610.14923` (2026-10-10, `cs.LG`)
   - **Takeaway:** We demonstrate that our LLM-based pipeline is able to generate proof obligations from TLA+ specifications at scale, and to produce fully machine checkable proofs of both safety and liveness properties.

153. **[Schwarz: Solver-Aware Agentic Program Verification](https://arxiv.org/abs/2608.30803)**
   - **Authors:** Jingyu Ke, Ling-I Wu, Guoqiang Li | **Venue:** 2026 | `arXiv:2608.30803` (2026-08-31, `cs.LO`)
   - **Takeaway:** Introduces Schwarz, exposing obligation-local SMT snapshots, helper-lemma hooks, and theory-aware solver policies to coding agents - solving 95.2% of verification benchmarks and 91.5% of SV-COMP tasks.

154. **[Stay Within Your Bounds: Distance-Guided Decoding for Guaranteed Context-Free Grammar Compliance](https://arxiv.org/abs/2608.28229)**
   - **Authors:** Vincenzo Collura, Karim Tit, Eleonora Giunchiglia et al. (5 authors) | **Venue:** EMNLP 2026 Findings, 2026 | `arXiv:2608.28229` (2026-08-28, `cs.AI`)
   - **Takeaway:** We propose a lookahead-guided decoding framework for context-free grammars based on pushdown automata.

155. **[Neuro-Formal Verification: Agentic Language-Agnostic Formal Program Reasoning](https://arxiv.org/abs/2608.21516)**
   - **Authors:** Shuvendu K. Lahiri | **Venue:** 2026 | `arXiv:2608.21516` (2026-08-21, `cs.SE`)
   - **Takeaway:** We introduce neuro-formal verification (NFV), which brings this automation to mainstream languages.

156. **[Vero: Can AI Agents Build Formally Verified Software Repositories?](https://arxiv.org/abs/2608.13522)**
   - **Authors:** Zhe Ye, Hantao Lou, Yuechun Sun et al. (11 authors) | **Venue:** 2026 | `arXiv:2608.13522` (2026-08-13, `cs.LG`)
   - **Takeaway:** Introduces Vero, the first multi-module repository-scale verified code generation benchmark (43 Lean 4 repositories with spec-audit mechanisms), where the strongest frontier agent solves 27/43.

157. **[$P^3$: Joint Program-and-Proof Planning for Verified Code Generation](https://arxiv.org/abs/2608.09277)**
   - **Authors:** Zenan Li, Ziran Yang, Peiyang Song et al. (5 authors) | **Venue:** 2026 | `arXiv:2608.09277` (2026-08-10, `cs.AI`)
   - **Takeaway:** Proposes P^3, jointly planning program structure and proof scaffolds before synthesis, lifting solve rates by 4.6-11.2pp and cutting API costs ~40% across Verina, AlgoVeri, and Lean4Commit0.

158. **[Foundational Refinement Proofs for EVM Bytecode, at the Price of Tokens](https://arxiv.org/abs/2607.26306)**
   - **Authors:** Lefteris Lazaropoulos, Zoe Paraskevopoulou | **Venue:** 2026 | `arXiv:2607.26306` (2026-07-28, `cs.PL`)
   - **Takeaway:** Builds EquiVM and the Stele spec language in Lean so LLM agents prove 35 production DeFi smart contracts (Safe, Uniswap, Compound, Morpho) directly at the compiled EVM bytecode level.

159. **[Generative Compilation: On-the-Fly Compiler Feedback as AI Generates Code](https://arxiv.org/abs/2607.13921)**
   - **Authors:** Niels Mündler-Sasahara, Hristo Venev, Dawn Song et al. (5 authors) | **Venue:** 2026 | `arXiv:2607.13921` (2026-07-15, `cs.PL`)
   - **Takeaway:** We introduce generative compilation, the first approach to obtaining compiler feedback on partial programs during generation.

160. **[Untrusted Authors, Trusted Answers: A Calculus of Fidelity-Graded Translations](https://arxiv.org/abs/2607.14137)**
   - **Authors:** Christoph Kirsch | **Venue:** 2026 | `arXiv:2607.14137` (2026-07-10, `cs.PL`)
   - **Takeaway:** Formalizes a Lean-4-mechanized calculus of fidelity-graded program translations (`hurdy-gurdy`) allowing untrusted LLM translators to produce self-certifying answers via witness replay and verified checkers.

161. **[AxDafny: Agentic Verified Code Generation in Dafny](https://arxiv.org/abs/2606.32007)**
   - **Authors:** Benjamin Breen, Austin Letson, Borja Requena Pozo, Leopoldo Sarra | **Venue:** 2026 | `arXiv:2606.32007` (2026-06-30, `cs.AI`)
   - **Takeaway:** We study agentic code generation in Dafny, where a model must generate both executable code and the proof artifacts for verification.

162. **[Automating Formal Verification with Reinforcement Learning and Recursive Inference](https://arxiv.org/abs/2605.30914)**
   - **Authors:** Max Tan | **Venue:** 2026 | `arXiv:2605.30914` (2026-05-29, `cs.LG`)
   - **Takeaway:** Studies RL from verifiable rewards (GRPO) in Dafny and decomposed verifier-guided proof search in Lean, exposing specification hacking under weak specs and lifting verified pass rates once filtered.

163. **[Verus-SpecGym: An Agentic Environment for Evaluating Specification Autoformalization](https://arxiv.org/abs/2605.26457)**
   - **Authors:** Anmol Agarwal, Natalie Neamtu, Pranjal Aggarwal et al. (9 authors) | **Venue:** 2026 | `arXiv:2605.26457` (2026-05-26, `cs.SE`)
   - **Takeaway:** Introduces Verus-SpecGym and 581 Verus spec-writing tasks validated via executable Rust specs against adversarial hacks, finding frontier agents reach 77.8% while LLM judges miss 26% of spec errors.

164. **[Isomorphism Is Not Enough: An Agentic Audit of Verified Code Generation in Lean](https://arxiv.org/abs/2605.23772)**
   - **Authors:** Alessandro Sosso, Akhil Arora, Bas Spitters | **Venue:** 2026 | `arXiv:2605.23772` (2026-05-22, `cs.AI`)
   - **Takeaway:** Agentic systems have recently emerged as state-of-the-art approaches for automated theorem proving in formal mathematics.

165. **[Verifiers in the Loop: Decoding Time Verification for Code Translation](https://arxiv.org/abs/2605.17626)**
   - **Authors:** Tianyang Zhou, Somesh Jha, Mihai Christodorescu et al. (5 authors) | **Venue:** NeurIPS 2026, 2026 | `arXiv:2605.17626` (2026-05-17, `cs.LG`)
   - **Takeaway:** We introduce Decoding Time Verification (DTV), a framework that treats structural boundaries as meta steps for verifier-guided decoding.

166. **[Constrained Code Generation with Diffusion Language Models](https://arxiv.org/abs/2605.16829)**
   - **Authors:** Lize Shao, Michael Cardei, Zichen Xie et al. (5 authors) | **Venue:** 2026 | `arXiv:2605.16829` (2026-05-16, `cs.CL`)
   - **Takeaway:** Diffusion language models (DLMs) are a powerful, emerging paradigm for code generation. They construct programs through iterative refinement of partially corrupted token sequences and enable parallel token refinement.

167. **[Trellis: Bringing Compiler-Guided Repair into Agentic Code Generation](https://arxiv.org/abs/2605.15238)**
   - **Authors:** Alexander Du, Jianjun Ou, Danyang Zhuo, Matthew Lentz | **Venue:** 2026 | `arXiv:2605.15238` (2026-05-14, `cs.SE`)
   - **Takeaway:** We present Trellis, a system that integrates incremental compiler feedback into code generation to improve code correctness while controlling repair costs.

168. **[Proof-Carrying Certificates for LLM Pipelines: A Trust-Boundary Architecture](https://arxiv.org/abs/2605.16407)**
   - **Authors:** George Koomullil | **Venue:** 2026 | `arXiv:2605.16407` (2026-05-13, `cs.LO`)
   - **Takeaway:** We present a framework for verifying the deterministic structured computations surrounding a large language model rather than the model itself, extending a Lean 4 trust-boundary architecture to the generic interfaces of modern LLM pipelines.

169. **[Methods for Formal Verification of Agent Skills: Three Layers Toward a Mechanically Checkable Capability-Containment Proof](https://arxiv.org/abs/2605.23951)**
   - **Authors:** Alfredo Metere | **Venue:** 2026 | `arXiv:2605.23951` (2026-05-09, `cs.AI`)
   - **Takeaway:** Applies proof-carrying code directly to reusable agent skill manifests (SKILL.md), combining abstract interpretation, refinement types, and Z3 into capability-containment proofs.

170. **[KVerus: Scalable and Resilient Formal Verification Proof Generation for Rust Code](https://arxiv.org/abs/2605.03822)**
   - **Authors:** Yuwei Liu, Xinyi Wan, Yanhao Wang et al. (6 authors) | **Venue:** ASE 2026, 2026 | `arXiv:2605.03822` (2026-05-05, `cs.SE`)
   - **Takeaway:** To bridge this gap, we propose a new paradigm of self-adaptive verification and present KVerus, a retrieval-augmented system for Verus-based Rust verification that can adapt to an evolving software environment.

171. **[From Natural Language to Verified Code: Toward AI Assisted Problem-to-Code Generation with Dafny-Based Formal Verification](https://arxiv.org/abs/2604.22601)**
   - **Authors:** Md Erfan, Md Kamal Hossain Chowdhury, Ahmed Ryan, Md Rayhanur Rahman | **Venue:** 2026 | `arXiv:2604.22601` (2026-04-24, `cs.SE`)
   - **Takeaway:** We evaluate 11 randomly selected problem sets across seven open-weight LLMs using a tiered prompting strategy: contextless prompts, signature prompts providing structural anchors, and self-healing prompts utilizing iterative feedback from the Dafny verifier.

172. **[Type-Checked Compliance: Deterministic Guardrails for Agentic Financial Systems Using Lean 4 Theorem Proving](https://arxiv.org/abs/2604.01483)**
   - **Authors:** Devakh Rashie, Veda Rashi | **Venue:** 2026 | `arXiv:2604.01483` (2026-04-01, `cs.LO`)
   - **Takeaway:** This paper presents the Lean-Agent Protocol, a formal-verification-based AI guardrail platform that leverages the Aristotle neural-symbolic model developed by Harmonic AI to auto-formalize institutional policies into Lean 4 code.

173. **[ExVerus: Verus Proof Repair via Counterexample Reasoning](https://arxiv.org/abs/2603.25810)**
   - **Authors:** Jun Yang, Yuechun Sun, Yi Wu et al. (8 authors) | **Venue:** 2026 | `arXiv:2603.25810` (2026-03-26, `cs.PL`)
   - **Takeaway:** We present EXVERUS, a counterexample-guided framework that enables LLMs to reason about proofs using behavioral feedback via counterexamples.

174. **[Intent Formalization: A Grand Challenge for Reliable Coding in the Age of AI Agents](https://arxiv.org/abs/2603.17150)**
   - **Authors:** Shuvendu K. Lahiri | **Venue:** 2026 | `arXiv:2603.17150` (2026-03-17, `cs.SE`)
   - **Takeaway:** Identifies translating informal human intent into validated formal specifications without circularity as the decisive reliability bottleneck once proofs scale.

175. **[ATLAS: Automated Toolkit for Large-Scale Verified Code Synthesis](https://arxiv.org/abs/2512.10173)**
   - **Authors:** Mantas Baksys, Stefan Zetzsche, Olivier Bouissou et al. (6 authors) | **Venue:** 2025 | `arXiv:2512.10173` (2025-12-11, `cs.SE`)
   - **Takeaway:** We present ATLAS, an automated pipeline that synthesizes verified programs to address this data bottleneck.

176. **[Agentic Verification of Software Systems](https://arxiv.org/abs/2511.17330)**
   - **Authors:** Haoxin Tu, Huan Zhao, Yahui Song et al. (6 authors) | **Venue:** FSE 2026, 2026 | `arXiv:2511.17330` (2025-11-21, `cs.SE`)
   - **Takeaway:** Introduces AutoRocq, an autonomous agent interacting iteratively with the Rocq proof assistant to verify SV-COMP benchmarks and Linux kernel modules.

177. **[VeriStruct: AI-assisted Automated Verification of Data-Structure Modules in Verus](https://arxiv.org/abs/2510.25015)**
   - **Authors:** Chuyue Sun, Yican Sun, Daneshvar Amrollahi et al. (8 authors) | **Venue:** 2025 | `arXiv:2510.25015` (2025-10-28, `cs.SE`)
   - **Takeaway:** We introduce VeriStruct, a novel framework that extends AI-assisted automated verification from single functions to more complex data structure modules in Verus.

178. **[A benchmark for vericoding: formally verified program synthesis](https://arxiv.org/abs/2509.22908)**
   - **Authors:** Sergiu Bursuc, Theodore Ehrenborg, Shaowei Lin et al. (13 authors) | **Venue:** 2025 | `arXiv:2509.22908` (2025-09-26, `cs.SE`)
   - **Takeaway:** Coins vericoding across 12,504 specs (Dafny 82%, Verus/Rust 44%, Lean 27%) and tracks DafnyBench jumping from 68% to 96% within one year.

179. **[ChopChop: a Programmable Framework for Semantically Constraining the Output of Language Models](https://arxiv.org/abs/2509.00360)**
   - **Authors:** Shaan Nagy, Timothy Zhou, Nadia Polikarpova, Loris D'Antoni | **Venue:** 2025 | `arXiv:2509.00360` (2025-08-30, `cs.PL`)
   - **Takeaway:** We present ChopChop, the first programmable framework for constraining the output of LMs with respect to semantic properties.

180. **[What's in a Proof? Analyzing Expert Proof-Writing Processes in F* and Verus](https://arxiv.org/abs/2508.02733)**
   - **Authors:** Rijul Jain, Shraddha Barke, Gabriel Ebner et al. (6 authors) | **Venue:** 2025 | `arXiv:2508.02733` (2025-08-01, `cs.SE`)
   - **Takeaway:** In this work, we conduct a user study, involving the collection and analysis of fine-grained source code telemetry from eight experts working with two languages, F* and Verus.

181. **[VERINA: Benchmarking Verifiable Code Generation](https://arxiv.org/abs/2505.23135)**
   - **Authors:** Zhe Ye, Zhengxu Yan, Jingxuan He et al. (6 authors) | **Venue:** 2025 | `arXiv:2505.23135` (2025-05-29, `cs.LG`)
   - **Takeaway:** 189-task Lean benchmark evaluating joint code, spec, and proof generation, exposing the proof-automation cliff in dependent-type systems.

182. **[VerifyThisBench: Generating Code, Specifications, and Proofs All at Once](https://arxiv.org/abs/2505.19271)**
   - **Authors:** Xun Deng, Sicheng Zhong, Barış Bayazıt et al. (6 authors) | **Venue:** 2025 | `arXiv:2505.19271` (2025-05-25, `cs.SE`)
   - **Takeaway:** To improve visibility into model reasoning on formal correctness, we introduce VerifyThisBench, a new benchmark that evaluates end-to-end program verification from natural language descriptions: models must (i) extract formal specifications, (ii) implement in a verification-aware...

183. **[CLEVER: A Curated Benchmark for Formally Verified Code Generation](https://arxiv.org/abs/2505.13938)**
   - **Authors:** Amitayush Thakur, Jasper Lee, George Tsoukalas et al. (9 authors) | **Venue:** 2025 | `arXiv:2505.13938` (2025-05-20, `cs.LG`)
   - **Takeaway:** We introduce ${\rm C{\small LEVER}}$, a high-quality, curated benchmark of 161 problems for end-to-end verified code generation in Lean.

184. **[Dafny as Verification-Aware Intermediate Language for Code Generation](https://arxiv.org/abs/2501.06283)**
   - **Authors:** Yue Chen Li, Stefan Zetzsche, Siva Somayyajula | **Venue:** 2025 | `arXiv:2501.06283` (2025-01-10, `cs.SE`)
   - **Takeaway:** Instead of emitting code in a target language directly, we propose that the user guides the LLM to first generate an opaque intermediate representation, in the verification-aware language Dafny, that can be automatically validated for correctness against agreed on specifications.

185. **[AlphaVerus: Bootstrapping Formally Verified Code Generation through Self-Improving Translation and Treefinement](https://arxiv.org/abs/2412.06176)**
   - **Authors:** Pranjal Aggarwal, Bryan Parno, Sean Welleck | **Venue:** 2024 | `arXiv:2412.06176` (2024-12-09, `cs.LG`)
   - **Takeaway:** Bootstraps Verus/Rust programs via translation, verifier-guided tree search (Treefinement), and misalignment filters that block specification reward hacking.

186. **[dafny-annotator: AI-Assisted Verification of Dafny Programs](https://arxiv.org/abs/2411.15143)**
   - **Authors:** Gabriel Poesia, Chloe Loughridge, Nada Amin | **Venue:** 2024 | `arXiv:2411.15143` (2024-11-05, `cs.SE`)
   - **Takeaway:** Since this data-driven approach is hindered by the lack of large-scale training data, we propose a method for open-ended synthesis of new Dafny programs in a flexible pipeline where LLMs formulate high-level ideas, implement them, and incrementally propose changes to existing...

187. **[AutoVerus: Automated Proof Generation for Rust Code](https://arxiv.org/abs/2409.13082)**
   - **Authors:** Chenyuan Yang, Xuheng Li, Md Rakib Hossain Misu et al. (13 authors) | **Venue:** OOPSLA 2025, 2025 | `arXiv:2409.13082` (2024-09-19, `cs.SE`)
   - **Takeaway:** Orchestrates a multi-agent LLM proof network for Rust/Verus, proving >90% of 150 non-trivial Rust verification tasks automatically.

188. **[Evaluating LLM-driven User-Intent Formalization for Verification-Aware Languages](https://arxiv.org/abs/2406.09757)**
   - **Authors:** Shuvendu K. Lahiri | **Venue:** FM 2024, 2024 | `arXiv:2406.09757` (2024-06-14, `cs.PL`)
   - **Takeaway:** Verification-aware programming languages such as Dafny and F* provide means to formally specify and prove properties of a program.

189. **[DafnyBench: A Benchmark for Formal Software Verification](https://arxiv.org/abs/2406.08467)**
   - **Authors:** Chloe Loughridge, Qinyi Sun, Seth Ahrenbach et al. (10 authors) | **Venue:** 2024 | `arXiv:2406.08467` (2024-06-12, `cs.SE`)
   - **Takeaway:** Benchmarks LLM proof-hint and invariant synthesis across 750+ Dafny programs (~53k LOC), establishing the baseline metric for verifier-guided proof loops.

190. **[Verified Code Transpilation with LLMs](https://arxiv.org/abs/2406.03003)**
   - **Authors:** Sahil Bhatia, Jie Qiu, Niranjan Hasabnis et al. (5 authors) | **Venue:** 2024 | `arXiv:2406.03003` (2024-06-05, `cs.PL`)
   - **Takeaway:** In this paper, leveraging recent advances in LLMs, we propose an LLM-based approach (LLMLift) to building verified lifting tools.

191. **[Towards Neural Synthesis for SMT-Assisted Proof-Oriented Programming](https://arxiv.org/abs/2405.01787)**
   - **Authors:** Saikat Chakraborty, Gabriel Ebner, Siddharth Bhat et al. (7 authors) | **Venue:** ICSE 2025, 2024 | `arXiv:2405.01787` (2024-05-03, `cs.PL`)
   - **Takeaway:** Releases up to 940K LOC (54K definitions) of production F* programs and proofs with a fragment checker, showing type-based retrieval and fine-tuned smaller models rival GPT-4 on SMT-assisted synthesis.

192. **[Clover: Closed-Loop Verifiable Code Generation](https://arxiv.org/abs/2310.17807)**
   - **Authors:** Chuyue Sun, Ying Sheng, Oded Padon, Clark Barrett | **Venue:** 2023 | `arXiv:2310.17807` (2023-10-26, `cs.AI`)
   - **Takeaway:** Checks triangular consistency across Dafny code, formal specs, and docstrings via SMT proofs and reconstruction checks with 0% false positives on adversarial incorrect code.

193. **[Verus: Verifying Rust Programs using Linear Ghost Types (extended version)](https://arxiv.org/abs/2303.05491)**
   - **Authors:** Andrea Lattuada, Travis Hance, Chanhee Cho et al. (9 authors) | **Venue:** 2023 | `arXiv:2303.05491` (2023-03-09, `cs.LO`)
   - **Takeaway:** This paper presents Verus, an SMT-based tool for formally verifying Rust programs. With Verus, programmers express proofs and specifications using the Rust language, allowing proofs to take advantage of Rust's linear types and borrow checking.

### 4. Agent Capability, Effect Management, Information-Flow & Sandboxing (69 papers)

194. **[Airlock: Robust Sandboxing and Governance of Rogue Agents](https://arxiv.org/abs/2611.31010)**
   - **Authors:** Sina Abdollahi, Amir Al Sadi, Marios Kogias et al. (8 authors) | **Venue:** 2026 | `arXiv:2611.31010` (2026-11-23, `cs.CR`)
   - **Takeaway:** Introduces Airlock, pairing each agent VM with an Arm-CCA hardware-isolated Airlock VM that mediates all storage/network I/O without host involvement and produces tamper-proof audit logs.

195. **[TideSand: Performance-Accurate Sandbox Multiplexing for LLM Agents](https://arxiv.org/abs/2611.31118)**
   - **Authors:** Shulu Li, Hanchen Li, Xiaokun Chen et al. (11 authors) | **Venue:** 2026 | `arXiv:2611.31118` (2026-11-23, `cs.OS`)
   - **Takeaway:** We propose TideSand, a sandbox system that intelligently multiplexes resources for performance-sensitive LLM agents, such as auto research agents working on system measurement tasks.

196. **[Relativising Integrity and Robustness: Prompt Injection and Partitioned Enclaves](https://arxiv.org/abs/2611.29802)**
   - **Authors:** Brijesh Dongol | **Venue:** 2026 | `arXiv:2611.29802` (2026-11-22, `cs.CR`)
   - **Takeaway:** We introduce relative integrity (RI), which states that every behaviour a system exhibits under an attacker's influence must be one the reference can exhibit for the same trusted inputs.

197. **[Sightline: Calibrated Data-Flow Summaries for LLM-Integrated Applications](https://arxiv.org/abs/2611.26221)**
   - **Authors:** Zihao Xu, Yuekang Li, Ruitao Feng, Haifeng Shen | **Venue:** 2026 | `arXiv:2611.26221` (2026-11-19, `cs.PL`)
   - **Takeaway:** Proves in Lean 4 that prompt placeholders flow to transformer outputs only via attention reads and builds Sightline to prune 44-66% of spurious IFC taint labels across NL/PL boundaries in one forward pass.

198. **[Tether: Verified Stateful Policy Engine for System-Level Monitoring of Agents](https://arxiv.org/abs/2611.25599)**
   - **Authors:** Meghana Aparna Sistla, Alaia Solko-Breslin, Somesh Jha et al. (5 authors) | **Venue:** 2026 | `arXiv:2611.25599` (2026-11-19, `cs.CR`)
   - **Takeaway:** Presents Tether, executing agent shell actions in ephemeral sandboxes to infer syscall semantics and enforce Lean-4-verified stateful IFC and access policies with 100% attack blocking and <5% false positives.

199. **[Guarding the Kingdom of Skill-Based Agents in the AI Dynasty of Computation: Control-Flow Integrity for Agent Skills](https://arxiv.org/abs/2611.24185)**
   - **Authors:** Bonan Ruan, Yuhao Sun, Jiahao Liu et al. (6 authors) | **Venue:** 2026 | `arXiv:2611.24185` (2026-11-18, `cs.CR`)
   - **Takeaway:** Introduces SkillCFI, compiling procedural agent skills into deterministic runtime CFI contracts that block all 240 tested order/validation violations and reject unenforceable public skills with diagnostic guidance.

200. **[On the Relative Security of Prompt Injection: Mechanised Definitions, Defences and Verdicts for LLM Agents](https://arxiv.org/abs/2611.11506)**
   - **Authors:** Brijesh Dongol | **Venue:** 2026 | `arXiv:2611.11506` (2026-11-08, `cs.CR`)
   - **Takeaway:** Adapts relative security from speculative execution into PlanTERS (mechanized in Isabelle/HOL), proving a fence theorem and analyzing budgets, approvals, loops, and dual-LLM defenses against prompt injection.

201. **[Treating the Model as an Untrusted Component: Deterministic Policy Enforcement, Human Approval and Taint Tracking Against Prompt Injection in Tool-Using Agents, with Validation on Open-Weights Models](https://arxiv.org/abs/2611.11571)**
   - **Authors:** Mustafa S. Aljumaily, Nawar S. Alseelawi, Raghad Alshabandar | **Venue:** 2026 | `arXiv:2611.11571` (2026-11-08, `cs.CR`)
   - **Takeaway:** We compare in-prompt defences (hardened prompts, spotlighting, LLM detectors) with deterministic enforcement outside the model (four reference monitors of increasing strength), human approval and taint tracking, judged by one effect-based oracle independent of every defence in an...

202. **[The Limits of Information-Flow Control Enforcement for Agentic Systems](https://arxiv.org/abs/2611.10395)**
   - **Authors:** Jonathan Gregory, Kyle Domico, Kunyang Li et al. (5 authors) | **Venue:** 2026 | `arXiv:2611.10395` (2026-11-07, `cs.CR`)
   - **Takeaway:** Quantifies how agent graph topology, scale, and tool allocation drive monotonic label creep (|rho| up to 0.96), proving system design alone cannot eliminate IFC utility loss without principled declassification.

203. **[SPILLWAY: Separating Target Admission from Sanitization to Defend Tool-Using Agents against Prompt Injection](https://arxiv.org/abs/2611.07222)**
   - **Authors:** Woosang Lim, Yeseul Chang, Jaewoo Lee | **Venue:** NeurIPS 2026, 2026 | `arXiv:2611.07222` (2026-11-04, `cs.CR`)
   - **Takeaway:** Tool-using agents act on email, files, and payments, so an instruction hidden in a web page or a shared document can make an agent send data or money to an attacker.

204. **[AgentCap: Capability-Based Runtime Authorization for Secure LLM Agent Execution](https://arxiv.org/abs/2611.00729)**
   - **Authors:** Aravinda Kashyap Kabbinamakki Suresh, Peng Gao | **Venue:** NeurIPS 2026 Workshop (Agents in the Wild), 2026 | `arXiv:2611.00729` (2026-10-31, `cs.CR`)
   - **Takeaway:** Presents AgentCap, externalizing tool authorization into an MCP policy wrapper that issues short-lived, budget-bounded, strictly attenuable capability tokens achieving 0% ASR across AgentDojo and InjecAgent.

205. **[PCM: A Proof-Carrying Message Protocol for Verifiable Multi-Agent Communication](https://arxiv.org/abs/2610.39109)**
   - **Authors:** Bravish Ghosh | **Venue:** 2026 | `arXiv:2610.39109` (2026-10-29, `cs.CE`)
   - **Takeaway:** We present Proof-Carrying Messages (PCM), a protocol in which each claim carries evidence: records from an append-only Merkle log that the agent cannot write, with inclusion proofs, signed by an attesting signer the agent cannot control.

206. **[PrivacyFlow: Privacy in AI Agents through Information Flow Analysis and Consequence-Aware Risk Management](https://arxiv.org/abs/2610.40714)**
   - **Authors:** Robin Staab, Tom Wollschläger, Vahab Mirrokni, Reza Shokri | **Venue:** 2026 | `arXiv:2610.40714` (2026-10-29, `cs.CR`)
   - **Takeaway:** Autonomous LLM agents executing multi-step workflows over personal data often misalign with user privacy expectations and leak sensitive, out-of-context information.

207. **[TrustJev: Separating Policy Authority from Untrusted Evidence in LLM-Based Decisions](https://arxiv.org/abs/2610.34826)**
   - **Authors:** Zhiwei Xu, Xuyang Liu, Xiaolin Peng et al. (11 authors) | **Venue:** 2026 | `arXiv:2610.34826` (2026-10-26, `cs.AI`)
   - **Takeaway:** We propose TrustJev, a framework combining protected policy scoring with bounded evidence corrections.

208. **[Detecting Insecure Compositions of Clean Agent Skills via Capability-Flow Graph Analysis](https://arxiv.org/abs/2610.32155)**
   - **Authors:** Yihao Li, Chuanpu Fu, Yizhou Zhao et al. (6 authors) | **Venue:** 2026 | `arXiv:2610.32155` (2026-10-23, `cs.CR`)
   - **Takeaway:** To this end, we develop KnotScryer to detect insecure skill compositions by treating skills as typed capability flows.

209. **[Agentic AI Defense: Decode-Time Provenance Binding for MCP](https://arxiv.org/abs/2610.31974)**
   - **Authors:** Eric Yocam, Varghese Vaidyan, Paris Kalathas et al. (6 authors) | **Venue:** 2026 | `arXiv:2610.31974` (2026-10-22, `cs.CR`)
   - **Takeaway:** We demonstrate cross-modal trust laundering, in which instructions concealed in an email-signature image using least-significant-bit (LSB), discrete cosine transform (DCT), or metadata steganography bypass text scanners and enter a multi-agent workflow when decoded by a tool.

210. **[Certified Execution Harness for Agentic AI: Safe and Least-Intrusive Petri-Net Supervisory Control Between Reasoning and Action](https://arxiv.org/abs/2610.31376)**
   - **Authors:** Chao Gu, Quanyan Zhu | **Venue:** 2026 | `arXiv:2610.31376` (2026-10-22, `cs.AI`)
   - **Takeaway:** This paper studies the problem of safe tool execution for large language model (LLM) agents under prompt injection.

211. **[SPIDES: Information-Flow Control for Browser Agents](https://arxiv.org/abs/2610.24277)**
   - **Authors:** Egor Zverev, Juhee Kim, Leon Trampert et al. (7 authors) | **Venue:** 2026 | `arXiv:2610.24277` (2026-10-16, `cs.CR`)
   - **Takeaway:** Introduces Microsoft's SPIDES, gating browser-agent actions via element-level HTML confidentiality and integrity labels propagated across origins to achieve 0% attack success rate by design.

212. **[My Credentials, Please: Detecting Filesystem Capability Laundering in MCP Servers at Scale](https://arxiv.org/abs/2610.22301)**
   - **Authors:** Zeqian Huang, Mingyue Tang, Aonan Guan et al. (5 authors) | **Venue:** 2026 | `arXiv:2610.22301` (2026-10-15, `cs.CR`)
   - **Takeaway:** We study the resulting vulnerability class, filesystem capability laundering, where attacker-steered arguments cause a tool to access sensitive host files outside its declared contract and deployment scope.

213. **[L3M: A Verifiable Harness and Runtime for Self-Extending and Self-Improving Agents](https://arxiv.org/abs/2610.19591)**
   - **Authors:** Carson Eisenach, Robert Joseph George, Vincent Quenneville-Belair et al. (5 authors) | **Venue:** 2026 | `arXiv:2610.19591` (2026-10-14, `cs.AI`)
   - **Takeaway:** The lasting gains in AI have come from methods that absorb more computation, and language models already scale computation within a call.

214. **[DelegateGuard: Purpose-Bound Capabilities for Delegated LLM Agent Workflows](https://arxiv.org/abs/2610.16005)**
   - **Authors:** Phat T. Tran-Truong, Ha Vo, Nhut Tran et al. (5 authors) | **Venue:** SecAssure@ESORICS 2026, 2026 | `arXiv:2610.16005` (2026-10-12, `cs.CR`)
   - **Takeaway:** Presents DelegateGuard, a reference monitor converting user authorization into attenuable, revocable purpose-bound capabilities across multi-agent delegation graphs with microsecond overhead.

215. **[Can CaMeLs Talk? Securing Multi-Agent Systems Against Indirect Prompt Injection Attacks](https://arxiv.org/abs/2610.05640)**
   - **Authors:** James Peters-Gill, Avi Semler, Henning Bartsch et al. (5 authors) | **Venue:** 2026 | `arXiv:2610.05640` (2026-10-05, `cs.MA`)
   - **Takeaway:** In this work, we investigate whether CaMeL's security guarantees compose in hierarchical multi-agent systems, where agents invoke other agents as tools.

216. **[PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents](https://arxiv.org/abs/2610.01349)**
   - **Authors:** Fengpeng Li, Qizhou Wang, Yuke Hu et al. (8 authors) | **Venue:** 2026 | `arXiv:2610.01349` (2026-10-01, `cs.CR`)
   - **Takeaway:** We present Provenance-Aware Capability Enforcement (PACE), which mediates every tool call immediately before it executes.

217. **[Approval Laundering: Systematizing Approval--Execution Binding Failures in AI Coding-Agent Harnesses](https://arxiv.org/abs/2609.38983)**
   - **Authors:** Yang Wang | **Venue:** 2026 | `arXiv:2609.38983` (2026-09-30, `cs.CR`)
   - **Takeaway:** We show this assumption fails systematically and reproducibly. We introduce Approval Laundering, a taxonomy of six failure modes by which a harness's enforcement mechanism silently substitutes A' for A after approval: Scope, Argument, Temporal, Tool, Delegation, and Semantic laundering.

218. **[ToolFence: Fine-Grained Authorization for Secure Tool-Using LLM Agents](https://arxiv.org/abs/2609.37196)**
   - **Authors:** Yanjie Li, Yiming Cao, Bin Xiao | **Venue:** 2026 | `arXiv:2609.37196` (2026-09-29, `cs.CR`)
   - **Takeaway:** We present ToolFence, a provenance-aware dynamic authorization framework that combines model-based and rule-based judges to improve detection accuracy and efficiency.

219. **[Separation of Duties for Privileged LLM Agents: A Governed Execution Architecture with Measured Security-Utility Trade-offs](https://arxiv.org/abs/2609.38224)**
   - **Authors:** Qishuai Jing | **Venue:** 2026 | `arXiv:2609.38224` (2026-09-28, `cs.CR`)
   - **Takeaway:** We argue that this path must be governed outside the model, and study an architecture interposing four roles (planner, policy gate, executor, auditor) between agent and operating system.

220. **[The Compiler May Read It, the Agent May Not: Keeping Part of a Research Code Away from a Coding Agent](https://arxiv.org/abs/2609.35557)**
   - **Authors:** Shobhan Roy | **Venue:** 2026 | `arXiv:2609.35557` (2026-09-28, `cs.CR`)
   - **Takeaway:** The compiler must read modules a physics-based solver cannot build without; the coding agent must not read that intellectual property.

221. **[API Secrets Should Never Become Tokens in the LLM's Vocabulary: A Threat Analysis of API Credential Handling in LLM Agent Systems and an Empirical Evaluation of a Vault-Mediated Execution Boundary](https://arxiv.org/abs/2609.33371)**
   - **Authors:** Patrick Kenney, Hadi Ahmadi, Denis Lusson et al. (5 authors) | **Venue:** 2026 | `arXiv:2609.33371` (2026-09-27, `cs.CR`)
   - **Takeaway:** Formalizes API-credential leakage through LLM contexts and evaluates a vault-mediated execution boundary where models emit opaque connector IDs while trusted infrastructure injects secrets outside the token stream.

222. **[CaMeLoT: CaMeL orchestrated with Temporal logic for static verification and liveness](https://arxiv.org/abs/2609.18674)**
   - **Authors:** Elia Nikolaou, Magnus Wiik Eckhoff, Robert Flood et al. (6 authors) | **Venue:** CAMLIS 2026, 2026 | `arXiv:2609.18674` (2026-09-16, `cs.CR`)
   - **Takeaway:** We present CaMeLoT, a complement to CaMeL, an existing defence against prompt injection in tool-using LLM agents.

223. **[Authority Is Not a String: A Capability-Scoped Harness for Prompt-Injection-Resistant Coding Agents](https://arxiv.org/abs/2609.08371)**
   - **Authors:** Dimitrios Stamatios Bouras, Yihan Dai, Sergey Mechtaev | **Venue:** 2026 | `arXiv:2609.08371` (2026-09-08, `cs.SE`)
   - **Takeaway:** We propose CapScope, a harness-level authorization mechanism that restricts tool use without requiring the model to identify malicious text.

224. **[Reachability-Based Capability Confinement for LLM Agents under Indirect Prompt Injection](https://arxiv.org/abs/2608.30041)**
   - **Authors:** Wujie Xiong, Rabimba Karanjai, Yang Lu et al. (5 authors) | **Venue:** 2026 | `arXiv:2608.30041` (2026-08-30, `cs.CR`)
   - **Takeaway:** We present SkillGuard, a harness-level enforcement layer that treats this event as contamination and restricts future capabilities to disconnect the resulting state from deployer-defined forbidden states.

225. **[AgentKernel: The Trust-Native Agentic Operating System](https://arxiv.org/abs/2609.29647)**
   - **Authors:** Zhenhua Zou, Sheng Guo, Qiuyang Zhan et al. (6 authors) | **Venue:** 2026 | `arXiv:2609.29647` (2026-08-29, `cs.CR`)
   - **Takeaway:** We argue that agents need an operating-system substrate providing mandatory, non-bypassable services for identity, input mediation, memory governance, and execution control.

226. **[SPA: Securing Persistent LLM Agents Across Queries with Plan-First Information-Flow Control](https://arxiv.org/abs/2608.27234)**
   - **Authors:** Dylan Girrens, Guangjing Wang | **Venue:** 2026 | `arXiv:2608.27234` (2026-08-27, `cs.CR`)
   - **Takeaway:** Introduces SPA, compiling queries into declarative-DSL plans checked under dual-lattice confidentiality/integrity IFC with label-preserving persistent artifacts to block cross-query delayed injections.

227. **[Task-Conditioned Least-Privilege Learning for Executable Terminal and MCP Agents](https://arxiv.org/abs/2608.18351)**
   - **Authors:** Alexander Tu, Michael Tu | **Venue:** 2026 | `arXiv:2608.18351` (2026-08-18, `cs.CR`)
   - **Takeaway:** We study whether post-training can teach a 4B-parameter model to choose task-conditioned authority in executable terminal and Model Context Protocol (MCP) environments to complement those measures.

228. **[SafeFlow: Semantic Information-Flow Control for Blocking Malicious Propagation in Multi-Agent Systems](https://arxiv.org/abs/2607.25255)**
   - **Authors:** Haowen Dai, Zonghao Ying, Wenfeng Li et al. (13 authors) | **Venue:** 2026 | `arXiv:2607.25255` (2026-07-28, `cs.MA`)
   - **Takeaway:** We argue that this failure mode is better understood as a semantic information-flow problem than as a single-turn prompt classification task.

229. **[APPA: Recoverable Information-Flow Control for Real-World LLM Agents](https://arxiv.org/abs/2607.24625)**
   - **Authors:** Arseny Kravchenko, Vadim Liventsev, Innokentii Konstantinov et al. (5 authors) | **Venue:** 2026 | `arXiv:2607.24625` (2026-07-27, `cs.CR`)
   - **Takeaway:** Solves monotone taint poisoning at MCP gateways via gradual security typing and disposable tainted child trajectories exiting strictly through schema-attested channels.

230. **[Capability Gates Are Not Authorization: Confused-Deputy Failures in LLM Agent Frameworks](https://arxiv.org/abs/2606.28679)**
   - **Authors:** David Mellafe Zuvic | **Venue:** 2026 | `arXiv:2606.28679` (2026-06-27, `cs.CR`)
   - **Takeaway:** Audits LangChain, LlamaIndex, and Stripe Agent Toolkit to show capability gating lacks fail-closed argument authorization, introducing ScopeGate's five-stage deterministic tool-call authorization gate.

231. **[GIF: Locally Sound Geometric Information Flow Control for LLMs](https://arxiv.org/abs/2606.23277)**
   - **Authors:** Adam Storek, Nikolaus Holzer, Zhuo Zhang, Suman Jana | **Venue:** 2026 | `arXiv:2606.23277` (2026-06-22, `cs.AI`)
   - **Takeaway:** We present Geometric Information Flow (GIF), a semantic framework for tracking information flow from input tokens to outputs.

232. **[Grammar-Constrained Decoding Can Jailbreak LLMs into Generating Malicious Code](https://arxiv.org/abs/2606.11817)**
   - **Authors:** Yitong Zhang, Shiteng Lu, Jia Li | **Venue:** ICSE 2027, 2026 | `arXiv:2606.11817` (2026-06-10, `cs.CR`)
   - **Takeaway:** To address this vulnerability, we propose CodeShield, a safety alignment approach that robustly preserves safe behavior even under attacker-controlled grammar constraints.

233. **[Selection Integrity for LLM Graph Memory: An Accumulability Criterion for Information-Flow-Blind Retrieval](https://arxiv.org/abs/2606.12290)**
   - **Authors:** Zeming Fei, Hongming Fei, Xiaoyang Wang et al. (7 authors) | **Venue:** 2026 | `arXiv:2606.12290` (2026-06-10, `cs.CR`)
   - **Takeaway:** We show that this entire class of defense is blind by construction.

234. **[Agent libOS: A Runtime Substrate for Capability-Controlled Self-Evolving LLM Agents](https://arxiv.org/abs/2606.03895)**
   - **Authors:** Yingqi Zhang | **Venue:** 2026 | `arXiv:2606.03895` (2026-06-02, `cs.OS`)
   - **Takeaway:** We present Agent libOS, an agent-native library OS substrate that separates three planes. Operation admission combines process identity, Task Authority ceilings, typed Capabilities, policy or Human approval, budgets, and concrete primitives.

235. **[Token Budgets: An Empirical Catalog of 63 LLM-Agent Budget-Overrun Incidents, with an Affine-Typed Rust Mitigation as a Case Study](https://arxiv.org/abs/2606.04056)**
   - **Authors:** Sajjad Khan | **Venue:** 2026 | `arXiv:2606.04056` (2026-06-02, `cs.SE`)
   - **Takeaway:** Catalogs 63 production LLM-agent budget-overrun incidents across 21 frameworks and demonstrates an affine-typed Rust budget library rejecting double-spend and delegation-fanout races at compile time.

236. **[AgentGuard: An Attribute-Based Access Control Framework for Tool-Use LLM-Based Agent](https://arxiv.org/abs/2605.28071)**
   - **Authors:** Jiaqi Luo, Songyang Peng, Jiarun Dai et al. (9 authors) | **Venue:** 2026 | `arXiv:2605.28071` (2026-05-27, `cs.CR`)
   - **Takeaway:** In this paper, we present AgentGuard, an attribute-based access control framework for tool-use LLM-based agents.

237. **[Sandlock: Confining AI Agent Code with Unprivileged Linux Primitives](https://arxiv.org/abs/2605.26298)**
   - **Authors:** Cong Wang, Yusheng Zheng | **Venue:** 2026 | `arXiv:2605.26298` (2026-05-25, `cs.CR`)
   - **Takeaway:** Designs an unprivileged Linux sandbox (~5ms startup) pairing static kernel policies with HTTP-level supervision, TOCTOU-safe execve inspection, and reversible filesystem effects.

238. **[Language-Based Agent Control](https://arxiv.org/abs/2605.12863)**
   - **Authors:** Timothy Zhou, Loris D'Antoni, Nadia Polikarpova | **Venue:** 2026 | `arXiv:2605.12863` (2026-05-13, `cs.PL`)
   - **Takeaway:** This paper introduces language-based agent control (LBAC), a new programming model for agentic applications that brings techniques from programming languages and language-based security to the problem of agent control.

239. **[The Granularity Mismatch in Agent Security: Argument-Level Provenance Solves Enforcement and Isolates the LLM Reasoning Bottleneck](https://arxiv.org/abs/2605.11039)**
   - **Authors:** Linfeng Fan, Ziwei Li, Yuan Tian et al. (6 authors) | **Venue:** 2026 | `arXiv:2605.11039` (2026-05-11, `cs.CR`)
   - **Takeaway:** We present \textsc{PACT} (Provenance-Aware Capability Contracts), a runtime monitor that assigns semantic roles to tool arguments, tracks value provenance across replanning steps, and checks whether each argument's origin satisfies its role-specific trust contract.

240. **[Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents](https://arxiv.org/abs/2604.23374)**
   - **Authors:** Yuandao Cai, Wensheng Tang, Cheng Wen, Shengchao Qin | **Venue:** 2026 | `arXiv:2604.23374` (2026-04-25, `cs.CR`)
   - **Takeaway:** Exposes implicit semantic taint and cross-session memory leaks that evade syntactic IFC, introducing NeuroTaint and the 400-scenario TaintBench.

241. **[CapSeal: Capability-Sealed Secret Mediation for Secure Agent Execution](https://arxiv.org/abs/2604.16762)**
   - **Authors:** Shutong Jin, Ruiyi Guo, Ray C. C. Cheung | **Venue:** 2026 | `arXiv:2604.16762` (2026-04-18, `cs.CR`)
   - **Takeaway:** We present CapSeal, a capability-sealed secret mediation architecture that replaces direct secret access with constrained invocations through a local trusted broker.

242. **[Beyond Static Sandboxing: Learned Capability Governance for Autonomous AI Agents](https://arxiv.org/abs/2604.11839)**
   - **Authors:** Bronislav Sidik, Lior Rokach | **Venue:** 2026 | `arXiv:2604.11839` (2026-04-12, `cs.CR`)
   - **Takeaway:** We present Aethelgard, a four layer adaptive governance framework that enforces least privilege for AI agents through a learned policy.

243. **[Tracking Capabilities for Safer Agents](https://arxiv.org/abs/2603.00991)**
   - **Authors:** Martin Odersky, Yaoyu Zhao, Yichen Xu et al. (5 authors) | **Venue:** CAIS 2026 (Best Paper), 2026 | `arXiv:2603.00991` (2026-03-01, `cs.AI`)
   - **Takeaway:** Demonstrates Scala 3 Capture Checking (EPFL TACIT) as a zero-trust agent harness statically enforcing lexical capability tracking and local purity around secrets.

244. **[Formal Analysis and Supply Chain Security for Agentic AI Skills](https://arxiv.org/abs/2603.00195)**
   - **Authors:** Varun Pratap Bhardwaj | **Venue:** 2026 | `arXiv:2603.00195` (2026-02-27, `cs.CR`)
   - **Takeaway:** 32 pages, 5 theorems with full proofs, 68 references, open-source tool: https://github.com/qualixar/skillfortify.

245. **[Trustworthy Agentic AI Requires Deterministic Architectural Boundaries](https://arxiv.org/abs/2602.09947)**
   - **Authors:** Manish Bhattarai, Minh Vu | **Venue:** 2026 | `arXiv:2602.09947` (2026-02-10, `cs.CR`)
   - **Takeaway:** Argues probabilistic alignment cannot guarantee authorization over flat token streams and proposes the Trinity Defense Architecture combining action calculus, IFC, and privilege separation.

246. **[Taming Various Privilege Escalation in LLM-Based Agent Systems: A Mandatory Access Control Framework](https://arxiv.org/abs/2601.11893)**
   - **Authors:** Zimo Ji, Daoyuan Wu, Wenyuan Jiang et al. (8 authors) | **Venue:** 2026 | `arXiv:2601.11893` (2026-01-17, `cs.CR`)
   - **Takeaway:** To defend against both known and newly demonstrated privilege escalation, we propose SEAgent, a mandatory access control (MAC) framework built upon attribute-based access control (ABAC).

247. **[Towards Verifiably Safe Tool Use for LLM Agents](https://arxiv.org/abs/2601.08012)**
   - **Authors:** Aarya Doshi, Yining Hong, Congying Xu et al. (6 authors) | **Venue:** 2026 | `arXiv:2601.08012` (2026-01-12, `cs.SE`)
   - **Takeaway:** We propose a process that starts with applying System-Theoretic Process Analysis (STPA) to identify hazards in agent workflows, derive safety requirements, and formalize them as enforceable specifications on data flows and tool sequences.

248. **[Enforcing Temporal Constraints for LLM Agents](https://arxiv.org/abs/2512.23738)**
   - **Authors:** Adharsh Kamath, Sishen Zhang, Calvin Xu et al. (6 authors) | **Venue:** 2025 | `arXiv:2512.23738` (2025-12-25, `cs.PL`)
   - **Takeaway:** Presents Agent-C, compiling formal temporal action-ordering policies from a DSL into first-order logic checked by an SMT solver during constrained decoding to achieve 100% policy conformance.

249. **[Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837)**
   - **Authors:** Luca Beurer-Kellner, Beat Buesser, Ana-Maria Creţu et al. (14 authors) | **Venue:** 2025 | `arXiv:2506.08837` (2025-06-10, `cs.LG`)
   - **Takeaway:** Systematizes six architectural defense patterns (including Dual LLM, Plan-Then-Execute, and Code-Then-Execute) and analyzes security-vs.-utility trade-offs.

250. **[Securing AI Agents with Information-Flow Control](https://arxiv.org/abs/2505.23643)**
   - **Authors:** Manuel Costa, Boris Köpf, Aashish Kolluri et al. (9 authors) | **Venue:** 2025 | `arXiv:2505.23643` (2025-05-29, `cs.CR`)
   - **Takeaway:** Formalizes dynamic confidentiality/integrity lattice IFC for LLM planners in Microsoft's FIDES with selective variable hiding.

251. **[ACE: A Security Architecture for LLM-Integrated App Systems](https://arxiv.org/abs/2504.20984)**
   - **Authors:** Evan Li, Tushin Mallick, Evan Rose et al. (6 authors) | **Venue:** NDSS 2026, 2026 | `arXiv:2504.20984` (2025-04-29, `cs.CR`)
   - **Takeaway:** Synthesizes an abstract plan strictly from trusted user intent, statically verifies IFC constraints over the concrete app plan, and enforces runtime capability barriers.

252. **[SAGA: A Security Architecture for Governing AI Agentic Systems](https://arxiv.org/abs/2504.21034)**
   - **Authors:** Georgios Syros, Anshuman Suri, Jacob Ginesin et al. (5 authors) | **Venue:** 2025 | `arXiv:2504.21034` (2025-04-27, `cs.CR`)
   - **Takeaway:** To address this gap, we propose SAGA, a scalable Security Architecture for Governing Agentic systems, that offers user oversight over their agents' lifecycle.

253. **[Progent: Securing AI Agents with Privilege Control](https://arxiv.org/abs/2504.11703)**
   - **Authors:** Tianneng Shi, Jingxuan He, Zhun Wang et al. (7 authors) | **Venue:** 2025 | `arXiv:2504.11703` (2025-04-16, `cs.CR`)
   - **Takeaway:** Defines a programmable least-privilege policy DSL over tool calls and uses an SMT solver to enforce monotonic privilege confinement on dynamic policy updates.

254. **[When Grammar Guides the Attack: Uncovering Control-Plane Vulnerabilities in LLMs with Structured Output](https://arxiv.org/abs/2503.24191)**
   - **Authors:** Shuoming Zhang, Jiacheng Zhao, Hanyuan Dong et al. (12 authors) | **Venue:** CCS 2026, 2025 | `arXiv:2503.24191` (2025-03-31, `cs.CR`)
   - **Takeaway:** We introduce Constrained Decoding Attack (CDA), a new jailbreak class that targets the LLM control plane.

255. **[AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents](https://arxiv.org/abs/2503.18666)**
   - **Authors:** Haoyu Wang, Christopher M. Poskitt, Jun Sun | **Venue:** ICSE 2026, 2025 | `arXiv:2503.18666` (2025-03-24, `cs.AI`)
   - **Takeaway:** To address these challenges, we propose AgentSpec, a lightweight domain-specific language for specifying and enforcing runtime constraints on LLM agents.

256. **[Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813)**
   - **Authors:** Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan et al. (10 authors) | **Venue:** 2025 | `arXiv:2503.18813` (2025-03-24, `cs.CR`)
   - **Takeaway:** Introduces CaMeL, compiling trusted user queries into restricted Python plans with value-level provenance capabilities while isolating untrusted data in a Quarantined LLM.

257. **[Prompt Flow Integrity to Prevent Privilege Escalation in LLM Agents](https://arxiv.org/abs/2503.15547)**
   - **Authors:** Juhee Kim, Woohyuk Choi, Byoungyoung Lee | **Venue:** 2025 | `arXiv:2503.15547` (2025-03-17, `cs.CR`)
   - **Takeaway:** Introduces Prompt Flow Integrity (PFI), applying control-flow-integrity principles via agent isolation, untrusted-data sanitization, and privilege-escalation guardrails to secure tool-using agents.

258. **[RTBAS: Defending LLM Agents Against Prompt Injection and Privacy Leakage](https://arxiv.org/abs/2502.08966)**
   - **Authors:** Peter Yong Zhong, Siyuan Chen, Ruiqi Wang et al. (7 authors) | **Venue:** 2025 | `arXiv:2502.08966` (2025-02-13, `cs.CR`)
   - **Takeaway:** We introduce Robust TBAS (RTBAS), which automatically detects and executes tool calls that preserve integrity and confidentiality, requiring user confirmation only when these safeguards cannot be ensured.

259. **[Multi-Programming Language Sandbox for LLMs](https://arxiv.org/abs/2410.23074)**
   - **Authors:** Shihan Dou, Jiazheng Zhang, Jianxiang Zang et al. (28 authors) | **Venue:** 2024 | `arXiv:2410.23074` (2024-10-30, `cs.SE`)
   - **Takeaway:** We introduce MPLSandbox, an out-of-the-box multi-programming language sandbox designed to provide unified and comprehensive feedback from compiler and analysis tools for Large Language Models (LLMs).

260. **[System-Level Defense against Indirect Prompt Injection Attacks: An Information Flow Control Perspective](https://arxiv.org/abs/2409.19091)**
   - **Authors:** Fangzhou Wu, Ethan Cecchetti, Chaowei Xiao | **Venue:** 2024 | `arXiv:2409.19091` (2024-09-27, `cs.CR`)
   - **Takeaway:** To tackle this problem, we present a system-level defense based on the principles of information flow control that we call an f-secure LLM system.

261. **[IsolateGPT: An Execution Isolation Architecture for LLM-Based Agentic Systems](https://arxiv.org/abs/2403.04960)**
   - **Authors:** Yuhao Wu, Franziska Roesner, Tadayoshi Kohno et al. (5 authors) | **Venue:** NDSS 2025, 2025 | `arXiv:2403.04960` (2024-03-08, `cs.CR`)
   - **Takeaway:** Introduces a hub-and-spoke execution-isolation architecture separating untrusted third-party LLM extensions into isolated spokes mediated by a privileged hub.

262. **[SPML: A DSL for Defending Language Models Against Prompt Attacks](https://arxiv.org/abs/2402.11755)**
   - **Authors:** Reshabh K Sharma, Vinayak Gupta, Dan Grossman | **Venue:** 2024 | `arXiv:2402.11755` (2024-02-19, `cs.LG`)
   - **Takeaway:** This paper presents System Prompt Meta Language (SPML), a domain-specific language for refining prompts and monitoring the inputs to the LLM-based chatbots.

### 5. Surveys, Vision Papers, Workshops & Foundational AOP Classics (29 works)

#### 5A. Foundational Agent-Oriented Programming (AOP) Classics (3 works)

263. **[Programming Multi-Agent Systems in AgentSpeak using Jason](https://onlinelibrary.wiley.com/doi/book/10.1002/9780470061848)**
   - **Authors:** Rafael H. Bordini, Jomi Fred Hübner, Michael Wooldridge | **Venue:** John Wiley & Sons (Book), 2007
   - **Takeaway:** Definitive reference on practical BDI programming in Jason, including provenance-annotated beliefs, speech acts, and plan-failure recovery.

264. **[AgentSpeak(L): BDI Agents Speak Out in a Logical Computable Language](https://link.springer.com/chapter/10.1007/BFb0031845)**
   - **Authors:** Anand S. Rao | **Venue:** MAAMAW 1996 (Springer LNAI), 1996
   - **Takeaway:** Operationalizes Belief-Desire-Intention (BDI) modal logic into an executable reactive-plan programming language.

265. **[Agent-oriented programming](https://www.sciencedirect.com/science/article/pii/0004370293900349)**
   - **Authors:** Yoav Shoham | **Venue:** Artificial Intelligence 60(1):51-92, 1993
   - **Takeaway:** Founding paper of AOP introducing AGENT-0, mentalistic agent state (beliefs, capabilities, commitments), and speech-act communication protocols.

#### 5B. Modern Surveys & Vision Papers (26 papers)

266. **[Anatomy of an Agent Harness: Decisions, Invariants and Corner Cases](https://arxiv.org/abs/2611.19960)**
   - **Authors:** Resham Joshi | **Venue:** 2026 | `arXiv:2611.19960` (2026-11-15, `cs.CL`)
   - **Takeaway:** An agent harness is the program around a language model that turns its replies into actions: it builds each request, runs the tools the model asks for, decides what the model may do without asking, stores the conversation, recovers from failures, and shows a person what happened.

267. **[Rethinking Access Control for AI Agents: Recent Advances and Open Challenges](https://arxiv.org/abs/2611.06764)**
   - **Authors:** Chijin Zhou, Quan Zhang | **Venue:** 2026 | `arXiv:2611.06764` (2026-11-04, `cs.SE`)
   - **Takeaway:** We compare their control objects, enforcement boundaries, and assumptions to examine what individual mechanisms achieve and how they can work together.

268. **[Responsibility Boundaries for Agentic Systems: A Comparative Evaluation of Probabilistic Agentic Programming](https://arxiv.org/abs/2610.33312)**
   - **Authors:** Khadim Lo, Soukaina Alaoui Ismaili, Jean-Sébastien Dessureault | **Venue:** 2026 | `arXiv:2610.33312` (2026-10-23, `cs.SE`)
   - **Takeaway:** Compares Probabilistic Agentic Programming (Touba) against classical AOP/BDI and workflow languages across seven dimensions, formalizing a mediation kernel connecting mandate, authority, effects, and evidence.

269. **[What a Policy Gate Can and Cannot Know: Measured Boundaries of Cross-Platform Command Adjudication](https://arxiv.org/abs/2610.05246)**
   - **Authors:** Qishuai Jing | **Venue:** 2026 | `arXiv:2610.05246` (2026-10-04, `cs.CR`)
   - **Takeaway:** We study a policy gate that never parses shell syntax: it consumes a typed, realised action (verb, operands, resolved zones, program-object identity) and decides ALLOW, ASK or DENY.

270. **[Agents as Software: A Programming Languages Agenda for Agent Reliability](https://arxiv.org/abs/2609.32198)**
   - **Authors:** Shraddha Barke, Adithya Murali | **Venue:** Onward! at SPLASH 2026, 2026 | `arXiv:2609.32198` (2026-09-26, `cs.PL`)
   - **Takeaway:** Sets out an Onward! 2026 programming-languages research agenda recasting scattered prompts, tools, memories, and traces as programmable software artifacts that can be specified, checked, and monitored.

271. **[Classifying Capabilities (Extended Version)](https://arxiv.org/abs/2607.24504)**
   - **Authors:** Cao Nguyen Pham, Oliver Bračevac, Yichen Xu et al. (5 authors) | **Venue:** 2026 | `arXiv:2607.24504` (2026-07-27, `cs.PL`)
   - **Takeaway:** We introduce capability classifiers: a tree-structured, user-extensible hierarchy of tags that classify capabilities by their semantic role.

272. **[The Balkanization of Execution-Security Research for AI Coding Agents: Isolation, Access Control, and Time-of-Check-to-Time-of-Use Vulnerabilities](https://arxiv.org/abs/2607.05743)**
   - **Authors:** Mohammadreza Rashidi | **Venue:** 2026 | `arXiv:2607.05743` (2026-07-07, `cs.CR`)
   - **Takeaway:** We systematize 39 papers published between 2023 and 2026 into 17 categories, each verified directly against its source.

273. **[Empirical Study for Structured Output Control in LLMs for Software Engineering](https://arxiv.org/abs/2606.09395)**
   - **Authors:** Yewei Song, Prateek Rajput, Tiezhu Sun et al. (6 authors) | **Venue:** 2026 | `arXiv:2606.09395` (2026-06-08, `cs.SE`)
   - **Takeaway:** We present a systematic evaluation of structural reliability across four representative SE tasks, categorizing failures into syntax, structural, and semantic errors.

274. **[Agentic Software: How AI Agents Are Restructuring the Software Paradigm](https://arxiv.org/abs/2606.05608)**
   - **Authors:** Zhenfeng Cao | **Venue:** 2026 | `arXiv:2606.05608` (2026-06-04, `cs.SE`)
   - **Takeaway:** Distinguishes traditional deterministic software from agentic software, where code becomes a dynamically synthesized resource and humans act as intent architects.

275. **[A Formal Security Framework for MCP-Based AI Agents: Threat Taxonomy, Verification Models, and Defense Mechanisms](https://arxiv.org/abs/2604.05969)**
   - **Authors:** Nirajan Acharya, Gaurav Kumar Gupta | **Venue:** 2026 | `arXiv:2604.05969` (2026-04-07, `cs.CR`)
   - **Takeaway:** This paper presents MCPSHIELD, a comprehensive formal security framework for MCP-based AI agents.

276. **[From Human Interfaces to Agent Interfaces: Rethinking Software Design in the Age of AI-Native Systems](https://arxiv.org/abs/2603.20300)**
   - **Authors:** Shaolin Wang, Yi Mei, Haoyang Che et al. (6 authors) | **Venue:** 2026 | `arXiv:2603.20300` (2026-03-19, `cs.SE`)
   - **Takeaway:** Formalizes the shift from human GUIs/APIs to machine-interpretable, composable agent interfaces built around invocable capabilities.

277. **[The Attack and Defense Landscape of Agentic AI: A Comprehensive Survey](https://arxiv.org/abs/2603.11088)**
   - **Authors:** Juhee Kim, Xiaoyuan Liu, Zhun Wang et al. (7 authors) | **Venue:** USENIX Security 2026, 2026 | `arXiv:2603.11088` (2026-03-11, `cs.CR`)
   - **Takeaway:** SoK-style security map of agentic attacks (tool misuse, memory poisoning, multi-agent propagation) and system/language defenses (IFC, capabilities, sandboxing).

278. **[From Tool Orchestration to Code Execution: A Study of MCP Design Choices](https://arxiv.org/abs/2602.15945)**
   - **Authors:** Yuval Felendler, Parth A. Gandhi, Idan Habler et al. (5 authors) | **Venue:** 2026 | `arXiv:2602.15945` (2026-02-17, `cs.CR`)
   - **Takeaway:** In this work, we formalize the architectural distinction between context-coupled (traditional) and context-decoupled (CE-MCP) models, analyzing their fundamental scalability trade-offs.

279. **[The New Compiler Stack: A Survey on the Synergy of LLMs and Compilers](https://arxiv.org/abs/2601.02045)**
   - **Authors:** Shuoming Zhang, Jiacheng Zhao, Qiuchu Yu et al. (7 authors) | **Venue:** CCF Transactions on High Performance Computing, 2026 | `arXiv:2601.02045` (2026-01-05, `cs.PL`)
   - **Takeaway:** Maps bidirectional LLM-compiler synergy and identifies hybrid neuro-symbolic compiler stacks (LLM proposals checked by deterministic compiler verifiers) as the viable path forward.

280. **[Position: Vibe Coding Needs Vibe Reasoning: Improving Vibe Coding with Formal Verification](https://arxiv.org/abs/2511.00202)**
   - **Authors:** Jacqueline Mitchell, Yasser Shaaban | **Venue:** ACM SIGPLAN Workshop 2025, 2025 | `arXiv:2511.00202` (2025-10-31, `cs.SE`)
   - **Takeaway:** We argue that these pitfalls result from LLMs' inability to reconcile accumulating human-imposed constraints during vibe coding, with developers inadvertently failing to resolve contradictions because LLMs prioritize user commands over code consistency.

281. **[Integrating Machine Learning into Belief-Desire-Intention Agents: Current Advances and Open Challenges](https://arxiv.org/abs/2510.20641)**
   - **Authors:** Andrea Agiollo, Andrea Omicini | **Venue:** 2025 | `arXiv:2510.20641` (2025-10-23, `cs.AI`)
   - **Takeaway:** Systematizes 98 papers embedding ML/LLMs inside classical BDI rational agent loops for stronger explainability, verifiability, and safety.

282. **[Toward Agentic Software Engineering Beyond Code: Framing Vision, Values, and Vocabulary](https://arxiv.org/abs/2510.19692)**
   - **Authors:** Rashina Hoda | **Venue:** ICSE 2026 AGENT Workshop, 2026 | `arXiv:2510.19692` (2025-10-22, `cs.SE`)
   - **Takeaway:** Proposes shared socio-technical vocabulary, values, and human-agent accountability principles for Agentic Software Engineering beyond raw code generation.

283. **[Beyond Pipelines: A Survey of the Paradigm Shift toward Model-native Agentic AI](https://arxiv.org/abs/2510.16720)**
   - **Authors:** Jitao Sang, Jinlin Xiao, Jiarun Han et al. (8 authors) | **Venue:** 2025 | `arXiv:2510.16720` (2025-10-19, `cs.AI`)
   - **Takeaway:** Analyzes the structural tension between externally scripted agent orchestration DSLs and outcome-driven RL models that internalize planning, tool use, and memory.

284. **[Contemporary Agent Technology: LLM-Driven Advancements vs Classic Multi-Agent Systems](https://arxiv.org/abs/2509.02515)**
   - **Authors:** Costin Bădică, Amelia Bădică, Maria Ganzha et al. (7 authors) | **Venue:** 2025 | `arXiv:2509.02515` (2025-09-02, `cs.MA`)
   - **Takeaway:** Compares modern LLM agent frameworks against three decades of classical MAS/AOP (BDI, FIPA-ACL, commitments, norms), showing what modern stacks rediscover or omit.

285. **[AI Agentic Programming: A Survey of Techniques, Challenges, and Opportunities](https://arxiv.org/abs/2508.11126)**
   - **Authors:** Huanting Wang, Jingzhi Gong, Huawei Zhang et al. (5 authors) | **Venue:** 2025 | `arXiv:2508.11126` (2025-08-15, `cs.SE`)
   - **Takeaway:** Surveys 141+ papers on autonomous coding agents, cataloging context management, tool/compiler feedback loops, and execution grounding frontiers.

286. **[Towards Formal Verification of LLM-Generated Code from Natural Language Prompts](https://arxiv.org/abs/2507.13290)**
   - **Authors:** Aaron Councilman, David Jiahao Fu, Aryan Gupta et al. (7 authors) | **Venue:** 2025 | `arXiv:2507.13290` (2025-07-17, `cs.PL`)
   - **Takeaway:** To address this challenge we propose to incorporate a Formal Query Language that can represent a user's intent in a formally defined but natural language-like manner that a user can confirm matches their intent.

287. **[Position Paper: Programming Language Techniques for Bridging LLM Code Generation Semantic Gaps](https://arxiv.org/abs/2507.09135)**
   - **Authors:** Yalong Du, Chaozheng Wang, Huaijin Wang | **Venue:** 2025 | `arXiv:2507.09135` (2025-07-12, `cs.SE`)
   - **Takeaway:** Argues that closing LLM code generation's syntactic and semantic reliability gaps requires principled integration of structured program representations, static analysis, and formal verification.

288. **[Agentic AI Software Engineers: Programming with Trust](https://cacm.acm.org/opinion/agentic-ai-software-engineers-programming-with-trust/)**
   - **Authors:** Abhik Roychoudhury, Corina Pasareanu, Michael Pradel, Baishakhi Ray | **Venue:** Communications of the ACM (May 2026), 2026 | `arXiv:2502.13767` (2025-02-19, `cs.SE`)
   - **Takeaway:** Positions programming with trust (combining coding agents with static analysis, testing, and formal verification) as software engineering's defining post-scale challenge.

289. **[The Ann Arbor Architecture for Agent-Oriented Programming](https://arxiv.org/abs/2502.09903)**
   - **Authors:** Wei Dong | **Venue:** 2025 | `arXiv:2502.09903` (2025-02-14, `cs.AI`)
   - **Takeaway:** Reexamines LLM prompting through automata theory, proposing the Ann Arbor Architecture for agent-oriented programming over the unified natural-and-formal languages accepted by LMs.

290. **[A Survey on LLM-based Code Generation for Low-Resource and Domain-Specific Programming Languages](https://arxiv.org/abs/2410.03981)**
   - **Authors:** Sathvik Joel, Jie JW Wu, Fatemeh H. Fard | **Venue:** ACM TOSEM, 2024 | `arXiv:2410.03981` (2024-10-04, `cs.SE`)
   - **Takeaway:** Systematically surveys 111 studies on LLM code generation for low-resource programming languages and DSLs, categorizing dataset curation, evaluation metrics, and six performance-improvement strategies.

291. **[Automatic Programming: Large Language Models and Beyond](https://arxiv.org/abs/2405.02213)**
   - **Authors:** Michael R. Lyu, Baishakhi Ray, Abhik Roychoudhury et al. (5 authors) | **Venue:** ACM TOSEM 2025, 2025 | `arXiv:2405.02213` (2024-05-03, `cs.SE`)
   - **Takeaway:** Argues trustworthy automatic programming requires tightly coupling LLMs with static program analysis, automated program repair, and formal specifications.

---

## Part 2: Essays, Manifestos & Technical Posts (35 Works)

1. **[A Language For Agents](https://lucumr.pocoo.org/2026/2/9/a-language-for-agents/)**
   - **Authors:** Armin Ronacher | **Venue:** lucumr.pocoo.org
   - **Takeaway:** Enumerates concrete agent-friendly PL traits (local reasoning, greppable context-free syntax, Result types, minimal diffs) vs. anti-patterns (heavy macros, barrel files).

2. **[agentlanguages.dev - Programming languages designed for AI agents to write](https://agentlanguages.dev/)**
   - **Authors:** Community Catalog / Negroni Venture Studios | **Venue:** agentlanguages.dev
   - **Takeaway:** Catalogs 52 nascent agent-designed languages and frames the field's split across syntactic/representational, verification/semantic, and orchestration camps.

3. **[AI Agents: What Would Be the Best Programming Language for LLMs?](https://akitaonrails.com/en/2026/02/09/ai-agents-best-programming-language-for-llms/)**
   - **Authors:** Fabio Akita | **Venue:** akitaonrails.com
   - **Takeaway:** Contrasts human ergonomics with LLM optimality, arguing an ideal LLM language resembles an explicit, strongly typed, immutable AST-like representation.

4. **[Custom Programming Languages Make Agents Really, Really Smart](https://news.ycombinator.com/item?id=47351933)**
   - **Authors:** Firetiger | **Venue:** Firetiger Blog / Hacker News (Mar 2026)
   - **Takeaway:** Industry case study showing how small purpose-built domain languages constrain agent search spaces and improve reliability over unrestricted general-purpose scripting.

5. **[Designing a Programming Language for the AI Era](https://zena-lang.dev/blog/2026/09/languages-for-the-ai-era/)**
   - **Authors:** Zena Team | **Venue:** zena-lang.dev (Sep 2026)
   - **Takeaway:** Language designer notes examining static typing, explicitness, and low-ambiguity syntax choices tailored for AI-assisted programming.

6. **[Does Your Coding Agent Need Its Own Programming Language?](https://x.com/jdegoes/status/2126322477395562615)**
   - **Authors:** John De Goes | **Venue:** X / Hacker News (Nov 2026)
   - **Takeaway:** Direct analysis from a PL and effect-system practitioner asking whether coding agents benefit more from bespoke agent languages or stronger static guarantees in existing ecosystems.

7. **[DSLs as Harnesses](https://x.com/snakajima/article/2061223002206027820)**
   - **Authors:** Satoshi Nakajima | **Venue:** X Article (2026)
   - **Takeaway:** Frames domain-specific languages as deterministic execution harnesses that separate reliable control structure from probabilistic LLM steps.

8. **[Evolving programming languages in the AI era](https://dashbit.co/blog/evolving-ai-era)**
   - **Authors:** José Valim | **Venue:** Dashbit Blog
   - **Takeaway:** Identifies three shifts in PL priorities for coding agents: stronger compiler guarantees, queryable program databases over interactive LSPs, and rich runtime observability.

9. **[I Built a Programming Language That LLMs Can't Use](https://blog.picheta.me/post/killswitch-lang/)**
   - **Authors:** Dominik Picheta | **Venue:** blog.picheta.me (Oct 2026, HN 284 pts)
   - **Takeaway:** Companion essay to KillSwitch demonstrating which syntactic and semantic inversions systematically defeat LLM priors, illuminating what makes languages agent-friendly by contrast.

10. **[Ideas for an Agent-Oriented Programming Language](https://davi.sh/blog/2026/02/markov-ideas/)**
   - **Authors:** davi.sh | **Venue:** davi.sh (Feb 2026)
   - **Takeaway:** Concrete feature wish list for an agent-oriented programming language covering typed tool effects, structured state, and bounded execution.

11. **[LLM-Complete: The Next 700 Programming Languages](https://chrisdone.com/posts/llm-complete/)**
   - **Authors:** Chris Done | **Venue:** chrisdone.com (Oct 2026)
   - **Takeaway:** Peter Landin-inspired framing exploring what makes a language well-suited for LLM generation, checking, and long-term maintenance.

12. **[LLMs are making formal software verification feasible at a much larger scale](https://www.anthropic.com/research/formal-verification)**
   - **Authors:** Keane Lucas, Anthropic Frontier Red Team, Theorem | **Venue:** anthropic.com
   - **Takeaway:** Documents production formal verification of memory/crash safety at compiled RISC-V assembly level across 123 open-source libraries, finding bugs missed by trillions of tests.

13. **[OCaml's Module Language Is the Perfect Fit for Agentic Programming](https://anil.recoil.org/notes/ocaml-modules-agentic)**
   - **Authors:** Anil Madhavapeddy | **Venue:** anil.recoil.org (Oct 2026)
   - **Takeaway:** Argues that OCaml module signatures (.mli) and functors provide clean, machine-checkable specification boundaries for delegating implementation modules to coding agents.

14. **[Programming languages for AI](https://blog.ploeh.dk/2026/03/30/programming-languages-for-ai/)**
   - **Authors:** Mark Seemann | **Venue:** blog.ploeh.dk
   - **Takeaway:** Rebuts claims that LLMs should emit assembly directly, arguing high-level languages provide portability plus mechanical static type and verification guardrails.

15. **[Repositories Are Human/Agent Knowledge Factories](https://blog.sigplan.org/2026/04/21/repositories-are-human-agent-knowledge-factories/)**
   - **Authors:** Peli de Halleux, Don Syme, Ben Zorn | **Venue:** ACM SIGPLAN Blog
   - **Takeaway:** Argues repositories must become structured human-agent knowledge bases with machine-readable invariants, specifications, and verification feedback loops.

16. **[So You Want to Build a Mainstream Formally Verifiable Language](https://danilafe.com/blog/verifiable_language/)**
   - **Authors:** Daniel (danilafe) | **Venue:** danilafe.com
   - **Takeaway:** Technical design guide mapping trade-offs across logical foundations (SMT vs. dependent types vs. separation logic), proof automation, and gradual verification adoption.

17. **[Thread on Programming Languages for Coding Agents](https://x.com/mattpocockuk/status/2114407583167705279)**
   - **Authors:** Matt Pocock | **Venue:** X (2026)
   - **Takeaway:** TypeScript-ecosystem perspective on type-checking feedback loops, ergonomics, and why existing typed languages compete closely with new agent-native designs.

18. **[What Makes a Programming Language AI-First? My Case for Clojure](https://adamtornhill.substack.com/p/what-makes-a-programming-language)**
   - **Authors:** Adam Tornhill | **Venue:** Substack
   - **Takeaway:** Argues for optimizing the joint human-agent loop with Clojure's immutability, homoiconic S-expressions, compact context footprint, and instant REPL feedback.

19. **[What's going on with program verification?](https://blog.sigplan.org/2026/11/17/whats-going-on-with-program-verification/)**
   - **Authors:** Noam Zilberstein | **Venue:** ACM SIGPLAN Blog
   - **Takeaway:** Analyzes the 2026 industrial surge in AI-powered formal verification across Theorem, Harmonic, &Truth, and Anthropic.

20. **[What's the Best Programming Language for Coding Agents? (pl-tokens)](https://danluu.com/pl-tokens/)**
   - **Authors:** Dan Luu | **Venue:** danluu.com (Aug 2026, HN 262 pts)
   - **Takeaway:** Empirical measurement of token efficiency versus correctness across mainstream languages, weighing raw token count against retry and debugging cost.

21. **[Which Programming Languages Are Most Token-Efficient?](https://martinalderson.com/posts/which-programming-languages-are-most-token-efficient/)**
   - **Authors:** Martin Alderson | **Venue:** martinalderson.com (Jan 2026, HN 115 pts)
   - **Takeaway:** Cross-language tokenizer benchmark establishing an empirical baseline for how mainstream syntax affects LLM token consumption.

22. **[Why Elixir is the Best Language for AI](https://dashbit.co/blog/why-elixir-best-language-for-ai)**
   - **Authors:** Jose Valim (Dashbit) | **Venue:** Dashbit Blog (Feb 2026)
   - **Takeaway:** Argues that immutability, explicit actor concurrency, and interactive BEAM introspection make an existing functional language ideal for AI-assisted development.

23. **[Why Go Is an Ideal Language for AI-Assisted Software Engineering](https://developers.googleblog.com/why-go-is-an-ideal-language-for-ai-assisted-software-engineering/)**
   - **Authors:** Google Go Team | **Venue:** Google Developers Blog (Aug 2026, HN 444 pts)
   - **Takeaway:** Mainstream-vendor counterpoint arguing that Go's small orthogonal spec, canonical gofmt style, fast compilation, and explicit error handling already deliver what coding agents need.

24. **[Will LLMs Help or Hurt New Programming Languages?](https://blog.flix.dev/blog/will-llms-help-or-hurt-new-programming-languages/)**
   - **Authors:** Flix Team | **Venue:** Flix Blog (Jan 2026)
   - **Takeaway:** Effect-language designers weigh the pretraining cold-start penalty for niche languages against LLM-accelerated library authoring and compiler feedback loops.

25. **[X Article on Programming Languages and AI Agents](https://x.com/josevalim/status/2103133294317445290)**
   - **Authors:** Jose Valim | **Venue:** X (2026)
   - **Takeaway:** Companion thread to the Dashbit essay examining how language ergonomics, tooling, and compiler guarantees evolve when coding agents write most code.

26. **[AI Models Need a Virtual Machine](https://blog.sigplan.org/2025/08/29/ai-models-need-a-virtual-machine/)**
   - **Authors:** Shraddha Barke, Betül Durak, Dan Grossman et al. (7 authors) | **Venue:** ACM SIGPLAN Blog
   - **Takeaway:** Argues ad-hoc agent harnesses must evolve into a standardized governed Virtual Machine providing OS-grade isolation, access control, and portability around LLM inference.

27. **[Could LLMs Encourage New Programming Languages?](https://simonwillison.net/2025/Nov/7/llms-for-new-programming-languages/)**
   - **Authors:** Simon Willison | **Venue:** simonwillison.net (Nov 2025)
   - **Takeaway:** Counterweight to the claim that LLMs freeze the language ecosystem, arguing coding agents dramatically lower the cost of building compilers, toolchains, and ecosystems for new languages.

28. **[How to Evolve OCaml to Be a More Effective Language for Agentic Programming](https://x.com/yminsky/status/1946170511991488608)**
   - **Authors:** Yaron Minsky | **Venue:** X Thread (Jul 2025)
   - **Takeaway:** Jane Street perspective on evolving static type systems, compiler diagnostics, and build feedback loops to maximize coding-agent reliability.

29. **[LLMs Pose an Interesting Problem for DSL Designers](https://kirancodes.me/posts/log-lang-design-llms.html)**
   - **Authors:** Kiran Gopinathan | **Venue:** kirancodes.me (Jun 2025, HN 220 pts)
   - **Takeaway:** Classic articulation of the DSL cold-start problem: new domain-specific languages lack pretraining data, forcing designers to lean on concise specs, familiar syntax, and compiler guardrails.

30. **[Prediction: AI will make formal verification go mainstream](https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html)**
   - **Authors:** Martin Kleppmann | **Venue:** martin.kleppmann.com
   - **Takeaway:** Predicts LLMs will invert formal-methods economics by automating proof labor while incorruptible proof assistants replace manual line-by-line code review.

31. **[Programming Languages in the Age of AI Agents](https://alexn.org/blog/2025/11/16/programming-languages-in-the-age-of-ai-agents/)**
   - **Authors:** Alexandru Nedelcu | **Venue:** alexn.org
   - **Takeaway:** Counters Python-monoculture fears by arguing expressive static type systems shrink agent feedback loops and raise post-compile confidence.

32. **[The lethal trifecta for AI agents: private data, untrusted content, and external communication](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)**
   - **Authors:** Simon Willison | **Venue:** simonwillison.net
   - **Takeaway:** Articulates the foundational agent security invariant (private data + untrusted content + external communication) driving PL-level capability and IFC architectures.

33. **[Instructions Is All You Need: Why AI Agents Need Custom Programming Languages](https://blog.lemeb.net/articles/24/Instructions-is-All-You-Need)**
   - **Authors:** lemeb | **Venue:** blog.lemeb.net (Apr 2024)
   - **Takeaway:** Early argument that custom instruction-level languages designed for LLMs can replace brittle prompt chains with composable, checkable programs.

34. **[Prompts are Programs](https://blog.sigplan.org/2024/10/22/prompts-are-programs/)**
   - **Authors:** Tommy Guy, Peli de Halleux, Reshabh K Sharma, Ben Zorn | **Venue:** ACM SIGPLAN Blog
   - **Takeaway:** Calls on the PL community to treat LLM prompts as first-class programs requiring static typing, modularity, versioned specs, testing, and compilers.

35. **[The Dual LLM pattern for building AI assistants that can resist prompt injection](https://simonwillison.net/2023/Apr/25/dual-llm-pattern/)**
   - **Authors:** Simon Willison | **Venue:** simonwillison.net
   - **Takeaway:** Proposes privilege separation between a Privileged LLM (plans/tools) and a tool-less Quarantined LLM handling untrusted text via symbolic handles.
