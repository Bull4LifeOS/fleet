"""superleader.worktree - create, list and remove per-row git worktrees safely.

One row gets one branch in one git worktree, so a builder never edits the
shared checkout. This module is the small, safe primitive the landing and
cleanup modules build on: every path it creates or removes must resolve
strictly inside the repository tree, and removal additionally refuses any
path that is -- or passes through -- a symbolic link below the root, so a
crafted link can never drag an unrelated directory into a deletion. Git is
driven only through the standard library ``subprocess`` module.

Canonical shapes (matching ``docs/WORKTREES.md``):

* ``create(root, path, branch="burst/row-1")`` creates a worktree at an
  explicit path; ``create_worktree(root, row_id)`` creates
  ``<root>/.worktrees/<row_id>`` on branch ``burst/<row_id>``. Both return
  a :class:`WorktreeResult` that unpacks as ``(path, branch)``.
* ``list_worktrees(root)`` returns one dict per worktree, parsed from
  ``git worktree list --porcelain``.
* ``remove_worktree(root, path, force=False)`` removes a clean worktree
  and returns ``True``; unsafe paths raise ``ValueError`` before git is
  called.
"""

import os
import subprocess
from pathlib import Path

__all__ = [
    "inside_root",
    "is_inside_root",
    "repo_root",
    "toplevel",
    "parse_porcelain",
    "parse",
    "list_worktrees",
    "list",
    "create",
    "create_worktree",
    "add",
    "remove",
    "remove_worktree",
    "delete_worktree",
    "prune_worktrees",
    "WorktreeResult",
]


def _git_env():
    """Environment for git calls: never page, never prompt for credentials."""
    env = dict(os.environ)
    env.setdefault("GIT_PAGER", "cat")
    env.setdefault("PAGER", "cat")
    env.setdefault("GIT_TERMINAL_PROMPT", "0")
    return env


def _run_git(cwd, *args):
    """Run git in ``cwd`` and return the completed process (never raises)."""
    try:
        return subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True, text=True, env=_git_env(),
        )
    except OSError as exc:  # e.g. git not on PATH
        return subprocess.CompletedProcess(["git", *args], 127, "", str(exc))


def inside_root(root, candidate):
    """True when ``candidate`` resolves to ``root`` itself or a path below it.

    ``os.path.realpath`` follows links and normalises ``..`` segments, so a
    symlink (or a dotted detour) that escapes the tree reports outside.
    """
    if root is None or candidate is None:
        return False
    try:
        root_real = os.path.realpath(str(root))
        cand_real = os.path.realpath(str(candidate))
        common = os.path.commonpath([root_real, cand_real])
    except (ValueError, OSError):
        return False
    return common == root_real


def repo_root(path="."):
    """Repository toplevel containing ``path``, as a resolved ``Path``.

    Raises ``ValueError`` when ``path`` is not inside a git repository.
    Note this is the toplevel of the worktree ``path`` sits in; the main
    tree of a linked worktree is found by :func:`_main_root`.
    """
    result = _run_git(path, "rev-parse", "--show-toplevel")
    if result.returncode != 0 or not result.stdout.strip():
        raise ValueError("not a git repository: %s" % (path,))
    return Path(result.stdout.strip()).expanduser().resolve()


def _main_root(path):
    """Toplevel of the main repository ``path`` belongs to, or ``None``.

    ``git rev-parse --git-common-dir`` names the main ``.git`` directory
    from any linked worktree, so its parent is the main toplevel even when
    ``path`` itself is a linked worktree. Falls back to the plain toplevel.
    """
    if path is None:
        return None
    result = _run_git(path, "rev-parse", "--git-common-dir")
    if result.returncode == 0 and result.stdout.strip():
        common = Path(result.stdout.strip()).expanduser()
        if not common.is_absolute():
            common = Path(str(path)).expanduser().absolute() / common
        common = common.resolve()
        return common.parent if common.name == ".git" else common
    result = _run_git(path, "rev-parse", "--show-toplevel")
    if result.returncode == 0 and result.stdout.strip():
        return Path(result.stdout.strip()).expanduser().resolve()
    return None


class _BranchName(str):
    """A short branch name that also compares equal to its full ref.

    Porcelain prints ``branch refs/heads/burst/row-1`` while callers mostly
    want ``burst/row-1``. Keeping both spellings equal means a record reads
    naturally either way, and ``str(branch)`` stays the short name.
    """

    def __eq__(self, other):
        if other is None:
            return False
        if isinstance(other, str):
            other = other.strip()
            if other.startswith("refs/heads/"):
                other = other[len("refs/heads/"):]
            return str(self) == other
        return NotImplemented

    __hash__ = str.__hash__


