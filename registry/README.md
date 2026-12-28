# AI Memetics Registry / 样本登记库

[Schema](schema.json) · [Fictional example only / 仅虚构示例](fictional.example.json) · [Report policy / 报告规范](../reports/README.md)

Genesis contains no registered discoveries. The example date records when the illustration was prepared. Null means unobserved or unknown. Zero blocks means no experiment. An example never reserves a real ID.

Genesis 没有已登记发现。示例日期是编写日期。空值表示未观察或未知，零轮表示未实验。示例不占用正式编号。

## Grade each claim separately / 逐项主张分级

| Grade | Minimum evidence / 最低证据 |
|---|---|
| E0 | Testable conjecture with no observations / 可检验猜想，无观察 |
| E1 | One documented observation, with failed attempts retained / 一次有记录的观察，保留失败尝试 |
| E2 | Repeated tests under a stated protocol, with variation reported / 同规程重复，报告波动 |
| E3 | E2 plus a traceable replication by an independent investigator and a separate report / 另有独立研究者复现及单独报告 |
| E4 | E3 plus controlled causal identification, assumptions, uncertainty and checks against rivals / 另有受控因果识别、假设、不确定性和替代解释检验 |

A high grade for classification says nothing about propagation. A well-documented null finding may earn a high grade for a limited claim. A failed replication triggers review of the affected claim. Preserve previous decisions in Git and add the contrary report. Report counts alone never upgrade a grade.

分类主张的高等级不能外推到传播。证据充分的零结果也可支持限定范围内的高等级主张。复现失败应重审相应主张，保留 Git 旧记录并补入相反报告。次数本身不能自动升级。

## Review procedure / 登记流程

1. Propose a harmless description via a research proposal. Give the comparison, possible refutation, language, environment and limitations. Omit private data.
2. Reviewers check safety, rights, duplicate identities, protocol version and linked reports. A maintainer records the review rationale and assigns the next unused AM number with six digits after approval. Check the current default branch immediately before merge. Never recycle retired IDs.
3. Store one JSON file per ID. Each claim cites report paths and its own evidence. Record the public handle or a chosen pseudonym. Use ISO dates. Model and version may be null when unavailable. A new identity criterion requires a new review. Validate against Draft 2020-12 with date checks, then inspect independence, counts and causal arguments manually.

1. 用研究提案提交无害描述，写明对照、反驳条件、语言、环境与局限，去掉私密信息。
2. 审查安全、权利、身份重复、规程版本与报告。维护者记录理由，批准后分配下一个未用的六位 AM 号。合并前按默认分支复核，退役号不复用。
3. 每号一个 JSON，每项主张单列报告路径与证据。用公开账号或自选化名，日期用 ISO 格式。模型和版本未知可填空值。改变身份判据须重新审查。按 Draft 2020-12 校验日期及结构，再人工检查独立性、次数与因果论证。
