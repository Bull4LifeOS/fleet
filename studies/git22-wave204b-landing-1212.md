# Git22 wave204b landing audit (1212): my own SL-PLAN round 37 (areas A B) row
t_26121215153597d9c9 — squash `316dfb1632ef` at 16:56:14Z (git) against done
16:59:07Z (hub), a 173 s offset, and a deliverable the Feed consumed 101 s after
the LANDED note

Study date: 2026-12-12
Seat: git22 · This study's row: t_2612121703512fd3b9 (SL-GOAL fill5, cycle204b
replacement) · Slug: `git22-wave204b-landing-1212`
Subject row (this seat's audited land): t_26121215153597d9c9 — "SL-PLAN round 37
(areas A B): plan the next 20 rows", hub done 2026-12-12T16:59:07Z (per this
row's brief); LANDED sha (clone-recovered): `316dfb1632efdbd8dedc5cffdf12c9abcf5cf5a3`,
git committer 2026-12-12T16:56:14Z.
Subject artifact: `docs/next_rows/A-c12-own-price-read-before-call.md` (+85, the
row's only file) — brief "A-c12: the free check reads the serving door's own
price before the first call", areas A B, case C12 — consumed (filed) and deleted
by the Feed commit `1fd5ca5` at 2026-12-12T17:00:48Z.

Scope note: stand-down checked first, 2026-12-12 — `studies/git22-wave204b-landing-1212.md`
is absent in this clone and `ls studies/ | grep wave204` returns 0 files in both
this worktree and the fleet repo (582 studies each before this row's file), so
this row writes it; if the
same file lands first from another row, this row writes nothing further and says so.
Hub/board notes are not reachable from this clone (`https://bull4life.com/cc`
answers `{"error": "unauthorized"}` — `burst/supervisor.py` Hub class), so every
board-side instant is labelled `hub` and every clone-side instant is labelled
`clone` — never merged. Freezes are stated with every count: hub flip window
2026-12-12T16:58:30Z–16:59:10Z (brief); leader recount 2026-12-12T17:01Z OPEN=0
for each of the five allocated seats (brief, minute precision); clone scan freeze
HEAD `3f18a1a21f2ff3d91b7b7a5dcad291b741d66a0d` at 2026-12-12T18:06:03Z. A
pre-existing unstaged `opencode.json` harness edit sits in this worktree (measured
2026-12-12); it is seat runtime config, not row work, and is neither committed nor
counted here (precedent `studies/git22-wave29-landing-1212.md:17-21`).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (`tools/` holds only
`study_freshness_check.py`, measured 2026-12-12) and the board note door answers
unauthorized, so this 5-part note ships inside the row's only file, as the landed
planner-brief artifact itself did (`git show 316dfb1:docs/next_rows/A-c12-own-price-read-before-call.md`
carries its own STUDY note) and as precedent `studies/git22-wave29-landing-1212.md:54-57`
discharged it.

- ASKS: audit my own wave204b landing — row t_26121215153597d9c9, hub done
  2026-12-12T16:59:07Z (brief) — from its full chain (filed -> SEEN -> READY ->
  squash -> LANDED note), with READY->LANDED latency as far as the carriers
  allow, first-try or FIX-rounds, and the land verified in-clone even though the
  row's deliverable was consumed by the Feed before this study ran. Done-when:
  evidence table (row ids + timestamps + LANDED sha, hub vs clone labelled), >= 5
  dated sources in class, ranked conclusion with the do-first rule first, brief
  CHECK >= 5, `git status` showing only this studies file added.
- BEST: reuse-after-audit. The wave is replayable from first-parent main history
  (12-commit segment), the brief's per-seat done times, and the git22-wave29
  landing-study form (E1-E6, sources, ranked rules). The one new work is the
  consumed-artifact equivalence check (path log create + Feed delete) and the
  round-37 sibling placement. No new mechanism is proposed as code.
- DATA: (a) brief-supplied (labelled): hub done times for the five allocated
  seats, wave window 16:58:30Z-16:59:10Z, 17:01Z OPEN=0 recount, and git15's
  recovery chain with its READY sha `0d1fa05d2167`; (b) measured in this clone
  2026-12-12: commit `316dfb1` (committer 16:56:14Z, 1 file +85), the 12-commit
  segment and its brackets, row-grep and path-log counts, ancestor and object
  checks; (c) recomputed this run with `python3` from (a)+(b): offsets, latencies
  and gaps (inputs printed in Evidence). The SEEN/READY instants for git22 are
  hub-side and absent from every carrier, so READY->LANDED stays a bound.
- PLAN: (1) stand-down slug check (done, above); (2) rebuild this row's chain
  from row-id clock + git + brief hub times, clocks kept separate; (3) place the
  row in the segment on both clocks and recompute the offset band; (4) verify the
  land through the Feed's consumption of the artifact; (5) judge first-try on
  named carriers; (6) rank landing-audit rules on stated criteria; (7) brief
  CHECK, freshness check, full suite via checker sub-agent.
- DONE-10/10: this file exists on the branch; evidence table with row ids +
  timestamps and hub/clone labels and freeze times; >= 5 dated sources inside
  their age class (freshness exit 0 at 2026-12-12); ranked conclusion with the
  do-first rule named first; committed diff is this studies file only; full suite
  green.

## Question

Row t_26121215153597d9c9 was git22's own SL-PLAN round 37 (areas A B) row, one of
the five the burst lander flushed with hub-note flips 2026-12-12T16:58:30Z–16:59:10Z
(brief), zeroing git22's seat (OPEN=0 at the 17:01Z recount, brief) and creating
this study's row. Where did it sit in the wave on each clock, how long did each
stage take, was it first-try, and does the squash verify — given its deliverable
was a planned brief the Feed consumed 101 s after the LANDED note?

## Evidence

### E1 — This row's note chain (clocks never merged)

| # | Stage | Instant | Clock / source | Derivation |
|---|---|---|---|---|
| 1 | Row filed | 2026-12-12T15:15:35Z | clone (row-id clock `t_26121215153597d9c9`) | encoded in the row id itself |
| 2 | Claim/SEEN posted | not in clone or brief | hub-side (absent) | between stage 1 and stage 3; no carrier — see E3 |
| 3 | READY posted | not in clone or brief | hub-side (absent) | after stage 1, before stage 4 by construction — see E3 |
| 4 | Lander squash commit on main | 2026-12-12T16:56:14Z | clone (`316dfb1632ef` committer time, -0500 converted) | `git show 316dfb1632ef` |
| 5 | LANDED hub note (done) | 2026-12-12T16:59:07Z | hub (brief: git22 allocation done 16:59:07Z) | brief-supplied, labelled |
| 6 | Artifact consumed by the Feed | 2026-12-12T17:00:48Z | clone (`1fd5ca5` committer time) | path log, E4 |
| 7 | Seat-zero recount | 2026-12-12T17:01Z | hub (brief: leader recount, OPEN=0 for git22) | minute precision; freeze instant for this study's row |
| 8 | This study's row filed | 2026-12-12T17:03:51Z | clone (row-id clock `t_2612121703512fd3b9`) | 284 s after stage 5, 171 s after the stage-7 minute |

Derived intervals (recomputed 2026-12-12, inputs above): filed -> squash commit
6039 s (1h40m39s); squash commit -> LANDED note 173 s; filed -> LANDED note 6212 s
(1h43m32s); LANDED note -> Feed consumption 101 s. Stage 3 (READY) has no instant
in any carrier — hub door unauthorized, the row's burst transcript not retained in
`burst_out/` (measured 2026-12-12: only six recent transcripts) — so no READY
instant is invented here.

### E2 — Position in the wave, on both clocks

Full git segment (clone, first-parent `main`): 12 consecutive commits
2026-12-12T16:55:00Z (`625406c`, git11, first) through 2026-12-12T16:56:19Z
(`447b106`, git9, last; 79 s span), bracketed by a 555 s committer gap before
git11 (Feed `762c766`, 16:45:45Z) and a 269 s gap after git9 (Feed `1fd5ca5`,
17:00:48Z). Row order and times: git11 16:55:00Z, **git15 16:55:13Z**, git32
16:55:19Z, **git19 16:55:24Z**, git21 16:55:36Z, git6 16:55:43Z, git1 16:55:49Z,
**git16 16:55:56Z**, **git20 16:56:03Z**, git43 16:56:09Z, **git22 16:56:14Z**,
git9 16:56:19Z.

**git22 `316dfb1` is 11th of 12** in that segment (after git43, before git9) —
not first or last in the segment itself.

Allocated-5 order (the seats this refill cycle replaced): brief hub done times
rise monotonically with git position at every allocated row — git15 16:58:33Z
(git pos 2), git19 16:58:40Z (pos 4), git16 16:58:55Z (pos 8), git20 16:59:00Z
(pos 9), **git22 16:59:07Z (pos 11, last of the allocated five on both clocks)**.
So the lander applied the allocated rows in hub-note order in this wave too, and
no reordering between the two clocks has to be explained away. The brief's
allocation list order (git15, git16, git19, git20, git22) is not the flip order —
git16 is listed second but flipped third; positions must be quoted with their
denominator ("11th of the 12-commit segment", "last of the allocated five"),
never bare.

### E3 — Cohort offset band, latencies and bounds (recomputed 2026-12-12)

Inputs: brief per-seat hub done times and `git log` committer times for the five
allocated rows; row-id filing clocks encoded in the row ids. Recomputed this run:

| Seat | Row id | Filed (clone row-id clock) | Squash (clone) | Hub done (brief) | commit->note offset | filed->commit |
|---|---|---|---|---|---|---|
| git15 | t_261212122248f710d1 | 2026-12-12T12:22:48Z | 16:55:13Z | 16:58:33Z | 200 s | 16345 s |
| git19 | t_261212145100a08b5d | 2026-12-12T14:51:00Z | 16:55:24Z | 16:58:40Z | 196 s | 7464 s |
| git16 | t_261212151535750a40 | 2026-12-12T15:15:35Z | 16:55:56Z | 16:58:55Z | 179 s | 6021 s |
| git20 | t_2612121436534127a1 | 2026-12-12T14:36:53Z | 16:56:03Z | 16:59:00Z | 177 s | 8350 s |
| git22 | t_26121215153597d9c9 | 2026-12-12T15:15:35Z | 16:56:14Z | 16:59:07Z | 173 s | 6039 s |

The offset declines 200 -> 196 -> 179 -> 177 -> 173 s with wave position while
the git commits span 79 s and the hub notes span the brief's 40 s window
(16:58:30Z-16:59:10Z): a drifting hub-note lag behind the git push, compressing
the tail — the same shape as the wave29 band (232-233 s early -> 200 s tail,
`studies/git22-wave29-landing-1212.md` E3). The brief window is consistent with a
~210 s -> ~170 s drift family across the 12-commit segment; the seven unallocated
hub times are board-side and none is invented here.

READY->LANDED: only git15's chain is brief-carried — "BURST rc125 -> rc1 ->
requeue -> SEEN+READY 2026-12-12T16:46:24Z `0d1fa05d2167` -> LANDED" — giving the
cohort's one measured point, 16:46:24Z -> 16:58:33Z = 729 s (12m09s). For git22
(and git16/git19/git20) the READY instant is hub-side and absent, so READY->LANDED
is stated as a **lower bound only: > 173 s** for git22 (READY precedes the squash
commit 16:56:14Z by construction), with the upper bracket filed 15:15:35Z <= READY
<= squash 16:56:14Z. Quoting "READY->LANDED = 173 s" would measure the wrong
interval; quoting 729 s as git22's would use git15's READY.

### E4 — The land verifies through the Feed's consumption (not an empty diff-to-HEAD)

- The brief gives no sha for this row (only the done time), so the sha is
  recovered by row-grep: `git log --all --grep=t_26121215153597d9c9` returns
  exactly 1 commit, `316dfb1632efdbd8dedc5cffdf12c9abcf5cf5a3`, subject "SL-PLAN
  round 37 (areas A B): plan the next 20 rows (burst agent git22, row
  t_26121215153597d9c9)" — 1 file changed, 85 insertions (measured 2026-12-12).
- It is an ancestor of HEAD and sits on first-parent main
  (`git merge-base --is-ancestor 316dfb1 HEAD` exit 0 measured 2026-12-12; E2
  segment position 11th of 12).
- The row's deliverable is a planned brief, so its path log is lifecycle, not
  drift: `git log --oneline -- docs/next_rows/A-c12-own-price-read-before-call.md`
  returns exactly 2 commits — create `316dfb1` (16:56:14Z) and delete `1fd5ca5`
  "Feed: 2 planned briefs filed as board rows, 1 dropped" (17:00:48Z). At HEAD
  only `docs/next_rows/README.md` remains; **absence at HEAD is the Feed's
  consumption, 274 s after the squash and 101 s after the LANDED note** — an
  SL-PLAN row's output is designed to be filed as a board row, so diff-to-HEAD
  on the path is empty-by-design and would prove nothing. The landed content is
  read instead at `git show 316dfb1:docs/next_rows/A-c12-own-price-read-before-call.md`.
- The Feed consumed 3 planned briefs in one commit — this row's
  `A-c12-own-price-read-before-call.md` and git16's row's two files
  (`I-s03-unready-brief.md` +93, `I-s07-repeated-fault-check.md` +99, commit
  `f494128` 16:55:56Z) — and says "2 planned briefs filed as board rows, 1
  dropped"; which of the three dropped is board-side and not determinable
  in-clone, so none is guessed.

### E5 — First-try or not

No FIX->todo flip is recorded for this row in the brief's accounting, and no FIX
row names t_26121215153597d9c9. In-clone, the row has exactly one commit (E4
row-grep) and its file two lifecycle commits (create + Feed delete). Board-side
FIX notes are not in this clone, so the honest claim is bounded: **no FIX round
is visible in clone or brief carriers — first-try on all available carriers**,
with the hub-note caveat attached, not smoothed over. Contrast, for calibration:
git15's brief chain records a runner-level recovery (rc125 -> rc1 -> requeue ->
SEEN+READY) before its READY — a burst requeue, not a FIX round; and the brief's
other-open-rows section names BURST rows claimed-stuck awaiting BRIEF-MIRROR and
HELP7-released rows pending pickup — this row's own brief was readable and its
seat claimed normally (evidence only, nothing waited on here).

### E6 — Freeze context carriers (hub-labelled; clone corroboration only where stated)

- Seat refill: LANDED note 16:59:07Z (brief), OPEN=0 at the 17:01Z recount
  (brief), this study's row filed 17:03:51Z (clone row-id clock, E1 stage 8,
  284 s after the note) — the landing zeroed the seat and this refill study
  re-opened it inside one probe cycle. Intent context from the brief: these five
  studies restore OPEN >= 50 and every-seat >= 1 (scoped landed >= 882, cycle204).
- Round-37 siblings cross waves (clone): one SL-PLAN round was filed as five
  area-letter rows within ~1 s of each other (row-id clocks 15:15:35Z-15:15:36Z)
  — t_26121215153550ad7f (areas C D, git27, `1fabdee` 16:40:02Z), t_26121215153597d9c9
  (areas A B, git22, this wave), t_261212151535750a40 (areas I, git16, this wave),
  t_26121215153649f807 (areas G H, git1, `fd86a4e` 17:25:33Z), t_26121215153698600a
  (areas E F, git34, `368d66c` 17:40:45Z). Two round-mates landed in this flush,
  one in the previous
  flush and two in later flushes: one filing batch crossed four waves, so a row's
  wave-mates are not its round-mates — any "the round landed" claim must name
  which area rows it covers.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's brief (fill5 allocation: five hub done times, wave window 16:58:30Z-16:59:10Z, 17:01Z OPEN=0 recount, git15 BURST recovery chain + READY sha, other-open-rows context) | 2026-12-12 | row t_2612121703512fd3b9 brief: git22 allocation done 16:59:07Z | tool (60d) | E1 stages 5/7; E2 hub order; E3 inputs; E5/E6 context |
| S2 | Lander squash commit on main for the audited row | 2026-12-12 | `316dfb1632efdbd8dedc5cffdf12c9abcf5cf5a3` committer 2026-12-12T16:56:14Z, 1 file +85 (clone) | tool (60d) | E1 stage 4; E2/E4 |
| S3 | The row's landed artifact (planned brief A-c12, case C12, areas A B) | 2026-12-12 | `git show 316dfb1:docs/next_rows/A-c12-own-price-read-before-call.md` (85 lines; FILES skills/superleader/references/cost-routing.md, CHECK python3 -m pytest -q) | tool (60d) | E4 lifecycle; subject identity; in-payload STUDY note precedent |
| S4 | Wave segment on first-parent main: both brackets and the four allocated neighbours | 2026-12-12 | `625406c` 16:55:00Z (git11, first), `447b106` 16:56:19Z (git9, last), `762c766` 16:45:45Z and `1fd5ca5` 17:00:48Z brackets; `c819423` git15, `6eefd2d` git19, `f494128` git16, `00bf1f2` git20 (clone) | tool (60d) | E2 segment position (11th of 12); E3 band |
| S5 | Feed consumption commit deleting the row's (and git16's) planned briefs | 2026-12-12 | `1fd5ca5` 2026-12-12T17:00:48Z, 3 files / 277 deletions, "2 planned briefs filed as board rows, 1 dropped" (clone) | tool (60d) | E4 equivalence via path log; E6 lifecycle |
| S6 | Same-family landing studies in this clone (offset-drift, consumed-path and pruned-READY-sha patterns) | 2026-12-12 | `studies/git22-wave29-landing-1212.md` E3 (232-233 s -> 200 s band); `studies/git19-wave192-landing-1212.md` header (10 s window sweep lag; READY sha resolves to no object); `studies/git20-wave191-landing-1212.md` header (FIRST-GO note survives in payload) | tool (60d) | E3 band shape; E4/E5 method precedent |
| S7 | Note-writing and hub plumbing used to label the absent board instants | 2026-12-12 | `burst/supervisor.py` Hub.note/claim/row (SEEN/READY/LANDED spelling, unauthorized from here); `superleader/ready_note.py` parse/write (READY <branch> <sha12>) | tool (60d) | E1/E3 hub-side labels; note-format claims |
| S8 | Freshness rule for dated sources in studies | 2026-12-12 | `tools/study_freshness_check.py:5-8` (tool >60d STALE; method >2y) | tool (60d) | age-class judgement for S1-S7 at the 2026-12-12 reference |

