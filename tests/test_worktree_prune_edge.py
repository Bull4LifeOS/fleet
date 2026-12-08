"""Edge cases for superleader.worktree_prune under messy real input.

Every git call is faked: ``_run_git`` is replaced by an in-memory fake
(or, for the subprocess-level tests, ``subprocess.run`` itself is), so
no test touches the network, spends time in a real repository, or
sleeps. A hanging git is injected as a ``TimeoutExpired`` raise rather
than simulated with a real delay, which keeps the whole file fast and
unable to stall the suite. Tests that found a bug say so in their
docstring; the rest pin behaviour that was already correct.
"""

import shutil
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from superleader import worktree_prune as wp


def _completed(args, returncode=0, stdout="", stderr=""):
    """One fake completed git process."""
    return subprocess.CompletedProcess(list(args), returncode, stdout, stderr)


class _FakeGit:
    """Stand-in for ``wp._run_git`` dispatching on the git arguments.

    ``merge-base`` only reports an ancestor for branches in ``merged``
    against the exact main name ``"main"`` (so a test can observe that
    ``main_branch`` was normalised), ``status`` is dirty for paths in
    ``dirty`` and failing (unknown) for paths in ``status_fail``, and
    ``worktree remove`` really removes the directory tree so callers
    see the same filesystem effect git would have had.
    """

    def __init__(
        self,
        repo,
        wt=None,
        *,
        merged=("feat",),
        dirty=(),
        status_fail=(),
        porcelain=None,
        toplevel=True,
        remove_fails=False,
    ):
        self.repo = Path(repo)
        self.merged = set(merged)
        self.dirty = {str(p) for p in dirty}
        self.status_fail = {str(p) for p in status_fail}
        self.toplevel = toplevel
        self.remove_fails = remove_fails
        self.calls = []
        self.remove_calls = []
        if porcelain is None:
            wt_text = str(wt) if wt is not None else ""
            porcelain = (
                "worktree %s\nHEAD abc\nbranch refs/heads/feat\n\n" % wt_text
            ) if wt is not None else ""
        self.porcelain = porcelain

    def __call__(self, cwd, *args):
        self.calls.append((str(cwd), args))
        if args == ("rev-parse", "--show-toplevel"):
            if not Path(cwd).is_dir():
                return _completed(args, 128, "", "not a directory")
            if not self.toplevel:
                return _completed(args, 1, "", "not a repository")
            return _completed(args, 0, str(self.repo) + "\n")
        if args == ("worktree", "list", "--porcelain"):
            return _completed(args, 0, self.porcelain)
        if args and args[0] == "merge-base":
            branch, main = args[2], args[3]
            ok = branch in self.merged and main == "main"
            return _completed(args, 0 if ok else 1)
        if args and args[0] == "status":
            if str(cwd) in self.status_fail:
                return _completed(args, 128, "", "status failed")
            if str(cwd) in self.dirty:
                return _completed(args, 0, "?? dirty.txt\n")
            return _completed(args, 0, "")
        if args[:2] == ("worktree", "remove"):
            self.remove_calls.append(args[2])
            if self.remove_fails:
                return _completed(args, 1, "", "boom")
            target = Path(args[2])
            if target.is_dir() and not target.is_symlink():
                shutil.rmtree(target, ignore_errors=True)
            return _completed(args, 0)
        return _completed(args, 1, "", "unexpected git call")


def _make_wt(path):
    """Create one worktree-shaped directory with a marker file."""
    path.mkdir(parents=True)
    (path / "marker.txt").write_text("x\n", encoding="utf-8")
    return path


def _install(monkeypatch, tmp_path, **fake_kw):
    """Fake repo + one merged worktree, with row modules switched off.

    Returns ``(repo, wt, fake)``. Switching the optional row modules
    off makes the fake git the only authority, whatever has landed.
    """
    repo = tmp_path / "repo"
    repo.mkdir()
    wt = _make_wt(repo / "wt")
    fake = _FakeGit(repo, wt, **fake_kw)
    monkeypatch.setattr(wp, "_run_git", fake)
    monkeypatch.setattr(wp, "_worktree", None)
    monkeypatch.setattr(wp, "_worktree_clean", None)
    monkeypatch.setattr(wp, "_clean", None)
    return repo, wt, fake


