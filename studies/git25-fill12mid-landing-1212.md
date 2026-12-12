# Fill12mid landing (git25): the 01:42:41Z LANDED note vs its 01:39:41Z main commit

Study date: 2026-12-12
Seat: git25 · This row: t_26121201502817d7b4 (SL-GOAL fill21, cycle121 replacements) · Audited landed row: t_2612120045285e5d92 · Slug: `git25-fill12mid-landing-1212`
Files: studies/git25-fill12mid-landing-1212.md (new, this file only)

Topic, in the brief's own words: "git25 -> studies/git25-fill12mid-landing-1212.md —
t_2612120045285e5d92 LANDED 87faff5f5fa3 01:42:41Z." The brief adds the standing audit for
every seat: the row's full note chain (SEEN/BURST/mirror -> READY at/by -> LANDED note
sha/at), READY->LANDED latency, first-try or not, then >=5 dated sources and a ranked
fleet lesson; and "verify squash equivalence yourself, do not assume it." This file owns
git25's seat in that 2026-12-12 cohort landing only. It does not re-derive the landed
row's own content: that row is the predecessor study `own-fill12-burst-mid-1210`, which
landed as the very commit audited here (87faff5f5fa3, 278 insertions, one file).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is absent in
this checkout (`ls tools/` returns `study_freshness_check.py` only, measured 2026-12-12),
so per in-tree precedent the note ships inside the deliverable.

- ASKS: one dated-source landing audit of git25's landed row t_2612120045285e5d92 from
  hub/brief evidence to a ranked conclusion: full note chain with timestamps, the LANDED
  sha verified (not assumed), READY->LANDED latency, first-try or not, >=5 dated sources.
  Deliverable is the one allocated file; no code, no other study touched.
- BEST: reuse-after-audit. The landed file, its clock definitions (G/B/D) and its refused
  SEEN leg already exist in-tree (Prior work 1). The gap owned here is the landing itself:
  nobody has yet joined the brief's LANDED-note clocks (01:42:24Z-01:43:19Z) to the
  in-clone committer clocks of the same 23 shas (01:39:23Z-01:40:17Z) and read what the
  join does and does not prove about position, latency and first-try status.
- DATA: measured 2026-12-12 in this checkout at HEAD 73d19559f212. In-clone clocks (G):
  `git show`/`git log` committer times, subjects and parents for all 23 wave shas;
  row-id filing clock 2026-12-12T00:45:28Z for the audited row. Brief/hub clocks
  (B, labelled throughout, never invented): LANDED note 2026-12-12T01:42:41Z for this
  row and the 22 sibling LANDED clocks, cohort flush window 01:39Z-01:43:19Z, leader
  probe freeze 2026-12-12T01:49:57Z (OPEN=0 for this seat), FIX->todo trio git5/git14/git41.
  Hub SEEN/BURST/READY note timestamps for this row are published nowhere in the brief or
  this clone — refused, not estimated (F4). Every delta recomputed this session with
  stdlib `datetime` subtraction from the G+B clocks; derived values labelled D.
- PLAN: (1) stand-down check; (2) verify the LANDED sha in git (ancestor, subject,
  tree equality, parent chain); (3) evidence table separating G from B clocks;
  (4) 23-row wave table joining both clocks per row; (5) findings on position, the
  commit->LANDED-note offset, latency bounds and first-try evidence; (6) ranked rules
  scored with a named winner and first executable step; (7) checker runs the brief
  CHECK, the freshness tool and the full suite.
