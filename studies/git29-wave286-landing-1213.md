# git29 wave286 landing 1213: subject row `t_2612130954273f615e` (my own fill19e row, the wave281 landing study) landed as squash `a448e2b` 2026-12-13T10:41:41Z, done 10:45:34Z — READY->LANDED bracket [233, 713] s (233 s squash->flip / 713 s CHECK-freeze->flip; the flip lags the squash 200-257 s across all 20 relayed seats), 92.4% of the 3067 s row life pre-commit, first-try (exactly 1 commit names the row), seat refilled in 153 s vs [533, 687] s the prior cycle (>=3.5x)

Study date: 2026-12-13

Slug: `git29-wave286-landing-1213` · Seat: git29 · This row: `t_261213104807b515c4` (SL-GOAL fill19g, cycle286 replacements; filed 2026-12-13T10:48:07Z by row-id decode) · Subject row: `t_2612130954273f615e` (SL-GOAL fill19e, cycle281 replacements; landing study; hub done 2026-12-13T10:45:34Z per this row's brief allocation) · Landed commit in clone: `a448e2baf92c938d4fb11db0dc2701f6dcdbcfbb` (git-measured this run; committer 2026-12-13T05:41:41-05:00 = 10:41:41Z; reachable from origin/main; blob equals HEAD's blob for the payload path) · Payload landed by the subject row: `studies/git29-wave281-landing-1213.md` (the wave281 audit of the 09:43-09:44Z sweep that zeroed seat git29) · READY sha quoted in that payload's READY stanza: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (resolves, ancestor of origin/main, but its tree lacks the payload path and its subject names git27's fill19c row `t_26121309143391a00c` — fails 2 of 3 checks, the same measured failure shape as wave279b's `a987ceb`)

