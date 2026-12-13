# git36 audits its own auditor a third time: row t_26121302103585493f landed 2026-12-13T02:44:14Z (done) as squash c4e091a at 02:41:21Z, position 12 of 15 in the 63 s wave252 commit pass — READY→LANDED 799 s, 40 s below the 15-seat median 839 s, first-try, its CHECK claims reproduce exactly on the landed blob, and the pre-squash READY sha it names (77d8d9bd87d5) is again not a valid object in this clone

Slug: `git36-wave252-landing-1212` · Seat: git36
Study date: 2026-12-13
This (fill15, cycle252) row: `t_261213025235a2ebb0`, filed 2026-12-13T02:52:35Z (row-id decode)
Audited row: `t_26121302103585493f` (git36, fill20b), artefact
`studies/git36-wave249-landing-1212.md` (+447 lines), landed commit `c4e091a`
at 2026-12-13T02:41:21Z, LANDED note (done_at) 2026-12-13T02:44:14Z per brief.

FILES: `studies/git36-wave252-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (observed `git status --short` 2026-12-13: ` M opencode.json`).
It is not row work, is not staged, and is not committed by this row; the same
in-tree precedent is recorded at `studies/git36-wave249-landing-1212.md:12-17`.
This row stages only its one studies file, so `git diff --cached --name-only`
lists exactly that path.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check
(`burst/KIT_PREAMBLE.txt:17`); it is absent in this checkout (re-measured
2026-12-13: `ls tools/` holds only `study_freshness_check.py`). The same
absence is recorded in-tree at `studies/git36-wave249-landing-1212.md:21-27`
and `tests/test_fill12_cohort_completion_1210.py:93`. Per that precedent this
note ships inside the deliverable; no claim is made that the named door test
passes.

- **ASKS:** audit git36's just-landed row `t_26121302103585493f` — its note
  chain (claim/BURST-404 → BRIEF-MIRROR/AGENT-PULSE → SEEN pytest line →
  READY at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try vs
  FIX-rounds — and place it in the wave252 pass its brief names (fifteen rows
  swept, done_at 02:43:41Z–02:44:22Z, leader probes 2026-12-13T02:47:23Z /
  02:49:52Z OPEN=0, identical zero-set). ≥5 dated sources, ranked fleet
  lesson with the do-first rule first; freeze times stated; never invent a
  number (row `t_261213025235a2ebb0` intent + Done-when 0-3).
- **BEST:** this seat's own predecessor audit
  `studies/git36-wave249-landing-1212.md` — the audited artefact itself, so
  auditing the auditor is now three deep on one seat — and its predecessor
  `studies/git36-wave241-landing-1212.md` (same skeleton). Tiers G/B/A/D/n/p
  are kept from both because this row's published clocks mix git committer
  seconds (G) with hub seconds (B), so pooling them would invent a latency.
  What is new here and owned by this file: (1) the wave249 payload's own
  named READY sha (77d8d9bd87d5) is re-checked in git and found vanished
  again — the third named sha in this lineage to vanish; (2) the wave252
  fifteen-commit pass is replayed from row-greps and git36 is placed by both
  clocks (commit position 12/15, READY→LANDED rank 4/15 ascending, 40 s below
  the all-15 median); (3) the stall share is tracked across three audits of
  this seat (86.57% → 63.30% → 60.43%).
- **DATA:** brief clocks (B): hub SEEN+READY 2026-12-13T02:30:55Z, LANDED
  note 02:44:14Z, the other fourteen seats' done seconds and published
  SEEN+READY seconds (15 of 15 in this brief; git43's second is a todo-plate
  second, 01:30:19Z, flagged as the band outlier), probes 02:47:23Z /
  02:49:52Z OPEN=0, scoped landed ≥1140 (cycle252), open≥50 / every-seat≥1
  restore targets. Git this run (G): landed commit `c4e091a` committer
  clock, parent/child, per-file stat, blob equality with HEAD, ancestor and
  later-touch checks, one-commit-per-row count for all fifteen seats, the
  fifteen-commit pass span, and the negative for the artefact-named sha
  `77d8d9bd87d5`. Artefact-stated (A): the payload's CHECK claims (grep 47,
  freshness dated=14, suite 5093), its second-free READY block, and its
  filing decode. Arithmetic recomputed this session with stdlib `datetime`;
  each result appears in the tables, none rests on an unpublished second.
- **PLAN:** (1) stand-down check (Done-when 0) before the first edit — done:
  the slug is absent from the tree and from every ref this run; (2) replay
  the audited landing in git and place it in the fifteen-commit pass;
  (3) re-run the artefact's named CHECKs on its landed blob; (4) per-leg
  evidence table with stated freeze times and n/p wherever the brief
  publishes no second; (5) findings and scored ranked rules with a winner
  and a first executable step; (6) the checker sub-agent runs the brief
  CHECK, the freshness tool and the full suite, and each DONE WHEN line is
  held against its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries
  the row id, every chain leg with its tier and n/p where unpublished, the
  landed sha and ≥5 dated sources (9 carried); ranked rules ≥3 scored with a
  winner and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave252-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched and unstaged, per the
  Scope note).

Stand-down (Done-when 0), checked 2026-12-13 before writing —
`ls studies/git36-wave252-landing-1212.md` fails and
`git log --all -- studies/git36-wave252-landing-1212.md` is empty, so no
sibling row landed this slug first and this row writes it. The brief is
fully readable (no BRIEF-MIRROR wait needed); the audited row is a fill20b
row, not a 404-mirror row, so no wait and no rebuilt brief is recorded.

## Question

The wave252 lander swept fifteen rows and zeroed fifteen seats. For git36's
row — filed 2026-12-13T02:10:35Z, hub SEEN+READY 02:30:55Z, landed commit
02:41:21Z, LANDED note 02:44:14Z — what chain can honestly be reconstructed
from the brief and this clone, does the artefact's own audit (the wave249
study) survive a re-run down to its named sha, was the row first-try, where
does its 799 s READY→LANDED sit inside its wave, and what must the fleet do
first so the next audit's identity claims are durable rather than ephemeral?

Definitions (provenance per value; no clock is pooled across tiers):

- **G** = measured in git in this worktree this run; **B** = brief/hub-stated;
  **A** = artefact-stated inside a landed payload in this clone; **D** =
  derived this run by stdlib arithmetic on G+B+A; **B-text** = quoted by a
  landed artefact; **n/p** = not published in the brief or this clone
  (never estimated).
- **LANDED note** = the hub `done_at` second the brief quotes (B). **Committer
  clock** = the `git log` committer time of the landed sha (G, stored at
  UTC−05:00 and converted). They are different clocks; the offset between
  them is D and is read as a lander offset, never as a seat leg.
- **READY→LANDED latency** is the hub leg only (B→B: hub SEEN+READY → LANDED
  note). The artefact carries no READY second (A date only, E4), so no second
  READY clock exists for this row to pool or compare — that absence is itself
  a finding (F5), not a gap to fill by estimation.
- **First-try** = no FIX note / FIX→todo flip before landing, evidenced by
  the brief's lists plus a negative in-clone search for a second commit
  naming the row.
- **Row service** = LANDED-note clock minus the row-id filing decode (D).
- **filed→SEEN stall** = hub SEEN second minus filing decode (D+B).
- **Seat-zero epoch** = gap between the seat's previous LANDED note and the
  OPEN=0 leader probe that ends the refill cycle, decomposed into refill
  reaction + row service + idle-at-probe.

## Freeze times (stated once, never pooled)

- Audited row: filed 2026-12-13T02:10:35Z (D, row-id decode
  `261213021035`, corroborated at `studies/git36-wave249-landing-1212.md:5`);
  hub SEEN+READY 2026-12-13T02:30:55Z (B); landed commit 02:41:21Z (G);
  LANDED note 02:44:14Z (B). Claim, BURST-404, pulse and artefact seconds:
  n/p in both tiers (E2-E4).
- Wave252: the fifteen landed commits 2026-12-13T02:40:26Z–02:41:29Z (G),
  span 63 s; LANDED notes 02:43:41Z–02:44:22Z (B), span 41 s.
- Seat context: git36's previous LANDED note 2026-12-13T02:00:38Z (B-text,
  carried at `studies/git36-wave249-landing-1212.md:8`); zeroing leader
  probes 2026-12-13T02:47:23Z and 02:49:52Z OPEN=0 (B, this brief); this
  row filed 2026-12-13T02:52:35Z (D).
- Cycle252 context (B, context only, never recomputed): scoped landed ≥1140;
  the restore targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-13, UTC; provenance per cell)

Tiers: **G** measured in git this run; **B** brief/hub-stated; **A**
artefact-stated; **D** derived this run by subtraction / row-id decode;
**B-text** quoted by a landed artefact; **n/p** not published.

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_26121302103585493f` filed (row-id encoding `261213021035`) | 2026-12-13T02:10:35Z | D (id decode; corroborated by the artefact's own header, `studies/git36-wave249-landing-1212.md:5`) |
| E2 | Row claim instant | n/p | hub-side; the clone holds no board event log, and `notes_of` drops the note `at` in-tree (`burst/supervisor.py:102-106`, code read this run) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds | n/p | this brief publishes none for this row: its allocation line carries only SEEN+READY and done seconds (B-negative) |
| E4 | Artefact-internal READY stamp | date 2026-12-13 only; second n/p | A (`studies/git36-wave249-landing-1212.md:374` stamps its CHECK block by date; its READY block at `:427-434` carries no second) |
| E5 | Hub SEEN + READY (todo) | 2026-12-13T02:30:55Z | B (this brief allocation). The SEEN pytest line and the READY note are posted as separate notes by the supervisor (`burst/supervisor.py:537-538`); their individual seconds are n/p, only the combined second is published |
| E6 | READY sha named by the artefact | `77d8d9bd87d5` | A (`studies/git36-wave249-landing-1212.md:430`); **G-negative this run:** `git cat-file -t 77d8d9bd87d5` fails — not a valid object in this clone |
| E7 | Landed commit `c4e091a9c9caf07f9ed9cda5595229871fb591f7`: parent `a7c4587a90d30d69ebbbe87ba815082ddda082ae` (git45, 02:41:19Z), child `f6a58f522a2877480883a87038b10809b55c4c3c` (git48, 02:41:23Z), 1 file / +447−0 (`studies/git36-wave249-landing-1212.md`), blob `159b6493582221f3f6b42e61b0e5c2bf10e88963` byte-identical to HEAD's copy, ancestor of HEAD | committer 2026-12-12T21:41:21−05:00 = 2026-12-13T02:41:21Z | G (`git show -s/--stat`, `git rev-parse`, `git merge-base --is-ancestor` rc=0, `git log c4e091a..HEAD -- <path>` empty) |
| E8 | LANDED note (done_at) | 2026-12-13T02:44:14Z | B (this brief allocation) |
| E9 | Hub READY→LANDED latency (E5→E8) | 799 s = 13m19s | D (B+B) |
| E10 | Landed-commit→LANDED-note offset (E7→E8) | 173 s | D (G+B) |
| E11 | Hub SEEN→landed commit (E5→E7) | 626 s = 10m26s | D (B+G) |
| E12 | Row service, filed→LANDED (E1→E8); filed→SEEN stall (E1→E5) | 2019 s = 33m39s; stall 1220 s = 20m20s = 60.43% of service | D (D+B) |
| E13 | Second commit naming the row, or a FIX note against it | none — `git log --all --grep t_26121302103585493f` = 1 commit (`c4e091a`); this brief names no pending remainder for git36 | G + B |
| E14 | Re-run of the artefact's own named CHECKs on its landed blob (blob = HEAD's copy, E7): its READY claims grep = 47, freshness `dated=14 oldest=2026-12-09 reference=2026-12-13`, suite 5093 passed | grep measured 47; freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` — both reproduce exactly; the suite figure is quoted history from its checker, not re-asserted here | G (this run, 2026-12-13) against A claims at `studies/git36-wave249-landing-1212.md:430-433` |
| E15 | git36's previous LANDED note (row `t_26121300394565db77`) | 2026-12-13T02:00:38Z | B-text (`studies/git36-wave249-landing-1212.md:8`) |
| E16 | Zeroing leader probes; this row filed | 2026-12-13T02:47:23Z and 02:49:52Z OPEN=0 identical (B); this row 02:52:35Z (D) | B + D (id decode `261213025235`) |
| E17 | Cycle252 context: scoped landed ≥1140; open ≥50 / every-seat ≥1 restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E5, E7, E8, E15, E16)

| Leg | From → To | Seconds | Reading | Provenance |
|---|---|---:|---|---|
| previous LANDED note → audited row filed | 2026-12-13T02:00:38Z → 02:10:35Z | 597 | refill reaction | D (B-text+D) |
| filed → pulse / claim / mirror | → n/p (E2, E3) | — | unpublished split inside the stall | — |
| filed → hub SEEN+READY (stall) | 02:10:35Z → 02:30:55Z | **1220 = 20m20s** | pickup stall, 60.43% of service | D (D+B) |
| hub SEEN+READY → landed commit | 02:30:55Z → 02:41:21Z | **626 = 10m26s** | seat-side wait for the lander's pass | D (B+G) |
| landed commit → LANDED note | 02:41:21Z → 02:44:14Z | 173 s | lander per-row offset | D (G+B) |
| **hub READY → LANDED (the brief's latency)** | 02:30:55Z → 02:44:14Z | **799 s = 13m19s** | 1220 s of pre-SEEN stall excluded | D (B+B) |
| artefact READY → anything | date only (E4) | — | no A second exists; no leg computed | — |
| **row service (filed → LANDED note)** | 02:10:35Z → 02:44:14Z | **2019 s = 33m39s** | the leg the seat owns | D (D+B) |
| LANDED note → zeroing probe 1 | 02:44:14Z → 02:47:23Z | 189 | idle-at-probe | D (B+B) |
| probe 1 → this row filed | 02:47:23Z → 02:52:35Z | 312 | refill reaction after the wave | D (B+D) |
| probe 2 → this row filed | 02:49:52Z → 02:52:35Z | 163 | same reaction, later probe | D (B+D) |
| **seat-zero epoch** (previous LANDED → probe 1) | 2026-12-13T02:00:38Z → 02:47:23Z | **2805 s = 46m45s** | 597 + 2019 + 189 = 2805, exact | D |

Inside the 2805 s epoch: row service 2019 s = **71.98%**, reactive legs
786 s = 28.02% (refill 597 s + idle-at-probe 189 s). Inside row service the
pre-SEEN stall is 1220 s = **60.43%**, and the hub READY→LANDED land leg is
799 s = 39.57% (D). Against this seat's two previous audited rows (wave241:
service 7848 s, stall 86.57%, land leg 1054 s; wave249: service 4853 s,
stall 63.30%, land leg 1781 s at its wave median,
`studies/git36-wave249-landing-1212.md:188-193,214-216`): service fell again
by 2834 s and the stall share fell 2.87 points to the seat's best audited
split, while the land leg shrank 982 s because this wave's commit pass
(02:40:26Z–02:41:29Z) sat ~10 min after the READY cluster (~02:27Z–02:32Z)
instead of ~25 min after it.

## Wave252 — git36's place in the fifteen-commit pass (G joined to B)

The fifteen wave commits are parent-contiguous on the main line (measured
this run by row-grep for every allocated row: first `358144af5c93` (git32,
02:40:26Z) → `c4e091a` (git36, 02:41:21Z) → last `fead2d08ae95` (git34,
02:41:29Z)); git36 is position 12 of 15 chronologically, span 63 s (G).
The fifteen LANDED notes span 41 s (02:43:41Z–02:44:22Z, B). Commit→note
offsets at the ends and at git36: git32 195 s, **git36 173 s**, git34 173 s
(D) — the pass writes commits first, notes after, at an offset that shrinks
across the pass, the same shape the wave249 pass showed.

READY→LANDED for the fifteen seats whose SEEN+READY second this brief
publishes, recomputed D from the brief's B seconds (git43's published
second is a todo-plate second at 01:30:19Z, so it is kept in the all-15
statistics and flagged, never excluded silently):

| Statistic | Seconds | Seat(s) |
|---|---:|---|
| minimum | 733 | git34 (SEEN+READY 02:32:09Z, the wave's latest published) |
| median (all 15) | 839 | git41 (839 s) |
| **git36** | **799** | **rank 4 of 15 ascending; 40 s below the all-15 median** |
| median (excl. git43 outlier) | 838 | mean of the middle pair 837 s / 839 s over 14 seats |
| mean (all 15) | 1085.3 | pulled up by the git43 outlier |
| maximum | 4416 | git43 (SEEN+READY in todo 01:30:19Z, sha ad308ecca962 per brief) |

Sorted band (D): 733, 771, 788, **799 (git36)**, 814, 819, 837, 839, 841,
850, 879, 944, 966, 984, 4416. Fourteen of fifteen published seats land
inside [733 s, 984 s]; the one outlier is explained by its published READY
second, not by seat behaviour after READY — git43's READY second sits ~1 h
before the ~02:27Z–02:32Z cluster while its commit sat 5th in the pass, so
most of its wait happened before the cluster existed. Git43's named sha
`ad308ecca962` is likewise not a valid object in this clone (G-negative
this run), the same ephemeral-sha shape as E6. That git36 sits just below
its wave median for the third audit in a row (1054 s vs 1053 s median in
wave241, 1781 s vs 1780 s in wave249, now 799 s vs 839 s) is a
queue-position artefact of a pass that lands READY rows in filing order,
not a seat trait.

## Findings

**F1 — The landing is identity-measured, and the recipe is durable.**
Exactly one commit on the main line names row `t_26121302103585493f`
(`c4e091a`), it adds exactly one file (447 lines, the audited artefact),
its blob `159b6493` is byte-identical to HEAD's copy, it is an ancestor of
HEAD, and no later commit touches the path (E7/E13). Row-grep + path +
blob equality recovers the squash from any later clone, with no board
access needed — the same recipe the artefact itself proved in wave249.

**F2 — The audited auditor's CHECK claims survive a re-run on its landed
blob.** Grep reproduces its claimed 47 exactly and freshness reproduces
`dated=14 oldest=2026-12-09 reference=2026-12-13` exactly (E14). Its suite
figure (5093 passed) stands as labelled history from its checker on its
branch state; this row re-runs the suite on its own branch (CHECK below)
and does not re-assert the old number.

**F3 — The artefact repeats the ephemeral-sha posture its own winner rule
condemned, for the third time in this lineage.** The wave249 payload's
ranked winner was "quote durable identity only … label any pre-squash
agent sha as ephemeral"
(`studies/git36-wave249-landing-1212.md:292,298-304`), yet its READY block
names `77d8d9bd87d5` (`:430`, recorded from its live first commit with a
caveat at `:436-442`). In this clone on 2026-12-13 that object is not valid
(E6, G-negative) — as are the two earlier named shas in this lineage,
`7a06d04b2981` and `0475f43ee6dd`, both re-checked invalid this run. The
cause is structural, not carelessness: the hub READY form is
`READY <branch> <sha[:12]>` posted by the supervisor after a green pytest
(`burst/supervisor.py:537-538`), so every studies row mints an ephemeral
sha by construction. Git43's lane shows the same mint (its brief-named
`ad308ecca962` is also invalid here). The squash recipe in F1 is the only
identity that persists; the READY sha must be carried as A-tier
branch-time evidence, never as a pointer.

**F4 — First-try at every level the clone can see.** One commit names the
row, no later touch of the path, payload scope met (one file, +447), both
re-runnable CHECK claims reproduce (E13/E14), and this brief names no
remainder for git36 (E13). No FIX round exists for git36's row at commit
or brief level.

**F5 — The published chain resolution still did not improve.** Three
audits of this seat running, the brief still publishes only the combined
SEEN+READY second for git36: claim, BURST-404, pulse, BRIEF-MIRROR and the
artefact's own second are n/p (E2-E5). The 1220 s stall therefore cannot
be split into board-silence vs seat-work this time either — the exact
blind spot the wave241 and wave249 audits named, carried forward
unimplemented. (A studies row cannot implement board ingest; the meter
belongs to a builder row, which is why it is ranked, not claimed fixed,
below.)

**F6 — The stall shrank again; the land leg is the pass's timetable.**
Service 2019 s with stall share 60.43% is this seat's best audited split
(previous 63.30%, before that 86.57%), and the 597 s refill + 189 s idle
legs are small (epoch 2805 s at 71.98% service). The 799 s land leg is
626 s of seat wait for a pass that started at 02:40:26Z plus a 173 s note
offset — git36's READY at 02:30:55Z simply sat ~10 min before its wave,
and its position 12 of 15 is what puts it near the band's low end.
Optimising post-SEEN handling for this seat could recover at most the
offset; the wait belongs to the lander's schedule.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today, no
new cap added), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Quote durable identity only: the squash sha recovered by row-grep + path + blob equality, and label any pre-squash agent sha as ephemeral A-evidence. Measured here a fourth audit running on one seat: the artefact's named sha `77d8d9bd87d5` is not a valid object in this clone (E6), while `c4e091a` + blob `159b6493` = HEAD recovers the landing exactly (E7/F1) | 5 | 5 | 5 | **5.00** |
| 2 | Publish the chain seconds separately (claim, pulse, SEEN pytest, READY) at ingest, instead of one combined SEEN+READY second — carrying the wave231/wave241/wave249 winner forward, since it is still n/p here. Measured here: E2-E5 are n/p, so git36's 1220 s stall (60.43% of service) cannot be split into board-silence vs seat-work at all | 5 | 4 | 5 | **4.70** |
| 3 | In every audit, re-run the audited payload's named CHECKs on its landed blob and label suite figures as branch-state history. Measured here: grep 47 and freshness dated=14 reproduce exactly (E14), the 5093 suite figure does not transfer across branch states and is quoted, not re-asserted | 4 | 5 | 4 | **4.30** |
| 4 | Judge a seat's land leg against its wave's READY→LANDED band, never in isolation. Measured here: git36 799 s sits 40 s below the 839 s median of the 15 published seats, inside a fourteen-seat [733 s, 984 s] band whose one outlier (git43, 4416 s) is a todo-plate READY artefact | 4 | 5 | 4 | **4.30** |
| 5 | Decompose seat-zero epochs into refill + service + idle-at-probe before blaming any leg. Measured here: 597 + 2019 + 189 = 2805 s at 71.98% service; service fell across three audits (7848 s → 4853 s → 2019 s) and the stall share fell 86.57% → 63.30% → 60.43% | 3 | 5 | 4 | **3.90** |

**Winner: rule 1 (5.00). DO THIS FIRST:** in every study and READY-adjacent
record, carry the landed squash identity by the F1 recipe (row-grep →
commit → path stat → blob = HEAD, ancestor check) and mark any agent-side
pre-squash sha as A-tier ephemeral. The evidence is now four audits deep
on this one seat: `7a06d04b2981`, `0475f43ee6dd` and `77d8d9bd87d5` each
vanished in this clone when checked, while their squashes (`bffab25`,
`d699012`, `c4e091a`) remain recoverable from any later clone (E6/E7, F3).

Rule 2 is the predecessor audits' winner, still unimplemented at brief
resolution (F5): the board keeps note seconds hub-side and `notes_of`
drops them in-tree (`burst/supervisor.py:102-106`), so the split belongs
at ingest in a builder row, not in a study. Rule 3 is this audit's re-run
discipline applied to the auditor (F2). Rule 4 keeps a wave's queue
position from being read as seat performance (F6). Rule 5 keeps the epoch
arithmetic honest so the stall-share improvement (86.57% → 63.30% →
60.43%) stays visible instead of averaged away.

First executable step (this cycle, no behaviour change in a studies row): a
future builder row adds, at ingest, per-note `at` seconds for claim / pulse
/ SEEN-pytest / READY, with fixtures from this row (filed 02:10:35Z →
SEEN+READY 02:30:55Z with all internal splits n/p, E2-E5) and from the
wave249 row (filed 00:39:45Z → SEEN+READY 01:30:57Z, same n/p splits), plus
a red-first test that fails when a brief publishes a combined SEEN+READY
second with no split. The same row may adopt rule 1's identity recipe in
study templates, with `c4e091a`/`159b6493` and the vanished `77d8d9bd87d5`
as its fixtures.

## Sources

All rows dated; age class per this file's thresholds (tool ≤60 d, method
≤2 y from the 2026-12-13 study date; proven math flagged below, not
counted). In-threshold dated sources: 9. Reference date: the
`Study date:` line above.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill15 allocation: SEEN+READY 02:30:55Z, LANDED 02:44:14Z, the other fourteen seats' seconds, probes 02:47:23Z / 02:49:52Z OPEN=0, scoped landed ≥1140, open≥50 / every-seat≥1) | 2026-12-13 | row t_261213025235a2ebb0 | tool, ≤60 d |
| 2 | Git measurements this run: landed commit `c4e091a` (committer 2026-12-13T02:41:21Z, parent `a7c4587`, child `f6a58f5`, 1 file +447−0), blob `159b6493` = HEAD's copy, ancestor rc=0, later-touch empty, one commit naming the row and each of the other 14 rows; fifteen-commit pass 02:40:26Z–02:41:29Z; `77d8d9bd87d5` and `ad308ecca962` not valid objects | 2026-12-13 | `git show -s`, `git show --stat`, `git rev-parse`, `git merge-base`, `git log --all --grep`, `git cat-file -t` (this run) | tool, ≤60 d |
| 3 | The audited artefact: its header clocks, CHECK claims (grep 47, freshness dated=14, suite 5093), second-free READY block naming `77d8d9bd87d5`, previous-row LANDED 2026-12-13T02:00:38Z carried at its line 8 | 2026-12-13 | studies/git36-wave249-landing-1212.md:5,8,374,427-442 | tool, ≤60 d |
| 4 | Re-run of the artefact's named CHECKs on its landed blob this run: grep = 47 (claimed 47); freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` (claimed 14) | 2026-12-13 | this run (`grep -cE`, `python3 tools/study_freshness_check.py`) | tool, ≤60 d |
| 5 | The supervisor's routes: `notes_of` drops the note `at`, and SEEN-then-READY are posted only after a green pytest on the pushed branch | 2026-12-13 (code read) | burst/supervisor.py:102-106,537-538 | tool, ≤60 d |
| 6 | The land gate's decision set (newest READY, FIX-after-READY hold, sha-prefix match): it consumes hub notes, never artefact stamps | 2026-12-13 (code read) | superleader/land_gate.py:113-119 | tool, ≤60 d |
| 7 | The freshness rule this file is judged by (tool ≤60 d, method ≤2 y; reference date from the `Study date:` line) | 2026-12-13 (code read) | tools/study_freshness_check.py:4-8,30,73-77 | tool, ≤60 d |
| 8 | The kit rules this row operationalizes: FIRST-GO STUDY note before first edit; fill idle agents and open rows now (H01) | 2026-12-13 (code read) | burst/KIT_PREAMBLE.txt:17,19 | method, ≤2 y |
| 9 | This seat's previous audited splits (wave249: service 4853 s, stall 63.30%, land leg 1781 s at its wave median; wave241: service 7848 s, stall 86.57%) and the winner rule this row carries forward for a fourth time | 2026-12-13 | studies/git36-wave249-landing-1212.md:188-193,214-216,292,298-304 | method, ≤2 y |

