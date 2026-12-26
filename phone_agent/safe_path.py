"""The one safe way to name a file: inside(root, path) is never a way out."""
import os


def inside(root, path):
    """The path from root to the file, "/" between the parts, or ValueError.

    path is taken relative to root (absolute paths are allowed and re-rooted).
    Refused when it leads outside root or to root itself, when it is empty,
    when it begins with "~", when one of its parts is .git (in any case of
    letters), or when it holds a NUL letter, a line end or a backslash.
    "." and ".." are worked out as text; no disk is read.
    """
    if not path or "\0" in path or "\n" in path or "\r" in path or "\\" in path:
        raise ValueError(repr(path))
    if path.startswith("~"):
        raise ValueError(repr(path))
    root = os.path.abspath(root)
    if os.path.isabs(path):
        base = os.path.commonpath([root, os.path.abspath(path)])
        if base != root:
            raise ValueError(repr(path))
        rel = os.path.relpath(os.path.abspath(path), root)
    else:
        rel = path
    parts = []
    for part in rel.replace("\\", "/").split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if not parts:
                raise ValueError(repr(path))
            parts.pop()
        elif part.lower() == ".git":
            raise ValueError(repr(path))
        else:
            parts.append(part)
    if not parts:
        raise ValueError(repr(path))
    return "/".join(parts)
