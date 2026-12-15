"""Colon-attached ``READY:``/``LANDED:`` notes must parse their branch and sha.

Row t_261215072311a3d889 (SL-GOAL study git9, fill2 cycle506). Test-only
carrier, same landed shape as ``tests/test_git9_routing_nan_cost_1215.py:3-11``
(2026-12-15): this brief has no FILES section, so ``files_of`` returns
``[]`` (measured 2026-12-15, ``superleader/files_disjoint.py:405-414``) and
a ``superleader/`` edit risks the out-of-FILES rejection that seat drew
last cycle - the fix rides here as the READY-PATCH below for the lead to
land. DECIDED: no separate gates or study file is committed (local
``GATES.md`` used during the run only); tools/test_study_door.py does not
exist in this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY
note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``_kind_of`` already recognises the
  colon spellings ``READY:`` and ``LANDED:`` (``superleader/ready_note.py:96-99``,
  read 2026-12-15) and colon+space is pinned green
  (``tests/test_ready_note_edge.py:138-147``, 2026-12-15). Gap: ``parse``
  splits the raw note and assumes ``parts[0]`` is the bare kind token
  (``superleader/ready_note.py:122-128``, 2026-12-15), so the attached
  spelling ``READY:main abcdef1`` - kind recognised, branch/sha shifted
  by one token - yields branch ``abcdef1`` and sha ``None``. Flagged
  unscanned 2026-12-15 at ``tests/test_git16_routing_nan_cost_1215.py:230-232``
  ("colon-attached READY parsing"); no existing test sends it (grep
  2026-12-15: ``test_ready_note_edge.py`` pins only colon+space).
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``READY:main abcdef1`` -> kind READY, branch ``abcdef1``, sha ``None``;
  ``READY: main abcdef1`` and ``READY main abcdef1`` -> branch ``main``,
  sha ``abcdef1``; same shift for ``LANDED:feat deadbeef1``, for a tab
  separator, for a leading BOM, and for ``latest_ready`` (branch
  ``2222222``, sha ``None`` for ``READY:new 2222222``). Controls green
  2026-12-15: ``READY:`` alone -> branch/sha ``None``; ``SEEN:hello`` /
  ``FIX:broken`` -> kind only. Baseline 2026-12-15:
  ``test_ready_note.py`` + ``test_ready_note_edge.py`` +
  ``test_ready_note_hardening.py`` = 36 passed.
- PLAN: (1) this test file first, watch the attached pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and the three ready_note suites pass;
  (3) revert ``superleader/ready_note.py`` so the branch stays test-only
  and the ``xfail(strict=True)`` marks keep the suite green; (4) checker
  sub-agent runs the full suite.
- DONE-10/10: anchors pass now (plain, colon+space, tab-after-colon,
  bare ``READY:``, SEEN:/FIX: attached, ``latest_ready`` colon+space);
  the attached READY/LANDED/latest pins fail red now and pass green
  with the patch; full suite green; committed diff is this file only
  (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/ready_note.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/ready_note.py
    +++ b/superleader/ready_note.py
    @@ parse, ready_note.py:123-124
             parts = note.strip().lstrip("\ufeff").strip().split()
    -        # parts[0] is the kind token
    +        # parts[0] is the kind token, possibly colon-attached ("READY:main")
    +        if parts and parts[0].startswith(kind + ":"):
    +            attached = parts[0][len(kind) + 1:]
    +            parts = [kind] + ([attached] if attached else []) + parts[1:]
             if len(parts) >= 2:
                 branch = parts[1]
             if len(parts) >= 3:
                 sha = parts[2]

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - split the attached ``KIND:`` prefix off ``parts[0]`` inside
   ``parse``, re-inserting the bare kind token so branch/sha indices
   stay aligned (patch above): ``_kind_of`` already accepts ``READY:`` /
   ``LANDED:`` (``ready_note.py:96-99``, 2026-12-15), so ``parse`` must
   hand back the branch/sha for that accepted spelling instead of
   shifting by one token. ``latest_ready`` (``ready_note.py:133-171``,
   2026-12-15) delegates to ``parse``, so one fix site repairs both;
   colon+space (attached ``""`` -> token replaced by the bare kind),
   plain, tab and BOM forms are unchanged.
2. Make ``_kind_of`` reject the colon-attached spelling - rejected:
   colon forms are a pinned contract (``test_ready_note_edge.py:138-147``,
   2026-12-15) and ``SEEN:``/``FIX:`` attached spellings are the normal
   writer output (``ready_note.py:68-81,100-103``, 2026-12-15); silently
   dropping a READY note loses the branch a lander must act on.
3. Rewrite ``parse`` with one regex for the whole line - rejected:
   larger blast radius than the token fix, duplicates the BOM/tab/split
   behaviour pinned across ``test_ready_note_edge.py:121-147``
   (2026-12-15) for no measured gain.
4. Change the writer ``ready()`` to emit the colon spelling - rejected:
   readers must parse notes already posted in either spelling (2026-12-15);
   the writer already emits the plain form (``ready_note.py:48-65``)
   and is not the broken side.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 7 failed, 2 passed (the 7 attached pins: 5 READY
spellings, LANDED, ``latest_ready``; branch/sha shifted by one token).
With the READY-PATCH temporarily applied: 45 passed under
``--runxfail`` (this file's 9 + the three ready_note suites' 36). The
first temp-applied draft dropped the kind token instead of re-inserting
it and failed 9 - the temp-apply check caught that index bug before
this carrier was written around the corrected patch; patch then
reverted (``git checkout -- superleader/ready_note.py``), leaving this
file only. Normal mode on the shipped branch: this file 2 passed,
7 xfailed. Full-suite CHECK result is stated on the row note / commit
from the checker sub-agent's own ``pytest -q`` run (2026-12-15).
"""

