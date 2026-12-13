# Wave-251 landing at 02:29:07Z: git42 SL-GOAL study — first READY in, first done out, longest wait

Slug: `git42-wave251-landing-1212` · Date: 2026-12-13 · Seat: git42 ·
This row: t_261213023642a74a90 (fill22, filing decoded 2026-12-13T02:36:42Z) ·
Audited row: t_2612130152146991d6 (fill21 actor row; landed payload
`studies/git42-wave247-landing-1212.md`; hub done 2026-12-13T02:29:07Z)

FILES: studies/git42-wave251-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (seen at this row's first `git status` on 2026-12-13, before
any edit by this row). It is neither this row's work nor staged by it, as in
`studies/git42-wave247-landing-1212.md:10-13`.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git42-wave251-landing-1212.md` was absent at this row's first look
on 2026-12-13 (`git log --all --oneline -- studies/git42-wave251-landing-1212.md`
= 0 lines; file not on disk), so no other row landed this slug first. No
stand-down.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit git42's just-landed row t_2612130152146991d6 from the
  cycle251 sweep (hub done 2026-12-13T02:29:07Z, SEEN+READY 2026-12-13T02:10:16Z):
  verify the note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN
  pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try vs FIX-rounds, then >=5 dated sources and a ranked
  conclusion (first = do first). This audited row is the *actor* row of the
  wave247 study, so the pooling trap from that cut must be re-checked one
  level up: its filing is 2026-12-13T01:52:14Z, not the 2026-12-13T00:49:56Z
  filing of the row wave247 audited.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/NIC), evidence-table
  shape and cohort table come from the same-seat
  `studies/git42-wave247-landing-1212.md` (2026-12-13) — which is this audited
  row's own payload — updated with this cycle's git-measured cohort: all 22
  wave251 squashes are clone-reachable by row-id grep, so committer times are
  tier M this cycle, not brief-only. The gap only this file fills: git42 held
  the *earliest* READY of the 19 ready-known seats and the *longest*
  READY->done wait (1131 s), yet flipped first — order, not age, explains the
  wait.
- **DATA:** Measured 2026-12-13 in this worktree: landing squash
  `13540f5ca3d57b7281aeaad4e026061a8596b742` (committer
  2026-12-13T02:25:34Z, parent `5134f49200b3c7dba49794e5ae25cb9c43a658cf`, tree
  `2452af75fd8034318f0f4ae56e9e0df485a3838c`, 1 file +256); blob
  `7495edb5b05871b187a9d34456e37a00537c28f7` equals HEAD's blob for the payload
  path; squash is an ancestor of HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`;
  exactly 1 commit in `--all` names the audited row. Brief-stated (tier B):
  git42 SEEN+READY 2026-12-13T02:10:16Z (no sha quoted), done
  2026-12-13T02:29:07Z; wave251 span 02:29:07Z-02:29:52Z over 22 seats; leader
  probes 02:30:39Z + 02:33:20Z OPEN=0 each; scoped landed >=1125 (cycle251).
  Row-id decodes (tier D): audited filing 2026-12-13T01:52:14Z; this row
  filing 2026-12-13T02:36:42Z. No board DB in clone (`.gitignore:8`).
