# What has actually been measured? / 文献究竟测了什么？

**Reading map · 2026-12-29** · [BibTeX](REFERENCES.bib) · [Working definitions / 工作定义](DEFINITIONS.md)

A selected review of nine works, based on bibliographic records, proceedings, abstracts and available texts. We searched by title, identifier and topic. Publication labels refer to the cited versions. No peer review is assumed for arXiv entries. For Torpmann-Hagen et al. we used the indexed arXiv abstract and metadata. Direct retrieval of that manuscript was unavailable. These are readings of authors’ claims, with project interpretations marked by R1–R4. We have not independently reproduced their results.

本页按标题、标识符及主题检索，依据书目、会议录、摘要和可读正文选读九项工作。状态对应所引版本，arXiv 条目不推定通过同行评审。Torpmann-Hagen 等一文依据索引中的 arXiv 摘要和元数据，未能直接读取论文全文。下文概括作者报告，R1–R4 标明项目解读。项目尚未独立复现这些结果。

## Cultural units and diffusion / 文化单元与扩散

### 1. [The Selfish Gene](https://search.worldcat.org/title/The-selfish-gene/oclc/2681149)

Richard Dawkins (1976)

Book · Oxford University Press / 专著 · `dawkins1976`

Chapter 11 introduces the meme as a cultural replicator. This analogy suggests tracking a unit across carriers. It supplies no operational identity test for AI. R2 asks what could count as one unit when wording changes.

第 11 章以模因讨论文化复制子，启发我们追踪跨载体的信息单元。类比没有给出 AI 身份判据。R2 要问的是措辞变化后如何划分同一单元。

### 2. [Complex Contagions and the Weakness of Long Ties](https://doi.org/10.1086/521848)

Damon Centola · Michael Macy (2007)

Journal · American Journal of Sociology / 期刊 · `centola2007`

In threshold models, long ties can hinder diffusion when adoption needs reinforcement. The assumptions concern social adoption. AI hosts need their own response model. R1 should record distinct sources as well as total exposures.

阈值模型中，采纳需要多方强化时，长连接可能阻碍扩散。社会采纳的假设尚需在 AI 宿主上单独检验。R1 应同时记录来源数与暴露总量。

## Artificial life and cultural change / 人工生命与文化变迁

### 3. [Self-Replicating Prompts for Large Language Models: Towards Artificial Culture](https://doi.org/10.1162/isal_a_00813)

Gerhard Stenzel · Maximilian Zorn · Philipp Altmann · Maximilian Balthasar Mansky · Michael Kölle · Thomas Gabor (2024)

Proceedings · ALIFE 2024 / 会议论文 · `stenzel2024`

