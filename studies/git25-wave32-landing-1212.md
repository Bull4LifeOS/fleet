# Wave32 landing (git25): the 04:24:53Z commit vs its 04:27:33Z LANDED note

Study date: 2026-12-12
Seat: git25 · This row: t_261212043050b713fa (SL-GOAL fill22, cycle138 replacements, stem `SL-GOAL study git25-wave32-landing-1212 [fill22]`) · Audited landed row: t_261212034050ff8ec3 · Slug: `git25-wave32-landing-1212`
Files: studies/git25-wave32-landing-1212.md (new, this file only)

Topic, in the brief's own words: "git25 -> studies/git25-wave32-landing-1212.md —
t_261212034050ff8ec3 done 04:27:33Z." The brief adds the standing audit for every
seat: the row's note chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note
sha/at), READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if
any, then >=5 dated sources and a ranked fleet lesson. This file owns git25's seat
in the 2026-12-12 04:26:47Z-04:27:41Z landing wave only. It does not re-derive the
landed row's own content: that row is the predecessor study
`git25-wave29-landing-1212`, which landed as the very commit audited here
(f1afd6ccb7ca, 403 insertions, one file). The audited row here is therefore the
row that wrote the same-seat audit one wave earlier; this file audits its
landing, applying its own rules to it.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-12), so per in-tree precedent the note ships inside the
deliverable.

- ASKS: one dated-source landing audit of git25's landed row
  t_261212034050ff8ec3 from hub/brief evidence to a ranked conclusion: full note
  chain with timestamps, the LANDED sha verified (not assumed), READY->LANDED
  latency, first-try or not, brief-404/mirror lag if any, >=5 dated sources.
  Deliverable is the one allocated file; no code, no other study touched.
- BEST: reuse-after-audit. The predecessor same-seat study's clock definitions
  (G/B/D), its refused SEEN leg and its offset-structure reading already exist
  in-tree (Prior work 1). The gap owned here is the landing itself: nobody has
  yet joined the brief's LANDED-note clocks (04:26:47Z-04:27:41Z window) to the
  in-clone committer clocks of the same wave (04:24:18Z-04:25:00Z) and read what
  the join proves — and, this wave, does not prove — about position, offset
  structure and first-try status. The join does not repeat the predecessor
  wave's shape: the offset creeps monotonically instead of plateauing then
  declining (F2).
- DATA: measured 2026-12-12 in this checkout at HEAD f4ea304727ec. In-clone
  clocks (G): `git show`/`git log` committer times, subjects and parents for all
  25 wave commits; row-id filing clock 2026-12-12T03:40:50Z for the audited row.
  Brief/hub clocks (B, labelled throughout, never invented): LANDED note
  2026-12-12T04:27:33Z for this row and the 21 sibling allocated LANDED clocks,
  wave window 04:26:47Z-04:27:41Z, leader probe freeze 2026-12-12T04:30:34Z
  (OPEN=0 for this seat), 11 READY rows awaiting verdicts (unnamed in the
  brief), HELP-blocked 7 rows still blocked (git13/git21/git28/git29 named
  among the allocated seats, their blocked rows separate from their landed
  ones). Fill16 rows are reported 16 claimed-stuck on a mirror-lag brief-404 in
  the same brief; this row's brief was readable, so that condition does not
  apply here. Hub SEEN/BURST/READY note timestamps for this row are published
  nowhere in the brief or this clone — refused, not estimated (F4). Every delta
  recomputed this session with stdlib `datetime` subtraction from the G+B
  clocks; derived values labelled D.
- PLAN: (1) stand-down check; (2) verify the LANDED sha in git (ancestor,
  subject, tree equality, parent chain); (3) evidence table separating G from B
  clocks; (4) 25-commit wave table joining both clocks per row (22 allocated B
  clocks; the 3 other commits have no B clock in this brief); (5) findings on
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
slug in `studies/` listing (302 entries, no `*wave32*` file), and
`git log --all --grep=wave32` returns 0 commits, so no sibling row landed it
first.

## Question

For git25's landed row t_261212034050ff8ec3 — LANDED note (done_at)
2026-12-12T04:27:33Z (B), brief allocation this seat — what is the full note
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

