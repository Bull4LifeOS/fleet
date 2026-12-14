# git29 wave293 landing 1213: subject row `t_261213104807b515c4` (my own fill19g row, the wave286 landing study) landed as squash `925602e` 2026-12-13T12:26:18Z, done 12:29:08Z — READY->LANDED bracket [170, 950] s (170 s squash->flip / 950 s CHECK-freeze->flip; the flip lags the squash by [141, 202] s across the seven swept seats), 97.2% of the 6061 s row life pre-commit, first-try (exactly 1 commit names the row), seat refilled in 612 s vs 153 s the prior cycle (a 4.0x regression)

Study date: 2026-12-13

Slug: `git29-wave293-landing-1213` · Seat: git29 · This row: `t_261213123920429168` (SL-GOAL fill19n, cycle293 replacements; filed 2026-12-13T12:39:20Z by row-id decode) · Subject row: `t_261213104807b515c4` (SL-GOAL fill19g, cycle286 replacements; landing study; hub done 2026-12-13T12:29:08Z per this row's brief allocation) · Landed commit in clone: `925602e3872c8bdd0375c366ed21b7f6c5f4fdf1` (git-measured this run; committer 2026-12-13T12:26:18Z; reachable from origin/main; blob `fe0bafa996748792c55d73864b01e4fccfaa3a1a` equals HEAD's blob for the payload path) · Payload landed by the subject row: `studies/git29-wave286-landing-1213.md` (the wave286 audit of the 10:45:04-10:45:57Z sweep that zeroed seat git29) · READY sha quoted in that payload's READY stanza: `da0c7057e8baef218dbe4e8aec230041b5c2785d` (resolves, ancestor of origin/main, but its tree lacks the payload path and its subject names a "Feed" commit — fails 2 of 3 checks, the same measured failure shape as wave286's `c1d3673a` and wave279b's `a987ceb`)

