# Own claim-to-land, wave18 update (git38 fill23 row): filed-to-LANDED 9192 s, final leg 217 s, landed 482 s before wave18 opened

Slug: `own-claim-land-wave18-1210` · Date: 2026-12-12 · Seat: git38 · Row: t_2612120045479e722b
(SL-GOAL fill27, cycle113 replacements; subject row t_261211024613246f33, git38 fill23)

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date (2026-12-12);
proven math is flagged, stated in bare years only, and not counted in the dated tally.

FILES: studies/own-claim-land-wave18-1210.md (new)

Snapshot/freeze, per cohort (never pooled): drain-20 lands 2026-12-11T05:18:17Z to
2026-12-11T05:19:31Z with checker freeze 2026-12-11T05:20:11Z (predecessor carrier);
wave18 lands 2026-12-11T05:27:27Z to 2026-12-11T05:28:19Z with checker END
2026-12-11T05:30:33Z; fill12 burst lands 2026-12-11T05:43:45Z to 2026-12-11T05:44:04Z
with reader freeze 2026-12-11T05:44:40Z. This study was measured 2026-12-12 on this
checkout; every count below names its cohort clock.

Stand-down (Done-when 0): `git log --all --oneline --
studies/own-claim-land-wave18-1210.md` returns 0 lines this run (2026-12-12) and the
path was absent before this file was written — not landed first from another row.

