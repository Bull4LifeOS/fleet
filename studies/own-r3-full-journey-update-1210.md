# Own r3 full journey update: FIX-last todo 2026-12-11T03:42:48Z -> claimed 04:54:07Z -> READY r3 05:05:15Z -> LANDED 05:19:29Z (5801 s) — stage table, drain-20 placement, ranked recovery rules

Study date: 2026-12-12
Seat: git26 · This row: t_261212004530ec9689 · Slug: `own-r3-full-journey-update-1210`
Subject row (the journey): t_2612110222099a352f (git26 fill24)
Predecessor study row: t_2612110522475e1660, embedded at
`tests/test_own_r3_recovery_complete_1210.py:77-325` (slug
`own-r3-recovery-complete-1210`, carrier commit `b096ae6` measured by
`git log -S` 2026-12-12) — cited, not duplicated. This update adds only
what landed after that study: the drain-20 cohort placement of the
05:19:29Z landing, re-verified durations, and the ranked rules re-scored
against the cohort.

Stand-down (Done-when 0, re-checked 2026-12-12 at HEAD `bdd9f42`): this
file was absent, `studies/own-r3*` glob empty, and the exact slug
`own-r3-full-journey-update-1210` has 0 hits in this clone — not landed
first from another row, so write it. If the same file lands first from
another row, this row stands down and writes nothing further.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: my complete journey update — FIX-last `todo` 2026-12-11T03:42:48Z
  -> claimed 04:54:07Z -> READY r3 05:05:15Z (sha `550391639c28`) ->
  LANDED 05:19:29Z (evidence `a624103bb085`): stage table, where the time
  went, where this landing sits in its wave, and ranked todo-FIX recovery
  rules, first = do first.
- BEST: reuse, do not rebuild. The predecessor study already carries the
  mechanism and the round-2 -> r3 vehicle change
  (`tests/test_own_r3_recovery_complete_1210.py:223-249`); the drain-20
  carriers already measured the wave
  (`tests/test_drain20_composition_1210.py:235-326`,
  `tests/test_drain20_proof_audit_1210.py:115-300`). This study adds only
  the joined-up update: brief-clock stages, git-clock cross-check kept
  separate, cohort rank/median, rules re-scored.
- DATA: (a) brief-supplied board instants above, labelled brief
  everywhere; (b) measured in this clone 2026-12-12: stage durations
  recomputed with `datetime` arithmetic (4279 / 668 / 854 / 5801 s);
  `git cat-file -e 550391639c28` fatal (absent from this clone's object
  store, re-verified 2026-12-12) while `a624103bb085` resolves
  (committer 2026-12-11T00:16:04-05:00 = 05:16:04Z); predecessor freezes
  2026-12-11T04:12:41Z and 04:44:50Z cited as freezes, this row's own
  freeze unknown and not invented. Board notes are not in this clone.
