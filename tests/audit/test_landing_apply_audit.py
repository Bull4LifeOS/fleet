"""Audit tests for ``superleader.landing_apply`` (SL-GOAL round 2, git34).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: audit the one named module ``superleader/landing_apply.py``
  (906 lines, path confirmed) end to end; prove each defect with a
  test that fails on the unmodified module, then fix minimally.
  Files: this new audit file plus bug fixes in
  ``superleader/landing_apply.py`` only.
- BEST: keep the house style already pinned in
  ``tests/test_landing_apply.py`` / ``tests/test_landing_apply_edge.py``
  - messy input degrades to ``refused``/``failed`` + swallowed queue
  failure, never raises out of ``apply_land`` and never merges on an
  unproven-clean checkout; fixes mirror those shapes.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3750 passed, 6 skipped, 139 xfailed (round-2 re-land; originally
  3650 passed on the round-1 base). git16 sweep overlap: none of
  the fix lines is a leak-string line (the pre-existing identity
  strings are untouched); every fix line is a line a red test below
  proves wrong.
- PLAN: probe bad-input classes -> write these tests -> watch the
  defect tests go red on the unmodified module -> minimal fixes ->
  this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; full suite green after; probed classes listed.

Defects (red on the unmodified module, fixed in landing_apply.py):
- explicit garbage decision lands the merge
  (``test_explicit_unknown_decision_string_is_refused``,
  ``test_explicit_unparsable_decision_is_refused``,
  ``test_decision_alias_garbage_is_refused``): an unrecognised
  decision string/value was reclassified as a row id or treated as
  absent, so only omission may count as land, never garbage.
- hostile decision/row objects raise out of ``apply_land``
  (``test_hostile_decision_object_is_refused_not_raised``,
  ``test_hostile_row_object_positional_does_not_raise``).
- empty repo path falls back to the current directory
  (``test_empty_repo_path_is_refused_not_cwd``).
- a failing ``git status`` reads as clean
  (``test_git_status_failure_is_not_treated_as_clean``,
  ``test_bare_repo_is_refused``): dirty main carried through a merge.
- queue ``list()`` returning a non-list raises AFTER the merge
  landed (``test_queue_list_returning_non_list_does_not_lose_land``);
  a tuple return could not record at all
  (``test_queue_list_returning_tuple_still_records``).
- a queue rewrite failing midway truncates the queue
  (``test_queue_rewrite_failure_restores_original_items``).
- ``ApplyResult`` conflicts given as a string split into characters,
  and as an int raised (``test_apply_result_conflicts_string_and_int``).

Honest negatives (probed, no defect - the tests pin the safe
behaviour): unknown decision *alias strings* already refuse
(``test_unknown_decision_alias_string_already_refused``), untracked
files count as dirty (``test_untracked_file_counts_as_dirty``),
detached HEAD refuses (``test_detached_head_is_refused``),
option-like branch names refuse
(``test_option_like_branch_is_refused``), an already-merged branch
lands as a no-op (``test_already_merged_branch_is_landed_noop``), a
full ``refs/heads/...`` ref lands
(``test_branch_as_full_ref_lands``), and a post-merge verification
failure rolls main back (``test_post_merge_verify_failure_rolls_back``).
Also probed with no defect found: master-only repos auto-detect,
``GIT_DIR`` in the environment does not divert the merge from the
repo given, ``main``/``HEAD``/sha as the branch value are harmless
already-up-to-date merges, a Path branch refuses safely, and the
``branch``-named-``land`` ambiguity is a caller spelling, not data.
"""

import subprocess

import pytest

from superleader import landing_apply


def _git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True)


