# git2 wave33 landing 2026-12-12: middle flip (6 of 11 allocated), real rule reword on a serial chain - what the slice proves and cannot

Study date: 2026-12-12
Row: t_2612120447569c8f03 (SL-GOAL fill11 audit, seat git2, slug
`git2-wave33-landing-1212`); subject row `t_26121203525768deba`
Freeze times: landed-commit slice 2026-12-12T04:39:18Z to 2026-12-12T04:39:35Z
(git-measured on main); LANDED-note flips for the eleven allocated rows
2026-12-12T04:41:23Z to 2026-12-12T04:41:45Z (brief-relayed, fill11 allocation
list; the brief intro's wider 04:41:14Z lower bound is not in that list - see
Evidence boundary); leader zero-open probe 2026-12-12T04:47:46Z (brief-relayed).
Base HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27`, committer
2026-12-12T04:53:05Z, measured this run; audit freeze 2026-12-12T04:56:30Z
(shell `date -u`, this run).

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git2-wave33-landing-1212.md` answering one
  question: seat git2's just-landed row `t_26121203525768deba` flipped done at
  2026-12-12T04:41:33Z among the eleven fill11 rows - what is its note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at, as far as
  in-repo evidence carries it), its READY->LANDED latency and first-try
  status, brief-404/mirror lag if any, and the ranked fleet lesson?
  Done-when: evidence table (row id + timestamps + LANDED sha, verified here,
  not brief-trusted); >=5 dated sources inside thresholds; ranked conclusion
  (first = do first); commit contains only this file; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- BEST: reuse-after-audit of this seat's two predecessor landing studies
  (`studies/git2-wave27-lastflip-1212.md` and
  `studies/git2-wave30-landing-1212.md`, both 2026-12-12), which established
  commit-order fit, the offset-band reading, and the stamp-the-clock recipe
  R1 (still unbuilt). This row adds only what those lacked: an 11-row slice
  where git2 lands in the middle (6 of 11 on both clocks), the LANDED gaps
  stop mirroring commit gaps while order stays monotone, and - unlike
  wave30's note-only git2 landing - the patch is a real second rewording of
  rule 17 on `skills/superleader/references/loop.md`, landed over a parent
  whose embedded STUDY note is the previous seat's.
- DATA: measured on this clone 2026-12-12. Board notes (SEEN/BURST/mirror/
  READY note times and by whom) are absent from this checkout (the hosted
  board is a live REST service, `superleader/board.py:349,411-415`, and the
  local SQLite board is gitignored, `.gitignore:7-8`), so those cells below
  are labelled brief-relayed or unresolved, never filled from a sibling row.
  Git facts are from `git log`/`git show` this run: the 11-commit slice,
  parents, author=committer clocks, the 7-insertion/7-deletion diff of the
  landed sha, blob equality with HEAD, and the pin test re-run (5 passed).
  Row-id clock decoding (`t_261212035257...` -> 2026-12-12T03:52:57Z) is
  labelled a decoding, used only as an issue-time bound. All latency and
  offset arithmetic was run with `python3 -c` this run.
- PLAN: (1) verify the landed sha, parent, diff and blob equality myself;
  (2) tabulate the 11-commit slice against the 11 brief LANDED times and
  compute every commit->LANDED offset, both gap sequences and order fit;
  (3) bound READY->LANDED both ways the clocks allow and refuse the proxy
  as a latency; (4) test position claims (first? middle? seat rule?) and
  the serial-reword chain against the diff and sibling commits;
  (5) score >=3 options, name the winner and first executable step;
  (6) checker sub-agent re-runs brief CHECK, freshness and full suite;
  (7) commit only this file.
- DONE-10/10: file exists non-empty; evidence table carries the row id, full
  LANDED sha and every timestamp source labelled; brief CHECK >= 5;
  freshness exit 0; ranked recipe with named winner + first step; commit
  contains only this studies file (temp `GATES.md` removed before commit);
  full suite green quoted on the READY note.

## Question

Between 2026-12-12T04:39:18Z and 04:41:45Z the lander flushed eleven rows
(brief: eleven git rows flipped done, allocation times 04:41:23Z-04:41:45Z,
zeroing eleven seats; leader probe 2026-12-12T04:47:46Z OPEN=0 each). Seat
git2's row `t_26121203525768deba` flipped at 2026-12-12T04:41:33Z, sixth of
the eleven allocated on both clocks. **What does this middle flip's chain
prove about land order, READY->LANDED latency and first-try landing - and
does the landed patch, a fresh rewording of a rule two earlier landings
already reworded, carry its guard with it?**

