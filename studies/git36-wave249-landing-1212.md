# git36 audits its own auditor again: row t_26121300394565db77 landed 2026-12-13T02:00:38Z (done) as squash d699012 at 01:56:49Z, position 10 of 20 in the 143 s wave249 commit pass — READY→LANDED 1781 s, 1 s above the 17-seat published median, first-try, its CHECK claims reproduce exactly on the landed blob, and the pre-squash READY sha it names (0475f43ee6dd) is again not a valid object in this clone

Slug: `git36-wave249-landing-1212` · Seat: git36
Study date: 2026-12-13
This (fill20b, cycle249) row: `t_26121302103585493f`, filed 2026-12-13T02:10:35Z (row-id decode)
Audited row: `t_26121300394565db77` (git36, fill20), artefact
`studies/git36-wave241-landing-1212.md` (+428 lines), landed commit `d699012`
at 2026-12-13T01:56:49Z, LANDED note (done_at) 2026-12-13T02:00:38Z per brief.

FILES: `studies/git36-wave249-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (observed `git status --short` 2026-12-13: ` M opencode.json`).
It is not row work, is not staged, and is not committed by this row; the same
in-tree precedent is recorded at `studies/git36-wave241-landing-1212.md:12-16`.
This row stages only its one studies file, so `git diff --cached --name-only`
lists exactly that path.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check
(`burst/KIT_PREAMBLE.txt:17`); it is absent in this checkout (re-measured
2026-12-13: `ls tools/` holds only `study_freshness_check.py`). The same
absence is recorded in-tree at `studies/git36-wave241-landing-1212.md:20-25`
and `tests/test_fill12_cohort_completion_1210.py:93`. Per that precedent this
note ships inside the deliverable; no claim is made that the named door test
passes.

- **ASKS:** audit git36's just-landed row `t_26121300394565db77` — its note
  chain (claim/BURST-404 → BRIEF-MIRROR/AGENT-PULSE → SEEN pytest line →
  READY at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try vs
  FIX-rounds — and place it in the wave249 pass its brief names (twenty rows
  swept, done_at 02:00:00Z–02:01:02Z, leader probes 2026-12-13T02:04:48Z /
  02:07:27Z OPEN=0). ≥5 dated sources, ranked fleet lesson with the do-first
  rule first; freeze times stated; never invent a number (row
  `t_26121302103585493f` intent + Done-when 0-3).
- **BEST:** this seat's own predecessor audit
  `studies/git36-wave241-landing-1212.md` — the audited artefact itself, so
  auditing the auditor is now a two-deep chain on one seat — and the wave247
  variant `studies/git35-wave247-landing-1212.md` (same skeleton, compact
  form). Tiers G/B/A/D/n/p are kept from both because this row's published
  clocks mix git committer seconds (G) with hub seconds (B), so pooling them
  would invent a latency. What is new here and owned by this file: (1) the
  wave241 payload's own named READY sha (0475f43ee6dd) is re-checked in git
  and found vanished again, closing the loop on its own winner rule;
  (2) the wave249 twenty-commit pass is replayed from row-greps and git36 is
  placed by both clocks (commit position 10/20, READY→done rank 10/17
  published); (3) the stall share is compared against the predecessor's
  audited row (63.3% here vs 86.57% there).
- **DATA:** brief clocks (B): hub SEEN+READY 2026-12-13T01:30:57Z, LANDED
  note 02:00:38Z, the other nineteen seats' done seconds and published
  SEEN+READY seconds (17 of 20; git3/git6/git7 READY seconds n/p), probes
  02:04:48Z / 02:07:27Z OPEN=0, scoped landed ≥1098 (cycle249), git5 READY1
  pending as the sole named remainder, open≥50 / every-seat≥1 restore
  targets. Git this run (G): landed commit `d699012` committer clock,
  parent/child, per-file stat, blob equality with HEAD, ancestor and
  later-touch checks, one-commit-per-row count for all twenty seats, the
  twenty-commit pass span, and the negative for the artefact-named sha
  `0475f43ee6dd`. Artefact-stated (A): the payload's CHECK claims (grep 50,
  freshness dated=15, suite 5093), its second-free READY block, and its
  filing decode. Arithmetic recomputed this session with stdlib `datetime`;
  each result appears in the tables, none rests on an unpublished second.
- **PLAN:** (1) stand-down check (Done-when 0) before the first edit — done:
  the slug is absent from the tree and from every ref this run; (2) replay
  the audited landing in git and place it in the twenty-commit pass;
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
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave249-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched and unstaged, per the
  Scope note).

Stand-down (Done-when 0), checked 2026-12-13 before writing —
`ls studies/git36-wave249-landing-1212.md` fails and
`git log --all -- studies/git36-wave249-landing-1212.md` is empty, so no
sibling row landed this slug first and this row writes it. The brief is
fully readable (no BRIEF-MIRROR wait needed); the audited row is a fill20
row, not on this brief's 404-mirror list (fill3g seats), so no wait and no
rebuilt brief is recorded.

## Question

The wave249 lander swept twenty rows and zeroed twenty seats. For git36's
row — filed 2026-12-13T00:39:45Z, hub SEEN+READY 01:30:57Z, landed commit
01:56:49Z, LANDED note 02:00:38Z — what chain can honestly be reconstructed
from the brief and this clone, does the artefact's own audit (the wave241
study) survive a re-run down to its named sha, was the row first-try, where
does its 1781 s READY→LANDED sit inside its wave, and what must the fleet
do first so the next audit's identity claims are durable rather than
ephemeral?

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

- Audited row: filed 2026-12-13T00:39:45Z (D, row-id decode
  `261213003945`, corroborated at `studies/git36-wave241-landing-1212.md:5`);
  hub SEEN+READY 2026-12-13T01:30:57Z (B); landed commit 01:56:49Z (G);
  LANDED note 02:00:38Z (B). Claim, BURST-404, pulse and artefact seconds:
  n/p in both tiers (E2-E4).
- Wave249: the twenty landed commits 2026-12-13T01:55:24Z–01:57:47Z (G),
  span 143 s; LANDED notes 02:00:00Z–02:01:02Z (B), span 62 s.
- Seat context: git36's previous LANDED note 2026-12-13T00:30:28Z (B-text,
  carried at `studies/git36-wave241-landing-1212.md:156`); zeroing leader
  probes 2026-12-13T02:04:48Z and 02:07:27Z OPEN=0 (B, this brief); this
  row filed 2026-12-13T02:10:35Z (D).
- Cycle249 context (B, context only, never recomputed): scoped landed ≥1098;
  the restore targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-13, UTC; provenance per cell)

Tiers: **G** measured in git this run; **B** brief/hub-stated; **A**
artefact-stated; **D** derived this run by subtraction / row-id decode;
**B-text** quoted by a landed artefact; **n/p** not published.

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_26121300394565db77` filed (row-id encoding `261213003945`) | 2026-12-13T00:39:45Z | D (id decode; corroborated by the artefact's own header, `studies/git36-wave241-landing-1212.md:5`) |
| E2 | Row claim instant | n/p | hub-side; the clone holds no board event log, and `notes_of` drops the note `at` in-tree (`burst/supervisor.py:102-106`, code read this run) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds | n/p | this brief publishes none for this row: its allocation line carries only SEEN+READY and done seconds (B-negative) |
| E4 | Artefact-internal READY stamp | date 2026-12-13 only; second n/p | A (`studies/git36-wave241-landing-1212.md:361` stamps its CHECK block by date; its READY block at `:408-415` carries no second) |
| E5 | Hub SEEN + READY (todo) | 2026-12-13T01:30:57Z | B (this brief allocation). The SEEN pytest line and the READY note are posted as separate notes by the supervisor (`burst/supervisor.py:537-538`); their individual seconds are n/p, only the combined second is published |
| E6 | READY sha named by the artefact | `0475f43ee6dd` | A (`studies/git36-wave241-landing-1212.md:411`); **G-negative this run:** `git cat-file -t 0475f43ee6dd` fails — not a valid object in this clone |
| E7 | Landed commit `d69901233d1d1f68e3f23611ce51b85937467387`: parent `a9bff7d31be7533f73ff98960e7d720f3c1ff0e4` (git31, 01:56:34Z), child `e5cc6b339f9e80f1a862e8a3dfefdf4eb04fec32` (git45, 01:57:06Z), 1 file / +428−0 (`studies/git36-wave241-landing-1212.md`), blob `8f9ba4ea927a06adab1a919f0493bf15d04cf482` byte-identical to HEAD's copy, ancestor of HEAD | committer 2026-12-12T20:56:49−05:00 = 2026-12-13T01:56:49Z | G (`git show -s/--stat`, `git rev-parse`, `git merge-base --is-ancestor` rc=0, `git log d699012..HEAD -- <path>` empty) |
| E8 | LANDED note (done_at) | 2026-12-13T02:00:38Z | B (this brief allocation) |
| E9 | Hub READY→LANDED latency (E5→E8) | 1781 s = 29m41s | D (B+B) |
| E10 | Landed-commit→LANDED-note offset (E7→E8) | 229 s | D (G+B) |
| E11 | Hub SEEN→landed commit (E5→E7) | 1552 s = 25m52s | D (B+G) |
| E12 | Row service, filed→LANDED (E1→E8); filed→SEEN stall (E1→E5) | 4853 s = 1h20m53s; stall 3072 s = 51m12s = 63.30% of service | D (D+B) |
| E13 | Second commit naming the row, or a FIX note against it | none — `git log --all --grep t_26121300394565db77` = 1 commit (`d699012`); this brief names git5 READY1 pending as the sole tranche remainder, not git36 | G + B |
| E14 | Re-run of the artefact's own named CHECKs on its landed blob (blob = HEAD's copy, E7): its READY claims grep = 50, freshness `dated=15 oldest=2026-12-09 reference=2026-12-13`, suite 5093 passed | grep measured 50; freshness `dated=15 oldest=2026-12-09 reference=2026-12-13` — both reproduce exactly; the suite figure is quoted history from its checker, not re-asserted here | G (this run, 2026-12-13) against A claims at `studies/git36-wave241-landing-1212.md:361-368,380-382` |
| E15 | git36's previous LANDED note (row `t_261212221940799e09`) | 2026-12-13T00:30:28Z | B-text (`studies/git36-wave241-landing-1212.md:156`) |
| E16 | Zeroing leader probes; this row filed | 2026-12-13T02:04:48Z and 02:07:27Z OPEN=0 (B); this row 02:10:35Z (D) | B + D (id decode `261213021035`) |
| E17 | Cycle249 context: scoped landed ≥1098; open ≥50 / every-seat ≥1 restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E5, E7, E8, E15, E16)

