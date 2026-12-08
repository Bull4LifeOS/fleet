"""superleader.worktree_repair - forget worktree registrations that vanished.

A builder that crashes (or a worktree removed by hand with ``rm -rf``)
leaves a registration behind in ``.git/worktrees/``: ``git worktree list``
still shows a directory that no longer exists, confusing every later
listing. This module finds those ghosts and forgets them with the one
sanctioned tool for the job, ``git worktree prune --expire now``.

It complements the two sibling cleanups without changing them:
``worktree_prune`` removes worktrees whose branch merged, and
``worktree_clean`` removes worktrees that are clean -- both act on
worktrees that still exist. Repair acts only on registrations whose
worktree directory has vanished, and it *never deletes a directory
itself*: the only mutating command it can run is the prune above, which
removes git's own administrative files, never worktree contents.

Safety classification, decided before anything is pruned:

* the main worktree is always ``kept``;
* a bare entry is ``skipped`` (there is no working tree to lose);
* a path whose final component is a symlink is ``skipped`` -- a link is
  never handed to any deletion step and its target is never followed;
* a locked entry is ``kept`` while its directory exists and ``skipped``
  when it has vanished (git's prune also respects locked entries, so the
  registration survives either way);
* anything else whose directory is gone (or that git itself marks
  ``prunable`` because its ``gitdir`` link is broken) is ``missing``.

With ``dry_run=True`` (the default) nothing is forgotten: candidates are
reported in ``would_prune``. With ``dry_run=False`` the prune runs --
and only when at least one safe candidate exists, so a repository whose
only oddities are locked or symlinked entries is left completely alone --
and candidates git no longer lists afterwards are reported in ``pruned``.
"""

import os
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

__all__ = ["repair", "RepairResult", "Result"]


@dataclass
class RepairResult:
    """Outcome of one :func:`repair` run; paths are strings as git listed them.

    ``missing`` holds every vanished registration that is safe to forget,
    in both modes. ``would_prune`` mirrors ``missing`` in a dry run (what
    a prune *would* forget) and is empty when the run actually prunes;
    ``pruned`` is the dual: populated only by an applying run, and only
    with candidates verified gone from a fresh ``git worktree list``.
    """

    missing: list[str] = field(default_factory=list)
    would_prune: list[str] = field(default_factory=list)
    pruned: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    kept: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    dry_run: bool = True
    root: str = ""
    repo: str = ""

    def to_dict(self):
        """Plain-dict view of the result, for reports and JSON logs."""
        return {
            "missing": list(self.missing),
            "would_prune": list(self.would_prune),
            "pruned": list(self.pruned),
            "skipped": list(self.skipped),
            "kept": list(self.kept),
            "errors": list(self.errors),
            "dry_run": self.dry_run,
            "root": self.root,
            "repo": self.repo,
        }

    def __getitem__(self, key):
        """Dict-style access to the :meth:`to_dict` view (``result["missing"]``)."""
        return self.to_dict()[key]

    def get(self, key, default=None):
        """Dict-style lookup with a default, like ``dict.get``."""
        return self.to_dict().get(key, default)


# Short alias, matching the naming style of the sibling result types.
Result = RepairResult


def _coerce_path_text(value):
    """Text form of a path-like ``value``, or None for anything else.

    Callers pass str, bytes and Path paths; anything else (None, numbers,
    containers, objects whose ``__fspath__`` raises) is junk input. Junk
    becomes None here so callers fail with the documented ValueError (or
    skip the entry) instead of leaking a stray TypeError/RuntimeError.
    """
    try:
        if isinstance(value, bytes):
            return os.fsdecode(value)
        raw = os.fspath(value)
    except Exception:
        return None
    if isinstance(raw, bytes):
        return os.fsdecode(raw)
    return raw if isinstance(raw, str) else None


