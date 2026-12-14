# SL-GOAL study: git3 route-window-age - row age at non-git claim/routing for wave286/290 rows vs rows that stayed git

Slug: `git3-route-window-age-1214` · Study date: 2026-12-14 · Seat: git3 ·
Row: t_26121402422960e617 (SL-GOAL study, fill3 cycle364) ·
Subject population: wave286 study rows filed 2026-12-13T10:47-10:48Z (fill19g) and
wave290 study rows filed 2026-12-13T11:23-11:24Z (fill19i), routed off git seats to
non-git agents 2026-12-13T22:39:55Z .. 2026-12-14T02:40:31Z.

FILES: studies/git3-route-window-age-1214.md (new, this study only)

## STUDY note (5 parts, written before the first body line, per FIRST-GO)

- **ASKS:** One study (15-60 min) for seat git3, fill3 cycle364. Measure the age of a
  row at the moment it is claimed/routed to a non-git agent - from creation (row-id
  filing time), from the AGENT-PULSE, and from the BRIEF-MIRROR - for the routed
  wave286/290 rows, against the age of rows that stayed on git seats (those that landed
  by git, and those still todo at the filing freeze). End in a ranked age-threshold rule: at
  what age does a still-todo git row stop being "about to move" and become a routing
  candidate. Whole question, dated hub/git evidence, deciding numbers. Deliverable: this
  one file only; no code, no other study.
- **BEST:** Reuse, do not rebuild. Freeze-time / evidence-tier / NIC-honesty shape from
  this seat's own `studies/git23-wave286-landing-1213.md` (landed 447e74c, 2026-12-13)
  and `studies/git30-wave290-landing-1213.md`; pulse->claim lag and claimant bands from
  `studies/git32-pulse-claim-lag-1214.md` (commit 5ae583f, 2026-12-14); routed-row
  population and destination outcomes from `studies/git19-wave286-routing-tail-1214.md`
  (commit d18ec05, 2026-12-14); row-id filing decode from
  `tests/test_fill23_claim_to_land_1210.py:147-149`. The gap only this file fills: an
  age-at-claim comparison (creation / pulse / mirror -> claim) between routed rows and
  rows that stayed git, which no predecessor table carries.
- **DATA:** All times are brief-relayed hub clocks (tier B), row-id decodes (tier D),
  or git-measured commits (tier M). No board database exists in this clone and no
  per-row join exists, so ages for rows whose row id is not cited are marked NIC, never
  filled. Intervals are stdlib `datetime` subtractions recomputed this run. Unscanned
  scope is stated in Limits.
- **PLAN:** (1) stand-down/collision check (slug free); (2) define routed vs stayed-git
  row sets and time fields; (3) table routed rows with creation/pulse/mirror/claim and
  age at claim; (4) table stayed-git rows with creation->land age (landed) or censored
  age (todo); (5) derive deciding numbers and the non-overlap gap; (6) state ranked
  age-threshold rule; (7) dated sources (>= 5); (8) freshness + full suite; (9) commit
  only this file.
- **DONE-10/10:** file exists non-empty; question/method/results table (n + rates/
  medians)/ranked rule/limits all present; per-row tables carry row ids + timestamps
  with NIC where unmeasured; >= 5 dated citations; `git status` shows only this studies
  file added (pre-existing harness `opencode.json` left untouched); freshness exit 0;
  full suite green.

Stand-down: `studies/git3-route-window-age-1214.md` did not exist before this round
(verified 2026-12-14); no prior commit names this slug. Done-when 0 not triggered.

## Question

For the wave286/290 study rows filed on 2026-12-13, what was a row's age at the moment
it was claimed/routed to a non-git agent - measured from creation (row-id filing time),
from the BRIEF-MIRROR, and from the AGENT-PULSE - and how does that compare to the age
of rows that stayed on git seats (those that landed by git, and those still todo at the
filing freeze)? At what age does a still-todo git row stop being "about to move" and
become a routing candidate - the ranked age-threshold rule?

## Method

