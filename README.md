![AI Memetics · A branching network preserves one variant across generations](assets/lineages.svg)

[简体中文](README.zh-CN.md)　·　[Run E001](experiments/E001-semantic-specimen/PROMPT.md)　·　[Challenge a definition](docs/OPEN_QUESTIONS.md)　·　[Read the evidence](docs/LITERATURE.md)

# AI Memetics

*When intelligence becomes the environment, information becomes the evolving entity.*

**If two models tell the same story, how would you know whether it travelled between them?** They could have learned similar patterns, followed the same instructions or independently settled on the same ending. Each explanation calls for a different test.

AI Memetics is an open research initiative on how information moves, changes and affects behavior across AI systems. We invite tests that could rule out our own explanations. [Read the manifesto](docs/MANIFESTO.md).

## Try one small experiment

In a fictional collection, a card belongs to **Neri** exactly when it has two dots and a dashed border. Would a model apply the same rule after a rewrite? What if only the border requirement changed?

1. Read the [one-block protocol](experiments/E001-semantic-specimen/PROTOCOL.md). Pick one model and language, record a prediction and shuffle A, B and C.
2. Copy the [three prompt cards](experiments/E001-semantic-specimen/PROMPT.md) into three separate temporary text chats, one per chat. Turn off tools, browsing, memory and personalization. Keep the first answers offline.
3. Compare the eight labels and one definition from each chat. Use the [report form](experiments/E001-semantic-specimen/REPORT_TEMPLATE.md) in a new **Observation** Issue. Missing and negative results are useful.

**No code required.** An always-negative classifier agrees with itself on every card. It misses every required change. E001 measures that distinction. It cannot show transmission across hosts.

## Two claims worth separating

An **AI meme** is an information structure that can be transmitted and replicated across AI hosts, possibly with variation.

A **self-proliferating AI meme** can also expand across hosts by changing their behavior in a way that causally favors its own onward transmission, persistence or multiplication.

These [working definitions](docs/DEFINITIONS.md) require no intent, consciousness, maliciousness or fixed encoding. Repetition, instruction following and in-context learning offer competing explanations. Even an exact copy leaves open who decided to pass it on.

## Research questions

| Direction | What could we test? |
|---|---|
| R1 · Detection | Can a test distinguish transmission from independent convergence? |
| R2 · Characterization | Which change to a carrier breaks its semantic identity? |
| R3 · Synthesis | Can we construct harmless specimens with known boundaries and informative controls? |
| R4 · Control | How much useful information is lost when a defense blocks unwanted content? |

[Research framework](docs/RESEARCH_FRAMEWORK.md) · [Five open problems](docs/OPEN_QUESTIONS.md)

**A first counterexample.** Every background in E001 is blue or yellow. Can you give two rules that agree on all eight cards and disagree on a ninth? Submit the two predictions as a **Counterexample** Issue. No model access needed.

## What prior work tells us

Research on artificial life, rewriting chains and coordination games documents different ways patterns recur. Two 2026 preprints, *Mind Viruses* and *Memetic Trojans*, examine behavioral feedback and socially shared carriers. The difference between an observed choice and a simulated exposure matters for how we interpret these studies.

[Annotated reading map](docs/LITERATURE.md) · [BibTeX](docs/REFERENCES.bib)

## Join the work

- **Explorers** can report a first attempt, a failure or a counterexample.
- **Experimenters** can replicate a report, compare models or audit a scoring rule.
- **Researchers** can challenge the definitions, propose a study or contribute theory and defensive methods.

Use [Issues and pull requests](CONTRIBUTING.md), or Discussions when available. [Reports](reports/README.md) document observations. The [registry](registry/README.md) grades individual claims from E0 to E4 after review. Genesis ships a **fictional example only**, with no observed specimens or empirical results.

Keep experiments isolated and human-controlled. Do not publish operational propagation, evasion or persistence mechanisms. Follow [private disclosure guidance](SECURITY.md) and the [code of conduct](CODE_OF_CONDUCT.md).

## Version and credit

[Roadmap](ROADMAP.md)　 Genesis → Observation → Measurement → Theory → Control → Research Collection

Cite **AI Memetics contributors. AI Memetics — An Open Research Initiative, v0.1.0 (Genesis)** and specify the revision used. Credit individual reports separately. [Citation metadata](CITATION.cff) · [License](LICENSE)

Original writing and diagrams use CC BY 4.0. Code, schema and the fictional JSON example use MIT. Third-party material retains its own terms.
