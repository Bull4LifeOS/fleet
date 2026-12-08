"""Edge-case tests for superleader.worktree_stale: messy input, no crashes.

These use a fake git (monkeypatched ``_run_git`` / ``subprocess.run``) so
they are fast and deterministic; the happy paths with a real repository
are covered by ``tests/test_worktree_stale.py``. Cases that exposed a bug
say so in their docstring.
"""

import subprocess
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

from superleader import worktree_stale

DAY = 24 * 60 * 60
NOW = 1735689600  # 2025-01-01T00:00:00Z
OLD_EPOCH = NOW - 30 * DAY


def _cp(stdout="", returncode=0, stderr=""):
    """A completed git process with the given output."""
    return subprocess.CompletedProcess(["git"], returncode, stdout, stderr)


def _porcelain(*records):
    """Porcelain text made of records, each a list of lines."""
    return "\n\n".join("\n".join(record) for record in records) + "\n"


def _main(path="/repo/main"):
    return ["worktree " + path, "HEAD main-head", "branch refs/heads/main"]


def _linked(path, branch="feature", *extra):
    lines = ["worktree " + path, "HEAD head"]
    if branch is not None:
        lines.append("branch refs/heads/" + branch)
    lines.extend(extra)
    return lines


def _install_fake_git(
    monkeypatch, tmp_path, porcelain="", epochs=None, statuses=None,
    list_returncode=0,
):
    """Replace ``_run_git`` with a dispatcher keyed by cwd and arguments.

    ``epochs`` maps a worktree path to the stdout of ``git log`` (or None
    for a failing git); ``statuses`` does the same for ``git status``.
    """
    epochs = epochs or {}
    statuses = statuses or {}
    toplevel = tmp_path / "repo"

    def fake(cwd, *args):
        if args == ("rev-parse", "--show-toplevel"):
            return _cp(str(toplevel) + "\n")
        if args == ("rev-parse", "--git-dir"):
            return _cp(".git\n")
        if args == ("worktree", "list", "--porcelain"):
            return _cp(porcelain, list_returncode, "list failed")
        if args and args[0] == "log":
            epoch = epochs.get(str(cwd), OLD_EPOCH)
            if epoch is None:
                return _cp("", 128, "no head")
            return _cp("%s\n" % (epoch,))
        if args and args[0] == "status":
            status = statuses.get(str(cwd), "")
            if status is None:
                return _cp("", 128, "status failed")
            return _cp(status)
        return _cp("", 128, "unexpected git call")

    monkeypatch.setattr(worktree_stale, "_run_git", fake)
    return toplevel


def _by_path(entries, path):
    matches = [e for e in entries if e["path"] == path]
    assert len(matches) == 1, "expected one entry for %r, got %r" % (path, entries)
    return matches[0]


@pytest.mark.parametrize(
    "bad_root",
    [None, "", "a\x00b", 123, 1.5, True, b"/tmp", ["x"], {"x": 1}],
)
def test_wrong_type_empty_and_null_roots_raise_value_error(bad_root):
    """Bad roots are ValueError, never TypeError, silence, or a cwd scan.

    Bug found: ``""`` silently meant the current directory (so the repo
    there was scanned), None/int/bytes raised TypeError, and a NUL byte
    raised a bare pathlib ValueError.
    """
    with pytest.raises(ValueError):
        worktree_stale.report(bad_root, now=NOW)


def test_missing_and_very_long_roots_raise_value_error(tmp_path):
    """Missing roots and absurdly long paths are a clean ValueError."""
    with pytest.raises(ValueError):
        worktree_stale.report(tmp_path / "missing", now=NOW)
    with pytest.raises(ValueError):
        worktree_stale.report(tmp_path / ("x" * 5000), now=NOW)
    with pytest.raises(ValueError):
        worktree_stale.report(str(tmp_path / ("y" * 5000)), now=NOW)


def test_non_repository_directory_and_file_raise_value_error(tmp_path, monkeypatch):
    """An existing non-repository directory (or a plain file) is ValueError."""
    monkeypatch.setattr(
        worktree_stale, "_run_git", lambda cwd, *args: _cp("", 128, "not a repo")
    )
    empty = tmp_path / "empty"
    empty.mkdir()
    plain = tmp_path / "plain.txt"
    plain.write_text("hi\n")
    with pytest.raises(ValueError):
        worktree_stale.report(empty, now=NOW)
    with pytest.raises(ValueError):
        worktree_stale.report(plain, now=NOW)


