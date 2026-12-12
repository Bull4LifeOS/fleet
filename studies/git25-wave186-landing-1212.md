# Wave186 landing (git25): last flip of the 13:43:50Z-13:44:47Z window

Study date: 2026-12-12
Seat: git25 · This row: t_261212134756c3c597 (SL-GOAL fill18, cycle186 replacements, stem `SL-GOAL study git25-wave186-landing-1212 [fill18]`) · Audited landed row: t_2612121138098e087e · Slug: `git25-wave186-landing-1212`
Files: studies/git25-wave186-landing-1212.md (new, this file only)

Topic, in the brief's own words: "git25 -> studies/git25-wave186-landing-1212.md —
t_2612121138098e087e done 13:44:47Z (last flip at probe time)." The brief adds the
standing audit for every seat: the row's full note chain (claim/SEEN -> READY
at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
then >=5 dated sources and a ranked fleet lesson. This file owns git25's seat in
the 2026-12-12 13:40:06Z-13:41:37Z commit wave whose hub flips (done_at) run
13:43:50Z-13:44:47Z. It does not re-derive the landed row's own content: that
row's payload is the predecessor study `git25-wave174-landing-1212`, which is the
single file audited here (419 insertions, one file). The audited row therefore
wrote a landing study one wave earlier; this file audits that row's landing and
applies the same clock discipline to it.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-12), so per in-tree precedent the note ships inside the
deliverable.

- ASKS: one dated-source landing audit of git25's landed row
  t_2612121138098e087e from hub/brief evidence to a ranked conclusion: full note
  chain with timestamps, the LANDED sha verified (not assumed), READY->LANDED
  latency, first-try or not, >=5 dated sources. Deliverable is the one allocated
  file; no code, no other study touched.
- BEST: reuse-after-audit. The same-seat predecessor study's G/B/D clock
  definitions, its refused SEEN/READY legs and its offset-structure reading
  already exist in-tree (Prior work 1). The gap owned here is the landing itself:
  nobody has yet joined this 19-commit block's in-clone committer clocks
  (13:40:06Z-13:41:37Z) to the brief's 18 allocated done_at clocks
  (13:43:50Z-13:44:47Z) and read what the join proves. This wave's lag is
  190-224 s, a 34 s decline, and its commit pass is wider than its note pass
  end to end — a shape distinct from the three prior same-seat waves, so the
  per-wave re-measurement rule is extended rather than copied.
- DATA: measured 2026-12-12 in this checkout at HEAD a578f34. In-clone clocks
  (G): `git show`/`git log` committer times, subjects, parents and stats for all
  19 wave commits, plus the audited sha's ancestor/blob checks. Brief/hub clocks
  (B, labelled throughout, never invented): this row's done_at 13:44:47Z and the
  17 sibling allocated done_at clocks, wave window 13:43:50Z-13:44:47Z, leader
  probe 13:44:47Z (OPEN=0 for each of the eighteen seats), scoped landed >=827
  (cycle186). Hub SEEN/BURST/READY note timestamps and the hub LANDED note sha
  for this row are published nowhere in the brief or this clone — refused, not
  estimated (F6). Every delta recomputed this session with stdlib `datetime`
  subtraction from the G+B clocks; derived values labelled D.
- PLAN: (1) stand-down check; (2) verify the LANDED sha in git (ancestor,
  subject, tree equality, parent/child, commit count naming the row); (3)
  evidence table separating G from B clocks; (4) 19-row wave table joining both
  clocks per row (18 allocated B clocks; the 19th commit, git11, has no B clock
  in this brief); (5) findings on label mismatch, position, lag structure,
  READY bounds and first-try evidence; (6) ranked rules scored with a named
  winner and first executable step; (7) checker runs the brief CHECK, the
  freshness tool and the full suite.
