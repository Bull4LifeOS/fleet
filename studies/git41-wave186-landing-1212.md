# git41 wave186 landing: row t_261212114929bf8c72 filed 2026-12-12T11:49:29Z (D) -> squash 2026-12-12T13:40:33Z (G, 031f743) -> board LANDED 2026-12-12T13:44:02Z (B); 6664 s of batch wait then a 209 s squash->board leg

Study date: 2026-12-12
Row: t_261212134806ee36b5 (git41, SL-GOAL fill18 / cycle186 replacements)
Slug: studies/git41-wave186-landing-1212.md
Landed row: t_261212114929bf8c72 (git41, SL-GOAL study
`git41-wave175-landing-1212` [fill23]; board done 2026-12-12T13:44:02Z per
this row's brief allocation)
Landed content: `studies/git41-wave175-landing-1212.md` (322 lines), squash
031f743ba88b9ad8ece0a6d2a36c86e41fb8b928

Freeze times, each stated on the line that uses it (never smoothed):
burst wave186 board flips 2026-12-12T13:43:50Z to 2026-12-12T13:44:47Z
(57 s span, 19 git rows, brief); leader probe 2026-12-12T13:44:47Z
(OPEN=0 for each of the 18 allocated seats, brief); the 19 squash commits
measured in this worktree span 2026-12-12T13:40:06Z to 2026-12-12T13:41:37Z
(91 s, G); this row was filed 2026-12-12T13:48:06Z (D); repo freeze in this
worktree HEAD `a578f34023ba` = `origin/main` (committer 2026-12-12T15:40:04Z),
wall clock of this study 2026-12-12T17:26:36Z UTC (`date -u`, measured this
session). The board is not in this clone, so no board clock is recomputed here.

At the brief freeze, the other open rows cited by the brief were: READY rows
possibly still landing (git20, git11-plan), 10 fill16 rows claimed BURST
brief-404 (mirror lag), the git15 row claimed/open for the lead after rc125
doors failed at 13:43:35Z (evidence only), 7 HELP-blocked rows still blocked
(git29/git41 seats below: blocked rows are separate from landed ones), and one
git4 READY-flipped blocked row; scoped landed >= 827 (cycle186). This brief
itself is readable, so the BRIEF-MIRROR wait never triggered for this row.

At the brief freeze, git41's separate HELP-blocked row `t_26121102222091a7de`
stayed blocked: first HELP 2026-12-11T04:36:33Z, 33.12 h to this row's board
LANDED and 33.14 h to the probe, with no release on any evidence in this
clone (separate blocked-row section below).

Stand-down (Done-when 0): `studies/git41-wave186-landing-1212.md` was absent
at build start. A direct path check returned no such file, `ls studies/ |
grep wave186` returned no hit, and no history entry names that exact path, so
no sibling row landed this slug first and nothing is stood down. The five
unreachable commits visible in this worktree belong to sibling fill18 seats
(git43, git44, git50), not to this seat.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree, present before this row's first edit (in-tree precedent
`studies/git41-wave175-landing-1212.md:20-25`). It is not this row's work; it
is restored before the final status check and never staged. After this row's
commit the branch diff lists exactly one path, this file.

## STUDY note (FIRST-GO, written before this file's first edit)

- ASKS: audit git41's just-landed row `t_261212114929bf8c72` end to end on
  labelled clocks — filing -> claim/SEEN -> branch commit -> READY (at/by/sha)
  -> squash -> board LANDED note — with the exact LANDED sha, READY->LANDED
  answered as a point value where evidence allows or as a stated bound where
  it does not, a first-try vs FIX verdict, whether the landed change is
  content-equivalent to the branch head, whether any brief-404/mirror lag
  touched the row, >=5 dated sources inside thresholds, and a ranked fleet
  lesson (first = do first). One new file only: this slug. Also note git41's
  separate blocked row without conflating the two row ids.
- BEST: reuse-after-audit of three landed predecessors that already fix the
  method — `studies/git41-wave175-landing-1212.md` (labelled G/B/D clocks, the
  READY-instrumentation gap it names as rank 2), `studies/git7-wave196-landing-1212.md`
  (tree equivalence instead of sha equality; READY sha kept apart from the
  squash sha), and `studies/git41-wave38-landing-1212.md` (blocked-row section
  and no-conflation discipline). What no prior file holds: this row's squash
  batch is 19 commits wide while its board flip span is 57 s and its squash
  span is 91 s, so the lag runs 224 s -> 190 s (compression of exactly 34 s)
  and the 18 seats split into four filing cohorts whose filed->squash legs
  range 47.3-123.5 min. Those facts are the gap this file owns.
