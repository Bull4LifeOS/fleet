"""The reader of a result: the agent's last word against the test's own output."""
import re

UNITTEST = re.compile(r"^Ran (\d+) tests? in [\d.]+s\s*\n(?:OK|FAILED)(?: \((.*)\))?\s*$", re.M)
PYTEST = re.compile(r"^=*\s*(\d+ [a-z]+(?:, \d+ [a-z]+)*) in [\d.]+s\b.*$", re.M)
FAILED = ("failures", "errors", "unexpected successes", "failed", "error")


def ending(text):
    """(word, rest) of the last line that begins with RESULT:"""
    lines = re.findall(r"^[ \t]*RESULT:(.*)$", text, re.I | re.M)
    match = re.fullmatch(r"\s*(done|blocked)(?:\s+(.*?))?\s*", lines[-1], re.I) if lines else None
    return (match.group(1).lower(), match.group(2) or "") if match else ("none", "")


def counts(log):
    """{"ran", "failed", "skipped"} of the last summary a test runner wrote, or None"""
    found = []
    for m in UNITTEST.finditer(log):
        n = {k: int(v) for k, v in re.findall(r"([a-z][a-z ]*)=(\d+)", m.group(2) or "")}
        found.append((m.start(), int(m.group(1)), n))
    for m in PYTEST.finditer(log):
        n = {k: int(v) for v, k in re.findall(r"(\d+) ([a-z]+)", m.group(1))}
        ran = sum(n.get(k, 0) for k in ("passed", *FAILED))
        if ran or "skipped" in n:
            found.append((m.start(), ran, n))
    if not found:
        return None
    _, ran, n = max(found, key=lambda f: f[0])
    return {"ran": ran, "failed": sum(n.get(k, 0) for k in FAILED), "skipped": n.get("skipped", 0)}


def verdict(text, log):
    word, rest = ending(text)
    c = counts(log)
    
    if word == "blocked":
        return {"ok": False, "why": rest or "Agent blocked."}
    
    if word == "none":
        return {"ok": False, "why": "The agent did not finish with a result."}
        
    # word is "done"
    if c is None:
        return {"ok": False, "why": "The agent said done but no test summary was found."}
        
    if c["failed"] > 0:
        return {"ok": False, "why": f"The agent said done but {c['failed']} tests failed."}
        
    if c["ran"] == 0:
        return {"ok": False, "why": "The agent said done but no tests ran."}
        
    if c["skipped"] > 0:
        return {"ok": False, "why": f"The agent said done but {c['skipped']} tests were skipped."}
        
    return {"ok": True, "why": f"The agent is done and {c['ran']} tests passed."}
