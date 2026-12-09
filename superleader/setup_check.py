"""superleader.setup_check - the seven-check setup meter S1 to S7.

A lead's setup is read from its files as seven booleans, so the state of a
setup is a meter a lead can fix in order instead of a matter of opinion.
:func:`run` reads only files under the given root folder and makes no
network call: instruction files (``CLAUDE.md``, ``AGENTS.md`` and friends)
for the rules import, settings files (``.claude/settings.json``,
``settings.json``, ``opencode.json`` and friends) for hooks and pinned
model and effort, and small session or boundary files for the fresh
session check. Missing or unreadable files fail the check that needs
them instead of raising, because a meter must still answer on a broken
setup. S7 is a limit, not a presence check, so a setup with no Stop hooks
at all passes it.
"""

import json
import os
import re
from pathlib import Path

__all__ = ["run"]

_SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", ".tox"}
_MAX_READ_BYTES = 262144
_MAX_WALK_FILES = 5000

_INSTRUCTION_NAMES = {
    "claude.md",
    "agents.md",
    "agent.md",
    "instructions.md",
    "instruction.md",
    "claude.local.md",
    "agents.local.md",
}
_SETTINGS_NAMES = {
    "settings.json",
    "settings.jsonc",
    "settings.yaml",
    "settings.yml",
    "settings.toml",
    "opencode.json",
    "opencode.jsonc",
    "config.json",
    "config.jsonc",
    "config.toml",
}
_PLACEHOLDERS = {"", "default", "auto", "automatic", "null", "none", "n/a", "*", "unset"}

# Canonical hook events, grouped the way the setup standard names them:
# a session start hook, a door hook before an action, a pre-compaction
# hook, a per-prompt hook, and Stop hooks at turn end.
_SESSION_START = "session_start"
_DOOR = "door"
_PRECOMPACT = "precompact"
_PROMPT = "prompt"
_STOP = "stop"


def _read_text(path, limit=_MAX_READ_BYTES):
    """Read at most ``limit`` bytes of ``path`` as text, or ``""`` on error.

    Capping the read keeps one huge transcript or log file from making
    the meter slow, and ``""`` keeps a missing or unreadable file a
    failed check rather than an exception.
    """
    try:
        with open(path, "rb") as handle:
            raw = handle.read(limit)
    except (OSError, ValueError):
        return ""
    return raw.decode("utf-8", "replace")


def _load_json(text):
    """Parse JSON settings text, tolerating comments and trailing commas.

    Settings files in the wild are often JSON-with-comments, so a strict
    parse alone would miss every hook in them; ``None`` means the text
    could not be read as data either way and only text checks may use it.
    """
    if not text:
        return None
    try:
        return json.loads(text)
    except (ValueError, RecursionError):
        pass
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("//"):
            continue
        lines.append(line)
    cleaned = re.sub(r",(\s*[}\]])", r"\1", "\n".join(lines))
    try:
        return json.loads(cleaned)
    except (ValueError, RecursionError):
        return None


def _number(value):
    """Return ``value`` as a float when it reads as a number, else ``None``.

    Timeout and counter fields arrive as numbers or as short strings
    such as ``"20s"``; one coercion keeps those spellings comparable.
    """
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        match = re.match(r"\s*(-?\d+(?:\.\d+)?)", value)
        if match:
            return float(match.group(1))
    return None


def _truthy(value):
    """Return True for the spellings settings use for an on-switch."""
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if isinstance(value, str):
        return value.strip().lower() in ("1", "true", "yes", "on")
    return False


def _norm_key(key):
    """Normalise a settings key for comparison: lowercase, alphanumerics only."""
    return re.sub(r"[^a-z0-9]", "", str(key).lower())


def _spaced_text(value):
    """Return text with camelCase boundaries spaced and lowercased.

    A command such as ``printStateLine`` names the same job as
    ``print state line``; splitting the case keeps one spelling from
    hiding the job words a check looks for.
    """
    text = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", str(value))
    return text.lower()


