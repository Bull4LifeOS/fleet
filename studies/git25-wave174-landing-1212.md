# Wave174 landing (git25): first flip of the 11:27:20Z-11:28:00Z wave

Study date: 2026-12-12
Seat: git25 · This row: t_2612121138098e087e (SL-GOAL fill16, cycle174 replacements, stem `SL-GOAL study git25-wave174-landing-1212 [fill16]`) · Audited landed row: t_2612121034093c29d4 · Slug: `git25-wave174-landing-1212`
Files: studies/git25-wave174-landing-1212.md (new, this file only)

Topic, in the brief's own words: "git25 -> studies/git25-wave174-landing-1212.md —
t_2612121034093c29d4 done 11:27:20Z (first flip of wave window)." The brief
adds the standing audit for every seat: the row's full note chain (claim/SEEN ->
READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
FIX-rounds, then >=5 dated sources and a ranked fleet lesson. This file owns
git25's seat in the 2026-12-12 11:24:45Z-11:25:28Z commit wave (hub flips
11:27:20Z-11:28:00Z). It does not re-derive the landed row's own content: that
row is the predecessor study `git25-pool-health-claimed-stuck-1212`, which landed
as the very commit audited here (73d5c28, 320 insertions, one file). The audited
row here is therefore the row that wrote the claimed-stuck study one wave earlier;
this file audits its landing, applying its own rules to it.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-12), so per in-tree precedent the note ships inside the
deliverable.

- ASKS: one dated-source landing audit of git25's landed row
  t_2612121034093c29d4 from hub/brief evidence to a ranked conclusion: full note
  chain with timestamps, the LANDED sha verified (not assumed), READY->LANDED
  latency, first-try or not, >=5 dated sources. Deliverable is the one allocated
  file; no code, no other study touched.
- BEST: reuse-after-audit. The predecessor same-seat study's clock definitions
  (G/B/D), its refused SEEN leg and its offset-structure reading already exist
  in-tree (Prior work 1). The gap owned here is the landing itself: nobody has
  yet joined the brief's LANDED-note clocks (11:27:20Z-11:28:00Z window) to the
  in-clone committer clocks of the same wave (11:24:45Z-11:25:28Z) and read what
  the join proves — and, this wave, does not prove — about position, offset
  structure and first-try status. This wave's head row is also the largest-lag
  row (155 s), not the smallest, which revises the "first flip = smallest lag"
  reading a single-median summary would suggest.
- DATA: measured 2026-12-12 in this checkout at HEAD 43a2505e042e. In-clone
  clocks (G): `git show`/`git log` committer times, subjects and parents for all
  17 wave commits; row-id filing clock 2026-12-12T10:34:09Z for the audited row.
  Brief/hub clocks (B, labelled throughout, never invented): LANDED note
  2026-12-12T11:27:20Z for this row and the 15 sibling allocated LANDED clocks,
  wave window 11:27:20Z-11:28:00Z, leader probe freeze 2026-12-12T11:36:29Z
  (OPEN=0 for this seat), scoped landed >=768 (cycle174). Hub SEEN/BURST/READY
  note timestamps for this row are published nowhere in the brief or this clone
  — refused, not estimated (F4). Every delta recomputed this session with stdlib
  `datetime` subtraction from the G+B clocks; derived values labelled D.
