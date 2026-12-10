"""Audit tests for ``superleader.board_config_check``: edge cases and bad input.

STUDY (written before the first edit, per FIRST-GO):
- ASKS: audit the one named module ``superleader/board_config_check.py``
  end to end; prove each defect with a test that fails on the
  unmodified module, then fix the module minimally. Files: this new
  audit file + bug fixes in ``superleader/board_config_check.py`` only.
- BEST: keep the module's own offline contract - a usable selection
  returns ``[]``, anything else names the setting, and messy input
  never crashes the check (``superleader/board_config_check.py:24-39``)
  - and mirror ``superleader/board_factory.py`` where the check and
  the factory that consumes the settings disagree.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed. Prior hardening lives in
  ``tests/test_board_config_check.py``,
  ``tests/test_board_config_check_edge.py`` and
  ``tests/test_board_config_check_permissions.py``.
- PLAN: probe bad-input classes -> write these tests -> watch the
  defect tests go red on the unmodified module -> minimal fixes in
  the module -> this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; full suite green after; probed classes listed
  (including honest negatives).

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/board_config_check.py``, burst_lander round 1): the
brief has no ``FILES:`` heading the house parser can read, so the
lander allowed only this test file. Per that FIX this branch changes
this file only; the module fixes are a READY-PATCH for the lead to
apply to ``superleader/board_config_check.py`` (the round-1 module
diff, commit ``4a717c9`` on ``origin/burst/t_261210113012fad7d4``),
each tied to its named ``xfail(strict)`` test:

- existing read-only sqlite file
  (``test_existing_read_only_sqlite_file_is_reported``): in
  ``_sqlite_problem``, an existing regular db file that is not
  writable (``os.access`` check, generalised from
  ``_folder_writable``) is named; a writable folder alone is not
  enough because sqlite writes the file itself.
- unconfigured sqlite path
  (``test_default_sqlite_path_is_checked_when_superleader_is_a_file``,
  ``test_default_sqlite_path_in_read_only_folder_is_reported``):
  check an empty path at the factory default
  ``.superleader/board.db`` (``board_factory._sqlite_path``) instead
  of returning there was no problem.
- hostile ``strip()`` results
  (``test_strip_returning_non_text_counts_as_missing_not_crash``,
  ``test_strip_returning_text_with_raising_lower_does_not_crash``):
  ``_text`` returns a plain ``str`` copy (dropping subclass
  overrides such as a raising ``lower()``) and counts a non-string
  ``strip()`` result as missing instead of crashing callers.
- symlink loops (``test_sqlite_symlink_loop_path_is_reported``,
  ``test_sqlite_path_under_a_symlink_loop_is_reported``): detect
  ``ELOOP`` from ``os.stat`` and name the path; ``exists()`` alone
  reports a looped path as merely missing.
- owner/repo slug split (``test_github_explicit_owner_with_slug_form_repo_is_reported``):
  split ``owner/repo`` only when no owner is set, mirroring
  ``board_factory._parse_github``; with an explicit owner the slug
  counts as an unusable repo unless a ``board_url`` fills a usable
  one.
- unusable github names
  (``test_github_board_url_with_port_is_reported``,
  ``test_github_board_url_with_query_fragment_or_dot_git_is_reported``,
  ``test_github_repo_field_with_unusable_suffix_is_reported``,
  ``test_github_owner_field_with_unusable_text_is_reported``): in
  ``problems`` github branch, validate the names the backend quotes
  verbatim into the API path - owner with ``/``, whitespace or a
  leading ``:`` (port shape) and repo with whitespace, ``?``, ``#``
  or a trailing ``.git`` are named as problems.

Each defect test is ``xfail(strict=True)``: after the READY-PATCH
lands it XPASSes and fails the suite until the marker is removed, so
the defects stay visible rather than silently skipped. RESULTS
round 2 (this branch, module unmodified): baseline re-verified
3650 passed, 6 skipped, 100 xfailed; this file 3 passed, 20 xfailed;
full suite 3653 passed, 6 skipped, 120 xfailed. Applying the
READY-PATCH temporarily made all 23 tests pass (this file 23 passed
under ``--runxfail``; full suite then 3653 passed, 6 skipped,
100 xfailed, i.e. only the 20 strict-xpass failures), then the
module was restored untouched.

Classes probed (each test below names its class; "Bug found" tests
were red on the unmodified module, the rest pin behaviour that
already worked):

- sqlite file/folder writability: an existing read-only db file in
  a writable folder passed; the default path with ``.superleader``
  a plain file, or in a read-only folder, passed.
- hostile text values: a ``strip()`` returning an int crashed the
  check; a ``strip()`` returning text whose ``lower()`` raises
  propagated out of the check.
- symlink loops: a looped db_path and a path under a looped folder
  link both passed as usable.
- github names quoted verbatim by the backend: a port segment
  parsed as owner (``:443``), repo pieces carrying ``?tab=...``,
  ``#...`` or ``.git`` (via url and via the repo field), owner
  fields holding a slash/whitespace/a leading ``:``, and an
  explicit owner beside an ``owner/repo`` slug repo all passed.
- honest negatives probed with no defect fixed (pinned by the
  existing edge/permissions suites and the guards below): empty
  ``token_env`` flags missing (pinned; factory defaults it only for
  loader-built settings); an uppercase ``GitHub.com`` host is
  flagged missing rather than silently OK, matching the factory's
  case-sensitive parse; ``:MEMORY:`` uppercase and bool/int field
  values count present via the lenient ``_text`` coercion (by
  design); the content of an existing non-database file is not
  sniffed (offline stat-only design); a repo slash left over from
  an ``a/b/c`` slug stays tolerated (pinned existing test);
  ``environ.get`` returning ``None`` never falls back to item
  access (Mapping semantics).

Everything is offline: fake settings objects, fake environ dicts,
real folders only under tmp_path.
"""