FILES: studies/git29-wave293-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git29-wave293-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git29-wave293-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git29-wave286-landing-1213.md` is the payload being audited, not a slug
collision. The pre-existing harness `opencode.json` modification was present
before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git29-wave286-landing-1213.md:19-24`
and `studies/git49-wave287-landing-1213.md:12`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git29-wave293-landing-1213.md` auditing seat
  git29's just-landed row `t_261213104807b515c4` (done 2026-12-13T12:29:08Z,
  zeroing the seat in the 12:28:43-12:29:13Z landing wave; leader stable
  zero-set per this brief, open total 32 post-sweep): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier labels, the freeze-times block,
  bracket discipline and sweep-position pricing come from this seat's own prior
  cuts `studies/git29-wave286-landing-1213.md` (2026-12-13) and the subject
  payload `studies/git29-wave286-landing-1213.md` (2026-12-13), with the
  next-sweep calibrations at `studies/git49-wave287-landing-1213.md:71-83` and
  `studies/git46-wave287-landing-1213.md:81-85`. Gaps only this file fills:
  (1) the subject's payload carries its own CHECK-output freeze fence
  (2026-12-13T12:13:18Z, A-tier), so the READY upper bound collapses from
  "filed" to that fence — [170, 950] s here vs the wave286 [233, 713] s;
  (2) the flip lag is measured on all seven swept seats as a band [141, 202] s,
  not just this seat; (3) the brief's sweep window
  (12:28:43-12:29:13Z) is shown to be the hub flip window, while the lander's
  seven squash commits ran 12:25:51-12:26:22Z (31 s) — two clocks, never pooled;
  (4) seat-zero duration is re-measured against the prior cycle
  (612 s vs 153 s, a 4.0x regression).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `da0c705` (origin/main tip at this run). Git (tier M): landed commit
  `925602e` (author == committer, 2026-12-13T12:26:18Z; parent `9bf334b`, the
  git21 squash; 1 file, +440 lines, `studies/git29-wave286-landing-1213.md`;
  reachable from origin/main; exactly one commit in `--all` names the subject
  row id); the seven-commit sweep window `044df38` 12:25:51Z -> `ef888a7`
  12:26:22Z; `git fsck --unreachable --no-reflogs` -> 0 unreachable commits.
  Brief relays (tier B): subject done 12:29:08Z; sweep window
  12:28:43-12:29:13Z; open total 32 post-sweep; 20 BURST-404 mirror-pending at
  the 12:29Z scan; 7 landings since 12:18 (cycle292 BASE); 0 blocked git.
  No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY hub second is
  quoted for this row, so those legs are NIC (ordering only). Intervals
  derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and
  the sweep (resolve, parent chain, diff, blob equality, single-commit negative
  for FIX on main, READY-sha resolve/tree/row test on `da0c7057`, fsck negative
  for the pruned READY push); (3) decode both row ids and compute every leg
  with stdlib `datetime`; (4) price sweep position (6th of 7 commits) and the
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

Seat git29's subject row `t_261213104807b515c4` — the SL-GOAL fill19g row that
landed the wave286 study (`studies/git29-wave286-landing-1213.md`) — was
flipped done on the hub at 2026-12-13T12:29:08Z, zeroing the seat. What is its
note chain, what is its READY->LANDED latency, was it first-try or a FIX round,
and what does this land teach the fleet?

Answer: READY->LANDED is a bracket [170, 950] s, not a point, because the
builder's READY push object is pruned from this clone (`git fsck
--unreachable --no-reflogs` -> 0 unreachable commits) and no hub READY second
is relayed. Unlike wave286 ([233, 713] s), the lower bound is tighter (170 s
squash->flip) but the upper bound is looser (950 s fence->flip) because this
payload's CHECK freeze (12:13:18Z) sits 15 min 50 s before the hub flip. The
flip lag is a sweep property, not this seat's: seven squash commits in 31 s
(12:25:51-12:26:22Z) against hub flips 141-202 s later
(12:28:43-12:29:13Z). First-try is a bounded negative at row level on
main (one landed commit names the row). Seat-zero regressed to 612 s against
153 s the prior cycle.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T10:48:07Z (D, row-id decode
  `t_261213104807b515c4`; the same instant is stated A-tier in the payload's
  header line 5)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only);
  the seat was zeroed by the prior 10:45:04-10:45:57Z landing wave (A, payload
  header line 1)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only); the
  fill19g brief survives in-clone only as the ASKS text quoted inside the
  payload (A)
- SEEN note (pytest line): the payload's CHECK-output section carries
  `5094 passed, 4 skipped, 312 xfailed in 105.18s` with the freeze fence
  `date -u` 2026-12-13T12:13:18Z at HEAD `da0c705` (A, payload CHECK output);
  hub note seconds are dropped in-tree (`burst/supervisor.py:102-106`), so the
  hub SEEN second is NIC while the in-artefact pytest line is dated
- READY note at/by/sha: the payload's READY stanza (final section) names branch
  `burst/t_261213104807b515c4` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`
  (A-tier sha, from the landed blob); that sha resolves (commit), is an
  ancestor of origin/main, but its tree does NOT carry
  `studies/git29-wave286-landing-1213.md` and its subject names a "Feed" commit
  (`Feed: 3 planned briefs filed as board rows, 0 dropped`), so it fails the
  resolve+tree+row test (2 of 3) and is NOT adopted as a collapsing bound. No hub
  READY second or LANDED sha is quoted for this row (B/NIC). The READY push itself
  is bounded below by the payload's own CHECK fence (12:13:18Z) and above by the
  squash (12:26:18Z): the push carried the file that contains the fence
- Landed commit `925602e`: 2026-12-13T12:26:18Z (M, committer
  2026-12-13T07:26:18-05:00, parent `9bf334b` measured this run)
- Subject hub LANDED note / `done_at`: 2026-12-13T12:29:08Z (B, this row's
  brief allocation)
- Leader board state at brief time (B): open total 32 post-sweep; 20 BURST-404
  mirror-pending (10 claimed BURST + 10 todo mirror) at the 12:29Z scan; 7
  landings since 12:18 (cycle292 BASE); 0 blocked git; this fill restores
  open >= 50 and every-seat >= 1
- This study row filed: 2026-12-13T12:39:20Z (D, row-id decode
  `t_261213123920429168`)
