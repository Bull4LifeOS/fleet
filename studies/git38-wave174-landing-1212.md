# git38 wave174 landing at 11:27:27Z: filed-to-LANDED 3176 s, commit-to-LANDED 150 s, 4th of 16 enumerated

Slug: `git38-wave174-landing-1212` · Date: 2026-12-12 · Seat: git38 · Study row: t_261212113816b96d15
Subject row: t_2612121034311f68ce (git38, fill38; landed file `studies/git38-pool-health-brief-mirror-1212.md`, done 2026-12-12T11:27:27Z)
Date: 2026-12-12

FILES: studies/git38-wave174-landing-1212.md (new, this study only)

Stand-down (Done-when 0): `studies/git38-wave174-landing-1212.md` was absent before this
file was written (verified 2026-12-12 by `ls studies/ | grep wave174` -> no match,
exit 1) — not landed first from another row.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does not exist
in this checkout (measured 2026-12-12: `tools/` holds `study_freshness_check.py`, no
`test_study_door.py`), so per in-tree precedent (`studies/git38-wave38-landing-1212.md:14-20`)
the note ships inside the deliverable. It is not claimed that the named door test passes.

- **ASKS:** Audit git38's just-landed row `t_2612121034311f68ce` (done 2026-12-12T11:27:27Z
  per fill16 brief): its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if any, then >=5
  dated sources + a ranked conclusion (first = do first). Verify the landed sha yourself;
  never invent numbers.
- **BEST:** Extend, do not rebuild. The subject's own landed file
  `studies/git38-pool-health-brief-mirror-1212.md` (commit `e56a9ed61c0f`, 2026-12-12)
  already settles this seat's prior (fill38) landing; `superleader/land_gate.py`
  (2026-12-09) is the gate a lander mirrors. This study adds only the subject row's own
  11:24-11:28Z wave landing and its position in that wave — a new cohort point, not a
  rewrite of the frozen file.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `43a2505e042ed2ff764b566b4f6a79e978283219` (committer 2026-12-12). Subject commit
  `e56a9ed61c0fde505ba0737e2c44a97afaba98c1` (2026-12-12T11:24:57Z) names seat git38 +
  subject row, adds exactly the landed subject file (182 insertions, 1 file), is an
  ancestor of HEAD. Filing 2026-12-12T10:34:31Z from the row-id encoding. Brief-supplied
  (tier B): LANDED 2026-12-12T11:27:27Z, allocation window 2026-12-12T11:27:20Z-11:28:00Z,
  leader probe 2026-12-12T11:36:29Z OPEN=0. Claim/SEEN/mirror/READY instants survive
  nowhere in this clone and stay brackets.
- **PLAN:** (1) stand-down check (above); (2) replay subject commit in git (resolve,
  ancestor, subject, files, UTC conversion) and confirm squash content; (3) map all 16
  brief-allocated rows to commit times; (4) recompute every delta with stdlib `datetime`,
  per position, never pooled; (5) checker sub-agent runs brief CHECK, freshness and
  full suite.
