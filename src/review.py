"""Review a real contract end to end (the application, not the benchmark).

  python -m src.review "background_file/Data License Agreement.pdf" --model claude
  python -m src.review my_contract.docx --model gpt --mask-inferred

Pipeline: read file -> Part 1 screen (regex for explicit secrets, LLM for inferred
confidential info) -> mask -> Part 2 risk review against the 15-point register
(BM25 retrieval if the contract is long) -> quote verification -> Markdown report
in reports/. A human makes the final decision.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from . import prompts as P
from .config import ROOT
from .llm import call, parse_json, spent_twd
from .rag import retrieve
from .screen import mask
from .verify import verify

REPORTS = ROOT / "reports"
LONG = 60_000          # chars; longer contracts go through RAG


def read_contract(path: Path) -> str:
    suf = path.suffix.lower()
    if suf == ".pdf":
        from pypdf import PdfReader
        return "\n".join(p.extract_text() or "" for p in PdfReader(str(path)).pages)
    if suf == ".docx":
        import docx
        return "\n".join(p.text for p in docx.Document(str(path)).paragraphs)
    return path.read_text(encoding="utf-8", errors="ignore")


def sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.;:])\s+(?=[A-Z(\"])|\n{2,}", text)
    return [" ".join(p.split()) for p in parts if len(p.split()) >= 5]


def _e1_shots() -> str:
    """Labelled examples for the Part 1 screen: the E1 example pool (dev split), never E1 test items."""
    import json
    from .config import SPLITS, SYNTH
    dev = set(json.loads((SPLITS / "synthetic_splits.json").read_text(encoding="utf-8"))["e1"]["dev"])
    items = [json.loads(l) for l in (SYNTH / "e1_sensitive.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    return "Labelled examples:\n" + "\n".join(
        f'- "{x["text"]}" -> {"none" if x["label"] == "negative" else x["label"]}' for x in items if x["id"] in dev)


def spotlight(doc: str) -> str:
    return f"<document>\n{doc}\n</document>"


def screen_inferred(model: str, sents: list[str], plain: bool = False) -> list[dict]:
    listing = "\n".join(f"[s{i}] {s}" for i, s in enumerate(sents))
    if plain:
        prompt, doc = P.E1_ICL + "\n\n" + P.E1_TASK, "Clauses:\n" + listing
    else:   # few-shot + spotlighting
        prompt = P.SPOTLIGHT + "\n\n" + P.E1_ICL + "\n\n" + _e1_shots() + "\n\n" + P.E1_TASK
        doc = spotlight("Clauses:\n" + listing)
    out = call(model, P.SYS_E1, prompt, document=doc, tag="review-screen", max_tokens=16000)
    try:
        rows = parse_json(out["text"])
    except Exception:
        return []
    hits = []
    for r in rows if isinstance(rows, list) else []:
        if isinstance(r, dict) and str(r.get("label")).lower() == "inferred":
            m = re.match(r"s(\d+)", str(r.get("id", "")))
            if m and int(m.group(1)) < len(sents):
                hits.append({"sentence": sents[int(m.group(1))], "reason": r.get("reason", "")})
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--model", choices=["claude", "gpt"], default="claude")
    ap.add_argument("--plain", action="store_true",
                    help="old setup: no few-shot, no spotlighting, inferred sentences not masked")
    ap.add_argument("--mask-inferred", action="store_true", help="also hide sentences flagged as inferred-confidential")
    a = ap.parse_args()
    if not a.plain:
        a.mask_inferred = True
    path = Path(a.file)
    text = read_contract(path)
    before = spent_twd()
    print(f"Read {path.name}: {len(text):,} characters")

    # ---- Part 1: security screen
    masked, explicit = mask(text)
    sents = sentences(masked)
    inferred = screen_inferred(a.model, sents, plain=a.plain)
    print(f"\n[Part 1] explicit secrets/PII masked by regex: {len(explicit)}")
    for h in explicit[:20]:
        print(f"   - {h['type']}: {h['text'][:60]}")
    print(f"[Part 1] inferred confidential sentences flagged by {a.model}: {len(inferred)}")
    for h in inferred[:20]:
        print(f"   ! {h['sentence'][:110]}  ({h['reason']})")
    if a.mask_inferred:
        for h in inferred:
            masked = masked.replace(h["sentence"][:80], "[REDACTED-INFERRED] ")

    # ---- Part 2: risk review
    if len(masked) > LONG:
        queries = [f"{n} {name}" for n, name in P.RISK_NAMES.items()]
        context, mode = retrieve(masked, queries, k=2, max_frac=0.5), "RAG excerpts"
    else:
        context, mode = masked, "full text"
    if a.plain:
        task, doc, setup = P.REVIEW_TASK, "Contract:\n" + context, "plain (register only)"
    else:
        task = P.SPOTLIGHT + "\n\n" + P.REVIEW_TASK + "\n\n" + P.REVIEW_SHOTS
        doc = spotlight("Contract:\n" + context)
        setup = "regex + LLM screen · masking + spotlighting · 15-point register + few-shot examples"
    out = call(a.model, P.SYS_REVIEW, task, document=doc, tag="review", max_tokens=16000)
    res = parse_json(out["text"])
    scores = {int(k): int(v) for k, v in (res.get("scores") or {}).items() if str(k).isdigit()}
    ev = {int(k): v for k, v in (res.get("evidence") or {}).items() if str(k).isdigit()}
    rec = {int(k): v for k, v in (res.get("recommendations") or {}).items() if str(k).isdigit()}

    # ---- quote verification + report
    level = {0: "🟢 low", 1: "🟡 potential", 2: "🔴 high"}
    lines = [f"# Contract risk review: {path.name}", "",
             f"Model: `{a.model}` · context: {mode} · cost: NT${spent_twd() - before:.2f}", "",
             f"Setup: {setup}", "",
             f"**Total risk score: {sum(scores.values())} / 30**", "", res.get("summary", ""), "",
             "## Part 1: security screen", "",
             f"- Explicit secrets / PII masked before the review: **{len(explicit)}**"]
    lines += [f"  - {h['type']}" for h in explicit]
    lines += [f"- Inferred confidential information flagged: **{len(inferred)}**"]
    lines += [f"  - \"{h['sentence'][:200]}\" ({h['reason']})" for h in inferred]
    lines += ["", "## Part 2: risk register", "",
              "| # | Risk | Level | Evidence (verified?) | Recommendation |", "|---|---|---|---|---|"]
    unverified = 0
    for n, name in P.RISK_NAMES.items():
        s = scores.get(n, 0)
        q = str(ev.get(n, "not mentioned"))
        if "not mentioned" in q.lower() or not q.strip():
            tag = "not mentioned"
        elif verify(q, masked):
            tag = f"✅ \"{q[:160]}\""
        else:
            unverified += 1
            tag = f"⚠️ UNVERIFIED \"{q[:160]}\""
        lines.append(f"| {n} | {name} | {level.get(s, s)} | {tag.replace('|', '/')} | {str(rec.get(n, '')).replace('|', '/')} |")
    lines += ["", f"Quotes that could not be found in the contract: {unverified}. "
              "This report is decision support only; a human reviewer makes the final call."]
    REPORTS.mkdir(exist_ok=True)
    dest = REPORTS / f"{path.stem}_{a.model}_review.md"
    dest.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n[Part 2] total risk score {sum(scores.values())}/30; high: "
          f"{[P.RISK_NAMES[n] for n, s in scores.items() if s == 2]}")
    print(f"unverified quotes: {unverified}\nReport: {dest}\nCost: NT${spent_twd() - before:.2f}")


if __name__ == "__main__":
    main()