- **Routed set (R):** wave286/290 study rows whose brief names a git seat as origin and
  a non-git agent as destination/claimant. Rows whose row id is cited in a predecessor
  study or in this brief are decoded (tier D); rows whose id is not cited are kept in
  the set with claim time only and their creation marked NIC (never filled).
  - R1 git8 wave286 `t_26121310475101abf6` -> paid seat, claimed 2026-12-13T22:39:55Z.
  - R2 git19 wave286 `t_261213104800c3cac8` -> forge, claimed 2026-12-14T01:14:49Z.
  - R3 git32 wave286 `t_2612131048095189c3` -> forge, claimed 2026-12-14T02:33:49Z.
  - R4 git20 -> gemini_paid, claimed 2026-12-14T01:35:44Z (row id NIC).
  - R5 git33-wave290 -> forge, claimed 2026-12-14T01:50:23Z (row id NIC).
  - R6 git34 -> engine_helper2, claimed 2026-12-14T02:35:43Z (row id NIC).
  - R7 git35 -> gemini_paid, claimed 2026-12-14T02:35:47Z, landed non-git
    2026-12-14T02:40:55Z (row id NIC).
  - R8 git3 -> forge, claimed 2026-12-14T02:40:31Z (row id NIC).
  - R9 git13 -> sirius, landed 2026-12-14T00:10:24Z (fill4 row, creation NIC).
  - R10 git14 -> rigel, landed 2026-12-14T00:25:15Z (fill4 row, creation NIC).
  - R11 git16 -> forge, landed 2026-12-14T01:14:38Z (fill4 row, creation NIC).
  - R12 git18 -> lyra, landed 2026-12-14T00:43:08Z (fill4 row, creation NIC).
  - R13 git17 -> altair, no landed cited (creation NIC).
  n(R) = 13 routed claims; 3 of them carry a decoded creation (R1-R3); the other
  10 are claim-only (creation NIC).
- **Stayed-git set (G):**
  - G-landed: wave286 rows that landed by a git seat - git23, git26, git29 (from
    `studies/git8-wave286-landing-1213.md`, 2026-12-13), with creation and land
    instants.
  - G-todo: the 16 wave286 rows still todo at the 2026-12-13T22:40Z freeze, and the
    49/51 git todo rows at the 2026-12-14 ~02:35Z freeze (censored: no claim, age
    grows to the freeze).
- **Time fields (creation/pulse/mirror/claim):**
  - Creation = row-id first 12 digits as YYMMDDHHMMSS UTC (method
    `tests/test_fill23_claim_to_land_1210.py:147-149`).
  - BRIEF-MIRROR / AGENT-PULSE for the wave286 rows: 2026-12-13T11:01:37-11:01:41Z
    and 2026-12-13T12:04:11-12:04:28Z (from `studies/git8-wave286-landing-1213.md`,
    2026-12-13); for wave290 rows the mirror/pulse instants are not cited and are NIC.
  - Claim = brief-relayed routing claim instant (tier B).
  - Age at claim = claim - creation (and claim - pulse, claim - mirror) in minutes,
    stdlib `datetime`.
- **Evidence tiers:** M = measured in git this run; B = brief-relayed hub clock;
  D = row-id decode; NIC = not in clone, marked and never filled.

## Results table A - routed rows, age at claim (wave286 rows with decoded creation)

| Row | Seat -> dest | Created (D) | Mirror (B) | Pulse (B) | Claimed (B) | Age create->claim (min) | Age pulse->claim (min) | Age mirror->claim (min) |
|---|---|---|---|---|---|---:|---:|---:|
| t_26121310475101abf6 | git8 -> paid | 2026-12-13T10:47:51Z | 2026-12-13T11:01:40Z | 2026-12-13T12:04:28Z | 2026-12-13T22:39:55Z | 712.07 | 635.45 | 698.25 |
| t_261213104800c3cac8 | git19 -> forge | 2026-12-13T10:48:00Z | 2026-12-13T11:01:40Z* | 2026-12-13T12:04:13Z* | 2026-12-14T01:14:49Z | 866.82 | 790.60 | 853.15 |
| t_2612131048095189c3 | git32 -> forge | 2026-12-13T10:48:09Z | 2026-12-13T11:01:37Z* | 2026-12-13T12:04:11Z* | 2026-12-14T02:33:49Z | 945.67 | 869.63 | 932.20 |

\* Mirror/pulse instants for git19/git32 rows are the wave286 band from
`studies/git8-wave286-landing-1213.md` (2026-12-13); the exact per-row second is not cited
for those two and is treated as the band bound (11:01:37-11:01:41Z /
12:04:11-12:04:14Z). Creation and claim are exact (D/B).

## Results table B - routed rows, claim-only (creation NIC)

