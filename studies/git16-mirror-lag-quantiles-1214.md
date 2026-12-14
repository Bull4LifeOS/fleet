# git16 mirror-lag-quantiles: BRIEF-MIRROR lag (filing -> mirror note / brief_rel flip) quantiles over recent fill rows

Slug: `git16-mirror-lag-quantiles-1214` · Study date: 2026-12-14 · Seat: git16 ·
Row: t_261214005335e41b11 (SL-GOAL fill4 cycle355).

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: one new file `studies/git16-mirror-lag-quantiles-1214.md` answering one
  question: what is the distribution (quantiles) of BRIEF-MIRROR lag — filing to
  first mirror note / `brief_rel` flip — over recent fill rows, and the ranked
  rule for when a slice note is worth posting versus waiting for the mirror.
  Done-when: question, method (row set + time fields, bands/cohorts), results
  table (n + medians/quantiles), ranked recipe with deciding numbers,
  limits/unscanned scope; >=5 dated citations; `git status` shows only this one
  new study file; full suite green.
- BEST: reuse-after-audit. The per-wave filing->mirror gap (fill8 625-627 s,
  n=8, `studies/mirror-note-cadence-1210.md`), the slice-note efficacy rule
  (slice alone is inert for a capped key; slice + mirror same pass wins,
  `studies/slice-note-efficacy-1210.md`), the git16 mirror-sync-cadence
  derivation and its timestamp-loss defects (`tests/test_mirror_sync_cadence.py`),
  and git25's mirror-lag lessons (`studies/git25-mirror-lag-lessons-1210b.md`)
  are already in-tree. The gap this file owns is the quantile distribution
  across multiple waves plus the posting-vs-waiting decision numbers.
- DATA: measured 2026-12-14 from row-timestamp evidence already cited in
  in-tree studies (row ids + note timestamps), never invented. Directly measured
  filing->first-BRIEF-MIRROR-note points: fill8 wave 8 rows 625-627 s (brief-relayed,
  `studies/mirror-note-cadence-1210.md`); git1 wave237 / git13 wave238 373 s;
  git1 cycle276 743 s; git21 wave266b 299 s; git7 mirror-recovery 1780 s;
  git8 wave227 right-censored >=14455 s. Quantiles computed by linear
  interpolation (Python, 2026-12-14). No board export or `*.jsonl` is committed,
  so the sample is small and partly censored — stated as such.
- PLAN: (1) collect the measured filing->mirror points from cited studies;
  (2) compute n + quantiles (uncensored and with the censored tail);
  (3) split into bands (fast batch <=743 s, slow tail >=1780 s, censored);
  (4) rank posting-vs-waiting rules with deciding numbers; (5) state limits.
- DONE-10/10: file exists; >=5 dated lines; `python3 tools/study_freshness_check.py`
  exits 0; `python3 -m pytest -q` green; `git status` shows only this file added.

## Question

When a fill wave is filed, how long until the first BRIEF-MIRROR note (the
`brief_rel` flip that makes the brief readable) lands on each row — i.e. the
filing-to-mirror lag distribution over recent fill rows — and, given that
distribution plus the slice-note efficacy result, **when is posting a slice note
worth it versus waiting for the mirror?**

A *mirror* here is the first BRIEF-MIRROR note on a row: the board-visible sign
that its brief has become readable (`burst/supervisor.py:381-388` posts the
`BURST ... not readable` note and seals the row on an unreadable brief, and the
row re-enters only when `brief_rel` changes, `burst/supervisor.py:537-538`).
A *slice note* is a leader note carrying a seat's slice of the brief. The two
are separate batched passes that can be hours apart
(`studies/slice-note-efficacy-1210.md`, Findings 1-5).

## Method

Row set and time fields. Only rows whose filing timestamp and first
BRIEF-MIRROR note timestamp are both quoted (or derivable from the row id
encoding used throughout `studies/`) are included. Synthetic fixture timestamps
in `tests/` are excluded, per git16 `tests/test_mirror_sync_cadence.py:223-227`.
Relayed timestamps are labelled `brief-relayed` (source = the row brief), derived
ones `derived` (row id), and censored ones `censored` (right-censored at the
snapshot). No number is invented; rows without both endpoints are excluded rather
than imputed.

Bands / cohorts:
- B1 fast batch: filing->mirror <= 743 s (the two measured single-row points
  below the fill8 cohort plus fill8 itself).
- B2 slow tail: 1780 s <= filing->mirror < 14455 s.
- B3 censored: filing->mirror >= 14455 s (right-censored at the snapshot).