def _init_repo(tmp_path):
    """Create a clean git repo on main with one commit."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "test")
    _git(repo, "config", "user.name", "t")
    (repo / "README.md").write_text("base\n")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-q", "-m", "base")
    return repo


def _add_row(repo, branch="row/r1"):
    """Commit one file on *branch*, return to main clean; return its sha."""
    _git(repo, "checkout", "-q", "-b", branch)
    (repo / "row.txt").write_text("row work\n")
    _git(repo, "add", "row.txt")
    _git(repo, "commit", "-q", "-m", "row work")
    sha = _head(repo)
    _git(repo, "checkout", "-q", "main")
    return sha


def _head(repo):
    return _git(repo, "rev-parse", "HEAD").stdout.strip()


def _ready_repo(tmp_path):
    repo = _init_repo(tmp_path)
    _add_row(repo)
    return repo


# --------------------------------------------------------------------------- #
# Defect: explicit garbage decisions must not land
# --------------------------------------------------------------------------- #
def test_explicit_unknown_decision_string_is_refused(tmp_path):
    """Bug: ``decision="banana"``/``""`` was reclassified as a row id and
    the merge landed; only an omitted decision may count as land."""
    repo = _ready_repo(tmp_path)
    before = _head(repo)

    for bad in ("banana", "", "pending-approval"):
        res = landing_apply.apply_land(repo, branch="row/r1", decision=bad)
        assert res.ok is False, bad
        assert res.status == "refused", bad
        assert "decision" in res.reason.lower(), bad
    assert _head(repo) == before
    assert not (repo / "row.txt").exists()


def test_explicit_unparsable_decision_is_refused(tmp_path):
    """Bug: int/bytes/empty/list/dict-shaped garbage decisions landed."""
    repo = _ready_repo(tmp_path)
    before = _head(repo)

    for bad in (123, [], b"hold", (), {"landed": "yes"}, {"unknown": 1}):
        res = landing_apply.apply_land(repo, branch="row/r1", decision=bad)
        assert res.ok is False, bad
        assert res.status == "refused", bad
    assert _head(repo) == before
    assert not (repo / "row.txt").exists()


def test_decision_alias_garbage_is_refused(tmp_path):
    """Bug: ``verdict=123`` (alias kwarg) counted as an absent decision."""
    repo = _ready_repo(tmp_path)
    before = _head(repo)

    res = landing_apply.apply_land(repo, branch="row/r1", verdict=123)

    assert res.ok is False
    assert res.status == "refused"
    assert "decision" in res.reason.lower()
    assert _head(repo) == before
    assert not (repo / "row.txt").exists()


def test_unknown_decision_alias_string_already_refused(tmp_path):
    """Pin (honest negative): ``status="banana"`` already refused."""
    repo = _ready_repo(tmp_path)
    before = _head(repo)

    res = landing_apply.apply_land(repo, branch="row/r1", status="banana")

    assert res.ok is False
    assert res.status == "refused"
    assert _head(repo) == before


# --------------------------------------------------------------------------- #
# Defect: hostile objects raise out of the public function
# --------------------------------------------------------------------------- #
class _EvilDecision:
    @property
    def status(self):
        raise RuntimeError("boom")


class _EvilRow:
    @property
    def row(self):
        raise RuntimeError("boom")


def test_hostile_decision_object_is_refused_not_raised(tmp_path):
    """Bug: a decision whose ``.status`` property raises escaped."""
    repo = _ready_repo(tmp_path)
    before = _head(repo)

    by_kwarg = landing_apply.apply_land(
        repo, branch="row/r1", decision=_EvilDecision())
    by_position = landing_apply.apply_land(
        repo, "row/r1", _EvilDecision())

    for res in (by_kwarg, by_position):
        assert res.ok is False
        assert res.status == "refused"
    assert _head(repo) == before
    assert not (repo / "row.txt").exists()


def test_hostile_row_object_positional_does_not_raise(tmp_path):
    """Bug: a stray object whose ``.row`` property raises escaped."""
    repo = _ready_repo(tmp_path)

    res = landing_apply.apply_land(repo, "row/r1", "land", _EvilRow())

    assert res.ok is True
    assert res.status == "landed"


# --------------------------------------------------------------------------- #
# Defect: empty repo path must not fall back to the current directory
# --------------------------------------------------------------------------- #
def test_empty_repo_path_is_refused_not_cwd(tmp_path, monkeypatch):
    """Bug: ``repo=""`` resolved to ``Path(".")`` (the caller's cwd)."""
    repo = _ready_repo(tmp_path)
    monkeypatch.chdir(repo)
    before = _head(repo)

    for bad in ("", b""):
        res = landing_apply.apply_land(repo=bad, branch="row/r1",
                                       decision="land")
        assert res.ok is False, bad
        assert res.status == "refused", bad
        assert "invalid repo" in res.reason.lower(), bad
    assert _head(repo) == before
    assert not (repo / "row.txt").exists()


# --------------------------------------------------------------------------- #
# Defect: a failing git status must not read as clean
# --------------------------------------------------------------------------- #
def test_git_status_failure_is_not_treated_as_clean(tmp_path, monkeypatch):
    """Bug: status rc!=0 with empty stdout merged into a dirty checkout."""
    repo = _ready_repo(tmp_path)
    before = _head(repo)
    (repo / "README.md").write_text("dirty\n")
    real_run = landing_apply._run_git

    def fake_status(cwd, *args):
        if args[:2] == ("status", "--porcelain"):
            return subprocess.CompletedProcess(
                ["git", *args], 128, "", "fatal: index lock")
        return real_run(cwd, *args)

    monkeypatch.setattr(landing_apply, "_run_git", fake_status)
    res = landing_apply.apply_land(repo, branch="row/r1", decision="land")

    assert res.ok is False
    assert res.status == "refused"
    assert "clean" in res.reason.lower()
    assert _head(repo) == before
    assert not (repo / "row.txt").exists()
    assert (repo / "README.md").read_text() == "dirty\n"


def test_bare_repo_is_refused(tmp_path):
    """Bug: in a bare repo ``git status`` fails with empty stdout and the
    checkout read as clean (before the branch check refused it)."""
    bare = tmp_path / "bare.git"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(bare)],
                   check=True, capture_output=True)

    res = landing_apply.apply_land(bare, branch="row/r1", decision="land")

    assert res.ok is False
    assert res.status == "refused"
    assert "clean" in res.reason.lower()


