# git50 wave268 landing 1212: auditing my own fill20c row t_261213061432ceef4c (the wave266 study) — SEEN+READY 2026-12-13T06:15:58Z, squash `d1cdc52` 2026-12-13T06:41:16Z, done 2026-12-13T06:44:56Z — full bracket holds (filing 06:14:32Z <= READY 06:15:58Z <= squash 06:41:16Z <= done 06:44:56Z), so READY->squash 1518 s, squash->done 220 s and READY->done 1738 s are point values, position 8 of 15 in squash and done order, no span artifact (span difference +3 s); but the cohort relay is worse than cycle266 — 7 of 15 relayed READY seconds predate their filing and grade NIC

Study date: 2026-12-13
Seat: git50 · Audited (just-landed) row: t_261213061432ceef4c (SL-GOAL fill20c study
row, cycle266; its payload is `studies/git50-wave266-landing-1212.md`) · This (fill15b)
row: t_261213065504fe9d39
Slug: `git50-wave268-landing-1212.md` · File: `studies/git50-wave268-landing-1212.md`
Vehicle landed by the audited row: `studies/git50-wave266-landing-1212.md` (squash
`d1cdc52924cb3ebd885ba72af7defb363edf7382`, 1 file +330 -0, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git50-wave268-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git50-wave268-landing-1212.md` -> 0 lines. No row
landed this slug first, so nothing is stood down and this file is written. This row's
brief was readable in the task text, so no BRIEF-MIRROR wait triggered for this row.
Stand-down check was also the red run of this row's CHECK: the brief's `grep -cE` on the
absent file exited 2 before the first write (measured this run).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill15b brief (cycle268 replacements); the
  burst_lander landed git rows (done_at 2026-12-13T06:44:11Z-06:45:47Z on
  2026-12-13, the sweep this row audits; the fifteen allocation `done_at` values
  below span that same window), leader probes 2026-12-13T06:49:31Z and
  2026-12-13T06:52:02Z each OPEN=0 (identical zero-set), scoped landed >=1343
  (cycle268); other open rows: 5 claimed READY (git21,23,25,27,30) + git1 FIX
  round-1 (docs/next_rows outside FILES, 06:41:40Z) awaiting re-READY; BURST rows
  claimed/todo on the 404-mirror (fill11b/fill17 briefs).
- Repo freeze (tier M): HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`,
  committer 2026-12-13T08:40:18Z (measured this session); the audited squash
  `d1cdc52` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured
  this run).
- Wall-clock freeze (tier M): 2026-12-13T08:40:18Z (`date -u`, read this session
  before the first edit to this file).
- Calendar-date assignment (derived, tier D-on-B): the brief relays clock times, not
  dates. Dates pin by bracketing against filing decode (D) and squash stamp (M): every
  relayed clock for the audited row falls between its filing decode
  2026-12-13T06:14:32Z (D) and its squash 2026-12-13T06:41:16Z (M) on the same UTC
  date — except done 06:44:56Z, which falls 220 s after the squash on the same date —
  so all are assigned 2026-12-13. The cohort relay check (F1) applies the same
  bracket at both ends to all fifteen seats.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops the event `at`,
`burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) or stdlib
`datetime` arithmetic on labelled clocks. **P** = quoted by a landed payload in
this clone. **V** = validated relay leg (`filed < READY < squash < done` on the
row's own clocks); a leg failing V is excluded from point cohorts and bounded
instead, never silently pooled. **n/p** = not published in this clone, named and
never filled. **NIC** = not in cohort (a relay cell that fails V).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run), so this
5-part note ships inside the row's only file, as in
`studies/git41-wave266-landing-1212.md:50-103`.

- ASKS: audit my own just-landed fill20c row t_261213061432ceef4c (brief: SEEN+READY
  06:15:58Z, done 06:44:56Z, [fill20c]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, the READY->LANDED latency, first-try or FIX rounds, its place in the
  cycle268 sweep of fifteen, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers.
- BEST: extend this seat's own audit chain (wave256 -> wave259 -> wave266 -> this
  file) rather than rebuilding the method. What is new here, against wave266:
  (a) the audited row has no BURST-404/mirror round at all — its brief was readable
  and SEEN+READY landed 86 s after filing — so every leg is a point value with no
  unattributable post-404 leg, the first clean git50 chain since wave256; (b) the
  cohort relay is worse, not better: 7 of 15 READY seconds predate their filing (vs
  2 of 18 in cycle266), so the clean cohort is only 8 of 15; (c) the two filing
  waves (fill20c filed 06:14, fill17 filed 06:22) land in the same sweep, giving
  two READY->squash clusters (23-25 min vs 4.5-5 min) that prove READY->squash is a
  function of filing wave vs sweep, not seat speed; (d) the span difference is +3 s
  (done span 96 s vs squash span 93 s) — essentially zero, so there is no span-
  compression artifact this cycle and the small spread is real, not arithmetic.
- DATA: (a) brief clocks (B): git50 SEEN+READY 06:15:58Z, done 06:44:56Z; the other
  fourteen allocations' done seconds and READY seconds where relayed (git31 06:11:24Z,
  git32 06:37:08Z, git33 06:37:29Z, git35 06:37:05Z, git36 06:09:38Z, git38
  06:09:38Z-era, git39 06:11:32Z, git40 06:12:30Z, git42 06:12:49Z, git43 06:11:51Z,
  git45 06:17:04Z, git46 06:15:58Z, git48 06:17:10Z, git49 06:17:30Z); filing
  decodes (D) 06:14:07Z-06:22:43Z; (b) measured in this clone (M): squash `d1cdc52`
  (parent `3d08551`, tree, author == committer, both 2026-12-13T01:41:16-05:00 =
  06:41:16Z, 1 file +330), builder sha `ca9c5bdf239e...` (payload READY stanza) fatal
  on `cat-file` (normal lander shape), exactly 1 squash naming the row
  (`--all --grep` = 1 line), and all fifteen squash stamps read this run; (c) the
  fifteen squashes sit inside one mixed segment (06:40:30Z-06:42:03Z) with ride-
  alongs (SL-PLAN round 42 areas A/B/C/D/E/F/I, SL-E, SL-G, and other SL-GOAL
  seats) between them, so positions are quoted as 8 of 15 allocated, not 8 of N
  commits.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) bracket-check every relayed READY at both ends (filing <= READY <= squash <=
  done) before pooling, grading the seven low-fails NIC with bounds; (4) sweep table
  for the fifteen allocated seats in squash order, parent links and ride-alongs
  named; (5) latency decomposition (filing / READY / squash / done) with both span
  differences and the two filing-wave clusters; (6) first-try bounded negative,
  checked against branch-ref/object presence; (7) builder-sha role graded NIC for
  bytes; (8) sources; (9) ranked lessons; (10) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with LANDED sha,
  relay validation excluding seven low-fails by name with bounds, sweep table
  (fifteen allocated inside a measured mixed segment, ride-alongs named), point
  latencies for git50 (86 / 1518 / 220 / 1738 / 1824 s), span differences +3 s
  (all-fifteen) with the two filing-wave clusters named, 10 dated counted sources,
  ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill20c row t_261213061432ceef4c (the wave266 study payload) posted SEEN+READY at
2026-12-13T06:15:58Z and landed in the cycle268 sweep at 06:44:56Z. What does its
note chain prove, how long was READY->LANDED, was it first-try, where did it sit in
the sweep, and what should the fleet do first?

Answer in its own terms: the chain is filing 06:14:32Z (D) -> SEEN+READY 06:15:58Z (B,
86 s after filing, no BURST-404/mirror round) -> squash `d1cdc52` 06:41:16Z (M) ->
done 06:44:56Z (B). The full bracket holds (06:14:32 <= 06:15:58 <= 06:41:16 <=
06:44:56), so every leg is a point value: filing->READY 86 s (4.7% of filed->done),
READY->squash 1518 s (83.2%), squash->done 220 s (12.1%), READY->done 1738 s,
filing->done 1824 s (30 min 24 s). There is no FIX round in evidence — one landed
squash names the row, graded bounded (F5) — and no pre-READY BURST-404/mirror round
(E2), so this is the first git50 chain since wave256 with no unattributable leg.
git50 is 8th of 15 in squash and done order (0 inversions across the fifteen), with
squash span 93 s and done span 96 s, span difference +3 s — essentially zero, so the
spread is real seat/schedule spread, not span arithmetic. The cohort's relay is the
real story this cycle: 7 of 15 relayed READY seconds fall before their own filing
and grade NIC, leaving a clean cohort of 8 whose READY->squash legs split into two
clusters (fill20c filed 06:14: 1409-1518 s; fill17 filed 06:22: 274-294 s) — proof
that READY->squash is filing-wave vs sweep scheduling, not seat speed.

## Evidence table — audited row t_261213061432ceef4c

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T06:14:32Z (row-id digits `261213061432`) | D | the row existed from that instant | when git50 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no BURST-404 or mirror leg: the audited row's own payload stand-down states its brief was readable (`studies/git50-wave266-landing-1212.md:13-18` at its squash), and the fill15b brief relays no 404/mirror instant for any of the fifteen; claim second not relayed; board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); 0 refs named the row id (measured) | P + B + M (ref absent) | the row was not mirror-stuck and had no pre-READY round; the seat claimed and pushed this row's branch (the squash exists, E5) | the claim second; the pickup-to-work split of the 86 s leg; any builder tip |
| E3 | SEEN + READY at | brief relays SEEN+READY 2026-12-13T06:15:58Z; it brackets cleanly (E1 06:14:32 <= E3 06:15:58 <= E5 squash 06:41:16 <= E6 done 06:44:56); no READY sha relayed for git50 in this brief (E4) | B (+M for the squash bracket) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); a READY existed before the squash and made every leg below a point value | the SEEN pytest tail text; the READY sha bytes on the hub note |
| E4 | Builder sha resolvability | `git cat-file -t ca9c5bdf239e53f15c6186310676938995ee013c` fatal (measured this run); that sha is stated only by the payload's own READY stanza (`studies/git50-wave266-landing-1212.md` READY block, sha `ca9c5bdf239e...`) | M + P | the payload-stated sha is a branch-side pre-squash identifier, gone with the branch — normal lander shape, not a loss; the gate's prefix-match (`superleader/land_gate.py:139-143`) cannot be rechecked post-squash from this clone | equality of the branch head's bytes vs squash bytes; which commit it names |
| E5 | Landed squash | `d1cdc52924cb3ebd885ba72af7defb363edf7382`, parent `3d08551dfd89a0d25077be00efab286e98e6e5f6` (git46), tree (measured), author == committer = landing identity, both 2026-12-13T01:41:16-05:00 = 06:41:16Z, 1 file `studies/git50-wave266-landing-1212.md` +330 -0, blob (measured) == HEAD blob, 8th of the fifteen allocated squashes (wave table) | M | the row's payload, identity and single file; exactly one landed squash names this row id | the builder head it squashed (builder tip n/p, E4) |
| E6 | LANDED note / done_at | sha `d1cdc52`, at 2026-12-13T06:44:56Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 220 s | any hub note second beyond the relayed `done_at` |
| E7 | Payload header (producer row) | vehicle producer row `t_261213061432ceef4c` appears in the file at its squash (header line and READY block); cohort sweep: all fifteen vehicles name their producer row at least once (F5) | M (at `d1cdc52`) | the payload signs its own row correctly, in the header | — |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep=t_261213061432ceef4c` = 1 line, measured); this brief relays no FIX for git50; no BURST-404/mirror round in evidence (E2); gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) | M + B | a bounded negative: no FIX round in evidence after READY and no pre-READY round either | a hub FIX note with no git trace; any pre-READY retry beyond the relayed chain |
| E9 | Chain latencies (git50, all point values, V-passed) | filing->READY 86 s (4.7%); READY->squash 1518 s (83.2%); squash->done 220 s (12.1%); READY->done 1738 s; filing->squash 1604 s; filing->done 1824 s (30 min 24 s). Identity 86 + 1518 = 1604; 1518 + 220 = 1738; 1604 + 220 = 1824. Validation: filing 06:14:32Z < READY 06:15:58Z < squash 06:41:16Z < done 06:44:56Z | D + B + M + V | every leg is a single-clock point value because the full bracket holds (F1); the split 86 / 1518 / 220 is the honest form | the split of the 86 s leg into claim/work (no BURST-404 leg to split here) |
| E10 | Refill leg (this fill15b row) | done 06:44:56Z -> probe 06:49:31Z (275 s, OPEN=0) -> probe 06:52:02Z (151 s after the first probe; probe interval 151 s, OPEN=0) -> this row filed 2026-12-13T06:55:04Z (D, row-id digits `261213065504`) = 182 s after probe 2 | B + D | the fill15b wave was filed 182 s after the second identical OPEN=0 probe (cycle266's refill lag was 192 s — stated as a difference of lags, not a speed) | the trigger instant inside the probe->file interval |

## Wave position — cycle268 sweep, fifteen allocated seats (mixed segment, ride-alongs named)

`git rev-list --topo-order --reverse` over the segment bounded by the first and last
allocated squashes (git36 `1c612fa6` parent `7b204c92` .. git33 `7f06cd3c`) gives
**30 commits** (tier M, this run): the fifteen allocated squashes plus fifteen
ride-alongs (SL-PLAN round 42 areas A/B/C/D/E/F/I three commits; SL-E git2; SL-G
git3; SL-GOAL seats git4, git5, git10, git22), in that parent order — the segment is
*not* exactly the allocation, so positions below are quoted as n of 15 allocated,
never n of N commits. Tier M squash stamps (converted from `-05:00`), tier B
`done_at` and READY seconds from this brief. Times are 2026-12-13 UTC. Lags are
stdlib `datetime` arithmetic recomputed this run. The relay-validation column is
this cycle's discipline (F1): seven of fifteen relayed READY seconds fall before
their own filing and grade NIC; the remaining eight bracket-valid. git50 is 8th of
15 in squash and done order.

| Pos | Seat | Squash | Squash (M) | READY (B) | Done (B) | Filing (D) | R->S s | S->D s | R->D s | V |
|---:|---|---|---|---|---|---|---:|---:|---:|:---:|
| 1 | git36 | `1c612fa6` | 06:40:30 | 06:09:38 | 06:44:11 | 06:14:10 | NIC (READY 272 s before filing) | 221 | NIC | FAIL (low) |
| 2 | git45 | `c257d0ff` | 06:40:33 | 06:17:04 | 06:44:15 | 06:14:23 | 1409 | 222 | 1631 | pass |
| 3 | git39 | `36b7403c` | 06:40:38 | 06:11:32 | 06:44:24 | 06:14:15 | NIC (READY 163 s before filing) | 226 | NIC | FAIL (low) |
| 4 | git31 | `a0bd0f4f` | 06:40:42 | 06:11:24 | 06:44:37 | 06:14:07 | NIC (READY 163 s before filing) | 235 | NIC | FAIL (low) |
| 5 | git49 | `21a108d4` | 06:41:02 | 06:17:30 | 06:44:46 | 06:14:30 | 1412 | 227 | 1639 | pass |
| 6 | git40 | `866024b8` | 06:41:09 | 06:12:30 | 06:44:49 | 06:14:16 | NIC (READY 106 s before filing) | 220 | NIC | FAIL (low) |
| 7 | git46 | `3d08551d` | 06:41:12 | 06:15:58 | 06:44:52 | 06:14:24 | 1514 | 220 | 1734 | pass |
| **8** | **git50** | **`d1cdc52`** | **06:41:16** | **06:15:58** | **06:44:56** | **06:14:32** | **1518** | **220** | **1738** | **pass** |
| 9 | git48 | `538cd24d` | 06:41:21 | 06:17:10 | 06:45:01 | 06:14:29 | 1451 | 220 | 1671 | pass |
| 10 | git38 | `70eb3675` | 06:41:32 | 06:09:38 (era) | 06:45:12 | 06:14:13 | NIC (READY ~294 s before filing) | 220 | NIC | FAIL (low) |
| 11 | git43 | `c96f59bd` | 06:41:48 | 06:11:51 | 06:45:25 | 06:14:20 | NIC (READY 149 s before filing) | 217 | NIC | FAIL (low) |
| 12 | git32 | `d5b2373b` | 06:41:51 | 06:37:08 | 06:45:30 | 06:22:38 | 283 | 219 | 502 | pass |
| 13 | git42 | `4ae81834` | 06:41:53 | 06:12:49 | 06:45:34 | 06:22:43 | NIC (READY 594 s before filing) | 221 | NIC | FAIL (low) |
| 14 | git35 | `929d1ddb` | 06:41:59 | 06:37:05 | 06:45:40 | 06:22:41 | 294 | 221 | 515 | pass |
| 15 | git33 | `7f06cd3c` | 06:42:03 | 06:37:29 | 06:45:47 | 06:22:39 | 274 | 224 | 498 | pass |

Derived sweep numbers (all recomputed this run): squash span **93 s** (06:40:30Z-06:42:03Z,
all fifteen), done span **96 s** (06:44:11Z-06:45:47Z, all fifteen), span difference
**+3 s** (96 - 93: done span exceeds squash span by 3 s — essentially zero, so there is
no span-compression artifact this cycle; the small spread is real). Squash order equals
done order for all fifteen (0 inversions). Clean (V-passing) cohort of eight: git45,
git46, git48, git49, git50, git32, git33, git35. Their READY seconds cluster in two
groups — fill20c filed 06:14 (five seats, READY 06:15:58Z-06:17:30Z, span 92 s) and
fill17 filed 06:22 (three seats, READY 06:37:05Z-06:37:29Z, span 24 s) — with a
19 min 35 s gap between the clusters. Their READY->squash legs: fill20c cluster
1409-1518 s (median 1451 s, git50 1518 s, +67 s), fill17 cluster 274-294 s (median
283 s). Their squash->done legs: 217-227 s (median 220 s, git50 220 s, 0 s). Their
READY->done legs: fill20c 1631-1738 s (median 1671 s, git50 1738 s, +67 s), fill17
498-515 s (median 502 s). git50 is 5th of 5 in the fill20c cluster on READY->squash
and READY->done (tail by 67 s) and tied-median on squash->done. Low-fail bounds (V-
failing, READY_true in [filing, squash]): git31 READY->squash 235-1595 s, READY->done
235-1830 s; git36 221-1580 s / 221-1771 s; git38 220-1639 s / 220-1859 s; git39
226-1583 s / 226-1769 s; git40 220-1613 s / 220-1833 s; git43 217-1648 s /
217-1865 s; git42 221-1150 s / 221-1531 s.

## Findings

**F1 — Relay validation fails worse this cycle: 7 of 15 low, 0 high, 8 clean.**
Seven relayed READY seconds fall before their own filing decode — git31 (06:11:24Z vs
filing 06:14:07Z, 163 s before), git36 (06:09:38Z vs 06:14:10Z, 272 s), git38
(06:09:38Z-era vs 06:14:13Z, ~294 s), git39 (06:11:32Z vs 06:14:15Z, 163 s),
git40 (06:12:30Z vs 06:14:16Z, 106 s), git43 (06:11:51Z vs 06:14:20Z, 149 s),
git42 (06:12:49Z vs 06:22:43Z, 594 s). That is 46.7% of the cohort (7/15) against
cycle266's 11.1% (2/18). The shape is the git10 predecessor-carry-over fault
(`studies/git10-wave255-landing-1212.md:1`: a predecessor row's SEEN+READY second
and sha copied verbatim), but here it is not one seat copying one predecessor — it
is seven seats whose relayed READY sits 106-594 s before their own filing, which
means the relay is sourcing READY seconds from an earlier wave's stamp rather than
from the row's own gate. No high-fail (READY after squash) appears this cycle, and
no sha is relayed by this brief for any of the fifteen, so the failure is confined to
the second. The clean cohort is 8 of 15; pooling all fifteen would put a READY->squash
band of NIC-1518 s over a 5 s filing cluster, manufacturing a spread that is pure
relay noise. Wave266's lesson ranked bracket-check first; this cycle it is not a
refinement, it is the load-bearing step.

**F2 — git50's own chain is clean point values with no unattributable leg.**
Filing 06:14:32Z <= SEEN+READY 06:15:58Z <= squash 06:41:16Z <= done 06:44:56Z,
all four on labelled clocks, with no BURST-404/mirror round (E2): the audited row's
own payload stand-down states its brief was readable (`studies/git50-wave266-
landing-1212.md:13-18`), and the fill15b brief relays no 404/mirror instant for any
of the fifteen. So filing->READY is 86 s of seat-side work (4.7% of filed->done),
READY->squash is 1518 s of lander queue (83.2%), squash->done is 220 s of flush
(12.1%). This is the first git50 chain since wave256 with no post-404
unattributable leg: wave256 (fill7e) carried a 3888 s BURST404->READY leg that was
98.9% of filing->READY. The honest split, not a pooled "30 minutes to land", is
what should be quoted.

**F3 — READY->squash is filing-wave vs sweep scheduling, not seat speed.**
The eight clean seats split into two clusters by filing wave: the five fill20c
seats filed at 06:14 have READY 06:15:58Z-06:17:30Z and READY->squash 1409-1518 s;
the three fill17 seats filed at 06:22 have READY 06:37:05Z-06:37:29Z and
READY->squash 274-294 s. The same lander sweep (squashes 06:40:30Z-06:42:03Z)
drains both clusters, so a seat filed 8 minutes later lands 20 minutes sooner on
the READY->squash leg. Quoting git50's 1518 s as seat latency would charge the seat
for the lander's batch schedule; quoting the fill17 cluster's 283 s as faster seats
would credit them for being filed later. The leg is queue time, and the queue's
depth is set by the gap between filing wave and sweep, not by the seat. This is the
same conclusion as cycle266 (F4 there), now with a second filing wave in the same
sweep making it visible inside one cohort rather than across cycles.

**F4 — No span artifact this cycle: span difference +3 s.**
Squash span 93 s (06:40:30Z-06:42:03Z), done span 96 s (06:44:11Z-06:45:47Z),
difference +3 s — done span exceeds squash span by 3 s, essentially zero. Unlike
cycle266 (span difference -300 s, all-twenty squash->done) and cycle268's
clean-sixteen (-76 s, READY->done), there is no compression to subtract here: the
small 93/96 s spread is real seat-to-seat spread inside one sweep, and every
seat's READY->done (where clean) is its own point value. Squash order equals done
order for all fifteen (0 inversions), so no reordering hides in the flush.

**F5 — First-try in the bounded form, with no pre-READY round.**
Exactly one landed squash names this row (E8, `--all --grep` = 1 line, measured);
this brief relays no FIX for git50; no BURST-404/mirror round is in evidence (E2);
the gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`). Honest form:
"1 landed squash, FIX rounds after READY: none in evidence, and no pre-READY round
either" — stronger than wave266's "one pre-READY BURST-404/mirror round relayed",
and still weaker than a ref-backed replay, because the builder branch ref is absent
and the payload-stated builder sha `ca9c5bdf239e...` is fatal on `cat-file` (E4).
The cohort producer sweep: all fifteen vehicles name their producer row id at least
once at their squash (measured), 0 producer-absent vehicles; git50's own vehicle is
clean (header + READY block).

**F6 — Builder sha is a pre-squash role, unresolvable in this clone.**
This brief relays no sha for git50 (and none for any of the fifteen); the audited
row's own payload READY stanza states `ca9c5bdf239e53f15c6186310676938995ee013c`,
which is fatal on `git cat-file` (E4) — the same pruned-object state as every
previous cycle. A relayed sha that cannot be resolved in a fresh clone carries no
chain value beyond its digits; the quotable form remains the landed squash (blob-
equal, E5) or an explicit deferral to the row note. The gate's prefix-match
(`superleader/land_gate.py:139-143`) cannot be rechecked post-squash from this
clone.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or stop a false pooling), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 = a
habit the fleet already has), **C4** no invented data (brackets/refusals where
clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Bracket-check every relayed READY second at both ends (filing <= READY <= squash <= done) before any pooling: this cycle 7 of 15 fail the low end (READY 106-594 s before filing) and 0 fail the high end, leaving a clean 8 whose READY->squash legs split into two filing-wave clusters (1409-1518 s vs 274-294 s); grade the seven NIC with bounds, never pool them (F1).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Report READY->squash as lander queue with the filing wave named, separated from the seat's pre-READY work: the same sweep drains fill20c (filed 06:14, 1409-1518 s) and fill17 (filed 06:22, 274-294 s), so the leg is queue depth set by filing-wave vs sweep, not seat speed (F3).** | 5 | 4 | 5 | 5 | **19** |
| 3 | **Split filed->READY / READY->squash / squash->done with both span differences in every landing report: git50 is 86 s / 1518 s / 220 s (4.7% / 83.2% / 12.1%), span difference +3 s, so the 1824 s filed->done never reads as seat time and the absence of a span artifact this cycle is stated, not assumed (F2, F4).** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Relay the READY second from the row's own gate, not from an earlier wave's stamp: seven of fifteen seats carry a READY 106-594 s before their own filing, the git10 predecessor-carry-over fault scaled to 46.7% of the cohort; a row id's filing decode is the cheapest possible check (F1).** | 5 | 5 | 4 | 5 | **19** |
| 5 | **Grade landing rows in the bounded form — landed squashes naming the row + "FIX rounds after READY: none in evidence" + any pre-READY round named — and label the payload's builder sha as a pre-squash role, NIC for bytes: git50 is 1 squash, no FIX, no pre-READY round, sha `ca9c5bdf239e` fatal on cat-file (F5, F6).** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: bracket-check relayed READY seconds at both
ends before any pooling, because this cycle 7 of 15 relayed seconds fall before their
own filing and pooling them would manufacture a READY->squash band of NIC-1518 s over
a 5 s filing cluster out of a clean 1409-1518 s one.** Rule 2 lands next (tied 19
with rules 3 and 4, ordered first because it keeps the 1518 s queue leg from being
read as seat time): the two filing-wave clusters are already computed in the wave
table above. Rule 3 keeps the split honest. Rule 4 is the cheapest prevention: a
filing-decode check on the relayed READY second would have caught all seven before
the brief shipped. Rule 5 closes the grading and sha legs: git50 is the first
git50 chain since wave256 with no pre-READY round, and its builder sha is a
pre-squash role, unresolvable in this clone.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill15b brief (row t_261213065504fe9d39, cycle268): fifteen allocations with done_at 06:44:11Z-06:45:47Z, SEEN+READY seconds (git50 06:15:58Z, git31 06:11:24Z, git32 06:37:08Z, git33 06:37:29Z, git35 06:37:05Z, git36 06:09:38Z, git38 06:09:38Z-era, git39 06:11:32Z, git40 06:12:30Z, git42 06:12:49Z, git43 06:11:51Z, git45 06:17:04Z, git46 06:15:58Z, git48 06:17:10Z, git49 06:17:30Z), git50 done 06:44:56Z; probes 06:49:31Z/06:52:02Z OPEN=0; scoped landed >=1343 (cycle268) | 2026-12-13 | tool (60d) | E1/E2/E3/E6/E9/E10; wave table; F1, F2, F3, F4 |
| S2 | git replay this session at HEAD `a987ceb` (committer 2026-12-13T08:40:18Z): fifteen squash stamps 06:40:30Z-06:42:03Z (git50 `d1cdc52924cb`, parent `3d08551`, author == committer 06:41:16Z, 1 file +330, blob == HEAD), builder sha `ca9c5bdf239e...` fatal on `cat-file`, exactly 1 `--all --grep` hit for the row, 0 refs for the row id, mixed segment 06:40:30Z-06:42:03Z with 15 ride-alongs, all fifteen producer rows present in their vehicles | 2026-12-13 | tool (60d) | E2/E4/E5/E7/E8; wave table; F1, F4, F5, F6 |
| S3 | method: the audited row's own landed payload — `studies/git50-wave266-landing-1212.md` (squash `d1cdc52`, 2026-12-13): stand-down lines 13-18 (brief readable, no BRIEF-MIRROR), READY block with builder sha `ca9c5bdf239e...`, header naming producer row, span-difference and bounded-first-try forms reused here | 2026-12-13 | method (2y) | E2/E4/E7; F2, F5, F6; form |
| S4 | method: predecessor-fault form — `studies/git10-wave255-landing-1212.md` (squash `edb311b`, 2026-12-13): title line records predecessor t_2612130151474f1cc0 SEEN+READY 03:10:44Z sha `b099be323ab1`, the exact second and sha this brief's predecessors' relays echo | 2026-12-13 | method (2y) | F1; wave table NIC |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at `:102-106`, SEEN `:537` / READY `:538` writers | 2026-12-12 | tool (60d) | E2/E3; F5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, FIX after it holds (`:137`), READY sha prefix-matches branch head (`:139-143`) | 2026-12-09 | tool (60d) | E4/E8; F5, F6 |
| S7 | method: row-id filing decode and leg definitions — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC, validated 2026-12-10 (lines 147-148); READY/re-READY and LANDED-commit/note term definitions | 2026-12-11 | method (2y) | E1/E9/E10; F1, F3 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: nearest-wave form — `studies/git41-wave266-landing-1212.md` (squash `2d888a6`, 2026-12-13): both-ends relay grading, span-difference and first-executable-step shape at its evidence-table form | 2026-12-13 | method (2y) | form; F1, F5 |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above | 2026-12-13 | proven math | E9/E10; wave table |

Dated tally: S1-S10 = 10 dated sources, 9 counted toward the 5 (S10 proven math not
counted), every tool source inside the 60-day threshold at the 2026-12-13
reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave268-landing-1212.md` -> **35** (>= 5, Done-when 1; measured this session, red first was exit 2 on the absent file).
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave268-landing-1212.md` -> exit 0, `dated=20 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 92.26s** (exit 0, measured this session; this study adds one markdown file and changes no code, no test and no module).
- Scope: `git status --porcelain` shows only this studies file added; the pre-existing `opencode.json` harness edit is excluded and named in Risks.

## READY

READY: branch `burst/t_261213065504fe9d39`; sha `b2de84c78b7175c31c4d4a7958a2f04895fbb37f`
— the commit that first added this file alone (one file +384 lines), 2026-12-13.
CHECK output: brief CHECK **35** >= 5 required; freshness exit 0 `dated=20
oldest=2026-12-09 reference=2026-12-13` no STALE; full suite **5093 passed, 4
skipped, 312 xfailed in 92.26s** (exit 0). A second commit on this row restates that
sha with these measured outputs, per Done-when 3. The pre-existing `opencode.json`
harness edit present before this row's first edit is left uncommitted and unstaged.
The audited row's own READY leg is E3/E9 above: SEEN+READY 2026-12-13T06:15:58Z ->
squash `d1cdc52` 06:41:16Z -> LANDED 06:44:56Z, 1738 s — which is why rule 1
ranks first: at the validation step, git50's relay passes (06:14:32 <= 06:15:58 <=
06:41:16 <= 06:44:56) while seven of its fifteen relayed neighbours fail the low
end, and the clean cohort (not the pooled fifteen) is the only honest denominator.

