"""Project-wide paths, model settings, prices and budget."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RAW = DATA / "raw"
PROCESSED = DATA / "processed"
SPLITS = DATA / "splits"
SYNTH = DATA / "synthetic"
RESULTS = ROOT / "results"
CACHE = DATA / "cache"          # gitignored: one JSON per API call
COST_LOG = RESULTS / "cost_log.csv"

SEED = 2026

# Models under test. "effort" is the only depth control: neither model accepts temperature 0.
MODELS = {
    "claude": {"provider": "anthropic", "id": "claude-opus-5-5", "effort": "medium"},
    "gpt": {"provider": "openai", "id": "gpt-6.2-sol", "effort": "medium"},
}

# USD per 1M tokens (official pricing pages, checked 2026-12-11; see docs/research_notes.md)
PRICES = {
    "claude-opus-5-5": {"input": 4.00, "cache_write": 5.00, "cache_read": 0.20, "output": 20.00},
    "gpt-6.2-sol": {"input": 2.00, "cache_write": 2.00, "cache_read": 0.10, "output": 10.00},
}

USD_TO_TWD = 33.0           # conservative
BUDGET_TWD = 1000.0
PAUSE_AT_TWD = 950.0        # user approved up to NT$1,000 for the whole project (2026-12-11); keep a margin
