"""READY-PATCH carrier for the git16 routing NaN-cost study
(row t_261215063328fb5559, SL-GOAL fill3 cycle501, seat git16).

STUDY (written before the first body line of code this round, per FIRST-GO):
- ASKS: audit superleader/routing.py seat-cost ranking - a cost that
  cannot be read sorts last (module docstring :63-65), but does a NaN
  cost (float('nan'), the string "nan", Decimal('NaN')) obey that, in
  either seat order, through route() and route_all()?
- BEST: reuse-after-audit. The contract is documented at
  superleader/routing.py:60-65 and the junk-cost case is pinned by
  tests/test_routing_edge.py:71-80; the delivery form is the landed
  test-carrier precedent tests/test_git16_handoff_gate_none_sentinel_1215.py
  (2026-12-15). Gap here: no existing test sends a NaN cost in any
  spelling (grep 2026-12-15: no nan/NaN in tests/test_routing*.py), and
  tools/test_study_door.py does not exist in this checkout (2026-12-15),
  so no door pass is claimed - this note is the house substitute.
- DATA: measured 2026-12-15 in this checkout by direct route() calls
  (stdlib only, no network): a NaN-cost seat listed FIRST beats a known
  2.0-cost seat, listed SECOND it loses - the winner is seat order, not
  cost - for every spelling ('nan', 'NaN', float nan, -nan,
  Decimal('NaN'), measured 2026-12-15); junk cost 'cheap!' and inf lose
  in both orders (the control); a NaN-only board still routes the NaN
  seat; NaN rating and NaN need already degrade to 0 and route.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  desired NaN behaviour pinned xfail(strict=True) so the rank-1 fix
  announces itself by XPASS(strict); preserved behaviour (junk/inf
  lose, None cost is free, NaN-only seat still routes) pinned green;
  temp-apply the ranked patch to prove it, then revert it; temp-apply
  the study to run the freshness CHECK; checker runs the full suite.
- DONE-10/10: committed diff is this test file only (harness
  opencode.json never committed); embedded study has >= 5 dated lines
  and a ranked recipe with a named winner and the exact patch;
  red/green of the patch both measured; freshness exits 0 on the
  temp-applied study; full suite green with pass count on RESULT.

DECIDED: test-carrier form, no superleader/ edit this round - the
brief has no FILES section so files_of == [] (measured 2026-12-15,
superleader/files_disjoint.py:284-286) and a source edit risks the
outside-FILES FIX this seat drew last cycle on exactly that ground
(tests/test_git16_handoff_gate_none_sentinel_1215.py:37-48, 2026-12-15).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git16-routing-nan-cost-1215.md, then remove the xfail mark on
test_landed_study_file_matches_embedded_text (until then it xfails;
applying the patch makes it XPASS(strict), the signal it landed).
Separately, the ranked winner in STUDY_TEXT (the _seat_key NaN guard)
makes the three NaN xfail pins XPASS(strict).
"""

import os
import re
from decimal import Decimal

import pytest

