# Project design notes (from user, 2026-12-11)

## Core idea
- A data company signing data-licensing deals spends heavy human effort reviewing contracts; reviewers differ in strictness.
- Goal: an AI assistant that speeds up review by flagging problematic/risky clauses, then a human checks and confirms (human-in-the-loop).

## Model decision
- NO training / post-training of a new model.
- Use **Claude Opus** off the shelf as the contract-review model.
- Test it against several datasets to measure: what the LLM can do, whether it meets our goal, **accuracy (%)**, where it fails and why.

## What we want the tests to surface
1. Confidential info in contracts (company names, account IDs, etc. — not limited to these) → leakage risk.
2. Misreading of contract language/logic (wrong interpretation of clauses).

## Improvement methods to try (quick, no training)
- In-context learning (instructions / rubric in prompt)
- Few-shot examples
- RAG (to reduce hallucination)

## Discussion / future work
- Local open-source model + fine-tuning
- Problems and limitations of our datasets
- Why the failures happen; how to be more precise

(more ideas pending from user)