- DONE-10/10: this file exists on the branch; evidence table carries row ids +
  timestamps and the LANDED sha with provenance and freeze times; >=5 dated
  sources in class; ranked rules >=3 scored with a winner; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` passes (>=5); full suite green as
  reported by the checker; `git status` shows only this one studies file added
  by this row (the harness `opencode.json` edit present at start is not
  committed, per the predecessor's DONE-10/10).

Stand-down (done-when 0): checked 2026-12-12 before writing — no file at this
slug in `studies/` listing (`ls studies/ | grep wave186` empty), and
`git log --all --grep=wave186` returns 0 commits, so no sibling row landed it
first. The brief is readable this run, so the fill16 BURST brief-404 /
BRIEF-MIRROR condition does not apply here.

## Question

For git25's landed row t_2612121138098e087e — done_at 2026-12-12T13:44:47Z (B),
brief allocation this seat, last flip at the leader probe — what is the full note
chain that can honestly be reconstructed, is the landed sha the squash-equivalent
commit in this clone, what are its wave position and READY->LANDED latency, and
was it first-try?

Definitions (provenance per line: **G** = git/in-clone measured this run, **B** =
brief/hub-supplied, **D** = derived by stdlib subtraction this run from G+B
clocks; freeze clocks in the evidence table):

- **LANDED note** = the hub done_at clock for the row (the brief's "done" time,
  lander flip), clock B. **Committer clock** = the `git log` committer time of
  the landed sha, clock G. They are different clocks and are never conflated; a
  subtraction across them is labelled D and read as an interval between two
  published events, never as a seat leg.
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is unpublished for this row, so this file reports a bound,
  not a point (F6).
- **First-try** = no FIX note / FIX->todo flip for the row before its landing,
  evidenced by (a) the brief's blocked/FIX lists and (b) a negative in-clone
  search for a second commit naming the row. Both legs are labelled; neither is
  a hub export.
- **Lag** = LANDED-note clock (B) minus committer clock (G), labelled D. It is
  the elapsed gap between the commit event and the hub flip event, not a
  per-seat service time (F3).

## Prior work read first (named, read 2026-12-12 before writing)

1. `studies/git25-wave174-landing-1212.md` (git25, 2026-12-12; this audited
   row's own payload, 419 insertions) — the G/B/D clock definitions reused here,
   its refused SEEN/READY legs, its "head drop then flat band" offset reading
   (149-155 s), and its READY bound of (155 s, 3191 s]. This file's F6 revises
   that bound back to the clock-safe form. The payload's own "This row:
   t_2612121138098e087e" line is the identity join used in F1.
2. `studies/git25-wave29-landing-1212.md` (git25, 2026-12-12) — the clock-safe
   READY bound [0 s, filed->note] and the plateau-then-decline offset reading
   (200-233 s). Reused for F6 and the offset taxonomy.
3. `studies/git25-wave36-firstflip-1212.md` (git25, 2026-12-12) — "wave labels
   disagree across sources; row ids do not" and the near-constant 142-144 s
   creep. Reused for F1 and F3.
4. `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10) — wave
   compression: waits end by a wave event, not per-row service; interval bounds
   over invented medians. Reused for F3/F6.
5. `studies/filing-claim-latency-1210.md` (git25, 2026-12-11) — leg split and
   the censoring fault in complete-only medians. Reused: n/p cells are carried,
   never dropped or interpolated from neighbours.
6. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — saturated drains
   land seconds apart in one sequential pass. Boundary carried: that wave is
   git-clock; this wave's LANDED clocks are hub-note-clock.
7. `burst/supervisor.py:515-522` (read 2026-12-12) — pytest, then `git
   rev-parse HEAD`, then push, then SEEN, then READY, in that order; READY is
   posted only after green tests and a successful push. Reused for the code-order
   bound in F6 and for first-try in F7.
