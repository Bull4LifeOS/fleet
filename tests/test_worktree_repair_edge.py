"""Edge cases for superleader.worktree_repair: messy, empty and hostile input.

There is no network in this module; its external calls are ``git`` via
subprocess and the filesystem. Both are faked here where a failure is
injected. Tests that found a bug say so in their docstring.

Several tests pin behaviour that differs between the local interpreter
and the 3.12 CI runner (notably: ``Path.exists``/``is_dir`` re-raise
OSError for over-long names on 3.12 instead of returning False), so
every assertion here avoids version- or platform-specific spellings:
paths from real git output are compared canonically, exact git error
text is never asserted, and failures are injected with fakes rather
than permissions or timing.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from superleader import worktree_repair


def _git(cwd, *args):
    """Run one git command in ``cwd``, asserting it succeeded."""
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "t")
    env.setdefault("GIT_AUTHOR_EMAIL", "t@t.invalid")
    env.setdefault("GIT_COMMITTER_NAME", "t")
    env.setdefault("GIT_COMMITTER_EMAIL", "t@t.invalid")
    env.setdefault("GIT_PAGER", "cat")
    result = subprocess.run(
        ["git", "-C", str(cwd), *args],
        capture_output=True, text=True, env=env,
    )
    assert result.returncode == 0, "git %s failed: %s" % (
        " ".join(args), result.stderr.strip(),
    )
    return result


def _make_repo(tmp_path, name="repo"):
    """Create a fresh repo on branch ``main`` with one committed file."""
    repo = tmp_path / name
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t@t.invalid")
    _git(repo, "config", "user.name", "t")
    (repo / "a.txt").write_text("hi\n")
    _git(repo, "add", "a.txt")
    _git(repo, "commit", "-q", "-m", "init")
    return repo


def _add_gone_worktree(tmp_path, repo, name, branch):
    """Add a worktree at ``tmp_path / name`` and delete its directory."""
    wt = tmp_path / name
    _git(repo, "worktree", "add", str(wt), "-b", branch)
    shutil.rmtree(wt)
    return wt


def _canon(path):
    """Canonical string for one path (git may resolve symlinked ancestors)."""
    return str(Path(path).resolve(strict=False))


def _contains(paths, path):
    """True when ``path`` names one of ``paths``, modulo git's spelling."""
    return _canon(path) in [_canon(p) for p in paths]


def _listed_worktrees(repo):
    """Canonical paths git currently lists as worktrees of ``repo``."""
    out = _git(repo, "worktree", "list", "--porcelain").stdout
    return [
        _canon(line[len("worktree "):])
        for line in out.splitlines()
        if line.startswith("worktree ")
    ]


def _entry(path, **flags):
    """One listing entry dict, with all flags defaulting to False."""
    entry = {"path": path, "bare": False, "locked": False, "prunable": False}
    entry.update(flags)
    return entry


def test_wrong_type_roots_raise_value_error_and_bytes_roots_work(tmp_path):
    """Bug found: None/int/list/dict/object roots raised TypeError instead
    of the documented ValueError, and bytes roots were rejected outright.
    Junk roots now raise ValueError; bytes roots decode like str roots."""
    repo = _make_repo(tmp_path)

    class BadStr:
        def __fspath__(self):
            raise RuntimeError("no fspath")

        def __str__(self):
            raise RuntimeError("no str")

    self_ref = {}
    self_ref["self"] = self_ref
    for bad in (None, 123, 4.5, True, [], {}, object(), BadStr(), self_ref):
        with pytest.raises(ValueError):
            worktree_repair.repair(bad)

    res = worktree_repair.repair(os.fsencode(str(repo)))
    assert res.dry_run is True
    assert _contains(res.kept, repo)


def test_empty_root_does_not_silently_repair_cwd(tmp_path, monkeypatch):
    """Bug found: repair("") became Path('.') and repaired whatever
    repository the cwd happened to be in, instead of failing."""
    repo = _make_repo(tmp_path)
    gone = _add_gone_worktree(tmp_path, repo, "wt-gone", "gone-branch")
    monkeypatch.chdir(repo)

    for bad in ("", b""):
        with pytest.raises(ValueError):
            worktree_repair.repair(bad)
    assert _contains(_listed_worktrees(repo), gone), (
        "the cwd repository must be left untouched"
    )


def test_falsy_junk_dry_run_never_prunes(tmp_path):
    """Bug found: dry_run=None/0/""/[] is falsy, so the run took the
    mutating path and actually pruned. Only an explicit False may
    prune; every other value is a dry run."""
    repo = _make_repo(tmp_path)
    gone = _add_gone_worktree(tmp_path, repo, "wt-gone", "gone-branch")

    for junk in (None, 0, 0.0, "", [], (), "false"):
        res = worktree_repair.repair(repo, dry_run=junk)
        assert res.dry_run is True, "dry_run=%r must be a dry run" % (junk,)
        assert res.pruned == []
        assert _contains(res.would_prune, gone)
        assert _contains(_listed_worktrees(repo), gone)

    # The one value that does apply still does.
    res = worktree_repair.repair(repo, dry_run=False)
    assert res.dry_run is False
    assert _contains(res.pruned, gone)
    assert not _contains(_listed_worktrees(repo), gone)


