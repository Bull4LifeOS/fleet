# First-SEEN duration drivers: why the median moved, and how to normalise it

Study date: 2026-12-11
Row: t_261210235717176898 (git18, SL-GOAL fill17)
Slug: studies/first-seen-duration-drivers-1210.md
Question: first-SEEN medians were 2324s at cycle46 (n=35) and the landed last-SEEN median
was 2621s at cycle47 (n=21). Is that inflation in agent work, or a change in what was counted?

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Explain the 2324s (cycle46, first-SEEN, n=35) -> 2621s (cycle47, landed,
  last-SEEN, n=21) move; split first-run vs re-push; state note-parsing limits when a row
  carries multiple SEEN pairs; rank normalisation rules a leader can apply next cycle.
- **BEST**: The two medians are not like-for-like (selection changed at the same time as the
  SEEN chosen), so most or all of the apparent inflation may be method, not slower work.
  Recomputing both cycles on one frozen method triple decides it.
- **DATA**: The fill17 brief figures above (2324s/n=35, 2621s/n=21), the SEEN writer and
  parsers in this repo read on 2026-12-11, and the predecessor studies listed under Sources.
  No board export with per-row SEEN notes and timestamps is in this checkout: the cycle46/47
  figures cannot be recomputed here, and no per-row split is invented below.
- **PLAN**: (1) Pin what a SEEN duration is in code. (2) Decompose the change into method,
  population, and mix effects. (3) List the parsing limits that make first/last choice
  ambiguous. (4) Rank normalisation rules, first = do first.
- **DONE-10/10**: Evidence table with row/artifact + date for every number used; at least
  5 dated sources; first-run vs re-push split stated as a rule with its data gap named;
  ranked recipe; CHECK line at the end is measured output, not a claim.

## Question

SEEN duration inflation: first-SEEN medians 2324s (cycle46 n=35) -> landed last-SEEN median
2621s (cycle47 n=21); first-run vs re-push split, note-parsing limits (multiple SEEN pairs
per row), ranked normalisation rules. This is the git18 fill17 allocation; it studies only
the gap left by the cycle46/cycle47 reports, which are brief figures, not files in this repo.

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Cycle46 median | 2324s (= 38.7 min, derived), first-SEEN, n=35 | Fill17 row brief, cycle46 report, 2026-12-10 waves |
| E2 | Cycle47 median | 2621s (= 43.7 min, derived), landed rows, last-SEEN, n=21 | Fill17 row brief, cycle47 report, 2026-12-10 waves |
| E3 | Apparent move | +297s, +12.8% (both derived from E1/E2); n fell 35 -> 21 (-40%, derived) | Arithmetic on E1/E2, computed for this study 2026-12-11 |
| E4 | What a SEEN duration is | `agent %d s` (agent took-seconds) embedded in the SEEN note, posted only on green pytest, after push, immediately before the READY note | burst/supervisor.py:448-449, read 2026-12-11 |
| E5 | Gate's SEEN test | `_is_seen` = note text lstrip-startswith `SEEN:` (colon required) | superleader/land_gate.py:50-51, read 2026-12-11 |
| E6 | Gate's SEEN pairing | `_had_seen` = any SEEN between the previous READY and the newest READY; no count, no first/last choice, no timestamps used | superleader/land_gate.py:74-81, read 2026-12-11 |
| E7 | Broader SEEN spelling | `ready_note.parse` also accepts first-token `SEEN` / `SEEN ` prefixes, unlike the gate's colon-only rule | superleader/ready_note.py:84-130, read 2026-12-11 |
| E8 | Burst lane drops time | `notes_of` keeps `by`+`note` and drops the event `at` epoch, so SEEN timing is unreconstructable from that lane | burst/supervisor.py:101-105 (via studies/git25-mirror-lag-lessons-1210b.md:27-34, 2026-12-10) |
| E9 | No first-note reducer | `fleet_aging` ages a row from its newest note (`max at`); there is no first-note / first-SEEN reducer | superleader/fleet_aging.py:9-11,215-238 (via git25 study above) |
| E10 | Fresh SEEN per rework leg | A FIX recovery posts a fresh SEEN/READY pair after rework, so one row can carry several SEEN pairs | tests/test_fill9_landing_recovery_1210.py:44-52 (embedded studies/fill9-landing-recovery-1210.md, 2026-12-10) |
| E11 | Decomposition exists, numbers synthetic | Round-trip legs are defined with SEEN timestamps (`t(SEEN)-t(FIX)` work, `t(READY)-t(SEEN)` note) but the study's numbers are an assumed model, explicitly not fleet data | studies/git18-fix-round-trip-time-1210.md:21-26,72-86 (cycle 41, 2026-12-10) |
| E12 | Wall-clock filing->first-SEEN not tallyable in-repo | 0 logs/JSONL and no board export with filing/first-SEEN timestamps in this checkout; burst SEEN is posted after the turn + green pytest, so filing->first-SEEN mixes visibility lag + work + test time | tests/test_dispatch_snapshot_timing.py:88-94,123-131,295-308 (embedded studies/dispatch-snapshot-timing-1210.md, 2026-12-10) |
| E13 | Nearest landed median is a proxy | Row-id timestamp -> landed-commit time, median 160.7 min, n=365: a different quantity from SEEN agent-seconds, not comparable | tests/test_dispatch_order_effects_1210.py:153-195 (embedded study, 2026-12-10) |