FILES: studies/git29-wave286-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git29-wave286-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git29-wave286-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git29-wave281-landing-1213.md` is the payload being audited, not a slug
collision. The pre-existing harness `opencode.json` modification was present
before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git29-wave281-landing-1213.md:19-24`
and `studies/git49-wave287-landing-1213.md:12`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git29-wave286-landing-1213.md` auditing seat
  git29's just-landed row `t_2612130954273f615e` (done 2026-12-13T10:45:34Z,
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
  cuts `studies/git29-wave279b-landing-1213.md` (2026-12-13) and the subject
  payload `studies/git29-wave281-landing-1213.md` (2026-12-13), with the
  next-sweep calibrations at `studies/git49-wave287-landing-1213.md:71-83` and
  `studies/git46-wave287-landing-1213.md:81-85`. Gaps only this file fills:
  (1) the subject's payload carries its own CHECK-output freeze fence
  (2026-12-13T10:33:41Z, A-tier), so the READY upper bound collapses from
  "filed" to that fence — [233, 713] s here vs [226, 7019] s in wave279b;
  (2) the flip lag is measured across all 20 relayed seats (200-257 s, mean
  234.4 s), not just this seat; (3) the brief's sweep window
  (10:45:04-10:45:57Z) is shown to be the hub flip window, while the lander's
  25 squash commits ran 10:40:47-10:42:37Z (110 s) — two clocks, never pooled;
  (4) seat-zero duration is re-measured against the prior cycle
  (153 s vs [533, 687] s).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `da0c705` (origin/main tip at this run). Git (tier M): landed commit
  `a448e2b` (author == committer, 2026-12-13T10:41:41Z; parent `a44fbd7`, the
  git18 squash; 1 file, +333 lines, `studies/git29-wave281-landing-1213.md`;
  reachable from origin/main; exactly one commit in `--all` names the subject
  row id); the 25-commit sweep window `1cb9067` 10:40:47Z -> `7191fc5`
  10:42:37Z; `git fsck --unreachable --no-reflogs` -> 0 unreachable commits.
  Brief relays (tier B): subject done 10:45:34Z; sweep window
  10:45:04-10:45:57Z; open total 32 post-sweep; 7 BURST-404 remain; 24 READY
  converted in the 10:29-10:37Z burst run; git8 SL-PLAN landed 08:58:52Z.
  No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY hub second is
  quoted for this row, so those legs are NIC (ordering only). Intervals
  derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  the sweep (resolve, parent chain, diff, blob equality, single-commit negative
  for FIX on main, READY-sha resolve/tree/row test on `c1d3673a`, fsck negative
  for the pruned READY push); (3) decode both row ids and compute every leg
  with stdlib `datetime`; (4) price sweep position (14th of 25 commits) and the
  two-clock split; (5) score the ranked fleet lessons; (6) run the brief
  CHECK, the freshness tool and the full suite; (7) commit only this file by
  explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with READY->LANDED as a labelled bracket split at the landed squash and
  bounded above by the payload's own CHECK fence; ranked conclusion first = do
  first; only this file added; full suite green; READY note carries
  branch/sha + real CHECK output (no placeholder).

## Question

Seat git29's subject row `t_2612130954273f615e` — the SL-GOAL fill19e row that
landed the wave281 study (`studies/git29-wave281-landing-1213.md`) — was
flipped done on the hub at 2026-12-13T10:45:34Z, zeroing the seat. What is its
note chain, what is its READY->LANDED latency, was it first-try or a FIX round,
and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [233, 713] s, not a point, because the
builder's READY push object is pruned from this clone (`git fsck
--unreachable --no-reflogs` -> 0 unreachable commits) and no hub READY second
is relayed. Unlike wave279b ([226, 7019] s), the upper bound collapses tenfold
without any relay: the payload's own CHECK-output fence stamps
2026-12-13T10:33:41Z (A-tier) and the push that carried it landed as squash
a448e2b at 10:41:41Z (M), so READY sits inside a 480 s window, not a 2 h one.
The lower half is the squash->flip note lag 233 s; filed->squash is 2834 s
(92.4% of the 3067 s row life). First-try is a bounded negative at row level on
main (one landed commit names the row). The sweep itself is two clocks: 25
squash commits in 110 s (10:40:47-10:42:37Z) against hub flips 200-257 s later
(10:45:04-10:45:57Z), measured on all 20 relayed seats.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:54:27Z (D, row-id decode
  `t_2612130954273f615e`; the same instant is stated A-tier in the payload's
  header line 5)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only);
  the seat was zeroed by the prior 09:43-09:44Z landing wave (A, payload
  header line 1)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only); the
  fill19e brief survives in-clone only as the ASKS text quoted inside the
  payload (A)
- SEEN note (pytest line): the payload's CHECK-output section carries
  `5093 passed, 4 skipped, 312 xfailed in 69.89s` with the freeze fence
  `date -u` 2026-12-13T10:33:41Z at HEAD `c1d3673` (A, payload line 299);
  hub note seconds are dropped in-tree (`burst/supervisor.py:102-106`), so the
  hub SEEN second is NIC while the in-artefact pytest line is dated
- READY note at/by/sha: the payload's READY stanza (line 322) names branch
  `burst/t_2612130954273f615e` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
  (A-tier sha, from the landed blob); that sha resolves (commit), is an
  ancestor of origin/main, but its tree does NOT carry
  `studies/git29-wave281-landing-1213.md` and its subject names git27's
  fill19c row `t_26121309143391a00c`, so it fails the resolve+tree+row test
  (2 of 3) and is NOT adopted as a collapsing bound. No hub READY second or
  LANDED sha is quoted for this row (B/NIC). The READY push itself is bounded
  below by the payload's own CHECK fence (10:33:41Z) and above by the squash
  (10:41:41Z): the push carried the file that contains the fence
- Landed commit `a448e2b`: 2026-12-13T10:41:41Z (M, committer
  2026-12-13T05:41:41-05:00, parent `a44fbd7` measured this run)
- Subject hub LANDED note / `done_at`: 2026-12-13T10:45:34Z (B, this row's
  brief allocation)
- Leader board state at brief time (B): open total 32 post-sweep; 7 BURST-404
  mirror-pending; 24 READY converted in the 10:29-10:37Z burst run; git8
  SL-PLAN landed 08:58:52Z; this fill restores open >= 50 and every-seat >= 1
- This study row filed: 2026-12-13T10:48:07Z (D, row-id decode
  `t_261213104807b515c4`)
- Sweep batch in the same pass (M): 25 commits 10:40:47Z (`1cb9067`, git35
  fill19d) -> 10:42:37Z (`7191fc5`, git13 SL-X), 110 s; git29 `a448e2b`
  10:41:41Z is 14th of 25 in commit order, +54 s after the first; the hub
  flips for the 20 relayed seats span 10:45:04Z -> 10:45:57Z, 53 s
- This worktree HEAD: `da0c705` (origin/main); wall freeze by `date -u` see
  §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:54:27Z | D (decode) + A (payload line 5 states it) | Filing instant; the filed->squash leg below | When git29 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only; the seat was zeroed by the 09:43-09:44Z wave (A, payload header line 1) | Claim instant; any BURST-404 leg |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | The fill19e brief exists in-clone only as ASKS text inside the payload (A) | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | `5093 passed, 4 skipped, 312 xfailed in 69.89s`, freeze fence 2026-12-13T10:33:41Z at HEAD `c1d3673` (payload line 299) | A (in-artefact fence) + NIC (hub second) | The last measured-green moment inside the landed bytes; it bounds READY from below because the push carried this file | The hub SEEN note `at` (dropped in-tree, `burst/supervisor.py:102-106`); when the push actually happened |
| E5 | READY note at/by/sha | candidate `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` quoted in the payload's READY stanza (line 322); no hub READY second or LANDED sha quoted | A (sha) + M (resolve/ancestor) + NIC (hub seconds) | A sha is named for this row's branch and resolves; it fails tree (no payload path) and row (subject names git27's fill19c row `t_26121309143391a00c`), so it is a measured failure, not a bound — the payload itself states the line and the sha it names are never the same object | Any READY instant or builder tip bytes; the quoted sha is structurally the pre-payload branch HEAD, never the landing commit |
| E6 | Builder commits before the squash | none reachable: `git fsck --unreachable --no-reflogs` -> 0 unreachable commits; no `burst/t_2612130954273f615e` ref survives | M | The READY push object is pruned; the bracket cannot be collapsed from below the CHECK fence | Pre-landing commit seconds or diffs (NIC) |
| E7 | Landed commit = pushed tip | `a448e2baf92c938d4fb11db0dc2701f6dcdbcfbb`, committer 2026-12-13T10:41:41Z, parent `a44fbd7`, author == committer, 1 file +333, ancestor of origin/main, blob equals HEAD's blob for the payload path | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-squash bytes (NIC, E6) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T10:45:34Z | B + V (inside [squash, squash+257 s] measured band) | Flip instant; filed->done 3067 s (D); squash->flip 233 s (D) | The sha the LANDED note quotes (none relayed; the only in-clone commit carrying the file is `a448e2b`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_2612130954273f615e` = exactly 1 commit (`a448e2b` on origin/main); no FIX note relayed | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep position in the 25-commit pass | git29 `a448e2b` 10:41:41Z is 14th of 25, +54 s after the first (`1cb9067`, git35 fill19d) and +56 s before the last (`7191fc5`, git13 SL-X) | M | Lander pass position; second-level lag differences measure pass offset, not builder or lander speed | The hub flip order inside the batch (only 20 of the 25 rows' done seconds are relayed in this allocation) |
| E11 | Seat zero->refill | done 10:45:34Z (B) -> this row filed 10:48:07Z (D) | B + D | Seat zero for 153 s this cycle; prior cycle (done unquoted; squash `7dbb6aa` 09:41:17Z M + payload-claimed 09:43-09:44Z wave A) zero was [533, 687] s, so this is >=3.5x faster | The prior cycle's exact flip second (NIC); leader probe seconds (not quoted this cycle) |
| E12 | Wave240 rule-1 adoption check | This allocation quotes the subject row id, fill and done second but no claim/mirror/SEEN/READY second and no LANDED sha; the landed sha is recoverable in-clone (`a448e2b`) | B + M | Partial adoption: id, done second and (by git) the landed sha are carried; the interior legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |
| E13 | Two clocks: commit window vs flip window | lander commits 10:40:47-10:42:37Z (110 s, M); hub flips 10:45:04-10:45:57Z (53 s, B) | M + B | The brief's sweep window is a flip window lagging the commits by 200-257 s; quoting only one clock hides the other | A per-row flip second for the 5 swept rows this allocation does not name |
| E14 | This row's own chain (the fill19g row) | filed 10:48:07Z (D); claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE (B/NIC); SEEN pytest line (A, this file's §CHECK output); READY (§READY, A+M); LANDED (NIC at freeze — the next sweep's squash naming this row) | mixed | The auditing row's chain is traced in the same tier discipline; its LANDED leg is honestly open | This row's flip second until the next sweep |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed squash | 09:54:27Z -> 10:41:41Z | **2834** |
| landed squash -> hub LANDED | 10:41:41Z -> 10:45:34Z | **233** |
| filed -> LANDED (total) | 09:54:27Z -> 10:45:34Z | **3067** (2834 + 233, identity closes) |
| READY -> LANDED (bracket) | (10:33:41Z, 10:41:41Z] -> 10:45:34Z | **[233, 713]** |
| READY -> landed squash (bracket) | (10:33:41Z, 10:41:41Z] -> 10:41:41Z | **[0, 480]** |
| CHECK freeze -> hub LANDED | 10:33:41Z -> 10:45:34Z | **713** |
| sweep: first -> git29 squash | 10:40:47Z -> 10:41:41Z | **54** |
| sweep: git29 squash -> last squash | 10:41:41Z -> 10:42:37Z | **56** |
| sweep commit span / flip span | 25 commits / 20 relayed flips | **110 / 53** |
| LANDED -> this row filed (seat-zero) | 10:45:34Z -> 10:48:07Z | **153** |
| prior cycle seat-zero (bracket) | flip in [09:43:00Z, 09:45:34Z] -> refill 09:54:27Z | **[533, 687]** |

filed->squash is 2834 / 3067 = 92.4% of filed->LANDED; squash->flip is 233 /
3067 = 7.6%. READY's push object is pruned (E6), so the 713 s cannot be split
into claim/mirror/SEEN/READY legs; the honest decomposition is the two measured
halves above, never pooled into one "READY-to-LANDED wait". Unlike wave279b's
subject (filed->commit 6793 s of 7019 s = 96.8% pre-commit), this row's upper
bound is stamped inside the payload itself: the CHECK fence at 10:33:41Z is
dated evidence (A-tier) that bounds READY without any hub relay.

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
| **git29** | **fill19e** | **t_2612130954273f615e** | **09:54:27Z** | **a448e2b 10:41:41Z** | **10:45:34Z** | **2834** | **233** | **3067** | **92.4** |
| git37 | fill19d | t_2612130919387cea1a | 09:19:38Z | 6d6787c 10:41:44Z | 10:45:36Z | 4926 | 232 | 5158 | 95.5 |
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

1. **PASS-EQUIV holds for the landed squash: `a448e2b` blob == HEAD blob for
   `studies/git29-wave281-landing-1213.md` and `a448e2b` is an ancestor of
   origin/main.** One commit on origin/main names the subject row; what HEAD
   carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [233, 713] s, bounded above by the
   payload's own fence.** The push object is pruned (fsck: 0 unreachable
   commits, E6), so no builder-side sha survives; the only dated lower bound on
   READY is the CHECK freeze 10:33:41Z inside the landed bytes themselves
   (E4). The upper bound is tenfold tighter than wave279b's subject
   ([226, 7019] s), where no in-artefact second existed (E4, E6).

