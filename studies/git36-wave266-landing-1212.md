# git36 audits its own auditor a sixth time: row t_2612130447381f9719 done 2026-12-13T06:06:25Z as landed commit 1960b86 at 2026-12-13T05:59:30Z, position 9 of 20 allocated commits in the 387 s wave266 commit pass — READY→LANDED 3026 s, rank 13 of 16 in its 05:15Z READY cohort yet only 7.5 s above that cohort's median 3018.5 s, first-try, its CHECK claims reproduce exactly on the landed blob, and its named READY sha 7b66a710ffa7 is again not a valid object in this clone

Slug: `git36-wave266-landing-1212` · Seat: git36
Study date: 2026-12-13
This (fill20c, cycle266) row: `t_26121306141022170f`, filed 2026-12-13T06:14:10Z (row-id decode)
Audited row: `t_2612130447381f9719` (git36, fill25, cycle259), artefact
`studies/git36-wave259-landing-1212.md` (+512 lines), landed commit `1960b86`
at 2026-12-13T05:59:30Z, LANDED note (done_at) 2026-12-13T06:06:25Z per brief.

FILES: `studies/git36-wave266-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (observed `git status --short` 2026-12-13: ` M opencode.json`).
It is not row work, is not staged, and is not committed by this row; the same
in-tree precedent is recorded at `studies/git36-wave259-landing-1212.md:12-17`.
This row stages only its one studies file, so `git diff --cached --name-only`
lists exactly that path.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

- **ASKS:** audit git36's just-landed row `t_2612130447381f9719` — its note
  chain (claim/BURST-404 → BRIEF-MIRROR/AGENT-PULSE → SEEN pytest line →
  READY at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try vs
  FIX-rounds — and place it in the wave266 pass its brief names (twenty rows
  swept, LANDED notes 2026-12-13T06:05:43Z–06:07:10Z, leader probes
  06:08:09Z + 06:11:06Z OPEN=0, identical zero-set). ≥5 dated sources, ranked
  fleet lesson with the do-first rule first; freeze times stated; never
  invent a number (row `t_26121306141022170f` intent + Done-when 0-3).
- **BEST:** this seat's own predecessor audit
  `studies/git36-wave259-landing-1212.md` — the audited artefact itself, so
  auditing the auditor is now six deep on one seat — and its predecessors
  (same skeleton). Tiers G/B/A/D are kept because this row's published
  clocks mix git committer seconds (G) with hub seconds (B), so pooling them
  would invent a latency. What is new here and owned by this file: (1) the
  wave266 READY→LANDED band over the 18 seats whose combined second this
  brief publishes is a tight main cohort (16 seats, READY 05:15:02Z–05:17:30Z,
  latency 2969–3045 s, width 76 s) flanked by two timetable outliers — git10
  READY 03:10:44Z (10527 s) and git18 READY 05:58:28Z (435 s) — so git36's
  rank 13 of 16 inside the main cohort reads as +7.5 s against its median,
  the opposite impression from the rank alone; (2) the wave259 payload's
  named READY sha `7b66a710ffa7` is re-checked in git and is again not a
  valid object in this clone (rc=128), a sixth fixture for the durable-
  identity rule; (3) the stall share is tracked across six audits of this
  seat (86.57% → 63.30% → 60.43% → 37.00% → 36.97% → 35.98%) while absolute
  stall rose 739 s → 1701 s and absolute service rose 1999 s → 4727 s.
- **DATA:** brief clocks (B): hub SEEN+READY 2026-12-13T05:15:59Z, LANDED
  note 06:06:25Z, the other seats' done seconds and published SEEN+READY
  seconds (18 of 20 publish a combined second; git4 and git5 publish none),
  probes 06:08:09Z / 06:11:06Z OPEN=0, scoped landed ≥1289 (cycle266),
  open≥50 / every-seat≥1 restore targets. Git this run (G): landed commit
  `1960b86` committer clock, parent/child, per-file stat, blob equality with
  HEAD, ancestor and later-touch checks, one main-line commit per allocated
  row for all twenty seats, the twenty-commit allocated pass span, and the
  validity check on the artefact-named sha `7b66a710ffa7`. Artefact-stated
  (A): the payload's CHECK claims (grep 47, freshness dated=14, suite 5093),
  its date-only READY block, and its filing decode. Arithmetic recomputed
  this session with stdlib `datetime`; each result appears in the tables,
  none rests on an unpublished second.
- **PLAN:** (1) stand-down check (Done-when 0) before the first edit — done:
  the slug is absent from the tree and from every ref this run; (2) replay
  the audited landing in git and place it in the twenty-commit allocated
  pass; (3) re-run the artefact's named CHECKs on its landed blob; (4)
  per-leg evidence table with stated freeze times and n/p wherever the
  brief publishes no second; (5) findings and scored ranked rules with a
  winner and a first executable step; (6) the checker sub-agent runs the
  brief CHECK, the freshness tool and the full suite, and each DONE WHEN
  line is held against its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries
  the row id, every chain leg with its tier and n/p where unpublished, the
  landed sha and ≥5 dated sources (9 carried); ranked rules ≥3 scored with a
  winner and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave266-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched and unstaged, per the
  Scope note).

Stand-down (Done-when 0), checked 2026-12-13 before writing —
`studies/git36-wave266-landing-1212.md` is absent and
`git log --all -- studies/git36-wave266-landing-1212.md` is empty, so no
sibling row landed this slug first and this row writes it. The brief is
fully readable (no BRIEF-MIRROR wait needed); the audited row is a fill25
row, not a 404-mirror row, so no wait and no rebuilt brief is recorded.

## Question

The wave266 lander swept twenty allocated rows and zeroed twenty seats.
For git36's row — filed 2026-12-13T04:47:38Z, hub SEEN+READY 05:15:59Z,
landed commit 05:59:30Z, LANDED note 06:06:25Z — what chain can honestly be
reconstructed from the brief and this clone, does the artefact's own audit
(the wave259 study) survive a re-run down to its named sha, was the row
first-try, where does its 3026 s READY→LANDED sit inside its wave, and what
must the fleet do first so the next audit's identity and latency claims are
durable rather than clone- or pooling-relative?

Answer: the landing is identity-measured (`1960b86`, blob = HEAD, one commit
naming the row), the artefact's grep and freshness claims reproduce exactly,
its named READY sha does not exist in this clone, the row is first-try at
every level the clone can see, and its land leg is the pass timetable: a
3026 s hub latency that is 2611 s of wait for a commit pass starting
05:56:58Z plus a 415 s commit→note offset, sitting 7.5 s above the median of
its 16-seat READY cohort. The chain's internal split seconds remain n/p.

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
  note). The artefact carries no READY second (A date only, E4/E5), so no
  second READY clock exists for this row to pool or compare — that absence
  is itself a finding (F5), not a gap to fill by estimation.
- **First-try** = no FIX note / FIX→todo flip before landing, evidenced by
  the brief's lists plus a negative in-clone search for a second main-line
  commit naming the row.
- **Row service** = LANDED-note clock minus the row-id filing decode (D).
- **filed→SEEN stall** = hub SEEN second minus filing decode (D+B).
- **Seat-zero epoch** = gap between the seat's previous LANDED note and the
  OPEN=0 leader probe that ends the refill cycle, decomposed into refill
  reaction + row service + idle-at-probe.

## Freeze times (stated once, never pooled)

- Audited row: filed 2026-12-13T04:47:38Z (D, row-id decode
  `261213044738`, corroborated at `studies/git36-wave259-landing-1212.md:5`);
  hub SEEN+READY 2026-12-13T05:15:59Z (B); landed commit 05:59:30Z (G);
  LANDED note 06:06:25Z (B). Claim, BURST-404, pulse and artefact seconds:
  n/p in both tiers (E2-E5).
- Wave266: the twenty allocated main-line commits
  2026-12-13T05:56:58Z–06:03:25Z (G), span 387 s; LANDED notes
  06:05:43Z–06:07:10Z (B), span 87 s. 18 of 20 seats publish a combined
  SEEN+READY second in this brief (git4 and git5 publish none), so the
  latency band denominator is 18 — but the band is three cohorts (F6), so
  the pooled denominator is reported alongside, never instead of, the
  per-cohort denominators (main cohort: 16 seats).
- Seat context: git36's previous LANDED note 2026-12-13T04:30:38Z (B-text,
  carried at `studies/git36-wave259-landing-1212.md:8`); zeroing leader
  probes 2026-12-13T06:08:09Z and 06:11:06Z OPEN=0 (B, this brief); this
  row filed 2026-12-13T06:14:10Z (D).
- Cycle266 context (B, context only, never recomputed): scoped landed ≥1289;
  the restore targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-13, UTC; provenance per cell)

Tiers: **G** measured in git this run; **B** brief/hub-stated; **A**
artefact-stated; **D** derived this run by subtraction / row-id decode;
**B-text** quoted by a landed artefact; **n/p** not published.

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_2612130447381f9719` filed (row-id encoding `261213044738`) | 2026-12-13T04:47:38Z | D (id decode; corroborated by the artefact's own header, `studies/git36-wave259-landing-1212.md:5`) |
| E2 | Row claim instant | n/p | hub-side; the clone holds no board event log, and `notes_of` drops the note `at` in-tree (`burst/supervisor.py:102-106`, code read this run) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds | n/p | this brief publishes none for this row: its allocation line carries only SEEN+READY and done seconds (B-negative) |
| E4 | Artefact-internal READY stamp | date 2026-12-13 only; second n/p; named sha `7b66a710ffa7` | A (`studies/git36-wave259-landing-1212.md:495` READY block names the sha; its CHECK block is stamped by date) |
| E5 | Hub SEEN + READY (todo) | 2026-12-13T05:15:59Z | B (this brief allocation). The SEEN pytest line and the READY note are posted as separate notes by the supervisor (`burst/supervisor.py:537-538`); their individual seconds are n/p, only the combined second is published |
| E6 | Artefact-named READY sha `7b66a710ffa7` checked in git | **not a valid object in this clone** (`git cat-file -t` rc=128, `git rev-parse --verify` rc=128) | G (this run) against A at `studies/git36-wave259-landing-1212.md:495` |
| E7 | Landed commit `1960b86e89e14c96ae96afb01f5b20011969c604`: parent `e9704287e32d9ae65ae63d24e837d25213f456ac` (git46, 05:59:25Z), child `2d888a60a93f1b8f73d51fd3f0c47569ea2a5921` (git41, 05:59:35Z), 1 file / +512−0 (`studies/git36-wave259-landing-1212.md`), blob `445bcf1253ffd43f42f3c1b3501a06ee67e907d0` byte-identical to HEAD's copy, ancestor of HEAD | committer 2026-12-13T00:59:30−05:00 = 2026-12-13T05:59:30Z | G (`git show -s/--stat`, `git rev-parse`, `git merge-base --is-ancestor` rc=0, `git log 1960b86..HEAD -- <path>` empty) |
| E8 | LANDED note (done_at) | 2026-12-13T06:06:25Z | B (this brief allocation) |
| E9 | Hub READY→LANDED latency (E5→E8) | 3026 s = 50m26s | D (B+B) |
| E10 | Landed-commit→LANDED-note offset (E7→E8) | 415 s | D (G+B) |
| E11 | Hub SEEN→landed commit (E5→E7) | 2611 s = 43m31s | D (B+G) |
| E12 | Row service, filed→LANDED (E1→E8); filed→SEEN stall (E1→E5) | 4727 s = 1h18m47s; stall 1701 s = 28m21s = 35.98% of service | D (D+B) |
| E13 | Second main-line commit naming the row, or a FIX note against it | none — `git log --grep t_2612130447381f9719 --all` = 1 commit (`1960b86`); this brief names no pending remainder for git36; all 20 allocated rows show exactly 1 main-line commit each | G + B |
| E14 | Re-run of the artefact's own named CHECKs on its landed blob (blob = HEAD's copy, E7): its READY claims grep = 47, freshness `dated=14 oldest=2026-12-09 reference=2026-12-13`, suite 5093 passed | grep measured 47; freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` — both reproduce exactly; the suite figure is quoted history from its checker, not re-asserted here | G (this run, 2026-12-13) against A claims at `studies/git36-wave259-landing-1212.md:496-498` |
| E15 | git36's previous LANDED note (wave256-row) | 2026-12-13T04:30:38Z | B-text (`studies/git36-wave259-landing-1212.md:8`) |
| E16 | Zeroing leader probes; this row filed | 2026-12-13T06:08:09Z and 06:11:06Z OPEN=0 identical (B); this row 06:14:10Z (D) | B + D (id decode `261213061410`) |
| E17 | Cycle266 context: scoped landed ≥1289; open ≥50 / every-seat ≥1 restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E5, E7, E8, E15, E16)

| Leg | From → To | Seconds | Reading | Provenance |
|---|---|---:|---|---|
| previous LANDED note → audited row filed | 2026-12-13T04:30:38Z → 04:47:38Z | 1020 | refill reaction | D (B-text+D) |
| filed → pulse / claim / mirror | → n/p (E2, E3) | — | unpublished split inside the stall | — |
| filed → hub SEEN+READY (stall) | 04:47:38Z → 05:15:59Z | **1701 = 28m21s** | pickup stall, 35.98% of service | D (D+B) |
| hub SEEN+READY → landed commit | 05:15:59Z → 05:59:30Z | **2611 = 43m31s** | seat-side wait for the lander's pass | D (B+G) |
| landed commit → LANDED note | 05:59:30Z → 06:06:25Z | 415 s | lander per-row offset | D (G+B) |
| **hub READY → LANDED (the brief's latency)** | 05:15:59Z → 06:06:25Z | **3026 s = 50m26s** | 1701 s of pre-SEEN stall excluded | D (B+B) |
| artefact READY → anything | date only (E4) | — | no A second exists; no leg computed | — |
| **row service (filed → LANDED note)** | 04:47:38Z → 06:06:25Z | **4727 s = 1h18m47s** | the leg the seat owns | D (D+B) |
| LANDED note → zeroing probe 1 | 06:06:25Z → 06:08:09Z | 104 | idle-at-probe | D (B+B) |
| probe 2 → this row filed | 06:11:06Z → 06:14:10Z | 184 | refill reaction after the wave | D (B+D) |
| **seat-zero epoch** (previous LANDED → probe 1) | 2026-12-13T04:30:38Z → 06:08:09Z | **5851 s = 1h37m31s** | 1020 + 4727 + 104 = 5851, exact | D |

Inside the 5851 s epoch: row service 4727 s = **80.79%**, reactive legs
1124 s = 19.21% (refill 1020 s + idle-at-probe 104 s). Inside row service the
pre-SEEN stall is 1701 s = **35.98%**, and the hub READY→LANDED land leg is
3026 s = 64.02% (D). Against this seat's five previous audited rows
(wave241: service 7848 s, stall 86.57%; wave249: service 4853 s, stall
63.30%; wave252: service 2019 s, stall 60.43%; wave256-audited: service
3389 s, stall 37.00%; wave259-audited: service 1999 s, stall 36.97%,
`studies/git36-wave259-landing-1212.md:194-209`): the stall share has now
held near 36–37% for three audits running (37.00% → 36.97% → 35.98%) while
absolute stall rose 739 s → 1701 s and absolute service rose 1999 s →
4727 s. The share stability at a higher absolute is the pass timetable
again: this wave's commit pass (05:56:58Z) sat ~41 min after the main
READY cohort (~05:16Z) instead of ~16 min after the wave259 fill22b READY
cluster (~04:09Z). The epoch split moved the other way — idle-at-probe fell
685 s → 104 s because the wave266 probes ran only 104 s after this seat's
LANDED note, and refill reaction rose 495 s → 1020 s; both are timetable
legs, not seat time. Six audits of stall share: 86.57% → 63.30% → 60.43% →
37.00% → 36.97% → 35.98%.

## Wave266 — git36's place in the twenty-commit allocated pass (G joined to B)

All twenty allocated rows have exactly one main-line commit naming them
(G, row-grep each, this run). Their committer clocks run
2026-12-13T05:56:58Z (git18, `e9d1512`) → 06:03:25Z (git4, `4ffc79b`), span
387 s; git36's landed commit `1960b86` at 05:59:30Z is position 9 of 20
chronologically among the allocated commits (its git parent is git46's
`e970428`, its git child is git41's `2d888a6` — position is claimed among
the 20 allocated commits only, never as pass contiguity beyond the
parent/child pair). The twenty LANDED notes span 87 s
(06:05:43Z–06:07:10Z, B). Commit→note offsets at the extremes and at git36:
git18 525 s (maximum), **git36 415 s**, git4 225 s (minimum); the twenty
offsets' median is 412 s (D) — commits first, notes after, offset shrinking
across the pass, the same shape wave259 showed. One tier anomaly is named,
not pooled: git18's committer clock 05:56:58Z (G) precedes its hub
SEEN+READY second 05:58:28Z (B) by 90 s, so no cross-tier leg is computed
for that seat; its B→B latency (435 s) stands on hub clocks alone.

READY→LANDED for the 18 seats whose combined SEEN+READY second this brief
publishes, recomputed D from the brief's B seconds (git4 and git5 publish
none, so they are excluded from the band, never estimated):

| Statistic | Seconds | Seat(s) |
|---|---:|---|
| minimum | 435 | git18 (SEEN+READY 05:58:28Z, the wave's latest published — a late-cohort outlier, F6) |
| median (18 published, pooled) | 3018.5 | coincides with the main-cohort median; see F6 before using it |
| **git36** | **3026** | **rank 13 of 16 in the main cohort ascending; +7.5 s vs that cohort's median 3018.5 s; rank 14 of 18 pooled** |
| mean (18 published, pooled) | 3288.3 | pulled 270 s above the pooled median by git10 alone; no seat had this latency |
| maximum | 10527 | git10 (SEEN+READY 03:10:44Z, the wave's earliest published — an early-cohort outlier, F6) |

Sorted band (D): 435 (git18) | 2969, 2983, 2986, 3003, 3003, 3017, 3018,
3018, 3019, 3023, 3024, 3024, **3026 (git36)**, 3031, 3038, 3045 (main cohort,
16 seats) | 10527 (git10). The main cohort's READY seconds run
05:15:02Z–05:17:30Z and its LANDED notes 06:05:47Z–06:06:59Z, so its
latency width is only 76 s: latency ≈ (pass start − READY second) + offset,
and a seat READY at ~05:16Z waits ~41 min for a pass whose commits start
05:56:58Z regardless of anything the seat does after READY. The two
outliers are the same timetable read at other READY distances: git10 was
READY 2h05m before the pass (10527 s) and git18 was READY 90 s after its
own commit clock (435 s B→B). Git36 sitting 7.5 s above its cohort median
is read inside that cohort: the seat's own post-READY behaviour is inside
the 76 s width of sixteen seats, and its rank (13 of 16) is the only
reading the tight band forbids — ranks inside a 76 s band measure ordering
noise, not performance. This continues the wave259 lesson with a new
shape: there the band was bimodal and the pooled median misread the seat
by the cohort gap; here the pooled median happens to coincide with the
main-cohort median (3018.5 s both ways) because the two outliers flank the
cohort symmetrically in count, so the pooled mean (3288.3 s, a value no
seat had) is the statistic that lies, and the per-cohort split is what
keeps either outlier from becoming a seat story.

## Findings

**F1 — The landing is identity-measured, and the recipe is durable.**
Exactly one main-line commit names row `t_2612130447381f9719` (`1960b86`),
it adds exactly one file (512 lines, the audited artefact), its blob
`445bcf1` is byte-identical to HEAD's copy, it is an ancestor of HEAD, and
no later commit touches the path (E7/E13). Row-grep + path + blob equality
recovers the landing from any later clone, with no board access needed —
the same recipe the artefact itself proved in wave259.

**F2 — The audited auditor's CHECK claims survive a re-run on its landed
blob.** Grep reproduces its claimed 47 exactly and freshness reproduces
`dated=14 oldest=2026-12-09 reference=2026-12-13` exactly (E14). Its suite
figure (5093 passed) stands as labelled history from its checker on its
branch state; this row re-runs the suite on its own branch (CHECK below)
and does not re-assert the old number.

**F3 — The ephemeral-sha posture does not move; the fixture count does.**
The wave259 payload's READY block names `7b66a710ffa7`
(`studies/git36-wave259-landing-1212.md:495`). In this clone on 2026-12-13
that object is not valid at all (E6, `cat-file`/`rev-parse` rc=128) — the
vanished shape again. The hub READY form is `READY <branch> <sha[:12]>`
posted by the supervisor after a green pytest
(`burst/supervisor.py:537-538`), so every studies row mints such a sha by
construction. Validity in one clone is accident (which clone, and whether
it retained the branch); the squash recipe in F1 is the only identity that
persists, and the READY sha must be carried as A-tier branch-time evidence,
never as a pointer. This is the sixth audit of this seat to measure it.

**F4 — First-try at every level the clone can see.** One main-line commit
names the row, no later touch of the path, payload scope met (one file,
+512), both re-runnable CHECK claims reproduce (E13/E14), and this brief
names no remainder for git36 (E13). The branch-side commits behind the
named sha `7b66a710ffa7` are not objects in this clone (E6), so no
branch-side FIX round is visible here either way; at commit and brief level
there is no FIX evidence, and the land gate would have held the row on any
FIX after READY (`superleader/land_gate.py:113-137`).

**F5 — The published chain resolution still did not improve.** Six audits
of this seat running, the brief still publishes only the combined
SEEN+READY second for git36: claim, BURST-404, pulse, BRIEF-MIRROR and the
artefact's own second are n/p (E2-E5). Coverage held at the wave259 gain:
18 of 20 seats this wave publish a combined second (git4 and git5 publish
none), against 25 of 25 in wave259 — a small coverage regression at the
two SL-E/SL-F seats, whose allocation lines carry no READY second at all.
The 1701 s stall therefore still cannot be split into board-silence vs
seat-work. (A studies row cannot implement board ingest; the split-second
meter belongs to a builder row, which is why it is ranked, not claimed
fixed, below.)

**F6 — The land leg is the pass's timetable, and this wave it is a tight
cohort with two flank outliers.** READY→LANDED 3026 s decomposes into
2611 s of seat wait for a pass whose commits started 05:56:58Z plus a
415 s note offset (E9-E11). Across the wave the latency band is a 76 s-wide
main cohort (16 seats, 2969–3045 s) flanked by git18 (435 s, READY after
its own commit clock on the G tier) and git10 (10527 s, READY 03:10:44Z):
the pooled median 3018.5 s coincides with the cohort median by flank
symmetry, the pooled mean 3288.3 s is a value no seat had, and git36 reads
rank 13 of 16 inside its cohort but only +7.5 s from that cohort's median.
Optimising post-SEEN handling for this seat could recover at most the
offset; the wait belongs to the lander's schedule and the READY cohort's
distance from the pass start. Any audit that reads a rank inside a 76 s
band, or a pooled mean over flanked outliers, as a seat signal will invent
performance the timetable produced.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today, no
new cap added), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Quote durable identity only: the landed sha recovered by row-grep + path + blob equality, and label any pre-landing agent sha as ephemeral A-evidence even when the current clone happens to retain it — validity is clone-relative, ancestry is the test. Measured here a sixth audit running on one seat: the artefact's named sha `7b66a710ffa7` is not a valid object in this clone (rc=128), while `1960b86` + blob `445bcf1` = HEAD recovers the landing exactly (E6/E7, F1/F3) | 5 | 5 | 5 | **5.00** |
| 2 | Split every latency band by READY cohort before pooling, and read a tight cohort by distance-from-median, never by rank: report per-cohort medians and widths whenever the sorted band shows gaps or flanks. Measured here: main cohort width 76 s puts git36 rank 13 of 16 yet +7.5 s from its median, while the pooled mean 3288.3 s (3288.3 vs median 3018.5) is a value no seat had, dragged there by git10's 10527 s alone (F6) | 5 | 5 | 4 | **4.70** |
| 3 | Publish the chain seconds separately (claim, pulse, SEEN pytest, READY) at ingest, instead of one combined SEEN+READY second — carrying the wave231/wave241/wave249/wave252/wave256/wave259 winner forward, since it is still n/p here. Measured here: E2-E5 are n/p, so git36's 1701 s stall (35.98% of service) still cannot be split into board-silence vs seat-work at all; and coverage slipped at the margin (18 of 20 combined seconds published this wave, git4/git5 none, vs 25 of 25 in wave259) | 5 | 4 | 5 | **4.70** |
| 4 | In every audit, re-run the audited payload's named CHECKs on its landed blob and label suite figures as branch-state history. Measured here: grep 47 and freshness dated=14 reproduce exactly (E14), the 5093 suite figure does not transfer across branch states and is quoted, not re-asserted | 4 | 5 | 4 | **4.30** |
| 5 | Decompose seat-zero epochs into refill + service + idle-at-probe before blaming any leg. Measured here: 1020 + 4727 + 104 = 5851 s at 80.79% service; service across six audits ran 7848 s → 4853 s → 2019 s → 3389 s → 1999 s → 4727 s while stall share fell 86.57% → 63.30% → 60.43% → 37.00% → 36.97% → 35.98% — the two series move on different clocks (pass timetable vs pickup vs probe timetable), and pooling them hides all three | 3 | 5 | 4 | **3.90** |

**Winner: rule 1 (5.00). DO THIS FIRST:** in every study and READY-adjacent
record, carry the landed identity by the F1 recipe (row-grep → commit →
path stat → blob = HEAD, ancestor check) and mark any agent-side
pre-landing sha as A-tier ephemeral. The evidence is now six audits deep
on this one seat: `7a06d04b2981`, `0475f43ee6dd` and `77d8d9bd87d5`
vanished in their checking clones, `1591c5977376` was retained-but-not-
ancestor in one clone and vanished in another, `ce0520233bc7` vanished
outright, and now `7b66a710ffa7` vanishes here too — the only stable
predicate is the squash recipe (`bffab25`, `d699012`, `c4e091a`, `d5f850c`,
`bf40ec7`, now `1960b86`) recoverable from any later clone (E6/E7, F3).

Rules 2 and 3 tie at 4.70; rule 2 is ranked first because it costs a studies
row nothing (it is a reporting split over seconds the brief already
publishes) while rule 3 needs a builder row at ingest (F5). Rule 2 is this
audit's refined lesson (F6): wave259 showed a pooled median misreading a
seat by a whole cohort gap; wave266 shows the twin failure — a pooled mean
inventing a value no seat had, and a within-cohort rank inventing a seat
signal inside a 76 s band. Rule 3 is the predecessor audits' winner, still
unimplemented at brief resolution: the board keeps note seconds hub-side
and `notes_of` drops them in-tree (`burst/supervisor.py:102-106`), so the
split belongs at ingest in a builder row, not in a study. Rule 4 is this
audit's re-run discipline applied to the auditor (F2). Rule 5 keeps the
epoch arithmetic honest so the stall-share plateau (~36% for three audits)
stays visible instead of averaged away.

First executable step (this cycle, no behaviour change in a studies row): a
future builder row adds, at ingest, per-note `at` seconds for claim / pulse
/ SEEN-pytest / READY, with fixtures from this row (filed 04:47:38Z →
SEEN+READY 05:15:59Z with all internal splits n/p, E2-E5), from the wave259
row (filed 03:57:19Z → SEEN+READY 04:09:38Z, same n/p splits), and from
this wave's unpublished seats (git4, git5: no second published at all),
plus a red-first test that fails when a brief publishes a combined
SEEN+READY second with no split. The same row may adopt rule 1's identity
recipe and rule 2's per-cohort band table in study templates, with
`1960b86`/`445bcf1`, the vanished `7b66a710ffa7` (rc=128 here), and this
wave's main-cohort median 3018.5 s over a 76 s width (flanked by git18
435 s and git10 10527 s) as its fixtures.

## Sources

All rows dated; age class per this file's thresholds (tool ≤60 d, method
≤2 y from the 2026-12-13 study date; proven math flagged below, not
counted). In-threshold dated sources: 9. Reference date: the
`Study date:` line above.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill20c allocation: SEEN+READY 05:15:59Z, LANDED 06:06:25Z, the other seats' seconds, probes 06:08:09Z / 06:11:06Z OPEN=0, scoped landed ≥1289, open≥50 / every-seat≥1) | 2026-12-13 | row t_26121306141022170f | tool, ≤60 d |
| 2 | Git measurements this run: landed commit `1960b86` (committer 2026-12-13T05:59:30Z, parent `e970428`, child `2d888a6`, 1 file +512−0), blob `445bcf1` = HEAD's copy, ancestor rc=0, later-touch empty, one main-line commit naming the row and each of the other 19 allocated rows; twenty-commit allocated pass 05:56:58Z–06:03:25Z; `7b66a710ffa7` not a valid object here (rc=128) | 2026-12-13 | `git show -s`, `git show --stat`, `git rev-parse`, `git merge-base`, `git log --grep`, `git cat-file -t` (this run) | tool, ≤60 d |
| 3 | The audited artefact: its header clocks, CHECK claims (grep 47, freshness dated=14, suite 5093), date-only READY block naming `7b66a710ffa7`, previous-row LANDED 2026-12-13T04:30:38Z carried at its line 8 | 2026-12-13 | studies/git36-wave259-landing-1212.md:5,8,495-498 | tool, ≤60 d |
| 4 | Re-run of the artefact's named CHECKs on its landed blob this run: grep = 47 (claimed 47); freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` (claimed 14) | 2026-12-13 | this run (`grep -cE`, `python3 tools/study_freshness_check.py`) | tool, ≤60 d |
| 5 | The supervisor's routes: `notes_of` drops the note `at`, and SEEN-then-READY are posted only after a green pytest on the pushed branch | 2026-12-13 (code read) | burst/supervisor.py:102-106,537-538 | tool, ≤60 d |
| 6 | The land gate's decision set (newest READY, FIX-after-READY hold, sha-prefix match): it consumes hub notes, never artefact stamps | 2026-12-13 (code read) | superleader/land_gate.py:113-137 | tool, ≤60 d |
| 7 | The freshness rule this file is judged by (tool ≤60 d, method ≤2 y; reference date from the `Study date:` line) | 2026-12-13 (code read) | tools/study_freshness_check.py | tool, ≤60 d |
| 8 | The kit rules this row operationalizes: FIRST-GO STUDY note before first edit; fill idle agents and open rows now (H01) | 2026-12-13 (code read) | burst/KIT_PREAMBLE.txt:17,19 | method, ≤2 y |
| 9 | This seat's previous audited splits (wave259-audited: service 1999 s, stall 36.97%, land leg 1260 s; wave256-audited: service 3389 s, stall 37.00%; wave252: service 2019 s, stall 60.43%; wave249: service 4853 s, stall 63.30%; wave241: service 7848 s, stall 86.57%) and the winner rule this row carries forward for a seventh time | 2026-12-13 | studies/git36-wave259-landing-1212.md:194-209,326-376 | method, ≤2 y |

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
  prune), E6's rc=128 for `7b66a710ffa7` becomes clone-relative history;
  F3's verdict does not depend on it, since validity in ANY single clone
  already fails the durability test that non-recoverability by row-grep
  recipe passes.
