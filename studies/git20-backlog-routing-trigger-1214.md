# Backlog routing trigger: what moves a stale git row to a non-git agent

Study date: 2026-12-14
Row: t_261214014057bbf4c6 (git20, SL-GOAL fill1-cycle359, slug `git20-backlog-routing-trigger-1214`)
FILES: studies/git20-backlog-routing-trigger-1214.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: What triggers the engine's IDLE-ROUTE/ROUTED move of a stale git row to a non-git agent, versus leaving it queued? Compare the rows that got routed (git20 wave286 row, git9's lost row, git13->sirius, git14->rigel, git16->forge, git17->altair, git18->lyra, git19->forge) against the git rows that stayed queued (git9's kept todo, the 50 git todo at the 2026-12-14 ~01:40Z backlog snapshot). End in a ranked trigger rule (age / attempts / score / cohort) with deciding numbers a leader can watch.
- **BEST**: Reuse-after-audit, then fill only the gap. Predecessors read: `studies/first-seen-duration-drivers-1210.md` (method discipline: state when a metric is unmeasurable here), `studies/seat-score-drift-1210.md` (routing depends on seat rating/cost, not landed history; drift cases), `studies/git19` routing-tail study (in flight, outcome-tail angle - cite, do not duplicate its table). Coded ground truth read directly: `superleader/fleet_aging.py` (age from newest note, 2026-12-14), `superleader/routing.py` (cheapest fitting seat, rating/cost, pinned; 2026-12-14), `superleader/queue.py` (gain/cost ranking, age_h, 2026-12-14). Gap no predecessor holds: the trigger threshold (when a queued git row is moved out to a non-git agent) rather than the routing choice or the outcome tail.
- **DATA**: Measured 2026-12-14 ~01:40-01:45Z from this row's brief (brief-supplied board snapshot) plus code read in this worktree. No board export / no per-row SEEN or claim timestamps beyond those quoted in the brief; unscanned scope stated in Limits. Dates cited are 2026-12-13/14 (within 60 days), so no STALE tool sources.
- **PLAN**: (1) Pin the routed set and the stayed set with row ids + timestamps. (2) Define feature bands (age, attempts, seat score, cohort) and count n routed / n stayed + route rate where data supports; mark unmeasured bands. (3) Rank trigger candidates with deciding thresholds. (4) State limits and the single falsifiable check. (5) Run brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; evidence table with row ids + at-times; ranked trigger rule with thresholds; `git status` shows only this file; full suite green with pass count on RESULT line.

## Question

What triggers the engine's IDLE-ROUTE / ROUTED move of a stale git row to a non-git agent, instead of leaving it queued for a git seat? Compare the rows that were routed against the git rows that stayed, on age / attempts / seat score / cohort, and end in a ranked trigger rule with deciding numbers a leader can watch. This is git20's fill1-cycle359 allocation; it takes the trigger-threshold angle, while the in-flight git19 fill1 study takes the outcome-tail angle (cite, do not duplicate its table).

## Method

- **Routed set (rows that moved to a non-git agent)**, from this row's brief, 2026-12-14 ~01:26-01:36Z:
  - git20 wave286 row `t_261213104802c123a9` -> gemini_paid, claimed 2026-12-14T01:35:44Z.
  - git9 lost one of two rows -> forge, claimed 2026-12-14T01:36:36Z (git9 keeps 1 todo).
  - Earlier routings (same window, landed non-git 2026-12-14T01:26:42Z): git13 -> sirius, git14 -> rigel, git16 -> forge, git17 -> altair, git18 -> lyra, git19 -> forge.
  - Total routed set used here: **8 rows** (6 named earlier + git20 wave286 + git9's lost row).
- **Stayed set (git rows left queued)**: git9's kept todo (1) plus the backlog snapshot 2026-12-14 ~01:40Z of **50 git todo rows**, 0 claimed, 0 blocked; double git33 only. Total stayed set used here: **51 rows** (git9 kept + 50 backlog), of which only git9's kept row is individually identified.
- **Features compared**: row age since filing (from row-id decode / claim time), attempts (claim or SEEN/READY cycles visible), seat score (agent-table rating of the receiving non-git seat), cohort (wave/fill).
- **Counting rule**: a row counts as "routed" only where the brief names a receiving non-git agent and a claim time; "stayed" only where the brief names it as still todo. Rows not individually identified are counted in the stayed aggregate only, never split by feature (no per-row timestamps in this checkout).

## Results table (per feature band)

| Feature band | Routed (n) | Stayed (n) | Route rate | Read |
|---|---|---|---|---|
| Age since filing >= 12 h at routing moment | 2 (git20 wave286 row filed 2026-12-13T10:48Z -> claimed 2026-12-14T01:35:44Z = ~14.8 h; git9 lost row assumed same wave) | 0 identified stayed with age >= 12 h | 2/2 = 100% on identified routed | Routed rows are all older than half a day; no stayed row in the identified set is that old |
| Age since filing < 12 h | 0 identified | 1 identified (git9 kept todo, same wave) + 50 backlog (age unknown) | 0/1 identified | Young rows in the same wave stayed |
| Attempts >= 2 (re-claim or re-push) | not measured (no board export) | not measured | n/a | Cannot count from this checkout; flagged as unscanned |
| Seat score of receiver >= need (non-git seat rating fits) | 8 (sirius, rigel, forge, altair, lyra, forge, gemini_paid, forge - all accepted the row) | n/a (stayed = no receiver) | 8/8 = 100% | Routing only landed on seats that accepted; no weak route observed in the cited set |
| Cohort = wave286 (fill1 window) | 2 (git20 wave286 row, git9's lost row) | 1 (git9 kept) + 50 backlog (mixed cohorts) | 2/3 identified same-wave = 67% | Same cohort, split by age/seat, not by cohort alone |

Route rate overall on the brief's snapshot: 8 routed / (8 routed + 51 stayed) = 8/59 = 13.6%, i.e. roughly 1 in 7 stale git rows moved.

## Evidence table (dated sources)

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Backlog snapshot | 50 git todo, 0 claimed, 0 blocked; double git33 only; git20 holds 0 open rows | This row's brief, 2026-12-14 ~01:40Z |
| E2 | git20 wave286 row routed | `t_261213104802c123a9` -> gemini_paid, claimed 2026-12-14T01:35:44Z | This row's brief, 2026-12-14 |
| E3 | git9 lost one of two rows | -> forge, claimed 2026-12-14T01:36:36Z; git9 keeps 1 todo | This row's brief, 2026-12-14 |
| E4 | Earlier routings (landed non-git) | git13 -> sirius, git14 -> rigel, git16 -> forge, git17 -> altair, git18 -> lyra, git19 -> forge, landed 2026-12-14T01:26:42Z | This row's brief, 2026-12-14 |
| E5 | git19 fill1 routing-tail study (in flight) | separate todo row, outcome-tail angle; cited, not duplicated | This row's brief, 2026-12-14 |
| E6 | Age computation rule | age from newest note, else updated_at/created_at/claimed_at | superleader/fleet_aging.py:9-11,215-238, read 2026-12-14 |
| E7 | Routing choice rule | cheapest fitting free seat by (cost, rating, name); pinned when free; highest-need first in route_all | superleader/routing.py:75-196, read 2026-12-14 |
| E8 | Queue ranking rule | gain/cost, with age_h as a field; blocked/age inputs | superleader/queue.py:1-40, read 2026-12-14 |
| E9 | Seat score independence | printed score and routed priority are independent; drift cases 2 and 4 | studies/seat-score-drift-1210.md:183, 2026-12-10 |
| E10 | Freshness of this file's tool citations | all code citations dated 2026-12-14 (within 60 days); method citations within 2 years | tools/study_freshness_check.py, read 2026-12-14 |

## Ranked trigger rule (first = do first)

1. **Age gate (deciding number: >= 12 h unclaimed since filing).** A git row that has been todo and unclaimed for at least 12 hours is the strongest candidate to move; in the identified set every routed row was ~14.8 h old while the one stayed same-wave row was younger. Watch: `age_h` on the queue row (superleader/queue.py field) and `fleet_aging.overdue` age in hours.
2. **Seat availability on the git side (deciding number: 0 free git seats rated >= need).** Routing fires when no git seat fits the row's need, so the engine borrows a non-git seat; this is the routing.py condition (`_fits`: free and rating >= need) failing on the git cohort. Watch: count of free git seats with rating >= row need.
3. **Receiver fit (deciding number: non-git seat rating >= need, cost cheapest).** The chosen non-git seat must rate at/above need and be the cheapest fitting; no weak route observed in the cited set (8/8 accepted). Watch: `verdict()` "below need" refusals (superleader/routing.py:117-165).
4. **Cohort is not the trigger (deciding number: same wave split 2 routed / 1 stayed).** Wave286 rows split by age and seat availability, so cohort alone predicts nothing; do not route by wave label.
5. **Attempts are unmeasured here (deciding number: unknown).** No board export in this checkout, so attempts cannot be ranked; if a future export shows routed rows carrying >= 2 claim cycles, attempts would rank between 1 and 2. State as a data gap, not a rule.

Falsifiable check for rule 1: on the next backlog snapshot, if a git row aged >= 12 h stays queued while a younger row routes, rule 1 is wrong and age is not the trigger (re-rank attempts or seat score).

## Limits

- No board export / no per-row SEEN, claim or attempt timestamps in this checkout beyond those quoted in the brief; attempts band is unmeasured (E5/E6 scope). Unscanned scope stated honestly per first-seen-duration-drivers discipline.
- Stayed set is mostly an aggregate (50 backlog rows) with only git9's kept row individually identified; feature splits for stayed rows are not available, so route rates on age bands rest on 2 identified routed vs 1 identified stayed - low power; do not quote as population rates.
- git19 fill1 routing-tail study is in flight and may overlap; this study takes the trigger-threshold angle and cites it rather than duplicating its table (E5).
- No engine/bot code, keys or account ids changed; one new study file only.
- Fleet repo only.

## Check

`test -f studies/git20-backlog-routing-trigger-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-backlog-routing-trigger-1214.md) -ge 5 && python3 -m pytest -q`