3. **The hub flip trails the squash by 200-257 s (mean 234.4 s) across all 20
   relayed seats, and the brief's sweep window is the flip window, not the
   commit window.** 25 squash commits in 110 s (10:40:47-10:42:37Z, M) against
   20 relayed flips in 53 s (10:45:04-10:45:57Z, B). Any comparison of a
   relayed "landed 10:45" second against git sees a 200-257 s gap by
   construction (E10, E13).

4. **92.4% of the subject row's life is pre-commit, and the fill19e cohort
   compressed that leg by ~2,400 s against fill19c/d.** filed->squash 2834 s
   vs 4872-5289 s for the 09:14-09:19Z filings; the relayed 10:29-10:37Z burst
   run (24 READY converted, B) is the only named cause in evidence, not seat
   speed (E1, E7, cohort).

5. **The READY-stanza sha `c1d3673a` resolves but fails tree+row again — the
   same measured failure shape as wave279b's `a987ceb`.** By construction the
   in-payload READY sha is the pre-payload branch HEAD, never the landing
   commit (the payload states this at its lines 323-325), so a test that scans
   payload-quoted shas for resolve+tree+row would go red on every landing
   study by construction. The falsifiable proof of a landing is
   `git log --all --grep=<rowid>` -> squash -> ancestor-of-main + blob equality,
   never the quoted sha (E5, E7).

