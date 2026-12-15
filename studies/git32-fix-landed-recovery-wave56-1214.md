# git32 fix-landed-recovery-wave56 1214: FIX->LANDED recovery on wave-56 — 23/23 seat-matched carrier rows priced in-clone, 0/23 location-scoped own-row FIX markers (naive scan 4/23 prose hits, all in FIX-subject files), ceiling median 3762 s across six filing batches, hub pairing NIC, builder form NIC

Study date: 2026-12-15

Slug: `git32-fix-landed-recovery-wave56-1214` · Seat: git32 · This row: `t_261215022801771c45`
(SL-GOAL fill24 cycle477; filed 2026-12-15T02:28:01Z by row-id decode, tier D) · Scope: of the
wave-56 cohort at the cycle477 probe (tier B, this brief, 2026-12-15: 23 rows landed git at
`2026-12-15T02:17:27-02:18:24Z` on seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,
46,47,49,50, proofs PASS, plus git1 routing-out; probe claimed27/todo0/blocked15; doubles
git2,3,10,14,16,21,24,27; zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,
49,50; blocked15 rows / 14 seats HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42, cite
do not edit; scoped landed >=1983, 23 new since 2026-12-15T02:17:25Z), which landings came back
from a FIX, what the recovery path cost, how much of the FIX->LANDED leg is measurable in-clone,
and which single rule a lead should apply at the next wave so a multi-batch recovery wave is
priced by the right clock and its prose marker quotes are not booked as recoveries.

Unlike a subject-named wave, this brief's wave-56 hub window (tier B, 2026-12-15T02:17:27-
02:18:24Z) starts 116 s after this clone's wave-56 carrier train tip (tier M), and 0 commit
subjects match `wave56`/`cycle477`. The cohort is therefore priced by **seat+subject carrier
match** (the wave53/wave55 method), with the two clocks never paired per row: DECIDED below.
The wave-56 carrier is not one filing batch: its 23 rows were filed across six batches between
2026-12-14T23:12:36Z and 2026-12-15T01:22:22Z (tier D), so its ceiling spread is batch queue
age at pricing time, not rework (Method, Bands).