def _canonical_event(raw):
    """Map a raw hook event name to a canonical event, or ``None``.

    Hook hosts spell the same moments differently (``SessionStart``,
    ``pre_compact``, ``UserPromptSubmit``), so matching on the normalised
    name keeps one spelling from hiding a hook the standard counts.
    """
    if raw is None:
        return None
    name = _norm_key(raw)
    if not name:
        return None
    if "sessionstart" in name or name in ("start", "sessionbegin", "begin", "onstart"):
        return _SESSION_START
    if "userpromptsubmit" in name or "promptsubmit" in name:
        return _PROMPT
    if "precompact" in name or "precompaction" in name or "beforecompaction" in name:
        return _PRECOMPACT
    if name == "compaction" or name == "compact":
        return _PRECOMPACT
    if "pretooluse" in name or "beforetool" in name or "tooluse" in name:
        return _DOOR
    if "door" in name or "beforeaction" in name or "preaction" in name:
        return _DOOR
    if name in ("prompt", "perprompt", "beforeprompt", "onprompt"):
        return _PROMPT
    if "stop" in name:
        return _STOP
    return None


def _new_found():
    """Return the empty discovery record every check reads from."""
    return {
        "instructions": [],
        "settings": [],
        "json": [],
        "mechanism": [],
        "transcripts": [],
    }


def _root_path(root):
    """Return ``root`` as a Path, or ``None`` when it is not a usable path.

    A meter must answer on a malformed root the way it answers on a
    missing folder, so an unexpandable home, an embedded null byte or a
    non-path object reads as no setup instead of raising.
    """
    if not root:
        return Path(".")
    try:
        return Path(root).expanduser()
    except (TypeError, ValueError, OSError, RuntimeError):
        return None


def _discover(root):
    """Find the files the meter reads under ``root``, without following far.

    The walk stays three folders deep and skips build and version
    folders, so a lead folder full of worktrees and logs is still read
    quickly and a deep archive file cannot pose as live setup. A walk
    that a malformed root aborts still returns what it found, because a
    meter must answer on a broken setup.
    """
    found = _new_found()
    if root is None:
        return found
    seen = set()
    visited = 0
    try:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = sorted(d for d in dirnames if d not in _SKIP_DIRS)
            try:
                rel_dir = Path(dirpath).relative_to(root)
            except ValueError:
                continue
            depth = 0 if str(rel_dir) == "." else len(rel_dir.parts)
            if depth >= 3:
                dirnames[:] = []
            for name in sorted(filenames):
                visited += 1
                if visited > _MAX_WALK_FILES:
                    return found
                path = Path(dirpath) / name
                if path in seen:
                    continue
                seen.add(path)
                rel = path.relative_to(root)
                parts = rel.parts
                lower = name.lower()
                stem = Path(lower).stem
                suffix = Path(lower).suffix
                if depth > 3:
                    continue
                if lower in _INSTRUCTION_NAMES or (
                    suffix == ".md"
                    and depth <= 2
                    and ("claude" in stem or "agent" in stem or "instruction" in stem)
                ) or (suffix == ".md" and (".claude" in parts or ".codex" in parts)):
                    found["instructions"].append(path)
                    found["mechanism"].append(path)
                if lower in _SETTINGS_NAMES or lower.startswith("settings.") or (
                    suffix in (".json", ".jsonc") and ".claude" in parts
                ):
                    found["settings"].append(path)
                    found["mechanism"].append(path)
                if suffix in (".json", ".jsonc"):
                    found["json"].append(path)
                if suffix in (".py", ".sh") and any(
                    part in ("hooks", "hook", "scripts") for part in parts
                ):
                    found["mechanism"].append(path)
                if depth == 0 and suffix in (".md", ".txt", ".toml", ".yaml", ".yml"):
                    found["mechanism"].append(path)
                if "transcript" in lower and suffix in (".jsonl", ".log", ".txt", ".json", ".md"):
                    found["transcripts"].append(path)
    except (OSError, ValueError):
        pass
    for values in found.values():
        values.sort(key=lambda p: (len(p.parts), str(p)))
    return found