def _entries(monkeypatch, entries):
    """Make the (fake) listing source return ``entries`` verbatim."""
    monkeypatch.setattr(wp, "_list_worktrees", lambda root: entries)


def _plain_workspace(tmp_path):
    """A plain directory tree holding no repository anywhere."""
    ws = tmp_path / "ws"
    ws.mkdir()
    (ws / "child").mkdir()
    return ws


def test_wrong_type_roots_raise_valueerror():
    """Bug found: None/int/list roots leaked TypeError (and a hostile
    ``__fspath__`` leaked its own RuntimeError) instead of the
    documented ValueError."""

    class _BadFspath:
        def __fspath__(self):
            raise RuntimeError("boom")

    class _IntFspath:
        def __fspath__(self):
            return 42

    for bad in (None, 123, 4.5, ["x"], {"x": 1}, b"/tmp", _BadFspath(), _IntFspath()):
        with pytest.raises(ValueError):
            wp.prune(bad)


def test_empty_root_raises_instead_of_using_cwd(monkeypatch, tmp_path):
    """Bug found: ``prune("")`` silently meant the current directory,
    so a stray empty value could prune whatever repo the caller
    happened to stand in."""
    monkeypatch.chdir(tmp_path)
    for bad in ("", "   "):
        with pytest.raises(ValueError):
            wp.prune(bad)


def test_missing_nul_long_and_unicode_roots_raise_valueerror(tmp_path):
    """Bug found: nonexistent roots -- unicode, NUL-bearing or far
    beyond any path-length limit -- must be a clean ValueError, but on
    Python < 3.13 (the test runner's 3.12) ``Path.exists()`` only
    suppresses ENOENT/ENOTDIR, so the very long root raised OSError
    ENAMETOOLONG out of ``_find_repo`` instead."""
    for bad in (
        str(tmp_path / "missing-🚀-répo"),
        "/tmp/\x00nope",
        "x" * 5000,
    ):
        with pytest.raises(ValueError):
            wp.prune(bad)


def test_windows_style_roots_raise_valueerror():
    """Pins current behaviour: Windows-spelled paths that do not exist
    here are a clean ValueError, never a crash or a network lookup."""
    for bad in (r"C:\nope\repo", "C:/nope/repo"):
        with pytest.raises(ValueError):
            wp.prune(bad)


def test_file_root_raises_valueerror(monkeypatch, tmp_path):
    """Pins current behaviour: a regular file, even inside a repo, is
    not a usable root directory and raises ValueError."""
    repo, _wt, fake = _install(monkeypatch, tmp_path)
    a_file = repo / "a.txt"
    a_file.write_text("x\n", encoding="utf-8")
    with pytest.raises(ValueError):
        wp.prune(a_file)
    assert fake.remove_calls == []


def test_symlink_loop_root_raises_valueerror(tmp_path):
    """Pins current behaviour: a root that loops through itself does
    not exist as far as stat is concerned, so ValueError (no hang in
    resolve)."""
    loop = tmp_path / "loop"
    try:
        loop.symlink_to(loop, target_is_directory=True)
    except OSError:
        pytest.skip("creating a symbolic link is not permitted here")
    with pytest.raises(ValueError):
        wp.prune(loop)


@pytest.mark.parametrize(
    "bad",
    [
        None,
        123,
        4.5,
        b"main",
        "",
        "   ",
        "-main",
        "--upload-pack=x",
        "my main",
        "a..b",
        "ma\x00in",
    ],
)
def test_bad_main_branch_values_raise_valueerror(monkeypatch, tmp_path, bad):
    """Bug found: a None/int ``main_branch`` crashed with
    AttributeError on ``.startswith`` deep in the merge check, and an
    empty or dash-led one was handed to git as an argv word."""
    repo, _wt, fake = _install(monkeypatch, tmp_path)
    with pytest.raises(ValueError):
        wp.prune(repo, main_branch=bad)
    assert fake.calls == [], "validation must happen before any git call"