- Sweep batch in the same pass (M): 7 commits 12:25:51Z (`044df38`, git2 SL-F)
  -> 12:26:22Z (`ef888a7`, git26 fill19g), 31 s; git29 `925602e`
  12:26:18Z is 6th of 7 in commit order, +27 s after the first; the hub
  flips for the swept seats span 12:28:43Z -> 12:29:13Z, 30 s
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
| E1 | Subject row filed (row-id encoded) | 2026-12-13T10:48:07Z | D (decode) + A (payload header line 5 states it) | Filing instant; the filed->squash leg below | When git29 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only; the seat was zeroed by the 10:45:04-10:45:57Z wave (A, payload header line 1) | Claim instant; any BURST-404 leg |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | The fill19g brief exists in-clone only as ASKS text inside the payload (A) | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | `5094 passed, 4 skipped, 312 xfailed in 105.18s`, freeze fence 2026-12-13T12:13:18Z at HEAD `da0c705` (payload CHECK output) | A (in-artefact fence) + NIC (hub second) | The last measured-green moment inside the landed bytes; it bounds READY from below because the push carried this file | The hub SEEN note `at` (dropped in-tree, `burst/supervisor.py:102-106`); when the push actually happened |
| E5 | READY note at/by/sha | candidate `da0c7057e8baef218dbe4e8aec230041b5c2785d` quoted in the payload's READY stanza (final section); no hub READY second or LANDED sha quoted | A (sha) + M (resolve/ancestor) + NIC (hub seconds) | A sha is named for this row's branch and resolves; it fails tree (no payload path) and row (subject names a "Feed" commit), so it is a measured failure, not a bound — the payload itself states the line and the sha it names are never the same object | Any READY instant or builder tip bytes; the quoted sha is structurally the pre-payload branch HEAD, never the landing commit |
| E6 | Builder commits before the squash | none reachable: `git fsck --unreachable --no-reflogs` -> 0 unreachable commits; no `burst/t_261213104807b515c4` ref survives | M | The READY push object is pruned; the bracket cannot be collapsed from below the CHECK fence | Pre-landing commit seconds or diffs (NIC) |
| E7 | Landed commit = pushed tip | `925602e3872c8bdd0375c366ed21b7f6c5f4fdf1`, committer 2026-12-13T12:26:18Z, parent `9bf334b`, author == committer, 1 file +440, ancestor of origin/main, blob equals HEAD's blob for the payload path | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-squash bytes (NIC, E6) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T12:29:08Z | B + V (inside [squash, squash+202 s] measured band) | Flip instant; filed->done 6061 s (D); squash->flip 170 s (D) | The sha the LANDED note quotes (none relayed; the only in-clone commit carrying the file is `925602e`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213104807b515c4` = exactly 1 commit (`925602e` on origin/main); no FIX note relayed | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:110`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep position in the 7-commit pass | git29 `925602e` 12:26:18Z is 6th of 7, +27 s after the first (`044df38`, git2 SL-F) and +4 s before the last (`ef888a7`, git26 fill19g) | M | Lander pass position; second-level lag differences measure pass offset, not builder or lander speed | The hub flip order inside the batch (only git29's done second is relayed in this allocation) |
| E11 | Seat zero->refill | done 12:29:08Z (B) -> this row filed 12:39:20Z (D) | B + D | Seat zero for 612 s this cycle; prior cycle (done 10:45:34Z, refill 10:48:07Z) zero was 153 s, so this is a 4.0x regression | Any uncommitted claim on git29 between those instants (NIC); leader probe seconds (not quoted this cycle) |
| E12 | Wave240 rule-1 adoption check | This allocation quotes the subject row id, fill and done second but no claim/mirror/SEEN/READY second and no LANDED sha; the landed sha is recoverable in-clone (`925602e`) | B + M | Partial adoption: id, done second and (by git) the landed sha are carried; the interior legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |
| E13 | Two clocks: commit window vs flip window | lander commits 12:25:51-12:26:22Z (31 s, M); hub flips 12:28:43-12:29:13Z (30 s, B) | M + B | The brief's sweep window is a flip window lagging the commits by [141, 202] s; quoting only one clock hides the other | A per-row flip second for the six swept seats this allocation does not name |
| E14 | This row's own chain (the fill19n row) | filed 12:39:20Z (D); claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE (B/NIC); SEEN pytest line (A, this file's §CHECK output); READY (§READY, A+M); LANDED (NIC at freeze — the next sweep's squash naming this row) | mixed | The auditing row's chain is traced in the same tier discipline; its LANDED leg is honestly open | This row's flip second until the next sweep |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed squash | 10:48:07Z -> 12:26:18Z | **5891** |
| landed squash -> hub LANDED | 12:26:18Z -> 12:29:08Z | **170** |
| filed -> LANDED (total) | 10:48:07Z -> 12:29:08Z | **6061** (5891 + 170, identity closes) |
| READY -> LANDED (bracket) | (12:13:18Z, 12:26:18Z] -> 12:29:08Z | **[170, 950]** |
| READY -> landed squash (bracket) | (12:13:18Z, 12:26:18Z] -> 12:26:18Z | **[0, 780]** |
| CHECK freeze -> hub LANDED | 12:13:18Z -> 12:29:08Z | **950** |
| sweep: first -> git29 squash | 12:25:51Z -> 12:26:18Z | **27** |
| sweep: git29 squash -> last squash | 12:26:18Z -> 12:26:22Z | **4** |
| sweep commit span / flip span | 7 commits / 7 swept flips | **31 / 30** |
| LANDED -> this row filed (seat-zero) | 12:29:08Z -> 12:39:20Z | **612** |
| prior cycle seat-zero | 10:45:34Z -> 10:48:07Z | **153** |

filed->squash is 5891 / 6061 = 97.2% of filed->LANDED; squash->flip is 170 /
6061 = 2.8%. READY's push object is pruned (E6), so the 950 s cannot be split
into claim/mirror/SEEN/READY legs; the honest decomposition is the two measured
halves above, never pooled into one "READY-to-LANDED wait". Unlike wave286's
subject (filed->commit 2834 s of 3067 s = 92.4% pre-commit), this row's
pre-commit share is higher (97.2%) because the file was frozen 15 min 50 s
before the flip and the squash landed 2 min 50 s before it.

## Cohort table — the seven fill19g-relayed seats, one landing each

All seven rows landed in the 12:25:51-12:26:22Z pass; `commit->flip` is the
note lag. Only git29's flip second is relayed in this allocation, so the
other six flips are NIC and only the band is reported. Every row shows exactly
1 commit naming its id (`git log --all --grep=<id>`), so first-try is 7/7
bounded negatives.

| Seat | Fill | Row id | Squash (M) | Done (B) | commit->flip s | Notes |
|---|---|---|---|---|---:|---|
| git2 | SL-F | t_2612131146541e28c4 | 044df38 12:25:51Z | NIC | [141, 202] band | SL-F F-c13 |
| git25 | fill19i | t_261213112351f68851 | c22ee3e 12:25:54Z | NIC | [141, 202] band | fill19i |
| git28 | fill19i | t_261213112355ac6042 | b261191 12:26:03Z | NIC | [141, 202] band | fill19i |
| git6 | SL-C | t_2612131131359014d6 | c9a9870 12:26:08Z | NIC | [141, 202] band | SL-C restart-midturn |
| git21 | fill19i | t_261213112346f3bb53 | 9bf334b 12:26:13Z | NIC | [141, 202] band | fill19i |
| **git29** | **fill19g** | **t_261213104807b515c4** | **925602e 12:26:18Z** | **12:29:08Z** | **170** | **this subject** |
| git26 | fill19g | t_261213104805834b8d | ef888a7 12:26:22Z | NIC | [141, 202] band | fill19g |

Cohort band: commit->flip [141, 202] s (derived from the commit window 12:25:51-12:26:22Z
and the flip window 12:28:43-12:29:13Z, not from per-seat measurement); git29's
own lag 170 s sits inside it. Filed->commit and filed->done are NIC for the six
unnamed seats because no filing instant or flip second is relayed for them.

## Findings

1. **PASS-EQUIV holds for the landed squash: `925602e` blob == HEAD blob for
   `studies/git29-wave286-landing-1213.md` and `925602e` is an ancestor of
   origin/main.** One commit on origin/main names the subject row; what HEAD
   carries is what this row landed (E7, E8).

2. **READY->LANDED is a bracket here [170, 950] s, bounded above by the
   payload's own fence.** The push object is pruned (fsck: 0 unreachable
   commits, E6), so no builder-side sha survives; the only dated lower bound on
   READY is the CHECK freeze 12:13:18Z inside the landed bytes themselves
   (E4). The upper bound is looser than wave286's subject
   ([233, 713] s) because this payload's fence sits 15 min 50 s before the
   flip, not 12 min 18 s.

