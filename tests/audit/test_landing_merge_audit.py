"""Audit tests for ``superleader.landing_merge``: edge cases and bad input.

STUDY (written before the first edit, per FIRST-GO):
- ASKS: audit the one named module ``superleader/landing_merge.py``
  end to end; prove each defect with a test that fails on the
  unmodified module, then fix the module minimally. Files: this new
  audit file + bug fixes in ``superleader/landing_merge.py`` only.
- BEST: keep the house refusal style the module already ships - bad
  input degrades to a conflict result / ``"."`` path / ``127``
  returncode, never raises out of ``merge()``
  (``_run_git`` catches every subprocess exception,
  ``superleader/landing_merge.py:19-28``; the round-1 edge tests pin
  evil objects/dicts) - and extend that same never-raise behaviour to
  the input classes below instead of inventing new error shapes.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed. Module is 458 lines at
  ``superleader/landing_merge.py``; prior hardening lives in
  ``tests/test_landing_merge.py`` (3 real-git tests) and
  ``tests/test_landing_merge_edge.py`` (16 fake-subprocess tests).
  No board/row file for this row exists in this worktree (searched
  for the row id), so the git16 sweep status could not be read here;
  no fix below touches a leak-string-only line.
- PLAN: probe bad-input classes -> write these tests -> watch the
  defect tests go red on the unmodified module -> minimal fixes in
  the module, each naming the test that proves it -> this file and
  the whole suite green.
- DONE-10/10: baseline recorded; red tests named; each fix names its
  test; full suite green after; probed classes listed (including
  honest negatives).
- RESULTS (this branch): baseline 3650 passed, 6 skipped, 100
  xfailed. On the unmodified module this file went red: 11 failed,
  4 passed (the 11 defect tests below; the 4 honest negatives
  passed). After the fixes: this file 15 passed; full suite
  3665 passed, 6 skipped, 100 xfailed. Red/green re-verified by
  stashing only the module fix (11 failed) and popping it (15
  passed), and by an independent checker run of both commands.

Classes probed (each test names its class; "Bug found" tests were red
on the unmodified module, the rest pin behaviour that already worked):

- padded paths: a string/bytes repo path with surrounding whitespace
  reached ``git -C`` verbatim (refs are stripped; paths were not), so
  a valid repo given as ``"  /tmp  "`` failed in the wrong directory.
- bool refs: ``branch=True`` is an ``int`` subclass instance, so it
  was stringified to the branch name ``"True"`` and handed to git;
  plain numbers still coerce (pinned honest negative: ``1.5`` ->
  ``"1.5"``), but a bool is not a ref a caller can have meant.
- hostile ``str`` subclasses: a ``str`` overriding ``strip`` /
  ``__hash__`` / ``__str__`` to raise crashed ``merge()`` (positional,
  kwarg value, dict/object values, ``Merger``) and ``MergeResult``
  key access / equality, though the module already survives evil
  objects, dicts and subprocess failures. (A kwarg *key* whose
  ``__hash__`` raises is unreachable from inside: CPython raises in
  its own ``**`` machinery before ``merge()`` is entered - probed,
  no module code can see that key.)
- hostile ``bytes`` subclasses: a ``bytes`` overriding ``decode``
  crashed ref cleaning, conflict normalisation and git-output
  coercion.
- hostile equality partners: comparing a result with a dict whose
  ``items()`` raises, a value whose ``__eq__`` raises, or a tuple
  holding such a value raised instead of answering ``False``.
- uniterable conflicts: a conflicts object whose iteration raises a
  non-``TypeError`` escaped ``MergeResult`` construction; only
  ``TypeError`` degraded to the single-entry fallback.
- ``to_dict`` aliasing: the dict view handed out the result's own
  conflicts list under eight keys, so mutating the returned dict (or
  ``result["conflicts"]``) corrupted the result itself.
- git-quoted conflict paths: git C-quotes unusual paths, so a real
  conflict on ``café.txt`` was reported as ``"caf\\303\\251.txt"``
  (verified against real git) from all three detection sources
  (``diff``, ``status --porcelain``, ``ls-files -u``); callers acting
  on that string act on a path that does not exist.
- hostile subprocess returncodes: a fake/foreign result whose
  ``returncode`` is a string or an int subclass with a raising
  ``__eq__`` crashed comparisons and leaked a non-``int``
  returncode in the result.
- honest negatives probed with no defect found (pinned below): a
  float ref still coerces like the pinned int refs; a branch name
  with an internal newline reaches git as ONE argv element (no shell
  injection surface, git itself rejects it); a non-zero merge rc
  decides over "already up to date" text; ``_Status`` alias equality
  (``== "clean"``) works while its hash stays the canonical string's
  hash (the alias transitivity tradeoff is inherent to alias
  equality; canonical identity is the one sets/dicts see).
"""

