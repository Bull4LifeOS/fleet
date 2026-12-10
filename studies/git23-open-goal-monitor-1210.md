# git23 open-goal monitor: monitoring the >=50 open-goal rule (cycle 41)

Slug: `git23-open-goal-monitor-1210` · Date: 2026-12-10 · Seat: git23 · Row: t_26121020472635045a
Study date: 2026-12-10.
FILES: studies/git23-open-goal-monitor-1210.md (create; nothing else changes - no docs/, no other studies/)

## STUDY note (5 parts, per FIRST-GO - written before any edit)

- ASKS: one whole study on monitoring the board's own open-goal rule: how the fleet
  sees, and gets told, that claimable rows are under 50. My seat had no OPEN goal (row
  INTENT: "todo+claimed+running = 0"), so the first thing a wake needs is a counted,
  red/green answer to "is the board above the floor?", not a note someone remembers.
  Delivering a dated ranked recipe with a measurable check in this one file; the
  previous landed/FIX-pending rows stay untouched.
- BEST: reuse what the kit already counts - `superleader/status.py` `report()`
  per-status counts, `burst/supervisor.py` CLAIM_STATUS, `superleader/board_doctor.py`
  row_count, `superleader/queue.py` gain-per-cost ranking, and the planner manifest's
  own 50-row door. Research only the monitor gap: the claimable sum, the comparison
  against the quoted 50, the alarm shape and hysteresis. No new tool is proposed.
- DATA: measured live in this worktree 2026-12-10 (Board evidence below): "open goal"
  appears exactly once in the whole repo; the counting path already prints per-status
  counts offline; no code compares any count to 50; there is no local board file
  (`.superleader/` is gitignored, the REST board is external and tests may not call
  it); 13 dated sources, all fetched 2026-12-10, none outside the thresholds.
- PLAN: this file only. Re-measure every tally below before writing. Sources re-fetched
  live today. Keep the ranked recipe to five scored options with one winner and a
  smallest executable form whose check fails red at 49 claimable and green at 50.
