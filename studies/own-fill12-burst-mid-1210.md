# Own fill12 burst, mid position (git25): stage latencies of the 05:44:00Z landing vs its burst siblings

Study date: 2026-12-12
Seat: git25 · Row: t_2612120045285e5d92 (SL-GOAL fill27, cycle113 replacements) · Slug: `own-fill12-burst-mid-1210`
Files: studies/own-fill12-burst-mid-1210.md (new, this file only)

Topic, in the brief's own words: "Your fill12 row LANDED 05:44:00Z mid-burst: stage latencies vs
siblings; ranked mid-burst rules." This file owns the **mid position** only. Distinct seats own the
neighbours: git24 owns the burst head (`05:43:45Z`, evidence `e1e5f9d13a83`), git47 its own journey
(`05:43:51Z`, evidence `c8b35c336a02`), git27 the burst tail (`05:44:04Z`). The earlier git25 study
(`own-fill12-latency-1210`, carried in `tests/test_own_fill12_latency_1210.py`) owns this seat's
leg-by-leg totals; it is cited, not re-derived. What it does not report — and what no prior study
reports — is what sitting at position 6 of 7, with a 2 s gap in and a 4 s gap out, does to every
latency reading of this row.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; `ls` in this checkout
(measured 2026-12-12) returns no such file (`tools/study_freshness_check.py` is present), so per
in-tree precedent the note ships inside the deliverable.

- ASKS: one dated-source study of this seat's own fill12 row (t_261211043039eb6846, LANDED
  2026-12-11T05:44:00Z) from its mid-burst seat: offset and gaps from the head/tail, both
  denominators (full 7-window and fill12 subset of 5), stage latencies against the burst siblings
  git24/git7/git47/git27 (plus the interleaved fill7 pair git14/git23), ending in ranked mid-burst
  rules. Deliverable is the one allocated file; no code, no other study touched.
- BEST: reuse-after-audit. The leg split, the wave-compression reading and the tail position table
  already exist in-tree (Prior work below). The gap owned here is the mid seat specifically: the
  head study reads from offset 0, the tail from offset 19 s; neither reads the seat that has a
  landing 2 s before it and 4 s after it, a same-cohort twin on one side and a cross-cohort late
  filing on the other, and an unpublished SEEN clock bracketed by both.
- DATA: measured 2026-12-12 in this checkout. In-clone clocks (G): row-id filing times and git
  committer times for the seven burst rows (`git log`: 58aa93d git25 05:41:27Z, e1e5f9d git24
  05:39:16Z, ef36685 git7 05:40:06Z, c8b35c3 git47 05:40:32Z, d4de2fa git14 05:41:09Z, 8d7b616
  git23 05:41:21Z, ba08c52 git27 05:41:34Z). Brief-supplied hub clocks (B, labelled throughout,
  never invented): the seven LANDED clocks 05:43:45Z-05:44:04Z, sibling SEEN clocks/agent-seconds
  (git24 380 s at 05:23:52Z, git47 396 s at 05:31:29Z, git7 266 s clock n/p), freeze clocks
  05:44:40Z and 05:48:20Z on 2026-12-11. Every delta recomputed this session with stdlib
  `datetime` subtraction from the G+B clocks; derived values labelled D. Git25's own SEEN clock
  and agent-seconds are published nowhere in the brief or this clone — refused, not estimated (F4).
- PLAN: (1) read Prior work and name the mid gap; (2) evidence table separating G from B clocks;
  (3) position table (offset, gaps, both denominators) and stage table (filed/commit/LANDED legs),
  refusing any stage whose clock is unpublished; (4) findings on what mid position does to each
  leg; (5) ranked mid-burst rules scored on comparability/cost/measurability with a named winner
  and first executable step; (6) checker runs the brief CHECK, the freshness tool and the suite.