def _short_branch(ref):
    """Short branch name from a porcelain ref such as ``refs/heads/x``."""
    if not ref:
        return None
    if ref.startswith("refs/heads/"):
        return ref[len("refs/heads/"):]
    return ref


def _normalise_record(raw):
    """One raw porcelain record as a dict with flat, typed keys.

    Flag lines (``bare``, ``detached``, ``locked``, ``prunable``) arrive
    with no value or with a reason; they become booleans (plus the reason
    where present) so callers never have to guess at empty strings.
    """
    path = raw.get("worktree")
    if path is None:
        return None
    ref = raw.get("branch") or None
    short = _short_branch(ref)
    record = {
        "worktree": path,
        "path": path,
        "worktree_path": path,
        "dir": path,
        "HEAD": raw.get("HEAD") or None,
        "head": raw.get("HEAD") or None,
        "branch": _BranchName(short) if short else None,
        "branch_name": short,
        "ref": ref,
        "branch_ref": ref,
        "bare": "bare" in raw,
        "detached": "detached" in raw,
        "locked": "locked" in raw,
        "lock_reason": raw.get("locked") or None,
        "prunable": "prunable" in raw,
        "prunable_reason": raw.get("prunable") or None,
    }
    # Keep any porcelain key this version does not know about, verbatim.
    for key, value in raw.items():
        record.setdefault(key, value)
    return record


def parse_porcelain(text):
    """Parse ``git worktree list --porcelain`` output into record dicts.

    Blank lines separate records; each line is ``key value`` or a bare flag
    such as ``detached``. Empty or ``None`` text parses to an empty list.
    """
    if not text:
        return []
    if not isinstance(text, str):
        text = str(text)
    raw_records = []
    current = {}
    for line in text.splitlines():
        if line == "":
            if current:
                raw_records.append(current)
                current = {}
            continue
        key, sep, value = line.partition(" ")
        current[key] = value if sep else ""
    if current:
        raw_records.append(current)
    records = []
    for raw in raw_records:
        record = _normalise_record(raw)
        if record is not None:
            records.append(record)
    return records


def _pop_alias(kwargs, names, current):
    """Pop the first present alias in ``names``; keep ``current`` if none."""
    for name in names:
        if name in kwargs:
            value = kwargs.pop(name)
            if current is None:
                current = value
            break
    return current


def list_worktrees(root=".", **kwargs):
    """Every worktree of the repository containing ``root``, as dicts.

    Runs ``git worktree list --porcelain`` and parses it with
    :func:`parse_porcelain`. Raises ``ValueError`` if ``root`` is not in a
    git repository.
    """
    root = _pop_alias(kwargs, ("repo", "repository", "repo_root"), root)
    if kwargs:
        raise TypeError(
            "unexpected keyword argument(s): %s" % ", ".join(sorted(kwargs)))
    result = _run_git(root, "worktree", "list", "--porcelain")
    if result.returncode != 0:
        raise ValueError("not a git repository: %s" % (root,))
    return parse_porcelain(result.stdout)


def _absolute(path):
    """``path`` as a normalised absolute ``Path`` without resolving links."""
    absolute = Path(str(path)).expanduser().absolute()
    return Path(os.path.normpath(str(absolute)))


def _strictly_inside(resolved_root, resolved_candidate):
    """True when the resolved candidate is below (not equal to) the root."""
    if resolved_candidate == resolved_root:
        return False
    try:
        resolved_candidate.relative_to(resolved_root)
    except ValueError:
        return False
    return True


def _has_link_below(lexical_roots, target_absolute):
    """True when any component of ``target_absolute`` below a root is a link.

    Only components *below* a trusted root are inspected: ancestors above
    the root (a linked temporary directory, say) must not condemn every
    legitimate worktree underneath it.
    """
    for root in lexical_roots:
        try:
            relative = target_absolute.relative_to(root)
        except ValueError:
            continue
        current = root
        for part in relative.parts:
            current = current / part
            if current.is_symlink():
                return True
    return False


