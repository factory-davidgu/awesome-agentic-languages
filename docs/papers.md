# Annotated Bibliography: Academic Papers & Essays on Agentic Programming Languages

> **Coverage:** 70 verified academic papers & foundational works (1993-2026, concentrated in 2022-2026) and 16 verified essays, manifestos, and technical posts (2023-2026). Every entry was verified directly against its canonical primary source as of November 30, 2026.  
> **Companion docs:** [README](../README.md) | [Design Ideas](design-ideas.md) | [Comparison Matrices](comparison-matrix.md) | [Taxonomy & Disambiguation](taxonomy.md)

## Contents

- [Part 1: Academic Papers (70 Works)](#part-1-academic-papers-70-works)
  - [1. Language Designs & Calculi for LLMs and Agents (14 papers)](#1-language-designs--calculi-for-llms-and-agents-14-papers)
  - [2. Token Efficiency, Syntax Design & Empirical PL-for-LLM Studies (12 papers)](#2-token-efficiency-syntax-design--empirical-pl-for-llm-studies-12-papers)
  - [3. Formal Verification, Type-Directed & Proof-Carrying Agent Coding (19 papers)](#3-formal-verification-type-directed--proof-carrying-agent-coding-19-papers)
    - [3A. Constrained, Type-Directed & Semantic Decoding (10 papers)](#3a-constrained-type-directed--semantic-decoding-10-papers)
    - [3B. Formal Verification, Vericoding & Proof-Carrying Agent Coding (9 papers)](#3b-formal-verification-vericoding--proof-carrying-agent-coding-9-papers)
  - [4. Agent Capability, Effect Management, Information-Flow & Sandboxing (11 papers)](#4-agent-capability-effect-management-information-flow--sandboxing-11-papers)
  - [5. Surveys, Vision Papers, Workshops & Foundational AOP Classics (14 works)](#5-surveys-vision-papers-workshops--foundational-aop-classics-14-works)
    - [5A. Foundational Agent-Oriented Programming (AOP) Classics (3 works)](#5a-foundational-agent-oriented-programming-aop-classics-3-works)
    - [5B. Modern Surveys & Vision Papers (11 papers)](#5b-modern-surveys--vision-papers-11-papers)
- [Part 2: Essays, Manifestos & Technical Posts (16 Works)](#part-2-essays-manifestos--technical-posts-16-works)

---

## Part 1: Academic Papers (70 Works)

### 1. Language Designs & Calculi for LLMs and Agents (14 papers)

1. **[Prompting Is Programming: A Query Language for Large Language Models](https://arxiv.org/abs/2212.06094)**
   - **Authors:** Luca Beurer-Kellner, Marc Fischer, Martin Vechev
   - **Year / Venue:** 2023, PLDI 2023 (44th ACM SIGPLAN Conference on Programming Language Design and Implementation)
   - **Takeaway:** Introduces Language Model Programming (LMP) and LMQL, compiling declarative `where` constraints and imperative control flow into eager token masks and speculative schedules that cut API costs by 26-85%.

2. **[DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714)**
   - **Authors:** Omar Khattab, Arnav Singhvi, Paridhi Maheshwari, Zhiyuan Zhang, Keshav Santhanam, Sri Vardhamanan, Saiful Haq, Ashutosh Sharma, Thomas T. Joshi, Hanna Moazam, Heather Miller, Matei Zaharia, Christopher Potts
   - **Year / Venue:** 2024, ICLR 2024
   - **Takeaway:** Reframes LLM pipelines as declarative graphs of typed signatures and parameterized modules compiled automatically via teleprompter optimizers against target metrics.

3. **[SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104)**
   - **Authors:** Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, Cody Hao Yu, Shiyi Cao, Christos Kozyrakis, Ion Stoica, Joseph E. Gonzalez, Clark Barrett, Ying Sheng
   - **Year / Venue:** 2024, NeurIPS 2024
   - **Takeaway:** Co-designs a multi-call structured generation DSL (`gen`, `select`, `fork`, `join`) with a serving runtime featuring RadixAttention prefix-tree KV-cache reuse and compressed FSM decoding for up to 6.4x higher throughput.

4. **[MTP: A Meaning-Typed Language Abstraction for AI-Integrated Programming](https://arxiv.org/abs/2405.08965)**
   - **Authors:** Jayanaka L. Dantanarayana, Yiping Kang, Kugesan Sivasothynathan, Christopher Clarke, Baichuan Li, Savini Kashmira, Krisztian Flautner, Lingjia Tang, Jason Mars
   - **Year / Venue:** 2025, OOPSLA 2025 (PACMPL Vol. 9, OOPSLA2, Article 314)
   - **Takeaway:** Introduces Meaning-Typed Programming in Jac (`by llm()`), extracting semantic intent from AST types and names via MT-IR to cut LOC by 45% and speed task completion by 3.2x without manual prompt strings.

5. **[APPL: A Prompt Programming Language for Harmonious Integration of Programs and Large Language Model Prompts](https://arxiv.org/abs/2406.13161)**
   - **Authors:** Honghua Dong, Qidong Su, Yubo Gao, Zhaoyu Li, Yangjun Ruan, Gennady Pekhimenko, Chris J. Maddison, Xujie Si
   - **Year / Venue:** 2024, arXiv (`2406.13161`)
   - **Takeaway:** Embeds lexical prompt scopes, automatic context accumulation, asynchronous future parallelism, and deterministic trace replay natively into Python.

6. **[PDL: A Declarative Prompt Programming Language](https://arxiv.org/abs/2410.19135)**
   - **Authors:** Mandana Vaziri, Louis Mandel, Claudio Spiess, Martin Hirzel
   - **Year / Venue:** 2024, arXiv (`2410.19135`)
   - **Takeaway:** Introduces IBM's YAML-based declarative prompt language keeping prompt text explicit while composing model calls, tool invocations, JSON-Schema checks, and control flow.

7. **[AutoPDL: Automatic Prompt Optimization for LLM Agents](https://arxiv.org/abs/2504.04365)**
   - **Authors:** Claudio Spiess, Mandana Vaziri, Louis Mandel, Martin Hirzel
   - **Year / Venue:** 2025, AutoML 2025 Methods Track
   - **Takeaway:** Frames agentic prompt optimization as source-to-source compilation over PDL programs, searching jointly over agentic patterns (Zero-Shot, CoT, ReAct, ReWOO) and emitting human-editable PDL (+9.2pp average accuracy).

8. **[Pel, A Programming Language for Orchestrating AI Agents](https://arxiv.org/abs/2505.13453)**
   - **Authors:** Behnam Mohammadi
   - **Year / Venue:** 2025, arXiv (`2505.13453`)
   - **Takeaway:** Proposes a minimal homoiconic Lisp-family orchestration language enforcing capability control directly at the constrained-decoding grammar level, with static dependency auto-parallelization and Common Lisp-style REPeL restarts.

9. **[Transduction is All You Need for Structured Data Workflows](https://arxiv.org/abs/2508.15610)**
   - **Authors:** Alfio Gliozzo, Naweed Khan, Christodoulos Constantinides, Nandana Mihindukulasooriya, Nahuel Defosse, Gaetano Rossiello, Junkyu Lee
   - **Year / Venue:** 2025, arXiv (`2508.15610`)
   - **Takeaway:** Introduces Agentics, a data-centric paradigm embedding LLM agents inside algebraic data types composed via typed logical transductions between input and output schemas.

10. **[The LLMbda Calculus: AI Agents, Conversations, and Information Flow](https://arxiv.org/abs/2602.20064)**
    - **Authors:** Zac Garby, Andrew D. Gordon, David Sands
    - **Year / Venue:** 2026, arXiv (`2602.20064`)
    - **Takeaway:** Defines a call-by-value agent lambda calculus with forkable conversations and dynamic IFC labels, proving termination-insensitive probabilistic noninterference in Lean over an executable harness that blocks 1,294 of 1,296 prompt-injection attacks.

11. **[LACUNA: Safe Agents as Recursive Program Holes](https://arxiv.org/abs/2605.28617)**
    - **Authors:** Yaoyu Zhao, Yichen Xu, Oliver Bračevac, Cao Nguyen Pham, Frank Zhengqing Wu, Martin Odersky
    - **Year / Venue:** 2026, arXiv (`2605.28617`)
    - **Takeaway:** Models every agent action as a typed recursive program hole `agent[T](task)` statically verified for types, capabilities, and data-flow bounds before execution, feeding compiler errors back on rejection.

12. **[LLM-as-Code: Agentic Programming for Agent Harness](https://arxiv.org/abs/2606.15874)**
    - **Authors:** Junjia Qi, Zichuan Fu, Jingtong Gao, Wenlin Zhang, Hanyu Yan, Xian Wu, Xiangyu Zhao
    - **Year / Venue:** 2026, KDD 2026 Workshop on Agentic Software Engineering (AgenticSE)
    - **Takeaway:** Inverts agent control so an explicit host program owns deterministic looping and branching while invoking the LLM strictly as a scoped adaptive component inside a call-tree DAG whose context scales with call depth.

13. **[PPDL: LLM-Based Flows as Probabilistic Programs](https://arxiv.org/abs/2608.05234)**
    - **Authors:** Louis Mandel, Guillaume Baudart, Mandana Vaziri, Martin Hirzel
    - **Year / Venue:** 2026, ICML 2026
    - **Takeaway:** Lifts IBM's PDL into a probabilistic programming language propagating uncertainty across multi-call flows so inference-time scaling strategies (sampling, beam/tree search, voting) swap orthogonally to workflow logic.

14. **[Agent-Native by Design: A Programming Language for Agentic Applications](https://arxiv.org/abs/2611.21298)**
    - **Authors:** Jayanaka Dantanarayana, Savini Kashmira, Xiaoyu Ma, Malitha Prabhashana, Lingjia Tang, Jason Mars
    - **Year / Venue:** 2026, arXiv (`2611.21298`)
    - **Takeaway:** Extends Jac into a full Agent-Native language unifying `by llm()`, Object-Spatial graph walkers, and model-guided routing (`visit ... by llm()`), cutting AI-integration code 1.8-8.7x and unlocking compiler speculative execution.

---

### 2. Token Efficiency, Syntax Design & Empirical PL-for-LLM Studies (12 papers)

1. **[AI Coders Are Among Us: Rethinking Programming Language Grammar Towards Efficient Code Generation](https://arxiv.org/abs/2404.16333)**
   - **Authors:** Zhensu Sun, Xiaoning Du, Zhou Yang, Li Li, David Lo
   - **Year / Venue:** 2024, ISSTA 2024
   - **Takeaway:** Introduces AI-oriented AST-isomorphic grammar via `SimPy` (a losslessly round-trippable Python dialect), reducing token usage by 10.4-13.5% while preserving or improving functional accuracy.

2. **[Token Sugar: Making Source Code Sweeter for LLMs through Token-Efficient Shorthand](https://arxiv.org/abs/2512.08266)**
   - **Authors:** Zhensu Sun, Chengran Yang, Xiaoning Du, Zhou Yang, Li Li, David Lo
   - **Year / Venue:** 2025, ASE 2025
   - **Takeaway:** Mines 799 high-frequency token-heavy code idioms into reversible shorthand, yielding up to 15.1% source compression and 11.2% generation-token savings at near-identical Pass@1.

3. **[ShortCoder: Knowledge-Augmented Syntax Optimization for Token-Efficient Code Generation](https://arxiv.org/abs/2601.09703)**
   - **Authors:** Sicong Liu, Yanxian Huang, Mingwei Liu, Jiachi Chen, Ensheng Shi, Yuchi Ma, Hongyu Zhang, Yin Zhang, Yanlin Wang
   - **Year / Venue:** 2026, arXiv (`2601.09703`)
   - **Takeaway:** Combines ten AST-preserving Python simplification rules with `ShorterCodeBench` and conciseness-aware fine-tuning for 18.1-37.8% generation-efficiency gains without hurting correctness or readability.

4. **[Tokka-Bench: Evaluating Tokenizers Across 100 Natural and 20 Programming Languages](https://arxiv.org/abs/2610.08794)**
   - **Authors:** Ben Gubler
   - **Year / Venue:** 2026, arXiv (`2610.08794`)
   - **Takeaway:** Benchmarks seven BPE tokenizers across 100 natural and 20 programming languages, finding vocabulary allocation beats raw size and frontier tokenizers have largely converged on programming-language efficiency.

5. **[CODESTRUCT: Code Agents over Structured Action Spaces](https://arxiv.org/abs/2604.05407)**
   - **Authors:** Myeongsoo Kim, Joe Hsu, Dingmin Wang, Shweta Garg, Varun Kumar, Murali Krishna Ramanathan
   - **Year / Venue:** 2026, ACL 2026
   - **Takeaway:** Replaces line-matching text diffs with syntax-validated AST edits (`readCode`, `editCode`), raising SWE-Bench Verified Pass@1 by 1.2-5.0% while cutting token use by 12-38% (+20.8% on smaller models).

6. **[AI Coding Agents Need Better Compiler Remarks](https://arxiv.org/abs/2604.13927)**
   - **Authors:** Akash Deo, Simone Campanoni, Tommy McMichen
   - **Year / Venue:** 2026, CoDAIM 2026 (Workshop on Co-Design for Agentic and Multimodal AI)
   - **Takeaway:** Shows ambiguous human-oriented compiler optimization remarks induce semantic hallucinations, whereas structured machine-actionable remarks achieve a 3.3x higher agent success rate.

7. **[Type-Error Ablation and AI Coding Agents](https://arxiv.org/abs/2606.01522)**
   - **Authors:** Shriram Krishnamurthi, Matthew Flatt
   - **Year / Venue:** 2026, arXiv (`2606.01522`)
   - **Takeaway:** Controlled type-error ablations prove agents repair code better with *more* detailed compiler diagnostics (such as full unification stacks), overturning terse human-factors conventions.

8. **[Frontier Coding Agents Use Metaprogramming to Adapt to Unfamiliar Programming Languages](https://arxiv.org/abs/2606.10933)**
   - **Authors:** Aman Sharma, Sushrut Thorat, Paras Chopra
   - **Year / Venue:** 2026, arXiv (`2606.10933`)
   - **Takeaway:** Discovers frontier coding agents avoid authoring esoteric unfamiliar syntax directly, instead writing Python code generators debugged against the target interpreter.

9. **[Do programming languages still matter to your AI coding agent teammate? Evidence at scale from chess engines](https://arxiv.org/abs/2606.13763)**
   - **Authors:** Mathieu Acher, Jean-Marc Jézéquel
   - **Year / Venue:** 2026, arXiv (`2606.13763`)
   - **Takeaway:** Evaluates coding agents building 34 chess engines across 17 languages; agents are polyglot, yet language choice still strongly dictates runtime Elo performance, token cost, and verification rigor.

10. **[Beyond Text Editing: Algebraic Manipulation of Source Code](https://arxiv.org/abs/2607.18742)**
    - **Authors:** Kevin Pulo
    - **Year / Venue:** 2026, ICSME 2026 (Visions and Emerging Results Track)
    - **Takeaway:** Proposes source code algebra (SCAS) using composable algebraic transformation operators instead of text diffs, cutting cross-file refactoring token cost by 1-2 orders of magnitude.

11. **[The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](https://arxiv.org/abs/2607.22807)**
    - **Authors:** Zixuan Wu, Carolyn Jane Anderson, Arjun Guha
    - **Year / Venue:** 2026, arXiv (`2607.22807`)
    - **Takeaway:** Full-trajectory analysis across Python, Java, Rust, and OCaml proving total token cost is dominated by failed compile-edit iterations and redundant revisions rather than final code verbosity.

12. **[AgentScript-Eval: Benchmarking LLMs and Agents for Code Generation in an Enterprise DSL](https://arxiv.org/abs/2611.13183)**
    - **Authors:** Dipin Khati, Shubham Mehrotra, Bin Bi, Zhou Yu, Denys Poshyvanyk, James Zhu, Sitaram Asur, Phil L. Mui
    - **Year / Venue:** 2026, NeurIPS 2026 Workshop (AABA4ET)
    - **Takeaway:** Benchmarks 100 real tasks in Salesforce's unseen AgentScript DSL: all models score 0% zero-shot from scratch, while compile-and-edit loops (~2x gain) and crisp domain docs dominate over model scale.

---

### 3. Formal Verification, Type-Directed & Proof-Carrying Agent Coding (19 papers)

#### 3A. Constrained, Type-Directed & Semantic Decoding (10 papers)

1. **[Efficient Guided Generation for Large Language Models](https://arxiv.org/abs/2307.09702)**
   - **Authors:** Brandon T. Willard, Rémi Louf
   - **Year / Venue:** 2023, arXiv (`2307.09702`)
   - **Takeaway:** Formulates constrained decoding as O(1) vocabulary-indexed finite-state machine transitions (implemented in Outlines), laying the foundation for low-latency structured generation.

2. **[Guiding LLMs The Right Way: Fast, Non-Invasive Constrained Generation](https://arxiv.org/abs/2403.06988)**
   - **Authors:** Luca Beurer-Kellner, Marc Fischer, Martin Vechev
   - **Year / Venue:** 2024, ICML 2024 (PMLR Vol. 235)
   - **Takeaway:** Introduces DOMINO, combining subword-aligned prefix trees with speculative decoding to eliminate tokenization distortion while achieving up to ~2x speedup over unconstrained decoding.

3. **[SynCode: LLM Generation with Grammar Augmentation](https://arxiv.org/abs/2403.01632)**
   - **Authors:** Shubham Ugare, Tarun Suresh, Hangoo Kang, Sasa Misailovic, Gagandeep Singh
   - **Year / Venue:** 2024 / 2025, TMLR
   - **Takeaway:** Presents a sound and complete CFG-constrained decoding framework with an offline DFA mask store removing 100% of JSON syntax errors and 96.07% of Python/Go syntax errors.

4. **[Grammar-Aligned Decoding](https://arxiv.org/abs/2405.21047)**
   - **Authors:** Kanghee Park, Jiayu Wang, Taylor Berg-Kirkpatrick, Nadia Polikarpova, Loris D'Antoni
   - **Year / Venue:** 2024, NeurIPS 2024
   - **Takeaway:** Proves greedy per-token grammar masking distorts conditional LLM probabilities and introduces Grammar-Aligned Decoding (ASAp) to converge to the true grammar-conditioned distribution.

5. **[IterGen: Iterative Semantic-aware Structured LLM Generation with Backtracking](https://arxiv.org/abs/2410.07295)**
   - **Authors:** Shubham Ugare, Rohan Gumaste, Tarun Suresh, Gagandeep Singh, Sasa Misailovic
   - **Year / Venue:** 2025, ICLR 2025
   - **Takeaway:** Maps grammar symbols directly to the KV cache so programs can step forward and backward across AST non-terminals mid-generation whenever semantic checks fail.

6. **[XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models](https://arxiv.org/abs/2411.15100)**
   - **Authors:** Yixin Dong, Charlie F. Ruan, Yaxing Cai, Ruihang Lai, Ziyi Xu, Yilong Zhao, Tianqi Chen
   - **Year / Venue:** 2025, MLSys 2025
   - **Takeaway:** Splits vocabulary into precheckable context-independent tokens and persistent-stack context-dependent tokens overlapped with GPU execution, accelerating CFG decoding by up to 100x.

7. **[Type-Constrained Code Generation with Language Models](https://arxiv.org/abs/2504.09246)**
   - **Authors:** Niels Mündler, Jingxuan He, Hao Wang, Koushik Sen, Dawn Song, Martin Vechev
   - **Year / Venue:** 2025, PLDI 2025 (PACMPL Vol. 9, PLDI, Article 171)
   - **Takeaway:** Enforces static TypeScript type soundness during decoding via prefix automata and type-inhabitation search, cutting compilation errors by over half across synthesis, translation, and repair.

8. **[Projectional Decoding: Towards Semantic-Aware LLM Generation](https://arxiv.org/abs/2605.30054)**
   - **Authors:** Boqi Chen, José Antonio Hernández López, Aren A. Babikian
   - **Year / Venue:** 2026, FSE 2026 (Ideas, Visions and Reflections Track)
   - **Takeaway:** Adapts projectional editing to LLM decoding by maintaining a live partial semantic graph alongside text for incremental semantic validation and early pruning.

9. **[Decode-Time Grammars: Constrained LLM Generation over a Refinement Order of Grammar Fragments](https://arxiv.org/abs/2607.18357)**
   - **Authors:** Shuoming Zhang, Ruiyuan Xu, Haofeng Li, Qiuchu Yu, Yangyu Zhang, Chunwei Xia, Xiaobing Feng, Chenxi Wang, Huimin Cui, Jiacheng Zhao
   - **Year / Venue:** 2026, arXiv (`2607.18357`)
   - **Takeaway:** Dynamically instantiates environment-indexed grammar fragments (`Gamma`-slotted grammars in `gproj`) as declarations appear, proving *No-Ghost soundness* to eliminate hallucinated symbols in low-resource DSLs.

10. **[Semantic Prefix Oracles for LLM Decoding: Contracts and Differential Validation](https://arxiv.org/abs/2609.35425)**
    - **Authors:** Paul Kronlund-Drouault
    - **Year / Venue:** 2026, arXiv (`2609.35425`)
    - **Takeaway:** Executes declarative semantic scope and typing rules during Earley parsing under formally validated safe-pruning and dead-end-freedom contracts (+15.2pt over syntax-only constrained decoding).

#### 3B. Formal Verification, Vericoding & Proof-Carrying Agent Coding (9 papers)

11. **[Clover: Closed-Loop Verifiable Code Generation](https://arxiv.org/abs/2310.17807)**
    - **Authors:** Chuyue Sun, Ying Sheng, Oded Padon, Clark Barrett
    - **Year / Venue:** 2023, arXiv (`2310.17807`)
    - **Takeaway:** Checks triangular consistency across Dafny code, formal specs, and natural-language docstrings via SMT proofs and reconstruction checks, achieving 0% false positives on adversarial incorrect programs.

12. **[DafnyBench: A Benchmark for Formal Software Verification](https://arxiv.org/abs/2406.08467)**
    - **Authors:** Chloe Loughridge, Qinyi Sun, Seth Ahrenbach, Federico Cassano, Chuyue Sun, Ying Sheng, Anish Mudide, Md Rakib Hossain Misu, Nada Amin, Max Tegmark
    - **Year / Venue:** 2024, arXiv (`2406.08467`)
    - **Takeaway:** Benchmarks LLM proof-hint and invariant synthesis across 750+ Dafny programs (~53k LOC), establishing the baseline metric for verifier-guided proof loops.

13. **[AutoVerus: Automated Proof Generation for Rust Code](https://arxiv.org/abs/2409.13082)**
    - **Authors:** Chenyuan Yang, Xuheng Li, Md Rakib Hossain Misu, Jianan Yao, Weidong Cui, Yeyun Gong, Chris Hawblitzel, Shuvendu Lahiri, Jacob R. Lorch, Shuai Lu, Fan Yang, Ziqiao Zhou, Shan Lu
    - **Year / Venue:** 2025, OOPSLA 2025
    - **Takeaway:** Orchestrates a multi-agent LLM proof network for Rust/Verus (preliminary synthesis, generic refinement, verifier-error debugging), proving >90% of 150 non-trivial Rust verification tasks automatically.

14. **[AlphaVerus: Bootstrapping Formally Verified Code Generation through Self-Improving Translation and Treefinement](https://arxiv.org/abs/2412.06176)**
    - **Authors:** Pranjal Aggarwal, Bryan Parno, Sean Welleck
    - **Year / Venue:** 2024, arXiv (`2412.06176`)
    - **Takeaway:** Overcomes verified-language data scarcity by bootstrapping Verus/Rust programs via translation, verifier-guided tree search (Treefinement), and misalignment filters that block specification reward hacking.

15. **[VERINA: Benchmarking Verifiable Code Generation](https://arxiv.org/abs/2505.23135)**
    - **Authors:** Zhe Ye, Zhengxu Yan, Jingxuan He, Timothe Kasriel, Kaiyu Yang, Dawn Song
    - **Year / Venue:** 2025, arXiv (`2505.23135`)
    - **Takeaway:** 189-task Lean benchmark evaluating joint code, spec, and proof generation, revealing a sharp proof-automation gap in dependent-type systems (4.9% one-shot proof rate vs. 72.6% code correctness on o3).

16. **[A benchmark for vericoding: formally verified program synthesis](https://arxiv.org/abs/2509.22908)**
    - **Authors:** Sergiu Bursuc, Theodore Ehrenborg, Shaowei Lin, Lacramioara Astefanoaei, Ionel Emilian Chiosa, Jure Kukovec, Alok Singh, Oliver Butterley, Adem Bizid, Quinn Dougherty, Miranda Zhao, Max Tan, Max Tegmark
    - **Year / Venue:** 2025, arXiv (`2509.22908`)
    - **Takeaway:** Coins "vericoding" across 12,504 specs (Dafny 82%, Verus/Rust 44%, Lean 27%) and shows DafnyBench leaping from 68% to 96% within one year.

17. **[Agentic Verification of Software Systems](https://arxiv.org/abs/2511.17330)**
    - **Authors:** Haoxin Tu, Huan Zhao, Yahui Song, Mehtab Zafar, Ruijie Meng, Abhik Roychoudhury
    - **Year / Venue:** 2026, FSE 2026
    - **Takeaway:** Introduces AutoRocq, an autonomous agent interacting iteratively with the Rocq (Coq) proof assistant to verify SV-COMP benchmarks and Linux kernel modules without large domain-specific fine-tuning.

18. **[Intent Formalization: A Grand Challenge for Reliable Coding in the Age of AI Agents](https://arxiv.org/abs/2603.17150)**
    - **Authors:** Shuvendu K. Lahiri
    - **Year / Venue:** 2026, arXiv (`2603.17150`)
    - **Takeaway:** Identifies translating informal human intent into validated formal specifications without circularity as the decisive reliability bottleneck once code and proof generation scale.

19. **[Methods for Formal Verification of Agent Skills: Three Layers Toward a Mechanically Checkable Capability-Containment Proof](https://arxiv.org/abs/2605.23951)**
    - **Authors:** Alfredo Metere
    - **Year / Venue:** 2026, arXiv (`2605.23951`)
    - **Takeaway:** Applies proof-carrying code directly to reusable agent skill manifests (`SKILL.md`), combining abstract interpretation over an effect lattice, refinement types, and Z3 SMT into capability-containment proofs.

---

### 4. Agent Capability, Effect Management, Information-Flow & Sandboxing (11 papers)

1. **[IsolateGPT: An Execution Isolation Architecture for LLM-Based Agentic Systems](https://arxiv.org/abs/2403.04960)**
   - **Authors:** Yuhao Wu, Franziska Roesner, Tadayoshi Kohno, Ning Zhang, Umar Iqbal
   - **Year / Venue:** 2025, NDSS 2025
   - **Takeaway:** Introduces a hub-and-spoke execution-isolation architecture separating untrusted third-party LLM extensions into isolated spokes mediated by a privileged hub (<30% latency overhead on 75% of queries).

2. **[Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813)**
   - **Authors:** Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, Florian Tramèr
   - **Year / Venue:** 2025, arXiv (`2503.18813`)
   - **Takeaway:** Introduces CaMeL, compiling trusted user queries into restricted Python plans with value-level provenance capabilities while isolating untrusted data parsing in a tool-less Quarantined LLM.

3. **[Progent: Securing AI Agents with Privilege Control](https://arxiv.org/abs/2504.11703)**
   - **Authors:** Tianneng Shi, Jingxuan He, Zhun Wang, Hongwei Li, Linyu Wu, Wenbo Guo, Dawn Song
   - **Year / Venue:** 2025, arXiv (`2504.11703`)
   - **Takeaway:** Defines a programmable least-privilege policy DSL over tool calls and uses an SMT solver to enforce monotonic privilege confinement whenever dynamic policy updates are proposed.

4. **[ACE: A Security Architecture for LLM-Integrated App Systems](https://arxiv.org/abs/2504.20984)**
   - **Authors:** Evan Li, Tushin Mallick, Evan Rose, William Robertson, Alina Oprea, Cristina Nita-Rotaru
   - **Year / Venue:** 2026, NDSS 2026
   - **Takeaway:** Synthesizes an abstract plan strictly from trusted user intent, statically checks information-flow constraints over the concrete app plan, and enforces runtime capability isolation across apps.

5. **[Securing AI Agents with Information-Flow Control](https://arxiv.org/abs/2505.23643)**
   - **Authors:** Manuel Costa, Boris Köpf, Aashish Kolluri, Andrew Paverd, Mark Russinovich, Ahmed Salem, Shruti Tople, Lukas Wutschitz, Santiago Zanella-Béguelin
   - **Year / Venue:** 2025, arXiv (`2505.23643`)
   - **Takeaway:** Formalizes dynamic confidentiality/integrity lattice IFC for LLM planners in Microsoft's FIDES, adding selective variable hiding so planners route sensitive or untrusted data without seeing raw values.

6. **[Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837)**
   - **Authors:** Luca Beurer-Kellner, Beat Buesser, Ana-Maria Creţu, Edoardo Debenedetti, Daniel Dobos, Daniel Fabian, Marc Fischer, David Froelicher, Kathrin Grosse, Daniel Naeff, Ezinwanne Ozoani, Andrew Paverd, Florian Tramèr, Václav Volhejn
   - **Year / Venue:** 2025, arXiv (`2506.08837`)
   - **Takeaway:** Systematizes six architectural defense patterns (Action-Selector, Plan-Then-Execute, LLM Map-Reduce, Dual LLM, Code-Then-Execute, Context-Minimization) and analyzes their security-vs.-utility trade-offs.

7. **[Trustworthy Agentic AI Requires Deterministic Architectural Boundaries](https://arxiv.org/abs/2602.09947)**
   - **Authors:** Manish Bhattarai, Minh Vu
   - **Year / Venue:** 2026, arXiv (`2602.09947`)
   - **Takeaway:** Argues probabilistic alignment cannot guarantee authorization over flat token streams and proposes the Trinity Defense Architecture (finite action calculus, access-label IFC, perception-execution separation).

8. **[Tracking Capabilities for Safer Agents](https://arxiv.org/abs/2603.00991)**
   - **Authors:** Martin Odersky, Yaoyu Zhao, Yichen Xu, Oliver Bračevac, Cao Nguyen Pham
   - **Year / Venue:** 2026, arXiv (`2603.00991`) / CAIS 2026 Best Paper
   - **Takeaway:** Demonstrates Scala 3 Capture Checking (EPFL TACIT) as a zero-trust agent harness statically enforcing lexical capability tracking and local purity around secrets with minimal overhead.

9. **[Ghost in the Agent: Redefining Information Flow Tracking for LLM Agents](https://arxiv.org/abs/2604.23374)**
   - **Authors:** Yuandao Cai, Wensheng Tang, Cheng Wen, Shengchao Qin
   - **Year / Venue:** 2026, arXiv (`2604.23374`)
   - **Takeaway:** Exposes implicit semantic taint and cross-session memory leaks that evade syntactic IFC, introducing NeuroTaint and the 400-scenario TaintBench.

10. **[Sandlock: Confining AI Agent Code with Unprivileged Linux Primitives](https://arxiv.org/abs/2605.26298)**
    - **Authors:** Cong Wang, Yusheng Zheng
    - **Year / Venue:** 2026, arXiv (`2605.26298`)
    - **Takeaway:** Designs an unprivileged Linux sandbox (~5ms startup) pairing static kernel policies with HTTP-level supervision, TOCTOU-safe `execve` inspection, and reversible filesystem effects.

11. **[APPA: Recoverable Information-Flow Control for Real-World LLM Agents](https://arxiv.org/abs/2607.24625)**
    - **Authors:** Arseny Kravchenko, Vadim Liventsev, Innokentii Konstantinov, Ildar Iskhakov, Matvey Kukuy
    - **Year / Venue:** 2026, arXiv (`2607.24625`)
    - **Takeaway:** Solves monotone taint poisoning at MCP gateways via gradual security typing and disposable tainted child trajectories that exit strictly through schema-attested channels (0 attacks across 1,320 episodes).

---

### 5. Surveys, Vision Papers, Workshops & Foundational AOP Classics (14 works)

#### 5A. Foundational Agent-Oriented Programming (AOP) Classics (3 works)

1. **[Agent-oriented programming](https://www.sciencedirect.com/science/article/pii/0004370293900349)**
   - **Authors:** Yoav Shoham
   - **Year / Venue:** 1993, *Artificial Intelligence*, Vol. 60, Issue 1, pp. 51-92
   - **Takeaway:** Founding paper of AOP introducing AGENT-0, mentalistic agent state (beliefs, capabilities, commitments), and speech-act communication protocols.

2. **[AgentSpeak(L): BDI Agents Speak Out in a Logical Computable Language](https://link.springer.com/chapter/10.1007/BFb0031845)**
   - **Authors:** Anand S. Rao
   - **Year / Venue:** 1996, MAAMAW '96 (Springer LNAI, pp. 42-55)
   - **Takeaway:** Operationalizes Belief-Desire-Intention (BDI) modal logic into an executable reactive-plan programming language (`triggering_event : context <- body`).

3. **[Programming Multi-Agent Systems in AgentSpeak using Jason](https://onlinelibrary.wiley.com/doi/book/10.1002/9780470061848)**
   - **Authors:** Rafael H. Bordini, Jomi Fred Hübner, Michael Wooldridge
   - **Year / Venue:** 2007, John Wiley & Sons (Book, DOI `10.1002/9780470061848`)
   - **Takeaway:** Definitive reference on practical BDI programming in Jason, including provenance-annotated beliefs, speech acts, and plan-failure recovery.

#### 5B. Modern Surveys & Vision Papers (11 papers)

4. **[Automatic Programming: Large Language Models and Beyond](https://arxiv.org/abs/2405.02213)** ([ACM DL](https://dl.acm.org/doi/10.1145/3708519))
   - **Authors:** Michael R. Lyu, Baishakhi Ray, Abhik Roychoudhury, Shin Hwei Tan, Patanamon Thongtanunam
   - **Year / Venue:** 2025, *ACM Transactions on Software Engineering and Methodology (TOSEM)*
   - **Takeaway:** Argues trustworthy automatic programming requires tightly coupling LLMs with static program analysis, automated program repair, and formal specifications.

5. **[Agentic AI Software Engineers: Programming with Trust](https://cacm.acm.org/opinion/agentic-ai-software-engineers-programming-with-trust/)** ([arXiv](https://arxiv.org/abs/2502.13767))
   - **Authors:** Abhik Roychoudhury, Corina Pasareanu, Michael Pradel, Baishakhi Ray
   - **Year / Venue:** 2026, *Communications of the ACM (CACM)*, May 2026
   - **Takeaway:** Positions "programming with trust" (combining coding agents with static analysis, testing, and formal verification) as software engineering's defining post-scale challenge.

6. **[AI Agentic Programming: A Survey of Techniques, Challenges, and Opportunities](https://arxiv.org/abs/2508.11126)**
   - **Authors:** Huanting Wang, Jingzhi Gong, Huawei Zhang, Jie Xu, Zheng Wang
   - **Year / Venue:** 2025, arXiv (`2508.11126`)
   - **Takeaway:** Surveys 141+ papers on autonomous coding agents, cataloging context management, tool/compiler feedback loops, and execution grounding frontiers.

7. **[Contemporary Agent Technology: LLM-Driven Advancements vs Classic Multi-Agent Systems](https://arxiv.org/abs/2509.02515)**
   - **Authors:** Costin Bădică, Amelia Bădică, Maria Ganzha, Mirjana Ivanović, Marcin Paprzycki, Dan Selişteanu, Zofia Wrona
   - **Year / Venue:** 2025, arXiv (`2509.02515`)
   - **Takeaway:** Compares modern LLM agent frameworks against three decades of classical MAS/AOP (BDI, FIPA-ACL, commitments, norms), showing what modern stacks rediscover or omit.

8. **[Beyond Pipelines: A Survey of the Paradigm Shift toward Model-native Agentic AI](https://arxiv.org/abs/2510.16720)**
   - **Authors:** Jitao Sang, Jinlin Xiao, Jiarun Han, Jilin Chen, Xiaoyi Chen, Shuyu Wei, Yongjie Sun, Yuhang Wang
   - **Year / Venue:** 2025, arXiv (`2510.16720`)
   - **Takeaway:** Analyzes the structural tension between externally scripted agent orchestration DSLs and outcome-driven RL models that internalize planning, tool use, and memory inside weights.

9. **[Toward Agentic Software Engineering Beyond Code: Framing Vision, Values, and Vocabulary](https://arxiv.org/abs/2510.19692)**
   - **Authors:** Rashina Hoda
   - **Year / Venue:** 2026, ICSE 2026 AGENT Workshop
   - **Takeaway:** Proposes shared socio-technical vocabulary, values, and human-agent accountability principles for Agentic Software Engineering beyond raw code generation.

10. **[Integrating Machine Learning into Belief-Desire-Intention Agents: Current Advances and Open Challenges](https://arxiv.org/abs/2510.20641)**
    - **Authors:** Andrea Agiollo, Andrea Omicini
    - **Year / Venue:** 2025, arXiv (`2510.20641`)
    - **Takeaway:** Systematizes 98 papers embedding ML/LLMs inside classical BDI rational agent loops for stronger explainability, formal verifiability, and safety than ad-hoc prompt loops.

11. **[The New Compiler Stack: A Survey on the Synergy of LLMs and Compilers](https://arxiv.org/abs/2601.02045)**
    - **Authors:** Shuoming Zhang, Jiacheng Zhao, Qiuchu Yu, Chunwei Xia, Zheng Wang, Xiaobing Feng, Huimin Cui
    - **Year / Venue:** 2026, *CCF Transactions on High Performance Computing*
    - **Takeaway:** Maps bidirectional LLM-compiler synergy and identifies hybrid neuro-symbolic compiler stacks (LLM proposals checked by deterministic compiler verifiers) as the viable path forward.

12. **[The Attack and Defense Landscape of Agentic AI: A Comprehensive Survey](https://arxiv.org/abs/2603.11088)**
    - **Authors:** Juhee Kim, Xiaoyuan Liu, Zhun Wang, Shi Qiu, Bo Li, Wenbo Guo, Dawn Song
    - **Year / Venue:** 2026, USENIX Security 2026 (extended arXiv)
    - **Takeaway:** SoK-style security map of agentic attacks (tool misuse, memory poisoning, multi-agent propagation) and system/language defenses (IFC, capabilities, sandboxing).

13. **[From Human Interfaces to Agent Interfaces: Rethinking Software Design in the Age of AI-Native Systems](https://arxiv.org/abs/2603.20300)**
    - **Authors:** Shaolin Wang, Yi Mei, Haoyang Che, He Jiang, Shui Yu, Ying Gu
    - **Year / Venue:** 2026, arXiv (`2603.20300`)
    - **Takeaway:** Formalizes the shift from human GUIs/APIs to machine-interpretable, composable *agent interfaces* built around invocable capabilities.

14. **[Agentic Software: How AI Agents Are Restructuring the Software Paradigm](https://arxiv.org/abs/2606.05608)**
    - **Authors:** Zhenfeng Cao
    - **Year / Venue:** 2026, arXiv (`2606.05608`)
    - **Takeaway:** Distinguishes traditional deterministic software from *agentic software*, where code becomes a dynamically synthesized resource and humans act as *intent architects*.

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
