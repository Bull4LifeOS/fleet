"""superleader.review - a fast review of a unified diff for faults a reviewer must never miss.

A diff is read line by line. Only added lines ("+" lines, never "+++" file headers) are
inspected, because removed or context lines are not new code. Each finding names the file
and new-file line number (taken from the hunk header) plus the rule that fired and the
offending text, so a human or agent can jump straight to it.
"""


import re
import shlex

_SECRET_PATTERNS = (
    re.compile(r"[0-9a-fA-F]{32,}"),
    re.compile(r"[A-Za-z0-9+/]{32,}"),
    re.compile(r"sk-\S{20,}"),
    # GitHub personal access tokens.
    re.compile(r"ghp_\S+"),
    re.compile(r"github_pat_\S+"),
    # AWS access key ids: "AKIA" followed by 16 uppercase alphanumerics.
    re.compile(r"AKIA[0-9A-Z]{16}"),
    # Slack tokens.
    re.compile(r"xox[abp]-\S+"),
    # Private key headers.
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    # Generic secret assignments with a quoted value of 16+ characters.
    re.compile(r"(?i)\b\w*(?:token|secret|password|api_key)\w*\s*=\s*['\"][^'\"]{16,}['\"]"),
)

_HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def _normalize_path(path):
    """Strip diff prefixes and surrounding quotes from a file path."""
    path = (path or "").strip()
    if len(path) >= 2 and path[0] == '"' and path[-1] == '"':
        path = path[1:-1]
    if path.startswith("a/") or path.startswith("b/"):
        path = path[2:]
    return path


def _is_print_token(text):
    """True when the line prints or logs a name holding a secret-ish value."""
    if not re.search(r"\b(print|log(?:ger|ging)?)\b", text, re.IGNORECASE):
        return False
    return bool(re.search(r"\b\w*(?:token|key|secret|password)\w*\b", text, re.IGNORECASE))


def _is_bare_except(text):
    """True for an 'except:' with no exception type."""
    return bool(re.match(r"\s*except\s*:\s*(#.*)?$", text))


def review(diff_text):
    """Return findings for the added lines of a unified diff.

    Each finding is a dict with keys "file", "line", "rule", "text". "line" is the
    new-file line number from the hunk header. Rules: "secret", "print-token",
    "bare-except", "todo", "debug". An empty list means nothing was found.
    """
    findings = []
    current_file = ""
    new_line = 0

    if diff_text is None:
        diff_text = ""
    elif not isinstance(diff_text, str):
        diff_text = str(diff_text)
    for raw in diff_text.splitlines():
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
        # removed lines and anything else leave the new-file counter alone

    return findings


def ok(diff_text):
    """True when review finds nothing in the diff."""
    return not review(diff_text)
