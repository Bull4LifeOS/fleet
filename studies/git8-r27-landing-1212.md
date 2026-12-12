# git8 r27 landing (fill21 audit): fill19 study row t_2612120048317a3112, LANDED e3fb2b3b81f5

Study date: 2026-12-12
Row: t_2612120150172bffe5 (git8, SL-GOAL fill21)
Slug: studies/git8-r27-landing-1212.md
Question: the burst_lander wave of 2026-12-12 flushed a 26-READY cohort
(01:39Z-01:43:19Z, brief clock): 23 rows LANDED, 3 went FIX->todo. My allocated
row t_2612120048317a3112 (the fill19 study own-r27-landing-1210 itself) LANDED
as e3fb2b3b81f5 at 2026-12-12T01:43:14Z (brief clock). What is its full note
chain, its READY->LANDED latency, was it first-try, and what ranked lesson
does this one landing carry for the fleet?

Freeze: fill21 brief, cohort window 01:39Z-01:43:19Z on 2026-12-12 and leader
probe 2026-12-12T01:49:57Z (OPEN=0 for this seat). Git-side clocks were
measured in this checkout on 2026-12-12 at HEAD 73d19559f212. Provenance
tiers, as the predecessor study used (studies/own-r27-landing-1210.md:11-16,
2026-12-12): **B** brief-supplied (hub relayed), **G** measured in git this
run, **C** code read this run, **D** derived by stdlib `datetime` from quoted
clocks. `tools/test_study_door.py` does not exist in this checkout
(`tools/` read 2026-12-12 holds only `study_freshness_check.py`), so the
FIRST-GO STUDY note lives on this, the row's only file, as the landed study
rows do (studies/own-r27-landing-1210.md:17-20, read 2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit my landed fill19 row t_2612120048317a3112 (LANDED
  e3fb2b3b81f5, 2026-12-12T01:43:14Z brief clock, Tier B): reconstruct its
  note chain SEEN/BURST/mirror -> READY at/by -> LANDED sha/at, price
  READY->LANDED or bracket it, say first-try or not, verify the landed sha
  myself instead of assuming squash equivalence, then rank fleet lessons
  (first = do first). Done-when: evidence table with timestamps + LANDED
  sha, >= 5 dated sources, ranked conclusion, this file only, brief CHECK
  grep >= 5, READY note with sha.
- **BEST**: The git object is fully verifiable locally (ancestor commit,
  1 file, +274, wave position 21/23), and it carries a second, quieter
  finding: the commit clock and the LANDED-note clock are two different
  legs, ~180 s apart wave-wide, so any "READY wait" read off git times
  alone is measuring lander-note lag, not wait. The honest deliverable is
  the verified legs, an explicit bracket for READY->LANDED, and a ranked
  rule that publishes the missing READY clock.
- **DATA**: Brief clocks (B): cohort 01:39Z-01:43:19Z 2026-12-12, 23 LANDED
  + 3 FIX->todo (git5/git14/git41), this row LANDED 2026-12-12T01:43:14Z,
  probe 2026-12-12T01:49:57Z OPEN=0. Git clocks (G): e3fb2b3b81f5 author =
  committer 2026-12-12T01:40:14Z, parent dd02060e10a7, 1 file +274; wave
  6e1880cfd509 (01:39:23Z) .. b2ce2e3a36b6 (01:40:17Z), 23 commits, this row
  #21. Code (C): `notes_of` drops note `at` (burst/supervisor.py:101-105,
  read 2026-12-12); board row time keys include `claimed_at`
  (superleader/fleet_aging.py:10,34, read 2026-12-12). No SEEN/BURST/READY
  note for this row exists in this checkout (grep 2026-12-12: the row id
  appears only inside its own landed study) — so those legs are brackets,
  never point values: no number is invented below.
- **PLAN**: (1) decode the filing instant from the row id; (2) resolve the
  brief's LANDED sha in local git and check ancestry, diff, and wave
  position; (3) keep commit clock and LANDED-note clock as separate legs;
  (4) bracket READY->LANDED and the claim leg inside [filed, LANDED];
  (5) set the row against the wave endpoints and the predecessor subject
  row; (6) rank rules, first = do first.
- **DONE-10/10**: note-chain table with every stage measured, absent, or
  bracketed and its tier named; squash-equivalence verdict from the local
  object, not the note text; READY->LANDED leg priced or bracketed with
  the reason; first-try verdict qualified by its tier; >= 5 dated sources
  inventoried; ranked conclusion with a winner and first executable step;
  CHECK line measured, not claimed; one file only.