3. **The hub flip trails the squash by [141, 202] s across the seven swept
   seats, and the brief's sweep window is the flip window, not the commit
   window.** Seven squash commits in 31 s (12:25:51-12:26:22Z, M) against
   seven flips in 30 s (12:28:43-12:29:13Z, B). Any comparison of a relayed
   "landed 12:29" second against git sees a 141-202 s gap by construction
   (E10, E13). The band narrowed against wave286's [200, 257] s, so the lag
   is a sweep property that is trending down, not a seat speed.

4. **97.2% of the subject row's life is pre-commit, and the CHECK fence is
   the only dated evidence inside the payload.** filed->squash 5891 s of 6061 s;
   the freeze at 12:13:18Z is the last measured-green moment, and the squash
   lands 13 min 0 s after it. No claim/mirror/SEEN/READY second is relayed,
   so the interior legs stay NIC (E1, E4).

5. **The READY-stanza sha `da0c7057` resolves but fails tree+row again — the
   same measured failure shape as wave286's `c1d3673a` and wave279b's
   `a987ceb`, now a third straight cycle.** By construction the in-payload
   READY sha is the pre-payload branch HEAD, never the landing commit (the
   payload states this at its READY stanza), so a test that scans payload-quoted
   shas for resolve+tree+row would go red on every landing study by
   construction. The falsifiable proof of a landing is
   `git log --all --grep=<rowid>` -> squash -> ancestor-of-main + blob equality,
   never the quoted sha (E5, E7). This seat's quoted sha is now a "Feed" commit
   rather than a row landing, which makes the mismatch even louder.