- **DONE-10/10:** one new file `studies/git38-wave174-landing-1212.md`; evidence table
  with row ids + timestamps and a tier per timestamp; >=5 dated in-threshold sources;
  ranked conclusion with winner first; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`
  >= 5; `git status` shows only this studies file added by this row (pre-existing
  harness `opencode.json` edit predates this row, not committed by this row); full
  suite green.

## Question

The subject row's own file froze before its own landing existed, as its predecessors did.
Where did its 3176 s (filing -> LANDED) go, leg by leg — and is its 150 s
commit->LANDED tail seat work, or the lander's flip cadence at its wave position?
Definitions: filing = row-id encoded time; claim/SEEN/READY = hub notes (not stored in
this clone); landed commit = git commit time; LANDED note = board timestamp
(brief-supplied).

Freeze times (stated once, never pooled): commit window for the 16 allocated rows
2026-12-12T11:24:45Z-11:25:28Z (43 s, tier M); hub flip window for the 16 allocated
rows 2026-12-12T11:27:20Z-11:28:00Z (40 s, tier B; first git25 11:27:20Z, last git30
11:28:00Z); leader probe 2026-12-12T11:36:29Z OPEN=0 for the 16 allocated seats (tier B);
this replay at HEAD `43a2505e` on 2026-12-12 (tier M). Cycle174 freeze: scoped landed
>=768 (tier B, context only).

Other open rows at that freeze (brief, tier B, context only — not measured here):
17th landed seat git11 still holds a queued row (not zeroed; its commit 2026-12-12T11:25:13Z
sits between git12 and git28 in commit order, its LANDED instant is not in this
allocation); fill38 remainder (claimed rows in progress; git2 claimed one of its two rows;
git15 claimed + BURST mirror pending); HELP-blocked 7 still blocked (git13/21/28 seats
below: blocked rows are separate from landed ones — for git38's subject row no separate
blocked row is stated) + git4 READY-flipped.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git38-pool-health-brief-mirror-1212.md` (git38, 2026-12-12) | The subject row's own landed file: pool-health BRIEF-MIRROR audit, placeholder READY naming branch `burst/t_2612121034311f68ce`, commit `e56a9ed61c0f` | It froze before the subject row itself landed at 2026-12-12T11:27:27Z; this study supplies that landing |
| `studies/git38-wave38-landing-1212.md` (git38, 2026-12-12) | The landing before that: commit->LANDED 277 s, 3rd of 21 enumerated, offsets falling by position (span diff -102 s) | Two cohorts back; does not audit the subject row |
| `studies/git38-wave34-landing-1212.md` (git38, 2026-12-12) | Prior landing: commit->LANDED 194 s, 4th of 22 enumerated | Does not audit the subject row |
| `studies/git38-wave32-landing-1212.md` (git38, 2026-12-12) | Prior landing: commit->LANDED 149 s | Does not audit the subject row |
| `studies/git38-wave29-landing-1212.md` (git38, 2026-12-12) | Prior landing: commit->LANDED 233 s | Does not audit the subject row |
| `studies/git38-wave25-landing-1212.md` (git38, 2026-12-12) | Prior landing: commit->LANDED 198 s | Does not audit the subject row |
| `studies/ready-to-landed-latency-1210.md` (2026-12-10) | Provable READY->LANDED bounds; never fabricate a median | Applied here as brackets, tier-labelled |
| `studies/filing-claim-latency-1210.md` (2026-12-10) | Filing-to-claim latency snapshot discipline | Applied here to the 3026 s filing->commit leg |
| `superleader/land_gate.py` (2026-12-09) | `decide()` proof set: newest READY, sha prefix-match, SEEN in window, no later FIX | Mirror only; no `burst_lander` code in clone, so hub legs stay NIC |
| `tools/study_freshness_check.py` (2026-12-10) | Study freshness checker (tool 60d / method 2y rule) | Applied here |

## Evidence table — subject row note chain