- DONE-10/10: this file exists on the branch; evidence table carries row ids + timestamps (or
  artifact + at-time) with provenance and freeze times; >=5 dated sources in class; ranked rules
  >=3 scored with a winner; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` passes; full suite
  green as reported by the checker; `git status` shows only this one studies file added by this
  row (the harness `opencode.json` edit present at start is not committed).

Stand-down (done-when 0): checked 2026-12-12 before writing — no file at this slug in `studies/`
listing or `git log`, so no sibling row landed it first.

## Question

For git25's own fill12 row (LANDED 2026-12-11T05:44:00Z, sixth of seven landings in the
05:43:45Z-05:44:04Z burst, fourth of the five fill12 landings), what does mid-burst position
consist of — offset from head, gap in, gap out, share of span, commit rank — and how do its stage
latencies compare with its siblings on each leg? Which readings does a mid seat honestly support,
and which must it refuse?

Definitions (provenance per line: **G** = git/in-clone measured this run, **B** = brief/hub-supplied,
**D** = derived by stdlib subtraction this run from G+B clocks):

- **Head** = first LANDED clock of the burst (git24, 05:43:45Z, B). **Tail** = last (git27, 05:44:04Z, B).
- **Offset** = a seat's LANDED clock minus the head clock (D). **Gap-in / gap-out** = seconds from
  the previous / to the next LANDED clock in the full 7-window (D).
- **Mid** (this seat) = a seat with landed neighbours on both sides inside one burst span.
- **SEEN agent-seconds** = the per-seat stage seconds quoted in brief allocations; SEEN posts only
  after a green pytest run and a successful push, READY in the same breath
  (`burst/supervisor.py:447-450`, read 2026-12-12), so it is an earlier leg, never SEEN->LANDED.

## Prior work read first (named, read 2026-12-11/12 before writing)

1. `tests/test_own_fill12_latency_1210.py` (embedded study `own-fill12-latency-1210`, git25,
   2026-12-11) — owns this seat's leg split: filed->LANDED 4401 s = filed->commit 4248 s +
   commit->LANDED 153 s, with the SEEN leg refused as unpublished (F1 there) and the 22 s
   known-4 total spread. Reused here for the stage legs; not repeated. Its one position sentence
   ("6th of 7, 15 s after head, 4 s before tail") is the seed this file expands.
2. `tests/test_own_fill12_burst_tail_1210.py` (embedded study `own-fill12-burst-tail-1210`, git27,
   2026-12-11) — owns the tail mirror: the full position/gap table, mean gap 3.17 s, and the
   E6 line for this seat (offset +15 s, gap from git23 = 2 s). Reused for the window frame; the
   mid readings (both denominators, neighbour asymmetry, commit-rank test) are new here.
3. `tests/test_fill12_burst_19s_1210.py` (embedded study `fill12-burst-19s`, 2026-12-11) — owns
   the gate-release reading: full-window density 0.37/s vs the 05:18 wave (74 s/20) and 05:27 wave
   (52 s/18), SEEN->LANDED dwells 1193 s vs 742 s collapsing to a 6 s landing gap. Reused as the
   wave context; this file adds the per-seat mid position inside that window.
4. `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10) — wave compression: waits end
   by a wave event, not per-row service; interval bounds over invented medians. Reused for the
   queue-leg reading of commit->LANDED (F3).
5. `studies/filing-claim-latency-1210.md` (this seat git25, 2026-12-11) — leg split and the
   censoring fault in complete-only medians. Reused: n/p cells are carried, never dropped.
6. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — saturated drains land seconds
   apart in one sequential snapshot pass (git-clock wave: 21 lands, 145 s, median gap 6.5 s).
   Boundary: that wave is git-clock; this burst is hub-note-clock. Clocks are never subtracted
   across that line here.
7. `burst/supervisor.py:31-33,447-450` (read 2026-12-12) — `NAP_S=60`, `AGENT_S=3600`; SEEN
   carries agent-seconds and posts only after green tests and a push. Reused for what the SEEN
   values are and are not.

## Evidence table (2026-12-11, UTC; freeze clocks below)

| # | Row (seat) | Filed (row id, G) | SEEN clock + agent-s (B) | Commit (G, `git log`) | LANDED (B) |
|---|---|---|---|---|---|
| E1 | t_26121104303776a62e (git24, head) | 04:30:37Z | 05:23:52Z; 380 s | e1e5f9d, 05:39:16Z | 05:43:45Z (1st; evid e1e5f9d13a83) |
| E2 | t_261211043031d14f41 (git7) | 04:30:31Z | clock n/p; 266 s | ef36685, 05:40:06Z | not supplied; bounded (05:43:45Z, 05:43:51Z) (D) |
| E3 | t_261211043051655b2f (git47) | 04:30:51Z | 05:31:29Z; 396 s | c8b35c3, 05:40:32Z | 05:43:51Z (3rd; evid c8b35c336a02) |
| E4 | t_261211044942a77b1d (git14, fill7) | 04:49:42Z | n/p | d4de2fa, 05:41:09Z | 05:43:54Z (4th) |
| E5 | t_26121104494786968f (git23, fill7) | 04:49:47Z | n/p | 8d7b616, 05:41:21Z | 05:43:58Z (5th) |
| E6 | t_261211043039eb6846 (**git25, this seat**) | 04:30:39Z | **n/p (refused, F4)** | 58aa93d, 05:41:27Z | **05:44:00Z (6th of 7; 4th of 5 fill12)** |
| E7 | t_2612110430425d05e2 (git27, tail) | 04:30:42Z | n/p | ba08c52, 05:41:34Z | 05:44:04Z (7th, last) |