8. `superleader/ready_note.py:98-99,122` (read 2026-12-12) — a LANDED note's
   recognised form is `LANDED <branch> <sha>`; the hub LANDED note text is not
   in this clone, so only its clock is cited (B).

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_2612121138098e087e, git25) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding) | 2026-12-12T11:38:09Z | G (id t_2612121138098e087e; decode YYMMDDHHMMSS) |
| E2 | Claim / SEEN note (clock + agent-seconds) | **n/p — refused (F6)** | hub notes absent from this clone |
| E3 | BURST note (any) | **n/p — none quoted in brief** | B (brief quotes none for git25) |
| E4 | Mirror artifact in clone | landed file's embedded STUDY note, `studies/git25-wave174-landing-1212.md:1-...` | G (agent-written text in the landed file, not a hub note) |
| E5 | READY note (at/by/sha) | **n/p — refused (F6)**; code order: after green pytest + successful push, SEEN first (`burst/supervisor.py:515-522`) | G code semantics; hub clock B-absent |
| E6 | Commit on fleet main | a963a122f71fda5170671d0d5bd1a6746c87bc08, committer 2026-12-12T13:41:37Z (2026-12-12T08:41:37-05:00), subject "SL-GOAL study git25-wave174-landing-1212 [fill16] (burst agent git25, row t_2612121138098e087e)", parent 18299083797e49fb87b0db59590b8d440d60b2aa (git43), child eca83e91e434ef2907b08ca9836ddcd79923ab94 (git20, 13:54:57Z); 1 file, 419 insertions | G (`git show --stat`, this run) |
| E7 | LANDED note (done_at) | 2026-12-12T13:44:47Z | B (brief allocation: "t_2612121138098e087e done 13:44:47Z (last flip at probe time)") |
| E8 | Squash equivalence | sha is ancestor of HEAD a578f34; `git diff a963a12 HEAD -- studies/git25-wave174-landing-1212.md` empty; blob 42c510d13aeab2085bec1d4ee2f97411e5cad661 at landed == blob at HEAD; exactly 1 commit in clone names this row | G (this run) |
| E9 | READY->LANDED bound | **n/p as a point**; clock-safe bound [0 s, 7598 s] = [0, filed->note] (F6) | D (G filed + B note) |
| E10 | First-try evidence | brief names no FIX leg for this row; HELP-blocked list names git29/git41 seats and git4's READY-flipped blocked row, not git25; 1 commit names the row | B (brief) + G (E8) |

Freeze clocks: wave window 2026-12-12T13:43:50Z-13:44:47Z (B, brief intent
line); leader probe 2026-12-12T13:44:47Z with OPEN=0 for each of the eighteen
seats (B, brief); scoped landed >=827 (cycle186) (B). This study's git reads are
at HEAD a578f34023ba421cca43e5c79c38cc1c837dca77, written 2026-12-12T16:20Z
(G). Every count below is true at those freezes, not in general. n/p = not
published in the brief or this clone.

Context (B): the burst_lander landed 19 git rows in this wave, zeroing the
eighteen allocated seats. READY rows git20 and git11-plan may still be landing at
the freeze; fill16 rows report BURST brief-404 in some seats (not this one — this
brief is readable); the git15 row's agent rc125 doors failed 13:43:35Z and stays
claimed/open for the lead (evidence only, separate from the landed 19); HELP-
blocked 7 still blocked, with git29/git41 seats (blocked rows distinct from
landed ones) and git4's READY-flipped blocked row named. This seat's audited row
is in neither the HELP-blocked list nor a separate blocked row of its own —
contrast git29/git41/git4.

## Wave table — both clocks, all 19 landed rows (G committer, B LANDED note, D lag)