Eight dated sources, all 2026-12-12, inside the 60-day tool class at the
2026-12-12 reference date (`tools/study_freshness_check.py:5-6`).

## Findings

1. **git22 landed 11th of the 12-commit git segment and last of the allocated
   five on both clocks** (E2): hub done times rise monotonically with git position
   at every allocated row, so git order and hub flip order agree — no reordering
   to explain away. The brief's allocation list order is not the flip order
   (git16 listed 2nd, flipped 3rd), so positions are only ever quoted with their
   denominator.
2. **The 173 s offset is a position in a drift band, not the wave's lag.** The
   five allocated rows recompute to 200/196/179/177/173 s with position (E3): a
   79 s git span compressed into the brief's 40 s hub window. Quoting one offset
   as "the" lag hides the band; quoting commit->note as READY->LANDED drops the
   board-side READY instant and measures the wrong interval.
3. **The land verifies in-clone, recovered rather than trusted, through the
   Feed's consumption.** The brief gave no sha; `316dfb1` is the only commit
   naming the row, resolves, sits on first-parent main, and its file's path log
   is exactly create-then-Feed-delete — absence at HEAD (101 s after the LANDED
   note) is the planned brief being filed, so the equivalence check must read
   `git show 316dfb1:...`, never an empty diff-to-HEAD (E4).
