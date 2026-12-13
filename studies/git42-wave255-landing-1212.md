# Wave-255 landing at 03:32:26Z: git42 SL-GOAL study — median seat, FIFO holds once the invalid READY is excluded

Slug: `git42-wave255-landing-1212` · Date: 2026-12-13 · Seat: git42 ·
This row: t_2612130342378236ee (fill23, filing decoded 2026-12-13T03:42:37Z) ·
Audited row: t_261213023642a74a90 (fill22 actor row; landed payload
`studies/git42-wave251-landing-1212.md`; hub done 2026-12-13T03:32:26Z,
SEEN+READY 2026-12-13T03:11:57Z)

FILES: studies/git42-wave255-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (seen at this row's first `git status` on 2026-12-13, before
any edit by this row). It is neither this row's work nor staged by it, as in
`studies/git42-wave251-landing-1212.md:10-13`.

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git42-wave255-landing-1212.md` was absent at this row's first look
on 2026-12-13 (`git log --all --oneline -- studies/git42-wave255-landing-1212.md`
= 0 lines; file not on disk; brief CHECK grep exit 2), so no other row
landed this slug first. No stand-down.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit git42's just-landed row t_261213023642a74a90 from the
  cycle255 sweep (hub done 2026-12-13T03:32:26Z, SEEN+READY
  2026-12-13T03:11:57Z): verify the note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds,
  then >=5 dated sources and a ranked conclusion (first = do first).
  This audited row was the *actor* row of the wave251 study and is the
  *subject* here, so actor/subject clocks must again be kept apart —
  and git32's cohort READY second must be validated against its filing
  before any cohort statistic uses it.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/NIC),
  evidence-table shape and cohort method come from the same-seat
  `studies/git42-wave251-landing-1212.md` (2026-12-13), updated with
  this cycle's git-measured cohort: all 23 wave255 squashes are
  clone-reachable by row-id grep, so committer times are tier M.
  The gaps only this file fills: git42 sat mid-queue (rank 10 on
  squash and done, 9th valid READY), its filing->READY leg roughly doubled
  vs its prior cycle while READY->squash barely moved, and one
  cohort READY second (git32) is provably invalid for its row.
- **DATA:** Measured 2026-12-13 in this worktree: landing squash
  `18d0a955b37ee1ff1aee7124ae6440e3a7fe534f` (committer
  2026-12-13T03:27:52Z, parent `e54b0c1272854bf6f1b98997171029d1c2601496`,
  tree `3abbc68ea5e3bd3b3d7923a4010dfd4a3ef564d7`, 1 file +314); blob
  `787e87c788de016c5d1d707e730295c766e474c8` equals HEAD's blob for
  the payload path; squash is an ancestor of HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de`; exactly 1 commit in
  `--all` names the audited row. Brief-stated (tier B): git42
  SEEN+READY 2026-12-13T03:11:57Z (no sha quoted), done
  2026-12-13T03:32:26Z; wave255 burst_lander sweep
  2026-12-13T03:31:45Z-03:33:11Z over 23 seats; leader probes
  2026-12-13T03:36:21Z + 03:39:10Z OPEN=0 each; scoped landed >=1167
  (cycle255). Row-id decodes (tier D): audited filing
  2026-12-13T02:36:42Z; this row filing 2026-12-13T03:42:37Z. No
  board DB in clone (`.gitignore` covers `.superleader/`).
