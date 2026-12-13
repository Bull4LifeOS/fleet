# git36 audits its own auditor: row t_261212221940799e09 landed 2026-12-13T00:30:28Z as squash bffab25 (position 14 of 20 in the 125 s wave241 commit pass) — READY→LANDED 1054 s at the wave median, first-try, its CHECK claims reproduce exactly on the landed blob, but the pre-squash READY sha it names (7a06d04b2981) is not a valid object in this clone

Slug: `git36-wave241-landing-1212` · Seat: git36
Study date: 2026-12-13
This (fill20, cycle241) row: `t_26121300394565db77`, filed 2026-12-13T00:39:45Z (row-id decode)
Audited row: `t_261212221940799e09` (git36, fill11), artifact
`studies/git36-wave231-landing-1212.md` (+511 lines), landed commit `bffab25` at
2026-12-13T00:26:34Z, LANDED note 2026-12-13T00:30:28Z per brief.

FILES: `studies/git36-wave241-landing-1212.md` (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (observed `git status --short` 2026-12-13). It is not row work, is not
staged, and is not committed by this row; the same in-tree precedent is recorded
at `studies/git36-wave231-landing-1212.md:12-17`. After this row's commits,
`git diff --name-only <base>..HEAD` lists exactly one path, this file.

## STUDY note (5 parts, written before any other line of this file — FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check
(`burst/KIT_PREAMBLE.txt:17`); it is absent in this checkout (re-measured
2026-12-13: `ls tools/` holds only `study_freshness_check.py`). The same absence
is recorded in-tree at `studies/git36-wave231-landing-1212.md:21-26` and
`tests/test_fill12_cohort_completion_1210.py:93`. Per that precedent this note
ships inside the deliverable; no claim is made that the named door test passes.

- **ASKS:** audit git36's just-landed row `t_261212221940799e09` — its note
  chain (claim/BURST-404 → BRIEF-MIRROR/AGENT-PULSE → SEEN pytest line → READY
  at/by/sha → LANDED note sha/at), READY→LANDED latency, first-try vs
  FIX-rounds — and place it in the wave241 pass its brief names (READY19 +
  git41 swept 2026-12-13T00:29:57Z–00:31:39Z, probes 00:33:53Z / 00:36:34Z
  OPEN=0). ≥5 dated sources, ranked fleet lesson with the do-first rule first;
  freeze times stated; no invented number (row `t_26121300394565db77` intent +
  Done-when 0-3).
- **BEST:** this seat's own predecessor audit
  `studies/git36-wave231-landing-1212.md` (the audited artefact itself: the
  prior git36 row auditing the git36 row before it) and the wave238 variant
  `studies/git38-wave238-landing-1212.md` (stand-down measured before writing,
  freeze tiers stated per value). Tiers G/B/A/D/n/p are kept from both because
  this row's A clock is date-only, so pooling it with the B hub second would
  invent a latency. What is new here and owned by this file: (1) auditing the
  auditor — the wave231 payload's own CHECK claims are re-run on its landed
  blob and its named READY sha is re-checked in git; (2) the wave241
  twenty-row READY→LANDED band recomputed from the allocation seconds, placing
  git36 against its wave median instead of in isolation; (3) the seat-zero
  epoch from git36's previous LANDED note (2026-12-12T22:15:04Z, carried by
  the artefact) to the OPEN=0 probes.
- **DATA:** brief clocks (B): hub SEEN+READY 2026-12-13T00:12:54Z, LANDED note
  00:30:28Z, the other nineteen seats' SEEN + LANDED seconds, probes
  00:33:53Z / 00:36:34Z OPEN=0, scoped landed ≥1046 (cycle241), the git23 FIX
  chain as the wave's only named FIX, open≥50 / every-seat≥1 restore targets.
  Git this run (G): landed commit `bffab25` committer clock, parent/child,
  per-file stat, blob equality with HEAD, ancestor and later-touch checks,
  one-commit-per-row count, the twenty-commit pass span, and the negative for
  the artefact's named sha `7a06d04b2981`. Artefact-stated (A): the payload's
  CHECK claims (grep 47, freshness dated=23, suite 5093), its undated-second
  READY block, and its previous-row LANDED clock. Filing decodes (D). All
  arithmetic recomputed this session with stdlib `datetime`; each result
  appears in the tables, none is asserted without its cells.