def test_untracked_file_counts_as_dirty(tmp_path):
    """Pin (honest negative): an untracked file already refuses."""
    repo = _ready_repo(tmp_path)
    before = _head(repo)
    (repo / "new.txt").write_text("untracked\n")

    res = landing_apply.apply_land(repo, branch="row/r1", decision="land")

    assert res.ok is False
    assert res.status == "refused"
    assert "dirty" in res.reason.lower()
    assert _head(repo) == before


def test_detached_head_is_refused(tmp_path):
    """Pin (honest negative): a detached HEAD already refuses."""
    repo = _ready_repo(tmp_path)
    _git(repo, "checkout", "-q", "--detach", "HEAD")
    before = _head(repo)

    res = landing_apply.apply_land(repo, branch="row/r1", decision="land")

    assert res.ok is False
    assert res.status == "refused"
    assert _head(repo) == before


# --------------------------------------------------------------------------- #
# Defect: queue shapes - non-list list(), tuple list(), failing rewrite
# --------------------------------------------------------------------------- #
class _FixedListQueue:
    """Queue object whose ``list()`` returns one fixed wrong shape."""

    def __init__(self, value):
        self.value = value
        self.path = "q.json"

    def list(self):
        return self.value

    def clear(self):
        pass

    def enqueue(self, item):
        pass


@pytest.mark.parametrize("value", [None, {"row": "r1"}, 123, "queued"])
def test_queue_list_returning_non_list_does_not_lose_land(tmp_path, value):
    """Bug: the match/append phase sat outside the guarded try, so a
    non-list ``list()`` return raised after the merge had landed."""
    repo = _ready_repo(tmp_path)

    res = landing_apply.apply_land(
        repo, branch="row/r1", decision="land", row="r1",
        queue=_FixedListQueue(value))

    assert res.ok is True
    assert res.status == "landed"
    assert res.queue_item is None
    assert _head(repo) == res.landed_sha


def test_queue_list_returning_tuple_still_records(tmp_path):
    """Bug: a tuple ``list()`` return raised on ``append`` after landing."""
    repo = _ready_repo(tmp_path)

    class TupleQueue:
        path = "q.json"

        def __init__(self):
            self.items = [{"row": "r1", "branch": "row/r1",
                           "status": "queued"}]

        def list(self):
            return tuple(self.items)

        def clear(self):
            self.items = []

        def enqueue(self, item):
            self.items.append(item)

    queue = TupleQueue()
    res = landing_apply.apply_land(
        repo, branch="row/r1", decision="land", row="r1", queue=queue)

    assert res.ok is True
    assert res.queue_item is not None
    assert queue.items[0]["status"] == "landed"
    assert queue.items[0]["sha"] == res.landed_sha


