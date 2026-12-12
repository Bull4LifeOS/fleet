# Wave29 landing (git25): the 03:26:15Z commit vs its 03:29:46Z LANDED note

Study date: 2026-12-12
Seat: git25 · This row: t_261212034050ff8ec3 (SL-GOAL fill24b, cycle133 replacements, stem `SL-GOAL study git25-wave29-landing-1212 [fill24b]`) · Audited landed row: t_261212023503701dfa · Slug: `git25-wave29-landing-1212`
Files: studies/git25-wave29-landing-1212.md (new, this file only)

Topic, in the brief's own words: "git25 -> studies/git25-wave29-landing-1212.md —
t_261212023503701dfa done 03:29:46Z." The brief adds the standing audit for every
seat: the row's full note chain (claim/SEEN -> READY at/by/sha -> LANDED note
sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources
and a ranked fleet lesson. This file owns git25's seat in the 2026-12-12
03:28:45Z-03:29:55Z landing wave only. It does not re-derive the landed row's own
content: that row is the predecessor study `git25-wave27-landing-1212`, which
landed as the very commit audited here (5cb792f6e077, 380 insertions, one file).
The audited row here is therefore the row that wrote the same-seat audit one
wave earlier; this file audits its landing, applying its own rules to it.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-12), so per in-tree precedent the note ships inside the
deliverable.

- ASKS: one dated-source landing audit of git25's landed row
  t_261212023503701dfa from hub/brief evidence to a ranked conclusion: full note
  chain with timestamps, the LANDED sha verified (not assumed), READY->LANDED
  latency, first-try or not, >=5 dated sources. Deliverable is the one allocated
  file; no code, no other study touched.
- BEST: reuse-after-audit. The predecessor same-seat study's clock definitions
  (G/B/D), its refused SEEN leg and its offset-structure reading already exist
  in-tree (Prior work 1). The gap owned here is the landing itself: nobody has
  yet joined the brief's LANDED-note clocks (03:28:45Z-03:29:55Z window) to the
  in-clone committer clocks of the same wave (03:24:53Z-03:26:33Z) and read what
  the join proves — and, this wave, does not prove — about position, offset
  structure and first-try status. The join does not repeat the predecessor
  wave's shape: the offset falls instead of creeping up (F2).
- DATA: measured 2026-12-12 in this checkout at HEAD a6574fd07902. In-clone
  clocks (G): `git show`/`git log` committer times, subjects and parents for all
  25 wave commits; row-id filing clock 2026-12-12T02:35:03Z for the audited row.
  Brief/hub clocks (B, labelled throughout, never invented): LANDED note
  2026-12-12T03:29:46Z for this row and the 23 sibling allocated LANDED clocks,
  wave window 03:28:45Z-03:29:55Z, leader probe freeze 2026-12-12T03:40:27Z
  (OPEN=0 for this seat), 7 READY rows awaiting verdicts (git2/git3/git4/git5/
  git7/git8/git29), HELP-blocked 7 rows still blocked (git13/git21/git28 named
  among the allocated seats, their blocked rows separate from their landed
  ones). Hub SEEN/BURST/READY note timestamps for this row are published nowhere
  in the brief or this clone — refused, not estimated (F4). Every delta
  recomputed this session with stdlib `datetime` subtraction from the G+B
  clocks; derived values labelled D.
- PLAN: (1) stand-down check; (2) verify the LANDED sha in git (ancestor,
  subject, tree equality, parent chain); (3) evidence table separating G from B
  clocks; (4) 25-row wave table joining both clocks per row (24 allocated B
  clocks; the 25th commit has no B clock in this brief); (5) findings on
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
slug in `studies/` listing (253 entries, no `*wave29*` file), and
`git log --all --grep=wave29` returns 0 commits, so no sibling row landed it
first.

## Question

For git25's landed row t_261212023503701dfa — LANDED note (done_at)
2026-12-12T03:29:46Z (B), brief allocation this seat — what is the full note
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

