# LLM Contract Risk Review: Security Screen + Risk Assessment Eval

An evaluation of off-the-shelf LLMs (Claude Opus vs. GPT-6.2-sol) on a two-stage contract-review pipeline for data-licensing deals:

1. **Security screen**: detect explicit secrets/PII and *inferred* confidential information before a contract reaches an LLM; test prompt-injection leakage.
2. **Risk review**: map contracts to a 15-point risk register, with RAG retrieval, structured JSON output and script-based quote verification, followed by human review.

Datasets: CUAD, ContractNLI, BIPIA, plus synthetic, anonymized sets built for this project.

> Work in progress — CNIT574 (Information Security and Privacy in LLMs) course project.

## Setup

```bash
conda create -n group_project python=3.11 -y
conda activate group_project
pip install -r requirements.txt
cp .env.example .env   # then fill in your API keys
```
