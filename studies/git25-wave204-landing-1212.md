# Wave204 landing (git25): 3rd flip of the 16:43:02Z-16:43:25Z wave 1 (of two waves)

Study date: 2026-12-12
Seat: git25 · This row: t_2612121700482cb4f1 (SL-GOAL fill10, cycle204 replacements, stem `SL-GOAL study git25-wave204-landing-1212 [fill10]`) · Audited landed row: t_261212134756c3c597 · Slug: `git25-wave204-landing-1212`
Files: studies/git25-wave204-landing-1212.md (new, this file only)

Topic, in the brief's own words: "git25 -> studies/git25-wave204-landing-1212.md —
t_261212134756c3c597 done 16:43:10Z." The brief adds the standing audit for every
seat: the row's full note chain (claim/SEEN -> READY at/by/sha -> LANDED note
sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources
and a ranked fleet lesson. This file owns git25's seat in the 2026-12-12
fill10 replacements for the ten seats zeroed by two commit waves — wave 1
16:39:56Z-16:40:43Z (hub flips 16:43:02Z-16:43:25Z) and wave 2 16:55:00Z-16:56:19Z
(hub flips 16:58:30Z-16:59:10Z) — whose leader probe 16:57:51Z reads OPEN=0 for
each of the ten seats. It does not re-derive the landed row's own content: that
row's payload is the predecessor study `git25-wave186-landing-1212`, audited here
as its landing (446 insertions, one file, sha 5f65f5e). The audited row therefore
wrote a landing study two waves' worth of cycles earlier (wave186); this file
audits that row's landing and applies the same clock discipline to it, now
against a two-wave block.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/ | grep study` returns `study_freshness_check.py`
only, measured 2026-12-12), so per in-tree precedent the note ships inside the
deliverable.

- ASKS: one dated-source landing audit of git25's landed row
  t_261212134756c3c597 from hub/brief + in-clone evidence to a ranked conclusion:
  full note chain with timestamps, the LANDED sha verified (not assumed),
  READY->LANDED latency or its honest bound, first-try or not, >=5 dated sources.
  Deliverable is the one allocated file; no code, no other study touched.
- BEST: reuse-after-audit. The same-seat predecessors' G/B/D clock definitions,
  their refused SEEN/READY legs and their offset-structure readings already exist
  in-tree (Prior work 1-5). The gap owned here is a *two-wave* landing: nobody has
  yet joined this 21-row block's in-clone committer clocks (16:39:56Z-16:56:19Z,
  two passes) to the brief's ten allocated done_at clocks across both passes, nor
  read what a 7-target-wave + 3-plan-row heterogeneity does to the row-id join and
  what the OPEN=0-at-probe boundary means when wave 2's notes post after the probe.
- DATA: measured 2026-12-12 in this checkout at HEAD 3f18a1a. In-clone clocks
  (G): `git show`/`git log` committer times, subjects, parents, stats and tree
  diffs for the 21 wave rows, plus the audited sha's ancestor/blob checks.
  Brief/hub clocks (B, labelled throughout, never invented): this row's done_at
  16:43:10Z and the nine sibling allocated done_at clocks, both wave windows,
  leader probe 16:57:51Z (OPEN=0 for each of the ten seats), scoped landed >=882
  (cycle204), HELP7-released 7 todo unclaimed. Hub SEEN/BURST/READY note
  timestamps and the hub LANDED-note sha for this row are published nowhere in the
  brief or this clone (`board.db` is empty, 0 rows, measured this run) — refused,
  not estimated (F6). Every delta recomputed this session with stdlib `datetime`
  subtraction from the G+B clocks; derived values labelled D.
- PLAN: (1) stand-down check; (2) verify the LANDED sha 5f65f5e in git (ancestor,
  subject, tree equality, parent/child, commit count naming the row); (3) evidence
  table separating G from B; (4) two wave tables joining both clocks per row (the
  ten allocated B clocks; the other 11 in-clone commits are G-only, n/p); (5)
  findings on label mismatch, two-wave position, per-wave lag structure, READY
  bounds, first-try and the probe-boundary caveat; (6) ranked rules scored with a
  named winner and first executable step; (7) the checker runs the brief CHECK,
  the freshness tool and the full suite.
- DONE-10/10: this file exists on the branch; evidence table carries row ids +
  timestamps and the LANDED sha with provenance and freeze times; >=5 dated
  sources in class; ranked rules >=3 scored with a winner; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` passes (>=5); full suite green as
  reported by the checker; `git status` shows only this one studies file added by
  this row (the harness `opencode.json` edit present at start is not committed,
  per the predecessors' DONE-10/10).

Stand-down (done-when 0): checked 2026-12-12 before writing — `git log --all
--oneline -- studies/git25-wave204-landing-1212.md` returns 0 commits,
`git log --all --grep=git25-wave204` returns 0, and the file is absent from the
worktree, so no sibling row landed it first. Two unrelated sibling wave204 studies
(e.g. git27-wave204) already landed at 18:27Z from row t_261212170050cd2663, but
this seat's slug did not. The brief is readable this run, so the BURST brief-404 /
BRIEF-MIRROR condition does not apply here.

## Question

For git25's landed row t_261212134756c3c597 — done_at 2026-12-12T16:43:10Z (B),
brief allocation this seat, in-wave-1 position 3 — what is the full note chain
that can honestly be reconstructed, is the landed sha the squash-equivalent commit
in this clone, what are its wave position and READY->LANDED latency, and was it
first-try?

Definitions (provenance per line: **G** = git/in-clone measured this run, **B** =
brief/hub-supplied, **D** = derived by stdlib subtraction this run from G+B
clocks; freeze clocks in the evidence table):

- **LANDED note** = the hub done_at clock for the row (the brief's "done" time,
  lander flip), clock B. **Committer clock** = the `git log` committer time of the
  landed sha, clock G. They are different clocks and are never conflated; a
  subtraction across them is labelled D and read as the elapsed gap between two
  published events, never as a seat leg.
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is unpublished for this row (board.db empty, no hub export in
  the clone), so this file reports a bound, not a point (F6).
- **First-try** = no FIX note / FIX->todo flip for the row before its landing,
  evidenced by (a) the brief's blocked/FIX lists and (b) a negative in-clone
  search for a second commit naming the row. Both legs are labelled; neither is a
  hub export.
- **Lag** = LANDED-note clock (B) minus committer clock (G), labelled D. It is the
  elapsed gap between the commit event and the hub flip event, not a per-seat
  service time (F3).
- **Allocated** = the seat whose done_at (B) this brief publishes. Only ten of the
  21 in-clone wave rows are allocated; the other 11 have a G commit clock and an
  n/p B clock in this brief and are carried as G-only rows, never interpolated.

## Prior work read first (named, read 2026-12-12 before writing)

1. `studies/git25-wave186-landing-1212.md` (git25, 2026-12-12; this audited row's
   own payload, 446 insertions) — the G/B/D clock definitions reused here, its
   refused SEEN/READY legs, its "declining-wide" offset reading (190-224 s, drop
   34 s), and the row-id-join lesson (F1 with four prior wave labels). This file's
   F2-F3 and F6 revise and extend that reading to a two-wave, seven-label block.
   The payload landed here as sha 5f65f5e (E6/E8); its own first lines carry the
   identity line used for the join.
2. `studies/git25-wave174-landing-1212.md` (git25, 2026-12-12) — head-drop-then-
   flat offset reading and the audit-of-a-study chain. Reused for F5 and the
   offset taxonomy.
3. `studies/git25-wave29-landing-1212.md` (git25, 2026-12-12) — plateau-then-
   decline offset reading; clock-safe READY bound. Reused for F6.
4. `studies/git25-wave36-firstflip-1212.md` (git25, 2026-12-12) — "wave labels
   disagree across sources; row ids do not." Reused and strengthened by F1.
5. `studies/ready-to-landed-latency-1210.md` (git50, 2026-12-10) — wave
   compression: waits end by a wave event, not per-row service; interval bounds
   over invented medians. Reused for F3/F6 and the rejected rule 7.
6. `studies/git7-wave196-landing-1212.md` (git7, 2026-12-12) — a 434 s READY->
   LANDED whose note-flush leg dominates; landed sha a same-tree re-commit of the
   READY sha. Reused for F6 (the READY leg is real even when the hub clock here
   is n/p) and the note-flush mechanism.
7. `studies/git7-wave197-landing-1212.md` (git7, 2026-12-12) — a 200 s READY->
   LANDED on a clone where the READY object is already pruned. Reused: an n/p
   READY clock is a check-hygiene condition, not proof the leg is zero.
8. `superleader/ready_note.py:84-105,107` (read 2026-12-12) — `_kind_of` recognises
   `READY`/`LANDED`/`SEEN`/`FIX` and `parse` fills branch/sha only for READY and
   LANDED notes that carry them; the hub note stream itself is not in this clone.
9. `burst/supervisor.py:530-538` (read 2026-12-12) — code order is pytest, then
   `git rev-parse HEAD` for the sha, then push, then (only if green and pushed)
   `SEEN: pytest ...` then `READY <branch> <sha>`. Reused for the code-order bound
   in F6 and for first-try in F7.

## Evidence table (2026-12-12, UTC; provenance per cell)

| # | Event (audited row t_261212134756c3c597, git25) | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding) | 2026-12-12T13:47:56Z | G (id t_261212134756c3c597; decode YYMMDDHHMMSS) |
| E2 | Claim / SEEN note (clock + agent-seconds) | **n/p — refused (F6)** | hub notes absent; `board.db` 0 rows (G) |
| E3 | BURST note (any) | **n/p — none quoted in brief** | B (brief quotes none for git25) |
| E4 | Mirror artifact in clone | landed file's embedded STUDY + READY-note draft, `studies/git25-wave186-landing-1212.md` (446 lines) | G (agent-written text in the landed file, not a hub note) |
| E5 | READY note (at/by/sha) | **n/p — refused (F6)**; code order: after green pytest + successful push, SEEN first | G code semantics (`burst/supervisor.py:530-538`); hub clock B-absent |
| E6 | Commit on fleet main | 5f65f5e79571b4abf52b44aecfe78d04a0925090, committer 2026-12-12T16:40:07Z (`11:40:07-05:00`), subject "SL-GOAL study git25-wave186-landing-1212 [fill18] (burst agent git25, row t_261212134756c3c597)", parent 1fabdee3995fef11b1bef655b456374f73d2616e (git27, SL-PLAN round 37), child 5fd686b (git45, 16:40:11Z); 1 file, 446 insertions | G (`git show --stat`, this run) |
| E7 | LANDED note (done_at) | 2026-12-12T16:43:10Z | B (brief allocation: "t_261212134756c3c597 done 16:43:10Z") |
| E8 | Squash equivalence | sha is ancestor of HEAD 3f18a1a; `git diff 5f65f5e HEAD -- studies/git25-wave186-landing-1212.md` empty; exactly 1 commit in clone names this row | G (this run) |
| E9 | READY->LANDED bound | **n/p as a point**; clock-safe bound [0 s, 10514 s] = [0, filed->note] (F6) | D (G filed + B note) |
| E10 | First-try evidence | brief names no FIX leg for this row; HELP-blocked/HELP7-released lists do not name git25's seat; 1 commit names the row (E8) | B (brief) + G (E8) |

Freeze clocks: wave-1 commit window 2026-12-12T16:39:56Z-16:40:43Z (G); wave-1
LANDED-note window 16:43:02Z-16:43:25Z (B, brief intent line); wave-2 commit window
16:55:00Z-16:56:19Z (G); wave-2 LANDED-note window 16:58:30Z-16:59:10Z (B, brief);
leader probe 2026-12-12T16:57:51Z with OPEN=0 for each of the ten seats (B, brief);
scoped landed >=882 (cycle204) (B). This study's git reads are at HEAD
3f18a1a21f2ff3d91b7b7a5dcad291b741d66a0d, shared-note last written 13:06:03-05:00,
read 2026-12-12T18:2xZ (G). Every count below is true at those freezes, not in
general. n/p = not published in the brief or this clone.

Context (B): the burst_lander landed 21 git rows in the two waves, zeroing the ten
allocated seats. The 21 rows are not homogeneous: 8 SL-GOAL study rows land in wave
1 and 12 in wave 2, but three of the 21 (git27, git16, git22) are **SL-PLAN round
37 plan rows**, not studies — a seat can be zeroed by a plan, and this seat's
audited row's git parent is one of them (E6). READY rows may still be landing at the
freeze; HELP7-released rows are 7 todo unclaimed (evidence only, separate from the
landed 21). This seat's audited row is in neither the HELP blocked list nor a
separate blocked row of its own — it landed.

## Wave 1 table — both clocks, 9 landed rows (G committer, B LANDED note, D lag)

| Pos. (G) | Seat | Sha (12) | Commit (G) | LANDED note (B) | Lag (D) |
|---:|---|---|---|---|---:|
| 1 | git40 | df2eadb | 16:39:56Z | 16:43:02Z | 186 s |
| 2 | git27 (SL-PLAN r37) | 1fabdee | 16:40:02Z | 16:43:05Z | 183 s |
| 3 | **git25 (this seat)** | **5f65f5e** | **16:40:07Z** | **16:43:10Z** | **183 s** |
| 4 | git45 | 5fd686b | 16:40:11Z | 16:43:13Z | 182 s |
| 5 | git8 (unallocated) | f6e0620 | 16:40:15Z | n/p in this brief | — |
| 6 | git36 | 107fea8 | 16:40:23Z | 16:43:18Z | 175 s |
| 7 | git49 | 3d8805f | 16:40:27Z | 16:43:21Z | 174 s |
| 8 | git48 | dd7d5ec | 16:40:31Z | 16:43:23Z | 172 s |
| 9 | git46 | d33d7e1 | 16:40:43Z | 16:43:25Z | 162 s |

## Wave 2 table — both clocks, 12 landed rows (G committer, B LANDED note, D lag)

| Pos. (G) | Seat | Sha (12) | Commit (G) | LANDED note (B) | Lag (D) |
|---:|---|---|---|---|---:|
| 1 | git11 (unallocated) | 625406c | 16:55:00Z | n/p in this brief | — |
| 2 | git15 (unallocated) | c819423 | 16:55:13Z | n/p in this brief | — |
| 3 | git32 | cee463e | 16:55:19Z | 16:58:37Z | 198 s |
| 4 | git19 (unallocated) | 6eefd2d | 16:55:24Z | n/p in this brief | — |
| 5 | git21 (unallocated) | a243bd9 | 16:55:36Z | n/p in this brief | — |
| 6 | git6 (unallocated) | bc0c48d | 16:55:43Z | n/p in this brief | — |
| 7 | git1 (unallocated) | 45bd242 | 16:55:49Z | n/p in this brief | — |
| 8 | git16 (SL-PLAN r37, unallocated) | f494128 | 16:55:56Z | n/p in this brief | — |
| 9 | git20 (unallocated) | 00bf1f2 | 16:56:03Z | n/p in this brief | — |
| 10 | git43 | 276d5b2 | 16:56:09Z | 16:59:04Z | 175 s |
| 11 | git22 (SL-PLAN r37, unallocated) | 316dfb1 | 16:56:14Z | n/p in this brief | — |
| 12 | git9 (unallocated) | 447b106 | 16:56:19Z | n/p in this brief | — |

Derived wave numbers (D). **Wave 1** on the 8 allocated rows (the only rows whose B
clocks this brief publishes): commit order (G) and LANDED-note order (B) are the
same permutation; git25 is 3rd of 9 on G and 3rd of 8 on B. Commit-clock span 47 s
(9 commits, 16:39:56Z-16:40:43Z), LANDED-note span 23 s (8 allocated, 16:43:02Z-
16:43:25Z). Lag over the 8: range 162-186 s, median 178.5 s, mean 177.1 s.
Head->tail drop 24 s = 47 s (G span) - 23 s (B span), exact. **Per-gap sign**: every
allocated wave-1 gap has G >= B, so the lag declines monotonically with no uptick
(git40->git27 +3, git27->git25 0, git25->git45 +1, git45->git36 +7 across the
unallocated git8 slot, git36->git49 +1, git49->git48 +2, git48->git46 +10). The one
wide allocated gap (+7 at git45->git36) and the tail gap (+10 at git48->git46) are
inflated by the unallocated rows sitting inside them on G.

**Wave 2** on the 2 allocated rows only (git32, git43): lag 198 s at git32, 175 s
at git43, drop 23 s = G gap (git32->git43 = 50 s) - B gap (27 s), exact. The
block's G head (git11, 16:55:00Z) and G tail (git9, 16:56:19Z) are both
unallocated (n/p note), so no block-edge head->tail drop is defined for wave 2 — only
the two allocated points bracket it. G span (12 commits) 79 s; B span (2 allocated)
27 s.

Audited-row legs (D): filed->commit (G) 10331 s (2 h52 m11 s); filed->LANDED-note
(B) 10514 s (2 h55 m14 s); commit(G)->LANDED-note(B) lag 183 s; G offset from wave-1
head 11 s of 47 s (23.4%); B offset from wave-1 note head 8 s of 23 s (34.8%);
gap-in git27->git25 5 s on G, 5 s on B; gap-out git25->git45 4 s on G, 3 s on B.

## Findings

**F1 — The brief label matches none of the 21 commit subjects; the row id is the
only join key, and this block proves it harder than wave186 did.** The brief calls
the landing cycle204 / fill10 / wave204. The 21 commit subjects instead name seven
different *target study waves* — 174 (git21), 175 (git45, git49), 176 (git6), 178
(git15), 186 (git25, git32, git8, git43), 191 (git40, git36, git48, git11, git20,
git1, git9), 192 (git46, git19) — plus three SL-PLAN round 37 plan rows (git27,
git16, git22) that carry no study wave at all. Fill labels in the subjects span
fill2/4/8/12/16/18/23. The audited subject says "git25-wave186-landing-1212
[fill18]" while its row id is t_261212134756c3c597, the row the brief allocates to
this seat, and the payload's own first lines say "This row: t_261212134756c3c597".
A join on wave name, on fill number, or on clock proximity is unsafe across a block
this heterogeneous; the surviving key is the row id carried in both the brief
allocation and the commit subject. wave186's lesson (row id over wave label) now
holds across 7 waves + 3 plans + 7 fills, not 4 waves.

**F2 — Position is 3rd of 9 on G and 3rd of 8 on B; the denominators differ and
both must be stated.** This seat is an early, not a tail, flip on both clocks: 3/9
on the commit clock (11 s of 47 s, 23.4%) and 3/8 on the allocated-note clock
(8 s of 23 s, 34.8%). The numerators agree (3) while the denominators differ (9 vs
8) because the single unallocated G-only commit in wave 1 — git8, position 5 on G —
sits **after** this seat on G and has no B clock, so it inflates only the G
denominator. The two clocks disaggregate the share (23.4% vs 34.8%): the seat is
proportionally earlier on the note pass than on the commit pass. A single "3rd"
sentence without its clock and denominator is unsound; and the position is a wave-1
position — wave 2 carries none of this seat's rows. (Contrast wave186, where this
seat was the 19th/19-G, 18th/18-B tail in a single wave.)