| Leg | From → To | Seconds | Reading | Provenance |
|---|---|---:|---|---|
| previous LANDED note → audited row filed | 2026-12-13T00:30:28Z → 00:39:45Z | 557 | refill reaction | D (B-text+D) |
| filed → pulse / claim / mirror | → n/p (E2, E3) | — | unpublished split inside the stall | — |
| filed → hub SEEN+READY (stall) | 00:39:45Z → 01:30:57Z | **3072 = 51m12s** | pickup stall, 63.30% of service | D (D+B) |
| hub SEEN+READY → landed commit | 01:30:57Z → 01:56:49Z | **1552 = 25m52s** | seat-side wait for the lander's pass | D (B+G) |
| landed commit → LANDED note | 01:56:49Z → 02:00:38Z | 229 s | lander per-row offset | D (G+B) |
| **hub READY → LANDED (the brief's latency)** | 01:30:57Z → 02:00:38Z | **1781 s = 29m41s** | 3072 s of pre-SEEN stall excluded | D (B+B) |
| artefact READY → anything | date only (E4) | — | no A second exists; no leg computed | — |
| **row service (filed → LANDED note)** | 00:39:45Z → 02:00:38Z | **4853 s = 1h20m53s** | the leg the seat owns | D (D+B) |
| LANDED note → zeroing probe 1 | 02:00:38Z → 02:04:48Z | 250 | idle-at-probe | D (B+B) |
| probe 1 → this row filed | 02:04:48Z → 02:10:35Z | 347 | refill reaction after the wave | D (B+D) |
| probe 2 → this row filed | 02:07:27Z → 02:10:35Z | 188 | same reaction, later probe | D (B+D) |
| **seat-zero epoch** (previous LANDED → probe 1) | 2026-12-13T00:30:28Z → 02:04:48Z | **5660 s = 1h34m20s** | 557 + 4853 + 250 = 5660, exact | D |

Inside the 5660 s epoch: row service 4853 s = **85.74%**, reactive legs
807 s = 14.26% (refill 557 s + idle-at-probe 250 s). Inside row service the
pre-SEEN stall is 3072 s = **63.30%**, and the hub READY→LANDED land leg is
1781 s = 36.70% (D). Against this seat's previous audited row (service
7848 s, stall 6794 s = 86.57%, land leg 1054 s,
`studies/git36-wave241-landing-1212.md:150-154,177-180`): service fell by
2995 s and the stall share fell 23.27 points, while the land leg grew
727 s because this wave's READY cluster (~01:30Z) sat ~25 min before its
commit pass (~01:55Z–01:57Z) instead of ~13 min before it.

