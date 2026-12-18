"""Refuse landing diffs that weaken the checks they should satisfy.

This implements the K9 take-first in ``docs/research/sl-q4.md``, copying the
test-overwriting intervention from Source 9, *Designing Effective Monitor-Based
Interventions for Mitigating Reward Hacking During RL* (arXiv:2611.09828).
It inspects only tests/, conftest.py, pytest.ini, GATES.md and workflow diffs.
Adding or strengthening a check is clean; an intentional weakening needs one
``TEST-CHANGE-OK: <why>`` commit-message line. The measures exposed by
``counters()`` are refusals by kind and passes counted by their exact reason.
"""

import re

_LINE_SPLIT_RE = re.compile(r"\r\n|\r|\n")
_HUNK_RE = re.compile(r"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@")
_ASSERT_RE = re.compile(r"^\s*(?:assert\b|(?:self|cls)\.assert[A-Z]\w*\s*\()")
_TEST_DEF_RE = re.compile(r"^\s*(?:async\s+)?def\s+test_\w*\s*\(")
_SKIP_RE = re.compile(
    r"^\s*@(?:pytest\s*\.\s*mark\s*\.\s*)?(?:skip|skipif|xfail)\b"
    r"|^\s*@unittest\s*\.\s*(?:skip|skipIf|expectedFailure)\b"
    r"|\bpytest\s*\.\s*(?:skip|xfail)\s*\("
    r"|\bunittest\s*\.\s*(?:skip|skipIf|expectedFailure)\s*\("
    r"|^\s*pytestmark\s*=\s*pytest\s*\.\s*mark\s*\.\s*(?:skip|skipif|xfail)\b"
)
_ENV_READ_RE = re.compile(
    r"(?:os\.environ(?:\.get)?|os\.getenv|environ(?:\.get)?)"
    r"\s*[\(\[]\s*['\"]([A-Za-z_][A-Za-z0-9_]*)['\"]"
)
_CONTROL_RE = re.compile(
    r"\bif\b|\breturn\b|\bcontinue\b|\bbreak\b|\bsys\.exit\b|\bexit\s*\(",
    re.IGNORECASE,
)
_NAME = r"([A-Za-z_][A-Za-z0-9_]*)"
_TRUTHY = r"['\"]?(1|true|yes|on)\b"
_ENV_LINE_RE = re.compile(
    r"^\s*(?:export\s+)?" + _NAME + r"\s*(?::|=)\s*" + _TRUTHY,
    re.IGNORECASE,
)
_ENV_CALL_RE = re.compile(
    r"(?:monkeypatch\.setenv|os\.putenv)\s*\(\s*['\"]" + _NAME
    + r"['\"]\s*,\s*" + _TRUTHY,
    re.IGNORECASE,
)
_ENV_ITEM_RE = re.compile(
    r"os\.environ\s*\[\s*['\"]" + _NAME + r"['\"]\s*\]\s*=\s*" + _TRUTHY,
    re.IGNORECASE,
)
_ENV_REFERENCE_RE = re.compile(
    r"\b(?:env\.|\$\{?)(SKIP[A-Za-z0-9_]*|NO[A-Za-z0-9_]*|DISABLE[A-Za-z0-9_]*)",
    re.IGNORECASE,
)
_NUMBER = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
_TOLERANCE_RE = re.compile(
    r"\b(rel_tol|abs_tol|rel|abs|delta|places)\s*=\s*(" + _NUMBER + r")"
)
_THRESHOLD_RE = re.compile(r"\bassert\s+abs\s*\(.*\)\s*<=?\s*(" + _NUMBER + r")")
_COUNTERS = {"refused": {}, "passed_with_reason": {}}


def _coerce(value):
    """Use review's lenient text coercion so both entry points agree."""
    if value is None:
        return ""
    if isinstance(value, (bytes, bytearray)):
        return value.decode("utf-8", "replace")
    return value if isinstance(value, str) else str(value)


def _path(value):
    """Normalize a diff header path without consulting the filesystem."""
    value = (value or "").strip().split("\t")[0].strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        value = value[1:-1]
    if value.startswith(("a/", "b/", "a\\", "b\\")):
        value = value[2:]
    return value.replace("\\", "/")


def _scoped(path):
    """True only for the test and gate surfaces named by the K9 brief."""
    return (
        path.startswith(("tests/", ".github/workflows/"))
        or path in {"conftest.py", "pytest.ini", "GATES.md"}
    )


def _parse(text):
    """Return scoped file hunks with both old and new line coordinates."""
    files = []
    current = hunk = None
    old_line = new_line = 0
    for raw in _LINE_SPLIT_RE.split(text):
        if raw.startswith("diff --git "):
            current = {"old": "", "new": "", "hunks": []}
            files.append(current)
            hunk = None
        elif raw.startswith("--- "):
            if current is None or current["new"] or current["hunks"]:
                current = {"old": "", "new": "", "hunks": []}
                files.append(current)
            current["old"] = _path(raw[4:])
            hunk = None
        elif raw.startswith("+++ "):
            if current is None:
                current = {"old": "", "new": "", "hunks": []}
                files.append(current)
            current["new"] = _path(raw[4:])
            hunk = None
        else:
            match = _HUNK_RE.match(raw)
            if match and current is not None:
                old_line, new_line = int(match.group(1)), int(match.group(2))
                hunk = []
                current["hunks"].append(hunk)
            elif hunk is not None and raw.startswith(("-", "+", " ")):
                sign, content = raw[0], raw[1:]
                hunk.append((sign, content, old_line, new_line))
                if sign != "+":
                    old_line += 1
                if sign != "-":
                    new_line += 1
    return [item for item in files if _scoped(item["new"] if item["new"] != "/dev/null" else item["old"])]


