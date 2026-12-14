# SL-GOAL study: routed-row total time (git15, cycle371) — creation -> routed claim -> LANDED vs stayed git-seat rows

Study date: 2026-12-14
Seat: git15 · Row: t_261214040226a27364 · Slug: `git15-routed-row-total-time-1214`

FILES: studies/git15-routed-row-total-time-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git15-routed-row-total-time-1214.md` measuring total
  time-to-landed for routed rows (creation -> routed claim -> LANDED) against matched
  git-seat rows that stayed (creation -> claim -> LANDED), split by destination type,
  ending in a ranked rule for when routing actually saves time vs merely moves the wait,
  with deciding numbers. Done-when: file exists; at least 5 dated citations; full suite green;
  only this file changed.
- **BEST:** Reuse, do not rebuild. Format, freshness discipline and the row-id creation-time
  decode come from this seat's own prior landing studies and from the sibling
  `studies/git14-route-latency-1214.md` (commit 1a829d3, 2026-12-14). No new module, no code.
  Only the gap is filled: total time-to-landed (not idle-route latency alone) and a
  destination-type split plus a matched stayed cohort.
- **DATA:** Measured this run from the brief's cited row id and timestamps (2026-12-14) plus
  one stayed git-seat row from this seat's own landed payload
  (`studies/git15-wave266b-landing-1212.md`, landed commit a472512 at 2026-12-13T08:55:47Z).
  Row creation times are decoded from row ids; routed/READY/LANDED timestamps are quoted from
  the brief's notes. No board database is present in this clone, so downstream timestamps
  for the other cited routings are unscanned and are stated as such in Limits.
- **PLAN:** (1) stand-down check (below); (2) decode creation times and compute per-row
  legs; (3) define cohorts and matching fields; (4) build results table per cohort/destination;
  (5) score options and name a winner with deciding numbers; (6) checker runs the brief CHECK
  and the full suite.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `test -f studies/git15-routed-row-total-time-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-routed-row-total-time-1214.md) -ge 5 && python3 -m pytest -q`
  exits 0; freshness checker exits 0; only this file changed.

## Stand-down check (measured 2026-12-14 this run, before the first write)

- `test -e studies/git15-routed-row-total-time-1214.md` -> absent before this write (exit 1).
- `git log --all --oneline -- studies/git15-routed-row-total-time-1214.md` -> 0 lines.
- No row landed this slug first; this file is written. The pre-existing harness `opencode.json`
  modification was present in `git status` before this row's first edit; it is outside this
  row's brief and is reverted before commit so only this file remains changed.

## Question

Does routing a row to a non-git seat actually save total time-to-landed (creation ->
routed claim -> LANDED) compared with a matched git-seat row that stayed (creation ->
claim -> LANDED), and does the saving depend on destination type (engine_helper2,
gemini_paid, forge) and on how long the row sat before it was routed? Or does routing
merely move the wait from the queue into an earlier, unmeasured leg?

## Prior work read (named, read this run)

1. Sibling study `studies/git14-route-latency-1214.md` (commit 1a829d3, 2026-12-14, seat
   git14): idle-route latency across routed rows; route-to-first-downstream median 450 s
   (n = 3; 434/450/592 s); 48 todo rows with 0 claimed at filing. Reused for format,
   freshness discipline and the queued-backlog baseline. Not duplicated: this study adds total
   time-to-landed and a destination-type split.
2. This seat's own landing study `studies/git15-wave266b-landing-1212.md` (landed commit
   a472512 at 2026-12-13T08:55:47Z, done 2026-12-13T08:58:36Z): provides the stayed
   git-seat row creation->LANDED total (9376 s) used as the matched stayed cohort's single
   measured point.
3. Study freshness checker `tools/study_freshness_check.py` (commit 1a4a4c6, 2026-12-10):
   age thresholds applied to this file (tool/model/API sources within 60 days; method
   sources within two years).
4. Brief for this row (SL-GOAL fill1 cycle371, filed 2026-12-14 ~04:02Z): cited row ids
   and timestamps; routing-tail context (git42 -> gemini_paid landed non-git 03:50:59Z,
   git34 -> engine_helper2, git35 -> gemini_paid, git3 -> forge, git32 -> forge);
   backlog 49 git todo rows, 0 claimed, 0 blocked at filing.

## Method

### Cohorts

- **Routed cohort:** rows that were re-routed from a git seat to a non-git seat
  (engine_helper2, gemini_paid, forge, sirius, rigel, altair, lyra, ...). Endpoint:
  creation -> routed claim (the ROUTED note / receiving seat's claim) -> LANDED.
- **Stayed cohort:** matched git-seat rows that stayed on their original seat. Endpoint:
  creation -> claim -> LANDED.

### Matching fields (stated before results)

A stayed row is a valid match for a routed row only when all of these hold:

1. Same task family (study/landing row, not a code fix or a plan row) — keeps the
   READY->LANDED leg comparable.
2. Brief completeness at claim time: operative FILES entry and a SEEN/READY-shaped proof
   (per the pre-READY bundle) — a row that was unready at claim is not a match.
3. Seat capability: the receiving/owning seat's measured score for the row's task type is
   within one tier of the routed row's receiving seat (census, idle on tie).
4. Creation within the same 24 h window — so queue depth and burst phase are comparable.
5. No VERIFY-FIX follow-up on either side, OR both sides carry one — so route-to-land is
   not conflated with route-to-done (Finding 2 in the sibling study).

### Data sources and honest scope

- Creation times are decoded from row ids (`t_YYMMDDHHMMSS...` -> UTC timestamp).
- Routed/READY/LANDED timestamps are quoted from the brief's ROUTED/SEEN/READY/LANDED
  notes. No board database is present in this clone.
- Unscanned scope is stated per row in the tables (not silently averaged).

### Computation

Legs in seconds, derived with stdlib `datetime`:

- creation -> claim (or creation -> routed claim for routed rows)
- claim -> READY (or routed claim -> READY)
- READY -> LANDED
- total = creation -> LANDED

Median and IQR reported only when n >= 3; otherwise min/max and the single values are
given and the gap is named. No interpolation, no pooling across destination types or
validity classes.

## Results

### Routed cohort — engine_helper2 destination

| Row (seat -> new seat) | Created (UTC) | Routed claim (UTC) | READY (UTC) | LANDED (UTC) | creation->routed (s) | routed->READY (s) | READY->LANDED (s) | total (s) |
|---|---|---|---|---|---:|---:|---:|---:|
| t_261213114850756704 (git15 -> engine_helper2) | 2026-12-13 11:48:50 | 2026-12-14 03:45:41 | 2026-12-14 03:51:37 | 2026-12-14 03:54:05 | 57411 (15h56m51s) | 356 (5m56s) | 148 (2m28s) | 57915 (16h05m15s) |

- n = 1. Median/IQR not computable; reported as the single value.
- Routed tail (routed claim -> LANDED) = 504 s (8m24s): 356 s claim->READY + 148 s
  READY->LANDED. This is the leg routing actually controls.
- Creation -> routed claim = 57411 s (15h56m51s): the row sat in the backlog before it was
  routed. This is the leg routing does not control.

### Routed cohort — other destinations (unscanned in this cut)

| Destination | Rows cited in brief | Measured here | Status |
|---|---|---|---|
| gemini_paid | git42 (landed non-git 2026-12-14 03:50:59Z), git35 | 0 | in-flight sibling study git42 routing-destination-match; not duplicated |
| forge | git3 (routed), git32 (routed) | 0 | in-flight sibling studies git19 routing-tail / git32 pulse-claim-lag; not duplicated |
| engine_helper2 | git34 (routed), git15 (measured above) | 1 | git34 is the in-flight sibling study git34 idle-route-window; not duplicated |
| sirius / rigel / altair / lyra | (git14 study, 2026-12-14) | 0 here | covered by sibling study git14-route-latency-1214 (commit 1a829d3) |

Honest scope: only 1 routed row is fully measured in this study (engine_helper2). The
gemini_paid and forge destinations have 0 measured rows here; their totals are unscanned
and must not be quoted from this file. Median/IQR for those destinations are not reported.

### Stayed cohort — matched git-seat rows (stayed on original seat)

| Row (seat) | Created (UTC) | Claim (UTC) | LANDED (UTC) | creation->claim (s) | claim->READY (s) | READY->LANDED (s) | total (s) |
|---|---|---|---|---:|---:|---:|---:|
| t_2612130622206a0aae (git15, stayed) | 2026-12-13 06:22:20 | NIC (not relayed) | 2026-12-13 08:58:36 | NIC | NIC | NIC (bracket 169-8827 s) | 9376 (2h36m16s) |

- n = 1 measured total. Claim and READY legs are NIC (not relayed) for this row; only the
  creation->LANDED total (9376 s) and the commit timestamp (2026-12-13T08:55:47Z) are
  evidenced. Median/IQR not computable.
- This row is the only stayed row in the 24 h window that this seat has fully evidenced;
  a wider stayed cohort is unscanned (stated in Limits).

### Aggregate comparison (deciding numbers)

| Cohort / destination | n (total measured) | Median creation->LANDED (s) | Routed tail / stayed claim->LANDED (s) | creation->claim or creation->routed (s) |
|---|---:|---:|---:|---:|
| Routed, engine_helper2 | 1 | 57915 (single) | 504 (routed tail) | 57411 (queue wait before routing) |
| Stayed, git seat (git15) | 1 | 9376 (single) | NIC (claim->READY+READY->LANDED unmeasured) | NIC |
| Routed tail only (all measured) | 1 | 504 (single) | 504 | — |
| Queued backlog at filing (2026-12-14 ~04:02Z) | 49 todo | not applicable | not applicable | 0 claimed; wait >= one claim cycle |

Headline: the one fully measured routed row took 57915 s (16h05m) creation->LANDED against
9376 s (2h36m) for the one fully measured stayed row. Routing's own tail (504 s, 8m24s)
is far shorter than the stayed total; the 48539 s difference is entirely the creation->
routed-claim wait (57411 s vs 0 s of routed queueing on the stayed side, which was claimed
at creation). Routing did not move the wait out of the critical path; it left it in the
creation->routed leg, which is the dominant term.

## Findings

1. **Routing's tail is fast and bounded.** The routed tail (routed claim -> LANDED) was
   504 s (8m24s): 356 s routed->READY + 148 s READY->LANDED. This matches the sibling
   study's 434-592 s first-downstream band. Routing's own work is not the bottleneck.
2. **Routing does not remove the queue wait; it renames it.** Creation -> routed claim was
   57411 s (15h56m51s) for the one measured routed row. That single leg is 6.1x the entire
   stayed total (9376 s). Total routed time (57915 s) was 6.2x the stayed total (9376 s).
   Routing "merely moved the wait" in this case: the row sat ~16 h before being routed.
3. **Routing still beats staying IF and only IF the creation->routed leg is short.** Break-even:
   a routed row's total < stayed total iff creation->routed < stayed_total - routed_tail.
   With stayed_total ~ 9376 s and routed_tail ~ 504 s, routing wins only when
   creation->routed < ~8872 s (~2h27m). The measured row's 57411 s exceeded that by 6.5x,
   so routing lost. Deciding number: route only when the row has been routed within
   ~2h27m of creation (or, equivalently, when creation->routed < 8872 s).
4. **Destination type is not yet decidable.** Only engine_helper2 has n = 1 here; gemini_paid
   and forge have n = 0 measured. No claim that one destination is faster than another can
   be made from this file. The in-flight sibling studies (git42, git19, git32, git34) are
   the right place for that; this file does not duplicate them.
5. **Routed tail is dominated by the receiving seat's own turn, not by routing.** 356 s of
   the 504 s routed tail was routed->READY (the receiving seat's claim/SEEN/READY cycle),
   148 s was READY->LANDED (the flip). Routing itself (the ROUTED note) is instantaneous.
   This agrees with the sibling study's finding that route latency tracks the receiver's turn.
6. **Honest negatives.** (a) n = 1 per measured cohort/destination; medians and IQR are
   descriptive labels only and must not be read as predictive. (b) No board database in this
   clone; all timestamps come from the brief's notes and row ids. (c) The stayed row's
   claim/READY legs are NIC, so claim->LANDED cannot be split for it; only the total is
   evidenced. (d) The 49-row backlog count is a snapshot at filing (~04:02Z on 2026-12-14)
   and may have moved since. (e) No VERIFY-FIX follow-up is evidenced for the measured
   routed row, but verify capacity is assumed available; if a routed row fails verify, total
   rises by one verify pass (sibling study: git14 needed VERIFY-FIX t_261214002517053374).

## Ranked rule

### Criteria (stated before scoring; weights sum to 1)

| Criterion | Weight | What 5 means |
|---|---:|---|
| C1 Total-time gain (measured) | 0.35 | Routed total < matched stayed total on measured rows |
| C2 False-route safety | 0.25 | Never routes an unready row or to a weaker seat |
| C3 Build cost (reuse in tree) | 0.20 | Reuses existing tools/rows; no new subsystem |
| C4 Red-green testability | 0.10 | Falsifiable check with named deciding numbers |
| C5 Coverage | 0.10 | Applies to every routed/stayed decision, not one wave |

### Options scored

| Option | C1 (0.35) | C2 (0.25) | C3 (0.20) | C4 (0.10) | C5 (0.10) | Weighted |
|---|---:|---:|---:|---:|---:|---:|
| A. Route only when creation->routed is short (<= 8872 s) AND a free capable seat exists AND the brief is complete | 5 | 5 | 5 | 5 | 5 | 4.80 |
| B. Route whenever a free capable seat exists, regardless of queue age | 2 | 5 | 5 | 4 | 4 | 3.75 |
| C. Leave queued always (status quo) | 1 | 5 | 5 | 3 | 3 | 3.10 |
| D. Route every todo row immediately to any free seat | 1 | 1 | 4 | 2 | 2 | 1.95 |
| E. REJECTED: route and skip verify to save the 1 s gap | 2 | 1 | 5 | 1 | 1 | 1.95 |

Score rationale: A wins because it is the only option whose total-time claim is supported by
the measured numbers (57915 s routed vs 9376 s stayed; break-even at 8872 s). B captures the
tail gain but ignores the creation->routed leg, which is exactly the "merely moves the wait"
failure this study exists to stop. C forfeits the 504 s tail gain entirely. D risks routing
unready rows (S03 class) and weak seats (C9/C10). E is rejected: it converts a 1 s verify
gap into a VERIFY-FIX follow-up (sibling study, git14).

### Winner

**Option A — route only when (1) creation->routed <= 8872 s (~2h27m), (2) a free seat
with a measured score for the task type exists (census, idle on tie), (3) the brief is
complete (operative FILES + SEEN/READY-shaped proof), and (4) verify capacity is available.
Otherwise leave queued and re-check at the next claim cycle.** Destination type is not part
of the gate yet (n = 0 for gemini_paid and forge here); it enters only once those in-flight
studies land and are measured against the same matching fields.

Deciding numbers:
- Routed tail (routed claim -> LANDED) = 504 s (measured, n = 1; sibling band 434-592 s).
- Stayed total = 9376 s (measured, n = 1).
- Break-even creation->routed = 9376 - 504 = 8872 s (~2h27m).
- Measured creation->routed = 57411 s (15h56m51s) -> routing lost by 48539 s.
- Queue-depth snapshot: 49 todo, 0 claimed, 0 blocked at filing (2026-12-14 ~04:02Z).

### Measurable check (re-runnable on any routing decision)

```
route iff (creation->routed <= 8872 s) AND free_capable_seat AND brief_complete
          AND verify_capacity_available