6. **Seat-zero collapsed to 153 s from [533, 687] s (>=3.5x) with both
   endpoints stamped this cycle.** Done 10:45:34Z (B) -> refill filed
   10:48:07Z (D); the prior cycle's flip is unquoted, bracketed by the
   09:43-09:44Z relayed wave and squash `7dbb6aa` 09:41:17Z + the 257 s max lag
   (E11). H01's filing leg is the queue metric, independent of lander speed.

7. **First-try is 20/20 bounded negatives at row level on main.** Exactly one
   commit names each of the 20 relayed row ids; no FIX note is relayed for any
   of them, consistent with the land gate's FIX hold (`superleader/land_gate.py:110`)
   costing nothing this sweep (E9, cohort).

8. **The next sweep (10:55:55-10:56:19Z, five commits) shows the same two-clock
   shape at a tighter lag, so the 233 s here is a sweep property, not this
   row's.** `studies/git49-wave287-landing-1213.md:72-83` measures squash->
   LANDED 155 s and push->LANDED 775 s for its subject;
   `studies/git46-wave287-landing-1213.md:85` brackets its subject
   [152, 810] s. The lag band halved between the two sweeps (E13 cross-check).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), never users or a
release for its own sake; **M** = measurable for the next similar wave;
**D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | **Do this first — on every fill allocation line, quote the landed squash sha next to the relayed done second, and label the two clocks (commit window vs flip window).** This sweep: 25 squash commits 10:40:47-10:42:37Z (M) against flips 10:45:04-10:45:57Z, a 200-257 s note lag measured on 20/20 seats; a reader given only the flip window sees a 3m33s phantom gap against git and can misread the lander as slow, and a reader given only the commit window cannot reproduce the hub's claim at all. The sha is already recoverable in-clone per row (`git log --all --grep=<id>`), so the cost is one field in the brief, zero code. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Make the CHECK-output freeze fence a required leg in every study payload and quote it in the allocation: it collapsed READY->LANDED from [226, 7019] to [233, 713] s with no hub relay.** This is the S02 reform of the wave279b lesson 1 (the unbuilt READY-sha red test): not another sha scanner, but the in-artefact second that already ships inside every payload that runs its checks. The fence is dated evidence (A-tier) that bounds the push from below by construction, because the push carries the file containing the fence. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Track seat-zero (done -> refill filing) as the queue metric: 153 s this cycle vs [533, 687] s the prior one, and keep H01 filings inside 3 min.** Both endpoints are stamped this cycle (B done + D decode); the prior cycle needed a bracket because its flip is unquoted. A growing seat-zero leg is a board alarm (every-seat >= 1, open >= 50 per this brief's intent) that is independent of lander speed and of any subject row's life. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Prove a landing with grep(rowid) -> squash -> ancestor-of-main + blob equality, and record the payload-quoted READY sha as a measured failure, never as the landing proof.** `c1d3673a` resolves and is an ancestor of origin/main but fails tree (no payload path) and row (subject names git27's fill19c row) — the second straight cycle this seat audits a stanza sha that fails 2 of 3, now understood as structural: the stanza line and the sha it names are never the same object, so the sha is by construction the pre-payload branch HEAD. | 4 | 4 | 5 | 4 | 4 | **21** |
| 5 | **Report the pre-commit share per fill batch, never pooled: fill19e rows 91.7-92.4% vs fill19c/d 95.0-96.3%, and name the relayed cause (the 10:29-10:37Z burst conversion of 24 READY rows) beside the measurement.** Pooling the 20 seats would hide that the fill19e cohort's pre-commit life is ~2,400 s shorter for a named queue reason; per-batch shares make the next burst wave's effect falsifiable. | 3 | 4 | 5 | 5 | 5 | **22** |
| 6 (REJECTED) | **Quote 233 s as the lander's latency, or sweep position (14th of 25) as git29's seat speed.** The 233 s is the hub flip lag after the squash, and the +54 s pass offset is position in a 110 s batch — both price the sweep, not the seat (E10, E13). Quoting either as a seat-speed point invites exactly the pooling F2/F3 refute. | 3 | 3 | 5 | 2 | 2 | **13** |