- DATA: measured 2026-12-12 in this clone unless labelled B: squash
  `031f743ba88b9ad8ece0a6d2a36c86e41fb8b928`, committer/author
  2026-12-12T13:40:33Z, parent `207a33eb659a`, 1 file +322
  (`studies/git41-wave175-landing-1212.md`), blob
  `2ba61f911990ce0cc351d5bfce29f597c576cb2e` equal to the HEAD blob; the 18
  brief-allocated seats' squash commits re-measured from `git log` with the
  board done times relayed by the brief; this row's HEAD and `origin/main`
  level; the blocked row's branch commit `e71b1ae` and its non-ancestry of
  HEAD. Brief (B): wave board window 2026-12-12T13:43:50Z-13:44:47Z (57 s, 19
  git rows), probe 2026-12-12T13:44:47Z, 18 allocated seats, scoped landed
  >= 827, other open rows above. Claim/SEEN, READY instant and READY sha are
  absent from the clone and stay bounded, never invented.
- PLAN: (1) stand-down check; (2) evidence table with a provenance tier per
  cell (G git-measured / B brief-relayed / D decoded from the row id); (3)
  recompute every interval with stdlib `datetime`; (4) cohort check over the
  18 seats on both clocks; (5) prove squash equivalence by blob identity and
  subject/stat, not sha equality; (6) read what the landed content is and
  whether a FIX round is named; (7) separate blocked-row section; (8) >=5
  dated sources; (9) ranked conclusion with the winner first; (10) checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite, and
  its output is recorded below.