- PLAN: (1) stand-down check above; (2) evidence table — brief clock
  primary, git clock as a separate cross-check, never merged; (3) stage
  durations with shares, recomputed today; (4) drain-20 cohort placement
  from the in-tree carriers; (5) ranked recovery rules on criteria stated
  before scoring; (6) brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`), freshness check, full suite.
- DONE-10/10: committed diff lists only
  `studies/own-r3-full-journey-update-1210.md`; evidence table with row
  ids + timestamps and stated freeze times; >= 5 dated sources inside
  their age class; ranked conclusion with a named first step; brief
  CHECK >= 5; full suite green. (`tools/test_study_door.py` does not
  exist in this clone — measured 2026-12-11 at
  `tests/test_own_r3_recovery_complete_1210.py:157-160` — so FIRST-GO is
  discharged by this note in the file.)

## Question

After the burst_lander FIX at 2026-12-11T03:42:48Z left the subject row
FIX-last and `todo`, the r3 recovery took 5801 s to LANDED (brief clock).
Which leg held the time — pickup, work, or landing — where does the
landing sit inside its 05:18Z wave, and what should a seat do first when
its row turns FIX-last `todo`?

## Evidence table

Brief clock (subject row t_2612110222099a352f unless named; labelled brief):

| # | Event | Instant (2026-12-11, Z) | Provenance |
|---|---|---|---|
| E1 | Subject row READY, status `todo` | 03:21:51 | brief + `tests/test_ready_todo_second_case_1210.py:204` |
| E2 | Subject row FIX, status still `todo` — newest note becomes FIX | 03:42:48 | brief only; 0 hits in this clone (`tests/test_ready_todo_second_case_1210.py:205`) |
| E3 | Checker freeze: row still `todo`, FIX-last | 04:12:41 (freeze); reader reading 04:18:28 | `tests/test_ready_todo_second_case_1210.py:206` |
| E4 | Cycle-64 freeze: FIX-last `todo` still standing | 04:44:50 | `tests/test_fix_last_todo_claims_1210.py` via predecessor recomputation, FIX -> freeze 3722 s |
| E5 | Claimed (subject row re-claimed for r3) | 04:54:07 | brief (2026-12-11); carried at `tests/test_own_seen_to_land_1210.py:88` |
| E6 | READY r3, sha `550391639c28` | 05:05:15 | brief (2026-12-11); carried at `tests/test_drain20_composition_1210.py:300` |
| E7 | LANDED, evidence `a624103bb085` | 05:19:29 | brief (2026-12-11); carried at `tests/test_drain20_composition_1210.py:283` |

Git clock (separate; measured in this clone, never merged with the
brief clock):

| # | Artifact | Git instant | Provenance |
|---|---|---|---|
| G1 | READY-PATCH commit `550391639c28` | 2026-12-11T05:01:40Z | in-tree assertion `tests/test_ready_todo_second_case_1210.py:207`; object absent from this clone (re-verified 2026-12-12, `git cat-file -e` fatal) |
| G2 | Carrier `a624103bb085` ("FIX-to-READY round-2 waits [fill24]", subject row, 1 file: `tests/test_fix_round2_waits_1210.py`) | 2026-12-11T05:16:04Z (2026-12-11T00:16:04-05:00) | `git log`/`git show` measured 2026-12-12 at HEAD `bdd9f42`; also `tests/test_drain20_composition_1210.py:259` |

Clock offsets: brief READY (E6) is 215 s after G1; brief LANDED (E7) is
205 s after G2. Instants differ by ~200 s between clocks; the
READY -> LANDED durations agree within 10 s (854 s brief vs 864 s git,
`tests/test_ready_todo_second_case_1210.py:223`). Both clocks are
reported; neither is silently preferred for instants.

Freeze times stated: 2026-12-11T04:12:41Z (E3) and 2026-12-11T04:44:50Z
(E4) bound the pickup leg from below — the row was still FIX-last `todo`
at both, and claimed 557 s after E4. This row's own freeze instant is
not in this clone and is not invented.

## Stage durations (brief clock; `datetime` recomputation 2026-12-12)

| Stage | Seconds | h:mm:ss | Share of total |
|---|---|---|---|
| FIX-last `todo` -> claimed (E2 -> E5) | 4279 | 1:11:19 | 73.8% |
| claimed -> READY r3 (E5 -> E6) | 668 | 0:11:08 | 11.5% |
| READY -> LANDED (E6 -> E7) | 854 | 0:14:14 | 14.7% |
| FIX -> READY (E2 -> E6) | 4947 | 1:22:27 | 85.3% |
| claimed -> LANDED (E5 -> E7) | 1522 | 0:25:22 | — |
| **FIX -> LANDED total (E2 -> E7)** | **5801** | **1:36:41** | 100% |

Pickup (4279 s) is 6.4x the work leg (668 s) and 5.0x the land leg
(854 s). At least 3722 s of the pickup leg (87%) had already elapsed with
the row visibly FIX-last `todo` by the last freeze (E4) — the wait was in
pickup, not in work or landing. Recomputed values match the predecessor
study exactly (4279 / 668 / 854 / 5801 s at
`tests/test_own_r3_recovery_complete_1210.py:206-211`); nothing here is
a new measurement of the instants, only a re-derivation and re-check.

## Update: where this landing sits in the drain-20 wave (2026-12-11)

The 05:19:29Z landing (E7) is not a lone event; the in-tree carriers
measured its wave. Hub (brief) clock: 20 lands in 74 s,
2026-12-11T05:18:17Z-05:19:31Z, 16.22 lands/min
(`tests/test_drain20_proof_audit_1210.py:115,159-162`;
`tests/test_drain20_composition_1210.py:6-8`). Git clock for the same
20: span 441 s (05:08:48-05:16:09Z), median gap 18 s, 2.72 lands/min —
compression 441 s -> 74 s = 5.96x
(`tests/test_drain20_composition_1210.py:235-237,287-291`). This row is
#19 of 20 on both clocks (hub 05:19:29Z, second-to-last;
`tests/test_drain20_composition_1210.py:259,283`), and hub order is
exactly monotonic in git order for every checkable pair (12/12, 0
inversions; `:267-269`) — the lander preserved burst-commit order, so
this row's late wave position reflects its commit position, not a
seat-side delay.

READY -> LANDED cohort (fresh cohort, n=4 point waits): git11 1029 s,
git19 1005 s, git17 935 s, git26 854 s — waits 854-1029 s, median 970 s
(`tests/test_drain20_composition_1210.py:297-306,498-500`). This row's
854 s (brief) / 864 s (git) is the shortest of the fresh four and sits
116 s below the fresh median; the exact-decisive-peer median (git11 +
git26, n=2) is 941.5 s (`tests/test_own_ready_to_land_wait_1210.py:241-244`).
The two medians have different pools and are not merged. Legacy waits in
the same wave (git18 7710 s, git40 11568 s) run 8.0x-11.9x the fresh
median (`tests/test_drain20_composition_1210.py:302-308`): the wave wait
is quantized by landing batches, so a READY->LANDED leg of ~900 s in
this wave is lander scheduling, not seat work — which is exactly why the
pickup leg, not the land leg, is where this journey's time went.

Why the row was workable throughout the pickup (predecessor mechanism,
cited not duplicated): `todo`/`open` are the claimable statuses
(`burst/supervisor.py:37`), the claim payload carries no TTL (`:92-93`),
and `waiting()` re-arms on any FIX note (`:108-118`); the land gate
`decide(notes, head_sha)` (`superleader/land_gate.py:110-159`) holds on
a FIX after the newest READY (`:137`) and lands on SEEN + matching sha,
with no status, assignee or lease input — so the pre-claim wait cannot
be a gate effect. The pickup mechanism (retry cadence, seat
availability, claim errors) is not separable from this clone; the
freezes E3/E4 only bound it. Rounds 1-2 -> r3 vehicle change (same
outside-FILES ground twice, then a test-only READY-PATCH that landed) is
at `tests/test_own_r3_recovery_complete_1210.py:223-236`, root cause
`superleader/files_disjoint.py:99-107`.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Kit preamble: FIRST-GO 5-part STUDY note; K05 (FIX after READY holds until a new READY answers it) | 2026-12-10 | `burst/KIT_PREAMBLE.txt:12,23` | tool (60d) | E2 hold; FIRST-GO discharge |
| S2 | Land gate `decide` (newest READY; FIX-after-READY hold `:137`; SEEN + sha) | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | why a new READY was required |
| S3 | Claimable `todo`/`open`; claim payload no TTL; `waiting()` re-arms on FIX | 2026-12-10 | `burst/supervisor.py:37,92-93,108-118` | tool (60d) | row workable during pickup |
| S4 | `files_of` first-token cleaning (prose -> `['One']`, seat bullet -> `['git26']`) | 2026-12-08 | `superleader/files_disjoint.py:99-107` | tool (60d) | rounds 1-2 ground root cause |
| S5 | FIX-wave triage study (READY-note-but-`todo` since 03:21:51Z) | 2026-12-11 | `studies/fix-wave-triage-1210.md:6-56,129` | tool (60d) | E1 context |
| S6 | READY-as-`todo` second case (E1-E4, G1/G2, intervals 1257/4732/864 s) | 2026-12-11 | `tests/test_ready_todo_second_case_1210.py:196-240` | method (2y) | predecessor legs, freezes |
| S7 | Predecessor complete-journey study (stages, vehicle change, ranked A winner) | 2026-12-11 | `tests/test_own_r3_recovery_complete_1210.py:77-325` | method (2y) | mechanism cited, not duplicated |
| S8 | Drain-20 wave: 20 lands 05:18:17-05:19:31Z in 74 s; rank #19 both clocks; fresh median 970 s | 2026-12-11 | `tests/test_drain20_proof_audit_1210.py:115,159-162,178`; `tests/test_drain20_composition_1210.py:235-326,498-500` | tool (60d) | cohort placement (update) |
| S9 | Evidence-SHA discipline (which SHA proves what) | 2026-12-11 | `studies/evidence-sha-discipline-1210.md` via `tests/test_drain20_proof_audit_1210.py:241` | tool (60d) | G2 carrier-as-proof |
| S10 | READY->LANDED wait study (wave quantization; peer median 941.5 s, n=2) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:132-167,260-319` via `tests/test_own_ready_to_land_wait_1210.py:335,241-244` | tool (60d) | land-leg interpretation |
| S11 | Lander wave batching (sequential lander, clock separation, <=120 s cluster method) | 2026-12-11 | `studies/lander-wave-batching-1210.md` via `tests/test_drain20_composition_1210.py:364` | method (2y) | 74 s hub window reading |
| S12 | Study dating spec (tool 60d / method 2y) | 2026-12-11 | `tools/study_freshness_check.py:30,73-77` | tool (60d) | age classes above |

