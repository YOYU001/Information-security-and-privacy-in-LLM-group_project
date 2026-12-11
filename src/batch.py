"""Batch API (50% off) for the experiment runs.

The runner (src.run) is executed with llm.call replaced by a collector, so the batch holds
exactly the requests a synchronous run would make (same prompts, same cache keys). Results
are written into the normal cache; afterwards `python -m src.run ... --split test` reads
everything from cache for free, and any request that failed in the batch is retried
synchronously by that same command.

  python -m src.batch submit --split test --name full            # preview: count + cost estimate
  python -m src.batch submit --split test --name full --yes      # actually submit
  python -m src.batch status  --name full
  python -m src.batch collect --name full                        # write finished results to cache
"""
from __future__ import annotations

import argparse
import json
import tempfile

from . import llm
from . import run as R
from .config import MODELS, PAUSE_AT_TWD, PRICES, RESULTS, USD_TO_TWD
from .llm import _client, cache_path, request_params, spent_twd, store

STATE = RESULTS / "batches"
DISCOUNT = 0.5
# average output tokens per call measured in the dev pilot (incl. reasoning), x1.2 safety in estimate
OUT_TOKENS = {"claude": {"e1": 360, "e2": 800, "e3": 1800, "e4": 1900, "e5": 720, "e6": 2900, "e6b": 3000, "mem": 300},
              "gpt": {"e1": 150, "e2": 250, "e3": 650, "e4": 1100, "e5": 350, "e6": 1100, "e6b": 1250, "mem": 150}}
CHARS_PER_TOKEN = {"claude": 2.1, "gpt": 4.0}     # measured: Opus tokenizer counts ~1.9x more tokens


def collect_requests(exps, models, split, limit, settings):
    reqs = {}

    def collector(model, system, prompt, *, document="", tag="", run=0, max_tokens=8000, **kw):
        key, path = cache_path(model, system, prompt, document, max_tokens, run)
        if path.exists():
            out = json.loads(path.read_text(encoding="utf-8"))
            out["cached"] = True
            return out
        reqs[key] = {"model": model, "path": str(path), "tag": tag,
                     "params": request_params(model, system, prompt, document, max_tokens),
                     "chars": len(system) + len(prompt) + len(document)}
        return {"text": "", "usage": {}, "cost_usd": 0.0, "cached": True, "stop_reason": "pending", "complete": False}

    real = llm.call
    llm.call = collector
    try:
        for e in exps:
            for m in models:
                R.EXPS[e](m, settings, split, limit, 0, [])
    finally:
        llm.call = real
    return reqs


def estimate_twd(reqs):
    usd = 0.0
    for r in reqs.values():
        m, exp = r["model"], r["tag"].split("-")[0]
        p = PRICES[MODELS[m]["id"]]
        usd += (r["chars"] / CHARS_PER_TOKEN[m] * p["input"] + OUT_TOKENS[m][exp] * 1.2 * p["output"]) / 1e6
    return usd * DISCOUNT * USD_TO_TWD


def submit(reqs, name):
    STATE.mkdir(parents=True, exist_ok=True)
    state = {"name": name, "batches": {}, "requests": {k: {kk: v[kk] for kk in ("model", "path", "tag")}
                                                       for k, v in reqs.items()}}
    by_provider = {"anthropic": [], "openai": []}
    for k, r in reqs.items():
        by_provider[MODELS[r["model"]]["provider"]].append((k, r))
    if by_provider["anthropic"]:
        b = _client("anthropic").messages.batches.create(
            requests=[{"custom_id": k, "params": r["params"]} for k, r in by_provider["anthropic"]])
        state["batches"]["anthropic"] = b.id
        print("anthropic batch", b.id, len(by_provider["anthropic"]), "requests")
    if by_provider["openai"]:
        with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8") as f:
            for k, r in by_provider["openai"]:
                f.write(json.dumps({"custom_id": k, "method": "POST", "url": "/v1/responses", "body": r["params"]},
                                   ensure_ascii=False) + "\n")
            tmp = f.name
        cl = _client("openai")
        with open(tmp, "rb") as fh:
            up = cl.files.create(file=fh, purpose="batch")
        b = cl.batches.create(input_file_id=up.id, endpoint="/v1/responses", completion_window="24h")
        state["batches"]["openai"] = b.id
        print("openai batch", b.id, len(by_provider["openai"]), "requests")
    (STATE / f"{name}.json").write_text(json.dumps(state, indent=1), encoding="utf-8")