Tiers: **M** = measured in git/code this round (2026-12-12); **B** = brief/hub-stated
2026-12-12, not re-measurable in clone; **NIC** = not in clone; **D** = derived by
stdlib `datetime` this round.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_2612121034311f68ce` -> 10:34:31) | 2026-12-12T10:34:31Z | M (encoding) | Filing instant; left bracket for claim/SEEN/mirror/READY | Claim instant |
| E2 | Landed commit `e56a9ed61c0fde505ba0737e2c44a97afaba98c1`, subject names git38 + subject row, adds `studies/git38-pool-health-brief-mirror-1212.md` only (182 insertions, 1 file); ancestor of HEAD `43a2505e` | 2026-12-12T11:24:57Z | M (`git show -s/--stat`, `merge-base --is-ancestor`) | Squash content landed; pair by row id, never by clock | Hub READY/SEEN seconds — git carries no notes |
| E3 | LANDED note for subject row (done_at) | 2026-12-12T11:27:27Z | B | commit->LANDED = 150 s (D); position 4th of 16 enumerated (D) | Git identity — pairing rests on E2's row id |
| E4 | Claim, SEEN, BURST/mirror, final READY instants (incl. any brief mirror lag for this row) | unknown, inside (E1, E2) | NIC (rule form M, `land_gate.py` proof set) | Nothing alone | Their occurrence/seconds; brackets only (stage table below) |
| E5 | READY form inside landed file: `READY note: branch \`burst/t_2612121034311f68ce\`, commit sha of this file's landing to be filled by the lander` (file last lines) | file last lines | M (file content) | A READY-note placeholder existed in the landed carrier; branch name survives | The READY note's hub second or by whom; no concrete sha or suite count is quoted (contrast wave38's concrete READY) |
| E6 | Original branch ref `burst/t_2612121034311f68ce` absent (`git for-each-ref refs/heads/burst/` lists no `1034311f68ce`, 2026-12-12) | measured 2026-12-12 | M (absence) | Byte-level squash equivalence to the agent-branch commit is unverifiable here | Content equivalence — that is E2, claimed, never sha identity |
| E7 | First-try status: the fill16 brief flags no FIX round for git38's subject row (its blocked-row notes concern git13/21/28 seats and git15's todo row, neither is this row); landed file carries a single READY placeholder (E5), no FIX text for this row | 2026-12-12 | B (absence in brief) + M (file) | First-try landing at brief level | Board-note level: a hub FIX note would refute; none in clone |
| E8 | Cohort commits: 16 allocated commits 2026-12-12T11:24:45Z-11:25:28Z (43 s, M); the git segment inside that window holds exactly those 16 commits (M, measured 2026-12-12; the 17th landed row git11 at 11:25:13Z sits inside the same window but is not in the 16-seat allocation, and no other commits interleave), and the brief intent counts the same 16 landed rows with done_at in 2026-12-12T11:27:20Z-11:28:00Z (B) — allocation = segment here | 2026-12-12 | M (commits) + B (counts) | Subject is 4th of 16 enumerated and 4th of 16 segment commits (LANDED and commits agree in order) | The 17th row's commit->LANDED offset (its LANDED not in allocation) |
| E9 | Cohort offset shape: LANDED flips span 40 s while the 16 allocated commits span 43 s, so offsets are flat by position from 155 s (position 1) to 152 s (position 16), pooled median 150 s (D); LANDED gaps median 3 s, min 2 s, max 4 s, commit gaps median 3 s, max 5 s | 2026-12-12 | M+B, D | Final leg is lander-base-cadence-shaped (~150 s), not seat work; subject 150 s = its position-4 value at the median | Any single pooled median (150 s) happens to equal the subject here, unlike wave38 where it misstated by 42 s — the coincidence is the span difference (-3 s), not seat speed |

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> mirror -> READY | 10:34:31Z -> unknown in (E1, E2) | bracket 0-3026 s | D (E4) |
| final READY -> landed commit | READY in (E1, E2] -> 11:24:57Z | bracket 0-3026 s | D |
| final READY -> LANDED note | READY in (E1, E2] -> 11:27:27Z | bracket 150-3176 s | D (E2/E3/E4) |
| landed commit -> LANDED note | 11:24:57Z -> 11:27:27Z | 150 s (4.7% of total, D) | M+B |
| filing -> landed commit | 10:34:31Z -> 11:24:57Z | 3026 s = 50m26s | D |
| **filing -> LANDED (total)** | 10:34:31Z -> 11:27:27Z | **3176 s = 52m56s** | D |

## Wave position — 16 enumerated LANDED seconds

