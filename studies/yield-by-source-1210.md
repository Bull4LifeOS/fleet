# Yield by goal source recomputed: landed/filed by source, and the missing floors

Slug: `yield-by-source-1210` · Date: 2026-12-11 · Seat: git43 · Row: t_26121023573332e780

Snapshot: recomputed 2026-12-11T01:54:44Z at HEAD `2804a73`
(committer line 2026-12-10T20:27:30-05:00, `SL-C` row
t_261211005327fad2d3). All counts below are from that snapshot unless a
hub timestamp is quoted and labelled as such.

## STUDY note (5 parts, before any edit)

- **ASKS:** one file answering, from board data recomputed at a stated
  snapshot time: landed/filed for studies vs module-audits vs tools vs
  hygiene vs planners across the 2026-12-10 waves, with sources under
  charter floors named with counts, ending in a ranked recipe (first =
  do first). Stand-down check first: `studies/yield-by-source-1210.md`
  did not exist at snapshot (`ls` -> no such file), so nothing is
  duplicated and no other seat's file is touched.
- **BEST:** reuse the nearest predecessor instead of rebuilding it —
  `studies/git27-yield-per-100-by-source-1210.md` (2026-12-10) already
  proved the by-source rate cannot be joined in this clone, and named
  the stamp-the-source fix. This study refreshes only the gap: the
  post-wave numerators at the 2026-12-11 snapshot, and whether any
  per-source charter floor exists to breach.
- **DATA:** measured live in this worktree at the snapshot above, every
  count with its command below; predecessor counts (2026-12-10, 503
  commits) re-measured, not relayed. No `list_tasks` function or CLI
  exists in this repo to recompute from (reader-verified:
  `superleader/cli.py` dispatch has no such command; the hosted listing
  is `Board.rows()`, network-only, `superleader/board.py:335-358`), and
  no board export is committed (`.superleader/` is gitignored,
  `.gitignore:7-8`). So the recompute here is the offline one the
  predecessor used — git-reachable landed subjects plus `Feed:` filing
  commits — and the hub wave timestamps come from this row's own brief
  (t_26121023573332e780, quoted below), labelled hub-side.
- **PLAN:** (1) re-measure landed numerators and the planner filed
  funnel at snapshot; (2) test the charter-floor claim by grep; (3)
  state which yields are computable and which are named gaps; (4) rank
  the recipe so the first step makes the next recompute joinable.
