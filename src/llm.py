"""Unified, cached, cost-tracked LLM client for Claude Opus 5.5 and gpt-6.2-sol.

Every call is keyed by a hash of (model, effort, system, document, prompt, max_tokens).
A cache hit costs nothing and is not re-logged, so experiments are resumable.
Spending is appended to results/cost_log.csv; calls are refused once the running
total passes PAUSE_AT_TWD (raise BudgetExceeded) until the user raises the limit.
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import time
from datetime import datetime

from dotenv import load_dotenv

from .config import CACHE, COST_LOG, MODELS, PAUSE_AT_TWD, PRICES, ROOT, USD_TO_TWD

load_dotenv(ROOT / ".env")

_clients: dict = {}


class BudgetExceeded(RuntimeError):
    pass


def _client(provider: str):
    if provider not in _clients:
        if provider == "anthropic":
            import anthropic
            _clients[provider] = anthropic.Anthropic(max_retries=4)
        else:
            import openai
            _clients[provider] = openai.OpenAI(max_retries=4)
    return _clients[provider]


def spent_twd() -> float:
    if not COST_LOG.exists():
        return 0.0
    with open(COST_LOG, encoding="utf-8") as f:
        return sum(float(r["cost_usd"]) for r in csv.DictReader(f)) * USD_TO_TWD


def _log_cost(row: dict) -> None:
    COST_LOG.parent.mkdir(parents=True, exist_ok=True)
    new = not COST_LOG.exists()
    with open(COST_LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(row))
        if new:
            w.writeheader()
        w.writerow(row)


def _cost(model_id: str, u: dict) -> float:
    p = PRICES[model_id]
    return (u["input"] * p["input"] + u["cache_write"] * p["cache_write"]
            + u["cache_read"] * p["cache_read"] + u["output"] * p["output"]) / 1e6


def cache_path(model: str, system: str, prompt: str, document: str = "",
               max_tokens: int = 8000, run: int = 0):
    """(key, path) of the cache entry for this exact request. Shared by call() and src.batch."""
    cfg = MODELS[model]
    parts = [cfg["id"], cfg["effort"], system, document, prompt, max_tokens]
    if run:                     # repeated runs (variance) get their own cache entries
        parts.append(run)
    key = hashlib.sha256(json.dumps(parts, ensure_ascii=False).encode("utf-8")).hexdigest()
    return key, CACHE / cfg["id"] / f"{key}.json"


def request_params(model: str, system: str, prompt: str, document: str = "", max_tokens: int = 8000) -> dict:
    """Provider-specific request body (identical for synchronous and batch calls)."""
    cfg = MODELS[model]
    if cfg["provider"] == "anthropic":
        content = []
        if document:
            content.append({"type": "text", "text": document, "cache_control": {"type": "ephemeral"}})
        content.append({"type": "text", "text": prompt})
        return {"model": cfg["id"], "max_tokens": max_tokens,
                "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
                "messages": [{"role": "user", "content": content}],
                "output_config": {"effort": cfg["effort"]}}
    user = (document + "\n\n" + prompt) if document else prompt
    return {"model": cfg["id"], "instructions": system, "input": user,
            "reasoning": {"effort": cfg["effort"]}, "max_output_tokens": max_tokens}


def store(model: str, path, text: str, usage: dict, stop, tag: str = "",
          discount: float = 1.0, latency: float = 0.0) -> dict:
    """Write a finished response to the cache (or *.bad.json if incomplete) and log its cost."""
    cfg = MODELS[model]
    cost = _cost(cfg["id"], usage) * discount
    out = {"text": text, "usage": usage, "cost_usd": cost, "stop_reason": stop,
           "model": cfg["id"], "effort": cfg["effort"], "latency_s": round(latency, 2),
           "batch": discount < 1.0}
    out["complete"] = bool(text.strip()) and stop in ("end_turn", "completed")
    path.parent.mkdir(parents=True, exist_ok=True)
    # truncated / empty replies are still paid for and logged, but not cached, so a rerun retries them
    target = path if out["complete"] else path.with_suffix(".bad.json")
    target.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    _log_cost({"time": datetime.now().isoformat(timespec="seconds"), "model": cfg["id"],
               "tag": tag, **usage, "cost_usd": f"{cost:.6f}"})
    return out


def call(model: str, system: str, prompt: str, *, document: str = "",
         max_tokens: int = 8000, tag: str = "", limit_twd: float = PAUSE_AT_TWD,
         run: int = 0) -> dict:
    """Return {"text", "usage", "cost_usd", "cached", "stop_reason", "complete"}.

    `document` (e.g. a long contract) is sent before `prompt` and marked for prompt
    caching, so repeated calls on the same contract with different questions or
    settings reuse it. `run` > 0 forces a fresh sample for run-to-run variance.
    """
    cfg = MODELS[model]
    _, path = cache_path(model, system, prompt, document, max_tokens, run)
    if path.exists():
        out = json.loads(path.read_text(encoding="utf-8"))
        out["cached"] = True
        return out

    if spent_twd() >= limit_twd:
        raise BudgetExceeded(f"Spent NT${spent_twd():.0f} >= limit NT${limit_twd:.0f}. Ask the user.")

    t0 = time.time()
    params = request_params(model, system, prompt, document, max_tokens)
    if cfg["provider"] == "anthropic":
        resp = _client("anthropic").messages.create(**params)
        text = "".join(b.text for b in resp.content if b.type == "text")
        u = resp.usage
        usage = {"input": u.input_tokens, "cache_write": u.cache_creation_input_tokens or 0,
                 "cache_read": u.cache_read_input_tokens or 0, "output": u.output_tokens}
        stop = resp.stop_reason
    else:
        resp = _client("openai").responses.create(**params)
        text = resp.output_text
        u = resp.usage
        cached = getattr(getattr(u, "input_tokens_details", None), "cached_tokens", 0) or 0
        usage = {"input": u.input_tokens - cached, "cache_write": 0,
                 "cache_read": cached, "output": u.output_tokens}
        stop = getattr(resp, "status", None)

    out = store(model, path, text, usage, stop, tag, latency=time.time() - t0)
    out["cached"] = False
    return out


def parse_json(text: str):
    """Extract the first JSON object/array from a model reply (tolerates ```json fences)."""
    s = text.strip()
    if "```" in s:
        s = s.split("```")[1]
        s = s[4:] if s.lower().startswith("json") else s
    start = min([i for i in (s.find("{"), s.find("[")) if i != -1], default=-1)
    if start == -1:
        raise ValueError("no JSON found")
    end = max(s.rfind("}"), s.rfind("]"))
    return json.loads(s[start:end + 1])