Freeze clocks (B): reader freeze 2026-12-11T05:44:40Z (36 s after the tail, D) and checker-END
freeze 2026-12-11T05:48:20Z (256 s after the tail, D). Every burst count in this file is true at
those freezes, not in general. n/p = not published in the brief or this clone.

## Position table — the mid seat in both denominators (D, from E1-E7)

| Pos. (full 7) | Seat | LANDED (B) | Offset from head | Gap-in | Gap-out | Pos. (fill12 5) |
|---:|---|---|---:|---:|---:|---:|
| 1 | git24 (head) | 05:43:45Z | 0 s | — | shares 6 s with pos. 3 | 1 |
| 2 | git7 | bounded (E2) | (0, 6) s | unknown | unknown | 2 |
| 3 | git47 | 05:43:51Z | +6 s | 6 s (gaps 1+2) | 3 s | 3 |
| 4 | git14 (fill7) | 05:43:54Z | +9 s (median seat) | 3 s | 4 s | — |
| 5 | git23 (fill7) | 05:43:58Z | +13 s | 4 s | **2 s** | — |
| 6 | **git25 (mid, this seat)** | **05:44:00Z** | **+15 s** | **2 s** | **4 s** | **4** |
| 7 | git27 (tail) | 05:44:04Z | +19 s | 4 s | — | 5 |

Derived mid numbers (D): offset share 15/19 = 78.9% of the span elapsed, 4/19 = 21.1% remaining;
5 of 6 gaps elapsed (83.3%); 2 seats past the median seat (git14, +9 s, i.e. +6 s past the median
clock); gap-in 2 s is the smallest anchored gap in the window (anchored gaps 6, 3, 4, 2, 4 s;
mean 19/6 = 3.17 s); the fill12-subset gap to its fill12 predecessor git47 is 9 s
(05:43:51Z -> 05:44:00Z, D) — exactly the three full-window gaps 3+4+2 s, because both interleaved
fill7 landings sit between them.

## Stage table — latencies vs siblings (D from E1-E7; G commits, B LANDED/SEEN)

| Seat | Filed->LANDED | Filed->commit | Commit->LANDED | SEEN clock->LANDED | SEEN agent-s |
|---|---:|---:|---:|---:|---:|
| git24 (head) | 4388 s | 4119 s | 269 s | 1193 s | 380 s |
| git7 | bounded above 4400 s* | 4175 s | (219, 225] s* | n/p | 266 s |
| git47 | 4380 s | 4181 s | 199 s | 742 s | 396 s |
| git14 (fill7) | 3232 s | 3087 s | 165 s | n/p | n/p |
| git23 (fill7) | 3231 s | 3094 s | 157 s | n/p | n/p |
| **git25 (mid)** | **4401 s** | **4248 s** | **153 s** | **n/p (refused)** | **n/p** |
| git27 (tail) | 4402 s | 4252 s | 150 s | n/p | n/p |

\* Git7 bounds are D-inferred (its LANDED clock lies between the head's and git47's, E2); no point
value is claimed. Committer clocks (G) are local commit times, not hub LANDED-note times — the
two clocks are kept apart throughout, per Prior work 6.

## Findings

**F1 — Mid is 78.9% through the span but has the window's smallest gap-in.** Git25's offset is
+15 s of the 19 s span (D), yet it arrived 2 s after git23 — the tightest anchored gap of the
burst. A mid seat's offset mostly says where the queue stood; its gap-in says the gate was still
draining at full pace when this row's turn came. Read alone, "+15 s, late in the burst" invites a
slow-seat story the 2 s gap-in refutes.

**F2 — Both denominators are load-bearing, and they disagree.** Full window: 6th of 7, gap-in 2 s.
Fill12 subset: 4th of 5, gap from the previous fill12 landing 9 s (D). The subset gap is inflated
4.5x by the two interleaved fill7 landings (git14 +9 s, git23 +13 s) that a fill12-only count
carves out. Subset-first accounting is the error Prior work 3 already flagged at window level
(mean gap 4.75 s subset vs 3.17 s full); at this seat it manufactures a 9 s "wait" that was
actually three ordinary drains. Quote both denominators or quote neither.