- **DONE-10/10:** this file exists and is the only change
  (`git status --short` shows only it); evidence table carries row ids
  or artifact + at-time; >=5 dated sources in the 60d/2y classes under
  `## Sources` (freshness tool exit 0); a ranked conclusion with the
  winner first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/yield-by-source-1210.md`
  recorded; full suite green with its last line on the READY note.

## Question

For each goal source — studies, module-audits, tools, hygiene,
planners — how many goals filed in the 2026-12-10 waves landed, and
which sources sit under their charter floors? Yield per 100 filed =
landed / filed x 100, where landed is the checked finish line
(status in {landed, done, merged, closed},
`superleader/fleet_diff.py:19`; spec `tests/test_row_yield_report.py`,
row t_261210113012a22d45, 2026-12-10).

## Answer in one paragraph

Only the planner source has a filed denominator in this repo, so only
planner yield is computable: 81.2 filed per 100 offered on
2026-12-10 (26 filed / 32 offered), 46.6 on the bulk day 2026-12-09
(135 / 290), 58.7 overall (242 / 412, derived). Every other source has
a landed numerator and no filed denominator — studies 95 landed
`SL-GOAL study` subjects, module-audits 31 `audit` subjects, tools 8
`tools/` subjects (plus the older SL-KIT channel, 39, none dated
2026-12-10), hygiene 6 `hygiene sweep` subjects, all at snapshot —
so no landed/filed rate and no floor breach can be named for them
without inventing a denominator. And no per-source charter floor
exists in the repo at all: `grep -ri charter studies/ superleader/
tests/ docs/ burst/` returned 0 lines at snapshot. The only floor in
the tree is the pooled >=50 open-goals rule
(`studies/exam-marker-lifecycle-1210.md:32`, 2026-12-10; read in
`studies/git23-open-goal-monitor-1210.md:39-45`). Sources "under
charter floors" therefore cannot be named per source; the honest
names are the gaps below, with counts.

## Evidence table (measured at snapshot unless labelled hub-side)

Method commands, run in this worktree 2026-12-11T01:54:44Z:
`git log --format='%cI|%s'` (558 commits reachable from HEAD
`2804a73`, 499 distinct row ids in subjects), prefix/keyword tallies
recomputed from it, `Feed:` subjects parsed with
`(\d+) planned briefs filed as board rows, (\d+) dropped`.
Committer-date basis for "2026-12-10" rows is the `%cI` date part.

| Source (proxy key, stated) | Landed numerator at snapshot | Filed denominator | Yield per 100 filed |
|---|---|---|---|
| studies — subjects starting `SL-GOAL study` | 95 (all 95 dated 2026-12-10) | not recorded (no source field, see Finding 2) | not computable |
| module-audits — subjects containing `audit` | 31 (11 `SL-GOAL study` audit studies + 20 `SL-GOAL audit` builds, e.g. row t_2612101130122941cc `superleader/land_gate.py`, row t_261210113012a529ea `superleader/brief.py`, both 2026-12-10) | not recorded | not computable |
| tools — subjects containing `tools/` | 8 (6 `SL-GOAL build tools/…` + 2 `SL-GOAL audit tools/…`, all 2026-12-10); separate older channel: `SL-KIT` subjects 39 total, 0 dated 2026-12-10 | not recorded | not computable |
| hygiene — subjects containing `hygiene sweep` | 6 (all `SL-G hygiene sweep: … leak patterns`, 2026-12-10; the 7th `hygiene` subject is a study *about* hygiene scanners, row t_2612101130129c82c1, counted under studies instead) | not recorded on reachable HEAD; wider `--all` census read 12 on 2026-12-10 (`studies/adds-nothing-detection-1210.md:40`) | not computable |
| planners — filed side: `Feed:` commits; landed side: `SL-PLAN` subjects | landed 67 total, 23 dated 2026-12-10 | filed 242, dropped 170, offered 412 over 24 `Feed:` commits 2026-12-06..2026-12-10 | 58.7 overall (derived 242/412x100); by day below |

Planner funnel by committer date (recomputed; matches
`studies/git9-planner-round-lessons-1210b.md:98-105`, 2026-12-10, with
the 2026-12-10 row updated: 22 filed then, 26 now, +4 derived):

| Date | Offered | Filed | Dropped | Filed per 100 offered |
|---|---:|---:|---:|---:|
| 2026-12-06 | 75 | 68 | 7 | 90.7 |
| 2026-12-07 | 5 | 3 | 2 | 60.0 |
| 2026-12-08 | 10 | 10 | 0 | 100.0 |
| 2026-12-09 | 290 | 135 | 155 | 46.6 |
| 2026-12-10 | 32 | 26 | 6 | 81.2 |

Context numerators at snapshot (not brief sources, for scale):
`SL-GOAL` total 126 (95 study + 20 audit + 11 build), `SL-H` 100
(2 dated 2026-12-10), `SL-I` 15 (1 dated 2026-12-10) — so the
2026-12-10 wave is overwhelmingly a study/audit wave: 95 of the 202
commits dated 2026-12-10 carry `SL-GOAL study`, and studies files in
tree = 75 (`ls studies/*.md | wc -l`).

Hub-side timestamps (from this row's brief, t_26121023573332e780 —
quoted, not recomputed offline): 21 lands in
2026-12-10T23:49:23Z..23:51:54Z leaving 17 seats (git2, git3, git10,
git16, git17, git18, git19, git20, git23, git25, git26, git27, git29,
git41, git43, git44, git50) with zero open goals; the brief's intent
is restoring every-seat >=1 and open-goal >=50. Those hub counts are
the pooled floor's current reading, not a per-source one.

## Findings

1. **The wave changed the numerators, not the computability.** Since
   the predecessor snapshot (2026-12-10, 503 commits, `SL-GOAL study`
   49 — `studies/git27-yield-per-100-by-source-1210.md:35-38`), this
   branch gained 55 commits (derived, 558-503) and `SL-GOAL study`
   landed subjects nearly doubled to 95 (+46 derived). Studies are
   now the largest landed channel by far. But a numerator is not a
   yield: with no filed denominator per source, "studies lead" is a
   volume statement, never a rate statement.
2. **No source field exists to group filed rows by.** Row creators
   carry no `source` key (`superleader/sqlite_board.py:243-293`,
   `superleader/board.py:400-405`, `superleader/github_board.py:614-653`,
   read in the predecessor 2026-12-10 at
   `studies/git27-yield-per-100-by-source-1210.md:119-130`), the yield
   tool is still unlanded (`tools/row_yield_report.py` absent;
   `python3 -m pytest tests/test_row_yield_report.py -q` -> 1 passed,
   12 xfailed, re-measured at snapshot), and no committed board export
   exists. Proxy keys (subject prefix, keyword, path) overlap —
   `SL-GOAL audit tools/…` is both an audit and a tool — so proxy
   tallies must never be summed into a fake total.
3. **Planners are the one honest funnel, and their yield is a
   round-shape property.** The bulk day 2026-12-09 supplied 290 of
   412 offered briefs (70.4%, derived) and 155 of 170 drops (91.2%,
   derived), at 46.6 filed per 100 offered against 81.2 on
   2026-12-10. The four feeder drop rules are named in
   `docs/MASTER_GOAL.md:44-50` (2026-12-10 tree), so planner yield
   improves by brief quality per rule, not by a looser feeder.
4. **There is no per-source charter floor to be under.** Grep at
   snapshot: 0 `charter` lines in `studies/ superleader/ tests/ docs/
   burst/`. The only floor in tree is pooled: >=50 open goals
   (`studies/exam-marker-lifecycle-1210.md:32`; monitor study
   `studies/git23-open-goal-monitor-1210.md:39-45,2026-12-10`). A
   per-source breach claim today would cite a floor nobody wrote —
   an invented cap, the class-11 failure. What can be named with
   counts is the pooled pressure the brief reports hub-side at
   2026-12-10T23:49:23Z..23:51:54Z: 17 seats at zero open goals after
   21 lands, i.e. the pooled >=50 and every-seat >=1 floors both
   needing refill, with no per-source split available.
5. **Small denominators would decide wrongly even if filed existed.**
   The spec's own plant (`zeta` 1 sent / 1 landed -> 100.00 REPLACE,
   `tests/test_row_yield_report.py:93-94`, 2026-12-10) is still the
   live trap: tools (8 landed subjects) and hygiene (6) are below any
   minimum-denominator gate today. Report small sources with their
   counts and a Wilson bound, never a bare rate or a REPLACE verdict
   (predecessor finding 5, 2026-12-10, unchanged).
6. **Hygiene's reachable count understates its filed count — say
   which universe you counted.** Reachable-from-HEAD subjects give 6
   `hygiene sweep` commits; the `--all` census on 2026-12-10 read 12,
   3 of them 0-fix
   (`studies/adds-nothing-detection-1210.md:40,2026-12-10`). The gap
   is unlanded burst refs, not landed yield. Any hygiene rate must
   state HEAD-reachable vs `--all` or it compares two universes.
7. **Honest negatives.** (a) No hub `list_tasks` recompute was
   possible offline (no such CLI; hosted listing is network-only and
   per-seat-filtered), so hub-side numbers are quoted from the brief
   with their timestamps, never recomputed. (b) Committer-date
   grouping moves rows across midnight by timezone (HEAD committer
   -05:00 vs hub UTC); day tables are committer-date tables.
   (c) Proxy tallies are evidence of volume and wave shape, not of
   source yield.

## Sources

Age classes: tool/data/API within 60 days of the 2026-12-11 reference;
method within 2 years; proven math any age, named with dates in the
next section and not counted here.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | method: predecessor yield-per-100 study `studies/git27-yield-per-100-by-source-1210.md` (row t_261210204730f450d3) | 2026-12-10 | method (2y) | The metric, the missing source field, the 503-commit baseline re-measured here |
| 2 | method: open-goal monitor study `studies/git23-open-goal-monitor-1210.md` (row t_26121020472635045a) — the pooled >=50 floor | 2026-12-10 | method (2y) | The only in-tree floor; seat-side vs board-side counts kept apart |
| 3 | method: planner-round lessons `studies/git9-planner-round-lessons-1210b.md:98-105` — feed yield by day | 2026-12-10 | method (2y) | Day-by-day filed/dropped funnel cross-checked against the recompute |
| 4 | method: adds-nothing detection `studies/adds-nothing-detection-1210.md:40` — hygiene sweep census | 2026-12-10 | method (2y) | The `--all` 12-sweep / 3 zero-fix counts vs reachable-HEAD 6 |
| 5 | tool: snapshot recompute in this worktree (`git log --format='%cI\|%s'`, 558 commits, HEAD `2804a73`) | 2026-12-11 | tool (60d) | Every numerator in the evidence table, measured not relayed |
| 6 | tool: yield spec test run `tests/test_row_yield_report.py` -> 1 passed, 12 xfailed | 2026-12-11 | tool (60d) | The unlanded tool and the small-denominator plant, live today |
| 7 | method: SessionFarmer/CropChat (harness shifts pass rates for the same model) https://arxiv.org/abs/2611.02440 | 2026-11-02 | method (2y) | Per-source rates are comparable only inside one pipeline generation |
| 8 | method: SatisFix (done-looking work missing a stated requirement) https://arxiv.org/abs/2611.16289 | 2026-11-12 | method (2y) | The numerator must be the checked landed verdict, not a self-report |
| 9 | api: SWE-bench leaderboards (% resolved over a fixed dated set) https://www.swebench.com/ | 2026-12-10 | api (60d) | The fixed-set report shape a by-source yield must take |

## Proven math (any age, not counted above)

- Wilson score interval (Wilson, 1927): report yield with its bound
  whenever sent is small.
- Rule of three (Hanley & Lippman-Hand, 1983): 0 landed in n bounds the
  rate near 3/n — small sources are neither alive nor dead.
- Simpson's paradox (Simpson, 1951): pooled rankings invert when the
  mix shifts; compare sources inside a cohort (same wave shape, same
  pipeline generation), as the 2026-12-09 vs 2026-12-10 planner rows
  show.
- Little's law (Little, 1961): the pooled >=50 floor is queue depth;
  per-source floors, if ever written, are service promises and must
  state an arrival/service basis, not a vanity share.

## Ranked recipe (first = do first)

Criteria (1-5, 5 best): R1 makes landed/filed by source computable;
R2 decision safety (no verdict on a tiny or missing denominator);
R3 no invented rule (floors quoted from board text, C13);
R4 build cost on what exists (K12); R5 testability in the suite.

| Rank | Option | R1 | R2 | R3 | R4 | R5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **Stamp `source` on every filed row at creation (feed/study/audit/tool/hygiene/plan/direct) and land the specified yield tool to read it — then the next recompute is a join, not a proxy tally** | 5 | 4 | 5 | 4 | 5 | **23** |
| 2 | Write any per-source floors into the board's own goal text (one goal, one source) with the count each floor guards — until then, report only the pooled >=50 floor and name per-source breaches as unknown | 3 | 5 | 5 | 5 | 3 | **21** |
| 3 | Minimum-sent gate (30) + Wilson bound beside every yield; counts-only reporting below the gate | 2 | 5 | 4 | 4 | 5 | **20** |
| 4 | Rebalance filing mix by gain per cost inside those guards (C9) — the 2026-12-10 wave landed 95 studies vs 6 hygiene sweeps, a volume skew to correct only once rates exist | 2 | 3 | 3 | 4 | 3 | **15** |
| 5 | Keep deciding from prefix tallies alone (status quo) | 1 | 1 | 2 | 5 | 2 | **11** |

Winner: option 1, executed with the predecessor's order (land
`tools/row_yield_report.py` from the spec in
`tests/test_row_yield_report.py:56-72` first — 12 xfails already
exist as its red test — then stamp `source` in the creators at
`superleader/sqlite_board.py`, `superleader/board.py`,
`superleader/github_board.py`). Option 2 is the guard that stops
today's class-11 failure: no per-source floor verdict exists to act
on, and none may be invented in a tool or a study. Option 5 is
rejected for decisions (it is fine as the volume telemetry it is);
option 4 before options 1-3 would rebalance on numerators alone —
exactly how a 95-landed study wave reads as "studies yield best"
when its filed denominator was never counted.

First executable step for the follow-up builder row: land
`tools/row_yield_report.py` verbatim from the spec and remove the
`xfail(strict=True)` marks in `tests/test_row_yield_report.py`;
CHECK `python3 -m pytest tests/test_row_yield_report.py -q` goes
from 1 passed / 12 xfailed to all passed, then re-run this study's
recompute on the next dated board export and state its snapshot
time. No floor number is changed by that row (C13: the pooled >=50
stays quoted from the board's own text).

## Check

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/yield-by-source-1210.md`
(recorded on the row note with the suite's last line).

Freshness: `python3 tools/study_freshness_check.py
studies/yield-by-source-1210.md` — dated lines under `## Sources`,
no STALE line, exit 0.

READY burst/t_26121023573332e780 8a318195d36d68647e444f67b3a4d6141c0a3c94
(first commit of this file; CHECK measured at that commit: brief grep
`55` including this line's date, freshness `dated=57 oldest=2026-11-02 reference=2026-12-11`
exit 0, `python3 -m pytest -q` -> `4204 passed, 4 skipped, 206
xfailed`.)

Skipped / risk: the hub `list_tasks` recompute named in the brief
could not be run offline (no such CLI in repo; hosted listing is
network and per-seat) — hub timestamps are quoted from row
t_26121023573332e780 (2026-12-10T23:49:23Z..23:51:54Z wave) and
labelled as such; if the lead exports the board, options 1-3 above
turn those quoted counts into a joined recompute.
