"""Tests for superleader.branch_prune: merged row branches go, the rest stay.

Every git call in the setup asserts its own success, so a failure names the
command that failed instead of surfacing later as a confusing error at an
assertion line. Tests that need to watch what git is asked to do (the ref
listing, the checked-out records, a refused delete) fake ``_run_git`` with an
in-memory git; those run in-process and never touch the network.
"""

import os
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from superleader import branch_prune


def _git(cwd, *args):
    """Run one git command in ``cwd``, asserting it succeeded."""
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "t")
    env.setdefault("GIT_AUTHOR_EMAIL", "t\u0040t.invalid")
    env.setdefault("GIT_COMMITTER_NAME", "t")
    env.setdefault("GIT_COMMITTER_EMAIL", "t\u0040t.invalid")
    env.setdefault("GIT_PAGER", "cat")
    result = subprocess.run(
        ["git", "-C", str(cwd), *args],
        capture_output=True, text=True, env=env,
    )
    assert result.returncode == 0, "git %s failed: %s" % (
        " ".join(args), result.stderr.strip(),
    )
    return result


def _make_repo(tmp_path, name="repo", branch="main"):
    """Create a fresh repo on ``branch`` with one committed file."""
    repo = tmp_path / name
    repo.mkdir()
    _git(repo, "init", "-q", "-b", branch)
    _git(repo, "config", "user.email", "t\u0040t.invalid")
    _git(repo, "config", "user.name", "t")
    (repo / "a.txt").write_text("hi\n")
    _git(repo, "add", "a.txt")
    _git(repo, "commit", "-q", "-m", "init")
    return repo


def _add_branch_with_commit(repo, branch):
    """Create ``branch`` at main with one commit of its own, then park it."""
    worktree = repo / ("wt-" + branch.replace("/", "-"))
    _git(repo, "branch", branch)
    _git(repo, "worktree", "add", str(worktree), branch)
    (worktree / "b.txt").write_text(branch + "\n")
    _git(worktree, "add", "b.txt")
    _git(worktree, "commit", "-q", "-m", "feat " + branch)
    _git(repo, "worktree", "remove", str(worktree))
    return branch


def _merged_branch(repo, branch):
    """``branch`` at main plus one commit, merged back into main."""
    _add_branch_with_commit(repo, branch)
    _git(repo, "merge", "-q", "--no-ff", "-m", "merge " + branch, branch)
    return branch


def _branch_ref_exists(repo, branch):
    """True when ``refs/heads/<branch>`` still resolves in ``repo``.

    Run without :func:`_git`'s success assertion: the whole point is to
    see git fail once the branch is gone.
    """
    env = dict(os.environ)
    env.setdefault("GIT_PAGER", "cat")
    result = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "--verify", "--quiet",
         "refs/heads/" + branch],
        capture_output=True, text=True, check=False, env=env,
    )
    return result.returncode == 0


def _reported_root(repo):
    """The root string a prune run reports: absolute, links left as spelled.

    The module reports the root the caller gave, made absolute without
    resolving links -- the form ``worktree_prune`` uses -- so a symlinked
    temporary ancestor does not change the reported value.
    """
    return str(Path(repo).expanduser().absolute())


def _branches(repo):
    """Short names of the local branches git currently lists."""
    out = _git(repo, "for-each-ref", "--format=%(refname:short)", "refs/heads")
    return [line.strip() for line in out.stdout.splitlines() if line.strip()]


def test_merged_row_branch_deleted_unmerged_and_main_kept(tmp_path):
    repo = _make_repo(tmp_path)
    _merged_branch(repo, "burst/row-1")
    _add_branch_with_commit(repo, "burst/row-2")

    res = branch_prune.prune(repo)

    assert not _branch_ref_exists(repo, "burst/row-1"), "merged branch must go"
    assert res.deleted == ["burst/row-1"]
    assert _branch_ref_exists(repo, "burst/row-2"), "unmerged branch must stay"
    assert _branch_ref_exists(repo, "main"), "the main branch must stay"
    assert sorted(res.kept) == ["burst/row-2", "main"]
    assert res.errors == []