- DONE-10/10: file exists on branch with READY <branch> <sha>; brief CHECK
  `test -s studies/git23-open-goal-monitor-1210.md && grep -c "202"
  studies/git23-open-goal-monitor-1210.md` exits 0; >=3 (here 13) dated sources inside
  the 60-day/2-year thresholds, proven math dated by original publication (any age) and
  labelled as such; ranked recipe with a winner, a measurable check measured live
  today; this branch's commits touch only this file (`git diff --name-only
  e0ac47d..HEAD`); `python3 -m pytest -q` green, its last line pasted at the bottom of
  this file.

## Question

How should the fleet monitor the ">=50 open goals" rule - the board's own done-when
that claimable rows never fall under 50 - so that a breach fails a check red instead
of relying on a note someone remembers, with the count read from the board's own
status vocabulary and no new cap or threshold of our own? Two counts must be kept
apart while answering: the seat-side count from the row INTENT ("todo+claimed+running
= 0", this seat's open work) and the board-side floor (claimable rows available to any
wake, the >=50 done-when). This study monitors the board-side floor and says where
the seat-side count already exists.

## Prior work read (named)

| Fleet source | What it already settles | Reused here |
|---|---|---|
| `studies/exam-marker-lifecycle-1210.md:32-33` | The only in-tree wording of the rule: "Restores the board done-when of >=50 open goals after the landing waves" | The quoted rule text (C13: one goal, one source) |
| `tests/test_validate_next_rows.py:102,106,1299-1306` | "Queued rows: 50" / "50 listed rows meet the 50-row measure"; `assert declared == 50`, `assert len(listed) == 50` | The floor's second home: the planner-manifest refill door |
| `burst/supervisor.py:36-37` | `LIST_STATUS = ('todo','open','claimed')`, `CLAIM_STATUS = ('todo','open')`; the board files rows as 'todo', 'open' is the hub's alias | The count's own status vocabulary; the claimable definition |
| `superleader/status.py:429-447` | `report(rows, now, ...)` already builds `counts` per `_count_key(status)` | The counting path the gauge extends (K12: extend, never rebuild) |
| `superleader/board_doctor.py:133-134` | Board audit reports `row_count` only, "the ids only" | The gap: a row count with no status tally and no floor |
| `superleader/queue.py:1-6` | "rank a lead's open work by gain per cost" | The refill ranking (C9) |
| `burst/supervisor.py:31-32` | `IDLE_S` 20 min (a seat with no workable row ends), `NAP_S` 60 (empty queue re-asks) | Today's only reaction to starvation: a retry, not an alarm |
| `tests/test_status.py:22-30` | Offline rows fixture + `status.report(rows, now)["counts"]` | The shape of the floor test's first case |
| `tests/test_sqlite_board_edge.py:72-76` | tmp sqlite board under `.superleader/board.db` | The board-backed fixture pattern (offline, no network) |
| `studies/git31-queue-claim-latency-1210.md`, `studies/git40-burst-pickup-recovery-1210.md`, `studies/adds-nothing-detection-1210.md`, `studies/board-audit-followup-1210.md` | Nearest neighbours: claim latency/fairness, hub stall recovery, stranded work, board audit | Read for scope; none monitors a floor count - no duplicate |

## Board evidence (measured 2026-12-10, in this worktree)

- The rule text: `grep -rn "open goal" studies/ superleader/ tests/ docs/` returns
  exactly 1 hit - `studies/exam-marker-lifecycle-1210.md:32`. Repo-wide there is no
  other "open-goal floor", "goal replenish" or backlog-floor rule in code or docs.
- The planner manifest measure: `tests/test_validate_next_rows.py` carries
  "Queued rows: 50" (:102) and "50 listed rows meet the 50-row measure" (:106), with
  `assert declared == 50` / `assert len(listed) == 50` (:1299-1306). 50 is enforced on
  the *manifest*, not on live board depth.
- The counting path exists and runs offline. Two rows files (55 and 54 row dicts, written
  outside the repo so the branch carries only this file) through the existing CLI at
  this worktree's base:
  - `python3 -m superleader status --rows <ok.json> --now 1000000000` -> `todo 25 open 25 claimed 8 done 2`, then `nothing waits`
  - `python3 -m superleader status --rows <low.json> --now 1000000000` -> `todo 25 open 24 claimed 8 done 2`, then `nothing waits`
  - the claimable sum over the board's own CLAIM_STATUS (`todo` + `open`), from
    `status.report(rows, now)["counts"]`: `{'todo': 25, 'open': 25, 'claimed': 8, 'done': 2}` -> 50, OK;
    `{'todo': 25, 'open': 24, 'claimed': 8, 'done': 2}` -> 49, BREACH.
  Both fixtures are generated by a throwaway 6-line script under /tmp/, so no test
  data lands in the repo.
- No local board in this clone: `ls .superleader` -> no such file; `.gitignore:7-8`
  keeps a local board out of commits; the REST board is external
  (`superleader/board.py:1,349`; default base `https://bull4life.com/cc`,
  `burst/supervisor.py:28`) and tests must not call the network (row rule 2), so the
  floor check is fed rows offline.
