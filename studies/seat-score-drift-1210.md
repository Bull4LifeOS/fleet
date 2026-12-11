# SL-GOAL study: seat-score drift reconciliation (agent-table score integrity)

Slug: `seat-score-drift-1210` · Date: 2026-12-11 · Seat: git28 · Row: t_26121023423301bba9

FILES: studies/seat-score-drift-1210.md (new)

Study date: 2026-12-11.
Row: t_26121023423301bba9 (seat git28, cycle46 fill8). Topic: can the
hub agent-table seat scores (brief example: git1 8.8 with landed/done_7d
28/28) be recomputed from their stated inputs, where do in-repo seat
numbers drift from each other, and what scorer fix comes first? This row
changes this file only; no code is edited here.

## STUDY note (FIRST-GO 5-part, before the first edit)

- ASKS: recompute a sample of git seat scores from landed/done_7d counts
  in the agent-table artifact (e.g. git1 8.8 with 28/28), find
  drift/mismatch cases, ranked fixes for the scorer; measured evidence
  table (row ids + timestamps), >= 5 dated sources in the brief's date
  classes, ranked recipe with first item = do this first.
- BEST: no scorer exists in this repo (finding 1 below), so test the
  brief's one concrete point (git1 8.8, 28/28) against every standard
  estimator and every in-repo seat-number formula, and rank fixes by
  whether they make the next score reproducible — not by guessing the
  hub formula.
- DATA: read in this clone first — `superleader/fleet_rate.py`,
  `superleader/meter.py`, `superleader/routing.py`,
  `superleader/model_score.py`, `superleader/queue.py`,
  `burst/supervisor.py`, `tests/test_sl_measures_summary.py`,
  `tests/test_validate_next_rows.py`, prior studies
  `studies/sl-measures-freshness-1210.md` (2026-12-10) and
  `studies/git22-zero-open-seat-detector-1210.md` (2026-12-10). Measured
  2026-12-11 by running the in-repo formulas on synthetic events (below).
  The hub agent-table artifact itself is not on disk in this worktree
  (finding 1); the only hub score point available is the brief's.
- PLAN: (1) search for artifact + scorer; (2) recompute the brief point
  under candidate formulas; (3) measure in-repo drift between the three
  existing seat-number definitions; (4) date sources; (5) score >= 3
  fixes, name winner + first executable step.
- DONE-10/10: evidence table with row ids/timestamps; >= 5 dated
  in-threshold sources; drift cases numbered with measured numbers;
  ranked recipe, winner named, first step runnable; brief CHECK passes;
  `git status` shows only this file added by this row.

## Prior work read (in this clone, before any outside source)

1. `studies/sl-measures-freshness-1210.md:1-12,30-32` (2026-12-10) —
   nearest predecessor: missing/stale-source handling for leader
   numbers; states no live `sl_measures.json` exists in this clone, so
   behaviour is fixture-proven. This study studies the per-seat score
   the measures summary does not cover.
2. `studies/git46-measures-summary-refresh-1210b.md:30-32,56-61`
   (2026-12-10) — same absent-source finding for `free-leaders.txt`.
3. `studies/git22-zero-open-seat-detector-1210.md:27,63-65` (2026-12-10)
   — per-seat open-goal counts absent + three named drifts (2-status vs
   8-variant claimed set, 4 vs 7 owner keys, no per-seat count). Same
   drift class as here: a per-seat number readers trust that no single
   definition computes.
4. `studies/git48-lander-first-try-rate-1210.md` (2026-12-10) — first-try
   rate method precedent for landed-rate denominators.
5. `tests/test_sl_measures_summary.py:15-18,47-55,63-73` — the absent
   live sources are pinned by fixture; fixture shapes for the leader
   numbers (first_try/landed included).
6. House thresholds from `tools/study_freshness_check.py:4-8,30` and
   `tests/test_study_freshness_check.py:44-56`: tool/model/API 60d,
   method 2y; proven math any age, flagged.