## Findings

**F1 - The comparison changed three things at once, so +12.8% is not yet evidence of slower work.**
Between E1 and E2 the SEEN chosen changed (first -> last), the population changed (all rows
with a SEEN -> landed rows only), and the sample shrank (n=35 -> n=21). A median computed on
a different population with a different selector cannot be read as a trend. The honest
statement is: "2324s (first-SEEN, all, n=35) at cycle46; 2621s (last-SEEN, landed, n=21) at
cycle47" - two method triples, not one series. Inflation is unproven until both cycles are
recomputed on one triple (rules R1-R2 below).

**F2 - A SEEN duration is final-leg agent-seconds, not wall-clock duration.**
Per E4, the number parsed from a SEEN note is how long the agent's successful leg took,
written at the end of that leg. It excludes queue/visibility wait before claim, excludes
failed or RED legs before it, and excludes any FIX wait after it. The wall-clock quantity
filing -> first-SEEN (E12) is a different metric that adds visibility lag (derived, not
measured, in the dispatch-snapshot study) plus test time. Reporting the agent-seconds median
as "task duration" inflates or deflates depending on which wait the reader imagines; the two
must be named separately (R5).

**F3 - First vs last SEEN biases in opposite directions depending on the definition used.**
Two different "last-SEEN durations" are possible from the same notes: (a) the agent-seconds
inside the last SEEN note - only the final successful leg, which after a FIX is often a
narrower rework leg; (b) wall time from claim/first-SEEN to the last SEEN timestamp - which
includes every rework loop between legs and so grows with each re-push. Definition (a) tends
to understate total agent time per landed row (earlier legs dropped); definition (b) tends
to overstate per-leg time (waits between legs counted as work). The brief states SEEN
durations are agent-seconds parsed from SEEN notes, i.e. (a) - but a parser that takes the
maximum or the last timestamp instead silently switches definition. This ambiguity alone can
move a median with no change in the underlying work. Direction of (a) for rework legs is
reasoning from E4/E10, not a measurement; no per-row data in this repo confirms it.

**F4 - Landed-only conditioning is a selection effect, and its sign here is not obvious.**
Conditioning on "landed by the snapshot" usually favours rows that finished fast (still-running
and RED/FIX rows are excluded), which would bias the median down. Against that, the cycle47
landed n=21 came from a landing wave (21 lands, 2026-12-10) whose READYs had accumulated
over preceding hours, so the landed set is a backlog-clearing mix, not a fresh cohort. Either
way the population changed (F1); the +297s cannot be signed from these two points and must
not be reported as work inflation until R2 is run.