def _output_text(result, field_name="stdout"):
    """Text of one captured output stream, or "" for junk output.

    A raced or faked subprocess can yield None or bytes where text was
    expected; treating that as empty keeps a broken git call a dull
    "no repository" / empty listing instead of an AttributeError crash.
    """
    try:
        out = getattr(result, field_name)
    except Exception:
        return ""
    if isinstance(out, bytes):
        return os.fsdecode(out)
    return out if isinstance(out, str) else ""


def _returncode(result):
    """Integer return code of a completed process, or None for junk."""
    try:
        code = result.returncode
    except Exception:
        return None
    return code if isinstance(code, int) else None


def _safe_exists(path):
    """``path.exists()`` that is False for paths that cannot be stated.

    ``Path.exists`` re-raises OSError for over-long names (ENAMETOOLONG)
    on some supported Pythons (3.12) instead of returning False, and
    raises ValueError for embedded null bytes on others. Either way the
    path plainly is not there, which is all callers need to know.
    """
    try:
        return path.exists()
    except (OSError, ValueError):
        return False


def _safe_is_dir(path):
    """``path.is_dir()`` that is False for un-statable paths (see _safe_exists)."""
    try:
        return path.is_dir()
    except (OSError, ValueError):
        return False


def _safe_is_symlink(path):
    """``path.is_symlink()`` that is False for un-statable paths."""
    try:
        return path.is_symlink()
    except (OSError, ValueError):
        return False


def _run_git(cwd, *args):
    """Run git in ``cwd`` and return the completed process (never raises)."""
    try:
        result = subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True, text=True, check=False,
        )
    except Exception as exc:  # e.g. git not on PATH, null byte in cwd
        try:
            detail = str(exc)
        except Exception:
            detail = type(exc).__name__
        return subprocess.CompletedProcess(["git", *args], 127, "", detail)
    if _returncode(result) is None:
        # A faked/raced subprocess handed back nothing usable; report it
        # exactly like a git that could not run.
        return subprocess.CompletedProcess(
            ["git", *args], 127, "", "git returned no usable result"
        )
    return result


def _git_toplevel(path):
    """Repository toplevel containing ``path``, or None if there is none."""
    result = _run_git(path, "rev-parse", "--show-toplevel")
    out = _output_text(result).strip()
    if _returncode(result) == 0 and out:
        return Path(out)
    return None


def _find_repo(root):
    """Return ``(given_absolute, repo_toplevel)`` for ``root``.

    ``root`` may be a repository root (or any directory inside one), or a
    workspace directory holding the repository as an immediate child.
    Raises ValueError when no repository can be found that way.
    """
    text = _coerce_path_text(root)
    if text is None:
        raise ValueError("invalid root argument")
    # "" would otherwise become Path(".") and silently repair the cwd;
    # a null byte can never name a directory on any platform.
    if text == "" or "\x00" in text:
        raise ValueError("root does not exist: %s" % (text,))
    try:
        given = Path(text).expanduser().absolute()
    except (OSError, RuntimeError, ValueError):
        raise ValueError("root does not exist: %s" % (text,)) from None
    if not _safe_exists(given):
        raise ValueError("root does not exist: %s" % (text,))
    toplevel = _git_toplevel(given)
    if toplevel is not None:
        return given, toplevel
    # A bare repository has no working tree, so --show-toplevel fails
    # there; the repository root is then the git dir itself.
    if _returncode(_run_git(given, "rev-parse", "--git-dir")) == 0:
        return given, given
    if _safe_is_dir(given):
        try:
            children = sorted(given.iterdir())
        except (OSError, ValueError):
            # Unreadable (or raced-away) workspace: no repository found
            # that way, which is the ValueError below -- not a crash.
            children = []
        for child in children:
            # Never look inside a linked directory for the repository.
            if _safe_is_symlink(child) or not _safe_is_dir(child):
                continue
            if _safe_exists(child / ".git"):
                toplevel = _git_toplevel(child)
                if toplevel is not None:
                    return given, toplevel
    raise ValueError(
        "not a git repository (or a directory holding one): %s" % (text,)
    )


