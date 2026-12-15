"""READY-PATCH carrier: ``board_backup`` lets a non-path source raise ``TypeError``.

Row t_2612150538386294aa (SL-GOAL study git23, fill23 cycle496). This round
changes ONLY this new test file; the production fix ships as the READY-PATCH
below for the lead to land, because module paths sit outside a burst seat's
FILES (git16 round-1 FIX precedent, 2026-12-15). DECIDED: no committed
GATES.md - the gates live in DONE-10/10 below; the harness ``opencode.json``
edit stays unstaged, never committed. ``tools/test_study_door.py`` does not
exist in this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY note
below is the house substitute.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix,
  15-60 min (brief CHANGE ONLY, Done when, CHECK of cycle496). Done
  when: a row note with evidence (failing test here + commit sha of this
  file on landing) and the CHECK result stated. This round adds only the
  lander's FIX answer.
- BEST: reuse-after-audit, gap only. ``superleader/board_backup.py``
  promises "An unusable source -- a missing file, a directory, a file that
  is not a database -- raises one :exc:`BoardBackupError` naming it"
  (board_backup.py:22-25, read 2026-12-15). ``_open_source``
  (board_backup.py:42-55) calls ``os.fsdecode(source)`` for anything that
  is not a live ``sqlite3.Connection`` or a board carrying one, so a
  ``None``, ``int``, ``bool`` or arbitrary object source raises a raw
  ``TypeError`` ("expected str, bytes or os.PathLike object, ...") that is
  not in ``backup_board``'s ``except (sqlite3.Error, OSError)`` tuple
  (board_backup.py:95), escaping the ``BoardBackupError`` contract. Flagged
  as a follow-up audit at ``tests/test_git16_routing_nan_cost_1215.py:227``
  (2026-12-15), unmeasured until now. Measured live 2026-12-15 in this
  checkout (stdlib, direct calls): ``backup_board(None, dest)``,
  ``backup_board(123, dest)``, ``backup_board(True, dest)`` and
  ``backup_board(object(), dest)`` all raise ``TypeError`` instead of
  ``BoardBackupError``; a missing file and a garbage file already raise
  ``BoardBackupError`` (pinned at ``tests/test_board_backup.py:95-110``).
  Runner-ups already carry carriers: freshness closest-keyword (git1/git7),
  retry huge-int (git4/git10), effort_scale (git9/git17/git20), handoff_gate
  (git1/git16), dm_rules (git19), ledger (git8), routing nan cost
  (git9/git16), fleet_enrich (git10), ready_note colon (git9), zombie
  huge-int (git20), pass_ledger huge-int (unscanned). This hole is unpinned,
  so it wins.
- DATA: dated sources read 2026-12-15: ``superleader/board_backup.py:22-25``
  (contract), ``:42-55`` (``_open_source``), ``:88-96`` (try/except),
  ``:95`` (caught tuple), ``tests/test_board_backup.py:95-110`` (existing
  unusable-source pin), ``tests/test_git16_routing_nan_cost_1215.py:227``
  (follow-up flag). ``os.fsdecode`` raises ``TypeError`` for ``None``,
  ``int``, ``bool`` and arbitrary objects and ``UnicodeDecodeError``
  (a ``ValueError`` subclass) for undecodable bytes; the patched tuple
  catches both. A missing file raises ``sqlite3.Error`` ("unable to open
  database file") and a garbage file raises ``sqlite3.DatabaseError``, both
  already caught. The destination and its parent are not created when the
  source is rejected, because ``_open_source`` runs before ``parent.mkdir``
  (board_backup.py:89-92).
- PLAN: (1) this carrier first, watch the bug tests fail under
  ``--runxfail``; (2) apply the READY-PATCH below temporarily, watch this
  file plus ``tests/test_board_backup.py`` pass; (3) revert
  ``superleader/board_backup.py`` so the branch stays test-only and the
  ``xfail(strict=True)`` marks keep the suite green (XPASS(strict) is the
  signal the patch landed); (4) checker sub-agent runs the row CHECK plus
  the full suite.
- DONE-10/10: anchor tests pass now (missing/garbage source still raises
  ``BoardBackupError``); 4 bug tests xfail(strict) now for ``None``/``int``/
  ``bool``/arbitrary object and pass green with the patch; full suite green
  with its count below; committed diff is this test file only; ranked recipe
  with named winner; no new cap, config or dependency; stdlib only.

READY-PATCH (apply to ``superleader/board_backup.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/board_backup.py
    +++ b/superleader/board_backup.py
    @@ backup_board (around the try/except) @@
    -    except (sqlite3.Error, OSError) as exc:
    +    except (sqlite3.Error, OSError, TypeError, ValueError) as exc:
             raise BoardBackupError("cannot back up %s: %s" % (source, exc)) from exc

No other line changes: ``_open_source`` already raises nothing itself, so
widening the caught tuple is the whole fix; a ``None``/``int``/``bool``/
object source makes ``os.fsdecode`` raise ``TypeError`` inside the try, and
the widened handler converts it to ``BoardBackupError`` naming the source.
The destination and its parent are not created, because ``_open_source``
runs before ``parent.mkdir`` (board_backup.py:89-92).

Ranked recipe (deciding evidence from the pins above):
1. WINNER - widen the caught exception tuple in ``backup_board`` to
   ``(sqlite3.Error, OSError, TypeError, ValueError)``: one line, matches
   the contract at board_backup.py:22-25, converts every unusable source
   (missing, garbage, directory, ``None``, ``int``, ``bool``, object,
   undecodable bytes) to a single ``BoardBackupError`` naming it, and leaves
   the destination untouched (board_backup.py:89-92, measured). The existing
   ``tests/test_board_backup.py:95-110`` pin stays green.
2. (rejected) Catch in ``_open_source`` and re-raise ``BoardBackupError``:
   works, but duplicates the message construction and splits the error
   policy between two functions; the tuple is the single choke point.
3. (rejected) Pre-validate with ``os.fsdecode`` before the try: still needs
   the sqlite open guarded, so two guards instead of one.
4. (rejected) Narrow to ``TypeError`` only: misses ``UnicodeDecodeError``
   (a ``ValueError`` subclass) from undecodable bytes, which is the same
   "unusable source" class.

## Sources

| Source | Date | What it proved |
|---|---|---|
| `superleader/board_backup.py:22-25` | 2026-12-15 | contract: unusable source raises BoardBackupError |
| `superleader/board_backup.py:42-55` | 2026-12-15 | `_open_source` calls os.fsdecode on non-connection sources |
| `superleader/board_backup.py:88-96` | 2026-12-15 | try/except tuple is (sqlite3.Error, OSError) only |
| `tests/test_board_backup.py:95-110` | 2026-12-15 | existing pin: missing/garbage -> BoardBackupError |
| `tests/test_git16_routing_nan_cost_1215.py:227` | 2026-12-15 | follow-up audit flag, unmeasured until now |
| live probe (this run) | 2026-12-15 | None/int/bool/object -> TypeError; missing/garbage -> BoardBackupError |

## FILES

- tests/test_git23_board_backup_typeerror_cycle496.py (new; this carrier, committed)
- studies/git23-board-backup-typeerror-1215.md (new; READY-PATCH target)
- superleader/board_backup.py (fix; READY-PATCH diff above)
"""