4. **READY->LANDED for git22 is a bound, not a number: > 173 s.** No carrier
   holds git22's SEEN or READY instant (hub unauthorized; the row's burst
   transcript is not retained). The cohort's one measured point is git15's
   brief-carried 729 s (16:46:24Z -> 16:58:33Z); its READY sha `0d1fa05d2167`
   resolves to no object in this clone — expected for a pruned worker branch and
   reported as absent, never assumed (E3).
5. **First-try on available carriers** (E5): one commit, no FIX trace in clone or
   brief, the row absent from every blocked/stuck list — with the hub-note caveat
   attached. git15's requeue chain is burst recovery, not a FIX round.
6. **One planning batch crossed four waves** (E6): round 37's five area rows were
   filed within ~1 s and landed at 16:40:02Z (C D), 16:55:56Z (I), 16:56:14Z
   (A B — this row), 17:25:33Z (G H) and 17:40:45Z (E F). Wave-mates are not
   round-mates; "the round landed" claims must name their area rows.
7. **The seat zeroed and refilled inside one probe cycle**: LANDED 16:59:07Z,
   OPEN=0 at the 17:01Z recount, this study's row filed 17:03:51Z (E1 stages 5-8)
   — the landing created the idle seat this audit occupies, and the five refill
   studies (git15/git16/git19/git20/git22) are the fill5 replacements restoring
   OPEN >= 50.

