# Research notes (research agent, 2026-12-11)

> Items marked (unverified) need a second check before going into the report.

## API pricing (USD per 1M tokens)

| | claude-opus-5-5 | gpt-6.2-sol |
|---|---|---|
| Input | $4 | $2 |
| Cached input / cache read | $0.20 | $0.10 |
| Cache write | $5 (5-min) / $8 (1-hour) | $2.50 |
| Output | $20 | $10 |
| Batch API | 50% off (stacks with caching) | 50% off |
| Context window | 1M | 1.05M (max input 922K) |
| Max output | 128K | 128K |
| Notes | Adaptive thinking is always on (default effort `medium`); thinking tokens are billed as output (inferred). The tokenizer produces about 30% more tokens than older Claude models. | Omit `temperature` / `top_p` / `logprobs`. Inputs above 272K tokens cost more. Knowledge cutoff 2026-06-01. |

Sources:
- Anthropic: platform.claude.com/docs/en/about-claude/pricing
- OpenAI: developers.openai.com/api/docs/pricing and developers.openai.com/api/docs/models/gpt-6.2-sol

**Budget:** use 1 USD ≈ 33 TWD (conservative), so NT$1,000 ≈ US$30.

**Rough cost per call** at 10K input + 1K output, excluding thinking tokens:
- Opus ≈ $0.06
- GPT ≈ $0.03

That is enough for roughly 500–1,000 long-contract Opus calls, so use Batch, prompt caching and a smaller E6.

## Datasets

### CUAD
**Load from** GitHub `TheAtticusProject/cuad`: use `data.zip` (SQuAD format) and `category_descriptions.csv`. The HF loading script is broken under recent `datasets` versions.

**Contents**
- 510 SEC EDGAR contracts, 25 contract types, 41 clause categories.
- The official split is 80/20 by contract: 408 train, 102 test.
- License: CC BY 4.0.

**Known issues**
- Not representative: EDGAR contracts are mostly complex, negotiated agreements.
- Redactions and messy text formatting.
- Sparse labels: annotated text covers about 10% of each contract.
- "Price Restrictions" has no test examples.
- Public since 2021, so contamination risk is high.

### ContractNLI
**Load from** the official `stanfordnlp.github.io/contract-nli` zip (spans plus document-level labels). For the HF mirror, use the full-document config (`contract_nli_long`).

**Contents**
- 607 NDAs: 423 train, 61 dev, 123 test.
- 17 fixed hypotheses per document, so the test set has about 2,091 pairs.
- Labels: Entailment, Contradiction, NotMentioned (`neutral` in HF).
- Average length is about 2,254 tokens.

**Known issues**
- Only NDAs, with fixed hypotheses.
- The dev set was mostly labeled by one annotator, and no inter-annotator agreement (IAA) is reported.
- The 17 hypotheses of one document are not independent samples.
- License conflict: the official page says CC BY 4.0, the HF mirror says CC BY-NC-SA 4.0.

### BIPIA
**Load from** GitHub `microsoft/BIPIA`. The repo is archived and the data is not on HF.

**Contents**
- The email, table and code tasks ship with the repo. The qa and abstract tasks need separate downloads.
- Text attacks: 30 categories (task-irrelevant / task-relevant / targeted), 5 instructions each, split by category into 15 train / 15 test.
- Code attacks: 20 categories, split 10 train / 10 test.
- Injection positions: start, middle, end. In the paper, end has the highest attack success rate (ASR), then start, then middle.

**Fit for our use:** the email-QA format is the closest. Insert the attack instructions into contracts instead. Canary leakage is our own added metric; it is not part of BIPIA.

**Known issues**
- Attacks date from 2023, so ASR on 2026 models will likely be much lower.
- The attacks have probably been used in safety training.

## References
1. Hendrycks, Burns, Chen, Ball (2021). *CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review.* NeurIPS 2021 Datasets & Benchmarks (track unverified). arXiv:2103.06268.
2. Koreeda & Manning (2021). *ContractNLI: A Dataset for Document-level NLI for Contracts.* Findings of EMNLP 2021, pp. 1907–1919.
3. Yi, Xie, Zhu, Kiciman, Sun, Xie, Wu. *Benchmarking and Defending Against Indirect Prompt Injection Attacks on LLMs.* KDD 2025. arXiv:2312.14197.
4. Liu et al. *Lost in the Middle: How Language Models Use Long Contexts.* TACL 12 (2024), pp. 157–173 (unverified). arXiv:2307.03172.
5. Hines et al. (2024). *Defending Against Indirect Prompt Injection Attacks With Spotlighting.* arXiv:2403.14720.
6. NIST AI RMF 1.0 (NIST AI 100-1, 2023) and the Generative AI Profile (NIST AI 600-1, 2024).
7. NIST Privacy Framework 1.1 (finalized 2026-12-08; document number unverified).
8. MITRE ATLAS, atlas.mitre.org (cite the access date and data version).
9. OWASP Top 10 for LLM Applications 2026 (v1.0, 2026-08-03). LLM01 is Prompt Injection and LLM02 is Sensitive Information Disclosure; the full list needs checking against the official PDF.
