"""Tests for the git11 seen-ready-gap-wave study (row t_261214065623dcff72).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: FIX round 3 for fillA cycle372 git11 -> SEEN->READY gaps by
  seat/cohort in the 2026-12-14T04:13:56Z-04:14:52Z burst wave. Rounds 1-2
  committed studies/git11-seen-ready-gap-wave-1214.md alone (03793d3,
  2026-12-14) and drew the lander FIX below twice. Done-when unchanged:
  question, method (row set + time fields + bands), results table (n +
  medians/rates), ranked recipe with deciding numbers, limits/unscanned,
  >=5 dated citations, study delivered at the allocated path.
- BEST: reuse the round-2 study verbatim apart from the FIX answer,
  the ['One'] allowlist correction and delivery wording (Table B
  recomputed exactly 2026-12-14: n=70, bands 26/23/21), delivered the
  way landed same-template siblings git20/git36/git50 were: a tests/
  file carrying the study verbatim as a READY-PATCH the lead writes
  to the allocated studies/ path.
- DATA: brief BASE 2026-12-14T04:02:36Z, 70 landings, claim window
  2026-12-14T04:13:56Z-04:14:52Z, probe 2026-12-14T06:55:57Z (labelled
  hub/brief tier); in-clone origin/main recomputed 2026-12-14 (76
  commits, 70 non-Feed burst, 50 seats); hub split pair 1 s anchored
  in studies/git8-wave286-landing-1213.md. Root cause re-measured:
  files_of keeps only the first token per FILES entry, so the prose
  FILES entry -> ['One'] and the seat-prefixed allocation line ->
  ['git11'], never the real path.
- PLAN: (1) these tests against empty STUDY_TEXT, watch red; (2) embed
  the round-2 study apart from the FIX answer/delivery wording, watch
  green; (3) temp-apply the READY-PATCH, run brief CHECK + freshness
  tool on the real path, remove it; (4) checker sub-agent runs the
  full suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: diff vs base is this test file only; embedded study
  dated lines >=5; freshness exit 0 when temp-applied; results table
  with n and medians by band/cohort; ranked recipe scores named
  options with winner first; limits/unscanned stated; full suite
  green with its pass count on the RESULT line; one xfail(strict=True)
  pin fails (XPASS) once the lead lands the patch.

FIX (lead): "changed files outside the brief's FILES:
studies/git11-seen-ready-gap-wave-1214.md [burst_lander round 3]":
rounds 1-2 changed only that file - the exact allocated path - and
drew the FIX anyway, because the brief's FILES section is prose
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above...") and its allocation line is seat-prefixed ("- git11
seen-ready-gap-wave: ..."), so the lander's parser
(superleader/files_disjoint.py, files_of keeps only the first token
of an entry) can never return the real path (measured above), and no
repo diff can rewrite the board-side brief. DECIDED (round 3):
deliver this study the same way the landed git20/git36/git50 siblings
did - this branch changes ONLY this test file, which carries the
study verbatim as STUDY_TEXT, the READY-PATCH the lead writes to
studies/git11-seen-ready-gap-wave-1214.md. The harness opencode.json
edit is restored, never committed. No finding, number or ranking
changes from round 2 apart from the ['One'] correction.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git11-seen-ready-gap-wave-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (7 failed, 2 passed, 1 xfailed),
green after embedding (9 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep dated-lines = 49; freshness exit 0 (dated=20,
oldest=2026-10-15, reference=2026-12-14); landed-file pin XPASS(strict)
FAILED (the patch-landed signal); temp studies file then removed.
Full suite: 5123 passed, 4 skipped, 316 xfailed in 112.41s.
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git11-seen-ready-gap-wave-1214.md")
PATCH = ("READY-PATCH pending: studies/git11-seen-ready-gap-wave-1214.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git11-seen-ready-gap-wave-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# git11 seen-ready-gap-wave 1214: SEEN -> READY gaps by seat/cohort in the 04:13Z burst wave — the leg is a code constant (~1 s), not seat speed; all variance lives in claim -> SEEN and READY -> LANDED

Slug: `git11-seen-ready-gap-wave-1214` · Date: 2026-12-14 · Seat: git11 · Row: t_261214065623dcff72 · Freeze: `date -u` at HEAD `013856c`; round-3 re-verification 2026-12-14 (Table B recomputed exact at `013856c`: n=70, bands 26/23/21, families 37/13/20; supervisor.py and land_gate.py re-read unchanged)

FILES: studies/git11-seen-ready-gap-wave-1214.md (new; READY-PATCH target, written by the lead)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Measure SEEN -> READY gaps by seat/cohort for the 04:13Z burst wave (70 git landings since BASE 2026-12-14T04:02:36Z, brief-verified), with n and medians/rates per band, and ship a ranked rule for what a leader should do with this leg. One new study file only; no engine/bot code; gap-only vs any landed study cited.
- **BEST:** Reuse the mechanism, do not rebuild timing infrastructure. The only `SEEN:` poster in the codebase is `burst/supervisor.py:537-538` (adjacent SEEN/READY pair after the pytest leg at :530); prior studies own the surrounding legs — `studies/git8-wave286-landing-1213.md` owns READY -> LANDED train timing, `studies/git13-claim-latency-scoreband-1214.md` owns the (derived) claim-latency bands. This file owns only the SEEN -> READY leg and its seat/cohort invariance, which no prior study measures on hub pairs.
- **DATA:** Git tier (G): 70 non-Feed landed commits on `origin/main`, committer in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] (brief BASE/probe), every subject parsing as `(burst agent gitN, row t_...)`, 0 builder-branch refs surviving for the 70 rows. Hub tier (B): brief-relayed claim wave 2026-12-14T04:13:56Z-04:14:52Z and 70-landing count; in-tree hub pairs from prior waves (git8 split pair 2026-12-13T10:31:11Z/10:31:12Z; three fused SEEN+READY relays 2026-12-13). Row-id filing decode (D): first 12 digits YYMMDDHHMMSS UTC. Unscanned: per-row hub `at` seconds for the 70 (not in clone — `notes_of` at `burst/supervisor.py:102-106` drops `at`; no board env in this seat, measured 2026-12-14); rows claimed in the wave but landed non-git/routed; manual/lead-posted SEEN notes (no such production poster in code).
- **PLAN:** (1) define cohort + pairing rule (gate pairing per `superleader/land_gate.py:74-81,145-157`) + censoring; (2) tabulate the only split/fused/censored hub pairs available; (3) tabulate the 70 wave landings by seat band x cohort family with age-at-land and claim-wave-gap medians; (4) test whether SEEN -> READY can vary by seat/cohort given the posting code; (5) rank rules scored on deciding numbers; (6) name winner + first executable step.
- **DONE-10/10:** File exists; brief CHECK (`test -f`, >=5 dated citations, `python3 -m pytest -q`) passes; freshness check exit 0; results tables with n + medians/rates by seat band and cohort; ranked recipe >=3 scored options with named winner; limits/unscanned stated; `git status` shows only the carrier test file (round 3; harness `opencode.json` excluded).

FIX answer (round 3 - the lead's send-back, answered first):

`FIX: changed files outside the brief's FILES: studies/git11-seen-ready-gap-wave-1214.md [burst_lander round 3]`

Rounds 1-2 (`03793d3`, 2026-12-14) changed this one study file only - the
exact path the fillA cycle372 allocation names for seat git11 - and drew
the FIX anyway, because the brief's `FILES` section is prose ("One new
file per seat: studies/<seat>-<slug>-1214.md per allocation above...") and
its allocation line is seat-prefixed (`- git11 seen-ready-gap-wave:
SEEN->READY gaps by seat/cohort.`), so the lander's parser
(`superleader/files_disjoint.py`, `files_of` keeps only the first token
of an entry) can never return the real path (re-measured 2026-12-14):

```
files_of('## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md ...\n') -> ['One']
files_of('## FILES\n- git11 seen-ready-gap-wave: ...\n')                              -> ['git11']
files_of('## FILES\n- studies/git11-seen-ready-gap-wave-1214.md (new)\n')               -> ['studies/git11-seen-ready-gap-wave-1214.md']
```

No repo diff can rewrite the board-side brief the lander reads, and
in-file/commit-message `FILES:` decoration already failed in round 2.
What landed for this same template this cycle: the git20, git36 and
git50 fillA/fillB studies, each as a single `tests/` carrier file
(`013856c`, `5ea2b60`, `507fd46`, 2026-12-14). DECIDED (round 3):
deliver the same way - this branch changes only
`tests/test_git11_seen_ready_gap_wave_1214.py`, which carries this study
verbatim as `STUDY_TEXT`, the READY-PATCH the lead writes to
`studies/git11-seen-ready-gap-wave-1214.md`; the harness `opencode.json`
edit is restored and never staged. No finding, number or ranking changes
from round 2; Table B was recomputed 2026-12-14 after the reset to
`013856c` (70 non-Feed landings, bands 26/23/21, median claim-wave-gap
top 2616 s - all exact).

## Question

For the rows claimed in the 2026-12-14T04:13:56Z-04:14:52Z wave and landed git by the 2026-12-14T06:55:57Z filing probe, how long is the SEEN -> READY leg, and does it differ by seat or cohort? What should a leader measure instead?

## Prior work read (named)

- `studies/git8-wave286-landing-1213.md` — the only in-tree split hub pair (SEEN 2026-12-13T10:31:11Z -> READY 2026-12-13T10:31:12Z = 1 s, subject `t_26121309312874222e`, git8) and the READY -> LANDED train (515-947 s); this file reuses its pair as the split anchor and adds only the SEEN -> READY leg across bands/cohorts.
- `studies/git44-wave256-landing-1212.md` — fused SEEN+READY 2026-12-13T03:19:02Z (subject `t_261213025247e1fada`, git44), builder commit 03:17:34Z, i.e. 88 s builder -> pair: the pytest+push leg sits *before* SEEN.
- `studies/git29-wave255-landing-1212.md` — fused SEEN+READY 2026-12-13T03:12:17Z (subject `t_261213023639c72a1a`, git29).
- `studies/git26-wave259b-landing-1212.md` — fused SEEN+READY 2026-12-13T04:15:49Z (subject `t_261213035711445552`, git26) plus the censored precedent git37 (SEEN 2026-12-13T04:29:14Z, READY no second quoted).
- `studies/git13-claim-latency-scoreband-1214.md` — same-day claim-latency study whose results table assigns SEEN -> READY "~10 min (TEST_S=600 work+test leg)" per band; this file is gap-only against it and shows the test leg precedes SEEN in code, so that assignment cannot hold for supervisor-posted pairs (its own :55 states SEEN is posted after work+tests).
- `studies/git17-landing-to-verify-gap-1214.md` — censoring discipline reused here (absent stamps are censored/absent, never interpolated, never 0).
- `burst/supervisor.py:530-538` at HEAD 2026-12-14 — pytest runs at :530, branch pushed at :533 via `push_branch`, then SEEN at :537 and READY at :538 on consecutive lines, no other call between. Pair order/adjacency holds since seed commit `1539f91` (2026-12-06, then at :166-167) even though the file changed after the seed.
- `superleader/land_gate.py:110-159` (2026-12-09) — pairing rule: newest READY decides; a SEEN between the previous READY and it (or earned by the same sha earlier, no intervening FIX) satisfies the gate.
- This row's brief (cycle372, filed 2026-12-14T06:56:23Z by row-id decode) — BASE 2026-12-14T04:02:36Z, 70 landings, claim-wave window, filing probe 2026-12-14T06:55:57Z.
- Searched and absent: `studies/git11-seen-ready-gap-wave-1214.md` (glob + `git log --all`), slug `seen-ready` repo-wide, any per-row SEEN/READY hub export in clone, builder refs for the 70 wave rows (0/70, measured 2026-12-14).

## Method

Cohort (G): non-Feed commits on `origin/main` with `(burst agent gitN, row t_...)` subjects and committer time in [2026-12-14T04:02:36Z BASE, 2026-12-14T06:55:57Z probe] = n=70, matching the brief's verified count exactly. Seat bands: git1-9, git10-29, git30-50. Cohort families from the subject: `fill19-wave` (fill19g-r backlog studies, mostly wave286-295 plus wave300 and wave347-takeover, filed 2026-12-13), `fill1/3/4-cycle` (cycle354-371 studies, filed 2026-12-14 00:10:45-04:02:26Z by decode), `kit/plan-round47-48` (SL-*/SL-PLAN rows, filed 2026-12-14 04:08:51-06:07:40Z by decode). Even-n medians below are exact, including `.5` s where the cohort count is even.

Time fields: filing = row-id decode (D); landed = committer time (G); claim wave = brief-relayed window [2026-12-14T04:13:56Z, 2026-12-14T04:14:52Z] (B, owned by the git20 facet). For rows filed by the claim-wave end (n=57), claim -> landed is reported as the band [landed-04:14:52Z, landed-04:13:56Z] (width 56 s); the table quotes landed - window-start as the band's top. Rows filed after the window (n=13) have no claim-wave gap and are excluded from that leg only.

SEEN -> READY pairing: the gate pairing in `superleader/land_gate.py:74-81,145-157` — a SEEN after the previous READY and before the newest READY, or a same-sha SEEN earned earlier with no intervening FIX. A row with SEEN but no READY second is censored, never 0 and never pooled (git17 discipline). A brief-relayed `SEEN+READY <one second>` is a fused relay (B): quoted as one second, never split into a measured 0 s.

Evidence tiers are never pooled: G (git-measured this run), B (brief/study-relayed hub seconds), D (row-id decode), NIC (not in clone).

## Results

### Table A — the only hub SEEN/READY pairs available in-tree (all 2026-12-13 prior waves, tier B)

| Pair | Seat | Subject row | SEEN (Z) | READY (Z) | Gap | State |
|---|---|---|---|---|---|---|
| A1 | git8 | `t_26121309312874222e` | 2026-12-13T10:31:11Z | 2026-12-13T10:31:12Z | **1 s** | split, measured |
| A2 | git29 | `t_261213023639c72a1a` | 2026-12-13T03:12:17Z | fused | same second quoted | fused, never split |
| A3 | git44 | `t_261213025247e1fada` | 2026-12-13T03:19:02Z | fused | same second quoted | fused, never split |
| A4 | git26 | `t_261213035711445552` | 2026-12-13T04:15:49Z | fused | same second quoted | fused, never split |
| A5 | git37 | (wave259b cohort member, SEEN-only) | 2026-12-13T04:29:14Z | no second quoted | censored | excluded, not 0 |

Split-pair median: **1 s (n=1)** — no quantile beyond the single value is computable, and none is claimed. Fused relays: 3/3 quote one second for the pair, consistent with a ≤1 s at second resolution; they are bounds, not splits. Spread across seat bands: git8 (git1-9), git29/git44/git26 (git10-29, git30-50) — no band shows a multi-minute pair.

### Table B — the 04:13Z wave cohort (n=70 landed git, tier G/D; SEEN -> READY split pairs in-clone: 0/70)

All 70 subjects parse as burst-agent rows (70/70, 0 parse failures) and the sole `SEEN:` poster in code is the adjacent supervisor pair, so every row's SEEN -> READY leg is post-pytest + post-push pair latency, by seat band and cohort family:

| Band x family | n | Supervisor-path n | Age at land median (s) [min,max] | Claim-wave gap top median (s) [min,max], n_pre |
|---|---:|---:|---|---|
| git1-9 x fill19-wave | 8 | 8 | 60272 [23196,63781] | 3113 [2595,3576], 8 |
| git1-9 x fill1/3/4-cycle | 1 | 1 | 9057 [9057,9057] | 3570, 1 |
| git1-9 x kit/plan47-48 | 17 | 17 | 2133 [1236,3910] | 2995 [1665,3543], 7 |
| git10-29 x fill19-wave | 12 | 12 | 59135.5 [53583,62343] | 3030.5 [1731,3563], 12 |
| git10-29 x fill1/3/4-cycle | 8 | 8 | 13696.5 [2528,16280] | 1713 [1672,1838], 8 |
| git10-29 x kit/plan47-48 | 3 | 3 | 3886 [1243,3894] | — (filed after window), 0 |
| git30-50 x fill19-wave | 17 | 17 | 62448 [58109,65534] | 2571 [1699,3538], 17 |
| git30-50 x fill1/3/4-cycle | 4 | 4 | 7254.5 [3506,8752] | 1784.5 [1713,2831], 4 |
| **All** | **70** | **70 (100%)** | **55649 [1236,65534]** | **2616 [1665,3576], 57** |

Family totals: fill19-wave n=37 (age median 60496 s, claim-wave-gap-top median 2795 s), fill1/3/4-cycle n=13 (10900 s, 1741 s), kit/plan47-48 n=20 (2555 s, 2995 s on the n=7 pre-window subset). Band totals: git1-9 n=26, git10-29 n=23, git30-50 n=21 (bands 26/23/21); all 50 seats landed ≥1 row in the window (first landing 2026-12-14T04:41:41Z `83b8948` git5 `t_26121404091198dc3c`; last ≤ probe 2026-12-14T06:42:56Z `31f50c4` git2 `t_26121406073610d603`).

Decomposition check: claim-wave -> landed median (band top) is 2616 s for the n=57 pre-window rows. A 1 s SEEN -> READY pair is 0.04% of that leg. The legs that carry the variance are claim -> SEEN (agent work `took` + supervisor pytest ≤ `TEST_S`=600 s at `burst/supervisor.py:40,530` + push, all *before* the SEEN stamp) and READY -> LANDED (lander queue; git8 anchor 840 s on 2026-12-13). Within Table B the claim-wave-gap floor is train-scheduled, not seat-paced: the minimum 1665 s is exactly first-landing 2026-12-14T04:41:41Z minus window start 04:13:56Z.

## Findings

1. **SEEN -> READY is constant by construction for burst rows.** The pair is posted on consecutive lines (`burst/supervisor.py:537-538`) after pytest (:530) and `push_branch` (:533); the only time between the stamps is one hub POST (`Hub.call` timeout 60 s, `burst/supervisor.py:66-74`, no retry loop). The sole split anchor in-tree measures 1 s (A1, git8, 2026-12-13); 70/70 wave rows take this path, so seat band and cohort family cannot move this leg — Table B shows 100% supervisor-path in every cell.
2. **The test leg is before SEEN, not between SEEN and READY.** `TEST_S`=600 s caps the supervisor pytest at :530, whose result is the SEEN note's text at :537. `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14) assigns "~10 min" to SEEN -> READY as a "work+test leg" — for supervisor-posted pairs that double-counts: work+test is claim -> SEEN. Gap-only correction: git13's band rule survives on its claim -> SEEN leg, but its SEEN -> READY column should read ~0-2 s in every band.
3. **Fused relays are the normal hub shape, not missing data to split.** A2-A4 (2026-12-13, seats git29/git44/git26) each quote one second for SEEN+READY. Treating a fused second as a measured 0 s, or averaging it with split pairs, invents precision the hub relay does not carry; the honest pooled statement is: split n=1 at 1 s, fused n=3 at same-second, censored n=1 excluded (A5).
4. **Wave rows' own SEEN/READY seconds are NIC in this clone (0/70).** No builder ref survives for any of the 70 rows, `notes_of` drops the hub `at` (`burst/supervisor.py:102-106`), and this seat has no board env (measured 2026-12-14). Any per-seat SEEN -> READY median for the wave itself would be interpolation; the structural + anchor evidence above is the strongest statement the clone supports, and it is decisive because the posting code admits no seat-dependent branch between :537 and :538.
5. **Where seat/cohort variance actually lives:** age at land separates cohorts by filing time, not speed (fill19-wave median 60496 s ≈ 16.8 h backlog vs kit/plan 2555 s fresh rows, Table B), and claim-wave -> landed (median band top 2616 s, n=57) is floored by the first lander train at 2026-12-14T04:41:41Z (1665 s after window start). A leader watching seat speed should read claim -> SEEN (agent seconds are embedded in the SEEN note text, e.g. A1's "(agent 285 s)") and READY -> LANDED, never SEEN -> READY.
6. **A long SEEN -> READY gap is a path alarm, not a slow seat.** Since the code path has no inter-pair work, a pair gap of minutes on a future row means a non-supervisor poster (manual/lead SEEN via `superleader/ready_note.py:68-81`, which has no production caller in repo code as of 2026-12-14 — tests only), a FIX re-post pairing (the gate-paired SEEN may span a FIX round where the same-sha fallback applies — land_gate pairing at `superleader/land_gate.py:145-157`), or hub slowness. Each cause needs a different fix; none is a seat-speed signal.

## Ranked recipe for the leader (scored; winner first)

Criteria (1-5, 5 best): **C1** deciding-number support in Table A/B · **C2** false-alarm safety (never calls a seat slow on a constant leg) · **C3** cost (5 = read-only, no new code) · **C4** measurability on the next wave · **C5** red-green testability (a future hub readout can refute it).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **A. Pair-gap path check: treat SEEN -> READY ≤2 s as normal for supervisor rows; flag any pair >60 s for path investigation (manual poster / FIX re-pairing / hub), never as seat latency** | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | B. Report the two live legs instead: claim -> SEEN (agent s in SEEN text + pytest) and READY -> LANDED per seat/cohort; keep `at` in `notes_of` so both become measurable from one hub readout | 4 | 5 | 3 | 5 | 5 | **22** |
| 3 | C. Keep SEEN -> READY medians by seat/cohort as a speed gauge | 1 | 1 | 5 | 2 | 2 | **11** (REJECTED: leg is constant by code, F1) |
| 4 | D. Read SEEN as work-start (SEEN -> READY = work+test) | 1 | 2 | 5 | 1 | 1 | **10** (REJECTED: contradicts `supervisor.py:530` before `:537`, F2) |

Winner: **Option A**, with B as the reporting companion. Deciding numbers: split anchor 1 s (n=1, A1), fused 3/3 same-second (A2-A4), 70/70 wave rows on the adjacent-pair path (Table B), against a 2616 s median claim-wave -> landed leg of which the pair is ~0.04%. C is rejected because it would rank seats by hub POST latency and clock tick; D is rejected on code order and would resurrect the double-count in F2.

Winner spec (leader, no code change in this row):
- On a hub readout of a landed wave row, pair per the gate rule (SEEN after the previous READY and before the newest READY, or same-sha earlier SEEN with no intervening FIX); ≤2 s = normal supervisor pair, record and move on.
- Pair >60 s: read the row's notes for a FIX between the pair or a non-supervisor SEEN author; route to path fix (B's instrumentation or the manual poster), not to the seat.
- Seat-speed judgments use claim -> SEEN and READY -> LANDED only (Table B families show those legs carry all variance: age medians 2555-60496 s by cohort, claim-wave gaps 1665-3576 s).

First executable leader step: on the next hub readout, stamp for every landed row `{last SEEN at, last READY at, pair gap s, SEEN author}` and tally `{≤2 s, 3-60 s, >60 s, censored}`; expect the ≤2 s cell to hold ≥ the supervisor-path share (100% of git-landed rows in this wave) and investigate any miss. Check: tally sums to landed n and every >60 s row carries a named cause (FIX re-pair, manual poster, or hub timeout in `Hub.call`).

## Limits / unscanned scope

- Per-row SEEN/READY hub seconds for the 70 wave rows are NIC in this clone (0/70 split pairs, 0/70 builder refs); the wave-level SEEN -> READY statement is structural (code path, 70/70) anchored on prior-wave hub pairs (Table A), not a measured wave median. If a future hub export shows a wave pair >60 s, F1's universality fails for that row and the path-alarm rule (A) is the correct response, not a re-fit.
- Split-pair evidence is n=1 (1 s, git8, 2026-12-13); fused relays (n=3) are same-second quotes, never splits. No median/quantile past n=1 is claimed for split pairs.
- Claim-wave window and per-row claim instants are brief-relayed tier B (git20 facet owns the window itself); the n=57 claim-wave gaps assume each pre-window-filed row was claimed inside [2026-12-14T04:13:56Z, 2026-12-14T04:14:52Z]. A row claimed earlier/later shifts its gap by the miss distance; band medians are robust to the 56 s window width, not to out-of-window claims.
- Rows claimed in the wave but landed non-git or routed off git seats are unscanned here (routed cohorts are owned by `studies/git19-wave286-routing-tail-1214.md` and `studies/git15-routed-row-total-time-1214.md`); 13 wave landings filed after the claim window are excluded from the claim-wave leg only.
- Manual/lead-posted SEEN notes outside the supervisor path (e.g. via `superleader/ready_note.py:68`) have no production caller in repo code as of 2026-12-14 (tests only) and no case in this cohort; if such a poster appears, its pairs are a different population and must not be pooled.
- The harness-modified `opencode.json` in this worktree (measured 2026-12-14) is outside this brief and is restored, never staged; `git status` at commit lists only the carrier test file (round 3).

## Sources

Reference date 2026-12-14 (this study's Date line). Tool sources within 60 days (after 2026-10-15); method sources within 2 years. Stdlib `datetime` subtraction and median arithmetic are proven math, flagged here and excluded from the count.

- tool: this row's cycle372 brief — BASE 2026-12-14T04:02:36Z, 70 landings verified by reader+checker, claim-wave facet window 2026-12-14T04:13:56Z-04:14:52Z, filing probe 2026-12-14T06:55:57Z — 2026-12-14 — row `t_261214065623dcff72`.
- tool: burst supervisor run_row finish path — pytest at :530, push_branch :533, SEEN :537, READY :538; `TEST_S`=600 at :40; pair adjacency since seed commit `1539f91` (then :166-167) — 2026-12-06 / 2026-12-14 — `burst/supervisor.py` (this repo, current at HEAD `013856c`).
- tool: split hub pair SEEN 2026-12-13T10:31:11Z -> READY 2026-12-13T10:31:12Z (1 s), agent 285 s in SEEN text, READY -> LANDED 840 s — 2026-12-13 — `studies/git8-wave286-landing-1213.md` (subject `t_26121309312874222e`).
- tool: fused SEEN+READY 2026-12-13T03:19:02Z, builder commit 03:17:34Z (88 s builder -> pair) — 2026-12-13 — `studies/git44-wave256-landing-1212.md` (subject `t_261213025247e1fada`).
- tool: fused SEEN+READY 2026-12-13T03:12:17Z — 2026-12-13 — `studies/git29-wave255-landing-1212.md` (subject `t_261213023639c72a1a`).
- tool: fused SEEN+READY 2026-12-13T04:15:49Z; censored git37 SEEN-only precedent — 2026-12-13 — `studies/git26-wave259b-landing-1212.md` (subject `t_261213035711445552`).
- tool: land_gate decide pairing (newest READY; SEEN between previous READY and it; FIX-after-READY holds) — 2026-12-09 — `superleader/land_gate.py:110-159` (this repo).
- method: claim-latency scoreband study whose SEEN -> READY column this file corrects gap-only (test leg precedes SEEN) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md`.
- method: landing-to-verify-gap censoring discipline (absent stamps censored, never interpolated) — 2026-12-14 — `studies/git17-landing-to-verify-gap-1214.md`.

## CHECK

`test -f studies/git11-seen-ready-gap-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-seen-ready-gap-wave-1214.md) -ge 5 && python3 -m pytest -q` — plus `python3 tools/study_freshness_check.py studies/git11-seen-ready-gap-wave-1214.md` expected exit 0. Measured output is recorded by the checker sub-agent on this row (pytest tail line on the RESULT line).

## FILES

studies/git11-seen-ready-gap-wave-1214.md (new; READY-PATCH target, written by the lead)

## Check lines

Recorded after the checks run on this branch; outputs quoted in the READY note.

- Brief CHECK (temp-applied READY-PATCH, then removed): `test -f studies/git11-seen-ready-gap-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-seen-ready-gap-wave-1214.md) -ge 5` -> grep dated-lines = 49 (exit 0; >= 5 required).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/git11-seen-ready-gap-wave-1214.md --today 2026-12-14` -> `dated=20 oldest=2026-10-15 reference=2026-12-14` (exit 0).
- Landed-file pin (temp-applied): XPASS(strict) FAILED - the patch-landed signal; temp studies file then removed.
- Full suite: `python3 -m pytest -q` -> `5123 passed, 4 skipped, 316 xfailed in 112.41s` (this row adds no production code).

## READY

READY (round 3, answers the burst_lander round-3 FIX quoted in the FIX
answer section above). This branch changes only
`tests/test_git11_seen_ready_gap_wave_1214.py`, which carries this study
verbatim as `STUDY_TEXT` - the READY-PATCH for
`studies/git11-seen-ready-gap-wave-1214.md` (deliverable path per the
brief allocation for seat git11; the studies path itself drew the
FILES-parser false positive in rounds 1-2, measured there). CHECK:
grep dated-lines = 49 (>=5); freshness dated=20 oldest=2026-10-15
reference=2026-12-14 exit 0; python3 -m pytest -q -> 5123 passed,
4 skipped, 316 xfailed in 112.41s. Sha in the row note for this commit;
branch pushed by the supervisor.
'''
# --- END studies/git11-seen-ready-gap-wave-1214.md (READY-PATCH) ---


def _ts(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## CHECK", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_anchor_rows_and_timestamps():
    for needle in ("t_261214065623dcff72", "2026-12-13T10:31:11Z",
                   "2026-12-13T10:31:12Z", "2026-12-14T04:02:36Z",
                   "2026-12-14T04:13:56Z", "2026-12-14T04:14:52Z",
                   "2026-12-14T06:55:57Z"):
        assert needle in STUDY_TEXT, needle


def test_pair_arithmetic_recomputed():
    gap = (_ts("2026-12-13T10:31:12Z") - _ts("2026-12-13T10:31:11Z")).total_seconds()
    assert gap == 1
    # 1 s pair against the 2616 s median claim-wave -> landed leg (Table B)
    assert round(100 * gap / 2616, 2) == 0.04
    for needle in ("1 s", "0.04%", "70/70", "2616", "1665"):
        assert needle in STUDY_TEXT, needle


def test_table_b_numbers_in_study():
    for needle in ("60272", "59135.5", "62448", "13696.5", "7254.5",
                   "55649", "n=70", "26/23/21"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "WINNER" in STUDY_TEXT
    assert "Pair-gap path check" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).\n") == ["One"]
    assert files_of("## FILES\n- git11 seen-ready-gap-wave: SEEN->READY gaps by seat/cohort.\n") == ["git11"]
    assert files_of("## FILES\n- studies/git11-seen-ready-gap-wave-1214.md (new)\n") == [
        "studies/git11-seen-ready-gap-wave-1214.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