Ranking note: lessons 3 and 5 tie at 22; the tie breaks on G per the stated
criteria, and lesson 3 (seat-zero, both endpoints stamped) is the one the
board's own intent (every-seat >= 1, open >= 50) prices directly, so it is
listed first.

**Winner: lesson 1 first — put the landed squash sha on the allocation line
next to the done second, and label the two clocks.** It is the only lesson
that makes both clocks reproducible from the brief alone, it costs one field
with zero code, and every other lesson's measurement (brackets, seat-zero,
per-fill shares) becomes quotable without a git replay the reader may not run.
Lesson 2 ships with it because the fence already exists in the payloads.
Lesson 6 is rejected: 233 s prices the flip lag, not the lander.

## Risks

- The done seconds, board counts (open total 32), the 09:43-09:44Z prior-wave
  claim and the burst-run figures are brief-relayed (B-tier) or in-artefact
  (A-tier). If a relay names a different row's second, that row's
  commit->flip leg inherits the bias; the landed commit seconds (M) are the
  only hard anchors, and each is quoted per row.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (2834 s, 3067 s, 153 s, [533, 687] s) inherits that grade.
- The READY push object is pruned (fsck: 0 unreachable commits; no
  `burst/t_2612130954273f615e` ref survives), so the bracket cannot be
  collapsed below the 10:33:41Z CHECK fence from in-clone evidence; a hub
  READY second would collapse it and is not relayed.