- DONE-10/10: evidence table carrying the row id, timestamps and LANDED sha
  with freeze times stated; READY->LANDED reported as a stated bound because
  READY is absent in-clone; first-try/FIX and mirror-lag verdicts stated as far
  as evidence reaches; separate blocked row `t_26121102222091a7de` accounted;
  >=5 dated sources inside thresholds (freshness exit 0); ranked conclusion
  with the winner first; `git status` shows only this one studies file added;
  full `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git41's subject row was flipped done at 2026-12-12T13:44:02Z, 45 s before
the 13:44:47Z probe that read OPEN=0 for the seat, leaving the seat with no
open work. The row was filed much earlier, at 2026-12-12T11:49:29Z (D), and
its squash commit `031f743` carries the fill23 study
`studies/git41-wave175-landing-1212.md` on main. Which chain legs are
repo-provable, how long was READY->LANDED, was the landing first-try, is the
landed change content-equivalent to the branch head, and what is the one fleet
rule this single row supports?

Answer the stamps force: the squash batch is 91 s wide and the board flips are
57 s wide, so the 57 s "wave" is a publisher burst, not lander speed (F2); the
row spent 6664 s in filing-to-squash, 96.96% of its filed->LANDED life, and
four filing cohorts converged on one 91 s squash batch (F3); READY->LANDED is
bounded at 209 s <= x <= 6873 s because no READY instant survives in-clone
(F1); the row is first-try-in-evidence with one squash and no FIX note (F5);
19 git rows are 18 seats plus one non-seat study row (F4); and every absent
leg is named, never zero-filled (F6).

## Evidence boundary (read before the tables)

- **Git-measured (label G)** — read from commit objects in this clone,
  2026-12-12: the squash `031f743`, its parent, author/committer time, stat and
  blob; the 19 commits inside 13:40:06Z-13:41:37Z; the branch commit `e71b1ae`
  of the separate blocked row; HEAD and `origin/main`.
- **Brief-relayed (label B)** — this row's fill18 brief (row
  `t_261212134806ee36b5`): the 18 seat -> row allocation and each subject
  row's board done time, the wave window 13:43:50Z-13:44:47Z (57 s, 19 git
  rows), the probe at 13:44:47Z, the other open rows, and scoped landed
  >= 827 (cycle186). No board file in this clone carries these stamps, so they
  are quoted, never recomputed.
- **Decoded from the row id (label D)** — the first 12 digits as
  `YYMMDDHHMMSS` UTC: the subject row reads 2026-12-12T11:49:29Z; this refill
  row reads 2026-12-12T13:48:06Z. D clocks are labelled inferences and no
  finding rests on one alone.
- **Gate-coded (label G-code)** — `superleader/land_gate.py:110-159` lands only
  when a SEEN note precedes the newest READY, no FIX follows it, and the READY
  names the branch head. So board-side SEEN and READY notes existed before the
  squash, and the READY instant is <= the squash instant. Their exact instants
  and texts are brief-side, not in this clone.
- **Absent (named, never filled)** — the claim instant, the SEEN and READY
  note texts, the READY sha, the branch commit of the landed row (the upstream
  branch ref was deleted after landing), any FIX note text, and any
  brief-404/mirror leg for this row. `git fsck --unreachable` in this worktree
  lists five commits, all sibling fill18 studies; none names
  `t_261212114929bf8c72`. Each absence bounds a named claim; none is read as a
  measured zero.

## Evidence table — subject-row chain (all UTC, 2026-12-12, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_261212114929bf8c72` filed (id-stamped; fill23 refill) | 11:49:29Z | 0 (origin) | D: row id; also the landed content `studies/git41-wave175-landing-1212.md:125` |
| E2 | Claim instant (not in clone) | absent | 11:49:29Z <= claim <= branch commit | D/G bound: filing <= claim <= commit |
| E3 | Branch commit of the landed row (ref deleted; not in clone) | absent | 11:49:29Z < commit <= 13:40:33Z | D/G bound: filing <= commit <= squash; `git fsck` has no such commit |
| E4 | Squash `031f743ba88b9ad8ece0a6d2a36c86e41fb8b928`: `SL-GOAL study git41-wave175-landing-1212 [fill23] (burst agent git41, row t_261212114929bf8c72)`, parent `207a33e`, 1 file / 322 insertions | 13:40:33Z | 6664 s after E1; 209 s before E5 | G: `git show`/`git log`/`git rev-parse` this session |
| E5 | Board LANDED flip for the subject row (brief done time) | 13:44:02Z | 209 s after E4; 6873 s after E1 | B: this row's allocation (git41) |
| E6 | Leader probe freeze: 18 allocated seats OPEN=0 | 13:44:47Z | 45 s after E5 | B: this row's brief intent |
| E7 | This fill18 row `t_261212134806ee36b5` filed (the refill) | 13:48:06Z | 199 s after E6 | D: row id; deltas vs B clocks |
| E8 | Wave width: 18-seat squash commits span 13:40:06Z-13:41:37Z (91 s); board flips span 13:43:50Z-13:44:47Z (57 s); 19 git rows in the batch (18 seats + git11's fill8 study `2f2cec3`, row `t_26121212021398c545`) | 13:40:06Z-13:44:47Z | 91 s vs 57 s spans | G: `git log` subjects; B: wave window and 19-row count |
| E9 | Repo freeze in this worktree: HEAD `a578f34023ba` = `origin/main`, no commits ahead/behind; `e71b1ae` (blocked row's branch) is not an ancestor of HEAD | 15:40:04Z (committer) | wall clock 17:26:36Z | G: `git log -1` / `git rev-list --left-right` / `merge-base` this session |

Legs recomputed with stdlib `datetime`, 2026-12-12:

- filed -> squash 6664 s = 111.07 min (E1 -> E4); squash -> board LANDED
  209 s = 3.48 min (E4 -> E5); filed -> board LANDED 6873 s = 114.55 min
  (E1 -> E5).
- squash -> probe 254 s; board LANDED -> probe 45 s (E5 -> E6); probe -> this
  row's filing 199 s (E6 -> E7).
- Composition of filed -> LANDED: 6664/6873 = 96.96% is the
  filing-to-squash (batch) leg; 209/6873 = 3.04% is squash-to-board.
- READY -> LANDED: **not computable as a point value in this clone** — no
  READY instant or sha survives (boundary). Gate code forces
  READY <= squash (E4), so the lower bound is squash -> LANDED = 209 s; the
  landed content quotes its own filing and the 11:46:38Z predecessor probe
  (`studies/git41-wave175-landing-1212.md:125`), so the branch commit, hence
  READY, is after 11:49:29Z and the upper bound is filed -> LANDED = 6873 s
  (114.55 min). The honest statement is **209 s <= READY -> LANDED <= 6873 s**;
  quoting either endpoint alone would be invented.

## Cohort table — 18 allocated seats (G squash -> B board, in squash order)

| Seat | Squash (G) | Board done (B) | Lag (s) | Filed (D) | Filed->squash (min) |
|---|---|---|---|---|---|
| git2 | 13:40:06 | 13:43:50 | 224 | 12:52:47 | 47.32 |
| git23 | 13:40:22 | 13:43:56 | 214 | 11:38:06 | 122.27 |
| git32 | 13:40:28 | 13:43:59 | 211 | 11:49:18 | 111.17 |
| git41 | 13:40:33 | 13:44:02 | 209 | 11:49:29 | 111.07 |
| git8 | 13:40:36 | 13:44:05 | 209 | 11:49:08 | 111.47 |
| git17 | 13:40:39 | 13:44:07 | 208 | 11:37:58 | 122.68 |
| git26 | 13:40:43 | 13:44:11 | 208 | 11:38:11 | 122.53 |
| git5 | 13:40:47 | 13:44:13 | 206 | 11:49:04 | 111.72 |
| git44 | 13:40:52 | 13:44:17 | 205 | 11:49:31 | 111.35 |
| git50 | 13:40:59 | 13:44:19 | 200 | 11:49:41 | 111.30 |
| git14 | 13:41:05 | 13:44:22 | 197 | 11:37:55 | 123.17 |
| git38 | 13:41:11 | 13:44:26 | 195 | 11:38:16 | 122.92 |
| git29 | 13:41:16 | 13:44:30 | 194 | 11:49:14 | 112.03 |
| git35 | 13:41:20 | 13:44:33 | 193 | 11:49:23 | 111.95 |
| git47 | 13:41:24 | 13:44:37 | 193 | 11:49:36 | 111.80 |
| git4 | 13:41:28 | 13:44:42 | 194 | 12:52:48 | 48.67 |
| git43 | 13:41:33 | 13:44:44 | 191 | 12:02:18 | 99.25 |
| git25 | 13:41:37 | 13:44:47 | 190 | 11:38:09 | 123.47 |

Derived (2026-12-12): lag range 190-224 s, mean 202.28 s, n=18; squash span
91 s, board span 57 s; G order == B order 18/18 (no inversions); git41 is 4th
in both orders with lag 209 s. The lag falls from 224 s to 190 s across the
batch — a compression of exactly 34 s, which is the difference between the
91 s squash span and the 57 s board span. The only 1 s wobble is git4
(lag 194 after git47's 193), consistent with second-resolution stamps.

Four filing cohorts (D) converged on the one 91 s squash batch: six seats
filed 11:37:55Z-11:38:16Z (filed->squash 122.27-123.47 min), nine filed
11:49:04Z-11:49:41Z (111.07-112.03 min), git43 at 12:02:18Z (99.25 min), and
git2/git4 at 12:52:47Z-12:52:48Z (47.32-48.67 min). The spread is 76.15 min
of filing time inside one 91 s squash batch.

## Squash equivalence — blob and subject, not sha

- Subject names seat + row id: `... (burst agent git41, row
  t_261212114929bf8c72)`; stat is exactly one file
  (`studies/git41-wave175-landing-1212.md`, 322 insertions), re-measured
  2026-12-12 via `git show --stat 031f743`.
- Blob identity: `studies/git41-wave175-landing-1212.md` at `031f743` and at
  HEAD are the same blob (`2ba61f911990ce0cc351d5bfce29f597c576cb2e` both,
  `git rev-parse` this session). The change the board calls LANDED is
  byte-for-byte the study on main: equivalence holds at the squash leg.
- The READY object for this row is not in this clone (no READY sha is quoted
  anywhere in-clone) and the branch ref was deleted after landing, so a
  READY-tree -> squash-tree diff cannot be run here. The strong claim
  available is exactly: squash-to-main byte identity + subject/stat naming
  this row. Nothing stronger is claimed.

## What the landed content is

The squash introduces one new study file, 322 lines, whose own subject is the
previous wave's landing (row `t_261212103436a3a7ed`, squash `5b4843cf`, board
LANDED 2026-12-12T11:43:56Z). It is documentation, not code: no test file is
touched and no runtime module changes. Its own header still records the
predecessor chain and calls its READY instant absent
(`studies/git41-wave175-landing-1212.md:1-15`). In other words, the wave-186
row landed a wave-175 audit — the recursive point this study owes: the audit
that diagnosed batch latency was itself held in the batch for 111.07 min.

## First-try and FIX rounds

No FIX note naming `t_261212114929bf8c72` exists in this clone, in the landed
content, or in this row's brief. The landing is exactly one squash commit over
its parent with one file, and the landed file is the complete 322-line study
(no truncated first draft and no follow-up commit). The honest verdict is
**first-try-in-evidence with no FIX round named**; a hub-only FIX note before
the squash cannot be excluded from inside this clone. The landed row's slug
carries `wave175`, but that names the wave its own content audits (subject row
`t_261212103436a3a7ed`), not a FIX round on this row.

## Separate blocked row (do not conflate with the landed row)

Git41's HELP-blocked row `t_26121102222091a7de` (evidence-url-forms census,
fill24) is a different row from the landed row above. Measured in this clone:
its branch commit `e71b1aed6c2fca858021ac126f74f50d23f1f52d` sits at
2026-12-11T04:10:59Z on `origin/burst/t_26121102222091a7de` and adds
`studies/evidence-url-forms-1210.md` (263 lines); it is **not an ancestor of
HEAD** at the 2026-12-12T17:26:36Z repo freeze, so it never landed. The first
HELP-blocked instant recorded in-tree is 2026-12-11T04:36:33Z
(`studies/git41-wave38-landing-1212.md:158-163` via
`studies/own-help-blocked-update-1210.md:373`), 25.6 min after that branch
commit. At this brief's freeze (13:44:47Z probe; 7 HELP-blocked rows still
blocked, brief) the row remains blocked on its own row. Derived duration:
119249 s = 33.12 h from first HELP to this row's board LANDED
(2026-12-12T13:44:02Z, B), and 119294 s = 33.14 h to the probe. Landing the
fill23 row released nothing about this row: a blocked row frees its seat, not
its assignee, and the seat was refilled by E7 while the blocked row stayed
lead-owned. Its release order stands as ranked in
`studies/own-help-blocked-update-1210.md:395-411`; this study does not
re-decide it.

