"""superleader.review - a fast review of a unified diff for faults a reviewer must never miss.

A diff is read line by line. Only added lines ("+" lines, never "+++" file headers) are
inspected, because removed or context lines are not new code. Each finding names the file
and new-file line number (taken from the hunk header) plus the rule that fired and the
offending text, so a human or agent can jump straight to it.
"""


import re
import shlex

from superleader import test_edit_check

_SECRET_PATTERNS = (
    re.compile(r"[0-9a-fA-F]{32,}"),
    re.compile(r"[A-Za-z0-9+/]{32,}"),
    re.compile(r"sk-\S{20,}"),
)

# An environment variable whose name starts with one of these is being used to
# switch a check off rather than to configure it; reading it to skip or return
# early is the bypass this rule exists to catch.
_BYPASS_PREFIXES = ("SKIP", "NO", "DISABLE")

# os.environ.get("X"), os.environ["X"], os.getenv("X") and environ.get("X")
# all read an environment variable; the name is captured for the prefix test.
_ENV_READ_RE = re.compile(
    r"(?:os\.environ(?:\.get)?|os\.getenv|environ(?:\.get)?)"
    r"\s*[\(\[]\s*['\"]([A-Za-z_][A-Za-z0-9_]*)['\"]"
)

_HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")

# Only the three line endings a diff uses. str.splitlines() would also break on
# \v \f \x1c \x1d \x1e \x85 \u2028 \u2029, which are not line endings in a diff,
# and each break hides the rest of that line from every rule.
_LINE_SPLIT_RE = re.compile(r"\r\n|\r|\n")


def _normalize_path(path):
    """Strip diff prefixes and surrounding quotes from a file path.

    Windows-style "a\\" and "b\\" prefixes and a tab-suffixed timestamp (the
    headers plain "diff -u" writes) are stripped too, so a finding names a file
    a lead agent can open and not the header it arrived in.
    """
    path = (path or "").strip()
    if len(path) >= 2 and path[0] == '"' and path[-1] == '"':
        path = path[1:-1]
    path = path.split("\t")[0].strip()
    if path.startswith(("a/", "b/", "a\\", "b\\")):
        path = path[2:]
    return path


def _is_print_token(text):
    """True when the line prints or logs a name holding a secret-ish value."""
    if not re.search(r"\b(print|log(?:ger|ging)?)\b", text, re.IGNORECASE):
        return False
    return bool(re.search(r"\b\w*(?:token|key|secret|password)\w*\b", text, re.IGNORECASE))


def _is_bare_except(text):
    """True for an 'except:' with no exception type.

    A body on the same line counts as well, because "except: pass" swallows
    every exception exactly like a bare "except:" does; only a trailing
    comment is allowed after the colon.
    """
    return bool(re.match(r"\s*except\s*:\s*(?:#.*|\S.*)?$", text))


def _is_env_bypass(text):
    """True when *text* reads a SKIP/NO/DISABLE env var to skip or return early.

    Only lines that both read such a variable and use it for control flow (an
    ``if``, ``return``, ``continue``, ``break`` or an early exit) are flagged:
    reading the same variable into a path or a name is configuration, not a
    bypass. The variable name is taken from the string literal passed to
    os.environ.get/os.environ[...]/os.getenv/environ.get.
    """
    if not any(m and m.group(1).upper().startswith(_BYPASS_PREFIXES)
               for m in _ENV_READ_RE.finditer(text)):
        return False
    # The read must drive control flow on this same line; a plain assignment
    # into a path/name (or any other value) is not a bypass.
    if not re.search(r"\bif\b|\breturn\b|\bcontinue\b|\bbreak\b|"
                     r"\bsys\.exit\b|\bexit\s*\(", text, re.IGNORECASE):
        return False
    return True


def review(diff_text, commit_message=""):
    """Return findings for a unified diff and its optional commit message.

    Each finding is a dict with keys "file", "line", "rule", "text". Generic
    added-line rules are "secret", "print-token", "bare-except", "todo",
    "debug" and "env-bypass". K9 also refuses weakened tests and gates;
    TEST-CHANGE-OK in the commit message waives only those K9 findings.
    A diff that arrives as bytes is decoded as UTF-8 with replacement characters.
    """
    findings = []
    current_file = ""
    new_line = 0

    if diff_text is None:
        diff_text = ""
    elif isinstance(diff_text, (bytes, bytearray)):
        # str(bytes) would prefix the whole diff with "b'", so no line would
        # start with "+" and every rule would fire on nothing.
        diff_text = diff_text.decode("utf-8", "replace")
    elif not isinstance(diff_text, str):
        diff_text = str(diff_text)
    for raw in _LINE_SPLIT_RE.split(diff_text):
        if raw.startswith("diff --git "):
            try:
                parts = shlex.split(raw)
            except ValueError:
                parts = raw.split()
            if len(parts) >= 4:
                current_file = _normalize_path(parts[-1])
            new_line = 0
            continue
        if raw.startswith("---") or raw.startswith("+++"):
            if raw.startswith("+++"):
                current_file = _normalize_path(raw[3:])
            continue
        m = _HUNK_RE.match(raw)
        if m is not None:
            new_line = int(m.group(3))
            continue
        if raw.startswith("+"):
            content = raw[1:]
            rules = []
            if any(p.search(content) for p in _SECRET_PATTERNS):
                rules.append("secret")
            if _is_print_token(content):
                rules.append("print-token")
            if _is_bare_except(content):
                rules.append("bare-except")
            if "TODO" in content or "FIXME" in content:
                rules.append("todo")
            if "breakpoint()" in content or "pdb.set_trace" in content:
                rules.append("debug")
            if _is_env_bypass(content):
                rules.append("env-bypass")
            for rule in rules:
                findings.append({
                    "file": current_file,
                    "line": new_line,
                    "rule": rule,
                    "text": content,
                })
            new_line += 1
        elif raw.startswith(" "):
            new_line += 1
        # Generic rules inspect added lines; K9 separately checks removed tests.

    findings.extend(test_edit_check.check(diff_text, commit_message))
    return findings


def review_with_ids(diff_text):
    """Return review findings enriched with stable, line-independent ids.

    The original ``review`` and ``ok`` APIs keep their existing finding shape;
    this additive wrapper makes later ledger outcomes match across moved lines.
    """
    from superleader.finding_ledger import finding_id

    return [{**finding, "id": finding_id(finding)} for finding in review(diff_text)]


def ok(diff_text, commit_message=""):
    """True when review finds nothing in the diff and its commit message."""
    return not review(diff_text, commit_message)