| Pos. (G) | Seat | Sha (12) | Commit (G) | LANDED note (B) | Lag (D) |
|---:|---|---|---|---|---:|
| 1 | git2 | f13d8bcef99b | 13:40:06Z | 13:43:50Z | 224 s |
| 2 | git11 (unallocated) | 2f2cec373129 | 13:40:13Z | n/p in this brief | — |
| 3 | git23 | b469c96159df | 13:40:22Z | 13:43:56Z | 214 s |
| 4 | git32 | 207a33eb659a | 13:40:28Z | 13:43:59Z | 211 s |
| 5 | git41 | 031f743ba88b | 13:40:33Z | 13:44:02Z | 209 s |
| 6 | git8 | 1147bc77c38f | 13:40:36Z | 13:44:05Z | 209 s |
| 7 | git17 | c3f1fb6b4c20 | 13:40:39Z | 13:44:07Z | 208 s |
| 8 | git26 | ec65d0a4a6f4 | 13:40:43Z | 13:44:11Z | 208 s |
| 9 | git5 | 875e7ef98adc | 13:40:47Z | 13:44:13Z | 206 s |
| 10 | git44 | 344ac1f72453 | 13:40:52Z | 13:44:17Z | 205 s |
| 11 | git50 | 7a5cb772c373 | 13:40:59Z | 13:44:19Z | 200 s |
| 12 | git14 | e6c34ab44bf7 | 13:41:05Z | 13:44:22Z | 197 s |
| 13 | git38 | 2a0621a7e56a | 13:41:11Z | 13:44:26Z | 195 s |
| 14 | git29 | a46a9a7447cf | 13:41:16Z | 13:44:30Z | 194 s |
| 15 | git35 | 406be388d2f4 | 13:41:20Z | 13:44:33Z | 193 s |
| 16 | git47 | 74379697fa16 | 13:41:24Z | 13:44:37Z | 193 s |
| 17 | git4 | 63ba517d9c18 | 13:41:28Z | 13:44:42Z | 194 s |
| 18 | git43 | 18299083797e | 13:41:33Z | 13:44:44Z | 191 s |
| 19 | **git25 (this seat, LAST commit)** | **a963a122f71f** | **13:41:37Z** | **13:44:47Z** | **190 s** |

Derived wave numbers (D): on the 18 allocated rows (the only rows whose B clocks
this brief publishes), commit order (G) and LANDED-note order (B) are the same
permutation; git25 is 19th of 19 on G and 18th of 18 on B-filtered (the 19th
commit, git11, has no B clock in this brief). Commit-clock span 91 s
(13:40:06Z-13:41:37Z, all 19), LANDED-note span 57 s (13:43:50Z-13:44:47Z,
allocated 18). Lag over the 18: range 190-224 s, median 202.5 s, mean 202.3 s.
The 19th commit (git11, position 2 on G) sits inside the block; its hub second
is not published here, so no lag is computed for it and none is interpolated
(F3). Gap agreement on the 18 allocated rows: the first allocated G gap
(git2->git23) is 16 s because the unallocated git11 commit (7 s + 9 s) sits
inside it, against a 6 s B gap, so the lag drops 10 s at that first allocated
gap; thereafter every allocated G gap is 3-7 s while B gaps are 2-6 s, and the
lag declines to 190 s at the tail. The single +1 s uptick is at git4 (193->194
s): git47->git4 is 4 s on G but 5 s on B, the only allocated gap where B
exceeds G.

Audited-row legs (D): filed->commit (G) 7408 s; filed->LANDED-note (B) 7598 s;
commit(G)->LANDED-note(B) lag 190 s; G offset from head 91 s of 91 s (100.0%,
last commit); B offset from head 57 s of 57 s (100.0%, last allocated note);
gap-in 4 s on G, 3 s on B (from git43); gap-out none (tail of wave).

## Findings