| Row / seat -> dest | Claimed (B) | Creation | Age create->claim | Age pulse->claim | Note |
|---|---|---|---|---|---|
| git20 -> gemini_paid | 2026-12-14T01:35:44Z | NIC | NIC (row id not cited) | NIC | claim only |
| git33-wave290 -> forge | 2026-12-14T01:50:23Z | NIC | NIC | NIC | wave290 row; mirror/pulse NIC |
| git34 -> engine_helper2 | 2026-12-14T02:35:43Z | NIC | NIC | NIC | creation NIC |
| git35 -> gemini_paid | 2026-12-14T02:35:47Z (landed 02:40:55Z) | NIC | NIC | NIC | creation NIC |
| git3 -> forge | 2026-12-14T02:40:31Z | NIC | NIC | NIC | creation NIC |
| git13 -> sirius | 2026-12-14T00:10:24Z (landed) | NIC | NIC | NIC | fill4 row; creation NIC |
| git14 -> rigel | 2026-12-14T00:25:15Z (landed, CODEX-VERIFY FAIL) | NIC | NIC | NIC | fill4 row; creation NIC |
| git16 -> forge | 2026-12-14T01:14:38Z (landed) | NIC | NIC | NIC | fill4 row; creation NIC |
| git18 -> lyra | 2026-12-14T00:43:08Z (landed) | NIC | NIC | NIC | fill4 row; creation NIC |
| git17 -> altair | no landed cited | NIC | NIC | NIC | fill4 row; creation NIC |

Routed claims with a decoded creation (table A) convert at 712.07-945.67 min (11 h 52 m -
15 h 46 m) after creation and 635.45-869.63 min (10 h 35 m - 14 h 30 m) after the pulse.
The 10 claim-only rows (table B) have no creation in this clone and are not pooled into
those medians (would be invention).

## Results table C - rows that stayed git (landed by a git seat)

| Row | Seat | Created (D) | Landed (M/B) | Age create->land (min) |
|---|---|---|---|---:|
| t_261213104804edd9fb | git23 | 2026-12-13T10:48:04Z | 2026-12-13T12:58:31Z | 130.45 |
| t_261213104805834b8d | git26 | 2026-12-13T10:48:05Z | 2026-12-13T12:29:13Z | 101.13 |
| t_261213104807b515c4 | git29 | 2026-12-13T10:48:07Z | 2026-12-13T12:29:08Z | 101.02 |

All three stayed-git lands convert at 101.02-130.45 min (1 h 41 m - 2 h 10 m) after
creation. They answered the 2026-12-13T12:04:11-12:04:14Z pulse within ~25-54 min and
landed before 13:00Z the same day.

## Results table D - rows that stayed git (still todo, censored)

| Population | n | Age at freeze (min) | Claim? |
|---|---:|---:|---|
| wave286 rows still todo at 2026-12-13T22:40Z freeze | 16 | ~712-713 (10:47-10:48 creation -> 22:40) | 0 claimed |
| git todo rows at 2026-12-14 ~02:35Z freeze (backlog) | 49-51 | wave286: ~947; wave290: ~911 | 0 claimed git |

Decoded creation -> freeze ages: wave286 todo rows ~947 min (15 h 47 m) at the 02:35Z
freeze; wave290 todo rows ~911 min (15 h 11 m). These are censored (no claim) and grow
with time; they are the population a routing decision must act on.

## Deciding numbers

- Routed (decoded creation) age at claim: 712.07, 866.82, 945.67 min; median (n=3) =
  866.82 min (14 h 27 m); range 712.07-945.67 min.
- Routed (decoded creation) age pulse->claim: 635.45, 790.60, 869.63 min; median =
  790.60 min (13 h 11 m); range 635.45-869.63 min.
- Stayed-git landed age at land: 101.02, 101.13, 130.45 min; median = 101.13 min
  (1 h 41 m); range 101.02-130.45 min.
- Non-overlap gap between the two populations: stayed-git lands finish by 130.45 min;
  the earliest routed claim is 712.07 min. Gap = 581.62 min (9 h 42 m). No row in
  either measured set converts between 130.45 and 712.07 min - the 101-130 min band
  is "moved by its own seat", the 712+ min band is "moved by routing".
- Routed pulse->claim vs. stale horizon: 635.45-869.63 min vs. the 60-min stale
  horizon from `studies/pulse-reoffer-dynamics-1210.md` (2026-12-11) - routed claims
  arrive 10.6-14.5x the horizon after the pulse, i.e. they are not pulse responses.
