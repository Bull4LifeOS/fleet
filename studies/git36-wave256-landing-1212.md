# git36 audits its own auditor a fourth time: row t_261213025235a2ebb0 done 2026-12-13T03:49:04Z as squash d5f850c at 2026-12-13T03:44:35Z, position 6 of 22 allocated squashes in the 306 s wave256 commit pass — READY→LANDED 2135 s, 5.5 s above the 20-seat median 2129.5 s, first-try, its CHECK claims reproduce exactly on the landed blob, and its named READY sha 1591c5977376 is this time a valid object in this clone yet still not an ancestor of HEAD

Slug: `git36-wave256-landing-1212` · Seat: git36
Study date: 2026-12-13
This (fill22b, cycle256) row: `t_2612130357194f5aeb`, filed 2026-12-13T03:57:19Z (row-id decode)
Audited row: `t_261213025235a2ebb0` (git36, fill15, cycle252), artefact
`studies/git36-wave252-landing-1212.md` (+456 lines), landed commit `d5f850c`
at 2026-12-13T03:44:35Z, LANDED note (done_at) 2026-12-13T03:49:04Z per brief.

FILES: `studies/git36-wave256-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (observed `git status --short` 2026-12-13: ` M opencode.json`).
It is not row work, is not staged, and is not committed by this row; the same
in-tree precedent is recorded at `studies/git36-wave252-landing-1212.md:12-17`.
This row stages only its one studies file, so `git diff --cached --name-only`
lists exactly that path.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check
(`burst/KIT_PREAMBLE.txt:17`); it is absent in this checkout (re-measured
2026-12-13: `ls tools/test_study_door.py` fails). The same absence is
recorded in-tree at `studies/git36-wave252-landing-1212.md:21-27`. Per that
precedent this note ships inside the deliverable; no claim is made that the
named door test passes.

- **ASKS:** audit git36's just-landed row `t_261213025235a2ebb0` — its note
  chain (claim/BURST-404 → BRIEF-MIRROR/AGENT-PULSE → SEEN pytest line →
  READY at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try vs
  FIX-rounds — and place it in the wave256 pass its brief names (twenty-two
  rows swept, done_at 03:48:52Z–03:50:09Z, leader probes 2026-12-13T03:51:09Z /
  03:54:02Z OPEN=0, identical zero-set). ≥5 dated sources, ranked fleet
  lesson with the do-first rule first; freeze times stated; never invent a
  number (row `t_2612130357194f5aeb` intent + Done-when 0-3).
- **BEST:** this seat's own predecessor audit
  `studies/git36-wave252-landing-1212.md` — the audited artefact itself, so
  auditing the auditor is now four deep on one seat — and its predecessors
  (same skeleton). Tiers G/B/A/D/n/p are kept because this row's published
  clocks mix git committer seconds (G) with hub seconds (B), so pooling them
  would invent a latency. What is new here and owned by this file: (1) the
  wave252 payload's named READY sha (`1591c5977376`) is re-checked in git
  and this time is a valid object in this clone — yet not an ancestor of
  HEAD — so the ephemeral-sha finding changes form (clone-retained, not
  vanished) while the durable-identity rule survives unchanged; (2) the
  wave256 pass is replayed from row-greps for all twenty-two allocated rows
  and git36 is placed by both clocks (commit position 6/22 among allocated
  squashes, READY→LANDED rank 14/20 ascending, 5.5 s above the median);
  (3) the stall share is tracked across four audits of this seat
  (86.57% → 63.30% → 60.43% → 37.00%).
- **DATA:** brief clocks (B): hub SEEN+READY 2026-12-13T03:13:29Z, LANDED
  note 03:49:04Z, the other twenty-one seats' done seconds and published
  SEEN+READY seconds (20 of 22 publish a combined second in this brief:
  git4 publishes none, git37 publishes SEEN only at 03:13:18Z), probes
  03:51:09Z / 03:54:02Z OPEN=0, scoped landed ≥1192 (cycle256), open≥50 /
  every-seat≥1 restore targets. Git this run (G): landed commit `d5f850c`
  committer clock, parent/child, per-file stat, blob equality with HEAD,
  ancestor and later-touch checks, one main-line commit per allocated row
  for all twenty-two seats, the twenty-two-commit pass span, and the
  validity/ancestry check on the artefact-named sha `1591c5977376`.
  Artefact-stated (A): the payload's CHECK claims (grep 47, freshness
  dated=14, suite 5093), its date-only READY block, and its filing decode.
  Arithmetic recomputed this session with stdlib `datetime`; each result
  appears in the tables, none rests on an unpublished second.
- **PLAN:** (1) stand-down check (Done-when 0) before the first edit — done:
  the slug is absent from the tree and from every ref this run; (2) replay
  the audited landing in git and place it in the twenty-two-commit pass;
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
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave256-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched and unstaged, per the
  Scope note).

Stand-down (Done-when 0), checked 2026-12-13 before writing —
`studies/git36-wave256-landing-1212.md` is absent and
`git log --all -- studies/git36-wave256-landing-1212.md` is empty, so no
sibling row landed this slug first and this row writes it. The brief is
fully readable (no BRIEF-MIRROR wait needed); the audited row is a fill15
row, not a 404-mirror row, so no wait and no rebuilt brief is recorded.

## Question

The wave256 lander swept twenty-two rows and zeroed twenty-two seats. For
git36's row — filed 2026-12-13T02:52:35Z, hub SEEN+READY 03:13:29Z, landed
commit 03:44:35Z, LANDED note 03:49:04Z — what chain can honestly be
reconstructed from the brief and this clone, does the artefact's own audit
(the wave252 study) survive a re-run down to its named sha, was the row
first-try, where does its 2135 s READY→LANDED sit inside its wave, and what
must the fleet do first so the next audit's identity claims are durable
rather than ephemeral?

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

- Audited row: filed 2026-12-13T02:52:35Z (D, row-id decode
  `261213025235`, corroborated at `studies/git36-wave252-landing-1212.md:5`);
  hub SEEN+READY 2026-12-13T03:13:29Z (B); landed commit 03:44:35Z (G);
  LANDED note 03:49:04Z (B). Claim, BURST-404, pulse and artefact seconds:
  n/p in both tiers (E2-E4).
- Wave256: the twenty-two allocated main-line commits
  2026-12-13T03:41:50Z–03:46:56Z (G), span 306 s; LANDED notes
  03:48:52Z–03:50:09Z (B), span 77 s. Only 20 of the 22 seats publish a
  combined SEEN+READY second in this brief (git4 none, git37 SEEN only), so
  the latency band denominator is 20, declared wherever used.
- Seat context: git36's previous LANDED note 2026-12-13T02:44:14Z (B-text,
  carried at `studies/git36-wave252-landing-1212.md:8`); zeroing leader
  probes 2026-12-13T03:51:09Z and 03:54:02Z OPEN=0 (B, this brief); this
  row filed 2026-12-13T03:57:19Z (D).
- Cycle256 context (B, context only, never recomputed): scoped landed ≥1192;
  the restore targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-13, UTC; provenance per cell)

Tiers: **G** measured in git this run; **B** brief/hub-stated; **A**
artefact-stated; **D** derived this run by subtraction / row-id decode;
**B-text** quoted by a landed artefact; **n/p** not published.

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_261213025235a2ebb0` filed (row-id encoding `261213025235`) | 2026-12-13T02:52:35Z | D (id decode; corroborated by the artefact's own header, `studies/git36-wave252-landing-1212.md:5`) |
| E2 | Row claim instant | n/p | hub-side; the clone holds no board event log, and `notes_of` drops the note `at` in-tree (`burst/supervisor.py:102-106`, code read this run) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds | n/p | this brief publishes none for this row: its allocation line carries only SEEN+READY and done seconds (B-negative) |
| E4 | Artefact-internal READY stamp | date 2026-12-13 only; second n/p; named sha `1591c5977376` | A (`studies/git36-wave252-landing-1212.md:439` READY block names the sha; its CHECK block is stamped by date) |
| E5 | Hub SEEN + READY (todo) | 2026-12-13T03:13:29Z | B (this brief allocation). The SEEN pytest line and the READY note are posted as separate notes by the supervisor (`burst/supervisor.py:537-538`); their individual seconds are n/p, only the combined second is published |
| E6 | Artefact-named READY sha `1591c5977376` checked in git | valid object in this clone (`git cat-file -t` rc=0), branch commits 2026-12-13T03:08:10Z (`1591c59`) and 03:08:22Z (`6c73f54` CHECK-fill); **not** an ancestor of HEAD (`git merge-base --is-ancestor` rc=1) | G (this run) against A at `studies/git36-wave252-landing-1212.md:439,445-447` |
| E7 | Landed commit `d5f850c7e54ae98a50099e49643104484aa05698`: parent `ffa2d2e094b6e7731e31ddbfdaa94e41f722079e` (git18, 03:44:11Z), child `8d0f0f382812ef77f014181c7bffa9e1541978c6` (git3-wave249, 03:44:59Z), 1 file / +456−0 (`studies/git36-wave252-landing-1212.md`), blob `a59915e0c46f0c2527a8d174de25ac642851ce18` byte-identical to HEAD's copy, ancestor of HEAD | committer 2026-12-12T22:44:35−05:00 = 2026-12-13T03:44:35Z | G (`git show -s/--stat`, `git rev-parse`, `git merge-base --is-ancestor` rc=0, `git log d5f850c..HEAD -- <path>` empty) |
| E8 | LANDED note (done_at) | 2026-12-13T03:49:04Z | B (this brief allocation) |
| E9 | Hub READY→LANDED latency (E5→E8) | 2135 s = 35m35s | D (B+B) |
| E10 | Landed-commit→LANDED-note offset (E7→E8) | 269 s | D (G+B) |
| E11 | Hub SEEN→landed commit (E5→E7) | 1866 s = 31m06s | D (B+G) |
| E12 | Row service, filed→LANDED (E1→E8); filed→SEEN stall (E1→E5) | 3389 s = 56m29s; stall 1254 s = 20m54s = 37.00% of service | D (D+B) |
| E13 | Second main-line commit naming the row, or a FIX note against it | none — `git log --grep t_261213025235a2ebb0 HEAD` = 1 commit (`d5f850c`); branch-side commits `1591c59`+`6c73f54` are the pre-squash CHECK-fill pair, not a FIX round; this brief names no pending remainder for git36; all 22 allocated rows show exactly 1 main-line commit each | G + B |
| E14 | Re-run of the artefact's own named CHECKs on its landed blob (blob = HEAD's copy, E7): its READY claims grep = 47, freshness `dated=14 oldest=2026-12-09 reference=2026-12-13`, suite 5093 passed | grep measured 47; freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` — both reproduce exactly; the suite figure is quoted history from its checker, not re-asserted here | G (this run, 2026-12-13) against A claims at `studies/git36-wave252-landing-1212.md:439-442` |
| E15 | git36's previous LANDED note (wave249 row) | 2026-12-13T02:44:14Z | B-text (`studies/git36-wave252-landing-1212.md:8`) |
| E16 | Zeroing leader probes; this row filed | 2026-12-13T03:51:09Z and 03:54:02Z OPEN=0 identical (B); this row 03:57:19Z (D) | B + D (id decode `261213035719`) |
| E17 | Cycle256 context: scoped landed ≥1192; open ≥50 / every-seat ≥1 restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E5, E7, E8, E15, E16)

| Leg | From → To | Seconds | Reading | Provenance |
|---|---|---:|---|---|
| previous LANDED note → audited row filed | 2026-12-13T02:44:14Z → 02:52:35Z | 501 | refill reaction | D (B-text+D) |
| filed → pulse / claim / mirror | → n/p (E2, E3) | — | unpublished split inside the stall | — |
| filed → hub SEEN+READY (stall) | 02:52:35Z → 03:13:29Z | **1254 = 20m54s** | pickup stall, 37.00% of service | D (D+B) |
| hub SEEN+READY → landed commit | 03:13:29Z → 03:44:35Z | **1866 = 31m06s** | seat-side wait for the lander's pass | D (B+G) |
| landed commit → LANDED note | 03:44:35Z → 03:49:04Z | 269 s | lander per-row offset | D (G+B) |
| **hub READY → LANDED (the brief's latency)** | 03:13:29Z → 03:49:04Z | **2135 s = 35m35s** | 1254 s of pre-SEEN stall excluded | D (B+B) |
| artefact READY → anything | date only (E4) | — | no A second exists; no leg computed | — |
| **row service (filed → LANDED note)** | 02:52:35Z → 03:49:04Z | **3389 s = 56m29s** | the leg the seat owns | D (D+B) |
| LANDED note → zeroing probe 1 | 03:49:04Z → 03:51:09Z | 125 | idle-at-probe | D (B+B) |
| probe 2 → this row filed | 03:54:02Z → 03:57:19Z | 197 | refill reaction after the wave | D (B+D) |
| **seat-zero epoch** (previous LANDED → probe 1) | 2026-12-13T02:44:14Z → 03:51:09Z | **4015 s = 66m55s** | 501 + 3389 + 125 = 4015, exact | D |

Inside the 4015 s epoch: row service 3389 s = **84.41%**, reactive legs
626 s = 15.59% (refill 501 s + idle-at-probe 125 s). Inside row service the
pre-SEEN stall is 1254 s = **37.00%**, and the hub READY→LANDED land leg is
2135 s = 63.00% (D). Against this seat's three previous audited rows
(wave241: service 7848 s, stall 86.57%; wave249: service 4853 s, stall
63.30%; wave252: service 2019 s, stall 60.43%,
`studies/git36-wave252-landing-1212.md:183-193`): the stall share fell again,
to the seat's best audited split by a wide margin, while absolute service
rose 1370 s because this wave's commit pass (03:41:50Z–03:46:56Z) sat
~28 min after the READY cluster (~03:13Z) instead of ~10 min after it in
wave252. The share improvement and the absolute regression are both the
pass's timetable, read on two different legs.

## Wave256 — git36's place in the twenty-two-commit pass (G joined to B)

All twenty-two allocated rows have exactly one main-line commit naming them
(G, row-grep each, this run). Their committer clocks run
2026-12-13T03:41:50Z (git26, `6d0fb38`) → 03:46:56Z (git4, `c4dedcc`), span
306 s; git36's squash `d5f850c` at 03:44:35Z is position 6 of 22
chronologically among the allocated squashes (its git parent is git18's
`ffa2d2e`, its git child is git3-wave249's `8d0f0f3`, a non-allocated row
interleaved in the same pass — position is claimed among the 22 allocated
squashes only, never as pass contiguity). The twenty-two LANDED notes span
77 s (03:48:52Z–03:50:09Z, B). Commit→note offsets at the ends and at git36:
git26 422 s, **git36 269 s**, git4 193 s (D) — commits first, notes after,
offset shrinking across the pass, the same shape wave252 showed.

READY→LANDED for the twenty seats whose combined SEEN+READY second this
brief publishes, recomputed D from the brief's B seconds (git4 publishes no
second and git37 publishes SEEN only — 03:13:18Z, READY second n/p — so
both are excluded from the band and flagged, never silently pooled):

| Statistic | Seconds | Seat(s) |
|---|---:|---|
| minimum | 1637 | git11 (SEEN+READY 03:22:49Z, the wave's latest published) |
| median (20 published) | 2129.5 | mean of the middle pair 2129 s / 2130 s |
| **git36** | **2135** | **rank 14 of 20 ascending; 5.5 s above the median** |
| mean (20 published) | 2044.7 | pulled down by the five early-tail seats |
| maximum | 2153 | git26 (SEEN+READY 03:12:59Z, the wave's earliest published) |

Sorted band (D): 1637, 1739, 1819, 1849, 1980, 2061, 2075, 2081, 2126, 2129,
2130, 2131, 2134, **2135 (git36)**, 2140, 2140, 2141, 2146, 2147, 2153.
Fifteen of twenty published seats land inside [2061 s, 2153 s]; the five
below it (git11 1637 s, git7 1739 s, git22 1819 s, git44 1849 s, git34
1980 s) are exactly the seats whose published SEEN+READY seconds sit latest
(03:16:49Z–03:22:49Z). That pattern is the pass timetable showing through:
latency ≈ (pass start − READY second) + offset, so a seat READY at 03:13Z
waits ~28 min for a pass that starts 03:41:50Z regardless of anything the
seat does after READY. Git36 sitting 5.5 s above its wave median is a
queue-position artefact, not a seat trait — the fourth audit running in
which this seat's land leg tracks its wave median (1054 s vs 1053 s in
wave241, 1781 s vs 1780 s in wave249, 799 s vs 839 s in wave252, now
2135 s vs 2129.5 s).

## Findings

**F1 — The landing is identity-measured, and the recipe is durable.**
Exactly one main-line commit names row `t_261213025235a2ebb0` (`d5f850c`),
it adds exactly one file (456 lines, the audited artefact), its blob
`a59915e0` is byte-identical to HEAD's copy, it is an ancestor of HEAD, and
no later commit touches the path (E7/E13). Row-grep + path + blob equality
recovers the squash from any later clone, with no board access needed — the
same recipe the artefact itself proved in wave252.

**F2 — The audited auditor's CHECK claims survive a re-run on its landed
blob.** Grep reproduces its claimed 47 exactly and freshness reproduces
`dated=14 oldest=2026-12-09 reference=2026-12-13` exactly (E14). Its suite
figure (5093 passed) stands as labelled history from its checker on its
branch state; this row re-runs the suite on its own branch (CHECK below)
and does not re-assert the old number.

**F3 — The ephemeral-sha posture changes form but not verdict.** The
wave252 payload's READY block names `1591c5977376`
(`studies/git36-wave252-landing-1212.md:439`), recorded from its live first
commit (`:445-447`). In this clone on 2026-12-13 that object is valid
(E6, G rc=0) — unlike the three predecessor named shas in this lineage
(`7a06d04b2981`, `0475f43ee6dd`, `77d8d9bd87d5`), each found not a valid
object in the clone that audited it. The difference is clone retention of
burst branch objects, not durability: `1591c59` is still not an ancestor of
HEAD (E6, rc=1), so it cannot be reached from the landed line by any
mainline walk, and it will vanish from any clone that does not retain the
branch. The hub READY form is `READY <branch> <sha[:12]>` posted by the
supervisor after a green pytest (`burst/supervisor.py:537-538`), so every
studies row mints such a sha by construction. Validity in one clone is
accident; the squash recipe in F1 is the only identity that persists, and
the READY sha must be carried as A-tier branch-time evidence, never as a
pointer.

**F4 — First-try at every level the clone can see.** One main-line commit
names the row, no later touch of the path, payload scope met (one file,
+456), both re-runnable CHECK claims reproduce (E13/E14), and this brief
names no remainder for git36 (E13). The branch's second commit (`6c73f54`,
"fill measured CHECK numbers", 12 s after the first) is the normal
pre-READY CHECK-fill step this lineage has always done, not a FIX round:
no FIX note exists for git36's row at commit or brief level, and the land
gate would have held the row on any FIX after READY
(`superleader/land_gate.py:110-119`).

**F5 — The published chain resolution still did not improve, but the stall
did.** Four audits of this seat running, the brief still publishes only the
combined SEEN+READY second for git36: claim, BURST-404, pulse, BRIEF-MIRROR
and the artefact's own second are n/p (E2-E5), and two of twenty-two seats
this wave publish less than a combined second at all (git4 none, git37
SEEN-only). The 1254 s stall therefore still cannot be split into
board-silence vs seat-work. What did change is the split itself: stall
share 37.00% of service is this seat's best audited figure (86.57% →
63.30% → 60.43% → 37.00%), and the epoch decomposed cleanly (501 + 3389 +
125 = 4015 s at 84.41% service). (A studies row cannot implement board
ingest; the split-second meter belongs to a builder row, which is why it
is ranked, not claimed fixed, below.)

**F6 — The land leg is the pass's timetable, twice over.** READY→LANDED
2135 s decomposes into 1866 s of seat wait for a pass that started at
03:41:50Z plus a 269 s note offset (E9-E11). Across the wave, the five
shortest latencies are the five latest READY seconds (band table above):
the pass starts at a fixed clock time, so latency is mostly (pass start −
READY) and carries almost no seat signal. Optimising post-SEEN handling
for this seat could recover at most the offset; the wait belongs to the
lander's schedule — and lengths with the wave, which is why service rose
1370 s over wave252 while the stall share improved.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today, no
new cap added), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Quote durable identity only: the squash sha recovered by row-grep + path + blob equality, and label any pre-squash agent sha as ephemeral A-evidence even when the current clone happens to retain it — validity is not ancestry. Measured here a fourth audit running on one seat: the artefact's named sha `1591c5977376` is a valid object in this clone (rc=0) yet not an ancestor of HEAD (rc=1) (E6), while `d5f850c` + blob `a59915e0` = HEAD recovers the landing exactly (E7/F1); its three predecessor named shas vanished outright in the clones that checked them | 5 | 5 | 5 | **5.00** |
| 2 | Publish the chain seconds separately (claim, pulse, SEEN pytest, READY) at ingest, instead of one combined SEEN+READY second — carrying the wave231/wave241/wave249/wave252 winner forward, since it is still n/p here, and two of twenty-two seats this wave publish even less (git4 none, git37 SEEN-only). Measured here: E2-E5 are n/p, so git36's 1254 s stall (37.00% of service) still cannot be split into board-silence vs seat-work at all | 5 | 4 | 5 | **4.70** |
| 3 | In every audit, re-run the audited payload's named CHECKs on its landed blob and label suite figures as branch-state history. Measured here: grep 47 and freshness dated=14 reproduce exactly (E14), the 5093 suite figure does not transfer across branch states and is quoted, not re-asserted | 4 | 5 | 4 | **4.30** |
| 4 | Judge a seat's land leg against its wave's READY→LANDED band and the pass timetable, never in isolation. Measured here: git36 2135 s sits 5.5 s above the 2129.5 s median of the 20 published seats; the five shortest latencies are the five latest READY seconds, i.e. latency ≈ pass-start minus READY, not seat effort (F6) | 4 | 5 | 4 | **4.30** |
| 5 | Decompose seat-zero epochs into refill + service + idle-at-probe before blaming any leg. Measured here: 501 + 3389 + 125 = 4015 s at 84.41% service; service across four audits ran 7848 s → 4853 s → 2019 s → 3389 s while stall share fell 86.57% → 63.30% → 60.43% → 37.00% — the two series move on different clocks (pass timetable vs pickup), and pooling them hides both | 3 | 5 | 4 | **3.90** |

**Winner: rule 1 (5.00). DO THIS FIRST:** in every study and READY-adjacent
record, carry the landed squash identity by the F1 recipe (row-grep →
commit → path stat → blob = HEAD, ancestor check) and mark any agent-side
pre-squash sha as A-tier ephemeral. The evidence is now four audits deep
on this one seat, and this audit refines it: `7a06d04b2981`, `0475f43ee6dd`
and `77d8d9bd87d5` vanished in their checking clones, while `1591c5977376`
survived as an object but not as an ancestor — two failure shapes, one
rule: only the squash (`bffab25`, `d699012`, `c4e091a`, now `d5f850c`)
remains recoverable from any later clone (E6/E7, F3).

Rule 2 is the predecessor audits' winner, still unimplemented at brief
resolution (F5): the board keeps note seconds hub-side and `notes_of`
drops them in-tree (`burst/supervisor.py:102-106`), so the split belongs
at ingest in a builder row, not in a study. Rule 3 is this audit's re-run
discipline applied to the auditor (F2). Rule 4 keeps a wave's queue
position and pass timetable from being read as seat performance (F6).
Rule 5 keeps the epoch arithmetic honest so the stall-share improvement
(86.57% → 63.30% → 60.43% → 37.00%) stays visible instead of averaged
away.

First executable step (this cycle, no behaviour change in a studies row): a
future builder row adds, at ingest, per-note `at` seconds for claim / pulse
/ SEEN-pytest / READY, with fixtures from this row (filed 02:52:35Z →
SEEN+READY 03:13:29Z with all internal splits n/p, E2-E5), from the wave252
row (filed 02:10:35Z → SEEN+READY 02:30:55Z, same n/p splits), and from this
wave's two short-form seats (git4: no second published; git37: SEEN-only
03:13:18Z), plus a red-first test that fails when a brief publishes a
combined SEEN+READY second with no split. The same row may adopt rule 1's
identity recipe in study templates, with `d5f850c`/`a59915e0` and the
clone-retained-but-not-ancestor `1591c5977376` as its fixtures.

## Sources

All rows dated; age class per this file's thresholds (tool ≤60 d, method
≤2 y from the 2026-12-13 study date; proven math flagged below, not
counted). In-threshold dated sources: 9. Reference date: the
`Study date:` line above.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill22b allocation: SEEN+READY 03:13:29Z, LANDED 03:49:04Z, the other twenty-one seats' seconds, probes 03:51:09Z / 03:54:02Z OPEN=0, scoped landed ≥1192, open≥50 / every-seat≥1) | 2026-12-13 | row t_2612130357194f5aeb | tool, ≤60 d |
| 2 | Git measurements this run: landed commit `d5f850c` (committer 2026-12-13T03:44:35Z, parent `ffa2d2e`, child `8d0f0f3`, 1 file +456−0), blob `a59915e0` = HEAD's copy, ancestor rc=0, later-touch empty, one main-line commit naming the row and each of the other 21 allocated rows; twenty-two-commit pass 03:41:50Z–03:46:56Z; `1591c5977376` valid object (rc=0) but not an ancestor of HEAD (rc=1) | 2026-12-13 | `git show -s`, `git show --stat`, `git rev-parse`, `git merge-base`, `git log --grep`, `git cat-file -t` (this run) | tool, ≤60 d |
| 3 | The audited artefact: its header clocks, CHECK claims (grep 47, freshness dated=14, suite 5093), date-only READY block naming `1591c5977376`, previous-row LANDED 2026-12-13T02:44:14Z carried at its line 8 | 2026-12-13 | studies/git36-wave252-landing-1212.md:5,8,439-447 | tool, ≤60 d |
| 4 | Re-run of the artefact's named CHECKs on its landed blob this run: grep = 47 (claimed 47); freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` (claimed 14) | 2026-12-13 | this run (`grep -cE`, `python3 tools/study_freshness_check.py`) | tool, ≤60 d |
| 5 | The supervisor's routes: `notes_of` drops the note `at`, and SEEN-then-READY are posted only after a green pytest on the pushed branch | 2026-12-13 (code read) | burst/supervisor.py:102-106,537-538 | tool, ≤60 d |
| 6 | The land gate's decision set (newest READY, FIX-after-READY hold, sha-prefix match): it consumes hub notes, never artefact stamps | 2026-12-13 (code read) | superleader/land_gate.py:110-119 | tool, ≤60 d |
| 7 | The freshness rule this file is judged by (tool ≤60 d, method ≤2 y; reference date from the `Study date:` line) | 2026-12-13 (code read) | tools/study_freshness_check.py:4-8,30,73-77 | tool, ≤60 d |
| 8 | The kit rules this row operationalizes: FIRST-GO STUDY note before first edit; fill idle agents and open rows now (H01) | 2026-12-13 (code read) | burst/KIT_PREAMBLE.txt:17,19 | method, ≤2 y |
| 9 | This seat's previous audited splits (wave252: service 2019 s, stall 60.43%, land leg 799 s; wave249: service 4853 s, stall 63.30%; wave241: service 7848 s, stall 86.57%) and the winner rule this row carries forward for a fifth time | 2026-12-13 | studies/git36-wave252-landing-1212.md:183-193,298-312 | method, ≤2 y |