**F5 - Multiple SEEN pairs per row make the parse itself a variable.**
- The gate and the note parser disagree on what counts as SEEN (E5 vs E7): a hand-written
  `SEEN ...` note without the colon counts for one and not the other.
- `_had_seen` (E6) accepts any number of SEEN notes between READYs and records none of them:
  the gate cannot distinguish a first-run row from a three-leg re-push row.
- `notes_of` drops `at` (E8) and `fleet_aging` keeps only the newest note (E9), so neither
  lane can pair a SEEN with its following READY/FIX or measure time-to-first-SEEN.
- The `agent %d s` field (E4) is written by the burst supervisor; a SEEN note written by
  hand may omit it. Those rows are then unparseable and silently excluded, so n=21 vs n=35
  may partly be parser coverage, not population. The excluded count is not in the brief, so
  this is a named hypothesis to check (R6), not a finding.

**F6 - First-run vs re-push mix can move a pooled median with no subgroup change.**
A row with one SEEN/READY pair is first-run; a row with a FIX between pairs (E10) is
re-push. The pooled median sits between the subgroup medians, so if the re-push share rises
between cycles, the pooled median moves toward the re-push median even when each subgroup is
unchanged (mix effect; proven median behaviour, any age). Neither cycle figure in the brief
carries this split, so the mix contribution to +297s is currently unmeasurable from the
published numbers. Any future report must publish first-run and re-push medians with their
own n before a pooled figure (R3).

## Sources

Date classes: tool/data sources within 60 days of 2026-12-11; methods within 2 years;
proven math any age (named, not counted in the dated tally).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill17 row brief (this task): 2324s cycle46 n=35, 2621s cycle47 n=21, fill17 wave context | 2026-12-10 | data, 1d | E1-E3, the question |
| S2 | studies/git18-fix-round-trip-time-1210.md (cycle 41) | 2026-12-10 | tool/study, 1d | E11 decomposition; synthetic-numbers warning |
| S3 | studies/git25-mirror-lag-lessons-1210b.md (cycle 43) | 2026-12-10 | tool/study, 1d | E8-E9 dropped timestamps, no first-note reducer |
| S4 | tests/test_dispatch_snapshot_timing.py (embedded studies/dispatch-snapshot-timing-1210.md) | 2026-12-10 | tool/study, 1d | E12 filing->first-SEEN not tallyable; SEEN after turn+pytest |
| S5 | studies/git31-queue-claim-latency-1210.md (cycle 38) | 2026-12-10 | tool/study, 1d | median-claim-latency spec; uncomputable without timestamps |
| S6 | tests/test_dispatch_order_effects_1210.py (embedded study) | 2026-12-10 | tool/study, 1d | E13 proxy median 160.7 min n=365, not SEEN seconds |
| S7 | burst/supervisor.py:101-105,440-452 in this worktree | read 2026-12-11 | tool/code, 0d | E4 SEEN writer `agent %d s`; E8 `notes_of` |
| S8 | superleader/land_gate.py:50-51,74-81; superleader/ready_note.py:84-130; superleader/fleet_aging.py:9-11,215-238 | read 2026-12-11 | tool/code, 0d | E5-E7, E9 parser rules |
| S9 | tests/test_fill9_landing_recovery_1210.py (embedded studies/fill9-landing-recovery-1210.md) | 2026-12-10 | tool/study, 1d | E10 fresh SEEN/READY after rework |

Dated tally: S1-S9 = 9 dated sources, all within the 60-day tool/data class.
Proven math (not counted): properties of the median under population/mix change (F6),
any age. No external sources were needed; the gap is in-repo data plumbing, not literature.