- **PLAN:** (1) stand-down check (Done-when 0) before the first edit — done:
  the slug is absent from the tree and from every ref this run; (2) replay the
  audited landing in git and place it in the twenty-commit pass; (3) re-run
  the artefact's named CHECKs on its landed blob; (4) per-leg evidence table
  with stated freeze times and n/p wherever the brief publishes no second;
  (5) findings and scored ranked rules with a winner and a first executable
  step; (6) the checker sub-agent runs the brief CHECK, the freshness tool
  and the full suite, and each DONE WHEN line is held against its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries
  the row id, every chain leg with its tier and n/p where unpublished, the
  landed sha and ≥5 dated sources (10 carried); ranked rules ≥3 scored with a
  winner and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave241-landing-1212.md`
  with the measured count on the READY line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note).

Stand-down (Done-when 0), checked 2026-12-13 before writing —
`ls studies/git36-wave241-landing-1212.md` fails, no commit in any ref touches
that path (`git log --all -- studies/git36-wave241-landing-1212.md` empty), so
no sibling row landed this slug first and this row writes it. The brief is
fully readable (no BRIEF-MIRROR needed); the audited row sits on fill11, not
on the 404-mirror list (fill5e/fill1i/fill7d in this brief's Other open
rows), so no wait and no rebuilt brief is recorded.

## Question

The wave241 lander swept twenty rows and zeroed twenty seats. For git36's
row — filed 2026-12-12T22:19:40Z, hub SEEN+READY 2026-12-13T00:12:54Z, landed
commit 00:26:34Z, LANDED note 00:30:28Z — what chain can honestly be
reconstructed from the brief and this clone, does the artefact's own audit
survive a re-run, was the row first-try, where does its 1054 s READY→LANDED
sit inside its wave, and what must the fleet do first so the next audit's
identity claims are durable rather than ephemeral?

Definitions (provenance per value; no clock is pooled across tiers):

- **G** = measured in git in this worktree this run; **B** = brief/hub-stated;
  **A** = artefact-stated inside a landed payload in this clone; **D** =
  derived this run by stdlib arithmetic on G+B+A; **M-text** = quoted by a file
  already in this clone; **n/p** = not published in the brief or this clone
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

- Audited row: filed 2026-12-12T22:19:40Z (D); hub SEEN+READY
  2026-12-13T00:12:54Z (B); landed commit 00:26:34Z (G); LANDED note 00:30:28Z
  (B). Claim, BURST-404, pulse and artefact seconds: n/p in both tiers (E2-E4).
- Wave241: the twenty wave commits 2026-12-13T00:25:43Z–00:27:48Z (G), span
  125 s; LANDED notes 00:29:57Z–00:31:39Z (B), span 102 s.
- Seat context: git36's previous LANDED note 2026-12-12T22:15:04Z (B-text,
  carried by the artefact at `studies/git36-wave231-landing-1212.md:8`);
  zeroing leader probes 2026-12-13T00:33:53Z and 00:36:34Z OPEN=0 (B, this
  brief); this row filed 2026-12-13T00:39:45Z (D).
- Cycle241 context (B, context only, never recomputed): scoped landed ≥1046;
  the restore targets open ≥50 and every-seat ≥1.

## Evidence table (2026-12-13, UTC; provenance per cell)

Tiers: **G** measured in git this run; **B** brief/hub-stated; **A**
artefact-stated; **D** derived this run by subtraction / row-id decode;
**B-text** quoted by a landed artefact; **n/p** not published.

| # | Event | Clock / value | Tier | Source |
|---|---|---|---|---|
| E1 | Row `t_261212221940799e09` filed (row-id encoding `261212221940`) | 2026-12-12T22:19:40Z | D (id decode; corroborated by the artefact's own header, `studies/git36-wave231-landing-1212.md:5`) |
| E2 | Row claim instant | n/p | hub-side; the clone holds no board event log, and `notes_of` drops the note `at` in-tree (`burst/supervisor.py:102-106`, code read this run) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE seconds | n/p | this brief publishes none for this row: its allocation line carries only SEEN+READY and done seconds (B-negative) |
| E4 | Artefact-internal READY stamp | date 2026-12-12 only; second n/p | A (`studies/git36-wave231-landing-1212.md:443` stamps its CHECK block by date; its READY block at `:492-506` carries no second) |
| E5 | Hub SEEN + READY (todo) | 2026-12-13T00:12:54Z | B (this brief allocation). The SEEN pytest line and the READY note are posted as separate notes by the supervisor (`burst/supervisor.py:537-538`); their individual seconds are n/p, only the combined second is published |
| E6 | READY sha named by the artefact | `7a06d04b2981` | A (`studies/git36-wave231-landing-1212.md:495`); **G-negative this run:** `git cat-file -t 7a06d04b2981` fails — not a valid object in this clone |
| E7 | Landed commit `bffab2565c54cac38c133f4a818dbb9e55b0ead2`: parent `5cd7b1c` (git39, 00:26:31Z), child `fe54a02` (git8, 00:26:39Z), 1 file / +511−0 (`studies/git36-wave231-landing-1212.md`), blob `a3b043f67263fd34d016dadef08fbdb3f182d6d0` byte-identical to HEAD's copy, ancestor of HEAD, author = committer `B4L Fleet <fleet@b4l.invalid>` | committer 2026-12-12T19:26:34−05:00 = 2026-12-13T00:26:34Z | G (`git show -s/--stat`, `git rev-parse`, `git merge-base --is-ancestor` rc=0, `git log bffab25..HEAD -- <path>` empty) |
| E8 | LANDED note (done_at) | 2026-12-13T00:30:28Z | B (this brief allocation) |
| E9 | Hub READY→LANDED latency (E5→E8) | 1054 s = 17m34s | D (B+B) |
| E10 | Landed-commit→LANDED-note offset (E7→E8) | 234 s | D (G+B) |
| E11 | Hub SEEN→landed commit (E5→E7) | 820 s = 13m40s | D (B+G) |
| E12 | Row service, filed→LANDED (E1→E8); filed→SEEN stall (E1→E5) | 7848 s = 2h10m48s; stall 6794 s = 1h53m14s = 86.57% of service | D (D+B) |
| E13 | Second commit naming the row, or a FIX note against it | none — `git log --all --grep t_261212221940799e09` = 1 commit (`bffab25`); this brief names git23 as the wave's FIX chain, not git36 | G + B |
| E14 | Re-run of the artefact's own named CHECKs on its landed blob (blob = HEAD's copy, E7): its READY claims grep = 47, freshness `dated=23 oldest=2026-12-09 reference=2026-12-12`, suite 5093 passed | grep measured 47; freshness `dated=23 oldest=2026-12-09 reference=2026-12-12` — both reproduce exactly; the suite figure is quoted history from its checker, not re-asserted here | G (this run, 2026-12-13) against A claims at `studies/git36-wave231-landing-1212.md:445-451,496-498` |
| E15 | git36's previous LANDED note (row `t_261212195809230e78`) | 2026-12-12T22:15:04Z | B-text (`studies/git36-wave231-landing-1212.md:8`) |
| E16 | Zeroing leader probes; this row filed | 2026-12-13T00:33:53Z and 00:36:34Z OPEN=0 (B); this row 00:39:45Z (D) | B + D (id decode `261213003945`) |
| E17 | Cycle241 context: scoped landed ≥1046; open ≥50 / every-seat ≥1 restore targets | counts | B (brief, context only) |

## Stage durations (stdlib `datetime` from E1, E5, E7, E8, E15, E16)

| Leg | From → To | Seconds | Reading | Provenance |
|---|---|---:|---|---|
| previous LANDED note → audited row filed | 2026-12-12T22:15:04Z → 22:19:40Z | 276 | refill reaction | D (B-text+D) |
| filed → pulse / claim / mirror | → n/p (E2, E3) | — | unpublished split inside the stall | — |
| filed → hub SEEN+READY (stall) | 22:19:40Z → 2026-12-13T00:12:54Z | **6794 = 1h53m14s** | pickup stall, 86.57% of service | D (D+B) |
| hub SEEN+READY → landed commit | 00:12:54Z → 00:26:34Z | **820 = 13m40s** | seat-side wait for the lander's pass | D (B+G) |
| landed commit → LANDED note | 00:26:34Z → 00:30:28Z | **234 s** | lander per-row offset | D (G+B) |
| **hub READY → LANDED (the brief's latency)** | 00:12:54Z → 00:30:28Z | **1054 s = 17m34s** | 6794 s of pre-SEEN stall excluded | D (B+B) |
| artefact READY → anything | date only (E4) | — | no A second exists; no leg computed | — |
| **row service (filed → LANDED note)** | 22:19:40Z → 00:30:28Z | **7848 s = 2h10m48s** | the leg the seat owns | D (D+B) |
| LANDED note → zeroing probe 1 | 00:30:28Z → 00:33:53Z | 205 | idle-at-probe | D (B+B) |
| probe 1 → this row filed | 00:33:53Z → 00:39:45Z | **352 = 5m52s** | refill reaction after the wave | D (B+D) |
| probe 2 → this row filed | 00:36:34Z → 00:39:45Z | 191 | same reaction, later probe | D (B+D) |
| **seat-zero epoch** (previous LANDED → probe 1) | 2026-12-12T22:15:04Z → 2026-12-13T00:33:53Z | **8329 s = 2h18m49s** | 276 + 7848 + 205 = 8329, exact | D |

Inside the 8329 s epoch: row service 7848 s = **94.22%**, reactive legs
481 s = 5.78% (refill 276 s + idle-at-probe 205 s). Inside row service the
pre-SEEN stall is 6794 s = **86.57%**, and the hub READY→LANDED land leg is
1054 s = 13.43% (D).

## Wave241 — git36's place in the twenty-commit pass (G joined to B)

The twenty wave commits are parent-contiguous on the main line (measured this
run: `5cd7b1c` (git39, 00:26:31Z) → `bffab25` (git36, 00:26:34Z) → `fe54a02`
(git8, 00:26:39Z)); git36 is position 14 of 20 chronologically, first commit
`9f0d767c` (git49, 00:25:43Z), last `a4e7b78a` (git41, 00:27:48Z), span 125 s
(G). The twenty LANDED notes span 102 s (00:29:57Z–00:31:39Z, B). Commit→note
offsets at the ends and at git36: git49 254 s, **git36 234 s**, git41 231 s
(D) — the pass writes commits first, notes after, at a roughly constant
offset that shrinks slightly across the pass.

READY→LANDED for all twenty seats, recomputed D from the brief's B seconds
(git23 counted from its re-READY 00:16:36Z per its FIX chain; git38's SEEN
second is brief-approximate, marked `~` in the brief):

| Statistic | Seconds | Seat(s) |
|---|---:|---|
| minimum | 425 | git41 (SEEN 00:24:34Z, the wave's latest) |
| median | 1053 | the 1053 s cluster (git5, git7 and one more at 1053) |
| **git36** | **1054** | **rank 12 of 20 ascending; within 1 s of the median** |
| mean | 1008.1 | — |
| maximum | 1193 | git49 (SEEN 00:10:04Z, the wave's earliest; commit first, offset 254 s) |

Sorted band (D): 425, 900, 905, 957, 976, 990, 1016, 1044, 1053, 1053, 1053,
**1054 (git36)**, 1056, 1058, 1064, 1082, 1083, 1095, 1106, 1193. Eighteen of
twenty seats land inside [900 s, 1106 s]; the two outliers are explained by
their SEEN seconds, not by seat behaviour after SEEN — git41's SEEN was
posted minutes after the pass's first commits, git49 slept longest between
SEEN and the pass reaching it (939 s seat wait, D).

## Findings

**F1 — The landing is identity-measured, and the recipe is durable.** Exactly
one commit on the main line names row `t_261212221940799e09` (`bffab25`), it
adds exactly one file (511 lines, the audited artefact), its blob `a3b043f`
is byte-identical to HEAD's copy, it is an ancestor of HEAD, and no later
commit touches the path (E7/E13). Row-grep + path + blob equality recovers
the squash from any later clone, with no board access needed.

**F2 — The audited auditor's CHECK claims survive a re-run on its landed
blob.** Grep reproduces its claimed 47 exactly and freshness reproduces
`dated=23 oldest=2026-12-09 reference=2026-12-12` exactly (E14) — unlike the
wave218 artefact, whose count was off by its own READY block
(`studies/git36-wave231-landing-1212.md:320-326`), the wave231 payload's
counts were measured on its final text. Its suite figure (5093 passed) stands
as labelled history from its checker on its branch state; this row re-runs
the suite on its own branch (CHECK below) and does not re-assert the old
number.

**F3 — The artefact's named READY sha is ephemeral evidence.** The payload
names `7a06d04b2981` as its READY sha and records that it verified the object
at placement time (`studies/git36-wave231-landing-1212.md:495,501-503`). In
this clone on 2026-12-13 that object is not valid (E6, G-negative): the
pre-squash branch object did not survive into the landed history this clone
sees. The lineage has now tried both postures — wave218 named no sha at all
(M-text, `studies/git36-wave231-landing-1212.md:330-333`), wave231 named one
that vanishes — and F1's squash recipe is the only identity that persists.
An A-stated sha is labelled evidence about the branch at writing time, never
a durable pointer.

**F4 — First-try at every level the clone can see.** One commit names the
row, no later touch of the path, payload scope met (one file, +511), both
re-runnable CHECK claims reproduce (E13/E14), and this brief names git23 —
not git36 — as the wave's only FIX chain (E13). Contrast git23 in the same
brief: RED-push → pulse → SEEN+READY → FIX round-1 → re-READY → LANDED; no
such round exists for git36's row at commit or brief level.

**F5 — The published chain resolution did not improve on the predecessor's
lesson.** The wave231 audit's winner was to meter pulse / first-activity /
hub-SEEN seconds separately
(`studies/git36-wave231-landing-1212.md:356-363`). This brief still publishes
only the combined SEEN+READY second for git36: claim, BURST-404, pulse,
BRIEF-MIRROR and the artefact's own second are n/p (E2-E5). The stall
(6794 s) therefore cannot be split into board-silence vs seat-work this
time — the exact blind spot F3 of the predecessor audit named. (A studies
row cannot implement board ingest; the meter belongs to a builder row, which
is why it is ranked, not claimed fixed, below.)

**F6 — The land leg is the wave's median; the stall is the story again.**
1054 s against a 1053 s median and 1008.1 s mean, with an 820 s seat wait +
234 s offset behind it: nothing about git36's landing was extreme in either
direction. The pre-SEEN stall is 86.57% of its 7848 s service and 6.5× its
entire land leg; optimising post-SEEN handling for this seat could recover
at most the 820 s wait, and the wave's own band shows that wait is the
lander's pass position, not seat behaviour.

**F7 — The seat-zero epoch closed at 8329 s with 94.22% service, and refill
keeps shrinking.** 276 s refill + 7848 s service + 205 s idle-at-probe =
8329 s exactly (stage table). Against this seat's previous epoch (875 s
refill, 9189 s total, `studies/git36-wave231-landing-1212.md:335-341`),
refill fell to 276 s and the post-wave reaction to this fill20 row was
352 s from probe 1 (E16). The epoch's cost remains the pre-SEEN stall inside
service, not refill or probe idleness.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost/risk 0.30 (5 = cheapest to adopt today, no new
cap added), measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | Quote durable identity only: the squash sha recovered by row-grep + path + blob equality, and label any pre-squash agent sha as ephemeral A-evidence. Measured here: the artefact's named sha `7a06d04b2981` is not a valid object in this clone (E6), while `bffab25` + blob `a3b043f` = HEAD recovers the landing exactly (E7/F1); wave218's no-sha refusal and wave231's vanishing sha are the two failure modes this rule replaces | 5 | 5 | 5 | **5.00** |
| 2 | Publish the chain seconds separately (claim, pulse, SEEN pytest, READY) at ingest, instead of one combined SEEN+READY second — carrying the wave231 winner rule forward, since it is still n/p here. Measured here: E2-E5 are n/p, so git36's 6794 s stall (86.57% of service) cannot be split into board-silence vs seat-work at all | 5 | 4 | 5 | **4.70** |
| 3 | In every audit, re-run the audited payload's named CHECKs on its landed blob and label suite figures as branch-state history. Measured here: grep 47 and freshness dated=23 reproduce exactly (E14), the 5093 suite figure does not transfer across branch states and is quoted, not re-asserted | 4 | 5 | 4 | **4.30** |
| 4 | Judge a seat's land leg against its wave's READY→LANDED band, never in isolation. Measured here: git36 1054 s sits 1 s above the 1053 s median of twenty, inside an eighteen-seat [900 s, 1106 s] band whose two outliers are SEEN-second artefacts (git41 425 s, git49 1193 s) | 4 | 5 | 4 | **4.30** |
| 5 | Decompose seat-zero epochs into refill + service + idle-at-probe before blaming any leg. Measured here: 276 + 7848 + 205 = 8329 s at 94.22% service; refill shrank from this seat's previous 875 s to 276 s while the stall kept 86.57% of service | 3 | 5 | 4 | **3.90** |

**Winner: rule 1 (5.00). DO THIS FIRST:** in every study and READY-adjacent
record, carry the landed squash identity by the F1 recipe (row-grep → commit
→ path stat → blob = HEAD, ancestor check) and mark any agent-side pre-squash
sha as A-tier ephemeral. The evidence is this row's own pair: `7a06d04b2981`
named and verified at writing time, unresolvable one landing later (E6);
`bffab25`/`a3b043f` recoverable from any later clone (E7).

Rule 2 is the predecessor audit's winner, still unimplemented at brief
resolution (F5): the board keeps note seconds hub-side and `notes_of` drops
them in-tree (`burst/supervisor.py:102-106`), so the split belongs at ingest
in a builder row, not in a study. Rule 3 is this audit's re-run discipline
applied to the auditor (F2). Rule 4 keeps a wave's queue position from being
read as seat performance (F6). Rule 5 keeps the epoch arithmetic honest so
refill improvements (875 s → 276 s) are visible instead of averaged away.

First executable step (this cycle, no behaviour change in a studies row): a
future builder row adds, at ingest, per-note `at` seconds for claim / pulse /
SEEN-pytest / READY, with fixtures from this row (filed 22:19:40Z → SEEN+READY
00:12:54Z with all internal splits n/p, E2-E5) and from the wave231 row (pulse
21:02:05Z → artefact stamp 21:22:55Z → hub SEEN 22:03:16Z,
`studies/git36-wave231-landing-1212.md:183-185`), plus a red-first test that
fails when a brief publishes a combined SEEN+READY second with no split. The
same row may adopt rule 1's identity recipe in study templates, with
`bffab25`/`a3b043f` and the vanished `7a06d04b2981` as its fixtures.

## Sources

All rows dated; age class per this file's thresholds (tool/data ≤60 d, method
≤2 y from the 2026-12-13 study date; proven math flagged below, not counted).
In-threshold dated sources: 10. Reference date: the `Study date:` line above.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill20 allocation: SEEN+READY 00:12:54Z, LANDED 00:30:28Z, the other nineteen seats' seconds, probes 00:33:53Z / 00:36:34Z OPEN=0, git23 FIX chain, scoped landed ≥1046, open≥50 / every-seat≥1) | 2026-12-13 | row t_26121300394565db77 | tool, ≤60 d |
| 2 | Git measurements this run: landed commit `bffab25` (committer 2026-12-13T00:26:34Z, parent `5cd7b1c`, child `fe54a02`, 1 file +511−0), blob `a3b043f` = HEAD's copy, ancestor rc=0, later-touch empty, one commit naming the row; twenty-commit pass 00:25:43Z–00:27:48Z; `7a06d04b2981` not a valid object | 2026-12-13 | `git show -s`, `git show --stat`, `git rev-parse`, `git merge-base`, `git log --all --grep`, `git cat-file -t` (this run) | tool, ≤60 d |
| 3 | The audited artefact: its header clocks, CHECK claims (grep 47, freshness dated=23, suite 5093), dated-second-free READY block naming `7a06d04b2981`, previous-row LANDED 2026-12-12T22:15:04Z, wave218 no-sha lineage | 2026-12-12 | studies/git36-wave231-landing-1212.md:5,8,330-333,443-451,492-506 | tool, ≤60 d |
| 4 | Re-run of the artefact's named CHECKs on its landed blob this run: grep = 47 (claimed 47); freshness `dated=23 oldest=2026-12-09 reference=2026-12-12` (claimed 23) | 2026-12-13 | this run (`grep -cE`, `python3 tools/study_freshness_check.py`) | tool, ≤60 d |
| 5 | The supervisor's routes: `notes_of` drops the note `at`, and SEEN-then-READY are posted only after a green pytest on the pushed branch | 2026-12-13 (code read) | burst/supervisor.py:102-106,537-538 | tool, ≤60 d |
| 6 | The land gate's decision set (newest READY, FIX-after-READY hold, sha-prefix): it consumes hub notes, never artefact stamps | 2026-12-13 (code read) | superleader/land_gate.py:115-125 | tool, ≤60 d |
| 7 | The freshness rule this file is judged by (tool ≤60 d, method ≤2 y; reference date from the `Study date:` line) | 2026-12-13 (code read) | tools/study_freshness_check.py:4-8,30,73-77 | tool, ≤60 d |
| 8 | The kit rules this row operationalizes: FIRST-GO STUDY note before first edit; fill idle agents and open rows now (H01) | 2026-12-13 (code read) | burst/KIT_PREAMBLE.txt:17,19 | method, ≤2 y |
| 9 | The in-tree record that `tools/test_study_door.py` is absent and the embedded STUDY note is the FIRST-GO record | 2026-12-11 | tests/test_fill12_cohort_completion_1210.py:93 | tool, ≤60 d |
| 10 | This seat's previous epoch (875 s refill, 9189 s total, 89.40% service) and the three-clock meter this row's rule 2 carries forward | 2026-12-12 | studies/git36-wave231-landing-1212.md:335-341,356-363 | method, ≤2 y |

Dated sources inside their class: S1-S10 = 10. Interval, subtraction, share,
median, mean and epoch arithmetic over the dated G+B+A clocks above is proven
math, flagged here and excluded from that count. Claim, pulse, mirror and
SEEN/READY split seconds are n/p wherever graded above; no number rests on an
invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the claim / pulse / SEEN / READY split seconds,
  E2-E5 stop being n/p, F5 is superseded, and rule 2's fixture values here
  (all n/p) are replaced — the B-combined legs (E9, E12) are unaffected.
- If the branch object `7a06d04b2981` is recovered from a runner reflog, E6's
  G-negative becomes clone-relative ("absent in this clone") rather than
  absolute; F1's durable-identity claim does not depend on it.
- If a FIX round for the audited row is later found, it would appear as a
  second commit naming the row (E13) or a FIX note in a hub export, and F4
  would weaken to "first-try at commit level, unverified hub-side".
- If the hub recounts any wave241 SEEN or LANDED second (notably git38's
  approximate SEEN second), the band statistics in the wave section are
  recomputed, not patched; git36's own B cells are superseded only by a hub
  recount of its two seconds.
- The previous LANDED note (E15) is carried by the artefact's brief, not
  re-observed at the hub; if the hub disagrees, F7's epoch is recomputed
  from the hub's value.
- This file audits study rows, not code behaviour; if a later audit lands a
  second copy of this slug from another row, this file is the stand-down
  loser and writes nothing more.

## CHECK output (measured 2026-12-13; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave241-landing-1212.md` → 50 lines (≥5 required; the
  evidence and source tables carry 10 dated source rows).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git36-wave241-landing-1212.md` → exit 0, no STALE line
  (`dated=15 oldest=2026-12-09 reference=2026-12-13`).
- Audited payload's own CHECK re-run (E14): `grep -cE` = 47 = its claimed 47;
  freshness `dated=23 oldest=2026-12-09 reference=2026-12-12` = its claimed 23.
- Ghost/identity checks (E6/E7/E13): artefact sha `7a06d04b2981` not a valid
  object (`git cat-file -t` fails); squash `bffab25` blob `a3b043f` = HEAD,
  ancestor rc=0, later-touch empty; exactly 1 commit naming the audited row.
- Derived-number audit (stdlib, this run): hub READY→LANDED 1054 s; offset
  234 s; seat wait 820 s; row service 7848 s; pre-SEEN stall 6794 s (86.57% of
  service); epoch 276+7848+205 = 8329 s, service share 94.22%; refill 276 s;
  probe1→this-row 352 s; wave commit span 125 s, note span 102 s over twenty
  commits; READY→LANDED band [425 s, 1193 s], median 1053 s, mean 1008.1 s,
  git36 rank 12 of 20 at 1054 s. All match the tables above.
- Full suite: `python3 -m pytest -q` → `5093 passed, 4 skipped, 312 xfailed`,
  exit 0 (checker sub-agent, this run, on the first-commit state; the commits
  after it only fill these measured numbers into this same file).

## Row note (for row t_26121300394565db77)

Stand-down (Done-when 0): checked 2026-12-13 before the first edit — the slug
is absent from the tree and from every ref; no sibling row landed it first.
The brief was fully readable (no BRIEF-MIRROR), and the audited row's fill11
origin is not on the 404 list, so this row neither waited nor rebuilt a
brief. Only this one studies file is added by this row; the pre-existing
unstaged harness `opencode.json` edit is untouched per the Scope note.

Chain in one line: filed 2026-12-12T22:19:40Z → (claim / BURST-404 / pulse /
mirror seconds n/p, E2-E3) → artefact date-only stamp 2026-12-12 (A, E4) →
hub SEEN+READY 2026-12-13T00:12:54Z (B, combined second) → landed commit
`bffab25` 00:26:34Z, position 14 of the twenty-commit 125 s pass → LANDED
note 00:30:28Z → probes 00:33:53Z / 00:36:34Z OPEN=0 → this row filed
00:39:45Z. Stall 6794 s = 86.57% of the 7848 s service; hub land 1054 s
(820 s seat wait + 234 s offset) at the wave median 1053 s; epoch 8329 s at
94.22% service; first-try; the artefact's named sha `7a06d04b2981` is not a
valid object in this clone.

Lesson ranked 1st: quote durable identity only — squash recovered by
row-grep + path + blob equality — and label pre-squash agent shas ephemeral;
this row holds the pair that proves it (`7a06d04b2981` vanished, `bffab25`
recoverable).

READY note (for row t_26121300394565db77):

```
READY burst/t_26121300394565db77 0475f43ee6dd
SEEN: grep -cE date = 50; freshness exit 0 (no STALE, dated=15, oldest 2026-12-09);
      pytest full suite green 5093 passed 4 skipped 312 xfailed (checker, this run); landing bffab25 blob a3b043f == HEAD;
      wave pass 20 commits 125 s, epoch 8329 s at 94.22% service, land 1054 s at wave median 1053 s
```

READY record: the sha above is recorded from the live first commit carrying
this file (`git cat-file -t` verified at placement time; later commits on
this branch only refine this same file in place). Posting the note is
lead-side (the board transport is network-only and this environment allows
no network call), so the note is written here verbatim rather than claimed
as posted — the same practice the audited payload recorded at its lines
501-506.

## FILES

`studies/git36-wave241-landing-1212.md` (new file; only file changed on this
branch)