## Question

The allocated row is not the planner row my predecessor studied. The
predecessor (studies/own-r27-landing-1210.md, 2026-12-12) studied the SL-PLAN
r27 subject row t_261211215248f3545b, LANDED 2026-12-12T00:02:07Z (Tier B
there). This audit studies the predecessor study's own row,
t_2612120048317a3112 (fill19), which landed in the 01:39Z-01:43:19Z wave
2026-12-12 as e3fb2b3b81f5 (Tier B sha + LANDED time). Conflating the two rows
would move every leg by ~101 minutes; the distinction table below keeps
them apart.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Allocated row filed, row-id digits `261212004831` parsed YYMMDDHHMMSS | t_2612120048317a3112 | 2026-12-12T00:48:31Z | G (encoding E9) | filing instant; left bracket for claim and READY |
| E2 | SEEN/BURST/mirror notes for this row: absent from this checkout — repo grep for the row id hits only its own landed study (studies/own-r27-landing-1210.md:4,177,272, read 2026-12-12) | t_2612120048317a3112 | — | G (grep, this run) | early-chain stages are unmeasurable here; bracketed below, not estimated |
| E3 | READY note (at/by) for this row: absent in-tree; the mechanism exists but drops the clock — `notes_of` keeps `by`+`note`, drops the event `at` epoch | `burst/supervisor.py:101-105` | code read 2026-12-12 | C | READY->LANDED cannot be a point value from this checkout |
| E4 | Landed commit e3fb2b3b81f5606172019ec53eb9763b70ae1396, parent dd02060e10a77ad4, adds studies/own-r27-landing-1210.md only (1 file, +274, -0); author = committer 2026-12-12T01:40:14Z; merge-base ancestor of HEAD 73d19559f212; `git diff e3fb2b3b81f5 HEAD -- studies/own-r27-landing-1210.md` is empty | t_2612120048317a3112 | 2026-12-12T01:40:14Z | G (`git show`, this run) | the brief's LANDED sha resolves locally to this exact commit; content intact at HEAD |
| E5 | LANDED note for the allocated row | t_2612120048317a3112 | 2026-12-12T01:43:14Z | B (fill21 brief, git8 allocation) | commit -> LANDED leg = 180 s (D) |
| E6 | Wave commit clock: 23 commits 6e1880cfd509 01:39:23Z .. b2ce2e3a36b6 01:40:17Z (54 s), this row #21 at 01:40:14Z, parent dd02060 at 01:40:12Z (+2 s) | main branch | 2026-12-12T01:39:23Z-01:40:17Z | G (`git log`, this run) | wave shape on the commit clock; first flip git9, last git2 |
| E7 | Wave LANDED-note clock (brief): flips 01:42:24Z (git9, first) .. 01:43:19Z (git2, last), 55 s; this row 01:43:14Z, 5 s before the last flip, 50 s after the first | 26-READY cohort | 2026-12-12T01:42:24Z-01:43:19Z | B (fill21 brief) | wave shape on the note clock; order matches E6 at both ends and at this row (#21 of 23, then git1, then git2) |
| E8 | Cohort accounting: 23 LANDED + 3 FIX->todo = 26 READY (brief); FIX seats git5/git14/git41, this seat not among them | cohort | 2026-12-12 | B (fill21 brief) | first-try verdict for this row is Tier B cohort accounting plus E2's absence of any FIX note in-tree |
| E9 | Row-id filing encoding validated on 365 matched rows, 0 negative latencies, author == committer on all 365 | `tests/test_dispatch_order_effects_1210.py` (embedded study) | read 2026-12-12; study dated 2026-12-10 | C/G there (via predecessor E9) | E1's filing instant is the same proxy family; e3fb2b3 itself satisfies author == committer (E4) |
| E10 | Leader probe: this seat OPEN=0 | git8 seat | 2026-12-12T01:49:57Z | B (fill21 brief) | LANDED -> probe-zero leg = 403 s (D) |
| E11 | This fill21 row filed, row-id digits `261212015017` | t_2612120150172bffe5 | 2026-12-12T01:50:17Z | G (decode, E9 family) | refill followed the probe by 20 s (D); LANDED -> refill = 423 s (D) |
| E12 | Original branch sha for this row: no `burst/t_2612120048317a3112` ref in this clone (read 2026-12-12) | t_2612120048317a3112 | — | G (ref listing) | squash equivalence vs the branch tip cannot be checked here; E4 is the check that can be made |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E4/E5/E10/E11)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> commit | 2026-12-12T00:48:31Z -> 01:40:14Z | **3103 s = 51m43s** | D (E1/E4) |
| commit -> LANDED note | 01:40:14Z -> 01:43:14Z | **180 s = 3m00s** | D (E4/E5) |
| **filed -> LANDED (total)** | 00:48:31Z -> 01:43:14Z | **3283 s = 54m43s** | D (E1/E5) |
| filed -> claim | inside [filed, commit] | bracket 0-3103 s | D (E1/E4; E2/E3) |
| READY -> LANDED | READY instant absent (E3); READY precedes LANDED and follows filing | bracket 0-3283 s; **not** the 180 s leg above | D (E1/E5; E3) |
| LANDED -> zero-seat probe | 01:43:14Z -> 01:49:57Z | 403 s = 6m43s | D (E5/E10) |
| LANDED -> refill row filed | 01:43:14Z -> 01:50:17Z | 423 s | D (E5/E11) |

