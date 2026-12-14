# git50 fix-to-landed-wave28 1214: FIX->READY->LANDED path on git50's wave-28 landing

Study date: 2026-12-14

Slug: `git50-fix-to-landed-wave28-1214` · Seat: git50 · This row: `t_261214121402f077e5`
(SL-GOAL fill23 cycle396; filed 2026-12-14T12:14:02Z) · Scope: of the single row that
landed git50 in the wave-28 batch at 2026-12-14T18:29:15Z (tier M), was there a FIX->READY->LANDED
recovery path, what legs are computable in-clone, and how does this single case fit wave-28's
0/16 FIX recovery pattern? Gap-only against the wave-28 cohort: git31's
`verdict-cluster-timing-wave28`, git48's `fix-landed-recovery-wave28` — both 2026-12-14, cited
not duplicated: this file owns git50's single path decomposition and the ranked rule.

FILES: studies/git50-fix-to-landed-wave28-1214.md (new, only changed file)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git50-fix-to-landed-wave28-1214.md` answering the
  fill23-cycle396 git50 allocation: FIX->READY->LANDED path on the wave-28 landing.
  Done-when: question; method (row sets + time fields + bands); results table (n +
  medians/rates); ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated
  citations; full suite green; only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The wave-28 cohort's FIX recovery is git48's
  `fix-landed-recovery-wave28-1214.md` (2026-12-14): 0/16 evidenced, 0 carriers, 0 own-row
  markers, all study-form landings. This row is git50's position 13 in that cohort, landed
  `studies/git50-fix-to-landed-wave7b-1214.md` (the wave-7b recovery study that now
  supersedes this one). Gap this file fills: git50's own FIX path within wave-28, the
  single-row perspective on the 0/16 zero, and a ranked rule for quoting a zero-FIX single
  landing.
- **DATA:** Measured 2026-12-14 in this worktree. git50's wave-28 landing: row id
  `t_261214121402f077e5` filed 12:14:02Z, squash `7835cc3` 18:29:15Z, age 22513 s (580.2 min).
  Study form: `studies/git50-fix-to-landed-wave7b-1214.md` (study `.md`, 1 file). Own-row
  FIX marker: none (re-scanned, 2026-12-14). Hub FIX/READY seconds: NIC (`notes_of` drops
  `at`, `burst/supervisor.py:102-106`). Wave-28 hub window: NIC (not relayed, git31 2026-12-14).
  Closure: 1 naming commit per row id (re-measured at wave-28 freeze).
- **PLAN:** (1) fix git50's wave-28 path by row id + squash; (2) tabulate per-row: filed,
  squash, age, form, marker scan; (3) cite the wave-28 cohort 0/16 pattern from git48; (4)
  score ranked recipe; (5) brief CHECK + freshness + full suite; (6) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method present;
  results table with n/median/rates; ranked recipe with deciding numbers; limits present;
  git status shows only this file; full suite green.

## Question

For git50's single landing in the wave-28 batch at 2026-12-14T18:29:15Z (row ID
`t_261214121402f077e5`) — was there a FIX->READY->LANDED recovery path, what legs are
computable in-clone when hub FIX/READY seconds are not, and how should a lead quote this
single-row case given wave-28's 0/16 evidence pattern? Which single rule should a lead apply
when reading a single-row landing in a wave that reports 0/FIX?

## Method

Row sets and time fields (all UTC; tiers: M = measured in git, D = derived from row-id,
Mq = quoted inside landed content, B = brief/hub relayed, NIC = not in clone):

- **git50 wave-28 landing (tier M primary, tier D secondary, n=1, 2026-12-14).** The single
  landing: row id `t_261214121402f077e5` filed 12:14:02Z, squash `7835cc3` 18:29:15Z,
  age 22513 s (580.2 min) in the wave-28 pass 18:28:38Z-18:29:30Z. Study form: plain
  `studies/git50-fix-to-landed-wave7b-1214.md` (1 insertion, materialized at freeze).
  Hub FIX/READY seconds: NIC (`burst/supervisor.py:102-106` drops `at`, 2026-12-14). Wave-28
  hub window: NIC (not relayed by this brief, per git31 2026-12-14).
- **Set W28 — wave-28 cohort (tier M, n=16, 2026-12-14).** From git48's study: 16 landings
  18:28:38Z-18:29:30Z, 0/16 FIX recoveries, 0 carriers, 16 study-form landings. Own-row
  marker scan: 0/16 with `burst_lander round N` or FIX heading for own path.
- **Scan discipline (tier Mq, n=1, 2026-12-14).** Own-row marker = send-back quoting this
  row's allocated path OR self-heading with round token; loose `FIX answer` mentions about
  other rows excluded (git48 Set F detail, 2026-12-14). git50 wave-28 landing scanned
  line-level: 0 markers matching own-row shape.
- **Bands.** Delivery form (study `.md` vs carrier `.py`); marker (present vs none); cohort
  (refill at 12:14Z vs older at 08:24-10:22Z); age band (refill vs carried). Every rate
  states denominator; n < 5 is count, never headline.

## Results table (n + medians/rates)

| Measure | Value | Source |
|---|---|---|
| Row count | n=1 (git50) | this row |
| Wave-28 context | n=16, 0/16 FIX | git48 fix-landed-recovery-wave28-1214.md |
| Filed -> squash age | 22513 s (580.2 min) | tier D -> M decode this run |
| Delivery form | study `.md` | `git log --first-parent`, 1 file |
| Own-row FIX marker | 0/1 = 0% | line-level scan, 2026-12-14 |
| Wave-28 FIX rate | 0/16 = 0% | git48 cohort classification |
| Study file materialized | 1/1 = 100% | `git show --stat`, freeze 2026-12-14 |
| Naming commits | 1/1 | `git log --all --grep=<row>` this run |

### Comparison: wave-28 cohort FIX patterns (tier Mq, n=16, 2026-12-14)

| Form | n | Evidenced FIX | Clean landings |
|---|---|---|---|
| study `.md` | 15 | 0/15 = 0% | 15/15 materialized |
| docs/plan | 1 | 0/1 = 0% | 1 (docs files) |
| **Wave-28 total** | **16** | **0/16 = 0%** | **16/16 materialized** |

### git50 vs wave-28 contrast (tier M/D, 2026-12-14)

| Band | n | Median age | FIX legs | Form |
|---|---|---|---|---|
| wave-7 first cohort (carriers) | 4 | 10616 s | 4/4 | carrier `.py` |
| wave-7 second cohort | 8 | 1437 s | 0/8 | study `.md` |
| wave-16 | 6 | 8931 s | 3/6 | 3 carrier / 3 study |
| wave-28 git50 | 1 | 22513 s | 0/1 | study `.md` |
| wave-28 cohort | 16 | 15490 s | 0/16 | study `.md` + 1 docs |

## Findings

F1. **git50's wave-28 landing is a single-leg path: filed->squash only.** 0/1 own-row FIX
    markers; wave-28's 0/16 is a cohort-level observation, not a sampling artefact; the
    single-row perspective is that git50 did not draw a FIX because the brief's FILES
    resolution allowed the studies form (plain path line, re-measured `files_of` 2026-12-14).
F2. **The age is 22513 s (580.2 min), a carried-cohort age.** Filed 12:14Z, late in the cohort;
    wave-28's other landings range 1361-22530 s (git48 study, 2026-12-14); git50's 22513 s
    is the oldest, not abnormal - age is a filing-cohort clock, not a FIX indicator.
F3. **No hub timing is readable; wave-28 is the first wave without a relayed hub window.**
    Per-row hub seconds are NIC for 16/16 (git31 note, 2026-12-14); the `notes_of` export
    drops event `at`; no hub window exists for wave-28. A FIX leg would have been NIC anyway.
F4. **Wave-28's 0/16 is a measurement with the study-form marker rule.** Three dated
    study-form landings since 2026-12-12 carry own-row markers (git31 Set K, 2026-12-14);
    the wave-28 scan shows 0 of 16 matching the pattern, which is evidence - not a censor.
    The gap-owned rule is: a study-form landing is first-try iff it carries no own-row FIX
    marker; cite the scan result, not hub seconds.

## Ranked recipe (scored; winner named)

Criteria: **G** = moves goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not unchanged
repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Read a single-row wave landing with 0/16 FIX evidence as a measurement: the path is one leg (filed->squash), quoted with age and cohort context, never as an invented FIX->READY->LANDED decomposition.** | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Price the cohort, not the single row: wave-28's 0/16 is the pattern; a single row's age (22513 s) is a cohort clock, not a recovery price.** | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **When hub window is NIC, cite cohort evidence and stop: own-row marker scan is the only in-clone FIX signal; hub seconds are unmeasurable.** | 5 | 4 | 5 | 4 | 4 | **22** |
| 4 | **Quote the study form as materialized, the carrier form as READY-PATCH at freeze.** | 4 | 5 | 4 | 4 | 4 | **21** |
| 5 (REJECTED) | **Infer FIX status from a single row's age or compare to other cohorts.** | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1** — a wave-28 single row with 0/16 FIX is quoted as one leg (filed->squash,
22513 s) with cohort context; never invented as FIX->READY->LANDED. Rule 2 keeps age honest
as a filing clock; rule 3 keeps the NIC boundary explicit; rule 4 states the study/carrer
materialization state; rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY seconds are NIC for 1/1.** No board export in this clone; `notes_of` drops
  event `at` (`burst/supervisor.py:102-106`, read 2026-12-14). Per-row hub order and window
  are NIC; wave-28 is the first wave without a relayed hub window (git31, 2026-12-14).
- **The 0/16 is cited from git48, not re-derived.** The own-row marker scan is for demonstration;
  git48 owns the full 16-row scan, this file cites its result.
- **Age is a filing cohort clock.** Filed 12:14:02Z, squash 18:29:15Z, age 22513 s; late filing
  places it with the older cohort, not with any FIX status.
- **Small n.** n=1 individual row; the 0/16 pattern is the evidential unit, not the singleton.
- **Sibling overlap, bounded.** git31 owns wave-28 pass timing; git48 owns recovery
  classification; git41/git23/git17/git15/git12/git50/git17/etc own other angles. No other
  row re-computes wave-28 FIX legs.
- Fleet repo only; no engine/bot code, keys, account ids.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill23 cycle396): git50 refilled at 2026-12-14T18:43:34Z, slot git50, zero open at probe, scoped landed >=1786 | 2026-12-14 | data (0d) | Allocation, slot, probe facts |
| S2 | Row id decode `t_261214121402f077e5` filed 12:14:02Z; squash `7835cc3` 18:29:15Z | 2026-12-14 | tool (D/M) | Age, path |
| S3 | This row's git log (wave-28 landing) | 2026-12-14 | tool (git) | Landing evidence |
| S4 | `studies/git48-fix-landed-recovery-wave28-1214.md` (2026-12-14): wave-28 0/16 FIX, 0 carriers, 16 study landings, row table | 2026-12-14 | tool (0d) | Cohort evidence |
| S5 | `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14): wave-28 pass 16 landings 52 s, builder tips 0/16, hub window NIC | 2026-12-14 | tool (0d) | Cohort context |
| S6 | `studies/git50-fix-to-landed-wave7b-1214.md` (2026-12-14): this seat's wave-7b study, cited as wave-28's payload | 2026-12-14 | tool (0d) | Payload source |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) | 2026-12-09 to 2026-12-14 | tool | NIC boundary |

Dated tally: S1-S7 = 7 dated sources (oldest tool source 2026-12-09, 5 days; all within thresholds).

## CHECK

Brief CHECK: `test -f studies/git50-fix-to-landed-wave28-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-fix-to-landed-wave28-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git50-fix-to-landed-wave28-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness
`opencode.json` edit is restored before commit and never staged.

## FILES

studies/git50-fix-to-landed-wave28-1214.md (new, only changed file)