def test_missing_nullbyte_and_overlong_roots_raise_value_error(tmp_path):
    """Bug found: an over-long root raised OSError ENAMETOOLONG from
    Path.exists() on Python 3.12 (it returns False on newer Pythons),
    so repair crashed instead of raising the documented ValueError."""
    for bad in (
        tmp_path / "nope-é-😀",
        "bad\x00path",
        "x" * 100000,
        "y" * 5000,
        str(tmp_path / ("z" * 5000)),
    ):
        with pytest.raises(ValueError):
            worktree_repair.repair(bad)


@pytest.mark.skipif(os.name == "nt", reason="POSIX spelling assumption")
def test_windows_style_paths_do_not_crash(tmp_path, monkeypatch):
    """Windows-style paths are nonexistent relative names on POSIX:
    as a root they raise ValueError; as a listing entry they are
    reported missing, verbatim, rather than crashing the run."""
    repo = _make_repo(tmp_path)
    with pytest.raises(ValueError):
        worktree_repair.repair(r"C:\repo\wt")

    win_path = r"C:\repo\wt"
    monkeypatch.setattr(
        worktree_repair, "_list_worktrees",
        lambda root: [_entry(str(repo)), _entry(win_path)],
    )
    monkeypatch.setattr(
        worktree_repair, "_main_worktree_paths", lambda root: []
    )
    res = worktree_repair.repair(repo)
    assert res.missing == [win_path]
    assert res.kept == [str(repo)]


def test_unicode_space_and_long_worktree_names(tmp_path):
    """Pins genuine behaviour: unicode, spaces and long (but legal)
    worktree directory names survive listing, vanishing and repair."""
    repo = _make_repo(tmp_path, name="repo-é")
    gone = [
        _add_gone_worktree(tmp_path, repo, "wt-é-😀", "b-uni"),
        _add_gone_worktree(tmp_path, repo, "wt with space", "b-space"),
        _add_gone_worktree(tmp_path, repo, "w" * 180, "b-long"),
    ]

    res = worktree_repair.repair(repo)

    for wt in gone:
        assert _contains(res.missing, wt), wt
    assert _contains(res.kept, repo)


def test_nullbyte_long_and_empty_entry_paths_do_not_crash(tmp_path, monkeypatch):
    """Bug found: _resolved() let ValueError (null byte) escape and
    Path.is_dir() let OSError ENAMETOOLONG escape on Python 3.12,
    aborting the whole repair; an empty entry path became the cwd."""
    repo = _make_repo(tmp_path)
    null_path = "bad\x00gone"
    long_path = "x" * 5000
    monkeypatch.setattr(
        worktree_repair, "_list_worktrees", lambda root: [
            _entry(str(repo)),
            _entry(null_path),
            _entry(long_path),
            _entry(""),
        ],
    )
    monkeypatch.setattr(
        worktree_repair, "_main_worktree_paths", lambda root: []
    )

    res = worktree_repair.repair(repo)

    assert res.missing == [null_path, long_path]
    assert "" not in res.kept + res.missing + res.skipped + res.pruned


def test_junk_listing_entries_are_skipped_not_fatal(tmp_path, monkeypatch):
    """Bug found: an entry missing its flag keys raised KeyError and
    non-dict / None-path / int-path entries raised TypeError, losing
    the whole run; junk entries are now skipped individually."""
    repo = _make_repo(tmp_path)
    gone = str(tmp_path / "wt-junk-gone")
    monkeypatch.setattr(
        worktree_repair, "_list_worktrees", lambda root: [
            {"path": str(repo)},  # flag keys missing entirely
            "junk",
            None,
            42,
            {"path": None, "bare": False},
            {"path": 123},
            _entry(gone),
        ],
    )
    monkeypatch.setattr(
        worktree_repair, "_main_worktree_paths", lambda root: []
    )

    res = worktree_repair.repair(repo)

    assert res.kept == [str(repo)]
    assert res.missing == [gone]