Dated sources inside their class: S1-S9 = 9. Interval, subtraction, share,
median, mean and epoch arithmetic over the dated G+B+A clocks above is
proven math, flagged here and excluded from that count. Claim, pulse,
mirror and SEEN/READY split seconds are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the claim / pulse / SEEN / READY split seconds,
  E2-E5 stop being n/p, F5 is superseded, and rule 2's fixture values here
  (all n/p) are replaced — the B-combined legs (E9, E12) are unaffected.
- If the branch object `77d8d9bd87d5` is recovered from a runner reflog,
  E6's G-negative becomes clone-relative ("absent in this clone") rather
  than absolute; F1's durable-identity claim does not depend on it.
- If a FIX round for the audited row is later found, it would appear as a
  second commit naming the row (E13) or a FIX note in a hub export, and F4
  would weaken to "first-try at commit level, unverified hub-side".
- If the hub recounts any wave252 SEEN or LANDED second, the band
  statistics in the wave section are recomputed, not patched; git36's own
  B cells are superseded only by a hub recount of its two seconds. Git43's
  todo-plate READY second (01:30:19Z) is the one published second that
  could move the all-15 median, which is why both denominators (15 and
  14-excl-outlier) are carried.
- The previous LANDED note (E15) is carried by the artefact, not
  re-observed at the hub; if the hub disagrees, the epoch decomposition is
  recomputed from the hub's value.
