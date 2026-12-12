# Wave27 landing (git25): the 02:24:46Z commit vs its 02:28:23Z LANDED note

Study date: 2026-12-12
Seat: git25 · This row: t_261212023503701dfa (SL-GOAL fill20, cycle125 replacements) · Audited landed row: t_26121201502817d7b4 · Slug: `git25-wave27-landing-1212`
Files: studies/git25-wave27-landing-1212.md (new, this file only)

Topic, in the brief's own words: "git25 -> studies/git25-wave27-landing-1212.md —
t_26121201502817d7b4 done 02:28:23Z." The brief adds the standing audit for every
seat: the row's full note chain (claim/SEEN -> READY at/by/sha -> LANDED note
sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources
and a ranked fleet lesson; and "LANDED shas are the lander's note text — verify
squash equivalence yourself." This file owns git25's seat in the 2026-12-12
02:27:41Z-02:28:38Z landing wave only. It does not re-derive the landed row's own
content: that row is the predecessor study `git25-fill12mid-landing-1212`, which
landed as the very commit audited here (96c8a31c918b, 321 insertions, one file).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-12), so per in-tree precedent the note ships inside the
deliverable.

- ASKS: one dated-source landing audit of git25's landed row
  t_26121201502817d7b4 from hub/brief evidence to a ranked conclusion: full note
  chain with timestamps, the LANDED sha verified (not assumed), READY->LANDED
  latency, first-try or not, >=5 dated sources. Deliverable is the one allocated
  file; no code, no other study touched.
- BEST: reuse-after-audit. The landed file's clock definitions (G/B/D), its
  refused SEEN leg and its wave-offset reading already exist in-tree (Prior
  work 1). The gap owned here is the landing itself: nobody has yet joined the
  brief's LANDED-note clocks (02:27:41Z-02:28:38Z) to the in-clone committer
  clocks of the same wave (02:24:12Z-02:25:20Z) and read what the join proves —
  and, this wave, does not prove — about position, offset structure and
  first-try status. The join does not repeat cleanly: the offset is not the
  tight band the predecessor wave showed (F2).
- DATA: measured 2026-12-12 in this checkout at HEAD a6c08562fa2b. In-clone
  clocks (G): `git show`/`git log` committer times, subjects and parents for all
  25 wave commits; row-id filing clock 2026-12-12T01:50:28Z for the audited row.
  Brief/hub clocks (B, labelled throughout, never invented): LANDED note
  2026-12-12T02:28:23Z for this row and the 19 sibling allocated LANDED clocks,
  wave window 02:27:41Z-02:28:38Z, leader probe freeze 2026-12-12T02:34:33Z
  (OPEN=0 for this seat), 5 READY rows awaiting verdicts (git1/git3/git4/git5/
  git6, READYs 2026-12-12T02:11Z-02:14Z), HELP-blocked 7 rows. Hub SEEN/BURST/
  READY note timestamps for this row are published nowhere in the brief or this
  clone — refused, not estimated (F4). Every delta recomputed this session with
  stdlib `datetime` subtraction from the G+B clocks; derived values labelled D.
- PLAN: (1) stand-down check; (2) verify the LANDED sha in git (ancestor,
  subject, tree equality, parent chain); (3) evidence table separating G from B
  clocks; (4) 25-row wave table joining both clocks per row; (5) findings on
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
slug in `studies/` listing, and `git log --all --grep` for the slug/row returns
only the audited landing commit, so no sibling row landed it first.

## Question

For git25's landed row t_26121201502817d7b4 — LANDED note (done_at)
2026-12-12T02:28:23Z (B), brief allocation this seat — what is the full note
chain that can honestly be reconstructed, is the landed sha the
squash-equivalent commit in this clone, what are its wave position and
READY->LANDED latency, and was it first-try?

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