def _parse_porcelain(text):
    """Parse ``git worktree list --porcelain`` output into records.

    Each record keeps the flags repair needs: ``bare``, ``locked``,
    ``prunable`` (the key itself, whose value is git's reason string),
    and ``path`` exactly as git spelled it. Junk input (None, bytes,
    wrong types, empty paths) yields decoded records or ``[]``, never
    a crash: a listing we cannot read is simply empty here.
    """
    if text is None:
        return []
    if isinstance(text, bytes):
        text = os.fsdecode(text)
    elif not isinstance(text, str):
        return []
    records = []
    current = {}
    for line in (text or "").splitlines():
        if line == "":
            if current:
                records.append(current)
                current = {}
            continue
        key, sep, value = line.partition(" ")
        current[key] = value if sep else ""
    if current:
        records.append(current)
    parsed = []
    for record in records:
        path = record.get("worktree")
        if not path:
            continue
        parsed.append({
            "path": path,
            "bare": "bare" in record,
            "locked": "locked" in record,
            "prunable": "prunable" in record,
        })
    return parsed


def _list_worktrees(repo_root):
    """Every worktree record of ``repo_root``, or None if git cannot list."""
    result = _run_git(repo_root, "worktree", "list", "--porcelain")
    if _returncode(result) != 0:
        return None
    return _parse_porcelain(_output_text(result))


def _resolved(path):
    """Resolved string for ``path`` (which may not exist), or None.

    Junk paths (wrong types, empty, null bytes, over-long names,
    symlink loops) all resolve to None rather than raising: callers
    compare spellings, and an unresolvable spelling simply matches
    nothing -- it must never abort a whole repair run.
    """
    text = _coerce_path_text(path)
    if not text:
        return None
    try:
        return str(Path(text).resolve(strict=False))
    except Exception:
        return None


def _main_worktree_paths(repo_root):
    """Resolved strings naming the main worktree, however git spells the root.

    Three spellings can denote it: the repository toplevel of ``repo_root``
    itself, and the parent of the common dir when that dir is a ``.git``
    directory (which identifies the main tree even when ``repo_root`` is a
    linked worktree). The first-listed entry is handled by the caller.
    """
    candidates = []
    toplevel = _git_toplevel(repo_root)
    if toplevel is not None:
        resolved = _resolved(toplevel)
        if resolved:
            candidates.append(resolved)
    result = _run_git(repo_root, "rev-parse", "--git-common-dir")
    common_out = _output_text(result).strip()
    if _returncode(result) == 0 and common_out:
        common = Path(common_out)
        if not common.is_absolute():
            repo_text = _coerce_path_text(repo_root)
            if repo_text is None:
                return candidates
            common = Path(repo_text) / common
        if common.name == ".git":
            resolved = _resolved(common.parent)
            if resolved and resolved not in candidates:
                candidates.append(resolved)
    return candidates


def _entry_fields(entry):
    """``(path_text_or_None, bare, locked, prunable)`` for one listing entry.

    Junk entries (non-mappings, missing keys, unusable paths) degrade to
    ``(None, False, False, False)`` so the caller can skip just that
    entry instead of losing the whole repair run to a KeyError/TypeError.
    """
    try:
        getter = entry.get
        return (
            _coerce_path_text(getter("path")),
            bool(getter("bare")),
            bool(getter("locked")),
            bool(getter("prunable")),
        )
    except Exception:
        return None, False, False, False


def _entry_list(entries):
    """Entries as a list; an un-iterable listing is an empty listing."""
    try:
        return list(entries)
    except Exception:
        return []