**F1 — The wave label and the payload label disagree; the row id is the only
join key, and this block proves it.** The brief calls this landing cycle186
("cycle186 replacements"); the 19 commit subjects name the *study targets* of the
payloads (wave174, wave175, wave176, wave181), not the landing wave. The audited
subject says "git25-wave174-landing-1212 [fill16]" while its row id is
t_2612121138098e087e, the row the brief allocates to this seat, and the payload's
own first lines say "This row: t_2612121138098e087e". A join on wave name would
pair this commit with the wrong census (the wave174 studies), and a join on
clock proximity is also unsafe because the lag (F3) moves. The surviving key is
the row id carried in both the brief allocation and the commit subject — the
same lesson the wave36 study reached, now demonstrated inside a single 19-commit
block whose subjects name four different prior waves.

**F2 — Position is 19th of 19 on G and 18th of 18 on B-filtered; the
denominators differ and both must be stated.** This seat is the last flip on
both clocks: 91 s of 91 s on the commit clock (100.0%, D) and 57 s of 57 s on
the allocated-note clock (100.0%, D). Order on the shared 18 is identical on both
clocks, with a neighbour 4 s / 3 s before (git43). The single G-only commit
(git11, position 2 on G) sits before this seat, not after it, so it inflates only
the G denominator; the numerators happen to agree (last on both) only because
this seat is the tail on both clocks. A single "19th" sentence without its clock
and denominator is unsound: 19/19 G and 18/18 B are the same numerator with
different denominators, and the unallocated git11 commit is the reason. (Contrast
wave174, where the unallocated commit sat after the seat and the same numerator
also agreed; the agreement is structural to the seat being the tail, not
evidence of a stable position.)

**F3 — The lag is a declining-wide structure: 224 s at the head, 190 s at the
tail, a 34 s drop equal to the span difference (91 s G - 57 s B), with one +1 s
uptick where a B gap exceeds its G gap.** Over the 18 allocated rows the lag
runs 224, 214, 211, 209, 209, 208, 208, 206, 205, 200, 197, 195, 194, 193, 193,
194, 191, 190 s. The commit pass is wider than the note pass end to end (mean
allocated G gap 5.35 s vs mean B gap 3.35 s; 91 s vs 57 s over the same 17
allocated gaps), so each allocated gap removes on average 2 s of lag and the
total drop is exactly 91 - 57 = 34 s. The one uptick (git47->git4, 193->194 s)
is the only allocated gap where B (5 s) exceeds G (4 s). This is not a seat
latency: the last flip carries the smallest lag and the first flip the largest,
because the commit pass starts ahead and stays wider. No per-seat service
process produces a 34 s monotone decline tied one-for-one to the gap widths; a
systematic displacement between two differently-stamped passes does. Cause (hub
skew vs batched flips vs preserved timestamps) is not decidable from this clone
(Risks). What is decidable: this wave's honest summary is range 190-224 s,
median 202.5 s, declining-wide, head 224 s, tail 190 s — not "constant" and not
any prior wave's shape. The three prior same-seat waves were plateau-then-decline
200-233 s (wave29), monotone creep 142-144 s (wave36), and head-drop-then-flat
149-155 s (wave174); this is a fourth shape, so no shape transfers and the rule
must be re-measured per wave.

**F4 — Squash equivalence is verified in-clone, not assumed from the note
text.** The audited sha a963a122f71fda5170671d0d5bd1a6746c87bc08 is in this
clone (E6/E8): its subject names the audited row, its parent is the previous
wave commit (18299083797e, git43) and its child is the next landing (eca83e91,
git20 at 13:54:57Z — a later row, not part of this block), it is an ancestor of
HEAD a578f34, and its tree version of the landed file is byte-identical to
HEAD's (empty diff, blob 42c510d13aeab2085bec1d4ee2f97411e5cad661 both sides).
The landed payload is one file, 419 insertions — the wave174 study, nothing else.
(Verified for this seat only; sibling shas were verified to exist with matching
subjects/committer times in the wave table, but their trees were not diffed here.)