def test_unreadable_workspace_children_raise_value_error(tmp_path, monkeypatch):
    """PermissionError while listing a workspace dir becomes ValueError.

    Bug found: ``given.iterdir()`` raising PermissionError propagated to
    the caller instead of the documented ValueError.
    """
    monkeypatch.setattr(
        worktree_stale, "_run_git", lambda cwd, *args: _cp("", 128, "not a repo")
    )
    workspace = tmp_path / "workspace"
    workspace.mkdir()

    def denied(self, *args, **kwargs):
        raise PermissionError("denied")

    monkeypatch.setattr(Path, "iterdir", denied)
    with pytest.raises(ValueError):
        worktree_stale.report(workspace, now=NOW)


def test_run_git_swallows_oserror_timeout_and_null_byte(monkeypatch):
    """Injected subprocess failures never propagate out of ``_run_git``.

    Bug found: ``subprocess.TimeoutExpired`` and the ValueError raised
    for a NUL byte in the cwd escaped, and git was run with no timeout
    and an inherited stdin, so a hung or prompting git could stall the
    caller forever.
    """
    seen = {}

    def raising_oserror(cmd, **kwargs):
        seen.update(kwargs)
        raise FileNotFoundError("no git binary")

    monkeypatch.setattr(subprocess, "run", raising_oserror)
    result = worktree_stale._run_git("/repo", "status", "--porcelain")
    assert result.returncode == 127
    assert seen["stdin"] == subprocess.DEVNULL
    assert seen["timeout"] is not None and seen["timeout"] > 0
    assert seen["errors"] == "replace"

    def raising_timeout(cmd, **kwargs):
        raise subprocess.TimeoutExpired(cmd=cmd, timeout=kwargs.get("timeout"))

    monkeypatch.setattr(subprocess, "run", raising_timeout)
    result = worktree_stale._run_git("/repo", "status", "--porcelain")
    assert result.returncode != 0

    def raising_value_error(cmd, **kwargs):
        raise ValueError("embedded null byte")

    monkeypatch.setattr(subprocess, "run", raising_value_error)
    result = worktree_stale._run_git("/repo\x00bad", "status", "--porcelain")
    assert result.returncode != 0


def test_missing_git_binary_turns_into_value_error(tmp_path, monkeypatch):
    """With no git on PATH, report() raises ValueError, not OSError."""
    def raising(cmd, **kwargs):
        raise OSError("git is gone")

    monkeypatch.setattr(subprocess, "run", raising)
    with pytest.raises(ValueError):
        worktree_stale.report(tmp_path, now=NOW)


def test_unicode_paths_and_very_long_branch_are_preserved(tmp_path, monkeypatch):
    """Unicode path/branch text and a 2000-char branch survive unchanged."""
    path = "/repo/wt-üñïçødé-🚀"
    branch = "féature-üñïçødé-🚀-" + ("ü" * 2000)
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(_main(), _linked(path, branch)),
    )
    entry = _by_path(worktree_stale.report(tmp_path, now=NOW), path)
    assert entry["branch"] == branch
    assert entry["last_commit_epoch"] == OLD_EPOCH
    assert entry["stale"] is True


def test_windows_style_path_is_preserved_and_never_stale(tmp_path, monkeypatch):
    """A Windows-style path is reported verbatim; unreadable git -> not stale."""
    path = "C:\\Users\\test\\wt-old"
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(
            _main("/repo/main"), _linked(path, "old-branch")
        ).replace("\n", "\r\n"),
        epochs={path: None},
        statuses={path: None},
    )
    entry = _by_path(worktree_stale.report(tmp_path, now=NOW), path)
    assert entry["branch"] == "old-branch"
    assert entry["last_commit_epoch"] is None
    assert entry["age_days"] is None
    assert entry["dirty"] is True
    assert entry["stale"] is False