Gap-only vs siblings (cite landed rows, do not duplicate): git4 wave56 (`fix-to-landed-wave56`),
git46 wave56b and git50 wave56c (same cycle477 fill, in flight at this freeze, no wave56 file
in this clone) own the FIX->READY->LANDED path legs for this cohort; git5/6/7/11 wave56 own the
claimed->land cycle times per filing cohort; git1/git8 wave56 own the double-landing rework
paths. This file owns only the recovery classification (own-row markers, naming closure, form
reachability) and the carrier-vs-hub clock boundary. Landed predecessors that own the shared
legs: git30 wave55 + git29 wave55 (`studies/git30-fix-landed-recovery-wave55-1214.md` and
`studies/git29-fix-to-landed-wave55-1214.md`, both 2026-12-15) for the predecessor cohort and
its naming split, git30 wave53 (`studies/git30-fix-landed-recovery-wave53-1214.md`, 2026-12-15)
for the seat-matched train method, git32 wave52 (`studies/git32-fix-landed-recovery-wave52-1214.md`,
2026-12-15, itself a carrier row priced here) for this seat's predecessor, git29 wave50b
(`studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15) for the priced predecessor train
and prose-hit exclusion, git33 wave46b (`studies/git33-fix-landed-recovery-wave46b-1214.md`,
2026-12-15) for the commit->hub bracket.

FILES: studies/git32-fix-landed-recovery-wave56-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first action, measured 2026-12-15); it is left untouched by the
analysis and restored before commit, never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git32-fix-landed-recovery-wave56-1214.md` answering the
  fill24 cycle477 git32 allocation: FIX->LANDED recovery wave-56. Done-when: question; method
  (row sets + time fields + bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact slug is fixed by this seat's
  predecessors (wave52 priced carrier 2026-12-15, wave50 censored form 2026-12-15) and the
  priced seat-matched method of git30 wave53/wave55 (2026-12-15): count a landing as a FIX
  recovery only on its own row's round-N marker (`## FIX answer` heading at line start, or
  `[burst_lander round N]` in the landing commit message / own-row evidence location), never on
  the word "fix" or on prose marker quotes; require first-parent naming closure checked by both
  message grep and file-touch; quote commit->hub only as a cohort bound, never paired per row.
  New at this wave: check whether builder commits are reachable at all before claiming any
  form-identity result (they are not here — see DATA).
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `59f18ce`
  (= `origin/main` = local `main`; committer 2026-12-14T21:39:30-05:00 =
  2026-12-15T02:39:30Z, tier M) with stdlib `datetime`/`statistics` and git reads (`%cI`
  normalised to UTC, `log --all`): 3,170 `--all` commit subjects; **0 subjects** matching
  `wave56`, `wave-56`, `cycle477` or `t_2612150228`. The seat-matched carrier train is the
  contiguous first-parent segment `9d9d063..ce798d3` (parent of `9d9d063` is `871754b`, the
  wave55-train tip): `9d9d063` git10 SL-A (non-study, 02:14:38Z, unscanned here), then 24 study
  commits `9a85163` git1 (routing-out, 02:14:40Z) through `ce798d3` git9 (02:15:31Z); the 23
  priced rows span 2026-12-15T02:14:42Z-02:15:31Z (49 s, tier M), seats matching the tier-B
  wave-56 list 23/23, each landing exactly one `studies/*.md` file, author==committer 23/23;
  their subjects say `wave44`/`wave48`/`wave48b`/`wave49b`/`wave50`/`wave50`/`wave51*`/`wave52*`
  under fill tags cycle460/466/467/469/470/471 (tier M) — wave-56 is the hub pass label
  (tier B), the cycle tags are the carrier filing batches, and the two are never merged into
  one clock. Ceilings filed (D) -> carrier squash (M): median **3762 s**, range 3154-10947 s,
  spread 7793 s (n=23; filings 2026-12-14T23:12:36Z-2026-12-15T01:22:22Z across six batches:
  fill25-cycle470 n=14 median 3758.5 s range 3719-3804 s; fill6-cycle471 n=3 median 3174 s;
  fill10-cycle469 n=2 median 4363 s; fill6-cycle466 n=2 median 6452 s; fill13-cycle467 n=1
  in-cohort (git8, 5849 s) plus git1 routing (5845 s, priced separately); fill9-cycle460 n=1
  git2 10947 s). Naming per row id: first-parent `origin/main` 1, `HEAD` 1, message-grep
  `--all` 1, file-touch `--all` 1, file-touch first-parent 1 — **1/1/1/1/1 for 23/23** rows
  (no message-grep split this wave, unlike wave55). No builder commit is reachable by
  file-touch `--all` beyond the carrier for any row (0 builders in 23 rows; 0 remote
  `origin/burst/t_26121501*` refs in this clone at freeze), so builder==carrier form identity
  is NIC 23/23, never claimed. Marker scan of each landed file + commit message (three
  definitions + heading + own-id scope): bracket lines 4/23 rows (12 lines: git4 lines 29,38,79;
  git32 lines 52,161,165,241; git46 lines 29,38,96; git50 lines 38,99 — all prose criterion
  quotes in the four FIX-subject files), loose substring 4/23 rows (13 lines), `## FIX answer`
  substring 4/23 rows (26 lines), heading at line start 0/23, own-id + marker lines 0/23,
  commit-message bracket marker 0/23 — location-scoped own-row FIX evidence **0/23**. Tier-B
  hub window 2026-12-15T02:17:27-02:18:24Z (57 s span, tier B) sits 116 s after the carrier tip
  and 165-222 s after the carrier start; any-pair carrier->hub bracket [116,222] s under the
  carrier==hub identity assumption (Limits). My own row `t_261215022801771c45` decodes filed
  2026-12-15T02:28:01Z (tier D) — 634 s after the hub window start and 750 s after the carrier
  tip — i.e. this row is a post-wave-56 refill (5 local burst refs `t_2612150228*` at this
  freeze), not a wave-56 landing. Per-row hub READY/FIX/LANDED seconds remain NIC
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15).
- **PLAN:** (1) fix the wave-56 row set twice, stated separately — tier-B hub set (23 named
  seats + git1 routing-out, window, proofs) and tier-M carrier set (seat+subject-matched train
  at freeze) — and DECIDE the pricing rule that keeps the clocks unpooled; (2) decode filings,
  compute ceilings overall and by filing batch; (3) own-row FIX-marker scan (three definitions
  + location scope) and naming counts (message grep, file-touch, first-parent), checking
  builder reachability before any form claim; (4) place wave-56 on the scoped-floor ladder
  (>=1951 -> >=1960 -> >=1983) and probe ladder without reconciling snapshot deltas inventively;
  (5) price against the measured predecessor series (wave55 carrier, wave53 carrier, wave52
  this-seat predecessor, wave50b priced train, wave38 last priced non-zero) and dated leg
  scales without pooling tiers or cohorts into a fleet rate; (6) score the ranked recipe;
  (7) state limits/unscanned scope; (8) checker sub-agent runs the brief CHECK, freshness and
  the full suite; (9) restore `opencode.json` and commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope stated (hub pairing NIC, builder
  form NIC, no invented leg); freshness exit 0 at reference 2026-12-15; only this file in the
  committed diff; full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`, re-verified
2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed. No production
code is added by this row (one study file), so there is no new function to test-first; the brief
CHECK + freshness tool + full suite are the tests.

## Question

For wave-56 at the cycle477 probe on 2026-12-15 (tier B: 23 rows landed git with hub window
2026-12-15T02:17:27-02:18:24Z on seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,
46,47,49,50 plus git1 routing-out, proofs PASS; probe claimed27/todo0/blocked15; scoped landed
>=1983), which landings came back from a FIX, what did the recovery path cost, how much of the
FIX->LANDED leg is measurable in-clone while per-row hub seconds are not, and which single rule
should a lead apply at the next wave so a multi-batch recovery wave named only by a hub window
is priced from its carrier without pairing clocks that were never paired, and without booking
prose quotes in FIX-subject files as recoveries?

One-line answer: **wave-56 is priced from its seat-matched carrier, not censored and not
hub-paired: the 23-commit train at 2026-12-15T02:14:42-02:15:31Z (tier M, subjects wave44 to
wave52 under six fill tags) matches the tier-B seats 23/23, every row lands one studies file
once with naming 1/1/1/1/1 (message grep, file-touch, first-parent), and the location-scoped
own-row scan evidences 0/23 FIX recoveries (naive bracket scan reads 4/23 rows / 12 lines, all
prose criterion quotes in the four FIX-subject files git4/git32/git46/git50; the other 19 rows
carry zero hits under every definition); ceilings filed->carrier are 3154-10947 s, median
3762 s (n=23) — but the spread is filing-batch queue age (the largest batch, fill25-cycle470
n=14, spans only 85 s), not rework. The tier-B window (2026-12-15T02:17:27-02:18:24Z) starts
116 s after the train tip, so per-row carrier->hub pairing is NIC and only an any-pair
carrier->hub bracket of [116,222] s is quotable, under the stated identity assumption; middle
legs READY->FIX->re-READY stay NIC 23/23, and builder form identity is NIC 23/23 (no builder
commit reachable at this freeze). DECIDED: price wave-56 recovery from the seat-matched carrier
(location-scoped markers + first-parent naming closure), quote ceilings by filing batch and
the hub window as cohort bounds only, treat git1 as a separate routing-out cell (n=1, 5845 s,
0 markers, never pooled), and never pair a carrier clock to a hub clock per row (ranked
rules 1-2).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, Mq = quoted inside landed content, NIC = not in clone):

- **Freeze (tier M):** HEAD `59f18ce` (= `origin/main` = local `main`; committer
  2026-12-14T21:39:30-05:00 = 2026-12-15T02:39:30Z); commit `59f18ce` itself is a Feed commit
  after the wave-56 train and is not a carrier row. Committer offsets are -05:00 in the train
  commits; all git times below are converted to UTC. Commit times are never relabelled as
  hub times. The freeze also contains a later, unscanned train (02:29:14-02:31:25Z, seats
  git3,37,44,31,18,38,36,48,17,41,33,12,15,16,14,22,21,28,29,26,23,30,25 et al., tier M) which
  is **not** wave-56 and is excluded from every count here (Limits).
- **Set W56-B — wave-56 hub set (tier B only, n=23 seats + 1 routing-out, 2026-12-15).** The
  brief names 23 rows landed git at `2026-12-15T02:17:27-02:18:24Z` (57 s span, tier B) on seats
  git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 with proofs PASS, plus git1
  routing-out; probe claimed27/todo0/blocked15; doubles git2,3,10,14,16,21,24,27; zero-open
  git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; blocked15 rows / 14 seats
  (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) HELP originals cited, never edited, never counted
  as wave-56 landings; scoped landed >=1983 with 23 new since 2026-12-15T02:17:25Z. No per-row
  hub LANDED seconds are given; the seat list order is not stated to be landing order.
- **Set W56-M — wave-56 carrier set (tier M, n=23 rows, priced DECIDED).** The contiguous
  first-parent train segment `9d9d063..ce798d3` at freeze `59f18ce`: `9a85163` git1 (call it
  routing cell R1, excluded from n=23 — see below), `4010aa8` git46, `29421a9` git8, `05c4634`
  git32, `460d516` git6, `7dba075` git7, `dc3de47` git5, `e0aa315` git4, `326e4d6` git43,
  `a2c8a63` git47, `bd9a647` git2, `7f1d69f` git20, `4abf70c` git40, `68a254f` git35, `1a15c1c`
  git49, `6cbb055` git13, `9f69969` git42, `0a17080` git45, `5859d38` git11, `10a7d3c` git34,
  `df59957` git50, `8a14fd3` git19, `6b65fd6` git39, `ce798d3` git9 (23 priced rows
  2026-12-15T02:14:42Z-02:15:31Z, 49 s span), subjects `SL-GOAL study git<seat> ... [fillN-cycleNNN]`
  naming row ids filed 2026-12-14T23:12:36Z-2026-12-15T01:22:22Z, each landing exactly one
  `studies/*.md` file, all 23 ancestors of HEAD/`origin/main`, author==committer 23/23,
  first-parent naming count 1 per row id by every method. Identification: seats match the
  tier-B zero-open list 23/23 (git1 aside) and the train is a contiguous first-parent segment
  whose 23 study commits are exactly those seats; its subjects say wave44-wave52 under six
  fill tags because the carrier rows are the cycle460/466/467/469/470/471 studies whose seats
  the wave-56 brief names as emptied — the wave number is the hub pass label (tier B), the
  cycle/fill tags are the row filing batches (tier M), and the two are never merged into one
  clock. **DECIDED:** recovery classification is priced from this carrier (content + closure
  are in-clone facts); the hub window is quoted as a cohort bound only, and carrier==hub
  identity is assumed only for the [116,222] s any-pair bracket, stated as such. Time fields
  `t(filed)` (D), `t(squash=carrier)` (M) are computable 23/23; `t(claimed)`, `t(FIX)`,
  `t(re-READY)`, `t(hub LANDED)` are NIC per row (`burst/supervisor.py:102-106` `notes_of`
  drops the event `at`, re-read 2026-12-15; claim POST stamps nothing,
  `burst/supervisor.py:93-94`). This row itself, `t_261215022801771c45` filed
  2026-12-15T02:28:01Z (tier D), 634 s after the hub window start, is a cycle477 refill of the
  emptied git32 seat and is not a wave-56 landing.
- **Routing cell R1 — git1 (tier B label, tier M commit, n=1, never pooled).** The brief
  labels git1 routing-out (zero-open, not among the 23 landed). In-clone, git1's carrier
  `9a85163` (row `t_261215003715cd81f6`, filed 2026-12-15T00:37:15Z tier D, squash
  2026-12-15T02:14:40Z tier M, ceiling 5845 s) sits contiguously in the same train and carries
  0 marker hits under every definition with naming 1/1/1/1/1. It is reported as its own
  single-row cell throughout; pooling it into n=24 would mix a routing-out label with a
  landing label on the brief's own tier-B terms, and its ceiling (fill13-cycle467, same batch
  as git8's 5849 s) happens to sit mid-spread, so nothing turns on excluding it numerically —
  the exclusion is classification hygiene, stated so a reader can re-pool if the hub record
  later relabels it.
- **Own-row FIX scan (tier M, three definitions + location scope):** for each landed file at its
  carrier commit, count (a) lines containing `[burst_lander round`, (b) lines containing the
  loose substring `burst_lander round`, (c) lines containing `## FIX answer`, (d) lines starting
  with the heading `## FIX answer`, and (e) lines carrying the row's own id together with a
  marker; plus each commit message for the bracket marker. A row counts as FIX-evidenced only if
  its landing commit message quotes `[burst_lander round N]`, or its landed diff carries its own
  round marker / FIX-answer heading for its own row — prose citations of the criterion and
  generic method quotes do not count (the wave50b/wave53/wave55 lesson, 2026-12-15).
  Falsifier: a second **first-parent** naming commit for the row id (message grep or
  file-touch); a builder-branch commit naming/touching the row is original delivery, not a
  recovery round, and is counted separately — builder reachability is checked first this wave
  (0 reachable builders, DATA), so no builder-vs-carrier form claim is made. Form identity
  (builder file vs carrier file, byte diff) is therefore NIC 23/23 at this freeze.
- **Set C — measured predecessor recovery cohorts (cited, tier M/Mq, never pooled into a fleet
  rate):** wave55 predecessor carrier (`studies/git30-fix-landed-recovery-wave55-1214.md`,
  2026-12-15): 0/8 location-scoped own-row FIX on seats git21,22,23,24,25,26,29,30, ceiling median
  1283 s (1270-1286 s, n=8, one filing batch), naive bracket 2/8 rows / 6 lines all prose in the
  two FIX-subject files, bracket-style lag [109,124] s to its hub start; its git29 sibling
  (`studies/git29-fix-to-landed-wave55-1214.md`, 2026-12-15) adds that `--all` message-grep
  naming split 2/row on 6/8 but 1/row on git23/git24 by builder-subject format. Wave53
  predecessor carrier (`studies/git30-fix-landed-recovery-wave53-1214.md`, 2026-12-15): 0/8
  location-scoped, ceiling median 1591 s (1576-1597 s, n=8), bracket [126,157] s. Wave52
  this-seat predecessor (`studies/git32-fix-landed-recovery-wave52-1214.md`, 2026-12-15): 0/6
  location-scoped, ceiling median 7275 s (range 2793-8399 s, n=6), naive 2/6 rows all prose —
  and git32's wave52 file is itself carrier row `05c4634` in W56-M, so the trap's source file
  is inside this wave's own carrier. Wave50b predecessor train
  (`studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15): 0/10 location-scoped, ceiling
  median 5485 s (2202-8553 s, n=10), 16 either-pattern prose lines in 3/10 files scoped out.
  Wave-50 git30 subject-grep read (`studies/git30-fix-landed-recovery-wave50-1214.md`,
  2026-12-15): 0 priced at its freeze — the censoring trap this wave inverts by seat matching.
  Wave-38 (`studies/git4-fix-to-landed-wave38-1214.md`, 2026-12-14): 1/5 evidenced (kit 1/2,
  study 0/3) — the most recent priced non-zero wave in this series; ceiling median 7524 s.
  Wave54 (`studies/git28-seat-claim-age-distribution-wave54-1214.md`, 2026-12-15): n=0 landed
  cohort with one routing-out empty (git28) at scoped >=1952 — the routing-cell precedent R1
  follows.
- **Set L — dated leg scales (method, cited, never interpolated onto W56):** git47
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14): FIX->re-READY median 911 s
  (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4; 1134-2010 s), form changes 7/7
  PASS vs identical-form repeats 0/8 PASS at median interval 1622 s (n=5). git39
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14): FIX->READY median 1274 s
  (n=13, 308-10262 s), outside-FILES band 548 s (n=6).
- **Bands:** clock source (tier B hub window vs tier M carrier train vs tier D filing);
  carrier identity (seat-matched vs subject-matched — subject match is 0/23 for `wave56`, seat
  match 23/23); filing batch (six batches, fill25-cycle470 dominant at 14/23 — ceilings are
  quoted overall **and** by batch, never pooled into a leg); delivery form (study `.md` only
  vs study+test/kit carrier — W56 is 23/23 study-form by file-touch); own-row FIX evidence
  (marker vs none-evidenced vs unscannable); builder reachability (reachable 0/23 this wave —
  form identity NIC, vs reachable 8/8 at the wave55 freeze, cited); landing status (on
  `origin/main` first-parent vs NIC hub pairing); scoped-floor step (>=1951 wave53 -> >=1960
  wave55 -> >=1983 wave56 — stated snapshots, deltas unscanned). Every rate states its
  denominator; a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Table 1 — Wave-56 carrier rows by filing time (this file, tier M/D; hub window tier B)

| Seat · row id | Filed (D) | Carrier squash (M) | Ceiling filed->carrier | Own-row FIX marker (location-scoped) | Naming msg-grep --all / fp origin/main / HEAD (file-touch --all / fp) |
|---|---|---:|---:|---|---:|
| git2 · `t_2612142312368eee68` | 2026-12-14 23:12:36Z | `bd9a647` 02:15:03Z | 10947 s | none | 1 / 1 / 1 (1 / 1) |
| git5 · `t_261215002720fc87e8` | 2026-12-15 00:27:20Z | `dc3de47` 02:14:54Z | 6454 s | none | 1 / 1 / 1 (1 / 1) |
| git7 · `t_2612150027224ba0fa` | 00:27:22Z | `7dba075` 02:14:52Z | 6450 s | none | 1 / 1 / 1 (1 / 1) |
| git8 · `t_261215003716fb0e08` | 00:37:16Z | `29421a9` 02:14:45Z | 5849 s | none | 1 / 1 / 1 (1 / 1) |
| git4 · `t_2612150102099822e6` | 01:02:09Z | `e0aa315` 02:14:56Z | 4367 s | none (3 bracket lines, scoped out) | 1 / 1 / 1 (1 / 1) |
| git6 · `t_261215010211fb2730` | 01:02:11Z | `460d516` 02:14:50Z | 4359 s | none | 1 / 1 / 1 (1 / 1) |
| git9 · `t_26121501120705b2d7` | 01:12:07Z | `ce798d3` 02:15:31Z | 3804 s | none | 1 / 1 / 1 (1 / 1) |
| git11 · `t_2612150112091e0a09` | 01:12:09Z | `5859d38` 02:15:19Z | 3790 s | none | 1 / 1 / 1 (1 / 1) |
| git13 · `t_2612150112124574de` | 01:12:12Z | `6cbb055` 02:15:13Z | 3781 s | none | 1 / 1 / 1 (1 / 1) |
| git19 · `t_261215011221c28558` | 01:12:21Z | `8a14fd3` 02:15:26Z | 3785 s | none | 1 / 1 / 1 (1 / 1) |
| git20 · `t_26121501122331a64e` | 01:12:23Z | `7f1d69f` 02:15:05Z | 3762 s | none | 1 / 1 / 1 (1 / 1) |
| git34 · `t_261215011229ac76a0` | 01:12:29Z | `10a7d3c` 02:15:23Z | 3774 s | none | 1 / 1 / 1 (1 / 1) |
| git40 · `t_261215011231f6c1c9` | 01:12:31Z | `4abf70c` 02:15:07Z | 3756 s | none | 1 / 1 / 1 (1 / 1) |
| git42 · `t_261215011235a2ea5b` | 01:12:35Z | `9f69969` 02:15:15Z | 3760 s | none | 1 / 1 / 1 (1 / 1) |
| git43 · `t_2612150112367097f5` | 01:12:36Z | `326e4d6` 02:14:59Z | 3743 s | none | 1 / 1 / 1 (1 / 1) |
| git45 · `t_261215011240ac4eee` | 01:12:40Z | `0a17080` 02:15:17Z | 3757 s | none | 1 / 1 / 1 (1 / 1) |
| git46 · `t_2612150112439dd9c1` | 01:12:43Z | `4010aa8` 02:14:42Z | 3719 s | none (3 bracket lines, scoped out) | 1 / 1 / 1 (1 / 1) |
| git47 · `t_26121501124449e1f2` | 01:12:44Z | `a2c8a63` 02:15:02Z | 3738 s | none | 1 / 1 / 1 (1 / 1) |
| git49 · `t_261215011247bde635` | 01:12:47Z | `1a15c1c` 02:15:11Z | 3744 s | none | 1 / 1 / 1 (1 / 1) |
| git50 · `t_2612150112499fecbc` | 01:12:49Z | `df59957` 02:15:25Z | 3756 s | none (2 bracket lines, scoped out) | 1 / 1 / 1 (1 / 1) |
| git32 · `t_2612150122149719c5` | 01:22:14Z | `05c4634` 02:14:48Z | 3154 s | none (4 bracket lines, scoped out) | 1 / 1 / 1 (1 / 1) |
| git35 · `t_261215012215674ce8` | 01:22:15Z | `68a254f` 02:15:09Z | 3174 s | none | 1 / 1 / 1 (1 / 1) |
| git39 · `t_261215012222f2b77f` | 01:22:22Z | `6b65fd6` 02:15:28Z | 3186 s | none | 1 / 1 / 1 (1 / 1) |

Routing cell R1 (excluded from n=23): git1 · `t_261215003715cd81f6`, filed 2026-12-15 00:37:15Z,
carrier `9a85163` 02:14:40Z, ceiling 5845 s, no FIX marker under any definition, naming
1 / 1 / 1 (1 / 1).

All filings 2026-12-14/15; every landing touches exactly one `studies/*.md` file; carrier train
span 49 s (02:14:42-02:15:31Z); tier-B hub window 02:17:27-02:18:24Z is a separate clock.

### Summary bands (n + medians/rates; recomputed 2026-12-15)

| Band | n | Median ceiling filed->land | Range | Evidenced recoveries (location-scoped) | Landing status |
|---|---:|---:|---|---:|---|
| Wave-56 carrier (this file, tier M/D) | 23 | **3762 s (62.7 min)** | 3154-10947 s | **0/23 = 0%** (lower bound) | 23/23 on fp `origin/main`; hub pairing NIC |
| └ fill25-cycle470 batch | 14 | 3758.5 s | 3719-3804 s (85 s spread) | 0/14 | same train |
| └ fill6-cycle471 batch | 3 | 3174 s | 3154-3186 s | 0/3 | same train |
| └ fill10-cycle469 batch | 2 | 4363 s | 4359-4367 s | 0/2 | same train |
| └ fill6-cycle466 batch | 2 | 6452 s | 6450-6454 s | 0/2 | same train |
| └ fill13-cycle467 in-cohort (git8) | 1 | 5849 s (point) | point | 0/1 | same train |
| └ fill9-cycle460 (git2) | 1 | 10947 s (point) | point | 0/1 | same train |
| Routing cell R1 (git1, tier B routing-out) | 1 | 5845 s (point) | point | 0/1 | in-train commit, hub label routing |
| Naive bracket scan on same carrier | 23 | — | — | 4/23 rows, 12 lines (prose quotes, FIX-subject files only) | same files, definition-sensitive |
| Wave55 predecessor carrier (cited, 2026-12-15) | 8 | 1283 s (21.4 min) | 1270-1286 s | 0/8 (6 bracket lines scoped out) | lag [109,124] s to hub start |
| Wave53 predecessor carrier (cited, 2026-12-15) | 8 | 1591 s (26.5 min) | 1576-1597 s | 0/8 (5 bracket lines scoped out) | bracket [126,157] s |
| Wave52 this-seat predecessor (cited, 2026-12-15) | 6 | 7275 s (121.3 min) | 2793-8399 s | 0/6 (12 either-pattern lines scoped out) | carrier row inside W56 |
| Wave50b predecessor train (cited, 2026-12-15) | 10 | 5485 s (91.4 min) | 2202-8553 s | 0/10 (16 either-pattern lines scoped out) | 10/10 priced train |
| Wave-38 cohort (cited, 2026-12-14) | 5 | ceiling 7524 s | 5534-9251 s | 1/5 (kit 1/2, study 0/3) | bracket [141,163] s |
| Wave-56 refill, this row (tier D vs B) | 1 | filed 634 s after hub window start | point (tier D vs B) | — | this row, post-freeze commit |

Deciding numbers:

- **Zero evidenced recoveries on the priced carrier; the naive scan invents four, and they are
  exactly the FIX-subject files.** Location-scoped: 0/23 headings at line start, 0/23 own-id +
  marker lines, 0/23 commit messages carrying the bracket marker, 0/23 second first-parent
  naming commits. Naive: `[burst_lander round` lines in 4/23 files (git4 lines 29,38,79; git32
  lines 52,161,165,241; git46 lines 29,38,96; git50 lines 38,99 — 12 lines), loose substring
  the same 4/23 rows / 13 lines, `## FIX answer` substring 4/23 rows / 26 lines. Every hit sits
  in a file whose subject is FIX itself (git4 `fix-to-landed`, git32 `fix-landed-recovery`,
  git46 `fix-to-landed`, git50 `fix-to-landed`) and quotes the scan criterion in prose; the
  other 19 files carry zero hits under every definition. Counting rows blindly by any string
  prints a false 4/23 FIX rate (17%) on a cohort whose carrier shows no FIX leg — the
  wave50b/wave53/wave55 trap (all 2026-12-15) repeating at larger n, now with the trap's
  source file (git32 wave52) inside the carrier itself.
- **Subject grep alone would censor a priced wave.** 0/3,170 commit subjects match `wave56`,
  `wave-56`, `cycle477` or `t_2612150228` at freeze `59f18ce`, yet the seat-matched carrier
  prices 23/23 rows (content, filings, closure all in-clone). The wave-50 git30 file
  (2026-12-15) stopped at the subject scan because its brief named no landings; this brief
  names 23 seats + proofs + a hub window, so the censoring reading is refuted by the brief's
  own tier-B set. The honest split is: carrier priced 23/23, hub pairing NIC 23/23.
- **Ceiling median 3762 s is multi-batch queue age, and quoting it as one number hides the
  deciding fact.** Filings span six batches over 2026-12-14T23:12:36Z-2026-12-15T01:22:22Z;
  ceilings span 3154-10947 s (7793 s) at constant 0 markers. Within batches the spread
  collapses: the dominant fill25-cycle470 batch (n=14 of 23) spans only 85 s (3719-3804 s,
  median 3758.5 s — 3.5 s from the overall median, because it *is* the median's batch);
  fill6-cycle471 spans 32 s; the two-row batches span 8 s and 4 s. The overall median is
  therefore a batch-weighted queue age (when each filing batch reached the 49 s squash train),
  not a recovery cost, and no leg scale is assigned to it: the dated FIX->READY leg is 1274 s
  (n=13, git39 test, 2026-12-14) and FIX->LANDED is 1603 s (n=4, git47 test, 2026-12-14) on
  different clocks. The wave55 trap (1283 s ceiling 9 s from the 1274 s leg, 2026-12-15) is
  refused here in the stronger form: a multi-batch median must never be quoted without its
  batch bands.
- **Naming closure is uniform 1/1/1/1/1 this wave — but builder form identity is NIC, and the
  wave55 method must not be copied blindly.** Message-grep `--all`, file-touch `--all`,
  first-parent `origin/main` and `HEAD` all read exactly 1 for every one of the 23 row ids
  (no git23/git24-style message-grep under-read as at wave55, 2026-12-15, and no builder
  double-count as there either). The reason is reachability, not form: 0 builder commits are
  reachable by file-touch `--all` beyond the carrier (0/23 rows) and 0 remote
  `origin/burst/t_26121501*` refs exist in this clone at freeze, whereas wave55's freeze still
  held 8/8 builder commits parented on `a9c39d3` (2026-12-15). So this wave prices closure
  (single fp naming commit, single landed file) but cannot price builder==carrier identity —
  quoting "form unchanged 23/23" here would be a reachability artefact dressed as a result.
  The falsifier that survives both freezes is the fp count: exactly 1 naming commit and 1
  landed file per row, re-checked at the quote's freeze.
- **No second-round content is visible in-clone.** 23/23 landings are round-1 single-file
  studies on first-parent `origin/main` with no second fp naming commit and no own-row round
  marker. When a recovery is evidenced in this series it changed form (wave-7, wave-31,
  wave-38 kit row; git47 form changes 7/7 PASS vs identical repeats 0/8 PASS, 2026-12-14) —
  nothing here evidences one, and (previous bullet) the builder-side half of that comparison
  is NIC this wave rather than confirmed identical.
- **The two clocks differ by a predecessor-sized lag, and both hub edges are quotable this
  wave.** Train tip 02:15:31Z -> hub window start 02:17:27Z = 116 s; train start 02:14:42Z ->
  hub start = 165 s; train tip -> hub end 02:18:24Z = 173 s; train start -> hub end = 222 s;
  any-pair carrier->hub bracket [116,222] s (recomputed this run) sits beside the cited
  predecessor brackets ([109,124] s wave55 start-edge lag, [126,157] s wave53, [141,163] s
  wave-38 — all 2026-12-15/2026-12-14). Unlike wave55, whose brief quoted its window end only
  as `-01:15Z` (unscanned there), this brief gives both edges unambiguously (tier B), so the
  full bracket is quotable — still cohort-only, never paired per row. Train order (git46,8,32,
  6,7,5,4,43,47,2,20,40,35,49,13,42,45,11,34,50,19,39,9 by committer clock) is not the brief's
  seat-list order, and the brief does not state landing order, so no per-row pairing is
  assigned.
- **Floors and probe are tier-B snapshots; the floor ladder closes exactly this wave, and that
  closure — not the probe mix — is the quotable fact.** Scoped ladder >=1951 (wave53,
  2026-12-15) -> >=1952 (wave54, 2026-12-15) -> >=1960 (wave55, 2026-12-15) -> >=1983 (wave56,
  tier B): stated step +23, and the brief's own "23 new since 2026-12-15T02:17:25Z" (2 s before
  the hub window start) closes it exactly (1960+23=1983, recomputed). Probe
  claimed43/todo1/blocked15 (wave55) -> claimed27/todo0/blocked15 (wave56) moves the mix with
  the probe instant unscanned; blocked seats are byte-identical across the two briefs (15 rows /
  14 seats, cited, never counted). The routing-out git1 cell is the wave54 precedent (git28
  routing-out at n=0 landed cohort, 2026-12-15) recurring inside a priced wave: a zero-open
  seat with an in-clone train commit whose hub label is routing, priced separately (R1).

## Findings

F1. **Wave-56 recovery is priced from the carrier: 0/23 location-scoped, hub pairing NIC.** The
seat-matched train (tier M) prices filings, ceilings (overall and by batch), markers, closure
and landing form for 23/23 rows; the tier-B window (tier B) bounds the cohort but pairs with
no row. "Censored by subject grep" and "paired by assumed order" are both misquotes; the split
quote is carrier 23/23 priced, hub 23/23 NIC.
F2. **The marker trap is now perfectly subject-segregated — and includes the trap's own source
file.** All 12 bracket lines (13 loose, 26 `## FIX answer` substring lines) sit in the four
FIX-subject files; the 19 non-FIX-subject files carry none. Location-scoping removes every hit
(wave50b 16 either-pattern lines, wave53 predecessor 5 bracket lines, wave55 carrier 6 bracket
lines, wave-56 carrier 12 bracket lines — all measured/cited 2026-12-15). A naive string count
on this carrier prints 4/23 (17%) FIX, the largest false rate in the priced series, on a
cohort with no evidenced FIX leg.
F3. **When a recovery is evidenced in this series, it changes form; nothing here evidences one,
and the form-identity half of the test is NIC this wave.** Wave-7 4/4 and wave-31 2/2
in-window recoveries changed vehicle; wave-38's sole recovery is the kit row (1/2, studies
0/3); git47 counts form changes 7/7 PASS vs identical repeats 0/8 PASS (2026-12-14). Wave-56
carrier is 23/23 round-1 single-file studies with 0 evidenced legs opening — the study-form
cell extends its priced zero streak (wave50b 0/10, wave52 0/6, wave53 predecessor 0/8, wave55
carrier 0/8, wave-56 carrier 0/23, all cited/measured). Unlike wave55 (builder==carrier 8/8
reachable), builder form is NIC 23/23 here (0 reachable builders), so the correct quote is
"no recovery evidenced", never "form confirmed unchanged".
F4. **Closure must be first-parent and re-checked for builder reachability at each freeze.**
`--all` counts are freeze-dependent in both directions: wave55 read file-touch 2/row (builders
live) and message-grep 1 for git23/git24 (subject format); wave56 reads 1/1/1/1/1 for every row
(builders pruned/ unreachable). The recovery falsifier is therefore the fp count (exactly 1
naming commit, exactly 1 landed file) plus an explicit builder-reachability statement at the
quote's freeze — what keeps wave55, wave53 (2026-12-15) and wave56 closures comparable once
the method is stated.
F5. **Age, probe mix and floor steps are ruled out as recovery clocks on this cohort too —
and a multi-batch median is ruled out as a single recovery clock.** Ceilings 3154-10947 s at
0/23, collapsing to 4-85 s spreads inside filing batches; the 3762 s overall median is
batch-weighted queue age (its largest batch's median is 3758.5 s); floor step +23 closes the
ladder exactly while probe mix moves between unscanned instants. An age screen (overall or
batch-blind) would spend phantom triage on the oldest batches (git2 fill9-cycle460, 10947 s,
0 markers) and miss the form-change ground that actually evidences a recovery.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Price a hub-named recovery wave from its seat-matched carrier: location-scoped own-row markers + first-parent naming closure (message grep and file-touch) with builder reachability stated at the freeze, ceilings quoted by filing batch, carrier and hub clocks separate, carrier->hub only as a cohort bracket — never censored by subject grep alone, never paired per row by assumed order, never pooled across routing-out cells.** Deciding numbers: W56 subject grep 0/3,170 vs seat match 23/23; location-scoped 0/23 vs naive 4/23 rows (12 bracket lines, all prose in the 4 FIX-subject files, 0 in the other 19); naming 1/1/1/1/1 uniform but reachable builders 0/23 (form NIC); batch ceilings 85 s / 32 s / 8 s / 4 s inside batches vs 7793 s overall spread; carrier->hub bracket [116,222] s cohort-only. Falsifiable next wave: a row priced FIX-evidenced from a prose quote, or a multi-batch median quoted as a recovery leg, refutes it. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Quote both clocks, both scan definitions, and every filing-batch band whenever a wave spans batches: tier-B hub window, tier-M carrier span, the any-pair bracket, naive vs location-scoped counts side by side, and per-batch ceilings before any overall median.** Deciding numbers: carrier span 49 s vs hub span 57 s vs nearest-edge gap 116 s; naive 4/23 vs scoped 0/23 on the same 23 files; overall median 3762 s vs batch medians 3174-10947 s (largest batch 3758.5 s, n=14) — a single-median quote falls into the wave55 clock-coincidence trap (1283 s vs 1274 s leg, 2026-12-15) in its stronger multi-batch form. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **On a FIX ground, spend the round-2 form change immediately; an identical-form resubmit is priced as a repeat, not a recovery.** Deciding numbers: wave-7 4/4, wave-31 2/2 in-window and wave-38's sole kit recovery changed form; git47 form changes 7/7 PASS vs identical repeats 0/8 PASS at median interval 1622 s (n=5); dated legs FIX->LANDED 1603 s (n=4), FIX->re-READY 911 s (n=4), FIX->READY 1274 s (n=13) stay cited per cohort, never assigned to carrier rows with no FIX event; W56's 23/23 round-1 single-file studies with 0 second fp naming commits show what the no-recovery form looks like (builder-side identity NIC this wave, stated). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **State the slice, all denominators, builder reachability and the freeze HEAD with every recovery quote (seats named vs rows priced vs rows hub-paired vs routing cells; naming by which method; builders reachable N/N or NIC).** Deciding numbers: W56 quotes four denominators on one brief — 23 tier-B landed seats, 23 carrier rows priced, 0 hub-paired rows, 1 routing cell R1 (git1, 5845 s, never pooled) — plus two naming/reachability denominators (naming 1/1/1/1 uniform, builders reachable 0/23) that a naked "0/23 FIX, form unchanged" would misprice on both. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 (REJECTED) | **Read wave-56 by subject grep ("0 wave56 subjects, therefore unscanned/zero"), by the naive marker count ("4/23 FIX"), by an overall ceiling median, by `--all` naming alone, or screen it by ceiling/probe/floor.** Deciding numbers against: subject grep 0/3,170 coexists with a 23/23 seat-matched carrier priced this run; naive bracket hits are 12 prose lines in the 4 FIX-subject files with 0 own-id lines, 0 headings, 0 hits in the other 19 files; overall ceilings span 7793 s at constant zero markers while batch spreads are 4-85 s; `--all` naming reads 1/row here by builder pruning (wave55 read 2/row, 2026-12-15) so `--all` alone books freeze artefacts as rounds or as form proof; probe claimed27/todo0/blocked15 vs claimed43/todo1/blocked15 (wave55) moves between unscanned instants (2026-12-15). | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1.** It is the only rule decidable today from wave-56's own records: the
carrier prices content, closure and batch ceilings for 23/23 rows, the brief prices the cohort
bound and the routing label, and neither record pairs a carrier clock to a hub clock per row
or reaches a builder commit at this freeze. Rule 2 keeps the multi-clock, multi-batch,
two-scan quote honest; rule 3 chooses the recovery form once a FIX is evidenced; rule 4 keeps
every denominator (including R1 and builder NIC) attached; rule 5 is rejected on the numbers
above.

## Limits and unscanned scope

- **Hub seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of` drops the event
  `at` (re-read 2026-12-15) and no board export is committed in this clone; the claim POST
  stamps nothing (`burst/supervisor.py:93-94`). Middle legs (READY-r1 -> FIX -> re-READY-r2 ->
  hub LANDED) are NIC 23/23 — stated, never zero, never interpolated from cited brackets
  ([109,124] s wave55 start-edge lag; [126,157] s wave53 predecessor; [141,163] s wave-38).
- **Builder form is NIC 23/23 at this freeze.** 0 builder commits reachable by file-touch
  `--all` beyond the carriers and 0 remote `origin/burst/t_26121501*` refs at freeze
  `59f18ce` (recomputed 2026-12-15); whether builder files differed from carrier files before
  pruning cannot be settled in-clone. The 0/23 location-scoped verdict is a property of the
  delivered carrier content and survives this; any builder==carrier claim does not, and none
  is made (contrast wave55's reachable 8/8, 2026-12-15).
- **Carrier==hub identity is DECIDED for classification, assumed only for the bracket.** The
  seat-matched train subjects are wave44-wave52 studies under six fill tags (tier M) whose
  seats the wave-56 brief names as emptied by landings in hub window
  2026-12-15T02:17:27-02:18:24Z (tier B); whether the hub window records these exact train
  commits at a 116-222 s lag or a distinct re-land not in this clone (0 `wave56`/`cycle477`
  subjects in 3,170 `--all` commits at freeze `59f18ce`) cannot be settled in-clone. The
  [116,222] s bracket is quoted under the assumption, stated as such.
- **"0/23 FIX" is an in-clone lower bound.** A hub-side FIX that changed no visible form
  would leave no landed marker and no second fp naming commit; hub notes are NIC, so that
  censoring cannot be excluded — the same caveat carried by every predecessor in the series.
- **Scoped-floor ladder closes; probe/floor deltas otherwise unscanned.** >=1951 (wave53) ->
  >=1952 (wave54) -> >=1960 (wave55) -> >=1983 (wave56) with stated step +23 exactly matching
  "23 new since 2026-12-15T02:17:25Z" (tier B, recomputed 1960+23=1983); any floor lag vs
  true hub landings, and the probe instant behind claimed27/todo0/blocked15, are not stated
  in the brief and not reconciled here.
- **Post-wave-56 trains in the freeze are unscanned, not wave-56.** Freeze HEAD `59f18ce`
  (2026-12-15T02:39:30Z, tier M) contains first-parent commits after the wave-56 train,
  including a 02:29:14-02:31:25Z train on other seats (git3,37,44,31,18,38,36,48,17,41,33,12,
  15,16,14,2,3,22,21,28,29,26,23,30,25 — tier M enumeration from `git log`, excluded here).
  Their recovery classification belongs to a later wave's row; nothing here prices them.
- **Slice definition, stated.** W56 = the tier-B zero-open/landed seats at the cycle477 probe
  (23 seats), priced via their carrier rows (the cycle460/466/467/469/470/471 studies spanning
  wave44-wave52 subjects), plus routing cell R1 git1 reported separately. The predecessor
  wave55 carrier was the cycle472 rows on 8 different seats; the two cohorts are consecutive
  passes on disjoint seats, not the same rows, and their ceilings are never pooled.
- **Multi-batch, one day, study-form only.** n=23 across six filing batches on
  2026-12-14/2026-12-15, all single-file studies: 0/23 is a count on one landing pass, not a
  fleet FIX rate; no pooled recovery rate is quoted across cohorts, and cross-wave form splits
  are form-discipline readings, not causal estimates. Batch bands with n<5 are points/counts,
  never headlines.
- **Sibling overlap, bounded.** Git4 wave56, git46 wave56b, git50 wave56c own this cohort's
  FIX->READY->LANDED legs (in flight cycle477, no wave56 file in-clone at freeze); git5/6/7/11
  wave56 own claimed->land cycle times; git1/git8 wave56 own double-landing rework — cited
  where they touch this question, not duplicated. The blocked-15/14-seat HELP originals
  (tier B) are cited, never edited, never counted as wave-56 landings. Fleet repo only; this
  round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill24 cycle477, allocation git32 fix-landed-recovery-wave56): 23 rows landed git at `2026-12-15T02:17:27-02:18:24Z` on seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50, proofs PASS, plus git1 routing-out; probe claimed27/todo0/blocked15; doubles git2,3,10,14,16,21,24,27; zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1983, 23 new since 2026-12-15T02:17:25Z | 2026-12-15 | tool (row brief) | Row set, hub window, probe mix, blocked set, scoped count, routing label |
| S2 | `git log` recomputed this run at freeze HEAD `59f18ce` (= `origin/main` = local `main`, committer 2026-12-15T02:39:30Z): 3,170 `--all` commit subjects, 0 subjects matching `wave56`/`wave-56`/`cycle477`/`t_2612150228`; carrier train `9d9d063..ce798d3` (git10 predecessor `9d9d063` on `871754b`, then git1 `9a85163` routing cell, then 23 study commits 02:14:42-02:15:31Z), one studies file each, author==committer 23/23, ceilings 3154-10947 s median 3762 s (n=23) with per-batch medians 3758.5 s (n=14) / 3174 s (n=3) / 4363 s (n=2) / 6452 s (n=2) / 5849 s (n=1) / 10947 s (n=1); 0 reachable builder commits and 0 remote `origin/burst/t_26121501*` refs at freeze; own row filed 2026-12-15T02:28:01Z (tier D), 634 s after window start (stdlib `datetime`/`statistics`) | 2026-12-15 | tool (git measurement) | Carrier identification, ceilings by batch, builder reachability, clock split |
| S3 | Marker + naming scan recomputed this run (three definitions + headings + own-id lines + commit messages, at each carrier commit; naming by message grep, file-touch and first-parent): bracket lines git4 3 (lines 29,38,79) + git32 4 (lines 52,161,165,241) + git46 3 (lines 29,38,96) + git50 2 (lines 38,99) = 12 in 4/23 files; loose substring same 4/23 rows / 13 lines; `## FIX answer` substring 4/23 rows / 26 lines; headings at line start 0/23; own-id + marker lines 0/23; commit-message bracket marker 0/23; naming 1/1/1/1/1 for 23/23 rows; routing cell git1 0 hits under every definition, naming 1/1/1/1/1 | 2026-12-15 | tool (git measurement) | Scan-definition trap, naming closure, location-scoped 0/23 verdict |
| S4 | `studies/git30-fix-landed-recovery-wave55-1214.md` (2026-12-15): predecessor carrier 0/8 location-scoped own-row FIX, ceiling median 1283 s (1270-1286 s, n=8, one batch), 6 bracket lines in 2/8 files scoped out, carrier->hub-start lag [109,124] s, builders reachable 8/8 at its freeze | 2026-12-15 | method | Predecessor cohort, seat-match continuity, builder-reachability contrast |
| S5 | `studies/git29-fix-to-landed-wave55-1214.md` (2026-12-15): predecessor cohort 0/8 own-row FIX, ceiling median 1283 s (n=8), `--all` message-grep naming 2/row on 6/8 but 1/row on git23/git24 by builder-subject format | 2026-12-15 | method | Naming-method split precedent (inverted here: uniform 1/1/1/1) |
| S6 | `studies/git30-fix-landed-recovery-wave53-1214.md` (2026-12-15): predecessor carrier 0/8 location-scoped own-row FIX, ceiling median 1591 s (1576-1597 s, n=8), 5 bracket lines in 2/8 files scoped out, bracket [126,157] s | 2026-12-15 | method | Predecessor cohort, scoped-floor ladder rung >=1951 |
| S7 | `studies/git32-fix-landed-recovery-wave52-1214.md` (2026-12-15): this seat's predecessor 0/6 location-scoped own-row FIX, ceiling median 7275 s (2793-8399 s, n=6), naive 2/6 rows / 12 either-pattern lines all prose in git32/git36 | 2026-12-15 | method | This-seat predecessor; its file is carrier row `05c4634` inside W56-M |
| S8 | `studies/git29-fix-to-landed-wave50b-1214.md` (2026-12-15): predecessor train 0/10 location-scoped own-row FIX, ceiling median 5485 s (2202-8553 s, n=10), 16 either-pattern prose lines in 3/10 files scoped out | 2026-12-15 | method | Seat-match method, prose-hit exclusion |
| S9 | `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14): 1/5 evidenced (kit 1/2, study 0/3), ceiling median 7524 s (5534-9251 s, n=5), bracket [141,163] s | 2026-12-14 | method | Most recent priced non-zero wave, form split |
| S10 | `studies/git28-seat-claim-age-distribution-wave54-1214.md` (2026-12-15): zero landed cohort (n=0) with one routing-out empty (git28) at scoped >=1952, probe claimed43/todo8/blocked15 | 2026-12-15 | method | Routing-out cell precedent (R1 git1), floor ladder rung >=1952 |
| S11 | `studies/git33-fix-landed-recovery-wave46b-1214.md` (2026-12-15): 0/9 slice / 0/11 full own-row FIX, commit->LANDED bracket [152,208] s full / [152,205] s slice | 2026-12-15 | method | Bracket method and scale |
| S12 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY median 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4); form changes 7/7 PASS vs identical repeats 0/8 PASS (median interval 1622 s, n=5) | 2026-12-14 | method | Form-change split, dated leg scales (cited, not pooled) |
| S13 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated leg scale, clock-coincidence trap (cited, not pooled) |
| S14 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read this run 2026-12-15); `:93-94` claim POST stamps nothing; `tools/` holds only `study_freshness_check.py` (re-verified 2026-12-15) | 2026-12-15 | tool | NIC boundary for every per-row hub second; FIRST-GO substitute check |
| S15 | Row-id decode method (first 12 digits as YYMMDDHHMMSS UTC), per `tests/test_fill23_claim_to_land_1210.py` (validated 2026-12-10) | 2026-12-10 | method | Tier-D filed instants |

Dated tally: S1-S15 = 15 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool
threshold at reference date 2026-12-15. Medians (overall and per-batch), the 49 s carrier
span, the 57 s hub span, the [116,222] s any-pair bracket edges, 634 s / 750 s refill lags
and floor arithmetic (1960+23=1983) are ordinary stdlib `datetime`/`statistics` computations
on the stated rows (proven math, flagged, not counted).

## FILES

studies/git32-fix-landed-recovery-wave56-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git32-fix-landed-recovery-wave56-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave56-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave56-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing
harness `opencode.json` edit (present before this row's first edit) is restored before commit
and never staged.

CHECK output (filled from this run, checker sub-agent):

- `test -f studies/git32-fix-landed-recovery-wave56-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave56-1214.md` → `105` at checker time (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave56-1214.md --today 2026-12-15` → exit 0: `dated=36 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 268.80s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` at checker time → ` M opencode.json` (pre-existing harness edit) plus `?? studies/git32-fix-landed-recovery-wave56-1214.md` only; the harness edit is restored before commit and never staged.