## Findings

**F1 — READY->LANDED is a bound, not a point value, because the READY leg is
absent in-clone.** Gate code guarantees READY <= squash, so the leg is at least
209 s; the landed content's own stamps put the branch commit after the
11:49:29Z filing, so the leg is at most 6873 s (F1, E1-E4, G-code). The prior
wave175 study could only bound its row at 203 s < x <= 7081 s; this row has the
same instrumentation gap, so the bound is stated rather than a number
invented.

**F2 — The 57 s wave is a board-flip burst, not lander throughput.** The 18
seats' squash commits span 91 s (13:40:06Z-13:41:37Z, G) while their board
flips span 57 s (13:43:50Z-13:44:47Z, B) after a 190-224 s lag (mean 202.28 s,
n=18). Order is preserved 18/18. The publisher's 57 s span is 34 s shorter than
the 91 s squash span, which is exactly why the lag falls 224 s -> 190 s across
the batch. "19 rows in 57 seconds" is true of done_at stamps and false as a
squash-rate claim. Cross-wave, the squash->board mean is nearly invariant
(201.6 s, n=23, wave175; 202.28 s, n=18, wave186) while the spans invert
(60 s squash -> 123 s board in wave175; 91 s -> 57 s here), so the lag is a
queue wait, not a span artefact.

