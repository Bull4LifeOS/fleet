"""superleader.dm_rules - decide whether a direct message is an ask worth sending.

A lead's inbox should hold only asks. This module is the gate every DM passes: it
inspects the first word (after an optional "<agent> -> <agent>:" prefix) and rejects
acknowledgements, status reports and anything that looks like a secret.
"""


import re

ASK_WORDS = {"HELP", "ANSWER", "FIX", "MERGE", "ALARM", "STOP"}
STATUS_WORDS = {"DONE", "READY", "LANDED"}
ACK_WORDS = {"thanks", "ok", "noted", "done", "landed", "ready"}

_PREFIX_RE = re.compile(r"^\S+\s*->\s*\S+:\s*")
_KEY_PATTERNS = (
    re.compile(r"sk-\S{20,}"),
    re.compile(r"[0-9a-fA-F]{32,}"),
    re.compile(r"[A-Za-z0-9+/]{32,}"),
)


def _looks_like_key(text):
    return any(p.search(text) for p in _KEY_PATTERNS)


def classify(text):
    """Classify a DM. Return {'ok': bool, 'kind': first word or None, 'why': str}.

    An optional "<agent> -> <agent>:" prefix is skipped before reading the first
    word. A DM is allowed only when its first word is an ask word (HELP, ANSWER,
    FIX, MERGE, ALARM, STOP) and it is not a bare acknowledgement or key-like.
    """
    if not isinstance(text, str):
        text = "" if text is None else str(text)
    raw = text
    body = text.strip()
    m = _PREFIX_RE.match(body)
    if m:
        body = body[m.end():]
    tokens = body.split()
    kind = tokens[0] if tokens else None

    if _looks_like_key(body):
        return {"ok": False, "kind": kind, "why": "looks like a key: never send one"}
    if kind in STATUS_WORDS:
        return {"ok": False, "kind": kind, "why": "status goes on the row"}
    if kind not in ASK_WORDS:
        return {"ok": False, "kind": kind, "why": "no ask word"}
    if (len(tokens) >= 2 and len(tokens) < 8
            and all(t.lower() in ACK_WORDS for t in tokens[1:])):
        return {"ok": False, "kind": kind, "why": "an ack goes on the row, not in a DM"}
    return {"ok": True, "kind": kind, "why": ""}