- PLAN: (1) stand-down check; (2) verify the LANDED sha in git (ancestor,
  subject, tree equality, parent chain); (3) evidence table separating G from B
  clocks; (4) 17-row wave table joining both clocks per row (16 allocated B
  clocks; the 17th commit, git11, has no B clock in this brief); (5) findings on
  position, offset structure, latency bounds and first-try evidence; (6) ranked
  rules scored with a named winner and first executable step; (7) checker runs
  the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: this file exists on the branch; evidence table carries row ids +
  timestamps and the LANDED sha with provenance and freeze times; >=5 dated
  sources in class; ranked rules >=3 scored with a winner; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` passes; full suite green as reported
  by the checker; `git status` shows only this one studies file added by this
  row (the harness `opencode.json` edit present at start is not committed, per
  the predecessor's DONE-10/10).

Stand-down (done-when 0): checked 2026-12-12 before writing — no file at this
slug in `studies/` listing, and `git log --all --grep=wave174` returns 0
commits for this slug, so no sibling row landed it first.

## Question

For git25's landed row t_2612121034093c29d4 — LANDED note (done_at)
2026-12-12T11:27:20Z (B), brief allocation this seat, first flip of the wave
window — what is the full note chain that can honestly be reconstructed, is the
landed sha the squash-equivalent commit in this clone, what are its wave
position and READY->LANDED latency, and was it first-try?

Definitions (provenance per line: **G** = git/in-clone measured this run, **B** =
brief/hub-supplied, **D** = derived by stdlib subtraction this run from G+B
clocks; freeze clocks in the evidence table):

- **LANDED note** = the hub note text quoted by the brief ("done_at" clock for
  the row, lander flip), clock B. **Committer clock** = the `git log` committer
  time of that sha on main, clock G. They are different clocks and are never
  conflated; a subtraction across them is labelled D and read as an offset,
  never as a seat leg.
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is unpublished for this row, so this file reports a bound,
  not a point (F4).
- **First-try** = no FIX note / FIX->todo flip for the row before its landing,
  evidenced by (a) the brief's blocked/FIX lists and (b) a negative in-clone
  search for a second commit naming the row. Both legs are labelled; neither is
  a hub export.

## Prior work read first (named, read 2026-12-12 before writing)

1. `studies/git25-pool-health-claimed-stuck-1212.md` (git25, 2026-12-12; landed
   as 73d5c28, this audited row's own payload) — the G/B/D clock definitions
   reused here, its refused SEEN leg, and its 12 READY-class + 17 mirror-lag
   cohort reading. This file audits that row's landing; it does not re-derive
   its content. F2 here revises, with this wave's numbers, the offset reading.
2. `studies/git25-wave29-landing-1212.md` (git25, 2026-12-12; landed as
   5cb792f6e077) — the G/B/D clock definitions reused here, its refused SEEN
   leg, its 25-row wave join with a plateau-then-decline offset structure
   (range 200-233 s), and its in-file READY-note draft. F2 here revises, with
   this wave's numbers, that file's offset reading.
3. `studies/git25-wave36-firstflip-1212.md` (git25, 2026-12-12) — first-flip
   method at n=5/10, allocated-vs-wave disclaimer, near-constant lag reading,
   READY bounds discipline. Reused for the first-flip tiers and the allocated-vs-
   wave disclaimer; this wave is 16/17 allocated, larger than that block.
4. `studies/filing-claim-latency-1210.md` (git25, 2026-12-11) — leg split and
   the censoring fault in complete-only medians. Reused: n/p cells are carried,
   never dropped or interpolated from neighbours.
5. `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10) — wave
   compression: waits end by a wave event, not per-row service; interval bounds
   over invented medians. Reused for the latency-bound discipline (F4).
6. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — saturated drains
   land seconds apart in one sequential pass. Boundary carried from Prior work 2:
   that wave is git-clock; this wave's LANDED clocks are hub-note-clock.
7. `burst/supervisor.py:490-491` (read 2026-12-12) — SEEN then READY post only
   after green pytest and a successful push, in that order. Reused for what the
   missing hub notes would have meant, and for the code-order bound in F4.
8. `tools/study_freshness_check.py:1-11` (read 2026-12-12) — dated-source
   classes: tool >60 days stale, method >2 years stale, against the
   `Study date:` line.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_2612121034093c29d4, git25) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding) | 2026-12-12T10:34:09Z | G (id t_2612121034093c29d4; decode method Prior work 2) |
