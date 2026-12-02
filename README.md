# Awesome AI Social Simulation [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated, multi-label index of papers, open models, datasets, platforms, and benchmarks on AI social simulation. (189 unique works.)

Each paper is tagged with 1–3 contribution categories (`Training`, `Infra`, `Dataset`, `Evaluation`, `Domain`, `Failure`, `Survey`) based on its original paper and organized into independent category pages below.

## Category Directory

| # | Category | Subcategories | Works | Full List |
| :---: | :--- | :--- | :---: | :---: |
| 1 | **[Training](#cat-training)**<br/><sub>Training, Behavioral Models & Persona Grounding</sub> | [Behavioral Foundation Models](docs/training.md#foundation-models) · [RL, Distillation & Feedback Alignment](docs/training.md#rl-alignment) · [Persona Grounding & Cognitive-State Modeling](docs/training.md#persona-state) | `44` | **[Browse →](docs/training.md)** |
| 2 | **[Infra](#cat-infra)**<br/><sub>Simulation Engines, Platforms & Sandboxes</sub> | [Society-Scale & Distributed Engines](docs/infra.md#society-scale) · [Interactive Sandboxes & Frameworks](docs/infra.md#interactive-sandboxes) | `42` | **[Browse →](docs/infra.md)** |
| 3 | **[Dataset](#cat-dataset)**<br/><sub>Datasets, Human Traces & Persona Corpora</sub> | [Real Human Interaction & Decision Traces](docs/dataset.md#interaction-traces) · [Survey, Value & Preference Corpora](docs/dataset.md#survey-preference) · [Persona, Character & Roleplay Corpora](docs/dataset.md#persona-roleplay) | `33` | **[Browse →](docs/dataset.md)** |
| 4 | **[Evaluation](#cat-evaluation)**<br/><sub>Evaluation & Benchmarks</sub> | [Individual & User-Simulator Realism](docs/evaluation.md#individual-user) · [Population & Distributional Alignment](docs/evaluation.md#population-distribution) · [Social Cognition, Theory of Mind & Strategic Games](docs/evaluation.md#social-cognition-games) · [Collective & Emergent Dynamics](docs/evaluation.md#collective-dynamics) | `74` | **[Browse →](docs/evaluation.md)** |
| 5 | **[Domain](#cat-domain)**<br/><sub>Domain Applications</sub> | [Sociology & Social Networks](docs/domain.md#sociology) · [Economics & Markets](docs/domain.md#economics) · [Psychology & Cognitive Science](docs/domain.md#psychology) · [Political Science, Governance & Law](docs/domain.md#politics-law) · [Education, Healthcare & UX](docs/domain.md#edu-clinical-ux) | `68` | **[Browse →](docs/domain.md)** |
| 6 | **[Failure](#cat-failure)**<br/><sub>Reliability, Biases & Failure Modes</sub> | [Alignment Tax & Sim2Real Gap](docs/failure.md#alignment-tax-sim2real) · [Distributional Collapse, Demographic & Cultural Biases](docs/failure.md#collapse-bias) · [Robustness, Causal Validity & Multi-Agent Pitfalls](docs/failure.md#robustness-validity) | `44` | **[Browse →](docs/failure.md)** |
| 7 | **[Survey](#cat-survey)**<br/><sub>Surveys, Positions & Methodology</sub> | [Surveys & Taxonomies](docs/survey.md#surveys-taxonomies) · [Positions & Methodological Frameworks](docs/survey.md#positions-methodology) | `23` | **[Browse →](docs/survey.md)** |

---

<a id="sec-by-year"></a>
## Chronological Index

<details>
<summary>Browse all 189 unique papers by year</summary>

#### 2026 (48)
- `2026-11` [Social Interaction Breaks Replicate Independence in Controlled-Clone LLM Agents](https://arxiv.org/abs/2611.29581) (arXiv) [`Failure`](docs/failure.md) [`Evaluation`](docs/evaluation.md)
- `2026-11` [Distributionally-Verifiable Rewards for Human-Behavior Simulation](https://arxiv.org/abs/2611.28048) (arXiv) [`Training`](docs/training.md)
- `2026-10` [S²-MAS: A Society-Scale Multi-Agent Simulation Framework with a 500-Million-Persona Resource](https://arxiv.org/abs/2610.27746) (arXiv) [`Infra`](docs/infra.md) [`Dataset`](docs/dataset.md) [`Domain`](docs/domain.md)
- `2026-10` [SPIN: Enhancing LLMs with Cognitive-Affective Personality Inference for Simulating Human Social-Psychological Behavior](https://arxiv.org/abs/2610.08328) (NeurIPS'26) [`Training`](docs/training.md) [`Domain`](docs/domain.md)
- `2026-10` [Socio-Foundation: A Model for Generalizable Individual Behavior Simulation via Hierarchical Capability Distillation](https://arxiv.org/abs/2610.08967) (arXiv) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md) [`Evaluation`](docs/evaluation.md)
- `2026-10` [MIMESIS: Learning User Simulators as Training Environments for Interactive Agents](https://arxiv.org/abs/2610.09484) (arXiv) [`Training`](docs/training.md)
- `2026-10` [Instruction-Tuned Language Models Cannot Sample from Distributions They Can Describe](https://arxiv.org/abs/2607.25292) (Findings EMNLP'26) [`Failure`](docs/failure.md)
- `2026-10` [HouseholdBench: Evaluating Large Language Models as Predictors of Household Economic Behavior](https://www.nber.org/papers/w35927) (NBER'26) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md) [`Domain`](docs/domain.md)
- `2026-10` [Cross-Centaur: Modeling Individual Decision-Making Across Psychological Tasks with Language Models](https://arxiv.org/abs/2610.23157) (EMNLP'26) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md) [`Domain`](docs/domain.md)
- `2026-10` [Context Modeling for LLM-Based Behavioral Simulation](https://aclanthology.org/2026.findings-emnlp.1306/) (Findings EMNLP'26) [`Training`](docs/training.md) [`Failure`](docs/failure.md)
- `2026-09` [When AI Meets Finance (StockAgent): Large Language Model-based Stock Trading in Simulated Real-world Environments](https://arxiv.org/abs/2407.18957) (ACM TIST'26) [`Domain`](docs/domain.md)
- `2026-09` [Understanding Reliability in LLM-based Human Behavior Simulation (ReliMap)](https://arxiv.org/abs/2609.25066) (EMNLP'26) [`Failure`](docs/failure.md) [`Evaluation`](docs/evaluation.md)
- `2026-09` [The Limits of Simulated Societies: How Post-Training and Survey Fine-Tuning Erase Cross-Cultural Variance](https://arxiv.org/abs/2609.25760) (arXiv) [`Failure`](docs/failure.md)
- `2026-09` [StudentSim: Training LLM-based Student Simulators](https://arxiv.org/abs/2609.01591) (arXiv) [`Training`](docs/training.md) [`Evaluation`](docs/evaluation.md) [`Domain`](docs/domain.md)
- `2026-09` [AnthroDial: Benchmarking LLM Anthropomorphism in Autonomous Social Interaction](https://arxiv.org/abs/2609.37853) (arXiv) [`Evaluation`](docs/evaluation.md) [`Infra`](docs/infra.md) [`Training`](docs/training.md)
- `2026-09` [AI cannot replace human participants in behavioral research](https://www.pnas.org/doi/10.1073/pnas.2611363123) (PNAS'26) [`Failure`](docs/failure.md) [`Survey`](docs/survey.md)
- `2026-08` [Shachi: A Modular, Controllable Framework for LLM-Based Agent-Based Modeling of Emergent Collective Behavior](https://arxiv.org/abs/2509.21862) (ALIFE'26) [`Infra`](docs/infra.md) [`Evaluation`](docs/evaluation.md)
- `2026-08` [PALMs: Using Multi Construct-Grounded Rationales for Modeling Population Preferences in LLMs](https://arxiv.org/abs/2608.01458) (EMNLP'26) [`Training`](docs/training.md)
- `2026-08` [Large language models can predict the results of social science experiments](https://doi.org/10.1038/s41586-026-10742-x) (Nature'26) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md)
- `2026-07` [Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity](https://arxiv.org/abs/2510.01171) (ICML'26) [`Failure`](docs/failure.md) [`Training`](docs/training.md)
- `2026-07` [LLM-Based Social Simulations Require a Boundary](https://arxiv.org/abs/2506.19806) (ICML'26) [`Survey`](docs/survey.md) [`Failure`](docs/failure.md)
- `2026-07` [AgentSociety 2: An Integrated Research Environment for Executable Social Science](https://arxiv.org/abs/2607.11895) (arXiv) [`Infra`](docs/infra.md)
- `2026-06` [OdysSim: Building Foundation Models for Human Behavior Simulation](https://arxiv.org/abs/2606.14199) (arXiv) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md) [`Evaluation`](docs/evaluation.md)
- `2026-06` [Learning User Simulators with Turing Rewards](https://arxiv.org/abs/2606.19336) (EMNLP'26) [`Training`](docs/training.md)
- `2026-06` [EduMirror: Modeling Educational Social Dynamics with Value-Driven Multi-Agent Simulation](https://arxiv.org/abs/2606.07948) (ICML'26) [`Domain`](docs/domain.md) [`Infra`](docs/infra.md)
- `2026-06` [Collective Cooperation without Individual Fidelity in LLM Agents](https://arxiv.org/abs/2606.30454) (arXiv) [`Evaluation`](docs/evaluation.md) [`Failure`](docs/failure.md)
- `2026-06` [BehaviorBench: Benchmarking Foundation Models for Behavioral Science Tasks](https://arxiv.org/abs/2606.24162) (arXiv) [`Evaluation`](docs/evaluation.md)
- `2026-05` [The Silicon Society Cookbook: Design Space of LLM-based Social Simulations](https://arxiv.org/abs/2605.00197) (arXiv) [`Survey`](docs/survey.md) [`Failure`](docs/failure.md)
- `2026-05` [The Illusion of Intervention: Your LLM-Simulated Experiment is an Observational Study](https://arxiv.org/abs/2605.20767) (arXiv) [`Failure`](docs/failure.md)
- `2026-05` [Stop Drawing Scientific Claims from LLM Social Simulations Without Robustness Audits](https://arxiv.org/abs/2605.18890) (arXiv) [`Failure`](docs/failure.md) [`Evaluation`](docs/evaluation.md)
- `2026-05` [Post-Training Makes Large Language Models Less Human-Like (Psych-201)](https://arxiv.org/abs/2605.07632) (arXiv) [`Failure`](docs/failure.md) [`Dataset`](docs/dataset.md)
- `2026-05` [Overstating Attitudes, Ignoring Networks: LLM Biases in Simulating Misinformation Susceptibility](https://arxiv.org/abs/2602.04674) (ICWSM'26) [`Failure`](docs/failure.md) [`Domain`](docs/domain.md)
- `2026-05` [Measuring and Mitigating the Distributional Gap Between Real and Simulated User Behaviors](https://arxiv.org/abs/2605.07847) (NeurIPS'26) [`Failure`](docs/failure.md) [`Evaluation`](docs/evaluation.md)
- `2026-05` [Ditto: Reinforcing Human Behavior Simulation via Verbal Feedback](https://arxiv.org/abs/2605.20506) (arXiv) [`Training`](docs/training.md) [`Evaluation`](docs/evaluation.md)
- `2026-04` [Why Are We Moral? An LLM-Based Agent Simulation Approach to Study Moral Evolution](https://arxiv.org/abs/2509.17703) (ACL'26) [`Domain`](docs/domain.md)
- `2026-04` [RealUserSim: Bridging the Reality Gap in Agent Benchmarking via Grounded User Simulation](https://arxiv.org/abs/2605.20204) (arXiv) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md) [`Failure`](docs/failure.md)
- `2026-04` [OmniBehavior: Benchmarking Large Language Models on Long-Horizon, Cross-Scenario, Heterogeneous Behavior Traces](https://arxiv.org/abs/2604.08362) (arXiv) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md) [`Failure`](docs/failure.md)
- `2026-03` [Social-R1: Towards Human-like Social Reasoning in LLMs](https://arxiv.org/abs/2603.09249) (arXiv) [`Training`](docs/training.md) [`Evaluation`](docs/evaluation.md)
- `2026-03` [Mind the Sim2Real Gap in User Simulation for Agentic Tasks (τ-USI)](https://arxiv.org/abs/2603.11245) (COLM'26) [`Failure`](docs/failure.md) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md)
- `2026-03` [HumanLM: Simulating Users with State Alignment Beats Response Imitation](https://arxiv.org/abs/2603.03303) (arXiv) [`Training`](docs/training.md) [`Evaluation`](docs/evaluation.md)
- `2026-02` [This human study did not involve human subjects: Validating LLM simulations as behavioral evidence](https://arxiv.org/abs/2602.15785) (arXiv) [`Survey`](docs/survey.md) [`Failure`](docs/failure.md)
- `2026-02` [AIvilization v0: Toward Large-Scale Artificial Social Simulation with a Unified Agent Architecture](https://arxiv.org/abs/2602.10429) (arXiv) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2026-01` [MirrorBench: A Benchmark to Evaluate Conversational User-Proxy Agents for Human-Likeness](https://arxiv.org/abs/2601.08118) (KDD'26) [`Evaluation`](docs/evaluation.md)
- `2025-10` [TwinVoice: A Multi-dimensional Benchmark Towards Digital Twins via LLM Persona Simulation](https://arxiv.org/abs/2510.25536) (Findings ACL'26) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md)
- `2025-10` [SimBench: Benchmarking the Ability of Large Language Models to Simulate Human Behaviors](https://arxiv.org/abs/2510.17516) (ICLR'26) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md) [`Failure`](docs/failure.md)
- `2025-07` [ParaStudent: Closing the Sim2Real Gap in User Simulators for AI Tutor Evaluation](https://arxiv.org/abs/2507.12674) (EMNLP'26) [`Training`](docs/training.md) [`Domain`](docs/domain.md)
- `2025-05` [PsyMem: Fine-grained Psychological Alignment and Explicit Memory Control for Advanced Role-Playing LLMs](https://arxiv.org/abs/2505.12814) (TACL'26) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md)
- `2025-03` [AlignX: From 1,000,000 Users to Every User — Scaling Up Personalized Preference for User-Level Alignment](https://arxiv.org/abs/2503.15463) (ACL'26) [`Dataset`](docs/dataset.md) [`Training`](docs/training.md)

#### 2025 (57)
- `2025-12` [TwinMarket: A Scalable Behavioral and Social Simulation for Financial Markets](https://arxiv.org/abs/2502.01506) (NeurIPS'25) [`Domain`](docs/domain.md)
- `2025-12` [SimWorld: An Open-ended Realistic Simulator for Autonomous Agents in Physical and Social Worlds](https://arxiv.org/abs/2512.01078) (arXiv) [`Infra`](docs/infra.md)
- `2025-12` [PatientSim: A Persona-Driven Simulator for Realistic Doctor-Patient Interactions](https://arxiv.org/abs/2505.17818) (NeurIPS'25 D&B Spotlight) [`Domain`](docs/domain.md) [`Infra`](docs/infra.md)
- `2025-12` [A psychometric framework for evaluating and shaping personality traits in large language models](https://doi.org/10.1038/s42256-025-01115-6) (Nature Machine Intelligence'25) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md)
- `2025-11` [Consistently Simulating Human Personas with Multi-Turn Reinforcement Learning](https://arxiv.org/abs/2511.00222) (NeurIPS'25) [`Training`](docs/training.md) [`Evaluation`](docs/evaluation.md)
- `2025-10` [The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](https://doi.org/10.1038/s41586-025-09442-9) (Nature'25) [`Domain`](docs/domain.md)
- `2025-10` [SocioBench: Modeling Human Behavior in Sociological Surveys with Large Language Models](https://arxiv.org/abs/2510.11131) (EMNLP'25) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md)
- `2025-10` [SimulatorArena: Are User Simulators Reliable Proxies for Multi-Turn Evaluation of AI Assistants?](https://arxiv.org/abs/2510.05444) (EMNLP'25) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md)
- `2025-10` [Learning to Make MISTAKEs: Modeling Incorrect Student Thinking And Key Errors](https://arxiv.org/abs/2510.11502) (arXiv) [`Domain`](docs/domain.md) [`Training`](docs/training.md)
- `2025-10` [Flipping the Dialogue: Training and Evaluating User Language Models (UserLM)](https://arxiv.org/abs/2510.06552) (arXiv) [`Training`](docs/training.md) [`Failure`](docs/failure.md)
- `2025-10` [Distribution Shift Alignment Helps LLMs Simulate Survey Response Distributions](https://arxiv.org/abs/2510.21977) (arXiv) [`Training`](docs/training.md) [`Failure`](docs/failure.md)
- `2025-09` [The threat of analytic flexibility in using large language models to simulate human data](https://arxiv.org/abs/2509.13397) (arXiv) [`Failure`](docs/failure.md)
- `2025-09` [Social World Models](https://arxiv.org/abs/2509.00559) (arXiv) [`Training`](docs/training.md)
- `2025-09` [Finetuning LLMs for Human Behavior Prediction in Social Science Experiments (Socrates & SocSci210)](https://arxiv.org/abs/2509.05830) (EMNLP'25) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md)
- `2025-08` [Sotopia-RL: Reward Design for Social Intelligence](https://arxiv.org/abs/2508.03905) (arXiv) [`Training`](docs/training.md)
- `2025-08` [On the conversational persuasiveness of GPT-4](https://doi.org/10.1038/s41562-025-02194-6) (Nature Human Behaviour'25) [`Domain`](docs/domain.md)
- `2025-07` [Uncertainty Quantification for LLM-Based Survey Simulations](https://proceedings.mlr.press/v267/huang25am.html) (ICML'25) [`Survey`](docs/survey.md) [`Evaluation`](docs/evaluation.md)
- `2025-07` [TinyTroupe: An LLM-Powered Multiagent Persona Simulation Toolkit](https://arxiv.org/abs/2507.09788) (arXiv) [`Infra`](docs/infra.md)
- `2025-07` [RLVER: Reinforcement Learning with Verifiable Emotion Rewards for Empathetic Agents](https://arxiv.org/abs/2507.03112) (arXiv) [`Training`](docs/training.md)
- `2025-07` [Playing repeated games with large language models](https://arxiv.org/abs/2305.16867) (Nature Human Behaviour'25) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md)
- `2025-07` [From the Fluency Fallacy to the Micro-to-Macro Validity Gap: Opportunities and Pitfalls of LLMs in Social Simulation](https://arxiv.org/abs/2507.19364) (arXiv) [`Survey`](docs/survey.md) [`Failure`](docs/failure.md)
- `2025-07` [Centaur: A Foundation Model to Predict and Capture Human Cognition](https://arxiv.org/abs/2410.20268) (Nature'25) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md) [`Domain`](docs/domain.md)
- `2025-07` [BIG5-CHAT: Shaping LLM Personalities Through Training on Human-Grounded Data](https://arxiv.org/abs/2410.16491) (ACL'25) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md) [`Domain`](docs/domain.md)
- `2025-07` [AgentCourt: Simulating Court with Adversarial Evolvable Lawyer Agents](https://arxiv.org/abs/2408.08089) (ACL'25 Findings) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md)
- `2025-06` [Take caution in using LLMs as human surrogates](https://www.pnas.org/doi/10.1073/pnas.2501660122) (PNAS'25) [`Failure`](docs/failure.md) [`Domain`](docs/domain.md)
- `2025-05` [YuLan-OneSim: Towards the Next Generation of Social Simulator with Large Language Models](https://arxiv.org/abs/2505.07581) (arXiv) [`Infra`](docs/infra.md)
- `2025-05` [Simulating Human-like Daily Activities with Desire-driven Autonomy](https://arxiv.org/abs/2412.06435) (ICLR'25) [`Training`](docs/training.md) [`Domain`](docs/domain.md)
- `2025-05` [Sentient Agent as a Judge (SAGE): Evaluating Higher-Order Social Cognition in Large Language Models](https://arxiv.org/abs/2505.02847) (arXiv) [`Evaluation`](docs/evaluation.md)
- `2025-05` [Mesa-LLM: LLM-Powered Agent Extension for the Mesa ABM Framework](https://github.com/mesa/mesa-llm) (Open-Source) [`Infra`](docs/infra.md)
- `2025-05` [Emergent Social Conventions and Collective Bias in LLM Populations](https://arxiv.org/abs/2410.08948) (Science Advances'25) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md)
- `2025-05` [Do as We Do, Not as You Think: the Conformity of Large Language Models](https://arxiv.org/abs/2501.13381) (ICLR'25 Oral) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md) [`Failure`](docs/failure.md)
- `2025-05` [Be.FM: Open Foundation Models for Human Behavior](https://arxiv.org/abs/2505.23058) (arXiv) [`Training`](docs/training.md) [`Evaluation`](docs/evaluation.md)
- `2025-04` [UXAgent: A System for Simulating Usability Testing of Web Design with LLM Agents](https://arxiv.org/abs/2504.09407) (CHI EA'25) [`Domain`](docs/domain.md) [`Infra`](docs/infra.md)
- `2025-04` [TrendSim: Simulating Trending Topics in Social Media Under Poisoning Attacks with LLM-based Multi-agent System](https://aclanthology.org/2025.findings-naacl.160/) (NAACL'25 Findings) [`Domain`](docs/domain.md) [`Infra`](docs/infra.md)
- `2025-04` [TeachTune: Reviewing Pedagogical Agents Against Diverse Student Profiles with Simulated Students](https://arxiv.org/abs/2410.04078) (CHI'25) [`Domain`](docs/domain.md) [`Infra`](docs/infra.md)
- `2025-04` [SOTOPIA-S4: A User-Friendly System for Flexible, Customizable, and Large-Scale Social Simulation](https://arxiv.org/abs/2504.16122) (NAACL'25) [`Infra`](docs/infra.md) [`Evaluation`](docs/evaluation.md)
- `2025-04` [SocioVerse: A World Model for Social Simulation Powered by LLM Agents and A Pool of 10 Million Real-World Users](https://arxiv.org/abs/2504.10157) (arXiv) [`Infra`](docs/infra.md) [`Dataset`](docs/dataset.md)
- `2025-04` [Simulating Classroom Education with LLM-Empowered Agents](https://arxiv.org/abs/2406.19226) (NAACL'25) [`Domain`](docs/domain.md) [`Infra`](docs/infra.md)
- `2025-04` [SimSpark: Interactive Simulation of Social Media Behaviors](https://arxiv.org/abs/2506.14476) (CSCW'25) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2025-04` [Position: LLM Social Simulations Are a Promising Research Method](https://arxiv.org/abs/2504.02234) (ICML'25) [`Survey`](docs/survey.md)
- `2025-04` [Plurals: A System for Guiding LLMs Via Simulated Social Ensembles](https://arxiv.org/abs/2409.17213) (CHI'25 Honorable Mention) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2025-04` [Human Subjects Research in the Age of Generative AI: Opportunities and Challenges of Applying LLM-Simulated Data to HCI Studies](https://doi.org/10.1145/3706599.3716299) (CHI EA'25) [`Survey`](docs/survey.md)
- `2025-04` [GenSim: A General Social Simulation Platform with Large Language Model based Agents](https://arxiv.org/abs/2410.04360) (NAACL'25 Demo) [`Infra`](docs/infra.md)
- `2025-04` [Do Large Language Models Solve the Problems of Agent-Based Modeling? A Critical Review of Generative Social Simulations](https://arxiv.org/abs/2504.03274) (arXiv) [`Survey`](docs/survey.md) [`Failure`](docs/failure.md)
- `2025-04` [Benchmarking Distributional Alignment of Large Language Models](https://aclanthology.org/2025.naacl-long.2/) (NAACL'25) [`Evaluation`](docs/evaluation.md) [`Failure`](docs/failure.md)
- `2025-03` [MultiAgentBench: Evaluating the Collaboration and Competition of LLM Agents](https://arxiv.org/abs/2503.01935) (ACL'25) [`Evaluation`](docs/evaluation.md)
- `2025-03` [LLM Generated Persona is a Promise with a Catch](https://arxiv.org/abs/2503.16527) (arXiv) [`Failure`](docs/failure.md) [`Dataset`](docs/dataset.md)
- `2025-02` [SOTOPIA-Ω: Dynamic Strategy Injection Learning and Social Instruction Following Evaluation for Social Agents](https://arxiv.org/abs/2502.15538) (ACL'25) [`Training`](docs/training.md) [`Evaluation`](docs/evaluation.md)
- `2025-02` [Large Language Models that Replace Human Participants Can Harmfully Misportray and Flatten Identity Groups](https://arxiv.org/abs/2402.01908) (Nature Machine Intelligence'25) [`Failure`](docs/failure.md)
- `2025-02` [Language Model Fine-Tuning on Scaled Survey Data for Predicting Distributions of Public Opinions (SubPOP)](https://arxiv.org/abs/2502.16761) (ACL'25) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md)
- `2025-02` [How Far are LLMs from Being Our Digital Twins? A Benchmark for Persona-Based Behavior Chain Simulation (BehaviorChain)](https://arxiv.org/abs/2502.14642) (Findings ACL'25) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md)
- `2025-02` [CoSER: Coordinating LLM-Based Persona Simulation of Established Roles](https://arxiv.org/abs/2502.09082) (ICML'25) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md) [`Evaluation`](docs/evaluation.md)
- `2025-02` [CollabLLM: From Passive Responders to Active Collaborators](https://arxiv.org/abs/2502.00640) (ICML'25) [`Training`](docs/training.md) [`Evaluation`](docs/evaluation.md)
- `2024-12` [CharacterBox: Evaluating the Role-Playing Capabilities of LLMs in Text-Based Virtual Worlds](https://arxiv.org/abs/2412.05631) (NAACL'25) [`Evaluation`](docs/evaluation.md) [`Infra`](docs/infra.md)
- `2024-09` [AgentTorch: On the Limits of Agency in Agent-Based Models](https://arxiv.org/abs/2409.10568) (AAMAS'25) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2024-07` [PersonaGym: Evaluating Persona Agents and LLMs](https://arxiv.org/abs/2407.18416) (Findings EMNLP'25) [`Evaluation`](docs/evaluation.md)
- `2024-03` [How Far Are We on the Decision-Making of LLMs? Evaluating LLMs' Gaming Ability in Multi-Agent Environments (GAMA-Bench)](https://arxiv.org/abs/2403.11807) (ICLR'25) [`Evaluation`](docs/evaluation.md)

#### 2024 (60)
- `2024-12` [Questioning the Survey Responses of Large Language Models](https://arxiv.org/abs/2306.07951) (NeurIPS'24) [`Failure`](docs/failure.md)
- `2024-12` [From Individual to Society: A Survey on Social Simulation Driven by Large Language Model-based Agents](https://arxiv.org/abs/2412.03563) (arXiv) [`Survey`](docs/survey.md)
- `2024-12` [CultureLLM: Incorporating Cultural Differences into Large Language Models](https://proceedings.neurips.cc/paper_files/paper/2024/hash/9a16935bf54c4af233e25d998b7f4a2c-Abstract-Conference.html) (NeurIPS'24) [`Training`](docs/training.md)
- `2024-11` [Systematic Biases in LLM Simulations of Debates](https://aclanthology.org/2024.emnlp-main.16/) (EMNLP'24) [`Failure`](docs/failure.md) [`Domain`](docs/domain.md)
- `2024-11` [Project Sid: Many-Agent Simulations Toward AI Civilization](https://arxiv.org/abs/2411.00114) (arXiv) [`Infra`](docs/infra.md) [`Evaluation`](docs/evaluation.md)
- `2024-11` [OASIS: Open Agent Social Interaction Simulations with One Million Agents](https://arxiv.org/abs/2411.11581) (arXiv) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2024-11` [Generative Agent Simulations of 1,000 People](https://arxiv.org/abs/2411.10109) (arXiv) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md) [`Failure`](docs/failure.md)
- `2024-11` [Designing Reliable Experiments with Generative Agent-Based Modeling: A Comprehensive Guide Using Concordia by Google DeepMind](https://arxiv.org/abs/2411.07038) (arXiv) [`Survey`](docs/survey.md)
- `2024-10` [Synthetic Replacements for Human Survey Data? The Perils of Large Language Models](https://www.cambridge.org/core/journals/political-analysis/article/synthetic-replacements-for-human-survey-data-the-perils-of-large-language-models/B92267DC26195C7F36E63EA04A47D2FE) (Political Analysis'24) [`Failure`](docs/failure.md)
- `2024-10` [OpenCity: A Scalable Platform to Simulate Urban Activities with Massive LLM Agents](https://arxiv.org/abs/2410.21286) (arXiv) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2024-10` [Measuring and Improving Persuasiveness of Large Language Models (PersuasionBench & PersuasionArena)](https://arxiv.org/abs/2410.02653) (arXiv) [`Evaluation`](docs/evaluation.md)
- `2024-10` [GLEE: A Unified Framework and Benchmark for Language-based Economic Environments](https://arxiv.org/abs/2410.05254) (arXiv) [`Evaluation`](docs/evaluation.md) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2024-10` [From Persona to Personalization: A Survey on Role-Playing Language Agents](https://arxiv.org/abs/2404.18231) (TMLR'24) [`Survey`](docs/survey.md)
- `2024-10` [ElectionSim: Massive Population Election Simulation Powered by Large Language Model Driven Agents](https://arxiv.org/abs/2410.20746) (arXiv) [`Domain`](docs/domain.md) [`Dataset`](docs/dataset.md) [`Evaluation`](docs/evaluation.md)
- `2024-10` [AI can help humans find common ground in democratic deliberation](https://doi.org/10.1126/science.adq2852) (Science'24) [`Domain`](docs/domain.md)
- `2024-08` [Y Social: an LLM-powered Social Media Digital Twin](https://arxiv.org/abs/2408.00818) (arXiv) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2024-08` [Unveiling the Truth and Facilitating Change: Towards Agent-based Large-scale Social Movement Simulation](https://arxiv.org/abs/2402.16333) (ACL'24 Findings) [`Domain`](docs/domain.md) [`Infra`](docs/infra.md) [`Evaluation`](docs/evaluation.md)
- `2024-08` [SocialBench: Sociality Evaluation of Role-Playing Conversational Agents](https://aclanthology.org/2024.findings-acl.125/) (Findings ACL'24) [`Evaluation`](docs/evaluation.md)
- `2024-08` [Put Your Money Where Your Mouth Is: Evaluating Strategic Planning and Execution of LLM Agents in an Auction Arena](https://arxiv.org/abs/2310.05746) (arXiv) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md)
- `2024-08` [Performance and biases of Large Language Models in public opinion simulation](https://www.nature.com/articles/s41599-024-03609-x) (HSSC'24) [`Failure`](docs/failure.md)
- `2024-08` [OpenToM: A Comprehensive Benchmark for Evaluating Theory-of-Mind Reasoning Capabilities of Large Language Models](https://aclanthology.org/2024.acl-long.466/) (ACL'24) [`Evaluation`](docs/evaluation.md)
- `2024-08` [Large Language Model based Multi-Agents: A Survey of Progress and Challenges](https://arxiv.org/abs/2402.01680) (IJCAI'24) [`Survey`](docs/survey.md)
- `2024-08` [EmoBench: Evaluating the Emotional Intelligence of Large Language Models](https://aclanthology.org/2024.acl-long.326/) (ACL'24) [`Evaluation`](docs/evaluation.md)
- `2024-08` [EconAgent: Large Language Model-Empowered Agents for Simulating Macroeconomic Activities](https://aclanthology.org/2024.acl-long.829/) (ACL'24) [`Domain`](docs/domain.md)
- `2024-08` [CharacterEval: A Chinese Benchmark for Role-Playing Conversational Agent Evaluation](https://aclanthology.org/2024.acl-long.638/) (ACL'24) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md)
- `2024-07` [On Generative Agents in Recommendation](https://arxiv.org/abs/2310.10108) (SIGIR'24) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2024-07` [CompeteAI: Understanding the Competition Dynamics in Large Language Model-based Agents](https://arxiv.org/abs/2310.17512) (ICML'24 Oral) [`Domain`](docs/domain.md)
- `2024-06` [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045) (arXiv) [`Evaluation`](docs/evaluation.md) [`Infra`](docs/infra.md)
- `2024-06` [Simulating Opinion Dynamics with Networks of LLM-based Agents](https://arxiv.org/abs/2311.09618) (NAACL'24 Findings) [`Domain`](docs/domain.md) [`Failure`](docs/failure.md)
- `2024-06` [Scaling Synthetic Data Creation with 1,000,000,000 Personas (PersonaHub)](https://arxiv.org/abs/2406.20094) (arXiv) [`Dataset`](docs/dataset.md)
- `2024-05` [WildChat: 1M ChatGPT Interaction Logs in the Wild](https://arxiv.org/abs/2405.01470) (ICLR'24) [`Dataset`](docs/dataset.md)
- `2024-05` [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) (ICLR'24) [`Failure`](docs/failure.md)
- `2024-05` [PATIENT-Ψ: Using Large Language Models to Simulate Patients for Training Mental Health Professionals](https://arxiv.org/abs/2405.19660) (EMNLP'24) [`Domain`](docs/domain.md) [`Training`](docs/training.md)
- `2024-05` [Limited Ability of LLMs to Simulate Human Psychological Behaviours: a Psychometric Analysis](https://arxiv.org/abs/2405.07248) (arXiv) [`Failure`](docs/failure.md) [`Domain`](docs/domain.md)
- `2024-05` [Does Writing with Language Models Reduce Content Diversity?](https://arxiv.org/abs/2309.05196) (ICLR'24) [`Failure`](docs/failure.md)
- `2024-05` [Can Generative AI improve social science?](https://www.pnas.org/doi/10.1073/pnas.2314021121) (PNAS'24) [`Survey`](docs/survey.md)
- `2024-05` [Bias Runs Deep: Implicit Reasoning Biases in Persona-Assigned LLMs](https://arxiv.org/abs/2311.04892) (ICLR'24) [`Failure`](docs/failure.md)
- `2024-05` [AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors](https://arxiv.org/abs/2308.10848) (ICLR'24) [`Infra`](docs/infra.md)
- `2024-05` [AgentClinic: a multimodal agent benchmark to evaluate AI in simulated clinical environments](https://arxiv.org/abs/2405.07960) (arXiv) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md)
- `2024-05` [Agent Hospital: A Simulacrum of Hospital with Evolvable Medical Agents](https://arxiv.org/abs/2405.02957) (arXiv) [`Domain`](docs/domain.md)
- `2024-04` [WorldValuesBench: A Large-Scale Benchmark Dataset for Multi-Cultural Value Awareness of Language Models](https://arxiv.org/abs/2404.16308) (LREC-COLING'24) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md)
- `2024-04` [The PRISM Alignment Dataset: What Participatory, Representative and Individualised Human Feedback Reveals About the Subjective and Multicultural Alignment of Large Language Models](https://arxiv.org/abs/2404.16019) (NeurIPS'24) [`Dataset`](docs/dataset.md)
- `2024-04` [Cooperate or Collapse: Emergence of Sustainable Cooperation in a Society of LLM Agents (GovSim)](https://arxiv.org/abs/2404.16698) (NeurIPS'24) [`Evaluation`](docs/evaluation.md) [`Infra`](docs/infra.md)
- `2024-04` [Automated Social Science: Language Models as Scientist and Subjects](https://arxiv.org/abs/2404.11794) (NBER'24) [`Domain`](docs/domain.md) [`Survey`](docs/survey.md)
- `2024-03` [SOTOPIA-π: Interactive Learning of Socially Intelligent Language Agents](https://aclanthology.org/2024.acl-long.698/) (ACL'24) [`Training`](docs/training.md)
- `2024-03` [Is This the Real Life? Is This Just Fantasy? The Misleading Success of Simulating Social Interactions With LLMs](https://arxiv.org/abs/2403.05020) (EMNLP'24) [`Failure`](docs/failure.md) [`Evaluation`](docs/evaluation.md)
- `2024-03` [Human vs. Machine: Behavioral Differences between Expert Humans and Language Models in Wargame Simulations](https://arxiv.org/abs/2403.03407) (AIES'24) [`Domain`](docs/domain.md) [`Failure`](docs/failure.md)
- `2024-02` [ToMBench: Benchmarking Theory of Mind in Large Language Models](https://arxiv.org/abs/2402.15052) (ACL'24) [`Evaluation`](docs/evaluation.md)
- `2024-02` [How Well Can LLMs Negotiate? NegotiationArena Platform and Analysis](https://arxiv.org/abs/2402.05863) (ICML'24) [`Evaluation`](docs/evaluation.md) [`Infra`](docs/infra.md)
- `2024-02` [GTBench: Uncovering the Strategic Reasoning Limitations of LLMs via Game-Theoretic Evaluations](https://arxiv.org/abs/2402.12348) (NeurIPS'24) [`Evaluation`](docs/evaluation.md)
- `2024-02` [CogBench: A Large Language Model Walks into a Psychology Lab](https://arxiv.org/abs/2402.18225) (ICML'24) [`Evaluation`](docs/evaluation.md) [`Domain`](docs/domain.md)
- `2024-02` [AgentScope: A Flexible yet Robust Multi-Agent Platform](https://arxiv.org/abs/2402.14034) (arXiv) [`Infra`](docs/infra.md)
- `2024-02` [A Turing test of whether AI chatbots are behaviorally similar to humans](https://doi.org/10.1073/pnas.2313925121) (PNAS'24) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md)
- `2024-01` [On the Humanity of Conversational AI: Evaluating the Psychological Portrayal of LLMs (PsychoBench)](https://arxiv.org/abs/2310.01386) (ICLR'24 Oral) [`Evaluation`](docs/evaluation.md) [`Domain`](docs/domain.md)
- `2024-01` [EDSL (Expected Parrot): Open-Source Toolkit for AI-Powered Surveys and Social Experiments](https://github.com/expectedparrot/edsl) (Open-Source) [`Infra`](docs/infra.md)
- `2023-12` [Large Language Models Empowered Agent-based Modeling and Simulation: A Survey and Perspectives](https://arxiv.org/abs/2312.11970) (HSSC'24) [`Survey`](docs/survey.md)
- `2023-10` [SOTOPIA: Interactive Evaluation for Social Intelligence in Language Agents](https://arxiv.org/abs/2310.11667) (ICLR'24 Spotlight) [`Infra`](docs/infra.md) [`Evaluation`](docs/evaluation.md)
- `2023-10` [RoleLLM: Benchmarking, Eliciting, and Enhancing Role-Playing Abilities of Large Language Models](https://arxiv.org/abs/2310.00746) (Findings ACL'24) [`Training`](docs/training.md) [`Dataset`](docs/dataset.md) [`Evaluation`](docs/evaluation.md)
- `2023-06` [Towards Measuring the Representation of Subjective Global Opinions in Language Models (GlobalOpinionQA)](https://arxiv.org/abs/2306.16388) (COLM'24) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md) [`Failure`](docs/failure.md)
- `2023-05` [Can Large Language Models Transform Computational Social Science?](https://arxiv.org/abs/2305.03514) (CL'24) [`Survey`](docs/survey.md) [`Evaluation`](docs/evaluation.md)

#### 2023 (21)
- `2023-12` [Humanoid Agents: Platform for Simulating Human-like Generative Agents](https://arxiv.org/abs/2310.05418) (EMNLP'23 Demo) [`Infra`](docs/infra.md) [`Training`](docs/training.md)
- `2023-12` [Concordia: Generative Agent-Based Modeling with Actions Grounded in Physical, Social, or Digital Space](https://arxiv.org/abs/2312.03664) (arXiv) [`Infra`](docs/infra.md)
- `2023-12` [Character-LLM: A Trainable Agent for Role-Playing](https://aclanthology.org/2023.emnlp-main.814/) (EMNLP'23) [`Training`](docs/training.md)
- `2023-11` [War and Peace (WarAgent): Large Language Model-based Multi-Agent Simulation of World Wars](https://arxiv.org/abs/2311.17227) (arXiv) [`Domain`](docs/domain.md)
- `2023-11` [Role-Play with Large Language Models](https://arxiv.org/abs/2305.16367) (Nature'23) [`Survey`](docs/survey.md)
- `2023-10` [Simulating Social Media Using Large Language Models to Evaluate Alternative News Feed Algorithms](https://arxiv.org/abs/2310.05984) (arXiv) [`Domain`](docs/domain.md)
- `2023-10` [Hi-ToM: A Benchmark for Evaluating Higher-Order Theory of Mind Reasoning in Large Language Models](https://aclanthology.org/2023.findings-emnlp.717/) (Findings EMNLP'23) [`Evaluation`](docs/evaluation.md)
- `2023-10` [FANToM: A Benchmark for Stress-testing Machine Theory of Mind in Interactions](https://aclanthology.org/2023.emnlp-main.890/) (EMNLP'23) [`Evaluation`](docs/evaluation.md)
- `2023-07` [S3: Social-network Simulation System with Large Language Model-Empowered Agents](https://arxiv.org/abs/2307.14984) (arXiv) [`Domain`](docs/domain.md)
- `2023-07` [Epidemic Modeling with Generative Agents](https://arxiv.org/abs/2307.04986) (arXiv) [`Domain`](docs/domain.md)
- `2023-07` [Can AI language models replace human participants?](https://doi.org/10.1016/j.tics.2023.04.008) (Trends in Cognitive Sciences'23) [`Domain`](docs/domain.md) [`Survey`](docs/survey.md)
- `2023-06` [User Behavior Simulation with Large Language Model based Agents](https://arxiv.org/abs/2306.02552) (arXiv) [`Infra`](docs/infra.md) [`Domain`](docs/domain.md)
- `2023-06` [Understanding Social Reasoning in Language Models with Language Models (BigToM)](https://arxiv.org/abs/2306.15448) (NeurIPS'23) [`Evaluation`](docs/evaluation.md)
- `2023-06` [AI and the transformation of social science research](https://doi.org/10.1126/science.adi1778) (Science'23) [`Survey`](docs/survey.md)
- `2023-04` [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) (UIST'23 Best Paper) [`Infra`](docs/infra.md) [`Training`](docs/training.md)
- `2023-03` [Whose Opinions Do Language Models Reflect? (OpinionQA)](https://arxiv.org/abs/2303.17548) (ICML'23) [`Evaluation`](docs/evaluation.md) [`Dataset`](docs/dataset.md) [`Failure`](docs/failure.md)
- `2023-03` [CAMEL: Communicative Agents for "Mind" Exploration of Large Language Model Society](https://arxiv.org/abs/2303.17760) (NeurIPS'23) [`Infra`](docs/infra.md)
- `2023-02` [Using cognitive psychology to understand GPT-3](https://arxiv.org/abs/2206.14576) (PNAS'23) [`Domain`](docs/domain.md) [`Evaluation`](docs/evaluation.md)
- `2023-01` [Large Language Models as Simulated Economic Agents: What Can We Learn from Homo Silicus?](https://arxiv.org/abs/2301.07543) (NBER'23) [`Domain`](docs/domain.md) [`Survey`](docs/survey.md)
- `2022-09` [Out of One, Many: Using Language Models to Simulate Human Samples](https://arxiv.org/abs/2209.06899) (Political Analysis'23) [`Survey`](docs/survey.md) [`Domain`](docs/domain.md)
- `2022-08` [Using Large Language Models to Simulate Multiple Humans and Replicate Human Subject Studies](https://arxiv.org/abs/2208.10264) (ICML'23) [`Survey`](docs/survey.md) [`Evaluation`](docs/evaluation.md) [`Domain`](docs/domain.md)

#### 2022 (3)
- `2022-12` [Human-level play in the game of Diplomacy by combining language models with strategic reasoning](https://doi.org/10.1126/science.ade9097) (Science'22) [`Domain`](docs/domain.md) [`Training`](docs/training.md)
- `2022-08` [Social Simulacra: Creating Populated Prototypes for Social Computing Systems](https://arxiv.org/abs/2208.04024) (UIST'22) [`Domain`](docs/domain.md) [`Infra`](docs/infra.md)
- `2022-05` [The AI Economist: Taxation policy design via two-level deep multiagent reinforcement learning](https://arxiv.org/abs/2108.02755) (Science Advances'22) [`Domain`](docs/domain.md) [`Training`](docs/training.md)

</details>

---

<a id="cat-training"></a>
## 1. Training: Training, Behavioral Models & Persona Grounding (44)

Open behavioral foundation models, RL/distillation methods, and persona or cognitive-state grounding techniques.

**Key Challenges**
- Overcoming the post-training alignment tax, where assistant helpfulness erodes human-like diversity, friction, and imperfection.
- Learning latent cognitive or affective states that transfer across unseen tasks rather than overfitting surface linguistic style.
- Jointly optimizing individual-level accuracy and population-level distributional fidelity without collapsing subgroup heterogeneity.

[![Training Taxonomy](assets/taxonomy_training.jpg)](docs/training.md)

**Full Table (44 works)**: **[Open `docs/training.md` →](docs/training.md)**

Subcategories: [Behavioral Foundation Models](docs/training.md#foundation-models) (18) · [RL, Distillation & Feedback Alignment](docs/training.md#rl-alignment) (16) · [Persona Grounding & Cognitive-State Modeling](docs/training.md#persona-state) (13)

---

<a id="cat-infra"></a>
## 2. Infra: Simulation Engines, Platforms & Sandboxes (42)

Open-source multi-agent simulation engines, distributed runtimes, and interactive research sandboxes.

**Key Challenges**
- Balancing agent cognitive expressiveness against inference cost when scaling from tens to millions of interacting agents.
- Maintaining long-horizon memory consistency, realistic information asymmetry, and reproducible environment state transitions.
- Supporting controlled counterfactual interventions, perturbation audits, and human-in-the-loop steering.

[![Infra Taxonomy](assets/taxonomy_infra.jpg)](docs/infra.md)

**Full Table (42 works)**: **[Open `docs/infra.md` →](docs/infra.md)**

Subcategories: [Society-Scale & Distributed Engines](docs/infra.md#society-scale) (12) · [Interactive Sandboxes & Frameworks](docs/infra.md#interactive-sandboxes) (30)

---

<a id="cat-dataset"></a>
## 3. Dataset: Datasets, Human Traces & Persona Corpora (33)

Reusable human behavioral traces, harmonized multi-country surveys, preference datasets, and large-scale persona or roleplay corpora.

**Key Challenges**
- Scarcity of longitudinal, cross-scenario datasets linking the same real individuals across multiple tasks and time horizons.
- Balancing participant privacy and consent with rich demographic, cultural, and contextual metadata.
- Preventing pretraining data contamination so datasets test genuine behavioral generalization rather than recall.

[![Dataset Taxonomy](assets/taxonomy_dataset.jpg)](docs/dataset.md)

**Full Table (33 works)**: **[Open `docs/dataset.md` →](docs/dataset.md)**

Subcategories: [Real Human Interaction & Decision Traces](docs/dataset.md#interaction-traces) (10) · [Survey, Value & Preference Corpora](docs/dataset.md#survey-preference) (10) · [Persona, Character & Roleplay Corpora](docs/dataset.md#persona-roleplay) (14)

---

<a id="cat-evaluation"></a>
## 4. Evaluation: Evaluation & Benchmarks (74)

Benchmarks, metrics, and evaluation protocols for individual realism, distributional alignment, social cognition, and collective dynamics.

**Key Challenges**
- Moving beyond static survey averages and LLM-judge fluency to evaluate variance, tail behaviors, and long-horizon coherence.
- Closing the evaluative Sim2Real gap so simulator-based rankings reliably predict real human outcomes in downstream tasks.
- Designing out-of-distribution and counterfactual intervention tests rather than static recall of classic literature findings.

[![Evaluation Taxonomy](assets/taxonomy_evaluation.jpg)](docs/evaluation.md)

**Full Table (74 works)**: **[Open `docs/evaluation.md` →](docs/evaluation.md)**

Subcategories: [Individual & User-Simulator Realism](docs/evaluation.md#individual-user) (26) · [Population & Distributional Alignment](docs/evaluation.md#population-distribution) (16) · [Social Cognition, Theory of Mind & Strategic Games](docs/evaluation.md#social-cognition-games) (24) · [Collective & Emergent Dynamics](docs/evaluation.md#collective-dynamics) (10)

---

<a id="cat-domain"></a>
## 5. Domain: Domain Applications (68)

Empirical simulations and applied studies grounded in specific social science theories, experimental protocols, or real-world domains.

**Key Challenges**
- Translating domain theories (norms, markets, clinical states, pedagogy) into valid agent mechanisms and measurable observables.
- Validating macro-level emergent patterns against empirical data without falling into micro-to-macro fallacy.
- Avoiding stereotype amplification or caricature when modeling sensitive political, demographic, or clinical populations.

[![Domain Taxonomy](assets/taxonomy_domain.jpg)](docs/domain.md)

**Full Table (68 works)**: **[Open `docs/domain.md` →](docs/domain.md)**

Subcategories: [Sociology & Social Networks](docs/domain.md#sociology) (16) · [Economics & Markets](docs/domain.md#economics) (15) · [Psychology & Cognitive Science](docs/domain.md#psychology) (16) · [Political Science, Governance & Law](docs/domain.md#politics-law) (11) · [Education, Healthcare & UX](docs/domain.md#edu-clinical-ux) (15)

---

<a id="cat-failure"></a>
## 6. Failure: Reliability, Biases & Failure Modes (44)

Empirical diagnostics and critiques identifying when and why LLM social simulations fail.

**Key Challenges**
- Separating genuine behavioral signal from prompt fragility, option-ordering bias, and analytic flexibility.
- Detecting hidden confounding (user drift) and replicate non-independence in interacting multi-agent experiments.
- Developing falsifiable boundary conditions and statistical calibration methods when behavioral variance collapses.

[![Failure Taxonomy](assets/taxonomy_failure.jpg)](docs/failure.md)

**Full Table (44 works)**: **[Open `docs/failure.md` →](docs/failure.md)**

Subcategories: [Alignment Tax & Sim2Real Gap](docs/failure.md#alignment-tax-sim2real) (11) · [Distributional Collapse, Demographic & Cultural Biases](docs/failure.md#collapse-bias) (18) · [Robustness, Causal Validity & Multi-Agent Pitfalls](docs/failure.md#robustness-validity) (19)

---

<a id="cat-survey"></a>
## 7. Survey: Surveys, Positions & Methodology (23)

Surveys, position papers, and methodological frameworks on LLMs, agent-based modeling (ABM), and computational social science.

**Key Challenges**
- Bridging classic ABM calibration and operational validation standards with black-box LLM agents.
- Defining clear boundaries between exploratory piloting and confirmatory causal inference with silicon samples.
- Establishing standardized reporting checklists (behavioral variance, prompt sensitivity, model checkpoints) for reproducibility.

[![Survey Taxonomy](assets/taxonomy_survey.jpg)](docs/survey.md)

**Full Table (23 works)**: **[Open `docs/survey.md` →](docs/survey.md)**

Subcategories: [Surveys & Taxonomies](docs/survey.md#surveys-taxonomies) (7) · [Positions & Methodological Frameworks](docs/survey.md#positions-methodology) (16)