**F3 — Each wave's lag is a wide-then-declining structure governed one-for-one by
gap widths; wave 1 is monotone (no uptick), wave 2 is a two-point bracket. Report
ranges and the span difference, never a lone median.** Wave 1 lags run 186, 183,
183, 182, 175, 174, 172, 162 s and fall monotonically because every allocated G gap
>= its B gap, so the total drop (24 s) equals the G span (47 s) minus the B span
(23 s), exact. Wave 2 has only two allocated points, so its honest summary is the
bracket 198 s -> 175 s (drop 23 s = 50 s G gap - 27 s B gap); no block-edge median
is defined because its G head and tail are unallocated. This is not seat latency:
the earliest flip carries the largest lag and the latest the smallest, because the
commit pass is wider than the note pass. The per-gap rule (drop = sum of G-gap
minus B-gap over allocated gaps) reproduces both waves exactly. The three prior
same-seat shapes were plateau-then-decline 200-233 s (wave29), creep 142-144 s
(wave36), head-drop-then-flat 149-155 s (wave174), and declining-wide 190-224 s
(wave186); wave204 is a fifth shape at a lower band (162-198 s), so no shape
transfers — re-measure per wave.

**F4 — Squash equivalence is verified in-clone, not assumed from the note text.**
The audited sha 5f65f5e79571b4abf52b44aecfe78d04a0925090 is in this clone (E6/E8):
its subject names the audited row, its parent is the neighbouring wave-1 landing
1fabdee (git27 SL-PLAN round 37) and its child is the next landing 5fd686b (git45,
16:40:11Z), it is an ancestor of HEAD 3f18a1a, and its tree version of the landed
path is byte-identical to HEAD's (empty diff). The landed payload is one file, 446
insertions — the wave186 study, nothing else. (Verified for this seat only; the 20
sibling shas were verified to exist with matching subjects/committer times in the
tables, but their trees were not diffed here.) The parent being a plan row, not a
study, is itself the heterogeneity F1 names made concrete in the parent chain.

