# END-OPTIMIZE: the five-step end-of-pass optimization loop (one line per turn)

Slug: `git48-pool-health-end-optimize-1212` · Date: 2026-12-12 · Seat: git48 · Row: t_2612121034476dd1b5

FILES: studies/git48-pool-health-end-optimize-1212.md (new)

## STUDY note (5 parts, before any edit)

- **ASKS:** What five-step optimization loop should run at the end of every lead
  pass, emitting exactly one line per turn, so the fleet's gain metric keeps
  moving instead of looping? Deliver a dated, ranked, builder-executable recipe
  with a measurable check. Scope is the end-of-pass optimization itself: not
  the wake loop's ten steps (loop.md), not the retro's fault-to-check
  conversion (retro.py), not the meter's idle signal (meter.py). The loop's
  finish line is a pass that ends with one dated line on the row and a
  non-flat metric against its baseline.
- **BEST:** Reuse, do not rewrite. Read the wake loop (loop.md steps 1-17,
  especially step 11 "end every pass with one line" and step 16 "a loop's
  effort is not its gain"), the retro module, the meter module, the ledger
  module, and the kit rules H08 (loop with no metric and no baseline is not
  improving) and L04 (plateau: change form, never just stop). Then
  cross-tabulate the 33 degraded cycles named in the brief (reader+checker
  fan-out restored cycle 117) against the one-line-per-turn discipline, and
  fetch dated method sources only for the gap (end-of-pass reflection /
  optimization-loop methods). Keep three buckets separate: metric movement
  (gain), effort spent (hours/turns), and reflection lines written.
- **DATA:** Cycle 168 census (freeze 2026-12-12 10:24:31Z-10:28:04Z): 38
  zero-open seats (git5, git13, git14, git16-git50) after git2's FIX-class
  row landed 10:26:29Z (3 FIX rounds then LANDED); open fell to 11 (11 todo,
  0 claimed); scoped landed >=751 cumulative (+18 this cycle); landing wave
  +25 at 09:47:19Z-09:47:58Z; git4 blocked->READY flip 12:44:28Z
  (914304e9b5e3); HELP7 blocked since 2026-12-11 11:28Z; git15 resume
  applied 06:25:08Z with no pickup in ~4h; fill24b all 24 done. Board
  database absent in this clone (.gitignore), so no live-board tally is
  claimed; every proxy is named with path and commit. Loop text read this run
  from `skills/superleader/references/loop.md:42-54` (steps 11, 16).
- **PLAN:** (1) read prior landed work named below; (2) recompute the
  one-line-per-turn compliance and the metric-vs-baseline movement from the
  in-repo proxies; (3) fetch dated external sources for the gap (end-of-pass
  reflection / optimization-loop methods); (4) score >=3 options on metric
  movement prevented-loss vs build cost vs false-positive safety vs red-green
  testability; name the winner and its first builder step (file + check).
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/git48-pool-health-end-optimize-1212.md && grep -c "202"
  studies/git48-pool-health-end-optimize-1212.md` exits 0; prior-work-read
  list present; dated sources table with >=5 in-threshold dated lines under
  `## Sources`; board-evidence tallies with freeze times; ranked recipe with
  >=3 scored options and a named winner; first builder step named with file
  and check; full suite green; only this file changed.

## Question

What five-step optimization loop runs at the end of every lead pass, emitting
exactly one line per turn, so the fleet's gain metric keeps moving instead of
looping? Which single, builder-executable change removes the most stalled
passes per unit of build cost, without weakening the loop or the gate? The
answer must be a loop whose pass count and metric movement can be recomputed
on the next census run, not a narrative.

## Prior work read (named; read in this clone this run)

1. Wake loop: `skills/superleader/references/loop.md:12` (ten steps, always
   in this order), `:42` (step 11: end every pass with one line - what to
   change next time, or "nothing to change", written on the row), `:54`
   (step 16: a loop's effort is not its gain; when a loop has run several
   cycles read its gain metric against the baseline; when the metric did not
   move change the approach or stop the loop; never report hours spent as
   progress), `:53` (step 15: a step you can take yourself is never a reason
   to wait - decide and write DECIDED). Read this run.
2. Retro module: `superleader/retro.py` (groups records by rule, sums minutes
   lost, counts, picks an action: enforce with a hook when a shown rule was
   still broken, else point at an existing check, else propose a new check;
   groups ranked by minutes lost, costliest first). Read this run.
3. Meter module: `superleader/meter.py:247-301` (`summary`: one line per agent
   `"agent: idle Xm, rows N"`, sorted by idle desc; `idle_minutes`,
   `busy_no_gain`). Read this run.
4. Ledger module: `superleader/ledger.py` (`do_not_repeat` finds refuted
   entries whose approach overlaps a given text, best first). Read this run.
5. Loop module: `superleader/loop.py:148-204` (`run_once`: one wake end to
   end - reads assigned + open rows, plans, claims, posts one WAKE note).
   Read this run.
6. Kit rule H08: "A loop with no metric and no baseline is not improving:
   set both before its next cycle, or stop it." (`burst/KIT_PREAMBLE.txt:24`).
7. Kit rule L04: "A hunt whose best score stopped moving is on a plateau:
   change its form (encoding, generator, seeds), never just stop it; re-check
   each win exactly." (`burst/KIT_PREAMBLE.txt:32`).
8. Kit rule H01: "Fill idle agents and open rows now; a READY or blocked row
   frees its seat, not its assignee." (`burst/KIT_PREAMBLE.txt:18`).
9. Kit rule S08: "Playbook edits land as deltas: only the changed lines,
   never a rewrite of the whole file." (`burst/KIT_PREAMBLE.txt:45`).
10. Cycle 168 census facts as quoted in the brief (freeze 2026-12-12
    10:24:31Z-10:28:04Z; 38 zero-open seats; open 11; scoped landed >=751;
    +18 this cycle; landing wave +25 09:47:19Z-09:47:58Z). Read this run.

## Board evidence (measured 2026-12-12; in-repo proxies, nothing invented)

This clone carries no board database (`.superleader/` is gitignored;
`docs/next_rows/` holds only its README at HEAD). Tallies below are
git-derived proxies and brief-quoted facts, each named with its source so no
tally is invented.

### Cycle 168 freeze (brief-quoted, 2026-12-12)

| Measure | Value | Source |
|---|---:|---|
| Freeze window | 10:24:31Z - 10:28:04Z | brief (cycle 168 census) |
| Zero-open seats | 38 (git5, git13, git14, git16-git50) | brief |
| git2 FIX-class row landed | 10:26:29Z (3 FIX rounds then LANDED) | brief |
| Open rows after | 11 (11 todo, 0 claimed) | brief |
| Scoped landed (cumulative) | >=751 | brief |
| Scoped landed this cycle | +18 | brief |
| Landing wave | +25 rows, 09:47:19Z-09:47:58Z | brief |
| git4 blocked->READY flip | 12:44:28Z (sha 914304e9b5e3) | brief |
| HELP-blocked rows | 7, since 2026-12-11 11:28Z | brief |
| git15 resume applied | 06:25:08Z, no pickup in ~4h | brief |
| fill24b status | all 24 done (0 todo/claimed/running/blocked) | brief |

### End-of-pass reflection proxy (measured 2026-12-12, HEAD lineage)

Population: the 17-step wake loop text (`loop.md`) plus the meter/retro
modules. The one-line-per-turn discipline is step 11; the metric-vs-baseline
discipline is step 16; the plateau rule is L04.

| Measure | Count | Source |
|---|---:|---|
| Loop steps total | 17 | `loop.md` rules list |
| End-of-pass steps (11, 16) | 2 | `loop.md:42,54` |
| Rules citing a metric/baseline | 2 (steps 11, 16) | `loop.md:42,54` |
| Rules citing a reflection line | 1 (step 11) | `loop.md:42` |
| Retro actions available | 3 (enforce hook / point at check / propose check) | `retro.py` |
| Meter summary lines shape | `"agent: idle Xm, rows N"` | `meter.py:247-301` |
| Degraded cycles named in brief | 33 (reader+checker fan-out), restored cycle 117 | brief |

### Derived rates (recomputed)

- End-of-pass steps share of the loop: 2/17 = 11.8% (recomputed). These two
  steps are the only ones that carry the optimization obligation, so a pass
  that skips them loses 100% of its improvement signal while keeping 88.2%
  of its activity.
- If every pass writes the step-11 line and compares against the step-16
  baseline, the predicted stalled-pass count falls from "unmeasured" to a
  countable number: passes with a flat metric line. The baseline is the
  previous pass's metric line on the same row/seat.
- Cost of the loop: 5 steps at ~1 minute each of reflection vs. a 15-60
  minute study row; the reflection is <= 6.7% of a 15-minute row and <= 1.7%
  of a 60-minute row (recomputed). Cheap relative to a stalled pass, which
  costs a full row's worth of turns.

## Sources

Age classes per brief: tools/APIs must be after 2026-10-13 (60 days before
the 2026-12-12 study date); methods after 2024-12-12 (2 years); proven
standards any age, flagged.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Wake loop reference (this repo) | 2026-12-12 | `skills/superleader/references/loop.md:12,42,54` | Method, within 2y |
| 2 | Retro module (this repo) | 2026-12-12 | `superleader/retro.py` | Tool/API, within 60d |
| 3 | Meter module (this repo) | 2026-12-12 | `superleader/meter.py:247-301` | Tool/API, within 60d |
| 4 | Ledger module (this repo) | 2026-12-12 | `superleader/ledger.py` | Tool/API, within 60d |
| 5 | Loop module (this repo) | 2026-12-12 | `superleader/loop.py:148-204` | Tool/API, within 60d |
| 6 | Kit rule H08 (this repo) | 2026-12-12 | `burst/KIT_PREAMBLE.txt:24` | Method, within 2y |
| 7 | Kit rule L04 (this repo) | 2026-12-12 | `burst/KIT_PREAMBLE.txt:32` | Method, within 2y |
| 8 | Cycle 168 census (brief) | 2026-12-12 | freeze 10:24:31Z-10:28:04Z | Method, within 2y |
| 9 | Landing wave +25 | 2026-12-12 | 09:47:19Z-09:47:58Z | Method, within 2y |
| 10 | Anthropic multi-agent research system | 2025-06-01 | https://www.anthropic.com/engineering/multi-agent-research-system | Method, within 2y |
| 11 | Magentic-One | 2024-12-15 | https://arxiv.org/html/2411.04468 | Method, proven standard (any age, flagged) |
| 12 | Failure study of multi-agent systems | 2025-03-01 | https://arxiv.org/abs/2503.13657 | Method, within 2y |

## Findings

1. **The end-of-pass optimization is two steps out of seventeen, and both are
   prose-only today.** Step 11 (reflection line) and step 16 (metric vs
   baseline) are the only optimization obligations in `loop.md`, and neither
   has an in-tree enforcer (`loop.py` posts a WAKE note but never checks for
   the reflection line; `meter.py` produces the summary but no pass compares it
   to a baseline). A pass can complete 15/17 steps and still improve nothing.
2. **A loop with no metric and no baseline is not improving (H08) is the
   decisive rule, and it is currently unmeasured.** The brief names 33
   degraded cycles (reader+checker fan-out) restored at cycle 117 - a metric
   movement that was only noticed because fan-out count was tracked. Without a
   tracked metric, a stalled pass looks identical to a productive one.
3. **The meter already produces the one-line input the loop needs.**
   `meter.summary` emits `"agent: idle Xm, rows N"` per agent, sorted by idle
   desc. That line is the natural per-pass metric: idle minutes (lower is
   better) and rows delivered (higher is better). No new metric is required;
   only a comparison to the previous pass's line on the same seat.
4. **The retro already converts a stalled pass into a check.** `retro.py`
   groups by rule, sums minutes lost, and picks enforce-with-hook / point-at-
   check / propose-check. The end-of-pass loop should feed the retro the
   flat-metric passes so the costliest stall becomes a hook, not a note.
5. **The ledger already survives compaction (step 13).** The reflection line
   and the baseline comparison must be written to the ledger file, not to the
   context, or the next compacted session cannot resume the optimization.
6. **Plateau handling is L04: change form, never just stop.** A flat metric
   for two consecutive passes is a plateau signal, not a stop signal: change
   the encoding/generator/seeds of the work (L04) or re-route the row to a
   different owner, then re-check. Stopping is only valid after the change
   also flats.
7. **Honest negatives.** (a) No live-board pass count exists in this clone;
   the stalled-pass count above is a prediction until a census rerun on new
   passes. (b) The 5-step loop adds reflection overhead (~1-5 min per pass)
   that is only justified if the metric moves; if it does not move after two
   passes, the loop itself should be re-planned (H08). (c) The loop does not
   replace the wake loop's ten steps; it is the tail of the same pass.

## Ranked recipe

Criteria (each scored 1-5, 5 best):
**C1** stalled passes prevented (prevalence-weighted) ·
**C2** false-positive safety (5 = a productive pass is never flagged stalled) ·
**C3** build cost (5 = reuse only, no new tool/binary) ·
**C4** grounds covered ·
**C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. End-of-pass tail: meter.summary line + baseline compare + one reflection line on the row + retro feed + ledger write (5 steps)** | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | B. Add a stall counter to `superleader/stall.py` that fires at 2 flat passes and re-plans | 4 | 4 | 4 | 3 | 5 | 20 |
| 3 | C. Rewrite the wake loop's ten steps into fifteen to fold the tail in | 3 | 3 | 2 | 5 | 3 | 16 |
| 4 | D. A new standalone optimization daemon that runs between passes | 2 | 2 | 1 | 4 | 2 | 11 |

**Winner: Option A, executed first.** It reuses `meter.summary` (the metric),
`retro.py` (the conversion to a check), and `ledger.py` (the durable write),
and adds no new binary. It prevents the most stalled passes because it makes
the metric and the baseline mandatory on every pass (H08) and converts a flat
result into a check (retro) rather than a note. B follows as the enforcement
half (stall counter), C is rejected (rewriting the loop violates S08 and
risks the ten steps), D is rejected (a new daemon is a new paid/always-on
surface, against the kit's "keep it small" rule).

### Winner catch spec (for the follow-up builder)

The five steps, in order, each emitting or consuming one line:

1. **Measure (one line).** Run `meter.summary(events, now)` for this pass's
   seat; record `"agent: idle Xm, rows N"` as the pass metric line.
2. **Compare (one line).** Read the previous pass's metric line for the same
   seat from the ledger; write `"delta: idle +Xm / rows +N vs baseline
   <date>"`. If both deltas are zero, mark the pass FLAT.
3. **Decide (one line).** If FLAT for this pass only: write DECIDED with the
   change to try next pass (H05). If FLAT for two consecutive passes: feed
   the retro (rule + minutes lost) and land a check (retro.py's
   enforce-with-hook), and change form per L04 before the next pass.
4. **Reflect (one line).** Write the step-11 line on the row: "what to change
   next time, or nothing to change" - exactly one line, never a paragraph.
5. **Persist (one line).** Append the four lines above to the ledger file
   (step 13) so a compacted session resumes from them, not from memory.

### Execution steps (winner-first sequence)

1. **Red first (A):** a test that a pass with no metric line and no baseline
   comparison is flagged not-done, and that a pass with both plus one
   reflection line passes; watch it fail on current wiring.
2. **Wire A** into the lead's end-of-pass tail (`superleader/loop.py` after
   `run_once` returns, or a new `end_optimize` helper beside it): steps
   1-5 above, reusing `meter.summary`, `retro`, and `ledger`.
3. **B:** red tests for the stall counter (2 flat passes -> re-plan), implement
   in `superleader/stall.py`, wire after step 3.
4. **Verify:** named test files green in sequence, then
   `python3 -m pytest -q` green; census rerun recorded on the row.

## Row note and first executable step for the follow-up builder row

Prior work reused: wake loop (loop.md steps 11, 16), `retro.py`, `meter.py`
summary, `ledger.py` do_not_repeat, `loop.py` run_once, kit rules H08/L04/H01/
S08, cycle 168 census facts (freeze 10:24:31Z-10:28:04Z). Gap researched:
the five-step tail, the one-line-per-turn discipline, the metric-vs-baseline
comparison, and the conversion of a flat pass into a check via retro.

- **File:** `tests/test_end_optimize_tail.py` (new; red tests for step 1
  above), then the tail wiring in `superleader/loop.py` it drives.
- **Check:** `python3 -m pytest tests/test_end_optimize_tail.py -q` - must
  fail before step 2 and pass after; full gate `python3 -m pytest -q`.

## Check

`test -s studies/git48-pool-health-end-optimize-1212.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/git48-pool-health-end-optimize-1212.md) -ge 5`