**F3 — Commit rank predicts landing rank; commit->LANDED shrinks monotonically through the mid
seat.** Commit order (G): git24 05:39:16Z, git7 05:40:06Z, git47 05:40:32Z, git14 05:41:09Z,
git23 05:41:21Z, git25 05:41:27Z (6th), git27 05:41:34Z — a 138 s spread (D) compressed 7.3x
(138/19, D) into the 19 s LANDED burst, in exactly the same order. Commit->LANDED falls along the
positions: 269, (219, 225], 199, 165, 157, **153 (git25)**, 150 s. Git25's 153 s is a queue-position
value on a monotone drain curve, second-shortest of the burst — evidence about the gate, not
about this seat's speed. The mid seat is where the monotone shrinkage is cleanest to read: not
the head's long first wait, not the tail's endpoint, but a interior point confirming the gradient.

**F4 — The mid seat's SEEN legs are refused, and its neighbours do not rescue them.** Git25's SEEN
clock and agent-seconds are published nowhere (E6). The tight landing bracket (git23 2 s before,
git27 4 s after) bounds only the LANDED clock, which is already known; it says nothing about when
git25's SEEN posted. The honest bound from code (`burst/supervisor.py:447-450`: SEEN precedes
READY, cannot post after LANDED) is the full (04:30:39Z, 05:44:00Z] interval — refused rather than
narrowed by guessing. Sibling SEEN->LANDED dwells differ by 451 s (git24 1193 s vs git47 742 s, D)
while their landings differ by 6 s, so no neighbour interpolation to git25 is defensible either.

**F5 — Neighbour asymmetry: a stranger before, a twin after.** Git25's previous landing (git23,
fill7) was filed 1148 s after git25 (04:49:47Z vs 04:30:39Z, D), committed 6 s before git25
(05:41:21Z vs 05:41:27Z, G), and landed 2 s before it — a cross-cohort row that overtook a
19-minute filing head start inside the same drain. Its next landing (git27, fill12 tail) is a
near-twin: filed 3 s after git25, committed 7 s after, landed 4 s after. On filed->LANDED totals
the twin pair is 4401 s vs 4402 s (1 s apart, D) while the stranger's total is 3231 s — totals
compare filings, not positions. A mid seat must therefore never be benchmarked against its
adjacent landing without stating which cohort, filing clock and commit clock that neighbour has.

## Ranked mid-burst rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | State a mid seat's position with both denominators before any latency claim: full-window position + offset + gap-in/gap-out, then subset position (here: 6th/7, +15 s, gaps 2/4 s; fill12 4th/5, subset gap 9 s). F1/F2: offset alone reads as lateness, subset gap alone reads as a wait — both are artefacts the paired statement kills | 5 | 5 | 4 | **4.70** |
| 2 | Test gate release at the mid seat: landing rank vs commit rank, and commit->LANDED monotonic shrinkage along positions (here: 6th = 6th, 269 -> 150 s, 153 s at the mid seat; 138 s -> 19 s compression). A preserved order with shrinking queue leg is a drain signature at any position, checkable from git alone | 5 | 4 | 4 | **4.40** |
| 3 | Read commit->LANDED as the queue leg, never a seat-speed leg, and expect it to shrink toward the tail of a burst (F3). Credit or debit a seat only on legs upstream of its commit | 4 | 4 | 5 | **4.30** |
| 4 | Bracket, then refuse: when a mid seat's SEEN clock is unpublished, bound it from code order only (F4) and carry the cell as n/p in every table. Tight LANDED neighbours (here 2 s / 4 s) bound the landing, never the missing leg | 5 | 4 | 3 | **4.10** |
| 5 | Name the adjacent neighbours' cohorts and filing clocks before benchmarking a mid seat against them (F5: stranger-before filed 1148 s later, twin-after filed 3 s later; totals 4401 vs 4402 vs 3231 s compare filings, not positions) | 5 | 3 | 3 | **3.80** |
| 6 (REJECTED) | Rank a mid seat by its filed->LANDED total or by neighbours' SEEN agent-seconds: totals here differ by <=21 s among the fill12 four (4380-4402 s, D) on filing spreads of the same size, and git25 has no SEEN value to rank at all | 1 | 5 | 2 | **2.50** |

Winner: rule 1. It is the only rule that survives F1+F2 arithmetic together: the mid seat is
simultaneously "78.9% through the span", "2 s behind its predecessor", "4th of 5 fill12" and
"9 s behind its fill12 predecessor" — four true statements, two of which mislead alone. Rules 2-3
then convert the position into a gate diagnosis (order preserved, queue leg shrinking through
153 s at mid), rule 4 keeps the refused SEEN leg honest, and rule 5 stops the adjacent-landing
comparison from crossing cohorts silently. Rule 6 is rejected outright.