**F5 — The audited row is a study of a study; identity is by row id, and the
payload's own clocks are not reused as this landing's clocks.** The payload
`git25-wave174-landing-1212.md` already carries a STUDY note and a READY-note
draft for row t_2612121138098e087e (E4), but those are agent-written text, not
hub timestamps. This file therefore cites the payload only for (a) the identity
join in F1, (b) the prior-wave offset reading in F3, and (c) the blob/ancestor
check in F4. It never treats the payload's embedded 11:27:20Z numbers as events
of this landing.

**F6 — READY->LANDED is refused as a point; the clock-safe bound is [0 s,
7598 s], and the 190 s commit->note gap must not be used as a lower bound.** The
hub READY clock for this row is n/p (E5), as are its SEEN/BURST clocks (E2/E3) —
the clone contains only the agent-written READY draft inside the landed file
(E4). By code order (`burst/supervisor.py:515-522`: commit, pytest, push, SEEN,
READY; landing after READY) the READY hub clock lies in (filed 11:38:09Z,
LANDED-note 13:44:47Z], so READY->LANDED lies in [0 s, 7598 s] from G+B clocks
alone. The predecessor's (155 s, 3191 s] bound (Prior work 1) subtracted the
commit->note lag from the lower end; that is a frame conflation — the committer
clock and the hub note clock are the two clocks being compared, so their
difference cannot also bound a hub-to-hub leg. This file standardizes on the
wave29 study's clock-safe form (Prior work 2). Neighbour LANDED clocks (3 s away)
bound only the landing, never the missing READY leg.

**F7 — First-try: no FIX evidence in either source, stated at that strength.**
(a) The brief names no FIX leg for this row, and its HELP-blocked 7 name git29
and git41 seats (blocked rows distinct from their landed rows) plus git4's
READY-flipped blocked row — git25 is in neither that list nor a separate blocked
row of its own. (b) In-clone, exactly one commit names
t_2612121138098e087e (`git log --all --grep`, count 1, E8) — no second
READY-shaped commit supersedes a first. Together: first-try landing of this row
in this wave, on the evidence available. The hub FIX-note stream itself is n/p in
this clone, so "no FIX was ever posted" is a stronger claim than this file makes.
The audited row's payload is a study, not a code change, so a FIX round would
have been visible as a second commit naming the row — none exists (E8).

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30,
measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Join a landing audit on the row id, never on the wave label or clock proximity: publish the row id from the brief and the row id in the commit subject side by side before any census (here the brief says cycle186 while the 19 subjects name target waves 174/175/176/181; only the row id pairs them) | 5 | 5 | 5 | **5.00** |
| 2 | Publish the lag as a span difference plus segment structure, not a single median: state head lag, tail lag, and that the drop equals the commit span minus the note span (here 224->190 s, drop 34 s = 91 s - 57 s), and name every gap whose sign reverses the trend (here git47->git4, +1 s because B 5 s > G 4 s) | 5 | 5 | 4 | **4.70** |
| 3 | State wave position on both clocks with both denominators before any latency sentence: full-wave position on G, allocated-filtered position on B (here 19th/19 G at 91 s/91 s; 18th/18 B at 57 s/57 s, same numerator, different denominators). Where the brief publishes only a subset of B clocks (18 of 19 here), say so and do not interpolate the missing one | 5 | 4 | 4 | **4.40** |
| 4 | Verify squash equivalence in-clone before citing a LANDED sha: ancestor-of-HEAD, subject carries the row id, parent/child are the wave neighbours, tree diff empty for the landed path (here all pass for a963a12, E6/E8). A sha prefix in note text is a claim, not a check | 4 | 5 | 4 | **4.30** |
| 5 | Refuse READY->LANDED as a point and bound it clock-safely: carry n/p, use [0 s, filed->LANDED-note], and never tighten the bound with the commit->note lag (F6: here [0, 7598] s). A cross-clock offset is not a hub-leg lower bound | 5 | 4 | 3 | **4.00** |
| 6 | Claim first-try only as searched negative evidence, both sources named: brief blocked/FIX list exclusion + in-clone `git log --grep` count for the row (here excluded from the HELP-blocked list and any separate blocked row; count 1). "Landed, therefore first-try" is circular | 4 | 4 | 3 | **3.70** |
| 7 (REJECTED) | Rank seats by their commit->LANDED-note lag: git2 (224 s) would rank "slowest" and git25 (190 s) "fastest" — ranking the head's commit-clock lead over the note clock, not seats. The spread is wave structure end to end | 1 | 5 | 1 | **2.20** |

