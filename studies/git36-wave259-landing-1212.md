# git36 audits its own auditor a fifth time: row t_2612130357194f5aeb done 2026-12-13T04:30:38Z as landed commit bf40ec7 at 2026-12-13T04:27:02Z, position 18 of 25 allocated commits in the 110 s wave259 commit pass — READY→LANDED 1260 s, rank 8 of 25 ascending yet 66 s above its own fill22b cluster median 1194 s (the pooled 25-seat median 1764 s sits in the other cluster, across a 418 s empty gap), first-try, its CHECK claims reproduce exactly on the landed blob, and its named READY sha ce0520233bc7 is again not a valid object in this clone

Slug: `git36-wave259-landing-1212` · Seat: git36
Study date: 2026-12-13
This (fill25, cycle259) row: `t_2612130447381f9719`, filed 2026-12-13T04:47:38Z (row-id decode)
Audited row: `t_2612130357194f5aeb` (git36, fill22b, cycle256), artefact
`studies/git36-wave256-landing-1212.md` (+481 lines), landed commit `bf40ec7`
at 2026-12-13T04:27:02Z, LANDED note (done_at) 2026-12-13T04:30:38Z per brief.

FILES: `studies/git36-wave259-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (observed `git status --short` 2026-12-13: ` M opencode.json`).
It is not row work, is not staged, and is not committed by this row; the same
in-tree precedent is recorded at `studies/git36-wave256-landing-1212.md:12-17`.
This row stages only its one studies file, so `git diff --cached --name-only`
lists exactly that path.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check
(`burst/KIT_PREAMBLE.txt:17`); it is absent in this checkout (re-measured
2026-12-13: `ls tools/test_study_door.py` fails). The same absence is
recorded in-tree at `studies/git36-wave256-landing-1212.md:21-26`. Per that
precedent this note ships inside the deliverable; no claim is made that the
named door test passes.

- **ASKS:** audit git36's just-landed row `t_2612130357194f5aeb` — its note
  chain (claim/BURST-404 → BRIEF-MIRROR/AGENT-PULSE → SEEN pytest line →
  READY at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try vs
  FIX-rounds — and place it in the wave259 pass its brief names (twenty-five
  rows swept, LANDED notes 2026-12-13T04:29:42Z–04:30:55Z, leader probes
  04:42:03Z + 04:44:14Z OPEN=0, identical zero-set). ≥5 dated sources, ranked
  fleet lesson with the do-first rule first; freeze times stated; never
  invent a number (row `t_2612130447381f9719` intent + Done-when 0-3).
- **BEST:** this seat's own predecessor audit
  `studies/git36-wave256-landing-1212.md` — the audited artefact itself, so
  auditing the auditor is now five deep on one seat — and its predecessors
  (same skeleton). Tiers G/B/A/D/n/p are kept because this row's published
  clocks mix git committer seconds (G) with hub seconds (B), so pooling them
  would invent a latency. What is new here and owned by this file: (1) the
  wave259 READY→LANDED band over all 25 published seats is bimodal — a
  fill22b cluster (10 seats, 1163–1299 s) and a fill23 cluster (15 seats,
  1717–2066 s) separated by a 418 s gap no seat occupies — so git36's pooled
  rank (8/25, 504 s below the pooled median) and its within-cluster rank
  (8/10, 66 s above its cluster median) tell opposite stories and only the
  second is a seat reading; (2) the wave256 payload's named READY sha
  `ce0520233bc7` is re-checked in git and is again not a valid object in this
  clone (rc=128), while the previously clone-retained `1591c5977376` also
  returns rc=128 here — clone retention, which the wave256 audit measured as
  present for that sha, is not stable across clones, so the durable-identity
  rule survives unchanged and gains a fifth fixture; (3) the stall share is
  tracked across five audits of this seat (86.57% → 63.30% → 60.43% → 37.00%
  → 36.97%).
- **DATA:** brief clocks (B): hub SEEN+READY 2026-12-13T04:09:38Z, LANDED
  note 04:30:38Z, the other twenty-four seats' done seconds and published
  SEEN+READY seconds (all 25 of 25 publish a combined second in this brief),
  probes 04:42:03Z / 04:44:14Z OPEN=0, scoped landed ≥1229 (cycle259),
  open≥50 / every-seat≥1 restore targets. Git this run (G): landed commit
  `bf40ec7` committer clock, parent/child, per-file stat, blob equality with
  HEAD, ancestor and later-touch checks, one main-line commit per allocated
  row for all twenty-five seats, the twenty-five-commit pass span, and the
  validity/ancestry check on the artefact-named sha `ce0520233bc7` (and a
  re-check of its predecessor `1591c5977376`). Artefact-stated (A): the
  payload's CHECK claims (grep 49, freshness dated=14, suite 5093), its
  date-only READY block, and its filing decode. Arithmetic recomputed this
  session with stdlib `datetime`; each result appears in the tables, none
  rests on an unpublished second.
- **PLAN:** (1) stand-down check (Done-when 0) before the first edit — done:
  the slug is absent from the tree and from every ref this run; (2) replay
  the audited landing in git and place it in the twenty-five-commit pass;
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
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave259-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched and unstaged, per the
  Scope note).

Stand-down (Done-when 0), checked 2026-12-13 before writing —
`studies/git36-wave259-landing-1212.md` is absent and
`git log --all -- studies/git36-wave259-landing-1212.md` is empty, so no
sibling row landed this slug first and this row writes it. The brief is
fully readable (no BRIEF-MIRROR wait needed); the audited row is a fill22b
row, not a 404-mirror row, so no wait and no rebuilt brief is recorded.

## Question

The wave259 lander swept twenty-five allocated rows and zeroed twenty-five
seats. For git36's row — filed 2026-12-13T03:57:19Z, hub SEEN+READY
04:09:38Z, landed commit 04:27:02Z, LANDED note 04:30:38Z — what chain can
honestly be reconstructed from the brief and this clone, does the artefact's
own audit (the wave256 study) survive a re-run down to its named sha, was
the row first-try, where does its 1260 s READY→LANDED sit inside its wave,
and what must the fleet do first so the next audit's identity and latency
claims are durable rather than clone- or pooling-relative?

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
  the brief's lists plus a negative in-clone search for a second main-line
  commit naming the row.
- **Row service** = LANDED-note clock minus the row-id filing decode (D).
- **filed→SEEN stall** = hub SEEN second minus filing decode (D+B).
- **Seat-zero epoch** = gap between the seat's previous LANDED note and the
  OPEN=0 leader probe that ends the refill cycle, decomposed into refill
  reaction + row service + idle-at-probe.

## Freeze times (stated once, never pooled)

- Audited row: filed 2026-12-13T03:57:19Z (D, row-id decode
  `261213035719`, corroborated at `studies/git36-wave256-landing-1212.md:5`);
  hub SEEN+READY 2026-12-13T04:09:38Z (B); landed commit 04:27:02Z (G);
  LANDED note 04:30:38Z (B). Claim, BURST-404, pulse and artefact seconds:
  n/p in both tiers (E2-E4).
- Wave259: the twenty-five allocated main-line commits
  2026-12-13T04:25:33Z–04:27:23Z (G), span 110 s; LANDED notes
  04:29:42Z–04:30:55Z (B), span 73 s. All 25 of 25 seats publish a combined
  SEEN+READY second in this brief, so the latency band denominator is 25 —
  but the band is bimodal (two SEEN cohorts, F6), so the pooled denominator
  is reported alongside, never instead of, the per-cohort denominators
  (fill23: 15 seats; fill22b: 10 seats).
- Seat context: git36's previous LANDED note 2026-12-13T03:49:04Z (B-text,
  carried at `studies/git36-wave256-landing-1212.md:8,161`); zeroing leader
  probes 2026-12-13T04:42:03Z and 04:44:14Z OPEN=0 (B, this brief); this
  row filed 2026-12-13T04:47:38Z (D).
- Cycle259 context (B, context only, never recomputed): scoped landed ≥1229;
  the restore targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-13, UTC; provenance per cell)

Tiers: **G** measured in git this run; **B** brief/hub-stated; **A**
artefact-stated; **D** derived this run by subtraction / row-id decode;
**B-text** quoted by a landed artefact; **n/p** not published.

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_2612130357194f5aeb` filed (row-id encoding `261213035719`) | 2026-12-13T03:57:19Z | D (id decode; corroborated by the artefact's own header, `studies/git36-wave256-landing-1212.md:5`) |
| E2 | Row claim instant | n/p | hub-side; the clone holds no board event log, and `notes_of` drops the note `at` in-tree (`burst/supervisor.py:102-106`, code read this run) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds | n/p | this brief publishes none for this row: its allocation line carries only SEEN+READY and done seconds (B-negative) |
| E4 | Artefact-internal READY stamp | date 2026-12-13 only; second n/p; named sha `ce0520233bc7` | A (`studies/git36-wave256-landing-1212.md:464` READY block names the sha; its CHECK block is stamped by date) |
| E5 | Hub SEEN + READY (todo) | 2026-12-13T04:09:38Z | B (this brief allocation). The SEEN pytest line and the READY note are posted as separate notes by the supervisor (`burst/supervisor.py:537-538`); their individual seconds are n/p, only the combined second is published |
| E6 | Artefact-named READY sha `ce0520233bc7` checked in git | **not a valid object in this clone** (`git cat-file -t` rc=128, `git rev-parse --verify` rc=128); the predecessor named sha `1591c5977376` (measured valid, rc=0, in the wave256 author's clone, `studies/git36-wave256-landing-1212.md:159,415-417`) also returns rc=128 in this clone | G (this run) against A at `studies/git36-wave256-landing-1212.md:464` |
| E7 | Landed commit `bf40ec7aad70667da5e6360e1c7c112842cf6f5d`: parent `66df4831c529237a463302b77ec66e614f571584` (git11, 04:26:56Z), child `050ff9d4fe0ea092c0b442093ecb78d30ed6ea9c` (git18, 04:27:06Z), 1 file / +481−0 (`studies/git36-wave256-landing-1212.md`), blob `31fc890f93ff48cc2ac8a3452289a97639e83963` byte-identical to HEAD's and main's copy, ancestor of HEAD | committer 2026-12-12T23:27:02−05:00 = 2026-12-13T04:27:02Z | G (`git show -s/--stat`, `git rev-parse`, `git merge-base --is-ancestor` rc=0, `git log bf40ec7..HEAD -- <path>` empty) |
| E8 | LANDED note (done_at) | 2026-12-13T04:30:38Z | B (this brief allocation) |
| E9 | Hub READY→LANDED latency (E5→E8) | 1260 s = 21m00s | D (B+B) |
| E10 | Landed-commit→LANDED-note offset (E7→E8) | 216 s | D (G+B) |
| E11 | Hub SEEN→landed commit (E5→E7) | 1044 s = 17m24s | D (B+G) |
| E12 | Row service, filed→LANDED (E1→E8); filed→SEEN stall (E1→E5) | 1999 s = 33m19s; stall 739 s = 12m19s = 36.97% of service | D (D+B) |
| E13 | Second main-line commit naming the row, or a FIX note against it | none — `git log --grep t_2612130357194f5aeb main` = 1 commit (`bf40ec7`); this brief names no pending remainder for git36; all 25 allocated rows show exactly 1 main-line commit each | G + B |
| E14 | Re-run of the artefact's own named CHECKs on its landed blob (blob = HEAD's copy, E7): its READY claims grep = 49, freshness `dated=14 oldest=2026-12-09 reference=2026-12-13`, suite 5093 passed | grep measured 49; freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` — both reproduce exactly; the suite figure is quoted history from its checker, not re-asserted here | G (this run, 2026-12-13) against A claims at `studies/git36-wave256-landing-1212.md:465-467` |
| E15 | git36's previous LANDED note (wave252-row) | 2026-12-13T03:49:04Z | B-text (`studies/git36-wave256-landing-1212.md:8,161`) |
| E16 | Zeroing leader probes; this row filed | 2026-12-13T04:42:03Z and 04:44:14Z OPEN=0 identical (B); this row 04:47:38Z (D) | B + D (id decode `261213044738`) |
| E17 | Cycle259 context: scoped landed ≥1229; open ≥50 / every-seat ≥1 restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E5, E7, E8, E15, E16)

| Leg | From → To | Seconds | Reading | Provenance |
|---|---|---:|---|---|
| previous LANDED note → audited row filed | 2026-12-13T03:49:04Z → 03:57:19Z | 495 | refill reaction | D (B-text+D) |
| filed → pulse / claim / mirror | → n/p (E2, E3) | — | unpublished split inside the stall | — |
| filed → hub SEEN+READY (stall) | 03:57:19Z → 04:09:38Z | **739 = 12m19s** | pickup stall, 36.97% of service | D (D+B) |
| hub SEEN+READY → landed commit | 04:09:38Z → 04:27:02Z | **1044 = 17m24s** | seat-side wait for the lander's pass | D (B+G) |
| landed commit → LANDED note | 04:27:02Z → 04:30:38Z | 216 s | lander per-row offset | D (G+B) |
| **hub READY → LANDED (the brief's latency)** | 04:09:38Z → 04:30:38Z | **1260 s = 21m00s** | 739 s of pre-SEEN stall excluded | D (B+B) |
| artefact READY → anything | date only (E4) | — | no A second exists; no leg computed | — |
| **row service (filed → LANDED note)** | 03:57:19Z → 04:30:38Z | **1999 s = 33m19s** | the leg the seat owns | D (D+B) |
| LANDED note → zeroing probe 1 | 04:30:38Z → 04:42:03Z | 685 | idle-at-probe | D (B+B) |
| probe 2 → this row filed | 04:44:14Z → 04:47:38Z | 204 | refill reaction after the wave | D (B+D) |
| **seat-zero epoch** (previous LANDED → probe 1) | 2026-12-13T03:49:04Z → 04:42:03Z | **3179 s = 52m59s** | 495 + 1999 + 685 = 3179, exact | D |

Inside the 3179 s epoch: row service 1999 s = **62.88%**, reactive legs
1180 s = 37.12% (refill 495 s + idle-at-probe 685 s). Inside row service the
pre-SEEN stall is 739 s = **36.97%**, and the hub READY→LANDED land leg is
1260 s = 63.03% (D). Against this seat's four previous audited rows
(wave241: service 7848 s, stall 86.57%; wave249: service 4853 s, stall
63.30%; wave252: service 2019 s, stall 60.43%; wave256-audited: service
3389 s, stall 37.00%, `studies/git36-wave256-landing-1212.md:188-199`): the
stall share has now held at ~37% for two audits running (37.00% → 36.97%)
while absolute stall fell 1254 s → 739 s and absolute service fell
3389 s → 1999 s. The share stability at a lower absolute is the pass
timetable again: this wave's commit pass (04:25:33Z) sat ~16 min after the
fill22b READY cluster (~04:09Z–04:11Z) instead of ~28 min after the wave256
READY cluster (~03:13Z). The epoch split moved the other way — idle-at-probe
685 s here vs 125 s in wave256 — because the wave259 probes ran ~11 min
after the pass ended (last LANDED note 04:30:55Z → probe 1 04:42:03Z = 668 s)
instead of ~2 min after it; that leg is probe timetable, not seat time.

## Wave259 — git36's place in the twenty-five-commit pass (G joined to B)

All twenty-five allocated rows have exactly one main-line commit naming them
(G, row-grep each, this run). Their committer clocks run
2026-12-13T04:25:33Z (git27, `c4d3a91`) → 04:27:23Z (git39, `d113644`), span
110 s; git36's landed commit `bf40ec7` at 04:27:02Z is position 18 of 25
chronologically among the allocated commits (its git parent is git11's
`66df483`, its git child is git18's `050ff9d` — position is claimed among
the 25 allocated commits only, never as pass contiguity beyond the
parent/child pair). The twenty-five LANDED notes span 73 s
(04:29:42Z–04:30:55Z, B). Commit→note offsets at the ends and at git36:
git27 249 s, **git36 216 s**, git39 212 s (D) — commits first, notes after,
offset shrinking across the pass, the same shape wave256 showed.

READY→LANDED for the 25 seats whose combined SEEN+READY second this brief
publishes, recomputed D from the brief's B seconds (all 25 publish one —
unlike wave256, where git4 published none and git37 SEEN only — so no seat
is excluded from the band this wave):

| Statistic | Seconds | Seat(s) |
|---|---:|---|
| minimum | 1163 | git39 (SEEN+READY 04:11:32Z, the wave's latest published) |
| median (25 published, pooled) | 1764 | git13 — a fill23 seat; see F6 before using this number |
| **git36** | **1260** | **rank 8 of 25 ascending pooled; rank 8 of 10 in its fill22b cohort; 504 s below the pooled median, 66 s above its cohort median** |
| mean (25 published, pooled) | 1657.8 | falls inside the empty inter-cohort gap [1300 s, 1716 s] — no seat had this latency |
| maximum | 2066 | git27 (SEEN+READY 03:55:16Z, the wave's earliest published) |

Sorted band (D): 1163, 1167, 1169, 1193, 1193, 1195, 1226, **1260 (git36)**,
1262, 1299 | 1717, 1718, 1764, 1837, 1952, 1994, 2019, 2022, 2023, 2028, 2036,
2041, 2049, 2051, 2066. The band splits exactly on the brief's two cohort
tags: the ten fill22b seats (SEEN+READY 04:08:54Z–04:11:32Z) occupy
1163–1299 s (cohort median 1194 s, mean 1212.7 s), and the fifteen fill23
seats (SEEN+READY 03:55:16Z–04:01:54Z) occupy 1717–2066 s (cohort median
2022 s, mean 1954.5 s), with a 418 s gap between 1299 s and 1717 s that no
seat occupies. The commits are likewise ordered: positions 1–15 are the
fill23 commits (04:25:33Z–04:26:43Z) and positions 16–25 the fill22b commits
(04:26:52Z–04:27:23Z). That pattern is the pass timetable showing through
twice over: latency ≈ (pass start − READY second) + offset, so a seat READY
at 04:09Z waits ~16 min for a pass that starts 04:25:33Z regardless of
anything the seat does after READY, and pooled statistics over the union of
the two READY cohorts mix two different waits into one meaningless centre.
Git36 sitting 504 s below the pooled median is a cohort artefact, not a seat
trait — and, read inside its own cohort, git36 (1260 s) sits 66 s above the
fill22b median 1194 s, the opposite sign. This breaks the run of the four
previous audits of this seat, where its land leg tracked its wave median
within 40 s every time (1054 s vs 1053 s in wave241, 1781 s vs 1780 s in
wave249, 799 s vs 839 s in wave252, 2135 s vs 2129.5 s in wave256): the
median-tracking was itself a unimodal-wave artefact, and wave259 is the
first audited wave where THIS seat's cohort split decides the reading.

## Findings

**F1 — The landing is identity-measured, and the recipe is durable.**
Exactly one main-line commit names row `t_2612130357194f5aeb` (`bf40ec7`),
it adds exactly one file (481 lines, the audited artefact), its blob
`31fc890` is byte-identical to HEAD's and main's copy, it is an ancestor of
HEAD, and no later commit touches the path (E7/E13). Row-grep + path + blob
equality recovers the landing from any later clone, with no board access
needed — the same recipe the artefact itself proved in wave256.

**F2 — The audited auditor's CHECK claims survive a re-run on its landed
blob.** Grep reproduces its claimed 49 exactly and freshness reproduces
`dated=14 oldest=2026-12-09 reference=2026-12-13` exactly (E14). Its suite
figure (5093 passed) stands as labelled history from its checker on its
branch state; this row re-runs the suite on its own branch (CHECK below)
and does not re-assert the old number.

**F3 — The ephemeral-sha posture flips shape again; the verdict does not
move.** The wave256 payload's READY block names `ce0520233bc7`
(`studies/git36-wave256-landing-1212.md:464`). In this clone on 2026-12-13
that object is not valid at all (E6, `cat-file`/`rev-parse` rc=128) — the
vanished shape again, after the wave256 audit measured its own subject's
named sha `1591c5977376` as valid-but-not-an-ancestor in its clone. Nor is
clone retention stable: `1591c5977376` itself returns rc=128 in this clone,
so the rc=0 the wave256 audit recorded was a property of that clone's
retained burst objects, not of the sha. The hub READY form is
`READY <branch> <sha[:12]>` posted by the supervisor after a green pytest
(`burst/supervisor.py:537-538`), so every studies row mints such a sha by
construction. Validity in one clone is accident twice over (which clone,
and whether it retained the branch); the squash recipe in F1 is the only
identity that persists, and the READY sha must be carried as A-tier
branch-time evidence, never as a pointer.

**F4 — First-try at every level the clone can see.** One main-line commit
names the row, no later touch of the path, payload scope met (one file,
+481), both re-runnable CHECK claims reproduce (E13/E14), and this brief
names no remainder for git36 (E13). The branch-side commits behind the
named sha `ce0520233bc7` are not objects in this clone (E6), so no
branch-side FIX round is visible here either way; at commit and brief level
there is no FIX evidence, and the land gate would have held the row on any
FIX after READY (`superleader/land_gate.py:110-119`).

**F5 — The published chain resolution still did not improve, but coverage
did.** Five audits of this seat running, the brief still publishes only the
combined SEEN+READY second for git36: claim, BURST-404, pulse, BRIEF-MIRROR
and the artefact's own second are n/p (E2-E5). What did change is the
short-form tail: all 25 of 25 seats this wave publish a combined second,
where wave256 published 20 of 22 (git4 none, git37 SEEN-only). The 739 s
stall therefore still cannot be split into board-silence vs seat-work.
(A studies row cannot implement board ingest; the split-second meter
belongs to a builder row, which is why it is ranked, not claimed fixed,
below.)

**F6 — The land leg is the pass's timetable, and this wave it is bimodal.**
READY→LANDED 1260 s decomposes into 1044 s of seat wait for a pass that
started at 04:25:33Z plus a 216 s note offset (E9-E11). Across the wave the
latency band splits into the two SEEN cohorts with a 418 s empty gap between
them (band table above): the pooled median 1764 s is a fill23 seat's value,
the pooled mean 1657.8 s is a value no seat had, and git36 reads 504 s below
the pooled median but 66 s above its own cohort's median. Optimising
post-SEEN handling for this seat could recover at most the offset; the wait
belongs to the lander's schedule and the READY cohort's distance from the
pass start. Any audit that pools a bimodal band into one median will invent
a seat signal that is exactly the cohort gap.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today, no
new cap added), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Quote durable identity only: the landed sha recovered by row-grep + path + blob equality, and label any pre-landing agent sha as ephemeral A-evidence even when the current clone happens to retain it — validity is clone-relative, ancestry is the test, and this wave's re-check shows retention itself flipping (E6). Measured here a fifth audit running on one seat: the artefact's named sha `ce0520233bc7` is not a valid object in this clone (rc=128), and its predecessor `1591c5977376` — valid (rc=0) in the wave256 author's clone — is also rc=128 here, while `bf40ec7` + blob `31fc890` = HEAD recovers the landing exactly (E7/F1) | 5 | 5 | 5 | **5.00** |
| 2 | Split every latency band by READY cohort before pooling: report per-cohort medians whenever the sorted band shows a gap, and never read a pooled median/mean as a seat signal. Measured here: pooled median 1764 s and mean 1657.8 s over a bimodal 25-seat band (418 s empty gap) put git36 504 s below centre, while its fill22b cohort median puts it 66 s above centre — the sign flips with the pooling choice (F6) | 5 | 5 | 4 | **4.70** |
| 3 | Publish the chain seconds separately (claim, pulse, SEEN pytest, READY) at ingest, instead of one combined SEEN+READY second — carrying the wave231/wave241/wave249/wave252/wave256 winner forward, since it is still n/p here. Measured here: E2-E5 are n/p, so git36's 739 s stall (36.97% of service) still cannot be split into board-silence vs seat-work at all; coverage improved (25 of 25 combined seconds published this wave vs 20 of 22 in wave256) but resolution did not | 5 | 4 | 5 | **4.70** |
| 4 | In every audit, re-run the audited payload's named CHECKs on its landed blob and label suite figures as branch-state history. Measured here: grep 49 and freshness dated=14 reproduce exactly (E14), the 5093 suite figure does not transfer across branch states and is quoted, not re-asserted | 4 | 5 | 4 | **4.30** |
| 5 | Decompose seat-zero epochs into refill + service + idle-at-probe before blaming any leg. Measured here: 495 + 1999 + 685 = 3179 s at 62.88% service; service across five audits ran 7848 s → 4853 s → 2019 s → 3389 s → 1999 s while stall share fell 86.57% → 63.30% → 60.43% → 37.00% → 36.97% — the two series move on different clocks (pass timetable vs pickup vs probe timetable), and pooling them hides all three | 3 | 5 | 4 | **3.90** |

**Winner: rule 1 (5.00). DO THIS FIRST:** in every study and READY-adjacent
record, carry the landed identity by the F1 recipe (row-grep → commit →
path stat → blob = HEAD, ancestor check) and mark any agent-side
pre-landing sha as A-tier ephemeral. The evidence is now five audits deep
on this one seat, and this audit refines it a third way: `7a06d04b2981`,
`0475f43ee6dd` and `77d8d9bd87d5` vanished in their checking clones,
`1591c5977376` was retained-but-not-ancestor in one clone and vanished in
this one, and `ce0520233bc7` vanished outright — retention is a property of
the checking clone, tested twice and flipped once, so the only stable
predicate is the squash recipe (`bffab25`, `d699012`, `c4e091a`, `d5f850c`,
now `bf40ec7`) recoverable from any later clone (E6/E7, F3).

Rules 2 and 3 tie at 4.70; rule 2 is ranked first because it costs a studies
row nothing (it is a reporting split over seconds the brief already
publishes) while rule 3 needs a builder row at ingest (F5). Rule 2 is this
audit's new lesson (F6): the pass timetable is read per cohort or it is
misread as seat performance. Rule 3 is the predecessor audits' winner,
still unimplemented at brief resolution: the board keeps note seconds
hub-side and `notes_of` drops them in-tree
(`burst/supervisor.py:102-106`), so the split belongs at ingest in a
builder row, not in a study. Rule 4 is this audit's re-run discipline
applied to the auditor (F2). Rule 5 keeps the epoch arithmetic honest so
the stall-share plateau (37.00% → 36.97%) stays visible instead of averaged
away.

First executable step (this cycle, no behaviour change in a studies row): a
future builder row adds, at ingest, per-note `at` seconds for claim / pulse
/ SEEN-pytest / READY, with fixtures from this row (filed 03:57:19Z →
SEEN+READY 04:09:38Z with all internal splits n/p, E2-E5), from the wave256
row (filed 02:52:35Z → SEEN+READY 03:13:29Z, same n/p splits), and from
wave256's short-form seats (git4: no second published; git37: SEEN-only
03:13:18Z), plus a red-first test that fails when a brief publishes a
combined SEEN+READY second with no split. The same row may adopt rule 1's
identity recipe and rule 2's per-cohort band table in study templates, with
`bf40ec7`/`31fc890`, the flipped-retention pair
(`1591c5977376` rc=0 in one clone / rc=128 here; `ce0520233bc7` rc=128
here), and this wave's two cohort medians (1194 s fill22b, 2022 s fill23, gap
418 s) as its fixtures.

## Sources

All rows dated; age class per this file's thresholds (tool ≤60 d, method
≤2 y from the 2026-12-13 study date; proven math flagged below, not
counted). In-threshold dated sources: 9. Reference date: the
`Study date:` line above.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill25 allocation: SEEN+READY 04:09:38Z, LANDED 04:30:38Z, the other twenty-four seats' seconds, probes 04:42:03Z / 04:44:14Z OPEN=0, scoped landed ≥1229, open≥50 / every-seat≥1) | 2026-12-13 | row t_2612130447381f9719 | tool, ≤60 d |
| 2 | Git measurements this run: landed commit `bf40ec7` (committer 2026-12-13T04:27:02Z, parent `66df483`, child `050ff9d`, 1 file +481−0), blob `31fc890` = HEAD's copy, ancestor rc=0, later-touch empty, one main-line commit naming the row and each of the other 24 allocated rows; twenty-five-commit pass 04:25:33Z–04:27:23Z; `ce0520233bc7` and `1591c5977376` both not valid objects here (rc=128) | 2026-12-13 | `git show -s`, `git show --stat`, `git rev-parse`, `git merge-base`, `git log --grep`, `git cat-file -t` (this run) | tool, ≤60 d |
| 3 | The audited artefact: its header clocks, CHECK claims (grep 49, freshness dated=14, suite 5093), date-only READY block naming `ce0520233bc7`, previous-row LANDED 2026-12-13T03:49:04Z carried at its lines 8,161 | 2026-12-13 | studies/git36-wave256-landing-1212.md:5,8,161,464-467 | tool, ≤60 d |
| 4 | Re-run of the artefact's named CHECKs on its landed blob this run: grep = 49 (claimed 49); freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` (claimed 14) | 2026-12-13 | this run (`grep -cE`, `python3 tools/study_freshness_check.py`) | tool, ≤60 d |
| 5 | The supervisor's routes: `notes_of` drops the note `at`, and SEEN-then-READY are posted only after a green pytest on the pushed branch | 2026-12-13 (code read) | burst/supervisor.py:102-106,537-538 | tool, ≤60 d |
| 6 | The land gate's decision set (newest READY, FIX-after-READY hold, sha-prefix match): it consumes hub notes, never artefact stamps | 2026-12-13 (code read) | superleader/land_gate.py:110-119 | tool, ≤60 d |
| 7 | The freshness rule this file is judged by (tool ≤60 d, method ≤2 y; reference date from the `Study date:` line) | 2026-12-13 (code read) | tools/study_freshness_check.py:5-6,30,73-77 | tool, ≤60 d |
| 8 | The kit rules this row operationalizes: FIRST-GO STUDY note before first edit; fill idle agents and open rows now (H01) | 2026-12-13 (code read) | burst/KIT_PREAMBLE.txt:17,19 | method, ≤2 y |
| 9 | This seat's previous audited splits (wave256-audited: service 3389 s, stall 37.00%, land leg 2135 s; wave252: service 2019 s, stall 60.43%; wave249: service 4853 s, stall 63.30%; wave241: service 7848 s, stall 86.57%) and the winner rule this row carries forward for a sixth time | 2026-12-13 | studies/git36-wave256-landing-1212.md:188-199,314-351 | method, ≤2 y |

Dated sources inside their class: S1-S9 = 9. Interval, subtraction, share,
median, mean, cohort and epoch arithmetic over the dated G+B+A clocks above
is proven math, flagged here and excluded from that count. Claim, pulse,
mirror and SEEN/READY split seconds are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the claim / pulse / SEEN / READY split seconds,
  E2-E5 stop being n/p, F5 is superseded, and rule 3's fixture values here
  (all n/p) are replaced — the B-combined legs (E9, E12) are unaffected.
- If clone retention of burst branch objects changes again (a fetch, a
  prune), E6's rc=128 for `ce0520233bc7` (and the re-measured rc=128 for
  `1591c5977376`) becomes clone-relative history; F3's verdict does not
  depend on it, since validity in ANY single clone already fails the
  durability test that non-recoverability by row-grep recipe passes.