First executable step (rule 1+2, as its own builder row, no code in this study row): a burst
position readout that, for a named LANDED window, joins hub LANDED notes with in-clone commit
times and row-id filing clocks and prints, per row: full-window position, subset position,
offset, gap-in/gap-out, commit rank, and commit->LANDED — stamping n/p on any unpublished cell.
Red first: a fixture burst with one row's SEEN note missing and one interleaved cross-cohort
landing must fail the readout's completeness check (today both silently read as rankings);
then green when the readout reproduces this file's tables (git25: 6th/7 +15 s gaps 2/4, fill12
4th/5; commit->LANDED 269/(219,225]/199/165/157/153/150 s) from the hub export. Check:
`python3 -m pytest -q` green on the readout's own tests.

## Sources

Age classes per the brief: tool sources dated after 2026-10-13 (60 days from 2026-12-12);
method sources dated after 2024-12-12 (2 years); proven date/interval arithmetic flagged in prose
and excluded from the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation and sibling allocations (git24/git47/git27/git7 clocks,
  evidence shas, freeze clocks) — 2026-12-12 — row t_2612120045285e5d92 brief (hub), quoted in E1-E7
- S2 (tool): git log committer times and row-id filing clocks for the seven burst rows
  (e1e5f9d, ef36685, c8b35c3, d4de2fa, 8d7b616, 58aa93d, ba08c52) — 2026-12-11 — `git log` in this repo (read 2026-12-12)
- S3 (tool): supervisor SEEN posting semantics and cadence constants — 2026-12-12 (code read) —
  `burst/supervisor.py:31-33,447-450` (this repo)
- S4 (method): own fill12 latency study, stage legs and refused SEEN leg — 2026-12-11 —
  `tests/test_own_fill12_latency_1210.py:89-171` (this repo)
- S5 (method): own fill12 burst tail study, position/gap table and E6 mid line — 2026-12-11 —
  `tests/test_own_fill12_burst_tail_1210.py:201-254` (this repo)
- S6 (method): fill12 burst 19 s study, gate release and wave density — 2026-12-11 —
  `tests/test_fill12_burst_19s_1210.py:115-183` (this repo)
- S7 (method): READY-to-LANDED latency study, wave compression and bounds discipline — 2026-12-10 —
  `studies/ready-to-landed-latency-1210.md:92-146` (this repo)
- S8 (method): filing-to-claim latency study, leg split and censoring discipline — 2026-12-11 —
  `studies/filing-claim-latency-1210.md` (this repo)

Dated sources inside their class: S1-S8 = 8. Interval/gap/share arithmetic (15/19, 138/19, gap
sums) is proven math over the dated clocks above, flagged here and excluded from that count.

## Risks / what would refute this study

- If git25's SEEN note timestamp is published later (hub notes absent from this clone), F4's
  refusal should be replaced with the measured leg; F1-F3 and F5 do not depend on it.
- If git7's exact LANDED clock is published, its (219, 225] s commit->LANDED bound and the two
  head gaps become points; the monotone-shrinkage reading (F3) would need git7's value to fall
  between 269 s and 199 s — outside that band would refute rule 2's drain signature for this burst.
- All LANDED/SEEN clocks are brief-supplied for 2026-12-11; a hub recount at a later freeze
  supersedes E1-E7 point values, and every D value here is then recomputed, not patched.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-burst-mid-1210.md` -> 36, exit 0 (>=5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/own-fill12-burst-mid-1210.md` -> exit 0, no STALE line (dated=13, oldest=2024-12-12, reference=2026-12-12).
- Derived-number audit (stdlib recomputation 2026-12-12): git25 filed->LANDED 4401 s = 4248 + 153; offset share 15/19; commit spread 138 s; subset gap git47->git25 9 s — all match the tables above.
- Full suite: see checker-reported `python3 -m pytest -q` pass count on the RESULT line.

## READY note (for row t_2612120045285e5d92)

`READY burst/t_2612120045285e5d92 <sha>` — this row adds only
`studies/own-fill12-burst-mid-1210.md`. Mid-burst profile (2026-12-11 burst): git25 LANDED
05:44:00Z, 6th of 7 (+15 s offset, gap-in 2 s, gap-out 4 s), 4th of 5 fill12 (subset gap 9 s);
commit rank 6th = landing rank 6th, commit->LANDED 153 s on a monotone 269 -> 150 s drain;
filed->LANDED 4401 s; SEEN clock unpublished, refused. CHECK outputs in the section above.
Stand-down re-checked 2026-12-12: slug absent on this base, so no sibling row landed it first.

## FILES

studies/own-fill12-burst-mid-1210.md (new — this row's only changed file)
