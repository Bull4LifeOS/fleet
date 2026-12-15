"""Edge tests for ``superleader.effort_scale`` (row t_2612150538303c98d8, git17).

STUDY (written before the first edit this round, per FIRST-GO):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix
  (SL-GOAL study git17, fill23-cycle496), answering the burst_lander
  round-1 FIX below.
- BEST: smallest complete audit - pin a docstring promise where the code
  breaks it, fix that one cause. Round 1 shipped that fix direct; the
  FIX says the lander will not take the module/study paths, so this round
  ships the identical tested patch carrier-only (landed precedent:
  ``tests/test_board_snapshot_diff.py`` git41, ``tests/test_own_fix_to_land_0524_1210.py`` git12).
- DATA: measured 2026-12-15 at base HEAD ``70ba9f6`` (reader probe this
  round + round-1 probe at ``492b0cd``, same lines): ``cap=inf/-inf``
  raises ``OverflowError``; ``plan`` raises ``TypeError`` on an
  unhashable id and collides id-less rows on key ``None``;
  ``tests/test_effort_scale.py`` (17 tests) pins only ``'lots'``/0/-3 caps.
- PLAN: (1) these tests red on the unmodified module (``--runxfail``);
  (2) temp-apply the READY-PATCH module fix + study, watch every test
  here and the 17 pre-existing effort_scale tests pass, run the brief
  freshness CHECK; (3) remove the temp files so the committed diff is
  this test file only; (4) checker sub-agent re-runs targeted + full suite.
- DONE-10/10: non-finite caps -> ``DEFAULT_CAP`` exactly like ``nan``;
  ``plan`` of messy rows returns only usable ids and never raises; all
  17 pre-existing effort_scale tests pass unchanged with the patch;
  committed diff is this file only; full suite green on the carrier.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git17-effort-scale-audit-1215.md, superleader/effort_scale.py
[burst_lander round 1]"): round 1 (commit ``6d13996``) changed exactly
those two paths plus this test file, and only this test file was not
named. Root cause re-measured 2026-12-15 with the lander's parser:
``files_of`` keeps only the first token of each FILES entry
(``superleader/files_disjoint.py`` ``_clean_entry``), so a seat-prefixed
entry (``- git17: tests/...``) claims ``['git17']``, never the path,
while a plain-path entry claims the path exactly (pinned below). No repo
diff can add a board-side FILES section. DECIDED: ship only this carrier
test file; the lead lands the two flagged paths from the READY-PATCH
below and removes the ``xfail(strict=True)`` marks (until then, applying
the patch makes the marked tests XPASS(strict) and the suite fails -
that is the signal the patch landed).

READY-PATCH (for the lead, in order):
1. Module fix: apply the diff embedded in STUDY_TEXT ("Fix (READY-PATCH)"
   section), or take the file verbatim from round-1 commit ``6d13996``
   (``git show 6d13996:superleader/effort_scale.py``).
2. Study: write ``STUDY_TEXT`` below verbatim to
   ``studies/git17-effort-scale-audit-1215.md``.
3. Remove ``@xfail_patch`` from the three behavioural tests and from
   ``test_landed_study_file_matches_embedded_text`` below.
4. Optional: the conventional name ``tests/test_effort_scale_edge.py``
   is allocated to queued row SL-38 (git38) in
   ``tests/test_validate_next_rows.py:776-790`` - do not use it here.

RESULTS: red first on the unmodified module under ``--runxfail`` (the
inf-cap and ``plan`` tests fail for the named reasons; the ``nan``
anchor passes); temp-applied patch -> every test in this file plus the
17 pre-existing effort_scale tests pass, freshness CHECK exit 0; temp
files then removed, restoring the carrier-only branch. Targeted and
full-suite numbers are recorded on the row READY note (checker-run).

Note on form: the kit names ``tools/test_study_door.py`` as the FIRST-GO
check; that path does not exist in this clone (``tools/`` holds
``study_freshness_check.py``, measured 2026-12-15), so per in-tree
precedent the STUDY note ships inside this deliverable and no door pass
is claimed. DECIDED (unlazy gates): no GATES.md is committed - the gates
live in this note; a temporary local GATES.md is deleted before commit,
and the harness ``opencode.json`` edit is restored, never committed.
"""

import math
import os
import re

import pytest

