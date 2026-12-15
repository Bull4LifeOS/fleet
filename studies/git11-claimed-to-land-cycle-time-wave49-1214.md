# git11 claimed-to-land cycle time wave49 (2026-12-15)

## STUDY note (5-part, before first edit)

- ASKS: For the wave-49 cohort, what is the claimed->landed cycle time per row,
  and which part of it (queue age vs landing-batch spread) decides where time goes?
- BEST: Two clocks, never pooled: (a) hub landing-batch spread, measurable from the
  briefed window endpoints; (b) per-row queue age (filed/claimed->commit/landed),
  NIC for wave-49 (0/13) and borrowed only as a flagged stand-in from wave-45.
- DATA: Briefed hub window + probe counts dated 2026-12-15; predecessor studies
  dated 2026-12-14 and 2026-12-15; local `git log --all` committer scan (3,084
  commits) measured on 2026-12-15; hub code at HEAD dated 2026-12-15T00:29:08Z.
- PLAN: Fix bands before results; report every per-row median as NIC with its
  measurable n; rank recipes by the deciding numbers; state unscanned scope.
- DONE-10/10: question + method (row sets, time fields, bands) + results table
  (n, medians/rates) + ranked recipe + limits, with >=5 dated citations (CHECK).

## Question

What was the claimed->LANDED cycle time for the 13 rows that landed on git at
2026-12-15T00:31:16Z-00:31:43Z (seats git1, git8, git11, git12, git13, git14,
git15, git16, git17, git18, git19, git20, git31; proofs PASS, brief dated
2026-12-15)? Is the cycle dominated by the landing event itself (seconds) or by
the wait before it (queue age, minutes to hours)?

## Method

Row sets (all dated 2026-12-15 unless noted):

- Set A (primary cohort): the 13 landed seats above, hub window
  2026-12-15T00:31:16Z-00:31:43Z, n=13.
- Set B (scoped delta): scoped landed >=1,914 with 13 new since
  2026-12-15T00:27:29Z (brief, 2026-12-15) — same 13, earlier baseline stamp.
- Set C (probe snapshot, right-censored): at probe git claimed=15, todo=24,
  blocked=15 (brief, 2026-12-15). These rows had not landed at probe; they are
  excluded from any landed-only statistic, by construction.
- Set D (local git scan): `git log --all` committer instants, 3,084 commits on
  212 local branches, queried 2026-12-15; HEAD 9f8ddf0369199a67673fb735de923aef3b78d9b2
  dated 2026-12-15T00:29:08Z.
