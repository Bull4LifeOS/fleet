# git22 wave39 landing at 07:13:51Z: filing->LANDED 1217 s, mirror-lagged (commits not in clone), 2nd of 17 enumerated

Slug: `git22-wave39-landing-1212` · Study date: 2026-12-12 · Seat: git22 · Row (this study): t_261212072047964a23
Subject row (audited land): t_261212065334473e46 (git22, fill17b wave39; landed 2026-12-12T07:13:51Z per fill17b brief allocation); this study audits that landing.
Subject artifact: `studies/git22-wave29-landing-1212.md` (this seat's prior landing audit, study date 2026-12-12) — prior cohort point on the same seat.

FILES: studies/git22-wave39-landing-1212.md (new, this study only)

Stand-down (Done-when 0): `studies/git22-wave39-landing-1212.md` was absent before
this file was written (2026-12-12; brief CHECK red first: no such file, exit 2) — not
landed first from another row. `glob studies/*wave39*` returns only the wave39
studies already present for other seats; this slug was absent.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does
not exist in this checkout (measured 2026-12-12: `tools/` holds
`study_freshness_check.py`, no `test_study_door.py`), so per in-tree precedent
(`studies/git22-wave29-landing-1212.md:23-28`, `studies/git38-wave38-landing-1212.md:14-20`)
the note ships inside the deliverable. It is not claimed that the named door test passes.

- **ASKS:** Audit git22's just-landed row `t_261212065334473e46` (done
  2026-12-12T07:13:51Z per fill17b brief): its note chain (claim/SEEN/mirror ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, then >=5 dated sources + a ranked
  conclusion (first = do first). Verify the landed sha yourself; never invent
  numbers.
- **BEST:** Extend, do not rebuild. This seat's own prior landing audits
  (`studies/git22-wave29-landing-1212.md`, `studies/git22-wave27-landing-1212.md`,
  `studies/git22-wave33-landing-1212.md`, 2026-12-12) already settle the seat's
  audit form (tiers M/B/NIC/D, span-difference rule, bracketed READY clocks).
  This study adds only the subject row's own 06:53-07:21Z wave39 landing and its
  mirror-lag status — a new cohort point, not a rewrite of the frozen files.
  `superleader/land_gate.py` (2026-12-09) is the gate a lander mirrors.
- **DATA:** (a) Measured 2026-12-12 in this worktree at HEAD
  `09c6b5746f7388368b95042cf9bb617c14c87364` (committer
  2026-12-12T02:54:52-05:00 = 2026-12-12T07:54:52Z): row-id filing clock for
  the subject (`t_261212065334473e46` -> 06:53:34Z) and this study
  (`t_261212072047964a23` -> 07:20:47Z); absence of any wave39 commit in the
  clone (mirror lag, measured 2026-12-12: `git log --all --grep` for the subject
  row id and for `wave39` both return 0 commits; `git rev-list --all` contains no
  commit whose subject names the subject row). (b) Brief-supplied (tier B):
  LANDED 2026-12-12T07:13:51Z, wave window 2026-12-12T07:13:43Z-07:15:04Z,
  leader probe 2026-12-12T07:20:09Z OPEN=0 for the 17 allocated seats, 17 allocated
  done times, git15 todo/FIX context, ~20 READY rows awaiting verdicts.
  (c) Derived this run with stdlib `datetime`: filing->LANDED 1217 s, LANDED->probe
  378 s, probe->study-filing 38 s, LANDED span of the 17 allocated 48 s
  (07:13:43Z-07:14:31Z). Claim/SEEN/mirror/READY instants and the landed commit
  sha/time are NIC (mirror lag) and stay brackets. No number is invented.
- **PLAN:** (1) stand-down slug check (done, above); (2) measure mirror lag in clone
  (row-id grep, wave39 grep, rev-list) and record freeze; (3) decode row-id clocks
  for subject and this study; (4) sort the 17 brief-allocated LANDED times and place
  the subject; (5) derive legs with stdlib `datetime`; (6) checker sub-agent runs
  brief CHECK, freshness and full suite.
- **DONE-10/10:** one new file `studies/git22-wave39-landing-1212.md`; evidence
  table with row ids + timestamps and a tier per timestamp; >=5 dated in-threshold
  sources; ranked conclusion with winner first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `git status` shows only this
  file added by this row (pre-existing harness `opencode.json` edit predates this
  row, not committed by this row); full suite green. (`tools/test_study_door.py`
  does not exist in this clone — discharged by this note in the file, as in the
  landed artifact `studies/git22-wave29-landing-1212.md:54-57`.)

## Question

Row `t_261212065334473e46` was one of the 25 git rows the burst lander flushed
with hub-note flips 2026-12-12T07:13:43Z-07:15:04Z (brief), 17 of them allocated
to the zeroed seats in this fill17b brief including git22 at 07:13:51Z. Where did
git22's row sit in that wave on the clocks we can see, how long did each stage
take, was it first-try, and does a squash commit in this clone verify as this row's
land? (Answer up front: the commits are not in this clone — mirror lag — so the
sha and the commit-side legs cannot be verified here; the brief supplies only the
done time, no sha. Everything below is tier-labelled so a reader can see which
legs are measured and which are brackets.)

## Freeze times (stated once, never pooled)

- Wave commit window for the full 25 rows: NOT in clone (mirror lag, NIC) — the
  brief gives only the hub flip window below.
- Hub flip window for the 17 allocated rows: 2026-12-12T07:13:43Z-07:14:31Z
  (48 s, tier B; first git19 07:13:43Z, last git46 07:14:31Z). The brief's
  full-wave window is 2026-12-12T07:13:43Z-07:15:04Z (25 rows, 81 s, tier B).
- Leader probe: 2026-12-12T07:20:09Z, OPEN=0 for the 17 allocated seats
  (tier B). This study's row filed 2026-12-12T07:20:47Z (tier M, row-id clock),
  38 s after the probe.
- This replay: HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` on
  2026-12-12T07:54:52Z (tier M).
- Mirror-lag freeze: 2026-12-12T07:54:52Z — `git log --all --grep=t_261212065334473e46`
  returns 0 commits and `git log --all --grep=wave39` returns 0 commits (tier M).
  The wave39 landings have not mirrored into this clone; this is the mirror-lag
  side, not a brief-404 (my brief is readable — see "Other open rows" context).

Other open rows at that freeze (brief, tier B, context only — not measured here):
~20 READY rows still await verdicts; fill16b/fill23b rows claimed-stuck BURST
brief-404 (mirror lag) — my brief is readable, so no BRIEF-MIRROR wait applied
here, but the commit side is mirror-lagged (see E4/E6); git15 row todo re-offered,
FIX closed (main 3adb381), orchestrator resume pending engine — evidence only;
HELP-blocked 7 still blocked (git13/28/29 seats have blocked rows separate from
the landed rows audited here — for git22's subject row no separate blocked row
is stated).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git22-wave29-landing-1212.md` (git22, 2026-12-12) | Same seat, prior wave: 25-commit segment, 23rd of 24 allocated, offsets 232-233 s falling to 200 s, squash verified in-clone (55e7985) | It froze before this wave39 landing; this study supplies it and its mirror-lag status |
| `studies/git22-wave27-landing-1212.md` (git22, 2026-12-12) | Same seat, earlier wave: commit->LANDED 245-insertion single file, first-try at brief level | Two cohorts back; does not audit the subject row |
| `studies/git22-wave33-landing-1212.md` (git22, 2026-12-12) | Same seat, earlier wave | Three cohorts back; does not audit the subject row |
| `studies/git38-wave38-landing-1212.md` (git38, 2026-12-12) | Mirror-lag-shaped audit form (tiers M/B/NIC/D, brackets where clocks miss, span-difference rule) | Different seat/wave; template reused, numbers not |
| `studies/ready-to-landed-latency-1210.md` (2026-12-10) | Provable READY->LANDED bounds; never fabricate a median | Applied here as brackets, tier-labelled |
| `superleader/land_gate.py` (2026-12-09) | `decide()` proof set: newest READY, sha prefix-match, SEEN in window, no later FIX | Mirror only; no `burst_lander` code in clone, so hub legs stay NIC |
| `tools/study_freshness_check.py` (2026-12-10) | Tool 60d / method 2y staleness rule applied here | Age-class judgement for S1-S8 |

## Evidence table — subject row note chain

Tiers: **M** = measured in git/code this round (2026-12-12); **B** =
brief/hub-stated 2026-12-12, not re-measurable in clone; **NIC** = not in
clone; **D** = derived by stdlib `datetime` this round.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_261212065334473e46` -> 06:53:34) | 2026-12-12T06:53:34Z | M (encoding) | Filing instant; left bracket for claim/SEEN/mirror/READY and for filing->LANDED | Claim instant |
| E2 | Landed commit sha / committer time for the subject row | NOT IN CLONE (mirror lag) | NIC (measured absence, 2026-12-12) | Nothing — `git log --all --grep=t_261212065334473e46` returns 0 commits (M, absence) | Squash equivalence, commit time, segment position, commit->LANDED offset; the brief supplies no sha prefix for this row (only the done time) |
| E3 | LANDED note for subject row (done_at) | 2026-12-12T07:13:51Z | B | filing->LANDED = 1217 s (D); subject is 2nd of 17 enumerated by LANDED time (D); commit->LANDED and READY->LANDED are brackets only (see E2/E4) | Git identity — pairing rests on row id + seat + done time; no sha to match |
| E4 | Claim, SEEN, BURST/mirror, final READY instants | unknown, inside (E1, E3] | NIC (rule form M, `land_gate.py` proof set) | Nothing alone | Their occurrence/seconds; brackets only (stage table below). Any mirror lag for this row hides inside the same bracket |
| E5 | First-try status: fill17b brief flags no FIX round for git22's subject row (its blocked-row notes concern git13/git28/git29 seats; git22 is not among the 7 HELP-blocked seats, and no FIX row is named for git22) | 2026-12-12 | B (absence in brief) | First-try landing at brief level | Board-note level: a hub FIX note would refute; none in clone (mirror lag) |
| E6 | Mirror lag, measured: wave39 commits absent from clone | 2026-12-12 (freeze 07:54:52Z) | M (absence) | `git log --all --grep=wave39` = 0 commits; `git log --all --grep=t_261212065334473e46` = 0 commits; `git rev-list --all` contains no subject-row commit. This is the commit side of mirror lag, not a brief-404 (the brief is readable) | It does not say the land did not happen — the brief pins done_at 07:13:51Z (tier B) and the seat zeroed at the probe (tier B) |
| E7 | Seat zeroed at probe: OPEN=0 for git22 (and the other 16 allocated seats) | 2026-12-12T07:20:09Z | B | LANDED->probe = 378 s (D); the landing created the idle seat this study occupies | Whether the seat was re-filled before the probe — it was (this study filed 07:20:47Z, 38 s after the probe) |
| E8 | This study's row filed | 2026-12-12T07:20:47Z | M (row-id clock `t_261212072047964a23`) | 38 s after the probe; 416 s after the subject LANDED (D) | Nothing about the subject row's commit |
| E9 | Wave position among the 17 allocated (by LANDED time, tier B only): git22 is 2nd of 17; full 25-row segment position unknown (mirror lag, NIC) | 2026-12-12 | B (allocation times) + M (absence) | Ordering of the 17 allocated flips agrees with the brief's listed done times (monotonic, 48 s span) | Commit order vs LANDED order cannot be checked without commits; "2nd of 17 enumerated" is the only denominator available here |
| E10 | Filing cohorts: subject filed 06:53:34Z (row-id clock); this wave's allocated rows' filing instants are not stated in the brief (only done times), so no filing->commit comparison is made here | 2026-12-12 | M (subject) + B (absence) | Subject filing instant only | Cohort wait vs seat work cannot be separated without commits or filing times for the other 16 |

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from E1/E3/E7/E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> mirror -> READY | 06:53:34Z -> unknown in (E1, E3] | bracket 0-1217 s | D (E4) |
| final READY -> landed commit | READY in (E1, E3] -> NIC | NIC (commit absent) | mirror lag |
| final READY -> LANDED note | READY in (E1, E3] -> 07:13:51Z | bracket 0-1217 s | D (E2/E3/E4) |
| landed commit -> LANDED note | NIC -> 07:13:51Z | NIC (commit absent) | mirror lag |
| filing -> LANDED (total) | 06:53:34Z -> 07:13:51Z | **1217 s = 20m17s** | D |
| LANDED -> seat-zero probe | 07:13:51Z -> 07:20:09Z | 378 s | D (E7) |
| probe -> this study filed | 07:20:09Z -> 07:20:47Z | 38 s | D (E8) |
| LANDED -> this study filed | 07:13:51Z -> 07:20:47Z | 416 s | D |

READY->LANDED is a bracket only (E4): READY precedes the landed commit by
construction, and the commit is absent from this clone, so the leg is provably
0-1217 s with no floor tighter than 0 and no measured point. Any sentence of the
form "READY->LANDED = N s" for this row would invent data (the commit side is
mirror-lagged, and the READY instant is board-side). The 1217 s total is filing
to LANDED and mixes cohort wait with seat work; it is not a seat-latency number.

## Wave position — 17 allocated LANDED seconds (tier B only)

All LANDED seconds tier B (fill17b brief allocation, 2026-12-12); commit
seconds are NIC (mirror lag); gaps computed 2026-12-12 from the brief's done
times. Commit order vs LANDED order cannot be checked here, so position is
stated "of 17 enumerated (tier B)" only, with no claim about commit order.

| Pos (of 17) | Seat | LANDED (B) | Gap from prev (s) |
|---|---|---|---|
| 1 | git19 | 2026-12-12T07:13:43Z | — |
| **2** | **git22 (subject)** | **2026-12-12T07:13:51Z** | **8** |
| 3 | git24 | 2026-12-12T07:13:53Z | 2 |
| 4 | git13 | 2026-12-12T07:13:58Z | 5 |
| 5 | git27 | 2026-12-12T07:14:11Z | 13 |
| 6 | git37 | 2026-12-12T07:14:14Z | 3 |
| 7 | git31 | 2026-12-12T07:14:17Z | 3 |
| 8 | git16 | 2026-12-12T07:14:18Z | 1 |
| 9 | git30 | 2026-12-12T07:14:20Z | 2 |
| 10 | git39 | 2026-12-12T07:14:20Z | 0 |
| 11 | git26 | 2026-12-12T07:14:23Z | 3 |
| 12 | git36 | 2026-12-12T07:14:23Z | 0 |
| 13 | git40 | 2026-12-12T07:14:23Z | 0 |
| 14 | git33 | 2026-12-12T07:14:26Z | 3 |
| 15 | git28 | 2026-12-12T07:14:28Z | 2 |
| 16 | git34 | 2026-12-12T07:14:30Z | 2 |
| 17 | git46 | 2026-12-12T07:14:31Z | 1 |

LANDED gaps (17 enumerated, D): median 2 s, min 0 s (three zero-gap ties at
07:14:20Z and 07:14:23Z), max 13 s. The 17 allocated flips span 48 s
(07:13:43Z-07:14:31Z) against a full-wave window of 81 s (07:13:43Z-07:15:04Z,
25 rows, tier B); the remaining 8 rows landed in the tail 07:14:32Z-07:15:04Z
and are not enumerated in this brief (their seats are not among the 17 zeroed
here). Because commits are absent (mirror lag), the commit span, the per-row
commit->LANDED offsets and their fall/rise shape cannot be computed; the rule
from this seat's prior waves (span difference decides the shape) is therefore
recorded but not re-measured for wave39 (E9/E10). The brief's done times are
second-resolution and tie at 07:14:20Z and 07:14:23Z, so positions 9-10 and
11-13 share an instant; any offset computed from those ties would be 0 s and
must not be read as "same commit" — commits are NIC here.

## Findings

1. **The landed sha cannot be verified in this clone (mirror lag, E2/E6).** The
   brief supplies the row id and done time only, no sha prefix. `git log --all`
   has no commit naming the subject row or any wave39 study, measured
   2026-12-12 (mirror-lag freeze 07:54:52Z). Unlike this seat's wave29 landing
   (55e7985, recovered and verified in-clone), the wave39 commit is NIC, so
   squash equivalence, commit time, segment position and commit->LANDED offset are
   all unverifiable here. The land itself is not denied — the brief pins
   done_at 07:13:51Z (tier B) and the seat zeroed at the 07:20:09Z probe
   (tier B) — but the git-side leg is a bracket, not a measurement. This is the
   mirror-lag side of the lag, not a brief-404: my brief is readable, so no
   BRIEF-MIRROR wait applied to the brief (the fill16b/fill23b brief-404 rows are
   separate).
2. **filing->LANDED is 1217 s and mixes cohort wait with seat work (E1/E3).**
   Subject filed 06:53:34Z (row-id clock, tier M), landed 07:13:51Z (tier B).
   Without commits or the other 16 filing instants, the split between "waiting for
   the lander batch" and "seat work" cannot be made; only the total is stated.
   Quoting 1217 s as a seat-latency number would be wrong (it is a filing-to-land
   interval, and the lander batch for this wave flipped in 48-81 s).
3. **READY->LANDED stays a bracket with no floor (E4).** READY precedes the landed
   commit by construction, and the commit is NIC, so the leg is provably 0-1217 s.
   The claim/SEEN/mirror/READY instants are board-side and absent from this clone
   (mirror lag); nothing hub-side was re-measured here. Any sentence of the form
   "SEEN at HH:MM:SS" or "READY->LANDED = N s" for this row would invent data.
4. **First-try at brief level (E5).** The fill17b brief flags no FIX round for
   git22 (git22 is not among the 7 HELP-blocked seats, and no FIX row is named
   for it); the brief's blocked-row notes concern git13/git28/git29 seats and the
   git15 todo row, not this row. Label it brief-level (B), never board-verified —
   a hub FIX note would refute it and is not visible here (mirror lag).
5. **The wave flipped 17 allocated rows in 48 s (07:13:43Z-07:14:31Z, tier B)
   and the seat zeroed inside one probe cycle (E7/E9).** git22 landed 2nd of the
   17 enumerated (07:13:51Z, 8 s after git19's first flip); LANDED->probe = 378 s;
   probe->this-study-filing = 38 s. The flip cadence (median 2 s gap, max 13 s)
   is lander-shaped, not seat-shaped, and the 8 s from first flip to git22 is a
   position in that cadence. The full wave ran 81 s across 25 rows (tier B) with
   8 rows in the unenumerated tail.
6. **Mirror lag is the audit's limiting condition, not a failure of the land
   (E6).** The commits not being in the clone means this audit cannot close the
   git side for wave39; it records the lag, the bracket and the brief-side
   evidence, and leaves the git-side verification (sha, commit time, segment
   position, offsets) for a later mirror pass. That is the honest output of this
   row; claiming a sha or an offset here would be fabrication.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** latency explained,
**C2** replayability (a second reader derives the same legs), **C3** cost
(5 = note habit today), **C4** no invented data (brackets where clocks miss,
mirror lag stated).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **State mirror lag explicitly and downgrade every git-side leg to NIC/bracket; never quote a sha, commit time, segment position or offset that the clone does not carry, and never let a readable brief be treated as proof that the commit side is available** | 5 | 5 | 5 | 5 | **20** |
| 2 | Publish READY->commit and commit->LANDED as separate stamped legs on the READY row, so a later mirror pass can fill them without re-deriving | 5 | 5 | 4 | 5 | **19** |
| 3 | Report wave flips by their LANDED-time order with gaps, and label the denominator (here 2nd of 17 enumerated, tier B) without claiming commit order while commits are NIC | 4 | 5 | 5 | 5 | **19** |
| 4 | Keep filing->LANDED as a filing-to-land interval, never a seat-latency number, and split it only when filing times and commits are both available | 4 | 4 | 5 | 5 | **18** |
| 5 | Label first-try by level (brief allocation B vs board notes); never upgrade B to fact, and never let mirror lag be read as a FIX round | 3 | 4 | 5 | 5 | **17** |
| 6 | Measure seat-zero refill from the probe freeze (OPEN=0 at 07:20:09Z), not from the LANDED note — the gap LANDED->probe (378 s) and probe->refill filing (38 s) are scheduling facts with their own clock | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20).** It is the only rule that prevents the failure shape
this row actually faced — a readable brief and a zeroed seat tempting an audit to
quote git-side numbers the clone does not carry. DO THIS FIRST: every mirror-lagged
landing audit states the lag in its freeze block (measured absence, with the grep
commands) and downgrades sha/commit-time/position/offset to NIC before any number
is written, so the brief-side evidence (done time, probe, filing clock) is quoted
on its own tier and the git side is left for the mirror pass. Rules 2-6 follow:
stamp the READY legs now (rule 2), quote LANDED-time order with its denominator
(rule 3), keep filing->LANDED as an interval (rule 4), keep first-try at brief
level (rule 5), and measure refill from the probe (rule 6).

## What would refute

- A mirror pass that brings in a commit naming `t_261212065334473e46` with a
  committer time other than the tier-B done window, or whose file set is not
  exactly one `studies/git22-wave39-landing-1212.md` study, refutes the
  "mirror-lagged, sha NIC" reading of E2/E6 and re-opens Finding 1.
- A hub note for `t_261212065334473e46` with claim/SEEN/mirror/READY outside
  [2026-12-12T06:53:34Z, 2026-12-12T07:13:51Z] refutes E1/E3 as brackets.
- A subject LANDED note at any instant other than 2026-12-12T07:13:51Z refutes
  E3 and the 1217 s leg; the brief pins it and the 48 s flip span corroborates
  its shape.
- A board FIX note for the subject row refutes Finding 4's brief-level
  first-try reading (E5 labelled B for exactly this reason).
- A git commit between 2026-12-12T07:13:43Z and 07:15:04Z outside the 25-row
  wave would refute the brief's "25 git rows" count (tier B); this audit cannot
  check it (mirror lag) and leaves it to the mirror pass.
- A second study file for this slug landing first from another row refutes the
  stand-down check (Done-when 0); checked 2026-12-12, absent.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: git mirror-lag measurement this run (absence of subject-row and wave39 commits, HEAD identity) | 2026-12-12 | `git log --all --grep=t_261212065334473e46` = 0; `git log --all --grep=wave39` = 0; HEAD `09c6b5746f7388368b95042cf9bb617c14c87364` (07:54:52Z) | tool (60d) | E2, E6, E8, freeze block |
| S2 | tool: row-id filing clock decoding (subject + this study) | 2026-12-12 | `t_261212065334473e46` -> 06:53:34Z; `t_261212072047964a23` -> 07:20:47Z | tool (60d) | E1, E8, stage table |
| S3 | method: this seat's prior landing audits (audit form, tiers, span-difference rule) | 2026-12-12 | `studies/git22-wave29-landing-1212.md`, `studies/git22-wave27-landing-1212.md`, `studies/git22-wave33-landing-1212.md` | method (2y) | BEST, prior-work table |
| S4 | method: mirror-lag-shaped audit form (tiers M/B/NIC/D, brackets where clocks miss) | 2026-12-12 | `studies/git38-wave38-landing-1212.md` | method (2y) | evidence-table form |
| S5 | method: READY-to-LANDED latency bounds (brackets, no fabricated median) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2y) | E4, stage table |
| S6 | tool: lander-mirror gate (proof set: newest READY, sha match, SEEN window, no later FIX) | 2026-12-09 | `superleader/land_gate.py` | tool (60d) | E4, ranked rules |
| S7 | tool: study freshness checker (tool 60d / method 2y rule applied here) | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) | age-class judgement for S1-S8 |
| S8 | tool: fill17b brief cohort list (17 allocated LANDED seconds, wave window, probe, other-open-rows, blocked seats) | 2026-12-12 | row `t_261212072047964a23` brief (board-side, B) | tool (60d) | E3, E5, E7, E9, freeze block, wave position table |

Eight dated sources; tool sources S1, S2, S6, S7, S8 within 60 days of
2026-12-12, method sources S3, S4, S5 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY) and the landed commit sha/time are NIC wherever
graded above; nothing hub-side or git-side was re-measured in this clone for
wave39, and no number above rests on an invented timestamp. The brief's
readability (not brief-404) is stated as a fact about this row's brief; the
fill16b/fill23b brief-404 rows are separate and not re-audited here.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave39-landing-1212.md`
  must be >= 5 (exact count on the READY line below).
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave39-landing-1212.md`
  exits 0.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; last line on READY).
- `git status` shows only this studies file added by this row (pre-existing
  harness `opencode.json` edit excluded).

## READY

READY: branch `burst/t_261212072047964a23`, sha on this commit (see row note);
only `studies/git22-wave39-landing-1212.md` added. CHECK (checker sub-agent):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = PENDING >=5; freshness
exit PENDING (`dated=PENDING oldest=2026-12-09 reference=2026-12-12`); stage
arithmetic 1217/378/38/416 s recomputed, all match; mirror-lag absence
measured (0 commits) at freeze 07:54:52Z;
full suite last line:
`PENDING`.

## FILES

- studies/git22-wave39-landing-1212.md (new; only file changed on this branch)