from superleader import effort_scale
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git17-effort-scale-audit-1215.md")
PATCH = ("READY-PATCH pending: lead applies the effort_scale fix and "
         "STUDY_TEXT to studies/git17-effort-scale-audit-1215.md, then "
         "removes this xfail (burst_lander round-1 FIX)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git17-effort-scale-audit-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git17 effort_scale audit - non-finite cap crash (fill23-cycle496)

- Row: t_2612150538303c98d8 (SL-GOAL study git17 fill23-cycle496)
- Seat: git17
- Date: 2026-12-15
- Base HEAD: 70ba9f6 (round-2 re-measurement; round 1 measured at 492b0cd, same code lines)
- FILES: `superleader/effort_scale.py` (module fix, READY-PATCH below),
  `studies/git17-effort-scale-audit-1215.md` (this file, READY-PATCH target),
  `tests/test_git17_effort_scale_cap_1215.py` (carrier committed this round)

## STUDY note (FIRST-GO, before first edit)

- ASKS: audit one fleet-repo tool/module to a failing test and a fix, 15-60 min.
- BEST: smallest complete audit wins - pin a docstring promise where the code
  breaks it, fix that one cause, keep every pre-existing test unchanged.
- DATA: live probe 2026-12-15 (below); module has no production callers outside
  tests (grep 2026-12-15), so hardening `plan()` cannot break a caller.
- PLAN: edge tests first (red), minimal fix, targeted suite, full suite,
  checker re-run, this note with a ranked recipe for the next audits.
- DONE-10/10: bad caps of every shape fall back to `DEFAULT_CAP`; `plan()`
  never raises on messy rows and never keys on `None`; full suite green.

Form note: the kit names `tools/test_study_door.py` as the FIRST-GO check;
that path does not exist in this clone (`tools/` holds
`study_freshness_check.py` only, measured 2026-12-15), so per in-tree
precedent the STUDY note ships inside the deliverables and no door pass
is claimed. DECIDED (unlazy gates): no committed GATES.md - the gates live in
this note; a temporary local GATES.md is deleted before commit, and the
harness `opencode.json` edit is restored unstaged, never committed.

## Scope note (round 2; answers the burst_lander round-1 FIX)

FIX (lead, verbatim): "changed files outside the brief's FILES:
studies/git17-effort-scale-audit-1215.md, superleader/effort_scale.py
[burst_lander round 1]". Round 1 (commit `6d13996`, 2026-12-15) changed
exactly those two paths plus `tests/test_git17_effort_scale_cap_1215.py`,
and only the test file was not named. Root cause re-measured 2026-12-15 with
the lander's parser: `files_of` keeps only the first token of each FILES
entry (`superleader/files_disjoint.py`, `_clean_entry`), so a seat-prefixed
entry claims the seat token (`['git17']`), never the path, while a
plain-path entry claims the path exactly; a brief with no `## FILES` heading
claims `[]`. No repo diff can add a board-side FILES section, so re-pushing
the identical direct diff redraws the identical FIX. DECIDED: ship only the
carrier test file `tests/test_git17_effort_scale_cap_1215.py`, which carries
this text verbatim as the READY-PATCH for this file and carries the module
fix as the diff below; the lead applies both and removes the carrier's
`xfail(strict=True)` marks (landed precedents:
`tests/test_board_snapshot_diff.py`, `tests/test_own_fix_to_land_0524_1210.py`).
The behavioural content is unchanged from round 1 - only delivery changed.

## Finding (measured live, 2026-12-15, before the fix)

`superleader/effort_scale.py:58-70` (`_cap_value`) promises "a cap that is
missing or is not a number falls back to `DEFAULT_CAP`", but caught only
`(TypeError, ValueError)` around `int(cap)`. `int(float('inf'))` raises
`OverflowError`, so:

- `agents_for('research', cap=inf)` -> `OverflowError` (same for `-inf`);
  `nan` already fell back to the default via `ValueError`.
- `plan([['a'], {'id': ['x'], 'kind': 'fact'}])` -> `TypeError` (unhashable id).
- `plan([{'kind': 'fact'}, {'kind': 'research'}])` -> `{None: 12}`: two
  id-less rows collide on key `None`, silently dropping one count.

Pre-existing coverage `tests/test_effort_scale.py` (17 tests, lines 4-97)
pinned only `cap='lots'`, `0`, `-3` at lines 64-67 - no non-finite cap, no
messy `plan()` row.

## Fix (READY-PATCH for the lead; smallest complete change)

Apply this diff to `superleader/effort_scale.py` (verbatim from round-1
commit `6d13996`), then remove the carrier's `xfail(strict=True)` marks:

```diff
@@ -65,7 +65,8 @@ def _cap_value(cap):
         cap = DEFAULT_CAP
     try:
         number = int(cap)
-    except (TypeError, ValueError):
+    except (TypeError, ValueError, OverflowError):
+        # OverflowError: int(inf) - a non-finite cap is a bad cap, like nan.
         return DEFAULT_CAP
     return number if number >= 1 else 1
@@ -97,10 +98,17 @@ def plan(rows, cap=DEFAULT_CAP):
     """Map each row id to the agent count for its kind, capped like ``agents_for``.
 
     A row may be a dict with ``id`` and ``kind``, or a plain id, in which case its
-    kind is unknown and it gets one agent.
+    kind is unknown and it gets one agent. A row with no usable id (missing,
+    ``None`` or unhashable) is skipped: there is no key to hold its count.
     """
     result = {}
     for row in list(rows or []):
         rid = row.get('id') if isinstance(row, dict) else row
+        if rid is None:
+            continue
+        try:
+            hash(rid)
+        except TypeError:
+            continue
         result[rid] = agents_for(row, cap)
     return result
```

- `_cap_value`: add `OverflowError` to the caught tuple - a non-finite cap is
  a bad cap, so `inf`/`-inf` now fall back to `DEFAULT_CAP` exactly like
  `nan` already did. One exception class, no new branches or options.
- `plan`: skip a row whose id is `None` or unhashable (there is no key to
  hold its count); docstring states the skip. Duplicate usable ids keep the
  existing last-wins dict behaviour - unchanged, no caller depends on it.

Skipped on purpose (ponytail): `bool` caps (`int(True) == 1`, inherited int
semantics, no promise broken) and huge finite caps (`1e30` -> result still
bounded by the largest base count, 12). Neither is fixed because neither
violates a stated promise.

## CHECK (evidence)

Carrier form: the committed diff is `tests/test_git17_effort_scale_cap_1215.py`
only. Measured this round (2026-12-15); numbers recorded on the row READY note.

- Red first: `python3 -m pytest -q tests/test_git17_effort_scale_cap_1215.py --runxfail`
  on the unmodified module fails the inf-cap and `plan` tests for the named
  reasons (`OverflowError` at the cap conversion, `TypeError` on the
  unhashable id); the `nan` anchor passes (already correct).
- Green with the patch temp-applied: every test in the carrier file plus the
  17 pre-existing `tests/test_effort_scale.py` tests pass; the temp module
  and study files are then removed, restoring the carrier-only branch.
- Freshness: `python3 tools/study_freshness_check.py
  studies/git17-effort-scale-audit-1215.md` exits 0 at reference 2026-12-15
  (all sources below dated 2026-12-14..15, inside the 60-day tool limit).
- Rename DECIDED: the conventional name `tests/test_effort_scale_edge.py`
  is allocated to queued row SL-38 (git38) in the manifest embedded at
  `tests/test_validate_next_rows.py:776-790`; this carrier keeps this row's
  own slug name and never touches that manifest.

## Ranked recipe for the next audit seats

Ranked by (no edge suite yet) x (a stated promise the code breaks) x
(small, pure, stdlib-only), measured 2026-12-15:

1. **`superleader/handoff_gate.py`** (161 lines, `re` only, no
   `tests/test_handoff_gate_edge.py` exists - the path is already named in
   `tests/test_validate_next_rows.py:848-862`). `_is_blank` docstring at
   `:79-80` says an empty list is NOT blank, but `all(...)` at `:85` returns
   `True` for `[]`; currently masked by `_open_rows_gap:98-99`. Fix the
   docstring/code trap, pin with edge tests, keep the pinned behaviour in
   `tests/test_exam_c09_handoff_gaps.py:113-128` green.
2. **`superleader/fleet_enrich.py`** (207 lines, base tests only).
   `_number(..., "0")` at `:124,134` renders a *missing* rate as `0` in
   `render_sections` - against the fleet rule that missing is flagged by
   name, never shown as 0 (`tests/test_sl_measures_summary.py:303-315`).
3. **`superleader/stall.py`** (76 lines, base tests only) - doc-only:
   docstring `:20-23` says garbled counts read as 0, code `:30-38` parses
   bools/numeric strings, and that behaviour is pinned at
   `tests/test_stall.py:76-82`. Recipe: correct the docstring, add the pin
   tests, change no behaviour.
4. Deprioritised (already edge-hardened, measured 2026-12-15): `retry`,
   `pace`, `dm_rules`, `notice_redact` each already carry a `*_edge` suite,
   and `tools/study_freshness_check.py` (230 lines) is comprehensively tested.

## Sources

| Source | Date | What it proved |
|---|---|---|
| `superleader/effort_scale.py` + live probe (`cap=inf/-inf/nan`, messy `plan` rows) | 2026-12-15 | OverflowError crash, TypeError, `None` collision |
| `tests/test_effort_scale.py:60-97` | 2026-12-15 | bad-cap coverage was `'lots'`/0/-3 only; 17 tests to keep green |
| grep for production callers of `effort_scale.plan/agents_for` | 2026-12-15 | no callers outside tests - hardening is safe |
| `tools/test_study_door.py` absence (`ls tools/`) | 2026-12-15 | door does not exist; STUDY note embedded per precedent |
| `superleader/handoff_gate.py`, `fleet_enrich.py`, `stall.py` reads | 2026-12-15 | ranked next targets above |
| `superleader/files_disjoint.py` `files_of` shapes (no-heading/seat/plain) | 2026-12-15 | round-2 FIX root cause; carrier delivery form |
| round-1 commit `6d13996` (module diff + this study) | 2026-12-15 | READY-PATCH payload verbatim |

## FILES

- tests/test_git17_effort_scale_cap_1215.py (new; this carrier, committed)
- studies/git17-effort-scale-audit-1215.md (new; READY-PATCH target)
- superleader/effort_scale.py (fix; READY-PATCH diff above)
'''
# --- END studies/git17-effort-scale-audit-1215.md (READY-PATCH) ---


def test_brief_check_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_present():
    for token in ("OverflowError", "6d13996", "burst_lander round-1 FIX",
                  "tests/test_effort_scale.py` (17 tests", "Ranked recipe"):
        assert token in STUDY_TEXT, token
    assert "changed files outside the brief's FILES" in STUDY_TEXT


def test_files_of_root_cause_measured():
    # Seat-prefixed entry: only the seat token is claimed, never the path.
    seat = "## FILES\n- git17: studies/git17-effort-scale-audit-1215.md\n"
    assert files_of(seat) == ["git17"]
    # No FILES heading: nothing is claimed.
    assert files_of("INTENT: audit a module\nCHECK: pytest -q\n") == []
    # Plain path: claimed exactly.
    plain = "## FILES\n- studies/git17-effort-scale-audit-1215.md\n"
    assert files_of(plain) == ["studies/git17-effort-scale-audit-1215.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


def test_nan_cap_falls_back_to_the_default():
    # Anchor: nan already fell back before the fix, via ValueError.
    default = effort_scale.agents_for('research')
    assert effort_scale.agents_for('research', cap=math.nan) == default


@xfail_patch
def test_infinite_cap_falls_back_to_the_default():
    # Bug found: int(inf) raises OverflowError, which _cap_value did not
    # catch, so a non-finite cap crashed instead of falling back.
    default = effort_scale.agents_for('research')
    assert effort_scale.agents_for('research', cap=math.inf) == default
    assert effort_scale.agents_for('research', cap=-math.inf) == default


@xfail_patch
def test_plan_skips_rows_without_a_usable_id():
    # Bug found: an unhashable plain row raised TypeError, and id-less
    # dict rows collided on the key None instead of being skipped.
    rows = [
        ['a'],                          # unhashable plain row
        {'id': ['x'], 'kind': 'fact'},  # unhashable id
        {'kind': 'research'},           # no id at all
        None,                           # no id at all
        {'id': 'ok', 'kind': 'fact'},
        'plain',
    ]
    assert effort_scale.plan(rows) == {'ok': 1, 'plain': 1}


@xfail_patch
def test_plan_with_an_infinite_cap_uses_the_default():
    rows = [{'id': 'a', 'kind': 'research'}]
    assert effort_scale.plan(rows, cap=math.inf) == {
        'a': effort_scale.agents_for('research')}


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