## Wave249 — git36's place in the twenty-commit pass (G joined to B)

The twenty wave commits are parent-contiguous on the main line (measured
this run by row-grep for every allocated row: first `ec7c51622338` (git29,
01:55:24Z) → `d699012` (git36, 01:56:49Z) → last `2f0206f29246` (git3,
01:57:47Z)); git36 is position 10 of 20 chronologically, span 143 s (G).
The twenty LANDED notes span 62 s (02:00:00Z–02:01:02Z, B). Commit→note
offsets at the ends and at git36: git29 276 s, **git36 229 s**, git3 195 s
(D) — the pass writes commits first, notes after, at an offset that shrinks
across the pass, the same shape the wave241 pass showed.

READY→LANDED for the seventeen seats whose SEEN+READY second this brief
publishes (git3/git6/git7 are SL-PLAN round-39 rows whose allocation lines
carry no READY second, counted n/p, never estimated), recomputed D from
the brief's B seconds:

| Statistic | Seconds | Seat(s) |
|---|---:|---|
| minimum | 1276 | git44 (SEEN+READY 01:39:39Z, ~8 min after the cluster) |
| median | 1780 | git39 (1780 s) |
| **git36** | **1781** | **rank 10 of 17 ascending; 1 s above the median** |
| mean | 1755.5 | — |
| maximum | 1865 | git29 (SEEN+READY 01:28:55Z, the wave's earliest published) |

Sorted band (D): 1276, 1697, 1707, 1735, 1755, 1773, 1776, 1778, 1780,
**1781 (git36)**, 1792, 1803, 1810, 1819, 1832, 1864, 1865. Sixteen of
seventeen published seats land inside [1697 s, 1865 s]; the one outlier is
explained by its READY second, not by seat behaviour after READY — git44's
READY was posted minutes after the ~01:29Z–01:32Z cluster while its commit
sat 17th in the pass, so most of its wait happened before its READY second
existed. That git36 sits 1 s above the median for the second audit in a
row (1054 s vs a 1053 s median in wave241) is a queue-position artefact of
a pass that lands READY rows in filing order, not a seat trait.

## Findings

**F1 — The landing is identity-measured, and the recipe is durable.**
Exactly one commit on the main line names row `t_26121300394565db77`
(`d699012`), it adds exactly one file (428 lines, the audited artefact),
its blob `8f9ba4ea` is byte-identical to HEAD's copy, it is an ancestor of
HEAD, and no later commit touches the path (E7/E13). Row-grep + path +
blob equality recovers the squash from any later clone, with no board
access needed — the same recipe the artefact itself proved in wave241.

**F2 — The audited auditor's CHECK claims survive a re-run on its landed
blob.** Grep reproduces its claimed 50 exactly and freshness reproduces
`dated=15 oldest=2026-12-09 reference=2026-12-13` exactly (E14). Its suite
figure (5093 passed) stands as labelled history from its checker on its
branch state; this row re-runs the suite on its own branch (CHECK below)
and does not re-assert the old number.

**F3 — The artefact repeats the ephemeral-sha posture its own winner rule
condemned.** The wave241 payload's ranked winner was "quote durable
identity only … label any pre-squash agent sha as ephemeral"
(`studies/git36-wave241-landing-1212.md:283,289-294`), yet its READY block
names `0475f43ee6dd` (`:411`, recorded from its live first commit with a
caveat at `:417-423`). In this clone on 2026-12-13 that object is not valid
(E6, G-negative) — the third git36 lineage fall the same way (wave231 named
`7a06d04b2981`, also vanished). The cause is structural, not carelessness:
the hub READY form is `READY <branch> <sha[:12]>` posted by the supervisor
after a green pytest (`burst/supervisor.py:537-538`), so every studies row
mints an ephemeral sha by construction. The squash recipe in F1 is the
only identity that persists; the READY sha must be carried as A-tier
branch-time evidence, never as a pointer.

**F4 — First-try at every level the clone can see.** One commit names the
row, no later touch of the path, payload scope met (one file, +428), both
re-runnable CHECK claims reproduce (E13/E14), and this brief names git5 —
not git36 — as the tranche's pending READY1 remainder (E13). No FIX round
exists for git36's row at commit or brief level.

**F5 — The published chain resolution still did not improve.** Two audits
of this seat running, the brief still publishes only the combined
SEEN+READY second for git36: claim, BURST-404, pulse, BRIEF-MIRROR and the
artefact's own second are n/p (E2-E5). The 3072 s stall therefore cannot be
split into board-silence vs seat-work this time either — the exact blind
spot the wave241 audit's F5 named, carried forward unimplemented. (A
studies row cannot implement board ingest; the meter belongs to a builder
row, which is why it is ranked, not claimed fixed, below.)