def test_garbage_huge_and_negative_commit_epochs_do_not_crash(tmp_path, monkeypatch):
    """Unparseable or absurd ``git log`` output yields an unreadable HEAD.

    Bug found: an epoch larger than int64 (e.g. 10**30) was accepted and
    then crashed the age arithmetic with OverflowError.
    """
    huge = "/repo/huge"
    big = "/repo/big"
    garbage = "/repo/garbage"
    negative = "/repo/negative"
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(
            _main(),
            _linked(huge, "huge"),
            _linked(big, "big"),
            _linked(garbage, "garbage"),
            _linked(negative, "negative"),
        ),
        epochs={huge: "9" * 5000, big: "9" * 30, garbage: "not-a-number",
                negative: "-1"},
    )
    entries = worktree_stale.report(tmp_path, now=NOW)
    for path in (huge, big, garbage):
        entry = _by_path(entries, path)
        assert entry["last_commit_epoch"] is None
        assert entry["age_days"] is None
        assert entry["dirty"] is True
        assert entry["stale"] is False
    assert _by_path(entries, negative)["last_commit_epoch"] == -1
    assert _by_path(entries, negative)["stale"] is True


def test_undecodable_porcelain_bytes_do_not_crash(tmp_path, monkeypatch):
    """Non-UTF-8 porcelain bytes are decoded lossily, not crashed on.

    Bug found: bytes stdout raised TypeError in the parser (mixing bytes
    lines with a str separator).
    """
    wt_path = "/repo/wt-\ufffd"
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=(
            b"worktree /repo/main\nHEAD x\nbranch refs/heads/main\n\n"
            b"worktree /repo/wt-\xff\nHEAD y\nbranch refs/heads/br\xff\n"
        ),
    )
    entry = _by_path(worktree_stale.report(tmp_path, now=NOW), wt_path)
    assert entry["branch"] == "br\ufffd"
    assert entry["last_commit_epoch"] == OLD_EPOCH
    assert entry["stale"] is True


def test_first_record_without_worktree_does_not_exclude_cwd(tmp_path, monkeypatch):
    """A first record with no path must not make the cwd look like main.

    Bug found: ``_resolved("")`` resolved to the current directory, so a
    legitimate linked worktree at the cwd was wrongly excluded as a
    duplicate of the main worktree.
    """
    monkeypatch.chdir(tmp_path)
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(["HEAD orphan-head"], _linked(str(tmp_path), "here")),
    )
    entries = worktree_stale.report(tmp_path, now=NOW)
    assert _by_path(entries, str(tmp_path))["stale"] is True


def test_age_limit_boundary_dirty_locked_and_future(tmp_path, monkeypatch):
    """Boundary ages: exactly at the limit is not stale; over it is.

    Also pins that a dirty or locked old worktree and a future-dated
    (negative age) worktree are never stale.
    """
    exact = "/repo/exact"
    over = "/repo/over"
    dirty = "/repo/dirty"
    locked = "/repo/locked"
    future = "/repo/future"
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(
            _main(),
            _linked(exact, "exact"),
            _linked(over, "over"),
            _linked(dirty, "dirty"),
            _linked(locked, "locked", "locked"),
            _linked(future, "future"),
        ),
        epochs={
            exact: NOW - 7 * DAY,
            over: NOW - 7 * DAY - 1,
            dirty: OLD_EPOCH,
            locked: OLD_EPOCH,
            future: NOW + DAY,
        },
        statuses={dirty: " M changed.txt\n"},
    )
    entries = {e["path"]: e for e in worktree_stale.report(tmp_path, now=NOW)}
    assert entries[exact]["age_days"] == 7.0
    assert entries[exact]["stale"] is False
    assert entries[over]["stale"] is True
    assert entries[dirty]["dirty"] is True and entries[dirty]["stale"] is False
    assert entries[locked]["locked"] is True and entries[locked]["stale"] is False
    assert entries[future]["age_days"] == -1.0
    assert entries[future]["stale"] is False


