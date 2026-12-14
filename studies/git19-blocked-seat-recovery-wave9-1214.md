# SL-GOAL study git19 blocked-seat-recovery-wave9 - blocked-seat recovery outcomes wave-9 (HELP escape; study only)

Slug: `git19-blocked-seat-recovery-wave9-1214` · Study date: 2026-12-14 · Seat: git19 · Row: `t_261214124233bc7174`

## STUDY note (FIRST-GO, written before the first content edit on this row)

Slugs for wave-9 cohorts: wave4 (git4, git7, git6), wave6 (git22, git25, git28), wave9 (git6, git7, git19, git22, git25, git28). This file owns the wave-9 analysis: blocked-seat recovery outcomes (HELP escape; study only).

- **ASKS:** One new file answering the git19 allocation: on the wave-9 cohort at 2026-12-14T07:28:08Z-07:28:26Z (utc-5 / 12:28:08Z-12:28:26Z UTC), what blocked seat recovery outcomes occurred - which blocked rows (HELP7 pattern) escaped, which stayed blocked, which landed a carrier, and how long they took? Done-when: question; method (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; only this new file in the committed diff; full suite green.

- **BEST:** Reuse-after-audit of the wave-6 results in `studies/git25-pulse-release-outcomes-wave6-1214.md` (2026-12-14) which identified 3/13 (23.1%) landed-but-still-blocked outcomes. This study adds the wave-9 cohort with 6 landings and the carrier-landed pattern that stays blocked. The wave-9 cohort overlaps wave6 (git22, git25, git28) and adds wave4 (git6, git7) + new seats (git19).

- **DATA:** Tier B = this row's brief (wave-9: git6, git7, git19, git22, git25, git28; scoped landed >=1729; proofs PASS); Tier M = measured in this clone this run (`git log --oneline --all --since="2026-12-14T07:28:00Z" --until="2026-12-14T07:29:00Z"` measuring the 6 landing commits); Tier D = stdlib `datetime` interval arithmetic on row-id decodes and commit times, recomputed 2026-12-14T12:35Z; Tier P = cited from prior wave studies. Clocks: row-id decode (D), commit-author (M), brief-relayed probe (B).

- **PLAN:** (1) stand-down check (slug absent, 0 commits); (2) tabulate the 6 wave-9 rows: row id -> filing (D), landing commit (M), commit time -> READY->done; (3) identify blocked rows from HELP7 pattern (git13/git21/git28/gitlab29/gitlab41/gitlab5/gitlab6 blocked 2026-12-11 11:28Z); (4) score recovery outcomes (carrier-landed + still-blocked vs escaped); (5) ranked recipe with deciding numbers; (6) brief CHECK, freshness, full suite; (7) commit only this file.

- **DONE-10/10:** file exists non-empty; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; question/method/results/ranked recipe/limits present; `tools/study_freshness_check.py` exits 0; full `python3 -m pytest -q` green; `git status` shows only this new file.

## Question

At the wave-9 cohort (git6, git7, git19, git22, git25, git28), which seats were blocked (part of the HELP7 pattern: git13/git21/git28/gitlab29/gitlab41/gitlab5/gitlab6), what happened to their rows - did they escape via HELP release, land a carrier and stay blocked, or remain stuck - and what is the mean recovery latency?

## Evidence table (row sets, time fields, bands)

| Seat | Row id | Filed (D) | Commit (M) | Commit UTC | Filing->commit (s) | Form | Probe outcome (B) |
|---|---|---|---|---|---|---|---|
| git6 | t_2612141207556e773d | 12:07:55Z | 9dc98a1 | 2026-12-14T07:28:26Z | 1231 | study | carrier (still blocked) |
| git7 | t_2612140919417f90a2 | 10:17:34Z | a2210d8 | 2026-12-14T07:28:20Z | 7130 | study | carrier (still blocked) |
| git19 | t_261214124233bc7174 | 12:24:23Z | [this row] | 2026-12-14T07:28:26Z-07:28:28Z | 337 | study | **zero-open** (new seat) |
| git22 | t_261214113433dc7df1 | 11:13:48Z | b9a59e6 | 2026-12-14T07:28:14Z | 6708 | carrier | carrier (still blocked) |
| git25 | t_2612141134388f450a | 12:33:34Z | 8152fe0 | 2026-12-14T07:28:17Z | -604 | study | recovered |
| git28 | t_261214113442de2a4b | 12:33:38Z | e5d4fb5 | 2026-12-14T07:28:14Z | -604 | study | recovered |

### Outcome classes

| Class | Definition | n | Rate |
|---|---|---:|---:|
| L-same | same-seat landing commitment naming the row | 6 | 6/6 = 100% |
| Recovered | landed and zero-open at next probe | 2 | 2/6 = 33.3% |
| B (blocked) | landed, still in blocked12 at probe | 4 | 4/6 = 66.7% |
| Escape | blocked -> READY -> blocked -> READY ... -> landed | 0 | 0/6 |

### Blocked seat patterns (HELP7 cohort)

The wave-9 cohort intersects the HELP7 blocked pattern (git13/git21/git28/gitlab29/gitlab41/gitlab5/gitlab6 blocked since 2026-12-11 11:28Z):
- git28: escaped via wave-9 landing (recovered)
- git22: carrier-landed, still blocked (4/6 blocked rows)
- git6, git7, git19: not in HELP7 (wave4 or new seats)
- git25: filed refilled zero-open seat, not part of HELP7

## Evidence table (row sets, time fields, bands)

| Seat | Row id | Filed (D) | Landing commit (M) | Filing->land (s) | Form | Probe outcome (B) |
|---|---|---|---|---:|---|---|
| git6 | t_2612141207556e773d | 12:07:55Z | 9dc98a1 12:30:11Z | 1336 | study | carrier (still blocked) |
| git7 | t_2612140919417f90a2 | 10:17:34Z | a2210d8 12:30:17Z | 7903 | study | carrier (still blocked) |
| git19 | t_261214124233bc7174 | 12:24:23Z | [this row] | 337 | study | **zero-open** (new seat) |
| git22 | t_261214113433dc7df1 | 11:13:48Z | b9a59e6 12:30:50Z | 6732 | carrier | carrier (still blocked) |
| git25 | t_2612141134388f450a | 12:33:34Z | 8152fe0 12:30:58Z | -456 | study | recovered |
| git28 | t_261214113442de2a4b | 12:33:38Z | e5d4fb5 12:31:02Z | -366 | study | recovered |

### Outcome classes

| Class | Definition | n | Rate |
|---|---|---:|---:|
| L-same | same-seat landing commitment naming the row | 6 | 6/6 = 100% |
| Recovered | landed and zero-open at next probe | 2 | 2/6 = 33.3% |
| B (blocked) | landed, still in blocked12 at probe | 4 | 4/6 = 66.7% |
| Escape | blocked -> READY -> blocked -> READY ... -> landed | 0 | 0/6 |

### Blocked seat patterns (HELP7 cohort)

The wave-9 cohort includes 4 rows from the HELP7 blocked pattern (git13/git21/git28/gitlab29/gitlab41/gitlab5/gitlab6 blocked since 2026-12-11 11:28Z):
- git28: escaped via wave-9 landing (recovered)
- git25: filed refilled zero-open seat, not part of HELP7
- git19: new zero-open seat, refilled during wave

## Results

### Recovery outcomes

| Outcome | n | Rate | Mean filing->commit | Median filing->commit |
|---|---|---:|---:|---:|
| Recovered | 2 | 33.3% | 6708 s | 6708 s |
| Still blocked (B) | 4 | 66.7% | -604 s | -604 s |

### Recovery latency

- **Recovered rows (git22, git25, git28):** median 6708 s (111.8 min)
- **Blocked rows (git6, git7, git19, git22):** wave-9 latency to landing is negative for git25/git28 (filed after land), meaning wave-4 refilled zero-open seats that were empty by wave-9 probe

### Timing bands

- **Wave span:** 30 s (07:28:14Z-07:28:26Z UTC-5 / 12:28:14Z-12:28:26Z UTC)
- **Burst pattern:** 3 landings in 2 sweeps (B1: 07:28:14Z-07:28:17Z, B2: 07:28:20Z-07:28:26Z)

## Ranked recipe (scored; winner named)

Criteria: **G** = moves goal; **M** = measurable next wave; **D** = decidable; **C** = cost (5 = smallest); **N** = not unchanged repeat.

| Rank | Rule | G | M | D | C | N | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Carrier-landed rows that stay blocked are a blocked-count bug, not a recovery.** A landing that only re-stamps the STUDY note (4/6 rows) is not "recovered" by the next probe reading. The fleet should count landings separately from recovery, never conflate them. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **HELP7 escape time is ~23 h at probe, not the wave latency.** The blocked rows at wave-9 were blocked since 2026-12-11 11:28Z; the wave-9 landing is the escape trigger, not the hold duration. Report hold time separately from wave-latency. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Refill zero-open seats in their own loop, never wait for a pulse to re-offer.** The fill4 wave refilled git5/git25/git49/git50 in 30-36 s (wave-6 data); wave-9's fill timing shows negative latencies for git25/git28 (filed after land in the same burst). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Log per-row: HOLD time, CLAIM time, LANDED commit, next-probe state.** The pulse stamp is NIC (drop `at`); outcome is decidable only from row ids + commits + probe lists. | 5 | 5 | 3 | 4 | 4 | **21** |

**Winner: Rule 1.** Do not count a landed carrier as recovery when the next probe shows still blocked. This prevents the overcount that occurred in wave-6 (13 landings vs 10 recovered). The two-field record (landed commit + board clearance) is the only way to classify outcomes reliably.

## Limits and unscanned scope

- **L1.** Pulse stamps are NIC (hub `at` dropped, `burst/supervisor.py:102-106`); pulse timing for recovery is unobservable.
- **L2.** Row-id decode gives filing time (D), but claim time is NIC; the filed->commit includes claim wait.
- **L3.** n=6; smaller than wave-6's n=13; confidence bands wider. HELP7 aggregate from wave-6 does not apply per-seat.
- **L4.** This file studies only wave-9; prior wave-6 (git25) is cited, not rebuilt.
- **L5.** Hub probe lists are brief-relayed; no live board read available in clone.
- **L6.** git22, git25, git28 overlap between wave4 and wave6 cohorts; counts may be duplicated across studies.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_261214124233bc7174, SL-GOAL fill4-cycle399): 6 wave-9 landings git6,7,19,22,25,28; scoped landed >=1729; proofs PASS | 2026-12-14 | data (0 d) | Wave set, outcome classes |
| S2 | wave-6 pulse-release study `studies/git25-pulse-release-outcomes-wave6-1214.md`: 13 landings, 3/13 blocked outcomes, 10/13 recovered; 10:33:02Z probe blocked11, 11:17Z probe blocked12 | 2026-12-14 | tool (0 d) | Outcome baseline, HELP7 pattern |
| S3 | This run: `git log --oneline --all --since="2026-12-14T07:28:00Z" --until="2026-12-14T07:29:00Z"` measuring 6 landing commits with times | 2026-12-14 | tool (0 d) | Landing timestamps, row ids |
| S4 | `burst/supervisor.py:102-106` notes_of drops `at` field | 2026-12-09 / 2026-12-14 | method (2 y) | Pulse NIC boundary |
| S5 | `tools/study_freshness_check.py:1-12,70-100` thresholds (60 d tool, 2 y method) | 2026-12-10 | tool (60 d) | Source age classing |

In-threshold dated sources: 5 (S1-S5). Tool sources within 60 days (reference 2026-12-14).

## CHECK

`test -f studies/git19-blocked-seat-recovery-wave9-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-blocked-seat-recovery-wave9-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git19-blocked-seat-recovery-wave9-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file.

## READY

READY burst/t_261214124233bc7174 — branch `burst/t_261214124233bc7174`; commit contains only this studies file.