**F6 — The stall shrank; the land leg is the pass's timetable.** Service
4853 s with stall share 63.30% is this seat's best audited split (previous
86.57%), and the 557 s refill + 250 s idle legs are both small (epoch
5660 s at 85.74% service). The 1781 s land leg is 1552 s of seat wait for a
pass that started at 01:55:24Z plus a 229 s note offset — git36's READY at
01:30:57Z simply sat 25 min before its wave, and its position 10 of 20 is
what puts it 1 s above the published median. Optimising post-SEEN handling
for this seat could recover at most the offset; the wait belongs to the
lander's schedule.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today, no
new cap added), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Quote durable identity only: the squash sha recovered by row-grep + path + blob equality, and label any pre-squash agent sha as ephemeral A-evidence. Measured here a third time on one seat: the artefact's named sha `0475f43ee6dd` is not a valid object in this clone (E6), while `d699012` + blob `8f9ba4ea` = HEAD recovers the landing exactly (E7/F1) | 5 | 5 | 5 | **5.00** |
| 2 | Publish the chain seconds separately (claim, pulse, SEEN pytest, READY) at ingest, instead of one combined SEEN+READY second — carrying the wave231/wave241 winner forward, since it is still n/p here. Measured here: E2-E5 are n/p, so git36's 3072 s stall (63.30% of service) cannot be split into board-silence vs seat-work at all | 5 | 4 | 5 | **4.70** |
| 3 | In every audit, re-run the audited payload's named CHECKs on its landed blob and label suite figures as branch-state history. Measured here: grep 50 and freshness dated=15 reproduce exactly (E14), the 5093 suite figure does not transfer across branch states and is quoted, not re-asserted | 4 | 5 | 4 | **4.30** |
| 4 | Judge a seat's land leg against its wave's READY→LANDED band, never in isolation. Measured here: git36 1781 s sits 1 s above the 1780 s median of the 17 published seats, inside a sixteen-seat [1697 s, 1865 s] band whose one outlier (git44, 1276 s) is a late-READY artefact | 4 | 5 | 4 | **4.30** |
| 5 | Decompose seat-zero epochs into refill + service + idle-at-probe before blaming any leg. Measured here: 557 + 4853 + 250 = 5660 s at 85.74% service; refill grew from this seat's previous epoch (276 s → 557 s) while service fell 7848 s → 4853 s and the stall share fell from 86.57% to 63.30% | 3 | 5 | 4 | **3.90** |