def _is_import_line(line):
    """Return True when one instructions line imports the shared rules file.

    An import line names the rules file with an at-sign path, an
    ``import`` or ``include`` directive, or a leading markdown link; a
    bare mention of the path in prose is not an import, and quoted or
    fenced lines are skipped, so a pasted old rule cannot pass for a live
    import.
    """
    stripped = line.strip()
    stripped = re.sub(r"^([-*+]|\d+[.)])\s+", "", stripped)
    # A quoted line is a copy of a rule, not an instruction the host
    # loads: skip it even when the quote wraps a real import spelling.
    if stripped[:1] in ('"', "'", "`"):
        return False
    # Prose can quote an import spelling without being an import. Keep a
    # leading directive intact (the quotes there are the path), but drop
    # inline code and quoted spans from the rest before looking for one.
    if not re.match(r"^(?:@|import\b|include\b|require\b|\[)", stripped, re.IGNORECASE):
        stripped = re.sub(r"`[^`]*`", "", stripped)
        stripped = re.sub(r'"[^"]*"', "", stripped)
        stripped = re.sub(r"'[^']*'", "", stripped)
    low = stripped.lower()
    path = ""
    match = re.match(r"^@import\s+(\S+)", low) or re.match(r"^(?:import|include|require)\b[^a-z0-9]*(\S+)", low)
    if match:
        path = match.group(1)
    elif low.startswith("@"):
        match = re.match(r"^@([^\s]+)", low)
        path = match.group(1) if match else ""
    elif "@" in low:
        match = re.search(r"@([a-z0-9_./\\-]+)", low)
        path = match.group(1) if match else ""
    else:
        match = re.match(r"^\[[^\]]*\]\(([^)]+)\)", low)
        path = match.group(1) if match else ""
    path = path.strip("<>\"'").rstrip(".,;:")
    return "rules" in path or "shared" in path


def _check_s1(instruction_paths):
    """S1: an instructions file imports the shared rules file by import line."""
    for path in instruction_paths:
        in_fence = False
        for line in _read_text(path).splitlines():
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence or stripped.startswith(">"):
                continue
            if _is_import_line(line):
                return True
    return False


def _entry_from_node(node, event, settings_dir):
    """Build one hook entry dict from a settings hook node.

    The entry keeps the command text (for keyword checks), a timeout in
    seconds when the node names one, and whether the hook runs
    synchronously, because S7 only limits synchronous Stop hooks.
    """
    fields = []
    timeout = None
    sync = True
    for key, value in node.items():
        nkey = _norm_key(key)
        if nkey in ("command", "cmd", "run", "script", "shell", "exec", "name", "hook", "action"):
            if isinstance(value, str) and value.strip():
                fields.append(value)
        elif nkey in ("timeout", "timeoutseconds", "timeoutsec", "seconds", "duration",
                      "durationseconds", "maxseconds", "limitseconds"):
            if timeout is None:
                timeout = _number(value)
        elif nkey in ("async", "isasync", "runasync", "asyncrun", "background"):
            if _truthy(value):
                sync = False
        elif nkey in ("synchronous", "sync"):
            if isinstance(value, bool) and not value:
                sync = False
            elif isinstance(value, str) and value.strip().lower() in ("false", "no", "0"):
                sync = False
        elif nkey in ("type", "mode", "status"):
            if isinstance(value, str) and (
                "async" in value.lower() or "background" in value.lower()
            ):
                sync = False
    return {
        "event": event,
        "text": _spaced_text(" ".join(fields)),
        "raw": " ".join(fields),
        "timeout": timeout,
        "sync": sync,
        "settings_dir": settings_dir,
    }