| E2 | SEEN note (clock + agent-seconds) | **n/p — refused (F4)** | hub notes absent from this clone |
| E3 | BURST note (any) | **n/p — none quoted in brief** | B (brief quotes none for git25) |
| E4 | Mirror artifact in clone | landed file's embedded STUDY note, `git25-pool-health-claimed-stuck-1212.md:1-...` | G (agent-written text in the landed file, not a hub note) |
| E5 | READY note (at/by) | **n/p — refused (F4)**; code order: after green pytest + push, SEEN first (`burst/supervisor.py:490-491`) | G code semantics; hub clock B-absent |
| E6 | Commit on fleet main | 73d5c28ac1debf68d52c71766748fc86bf28f14c, committer 2026-12-12T11:24:45Z (2026-12-12T06:24:45-05:00), subject "SL-GOAL study git25-pool-health-1212 [fill38] (burst agent git25, row t_2612121034093c29d4)", parent 9590ec7096e6 (git2), child b01d419d6886 (git26); 1 file, 320 insertions | G (`git show --stat`, this run) |
| E7 | LANDED note (done_at) | 2026-12-12T11:27:20Z | B (brief allocation: "t_2612121034093c29d4 done 11:27:20Z") |
| E8 | Squash equivalence | sha is ancestor of HEAD 43a2505e042e; `git diff 73d5c28 HEAD -- studies/git25-pool-health-claimed-stuck-1212.md` empty; exactly 1 commit in clone names this row; blob 8a82957618a2 at landed == blob at HEAD | G (this run) |

Freeze clocks: wave window 2026-12-12T11:27:20Z–11:28:00Z (B, brief, intent
line); leader probe 2026-12-12T11:36:29Z with OPEN=0 for this seat (B, brief);
scoped landed >=768 (cycle174) (B); git reads in this file at HEAD 43a2505e042e
on 2026-12-12 (G, ~11:40Z). Every count below is true at those freezes, not in
general. n/p = not published in the brief or this clone.
Context (B): the burst_lander landed 17 git rows in this wave; 17th landed seat
git11 still holds a queued row (not zeroed); fill38 remainder in progress (git2
claimed one of its two rows; git15 claimed + BURST mirror pending); HELP-blocked
7 still blocked (git13/git21/git28 named among the allocated seats, their blocked
rows separate from their landed ones); git4 READY-flipped. This seat's audited row
is in neither the HELP-blocked list nor a separate blocked row — contrast
git13/git21/git28, whose landed rows are distinct from their blocked rows.
Fill16/fill38 rows report brief-readable this run; no brief-404 condition applies
to this row.

## Wave table — both clocks, all 17 landed rows (G committer, B LANDED note, D lag)

| Pos. (G) | Seat | Sha (12) | Commit (G) | LANDED note (B) | Lag (D) |
|---:|---|---|---|---|---:|
| 1 | **git25 (this seat, FIRST flip)** | **73d5c28ac1de** | **11:24:45Z** | **11:27:20Z** | **155 s** |
| 2 | git26 | b01d419d6886 | 11:24:50Z | 11:27:22Z | 152 s |
| 3 | git16 | 46e0c8bada3d | 11:24:55Z | 11:27:24Z | 149 s |
| 4 | git38 | e56a9ed61c0f | 11:24:57Z | 11:27:27Z | 150 s |
| 5 | git22 | 7f3ea310dc5d | 11:25:00Z | 11:27:29Z | 149 s |
| 6 | git21 | 28be19397712 | 11:25:02Z | 11:27:32Z | 150 s |
| 7 | git17 | e3166253a76e | 11:25:05Z | 11:27:34Z | 149 s |
| 8 | git24 | 8c909f92dec4 | 11:25:08Z | 11:27:37Z | 149 s |
| 9 | git12 | 83dde6b0c698 | 11:25:11Z | 11:27:40Z | 149 s |
| 10 | git11 (unallocated) | 689241799452 | 11:25:13Z | n/p in this brief | — |
| 11 | git28 | 0f85ba06a7f3 | 11:25:15Z | 11:27:44Z | 149 s |
| 12 | git20 | f81ced289d49 | 11:25:17Z | 11:27:47Z | 150 s |
| 13 | git13 | fc6100997d66 | 11:25:19Z | 11:27:49Z | 150 s |
| 14 | git23 | 67c1a623b92f | 11:25:22Z | 11:27:52Z | 150 s |
| 15 | git18 | 0f38ad9729f2 | 11:25:24Z | 11:27:55Z | 151 s |
| 16 | git14 | 8179360f252a | 11:25:26Z | 11:27:57Z | 151 s |
| 17 | git30 (last flip) | 39161636312c | 11:25:28Z | 11:28:00Z | 152 s |

