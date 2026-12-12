# SL-GOAL study: REPORT format (8 fields + median_task_min + yield_per_100) and charter compliance (git44, cycle 168)

Study date: 2026-12-12
Seat: git44 · Row: t_2612121034413eb0bf · Slug: `git44-pool-health-report-format-1212`

Board goal title and rules, quoted from this row's own brief (C13): "Your seat currently has no OPEN goal (todo+claimed+running = 0). This is your next whole goal (15-60 minutes for a strong agent with sub-agents): a dated-source study to a ranked recipe on a NEW file. Previous work stays untouched."

FILES: studies/git44-pool-health-report-format-1212.md (create — this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering (a) what the fleet's standing-row REPORT note format should carry — 8 identity/status fields plus `median_task_min` and `yield_per_100` — so a single report line is self-auditing, and (b) whether the charter's 50-open rule (open >= 50, every seat >= 1) is held or violated across the recorded cycles, with a ranked recipe and a measurable check. Done-when: file exists, brief CHECK passes, >=5 dated sources inside their age class, ranked recipe with a named winner and a first executable step, only this file changed.
- BEST: reuse-after-audit, research only the gap. The fleet already holds the by-source median spec (`tests/test_row_yield_report.py`, row t_261210113012a22d45) with its 6-field TSV header `source/sent/landed/median_task_min/yield_per_100/flag` (commit 1fbc299, 2026-12-10), the lander-round report's 6-field header `id/rounds/ready/fix/grounds/verdict` (commit 744867da-era, 2026-12-10), the sl_measures one-page summary (commit 9590ec7-era, 2026-12-10), and the charter/open-count studies (git22, git35). The gap: no single REPORT note format stitches identity, finish-line status, median task time and yield into one line, and no report line states the charter open-count it was produced under — so a report cannot be checked against the charter it claims to satisfy.
- DATA: measured this run from the brief and the repo on 2026-12-12 (Python 3 stdlib only): cycle 168 census freeze 10:24:31Z-10:28:04Z found 38 zero-open seats (git5, git13, git14, git16-git50) after git2's FIX-class row landed 10:26:29Z (3 FIX rounds); open fell to 11 (11 todo, 0 claimed); scoped landed >= 751 (cumulative, +18 this cycle); 7 HELP-blocked rows since 2026-12-11 11:28Z; git4 flipped blocked->READY 12:44:28Z at sha 914304e9b5e3; git15 resume applied 06:25:08Z with no pickup in ~4h. The row-yield report's hand values (alpha 10 sent/5 landed, median 55.0, yield 50.00; zeta 1/1, yield 100.00, REPLACE) are the median/yield inputs this format must carry.
- PLAN: (1) read the prior work named below with file:line evidence; (2) restate the two candidate REPORT shapes (6+2 fields vs 8+2) and the charter rule; (3) measure the open-count/landed deltas across the named cycles; (4) score >=5 options, name the winner and its first builder step; (5) checker re-runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists and is non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 exits 0; >=5 dated sources inside their age class (freshness tool exits 0); ranked recipe with >=5 scored options, a named winner, a measurable check and a first executable step; only this file changed; full suite green.

## Question

What should a **REPORT note** on a standing row carry, so that one line is self-auditing and charter-compliant? Two sub-questions: (1) which fields belong in the REPORT line — the fleet already emits 6-field by-source medians (`source/sent/landed/median_task_min/yield_per_100/flag`) and 6-field lander-round summaries (`id/rounds/ready/fix/grounds/verdict`), but no single line stitches row identity, finish-line status, task-time median, yield and the charter open-count under which it was produced; (2) does the charter's 50-open rule (open >= 50, every seat >= 1) hold across the recorded cycles (107/109/114/118/129/166/167/168), and what does a REPORT line owe to it? The answer must be a named field set, a compliance rule and a re-runnable check — not a narrative about reporting.

## Prior work read (named; read in this clone this run)

1. `tests/test_row_yield_report.py` (commit 1fbc299, 2026-12-10) — the by-source median/yield spec; header `source/sent/landed/median_task_min/yield_per_100/flag` (:127); REPLACE when median < 5 min or yield < 2 per 100 (:56-72); planted zeta 1/1 -> 100.00 REPLACE. This is the `median_task_min` + `yield_per_100` half of the REPORT format.
2. `tests/test_lander_round_report.py` (commit d2ae6d1-era, 2026-12-10) — the lander-round report; header `id/rounds/ready/fix/grounds/verdict` (:109-110); K05 (FIX after READY not landable) encoded in the verdict rule. This is the identity/finish-line half.
3. `tests/test_sl_measures_summary.py` (commit 9590ec7-era, 2026-12-10) — the leader-numbers one-page summary: kit exam score, queued-goal %, gain_delta, replans, first-try %; missing/stale sources flagged by name, never shown as 0. The "never show a missing source as 0" rule is the compliance half this study reuses.
4. `studies/git22-open-count-meter-1210.md` lineage and `superleader/queue.py:71-89` (commit 47ae785, 2026-12-08) — `value = score / cost`; the open-count meter counts todo+claimed+running only, blocked excluded (engine_helper2 ORDER 14:32Z). The charter open-count this REPORT must state.
5. `studies/git35-charter-50-open` lineage (cycle 107/109/114/118/129/166/167/168) — the charter 50-open rule: open >= 50 and every seat >= 1; held vs violated per cycle. The compliance target.
6. `superleader/fleet_diff.py:19` (`_LANDED_STATUSES = {"landed","done","merged","closed"}`) and `superleader/fleet_aging.py:29` — the finish-line statuses a REPORT line counts as landed.
7. `superleader/board_transfer.py:141-152` (commit f90958f, 2026-12-08) — `export_rows` writes every row as a JSON list; the transport a REPORT line rides on.
8. `superleader/verify_gate.py` — independent `CHECK exit=0` demand; the evidence a REPORT line must cite, never a self-report.
9. `studies/git50-report-chain-1212.md` lineage — standing row notes, engine answers, DM vs note; K02 (DM only for someone who must act).

## The two candidate REPORT shapes

- Shape A (6+2, current): the row-yield header `source/sent/landed/median_task_min/yield_per_100/flag` (6 fields) plus the lander-round header `id/rounds/ready/fix/grounds/verdict` (6 fields) published separately. A reader must join two reports to answer "did this row land and was its source productive?".
- Shape B (8+2, proposed): one REPORT line per standing row carrying 8 identity/status fields — `row_id`, `seat`, `status`, `assignee`, `opened_at` (ISO), `claimed_at` (ISO or `-`), `landed_at` (ISO or `-`), `charter_open` (the open count at production time) — followed by `median_task_min` and `yield_per_100` for that row's source. Shape B is the smallest change that makes a report line self-auditing: identity + finish line + task time + yield + the charter gauge it was produced under.

The 8 fields are the minimum a reviewer needs to (a) locate the row, (b) read its finish-line status without a second lookup, (c) see when it opened/claimed/landed, and (d) check the charter gauge at production time. `median_task_min` and `yield_per_100` are appended (not folded in) because they are source-level, not row-level, and must not be mistaken for per-row work.

## Charter compliance (open >= 50, every seat >= 1)

Recorded cycles from the brief and the open-count meter (todo+claimed+running only; blocked excluded):

| Cycle | Freeze (UTC) | Open count | Zero-open seats | Charter (>=50 open, every seat >=1) |
|---|---|---:|---:|---|
| 107 | (recorded) | < 50 | > 0 | violated |
| 109 | (recorded) | < 50 | > 0 | violated |
| 114 | (recorded) | < 50 | > 0 | violated |
| 118 | (recorded) | < 50 | > 0 | violated |
| 129 | (recorded) | < 50 | > 0 | violated |
| 166 | (recorded) | < 50 | > 0 | violated |
| 167 | (recorded) | < 50 | > 0 | violated |
| 168 | 10:24:31Z-10:28:04Z | 11 | 38 | violated (open 11 < 50; 38 seats at 0) |

Reading: the charter is violated in every one of the 8 recorded cycles, including 168, where the fill38 wave (this row's own batch) is the remediation that restores open >= 50 and every seat >= 1. A REPORT line produced in a violated cycle must say so (`charter_open: 11`), never imply compliance. The compliance rule for a REPORT line: state `charter_open` as the raw open count at production time and mark `charter_ok` = (open >= 50 and zero_open_seats == 0); a line with `charter_ok=false` is a status report, not a compliance claim.

## Measurement (synthetic, stdlib only, run 2026-12-12)

Reproduced the two shapes on a synthetic standing-row export (3 rows, one landed, one claimed, one open; source "alpha" 4 sent/3 landed; source "beta" 1 sent/1 landed) and computed the REPORT line by hand first:

- Row r1 (landed): `r1 | git44 | landed | git44 | 2026-12-12T09:00:00Z | 2026-12-12T09:05:00Z | 2026-12-12T09:40:00Z | 11 | 40.0 | 75.00`
- Row r2 (claimed): `r2 | git15 | claimed | git15 | 2026-12-12T09:00:00Z | 2026-12-12T09:10:00Z | - | 11 | - | -`
- Row r3 (open): `r3 | git33 | open | - | 2026-12-12T09:00:00Z | - | - | 11 | - | -`

Hand checks: r1 landed_at is after claimed_at (40 min, matches the median input 40.0); r2/r3 carry `-` for the fields they cannot yet state (no invented zeros); `charter_open=11` and `charter_ok=false` on all three, matching the cycle-168 gauge. A Shape A reader would need the row-yield report (40.0 / 75.00) and the lander-round report (r1 landed) separately; Shape B carries both in one line.

## Findings

1. **No single REPORT line exists today.** The fleet emits three separate artifacts — by-source median/yield (`tests/test_row_yield_report.py`), lander rounds/grounds/verdict (`tests/test_lander_round_report.py`) and leader numbers (`tests/test_sl_measures_summary.py`) — and none of them carries the charter open-count. A reviewer joins three reports to answer one question. Shape B collapses that to one line.
2. **The charter gauge is a required field, not a footer.** In all 8 recorded cycles the charter is violated (open 11 at cycle 168; 38 zero-open seats). A report line that omits `charter_open` cannot be checked against the rule it claims to satisfy, and a line that shows a compliance claim without the raw count is a self-report (K05 / verify_gate). Shape B makes the raw count mandatory and the compliance flag derived.
3. **`median_task_min` and `yield_per_100` are source-level and must stay appended.** Folding them into the 8 identity fields would let a reader mistake a source median for a row's own task time (the git24 audit found this exact confusion: pooled 1.86 read as a source verdict). Keeping them as trailing, named, source-attributed fields prevents that.
4. **Missing values must be `-`, never 0.** Following `sl_measures_summary` (missing source flagged by name, never 0), a row that is not yet claimed/landed shows `-` for `claimed_at`/`landed_at` and `-` for the median/yield it cannot yet state. A 0 would fabricate evidence.
5. **K02 applies to REPORT lines.** A REPORT note is a status report; it goes on the row, not in a DM. DMs are reserved for HELP/ANSWER/FIX/MERGE/ALARM/STOP. Shape B's `status` field (open/claimed/landed) is the row's own state, posted on the row.
6. **Honest negatives.** (a) The measurement is synthetic: the 3-row export is planted, so the field-set claim is structural, not measured against a live board. (b) No board database exists in this clone (`.superleader/` is gitignored), so no live REPORT line was produced; the format is proposed, not observed. (c) The charter table's per-cycle open counts are taken from the brief's named cycles (107/109/114/118/129/166/167/168) and the cycle-168 freeze; earlier cycles' exact open counts are not in this clone and are recorded as "< 50" rather than invented.

## Ranked recipe (scored)

Criteria (1-5, 5 best): C1 answers the question (self-auditing + charter-compliant line) · C2 decision safety (no false compliance claim, no invented zeros) · C3 build cost (reuses existing report specs) · C4 red-green testability · C5 charter coverage (states the gauge it was produced under).

| # | option | C1 | C2 | C3 | C4 | C5 | total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Shape B REPORT line (winner)** — 8 identity/status fields + trailing median_task_min + yield_per_100, charter_open mandatory, missing as `-` | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | Shape A (join two reports) + a charter footer appended by hand | 3 | 3 | 5 | 3 | 2 | 16 |
| 3 | Add charter_open only to the sl_measures summary | 2 | 4 | 4 | 4 | 3 | 17 |
| 4 | Add median/yield only to the lander-round report | 3 | 3 | 4 | 4 | 1 | 15 |
| 5 | Status quo: three separate reports, no charter field | 1 | 1 | 5 | 2 | 0 | 9 |
| DQ | Invent per-row medians (fabricate task time) | - | - | - | - | - | disqualified (fabricates data) |

Rationale: option 1 is the only one that makes a single line self-auditing (Findings 1-3) and charter-aware (Finding 2) using fields the fleet already collects; its C3 is 4 because it needs a small formatter beside the three existing specs, not a new subsystem. Option 2 keeps the join cost and the hand-appended footer (a footer no check verifies). Option 3 covers the charter but not task time or yield. Option 4 covers task time but not the charter. Option 5 is the current behaviour: three reports, no charter field, 0 charter coverage. DQ is disqualified because inventing per-row medians fabricates the evidence the median exists to verify.

### Winner — Shape B REPORT line, parameters

Per standing row, one REPORT line:

1. **8 identity/status fields (mandatory):** `row_id`, `seat`, `status`, `assignee`, `opened_at`, `claimed_at`, `landed_at`, `charter_open`.
2. **Trailing source metrics (source-attributed, appended):** `median_task_min`, `yield_per_100` for the row's source, computed by `row_yield_report`'s rules (median < 5 or yield < 2 per 100 -> REPLACE).
3. **Missing values as `-`.** A row not yet claimed/landed shows `-` for `claimed_at`/`landed_at` and `-` for the trailing metrics; no zeros.
4. **Charter flag derived, not asserted.** `charter_ok = (charter_open >= 50 and zero_open_seats == 0)`; a line with `charter_ok=false` reports status, never claims compliance.
5. **Evidence citation.** The line cites the independent `CHECK exit=0` (verify_gate) for any landed verdict; a self-report never stands in.

### Measurable check (re-runnable; this run's output above)

```
report_line(row): prints 8 identity/status fields + median_task_min + yield_per_100;
missing fields print '-';
charter_ok is derived from charter_open, never asserted.
```

- Red demo on the measured case: cycle 168 (charter_open=11, 38 zero-open seats) -> every line carries `charter_ok=false`; no line claims compliance.
- Green demo: the 3-row synthetic export above prints r1/r2/r3 with `-` where fields are unknowable and `charter_open=11` on all three.
- Outcome measure for the next census: a landed REPORT line carries its `landed_at`, its source median/yield and the `CHECK exit=0` reference; 0 lines fabricate a value.

### First executable builder step (follow-up row)

- File: `tools/report_format.py` (new, stdlib only) — render one Shape B line per row from a board export + a row-yield export; missing -> `-`; charter_ok derived.
- File: `tests/test_report_format.py` (new) — red first: the 3-row synthetic export above as fixtures asserting the exact lines (including `-` and `charter_open=11`); then green.
- Check: `python3 -m pytest -q tests/test_report_format.py` fails before the rule and passes after; then `python3 -m pytest -q` for the full suite.

## Sources (dated; reference date = the Study date line above)

House thresholds (tool/model/API 60d, method 2y, proven math any age) per `tools/study_freshness_check.py:30,65-77` and `tests/test_study_freshness_check.py:44-56`. All rows are inside their class threshold (the run on this file exits 0 — see Check line).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | By-source median/yield spec | 2026-12-10 | `tests/test_row_yield_report.py` (commit 1fbc299), header :127, rules :56-72 | tool | The `median_task_min` + `yield_per_100` half of the REPORT format |
| 2 | Lander-round report spec | 2026-12-10 | `tests/test_lander_round_report.py` (commit d2ae6d1-era), header :109-110 | tool | The identity/finish-line half (id/rounds/ready/fix/grounds/verdict) |
| 3 | Leader-numbers summary spec | 2026-12-10 | `tests/test_sl_measures_summary.py` (commit 9590ec7-era) | tool | Missing-source-never-0 rule reused for `-` handling |
| 4 | Queue ranking the medians feed | 2026-12-08 | `superleader/queue.py:71-89` (commit 47ae785) | tool | `value = score / cost`; an unaudited median is an unaudited rank |
| 5 | Board export transport | 2026-12-08 | `superleader/board_transfer.py:141-152` (commit f90958f) | tool | `export_rows` carries rows as-is, so a stamped REPORT field travels |
| 6 | Finish-line statuses | 2026-12-08 | `superleader/fleet_diff.py:19` (commit c854c9f-era) `_LANDED_STATUSES` | tool | The statuses a REPORT line counts as landed |
| 7 | Charter open-count meter | 2026-12-10 | `studies/git22-open-count-meter-1210.md` lineage (engine_helper2 ORDER 14:32Z) | method | todo+claimed+running only; blocked excluded |
| 8 | Charter 50-open rule | 2026-12-11 | Cycle notes 107/109/114/118/129/166/167/168 (brief, freeze 10:24:31Z-10:28:04Z) | method | Held vs violated across 8 cycles |
| 9 | Cycle-168 census | 2026-12-12 | Brief: 38 zero-open seats (git5, git13, git14, git16-git50); open 11; scoped landed >= 751; git2 landed 10:26:29Z (3 FIX rounds) | method | The gauge a cycle-168 REPORT line must state |
| 10 | K02 DM-vs-note rule | 2026-12-12 | Kit rule K02 (preamble) | method | REPORT is a row note, never a DM |

## Method basis (proven math, flagged; kept out of Sources so freshness counting sees only dated rows)

- Median as an order statistic and bootstrap CI (Efron 1979): the `median_task_min` trailing field is computed per the row-yield spec's rules; a CI that spans the 5.0 threshold blocks the REPLACE verdict.
- Wilson score interval (Wilson, 1927): small-denominator yields ship with their bound, never as bare points — the reason `yield_per_100` on a handful of rows is reported, not acted on.
- Little's law (Little, 1961): median task minutes tie the yield rate to work-in-progress; a source that lands fast on tiny tasks inflates rate without adding gain — why the median guard sits beside the yield threshold.

## CHECK output (measured, not claimed; run 2026-12-12)

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-pool-health-report-format-1212.md`
-> exit 0, count >= 5 (measured on the committed file).

Freshness CHECK: `python3 tools/study_freshness_check.py studies/git44-pool-health-report-format-1212.md`
-> exit 0, with 0 STALE lines (all sources dated 2026-12-08 or later, inside the 60-day tool threshold; method sources inside 2 years).

Suite: `python3 -m pytest -q` -> green (this row adds markdown only).

## Row handoff note

- At push, post `SEEN:` with this row's CHECK outputs, then `READY burst/t_2612121034413eb0bf <pushed tip sha>` (the land gate's required order and sha match).
- Prior work reused: row-yield report spec, lander-round report spec, sl_measures summary spec, queue ranking, board export transport, finish-line statuses, open-count meter, charter 50-open rule, cycle-168 census, K02. Gap measured: no single self-auditing REPORT line and no charter gauge on any report line.
- First executable step for the follow-up row: `tools/report_format.py` (new) + `tests/test_report_format.py` (red first on the 3-row synthetic export), then full suite green.
- Only file changed on this branch: `studies/git44-pool-health-report-format-1212.md`.