**F5 — The audited row is a study of a study; identity is by row id, and the
payload's own clocks are not reused as this landing's clocks.** The payload
`git25-wave186-landing-1212.md` already carries a STUDY note and a READY-note draft
for row t_261212134756c3c597 (E4), and it cites its own prior-cycle git state
(a963a12, HEAD a578f34) — all agent-written text, not hub timestamps for this
landing. This file therefore cites the payload only for (a) the identity join in
F1, (b) the prior-wave offset reading in F3, and (c) the blob/ancestor check in F4.
It never treats the payload's embedded 13:4x numbers as events of *this* landing.
a963a12 (the wave174 payload) is still present in the clone (`git cat-file` returns
a commit) but is one row further back and is not this landing.

**F6 — READY->LANDED is refused as a point; the clock-safe bound is [0 s, 10514
s], and the 183 s commit->note gap must not be used as a lower bound.** The hub
READY clock for this row is n/p (E5), as are its SEEN/BURST clocks (E2/E3) — the
clone contains only the agent-written READY draft inside the landed file (E4), and
`board.db` is empty (0 rows), so no hub export exists here. By code order
(`burst/supervisor.py:530-538`: pytest -> rev-parse HEAD -> push -> SEEN -> READY,
READY only after green and pushed) the READY hub clock lies in (filed 13:47:56Z,
LANDED-note 16:43:10Z], so READY->LANDED lies in [0 s, 10514 s] from G+B clocks
alone. The 183 s commit->note lag is a G-to-B offset and cannot bound a hub-to-hub
leg; using it as a lower bound is the frame conflation the wave186 file warned
against. git7 wave196/197 show the READY leg is real (434 s, 200 s) even when its
clock is n/p in a clone — an n/p bound is check hygiene, not a zero leg.