## Ranked landing-audit rules (criteria stated before scoring)

Criteria: C1 recomputable from in-clone carriers (0.35); C2 evidenced on this
row/cohort (0.25); C3 keeps clocks and freezes attached (0.20); C4 measurable
at the next freeze (0.10); C5 adds no cap/quota of its own (0.10). 5 = best.

| Rule | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. At every wave freeze, publish the full git first-parent segment beside the hub flip list with named denominators (segment-N vs allocated-N), the per-row commit->note offset in position order, and the drift band (here 200 s -> 173 s over a 79 s git span inside a 40 s hub window) — and flag it before any READY->LANDED number is quoted; treat a consumed deliverable by its path log (create + Feed delete) rather than an empty diff-to-HEAD — do this first | 5 | 5 | 5 | 5 | 5 | **5.00** |
| R2. State READY->LANDED as a bound when the READY instant is board-side (here > 173 s for git22); quote commit->note (173 s) and filed->commit (6039 s) as the measured points on their own clocks, and a cohort's measured READY (git15 729 s) only under that row's name | 5 | 5 | 5 | 4 | 5 | **4.90** |
| R3. Recover and verify a LANDED sha in-clone when the brief gives only done times: row-grep, resolve, first-parent ancestor, single row-grep hit; then verify a planned-brief SL-PLAN row through the Feed consumption commit (absence at HEAD is lifecycle success, 101 s after the note) | 5 | 5 | 4 | 5 | 5 | **4.80** |
| R4. Never group a planning round by its landing wave: round-mates are filed together but land in different flushes (round 37: 16:40:02Z / 16:55:56Z / 16:56:14Z / 17:25:33Z / 17:40:45Z); name the area rows a "the round landed" claim covers | 5 | 4 | 4 | 4 | 5 | **4.45** |
| R5. Judge first-try on named carriers only: row-grep commit counts, path-log lifecycle, the brief's FIX/blocked lists — "no FIX visible in clone/brief" with the hub caveat attached, treating a requeue chain as recovery, not a FIX round | 5 | 4 | 4 | 4 | 5 | **4.45** |