## Squash-equivalence verdict (verified, not assumed)

The brief's LANDED sha e3fb2b3b81f5 (Tier B note text) was resolved in local
git this run (E4): it is a real commit on HEAD's ancestry, its parent is the
wave commit dd02060e10a7, its diff adds exactly the one study file (+274),
and that file is byte-identical between e3fb2b3 and HEAD. What cannot be
verified here is equality with the builder branch tip: no branch ref for
this row survives in this clone (E12), and the commit's author = committer
time is the lander apply time (01:40:14Z, E4), so branch-side commit times
are not preserved to compare. Verdict: **landed-object equivalence holds**
(the sha on main is the landed work, intact); **branch-tip equivalence is
unverifiable in this checkout** and is not claimed.

## Findings

**F1 - The note chain before READY is absent in-tree, so READY->LANDED is a
bracket, and the 180 s commit->LANDED leg must not be quoted as READY
wait.** SEEN/BURST/mirror/READY instants exist only as board events; this
checkout carries none for the row (E2) and the reader code drops their `at`
(E3). READY->LANDED is therefore the provable bracket 0-3283 s (Stage
table). The closest measurable leg, mainline commit -> LANDED note, is
180 s — a different quantity (lander apply -> note posting). Quoting 180 s
as "READY wait" would understate the true wait by exactly the unknown
READY->commit span.

**F2 - Two clocks, one wave, a systematic ~180 s offset.** The commit wave
spans 54 s (01:39:23Z-01:40:17Z, E6, Tier G); the brief LANDED-note wave
spans 55 s (01:42:24Z-01:43:19Z, E7, Tier B). Endpoint lags: first flip
01:39:23Z -> 01:42:24Z = 181 s; last flip 01:40:17Z -> 01:43:19Z = 182 s;
this row 180 s (all D, 2026-12-12). Order is preserved at the ends and at
position #21 (E6/E7). The offset is wave-shaped, not seat-shaped: the
LANDED notes post as one batch ~3 minutes after the commits land. Any
latency read that pools the two clocks manufactures a phantom ~180 s.
(Note the predecessor's singular landings in the 2026-12-11/12 r27 cohort
showed commit -> LANDED legs of 107-141 s, studies/own-r27-landing-1210.md
Cohort table, 2026-12-12; the batch wave's uniform ~180 s is a different
regime, n = endpoints + this row, stated as a pattern not a law.)

**F3 - First-try, by cohort accounting (Tier B), with no contrary in-tree
evidence.** The brief accounts all 26 READY rows: 23 LANDED, 3 FIX->todo at
seats git5/git14/git41 (E8). This seat is not a FIX seat, and no FIX note
for the row exists in-tree (E2). So the row landed first-try as far as any
evidence reachable here can show; a FIX that lived only on the board would
not be visible in this checkout, which is exactly F1's gap.

**F4 - The seat refilled on the census clock, 423 s after LANDED — much
faster than the predecessor's 2693 s, same mechanism.** This seat LANDED at
01:43:14Z (E5), probed OPEN=0 at 01:49:57Z (E10, 403 s later), and this
fill21 row was filed at 01:50:17Z (E11, 20 s after the probe). Refill was
triggered by the zero-seat probe, not by the LANDED event. The leg shrank
from the predecessor subject's 2693 s (2026-12-12T00:02:07Z -> 00:47Z
census, predecessor F6) to 423 s, but the driver is still census-time
assignment: had the probe run later, the seat would have sat idle with the
LANDED note already posted.