Winner: rule 1 — a wrong join invalidates every number below it, and this block
is the first in-tree wave whose 19 subjects name four different prior waves while
the brief names a fifth label (cycle186). Rule 2 extends the offset rule to a
declining-wide shape governed one-for-one by gap widths (drop = span difference).
Rule 3 keeps position honest across denominators; rule 4 proves the sha; rule 5
keeps the unpublished READY leg unpublished and corrects the predecessor's
cross-clock lower bound; rule 6 states first-try at its true strength. Rule 7 is
rejected outright: the last flip is the "fastest" here only because the commit
pass is wider than the note pass, not because the seat worked faster.

First executable step (rules 1+2, as its own builder row, no code in this study
row): a landing-offset readout that, for a named done_at window, joins brief
allocations to in-clone commits **by row id**, then prints per row: row id,
position on both clocks with both denominators, head/tail lag, the span
difference, and every gap whose sign reverses the trend — stamping n/p on any
unpublished hub clock (here the git11 commit). Red first: a fixture whose commit
subjects carry a different wave label from the brief must still join by row id,
and a fixture whose note pass is uniformly narrower than its commit pass must
show a monotone lag decline with the exact span difference — a median-only
readout would report 202.5 s and hide both the 34 s decline and the git11 gap;
then green when the readout reproduces this file's wave table (19 rows, 18 lags
190-224 s, git25 last on both clocks at 190 s, git11 n/p). Check:
`python3 -m pytest -q` green on the readout's own tests.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded from the
count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation, sibling allocations, done_at window,
  leader-probe freeze, HELP-blocked list, fill16/fill18 notes and scoped-landed
  count — 2026-12-12 — row t_261212134756c3c597 brief (hub), quoted in E1-E10
  and the wave table
- S2 (tool): git show/log committer times, subjects, parents, stats and tree
  diffs for the 19 wave shas, incl. a963a12 — 2026-12-12 (commits) / read
  2026-12-12 — `git log`/`git show`/`git diff` in this repo at HEAD a578f34
- S3 (tool): supervisor SEEN/READY posting semantics and the commit->pytest->
  push->READY order — 2026-12-12 (code read) — `burst/supervisor.py:515-522`
  (this repo)
- S4 (tool): LANDED-note recognised form (`LANDED <branch> <sha>`) — 2026-12-12
  (code read) — `superleader/ready_note.py:98-99,122` (this repo)
- S5 (tool): dated-source freshness classes and thresholds — 2026-12-12 (code
  read) — `tools/study_freshness_check.py:1-11` (this repo)
- S6 (method): predecessor same-seat landing study (audited payload), G/B/D
  clocks and head-drop-then-flat offset reading — 2026-12-12 —
  `studies/git25-wave174-landing-1212.md` (this repo, landed as a963a12)
- S7 (method): wave29 landing study, clock-safe READY bound and plateau-then-
  decline offset reading — 2026-12-12 — `studies/git25-wave29-landing-1212.md`
  (this repo)
- S8 (method): wave36 first-flip study, wave-label-vs-row-id lesson and
  near-constant creep — 2026-12-12 — `studies/git25-wave36-firstflip-1212.md`
  (this repo)
- S9 (method): READY-to-LANDED latency study, wave compression and interval-
  bounds discipline — 2026-12-10 — `studies/ready-to-landed-latency-1210.md`
  (this repo)
- S10 (method): filing-to-claim latency study, leg split and censoring
  discipline — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo)