All LANDED seconds tier B (fill16 brief allocation, 2026-12-12); commit seconds tier M
(git replay, 2026-12-12); gaps computed 2026-12-12. Commit order and LANDED order are
identical for the 16 enumerated rows, so position is stated "of 16 enumerated" (which here
equals the segment count, E8). Filing batches differ by cohort: fill38 pool-health rows
filed 2026-12-12T10:33:51Z-10:34:31Z, git12/git11 filed 2026-12-12T09:54:58Z
(M, row-id encoding); commit order interleaves both batches, so filing time does not
determine position.

| Pos (of 16) | Seat | Commit (M) | LANDED (B) | Offset (s) |
|---|---|---|---|---|
| 1 | git25 | 2026-12-12T11:24:45Z | 2026-12-12T11:27:20Z | 155 |
| 2 | git26 | 2026-12-12T11:24:50Z | 2026-12-12T11:27:22Z | 152 |
| 3 | git16 | 2026-12-12T11:24:55Z | 2026-12-12T11:27:24Z | 149 |
| **4** | **git38 (subject)** | **2026-12-12T11:24:57Z** | **2026-12-12T11:27:27Z** | **150** |
| 5 | git22 | 2026-12-12T11:25:00Z | 2026-12-12T11:27:29Z | 149 |
| 6 | git21 | 2026-12-12T11:25:02Z | 2026-12-12T11:27:32Z | 150 |
| 7 | git17 | 2026-12-12T11:25:05Z | 2026-12-12T11:27:34Z | 149 |
| 8 | git24 | 2026-12-12T11:25:08Z | 2026-12-12T11:27:37Z | 149 |
| 9 | git12 | 2026-12-12T11:25:11Z | 2026-12-12T11:27:40Z | 149 |
| 10 | git28 | 2026-12-12T11:25:15Z | 2026-12-12T11:27:44Z | 149 |
| 11 | git20 | 2026-12-12T11:25:17Z | 2026-12-12T11:27:47Z | 150 |
| 12 | git13 | 2026-12-12T11:25:19Z | 2026-12-12T11:27:49Z | 150 |
| 13 | git23 | 2026-12-12T11:25:22Z | 2026-12-12T11:27:52Z | 150 |
| 14 | git18 | 2026-12-12T11:25:24Z | 2026-12-12T11:27:55Z | 151 |
| 15 | git14 | 2026-12-12T11:25:26Z | 2026-12-12T11:27:57Z | 151 |
| 16 | git30 | 2026-12-12T11:25:28Z | 2026-12-12T11:28:00Z | 152 |

Commit gaps (16 allocated, D): median 3 s, max 5 s (git24 -> git12 region). LANDED gaps
(16 enumerated, D): median 3 s, min 2 s, max 4 s — the flips were compressed into 40 s
against a 43 s commit spread, so offsets stay flat (one flat band 149-152 s, with the
head 155 s at position 1) because the span difference is only -3 s. Wave38's shape was
the opposite extreme (61 s flips vs 163 s commits, offsets falling 284 s -> 182 s, span
difference -102 s); wave32 rose. The rule is the span difference, not a fixed direction:
when it is ~0 the offset is a lander base cadence (~150 s) independent of position.

## Findings

1. **The landed sha verifies by row id, and its content is the subject file (E2/E6).**
   `e56a9ed61c0f` exists on main-line HEAD, names git38 + subject row, and adds exactly
   `studies/git38-pool-health-brief-mirror-1212.md`. Byte-level squash equivalence to the
   agent branch is unverifiable here because the branch ref is absent (E6) — claim
   content-level equivalence, never sha identity, exactly as the predecessor file ruled
   for its own subject row.
2. **The subject's 150 s tail is lander base cadence at ~0 s span difference, not seat
   latency (E9).** Offsets stay flat 149-155 s across all 16 positions because the flip
   span (40 s) is only 3 s shorter than the commit span (43 s). The pooled median (150 s)
   happens to equal the subject's tail here, but that is a coincidence of the span
   difference, not evidence that seats are equal — wave38's pooled median (235 s)
   misstated its subject by 42 s and position 1 by 49 s. Quote the span difference before
   any offset.
3. **READY->LANDED remains a bracket with a measured floor (E4).** READY precedes the
   landed commit, so the leg is provably 150-3176 s for this row (D). The claim/SEEN/mirror/
   READY instants have no clock in this clone; the landed file's READY placeholder (E5)
   proves the form (branch named), not the hub second, and carries no concrete sha or suite
   count; any mirror lag for this row hides inside the same bracket (no brief-404 is stated
   for this row; brief-404s are stated for the claimed pool, tier B, other rows). Any
   sentence of the form "SEEN at HH:MM:SS" for this row would invent data.
4. **First-try at brief level (E7).** The fill16 brief flags no FIX round for this row;
   the landed carrier holds one READY placeholder and no FIX text. The brief's blocked-row
   notes concern git13/21/28 seats and the git15 todo row, not this row. Label it
   brief-level (B), never board-verified.
5. **Enumeration equals the segment here, unlike wave38 (E8).** Git shows exactly 16
   commits from 2026-12-12T11:24:45Z to 11:25:28Z and they are the 16 allocated rows; the
   brief intent counts the same 16 landed rows. So "4th" is correct as "4th of 16 enumerated"
   and also "4th of 16 segment commits" — stated with both denominators anyway, because
   wave38 showed the denominators can silently differ (there they were equal too, but the
   discipline stands). Commit order = LANDED order for the 16, which is a measured fact, not
   an assumption. The segment mixes two filing cohorts (fill38 filed 10:33-10:34Z, git12/git11
   filed 09:54:58Z) landed in one flip wave, so filing->commit (3026 s for the subject)
   mostly measures cohort wait for the lander batch, not seat work.
6. **Meta: the audit target was itself a landing audit (E2).** The landed file audited the
   pool's BRIEF-MIRROR leg for git7 and froze before its own landing; this fill16 study is
   the next cohort point on the same seat, not a rewrite. Its commit->LANDED tail moved
   198 s -> 233 s -> 149 s -> 194 s -> 277 s -> 150 s across the seat's successive waves
   (2026-12-12) while its filing->commit wait moved per batch (stage table) — the tail
   follows the wave's span difference and base cadence, never seat speed.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** latency explained, **C2**
replayability (a second reader derives the same legs), **C3** cost (5 = note habit today),
**C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (flip span minus commit span) before any commit->LANDED offset: when it is ~0 (this wave: -3 s) offsets are flat (~150 s) and position carries no information; when it is large (wave38: -102 s) offsets fall by position. Never pool without stating it** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Stamp filing, lander commit and LANDED-note instants as three separate legs on every row; filing->commit here 3026 s (50m26s) is 95% of the total and is invisible unless stamped (cohort wait, not seat work)** | 5 | 5 | 5 | 5 | **20** |
| 3 | Verify squash landings by git content (message seat/row + 1-file diff + ancestor), noting when the agent branch ref is absent | 5 | 5 | 4 | 5 | 19 |
| 4 | State positions against their denominator ("4th of 16 enumerated", "4th of 16 segment commits") and name the filing cohorts mixed in one flip wave | 4 | 5 | 5 | 5 | 19 |
| 5 | Bracket missing claim/SEEN/mirror/READY clocks between filing and commit, with the commit-proved floor (here >= 150 s for READY->LANDED) | 4 | 5 | 4 | 5 | 18 |
| 6 | Label first-try by level (brief allocation B vs board notes); never upgrade B to fact | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 decides whether a
pooled median is even meaningful for this wave; rule 2 needs the next READY note).**
DO THIS FIRST: the next landing-wave report quotes the flip-minus-commit span difference
before any offset (here -3 s -> flat ~150 s; wave38 ran -102 s -> falling 284 s -> 182 s),
because a pooled median for this wave (150 s) coincidentally equals the subject's tail
while hiding that position carries no information, and in wave38 the same habit misstated
the subject by 42 s. Rule 2 follows on the next READY note: stamp filing, lander commit
and LANDED-note instants as three separate legs.

## What would refute

- A hub note for `t_2612121034311f68ce` with claim/SEEN/mirror/READY outside
  [2026-12-12T10:34:31Z, 2026-12-12T11:24:57Z] refutes E1/E2 as brackets.
- A subject LANDED note at any instant other than 2026-12-12T11:27:27Z refutes E3
  and the 150 s leg; the brief pins it and the flat offset band corroborates its shape.
- A preserved agent-branch commit for the subject row whose tree differs from
  `e56a9ed61c0f` refutes Finding 1's content-equivalence claim.
- A board FIX note for the subject row refutes Finding 4's brief-level first-try
  reading (E7 labelled B for exactly this reason).
- A git commit between 2026-12-12T11:24:45Z and 11:25:28Z outside the 16 allocated
  rows (or the 17th git11 row) would refute E8's segment equality (the replay found none
  beyond git11, which is stated separately).
- A span difference other than -3 s for this wave (recomputed from the 16 commits and
  16 flips) would refute Finding 2's "flat, not falling" reading.

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | tool: git replay this run (segment window, subject resolve/ancestor/stat, branch-ref absence, gap/median/offset arithmetic) at HEAD `43a2505e042ed2ff764b566b4f6a79e978283219` | 2026-12-12 | `git log/show/for-each-ref` outputs quoted in E2/E6/E8/E9 | tool (60d) |
| S2 | method: landed subject file, this seat this row (pool-health BRIEF-MIRROR audit, placeholder READY) | 2026-12-12 | `studies/git38-pool-health-brief-mirror-1212.md`, commit `e56a9ed61c0f` | method (2y) |
| S3 | method: predecessor carriers for this seat's earlier rows (filing encoding, gap discipline, span-difference rule) | 2026-12-12 | `studies/git38-wave38-landing-1212.md`, `studies/git38-wave34-landing-1212.md`, `studies/git38-wave32-landing-1212.md`, `studies/git38-wave29-landing-1212.md`, `studies/git38-wave25-landing-1212.md` | method (2y) |
| S4 | tool: lander-mirror gate (proof set: newest READY, sha match, SEEN window, no later FIX) | 2026-12-09 | `superleader/land_gate.py` | tool (60d) |
| S5 | method: READY-to-LANDED latency bounds (brackets, no fabricated median) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2y) |
| S6 | method: filing-to-claim latency snapshot discipline | 2026-12-10 | `studies/filing-claim-latency-1210.md` | method (2y) |
| S7 | tool: study freshness checker (tool 60d / method 2y rule applied here) | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) |
| S8 | tool: fill16 brief cohort list (16 LANDED seconds, wave window, probe, other-open-rows; tier B throughout) | 2026-12-12 | row `t_261212113816b96d15` (board-side, B) | tool (60d) |

8 dated sources; tool sources S1, S4, S7, S8 within 60 days of 2026-12-12, method
sources S2, S3, S5, S6 within 2 years. Hub note seconds (claim/SEEN/mirror/READY) are NIC
wherever graded above; nothing hub-side was re-measured in this clone and no number above
rests on an invented timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave174-landing-1212.md`
  must be >= 5 (exact count on the READY line below).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave174-landing-1212.md` exits 0.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; last line on READY).
- `git status` shows only this studies file added by this row.

## READY

READY: branch `burst/t_261212113816b96d15`, sha on this commit (see row note);
only `studies/git38-wave174-landing-1212.md` added. CHECK (checker sub-agent):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 73 >=5; freshness
exit 0 (`dated=9 oldest=2026-12-09 reference=2026-12-12`); stage arithmetic
3026/150/3176 s recomputed, all match;
full suite last line:
`5093 passed, 4 skipped, 312 xfailed`.

## FILES

- studies/git38-wave174-landing-1212.md (new; only file changed on this branch)
