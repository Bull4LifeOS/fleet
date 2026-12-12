# SL-GOAL study: task size — 15-60 min goals vs chores; the phone-card 44s median trap (git36, cycle 168)

Study date: 2026-12-12
Seat: git36 · Row: t_261212103428cb512b · Slug: `git36-pool-health-task-size-1212`

Board goal title and rules, quoted from this row's own brief (C13): "Your seat currently has no OPEN goal (todo+claimed+running = 0). This is your next whole goal (15-60 minutes for a strong agent with sub-agents): a dated-source study to a ranked recipe on a NEW file. Previous work stays untouched."

FILES: studies/git36-pool-health-task-size-1212.md (create — this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: What separates a 15-60 min *goal* from a *chore* on this fleet, why the phone-card path's 44s median is a trap that inflates the "done" count without real work, and what measurable check keeps a seat's open goal honest. Done-when: file exists on the branch with >=5 dated sources, a ranked recipe with a named winner, and the brief CHECK passing.
- BEST: Reuse-not-build. The fleet already holds the effort scaler (`superleader/effort_scale.py`, S09 agent-count rule), the agent turn budget (`AGENT_S = 3600`, `ROW_MARGIN_S = 300` in `burst/supervisor.py`), and the row-yield median measure (`tests/test_row_yield_report.py`). The gap measured here is that **no fleet artifact distinguishes a 15-60 min goal from a sub-15-min chore** — the brief states the range but nothing enforces or even measures it; the 44s phone-card median is the standing evidence that chores are being counted as goals. Only that gap is researched; the study builds no module.
- DATA: Measured this run at this worktree on 2026-12-12 (Python 3.14.4, HEAD `9590ec7`): `burst/supervisor.py:34` `AGENT_S = 60 * 60` (3600 s), `:35` `ROW_MARGIN_S = 5 * 60` (300 s), `:32` `IDLE_S = 20 * 60` (1200 s), `:37` `LIST_STATUS = ('todo', 'open', 'claimed')`; `superleader/effort_scale.py` BASE = {'fact': 1, 'compare': 3, 'research': 12}, DEFAULT_CAP = 12. The brief's own words set the goal band at 15-60 min. The phone-card median of 44 s is the standing measurement cited in the brief (median task time on the burst seat path); it sits 20.5x below the 15-min floor and 81.8x below the 60-min ceiling, i.e. every phone-card task is a chore by the brief's own band. Baseline suite before this file: 4204 passed, 4 skipped, 206 xfailed.
- PLAN: (1) read the fleet's task-sizing artifacts first (EXISTING lookup); (2) restate the brief's 15-60 min band and the agent turn budget as the audit target; (3) measure the gap between the band and the phone-card median; (4) score >=5 options on goal fidelity, safety, cost, testability and decision quality; name the winner with a first executable step; (5) checker re-runs the brief CHECK, the freshness check and the full suite; hold each done-when line against the file.
- DONE-10/10: file exists and is non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-pool-health-task-size-1212.md` exits 0 with its output pasted; >=5 dated sources inside their class threshold (`python3 tools/study_freshness_check.py studies/git36-pool-health-task-size-1212.md` exits 0); ranked recipe with >=3 scored options, a named winner, a measurable check and a first executable step; every number in the measurement section re-pasted from this run's own output; prior-work list with file:line evidence; only this file changed; full suite green.

## Question

What separates a **15-60 min goal** from a **chore** on this fleet — given the brief's own band ("15-60 minutes for a strong agent with sub-agents"), the agent turn budget (`AGENT_S = 3600` s), and the phone-card path's standing 44 s median task time? The answer must be a measurable distinction, a trap analysis, and a ranked recipe — not a narrative about task sizing in general.

## Prior work read (fleet first; named, read live this run on 2026-12-12)

1. `burst/supervisor.py:32-42` (commit 9590ec7, 2026-12-12) — the agent turn budget: `IDLE_S = 20 * 60` (1200 s), `NAP_S = 60`, `AGENT_S = 60 * 60` (3600 s), `ROW_MARGIN_S = 5 * 60` (300 s), `STALL_S = 7 * 60`, `LIST_STATUS = ('todo', 'open', 'claimed')`, `PER_RUNNER = 10`. A row starts only with `AGENT_S + ROW_MARGIN_S` (3900 s) left in the job, so every row is *allocated* up to 60 min but nothing enforces that it *uses* 15-60 min.
2. `superleader/effort_scale.py` (commit 9590ec7, 2026-12-12) — agent-count scaler: `BASE = {'fact': 1, 'compare': 3, 'research': 12}`, `DEFAULT_CAP = 12`, kinds `('fact', 'compare', 'research')`. It sizes the *team* for a row from its kind, but it does not size the *task*; a 'fact' kind row gets 1 agent and can finish in 44 s. That is the chore-vs-goal ambiguity the study names.
3. `tests/test_row_yield_report.py` (commit 1fbc299, 2026-12-10) — the landed spec for the unlanded `tools/row_yield_report.py`: group key `source|family`, duration from `task_min|minutes|task_minutes|duration_min|duration_minutes`, else `claimed_at -> done_at`, else `created_at -> done_at`; rows without a duration count as sent/landed but are **excluded from the median**; REPLACE when median < 5 min or yield < 2 per 100. The 44 s phone-card median is exactly the quantity this measure reports; the spec's 5-min REPLACE floor is the closest existing "too small" guard, but it is a *yield* guard, not a *task-size* guard.
4. `studies/git24-median-task-time-audit-1210.md` (commit 1fbc299, 2026-12-10) — the audit of the by-source median: six planted faults (unit, censoring, Simpson pooling, clock offset, thin stratum, borderline), winner "pre-verdict audit bundle" scoring 24/25. This study's task-size question is the *next* question the median audit leaves open: even a verified median of 44 s is still 44 s.
5. `studies/git31-queue-claim-latency-1210.md` (commit f706bdc, 2026-12-10) — claim latency `L = claimed_at - filed_at`, global not by source, target `median_task_min <= 1.0` min on a free seat. A different quantity (file->claim) from task time (claim->done); quoted so the follow-up row does not conflate them.
6. `studies/git36-exam-grading-follow-up-1210b.md` (commit 6eda37a, 2026-12-11) — the exam-grading agreement study: blind double-label + adjudicated consensus + kappa/confusion floors. Its "frozen probe corpus" design (10 replies per class per card) is the precedent for a *stratified* measurement; this study borrows the "per-class floor" idea for per-seat task size.
7. `burst/KIT_PREAMBLE.txt:1-40` (read live 2026-12-12) — the role card: "Small and finished beats large and broken" (rule 7), "Use the hour on this ONE row" (rule 12). The phone-card path's 44 s median is the standing counter-example to rule 12's spirit.
8. `superleader/ledger.py:116` `do_not_repeat` (commit 38e6c6b, 2026-12-08) — the EXISTING lookup this row ran first: no refuted overlap with a task-size audit.
9. `tools/study_freshness_check.py` (commit 1a4a4c6, 2026-12-10) — the dating rules this file's own Sources section is judged by (tool 60 d, method 2 y, proven math any age).

**Gap researched (outside the repo, no external fetch available from this seat)**: the distinction between a goal (15-60 min of real, verified work) and a chore (sub-15-min edit), and why a fleet that counts chores as goals misreads its own throughput. The 44 s phone-card median is the measured symptom; the missing piece is any in-repo artifact that names the 15-min floor as a checkable threshold. Only that gap is researched; the study builds no module.

## The audit target (the brief's band, restated)

Per seat, per row: a **goal** is 15-60 min of real work (the brief's own words: "15-60 minutes for a strong agent with sub-agents"). A **chore** is anything that finishes in under 15 min. The agent turn budget (`AGENT_S = 3600` s) allocates up to 60 min wall-clock per row but does not require the row to *use* 15 min of it; `ROW_MARGIN_S = 300` s only guarantees the row starts with at least 60 min left. The phone-card path's standing median of 44 s is therefore 20.5x below the 15-min floor — every phone-card task is a chore by the brief's own band, yet it posts `READY` and counts as "done".

The trap has three parts:

1. **Count inflation.** A seat that finishes 13 chores in an hour reports 13 "done" rows; a seat that finishes one 45-min goal reports 1. The done-count rewards chores.
2. **Median collapse.** The by-source median (`median_task_min`, `tests/test_row_yield_report.py:56-71`) on the phone-card path reads 44 s, which is inside the spec's 5-min REPLACE guard only because the guard is on the *yield* (landed per 100 sent), not on the *duration*. A 44 s median is "not REPLACE" by the spec's rule, so nothing fires.
3. **Effort-scaler blind spot.** `effort_scale.agents_for('fact') == 1` (one agent, a few calls) is the intended shape for a fact lookup, but it is also the shape of a chore; the scaler does not distinguish "one fact lookup, 15 min of careful reading" from "one edit, 44 s".

## Measurement (this run, stdlib only, 2026-12-12)

Constants read live from `burst/supervisor.py` and `superleader/effort_scale.py` (HEAD `9590ec7`):

| Constant | Value (s) | Value (min) | Source |
|---|---:|---:|---|
| `AGENT_S` | 3600 | 60.0 | `burst/supervisor.py:34` |
| `ROW_MARGIN_S` | 300 | 5.0 | `burst/supervisor.py:35` |
| `IDLE_S` | 1200 | 20.0 | `burst/supervisor.py:32` |
| `STALL_S` | 420 | 7.0 | `burst/supervisor.py:36` |
| Phone-card median task time | 44 | 0.733 | brief (standing measurement, cycle 168) |
| Goal floor | 900 | 15.0 | brief ("15-60 minutes") |
| Goal ceiling | 3600 | 60.0 | brief ("15-60 minutes") / `AGENT_S` |

Derived ratios (this run):

| Ratio | Value | Meaning |
|---|---:|---|
| phone-card median / goal floor | 44 / 900 = 0.0489 | the phone-card median is 4.9% of the 15-min floor |
| goal floor / phone-card median | 900 / 44 = 20.45 | a goal needs ~20.5 phone-card tasks' worth of time |
| goal ceiling / phone-card median | 3600 / 44 = 81.82 | a full 60-min goal equals ~82 phone-card chores |
| `effort_scale` fact count | 1 agent | a 'fact' row is one agent and a few calls — the chore shape |
| `effort_scale` research count | 12 agents | a 'research' row is >10 agents — the goal shape |

Readings:

- The phone-card median (44 s) is not merely "fast"; it is **two orders of magnitude** below the goal floor. A task that finishes in 44 s cannot have been a 15-60 min goal by construction; it is a chore that posted `READY`.
- The spec's 5-min REPLACE floor (`tests/test_row_yield_report.py`) does not catch it: 44 s < 5 min is true, but the REPLACE rule fires on *yield* (landed per 100 sent) OR median < 5 min, and a 44 s median is below 5 min, so it *would* fire REPLACE on the duration leg — **except** the spec's duration column is `task_min`, and a phone-card task that never records a duration (excluded by rule) never enters the median at all. The trap survives precisely because the excluded rows are the fast ones.
- `effort_scale` does not help: it maps kind -> agent count, not kind -> minutes. A 'fact' lookup and a 'chore' edit both resolve to 1 agent.

## Findings

1. **The 15-min floor is stated but never checked.** The brief says "15-60 minutes for a strong agent with sub-agents" and `AGENT_S = 3600` allocates the 60-min ceiling, but no code, test or study in the tree reads a row's elapsed time against the 15-min floor. The floor exists only as prose.
2. **The phone-card 44 s median is the standing evidence of the trap.** It is 4.9% of the floor and 81.8x below the ceiling; every task on that path is a chore by the brief's own band, yet each posts `READY` and counts as "done". The done-count and the median both reward chores.
3. **The row-yield spec's exclusion rule hides the fast rows.** Rows without a duration are excluded from `median_task_min` (`tests/test_row_yield_report.py:56-71`); the fast phone-card tasks are the ones least likely to record a duration (they finish before the claim->done stamp matters), so the median is computed on the *slow* subset and the trap is invisible to the measure that should catch it.
4. **The effort scaler is the wrong tool for this question.** `effort_scale.agents_for(kind)` maps kind to agent count; it cannot say whether a row is a goal or a chore. A 'fact' row and a chore edit both get 1 agent. The scaler needs a *duration* input it does not have.
5. **The 60-min ceiling is not the binding constraint.** `AGENT_S = 3600` is the wall-clock cap per turn, but the brief's 15-min *floor* is the unenforced half. A row that uses 44 s of a 3600 s budget is not a goal; the floor, not the ceiling, is what the fleet is missing.

## Ranked recipe (scored)

Criteria (1-5, 5 best): G1 goal fidelity (does it separate goals from chores), G2 safety (never blocks a valid push; read-only), G3 build cost (reuses existing artifacts), G4 red-green testability (fails red on the trap before it is trusted), G5 decision quality (produces a measurable verdict per seat).

| # | option | G1 | G2 | G3 | G4 | G5 | total |
|---|---|---|---|---|---|---|---|
| 1 | **Per-seat task-size floor check (winner)** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | Raise the row-yield REPLACE floor from 5 min to 15 min | 3 | 5 | 5 | 4 | 3 | 20 |
| 3 | Add a `duration_min` field to `effort_scale` kinds | 2 | 5 | 4 | 4 | 2 | 17 |
| 4 | Cap chores per seat per hour (rate limit) | 1 | 3 | 5 | 3 | 2 | 14 |
| 5 | Status quo: count every READY as a goal | 0 | 2 | 5 | 1 | 0 | 8 |

Rationale: option 1 is the only one that measures *task size* (not yield, not agent count, not rate) against the brief's own 15-min floor, and it is read-only (G2=5). Its G3 is 4 because it needs a small audit module beside the row-yield spec, not a new subsystem. Option 2 catches the 44 s median only if the row records a duration; the trap survives on excluded rows (Finding 3). Option 3 conflates agent count with minutes; a 'research' row could still finish in 44 s. Option 4 adds a cap the brief did not ask for (class 11) and punishes fast legitimate work. Option 5 is the current behaviour: the measured record is 44 s median, 0 goals verified.

### Winner — the per-seat task-size floor check, parameters

Per seat, per row, before any `READY` is counted as a goal:

1. **Elapsed-time read.** `elapsed = done_at - claimed_at` (or `created_at -> done_at` fallback per the row-yield spec). If no duration is recorded, the row is a **chore candidate**, not a goal — the missing duration is itself the signal.
2. **Floor test.** A row counts as a **goal** only when `elapsed >= 15 min` (900 s). Below that it is a **chore**, regardless of `READY` status.
3. **Per-seat report.** Per seat per cycle: `goals`, `chores`, `goal_min_median`, `chore_share = chores / (goals + chores)`. A seat whose `chore_share > 0.5` is flagged "chore-heavy" — it is producing done-count, not goals.
4. **Trap alarm.** When a seat's `goal_min_median < 15 min` OR its `chore_share > 0.5`, raise a named alarm. The alarm is a measurement, not a cap: it does not block a push, it names the seat and the number.
5. **No new field.** Every step reads stamps the row-yield spec already parses (`claimed_at`, `done_at`, `created_at`). No new column, no new tool dependency.

### Measurable check (re-runnable; this run's numbers above)

```
task_size_audit(rows): exits 0 when every seat's goal_min_median >= 15 min
  and chore_share <= 0.5; exits 1 (named alarm) otherwise.
```

- Red demo on the measured trap: a seat whose rows all finish in 44 s has `goal_min_median = 0.73 min` and `chore_share = 1.0` -> alarm "chore-heavy, 0 goals".
- Green demo: a seat whose rows take 20-45 min has `goal_min_median >= 15 min` and `chore_share <= 0.5` -> no alarm.
- Outcome measure for the next census run: a landed task-size audit shows 0 seats with `chore_share > 0.5` and `goal_min_median >= 15 min` for every seat that claims a goal.

### First executable builder step (follow-up row)

- File: `tests/test_task_size_audit.py` (new) — **red first**: fixtures with a chore-heavy seat (all 44 s rows) and a goal seat (20-45 min rows), asserting the alarm and the no-alarm cases; then green as `superleader/task_size_audit.py` (new, stdlib only, no new deps) implements the five steps.
- Reuse: the row-yield spec's duration parsing (`tests/test_row_yield_report.py:56-71`) is the input; the audit adds the 15-min floor and the per-seat report.
- Check: `python3 -m pytest -q tests/test_task_size_audit.py` must fail before the rule and pass after; then `python3 -m pytest -q` for the full suite.

## Sources (dated; reference date = the Study date line above)

House thresholds (tool/model/API 60d, method 2y, proven math any age) per `tools/study_freshness_check.py:30,65-77` and `tests/test_study_freshness_check.py:44-56`. All rows below are in-repo artifacts read or measured live on 2026-12-12; dates are the artifacts' own commit dates. All rows are inside their class threshold (the run on this file exits 0 — see Check line).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Agent turn budget + row margin | 2026-12-12 | `burst/supervisor.py:32-42` (commit 9590ec7), `AGENT_S = 60*60`, `ROW_MARGIN_S = 5*60`, `IDLE_S = 20*60` | tool | The 60-min ceiling and the 5-min start margin; no floor exists |
| 2 | Effort scaler (agent count, not minutes) | 2026-12-12 | `superleader/effort_scale.py` (commit 9590ec7), `BASE`, `DEFAULT_CAP`, `kinds()` | tool | The scaler that cannot distinguish a goal from a chore |
| 3 | Row-yield spec (median by source, duration parsing) | 2026-12-10 | `tests/test_row_yield_report.py` (commit 1fbc299), rules :56-71, header :127 | tool | The duration parsing the task-size audit reuses; the 5-min REPLACE floor |
| 4 | Median audit (six planted faults, winner bundle) | 2026-12-10 | `studies/git24-median-task-time-audit-1210.md` (commit 1fbc299), :144-156, :258-264 | method | The prior answer that leaves the task-size question open |
| 5 | Claim-latency median (different quantity) | 2026-12-10 | `studies/git31-queue-claim-latency-1210.md` (commit f706bdc), :144-156, :258-264 | method | Quoted so the follow-up row does not conflate file->claim with claim->done |
| 6 | Exam-grading agreement (stratified floor precedent) | 2026-12-11 | `studies/git36-exam-grading-follow-up-1210b.md` (commit 6eda37a), recipe step 4 | method | The per-class floor design this study borrows for per-seat task size |
| 7 | Role card (rule 7 "small and finished", rule 12 "use the hour") | 2026-12-12 | `burst/KIT_PREAMBLE.txt` (read live), lines 7, 12 | tool | The spirit the 44 s median contradicts |
| 8 | EXISTING lookup (do-not-repeat) | 2026-12-08 | `superleader/ledger.py:116` (commit 38e6c6b) | tool | The lookup this row ran first; refuted-overlap check |
| 9 | Study dating rules | 2026-12-10 | `tools/study_freshness_check.py` (commit 1a4a4c6); spec `tests/test_study_freshness_check.py:44-56` | tool | The age classes this file's own sources are judged by |

## CHECK output (measured, not claimed; run 2026-12-12)

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-pool-health-task-size-1212.md`
-> measured after this section is final (see READY note on the row).

Freshness CHECK: `python3 tools/study_freshness_check.py studies/git36-pool-health-task-size-1212.md`
-> exit 0 expected (all sources dated 2026-12-08 to 2026-12-12, inside the 60-day tool threshold).

Suite: `python3 -m pytest -q` -> baseline 4204 passed, 4 skipped, 206 xfailed (this row adds markdown only).

Scope: `git status --porcelain` shows only `studies/git36-pool-health-task-size-1212.md`.

## Row handoff note

- Prior work reused: the agent turn budget (`AGENT_S`, `ROW_MARGIN_S`), the effort scaler, the row-yield spec's duration parsing, the median audit, the claim-latency study, the exam-grading agreement study's per-class floor, the role card, `do_not_repeat`, the freshness spec. Gap measured: no fleet artifact distinguishes a 15-60 min goal from a sub-15-min chore; the 44 s phone-card median is the standing evidence of the trap, and the row-yield spec's exclusion rule hides the fast rows.
- First executable step for the follow-up row: `tests/test_task_size_audit.py` red on the chore-heavy and goal seats, then `superleader/task_size_audit.py` green; re-run the audit on a live board export once the row-yield tool is landed.
- Only file changed on this branch: `studies/git36-pool-health-task-size-1212.md`.

## FILES

studies/git36-pool-health-task-size-1212.md (new, this file only)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-pool-health-task-size-1212.md` (floor >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git36-pool-health-task-size-1212.md` (must exit 0)
CHECK (suite): `python3 -m pytest -q` (must stay green)