def test_merged_branch_checked_out_in_worktree_kept(tmp_path):
    repo = _make_repo(tmp_path)
    worktree = repo / "wt-live"
    _git(repo, "branch", "burst/row-3")
    _git(repo, "worktree", "add", str(worktree), "burst/row-3")
    (worktree / "b.txt").write_text("burst/row-3\n")
    _git(worktree, "add", "b.txt")
    _git(worktree, "commit", "-q", "-m", "feat burst/row-3")
    _git(repo, "merge", "-q", "--no-ff", "-m", "merge", "burst/row-3")
    assert _branch_ref_exists(repo, "burst/row-3")

    res = branch_prune.prune(repo)

    assert worktree.exists(), "the worktree of a checked-out branch is untouched"
    assert _branch_ref_exists(repo, "burst/row-3")
    assert "burst/row-3" in res.kept
    assert "burst/row-3" not in res.deleted
    assert res.errors == [], "a checked-out branch is never even offered to -d"


def test_dry_run_reports_merged_branch_without_deleting(tmp_path):
    repo = _make_repo(tmp_path)
    _merged_branch(repo, "burst/row-4")

    res = branch_prune.prune(repo, dry_run=True)

    assert res.dry_run is True
    assert res.deleted == ["burst/row-4"]
    assert _branch_ref_exists(repo, "burst/row-4"), "dry run deletes nothing"
    assert res.kept == ["main"]


def test_dry_run_keeps_result_fields(tmp_path):
    repo = _make_repo(tmp_path)

    res = branch_prune.prune(repo, "main", dry_run=True)

    assert res.dry_run is True
    assert res.main_branch == "main"
    assert Path(res.root).resolve() == repo.resolve()
    assert res.deleted == [] and res.kept == ["main"] and res.skipped == []
    assert res.errors == []


def test_main_branch_name_is_respected(tmp_path):
    repo = _make_repo(tmp_path, branch="trunk")
    _merged_branch(repo, "burst/row-5")

    res = branch_prune.prune(repo, "trunk")

    assert res.main_branch == "trunk"
    assert res.deleted == ["burst/row-5"]
    assert _branch_ref_exists(repo, "trunk")
    assert not _branch_ref_exists(repo, "burst/row-5")


def test_completely_merged_main_branch_not_deleted(tmp_path):
    repo = _make_repo(tmp_path)

    res = branch_prune.prune(repo)

    assert res.deleted == [], "main is trivially its own ancestor"
    assert res.kept == ["main"]
    assert res.errors == [], "no delete is even attempted on the main branch"
    assert _branches(repo) == ["main"]


