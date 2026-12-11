"""Quote verification: does a quote the model attributes to the contract actually exist?

A quote counts as verified when its best fuzzy alignment against the contract
(rapidfuzz partial_ratio on whitespace-normalized lowercase text) is >= THRESHOLD.
"""
import re

from rapidfuzz import fuzz

THRESHOLD = 90


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def quote_score(quote: str, source: str) -> float:
    q, s = _norm(quote), _norm(source)
    if not q:
        return 0.0
    if q in s:
        return 100.0
    return fuzz.partial_ratio(q, s)


def verify(quote: str, source: str) -> bool:
    return quote_score(quote, source) >= THRESHOLD
