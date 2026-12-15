# git30 fix-landed-recovery-wave53 1214: FIX->LANDED recovery on wave-53 — 8/8 seat-matched carrier rows priced in-clone, 0/8 location-scoped own-row FIX markers (naive scan 2/8 prose hits), ceiling median 1591 s, hub pairing NIC

Study date: 2026-12-15

Slug: `git30-fix-landed-recovery-wave53-1214` · Seat: git30 · This row: `t_26121501373738e144`
(SL-GOAL fill8 cycle472; filed 2026-12-15T01:37:37Z by row-id decode, tier D) · Scope: of the
wave-53 cohort at the cycle472 probe (tier B, this brief, 2026-12-15: 8 rows landed git at
2026-12-15T01:30:59-01:31:17Z on seats git21,22,23,24,25,26,29,30, proofs PASS; probe
claimed11/todo33/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open exactly
git21,22,23,24,25,26,29,30; blocked15 rows / 14 seats HELP originals git1,2,9,10,13,14,16,19,21,
24,27,34,40,42, cite do not edit; scoped landed >=1951, 8 new since 2026-12-15T01:22:23Z), which
landings came back from a FIX, what the recovery path cost, how much of the FIX->LANDED leg is
measurable in-clone, and which single rule a lead should apply at the next wave so a recovery is
priced by the right clock and a censored-looking refill wave is not misread either way.

Unlike the wave-50 git30 brief (2026-12-15), this brief names the landed seats, a hub window and
proofs PASS — but at this clone's freeze the wave-53 window clock (tier B) is 126 s after the
freeze HEAD committer clock (tier M), and 0 commit subjects match `wave53`/`cycle472`. The cohort
is therefore priced by **seat+subject carrier match** (the wave50b method), with the two clocks
never paired per row: DECIDED below.

