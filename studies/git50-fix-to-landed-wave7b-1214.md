# git50 fix-to-landed-wave7b 1214: FIX->READY->LANDED paths on the wave-7 second cohort (the 8 fill18 refills opened 0 FIX legs and collapsed to one leg, median 1437 s)

Study date: 2026-12-14

Slug: `git50-fix-to-landed-wave7b-1214` · Seat: git50 · This row: `t_261214121402f077e5`
(SL-GOAL fill23 cycle396; row-id decode filed 2026-12-14T12:14:02Z, tier D) · Scope: of the
fifteen rows that landed git in the wave-7 batch of 2026-12-14 (hub land window
2026-12-14T12:01:09-43Z, tier B; git squash committers 11:58:01-48Z, tier M), the **second
cohort** is the eight fill18 refills filed 11:34:28-49Z (git2,5,21,23,24,26,30,50); the
**first cohort** is the seven earlier filings (git17 08:24:01Z, git15 08:43:38Z, git6
09:19:39Z, git8 09:19:43Z, git6-second-row 09:23:33Z, git9 09:23:33Z, git41 10:22:28Z), whose
FIX paths the in-flight git46 `fix-to-landed-wave7` study owns. Question answered here: what
FIX->READY->LANDED path did the second cohort take — did a FIX leg open at all, what legs are
computable in-clone — and which single rule keeps a second-cohort row out of the
FIX->re-READY leg entirely? Gap-only vs the in-flight wave-7 siblings: git30 classified the
batch's four FIX recoveries and the form split (cited, not duplicated), git46 owns the
first-cohort leg decomposition (in flight, cited not duplicated), git24 owns READY->LAND
speed, git12 claimed->land cycle time, git23/git17 verdict timing/ordering, git26 squash
share, git15 seat claim age, git41 seat pace, git2/git42 refill claim latency, git20 pulse
releases, git16/git21 HELP escape. This file owns the second cohort's path decomposition
only: whether the FIX->READY leg opened, what the path collapsed to, and the deciding rule.