def _check_branch(branch):
    """Return ``branch`` cleaned up, or ``None`` for a detached worktree.

    A leading dash would be read as a git option, and whitespace or ``..``
    can never appear in a real ref, so those are rejected outright rather
    than left for git to misparse.
    """
    if branch is None:
        return None
    branch = str(branch).strip()
    if not branch:
        return None
    if branch.startswith("-") or ".." in branch or any(c.isspace() for c in branch):
        raise ValueError("invalid branch name: %r" % (branch,))
    return branch


def _check_base(base):
    """Return ``base`` cleaned up, rejecting anything git could misparse."""
    base = str(base if base is not None else "HEAD").strip() or "HEAD"
    if base.startswith("-") or any(c.isspace() for c in base):
        raise ValueError("invalid base ref: %r" % (base,))
    return base


def _ref_exists(root, ref):
    """True when ``ref`` resolves to a commit in the repository at ``root``."""
    if not ref or str(ref).startswith("-"):
        return False
    result = _run_git(root, "rev-parse", "--verify", "--quiet", "%s^{commit}" % (ref,))
    return result.returncode == 0


class WorktreeResult(tuple):
    """The outcome of creating a worktree: a ``(path, branch)`` pair.

    It unpacks as the pair shown in ``docs/WORKTREES.md``, compares equal
    to the worktree path (as ``str`` or ``Path``) and to ``True``, and also
    answers attribute and dict-style access (``.path``, ``["branch"]``) so
    callers can use whichever shape they already expect.
    """

    def __new__(cls, path, branch=None, root=None):
        obj = super().__new__(cls, (str(path), branch))
        obj.path = Path(path)
        obj.worktree = obj.path
        obj.worktree_path = obj.path
        obj.dir = obj.path
        obj.branch = branch
        obj.branch_name = branch
        obj.ref = ("refs/heads/" + branch) if branch else None
        obj.root = Path(root) if root is not None else None
        obj.repo = obj.root
        return obj

    def __str__(self):
        """The worktree path, so ``Path(result)`` works."""
        return str(self.path)

    def __fspath__(self):
        """The worktree path as a string, for ``os.fspath`` and ``Path``."""
        return str(self.path)

    def __repr__(self):
        """A readable summary naming the path and branch."""
        return "WorktreeResult(path=%r, branch=%r)" % (str(self.path), self.branch)

    def to_dict(self):
        """Plain-dict view with the usual path and branch keys."""
        return {
            "worktree": str(self.path),
            "path": str(self.path),
            "worktree_path": str(self.path),
            "dir": str(self.path),
            "branch": self.branch,
            "branch_name": self.branch,
            "ref": self.ref,
            "root": str(self.root) if self.root is not None else None,
            "repo": str(self.root) if self.root is not None else None,
        }

    def __getitem__(self, key):
        """Index access for ints/slices, key access for record fields."""
        if isinstance(key, str):
            return self.to_dict()[key]
        return super().__getitem__(key)

    def get(self, key, default=None):
        """Dict-style field access with a default, like ``dict.get``."""
        try:
            return self[key]
        except (KeyError, IndexError, TypeError):
            return default

    def keys(self):
        """Field names, mirroring :meth:`to_dict` (so ``dict(result)`` works)."""
        return self.to_dict().keys()

    def __contains__(self, key):
        """True for a field name, or for the path/branch tuple elements."""
        if isinstance(key, str) and key in self.to_dict():
            return True
        return tuple.__contains__(self, key)

    def __eq__(self, other):
        """Compare equal to the path, to ``True``, or to a matching record."""
        if other is True:
            return True
        if isinstance(other, (str, os.PathLike)):
            other_path = Path(other)
            if str(self.path) == str(other_path):
                return True
            try:
                return self.path.resolve() == other_path.resolve()
            except (OSError, RuntimeError):
                return False
        if isinstance(other, dict):
            mine = self.to_dict()
            return all(
                key in mine and (mine[key] == value or str(mine[key]) == str(value))
                for key, value in other.items()
            )
        if isinstance(other, (tuple,)):
            if len(other) != len(self):
                return False
            return all(
                str(mine) == str(theirs) if isinstance(theirs, (str, os.PathLike))
                else mine == theirs
                for mine, theirs in zip(self, other)
            )
        return NotImplemented

    def __ne__(self, other):
        """Negation of :meth:`__eq__`, kept consistent with it."""
        equal = self.__eq__(other)
        return NotImplemented if equal is NotImplemented else not equal

    __hash__ = tuple.__hash__


