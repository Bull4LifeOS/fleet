# git32 wave266b landing 1212: audited row t_2612130544342881a2 done 06:14:42Z — fill17 replacement study for seat zeroed by the 06:14-06:16Z tranche-2 sweep

Study date: 2026-12-13

Slug: `git32-wave266b-landing-1212` · Seat: git32 · Allocation row (this study): `t_261213062238af7953` (SL-GOAL fill17, cycle266 replacement; filed 2026-12-13T06:22:38Z by row-id decode) · Subject row: `t_2612130544342881a2` (SL-GOAL fill22c, cycle263 replacement; the row that wrote `studies/git32-wave263-landing-1212.md`; filed 2026-12-13T05:44:34Z by row-id decode; hub done 2026-12-13T06:14:42Z per this row's brief) · Landed sha: `06e132d59a94449e14fd73e0cddb4ca89677d90f` (git-measured; commit `06e132d` on main, ancestor of HEAD at this freeze)

FILES: studies/git32-wave266b-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git32-wave266b-landing-1212.md` -> absent before this write (exit 2);
`git log --all --oneline -- studies/git32-wave266b-landing-1212.md` -> 0 lines;
no `studies/*wave266b*` file exists in this worktree. No row landed this slug
first, so this file is written. The other sixteen fill17 seats write their
own `git*-wave266b-landing-1212.md` slugs.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
2026-12-13: `ls tools/test_study_door.py` -> absent (same absence recorded at
`studies/git32-wave263-landing-1212.md:18-25`). Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2
allows only this one studies file in git status, so the gates live in this note
and in §CHECK output, as in `studies/git32-wave263-landing-1212.md:23-25`.

- **ASKS:** One new file `studies/git32-wave266b-landing-1212.md` answering one
  question: seat git32's just-landed row `t_2612130544342881a2` — the fill22c row
  that wrote `studies/git32-wave263-landing-1212.md` — flipped done at
  2026-12-13T06:14:42Z in the tranche-2 sweep (done_at 06:14:37Z-06:16:07Z)
  that zeroed seventeen seats. What is its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED),
  its READY->LANDED latency priced by leg, first-try vs FIX-rounds, and the
  ranked fleet lesson (first = do first)? Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha, >=5 dated sources,
  ranked conclusion, only this file added, brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend this seat's own audit chain (wave216 -> wave231 -> wave241
  -> wave249 -> wave252 -> wave255 -> wave259 -> wave263 -> this cut) instead of
  rebuilding the method, following `studies/git32-wave263-landing-1212.md`
  (2026-12-13). Gaps only this file fills: (1) the subject's READY second is
  not relayed at all this cycle — READY->LANDED is a bound [206 s, 1808 s],
  not a point value, and the relay-completeness denominator collapsed from
  22/22 seconds quoted in wave263 (16 of them invalid) to 1/17 quoted here
  (git21 only, and it validates); (2) commit order and hub done order are
  exactly identical for all 17 seats over a 41 s commit batch and a 90 s done
  window (span difference +49 s), with commit->done 203 s-252 s — the queue
  now drains in-order with no inversions to explain away; (3) the subject's
  payload READY paragraph names `068963b1…`, which git proves is a Feed commit
  (freeze HEAD), not a builder sha — a misread risk the wave263 cut flagged
  as the payload's freeze line (`studies/git32-wave263-landing-1212.md:400-404`).

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `7b204c92b2fc3cfe3efba6d22895582a66932f81` (committer
  2026-12-13T06:31:29Z). Git: landed squash `06e132d59a94449e14fd73e0cddb4ca89677d90f`
  (author == committer == fleet landing bot, 2026-12-13T06:11:16Z; parent
  `ab27b9cd3ac2696f8b6ec006fc5f35585c04a5e0`; 1 file
  `studies/git32-wave263-landing-1212.md` +408/-0; blob
  `2649fa566482ae778091e56a46cd1b0ed15f1719` equal at the squash and at HEAD;
  ancestor of HEAD, exit 0; exactly 1 `--all` commit names the row). Batch
  replay this run: the 17 allocated subjects land as first-parent commits
  2026-12-13T06:11:14Z-06:11:55Z (41 s span), subject 2nd of 17 (2 s in-batch
  offset), with 1 unallocated commit interleaved (git12 wave263 at 06:11:37Z).
  Brief relays (tier B): hub done 06:14:42Z for git32; window
  06:14:37Z-06:16:07Z zeroing seventeen seats; leader zero-open probes
  06:16:59Z + 06:19:38Z identical zero-set, OPEN=0 each; scoped landed >=1306
  (cycle266). No claim/mirror/pulse/SEEN/READY second and no READY sha is
  quoted for git32 (except git21, which quotes BURST404/mirror/SEEN+READY/sha);
  those legs are ordering-only (NIC seconds). The pre-existing `opencode.json`
  modification is harness-written environment config present before this row's
  first edit; it is outside the brief and will not be staged. All leg
  arithmetic computed this run in stdlib `datetime` on labelled inputs.

- **PLAN:** (1) stand-down check (above); (2) verify the landing (grep count,
  stat, ancestor, blob at sha vs HEAD, parent) and replay the 17-commit
  batch; (3) decode all seventeen subject row ids and validate the one
  relayed READY second (git21) against filing before any statistic; (4) price
  READY->LANDED by leg where a clock exists, and as a named bound where it
  does not; (5) mark READY-sha text and claim-leg seconds NIC where the
  allocation cannot prove them, and separate freeze-HEAD sha from builder
  sha; (6) score ranked fleet lessons; (7) run brief CHECK, freshness and
  full suite via the checker sub-agent; (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha,
  ranked conclusion first = do first, READY->LANDED priced by leg (point or
  bound, labelled), relay-completeness denominator stated (1/17), only this
  file added, full suite green.

## Question

Seat git32's subject row `t_2612130544342881a2` — the fill22c row that wrote
`studies/git32-wave263-landing-1212.md` — was flipped done on the hub at
2026-12-13T06:14:42Z, inside the tranche-2 window (done_at
06:14:37Z-06:16:07Z) that zeroed seventeen seats (leader probes 06:16:59Z and
06:19:38Z, identical zero-set, OPEN=0 each). Its allocation quotes only the
done second — no claim, mirror, pulse, SEEN or READY second and no READY sha.
What legs are repo-provable, where did the READY->LANDED time go, was it
first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `06e132d`, ancestor of
HEAD, blob-equal to HEAD). The subject's READY->LANDED has no point value
this cycle because no READY second was relayed for it: bounded inside
[206 s, 1808 s] (READY precedes the squash, follows filing), width exactly
the filed->commit span 1602 s. What is point-valued: filed->commit 1602 s,
in-batch offset 2 s (2nd of 17 in a 41 s batch), commit->done 206 s. Commit
order equals done order exactly for all 17 seats. First-try stays a bounded
negative for FIX (one commit names the row; no builder object distinct from
the landed squash in this clone). Claim-leg seconds stay NIC.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T05:44:34Z (D, row-id decode `t_2612130544342881a2`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted for git32 (B/NIC); git21 quotes BURST404 05:27:32Z -> mirror 05:31:29Z (B)
- SEEN+READY for git32: not relayed (NIC); git21 SEEN+READY 2026-12-13T05:57:42Z sha `ed529710291c` (B; object absent in clone)
- Allocated git batch start (first of 17 first-parent commits): 2026-12-13T06:11:14Z (M)
- Landed squash commit `06e132d`: 2026-12-13T06:11:16Z (M; git stores 2026-12-13T01:11:16-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:14:42Z (B)
- Tranche-2 window: 2026-12-13T06:14:37Z-06:16:07Z, seventeen seats zeroed (B); git batch 06:11:14Z-06:11:55Z (M)
- Leader zero-open probes: 2026-12-13T06:16:59Z and 2026-12-13T06:19:38Z, identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T06:22:38Z (D, row-id decode `t_261213062238af7953`)
- This worktree HEAD: `7b204c92` (committer 2026-12-13T06:31:29Z), wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **P** = quoted by the landed payload itself;
**NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T05:44:34Z | D | The row existed by this instant | When git32 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted for git32; git21 quotes BURST404 05:27:32Z -> mirror 05:31:29Z (237 s) -> SEEN+READY 05:57:42Z | B/NIC | The chain form opened the cycle (common audit order); for git21, a 1573 s mirror->READY wait sits inside filed->READY | Any claim, mirror or pulse instant for git32; filed->claim leg stays unpriced |
| E3 | SEEN note (pytest line) | not relayed for git32; the push path posts SEEN then READY as two notes (`burst/supervisor.py:537-538`), sha from `git rev-parse HEAD` (`:532`) | B (form) + M (code) | A SEEN existed before READY by construction on a green suite | The SEEN's own second, pytest tail, agent seconds or model; hence claim-wait vs work split inside filed->READY |
| E4 | SEEN+READY as relayed | **not relayed for git32** — this brief quotes a READY second for 1 of 17 seats (git21 05:57:42Z, validates: 1872 s after its 05:26:30Z filing decode) and a READY sha for 1 of 17 (git21 `ed529710291c`, absent as an object in this clone) | B/NIC | Completeness denominator is 1/17 this cycle (wave263: 22/22 quoted, 16 invalid) | The subject's READY second or sha — both NIC; READY->LANDED is therefore a bound (Derived intervals) |
| E5 | Landed squash commit `06e132d59a94` | 2026-12-13T06:11:16Z | M | The content main carries; 1 file +408; blob `2649fa56` equal at squash and HEAD; subject is 2nd of 17 allocated commits (2 s after batch start 06:11:14Z; 1 unallocated git12 commit interleaved later in the span); filed->squash 1602 s (derived D+M) | The hub READY note's text |
| E6 | Hub LANDED flip (`done_at`), tranche-2 window | 2026-12-13T06:14:42Z | B | Flip instant inside the 06:14:37Z-06:16:07Z window (5 s after window start, 85 s before its end); squash->flip 206 s (derived M+B); filed->LANDED 1808 s (derived D+B) | Per-seat landing order inside the window beyond the brief's stated seconds |
| E7 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (the squash `06e132d`); no FIX named for git32 in this brief; payload CHECK records one suite tail (`studies/git32-wave263-landing-1212.md:393-395`: 5093 passed) | M + B + P | No hold condition fired; no second commit, no FIX relay | A FIX that never reached a commit would leave no git trace (bounded negative) |
| E8 | READY-sha resolvability | No READY sha quoted for git32. Payload READY paragraph names branch `burst/t_2612130544342881a2` @ `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (`studies/git32-wave263-landing-1212.md:400-404`) — git-measured as a Feed commit 2026-12-13T05:46:54Z (140 s after subject filing, ancestor of the landed squash), i.e. the freeze HEAD its own text declares, not a builder commit | M + B + P | Landed-sha identity is proven by blob/ancestor/parent (E5); the freeze-HEAD sha is resolvable but is not builder evidence | The subject's own READY sha text; builder->READY leg (no builder object distinct from the squash in this clone names the row) |
| E9 | Zero-open probes + refill | 06:16:59Z + 06:19:38Z OPEN=0 identical; this row filed 06:22:38Z | B + D | Seat zeroed at +137 s after subject flip; refill row filed 476 s after the flip, 180 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Sweep context | done_at 06:14:42Z in 06:14:37Z-06:16:07Z window (90 s wide); scoped landed >=1306 cycle266 | B | This flip was one of seventeen seat-zeroing landings in the same sweep | Why the sweep ran at 06:11:14Z (snapshot cutoff NIC, F3) |

## Derived intervals — subject row (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> batch start | 05:44:34Z -> 06:11:14Z | **1600** |
| batch start -> landed squash commit | 06:11:14Z -> 06:11:16Z | **2** |
| filed -> landed squash commit | 05:44:34Z -> 06:11:16Z | **1602** |
| landed squash commit -> hub LANDED | 06:11:16Z -> 06:14:42Z | **206** |
| filed -> LANDED (total) | 05:44:34Z -> 06:14:42Z | **1808** |
| LANDED -> probe 1 / probe 2 | 06:14:42Z -> 06:16:59Z / 06:19:38Z | **137 / 296** |
| probe 1 -> probe 2 | 06:16:59Z -> 06:19:38Z | **159** |
| probe 2 -> this row filed | 06:19:38Z -> 06:22:38Z | **180** |
| LANDED -> this row filed | 06:14:42Z -> 06:22:38Z | **476** |

Because no READY second was relayed for git32 (E4), the subject's true
READY->LANDED has no point value this cycle. Bounding READY inside
[filed, squash] (READY precedes the lander's squash) gives
**READY->LANDED ∈ [206 s, 1808 s]**, width 1602 s — exactly the
filed->squash span. Inside that bound, batch-wait and flip legs are
git-anchored at their ends: batch start precedes the squash by 2 s and the
flip follows it by 206 s (E5, E6). The one seat with a full clock chain this
cycle, git21, prices READY->LANDED as a point: READY 05:57:42Z -> commit
06:11:45Z = 843 s, commit -> done 06:15:53Z = 248 s, total 1091 s — and its
READY->commit share (77.3%) is the shape the subject's bound cannot see.

## Cohort — the seventeen stated rows of cycle266 tranche-2 (hub seconds B; git seconds M; filed D)

Relay completeness this cycle: **17/17 done seconds quoted, 1/17 READY
seconds quoted (git21, validates), 1/17 READY shas quoted (git21, object
absent)**. No pooled READY->LANDED statistic is possible for the cohort; the
only point-valued READY->LANDED is git21's 1091 s. Commit order and done
order are the same sequence (17/17 positions, 0 inversions): done span 90 s,
commit span 41 s, span difference +49 s. Commit->done over all 17: median
247 s, range 203 s-252 s, rising along the batch (first 3: 203 s/206 s/209 s;
last 9: 247 s-252 s) as the hub flip queue drains slower per commit than the
2.4 s commit spacing. Filed->commit for the sixteen fill22c seats clusters
at 1595 s-1664 s (filings 05:44:05Z-05:44:39Z, a 34 s span); git21 is the
named outlier cohort (filed 05:26:30Z, BURST404/mirror chain, filed->commit
2715 s) and is excluded from the cluster range, not from the table.

| Pos | Seat | filed (D) | commit (M) | LANDED (B) | filed->commit | commit->done | filed->done |
|---|---|---|---|---|---|---|---|
| 1 | git42 | 05:44:39Z | 06:11:14Z | 06:14:37Z | 1595 s | 203 s | 1798 s |
| 2 | **git32 (subject)** | **05:44:34Z** | **06:11:16Z** | **06:14:42Z** | **1602 s** | **206 s** | **1808 s** |
| 3 | git15 | 05:44:08Z | 06:11:18Z | 06:14:47Z | 1630 s | 209 s | 1839 s |
| 4 | git23 | 05:44:19Z | 06:11:21Z | 06:15:20Z | 1622 s | 239 s | 1861 s |
| 5 | git33 | 05:44:35Z | 06:11:25Z | 06:15:29Z | 1610 s | 244 s | 1854 s |
| 6 | git30 | 05:44:31Z | 06:11:27Z | 06:15:32Z | 1616 s | 245 s | 1861 s |
| 7 | git35 | 05:44:37Z | 06:11:29Z | 06:15:36Z | 1612 s | 247 s | 1859 s |
| 8 | git14 | 05:44:06Z | 06:11:32Z | 06:15:39Z | 1646 s | 247 s | 1893 s |
| 9 | git16 | 05:44:09Z | 06:11:34Z | 06:15:41Z | 1645 s | 247 s | 1892 s |
| 10 | git19 | 05:44:14Z | 06:11:39Z | 06:15:48Z | 1645 s | 249 s | 1894 s |
| 11 | git17 | 05:44:11Z | 06:11:41Z | 06:15:50Z | 1650 s | 249 s | 1899 s |
| 12 | git21 [fill1l] | 05:26:30Z | 06:11:45Z | 06:15:53Z | 2715 s | 248 s | 2963 s |
| 13 | git20 | 05:44:16Z | 06:11:47Z | 06:15:55Z | 1651 s | 248 s | 1899 s |
| 14 | git13 | 05:44:05Z | 06:11:49Z | 06:15:58Z | 1664 s | 249 s | 1913 s |
| 15 | git27 | 05:44:26Z | 06:11:51Z | 06:16:01Z | 1645 s | 250 s | 1895 s |
| 16 | git25 | 05:44:23Z | 06:11:53Z | 06:16:04Z | 1650 s | 251 s | 1901 s |
| 17 | git22 | 05:44:18Z | 06:11:55Z | 06:16:07Z | 1657 s | 252 s | 1909 s |

All instants are 2026-12-13. Table order is git commit order (hub done order
identical). One unallocated first-parent commit (git12 wave263, 06:11:37Z)
sits inside the batch span between positions 9 and 10; it is not allocated
to this tranche and is named here only so the span is replayable.

## Findings

1. **Relay completeness collapsed: 1/17 READY seconds, 1/17 shas.** In
   wave263 this seat's brief quoted 22/22 SEEN+READY seconds (16 invalid:
   predecessor seconds predating filing,
   `studies/git32-wave263-landing-1212.md:181-187`). This cycle the same
   allocation form quotes done seconds for all 17 but a READY second for
   git21 alone — and that one validates and prices a point READY->LANDED
   (1091 s = 843 s + 248 s). The writer fixed the invalid-second fault by
   omitting the field, which trades a detectable error for silent NIC:
   no downstream statistic can now distinguish "READY at filed+100 s" from
   "READY at squash" for 16 of 17 seats (E4, cohort).

2. **The drain is order-exact and batch-shaped.** 17 commits in 41 s
   (~2.4 s apart), 17 flips in 90 s, 0 inversions, span difference +49 s.
   Commit->done rises 203 s -> 252 s along the batch (median 247 s) because
   the flip queue accepts ~5.3 s/commit against 2.4 s/commit fed. The
   subject's 206 s is second-lowest purely by position (2nd commit), not by
   seat speed; quoting it as per-seat landing speed would repeat the
   wave263 F2 error in a new form (E5, E6, cohort).

3. **Filed->commit is a filing-cluster artefact, git21 excepted.** Sixteen
   fill22c rows were filed inside 34 s (05:44:05Z-05:44:39Z) and land
   1595 s-1664 s later; git21, filed 18 min earlier through a BURST404 ->
   BRIEF-MIRROR (237 s) -> READY chain, lands at 2715 s. The cluster says
   the seats were released together and the lander snapshot cut together —
   it does not rank seat work, whose split inside filed->READY is NIC (E2).

4. **Freeze-HEAD sha is not a builder sha, and the payload now proves the
   distinction is load-bearing.** The subject payload's READY paragraph
   names `068963b1…`; git shows that object is a Feed commit timestamped
   140 s after filing, ancestor of the squash — the freeze HEAD the
   paragraph itself declares (`studies/git32-wave263-landing-1212.md:400-402`).
   Treating it as the READY sha would price a builder->READY leg from a
   commit that predates the seat's work. The only quoted READY sha this
   cycle (git21 `ed529710291c`) is likewise absent as an object in this
   clone (E8, E4).

5. **First-try, on three legs — with no builder object in this clone.**
   Exactly one `--all --grep` hit names the subject row (the squash
   `06e132d`); the landed payload records a single suite tail (5093 passed,
   `studies/git32-wave263-landing-1212.md:393-395`) and no FIX restatement;
   this brief names no FIX round for any of the 17 seats. The land gate's
   newest-READY rule (`superleader/land_gate.py:110,134-137`) is the standing
   form behind the "no FIX after READY" reading (E7).

6. **Probe->refill stays fast and split-provable.** Subject LANDED->probe-1
   is +137 s, probe-1->probe-2 +159 s, probe-2->this-row-filed +180 s, total
   refill +476 s (wave263 subject: +530 s). Probes agree (OPEN=0), so no leg
   hides a queue stage this cycle — but only the split proves that (E9).
   Eighth-plus consecutive cut on this seat reporting the SEEN/READY relay
   gap (E2-E4); the form changed (omission instead of stale seconds), the
   loss did not.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave / a wrong number prevented;
**D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — restore the READY denominator in the allocation writer: quote every seat's own SEEN+READY second and READY sha (17/17), assert READY >= filed against the row-id decode, and print `INVALID` beside failures instead of omitting the field.** This cycle omission replaced the wave263 stale-second fault: 1/17 quoted, so 16 seats carry bounds instead of points and no completeness check can fire. The assert is one comparison the writer already encodes; the quote is a field the hub already posts (`burst/supervisor.py:537-538`) (F1, E4). | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Print the three legs (READY->batch-start, in-batch offset, commit->done) beside any READY->LANDED, and retire commit->done as a per-seat speed.** Commit->done rose 203 s -> 252 s along a 41 s batch purely from queue geometry (subject 206 s by position 2); READY->commit is point-valued only where READY is quoted (git21: 843 s of 1091 s) (F2, F3). | 5 | 5 | 5 | 4 | 3 | **22** |
| 3 | **Name the sha class wherever a sha is quoted: builder sha vs freeze-HEAD sha vs landed sha — and keep the builder object reachable from the landed clone.** The subject payload's `068963b1…` is a Feed commit 140 s after filing (freeze HEAD), git21's relayed `ed529710291c…` is absent here; quoting either as builder evidence prices a leg that does not exist (F4, E8). | 4 | 5 | 5 | 4 | 3 | **21** |
| 4 | **Split cohorts before quoting filed->* legs: the 34 s filing cluster (1595 s-1664 s) vs the BURST404/mirror outlier git21 (2715 s, READY validated).** One pooled filed->commit median would misstate both cohorts (F3). | 4 | 4 | 5 | 4 | 4 | **21** |
| 5 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle +137 s then +180 s (total +476 s, vs wave263's +530 s) — neither leg hides a queue stage, and only the split proves that (F6). | 3 | 4 | 5 | 4 | 3 | **19** |

**Winner: lesson 1 first — quote READY 17/17 with the READY >= filed assert
printing INVALID, never omission.** First executable step: in the writer
that emits per-seat allocation lines, emit the hub READY second + sha per
seat, decode each row-id filing instant, and on failure print `INVALID
relayed READY <second> predates filing <decode> by <delta> s` and exclude
the row from pooled READY->LANDED while still landing its git legs. Red
first: this cycle's shape (16 of 17 seats with no READY field) must fail a
completeness assert (`quoted < 17/17`), and wave263's shape (predecessor
second on a successor row) must print `INVALID`, never a naive point value.
Lesson 2 lands in the same change (print batch legs). This study itself is
evidence, not shipped gain (C14): the gain is the next wave measured with
complete, validated seconds, on weeks no test here saw.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill17 brief allocation: git32 subject `t_2612130544342881a2` done 06:14:42Z; tranche-2 window 06:14:37Z-06:16:07Z; probes 06:16:59Z + 06:19:38Z identical OPEN=0; scoped landed >=1306 cycle266; all 17 allocations with row ids and done seconds, git21 parenthetical (BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`) | 2026-12-13 | data (0d) | E2, E4, E6, E9, E10; cohort table |
| S2 | Landed squash `06e132d59a94449e14fd73e0cddb4ca89677d90f` (`git show -s`, `--stat`, blob id, `merge-base --is-ancestor` exit 0, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F2, F5 |
| S3 | Landed payload `studies/git32-wave263-landing-1212.md` (the file the subject row wrote; landed by `06e132d`; suite tail `:393-395`, READY paragraph `:400-404`) | 2026-12-13 | tool (0d) | Subject identity, E7, E8, F4, F5 |
| S4 | Batch replay this run: `git log --first-parent` allocated batch 2026-12-13T06:11:14Z-06:11:55Z = 17 commits, one file each, subject 2nd at 06:11:16Z, 1 unallocated interleaved (git12 06:11:37Z); commit seconds for all 17 subjects | 2026-12-13 | tool/git (0d) | Freezes; cohort commit column; F2, F3 |
| S5 | `burst/supervisor.py:102-106,532,537-538` (last commit 2026-12-12) — `notes_of` drops `at`; push path takes sha from `git rev-parse HEAD`, posts SEEN then READY as two notes | 2026-12-12 | method (1d) | E2, E3, E4 tiering; F1, F6 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9; every filed instant |
| S7 | `superleader/land_gate.py:110,134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E7, F5 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git32-wave263-landing-1212.md` predecessor cut (landed 2026-12-13 as `06e132d`): 22/22 relayed seconds with 16 invalid, bound form for READY->LANDED (:168-177), cohort method | 2026-12-13 | tool (0d) | F1 contrast; bound form; E4 denominator history |
| S10 | `studies/git34-wave266-landing-1212.md` (2026-12-13, landed commit `53716bf`) — sibling tranche-1 audit: cohort split before lags, builder-sha absence, two-leg READY->LANDED | 2026-12-13 | tool (0d) | Form precedent; F2, F4 contrast |
| S11 | `datetime` stdlib — leg decomposition, medians and span arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, cohort stats, F1-F3 |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per
the brief.

## Risks

- Hub instants (done seconds, probes, scoped landed, git21 chain) are
  brief-relayed (tier B), never read from a live board this run; every hub
  leg inherits that tier. The filing decode catches relays that predate
  filing, but this cycle only one READY second was relayed to check.
- Filing instants rest on the row-id decode (S6); every age leg inherits it.
- The SEEN second and the claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE legs
  are NIC for git32 (E2, E3): its filed->READY leg cannot be split into
  pickup wait vs seat work from any record this seat can read, and its
  READY->LANDED is a bound [206 s, 1808 s] because no READY second was
  relayed (E4).
- The READY sha text for git32 is NIC (E8); the payload's named sha is the
  freeze HEAD, and the cycle's one relayed sha (git21) is absent as an
  object. Builder->READY cannot be priced this cycle (no builder object in
  this clone); git-anchored legs are batch-start->squash (M),
  squash->flip (M+B) and their sum inside the bound.
- "First-try" (F5) is a no-FIX-evidence claim over stores this seat can
  read; a FIX with no commit and no brief relay would be invisible.
- The sweep snapshot cutoff (why 06:11:14Z) is NIC (F2); no cause is
  asserted for the batch start instant.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; `git status --porcelain` shows it plus this file.

## FILES

studies/git32-wave266b-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave266b-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave266b-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130544342881a2 --oneline` (1 line: the squash `06e132d`); `git rev-parse 06e132d:studies/git32-wave263-landing-1212.md` == `git rev-parse HEAD:studies/git32-wave263-landing-1212.md`; `git merge-base --is-ancestor 06e132d HEAD` (exit 0)

## CHECK output (measured, not claimed; filled after the checker run, counts restated on the committed file)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave266b-landing-1212.md
39
# >= 5 dated sources verified (checker run; count restated after this block filled)

$ python3 tools/study_freshness_check.py studies/git32-wave266b-landing-1212.md
studies/git32-wave266b-landing-1212.md: dated=22 oldest=2026-12-09 reference=2026-12-13
# exit 0 (checker run)

$ git log --all --grep=t_2612130544342881a2 --oneline
06e132d SL-GOAL study git32-wave263-landing-1212 [fill22c] (burst agent git32, row t_2612130544342881a2)
# exactly one commit names the subject row: the landed squash -> no FIX round in evidence (E7)

$ git rev-parse <06e132d|HEAD>:studies/git32-wave263-landing-1212.md (two rev-parses)
2649fa566482ae778091e56a46cd1b0ed15f1719
2649fa566482ae778091e56a46cd1b0ed15f1719
# blob-equal at squash and HEAD (E5); merge-base --is-ancestor 06e132d HEAD exit 0

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 69.03s (0:01:09)
# exit 0 (checker run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213062238af7953` @ `7b204c92b2fc3cfe3efba6d22895582a66932f81` (HEAD at this row's freeze; this worktree's only staged file will be `studies/git32-wave266b-landing-1212.md`).
Subject landed sha `06e132d59a94449e14fd73e0cddb4ca89677d90f` (git-measured,
ancestor of HEAD, blob-equal to HEAD). The pre-existing `opencode.json`
modification is harness-written environment config present before this
row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git32-wave266b-landing-1212.md (new — this file only)