FILES: studies/git50-fix-to-landed-wave7b-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git50-fix-to-landed-wave7b-1214.md` answering the fill23
  cycle396 git50 allocation: FIX->READY->LANDED paths wave-7 second cohort. Done-when:
  question; method (row sets + time fields, bands); results table (n + medians/rates); ranked
  recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green;
  only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact question is this seat's
  own `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14): row-id decode for filed times
  (tier D), git committer times for squashes (tier M), own-row `burst_lander round N` markers
  as the only own-row FIX evidence (tier Mq), and the NIC boundary at
  `burst/supervisor.py:102-106` (`notes_of` drops the event `at`). The wave-7 cohort
  definition, the fifteen squashes and the four FIX recoveries are already fixed by
  `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14) — cited, not re-derived.
  Gap this file fills: no row has decomposed the *second* cohort's path (the 8 fill18 refills
  filed 11:34Z): whether a FIX->READY leg opened at all on it, what its computable leg is,
  and how the zero-FIX cohort should be quoted and handled.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `bc4c772` (committer
  2026-12-14T17:08:42Z) with stdlib `datetime` and `git log` over committer times (tier M) and
  row-id filed decode (tier D). Per-row FIX/READY note seconds are NIC in this clone
  (`burst/supervisor.py:102-106`, read 2026-12-14): the board's event `at` is dropped on
  export and no board export exists in git (`git log --all` shows no `*.jsonl`/`*.sqlite*`
  row log, re-measured 2026-12-14). Own-row FIX evidence is therefore a scan of the landed
  content itself: `grep -c burst_lander` and `grep -c FIX` over the eight landed study files,
  classified line by line (own-row send-back vs subject/context/method). FIX legs that left
  no landed marker (hub-side only) are invisible here and are handled as censoring, never as
  zero.
- **PLAN:** (1) fix the second cohort by the eight fill18 refills (tier D filed decode + tier M
  squashes) and the first cohort as contrast; (2) scan the eight landed deliverables for
  own-row FIX markers with line-level classification; (3) re-measure the closure check (one
  naming commit per row id) at this HEAD; (4) re-measure the FILES first-token ground live at
  the carriers' exact input shapes; (5) table ages, forms, FIX-leg status and the cross-wave
  trend without pooling tiers; (6) score a ranked recipe; (7) checker sub-agent runs the brief
  CHECK, the freshness check and the full suite; (8) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets +
  time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers; limits/unscanned scope stated; freshness exit 0; only this file in the
  committed diff; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
file does not exist in this clone (glob `tools/**` = no `test_study_door.py`, re-verified
2026-12-14; the same absence is recorded in the landed carriers, e.g.
`tests/test_git49_fallback_trio_coverage_1214.py`, 2026-12-14). The house substitute used here
and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and
`tools/study_freshness_check.py`; no door pass is claimed.

## Question

For the wave-7 second cohort — the eight fill18 refills filed 2026-12-14T11:34:28-49Z and
landed 11:58:05-48Z (git2,5,21,23,24,26,30,50) — what FIX->READY->LANDED path did each row
take: did a FIX->READY leg open at all, what legs are computable in-clone when hub FIX/READY
seconds are not, and how does the second cohort's path structure contrast with the first
cohort's four FIX recoveries? Which single rule should a lead apply so a second-cohort row
never opens the leg?

One-line answer: **the second cohort never opened a FIX leg — 0 of 8 rows carries an own-row
`burst_lander round N` marker, all 8 landed their allocated studies `.md` form in one sweep
(filed->squash 1396-1451 s, median 1437 s, n=8), so the path collapses to a single leg and the
FIX->re-READY and re-READY->LANDED legs are vacuous; all 4 of the batch's FIX paths sit in the
first cohort on the test-carrier form, whose ground is the brief-FILES first-token parse
(`files_of` on a prose/seat shape returns `['One']`/`['gitN']`, re-measured 2026-12-14).
DECIDED: file second-cohort briefs with a plain FILES path and the studies form, so the leg
never opens (ranked rule 1) — and quote the cohort as one collapsed leg, never as an invented
FIX decomposition (ranked rule 2).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run,
D = derived from the row id, Mq = quoted inside landed content, B = brief/hub relayed,
NIC = not in clone):

- **Set W7B — the wave-7 second cohort (tier D + M, n=8, 2026-12-14).** The eight fill18
  refill rows of the wave-7 batch, fixed by filing decode 11:34:28-49Z and by their squash
  commits in the 11:58Z sweep: git50 `a05660b` 11:58:05Z, git5 `f7e85c2` 11:58:15Z, git2
  `dbbd9a9` 11:58:27Z, git30 `e223182` 11:58:31Z, git26 `547a293` 11:58:35Z, git21 `4c23860`
  11:58:39Z, git23 `d5c86de` 11:58:42Z, git24 `9634ba6` 11:58:48Z (`git log --first-parent`,
  re-measured 2026-12-14 at HEAD `bc4c772`; the fifteen-squash cohort and SHAs match
  `studies/git30-fix-landed-recovery-wave7-1214.md` Set W7, 2026-12-14). Time fields:
  `t(filed)` = row-id decode (digits are YYMMDDHHMMSS UTC, tier D), `t(squash)` = committer
  time (tier M), `age` = squash - filed. `t(FIX)`, `t(re-READY)`, `t(hub LANDED)` are NIC
  (below).
- **Set W7A — the wave-7 first cohort (tier D + M + Mq, n=7, 2026-12-14).** Contrast set:
  git17 `5b9d886` 11:58:33Z, git15 `664e676` 11:58:29Z, git6 `9ce9007` 11:58:17Z, git8
  `06362ae` 11:58:45Z (the four FIX recoveries, classified by git30 2026-12-14 and quoted in
  their carriers) plus git41 `423cf9b` 11:58:04Z, git9 `23bcb00` 11:58:01Z, git6 second row
  `02c982e` 11:58:37Z (clean plan/study landings). Cited from git30's classification and the
  carriers; not re-derived here.
- **Set F — own-row FIX marker scan (tier Mq, n=8 + n=7 contrast, 2026-12-14).** For each of
  the eight second-cohort landed deliverables, `grep -c burst_lander` and `grep -c FIX`, then
  a line-level classification of every hit: own-row send-back (`FIX: ... [burst_lander round
  N]` or `## FIX answer (burst_lander round N ...)` attached to this row) vs subject matter,
  context or method. Replication (run 2026-12-14): `grep -c burst_lander
  studies/git{2,5,21,23,24,26,30,50}-*-1214.md` and `grep -n FIX` on the same files; closure
  per row: `git log --all --oneline --grep=<row id> | wc -l`.
- **Set G — the shared FIX ground (tier M, re-measured live 2026-12-14).**
  `superleader/files_disjoint.py` `files_of` on the four input shapes the landed carriers
  assert (`tests/test_git6_sweep_exit_rounds_wave3_1214.py` `test_files_of_root_cause_measured`,
  2026-12-14), reproduced with this row's own identifiers.
- **Set C — context, never pooled (tier Mq/B, 2026-12-14).** Predecessor leg scales with
  quoted hub seconds: git39 (FIX->READY median 1274 s, n=13; outside-FILES band 548 s, n=6;
  main-conflict band 1597.5 s, n=4), git47 (FIX->re-READY 911 s, n=4; FIX->LANDED 1603 s,
  n=4; form changes 7/7 PASS vs identical-form repeats 0/8 PASS at median interval 1622 s,
  n=5), and this seat's wave-6/wave-5 studies for the cross-wave trend.
- **Bands.** Cohort (second = 11:34Z refills vs first = 08:24-10:22Z filings); delivery form
  (studies `.md` vs test carrier vs plan/kit); own-row FIX marker (present vs none-evidenced);
  study-file gauge (materialized at landing vs deferred); closure (naming-commit count). Every
  rate states its denominator; a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Set W7B — the eight second-cohort rows, in landing order (tier D filed / tier M squash)

| # | Seat · row | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | Own-row FIX marker | `burst_lander` hits in landed file | Naming commits |
|---:|---|---|---|---:|---|---|---:|---:|
| 1 | git50 · `t_261214113449509e6b` | 11:34:49Z | `a05660b` 11:58:05Z | 1396 s (23.3 min) | study `.md` | none | 6 (all other rows' carriers) | 1 |
| 2 | git5 · `t_2612141134295e4e91` | 11:34:29Z | `f7e85c2` 11:58:15Z | 1426 s (23.8 min) | study `.md` | none | 0 | 1 |
| 3 | git2 · `t_261214113428799680` | 11:34:28Z | `dbbd9a9` 11:58:27Z | 1439 s (24.0 min) | study `.md` | none | 0 | 1 |
| 4 | git30 · `t_26121411344549c20c` | 11:34:45Z | `e223182` 11:58:31Z | 1426 s (23.8 min) | study `.md` | none | 1 (git33 marker citation) | 1 |
| 5 | git26 · `t_26121411344015f7f8` | 11:34:40Z | `547a293` 11:58:35Z | 1435 s (23.9 min) | study `.md` | none | 0 | 1 |
| 6 | git21 · `t_261214113431eb534f` | 11:34:31Z | `4c23860` 11:58:39Z | 1448 s (24.1 min) | study `.md` | none | 0 | 1 |
| 7 | git23 · `t_261214113434658719` | 11:34:34Z | `d5c86de` 11:58:42Z | 1448 s (24.1 min) | study `.md` | none | 0 | 1 |
| 8 | git24 · `t_26121411343729bf0d` | 11:34:37Z | `9634ba6` 11:58:48Z | 1451 s (24.2 min) | study `.md` | none | 0 | 1 |

Every `FIX`-word hit in the eight files is subject/context/method, not an own-row send-back:
git23 lines 27/117/137/151/155 (method: FIX/HELP verdicts leave no commit; `files_of` root
cause), git26 lines 17/73/98 (kit rule K05 cites; sibling study cite), git5 lines 11/145 and
git2 line 153 (sibling-ownership lines), git30's file is *about* FIX recovery (38 FIX mentions,
1 `burst_lander` cite of git33's marker at line 234), git50's wave-6 file quotes the wave-6
carriers' rounds for eight other rows (34 FIX mentions, 6 `burst_lander` cites, lines
12/21/33/77/122/137). Zero hits match the own-row shape (`[burst_lander round N]` or
`## FIX answer`), re-scanned 2026-12-14.

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Median age filed->squash | Range | Own-row FIX evidenced | Study file at landing |
|---|---:|---:|---|---:|---|
| Wave-7 second cohort (fill18 refills) | 8 | 1437 s (23.95 min) | 1396-1451 s | **0/8 = 0%** | 8/8 materialized |
| Wave-7 first cohort (git17,15,6,8,6-2,9,41) | 7 | 9518 s (158.6 min) | 5736-12872 s | **4/7 = 57.1%** | 4/4 carriers deferred; 3/3 others materialized |
| First-cohort carriers (the 4 FIX paths) | 4 | 10616.5 s (176.9 min) | 9518-12872 s | 4/4 = 100% | 0/4 materialized (READY-PATCH pins) |
| First-cohort non-carriers (plans + study) | 3 | 9268 s (154.5 min) | 5736-9304 s | 0/3 = 0% | 3/3 materialized |
| Batch studies form (9 landings) | 9 | 1439 s | 1396-5736 s | 0/9 = 0% | 9/9 materialized |
| Batch plans form (git9, git6-2nd) | 2 | 9286 s | 9268-9304 s | 0/2 = 0% | 2/2 (docs/kit files) |
| Batch test carriers (git6,8,15,17) | 4 | 10616.5 s | 9518-12872 s | 4/4 = 100% | 0/4 materialized |

Deciding numbers:

- **The second cohort's FIX->READY->LANDED path contains no FIX leg: 0/8 own-row markers
  (re-scanned line-level 2026-12-14), against 4/7 in the first cohort — and the batch split is
  by form, not by cohort: 0/11 study+plan landings vs 4/4 carrier landings.** The eight refills
  each landed exactly their allocated `studies/<seat>-<slug>-1214.md` path (8/8 materialized),
  the shape `files_of` resolves to a real path (plain under `## FILES` ->
  `['studies/...']`, re-measured 2026-12-14).
- **The computable path is one collapsed leg: filed (D) -> squash (M), 1396-1451 s, median
  1437 s (n=8).** The eight squashes span 43 s (11:58:05-48Z) inside the 47 s batch sweep
  (11:58:01-48Z): one sweep pass, no inter-round interval inside the cohort. FIX->re-READY and
  re-READY->LANDED are vacuous here; their dated scales exist only in predecessor cohorts
  (git47 FIX->re-READY 911 s n=4, FIX->LANDED 1603 s n=4, 2026-12-14), cited not pooled.
- **The first cohort's FIX ground is the brief-FILES first-token parse, re-measured live at
  this HEAD (tier M):**

  | Brief FILES shape (carriers' exact inputs) | `files_of` result (2026-12-14) |
  |---|---|
  | prose bullet under `## FILES` ("One new file per seat: ...") | `['One']` |
  | allocation section, no FILES label | `[]` |
  | seat-prefixed line under `## FILES` (`- git50 ...`) | `['git50']` |
  | plain path under `## FILES` (`studies/git50-...-1214.md`) | `['studies/git50-...-1214.md']` |
  | this row's own fill23 FILES block (per-seat allocation lines) | `['git8', 'only', 'git50']` |

  A shape that resolves to `['One']`/`['gitN']` is not the allocated path, so a studies-only
  diff under it draws the outside-FILES FIX the four carriers quote
  (`tests/test_git6_sweep_exit_rounds_wave3_1214.py:70-75`,
  `tests/test_git8_batch_second_row_survival_1214.py`,
  `tests/test_git15_sweep_batch_composition_1214.py`,
  `tests/test_git17_sweep_landed_latency_1214.py`, all 2026-12-14); the carriers are the recovery
  form. The second cohort's briefs resolved to the plain path, and no leg opened.
- **The drawing ground is specifically the unparseable prose shape, not every non-plain
  shape.** This row's own fill23 FILES block — per-seat allocation lines
  (`- git8: studies/... (new, only changed file)`) — resolves to seat tokens
  `['git8', 'only', 'git50']` (re-measured 2026-12-14), and the three wave-7 sibling studies
  filed under that same fill23 shape landed cleanly at this HEAD (git15 `ea1dd49`, git16
  `e5a39cc`, git20 `47b2308`, all 2026-12-14, each diff = its one allocated study file). The
  seat-scoped allocation shape therefore lands; the prose `['One']` shape is the one that drew
  the first cohort's four FIXes. (The lander's handling is inferred from these landed
  siblings — the lander's FILES check itself is hub-side and unscanned.)

  A shape that resolves to `['One']`/`['gitN']` is not the allocated path, so a studies-only
  diff under it draws the outside-FILES FIX the four carriers quote
  (`tests/test_git6_sweep_exit_rounds_wave3_1214.py:70-75`,
  `tests/test_git8_batch_second_row_survival_1214.py`,
  `tests/test_git15_sweep_batch_composition_1214.py`,
  `tests/test_git17_sweep_landed_latency_1214.py`, all 2026-12-14); the carriers are the recovery
  form. The second cohort's briefs resolved to the plain path, and no leg opened.
- **Closure at freeze: 15/15 wave-7 row ids are named by exactly one commit at HEAD
  `bc4c772` (committer 2026-12-14T17:08:42Z)** — 8/8 second-cohort and 7/7 first-cohort
  (`git log --all --oneline --grep=<row id> | wc -l`, 2026-12-14). No post-land FIX and no
  double-landing on the second cohort on the git clock; hub-side notes are NIC.
- **Hub offset bracket: the tier-B land window (12:01:09-43Z) minus the tier-M squashes
  (11:58:01-48Z) is [141, 222] s** (recomputed 2026-12-14); the batch window cannot assign a
  per-row hub LANDED instant, so none is quoted.

### Context (not pooled): cross-wave FIX-leg trend and predecessor leg scales (tier Mq/B)

| Cohort (all 2026-12-14) | n landings | Rows with evidenced FIX leg | Study-form rows with own-row FIX | Carrier rows with evidenced rounds | Median age |
|---|---:|---|---|---|---:|
| wave-5 (10:30Z batch, git50 wave-5 study) | 4 | 3/4 with >=3 rounds (75%) | 0/1 evidenced (git25 NIC) | 3/3 | 6111 s (n=4) |
| wave-6 (10:46-11:15Z, git50 wave-6 study) | 13 | 8/13 (61.5%) | **0/5** | 8/8 | 6664 s (n=13) |
| wave-7 first cohort (git30 + carriers) | 7 | 4/7 (57.1%) | 0/1 | 4/4 | 9518 s (n=7) |
| wave-7 second cohort (this file) | 8 | **0/8 (0%)** | 0/8 | n/a (no carriers) | 1437 s (n=8) |

Predecessor legs with quoted hub seconds (dated context, never pooled with wave-7 brackets):

| Measure | n | Median | Range | Source |
|---|---:|---:|---|---|
| FIX->READY, all paired trips | 13 | 1274 s | 308-10262 s | `tests/test_git39_fix_to_ready_cycle_time_1214.py` |
| FIX->READY, outside-FILES band | 6 | 548 s | 308-10262 s | same |
| FIX->READY, main-conflict band | 4 | 1597.5 s | 1241-2064 s | same |
| FIX->re-READY, post-FIX passers | 4 | 911 s | 308-1303 s | `tests/test_git47_post_fix_ready_quality_1214.py` |
| FIX->LANDED, post-FIX passers | 4 | 1603 s | 1134-2010 s | same |
| Identical-form repeat interval | 5 | 1622 s | — | same (repeats 0/8 PASS) |
| Wave-6 dated inter-round interval | 7 | 1104 s | 370-2011 s | `studies/git50-fix-to-landed-wave5-1214.md` S5 (wave-5 dated rows) |

The trend is the deciding evidence for rule 1: the FIX-leg share is falling by form discipline
(61.5% -> 57.1% -> 0% on the refill cohort) while study-form rows never open the leg in any
dated cohort (0/1 wave-5, 0/5 wave-6, 0/9 wave-7 batch-wide).

## Findings

F1. **The second cohort opened zero FIX legs.** 0/8 own-row `burst_lander round N` markers
    (line-level re-scan at HEAD `bc4c772`, 2026-12-14); every FIX mention in the eight landed
    files is subject, context or method (classified above). The cohort's path is
    filed (D) -> sweep -> squash (M) with no FIX->re-READY leg and no re-READY->LANDED leg:
    those legs are vacuous, not merely unmeasured, for these eight rows.
F2. **All 8 landed the allocated studies form and materialized the file at landing (8/8).**
    The deliverable that landed is exactly the house-conventional `studies/<seat>-<slug>-1214.md`
    path each row was allocated, 8/8 present at the freeze — the direct opposite of the four
    first-cohort carriers, whose study paths are all absent behind `xfail(strict=True)`
    READY-PATCH pins (git30, 2026-12-14).
F3. **The computable path is a single 1396-1451 s leg (median 1437 s, n=8).** All eight
    filings happened inside a 21 s window (11:34:28-49Z) and all eight squashes inside a 43 s
    window (11:58:05-48Z); the age spread of 55 s is the landing-order spread, not rework. Any
    per-row FIX->READY point for this cohort would be invented from hub seconds this clone
    does not hold (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, read
    2026-12-14).
F4. **The batch's FIX paths are a form phenomenon, and the form is the recovery.** Batch-wide,
    the own-row FIX marker is 0/11 on study+plan landings and 4/4 on carriers; the four
    carriers quote one shared ground — the brief-FILES first-token parse returning
    `['One']`/`['gitN']` (re-measured live 2026-12-14; asserted in
    `tests/test_git6_sweep_exit_rounds_wave3_1214.py:301-312` and its git8/git15/git17
    siblings) — and all four recovered on round 2 by changing form. The second cohort's briefs
    resolved to plain paths and no leg opened.
F5. **Landing order inside the cohort is not filing order, and that is the whole age spread.**
    git50 filed last (11:34:49Z) and landed third (11:58:05Z); git2 filed first (11:34:28Z)
    and landed sixth (11:58:27Z). Ordering inside the sweep is a seat/sweep-schedule effect —
    verdict ordering is git23's allocation — and it does not touch the FIX-leg question.
F6. **The cohort is closed on the git clock.** 15/15 row ids have exactly one naming commit
    at HEAD `bc4c772` (2026-12-14): no post-land FIX, no double-land, no later rework naming
    any second-cohort row. A later FIX would appear as a second naming commit; none exists.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **File second-cohort (refill) briefs with a plain FILES path and keep the allocated studies form, so the FIX->READY leg never opens.** Deciding numbers: wave-7 second cohort 0/8 own-row FIX markers and 8/8 plain-path study landings vs first-cohort 4/4 carriers whose ground is `files_of` prose/seat -> `['One']`/`['gitN']` (re-measured 2026-12-14); batch-wide 0/11 study+plan landings vs 4/4 carriers; wave-6 0/5 study-form vs 8/8 carriers; cross-wave FIX-leg share 61.5% (wave-6) -> 57.1% (wave-7 first) -> 0% (wave-7 second). Falsifiable next wave: a plain-path studies row drawing an own-row FIX, or a prose/seat-shaped brief landing clean, refutes it. | 5 | 5 | 5 | 4 | 4 | 23 |
| 2 | **Quote a zero-FIX cohort as one collapsed leg — filed->squash (median 1437 s, n=8, 1396-1451 s) plus "0/8 FIX-evidenced" — never as an invented FIX->READY->LANDED decomposition while hub seconds are NIC.** Deciding numbers: 8/8 second-cohort rows show 0 own-row markers and 1 naming commit each (no inter-round anything on the git clock, 2026-12-14); `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) so FIX->READY points are NIC; the only dated FIX-leg scales are predecessor cohorts (git47 911 s / 1603 s, n=4 each, 2026-12-14), cited not pooled. | 4 | 5 | 5 | 5 | 4 | 23 |
| 3 | **Read 0/8 as "no FIX evidenced," a lower bound — hub-side FIX notes that changed no visible form are invisible in-clone; re-check closure (one naming commit per row id) before quoting a clean rate.** Deciding numbers: the eight landed files carry zero own-row markers but 83 FIX-word mentions that are subject/context/method (re-scanned 2026-12-14); git30's Set N makes the same caveat for the 11 non-recovery landings; the naming-commit gauge is the only in-clone falsifier and it is green 15/15 at `bc4c772`. | 3 | 5 | 5 | 5 | 3 | 21 |
| 4 | **If a second-cohort row does draw a FIX, change delivery form in the recovery round — never resubmit the identical studies file.** Deciding numbers: first-cohort 4/4 recoveries changed form and landed on round 2 (2026-12-14); identical-form repeats 0/8 PASS at median interval 1622 s (git47, 2026-12-14); wave-6 8/8 carriers are the same recovery pattern (git50 wave-6 study, 2026-12-14). | 5 | 4 | 4 | 4 | 3 | 20 |
| 5 (REJECTED) | **Infer FIX paths, or split the cohort, from filed->squash age.** Deciding numbers against: the second cohort's ages are tight by construction (21 s filing window, 1396-1451 s spread); across the batch the FIX band (9518-12872 s) abuts the long-lived clean band (9268-9304 s) within 214 s, and wave-5 landed a >=3-round row at the batch's shortest age (4128 s, git50 wave-5 study, 2026-12-14). Age is a filing-cohort clock; the form split (0/11 vs 4/4) is what separates the paths. | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 — file the second-cohort brief so the leg never opens.** It is the only rule
that deletes the leg instead of pricing it: the second cohort is the dated proof that a
plain-path studies row lands clean (0/8, median 1437 s, 8/8 files materialized), while the
first cohort spent one round per row on a form the outside-FILES check rejects (4/4
recoveries, median ceiling 10616.5 s). Rule 2 keeps the zero-FIX quote honest while hub
seconds stay NIC; rule 3 keeps the clean rate a lower bound; rule 4 is the fallback once a FIX
is already on the row. Rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY/LANDED seconds are NIC per row.** No board database in this clone;
  `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-14) and no row
  log is committed (`git log --all` shows no `*.jsonl`/`*.sqlite*` board export, re-measured
  2026-12-14). FIX->READY and FIX->LANDED point values are therefore NIC for every wave-7 row,
  including the first cohort's four recoveries; this file quotes brackets and evidenced
  markers only, never interpolated legs.
- **0/8 is "no own-row FIX marker in landed content," not "zero FIX notes occurred."** A
  hub-side FIX whose answer changed nothing visible would leave no landed marker; the
  second-cohort clean rate is a lower bound, exactly as git30's Set N caveat for the 11
  non-recovery landings (2026-12-14). The in-clone falsifier is the naming-commit closure
  (15/15 green at `bc4c772`, 2026-12-14).
- **Second-cohort definition is a filing cohort, stated explicitly.** Second = the eight
  fill18 refills filed 11:34:28-49Z; first = the seven filings at 08:24-10:22Z. The in-flight
  git46 `fix-to-landed-wave7` study owns the first-cohort decomposition; if it lands a
  different cohort split, this file's row set stands on its own measured rows (ids, decodes,
  SHAs and scans all reproduced above).
- **The tier-B land window is a batch window, not per-row stamps.** Hub 12:01:09-43Z minus
  git 11:58:01-48Z brackets the offset at [141, 222] s (recomputed 2026-12-14); no per-row hub
  LANDED instant is quoted.
- **Small, selected n.** n=8 second-cohort rows, one batch, one day; 0% and 0/8 are counts,
  not fleet prevalence, and the cross-wave trend (n=4/13/7/8 batches) is a form-discipline
  reading, not a causal estimate.
- **Sibling overlap, bounded.** git30 owns the recovery classification and the form split for
  the whole batch; git46 owns first-cohort legs; git24 READY->LAND speed; git12 claimed->land;
  git23/git17 verdict timing/ordering; git26 squash share; git15 claim age; git41 seat pace;
  git2/git42 refill claim latency; git20 pulse releases; git16/git21 HELP escape. This file
  owns the second cohort's path decomposition and the zero-FIX quote only; their landed
  numbers supersede the tier-B context here. Blocked-12 seats (git1,2,10,13,14,16,19,21,24,
  27,40,42 HELP originals) are cited, not edited, and are not counted as wave-7 landings.
- Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill23 cycle396, allocation git50 fix-to-landed-wave7b): wave-7 rows git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50 landed git 2026-12-14T12:01:09-43Z; incl. 8 fill18 rows; proof sample git50 `a05660b00b38`; probe claimed35/todo3/blocked12; scoped landed >=1715 (15 new since 11:52:33Z) | 2026-12-14 | data (0d) | Row set, hub land window, cohort composition |
| S2 | `git log` measured this run at HEAD `bc4c772` (committer 2026-12-14T17:08:42Z): the 15 wave-7 squashes 11:58:01-48Z with SHAs; `git log --all --grep=<row id>` = 1 naming commit for 15/15 row ids | 2026-12-14 | tool (git measurement) | Tier-M squashes, ages, closure |
| S3 | Row-id decode (digits = YYMMDDHHMMSS UTC) for the eight refill ids, computed this run | 2026-12-14 | tool (git measurement) | Tier-D filed times, 1396-1451 s ages |
| S4 | Own-row FIX scan of the eight landed deliverables (replication: `grep -c burst_lander` + line-level `grep -n FIX`, 2026-12-14): 0 own-row markers; hits classified (git23 method lines, git26 K05 cites, git5/git2 ownership lines, git30/git50 subject matter) | 2026-12-14 | tool (git measurement) | 0/8 FIX legs, censoring basis |
| S5 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): cohort Set W7 (15 squashes), the 4 FIX recoveries (git6,8,15,17) with round-1 FIX quotes, form bands, hub offset bracket | 2026-12-14 | tool (0d) | First-cohort contrast, recovery classification |
| S6 | `tests/test_git6_sweep_exit_rounds_wave3_1214.py` (row `t_261214091939141a65`, 2026-12-14): `## FIX answer (burst_lander round 1 ...)`, round-2 form change, `test_files_of_root_cause_measured` shapes | 2026-12-14 | tool (0d) | FIX ground, recovery path git6 |
| S7 | `tests/test_git8_batch_second_row_survival_1214.py` (row `t_261214091943e44c84`, 2026-12-14): round-1 FIX quote, round-2 form change | 2026-12-14 | tool (0d) | FIX ground, recovery path git8 |
| S8 | `tests/test_git15_sweep_batch_composition_1214.py` (row `t_2612140843380624d6`, 2026-12-14): FIX burst_lander round 1, round-2 form change | 2026-12-14 | tool (0d) | FIX ground, recovery path git15 |
| S9 | `tests/test_git17_sweep_landed_latency_1214.py` (row `t_26121408240197b49c`, 2026-12-14): round-1-FIX docstring, `files_of` prose/seat/plain assertions | 2026-12-14 | tool (0d) | FIX ground, recovery path git17 |
| S10 | `superleader/files_disjoint.py` (`files_of`, first-token rule); live re-measure 2026-12-14 at the carriers' exact shapes: prose -> `['One']`, no-label allocation -> `[]`, seat-prefixed under `## FILES` -> `['git50']`, plain path -> `['studies/git50-fix-to-landed-wave7b-1214.md']` | 2026-12-14 | tool (0d) | Shared FIX ground, rule-1 contrast |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`); `git log --all` shows no board jsonl/sqlite export | 2026-12-09 to 2026-12-14 | tool | NIC boundary |
| S12 | `studies/git50-fix-to-landed-wave6-1214.md` (this seat, 2026-12-14): wave-6 8/13 rows evidenced FIX rounds (61.5%), study-form 0/5 censored, median age 6664 s (n=13), carrier round stamps | 2026-12-14 | tool (0d) | Cross-wave trend, form split |
| S13 | `studies/git50-fix-to-landed-wave5-1214.md` (this seat, 2026-12-14): wave-5 3/4 rows >=3 rounds, inter-round median 1104 s (n=7), direct-study row censored | 2026-12-14 | tool (0d) | Cross-wave trend, age-vs-rounds rejection |
| S14 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): P13 FIX->READY median 1274 s (n=13), G1 548 s (n=6), G7 1597.5 s (n=4) | 2026-12-14 | method | Predecessor FIX-leg scale |
| S15 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s (n=4), FIX->LANDED 1603 s (n=4), form changes 7/7 PASS vs identical repeats 0/8 PASS (interval 1622 s, n=5) | 2026-12-14 | method | Form-change split, rule 4 |

Dated tally: S1-S15 = 15 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n and
stdlib `datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## FILES

studies/git50-fix-to-landed-wave7b-1214.md (new, this file only)

## CHECK

`test -f studies/git50-fix-to-landed-wave7b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-fix-to-landed-wave7b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git50-fix-to-landed-wave7b-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness
`opencode.json` edit (present before this row's first edit) is restored before commit and never
staged.