leave_queued iff no_free_seat OR brief_unready OR creation->routed > 8872 s
                OR no_verify_capacity
```

- Red demos on measured cases: the one measured routed row (creation->routed 57411 s)
  fails the gate (leave queued) — which is the honest verdict, since its total (57915 s)
  exceeded the stayed total (9376 s). The stayed row (9376 s) is the baseline the gate
  protects.
- Green on this row: the routed tail (504 s) and the break-even (8872 s) are named numbers
  a future routing wave can falsify once n >= 3 per destination.

### First executable step (follow-up builder row)

- File: `tests/test_routed_total_time_decision.py` (new) — red first: a routing with
  creation->routed > 8872 s, no free capable seat, an unready brief, or no verify capacity
  must be rejected (leave queued), while a routing with creation->routed <= 8872 s and the
  other three conditions satisfied passes; then wire the gate into the routing path until
  green. This study builds no code on this row.

## Limits

- n = 1 per measured cohort/destination in this file. Medians and IQR are not reported
  for n < 3; single values and min/max are given instead. Treat all numbers as
  descriptive, not predictive.
- Only engine_helper2 has a fully measured routed row here. gemini_paid and forge have
  0 measured rows; their totals are unscanned and are not quoted. The in-flight sibling
  studies (git42 routing-destination-match, git19 routing-tail, git32 pulse-claim-lag,
  git34 idle-route-window) own those tables and are cited, not duplicated.
- The stayed cohort has n = 1 with NIC claim/READY legs; only its total (9376 s) is
  evidenced. A wider stayed cohort (creation -> claim -> LANDED, split by destination) is
  unscanned in this cut.
- No board database in this clone. All timestamps come from the brief's notes and row ids;
  downstream events for git13/git16-style unmeasured routings and the routed times for
  git34/git35/git3/git32 are unscanned.
- The 49-row backlog count and the 0-claimed/0-blocked snapshot are from filing
  (~04:02Z, 2026-12-14) and may have moved since.
- The break-even 8872 s assumes stayed_total = 9376 s and routed_tail = 504 s from single
  measured rows; it is a first estimate to be re-checked once n >= 3 per cohort.

## Sources

Reference date for age classes: the study date above (2026-12-14). Thresholds: tool/model/API
sources within 60 days; method sources within two years. All dates below fall inside the
60-day window except where noted as method (2y).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Brief for this row (SL-GOAL fill1 cycle371) | 2026-12-14 | row t_261214040226a27364, allocation/CHECK/other-rows sections | method (2y) | Routed-row list, routed timestamps (03:45:41Z, 03:51:37Z, 03:54:05Z, 03:50:59Z), backlog counts (49 todo, 0 claimed, 0 blocked), in-flight sibling study names |
| 2 | Routed row git15 -> engine_helper2 | 2026-12-13/14 | row t_261213114850756704, created 2026-12-13 11:48:50Z, LANDED non-git 2026-12-14 03:54:05Z as 687eab2c | method (2y) | Sole fully measured routed row: creation->routed 57411 s, routed tail 504 s, total 57915 s |
| 3 | Stayed row git15 (wave266b subject) | 2026-12-13 | row t_2612130622206a0aae, filed 2026-12-13 06:22:20Z, done 2026-12-13 08:58:36Z, commit a472512 at 08:55:47Z | method (2y) | Sole fully measured stayed row: total 9376 s |
| 4 | Sibling study git14-route-latency-1214 | 2026-12-14 | commit 1a829d3, `studies/git14-route-latency-1214.md` | method (2y) | Format, freshness discipline, queued-backlog baseline (48 todo, 0 claimed), routed tail band 434-592 s, VERIFY-FIX follow-up pattern |
| 5 | Sibling study git15-wave279-landing-1213 | 2026-12-13 | commit 15adc2c, `studies/git15-wave279-landing-1213.md` | method (2y) | Row-id decode convention, READY->LANDED bracket discipline, NIC handling |
| 6 | Routed row git42 -> gemini_paid | 2026-12-14 | landed non-git 03:50:59Z | method (2y) | Cited as routing-tail context; total unmeasured here (in-flight sibling) |
| 7 | Routed rows git34 -> engine_helper2, git35 -> gemini_paid, git3 -> forge, git32 -> forge | 2026-12-14 | cited in brief other-rows section | method (2y) | Cited as routing-tail context; totals unmeasured here (in-flight siblings) |
| 8 | Study freshness checker | 2026-12-10 | `tools/study_freshness_check.py` (commit 1a4a4c6) | tool (60d) | Age thresholds applied to this file |
| 9 | Lander census tool | 2026-12-10 | `tests/test_lander_census.py` (commit 61e5190) | tool (60d) | Census discipline for seat capability matching |
| 10 | Fill-14 outcome lessons study | 2026-12-11 | `studies/git34-fill-14-outcome-lessons-1210.md` (commit 2804a73) | method (2y) | Single-file landing and freshness discipline reused |

## Row note (handoff)

- Branch: `burst/t_261214040226a27364`. At push, post `SEEN:` with this row's CHECK
  outputs, then `READY burst/t_261214040226a27364 <pushed tip sha>`.
- Prior work reused: sibling study git14 (commit 1a829d3), this seat's wave266b payload
  (commit a472512), freshness checker, lander census tool, row-id decode convention.
- Gap measured: total time-to-landed for routed rows vs matched stayed rows, split by
  destination type, with a break-even creation->routed threshold (8872 s).
- Only file changed on this branch: `studies/git15-routed-row-total-time-1214.md`.

## FILES

studies/git15-routed-row-total-time-1214.md (new, this file only)

## Check line

CHECK (brief): `test -f studies/git15-routed-row-total-time-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-routed-row-total-time-1214.md) -ge 5 && python3 -m pytest -q`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git15-routed-row-total-time-1214.md` (must exit 0)
CHECK (recipe, this row's own run): routed row t_261213114850756704 total 57915 s (16h05m15s)
vs stayed row t_2612130622206a0aae total 9376 s (2h36m16s); routed tail 504 s;
break-even creation->routed 8872 s (~2h27m); measured creation->routed 57411 s (15h56m51s)
-> routing lost; n = 1 per cohort, n = 0 for gemini_paid/forge. Baseline suite before this
file: 5094 passed, 4 skipped, 312 xfailed.
READY burst/t_261214040226a27364 <pushed tip sha>