**F7 — First-try: no FIX evidence in either source, stated at that strength.** (a)
The brief names no FIX leg for this row; its blocked/HELP lists (HELP-blocked 7 and
HELP7-released 7 todo unclaimed) do not name git25's seat. (b) In-clone, exactly
one commit names t_261212134756c3c597 (`git log --all --grep`, count 1, E8) — no
second READY-shaped commit supersedes a first. Together: first-try landing of this
row in this wave, on the evidence available. The hub FIX-note stream itself is n/p,
so "no FIX was ever posted" is a stronger claim than this file makes. The payload
is a study, not a code change, so a FIX round would have been visible as a second
commit naming the row — none exists (E8).

**F8 — The leader probe at 16:57:51Z reads OPEN=0 for each of the ten seats, but
two of those seats (git32, git43) flip their hub LANDED notes *after* the probe.**
The wave-2 commits for git32 (16:55:19Z) and git43 (16:56:09Z) precede the probe,
but their LANDED notes (16:58:37Z, 16:59:04Z) post ~1 m46 s and ~1 m13 s *after*
16:57:51Z. So "OPEN=0 each at 16:57:51Z" reads a queue/board state that precedes
those two flips on the note clock — the claim is internally consistent only if
"open" is evaluated on the lander's internal queue rather than the hub note. This
is a B-cell clock-definition caveat, stated not resolved: the probe can certify
wave-1 zeroing (its notes are all before 16:57:51Z) but cannot certify wave-2
zeroing on the hub-note clock without an assumption about which clock OPEN counts.
No number here is invented to close the gap.