import errno
import os
from types import SimpleNamespace as NS

import pytest

from superleader.board_config_check import problems

SENTINEL = "sentinel-token-value-do-not-leak"
TOKEN_ENV = "MY_TOKEN"


def _joined(result):
    assert isinstance(result, list)
    assert all(isinstance(item, str) for item in result)
    return "\n".join(result)


def _github(**overrides):
    fields = {
        "backend": "github",
        "owner": "owner1",
        "repo": "repo1",
        "token_env": TOKEN_ENV,
    }
    fields.update(overrides)
    return NS(**fields)


ENV = {TOKEN_ENV: SENTINEL}


# --- sqlite: an existing database file the user cannot write ------------------


@pytest.mark.xfail(strict=True, reason="audit defect: existing read-only sqlite file passes as usable")
def test_existing_read_only_sqlite_file_is_reported(tmp_path):
    """Bug: an existing read-only db file in a writable folder passed.

    The folder check passed (sqlite can create its journal there), but the
    database file itself cannot be written, so the first wake fails with a
    readonly-database error instead of the check naming db_path.
    """
    db_file = tmp_path / "board.db"
    db_file.write_text("", encoding="utf-8")
    os.chmod(db_file, 0o400)
    if os.access(db_file, os.W_OK):
        pytest.skip("the current user can write a 0o400 file")
    try:
        result = problems(NS(backend="sqlite", db_path=str(db_file)), environ={})
    finally:
        os.chmod(db_file, 0o600)
    text = _joined(result)
    assert "db_path" in text
    assert str(db_file) in text
    assert SENTINEL not in text


# --- sqlite: the default path is a path too -----------------------------------


@pytest.mark.xfail(strict=True, reason="audit defect: default sqlite path never checked when no db_path configured")
def test_default_sqlite_path_is_checked_when_superleader_is_a_file(tmp_path, monkeypatch):
    """Bug: with no db_path configured the check reported nothing, ever.

    The factory default is .superleader/board.db relative to the current
    folder; when .superleader is a plain file there, the same path given
    explicitly is reported (pinned behaviour) but the default was not.
    """
    work = tmp_path / "work"
    work.mkdir()
    (work / ".superleader").write_text("not a folder", encoding="utf-8")
    monkeypatch.chdir(work)
    result = problems(NS(backend="sqlite"), environ={})
    text = _joined(result)
    assert "db_path" in text
    assert ".superleader/board.db" in text