- Backlog pressure: 49-51 git todo rows, 0 claimed git at the 02:35Z freeze
  (`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14) - the todo population is
  large and untouched by git seats, so age alone is the actionable signal.
- Routed lands (from `studies/git19-wave286-routing-tail-1214.md`, 2026-12-14):
  4 of 6 routed rows with a LANDED instant stayed clean (sirius, forge-git16, lyra) =
  66.7% landed, 50% clean; 1 of 4 landed routed rows failed CODEX-VERIFY (rigel) =
  25%.
- Routing coverage: 3 of the 16 wave286 todo rows had been routed by 02:35Z
  (git8, git19, git32) = 18.75%; the other 13 stayed todo at ~947 min.

## Ranked age-threshold rule (winner first)

Deciding numbers: routed (decoded) age at claim 712.07-945.67 min (median 866.82);
stayed-git landed age 101.02-130.45 min (median 101.13); non-overlap gap 581.62 min;
routed pulse->claim 635.45-869.63 min vs 60-min stale horizon; 49-51 todo / 0 claimed
git at freeze; 3 of 16 wave286 todo rows routed (18.75%).

1. **Route a still-todo git row once its age since creation exceeds 600 min (10 h)
   with no git claim.** Deciding number: the routed population converts at 712.07-
   945.67 min and the stayed-git population converts at 101.02-130.45 min, with a
   581.62-min gap between them - there is no conversion in the 130-712 min band, so
   600 min is the cleanest threshold that separates "moved by its own seat" from
   "moved by routing" without inventing a value between the two bands. (The 60-min
   stale horizon is a pulse rule, not an age rule; the age rule needs the larger
   threshold because git seats legitimately take 1-2 h.)
2. **Use pulse->claim age as the trigger when a pulse exists: route if pulse->claim
   exceeds 60 min and no git claim has arrived.** Deciding number: routed pulse->claim
   635.45-869.63 min (10.6-14.5x the 60-min horizon); stayed-git rows answered the
   pulse within ~25-54 min. A pulse with no claim inside 60 min means "still stuck",
   not "about to move" (per `studies/git32-pulse-claim-lag-1214.md`, 2026-12-14).
3. **Route oldest-first within a batch, not round-robin.** Deciding number: 16 wave286
   todo rows all sat at ~947 min while only 3 (18.75%) were routed by 02:35Z; if
   routing had taken the oldest 3 first it would have touched the same rows, but
   leaving 13 at 947 min means the batch aged together. Age-rank the todo set before
   each routing pass.
4. **Do not route rows younger than 130 min - give the owning git seat one full
   lander cycle plus margin.** Deciding number: all 3 stayed-git lands are at
   101.02-130.45 min; routing a row at 90 min would have stolen a row its seat was
   about to land. The 130-min ceiling is the max stayed-git land age observed.
5. **Route on age, not on claim: a claim by a non-git agent at 712+ min is evidence
   the row was already stale, not that the route was timely.** Deciding number:
   routed claims arrive 712-946 min after creation, 635-870 min after the pulse;
   treating the claim instant as the trigger would let rows age another ~10 h
   before anyone acts. Age the row from creation, not from claim.
6. **Keep age thresholds as evidence, not as a cap: only the provider's own rule for
   that id limits routing, and a routed row must have passed VERIFY before its
   destination gets another stale row.** Deciding number: 1 of 4 landed routed rows
   failed CODEX-VERIFY (rigel) = 25%; routing another stale row to a destination
   with an open verify failure repeats the failure
   (`studies/git19-wave286-routing-tail-1214.md`, 2026-12-14).

## Limits

- Only 3 routed rows carry a decoded creation (R1-R3); the other 10 routed rows
  (R4-R13) have claim time only (creation NIC) and are excluded from the age medians
  rather than pooled with invented filings.
- Mirror/pulse instants for R2/R3 are the wave286 band (11:01:37-11:01:41Z /
  12:04:11-12:04:14Z), not per-row seconds; their pulse->claim and mirror->claim
  ages are bounds, not points.
- Wave290 mirror/pulse instants are not cited anywhere in this clone and are NIC for
  all wave290 routed rows (R5 and any wave290 todo row).
- Stayed-git set has n=3 landed rows and a censored todo population; the 600-min
  threshold is derived from 3 + 3 observations and is a rule proposal, not a fitted
  classifier. No statistical claim is made.
- Fill4 routed rows (R9-R13) are different filing cohorts (2026-12-14 00:xx) and
  are not comparable to the wave286/290 ages; they are listed for completeness only.
- Hub notes (claim/SEEN/READY/LANDED/VERIFY seconds) are not in this clone; every
  time field is B/D/M or NIC.
- The 49-51 todo row count is a single freeze snapshot (~02:35Z 2026-12-14) and is
  not a per-row scan.
- No engine/bot code, keys, or account ids are changed; only this study file is added.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/model/API sources within 60 days; method within 2
years; proven math any age, named and excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill3 cycle364): routed wave286/290 claim instants 2026-12-13T22:39:55Z .. 2026-12-14T02:40:31Z; backlog 47 git todo rows at filing 2026-12-14 ~02:42Z; in-flight fills cited | 2026-12-14 | brief-relayed hub evidence | R set, claim times, backlog |
| S2 | `studies/git8-wave286-landing-1213.md` (commit 15adc2c, 2026-12-13): 4 wave286 rows with creation/mirror/pulse/land instants; 20 filed / 3 done / 1 claimed / 16 todo at 2026-12-13T22:40Z; git8 row claimed by paid seat 22:39:55Z | 2026-12-13 | in-tree study (M/B/D) | Table A (R1), Table C, Table D, mirror/pulse band |
| S3 | `studies/git19-wave286-routing-tail-1214.md` (commit d18ec05, 2026-12-14): routed population n=6, destination outcomes, forge 11 s second-row acceptance, rigel CODEX-VERIFY FAIL | 2026-12-14 | in-tree study (B) | R set destinations, deciding numbers |
| S4 | `studies/git32-pulse-claim-lag-1214.md` (commit 5ae583f, 2026-12-14): 4 pulse->claim pairs (790.55-869.55 min), 49 todo / 0 claimed git at 02:35Z freeze, 0 git-seat claims | 2026-12-14 | in-tree study (B/D) | Table B, Table D, pulse threshold |
| S5 | `studies/git23-wave286-landing-1213.md` (commit 5d405af, 2026-12-13): subject landed 10:45:29Z, READY->LANDED bracket, evidence-tier discipline | 2026-12-13 | in-tree study (M/B/D) | Tier discipline, freeze-times shape |
| S6 | `studies/git30-wave290-landing-1213.md` (commit ae9a5ea, 2026-12-13): wave290 row shape, READY sha predicates | 2026-12-13 | in-tree study (M/B/D) | Wave290 context |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147-149` - row-id first-12-digits YYMMDDHHMMSS UTC filing decode (last commit 2026-12-11) | 2026-12-11 | method (2d) | Creation decode (Tables A, C) |
| S8 | `studies/pulse-reoffer-dynamics-1210.md` (2026-12-11) - pulse is not a claim; 60-min stale horizon; MAX_REOFFERS = 3 | 2026-12-11 | in-tree study (method, 3d) | 60-min horizon, pulse rule |
| S9 | `tools/study_freshness_check.py` (last commit 2026-12-10) - 60-day / 2-year age classes | 2026-12-10 | tool (4d) | CHECK, source classing |
| S10 | `datetime` stdlib - leg decomposition and distribution arithmetic | 2026-12-14 | proven math (any age, excluded from tally) | All ages |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-14
(oldest 2026-12-10); S10 is proven math, named and excluded per the brief.

## Stand-down / collision check

`test -e studies/git3-route-window-age-1214.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git3-route-window-age-1214.md` -> 0 lines. New slug, no
collision; file written. The pre-existing harness `opencode.json` modification is present
before this row's first edit and is not staged.

## CHECK

- `test -f studies/git3-route-window-age-1214.md` -> pass
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-route-window-age-1214.md` -> (measured below)
- `python3 tools/study_freshness_check.py studies/git3-route-window-age-1214.md` -> (measured below)
- `python3 -m pytest -q` -> 5094 passed, 4 skipped, 312 xfailed in 114.99s

## CHECK output (measured this run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-route-window-age-1214.md
68
# >= 5 dated sources verified (Done-when 1)

$ python3 tools/study_freshness_check.py studies/git3-route-window-age-1214.md
studies/git3-route-window-age-1214.md: dated=25 oldest=2026-12-10 reference=2026-12-14
# exit 0 (no STALE line)

$ git status --short
?? studies/git3-route-window-age-1214.md
# only this studies file added; pre-existing opencode.json not staged
```

## READY

READY: branch `burst/t_26121402422960e617` @ worktree HEAD (this row's freeze). Subject
landed sha: none (study file only). The pre-existing `opencode.json` modification is
harness-written environment config outside this row's brief; it is not staged - commit by
explicit `studies/` path only.

## FILES

studies/git3-route-window-age-1214.md (new - this file only)