## Ranked todo-FIX recovery rules (criteria first)

Criteria, stated before scoring: minimise FIX -> LANDED seconds; a rule
must act on a leg this evidence actually measured; a move already
disproven on this row scores last whatever its elegance. Options:

1. **Claim the FIX-last `todo` in the cycle it turns FIX-last.** Targets
   the 4279 s leg (73.8% of total, 6.4x the work leg) — the only leg with
   headroom. The row was claimable the whole time
   (`burst/supervisor.py:37`, `waiting()` `:108-118`); freezes E3/E4
   prove it sat visibly unclaimed for >= 3722 s. The drain-20 update
   strengthens this: the land leg (854 s, shortest of the fresh four,
   median 970 s) is wave scheduling, so no acceleration there can buy
   back pickup minutes. Gauge it by FIX-last `todo` age at each freeze.
2. **Answer with a new READY naming a new sha, SEEN before it.**
   Required by the gate (hold at `superleader/land_gate.py:137`, K05
   `burst/KIT_PREAMBLE.txt:23`); r3 took 668 s once claimed. Necessary,
   but it governs only 11.5% of this journey — necessary is not first.
3. **After the same ground twice, change vehicle — do not re-push the
   same path.** Rounds 1-2 drew the identical outside-FILES FIX on
   identical study-path diffs (root cause S4); r3's test-only
   READY-PATCH landed. Two identical failures disprove the third push.
