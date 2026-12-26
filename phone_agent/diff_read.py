"""The reader of a patch: what a unified diff changes, read from its text."""
import re

HUNK = re.compile(r"^@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
QUOTED = re.compile(r'^"a/(.*)" "b/(.*)"\s*$')


def _git_paths(line):
    """(old, new) paths of a "diff --git a/X b/Y" line, else (None, None)."""
    rest = line[len("diff --git "):]
    if rest.startswith('"'):                                  # quoted paths: "a/X" "b/Y"
        m = QUOTED.match(rest)
        return (m.group(1), m.group(2)) if m else (None, None)
    if not rest.startswith("a/"):
        return None, None
    body = rest[2:]
    i = body.find(" b/")
    while i > -1:                                             # one path twice: split where both sides match
        if body[:i] == body[i + 3:]:
            return body[:i], body[:i]
        i = body.find(" b/", i + 1)
    i = body.rfind(" b/")                                     # a move: the last " b/" separates the paths
    return (body[:i], body[i + 3:]) if i > -1 else (None, None)


def _header_path(line):
    """The path a "--- a/X" or "+++ b/X" line names, or None for /dev/null."""
    rest = line[4:].split("\t")[0]
    if len(rest) > 1 and rest.startswith('"') and rest.endswith('"'):
        rest = rest[1:-1]
    if rest == "/dev/null":
        return None
    return rest[2:] if rest[:2] in ("a/", "b/") else rest


def read(diff):
    """One dict per file the unified diff touches: path, change ("new", "gone",
    "moved" or "changed"), old (the path before a move, else None), added and
    removed line counts, binary."""
    files = []
    f = None
    old_left = new_left = 0                   # hunk lines still expected on each side

    def close():
        nonlocal f
        if f is None:
            return
        if f["rename_from"] is not None or f["rename_to"] is not None:
            change, old, path = "moved", f["rename_from"] or f["a"], f["rename_to"] or f["b"]
        elif f["new_mode"]:
            change, old, path = "new", None, f["new_path"] or f["b"]
        elif f["gone_mode"]:
            change, old, path = "gone", None, f["old_path"] or f["a"]
        else:
            change, old, path = "changed", None, f["new_path"] or f["b"] or f["old_path"] or f["a"]
        files.append({"path": path, "change": change, "old": old, "added": f["added"],
                      "removed": f["removed"], "binary": f["binary"]})
        f = None

    for raw in diff.splitlines():
        if (old_left > 0 or new_left > 0) and not raw.startswith("diff --git "):
            sign = raw[:1]                    # inside a hunk every line is content,
            if sign == "+":                   # even one that looks like a header
                f["added"] += 1
                new_left -= 1
            elif sign == "-":
                f["removed"] += 1
                old_left -= 1
            elif sign == " " or sign == "":
                old_left -= 1
                new_left -= 1
            continue
        old_left = new_left = 0
        if raw.startswith("diff --git "):
            close()
            a, b = _git_paths(raw)
            f = {"a": a, "b": b, "old_path": None, "new_path": None, "rename_from": None,
                 "rename_to": None, "new_mode": False, "gone_mode": False,
                 "added": 0, "removed": 0, "binary": False}
        elif f is None:
            continue
        elif raw.startswith("@@"):
            m = HUNK.match(raw)
            if m:
                old_left = int(m.group(1) or 1)
                new_left = int(m.group(2) or 1)
        elif raw.startswith("--- "):
            f["old_path"] = _header_path(raw)
        elif raw.startswith("+++ "):
            f["new_path"] = _header_path(raw)
        elif raw.startswith("new file mode"):
            f["new_mode"] = True
        elif raw.startswith("deleted file mode"):
            f["gone_mode"] = True
        elif raw.startswith("rename from "):
            f["rename_from"] = raw[len("rename from "):]
        elif raw.startswith("rename to "):
            f["rename_to"] = raw[len("rename to "):]
        elif raw.startswith("Binary files ") or raw.startswith("GIT binary patch"):
            f["binary"] = True
    close()
    return files


def outside(diff, allowed):
    """The paths, sorted and once each, that the patch touches though they are
    not in allowed; both paths of a move count."""
    touched = set()
    for f in read(diff):
        touched.add(f["path"])
        if f["old"] is not None:
            touched.add(f["old"])
    return sorted(touched - set(allowed))