def test_main_branch_whitespace_is_normalised(monkeypatch, tmp_path):
    """Bug found: ``main_branch="  main  "`` was stored and compared
    verbatim, so it never matched a real branch name."""
    repo, wt, _fake = _install(monkeypatch, tmp_path)
    res = wp.prune(repo, main_branch="  main  ")
    assert res.main_branch == "main"
    assert res.removed == [str(wt)]
    assert not wt.exists()


def test_main_branch_ref_prefix_is_normalised(monkeypatch, tmp_path):
    """Bug found: ``main_branch="refs/heads/main"`` never compared
    equal to the short branch name "main", leaving a worktree on the
    main branch to the mercy of the merge-base check alone."""
    repo, wt, fake = _install(monkeypatch, tmp_path)
    _entries(monkeypatch, [{"path": str(wt), "branch": "main"}])
    res = wp.prune(repo, main_branch="refs/heads/main")
    assert res.main_branch == "main"
    assert res.removed == []
    assert res.kept == [str(wt)]
    assert fake.remove_calls == []


def test_subprocess_timeout_is_not_fatal(monkeypatch, tmp_path):
    """Bug found: a git call that timed out raised TimeoutExpired out
    of ``_run_git`` (whose docstring promises it never raises) and
    killed the prune; with no timeout at all a hung git blocks
    forever. The hang is faked, never slept through."""
    ws = _plain_workspace(tmp_path)
    seen = {}

    def fake_run(*args, **kwargs):
        seen.update(kwargs)
        raise subprocess.TimeoutExpired(cmd="git", timeout=kwargs.get("timeout"))

    monkeypatch.setattr(wp.subprocess, "run", fake_run)
    with pytest.raises(ValueError):
        wp.prune(ws)
    assert seen.get("timeout"), "git calls must carry a timeout"
    assert seen.get("stdin") == subprocess.DEVNULL
    assert seen.get("env", {}).get("GIT_TERMINAL_PROMPT") == "0"


def test_subprocess_oserror_and_valueerror_are_not_fatal(monkeypatch, tmp_path):
    """Bug found: OSError was handled (git missing) but a ValueError
    from subprocess -- embedded NUL in an argument -- escaped and
    killed the prune."""
    ws = _plain_workspace(tmp_path)

    def raise_oserror(*args, **kwargs):
        raise OSError("git not on PATH")

    def raise_valueerror(*args, **kwargs):
        raise ValueError("embedded null byte")

    for fake_run in (raise_oserror, raise_valueerror):
        monkeypatch.setattr(wp.subprocess, "run", fake_run)
        with pytest.raises(ValueError):
            wp.prune(ws)


def test_subprocess_none_stdout_is_not_fatal(monkeypatch, tmp_path):
    """Bug found: a completed process with ``stdout=None`` crashed
    ``_git_toplevel``/``_is_dirty`` with AttributeError on ``.strip()``."""
    ws = _plain_workspace(tmp_path)

    def fake_run(*args, **kwargs):
        cmd = args[0] if args else []
        return subprocess.CompletedProcess(cmd, 0, None, None)

    monkeypatch.setattr(wp.subprocess, "run", fake_run)
    with pytest.raises(ValueError):
        wp.prune(ws)