import pytest

from superleader import ready_note
from superleader.files_disjoint import files_of

_XFAIL = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: ready_note.parse must strip attached KIND: from "
           "parts[0] so READY:main/LANDED:feat yield branch+sha",
)


def test_anchor_recognised_forms_still_parse():
    """Anchor (passes now): plain, colon+space, tab-after-colon, bare
    ``READY:``, and attached SEEN:/FIX: (no branch/sha by design)."""
    assert ready_note.parse("READY main abcdef1")["branch"] == "main"
    assert ready_note.parse("READY main abcdef1")["sha"] == "abcdef1"
    r = ready_note.parse("READY: main abcdef1")
    assert (r["kind"], r["branch"], r["sha"]) == ("READY", "main", "abcdef1")
    r = ready_note.parse("READY:\tmain abcdef1")
    assert (r["kind"], r["branch"], r["sha"]) == ("READY", "main", "abcdef1")
    r = ready_note.parse("LANDED: feat deadbeef1")
    assert (r["kind"], r["branch"], r["sha"]) == ("LANDED", "feat", "deadbeef1")
    r = ready_note.parse("READY:")
    assert (r["kind"], r["branch"], r["sha"]) == ("READY", None, None)
    for note, kind in (("SEEN:hello", "SEEN"), ("FIX:broken", "FIX")):
        r = ready_note.parse(note)
        assert (r["kind"], r["branch"], r["sha"]) == (kind, None, None)
    found = ready_note.latest_ready([{"note": "READY: new 2222222"}])
    assert (found["branch"], found["sha"]) == ("new", "2222222")


def test_anchor_brief_without_files_section_claims_no_files():
    """Anchor: measured 2026-12-15 - this brief shape has no FILES
    section, so files_of == [] (the ground for the carrier DECIDED)."""
    brief = ("## Intent\nx\n\n## CHANGE ONLY\n"
             "Your one assigned study: audit one module.\n")
    assert files_of(brief) == []


@_XFAIL
@pytest.mark.parametrize("note", [
    "READY:main abcdef1",
    "READY:main\tabcdef1",
    "\ufeffREADY:main abcdef1",
    "READY:feat/x abcdef1",
    "READY:main abcdef1 extra",
])
def test_colon_attached_ready_parses_branch_and_sha(note):
    """FOUND BUG: ``READY:main abcdef1`` shifts branch/sha by one token.

    ``_kind_of`` accepts the attached spelling but ``parse`` assumes
    ``parts[0]`` is the bare kind, so the sha lands in ``branch`` and
    ``sha`` is ``None`` (or the trailing extra token).
    """
    r = ready_note.parse(note)
    assert r["kind"] == "READY"
    assert r["branch"] == note.split()[0].split(":", 1)[-1].strip("\ufeff")
    assert r["sha"] == "abcdef1"


@_XFAIL
def test_colon_attached_landed_parses_branch_and_sha():
    """FOUND BUG: same one-token shift for ``LANDED:feat deadbeef1``."""
    r = ready_note.parse("LANDED:feat deadbeef1")
    assert (r["kind"], r["branch"], r["sha"]) == ("LANDED", "feat", "deadbeef1")


@_XFAIL
def test_latest_ready_reads_colon_attached_note():
    """FOUND BUG: ``latest_ready`` inherits the shift via ``parse`` -
    it reports branch ``2222222`` and sha ``None`` for
    ``READY:new 2222222``, so a lander acts on the wrong branch."""
    found = ready_note.latest_ready([{"note": "READY:new 2222222"}])
    assert (found["branch"], found["sha"]) == ("new", "2222222")