def test_unreadable_head_and_failed_status_are_never_stale(tmp_path, monkeypatch):
    """A failed ``git log`` poisons dirty; a failed ``git status`` is dirty."""
    gone = "/repo/gone"
    nostatus = "/repo/nostatus"
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(_main(), _linked(gone, "gone"),
                             _linked(nostatus, "nostatus")),
        epochs={gone: None},
        statuses={nostatus: None},
    )
    entries = {e["path"]: e for e in worktree_stale.report(tmp_path, now=NOW)}
    assert entries[gone]["last_commit_epoch"] is None
    assert entries[gone]["age_days"] is None
    assert entries[gone]["dirty"] is True
    assert entries[gone]["stale"] is False
    assert entries[nostatus]["last_commit_epoch"] == OLD_EPOCH
    assert entries[nostatus]["dirty"] is True
    assert entries[nostatus]["stale"] is False


def test_detached_and_reasonless_locked_flags_by_presence(tmp_path, monkeypatch):
    """Value-less porcelain flags (detached/locked) are key-presence tests."""
    detached = "/repo/detached"
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(
            _main(),
            _linked(detached, None, "detached", "locked storage"),
        ),
    )
    entry = _by_path(worktree_stale.report(tmp_path, now=NOW), detached)
    assert entry["branch"] is None
    assert entry["locked"] is True
    assert entry["stale"] is False


def test_worktree_list_failure_and_empty_listing_return_empty(tmp_path, monkeypatch):
    """A failing ``git worktree list`` and an empty one both report []."""
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(_main(), _linked("/repo/wt")),
        list_returncode=128,
    )
    assert worktree_stale.report(tmp_path, now=NOW) == []
    assert worktree_stale.candidates(tmp_path, now=NOW) == []

    for text in ("", "   \n\n", _porcelain(_main())):
        _install_fake_git(monkeypatch, tmp_path, porcelain=text)
        assert worktree_stale.report(tmp_path, now=NOW) == []


def test_unknown_epochs_sort_last_and_ties_break_by_path(tmp_path, monkeypatch):
    """Unknown HEAD times sort last; equal epochs order by path."""
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(
            _main(),
            _linked("/repo/aaa-unknown", "unknown"),
            _linked("/repo/zzz", "zzz"),
            _linked("/repo/aaa", "aaa"),
        ),
        epochs={"/repo/aaa-unknown": None},
    )
    paths = [e["path"] for e in worktree_stale.report(tmp_path, now=NOW)]
    assert paths == ["/repo/aaa", "/repo/zzz", "/repo/aaa-unknown"]


@pytest.mark.parametrize(
    "bad_now",
    ["not-a-number", [1], {"x": 1}, float("nan"), float("inf"),
     float("-inf"), True, object()],
)
def test_bad_now_values_raise_value_error(tmp_path, bad_now):
    """Wrong-type or non-finite ``now`` is ValueError naming ``now``.

    Bug found: lists/dicts raised TypeError, bools became 0/1, and
    nan/inf silently poisoned every age comparison.
    """
    with pytest.raises(ValueError, match="now"):
        worktree_stale.report(tmp_path, now=bad_now)


@pytest.mark.parametrize(
    "bad_limit",
    ["not-a-number", [7], {"x": 7}, float("nan"), float("inf"), False],
)
def test_bad_max_age_days_values_raise_value_error(tmp_path, bad_limit):
    """Wrong-type or non-finite ``max_age_days`` is ValueError.

    Bug found: same as ``now`` -- TypeError for containers, bool as 0/1,
    and nan/inf silently changing which worktrees count as stale.
    """
    with pytest.raises(ValueError, match="max_age_days"):
        worktree_stale.report(tmp_path, now=NOW, max_age_days=bad_limit)


def test_now_accepts_epoch_datetime_and_date(tmp_path, monkeypatch):
    """``now`` as epoch, aware datetime, or date all find the same stale wt."""
    _install_fake_git(
        monkeypatch, tmp_path,
        porcelain=_porcelain(_main(), _linked("/repo/wt", "wt")),
    )
    assert worktree_stale.report(tmp_path, now=NOW)[0]["stale"] is True
    aware = datetime(2025, 1, 1, tzinfo=timezone.utc)
    assert worktree_stale.report(tmp_path, now=aware)[0]["age_days"] == 30.0
    assert worktree_stale.report(tmp_path, now=date(2025, 1, 1))[0]["stale"] is True