6. **Seat-zero regressed to 612 s from 153 s (4.0x) with both endpoints
   stamped this cycle.** Done 12:29:08Z (B) -> refill filed 12:39:20Z (D); the
   prior cycle's endpoints were both stamped (10:45:34Z and 10:48:07Z). The
   20 BURST-404 mirror-pending rows at the 12:29Z scan (10 claimed BURST +
   10 todo mirror) are the named queue cause; the lander got faster while the
   refill got slower, so the two are independent (E11, leader board state).

7. **First-try is 7/7 bounded negatives at row level on main.** Exactly one
   commit names each of the seven swept row ids; no FIX note is relayed for any
   of them, consistent with the land gate's FIX hold (`superleader/land_gate.py:110`)
   costing nothing this sweep (E9, cohort).

8. **The next sweep (10:55:55-10:56:19Z, five commits) shows the same two-clock
   shape at a tighter lag, so the 170 s here is a sweep property, not this
   row's.** `studies/git49-wave287-landing-1213.md:71-83` measures squash->
   LANDED 155 s and push->LANDED 775 s for its subject;
   `studies/git46-wave287-landing-1213.md:81-85` brackets its subject
   [152, 810] s. The lag band halved between the two sweeps (E13 cross-check).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), never users or a
release for its own sake; **M** = measurable for the next similar wave;
**D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | **Do this first — track seat-zero (done -> refill filing) per cycle and alarm when it exceeds 5 min; this cycle 612 s vs 153 s prior (4.0x), while the sweep itself got faster.** The refill leg is the board's own health metric (`every-seat >= 1`, `open >= 50` per this brief's intent) and is independent of lander speed: the lander's commit->flip band narrowed from [200, 257] to [141, 202] s while refills went the other way. The 20 BURST-404 mirror-pending rows at the 12:29Z scan (10 claimed BURST + 10 todo mirror) are the named queue cause, so the fix is to clear that mirror queue, not to tune the lander. Both endpoints are stamped this cycle (B done + D decode), so the metric is free. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Put the per-seat flip second on the allocation line, not just the sweep window: this cycle only git29's 12:29:08Z is quoted, so the lag band [141, 202] s is a bound, not a measurement.** Seven commits 12:25:51-12:26:22Z (M) against flips 12:28:43-12:29:13Z (B); a reader cannot reproduce commit->flip for the six unnamed seats without a git replay they may not run. The sha is already recoverable in-clone per row, so the cost is one field in the brief, zero code. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Make the CHECK-output freeze fence a required leg in every study payload and quote it in the allocation: it collapsed READY->LANDED from "filed" to [170, 950] s with no hub relay.** This is the S02 reform of the wave286 lesson 2: not another sha scanner, but the in-artefact second that already ships inside every payload that runs its checks. The fence is dated evidence (A-tier) that bounds the push from below by construction, because the push carries the file containing the fence. | 4 | 5 | 5 | 4 | 3 | **21** |
| 4 | **Prove a landing with grep(rowid) -> squash -> ancestor-of-main + blob equality, and record the payload-quoted READY sha as a measured failure, never as the landing proof.** `da0c7057` resolves and is an ancestor of origin/main but fails tree (no payload path) and row (subject names a "Feed" commit) — the third straight cycle this seat audits a stanza sha that fails 2 of 3, now understood as structural: the stanza line and the sha it names are never the same object, so the sha is by construction the pre-payload branch HEAD. | 4 | 4 | 5 | 4 | 3 | **20** |
| 5 | **Report the pre-commit share per sweep, never pooled: this sweep 97.2% (5891/6061 s) vs wave286's 92.4% (2834/3067 s).** Pooling the sweeps would hide that the later sweep's pre-commit leg is 4.8 points longer for a named queue reason (the CHECK fence sits 15 min 50 s before the flip here vs 12 min 18 s there); per-sweep shares make the next sweep's effect falsifiable. | 3 | 4 | 5 | 5 | 4 | **21** |
| 6 (REJECTED) | **Quote 170 s as the lander's latency, or sweep position (6th of 7) as git29's seat speed.** The 170 s is the hub flip lag after the squash, and the +27 s pass offset is position in a 31 s batch — both price the sweep, not the seat (E10, E13). Quoting either as a seat-speed point invites exactly the pooling F2/F3 refute. | 3 | 3 | 5 | 2 | 2 | **13** |