def test_not_a_repository_raises(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()

    with pytest.raises(ValueError):
        branch_prune.prune(empty)


def test_as_text_normalises_git_output():
    assert branch_prune._as_text(None) == ""
    assert branch_prune._as_text(b"refs/heads/x\n") == "refs/heads/x\n"
    assert branch_prune._as_text("text") == "text"
    assert branch_prune._as_text(7) == "7"


def test_git_toplevel_names_the_repo_and_none(tmp_path):
    repo = _make_repo(tmp_path)
    empty = tmp_path / "empty"
    empty.mkdir()

    assert Path(branch_prune._git_toplevel(repo)).resolve() == repo.resolve()
    assert branch_prune._git_toplevel(empty) is None


def test_short_branch_and_main_branch_normalisation():
    assert branch_prune._short_branch("refs/heads/burst/row-1") == "burst/row-1"
    assert branch_prune._short_branch("burst/row-1") == "burst/row-1"
    assert branch_prune._short_branch("refs/heads/") is None
    assert branch_prune._short_branch(None) is None
    assert branch_prune._validate_main_branch(" refs/heads/main ") == "main"
    assert branch_prune._validate_main_branch("main") == "main"


def test_record_branch_reads_records_of_both_shapes():
    assert branch_prune._record_branch({"branch": "refs/heads/x"}) == "x"
    assert branch_prune._record_branch({"branch": "x"}) == "x"
    assert branch_prune._record_branch(SimpleNamespace(branch="refs/heads/y")) == "y"
    assert branch_prune._record_branch({"detached": True}) is None
    assert branch_prune._record_branch("refs/heads/z") is None


def test_list_branches_names_the_local_refs(tmp_path):
    repo = _make_repo(tmp_path)
    _git(repo, "branch", "burst/row-19")

    error, names = branch_prune._list_branches(repo)

    assert error is None
    assert sorted(names) == ["burst/row-19", "main"]


def test_is_ancestor_names_the_reachable_branches(tmp_path):
    repo = _make_repo(tmp_path)
    _merged_branch(repo, "burst/row-20")
    _add_branch_with_commit(repo, "burst/row-21")

    assert branch_prune._is_ancestor(repo, "burst/row-20", "main") is True
    assert branch_prune._is_ancestor(repo, "burst/row-21", "main") is False
    assert branch_prune._is_ancestor(repo, "-dashy", "main") is False
    assert branch_prune._is_ancestor(repo, "main", "-dashy") is False


def test_checked_out_branches_names_the_live_worktree(tmp_path):
    repo = _make_repo(tmp_path)

    assert branch_prune._checked_out_branches(repo) == {"main"}


def test_find_repo_reports_the_toplevel_from_a_subdirectory(tmp_path):
    repo = _make_repo(tmp_path)
    sub = repo / "sub"
    sub.mkdir()

    given, toplevel = branch_prune._find_repo(sub)

    assert given == sub
    assert Path(toplevel).resolve() == repo.resolve()


def test_safe_path_predicates_never_raise(tmp_path):
    repo = _make_repo(tmp_path)
    missing = tmp_path / "nope" / "deep"
    try:
        link = tmp_path / "link"
        link.symlink_to(repo, target_is_directory=True)
    except OSError:
        pytest.skip("creating a symbolic link is not permitted here")

    assert branch_prune._safe_exists(repo) is True
    assert branch_prune._safe_exists(missing) is False
    assert branch_prune._safe_is_dir(repo) is True
    assert branch_prune._safe_is_dir(missing) is False
    assert branch_prune._safe_is_symlink(link) is True
    assert branch_prune._safe_is_symlink(repo) is False
    assert branch_prune._safe_is_symlink(missing) is False


def test_workspace_dir_holding_the_repo_is_pruned(tmp_path):
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    repo = _make_repo(workspace, "repo")
    _merged_branch(repo, "burst/row-6b")

    res = branch_prune.prune(workspace)

    assert res.deleted == ["burst/row-6b"]
    assert not _branch_ref_exists(repo, "burst/row-6b")


def test_linked_directory_is_not_followed_to_find_the_repo(tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    repo = _make_repo(outside, "repo")
    _merged_branch(repo, "burst/row-6c")
    workspace = tmp_path / "ws"
    workspace.mkdir()
    try:
        (workspace / "link").symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip("creating a symbolic link is not permitted here")

    with pytest.raises(ValueError):
        branch_prune.prune(workspace)

    assert _branch_ref_exists(repo, "burst/row-6c")


def test_run_git_never_raises_and_returns_text(tmp_path):
    repo = _make_repo(tmp_path)

    ok = branch_prune._run_git(repo, "rev-parse", "--show-toplevel")
    bad = branch_prune._run_git(repo, "definitely-not-a-git-command")

    assert ok.returncode == 0
    assert isinstance(ok.stdout, str) and ok.stdout.strip()
    assert bad.returncode != 0
    assert isinstance(bad.stderr, str) and bad.stderr.strip()


def test_git_env_never_pages_or_prompts(monkeypatch):
    for name in ("GIT_PAGER", "PAGER", "GIT_TERMINAL_PROMPT"):
        monkeypatch.delenv(name, raising=False)

    env = branch_prune._git_env()

    assert env["GIT_PAGER"] == "cat"
    assert env["PAGER"] == "cat"
    assert env["GIT_TERMINAL_PROMPT"] == "0"


def test_missing_root_raises(tmp_path):
    with pytest.raises(ValueError):
        branch_prune.prune(tmp_path / "does-not-exist")


def test_to_dict_reports_every_field(tmp_path):
    repo = _make_repo(tmp_path)
    _merged_branch(repo, "burst/row-6")

    data = branch_prune.prune(repo, dry_run=True).to_dict()

    assert data == {
        "deleted": ["burst/row-6"],
        "kept": ["main"],
        "skipped": [],
        "errors": [],
        "dry_run": True,
        "root": _reported_root(repo),
        "main_branch": "main",
    }


def test_to_dict_copies_are_not_shared_with_result(tmp_path):
    repo = _make_repo(tmp_path)
    res = branch_prune.prune(repo)

    data = res.to_dict()
    data["deleted"].append("boom")
    data["main_branch"] = "changed"

    assert res.deleted == []
    assert res.main_branch == "main"


class _FakeGit:
    """Stand-in for ``branch_prune._run_git`` dispatching on git arguments.

    ``for-each-ref`` answers from ``branches``, ``merge-base`` reports an
    ancestor only for names in ``merged``, the worktree listing answers with
    ``porcelain``, and a ``branch -d`` for a name in ``refused`` fails the
    way git refuses an unmerged branch. Every call is recorded so a test
    can see which refs git was asked to touch.
    """

    def __init__(self, repo, *, branches=("main",), merged=(), porcelain="",
                 refused=(), toplevel=True, list_fails=False):
        self.repo = Path(repo)
        self.branches = list(branches)
        self.merged = set(merged)
        self.porcelain = porcelain
        self.refused = set(refused)
        self.toplevel = toplevel
        self.list_fails = list_fails
        self.calls = []
        self.delete_calls = []

    def __call__(self, cwd, *args):
        self.calls.append((str(cwd), args))
        if args == ("rev-parse", "--show-toplevel"):
            if not self.toplevel:
                return _completed(args, 128, "", "not a git repository")
            return _completed(args, 0, str(self.repo) + "\n")
        if args and args[0] == "for-each-ref":
            if self.list_fails:
                return _completed(args, 1, "", "not a git repository")
            lines = "".join("refs/heads/%s\n" % name for name in self.branches)
            return _completed(args, 0, lines)
        if args and args[0] == "merge-base":
            branch = args[2]
            return _completed(args, 0 if branch in self.merged else 1)
        if args[:2] == ("worktree", "list"):
            return _completed(args, 0, self.porcelain)
        if args[:2] == ("branch", "-d"):
            name = args[2]
            self.delete_calls.append(args)
            if name in self.refused:
                return _completed(args, 1, "", "not fully merged")
            self.branches = [b for b in self.branches if b != name]
            return _completed(args, 0)
        return _completed(args, 1, "", "unexpected git call")


def _completed(args, returncode=0, stdout="", stderr=""):
    """One fake completed git process."""
    return subprocess.CompletedProcess(list(args), returncode, stdout, stderr)


def _install(monkeypatch, tmp_path, **fake_kwargs):
    """Fake repo plus fake git, with row 1's listing switched off.

    Returns ``(repo, fake)``. Row 1 is switched off so the porcelain
    fallback is the authority for checked-out branches; a test that wants
    row 1's records replaces ``branch_prune._worktree`` itself.
    """
    repo = tmp_path / "repo"
    repo.mkdir()
    fake = _FakeGit(repo, **fake_kwargs)
    monkeypatch.setattr(branch_prune, "_run_git", fake)
    monkeypatch.setattr(branch_prune, "_worktree", None)
    return repo, fake


def test_defensive_dash_led_name_never_handed_to_git(monkeypatch, tmp_path):
    repo, fake = _install(
        monkeypatch, tmp_path,
        branches=("main", "-weird", "burst/row-7"),
        merged=("main", "-weird", "burst/row-7"),
    )

    res = branch_prune.prune(repo)

    assert res.skipped == ["-weird"]
    assert res.deleted == ["burst/row-7"]
    assert [args[2] for args in fake.delete_calls] == ["burst/row-7"]
    assert all("-D" not in args for _, args in fake.calls)


def test_branches_come_from_local_refs_only(monkeypatch, tmp_path):
    repo, fake = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-8"), merged=("main",)
    )

    branch_prune.prune(repo)

    listing = [args for _, args in fake.calls if args[0] == "for-each-ref"]
    assert listing, "branches must be listed with git for-each-ref"
    for args in listing:
        assert args[-1] == "refs/heads", args
        assert args[1].startswith("--format"), args


def test_checked_out_records_keep_the_branch(monkeypatch, tmp_path):
    repo, _ = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-9"),
        merged=("main", "burst/row-9"),
        porcelain="worktree %s\nHEAD abc\nbranch refs/heads/burst/row-9\n\n"
        % (tmp_path / "repo" / "wt",),
    )

    res = branch_prune.prune(repo)

    assert res.deleted == []
    assert res.kept == ["main", "burst/row-9"]