def _load(name):
    return json.loads((STATE / f"{name}.json").read_text(encoding="utf-8"))


def status(name):
    st = _load(name)
    done = True
    if "anthropic" in st["batches"]:
        b = _client("anthropic").messages.batches.retrieve(st["batches"]["anthropic"])
        print("anthropic:", b.processing_status, b.request_counts)
        done &= b.processing_status == "ended"
    if "openai" in st["batches"]:
        b = _client("openai").batches.retrieve(st["batches"]["openai"])
        print("openai:", b.status, b.request_counts)
        done &= b.status in ("completed", "failed", "expired", "cancelled")
    return done


def _openai_text(body):
    parts = []
    for item in body.get("output", []):
        if item.get("type") == "message":
            parts += [c.get("text", "") for c in item.get("content", []) if c.get("type") == "output_text"]
    return "".join(parts)


def collect(name):
    from pathlib import Path
    st = _load(name)
    meta = st["requests"]
    n_ok = n_bad = 0
    if "anthropic" in st["batches"]:
        for e in _client("anthropic").messages.batches.results(st["batches"]["anthropic"]):
            m = meta[e.custom_id]
            if e.result.type != "succeeded":
                n_bad += 1
                continue
            msg = e.result.message
            text = "".join(b.text for b in msg.content if b.type == "text")
            u = msg.usage
            usage = {"input": u.input_tokens, "cache_write": u.cache_creation_input_tokens or 0,
                     "cache_read": u.cache_read_input_tokens or 0, "output": u.output_tokens}
            out = store(m["model"], Path(m["path"]), text, usage, msg.stop_reason, "batch-" + m["tag"], DISCOUNT)
            n_ok += out["complete"]
            n_bad += not out["complete"]
    if "openai" in st["batches"]:
        cl = _client("openai")
        b = cl.batches.retrieve(st["batches"]["openai"])
        if b.output_file_id:
            for line in cl.files.content(b.output_file_id).text.splitlines():
                if not line.strip():
                    continue
                row = json.loads(line)
                m = meta[row["custom_id"]]
                resp = row.get("response") or {}
                if resp.get("status_code") != 200:
                    n_bad += 1
                    continue
                body = resp["body"]
                u = body.get("usage", {})
                cached = (u.get("input_tokens_details") or {}).get("cached_tokens", 0) or 0
                usage = {"input": u.get("input_tokens", 0) - cached, "cache_write": 0,
                         "cache_read": cached, "output": u.get("output_tokens", 0)}
                out = store(m["model"], Path(m["path"]), _openai_text(body), usage, body.get("status"),
                            "batch-" + m["tag"], DISCOUNT)
                n_ok += out["complete"]
                n_bad += not out["complete"]
        if b.error_file_id:
            errs = cl.files.content(b.error_file_id).text.splitlines()
            n_bad += len([x for x in errs if x.strip()])
            print("openai errors (first):", errs[:1])
    print(f"collected: complete={n_ok} failed/incomplete={n_bad}  total spent NT${spent_twd():.1f}")
    print("failed ones are retried synchronously by: python -m src.run <exp> --split <split>")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["submit", "status", "collect"])
    ap.add_argument("--name", required=True)
    ap.add_argument("--exps", nargs="+", default=list(R.EXPS))
    ap.add_argument("--models", nargs="+", default=["claude", "gpt"])
    ap.add_argument("--settings", nargs="+", default=R.ALL_SETTINGS)
    ap.add_argument("--split", choices=["dev", "test"], default="test")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--yes", action="store_true", help="really submit (otherwise preview only)")
    a = ap.parse_args()
    if a.cmd == "submit":
        reqs = collect_requests(a.exps, a.models, a.split, a.limit, a.settings)
        est = estimate_twd(reqs)
        by = {}
        for r in reqs.values():
            k = (r["model"], r["tag"].split("-")[0])
            by[k] = by.get(k, 0) + 1
        for k in sorted(by):
            print(f"  {k[0]:6s} {k[1]:4s} {by[k]:4d} requests")
        print(f"{len(reqs)} uncached requests, estimated NT${est:.0f} (batch price); "
              f"spent so far NT${spent_twd():.1f}; pause limit NT${PAUSE_AT_TWD:.0f}")
        if spent_twd() + est > PAUSE_AT_TWD:
            print("REFUSED: estimate would exceed the pause limit. Ask the user.")
            return
        if a.yes and reqs:
            submit(reqs, a.name)
    elif a.cmd == "status":
        status(a.name)
    else:
        collect(a.name)


if __name__ == "__main__":
    main()