def _collect_hooks(node, event, settings_dir, out):
    """Collect hook entries from parsed settings, recursing through groups.

    Settings nest hooks as event groups holding hook lists, as flat
    lists under an event key, or as single command objects, so one
    recursive walk keeps every spelling visible to the checks.
    """
    if isinstance(node, list):
        for item in node:
            _collect_hooks(item, event, settings_dir, out)
        return
    if isinstance(node, str):
        if event:
            out.append({
                "event": event,
                "text": _spaced_text(node),
                "raw": node,
                "timeout": None,
                "sync": True,
                "settings_dir": settings_dir,
            })
        return
    if not isinstance(node, dict):
        return
    own = event
    for key in ("event", "on", "trigger", "when"):
        if key in node:
            own = _canonical_event(node.get(key)) or own
            break
    hooks = node.get("hooks")
    if isinstance(hooks, dict):
        for key, value in hooks.items():
            _collect_hooks(value, _canonical_event(key) or own, settings_dir, out)
    elif isinstance(hooks, list):
        for item in hooks:
            _collect_hooks(item, own, settings_dir, out)
    if own and any(
        _norm_key(key) in ("command", "cmd", "run", "script", "shell", "exec")
        for key in node
    ):
        out.append(_entry_from_node(node, own, settings_dir))
    for key, value in node.items():
        if key == "hooks":
            continue
        if isinstance(value, (dict, list)):
            _collect_hooks(value, _canonical_event(key) or own, settings_dir, out)


def _referenced_text(root, settings_dir, raw_command):
    """Read a hook script named in a command when it lives under ``root``.

    A hook that points at a script inside the setup folder can be
    checked by what the script does; a hook pointing outside the folder
    keeps only its command text as evidence, since the meter reads the
    lead's files, not the whole machine.
    """
    tokens = re.findall(r"[^\s'\"`;<>()\[\]{}|&]+", raw_command or "")
    suffixes = (".py", ".sh", ".js", ".pl", ".rb", ".md", ".txt")
    for token in tokens:
        token = token.strip(",;:")
        if token.startswith("./"):
            token = token[2:]
        if "/" not in token and not token.lower().endswith(suffixes):
            continue
        if token.startswith("/") or "://" in token:
            continue
        candidates = [root / token, settings_dir / token, root / Path(token).name]
        for candidate in candidates:
            try:
                if candidate.is_file():
                    text = _read_text(candidate)
                    if text:
                        return text
            except OSError:
                continue
    return ""


def _names_file(raw_command):
    """Return True when a command text points at a script or file path.

    Used only after the command text and the referenced script both
    failed to name the job: a command that names no path and no keyword
    is not evidence of the job, while one that names a path the meter
    cannot read is at least a hook that exists.
    """
    tokens = re.findall(r"[^\s'\"`;<>()\[\]{}|&]+", raw_command or "")
    suffixes = (".py", ".sh", ".js", ".pl", ".rb", ".md", ".txt")
    for token in tokens:
        token = token.strip(",;:")
        if token.startswith("/") or "://" in token:
            continue
        if "/" in token or token.lower().endswith(suffixes):
            return True
    return False


def _hook_ok(entries, event, keywords, root):
    """Return True when a hook for ``event`` does the job ``keywords`` name.

    The command text wins first, then the referenced script when it is
    readable under the root. A hook whose script cannot be read still
    counts by its presence only when the command names a file path,
    because the meter cannot disprove work it cannot see; a command that
    names neither the job nor a path is not evidence for the job.
    """
    for entry in entries:
        if entry["event"] != event:
            continue
        if any(_word_present(entry["text"], word) for word in keywords):
            return True
        referenced = _referenced_text(root, entry["settings_dir"], entry["raw"])
        if referenced:
            if any(_word_present(referenced, word) for word in keywords):
                return True
        elif _names_file(entry["raw"]):
            return True
    return False


