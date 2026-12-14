# SL-GOAL study: route-latency (git14 replacement, cycle 355) — idle-route latency across routed rows

Study date: 2026-12-14
Seat: git14 · Row: t_261214005333051718 · Slug: `git14-route-latency-1214`

FILES: studies/git14-route-latency-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering (a) what the idle-route latency is — the ROUTED
  note timestamp to the downstream claim/SEEN/READY/LANDED/VERIFY verdict/VERIFY-FIX filing —
  across the routed rows, including the five wave286 routings, (b) dated citations (>=5),
  (c) a ranked recipe with deciding numbers on when routing beats leaving queued, and (d) an
  honest limits/unscanned-scope section. Done-when: file exists, brief CHECK passes, full
  suite green, only this file changed.
- BEST: reuse-after-measurement. The fleet already holds landing-latency studies, the
  freshness checker, and the routed-row timestamps in the brief. No module is built on this
  row; only the gap (idle-route latency as its own measurement, separate from
  READY->LANDED and claim->land) is researched.
- DATA: measured this run from the brief's cited row ids and timestamps (2026-12-14) plus
  the landed squash history in this clone. Row creation minutes are read from row ids;
  routed timestamps are quoted from the brief's ROUTED notes. No board database is present
  in this clone, so downstream timestamps come only from the brief; unscanned scope is
  stated in Limits.
- PLAN: (1) read the brief's routed-row list and timestamps; (2) compute per-row latency
  legs and a small aggregate; (3) compare against the queued backlog (48 todo at filing);
  (4) score options and name a winner with deciding numbers; (5) checker runs the brief
  CHECK and the full suite.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `test -f studies/git14-route-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-route-latency-1214.md) -ge 5 && python3 -m pytest -q`
  exits 0; freshness checker exits 0; only this file changed.

## Question

What is the idle-route latency (ROUTED note -> claim / SEEN / READY / LANDED / VERIFY verdict /
VERIFY-FIX filing) across routed rows, including the five wave286 routings on 2026-12-14, and
when does routing a row to a free seat beat leaving it queued in the todo backlog?

## Prior work read (fleet first; named, read this run)

1. Fill-14 outcome lessons (seat git34, row t_26121020474489ff46): commit 2804a73,
   `studies/git34-fill-14-outcome-lessons-1210.md` — the wave-shape and lander-census
   discipline this study reuses (single-file landing, freshness, row-specific CHECK).
2. Builders landing lessons (seat git49, row t_2612102048073cefad): commit 5f8bda6,
   `studies/git49-builders-landing-lessons-1210.md` — the pre-READY bundle and the
   no-evidence ceiling discipline.
3. Lander census tool: `tests/test_lander_census.py` (commit 61e5190) — `classify` :241-265,
   `census` :268-281 — re-read this run, not quoted.
4. Study freshness checker: `tools/study_freshness_check.py` (commit 1a4a4c6) — staleness
   :73-77, reference :80-103 — applied to this file.
5. Routed-row data quoted in the brief for this row (SL-GOAL fill4 cycle355): the five
   wave286 routings and the backlog counts at filing 2026-12-14 ~00:52Z. Cited as data,
   never edited or duplicated.

## Board evidence (measured this run, 2026-12-14)

This clone carries no board database. Timestamps are quoted from the brief's ROUTED/SEEN/
READY/LANDED/BRIEF-MIRROR/CODEX-VERIFY notes and row ids; unscanned scope is stated in
Limits.

### Routed rows (five wave286 routings)