## Ranked landing-audit rules (scored; winner first)

Weights: comparability (compares like with like) 0.40, cost/risk 0.30,
measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Join a landing audit on the row id, never on the wave label, fill number or clock proximity: publish the row id from the brief and the row id in the commit subject side by side before any census (here the brief says cycle204/fill10/wave204 while the 21 subjects span 7 target waves + 3 SL-PLAN rows + 7 fill labels; only the row id pairs every row) | 5 | 5 | 5 | **5.00** |
| 2 | Publish the lag per wave as an allocated-span difference plus per-gap sign, not a single median: state head/tail lag, that drop = G span - B span, and where a brief publishes only a subset of B clocks (wave 1: 8 of 9); name the unallocated rows inside wide gaps rather than interpolate (here wave1 186->162 s monotone drop 24 s = 47-23; wave2 198->175 s drop 23 s = 50-27, block head/tail n/p so no block median) | 5 | 5 | 4 | **4.70** |
| 3 | State wave position on both clocks with both denominators before any latency sentence, and say which wave a seat is in: G position over all in-clone rows, B position over allocated rows only (here 3rd/9 G at 11 s/47 s = 23.4%; 3rd/8 B at 8 s/23 s = 34.8%, wave 1; no wave-2 row for this seat). Numerators agree, denominators disagree because an unallocated G-only commit (git8) sits after this seat on G | 5 | 4 | 4 | **4.40** |
| 4 | Verify squash equivalence in-clone before citing a LANDED sha: ancestor-of-HEAD, subject carries the row id, parent/child are the wave neighbours, tree diff empty for the landed path (here all pass for 5f65f5e, E6/E8; the parent is a plan row, tested not assumed). A sha prefix in note text is a claim, not a check | 4 | 5 | 4 | **4.30** |
| 5 | Refuse READY->LANDED as a point and bound it clock-safely: carry n/p, use [0 s, filed->LANDED-note], never tighten with the commit->note lag (F6: here [0, 10514] s). Treat n/p as check hygiene (git7 wave196/197), not evidence the leg is zero | 5 | 4 | 3 | **4.00** |
| 6 | Claim first-try only as searched negative evidence, both sources named: brief blocked/HELP list exclusion + in-clone `git log --grep` count for the row (here excluded from HELP lists; count 1). "Landed, therefore first-try" is circular | 4 | 4 | 3 | **3.70** |
| 7 (REJECTED) | Rank seats by their commit->LANDED-note lag: git32 (198 s) would rank "slowest" and git46 (162 s) "fastest" — ranking the commit-clock lead over the note clock, not seats. Within a single pass the head has the largest lag and the tail the smallest by construction; the spread is wave structure, end to end (rule 2's object, not rule 7's) | 1 | 5 | 1 | **2.20** |