- **PLAN:** (1) stand-down + brief CHECK red before write; (2) replay the
  squash (identity, ancestor, blob equality, single-commit negative);
  (3) recover all 22 cohort squashes by row-id grep and grade committer times
  M; (4) compute every leg with stdlib `datetime`, actor/subject clocks kept
  apart; (5) test READY-order vs done-order monotonicity on the 19
  ready-known seats; (6) ranked conclusion, dated sources, checks re-measured
  after writing via the checker sub-agent.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave251-landing-1212.md`
  >= 5); freshness passes (`tools/study_freshness_check.py`); `git status`
  shows only this studies file added (harness `opencode.json` aside, unstaged);
  `python3 -m pytest -q` passes. `tools/test_study_door.py` named by the kit
  preamble does not exist in this clone (measured 2026-12-13: `ls` fails), so
  this embedded note is the FIRST-GO record, as in the landed carriers.

## Question

The fill22 allocation lists git42's audited row as t_2612130152146991d6, done
2026-12-13T02:29:07Z with SEEN+READY 2026-12-13T02:10:16Z — the first flip of
22 seats swept between 02:29:07Z and 02:29:52Z, after which probes at
02:30:39Z and 02:33:20Z read OPEN=0 identically. That row is the actor row of
the wave247 study (`studies/git42-wave247-landing-1212.md:3-6`), whose own
audited row was t_261213004956b676e5. So: what did this row's READY wait cost,
was the wait FIFO or favour, was it first-try or a FIX round, and what does a
22-seat 45-second sweep prove about waits?

Freeze times, stated once, never pooled:

- Wave247-audited row filing: 2026-12-13T00:49:56Z (D); its SEEN+READY
  2026-12-13T01:27:10Z (B); its done 2026-12-13T01:44:39Z (B)
- This audited row filing: 2026-12-13T01:52:14Z (D, row-id digits)
- This audited row SEEN+READY: 2026-12-13T02:10:16Z (B, no sha quoted)
- Landing squash `13540f5`: committer 2026-12-13T02:25:34Z (M)
- This audited row hub done: 2026-12-13T02:29:07Z (B)
- Wave251 span: 2026-12-13T02:29:07Z to 02:29:52Z, 22 seats (B)
- Leader probes: 2026-12-13T02:30:39Z and 02:33:20Z, OPEN=0 each (B)
- This fill22 row filing: 2026-12-13T02:36:42Z (D)
- This study measured 2026-12-13 from 03:03:18Z at HEAD `fead2d0` (M)

## Evidence boundary

- **M (measured in git/code 2026-12-13):** squash sha/parent/tree/committer
  time/stat, blob equality, ancestry, commit-name counts, all 22 cohort
  squash committer times recovered by row-id grep, lag arithmetic.
- **B (brief/hub-stated 2026-12-13):** SEEN+READY seconds, `done_at` seconds,
  wave span and seat count, both probes, scoped landed >=1125.
- **D (decoded/derived):** filing instants from row-id digits (YYMMDDHHMMSS
  UTC); all lags, shares, ranks and inversion counts computed with stdlib
  `datetime`.
- **NIC (not in clone):** claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds
  and authors, the SEEN pytest tail, any FIX note, the hub LANDED note text,
  and the READY sha (none quoted in the allocation). Bounded, never pointed.

## Evidence table — audited row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row `t_2612130152146991d6` decodes to 2026-12-13T01:52:14Z | 2026-12-13T01:52:14Z | D | Row existed at that instant | When git42 claimed it |
| 2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE legs | seconds not in clone, none quoted | NIC (forms M, `burst/supervisor.py:537-538`) | Nothing alone in clone | Brief-mirror lag for this row |
| 3 | SEEN note (`SEEN: pytest on the branch: <tail>`) | with READY 2026-12-13T02:10:16Z; tail not in clone | B (form M, `superleader/land_gate.py:50-51`) | A checker saw green pytest before READY (supervisor writes SEEN only on `trc == 0`) | The pytest pass count on that head |
| 4 | READY note (`READY <branch> <sha>`) | 2026-12-13T02:10:16Z; sha not quoted in allocation | B (form M, `land_gate.py:45-47`) | READY->squash 918 s, READY->done 1131 s (D on B); earliest READY of 19 ready-known seats | By whom; the sha's blob |
| 5 | FIX round after READY | not in clone; exactly 1 commit in `--all` names this row | NIC, bounded negative (gate blocks land on FIX-after-READY, `land_gate.py:134-137`) | Landed with no recorded FIX | A per-row FIX count; affirmative first-try |
| 6 | Landed squash `13540f5ca3d5` | committer 2026-12-13T02:25:34Z, parent `5134f492`, tree `2452af75`, 1 file +256 (`studies/git42-wave247-landing-1212.md`) | M | Squash identity in clone; message names git42 + audited row `[fill21]`; earliest committer of the 22 | Identity vs the READY head (sha NIC, leg 4) |
| 7 | Hub LANDED flip (`done_at`) | 2026-12-13T02:29:07Z; first of 22, derived rank 1 of 22 | B | Wave251 position; squash->done 213 s (D on M+B) | Git identity; note author |
| 8 | Payload persistence | `13540f5` ancestor of HEAD `fead2d0`; blob `7495edb5` at squash == blob at HEAD | M | The wave247 study reached the fleet repo byte-stable | Correctness of its content (audited in wave247) |
| 9 | Actor/subject clock separation | wave247-audited READY 2026-12-13T01:27:10Z/done 01:44:39Z (`studies/git42-wave247-landing-1212.md:74-76`) vs this row READY 02:10:16Z/done 02:29:07Z | B+M | Two cycles, one row id in two roles; joining on the earlier READY would fake a 2586 s READY delta (see Findings) | — |
| 10 | Post-land probes + refill | probes 02:30:39Z + 02:33:20Z OPEN=0; this row filed 02:36:42Z | B+D | Seat zeroed at +92 s, still zero at +253 s; refill filed +455 s after done, +202 s after probe 2 | Leader intent |

## Derived intervals (stdlib `datetime`; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of filing->done |
|---|---|---|---:|
| filing -> SEEN+READY | 01:52:14Z -> 02:10:16Z | **1082** | 48.9% |
| READY -> landed squash | 02:10:16Z -> 02:25:34Z | **918** | 41.5% |
| squash -> hub done | 02:25:34Z -> 02:29:07Z | **213** | 9.6% |
| READY -> LANDED (brief clock) | 02:10:16Z -> 02:29:07Z | **1131** | 51.1% |
| filing -> done (total) | 01:52:14Z -> 02:29:07Z | **2213** | 100% |
| done -> probe 1 / probe 2 | 02:29:07Z -> 02:30:39Z / 02:33:20Z | **92 / 253** | — |
| probe 2 -> this row filed | 02:33:20Z -> 02:36:42Z | **202** | — |

## Cohort — wave251 sweep (22 seats, hub span 45 s; squash span 86 s)

| Seat | Row | SEEN+READY (B) | Squash committer (M) | Hub done (B) | READY->done (s) |
|---|---|---|---|---|---:|
| git42 | t_2612130152146991d6 | 2026-12-13T02:10:16Z | 2026-12-13T02:25:34Z (`13540f5`) | 2026-12-13T02:29:07Z | 1131 |
| git49 | t_2612130152164b9cb9 | 2026-12-13T02:10:25Z | 2026-12-13T02:25:42Z (`fce19d0`) | 2026-12-13T02:29:09Z | 1124 |
| git23 | t_261213015205048f74 | 2026-12-13T02:10:46Z | 2026-12-13T02:25:53Z (`41a098b`) | 2026-12-13T02:29:11Z | 1105 |
| git24 | t_2612130152060a681e | 2026-12-13T02:10:55Z | 2026-12-13T02:26:01Z (`f31ebdc`) | 2026-12-13T02:29:14Z | 1099 |
| git21 | t_261213013645f3ea8f | 2026-12-13T02:11:51Z | 2026-12-13T02:26:07Z (`391268f`) | 2026-12-13T02:29:16Z | 1045 |
| git22 | t_26121301520399a330 | 2026-12-13T02:12:16Z | 2026-12-13T02:26:19Z (`f50927d`) | 2026-12-13T02:29:18Z | 1022 |
| git30 | t_261213015210923074 | 2026-12-13T02:12:16Z | 2026-12-13T02:26:22Z (`c3e952e`) | 2026-12-13T02:29:20Z | 1024 |
| git26 | t_261213015208be0670 | 2026-12-13T02:13:09Z | 2026-12-13T02:26:29Z (`aabe60d`) | 2026-12-13T02:29:27Z | 978 |
| git16 | t_26121301515606cbfc | 2026-12-13T02:13:58Z | 2026-12-13T02:26:31Z (`4b4c063`) | 2026-12-13T02:29:29Z | 931 |
| git12 | t_2612130151503aa8ea | 2026-12-13T02:14:03Z | 2026-12-13T02:26:34Z (`8e5d3f8`) | 2026-12-13T02:29:31Z | 928 |
| git15 | t_26121301515569d7c1 | 2026-12-13T02:14:10Z | 2026-12-13T02:26:36Z (`593f961`) | 2026-12-13T02:29:33Z | 923 |
| git20 | t_26121301520178c0f5 | 2026-12-13T02:14:33Z | 2026-12-13T02:26:40Z (`f547624`) | 2026-12-13T02:29:35Z | 902 |
| git14 | t_2612130151534ebb4f | 2026-12-13T02:16:01Z | 2026-12-13T02:26:43Z (`73a16af`) | 2026-12-13T02:29:37Z | 816 |
| git17 | t_26121301515821bb65 | 2026-12-13T02:16:44Z | 2026-12-13T02:26:45Z (`2c82c76`) | 2026-12-13T02:29:39Z | 775 |
| git19 | t_26121301520055bc3e | 2026-12-13T02:16:47Z | 2026-12-13T02:26:48Z (`8f35816`) | 2026-12-13T02:29:42Z | 775 |
| git11 | t_261213015148afed05 | 2026-12-13T02:17:12Z | 2026-12-13T02:26:50Z (`9b32b85`) | 2026-12-13T02:29:44Z | 752 |
| git13 | t_261213015152640e84 | 2026-12-13T02:17:15Z | 2026-12-13T02:26:52Z (`20f07ba`) | 2026-12-13T02:29:46Z | 751 |
| git29 | t_261213021028b2a450 | 2026-12-13T02:23:14Z | 2026-12-13T02:26:57Z (`55b3ee0`) | 2026-12-13T02:29:50Z | 396 |
| git50 | t_2612130210553c04f3 | 2026-12-13T02:25:04Z | 2026-12-13T02:27:00Z (`50e7c3a`) | 2026-12-13T02:29:52Z | 288 |
| git18 | t_26121302010015c850 | not quoted | 2026-12-13T02:26:24Z (`a8822c4`) | 2026-12-13T02:29:22Z | — |
| git28 | t_261213020106435711 | not quoted | 2026-12-13T02:26:26Z (`2c1ba68`) | 2026-12-13T02:29:24Z | — |
| git5 | t_261213021606e5c389 | not quoted | 2026-12-13T02:26:54Z (`4b5d5ae`) | 2026-12-13T02:29:48Z | — |

READY->done order is perfectly monotone in READY order on the 19 ready-known
seats: 0 inversions in 171 pairs (D on B), git42 first on every clock
(earliest READY, earliest squash committer, earliest done) and git50 last on
every clock. Median READY->done 928 s; range 288 s (git50) to 1131 s (git42);
the 888 s spread in READY seconds (02:10:16Z-02:25:04Z) collapses to a 45 s
hub-done span. Wave251 cleared 22 flips in 45 s on the hub clock (29.3
lands/min, D on B) and 22 squash commits in 86 s on the git clock (15.3/min,
M) — faster on both clocks than wave247's 21-in-61 s hub span
(2026-12-13, `studies/git42-wave247-landing-1212.md:130-131`). No
`burst_lander` implementation exists in this clone, so sweep internals stay
NIC; the pass shape is the evidence (`superleader/landing_process.py`
one-pass processing).

## Findings

1. **Landed squash verified** — `13540f5`, committer 2026-12-13T02:25:34Z,
   parent `5134f492`, tree `2452af75`, one file +256, message names git42 +
   audited row `[fill21]`. Ancestor of HEAD `fead2d0`, payload blob
   `7495edb5` identical at squash and HEAD: landed content persisted (M).
2. **Time decomposition flipped vs the prior cycle** — filing->done 2213 s =
   filing->READY 1082 s (48.9%) + READY->squash 918 s (41.5%) + squash->done
   213 s (9.6%). In wave247 the same seat's audited row was 68.0% pre-READY
   (`studies/git42-wave247-landing-1212.md:142-145`); this cycle the seat-side
   build halved (2234 s -> 1082 s, D on B+M) and the wave wait became the
   majority leg. Total filing->done fell 3283 s -> 2213 s.
3. **FIFO, not favour** — git42's 1131 s READY wait is the longest of the 19
   ready-known seats precisely because its READY was earliest; done order
   preserves READY order with 0 inversions in 171 pairs (D on B), and git42
   is also the earliest squash committer (M). A long READY wait inside a
   pending sweep is queue position, not neglect.
4. **First-try vs FIX-rounds** — bounded negative: exactly one commit names
   this row, and the gate refuses a land when a FIX follows READY
   (`superleader/land_gate.py:134-137`). "Landed without a recorded FIX" is
   the strongest clone-reachable claim; "first try" stays NIC.
5. **READY wait under the look threshold** — READY->done 1131 s, well under
   the 30-minute READY-age "look, not alarm" line
   (`studies/ready-to-landed-latency-1210.md`, 2026-12-10). The wait ended
   because the wave ran at 02:29Z, not because this row was serviced early.
6. **One row id, two roles, one level up — the pooling trap persists.** The
   wave247 study names this id as its actor (this row) and
   t_261213004956b676e5 as subject. Joining this cycle on the wave247 READY
   2026-12-13T01:27:10Z would fake a 2586 s READY delta and a 3717 s
   READY->done wait (01:27:10Z -> 02:29:07Z, D). Role (actor/subject) is part
   of the key, again.
7. **Probe->refill cadence held under a 22-seat sweep** — done->probe1 92 s,
   probes identical OPEN=0 161 s apart, probe2->refill filing 202 s,
   done->refill 455 s (B+D; 455 s matches wave247's 455 s exactly, D). The
   zeroed seat was re-rowed in under 8 minutes even while 21 sibling seats
   flipped around it.

## Ranked conclusion (first = do first)

1. **Judge READY waits by queue position, not age alone** — READY order =
   done order (0/171 inversions, 2026-12-13) and the earliest READY waited
   longest (1131 s) yet landed first. Under the 30-minute look threshold
   (2026-12-10) the correct action is confirm-no-FIX-then-wait; a long wait
   with no inversions ahead of it is the sweep working as designed.
2. **Put role+clock on every landing-audit row before pooling anything** —
   actor vs subject, B vs M vs D, per leg. This cycle the same id
   legitimately carries READY seconds 2586 s apart in two roles
   (2026-12-13, legs 4 and 9); one role label deletes a whole class of fake
   latencies at zero cost.
3. **Measure lander speed on the git clock, not the hub clock** — squashes
   spanned 86 s (15.3/min, M) while hub flips spanned 45 s (29.3/min, B):
   the hub `done_at` batch compresses the pass. Sizing lander capacity from
   `done_at` alone overstates throughput by ~1.9x this cycle (D).
4. **Measure filing->READY for seat improvement, not squash->done** — the
   seat-side leg fell 2234 s -> 1082 s between this seat's last two cycles
   (2026-12-13, D on B+M) while the wave wait grew to 51.1% of filing->done.
   Chasing lander-tail latency now moves single-digit percent; seat-side
   legs and sweep cadence move the rest.
5. **Keep the probe->refill loop tight and measured** — 92 s to first probe,
   202 s probe->filing, 455 s done->refill on 2026-12-13. The probe pairs
   (identical OPEN=0) are what prove a zero is real; a growing
   probe->filing leg is the queue alarm, even when landings look fast.
6. **Cap FIX verdicts at the bounded negative from clone evidence** — one
   commit names the row and the gate blocks FIX-after-READY, so quote
   "landed without a recorded FIX", never "first try", until hub notes are
   in reach (S07 form: a check that can fail, not a sentence).

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | This row's fill22 brief allocation: git42 audited row done 02:29:07Z, SEEN+READY 02:10:16Z `[fill21]`; wave span 02:29:07Z-02:29:52Z, 22 seats; probes 02:30:39Z/02:33:20Z OPEN=0; scoped landed >=1125 cycle251 | 2026-12-13 | data (0d), legs 3-4, 7, 10 |
| S2 | Landing squash `13540f5ca3d57b7281aeaad4e026061a8596b742` (git show/stat/blob/ancestor/single-commit grep this clone) | 2026-12-13 | tool/git (0d), legs 5-8 |
| S3 | `studies/git42-wave247-landing-1212.md` — audited payload; actor/subject roles at :3-6, clocks at :69-80, decomposition at :142-145 | 2026-12-13 | tool (0d), leg 9, Findings 2, 6 |
| S4 | Cohort squashes by row-id grep this clone (22 commits, committer 2026-12-13T02:25:34Z-02:27:00Z; table above) | 2026-12-13 | tool/git (0d), cohort, Finding 3 |
| S5 | `studies/git42-wave242-landing-1212.md` — subject payload of the wave247 audit; role chain one level deeper | 2026-12-13 | tool (0d), leg 9 chain |
| S6 | `studies/ready-to-landed-latency-1210.md` — waves end READY waits; 30-min age = look not alarm | 2026-12-10 | tool (3d), Finding 5 |
| S7 | `studies/done-taxonomy-1210.md` — `LANDED.sha != READY.sha` normal on squash path; join on row id | 2026-12-11 | tool (2d), leg 6 reading |
| S8 | `superleader/land_gate.py` (newest READY decides; SEEN before it; no FIX after) | 2026-12-09 | tool (4d), legs 3-5 |
| S9 | `burst/supervisor.py:537-538` — SEEN posted only on `trc == 0`, immediately before READY | 2026-12-12 | tool (1d), leg 3 |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds) | 2026-12-10 | tool (3d), source classing |

Dated tally: S1-S10 = 10 dated sources, all within 60 days of 2026-12-13
(oldest 2026-12-09). Stdlib `datetime` leg arithmetic is proven math, named
and excluded from the tally per the brief.

## Risks

- Hub seconds are tier B: if the brief misstates a READY or done second,
  derived lags and the inversion count shift with it.
- Filing instants are decoded D: encoding validated for this row-id family,
  not re-proven for these exact ids.
- Claim/SEEN-tail/FIX seconds and the READY sha are NIC: first-try stays a
  bounded negative; a hub note export could close those legs.
- Wave-rate figures (29.3 hub lands/min, 15.3 squash commits/min) rest on
  this sweep's 22 seats; do not generalise them to other waves or providers.
- The actor/subject separation relies on the wave247 study's own role labels
  (S3), cross-checked against both squashes in git (S2, S4).

## FILES

One file: `studies/git42-wave251-landing-1212.md` (new, this study only).

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave251-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git42-wave251-landing-1212.md` must exit 0; `git status --porcelain`
shows only this studies file added (plus the pre-existing unstaged harness
`opencode.json`); `python3 -m pytest -q` passes.

## CHECK output (checker sub-agent run, 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave251-landing-1212.md
80

$ python3 tools/study_freshness_check.py studies/git42-wave251-landing-1212.md
studies/git42-wave251-landing-1212.md: dated=13 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --oneline --grep=t_2612130152146991d6
13540f5 SL-GOAL study git42-wave247-landing-1212 [fill21] (burst agent git42, row t_2612130152146991d6)
# exactly one commit names the audited row; blob 7495edb5 at 13540f5 == blob at HEAD; ancestor-ok

$ git status --porcelain
 M opencode.json
?? studies/git42-wave251-landing-1212.md

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 120.60s
# exit 0
```

## READY

READY: branch `burst/t_261213023642a74a90`; the sha of the commit landing
this file goes on the row note (supervisor pushes). One new file:
`studies/git42-wave251-landing-1212.md`. Audited landed sha
`13540f5ca3d57b7281aeaad4e026061a8596b742` (git-measured, ancestor of HEAD,
blob-equal). CHECK output above.
