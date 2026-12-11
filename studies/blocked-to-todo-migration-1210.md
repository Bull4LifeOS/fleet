# Blocked-to-todo migration: status counts and HELP-decisive counts are different gauges

Row: t_2612110012343aaede (SL-GOAL fill4, cycle48 replacement, seat git46). Slug: `blocked-to-todo-migration-1210`.
Study date: 2026-12-11. Seat: git46.

Date: 2026-12-11
Thresholds applied: tools/models/APIs dated after 2026-10-12 (60 days before the
study date); methods after 2024-12-11 (2 years); proven math flagged any age and
not counted in the dated tally (fleet study-dating spec,
`tests/test_study_freshness_check.py:44-56`). An exactly-at-threshold date is fresh.

FILES: studies/blocked-to-todo-migration-1210.md (new; nothing else changed)

## STUDY note (5 parts, written before any edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study file answering one question end to end: what the blocked->todo migration around 00:00-00:06Z did and did not change, given the brief's board readings (18 blocked at baseline; open total 51 -> 57 despite 10 landings at 00:06:22-00:07:10Z; 11 HELP-decisive open rows at the 00:09:52Z recount). Done-when: evidence table (row ids + timestamps / artifact + at-time, never invented numbers), >=5 dated sources, ranked conclusion whose first item is do-first; brief CHECK (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`) >= 5; `git status` shows only this file; READY note with branch/sha + CHECK output. Stand-down rule first: if this same file had landed from another row, write nothing (checked 2026-12-11: file absent, no git history for the slug — see DATA).
- BEST: reuse-after-audit, then measure the gap. Fleet holdings read first: `superleader/status.py:364-370,449-464` (the newest-note/decisive-note path: a row's lead-waiting state is computed from its newest note text, e.g. `READY `, independent of the status field); `burst/supervisor.py:36-37` (`LIST_STATUS`/`CLAIM_STATUS` = the claimable status vocabulary); `superleader/fleet_aging.py:1-13,27-29` (blocked named as unfinished work; finished set excluded); `superleader/queue.py:80-93` (the queue takes only unblocked items); `studies/git22-zero-open-seat-detector-1210.md:25-36` and `studies/git23-open-goal-monitor-1210.md:39-46,102-107` (two counts share the word "open": seat-side vs board-side — this row is the third collision, status vs decisive-note); `studies/git16-help-escalation-threshold-1210.md:16-24` (HELP-blocked defined by the open ask, not by status). Gap: no in-tree code or study counts a row by both gauges or reconciles a migration; the brief's per-row flip notes/events are not in this clone at all (DATA).
- DATA: measured 2026-12-11 in this worktree before any edit. `ls studies/blocked-to-todo-migration-1210.md` -> absent; `git log --all -- studies/blocked-to-todo-migration-1210.md` -> (none), so no stand-down. Repo grep for `00:09:52`, `HELP-decisive`, `blocked-to-todo`, `51->57`, `18 blocked`: no hits — the migration numbers exist only in the brief for row t_2612110012343aaede (read 2026-12-11), so every board number below is cited as a brief-supplied reading with its at-time, never as a repo-derived tally. No board data file is in tree (`.gitignore:7-8` excludes `.superleader/`; no `*.jsonl`/board db anywhere), matching `studies/git23-open-goal-monitor-1210.md:82-86`. Flow arithmetic run 2026-12-11: `M+N-X = 57-51+10 = 16`; naive mixed-gauge difference `18-11 = 7` (Finding 2 shows why it is not a migration count).
- PLAN: (1) stand-down check + prior work with file:line (done above); (2) define both gauges from in-tree code; (3) reconcile the aggregate numbers with the flow identity and bound what aggregates cannot identify; (4) score counting-rule options, name the winner, give the first executable builder step; (5) checker sub-agent re-runs the brief CHECK, the freshness check and the full suite; (6) hold each DONE WHEN line against the file, fix gaps, commit this file only.
- DONE-10/10: file exists and is non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/blocked-to-todo-migration-1210.md` >= 5; `python3 tools/study_freshness_check.py studies/blocked-to-todo-migration-1210.md` exits 0 (no STALE); evidence table with row ids + at-times; ranked explanation with a named do-first; `git status --porcelain` (after removing the harness's own `opencode.json` edit and this row's temp gates file) shows only this file added; full suite green with its pass count on the READY note.

## Question

Around 00:00-00:06Z blocked rows were migrated to `todo`. At baseline the board read 18 blocked and an open total of 51. Ten rows landed at 00:06:22-00:07:10Z, yet at the 00:09:52Z recount the open total read 57 and HELP-decisive open rows read 11. What did the migration actually move, which of those numbers may be subtracted from which, and what should a leader count after a migration — the row's status, or its decisive note?

Terms (each is read live from in-tree code, not felt):

- **Status gauge**: counts by the row's status field (`todo`, `open`, `claimed`, `blocked`, ...). The claimable vocabulary is in tree: `LIST_STATUS = ('todo','open','claimed')`, `CLAIM_STATUS = ('todo','open')` (`burst/supervisor.py:36-37`); the queue additionally drops items flagged blocked (`superleader/queue.py:80-93`).
- **Decisive-note gauge**: counts by the kind of the row's newest note. In tree this pattern exists for READY: `ready_waiting` is built from `_newest_note(notes)` (`superleader/status.py:364-370`) whose text starts with `READY ` (`superleader/status.py:449-464`). A HELP-decisive row is the same construction with the ask word HELP (`superleader/dm_rules.py:12`): newest note is an unanswered HELP ask. `studies/git16-help-escalation-threshold-1210.md:16-24` defines HELP-blocked by that open ask, never by a status string.
- **Migration**: a status-field flip `blocked -> todo` on an existing row. It creates no row, writes no note, and removes no ask. That one sentence decides most of the question.

One-line answer: **a blocked->todo migration moves a row between status counts only; it leaves the row's decisive note (HELP) unchanged, so after any migration a leader must count held work by decisive note and claimable depth by status, printed side by side with their definitions, and reconcile the flow (landed, migrated, filed) before subtracting anything from anything.**

## The board's own goal (quoted, not rewritten by this file)

Per the kit's one-goal rule this study serves the board's own goal, quoted from `docs/MASTER_GOAL.md:3-5`:

> **Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure.

Area E ("See the fleet") asks the report to show "who works on what, what waits on the lead" (`docs/MASTER_GOAL.md:29-30`). "What waits on the lead" is a decisive-note count (HELP/READY), and "who works on what" is a status count — the migration is exactly the event that tears those two apart, which is why both must be printed.

## Board evidence (brief-supplied readings, each with its at-time; nothing here is repo-derived)

All readings below are from the brief for row t_2612110012343aaede (fleet board, read by the leader/reader seats and quoted in the brief; the clone carries no board snapshot, DATA above). Calendar date 2026-12-11 is the row-id date; times are as stated in the brief.

| # | At-time (2026-12-11) | Reading | Source row/artifact |
|---|---|---|---|
| E1 | baseline (before 00:00Z) | 18 rows blocked (status gauge); open total 51 | brief, row t_2612110012343aaede, Allocation git46 |
| E2 | 00:00-00:06Z | blocked->todo migration window; intent text: "open already >=50 by blocked->todo migration" | brief, row t_2612110012343aaede, Intent |
| E3 | 00:06:22-00:07:10Z | 10 rows landed (5 SEEN rows git45/9/4/46/5, then 5 older hygiene rows git14/11/10/16/8) | brief, row t_2612110012343aaede, Intent + git5 allocation |
| E4 | 00:09:52Z | HELP-decisive open rows = 11 (decisive-note gauge, filtered to open rows); open total = 57 | brief, row t_2612110012343aaede, Allocation git46 |
| E5 | cycle48 sweep (date in brief) | Fill8+fill17: 25 rows still `todo` unclaimed — evidence only, do not touch; HELP-decisive open rows held = 11 in the same sweep | brief, row t_2612110012343aaede, Other open rows |
| E6 | 00:09:52Z | standing READY recount = 3 (same recount instant as E4; different decisive kind) | brief, row t_2612110012343aaede, git4 allocation |

Per-row status-flip evidence (which row ids flipped, when, by whom) is **not visible in this clone**: no board export, event log or JSONL is committed (DATA). That absence is itself Finding 4 — it bounds every explanation below.

## Findings

### 1. The 2x2 table: migration moves rows across the status column, never across the note column

Split every unfinished row at 00:09:52Z by (status is blocked?) x (decisive note is HELP?):

|  | decisive = HELP | decisive != HELP |
|---|---|---|
| status = blocked | a | b |
| status = todo/claimed (open gauge) | c | d |

- Blocked-status count B = a + b. HELP-decisive open count H = c (E4 filters to open rows) — and a HELP-decisive row still sitting in `blocked` is invisible to H as briefed.
- A migration moves a -> c and b -> d: B falls by the number migrated (M), the open/status side rises by M, **H does not change at all** (no note was written), and the row's blocker is exactly as unresolved as the minute before.
- A landing removes a row whose decisive note is READY, i.e. from d (or b if it was blocked-status): the E3 wave cannot move H.
- A new filing enters d (or c if filed straight into a HELP ask).

So the three brief numbers live on three different axes: B0 = 18 is a status margin at baseline (E1), H1 = 11 is a note margin over open rows at 00:09:52Z (E4), and O: 51 -> 57 is a status total. Every error this study exists to stop is a subtraction across those axes.

### 2. The flow identity: 16 net entries are required, and the naive "7 migrated" is a mixed-gauge subtraction

Let O be the brief's open total, L = 10 landed (E3), M = rows migrated blocked->todo, N = new rows filed into the open set, X = other exits from the open set (drops, flips back to blocked, closures outside the wave) between the baseline reading and 00:09:52Z. Then

    O1 = O0 - L + M + N - X   =>   M + N - X = 57 - 51 + 10 = 16.

Consequences, each checkable:

- Gross entries (migration + filings) minus other exits must equal **16**. Landings alone would have taken the open total to 41; the board instead rose to 57, so entries, not landings, dominate this window.
- If X = 0 (no evidence in the brief of other exits), M + N = 16 and M <= 16 of the 18 baseline-blocked rows. The split between M and N is **not identifiable from the aggregates**: any (M, N) with M + N = 16 fits. Per-row `created_at`/`created_by` and flip timestamps (the git9 allocation's evidence shape) are the only way to split it — see Finding 4.
- The tempting `18 - 11 = 7` "rows un-blocked" subtracts a note-gauge count (H1, E4) from a status-gauge count (B0, E1). By Finding 1's table it equals (a0+b0) - c1, a difference of two margins of different tables at different times. It is 7 only as arithmetic; as a migration count it is meaningless until a and b at 00:09:52Z are known. (Ran 2026-12-11: `M+N-X = 16`, `B0-H1 = 7` — DATA.)
- E5 bounds N from below in spirit but not in number: 25 `todo` unclaimed rows from the Fill8+fill17 waves existed at the cycle48 sweep. Their filing times relative to the baseline reading are not in the brief, so they cannot be entered as N = 25 (that would already break the identity: 25 > 16 + X for any small X). They prove large filings were live in this period; they do not price this window's N.

### 3. What the migration bought, and what it risked

Bought (per the brief's intent, E2): the open/claimable total stayed >= 50 after a 10-row landing wave — the board's own floor (`studies/git23-open-goal-monitor-1210.md:39-46` quotes the >=50 open-goals done-when; claimable = `CLAIM_STATUS` (`burst/supervisor.py:36-37`)). Seats did not face an empty queue at 00:06Z.

Risked, by construction (Finding 1): every migrated HELP row (a -> c) is now status-claimable while its decisive note still says "a person with authority must answer". `superleader/queue.py:80-93` skips items flagged blocked; a flipped row loses that flag. Unless the wake path also reads the decisive note, a seat can claim a row whose real next step is a lead decision — the class-8 shape (handing a self-doable/lead step to the wrong hands) catalogued in `studies/git16-help-escalation-threshold-1210.md:36`. The 11 in E4 is the size of that exposure at the recount: 11 open rows whose newest word is still HELP.

### 4. Per-row flip evidence is the missing primitive (and its absence is measurable)

Aggregates admit every (M, N) split summing to 16 (Finding 2). The evidence that would split them — per-row flip notes or events with timestamps — is absent from this clone (DATA: no board data in tree, matching `studies/git23-open-goal-monitor-1210.md:82-86`). This is the same shape as `studies/git22-zero-open-seat-detector-1210.md:65` (no per-seat count exists, so the fill rule has no measured demand side): here, no per-row status-history exists in the repo, so no sweep can attribute a count change to migration vs filing. A leader quoting "migration restored the floor" from aggregates alone is asserting one point in a 17-point family {(M,N): M+N-X=16} without the rows to pick it.

### 5. Ranked explanation of the 51 -> 57 rise (most supported first)

1. **Mixed gauges + status-only migration (adopted).** The rise is M + N - X = 16 (Finding 2); the migration's own share M moved status margins only (Finding 1), leaving all 11 HELP-decisive rows held (E4). The 18 -> 11 visual drop is the mixed-gauge artifact, not 7 recovered rows. Support: E1-E4 + the in-tree note/status split (`superleader/status.py:449-464` vs `burst/supervisor.py:36-37`).
2. **Filing-heavy window.** Fill waves were filing at scale in the same period (E5: 25 todo-unclaimed; the fill4 wave itself filed 4 study rows), so N plausibly carries much of the 16. Support: E5 and the brief's wave list; weakened by E5's unknown filing times (Finding 2).
3. **Migration-heavy window.** M could be as high as 16 if filings in-window were near zero and X = 0. Support: E2's intent sentence ("open already >=50 by blocked->todo migration"). Weakened: that sentence asserts the floor outcome, not the split, and 11 HELP rows remained held either way.
4. **New HELP asks inflated H during the wave.** Flows into c (Finding 1) would raise H1 above any migration-adjusted baseline. Not testable from the brief: no baseline H0 is given. Recorded so the next sweep measures H at both ends (recipe step 1).

Explanations 2 and 3 are both consistent with the aggregates; only per-row evidence (Finding 4) separates them. Explanation 1 is adopted because it is the only one that does not require subtracting across gauges.

## Method basis (proven math, any age — flagged, not counted in the dated tally)

- **Conservation / flow identity** (proven math, flagged): a stock changes only by entries minus exits; `M + N - X = 16` is bookkeeping, not a model. Any attribution violating it is wrong regardless of plausibility.
- **Contingency-table margins** (proven math, flagged): row and column margins of a 2x2 table do not determine its cells; B0 and H1 are margins of different tables at different times, so their difference determines nothing about any cell (Finding 1).
- **Little's law** (proven math, flagged, 1961; `studies/git23-open-goal-monitor-1210.md:170-173`): open depth L = arrival rate x wait; a migration that relabels depth without raising arrival or service rate cannot lower any row's wait — it can only misreport L. The floor is a wait promise, not a relabeling.

These are foundations for the recipe's shape (count both gauges, reconcile flows), not dated empirical claims; they carry no full dates and are not counted.

## Dated sources (all accessed/read on the study date 2026-12-11)

Thresholds as stated at the top: tool/model/API after 2026-10-12; method after 2024-12-11.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Brief board readings E1-E6 (18 blocked baseline; 51->57; 11 HELP-decisive at 00:09:52Z; 10 landed 00:06:22-00:07:10Z; 25 todo-unclaimed) | 2026-12-11 | row t_2612110012343aaede (brief, fleet board readings quoted therein) | tool | Every board number in Findings 1-5; explicitly brief-supplied, not repo-derived (DATA) |
| S2 | Newest-note/decisive-note path (`_newest_note`, READY waiting) (commit 1d90de8, this repo) | 2026-12-08 | `superleader/status.py:364-370,449-464` | tool | The decisive-note gauge exists in tree for READY; HELP-decisive is the same construction |
| S3 | Claimable status vocabulary (`LIST_STATUS`/`CLAIM_STATUS`) (commit 491f63a, this repo) | 2026-12-10 | `burst/supervisor.py:36-37` | tool | The status gauge the >=50 floor counts; migration moves rows into it |
| S4 | Queue skips blocked items (`unblocked` first, by gain per cost) (commit 47ae785, this repo) | 2026-12-08 | `superleader/queue.py:80-93` | tool | What a blocked->todo flip changes operationally, and the claim-a-held-row risk (Finding 3) |
| S5 | HELP ask words and HELP-blocked definition (commit 13ef814, this repo; study commit 658506e) | 2026-12-09 | `superleader/dm_rules.py:12`; `studies/git16-help-escalation-threshold-1210.md:16-24` | tool | HELP-decisive = open HELP ask, defined by the note, not the status (Finding 1) |
| S6 | Zero-open seat detector study: seat-side vs board-side "open" (commit e804506, this repo) | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:25-36,65` | tool | Predecessor collision of the word "open"; the missing-primitive shape Finding 4 reuses |
| S7 | Open-goal monitor study: >=50 floor, claimable gauge, no local board in clone (commit 42d31d2, this repo) | 2026-12-10 | `studies/git23-open-goal-monitor-1210.md:39-46,102-107,82-86` | tool | The floor the migration restored (E2) and why board numbers must be brief-cited |
| S8 | Study-dating spec and freshness checker (commit 1a4a4c6, this repo) | 2026-12-10 | `tests/test_study_freshness_check.py:44-56`, `tools/study_freshness_check.py:4-8,73-77` | tool | 60-day tool / 2-year method thresholds enforced by the CHECK below |
| S9 | Filer-side evidence shape for the sibling attribution question (created_at/created_by per row) (commit 1b0bd68, this repo) | 2026-12-09 | `superleader/fleet_aging.py:31-40` (row time/owner keys the board writes) | tool | The per-row fields Finding 4 names as the only way to split M vs N |

Dated sources inside thresholds: S1-S9 = 9 sources, all 2026-12-08 or newer.

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best) per criterion; weights reflect the finish line here: a leader's count after a migration must be the true held work and the true claimable depth, provable from the next sweep's own numbers.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Gauge correctness | 0.35 | Status and decisive-note counts never subtracted across; held = HELP-decisive regardless of status |
| C2 Reconciliation | 0.25 | Every count change decomposes into landed/migrated/filed/other with row-level evidence; residual 0 |
| C3 Reuse | 0.15 | Extends `status.report`'s newest-note path and the supervisor status vocabulary; no third counter |
| C4 Cost | 0.10 | One report extension + test, stdlib only, no board round-trip |
| C5 Floor safety | 0.15 | >=50 claimable floor stays honest: HELP-held todo rows are not counted as free depth without a label |