1. `studies/git25-wave29-landing-1212.md` (git25, 2026-12-12; landed as
   f1afd6ccb7ca, this audited row's own payload) — the G/B/D clock definitions
   reused here, its refused SEEN leg, its 25-row wave join with a
   plateau-then-decline offset structure (range 200-233 s), and its in-file
   READY-note draft (`:387-399`). This file audits that row's landing; it does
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

| # | Event (audited row t_261212034050ff8ec3, git25) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding) | 2026-12-12T03:40:50Z | G (id t_261212034050ff8ec3; method Prior work 1) |
| E2 | SEEN note (clock + agent-seconds) | **n/p — refused (F4)** | hub notes absent from this clone |
| E3 | BURST note (any) | **n/p — none quoted in brief** | B (brief quotes none for git25; its Fill16 brief-404 rows are other rows, this brief readable) |
| E4 | Mirror artifact in clone | landed file's READY-note draft, `git25-wave29-landing-1212.md:387-399` | G (agent-written text in the landed file, not a hub note) |
| E5 | READY note (at/by) | **n/p — refused (F4)**; code order: after green pytest + push, SEEN first (`burst/supervisor.py:490-491`) | G code semantics; hub clock B-absent |
| E6 | Commit on fleet main | f1afd6ccb7cadda7720ca2f287ca7b31363aeae5, committer 2026-12-12T04:24:53Z (2026-12-11T23:24:53-05:00), subject "...row t_261212034050ff8ec3", parent e762be171e6b (git46), child 3a34c2609f4d (git35); 1 file, 403 insertions | G (`git show --stat`, this run) |
| E7 | LANDED note (done_at) | 2026-12-12T04:27:33Z | B (brief allocation: "t_261212034050ff8ec3 done 04:27:33Z") |
| E8 | Squash equivalence | sha is ancestor of HEAD f4ea304727ec; `git diff f1afd6ccb7ca HEAD -- studies/git25-wave29-landing-1212.md` empty; exactly 1 commit in clone names this row | G (this run) |

Freeze clocks: wave window 2026-12-12T04:26:47Z–04:27:41Z (B, brief, intent
line); leader probe 2026-12-12T04:30:34Z with OPEN=0 for this seat (B, brief);
this row filed 2026-12-12T04:30:50Z by row-id decode (D, 16 s after the probe);
git reads in this file at HEAD f4ea304727ec on 2026-12-12 (G, committer
2026-12-12T04:53:05Z). Every count below is true at those freezes, not in
general. n/p = not published in the brief or this clone.
Context (B): the burst_lander landed 25 git rows in this wave; this brief
allocates 22 of them as fill22 seats. The other 3 commits in the same linear
chain (G subjects, positions 11/13/14 below) are git8's SL-PLAN, git2's wave30
study and git9's SL-PLAN — none carries a B clock in this brief. 11 READY rows
still await verdicts (unnamed in this brief), 7 HELP-blocked rows stand
separate (the brief names git13/git21/git28/git29 among the allocated seats,
each with a blocked row distinct from its landed one); this seat's audited row
is named in neither the HELP list nor — because the brief does not name the 11
— decidably excluded from the READY-awaiting list (F5). Fill16 rows are
reported 16 claimed-stuck on a mirror-lag brief-404 in the same brief; this
row's brief was readable, so that condition does not apply here.

## Wave table — both clocks, all 25 landed commits (G committer, B LANDED note, D offset)

| Pos. (G) | Seat | Sha (12) | Commit (G) | LANDED note (B) | LANDED − commit (D) |
|---:|---|---|---|---|---:|
| 1 | git32 (FIRST flip, B) | eef03fdcb580 | 04:24:18Z | 04:26:47Z | 149 s |
| 2 | git28 | 8e9677b4184f | 04:24:20Z | 04:26:49Z | 149 s |
| 3 | git45 | 54610a3ac622 | 04:24:23Z | 04:26:52Z | 149 s |
| 4 | git38 | 43a710ae7098 | 04:24:25Z | 04:26:54Z | 149 s |
| 5 | git31 | 10432f788464 | 04:24:27Z | 04:26:57Z | 150 s |
| 6 | git39 | 95fc788ee170 | 04:24:28Z | 04:26:59Z | 151 s |
| 7 | git13 | dbef623261f5 | 04:24:30Z | 04:27:01Z | 151 s |
| 8 | git43 | cf96fd002011 | 04:24:31Z | 04:27:03Z | 152 s |
| 9 | git49 | ff3039e403dc | 04:24:33Z | 04:27:07Z | 154 s |
| 10 | git50 | 4890b430ebe5 | 04:24:35Z | 04:27:09Z | 154 s |
| 11 | git8 (SL-PLAN, unallocated) | f3920975ff9d | 04:24:37Z | n/p in this brief | — |
| 12 | git44 | fad9ff4e5aef | 04:24:38Z | 04:27:14Z | 156 s |
| 13 | git2 (wave30, unallocated) | cf2d564018d6 | 04:24:40Z | n/p in this brief | — |
| 14 | git9 (SL-PLAN, unallocated) | ab61862c2769 | 04:24:41Z | n/p in this brief | — |
| 15 | git26 | cad1420e865e | 04:24:43Z | 04:27:20Z | 157 s |
| 16 | git11 | 9b8a6fe7bcc3 | 04:24:45Z | 04:27:22Z | 157 s |
| 17 | git40 | 90e104939f7c | 04:24:46Z | 04:27:25Z | 159 s |
| 18 | git30 | b08d92ba955b | 04:24:48Z | 04:27:27Z | 159 s |
| 19 | git27 | b9cc0787b66a | 04:24:50Z | 04:27:29Z | 159 s |
| 20 | git46 | e762be171e6b | 04:24:52Z | 04:27:31Z | 159 s |
| 21 | **git25 (this seat)** | **f1afd6ccb7ca** | **04:24:53Z** | **04:27:33Z** | **160 s** |
| 22 | git35 | 3a34c2609f4d | 04:24:55Z | 04:27:35Z | 160 s |
| 23 | git29 | 3035305c6ebf | 04:24:56Z | 04:27:37Z | 161 s |
| 24 | git12 | e3556857f259 | 04:24:58Z | 04:27:39Z | 161 s |
| 25 | git23 (LAST flip, B) | 8cf267b4dfc5 | 04:25:00Z | 04:27:41Z | 161 s |

Derived wave numbers (D): on the 22 allocated rows (the only rows whose B
clocks this brief publishes), commit order (G) and LANDED-note order (B) are
the same permutation; git25 is 21st of 25 on G and 18th of 22 on B-filtered
(the 3 unallocated commits at positions 11/13/14 all sit before it, so the
numerators differ by exactly those 3, and 4 allocated commits sit after it on
both clocks). Commit-clock span 42 s (04:24:18Z–04:25:00Z, all 25),
LANDED-note span 54 s (04:26:47Z–04:27:41Z, allocated 22 — the brief's window
endpoints are exactly the first and last allocated notes, git32 and git23).
Offset (LANDED − commit) over the 22: range 149–161 s, median 156.5 s, mean
155.32 s — see F2 for why neither summary is the wave's shape. Gap agreement
on the allocated 22 in G order: 18 of 21 inter-row gaps match on both clocks
within 1 s; the exceptions are all +2 s on B (git43->git49, git50->git44 —
an allocated adjacency that skips the 3 unallocated commits — and
git11->git40). No allocated B gap is smaller than its G gap.

Audited-row legs (D): filed->commit (G) 2643 s; filed->LANDED-note (B) 2803 s;
commit(G)->LANDED-note(B) offset 160 s; G offset from head +35 s of the 42 s
span (83.3%); B offset from head +46 s of the 54 s allocated span (85.2%);
gap-in 1 s on G, 2 s on B (from git46); gap-out 2 s on G, 2 s on B (to git35).

## Findings

**F1 — Position is 21st of 25 on G, 18th of 22 on B-filtered; both denominators
must be stated, and here the numerators differ too.** This seat is late in the
wave on both clocks: +35 s of 42 s on the commit clock (83.3%, D) and +46 s of
54 s on the allocated-note clock (85.2%, D). Unlike the predecessor wave, where
the same numerator appeared by coincidence of one unallocated commit sitting
after the seat, here all 3 unallocated commits (positions 11/13/14 on G) sit
before it — so 21 = 18 + 3 exactly, and the 4 allocated commits after it
(git35/git29/git12/git23) are the same tail on both clocks. Order on the shared
22 is identical on both clocks, with a neighbour 1 s / 2 s before (git46) and
2 s / 2 s after (git35). Any single "position" sentence without its clock and
denominator is unsound — the predecessor wave was 22nd/25 on G and 22nd/24 on
B; this wave's 21/25 G and 18/22 B must not be collapsed into "18th" or "21st".

**F2 — The offset is structured, not constant: a monotone creep 149 s -> 161 s.
It is not a seat latency, and this wave's shape refutes both the
plateau-then-decline reading and any transfer of the predecessor wave's
shape.** Over the 22 allocated rows the offset never falls: 149, 149, 149, 149,
150, 151, 151, 152, 154, 154, 156, 157, 157, 159, 159, 159, 159, 160, 160, 161,
161, 161 s in G order. The creep is exactly the accumulated excess of B gaps
over G gaps (9 gaps +1 s, 3 gaps +2 s, 9 gaps equal, none negative; +12 s in
all, matching the 54 s B span minus the 42 s G span over the shared endpoints).
This seat's 160 s is near the wave maximum precisely because it sits 21st in a
pass where the note clock never ticks slower than the commit clock — position
in the pass structure, not a seat property. No per-seat service process
produces a monotone offset across 22 landings; a systematic displacement
between two differently-stamped passes (committer stamps on the linear replay
chain vs hub flip stamps) does. Cause (hub skew vs batched flips vs preserved
timestamps) is not decidable from this clone (Risks). What is decidable: the
predecessor wave's 200–233 s plateau-then-decline band (Prior work 1) does not
transfer — here the honest summary is range 149–161 s, median 156.5 s, monotone
creep, and "late segment", not "constant", not "plateau", and not "decline".
The range is also narrower (12 s vs 33 s), so a median-only reading would look
tighter here while hiding the one structure the wave actually has.

**F3 — Squash equivalence is verified in-clone, not assumed from the note
text.** The audited sha f1afd6ccb7cadda7720ca2f287ca7b31363aeae5 is in this
clone (E6/E8): its subject names the audited row, its parent is the previous
wave commit (e762be171e6b, git46) and its child the next (3a34c2609f4d, git35 —
verified: git35's parent is f1afd6ccb7ca), it is an ancestor of HEAD
f4ea304727ec, and its tree version of the landed file is byte-identical to
HEAD's (empty diff). The landed payload is one file, 403 insertions — the
predecessor study, nothing else. (Verified for this seat only; sibling shas
were verified to exist with matching subjects/committer times in the wave
table, but their trees were not diffed here.)

**F4 — READY->LANDED latency is refused as a point; the honest bound is
[0 s, 2803 s].** The hub READY clock for this row is n/p (E5), as are its
SEEN/BURST clocks (E2/E3) — the clone contains only the agent-written
READY-note draft inside the landed file (E4), a mirror of intent, not a hub
timestamp. By code order (`burst/supervisor.py:490-491`: SEEN, then READY,
only after green tests and a successful push; landing after READY) the READY
clock lies in (filed 03:40:50Z, LANDED-note 04:27:33Z], so READY->LANDED lies
in [0 s, 2803 s] from G+B clocks alone — and the 160 s offset (F2) cannot
tighten it from below, because the two clocks are displaced by that very
amount. Neighbour LANDED clocks (2 s / 2 s away) bound only the landing,
never the missing READY leg.

**F5 — First-try: no FIX evidence in either source, stated at that strength —
and weaker than the predecessor wave's, because this brief does not name its
READY-awaiting rows.** (a) The brief's 7 HELP-blocked rows include
git13/git21/git28/git29 among the allocated seats (blocked rows distinct from
landed ones) — separate rows; git25's audited row is not named there. But the
brief's 11 READY-awaiting rows are unnamed, so exclusion from that list cannot
be checked from the brief alone — unlike the predecessor wave, whose brief
named its 7. (b) In-clone, exactly one commit names t_261212034050ff8ec3
(`git log --all --grep`, count 1, E8) — no second READY-shaped commit
supersedes a first. (c) This row's brief was readable (the brief-404/mirror-lag
condition the brief reports for Fill16 rows does not apply here, E3). Together:
first-try landing of this row in this wave, on the evidence available. The hub
FIX-note stream itself is n/p in this clone, so "no FIX was ever posted" is a
stronger claim than this file makes.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30,
measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Never read LANDED-note minus committer clock as a seat latency: publish the wave offset structure first (here: a monotone creep 149 s -> 161 s over the 22 allocated rows, median 156.5 s, no negative B-minus-G gap, +12 s accumulated = the 54 s B span minus the 42 s G span) and place the seat in its segment. A near-maximum offset late in the wave (here: git25, 160 s at position 21/25) is position in the pass structure, not slowness | 5 | 5 | 4 | **4.70** |
| 2 | State wave position on both clocks with both denominators before any latency sentence: full-wave position on G, allocated-filtered position on B (here: 21st/25 G at +35 s/42 s; 18th/22 B at +46 s/54 s — numerators differ by the 3 unallocated commits before the seat, not the same position). Where the brief publishes only a subset of B clocks (here: 22 of 25, git8/git2/git9 unallocated), say so | 5 | 4 | 4 | **4.40** |
| 3 | Verify squash equivalence in-clone before citing a LANDED sha: ancestor-of-HEAD, subject carries the row id, parent/child are the wave neighbours, tree diff empty for the landed path (here: all four pass for f1afd6ccb7ca, E6/E8). A sha prefix in note text is a claim, not a check | 4 | 5 | 4 | **4.30** |
| 4 | Refuse READY->LANDED as a point when the hub READY clock is unpublished: bound it from code order plus the filed clock, carry n/p in every table, and never tighten the bound with a cross-clock offset (F4: here [0 s, 2803 s] honestly, 160 s temptingly) | 5 | 4 | 2 | **3.80** |
| 5 | Claim first-try only as searched negative evidence, both sources named and their limits stated: brief blocked-list exclusion + in-clone `git log --grep` count for the row (here: not in the named HELP list, but the brief's 11 READY-awaiting rows are unnamed so that leg is incomplete; count 1). "Landed, therefore first-try" is circular | 4 | 4 | 3 | **3.70** |
| 6 (REJECTED) | Rank seats by their commit->LANDED-note offset: git32/git28/git45/git38 (149 s) would rank "fastest" and git23/git12/git29 (161 s) "slowest" — ranking accumulated B-minus-G gap excess in a pass, not seats. The spread here is wave structure end to end | 1 | 5 | 1 | **2.20** |

Winner: rule 1 — revised again by this wave. The predecessor study's winner
(rule 1 there and in the wave before it) required publishing the offset
structure because that wave plateaued then declined; here the structure is a
pure monotone creep with a 12 s range, the opposite shape of tail behaviour, so
the rule as applied must publish the structure (direction, segment, where the
B gaps first exceed the G gaps), not just min/median/max — and must not import
the previous wave's segment names. Rules 2-3 extract what the wave does prove
(identical order on the shared 22; the sha is really in this clone, tree-equal).
Rule 4 keeps the one number nobody published (READY) unpublished. Rule 6 is
rejected outright.

First executable step (rules 1+3, as its own builder row, no code in this
study row): a landing-offset readout that, for a named LANDED window, joins
hub LANDED notes with in-clone committer times and prints per row: position
on both clocks with both denominators, offset, wave offset structure
(range, median, direction, the segment break where B gaps first exceed G
gaps, and the offset step at it), ancestor check and tree-diff check per sha
— stamping n/p on any unpublished hub clock (here: the 3 unallocated commits
at positions 11/13/14). Red first: a fixture window whose notes are shifted a
constant +155 s from the commits must fail the readout's "monotone creep"
completeness check if the readout also reports this wave's structure (a
median-only readout would happily rank this wave's tail seats by accumulated
gap excess); and a fixture sha absent from the clone must fail the equivalence
check; then green when the readout reproduces this file's wave table (25
commits, 22 offsets 149-161 s monotone, git25 21st/25 G and 18th/22 B at
160 s) from the hub export plus `git log`. Check:
`python3 -m pytest -q` green on the readout's own tests.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded
from the count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation, sibling allocations, wave freeze
  clocks, READY-awaiting count and HELP-blocked lists — 2026-12-12 — row
  t_261212043050b713fa brief (hub), quoted in E1-E8 and the wave table
