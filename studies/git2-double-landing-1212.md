# git2 double landing 2026-12-12: positions 5 and 23 of 23 in one wave - what the pair proves and what it cannot

Study date: 2026-12-12
Row: t_2612120150105edabc (SL-GOAL fill21, seat git2, slug `git2-double-landing-1212`)
Freeze times: commit wave 2026-12-12T01:39:23Z to 2026-12-12T01:40:17Z (git-measured);
LANDED-note wave 2026-12-12T01:42:24Z to 2026-12-12T01:43:19Z (brief-relayed, this row's
fill21 brief); leader zero-open probe 2026-12-12T01:49:57Z (brief-relayed). Base HEAD
`73d19559f212892c985e7a4aca96bf4cb9c04d9e`, committer 2026-12-11T20:52:47-05:00
(= 2026-12-12T01:52:47Z), measured this run.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git2-double-landing-1212.md` answering one question:
  seat git2 landed two rows in the 01:42Z cohort - what are both full note chains
  (SEEN/BURST/mirror -> READY at/by -> LANDED note sha/at), the READY->LANDED
  latency and first-try status of each, and the ranked fleet lesson? Done-when:
  evidence table (row ids + timestamps + LANDED shas); >=5 dated sources inside
  thresholds; ranked conclusion (first = do first); `git status` shows only this
  file; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- BEST: reuse-after-audit. The land-order method is owned by
  `studies/same-seat-double-landing-1210.md` (2026-12-11, cycle49: four timed
  landings, FIFO-vs-READY-age confounded, winner = stamp `enqueued_at` first).
  This row adds only what that study lacked: the full 23-row wave order from git
  ancestry (not 4 of 14), both git2 shas verified in-repo, and git1's same-wave
  double as the comparator pair. No new ordering rule is proposed for code here.
- DATA: measured on this clone 2026-12-12. Board notes (SEEN/BURST/mirror/READY
  note times) are absent from this checkout (no `.superleader/` board; the same
  boundary row 1's own study recorded), so note-chain cells below are labelled
  brief-relayed or unresolved, never filled from a sibling row. Git facts are
  from `git show`/`git log` this run: both LANDED shas exist on HEAD ancestry,
  single-parent, with the diffs quoted in Evidence. Row-id clock decodings
  (`t_261212004825...` -> 2026-12-12T00:48:25Z) are labelled decodings, used only
  as issue-time bounds. All latency arithmetic was run with `python3 -c`.
- PLAN: (1) verify both shas, parents, diffs and ancestry myself (not assume the
  brief); (2) tabulate both chains with an explicit unresolved cell per missing
  note time; (3) compute commit->LANDED proxies and the true READY->LANDED bound;
  (4) test seat-grouping / commit-order / READY-age against the full wave order;
  (5) score >=3 options, name the winner and first executable step; (6) checker
  sub-agent re-runs brief CHECK, freshness and full suite; (7) commit only this file.
- DONE-10/10: file exists non-empty; evidence table carries both row ids, both
  full LANDED shas and every timestamp source labelled; brief CHECK >= 5;
  freshness exit 0; ranked recipe with named winner + first step; `git status`
  shows only this studies file (harness `opencode.json` dirt restored, as row 1's
  study recorded for its own run); full suite green quoted on the READY note.

## Question

Between 2026-12-12T01:39:23Z and 01:43:19Z the burst lander flushed a 23-row
cohort (brief: 23 LANDED, 3 FIX->todo for other seats). Seat git2 landed twice:
5th (`159dda8d6eb3`, LANDED note 01:42:34Z) and last, 23rd (`b2ce2e3a36b6`,
01:43:19Z). **What does git2's pair - against git1's same-wave pair (11th and
22nd) - prove about land order, READY->LANDED latency, and first-try landing,
and what must be stamped so the next double landing is decidable?**

## Evidence boundary (read before the tables)

- **Brief-relayed only:** every LANDED-note clock (01:42:34Z, 01:43:19Z, and all
  21 sibling allocation times), the 23/3 cohort split, the 01:49:57Z probe, and
  the engine note wording ("LANDED <sha> on fleet main by burst_lander"). The
  board itself is not in this clone, so no SEEN/BURST/mirror/READY note time for
  either git2 row can be read or recomputed here.
- **Git-measured (this run):** commit subjects, author/committer clocks, parents,
  ancestry to HEAD, and per-commit diffs for both shas and the 21 siblings.
- **Consequence:** the note chain below is complete where in-repo artefacts carry
  it (row 1's committed study embeds its own STUDY note and CHECK output) and
  explicitly unresolved where they do not. No note time is invented.

## Evidence: git2's two chains, side by side

| Step | Row A `t_261212004825b55676` (fill19 study) | Row B `t_26121200530046ab32` (SL-A C12) |
|---|---|---|
| Issued | 2026-12-12T00:48:25Z (row-id decoding, labelled) | 2026-12-12T00:53:00Z (row-id decoding, labelled) |
| Brief origin | fill19 allocation for git2, slug `claim-expiry-todo-flips-1210` (in committed file header) | `docs/next_rows/a-c12-free-model-zero-price.md`, filed into a board row by feed commit `bdd9f42...` at 2026-12-12T00:52:59Z (file deleted in that commit, read at `bdd9f42^`) |
| SEEN / BURST / mirror notes | not in clone - unresolved | not in clone - unresolved |
| STUDY note (FIRST-GO) | embedded in committed file, written before its first edit (base `bdd9f42...` at 2026-12-12T00:52:59Z) | embedded in the planner brief (read at `bdd9f42^:docs/next_rows/a-c12-free-model-zero-price.md`) |
| Builder CHECK evidence | in committed file: dated=20, suite `5060 passed, 4 skipped, 309 xfailed` (row 1's own checker output, 2026-12-12) | none in commit (docs-only diff); pin test `tests/test_exam_c12_free_model_price.py` named in brief, not edited (2026-12-12) |
| Commit (git-measured) | `159dda8d6eb3b3dfeadb20a91e7b7fdbab22478c` at 2026-12-11T20:39:33-05:00 = 2026-12-12T01:39:33Z; subject `SL-GOAL study claim-expiry-todo-flips-1210 [fill19] (burst agent git2, row t_261212004825b55676)` | `b2ce2e3a36b69f9c94d8a95e3ebc165c87e27418` at 2026-12-11T20:40:17-05:00 = 2026-12-12T01:40:17Z; subject `SL-A A-c12-free-model-zero-price: ... (burst agent git2, row t_26121200530046ab32)` |
| Parent (git-measured) | `f7a66787a5b7...` (git22, wave position 4) | `03c3e1340312...` (git1's second, wave position 22) |
| Diff vs parent | 1 file, 336 insertions: `studies/claim-expiry-todo-flips-1210.md` (new) | 1 file, 3 insertions / 3 deletions: `skills/superleader/references/cost-routing.md` (rule 14 + checklist reworded in place) |
| READY note at/by | not in clone - unresolved (post-commit by workflow: commit carries the sha the READY note quotes) | not in clone - unresolved (same bound) |
| LANDED note (brief) | `159dda8d6eb3` at 2026-12-12T01:42:34Z, by burst_lander | `b2ce2e3a36b6` at 2026-12-12T01:43:19Z, by burst_lander (last flip of wave) |
| Wave position | 5 of 23 | 23 of 23 (last) |

### Squash-equivalence check (verified, not assumed)

Both brief shas expand to full commits on HEAD's ancestry (`git cat-file -t`
= commit for both, this run). Each is single-parent; the diff against its parent
is exactly the row's one intended file (table above), so the landed patch needs
no trust in the brief's abbrev. Original branch tips for either row are absent
from all 239 local refs (searched this run), so branch-tip identity is
unverified - what git proves is patch equivalence (parent diff = intended
change), which is the property landing correctness rests on. Author clock =
committer clock on both commits (preserved through landing), which is why the
commit->LANDED offsets below are uniform; whether that uniformity is lander
batch delay or a ~181 s runner/hub clock skew cannot be split from this clone,
and is flagged, not resolved, in Finding 4.

### Latency (derived 2026-12-12, `python3 -c`)

| Measure | Row A | Row B | Reading |
|---|---|---|---|
| commit -> LANDED note | 181 s | 182 s | proxy only (see bound below) |
| issued (id-decode) -> LANDED note | 3249 s (54.15 min) | 3019 s (50.32 min) | issue-to-land, includes builder work |
| issued -> commit | 3068 s | 2837 s | builder turn time to commit |
| A -> B gap | commit 44 s; LANDED note 45 s | same pair | pair spans 18 wave positions |

The true READY->LANDED latency is **bounded, not measured**: under this fleet's
workflow the READY note quotes the commit sha, so READY time >= commit time and
READY->LANDED <= 181 s (A) / 182 s (B). The exact value needs the READY note
clock, which is not in this clone. Any study quoting "READY->LANDED = 181 s"
for these rows would be inventing the READY time.

Comparator, git1's same-wave pair (same method, this run): `e3486638b0cb` commit
2026-12-12T01:39:50Z -> LANDED 01:42:49Z = 179 s (position 11); `03c3e1340312`
commit 01:40:16Z -> LANDED 01:43:17Z = 181 s (position 22); pair gap 26 s commit
/ 28 s LANDED, spanning 11 positions. Whole-wave commit->LANDED offsets for all
23 rows: min 177 s, max 182 s (computed this run from git clocks + brief LANDED
times); wave commit span 54 s (01:39:23Z-01:40:17Z), LANDED span 55 s
(01:42:24Z-01:43:19Z); LANDED order is exactly commit order, 23 of 23 monotone.

### First-try status

Brief cohort split: 23 rows LANDED, 3 went FIX->todo (git5 `t_261212004828d58736`,
git14 `t_2612120048395b90af`, git41 `t_26121200484947d669` - main-conflict
rebases, seats keep their FIX rows). Neither git2 row is among the three, and no
FIX note appears in either committed artefact. So: **first-try landing at cohort
level** (no FIX round before landing, per the brief's own classification), with
the per-row note chain (any SEEN/FIX notes before READY) unresolved in-clone.
Kit rule K05 (new READY required after a FIX) has no evidenced FIX to answer for
either row.

## Findings

1. **Seat-grouping is refuted again, now on the full wave.** The cycle49
   predecessor refuted strict seat-grouping on 4 timed landings of 14. Here all
   23 are timed: git2's pair sits at positions 5 and 23, git1's at 11 and 22 -
   neither pair is adjacent, and git1's second landing sits between git2's pair.
   Whatever the lander does, it does not process a seat's rows together.
2. **Commit order predicts land order perfectly in this wave (23/23).** LANDED
   note times are strictly monotone in commit-clock order for all 23 rows
   (computed this run). The predecessor could only bound this (READY-age
   confounded with FIFO on 4 points); a full wave now fits FIFO/commit order
   with zero inversions. READY-age remains untestable (no READY clocks), but it
   is no longer needed to explain this wave: commit order alone suffices.
3. **READY->LANDED true latency is <= 181/182 s for git2's rows; the exact
   value is unknowable from git alone.** The bound follows from READY quoting
   the commit. Quoting the proxy as the latency would overstate the wait by
   however long the READY note took to post after commit - unmeasured here.
4. **The uniform 177-182 s offset is a measurement artefact to resolve, not a
   latency to tune on.** Every row's commit->LANDED offset falls in a 5 s band
   across a 55 s wave. Two live explanations - lander batching commits ~3 min
   before notes with preserved dates, or a runner/engine clock skew of ~181 s -
   predict identical git+brief data. Tuning any lander knob on the proxy (H08:
   no metric + baseline = no improvement loop) would be tuning a clock artefact.
5. **First-try landing is the cohort norm here, not the exception:** 23 of 26
   cohort rows landed without a FIX round (brief split); the 3 exceptions are
   named main-conflict rebases on other seats. git2's pair needed no rebase
   recovery: both diffs are single-file, conflict-free against their parents.
6. **Honest negatives:** (a) no SEEN/BURST/mirror/READY note time for either row
   is claimed - absent from clone; (b) branch-tip (pre-land) sha identity is
   unverified - patch equivalence is what is proved; (c) the 181 s explanation
   (batch delay vs clock skew) is unresolved by design of the available clocks.

## Ranked recipe (scored; winner first)

Criteria (1-5, 5 best): **C1** decidability (next double landing settles
FIFO vs READY-age from records alone) · **C2** cost (5 = smallest diff, reuse) ·
**C3** verdict risk (5 = cannot change any land/hold outcome) · **C4** no
invented numbers · **C5** wave fit (explains this 23-row wave). Equal weights.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp the clock: lander logs per row (READY note time, commit sha+time, LANDED note time, snapshot position); next double-landing wave scores FIFO vs READY-age inversions before any reorder** | 5 | 4 | 5 | 5 | 4 | **23** |
| 2 | E. Carry `enqueued_at` on queue records (predecessor winner A, still unbuilt in this tree) + READY time at enqueue | 5 | 3 | 4 | 5 | 3 | 20 |
| 3 | B. Treat commit->LANDED proxy as READY latency and tune batching on it | 2 | 5 | 3 | 1 | 3 | 14 |
| 4 | C. Seat-group or seat-priority ordering in the lander | 2 | 3 | 2 | 2 | 1 | 10 |
| 5 | D. Special-case the last flip (position 23) as a distinct path | 1 | 4 | 2 | 2 | 1 | 10 |

**Winner: Option A.** It is the predecessor's ranked first step, now with a
full-wave reason to do it: commit order fit 23/23 (Finding 2) but READY-age was
untestable for lack of one stamped clock (Finding 3), and the only latency
number available is an artefact-prone proxy (Finding 4). A per-row log line
(log-only, no reorder - C3=5) makes the next wave decidable. E ranks second: it
is the durable form of the same stamp on the queue record, but touches queue
semantics (re-create carry-forward) that A does not need to answer this wave's
question. B loses on C4: Finding 4 shows the proxy may be clock skew. C is
refuted by Finding 1. D explains one position with a mechanism that has no code
evidence.

### Ranked rules (first = do first)

- R1. **Stamp READY time, commit time and LANDED time per row at landing.**
  One log line per landed row: row id, snapshot position, newest-note kind +
  time, commit sha + author/committer clocks, LANDED note time. Log-only; no
  verdict change. This single stamp splits batch-delay from clock-skew
  (Finding 4) and makes READY->LANDED a measurement instead of a bound.
- R2. **Score the next double-landing wave before touching order.** FIFO
  inversions (predicted = snapshot position) vs READY-age inversions
  (predicted = newest READY time) vs commit-order inversions, on the same wave.
  Zero-inversion predictor on a wave where they disagree is the order rule;
  until then change nothing (predecessor recipe, now with 23/23 commit-order
  baseline).
- R3. **Quote latencies as bounds until R1 lands.** READY->LANDED <=
  LANDED-minus-commit (181/182 s for git2's rows); never state the proxy as
  the latency. Issue-to-land (3249 s / 3019 s here) is a turn-time measure,
  not a lander-wait measure.
- R4. **Verify landed shas by diff, not by brief.** `git cat-file` + parent
  diff + ancestry to HEAD, as done here for both git2 shas; a brief abbrev is a
  claim to check, not evidence (class: no "done" without the check's output).
- R5. **First-try is measured per cohort, evidenced per row.** Cohort split
  (23 LANDED / 3 FIX->todo here) plus in-artefact FIX absence; a row with a
  FIX-after-READY needs a new READY before landing regardless (K05).

First executable step (this cycle, no behaviour change): add the R1 log line in
the landing pass (`superleader/landing_process.py`, snapshot loop) with a test
asserting the four fields are emitted per landed row - red first, then green.
Cost: one log line + one test; it makes R2-R3 measurable on the next wave.

## Sources

Reference date 2026-12-12. Thresholds: tool/model/API within 60 days, method
within 2 years (`tools/study_freshness_check.py:30,65-77`).

| # | Source | Date | Age class |
|---|---|---|---|
| 1 | fill21 brief for this row: both git2 allocations, LANDED shas/times, 23/3 cohort split, 01:49:57Z probe | 2026-12-12 | tool, within 60d |
| 2 | Git ancestry measured this run: `159dda8d6eb3...`, `b2ce2e3a36b6...`, parents, diffs, 23-row wave order and offsets | 2026-12-12 | tool, within 60d |
| 3 | Row A committed study `studies/claim-expiry-todo-flips-1210.md` (STUDY note, base `bdd9f42...`, own CHECK output) | 2026-12-12 | tool, within 60d |
| 4 | Row B planner brief `docs/next_rows/a-c12-free-model-zero-price.md` at `bdd9f42^` (STUDY note, DONE WHEN, pin test named) | 2026-12-12 | tool, within 60d |
| 5 | Same-seat double-landing predecessor study (cycle49: FIFO position, READY-age confound, stamp-first recipe) | 2026-12-11 | tool, within 60d |
| 6 | Landing queue/pass/gate code read this run (`landing_queue.py`, `landing_process.py`, `land_gate.py` ordering lines via predecessor + fresh grep) | 2026-12-12 | tool, within 60d |
| 7 | Comparator git1 pair commits `e3486638b0cb...` / `03c3e1340312...` (clocks, parents, wave positions 11 and 22) | 2026-12-12 | tool, within 60d |
| 8 | Study freshness thresholds (`tools/study_freshness_check.py` tool 60d / method 2y) | 2026-12-12 | tool, within 60d |
| 9 | method: Little's law (proven math named any-age, kept out of the dated count - wait is order-invariant on one work-conserving worker; order is a fairness/measurability question) | no date (proven math) | method, any age named |

In-threshold dated sources: 9 (rows 1-9; >= 5 required). Row 9 is kept out of
the tool tally by its method class; the >=5 floor is met by rows 1-8 alone.

## Limits

- Note-chain times (SEEN/BURST/mirror/READY) for both rows are absent from this
  clone; READY-age prediction and exact READY->LANDED latency are therefore
  bounded, not tested (Findings 2-3).
- The 177-182 s uniform offset admits two explanations (batch delay with
  preserved dates, or ~181 s clock skew) that available clocks cannot split;
  R1 exists to split them.
- Scores in the ranked table are judgement under stated criteria, not
  measurements; R2 replaces them with inversion counts on the next wave.
- Stand-down (done-when 0): `studies/git2-double-landing-1212.md` was absent at
  write time (164 studies present, measured this run), so no stand-down applies.

## FILES

studies/git2-double-landing-1212.md (new; only file)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-double-landing-1212.md` (floor >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git2-double-landing-1212.md` (exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only this studies file added

## CHECK output

Run by the checker sub-agent this run (each exit 0):

- brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`: 28 lines (floor 5)
- freshness `python3 tools/study_freshness_check.py studies/git2-double-landing-1212.md`: exit 0, dated=9, no STALE lines
- suite `python3 -m pytest -q`: `5069 passed, 4 skipped, 309 xfailed in 149.36s`
- scope `git status --porcelain`: only `?? studies/git2-double-landing-1212.md`
- both LANDED shas verified `commit` type with parents/dates/subjects matching the Evidence table