def repair(root, dry_run=True):
    """Forget registrations under ``root`` whose worktree directory vanished.

    ``root`` is a repository root (or a directory inside one), or a
    workspace directory holding the repository as an immediate child.
    Returns a :class:`RepairResult`: vanished-but-safe registrations in
    ``missing`` (mirrored into ``would_prune`` on a dry run, verified
    into ``pruned`` on an applying run), healthy entries in ``kept``,
    and bare / locked-vanished / symlink entries in ``skipped``.

    The only command that can change anything is
    ``git worktree prune --expire now``, run at most once and only when
    ``dry_run`` is False and at least one safe candidate exists. This function
    never deletes a directory. Raises ValueError if ``root`` holds no
    repository or git cannot list its worktrees.
    """
    given, repo_root = _find_repo(root)
    entries = _list_worktrees(repo_root)
    if entries is None:
        raise ValueError(
            "cannot list worktrees for repository: %s" % (str(given),)
        )

    # Only an explicit False applies a prune. Falsy junk (None, 0, "",
    # []) used to fall through to the mutating path; anything other
    # than False is a dry run, which can do no harm.
    apply_prune = dry_run is False
    result = RepairResult(
        dry_run=not apply_prune,
        root=str(given),
        repo=str(repo_root),
    )
    main_paths = _main_worktree_paths(repo_root)

    for index, entry in enumerate(_entry_list(entries)):
        path_str, bare, locked, prunable = _entry_fields(entry)
        if not path_str:
            # No usable path: never guess ("" would mean the cwd).
            continue
        path = Path(path_str)

        if bare:
            result.skipped.append(path_str)
            continue
        # A link is never the main worktree and never a prune candidate,
        # whatever it points at -- not even at the repository itself.
        if _safe_is_symlink(path):
            result.skipped.append(path_str)
            continue
        resolved = _resolved(path)
        if index == 0 or (resolved is not None and resolved in main_paths):
            # Git lists the main worktree first; the resolved spellings
            # cover being handed a linked worktree as the root.
            result.kept.append(path_str)
            continue
        if locked:
            # Locked registrations survive pruning by design, vanished
            # or not; report which state they are in so callers can tell
            # a healthy lock from a ghost they must unlock by hand.
            if _safe_is_dir(path):
                result.kept.append(path_str)
            else:
                result.skipped.append(path_str)
            continue
        if not _safe_is_dir(path) or prunable:
            # The directory is gone (or replaced), or git says its
            # gitdir link is broken: a ghost registration, safe for
            # ``git worktree prune`` to forget. We delete nothing here;
            # a leftover directory or file at this path stays untouched.
            result.missing.append(path_str)
            continue
        result.kept.append(path_str)

    if result.dry_run:
        result.would_prune = list(result.missing)
        return result

    # Re-check immediately before the one mutating step: a candidate
    # swapped for a symlink since listing is skipped, never pruned.
    candidates = []
    still_missing = []
    for path_str in result.missing:
        if _safe_is_symlink(Path(path_str)):
            result.skipped.append(path_str)
        else:
            candidates.append(path_str)
            still_missing.append(path_str)
    result.missing = still_missing
    if not candidates:
        return result

    prune_result = _run_git(repo_root, "worktree", "prune", "--expire", "now")
    if _returncode(prune_result) != 0:
        detail = (
            _output_text(prune_result, "stderr").strip()
            or _output_text(prune_result, "stdout").strip()
        )
        result.errors.append("git worktree prune: %s" % (detail,))

    after = _list_worktrees(repo_root)
    if after is None:
        result.errors.append("cannot re-list worktrees after prune")
        result.skipped.extend(candidates)
        return result
    # A candidate counts as still listed when either its exact spelling
    # or its resolved spelling survives. Comparing resolved spellings
    # only would conflate every unresolvable candidate (None) with
    # every unresolvable survivor.
    listed_raw = set()
    listed_resolved = set()
    for entry in _entry_list(after):
        raw, _bare, _locked, _prunable = _entry_fields(entry)
        if not raw:
            continue
        listed_raw.add(raw)
        resolved_after = _resolved(raw)
        if resolved_after is not None:
            listed_resolved.add(resolved_after)
    for path_str in candidates:
        resolved = _resolved(path_str)
        if path_str in listed_raw or (
            resolved is not None and resolved in listed_resolved
        ):
            # Git kept it (something changed under us, e.g. a fresh
            # lock): report it as skipped rather than claiming a prune
            # that did not happen.
            result.skipped.append(path_str)
        else:
            result.pruned.append(path_str)
    return result