Winner: rule 1 — a wrong join invalidates every number below it, and this block is
the first in-tree wave whose 21 subjects match none of the brief's own labels
(cycle204/fill10/wave204) and span 7 target waves plus 3 plan rows; the audited
sha's parent is even a plan row. Rule 2 keeps two passes honest and forbids a lone
median; rule 3 keeps position honest across denominators and waves; rule 4 proves
the sha; rule 5 keeps the unpublished READY leg unpublished; rule 6 states
first-try at its true strength. Rule 7 is rejected outright: the wave-2 "slowest"
seat (git32) is slow only because it is the first allocated flip of a wide commit
pass, not because its seat worked slower.

First executable step (rules 1+2, as its own builder row, no code in this study
row): a two-wave landing-offset readout that, for a named done_at window, joins
brief allocations to in-clone commits **by row id**, then prints per wave: row id,
position on both clocks with both denominators, head/tail allocated lag, the
G-span minus B-span difference, the per-gap sign, and every unallocated in-clone
row it had to step over (here git8 in wave 1; git11/git15/git19/git21/git6/git1/
git16/git20/git22/git9 in wave 2) — stamping n/p on any unpublished hub clock and
refusing a median when a wave has <3 allocated points (wave 2 here). Red first: a
fixture whose commit subjects carry 7 different target waves plus plan rows must
still join by row id, and a fixture whose note pass is uniformly narrower than its
commit pass must show a monotone lag decline with the exact span difference while a
median-only readout hides both the 24 s decline and the git8 gap; then green when
the readout reproduces this file's two tables (wave 1: 9 rows, 8 lags 162-186 s,
git25 3rd/9-G and 3rd/8-B at 183 s; wave 2: 12 rows, 2 lags 198/175 s). Check:
`python3 -m pytest -q` green on the readout's own tests.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven math flagged in prose and excluded from the
count. Reference date: the `Study date:` line above (2026-12-12).