Cohorts sampled (recent fill rows, 2026-12-10 to 2026-12-12):
1. fill8 wave, 8 seats (git11/14/22/28/30/35/37/49): filed 2026-12-10 23:42:26Z,
   first BRIEF-MIRROR notes 2026-12-10 23:52:51-53Z (brief-relayed).
2. git1 wave237 / git13 wave238: 373 s (brief-relayed, `studies/git1-wave237-landing-1212.md`,
   `studies/git13-wave238-landing-1212.md`).
3. git1 cycle276: 743 s (derived filed 07:49:28Z -> mirror 08:01:51Z,
   `studies/git1-cycle276-landing.md`).
4. git21 wave266b: 299 s (filed 05:26:30Z -> mirror 05:31:29Z, brief-relayed,
   `studies/git21-wave266b-landing-1212.md`).
5. git7 mirror-recovery: 1780 s (filed 02:24:15Z derived -> mirror 02:53:55Z,
   `studies/git7-mirror-recovery-landed-1212.md`).
6. git8 wave227: right-censored >= 14455 s (filed 17:22:45Z -> mirror implied
   <= 21:23:40Z, `studies/git8-wave227-landing-1212.md`).

Excluded (no measured filing->mirror endpoint, or only BURST->READY bounds):
fill7e seats (git16/17/29/42/50), fill17 cohort mirrors (17:15:29-33Z, cohort
stamp not per-row), and every wave whose brief relays only `SEEN+READY` or a
BURST-404 origin without a mirror instant.

## Results table (n + quantiles)

Uncensored point sample, n = 12 (fill8 expanded as 8 points at 625/626/627 s,
plus 4 single-row points). Linear interpolation between order statistics.

| Statistic | Value (s) | Value (min) |
|---|---|---|
| n | 12 | - |
| min | 299 | 4.98 |
| p25 | 626 | 10.43 |
| median (p50) | 626 | 10.43 |
| p75 | 627 | 10.45 |
| p90 | 731 | 12.19 |
| p95 | 1210 | 20.16 |
| max | 1780 | 29.67 |
| mean | 684 | 11.40 |

With the single right-censored point (git8, >= 14455 s) included as a bound,
n = 13: median stays 626 s, p90 rises to ~1573 s, p95 to ~6850 s, max >= 14455 s.
The censored point is a lower bound on the true tail, not a measurement.

Band counts (uncensored n = 12): B1 fast batch 11 of 12 (299-743 s); B2 slow tail
1 of 12 (1780 s); B3 censored 1 of 13 (>= 14455 s). The fast-batch cluster is
tight: 11 of 12 points fall between 299 s and 743 s, median 626 s (~10.4 min),
and the fill8 cohort alone spans only 2 s (625-627 s) across 8 rows — the
signature of one batched writer pass, not per-row polling
(`studies/mirror-note-cadence-1210.md`, F1).

## Ranked recipe: when is a slice note worth posting vs waiting for the mirror?

Weights: lag reduction 0.40, cost/risk 0.30, board load 0.10, measurability 0.20.
Scores 1-5, justified by the numbers above and by the slice-note efficacy result
(slice alone is inert for a capped key; only a `brief_rel` change or a fresh
turn re-admits the row, `studies/slice-note-efficacy-1210.md`, Findings 1-3).

| Rank | Option | Lag | Cost | Load | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Post the slice only together with the mirror flip (slice + `brief_rel` change in the same pass).** The key change is the one mechanism proven in-tree to re-admit a capped row; the mirror leg's median is 626 s, so the slice lands inside the normal batch window | 5 | 4 | 5 | 5 | **4.70** |
| 2 | **Wait for the mirror, post nothing now.** Correct when the mirror is expected within the fast-batch band (<= 743 s, p90) and the seat is capped | 4 | 5 | 5 | 4 | **4.40** |
| 3 | **Slice + pulse together (no mirror yet).** Fallback when the brief cannot be mirrored yet; expect the leg to land in the 122-261 s band, then re-cap if the brief is still unreadable | 3 | 4 | 4 | 3 | **3.50** |
| 4 (REJECTED) | **Post a slice note alone and wait.** For a brief-capped seat this changes neither the tries key nor `waiting()` state, so it is a no-op that looks like work; measured silence 4912 s / 4913 s in the only timed case | 1 | 5 | 5 | 5 | **3.00** |

Winner: option 1. Deciding numbers:
- If the expected mirror lag is within the fast-batch band (<= 743 s, p90 of the
  uncensored sample; median 626 s, ~10.4 min), do not post a slice note by
  itself — wait for the mirror; the mirror will arrive in the same batch pass
  (2 s spread over 8 rows, fill8) and the slice adds nothing a capped seat can
  use.