## STUDY note (5 parts, written before the first edit on this row, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; `find . -name
"*study_door*"` returns nothing in this checkout (measured 2026-12-12), so per
in-tree precedent (`studies/filing-claim-latency-1210.md:16-20`) the note ships
inside the deliverable.

- **ASKS:** For git38's own fill23 row `t_261211024613246f33`
  (claim->SEEN->READY->LANDED 2026-12-11T05:19:25Z, evid `a32a3180c5d7`): give the
  stage table again now that wave18 (2026-12-11T05:27:27Z-05:28:19Z) and the fill12
  burst (2026-12-11T05:43:45Z-05:44:04Z) exist as comparison cohorts, and rank
  latency rules (first = do first). Cite predecessors, never duplicate them.
- **BEST:** Update, not rewrite, the landed predecessor carrier
  `tests/test_own_claim_to_land_0524_1210.py` (git38 fill15, 2026-12-11), whose
  stage arithmetic is recomputed below from its two point clocks. Add only what
  0524 could not see: this row's LANDED instant sits 482 s *before* wave18 opens,
  in the earlier drain-20; wave18 SEEN durations and the fill12 burst then test
  whether final-leg waits measure work or drain position.
- **DATA:** Git-measured (G): landed commit
  `a32a3180c5d7530e702e46cb3285f7e61e6e4b18` 2026-12-11T05:15:48Z (verified this run
  with `git show -s`), adds `tests/test_claim_wave_duration_1210.py` only.
  Row-id filing 2026-12-11T02:46:13Z (encoding validated on 365 rows, predecessor
  E1). Brief-supplied (B): LANDED 2026-12-11T05:19:25Z; drain-20 window; wave18
  window and its five explicit SEEN durations 274/296/408/626/628 s; fill12 SEEN
  clocks git24 2026-12-11T05:23:52Z (380 s) and git47 2026-12-11T05:31:29Z (396 s).
  Honest negative, unchanged from 0524 E7: this row's claim, SEEN and both READY
  instants survive nowhere in this clone — those legs stay brackets.
- **PLAN:** (1) read predecessors (0524 carrier, git27 fill23 template, git36
  second journey, drain-20 composition/proof carriers, wave18 fastest-SEEN
  carrier, fill12-burst carrier); (2) recompute every delta with stdlib
  `datetime`; (3) place this row against drain-20, wave18 and fill12 cohorts
  separately; (4) rank latency rules scored on latency explained,
  replayability, cost, no-invented-data; (5) checker sub-agent runs the brief
  CHECK and the full suite.
- **DONE-10/10:** one new file `studies/own-claim-land-wave18-1210.md`; evidence
  table with row ids + timestamps / artifact + at-time and per-line provenance;
  >=5 dated in-threshold sources; ranked conclusion with winner first;
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 (brief CHECK); `git status` shows
  only this file added; full suite green with last line on the READY line.

## Question

Filed 2026-12-11T02:46:13Z, LANDED 2026-12-11T05:19:25Z: where did the 9192 s go,
 leg by leg — and does the wave18 cohort that landed minutes later change the
answer? The predecessor (0524, measured 2026-12-11) froze at 2026-12-11T05:20:11Z,
46 s after this row landed, before wave18 existed. This update keeps its
brackets, recomputes its arithmetic, and adds the two later cohorts as controls.

Definitions: Filing = row-id encoded time. Claim/SEEN/READY = hub notes.
LANDED commit = git commit time. LANDED note = board LANDED timestamp.

## Prior work read first (dated; read in this clone 2026-12-12)

1. **Predecessor carrier (this seat, this row)** —
   `tests/test_own_claim_to_land_0524_1210.py` (2026-12-11): filed->LANDED
   9192 s, commit->LANDED 217 s, claim->LANDED bracket [217, 9192] s,
   wave-hypothesis [8726, 8785] s, final-READY->LANDED 0-217 s. Reused whole;
   this file adds cohort placement only.
2. **git27 fill23 template** — `tests/test_fill23_claim_to_land_1210.py`
   (2026-12-11): subject `t_2612110246004bd5fb` filed 2026-12-11T02:46:00Z
   (13 s before this row), claim [02:53:00, 02:53:59]Z, LANDED
   2026-12-11T04:11:21Z, claim->LANDED 4642-4701 s.
3. **Drain-20 composition/proof** — `tests/test_drain20_composition_1210.py`
   (2026-12-11): git38 is land #18 at 2026-12-11T05:19:25Z evid `a32a3180c5d7`
   (`:282`); git36 sibling LANDED 2026-12-11T05:19:15Z evid `1bf7c051e997`,
   10 s earlier (`tests/test_second_row_journey_1210.py:102`).
4. **Wave18 fastest-SEEN** — `tests/test_fastest_seen_to_land_1210.py`
   (2026-12-11): five explicit SEEN durations 274/296/408/626/628 s (median
   408 s); git9 296 s landed 11th of 13 timed lands; Spearman rho = -0.90 on
   n=5 (computed there); SEEN-note->LANDED intervals 1315/1318/1606 s.
5. **Fill12 burst** — `tests/test_fill12_burst_19s_1210.py` (2026-12-11):
   5 fill12 + 2 fill7 lands 2026-12-11T05:43:45Z-05:44:04Z (19 s span);
   git24 SEEN 380 s at 05:23:52Z, git47 SEEN 396 s at 05:31:29Z.
6. **Filing / READY-wait methods** — `studies/filing-claim-latency-1210.md`
   (2026-12-11, snapshot-minute discipline) and
   `studies/ready-to-landed-latency-1210.md` (2026-12-10, provable bounds
   [864, 2874] s at n=21; never fabricate a median).

## Evidence table

Provenance: **G** = measured in git this run; **B** = brief/carrier-supplied
(2026-12-11 carriers above); **D** = derived by stdlib `datetime` this run.

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_261211024613246f33` -> 02:46:13) | subject row | 2026-12-11T02:46:13Z | G (encoding) | filing instant; left bracket for claim |
| E2 | Landed commit `a32a3180c5d7530e702e46cb3285f7e61e6e4b18`, adds `tests/test_claim_wave_duration_1210.py` only | subject row | 2026-12-11T05:15:48Z | G (`git show -s`) | evid sha exists from here; right bracket for claim/SEEN/READY |
| E3 | LANDED note, evid `a32a3180c5d7`, land #18 of drain-20 | subject row | 2026-12-11T05:19:25Z | B | commit->note = 217 s (D); +68 s into the 74 s drain (D) |
| E4 | Claim, SEEN, round-1 READY, FIX, final READY instants for subject row | subject row | unknown; inside (E1, E2) | honest negative (0524 E7, unchanged) | four of five named stages are bracket-only |
| E5 | Drain-20 window: 20 lands | fill15/drain20 carriers | 2026-12-11T05:18:17Z to 05:19:31Z (74 s span, D) | B | subject is a drain-20 land, not a wave18 land |
| E6 | Wave18 window: 18 lands, opens 482 s after subject LANDED (D) | wave18 carriers | 2026-12-11T05:27:27Z to 05:28:19Z (52 s span, D) | B | title cohort is a *later* control, never this row's wave |
| E7 | Wave18 SEEN agent durations, n=5: git46 274 s, git9 296 s, git1 408 s, git31 626 s, git33 628 s | wave18 rows | 2026-12-11 | B | median 408 s, mean 446.4 s (D); shortest SEEN (git46) landed last |
| E8 | Wave18 SEEN-note->LANDED n=3: git33 1315 s, git31 1318 s, git20 1606 s | git33/git31/git20 | 2026-12-11 (notes 05:05:40Z-05:01:12Z) | B+D | agent leg (274-628 s) is a fraction of the note-to-land interval |
| E9 | Fill12 burst: git24 SEEN 380 s -> LANDED 05:43:45Z; git47 SEEN 396 s -> LANDED 05:43:51Z | git24/git47 rows | 2026-12-11T05:23:52Z / 05:31:29Z | B | note->land 1193 s / 742 s (D); 19 s burst span for 7 lands (D) |
| E10 | Template control: git27 subject claim [02:53:00, 02:53:59]Z filed 13 s before subject | `t_2612110246004bd5fb` | 2026-12-11T02:46:00Z filed | B/G there | wave-hypothesis claim minute for subject; hypothesis only |
| E11 | Sibling in same drain: git36 fill23 LANDED 05:19:15Z evid `1bf7c051e997` | git36 row | 2026-12-11T05:19:15Z | B | subject lands 10 s after git36 (D) — drain neighbours, not causes |
| E12 | Same-drain READY/SEEN wait controls (0524 E8/E9): git18 READY->LANDED 7710 s; git26 READY r3->LANDED 854 s; git40 SEEN->LANDED 11568 s | git18/git26/git40 rows | 2026-12-11 | B+D there | subject final leg 0-217 s is shortest of the set |

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim | 02:46:13Z -> unknown in [E1, E2] | bracket 0-8975 s | D (E4) |
| filing -> claim (wave hypothesis only) | 02:46:13Z -> [02:53:00, 02:53:59]Z | 407-466 s | D from E10; NOT measured for this row |
| claim -> SEEN -> first READY -> FIX -> final READY | all unknown inside (E1, E2) | unbounded inside bracket | honest negative (E4) |
| final READY -> LANDED note | [05:15:48Z, 05:19:25Z] -> 05:19:25Z | 0-217 s | D (READY naming evid cannot precede E2) |
| landed commit -> LANDED note | 05:15:48Z -> 05:19:25Z | 217 s (2.4% of filed->LANDED, D) | G/B |
| **claim -> LANDED (total)** | unknown in [E1, E2] -> 05:19:25Z | **bracket 217-9192 s; wave-hypothesis 8726-8785 s** | D |
| filing -> LANDED (total) | 02:46:13Z -> 05:19:25Z | 9192 s = 2h33m12s | D (E1/E3) |

