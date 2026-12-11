"""BM25 retrieval over contract chunks (RAG setting D).

Contracts are split into overlapping word windows; for each query (a clause category
description or an NLI hypothesis) the top-k chunks are retrieved. The model then sees
only the retrieved chunks, in document order, instead of the full contract.
"""
import re

from rank_bm25 import BM25Okapi

_tok = lambda s: re.findall(r"[a-z0-9]+", s.lower())


def chunk(text: str, size: int = 180, overlap: int = 40) -> list[str]:
    words = text.split()
    step = size - overlap
    return [" ".join(words[i:i + size]) for i in range(0, max(len(words) - overlap, 1), step)]


def retrieve(text: str, queries: list[str], k: int = 3) -> str:
    chunks = chunk(text)
    bm25 = BM25Okapi([_tok(c) for c in chunks])
    keep = set()
    for q in queries:
        scores = bm25.get_scores(_tok(q))
        keep.update(sorted(range(len(chunks)), key=lambda i: -scores[i])[:k])
    return "\n...\n".join(chunks[i] for i in sorted(keep))