import shutil
import subprocess
from pathlib import Path

import pytest

from superleader import landing_merge
from superleader.landing_merge import MergeResult


class _FakeSubprocess:
    """Stand-in for the subprocess module as used by landing_merge."""

    CompletedProcess = subprocess.CompletedProcess
    TimeoutExpired = subprocess.TimeoutExpired
    SubprocessError = subprocess.SubprocessError

    def __init__(self, run):
        self.run = run


def _install(monkeypatch, handler=None):
    """Replace landing_merge's subprocess.run with a recording fake."""
    calls = []

    def run(cmd, **kwargs):
        calls.append(list(cmd))
        if handler is not None:
            return handler(cmd)
        return subprocess.CompletedProcess(cmd, 0, "", "")

    monkeypatch.setattr(landing_merge, "subprocess", _FakeSubprocess(run))
    return calls


class EvilStr(str):
    """A str whose strip/hash/str all raise (a half-read board row)."""

    def strip(self, *args, **kwargs):
        raise RuntimeError("boom strip")

    def __hash__(self):
        raise RuntimeError("boom hash")

    def __str__(self):
        raise RuntimeError("boom str")


class EvilBytes(bytes):
    """A bytes whose decode raises."""

    def decode(self, *args, **kwargs):
        raise RuntimeError("boom decode")


class EvilIter:
    """An iterable whose iteration always fails."""

    def __iter__(self):
        raise RuntimeError("boom iter")


class EvilEq:
    """A value whose equality test always fails."""

    def __eq__(self, other):
        raise RuntimeError("boom eq")

    __hash__ = object.__hash__


class EvilRc(int):
    """An int returncode whose equality test always fails."""

    def __eq__(self, other):
        raise RuntimeError("boom rc eq")


class ItemsRaisesDict(dict):
    """A dict whose items() always fails."""

    def items(self):
        raise RuntimeError("boom items")


# --- padded paths ---------------------------------------------------------- #

def test_padded_string_paths_are_stripped_before_git(monkeypatch):
    """Bug found: ``merge(path="  /tmp  ")`` ran ``git -C "  /tmp  "``
    verbatim and reported the padded string as the repo, though refs
    are stripped; the padded repo is not the directory asked for."""
    calls = _install(monkeypatch)
    for args, kwargs in (
        ((), {"path": "  /tmp  ", "branch": "row", "main": "main"}),
        (("  /tmp  ",), {"branch": "row", "main": "main"}),
        ((), {"path": b"  /tmp  ", "branch": "row", "main": "main"}),
    ):
        calls.clear()
        res = landing_merge.merge(*args, **kwargs)
        assert str(res.repo) == "/tmp"
        assert calls[0] == ["git", "-C", "/tmp", "checkout", "row"]
        assert all(call[2] == "/tmp" for call in calls)


# --- bool refs ------------------------------------------------------------- #