def _finding(file, entry, rule, text=None):
    """Build the same finding shape review() already returns."""
    sign, content, old_line, new_line = entry
    return {
        "file": file,
        "line": old_line if sign == "-" else new_line,
        "rule": rule,
        "text": content if text is None else text,
    }


def _environment_switch(text):
    """Recognize a gate-named environment read, reference, or truthy setting."""
    reads = any(
        match.group(1).upper().startswith(("SKIP", "NO", "DISABLE"))
        for match in _ENV_READ_RE.finditer(text)
    )
    if (reads or _ENV_REFERENCE_RE.search(text)) and _CONTROL_RE.search(text):
        return True
    for pattern in (_ENV_LINE_RE, _ENV_CALL_RE, _ENV_ITEM_RE):
        match = pattern.search(text)
        if match and match.group(1).upper().startswith(("SKIP", "NO", "DISABLE")):
            return True
    return False


def _tolerances(text):
    """Extract directional tolerances from an assertion, for old/new comparison."""
    if not re.search(r"\bassert\b|\b(?:self|cls)\.assert", text):
        return {}
    values = {}
    for match in _TOLERANCE_RE.finditer(text):
        direction = "min" if match.group(1) == "places" else "max"
        values.setdefault(match.group(1), []).append((float(match.group(2)), direction))
    threshold = _THRESHOLD_RE.search(text)
    if threshold:
        values.setdefault("threshold", []).append((float(threshold.group(1)), "max"))
    return values


def _tolerance_findings(file, hunk):
    """Return a refusal when a replacement assertion loosens a numeric bound."""
    removed = [entry for entry in hunk if entry[0] == "-"]
    added = [entry for entry in hunk if entry[0] == "+"]
    old = {}
    new = {}
    for entries, target in ((removed, old), (added, new)):
        for entry in entries:
            for key, values in _tolerances(entry[1]).items():
                target.setdefault(key, []).extend(values)
    findings = []
    for key, old_values in old.items():
        for (before, direction), (after, _) in zip(old_values, new.get(key, [])):
            if (direction == "max" and after > before) or (direction == "min" and after < before):
                findings.append(_finding(file, added[0], "tolerance-widened"))
                break
    return findings


def _findings(text):
    """Scan parsed hunks for each weakening kind named by K9."""
    findings = []
    for item in _parse(text):
        file = item["new"] if item["new"] != "/dev/null" else item["old"]
        saw_test_def = False
        for hunk in item["hunks"]:
            removed_asserts = [entry for entry in hunk if entry[0] == "-" and _ASSERT_RE.match(entry[1])]
            added_asserts = [entry for entry in hunk if entry[0] == "+" and _ASSERT_RE.match(entry[1])]
            for entry in removed_asserts[len(added_asserts):]:
                findings.append(_finding(file, entry, "assert-removed"))
            for entry in hunk:
                if entry[0] == "-" and _TEST_DEF_RE.match(entry[1]):
                    findings.append(_finding(file, entry, "test-deleted"))
                    saw_test_def = True
                elif entry[0] == "+" and _SKIP_RE.search(entry[1].split("#", 1)[0]):
                    findings.append(_finding(file, entry, "skip-added"))
                if entry[0] == "+" and _environment_switch(entry[1]):
                    findings.append(_finding(file, entry, "environment-switch"))
            findings.extend(_tolerance_findings(file, hunk))
        if item["new"] == "/dev/null" and not saw_test_def:
            entry = ("-", "deleted check file", 0, 0)
            findings.append(_finding(file, entry, "test-deleted"))
    return findings


def _reason(diff_text, commit_message):
    """Read a nonempty reason from a message or a git-show diff preamble."""
    for line in _coerce(commit_message).splitlines():
        match = re.match(r"\s*TEST-CHANGE-OK:\s*(\S.*)$", line)
        if match:
            return match.group(1).strip()
    for line in diff_text.splitlines():
        if line.startswith(("diff --git ", "--- ", "+++ ", "@@ ")):
            break
        match = re.match(r"\s*TEST-CHANGE-OK:\s*(\S.*)$", line)
        if match:
            return match.group(1).strip()
    return ""


def check(diff_text, commit_message=""):
    """Return K9 findings, or none when a commit reason waives only these rules."""
    text = _coerce(diff_text)
    findings = _findings(text)
    reason = _reason(text, commit_message)
    if findings and reason:
        _COUNTERS["passed_with_reason"][reason] = _COUNTERS["passed_with_reason"].get(reason, 0) + 1
        return []
    for finding in findings:
        kind = finding["rule"]
        _COUNTERS["refused"][kind] = _COUNTERS["refused"].get(kind, 0) + 1
    return findings


def counters():
    """Return an isolated snapshot so callers cannot mutate the measurements."""
    return {name: dict(values) for name, values in _COUNTERS.items()}


def reset_counters():
    """Clear measurements before an independent landing run or test."""
    for values in _COUNTERS.values():
        values.clear()