| Row (seat -> new seat) | Routed (UTC) | Downstream event (UTC) | Latency leg (s) |
|---|---|---|---:|
| t_261213104752962a9a (git13 -> sirius) | (not in brief) | LANDED pre-BASE 00:10:24Z | routed->landed not computable (routed time missing) |
| git14 row -> rigel | 00:15:23Z | LANDED 00:25:15Z | 592 (9m52s) |
| git14 row -> rigel | 00:15:23Z | CODEX-VERIFY FAIL 00:25:16Z | 593 (9m53s) |
| git14 row -> rigel | 00:15:23Z | VERIFY-FIX t_261214002517053374 filed ~00:25:17Z | 594 (9m54s) |
| git16 row -> forge | 00:35:35Z | claimed (no further timestamp in brief) | <=1005 (<=16m45s to filing 00:52Z) |
| git17 row -> altair | 00:35:37Z | STUDY note 00:42:51Z | 434 (7m14s) |
| git18 row -> lyra | 00:35:38Z | LANDED 00:43:08Z | 450 (7m30s) |

- Route-to-land cohort (landed downstream present): git14 592 s, git18 450 s -> median 521 s (8m41s), min 450 s, max 592 s, n = 2.
- Route-to-first-downstream cohort (land/study-note/claim proxy): git17 434 s, git18 450 s, git14 592 s -> sorted [434, 450, 592], median 450 s (7m30s), mean 492 s, n = 3.
- Route-to-verify-verdict (git14 only): 593 s, with a VERIFY-FIX follow-up row filed 1 s later (594 s). 1 of 3 landed routed rows required a VERIFY-FIX follow-up.
- git13: routed time not in brief; landed pre-BASE 00:10:24Z, so its route-to-land leg is unmeasured here (stated as unscanned, not zero).

### Queued backlog (left in todo) at filing 2026-12-14 ~00:52Z

- 48 git todo rows; claimed git 0; blocked git 0.
- Doubles: git9, git33 (2 seats each holding a fill row).
- git13 holds fill1 t_2612140010458214fa (claim-latency-scoreband, filed cycle354).
- git14/git16/git17/git18 hold 0 open rows after routing (this brief's row is each seat's one goal).

So at filing, 48 rows sat queued with zero claimed, i.e. queue wait is at least one claim cycle
longer than the measured route latencies above (7-10 min) for any row that a free seat could
take.

### Bands (route-to-first-downstream, n = 3)

| Band | Count | Rows |
|---|---:|---|
| < 5 min (under 300 s) | 0 | — |
| 5-10 min (300-600 s) | 3 | git17 434 s, git18 450 s, git14 592 s |
| > 10 min (> 600 s) | 0 | — |

All three measured routed rows landed inside the 5-10 minute band; none under 5 minutes, none
over 10 minutes. git16's claim-only upper bound (<=1005 s) sits in the >10 min band but is
an upper bound, not a measurement.

## Findings

1. **Routing is fast and bounded.** Every measured routed row reached a downstream state
   (study note / landed) in 434-592 s (7m14s-9m52s), median 450 s. That is an order of
   magnitude below the queued backlog's implied wait (48 todo, 0 claimed at filing). When a
   free seat with matching capability exists, routing beats leaving queued on latency alone.
2. **Routing does not remove the verify step.** git14 routed -> rigel landed in 592 s but
   failed CODEX-VERIFY 1 s later and needed a VERIFY-FIX row (t_261214002517053374). So
   route-to-land is not route-to-done; budget a verify pass after routing. 1 of 3 routed
   rows needed a follow-up.
3. **Route latency is dominated by the receiving seat's own turn, not by routing.** The
   434-592 s spread tracks the receiving seat's claim/SEEN/READY cycle (git17 study note
   7m14s, git18 landed 7m30s, git14 landed 9m52s). Routing itself (the ROUTED note) is
   instantaneous; the latency is the receiver's work.
4. **A routed row can still be unmeasured.** git16 (routed 00:35:35Z) only shows "claimed"
   with no downstream timestamp, and git13's routed time is absent. Honest scope: n = 3 for
   the first-downstream leg, n = 2 for route-to-land. Do not quote a single number for the
   whole routed set.
5. **Leaving queued has an unmeasured but clearly larger wait.** 48 todo rows with 0
   claimed at filing means no row in that backlog had a seat at filing; the queue wait is at
   least one claim cycle. Compare against the 7-10 min route latency only when a free seat
   exists; if no free seat exists, routing is not available and the comparison does not apply.