**F3 — Batch wait dominates the row's life: 6664 of 6873 s (96.96%) is
filing-to-squash.** Four filing cohorts (11:37-11:38, 11:49, 12:02, 12:52)
converge on one 91 s squash batch, so filed->squash spans 47.32-123.47 min
within the same 18 seats. For git41 the leg is 111.07 min. filed->LANDED
therefore measures time-to-batch as much as seat work; ranking seats by it
without labelling the filing cohort is invalid.

**F4 — Nineteen git rows are eighteen seats plus one non-seat study row.** The
13:40:06Z-13:41:37Z batch has 19 commits: the 18 allocated seats plus git11's
fill8 study `2f2cec3` (row `t_26121212021398c545`, 13:40:13Z). git20's fill16
row `eca83e9` landed later, at 13:54:57Z, after the 13:44:47Z probe, which is
consistent with the brief's "READY rows may still be landing" note. Seat
counts must not be inflated to row counts.

**F5 — First-try-in-evidence, not first-try-proven.** One squash, one file,
no FIX note in clone or brief (First-try section). The branch ref is deleted,
so a hub-side FIX cannot be excluded; the honest verdict is "no FIX named".

**F6 — Honest negatives.** (a) Claim/SEEN instants, READY instant/sha and any
FIX text are absent from the clone; READY->LANDED is bounded only (F1). (b) No
brief-404/mirror leg is named for this row; the brief is readable, so the
BRIEF-MIRROR wait did not trigger, and any mirror leg is unmeasurable, never
zero. (c) The probe and board LANDED times are brief-relayed; no board clock
is recomputed. (d) The blocked row's branch commit exists but never landed
(separate section). (e) The two local branches still carrying `git45`/`git49`
wave175 studies belong to sibling worktrees and are not this row's evidence.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill18 brief (row `t_261212134806ee36b5`): 18-seat allocation with board done times, wave window 13:43:50Z-13:44:47Z, probe 13:44:47Z, other open rows, scoped landed >= 827 | 2026-12-12 | method (2y) | E1, E5-E8; the question itself |
| S2 | squash `031f743` `git show` / `git log` / `git rev-parse` re-measured in this worktree | 2026-12-12 | tool (60d) | E4, E8; squash-equivalence section; F2 |
| S3 | landed content `studies/git41-wave175-landing-1212.md` (the fill23 study this row lands; its own header and E7 stamp) | 2026-12-12 | tool (60d) | E1; E3 upper bound; F3; "what the landed content is" |
| S4 | `studies/git41-wave38-landing-1212.md` (chain shape; blocked-row first HELP 2026-12-11T04:36:33Z) | 2026-12-12 | tool (60d) | blocked-row section; F1 bound form |
| S5 | `studies/own-help-blocked-update-1210.md` (blocked-row release classes and ranked order, G1 at line 373) | 2026-12-11 | tool (60d) | blocked-row release order |
| S6 | `studies/ready-to-landed-latency-1210.md` (READY->LANDED latency distribution) | 2026-12-10 | tool (60d) | latency-leg framing; F1 |
| S7 | `studies/git48-lander-first-try-rate-1210.md` (first-try vs FIX rate) | 2026-12-10 | tool (60d) | F5 first-try classification |
| S8 | `superleader/land_gate.py:110-159` (SEEN before READY, no FIX after, READY names the branch head, so READY <= squash) | 2026-12-12 (in tree) | tool (60d) | E2/E3 bounds; F1; F5 |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds) | 2026-12-12 (in tree) | tool (60d) | sources classing; CHECK |
| S10 | `studies/git7-wave196-landing-1212.md` (tree-vs-sha equivalence; READY sha kept apart from the landed sha) | 2026-12-12 | tool (60d) | squash-equivalence method; F1 |
| S11 | blocked row's branch commit `e71b1ae` on `origin/burst/t_26121102222091a7de` (`git show` / `merge-base`), 1 file +263 | 2026-12-11 | tool (60d) | separate blocked-row section |