### Options scored

| Option | C1 | C2 | C3 | C4 | C5 | Weighted total |
|---|---|---|---|---|---|---|
| A. Dual-gauge sweep + flow reconciliation (winner) | 5 | 5 | 5 | 4 | 5 | **4.90** |
| B. Status-only counts (today's naive reading) | 1 | 2 | 5 | 5 | 2 | 2.40 |
| C. Decisive-note-only counts | 4 | 2 | 4 | 4 | 3 | 3.35 |
| D. Per-row flip audit only (list every flip, no gauges) | 3 | 5 | 2 | 2 | 3 | 3.25 |
| E. Freeze migrations (never flip blocked->todo) | 3 | 3 | 4 | 5 | 1 | 3.05 |

Arithmetic: A = 5x.35+5x.25+5x.15+4x.10+5x.15 = 1.75+1.25+0.75+0.40+0.75 = **4.90**. B = 0.35+0.50+0.75+0.50+0.30 = 2.40. C = 1.40+0.50+0.60+0.40+0.45 = 3.35. D = 1.05+1.25+0.30+0.20+0.45 = 3.25. E = 1.05+0.75+0.60+0.50+0.15 = 3.05.

### Winner and do-first

**Option A: dual-gauge sweep + flow reconciliation. Do first (next sweep, no code needed): print both gauges with definitions and the flow line for the window — `landed, migrated, filed, other exits, residual` — before quoting any migrated count.** That single habit would have made the 00:09:52Z recount self-checking: H1 = 11 held, a status floor restored by M+N-X = 16 entries, and no `18-11=7` sentence ever written.

### Winner recipe (leader counting rule after any migration)

1. **Print both gauges, labeled, every sweep.** Status counts (`todo/open/claimed/blocked/...`, the `burst/supervisor.py:36-37` vocabulary) and decisive-note counts (newest note kind: HELP/READY/FIX/other/none, the `superleader/status.py:364-370,449-464` construction generalized from READY to HELP). A count without its gauge name is not reported (H02: a count is a fact about one exact definition).
2. **Held work = HELP-decisive, whatever the status.** The 11 (E4) are the leader's held set; migrated HELP rows (a -> c, Finding 1) stay held until a DECIDED/repair note answers the ask (`studies/git16-help-escalation-threshold-1210.md:20-24` repair semantics). Status may say claimable; the note says wait — the note wins for held, the status wins for queue order (`superleader/queue.py:80-93`).
3. **Reconcile the window before attributing.** Publish L, M, N, X with row ids for the flipped/filed rows (the `created_at`/`created_by` + flip-timestamp evidence of Finding 4, whose keys the board already writes: `superleader/fleet_aging.py:31-40`). Require `O1 = O0 - L + M + N - X` exactly; a nonzero residual means a gauge definition drifted mid-window and the sweep is re-run, not explained away.
4. **Label floor depth honestly.** The >=50 floor counts status-claimable rows (`CLAIM_STATUS`), but the sweep also prints claimable-minus-HELP-held (`d` in Finding 1's table) so nobody reads relabeled held rows as free capacity (Finding 3, Little's-law anchor).
5. **Freeze the subtraction rule.** Never subtract a decisive-note margin from a status margin (or across sweep times with different gauge sets). The only legal differences are within one gauge across time, decomposed by step 3.

### First executable builder step (follow-up row, not this study row)

Extend `superleader/status.py` `report()` with a `decisive` count (newest-note kind, HELP included alongside the existing READY path at `:449-464`) plus a fixture test in the `tests/test_status*.py` shape: rows spanning all four cells (a, b, c, d) of Finding 1's table; flip a cell-a row's status to `todo` and assert blocked -1, todo +1, HELP-decisive unchanged, and the step-3 identity residual 0. CHECK for that row: the new test + `python3 -m pytest -q` + `python evals/run_evals.py --cases evals/cases`.

### Measurable check (this study row)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/blocked-to-todo-migration-1210.md` >= 5 (S1-S9 carry 9 dated source rows plus dated prose).
- Freshness: `python3 tools/study_freshness_check.py studies/blocked-to-todo-migration-1210.md` exits 0, no STALE line, against the 2026-12-11 reference date.
- Scope: `git status --porcelain` shows only `studies/blocked-to-todo-migration-1210.md` added (harness `opencode.json` edit restored, temp gates file removed).
- Full suite: `python3 -m pytest -q` green (count recorded in Check lines / READY on the row).

## Check lines

Recorded on the branch after the study commit; outputs quoted verbatim in the READY note on row t_2612110012343aaede.

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/blocked-to-todo-migration-1210.md` -> `23` (exit 0, >= 5 required).
- Study freshness: `python3 tools/study_freshness_check.py studies/blocked-to-todo-migration-1210.md` -> `studies/blocked-to-todo-migration-1210.md: dated=12 oldest=2024-12-11 reference=2026-12-11` (exit 0, no STALE).
- Full suite: `python3 -m pytest -q` -> `4204 passed, 4 skipped, 206 xfailed, 1 warning in 217.25s` (checker sub-agent run, 2026-12-11; study row changes no code).

## Row note (for row t_2612110012343aaede)

READY burst/t_2612110012343aaede f080b68

CHECK: grep dated-lines = 23 (>=5); freshness dated=12 oldest=2024-12-11 reference=2026-12-11 exit 0; python3 -m pytest -q -> 4204 passed, 4 skipped, 206 xfailed.

- Prior work reused: `status.py` newest-note path, `supervisor.py` claimable vocabulary, `queue.py` unblocked-first, `fleet_aging.py` row keys; `git22`/`git23` open-gauge studies; `git16` HELP-blocked definition. No prior blocked->todo migration study or slug exists (grep + git-log verified 2026-12-11); stand-down check negative.
- Gap found: the 18-blocked (status, baseline) and 11 HELP-decisive (note, 00:09:52Z) numbers cannot be subtracted across gauges; the flow identity requires M+N-X = 16 net entries behind the 51 -> 57 rise, and per-row flip evidence to split M from N is absent from the clone.
- First executable step: Option A do-first (dual-gauge + flow line next sweep), then the follow-up builder row extending `status.report` with decisive-note counts and the 2x2 fixture test.
- Only file changed: `studies/blocked-to-todo-migration-1210.md` (new).