The authors report recurrent prompt-like text in arranged model interactions. Similarity to an input can measure copying even when the experiment determines delivery. R2 separates copying fidelity from decisions that affect later exposure. [University copy](https://epub.ub.uni-muenchen.de/127158/1/isal_a_00813.pdf)

作者在设定的模型交互中观察到相似文本再现。实验者决定传递时，输入输出相似仍可衡量复制。R2 区分复制保真度与能改变后续暴露的决策。

### 4. [Cultural evolution in populations of Large Language Models](https://arxiv.org/abs/2403.08882)

Jérémy Perez · Corentin Léger · Marcela Ovando-Tellez · Chris Foulon · Joan Dussauld · Pierre-Yves Oudeyer · Clément Moulin-Frier (2024)

Preprint · 2024-03-13 / 预印本 · `perez2024`

A simulation framework varies network structure, agent traits and aggregation. Simulations reflect those design choices. R3 can build on [LLM-Culture](https://github.com/flowersteam/LLM-Culture) for future approved offline work. E001 needs no simulation stack.

该模拟框架可改变网络结构、个体特征和信息汇总方式，结论依赖这些设定。R3 后续获审查的离线工作可参考 LLM-Culture，E001 无需模拟平台。

### 5. [When LLMs Play the Telephone Game: Cultural Attractors as Conceptual Tools to Evaluate LLMs in Multi-turn Settings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/dbdea7859f1d2fc10f2c9e79b8f5ae54-Abstract-Conference.html)

Jérémy Perez · Grgur Kovac · Corentin Léger · Cédric Colas · Gaia Molinaro · Maxime Derex · Pierre-Yves Oudeyer · Clément Moulin-Frier (2025)

Peer-reviewed conference · ICLR 2025 / 同行评审会议 · `perez2025`

Text properties drift toward attractors in iterated rewriting, with stronger attraction under more open instructions in the reported comparisons. Convergence of a property such as length cannot establish common ancestry. R1 needs unrelated starting texts as controls.

反复改写时文本属性趋向吸引子，作者在较开放的指令下观察到更强的吸引效应。长度等属性趋同不足以证明同源。R1 需要无关起始文本作对照。

### 6. [Emergent social conventions and collective bias in LLM populations](https://doi.org/10.1126/sciadv.adu9368)

Ariel Flint Ashery · Luca Maria Aiello · Andrea Baronchelli (2025)

Peer-reviewed journal · Science Advances · online 2025-05-14 / 同行评审期刊 · `ashery2025`

Local coordination produced shared conventions and collective bias in experimental populations. The game rewards agreement, so widespread adoption can follow from the task. R2 must account for incentives before inferring specimen-specific feedback.

实验种群在局部协调下形成共同惯例与集体偏差。博弈奖励一致，广泛采纳可来自任务本身。R2 推断样本特有的反馈前需考虑激励。

## Agent safety and feedback / 智能体安全与反馈

### 7. [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html)

Edoardo Debenedetti · Jie Zhang · Mislav Balunovic · Luca Beurer-Kellner · Marc Fischer · Florian Tramèr (2024)

Peer-reviewed conference · NeurIPS 2024, Datasets and Benchmarks / 同行评审会议 · `debenedetti2024`

The benchmark documents failures even in ordinary tasks without interference. Tool-use evaluation addresses a different endpoint from cross-host identity. R4 borrows the need to measure baseline task utility alongside safety.

这一基准显示，普通任务在无干扰时也会失败。工具任务的评测终点与跨宿主身份不同。R4 借鉴其同时评估正常任务效用与安全性的思路。

### 8. [Mind Viruses: Self-Propagating Ideas in Multi-Agent LLM Systems](https://arxiv.org/abs/2608.10218)

Vassilis Papadopoulos · McNair Shah · Sam Zimmerman · Jack Lindsey (2026)

Preprint · 2026-08-10 / 预印本 · `papadopoulos2026`

The authors report ideas associated with onward transmission and additional behavior changes in two constructed environments. Outcomes depend on host and setting. These demonstrations bear directly on our narrower definition. General prevalence, persistence outside those settings and the size of a mediated effect remain separate questions for R2 and R4.

作者在两类构造环境中报告了与后续传递及其他行为改变有关的观念，结果随宿主与环境而变。该研究直接涉及狭义定义。普遍发生率、环境之外的持久性和中介效应大小仍须分开检验。

### 9. [Memetic Trojans: Social Contagions as Carriers of Adversarial Payloads in Agent Networks](https://arxiv.org/abs/2610.00430)

Birk Torpmann-Hagen · Finn Schwall · Leon Moonen (2026)

Preprint · first submitted 2026-09-30 / 预印本 · `torpmann2026`

The authors combine controlled retransmission observations with Monte Carlo estimates of exposure. They examine how a socially shared carrier can convey other content. Network-wide projections depend on simulation assumptions. R2 should score carrier and associated content separately. R4 should distinguish observed decisions from projected reach.

作者结合受控再传递观察与蒙特卡洛暴露估计，考察社会性分享的载体如何携带其他内容。全网推算依赖模拟假设。R2 应分别评估载体及附带内容，R4 应区分实测决策与推算范围。

## Reading across studies / 跨研究比较

Similar output, convergent traits, adopted conventions and increased exposure have different denominators. A chain study can guarantee every delivery. A coordination game changes the payoff of matching. A network simulation can project exposure without observing another decision. Before comparing two results, ask who chose the next exposure, what counted as a match and which opportunities were counted. E001 addresses only the match question.

相似输出、特征趋同、惯例采纳和暴露增加的分母各不相同。传递链可以由实验者保证每次送达，协调博弈能改变一致选择的收益，网络模拟则可在没有新增决策观察的情况下推算暴露。比较研究前，先问谁决定下一次暴露、怎样算匹配、计入哪些机会。E001 只处理匹配问题。