def test_subprocess_bytes_stdout_is_decoded(monkeypatch, tmp_path):
    """Bug found: bytes stdout (a subprocess double that forgot
    ``text=True``) crashed the porcelain parser with TypeError."""
    repo = tmp_path / "repo"
    repo.mkdir()
    wt = _make_wt(repo / "wt")
    fake = _FakeGit(repo, wt)
    monkeypatch.setattr(wp, "_worktree", None)
    monkeypatch.setattr(wp, "_worktree_clean", None)
    monkeypatch.setattr(wp, "_clean", None)

    def fake_run(cmd, *args, **kwargs):
        res = fake(cmd[2], *cmd[3:])
        return subprocess.CompletedProcess(
            cmd,
            res.returncode,
            (res.stdout or "").encode("utf-8"),
            (res.stderr or "").encode("utf-8"),
        )

    monkeypatch.setattr(wp.subprocess, "run", fake_run)
    res = wp.prune(repo)
    assert res.removed == [str(wt)]
    assert not wt.exists()


def test_unreadable_workspace_raises_valueerror(monkeypatch, tmp_path):
    """Bug found: a workspace directory whose listing raises
    PermissionError crashed ``_find_repo`` instead of reporting that
    no repository was found below it."""
    _repo, _wt, _fake = _install(monkeypatch, tmp_path, toplevel=False)
    ws = tmp_path / "ws"
    ws.mkdir()
    (ws / "child").mkdir()

    def boom(self):
        raise PermissionError("denied")

    monkeypatch.setattr(Path, "iterdir", boom)
    with pytest.raises(ValueError):
        wp.prune(ws)


def test_nul_worktree_entry_is_skipped_not_fatal(monkeypatch, tmp_path):
    """Bug found: a worktree path containing a NUL raised ValueError
    from ``Path.resolve`` (``_is_safe_worktree`` only caught OSError
    and RuntimeError) and aborted the whole prune."""
    repo, wt, fake = _install(monkeypatch, tmp_path)
    nul_path = str(wt) + "\x00x"
    _entries(
        monkeypatch,
        [
            {"path": nul_path, "branch": "feat"},
            {"path": str(wt), "branch": "feat"},
        ],
    )
    res = wp.prune(repo)
    assert res.skipped == [nul_path]
    assert res.removed == [str(wt)]
    assert fake.remove_calls == [str(wt)]


def test_empty_and_unusable_entries_are_ignored(monkeypatch, tmp_path):
    """Bug found: an empty-string/``Path("")`` listing record became
    the path "." (the current directory), and records spelled with a
    ``worktree`` key or not normalised at all crashed the loop with
    TypeError/KeyError."""
    repo, wt, fake = _install(monkeypatch, tmp_path)
    _entries(
        monkeypatch,
        [
            "",
            Path(""),
            None,
            42,
            {"path": "", "branch": "feat"},
            {"worktree": str(wt), "branch": "feat"},
        ],
    )
    res = wp.prune(repo)
    assert res.removed == [str(wt)]
    assert "." not in res.removed + res.kept + res.skipped
    assert fake.remove_calls == [str(wt)]


@pytest.mark.parametrize(
    "bad",
    [
        pytest.param("abc", id="string"),
        pytest.param({"path": "x"}, id="dict"),
        pytest.param(b"abc", id="bytes"),
    ],
)
def test_row1_bad_listing_shape_falls_back_to_git(monkeypatch, tmp_path, bad):
    """Bug found: a row-1 listing returning a string/dict was iterated
    character-by-character/key-by-key into bogus one-letter paths
    instead of falling back to listing through git itself."""
    repo, wt, _fake = _install(monkeypatch, tmp_path)
    monkeypatch.setattr(
        wp, "_worktree", SimpleNamespace(list_worktrees=lambda root: bad)
    )
    res = wp.prune(repo)
    assert res.removed == [str(wt)]
    assert not wt.exists()


def test_row1_listing_failure_falls_back_to_git(monkeypatch, tmp_path):
    """Pins current behaviour: row 1 raising falls back to git's own
    porcelain listing and pruning still works."""
    repo, wt, _fake = _install(monkeypatch, tmp_path)

    def boom(root):
        raise RuntimeError("boom")

    monkeypatch.setattr(wp, "_worktree", SimpleNamespace(list_worktrees=boom))
    res = wp.prune(repo)
    assert res.removed == [str(wt)]
    assert not wt.exists()