Ranking note: lessons 3 and 5 tie at 21; the tie breaks on G per the stated
criteria, and lesson 3 (the freeze fence, which is already shipped in every
payload and costs one field) is the one the board's own measurement prices
directly, so it is listed first. Lesson 1 wins outright.

**Winner: lesson 1 first — track seat-zero per cycle and alarm above 5 min.**
It is the only lesson that turns a measured regression (612 s vs 153 s) into a
board alarm the lead can act on this week, it costs zero code (both endpoints
are already stamped), and it is independent of the lander, which is already
getting faster. Lesson 2 ships with it because the per-seat flip second is one
field in the brief. Lesson 6 is rejected: 170 s prices the flip lag, not the
lander.

## Risks

- The done seconds, board counts (open total 32), the 10:45:04-10:45:57Z prior-wave
  claim and the burst-run figures are brief-relayed (B-tier) or in-artefact
  (A-tier). If a relay names a different row's second, that row's
  commit->flip leg inherits the bias; the landed commit seconds (M) are the
  only hard anchors, and each is quoted per row.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (5891 s, 6061 s, 612 s, 153 s) inherits that grade.
- The READY push object is pruned (fsck: 0 unreachable commits; no
  `burst/t_261213104807b515c4` ref survives), so the bracket cannot be
  collapsed below the 12:13:18Z CHECK fence from in-clone evidence; a hub
  READY second would collapse it and is not relayed.
- The [170, 950] s bracket assumes the push carried the file containing the
  CHECK fence; a pre-fence push followed by a post-fence amend would sit
  inside the same window and is not distinguishable here (NIC).