**Winner: rule 1 (5.00). DO THIS FIRST:** in every study and READY-adjacent
record, carry the landed squash identity by the F1 recipe (row-grep →
commit → path stat → blob = HEAD, ancestor check) and mark any agent-side
pre-squash sha as A-tier ephemeral. The evidence is now three gaits deep
on this one seat: `7a06d04b2981` vanished by wave241, `0475f43ee6dd`
vanished by wave249, and both squashes (`bffab25`, `d699012`) remain
recoverable from any later clone (E6/E7, F3).

Rule 2 is the predecessor audit's winner, still unimplemented at brief
resolution (F5): the board keeps note seconds hub-side and `notes_of`
drops them in-tree (`burst/supervisor.py:102-106`), so the split belongs
at ingest in a builder row, not in a study. Rule 3 is this audit's re-run
discipline applied to the auditor (F2). Rule 4 keeps a wave's queue
position from being read as seat performance (F6). Rule 5 keeps the epoch
arithmetic honest so the stall-share improvement (86.57% → 63.30%) stays
visible instead of averaged away.

First executable step (this cycle, no behaviour change in a studies row): a
future builder row adds, at ingest, per-note `at` seconds for claim / pulse
/ SEEN-pytest / READY, with fixtures from this row (filed 00:39:45Z →
SEEN+READY 01:30:57Z with all internal splits n/p, E2-E5) and from the
wave241 row (filed 22:19:40Z → SEEN+READY 00:12:54Z, same n/p splits), plus
a red-first test that fails when a brief publishes a combined SEEN+READY
second with no split. The same row may adopt rule 1's identity recipe in
study templates, with `d699012`/`8f9ba4ea` and the vanished `0475f43ee6dd`
as its fixtures.

