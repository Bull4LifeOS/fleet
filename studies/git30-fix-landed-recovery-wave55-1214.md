# git30 fix-landed-recovery-wave55 1214: FIX->LANDED recovery on wave-55 — 8/8 seat-matched carrier rows priced in-clone, 0/8 location-scoped own-row FIX markers (naive scan 2/8 prose hits), ceiling median 1283 s, hub pairing NIC, brief window end unscanned

Study date: 2026-12-15

Slug: `git30-fix-landed-recovery-wave55-1214` · Seat: git30 · This row: `t_261215020723f7dba7`
(SL-GOAL fill8 cycle475; filed 2026-12-15T02:07:23Z by row-id decode, tier D) · Scope: of the
wave-55 cohort at the cycle475 probe (tier B, this brief, 2026-12-15: 8 rows landed git at
`2026-12-15T02:00:49-01:15Z` as quoted verbatim on seats git21,22,23,24,25,26,29,30, proofs PASS;
probe claimed43/todo1/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open exactly
git21,22,23,24,25,26,29,30; blocked15 rows / 14 seats HELP originals git1,2,9,10,13,14,16,19,21,
24,27,34,40,42, cite do not edit; scoped landed >=1960, 8 new since 2026-12-15T01:57:06Z), which
landings came back from a FIX, what the recovery path cost, how much of the FIX->LANDED leg is
measurable in-clone, and which single rule a lead should apply at the next wave so a recovery is
priced by the right clock and a censored-looking refill wave is not misread either way.

Unlike a subject-named wave, this brief's wave-55 window clock (tier B) starts 109 s after this
clone's freeze HEAD committer clock (tier M), and 0 commit subjects match `wave55`/`cycle475`.
The cohort is therefore priced by **seat+subject carrier match** (the wave50b/wave53 method), with
the two clocks never paired per row: DECIDED below. The brief's window-end string `-01:15Z` is not
an unambiguous timestamp as quoted, so only its start is used as a tier-B anchor (Limits).