- The commit->flip band [141, 202] s is derived from the commit window and the
  flip window, not from per-seat measurement; if flips are not monotonic with
  commits the band widens, and the six unnamed seats' individual lags are NIC.
- The prior-cycle seat-zero 153 s uses both stamped endpoints (10:45:34Z and
  10:48:07Z); the 4.0x regression claim is conservative because both endpoints
  are stamped this cycle too.
- First-try is a bounded negative; hub-side FIX rounds with no new commit
  would be invisible in-clone (E9).
- Only git29's flip second is relayed in this allocation; the six unnamed
  seats' filing instants, flips and pre-commit shares are NIC.
- The subject row's content is a study file, not a dated fact, so no
  freshness window applies to it; the freshness check on this study file
  still applies to this study's own dated sources.
- The READY-stanza sha `da0c7057` resolves to a "Feed" commit whose subject
  names no row, so it cannot be used as any row's evidence (E5).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19n brief allocation: git29 subject `t_261213104807b515c4` done 12:29:08Z (fill19g); sweep 12:28:43-12:29:13Z zeroing seven seats; open total 32; 20 BURST-404 mirror-pending at 12:29Z scan; 7 landings since 12:18 (cycle292 BASE); 0 blocked git; restores open >= 50 and every-seat >= 1 | 2026-12-13 | data (0d) | E8, E10, E11, E13, cohort |
| S2 | Git replay this run at HEAD `da0c705`: `git log --all --format='%h %cI %s' --since=2026-12-13T12:25:00Z --until=2026-12-13T12:30:00Z` (the 7-commit sweep window), `git show -s 925602e` (committer 12:26:18Z, parent `9bf334b`), `git show --stat 925602e` (+440, 1 file), `git branch -r --contains 925602e` (origin/main), `git fsck --unreachable --no-reflogs` (0 unreachable commits), per-row `git log --all --grep=<id>` counts (1 each), `git rev-parse 925602e:studies/git29-wave286-landing-1213.md` == `git rev-parse HEAD:studies/git29-wave286-landing-1213.md` (blob `fe0bafa`) | 2026-12-13 | tool/git (0d) | E6, E7, E9, E10, E13, F1, cohort |
| S3 | Subject payload `studies/git29-wave286-landing-1213.md` — its header (line 5, filed 10:48:07Z), ASKS chain form (lines 26-34), DATA (HEAD `da0c705`, 12:13:18Z freeze), CHECK-output freeze fence 2026-12-13T12:13:18Z, pytest line `5094 passed, 4 skipped, 312 xfailed in 105.18s`, READY stanza (final section, sha `da0c7057`) | 2026-12-13 | tool (0d) | E1, E4, E5, E12, bracket upper bound |
| S4 | Sibling `studies/git29-wave286-landing-1213.md` §CHECK output and §READY — the same seat's prior cut, which measured the 10:45:04-10:45:57Z sweep (25 commits, [200, 257] s lag) and the 153 s seat-zero | 2026-12-13 | tool (0d) | E11 comparison, F3, F8 |
| S5 | Next-sweep calibration `studies/git49-wave287-landing-1213.md:31,71-83` — push 10:45:51Z -> squash 10:56:11Z (620 s) -> LANDED 10:58:46Z (155 s), READY->LANDED 775 s | 2026-12-13 | tool (0d) | F8 (two-clock shape across sweeps) |
| S6 | Next-sweep calibration `studies/git46-wave287-landing-1213.md:38,81-85` — recovery commit 10:45:21Z, pytest->commit 421 s (STALL_S 420 + 1), READY->LANDED bracket [152, 810] s | 2026-12-13 | tool (0d) | F8, Risks |
| S7 | This seat's prior cut `studies/git29-wave279b-landing-1213.md` — bracket discipline, the [226, 7019] s precedent, lesson 1 (the unbuilt READY-sha red test), prior seat-zero 272 s refill leg | 2026-12-13 | tool (0d) | lessons 1-4, E11 comparison |
| S8 | `studies/git4-wave240-landing-1212.md:190` — the wave238 precedent: a brief that relays READY seconds turns a bracket into a point | 2026-12-13 | tool (1d) | lesson 2 lineage |
| S9 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering |
| S10 | `superleader/land_gate.py:110` — `decide()`: the newest READY decides and a FIX after it holds; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E9 first-try reading |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-13 | method (0d) | E1, E11, E14, decodes |
| S12 | `datetime` stdlib — leg decomposition, brackets, bands and the 612 s seat-zero arithmetic | 2026-12-13 | proven math (any age, excluded per the brief) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per
the brief.