## Sources

All rows dated; age class per this file's thresholds (tool ≤60 d, method
≤2 y from the 2026-12-13 study date; proven math flagged below, not
counted). In-threshold dated sources: 9. Reference date: the
`Study date:` line above.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill20b allocation: SEEN+READY 01:30:57Z, LANDED 02:00:38Z, the other nineteen seats' seconds, probes 02:04:48Z / 02:07:27Z OPEN=0, git5 READY1 remainder, scoped landed ≥1098, open≥50 / every-seat≥1) | 2026-12-13 | row t_26121302103585493f | tool, ≤60 d |
| 2 | Git measurements this run: landed commit `d699012` (committer 2026-12-13T01:56:49Z, parent `a9bff7d`, child `e5cc6b3`, 1 file +428−0), blob `8f9ba4ea` = HEAD's copy, ancestor rc=0, later-touch empty, one commit naming the row and each of the other 19 rows; twenty-commit pass 01:55:24Z–01:57:47Z; `0475f43ee6dd` not a valid object | 2026-12-13 | `git show -s`, `git show --stat`, `git rev-parse`, `git merge-base`, `git log --all --grep`, `git cat-file -t` (this run) | tool, ≤60 d |
| 3 | The audited artefact: its header clocks, CHECK claims (grep 50, freshness dated=15, suite 5093), second-free READY block naming `0475f43ee6dd`, previous-row LANDED 2026-12-13T00:30:28Z carried at its line 156 | 2026-12-13 | studies/git36-wave241-landing-1212.md:5,156,361-368,380-382,408-423 | tool, ≤60 d |
| 4 | Re-run of the artefact's named CHECKs on its landed blob this run: grep = 50 (claimed 50); freshness `dated=15 oldest=2026-12-09 reference=2026-12-13` (claimed 15) | 2026-12-13 | this run (`grep -cE`, `python3 tools/study_freshness_check.py`) | tool, ≤60 d |
| 5 | The supervisor's routes: `notes_of` drops the note `at`, and SEEN-then-READY are posted only after a green pytest on the pushed branch | 2026-12-13 (code read) | burst/supervisor.py:102-106,537-538 | tool, ≤60 d |
| 6 | The land gate's decision set (newest READY, FIX-after-READY hold, sha-prefix match): it consumes hub notes, never artefact stamps | 2026-12-13 (code read) | superleader/land_gate.py:113-119 | tool, ≤60 d |
| 7 | The freshness rule this file is judged by (tool ≤60 d, method ≤2 y; reference date from the `Study date:` line) | 2026-12-13 (code read) | tools/study_freshness_check.py:4-8,30,73-77 | tool, ≤60 d |
| 8 | The kit rules this row operationalizes: FIRST-GO STUDY note before first edit; fill idle agents and open rows now (H01) | 2026-12-13 (code read) | burst/KIT_PREAMBLE.txt:17,19 | method, ≤2 y |
| 9 | This seat's previous audited split (service 7848 s, stall 86.57%, land leg 1054 s at its wave median) and the winner rule this row carries forward for a third time | 2026-12-13 | studies/git36-wave241-landing-1212.md:150-154,177-180,283,289-294 | method, ≤2 y |