Slug check: `studies/` held 75 files at read time (2026-12-11); no
seat-score slug existed; `studies/git28-exam-runner-operations-1210b.md`
is a different topic on the same seat.

## Evidence availability (measured 2026-12-11)

| # | Claim | Evidence (row id / artifact + at-time / local measure) |
|---|---|---|
| E1 | Brief's hub point: git1 score 8.8, landed/done_7d 28/28 | Allocation text of row t_26121023423301bba9, seat git28 (brief dated by its 2026-12-10 landing-wave context, 22:43-23:34Z). No hub timestamp for the artifact is available locally. |
| E2 | No agent-table artifact on disk in this worktree | Repo-wide grep 2026-12-11: `agent-table` = 0 hits; `done_7d` = 0 hits; globs for `*agent-table*`, `*free-leaders*`, `burst_out/**` = none. Hub artifacts are HTTP-only: `burst/supervisor.py:95-98` (`brief(rel)` -> `/api/artifacts/read`). |
| E3 | No in-tree code computes a per-seat score from landed/done_7d | Same grep 2026-12-11 = 0; `tools/` holds only `study_freshness_check.py`. Closest formulas: `superleader/fleet_rate.py:141-157`, `superleader/meter.py:247-266`, `superleader/routing.py:54-72`, `superleader/model_score.py:364-384`, `superleader/queue.py:71-89`. |
| E4 | Seat assignment in fixtures cites a *model* score, tied at 0 open rows | `tests/test_validate_next_rows.py:126` (pattern repeats): "Proposed seat: git1 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)". Measured 2026-12-11: 51 distinct `Proposed seat: gitN` lines, 50 carrying the exact "0 open rows measured per seat" phrase. |
| E5 | In-repo seat landed-rate depends entirely on caller window | Measured 2026-12-11, `superleader.fleet_rate.per_agent` on 28 synthetic `row_done` events for git1 (20 at now-1h, 8 at now-100h, now = 2026-12-11T00:00Z): hours=2 -> 10.0; hours=24 -> 0.833; hours=168 -> 0.1667. Same events, 60x spread. `superleader.meter.summary` on the same events -> `git1: idle 0m, rows 28` (all-time count, no window). |

## Recomputation of the brief point (git1 8.8, 28/28)

Candidate estimators for a 0-10 score from k=28 landed of n=28 done,
computed 2026-12-11 (plain arithmetic shown for every row):

| Estimator | Value x10 | Rounds to 8.8? |
|---|---|---|
| Plain rate 10 * 28/28 | 10.000 | no |
| Laplace (28+1)/(28+2) x10 | 9.667 | no |
| Jeffreys (28+0.5)/(28+1) x10 | 9.828 | no |
| Agresti-Coull (28+2)/(28+4) x10 | 9.375 | no |
| Wilson 90% lower (z=1.645) x10 | 9.119 | no |
| Wilson 95% lower (z=1.96) x10 | 8.794 | **yes** |
| Wilson 99% lower (z=2.576) x10 | 8.084 | no |
| 10 * 28/(28+3.8416) (Wilson denominator only) | 8.794 | **yes** |

Wilson lower bound at k=n collapses algebraically to
`n/(n+z^2)` = 28/31.8416 = 0.87935, x10 = 8.794 -> 8.8 at 1 decimal.
Inverting: a Wilson-95 score of exactly 8.8 at p=1 implies
n = 3.8416/(10/8.8 - 1) = 28.17, i.e. the stated n=28 to within
rounding. Among the standard estimators tested, only the Wilson 95%
family fits the brief point. That is a hypothesis, not an identification:
at p=1 several shrinkage forms coincide, the artifact and scorer are
absent locally (E2, E3), and one point cannot pin a formula. What is
proven is narrower and load-bearing: plain landed/done (10.0) does NOT
produce 8.8, so the printed 8.8 already embeds an unstated penalty —
volume, prior, or confidence — that no reader of the artifact can see.