1. `studies/git25-wave27-landing-1212.md` (git25, 2026-12-12; landed as
   5cb792f6e077, this audited row's own payload) — the G/B/D clock definitions
   reused here, its refused SEEN leg, its 25-row wave join with a
   creep-then-drop offset structure (range 198-217 s), and its in-file
   READY-note draft (`:363-376`). This file audits that row's landing; it does
   not re-derive its content. F2 here revises, with this wave's numbers, that
   file's offset reading.
2. `studies/filing-claim-latency-1210.md` (git25, 2026-12-11) — leg split and
   the censoring fault in complete-only medians. Reused: n/p cells are carried,
   never dropped or interpolated from neighbours.
3. `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10) — wave
   compression: waits end by a wave event, not per-row service; interval bounds
   over invented medians. Reused for the latency-bound discipline (F4).
4. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — saturated drains
   land seconds apart in one sequential pass. Boundary carried from Prior work
   1: that wave is git-clock; this wave's LANDED clocks are hub-note-clock.
5. `burst/supervisor.py:490-491` (read 2026-12-12) — SEEN then READY post only
   after green pytest and a successful push, in that order. Reused for what the
   missing hub notes would have meant, and for the code-order bound in F4.
6. `tools/study_freshness_check.py:1-11` (read 2026-12-12) — dated-source
   classes: tool >60 days stale, method >2 years stale, against the
   `Study date:` line.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_261212023503701dfa, git25) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding) | 2026-12-12T02:35:03Z | G (id t_261212023503701dfa; method Prior work 1) |
| E2 | SEEN note (clock + agent-seconds) | **n/p — refused (F4)** | hub notes absent from this clone |
| E3 | BURST note (any) | **n/p — none quoted in brief** | B (brief quotes none for git25) |
| E4 | Mirror artifact in clone | landed file's READY-note draft, `git25-wave27-landing-1212.md:363-376` | G (agent-written text in the landed file, not a hub note) |
| E5 | READY note (at/by) | **n/p — refused (F4)**; code order: after green pytest + push, SEEN first (`burst/supervisor.py:490-491`) | G code semantics; hub clock B-absent |
| E6 | Commit on fleet main | 5cb792f6e0778c836da47183d7cc4fb537bbc62c, committer 2026-12-12T03:26:15Z (2026-12-11T22:26:15-05:00), subject "...row t_261212023503701dfa", parent 3f1d0c0777b8 (git50), child 55e7985bc014 (git22); 1 file, 380 insertions | G (`git show --stat`, this run) |
| E7 | LANDED note (done_at) | 2026-12-12T03:29:46Z | B (brief allocation: "t_261212023503701dfa done 03:29:46Z") |
| E8 | Squash equivalence | sha is ancestor of HEAD a6574fd07902; `git diff 5cb792f6e077 HEAD -- studies/git25-wave27-landing-1212.md` empty; exactly 1 commit in clone names this row | G (this run) |

Freeze clocks: wave window 2026-12-12T03:28:45Z–03:29:55Z (B, brief, intent
line); leader probe 2026-12-12T03:40:27Z with OPEN=0 for this seat (B, brief);
git reads in this file at HEAD a6574fd07902 on 2026-12-12 (G, ~03:57Z). Every
count below is true at those freezes, not in general. n/p = not published in the
brief or this clone.
Context (B): the burst_lander landed 25 git rows in this wave; 7 READY rows
still await verdicts (git2/git3/git4/git5/git7/git8/git29 — separate rows from
the commits below), 7 HELP-blocked rows stand separate (the brief names
git13/git21/git28 among the allocated seats, each with a blocked row distinct
from its landed one); this seat's audited row is in neither list. The brief
also records, as evidence only, the git15 pause FIX landed on fleet main as
405c3d3 with proof pending the next burst run — outside this wave and this
seat, cited here only because the brief cites it. Fill15/fill3/fill2 rows are
reported 20 claimed-stuck on a mirror-lag brief-404 in the same brief; this
row's brief was readable, so that condition does not apply here.

## Wave table — both clocks, all 25 landed rows (G committer, B LANDED note, D offset)

| Pos. (G) | Seat | Sha (12) | Commit (G) | LANDED note (B) | LANDED − commit (D) |
|---:|---|---|---|---|---:|
| 1 | git36 (FIRST flip, B) | 6fcf5e0cd363 | 03:24:53Z | 03:28:45Z | 232 s |
| 2 | git13 | 5ce4a3824090 | 03:24:56Z | 03:28:48Z | 232 s |
| 3 | git26 | 08cce03e60e8 | 03:24:58Z | 03:28:51Z | 233 s |
| 4 | git49 | dbba457a8ec4 | 03:25:01Z | 03:28:54Z | 233 s |
| 5 | git39 | a7e3029178fb | 03:25:04Z | 03:28:57Z | 233 s |
| 6 | git23 | 4f03f7afc487 | 03:25:07Z | 03:28:59Z | 232 s |
| 7 | git1 | 07ef445c81d1 | 03:25:09Z | 03:29:02Z | 233 s |
| 8 | git37 | 278dd3beee3b | 03:25:12Z | 03:29:05Z | 233 s |
| 9 | git35 | c262a9678553 | 03:25:15Z | 03:29:08Z | 233 s |
| 10 | git38 | 246c51c1e438 | 03:25:18Z | 03:29:11Z | 233 s |
| 11 | git34 | 38ed789cd8de | 03:25:21Z | 03:29:14Z | 233 s |
| 12 | git46 | d05d9b962aa2 | 03:25:25Z | 03:29:17Z | 232 s |
| 13 | git33 | 6bbca5e290f1 | 03:25:31Z | 03:29:20Z | 229 s |
| 14 | git32 | 6533d20d71a4 | 03:25:35Z | 03:29:23Z | 228 s |
| 15 | git43 | a60d7a449f85 | 03:25:38Z | 03:29:26Z | 228 s |
| 16 | git27 | e746074c75f1 | 03:25:41Z | 03:29:29Z | 228 s |
| 17 | git28 | 8658839faede | 03:25:45Z | 03:29:32Z | 227 s |
| 18 | git21 | eb0cfe72c4d3 | 03:25:48Z | 03:29:35Z | 227 s |
| 19 | git30 | 59dfaf829be3 | 03:25:54Z | 03:29:38Z | 224 s |
| 20 | git40 | 59c38b0edfe7 | 03:26:00Z | 03:29:41Z | 221 s |
| 21 | git50 | 3f1d0c0777b8 | 03:26:11Z | 03:29:44Z | 213 s |
| 22 | **git25 (this seat)** | **5cb792f6e077** | **03:26:15Z** | **03:29:46Z** | **211 s** |
| 23 | git22 | 55e7985bc014 | 03:26:27Z | 03:29:49Z | 202 s |
| 24 | git24 | 1a1c07f407ac | 03:26:31Z | 03:29:51Z | 200 s |
| 25 | git6 (SL-G) | 8818f13a4127 | 03:26:33Z | n/p in this brief | — |

Derived wave numbers (D): on the 24 allocated rows (the only rows whose B
clocks this brief publishes), commit order (G) and LANDED-note order (B) are
the same permutation; git25 is 22nd of 25 on G and 22nd of 24 on B-filtered
(the numerator agreeing is a coincidence of the one unallocated commit sitting
after it, not agreement of denominators). Commit-clock span 100 s
(03:24:53Z–03:26:33Z, all 25), LANDED-note span 66 s (03:28:45Z–03:29:51Z,
allocated 24; the brief's window closes 03:29:55Z, 4 s after the last allocated
note, with no seat named for that endpoint in the allocation list). Offset
(LANDED − commit) over the 24: range 200–233 s, median 230.5 s, mean 226.2 s —
see F2 for why neither summary is the wave's shape. Gap agreement on the
filtered 24: 16 of 23 inter-row gaps match on both clocks within 1 s; the
exceptions are all in the tail (git46->git33, git21->git30, git30->git40,
git40->git50, git50->git25, git25->git22, git22->git24), where the commit
clock pauses (6 s, 6 s, 6 s, 11 s, 4 s, 12 s, 4 s) while the note clock steps
a near-uniform 3 s (2 s across git50->git25).

Audited-row legs (D): filed->commit (G) 3072 s; filed->LANDED-note (B) 3283 s;
commit(G)->LANDED-note(B) offset 211 s; G offset from head +82 s of the 100 s
span (82.0%); B offset from head +61 s of the 66 s allocated span (92.4%);
gap-in 4 s on G, 2 s on B (from git50); gap-out 12 s on G, 3 s on B (to git22).

## Findings

**F1 — Position is 22nd of 25 on G, 22nd of 24 on B-filtered; the denominators
differ and both must be stated.** This seat is late in the wave on both clocks:
+82 s of 100 s on the commit clock (82.0%, D) and +61 s of 66 s on the
allocated-note clock (92.4%, D) — the same numerator by coincidence, since the
single G-only commit (git6, position 25 on G) sits after this seat and so
inflates only the G denominator. Order on the shared 24 is identical on both
clocks, with a neighbour 4 s / 2 s before (git50) and 12 s / 3 s after (git22).
Any single "position" sentence without its clock and denominator is unsound —
the predecessor wave was 18th/25 on G and 15th/20 on B; this wave's 22/25 G
and 22/24 B must not be collapsed into "22nd".

**F2 — The offset is structured, not constant: a 232–233 s plateau, then a
declining tail as the commit clock pauses. It is not a seat latency, and this
wave's shape refutes both the tight-band reading and a transfer of the
predecessor wave's creep shape.** Over the 24 allocated rows the offset holds
232–233 s for the first 12 positions (232, 232, 233, 233, 233, 232, 233, 233,
233, 233, 233, 232), then declines 229, 228, 228, 228, 227, 227, 224, 221, 213,
211, 202, 200 s as the G gaps widen in the tail while the B gaps stay at 3 s:
each second of extra G pause is a second of offset the note clock does not
show. This seat's 211 s is the third-smallest offset in the wave precisely
because it sits inside the stretched tail, after the 11 s git40->git50 pause
and just before the 12 s git25->git22 pause — the offset drop across that
latter pause (−9 s) happens after this seat, not at it. No per-seat service
process produces a flat plateau across 12 landings followed by a monotone
decline exactly where the commit clock stretches; a systematic displacement
between two differently-stamped passes (committer stamps on the linear replay
chain vs hub flip stamps ticking at a near-uniform 3 s) does. Cause (hub skew
vs batched flips vs preserved timestamps) is not decidable from this clone
(Risks). What is decidable: the predecessor wave's 198–217 s creep-then-drop
band (Prior work 1) does not transfer — here the honest summary is range
200–233 s, median 230.5 s, plateau-then-decline, and "tail segment", not
"constant" and not "creep".

**F3 — Squash equivalence is verified in-clone, not assumed from the note
text.** The audited sha 5cb792f6e0778c836da47183d7cc4fb537bbc62c is in this
clone (E6/E8): its subject names the audited row, its parent is the previous
wave commit (3f1d0c0777b8, git50) and its child the next (55e7985bc014, git22 —
verified: git22's parent is 5cb792f6e077), it is an ancestor of HEAD
a6574fd07902, and its tree version of the landed file is byte-identical to
HEAD's (empty diff). The landed payload is one file, 380 insertions — the
predecessor study, nothing else. (Verified for this seat only; sibling shas
were verified to exist with matching subjects/committer times in the wave
table, but their trees were not diffed here.)

**F4 — READY->LANDED latency is refused as a point; the honest bound is
[0 s, 3283 s].** The hub READY clock for this row is n/p (E5), as are its
SEEN/BURST clocks (E2/E3) — the clone contains only the agent-written
READY-note draft inside the landed file (E4), a mirror of intent, not a hub
timestamp. By code order (`burst/supervisor.py:490-491`: SEEN, then READY,
only after green tests and a successful push; landing after READY) the READY
clock lies in (filed 02:35:03Z, LANDED-note 03:29:46Z], so READY->LANDED lies
in [0 s, 3283 s] from G+B clocks alone — and the 211 s offset (F2) cannot
tighten it from below, because the two clocks are displaced by that very
amount. Neighbour LANDED clocks (2 s / 3 s away) bound only the landing,
never the missing READY leg.

**F5 — First-try: no FIX evidence in either source, stated at that strength.**
(a) The brief's 7 READY-awaiting rows are git2/git3/git4/git5/git7/git8/git29
and its 7 HELP-blocked rows include git13/git21/git28 among the allocated
seats (blocked rows distinct from landed ones) — separate rows; git25's
audited row is in neither list, and no blocked-row caveat is listed for this
seat (contrast git13/git21/git28, whose landed rows are distinct from their
blocked rows). (b) In-clone, exactly one commit names
t_261212023503701dfa (`git log --all --grep`, count 1, E8) — no second
READY-shaped commit supersedes a first. Together: first-try landing of this
row in this wave, on the evidence available. The hub FIX-note stream itself is
n/p in this clone, so "no FIX was ever posted" is a stronger claim than this
file makes.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30,
measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Never read LANDED-note minus committer clock as a seat latency: publish the wave offset structure first (here: range 200-233 s, a 232-233 s plateau over positions 1-12, then a decline to 200 s as G gaps stretch to 11-12 s while B gaps hold at 3 s, median 230.5 s) and place the seat in its segment. A near-minimum offset in the tail (here: git25, 211 s) is position in the pass structure, not speed | 5 | 5 | 4 | **4.70** |
| 2 | State wave position on both clocks with both denominators before any latency sentence: full-wave position on G, allocated-filtered position on B (here: 22nd/25 G at +82 s/100 s; 22nd/24 B at +61 s/66 s — same numerator, different denominators, not the same position). Where the brief publishes only a subset of B clocks (here: 24 of 25, the git6 commit unallocated), say so | 5 | 4 | 4 | **4.40** |
| 3 | Verify squash equivalence in-clone before citing a LANDED sha: ancestor-of-HEAD, subject carries the row id, parent/child are the wave neighbours, tree diff empty for the landed path (here: all four pass for 5cb792f6e077, E6/E8). A sha prefix in note text is a claim, not a check | 4 | 5 | 4 | **4.30** |
| 4 | Refuse READY->LANDED as a point when the hub READY clock is unpublished: bound it from code order plus the filed clock, carry n/p in every table, and never tighten the bound with a cross-clock offset (F4: here [0 s, 3283 s] honestly, 211 s temptingly) | 5 | 4 | 2 | **3.80** |
| 5 | Claim first-try only as searched negative evidence, both sources named: brief blocked/FIX list exclusion + in-clone `git log --grep` count for the row (here: excluded from both lists; count 1). "Landed, therefore first-try" is circular | 4 | 4 | 3 | **3.70** |
| 6 (REJECTED) | Rank seats by their commit->LANDED-note offset: git24 (200 s) would rank "fastest" and the plateau seats (233 s) "slowest" — ranking the G-clock pauses in the tail, not seats. The spread here is wave structure end to end | 1 | 5 | 1 | **2.20** |

Winner: rule 1 — revised again by this wave. The predecessor study's winner
(rule 1 there and in the wave before it) assumed the offset could be summarized
as a band or a creep; here the band is 33 s wide with a flat plateau and a
decline driven by commit-clock pauses the note clock does not share, so the
rule as applied must publish the structure (segments, where the G gaps stretch
and the offset steps), not just min/median/max. Rules 2-3 extract what the wave
does prove (identical order on the shared 24; the sha is really in this clone,
tree-equal). Rule 4 keeps the one number nobody published (READY) unpublished.
Rule 6 is rejected outright.

First executable step (rules 1+3, as its own builder row, no code in this
study row): a landing-offset readout that, for a named LANDED window, joins
hub LANDED notes with in-clone committer times and prints per row: position
on both clocks with both denominators, offset, wave offset structure
(range, median, the segment break where G gaps first exceed B gaps, and the
offset step at it), ancestor check and tree-diff check per sha — stamping n/p
on any unpublished hub clock (here: the 25th commit, git6). Red first: a
fixture window whose notes are shifted a constant +230 s from the commits must
pass a "constant offset" completeness check only if the readout also reports
the tail decline at the stretched gaps (today a median-only readout would
happily rank this wave's tail seats by pause length); and a fixture sha absent
from the clone must fail the equivalence check; then green when the readout
reproduces this file's wave table (25 rows, 24 offsets 200-233 s, git25 22nd/25
G and 22nd/24 B at 211 s) from the hub export plus `git log`. Check:
`python3 -m pytest -q` green on the readout's own tests.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded
from the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation, sibling allocations, wave freeze
  clocks, READY-awaiting and HELP-blocked lists — 2026-12-12 — row
  t_261212034050ff8ec3 brief (hub), quoted in E1-E8 and the wave table
- S2 (tool): git show/log committer times, subjects, parents and tree diffs
  for the 25 wave shas, incl. 5cb792f6e077 — 2026-12-12 (commits) / read
  2026-12-12 — `git log`/`git show`/`git diff` in this repo at HEAD
  a6574fd07902
- S3 (tool): supervisor SEEN/READY posting semantics — 2026-12-12 (code
  read) — `burst/supervisor.py:490-491` (this repo)
- S4 (tool): dated-source freshness classes and thresholds — 2026-12-12
  (code read) — `tools/study_freshness_check.py:1-11` (this repo)
- S5 (method): predecessor landing study, clock definitions and the
  creep-then-drop offset reading this file revises — 2026-12-12 —
  `studies/git25-wave27-landing-1212.md` (this repo, landed as 5cb792f6e077)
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
  committer times and the board flips ticked at a uniform 3 s behind them,
  F2's plateau-and-decline gains its mechanism (flip pass at fixed cadence,
  commit pass stretching in the tail); if instead the hub clock is shown
  skewed, the mechanism is skew. Either refutes any per-seat reading of the
  offset (rule 6 stays rejected); neither changes the range, order or
  positions.
- If committer timestamps are shown to be preserved original branch-commit
  times (replayed with dates intact), then the linear parent chain (E6) —
  not the times — is the lander evidence, and the filed->commit leg
  (3072 s) must be recomputed against the agent-branch commits, which are
  not in this clone. F3 (tree/ancestor) is unaffected.
- If the 25th commit's (git6) hub LANDED clock is published — the brief's
  window endpoint 03:29:55Z is unnamed in the allocations — F1's B
  denominator becomes 25 and the B span/share recompute; git25's B position
  would not move (git6 sits after it on G). F2's offset segment structure is
  stated on the allocated 24 and would extend, not collapse.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount
  at a later freeze supersedes the B cells, and every D value here is then
  recomputed, not patched.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git25-wave29-landing-1212.md` -> 40, exit 0 (>=5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/git25-wave29-landing-1212.md` -> exit 0, no STALE line
  (dated=11, reference 2026-12-12).
- Derived-number audit (stdlib recomputation 2026-12-12): offsets over the
  allocated 24 range 200-233 s, median 230.5 s, mean 226.2 s; git25 offset
  211 s, filed->commit 3072 s, filed->LANDED 3283 s; G span 100 s (25 rows)
  / B span 66 s (24 rows); order identical on the shared 24; 16 of 23 gaps
  match within 1 s — all match the tables above.
- Full suite: see checker-reported `python3 -m pytest -q` pass count on the
  RESULT line.

## READY note (for row t_261212034050ff8ec3)

`READY burst/t_261212034050ff8ec3 <sha>` — this row adds only
`studies/git25-wave29-landing-1212.md`. Landing audit (2026-12-12 wave):
git25's t_261212023503701dfa verified in-clone as 5cb792f6e077 (ancestor of
HEAD, subject carries the row, tree-equal, 1 file/380 insertions, parent
3f1d0c0777b8); 22nd of 25 landings on the commit clock (03:26:15Z G), 22nd of
24 on the allocated-note clock (03:29:46Z B); the 211 s commit->note offset
sits in a declining tail after a 232-233 s plateau (wave range 200-233 s) —
wave structure, not a seat latency; READY clock unpublished, latency refused
([0 s, 3283 s]); first-try on searched negative evidence (brief
blocked/READY-awaiting lists exclude this row; 1 commit in clone names it).
CHECK outputs in the section above.

## FILES

studies/git25-wave29-landing-1212.md (new — this row's only changed file)