Dated sources inside their class: S1-S9 = 9. Interval, subtraction, share,
median, mean and epoch arithmetic over the dated G+B+A clocks above is
proven math, flagged here and excluded from that count. Claim, pulse,
mirror and SEEN/READY split seconds are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the claim / pulse / SEEN / READY split seconds,
  E2-E5 stop being n/p, F5 is superseded, and rule 2's fixture values here
  (all n/p) are replaced — the B-combined legs (E9, E12) are unaffected.
- If clone retention of burst branch objects changes (e.g. a prune), E6's
  rc=0 validity for `1591c5977376` becomes clone-relative history; F3's
  verdict does not depend on it, since non-ancestry (rc=1) already decides
  the durability question in this clone.
- If a FIX round for the audited row is later found hub-side, F4 weakens to
  "first-try at commit level, unverified hub-side"; it would appear as a
  second main-line commit naming the row (E13) or a FIX note in a hub
  export, and the land gate (S6) would have held the landing on it.
- If the hub recounts any wave256 SEEN or LANDED second, the band
  statistics in the wave section are recomputed, not patched; git36's own
  B cells are superseded only by a hub recount of its two seconds. Git4's
  unpublished second and git37's SEEN-only second are the two published
  gaps that could move the 20-seat median, which is why the denominator
  (20 of 22) is carried wherever the band is used.