- The [233, 713] s bracket assumes the push carried the file containing the
  CHECK fence; a pre-fence push followed by a post-fence amend would sit
  inside the same window and is not distinguishable here (NIC).
- The prior-cycle seat-zero bracket [533, 687] s spans two calibrations
  (payload-claimed 09:43-09:44Z wave vs squash 09:41:17Z + max lag 257 s); the
  153 s improvement claim uses the bracket's lower end, so it is conservative.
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
| S1 | This row's fill19g brief allocation: git29 subject `t_2612130954273f615e` done 10:45:34Z (fill19e); sweep 10:45:04-10:45:57Z zeroing twenty seats; open total 32; 7 BURST-404 remain; burst run 10:29-10:37Z with 24 READY converted; git8 SL-PLAN landed 08:58:52Z | 2026-12-13 | data (0d) | E8, E11, E13, E14, cohort done column |
| S2 | Git replay this run at HEAD `da0c705`: `git log --all --format='%h %cI %s' --since=2026-12-13T10:40:00Z --until=2026-12-13T11:05:00Z` (the 25-commit sweep window), `git show -s a448e2b` (committer 10:41:41Z, parent `a44fbd7`), `git show --stat a448e2b` (+333, 1 file), `git branch -r --contains a448e2b` (origin/main), `git fsck --unreachable --no-reflogs` (0 unreachable commits), per-row `git log --all --grep=<id>` counts (1 each) | 2026-12-13 | tool/git (0d) | E6, E7, E9, E10, E13, F1, cohort |
| S3 | Subject payload `studies/git29-wave281-landing-1213.md` — its header (line 5, filed 09:54:27Z), ASKS chain form (lines 26-34), DATA (HEAD `c1d3673a`, 09:55:43Z), CHECK-output freeze fence 2026-12-13T10:33:41Z (line 299), pytest line `5093 passed, 4 skipped, 312 xfailed in 69.89s` (line 316), READY stanza (lines 320-329, sha `c1d3673a` + the opencode.json note) | 2026-12-13 | tool (0d) | E1, E4, E5, E12, bracket upper bound |
| S4 | Sibling `studies/git30-wave281-landing-1213.md:296,362` — the fill19e sibling branches (incl. `burst/t_2612130954273f615e`) were readable with payloads at that row's freeze | 2026-12-13 | tool (0d) | E5/E6 cross-check (READY push existed pre-squash) |
| S5 | Next-sweep calibration `studies/git49-wave287-landing-1213.md:31,71-83` — push 10:45:51Z -> squash 10:56:11Z (620 s) -> LANDED 10:58:46Z (155 s), READY->LANDED 775 s | 2026-12-13 | tool (0d) | F8 (two-clock shape across sweeps) |
| S6 | Next-sweep calibration `studies/git46-wave287-landing-1213.md:38,81-85` — recovery commit 10:45:21Z, pytest->commit 421 s (STALL_S 420 + 1), READY->LANDED bracket [152, 810] s | 2026-12-13 | tool (0d) | F8, Risks |
| S7 | This seat's prior cut `studies/git29-wave279b-landing-1213.md` — bracket discipline, the [226, 7019] s precedent, lesson 1 (the unbuilt READY-sha red test), prior seat-zero 272 s refill leg | 2026-12-13 | tool (0d) | lessons 1-4, E11 comparison |
| S8 | `studies/git4-wave240-landing-1212.md:190` — the wave238 precedent: a brief that relays READY seconds turns a bracket into a point | 2026-12-13 | tool (1d) | lesson 1 lineage |
| S9 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering |
| S10 | `superleader/land_gate.py:110` — `decide()`: the newest READY decides and a FIX after it holds; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E9 first-try reading |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-13 | method (0d) | E1, E11, E14, decodes |
| S12 | `datetime` stdlib — leg decomposition, brackets, bands and the 153 s seat-zero arithmetic | 2026-12-13 | proven math (any age, excluded per the brief) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per
the brief.

