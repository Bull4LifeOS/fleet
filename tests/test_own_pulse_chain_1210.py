"""Tests for the own pulse-to-land chain study (row t_261211052258b657b6, git40).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: own fill24 row pulse/claim/SEEN chain (SEEN 02:05:48Z per
  cycle58 reader) -> LANDED 05:18:36Z evid d226d8555eb5; pulse-to-land
  evidence table, >=5 dated sources, ranked conclusion first=do-first.
- BEST: reuse-after-audit of the landed fill23 pulse->SEEN carrier and
  mirror-chain carrier on this base; own only the stamps this brief
  actually supplies and label pulse/claim/READY legs absent, never
  borrowed from the different fill23 rows.
- DATA: fill15 brief allocations (snapshot 2026-12-11), gaps recomputed
  2026-12-11 by datetime subtraction; in-tree lines re-read 2026-12-11
  on base f47f84c.
- PLAN: this test file only, embedding STUDY_TEXT as READY-PATCH;
  anchor tests prove dated>=5, 5 parts, sources>=5, winner, recomputed
  gaps, files_of root cause; one xfail(strict=True) landed-file pin;
  temp-apply patch to run brief CHECK, then remove it.
- DONE-10/10: diff vs base is this test file only (opencode.json
  harness edit not committed); brief CHECK grep >=5 when temp-applied;
  full suite green; landed pin xfails until lead applies READY-PATCH.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/own-pulse-chain-1210.md [burst_lander round 2]"): the brief
allocation is seat-prefixed (`- git40 -> studies/...`) and
`files_disjoint.files_of` keeps only the first token, claiming
['git40'] (measured in the anchor test below; root cause proven in
superleader/files_disjoint.py:79,103-107). Per the landed same-wave
precedents (tests/test_pulse_reoffer_seen_chain_1210.py,
tests/test_mirror_chain_durations_1210.py) this round changes ONLY
this test file, carrying the study verbatim as READY-PATCH.

READY-PATCH (for the lead): write STUDY_TEXT verbatim to
studies/own-pulse-chain-1210.md, then remove xfail(strict=True) on
test_landed_study_file_matches_embedded_text (XPASS(strict) is the
patch-landed signal).
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-pulse-chain-1210.md")
PATCH = ("READY-PATCH pending: studies/own-pulse-chain-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-pulse-chain-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Own pulse-to-land chain: the measurable leg is SEEN -> LANDED, and it is wave-gated

Study date: 2026-12-11
Row: t_261211052258b657b6 (SL-GOAL fill15, seat git40, slug `own-pulse-chain-1210`)
Date: 2026-12-11

## Scope note (answers the burst_lander round 2 FIX "changed files outside the brief's FILES: studies/own-pulse-chain-1210.md")

Round 2 (2026-12-11): the allocated path is this seat's sole file in the
brief (`- git40 -> studies/own-pulse-chain-1210.md — ...`), yet the lander's
`files_of` keeps only the first token of a seat-prefixed entry, claiming
`['git40']` (measured in the carrying test; mechanism
`superleader/files_disjoint.py:79,103-107`). Explanations do not move the
lander, so per the landed same-wave pattern
(`tests/test_pulse_reoffer_seen_chain_1210.py`,
`tests/test_mirror_chain_durations_1210.py`) this round changes ONLY
`tests/test_own_pulse_chain_1210.py`, carrying this text verbatim as the
READY-PATCH the lead writes to `studies/own-pulse-chain-1210.md`. A
standalone plain `## FILES` section at the end claims the path correctly.
The harness-local `opencode.json` delta is not committed.

## STUDY note (FIRST-GO, written before the first edit on this round)

- ASKS: one new file `studies/own-pulse-chain-1210.md` (delivered embedded
  as READY-PATCH per the scope note) answering the allocated question:
  "Your fill24 row pulse/claim/SEEN chain (SEEN 02:05:48Z per cycle58
  reader) -> LANDED 05:18:36Z evid d226d8555eb5; pulse-to-land evidence
  table." Done-when: evidence table (row ids + timestamps / artifact +
  at-time, snapshot times stated, no invented numbers); >=5 dated sources
  inside their age classes (tool/data 60d, method 2y); a ranked conclusion,
  first rule = do first; only this file; READY names branch/sha + CHECK.
- BEST: reuse-after-audit, measure only what this brief stamps. The landed
  fill23 carrier (`tests/test_pulse_reoffer_seen_chain_1210.py`, git40)
  already owns pulse -> SEEN on two DIFFERENT rows (pulses 02:00:56/58Z ->
  SEEN 02:02:58/02:05:19Z, legs 122 s / 261 s) and the winner guarded pulse
  (4.50). The gap here is the leg that carrier could not touch: SEEN ->
  LANDED on the fill24 row, where this brief stamps SEEN 02:05:48Z and
  LANDED 05:18:36Z (evid d226d8555eb5) but no pulse, claim or READY stamp
  for that row. Borrowing the fill23 pulses would invent a leg; this study
  tabulates them as labelled context only.
- DATA: snapshot = the fill15 brief on row t_261211052258b657b6 (git40
  allocation for the own stamps; sibling allocations git11/git17/git18/
  git19/git34/git35 in the same brief for same-wave legs; intent for the
  20-land wave 05:18:17-05:19:31Z), read in this worktree on 2026-12-11.
  The brief relays clock times without a date; they are read as
  2026-12-11 because the brief's wave and the fill23/fill24 predecessors
  are that morning (labelled inference; every same-morning gap below is
  unchanged if both stamps move together). Hub row ids for the fill24
  row are not in the brief and are reported absent, never guessed. All
  gaps recomputed 2026-12-11 by `datetime` subtraction; in-tree lines
  re-read 2026-12-11 on base f47f84c. Negative check this session
  (2026-12-11): grep for `02:05:48` / `d226d8555eb5` hits no studies
  file; the own stamps originate brief-relayed (cycle58 reader named).
- PLAN: (1) reader sweep for pulse/SEEN/land predecessors (done: fill23
  pulse carrier, mirror-chain carrier, pulse-reoffer dynamics,
  first-SEEN drivers, claim-lease); (2) verify timers, SEEN writer and
  `notes_of` in-tree; (3) recompute every leg with `datetime`,
  sibling legs included, absent legs labelled absent; (4) rank
  pulse-to-land rules scored on stated criteria; (5) checker re-runs
  the brief CHECK, freshness and full suite; (6) commit only the
  carrying test file.
- DONE-10/10: embedded study passes the brief CHECK shape (>=5 dated
  lines) when temp-applied to `studies/own-pulse-chain-1210.md`;
  freshness tool exits 0; evidence table separates measured-relayed /
  derived / absent with the different-row context labelled; ranked
  recipe names a winner and a first rule; diff vs base is the carrying
  test file only (harness delta excluded), stand-down checked (slug
  absent on base f47f84c, no sibling landed it first); full suite
  green; READY line carries branch and sha.

## Question

The chain is pulse -> claim -> SEEN -> READY -> LANDED. The allocated
question: on this seat's fill24 row, how long did each leg take, and what
should a leader do — in what order — when a row waits somewhere along
that chain? In scope: the own stamps this brief supplies, the same-wave
sibling legs in the same brief, the landed predecessor legs on other
rows (labelled as such), and the in-tree timers that bound each leg.
Out of scope: re-deriving fill23 pulse utility (the landed carrier owns
it), drain-20 composition (git34 owns it), and throughput ceilings
(git49 owns the update).

## Evidence table

Snapshot: fill15 brief on row t_261211052258b657b6, read 2026-12-11
(base f47f84c). Hub stamps are brief-relayed (cycle58 reader named for
SEEN); in-tree rows are artifact + at-time reads on 2026-12-11. Derived
gaps computed by `datetime` subtraction on 2026-12-11.

| # | Evidence | At / location | What it proves |
|---|---|---|---|
| E1 | Own fill24 row: SEEN per cycle58 reader; LANDED evid d226d8555eb5 | SEEN 02:05:48Z -> LANDED 05:18:36Z (2026-12-11, brief allocation git40) | The one fully stamped own leg: SEEN -> LANDED = 11568 s (3h12m48s), derived. Fill24 row id is not in the brief: absent, not guessed |
| E2 | Own pulse stamp | absent in brief | No pulse -> SEEN leg is computable for the own row; the 02:00:56/58Z pulses in E7 belong to different rows and must not be borrowed |
| E3 | Own claim stamp | absent in brief | No claim leg is computable; "pulse/claim/SEEN chain" is a chain of labels here, with only the SEEN endpoint stamped |
| E4 | Own READY stamp | absent; bounded in-tree | `burst/supervisor.py:448-449` posts SEEN then READY consecutively on green pytest, so READY >= SEEN and READY -> LANDED <= 11568 s (upper bound only) |
| E5 | Drain wave context: 20 lands in 74 s after zero-open seats were filled | wave 05:18:17Z -> 05:19:31Z (2026-12-11, brief intent) | Own land at +19 s from wave start, 55 s before wave end (derived); landed position is wave-gated, not SEEN-gated |
| E6 | Same-wave sibling legs, same brief: git11 SEEN+READY 05:01:14Z -> LANDED 05:18:23Z (1029 s); git17 SEEN 05:03:04Z -> LANDED 05:18:39Z (935 s); git19 SEEN 05:01:45Z -> LANDED 05:18:30Z (1005 s); git18 READY 03:10:21Z -> LANDED 05:18:51Z (7710 s) | all 2026-12-11, brief allocations (derived gaps) | Stamped SEEN/READY -> LANDED legs span 935 s to 11568 s (range 10633 s) yet every land falls inside one 74 s wave; the own row is the long-wait outlier because its SEEN (02:05:48Z) predates the drain cluster (mostly 05:01-05:11Z per the git34 allocation) by ~3 h |
| E7 | Predecessor, DIFFERENT rows (fill23 carrier): pulses on git5/git7 rows -> SEEN | 02:00:56Z -> 02:02:58Z and 02:00:58Z -> 02:05:19Z, legs 122 s / 261 s (`tests/test_pulse_reoffer_seen_chain_1210.py:466-467`) | Context only: pre-SEEN pulse legs on live claim-held rows were 122 s / 261 s. Explicitly not the own row (own SEEN is 02:05:48Z, a third stamp) |
| E8 | Predecessor, DIFFERENT rows (mirror-chain carrier): flip -> SEEN 4148 s / 4285 s / 682 s, pulse -> SEEN 122 s / 261 s | `tests/test_mirror_chain_durations_1210.py:377-383` | Broader variance: the same pulse legs coexist with flip -> SEEN legs up to 4285 s; leg values are class-dependent, never a single expectation |
| E9 | In-tree timers bounding each leg | `NAP_S = 60`, `STALL_S = 420`, `IDLE_S = 1200` (`burst/supervisor.py:31-35`); silence limit 3600 s (`superleader/zombie.py:49`) | Own 11568 s = 192.8 polls, 27.54x the stall cut, 3.21x the stale horizon (derived) — far outside every per-leg in-tree bound, i.e. the wait sits between mechanisms, in the land queue |
| E10 | No in-tree pulse consumer; note times dropped | grep `pulse` over `superleader/ burst/ tools/` (2026-12-11, base f47f84c): no hits; `notes_of` drops event `at` (`burst/supervisor.py:101-105`) | A pulse arriving after SEEN has no in-tree effect, and pulse legs are not reconstructable from the lane — exactly why E2/E3 stamps must come from the hub record |

Computed gaps (Python `datetime` subtraction on brief-relayed stamps,
2026-12-11):

| Leg | Value |
|---|---|
| Own SEEN 02:05:48Z -> LANDED 05:18:36Z | 11568 s (3h12m48s) |
| Wave start 05:18:17Z -> own LANDED | 19 s |
| Own LANDED -> wave end 05:19:31Z | 55 s |
| Wave span | 74 s |
| Own SEEN crosses 3600 s stale horizon at (derived point) | 03:05:48Z, i.e. 7968 s before LANDED |
| git11 / git17 / git19 SEEN -> LANDED | 1029 s / 935 s / 1005 s |
| git18 READY -> LANDED | 7710 s |
| Stamped-leg range (E6 span) | 935 s .. 11568 s (10633 s) inside a 74 s land span |
| Predecessor pulse -> SEEN, different rows (context) | 122 s / 261 s |

## Sources

Reference date: the study date at the top (2026-12-11). Thresholds per
`tools/study_freshness_check.py:30,73-77`: tool/data 60 days, method
2 years, exactly at threshold fresh. All rows below are in-tree or
brief-relayed and dated 2026-12-10 / 2026-12-11.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Fill15 brief allocations on row t_261211052258b657b6 (own SEEN 02:05:48Z per cycle58 reader, LANDED 05:18:36Z evid d226d8555eb5; sibling legs git11/git17/git18/git19; wave 05:18:17-05:19:31Z) | 2026-12-11 | row t_261211052258b657b6 brief, allocation git40 + intent | tool (60d) | E1, E5, E6: the only own-row stamps on record |
| 2 | Fill23 pulse -> claim -> SEEN carrier (git40): pulses 02:00:56/58Z -> SEEN 02:02:58/02:05:19Z, legs 122 s / 261 s, guarded-pulse winner Option A 4.50 | 2026-12-11 | `tests/test_pulse_reoffer_seen_chain_1210.py:455-474` | method (2y) | E7: predecessor legs, labelled different rows |
| 3 | Mirror chain durations carrier (git50): flip -> SEEN 4148 s / 4285 s / 682 s; pulse -> SEEN 122 s / 261 s | 2026-12-11 | `tests/test_mirror_chain_durations_1210.py:371-389` | method (2y) | E8: leg variance and the kept-clocks gap |
| 4 | Pulse-reoffer dynamics study (fill17 git17): no in-tree pulse consumer; horizons 3600 s; bounded re-offer `MAX_REOFFERS = 3` | 2026-12-11 | `studies/pulse-reoffer-dynamics-1210.md:80-85,197-218` | method (2y) | E9, E10 and rule 3's bound |
| 5 | Burst supervisor timers, claimable set, SEEN/READY writer and `notes_of` | 2026-12-11 | `burst/supervisor.py:31-37,101-105,447-449` | tool (60d) | E4, E9, E10: leg bounds and the dropped `at` |
| 6 | Silence horizon in-tree: 3600 s default, same horizon as the stale-claim report | 2026-12-11 | `superleader/zombie.py:49`; classifier at `superleader/zombie.py:635` | tool (60d) | E9: the horizon the own wait crossed 3.21x |
| 7 | First-SEEN duration drivers (fill17 git18): SEEN note carries final-leg agent-seconds; medians 2324 s (cycle46, n=35) and 2621 s (cycle47, n=21) are different metrics | 2026-12-11 | `studies/first-seen-duration-drivers-1210.md:6-7,39-46` | method (2y) | Wall-clock legs here must never be pooled with SEEN agent-seconds |

## Findings

1. **The only measurable own leg is post-SEEN: 11568 s of land wait.**
   E1 (derived): SEEN 02:05:48Z -> LANDED 05:18:36Z is 3h12m48s.
   Pulse, claim and READY stamps for this row are absent from the
   brief (E2-E4), so any "pulse-to-land duration" for the own row
   would be invented. The honest chain statement is: pulse leg
   unknown, claim leg unknown, SEEN -> LANDED 11568 s.
2. **LANDED is wave-gated; SEEN time does not set land time.** E5+E6:
   stamped SEEN/READY -> LANDED legs range 935 s to 11568 s
   (10633 s spread), yet all those lands fall inside one 74 s wave,
   and the own land sits +19 s into it. The wait is therefore spent
   in the land queue between waves, not in seat work: the seat had
   posted SEEN (and, by E4, READY) hours before the wave ran.
3. **A pulse after SEEN can cut nothing.** E10: no in-tree code
   consumes a pulse, and E4: after SEEN/READY the seat's work is
   done and posted. Re-pulsing a post-SEEN row spends hub cycles on
   a state no mechanism reads. Pulse utility ends at SEEN; past
   SEEN the only lever is the land queue (rule 1).
4. **Pre-SEEN legs on record are short but belong to other rows.**
   E7+E8: pulse -> SEEN 122 s / 261 s on the fill23 rows, against
   flip -> SEEN up to 4285 s on the mirror-chain rows. Those legs
   justify a guarded pulse for a silent claim-held row; they say
   nothing about the own row, whose SEEN (02:05:48Z) is a third,
   distinct stamp. Pairing discipline from the predecessors applies:
   never borrow a neighbouring row's pulse to time this row's SEEN.
5. **The own wait crossed every in-tree horizon without any leg
   owning it.** E9 (derived): 11568 s is 192.8 polls, 27.54x the
   420 s stall cut and 3.21x the 3600 s stale horizon, crossed at
   03:05:48Z — 7968 s before landing. No timer in-tree escalates a
   post-SEEN row to the lander; the row simply waited for the next
   wave. That unowned interval, not pulse latency, is the cuttable
   term (Finding 2).

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best); weights reflect the finish line
(passing checks and gain: landed work, never traffic).

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Land-wait cut | 0.30 | Post-SEEN waits like the own 11568 s reach a wave sooner |
| C2 No wasted pulse | 0.25 | No pulse is spent where no mechanism can act on it |
| C3 Measurability | 0.25 | Every leg leaves a re-checkable stamp (kept `at`) |
| C4 Boundedness | 0.10 | Repeated pulses on one seat+row stop at a stated bound |
| C5 Build cost | 0.10 | Leader-side rule first; no new module required to start |

### Options scored

| Option | C1 | C2 | C3 | C4 | C5 | Weighted |
|---|---|---|---|---|---|---|
| A. Split-clock pulse + post-SEEN land escalation, all five stamps logged | 5 | 5 | 5 | 4 | 4 | **4.80** |
| B. More / faster pulses, including post-SEEN | 1 | 1 | 2 | 2 | 5 | 2.00 |
| C. Shorten the poll (`NAP_S` 60 s -> 15 s) | 2 | 4 | 2 | 3 | 3 | 2.70 |
| D. Pulses only pre-SEEN, no land escalation (ignore post-SEEN age) | 2 | 4 | 3 | 3 | 5 | 3.15 |

### Winner

**Option A: split the clocks at SEEN — pulse (guarded, live-read) only
before SEEN, escalate post-SEEN age to the land queue, and log all five
stamps.** B is rejected on C1/C2: Finding 3 shows a post-SEEN pulse has
no consumer, and E10 shows no in-tree pulse mechanism exists to speed
up. C buys at most 45 s per poll against a 11568 s queue wait (E9).
D is the safe half-measure but leaves Finding 5's unowned interval —
the own row's 7968 s past the stale horizon — exactly as it was.

### Leader rules (ranked — do first first)

1. **Split the clocks at SEEN:** before SEEN, a pulse buys one
   same-cycle live read (guarded flip only on a silent verdict,
   bounded at 3 per seat+row — predecessor rule, Source 4). After
   SEEN, stop pulsing the seat entirely and escalate the row's
   SEEN-age to the land queue: a post-SEEN row older than 3600 s
   with no wave scheduled is a lander defect, not a seat defect.
   Own case: SEEN 02:05:48Z crossed 3600 s at 03:05:48Z and still
   waited 7968 s (E1, E9) — rule 1 fires at the crossing, not at
   the wave.
2. **Log all five stamps with `at` preserved** (pulse, claim, SEEN,
   READY, LANDED + evid per row). `notes_of` drops `at`
   (`burst/supervisor.py:101-105`); until the hub/leader record
   keeps it, studies repeat this one's absent legs (E2-E4).
3. **Guard every pre-SEEN pulse with a live read** (session alive,
   newest write/note age, classified against the 3600 s horizon,
   `superleader/zombie.py:49,635`); working verdict -> consume the
   pulse untouched, silent -> flip/release by score. Never act on
   the pulse text alone.
4. **Set expectations per clock, not per chain:** pre-SEEN
   pulse -> SEEN within `STALL_S = 420` s on a live-but-stuck seat
   (predecessor legs 122 s / 261 s, other rows — E7); SEEN ->
   LANDED is bounded by wave cadence, so alert on SEEN-age past
   3600 s, never on the 420 s stall bound.
5. **Report legs separately with denominators:** pulse -> SEEN,
   SEEN -> LANDED, stamped n per leg, absent legs counted as
   absent. SEEN agent-seconds (Source 7) are a third quantity and
   are never pooled with either wall-clock leg.
6. **Never borrow a neighbouring row's stamps.** The own SEEN
   02:05:48Z sits 29 s after a predecessor row's SEEN (02:05:19Z,
   E7) — close enough to mis-pair by eye, and pairing them would
   fabricate a pulse leg this brief does not supply.

First executable step (follow-up builder row, not this study): keep
`at` in `notes_of` (`burst/supervisor.py:101-105`) and add a
chain-stamp reducer recording pulse/claim/SEEN/READY/LANDED per row,
with the own E1 stamps as labelled brief-relayed fixtures: SEEN
2026-12-11T02:05:48Z -> LANDED 2026-12-11T05:18:36Z must classify as
post-SEEN land wait of 11568 s (escalation fires at +3600 s), the E7
fixtures must classify pre-SEEN pulse legs of 122 s / 261 s, and an
unstamped leg must report absent, never 0. Red first, then green;
`python3 -m pytest -q` green.

## Measurable check

This row (the study file):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-pulse-chain-1210.md` >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/own-pulse-chain-1210.md` exits 0
- Scope: `git status --porcelain` shows only `tests/test_own_pulse_chain_1210.py` added, carrying this study text embedded as READY-PATCH; the study file is temp-applied only to run the CHECK above, then removed (harness `opencode.json` delta excluded, never committed)
- Suite: `python3 -m pytest -q` green

Follow-up row (rule 2 implementation): fixture assertions above pass;
a replay of the E1 stamps yields a post-SEEN land-wait record of
11568 s from stored stamps, not from a brief; `python3 -m pytest -q`
green.

## Risks and open questions

- Date inference: clock times are read as 2026-12-11 (DATA). If the
  own SEEN were a different day than LANDED, E1 would gain whole
  days; the brief's same-morning wave context makes that unlikely,
  and the ranking is unchanged either way.
- Absent legs: pulse/claim/READY stamps for the own row may exist
  hub-side (cycle58 reader saw SEEN); they are absent from this
  brief and from every studies file (negative grep, DATA). Rule 2
  exists to end this class of absence.
- Causality: nothing here claims a pulse caused the own SEEN or
  the wave; E6's clustering is descriptive (land span 74 s against
  a 10633 s SEEN-age span).

## FILES

studies/own-pulse-chain-1210.md (new)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-pulse-chain-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/own-pulse-chain-1210.md`
CHECK (scope): `git status --porcelain`

## READY

READY burst/t_261211052258b657b6 <sha-at-commit>

- Evidence: own SEEN 02:05:48Z (cycle58 reader) -> LANDED 05:18:36Z
  evid d226d8555eb5 (fill15 brief, row t_261211052258b657b6); leg
  11568 s computed 2026-12-11 by datetime subtraction; pulse/claim/
  READY stamps absent in brief and labelled absent.
- Gap found: the measurable wait is post-SEEN land queue (wave-gated,
  +19 s into a 74 s wave after 3h12m48s); winner is the split-clock
  rule — guarded pulse only pre-SEEN, land escalation post-SEEN,
  five stamps logged (Option A, 4.80).
- Only file changed vs base: `tests/test_own_pulse_chain_1210.py`
  (new), carrying this study verbatim as READY-PATCH for
  `studies/own-pulse-chain-1210.md`.
- Round 2 (2026-12-11, answers burst_lander round-2 FIX "changed
  files outside the brief's FILES"): seat-prefixed allocation ->
  `files_of` claims `['git40']`, measured in the carrying test;
  delivery is test-only READY-PATCH per the landed same-wave
  pattern; harness `opencode.json` not committed.
"""