- The previous LANDED note (E15) is carried by the artefact, not
  re-observed at the hub; if the hub disagrees, the epoch decomposition is
  recomputed from the hub's value.
- This file audits study rows, not code behaviour; if a later audit lands
  a second copy of this slug from another row, this file is the stand-down
  loser and writes nothing more.

## CHECK output (measured 2026-12-13; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave256-landing-1212.md` → 49 lines (≥5 required; the
  evidence and source tables carry 9 dated source rows).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git36-wave256-landing-1212.md` → exit 0, no STALE line
  (`dated=14 oldest=2026-12-09 reference=2026-12-13`).
- Audited payload's own CHECK re-run (E14): `grep -cE` = 47 = its claimed
  47; freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` = its
  claimed 14.
- Ghost/identity checks (E6/E7/E13): artefact sha `1591c5977376` is a valid
  object here (`git cat-file -t` rc=0) but not an ancestor of HEAD
  (`git merge-base --is-ancestor` rc=1); squash `d5f850c` blob `a59915e0`
  = HEAD, ancestor rc=0, later-touch empty; exactly 1 main-line commit
  naming the audited row, and exactly 1 for each of the other 21 allocated
  rows.
- Derived-number audit (stdlib, this run): hub READY→LANDED 2135 s; offset
  269 s; seat wait 1866 s; row service 3389 s; pre-SEEN stall 1254 s
  (37.00% of service); epoch 501+3389+125 = 4015 s, service share 84.41%;
  refill 501 s; probe2→this-row 197 s; wave commit span 306 s, note span
  77 s over twenty-two allocated commits; READY→LANDED band over 20
  published seats [1637 s, 2153 s], median 2129.5 s, mean 2044.7 s, git36
  rank 14 of 20 at 2135 s (+5.5 s vs median). All match the tables above.
