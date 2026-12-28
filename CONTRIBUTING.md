# Ways to contribute / 参与指南

English and Simplified Chinese are both welcome. Pick one small question from [the list](docs/OPEN_QUESTIONS.md). No programming is needed to report an observation. Read [conduct](CODE_OF_CONDUCT.md) and [safety](SECURITY.md) first.

| Role / 参与方式 | First contribution / 第一次贡献 |
|---|---|
| Explorer / 探索者 | Run [E001](experiments/E001-semantic-specimen/README.md) or give a counterexample. 运行一轮或提出反例。 |
| Experimenter / 实验者 | Independently repeat a block, check a translation or test a metric offline. 独立重复、核对翻译或离线检验指标。 |
| Researcher / 研究者 | Formalize a rival hypothesis, review literature or propose a safe design. 形式化竞争假设、补文献或提安全设计。 |

### Where work goes / 提交位置

- Use **Issues → New issue** for observations, replications, hypotheses, proposals, counterexamples, literature and methods. One claim per thread. Cite the version. If a template is unavailable, copy its headings from [the templates](.github/ISSUE_TEMPLATE/).
- Use **Discussions**, when enabled, for open questions before a decision is needed. Otherwise choose the Methods Issue. Summarize any decision in a linked Issue.
- For a change, fork the repository, create a branch and open a **Pull Request** against main. Keep bilingual content aligned. Include before/after reasoning, source links and checks. Follow the [reports](reports/README.md) and [registry](registry/README.md) rules. Only reviewers allocate IDs.
- A maintainer checks safety and permission first, then reproducibility, alternative explanations and language parity. Record reasons for accepting, requesting revision or declining. Disclose conflicts. A disputed result can stay documented with a linked critique. Do not silently replace an earlier observation.

### 具体流程

- 中英文均可。先读[行为准则](CODE_OF_CONDUCT.md)与[安全说明](SECURITY.md)。从[开放问题](docs/OPEN_QUESTIONS.md)挑一个，用 Issues 提交观察、复现、假设、提案、反例、文献或方法。每帖一个主张，注明版本。模板不可用时可复制[对应标题](.github/ISSUE_TEMPLATE/)。
- Discussions 开启后可用来探索尚未定型的问题。未开启时用方法类 Issue。形成决定后在关联议题概述。
- 修改文件时先分叉建分支，再向 main 提 PR。同步双语内容，附理由、来源和检查结果。按[报告](reports/README.md)及[登记](registry/README.md)规范整理，编号交由审查者分配。
- 维护者先查安全与权利，再查可复现性、替代解释和双语一致性。接受、退修或拒绝都要记录理由。披露利益冲突。有争议的结果可与批评并存，不静默覆盖旧观察。

### Credit and reuse / 署名与许可

Use a chosen name or handle. Specify your role, sources and substantial AI assistance. Public GitHub activity may identify your account. Only submit original work you can license under the [project terms](LICENSE). Credit follows contributions, including translations, negative results and corrections. Authorship on any future paper is a separate agreement based on the work on that paper.

可用自选名字或账号，说明角色、来源和实质性 AI 辅助。GitHub 公开操作可能暴露账号。仅提交有权按[项目许可](LICENSE)分享的原创内容。翻译、负结果与纠错均应署名。后续论文署名依据实际论文贡献另行商定。

### Optional local checks / 可选本地检查

From the root, with Python 3.10+ and the packages PyYAML and jsonschema 4.18+ installed, run `python tools/check.py`. This checks local structure and scoring, with no model calls.

在根目录使用上述依赖运行检查即可，无需调用模型。