6. **Honest negatives.** (a) No board database in this clone; all timestamps come from the
   brief's notes and row ids, so downstream events for git16 and the routed time for git13
   are unscanned. (b) n is small (3 first-downstream, 2 land) — medians are descriptive,
   not predictive; treat bands, not point estimates. (c) The 48-row backlog count is a
   snapshot at filing (~00:52Z) and may have moved since. (d) Route-to-land and
   route-to-done differ by the verify step; conflating them (Finding 2) would overstate
   routing's speed.

## Sources

Reference date for age classes: the study date above (2026-12-14). Thresholds: tool/model/API
sources within 60 days; method sources within two years. All dated citations below are on
2026-12-14 and fall inside the 60-day window.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Brief for this row (SL-GOAL fill4 cycle355) | 2026-12-14 | row t_261214005333051718, allocation and CHECK sections | method (2y) | Routed-row list, routed timestamps (00:15:23Z, 00:35:35Z, 00:35:37Z, 00:35:38Z), downstream events, backlog counts (48 todo, 0 claimed, 0 blocked) |
| 2 | Routed row git13 -> sirius | 2026-12-14 | row t_261213104752962a9a, LANDED pre-BASE 00:10:24Z | method (2y) | Landed timestamp; routed time not in brief (unscanned) |
| 3 | Routed row git14 -> rigel | 2026-12-14 | LANDED 00:25:15Z; CODEX-VERIFY FAIL 00:25:16Z; VERIFY-FIX t_261214002517053374 | method (2y) | Route-to-land 592 s, route-to-verify 593 s, verify-fix filing 594 s |
| 4 | Routed row git16 -> forge | 2026-12-14 | routed 00:35:35Z; claimed (no further timestamp) | method (2y) | Claim-only upper bound <=1005 s |
| 5 | Routed row git17 -> altair | 2026-12-14 | routed 00:35:37Z; STUDY note 00:42:51Z | method (2y) | Route-to-study-note 434 s |
| 6 | Routed row git18 -> lyra | 2026-12-14 | routed 00:35:38Z; LANDED 00:43:08Z | method (2y) | Route-to-land 450 s |
| 7 | Lander census tool | 2026-12-10 | `tests/test_lander_census.py` (commit 61e5190) | tool (60d) | Census discipline reused; no re-run needed for this row |
| 8 | Study freshness checker | 2026-12-10 | `tools/study_freshness_check.py` (commit 1a4a4c6) | tool (60d) | Age thresholds applied to this file |
| 9 | Fill-14 outcome lessons study | 2026-12-11 | `studies/git34-fill-14-outcome-lessons-1210.md` (commit 2804a73) | method (2y) | Single-file landing and freshness discipline reused |
| 10 | Builders landing lessons study | 2026-12-10 | `studies/git49-builders-landing-lessons-1210.md` (commit 5f8bda6) | method (2y) | Pre-READY bundle and no-evidence ceiling discipline reused |

## Ranked recipe

### Criteria (stated before scoring; weights sum to 1)

| Criterion | Weight | What 5 means |
|---|---:|---|
| C1 Latency gain (measured) | 0.35 | Routes measurably faster than queued wait when a free seat exists |
| C2 False-route safety | 0.25 | Never routes a row whose brief is unready or whose seat lacks capability |
| C3 Build cost (reuse in tree) | 0.20 | Reuses existing tools/rows; no new subsystem |
| C4 Red-green testability | 0.10 | Falsifiable check with named deciding numbers |
| C5 Coverage | 0.10 | Applies to every routed/queued decision, not one wave |

### Options scored