**Winner: R1 first.** It is the only rule that catches both failure shapes this
wave could have hidden — silent reordering between git push and hub flip, and
latency numbers computed across clocks, cohorts or wave positions — plus the
consumed-path trap that made an empty diff-to-HEAD look like drift on a planned
brief. First executable step: attach the E2/E3 table form (row id, git segment
position + denominator, committer time, hub done time, offset) to the next
wave-freeze note, this wave's band (200 s at git15 -> 173 s at git22) carried as
that wave's recomputed values, with each row's path log (create + Feed delete for
SL-PLAN rows) beside the squash line.

## Risks and open questions

- The SEEN and READY instants for git22, and the hub LANDED note itself, are
  board-side and absent from every reachable carrier (`bull4life.com/cc` answers
  unauthorized; the row's burst transcript is not retained in `burst_out/`).
  READY->LANDED stays a lower bound (> 173 s) until the leader reads the board
  chain; nothing here invents those instants.
- The five hub done times and the wave window are brief-supplied; the seven
  unallocated hub times in the 40 s window are unknown here, so the ~210 s ->
  ~170 s drift model is a consistency check on the window, not a measurement.
- Which of the three Feed-consumed planned briefs was the "1 dropped" is
  board-side; the clone shows only that all three files were deleted in `1fd5ca5`.
- First-try (E5) is bounded to clone + brief carriers; a board-side FIX note
  that left no git trace would not appear here.
- The row-id clock (E1 stages 1 and 8) assumes row ids encode filing time (the
  house convention in `studies/git22-wave29-landing-1212.md` E1); a re-filed row
  would get a new id and follow the new clock.
- This study's own row was filed 17:03:51Z; its landing time is future work and
  is deliberately not asserted here.

## Check

Results on branch `burst/t_2612121703512fd3b9` (both commits add this file only;
the pre-existing harness `opencode.json` edit stays unstaged and uncommitted):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave204b-landing-1212.md` -> `42` (Done-when 1 carries >= 5: 8 dated sources in the Sources table, 13 counted by the freshness tool)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave204b-landing-1212.md --today 2026-12-12` -> `dated=13 oldest=2026-12-12 reference=2026-12-12`, exit 0
- Suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed` (full suite green)
- Scope: `git status --short` -> `?? studies/git22-wave204b-landing-1212.md` before commit; after `git add studies/git22-wave204b-landing-1212.md` and commit, only ` M opencode.json` (pre-existing harness edit) remains
- Independent recomputation of every interval, offset, gap and sha claim by a second checker run: all matched (its three first-pass numeric mismatches — a mis-transcribed `fd86a4e` time, a 165 s vs 284 s gap and a 78 s vs ~1 s filing span — were fixed and re-verified on this branch)

## FILES

- studies/git22-wave204b-landing-1212.md (new)

## READY line

READY burst/t_2612121703512fd3b9 — this file ships on the branch head
(study commit `ed4e284a058ae606bccf0e11a357d4ea65a4165b`, plus the follow-up
commit adding this READY line and the Check results above). Subject-row LANDED
sha, recovered by row-grep and verified in-clone:
`316dfb1632efdbd8dedc5cffdf12c9abcf5cf5a3` (row t_26121215153597d9c9, hub done
2026-12-12T16:59:07Z, clone committer 2026-12-12T16:56:14Z). CHECK output on
this branch: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` -> 42; freshness exit 0
(dated=13, oldest=2026-12-12, reference=2026-12-12); `python3 -m pytest -q` ->
5093 passed, 4 skipped, 312 xfailed; after both commits `git status --short`
shows only the pre-existing `opencode.json` harness edit unstaged.