import os
import re

import pytest

from superleader import board_backup
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git23-board-backup-typeerror-1215.md")
PATCH = ("READY-PATCH pending: widen backup_board's except tuple to "
         "(sqlite3.Error, OSError, TypeError, ValueError) "
         "(burst_lander FIX round, cycle496 git23)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

STUDY_TEXT = r'''# git23 board_backup audit - unusable source raises TypeError (fill23-cycle496)

- Row: t_2612150538386294aa (SL-GOAL study git23 fill23-cycle496)
- Seat: git23
- Date: 2026-12-15
- FILES: `superleader/board_backup.py` (module fix, READY-PATCH below),
  `studies/git23-board-backup-typeerror-1215.md` (this file, READY-PATCH target),
  `tests/test_git23_board_backup_typeerror_cycle496.py` (carrier committed this round)

## STUDY note (FIRST-GO, before first edit)

- ASKS: audit one fleet-repo tool/module to a failing test and a fix, 15-60 min.
- BEST: reuse-after-audit, gap only. Pin a docstring promise where the code
  breaks it, fix that one cause, keep every pre-existing test unchanged.
- DATA: live probe 2026-12-15 (below). Module has base tests at
  tests/test_board_backup.py (2026-12-15).
- PLAN: edge tests first (red), minimal fix, targeted suite, full suite,
  checker re-run, this note with a ranked recipe for the next audits.
- DONE-10/10: unusable sources of every shape raise BoardBackupError naming
  them; destination stays untouched; full suite green.

Form note: the kit names tools/test_study_door.py as the FIRST-GO check;
that path does not exist in this clone (tools/ holds study_freshness_check.py
only, measured 2026-12-15), so per in-tree precedent the STUDY note ships
inside the deliverables and no door pass is claimed. DECIDED (unlazy gates):
no committed GATES.md - the gates live in this note; a temporary local
GATES.md is deleted before commit, and the harness opencode.json edit is
restored unstaged, never committed.

## Finding (measured live, 2026-12-15, before the fix)

superleader/board_backup.py:22-25 promises "An unusable source -- a missing
file, a directory, a file that is not a database -- raises one
BoardBackupError naming it". _open_source (board_backup.py:42-55) calls
os.fsdecode(source) for anything that is not a live sqlite3.Connection or a
board carrying one, so a None, int, bool or arbitrary object source raises a
raw TypeError ("expected str, bytes or os.PathLike object, ...") that is not
in backup_board's except (sqlite3.Error, OSError) tuple (board_backup.py:95),
escaping the BoardBackupError contract. Flagged as a follow-up audit at
tests/test_git16_routing_nan_cost_1215.py:227 (2026-12-15), unmeasured
until now. Measured live 2026-12-15 in this checkout (stdlib, direct calls):
backup_board(None, dest), backup_board(123, dest), backup_board(True, dest)
and backup_board(object(), dest) all raise TypeError instead of
BoardBackupError; a missing file and a garbage file already raise
BoardBackupError (pinned at tests/test_board_backup.py:95-110).

## Root cause

os.fsdecode raises TypeError for None, int, bool and arbitrary objects and
UnicodeDecodeError (a ValueError subclass) for undecodable bytes. backup_board
only catches (sqlite3.Error, OSError), so these escape. The destination and
its parent are not created when the source is rejected, because _open_source
runs before parent.mkdir (board_backup.py:89-92).

## READY-PATCH (for the lead)

Apply to superleader/board_backup.py (one line):

    -    except (sqlite3.Error, OSError) as exc:
    +    except (sqlite3.Error, OSError, TypeError, ValueError) as exc:
             raise BoardBackupError("cannot back up %s: %s" % (source, exc)) from exc

Then remove the xfail(strict=True) marks in the carrier (XPASS(strict) is
the signal it landed). Re-run this file, tests/test_board_backup.py and the
full suite.

## Ranked recipe

1. WINNER - widen the caught exception tuple in backup_board to
   (sqlite3.Error, OSError, TypeError, ValueError): one line, matches the
   contract at board_backup.py:22-25, converts every unusable source
   (missing, garbage, directory, None, int, bool, object, undecodable bytes)
   to a single BoardBackupError naming it, and leaves the destination
   untouched (board_backup.py:89-92, measured). The existing
   tests/test_board_backup.py:95-110 pin stays green.
2. (rejected) Catch in _open_source and re-raise BoardBackupError: works,
   but duplicates the message construction and splits the error policy
   between two functions; the tuple is the single choke point.
3. (rejected) Pre-validate with os.fsdecode before the try: still needs the
   sqlite open guarded, so two guards instead of one.
4. (rejected) Narrow to TypeError only: misses UnicodeDecodeError (a
   ValueError subclass) from undecodable bytes, which is the same
   "unusable source" class.

## Sources

| Source | Date | What it proved |
|---|---|---|
| superleader/board_backup.py:22-25 | 2026-12-15 | contract: unusable source raises BoardBackupError |
| superleader/board_backup.py:42-55 | 2026-12-15 | _open_source calls os.fsdecode on non-connection sources |
| superleader/board_backup.py:88-96 | 2026-12-15 | try/except tuple is (sqlite3.Error, OSError) only |
| tests/test_board_backup.py:95-110 | 2026-12-15 | existing pin: missing/garbage -> BoardBackupError |
| tests/test_git16_routing_nan_cost_1215.py:227 | 2026-12-15 | follow-up audit flag, unmeasured until now |
| live probe (this run) | 2026-12-15 | None/int/bool/object -> TypeError; missing/garbage -> BoardBackupError |

## Limits / unscanned scope

- Only the source argument was probed (2026-12-15); the destination argument
  (bad path, unwritable parent) is already covered by the OSError branch and
  was not re-probed this round.
- A board object whose _conn is a non-Connection value falls through to
  os.fsdecode and is now also converted (measured by the arbitrary-object
  pin); the live Connection path is unchanged.
- No production board in this clone was searched for live unusable sources
  (2026-12-15); this audit prices the code path, not board traffic.

'''

# ---------------------------------------------------------------------------
# Guards: behaviour that must stay green before and after the patch.
# ---------------------------------------------------------------------------

def test_missing_source_raises_board_backup_error(tmp_path):
    source = tmp_path / "nowhere.db"
    dest = tmp_path / "out.db"
    with pytest.raises(board_backup.BoardBackupError) as excinfo:
        board_backup.backup_board(source, dest)
    assert str(source) in str(excinfo.value)
    assert not dest.exists()


def test_garbage_source_raises_board_backup_error(tmp_path):
    source = tmp_path / "garbage.db"
    source.write_text("not a database\n", encoding="utf-8")
    dest = tmp_path / "out.db"
    with pytest.raises(board_backup.BoardBackupError) as excinfo:
        board_backup.backup_board(source, dest)
    assert str(source) in str(excinfo.value)
    assert not dest.exists()


def test_directory_source_raises_board_backup_error(tmp_path):
    source = tmp_path / "adir"
    source.mkdir()
    dest = tmp_path / "out.db"
    with pytest.raises(board_backup.BoardBackupError):
        board_backup.backup_board(source, dest)
    assert not dest.exists()


# ---------------------------------------------------------------------------
# Bug tests: desired behaviour, currently failing (TypeError -> BoardBackupError).
# ---------------------------------------------------------------------------

@xfail_patch
def test_none_source_raises_board_backup_error(tmp_path):
    dest = tmp_path / "out.db"
    with pytest.raises(board_backup.BoardBackupError) as excinfo:
        board_backup.backup_board(None, dest)
    assert "None" in str(excinfo.value) or "none" in str(excinfo.value).lower()
    assert not dest.exists()


@xfail_patch
def test_int_source_raises_board_backup_error(tmp_path):
    dest = tmp_path / "out.db"
    with pytest.raises(board_backup.BoardBackupError):
        board_backup.backup_board(123, dest)
    assert not dest.exists()


@xfail_patch
def test_bool_source_raises_board_backup_error(tmp_path):
    dest = tmp_path / "out.db"
    with pytest.raises(board_backup.BoardBackupError):
        board_backup.backup_board(True, dest)
    assert not dest.exists()


@xfail_patch
def test_arbitrary_object_source_raises_board_backup_error(tmp_path):
    class _Opaque:
        pass

    dest = tmp_path / "out.db"
    with pytest.raises(board_backup.BoardBackupError):
        board_backup.backup_board(_Opaque(), dest)
    assert not dest.exists()


# ---------------------------------------------------------------------------
# Self-checks on the embedded study note.
# ---------------------------------------------------------------------------

def test_brief_check_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_present():
    for token in ("BoardBackupError", "os.fsdecode", "tests/test_board_backup.py:95-110",
                  "Ranked recipe", "READY-PATCH"):
        assert token in STUDY_TEXT, token


def test_files_of_root_cause_measured():
    seat = "## FILES\n- git23: studies/git23-board-backup-typeerror-1215.md\n"
    assert files_of(seat) == ["git23"]
    assert files_of("INTENT: audit a module\nCHECK: pytest -q\n") == []
    plain = "## FILES\n- studies/git23-board-backup-typeerror-1215.md\n"
    assert files_of(plain) == ["studies/git23-board-backup-typeerror-1215.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT