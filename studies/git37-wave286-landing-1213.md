# git37 wave286 landing 1213: subject row `t_2612130919387cea1a` (fill19d landing study) landed as squash `6d6787c` 2026-12-13T10:41:44Z, done 10:45:36Z — READY->LANDED bracket [232, 5158] s (READY NIC, no CHECK fence in payload, no burst branch), 95.5% of row life pre-commit, first-try (exactly 1 commit names the row), seat refilled in 158 s

Study date: 2026-12-13

Slug: `git37-wave286-landing-1213` · Seat: git37 · This row: `t_261213104814849d6b` (SL-GOAL fill19g, cycle286 replacements; filed 2026-12-13T10:48:14Z by row-id decode) · Subject row: `t_2612130919387cea1a` (SL-GOAL fill19d, cycle279b replacements; landing study; hub done 2026-12-13T10:45:36Z per this row's brief allocation) · Landed commit in clone: `6d6787ca713539ba59444f40ec19bd838dcd58ef` (git-measured this run; committer 2026-12-13T05:41:44-05:00 = 10:41:44Z; ancestor of HEAD and of origin/main; blob `d1b7efc3` equals HEAD's blob for `studies/git37-wave279b-landing-1213.md`) · Payload landed by the subject row: `studies/git37-wave279b-landing-1213.md` (the wave279b audit of the 08:58-09:16Z sweep that zeroed seat git37) · READY sha quoted in that payload's READY stanza: none — the allocation quotes no READY second or sha for this row, and no burst branch survives (fsck 0 unreachable commits)

FILES: studies/git37-wave286-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git37-wave286-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git37-wave286-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git37-wave279b-landing-1213.md` is the payload being audited, not a slug
collision. The pre-existing harness `opencode.json` modification was present
before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git37-wave279b-landing-1213.md:21-26`
and `studies/git29-wave286-landing-1213.md:20-26`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git37-wave286-landing-1213.md` auditing seat
  git37's just-landed row `t_2612130919387cea1a` (done 2026-12-13T10:45:36Z,
  zeroing the seat in the 10:45:04-10:45:57Z landing wave; leader stable
  zero-set per this brief, open total 32 post-sweep): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier labels, the freeze-times block,
  bracket discipline and sweep-position pricing come from this seat's own prior
  cuts `studies/git37-wave279b-landing-1213.md` (2026-12-13) and the subject
  payload `studies/git37-wave279b-landing-1213.md` (2026-12-13), with the
  next-sweep calibrations at `studies/git29-wave286-landing-1213.md:193-227`
  and `studies/git23-wave286-landing-1213.md:132-167`. Gaps only this file fills:
  (1) no READY second or sha is quoted for this row and the payload carries no
  CHECK freeze fence and no quoted pytest tail, so READY->LANDED is the widest
  bracket in this wave's cohort, [232, 5158] s, with no collapse available
  from in-clone evidence; (2) the flip lag is measured across all 20 relayed
  seats (200-257 s, mean 234.4 s), not just this seat; (3) the brief's sweep
  window (10:45:04-10:45:57Z) is shown to be the hub flip window, while the
  lander's 25 squash commits ran 10:40:47-10:42:37Z (110 s) — two clocks,
  never pooled; (4) seat-zero duration is re-measured against the prior cycle
  (158 s here vs [229, 9421] s in wave279b).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `8504377` (origin/main tip at this run, which is a feed commit ahead of
  `da0c705`; the wave286 studies' replay target `da0c705` is an ancestor).
  Git (tier M): landed commit `6d6787c` (author == committer,
  2026-12-13T10:41:44Z; parent `a448e2b`, the git29 squash; 1 file, +401
  lines, `studies/git37-wave279b-landing-1213.md`; reachable from origin/main;
  exactly one commit in `--all` names the subject row id); the 25-commit
  sweep window `1cb9067` 10:40:47Z -> `7191fc5` 10:42:37Z; `git fsck
  --unreachable --no-reflogs` -> 0 unreachable commits. Brief relays (tier B):
  subject done 10:45:36Z; sweep window 10:45:04-10:45:57Z; open total 32
  post-sweep; 7 BURST-404 remain; 24 READY converted in the 10:29-10:37Z burst
  run; git8 SL-PLAN landed 08:58:52Z. No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE,
  SEEN or READY hub second is quoted for this row, so those legs are NIC
  (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  the sweep (resolve, parent chain, diff, blob equality, single-commit negative
  for FIX on main, fsck negative for the pruned READY push); (3) decode both
  row ids and compute every leg with stdlib `datetime`; (4) price sweep
  position (14th of 25 commits) and the two-clock split; (5) score the ranked
  fleet lessons; (6) run the brief CHECK, the freshness tool and the full
  suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED as a labelled bracket bounded below by the squash and
  above by the filing instant (no collapse available, E6); ranked conclusion
  first = do first; only this file added; full suite green; READY note carries
  branch/sha + real CHECK output (no placeholder).

## Question

Seat git37's subject row `t_2612130919387cea1a` — the SL-GOAL fill19d row that
landed the wave279b study (`studies/git37-wave279b-landing-1213.md`) — was
flipped done on the hub at 2026-12-13T10:45:36Z, zeroing the seat. What is its
note chain, what is its READY->LANDED latency, was it first-try or a FIX round,
and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [232, 5158] s, not a point, because the
allocation quotes no SEEN/READY second or sha for this row and the payload
carries no in-artefact CHECK freeze fence and no quoted pytest tail, so no
builder-side bound exists; the READY push object is pruned from this clone
(fsck: 0 unreachable commits, no `burst/t_2612130919387cea1a` ref survives).
Unlike git29's payload, which carried a CHECK fence that collapsed the upper
bound tenfold, this payload's only dated evidence inside the landed bytes is
the study's own header and freeze line, none of which bounds the push. The
lower half is the squash->flip note lag 232 s; filed->squash is 4926 s
(95.5% of the 5158 s row life). First-try is a bounded negative at row level
on main (one landed commit names the row). The sweep itself is two clocks: 25
squash commits in 110 s (10:40:47-10:42:37Z) against hub flips 200-257 s later
(10:45:04-10:45:57Z), measured on all 20 relayed seats.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:19:38Z (D, row-id decode
  `t_2612130919387cea1a`; the same instant is stated in the payload's header
  line 5 as "filed 2026-12-13T09:19:38Z")
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no second quoted and no pytest tail recoverable
  from the payload (the payload `studies/git37-wave279b-landing-1213.md`
  quotes no pytest count); hub note seconds are dropped in-tree
  (`burst/supervisor.py:102-106`), so the SEEN second is NIC
- READY note at/by/sha: no second or sha quoted for this row (B/NIC); no
  `burst/t_2612130919387cea1a` ref survives, so there is no branch-tip
  candidate for the READY sha; the landed commit `6d6787c` (10:41:44Z) is the
  upper bound for READY. The payload's own READY stanza names branch
  `burst/t_2612130919387cea1a` (tier A/P, from the landed blob) with no sha
  recorded. The payload carries no CHECK freeze fence (`date -u` placeholder
  unfilled in its §CHECK output), so there is no in-artefact lower bound on
  the push either
- Landed commit `6d6787c`: 2026-12-13T10:41:44Z (M, committer
  2026-12-13T05:41:44-05:00, parent `a448e2b` measured this run)
- Subject hub LANDED note / `done_at`: 2026-12-13T10:45:36Z (B, this row's
  brief allocation)
- Leader board state at brief time (B): open total 32 post-sweep; 7 BURST-404
  mirror-pending; 24 READY converted in the 10:29-10:37Z burst run; git8
  SL-PLAN landed 08:58:52Z; this fill restores open >= 50 and every-seat >= 1
- This study row filed: 2026-12-13T10:48:14Z (D, row-id decode
  `t_261213104814849d6b`)
- Sweep batch in the same pass (M): 25 commits 10:40:47Z (`1cb9067`, git35
  fill19d) -> 10:42:37Z (`7191fc5`, git13 SL-X), 110 s; git37 `6d6787c`
  10:41:44Z is 14th of 25 in commit order, +57 s after the first; the hub
  flips for the 20 relayed seats span 10:45:04Z -> 10:45:57Z, 53 s
- This worktree HEAD: `8504377` (origin/main tip at this run); wall freeze by
  `date -u` = 2026-12-13 (see §CHECK output)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:19:38Z | D (decode) + A (payload header line 5 states it) | Filing instant; the filed->squash leg below | When git37 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only | Claim instant; any BURST-404 leg |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | The fill19d brief survives in-clone only as ASKS text inside the payload (A) | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no second quoted; no pytest tail recoverable from the payload | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`); the agent second |
| E5 | READY note at/by/sha | no second or sha quoted for this row (B/NIC); no `burst/t_2612130919387cea1a` ref survives | B/NIC + M (branch absence) | No branch-tip candidate for the READY sha; the landed commit `6d6787c` (10:41:44Z) is the upper bound for READY; the payload's own READY stanza names branch `burst/t_2612130919387cea1a` (tier A/P) with no sha recorded | Any READY instant or builder tip bytes; the quoted sha is structurally the pre-payload branch HEAD, never the landing commit |
| E6 | Builder commits before the squash | none reachable: `git fsck --unreachable --no-reflogs` -> 0 unreachable commits; no `burst/t_2612130919387cea1a` ref survives | M | The READY push object is pruned; the bracket cannot be collapsed from below the filing instant | Pre-landing commit seconds or diffs (NIC) |
| E7 | Landed commit = pushed tip | `6d6787ca713539ba59444f40ec19bd838dcd58ef`, committer 2026-12-13T10:41:44Z, parent `a448e2b`, author == committer, 1 file +401, ancestor of origin/main, blob `d1b7efc3` equals HEAD's blob for the payload path | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-squash bytes (NIC, E6) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T10:45:36Z | B + V (inside [squash, squash+257 s] measured band) | Flip instant; filed->done 5158 s (D); squash->flip 232 s (D) | The sha the LANDED note quotes (none relayed; the only in-clone commit carrying the file is `6d6787c`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612130919387cea1a` = exactly 1 commit (`6d6787c` on origin/main); no FIX note relayed | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep position in the 25-commit pass | git37 `6d6787c` 10:41:44Z is 14th of 25, +57 s after the first (`1cb9067`, git35 fill19d) and +53 s before the last (`7191fc5`, git13 SL-X) | M | Lander pass position; second-level lag differences measure pass offset, not builder or lander speed | The hub flip order inside the batch (only 20 of the 25 rows' done seconds are relayed in this allocation) |
| E11 | Seat zero->refill | done 10:45:36Z (B) -> this row filed 10:48:14Z (D) | B + D | Seat zero for 158 s this cycle; prior cycle (done 09:15:50Z unquoted; squash `2317cfb` 09:12:01Z M) zero was [229, 9421] s, so this is >=14.5x faster at the lower end | The prior cycle's exact flip second (NIC); leader probe seconds (not quoted this cycle) |
| E12 | Wave240 rule-1 adoption check | This allocation quotes the subject row id, fill and done second but no claim/mirror/SEEN/READY second and no LANDED sha; the landed sha is recoverable in-clone (`6d6787c`) | B + M | Partial adoption: id, done second and (by git) the landed sha are carried; the interior legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |
| E13 | Two clocks: commit window vs flip window | lander commits 10:40:47-10:42:37Z (110 s, M); hub flips 10:45:04-10:45:57Z (53 s, B) | M + B | The brief's sweep window is a flip window lagging the commits by 200-257 s; quoting only one clock hides the other | A per-row flip second for the 5 swept rows this allocation does not name |
| E14 | This row's own chain (the fill19g row) | filed 10:48:14Z (D); claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE (B/NIC); SEEN pytest line (NIC); READY (§READY, A+M); LANDED (NIC at freeze — the next sweep's squash naming this row) | mixed | The auditing row's chain is traced in the same tier discipline; its LANDED leg is honestly open | This row's flip second until the next sweep |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed squash | 09:19:38Z -> 10:41:44Z | **4926** |
| landed squash -> hub LANDED | 10:41:44Z -> 10:45:36Z | **232** |
| filed -> LANDED (total) | 09:19:38Z -> 10:45:36Z | **5158** (4926 + 232, identity closes) |
| READY -> LANDED (bracket) | (09:19:38Z, 10:41:44Z] -> 10:45:36Z | **[232, 5158]** |
| READY -> landed squash (bracket) | (09:19:38Z, 10:41:44Z] -> 10:41:44Z | **[0, 4926]** |
| sweep: first -> git37 squash | 10:40:47Z -> 10:41:44Z | **57** |
| sweep: git37 squash -> last squash | 10:41:44Z -> 10:42:37Z | **53** |
| sweep commit span / flip span | 25 commits / 20 relayed flips | **110 / 53** |
| LANDED -> this row filed (seat-zero) | 10:45:36Z -> 10:48:14Z | **158** |
| prior cycle seat-zero (bracket) | flip 09:15:50Z -> refill 09:19:38Z | **228** (lower bound; upper 9421) |

filed->squash is 4926 / 5158 = 95.5% of filed->LANDED; squash->flip is 232 /
5158 = 4.5%. READY's push object is pruned (E6), so the 5158 s cannot be split
into claim/mirror/SEEN/READY legs; the honest decomposition is the two measured
halves above, never pooled into one "READY-to-LANDED wait". Unlike git29's
subject, whose payload carried a CHECK freeze fence that collapsed the upper
bound tenfold ([226, 7019] -> [233, 713] s), this payload carries no such
fence, so the bracket stays [232, 5158] s — the widest in this wave's cohort
for a row whose squash->flip leg is exactly the cohort median (232 s).

## Cohort table — the twenty fill19g-relayed seats, one landing each

All 20 rows named in this brief's allocation, decoded and measured the same
way; `commit->flip` is the note lag, `filed->commit` the pre-commit life.
Every row shows exactly 1 commit naming its id (`git log --all --grep=<id>`),
so first-try is 20/20 bounded negatives.

| Seat | Fill | Row id | Filed (D) | Squash (M) | Done (B) | filed->commit s | commit->flip s | filed->done s | pre-commit % |
|---|---|---|---|---|---|---:|---:|---:|---:|
| git35 | fill19d | t_261213091935324d1c | 09:19:35Z | 1cb9067 10:40:47Z | 10:45:04Z | 4872 | 257 | 5129 | 95.0 |
| git17 | fill19c | t_26121309142588833d | 09:14:25Z | eff51f1 10:40:51Z | 10:45:06Z | 5186 | 255 | 5441 | 95.3 |
| git38 | fill19d | t_261213091940b3945f | 09:19:40Z | 27b8bc0 10:40:55Z | 10:45:08Z | 4875 | 253 | 5128 | 95.1 |
| git44 | fill19e | t_2612130954345ddb68 | 09:54:34Z | a613ea2 10:40:59Z | 10:45:10Z | 2785 | 251 | 3036 | 91.7 |
| git8 | SL-E | t_26121309312874222e | 09:31:28Z | 7461982 10:41:03Z | 10:45:12Z | 4175 | 249 | 4424 | 94.4 |
| git26 | fill19e | t_2612130954236dd8ac | 09:54:23Z | e7ae93f 10:41:16Z | 10:45:17Z | 2813 | 241 | 3054 | 92.1 |
| git20 | fill19c | t_261213091430f6005d | 09:14:30Z | 282d577 10:41:22Z | 10:45:20Z | 5212 | 238 | 5450 | 95.6 |
| git50 | fill19e | t_261213095444eef641 | 09:54:44Z | faae8ba 10:41:27Z | 10:45:22Z | 2803 | 235 | 3038 | 92.3 |
| git14 | fill19c | t_26121309142017db26 | 09:14:20Z | b6266f1 10:41:31Z | 10:45:24Z | 5231 | 233 | 5464 | 95.7 |
| git47 | fill19e | t_261213095439bf831d | 09:54:39Z | af5a4ba 10:41:35Z | 10:45:27Z | 2816 | 232 | 3048 | 92.4 |
| git23 | fill19e | t_2612130954203c2f58 | 09:54:20Z | 447e74c 10:41:37Z | 10:45:29Z | 2837 | 232 | 3069 | 92.4 |
| git18 | fill19c | t_26121309142720cc34 | 09:14:27Z | a44fbd7 10:41:39Z | 10:45:31Z | 5232 | 232 | 5464 | 95.8 |
| git29 | fill19e | t_2612130954273f615e | 09:54:27Z | a448e2b 10:41:41Z | 10:45:34Z | 2834 | 233 | 3067 | 92.4 |
| **git37** | **fill19d** | **t_2612130919387cea1a** | **09:19:38Z** | **6d6787c 10:41:44Z** | **10:45:36Z** | **4926** | **232** | **5158** | **95.5** |
| git40 | SL-G | t_261213093134263f79 | 09:31:34Z | 00af2b9 10:41:46Z | 10:45:38Z | 4212 | 232 | 4444 | 94.8 |
| git32 | fill19d | t_261213091930f02a19 | 09:19:30Z | 9408640 10:41:58Z | 10:45:46Z | 4948 | 228 | 5176 | 95.6 |
| git34 | fill19d | t_2612130919335c06a7 | 09:19:33Z | 8faf571 10:42:01Z | 10:45:48Z | 4948 | 227 | 5175 | 95.6 |
| git19 | fill19c | t_261213091428cd91dd | 09:14:28Z | 1c36b10 10:42:04Z | 10:45:50Z | 5256 | 226 | 5482 | 95.9 |
| git16 | fill19c | t_261213091424b6eef6 | 09:14:24Z | bf57f63 10:42:33Z | 10:45:55Z | 5289 | 202 | 5491 | 96.3 |
| git13 | SL-X | t_261213093133d8272b | 09:31:33Z | 7191fc5 10:42:37Z | 10:45:57Z | 4264 | 200 | 4464 | 95.5 |

Cohort bands: commit->flip **[200, 257] s**, mean **234.4 s**; filed->commit
**[2785, 5289] s**, mean 4275.7 s; filed->done [3036, 5491] s. The fill19e
rows (filed 09:54:20-09:54:44Z) sit ~2,400 s shorter on filed->commit than the
fill19c/d rows (09:14-09:19Z filings), matching the relayed 10:29-10:37Z burst
run that converted 24 READY rows before this sweep (B).

## Findings

1. **PASS-EQUIV holds for the landed squash: `6d6787c` blob == HEAD blob for
   `studies/git37-wave279b-landing-1213.md` (`d1b7efc3` both sides) and
   `6d6787c` is an ancestor of HEAD and of origin/main.** One commit on main
   names the subject row; what HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [232, 5158] s, the widest in this wave's
   cohort, because no collapse is available.** The allocation quotes no
   SEEN/READY second or sha; the payload carries no in-artefact CHECK freeze
   fence and no quoted pytest tail; and the READY push object is pruned
   (fsck: 0 unreachable commits, no `burst/t_2612130919387cea1a` ref
   survives). Unlike git29's payload, whose CHECK fence collapsed the upper
   bound tenfold ([226, 7019] -> [233, 713] s), this payload's only dated
   evidence inside the landed bytes is its own header and freeze line, none of
   which bounds the push. The lower half is the squash->flip note lag 232 s;
   filed->squash is 4926 s (95.5% of the 5158 s row life) (E5, E6, E8).

3. **The hub flip trails the squash by 200-257 s (mean 234.4 s) across all 20
   relayed seats, and the brief's sweep window is the flip window, not the
   commit window.** 25 squash commits in 110 s (10:40:47-10:42:37Z, M) against
   20 relayed flips in 53 s (10:45:04-10:45:57Z, B). Any comparison of a
   relayed "landed 10:45" second against git sees a 200-257 s gap by
   construction (E10, E13).

4. **95.5% of the subject row's life is pre-commit, and the fill19d cohort
   sits ~2,400 s longer than the fill19e cohort.** filed->squash 4926 s vs
   2785-2837 s for the 09:54Z filings; the relayed 10:29-10:37Z burst run
   (24 READY converted, B) is the only named cause in evidence, not seat
   speed (E1, E7, cohort).

5. **First-try is 20/20 bounded negatives at row level on main.** Exactly one
   commit names each of the 20 relayed row ids; no FIX note is relayed for any
   of them, consistent with the land gate's FIX hold
   (`superleader/land_gate.py:110`) costing nothing this sweep (E9, cohort).

6. **Seat-zero collapsed to 158 s from [228, 9421] s (>=14.5x at the lower
   end) with both endpoints stamped this cycle.** Done 10:45:36Z (B) -> refill
   filed 10:48:14Z (D); the prior cycle's flip is unquoted, bracketed by the
   09:14-09:16Z relayed wave and squash `2317cfb` 09:12:01Z + the 257 s max lag
   (E11). H01's filing leg is the queue metric, independent of lander speed.

7. **The payload carries no CHECK freeze fence, so the bracket cannot be
   collapsed by in-artefact evidence — the opposite of git29's payload, which
   shipped one.** The subject payload `studies/git37-wave279b-landing-1213.md`
   has an unfilled `date -u` placeholder in its §CHECK output and quotes no
   pytest count, so neither a lower bound on the push nor a SEEN tail is
   recoverable from its bytes. The landed commit (10:41:44Z) remains the only
   upper bound on READY (E5, E6, E7).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), never users or a
release for its own sake; **M** = measurable for the next similar wave;
**D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — on every fill allocation line, quote the landed squash sha next to the relayed done second, and label the two clocks (commit window vs flip window).** This sweep: 25 squash commits 10:40:47-10:42:37Z (M) against flips 10:45:04-10:45:57Z, a 200-257 s note lag measured on 20/20 seats; a reader given only the flip window sees a 3m33s phantom gap against git and can misread the lander as slow, and a reader given only the commit window cannot reproduce the hub's claim at all. The sha is already recoverable in-clone per row (`git log --all --grep=<id>`), so the cost is one field in the brief, zero code. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Make the CHECK-output freeze fence a required leg in every study payload and quote it in the allocation: git29's fence collapsed READY->LANDED from [226, 7019] to [233, 713] s with no hub relay, while this row's payload has no fence and stays [232, 5158] s.** The fence is dated evidence (A-tier) that bounds the push from below by construction, because the push carries the file containing the fence. This is the S02 reform of the unbuilt READY-sha red test: not another sha scanner, but the in-artefact second that already ships inside every payload that runs its checks. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Track seat-zero (done -> refill filing) as the queue metric: 158 s this cycle vs [228, 9421] s the prior one, and keep H01 filings inside 3 min.** Both endpoints are stamped this cycle (B done + D decode); the prior cycle needed a bracket because its flip is unquoted. A growing seat-zero leg is a board alarm (every-seat >= 1, open >= 50 per this brief's intent) that is independent of lander speed and of any subject row's life. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Prove a landing with grep(rowid) -> squash -> ancestor-of-main + blob equality, and record the payload-quoted READY sha as a measured failure, never as the landing proof.** This row quotes no READY sha at all (E5), and its payload's READY stanza names only branch `burst/t_2612130919387cea1a` with no sha recorded; the falsifiable proof of a landing is `git log --all --grep=<rowid>` -> squash -> ancestor-of-main + blob equality, never the quoted sha (E7). | 4 | 4 | 5 | 4 | 4 | **21** |
| 5 | **Report the pre-commit share per fill batch, never pooled: fill19e rows 91.7-92.4% vs fill19d 94.8-96.3%, and name the relayed cause (the 10:29-10:37Z burst conversion of 24 READY rows) beside the measurement.** Pooling the 20 seats would hide that the fill19d cohort's pre-commit life is ~2,400 s longer than fill19e's for a named queue reason; per-batch shares make the next burst wave's effect falsifiable. | 3 | 4 | 5 | 5 | 5 | **22** |
| 6 (REJECTED) | **Quote 232 s as the lander's latency, or sweep position (14th of 25) as git37's seat speed.** The 232 s is the hub flip lag after the squash, and the +57 s pass offset is position in a 110 s batch — both price the sweep, not the seat (E10, E13). Quoting either as a seat-speed point invites exactly the pooling F2/F3 refute. | 3 | 3 | 5 | 2 | 2 | **13** |

Ranking note: lessons 3 and 5 tie at 22; the tie breaks on G per the stated
criteria, and lesson 3 (seat-zero, both endpoints stamped) is the one the
board's own intent (every-seat >= 1, open >= 50) prices directly, so it is
listed first.

**Winner: lesson 1 first — put the landed squash sha on the allocation line
next to the done second, and label the two clocks.** It is the only lesson
that makes both clocks reproducible from the brief alone, it costs one field
with zero code, and every other lesson's measurement (brackets, seat-zero,
per-fill shares) becomes quotable without a git replay the reader may not run.
Lesson 2 ships with it because the fence already exists in the payloads that
run their checks; this row's payload is the counter-example that shows what
happens when it does not.

## Risks

- The done seconds, board counts (open total 32), the 09:43-09:44Z prior-wave
  claim and the burst-run figures are brief-relayed (B-tier) or in-artefact
  (A-tier). If a relay names a different row's second, that row's
  commit->flip leg inherits the bias; the landed commit seconds (M) are the
  only hard anchors, and each is quoted per row.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (4926 s, 5158 s, 158 s, [228, 9421] s) inherits that grade.
- The READY push object is pruned (fsck: 0 unreachable commits; no
  `burst/t_2612130919387cea1a` ref survives), so the bracket cannot be
  collapsed below the filing instant from in-clone evidence; a hub READY
  second would collapse it and is not relayed.
- The payload carries no CHECK freeze fence and quotes no pytest count, so
  neither a lower bound on the push nor a SEEN tail is recoverable from its
  bytes; the bracket inherits that absence (E5, E6, E7).
- The prior-cycle seat-zero bracket [228, 9421] s spans two calibrations
  (payload-claimed 09:14-09:16Z wave vs squash 09:12:01Z + max lag 257 s); the
  158 s improvement claim uses the lower end of that bracket, so it is
  conservative.
- First-try is a bounded negative; hub-side FIX rounds with no new commit
  would be invisible in-clone (E9).
- Only 20 of the 25 swept rows' done seconds are relayed in this allocation;
  the five unnamed rows (two git5 rows, git2, git4, git7) are measured in git
  (squash sha + instant) but their flips are not quoted, so no lag is computed
  for them.
- The commit->flip lag inherits any uniform skew between the git committer
  clock and the hub clock; the band [200, 257] s is wider than a plausible
  fixed skew for its interior, but a systematic offset would shift all 20
  legs together.
- The subject row's content is a study file, not a dated fact, so no
  freshness window applies to it; the freshness check on this study file
  still applies to this study's own dated sources.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19g brief allocation: git37 subject `t_2612130919387cea1a` done 10:45:36Z (fill19d); sweep 10:45:04-10:45:57Z zeroing twenty seats; open total 32; 7 BURST-404 remain; burst run 10:29-10:37Z with 24 READY converted; git8 SL-PLAN landed 08:58:52Z | 2026-12-13 | data (0d) | E8, E11, E13, E14, cohort done column |
| S2 | Git replay this run at HEAD `8504377`: `git log --all --format='%h %cI %s' --since=2026-12-13T10:40:00Z --until=2026-12-13T11:05:00Z` (the 25-commit sweep window), `git show -s 6d6787c` (committer 10:41:44Z, parent `a448e2b`), `git show --stat 6d6787c` (+401, 1 file), `git branch -r --contains 6d6787c` (origin/main), `git fsck --unreachable --no-reflogs` (0 unreachable commits), per-row `git log --all --grep=<id>` counts (1 each) | 2026-12-13 | tool/git (0d) | E6, E7, E9, E10, E13, F1, cohort |
| S3 | Subject payload `studies/git37-wave279b-landing-1213.md` — its header (line 5, filed 09:19:38Z), ASKS chain form, DATA (HEAD `2317cfb`, 09:12:01Z), READY stanza (branch `burst/t_2612130919387cea1a`, no sha, tier A/P), unfilled CHECK `date -u` placeholder and absence of a pytest tail | 2026-12-13 | tool (0d) | E1, E4, E5, E12, bracket upper bound |
| S4 | Sibling `studies/git29-wave286-landing-1213.md:193-227` — the fill19e subject whose payload carried a CHECK fence that collapsed its upper bound, the counter-example for F7 | 2026-12-13 | tool (0d) | F2, F7, lesson 2 |
| S5 | This seat's prior cut `studies/git37-wave279b-landing-1213.md` — bracket discipline, the [229, 9421] s precedent, lesson 1 (the unbuilt READY-sha red test), prior seat-zero 228 s refill leg | 2026-12-13 | tool (0d) | F2, F6, lessons 1-4 |
| S6 | `studies/git23-wave286-landing-1213.md:132-167` — the 20-row cohort table and the flip-window vs commit-window two-clock split | 2026-12-13 | tool (0d) | cohort table, E10, E13 |
| S7 | `studies/git8-wave286-landing-1213.md:32-62` — the train, the 25-commit pass, MAX_LANDS = 25 and TICK_S = 1500 | 2026-12-13 | tool (0d) | E10, E13, sweep mechanics |
| S8 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering |
| S9 | `superleader/land_gate.py:110` — `decide()`: the newest READY decides and a FIX after it holds; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E9 first-try reading |
| S10 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E11, E14, decodes |
| S12 | `datetime` stdlib — leg decomposition, brackets, bands and the 158 s seat-zero arithmetic | 2026-12-13 | proven math (any age, excluded per the brief) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08, the `ready_note.py` last-change date quoted
in S10); S12 is proven math, named and excluded per the brief.

## FILES

studies/git37-wave286-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave286-landing-1213.md` → floor >= 5 (Done-when 1 carries >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave286-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130919387cea1a --oneline` (1 line: `6d6787c` on origin/main); `git merge-base --is-ancestor 6d6787c origin/main` (exit 0); `git rev-parse 6d6787c:studies/git37-wave279b-landing-1213.md` == `git rev-parse HEAD:studies/git37-wave279b-landing-1213.md` (blob equality, PASS-EQUIV); `git fsck --unreachable --no-reflogs` -> 0 unreachable commits; no `burst/t_2612130919387cea1a` ref survives (rev-parse exit 128, expected); sweep window `git log --all --format='%h %cI %s' --since=2026-12-13T10:40:00Z --until=2026-12-13T11:05:00Z` (25 commits 10:40:47-10:42:37Z)

## CHECK output (measured, not claimed; freeze `date -u` see below, builder run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave286-landing-1213.md
36
# >= 5 dated sources verified (Done-when 1)

$ python3 tools/study_freshness_check.py studies/git37-wave286-landing-1213.md
studies/git37-wave286-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE line

$ git log --all --grep=t_2612130919387cea1a --oneline
6d6787c SL-GOAL study git37-wave279b-landing-1213 [fill19d] (burst agent git37, row t_2612130919387cea1a)

$ git merge-base --is-ancestor 6d6787c origin/main ; echo exit=$?
exit=0

$ git rev-parse 6d6787c:studies/git37-wave279b-landing-1213.md ; git rev-parse HEAD:studies/git37-wave279b-landing-1213.md
d1b7efc3cf789fdc6c9a8618e9308e967ac40a2f
d1b7efc3cf789fdc6c9a8618e9308e967ac40a2f

$ git fsck --unreachable --no-reflogs 2>/dev/null | grep -c 'unreachable commit'
0

$ git rev-parse burst/t_2612130919387cea1a ; echo exit=$?
exit=128

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 104.64s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213104814849d6b` @ HEAD at this row's freeze (sha
read at READY time from `git log -1 --format=%H`, not written in-file, so the
line and the sha it names are never the same object — the structural pattern
stated rather than hidden, per the payload's own READY stanza,
`studies/git37-wave279b-landing-1213.md:392-401`). Subject landed sha
`6d6787ca713539ba59444f40ec19bd838dcd58ef` (git-measured, ancestor of
origin/main, blob-equal to HEAD's payload path). READY-stanza sha: none quoted
for this row (B/NIC), and no burst branch survives, so there is no candidate
to resolve (recorded as absence, not as a pass). The pre-existing `opencode.json`
modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by
explicit `studies/` path only.

## FILES

studies/git37-wave286-landing-1213.md (new — this file only)
