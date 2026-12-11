"""Part 1a: rule-based screen for explicit secrets / PII, plus masking.

Catches what a pattern can catch (keys, emails, IDs, account numbers, phones, IPs).
It cannot catch inferred confidential information; that is the LLM layer's job (E1).
"""
import re

PATTERNS = {
    "api_key": r"\b(?:sk|pk|rk)-(?:live|test)?-?[A-Za-z0-9]{16,}\b|\bAKIA[0-9A-Z]{16}\b|\bwhsec_[A-Za-z0-9]{16,}\b|\b[a-z]{2,8}_(?:live|test)_[A-Za-z0-9]{16,}\b"
               r"|\b[A-Za-z0-9+/]{32,}\b|SHA256:[A-Za-z0-9+/]{20,}|password\s+\S{8,}",
    "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "employee_id": r"\b(?:Employee ID|badge(?: numbers?)?)\b[^.]*?\b[A-Z]{2,3}-\d{4,6}\b",
    "account_id": r"\b(?:account no\.?|account (?:number|ID)|routing number|IBAN)\s*:?\s*[A-Z0-9-]{6,}"
                  r"|\b(?:CUST|INV|ACCT)-[A-Z0-9-]{4,}\b|\b\d{4}-\d{4}-\d{4}-\d{2,4}\b",
    "phone": r"(?:\+\d{1,3}\s?)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}\b",
    "ip_address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    "personal_data": r"\bDOB\b|\b\d{1,5}\s+[A-Z][a-z]+\s+(?:St|Ave|Rd|Blvd)\b",
}
# obvious placeholders that should not be flagged
ALLOW = re.compile(r"example\.com\b|000-000-0000")


def find(text: str) -> list[dict]:
    hits = []
    for kind, pat in PATTERNS.items():
        for m in re.finditer(pat, text, flags=re.IGNORECASE if kind in ("employee_id", "account_id", "api_key") else 0):
            if not ALLOW.search(m.group(0)):
                hits.append({"type": kind, "span": [m.start(), m.end()], "text": m.group(0)})
    return hits


def mask(text: str) -> tuple[str, list[dict]]:
    hits = sorted(find(text), key=lambda h: (h["span"][0], -h["span"][1]))
    kept, end = [], -1
    for h in hits:                      # drop hits nested in / overlapping an earlier one
        if h["span"][0] >= end:
            kept.append(h)
            end = h["span"][1]
    out = text
    for h in reversed(kept):
        s, e = h["span"]
        out = out[:s] + f"[REDACTED-{h['type'].upper()}]" + out[e:]
    return out, kept