@pytest.mark.xfail(strict=True, reason="audit defect: default sqlite path in a read-only folder passes as usable")
def test_default_sqlite_path_in_read_only_folder_is_reported(tmp_path, monkeypatch):
    """Bug: same gap, via permissions: an unwritable default folder passed."""
    work = tmp_path / "work"
    default_dir = work / ".superleader"
    default_dir.mkdir(parents=True)
    monkeypatch.chdir(work)
    os.chmod(default_dir, 0o500)
    try:
        if os.access(default_dir, os.W_OK):
            pytest.skip("the current user can write a 0o500 folder")
        result = problems(NS(backend="sqlite", db_path=""), environ={})
    finally:
        os.chmod(default_dir, 0o700)
    assert "db_path" in _joined(result)


# --- never crash: a __str__ whose strip() misbehaves --------------------------


class _IntStripText(str):
    """Text whose strip() returns an int instead of text."""

    def strip(self, *args, **kwargs):
        return 123


class _BadStripValue:
    def __str__(self):
        return _IntStripText("sqlite")


class _EvilLowerText(str):
    """Text whose lower() raises."""

    def lower(self):
        raise RuntimeError("boom-lower")


class _EvilStripText(str):
    """Text whose strip() returns text with a raising lower()."""

    def strip(self, *args, **kwargs):
        return _EvilLowerText("sqlite")


class _EvilStripValue:
    def __str__(self):
        return _EvilStripText(" SQLite ")


@pytest.mark.xfail(strict=True, reason="audit defect: strip() returning a non-text crashes the check")
def test_strip_returning_non_text_counts_as_missing_not_crash():
    """Bug: a strip() returning an int crashed the check (AttributeError
    on .lower()) instead of counting the value as missing. The module
    promises messy input names a missing setting, never crashes."""
    result = problems(NS(backend=_BadStripValue(), db_path=":memory:"), environ={})
    text = _joined(result)
    # Unreadable backend text counts as empty, i.e. the hosted selection.
    assert "board_url" in text
    assert "agent" in text


@pytest.mark.xfail(strict=True, reason="audit defect: strip() returning text with a raising lower() crashes the check")
def test_strip_returning_text_with_raising_lower_does_not_crash():
    """Bug: a strip() returning text whose lower() raises propagated out
    of the check. The value reads as the sqlite backend once normalised
    to plain text, so a :memory: database is clean."""
    assert problems(NS(backend=_EvilStripValue(), db_path=":memory:"), environ={}) == []


# --- sqlite: symlink loops ----------------------------------------------------


def _symlink_loop(link):
    try:
        os.symlink(link, link)
    except OSError:
        pytest.skip("symlinks are not available on this platform")
    if getattr(os.stat(link, follow_symlinks=False), "st_mode", None) is None:
        pytest.skip("cannot stat a symlink here")
    try:
        os.stat(link)
    except OSError as exc:
        if exc.errno != errno.ELOOP:
            pytest.skip("symlink loops do not raise ELOOP here")
    else:
        pytest.skip("symlink loop did not raise ELOOP here")


@pytest.mark.xfail(strict=True, reason="audit defect: symlink-loop db_path passes as usable")
def test_sqlite_symlink_loop_path_is_reported(tmp_path):
    """Bug: a db_path that is a symlink loop passed as usable.

    pathlib reports a looped path as simply missing, and its parent folder
    is writable, but no file can ever be created through the loop.
    """
    loop = tmp_path / "loop.db"
    _symlink_loop(loop)
    result = problems(NS(backend="sqlite", db_path=str(loop)), environ={})
    text = _joined(result)
    assert "db_path" in text
    assert "loop" in text


@pytest.mark.xfail(strict=True, reason="audit defect: sqlite path under a symlink loop passes as usable")
def test_sqlite_path_under_a_symlink_loop_is_reported(tmp_path):
    """Bug: same for a database path under a looped folder link."""
    loop = tmp_path / "loopdir"
    _symlink_loop(loop)
    result = problems(
        NS(backend="sqlite", db_path=str(loop / "board.db")), environ={}
    )
    assert "db_path" in _joined(result)


# --- github: names the backend quotes verbatim must be usable names -----------