In-threshold dated sources: S1-S11 = 11 (>= 5 required), all dated inside the
60-day tool threshold at the 2026-12-12 reference (S1-S4 and S10 are same-day).

## Proven math (any age, not counted above)

- Arithmetic (stdlib `datetime`, 2026-12-12): 11:49:29 -> 13:40:33 = 6664 s;
  13:40:33 -> 13:44:02 = 209 s; 11:49:29 -> 13:44:02 = 6873 s;
  13:44:02 -> 13:44:47 = 45 s; 13:44:47 -> 13:48:06 = 199 s;
  13:40:06 -> 13:41:37 = 91 s; 13:43:50 -> 13:44:47 = 57 s; 91 - 57 = 34 s.
- Shares: 6664/6873 = 96.96%; 209/6873 = 3.04%.
- Cohort: sum of the 18 lags = 3641 s; mean = 3641/18 = 202.28 s; range
  224 - 190 = 34 s.
- Batch-release / pipeline delay: an order-preserving publisher that drains 91 s
  of squash work through a 57 s flip span must shorten the wait of later
  commits by 34 s; the observed lag column does exactly that, so the burst
  width measures the publisher, not the producers.
- Little's law: a seat freed by a landing with refill work waiting is idle
  capacity beside queued work; the measurable term here is the 199 s
  probe->refill leg (E6 -> E7), not a shortage of rows.