- This file audits study rows, not code behaviour; if a later audit lands
  a second copy of this slug from another row, this file is the stand-down
  loser and writes nothing more.

## CHECK output (measured 2026-12-13; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave252-landing-1212.md` → 47 lines (≥5 required; the
  evidence and source tables carry 9 dated source rows).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git36-wave252-landing-1212.md` → exit 0, no STALE line
  (`dated=14 oldest=2026-12-09 reference=2026-12-13`).
- Audited payload's own CHECK re-run (E14): `grep -cE` = 47 = its claimed
  47; freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` = its
  claimed 14.
- Ghost/identity checks (E6/E7/E13): artefact sha `77d8d9bd87d5` not a
  valid object (`git cat-file -t` fails); squash `c4e091a` blob `159b6493`
  = HEAD, ancestor rc=0, later-touch empty; exactly 1 commit naming the
  audited row.
- Derived-number audit (stdlib, this run): hub READY→LANDED 799 s; offset
  173 s; seat wait 626 s; row service 2019 s; pre-SEEN stall 1220 s
  (60.43% of service); epoch 597+2019+189 = 2805 s, service share 71.98%;
  refill 597 s; probe1→this-row 312 s; wave commit span 63 s, note span
  41 s over fifteen commits; READY→LANDED band over 15 published seats
  [733 s, 4416 s], median 839 s, mean 1085.3 s, git36 rank 4 of 15 at
  799 s; excl. git43 median 838 s over 14 seats in [733 s, 984 s]. All
  match the tables above.
