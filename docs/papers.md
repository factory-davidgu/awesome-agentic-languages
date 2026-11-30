# Annotated Bibliography: Academic Papers & Essays on Agentic Programming Languages

A verified reference bibliography of **136 academic papers** (1993-2026, including **133 on arXiv**) and **16 influential essays, manifestos, and technical posts** shaping programming languages for AI agents. For a dedicated arXiv-only catalog with submission dates and primary categories sorted newest first, see **[docs/arxiv.md](arxiv.md)**.

Every entry is synchronized 1-to-1 with [`data/papers.json`](../data/papers.json) and exported to [`data/papers.csv`](../data/papers.csv).

## Contents

- [Part 1: Academic Papers (136 Works)](#part-1-academic-papers-136-works)
  - [1. Language Designs & Calculi for LLMs and Agents (30 papers)](#1-language-designs--calculi-for-llms-and-agents-30-papers)
  - [2. Token Efficiency, Syntax Design & Empirical PL-for-LLM Studies (23 papers)](#2-token-efficiency-syntax-design--empirical-pl-for-llm-studies-23-papers)
  - [3. Formal Verification, Type-Directed & Proof-Carrying Agent Coding (38 papers)](#3-formal-verification-type-directed--proof-carrying-agent-coding-38-papers)
    - [3A. Constrained, Type-Directed & Semantic Decoding (19 papers)](#3a-constrained-type-directed--semantic-decoding-19-papers)
    - [3B. Formal Verification, Vericoding & Proof-Carrying Agent Coding (19 papers)](#3b-formal-verification-vericoding--proof-carrying-agent-coding-19-papers)
  - [4. Agent Capability, Effect Management, Information-Flow & Sandboxing (26 papers)](#4-agent-capability-effect-management-information-flow--sandboxing-26-papers)
  - [5. Surveys, Vision Papers, Workshops & Foundational AOP Classics (19 works)](#5-surveys-vision-papers-workshops--foundational-aop-classics-19-works)
    - [5A. Foundational Agent-Oriented Programming (AOP) Classics (3 works)](#5a-foundational-agent-oriented-programming-aop-classics-3-works)
    - [5B. Modern Surveys & Vision Papers (16 papers)](#5b-modern-surveys--vision-papers-16-papers)
- [Part 2: Essays, Manifestos & Technical Posts (16 Works)](#part-2-essays-manifestos--technical-posts-16-works)

---

## Part 1: Academic Papers (136 Works)

### 1. Language Designs & Calculi for LLMs and Agents (30 papers)

1. **[Cache the Knowledge, Not Just the Prompt: Dynamic Datalog as the Action Language for LLM Agents](https://arxiv.org/abs/2611.29709)**
   - **Authors:** Bruno Rucy Carneiro Alves de Lima, Victor Henrique Cabral Pinheiro | **Venue:** AICCC 2026, 2026 | `arXiv:2611.29709` (2026-11-22, `cs.PL`)
   - **Takeaway:** Equips LLM agents with a dynamic Datalog REPL as their action language, pairing prompt caching with incremental rule/fact reuse to cut output tokens by 23-82% over SQL and Python baselines.

2. **[Agent-Native by Design: A Programming Language for Agentic Applications](https://arxiv.org/abs/2611.21298)**
   - **Authors:** Jayanaka Dantanarayana, Savini Kashmira, Xiaoyu Ma et al. (6 authors) | **Venue:** 2026 | `arXiv:2611.21298` (2026-11-16, `cs.PL`)
   - **Takeaway:** Extends Jac into an Agent-Native language unifying by llm(), Object-Spatial graph walkers, and model-guided routing, cutting AI-integration code by 1.8-8.7x.

3. **[FlashScript: Compiling Recurring Agent Workflows into Reusable Neuro-Symbolic Programs](https://arxiv.org/abs/2610.33876)**
   - **Authors:** Sadra Sabouri, Hosein Hasanbeig, Adam Sage et al. (9 authors) | **Venue:** 2026 | `arXiv:2610.33876` (2026-10-24, `cs.HC`)
   - **Takeaway:** Compiles recurring agent trajectories into deterministic reusable neuro-symbolic programs that localize model judgment calls, cutting input tokens by ~70x and eliminating run-to-run drift.

4. **[Beyond Natural Language: An Agent-Native Language for Autonomous Science](https://arxiv.org/abs/2609.25421)**
   - **Authors:** Yifeng He, Jiachen Liu | **Venue:** 2026 | `arXiv:2609.25421` (2026-09-21, `cs.PL`)
   - **Takeaway:** Introduces Lara, a Lean-4-mechanized machine-checkable language and protocol encoding scientific claims, assumptions, and objections as executable artifacts auditable in milliseconds.

5. **[Djinnlang: Higher-Level Programming by Unambiguous Specification with an LLM in the Compiler](https://arxiv.org/abs/2609.23954)**
   - **Authors:** Simon Henniger, Stephen Chong, Nada Amin | **Venue:** 2026 | `arXiv:2609.23954` (2026-09-21, `cs.PL`)
   - **Takeaway:** Introduces Djinnlang, a self-hosting specification-only programming language where an LLM inside the compiler synthesizes Dafny implementations and proofs of both correctness and semantic unambiguity.

6. **[PPDL: LLM-Based Flows as Probabilistic Programs](https://arxiv.org/abs/2608.05234)**
   - **Authors:** Louis Mandel, Guillaume Baudart, Mandana Vaziri, Martin Hirzel | **Venue:** ICML 2026, 2026 | `arXiv:2608.05234` (2026-08-05, `cs.LG`)
   - **Takeaway:** Lifts IBM's PDL into a probabilistic programming language propagating uncertainty across multi-call flows so inference-time scaling swaps orthogonally to workflow logic.

7. **[ETAS: An Effect-Typed Language for Agent Systems](https://arxiv.org/abs/2607.17780)**
   - **Authors:** Huiri Tan, Yikun Wang, Puyang Zhang et al. (5 authors) | **Venue:** 2026 | `arXiv:2607.17780` (2026-07-20, `cs.PL`)
   - **Takeaway:** Introduces ETAS, a Rust-implemented effect-typed language elevating agents, tools, workflows, and trace specs to compiler-checked constructs with static effect summaries and token-saving compiler passes (-67.8% input tokens).

8. **[Compile, Then Page: Executable SOP Programs and a Capability-Gated Runtime for Procedural LLM Agents](https://arxiv.org/abs/2607.11346)**
   - **Authors:** Chenglin Yu, Li Yin, Qingxin Fan et al. (6 authors) | **Venue:** 2026 | `arXiv:2607.11346` (2026-07-13, `cs.AI`)
   - **Takeaway:** Compiles enterprise standard operating procedures into executable pseudo-code run on a program-guided stack machine that pages active frames while gating runtime guidance by model discipline.

9. **[Imprompt: A Language Framework for Prompt Programming](https://arxiv.org/abs/2607.22683)**
   - **Authors:** Chentian Wu, Shengyuan Yang, Adithya Murali | **Venue:** 2026 | `arXiv:2607.22683` (2026-07-13, `cs.AI`)
   - **Takeaway:** Develops Imprompt, a foundational prompt programming framework separating task descriptions from execution via formal prompt compilers and a correspondence between static typing and constrained decoding.

10. **[LLM-as-Code: Agentic Programming for Agent Harness](https://arxiv.org/abs/2606.15874)**
   - **Authors:** Junjia Qi, Zichuan Fu, Jingtong Gao et al. (7 authors) | **Venue:** KDD 2026 Workshop (AgenticSE), 2026 | `arXiv:2606.15874` (2026-06-14, `cs.AI`)
   - **Takeaway:** Inverts agent control so an explicit host program owns deterministic looping and branching while invoking the LLM strictly as a scoped adaptive component.

11. **[XFlow: An Executable Protocol Programming System for Reliable Multi-Agent Workflows](https://arxiv.org/abs/2606.14790)**
   - **Authors:** Hanqi Li, Jing Peng, Zijian Wang et al. (5 authors) | **Venue:** 2026 | `arXiv:2606.14790` (2026-06-11, `cs.PL`)
   - **Takeaway:** Introduces XFlow and its literate compiled protocol language XPF, formalizing the prompt-harness boundary with lifecycle-governed typed state cells that mediate actor outputs before committing shared state.

12. **[LACUNA: Safe Agents as Recursive Program Holes](https://arxiv.org/abs/2605.28617)**
   - **Authors:** Yaoyu Zhao, Yichen Xu, Oliver Bračevac et al. (6 authors) | **Venue:** 2026 | `arXiv:2605.28617` (2026-05-27, `cs.AI`)
   - **Takeaway:** Models every agent action as a typed recursive program hole `agent[T](task)` statically verified for types, capabilities, and data-flow bounds before execution.

13. **[$\lambda_A$: A Typed Lambda Calculus for LLM Agent Composition](https://arxiv.org/abs/2604.11767)**
   - **Authors:** Qin Liu | **Venue:** 2026 | `arXiv:2604.11767` (2026-04-13, `cs.PL`)
   - **Takeaway:** Presents lambda_A, a Coq-mechanized typed lambda calculus with oracle calls, bounded ReAct fixpoints, and mutable environments that embeds five major agent frameworks and detects structural config bugs across 835 GitHub repos.

14. **[The LLMbda Calculus: AI Agents, Conversations, and Information Flow](https://arxiv.org/abs/2602.20064)**
   - **Authors:** Zac Garby, Andrew D. Gordon, David Sands | **Venue:** 2026 | `arXiv:2602.20064` (2026-02-23, `cs.PL`)
   - **Takeaway:** Defines a call-by-value agent lambda calculus with forkable conversations and dynamic IFC labels, proving probabilistic noninterference in Lean over an executable harness.

15. **[Anka: A Domain-Specific Language for Reliable LLM Code Generation](https://arxiv.org/abs/2512.23214)**
   - **Authors:** Saif Khalfan Saif Al Mazrouei | **Venue:** 2025 | `arXiv:2512.23214` (2025-12-29, `cs.CL`)
   - **Takeaway:** Designs Anka, an explicit, low-ambiguity DSL for data pipelines that zero-shot LLMs learn in-context with 99.9% parse validity and a +40pp multi-step accuracy gain over Python.

16. **[Transduction is All You Need for Structured Data Workflows](https://arxiv.org/abs/2508.15610)**
   - **Authors:** Alfio Gliozzo, Naweed Khan, Christodoulos Constantinides et al. (7 authors) | **Venue:** 2025 | `arXiv:2508.15610` (2025-08-21, `cs.AI`)
   - **Takeaway:** Introduces Agentics, a data-centric paradigm embedding LLM agents inside algebraic data types composed via typed logical transductions between schemas.

17. **[Type-Driven Prompt Programming: From Typed Interfaces to a Calculus of Constraints](https://arxiv.org/abs/2508.12475)**
   - **Authors:** Abhijit Paul | **Venue:** TyDe 2025 (ICFP Workshop), 2025 | `arXiv:2508.12475` (2025-08-17, `cs.PL`)
   - **Takeaway:** Surveys typed prompt programming systems and outlines Lambda Prompt, a dependently typed calculus with probabilistic refinements and constraint-preserving optimizations for prompt compilers.

18. **[Quasar: A Programming Language Specialized for LLM Code Actions](https://arxiv.org/abs/2506.12202)**
   - **Authors:** Stephen Mell, Botong Zhang, David Mell et al. (8 authors) | **Venue:** COLM 2026, 2025 | `arXiv:2506.12202` (2025-06-13, `cs.PL`)
   - **Takeaway:** Introduces Quasar, a programming language specialized for LLM code actions that separates internal logic from effect-annotated external tool calls to enable access control, autoparallelization, and conformal uncertainty tracking.

19. **[AutoPDL: Automatic Prompt Optimization for LLM Agents](https://arxiv.org/abs/2504.04365)**
   - **Authors:** Claudio Spiess, Mandana Vaziri, Louis Mandel, Martin Hirzel | **Venue:** AutoML 2025 Methods Track, 2025 | `arXiv:2504.04365` (2025-04-06, `cs.LG`)
   - **Takeaway:** Frames agentic prompt optimization as source-to-source compilation over PDL programs, searching jointly over agentic patterns and emitting human-editable PDL (+9.2pp accuracy).

20. **[Pel, A Programming Language for Orchestrating AI Agents](https://arxiv.org/abs/2505.13453)**
   - **Authors:** Behnam Mohammadi | **Venue:** 2025 | `arXiv:2505.13453` (2025-04-03, `cs.PL`)
   - **Takeaway:** Proposes a minimal homoiconic Lisp-family orchestration language enforcing capability control directly at the constrained-decoding grammar level with REPeL restarts.

21. **[PDL: A Declarative Prompt Programming Language](https://arxiv.org/abs/2410.19135)**
   - **Authors:** Mandana Vaziri, Louis Mandel, Claudio Spiess, Martin Hirzel | **Venue:** 2024 | `arXiv:2410.19135` (2024-10-24, `cs.AI`)
   - **Takeaway:** Introduces IBM's YAML-based declarative prompt language keeping prompt text explicit while composing model calls, tool invocations, JSON-Schema checks, and control flow.

22. **[Statically Contextualizing Large Language Models with Typed Holes](https://arxiv.org/abs/2409.00921)**
   - **Authors:** Andrew Blinn, Xiang Li, June Hyung Kim, Cyrus Omar | **Venue:** OOPSLA 2024, 2024 | `arXiv:2409.00921` (2024-09-02, `cs.PL`)
   - **Takeaway:** Integrates LLMs with Hazel's typed-hole live language server and proposes ChatLSP to supply token-efficient, semantically local static type and binding context during code synthesis.

23. **[Toward Programming Languages for Reasoning: Humans, Symbolic Systems, and AI Agents](https://arxiv.org/abs/2407.06356)**
   - **Authors:** Mark Marron | **Venue:** 2024 | `arXiv:2407.06356` (2024-07-08, `cs.PL`)
   - **Takeaway:** Argues that humans, symbolic tools, and AI agents share the same semantic-reasoning bottleneck and proposes radical language simplification via the Bosque platform to eliminate reasoning anti-features.

24. **[APPL: A Prompt Programming Language for Harmonious Integration of Programs and Large Language Model Prompts](https://arxiv.org/abs/2406.13161)**
   - **Authors:** Honghua Dong, Qidong Su, Yubo Gao et al. (8 authors) | **Venue:** 2024 | `arXiv:2406.13161` (2024-06-19, `cs.AI`)
   - **Takeaway:** Embeds lexical prompt scopes, automatic context accumulation, asynchronous future parallelism, and deterministic trace replay natively into Python.

25. **[MTP: A Meaning-Typed Language Abstraction for AI-Integrated Programming](https://arxiv.org/abs/2405.08965)**
   - **Authors:** Jayanaka L. Dantanarayana, Yiping Kang, Kugesan Sivasothynathan et al. (9 authors) | **Venue:** OOPSLA 2025, 2025 | `arXiv:2405.08965` (2024-05-14, `cs.PL`)
   - **Takeaway:** Introduces Meaning-Typed Programming in Jac (by llm()), extracting semantic intent from AST types and names via MT-IR to cut LOC by 45% and speed completion by 3.2x.

26. **[Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030)**
   - **Authors:** Xingyao Wang, Yangyi Chen, Lifan Yuan et al. (7 authors) | **Venue:** ICML 2024, 2024 | `arXiv:2402.01030` (2024-02-01, `cs.CL`)
   - **Takeaway:** Proposes CodeAct, consolidating LLM agent tool use and multi-turn environment interaction into executable Python code actions rather than rigid JSON/text formats for up to 20% higher task success.

27. **[SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104)**
   - **Authors:** Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie et al. (12 authors) | **Venue:** NeurIPS 2024, 2024 | `arXiv:2312.07104` (2023-12-12, `cs.AI`)
   - **Takeaway:** Co-designs a multi-call structured generation DSL with RadixAttention prefix-tree KV-cache reuse and compressed FSM decoding for up to 6.4x higher throughput.

28. **[DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714)**
   - **Authors:** Omar Khattab, Arnav Singhvi, Paridhi Maheshwari et al. (13 authors) | **Venue:** ICLR 2024, 2024 | `arXiv:2310.03714` (2023-10-05, `cs.CL`)
   - **Takeaway:** Reframes LLM pipelines as declarative graphs of typed signatures and parameterized modules compiled automatically via teleprompter optimizers against target metrics.

29. **[AskIt: Unified Programming Interface for Programming with Large Language Models](https://arxiv.org/abs/2308.15645)**
   - **Authors:** Katsumi Okuda, Saman Amarasinghe | **Venue:** CGO 2024, 2023 | `arXiv:2308.15645` (2023-08-29, `cs.PL`)
   - **Takeaway:** Introduces AskIt, a TypeScript/Python DSL unifying direct LLM task invocation and LLM-driven code generation through type-guided output control and template-based function definitions.

30. **[Prompting Is Programming: A Query Language for Large Language Models](https://arxiv.org/abs/2212.06094)**
   - **Authors:** Luca Beurer-Kellner, Marc Fischer, Martin Vechev | **Venue:** PLDI 2023, 2023 | `arXiv:2212.06094` (2022-12-12, `cs.CL`)
   - **Takeaway:** Introduces Language Model Programming (LMP) and LMQL, compiling declarative where constraints and control flow into eager token masks cutting API costs by 26-85%.

### 2. Token Efficiency, Syntax Design & Empirical PL-for-LLM Studies (23 papers)

31. **[AgentScript-Eval: Benchmarking LLMs and Agents for Code Generation in an Enterprise DSL](https://arxiv.org/abs/2611.13183)**
   - **Authors:** Dipin Khati, Shubham Mehrotra, Bin Bi et al. (8 authors) | **Venue:** NeurIPS 2026 Workshop (AABA4ET), 2026 | `arXiv:2611.13183` (2026-11-09, `cs.SE`)
   - **Takeaway:** Benchmarks 100 tasks in Salesforce's unseen AgentScript DSL: all models score 0% zero-shot from scratch, while compile-edit loops (~2x gain) and crisp docs dominate.

32. **[FlowPlan: Reducing the Token Cost of Coding Agents with Abstraction-Guided Planning and Verification](https://arxiv.org/abs/2611.13241)**
   - **Authors:** Melika Sepidband, Jiho Shin, Song Wang, Hadi Hemmati | **Venue:** 2026 | `arXiv:2611.13241` (2026-11-09, `cs.SE`)
   - **Takeaway:** Reduces coding-agent token consumption by 24-68% across SWE-bench and SecBench without hurting resolution rates by planning and verifying edits over per-function control- and data-flow graph deltas.

33. **[DSL-Bench: Evaluating and Explaining LLM Code Generation Across Domain-Specific Languages](https://arxiv.org/abs/2611.05168)**
   - **Authors:** Zihan Zhou, Mingxi Ye, Yan Gao et al. (5 authors) | **Venue:** 2026 | `arXiv:2611.05168` (2026-11-03, `cs.SE`)
   - **Takeaway:** Evaluates 7 LLMs across 18 executable DSLs with syntax and semantic oracles, finding 31.4% syntax vs. 11.6% semantic pass rates with 77% of variance driven by DSL knowledge demand rather than model choice.

34. **[LangChoiceBench: Measuring and Explaining Programming-Language Choice in LLMs](https://arxiv.org/abs/2608.06041)**
   - **Authors:** Lukas Twist, Twm Stone, Helen Yannakoudakis, Jie M. Zhang | **Venue:** EACL 2027, 2026 | `arXiv:2608.06041` (2026-08-06, `cs.SE`)
   - **Takeaway:** Benchmarks 25 LLMs across 28 project areas where Python is a poor default, revealing pervasive automatic Python over-selection, 'phantom evidence' rationalizations, and reasoning-implementation contradictions.

35. **[The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](https://arxiv.org/abs/2607.22807)**
   - **Authors:** Zixuan Wu, Carolyn Jane Anderson, Arjun Guha | **Venue:** 2026 | `arXiv:2607.22807` (2026-07-24, `cs.SE`)
   - **Takeaway:** Full-trajectory analysis across Python, Java, Rust, and OCaml proving total token cost is dominated by failed compile-edit loops rather than surface code verbosity.

36. **[Beyond Text Editing: Algebraic Manipulation of Source Code](https://arxiv.org/abs/2607.18742)**
   - **Authors:** Kevin Pulo | **Venue:** ICSME 2026, 2026 | `arXiv:2607.18742` (2026-07-21, `cs.SE`)
   - **Takeaway:** Proposes source code algebra using composable algebraic transformation operators instead of text diffs, cutting cross-file refactoring token cost by 1-2 orders of magnitude.

37. **[Do programming languages still matter to your AI coding agent teammate? Evidence at scale from chess engines](https://arxiv.org/abs/2606.13763)**
   - **Authors:** Mathieu Acher, Jean-Marc Jézéquel | **Venue:** 2026 | `arXiv:2606.13763` (2026-06-11, `cs.SE`)
   - **Takeaway:** Evaluates coding agents building 34 chess engines across 17 languages, showing agents are polyglot yet language choice still governs performance, cost, and verification rigor.

38. **[Frontier Coding Agents Use Metaprogramming to Adapt to Unfamiliar Programming Languages](https://arxiv.org/abs/2606.10933)**
   - **Authors:** Aman Sharma, Sushrut Thorat, Paras Chopra | **Venue:** 2026 | `arXiv:2606.10933` (2026-06-09, `cs.AI`)
   - **Takeaway:** Discovers frontier coding agents avoid authoring unfamiliar esoteric syntax directly, instead writing Python code generators debugged against the target interpreter.

39. **[Type-Error Ablation and AI Coding Agents](https://arxiv.org/abs/2606.01522)**
   - **Authors:** Shriram Krishnamurthi, Matthew Flatt | **Venue:** 2026 | `arXiv:2606.01522` (2026-06-01, `cs.PL`)
   - **Takeaway:** Controlled type-error ablations prove agents repair code better with more detailed compiler diagnostics (such as full unification stacks), overturning terse human-factors rules.

40. **[Syntax Without Semantics: Teaching Large Language Models to Code in an Unseen Language](https://arxiv.org/abs/2605.15607)**
   - **Authors:** Vinayshekhar Bannihatti Kumar, Disha Makhija, Manoj Ghuhan Arivazhagan, Rashmi Gangadharaiah | **Venue:** COLM 2026, 2026 | `arXiv:2605.15607` (2026-05-15, `cs.CL`)
   - **Takeaway:** Evaluates frontier and fine-tuned models on PyLang, a minimal language absent from pretraining, uncovering an 'implementation fidelity gap' where models learn syntax and select correct algorithms yet trail Python by up to 19%.

41. **[AI Coding Agents Need Better Compiler Remarks](https://arxiv.org/abs/2604.13927)**
   - **Authors:** Akash Deo, Simone Campanoni, Tommy McMichen | **Venue:** CoDAIM 2026, 2026 | `arXiv:2604.13927` (2026-04-15, `cs.PL`)
   - **Takeaway:** Shows ambiguous human-oriented compiler optimization remarks induce semantic hallucinations, whereas structured machine-actionable remarks achieve a 3.3x higher success rate.

42. **[Compact Constraint Encoding for LLM Code Generation: An Empirical Study of Token Economics and Constraint Compliance](https://arxiv.org/abs/2604.07192)**
   - **Authors:** Hanzhang Tang | **Venue:** 2026 | `arXiv:2604.07192` (2026-04-08, `cs.SE`)
   - **Takeaway:** Measures compact structured constraint headers across 11 models and 830+ runs, achieving 71% constraint-token and 25-30% total-prompt savings with unchanged compliance while counter-intuitive constraints remain brittle.

43. **[CODESTRUCT: Code Agents over Structured Action Spaces](https://arxiv.org/abs/2604.05407)**
   - **Authors:** Myeongsoo Kim, Joe Hsu, Dingmin Wang et al. (6 authors) | **Venue:** ACL 2026, 2026 | `arXiv:2604.05407` (2026-04-07, `cs.AI`)
   - **Takeaway:** Replaces line-matching text diffs with syntax-validated AST edits, raising SWE-Bench Verified Pass@1 by 1.2-5.0% while cutting token use by 12-38%.

44. **[Tokka-Bench: Evaluating Tokenizers Across 100 Natural and 20 Programming Languages](https://arxiv.org/abs/2610.08794)**
   - **Authors:** Ben Gubler | **Venue:** 2026 | `arXiv:2610.08794` (2026-03-25, `cs.CL`)
   - **Takeaway:** Benchmarks seven BPE tokenizers across 100 natural and 20 programming languages, finding frontier tokenizers have largely converged on PL tokenization efficiency.

45. **[CangjieBench: Benchmarking LLMs on a Low-Resource General-Purpose Programming Language](https://arxiv.org/abs/2603.14501)**
   - **Authors:** Junhang Cheng, Fang Liu, Jia Li et al. (6 authors) | **Venue:** ESEM 2026, 2026 | `arXiv:2603.14501` (2026-03-15, `cs.SE`)
   - **Takeaway:** Evaluates direct, syntax-constrained, RAG, and agentic generation on the low-resource general-purpose language Cangjie (248 tasks), finding syntax constraints optimize cost-accuracy while agents maximize accuracy at high token cost.

46. **[EsoLang-Bench: Evaluating Genuine Reasoning in Large Language Models via Esoteric Programming Languages](https://arxiv.org/abs/2603.09678)**
   - **Authors:** Aman Sharma, Paras Chopra | **Venue:** 2026 | `arXiv:2603.09678` (2026-03-10, `cs.AI`)
   - **Takeaway:** Introduces EsoLang-Bench across five Turing-complete esoteric languages, showing frontier models drop from 100% in Python/JS to 0-11% on identical algorithms outside their pretraining distribution.

47. **[Bridging the Knowledge Void: Inference-time Acquisition of Unfamiliar Programming Languages for Coding Tasks](https://arxiv.org/abs/2602.06976)**
   - **Authors:** Chen Shen, Wei Cheng, Jingyue Yang et al. (6 authors) | **Venue:** 2026 | `arXiv:2602.06976` (2026-01-16, `cs.CL`)
   - **Takeaway:** Investigates Inference-time Language Acquisition via ILA-agent, equipping LLMs with documentation-exploration and execution-verification tools to master the unfamiliar statically typed language Cangjie.

48. **[ShortCoder: Knowledge-Augmented Syntax Optimization for Token-Efficient Code Generation](https://arxiv.org/abs/2601.09703)**
   - **Authors:** Sicong Liu, Yanxian Huang, Mingwei Liu et al. (9 authors) | **Venue:** 2026 | `arXiv:2601.09703` (2026-01-14, `cs.SE`)
   - **Takeaway:** Combines ten AST-preserving Python simplification rules with ShorterCodeBench and conciseness-aware fine-tuning for 18.1-37.8% generation-efficiency gains.

49. **[Token Sugar: Making Source Code Sweeter for LLMs through Token-Efficient Shorthand](https://arxiv.org/abs/2512.08266)**
   - **Authors:** Zhensu Sun, Chengran Yang, Xiaoning Du et al. (6 authors) | **Venue:** ASE 2025, 2025 | `arXiv:2512.08266` (2025-12-09, `cs.SE`)
   - **Takeaway:** Mines 799 high-frequency token-heavy code idioms into reversible shorthand, yielding up to 15.1% source compression and 11.2% generation-token savings.

50. **[LLMs Lean on Priors, Not Programming Language Semantics](https://arxiv.org/abs/2510.03415)**
   - **Authors:** Aditya Thimmaiah, Jiyang Zhang, Jayanth Srinivasa et al. (5 authors) | **Venue:** ICML 2026, 2025 | `arXiv:2510.03415` (2025-10-03, `cs.PL`)
   - **Takeaway:** Introduces PLSemanticsBench to test small-step and K semantics execution under mutated operators, showing frontier LLM accuracy plunges 40-60pp when supplied formal semantics conflict with pretrained priors.

51. **[Programming Language Confusion: When Code LLMs Can't Keep their Languages Straight](https://arxiv.org/abs/2503.13620)**
   - **Authors:** Micheline Bénédicte Moumoula, Serge Lionel Nikiema, Abdoul Kader Kabore et al. (5 authors) | **Venue:** SANER 2026, 2025 | `arXiv:2503.13620` (2025-03-17, `cs.SE`)
   - **Takeaway:** Identifies and measures Programming Language Confusion across 10 LLMs and six datasets, showing systematic defaults toward Python, cross-syntax drift (C#/Java), and amplification under quantization.

52. **[AI Coders Are Among Us: Rethinking Programming Language Grammar Towards Efficient Code Generation](https://arxiv.org/abs/2404.16333)**
   - **Authors:** Zhensu Sun, Xiaoning Du, Zhou Yang et al. (5 authors) | **Venue:** ISSTA 2024, 2024 | `arXiv:2404.16333` (2024-04-25, `cs.SE`)
   - **Takeaway:** Introduces AI-oriented AST-isomorphic grammar via SimPy, reducing Python token usage by 10.4-13.5% with lossless round-tripping.

53. **[Compiler generated feedback for Large Language Models](https://arxiv.org/abs/2403.14714)**
   - **Authors:** Dejan Grubisic, Chris Cummins, Volker Seeker, Hugh Leather | **Venue:** 2024 | `arXiv:2403.14714` (2024-03-18, `cs.PL`)
   - **Takeaway:** Evaluates feeding compiler verification and instruction-count feedback back to an LLM optimizing LLVM IR code size, finding modest gains over -Oz compared to multi-sample generation.

### 3. Formal Verification, Type-Directed & Proof-Carrying Agent Coding (38 papers)

#### 3A. Constrained, Type-Directed & Semantic Decoding (19 papers)

54. **[AGDecode: Semantic Attribute Grammar Derivatives for Safety-Constrained Decoding of Large Language Models](https://arxiv.org/abs/2610.36105)**
   - **Authors:** Rajan Maghera, Asher Tempest Arya, Aren A. Babikian et al. (5 authors) | **Venue:** 2026 | `arXiv:2610.36105` (2026-10-26, `cs.SE`)
   - **Takeaway:** Introduces AGDecode, a Rocq-mechanized semantic constrained decoding framework using attribute-grammar derivatives over partial ASTs discharged by SMT/CHC solvers to guarantee null-pointer and div-by-zero safety.

55. **[Semantic Prefix Oracles for LLM Decoding: Contracts and Differential Validation](https://arxiv.org/abs/2609.35425)**
   - **Authors:** Paul Kronlund-Drouault | **Venue:** 2026 | `arXiv:2609.35425` (2026-09-28, `cs.PL`)
   - **Takeaway:** Executes declarative semantic scope and typing rules during Earley parsing under formally validated safe-pruning contracts (+15.2pt over syntax-only decoding).

56. **[Learning Context-Free Grammars for Grammar-Constrained Decoding via Declarative Agentic Programming with Guarantees](https://arxiv.org/abs/2608.05493)**
   - **Authors:** Kevin Cheang, Geoff Hulette, Rahul Kumar et al. (8 authors) | **Venue:** 2026 | `arXiv:2608.05493` (2026-08-06, `cs.PL`)
   - **Takeaway:** Introduces Autogrammar, an LTL-constrained declarative agent that automatically learns high-precision CFGs for low-resource enterprise DSLs from execution traces to power grammar-constrained decoding.

57. **[Decode-Time Grammars: Constrained LLM Generation over a Refinement Order of Grammar Fragments](https://arxiv.org/abs/2607.18357)**
   - **Authors:** Shuoming Zhang, Ruiyuan Xu, Haofeng Li et al. (10 authors) | **Venue:** 2026 | `arXiv:2607.18357` (2026-07-20, `cs.PL`)
   - **Takeaway:** Dynamically instantiates environment-indexed grammar fragments as declarations appear, proving No-Ghost soundness to eliminate hallucinated symbols in low-resource DSLs.

58. **[The Alignment Problem in Constrained Code Generation](https://arxiv.org/abs/2606.21619)**
   - **Authors:** Matteo Biagiola, Jahrim Gabriele Cesario, Luca Di Grazia et al. (5 authors) | **Venue:** 2026 | `arXiv:2606.21619` (2026-06-19, `cs.SE`)
   - **Takeaway:** Demonstrates empirically across seven LLMs that incomplete syntax/type constrainers push models into low-probability regions and can slash functional correctness by up to 97% versus unconstrained decoding.

59. **[Projectional Decoding: Towards Semantic-Aware LLM Generation](https://arxiv.org/abs/2605.30054)**
   - **Authors:** Boqi Chen, José Antonio Hernández López, Aren A. Babikian | **Venue:** FSE 2026, 2026 | `arXiv:2605.30054` (2026-05-28, `cs.SE`)
   - **Takeaway:** Adapts projectional editing to LLM decoding by maintaining a live partial semantic graph alongside text for incremental semantic validation and early pruning.

60. **[TypePilot: Leveraging the Scala Type System for Secure LLM-generated Code](https://arxiv.org/abs/2510.11151)**
   - **Authors:** Alexander Sternfeld, Andrei Kucharavy, Ljiljana Dolamic | **Venue:** 2025 | `arXiv:2510.11151` (2025-10-13, `cs.CL`)
   - **Takeaway:** Presents TypePilot, an agentic pipeline pairing Scala's static type system with Stainless formal verification to systematically prevent input-validation and injection bugs in LLM-generated code.

61. **[Learning to Guarantee Type Correctness in Code Generation through Type-Guided Program Synthesis](https://arxiv.org/abs/2510.10216)**
   - **Authors:** Zhechong Huang, Zhao Zhang, Ruyi Ji et al. (9 authors) | **Venue:** 2025 | `arXiv:2510.10216` (2025-10-11, `cs.PL`)
   - **Takeaway:** Introduces TyFlow, representing code as type-derivation-isomorphic synthesis decision sequences so language models internalize type reasoning rather than relying solely on external rejection masking.

62. **[Correctness-Guaranteed Code Generation via Constrained Decoding](https://arxiv.org/abs/2508.15866)**
   - **Authors:** Lingxiao Li, Salar Rahili, Yiwei Zhao | **Venue:** COLM 2025, 2025 | `arXiv:2508.15866` (2025-08-20, `cs.PL`)
   - **Takeaway:** Introduces a dynamic Tree of Parsers (ToP) context-sensitive constrained decoder enforcing scoping, typing, and runtime API invariants for one-shot correct code generation in strongly typed sLua.

63. **[Type-Constrained Code Generation with Language Models](https://arxiv.org/abs/2504.09246)**
   - **Authors:** Niels Mündler, Jingxuan He, Hao Wang et al. (6 authors) | **Venue:** PLDI 2025, 2025 | `arXiv:2504.09246` (2025-04-12, `cs.LG`)
   - **Takeaway:** Enforces static TypeScript type soundness during decoding via prefix automata and type-inhabitation search, cutting compilation errors by over half.

64. **[CRANE: Reasoning with constrained LLM generation](https://arxiv.org/abs/2502.09061)**
   - **Authors:** Debangshu Banerjee, Tarun Suresh, Shubham Ugare et al. (5 authors) | **Venue:** ICML 2025, 2025 | `arXiv:2502.09061` (2025-02-13, `cs.PL`)
   - **Takeaway:** Explains theoretically why overly restrictive grammars degrade LLM reasoning and introduces CRANE to augment grammars with reasoning windows, improving constrained accuracy by up to 10pp.

65. **[Flexible and Efficient Grammar-Constrained Decoding](https://arxiv.org/abs/2502.05111)**
   - **Authors:** Kanghee Park, Timothy Zhou, Loris D'Antoni | **Venue:** 2025 | `arXiv:2502.05111` (2025-02-07, `cs.CL`)
   - **Takeaway:** Introduces a flexible CFG constrained-decoding algorithm cutting offline grammar-tokenizer preprocessing time by 17.7x while preserving state-of-the-art online token masking speed.

66. **[XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models](https://arxiv.org/abs/2411.15100)**
   - **Authors:** Yixin Dong, Charlie F. Ruan, Yaxing Cai et al. (7 authors) | **Venue:** MLSys 2025, 2025 | `arXiv:2411.15100` (2024-11-22, `cs.CL`)
   - **Takeaway:** Splits vocabulary into precheckable context-independent tokens and persistent-stack context-dependent tokens overlapped with GPU execution for up to 100x speedup.

67. **[IterGen: Iterative Semantic-aware Structured LLM Generation with Backtracking](https://arxiv.org/abs/2410.07295)**
   - **Authors:** Shubham Ugare, Rohan Gumaste, Tarun Suresh et al. (5 authors) | **Venue:** ICLR 2025, 2025 | `arXiv:2410.07295` (2024-10-09, `cs.SE`)
   - **Takeaway:** Maps grammar symbols directly to the KV cache so programs step forward and backward across AST non-terminals mid-generation when semantic checks fail.

68. **[Grammar-Aligned Decoding](https://arxiv.org/abs/2405.21047)**
   - **Authors:** Kanghee Park, Jiayu Wang, Taylor Berg-Kirkpatrick et al. (5 authors) | **Venue:** NeurIPS 2024, 2024 | `arXiv:2405.21047` (2024-05-31, `cs.AI`)
   - **Takeaway:** Proves greedy per-token grammar masking distorts conditional LLM probabilities and introduces ASAp to converge to the true grammar-conditioned distribution.

69. **[SynCode: LLM Generation with Grammar Augmentation](https://arxiv.org/abs/2403.01632)**
   - **Authors:** Shubham Ugare, Tarun Suresh, Hangoo Kang et al. (5 authors) | **Venue:** TMLR 2025, 2025 | `arXiv:2403.01632` (2024-03-03, `cs.LG`)
   - **Takeaway:** Presents a sound and complete CFG-constrained decoding framework with an offline DFA mask store removing 100% of JSON and 96.07% of Python/Go syntax errors.

70. **[Guiding LLMs The Right Way: Fast, Non-Invasive Constrained Generation](https://arxiv.org/abs/2403.06988)**
   - **Authors:** Luca Beurer-Kellner, Marc Fischer, Martin Vechev | **Venue:** ICML 2024, 2024 | `arXiv:2403.06988` (2024-02-07, `cs.LG`)
   - **Takeaway:** Introduces DOMINO, combining subword-aligned prefix trees with speculative decoding to eliminate tokenization distortion at up to ~2x speedup.

71. **[Efficient Guided Generation for Large Language Models](https://arxiv.org/abs/2307.09702)**
   - **Authors:** Brandon T. Willard, Rémi Louf | **Venue:** 2023 | `arXiv:2307.09702` (2023-07-19, `cs.CL`)
   - **Takeaway:** Formulates constrained decoding as O(1) vocabulary-indexed finite-state machine transitions (Outlines), establishing the foundation for low-latency structured generation.

72. **[Grammar Prompting for Domain-Specific Language Generation with Large Language Models](https://arxiv.org/abs/2305.19234)**
   - **Authors:** Bailin Wang, Zi Wang, Xuezhi Wang et al. (6 authors) | **Venue:** 2023 | `arXiv:2305.19234` (2023-05-30, `cs.CL`)
   - **Takeaway:** Introduces grammar prompting, having LLMs predict minimal task-specific BNF grammar subsets before generating constrained DSL programs for semantic parsing and PDDL planning.

#### 3B. Formal Verification, Vericoding & Proof-Carrying Agent Coding (19 papers)

73. **[CompCert4Lean: Porting a Verified C Compiler to Lean in Six Weeks with Parallel Coding Agents](https://arxiv.org/abs/2611.21084)**
   - **Authors:** Cong Wang, Zhiyang Chen, Fan Long, Martin Rinard | **Venue:** 2026 | `arXiv:2611.21084` (2026-11-16, `cs.PL`)
   - **Takeaway:** Ports CompCert 3.17's verified C-to-x86-64 compiler core from Rocq to Lean in six weeks using parallel coding agents, discharging all 4,908 proof obligations without project-specific axioms.

74. **[Verified but Vacuous: Three Failure Surfaces of LLM-Driven Verified Code Generation](https://arxiv.org/abs/2611.05590)**
   - **Authors:** Aditya Vempaty, Himaneesh Sompalle, Manan Tayal et al. (7 authors) | **Venue:** 2026 | `arXiv:2611.05590` (2026-11-03, `cs.AI`)
   - **Takeaway:** Separates verified code generation into verifier acceptance, syntactic spec binding, and semantic fidelity, showing a 99.1%-verified Dafny pipeline had only 1.9% non-vacuous spec-bound proofs.

75. **[Schwarz: Solver-Aware Agentic Program Verification](https://arxiv.org/abs/2608.30803)**
   - **Authors:** Jingyu Ke, Ling-I Wu, Guoqiang Li | **Venue:** 2026 | `arXiv:2608.30803` (2026-08-31, `cs.LO`)
   - **Takeaway:** Introduces Schwarz, exposing obligation-local SMT snapshots, helper-lemma hooks, and theory-aware solver policies to coding agents - solving 95.2% of verification benchmarks and 91.5% of SV-COMP tasks.

76. **[Vero: Can AI Agents Build Formally Verified Software Repositories?](https://arxiv.org/abs/2608.13522)**
   - **Authors:** Zhe Ye, Hantao Lou, Yuechun Sun et al. (11 authors) | **Venue:** 2026 | `arXiv:2608.13522` (2026-08-13, `cs.LG`)
   - **Takeaway:** Introduces Vero, the first multi-module repository-scale verified code generation benchmark (43 Lean 4 repositories with spec-audit mechanisms), where the strongest frontier agent solves 27/43.

77. **[$P^3$: Joint Program-and-Proof Planning for Verified Code Generation](https://arxiv.org/abs/2608.09277)**
   - **Authors:** Zenan Li, Ziran Yang, Peiyang Song et al. (5 authors) | **Venue:** 2026 | `arXiv:2608.09277` (2026-08-10, `cs.AI`)
   - **Takeaway:** Proposes P^3, jointly planning program structure and proof scaffolds before synthesis, lifting solve rates by 4.6-11.2pp and cutting API costs ~40% across Verina, AlgoVeri, and Lean4Commit0.

78. **[Foundational Refinement Proofs for EVM Bytecode, at the Price of Tokens](https://arxiv.org/abs/2607.26306)**
   - **Authors:** Lefteris Lazaropoulos, Zoe Paraskevopoulou | **Venue:** 2026 | `arXiv:2607.26306` (2026-07-28, `cs.PL`)
   - **Takeaway:** Builds EquiVM and the Stele spec language in Lean so LLM agents prove 35 production DeFi smart contracts (Safe, Uniswap, Compound, Morpho) directly at the compiled EVM bytecode level.

79. **[Untrusted Authors, Trusted Answers: A Calculus of Fidelity-Graded Translations](https://arxiv.org/abs/2607.14137)**
   - **Authors:** Christoph Kirsch | **Venue:** 2026 | `arXiv:2607.14137` (2026-07-10, `cs.PL`)
   - **Takeaway:** Formalizes a Lean-4-mechanized calculus of fidelity-graded program translations (`hurdy-gurdy`) allowing untrusted LLM translators to produce self-certifying answers via witness replay and verified checkers.

80. **[Automating Formal Verification with Reinforcement Learning and Recursive Inference](https://arxiv.org/abs/2605.30914)**
   - **Authors:** Max Tan | **Venue:** 2026 | `arXiv:2605.30914` (2026-05-29, `cs.LG`)
   - **Takeaway:** Studies RL from verifiable rewards (GRPO) in Dafny and decomposed verifier-guided proof search in Lean, exposing specification hacking under weak specs and lifting verified pass rates once filtered.

81. **[Verus-SpecGym: An Agentic Environment for Evaluating Specification Autoformalization](https://arxiv.org/abs/2605.26457)**
   - **Authors:** Anmol Agarwal, Natalie Neamtu, Pranjal Aggarwal et al. (9 authors) | **Venue:** 2026 | `arXiv:2605.26457` (2026-05-26, `cs.SE`)
   - **Takeaway:** Introduces Verus-SpecGym and 581 Verus spec-writing tasks validated via executable Rust specs against adversarial hacks, finding frontier agents reach 77.8% while LLM judges miss 26% of spec errors.

82. **[Methods for Formal Verification of Agent Skills: Three Layers Toward a Mechanically Checkable Capability-Containment Proof](https://arxiv.org/abs/2605.23951)**
   - **Authors:** Alfredo Metere | **Venue:** 2026 | `arXiv:2605.23951` (2026-05-09, `cs.AI`)
   - **Takeaway:** Applies proof-carrying code directly to reusable agent skill manifests (SKILL.md), combining abstract interpretation, refinement types, and Z3 into capability-containment proofs.

83. **[Intent Formalization: A Grand Challenge for Reliable Coding in the Age of AI Agents](https://arxiv.org/abs/2603.17150)**
   - **Authors:** Shuvendu K. Lahiri | **Venue:** 2026 | `arXiv:2603.17150` (2026-03-17, `cs.SE`)
   - **Takeaway:** Identifies translating informal human intent into validated formal specifications without circularity as the decisive reliability bottleneck once proofs scale.

84. **[Agentic Verification of Software Systems](https://arxiv.org/abs/2511.17330)**
   - **Authors:** Haoxin Tu, Huan Zhao, Yahui Song et al. (6 authors) | **Venue:** FSE 2026, 2026 | `arXiv:2511.17330` (2025-11-21, `cs.SE`)
   - **Takeaway:** Introduces AutoRocq, an autonomous agent interacting iteratively with the Rocq proof assistant to verify SV-COMP benchmarks and Linux kernel modules.

85. **[A benchmark for vericoding: formally verified program synthesis](https://arxiv.org/abs/2509.22908)**
   - **Authors:** Sergiu Bursuc, Theodore Ehrenborg, Shaowei Lin et al. (13 authors) | **Venue:** 2025 | `arXiv:2509.22908` (2025-09-26, `cs.SE`)
   - **Takeaway:** Coins vericoding across 12,504 specs (Dafny 82%, Verus/Rust 44%, Lean 27%) and tracks DafnyBench jumping from 68% to 96% within one year.

86. **[VERINA: Benchmarking Verifiable Code Generation](https://arxiv.org/abs/2505.23135)**
   - **Authors:** Zhe Ye, Zhengxu Yan, Jingxuan He et al. (6 authors) | **Venue:** 2025 | `arXiv:2505.23135` (2025-05-29, `cs.LG`)
   - **Takeaway:** 189-task Lean benchmark evaluating joint code, spec, and proof generation, exposing the proof-automation cliff in dependent-type systems.

87. **[AlphaVerus: Bootstrapping Formally Verified Code Generation through Self-Improving Translation and Treefinement](https://arxiv.org/abs/2412.06176)**
   - **Authors:** Pranjal Aggarwal, Bryan Parno, Sean Welleck | **Venue:** 2024 | `arXiv:2412.06176` (2024-12-09, `cs.LG`)
   - **Takeaway:** Bootstraps Verus/Rust programs via translation, verifier-guided tree search (Treefinement), and misalignment filters that block specification reward hacking.

88. **[AutoVerus: Automated Proof Generation for Rust Code](https://arxiv.org/abs/2409.13082)**
   - **Authors:** Chenyuan Yang, Xuheng Li, Md Rakib Hossain Misu et al. (13 authors) | **Venue:** OOPSLA 2025, 2025 | `arXiv:2409.13082` (2024-09-19, `cs.SE`)
   - **Takeaway:** Orchestrates a multi-agent LLM proof network for Rust/Verus, proving >90% of 150 non-trivial Rust verification tasks automatically.

89. **[DafnyBench: A Benchmark for Formal Software Verification](https://arxiv.org/abs/2406.08467)**
   - **Authors:** Chloe Loughridge, Qinyi Sun, Seth Ahrenbach et al. (10 authors) | **Venue:** 2024 | `arXiv:2406.08467` (2024-06-12, `cs.SE`)
   - **Takeaway:** Benchmarks LLM proof-hint and invariant synthesis across 750+ Dafny programs (~53k LOC), establishing the baseline metric for verifier-guided proof loops.

90. **[Towards Neural Synthesis for SMT-Assisted Proof-Oriented Programming](https://arxiv.org/abs/2405.01787)**
   - **Authors:** Saikat Chakraborty, Gabriel Ebner, Siddharth Bhat et al. (7 authors) | **Venue:** ICSE 2025, 2024 | `arXiv:2405.01787` (2024-05-03, `cs.PL`)
   - **Takeaway:** Releases up to 940K LOC (54K definitions) of production F* programs and proofs with a fragment checker, showing type-based retrieval and fine-tuned smaller models rival GPT-4 on SMT-assisted synthesis.

91. **[Clover: Closed-Loop Verifiable Code Generation](https://arxiv.org/abs/2310.17807)**
   - **Authors:** Chuyue Sun, Ying Sheng, Oded Padon, Clark Barrett | **Venue:** 2023 | `arXiv:2310.17807` (2023-10-26, `cs.AI`)
   - **Takeaway:** Checks triangular consistency across Dafny code, formal specs, and docstrings via SMT proofs and reconstruction checks with 0% false positives on adversarial incorrect code.

### 4. Agent Capability, Effect Management, Information-Flow & Sandboxing (26 papers)

92. **[Airlock: Robust Sandboxing and Governance of Rogue Agents](https://arxiv.org/abs/2611.31010)**
   - **Authors:** Sina Abdollahi, Amir Al Sadi, Marios Kogias et al. (8 authors) | **Venue:** 2026 | `arXiv:2611.31010` (2026-11-23, `cs.CR`)
   - **Takeaway:** Introduces Airlock, pairing each agent VM with an Arm-CCA hardware-isolated Airlock VM that mediates all storage/network I/O without host involvement and produces tamper-proof audit logs.

93. **[Sightline: Calibrated Data-Flow Summaries for LLM-Integrated Applications](https://arxiv.org/abs/2611.26221)**
   - **Authors:** Zihao Xu, Yuekang Li, Ruitao Feng, Haifeng Shen | **Venue:** 2026 | `arXiv:2611.26221` (2026-11-19, `cs.PL`)
   - **Takeaway:** Proves in Lean 4 that prompt placeholders flow to transformer outputs only via attention reads and builds Sightline to prune 44-66% of spurious IFC taint labels across NL/PL boundaries in one forward pass.

94. **[Tether: Verified Stateful Policy Engine for System-Level Monitoring of Agents](https://arxiv.org/abs/2611.25599)**
   - **Authors:** Meghana Aparna Sistla, Alaia Solko-Breslin, Somesh Jha et al. (5 authors) | **Venue:** 2026 | `arXiv:2611.25599` (2026-11-19, `cs.CR`)
   - **Takeaway:** Presents Tether, executing agent shell actions in ephemeral sandboxes to infer syscall semantics and enforce Lean-4-verified stateful IFC and access policies with 100% attack blocking and <5% false positives.

95. **[Guarding the Kingdom of Skill-Based Agents in the AI Dynasty of Computation: Control-Flow Integrity for Agent Skills](https://arxiv.org/abs/2611.24185)**
   - **Authors:** Bonan Ruan, Yuhao Sun, Jiahao Liu et al. (6 authors) | **Venue:** 2026 | `arXiv:2611.24185` (2026-11-18, `cs.CR`)
   - **Takeaway:** Introduces SkillCFI, compiling procedural agent skills into deterministic runtime CFI contracts that block all 240 tested order/validation violations and reject unenforceable public skills with diagnostic guidance.

96. **[On the Relative Security of Prompt Injection: Mechanised Definitions, Defences and Verdicts for LLM Agents](https://arxiv.org/abs/2611.11506)**
   - **Authors:** Brijesh Dongol | **Venue:** 2026 | `arXiv:2611.11506` (2026-11-08, `cs.CR`)
   - **Takeaway:** Adapts relative security from speculative execution into PlanTERS (mechanized in Isabelle/HOL), proving a fence theorem and analyzing budgets, approvals, loops, and dual-LLM defenses against prompt injection.

97. **[The Limits of Information-Flow Control Enforcement for Agentic Systems](https://arxiv.org/abs/2611.10395)**
   - **Authors:** Jonathan Gregory, Kyle Domico, Kunyang Li et al. (5 authors) | **Venue:** 2026 | `arXiv:2611.10395` (2026-11-07, `cs.CR`)
   - **Takeaway:** Quantifies how agent graph topology, scale, and tool allocation drive monotonic label creep (|rho| up to 0.96), proving system design alone cannot eliminate IFC utility loss without principled declassification.

98. **[AgentCap: Capability-Based Runtime Authorization for Secure LLM Agent Execution](https://arxiv.org/abs/2611.00729)**
   - **Authors:** Aravinda Kashyap Kabbinamakki Suresh, Peng Gao | **Venue:** NeurIPS 2026 Workshop (Agents in the Wild), 2026 | `arXiv:2611.00729` (2026-10-31, `cs.CR`)
   - **Takeaway:** Presents AgentCap, externalizing tool authorization into an MCP policy wrapper that issues short-lived, budget-bounded, strictly attenuable capability tokens achieving 0% ASR across AgentDojo and InjecAgent.

99. **[SPIDES: Information-Flow Control for Browser Agents](https://arxiv.org/abs/2610.24277)**
   - **Authors:** Egor Zverev, Juhee Kim, Leon Trampert et al. (7 authors) | **Venue:** 2026 | `arXiv:2610.24277` (2026-10-16, `cs.CR`)
   - **Takeaway:** Introduces Microsoft's SPIDES, gating browser-agent actions via element-level HTML confidentiality and integrity labels propagated across origins to achieve 0% attack success rate by design.

100. **[DelegateGuard: Purpose-Bound Capabilities for Delegated LLM Agent Workflows](https://arxiv.org/abs/2610.16005)**
   - **Authors:** Phat T. Tran-Truong, Ha Vo, Nhut Tran et al. (5 authors) | **Venue:** SecAssure@ESORICS 2026, 2026 | `arXiv:2610.16005` (2026-10-12, `cs.CR`)
   - **Takeaway:** Presents DelegateGuard, a reference monitor converting user authorization into attenuable, revocable purpose-bound capabilities across multi-agent delegation graphs with microsecond overhead.

101. **[API Secrets Should Never Become Tokens in the LLM's Vocabulary: A Threat Analysis of API Credential Handling in LLM Agent Systems and an Empirical Evaluation of a Vault-Mediated Execution Boundary](https://arxiv.org/abs/2609.33371)**
   - **Authors:** Patrick Kenney, Hadi Ahmadi, Denis Lusson et al. (5 authors) | **Venue:** 2026 | `arXiv:2609.33371` (2026-09-27, `cs.CR`)
   - **Takeaway:** Formalizes API-credential leakage through LLM contexts and evaluates a vault-mediated execution boundary where models emit opaque connector IDs while trusted infrastructure injects secrets outside the token stream.

102. **[SPA: Securing Persistent LLM Agents Across Queries with Plan-First Information-Flow Control](https://arxiv.org/abs/2608.27234)**
   - **Authors:** Dylan Girrens, Guangjing Wang | **Venue:** 2026 | `arXiv:2608.27234` (2026-08-27, `cs.CR`)
   - **Takeaway:** Introduces SPA, compiling queries into declarative-DSL plans checked under dual-lattice confidentiality/integrity IFC with label-preserving persistent artifacts to block cross-query delayed injections.

103. **[APPA: Recoverable Information-Flow Control for Real-World LLM Agents](https://arxiv.org/abs/2607.24625)**
   - **Authors:** Arseny Kravchenko, Vadim Liventsev, Innokentii Konstantinov et al. (5 authors) | **Venue:** 2026 | `arXiv:2607.24625` (2026-07-27, `cs.CR`)
   - **Takeaway:** Solves monotone taint poisoning at MCP gateways via gradual security typing and disposable tainted child trajectories exiting strictly through schema-attested channels.

104. **[Capability Gates Are Not Authorization: Confused-Deputy Failures in LLM Agent Frameworks](https://arxiv.org/abs/2606.28679)**
   - **Authors:** David Mellafe Zuvic | **Venue:** 2026 | `arXiv:2606.28679` (2026-06-27, `cs.CR`)
   - **Takeaway:** Audits LangChain, LlamaIndex, and Stripe Agent Toolkit to show capability gating lacks fail-closed argument authorization, introducing ScopeGate's five-stage deterministic tool-call authorization gate.

105. **[Token Budgets: An Empirical Catalog of 63 LLM-Agent Budget-Overrun Incidents, with an Affine-Typed Rust Mitigation as a Case Study](https://arxiv.org/abs/2606.04056)**
   - **Authors:** Sajjad Khan | **Venue:** 2026 | `arXiv:2606.04056` (2026-06-02, `cs.SE`)
   - **Takeaway:** Catalogs 63 production LLM-agent budget-overrun incidents across 21 frameworks and demonstrates an affine-typed Rust budget library rejecting double-spend and delegation-fanout races at compile time.

106. **[Sandlock: Confining AI Agent Code with Unprivileged Linux Primitives](https://arxiv.org/abs/2605.26298)**
   - **Authors:** Cong Wang, Yusheng Zheng | **Venue:** 2026 | `arXiv:2605.26298` (2026-05-25, `cs.CR`)
   - **Takeaway:** Designs an unprivileged Linux sandbox (~5ms startup) pairing static kernel policies with HTTP-level supervision, TOCTOU-safe execve inspection, and reversible filesystem effects.

107. **[Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents](https://arxiv.org/abs/2604.23374)**
   - **Authors:** Yuandao Cai, Wensheng Tang, Cheng Wen, Shengchao Qin | **Venue:** 2026 | `arXiv:2604.23374` (2026-04-25, `cs.CR`)
   - **Takeaway:** Exposes implicit semantic taint and cross-session memory leaks that evade syntactic IFC, introducing NeuroTaint and the 400-scenario TaintBench.

108. **[Tracking Capabilities for Safer Agents](https://arxiv.org/abs/2603.00991)**
   - **Authors:** Martin Odersky, Yaoyu Zhao, Yichen Xu et al. (5 authors) | **Venue:** CAIS 2026 (Best Paper), 2026 | `arXiv:2603.00991` (2026-03-01, `cs.AI`)
   - **Takeaway:** Demonstrates Scala 3 Capture Checking (EPFL TACIT) as a zero-trust agent harness statically enforcing lexical capability tracking and local purity around secrets.

109. **[Trustworthy Agentic AI Requires Deterministic Architectural Boundaries](https://arxiv.org/abs/2602.09947)**
   - **Authors:** Manish Bhattarai, Minh Vu | **Venue:** 2026 | `arXiv:2602.09947` (2026-02-10, `cs.CR`)
   - **Takeaway:** Argues probabilistic alignment cannot guarantee authorization over flat token streams and proposes the Trinity Defense Architecture combining action calculus, IFC, and privilege separation.

110. **[Enforcing Temporal Constraints for LLM Agents](https://arxiv.org/abs/2512.23738)**
   - **Authors:** Adharsh Kamath, Sishen Zhang, Calvin Xu et al. (6 authors) | **Venue:** 2025 | `arXiv:2512.23738` (2025-12-25, `cs.PL`)
   - **Takeaway:** Presents Agent-C, compiling formal temporal action-ordering policies from a DSL into first-order logic checked by an SMT solver during constrained decoding to achieve 100% policy conformance.

111. **[Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837)**
   - **Authors:** Luca Beurer-Kellner, Beat Buesser, Ana-Maria Creţu et al. (14 authors) | **Venue:** 2025 | `arXiv:2506.08837` (2025-06-10, `cs.LG`)
   - **Takeaway:** Systematizes six architectural defense patterns (including Dual LLM, Plan-Then-Execute, and Code-Then-Execute) and analyzes security-vs.-utility trade-offs.

112. **[Securing AI Agents with Information-Flow Control](https://arxiv.org/abs/2505.23643)**
   - **Authors:** Manuel Costa, Boris Köpf, Aashish Kolluri et al. (9 authors) | **Venue:** 2025 | `arXiv:2505.23643` (2025-05-29, `cs.CR`)
   - **Takeaway:** Formalizes dynamic confidentiality/integrity lattice IFC for LLM planners in Microsoft's FIDES with selective variable hiding.

113. **[ACE: A Security Architecture for LLM-Integrated App Systems](https://arxiv.org/abs/2504.20984)**
   - **Authors:** Evan Li, Tushin Mallick, Evan Rose et al. (6 authors) | **Venue:** NDSS 2026, 2026 | `arXiv:2504.20984` (2025-04-29, `cs.CR`)
   - **Takeaway:** Synthesizes an abstract plan strictly from trusted user intent, statically verifies IFC constraints over the concrete app plan, and enforces runtime capability barriers.

114. **[Progent: Securing AI Agents with Privilege Control](https://arxiv.org/abs/2504.11703)**
   - **Authors:** Tianneng Shi, Jingxuan He, Zhun Wang et al. (7 authors) | **Venue:** 2025 | `arXiv:2504.11703` (2025-04-16, `cs.CR`)
   - **Takeaway:** Defines a programmable least-privilege policy DSL over tool calls and uses an SMT solver to enforce monotonic privilege confinement on dynamic policy updates.

115. **[Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813)**
   - **Authors:** Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan et al. (10 authors) | **Venue:** 2025 | `arXiv:2503.18813` (2025-03-24, `cs.CR`)
   - **Takeaway:** Introduces CaMeL, compiling trusted user queries into restricted Python plans with value-level provenance capabilities while isolating untrusted data in a Quarantined LLM.

116. **[Prompt Flow Integrity to Prevent Privilege Escalation in LLM Agents](https://arxiv.org/abs/2503.15547)**
   - **Authors:** Juhee Kim, Woohyuk Choi, Byoungyoung Lee | **Venue:** 2025 | `arXiv:2503.15547` (2025-03-17, `cs.CR`)
   - **Takeaway:** Introduces Prompt Flow Integrity (PFI), applying control-flow-integrity principles via agent isolation, untrusted-data sanitization, and privilege-escalation guardrails to secure tool-using agents.

117. **[IsolateGPT: An Execution Isolation Architecture for LLM-Based Agentic Systems](https://arxiv.org/abs/2403.04960)**
   - **Authors:** Yuhao Wu, Franziska Roesner, Tadayoshi Kohno et al. (5 authors) | **Venue:** NDSS 2025, 2025 | `arXiv:2403.04960` (2024-03-08, `cs.CR`)
   - **Takeaway:** Introduces a hub-and-spoke execution-isolation architecture separating untrusted third-party LLM extensions into isolated spokes mediated by a privileged hub.

### 5. Surveys, Vision Papers, Workshops & Foundational AOP Classics (19 works)

#### 5A. Foundational Agent-Oriented Programming (AOP) Classics (3 works)

118. **[Programming Multi-Agent Systems in AgentSpeak using Jason](https://onlinelibrary.wiley.com/doi/book/10.1002/9780470061848)**
   - **Authors:** Rafael H. Bordini, Jomi Fred Hübner, Michael Wooldridge | **Venue:** John Wiley & Sons (Book), 2007
   - **Takeaway:** Definitive reference on practical BDI programming in Jason, including provenance-annotated beliefs, speech acts, and plan-failure recovery.

119. **[AgentSpeak(L): BDI Agents Speak Out in a Logical Computable Language](https://link.springer.com/chapter/10.1007/BFb0031845)**
   - **Authors:** Anand S. Rao | **Venue:** MAAMAW 1996 (Springer LNAI), 1996
   - **Takeaway:** Operationalizes Belief-Desire-Intention (BDI) modal logic into an executable reactive-plan programming language.

120. **[Agent-oriented programming](https://www.sciencedirect.com/science/article/pii/0004370293900349)**
   - **Authors:** Yoav Shoham | **Venue:** Artificial Intelligence 60(1):51-92, 1993
   - **Takeaway:** Founding paper of AOP introducing AGENT-0, mentalistic agent state (beliefs, capabilities, commitments), and speech-act communication protocols.

#### 5B. Modern Surveys & Vision Papers (16 papers)

121. **[Responsibility Boundaries for Agentic Systems: A Comparative Evaluation of Probabilistic Agentic Programming](https://arxiv.org/abs/2610.33312)**
   - **Authors:** Khadim Lo, Soukaina Alaoui Ismaili, Jean-Sébastien Dessureault | **Venue:** 2026 | `arXiv:2610.33312` (2026-10-23, `cs.SE`)
   - **Takeaway:** Compares Probabilistic Agentic Programming (Touba) against classical AOP/BDI and workflow languages across seven dimensions, formalizing a mediation kernel connecting mandate, authority, effects, and evidence.

122. **[Agents as Software: A Programming Languages Agenda for Agent Reliability](https://arxiv.org/abs/2609.32198)**
   - **Authors:** Shraddha Barke, Adithya Murali | **Venue:** Onward! at SPLASH 2026, 2026 | `arXiv:2609.32198` (2026-09-26, `cs.PL`)
   - **Takeaway:** Sets out an Onward! 2026 programming-languages research agenda recasting scattered prompts, tools, memories, and traces as programmable software artifacts that can be specified, checked, and monitored.

123. **[Agentic Software: How AI Agents Are Restructuring the Software Paradigm](https://arxiv.org/abs/2606.05608)**
   - **Authors:** Zhenfeng Cao | **Venue:** 2026 | `arXiv:2606.05608` (2026-06-04, `cs.SE`)
   - **Takeaway:** Distinguishes traditional deterministic software from agentic software, where code becomes a dynamically synthesized resource and humans act as intent architects.

124. **[From Human Interfaces to Agent Interfaces: Rethinking Software Design in the Age of AI-Native Systems](https://arxiv.org/abs/2603.20300)**
   - **Authors:** Shaolin Wang, Yi Mei, Haoyang Che et al. (6 authors) | **Venue:** 2026 | `arXiv:2603.20300` (2026-03-19, `cs.SE`)
   - **Takeaway:** Formalizes the shift from human GUIs/APIs to machine-interpretable, composable agent interfaces built around invocable capabilities.

125. **[The Attack and Defense Landscape of Agentic AI: A Comprehensive Survey](https://arxiv.org/abs/2603.11088)**
   - **Authors:** Juhee Kim, Xiaoyuan Liu, Zhun Wang et al. (7 authors) | **Venue:** USENIX Security 2026, 2026 | `arXiv:2603.11088` (2026-03-11, `cs.CR`)
   - **Takeaway:** SoK-style security map of agentic attacks (tool misuse, memory poisoning, multi-agent propagation) and system/language defenses (IFC, capabilities, sandboxing).

126. **[The New Compiler Stack: A Survey on the Synergy of LLMs and Compilers](https://arxiv.org/abs/2601.02045)**
   - **Authors:** Shuoming Zhang, Jiacheng Zhao, Qiuchu Yu et al. (7 authors) | **Venue:** CCF Transactions on High Performance Computing, 2026 | `arXiv:2601.02045` (2026-01-05, `cs.PL`)
   - **Takeaway:** Maps bidirectional LLM-compiler synergy and identifies hybrid neuro-symbolic compiler stacks (LLM proposals checked by deterministic compiler verifiers) as the viable path forward.

127. **[Integrating Machine Learning into Belief-Desire-Intention Agents: Current Advances and Open Challenges](https://arxiv.org/abs/2510.20641)**
   - **Authors:** Andrea Agiollo, Andrea Omicini | **Venue:** 2025 | `arXiv:2510.20641` (2025-10-23, `cs.AI`)
   - **Takeaway:** Systematizes 98 papers embedding ML/LLMs inside classical BDI rational agent loops for stronger explainability, verifiability, and safety.

128. **[Toward Agentic Software Engineering Beyond Code: Framing Vision, Values, and Vocabulary](https://arxiv.org/abs/2510.19692)**
   - **Authors:** Rashina Hoda | **Venue:** ICSE 2026 AGENT Workshop, 2026 | `arXiv:2510.19692` (2025-10-22, `cs.SE`)
   - **Takeaway:** Proposes shared socio-technical vocabulary, values, and human-agent accountability principles for Agentic Software Engineering beyond raw code generation.

129. **[Beyond Pipelines: A Survey of the Paradigm Shift toward Model-native Agentic AI](https://arxiv.org/abs/2510.16720)**
   - **Authors:** Jitao Sang, Jinlin Xiao, Jiarun Han et al. (8 authors) | **Venue:** 2025 | `arXiv:2510.16720` (2025-10-19, `cs.AI`)
   - **Takeaway:** Analyzes the structural tension between externally scripted agent orchestration DSLs and outcome-driven RL models that internalize planning, tool use, and memory.

130. **[Contemporary Agent Technology: LLM-Driven Advancements vs Classic Multi-Agent Systems](https://arxiv.org/abs/2509.02515)**
   - **Authors:** Costin Bădică, Amelia Bădică, Maria Ganzha et al. (7 authors) | **Venue:** 2025 | `arXiv:2509.02515` (2025-09-02, `cs.MA`)
   - **Takeaway:** Compares modern LLM agent frameworks against three decades of classical MAS/AOP (BDI, FIPA-ACL, commitments, norms), showing what modern stacks rediscover or omit.

131. **[AI Agentic Programming: A Survey of Techniques, Challenges, and Opportunities](https://arxiv.org/abs/2508.11126)**
   - **Authors:** Huanting Wang, Jingzhi Gong, Huawei Zhang et al. (5 authors) | **Venue:** 2025 | `arXiv:2508.11126` (2025-08-15, `cs.SE`)
   - **Takeaway:** Surveys 141+ papers on autonomous coding agents, cataloging context management, tool/compiler feedback loops, and execution grounding frontiers.

132. **[Position Paper: Programming Language Techniques for Bridging LLM Code Generation Semantic Gaps](https://arxiv.org/abs/2507.09135)**
   - **Authors:** Yalong Du, Chaozheng Wang, Huaijin Wang | **Venue:** 2025 | `arXiv:2507.09135` (2025-07-12, `cs.SE`)
   - **Takeaway:** Argues that closing LLM code generation's syntactic and semantic reliability gaps requires principled integration of structured program representations, static analysis, and formal verification.

133. **[Agentic AI Software Engineers: Programming with Trust](https://cacm.acm.org/opinion/agentic-ai-software-engineers-programming-with-trust/)**
   - **Authors:** Abhik Roychoudhury, Corina Pasareanu, Michael Pradel, Baishakhi Ray | **Venue:** Communications of the ACM (May 2026), 2026 | `arXiv:2502.13767` (2025-02-19, `cs.SE`)
   - **Takeaway:** Positions programming with trust (combining coding agents with static analysis, testing, and formal verification) as software engineering's defining post-scale challenge.

134. **[The Ann Arbor Architecture for Agent-Oriented Programming](https://arxiv.org/abs/2502.09903)**
   - **Authors:** Wei Dong | **Venue:** 2025 | `arXiv:2502.09903` (2025-02-14, `cs.AI`)
   - **Takeaway:** Reexamines LLM prompting through automata theory, proposing the Ann Arbor Architecture for agent-oriented programming over the unified natural-and-formal languages accepted by LMs.

135. **[A Survey on LLM-based Code Generation for Low-Resource and Domain-Specific Programming Languages](https://arxiv.org/abs/2410.03981)**
   - **Authors:** Sathvik Joel, Jie JW Wu, Fatemeh H. Fard | **Venue:** ACM TOSEM, 2024 | `arXiv:2410.03981` (2024-10-04, `cs.SE`)
   - **Takeaway:** Systematically surveys 111 studies on LLM code generation for low-resource programming languages and DSLs, categorizing dataset curation, evaluation metrics, and six performance-improvement strategies.

136. **[Automatic Programming: Large Language Models and Beyond](https://arxiv.org/abs/2405.02213)**
   - **Authors:** Michael R. Lyu, Baishakhi Ray, Abhik Roychoudhury et al. (5 authors) | **Venue:** ACM TOSEM 2025, 2025 | `arXiv:2405.02213` (2024-05-03, `cs.SE`)
   - **Takeaway:** Argues trustworthy automatic programming requires tightly coupling LLMs with static program analysis, automated program repair, and formal specifications.

---

## Part 2: Essays, Manifestos & Technical Posts (16 Works)

1. **[The Dual LLM pattern for building AI assistants that can resist prompt injection](https://simonwillison.net/2023/Apr/25/dual-llm-pattern/)** - *Simon Willison (Apr 25, 2023)*  
   Proposes privilege separation between a Privileged LLM (plans/tools) and a tool-less Quarantined LLM handling untrusted text via symbolic handles; conceptual ancestor of CaMeL, FIDES, and LLMbda.

2. **[Prompts are Programs](https://blog.sigplan.org/2024/10/22/prompts-are-programs/)** - *Tommy Guy, Peli de Halleux, Reshabh K Sharma, Ben Zorn (Oct 22, 2024, ACM SIGPLAN Blog)*  
   Calls on the PL community to treat LLM prompts as first-class programs requiring static typing, modularity, versioned specs, testing, and compilers.

3. **[The lethal trifecta for AI agents: private data, untrusted content, and external communication](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)** - *Simon Willison (Jun 16, 2025)*  
   Articulates the foundational agent security invariant driving PL-level capability and information-flow isolation architectures.

4. **[AI Models Need a Virtual Machine](https://blog.sigplan.org/2025/08/29/ai-models-need-a-virtual-machine/)** - *Shraddha Barke, Betül Durak, Dan Grossman, Peli de Halleux, Emre Kıcıman, Reshabh K Sharma, Ben Zorn (Aug 29, 2025, ACM SIGPLAN Blog)*  
   Argues ad-hoc agent harnesses must evolve into a standardized governed Virtual Machine providing OS-grade isolation, access control, and portability around LLM inference.

5. **[Programming Languages in the Age of AI Agents](https://alexn.org/blog/2025/11/16/programming-languages-in-the-age-of-ai-agents/)** - *Alexandru Nedelcu (Nov 16, 2025)*  
   Counters Python-monoculture fears by arguing expressive static type systems (Scala 3, Rust, Haskell) shrink agent feedback loops and dramatically boost post-compile confidence.

6. **[Prediction: AI will make formal verification go mainstream](https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html)** - *Martin Kleppmann (Dec 8, 2025)*  
   Predicts LLMs will invert formal-methods economics by automating proof labor while incorruptible proof assistants replace manual line-by-line code review.

7. **[A Language For Agents](https://lucumr.pocoo.org/2026/2/9/a-language-for-agents/)** - *Armin Ronacher (Feb 9, 2026)*  
   Explains why falling coding costs weaken ecosystem moats and enumerates concrete agent-friendly PL traits (local reasoning, greppable context-free syntax, `Result` types, minimal diffs) vs. anti-patterns (heavy macros, barrel files).

8. **[AI Agents: What Would Be the Best Programming Language for LLMs?](https://akitaonrails.com/en/2026/02/09/ai-agents-best-programming-language-for-llms/)** - *Fabio Akita (Feb 9, 2026)*  
   Contrasts human ergonomics with LLM optimality, concluding an ideal LLM language resembles an explicit, strongly typed, immutable AST-like representation blending S-expression uniformity with Rust/OCaml/Lean static guarantees.

9. **[Programming languages for AI](https://blog.ploeh.dk/2026/03/30/programming-languages-for-ai/)** - *Mark Seemann (Mar 30, 2026)*  
   Rebuts the notion that LLMs should emit assembly directly, arguing high-level languages provide portability plus indispensable mechanical guardrails ("constraints liberate").

10. **[Repositories Are Human/Agent Knowledge Factories](https://blog.sigplan.org/2026/04/21/repositories-are-human-agent-knowledge-factories/)** - *Peli de Halleux, Don Syme, Ben Zorn (Apr 21, 2026, ACM SIGPLAN Blog)*  
    Based on a ~90% agent-authored verification framework, argues repositories must become structured human-agent knowledge bases with machine-readable invariants and verification loops.

11. **[Evolving programming languages in the AI era](https://dashbit.co/blog/evolving-ai-era)** - *José Valim (Sep 24, 2026, Dashbit Blog)*  
    Identifies three shifts in PL priorities for coding agents: stronger compiler guarantees over typing convenience, queryable program databases over interactive LSPs, and rich runtime observability over step-debuggers.

12. **[LLMs are making formal software verification feasible at a much larger scale](https://www.anthropic.com/research/formal-verification)** - *Keane Lucas et al., Anthropic Frontier Red Team & Theorem (2026)*  
    Documents production formal verification of memory/crash safety at the compiled RISC-V assembly level across 123 open-source libraries (239 entry points), finding bugs missed by trillions of tests.

13. **[What's going on with program verification?](https://blog.sigplan.org/2026/11/17/whats-going-on-with-program-verification/)** - *Noam Zilberstein (Nov 17, 2026, ACM SIGPLAN Blog)*  
    Analyzes the 2026 industrial surge in AI-powered formal verification across Theorem, Harmonic, &Truth, and Anthropic.

14. **[agentlanguages.dev - Programming languages designed for AI agents to write](https://agentlanguages.dev/)** - *Community Catalog / Negroni Venture Studios (Updated Nov 23, 2026)*  
    Catalogs 52 nascent agent-designed languages and frames the field's split across syntactic/representational, verification/semantic, and orchestration camps.

15. **[What Makes a Programming Language AI-First? My Case for Clojure](https://adamtornhill.substack.com/p/what-makes-a-programming-language)** - *Adam Tornhill (Nov 24, 2026)*  
    Argues for optimizing the joint human-agent loop with Clojure's immutability, homoiconic S-expressions, compact context footprint, and instant REPL feedback.

16. **[So You Want to Build a Mainstream Formally Verifiable Language](https://danilafe.com/blog/verifiable_language/)** - *Daniel (`danilafe`) (Nov 28, 2026)*  
    Technical design guide mapping trade-offs across logical foundations (SMT vs. dependent types vs. separation logic), proof automation, specification syntax, and gradual verification adoption.