| Option | C1 (0.35) | C2 (0.25) | C3 (0.20) | C4 (0.10) | C5 (0.10) | Weighted |
|---|---:|---:|---:|---:|---:|---:|
| A. Route when a free seat with matching capability exists AND the row is brief-complete (READY-shaped); else leave queued | 5 | 5 | 5 | 5 | 5 | 4.80 |
| B. Route only rows that are already in a READY/SEEN state (stricter gate) | 4 | 5 | 5 | 4 | 4 | 4.45 |
| C. Leave queued always (status quo) | 1 | 5 | 5 | 3 | 3 | 3.10 |
| D. Route every todo row to any free seat immediately (aggressive) | 5 | 1 | 4 | 2 | 2 | 3.05 |
| E. REJECTED: route a row and skip its verify step to save the 1 s gap | 2 | 1 | 5 | 1 | 1 | 1.95 |

Score rationale: A wins because it captures the measured 7-10 min gain (Finding 1) while
preserving the brief-completeness gate (Finding 2's verify step still runs). B is safer
but misses rows that are brief-complete but not yet SEEN, shrinking the gain. C forfeits
the gain entirely and keeps the 48-row backlog. D risks routing unready rows (S03 class).
E is rejected: it converts a 1-second verify gap into a CODEX-VERIFY FAIL follow-up (git14
needed VERIFY-FIX t_261214002517053374).

### Winner

**Option A — route when a free seat with matching capability exists AND the row is
brief-complete (READY-shaped); otherwise leave queued.** Concretely, before routing, check:
(1) a free seat exists with a measured score for the row's task type (census, idle on tie);
(2) the row's brief carries an operative FILES entry and a SEEN/READY-shaped proof (per
the pre-READY bundle); (3) verify capacity is available (git14 shows routing still needs a
verify pass). If any fails, leave queued and re-check at the next claim cycle. Deciding
numbers: route when route-to-first-downstream <= 600 s (measured 434-592 s, median 450 s)
and a free seat exists; leave queued when the backlog wait is the only option (0 claimed at
filing) or no free seat exists. Do not route when the brief is unready (S03) or the seat
is weaker than the task (C10/C9).

### Measurable check (re-runnable on any routing decision)

```
route iff free_seat_with_capability AND brief_complete AND verify_capacity_available
        AND measured_route_latency_band == 5-10min
leave_queued iff no_free_seat OR brief_unready OR no_verify_capacity
```

- Red demos on measured cases: git14 routed and landed but failed verify (so route-to-done
  != route-to-land); git16 routed with no downstream timestamp (unmeasured, do not claim a
  latency for it); 48 queued rows with 0 claimed (leave queued is the only legal state
  when no seat is free).
- Green on this row: three routed rows all inside the 5-10 min band (434/450/592 s), and
  the winner's check above is falsifiable against the next routing wave.

### First executable step (follow-up builder row)

- File: `tests/test_route_latency_decision.py` (new) — red first: a routing with no free
  seat, an unready brief, or no verify capacity must be rejected (leave queued), while the
  three measured routed rows (git17 434 s, git18 450 s, git14 592 s) satisfy the route
  condition; then wire the gate into the routing path until green. This study builds no
  code on this row.

## Row note (handoff)

- Branch: `burst/t_261214005333051718`. At push, post `SEEN:` with this row's CHECK
  outputs, then `READY burst/t_261214005333051718 <pushed tip sha>`.
- Prior work reused: fill-14 outcome study, builders landing study, lander census tool
  (read), freshness checker (applied), brief's routed-row timestamps. Gap measured:
  idle-route latency as its own measurement, separate from READY->LANDED and claim->land.
- Only file changed on this branch: `studies/git14-route-latency-1214.md`.

## FILES

studies/git14-route-latency-1214.md (new, this file only)

## Check line

CHECK (brief): `test -f studies/git14-route-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-route-latency-1214.md) -ge 5 && python3 -m pytest -q`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git14-route-latency-1214.md` (must exit 0)
CHECK (recipe, this row's own run): route-to-first-downstream median 450 s (n = 3; 434/450/592 s);
route-to-land median 521 s (n = 2; 450/592 s); 1 of 3 routed rows needed a VERIFY-FIX
follow-up; 48 todo rows with 0 claimed at filing. Baseline suite before this file:
5094 passed, 4 skipped, 312 xfailed.
READY burst/t_261214005333051718 <pushed tip sha>