Derived wave numbers (D): on the 16 allocated rows (the only rows whose B
clocks this brief publishes), commit order (G) and LANDED-note order (B) are
the same permutation; git25 is 1st of 17 on G and 1st of 16 on B-filtered (the
17th commit, git11, has no B clock in this brief). Commit-clock span 43 s
(11:24:45Z–11:25:28Z, all 17), LANDED-note span 40 s (11:27:20Z–11:28:00Z,
allocated 16; the brief's window closes 11:28:00Z on the last allocated note,
git30). Lag (LANDED − commit) over the 16: range 149–155 s, median 150 s, mean
150.3 s. The single unallocated commit (git11, pos. 10 on G) sits inside the
block; its hub second is not published here, so no lag is computed for it and
none is interpolated (F2). Gap agreement on the 16 allocated rows: every one of
the 15 inter-row gaps matches on both clocks within 1 s except the head gap
(git25->git26: hub 2 s vs git 5 s, lag drop 3 s) — the commit clock steps 5 s
between the first two commits while the note clock steps 2 s, so the lag falls
3 s at the head and then holds 149–152 s for the remaining 15 rows.

Audited-row legs (D): filed->commit (G) 3036 s; filed->LANDED-note (B) 3191 s;
commit(G)->LANDED-note(B) lag 155 s; G offset from head 0 s of the 43 s span
(0.0%, first flip); B offset from head 0 s of the 40 s allocated span (0.0%,
first flip); gap-in none (head of wave); gap-out 5 s on G, 2 s on B (to git26).

## Findings