- S1 (tool): this row's brief allocation, sibling allocations, both done_at
  windows, leader-probe freeze, HELP lists, scoped-landed count — 2026-12-12 —
  row t_2612121700482cb4f1 brief (hub), quoted in E1-E10 and the wave tables
- S2 (tool): git show/log committer times, subjects, parents, stats and tree diffs
  for the 21 wave shas, incl. 5f65f5e and a963a12 — 2026-12-12 (commits) / read
  2026-12-12 — `git log`/`git show`/`git diff`/`git cat-file` in this repo at HEAD
  3f18a1a
- S3 (tool): supervisor commit->pytest->push->SEEN->READY order, READY only after
  green + push — 2026-12-12 (code read) — `burst/supervisor.py:530-538` (this repo)
- S4 (tool): note-kind recognition (READY/LANDED/SEEN/FIX) and branch/sha parse for
  READY/LANDED — 2026-12-12 (code read) — `superleader/ready_note.py:84-105,107`
- S5 (tool): dated-source freshness classes and thresholds — 2026-12-12 (code read)
  — `tools/study_freshness_check.py:1-11` (this repo)
- S6 (method): predecessor same-seat landing study (audited payload), G/B/D clocks
  and declining-wide offset reading — 2026-12-12 — `studies/git25-wave186-landing-1212.md`
  (this repo, landed as 5f65f5e)
- S7 (method): wave174 landing study, head-drop-then-flat reading — 2026-12-12 —
  `studies/git25-wave174-landing-1212.md` (this repo)
- S8 (method): wave29 landing study, plateau-then-decline reading and clock-safe
  READY bound — 2026-12-12 — `studies/git25-wave29-landing-1212.md` (this repo)
- S9 (method): wave36 first-flip study, wave-label-vs-row-id lesson — 2026-12-12 —
  `studies/git25-wave36-firstflip-1212.md` (this repo)
- S10 (method): READY-to-LANDED latency study, wave compression and interval-bounds
  discipline — 2026-12-10 — `studies/ready-to-landed-latency-1210.md` (this repo)
- S11 (method): git7 wave196 study, 434 s READY->LANDED with note-flush leg — 2026-12-12
  — `studies/git7-wave196-landing-1212.md` (this repo)
- S12 (method): git7 wave197 study, 200 s READY->LANDED on a pruned READY object —
  2026-12-12 — `studies/git7-wave197-landing-1212.md` (this repo)
- S13 (method): filing-to-claim latency study, leg split and censoring discipline —
  2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo)