def test_queue_rewrite_failure_restores_original_items(tmp_path):
    """Bug: clear() then a failing enqueue left the queue truncated."""
    repo = _ready_repo(tmp_path)
    originals = [{"row": "r1", "branch": "row/r1", "status": "queued"},
                 {"row": "r2", "branch": "row/r2", "status": "queued"}]

    class FlakyQueue:
        path = "q.json"

        def __init__(self, items):
            self.items = [dict(i) for i in items]

        def list(self):
            return [dict(i) for i in self.items]

        def clear(self):
            self.items = []

        def enqueue(self, item):
            if isinstance(item, dict) and item.get("status") == "landed":
                raise OSError("write failed for the landed item")
            self.items.append(item)

    queue = FlakyQueue(originals)
    res = landing_apply.apply_land(
        repo, branch="row/r1", decision="land", row="r1", queue=queue)

    assert res.ok is True
    assert res.status == "landed"
    assert res.queue_item is None
    # Nothing the queue already held was lost by the failed rewrite.
    assert queue.items == originals


# --------------------------------------------------------------------------- #
# Defect: ApplyResult conflicts coercion
# --------------------------------------------------------------------------- #
def test_apply_result_conflicts_string_and_int():
    """Bug: ``conflicts="file.txt"`` split into characters and
    ``conflicts=123`` raised TypeError out of the result constructor."""
    as_text = landing_apply.ApplyResult(
        "conflict", ok=False, conflicts="file.txt")
    assert as_text.conflicts == ["file.txt"]
    assert as_text.conflicting_files == ["file.txt"]

    as_int = landing_apply.ApplyResult("conflict", ok=False, conflicts=123)
    assert as_int.conflicts == []


# --------------------------------------------------------------------------- #
# Honest negatives: branch shapes and the verification rollback
# --------------------------------------------------------------------------- #
def test_option_like_branch_is_refused(tmp_path):
    """Pin: ``--abort``/``-h`` as a branch never reach ``git merge``."""
    repo = _ready_repo(tmp_path)
    before = _head(repo)

    for bad in ("--abort", "-h"):
        res = landing_apply.apply_land(repo, branch=bad, decision="land")
        assert res.ok is False, bad
        assert res.status == "refused", bad
    assert _head(repo) == before


def test_already_merged_branch_is_landed_noop(tmp_path):
    """Pin: landing a branch already in main is an idempotent no-op."""
    repo = _ready_repo(tmp_path)
    _git(repo, "merge", "-q", "--no-edit", "row/r1")
    before = _head(repo)

    res = landing_apply.apply_land(repo, branch="row/r1", decision="land")

    assert res.ok is True
    assert res.status == "landed"
    assert res.landed_sha == before
    assert _head(repo) == before


def test_branch_as_full_ref_lands(tmp_path):
    """Pin: a full ``refs/heads/...`` ref merges like the short name."""
    repo = _ready_repo(tmp_path)

    res = landing_apply.apply_land(
        repo, branch="refs/heads/row/r1", decision="land")

    assert res.ok is True
    assert (repo / "row.txt").exists()


def test_post_merge_verify_failure_rolls_back(tmp_path, monkeypatch):
    """Pin: when the row head is not an ancestor after merging, main is
    rolled back to its pre-merge head and nothing is recorded."""
    repo = _ready_repo(tmp_path)
    before = _head(repo)
    real_run = landing_apply._run_git

    def fake_ancestor(cwd, *args):
        if args[:2] == ("merge-base", "--is-ancestor"):
            return subprocess.CompletedProcess(["git", *args], 1, "", "")
        return real_run(cwd, *args)

    monkeypatch.setattr(landing_apply, "_run_git", fake_ancestor)
    res = landing_apply.apply_land(repo, branch="row/r1", decision="land")

    assert res.ok is False
    assert res.status == "failed"
    assert _head(repo) == before
    assert not (repo / "row.txt").exists()
    assert _git(repo, "status", "--porcelain").stdout == ""