- Full suite: `python3 -m pytest -q` → `5093 passed, 4 skipped, 312 xfailed`,
  exit 0 (checker sub-agent, this run, on the fill-commit state; the
  commits after it only fill these measured numbers into this same file).

## Row note (for row t_2612130357194f5aeb)

Stand-down (Done-when 0): checked 2026-12-13 before the first edit — the
slug is absent from the tree and from every ref; no sibling row landed it
first. The brief was fully readable (no BRIEF-MIRROR), and the audited
row's fill15 origin is not on the 404-mirror list, so this row neither
waited nor rebuilt a brief. Only this one studies file is added by this
row; the pre-existing unstaged harness `opencode.json` edit is untouched
and unstaged per the Scope note.

Chain in one line: filed 2026-12-13T02:52:35Z → (claim / BURST-404 /
pulse / mirror seconds n/p, E2-E3) → artefact date-only stamp 2026-12-13
(A, E4) → hub SEEN+READY 2026-12-13T03:13:29Z (B, combined second) →
landed commit `d5f850c` 03:44:35Z, position 6 of the twenty-two allocated
squashes in the 306 s pass → LANDED note 03:49:04Z → probes 03:51:09Z /
03:54:02Z OPEN=0 → this row filed 03:57:19Z. Stall 1254 s = 37.00% of the
3389 s service; hub land 2135 s (1866 s seat wait + 269 s offset), 5.5 s
above the 20-seat median 2129.5 s; epoch 4015 s at 84.41% service;
first-try; the artefact's named sha `1591c5977376` is valid in this clone
but not an ancestor of HEAD — the ephemeral-sha finding in its second
shape (clone-retained, not vanished).