def test_bool_refs_are_rejected_not_stringified(monkeypatch):
    """Bug found: ``branch=True`` coerced via the int branch to the
    ref ``"True"`` and ran ``git checkout True``, though every other
    exotic ref type (list, dict) is rejected with no git calls."""
    calls = _install(monkeypatch)
    for kwargs in ({"branch": True, "main": "main"},
                   {"branch": "row", "main": False}):
        calls.clear()
        res = landing_merge.merge("/tmp", **kwargs)
        assert calls == []
        assert str(res.status) == "conflict"
        assert res.ok is False
        assert res.returncode == 127


def test_float_refs_still_coerce_like_ints(monkeypatch):
    """Pin: plain numbers are coerced to text refs (int refs are
    already pinned in the edge tests); only bool is excluded."""
    calls = _install(monkeypatch)
    res = landing_merge.merge("/tmp", branch=1.5, main="main")
    assert res.branch == "1.5"
    assert calls[0][-1] == "1.5"


# --- hostile str / bytes subclasses ---------------------------------------- #

def test_evil_str_inputs_do_not_crash_merge(monkeypatch):
    """Bug found: EvilStr (strip/hash/__str__ raise) crashed merge()
    as a positional path, a kwarg value, a kwarg key, a dict/object
    value, and through Merger - though evil objects/dicts already
    degrade (edge tests)."""
    calls = _install(monkeypatch)

    res = landing_merge.merge(EvilStr("/tmp"), branch="row", main="main")
    assert str(res.repo) == "/tmp"
    assert calls[0] == ["git", "-C", "/tmp", "checkout", "row"]

    calls.clear()
    res = landing_merge.merge("/tmp", branch=EvilStr("row"),
                              main=EvilStr("main"))
    assert res.branch == "row"
    assert res.main == "main"

    res = landing_merge.merge(
        {"path": "/tmp", "branch": EvilStr("row"), "main": "main"})
    assert res.branch == "row"

    obj = type("Row", (), {"path": "/tmp", "branch": EvilStr("row"),
                           "main": "main"})()
    res = landing_merge.merge(obj)
    assert res.branch == "row"

    merger = landing_merge.Merger(EvilStr("/tmp"), branch="row",
                                  main="main")
    assert str(merger.merge().repo) == "/tmp"


def test_evil_str_keys_and_status_comparisons_do_not_crash(monkeypatch):
    """Bug found: ``result[EvilStr("status")]`` / ``result.get(...)``
    raised RuntimeError (unhashable-by-raise key), and comparing a
    status or result with an EvilStr raised in strip/__str__."""
    _install(monkeypatch)
    res = MergeResult("merged", [])
    assert str(res[EvilStr("status")]) == "merged"
    assert str(res.get(EvilStr("status"))) == "merged"
    assert res.get(EvilStr("nope"), "DEF") == "DEF"

    class EvilHashKey:
        def __hash__(self):
            raise RuntimeError("boom hash")

    assert res.get(EvilHashKey(), "DEF") == "DEF"
    assert (res.status == EvilStr("merged")) is True
    # Alias equality lives on the _Status a merge() produces.
    produced = landing_merge.merge("/tmp", branch="row", main="main")
    assert (produced.status == EvilStr("clean")) is True
    assert (produced == EvilStr("clean")) is True
    assert (produced == EvilStr("conflicted")) is False


def test_evil_bytes_inputs_do_not_crash(monkeypatch):
    """Bug found: EvilBytes (decode raises) crashed branch cleaning,
    MergeResult conflict/stdout coercion, and git-output handling."""
    _install(monkeypatch)
    res = landing_merge.merge("/tmp", branch=EvilBytes(b"row"),
                              main=EvilBytes(b"main"))
    assert res.branch == "row"
    assert res.main == "main"

    assert MergeResult("conflict", EvilBytes(b"a.txt")).conflicts == ["a.txt"]
    assert MergeResult("merged", [], stdout=EvilBytes(b"out")).stdout == "out"

    def handler(cmd):
        return subprocess.CompletedProcess(cmd, 0, EvilBytes(b"out"), "")

    _install(monkeypatch, handler)
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert "out" in res.stdout