- Comparison sets (never pooled with wave-49): wave-47 n=5 hub window
  2026-12-15T00:01:17Z-00:01:26Z (`studies/git11-claimed-to-land-cycle-time-wave47-1214.md`,
  2026-12-15); wave-46 n=11, 25 s (`studies/git5-claimed-to-land-cycle-time-wave46-1214.md`,
  2026-12-14); wave-45 n=12 hub 32 s (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md`,
  2026-12-14); wave-43 briefed n=15, 38 s, no in-clone data
  (`studies/git11-claimed-to-land-cycle-time-wave43-1214.md`, 2026-12-14).

Time fields, tiered and never conflated (wave-47 form, 2026-12-15):

- Tier B (hub aggregate): window endpoint difference only. Measurable for wave-49.
- Tier D (row-id decode): first 12 digits of a subject id are YYMMDDHHMMSS UTC.
  Cohort row ids are not given in the brief (seat labels only), so Tier D is
  0/13 for wave-49. This study's own row `t_2612150037185f5859` decodes to
  2026-12-15T00:37:18Z — used only as a filing-time anchor, never as cohort data.
- Tier M (git committer `%cI`, UTC-normalised): measurable only if a cohort
  commit exists in this clone inside a stated window (Set D query).
- Tier NIC (not in clone): per-row claimed_at, READY and LANDED hub seconds.
  Hub notes carry an `at` field that `burst/supervisor.py:102-106`
  (`notes_of`, HEAD dated 2026-12-15T00:29:08Z) drops, returning only
  `{by, note}` — so per-row hub seconds are not recoverable from read code as-is.
  True claimed->LANDED is therefore NIC; filed->commit, when measurable, is
  only an upper bound on claimed->commit.

Bands (fixed before results, wave-47/wave-35 shape):

- Filing age: <1 h / 1-4 h / >4 h. Wave-49 assignable rows: 0/13 (Tier D NIC).
- Landing cluster: single cluster if hub span < 120 s (maximal-run break from
  `studies/lander-wave-batching-1210.md`, 2026-12-11).
- Interior landing gaps: <=5 s / >5-30 s / >30-120 s / >120 s. Only endpoints
  are known for wave-49, so per-gap assignment is 0/12 NIC; the mean gap is
  reported as window arithmetic, not a distribution.
- Landing-batch judge: `python3 -c` arithmetic on endpoint differences, with
  span = last - first (27 s = 00:31:43 - 00:31:16 on 2026-12-15), following the
  wave-47 convention (9.0 s for 2026-12-15T00:01:17Z-00:01:26Z).

## Results

| Measure | n measurable | Result (2026-12-15) | Reading |
|---|---:|---|---|
| Claimed->LANDED median | 0/13 | NIC | Per-row claimed/LANDED seconds not in clone (Tier NIC) |
| Claimed->commit median | 0/13 | NIC | No cohort commit claimant stamp in clone |
| Filed->commit median | 0/13 | NIC | Cohort row ids not briefed; Tier D 0/13 |
| Commit->LANDED median | 0/13 | NIC | Cohort commits 0/13 in hub window (Set D below) |
| Hub landing span (Tier B) | 13/13 | 27 s (2026-12-15T00:31:16Z-00:31:43Z) | One cluster (<120 s break, 2026-12-11 rule) |
| Hub window rate | 13 rows / 27 s | 0.481 rows/s; 27/13 = 2.08 s/row window arithmetic | Not a per-row cycle; not a gap distribution |
| Mean interior gap | 12 gaps / 27 s | 2.25 s mean; distribution NIC (0/12 assignable) | Max gap NIC — endpoints only |
| Scoped delta rate (Set B) | 13 rows / >=254 s | <=0.051 rows/s (<=3.07 rows/min) | 2026-12-15T00:27:29Z -> 00:31:43 is 254 s; probe instant >= window end, so rate is an upper bound |
| Probe state (Set C, censored) | claimed 15, todo 24, blocked 15 | Snapshot at probe, 2026-12-15 | Landed-only stats are truncated: 15 claimed rows excluded by construction |
| Local git commits in hub window (Set D) | 0 / 3,084 | 0 commits with committer instant in 2026-12-15T00:31:16Z-00:31:43Z | Wave-49 commits not in this clone's refs |
| Local git commits in scoped window | 16 / 3,084 | All 16 at 2026-12-15T00:28:39Z-00:29:27Z; none in last 109 s before window start | The 00:28:39Z-00:29:08Z batch (14 commits, 29 s span) is the predecessor push batch, a different clock |

Comparison hub spans (flagged stand-ins, never pooled):

| Wave | n | Hub span | Rows/s | Source date |
|---|---:|---:|---:|---|
| wave-43 (briefed, no in-clone data) | 15 | 38 s | 0.395 | 2026-12-14 |
| wave-45 | 12 | 32 s | 0.375 | 2026-12-14 |
| wave-46 | 11 | 25 s | 0.440 | 2026-12-14 |
| wave-47 | 5 | 9 s | 0.556 | 2026-12-15 |
| wave-49 | 13 | 27 s | 0.481 | 2026-12-15 |

The one measurable per-row queue-age stand-in: wave-45 filed->commit median
212.98 min (12,778.5 s), n=12 (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md`,
2026-12-14). Filed->commit is an upper bound on claimed->commit, and is a
different wave — it sizes the queue clock, it does not price wave-49.

## Findings

- F1 (batch, not cycle): wave-49's 13 landings fit in 27 s on 2026-12-15, and
  every comparable wave-43..47 hub span is also seconds-scale (9-38 s) while n
  varies 5-15. The landing event is a clustered verdict pass; its spread does
  not scale with cohort size and cannot be the claimed->landed cycle time.
- F2 (two clocks differ by ~470x): wave-45 filed->commit median 12,778.5 s
  (2026-12-14) vs wave-49 hub span 27 s (2026-12-15) is a ratio of 473x. Even
  allowing stand-in error, queue age dominates batch spread by orders of
  magnitude; optimising the 27 s spread cannot move claimed->landed.
- F3 (committer clock is separate): 0/3,084 local commits fall in the wave-49
  hub window on 2026-12-15, while a predecessor push batch packs 14 commits
  into 29 s at 2026-12-15T00:28:39Z-00:29:08Z. Committer instants measure push
  batching, not LANDED hub instants; substituting Tier M for Tier B would
  silently re-clock every cycle.
- F4 (censoring): at probe on 2026-12-15, 15 claimed rows were still in flight
  (Set C). Any landed-only median, once stamps exist, describes completers
  only and understates the cohort cycle unless censored rows are reported
  alongside (claimed 15 / todo 24 / blocked 15 at probe).