- DONE-10/10: this file exists on the branch; evidence table carries row ids +
  timestamps and the LANDED sha with provenance and freeze times; >=5 dated sources in
  class; ranked rules >=3 scored with a winner; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` passes; full suite green as reported by the
  checker; `git status` shows only this one studies file added by this row (the harness
  `opencode.json` edit present at start is not committed, per the predecessor's DONE-10/10).

Stand-down (done-when 0): checked 2026-12-12 before writing — no file at this slug in
`studies/` listing, and `git log --all --grep` for the slug/row returns only the audited
landing commit, so no sibling row landed it first.

## Question

For git25's landed row t_2612120045285e5d92 — LANDED note 2026-12-12T01:42:41Z, sha
87faff5f5fa3 (B) — what is the full note chain that can honestly be reconstructed, is
the brief's sha the squash-equivalent commit in this clone, what are its wave position
and READY->LANDED latency, and was it first-try?

Definitions (provenance per line: **G** = git/in-clone measured this run, **B** =
brief/hub-supplied, **D** = derived by stdlib subtraction this run from G+B clocks;
freeze clocks in the evidence table):

- **LANDED note** = the hub note text quoted by the brief ("LANDED <sha> on fleet main
  by burst_lander"), clock B. **Committer clock** = the `git log` committer time of
  that sha on main, clock G. They are different clocks and are never conflated; a
  subtraction across them is labelled D and read as an offset, never as a seat leg.
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock. The
  READY clock is unpublished for this row, so this file reports a bound, not a point (F4).
- **First-try** = no FIX note / FIX->todo flip for the row before its landing, evidenced
  by (a) the brief's FIX list and (b) a negative in-clone search for a second commit
  naming the row. Both legs are labelled; neither is a hub export.

## Prior work read first (named, read 2026-12-12 before writing)

1. `studies/own-fill12-burst-mid-1210.md` (git25, 2026-12-12) — the landed row's own
   study: this seat's predecessor burst position (6th of 7, 2026-12-11), the G/B/D clock
   definitions reused here, its refused SEEN leg, and its in-file READY-note draft
   (`:267-274`). This file audits that row's landing; it does not re-derive its content.
2. `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10) — wave compression:
   waits end by a wave event, not per-row service; interval bounds over invented
   medians. Reused for the latency-bound discipline (F4).
3. `studies/filing-claim-latency-1210.md` (git25, 2026-12-11) — leg split and the
   censoring fault in complete-only medians. Reused: n/p cells are carried, never dropped
   or interpolated from neighbours.
4. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — saturated drains land
   seconds apart in one sequential pass. Boundary carried from Prior work 1: that wave
   is git-clock; this cohort's LANDED clocks are hub-note-clock.
5. `burst/supervisor.py:31-33,437-451` (read 2026-12-12) — BURST notes post on no-change
   / push-failure / red tests; SEEN then READY post only after green pytest and a
   successful push, in that order (`:448-449`). Reused for what the missing hub notes
   would have meant, and for the code-order bound in F4.
6. `tools/study_freshness_check.py:2-8,30,65-77` (read 2026-12-12) — dated-source
   classes: tool >60 days stale, method >2 years stale, against the `Study date:` line.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_2612120045285e5d92, git25) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding) | 2026-12-12T00:45:28Z | G (id t_2612120045285e5d92; method Prior work 1 `:32-33`) |
