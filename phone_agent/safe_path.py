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
    top = [part for part in os.path.normpath(root).split("/") if part]
    at = [] if path.startswith("/") else list(top)
    for part in path.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            del at[-1:]
            continue
        at.append(part)
        if part.lower() == ".git" and at != top[:len(at)]:      # also one that is left again; only root itself may lie in one
            raise ValueError(repr(path))
    if at[:len(top)] != top or len(at) == len(top):
        raise ValueError(repr(path))
    return "/".join(at[len(top):])