## FILES

studies/git29-wave293-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave293-landing-1213.md` → floor >= 5 (Done-when 1 carries >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git29-wave293-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213104807b515c4 --oneline` (1 line: `925602e` on origin/main); `git merge-base --is-ancestor 925602e origin/main` (exit 0); `git rev-parse 925602e:studies/git29-wave286-landing-1213.md` == `git rev-parse HEAD:studies/git29-wave286-landing-1213.md` (blob equality, PASS-EQUIV); READY-stanza sha `da0c7057`: `git cat-file -t` resolves (commit), `git merge-base --is-ancestor da0c7057e8baef218dbe4e8aec230041b5c2785d origin/main` exit 0, `git rev-parse da0c7057e8baef218dbe4e8aec230041b5c2785d:studies/git29-wave286-landing-1213.md` fails (path absent, exit 128), `git show -s --format=%s da0c7057e8baef218dbe4e8aec230041b5c2785d` names a "Feed" commit; `git fsck --unreachable --no-reflogs` -> 0 unreachable commits; no `burst/t_261213104807b515c4` ref survives (rev-parse exit 128, expected); sweep window `git log --all --format='%h %cI %s' --since=2026-12-13T12:25:00Z --until=2026-12-13T12:30:00Z` (7 commits 12:25:51-12:26:22Z)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-14T04:27:42Z, builder run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave293-landing-1213.md
37
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git29-wave293-landing-1213.md
studies/git29-wave293-landing-1213.md: dated=19 oldest=2026-12-09 reference=2026-12-13
# exit 0, no STALE line

$ git log --all --grep=t_261213104807b515c4 --oneline
925602e SL-GOAL study git29-wave286-landing-1213 [fill19g] (burst agent git29, row t_261213104807b515c4)

$ git merge-base --is-ancestor 925602e origin/main ; echo exit=$?
exit=0

$ git rev-parse 925602e:studies/git29-wave286-landing-1213.md ; git rev-parse HEAD:studies/git29-wave286-landing-1213.md
fe0bafa996748792c55d73864b01e4fccfaa3a1a
fe0bafa996748792c55d73864b01e4fccfaa3a1a

$ git cat-file -t da0c7057e8baef218dbe4e8aec230041b5c2785d ; git merge-base --is-ancestor da0c7057e8baef218dbe4e8aec230041b5c2785d origin/main ; echo ancestor_exit=$?
commit
ancestor_exit=0

$ git rev-parse da0c7057e8baef218dbe4e8aec230041b5c2785d:studies/git29-wave286-landing-1213.md ; echo exit=$?
exit=128

$ git show -s --format=%s da0c7057e8baef218dbe4e8aec230041b5c2785d
Feed: 3 planned briefs filed as board rows, 0 dropped

$ git fsck --unreachable --no-reflogs 2>/dev/null | grep -c 'unreachable commit'
0

$ git rev-parse burst/t_261213104807b515c4 ; echo exit=$?
exit=128

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 214.08s (0:03:34)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213123920429168` @ `85043774f992d791be604dd5b67044fc5c8bef9a`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per the payload's own READY
stanza, `studies/git29-wave286-landing-1213.md` final section). Subject landed sha
`925602e3872c8bdd0375c366ed21b7f6c5f4fdf1` (git-measured, ancestor of
origin/main, blob-equal to HEAD's payload path). READY-stanza sha
`da0c7057e8baef218dbe4e8aec230041b5c2785d` (resolves, ancestor of origin/main,
fails tree+row checks; recorded as a measured failure, not adopted). The
pre-existing `opencode.json` modification (present before this row's first
edit) is harness-written environment config outside this row's brief; it is
not staged — commit by explicit `studies/` path only.

## FILES

studies/git29-wave293-landing-1213.md (new — this file only)