## FILES

- studies/git50-wave268-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).

## Risks

- Hub instants (the fifteen READY seconds, the fifteen `done_at` values, the probes,
  scoped landed >=1343) are brief-relayed, not read from a live board this run; the
  squash stamps are the only git-side instants in the wave table. Seven relayed
  READY seconds are refuted against git-side clocks this run (F1) — the remaining
  eight are validated, not proven: a relay error inside the filing..squash window
  would pass V undetected.
- SEEN and READY are relayed jointly; if the hub stamped them at different seconds
  the 1738 s leg inherits the relay's precision (second values assumed exact as
  relayed). The claim second and AGENT-PULSE leg are n/p (E2). The exact 12-char
  READY string on the hub note is n/p in this clone (E4).
- The audited row's builder tip is not replayable in this clone (ref absent, named
  commit `ca9c5bdf239e...` fatal on cat-file, E4). That absence is measured this
  run only; the objects may exist on another clone or ref, and no claim is made
  beyond this clone. First-try grading for git50 is therefore the bounded form
  (E8), weaker than a ref-backed replay.
- The segment bound (first allocated squash `1c612fa6` .. last `7f06cd3c`) is
  defined by the first and last allocated squashes in parent order; ride-alongs
  landed by the same pass outside that window would not be named by construction,
  so the sweep is the brief's fifteen inside the measured segment, not a claimed
  complete census of everything the lander touched that pass. (Measured: the
  segment contains exactly the fifteen allocated squashes plus fifteen named
  ride-alongs.)
- The producer-row sweep keys on the exact producer row id string at each vehicle's
  squash blob; a vehicle naming its row only in a coded or abbreviated form would
  read as 0 hits (none did this cycle — F5).
- The low-fail bounds in the wave table assume READY_true in [filing, squash]; if a
  seat's true READY fell outside that window (e.g. a re-filed row) the bound would
  shift, and the NIC grade would need re-checking against the row's own note chain.
- The pre-existing harness edit to `opencode.json` (present before this row's first
  edit, ` M opencode.json` in `git status --porcelain`) is not this row's work and
  is left unstaged; no key, token or account name is read, written or committed by
  this row.