# SL-GOAL study: same-seat double landings in one wave — what order predicts the land order?

Slug: `same-seat-double-landing-1210` · Date: 2026-12-11 · Seat: git47 · Row: t_261211002452a79030

FILES: studies/same-seat-double-landing-1210.md (new; this file only)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** In the cycle49 wave, two seats each landed two rows: git7 at
  00:17:50Z and 00:17:56Z, git47 at 00:17:13Z (its HELP row) and 00:17:53Z
  (its READY row). Does seat, READY-age, or queue position predict that land
  order — and what should be recorded first so the next double landing is
  decidable instead of arguable? Deliverable: this one study file, an evidence
  table with row evidence and timestamps, >=5 dated sources, and a ranked
  recipe whose first item is the do-first step. The brief also names three
  predecessors to cite, not duplicate: git20 fill17 help-hold-release (a
  pre-release checklist, where this study is a post-release outcome audit),
  git2 fill17 lander-wave-batching (batch timing, where git45's sibling study
  holds the closure taxonomy), and git3 fill17 strict-READY (land eligibility,
  where this study is only about cross-row order).
- **BEST:** Reuse the fleet's landed queue-fairness study
  (`studies/git8-lander-queue-fairness-1210.md`, 2026-12-10) rather than
  re-deriving queue order from scratch: it already read every ordering line of
  the landing modules and named the missing clock as the debt. This study adds
  only the wave-order test that study could not run: four known landings from
  two seats in one 48-second window. No new ordering rule is proposed for code
  in this row; the recipe's first step is measurement (stamp the clock git8
  already called for), which is the smallest change that makes seat vs
  READY-age vs queue-position separable on the next wave.
- **DATA:** Brief evidence (cycle49 replacements brief for row
  t_261211002452a79030): wave window 00:17:08Z–00:17:56Z, 14 rows landed,
  including both git7 rows and both git47 rows; git47's first landing is its
  HELP row at 00:17:13Z, its second a READY row at 00:17:53Z; git7 landed at
  00:17:50Z and 00:17:56Z. Gaps computed from those times this run: window
  48s; git7 pair 6s apart; git47 pair 40s apart; offsets from window start
  5s, 42s, 45s, 48s. Verified absent from this checkout (searched this run):
  the four row ids, their READY/SEEN/HELP note times, and the other 10 wave
  landings — so READY-age cannot be scored from repo data, only bounded.
  Code read this run: `landing_queue.py`, `landing_process.py`,
  `land_gate.py`, `status.py`, `tools/study_freshness_check.py`.
  Stand-down check (done-when 0): this slug was absent from this checkout
  and from HEAD history when checked, so no stand-down applies.
- **PLAN:** (1) tabulate the four known landings in land order with gaps;
  (2) state what in-repo code says the land order *is* today, with file:line;
  (3) test each candidate predictor (seat, READY-age, queue position, note
  type) against the four times and mark each supported / refuted / untestable
  on this evidence; (4) rank the surviving hypotheses as a recipe with the
  do-first step named (file + check); (5) run the brief CHECK, the freshness
  tool and the full suite, and record the measured outputs.