Nearest predecessors and the gap each leaves: S2 defines the legs but stays synthetic;
S3/S4 prove the timestamps needed for a real split are dropped or absent in this checkout;
S6 measures a proxy wall-clock median. None computes a first-SEEN agent-seconds median with
a first-run/re-push split - that recomputation needs board notes with `at` epochs (R5).

## Ranked normalisation rules (first = do first)

Criteria: comparability across cycles first, then honesty about coverage, then plumbing cost.

1. **R1 - Always publish the method triple with the median.** Every SEEN-duration figure
   carries `(which SEEN: first/last, which population: all/landed, which parser)` plus n.
   A figure without its triple is not comparable to any other figure (F1). This is free and
   would have prevented the 2324s -> 2621s misreading.
2. **R2 - Recompute both cycles on one triple before claiming inflation.** Build the 2x2:
   {first-SEEN, last-SEEN} x {all rows, landed rows}, same parser, for cycle46 and cycle47.
   Only a same-cell move is a trend; the off-diagonal cells price the method change (F1, F4).
3. **R3 - Split first-run vs re-push and publish both medians with n.** First-run = exactly
   one SEEN/READY pair; re-push = a FIX (or second READY) after the first pair (E10).
   Report the re-push share next to the pooled median so mix effects are visible (F6).
4. **R4 - Pair each SEEN with its following READY; ban max/timestamp shortcuts.** First-SEEN
   agent-seconds = time-to-first-success cost; last-SEEN agent-seconds = final-leg cost.
   Never substitute max agent-seconds or last-SEEN wall time (F3) without renaming the metric.
5. **R5 - Keep `at` epochs and add a first-note reducer, then report wall-clock separately.**
   Stop dropping event time in `notes_of` (E8) and add a first-SEEN reducer beside the
   newest-note one (E9), so filing -> first-SEEN wait and agent-seconds are two series,
   not one blended number (F2, E12).
6. **R6 - Publish parse coverage.** Count rows with a SEEN note but no parseable
   `agent %d s`, and state whether the gate's `SEEN:` rule (E5) or the broader parser
   (E7) was used. A median over 21 of 35 candidate rows must say so (F5).
7. **R7 - Trend only on the frozen triple.** Alarm on SEEN duration only when the same
   triple, same split (R3), moves across cycles; a single-cycle move on a changed method
   is a measurement note, not an inflation finding (F1, F4).

First executable step: **R1+R2** as one follow-up row - reparse the cycle46/cycle47 board
notes under the 2x2 of R2 and republish both medians per cell with n and coverage (R6).
That row needs board-note access with `at` epochs, which this study-only row does not use.

## Risks and open questions

- The cycle46/47 figures are brief-sourced (S1); no in-repo artifact confirms them.
  If either figure used definition (b) in F3, R2's cells must use that definition too,
  or the recomputation answers a different question.
- The direction reasoning in F3/F4 is labelled hypothesis: without per-row SEEN notes,
  neither the rework-leg length nor the landed-backlog mix effect can be signed here.
- Hand-written SEEN notes without `agent %d s` (F5) could make coverage, not work, the
  largest driver of the n=35 -> n=21 drop; R6 settles it cheaply.

## Row handoff note

One file only: studies/first-seen-duration-drivers-1210.md (this file). No code changed.
The follow-up that decides inflation is R1+R2+R6 on board data (row above), not another
study of the same two numbers.

## FILES

- studies/first-seen-duration-drivers-1210.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/first-seen-duration-drivers-1210.md`
  returned **25** dated lines (threshold: at least 5), measured by the checker sub-agent.
- `python3 -m pytest -q` last line: `4204 passed, 4 skipped, 206 xfailed`
  (checker sub-agent run; this study-only file adds no code).
- `git status --porcelain` shows this study file as the only addition by this row
  (a pre-existing harness edit to opencode.json was present before this row and is
  not committed here).