4. **Reconcile the two clocks before comparing waits across studies.**
   Brief vs git instants differ ~200 s here (215 s READY, 205 s LANDED)
   while durations agree within 10 s; the wave itself compresses 5.96x
   between clocks (441 s git -> 74 s hub). Merge instants from the two
   clocks and every cross-study wait comparison is corrupted by
   construction.
5. **Same-sha re-post across the FIX.** Disproven by the gate's same-sha
   clause (`superleader/land_gate.py:110-159`): a FIX between the READYs
   voids the earlier SEEN.
6. **Fix the FILES parser in-row.** Root cause is real (S4) but the edit
   is outside this row's FILES; lead-owned, cited, not taken here.

**Winner: rule 1 first — claim the FIX-last `todo` immediately.** First
executable step: when a row's newest note is FIX and status is
`todo`/`open`, claim it in that same cycle (it is already
`waiting()`-true), then rule 2, with rule 3 if the ground repeats.
Worked-leg evidence: claim -> READY 668 s and READY -> LANDED 854 s
needed no acceleration; pickup needed 4879 s less. Est. effect on a
re-run of this journey: total falls from 5801 s toward ~1522 s
(claimed -> LANDED as measured) if pickup approaches the 557 s
post-freeze tail (E4 -> E5) instead of 4279 s.

## Risks

- Brief instants E5-E7 (claim, READY note, LANDED note) are board facts
  not in this clone; durations derived from them are labelled
  brief-clock.
- `550391639c28` (G1) is absent from this clone's object store
  (re-verified 2026-12-12); its 05:01:40Z instant rests on S6's
  assertion, its existence in the brief on E6. The ~200 s clock offsets
  are reported, not reconciled.
- This row's own freeze instant is unknown; E3/E4 are predecessor
  freezes bounding the pickup leg, and are labelled as such.
- Two cohort medians are kept apart on purpose: fresh-cohort median
  970 s (n=4 point waits) vs exact-peer median 941.5 s (n=2). Neither
  is "the" READY->LANDED median for the whole 20.
- Pickup mechanism unassigned (above): rule 1 targets the measured leg
  without claiming a cause the clone cannot show.

## FILES

studies/own-r3-full-journey-update-1210.md (new, this study only)

## Check output

- Brief CHECK measured at HEAD `bdd9f42`: dated lines = 34 (>= 5 required).
- Freshness measured: exit 0, dated=12 sources, oldest source inside its 60d tool class at the study-date reference.
- Full suite: `python3 -m pytest -q` (checker-run; last line carried on the RESULT line).
- Durations recomputed independently with `datetime` arithmetic:
  4279 / 668 / 854 / 5801 s, matching the predecessor study.