- S11 (method): lander wave batching study, sequential-drain reading and clock
  boundary — 2026-12-11 — `studies/lander-wave-batching-1210.md` (this repo)

Dated sources inside their class: S1-S11 = 11. Interval, ordering, span and
median arithmetic over the dated G+B clocks above is proven math, flagged here
and excluded from that count.

## Risks / what would refute this study

- If a hub export publishes this row's SEEN/READY note timestamps or the LANDED
  note sha, F6's refusal should be replaced with the measured READY->LANDED leg;
  F1-F5 and F7 do not depend on it (F7(a) would only strengthen).
- If the lander's push log shows the 19 commits were pushed at their committer
  times and the board flips ticked at a fixed cadence, F3's declining-wide
  structure gains its mechanism (commit pass wider than flip pass by ~2 s per
  row); if instead the hub clock is shown skewed, the mechanism is skew. Either
  refutes any per-seat reading of the lag (rule 7 stays rejected); neither
  changes the range, order or positions.
- If committer timestamps are shown to be preserved original branch-commit times
  (replayed with dates intact), then the linear parent chain (E6) — not the
  times — is the lander evidence, and the filed->commit leg (7408 s) must be
  recomputed against the agent-branch commits, which are not in this clone. F4
  (tree/ancestor) is unaffected.
- If the 19th commit's (git11) hub LANDED clock is published — it is unallocated
  in this brief — F2's B denominator becomes 19 and the B span/share recompute;
  git25's B position would not move (git11 sits before it on G and its note, if
  any, would be inside the window). F3's lag structure is stated on the
  allocated 18 and would extend, not collapse.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells, and every D value here is then recomputed,
  not patched. The post-wave commits eca83e91 (git20, 13:54:57Z) and 787251a
  (SL-PLAN round 36, 13:55:01Z) are later rows, not part of this block.
- The audited row's payload is a study, not a code change: if a later audit finds
  a FIX round for this row, it would appear as a second commit naming
  t_2612121138098e087e — E8's count of 1 would be refuted and F7 would weaken
  accordingly.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git25-wave186-landing-1212.md` -> see checker-reported count (>=5
  satisfied by the evidence table, wave table and sources above).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git25-wave186-landing-1212.md` -> exit 0 expected (dated sources
  S1-S11 all 2026-12-10..2026-12-12, within 60 days of 2026-12-12).
- Derived-number audit (stdlib recomputation 2026-12-12): lags over the
  allocated 18 range 190-224 s, median 202.5 s, mean 202.3 s; git25 lag 190 s,
  filed->commit 7408 s, filed->LANDED 7598 s; G span 91 s (19 rows) / B span
  57 s (18 rows); order identical on the shared 18; one +1 s uptick at git4 —
  all match the tables above.
- Full suite: see checker-reported `python3 -m pytest -q` pass count on the
  RESULT line.

## READY note (for row t_261212134756c3c597)

`READY burst/t_261212134756c3c597 <sha>` — this row adds only
`studies/git25-wave186-landing-1212.md`. Landing audit (2026-12-12 wave):
git25's t_2612121138098e087e verified in-clone as a963a12 (ancestor of HEAD,
subject carries the row, tree-equal, 1 file/419 insertions, parent 18299083);
19th of 19 landings on the commit clock (13:41:37Z G), 18th of 18 on the
allocated-note clock (13:44:47Z B); the 190 s commit->note lag sits at the tail
of a declining-wide structure (wave range 190-224 s, drop 34 s = G span 91 s -
B span 57 s, one +1 s uptick at git4) — wave structure, not a seat latency;
READY clock unpublished, latency refused ([0 s, 7598 s]); first-try on searched
negative evidence (HELP-blocked list and any separate blocked row exclude this
seat; 1 commit in clone names it). CHECK outputs in the section above.

## FILES

studies/git25-wave186-landing-1212.md (new — this row's only changed file)
