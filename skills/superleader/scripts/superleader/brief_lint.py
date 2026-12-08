"""Lint a delegation brief: four parts, a runnable check per done-when, no pasted quote, not over-long."""
import re

MAX_LINES = 120
MIN_INTENT_WORDS = 12
PARTS = {
    "intent": r"intent|goal|why",
    "other open rows": r"other (open )?(rows|decisions)|open rows|touching",
    "done-when": r"done[- ]?when|acceptance|done means",
    "files": r"files?|check files",
}
CHECK_RE = re.compile(r"`[^`]*\w[^`]*`|^\s*[-*]?\s*check\s*:", re.I | re.M)


def sections(text):
    """Return {part: body} for headings or 'Part:' lead-ins that name one of the four parts."""
    found, cur, buf = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^\s*(?:#{1,6}\s*|\*\*)?([A-Za-z][A-Za-z \-]*?)\s*(?:\*\*)?\s*(:|$)\s*(.*)$", line)
        head, rest = None, ""
        if m:
            label = m.group(1).strip().lower()
            for part, pat in PARTS.items():
                if re.fullmatch(pat, label):
                    head, rest = part, m.group(3)
                    break
        if head:
            if cur:
                found[cur] = found.get(cur, "") + "\n".join(buf)
            cur, buf = head, ([rest] if rest else [])
        elif cur:
            buf.append(line)
    if cur:
        found[cur] = found.get(cur, "") + "\n".join(buf)
    return found


def lint(text):
    problems = []
    secs = sections(text)
    for part in PARTS:
        if part not in secs or not secs[part].strip():
            problems.append("missing part: %s" % part)
    intent = secs.get("intent", "").strip()
    if intent and len(intent.split()) < MIN_INTENT_WORDS:
        problems.append("thin intent: %d words, need at least %d (say the goal and why)" % (len(intent.split()), MIN_INTENT_WORDS))
    done = secs.get("done-when", "")
    if done.strip():
        items = []
        for l in done.splitlines():
            if re.match(r"^\s*(?:[-*]|\d+[.)])\s+\S", l):
                items.append(l)
            elif items and l.strip() and l[:1].isspace():
                items[-1] += "\n" + l          # a wrapped bullet: its continuation lines belong to it
        items = items or [l for l in done.splitlines() if l.strip()]
        for it in items:
            if not CHECK_RE.search(it):
                problems.append("done-when without a runnable check: %s" % it.strip()[:70])
    lines = text.splitlines()
    run = 0
    for l in lines + [""]:
        if l.lstrip().startswith(">"):
            run += 1
        else:
            if run >= 2:
                problems.append("pasted quote block (%d lines): write the intent in your own words" % run)
            run = 0
    if len(lines) > MAX_LINES:
        problems.append("too long: %d lines, limit %d" % (len(lines), MAX_LINES))
    return problems