- S2 (tool): git show/log committer times, subjects, parents and tree diffs
  for the 25 wave shas, incl. f1afd6ccb7ca — 2026-12-12 (commits) / read
  2026-12-12 — `git log`/`git show`/`git diff` in this repo at HEAD
  f4ea304727ec
- S3 (tool): supervisor SEEN/READY posting semantics — 2026-12-12 (code
  read) — `burst/supervisor.py:490-491` (this repo)
- S4 (tool): dated-source freshness classes and thresholds — 2026-12-12
  (code read) — `tools/study_freshness_check.py:1-11` (this repo)
- S5 (method): predecessor landing study, clock definitions and the
  plateau-then-decline offset reading this file revises — 2026-12-12 —
  `studies/git25-wave29-landing-1212.md` (this repo, landed as f1afd6ccb7ca)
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
  and F5 do not depend on it (F5(a) would only strengthen — and would also
  settle the unnamed 11 READY-awaiting rows).
- If the lander's push log shows the 25 commits were pushed at their
  committer times and the board flips ticked behind them, F2's monotone
  creep gains its mechanism (flip pass never ticking slower than the commit
  pass); if instead the hub clock is shown skewed, the mechanism is skew.
  Either refutes any per-seat reading of the offset (rule 6 stays rejected);
  neither changes the range, order or positions.