Dated sources inside their class: S1-S9 = 9. Interval, subtraction, share,
median, mean and epoch arithmetic over the dated G+B+A clocks above is
proven math, flagged here and excluded from that count. Claim, pulse,
mirror and SEEN/READY split seconds are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the claim / pulse / SEEN / READY split seconds,
  E2-E5 stop being n/p, F5 is superseded, and rule 2's fixture values here
  (all n/p) are replaced — the B-combined legs (E9, E12) are unaffected.
- If the branch object `0475f43ee6dd` is recovered from a runner reflog,
  E6's G-negative becomes clone-relative ("absent in this clone") rather
  than absolute; F1's durable-identity claim does not depend on it.
- If a FIX round for the audited row is later found, it would appear as a
  second commit naming the row (E13) or a FIX note in a hub export, and F4
  would weaken to "first-try at commit level, unverified hub-side".
- If the hub recounts any wave249 SEEN or LANDED second, the band
  statistics in the wave section are recomputed, not patched; git36's own
  B cells are superseded only by a hub recount of its two seconds. The
  three SL-PLAN seats (git3/git6/git7) have no published READY second in
  this brief, so the published-seat median (17 seats) is the only honest
  denominator until their seconds appear.
- The previous LANDED note (E15) is carried by the artefact, not
  re-observed at the hub; if the hub disagrees, the epoch decomposition is
  recomputed from the hub's value.
- This file audits study rows, not code behaviour; if a later audit lands
  a second copy of this slug from another row, this file is the stand-down
  loser and writes nothing more.