Gap-only vs siblings (cite landed rows, do not duplicate): git29 wave53 (`fix-to-landed-wave53`,
in flight at this freeze, no wave53 file in this clone) owns the FIX->READY->LANDED path legs for
this cohort; this file owns only the recovery classification (own-row markers, naming closure,
form) and the carrier-vs-hub clock boundary. Landed predecessors that own the shared legs: git29
wave50b (`studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15) for the seat-matched train
method and the prose-hit exclusion on the predecessor train, git30 wave50
(`studies/git30-fix-landed-recovery-wave50-1214.md`, 2026-12-15) for the subject-grep censoring
trap this wave must not repeat, git33 wave46b (`studies/git33-fix-landed-recovery-wave46b-1214.md`,
2026-12-15) for the commit->hub bracket, git4 wave47 (`studies/git4-fix-to-landed-wave47-1214.md`,
2026-12-15) for the scannable-clean shell.

FILES: studies/git30-fix-landed-recovery-wave53-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first action, measured 2026-12-15); it is left untouched by the
analysis and restored before commit, never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave53-1214.md` answering the
  fill8 cycle472 git30 allocation: FIX->LANDED recovery wave-53. Done-when: question; method
  (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact slug is fixed by this seat's
  predecessors (wave50 censored form, wave43 censored form, both 2026-12-14/2026-12-15) and the
  priced seat-matched train method of git29 wave50b (2026-12-15): count a landing as a FIX
  recovery only on its own row's round-N marker (`## FIX answer` heading or `[burst_lander
  round N]` in the landing commit message / own-row evidence location), never on the word
  "fix", on prose marker quotes, or on filed age; require first-parent naming closure before
  any FIX->LANDED point; quote commit->hub only as an any-pair bracket. Gap this file fills:
  wave-53 is the first allocated recovery wave whose brief names landed seats + window + proofs
  while the clone freeze predates the window clock — the cohort must be priced by carrier match
  with the clock split stated, neither censored by subject grep (wave50 error) nor paired by
  assumed order.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `a9c39d3` (= `origin/main`;
  committer 2026-12-14T20:28:53-05:00 = 2026-12-15T01:28:53Z, tier M) with stdlib `datetime`/
  `statistics` and git reads (`%cI` normalised to UTC, `log --all`): 3,124 commits; **0 subjects**
  matching `wave53`, `wave-53`, `cycle472` or `t_2612150137`. The seat-matched carrier train is
  the contiguous 8-commit segment `HEAD~8..HEAD` (`0a77b76` git30 01:28:40Z, `c63519b` git26,
  `80d9e47` git25, `612dd89` git22, `e1bb5ef` git24, `69d7328` git21, `9d99ba0` git23, `a9c39d3`
  git29 01:28:53Z; 13 s span), seats matching the tier-B wave-53 list 8/8, each landing exactly
  one `studies/*.md` file, author==committer 8/8. Ceilings filed (D) -> carrier squash (M):
  median 1591 s, range 1576-1597 s, spread 21 s (n=8, filings 2026-12-15T01:02:13Z-01:02:24Z,
  one batch). Naming counts per row id: `--all` 2 / first-parent `origin/main` 1 / `HEAD` 1 for
  8/8 rows — the second `--all` hit is each row's builder commit on its burst branch
  (2026-12-15T01:15:59Z-01:20:05Z), not a FIX round. Marker scan of each landed file + commit
  message (three definitions + heading + own-id scope): bracket lines 2/8 rows (5 lines:
  git29 lines 29,38,81; git30 lines 46,132 — prose criterion quotes), loose substring 2/8 rows
  (5 lines), `## FIX answer` substring 2/8 rows (8 lines), heading at line start 0/8, own-id +
  marker lines 0/8, commit-message bracket marker 0/8 — location-scoped own-row FIX evidence
  **0/8**. Tier-B hub window 2026-12-15T01:30:59Z-01:31:17Z (18 s span) starts 126 s after the
  train tip; any-pair carrier->hub bracket [126,157] s if carrier and hub landings are the same
  landings. My own row `t_26121501373738e144` decodes filed 2026-12-15T01:37:37Z (tier D) —
  380 s after the tier-B window end and 524 s after the train tip — i.e. this row is a post-wave-53
  refill, not a wave-53 landing. Per-row hub READY/FIX/LANDED seconds remain NIC
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15).
- **PLAN:** (1) fix the wave-53 row set twice, stated separately — tier-B hub set (8 named seats,
  window, proofs) and tier-M carrier set (seat+subject-matched train at freeze) — and DECIDE the
  pricing rule that keeps the clocks unpooled; (2) decode filings, compute ceilings; (3) own-row
  FIX-marker scan (three definitions + location scope) and naming-commit counts (`--all` /
  first-parent / `HEAD`), separating builder commits from train commits; (4) place wave-53 on
  the scoped-floor ladder (>=1901 -> >=1914 -> >=1951) and probe ladder without reconciling
  snapshot deltas inventively; (5) price against the measured predecessor series (wave50b priced
  train, wave38 last priced non-zero, wave39/41/46b/47 clean) and dated leg scales without
  pooling tiers or cohorts into a fleet rate; (6) score the ranked recipe; (7) state
  limits/unscanned scope; (8) checker sub-agent runs the brief CHECK, freshness and the full
  suite; (9) restore `opencode.json` and commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope stated (hub pairing NIC, no
  invented leg); freshness exit 0 at reference 2026-12-15; only this file in the committed diff;
  full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`, re-verified
2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed. No production
code is added by this row (one study file), so there is no new function to test-first; the brief
CHECK + freshness tool + full suite are the tests.

## Question

For wave-53 at the cycle472 probe on 2026-12-15 (tier B: 8 rows landed git
2026-12-15T01:30:59-01:31:17Z on seats git21,22,23,24,25,26,29,30, proofs PASS; probe
claimed11/todo33/blocked15; scoped landed >=1951), which landings came back from a FIX, what did
the recovery path cost, how much of the FIX->LANDED leg is measurable in-clone while per-row hub
seconds are not, and which single rule should a lead apply at the next wave so a recovery wave
named only by a hub window is priced from its carrier without pairing clocks that were never
paired?

One-line answer: **wave-53 is priced from its seat-matched carrier, not censored and not
hub-paired: the 8-commit train at HEAD `a9c39d3` (2026-12-15T01:28:40-53Z, tier M) matches the
tier-B seats 8/8, every row lands one studies file once on first-parent `origin/main`, and the
location-scoped own-row scan evidences 0/8 FIX recoveries (naive bracket scan reads 2/8 rows /
5 lines, all prose criterion quotes in the two FIX-subject files); ceilings filed->carrier are
1576-1597 s, median 1591 s (n=8, one filing batch spread 11 s) — queue age, not rework. The
tier-B window (2026-12-15T01:30:59-01:31:17Z) starts 126 s after the train tip, so per-row
carrier->hub pairing is NIC and only an any-pair bracket [126,157] s is quotable if carrier and
hub landings are the same landings; middle legs READY->FIX->re-READY stay NIC 8/8. DECIDED:
price wave-53 recovery from the seat-matched carrier (location-scoped markers + first-parent
naming closure at this freeze), quote the tier-B window and the [126,157] s bracket as cohort
bounds only, and never pair a carrier clock to a hub clock per row (ranked rules 1-2).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, Mq = quoted inside landed content, NIC = not in clone):

- **Freeze (tier M):** HEAD `a2009ec` is superseded — this run's freeze is HEAD `a9c39d3`
  (committer 2026-12-14T20:28:53-05:00 = 2026-12-15T01:28:53Z), identical to `origin/main`;
  local `main` lags at `a2009ec` (2026-12-15T01:00:15Z) and is not used. Committer offsets are
  -05:00 in the train commits; all git times below are converted to UTC. Commit times are never
  relabelled as hub times.
- **Set W53-B — wave-53 hub set (tier B only, n=8 seats, 2026-12-15).** The brief names 8 rows
  landed git at 2026-12-15T01:30:59-01:31:17Z (18 s span, recomputed this run) on seats
  git21,22,23,24,25,26,29,30 with proofs PASS; probe claimed11/todo33/blocked15; doubles
  git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open the same 8 seats; blocked15 rows / 14 seats
  (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) HELP originals cited, never edited, never counted
  as wave-53 landings; scoped landed >=1951 with 8 new since 2026-12-15T01:22:23Z. No per-row
  hub LANDED seconds are given; the seat list order is not stated to be landing order.
- **Set W53-M — wave-53 carrier set (tier M, n=8 rows, priced DECIDED).** The contiguous train
  `HEAD~8..HEAD` at freeze `a9c39d3`: `0a77b76` git30, `c63519b` git26, `80d9e47` git25,
  `612dd89` git22, `e1bb5ef` git24, `69d7328` git21, `9d99ba0` git23, `a9c39d3` git29
  (2026-12-15T01:28:40-53Z, 13 s span), subjects `SL-GOAL study git<seat> ... [fill10-cycle469]`
  naming row ids filed 2026-12-15T01:02:13Z-01:02:24Z, each landing exactly one `studies/*.md`
  file, all 8 ancestors of HEAD/`origin/main`, author==committer 8/8, first-parent naming count
  1 per row id. Identification: seats match the tier-B zero-open list 8/8 and the train is the
  tip segment of `origin/main` at freeze; its subjects say cycle469/wave50 because the carrier
  rows are the cycle469 studies whose seats the wave-53 brief names as emptied — the wave number
  is the hub pass label (tier B), the cycle tag is the row filing batch (tier M), and the two
  are never merged into one clock. **DECIDED:** recovery classification is priced from this
  carrier (content + closure are in-clone facts); the hub window is quoted as a cohort bound
  only, and carrier==hub identity is assumed only for the any-pair bracket, stated as such.
  Time fields `t(filed)` (D), `t(squash=carrier)` (M) are computable 8/8; `t(claimed)`,
  `t(FIX)`, `t(re-READY)`, `t(hub LANDED)` are NIC per row (`burst/supervisor.py:102-106`
  `notes_of` drops the event `at`, re-read 2026-12-15; claim POST stamps nothing,
  `burst/supervisor.py:93-94`). This row itself, `t_26121501373738e144` filed
  2026-12-15T01:37:37Z (tier D), 380 s after the tier-B window end, is a cycle472 refill of the
  emptied git30 seat and is not a wave-53 landing.
- **Own-row FIX scan (tier M, three definitions + location scope):** for each landed file at its
  carrier commit, count (a) lines containing `[burst_lander round`, (b) lines containing the
  loose substring `burst_lander round`, (c) lines containing `## FIX answer`, (d) lines starting
  with the heading `## FIX answer`, and (e) lines carrying the row's own id together with a
  marker; plus each commit message for the bracket marker. A row counts as FIX-evidenced only if
  its landing commit message quotes `[burst_lander round N]`, or its landed diff carries its own
  round marker / FIX-answer heading for its own row — prose citations of the criterion and
  generic method quotes do not count (the wave50b lesson, `studies/git29-fix-to-landed-
  wave50b-1214.md`, 2026-12-15). Falsifier: a second **first-parent** naming commit for the row
  id; a builder-branch commit naming the row is original delivery, not a recovery round, and is
  counted separately.
- **Set C — measured predecessor recovery cohorts (cited, tier M/Mq, never pooled into a fleet
  rate):** wave50b predecessor train (`studies/git29-fix-to-landed-wave50b-1214.md`,
  2026-12-15): 0/10 location-scoped own-row FIX on seats git4,6,21,22,23,24,25,26,29,30, ceiling
  median 5485 s (2202-8553 s, n=10), naive bracket lines in 3/10 files (16 either-pattern lines)
  all scoped out. Wave-50 git30 subject-grep read (`studies/git30-fix-landed-recovery-
  wave50-1214.md`, 2026-12-15): 0 priced at its freeze `a2009ec` — the censoring trap this wave
  inverts by seat matching. Wave47 (`studies/git4-fix-to-landed-wave47-1214.md`, 2026-12-15):
  0/5 evidenced (lower bound), median filed->commit 3887 s (1316-15427 s, n=5), commit->hub
  bracket [143,999] s. Wave46b (`studies/git33-fix-landed-recovery-wave46b-1214.md`,
  2026-12-15): 0/9 slice of 0/11 full, bracket [152,208] s full / [152,205] s slice, filed->land
  median 11170 s slice (n=9). Wave-38 (`studies/git4-fix-to-landed-wave38-1214.md`, 2026-12-14):
  1/5 evidenced (kit 1/2, study 0/3) — the most recent priced non-zero wave in this series;
  ceiling median 7524 s, bracket [141,163] s. Wave-39 (2026-12-14): 0/4. Wave-41 (2026-12-14):
  0/3, median 10904 s. Wave-31 (2026-12-14): 3/17 evidenced, 2/2 in-window recoveries by form
  change, batch median 11605.5 s, age precision 2/6 in wave-7's FIX band (9518-12872 s).
  Wave-49 is the last hub-window cohort before wave-50 (2026-12-15T00:31:16-43Z, 27 s, tier B;
  scoped >=1914) with no own-row FIX scan, so it contributes window/floor only.
- **Set L — dated leg scales (method, cited, never interpolated onto W53):** git47
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14): FIX->re-READY median 911 s
  (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4; 1134-2010 s), form changes 7/7
  PASS vs identical-form repeats 0/8 PASS at median interval 1622 s (n=5). git39
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14): FIX->READY median 1274 s
  (n=13, 308-10262 s), outside-FILES band 548 s (n=6).
- **Bands:** clock source (tier B hub window vs tier M carrier train vs tier D filing); carrier
  identity (seat-matched vs subject-matched — subject match is 0/8 for `wave53`, seat match
  8/8); delivery form (study `.md` only vs study+test/kit carrier — W53 is 8/8 study-form);
  own-row FIX evidence (marker vs none-evidenced vs unscannable); rounds evidenced (1 / 2 / >=3 /
  NIC — carrier rounds are NIC, landing form is round-1 single-commit); filing batch (one batch,
  spread 11 s); landing status (on `origin/main` first-parent vs branch-side builder commit vs
  NIC hub pairing); scoped-floor step (>=1901 wave-48 -> >=1914 wave-49/50 -> >=1951 wave-53 —
  stated snapshots, deltas unscanned). Every rate states its denominator; a band with n < 5 is a
  count or a point, never a headline.

## Results table (n + medians/rates)

### Table 1 — Wave-53 carrier rows by filing time (this file, tier M/D; hub window tier B)

| Seat · row id | Filed (D) | Carrier squash (M) | Ceiling filed->carrier | Own-row FIX marker (location-scoped) | Naming commits (--all / fp origin/main / HEAD) |
|---|---|---:|---:|---|---:|
| git21 · `t_261215010213d1f1dc` | 2026-12-15 01:02:13Z | `69d7328` 01:28:50Z | 1597 s | none | 2 (builder+train) / 1 / 1 |
| git22 · `t_261215010214971df4` | 01:02:14Z | `612dd89` 01:28:46Z | 1592 s | none | 2 / 1 / 1 |
| git23 · `t_261215010216738059` | 01:02:16Z | `9d99ba0` 01:28:51Z | 1595 s | none | 2 / 1 / 1 |
| git24 · `t_261215010217b5b165` | 01:02:17Z | `e1bb5ef` 01:28:48Z | 1591 s | none | 2 / 1 / 1 |
| git25 · `t_261215010219e94a17` | 01:02:19Z | `80d9e47` 01:28:44Z | 1585 s | none | 2 / 1 / 1 |
| git26 · `t_2612150102218ddbab` | 01:02:21Z | `c63519b` 01:28:42Z | 1581 s | none | 2 / 1 / 1 |
| git29 · `t_26121501022264f4da` | 01:02:22Z | `a9c39d3` 01:28:53Z | 1591 s | none (3 bracket lines, scoped out) | 2 / 1 / 1 |
| git30 · `t_2612150102243aa2ad` | 01:02:24Z | `0a77b76` 01:28:40Z | 1576 s | none (2 bracket lines, scoped out) | 2 / 1 / 1 |

All filings 2026-12-15; every landing touches exactly one `studies/*.md` file; carrier train span
13 s (01:28:40-53Z); tier-B hub window 01:30:59-01:31:17Z (18 s span) is a separate clock.

### Summary bands (n + medians/rates; recomputed 2026-12-15)

| Band | n | Median ceiling filed->land | Range | Evidenced recoveries (location-scoped) | Landing status |
|---|---:|---:|---|---:|---|
| Wave-53 carrier (this file, tier M/D) | 8 | **1591 s (26.5 min)** | 1576-1597 s | **0/8 = 0%** (lower bound) | 8/8 on fp `origin/main`; hub pairing NIC |
| Naive bracket scan on same carrier | 8 | — | — | 2/8 rows, 5 lines (prose quotes) | same files, definition-sensitive |
| Wave50b predecessor train (cited, 2026-12-15) | 10 | 5485 s (91.4 min) | 2202-8553 s | 0/10 (16 either-pattern lines scoped out) | 10/10 priced train |
| Wave47 cohort (cited, 2026-12-15) | 5 | 3887 s filed->commit | 1316-15427 s | 0/5 (lower bound) | bracket [143,999] s |
| Wave46b slice (cited, 2026-12-15) | 9 | 11170 s (186.2 min) | 4048-16365 s | 0/9 (0/11 full) | bracket [152,205] s slice |
| Wave-38 cohort (cited, 2026-12-14) | 5 | ceiling 7524 s | 5534-9251 s | 1/5 (kit 1/2, study 0/3) | bracket [141,163] s |
| Wave-31 cohort (cited, 2026-12-14) | 17 | 11605.5 s batch median | 1370-22689 s | 3/17 (2/16 in-window form change) | 1 censored rescue |
| Wave-53 refill, this row (tier D vs B) | 1 | filed 380 s after hub window end | point (tier D vs B) | — | this row, post-freeze commit |

Deciding numbers:

- **Zero evidenced recoveries on the priced carrier; the naive scan invents two.** Location-scoped:
  0/8 headings at line start, 0/8 own-id + marker lines, 0/8 commit messages carrying the bracket
  marker, 0/8 second first-parent naming commits. Naive: `[burst_lander round` lines in 2/8 files
  (git29 lines 29,38,81; git30 lines 46,132 — 5 lines), loose substring the same 2/8 / 5 lines,
  `## FIX answer` substring 2/8 rows / 8 lines. Every hit sits in the two files whose subject is
  FIX itself and quotes the criterion in prose; none carries its own row id. Counting rows blindly
  by any string prints a false 2/8 FIX rate (25%) on a cohort whose carrier shows no FIX leg —
  the wave50b trap (2026-12-15) repeating exactly, at smaller scale.
- **Subject grep alone would censor a priced wave.** 0/3,124 commit subjects match `wave53`,
  `wave-53`, `cycle472` or `t_2612150137` at freeze `a9c39d3`, yet the seat-matched carrier
  prices 8/8 rows (content, filings, closure all in-clone). The wave-50 git30 file (2026-12-15)
  stopped at the subject scan because its brief named no landings; this brief names 8 seats +
  window + proofs, so the greedy-censor reading is refuted by the brief's own tier-B set. The
  honest split is: carrier priced 8/8, hub pairing NIC 8/8.
- **Ceiling median 1591 s is one-batch queue age, and its nearness to the 1603 s FIX leg is a
  clock coincidence to refuse.** Filings span 11 s (01:02:13-24Z), ceilings span 21 s
  (1576-1597 s) with 0 markers in the batch; the whole spread is filing+train jitter, not rework.
  The dated FIX->LANDED leg scale is 1603 s (n=4, git47 test, 2026-12-14) — 12 s from this
  cohort's median ceiling, on a different clock (FIX event -> hub landing vs filing -> carrier
  squash with no FIX event evidenced). Quoting 1591 s as a recovery leg would price queue age as
  rework; the predecessor train makes the same point at 3.9x spread (2202-8553 s at constant 0/10).
- **Naming `--all` = 2 is builder + train, not a FIX round.** Every row id is named by exactly
  2 commits in `--all`: the builder commit on its burst branch (2026-12-15T01:15:59Z git30
  `2b56345` through 01:20:05Z git29 `3eb5d5a`) and the carrier train commit on first-parent
  `origin/main` (01:28:40-53Z). First-parent and `HEAD` counts are 1 for 8/8 rows. A recovery
  falsifier built on `--all` alone would book 8/8 phantom second rounds; on fp-main it correctly
  reads 0/8.
- **The two clocks differ by a predecessor-sized bracket, and order is not portable.** Train tip
  01:28:53Z -> tier-B window start 01:30:59Z = 126 s; train start 01:28:40Z -> window end
  01:31:17Z = 157 s; any-pair bracket [126,157] s (recomputed this run) sits inside the cited
  predecessor magnitudes ([128,184] s wave49b in git29 wave50b S7, [152,208] s wave46b,
  [143,999] s wave47 — all 2026-12-15). But train order (git30,26,25,22,24,21,23,29) is not the
  brief's seat-list order, and the brief does not state landing order, so no per-row pairing is
  assigned: the bracket is a cohort bound under the stated carrier==hub assumption, nothing more.
- **Floors and probe are tier-B snapshots; their deltas do not price rows.** Scoped ladder
  >=1901 (wave-48, 2026-12-15) -> >=1914 (wave-49/50, 2026-12-15) -> >=1951 (wave-53,
  2026-12-15): stated step +37, while the same brief quotes "8 new since 2026-12-15T01:22:23Z"
  (377 s before the train start, 516 s before the window start). Snapshots at different instants
  and filters are not subtracted into a landing count — the 29-landings difference accrued
  between snapshots is unscanned, not reconciled. Probe claimed34/todo8/blocked15 (wave-50) ->
  claimed11/todo33/blocked15 (wave-53) moves the mix sharply with the probe instant unscanned;
  blocked seats are byte-identical across the two briefs and are cited, never counted.

## Findings

F1. **Wave-53 recovery is priced from the carrier: 0/8 location-scoped, hub pairing NIC.** The
seat-matched train (tier M) prices filings, ceilings, markers and closure for 8/8 rows; the
tier-B window (tier B) bounds the cohort but pairs with no row. "Censored by subject grep" and
"paired by assumed order" are both misquotes; the split quote is carrier 8/8 priced, hub 8/8 NIC.
F2. **The marker trap scales with subject, not with FIX incidence.** Both FIX-subject files
(git29, git30) carry the naive hits (5 bracket lines, 8 `## FIX answer` substring lines); the six
non-FIX-subject files carry none. Location-scoping — heading at line start, own-id line, or
landing message — removes every hit on both trains measured (wave50b 16 either-pattern lines,
2026-12-15; wave-53 carrier 8 substring lines, this run).
F3. **When a recovery is evidenced in this series, it changes form; nothing here evidences one.**
Wave-7 4/4 and wave-31 2/2 in-window recoveries changed vehicle; wave-38's sole recovery is the
kit row (1/2, studies 0/3); git47 counts form changes 7/7 PASS vs identical repeats 0/8 PASS
(2026-12-14). Wave-53 carrier is 8/8 round-1 single-file studies with 0 evidenced legs opening —
the study-form cell extends its priced zero streak (wave-44 series 0/36 through 2026-12-14,
wave47 0/5, wave50b 0/10, wave-53 carrier 0/8, all cited).
F4. **Closure must be first-parent to mean anything at a freeze with live builder branches.**
`--all` naming is 2/row here by construction (builder commit + train commit); fp-main/HEAD are
1/row. The recovery falsifier is therefore the fp count re-checked at the quote's freeze, which
is also what makes the wave50b closure re-check (1/1/1 at HEAD `a2009ec`, 2026-12-15) comparable.
F5. **Age, probe mix and floor steps are ruled out as recovery clocks on this cohort too.**
Ceilings 1576-1597 s at 0/8 in one batch; the 1591 s median sits 12 s from the cited FIX->LANDED
leg scale 1603 s (n=4) by clock coincidence; probe and floor move between snapshots whose
instants are unscanned. An age screen would spend phantom triage on this batch and miss the
form-change ground that actually evidences a recovery.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Price a hub-named recovery wave from its seat-matched carrier: location-scoped own-row markers + first-parent naming closure re-checked at the freeze, carrier and hub clocks quoted separately, carrier->hub only as an any-pair cohort bracket — never censored by subject grep alone, never paired per row by assumed order.** Deciding numbers: W53 subject grep 0/3,124 vs seat match 8/8; location-scoped 0/8 vs naive 2/8 rows (5 lines, all prose in git29/git30); fp naming 1/row vs `--all` 2/row (builder+train); bracket [126,157] s cohort-only. Falsifiable next wave: a row priced FIX-evidenced from a prose quote, or a second fp naming commit booked without a marker, refutes it. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Quote both clocks and both scan definitions whenever a wave is named by a hub window: tier-B window span, tier-M carrier span, the gap between their nearest edges, and naive vs location-scoped counts side by side.** Deciding numbers: window 18 s vs carrier 13 s, nearest-edge gap 126 s; naive 2/8 vs scoped 0/8 on the same eight files; ceiling median 1591 s (filed->carrier) vs leg scale 1603 s (FIX->hub, n=4) — the 12 s nearness is the trap a single-clock quote falls into. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **On a FIX ground, spend the round-2 form change immediately; an identical-form resubmit is priced as a repeat, not a recovery.** Deciding numbers: wave-7 4/4, wave-31 2/2 in-window and wave-38's sole kit recovery changed form; git47 form changes 7/7 PASS vs identical repeats 0/8 PASS at median interval 1622 s (n=5); dated legs FIX->LANDED 1603 s (n=4), FIX->re-READY 911 s (n=4), FIX->READY 1274 s (n=13) stay cited per cohort, never assigned to carrier rows with no FIX event. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **State the slice, both denominators and the freeze HEAD with every recovery quote (seats named vs rows priced vs rows hub-paired).** Deciding numbers: W53 quotes three different denominators on one cohort — 8 tier-B seats, 8 carrier rows priced, 0 hub-paired rows — and the wave50b predecessor adds git4/git6 (10 seats) that W53's list drops; a naked "0/8 FIX" without the scoped/lower-bound qualifier misprices all three. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 (REJECTED) | **Read wave-53 by subject grep ("0 wave53 subjects, therefore unscanned/zero") or by the naive marker count ("2/8 FIX"), or screen it by ceiling/probe/floor.** Deciding numbers against: subject grep 0/3,124 coexists with an 8/8 seat-matched carrier priced this run; naive bracket hits are 5 prose lines in the 2 FIX-subject files with 0 own-id lines and 0 headings; ceilings span 21 s at constant zero markers; floor step +37 vs "8 new" snapshot delta is unscanned between instants (2026-12-15). | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1.** It is the only rule decidable today from wave-53's own records: the carrier
prices content and closure for 8/8 rows, the brief prices the cohort bound, and neither record
pairs a carrier clock to a hub clock per row. Rule 2 keeps the two-clock/two-scan quote honest;
rule 3 chooses the recovery form once a FIX is evidenced; rule 4 keeps denominators attached;
rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of` drops the event
  `at` (re-read 2026-12-15) and no board export is committed in this clone; the claim POST stamps
  nothing (`burst/supervisor.py:93-94`). Middle legs (READY-r1 -> FIX -> re-READY-r2 -> hub
  LANDED) are NIC 8/8 — stated, never zero, never interpolated from cited brackets
  ([152,208] s wave46b full; [143,999] s wave47; [126,157] s this cohort any-pair).
- **Carrier==hub identity is DECIDED for classification, assumed only for the bracket.** The
  seat-matched train subjects are cycle469/wave50 studies (tier M) whose seats the wave-53 brief
  names as emptied by landings at 2026-12-15T01:30:59-01:31:17Z (tier B); whether the hub window
  records these exact train commits at a 126-157 s lag or a distinct re-land not in this clone
  (0 `wave53`/`cycle472` subjects in 3,124 `--all` commits at freeze `a9c39d3`) cannot be settled
  in-clone. The 0/8 location-scoped verdict is a property of the delivered carrier content and
  survives either reading; the [126,157] s bracket does not, and is quoted under the assumption.
- **"0/8 FIX" is an in-clone lower bound.** A hub-side FIX that changed no visible form would
  leave no landed marker and no second fp naming commit; hub notes are NIC, so that censoring
  cannot be excluded — the same caveat carried by every predecessor in the series.
- **Scoped-floor and probe deltas are unscanned.** >=1914 -> >=1951 is a +37 stated-floor step
  between snapshots at different instants/filters, against the brief's own "8 new since
  2026-12-15T01:22:23Z"; the difference accrued between snapshots (and any floor lag vs true hub
  landings) is not reconciled here. Probe claimed11/todo33/blocked15 has no stated instant.
- **Slice definition, stated.** W53 = the tier-B zero-open seats at the cycle472 probe (8 seats),
  priced via their carrier rows. The predecessor wave50b train carried two more seats (git4,
  git6) absent from this brief's list; they contribute no wave-53 cell.
- **Small n, one batch, one day.** n=8, all study-form, filings within 11 s on 2026-12-15:
  0/8 is a count on one landing pass, not a fleet FIX rate; no pooled recovery rate is quoted
  across cohorts, and cross-wave form splits are form-discipline readings, not causal estimates.
- **Sibling overlap, bounded.** Git29 wave53 owns this cohort's FIX->READY->LANDED legs (in
  flight, no wave53 file in-clone at freeze); git33 wave46b owns the [152,208] s bracket method,
  git4 wave47 the scannable-clean shell, git29 wave50b the priced predecessor train, git30 wave50
  the subject-grep censoring — cited where they touch this question, not duplicated. The
  blocked-15/14-seat HELP originals (tier B) are cited, never edited, never counted as wave-53
  landings. Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill8 cycle472, allocation git30 fix-landed-recovery-wave53): 8 rows landed git 2026-12-15T01:30:59-01:31:17Z on seats git21,22,23,24,25,26,29,30, proofs PASS; probe claimed11/todo33/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open the 8 seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1951, 8 new since 2026-12-15T01:22:23Z | 2026-12-15 | tool (row brief) | Row set, hub window, probe mix, blocked set, scoped count |
| S2 | `git log` recomputed this run at freeze HEAD `a9c39d3` (= `origin/main`, committer 2026-12-15T01:28:53Z): 3,124 `--all` commits, 0 subjects matching `wave53`/`wave-53`/`cycle472`/`t_2612150137`; carrier train `HEAD~8..HEAD` 01:28:40-53Z (0a77b76, c63519b, 80d9e47, 612dd89, e1bb5ef, 69d7328, 9d99ba0, a9c39d3), one studies file each, author==committer 8/8, ceilings 1576-1597 s median 1591 s (n=8); builder commits 2026-12-15T01:15:59Z-01:20:05Z on burst branches; own row filed 2026-12-15T01:37:37Z (tier D), 380 s after window end (stdlib `datetime`/`statistics`) | 2026-12-15 | tool (git measurement) | Carrier identification, ceilings, naming closure, clock split |
| S3 | Marker scan recomputed this run (three definitions + headings + own-id lines + commit messages, at each carrier commit): bracket lines git29 3 (lines 29,38,81) + git30 2 (lines 46,132) = 5 in 2/8 files; loose substring same 2/8 / 5 lines; `## FIX answer` substring 2/8 rows / 8 lines; headings at line start 0/8; own-id + marker lines 0/8; commit-message bracket marker 0/8 | 2026-12-15 | tool (git measurement) | Scan-definition trap, location-scoped 0/8 verdict |
| S4 | `studies/git29-fix-to-landed-wave50b-1214.md` (2026-12-15): predecessor train 0/10 location-scoped own-row FIX, ceiling median 5485 s (2202-8553 s, n=10), 16 either-pattern prose lines in 3/10 files scoped out, naming 1/1/1 at its freeze, bracket scales [143,999] s / [128,184] s cited | 2026-12-15 | method | Seat-match method, prose-hit exclusion, predecessor cohort |
| S5 | `studies/git30-fix-landed-recovery-wave50-1214.md` (2026-12-15): subject-grep censoring at freeze `a2009ec` (0/3,101 subjects, 0 priced), scoped >=1914 unchanged, probe claimed34/todo8/blocked15, predecessor series through wave47 | 2026-12-15 | method | Censoring trap inverted here, floor/probe ladder inputs |
| S6 | `studies/git33-fix-landed-recovery-wave46b-1214.md` (2026-12-15): 0/9 slice / 0/11 full own-row FIX, commit->LANDED bracket [152,208] s full / [152,205] s slice, filed->land medians 11170 s slice (n=9) / 5837 s full (n=11) | 2026-12-15 | method | Bracket method and scale |
| S7 | `studies/git4-fix-to-landed-wave47-1214.md` (2026-12-15): 0/5 own-row FIX evidenced (lower bound), median filed->commit 3887 s (1316-15427 s, n=5), commit->hub bracket [143,999] s | 2026-12-15 | method | Scannable-clean shell, bracket range |
| S8 | `studies/git13-blocked-seat-recovery-wave49-1214.md` + `studies/git11-claimed-to-land-cycle-time-wave49-1214.md` (2026-12-15): wave-49 hub 2026-12-15T00:31:16-43Z (27 s, 13 rows, proofs PASS), scoped >=1914 (13 new since 2026-12-15T00:27:29Z), probe claimed15/todo24/blocked15 | 2026-12-15 | tool (peer studies) | Floor ladder input, last pre-wave50 hub window |
| S9 | `studies/git34-help-escape-resolution-rate-wave48-1214.md` (2026-12-15): wave-48 probe-only, scoped >=1901, no landing set named | 2026-12-15 | tool (peer study) | Floor ladder base |
| S10 | `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14): 1/5 evidenced (kit 1/2, study 0/3), ceiling median 7524 s (5534-9251 s, n=5), bracket [141,163] s | 2026-12-14 | method | Most recent priced non-zero wave, form split |
| S11 | `studies/git30-fix-landed-recovery-wave31-1214.md` (2026-12-14): 3/17 evidenced (2/16 in-window round 2 by form change; 1 censored rescue), batch median 11605.5 s, age precision 2/6 in wave-7 band (9518-12872 s) | 2026-12-14 | method | Censor/ancestry rule, age falsifier |
| S12 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY median 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4); form changes 7/7 PASS vs identical repeats 0/8 PASS (median interval 1622 s, n=5) | 2026-12-14 | method | Form-change split, dated leg scales (cited, not pooled) |
| S13 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated leg scale (cited, not pooled) |
| S14 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read this run 2026-12-15); `:93-94` claim POST stamps nothing; `tools/` holds only `study_freshness_check.py` (re-verified 2026-12-15) | 2026-12-15 | tool | NIC boundary for every per-row hub second; FIRST-GO substitute check |
| S15 | Row-id decode method (first 12 digits as YYMMDDHHMMSS UTC), per `tests/test_fill23_claim_to_land_1210.py` (validated 2026-12-10) | 2026-12-10 | method | Tier-D filed instants |

Dated tally: S1-S15 = 15 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool
threshold at reference date 2026-12-15. Medians, the 13 s / 18 s train and window spans, the
126 s / 157 s any-pair bracket edges, 380 s / 524 s refill lags and floor arithmetic are ordinary
stdlib `datetime`/`statistics` computations on the stated rows (proven math, flagged, not counted).

## FILES

studies/git30-fix-landed-recovery-wave53-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git30-fix-landed-recovery-wave53-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave53-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave53-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing
harness `opencode.json` edit (present before this row's first edit) is restored before commit
and never staged.

CHECK output (filled from this run, checker sub-agent):

- `test -f studies/git30-fix-landed-recovery-wave53-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave53-1214.md` → `90` at checker time (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave53-1214.md --today 2026-12-15` → exit 0: `dated=39 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed, 4 warnings in 158.74s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` at checker time → ` M opencode.json` (pre-existing harness edit) plus `?? studies/git30-fix-landed-recovery-wave53-1214.md` only; the harness edit is restored before commit and never staged.