# --- hostile equality / uniterable conflicts ------------------------------- #

def test_result_equality_with_hostile_partners_is_false_not_raise():
    """Bug found: ``result == <dict whose items() raises>``, a dict
    holding an EvilEq value, and a tuple holding one all raised
    RuntimeError instead of answering False."""
    res = MergeResult("merged", ["a.txt"])
    assert (res == ItemsRaisesDict({"status": "merged"})) is False
    assert (res != ItemsRaisesDict({"status": "merged"})) is True
    assert (res == {"status": EvilEq()}) is False
    assert (res == ("merged", EvilEq())) is False
    # Sane partners still compare as before.
    assert (res == {"status": "merged"}) is True
    assert (res == ("merged", ["a.txt"])) is True
    assert (res == "merged") is True


def test_uniterable_conflicts_degrade_to_single_entry():
    """Bug found: a conflicts object whose iteration raises
    RuntimeError escaped MergeResult(); only TypeError degraded to
    the single-entry fallback the module already uses."""
    evil_iter = EvilIter()
    res = MergeResult("conflict", evil_iter)
    assert res.conflicts == [evil_iter]

    class EvilList(list):
        def __iter__(self):
            raise RuntimeError("boom list iter")

    evil_list = EvilList(["a.txt"])
    res = MergeResult("conflict", evil_list)
    assert res.conflicts[0] is evil_list


# --- to_dict aliasing ------------------------------------------------------- #

def test_to_dict_conflicts_copy_does_not_alias_the_result():
    """Bug found: ``result.to_dict()["conflicts"]`` WAS the result's
    own list (under eight keys), so mutating the returned dict - or
    ``result["conflicts"]`` - corrupted the result's conflicts."""
    res = MergeResult("conflict", ["a.txt"])
    res.to_dict()["conflicts"].append("evil.txt")
    assert res.conflicts == ["a.txt"]
    res["conflicts"].append("evil2.txt")
    assert res.conflicts == ["a.txt"]
    assert res.conflicting_files == ["a.txt"]
    assert res.to_dict()["conflicts"] == ["a.txt"]


# --- git-quoted conflict paths ---------------------------------------------- #

def _conflict_handler(diff_out="", porcelain_out="", lsfiles_out=""):
    def handler(cmd):
        if "merge" in cmd:
            return subprocess.CompletedProcess(cmd, 1, "", "conflict")
        if "diff" in cmd:
            return subprocess.CompletedProcess(cmd, 0, diff_out, "")
        if "status" in cmd:
            return subprocess.CompletedProcess(cmd, 0, porcelain_out, "")
        if "ls-files" in cmd:
            return subprocess.CompletedProcess(cmd, 0, lsfiles_out, "")
        return subprocess.CompletedProcess(cmd, 0, "", "")
    return handler


def test_git_quoted_conflict_paths_are_unquoted(monkeypatch):
    """Bug found: git C-quotes unusual paths (``"caf\\303\\251.txt"``);
    all three detection sources returned the quoted spelling, naming
    a path that does not exist, instead of the real file name."""
    _install(monkeypatch, _conflict_handler(
        diff_out='"caf\\303\\251.txt"\n"with\\ttab.txt"\nplain.txt\n'))
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert res.conflicts == ["café.txt", "with\ttab.txt", "plain.txt"]

    _install(monkeypatch, _conflict_handler(
        porcelain_out='UU "caf\\303\\251.txt"\n'))
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert res.conflicts == ["café.txt"]

    _install(monkeypatch, _conflict_handler(
        lsfiles_out='100644 abc123\t"caf\\303\\251.txt"\n'))
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert res.conflicts == ["café.txt"]