## CHECK output (measured 2026-12-13; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave249-landing-1212.md` → 47 lines (≥5 required; the
  evidence and source tables carry 9 dated source rows).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git36-wave249-landing-1212.md` → exit 0, no STALE line
  (`dated=14 oldest=2026-12-09 reference=2026-12-13`).
- Audited payload's own CHECK re-run (E14): `grep -cE` = 50 = its claimed
  50; freshness `dated=15 oldest=2026-12-09 reference=2026-12-13` = its
  claimed 15.
- Ghost/identity checks (E6/E7/E13): artefact sha `0475f43ee6dd` not a
  valid object (`git cat-file -t` fails); squash `d699012` blob `8f9ba4ea`
  = HEAD, ancestor rc=0, later-touch empty; exactly 1 commit naming the
  audited row.
- Derived-number audit (stdlib, this run): hub READY→LANDED 1781 s; offset
  229 s; seat wait 1552 s; row service 4853 s; pre-SEEN stall 3072 s
  (63.30% of service); epoch 557+4853+250 = 5660 s, service share 85.74%;
  refill 557 s; probe1→this-row 347 s; wave commit span 143 s, note span
  62 s over twenty commits; READY→LANDED band over 17 published seats
  [1276 s, 1865 s], median 1780 s, mean 1755.5 s, git36 rank 10 of 17 at
  1781 s. All match the tables above.
- Full suite: `python3 -m pytest -q` → `5093 passed, 4 skipped, 312 xfailed`,
  exit 0 (checker sub-agent, this run, on the first-commit state; the
  commits after it only fill these measured numbers into this same file).

## Row note (for row t_26121302103585493f)

Stand-down (Done-when 0): checked 2026-12-13 before the first edit — the
slug is absent from the tree and from every ref; no sibling row landed it
first. The brief was fully readable (no BRIEF-MIRROR), and the audited
row's fill20 origin is not on the 404 list, so this row neither waited nor
rebuilt a brief. Only this one studies file is added by this row; the
pre-existing unstaged harness `opencode.json` edit is untouched and
unstaged per the Scope note.

Chain in one line: filed 2026-12-13T00:39:45Z → (claim / BURST-404 /
pulse / mirror seconds n/p, E2-E3) → artefact date-only stamp 2026-12-13
(A, E4) → hub SEEN+READY 2026-12-13T01:30:57Z (B, combined second) →
landed commit `d699012` 01:56:49Z, position 10 of the twenty-commit 143 s
pass → LANDED note 02:00:38Z → probes 02:04:48Z / 02:07:27Z OPEN=0 → this
row filed 02:10:35Z. Stall 3072 s = 63.30% of the 4853 s service; hub land
1781 s (1552 s seat wait + 229 s offset) at the published median 1780 s;
epoch 5660 s at 85.74% service; first-try; the artefact's named sha
`0475f43ee6dd` is not a valid object in this clone — the third vanishing
git36 READY sha in a row.

Lesson ranked 1st: quote durable identity only — squash recovered by
row-grep + path + blob equality — and label pre-squash agent shas
ephemeral; this row holds the pair that proves it again (`0475f43ee6dd`
vanished, `d699012` recoverable), and the hub READY form
(`burst/supervisor.py:537-538`) guarantees every row mints such a sha.

READY note (for row t_26121302103585493f):

```
READY burst/t_26121302103585493f 77d8d9bd87d5
SEEN: grep -cE date = 47; freshness exit 0 (no STALE, dated=14, oldest 2026-12-09);
      pytest full suite green 5093 passed 4 skipped 312 xfailed (checker, this run); landing d699012 blob 8f9ba4ea == HEAD;
      wave pass 20 commits 143 s, epoch 5660 s at 85.74% service, land 1781 s at published median 1780 s
```

READY record: the sha above is recorded from the live first commit
carrying this file (`git cat-file -t` verified at placement time; later
commits on this branch only refine this same file in place). Posting the
note is lead-side (the board transport is network-only and this
environment allows no network call), so the note is written here verbatim
rather than claimed as posted — the same practice the audited payload
recorded at its lines 417-423.

## FILES

`studies/git36-wave249-landing-1212.md` (new file; only file changed on
this branch)