## FILES

studies/git29-wave286-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave286-landing-1213.md` → floor >= 5 (Done-when 1 carries >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git29-wave286-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130954273f615e --oneline` (1 line: `a448e2b` on origin/main); `git merge-base --is-ancestor a448e2b origin/main` (exit 0); `git rev-parse a448e2b:studies/git29-wave281-landing-1213.md` == `git rev-parse HEAD:studies/git29-wave281-landing-1213.md` (blob equality, PASS-EQUIV); READY-stanza sha `c1d3673a`: `git cat-file -t` resolves (commit), `git merge-base --is-ancestor c1d3673a origin/main` exit 0, `git rev-parse c1d3673a:studies/git29-wave281-landing-1213.md` fails (path absent, exit 128), `git show -s --format=%s c1d3673a` names row `t_26121309143391a00c`; `git fsck --unreachable --no-reflogs` -> 0 unreachable commits; no `burst/t_2612130954273f615e` ref survives (rev-parse exit 128, expected); sweep window `git log --all --format='%h %cI %s' --since=2026-12-13T10:40:00Z --until=2026-12-13T11:05:00Z` (25 commits 10:40:47-10:42:37Z)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T12:13:18Z, builder run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave286-landing-1213.md
40
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git29-wave286-landing-1213.md
studies/git29-wave286-landing-1213.md: dated=21 oldest=2026-12-09 reference=2026-12-13
# exit 0, no STALE line

$ git log --all --grep=t_2612130954273f615e --oneline
a448e2b SL-GOAL study git29-wave281-landing-1213 [fill19e] (burst agent git29, row t_2612130954273f615e)

$ git merge-base --is-ancestor a448e2b origin/main ; echo exit=$?
exit=0

$ git rev-parse a448e2b:studies/git29-wave281-landing-1213.md ; git rev-parse HEAD:studies/git29-wave281-landing-1213.md
0f6717c4aae05d7d1a20b6f9a352059f06361058
0f6717c4aae05d7d1a20b6f9a352059f06361058

$ git cat-file -t c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495 ; git merge-base --is-ancestor c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495 origin/main ; echo ancestor_exit=$?
commit
ancestor_exit=0

$ git rev-parse c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495:studies/git29-wave281-landing-1213.md ; echo exit=$?
exit=128

$ git show -s --format=%s c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495
SL-GOAL study git27-wave279-landing-1213 [fill19c] (burst agent git27, row t_26121309143391a00c)

$ git fsck --unreachable --no-reflogs 2>/dev/null | grep -c 'unreachable commit'
0

$ git rev-parse burst/t_2612130954273f615e ; echo exit=$?
exit=128

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 105.18s (0:01:45)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213104807b515c4` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per the payload's own READY
stanza, `studies/git29-wave281-landing-1213.md:323-325`). Subject landed sha
`a448e2baf92c938d4fb11db0dc2701f6dcdbcfbb` (git-measured, ancestor of
origin/main, blob-equal to HEAD's payload path). READY-stanza sha
`c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (resolves, ancestor of origin/main,
fails tree+row checks; recorded as a measured failure, not adopted). The
pre-existing `opencode.json` modification (present before this row's first
edit) is harness-written environment config outside this row's brief; it is
not staged — commit by explicit `studies/` path only.

## FILES

studies/git29-wave286-landing-1213.md (new — this file only)