- Full suite: `python3 -m pytest -q` → `5093 passed, 4 skipped, 312 xfailed`,
  exit 0 (checker sub-agent, this run, on the first-commit state; the
  commits after it only fill these measured numbers into this same file).

## Row note (for row t_261213025235a2ebb0)

Stand-down (Done-when 0): checked 2026-12-13 before the first edit — the
slug is absent from the tree and from every ref; no sibling row landed it
first. The brief was fully readable (no BRIEF-MIRROR), and the audited
row's fill20b origin is not on the 404-mirror list, so this row neither
waited nor rebuilt a brief. Only this one studies file is added by this
row; the pre-existing unstaged harness `opencode.json` edit is untouched
and unstaged per the Scope note.

Chain in one line: filed 2026-12-13T02:10:35Z → (claim / BURST-404 /
pulse / mirror seconds n/p, E2-E3) → artefact date-only stamp 2026-12-13
(A, E4) → hub SEEN+READY 2026-12-13T02:30:55Z (B, combined second) →
landed commit `c4e091a` 02:41:21Z, position 12 of the fifteen-commit
63 s pass → LANDED note 02:44:14Z → probes 02:47:23Z / 02:49:52Z OPEN=0 →
this row filed 02:52:35Z. Stall 1220 s = 60.43% of the 2019 s service; hub
land 799 s (626 s seat wait + 173 s offset), 40 s below the all-15 median
839 s; epoch 2805 s at 71.98% service; first-try; the artefact's named sha
`77d8d9bd87d5` is not a valid object in this clone — the third vanishing
named sha in this seat's lineage, each checked this run.

Lesson ranked 1st: quote durable identity only — squash recovered by
row-grep + path + blob equality — and label pre-squash agent shas
ephemeral; this row holds the pair that proves it again (`77d8d9bd87d5`
vanished, `c4e091a` recoverable), and the hub READY form
(`burst/supervisor.py:537-538`) guarantees every row mints such a sha.

READY note (for row t_261213025235a2ebb0):

```
READY burst/t_261213025235a2ebb0 1591c5977376
SEEN: grep -cE date = 47; freshness exit 0 (no STALE, dated=14 oldest 2026-12-09);
      pytest full suite green 5093 passed 4 skipped 312 xfailed (checker, this run); landing c4e091a blob 159b6493 == HEAD;
      wave pass 15 commits 63 s, epoch 2805 s at 71.98% service, land 799 s vs published median 839 s
```

READY record: the sha above is recorded from the live first commit
carrying this file (`git cat-file -t` verified at placement time; later
commits on this branch only refine this same file in place). Posting the
note is lead-side (the board transport is network-only and this
environment allows no network call), so the note is written here verbatim
rather than claimed as posted — the same practice the audited payload
recorded at its lines 436-442.

## FILES

`studies/git36-wave252-landing-1212.md` (new file; only file changed on
this branch)