Cohort placement (D, each cohort separate): subject LANDED +68 s into drain-20
(E5), 482 s before wave18 opens and 534 s before it ends (E6), and
2026-12-11T05:43:45Z minus subject = 1460 s before the fill12 burst opens.
Same-drain controls (E12) span final legs 0-217 s (subject) to 7710 s (git18):
within one 74 s drain, that 35x spread cannot be work done after READY.

## Findings

1. **This row is not a wave18 land — the cohort label is a control, not a
   membership (E5/E6).** Subject LANDED 2026-12-11T05:19:25Z in drain-20
   (05:18:17Z-05:19:31Z); wave18 opened 482 s later. Any "wave18 latency" for
   this row borrowed from wave18 clocks would be invented. The update value is
   the comparison, not a re-bucketing.
2. **The honest stage table is still a bracket table (E4).** Claim, SEEN and
   both READYs have no surviving clock in this clone; claim->LANDED is provably
   [217, 9192] s and [8726, 8785] s only under the E10 wave hypothesis. Wave18
   and fill12 carriers have the same shape (agent SEEN durations without
   SEEN-note instants for most rows, E7/E8) — publishing SEEN *durations*
   without note instants is the fleet-wide gap, not a git38 defect.
3. **SEEN duration does not order lands (E7).** Wave18's shortest SEEN
   (git46, 274 s) landed last at 05:28:19Z; git9 (296 s) landed 11th of 13
   timed; the longest pair (git31/git33, 626/628 s) landed 3rd/4th. The
   carrier's Spearman rho = -0.90 (n=5) stands. Ranking seats by SEEN seconds
   ranks the agent leg, not the drain.
4. **Note->land intervals dwarf agent legs (E8/E9).** Wave18 n=3 intervals are
   1315-1606 s against agent legs of 274-628 s; fill12 git24 is 1193 s
   note->land on a 380 s leg. Subject's only comparable leg, commit->note
   217 s, is the small end — consistent with a row already at the drain head.
5. **Final legs are drain-quantized in all three cohorts (E5/E6/E9/E12).**
   Bursts land 7-20 rows in 19-74 s while same-drain final waits span
   0-7710 s. Position relative to the drain predicts the final leg; work
   proportional models do not. Report waits per drain, never pooled.
6. **Neighbours are not causes (E11).** git36 landed 10 s before subject in
   the same drain with a different journey (its own-journey carrier). Shared
   wave minutes explain filing/claim hypotheses (E10); they never supply
   this row's missing clocks.