**F1 — Position is 1st of 17 on G, 1st of 16 on B-filtered; the denominators
differ and both must be stated.** This seat is the first flip on both clocks:
0 s of 43 s on the commit clock (0.0%, D) and 0 s of 40 s on the
allocated-note clock (0.0%, D). Order on the shared 16 is identical on both
clocks, with a neighbour 5 s / 2 s after (git26). The single G-only commit
(git11, position 10 on G) sits inside the block and is unallocated, so it
inflates only the G denominator; the brief publishes no hub second for it. Any
single "position" sentence without its clock and denominator is unsound — here
the two denominators (17 vs 16) happen to agree on the numerator (1) only
because the unallocated commit sits after this seat, not before it. (Contrast
the wave29 study, where the same seat was 22nd/25 G and 22nd/24 B: the
unallocated commit sat after it there too, so the numerator agreed by the same
coincidence — the coincidence is structural to "unallocated commit after the
seat", not evidence of a stable position.)

**F2 — The lag is front-loaded, not constant: 155 s at the head, then a 3 s drop
to 149–152 s for the remaining 15 allocated rows. It is not a seat latency, and
this wave's shape refutes the "first flip = smallest lag" reading.** Over the
16 allocated rows the lag opens at 155 s (git25, head), falls 3 s to 152 s
(git26) as the commit clock steps 5 s while the note clock steps only 2 s, then
holds 149–152 s (149, 150, 149, 150, 149, 149, 149, 149, 150, 150, 150, 151,
151, 152) for positions 3–16. The head's 155 s is the largest lag in the wave,
not the smallest: a "first flip" row can carry the largest commit->note offset
when the commit pass starts ahead of the note pass by more than the steady-state
offset. No per-seat service process produces a 3 s drop at the head followed by
a flat band across 15 landings; a systematic displacement between two
differently-stamped passes (committer stamps on the linear replay chain vs hub
flip stamps ticking at a near-uniform 2–3 s) does. Cause (hub skew vs batched
flips vs preserved timestamps) is not decidable from this clone (Risks). What is
decidable: the honest summary here is range 149–155 s, median 150 s, mean
150.3 s, "head drop then flat band" — not "constant 150 s" and not "creep".
The prior wave's plateau-then-decline (200–233 s, Prior work 2) and the
wave36 block's monotone creep (142–144 s, Prior work 3) do not transfer either:
three waves, three offset shapes (plateau-then-decline, monotone creep, head
drop then flat band), same seat. The lag is wave structure end to end; ranking
seats by it is unsound (rule 6 rejected).

**F3 — Squash equivalence is verified in-clone, not assumed from the note
text.** The audited sha 73d5c28ac1debf68d52c71766748fc86bf28f14c is in this
clone (E6/E8): its subject names the audited row, its parent is the previous
wave commit (9590ec7096e6, git2, SL-C RESTART-MIDTURN) and its child the next
(b01d419d6886, git26 — verified: git26's parent is 73d5c28ac1de), it is an
ancestor of HEAD 43a2505e042e, and its tree version of the landed file is
byte-identical to HEAD's (empty diff, blob 8a82957618a2 both sides). The landed
payload is one file, 320 insertions — the claimed-stuck study, nothing else.
(Verified for this seat only; sibling shas were verified to exist with matching
subjects/committer times in the wave table, but their trees were not diffed here.)

**F4 — READY->LANDED latency is refused as a point; the honest bound is
(155 s, 3191 s].** The hub READY clock for this row is n/p (E5), as are its
SEEN/BURST clocks (E2/E3) — the clone contains only the agent-written STUDY
note inside the landed file (E4), a mirror of intent, not a hub timestamp. By
code order (`burst/supervisor.py:490-491`: SEEN, then READY, only after green
tests and a successful push; landing after READY) the READY clock lies in
(filed 10:34:09Z, LANDED-note 11:27:20Z], so READY->LANDED lies in (155 s,
3191 s] from G+B clocks alone — and the 155 s lag (F2) cannot tighten it from
below, because the two clocks are displaced by that very amount. Neighbour
LANDED clocks (2 s / 3 s away) bound only the landing, never the missing READY
leg. The 3036 s filed->commit leg mixes claim, work, possible retries and drain
wait and is context, not a READY latency.

**F5 — First-try: no FIX evidence in either source, stated at that strength.**
(a) The brief's HELP-blocked 7 rows include git13/git21/git28 among the
allocated seats (blocked rows distinct from landed ones) — git25's audited row is
in neither that list nor a separate blocked row of its own (contrast
git13/git21/git28). No blocked-row caveat is listed for this seat. The brief
also names no FIX leg for this row. (b) In-clone, exactly one commit names
t_2612121034093c29d4 (`git log --all --grep`, count 1, E8) — no second
READY-shaped commit supersedes a first. Together: first-try landing of this row
in this wave, on the evidence available. The hub FIX-note stream itself is n/p
in this clone, so "no FIX was ever posted" is a stronger claim than this file
makes. The audited row's own payload (`git25-pool-health-claimed-stuck-1212.md`)
is a study row, not a code change, so a FIX round would have been visible as a
second commit naming this row — none exists (E8).

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30,
measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Never read LANDED-note minus committer clock as a seat latency: publish the wave offset structure first (here: range 149-155 s, 155 s at the head, then 149-152 s across positions 3-16, median 150 s, mean 150.3 s, a 3 s drop at the head where the commit clock steps 5 s against a 2 s note step) and place the seat in its segment. A larger lag at the head (here: git25, 155 s) is the commit pass starting ahead of the note pass, not slowness | 5 | 5 | 4 | **4.70** |
| 2 | State wave position on both clocks with both denominators before any latency sentence: full-wave position on G, allocated-filtered position on B (here: 1st/17 G at 0 s/43 s; 1st/16 B at 0 s/40 s — same numerator, different denominators, not the same position). Where the brief publishes only a subset of B clocks (here: 16 of 17, the git11 commit unallocated), say so | 5 | 4 | 4 | **4.40** |
| 3 | Verify squash equivalence in-clone before citing a LANDED sha: ancestor-of-HEAD, subject carries the row id, parent/child are the wave neighbours, tree diff empty for the landed path (here: all four pass for 73d5c28, E6/E8). A sha prefix in note text is a claim, not a check | 4 | 5 | 4 | **4.30** |
| 4 | Refuse READY->LANDED as a point when the hub READY clock is unpublished: bound it from code order plus the filed clock, carry n/p in every table, and never tighten the bound with a cross-clock offset (F4: here (155 s, 3191 s] honestly, 155 s temptingly) | 5 | 4 | 2 | **3.80** |
| 5 | Claim first-try only as searched negative evidence, both sources named: brief blocked/FIX list exclusion + in-clone `git log --grep` count for the row (here: excluded from the HELP-blocked list and from any separate blocked row; count 1). "Landed, therefore first-try" is circular | 4 | 4 | 3 | **3.70** |
| 6 (REJECTED) | Rank seats by their commit->LANDED-note lag: git25 (155 s) would rank "slowest" and the flat-band seats (149 s) "fastest" — ranking the head's commit-clock lead over the note clock, not seats. The spread here is wave structure end to end | 1 | 5 | 1 | **2.20** |

Winner: rule 1 — revised again by this wave. The predecessor studies' winners
assumed the offset could be summarized as a band, a creep, or a
plateau-then-decline; here the band is 6 s wide with a 3 s drop at the head
driven by the commit clock stepping 5 s against a 2 s note step, so the rule
as applied must publish the structure (segments, where the G steps exceed the
B steps and the lag steps), not just min/median/max. Rules 2-3 extract what the
wave does prove (identical order on the shared 16; the sha is really in this
clone, tree-equal). Rule 4 keeps the one number nobody published (READY)
unpublished. Rule 6 is rejected outright. This is the third distinct offset
shape for the same seat across three waves (plateau-then-decline 200-233 s,
monotone creep 142-144 s, head drop then flat band 149-155 s) — no single
shape transfers, so the rule must always be re-measured per wave.

First executable step (rules 1+3, as its own builder row, no code in this
study row): a landing-offset readout that, for a named LANDED window, joins
hub LANDED notes with in-clone committer times and prints per row: position
on both clocks with both denominators, lag, wave offset structure (range,
median, the segment break where G gaps first exceed B gaps, and the lag step at
it), ancestor check and tree-diff check per sha — stamping n/p on any
unpublished hub clock (here: the git11 commit, unallocated). Red first: a
fixture window whose notes are shifted a constant +150 s from the commits must
pass a "constant offset" completeness check only if the readout also reports
the head drop at the stretched first gap (today a median-only readout would
happily rank this wave's head seat by its 155 s lag); and a fixture sha absent
from the clone must fail the equivalence check; then green when the readout
reproduces this file's wave table (17 rows, 16 lags 149-155 s, git25 1st/17
G and 1st/16 B at 155 s) from the hub export plus `git log`. Check:
`python3 -m pytest -q` green on the readout's own tests.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded
from the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation, sibling allocations, wave freeze
  clocks, HELP-blocked list, fill38 remainder notes and scoped-landed count —
  2026-12-12 — row t_2612121138098e087e brief (hub), quoted in E1-E8 and
  the wave table
- S2 (tool): git show/log committer times, subjects, parents and tree diffs
  for the 17 wave shas, incl. 73d5c28 — 2026-12-12 (commits) / read
  2026-12-12 — `git log`/`git show`/`git diff` in this repo at HEAD
  43a2505e042e
- S3 (tool): supervisor SEEN/READY posting semantics — 2026-12-12 (code
  read) — `burst/supervisor.py:490-491` (this repo)
- S4 (tool): dated-source freshness classes and thresholds — 2026-12-12
  (code read) — `tools/study_freshness_check.py:1-11` (this repo)
- S5 (method): predecessor landing study (claimed-stuck payload), clock
  definitions and cohort reading — 2026-12-12 —
  `studies/git25-pool-health-claimed-stuck-1212.md` (this repo, landed as
  73d5c28)
- S6 (method): wave29 landing study, clock definitions and plateau-then-decline
  offset reading — 2026-12-12 — `studies/git25-wave29-landing-1212.md` (this
  repo, landed as 5cb792f6e077)
- S7 (method): wave36 first-flip study, first-flip tiers and allocated-vs-wave
  disclaimer — 2026-12-12 — `studies/git25-wave36-firstflip-1212.md` (this
  repo)
- S8 (method): READY-to-LANDED latency study, wave compression and bounds
  discipline — 2026-12-10 — `studies/ready-to-landed-latency-1210.md`
  (this repo)
- S9 (method): filing-to-claim latency study, leg split and censoring
  discipline — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this
  repo)
- S10 (method): lander wave batching study, sequential-drain reading and
  clock boundary — 2026-12-11 — `studies/lander-wave-batching-1210.md`
  (this repo)

Dated sources inside their class: S1-S10 = 10. Interval, ordering, share and
median arithmetic over the dated G+B clocks above is proven math, flagged
here and excluded from that count.

## Risks / what would refute this study

- If a hub export publishes this row's SEEN/READY note timestamps, F4's
  refusal should be replaced with the measured READY->LANDED leg; F1-F3
  and F5 do not depend on it (F5(a) would only strengthen).
- If the lander's push log shows the 17 commits were pushed at their
  committer times and the board flips ticked at a uniform 2-3 s behind them,
  F2's head-drop-then-flat-band gains its mechanism (flip pass at fixed cadence,
  commit pass leading by 5 s at the head); if instead the hub clock is shown
  skewed, the mechanism is skew. Either refutes any per-seat reading of the
  lag (rule 6 stays rejected); neither changes the range, order or positions.