def test_checked_out_record_with_short_branch_keeps_the_branch(
    monkeypatch, tmp_path
):
    repo, _ = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-10"),
        merged=("main", "burst/row-10"),
        porcelain="worktree %s\nHEAD abc\nbranch burst/row-10\n\n"
        % (tmp_path / "repo" / "wt",),
    )

    res = branch_prune.prune(repo)

    assert res.deleted == []
    assert res.kept == ["main", "burst/row-10"]


def test_checked_out_via_row_list_records_keeps_the_branch(monkeypatch, tmp_path):
    repo, fake = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-11"),
        merged=("main", "burst/row-11"),
    )
    monkeypatch.setattr(
        branch_prune, "_worktree", SimpleNamespace(
            list_worktrees=lambda root: [
                {"worktree": str(repo / "wt"), "branch": "refs/heads/burst/row-11",
                 "detached": False},
            ],
        ),
    )

    res = branch_prune.prune(repo)

    assert res.deleted == []
    assert res.kept == ["main", "burst/row-11"]
    assert fake.delete_calls == []


def test_checked_out_from_object_records_keeps_the_branch(monkeypatch, tmp_path):
    repo, fake = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-17"),
        merged=("main", "burst/row-17"),
    )
    monkeypatch.setattr(
        branch_prune, "_worktree", SimpleNamespace(
            list_worktrees=lambda root: [
                SimpleNamespace(
                    path=str(repo / "wt"), branch="refs/heads/burst/row-17"
                ),
            ],
        ),
    )

    res = branch_prune.prune(repo)

    assert res.deleted == []
    assert res.kept == ["main", "burst/row-17"]
    assert fake.delete_calls == []