Dated sources inside their class: S1-S13 = 13. Interval, ordering, span and median
arithmetic over the dated G+B clocks above is proven math, flagged here and excluded
from that count.

## Risks / what would refute this study

- If a hub export publishes this row's SEEN/READY note timestamps or the LANDED note
  sha, F6's refusal should be replaced with the measured READY->LANDED leg; F1-F5 and
  F7 do not depend on it (F7(a) would only strengthen). `board.db` currently holds 0
  rows; any note store outside the clone would supersede the n/p cells.
- If the lander's push log shows the 21 commits were pushed at their committer times
  and the board flips ticked at a fixed cadence, F3's declining-wide structure gains
  its mechanism (commit pass wider than flip pass per row); if instead the hub clock
  is shown skewed, the mechanism is skew. Either refutes any per-seat reading of the
  lag (rule 7 stays rejected); neither changes the ranges, orders or positions.
- If committer timestamps are shown to be preserved original branch-commit times
  (replayed with dates intact), then the linear parent chain (E6) — not the times —
  is the lander evidence, and the filed->commit leg (10331 s) must be recomputed
  against the agent-branch commits, which are not in this clone. F4 (tree/ancestor)
  is unaffected.
- If the 11 unallocated rows' hub LANDED clocks are published, wave 1's B
  denominator becomes 9 (git8 gains a note) and wave 2's becomes 12; the wave-2
  block-edge drop would then be defined (currently refused because its G head/tail
  are n/p). F2's git25 position would not move on wave 1 (git8 sits after it), and
  wave-1 lag structure is stated on the allocated 8 and would extend, not collapse.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a later
  freeze supersedes the B cells, and every D value here is recomputed, not patched.
  The post-wave sibling wave204 studies (e.g. git27-wave204, landed 18:27Z from row
  t_261212170050cd2663) are later rows, not part of this block.
- F8's probe caveat: if "OPEN" is shown to be evaluated on the hub note clock, then
  the 16:57:51Z OPEN=0-each claim is false for git32/git43 at that instant and the
  correct statement is "wave-1 zeroed at probe, wave-2 flips post-probe"; if on the
  lander's internal queue, the claim holds as written. This file asserts neither
  reading; it flags the boundary.
- The audited row's payload is a study, not a code change: if a later audit finds a
  FIX round for this row, it would appear as a second commit naming
  t_261212134756c3c597 — E8's count of 1 would be refuted and F7 would weaken.

## CHECK output (measured 2026-12-12; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git25-wave204-landing-1212.md` -> 44 (>=5 satisfied by the evidence
  table, both wave tables, freeze clocks and sources S1-S13 above).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git25-wave204-landing-1212.md` -> exit 0; dated=16 sources, oldest
  2026-12-10, all within 60 days of the 2026-12-12 reference date.
- Derived-number audit (stdlib recomputation 2026-12-12): audited-row lag 183 s,
  filed->commit 10331 s, filed->LANDED 10514 s; wave1 allocated lags
  [186,183,183,182,175,174,172,162] range 162-186 s median 178.5 s drop 24 s = G
  span 47 s - B span 23 s, monotone; wave2 pair 198/175 s drop 23 s = 50-27; git25
  3rd/9 G at 23.4%, 3rd/8 B at 34.8% — all match the tables above.
- Full suite: see checker-reported `python3 -m pytest -q` pass count on the RESULT
  line.

## READY note (for row t_2612121700482cb4f1)

`READY burst/t_2612121700482cb4f1 <sha>` — this row adds only
`studies/git25-wave204-landing-1212.md`. Landing audit (2026-12-12, two-wave fill10
block): git25's audited row t_261212134756c3c597 verified in-clone as 5f65f5e
(ancestor of HEAD 3f18a1a, subject carries the row, tree-equal, 1 file/446
insertions, parent 1fabdee a git27 SL-PLAN row, child 5fd686b); 3rd of 9 landings
on the commit clock (16:40:07Z G) and 3rd of 8 on the allocated-note clock
(16:43:10Z B), wave 1 of two; the 183 s commit->note lag sits inside a monotone
declining-wide structure (wave1 range 162-186 s, drop 24 s = G span 47 s - B span
23 s; wave2 the two allocated points 198->175 s, drop 23 s) — wave structure, not a
seat latency; the row-id join is decisive (21 subjects span 7 target waves + 3
SL-PLAN rows + 7 fills, brief labels match none); READY clock unpublished, latency
refused ([0 s, 10514 s]); first-try on searched negative evidence (HELP lists
exclude this seat; 1 commit names it). CHECK outputs in the section above.

## FILES

studies/git25-wave204-landing-1212.md (new — this row's only changed file)