def test_parse_porcelain_tolerates_bad_input():
    """Bug found: _parse_porcelain raised AttributeError for int/list
    input and TypeError for bytes; junk now yields [] and bytes decode,
    while ordinary, CRLF and empty-path records parse as before."""
    for junk in (None, "", "\n\n\n", 123, 4.5, [], object()):
        assert worktree_repair._parse_porcelain(junk) == []

    parsed = worktree_repair._parse_porcelain(
        b"worktree /tmp/x\nbare\n\n"
        b"worktree /tmp/y\nlocked why\nprunable gone\n"
    )
    assert parsed == [
        {"path": "/tmp/x", "bare": True, "locked": False, "prunable": False},
        {"path": "/tmp/y", "bare": False, "locked": True, "prunable": True},
    ]
    crlf = worktree_repair._parse_porcelain("worktree /tmp/x\r\nbare\r\n")
    assert crlf[0]["path"] == "/tmp/x" and crlf[0]["bare"] is True
    # An empty worktree path identifies nothing and is dropped.
    assert worktree_repair._parse_porcelain("worktree\n\n") == []


def test_subprocess_failures_are_tolerated(tmp_path, monkeypatch):
    """Bug found: _run_git caught only OSError, so a ValueError from
    subprocess (embedded null byte) or any other failure escaped,
    despite its "never raises" contract. Git failing every way now
    surfaces as the documented ValueError from repair()."""
    repo = _make_repo(tmp_path)

    def boom_oserror(*args, **kwargs):
        raise FileNotFoundError("git gone")

    def boom_value(*args, **kwargs):
        raise ValueError("embedded null byte")

    def boom_runtime(*args, **kwargs):
        raise RuntimeError("git exploded")

    for boom in (boom_oserror, boom_value, boom_runtime):
        monkeypatch.setattr(worktree_repair.subprocess, "run", boom)
        with pytest.raises(ValueError):
            worktree_repair.repair(repo)


def test_subprocess_none_bytes_and_missing_results_do_not_crash(
    tmp_path, monkeypatch
):
    """Bug found: a raced/faked git returning stdout=None crashed on
    .strip() with AttributeError. None output reads as empty, bytes
    output decodes, and a None result reads as "git could not run"."""
    repo = _make_repo(tmp_path)

    def fake_none(cmd, *args, **kwargs):
        return subprocess.CompletedProcess(cmd, 0, None, None)

    monkeypatch.setattr(worktree_repair.subprocess, "run", fake_none)
    res = worktree_repair.repair(repo)
    assert res.missing == [] and res.kept == [] and res.pruned == []
    assert res.root.endswith("repo")

    plain = tmp_path / "plainrepo"
    plain.mkdir()
    gone = tmp_path / "gone"

    def fake_bytes(cmd, *args, **kwargs):
        if "list" in cmd:
            out = "worktree %s\n\nworktree %s\nprunable gone\n" % (plain, gone)
        elif "--git-common-dir" in cmd:
            out = "%s\n" % (plain / ".git",)
        else:
            out = "%s\n" % (plain,)
        return subprocess.CompletedProcess(cmd, 0, os.fsencode(out), b"")

    monkeypatch.setattr(worktree_repair.subprocess, "run", fake_bytes)
    res = worktree_repair.repair(plain)
    assert res.kept == [str(plain)]
    assert res.missing == [str(gone)]

    monkeypatch.setattr(
        worktree_repair.subprocess, "run", lambda *a, **k: None
    )
    with pytest.raises(ValueError):
        worktree_repair.repair(plain)


def test_prune_failure_is_reported_and_candidate_not_claimed_pruned(
    tmp_path, monkeypatch
):
    """Injected prune failure (exit 1): the error is reported and the
    candidate is skipped, never claimed as pruned."""
    repo = _make_repo(tmp_path)
    gone = _add_gone_worktree(tmp_path, repo, "wt-gone", "gone-branch")
    real_run = subprocess.run

    def fake_run(cmd, *args, **kwargs):
        if "prune" in list(cmd):
            return subprocess.CompletedProcess(cmd, 1, "", "boom-prune")
        return real_run(cmd, *args, **kwargs)

    monkeypatch.setattr(worktree_repair.subprocess, "run", fake_run)
    res = worktree_repair.repair(repo, dry_run=False)

    assert res.errors == ["git worktree prune: boom-prune"]
    assert res.pruned == []
    assert _contains(res.missing, gone)
    assert _contains(res.skipped, gone)
    assert _contains(_listed_worktrees(repo), gone)


def test_relist_failure_after_prune_reports_error(tmp_path, monkeypatch):
    """If worktrees cannot be re-listed after the prune, the run says
    so and reports the candidate as skipped, not pruned."""
    repo = _make_repo(tmp_path)
    gone = _add_gone_worktree(tmp_path, repo, "wt-gone", "gone-branch")
    calls = {"n": 0}

    def fake_list(root):
        calls["n"] += 1
        if calls["n"] == 1:
            return [_entry(str(repo)), _entry(str(gone))]
        return None

    monkeypatch.setattr(worktree_repair, "_list_worktrees", fake_list)
    res = worktree_repair.repair(repo, dry_run=False)

    assert res.errors == ["cannot re-list worktrees after prune"]
    assert res.pruned == []
    assert _contains(res.skipped, gone)