def test_unicode_worktree_and_branch_are_removed(monkeypatch, tmp_path):
    """Pins current behaviour: unicode worktree paths and branch names
    flow through listing, guards and removal untouched."""
    repo, _wt, fake = _install(monkeypatch, tmp_path, merged=("feat-🚀",))
    wt2 = _make_wt(repo / "wt-🚀-répo")
    _entries(monkeypatch, [{"path": str(wt2), "branch": "feat-🚀"}])
    res = wp.prune(repo)
    assert res.removed == [str(wt2)]
    assert not wt2.exists()
    assert fake.remove_calls == [str(wt2)]


def test_very_long_worktree_path_is_skipped(monkeypatch, tmp_path):
    """Bug found: a path component far beyond filesystem limits is
    skipped (it cannot exist) and later entries still run, but on
    Python < 3.13 (the runner's 3.12) ``Path.is_symlink()`` raised
    OSError ENAMETOOLONG out of the prune loop and aborted the run."""
    repo, wt, fake = _install(monkeypatch, tmp_path)
    long_path = str(repo / ("x" * 5000))
    _entries(
        monkeypatch,
        [
            {"path": long_path, "branch": "feat"},
            {"path": str(wt), "branch": "feat"},
        ],
    )
    res = wp.prune(repo)
    assert res.skipped == [long_path]
    assert res.removed == [str(wt)]
    assert fake.remove_calls == [str(wt)]


def test_windows_style_worktree_entry_is_skipped(monkeypatch, tmp_path):
    """Pins current behaviour: a Windows-spelled worktree path that
    resolves outside the roots (or nowhere) is skipped, never removed."""
    repo, wt, fake = _install(monkeypatch, tmp_path)
    windows_path = r"C:\Users\x\wt"
    _entries(
        monkeypatch,
        [
            {"path": windows_path, "branch": "feat"},
            {"path": str(wt), "branch": "feat"},
        ],
    )
    res = wp.prune(repo)
    assert res.skipped == [windows_path]
    assert res.removed == [str(wt)]
    assert fake.remove_calls == [str(wt)]


def test_duplicate_worktree_entries_remove_once(monkeypatch, tmp_path):
    """Pins current behaviour: the same worktree listed twice is
    removed once; the second sighting finds nothing left and skips."""
    repo, wt, fake = _install(monkeypatch, tmp_path)
    entry = {"path": str(wt), "branch": "feat"}
    _entries(monkeypatch, [dict(entry), dict(entry)])
    res = wp.prune(repo)
    assert res.removed == [str(wt)]
    assert res.skipped == [str(wt)]
    assert fake.remove_calls == [str(wt)]


def test_unknown_status_counts_as_dirty(monkeypatch, tmp_path):
    """Pins current behaviour: when git status itself fails the
    worktree is kept -- unknown is treated as dirty, never removed."""
    repo, wt, fake = _install(monkeypatch, tmp_path, status_fail=())
    # Re-point the fake's failure at this worktree.
    fake.status_fail = {str(wt)}
    res = wp.prune(repo)
    assert res.kept == [str(wt)]
    assert res.removed == []
    assert fake.remove_calls == []
    assert wt.exists()


def test_cleanup_guard_ok_false_keeps_merged(monkeypatch, tmp_path):
    """Pins current behaviour: row 2's verdict is consulted dry-run
    only, and a not-ok verdict keeps a merged worktree."""
    repo, wt, fake = _install(monkeypatch, tmp_path)
    monkeypatch.setattr(
        wp,
        "_worktree_clean",
        SimpleNamespace(
            cleanup=lambda *a, **k: SimpleNamespace(results=[{"ok": False}])
        ),
    )
    res = wp.prune(repo)
    assert res.kept == [str(wt)]
    assert fake.remove_calls == []
    assert wt.exists()