### If the scorer is Wilson-95: volume drift is built in

Wilson-95 x10 (z=1.96), computed 2026-12-11:

| k/n | plain x10 | Wilson x10 |
|---|---|---|
| 1/1 | 10.00 | 2.07 |
| 5/5 | 10.00 | 5.66 |
| 10/10 | 10.00 | 7.22 |
| 28/28 | 10.00 | 8.79 |
| 50/50 | 10.00 | 9.29 |
| 27/28 | 9.64 | 8.23 |
| 28/30 | 9.33 | 7.87 |
| 20/28 | 7.14 | 5.29 |
| 14/20 (sl_measures fixture shape) | 7.00 | 4.81 |

A perfect 5/5 seat (5.66) ranks below an imperfect 27/28 seat (8.23),
and a perfect seat's score drifts +0.50 (8.79 -> 9.29) purely by doing
22 more perfect rows (28 -> 50) with zero quality change. Conservative
lower-bound ranking may be intended — but if so it must be declared,
because readers comparing 8.8 against a plain 10.0-scale expectation
misread volume as quality loss.

## Drift / mismatch cases (numbered)

1. **Unreproducible score (the drift).** The hub prints 8.8 for git1
   28/28 (E1), but no scorer and no artifact snapshot exist in this
   repo (E2, E3: both greps 0 on 2026-12-11). The number cannot be
   recomputed, audited, or compared across seats from anything a
   builder here can read. Plain rate is excluded (10.0 != 8.8);
   Wilson-95 fits but is unverifiable from one boundary point.
2. **Three in-repo definitions of seat performance disagree by
   construction.** `fleet_rate.per_agent` (rate/hour over a caller
   window, default 2h, `fleet_rate.py:141-157`), `meter.summary`
   (all-time row_done count, `meter.py:247-266`), and `routing` (static
   rating/cost dict, no history at all, `routing.py:3-9,54-72`).
   Measured on identical events 2026-12-11 (E5): 10.0 vs 28 vs a static
   rating — a reader (or a scorer copying any one) gets whichever
   definition the author happened to import.
3. **Window drift.** `done_7d` names a 7-day window; the only in-repo
   landed-rate defaults to 2h (`fleet_rate.py:124,141`). Same 28 events
   score 10.0 (2h), 0.833 (24h), 0.167 (168h) — E5. Any seat score
   mixing a 7d count with a 2h rate, or a rate with a count, drifts by
   up to 60x on window choice alone.
4. **"Score source" name collision.** Assignment fixtures cite
   `model_score.score_per_cost` on `burst/model_chain.json` as the seat
   score source with all 51 seats tied at 0 open rows (E4,
   `tests/test_validate_next_rows.py:126`). That is a model ranking,
   not seat performance; two different quantities share the word
   "score", so a seat can be "top scored" while having landed nothing.
5. **Denominator ambiguity in landed/done_7d.** If done_7d counts rows
   *finished*, 28/28 is a success rate and Wilson applies. If it counts
   rows *attempted/completed regardless of landing*, the same pair is a
   throughput count and no rate estimator applies. The brief point
   cannot distinguish these; the scorer must.
6. **Vocabulary-drift precedent (same class, already measured).**
   Per-seat open-goal counts drifted by status/owner-key vocabulary
   (`studies/git22-zero-open-seat-detector-1210.md:27,63-65`,
   2026-12-10). Seat scores have the identical failure shape: several
   definitions, no single stored computation, readers filling the gap.

## Sources

Age classes per brief KEEP: tools/models/APIs within 60 days of the
2026-12-11 study date (after 2026-10-12); methods within 2 years
(after 2024-12-11, method threshold); proven math any age, flagged and not counted in
the in-threshold tally.