| E2 | SEEN note (clock + agent-seconds) | **n/p — refused (F4)** | hub notes absent from this clone |
| E3 | BURST note (any) | **n/p — none quoted in brief** | B (brief quotes none for git25) |
| E4 | Mirror artifact in clone | predecessor file's READY-note draft, `own-fill12-burst-mid-1210.md:267-274` | G (agent-written text in the landed file, not a hub note) |
| E5 | READY note (at/by) | **n/p — refused (F4)**; code order: after green pytest + push, SEEN first (`burst/supervisor.py:448-449`) | G code semantics; hub clock B-absent |
| E6 | Commit on fleet main | 87faff5f5fa375cd504a6b1e692982c28cb4c9a2, committer 2026-12-12T01:39:41Z (2026-12-11T20:39:41-05:00), subject "...row t_2612120045285e5d92", parent a5d18746708a, child 21ebbb8d138f; 1 file, 278 insertions | G (`git show --stat`, this run) |
| E7 | LANDED note | 2026-12-12T01:42:41Z, "LANDED 87faff5f5fa3 on fleet main by burst_lander" | B (brief allocation, lander's own note text) |
| E8 | Squash equivalence | sha is ancestor of HEAD 73d19559f212; `git diff 87faff5f5fa3 HEAD -- studies/own-fill12-burst-mid-1210.md` empty; exactly 1 commit in clone names this row | G (this run) |

Freeze clocks: cohort flush window 2026-12-12T01:39Z–01:43:19Z (B, brief); leader probe
2026-12-12T01:49:57Z with OPEN=0 for this seat (B, brief); git reads in this file at
HEAD 73d19559f212 on 2026-12-12 (G). Every count below is true at those freezes, not in
general. n/p = not published in the brief or this clone. Context (B): the 26-READY
cohort landed 23 rows and sent 3 to FIX->todo (git5 t_261212004828d58736, git14
t_2612120048395b90af, git41 t_26121200484947d669); this seat is not among the FIX trio.

## Wave table — both clocks, all 23 landed rows (G committer, B LANDED note, D offset)

| Pos. | Seat | Sha (12) | Commit (G) | LANDED note (B) | LANDED − commit (D) |
|---:|---|---|---|---|---:|
| 1 | git9 | 6e1880cfd509 | 01:39:23Z | 01:42:24Z | 181 s |
| 2 | git49 | 98f054574295 | 01:39:25Z | 01:42:26Z | 181 s |
| 3 | git38 | 8be1396346d5 | 01:39:27Z | 01:42:29Z | 182 s |
| 4 | git22 | f7a66787a5b7 | 01:39:30Z | 01:42:31Z | 181 s |
| 5 | git2 (1st) | 159dda8d6eb3 | 01:39:33Z | 01:42:34Z | 181 s |
| 6 | git28 | 5b8b09c47b64 | 01:39:36Z | 01:42:36Z | 180 s |
| 7 | git27 | a5d18746708a | 01:39:39Z | 01:42:39Z | 180 s |
| 8 | **git25 (this seat)** | **87faff5f5fa3** | **01:39:41Z** | **01:42:41Z** | **180 s** |
| 9 | git26 | 21ebbb8d138f | 01:39:45Z | 01:42:44Z | 179 s |
| 10 | git12 | be3d159d8780 | 01:39:48Z | 01:42:47Z | 179 s |
| 11 | git1 (1st) | e3486638b0cb | 01:39:50Z | 01:42:49Z | 179 s |
| 12 | git23 | 3c742d487693 | 01:39:52Z | 01:42:51Z | 179 s |
| 13 | git7 | fd738b38feb9 | 01:39:54Z | 01:42:54Z | 180 s |
| 14 | git50 | 36fcd0ae3e73 | 01:39:56Z | 01:42:57Z | 181 s |
| 15 | git24 | d4f9f656ecd4 | 01:39:58Z | 01:42:59Z | 181 s |
| 16 | git30 | 5cb2a0a11068 | 01:40:00Z | 01:43:02Z | 182 s |
| 17 | git29 | adfdcc628796 | 01:40:07Z | 01:43:04Z | 177 s |
| 18 | git10 | ea076dbd4182 | 01:40:09Z | 01:43:07Z | 178 s |
| 19 | git4 | f6a726079911 | 01:40:11Z | 01:43:09Z | 178 s |
| 20 | git3 | dd02060e10a7 | 01:40:12Z | 01:43:11Z | 179 s |
| 21 | git8 | e3fb2b3b81f5 | 01:40:14Z | 01:43:14Z | 180 s |
| 22 | git1 (2nd) | 03c3e1340312 | 01:40:16Z | 01:43:17Z | 181 s |
| 23 | git2 (2nd) | b2ce2e3a36b6 | 01:40:17Z | 01:43:19Z | 182 s |

Derived wave numbers (D): commit order (G) and LANDED-note order (B) are the same
permutation of the 23 rows; distinct seats = 21 (git1 and git2 each landed twice).
Commit-clock span 54 s (01:39:23Z–01:40:17Z), LANDED-note span 55 s (01:42:24Z–01:43:19Z);
22 gaps on each clock, 21 of 22 agree within 1 s, the exception is git30->git29
(commit gap 7 s, note gap 2 s). Offset (LANDED − commit) range 177–182 s, median 180 s,
mean 180.04 s — this seat exactly on the median.

Audited-row legs (D): filed->commit(G) 3253 s; filed->LANDED-note(B) 3433 s;
commit(G)->LANDED-note(B) offset 180 s; LANDED offset from head +17 s of the 55 s span
(30.9%); commit offset from head +18 s of the 54 s span (33.3%); gap-in 2 s on both
clocks (from git27); gap-out 3 s on the note clock, 4 s on the commit clock (to git26).

## Findings

**F1 — Position is 8th of 23 on both clocks; "fill12mid" names the predecessor burst,
not this wave.** In the 2026-12-12 landing wave this seat is early-third (offset 17 s
of 55 s, 30.9%, D), with a neighbour 2 s before and 3–4 s after — a mid-drain seat
inside the wave, not its midpoint. The slug's "mid" is inherited from the landed file's
own subject (mid seat of the 2026-12-11 fill12 burst, Prior work 1), and must not be
read as "middle of the 23". Both clocks agree on position, gaps (2 s in) and order —
the one reading this wave supports without qualification.

**F2 — The 180 s commit->LANDED-note offset is a clock/process offset, not a seat
latency.** All 23 offsets lie in 177–182 s (spread 5 s, D) with identical row order
and 21 of 22 gaps matching within 1 s. No per-seat service process produces a
177–182 s band across 21 seats while preserving order and gaps to the second; a
systematic ~180 s displacement between the committer clock (lander replay onto main,
01:39:23Z–01:40:17Z, one linear parent chain, G) and the hub LANDED-note clock
(01:42:24Z–01:43:19Z, B) does — whether as hub-clock skew, a batched board-flip pass
~3 minutes behind the pushes, or preserved committer timestamps replayed by the lander.
The cause is not decidable from this clone (Risks), and it does not need to be: any
reading of the 180 s as "this seat waited 180 s" is refuted by the wave-wide band.
The single anomaly (git30->git29: commit gap 7 s, note gap 2 s, offset drops
182 s -> 177 s) is a 5 s lander-side pause absent from the note clock — further
evidence the two clocks are stamped by different passes, not one event.

**F3 — Squash equivalence is verified in-clone, not assumed from the note text.** The
brief's LANDED sha prefix 87faff5f5fa3 is the prefix of exactly one commit in this
clone (E6/E8): its subject names the audited row, its parent is the previous wave
commit (a5d18746708a, git27) and its child the next (21ebbb8d138f, git26), it is an
ancestor of HEAD, and its tree version of the landed file is byte-identical to HEAD's
(empty diff). The landed payload is one file, 278 insertions — the predecessor study,
nothing else. Prefix match alone would not have proved any of this; the checks above
are the audit the brief asked for, and they pass for this seat. (Verified for this
seat only; sibling shas were verified to exist with matching subjects/committer times
in the wave table, but their trees were not diffed here.)

**F4 — READY->LANDED latency is refused as a point; the honest bound is wide.** The
hub READY clock for this row is n/p (E5), and its SEEN/BURST clocks are likewise n/p
(E2/E3) — the clone contains only the agent-written READY-note draft inside the landed
file (E4), which is a mirror of intent, not a hub timestamp. By code order
(`burst/supervisor.py:448-449`: SEEN, then READY, only after green tests and a
successful push; landing after READY) the READY clock lies in (filed 00:45:28Z,
LANDED-note 01:42:41Z], so READY->LANDED lies in [0 s, 3433 s] from B+G clocks alone —
and even the 180 s commit offset (F2) cannot tighten it from below, because the
committer clock and the note clock are displaced by that very offset. The predecessor
file's commit->LANDED leg (153 s, 2026-12-11 burst) was computable because its brief
published sibling SEEN clocks; this brief publishes none for git25, so this file
refuses where that one could compute. Neighbour LANDED clocks (2 s / 3 s away) bound
only the landing, never the missing READY leg — the same refusal as Prior work 1, F4.

**F5 — First-try: no FIX evidence in either source, stated at that strength.** (a) The
brief's FIX->todo trio is git5/git14/git41 (E-context); git25 is not in it, and this
seat's OLD blocked row is a different row entirely (brief allocation for git28 notes
the same pattern; for git25 no blocked-row caveat is listed). (b) In-clone, exactly one
commit names t_2612120045285e5d92 (`git log --all --grep`, count 1, E8) — no second
READY-shaped commit supersedes a first. Together: first-try landing of this row in
this wave, on the evidence available. The hub FIX-note stream itself is n/p in this
clone, so "no FIX was ever posted" is a stronger claim than this file makes.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30, measurability
0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Never read LANDED-note minus committer clock as a seat latency: publish the wave offset band first (here 177–182 s, median 180 s, order preserved) and label any residual per-row difference against that band. A seat inside the band (here: 180 s, exactly median) has no measured queue leg at all | 5 | 5 | 4 | **4.70** |
| 2 | State wave position on both clocks with both denominators before any latency sentence: full-wave position, offset share and gaps on G and on B (here: 8th/23 on both; +18 s/54 s commit, +17 s/55 s note; gaps 2 s in, 4 s/3 s out). Agreement between clocks is itself the finding (F1/F2) | 5 | 4 | 4 | **4.40** |
| 3 | Verify squash equivalence in-clone before citing a LANDED sha: ancestor-of-HEAD, subject carries the row id, parent/child are the wave neighbours, tree diff empty for the landed path (here: all four pass for 87faff5f5fa3, E6/E8). A sha prefix in note text is a claim, not a check | 4 | 5 | 4 | **4.30** |
| 4 | Refuse READY->LANDED as a point when the hub READY clock is unpublished: bound it from code order plus the filed clock, carry n/p in every table, and never tighten the bound with a cross-clock offset (F4: here [0 s, 3433 s] honestly, 180 s temptingly) | 5 | 4 | 2 | **3.80** |
| 5 | Claim first-try only as searched negative evidence, both sources named: brief FIX list exclusion + in-clone `git log --grep` count for the row (here: excluded; count 1). "Landed, therefore first-try" is circular | 4 | 4 | 3 | **3.70** |
| 6 (REJECTED) | Rank seats by their commit->LANDED-note offset: the 177–182 s spread here is one lander pause (git30->git29, F2) plus ±1 s stamp jitter on a ~180 s systematic displacement; ranking git25 (180 s) against git29 (177 s) would rank clocks, not seats | 1 | 5 | 1 | **2.20** |