Gap-only vs siblings (cite landed rows, do not duplicate): git29 wave55 (`fix-to-landed-wave55`,
in flight at this freeze, no wave55 file in this clone) owns the FIX->READY->LANDED path legs for
this cohort; this file owns only the recovery classification (own-row markers, naming closure,
form identity) and the carrier-vs-hub clock boundary. Landed predecessors that own the shared
legs: git30 wave53 + git29 wave53 (`studies/git30-fix-landed-recovery-wave53-1214.md` and
`studies/git29-fix-to-landed-wave53-1214.md`, both 2026-12-15, themselves the carrier rows priced
here) for the predecessor cohort and the orig-branch legs, git29 wave50b
(`studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15) for the seat-matched train method and
the prose-hit exclusion, git30 wave50 (`studies/git30-fix-landed-recovery-wave50-1214.md`,
2026-12-15) for the subject-grep censoring trap, git33 wave46b
(`studies/git33-fix-landed-recovery-wave46b-1214.md`, 2026-12-15) for the commit->hub bracket,
git4 wave47 (`studies/git4-fix-to-landed-wave47-1214.md`, 2026-12-15) for the scannable-clean shell.

FILES: studies/git30-fix-landed-recovery-wave55-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first action, measured 2026-12-15); it is left untouched by the
analysis and restored before commit, never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave55-1214.md` answering the
  fill8 cycle475 git30 allocation: FIX->LANDED recovery wave-55. Done-when: question; method
  (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact slug is fixed by this seat's
  predecessors (wave53 priced carrier 2026-12-15, wave50 censored form 2026-12-15) and the
  priced seat-matched method of git29 wave50b/wave53 (2026-12-15): count a landing as a FIX
  recovery only on its own row's round-N marker (`## FIX answer` heading at line start, or
  `[burst_lander round N]` in the landing commit message / own-row evidence location), never on
  the word "fix" or on prose marker quotes; require first-parent naming closure (now checked by
  both message grep and file-touch, because two builder subjects omit the row id — see DATA);
  quote commit->hub only as a cohort bound, never paired per row.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `871754b`
  (= `origin/main`; committer 2026-12-14T20:59:00-05:00 = 2026-12-15T01:59:00Z, tier M) with
  stdlib `datetime`/`statistics` and git reads (`%cI` normalised to UTC, `log --all`): 3,167
  commits; **0 subjects** matching `wave55`, `wave-55`, `cycle475` or `t_2612150207`. The
  seat-matched carrier train is the contiguous 8-commit segment `HEAD~8..HEAD` (`6400631` git21
  01:58:45Z, `6c1db5b` git30, `5639a63` git29, `f2b092e` git22, `7aa2e8a` git24, `d5ac083` git23,
  `551f72c` git25, `871754b` git26 01:59:00Z; 15 s span), seats matching the tier-B wave-55 list
  8/8, each landing exactly one `studies/*.md` file, author==committer 8/8; its subjects say
  `wave53 [fill8-cycle472]` (tier M) — wave-55 is the hub pass label (tier B), cycle472 is the
  carrier filing batch, the two are never merged into one clock. Ceilings filed (D) -> carrier
  squash (M): median **1283 s**, range 1270-1286 s, spread 16 s (n=8, filings
  2026-12-15T01:37:25Z-01:37:37Z, 12 s batch). Naming per row id: first-parent `origin/main` 1
  and `HEAD` 1 for 8/8; message-grep `--all` 2 for six rows but **1 for git23/git24**, whose
  builder subjects omit the row id (`6848e2e`, `b65a83d`); file-touch `--all` 2 for 8/8 rows
  (builder commit 2026-12-15T01:47:05Z-01:50:37Z, all parented on `a9c39d3`, plus train commit),
  and each builder file is byte-identical to its carrier file 8/8. Marker scan of each landed
  file + commit message (three definitions + heading + own-id scope): bracket lines 2/8 rows
  (6 lines: git29 lines 29,38,78; git30 lines 163,167,241 — prose criterion quotes), loose
  substring 2/8 rows (7 lines), `## FIX answer` substring 2/8 rows (12 lines), heading at line
  start 0/8, own-id + marker lines 0/8, commit-message bracket marker 0/8 — location-scoped
  own-row FIX evidence **0/8**. Tier-B hub window start 2026-12-15T02:00:49Z is 109 s after the
  train tip and 124 s after the train start; the brief quotes its end only as `-01:15Z`, so no
  full any-pair bracket is quoted as fact (conditional reading in Limits). My own row
  `t_261215020723f7dba7` decodes filed 2026-12-15T02:07:23Z (tier D) — 394 s after the tier-B
  window start and 503 s after the train tip — i.e. this row is a post-wave-55 refill (8 local
  burst refs `t_2612150207*` tip at this same freeze `871754b`), not a wave-55 landing. Per-row
  hub READY/FIX/LANDED seconds remain NIC (`burst/supervisor.py:102-106` `notes_of` drops the
  event `at`, re-read 2026-12-15).
- **PLAN:** (1) fix the wave-55 row set twice, stated separately — tier-B hub set (8 named seats,
  window start, proofs) and tier-M carrier set (seat+subject-matched train at freeze) — and DECIDE
  the pricing rule that keeps the clocks unpooled; (2) decode filings, compute ceilings; (3)
  own-row FIX-marker scan (three definitions + location scope) and naming counts (message grep,
  file-touch, first-parent), separating builder commits from train commits; (4) place wave-55 on
  the scoped-floor ladder (>=1951 -> >=1960) and probe ladder without reconciling snapshot deltas
  inventively; (5) price against the measured predecessor series (wave53 carrier, wave50b priced
  train, wave38 last priced non-zero, wave39/41/46b/47 clean) and dated leg scales without
  pooling tiers or cohorts into a fleet rate; (6) score the ranked recipe; (7) state
  limits/unscanned scope; (8) checker sub-agent runs the brief CHECK, freshness and the full
  suite; (9) restore `opencode.json` and commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope stated (hub pairing NIC, window
  end unscanned, no invented leg); freshness exit 0 at reference 2026-12-15; only this file in
  the committed diff; full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`, re-verified
2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed. No production
code is added by this row (one study file), so there is no new function to test-first; the brief
CHECK + freshness tool + full suite are the tests.

## Question

For wave-55 at the cycle475 probe on 2026-12-15 (tier B: 8 rows landed git with hub start
2026-12-15T02:00:49Z on seats git21,22,23,24,25,26,29,30, proofs PASS; probe
claimed43/todo1/blocked15; scoped landed >=1960), which landings came back from a FIX, what did
the recovery path cost, how much of the FIX->LANDED leg is measurable in-clone while per-row hub
seconds are not, and which single rule should a lead apply at the next wave so a recovery wave
named only by a hub window is priced from its carrier without pairing clocks that were never
paired?

One-line answer: **wave-55 is priced from its seat-matched carrier, not censored and not
hub-paired: the 8-commit train at HEAD `871754b` (2026-12-15T01:58:45-01:59:00Z, tier M, subjects
`wave53 [fill8-cycle472]`) matches the tier-B seats 8/8, every row lands one studies file once on
first-parent `origin/main` with its builder file byte-identical to its carrier file, and the
location-scoped own-row scan evidences 0/8 FIX recoveries (naive bracket scan reads 2/8 rows /
6 lines, all prose criterion quotes in the two FIX-subject files); ceilings filed->carrier are
1270-1286 s, median 1283 s (n=8, one filing batch spread 12 s) — queue age, not rework. The
tier-B window start (2026-12-15T02:00:49Z) is 109 s after the train tip, so per-row carrier->hub
pairing is NIC and only a carrier->hub-start lag of [109,124] s is quotable (the brief's end
string `-01:15Z` is unscanned); middle legs READY->FIX->re-READY stay NIC 8/8. DECIDED: price
wave-55 recovery from the seat-matched carrier (location-scoped markers + first-parent naming
closure by message grep and file-touch at this freeze), quote the tier-B window start and the
[109,124] s lag as cohort bounds only, and never pair a carrier clock to a hub clock per row
(ranked rules 1-2).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, Mq = quoted inside landed content, NIC = not in clone):

- **Freeze (tier M):** HEAD `871754b` (= `origin/main`; committer 2026-12-14T20:59:00-05:00 =
  2026-12-15T01:59:00Z); local `main` lags at `0497e03` (2026-12-15T01:43:42Z, the intervening
  git28 wave51b commit that parents the train) and is not used. Committer offsets are -05:00 in
  the train commits; all git times below are converted to UTC. Commit times are never relabelled
  as hub times.
- **Set W55-B — wave-55 hub set (tier B only, n=8 seats, 2026-12-15).** The brief names 8 rows
  landed git at `2026-12-15T02:00:49-01:15Z` (quoted verbatim; start 2026-12-15T02:00:49Z usable,
  end string unscanned — see Limits) on seats git21,22,23,24,25,26,29,30 with proofs PASS; probe
  claimed43/todo1/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open the same 8
  seats; blocked15 rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) HELP originals
  cited, never edited, never counted as wave-55 landings; scoped landed >=1960 with 8 new since
  2026-12-15T01:57:06Z. No per-row hub LANDED seconds are given; the seat list order is not
  stated to be landing order.
- **Set W55-M — wave-55 carrier set (tier M, n=8 rows, priced DECIDED).** The contiguous train
  `HEAD~8..HEAD` at freeze `871754b`: `6400631` git21, `6c1db5b` git30, `5639a63` git29,
  `f2b092e` git22, `7aa2e8a` git24, `d5ac083` git23, `551f72c` git25, `871754b` git26
  (2026-12-15T01:58:45-01:59:00Z, 15 s span), subjects `SL-GOAL study git<seat> ...-wave53
  [fill8-cycle472]` naming row ids filed 2026-12-15T01:37:25Z-01:37:37Z, each landing exactly one
  `studies/*.md` file, all 8 ancestors of HEAD/`origin/main`, author==committer 8/8, first-parent
  naming count 1 per row id. Identification: seats match the tier-B zero-open list 8/8 and the
  train is the tip segment of `origin/main` at freeze; its subjects say cycle472/wave53 because
  the carrier rows are the cycle472 studies whose seats the wave-55 brief names as emptied — the
  wave number is the hub pass label (tier B), the cycle tag is the row filing batch (tier M),
  and the two are never merged into one clock. **DECIDED:** recovery classification is priced from
  this carrier (content + closure are in-clone facts); the hub window start is quoted as a cohort
  bound only, and carrier==hub identity is assumed only for the [109,124] s carrier->hub-start
  lag, stated as such. Time fields `t(filed)` (D), `t(squash=carrier)` (M) are computable 8/8;
  `t(claimed)`, `t(FIX)`, `t(re-READY)`, `t(hub LANDED)` are NIC per row
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15; claim POST
  stamps nothing, `burst/supervisor.py:93-94`). This row itself, `t_261215020723f7dba7` filed
  2026-12-15T02:07:23Z (tier D), 394 s after the tier-B window start, is a cycle475 refill of the
  emptied git30 seat and is not a wave-55 landing.
- **Own-row FIX scan (tier M, three definitions + location scope):** for each landed file at its
  carrier commit, count (a) lines containing `[burst_lander round`, (b) lines containing the
  loose substring `burst_lander round`, (c) lines containing `## FIX answer`, (d) lines starting
  with the heading `## FIX answer`, and (e) lines carrying the row's own id together with a
  marker; plus each commit message for the bracket marker. A row counts as FIX-evidenced only if
  its landing commit message quotes `[burst_lander round N]`, or its landed diff carries its own
  round marker / FIX-answer heading for its own row — prose citations of the criterion and
  generic method quotes do not count (the wave50b/wave53 lesson, 2026-12-15). Falsifier: a second
  **first-parent** naming commit for the row id (message grep or file-touch); a builder-branch
  commit naming/touching the row is original delivery, not a recovery round, and is counted
  separately. Form identity (builder file vs carrier file, byte diff) is also checked 8/8.
- **Set C — measured predecessor recovery cohorts (cited, tier M/Mq, never pooled into a fleet
  rate):** wave53 predecessor carrier (`studies/git30-fix-landed-recovery-wave53-1214.md`,
  2026-12-15): 0/8 location-scoped own-row FIX on seats git21,22,23,24,25,26,29,30, ceiling median
  1591 s (1576-1597 s, n=8), bracket [126,157] s; its git29 sibling
  (`studies/git29-fix-to-landed-wave53-1214.md`, 2026-12-15) adds the orig leg for that cohort:
  filed->orig median 927.5 s, orig->squash 664 s (cited, not pooled onto W55). Wave50b predecessor
  train (`studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15): 0/10 location-scoped, ceiling
  median 5485 s (2202-8553 s, n=10), 16 either-pattern prose lines in 3/10 files scoped out.
  Wave-50 git30 subject-grep read (`studies/git30-fix-landed-recovery-wave50-1214.md`, 2026-12-15):
  0 priced at its freeze `a2009ec` — the censoring trap this wave inverts by seat matching.
  Wave47 (`studies/git4-fix-to-landed-wave47-1214.md`, 2026-12-15): 0/5 evidenced (lower bound),
  median filed->commit 3887 s (1316-15427 s, n=5), commit->hub bracket [143,999] s. Wave46b
  (`studies/git33-fix-landed-recovery-wave46b-1214.md`, 2026-12-15): 0/9 slice of 0/11 full,
  bracket [152,208] s full, filed->land median 11170 s slice (n=9). Wave-38
  (`studies/git4-fix-to-landed-wave38-1214.md`, 2026-12-14): 1/5 evidenced (kit 1/2, study 0/3) —
  the most recent priced non-zero wave in this series; ceiling median 7524 s, bracket [141,163] s.
  Wave-39 (2026-12-14): 0/4. Wave-41 (2026-12-14): 0/3, median 10904 s. Wave-31 (2026-12-14): 3/17
  evidenced, 2/2 in-window recoveries by form change, batch median 11605.5 s.
- **Set L — dated leg scales (method, cited, never interpolated onto W55):** git47
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14): FIX->re-READY median 911 s
  (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4; 1134-2010 s), form changes 7/7
  PASS vs identical-form repeats 0/8 PASS at median interval 1622 s (n=5). git39
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14): FIX->READY median 1274 s
  (n=13, 308-10262 s), outside-FILES band 548 s (n=6).
- **Bands:** clock source (tier B hub window start vs tier M carrier train vs tier D filing);
  carrier identity (seat-matched vs subject-matched — subject match is 0/8 for `wave55`, seat
  match 8/8); delivery form (study `.md` only vs study+test/kit carrier — W55 is 8/8 study-form);
  own-row FIX evidence (marker vs none-evidenced vs unscannable); rounds evidenced (1 / 2 / >=3 /
  NIC — carrier rounds are NIC, landing form is round-1 single-commit, builder==carrier content
  8/8); filing batch (one batch, spread 12 s); landing status (on `origin/main` first-parent vs
  branch-side builder commit vs NIC hub pairing); scoped-floor step (>=1951 wave-53 -> >=1960
  wave-55 — stated snapshots, deltas unscanned). Every rate states its denominator; a band with
  n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Table 1 — Wave-55 carrier rows by filing time (this file, tier M/D; hub start tier B)

| Seat · row id | Filed (D) | Carrier squash (M) | Ceiling filed->carrier | Own-row FIX marker (location-scoped) | Naming commits msg-grep --all / fp origin/main / HEAD (file-touch --all) |
|---|---|---:|---:|---|---:|
| git21 · `t_26121501372532a024` | 2026-12-15 01:37:25Z | `6400631` 01:58:45Z | 1280 s | none | 2 / 1 / 1 (2) |
| git22 · `t_2612150137274a5731` | 01:37:27Z | `f2b092e` 01:58:51Z | 1284 s | none | 2 / 1 / 1 (2) |
| git23 · `t_261215013729ddce68` | 01:37:29Z | `d5ac083` 01:58:55Z | 1286 s | none | **1** / 1 / 1 (2) |
| git24 · `t_261215013731550fdf` | 01:37:31Z | `7aa2e8a` 01:58:53Z | 1282 s | none | **1** / 1 / 1 (2) |
| git25 · `t_261215013732856a23` | 01:37:32Z | `551f72c` 01:58:57Z | 1285 s | none | 2 / 1 / 1 (2) |
| git26 · `t_261215013734eb367e` | 01:37:34Z | `871754b` 01:59:00Z | 1286 s | none | 2 / 1 / 1 (2) |
| git29 · `t_26121501373620bdb1` | 01:37:36Z | `5639a63` 01:58:49Z | 1273 s | none (3 bracket lines, scoped out) | 2 / 1 / 1 (2) |
| git30 · `t_26121501373738e144` | 01:37:37Z | `6c1db5b` 01:58:47Z | 1270 s | none (3 bracket lines, scoped out) | 2 / 1 / 1 (2) |

All filings 2026-12-15; every landing touches exactly one `studies/*.md` file; carrier train span
15 s (01:58:45-01:59:00Z); tier-B hub start 02:00:49Z is a separate clock (end string unscanned).

### Summary bands (n + medians/rates; recomputed 2026-12-15)

| Band | n | Median ceiling filed->land | Range | Evidenced recoveries (location-scoped) | Landing status |
|---|---:|---:|---|---:|---|
| Wave-55 carrier (this file, tier M/D) | 8 | **1283 s (21.4 min)** | 1270-1286 s | **0/8 = 0%** (lower bound) | 8/8 on fp `origin/main`; hub pairing NIC |
| Naive bracket scan on same carrier | 8 | — | — | 2/8 rows, 6 lines (prose quotes) | same files, definition-sensitive |
| Wave53 predecessor carrier (cited, 2026-12-15) | 8 | 1591 s (26.5 min) | 1576-1597 s | 0/8 (5 bracket lines scoped out) | bracket [126,157] s |
| Wave50b predecessor train (cited, 2026-12-15) | 10 | 5485 s (91.4 min) | 2202-8553 s | 0/10 (16 either-pattern lines scoped out) | 10/10 priced train |
| Wave47 cohort (cited, 2026-12-15) | 5 | 3887 s filed->commit | 1316-15427 s | 0/5 (lower bound) | bracket [143,999] s |
| Wave46b slice (cited, 2026-12-15) | 9 | 11170 s (186.2 min) | 4048-16365 s | 0/9 (0/11 full) | bracket [152,205] s slice |
| Wave-38 cohort (cited, 2026-12-14) | 5 | ceiling 7524 s | 5534-9251 s | 1/5 (kit 1/2, study 0/3) | bracket [141,163] s |
| Wave-31 cohort (cited, 2026-12-14) | 17 | 11605.5 s batch median | 1370-22689 s | 3/17 (2/16 in-window form change) | 1 censored rescue |
| Wave-55 refill, this row (tier D vs B) | 1 | filed 394 s after hub window start | point (tier D vs B) | — | this row, post-freeze commit |

Deciding numbers:

- **Zero evidenced recoveries on the priced carrier; the naive scan invents two.** Location-scoped:
  0/8 headings at line start, 0/8 own-id + marker lines, 0/8 commit messages carrying the bracket
  marker, 0/8 second first-parent naming commits. Naive: `[burst_lander round` lines in 2/8 files
  (git29 lines 29,38,78; git30 lines 163,167,241 — 6 lines), loose substring the same 2/8 rows /
  7 lines, `## FIX answer` substring 2/8 rows / 12 lines. Every hit sits in the two files whose
  subject is FIX itself and quotes the criterion in prose; none carries its own row id. Counting
  rows blindly by any string prints a false 2/8 FIX rate (25%) on a cohort whose carrier shows no
  FIX leg — the wave50b/wave53 trap (2026-12-15) repeating exactly, at the same file count.
- **Subject grep alone would censor a priced wave.** 0/3,167 commit subjects match `wave55`,
  `wave-55`, `cycle475` or `t_2612150207` at freeze `871754b`, yet the seat-matched carrier
  prices 8/8 rows (content, filings, closure all in-clone). The wave-50 git30 file (2026-12-15)
  stopped at the subject scan because its brief named no landings; this brief names 8 seats +
  proofs, so the greedy-censor reading is refuted by the brief's own tier-B set. The honest split
  is: carrier priced 8/8, hub pairing NIC 8/8.
- **Ceiling median 1283 s is one-batch queue age, and its nearness to the 1274 s FIX leg is a
  clock coincidence to refuse.** Filings span 12 s (01:37:25-37Z), ceilings span 16 s
  (1270-1286 s) with 0 markers in the batch; the whole spread is filing+train jitter, not rework.
  The dated FIX->READY leg scale is 1274 s (n=13, git39 test, 2026-12-14) — 9 s from this
  cohort's median ceiling, on a different clock (FIX event -> hub re-READY vs filing -> carrier
  squash with no FIX event evidenced). Quoting 1283 s as a recovery leg would price queue age as
  rework; the predecessor train makes the same point at 3.9x spread (2202-8553 s at constant 0/10).
- **Naming closure must be checked two ways at this freeze — message grep alone now under-reads.**
  First-parent and `HEAD` naming are 1/row for 8/8 rows; file-touch `--all` is 2/row for 8/8 rows
  (builder commit 2026-12-15T01:47:05Z git21 `66912f7` through 01:50:37Z git26 `1cc573b`, all
  parented on `a9c39d3`, plus the train commit). But message-grep `--all` reads **1** for git23
  (`6848e2e`) and git24 (`b65a83d`) because their builder subjects omit the row id — the first
  cohort in this series where the wave53 "message-grep reads 2 for every row" closure (2026-12-15)
  fails on subject format alone. A falsifier built on message grep alone would book git23/git24 as
  single-commit rows and still (correctly) read 0 second fp-rounds; built on `--all` alone it
  would book 8/8 phantom second rounds. The robust closure is fp count + file-touch, both 1 / 2.
- **No form change is visible in-clone: builder file == carrier file 8/8.** Each row's builder
  commit file is byte-identical to its train (carrier) file (empty diff 8/8, recomputed this run),
  so there is no round-2 content change between original delivery and landing in this clone. When
  a recovery is evidenced in this series it changed form (wave-7, wave-31, wave-38 kit row; git47
  form changes 7/7 PASS vs identical repeats 0/8 PASS, 2026-12-14) — nothing here evidences one.
- **The two clocks differ by a predecessor-sized lag, and only the start edge is quotable.** Train
  tip 01:59:00Z -> tier-B window start 02:00:49Z = 109 s; train start 01:58:45Z -> window start =
  124 s; carrier->hub-start lag [109,124] s (recomputed this run) sits beside the cited
  predecessor brackets ([126,157] s wave53, [152,208] s wave46b, [143,999] s wave47 — all
  2026-12-15). The brief's end string `-01:15Z` does not parse as an unambiguous timestamp (see
  Limits), so no upper any-pair edge is quoted as fact. Train order (git21,30,29,22,24,23,25,26)
  is not the brief's seat-list order, and the brief does not state landing order, so no per-row
  pairing is assigned.
- **Floors and probe are tier-B snapshots; their deltas do not price rows.** Scoped ladder
  >=1951 (wave-53, 2026-12-15) -> >=1960 (wave-55, 2026-12-15): stated step +9, while the same
  brief quotes "8 new since 2026-12-15T01:57:06Z" (99 s before the train start, 223 s before the
  window start). Snapshots at different instants and filters are not subtracted into a landing
  count — the 1-landing gap between the stated step and the quoted batch is unscanned, not
  reconciled. Probe claimed11/todo33/blocked15 (wave-53) -> claimed43/todo1/blocked15 (wave-55)
  moves the mix sharply with the probe instant unscanned; blocked seats are byte-identical across
  the two briefs and are cited, never counted.

## Findings

F1. **Wave-55 recovery is priced from the carrier: 0/8 location-scoped, hub pairing NIC.** The
seat-matched train (tier M) prices filings, ceilings, markers, closure and form identity for 8/8
rows; the tier-B window start (tier B) bounds the cohort but pairs with no row. "Censored by
subject grep" and "paired by assumed order" are both misquotes; the split quote is carrier 8/8
priced, hub 8/8 NIC.
F2. **The marker trap scales with subject, not with FIX incidence — and the naming trap has a new
edge.** Both FIX-subject files (git29, git30) carry the naive hits (6 bracket lines, 12
`## FIX answer` substring lines); the six non-FIX-subject files carry none. Location-scoping
removes every hit on both trains measured (wave50b 16 either-pattern lines, 2026-12-15; wave-53
predecessor 5 bracket lines, 2026-12-15; wave-55 carrier 6 bracket lines, this run). Separately,
message-grep naming now under-reads git23/git24 (builder subjects omit the row id) — closure
needs the file-touch count alongside it.
F3. **When a recovery is evidenced in this series, it changes form; nothing here evidences one.**
Wave-7 4/4 and wave-31 2/2 in-window recoveries changed vehicle; wave-38's sole recovery is the
kit row (1/2, studies 0/3); git47 counts form changes 7/7 PASS vs identical repeats 0/8 PASS
(2026-12-14). Wave-55 carrier is 8/8 round-1 single-file studies, builder==carrier content 8/8,
with 0 evidenced legs opening — the study-form cell extends its priced zero streak (wave50b 0/10,
wave53 predecessor 0/8, wave-55 carrier 0/8, all cited).
F4. **Closure must be first-parent and file-touched to mean anything at a freeze with live builder
branches.** `--all` naming by file-touch is 2/row here by construction (builder commit + train
commit); fp-main/HEAD are 1/row; message-grep `--all` is 2 for six rows and 1 for git23/git24 by
subject format. The recovery falsifier is therefore the fp count (either naming method) re-checked
at the quote's freeze, which is also what keeps the wave53 closure (2/2/1 at `a9c39d3`,
2026-12-15) comparable once the method is stated.
F5. **Age, probe mix and floor steps are ruled out as recovery clocks on this cohort too.**
Ceilings 1270-1286 s at 0/8 in one batch; the 1283 s median sits 9 s from the cited FIX->READY
leg scale 1274 s (n=13) by clock coincidence; probe and floor move between snapshots whose
instants are unscanned. An age screen would spend phantom triage on this batch and miss the
form-change ground that actually evidences a recovery.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Price a hub-named recovery wave from its seat-matched carrier: location-scoped own-row markers + first-parent naming closure checked by both message grep and file-touch at the freeze, carrier and hub clocks quoted separately, carrier->hub only as a cohort lag/bracket — never censored by subject grep alone, never paired per row by assumed order.** Deciding numbers: W55 subject grep 0/3,167 vs seat match 8/8; location-scoped 0/8 vs naive 2/8 rows (6 lines, all prose in git29/git30); fp naming 1/row, file-touch 2/row, message-grep 1 for git23/git24 (subject format); builder==carrier content 8/8; carrier->hub-start lag [109,124] s cohort-only. Falsifiable next wave: a row priced FIX-evidenced from a prose quote, or a second fp naming commit booked without a marker, refutes it. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Quote both clocks and both scan definitions whenever a wave is named by a hub window: tier-B window start (and end only if it parses), tier-M carrier span, the gap between their nearest edges, and naive vs location-scoped counts side by side.** Deciding numbers: carrier span 15 s vs nearest-edge gap 109 s; naive 2/8 vs scoped 0/8 on the same eight files; ceiling median 1283 s (filed->carrier) vs leg scale 1274 s (FIX->re-READY, n=13) — the 9 s nearness is the trap a single-clock quote falls into; brief end `-01:15Z` quoted verbatim, never completed by assumption. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **On a FIX ground, spend the round-2 form change immediately; an identical-form resubmit is priced as a repeat, not a recovery.** Deciding numbers: wave-7 4/4, wave-31 2/2 in-window and wave-38's sole kit recovery changed form; git47 form changes 7/7 PASS vs identical repeats 0/8 PASS at median interval 1622 s (n=5); dated legs FIX->LANDED 1603 s (n=4), FIX->re-READY 911 s (n=4), FIX->READY 1274 s (n=13) stay cited per cohort, never assigned to carrier rows with no FIX event; W55 builder==carrier 8/8 shows what the no-recovery form looks like. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **State the slice, all denominators and the freeze HEAD with every recovery quote (seats named vs rows priced vs rows hub-paired; naming by which method).** Deciding numbers: W55 quotes three different denominators on one cohort — 8 tier-B seats, 8 carrier rows priced, 0 hub-paired rows — plus two naming denominators (message-grep 2/1 split, file-touch 2/8) that disagree on git23/git24; a naked "0/8 FIX" without the scoped/lower-bound/method qualifiers misprices all of them. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 (REJECTED) | **Read wave-55 by subject grep ("0 wave55 subjects, therefore unscanned/zero"), by the naive marker count ("2/8 FIX"), by message-grep naming alone, or screen it by ceiling/probe/floor.** Deciding numbers against: subject grep 0/3,167 coexists with an 8/8 seat-matched carrier priced this run; naive bracket hits are 6 prose lines in the 2 FIX-subject files with 0 own-id lines and 0 headings; message-grep reads 1 for git23/git24 while file-touch reads 2; ceilings span 16 s at constant zero markers; floor step +9 vs "8 new" snapshot delta is unscanned between instants (2026-12-15). | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1.** It is the only rule decidable today from wave-55's own records: the carrier
prices content and closure for 8/8 rows, the brief prices the cohort bound, and neither record
pairs a carrier clock to a hub clock per row. Rule 2 keeps the two-clock/two-scan quote honest;
rule 3 chooses the recovery form once a FIX is evidenced; rule 4 keeps denominators attached;
rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of` drops the event
  `at` (re-read 2026-12-15) and no board export is committed in this clone; the claim POST stamps
  nothing (`burst/supervisor.py:93-94`). Middle legs (READY-r1 -> FIX -> re-READY-r2 -> hub
  LANDED) are NIC 8/8 — stated, never zero, never interpolated from cited brackets
  ([126,157] s wave53 predecessor; [152,208] s wave46b full; [143,999] s wave47).
- **Carrier==hub identity is DECIDED for classification, assumed only for the lag.** The
  seat-matched train subjects are cycle472/wave53 studies (tier M) whose seats the wave-55 brief
  names as emptied by landings with hub start 2026-12-15T02:00:49Z (tier B); whether the hub
  window records these exact train commits at a 109-124 s lag or a distinct re-land not in this
  clone (0 `wave55`/`cycle475` subjects in 3,167 `--all` commits at freeze `871754b`) cannot be
  settled in-clone. The 0/8 location-scoped verdict is a property of the delivered carrier content
  and survives either reading; the [109,124] s lag does not, and is quoted under the assumption.
- **The brief's window end is unscanned.** The brief quotes the window as
  `2026-12-15T02:00:49-01:15Z`; the `-01:15Z` end fragment is not an unambiguous timestamp as
  written, so no window span and no full any-pair bracket are quoted. Conditional reading only
  (not used): if the end were 2026-12-15T02:01:15Z (26 s span), the any-pair bracket would be
  [109,150] s — stated so a later reader with the hub record can check it, never as a finding.
- **"0/8 FIX" is an in-clone lower bound.** A hub-side FIX that changed no visible form would
  leave no landed marker and no second fp naming commit; hub notes are NIC, so that censoring
  cannot be excluded — the same caveat carried by every predecessor in the series.
- **Scoped-floor and probe deltas are unscanned.** >=1951 -> >=1960 is a +9 stated-floor step
  between snapshots at different instants/filters, against the brief's own "8 new since
  2026-12-15T01:57:06Z"; the difference accrued between snapshots (and any floor lag vs true hub
  landings) is not reconciled here. Probe claimed43/todo1/blocked15 has no stated instant.
- **Slice definition, stated.** W55 = the tier-B zero-open seats at the cycle475 probe (8 seats),
  priced via their carrier rows (the cycle472/wave53-slug studies). The predecessor wave53
  carrier was the cycle469 rows on the same 8 seats; the two cohorts are consecutive passes, not
  the same rows, and their ceilings are never pooled.
- **Small n, one batch, one day.** n=8, all study-form, filings within 12 s on 2026-12-15:
  0/8 is a count on one landing pass, not a fleet FIX rate; no pooled recovery rate is quoted
  across cohorts, and cross-wave form splits are form-discipline readings, not causal estimates.
- **Sibling overlap, bounded.** Git29 wave55 owns this cohort's FIX->READY->LANDED legs (in
  flight, no wave55 file in-clone at freeze); git30 wave53 + git29 wave53 own the predecessor
  cohort, git33 wave46b the bracket method, git4 wave47 the scannable-clean shell, git29 wave50b
  the priced predecessor train, git30 wave50 the subject-grep censoring — cited where they touch
  this question, not duplicated. The blocked-15/14-seat HELP originals (tier B) are cited, never
  edited, never counted as wave-55 landings. Fleet repo only; this round one study file; no
  engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill8 cycle475, allocation git30 fix-landed-recovery-wave55): 8 rows landed git at `2026-12-15T02:00:49-01:15Z` as quoted on seats git21,22,23,24,25,26,29,30, proofs PASS; probe claimed43/todo1/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open the 8 seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1960, 8 new since 2026-12-15T01:57:06Z | 2026-12-15 | tool (row brief) | Row set, hub window start, probe mix, blocked set, scoped count; window end unscanned |
| S2 | `git log` recomputed this run at freeze HEAD `871754b` (= `origin/main`, committer 2026-12-15T01:59:00Z): 3,167 `--all` commits, 0 subjects matching `wave55`/`wave-55`/`cycle475`/`t_2612150207`; carrier train `HEAD~8..HEAD` 01:58:45-01:59:00Z (6400631, 6c1db5b, 5639a63, f2b092e, 7aa2e8a, d5ac083, 551f72c, 871754b), one studies file each, author==committer 8/8, ceilings 1270-1286 s median 1283 s (n=8); builder commits 2026-12-15T01:47:05Z-01:50:37Z parented on `a9c39d3`, builder file == carrier file 8/8; own row filed 2026-12-15T02:07:23Z (tier D), 394 s after window start (stdlib `datetime`/`statistics`) | 2026-12-15 | tool (git measurement) | Carrier identification, ceilings, naming closure, form identity, clock split |
| S3 | Marker + naming scan recomputed this run (three definitions + headings + own-id lines + commit messages, at each carrier commit; naming by message grep, file-touch and first-parent): bracket lines git29 3 (lines 29,38,78) + git30 3 (lines 163,167,241) = 6 in 2/8 files; loose substring same 2/8 rows / 7 lines; `## FIX answer` substring 2/8 rows / 12 lines; headings at line start 0/8; own-id + marker lines 0/8; commit-message bracket marker 0/8; fp naming 1/row 8/8, file-touch 2/row 8/8, message-grep 2 for six rows and 1 for git23/git24 | 2026-12-15 | tool (git measurement) | Scan-definition trap, naming-method split, location-scoped 0/8 verdict |
| S4 | `studies/git30-fix-landed-recovery-wave53-1214.md` (2026-12-15): predecessor carrier 0/8 location-scoped own-row FIX, ceiling median 1591 s (1576-1597 s, n=8), 5 bracket lines in 2/8 files scoped out, naming 2/1/1 by message grep at its freeze, bracket [126,157] s | 2026-12-15 | method | Predecessor cohort (the cycle469 carrier), seat-match method continuity |
| S5 | `studies/git29-fix-to-landed-wave53-1214.md` (2026-12-15): predecessor cohort path legs filed->orig median 927.5 s, orig->squash 664 s (n=8), 0/8 own-row FIX at orig and at squash | 2026-12-15 | method | Orig-leg precedent (cited, not priced here — git29 wave55 owns W55 legs) |
| S6 | `studies/git29-fix-to-landed-wave50b-1214.md` (2026-12-15): predecessor train 0/10 location-scoped own-row FIX, ceiling median 5485 s (2202-8553 s, n=10), 16 either-pattern prose lines in 3/10 files scoped out | 2026-12-15 | method | Seat-match method, prose-hit exclusion |
| S7 | `studies/git30-fix-landed-recovery-wave50-1214.md` (2026-12-15): subject-grep censoring at freeze `a2009ec` (0/3,101 subjects, 0 priced), scoped >=1914 unchanged, probe claimed34/todo8/blocked15 | 2026-12-15 | method | Censoring trap inverted here, floor/probe ladder inputs |
| S8 | `studies/git33-fix-landed-recovery-wave46b-1214.md` (2026-12-15): 0/9 slice / 0/11 full own-row FIX, commit->LANDED bracket [152,208] s full / [152,205] s slice, filed->land medians 11170 s slice (n=9) / 5837 s full (n=11) | 2026-12-15 | method | Bracket method and scale |
| S9 | `studies/git4-fix-to-landed-wave47-1214.md` (2026-12-15): 0/5 own-row FIX evidenced (lower bound), median filed->commit 3887 s (1316-15427 s, n=5), commit->hub bracket [143,999] s | 2026-12-15 | method | Scannable-clean shell, bracket range |
| S10 | `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14): 1/5 evidenced (kit 1/2, study 0/3), ceiling median 7524 s (5534-9251 s, n=5), bracket [141,163] s | 2026-12-14 | method | Most recent priced non-zero wave, form split |
| S11 | `studies/git30-fix-landed-recovery-wave31-1214.md` (2026-12-14): 3/17 evidenced (2/16 in-window round 2 by form change; 1 censored rescue), batch median 11605.5 s | 2026-12-14 | method | Censor/ancestry rule, form-change ground |
| S12 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY median 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4); form changes 7/7 PASS vs identical repeats 0/8 PASS (median interval 1622 s, n=5) | 2026-12-14 | method | Form-change split, dated leg scales (cited, not pooled) |
| S13 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated leg scale, 9 s clock-coincidence trap (cited, not pooled) |
| S14 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read this run 2026-12-15); `:93-94` claim POST stamps nothing; `tools/` holds only `study_freshness_check.py` (re-verified 2026-12-15) | 2026-12-15 | tool | NIC boundary for every per-row hub second; FIRST-GO substitute check |
| S15 | Row-id decode method (first 12 digits as YYMMDDHHMMSS UTC), per `tests/test_fill23_claim_to_land_1210.py` (validated 2026-12-10) | 2026-12-10 | method | Tier-D filed instants |

Dated tally: S1-S15 = 15 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool
threshold at reference date 2026-12-15. Medians, the 15 s carrier span, the 109 s / 124 s
carrier->hub-start lag edges, 394 s / 503 s refill lags and floor arithmetic are ordinary
stdlib `datetime`/`statistics` computations on the stated rows (proven math, flagged, not counted).

## FILES

studies/git30-fix-landed-recovery-wave55-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git30-fix-landed-recovery-wave55-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave55-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave55-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing
harness `opencode.json` edit (present before this row's first edit) is restored before commit
and never staged.

CHECK output (filled from this run, checker sub-agent):

- `test -f studies/git30-fix-landed-recovery-wave55-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave55-1214.md` → `95` at checker time (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave55-1214.md --today 2026-12-15` → exit 0: `dated=37 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 146.81s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` at checker time → ` M opencode.json` (pre-existing harness edit) plus `?? studies/git30-fix-landed-recovery-wave55-1214.md` only; the harness edit is restored before commit and never staged.