def _word_present(text, word):
    """Return True when ``word`` appears as a whole word in ``text``.

    Text-only settings use this instead of a substring test so a short
    keyword such as ``time`` does not match an unrelated ``timeout`` key
    and pass a check for the wrong reason.
    """
    pattern = r"(?<![a-z0-9])" + re.escape(word.lower()) + r"(?![a-z0-9])"
    return re.search(pattern, _spaced_text(text)) is not None


def _text_pair(texts, event_words, keywords):
    """Return True when one settings text names an event and its job words.

    This is the fallback for settings spelling hooks in text the JSON
    walk did not turn into entries, such as YAML, so the same event and
    job words still register instead of vanishing with the parse. The
    job word must be a whole word, so ``timeout`` cannot stand for the
    per-prompt ``time``.
    """
    for text in texts:
        low = text.lower()
        if any(word in low for word in event_words) and any(
            _word_present(text, word) for word in keywords
        ):
            return True
    return False


def _event_seen(entries, event):
    """Return True when structured settings named a hook for ``event``.

    A seen event is judged only by its hooks: falling back to text when a
    hook is present but does not do the job would let an unrelated word
    elsewhere in the same file pass a check the hook itself failed.
    """
    return any(entry["event"] == event for entry in entries)


def _walk_dicts(node):
    """Yield every dict inside parsed settings data, including ``node``.

    The walk uses an explicit stack so a deeply nested settings file
    cannot exhaust the recursion limit and abort the whole meter.
    """
    stack = [node]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            yield node
            stack.extend(reversed(list(node.values())))
        elif isinstance(node, list):
            stack.extend(reversed(node))


def _value_pinned(value):
    """Return True when a settings value names a real choice, not a placeholder."""
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return True
    if isinstance(value, str):
        return value.strip().lower() not in _PLACEHOLDERS
    return False


def _model_pinned(datas):
    """Return True when parsed settings name a model anywhere inside them."""
    for data in datas:
        for node in _walk_dicts(data):
            for key, value in node.items():
                nkey = _norm_key(key)
                if nkey in ("model", "modelname", "modelid", "defaultmodel",
                            "chosenmodel", "primarymodel", "smallmodel", "llm"):
                    if _value_pinned(value):
                        return True
                elif nkey == "models":
                    if isinstance(value, list) and any(_value_pinned(v) for v in value):
                        return True
                    if isinstance(value, dict) and value:
                        return True
    return False


def _effort_pinned(datas):
    """Return True when parsed settings pin an effort level anywhere."""
    for data in datas:
        for node in _walk_dicts(data):
            for key, value in node.items():
                if "effort" in _norm_key(key) and _value_pinned(value):
                    return True
    return False


def _text_value_pinned(texts, key_pattern):
    """Return True when settings text pins ``key_pattern`` to a real value.

    YAML and TOML settings never reach the parsed walk, so a key and a
    non-placeholder value in the text itself are the remaining evidence
    that the choice was made in the file rather than left to a default.
    """
    for text in texts:
        for match in re.finditer(key_pattern, text.lower()):
            if match.group(1).strip(" \t\"'") not in _PLACEHOLDERS:
                return True
    return False


def _transcript_mb(key, number):
    """Convert a transcript size counter to megabytes by its key unit."""
    nkey = _norm_key(key)
    if "byte" in nkey:
        return number / (1024.0 * 1024.0)
    if nkey.endswith("kb") or "kilobyte" in nkey:
        return number / 1024.0
    return number


def _counter_state(datas):
    """Return ``(found, over)`` for compaction and transcript counters.

    A session counter inside its limits is evidence the boundary has
    not been passed; a counter past 3 compactions or 300 MB is evidence
    the session is over the boundary, unless a restart mechanism in the
    same setup is what the meter is asked to confirm.
    """
    found = False
    over = False
    for data in datas:
        for node in _walk_dicts(data):
            for key, value in node.items():
                number = _number(value)
                if number is None:
                    continue
                nkey = _norm_key(key)
                if "compaction" in nkey:
                    found = True
                    if number > 3:
                        over = True
                elif "transcript" in nkey or (
                    ("session" in nkey or "context" in nkey)
                    and any(unit in nkey for unit in ("mb", "byte", "kb"))
                ):
                    found = True
                    if _transcript_mb(key, number) > 300:
                        over = True
    return found, over