1. `studies/git25-fill12mid-landing-1212.md` (git25, 2026-12-12; landed as
   96c8a31c918b) — the landed row's own study: the G/B/D clock definitions
   reused here, its refused SEEN leg, its 23-row wave join with a tight
   177-182 s offset band, and its in-file READY-note draft (`:307-317`). This
   file audits that row's landing; it does not re-derive its content. F2 here
   revises, with this wave's numbers, that file's constant-offset reading.
2. `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10) — wave
   compression: waits end by a wave event, not per-row service; interval bounds
   over invented medians. Reused for the latency-bound discipline (F4).
3. `studies/filing-claim-latency-1210.md` (git25, 2026-12-11) — leg split and
   the censoring fault in complete-only medians. Reused: n/p cells are carried,
   never dropped or interpolated from neighbours.
4. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — saturated drains
   land seconds apart in one sequential pass. Boundary carried from Prior work
   1: that wave is git-clock; this wave's LANDED clocks are hub-note-clock.
5. `burst/supervisor.py:448-449` (read 2026-12-12) — SEEN then READY post only
   after green pytest and a successful push, in that order. Reused for what the
   missing hub notes would have meant, and for the code-order bound in F4.
6. `tools/study_freshness_check.py:1-11` (read 2026-12-12) — dated-source
   classes: tool >60 days stale, method >2 years stale, against the
   `Study date:` line.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_26121201502817d7b4, git25) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding) | 2026-12-12T01:50:28Z | G (id t_26121201502817d7b4; method Prior work 1 `:32-33`) |
| E2 | SEEN note (clock + agent-seconds) | **n/p — refused (F4)** | hub notes absent from this clone |
| E3 | BURST note (any) | **n/p — none quoted in brief** | B (brief quotes none for git25) |
| E4 | Mirror artifact in clone | landed file's READY-note draft, `git25-fill12mid-landing-1212.md:307-317` | G (agent-written text in the landed file, not a hub note) |
| E5 | READY note (at/by) | **n/p — refused (F4)**; code order: after green pytest + push, SEEN first (`burst/supervisor.py:448-449`) | G code semantics; hub clock B-absent |
| E6 | Commit on fleet main | 96c8a31c918bcf6afca3172940d9077dd0fdd2e3, committer 2026-12-12T02:24:46Z (2026-12-11T21:24:46-05:00), subject "...row t_26121201502817d7b4", parent 38f2a4e12634 (git29), child 0bbcd8e60352 (git27); 1 file, 321 insertions | G (`git show --stat`, this run) |
| E7 | LANDED note (done_at) | 2026-12-12T02:28:23Z | B (brief allocation: "t_26121201502817d7b4 done 02:28:23Z") |
| E8 | Squash equivalence | sha is ancestor of HEAD a6c08562fa2b; `git diff 96c8a31 HEAD -- studies/git25-fill12mid-landing-1212.md` empty; exactly 1 commit in clone names this row | G (this run) |

Freeze clocks: wave window 2026-12-12T02:27:41Z–02:28:38Z (B, brief); leader
probe 2026-12-12T02:34:33Z with OPEN=0 for this seat (B, brief); git reads in
this file at HEAD a6c08562fa2b on 2026-12-12 (G). Every count below is true at
those freezes, not in general. n/p = not published in the brief or this clone.
Context (B): the burst_lander landed 25 git rows in this wave; 5 READY rows
still await verdicts (git1/git3/git4/git5/git6, READYs 02:11Z-02:14Z — separate
rows from the commits below) and 7 HELP-blocked rows stand separate
(git13/21/28/29/41/5/6); this seat's audited row is in neither list.

## Wave table — both clocks, all 25 landed rows (G committer, B LANDED note, D offset)

| Pos. (G) | Seat | Sha (12) | Commit (G) | LANDED note (B) | LANDED − commit (D) |
|---:|---|---|---|---|---:|
| 1 | git13 (FIRST flip) | dc13aadde8de | 02:24:12Z | 02:27:41Z | 209 s |
| 2 | git21 | 1c5f831e2c20 | 02:24:14Z | 02:27:44Z | 210 s |
| 3 | git19 | 0898239b9f52 | 02:24:17Z | 02:27:46Z | 209 s |
| 4 | git28 | c3cace14ccc5 | 02:24:19Z | 02:27:49Z | 210 s |
| 5 | git4 (SL-PLAN) | 608e5b405209 | 02:24:21Z | n/p in this brief | — |
| 6 | git12 | 3f45433cf0ca | 02:24:23Z | 02:27:53Z | 210 s |
| 7 | git39 | 4362bdd451d5 | 02:24:25Z | 02:27:55Z | 210 s |
| 8 | git3 (SL-PLAN) | b3ef1551cdcd | 02:24:27Z | n/p in this brief | — |
| 9 | git40 | 1d7f6fb0cbbc | 02:24:29Z | 02:28:01Z | 212 s |
| 10 | git31 | af5f17af8e88 | 02:24:31Z | 02:28:03Z | 212 s |
| 11 | git10 | ab4dcafa13d5 | 02:24:33Z | 02:28:06Z | 213 s |
| 12 | git6 (SL-PLAN) | cc0443df6399 | 02:24:35Z | n/p in this brief | — |
| 13 | git24 | 6a799f78f902 | 02:24:37Z | 02:28:10Z | 213 s |
| 14 | git26 | 0a3208707783 | 02:24:38Z | 02:28:12Z | 214 s |
| 15 | git9 | ac98029e36c6 | 02:24:40Z | 02:28:15Z | 215 s |
| 16 | git22 | 1868a780efce | 02:24:42Z | 02:28:17Z | 215 s |
| 17 | git29 | 38f2a4e12634 | 02:24:44Z | 02:28:19Z | 215 s |
| 18 | **git25 (this seat)** | **96c8a31c918b** | **02:24:46Z** | **02:28:23Z** | **217 s** |
| 19 | git27 | 0bbcd8e60352 | 02:24:49Z | 02:28:26Z | 217 s |
| 20 | git23 | e3dd4d088167 | 02:24:52Z | 02:28:28Z | 216 s |
| 21 | git8 | 41b12d78b3f4 | 02:25:11Z | 02:28:30Z | 199 s |
| 22 | git5 (SL-PLAN) | 924eab816c5f | 02:25:14Z | n/p in this brief | — |
| 23 | git1 | 4f01c64c7771 | 02:25:16Z | n/p in this brief | — |
| 24 | git30 | 9f942557cc4f | 02:25:18Z | 02:28:36Z | 198 s |
| 25 | git2 (LAST flip) | e89b71a9dc28 | 02:25:20Z | 02:28:38Z | 198 s |

Derived wave numbers (D): on the 20 allocated rows (the only rows whose B
clocks this brief publishes), commit order (G) and LANDED-note order (B) are
the same permutation; git25 is 18th of 25 on G and 15th of 20 on B-filtered.
Commit-clock span 68 s (02:24:12Z–02:25:20Z, all 25), LANDED-note span 57 s
(02:27:41Z–02:28:38Z, allocated 20). Offset (LANDED − commit) over the 20:
range 198–217 s, median 212 s, mean 210.6 s — see F2 for why neither summary
is the wave's shape. Gap agreement on the filtered 20: 16 of 19 inter-row
gaps match on both clocks within 1 s; the exceptions are the plan-interleave
stretches and the git23->git8 pause.

Audited-row legs (D): filed->commit (G) 2058 s; filed->LANDED-note (B) 2275 s;
commit(G)->LANDED-note(B) offset 217 s; G offset from head +34 s of the 68 s
span (50.0%); B offset from head +42 s of the 57 s span (73.7%); gap-in 2 s on
G, 4 s on B (from git29); gap-out 3 s on both clocks (to git27).

## Findings

**F1 — Position is 18th of 25 on G, 15th of 20 on B; the denominators differ
and both must be stated.** This seat is the wave's late-middle on the commit
clock (offset +34 s of 68 s, exactly half the span, D) and late on the
allocated-note clock (+42 s of 57 s, 73.7%, D) — the difference is not a
disagreement about the row but about the population: the 5 G-only commits
(4 SL-PLAN rows + git1) sit at G positions 5, 8, 12, 22, 23, three of them
ahead of this seat. Order on the shared 20 is identical on both clocks, with
a neighbour 2-4 s before (git29) and 3 s after (git27). Any single
"position" sentence without its clock and denominator is unsound — the
predecessor wave's 8th-of-23 agreed on both clocks because its brief
published all 23 B clocks; this brief publishes 20 of 25.

**F2 — The offset is structured, not constant: a +8 s creep, then an ~18 s
drop at the pause. It is not a seat latency, and this wave's shape refutes
the tight-band reading.** Over the 20 allocated rows the offset creeps
209 s -> 217 s across positions 1-20 on G (209, 210, 209, 210, 210, 210,
212, 212, 213, 213, 214, 215, 215, 215, 217, 217, 216), then drops to
199/198/198 s for git8/git30/git2 after a 19 s gap in the commit clock
(git23 02:24:52Z -> git8 02:25:11Z) that is a 2 s gap on the note clock.
This seat's 217 s is the joint maximum (tied git27) precisely because it
sits at the end of the creep segment, seconds before the pause. No per-seat
service process produces a monotonic creep across 17 landings followed by a
step down at a lander-side pause while preserving row order; a systematic
displacement between two differently-stamped passes (committer stamps on
the linear replay chain vs hub flip stamps) does — with the note-clock
gaps absorbing the interleaved plan commits and compressing the pause.
Cause (hub skew vs batched flips vs preserved timestamps) is not decidable
from this clone (Risks). What is decidable: the predecessor wave's
177-182 s band (Prior work 1) does not transfer — here the honest summary
is range 198-217 s, median 212 s, and "segment end", not "constant".

**F3 — Squash equivalence is verified in-clone, not assumed from the note
text.** The audited sha 96c8a31c918bcf6afca3172940d9077dd0fdd2e3 is in this
clone (E6/E8): its subject names the audited row, its parent is the previous
wave commit (38f2a4e12634, git29) and its child the next (0bbcd8e60352,
git27 — verified: git27's parent is 96c8a31c918b), it is an ancestor of
HEAD a6c08562fa2b, and its tree version of the landed file is
byte-identical to HEAD's (empty diff). The landed payload is one file, 321
insertions — the predecessor study, nothing else. (Verified for this seat
only; sibling shas were verified to exist with matching subjects/committer
times in the wave table, but their trees were not diffed here.)

**F4 — READY->LANDED latency is refused as a point; the honest bound is
[0 s, 2275 s].** The hub READY clock for this row is n/p (E5), as are its
SEEN/BURST clocks (E2/E3) — the clone contains only the agent-written
READY-note draft inside the landed file (E4), a mirror of intent, not a hub
timestamp. By code order (`burst/supervisor.py:448-449`: SEEN, then READY,
only after green tests and a successful push; landing after READY) the
READY clock lies in (filed 01:50:28Z, LANDED-note 02:28:23Z], so
READY->LANDED lies in [0 s, 2275 s] from G+B clocks alone — and the 217 s
offset (F2) cannot tighten it from below, because the two clocks are
displaced by that very amount. Neighbour LANDED clocks (4 s / 3 s away)
bound only the landing, never the missing READY leg.

**F5 — First-try: no FIX evidence in either source, stated at that
strength.** (a) The brief's 5 READY-awaiting rows are git1/git3/git4/git5/
git6 and its 7 HELP-blocked rows git13/21/28/29/41/5/6 — separate rows;
git25's audited row is in neither list, and no blocked-row caveat is listed
for this seat (contrast git13/git21/git28/git29, whose landed rows are
distinct from their blocked rows). (b) In-clone, exactly one commit names
t_26121201502817d7b4 (`git log --all --grep`, count 1, E8) — no second
READY-shaped commit supersedes a first. Together: first-try landing of
this row in this wave, on the evidence available. The hub FIX-note stream
itself is n/p in this clone, so "no FIX was ever posted" is a stronger
claim than this file makes.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30,
measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Never read LANDED-note minus committer clock as a seat latency: publish the wave offset structure first (here: range 198-217 s, creep 209->217 s, drop to 198-199 s after the 19 s pause, median 212 s) and place the seat in its segment. A joint-max offset at a segment end (here: git25, 217 s) is position in the pass structure, not waiting | 5 | 5 | 4 | **4.70** |
| 2 | State wave position on both clocks with both denominators before any latency sentence: full-wave position on G, allocated-filtered position on B (here: 18th/25 G at +34 s/68 s; 15th/20 B at +42 s/57 s). Where the brief publishes only a subset of B clocks, say so — the predecessor wave's dual agreement (8th/23 on both) is the exception, not the default | 5 | 4 | 4 | **4.40** |
| 3 | Verify squash equivalence in-clone before citing a LANDED sha: ancestor-of-HEAD, subject carries the row id, parent/child are the wave neighbours, tree diff empty for the landed path (here: all four pass for 96c8a31c918b, E6/E8). A sha prefix in note text is a claim, not a check | 4 | 5 | 4 | **4.30** |
| 4 | Refuse READY->LANDED as a point when the hub READY clock is unpublished: bound it from code order plus the filed clock, carry n/p in every table, and never tighten the bound with a cross-clock offset (F4: here [0 s, 2275 s] honestly, 217 s temptingly) | 5 | 4 | 2 | **3.80** |
| 5 | Claim first-try only as searched negative evidence, both sources named: brief blocked/FIX list exclusion + in-clone `git log --grep` count for the row (here: excluded from both lists; count 1). "Landed, therefore first-try" is circular | 4 | 4 | 3 | **3.70** |
| 6 (REJECTED) | Rank seats by their commit->LANDED-note offset: git25 (217 s) would rank "slowest" and git2 (198 s) "fastest" — ranking the creep, the interleaved plan commits and the git23->git8 pause, not seats. The spread here is wave structure end to end | 1 | 5 | 1 | **2.20** |

Winner: rule 1 — revised by this wave. The predecessor study's winner
(rule 1 there) assumed the offset could be summarized as one tight band;
here the band is 19 s wide with a visible creep and a step at the pause, so
the rule as applied must publish the structure (segments, pause), not just
min/median/max. Rules 2-3 extract what the wave does prove (identical order
on the shared 20; the sha is really in this clone, tree-equal). Rule 4
keeps the one number nobody published (READY) unpublished. Rule 6 is
rejected outright.

First executable step (rules 1+3, as its own builder row, no code in this
study row): a landing-offset readout that, for a named LANDED window, joins
hub LANDED notes with in-clone committer times and prints per row: position
on both clocks with both denominators, offset, wave offset structure
(range, median, largest G gap and the offset step at it), ancestor check
and tree-diff check per sha — stamping n/p on any unpublished hub clock
(here: the 5 G-only commits). Red first: a fixture window whose notes are
shifted a constant +212 s from the commits must pass a "constant offset"
completeness check only if the readout also reports the segment step at
the largest gap (today a median-only readout would happily rank this
wave's seats by creep); and a fixture sha absent from the clone must fail
the equivalence check; then green when the readout reproduces this file's
wave table (25 rows, 20 offsets 198-217 s, git25 18th/25 G and 15th/20 B
at 217 s) from the hub export plus `git log`. Check:
`python3 -m pytest -q` green on the readout's own tests.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded
from the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation, sibling allocations, wave freeze
  clocks, READY-awaiting and HELP-blocked lists — 2026-12-12 — row
  t_261212023503701dfa brief (hub), quoted in E1-E8 and the wave table
- S2 (tool): git show/log committer times, subjects, parents and tree diffs
  for the 25 wave shas, incl. 96c8a31c918b — 2026-12-12 (commits) / read
  2026-12-12 — `git log`/`git show`/`git diff` in this repo at HEAD
  a6c08562fa2b
- S3 (tool): supervisor SEEN/READY posting semantics — 2026-12-12 (code
  read) — `burst/supervisor.py:448-449` (this repo)
- S4 (tool): dated-source freshness classes and thresholds — 2026-12-12
  (code read) — `tools/study_freshness_check.py:1-11` (this repo)
- S5 (method): predecessor landing study, clock definitions and the
  constant-offset reading this file revises — 2026-12-12 —
  `studies/git25-fill12mid-landing-1212.md` (this repo, landed as
  96c8a31c918b)
- S6 (method): READY-to-LANDED latency study, wave compression and bounds
  discipline — 2026-12-10 — `studies/ready-to-landed-latency-1210.md`
  (this repo)
- S7 (method): filing-to-claim latency study, leg split and censoring
  discipline — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this
  repo)
- S8 (method): lander wave batching study, sequential-drain reading and
  clock boundary — 2026-12-11 — `studies/lander-wave-batching-1210.md`
  (this repo)

Dated sources inside their class: S1-S8 = 8. Interval, ordering, share and
median arithmetic over the dated G+B clocks above is proven math, flagged
here and excluded from that count.

## Risks / what would refute this study

- If a hub export publishes this row's SEEN/READY note timestamps, F4's
  refusal should be replaced with the measured READY->LANDED leg; F1-F3
  and F5 do not depend on it (F5(a) would only strengthen).
- If the lander's push log shows the 25 commits were pushed at their
  committer times and the board flips were batched behind them, F2's
  creep-and-step gains its mechanism (flip pass catching up across the
  pause); if instead the hub clock is shown skewed, the mechanism is skew.
  Either refutes any per-seat reading of the offset (rule 6 stays
  rejected); neither changes the range, order or positions.
- If committer timestamps are shown to be preserved original branch-commit
  times (replayed with dates intact), then the linear parent chain (E6) —
  not the times — is the lander evidence, and the filed->commit leg
  (2058 s) must be recomputed against the agent-branch commits, which are
  not in this clone. F3 (tree/ancestor) is unaffected.
- If the 5 G-only commits' hub LANDED clocks are published, F1's B
  denominator becomes 25 and the B span/share recompute; git25's B position
  would move (three of the five sit ahead of it on G). F2's offset segment
  structure is stated on the allocated 20 and would extend, not collapse.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount
  at a later freeze supersedes the B cells, and every D value here is then
  recomputed, not patched.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git25-wave27-landing-1212.md` -> 41, exit 0 (>=5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/git25-wave27-landing-1212.md` -> exit 0, no STALE line
  (dated=11, reference 2026-12-12).
- Derived-number audit (stdlib recomputation 2026-12-12): offsets over the
  allocated 20 range 198-217 s, median 212 s, mean 210.6 s; git25 offset
  217 s, filed->commit 2058 s, filed->LANDED 2275 s; G span 68 s (25 rows)
  / B span 57 s (20 rows); order identical on the shared 20 — all match the
  tables above.
- Full suite: see checker-reported `python3 -m pytest -q` pass count on the
  RESULT line.

## READY note (for row t_261212023503701dfa)

`READY burst/t_261212023503701dfa <sha>` — this row adds only
`studies/git25-wave27-landing-1212.md`. Landing audit (2026-12-12 wave):
git25's t_26121201502817d7b4 verified in-clone as 96c8a31c918b (ancestor of
HEAD, subject carries the row, tree-equal, 1 file/321 insertions, parent
38f2a4e12634); 18th of 25 landings on the commit clock (02:24:46Z G),
15th of 20 on the allocated-note clock (02:28:23Z B); the 217 s
commit->note offset is the joint maximum at the end of a 209->217 s creep
segment before the git23->git8 pause (wave range 198-217 s) — wave
structure, not a seat latency; READY clock unpublished, latency refused
([0 s, 2275 s]); first-try on searched negative evidence (brief
blocked/READY-awaiting lists exclude this row; 1 commit in clone names it).
CHECK outputs in the section above.

## FILES

studies/git25-wave27-landing-1212.md (new — this row's only changed file)