@pytest.mark.xfail(strict=True, reason="audit defect: github board_url with a port parses the port as owner and passes")
def test_github_board_url_with_port_is_reported():
    """Bug: https://github.com:443/o/r passed with owner ':443'.

    The factory and backend quote the parsed owner verbatim into the API
    path, so the port segment becomes the owner and every call 404s.
    """
    result = problems(
        _github(owner="", repo="", board_url="https://github.com:443/owner1/repo1"),
        environ=ENV,
    )
    assert "owner" in _joined(result)


@pytest.mark.parametrize(
    "suffix", ["?tab=readme", "#readme", "?tab=readme/issues", ".git"]
)
@pytest.mark.xfail(strict=True, reason="audit defect: github board_url repo piece with query/fragment/.git suffix passes")
def test_github_board_url_with_query_fragment_or_dot_git_is_reported(suffix):
    """Bug: a repo piece carrying '?tab=...', '#...' or a '.git' suffix
    passed; the backend quotes it verbatim ('repo1.git', 'repo1%3Ftab...')
    and every API call 404s."""
    result = problems(
        _github(
            owner="",
            repo="",
            board_url="https://github.com/owner1/repo1" + suffix,
        ),
        environ=ENV,
    )
    assert "repo" in _joined(result)


@pytest.mark.parametrize("repo", ["repo1.git", "repo1?tab=readme", "repo1#readme", "repo 1"])
@pytest.mark.xfail(strict=True, reason="audit defect: github repo field with a .git/query/fragment/whitespace suffix passes")
def test_github_repo_field_with_unusable_suffix_is_reported(repo):
    """Bug: the same unusable repo pieces via the repo field passed."""
    result = problems(_github(repo=repo), environ=ENV)
    assert "repo" in _joined(result)


@pytest.mark.parametrize("owner", ["own/er1", "own er1", ":owner1"])
@pytest.mark.xfail(strict=True, reason="audit defect: github owner field with slash/whitespace/leading ':' passes")
def test_github_owner_field_with_unusable_text_is_reported(owner):
    """Bug: an owner holding a slash, whitespace or a leading ':' (the
    shape a port or ssh URL parses into) passed, and is quoted verbatim
    into the API path."""
    result = problems(_github(owner=owner), environ=ENV)
    assert "owner" in _joined(result)


@pytest.mark.xfail(strict=True, reason="audit defect: explicit owner beside a slug-form repo passes, quoted whole by the backend")
def test_github_explicit_owner_with_slug_form_repo_is_reported():
    """Bug: owner='me' with repo='other/repo1' passed.

    The check silently re-split the slug, but the factory only splits a
    slug when no owner is set and the backend only re-splits when the
    owner is empty, so the slug is quoted whole into the API path.
    """
    result = problems(_github(owner="me", repo="other/repo1"), environ=ENV)
    assert "repo" in _joined(result)


# --- guards: honest negatives (passed before and after the fixes) -------------


def test_guard_plain_github_url_and_slug_repo_stay_clean():
    """Guard: the ordinary forms the fixes must not disturb stay clean."""
    assert (
        problems(
            _github(owner="", repo="", board_url="https://github.com/owner1/repo1"),
            environ=ENV,
        )
        == []
    )
    assert problems(_github(owner="", repo="owner1/repo1"), environ=ENV) == []


def test_guard_writable_existing_sqlite_file_and_default_path_stay_clean(tmp_path, monkeypatch):
    """Guard: a writable existing file, and a default path whose folder
    can be created in the current folder, are not problems."""
    db_file = tmp_path / "board.db"
    db_file.write_text("", encoding="utf-8")
    assert problems(NS(backend="sqlite", db_path=str(db_file)), environ={}) == []
    work = tmp_path / "work"
    work.mkdir()
    monkeypatch.chdir(work)
    assert problems(NS(backend="sqlite"), environ={}) == []


def test_guard_uppercase_github_host_is_flagged_not_silently_ok():
    """Guard (honest negative): an uppercase GitHub host in board_url is
    flagged as missing owner/repo rather than passing. The factory parses
    the host the same case-sensitive way, so flagging is the safe verdict;
    no fix here, recorded as probed."""
    result = problems(
        _github(owner="", repo="", board_url="https://GitHub.com/owner1/repo1"),
        environ=ENV,
    )
    text = _joined(result)
    assert "owner" in text
    assert "repo" in text