## Evidence boundary (read before the tables)

- **Brief-relayed only:** every LANDED-note clock (04:41:23Z-04:41:45Z for
  the eleven, including git2's 04:41:33Z), the eleven-row flip shape, the
  04:47:46Z probe, the fill3 (git3/git4/git6) and fill15 (git9) chain labels,
  and the "16 fill16 rows claimed-stuck BURST brief-404" cohort note in
  "Other open rows". The board itself is not in this clone, so no
  SEEN/BURST/mirror/READY note time for this row can be read or recomputed
  here. One brief discrepancy is flagged, not smoothed over: the brief
  intro gives the flip window as 04:41:14Z-04:41:45Z, but its own allocation
  list's earliest time is git1's 04:41:23Z; 04:41:14Z matches no allocated
  row in the list, so the table below uses the allocation times (n=11,
  04:41:23Z-04:41:45Z) and treats 04:41:14Z as unresolved.
- **Git-measured (this run):** the 11-commit slice (subjects, row ids,
  author=committer clocks, linear parent chain), the landed sha's one-file
  diff against its parent, blob equality between the landed file and the
  HEAD file (no later commit touched it), the two earlier same-subject
  landings, and the pin test re-run (5 passed).
- **Consequence:** the note chain below is complete where in-repo artefacts
  carry it (the landed file embeds its own STUDY note) and explicitly
  unresolved where they do not. No note time is invented.

## Evidence: git2's chain (the middle flip)

| Step | `t_26121203525768deba` (SL-C restart-midturn reword, seat git2) |
|---|---|
| Issued | 2026-12-12T03:52:57Z (row-id decoding, labelled) |
| Brief origin | fill11 allocation for git2, slug `git2-wave33-landing-1212` (this row's brief, 2026-12-12); subject row itself carries no fill-chain label in the brief |
| SEEN / BURST / mirror notes | not in clone - unresolved; no brief-404 or mirror lag is evidenced for this row (see First-try status) |
| STUDY note (FIRST-GO) | embedded in committed file `skills/superleader/references/loop.md:1-8`, written before its first content edit per its own header; replaces the parent's embedded note for row `t_261212025250aec6b3` (git diff this run) |
| Builder CHECK evidence | embedded in landed file: pin test `tests/test_exam_restart_midturn_loop.py` green at baseline (5 passed, file `:5`), `tools/test_study_door.py` absent (file `:5`); re-measured this run 2026-12-12: 5 passed in 0.04 s |
| Landed commit (git-measured) | `ca098873a0d538caa0d4d9b4e47a1ec8228bb70e` at 2026-12-11T23:39:27-05:00 = 2026-12-12T04:39:27Z, author clock = committer clock; subject `SL-C C-restart-midturn-wait-for-open-turn: check for an open turn before restarting a seat (burst agent git2, row t_26121203525768deba)` |
| Parent (git-measured) | `640c05b202d1addffc2f3d7879bf83142a8f67bb` (git5, SL-G row `t_26121203530770928e`, 2026-12-12T04:39:26Z) - previous link of the same 11-commit chain; it did not touch `loop.md` |
| Diff vs parent | 1 file, 7 insertions, 7 deletions: `skills/superleader/references/loop.md` - STUDY-note block (`:1-8`), rule 17 + Why (`:55-57`) and the one checklist line (`:109`). Earlier semicolon form ("check its live turn state first; if that turn is still open, wait...") becomes one command ("first check its live turn state and, if that turn is still open, wait..."), Why shortened, checklist gains the matching "first" |
| READY note at/by | not in clone - unresolved (branch-tip sha quoted in any READY note likewise absent - see equivalence check) |
| LANDED note (brief) | 2026-12-12T04:41:33Z; sixth of the eleven allocated flips on both clocks (see slice table) |
| Wave position | 6 of 11 allocated, commit order and LANDED order alike |

### Equivalence check (verified, not assumed)

`git log --all --grep=t_26121203525768deba` returns exactly one commit,
`ca098873a0d538caa0d4d9b4e47a1ec8228bb70e`, and that sha is on HEAD's
ancestry (`git merge-base --is-ancestor` = yes, this run). It is
single-parent; its diff against parent `640c05b2...` is exactly the
`loop.md` rewording described above (`git show` this run), and
`git show ca09887...:skills/superleader/references/loop.md` is
byte-identical to the worktree file (`cmp` clean, this run) - confirmed by
an empty `git log ca09887..HEAD -- skills/superleader/references/loop.md`.
So the landed patch needs no trust in any brief abbreviation - this row's
allocation line quotes no sha at all. Original branch-tip identity is
unverified: git proves patch equivalence (parent diff = intended change
plus parent state), which is the property landing correctness rests on.
Author clock = committer clock on this commit, as on all 11 slice commits
(measured this run); what that equality means is Finding 4, not an
assumption smuggled into the latency below.

### The slice (git clocks x brief LANDED clocks, computed this run)

All eleven allocated rows land as one linear chain: each commit's parent is
the previous slice commit, first parent `8cf267b4...` (git23,
2026-12-12T04:25:00Z) being the pre-slice head. No allocated row is missing
from git and none carries a second commit.

| Slice pos | Seat | Landed subject | Commit clock (git, UTC) | LANDED note (brief) | Offset |
|---|---|---|---|---|---|
| 1 | git1 | SL-A free-model price check | 04:39:18Z | 04:41:23Z | 125 s |
| 2 | git22 | `git22-wave29-landing-1212` | 04:39:21Z | 04:41:25Z | 124 s |
| 3 | git10 | `git10-wave28-landing-1212` | 04:39:22Z | 04:41:27Z | 125 s |
| 4 | git4 | `git4-wave27b-landing-1212` | 04:39:24Z | 04:41:29Z | 125 s |
| 5 | git5 | SL-G held-breakthrough count | 04:39:26Z | 04:41:31Z | 125 s |
| 6 | git2 | SL-C restart-midturn reword | 04:39:27Z | 04:41:33Z | 126 s |
| 7 | git3 | `git3-wave27b-landing-1212` | 04:39:29Z | 04:41:35Z | 126 s |
| 8 | git7 | SL-X repeated-fault check | 04:39:30Z | 04:41:37Z | 127 s |
| 9 | git6 | `git6-wave27b-landing-1212` | 04:39:32Z | 04:41:40Z | 128 s |
| 10 | git8 | `git8-wave30-landing-1212` | 04:39:34Z | 04:41:42Z | 128 s |
| 11 | git9 | `git9-wave28-landing-1212` | 04:39:35Z | 04:41:45Z | 130 s |

All dates in this table are 2026-12-12. Computed this run (`python3 -c`):
offsets n=11, min 124 s, max 130 s, band 6 s; commit span 17 s
(04:39:18Z-04:39:35Z); brief LANDED span 22 s (04:41:23Z-04:41:45Z);
allocated LANDED order is exactly commit order, 11 of 11 monotone, zero
inversions. Commit gaps in chain order: 3, 1, 2, 2, 1, 2, 1, 2, 2, 1 s.
LANDED gaps: 2, 2, 2, 2, 2, 2, 2, 3, 2, 3 s - the LANDED loop ticks at a
near-constant ~2 s cadence that does not mirror the commit gaps (e.g.
git1->git22: commit gap 3 s, LANDED gap 2 s; git22->git10: commit gap 1 s,
LANDED gap 2 s). The two loops are paced independently even while their
order agrees perfectly.

### Latency (derived 2026-12-12, `python3 -c`)

| Measure | git2 value | Reading |
|---|---|---|
| landed-commit -> LANDED note | 126 s | proxy only (see bound below) |
| issued (id-decode 03:52:57Z) -> LANDED note | 2916 s (48.60 min) | issue-to-land, includes builder work |
| issued -> landed-commit clock | 2790 s (46.50 min) | includes READY wait + landing pass, split unknown |

The true READY->LANDED latency is **bounded two ways, measured neither**:
READY must precede landing, so under the preserved-clock reading (landed
author clock = original branch commit clock) READY >= 04:39:27Z and
READY->LANDED <= 126 s; under the lander-chain reading suggested by eleven
sequential 1-3 s author=committer clocks this slice (Finding 4), READY
precedes the cherry-pick that created `ca098873`, so READY->LANDED >=
126 s. The two readings give opposite bounds and git alone cannot split
them - exactly the predecessor waves' Finding 3, unchanged by the tight
band. Any study quoting "READY->LANDED = 126 s" for this row would be
inventing the READY time.

### First-try status and brief-404 / mirror lag

The fill11 brief reports this row flipped done at 04:41:33Z with no FIX
named for git2; its named recovery chains are fill3 (git3/git4/git6:
BURST -> mirror -> READY -> LANDED) and fill15 (git9), neither of which is
this row, and the 16 claimed-stuck fill16 BURST-404 rows are a separate
cohort named in "Other open rows". The landed artefact embeds its
builder's own STUDY note recording the pin test green at baseline and
`tools/test_study_door.py` absent (`loop.md:5`) - an absent in-repo door
file, not a brief-404 - and the diff carries no FIX residue. In git there
is exactly one commit for this row id across all refs, and no later
commit touches `loop.md` up to HEAD `f4ea3047` (2026-12-12T04:53:05Z), so
no FIX-round landing followed. So: **first-try landing at artefact +
brief-cohort level**, with the per-row note chain (any SEEN/FIX notes
before READY, any mirror lag in minutes) unresolved in-clone. Kit rule
K05 (new READY required after a FIX) has no evidenced FIX to answer for
this row.

## Findings

1. **Middle means middle, on both clocks, for the third slice running.**
   git2's landed commit is slice position 6 of 11 and its brief LANDED
   time 04:41:33Z is likewise sixth of the eleven allocated; allocated
   LANDED order equals commit order 11/11 with zero inversions. Seat
   position moves every wave (last in wave27, 3 of 5 in wave30, 6 of 11
   here; first flip here is git1, last is git9), so no seat rule survives
   contact with a third slice.
2. **The offset band stays tight (124-130 s, 6 s) while the gaps refuse to
   mirror.** Predecessor bands: 19 s on n=20 (wave27), 3 s on n=5 (wave30).
   Here n=11 gives band 6 s, but LANDED gaps are a near-constant ~2 s
   cadence (2,2,2,2,2,2,2,3,2,3) against commit gaps (3,1,2,2,1,2,1,2,2,1):
   order is shared, pacing is not. Reading the 126 s proxy as a latency -
   or correcting clocks by a constant ~126 s - is refuted across waves
   (120-123 s in wave30, 198-217 s in wave27, 124-130 s here).
3. **READY->LANDED true latency is unknowable from git alone, bound sign
   included** (latency section above). The stamp the predecessors ranked
   first (R1) is still absent from this tree: `enqueued_at` has no hit in
   `superleader/` or `tools/` (grep this run, 2026-12-12), so the durable
   form of the stamp remains unbuilt three slices on.
4. **Author = committer on all 11 slice commits at 1-3 s cadence, each
   commit's parent being the previous slice commit.** Eleven seats do not
   commit in strict lockstep in one 17 s window; these clocks are one
   sequential process's stamps (preserved-original, lander-set, or a
   driver-built chain are indistinguishable from the clone). Quoting them
   as agent READY/commit times without that caveat repeats the
   predecessors' artefact error.
5. **This landing is a real reword, not wave30's note-only patch - and it
   is the third rewording of the same rule in one night.** Same-subject
   landings: git1 `9b73fa4` at 2026-12-12T02:39:20Z, git1 again `07ef445`
   at 2026-12-12T03:25:09Z (2749 s later), then this row `ca09887` at
   04:39:27Z (4458 s after that), each time one file (`loop.md`), each
   replacing the embedded STUDY-note header of the row before it. The pin
   test landed earlier (`3ea87ff`, 2026-12-10T15:30:35Z) asserts the exact
   fragments, marker position and numbering, and re-runs green at HEAD
   (5 passed, this run); without that pin, three serial rewordings of one
   sentence would be exactly where fragment drift hides. The guard held.
6. **The embedded STUDY note is overwritten by the next landing, so git -
   not the file - is the attribution ledger.** At the parent, `loop.md`
   carried git1's `t_261212025250aec6b3` note; `ca09887` replaced it
   wholesale. Anyone reading only HEAD cannot tell this rule was reworded
   three times on 2026-12-12; `git log --grep` can. A note carried inside
   the artefact it describes is evidence for that landing, never a
   history.
7. **Honest negatives:** (a) no SEEN/BURST/mirror/READY note time for this
   row is claimed - absent from clone; (b) branch-tip (pre-land) sha
   identity is unverified - patch equivalence is what is proved;
   (c) the 126 s proxy admits batch-delay, clock-skew and
   lander-stamped-clock explanations that available clocks cannot split;
   (d) the brief intro's 04:41:14Z window start matches no allocated row
   and stays unresolved; (e) whether any git2 FIX note existed hub-side
   before READY is unobservable here - first-try is claimed only at
   artefact + brief-cohort level.

## Ranked recipe (scored; winner first)

Criteria (1-5, 5 best): **C1** decidability (next wave settles
order/latency from records alone) · **C2** cost (5 = smallest diff, reuse)
· **C3** verdict risk (5 = cannot change any land/hold outcome) ·
**C4** no invented numbers · **C5** wave fit (explains this slice,
including the 6 s band and the non-mirroring gaps).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp the clock: lander logs per row (READY note time, branch sha, landed sha + clocks, LANDED note time, slice position); next wave scores order + latency from the log** | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | E. Carry `enqueued_at` on queue records (predecessors' winner, still unbuilt per grep 2026-12-12) + READY time at enqueue | 5 | 3 | 4 | 5 | 4 | 21 |
| 3 | B. Quote commit->LANDED proxy as READY latency and tune batching on it | 2 | 5 | 3 | 1 | 3 | 14 |
| 4 | D. Assume constant skew (~126 s here) and correct all clocks by it | 2 | 4 | 3 | 1 | 2 | 12 |
| 5 | C. Seat-group or middle-position special-case in the lander | 1 | 3 | 2 | 2 | 1 | 9 |

**Winner: Option A.** This slice adds the sharpest reason yet to refuse
the proxy: order agrees 11/11 while pacing visibly does not (Finding 2),
so the two loops are separate clocks sharing a queue - only a per-row
stamp with both clocks on one line makes READY->LANDED a measurement
instead of a bound with an unknown sign (C1+C5). E is the durable form of
the same stamp and ranks second, as in both predecessors (grep confirms
it unbuilt). C is refuted by Finding 1 (git2 last, then 3 of 5, then 6 of
11). D is refuted across waves: no constant survives 198-217 s -> 120-123 s
-> 124-130 s.

### Ranked rules (first = do first)

- R1. **Stamp READY time, branch sha, landed sha + clocks, LANDED time and
  slice position per row at landing.** One log line per landed row in the
  landing pass (`superleader/landing_process.py:983-987` snapshot loop,
  grep this run); log-only, no verdict change. This splits batch-delay
  from skew from lander-stamped clocks (Findings 2+4) and turns
  READY->LANDED from a bound into a measurement.
- R2. **Score the next wave before touching order.** FIFO vs READY-age vs
  commit-order inversions on one wave where the predictors disagree;
  zero-inversion predictor wins; until then change nothing (allocated
  commit order monotone in every slice measured: 48/48 across the three
  predecessor slices per `studies/git2-wave30-landing-1212.md:251-253`,
  plus 11/11 here, git + brief clocks).
- R3. **Quote latencies as bounded, with the bound's condition named.**
  Issue-to-land 2916 s here is turn time, not lander wait; commit->LANDED
  126 s is a proxy whose bound direction depends on what the landed clocks
  are (Findings 2-4). A tight band (6 s here) does not promote it.
- R4. **Verify landed shas by diff, not by brief.** `git log --all --grep`
  (one commit), parent diff = intended file, blob equality - as done here
  for `ca098873...`; a brief that quotes no sha (this row's allocation) is
  a claim to verify, and a brief that quotes one is likewise checked,
  never trusted (no "done" without the check's own output).
- R5. **When a rule is reworded serially, diff against the parent's exact
  wording and keep its pin test green at both ends.** Each of the three
  2026-12-12 landings of rule 17 replaced the previous row's embedded
  STUDY note and wording (`ca098873` diff vs `640c05b2`, this run); the
  fragment-pinning test (`tests/test_exam_restart_midturn_loop.py`, 5
  passed at baseline per `loop.md:5` and at HEAD this run) is what makes
  the third rewording checkable rather than cumulative drift. Read the
  parent's version before editing - never re-apply from memory.

First executable step (this cycle, no behaviour change): add the R1 log
line in the landing pass (`superleader/landing_process.py`, snapshot loop
at `:983-987`) with a test asserting the five fields are emitted per
landed row - red first, then green. Cost: one log line + one test; it
makes R2-R3 measurable on the next wave and settles Finding 4 three
slices after it was first measurable.

## Sources

Reference date 2026-12-12. Thresholds: tool/model/API within 60 days,
method within 2 years (`tools/study_freshness_check.py:4-8,30,65-77`).

| # | Source | Date | Age class |
|---|---|---|---|
| 1 | fill11 brief for this row: git2 allocation, LANDED time 04:41:33Z (6 of 11), eleven flips 04:41:23Z-04:41:45Z per allocation list, 04:47:46Z probe OPEN=0 | 2026-12-12 | tool, within 60d |
| 2 | Git slice measured this run: 11 commits 04:39:18Z-04:39:35Z as one parent chain, `ca098873...` parent/diff/clocks, 11 offsets (124-130 s) | 2026-12-12 | tool, within 60d |
| 3 | Subject artefact `skills/superleader/references/loop.md` (embedded STUDY note `:1-8`, marker + rule 17 `:55-57`, checklist `:109`; parent version via `git show ca098873^`) | 2026-12-12 | tool, within 60d |
| 4 | Pin test `tests/test_exam_restart_midturn_loop.py` re-run this run: 5 passed in 0.04 s; baseline claim in artefact `:5`; test itself landed `3ea87ff` | 2026-12-12 (test landed 2026-12-10) | tool, within 60d |
| 5 | Serial-reword siblings measured this run: `9b73fa4` (git1, 02:39:20Z) and `07ef445` (git1, 03:25:09Z), same subject, one file each | 2026-12-12 | tool, within 60d |
| 6 | Predecessor studies `studies/git2-wave30-landing-1212.md` (bands 120-123 s, monotone 48/48 claim `:251-253`, stamp recipe) and `studies/git2-wave27-lastflip-1212.md` (198-217 s) | 2026-12-12 | tool, within 60d |
| 7 | Landing code read this run: `superleader/landing_process.py:983-987` (snapshot loop); `enqueued_at` grep empty in `superleader/`+`tools/`; `tools/test_study_door.py` absent; freshness thresholds (`tools/study_freshness_check.py` tool 60d / method 2y) | 2026-12-12 | tool, within 60d |
| 8 | method: Little's law (proven math named any-age, kept out of the dated count - wait on one work-conserving worker is order-invariant; order here is a measurability question, not a throughput one) | no date (proven math) | method, any age named |

In-threshold dated sources: 7 (rows 1-7; >= 5 required). Row 8 is kept out
of the tool tally by its method class; the >=5 floor is met by rows 1-7
alone.

## Limits

- Note-chain times (SEEN/BURST/mirror/READY) for this row are absent from
  this clone; READY-age prediction and exact READY->LANDED latency are
  therefore bounded conditionally, not tested (Findings 2-3).
- The landed-clock meaning (preserved agent times vs lander-set stamps) is
  unresolved by design of the available clocks; R1 exists to split it.
- Scores in the ranked table are judgement under stated criteria, not
  measurements; R2 replaces them with inversion counts on the next wave.
- Stand-down (done-when 0): `studies/git2-wave33-landing-1212.md` was
  absent at write time (no `git2-wave33*` slug in `studies/`, measured
  this run; brief CHECK red: file not found), so no stand-down applies.

## FILES

studies/git2-wave33-landing-1212.md (new; only file)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave33-landing-1212.md` (floor >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git2-wave33-landing-1212.md` (exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only this studies file added

## CHECK output

Run by the checker sub-agent this cycle (each exit 0), 2026-12-12:

- brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`: 41 lines (floor 5, re-counted after this section was written)
- freshness `python3 tools/study_freshness_check.py studies/git2-wave33-landing-1212.md`: exit 0, dated=9, oldest=2026-12-10, reference=2026-12-12, no STALE lines
- suite `python3 -m pytest -q`: `5069 passed, 4 skipped, 309 xfailed in 165.28s`
- scope `git status --porcelain` at check time: ` M opencode.json` (harness
  dirt, restored before commit), `?? GATES.md` (temp gates, removed before
  commit), `?? studies/git2-wave33-landing-1212.md`; commit contains only
  the study file
- landed sha `ca098873...` re-verified independently: exactly one commit
  for the row id across all refs, author=committer 2026-12-12T04:39:27Z,
  no later `loop.md` commit to HEAD; pin test re-run 5 passed; git2 offset
  126 s recomputed and matched