def _mechanism_structured(datas):
    """Return True when parsed settings pin the fresh-session boundary.

    Naming both limits, or a restart switch for the session boundary,
    is the mechanism the standard asks for, so either spelling counts
    even though a counter file alone would not show the rule.
    """
    for data in datas:
        for node in _walk_dicts(data):
            has_compaction_limit = False
            has_transcript_limit = False
            for key, value in node.items():
                nkey = _norm_key(key)
                number = _number(value)
                if number is not None and "compaction" in nkey and number <= 3:
                    has_compaction_limit = True
                if number is not None and "transcript" in nkey:
                    if _transcript_mb(key, number) <= 300:
                        has_transcript_limit = True
                if _truthy(value) and (
                    ("fresh" in nkey or "restart" in nkey)
                    and any(
                        word in nkey
                        for word in ("session", "boundary", "compaction", "transcript")
                    )
                ):
                    return True
            if has_compaction_limit and has_transcript_limit:
                return True
    return False


def _mechanism_text(texts):
    """Return True when a text file states the restart-at-the-boundary rule.

    The numbers are checked next to the word they limit, so a line that
    restarts after nine compactions does not pass on the strength of an
    unrelated small number elsewhere in the file.
    """
    restart_words = ("restart", "fresh session", "new session", "start fresh",
                     "fresh start", "reset session", "reset the session")
    for text in texts:
        low = text.lower()
        if not any(word in low for word in restart_words):
            continue
        if "compaction" not in low and "transcript" not in low:
            continue
        for match in re.finditer(r"compaction|transcript", low):
            window = low[max(0, match.start() - 40): match.end() + 40]
            numbers = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", window)]
            if not numbers:
                return True
            if match.group(0) == "compaction" and any(n <= 3 for n in numbers):
                return True
            if match.group(0) == "transcript" and any(n <= 300 for n in numbers):
                return True
    return False


def _check_s6(datas, mechanism_texts, transcript_paths):
    """S6: the boundary rule is installed, or counters sit inside the limits."""
    if _mechanism_structured(datas):
        return True
    if _mechanism_text(mechanism_texts):
        return True
    found, over = _counter_state(datas)
    if found and not over:
        return True
    for path in transcript_paths:
        try:
            if path.stat().st_size > 300 * 1024 * 1024:
                over = True
                found = True
        except OSError:
            continue
    return bool(found and not over)


def _text_stop_over(texts):
    """Return True when settings text shows a Stop timeout over 20 seconds.

    Unparsed settings still carry their timeouts as text, so a long
    Stop timeout there fails S7 even when no structured entry was built.
    """
    for text in texts:
        low = text.lower()
        for match in re.finditer(r"stop", low):
            window = low[match.start(): match.start() + 600]
            for number in re.findall(r"timeout[^\d]{0,12}(\d+(?:\.\d+)?)", window):
                if float(number) > 20:
                    return True
    return False


def _check_s7(entries, settings_texts):
    """S7: at most 3 synchronous Stop hooks, each 20 seconds or less.

    Async Stop hooks are exempt because they do not hold the turn open,
    and a hook with no stated timeout is not proven over the limit, so
    only a stated timeout past 20 seconds fails the hook.
    """
    synchronous = [entry for entry in entries if entry["event"] == _STOP and entry["sync"]]
    if len(synchronous) > 3:
        return False
    if any(
        entry["timeout"] is not None and entry["timeout"] > 20
        for entry in synchronous
    ):
        return False
    if _text_stop_over(settings_texts):
        # Structured entries already judged sync timeouts above; only a
        # text-only overrun (no structured Stop entry at all) adds a fail,
        # so an async hook named in passing cannot flip a passing setup.
        if not any(entry["event"] == _STOP for entry in entries):
            return False
    return True


