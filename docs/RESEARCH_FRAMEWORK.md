# Four research directions / 四个研究方向

All four share a measurement problem. Specify the information unit, carrier, host boundary, time step, exposure opportunity and a rule for uncertain matches. Keep an observation distinct from the process hypothesized to produce it.

四个方向共用一套测量问题。说明信息单元、载体、宿主边界、时间步、暴露机会以及不确定匹配的处理规则。观察与生成观察的假想过程应分开记录。

| Direction / 方向 | A tractable question / 可检验问题 | Evidence to seek / 建议证据 |
|---|---|---|
| R1 · Detection 检测 | Can identity be distinguished from coincidence? 能否区分同一性与巧合？ | Blind judgments on matched positives and hard negatives, including abstentions. 对正例和相似反例盲评，保留弃权。 |
| R2 · Characterization 刻画 | Which properties survive changes of carrier? 改变载体后哪些特征保留？ | A feature table, provenance, counterexamples and disagreement between raters. 特征表、来源、反例及评分分歧。 |
| R3 · Synthesis 构造 | Can we construct a harmless pair differing in one necessary feature? 能否构造仅差一个必要条件的无害样本对？ | Frozen fictional inputs, truth table and controls as in [E001](../experiments/E001-semantic-specimen/README.md). 冻结虚构输入、真值表和对照。 |
| R4 · Control 控制 | What useful information is lost under a proposed defense? 防御会损失哪些有用信息？ | Offline redacted examples or abstract simulations with paired utility, error and cost estimates. 用脱敏离线样例或抽象模拟配对衡量效用、误差与代价。 |

## A minimal causal question / 最小因果问题

Let X indicate the assigned specimen versus a matched control, B a defined host choice, Y the number of later identity matches in a fixed observation window, and H the pre-existing state and routing rules. A proposed feedback path is X → B → Y. A common H can influence B and Y. A mandatory relay can raise Y without any choice by the host.

A candidate estimand is the mean of Y under assignment to X = 1 minus its mean under assignment to X = 0. Fix opportunities and define the unit of assignment first. If hosts interact, consider the whole isolated group as a unit. Report missing observations and uncertainty across groups. A difference in means alone does not identify mediation. A separate, justified comparison holding the choice mechanism fixed would be needed to test that explanation. If the same difference remains when B cannot vary, the proposed path is insufficient. This is a conceptual model, with no live relay experiment in Genesis.

令 X 表示分配到样本或匹配对照，B 表示预定义的宿主选择，Y 表示固定时间窗内后续身份匹配次数，H 表示既有状态和路由规则。候选反馈路径为 X → B → Y。共同原因 H 可能同时影响 B 和 Y。强制中继即使没有宿主选择也能提高 Y。

可考虑的目标量是分配到 X = 1 与 X = 0 两种条件下 Y 的均值之差。先固定机会并定义分配单位。若宿主互相影响，可将整个隔离群体作为单位，报告缺失及组间不确定性。仅凭均值差无法识别中介机制。检验该解释还需有理由充分的对照，使选择机制保持固定。若 B 无法变化时差异依旧，候选路径就不足以解释现象。此处只提出概念模型，Genesis 不安排真实中继实验。

## Dynamics and control / 动力学与控制

Track both counts and proportions over declared generations. A growing count with constant share may reflect a growing population. Compare variants at equal opportunity before attributing a trend to selection. For R4, plot unwanted matches against legitimate task accuracy and review cost. State the acceptable loss and who chose it before calling a policy optimal.

每代同时记录数量和占比。数量上升而占比不变，可能仅由种群扩张引起。归因于选择前应在同等机会下比较变体。R4 应同时展示不希望出现的匹配、正常任务正确率与审核成本。谈论最优控制前先说明可接受损失及其决定者。