- If a FIX round for the audited row is later found hub-side, F4 weakens to
  "first-try at commit level, unverified hub-side"; it would appear as a
  second main-line commit naming the row (E13) or a FIX note in a hub
  export, and the land gate (S6) would have held the landing on it.
- If the hub recounts any wave266 SEEN or LANDED second, the band
  statistics in the wave section are recomputed, not patched; git36's own
  B cells are superseded only by a hub recount of its two seconds. The
  cohort split (F6) is robust to small recounts — the main cohort would
  need its READY seconds spread by more than the 76 s width to stop being
  a cohort — but the exact medians would move.
- The previous LANDED note (E15) is carried by the artefact, not
  re-observed at the hub; if the hub disagrees, the epoch decomposition is
  recomputed from the hub's value.
- This file audits study rows, not code behaviour; if a later audit lands
  a second copy of this slug from another row, this file is the stand-down
  loser and writes nothing more.

## CHECK output (measured 2026-12-13; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave266-landing-1212.md` → 46 lines (≥5 required; the
  evidence and source tables carry 9 dated source rows).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git36-wave266-landing-1212.md` → exit 0, no STALE line
  (`dated=14 oldest=2026-12-09 reference=2026-12-13`).
- Audited payload's own CHECK re-run (E14): `grep -cE` = 47 = its claimed
  47; freshness `dated=14 oldest=2026-12-09 reference=2026-12-13` = its
  claimed 14.
- Ghost/identity checks (E6/E7/E13): artefact sha `7b66a710ffa7` is not a
  valid object here (`git cat-file -t` rc=128); landed commit `1960b86`
  blob `445bcf1` = HEAD, ancestor rc=0, later-touch empty; exactly 1
  main-line commit naming the audited row, and exactly 1 for each of the
  other 19 allocated rows.
- Derived-number audit (stdlib, this run): hub READY→LANDED 3026 s; offset
  415 s; seat wait 2611 s; row service 4727 s; pre-SEEN stall 1701 s
  (35.98% of service); epoch 1020+4727+104 = 5851 s, service share 80.79%;
  refill 1020 s; probe2→this-row 184 s; wave commit span 387 s, note span
  87 s over twenty allocated commits; READY→LANDED band over 18 published
  seats flanked — main cohort (16) median 3018.5 s, width 76 s [2969 s,
  3045 s], git36 rank 13 of 16 in cohort (+7.5 s vs cohort median), pooled
  median 3018.5 s, pooled mean 3288.3 s, outliers git18 435 s and git10
  10527 s. All match the tables above.
- Full suite: `python3 -m pytest -q` → `5093 passed, 4 skipped, 312 xfailed`,
  exit 0 (checker sub-agent, this run, on the fill-commit state; the
  commits after it only fill these measured numbers into this same file).

## Row note (for row t_26121306141022170f)

Stand-down (Done-when 0): checked 2026-12-13 before the first edit — the
slug is absent from the tree and from every ref; no sibling row landed it
first. The brief was fully readable (no BRIEF-MIRROR), and the audited
row's fill25 origin is not on the 404-mirror list, so this row neither
waited nor rebuilt a brief. Only this one studies file is added by this
row; the pre-existing unstaged harness `opencode.json` edit is untouched
and unstaged per the Scope note.

Chain in one line: filed 2026-12-13T04:47:38Z → (claim / BURST-404 /
pulse / mirror seconds n/p, E2-E3) → artefact date-only stamp 2026-12-13
(A, E4) → hub SEEN+READY 2026-12-13T05:15:59Z (B, combined second) →
landed commit `1960b86` 05:59:30Z, position 9 of the twenty allocated
commits in the 387 s pass → LANDED note 06:06:25Z → probes 06:08:09Z /
06:11:06Z OPEN=0 → this row filed 06:14:10Z. Stall 1701 s = 35.98% of the
4727 s service; hub land 3026 s (2611 s seat wait + 415 s offset), rank
13 of 16 in its cohort yet +7.5 s above the cohort median 3018.5 s across
a 76 s band; epoch 5851 s at 80.79% service; first-try; the artefact's
named sha `7b66a710ffa7` is not a valid object in this clone (rc=128) —
the ephemeral-sha finding in its sixth fixture.

Lesson ranked 1st: quote durable identity only — landed commit recovered by
row-grep + path + blob equality — and label pre-landing agent shas
ephemeral even when a clone retains them, because retention flips between
clones; the hub READY form (`burst/supervisor.py:537-538`) guarantees every
row mints such a sha. Lesson ranked 2nd (tied 4.70, ranked first on cost):
split latency bands by READY cohort and read tight bands by
distance-from-median, never by rank — this wave's pooled mean invents a
value no seat had and its cohort rank invents a seat signal inside 76 s.

READY note (for row t_26121306141022170f):

```
READY burst/t_26121306141022170f 355b52126c4e
SEEN: grep -cE date = 46; freshness exit 0 (no STALE, dated=14);
      pytest full suite green 5093 passed 4 skipped 312 xfailed (checker, this run); landing 1960b86 blob 445bcf1 == HEAD;
      wave pass 20 allocated commits 387 s, epoch 5851 s at 80.79% service, land 3026 s = cohort median 3018.5 s +7.5 s (76 s-wide main cohort)
```

READY record: the sha above is recorded from the live first commit carrying
this file (`git cat-file -t` verified at placement time; later commits on
this branch only refine this same file in place). Posting the note is
lead-side (the board transport is network-only and this environment allows
no network call), so the note is written here verbatim rather than claimed
as posted — the same practice the audited payload recorded at its lines
501-507.

## FILES

`studies/git36-wave266-landing-1212.md` (new file; only file changed on
this branch)