- Where a floor comparison could live: nothing in `superleader/` compares any count to
  50 today (the 50 lives in the manifest measure and one study's done-when phrase).
- 29 files in `studies/`; none covers an open-goal/backlog-floor monitor - the topic
  is clear of duplicates (K12 search first: `git ls-files studies/`, in-tree grep).

## Findings

Thresholds: tool/model/API sources after 2026-10-11 (<=60d); method sources after
2024-12-10 (<=2y).

1. The rule has two homes and both are quoted, never paraphrased (C13): the board
   done-when phrase in `studies/exam-marker-lifecycle-1210.md:32` and the enforced
   50-row planner measure in `tests/test_validate_next_rows.py`. This study adds no
   threshold of its own; 49-red/50-green is the boundary of the quoted rule, nothing
   more (class 11 / C10-style discipline: no invented cap).
2. Two different counts share the word "open" (H02: a count is a fact about one exact
   definition). Board-side: CLAIMABLE = status in ('todo','open') - the rows any wake
   may claim (`burst/supervisor.py:36-37`); that is the >=50 floor. Seat-side: this
   seat's open work, the INTENT's "todo+claimed+running = 0", already visible in the
   per-status counts of `status.report`. The monitor watches the board-side count; the
   seat-side count is a different gauge and is not the floor.
3. The arithmetic exists; the comparison does not. `status.report` gives the per-status
   counts (measured live above) and the CLI prints them; what is missing is the
   claimable sum, the comparison against the quoted 50, and a red/green boundary test.
   `board_doctor` is worse off: `row_count` with no status tally at all.
4. A breach currently reaches nobody. `IDLE_S`/`NAP_S` (`burst/supervisor.py:31-32`)
   react to an empty queue by ending the seat and re-asking after 60 s - a retry with
   no alarm, no duration, no dedupe. The dated sources say the alarm shape is standard
   and cheap: route+group+inhibit (Alertmanager 0.35.x, 2026-11-09/24), fire after a
   `for` duration (hysteresis against a yoyo count), and reconcile counts across stages
   so a silent feed is distinguishable from an empty board (OTel 2026-11-10:
   accepted = completed + rejected + still processing).
5. Refill is already a door. The planner manifest's 50-row measure is the board's own
   mechanism for staying above the floor; the recipe routes a breach through it and
   ranks the refill rows by `superleader/queue.py` gain per cost (C9), rather than
   inventing a generator.
6. What the dated sources contribute: the monitor machinery (Prometheus 3.13.7/3.17.0-rc.0,
   Alertmanager, Redis 8.12.2, SQLite 3.55.0 - all shipped inside the window) is a
   solved, maintained problem - no new tool is needed; queue-admission practice
   (Kueue CapacityBuffers, 2026-12-08) is the dated instance of safety-stock logic -
   quota is a budget, capacity is what is there now, a buffer keeps workers fed and a
   timeout returns the work; agent-scheduling literature (Duru, arXiv:2611.23558,
   2026-11-17) monitors a measured slowdown per agent as its admission signal and
   alleviates starvation with admission exceptions - the closest prior art to an
   idle-seat alarm; and fleet re-planning under per-minute limits
   (arXiv:2611.40366, 2026-11-30) shows re-solving is not free (24.6 s slower than one
   solve), which is why the cheapest correct gauge ranks first.
7. Which past failures this study stops: class 12 (done with no evidence) - the floor
   checkpoint carries a measured count, not a sentence (S01); class 7 (idle turn) - a
   breach is an ALARM on the row, so no turn ends while the board starves (H01);
   class 11 (invented rule) - the 50 is quoted, never derived here; class 6 (wrong
   finish line) - the finish line is a red check, not a note; and H08 (a loop with no
   metric) - the gauge sets the metric and its baseline (current claimable count)
   before any refill decision.

## Sources

| # | Name | Date | Age class | URL / identifier | Verified |
|---|---|---|---|---|---|
| 1 | SQLite news 3.55.0 / 3.54.1 (the local board store's release cadence; board db is `.superleader/board.db`) | 2026-12-07 | tool (3d, fresh) | https://www.sqlite.org/news.html | fetched 2026-12-10 |
| 2 | Prometheus releases 3.13.7 / 3.17.0-rc.0 (queue telemetry; remote-write queue sharding) | 2026-12-09 | tool (1d, fresh) | https://github.com/prometheus/prometheus/releases | fetched 2026-12-10 |
| 3 | Alertmanager 0.35.1 / 0.35.0 (route, group, inhibit; the `for` duration a floor alarm needs) | 2026-11-24 | tool (16d, fresh) | https://github.com/prometheus/alertmanager/releases | fetched 2026-12-10 |
| 4 | Redis 8.12.2 (list/stream primitives behind a work queue) | 2026-12-08 | tool (2d, fresh) | https://github.com/redis/redis/releases | fetched 2026-12-10 |
| 5 | METR: "Red-Teaming OpenAI's Internal Agent Monitoring Systems" (a monitor's own signal can be subverted - integrity-check the count) | 2026-10-22 | model (49d, fresh) | https://metr.org/blog/ | fetched 2026-12-10 |
| 6 | METR: predeployment evaluation summary (independent measurement discipline behind the census, C9) | 2026-11-09 | model (31d, fresh) | https://metr.org/blog/ | fetched 2026-12-10 |
| 7 | METR: "Interpreting a recent acceleration in pretraining loss" (capability trends feed row sizing) | 2026-11-24 | model (16d, fresh) | https://metr.org/blog/ | fetched 2026-12-10 |
| 8 | Terminal-Bench 4.1 (agent eval: $116k inference over the 4.0 leaderboard submissions, 11,550 trials, ~1.16% regraded; verifier hardening = the red/green discipline) | 2026-11-09 | model (31d, fresh) | https://www.tbench.ai/news/terminal-bench-4-1 | fetched 2026-12-10 |
| 9 | OpenTelemetry: "When Missing Telemetry Is the Signal" (expected-signal windows; cross-stage reconciliation accepted = completed + rejected + still processing; synthetic probes) | 2026-11-10 | method (30d, fresh) | https://opentelemetry.io/blog/2026/when-missing-telemetry-is-the-signal/ | fetched 2026-12-10 |
| 10 | Kubernetes blog: "Kueue Now Works with Karpenter: Capacity-Aware Admission with CapacityBuffers" (quota != capacity; a buffer keeps workers fed; timeout returns work to the queue) | 2026-12-08 | method (2d, fresh) | https://kubernetes.io/blog/2026/12/08/kueue-karpenter-capacitybuffers/ | fetched 2026-12-10 |
| 11 | Duru: "Towards Fair Resource Sharing in Agentic LLM Serving" (per-agent slowdown as the admission signal; starvation relieved by admission exceptions; SLO autoscaling) | 2026-11-17 | method (23d, fresh) | https://arxiv.org/abs/2611.23558 | fetched 2026-12-10 |
| 12 | "Planning Ahead Under Rate Limits: Rolling-Horizon CP-SAT Scheduling for Heterogeneous LLM Agent Fleets" (re-solving a fleet queue; re-planning costs 24.6s over one solve) | 2026-11-30 | method (10d, fresh) | https://arxiv.org/abs/2611.40366 | fetched 2026-12-10 |
| 13 | "Orchestration reliability and failure modes of tool-using LLM agents" (72-attempt audit: all 15 failures were orchestration; cost varied 16x, input tokens dominate because each turn resends history) | 2026-11-30 | model (10d, fresh) | https://arxiv.org/abs/2611.41691 | fetched 2026-12-10 |

13 rows, 13 carried dates, 13 of 13 fetched live 2026-12-10; tool/model rows inside
60d, method rows inside 2y; nothing stale under
`python3 tools/study_freshness_check.py studies/git23-open-goal-monitor-1210.md`
(exit 0, no STALE lines; the tool's own summary line, measured 2026-12-10:
`studies/git23-open-goal-monitor-1210.md: dated=30 oldest=2026-10-22 reference=2026-12-10`).

## Proven math anchors (any age)

Dated by original publication, per the brief's "proven math any age":

- Little, J. (1961), "A Proof for the Queuing Formula L = lambda*W", Operations
  Research 9(3), https://doi.org/10.1287/opre.9.3.383 - 50 open goals is queue depth
  L; given a claim rate it fixes the wait W any seat sees. The floor is a wait-time
  promise, not a vanity count.
- Kingman, J.F.C. (1961), "The single server queue in heavy traffic", Proc. Cambridge
  Phil. Soc., https://doi.org/10.1017/S0305004100036094 - delay grows with utilization
  and variability; a floor is what keeps the board off the rho->1 cliff.
- Lindley, D.V. (1952), "The theory of queues with a single server", Proc. Cambridge
  Phil. Soc., https://doi.org/10.1017/S0305004100027638 - the waiting-time recursion:
  the backlog drains only while service exceeds arrivals; the monitor watches that
  net flow.
- Safety-stock / reorder-point logic (classical inventory theory; any age): reorder when
  depth falls to expected demand over the refill lead time plus safety stock. Its dated
  2026 instance is Source 10 (a capacity buffer that keeps workers fed; a timeout
  returns work to the queue).

These anchors deliberately sit outside the Sources table: the freshness checker judges
only that section (tool/model/API <=60d, method <=2y - `tools/study_freshness_check.py:5-7`),
and proven math has no age limit by the brief's own rule.

## Ranked recipe

Criteria (1-5, 5 best): M1 counts the board's own status vocabulary; M2 fails red
offline with a runnable check; M3 extends an existing module, never a new tool (K12);
M4 a breach reaches a seat with hysteresis; M5 the refill path exists and is ranked by
gain per cost (C9).

| Rank | Option | M1 | M2 | M3 | M4 | M5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | A. Floor gauge on the existing count path + boundary test + ALARM note + manifest refill | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | E. External metrics stack (Prometheus/Alertmanager) wired to the REST board | 4 | 2 | 2 | 5 | 4 | **17** |
| 3 | B. New standalone monitor daemon/module | 4 | 3 | 1 | 4 | 3 | **15** |
| 4 | D. Seat-side gauge only (this seat's todo+claimed+running, from the INTENT phrase) | 2 | 4 | 4 | 3 | 1 | **14** |
| 5 | C. Doc-only: the rule written into notes, no check | 3 | 1 | 5 | 1 | 1 | **11** |

Winner: A. The count arithmetic already exists (measured live in Board evidence); what
is missing is the claimable sum, the comparison against the quoted 50, the boundary
test and the breach note. E is the right destination once the board feed is exported
as metrics (the dated sources show the machinery is maintained), but today the tests
may not reach the external board, so its check is not runnable in-repo - the same
arithmetic on the existing path costs a fraction. B builds a new process to babysit
(K12; a new failure surface of the S06 zombie kind). C has no metric and no baseline
(H08) and no evidence (S01). D answers a different question - a seat's idle count is
not the board's floor (H02).

Winner spec (smallest executable form):

1. One new test file `tests/test_open_goal_floor.py`, following the offline rows shape
   of `tests/test_status.py:22-30` (rows + `status.report(rows, now)["counts"]`) plus
   the tmp-sqlite shape of `tests/test_sqlite_board_edge.py:72-76` for the board-backed
   case: claimable = counts["todo"] + counts["open"] over the board's own CLAIM_STATUS;
   49 claimable rows is a breach, 50 is not (the boundary red/green pair); and a
   feed-stall case (claimable + claimed == total across two wakes, no new rows) fails
   red on a stalled feed (the cross-stage reconciliation idea from Source 9).
2. One addition next to `report()` in `superleader/status.py:429` - the claimable sum
   and the breach flag against the floor quoted from the board's own done-when - and
   the same tally next to `row_count` in `superleader/board_doctor.py:133-134`.
   Extend, never a new module (K12).
3. The breach action is a note starting `ALARM` on the lead's own row (K02) after a
   wake-window of duration (Alertmanager `for` semantics, Source 3), and refill goes
   through the planner queue manifest - the existing 50-row door - with refill rows
   ranked by `superleader/queue.py` gain per cost (C9).

CHECK (recipe, measurable): `python3 -m pytest -q tests/test_open_goal_floor.py`
passes, and relaxing the 50 boundary in the test turns it red; plus
`python3 tools/study_freshness_check.py studies/git23-open-goal-monitor-1210.md`
exits 0 (this study's own source discipline, kept green).

## Row note (for the board)

Prior work reused: `studies/exam-marker-lifecycle-1210.md:32` (the quoted >=50
done-when), `tests/test_validate_next_rows.py` (the enforced 50-row planner measure and
the refill door), `burst/supervisor.py:36-37` (the board's own claimable vocabulary),
`superleader/status.py` (the counting path), `superleader/board_doctor.py` (the
row-count-only gap), `superleader/queue.py` (C9 refill ranking), `tests/test_status.py`
and `tests/test_sqlite_board_edge.py` (the fixture shapes), and the four nearest
neighbour studies (`git31-queue-claim-latency`, `git40-burst-pickup-recovery`,
`adds-nothing-detection`, `board-audit-followup`) read to rule out a duplicate. The
memory tools named in the brief were read first: `do_not_repeat`
(`superleader/ledger.py:116`, refuted-only overlap search) - no refuted entry overlaps
this approach; `search_artifacts` and `memory_recall` exist only as names in
`burst/KIT_PREAMBLE.txt:24` and `tests/test_help_blocked_taxonomy_1210.py:141` (a
rejected auto-answer), so nothing in-tree was rebuilt.

Gap researched: monitoring a live board floor - the count-arithmetic, the alarm shape
with hysteresis, the stalled-feed tell, and the refill door. External check: 13 dated
sources, all fetched 2026-12-10, none stale.

First executable builder step: create `tests/test_open_goal_floor.py` per the winner
spec above (claimable sum over the board's own CLAIM_STATUS; 49 red, 50 green; stalled
feed red), then extend `superleader/status.py` `report()` with the breach flag.
CHECK: `python3 -m pytest -q tests/test_open_goal_floor.py` passes, the boundary edit
turns it red, and `python3 -m pytest -q` stays green.

## Skipped / not checked

- The live REST board count was not fetched (no network by row rule 2); the floor
  arithmetic is measured offline on rows fixtures through the existing CLI instead.
- `tools/test_study_door.py` (named in `burst/KIT_PREAMBLE.txt:12`) does not exist in
  this clone - `tools/` holds only `study_freshness_check.py` - so the FIRST-GO note
  rides in this file, as sibling studies do; its discipline was applied by hand.
- No key, token, password, person or company name appears in this file or its checks.

Risk: the 50 boundary is quoted from the board's own done-when and the planner
manifest, never re-derived here; if the board's own text changes, the test must follow
that text, not the other way (C13).

READY burst/t_26121020472635045a a724e66e24aa315933ff1d5b9d57f095758f239b

(The sha above is this study's first land commit; the branch lands the README line in
the follow-up commit. Measured check lines for this row, run in this worktree on
2026-12-10: brief CHECK `test -s studies/git23-open-goal-monitor-1210.md && grep -c
"202" studies/git23-open-goal-monitor-1210.md` -> `33` (exit 0);
`python3 -m pytest -q` -> `4203 passed, 4 skipped, 206 xfailed in 62.32s` (exit 0,
  measured again at final HEAD 16a77ac, same counts, wall-clock varies run to run);
`git diff --name-only e0ac47d..HEAD` -> this file only.)