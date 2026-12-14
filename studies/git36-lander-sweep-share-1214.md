# git36 lander sweep share: what fraction of a READY cohort each pass verdicts, and what order predicts the verdict (cycle379)

Slug: `git36-lander-sweep-share-1214` · Seat: git36 · Row: t_261214080618b5b3cc (SL-GOAL fill2 cycle379)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T08:05:43Z (brief); clone HEAD
`4fbd469` committed 2026-12-14T08:58:26Z.

FILES: studies/git36-lander-sweep-share-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist
in this checkout (measured 2026-12-14: no such file), so per in-tree precedent
(`tests/test_git36_round49_filing_pace_1214.py:102-105`) the note ships inside the
deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git36 cycle379 allocation:
  lander sweep share/order — what fraction of the READY cohort does each pass
  verdict (LANDED / FIX / pending), which ordering predictors (ready age, seat,
  cohort) actually predict verdict order, and the ranked queue rule. Ground
  context cited, not re-litigated: the round-2 FIX sweep of 2026-12-14T07:58-08:02Z
  put 38 fill rows FIX-last on outside-FILES ground, while the round-1 rework
  READYs of git20 (`t_261214065638a45cee`) and git36 (`t_2612140657174c5c31`)
  LANDED at 2026-12-14T08:04:23Z / 08:04:21Z and escaped that sweep.
- **BEST**: reuse-after-audit, gap only. Method and censoring discipline already
  exist (`studies/filing-claim-latency-1210.md`, 2026-12-11;
  `studies/git8-prefill-row-outcomes-1214.md`, 2026-12-14 — landed-commit cohorts
  are circular for landing rates, commit time is not hub LANDED time). Sweep-order
  precedent exists for 2026-12-12/13 waves (`studies/git9-wave241-landing-1212.md`:
  READY order == squash order 20/20; `studies/git13-wave266b-landing-1212.md`:
  17 squashes in 41 s, hub order identical). Gap owned here: nobody counted the
  2026-12-14 passes' verdict shares or tested filed/seat/cohort order against
  verdict order on the cycle372 cohort.
- **DATA**: measured 2026-12-14 in this checkout. Tier M/D: `git log HEAD` burst
  commits (committer timestamps tier M; filed time decoded from the row-id prefix
  `t_YYMMDDHHMMSS` tier D). Tier B: this row's brief hub facts (round-2 window,
  38 FIX-last, the two LANDED stamps, round-3 seats, the 08:05:43Z probe) —
  hub per-row READY/LANDED note times are not in this clone
  (`burst/supervisor.py:102-106` drops note `at`), so READY-age bands are
  unscanned here and never imputed from filed time.
- **PLAN**: (1) pin the hub-pass row sets from the brief; (2) census the
  cycle372 landed-commit cohort in HEAD ancestry (filed 06:52-06:58Z band) with
  batch splits and order statistics; (3) band by filed minute, seat band and
  cohort (fillA/fillB); (4) ranked queue rule with deciding numbers;
  (5) limits/unscanned scope; (6) checker runs the brief CHECK + full suite.
- **DONE-10/10**: this file exists; >=5 dated citations; results tables with
  n + rates/medians per round/ground and per band; ranked recipe with deciding
  numbers and a named winner; limits stated; `git status` shows only this file;
  full suite green with the pass count on the RESULT line.

## Question

On 2026-12-14 the burst lander ran sequenced passes over the cycle372 fill
cohort: a round-2 sweep (07:58-08:02Z) that left 38 fill rows FIX-last, a pair of
round-1 rework READYs that LANDED instead (git20/git36, 08:04:21-23Z), and a
round-3 FIX on five seats (git2, git10, git24, git34, git42). What fraction of
the READY cohort did each pass verdict LANDED vs FIX vs pending, does verdict
order follow ready age, seat number or cohort (fillA/fillB) — and what queue
order should a lead use next time?

## Method

Row sets and fields (all dates UTC, 2026-12-14):