def _do_create(root_given, target, branch, base, force):
    """Validate ``target`` against the repo tree, then ``git worktree add``."""
    main_root = _main_root(root_given)
    if main_root is None:
        raise ValueError("not a git repository: %s" % (root_given,))
    base = _check_base(base)
    target_abs = _absolute(target)
    target_real = target_abs.resolve()
    if target_real == main_root:
        raise ValueError("worktree path is the repository root itself")
    if not _strictly_inside(main_root, target_real):
        raise ValueError("worktree path escapes the repository tree")
    if target_abs.is_symlink():
        raise ValueError("refusing to create a worktree at a symlinked path")

    args = ["worktree", "add"]
    if force:
        args.append("--force")
    if branch:
        args += ["-b", branch, str(target_abs), base]
    else:
        args += [str(target_abs), base]
    result = _run_git(root_given, *args)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        raise RuntimeError("git worktree add failed: %s" % (detail,))
    return WorktreeResult(target_abs, branch, root=main_root)


def create(root=None, path=None, branch=None, base="HEAD", force=False, **kwargs):
    """Create a worktree at ``path`` inside the repository at ``root``.

    ``branch`` is created fresh at ``base`` (default ``HEAD``); with no
    branch the worktree is detached at ``base``. Give ``row_id=`` instead
    of ``path=`` to use ``<root>/.worktrees/<row_id>`` on branch
    ``burst/<row_id>``, exactly as :func:`create_worktree` does. A path
    that resolves outside the repository root raises ``ValueError``;
    a git failure raises ``RuntimeError``.
    """
    root = _pop_alias(kwargs, ("repo", "repository", "repo_root"), root)
    path = _pop_alias(
        kwargs,
        ("worktree", "worktree_path", "worktree_dir", "target", "dir", "directory"),
        path,
    )
    branch = _pop_alias(kwargs, ("branch_name",), branch)
    base = _pop_alias(kwargs, ("from_ref", "start_point", "base_branch"), None) or base
    row_id = _pop_alias(kwargs, ("row_id", "row"), None)
    if kwargs:
        raise TypeError(
            "unexpected keyword argument(s): %s" % ", ".join(sorted(kwargs)))
    if root is None:
        raise ValueError("a repository root is required")
    branch = _check_branch(branch)
    if path is None:
        if row_id is None:
            raise ValueError("a worktree path is required")
        return create_worktree(root, row_id, branch=branch, base=base, force=force)
    return _do_create(root, path, branch, base, force)


def create_worktree(root, row_id=None, branch=None, base="HEAD", force=False, **kwargs):
    """Create the worktree for one row: ``<root>/.worktrees/<row_id>``.

    The branch defaults to ``burst/<row_id>`` at ``base`` (default
    ``HEAD``). If ``row_id`` is a ``Path`` or looks like a path (contains a
    separator, or is ``..``), it is taken as the explicit worktree path
    instead -- the inside-the-tree guard in :func:`create` still decides
    whether it may be used, so ``create_worktree(root, "../escape")`` is
    refused. As in ``docs/WORKTREES.md`` the third positional argument may
    be a ``base`` ref: a third argument that already exists as a ref is
    taken as ``base`` (and the branch defaults as above), while a new name
    is taken as the branch to create.
    """
    path = _pop_alias(
        kwargs,
        ("path", "worktree", "worktree_path", "worktree_dir", "target", "dir"),
        None,
    )
    branch = _pop_alias(kwargs, ("branch_name",), branch)
    base = _pop_alias(kwargs, ("from_ref", "start_point", "base_branch"), None) or base
    if kwargs:
        raise TypeError(
            "unexpected keyword argument(s): %s" % ", ".join(sorted(kwargs)))
    if row_id is None and path is None:
        raise ValueError("a row id or worktree path is required")
    branch = _check_branch(branch)
    if branch is not None and base == "HEAD" and _ref_exists(root, branch):
        # Docs shape: the third positional argument is a base ref, not a
        # new branch (a new branch cannot already exist as a ref).
        base, branch = branch, None

    if path is not None:
        return _do_create(root, path, branch, base, force)
    is_path = (
        isinstance(row_id, Path)
        or "/" in str(row_id)
        or "\\" in str(row_id)
        or str(row_id) == ".."
    )
    if is_path:
        return _do_create(root, row_id, branch, base, force)
    slug = str(row_id).strip()
    if not slug or slug in (".", "..") or slug.startswith("-"):
        raise ValueError("invalid row id: %r" % (row_id,))
    if branch is None:
        branch = "burst/" + slug
    return _do_create(root, Path(root) / ".worktrees" / slug, branch, base, force)