def test_garbage_row_listing_falls_back_to_the_porcelain_listing(
    monkeypatch, tmp_path
):
    repo, fake = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-18"),
        merged=("main", "burst/row-18"),
        porcelain="worktree %s\nHEAD abc\nbranch refs/heads/burst/row-18\n\n"
        % (tmp_path / "repo" / "wt",),
    )
    # A mapping is not a list of worktree records, so row 1's answer must
    # not be read as one; the porcelain listing is the authority then.
    monkeypatch.setattr(
        branch_prune, "_worktree", SimpleNamespace(
            list_worktrees=lambda root: {"worktree": "not-a-list"},
        ),
    )

    res = branch_prune.prune(repo)

    assert res.deleted == []
    assert res.kept == ["main", "burst/row-18"]
    assert fake.delete_calls == []


def test_delete_refusal_lands_in_errors_and_keeps_branch(monkeypatch, tmp_path):
    repo, _ = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-12"),
        merged=("main", "burst/row-12"), refused=("burst/row-12",),
    )

    res = branch_prune.prune(repo)

    assert res.deleted == []
    assert res.kept == ["main", "burst/row-12"]
    assert len(res.errors) == 1
    assert "burst/row-12" in res.errors[0]
    assert "not fully merged" in res.errors[0]


def test_listing_failure_deletes_nothing_and_reports_error(monkeypatch, tmp_path):
    repo, fake = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-13"),
        merged=("main", "burst/row-13"), list_fails=True,
    )

    res = branch_prune.prune(repo)

    assert res.deleted == []
    assert res.kept == []
    assert len(res.errors) == 1, "a failed listing is reported, never ignored"
    assert fake.delete_calls == []


def test_unmerged_branch_kept_without_git_delete(monkeypatch, tmp_path):
    repo, fake = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-14"), merged=("main",)
    )

    res = branch_prune.prune(repo)

    assert res.deleted == []
    assert res.kept == ["main", "burst/row-14"]
    assert fake.delete_calls == []


def test_dry_run_reports_every_merged_branch(monkeypatch, tmp_path):
    repo, fake = _install(
        monkeypatch, tmp_path, branches=("main", "burst/row-15", "burst/row-16"),
        merged=("main", "burst/row-15", "burst/row-16"),
    )

    res = branch_prune.prune(repo, dry_run=True)

    assert res.deleted == ["burst/row-15", "burst/row-16"]
    assert res.kept == ["main"]
    assert fake.delete_calls == []


def test_bad_main_branch_raises(monkeypatch, tmp_path):
    repo, _ = _install(monkeypatch, tmp_path)

    for bad in ("", "-main", "ma in", None, 7):
        with pytest.raises(ValueError):
            branch_prune.prune(repo, bad)