## Ranked pipeline-latency rules (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** latency explained,
**C2** replayability (second reader derives same legs), **C3** cost (5 = note
habit today), **C4** no invented data (brackets where clocks missing).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Restart the clock at the final READY and publish the leg table on the row** (filing/claim/SEEN/final-READY/commit/LANDED, each B/G/D or bracket) | 5 | 5 | 5 | 5 | **20** |
| 2 | Report waits per drain wave with position-in-burst; never pool SEEN durations or READY waits across waves | 4 | 5 | 5 | 5 | 19 |
| 3 | Publish SEEN note instant + agent duration together; duration alone does not order lands (rho -0.90, n=5) | 4 | 4 | 5 | 5 | 18 |
| 4 | Bracket missing claim/SEEN/READY clocks between surviving point clocks; never borrow a sibling wave minute as fact | 4 | 5 | 4 | 5 | 18 |
| 5 | Ship a plain-path `FILES:` line first time so the delivery-form FIX leg never exists (0524 Finding 5) | 5 | 3 | 4 | 5 | 17 |
| 6 | Keep commit->LANDED-note as its own leg (here 217 s); do not add a claim TTL or READY cap to shorten tails | 2 | 4 | 5 | 5 | 16 |

**Winner: rule 1 (20/20), unchanged from 0524.** DO THIS FIRST: the next
claim-to-land READY note carries the stage table above — one note habit, no
code — because Findings 2-3 show the fleet's published clocks (SEEN durations
without instants, pooled waits) cannot order or explain lands without it.

First executable builder step (follow-up row): add
`tests/test_stage_clocks_in_ready_notes.py` red-first — a READY note carries
filed/claim/SEEN/final-READY/commit clocks or explicit brackets — then the
note-template line. Check: `python3 -m pytest -q` green.

## What would refute

- A hub note for `t_261211024613246f33` with claim outside
  [2026-12-11T02:46:13Z, 2026-12-11T05:15:48Z] refutes E1/E2 as brackets.
- A subject LANDED note after 2026-12-11T05:27:27Z would move the row into
  wave18 and refute Finding 1; the brief and drain-20 carrier both pin
  2026-12-11T05:19:25Z.
- A wave18 carrier showing SEEN duration positively ordering timed lands on
  n>=13 would refute Finding 3's rho = -0.90 (n=5) reading.

## Sources

Reference date: 2026-12-12. Read in this clone 2026-12-12 unless dated otherwise;
no network fetches.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | method: predecessor carrier, git38 fill15 own claim-to-land (0524) | 2026-12-11 | `tests/test_own_claim_to_land_0524_1210.py:71-263` | method (2y) | E1-E4, E12, stage arithmetic |
| S2 | method: git27 fill23 claim-to-land template | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` | method (2y) | E10 control, claim bracket |
| S3 | method: drain-20 composition (#18 git38) + git36 second journey | 2026-12-11 | `tests/test_drain20_composition_1210.py:282`; `tests/test_second_row_journey_1210.py:102` | method (2y) | E3, E5, E11 |
| S4 | tool: wave18 fastest SEEN->LANDED carrier (n=5 durations, rho -0.90) | 2026-12-11 | `tests/test_fastest_seen_to_land_1210.py:26-67` | tool (60d) | E6-E8, Finding 3 |
| S5 | tool: fill12 burst 19 s carrier (git24 380 s, git47 396 s) | 2026-12-11 | `tests/test_fill12_burst_19s_1210.py:126-127` | tool (60d) | E9 |
| S6 | method: filing-to-claim latency study (snapshot discipline) | 2026-12-11 | `studies/filing-claim-latency-1210.md` | method (2y) | bracket discipline |
| S7 | method: READY-to-LANDED latency bounds study | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2y) | per-wave waits, no fabricated median |
| S8 | tool: landed commit verified in git this run | 2026-12-11 | `a32a3180c5d7530e702e46cb3285f7e61e6e4b18` (`git show -s`) | tool (60d) | E2 |

Recent sources inside thresholds: S1-S8 = 8 sources.

## Foundational methods (not counted in the dated tally above)

- Interval bounding from endpoints (elementary, any age, not counted): a
  missing instant between two surviving clocks is the bracket between them.
- Little's law `L = lambda * W` (1961): proven math, any age, flagged not
  counted. Used qualitatively: without claim/SEEN instants, stage waits are
  not separately identifiable — hence brackets and per-cohort controls.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-claim-land-wave18-1210.md`
  gives >= 5 (exact count pasted on the READY line).
- Freshness: `python3 tools/study_freshness_check.py studies/own-claim-land-wave18-1210.md`
  exits 0 when run by the checker.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; pass count on READY).

## READY

READY: branch `burst/t_2612120045479e722b`, sha on this commit (see row note);
only `studies/own-claim-land-wave18-1210.md` added. CHECK (checker sub-agent,
2026-12-12): brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 59 (>=5);
freshness exit 0 (`dated=10 oldest=2026-12-10 reference=2026-12-12`); stage
arithmetic recomputed 9192/217/482/8975 s all match; full suite last line:
`5060 passed, 4 skipped, 309 xfailed, 4 warnings in 200.79s (0:03:20)`.

## FILES

- studies/own-claim-land-wave18-1210.md (new; only file changed on this branch)