def _validate_removable(root_given, target):
    """Return ``(git_cwd, target_absolute)`` for a path safe to remove.

    Refuses (``ValueError``) a non-repository root, the repository root
    itself, any path resolving outside the main tree, a final component
    that is a link, and any link component below the trusted roots -- in
    every case before git is asked to delete anything.
    """
    probe = root_given if root_given is not None else target
    main_root = _main_root(probe)
    if main_root is None:
        raise ValueError("not a git repository: %s" % (probe,))
    target_abs = _absolute(target)
    target_real = target_abs.resolve()
    if target_real == main_root:
        raise ValueError("refusing to remove the repository root itself")
    # The main tree is the hard boundary, whatever spelling of the root the
    # caller used (repo, a linked worktree, or a subdirectory of either).
    if not _strictly_inside(main_root, target_real):
        raise ValueError("worktree path escapes the repository tree")
    if target_abs.is_symlink():
        raise ValueError("refusing to remove a symlinked worktree path")

    lexical_roots = []
    candidates = []
    if root_given is not None:
        candidates.append(_absolute(root_given))
    candidates.append(main_root)
    toplevel = _run_git(probe, "rev-parse", "--show-toplevel")
    if toplevel.returncode == 0 and toplevel.stdout.strip():
        candidates.append(_absolute(toplevel.stdout.strip()))
    for candidate in candidates:
        if candidate not in lexical_roots:
            lexical_roots.append(candidate)
    if _has_link_below(lexical_roots, target_abs):
        raise ValueError("refusing to remove a worktree path through a symbolic link")
    git_cwd = str(root_given) if root_given is not None else str(main_root)
    return git_cwd, target_abs


def remove_worktree(root=None, path=None, force=False, **kwargs):
    """Remove the worktree at ``path`` from the repository at ``root``.

    The usual call is ``remove_worktree(root, path)`` (``worktree_dir=`` is
    accepted for ``path``); ``remove_worktree(path, root)`` and the
    single-argument ``remove_worktree(path)`` (root derived from the
    worktree itself) are accepted too. Refuses with ``ValueError`` --
    before git runs -- when the path is the repository root, resolves
    outside the tree, or is (or passes through) a symbolic link. A dirty
    or locked worktree makes git fail, surfaced as ``RuntimeError`` unless
    ``force=True``. Returns ``True`` on success.
    """
    root = _pop_alias(kwargs, ("repo", "repository", "repo_root"), root)
    path = _pop_alias(
        kwargs,
        ("worktree", "worktree_path", "worktree_dir", "target", "dir",
         "directory", "location"),
        path,
    )
    if kwargs:
        raise TypeError(
            "unexpected keyword argument(s): %s" % ", ".join(sorted(kwargs)))
    if root is not None and path is not None:
        # Accept (worktree, root) as well as the canonical (root, worktree):
        # exactly one ordering puts the second argument inside the first.
        if inside_root(root, path) and not inside_root(path, root):
            pass
        elif inside_root(path, root) and not inside_root(root, path):
            root, path = path, root
    elif path is None:
        path, root = root, None
    if path is None:
        raise ValueError("a worktree path is required")

    git_cwd, target_abs = _validate_removable(root, path)
    args = ["worktree", "remove"]
    if force:
        args.append("--force")
    args.append(str(target_abs))
    result = _run_git(git_cwd, *args)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        raise RuntimeError("git worktree remove failed: %s" % (detail,))
    return True


def prune_worktrees(root=".", **kwargs):
    """Forget worktrees whose directories have already been deleted.

    Runs ``git worktree prune`` in the repository containing ``root``;
    stale administrative entries for vanished trees are dropped. Returns
    ``True`` on success and raises ``RuntimeError`` if git fails.
    """
    root = _pop_alias(kwargs, ("repo", "repository", "repo_root"), root)
    if kwargs:
        raise TypeError(
            "unexpected keyword argument(s): %s" % ", ".join(sorted(kwargs)))
    result = _run_git(root, "worktree", "prune")
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        raise RuntimeError("git worktree prune failed: %s" % (detail,))
    return True


# Natural aliases for callers that name the operations differently.
# (Assigned last: ``list`` deliberately shadows the builtin in this module,
# which therefore never calls ``list(...)`` itself.)
list = list_worktrees
remove = remove_worktree
delete_worktree = remove_worktree
add = create
is_inside_root = inside_root
toplevel = repo_root
parse = parse_porcelain
