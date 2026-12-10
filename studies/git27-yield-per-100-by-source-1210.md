# Yield per 100 by goal source: which channel's goals land, and which to replace

Slug: `git27-yield-per-100-by-source-1210` · Date: 2026-12-10 · Seat: git27 · Row: t_261210204730f450d3

Study date: 2026-12-10

FILES: studies/git27-yield-per-100-by-source-1210.md (new)

## STUDY note (5 parts, before any edit)

- **ASKS:** one new file answering one question end to end: what is
  `yield_per_100` for board goals **by goal source** — per 100 goals a
  source filed, how many reached the finish line (landed) — and which
  single builder-executable change makes that number real and safe to act
  on. Deliver a dated, ranked recipe with a measurable check. Scope is the
  by-source rate itself: not claim latency (`studies/git31-queue-claim-
  latency-1210.md` uses the same word "yield" for a different metric),
  not rounds-to-land by check class (lander-round-economics), not pickup
  stalls (git40). Done-when: question + prior-work-read list + dated
  sources (>=3, in threshold) + measured findings + ranked recipe with a
  named winner + a measurable check + a check line; no code files changed.
- **BEST:** reuse-after-audit, research only the gap. The fleet already
  holds the metric spec with its tests (`tests/test_row_yield_report.py`,
  row t_261210113012a22d45), a per-hour rate tool (`superleader/fleet_rate.py`),
  a rows exporter (`superleader/board_transfer.py`), the finish-line status
  vocabulary (`superleader/fleet_diff.py`), and the feeder's documented
  drop rules (`docs/MASTER_GOAL.md`). The gap is two-part and is what this
  study researches: (1) no goal-source field exists on any row, so the
  grouping key for "by source" does not exist; (2) no minimum-denominator
  guard exists, so a 1-of-1 source can score a perfect yield.
- **DATA:** every number below was measured in this clone on 2026-12-10
  with the command shown, never relayed. Feed funnel from commit subjects:
  23 `Feed:` commits (2026-12-09..2026-12-10) filed 238 briefs as board
  rows and dropped 170 before filing — 408 briefs, 41.7% pre-filing drop
  (recomputed). Landed archive: 503 commits, 442 distinct row ids, prefix
  tally SL-H 100, SL-GOAL 80 (49 of them `SL-GOAL study`), SL-PLAN 64,
  SL-KIT 39, SL-A 25, SL-B 24, SL-G 21, SL-D 19, SL-C 19, SL-E 18, SL-I 15,
  SL-F 15, SL-X 6 (recomputed from `git log --format='%s'`). The yield spec's
  hand values: alpha 5/10 -> 50.00, median 55.0; zeta 1/1 -> 100.00 with
  REPLACE. No board database exists in this clone (`.superleader/` is
  gitignored, `.gitignore:7-8`), so no filed-unlanded denominator per
  source is claimed; the gaps are named, not filled.
- **PLAN:** (1) read the prior work named below with file:line evidence;
  (2) measure the feed funnel and the landed-area tally live from git;
  (3) research the two gaps with dated external sources only; (4) score
  >=5 options on stated criteria, name the winner and its first builder
  step (file + check); (5) checker re-runs the brief CHECK, the freshness
  tool and the full suite; hold each done-when line against the file.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `test -s studies/git27-yield-per-100-by-source-1210.md && grep -c "202"
  studies/git27-yield-per-100-by-source-1210.md` exits 0; prior-work-read
  list present; dated sources table with >=3 in-threshold dated lines
  under `## Sources` (freshness tool exits 0); findings carry measured
  commands; ranked recipe with >=5 scored options, a named winner and a
  first executable step with file + check; `git status` shows only this
  file added; full suite green.

## Question

A **goal** is one filed board row: a unit of work with an id, a status, an
assignee and notes (`docs/OPERATING_MODEL.md:28-29`). A goal's **source**
is the channel through which it entered the board: the planner feed (a
brief under `docs/next_rows/`, area-letter tagged per
`docs/MASTER_GOAL.md:39`), an exam/hardening row, a rule-fault row, a
study row, a planner row, or a directly board-created row.