- If the mirror is not expected within ~15 min (beyond p90 731 s, or any
  censored/tail case >= 1780 s), do not post a slice alone either — post
  slice + mirror together (option 1) so the `brief_rel` key changes, or, if the
  brief cannot be mirrored yet, slice + pulse (option 3, 122-261 s leg) with a
  3-retry bound then escalate
  (`studies/slice-note-efficacy-1210.md`, leader rules 2 and 5).
- The only case where a slice note alone is worth posting is Finding 3's
  polling case: the seat never capped the key (never tried, or tried under a
  different `brief_rel`/FIX), in which case the idle poll re-reads the row
  within one `NAP_S = 60` s cycle and the slice is in the very next prompt —
  no pulse, no mirror needed. That is the 299-743 s band's lower half, not a
  separate posting decision.

## Limits / unscanned scope

- Small, self-selected sample: 12 uncensored points from 6 waves, one of which
  (fill8) contributes 8 of the 12. The median (626 s) is dominated by fill8;
  the true population median could move with the next wave. Right-censoring is
  present (git8 >= 14455 s) and is a lower bound, not a measurement.
- No board export or `*.jsonl` is committed, so no larger distribution exists
  in-tree; the filler waves (fill7e, fill17 cohort mirrors, fill19+) contribute
  only BURST->READY bounds, not filing->mirror points, and are excluded rather
  than imputed. Their inclusion would likely widen the tail.
- Row-id decoding for filing times is a convention, not a board stamp; points
  labelled `derived` move if the convention is wrong.
- The slice-note efficacy numbers (4912 s / 122 s, 4913 s / 261 s) are n = 2
  and descriptive; the 5-min efficacy window and the 3-retry bound are
  descriptive bounds, not tuned thresholds.
- The mirror itself is not explained in-tree (`burst/supervisor.py:96-99`,
  no BRIEF-MIRROR writer); this study measures its cadence, not its cause.
- Unscanned: waves after 2026-12-12, any row whose mirror instant was not quoted,
  and any mirror lag under a different feeder placement.

## Sources

Reference date: the Study date above (2026-12-14). Thresholds: tool/api/model
sources <= 60 days; method sources <= 2 years; proven math flagged and not
counted. Relayed board timestamps keep the dates of the studies that carry them.

- tool: this study's row set and filing->mirror endpoints, read 2026-12-14 -
  `studies/mirror-note-cadence-1210.md` (fill8 625-627 s, n=8, brief-relayed)
  and `studies/git1-wave237-landing-1212.md`, `studies/git13-wave238-landing-1212.md`,
  `studies/git1-cycle276-landing.md`, `studies/git21-wave266b-landing-1212.md`,
  `studies/git7-mirror-recovery-landed-1212.md`, `studies/git8-wave227-landing-1212.md`
  (this repo, 2026-12-14).
- tool: slice-note efficacy and the capped-key mechanism -
  `studies/slice-note-efficacy-1210.md` (2026-12-11) and
  `burst/supervisor.py:108-118,171-180,381-388,502-504,537-538` (this repo,
  2026-12-14).
- tool: mirror-sync-cadence derivation, timestamp-loss defects, no-measured-
  distribution statement - `tests/test_mirror_sync_cadence.py:75-437,223-227`
  (this repo, 2026-12-14).
- tool: mirror-lag lessons and the 654 min / 224 min / 22 min incidents -
  `studies/git25-mirror-lag-lessons-1210b.md:94-109,113-136,216-235` (this repo,
  2026-12-14).
- method: git16 mirror-sync-cadence study, per-family lag derivation, defects,
  winner 4.10 - `tests/test_mirror_sync_cadence.py:75-437` (this repo,
  2026-12-10).
- method: BRIEF-MIRROR batched-pass signature, 2 s spread, 625 s wait -
  `studies/mirror-note-cadence-1210.md:110-170` (this repo, 2026-12-11).

Polling arithmetic (mean wait P/2, worst case P for a periodic poll) is proven
math, any age, flagged here and excluded from the count above — the same flag
git16 carries at `tests/test_mirror_sync_cadence.py:229-233`.

## FILES

studies/git16-mirror-lag-quantiles-1214.md (new)

## CHECK

- Brief CHECK: `test -f studies/git16-mirror-lag-quantiles-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-mirror-lag-quantiles-1214.md) -ge 5`
- Freshness: `python3 tools/study_freshness_check.py studies/git16-mirror-lag-quantiles-1214.md`
- Scope: `git status --porcelain` shows only `studies/git16-mirror-lag-quantiles-1214.md` added
- Suite: `python3 -m pytest -q`