def test_cleanup_guard_failure_falls_back_to_porcelain(monkeypatch, tmp_path):
    """Pins current behaviour: row 2 raising is a consultation
    failure, so the porcelain clean check alone decides (and a clean
    worktree is still pruned)."""
    repo, wt, _fake = _install(monkeypatch, tmp_path)

    def boom(*a, **k):
        raise RuntimeError("boom")

    monkeypatch.setattr(wp, "_worktree_clean", SimpleNamespace(cleanup=boom))
    res = wp.prune(repo)
    assert res.removed == [str(wt)]


def test_clean_verdict_failure_falls_back_to_porcelain(monkeypatch, tmp_path):
    """Pins current behaviour: ``clean.verdict`` raising does not
    block a worktree whose porcelain status is empty."""
    repo, wt, _fake = _install(monkeypatch, tmp_path)

    def boom(*a, **k):
        raise RuntimeError("boom")

    monkeypatch.setattr(wp, "_clean", SimpleNamespace(verdict=boom))
    res = wp.prune(repo)
    assert res.removed == [str(wt)]


def test_git_remove_failure_is_reported_not_fatal(monkeypatch, tmp_path):
    """Pins current behaviour: a failing ``git worktree remove`` lands
    in ``errors`` (with git's message) and the worktree is kept."""
    repo, wt, _fake = _install(monkeypatch, tmp_path, remove_fails=True)
    res = wp.prune(repo)
    assert res.removed == []
    assert res.kept == [str(wt)]
    assert res.errors == ["%s: boom" % (wt,)]
    assert wt.exists()


def test_bare_detached_and_locked_entries(monkeypatch, tmp_path):
    """Pins current behaviour at the boundaries: bare entries are
    skipped, detached and locked ones are kept, none is removed."""
    repo, _wt, fake = _install(monkeypatch, tmp_path)
    bare = _make_wt(repo / "wt-bare")
    detached = _make_wt(repo / "wt-detached")
    locked = _make_wt(repo / "wt-locked")
    _entries(
        monkeypatch,
        [
            {"path": str(bare), "bare": True},
            {"path": str(detached), "detached": True},
            {"path": str(locked), "branch": "feat", "locked": True},
        ],
    )
    res = wp.prune(repo)
    assert res.skipped == [str(bare)]
    assert res.kept == [str(detached), str(locked)]
    assert res.removed == []
    assert fake.remove_calls == []


def test_dry_run_reports_without_any_remove_call(monkeypatch, tmp_path):
    """Pins current behaviour: ``dry_run=True`` reports the merged
    worktree in ``removed`` without calling git remove at all."""
    repo, wt, fake = _install(monkeypatch, tmp_path)
    res = wp.prune(repo, dry_run=True)
    assert res.dry_run is True
    assert res.removed == [str(wt)]
    assert fake.remove_calls == []
    assert wt.exists()


def test_empty_listing_returns_empty_result_fields(monkeypatch, tmp_path):
    """Pins current behaviour: no worktrees at all is an empty result
    that still names the root, repo and main branch it was given."""
    repo, _wt, _fake = _install(monkeypatch, tmp_path)
    _entries(monkeypatch, [])
    res = wp.prune(repo, dry_run=True)
    assert res.to_dict() == {
        "removed": [],
        "kept": [],
        "skipped": [],
        "errors": [],
        "dry_run": True,
        "root": str(repo),
        "repo": str(repo),
        "main_branch": "main",
    }


def test_prune_result_defaults_are_independent_and_copied():
    """Pins current behaviour: default lists are per-instance (no
    shared mutable default) and ``to_dict`` hands out copies."""
    first = wp.PruneResult()
    second = wp.PruneResult()
    first.removed.append("x")
    assert second.removed == []
    assert first.pruned == ["x"]
    view = first.to_dict()
    view["removed"].append("y")
    assert first.removed == ["x"]
    assert view["main_branch"] == "main"
    assert view["dry_run"] is False


def test_public_aliases_are_the_same_function():
    """Pins current behaviour: the natural-alias names are ``prune``."""
    assert wp.prune_merged_worktrees is wp.prune
    assert wp.prune_merged is wp.prune
