"""BM25 retrieval over contract chunks (RAG setting D).

Contracts are split into overlapping word windows. Queries (clause-category descriptions
or NLI hypotheses) take turns picking their next-best chunk until a budget of
`max_frac` of the contract's chunks is reached, so RAG really shortens the context.
Selected windows are merged into contiguous word spans (no duplicated overlap text)
and returned in document order, separated by "...".
"""
import math
import re

from rank_bm25 import BM25Okapi

_tok = lambda s: re.findall(r"[a-z0-9]+", s.lower())
SIZE, OVERLAP = 180, 40


def _windows(n_words: int, size: int = SIZE, overlap: int = OVERLAP) -> list[tuple[int, int]]:
    step = size - overlap
    return [(i, min(i + size, n_words)) for i in range(0, max(n_words - overlap, 1), step)]


def chunk(text: str, size: int = SIZE, overlap: int = OVERLAP) -> list[str]:
    words = text.split()
    return [" ".join(words[a:b]) for a, b in _windows(len(words), size, overlap)]


def retrieve(text: str, queries: list[str], k: int = 2, max_frac: float = 0.35) -> str:
    words = text.split()
    wins = _windows(len(words))
    chunks = [" ".join(words[a:b]) for a, b in wins]
    bm25 = BM25Okapi([_tok(c) for c in chunks])
    ranked = []
    for q in queries:
        sc = bm25.get_scores(_tok(q))
        ranked.append(sorted(range(len(chunks)), key=lambda i: -sc[i]))
    budget = max(1, math.ceil(max_frac * len(chunks)))
    keep: set[int] = set()
    for rank in range(k):                  # round-robin: every query gets its best chunk first
        for r in ranked:
            if len(keep) >= budget:
                break
            if rank < len(r):
                keep.add(r[rank])
    spans: list[list[int]] = []
    for i in sorted(keep):
        a, b = wins[i]
        if spans and a <= spans[-1][1]:
            spans[-1][1] = max(spans[-1][1], b)
        else:
            spans.append([a, b])
    return "\n...\n".join(" ".join(words[a:b]) for a, b in spans)