**yield_per_100** for a source = landed goals / filed goals x 100 for that
source over a dated window, where **landed** is a checked finish line:
status in {landed, done, merged, closed} (`superleader/fleet_diff.py:19`,
`superleader/fleet_aging.py:29`) or a truthy `landed` field (the git42
spec's definition, `tests/test_row_yield_report.py:62`).

The question: for each source, how many of its goals land per 100 filed,
which sources should be replaced (low yield or trivial work), and what is
the smallest change that makes the number real, safe and re-computable?
The answer must be a rate recomputed on a dated export, not a narrative —
and it must not invent a denominator the fleet does not hold.

Out of scope: the claim-latency "yield" (a pass fraction against a
1-minute target, `studies/git31-queue-claim-latency-1210.md:262-263`),
rounds-to-land per check class, and pickup-stall recovery (git40).

## Prior work read (named; read in this clone this run)

How the brief's EXISTING step was served, stated plainly: `search_artifacts`
and `memory_recall` do not exist in this runtime (no such tool ships in this
clone), so they were not run and no run of them is claimed. The lookup was
done against what the clone does hold — git history, `studies/`, `tests/`,
`superleader/` and `docs/` — and `do_not_repeat`'s module
(`superleader/ledger.py:116-142`, overlap of refuted approaches) was read;
nothing refuted overlaps this question, so no approach here repeats a
refuted one.

1. **The yield metric spec (git42, row t_261210113012a22d45, commit
   1fbc299, 2026-12-10):** `tests/test_row_yield_report.py`. Defines the
   tool `tools/row_yield_report.py` (absent here; a READY-PATCH pending
   after FIX round 3, the referenced build commit `14b38286e081` is not in
   this clone): input a rows export (CSV header row or JSON list /
   `{"rows": [...]}`); group key `source|family|source_family` (default
   `unknown`); landed iff status in {landed, done, merged, closed} else a
   truthy `landed` field; duration from explicit minutes fields else
   `claimed_at|created_at -> done_at` stamps; output
   `source/sent/landed/median_task_min/yield_per_100/flag` sorted by
   source; **REPLACE when median < 5 min or yield < 2 per 100**
   (`:56-72`). Its 13 tests include the two traps this study keeps: the
   hand-recomputed anchor (alpha 10 sent / 5 landed / median 55.0 /
   50.00) and the plant `zeta 1 sent / 1 landed -> 100.00 REPLACE` — a
   perfect rate on a denominator of one.
2. **The current rate tool:** `superleader/fleet_rate.py` (commit
   c854c9f, 2026-12-08). `landed_per_hour(events, now, hours)` counts
   in-window `row_done` events (`:124-139`) and `per_agent` splits the
   same count by agent (`:141-157`). Per-hour and per-agent only — never
   per 100, never grouped by source (`:3-6` says why the raw count was
   insufficient).
3. **The export that would feed the report:**
   `superleader/board_transfer.py` (commit f90958f, 2026-12-08).
   `export_rows(board, path)` writes every row as a JSON list, notes
   included, exactly what the spec's tool reads (`:141-152`).
4. **The row shape — and the missing field.** Rows are plain dicts:
   `superleader/sqlite_board.py:243-293` (`create` defaults
   `status="open"`), `superleader/board.py:400-405` (POST payload is
   title/assignee/score/cost), `superleader/github_board.py:614-653`
   (issues from title/body/labels). **No creator, backend or fixture
   carries a `source`/`origin`/`feed`/`planner` key** (verified by reading
   each creator this run). The GitHub backend passes unknown issue fields
   through (`github_board.py:302-304`), so a source field is additive,
   not a rewrite. The nearest provenance in-tree: `brief_rel` on burst
   rows (`burst/supervisor.py:609`), the brief filename's area letter
   (`docs/MASTER_GOAL.md:39`), and the landed commit's subject prefix
   (measured below).
5. **The documented feed path:** `docs/next_rows/README.md:3-4` — the
   lead's feeder reads briefs after the planner's branch lands, files each
   passing brief as a board row, and removes the file;
   `docs/MASTER_GOAL.md:44-50` — the four rules the feeder enforces before
   a brief becomes a row (brief_lint clean, FILES disjoint, stdlib-only /
   no network / no names, builds on what exists), with the drop reason
   recorded on the planner's row. In this clone the feeder itself is
   out-of-tree and `docs/next_rows/` holds only its README.
6. **The finish line:** `superleader/fleet_diff.py:19`
   (`_LANDED_STATUSES = {"landed","done","merged","closed"}`),
   `superleader/fleet_aging.py:29` (`_DONE_STATUSES`), the note gate in
   `docs/OPERATING_MODEL.md:80-83` (SEEN between READY and the branch
   head, no FIX after), and `superleader/verify_gate.py`'s independent
   `CHECK exit=0` demand (quoted in the git48 study, item 3).
7. **The dating rules for this file:**
   `tests/test_study_freshness_check.py:44-56` and the landed tool
   `tools/study_freshness_check.py` (commit 1a4a4c6, 2026-12-10): stated
   study date is the reference; tool/model/API sources stale after 60
   days, method sources after 2 years; only dated lines under a Sources
   heading count.
8. **Prior studies that border this one** (read this run): lander-round-
   economics (rounds-to-land per check class), git48 first-try rate
   (branches, not goals), git40 pickup recovery (a different funnel
   stage). None measures yield by goal source — the gap this file closes.

## Sources

Age classes per the fleet study-dating spec: tools/APIs after 2026-10-11
(60 days before the 2026-12-10 study date); methods after 2024-12-10
(2 years). Rows 1-2 were fetched live on the study date.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | SWE-bench official leaderboards (Verified / Bash Only / Lite: "% Resolved, the percentage of task instances solved" per instance set) | 2026-12-10 | https://www.swebench.com/ | api (60d) | The standard report shape for a pass rate: percentage resolved over a fixed, dated instance set — the shape yield_per_100 must take over a fixed filed-goal set |
| 2 | arXiv API query ("coding agent" AND "pass@1", newest first, 47 results, run live) | 2026-12-10 | http://export.arxiv.org/api/query?search_query=all:%22coding+agent%22+AND+all:%22pass%401%22 | api (60d) | Dated retrieval of the method sources below; no method is cited from memory |
| 3 | SessionFarmer / CropChat: harvesting SWE tasks from real work sessions | 2026-11-02 | https://arxiv.org/abs/2611.02440 | method (2y) | Measured pipeline effect: harness choice shifts Pass@1 by up to 8.4 pp for the same model — a per-source rate is only comparable with the pipeline held fixed |
| 4 | SatisFix: specification satisficing in coding agents | 2026-11-12 | https://arxiv.org/abs/2611.16289 | method (2y) | A goal can be marked done while missing a stated requirement — the numerator must be a checked verdict, not a self-report |
| 5 | git42 yield spec and its 13 tests (this repo) | 2026-12-10 | `tests/test_row_yield_report.py` (commit 1fbc299) | method (2y) | The metric, the REPLACE thresholds and the small-denominator plant this study reuses |
| 6 | fleet_rate module: landed_per_hour / per_agent (this repo) | 2026-12-08 | `superleader/fleet_rate.py` (commit c854c9f) | tool (60d) | The rate tool that exists today and what it does not do (per 100, by source) |
| 7 | board_transfer.export_rows (this repo) | 2026-12-08 | `superleader/board_transfer.py` (commit f90958f) | tool (60d) | The export that supplies the report's input; rows land in it unchanged, so a stamped source field travels with them |
| 8 | study freshness spec and tool (this repo) | 2026-12-10 | `tests/test_study_freshness_check.py` + `tools/study_freshness_check.py` (commit 1a4a4c6) | tool (60d) | The age classes this table is judged by |

## Foundational methods (proven math; any age, not counted in the dated tally)

- **Rule of three** (Hanley & Lippman-Hand, 1983): zero successes in n
  trials bounds the true rate at roughly 3/n. A source with 2 sent and 0
  landed is bounded at ~150 per 100 — neither alive nor dead. This is the
  arithmetic behind the minimum-sent gate in the recipe.
- **Wilson score interval** (Wilson, 1927): the reported form for a small
  sample proportion. Yield must ship with its interval, not as a bare
  point, whenever sent is small.
- **Laplace's rule of succession** (1774): smoothing small denominators
  toward the fleet-wide rate before ranking sources against each other.
- **Simpson's paradox** (Simpson, 1951): a pooled ranking can invert when
  the mix shifts — compare sources within a cohort (same pipeline
  generation, same task kind), and never rank on pooled numbers alone.
- **Little's law** (Little, 1961): median task minutes tie the yield rate
  to work-in-progress; a source that lands fast on tiny tasks inflates
  rate while adding no gain — which is why the median guard sits beside
  the yield threshold in the spec.

## Findings

1. **The metric is fully specified and test-proven — and not live.**
   `tests/test_row_yield_report.py` (1fbc299) holds the metric, the
   REPLACE rule and 13 tests; the tool `tools/row_yield_report.py` is not
   in this clone (README-PATCH pending after FIX round 3; build commit
   `14b38286e081` absent). Measured today: `python3 -m pytest
   tests/test_row_yield_report.py -q` -> 1 passed, 12 xfailed. So the
   fleet currently cannot answer the question at all: without the tool
   there is no per-100 arithmetic, and today's counter
   (`fleet_rate.landed_per_hour`) is per-hour and per-agent only.
2. **The binding constraint is attribution, not arithmetic.** No board
   row anywhere in the kit records its source (creators read this run:
   `sqlite_board.py:243-293`, `board.py:400-405`,
   `github_board.py:614-653`). Even with the tool landed, every row
   groups under the default key `unknown` — the by-source question stays
   unanswerable. The GitHub backend already passes unknown fields through
   (`github_board.py:302-304`), so stamping `source` at filing is
   additive. Until then the only usable keys are proxies: `brief_rel` on
   burst rows (`burst/supervisor.py:609`), the brief filename's area
   letter (`docs/MASTER_GOAL.md:39`), and the landed commit's subject
   prefix (finding 4).
3. **The one source with a real, dated funnel today is the planner feed —
   and it loses 41.7% before the numerator starts.** Measured from all 23
   `Feed:` commit subjects on this branch (`git log --format='%s' |
   grep '^Feed'`, 2026-12-09..2026-12-10): 238 briefs filed as board rows,
   170 dropped before filing, 408 briefs total -> a 41.7% pre-filing drop
   (recomputed). Per `docs/MASTER_GOAL.md:44-50` the drops are attributable
   to four named rules (brief_lint, FILES disjoint, stdlib/no-network/no-
   names, reuse) — so if the feeder logs the rule per dropped brief, the
   feed's *brief-quality* yield per 100 submitted becomes measurable
   today from data the fleet already produces. Dated feed commits:
   `19a1a18`, `281aa70`, `0d5aafa`, `7b05496`, `e0ac47d` (2026-12-10) and
   18 more on 2026-12-09..10.
4. **Landed volumes by area proxy (the numerator side only).** Measured
   from `git log --format='%s'` on this branch (503 commits, 442 distinct
   row ids), tally by landed-subject prefix: SL-H 100, SL-GOAL 80 (49 of
   them `SL-GOAL study`), SL-PLAN 64, SL-KIT 39, SL-A 25, SL-B 24, SL-G 21,
   SL-D 19, SL-C 19, SL-E 18, SL-I 15, SL-F 15, SL-X 6 (each recomputed).
   Reading: the exam/hardening channel (SL-I exam cases + SL-H hardening)
   is the largest landed channel at 115 commits, and the study channel
   (SL-GOAL study) filed 49 landed study rows and 29 study files on this
   branch (`ls studies/*.md | wc -l`). But **no source's filed-unlanded
   denominator is visible in this clone** — `.superleader/` is gitignored
   (`.gitignore:7-8`) and the feed commits do not name the rows they
   filed — so no true yield_per_100 by source can be quoted yet. Any
   number of that shape from this clone would be invented; the gap is
   named instead.
5. **Small denominators decide wrongly, and the spec's own plant proves
   it.** The git42 anchor includes `zeta`: 1 sent, 1 landed, median 2.0 ->
   yield 100.00 with REPLACE on the median rule — a perfect rate from a
   denominator of one. Under the rule of three (1983) a source with 2
   sent and 0 landed is still bounded at ~150 per 100; at n=1 the rate
   carries no information. So the REPLACE rule needs a minimum-sent gate
   (30) before it may fire, and yields below it should be reported with
   the Wilson bound (1927) beside them, not acted on.
6. **The numerator must be a checked verdict.** SatisFix (2026-11-12)
   documents coding agents committing to implementation choices that miss
   a stated requirement while looking acceptable — the same failure as a
   row marked done by its own agent. The kit's finish line is already the
   checked one: status in {landed, done, merged, closed}
   (`fleet_diff.py:19`) reached only through SEEN-before-READY with no FIX
   after (`docs/OPERATING_MODEL.md:80-83`) and an independent
   `CHECK exit=0` at close (`verify_gate.py`). yield_per_100 must count
   that gate's verdict, never a self-report.
7. **The pipeline is a confound; report the generation with the rate.**
   SessionFarmer (2026-11-02) measures harness choice shifting Pass@1 by
   up to 8.4 pp for one unchanged model. A source's yield measured on one
   pipeline generation does not transfer to the next, and a pooled
   ranking across generations can invert (Simpson, 1951). The report must
   therefore carry source, sent, landed, median, yield **and** the dated
   window/pipeline generation, and sources must be compared inside a
   cohort.
8. **Honest negatives.** (a) No live board data exists in this clone, so
   findings 3-4 are funnel-side and landed-side measurements, never a
   joined yield. (b) The area tally is a proxy for source (the landed
   archive's subject prefix), not a recorded field — it is the evidence
   that the attribution gap is worth fixing, not a substitute for it.
   (c) The external sources measure model Pass@1 and benchmark resolution
   rates; they supply the measurement discipline (fixed set, checked
   verdict, small-n guard, pipeline fixed), not fleet numbers.

## Ranked recipe

Criteria (each scored 1-5, 5 best): **C1** answers the question (a
by-source yield_per_100 becomes computable) · **C2** decision safety (no
REPLACE on a denominator that cannot carry one) · **C3** build cost (5 =
reuse a spec that already exists, no new design) · **C4** sources covered
· **C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **B. Stamp goal provenance at filing: a `source` field on every created row (feed:`<area letter>` from the brief filename, `exam`, `rule`, `study`, `plan`, `direct`), passed through by every creator and carried unchanged by `export_rows`** | 5 | 4 | 3 | 5 | 3 | **20** |
| 2 | A. Land `tools/row_yield_report.py` verbatim from the READY-PATCH spec in `tests/test_row_yield_report.py:56-72` | 5 | 2 | 5 | 2 | 5 | **19** |
| 3 | C. Minimum-sent gate (30) + Wilson lower bound in the REPLACE rule, reported beside the yield | 2 | 5 | 2 | 5 | 5 | **19** |
| 4 | D. Surface the by-source table (source/sent/landed/median/yield/flag) in the fleet report and the wake loop | 3 | 3 | 4 | 4 | 4 | **18** |
| 5 | E. Status quo: keep counting `row_done` per hour per agent | 1 | 3 | 5 | 1 | 5 | **15** |

**Winner: the ordered recipe A -> B -> C (B is the top-scoring change and
owns the by-source half; A is executed first because it is the zero-design
half whose check already exists).** A first: the tool is specified to the
line and its 13 tests already exist, so landing the patch is mechanical
and immediately produces yield_per_100 for every source key present plus
the overall rate — with `python3 -m pytest tests/test_row_yield_report.py
-q --runxfail` going from 1 passed / 12 xfailed to 13 passed as the
landing signal. B second: without a stamped `source` every row lands in
the default `unknown` bucket and the by-source question stays unanswerable;
the GitHub backend already passes unknown fields through
(`github_board.py:302-304`), so the field is additive, and the feeder's
area-letter convention (`docs/MASTER_GOAL.md:39`) supplies the value for
the feed channel. C third: once real per-source denominators exist, the
REPLACE rule must not fire on a handful of rows — the spec's own `zeta`
plant (1/1 -> 100.00) is the proof. D last: reporting the table is worth
little until the table is real. E is rejected: a per-hour raw count is
exactly the gap `fleet_rate.py:3-6` was hardened to expose.

### Winner catch spec (for the follow-up builder)

- **A (land the tool):** create `tools/row_yield_report.py` verbatim per
  the READY-PATCH text in `tests/test_row_yield_report.py:56-72` (stdlib
  argparse CLI, `--selftest` 6 checks, CSV/JSON input, `source|family`
  grouping, landed iff status in {landed, done, merged, closed} else a
  truthy `landed` field, REPLACE on median < 5 min or yield < 2 per 100),
  then remove the `xfail(strict=True)` marks in the spec's test file.
  Landing signal: the 12 xfailed tests XPASS(strict) until the marks go
  — that is the red-to-green proof.
- **B (provenance):** every row creator accepts and stores a `source`
  value unchanged; the feeder stamps `source=feed:<area letter>` from the
  brief filename at filing and `exam` / `rule` / `study` / `plan` /
  `direct` for the other channels; `export_rows` already carries rows
  as-is, so the stamped value reaches the report untouched. One new test
  shape: create rows with two sources, export, and assert the report
  groups by them.
- **C (guard):** with the tool landed, add the minimum-sent gate so a
  source with fewer than 30 sent rows reports its yield with the Wilson
  bound and never fires REPLACE, while the 100-sent plant still does.
  Note the spec conflict this resolves: under the gate the `zeta` 1-row
  plant must move from REPLACE to no-flag, so the spec's expectations are
  updated in the same commit, with the change stated in the test docstring.

### Execution steps (A -> B -> C)

1. **A, red first:** with `tools/row_yield_report.py` absent,
   `python3 -m pytest tests/test_row_yield_report.py -q` shows 1 passed,
   12 xfailed (recorded above). Create the tool verbatim from the spec;
   the 12 tests XPASS(strict) — the patch-landed signal.
2. **A, green:** remove the `xfail(strict=True)` marks; the file is 13
   passed; record one real-shape run on a synthetic-but-realistic export
   (the spec's epsilon/zeta fixture shape) and say it is synthetic.
3. **B:** stamp `source` in each creator + the feeder convention above;
   one new test that two sources group separately through
   export -> report.
4. **C:** add the gate + bound; update the `zeta` expectation with the
   reason in the docstring; the 100-sent REPLACE plant stays REPLACE.
5. **Verify:** `python3 -m pytest -q` green after each step; the by-source
   table is then re-run on the next dated board export, and the recipe is
   proven when a source's yield moves on weeks no test saw — compared
   inside a cohort (same pipeline generation), never pooled.

## Row note and first executable step for the follow-up builder row

Prior work reused: git42's metric spec and its 13 tests (1fbc299, the
whole arithmetic half), `fleet_rate` (the rate vocabulary and its
per-hour limits), `board_transfer.export_rows` (the input contract),
`fleet_diff`/`fleet_aging` (the finish-line statuses), the feeder's
documented area-letter and drop rules. Gap researched externally: the
report shape over a fixed instance set (SWE-bench, 2026-12-10), the
pipeline confound and small-sample guard (arXiv 2026-11-02 and
2026-11-12), and the small-n arithmetic (rule of three, 1983; Wilson,
1927). Nothing from this clone was invented: every tally carries its
command, and the missing board denominator is named as a gap.

- **File:** `tools/row_yield_report.py` (new; verbatim from the READY-
  PATCH spec), then the `xfail` marks removed in
  `tests/test_row_yield_report.py`.
- **Check:** `python3 -m pytest tests/test_row_yield_report.py -q
  --runxfail` — 1 passed / 12 xfailed today, 13 passed after step 1;
  full gate `python3 -m pytest -q`.

## Check

`test -s studies/git27-yield-per-100-by-source-1210.md && test $(grep -c "202" studies/git27-yield-per-100-by-source-1210.md) -ge 5`

Freshness (age classes for the Sources table above):
`python3 tools/study_freshness_check.py studies/git27-yield-per-100-by-source-1210.md` — must print `dated=` with no `STALE` line and exit 0.

## Row status

READY burst/t_261210204730f450d3 5aa11a1deb35 (sha of the commit that
first filed this study's content; this status line names it)