- **DONE-10/10:** File exists and is non-empty; evidence table carries row-seat
  ids with timestamps and computed gaps; `## Sources` carries >=5 dated rows
  in-threshold (tools/data within 60 days, methods within 2 years, proven math
  named any-age); ranked conclusion with first = do first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/same-seat-double-landing-1210.md`
  measured >=5; freshness tool exits 0 with no STALE line; `git status` shows
  only this studies file added by this row; READY note on the row carries
  branch/sha plus CHECK output.

## Question

When one seat lands two rows in the same wave, what decides which lands first
— and does the pair land together (seat-grouped), in READY-age order, or in
whatever position the rows happened to hold in the landing queue?

## Evidence: the four known landings, in land order

Source for every time in this table: the cycle49 replacements brief for this
row (seat git47 allocation). Row ids for these four landings are not given in
the brief and were not found in this checkout; seat + note-type is the finest
identifier the evidence carries, and this study invents nothing finer.

| # | Seat | Note type (brief) | Land time (Z) | Offset from wave start | Gap to previous known landing |
|---|---|---|---|---|---|
| 1 | git47 | HELP row | 00:17:13 | 5s | — |
| 2 | git7 | not stated in brief | 00:17:50 | 42s | 37s |
| 3 | git47 | READY row | 00:17:53 | 45s | 3s |
| 4 | git7 | not stated in brief | 00:17:56 | 48s | 3s |

Wave facts from the same brief: window 00:17:08Z–00:17:56Z (48s), 14 rows
landed in it, including both git7 rows and both git47 rows; git45 landed its
last open row in the same wave. The other 10 landings' seats and times are not
in the brief or this checkout, so "known landing" above means known *in this
evidence*, not known in the wave.

Derived pair gaps (computed this run from the brief times): git7 pair
00:17:50Z → 00:17:56Z = 6s; git47 pair 00:17:13Z → 00:17:53Z = 40s. So one
seat's pair is tight (6s) and the other's spans most of the window (40s of
48s) — in the same wave, under the same lander.

## What decides land order in this code today

Read this run; these are the only ordering mechanisms in the tree:

1. **Queue position is the land order.** `enqueue` appends
   (`superleader/landing_queue.py:371-378`, append at `:376`); the default
   `dequeue` pops the front (`:477-485`, `pop(0)` at `:480`); `list()` returns
   stored order and accepts a `sort` argument it never applies
   (`:514-544`, `sort` excluded from filters at `:520`). No record carries an
   enqueue timestamp, so queue position is the only age the queue knows —
   the debt git8's study named (see Sources).
2. **One sequential pass in that order.** `process_queue` snapshots the queue
   with `list(...)` (`superleader/landing_process.py:939`) and processes each
   record in snapshot order (`:987-998`); landed/send_back rows leave,
   conflict/hold rows stay in place (`:1001-1015`). There is no per-pass
   re-sort by seat, row id, or note time in this loop.
3. **The gate decides per row, never across rows.** `land_gate.decide`
   (`superleader/land_gate.py:110-159`) returns land/hold for one row from its
   own notes: newest READY decides (`:130-132`), a FIX after it holds
   (`:134-137`), a SEEN since the previous READY (or earned by an earlier READY
   of the same sha) lands it (`:145-157`). Note *times* matter to the gate only
   as sequence (before/after), never as cross-row age.
4. **READY-age exists only as a status view.** `status.py` builds
   `ready_waiting` from rows whose newest note is READY, sorted oldest-first
   by that note's time (`superleader/status.py:449-468`, sort at `:467`). This
   is a display/lead-signal ordering; nothing in the landing pass reads it, so
   READY-age can only affect land order indirectly — if a lead happens to
   enqueue rows in that order.
5. **Re-create resets position.** Per git8's read of
   `superleader/landing_branch.py:860-870` (cited, not re-read this run): a
   re-created branch record is removed and appended, losing its place. A row
   that waited longest can therefore sit behind a younger row with no trace of
   why in the queue file.

## Findings: testing each predictor against the four landings

1. **Seat-grouped processing is refuted in its strict form.** If the lander
   processed one seat's rows together, each pair would land consecutively.
   Instead the known order alternates git47, git7, git47, git7: a git7 landing
   (00:17:50Z) sits *between* git47's pair (00:17:13Z and 00:17:53Z), and a
   git47 landing (00:17:53Z) sits between git7's pair (00:17:50Z, 00:17:56Z).
   Neither pair is consecutive even among the four known landings, let alone
   in the full 14-row wave. Whatever grouped git7's pair to 6s did not group
   git47's pair at all (40s).
2. **Seat identity alone predicts nothing here.** "git47 before git7" holds
   for the first pair (00:17:13Z before 00:17:50Z) and fails for the second
   (git47's 00:17:53Z is after git7's 00:17:50Z but before its 00:17:56Z).
   With one pair per seat, seat is a label on the rows, not an ordering key —
   and the queue code above contains no seat key at all.
3. **READY-age is untestable on this evidence — and that is the finding.**
   READY-age prediction needs each row's newest-READY (or HELP/SEEN) note
   time. For these four landings the brief gives note *type* only for git47
   (HELP first, READY second), and this checkout holds no board notes for the
   wave rows. What can be bounded: git47's HELP row landed *before* its READY
   row, so if HELP rows are held rows released late (the sibling git7 study's
   subject), effective age — not note type — is the candidate predictor, and
   a "READY notes jump the queue" rule is contradicted by this pair. Any
   stronger claim would require inventing note times; this study does not.
4. **Queue position fits, but fits trivially.** A sequential FIFO pass
   (findings 1–2 in code) predicts exactly the observed shape: land order =
   record position, pairs adjacent only if enqueued adjacently. git7's 6s
   pair is consistent with adjacent records; git47's 40s spread is consistent
   with its two records separated by other wave rows (at least git7's first
   row, and plausibly some of the other 10). But with no enqueue time, no
   position log, and no note times in evidence, FIFO cannot be *confirmed*
   against READY-age either: if rows were enqueued in oldest-READY order,
   both hypotheses predict the same sequence. The two are confounded until
   the queue record carries both a clock and the note time it was enqueued
   under.
5. **The 3s tail gaps are process time, not order evidence.** Gaps of 37s,
   then 3s, then 3s between successive known landings mostly measure the
   unobserved rows processed in between (10 of 14 landings have no time here)
   plus per-row landing work. With 10/14 landings untimed in evidence, no
   rate, throughput, or per-row duration claim is made in this study.

## Ranked recipe (first = do first)

Criteria, stated before scoring: **C1 fit** to the four observed landings ·
**C2 code support** (a mechanism actually in the tree) · **C3 cost** (5 =
smallest diff, stdlib, reuse) · **C4 testability** (decidable from records
alone) · **C5 no verdict risk** (5 = cannot change any land/hold outcome).
Scores are this study's judgement ranking under those criteria, not measured
performance; the measurements that would replace them are the recipe itself.

| Rank | Hypothesis / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **H1 + measure: land order is queue-position FIFO; stamp `enqueued_at` (carry earliest across re-create/rewrites, git8 winner A) and log snapshot position at each landing, then score FIFO inversions vs READY-age inversions on the next wave** | 4 | 5 | 4 | 5 | 5 | **23** |
| 2 | H2: READY-age predicts order, mediated by enqueue (oldest READY enqueued first via the `status.py` ready_waiting order) — testable only once H1's clock exists alongside the enqueue-time note timestamp | 3 | 2 | 3 | 4 | 5 | 17 |
| 3 | H3: note-type priority (HELP before READY, or released-held rows first) — git47's HELP-before-READY pair is consistent but a single pair with unknown note times cannot carry a rule | 2 | 1 | 3 | 3 | 3 | 12 |
| 4 | H4: seat-grouped or seat-priority ordering — strict form refuted by the alternating order; loose form (seat as tie-break) has no code and no observed effect to explain | 1 | 1 | 2 | 2 | 2 | 8 |
| 5 | H5: row-id / branch-name order — no mechanism in the pass, no evidence in the wave; listed so the next reader does not re-derive it | 1 | 1 | 4 | 3 | 4 | 13* |

\* H5 outscores H4 on cost alone; it is ranked last because it explains
nothing observed and its mechanism does not exist in the tree. The ranking
that matters is the top: **do H1's measurement first.** It is the only step
that separates H1 from H2 on future evidence, it reuses git8's already-ranked
winner (one field, one carry-forward rule, no verdict change), and it is what
H08 demands before tuning any ordering knob: a metric (inversion counts under
each predictor, computed on the same wave) and a baseline (the wave's own
snapshot positions) exist before the next cycle tries to improve anything.

Why the losers lose, briefly: H2 is plausible but is currently the *same*
prediction as H1 in disguise — only a record carrying both enqueue time and
READY time can split them. H3 rests on one pair and would couple the queue to
note semantics the gate owns. H4 is refuted in strict form by finding 1 and
unsupported in loose form. H5 is a non-mechanism.

### First executable builder step (a follow-up row, not this one)

- **File (red first):** `tests/test_landing_queue_order.py` — the test file
  git8's study already specified: `enqueue` stamps `enqueued_at`; `list()`
  returns `(enqueued_at, row, branch)` order; a re-created record keeps the
  earliest stamp; `list(sort="age")` is real or raises.
- **Then wire:** the stamp at `landing_queue.py:125-172, 376`, carry-forward
  on re-create (`landing_branch.py:860-870`), and a landing log line per row
  (snapshot position, row, newest-note kind + time) from the pass at
  `landing_process.py:987-998` — log only, no reorder.
- **Decide on the next double-landing wave:** compute FIFO inversion count
  (predicted order = snapshot position) and READY-age inversion count
  (predicted order = newest READY/HELP note time) against actual land order;
  the predictor with zero inversions on a wave where they disagree is the
  order rule. Until that wave exists, change no ordering behaviour.

## Sources

Every row dated; age class per this file's thresholds (tool/data <=60d,
method <=2y from the 2026-12-11 study date). In-threshold dated sources: 8.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | Cycle49 replacements brief, this row (wave evidence: 14 landings, git47 HELP 00:17:13Z, git47 READY 00:17:53Z, git7 00:17:50Z + 00:17:56Z) | 2026-12-11 | row t_261211002452a79030 | The four landings, pair gaps, and alternating order tested above |
| 2 | git8 lander queue fairness study (FIFO record, no clock, ignored `sort`, re-create age reset; winner A = explicit `enqueued_at`) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md | Code order today and the measurement debt this recipe reuses |
| 3 | This repo: landing queue (append enqueue, `pop(0)` dequeue, stored-order `list`) | 2026-12-10 | superleader/landing_queue.py:371-378,477-485,514-544 | Queue position is the only order the record carries |
| 4 | This repo: landing pass (one sequential snapshot pass, landed rows leave, held rows stay in place) | 2026-12-10 | superleader/landing_process.py:939,987-1018 | Land order = snapshot order; no seat/READY re-sort in the pass |
| 5 | This repo: land gate (newest READY decides; FIX-after-READY holds; SEEN-before-READY lands) | 2026-12-10 | superleader/land_gate.py:110-159 | Eligibility is per-row sequence, never cross-row age |
| 6 | This repo: status ready_waiting (newest-READY rows sorted oldest-first by note time) | 2026-12-10 | superleader/status.py:449-468 | READY-age exists as a lead/status view, not a landing mechanism |
| 7 | This repo: study freshness check (tool/model/api <=60d, method <=2y) | 2026-12-10 | tools/study_freshness_check.py:2-8,30,73-77 | The dating rule this Sources table is judged by |
| 8 | git47 regime study refresh (house study shape; STUDY note + ranked recipe precedent) | 2026-12-10 | studies/git47-regime-study-refresh-1210.md | Format precedent only; no landing-order content claimed from it |

Proven math (named, any age, kept out of the dated count): Little's law
(mean wait is the same for every work-conserving order on one worker, so
order is a fairness/measurability question, not a throughput one); aging in
priority scheduling (a priority without an age floor can starve). Both via
git8's method basis (source 2 above).

Brief-named predecessors, for the record: git20 fill17 help-hold-release,
git2 fill17 lander-wave-batching, and git3 fill17 strict-READY are named in
this row's brief as cite-not-duplicate boundaries. No files with those slugs
exist in this checkout (searched this run; the git2/git3 files present are
claim-fairness and quota-scheduling studies), so no content is quoted from
them — the boundaries are respected by scope: this study audits land *order*
after release, not release checklists, batch timing, closure taxonomy
(sibling git45 study), or READY strictness (the gate, source 5).

## Limits

- Four of fourteen wave landings are timed in evidence; the other ten, all
  four row ids, and all READY/SEEN/HELP note times are absent from the brief
  and this checkout. READY-age (H2) is therefore bounded, not tested.
- Seat-grouping is refuted only in strict consecutive form; a parallel or
  batched lander outside this tree could still produce this order — but no
  such mechanism is in this repo, and the in-tree pass is sequential.
- Scores in the ranked table are judgement under stated criteria, not
  measurements; the recipe's first step exists to replace them with counts.

## Check

- Brief CHECK (measured after writing; recorded on the row's READY note):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/same-seat-double-landing-1210.md`
- Freshness: `python3 tools/study_freshness_check.py studies/same-seat-double-landing-1210.md`
- Full suite: `python3 -m pytest -q`
- `git status` shows only this file added by this row (a pre-existing
  worktree-local `opencode.json` modification, not made by this row, is left
  untouched and uncommitted).

## FILES

studies/same-seat-double-landing-1210.md (new)
