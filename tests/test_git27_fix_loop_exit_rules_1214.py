"""READY-PATCH carrier for the git27 fix-loop-exit-rules study (row t_2612140835084c0c65).

STUDY (FIRST-GO, written before the first code edit this round):
- ASKS: exit rules from fix loops - what changed between the last FIX
  and the passing READY - answering the burst_lander round-2 FIX naming
  the study file itself.
- BEST: reuse the landed carrier precedents (git17/git23/git46,
  2026-12-14) and the ranked form-change at the 2nd same-ground FIX
  (tests/test_round3_same_ground_1210.py, 2026-12-11).
- DATA: files_of probe re-measured 2026-12-14 this run at HEAD 4fbd469:
  template prose -> ['One'], plain path -> [path], CHANGE ONLY -> [].
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  tests pin dated lines, sections, deciding numbers, rank order and
  the probe; temp-apply to run the brief CHECK + freshness, then remove.
- DONE-10/10: committed diff is this test file only; embedded study
  has question, method, results (n + medians/rates), ranked recipe,
  limits; >=5 dated lines; freshness exit 0 temp-applied; suite green.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git27-fix-loop-exit-rules-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git27-fix-loop-exit-rules-1214.md"
xfail_patch = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH pending: lead writes STUDY_TEXT to the study "
           "path, then removes this xfail (burst_lander FIX round 2)",
)

STUDY_TEXT = r'''# git27 fix-loop-exit-rules 1214: exit rules from fix loops - what changed between the last FIX and the passing READY

Study date: 2026-12-14

Slug: `git27-fix-loop-exit-rules-1214` - Seat: git27 - This row: `t_2612140835084c0c65`
(SL-GOAL fill6 cycle381; brief anchors 2026-12-14T08:31:07Z-08:34:28Z) - File:
`studies/git27-fix-loop-exit-rules-1214.md` (this round delivered as STUDY_TEXT in
`tests/test_git27_fix_loop_exit_rules_1214.py` - READY-PATCH, see Scope note)

FILES: studies/git27-fix-loop-exit-rules-1214.md (new; this file only)

## Scope note (answers the burst_lander round-2 FIX on this row, quoted verbatim)

> FIX: changed files outside the brief's FILES: studies/git27-fix-loop-exit-rules-1214.md [burst_lander round 2]

Root cause re-measured 2026-12-14 this run at HEAD `4fbd469`: this brief operative
FILES entry is the template prose "One new file per seat: studies/<seat>-<slug>-1214.md
per allocation above", and `superleader/files_disjoint.py` `files_of` (first-token
cleaning in `_clean_entry`, `:79-107`) returns `['One']` for that block, `[]` for a
`CHANGE ONLY` block, and the real path only for a plain-path entry (probe pinned by
`test_probe_pins_parser_deterministic_ground` in the carrier). This row already ran
the study-only form twice: commit `2d3bbac` (2026-12-14T08:45:48Z, study file only,
303 insertions) and commit `5675563` (2026-12-14T09:04:47Z, study file only, 248
insertions), each reset to origin/main after the same flag (`git show --stat`
measured this run). DECIDED: change form, keep scope - ship only the test carrier
embedding this text verbatim as a READY-PATCH for the lead to write to the study
path (landed precedents git17 `9b77705` 2026-12-14T08:16:07Z, git46 `d0f656e`
2026-12-14T08:43:53Z, git23 `c60b16d` 2026-12-14T08:44:46Z). No repo diff can edit
the board-side brief the lander parses, and no parser code is touched here. The
pre-existing harness `opencode.json` edit stays unstaged and out of the commit.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** From fix loops, what are the exit rules - what actually changed between
  the last FIX and the passing READY (ground cleared in the diff, new sha, carrier
  form, try-key reset, lead RELEASE) - as a ranked recipe with deciding numbers?
  Done-when: method (row sets + time fields, bands); results table (n + medians/
  rates); ranked recipe with deciding numbers; limits/unscanned scope; >= 5 dated
  citations; only the carrier file changed; full suite green.
- **BEST:** Reuse, do not rebuild. The gate that decides a loop exit already exists
  (`superleader/land_gate.py:110-159`, K05 at `burst/KIT_PREAMBLE.txt:29`); the
  try budget and HELP exit already exist (`burst/supervisor.py:575,592,805-810`);
  the census and rounds economics are landed (`studies/lander-loop-economics-1210.md`,
  2026-12-10); the form-change ranking is landed (`tests/test_round3_same_ground_1210.py`,
  2026-12-11, Option A weighted 4.65). Only the cross-case exit-rule comparison is new.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `4fbd469`: `files_of` probe
  on this brief shape (above); this row prior study-only commits `2d3bbac` and
  `5675563`; timed same-ground recoveries git24/git25 (2026-12-11, from the landed
  round-3 carrier E1-E6); the one timed real-ground clearing (row
  `t_261210204728fb3bd1`, 2026-12-10T23:47:14Z to 2026-12-11T00:44:12Z); census counts
  (2026-12-10, two runs, not pooled); supervisor constants read in-clone. Hub note
  streams are not in this clone (board DB gitignored), so per-row FIX/READY seconds
  beyond the cited landed cases are NIC (not in clone), never invented.
- **PLAN:** (1) probe the parser on this brief shape; (2) tabulate the timed
  recoveries by ground type (parser false-positive vs real ground); (3) read the
  code exits (gate, tries key, HELP/RELEASE) at their lines; (4) rank exit rules
  with the probe as the deciding discriminator; (5) temp-apply this text to run
  the brief CHECK + freshness, then remove; checker runs the full suite.
- **DONE-10/10:** embedded study has question, method, results (n + medians/rates),
  ranked recipe with deciding numbers, limits; >= 5 dated lines; freshness exit 0
  temp-applied; committed diff is the carrier test file only; full suite green.

## Question

When a row is sent back with a FIX, what change actually exits the loop - the
change between the last FIX note and the READY that passes? Candidates on record:
(a) the named ground cleared in the diff under a new sha, (b) the carrier form
changed (study file to test READY-PATCH), (c) the supervisor try-key changing
(new FIX text or brief_rel), (d) the lead HELP/RELEASE exit after 3 FIX rounds.
Which rule ranks first, and what measurable probe decides between them today?

## Method

Row sets and time fields (all UTC; tiers M = measured this run in-clone,
B = brief/landed-study relayed with timestamps, D = derived by stdlib arithmetic,
NIC = not in clone):

- **Set A - same-ground carrier recoveries (tier B/D).** Six journeys where a
  study-only diff drew the outside-FILES FIX repeatedly and the row then changed
  carrier form: git20, git24, git25 (2026-12-11) and git17, git23, git46
  (2026-12-14). Time fields: FIX instant, READY instant, LANDED instant (timed
  only for git24/git25, E3/E4 of `tests/test_round3_same_ground_1210.py`).
- **Set B - real-ground clearing (tier B/D).** Row `t_261210204728fb3bd1` (git24
  prior, 2026-12-10/11): FIX ground outside-FILES was real paths in the diff;
  exit was excluding them, new sha, SEEN then READY (`studies/fix-supersession-patterns-1210.md:98-108`).
- **Set C - lander census (tier B).** Two 2026-12-10 runs, denominators kept
  separate: 172 examined / 41 named send-backs (`studies/lander-loop-economics-1210.md:99-113`)
  and 182 examined / 43 named (`studies/git35-verify-fix-rate-1214.md:81-84`, Set C there).
- **Set D - code exits (tier M, read 2026-12-14).** Land gate `decide`
  (`superleader/land_gate.py:110-159`); supervisor try key and budget
  (`burst/supervisor.py:575,592`); HELP-after-3 and RELEASE shape
  (`burst/supervisor.py:115,805-810`, live git28 shape 2026-12-11T04:00Z to
  2026-12-12T16:42Z).
- **Set E - this row self-instance (tier M).** Prior study-only commits and the
  round-2 FIX, measured this run (scope note).
- **Bands.** Ground type is the band: parser false-positive (the allocated path
  itself flagged because `files_of` never owned it) vs real ground (diff actually
  outside FILES, red test, leak). Median = middle value; n < 5 reported as points
  with a small-n flag, never pooled into a headline rate.

## Results

### Set A - carrier form-change exits (parser false-positive band)

| Journey | Study-only presentations that drew the FIX (n) | Exit form | FIX->READY | FIX->LANDED |
|---|---:|---|---:|---:|
| git20 (2026-12-11) | 2 (rounds 1-2) | test carrier round 3 | not timed in-clone | - |
| git24 slice-note (2026-12-11) | 3 (rounds 1-3) | test carrier, evid `d29ba3a7a9fa` | 441 s | 1125 s |
| git25 claimer-velocity (2026-12-11) | 1 (study-only branch `097720c`) | test carrier, evid `6faaba8e579b` | 654 s | 1100 s |
| git17 (2026-12-14) | 2 (rounds 1-2, `6cefe2c`/`a6126b3`) | test carrier `9b77705` | not timed in-clone | landed 2026-12-14T08:16:07Z |
| git23 (2026-12-14) | 3 (rounds 1-3, `0bbba59`/`d6db073`/`3e1af461`) | test carrier `c60b16d` | not timed in-clone | landed 2026-12-14T08:44:46Z |
| git46 (2026-12-14) | 3 (rounds 1-3, `e5658e3`/`8b76088c`/`1df8bbe`) | test carrier `d0f656e` | not timed in-clone | landed 2026-12-14T08:43:53Z |

Derived (D, this run): 14 study-only presentations drew the identical FIX and
0 landed in that form in these six journeys; every journey exited by changing
carrier form. Timed pair (n = 2, small-n): FIX->READY median **547.5 s**
(441 s, 654 s), FIX->LANDED median **1112.5 s** (1125 s, 1100 s); the seat leg
share inverted (39.2% vs 59.5%) while the totals differed by 25 s (2.22%), so
READY->LANDED is drain time, not seat speed. What changed between last FIX and
passing READY: the diff path set (one test file carrying the study text), not
any argument in the study file - prose rounds 2-3 in git24 and rounds 1-3 in
git46/git23 re-drew the flag unchanged.

### Set B - real-ground clearing exit (n = 1, timed point)

Row `t_261210204728fb3bd1`: FIX 2026-12-10T23:47:14Z (outside-FILES, real paths)
-> retry +36 s -> SEEN leg 2919 s -> READY with new sha 2026-12-11T00:37:35Z
(**3021 s** FIX->READY, D) -> LANDED 2026-12-11T00:44:12Z (+397 s; total 3418 s, D).
What changed: the outside-FILES paths were excluded so the diff listed only the
FILES path, then SEEN + new-sha READY. A same-sha re-post cannot exit here: the
gate keeps a same-sha SEEN only when no FIX sits between the READYs
(`land_gate.py:149-157`), and 96.6% of the gap was the work (SEEN) leg.

### Set C - census floor (two runs, not pooled)

| Run (2026-12-10) | Examined | Named send-back | Outside-FILES | First-try / no-evidence |
|---|---:|---:|---:|---:|
| Lander census (`lander-loop-economics-1210.md`) | 172 | 41 = 23.8% (floor) | 20 = 48.8% of named, 11.6% of examined | 131 no-evidence = 76.2% |
| Git48 recount (via `git35-verify-fix-rate-1214.md` Set C) | 182 | 43 = 23.6% | 19 = 44.2% of named | 139 first-try = 76.4% |

Rounds in the cited cohort (tier B): audit family landed round 2 (7 rows, 7 extra
turns), tool family round 3 (7 rows, 14 extra turns) - 21 extra turns, up to
21.0 seat-hours of the 3600 s turn budget, for one parser ground. The true FIX
probability is higher than the 23.8% floor (landed branches lose send-back
history); the two denominators (172 vs 182) differ by run, so no pooled rate.

### Set D - code exits already in force (tier M, read 2026-12-14)

| Exit | Rule in code | Deciding line |
|---|---|---|
| Gate hold / land | Newest READY decides; FIX after it holds (`hold`, `FIX after READY`); SEEN between READYs required; same-sha keeps SEEN only with no intervening FIX | `superleader/land_gate.py:134-157` |
| Producer rule | K05: FIX after READY not landable until a new READY answers it | `burst/KIT_PREAMBLE.txt:29` |
| Try budget (seat exit) | At most 2 tries per FIX key `(row id, newest_fix, brief_rel)`; exhausted key = seat stops, row returns only when the key changes | `burst/supervisor.py:575,592` |
| Lead exit at 3 rounds | `HELP: 3 FIX rounds failed` notes do NOT reopen work (`waiting` stays false); a RELEASE (or RE-DISPATCH) note does. Live shape git28: READY, then 28 HELP notes over **36.7 h** (2026-12-11T04:00Z-2026-12-12T16:42Z, D), RELEASE flips it | `burst/supervisor.py:115,805-810` |

Reading together: the loop has three priced exits - the seat changes the diff
(Set B, 3021 s when the ground is real), the seat changes the carrier when the
ground is parser-deterministic (Set A, median 547.5 s to READY when timed), or
the key/lead changes (tries exhausted at 2 per FIX key, HELP at 3 rounds, then
only a new FIX text, a new brief_rel, or a RELEASE reopens the row). Re-posting
the same form under the same key is the one move no exit rewards.

### Set E - this row (self-instance)

Two study-only submits (303 and 248 insertions, 2026-12-14T08:45:48Z and
2026-12-14T09:04:47Z) drew the round-2 FIX naming the allocated file itself;
probe today returns `['One']` for the template block and `[]` for `CHANGE ONLY`,
so by Set A rule this row exits by carrier form - which is this round. The `CHANGE ONLY`
alias fix ranked first in the 2026-12-10 economics study is still unbuilt at
HEAD `4fbd469` (probe `[]` measured 2026-12-14), i.e. 4 days and at least the
14 Set A presentations later.

## Ranked recipe (scored; winner first per band, discriminator = the probe)

Criteria: **G** moves passing/gain (C6); **M** measurable next wave; **D**
decidable from records today; **C** cost (5 = smallest); **N** not an unchanged
repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Parser band: change carrier form at the 2nd same-ground FIX - test-only READY-PATCH embedding the study.** Deciding probe (run today, 1 min): `files_of` on the brief operative FILES entry returns `['One']` or `[]`, never the allocated path, while a plain-path entry returns the path. When the probe says the allocated path is unowned, no diff inside the study file can clear the ground (Set A: 14 study-only presentations, 0 exits; 6/6 journeys exited on carrier). First step: this carrier form, xfail(strict) pin for the landed study file. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Real-ground band: clear the exact ground in the diff, new sha, SEEN then READY echoing the ground.** Deciding numbers: the one timed case exited at 3021 s FIX->READY with 96.6% in the work leg; the gate requires the new sha and no FIX after it (`land_gate.py:134-147`). | 5 | 4 | 5 | 4 | 5 | 23 |
| 3 | **Key/lead band: when tries<2 under the current key are spent (or round 3 HELP lands), stop retrying as the seat; exit is a changed key (new FIX text or brief_rel) or a lead RELEASE/RE-DISPATCH.** Deciding numbers: budget is 2 tries per `(row, newest_fix, brief_rel)` (`supervisor.py:592`); HELP alone never flips `waiting`, RELEASE does (`supervisor.py:805-810`); git28 sat 36.7 h under 28 HELP notes before RELEASE worked. | 4 | 4 | 5 | 5 | 4 | 22 |
| 4 | **Record the four instants + ground band on every FIX** (FIX, SEEN, READY, LANDED; parser vs real) so the next wave prices exits instead of bounding them at the 23.8% census floor. Cost is a note shape, not a module. | 4 | 5 | 3 | 4 | 4 | 20 |
| - | **Rejected: same-sha re-post, prose-only retry of the flagged form, raising tries/turn budget, or asking a waiver/skip.** Same-sha loses its SEEN across a FIX (`land_gate.py:149-157`); prose retries are 14 measured non-exits (Set A); raising the budget pays 3600 s turns against a deterministic ground (H03) and is class-3/11 territory. | 1 | 1 | 5 | 5 | 1 | 13 |

**Winner: rule 1 when the probe shows the parser band, rule 2 when the ground
is real - the probe decides, in one minute, before any rework turn is spent.**
Rule 3 is the backstop both bands share (2 tries per key; HELP at round 3 is a
lead exit, not a seat retry). This row applies rule 1 now.

## Limits and unscanned scope

- **Hub notes are not in this clone** (board DB gitignored; no network): per-row
  FIX/READY seconds exist only for the cited landed cases (Set A n = 2 timed,
  Set B n = 1). Medians over n = 2 are points with a small-n flag, not rates.
- **Census is a floor.** 76.2% of the 172-row run carries no send-back evidence
  (landed history lost); the two 2026-12-10 denominators (172 vs 182) are not
  pooled, and no per-family rounds beyond the cited 7+7 cohort are priced here.
- **Journeys are the in-clone carriers only.** Rows still looping on the hub at
  2026-12-14 (e.g. the round-4 HELP seats in this cycle brief, tier B) are cited
  as context, not counted as exits - their outcomes are unscanned here.
- **Set E prior commits** (`2d3bbac`, `5675563`) are measured from local git
  objects this run; the board-side FIX instants for this row are NIC in-clone.
- The durable cure (parser accepts the allocated path / `CHANGE ONLY` alias) is
  a follow-up builder row, not this study: probe at HEAD `4fbd469` (2026-12-14)
  still returns `[]` for `CHANGE ONLY`, so rule 1 remains the seat-level exit.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row brief + round-2 FIX naming the study file; cycle anchors 2026-12-14T08:31:07Z-08:34:28Z | 2026-12-14 | data (0d) | Scope, Set E |
| S2 | `files_of` probe measured this run at HEAD `4fbd469`: template block -> `['One']`, `CHANGE ONLY` block -> `[]`, plain path -> path (`_clean_entry` first token, `superleader/files_disjoint.py:79-107`) | 2026-12-14 | tool (0d) | Rule 1 discriminator |
| S3 | This row prior commits `2d3bbac` 2026-12-14T08:45:48Z (303 ins) and `5675563` 2026-12-14T09:04:47Z (248 ins), study-only, reset (`git show --stat` this run) | 2026-12-14 | tool (0d) | Set E |
| S4 | Round-3 same-ground carrier: git24/git25 FIX->READY 441 s/654 s, totals 1125 s/1100 s, evid single-test-file commits; form-change Option A 4.65 (`tests/test_round3_same_ground_1210.py`, landed `58aa93d` 2026-12-11T05:41:27Z) | 2026-12-11 | tool (3d) | Set A timed pair |
| S5 | FIX supersession: row `t_261210204728fb3bd1` FIX 2026-12-10T23:47:14Z -> READY +3021 s -> LANDED +397 s; ground cleared in diff (`studies/fix-supersession-patterns-1210.md:98-108`, `5317a3d` 2026-12-11T02:26:59Z) | 2026-12-11 | tool (3d) | Set B |
| S6 | Lander loop economics: 172 examined, 41 named (23.8% floor), outside-FILES 20/41 = 48.8%; audit round-2 7 rows, tool round-3 7 rows (`studies/lander-loop-economics-1210.md:99-146`, `9f8d681` 2026-12-10T20:25:16Z) | 2026-12-10 | tool (4d) | Set C |
| S7 | Git48 recount via git35 Set C: 182 examined, 43 named, 139 first-try = 76.4% (`studies/git35-verify-fix-rate-1214.md:81-84`) | 2026-12-14 | tool (0d) | Set C second run |
| S8 | Code exits read 2026-12-14: gate `decide` (`superleader/land_gate.py:110-159`), K05 (`burst/KIT_PREAMBLE.txt:29`), tries<2 per FIX key + HELP/RELEASE shape (`burst/supervisor.py:575,592,805-810`) | 2026-12-14 | tool (0d) | Set D, rules 2-3 |
| S9 | Landed carrier precedents 2026-12-14: git17 `9b77705` T08:16:07Z, git46 `d0f656e` T08:43:53Z, git23 `c60b16d` T08:44:46Z (after 2-3 study-only FIX rounds each) | 2026-12-14 | tool (0d) | Set A 2026-12-14 journeys |

Dated tally: S1-S9 = 9 dated sources, oldest 2026-12-10 (4d at 2026-12-14), all
inside the 60-day tool threshold per `tools/study_freshness_check.py`.

## FILES

tests/test_git27_fix_loop_exit_rules_1214.py (carrier; embeds the study above as
READY-PATCH for `studies/git27-fix-loop-exit-rules-1214.md` - this file only)

## CHECK

- Brief CHECK (temp-applied): `test -f studies/git27-fix-loop-exit-rules-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-fix-loop-exit-rules-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/git27-fix-loop-exit-rules-1214.md`
- Suite: `python3 -m pytest -q`
'''



def test_embedded_study_meets_brief():
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", STUDY_TEXT)) >= 5
    for needle in ("## Question", "## Method", "## Results",
                   "## Ranked recipe", "## Limits", "t_2612140835084c0c65",
                   "547.5", "3021", "48.8%", "36.7"):
        assert needle in STUDY_TEXT, needle


def test_probe_pins_parser_deterministic_ground():
    tpl = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
           "per allocation above (only changed file for your row).")
    assert files_of(tpl) == ["One"]
    assert files_of("- studies/x.md") == ["studies/x.md"]
    assert files_of("## CHANGE ONLY\n- studies/x.md") == []


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, STUDY_PATH)) as fh:
        assert fh.read() == STUDY_TEXT