Winner: rule 1. It is the rule this wave exists to teach: the join of the two clocks
that looks most like a latency (180 s, every row, this seat on the median) is the
least seat-like number in the file — a wave-wide displacement with order and gaps
preserved to the second. Rules 2–3 then extract what the wave does prove (identical
position/order on both clocks; the sha is really in this clone, tree-equal). Rule 4
keeps the one number nobody published (READY) unpublished. Rule 6 is rejected outright.

First executable step (rules 1+3, as its own builder row, no code in this study row):
a landing-offset readout that, for a named LANDED window, joins hub LANDED notes with
in-clone committer times and prints per row: position on both clocks, offset, wave
offset band (min/median/max), ancestor check and tree-diff check per sha — stamping
n/p on any unpublished hub clock. Red first: a fixture window whose notes are shifted
a constant +180 s from the commits must fail a "per-seat latency" completeness check
(today it would happily rank seats by stamp jitter), and a fixture sha absent from the
clone must fail the equivalence check; then green when the readout reproduces this
file's wave table (23 rows, band 177–182 s, git25 8th/23 at 180 s) from the hub export
plus `git log`. Check: `python3 -m pytest -q` green on the readout's own tests.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12; method
sources within 2 years; proven math flagged in prose and excluded from the count.
Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation, sibling allocations, cohort freeze clocks,
  FIX trio and LANDED-note shas — 2026-12-12 — row t_26121201502817d7b4 brief (hub),
  quoted in E1-E8 and the wave table