- If committer timestamps are shown to be preserved original branch-commit
  times (replayed with dates intact), then the linear parent chain (E6) —
  not the times — is the lander evidence, and the filed->commit leg (3036 s)
  must be recomputed against the agent-branch commits, which are not in this
  clone. F3 (tree/ancestor) is unaffected.
- If the 17th commit's (git11) hub LANDED clock is published — it is
  unallocated in this brief — F1's B denominator becomes 17 and the B span/
  share recompute; git25's B position would not move (git11 sits after it on
  G). F2's lag segment structure is stated on the allocated 16 and would
  extend, not collapse.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount
  at a later freeze supersedes the B cells, and every D value here is then
  recomputed, not patched.
- The audited row's payload is a study row, not a code change: if a later
  audit finds a FIX round for this row, it would appear as a second commit
  naming t_2612121034093c29d4 — E8's count of 1 would be refuted and F5
  would weaken accordingly.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git25-wave174-landing-1212.md` -> see checker-reported count (>=5
  satisfied by the evidence table and sources above).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git25-wave174-landing-1212.md` -> exit 0 expected (dated sources
  S1-S10 all 2026-12-10..2026-12-12, within 60 days of 2026-12-12).
- Derived-number audit (stdlib recomputation 2026-12-12): lags over the
  allocated 16 range 149-155 s, median 150 s, mean 150.3 s; git25 lag 155 s,
  filed->commit 3036 s, filed->LANDED 3191 s; G span 43 s (17 rows) / B span
  40 s (16 rows); order identical on the shared 16; head drop 3 s at the
  git25->git26 gap (5 s G vs 2 s B) — all match the tables above.
- Full suite: see checker-reported `python3 -m pytest -q` pass count on the
  RESULT line.

## READY note (for row t_2612121138098e087e)

`READY burst/t_2612121138098e087e <sha>` — this row adds only
`studies/git25-wave174-landing-1212.md`. Landing audit (2026-12-12 wave):
git25's t_2612121034093c29d4 verified in-clone as 73d5c28 (ancestor of
HEAD, subject carries the row, tree-equal, 1 file/320 insertions, parent
9590ec7); 1st of 17 landings on the commit clock (11:24:45Z G), 1st of 16 on
the allocated-note clock (11:27:20Z B); the 155 s commit->note lag sits at the
head of a head-drop-then-flat-band structure (wave range 149-155 s, median
150 s) — wave structure, not a seat latency; READY clock unpublished, latency
refused ((155 s, 3191 s]); first-try on searched negative evidence (HELP-blocked
list and any separate blocked row exclude this seat; 1 commit in clone names it).
CHECK outputs in the section above.

## FILES

studies/git25-wave174-landing-1212.md (new — this row's only changed file)