- **Hub-pass set H (tier B, this row's brief)**: round-2 sweep window
  2026-12-14T07:58-08:02Z, verdict FIX-last on 38 fill rows (outside-FILES
  ground); escaped LANDED rows git36 `t_2612140657174c5c31` at 08:04:21Z and
  git20 `t_261214065638a45cee` at 08:04:23Z (round-1 rework READYs, proofs
  verified per brief); round-3 FIX seats git2/git10/git24/git34/git42; freeze
  probe 2026-12-14T08:05:43Z: 49 git open (claimed 38, todo 11, double git1),
  blocked 0. H has no READY-cohort denominator in this clone, so shares below
  use the *minimum identifiable denominator* (named verdicts only) and say so.
- **Clone cohort C (tier M/D, this checkout)**: `git log HEAD` commits
  2026-12-14 whose row id decodes to filed 06:52-06:58Z (the cycle372 fillA/
  fillB filing band), deduped by row id, n=31 at HEAD `4fbd469`
  (2026-12-14T08:58:26Z). Sensitivity cohort C-all: same census over
  `git log --all`, n=40 (adds carrier branches whose squashes sit on other
  refs, e.g. the round-3 carriers). C is a landed-commit cohort: landed share
  31/31 by construction at HEAD — usable for order and latency, never as a hub
  landing rate (git8-prefill discipline, 2026-12-14).
- **Time fields**: `filed_at` decoded from the row-id prefix (tier D);
  `commit_at` = committer timestamp (tier M); hub `LANDED_at` only for the two
  named rows (tier B). *Batches* = maximal runs of C commits with no
  commit-time gap over 120 s. *Order stats*: Spearman correlation and inversion
  share between commit order and (a) filed order, (b) seat-number order.
  Ready age (READY stamp -> verdict) is **not measured** in this clone (Limit L2).

## Results

### Pass verdict shares (hub set H, tier B; minimum identifiable denominator)

| Pass (2026-12-14) | Window | LANDED (n) | FIX-last (n) | Identifiable verdicts | LANDED share | FIX share | Pending |
|---|---|---:|---:|---:|---:|---:|---|
| Round 2 sweep | 07:58-08:02Z | 2 (git36 08:04:21Z, git20 08:04:23Z — round-1 rework READYs escaping the sweep) | 38 fill rows, outside-FILES ground | 40 | 2/40 = 5.0% | 38/40 = 95.0% | unscanned (no cohort denominator in clone) |
| Round 3 | after 08:05:43Z probe | 0 named at probe | 5 seats named (git2, git10, git24, git34, git42) | 5 named FIX | — | 5/5 of named = 100% | unscanned |
| Freeze probe | 08:05:43Z | — | — | backlog 49 open (claimed 38, todo 11, blocked 0) | — | — | 49 open is the pending+claimed residue |

Reading: the round-2 pass was a near-total FIX verdict on identifiable rows
(95.0% of the minimum denominator). The two LANDED rows are exactly the rows
whose newest READY answered a round-1 FIX with a rework (carrier) form — the
ground, not queue position, separated LANDED from FIX in this pass.

### Clone cohort C: batches, bands, order (tier M/D, measured 2026-12-14)

HEAD cohort n=31, filed span only 78 s (2026-12-14T06:56:23Z-06:57:41Z),
filed->commit median 5689 s, range 2802-7300 s. By filed order the seats are
strictly ascending (11, 12, 15, ..., 50): **filed order and seat-number order
are the same ordering in this cohort** (filing batch ran in seat order), so
ready-age-proxy and seat predictors cannot be separated here.

| Band | n | Median filed->commit (s) | Committed by probe 08:05:43Z | Share by probe |
|---|---:|---:|---:|---:|
| Filed 06:56Z (= fillA seats in C) | 12 | 6447.5 | 1 (git20) | 1/12 = 8.3% |
| Filed 06:57Z (= fillB seats in C) | 19 | 5626.0 | 2 (git50, git36) | 2/19 = 10.5% |
| Seat 10-19 | 5 | 5715.0 | 0 | 0/5 = 0% |
| Seat 20-29 | 7 | 6479.0 | 1 (git20) | 1/7 = 14.3% |
| Seat 30-39 | 10 | 5660.5 | 1 (git36) | 1/10 = 10.0% |
| Seat 40-50 | 9 | 5524.0 | 1 (git50) | 1/9 = 11.1% |
| Escaped pair git20+git36 | 2 | 3724.0 | 2 | 2/2 = 100% |
| Round-3 five, subsequent carrier commits (--all, tier M) | 4 legs computable + git2 time-only | median 4431.5 (4129, 4328, 4535, 5626) | git10 08:05:10Z, git2 08:05:14Z at/just after probe | commits 08:05:10Z-08:30:59Z |

Batches in C (gap >120 s): B1 n=1 (07:44:23Z git50, legmed 2802 s), B2 n=2
(07:58:33-07:59:30Z git36+git20, legmed 3724 s), B3 n=7 (08:14:28-08:16:07Z,
legmed 4679 s), B4 n=8 (08:29:42-08:32:04Z, legmed 5660 s), B5 n=12
(08:43:50-08:44:50Z, legmed 6442 s), B6 n=1 (08:58:26Z git25, 7300 s).
Batches B3-B5 mix fillA and fillB seats (B3: 2A+5B; B4: 2A+6B; B5: 6A+6B) —
no pass verdicts one cohort cleanly before the other.

Order tests (C, n=31): commit order vs filed/seat order Spearman rho = -0.31,
inversions 284/465 pairs = 61.1% (i.e. later-filed/higher-seat rows landed
earlier slightly more often than not). Sensitivity C-all (n=40): rho = -0.07,
inversions 413/780 = 52.9%. Either way, filed/seat order does not predict
verdict order in this cohort (contrast the 2026-12-12 wave241 FIFO result,
20/20 READY-order — that was READY-stamp order, a field this clone cannot read).

Commit->hub gap for the escaped pair: git36 commit 2026-12-14T07:58:33Z ->
hub LANDED 08:04:21Z = 348 s; git20 commit 07:59:30Z -> hub 08:04:23Z = 293 s
(median 320.5 s, n=2). Order is preserved across both clocks (git36 first),
but the hub stamps are 2 s apart where commits are 57 s apart — hub time is
a recording sweep behind the commits, not per-row work time.

### Deciding numbers

1. **Ground beat queue position.** Round-2 identifiable verdicts split
   38 FIX : 2 LANDED (95.0% / 5.0%, minimum denominator), and the 2 LANDED
   are the rework-form READYs. A bare-study-form READY in this cohort drew
   FIX regardless of seat or filed second.
2. **Filed/seat order is a non-predictor here.** Filed span 78 s over n=31;
   rho = -0.31 (HEAD) / -0.07 (--all), inversions 61.1% / 52.9%. Sorting by
   seat or filed time would misorder roughly half to three-fifths of pairs.
3. **Cohort (fillA/fillB) is a non-predictor.** By-probe committed share
   8.3% (A, 1/12) vs 10.5% (B, 2/19); legmed gap 821.5 s (6447.5 vs 5626.0)
   is batch-position artefact — batches B3-B5 interleave A and B seats.
4. **The round-3 residue landed in the next ordinary batches, not a class
   sweep.** The five named seats' subsequent commits run 08:05:10Z-08:30:59Z
   (median leg 4431.5 s, n=4 computable), interleaved with B3/B4 timing.

## Ranked recipe: the queue rule for the next sweep (winner named)

Weights: landed-verdict yield 0.35, measurability in-clone 0.25, wait avoided
0.25, simplicity 0.15. Scores 1-5.

| Rank | Rule | Yield | Meas. | Wait | Simple | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Ground-first, then READY-age.** Verdict order = (a) landable-form rows first (newest READY answers the last FIX intermediate — carrier/rework form), (b) within a form class, oldest READY stamp first (read live from the hub). Deciding numbers: round-2 split 38 FIX : 2 LANDED on form alone (2026-12-14); the prior FIFO waves (2026-12-12, 20/20) ran inside one form class. | 5 | 4 | 4 | 3 | **4.20** |
| 2 | **READY-age FIFO alone** (hub stamps read live). Deciding numbers for: wave241 20/20 READY-order (2026-12-12). Against: on 2026-12-14 a form-blind queue verdicts 95.0% FIX (38/40) before reaching the landable tail. | 3 | 2 | 5 | 5 | 3.55 |
| 3 | **Seat-number or filed order** (cheapest to compute). Deciding numbers against: rho = -0.31/-0.07, inversion share 61.1%/52.9% (n=31/40, 2026-12-14); filed==seat collinear over a 78 s span, so it cannot even express ready age. | 2 | 5 | 3 | 5 | 3.45 |
| 4 (REJECTED) | **Cohort-first** (fillA before fillB, or per-cohort sweeps). Deciding numbers against: by-probe shares 8.3% vs 10.5% (1/12 vs 2/19); batches B3-B5 mix cohorts 2A+5B / 2A+6B / 6A+6B. | 2 | 5 | 2 | 4 | 3.05 |

Winner: rule 1. It spends the first verdicts where the 2026-12-14 evidence
says LANDED lives (rework-form READYs: 2/2 escaped, median filed->commit
3724 s the fastest batch pair after the singleton), and only then spends
READY-age FIFO inside the remaining class — the ordering the 2026-12-12
waves actually exhibited. Rule 3 is rejected on measurement, not taste:
its predictor is inverted-to-null (rho -0.31, 284/465 inversions).

Falsifiable check for the winner: on the next sweep, stamp each verdict
with (form class, READY age at verdict). If a bare-form row LANDEDs ahead
of a younger rework-form READY in the same pass, or if within-class verdict
order departs from READY-age order by more than the tie band (adjacent
stamps <=2 s, cf. the 08:04:21/23Z pair), rule 1 is wrong and re-rank.

## Limits / unscanned scope

- **L1. Hub denominator unscanned.** Round-2's true READY-cohort size is not
  in this clone; 38/40 = 95.0% uses the minimum identifiable denominator
  (named FIX + named LANDED). The true FIX share is <=95.0% if unscanned
  verdicts exist; pending counts per pass are unscanned. All hub-pass
  numbers are tier B (this row's brief, 2026-12-14).
- **L2. READY stamps unscanned.** Ready age per row is not read here
  (`burst/supervisor.py:102-106` drops note `at`; no board export in clone).
  The "ready age" predictor is therefore tested only via its filed proxy —
  which is collinear with seat (78 s span, strictly ascending) and predicts
  nothing (rho -0.31). A hub-side READY-age test remains open.
- **L3. Commit time is not LANDED time.** Commit->hub gaps for the escaped
  pair are 348 s / 293 s (n=2, 2026-12-14); batch leg medians (2802-7300 s)
  measure wait-to-batch as much as work. C landed shares are 100% by
  construction at HEAD.
- **L4. C-all sensitivity scope.** The --all census (n=40) includes carrier
  commits on non-HEAD refs up to 2026-12-14T09:07Z; git2's round-3 carrier
  commit (2026-12-14T08:05:14Z) carries no row id in its subject, so its
  filed leg is not computable (time-only citation, no imputation).
- **L5. Small n.** Escaped pair n=2, round-3 legs n=4, probe-band shares
  rest on 1-2 rows per band. Rates are minimum-denominator readings of one
  morning's passes, not fleet constants.
- Fleet repo only; no engine/bot code, keys or account ids; this study file only.

## Dated sources (reference date 2026-12-14; tool sources within 60 d, method within 2 y)

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief: round-2 sweep 07:58-08:02Z 38 FIX-last outside-FILES; git36 `t_2612140657174c5c31` LANDED 08:04:21Z, git20 `t_261214065638a45cee` LANDED 08:04:23Z; round-3 FIX git2/git10/git24/git34/git42; probe 08:05:43Z 49 open (38 claimed, 11 todo, blocked 0) | 2026-12-14 | Tier-B hub pass set H |
| S2 | `git log HEAD` census at HEAD `4fbd469` (2026-12-14T08:58:26Z): C n=31, batches B1-B6, filed span 78 s, rho -0.31, inversions 284/465 | 2026-12-14 | Tier M/D cohort numbers |
| S3 | `git log --all` census: C-all n=40, rho -0.07, inversions 413/780; round-3 carrier commits git10 08:05:10Z, git2 08:05:14Z, git24 08:08:52Z, git42 08:13:03Z, git34 08:30:59Z | 2026-12-14 | Sensitivity + round-3 rows |
| S4 | `studies/git8-prefill-row-outcomes-1214.md` (landed-commit circularity, commit vs hub LANDED gap 115-121 s n=2) | 2026-12-14 | Method discipline for C |
| S5 | `studies/filing-claim-latency-1210.md` (censoring lower bounds, hub times not in clone) | 2026-12-11 | Method |
| S6 | `studies/git9-wave241-landing-1212.md` (READY order == squash order 20/20, FIFO) | 2026-12-12 | Prior-wave READY-order evidence |
| S7 | `studies/git13-wave266b-landing-1212.md` (17 squashes in 41 s, hub order identical to git order) | 2026-12-13 | Prior-wave sweep shape |
| S8 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) | 2026-12-10 (read 2026-12-14) | Why READY stamps are unscanned |
| S9 | `tests/test_git36_round49_filing_pace_1214.py:102-105` (study-door checker absent; note ships in deliverable) | 2026-12-14 | FIRST-GO form precedent |
| S10 | `tests/test_git28_lander_squash_share_1214.py` (2026-12-14 wave window, 70 landings since 04:02:36Z BASE, files_of ground for FIX rounds) | 2026-12-14 | Wave context + FIX ground |

In-threshold tally: 10 dated sources, 2026-12-10 to 2026-12-14 (all within 60 days).

## CHECK

`test -f studies/git36-lander-sweep-share-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-lander-sweep-share-1214.md) -ge 5 && python3 -m pytest -q`