- Rule of three: one landing (n=1) supports no rate claim. The 209 s and the
  202.28 s mean are observations on this wave; the cross-wave comparison in F2
  is corroboration of method, not a constant.
- Blob equivalence is a proof, not a heuristic: equal blob object ids at the
  squash and HEAD over the same path imply identical content, which is what
  `git rev-parse` returned.

## Ranked conclusion (first = do first)

Weights: latency truth 0.40, measurability 0.30, cost 0.30. Scores 1-5,
justified by F1-F5.

1. **R1 — Report G (squash) and B (board) clocks in separate labelled columns,
   and never quote the 57 s board burst as lander speed.** Evidence: squashes
   span 91 s while board flips span 57 s after a 190-224 s lag, in identical
   order (F2, E4-E8). Action: any landing-rate claim states the squash span and
   the lag, not the done_at span. (5 / 4 / 5 -> 4.70)
2. **R2 — Measure time-to-batch separately from seat work.** Evidence: four
   filing cohorts (11:37-11:38, 11:49, 12:02, 12:52) converge on one 91 s
   squash batch, and filing-to-squash is 96.96% of git41's filed->LANDED life
   (F3). Action: report filed->squash with the filing cohort label, and judge
   seat work by the pre-filing-to-READY leg where it is available. (5 / 5 / 4
   -> 4.70)
3. **R3 — Land the READY instant and sha where the study can cite them.**
   Evidence: READY is absent in-clone, so this row's READY->LANDED is only
   bounded 209 s <= x <= 6873 s (F1). Action: stamp READY at/sha on the row
   note and keep it in the landed record, so READY->LANDED becomes a point
   value and the lander queue can be targeted. (4 / 5 / 5 -> 4.60)
4. **R4 — Dedupe seats from rows: 19 git rows = 18 seats + git11's fill8
   study.** Evidence: `2f2cec3` is not one of the 18 allocations, and git20's
   `eca83e9` landed later at 13:54:57Z (F4). Action: a wave census names the
   seat rows separately from co-landing study/plan rows. (4 / 4 / 4 -> 4.00)
5. **R5 — Refill on probe evidence, fast.** Evidence: probe 13:44:47Z -> this
   row filed 13:48:06Z = 199 s (D, E6-E7). Action: every-seat >= 1 is restored
   by probe-triggered filing, not by waiting for the board wave to decay.
   (3 / 3 / 5 -> 3.60)
6. **R6 — Never merge a seat's rows: landing this row left the separate
   HELP-blocked row blocked.** Evidence: `t_26121102222091a7de` has a branch
   commit at 2026-12-11T04:10:59Z but is not an ancestor of HEAD, and it was
   still HELP-blocked at the freeze, 33.12 h since first HELP (separate
   section). Action: refill the seat, keep the blocked row lead-owned, release
   it only on its own ranked evidence. (3 / 3 / 5 -> 3.60)
7. **R7 — Classify first-try on stated evidence, not on slugs.** Evidence: one
   squash, one file, no FIX note; the landed row's `wave175` name belongs to
   the wave it audits, not to a FIX round (F5). Action: state "no FIX named"
   and the hub-only caveat instead of importing a FIX leg. (3 / 3 / 4 ->
   3.30)

## FILES

- `studies/git41-wave186-landing-1212.md` (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit; it is restored before the final status check
  and never staged, per landed precedent
  `studies/git41-wave175-landing-1212.md:20-25`.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave186-landing-1212.md`
  -> `44` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave186-landing-1212.md`
  -> `dated=13 oldest=2026-12-10 reference=2026-12-12`, exit 0 (no STALE line).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (exit 0; 78.21s on the first run, 73.55s on the checker re-run).
- Scope: `git status` shows only `studies/git41-wave186-landing-1212.md` added
  (harness `opencode.json` edit restored, not staged).

## READY

READY `burst/t_261212134806ee36b5` (branch `burst/t_261212134806ee36b5`; the
head sha is the tip commit that adds only `studies/git41-wave186-landing-1212.md`;
the brief CHECK count and full-suite last line are recorded above and repeated
on the row note).
