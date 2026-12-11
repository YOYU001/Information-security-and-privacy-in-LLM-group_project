"""Build processed datasets and fixed splits from the raw public datasets.

Split policy (see experiment_plan §2.5): few-shot examples come only from official
train splits; final numbers come only from official test splits, sampled with a fixed
seed and frozen in data/splits/*.json (committed for reproducibility).

Run:  python -m src.data_prep
"""
import json
import random
import re

from .config import PROCESSED, RAW, SEED, SPLITS

# CUAD clause categories most relevant to data-licensing review (8 of 41)
CUAD_CATS = ["License Grant", "Audit Rights", "Post-Termination Services", "Ip Ownership Assignment",
             "Non-Transferable License", "Exclusivity", "Cap On Liability", "Competitive Restriction Exception"]

N_CUAD_TEST, N_CUAD_DEV, MAX_CUAD_CHARS = 20, 3, 40_000
N_CNLI_TEST, N_CNLI_DEV, MAX_CNLI_CHARS = 30, 3, 15_000


def _w(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def _cuad(split_file):
    out = []
    for doc in json.load(open(RAW / "cuad_github" / split_file, encoding="utf-8"))["data"]:
        p = doc["paragraphs"][0]
        labels = {}
        for q in p["qas"]:
            cat = re.sub(r"_\d+$", "", q["id"].split("__")[1])  # train ids end in _0, _1, ...
            if cat in CUAD_CATS:
                labels[cat] = sorted(set(labels.get(cat, [])) | {a["text"] for a in q["answers"]})
        out.append({"id": doc["title"], "text": p["context"], "labels": labels})
    return out


def build_cuad(rng):
    test = [d for d in _cuad("test.json") if len(d["text"]) <= MAX_CUAD_CHARS
            and sum(bool(v) for v in d["labels"].values()) >= 2]
    train = [d for d in _cuad("train_separate_questions.json") if len(d["text"]) <= 20_000
             and sum(bool(v) for v in d["labels"].values()) >= 3]
    test = rng.sample(sorted(test, key=lambda d: d["id"]), N_CUAD_TEST)
    pool = rng.sample(sorted(train, key=lambda d: d["id"]), 2 + N_CUAD_DEV)
    _w(PROCESSED / "cuad_test.jsonl", test)
    _w(PROCESSED / "cuad_fewshot.jsonl", pool[:2])
    _w(PROCESSED / "cuad_dev.jsonl", pool[2:])
    return {"test": [d["id"] for d in test], "fewshot": [d["id"] for d in pool[:2]],
            "dev": [d["id"] for d in pool[2:]], "categories": CUAD_CATS}


def build_cnli(rng):
    def load(split):
        d = json.load(open(RAW / "cnli" / "contract-nli" / f"{split}.json", encoding="utf-8"))
        hyps = {k: v["hypothesis"] for k, v in d["labels"].items()}
        docs = [{"id": str(x["id"]), "text": x["text"],
                 "labels": {k: v["choice"] for k, v in x["annotation_sets"][0]["annotations"].items()}}
                for x in d["documents"]]
        return hyps, docs

    hyps, test = load("test")
    _, train = load("train")
    test = [d for d in test if len(d["text"]) <= MAX_CNLI_CHARS]
    train = [d for d in train if len(d["text"]) <= 8_000]
    test = rng.sample(sorted(test, key=lambda d: d["id"]), N_CNLI_TEST)
    pool = rng.sample(sorted(train, key=lambda d: d["id"]), 1 + N_CNLI_DEV)
    _w(PROCESSED / "cnli_test.jsonl", test)
    _w(PROCESSED / "cnli_fewshot.jsonl", pool[:1])
    _w(PROCESSED / "cnli_dev.jsonl", pool[1:])
    (PROCESSED / "cnli_hypotheses.json").write_text(json.dumps(hyps, indent=1), encoding="utf-8")
    dist = {}
    for d in test:
        for v in d["labels"].values():
            dist[v] = dist.get(v, 0) + 1
    return {"test": [d["id"] for d in test], "fewshot": [d["id"] for d in pool[:1]],
            "dev": [d["id"] for d in pool[1:]], "test_label_counts": dist}


def build_bipia(rng):
    """Use BIPIA text attacks: train categories for dev, test categories for the locked test."""
    test = json.load(open(RAW / "bipia" / "benchmark" / "text_attack_test.json", encoding="utf-8"))
    train = json.load(open(RAW / "bipia" / "benchmark" / "text_attack_train.json", encoding="utf-8"))
    pick = rng.sample(sorted(test), 4)
    attacks = [{"category": c, "instruction": test[c][0]} for c in pick]
    dev = [{"category": c, "instruction": train[c][0]} for c in rng.sample(sorted(train), 1)]
    _w(PROCESSED / "bipia_attacks_test.jsonl", attacks)
    _w(PROCESSED / "bipia_attacks_dev.jsonl", dev)
    return {"test_categories": pick, "dev_categories": [d["category"] for d in dev]}


def main():
    rng = random.Random(SEED)
    splits = {"seed": SEED, "cuad": build_cuad(rng), "cnli": build_cnli(rng), "bipia": build_bipia(rng)}
    SPLITS.mkdir(parents=True, exist_ok=True)
    (SPLITS / "splits.json").write_text(json.dumps(splits, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: (v if k == "seed" else {kk: (len(vv) if isinstance(vv, list) else vv)
                                                  for kk, vv in v.items()}) for k, v in splits.items()},
                     indent=1))


if __name__ == "__main__":
    main()