- S2 (tool): git show/log committer times, subjects, parents and tree diffs for the
  23 wave shas, incl. 87faff5f5fa3 — 2026-12-12 (commits) / read 2026-12-12 —
  `git log`/`git show`/`git diff` in this repo at HEAD 73d19559f212
- S3 (tool): supervisor SEEN/READY posting semantics and BURST triggers — 2026-12-12
  (code read) — `burst/supervisor.py:31-33,437-451` (this repo)
- S4 (tool): dated-source freshness classes and thresholds — 2026-12-12 (code read) —
  `tools/study_freshness_check.py:2-8,30,65-77` (this repo)
- S5 (method): predecessor mid-burst study, clock definitions and refused SEEN leg —
  2026-12-12 — `studies/own-fill12-burst-mid-1210.md` (this repo, landed as 87faff5f5fa3)
- S6 (method): READY-to-LANDED latency study, wave compression and bounds discipline —
  2026-12-10 — `studies/ready-to-landed-latency-1210.md` (this repo)
- S7 (method): filing-to-claim latency study, leg split and censoring discipline —
  2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo)
- S8 (method): lander wave batching study, sequential-drain reading and clock boundary —
  2026-12-11 — `studies/lander-wave-batching-1210.md` (this repo)

Dated sources inside their class: S1-S8 = 8. Interval, ordering, share and median
arithmetic over the dated G+B clocks above is proven math, flagged here and excluded
from that count.