def test_unreadable_workspace_scan_raises_value_error(tmp_path, monkeypatch):
    """Bug found: scanning a workspace raised OSError from iterdir()
    (permission or a raced deletion) instead of the documented
    ValueError saying no repository was found."""
    plain = tmp_path / "plain"
    plain.mkdir()

    def boom(self):
        raise PermissionError("no listing for you")

    monkeypatch.setattr(worktree_repair.Path, "iterdir", boom)
    with pytest.raises(ValueError):
        worktree_repair.repair(plain)


def test_root_spellings_path_dot_and_trailing_slash(tmp_path, monkeypatch):
    """Boundary spellings of the same repository all work: a Path
    object, "." from inside the repo, and a trailing slash."""
    repo = _make_repo(tmp_path)
    gone = _add_gone_worktree(tmp_path, repo, "wt-gone", "gone-branch")

    for root in (repo, str(repo) + "/", repo / "."):
        res = worktree_repair.repair(root)
        assert _contains(res.kept, repo)
        assert _contains(res.missing, gone)

    monkeypatch.chdir(repo)
    res = worktree_repair.repair(".")
    assert _contains(res.kept, repo)
    assert _contains(res.missing, gone)


def test_workspace_parent_with_junk_children(tmp_path):
    """A workspace holding the repo as an immediate child is found
    despite junk siblings: files, non-repo dirs and broken links."""
    workspace = tmp_path / "ws"
    workspace.mkdir()
    repo = _make_repo(workspace)
    (workspace / "file.txt").write_text("junk\n")
    (workspace / "déjà dir").mkdir()
    try:
        (workspace / "broken").symlink_to(workspace / "missing-target")
    except OSError:
        pass  # the broken link is a bonus; the rest still applies

    res = worktree_repair.repair(workspace)

    assert _contains(res.kept, repo)
    assert _canon(res.root) == _canon(workspace)
    assert res.missing == []


def test_file_root_raises_value_error(tmp_path):
    """Pins documented behaviour: root is a directory; a plain file
    inside a repository is not accepted as a repository root."""
    repo = _make_repo(tmp_path)
    with pytest.raises(ValueError):
        worktree_repair.repair(repo / "a.txt")


def test_broken_symlink_and_loop_roots_raise_value_error(tmp_path):
    """Boundary roots: a dangling symlink and a symlink loop do not
    exist as far as repair is concerned (ValueError, no hang/crash)."""
    dangling = tmp_path / "dangling"
    loop_a = tmp_path / "loop-a"
    loop_b = tmp_path / "loop-b"
    try:
        dangling.symlink_to(tmp_path / "missing-target")
        loop_a.symlink_to(loop_b)
        loop_b.symlink_to(loop_a)
    except OSError:
        pytest.skip("creating symbolic links is not permitted here")

    for bad in (dangling, loop_a):
        with pytest.raises(ValueError):
            worktree_repair.repair(bad)


def test_empty_listing_prunes_nothing_and_never_calls_prune(
    tmp_path, monkeypatch
):
    """Boundary: an empty worktree listing is a valid, empty result,
    and an applying run with no candidates never invokes prune."""
    repo = _make_repo(tmp_path)
    monkeypatch.setattr(
        worktree_repair, "_list_worktrees", lambda root: []
    )
    monkeypatch.setattr(
        worktree_repair, "_main_worktree_paths", lambda root: []
    )
    real_run = subprocess.run
    prune_calls = {"n": 0}

    def counting_run(cmd, *args, **kwargs):
        if "prune" in list(cmd):
            prune_calls["n"] += 1
        return real_run(cmd, *args, **kwargs)

    monkeypatch.setattr(worktree_repair.subprocess, "run", counting_run)
    res = worktree_repair.repair(repo, dry_run=False)

    assert res.to_dict() == {
        "missing": [],
        "would_prune": [],
        "pruned": [],
        "skipped": [],
        "kept": [],
        "errors": [],
        "dry_run": False,
        "root": res.root,
        "repo": res.repo,
    }
    assert prune_calls["n"] == 0, "no candidates means git prune never runs"


def test_result_defaults_are_independent_and_views_copy():
    """Boundary values of the result type: default lists are not
    shared between instances, to_dict() copies them, and mapping
    access follows dict conventions for missing keys."""
    first = worktree_repair.RepairResult()
    second = worktree_repair.RepairResult()
    first.missing.append("x")
    assert second.missing == []

    data = first.to_dict()
    data["missing"].append("y")
    assert first.missing == ["x"]
    assert first["missing"] == ["x"]
    assert first.get("missing") == ["x"]
    assert first.get("no-such-key") is None
    assert first.get("no-such-key", 42) == 42
    with pytest.raises(KeyError):
        first["no-such-key"]