| # | Source (type) | Date | What it proves for this recipe |
|---|---|---|---|
| 1 | tool: `superleader/fleet_rate.py` landed-rate engine, commit c854c9f | 2026-12-08 | `per_agent` = landed count / caller hours over `[now-hours, now]` (`:141-157`, window validation `:79-121`); agents with none omitted. The window is an input, so any rate copied from it inherits the caller's window (drift case 3). |
| 2 | tool: `superleader/model_score.py` score-per-cost ranking, commit 4c2ea6f | 2026-12-08 | Model (not seat) ranking: free = infinite value, else score/cost (`:364-384,524-581`). Proves the in-repo "score source" cited for seats at `tests/test_validate_next_rows.py:126` is a model quantity (drift case 4). |
| 3 | tool: `superleader/meter.py` per-agent summary, commit 80ba37c | 2026-12-09 | `summary()` counts all-time `row_done` per agent, no window (`:247-266`). Proves the second in-repo seat number (drift case 2). |
| 4 | tool: `superleader/routing.py` seat routing, commit 8432b60 | 2026-12-09 | Seat = `{name, rating, cost, busy}`; cheapest fitting seat wins (`:3-9,54-72`). No landed history enters routing — a seat's printed score and its routed priority are independent (drift cases 2, 4). |
| 5 | tool: `tests/test_sl_measures_summary.py` SL-D suite, commit 4011015 | 2026-12-10 | Live leader sources are absent in this clone and pinned by fixture (`:15-18`); fixture first_try/landed shape (`:63-73`) is the denominator precedent for drift case 5. Cross-checked live by `studies/sl-measures-freshness-1210.md:30-32` (2026-12-10). |
| 6 | method: `studies/git22-zero-open-seat-detector-1210.md`, commit e804506 | 2026-12-10 | Vocabulary/owner-key drift in per-seat counts, measured from board rows (`:27,63-65`). Method precedent: name the drift classes before prescribing a single stored computation (drift case 6). |
| 7 | method: `studies/git48-lander-first-try-rate-1210.md`, commit 29687f4 | 2026-12-10 | First-try landed rate = first_try/landed over a stated census window (its sources table, 2026-12-10). Method precedent for declaring numerator, denominator, and window with every rate (drift case 5). |
| 8 | proven-math (flagged, not counted): Wilson score interval for a binomial proportion, JASA 22(158):209-212 | 1927 | Lower bound at k=n is n/(n+z^2); at z=1.96, n=28 gives 0.87935 (x10 = 8.794 -> 8.8). The exact fit in the recomputation table; also the source of the small-n volume effect in the sensitivity table. |
| 9 | proven-math (flagged, not counted): Brown, Cai & DasGupta, "Interval Estimation for a Binomial Proportion", Statistical Science 16(2), doi:10.1214/ss/1009213286 | 2001-05-01 | Wilson vs Wald/Laplace/Agresti-Coull behaviour at boundaries (p=1, small n) — why the candidate estimators in the recomputation table separate exactly where git1 sits. |

In-threshold tally: sources 1-5 tool (2026-12-08..2026-12-10, inside
60d), sources 6-7 method (2026-12-10, inside 2y): 7 dated in-threshold
rows, above the required 5. Sources 8-9 are proven math, flagged per
the brief's date classes and excluded from that tally.

## Ranked recipe (scorer fix, builder follow-up — not done in this row)

Scoring: 1-5 per criterion, 25 max. Criteria: makes the next printed
score reproducible; kills window/denominator drift; smallness/risk;
existing test proof; preserves readers' current 0-10 reading.

### 1. (do this first) Publish inputs + formula with every score, and a recompute check — WINNER, 22/25