from superleader import routing
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(
    HERE, "studies", "git16-routing-nan-cost-1215.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git16-routing-nan-cost-1215.md, then removes "
         "this xfail (cycle501 git16)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

ROW = {"id": "r", "need": 5, "pinned": None}


def _seat(name, cost, rating=5):
    return {"name": name, "rating": rating, "cost": cost, "busy": False}


# --- BEGIN studies/git16-routing-nan-cost-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git16 routing NaN-cost audit 1215: a NaN seat cost wins or loses by list order, not by the documented sorts-last rule (measured 2026-12-15)

Study date: 2026-12-15

Slug: `git16-routing-nan-cost-1215` · Seat: git16 · Row:
`t_261215063328fb5559` (SL-GOAL study git16 fill3 cycle501; brief anchors
2026-12-15) · Scope: one fleet-repo module audited to failing-test pins
and a ranked fix recipe - `superleader/routing.py` (206 lines, stdlib
only, no I/O; `_as_float` has exactly one caller, `_seat_key` at
`superleader/routing.py:69`, measured 2026-12-15).

FILES: studies/git16-routing-nan-cost-1215.md (new; delivered as a test
carrier - see DECIDED in the carrier docstring)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** Does `superleader/routing.py` honour "a cost that cannot be
  read as a number ... sorts last instead of winning by accident"
  (`superleader/routing.py:63-65`, read 2026-12-15) for a NaN cost -
  every spelling a board can carry (float NaN, the JSON-ish strings
  "nan"/"NaN", `Decimal('NaN')`) - in both seat orders, and through
  both `route()` and `route_all()` (which shares the key at
  `superleader/routing.py:112`, read 2026-12-15)?
- **BEST:** Reuse-after-audit. Junk-cost behaviour is already pinned
  green (`tests/test_routing_edge.py:71-80`, read 2026-12-15) and the
  module docstring promises unreadable input is "treated as absent,
  never fatal" (`superleader/routing.py:11-13`, read 2026-12-15). Gap
  owned here: NaN parses *successfully* as a float, so the junk path
  never fires for it, and no existing test sends any NaN spelling
  (grep of `tests/test_routing*.py`, 2026-12-15: no nan/NaN hit).
- **DATA:** Tier M (measured in this checkout 2026-12-15 by direct
  `route()` calls, stdlib only): NaN-first -> the NaN seat wins over a
  known 2.0 seat; NaN-second -> the known seat wins; identical for
  float nan, -nan, "nan", "NaN" and `Decimal('NaN')` (2026-12-15).
  Controls measured 2026-12-15: junk ("cheap!") and inf lose in both
  orders; NaN-only board routes the NaN seat; `route_all` with NaN
  first -> `{'r': 'nan'}` (2026-12-15). NaN rating / NaN need already
  degrade to 0 via `_as_int` (2026-12-15, `superleader/routing.py:17-22`).
- **PLAN:** (1) read `_as_float`/`_seat_key`/`route` (2026-12-15);
  (2) probe every NaN spelling x both orders plus junk/inf controls
  live (2026-12-15); (3) isolate the cause: `float('nan')` succeeds,
  `_as_float` returns it (`superleader/routing.py:25-30`, 2026-12-15),
  and `min()` with a NaN key keeps whichever seat was listed first
  because NaN compares false against everything; (4) rank fixes by
  blast radius; (5) pin the winner as `xfail(strict=True)`; (6)
  temp-apply the winner patch to verify red->green, then revert;
  (7) temp-apply this study for the freshness CHECK; (8) checker runs
  the full suite.
- **DONE-10/10:** carrier test file is the only committed change
  (harness `opencode.json` never committed, 2026-12-15); this study
  has question, method, results table, ranked recipe with named
  winner and exact patch, limits, >= 5 dated lines (reference
  2026-12-15); patch red/green both measured 2026-12-15; freshness
  exits 0 on the temp-applied study; full suite green.

## Question

The ranking promise (`superleader/routing.py:63-65`, read 2026-12-15):
missing/`None` cost means free (0.0); a cost that cannot be read
sorts last instead of winning by accident or crashing. **Does a
NaN cost - which *can* be read, as the float NaN - sort last? Where it
does not, what is the smallest guard that puts it on the junk path
without breaking the pinned "the only seat is still used" case
(`tests/test_routing_edge.py:79-80`, read 2026-12-15)?**

## Method

Live probes, measured 2026-12-15 in this checkout: `route(ROW, ...)`
with a NaN-cost seat and a known 2.0-cost seat (both rating 5, row
need 5) in both orders, for spellings float nan, -nan, "nan", "NaN",
`Decimal('NaN')`; junk "cheap!" and inf as controls; NaN-only board;
`route_all` NaN-first; NaN rating and NaN need. Code read:
`_as_int`/`_as_float`/`_as_list` (`superleader/routing.py:17-45`),
`_seat_key` (`:60-72`), `route` min call (`:112`), `route_all`
(`:183-206`), all 2026-12-15. Existing pins read:
`tests/test_routing_edge.py` whole file (2026-12-15). Caller grep for
`_as_float`/`_seat_key` across `superleader/` (2026-12-15): one caller.

## Results

| Cost spelling | NaN listed first (2026-12-15) | NaN listed second (2026-12-15) | Verdict |
|---|---|---|---|
| float nan / -nan | **NaN seat wins** | known seat wins | order decides - LEAK |
| "nan" / "NaN" | **NaN seat wins** | known seat wins | order decides - LEAK |
| `Decimal('NaN')` | **NaN seat wins** | known seat wins | order decides - LEAK |
| junk "cheap!" (control) | known wins | known wins | contract holds |
| inf (control) | known wins | known wins | contract holds |
| NaN only seat | NaN seat routed | - | preserve (junk precedent) |
| `route_all`, NaN first | `{'r': 'nan'}` | - | same leak via shared key |

Findings:

- **F1 (the leak).** `_seat_key` returns `(nan, rating, name)` because
  `_as_float` happily returns `float('nan')`
  (`superleader/routing.py:25-30,69`, read 2026-12-15). `min()` then
  keeps the first-listed seat: every NaN-spelling probe measured
  2026-12-15 has NaN-first -> NaN seat wins, NaN-second -> known wins.
  The documented sorts-last rule (`:63-65`) is unreachable for NaN.
- **F2 (controls hold).** Junk costs reach the `inf` default and inf
  costs sort last naturally; both lose in both orders, measured
  2026-12-15, matching the green pins at
  `tests/test_routing_edge.py:71-80` (read 2026-12-15).
- **F3 (behaviour to preserve).** A lone unreadable-cost seat is still
  routed (`tests/test_routing_edge.py:79-80`, read 2026-12-15); a lone
  NaN seat routes today (measured 2026-12-15) and must keep routing
  after any fix - mapping NaN to inf preserves this, dropping the
  seat would not.
- **F4 (no crash, wrong winner).** No spelling raises (2026-12-15):
  the failure is a silent mis-route - the cheapest-seat rule
  (`superleader/routing.py:6-9`, read 2026-12-15) is decided by list
  position whenever a board carries a NaN price (e.g. a JSON `NaN`
  literal or a computed cost), the exact "winning by accident" the
  docstring forbids.

## Ranked recipe

| Rank | Fix | Deciding evidence (2026-12-15) | Blast radius |
|---:|---|---|---|
| 1 (WINNER) | In `_seat_key` (`superleader/routing.py:67-70`): after reading cost, map NaN to `inf` so it takes the junk path; exact patch below | F1 measured 2026-12-15 (all spellings order-dependent); F2/F3 pins bound the fix (junk/inf lose, lone seat routes); the docstring rule lives in `_seat_key` (`:63-65`) | 2 lines + 1 docstring phrase; sole `_as_float` caller is this site (`:69`, grep 2026-12-15); temp-applied and verified red->green 2026-12-15 |
| 2 | Make `_as_float` return its default when the parsed float is NaN (`superleader/routing.py:25-30`) | Same measured effect today - one caller (`:69`, 2026-12-15) - but it redefines a helper whose contract is "value as a float", and NaN *is* a float; a future caller wanting NaN propagation gets silent inf | 1 site, wider semantics |
| 3 | Drop NaN-cost seats from candidates in `route()` (`superleader/routing.py:103-111`) | Breaks F3: a lone NaN seat would route nobody, contradicting the lone-junk-seat pin (`tests/test_routing_edge.py:79-80`) | bigger; needs a pinned-behaviour change |
| 4 | Docs-only: note "NaN cost sorts by list order" | Zero code risk, but F4 stands: a board NaN price still silently picks the winner | none, and fixes nothing |

Winner patch (rank 1, verified by temp-apply 2026-12-15):

```python
         cost = 0.0 if raw is None else _as_float(raw, default=float('inf'))
+        if cost != cost:  # NaN parses as a float but reads as no price: junk path
+            cost = float('inf')
         return (cost, _as_int(seat.get('rating', 0)), str(seat.get('name', '')))
```

plus the docstring at `superleader/routing.py:63-65` gaining "or NaN
in any spelling" after "cannot be read as a number" (2026-12-15).

Winner is pinned in the carrier as `xfail(strict=True)`:
`test_nan_cost_seat_loses_when_listed_first` (4 spellings),
`test_route_all_nan_cost_seat_loses_to_known_cost`, and the preserved
behaviour is pinned green beside it. Today the xfails xfail (leak
live, measured 2026-12-15); the day the lead lands rank 1 they XPASS
(strict) and the suite goes red until the marks are removed - the fix
announces itself. DONE WHEN for that row: those tests un-xfailed and
green, plus `tests/test_routing_edge.py` still green (its junk/None
pins at `:71-87` are the regression guard, read 2026-12-15).

## Limits and unscanned scope

- Only the cost field was probed with NaN (2026-12-15); NaN rating and
  NaN need were spot-checked and already degrade to 0 (2026-12-15),
  but no full rating/need NaN matrix was run this round.
- No production board in this clone was searched for live NaN prices
  (2026-12-15); this audit prices the code path, not board traffic.
- Follow-up audits already identified, unscanned here (2026-12-15):
  `superleader/board_backup.py` raw `TypeError` escaping its
  `BoardBackupError` contract, `superleader/pass_ledger.py` huge-int
  `OverflowError` in `decide()`, `superleader/ready_note.py`
  colon-attached READY parsing - each needs its own probe before any
  claim (all read 2026-12-15, none measured this round).

## Sources

- `superleader/routing.py:6-13,17-45,60-72,75-113,183-206` - ranking rule, numeric readers, `_seat_key` contract, `route`/`route_all` (read 2026-12-15; tool)
- `tests/test_routing_edge.py:71-96,230-238` - junk-cost, inf and bool pins to preserve (read 2026-12-15; tool)
- `superleader/files_disjoint.py:284-286` - `files_of` returns `[]` without a FILES section (read 2026-12-15; tool)
- `tests/test_git16_handoff_gate_none_sentinel_1215.py:1-57` - landed carrier form and carrier DECIDED precedent (read 2026-12-15; method)
- `tools/study_freshness_check.py:4-8,73-77` - dated-source classes and 60-day tool limit (read 2026-12-15; tool)
- Live `route()` NaN-spelling probe matrix - measured this run, 2026-12-15 (tool)
- Live `files_of` on this brief shape returns `[]` - measured this run, 2026-12-15 (tool)

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: carrier tests,
  red run of the NaN pins under `--runxfail` on unpatched code,
  green run of the same pins with the rank-1 patch temp-applied
  (then reverted), `python3 tools/study_freshness_check.py` on the
  temp-applied study (exit 0, no STALE), and
  `python3 -m pytest -q` full suite - numbers on the RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: `tests/test_git16_routing_nan_cost_1215.py`
  only (2026-12-15); the harness `opencode.json` edit is never staged.
'''
# --- END studies/git16-routing-nan-cost-1215.md (READY-PATCH) ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_ranked_recipe_winner_present():
    assert "1 (WINNER)" in STUDY_TEXT
    assert "_seat_key" in STUDY_TEXT
    assert "cost != cost" in STUDY_TEXT


def test_files_of_this_brief_shape_is_empty():
    # Measured 2026-12-15: no FILES section -> files_of == [], the
    # ground for the carrier DECIDED in the docstring.
    brief = ("## Intent\nx\n\n## CHANGE ONLY\n"
             "Your one assigned study: audit one module.\n")
    assert files_of(brief) == []
    with_files = "## FILES\ntests/test_git16_routing_nan_cost_1215.py\n"
    assert files_of(with_files) == [
        "tests/test_git16_routing_nan_cost_1215.py"]


NAN_SPELLINGS = [float("nan"), "nan", "NaN", Decimal("NaN")]


@pytest.mark.parametrize("nan_cost", NAN_SPELLINGS)
@pytest.mark.xfail(
    strict=True,
    reason="rank-1 fix pending: _seat_key at superleader/routing.py:69 "
           "must map a NaN cost to inf (junk path); measured leak "
           "2026-12-15 (NaN listed first wins by list order). "
           "XPASS(strict) is the signal the fix landed")
def test_nan_cost_seat_loses_when_listed_first(nan_cost):
    # Desired: the documented sorts-last rule, both orders, every
    # spelling. Today the first-listed NaN seat wins (measured).
    seats = [_seat("bad", nan_cost), _seat("known", 2.0)]
    assert routing.route(ROW, seats) == "known"


@pytest.mark.parametrize("nan_cost", NAN_SPELLINGS)
def test_nan_cost_seat_loses_when_listed_second_today(nan_cost):
    # Current behaviour, pinned green: listed second the NaN seat
    # already loses (min keeps the first seat when NaN compares
    # false). The rank-1 fix must keep this green.
    seats = [_seat("known", 2.0), _seat("bad", nan_cost)]
    assert routing.route(ROW, seats) == "known"


@pytest.mark.xfail(
    strict=True,
    reason="rank-1 fix pending: route_all shares _seat_key "
           "(superleader/routing.py:112); NaN-first measured "
           "{'r': 'nan'} 2026-12-15. XPASS(strict) signals the fix")
def test_route_all_nan_cost_seat_loses_to_known_cost():
    seats = [_seat("bad", float("nan")), _seat("known", 2.0)]
    assert routing.route_all([ROW], seats) == {"r": "known"}


def test_junk_and_inf_costs_still_lose_in_both_orders():
    # Preserved behaviour (control): junk and inf already sort last.
    for bad in ("cheap!", float("inf")):
        assert routing.route(ROW, [_seat("bad", bad),
                                   _seat("known", 2.0)]) == "known"
        assert routing.route(ROW, [_seat("known", 2.0),
                                   _seat("bad", bad)]) == "known"


def test_only_nan_cost_seat_is_still_routed():
    # Preserved behaviour: like a lone junk-cost seat
    # (tests/test_routing_edge.py:79-80), a lone NaN seat still
    # takes the row; the fix must not drop it.
    assert routing.route(ROW, [_seat("only", float("nan"))]) == "only"
    assert routing.route(ROW, [_seat("only", "nan")]) == "only"


def test_none_cost_still_means_free_and_nan_numbers_degrade():
    # Preserved behaviour: None cost is 0.0 (cheapest), NaN rating
    # and NaN need read as 0 and never crash (measured 2026-12-15).
    seats = [_seat("none", None), _seat("known", 2.0)]
    assert routing.route(ROW, seats) == "none"
    assert routing.route({"id": "r", "need": 0},
                         [_seat("a", 1.0, rating=float("nan"))]) == "a"
    assert routing.route({"id": "r", "need": float("nan")},
                         [_seat("a", 1.0)]) == "a"


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
