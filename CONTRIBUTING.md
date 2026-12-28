# Ways to contribute / 参与指南

English and Simplified Chinese are welcome. Sign in to GitHub and choose a link below. No coding, fork or collaborator invitation is needed to post. Read [conduct](CODE_OF_CONDUCT.md) and [safety](SECURITY.md) first.

中英文均可。登录 GitHub，选择下方入口即可发帖，无需编程、Fork 或协作者邀请。请先读[行为准则](CODE_OF_CONDUCT.md)与[安全说明](SECURITY.md)。

| What you have / 想提交什么 | Where to post / 入口 |
|---|---|
| An early idea or a question / 初步想法或疑问 | [Ideas](https://github.com/noneedofaname/AI-Memetics/discussions/new?category=ideas) · [Reply to an existing question / 回复现有问题](https://github.com/noneedofaname/AI-Memetics/issues/1) |
| A theory or study design / 理论或研究设计 | [Hypothesis / 假说](https://github.com/noneedofaname/AI-Memetics/issues/new?template=03-hypothesis.md) · [Proposal / 提案](https://github.com/noneedofaname/AI-Memetics/issues/new?template=04-proposal.md) |
| Results / 研究成果 | [Show and tell / 展示成果](https://github.com/noneedofaname/AI-Memetics/discussions/new?category=show-and-tell) · [E001 report / 实验报告](https://github.com/noneedofaname/AI-Memetics/issues/new?template=01-observation.md) |
| A replication or failed test / 复现或失败实验 | [Replication / 复现](https://github.com/noneedofaname/AI-Memetics/issues/new?template=02-replication.md) · [Counterexample / 反例](https://github.com/noneedofaname/AI-Memetics/issues/new?template=05-counterexample.md) |
| A paper or measurement question / 文献或方法问题 | [Literature / 文献](https://github.com/noneedofaname/AI-Memetics/issues/new?template=06-literature.md) · [Methods / 方法](https://github.com/noneedofaname/AI-Memetics/issues/new?template=07-methods.md) |

For a first post, give it a title and describe what you noticed, what you think explains it and what evidence might change your mind. Choose **Start discussion** or **Create**. Public posts should contain only material you may share. [Report vulnerabilities privately](https://github.com/noneedofaname/AI-Memetics/security/advisories/new).

第一次发帖可以写个标题，再说说你观察到了什么、可能的解释，以及什么证据会让你改变看法。点击 **Start discussion** 或 **Create** 提交。公开帖子只放有权分享、已脱敏的内容。[安全漏洞请私密报告](https://github.com/noneedofaname/AI-Memetics/security/advisories/new)。

| Role / 参与方式 | First contribution / 第一次贡献 |
|---|---|
| Explorer / 探索者 | Run [E001](experiments/E001-semantic-specimen/README.md) or give a counterexample. 运行一轮或提出反例。 |
| Experimenter / 实验者 | Independently repeat a block, check a translation or test a metric offline. 独立重复、核对翻译或离线检验指标。 |
| Researcher / 研究者 | Formalize a rival hypothesis, review literature or propose a safe design. 形式化竞争假设、补文献或提安全设计。 |

### Where work goes / 提交位置

- Use [Issues → New issue](https://github.com/noneedofaname/AI-Memetics/issues/new/choose) for observations, replications, hypotheses, proposals, counterexamples, literature and methods. One claim per thread. Cite the version. If a template is unavailable, copy its headings from [the templates](https://github.com/noneedofaname/AI-Memetics/tree/main/.github/ISSUE_TEMPLATE).
- Use [Discussions](https://github.com/noneedofaname/AI-Memetics/discussions) for open questions. Summarize any decision in a linked Issue.
- To change files, [fork the repository](https://github.com/noneedofaname/AI-Memetics/fork), commit to a new branch in your fork and open [Compare](https://github.com/noneedofaname/AI-Memetics/compare). Choose **compare across forks**, set the base to `noneedofaname/AI-Memetics:main` and the head to your fork’s branch. Check the diff, select **Create pull request** and fill out the review checklist. Keep bilingual content aligned. Include before/after reasoning, source links and checks. Follow the [reports](reports/README.md) and [registry](registry/README.md) rules. Only reviewers allocate IDs.
- A maintainer checks safety and permission first, then reproducibility, alternative explanations and language parity. Record reasons for accepting, requesting revision or declining. Disclose conflicts. A disputed result can stay documented with a linked critique. Do not silently replace an earlier observation.

### 具体流程

- 中英文均可。先读[行为准则](CODE_OF_CONDUCT.md)与[安全说明](SECURITY.md)。从[开放问题](docs/OPEN_QUESTIONS.md)挑一个，用 Issues 提交观察、复现、假设、提案、反例、文献或方法。每帖一个主张，注明版本。模板不可用时可复制[对应标题](https://github.com/noneedofaname/AI-Memetics/tree/main/.github/ISSUE_TEMPLATE)。
- 尚未定型的问题可在[讨论区](https://github.com/noneedofaname/AI-Memetics/discussions)交流。形成决定后在关联议题概述。
- 修改文件时先 [Fork](https://github.com/noneedofaname/AI-Memetics/fork)，在自己仓库的新分支提交更改。打开[比较页](https://github.com/noneedofaname/AI-Memetics/compare)，选择 **compare across forks**，将 base 设为 `noneedofaname/AI-Memetics:main`，head 设为自己仓库的新分支。核对差异，点击 **Create pull request** 并填写审查表。同步双语内容，附理由、来源和检查结果。按[报告](reports/README.md)及[登记](registry/README.md)规范整理，编号交由审查者分配。
- 维护者先查安全与权利，再查可复现性、替代解释和双语一致性。接受、退修或拒绝都要记录理由。披露利益冲突。有争议的结果可与批评并存，不静默覆盖旧观察。

### Credit and reuse / 署名与许可

Use a chosen name or handle. Specify your role, sources and substantial AI assistance. Public GitHub activity may identify your account. Only submit original work you can license under the [project terms](LICENSE). Credit follows contributions, including translations, negative results and corrections. Authorship on any future paper is a separate agreement based on the work on that paper.

可用自选名字或账号，说明角色、来源和实质性 AI 辅助。GitHub 公开操作可能暴露账号。仅提交有权按[项目许可](LICENSE)分享的原创内容。翻译、负结果与纠错均应署名。后续论文署名依据实际论文贡献另行商定。

### Optional local checks / 可选本地检查

From the root, with Python 3.10+ and the packages PyYAML and jsonschema 4.18+ installed, run `python tools/check.py`. This checks local structure and scoring, with no model calls.

在根目录使用上述依赖运行检查即可，无需调用模型。