- If committer timestamps are shown to be preserved original branch-commit
  times (replayed with dates intact), then the linear parent chain (E6) —
  not the times — is the lander evidence, and the filed->commit leg
  (2643 s) must be recomputed against the agent-branch commits, which are
  not in this clone. F3 (tree/ancestor) is unaffected.
- If the 3 unallocated commits' (git8/git2/git9) hub LANDED clocks are
  published, F1's B denominator becomes 25 and the B span/share recompute;
  git25's B position would move only if any of their B clocks falls after
  04:27:33Z — on G all three sit before it, so 21/25 is the expected
  recompute, stated here as a prediction to check, not a fact. F2's offset
  structure is stated on the allocated 22 and would extend, not collapse.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount
  at a later freeze supersedes the B cells, and every D value here is then
  recomputed, not patched.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git25-wave32-landing-1212.md` -> 42, exit 0 (>=5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12
  studies/git25-wave32-landing-1212.md` -> exit 0, no STALE line
  (dated=11, reference 2026-12-12).
- Derived-number audit (stdlib recomputation 2026-12-12): offsets over the
  allocated 22 range 149-161 s monotone, median 156.5 s, mean 155.32 s;
  git25 offset 160 s, filed->commit 2643 s, filed->LANDED 2803 s; G span
  42 s (25 rows) / B span 54 s (22 rows); order identical on the shared 22;
  18 of 21 gaps match within 1 s — all match the tables above.
- Full suite: see checker-reported `python3 -m pytest -q` pass count on the
  RESULT line.

## READY note (for row t_261212043050b713fa)

`READY burst/t_261212043050b713fa <sha>` — this row adds only
`studies/git25-wave32-landing-1212.md`. Landing audit (2026-12-12 wave):
git25's t_261212034050ff8ec3 verified in-clone as f1afd6ccb7ca (ancestor of
HEAD, subject carries the row, tree-equal, 1 file/403 insertions, parent
e762be171e6b); 21st of 25 landings on the commit clock (04:24:53Z G), 18th of
22 on the allocated-note clock (04:27:33Z B); the 160 s commit->note offset
sits at the top of a monotone 149-161 s creep (median 156.5 s) — wave
structure, not a seat latency; READY clock unpublished, latency refused
([0 s, 2803 s]); first-try on searched negative evidence (brief HELP list does
not name this row and the 11 READY-awaiting rows are unnamed in the brief;
1 commit in clone names it; this brief readable, no brief-404/mirror lag).
CHECK outputs in the section above.

## FILES

studies/git25-wave32-landing-1212.md (new — this row's only changed file)