- If a FIX round for the audited row is later found hub-side, F4 weakens to
  "first-try at commit level, unverified hub-side"; it would appear as a
  second main-line commit naming the row (E13) or a FIX note in a hub
  export, and the land gate (S6) would have held the landing on it.
- If the hub recounts any wave259 SEEN or LANDED second, the band
  statistics in the wave section are recomputed, not patched; git36's own
  B cells are superseded only by a hub recount of its two seconds. The
  cohort split (F6) is robust to small recounts — the 418 s gap would need
  a >418 s correction to close — but the exact medians would move.
- The previous LANDED note (E15) is carried by the artefact, not
  re-observed at the hub; if the hub disagrees, the epoch decomposition is
  recomputed from the hub's value.
- This file audits study rows, not code behaviour; if a later audit lands
  a second copy of this slug from another row, this file is the stand-down
  loser and writes nothing more.

## CHECK output (measured 2026-12-13; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave259-landing-1212.md` → 47 lines (≥5 required; the
  evidence and source tables carry 9 dated source rows).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git36-wave259-landing-1212.md` → exit 0, no STALE line
  (`dated=14 oldest=2026-12-09 reference=2026-12-13`).
- Audited payload's own CHECK re-run (E14): `grep -cE` = 49 = its claimed
  49; freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` = its
  claimed 14.