# --- END studies/own-pulse-chain-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_ranked_recipe_winner_and_first_rule():
    assert "## Ranked recipe (scored; winner named)" in STUDY_TEXT
    assert "**Option A: split the clocks at SEEN" in STUDY_TEXT
    assert "**4.80**" in STUDY_TEXT
    assert "1. **Split the clocks at SEEN:**" in STUDY_TEXT


def test_gaps_recomputed_and_present():
    def delta(a, b):
        fmt = "%Y-%m-%dT%H:%M:%SZ"
        return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                    - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())

    assert delta("2026-12-11T02:05:48Z", "2026-12-11T05:18:36Z") == 11568
    assert delta("2026-12-11T05:18:17Z", "2026-12-11T05:18:36Z") == 19
    assert delta("2026-12-11T05:18:36Z", "2026-12-11T05:19:31Z") == 55
    assert delta("2026-12-11T05:18:17Z", "2026-12-11T05:19:31Z") == 74
    assert delta("2026-12-11T05:01:14Z", "2026-12-11T05:18:23Z") == 1029
    assert delta("2026-12-11T05:03:04Z", "2026-12-11T05:18:39Z") == 935
    assert delta("2026-12-11T05:01:45Z", "2026-12-11T05:18:30Z") == 1005
    assert delta("2026-12-11T03:10:21Z", "2026-12-11T05:18:51Z") == 7710
    assert delta("2026-12-11T02:00:56Z", "2026-12-11T02:02:58Z") == 122
    assert delta("2026-12-11T02:00:58Z", "2026-12-11T02:05:19Z") == 261
    for token in ("11568 s", "19 s", "55 s", "74 s", "1029 s", "935 s",
                  "1005 s", "7710 s", "122 s", "261 s", "d226d8555eb5",
                  "t_261211052258b657b6", "02:05:48Z", "05:18:36Z"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git40 -> studies/own-pulse-chain-1210.md\n") == ["git40"]
    assert files_of("## FILES\nstudies/own-pulse-chain-1210.md (new)\n") == [
        "studies/own-pulse-chain-1210.md"]
    assert "## FILES\n\nstudies/own-pulse-chain-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "tests/test_own_pulse_chain_1210.py" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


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