Lesson ranked 1st: quote durable identity only — squash recovered by
row-grep + path + blob equality — and label pre-squash agent shas
ephemeral even when the current clone retains them; this row holds the
pair that proves it again (`1591c5977376` retained but unreachable from
HEAD, `d5f850c` recoverable), and the hub READY form
(`burst/supervisor.py:537-538`) guarantees every row mints such a sha.

READY note (for row t_2612130357194f5aeb):

```
READY burst/t_2612130357194f5aeb ce0520233bc7
SEEN: grep -cE date = 49; freshness exit 0 (no STALE, dated=14 oldest 2026-12-09);
      pytest full suite green 5093 passed 4 skipped 312 xfailed (checker, this run); landing d5f850c blob a59915e0 == HEAD;
      wave pass 22 allocated commits 306 s, epoch 4015 s at 84.41% service, land 2135 s vs published median 2129.5 s
```

READY record: the sha above is recorded from the live first commit
carrying this file (`git cat-file -t` verified at placement time; later
commits on this branch only refine this same file in place). Posting the
note is lead-side (the board transport is network-only and this
environment allows no network call), so the note is written here verbatim
rather than claimed as posted — the same practice the audited payload
recorded at its lines 445-451.

## FILES

`studies/git36-wave256-landing-1212.md` (new file; only file changed on
this branch)