def run(root="."):
    """Read a lead setup folder and return the seven checks S1 to S7 as booleans.

    ``root`` is the folder holding the lead's instructions and settings
    files. Each value is a plain ``bool``: S1 a rules import line, S2 a
    playbook printed at session start plus a door hook, S3 a
    pre-compaction handoff hook, S4 a per-prompt state line hook, S5 a
    pinned model and effort, S6 a fresh-session boundary (installed, or
    counters inside 3 compactions and 300 MB), and S7 few and short
    synchronous Stop hooks. Only files under ``root`` are read.
    """
    root_path = _root_path(root)
    found = _discover(root_path)

    settings_texts = []
    settings_datas = []
    entries = []
    for path in found["settings"]:
        text = _read_text(path)
        settings_texts.append(text)
        data = _load_json(text)
        settings_datas.append(data)
        if data is not None:
            try:
                _collect_hooks(data, None, path.parent, entries)
            except RecursionError:
                # A settings file nested past the recursion limit has no
                # hook the meter can trust; keep the rest of the answer.
                pass

    json_datas = list(settings_datas)
    for path in found["json"]:
        if path in found["settings"]:
            continue
        data = _load_json(_read_text(path))
        if data is not None:
            json_datas.append(data)

    mechanism_texts = list(settings_texts)
    for path in found["mechanism"]:
        if path not in found["settings"]:
            mechanism_texts.append(_read_text(path))

    s1 = _check_s1(found["instructions"])

    session_ok = _hook_ok(entries, _SESSION_START, ("playbook", "playbooks"), root_path)
    if not _event_seen(entries, _SESSION_START):
        session_ok = _text_pair(
            settings_texts,
            ("sessionstart", "session_start", "session-start"),
            ("playbook", "playbooks"),
        )
    door_ok = _hook_ok(
        entries,
        _DOOR,
        ("playbook", "playbooks", "lesson", "lessons", "tagged", "tag", "door"),
        root_path,
    )
    if not _event_seen(entries, _DOOR):
        door_ok = _text_pair(
            settings_texts,
            ("pretooluse", "pre-tool", "door"),
            ("lesson", "lessons", "playbook", "playbooks", "tagged"),
        )
    s2 = bool(session_ok and door_ok)

    s3 = _hook_ok(
        entries,
        _PRECOMPACT,
        ("handoff", "handoffs", "hand-off", "hand-offs", "hand_off", "hand_offs"),
        root_path,
    )
    if not _event_seen(entries, _PRECOMPACT):
        s3 = _text_pair(
            settings_texts,
            ("precompact", "pre-compaction", "pre_compaction", "before compaction"),
            ("handoff", "handoffs", "hand-off", "hand-offs", "hand_off", "hand_offs"),
        )

    s4 = _hook_ok(
        entries,
        _PROMPT,
        ("state", "states", "time", "open", "red", "reds", "row", "rows"),
        root_path,
    )
    if not _event_seen(entries, _PROMPT):
        s4 = _text_pair(
            settings_texts,
            ("userpromptsubmit", "user prompt submit", "user_prompt_submit"),
            ("state", "states", "time", "open", "red", "reds", "row", "rows"),
        )

    s5 = bool(
        (_model_pinned(settings_datas) or _text_value_pinned(
            settings_texts, r"model\s*[:=]\s*\"?([a-z0-9_./:\-]+)"))
        and (_effort_pinned(settings_datas) or _text_value_pinned(
            settings_texts, r"effort(?:level)?\s*[:=]\s*\"?([a-z0-9_./:\-]+)"))
    )

    s6 = _check_s6(json_datas, mechanism_texts, found["transcripts"])
    s7 = _check_s7(entries, settings_texts)

    return {
        "S1": bool(s1),
        "S2": bool(s2),
        "S3": bool(s3),
        "S4": bool(s4),
        "S5": bool(s5),
        "S6": bool(s6),
        "S7": bool(s7),
    }