**F5 - Position in wave is not a seat verdict.** This row is #21 of 23 on
both clocks (E6/E7), 2-3 s behind its wave neighbours, having taken
3103 s filed -> commit (Stage table). Neighbours' filed->commit spans are
not priced here (their row ids are in commit messages, E6, but their
LANDED legs are Tier B): a tail position in a 54 s commit wave says the
lander applied it late in the batch, nothing about the seat's work leg,
which F1's bracket (0-3103 s claim split, E2/E3) leaves unattributed.

**F6 - The predecessor's R1 is decidable now in one leg and still open in
the other.** Predecessor R1 (export `claimed_at` beside done_at,
studies/own-r27-landing-1210.md:202-207, 2026-12-12) would split
filed -> commit here exactly as there: the board carries `claimed_at`
(E3 family: superleader/fleet_aging.py:10,34) and `notes_of` still drops
`at` (burst/supervisor.py:101-105, both read 2026-12-12, unchanged). This
row adds one new fact to that case: even with `claimed_at` exported,
READY->LANDED would remain unmeasurable from git alone unless the READY
note's `at`/`by` are exported too, because the commit clock is lander time
(E4) and lags the note clock by ~180 s wave-wide (F2).

## Distinction table (three git8 rows, do not conflate)

| Row | Role | Filed (decode) | Commit (git) | LANDED (brief) |
|---|---|---|---|---|
| t_261211215248f3545b | SL-PLAN r27 A B subject of the predecessor study | 2026-12-11T21:52:48Z | a4a92bbea3cf 2026-12-12T00:00:19Z, 1 file +34 | 2026-12-12T00:02:07Z |
| t_2612120048317a3112 | fill19 study row = predecessor study itself; subject of this audit | 2026-12-12T00:48:31Z | e3fb2b3b81f5 2026-12-12T01:40:14Z, 1 file +274 | 2026-12-12T01:43:14Z |
| t_2612120150172bffe5 | this fill21 audit row | 2026-12-12T01:50:17Z | — | — |

## Sources

Date classes: tool/data sources within 60 days of 2026-12-12; methods within
2 years; proven math any age (named, not counted in the dated tally).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill21 row brief t_2612120150172bffe5 (this task): cohort window, 23 LANDED + 3 FIX (git5/git14/git41), git8 allocation LANDED e3fb2b3b81f5 at 01:43:14Z, probe 2026-12-12T01:49:57Z | 2026-12-12 | data (board relay), 0d | E5, E7, E8, E10 |
| S2 | Commit e3fb2b3b81f5606172019ec53eb9763b70ae1396 (allocated row), 1 file +274, author = committer | 2026-12-12T01:40:14Z | tool/git, 0d | E4, squash verdict |
| S3 | Wave commits 6e1880cfd509 (git9 first) .. b2ce2e3a36b6 (git2 last), 23 commits in 54 s, parent chain via dd02060e10a7 | 2026-12-12T01:39:23Z-01:40:17Z | tool/git, 0d | E6, F2 endpoints |
| S4 | studies/own-r27-landing-1210.md (git8 fill19, the landed work itself): subject-row legs, cohort commit->LANDED 107-141 s, R1 export proposal | 2026-12-12 | tool/study, 0d | distinction table, F2, F4, F6 |
| S5 | studies/ready-to-landed-latency-1210.md (git50 fill17): READY->LANDED bounds discipline, wave endpoint arithmetic | 2026-12-10 | tool/study, 2d | F1 bracket method |
| S6 | tests/test_dispatch_order_effects_1210.py (embedded study): row-id filing encoding validated n=365, author == committer | 2026-12-10 | tool/study, 2d | E1, E9, E11 |
| S7 | burst/supervisor.py:101-105 `notes_of`; superleader/fleet_aging.py:10,34 row time keys (this worktree) | read 2026-12-12 | tool/code, 0d | E3, F6 |
| S8 | tools/study_freshness_check.py (this worktree): 60-day tool / 2-year method thresholds; `tools/test_study_door.py` absent | read 2026-12-12 | tool/code, 0d | STUDY-note placement, CHECK |