- F5 (scoped rate is a bound, not a rate): 13 new since 2026-12-15T00:27:29Z
  with probe instant unstamped gives only <=0.051 rows/s over >=254 s. The
  335 s gap from window end (2026-12-15T00:31:43Z) to this row's decoded filing
  (2026-12-15T00:37:18Z) is unscanned — no claim is made about landings in it.

## Ranked recipe (deciding number first)

1. Report two clocks separately, always: hub batch spread (27 s, n=13,
   2026-12-15) and per-row queue age (median, n measurable). Deciding: the
   clocks differ by ~473x (12,778.5 s wave-45 stand-in vs 27 s wave-49 span);
   pooling them into one "cycle time" hides the only lever that matters.
2. Capture per-row claimed_at and LANDED_at at the hub before
   `notes_of` drops `at` (`burst/supervisor.py:102-106`, HEAD 2026-12-15).
   Deciding: it moves every per-row median from NIC (0/13 on 2026-12-15) to
   measurable; no other single change does.
3. Keep committer time as its own tier, never a LANDED substitute. Deciding:
   0/3,084 commits in the 2026-12-15T00:31:16Z-00:31:43Z window vs a 14-commit
   predecessor batch in 29 s at 2026-12-15T00:28:39Z.
4. Report the censored remainder with every landed median (probe 2026-12-15:
   claimed 15, todo 24, blocked 15). Deciding: landed-only n=13 of a
   claimed-plus-landed pool is truncated by 15 in-flight rows at probe.
5. Judge the next wave by the same 120 s cluster break (2026-12-11 rule): if
   span stays <120 s while filed->commit median stays ~10^2 min, verdict
   batching is not the bottleneck — queue age is; look upstream, not at the
   landing pass.

## Limits / unscanned scope

- Per-row hub seconds NIC: no board export in this worktree (`.superleader/`
  is gitignored, `.gitignore:8`, 2026-12-15 HEAD); hub not queried (no network
  in this study, no token used). Unscanned: hub DB, other clones, unfetched refs.
- Cohort row ids not briefed (seat labels only, 2026-12-15), so Tier D filing
  stamps are 0/13; filing-age bands (<1 h / 1-4 h / >4 h) are all empty for
  wave-49 and are reported empty, never borrowed from wave-45.
- Exact probe instant not stamped in the brief (2026-12-15); scoped rate is
  an upper bound (<=0.051 rows/s), and the 2026-12-15T00:31:43Z -> 00:37:18Z
  interval between window end and this row's filing is unscanned.
- Scoped total is an inequality (>=1,914 on 2026-12-15); only the +13 delta
  since 2026-12-15T00:27:29Z is treated as exact.
- Local git scan covers 3,084 commits / 212 branches at HEAD dated
  2026-12-15T00:29:08Z; wave-49 commits absent in-window there does not prove
  absence on the hub or on unfetched refs.
- n=13, one wave, one date (2026-12-15). Wave-43/45/46/47 figures are
  flagged stand-ins/comparisons (2026-12-14 to 2026-12-15), never pooled.
  Blocked/doubled seats named in the brief are other seats' studies and were
  not analysed here.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| 1 | Row brief t_2612150037185f5859 (this row) | 2026-12-15 | Cohort window 00:31:16-43Z, n=13 seats, probe counts, scoped +13 since 00:27:29Z |
| 2 | `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` | 2026-12-15 | Tier discipline, bands, 120 s cluster use, wave-47 n=5/9 s comparison |
| 3 | `studies/git12-claimed-to-land-cycle-time-wave45-1214.md` | 2026-12-14 | Filed->commit median 212.98 min n=12 stand-in; hub 32 s n=12 |
| 4 | `studies/git5-claimed-to-land-cycle-time-wave46-1214.md` | 2026-12-14 | Hub 25 s n=11 comparison |
| 5 | `studies/git11-claimed-to-land-cycle-time-wave43-1214.md` | 2026-12-14 | NO-DATA form; briefed hub 38 s n=15 |
| 6 | `burst/supervisor.py:102-106`, HEAD 9f8ddf0 | 2026-12-15 | `notes_of` drops `at`; per-row hub seconds NIC |
| 7 | `studies/lander-wave-batching-1210.md` | 2026-12-11 | 120 s maximal-run cluster break |
| 8 | Local `git log --all` scan (3,084 commits, 212 branches) | 2026-12-15 | 0 commits in hub window; 14-commit predecessor batch 00:28:39-00:29:08Z |

## CHECK

`test -f studies/git11-claimed-to-land-cycle-time-wave49-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-claimed-to-land-cycle-time-wave49-1214.md) -ge 5 && python3 -m pytest -q`

## FILES

- `studies/git11-claimed-to-land-cycle-time-wave49-1214.md` (new, only changed file)