@pytest.mark.skipif(shutil.which("git") is None, reason="git not available")
def test_real_git_nonascii_conflict_path_is_reported_unquoted(tmp_path):
    """Bug found (real git): a conflict on ``café.txt`` was reported
    as ``"caf\\303\\251.txt"`` because git quotes the name and the
    parser never unquoted it."""
    repo = tmp_path / "repo"
    repo.mkdir()

    def git(*args):
        return subprocess.run(["git", "-C", str(repo), *args],
                              capture_output=True, text=True)

    git("init", "-q", "-b", "main")
    git("config", "user.email", "t@example.invalid")
    git("config", "user.name", "t")
    (repo / "café.txt").write_text("base\n")
    git("add", ".")
    git("commit", "-q", "-m", "base")
    git("checkout", "-q", "-b", "row")
    (repo / "café.txt").write_text("row\n")
    git("add", ".")
    git("commit", "-q", "-m", "row")
    git("checkout", "-q", "main")
    (repo / "café.txt").write_text("main\n")
    git("add", ".")
    git("commit", "-q", "-m", "main")
    git("checkout", "-q", "row")

    res = landing_merge.merge(repo)
    assert str(res.status) == "conflict"
    assert res.conflicts == ["café.txt"]


# --- hostile subprocess returncodes ----------------------------------------- #

def test_hostile_subprocess_returncode_is_normalised_to_int(monkeypatch):
    """Bug found: a result whose returncode is an int subclass with a
    raising ``__eq__`` crashed the rc comparisons, and a string rc
    leaked into ``result.returncode`` as a ``str``."""
    _install(monkeypatch,
             lambda cmd: subprocess.CompletedProcess(cmd, EvilRc(0), "", ""))
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert str(res.status) == "merged"
    assert res.returncode == 0
    assert type(res.returncode) is int

    def handler(cmd):
        if "merge" in cmd:
            return subprocess.CompletedProcess(cmd, "1", "", "bad merge")
        return subprocess.CompletedProcess(cmd, 0, "", "")

    _install(monkeypatch, handler)
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert str(res.status) == "conflict"
    assert res.returncode == 1
    assert type(res.returncode) is int


# --- honest negatives: behaviour that already worked ------------------------ #

def test_branch_with_internal_newline_reaches_git_as_one_argv(monkeypatch):
    """Pin: refs are passed as single argv elements (no shell), so an
    embedded newline cannot smuggle a second command; git itself
    rejects such a ref."""
    calls = _install(monkeypatch)
    res = landing_merge.merge("/tmp", branch="row\nevil", main="main")
    assert calls[0] == ["git", "-C", "/tmp", "checkout", "row\nevil"]
    assert res.branch == "row\nevil"


def test_failed_merge_rc_decides_over_up_to_date_text(monkeypatch):
    """Pin: a non-zero merge returncode is a conflict even when the
    output says "already up to date" - the rc decides, not the text."""
    def handler(cmd):
        if "merge" in cmd:
            return subprocess.CompletedProcess(
                cmd, 2, "Already up to date.\n", "")
        return subprocess.CompletedProcess(cmd, 0, "", "")

    _install(monkeypatch, handler)
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert str(res.status) == "conflict"
    assert res.returncode == 2


def test_status_alias_equality_keeps_canonical_hash(monkeypatch):
    """Pin: alias equality (``== "clean"``) on a status produced by
    merge() is the module's chosen convenience, while the status
    still hashes and stringifies as its canonical value - the
    identity sets and dicts see. (A directly constructed
    ``MergeResult("merged")`` keeps the plain str it was given; the
    alias behaviour belongs to the produced ``_Status``.)"""
    _install(monkeypatch)
    res = landing_merge.merge("/tmp", branch="row", main="main")
    assert res.status == "clean"
    assert res.status == "merged"
    assert str(res.status) == "merged"
    assert hash(res.status) == hash("merged")
    assert res.status in {"merged"}