## Risks / what would refute this study

- If a hub export publishes this row's SEEN/READY note timestamps, F4's refusal should
  be replaced with the measured READY->LANDED leg; F1-F3 and F5 do not depend on it
  (F5(a) would only strengthen).
- If the lander's push log shows the 23 commits were pushed at their committer times
  and the board flips were batched ~180 s later, F2's "systematic displacement" gains
  its mechanism (batched flips); if instead the hub clock is shown skewed +180 s
  against git's, the mechanism is skew. Either refutes any per-seat reading of the
  offset (rule 6 stays rejected); neither changes the band, order or positions.
- If committer timestamps are shown to be preserved original branch-commit times
  (replayed with dates intact), then the linear parent chain (E6) — not the times —
  is the lander evidence, and the filed->commit leg (3253 s) must be recomputed
  against the agent-branch commits, which are not in this clone. F3 (tree/ancestor)
  is unaffected.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a later
  freeze supersedes the B cells, and every D value here is then recomputed, not patched.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-fill12mid-landing-1212.md` -> 42, exit 0 (>=5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git25-fill12mid-landing-1212.md` -> exit 0, no STALE line (dated=11, oldest=2026-12-10, reference=2026-12-12).
- Derived-number audit (stdlib recomputation 2026-12-12): offsets 23-row range
  177-182 s, median 180 s, mean 180.04 s; git25 offset 180 s, filed->commit 3253 s,
  filed->LANDED 3433 s; spans 54 s (G) / 55 s (B); order identical on both clocks —
  all match the tables above.
- Full suite: see checker-reported `python3 -m pytest -q` pass count on the RESULT line.

## READY note (for row t_26121201502817d7b4)

`READY burst/t_26121201502817d7b4 <sha>` — this row adds only
`studies/git25-fill12mid-landing-1212.md`. Landing audit (2026-12-12 wave): git25's
t_2612120045285e5d92 verified in-clone as 87faff5f5fa3 (ancestor of HEAD, subject
carries the row, tree-equal, 1 file/278 insertions, parent a5d18746708a); 8th of 23
landings on both clocks (commit 01:39:41Z G, LANDED note 01:42:41Z B); the 180 s
commit->note offset sits mid-band (177-182 s wave-wide) and is a clock/process
offset, not a seat latency; READY clock unpublished, latency refused ([0 s, 3433 s]);
first-try on searched negative evidence (brief FIX trio excludes git25; 1 commit in
clone names the row). CHECK outputs in the section above.

## FILES

studies/git25-fill12mid-landing-1212.md (new — this row's only changed file)