- Ghost/identity checks (E6/E7/E13): artefact sha `ce0520233bc7` is not a
  valid object here (`git cat-file -t` rc=128), and neither is its
  predecessor `1591c5977376` on re-check (rc=128 here, rc=0 in the wave256
  author's clone); landed commit `bf40ec7` blob `31fc890` = HEAD, ancestor
  rc=0, later-touch empty; exactly 1 main-line commit naming the audited
  row, and exactly 1 for each of the other 24 allocated rows.
- Derived-number audit (stdlib, this run): hub READY→LANDED 1260 s; offset
  216 s; seat wait 1044 s; row service 1999 s; pre-SEEN stall 739 s
  (36.97% of service); epoch 495+1999+685 = 3179 s, service share 62.88%;
  refill 495 s; probe2→this-row 204 s; wave commit span 110 s, note span
  73 s over twenty-five allocated commits; READY→LANDED band over 25
  published seats [1163 s, 2066 s] bimodal — fill22b cohort (10) median
  1194 s, fill23 cohort (15) median 2022 s, gap 418 s, pooled median 1764 s,
  pooled mean 1657.8 s, git36 rank 8 of 25 pooled and 8 of 10 in cohort
  (+66 s vs cohort median, −504 s vs pooled median). All match the tables
  above.
- Full suite: `python3 -m pytest -q` → `5093 passed, 4 skipped, 312 xfailed`,
  exit 0 (checker sub-agent, this run, on the fill-commit state; the
  commits after it only fill these measured numbers into this same file).

## Row note (for row t_2612130447381f9719)

Stand-down (Done-when 0): checked 2026-12-13 before the first edit — the
slug is absent from the tree and from every ref; no sibling row landed it
first. The brief was fully readable (no BRIEF-MIRROR), and the audited
row's fill22b origin is not on the 404-mirror list, so this row neither
waited nor rebuilt a brief. Only this one studies file is added by this
row; the pre-existing unstaged harness `opencode.json` edit is untouched
and unstaged per the Scope note.

Chain in one line: filed 2026-12-13T03:57:19Z → (claim / BURST-404 /
pulse / mirror seconds n/p, E2-E3) → artefact date-only stamp 2026-12-13
(A, E4) → hub SEEN+READY 2026-12-13T04:09:38Z (B, combined second) →
landed commit `bf40ec7` 04:27:02Z, position 18 of the twenty-five allocated
commits in the 110 s pass → LANDED note 04:30:38Z → probes 04:42:03Z /
04:44:14Z OPEN=0 → this row filed 04:47:38Z. Stall 739 s = 36.97% of the
1999 s service; hub land 1260 s (1044 s seat wait + 216 s offset), rank 8 of
25 pooled but +66 s above its fill22b cohort median 1194 s across a 418 s
bimodal gap; epoch 3179 s at 62.88% service; first-try; the artefact's
named sha `ce0520233bc7` is not a valid object in this clone (rc=128) —
the ephemeral-sha finding in its first shape again, and its predecessor's
clone-retained validity does not reproduce here either.

Lesson ranked 1st: quote durable identity only — landed commit recovered by
row-grep + path + blob equality — and label pre-landing agent shas
ephemeral even when a clone retains them, because retention flips between
clones (`1591c5977376`: rc=0 in the wave256 author's clone, rc=128 here;
`ce0520233bc7`: rc=128 here); the hub READY form (`burst/supervisor.py:537-538`)
guarantees every row mints such a sha. Lesson ranked 2nd (tied 4.70, ranked
first on cost): split latency bands by READY cohort before pooling — this
wave's pooled median misreads git36 by the whole 418 s cohort gap.

READY note (for row t_2612130447381f9719):

```
READY burst/t_2612130447381f9719 7b66a710ffa7
SEEN: grep -cE date = 47; freshness exit 0 (no STALE, dated=14);
      pytest full suite green 5093 passed 4 skipped 312 xfailed (checker, this run); landing bf40ec7 blob 31fc890 == HEAD;
      wave pass 25 allocated commits 110 s, epoch 3179 s at 62.88% service, land 1260 s = cohort median 1194 s +66 s (pooled median 1764 s across a 418 s bimodal gap)
```

READY record: the sha above is recorded from the live first commit carrying
this file (`git cat-file -t` verified at placement time; later commits on
this branch only refine this same file in place). Posting the note is
lead-side (the board transport is network-only and this environment allows
no network call), so the note is written here verbatim rather than claimed
as posted — the same practice the audited payload recorded at its lines
470-476.

## FILES

`studies/git36-wave259-landing-1212.md` (new file; only file changed on
this branch)