Dated tally: S1-S8 = 8 dated sources, all within the 60-day tool/data
class. Proven math (not counted): duration arithmetic and ratios (any age).
Nearest predecessors and the gap each leaves: S4 prices its subject row's
legs but cannot price its own landing (it was written before it);
S5 bounds READY->LANDED for the 2026-12-10 wave from endpoints but reads
one clock family; neither separates a batch wave's commit clock from its
LANDED-note clock. That separation (F2) is this file's contribution.

## Ranked rules for wave landings (first = do first)

Criteria: kill the two-clock confusion first, then the missing READY clock,
then refill latency. Winner is R1.

1. **R1 - Publish the wave's two clocks as two legs, always.** Every landing
   report carries commit time (git, Tier G) and LANDED-note time (board,
   Tier B) as separate named legs (E4/E5 here: 180 s apart, wave-wide
   180-182 s, F2). Never pool them into one "landing latency": the pooled
   number is lander-note lag wearing a wait costume. Cost: one extra column.
2. **R2 - Export READY `at`/`by` (and `claimed_at`) beside done_at.** The
   board writes all three; `notes_of` drops `at` (E3) and no export joins
   them to landed rows (E2), leaving READY->LANDED a 0-3283 s bracket here
   (F1/F6). This is predecessor R1 extended by the READY note itself; with
   it, F3's first-try verdict and F5's work leg become measurable instead
   of tier-qualified.
3. **R3 - Refill on the LANDED clock, not the probe clock.** This seat sat
   403 s from LANDED to probe-zero and 423 s to refill (E10/E11, F4) —
   better than the predecessor's 2693 s, same census-triggered mechanism.
   Assign the next row when the LANDED note posts; the probe then confirms
   instead of causing.
4. **R4 - Read wave position as lander order, never as seat speed.** #21 of
   23 on both clocks (E6/E7) with a 0-3103 s unattributed claim split (F5)
   prices batch order only. Seat judgments need R2's clocks first.
5. **R5 - Verify landed shas in local git before citing them.** The brief's
   sha resolved to an ancestor commit with an intact single-file diff
   (E4); the branch tip did not survive to compare (E12). Cite
   landed-object equivalence when that is what was checked; never upgrade
   it to branch-tip equivalence.

First executable step: **R1** as one reporting change — lander wave reports
print commit-clock and LANDED-note-clock legs side by side (the two clocks
in E6/E7 are both already observed; they are just never printed together).
Until R2 lands, READY->LANDED stays a labelled bracket, as printed above
(2026-12-12).

## Risks and open questions

- E5's LANDED clock (2026-12-12T01:43:14Z) and E7's wave endpoints are
  Tier B (brief-relayed); no in-tree artifact carries them. If the hub
  clock differs, the 180 s leg and the F2 offset move together;
  filed -> commit (3103 s, Tier G/D) is unaffected.
- F2's ~180 s offset rests on this row plus the two wave endpoints
  (n = 3 pairs, mixed tiers). It is a pattern to check on the next wave,
  not a constant to budget against.
- The claim split (filed -> claim vs claim -> commit, bracket 0-3103 s) and
  the READY instant are this row's named unknowns; R2 settles both for
  future rows and nothing settles them retrospectively here.
- Cohort n here is one allocated row plus wave endpoints; no fleet median
  or rate is claimed.

## Row handoff note

One file only: studies/git8-r27-landing-1212.md (this file). No code changed.
Allocated row t_2612120048317a3112 landed as commit
e3fb2b3b81f5606172019ec53eb9763b70ae1396 on 2026-12-12T01:40:14Z (G), LANDED
note 2026-12-12T01:43:14Z (B). Follow-ups that decide the open legs are R1
(two-clock reporting, no new data needed) and R2 (export READY `at`/`by` +
`claimed_at` beside done_at); no further study of this row's clocks is
needed — the surviving clocks are all in the Stage table above.

## FILES

- studies/git8-r27-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-r27-landing-1212.md`
  returned **62** dated lines (threshold: at least 5), measured
  2026-12-12.
- `python3 tools/study_freshness_check.py studies/git8-r27-landing-1212.md`
  returned exit 0: `dated=11 oldest=2026-12-10 reference=2026-12-12`
  (measured 2026-12-12).
- `python3 -m pytest -q` last line: `5069 passed, 4 skipped, 309 xfailed in 229.40s (0:03:49)`
  (checker sub-agent run, exit 0, measured 2026-12-12; this study-only
  file adds no code).
- `git status --porcelain` shows only this study file added by this row
  (a pre-existing harness edit to opencode.json was present at row start
  and restored, not committed, measured 2026-12-12).