Change the agent-table artifact shape so each seat row carries
`{landed, done, window_start, window_end, generated_at, formula}`
(formula = estimator id, e.g. `wilson95x10` or `plain_rate`), and land
one in-repo check (test or tool) that recomputes every row from the
carried counts and fails red when |printed - recomputed| > 0.05 (half
the 1-decimal rounding unit) or when any input field is missing.
Declare the estimator in the artifact itself, and print the plain rate
alongside any lower-bound score so volume is not read as quality
(sensitivity table above). Scores: reproducibility 5, drift-kill 5
(window + denominator become data, not convention), smallness 3,
proof 4 (check is new but trivially testable against the git1 point:
28/28 under `wilson95x10` must print 8.8), contract 5 (0-10 scale and
existing readers unchanged). Total 22/25.

First executable builder step (test-first):
1. Add fixture with the brief point (k=28, n=28, window stated,
   formula `wilson95x10` hypothesis) and a test asserting recompute
   prints 8.8; watch it fail on missing-field/unknown-formula rows.
2. Implement the recompute check (pure function over row dicts, house
   pattern at `superleader/fleet_rate.py:79-121` validation style);
   green on the fixture, red on a doctored 8.8 row (e.g. plain-rate
   formula id with printed 8.8).
3. `python3 -m pytest -q` green; smoke the check against a snapshot
   of the live artifact copied to a fixture (snapshot dated in-test).

### 2. Declare-and-freeze: document the hub formula, change nothing — 16/25

Get the hub scorer's formula/window/denominator written into the
artifact header (one-time), keep printing as-is. Scores:
reproducibility 2 (a document can drift from code silently, with no
check to catch it), drift-kill 3, smallness 5, proof 1 (nothing fails
when it drifts), contract 5... total 16/25 by the stated criteria —
ranked second only because it is free, and it is exactly the failure
mode of drift cases 1+4 (prose where a computation should be).

### 3. Replace seat score with `fleet_rate.per_agent` (168h) — 9/25

Scores: reproducibility 4 (in-repo, tested), drift-kill 1 (imports the
2h-default window problem; caller-set window still drifts, measured
60x in E5), smallness 3, proof 3, contract 0 (rate/hour is not a 0-10
quality score; perfect small seats vanish — agents with no in-window
rows are omitted, `fleet_rate.py:141-157`). Rejected: it swaps an
undeclared estimator for a declared-but-wrong-shaped quantity.

### 4. Hand-audit scores quarterly — 6/25

Scores: reproducibility 1, drift-kill 1, smallness 4, proof 0,
contract 3. Rejected: a human re-derivation is the current broken
state with a calendar attached; S07 applies — build the check, not a
sentence in notes.

Winner: option 1. It is the only option that makes drift *fail loudly*:
missing inputs, unstated formula, wrong window, and doctored rows all
turn the recompute check red, and it does so without changing the
0-10 reading any current consumer uses.

## Limits of this study

- The hub agent-table and its scorer are unreachable from this
  worktree (HTTP-only, `burst/supervisor.py:95-98`); the sample of
  live hub scores recomputable here is exactly one point (git1 8.8,
  28/28, cited at E1). No other seat's hub row was available to test
  the Wilson hypothesis against — a second point off the p=1 boundary
  (e.g. 27/28, 20/28) would separate Wilson from its boundary
  coincidences immediately, and option 1's check is designed to do
  exactly that on the full artifact.
- The Wilson-95 fit is arithmetic, not attribution: 8.794 -> 8.8 also
  matches `10*28/(28+3.8416)` (identical at p=1) and any penalty
  calibrated to -1.2 at this point. Do not cite this study as proving
  the hub uses Wilson.
- In-repo drift measurements (E5, sensitivity table) ran
  2026-12-11 on synthetic events and hand formulas; they prove the
  definitions differ by construction, not that any live seat was
  misrouted by them.
- Denominator reading (drift case 5) is unresolved locally; if
  done_7d counts attempts rather than finishes, the recomputation
  table's rate estimators all change meaning and only option 1's
  carried-inputs fix survives unchanged.

## FILES
studies/seat-score-drift-1210.md (new)

## Check

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/seat-score-drift-1210.md`
