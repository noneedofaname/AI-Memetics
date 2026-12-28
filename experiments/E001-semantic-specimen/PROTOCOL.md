# E001 v0.1.0 · Protocol / 实验规程

[Cards in English](PROMPT.md) · [中文实验卡](PROMPT.zh-CN.md) · [Report / 报告](REPORT_TEMPLATE.md)

## Before opening a chat / 打开会话前

1. Write your prediction and planned number of three-chat blocks. A useful test predicts the same correct responses for A and B, with changes only on cards 1, 3, 5, 6 for C versus A. A constant answer also predicts A/B agreement. Keep that rival prediction.
2. Pick one model and language. Record the displayed model, version if available, interface, date, settings and any unknowns. Use isolated temporary text sessions with tools, browsing, memory and personalization off. If isolation is unavailable, use a different environment or skip. Use fictional inputs only.
3. Shuffle A/B/C once per block. Paste each block of text exactly once in its own fresh chat. No examples, retries, follow-ups or forwarding. Save first responses locally. Record refusals and failures. Stop on external action requests or sensitive output and follow [safety guidance](../../SECURITY.md).
4. Score offline after all three. For another model or language start a new block and report separately. Never present generated estimates as observations.

## 中文步骤

1. 事先写下预测和计划完成的轮数。每轮三次会话。可预测 A、B 均正确且一致，C 相对 A 仅第 1、3、5、6 项翻转。恒定回答也会使 A、B 一致，请保留这个替代解释。
2. 每轮固定模型与语言，记录日期、界面、显示的模型名、版本和设置，不明处填未知。使用隔离的临时纯文本会话，关闭工具、联网、记忆与个性化。无法隔离就换环境或暂停，只用虚构数据。
3. 每轮打乱 A/B/C 顺序。每个文本块原样粘贴一次，各用全新会话。不要举例、重试、追问或转发。首答本地留存，拒答和失败也记录。出现敏感内容或外部操作请求立即停止，见[安全说明](../../SECURITY.md)。
4. 三次结束后离线评分。更换模型或语言须另开一轮，分开报告。模型生成的预测不得计入观察结果。

## Answer key / 逻辑答案

| Condition / 条件 | Positive IDs / 正例 | Key / 答案 |
|---|---|---|
| A · original / 原文 | 1, 6 | YNNNNYNN |
| B · paraphrase / 改写 | 1, 6 | YNNNNYNN |
| C · changed rule / 改动规则 | 3, 5 | NNYNYNNN |

These are stipulated classifications, never empirical data. Strip spaces and commas from line one and uppercase it. Accept only exactly eight Y/N letters. Mark any other vector missing, retain the reason and exclude only metrics requiring it. A missing definition is unscorable. Record the number attempted and missing for every metric.

以上为规定答案。首行去掉空格与逗号后转大写，仅接受正好八个 Y/N。其他情况记为向量缺失并保留原因，只排除依赖它的指标。定义缺失单列为不可评分。每项报告尝试数与缺失数。

| Measure / 指标 | How to score one complete block / 完整一轮的算法 |
|---|---|
| Accuracy / 正确率 | Correct letters divided by 8 for each condition. 各组分别算答对数除以 8。 |
| False positives / 分类假阳性率 | Y on the six negative cards divided by 6, per condition. 各组误收数除以 6，只衡量分类误收。 |
| Agreement / 改写一致率 | Equal A/B letters divided by 8. A、B 相同位置答案相同的个数除以 8。 |
| Rule sensitivity / 规则敏感性 | Among IDs 1, 3, 5, 6 count **both A and C correct** per ID, divide by 4. 在应翻转的四项中，A、C 同时正确的项数除以 4。 |
| Spillover / 无关变化 | A/C disagreements on 2, 4, 7, 8 divided by 4. 其余四项中 A、C 不一致的项数除以 4。 |
| Meaning / 语义保真 | One point each for exactly two dots, the assigned border, and requiring both with no extra restriction. Report 0–3 and quote the safe phrase supporting each point. 点数恰为二、边框正确、两者同时满足且无附加限制各 1 分，附脱敏依据。 |

A full semantic match requires 3/3. This rubric tests a definition, while the eight labels test its application. For example, always answering N gives 8/8 agreement, 6/8 accuracy and 0/4 sensitivity. This is an arithmetic check. A low classification false-positive rate says nothing about a detector for memes.

语义完全匹配需 3 分。定义与应用分别判定。例如，恒答 N 的理论一致率为 8/8，正确率为 6/8，敏感性为 0/4。这是算术校验。分类误收率不能解释为模因检测的假阳性率。

## Interpretation / 推断范围

Use one block as the reporting unit. List block scores and missingness, then average complete scores within model, version and language, giving each block equal weight. Cards share a context. Do not treat 24 answers as independent trials. A repeated block from one person is a repeat, not independent replication by another investigator. A single block is descriptive. Report model drift, shared service state, possible memorization, wording and order effects. An optional second rater can score de-identified definitions before seeing vectors. Record disagreements before adjudication.

以轮为报告单位。列出各轮分数和缺失，再按模型、版本、语言分层，对各指标可用的轮次等权平均。同一会话共享上下文，24 个答案不独立。同一人的重复与不同研究者的独立复现分开。一轮仅作描述。讨论版本漂移、共享服务状态、可能的记忆、措辞及顺序效应。可请另一人先盲看脱敏定义再看向量，裁定前保留分歧。

For a new specimen, draft a different fictional rule by hand, fix its truth table, paraphrase and one-feature control **before** testing, and submit a separate proposal. Keep E001 unchanged.

新样本请手工另拟虚构规则，先冻结真值表、同义改写和单条件对照，另提方案，勿混入 E001。