- **PLAN:** (1) stand-down + brief CHECK red before write; (2) replay
  the squash (identity, ancestor, blob equality, single-commit
  negative); (3) recover all 23 cohort squashes by row-id grep and
  grade committer times M; (4) validate every cohort READY second
  against its row filing and exclude invalid seconds by name;
  (5) compute every leg with stdlib `datetime`, actor/subject clocks
  kept apart; (6) test READY-order vs done-order monotonicity on the
  valid ready-known seats; (7) ranked conclusion, dated sources,
  checks re-measured after writing via the checker sub-agent.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave255-landing-1212.md`
  >= 5); freshness passes (`tools/study_freshness_check.py`); `git
  status` shows only this studies file added (harness `opencode.json`
  aside, unstaged); `python3 -m pytest -q` passes. `tools/test_study_door.py`
  named by the kit preamble does not exist in this clone (as measured
  in `studies/git42-wave251-landing-1212.md:65-67`), so this embedded
  note is the FIRST-GO record, as in the landed carriers.

## Question

The fill23 allocation lists git42's audited row as t_261213023642a74a90,
done 2026-12-13T03:32:26Z with SEEN+READY 2026-12-13T03:11:57Z — one of
23 seats swept by burst_lander between 03:31:45Z and 03:33:11Z
(2026-12-13), after which leader probes at 03:36:21Z and 03:39:10Z
read OPEN=0 identically. That row is the actor row of the wave251 study
(`studies/git42-wave251-landing-1212.md:3-6`), whose own audited row
was t_2612130152146991d6. So: what did this row's READY wait cost, was
the wait FIFO or favour, was it first-try or a FIX round, is every
cohort READY second valid for its row, and what does a 23-seat sweep
prove about waits?

Freeze times, stated once, never pooled:

- Wave251-audited row filing: 2026-12-13T01:52:14Z (D) — not this row
- Wave251-audited row READY/done: 2026-12-13T02:10:16Z / 02:29:07Z (B)
- This audited row filing: 2026-12-13T02:36:42Z (D, row-id digits)
- This audited row SEEN+READY: 2026-12-13T03:11:57Z (B, no sha quoted)
- Landing squash `18d0a95`: committer 2026-12-13T03:27:52Z (M)
- This audited row hub done: 2026-12-13T03:32:26Z (B)
- Wave255 sweep window: 2026-12-13T03:31:45Z to 03:33:11Z, 23 seats (B);
  allocated rows' hub seconds span 03:31:45Z-03:33:04Z (B)
- Leader probes: 2026-12-13T03:36:21Z and 03:39:10Z, OPEN=0 each (B)
- This fill23 row filing: 2026-12-13T03:42:37Z (D)
- This study measured 2026-12-13 from 03:48:50Z at HEAD `d55de4e` (M)

## Evidence boundary

- **M (measured in git/code 2026-12-13):** squash sha/parent/tree/
  committer time/stat, blob equality, ancestry, commit-name counts,
  all 23 cohort squash committer times recovered by row-id grep,
  lag arithmetic.
- **B (brief/hub-stated 2026-12-13):** SEEN+READY seconds, `done_at`
  seconds, wave window and seat count, both probes, scoped landed
  >=1167.
- **D (decoded/derived):** filing instants from row-id digits
  (YYMMDDHHMMSS UTC); all lags, shares, ranks and inversion counts
  computed with stdlib `datetime`.
- **NIC (not in clone):** claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE
  seconds and authors, the SEEN pytest tail, any FIX note, the hub
  LANDED note text, and the READY sha (none quoted in the allocation
  for this row). Bounded, never pointed.

## Evidence table — audited row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row `t_261213023642a74a90` decodes to 2026-12-13T02:36:42Z | 2026-12-13T02:36:42Z | D | Row existed at that instant | When git42 claimed it |
| 2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE legs | seconds not in clone, none quoted | NIC (forms M, `burst/supervisor.py` SEEN/READY push path) | Nothing alone in clone | Brief-mirror lag for this row |
| 3 | SEEN note (`SEEN: pytest on the branch: <tail>`) | with READY 2026-12-13T03:11:57Z; tail not in clone | B (form M, `superleader/land_gate.py:50-51`) | A checker saw green pytest before READY (supervisor writes SEEN only on `trc == 0`) | The pytest pass count on that head |
| 4 | READY note (`READY <branch> <sha>`) | 2026-12-13T03:11:57Z; sha not quoted in allocation | B (form M, `land_gate.py:45-47`) | READY->squash 955 s, READY->done 1229 s (D on B); rank 10 of 22 ready-stated seats, 9 of 21 valid | By whom; the sha's blob |
| 5 | FIX round after READY | not in clone; exactly 1 commit in `--all` names this row | NIC, bounded negative (gate blocks land on FIX-after-READY, `land_gate.py:134-137`) | Landed with no recorded FIX | A per-row FIX count; affirmative first-try |
| 6 | Landed squash `18d0a955b37e` | committer 2026-12-13T03:27:52Z, parent `e54b0c12`, tree `3abbc68e`, 1 file +314 (`studies/git42-wave251-landing-1212.md`) | M | Squash identity in clone; message names git42 + audited row `[fill22]`; rank 10 of 23 squashes | Identity vs the READY head (sha NIC, leg 4) |
| 7 | Hub LANDED flip (`done_at`) | 2026-12-13T03:32:26Z; rank 10 of 23 allocated rows | B | Wave255 position; squash->done 274 s (D on M+B) | Git identity; note author |
| 8 | Payload persistence | `18d0a95` ancestor of HEAD `d55de4e`; blob `787e87c7` at squash == blob at HEAD | M | The wave251 study reached the fleet repo byte-stable | Correctness of its content (audited in wave251) |
| 9 | Actor/subject clock separation | wave251-audited READY 2026-12-13T02:10:16Z/done 02:29:07Z vs this row READY 03:11:57Z/done 03:32:26Z | B+M | Two cycles, one row id in two roles; pooling the earlier READY would fake a 3701 s delta (see Findings) | — |
| 10 | Post-land probes + refill | probes 03:36:21Z + 03:39:10Z OPEN=0; this row filed 03:42:37Z | B+D | Seat zeroed at +235 s, still zero at +404 s; refill filed +611 s after done | Leader intent |

## Derived intervals (stdlib `datetime`; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of filing->done |
|---|---|---|---:|
| filing -> SEEN+READY | 02:36:42Z -> 03:11:57Z | **2115** | 63.2% |
| READY -> landed squash | 03:11:57Z -> 03:27:52Z | **955** | 28.6% |
| squash -> hub done | 03:27:52Z -> 03:32:26Z | **274** | 8.2% |
| READY -> LANDED (brief clock) | 03:11:57Z -> 03:32:26Z | **1229** | 36.8% |
| filing -> done (total) | 02:36:42Z -> 03:32:26Z | **3344** | 100% |
| done -> probe 1 / probe 2 | 03:32:26Z -> 03:36:21Z / 03:39:10Z | **235 / 404** | — |
| probe 2 -> this row filed | 03:39:10Z -> 03:42:37Z | **207** | — |

Prior cycle, same seat as subject (wave251, B+M): filing->READY
1082 s, READY->squash 918 s, squash->done 213 s, READY->done 1131 s,
filing->done 2213 s. Deltas this cycle: +1033 s, +37 s, +61 s,
+98 s, +1131 s respectively (D).

## Cohort — wave255 sweep (23 allocated seats; squash span 216 s)

Rows sorted by hub done (B). Squash committer (M) is UTC converted
from git's `-05:00` stamps. † git32's READY second is invalid for
its row (see Findings 4) and is excluded from every READY statistic.

| Seat | Row | SEEN+READY (B) | Squash committer (M) | Hub done (B) | READY->done (s) |
|---|---|---|---|---|---:|
| git17 | t_26121302362283bc2d | 2026-12-13T03:10:24Z | 2026-12-13T03:25:37Z (`3eb76d1`) | 2026-12-13T03:31:45Z | 1281 |
| git10 | t_2612130151474f1cc0 | 2026-12-13T03:10:44Z | 2026-12-13T03:25:54Z (`edb311b`) | 2026-12-13T03:31:48Z | 1264 |
| git50 | t_261213023645615af2 | 2026-12-13T03:10:49Z | 2026-12-13T03:26:03Z (`637148c`) | 2026-12-13T03:31:51Z | 1262 |
| git47 | t_261213025252467e73 | 2026-12-13T03:11:07Z | 2026-12-13T03:26:34Z (`60cdbf8`) | 2026-12-13T03:31:55Z | 1248 |
| git33 | t_2612130224126ac4c5 | 2026-12-13T03:11:22Z | 2026-12-13T03:26:59Z (`96ff4f9`) | 2026-12-13T03:31:59Z | 1237 |
| git45 | t_26121302524961211b | 2026-12-13T03:11:33Z | 2026-12-13T03:27:23Z (`9d92690`) | 2026-12-13T03:32:09Z | 1236 |
| git35 | t_261213022413839ccb | 2026-12-13T03:11:37Z | 2026-12-13T03:27:33Z (`6d68496`) | 2026-12-13T03:32:12Z | 1235 |
| git12 | t_261213023614e7ef3e | 2026-12-13T03:11:39Z | 2026-12-13T03:27:39Z (`2a6e468`) | 2026-12-13T03:32:16Z | 1237 |
| git32 | t_2612130252325b7b8f | 2026-12-13T02:27:17Z † | 2026-12-13T03:27:45Z (`e54b0c1`) | 2026-12-13T03:32:24Z | — † |
| git42 | t_261213023642a74a90 | 2026-12-13T03:11:57Z | 2026-12-13T03:27:52Z (`18d0a95`) | 2026-12-13T03:32:26Z | 1229 |
| git19 | t_2612130236266b5924 | 2026-12-13T03:12:10Z | 2026-12-13T03:27:57Z (`8886378`) | 2026-12-13T03:32:29Z | 1219 |
| git29 | t_261213023639c72a1a | 2026-12-13T03:12:17Z | 2026-12-13T03:28:03Z (`38e8a5b`) | 2026-12-13T03:32:31Z | 1214 |
| git13 | t_261213023616f1752f | 2026-12-13T03:12:21Z | 2026-12-13T03:28:07Z (`22c681c`) | 2026-12-13T03:32:33Z | 1212 |
| git20 | t_2612130236270402dd | 2026-12-13T03:12:26Z | 2026-12-13T03:28:11Z (`0dcf97b`) | 2026-12-13T03:32:35Z | 1209 |
| git16 | t_2612130236216edeba | 2026-12-13T03:12:29Z | 2026-12-13T03:28:15Z (`ee25ab8`) | 2026-12-13T03:32:38Z | 1209 |
| git40 | t_2612130252416a2ccb | 2026-12-13T03:12:30Z | 2026-12-13T03:28:17Z (`087ed4d`) | 2026-12-13T03:32:40Z | 1210 |
| git9 | t_261213015145173538 | 2026-12-13T03:12:32Z | 2026-12-13T03:28:24Z (`aeb8f92`) | 2026-12-13T03:32:43Z | 1211 |
| git6 | t_261213021025507b66 | not quoted | 2026-12-13T03:28:35Z (`33bf11e`) | 2026-12-13T03:32:48Z | — |
| git27 | t_2612130224106a01d5 | 2026-12-13T03:12:36Z | 2026-12-13T03:28:39Z (`121bf44`) | 2026-12-13T03:32:51Z | 1215 |
| git38 | t_261213025238934b96 | 2026-12-13T03:12:37Z | 2026-12-13T03:28:50Z (`d006acb`) | 2026-12-13T03:32:56Z | 1219 |
| git15 | t_261213023619b25dba | 2026-12-13T03:12:41Z | 2026-12-13T03:28:57Z (`ca592ce`) | 2026-12-13T03:32:59Z | 1218 |
| git14 | t_261213023618b28966 | 2026-12-13T03:12:42Z | 2026-12-13T03:29:07Z (`8cbbe92`) | 2026-12-13T03:33:02Z | 1220 |
| git46 | t_261213025250de4eea | 2026-12-13T03:12:49Z | 2026-12-13T03:29:13Z (`d3a85a9`) | 2026-12-13T03:33:04Z | 1215 |

On the 21 valid ready-known seats (git6 unquoted, git32 invalid):
READY->done order is perfectly monotone in READY order — 0
inversions in 210 pairs (D on B); also 0 READY->squash inversions
in 210 pairs and 0 squash->done inversions in 253 pairs over all
23 seats (M+B). Median READY->done 1219 s; range 1209 s (git16,
git20) to 1281 s (git17) — a 72 s spread on READY seconds spanning
145 s (03:10:24Z-03:12:49Z). git42 is rank 10 on every clock
(READY 10/22 stated, 9/21 valid; squash 10/23; done 10/23).
Wave255 cleared 23 squashes in 216 s on the git clock (6.4/min, M)
and 23 allocated hub flips in 79 s (17.5/min, B; 86 s to the
brief's 03:33:11Z window end). No `burst_lander` implementation
exists in this clone, so sweep internals stay NIC; the pass shape
is the evidence.

## Findings

1. **Landed squash verified** — `18d0a955`, committer
   2026-12-13T03:27:52Z, parent `e54b0c12`, tree `3abbc68e`, one
   file +314, message names git42 + audited row `[fill22]`.
   Ancestor of HEAD `d55de4e`, payload blob `787e87c7` identical
   at squash and HEAD: landed content persisted (M).
2. **The seat-side leg, not the wave wait, grew** — filing->done
   3344 s = filing->READY 2115 s (63.2%) + READY->squash 955 s
   (28.6%) + squash->done 274 s (8.2%). Vs this seat's prior cycle
   (wave251 subject): filing->READY 1082 s -> 2115 s (+1033 s, D
   on B+M), READY->squash +37 s, squash->done +61 s. The wave wait
   (READY->done 1229 s vs 1131 s, +98 s) is near the cohort median
   1219 s; the doubling is pre-READY seat time.
3. **FIFO, not favour — once the invalid second is excluded** —
   0 inversions in 210 valid READY pairs (D on B), git42 rank 10
   on ready, squash and done alike. A mid-pack READY wait of
   1229 s is queue position in a 145 s READY burst swept together,
   not neglect or favour.
4. **git32's cohort READY second is invalid for its row** — the
   allocation attaches SEEN+READY 2026-12-13T02:27:17Z + sha
   `8051b83c575f` to actor row t_2612130252325b7b8f, filed
   2026-12-13T02:52:32Z (D): READY precedes filing by 1515 s,
   impossible. That second+sha are documented as belonging to
   git32's *subject* row t_261213021032a8729c (filed 02:10:32Z,
   READY 02:27:17Z valid by 1005 s) in
   `studies/git32-wave252-landing-1212.md:119-130,163`. Including
   it fakes a 3907 s READY->done wait and all 8 READY-order
   inversions in the cohort. Exclude by name (the wave252 F1
   method, `studies/git32-wave252-landing-1212.md:138-139,151-153`).
5. **First-try vs FIX-rounds** — bounded negative: exactly one
   commit names this row, and the gate refuses a land when a FIX
   follows READY (`superleader/land_gate.py:134-137`). "Landed
   without a recorded FIX" is the strongest clone-reachable
   claim; "first try" stays NIC.
6. **READY wait under the look threshold** — READY->done 1229 s,
   well under the 30-minute READY-age "look, not alarm" line
   (`studies/ready-to-landed-latency-1210.md`, 2026-12-10). The
   wait ended because the wave ran at 03:31Z, not because this
   row was serviced early.
7. **Probe->refill cadence held under a 23-seat sweep** —
   done->probe1 235 s, probes identical OPEN=0 169 s apart,
   probe2->refill filing 207 s, done->refill 611 s (B+D). The
   zeroed seat was re-rowed in just over 10 minutes even while
   22 sibling seats flipped around it.

## Ranked conclusion (first = do first)

1. **Validate every READY second against its row filing before
   pooling, and exclude invalid seconds by name** — git32's
   attached READY predates its filing by 1515 s and belongs to
   its subject row (2026-12-13, Finding 4); including it invents
   a 3907 s wait and 8 fake inversions. One check — filing <=
   READY <= squash <= done, per row id — deletes the whole class.
2. **Put role+clock on every landing-audit row before pooling
   anything** — actor vs subject, B vs M vs D, per leg. This id
   legitimately carries READY seconds 03:11:57Z (subject, this
   cycle) apart from the wave251 subject's 02:10:16Z; joining on
   the wrong one fakes 3701 s (2026-12-13, leg 9).
3. **Judge READY waits by queue position, not age alone** —
   valid READY order = squash order = done order (0 inversions,
   2026-12-13) and git42 waited 1229 s at rank 9 of 21 valid.
   Under the 30-minute look threshold (2026-12-10) the correct
   action is confirm-no-FIX-then-wait; a wait with no inversions
   ahead of it is the sweep working as designed.
4. **Measure lander speed on the git clock, not the hub clock**
   — squashes spanned 216 s (6.4/min, M) while allocated hub
   flips spanned 79 s (17.5/min, B): sizing lander capacity from
   `done_at` alone overstates throughput by ~2.7x this cycle (D).
5. **Measure filing->READY for seat improvement, not
   squash->done** — the seat-side leg doubled for this seat
   (1082 s -> 2115 s, 2026-12-13, D on B+M) while READY->squash
   moved +37 s and squash->done +61 s. Chasing lander-tail
   latency now moves single-digit percent; seat-side legs and
   sweep cadence move the rest.
6. **Keep the probe->refill loop tight and measured** — 235 s to
   first probe, 207 s probe->filing, 611 s done->refill on
   2026-12-13. The probe pairs (identical OPEN=0) are what
   prove a zero is real; a growing probe->filing leg is the
   queue alarm, even when landings look fast.
7. **Cap FIX verdicts at the bounded negative from clone
   evidence** — one commit names the row and the gate blocks
   FIX-after-READY, so quote "landed without a recorded FIX",
   never "first try", until hub notes are in reach.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | This row's fill23 brief allocation: git42 audited row done 03:32:26Z, SEEN+READY 03:11:57Z `[fill22]`; sweep 03:31:45Z-03:33:11Z, 23 seats; probes 03:36:21Z/03:39:10Z OPEN=0; scoped landed >=1167 cycle255 | 2026-12-13 | data (0d), legs 3-4, 7, 10 |
| S2 | Landing squash `18d0a955b37ee1ff1aee7124ae6440e3a7fe534f` (git show/stat/blob/ancestor/single-commit grep this clone) | 2026-12-13 | tool/git (0d), legs 5-8 |
| S3 | `studies/git42-wave251-landing-1212.md` — prior-cycle payload; actor row at :3-6, clocks at :80-91, decomposition at :124-132 | 2026-12-13 | tool (0d), leg 9, Finding 2 |
| S4 | Cohort squashes by row-id grep this clone (23 commits, committer 2026-12-13T03:25:37Z-03:29:13Z; table above) | 2026-12-13 | tool/git (0d), cohort, Finding 3 |
| S5 | `studies/git32-wave252-landing-1212.md` — subject row READY 02:27:17Z + sha `8051b83c575f` at :119-130,:163; invalid-READY exclusion method at :138-139,:151-153 | 2026-12-13 | tool (0d), leg 4 cohort, Finding 4 |
| S6 | `studies/ready-to-landed-latency-1210.md` — waves end READY waits; 30-min age = look not alarm | 2026-12-10 | tool (3d), Finding 6 |
| S7 | `studies/done-taxonomy-1210.md` — `LANDED.sha != READY.sha` normal on squash path; join on row id | 2026-12-11 | tool (2d), leg 6 reading |
| S8 | `superleader/land_gate.py` (newest READY decides; SEEN before it; no FIX after) | 2026-12-09 | tool (4d), legs 3-5 |
| S9 | `burst/supervisor.py` push path — SEEN posted only on `trc == 0`, immediately before READY | 2026-12-12 | tool (1d), leg 3 |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds) | 2026-12-10 | tool (3d), source classing |

Dated tally: S1-S10 = 10 dated sources, all within 60 days of
2026-12-13 (oldest 2026-12-09). Stdlib `datetime` leg arithmetic
is proven math, named and excluded from the tally per the brief.

## Risks

- Hub seconds are tier B: if the brief misstates a READY or done
  second, derived lags and the inversion count shift with it.
- Filing instants are decoded D: encoding validated for this
  row-id family, not re-proven for these exact ids. The git32
  exclusion rests on that decode cross-checked against wave252's
  subject-row filing (S5).
- Claim/SEEN-tail/FIX seconds and the READY sha are NIC:
  first-try stays a bounded negative; a hub note export could
  close those legs.
- Wave-rate figures (6.4 squash commits/min, 17.5 hub lands/min)
  rest on this sweep's 23 seats; do not generalise them to
  other waves or providers.
- The actor/subject separation relies on the wave251 study's
  own role labels (S3), cross-checked against both squashes in
  git (S2, S4).

## FILES

One file: `studies/git42-wave255-landing-1212.md` (new, this study only).

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave255-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git42-wave255-landing-1212.md` must exit 0; `git status
--porcelain` shows only this studies file added (plus the
pre-existing unstaged harness `opencode.json`);
`python3 -m pytest -q` passes.

## CHECK output (checker sub-agent run, 2026-12-13)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave255-landing-1212.md
83

$ python3 tools/study_freshness_check.py studies/git42-wave255-landing-1212.md
studies/git42-wave255-landing-1212.md: dated=13 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --oneline --grep=t_261213023642a74a90
18d0a95 SL-GOAL study git42-wave251-landing-1212 [fill22] (burst agent git42, row t_261213023642a74a90)
# exactly one commit names the audited row; blob 787e87c7 at 18d0a95 == blob at HEAD; ancestor-ok

$ git status --porcelain
 M opencode.json
?? studies/git42-wave255-landing-1212.md

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 95.54s
# exit 0
```

## READY

READY: branch `burst/t_2612130342378236ee`; the sha of the commit
landing this file goes on the row note (supervisor pushes). One
new file: `studies/git42-wave255-landing-1212.md`. Audited landed
sha `18d0a955b37ee1ff1aee7124ae6440e3a7fe534f` (git-measured,
ancestor of HEAD, blob-equal). CHECK output above.
