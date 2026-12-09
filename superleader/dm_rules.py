"""superleader.dm_rules - decide whether a direct message is an ask worth sending.

A lead's inbox should hold only asks. This module is the gate every DM passes: it
inspects the first word (after an optional "<agent> -> <agent>:" prefix) and rejects
acknowledgements, status reports and anything that looks like a secret.
"""


import re
import unicodedata

ASK_WORDS = {"HELP", "ANSWER", "FIX", "MERGE", "ALARM", "STOP"}
STATUS_WORDS = {"DONE", "READY", "LANDED"}
ACK_WORDS = {"thanks", "ok", "noted", "done", "landed", "ready"}

_KEY_PATTERNS = (
    re.compile(r"sk-\S{20,}", re.IGNORECASE),
    re.compile(r"[0-9a-fA-F]{32,}"),
    re.compile(r"[A-Za-z0-9+/]{32,}"),
)
_WHITESPACE_RE = re.compile(r"\s*")
_NONSPACE_RE = re.compile(r"\S*")
_SPACE_RE = re.compile(r"\s")
# Sentence punctuation clinging to a word is not part of the word, so
# "HELP:" and "thanks!" classify like "HELP" and "thanks".
_WORD_PUNCT = ".,;:!?()[]{}\"'`"
# Invisible formatting characters carry no meaning for the gate and
# must not hide a word or split a key-shaped value into hiding.
_INVISIBLE = {ord(ch): None for ch in "\ufeff\u200b\u200c\u200d\u2060"}


def _looks_like_key(text):
    """Return True when text holds a key-shaped run, so it is never sent."""
    return any(p.search(text) for p in _KEY_PATTERNS)


def _coerce_text(text):
    """Return text as a plain str without ever raising on bad input.

    Byte input is decoded as UTF-8 with replacement (str(b'...') would
    wrap the message in b'...' and hide its first word), and any other
    non-string is converted with str(); a conversion that itself fails
    yields an empty string so the caller fails closed.
    """
    if text is None:
        return ""
    if isinstance(text, (bytes, bytearray, memoryview)):
        try:
            return bytes(text).decode("utf-8", "replace")
        except Exception:
            return ""
    try:
        return str(text)
    except Exception:
        return ""


def _strip_agent_prefix(body):
    """Remove one optional "<agent> -> <agent>:" prefix from body.

    This parses with find and bounded scans instead of one backtracking
    pattern, because a long run of "a->a->..." repetitions made that
    pattern quadratic. Any prefix shape that does not fit the documented
    form leaves body unchanged.
    """
    arrow = body.find("->")
    if arrow <= 0:
        return body
    head = body[:arrow].rstrip()
    if not head or _SPACE_RE.search(head):
        return body
    start = _WHITESPACE_RE.match(body, arrow + 2).end()
    run_end = _NONSPACE_RE.match(body, start).end()
    colon = body.rfind(":", start, run_end)
    if colon < start + 1:
        return body
    return body[_WHITESPACE_RE.match(body, colon + 1).end():]


def _first_word(token):
    """Return token without trailing punctuation, keeping its spelling.

    Only trailing punctuation is removed, so a leading bracket (as in
    the text form of a list) cannot disguise a word. A token that is
    all punctuation keeps its original form, so the returned kind is
    never an empty string for a non-empty token.
    """
    word = token.rstrip(_WORD_PUNCT)
    return word if word else token


def classify(text):
    """Classify a DM. Return {'ok': bool, 'kind': first word or None, 'why': str}.

    An optional "<agent> -> <agent>:" prefix is skipped before reading the first
    word. A DM is allowed only when its first word is an ask word (HELP, ANSWER,
    FIX, MERGE, ALARM, STOP) and it is not a bare acknowledgement or key-like.
    """
    body = _coerce_text(text)
    body = unicodedata.normalize("NFKC", body).translate(_INVISIBLE).strip()
    body = _strip_agent_prefix(body)
    tokens = body.split()
    kind = _first_word(tokens[0]) if tokens else None

    if _looks_like_key(body):
        return {"ok": False, "kind": kind, "why": "looks like a key: never send one"}
    if kind in STATUS_WORDS:
        return {"ok": False, "kind": kind, "why": "status goes on the row"}
    if kind not in ASK_WORDS:
        return {"ok": False, "kind": kind, "why": "no ask word"}
    if (len(tokens) >= 2 and len(tokens) < 8
            and all(t.rstrip(_WORD_PUNCT).lower() in ACK_WORDS for t in tokens[1:])):
        return {"ok": False, "kind": kind, "why": "an ack goes on the row, not in a DM"}
    return {"ok": True, "kind": kind, "why": ""}


# Everyday steps an agent can take itself; asking a human to do one of these
# is the self-doable failure. Only these words are new; the ask-word list
# comes from classify() (ASK_WORDS) and the first word is read by it too.
_SELF_DOABLE_VERBS = ("restart", "rerun", "run", "install", "open", "check",
                      "push", "merge", "retry", "delete")

# Topics only a human can settle: if the message names one of these, the ask
# is legitimate even when it also names an everyday step.
_HUMAN_ONLY_TOPICS = ("payment", "money", "key value", "account",
                      "public post", "live bot")

# Words that, when they immediately follow a verb, show the verb describes
# work already finished rather than a step being handed over.
_COMPLETED_MARKERS = {"done", "green", "passed", "ok", "okay", "complete",
                      "completed", "finished", "success", "successful"}

_SELF_DOABLE_VERB_RE = re.compile(
    r"\b(" + "|".join(re.escape(v) for v in _SELF_DOABLE_VERBS) + r")\b",
    re.IGNORECASE)


def gate(text):
    """Gate a DM against the self-doable ask failure.

    Returns ``("refuse", "self-doable: <verb>")`` when the message is an ask
    (its first word is an ask word per :func:`classify`) that hands the reader
    an everyday step from :data:`_SELF_DOABLE_VERBS`, and names none of the
    human-only topics in :data:`_HUMAN_ONLY_TOPICS`. Otherwise returns
    ``("pass", "")``.

    The first word and the ask-word list are taken from :func:`classify`, so
    a message that is not an ask never trips this gate. The verb list is the
    only vocabulary added here.
    """
    if not classify(text).get("ok"):
        return ("pass", "")

    body = _coerce_text(text)
    body = unicodedata.normalize("NFKC", body).translate(_INVISIBLE).strip()
    body = _strip_agent_prefix(body)
    lowered = body.lower()

    if any(topic in lowered for topic in _HUMAN_ONLY_TOPICS):
        return ("pass", "")

    for match in _SELF_DOABLE_VERB_RE.finditer(body):
        after = body[match.end():].lstrip()
        tokens = after.split()
        next_word = tokens[0].rstrip(_WORD_PUNCT).lower() if tokens else ""
        if next_word in _COMPLETED_MARKERS:
            continue
        return ("refuse", "self-doable: %s" % match.group(1).lower())

    return ("pass", "")
