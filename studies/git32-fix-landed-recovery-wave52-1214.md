# git32 fix-landed-recovery-wave52 1214: FIX->LANDED recovery on wave-52 — 6/6 seat-matched carrier rows priced in-clone, 0/6 location-scoped own-row FIX markers (naive scan 2/6 rows, 12 either-pattern lines, all prose), ceiling median 7275 s, per-row hub pairing NIC

Study date: 2026-12-15

Slug: `git32-fix-landed-recovery-wave52-1214` · Seat: git32 · This row: `t_2612150122149719c5`
(SL-GOAL fill6 cycle471; filed 2026-12-15T01:22:14Z by row-id decode, tier D) · Scope: of the
wave-52 cohort at the cycle471 probe (tier B, this brief, 2026-12-15: 6 rows landed git at
2026-12-15T01:16:12-26Z on seats git32, git35, git36, git37, git38, git39, proofs PASS; probe
claimed19/todo27/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42; zero-open exactly
git32,35,36,37,38,39; blocked15 rows / 14 seats HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,
40,42, cite do not edit; scoped landed >=1943, 6 new since 2026-12-15T01:12:50Z), which landings
came back from a FIX, what the recovery path cost, how much of the FIX->LANDED leg is measurable
in-clone while per-row hub seconds are not — and which single rule a lead should apply at the next
wave so a recovery wave named by seats + hub window is priced from its carrier without pairing
clocks that were never paired, and without misreading prose marker quotes as a FIX leg?

Wave numbering, DECIDED: "wave-52" is the supervisor landing pass named by this brief (hub window
2026-12-15T01:16:12-26Z, tier B), not the slug wave inside the landed files (those subjects read
wave43/wave44/wave48, cycles 458-466). The mapping is by seat set + train position: the 6-commit
contiguous carrier segment `a2009ec..5cd2387` (committer 2026-12-15T01:13:43-01:14:04Z, tier M)
carries exactly seats git32,35,36,37,38,39 (6/6 match, tier M+B), it sits after the wave-51 train
tip `a2009ec` (2026-12-15T01:00:15Z, 808 s before its first squash) and before the next train in
HEAD ancestry (`0a77b76`, 2026-12-15T01:28:40Z, 876 s after its tip), and its squashes precede the
brief's hub window by an any-pair bracket of [128,163] s. Falsifier: per-row hub LANDED notes (NIC
in-clone, below) pairing a different seat set to that window would break the mapping; under a
subject-scan-only method the cohort would read 0 priced, as git30's wave-50 read did at the earlier
freeze (`studies/git30-fix-landed-recovery-wave50-1214.md`, 2026-12-15) — method choice flips the
verdict, so the seat-train match is stated, never assumed.

Gap-only vs siblings (cite landed/allocation rows, do not duplicate): git35 owns verdict ordering
wave-52, git36 owns FIX->READY->LANDED path legs wave-52, git37 owns verdict cluster timing
wave-52, git38 owns verdict ordering wave-52 second cohort, git39 owns verdict cluster timing
wave-52 second cohort — all cited as owners, none duplicated or pooled here. This file owns only
the recovery classification for wave-52: own-row FIX markers, naming-commit closure, delivery form,
and the carrier-vs-hub clock boundary. Prior fills in this series: this seat's wave-48 censored
form (`studies/git32-fix-landed-recovery-wave48-1214.md`, 2026-12-15: 0/6 computable, no carrier
train in-clone at its freeze), this seat's wave-46 (`studies/git32-fix-landed-recovery-wave46-1214.md`,
2026-12-14: 0/9 markers), and the priced train method of git29 wave50b
(`studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15).

FILES: studies/git32-fix-landed-recovery-wave52-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git32-fix-landed-recovery-wave52-1214.md` answering the fill6
  cycle471 git32 allocation: FIX->LANDED recovery wave-52. Done-when: question; method (row sets +
  time fields + bands); results table (n + medians/rates); ranked recipe with deciding numbers;
  limits/unscanned scope; >=5 dated citations; full suite green; only this file in git status.
- **BEST:** Extend, do not rebuild. The house method for this exact slug is fixed by this seat's
  censored wave-48 form and wave-46 priced form (both above) and the priced seat-matched train
  method of git29 wave50b (2026-12-15): count a landing as a FIX recovery only on its own row's
  round-N marker (`## FIX answer` heading or `[burst_lander round N]` in the landing commit
  message / own-row evidence location), never on the word "fix", on prose marker quotes, or on
  filed age; require first-parent naming closure before any FIX->LANDED point; quote commit->hub
  only as an any-pair bracket. Gap this file fills: wave-48 (this seat, 2026-12-15) was censored
  because no carrier train existed in-clone; wave-52 is the first wave on this seat whose brief
  names seats + hub window + proofs while the carrier train is in HEAD ancestry — priced by
  seat match with the clock split stated, neither censored by subject grep (the wave-50 error)
  nor paired per row by assumed order.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `0497e03` (committer
  2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z, tier M) with stdlib `datetime`/`statistics`
  and git reads (`%cI` normalised to UTC): carrier train `a2009ec..5cd2387` count 6 (git37
  `596ae72` 01:13:43Z, git39 `6dddd25`, git38 `a83ba85`, git32 `e118f3e`, git36 `ade2861`, git35
  `5cd2387` 01:14:04Z; 21 s span, 2026-12-15), seats matching the tier-B wave-52 list 6/6, each
  landing exactly one `studies/*.md` file, author==committer 6/6. Ceilings filed (D) -> squash
  (M): median 7275 s, range 2793-8399 s (n=6). Own-row FIX-marker scan of commit message + landed
  diff (location-scoped, three definitions + heading + own-id scope): bracket lines 8 in 2/6
  files (git32 3, git36 5), loose substring the same 8, `## FIX answer` substring the same 8
  lines, either-pattern union 12 lines in the same 2 files (git36 9), heading at line start 0/6,
  own-id + marker lines 0/6, commit-message bracket marker 0/6 — location-scoped own-row FIX
  evidence **0/6**. Naming commits per row id: `HEAD` 1, first-parent `HEAD` 1, `--all` 1 for
  6/6 rows (no `refs/heads/burst/<row>` original-branch ref exists in this clone for any wave-52
  row, 6/6 absent, so no orig-vs-squash leg is priced). Brief facts (tier B): hub window
  2026-12-15T01:16:12-26Z proofs PASS (14 s), probe claimed19/todo27/blocked15, doubles list,
  blocked HELP originals, scoped landed >=1943 (6 new since 2026-12-15T01:12:50Z). My own row
  `t_2612150122149719c5` decodes filed 2026-12-15T01:22:14Z (tier D) — 348 s after the tier-B
  window end, 490 s after the train tip — i.e. this row is a post-wave-52 refill, not a wave-52
  landing. Per-row hub READY/FIX/LANDED seconds remain NIC (`burst/supervisor.py:102-106`
  `notes_of` drops the event `at`, re-read 2026-12-15).
- **PLAN:** (1) fix the wave-52 row set twice, stated separately — tier-B hub set (6 named seats,
  window, proofs) and tier-M carrier set (seat-matched train `a2009ec..5cd2387` in HEAD ancestry)
  — and DECIDE the pricing rule that keeps the clocks unpooled; (2) decode filings, compute
  ceilings and filing-batch bands; (3) own-row FIX-marker scan (three definitions + location
  scope) and naming-commit counts by scope (`HEAD`, first-parent `HEAD`, `--all`); (4) place
  wave-52 on the scoped-floor and probe ladders without reconciling snapshot deltas inventively;
  (5) price against the measured predecessor series (wave48 censored this seat, wave50b priced
  train, wave38 last priced non-zero, wave39/41/46/47 clean) and dated leg scales without
  pooling tiers or cohorts into a fleet rate; (6) score the ranked recipe; (7) state limits/
  unscanned scope; (8) checker sub-agent runs the brief CHECK, freshness and the full suite;
  (9) restore `opencode.json` and commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets +
  time fields + bands) present; results table with n + medians/rates; ranked recipe with deciding
  numbers and a named winner; limits/unscanned scope stated (hub pairing NIC, orig leg NIC, no
  invented leg); freshness exit 0 at reference 2026-12-15; only this file in git status; full
  suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path
does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`, re-verified
2026-12-15). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed. No production
code is added by this row (one study file), so there is no new function to test-first; the brief
CHECK + freshness tool + full suite are the tests.

## Question

For wave-52 at the cycle471 probe on 2026-12-15 (tier B: 6 rows landed git
2026-12-15T01:16:12-26Z on seats git32,35,36,37,38,39, proofs PASS; probe claimed19/todo27/
blocked15; scoped landed >=1943, 6 new since 2026-12-15T01:12:50Z), which landings came back from
a FIX, what did the recovery path cost, how much of the FIX->LANDED leg is measurable in-clone
while per-row hub seconds are not, and which single rule should a lead apply at the next wave so
a recovery wave named only by a hub window is priced from its carrier without pairing clocks that
were never paired — or counting prose about FIX as FIX evidence?

One-line answer: **wave-52 is priced from its seat-matched carrier, not censored and not
hub-paired: the 6-commit train `a2009ec..5cd2387` (2026-12-15T01:13:43-01:14:04Z, tier M) matches
the tier-B seats 6/6, every row lands one studies file once on first-parent `HEAD`, and the
location-scoped own-row scan evidences 0/6 FIX recoveries (naive bracket scan reads 2/6 rows /
8 lines, either-pattern 12 lines, all prose criterion/citation quotes in the two FIX-subject
files git32/git36); ceilings filed->squash are 2793-8399 s, median 7275 s (n=6, three filing
batches) — queue age, not rework. The tier-B window (2026-12-15T01:16:12-26Z) starts 128 s after
the train tip, so per-row carrier->hub pairing is NIC and only an any-pair bracket [128,163] s is
quotable if carrier and hub landings are the same landings. DECIDED: price wave-52 as
squash-layer priced / hub-layer censored — quote 0/6 location-scoped FIX (a lower bound, with
the scan definition, naming scope and freeze named), the ceiling as queue age, hub legs as
brackets, and middle legs NIC — never a prose-hit FIX rate, never a subject-grep "0 priced",
and never an invented FIX->LANDED point (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, Mq = quoted inside landed content, NIC = not in clone):

- **Freeze (tier M):** HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 =
  2026-12-15T01:43:42Z), whose ancestry contains the wave-52 carrier segment, the previous
  (wave-51) train tip `a2009ec`, and the next train starting `0a77b76` 2026-12-15T01:28:40Z.
  Committer offsets in this clone are -05:00; all git times below are converted to UTC. Commit
  times are never relabelled as hub times. Naming counts are quoted on `HEAD` ancestry and
  first-parent `HEAD` (freeze-stable scopes); `--all` is quoted separately at this measurement
  (3,118 commits in this clone, including refs landed after this row filed — see Limits).
- **Set W52H — tier-B hub set (n=6 seats, 2026-12-15).** The brief's 6 rows landed git at
  2026-12-15T01:16:12-26Z (14 s span, proofs PASS) on seats git32,35,36,37,38,39; probe
  claimed19/todo27/blocked15 (total 61; rates recomputed 2026-12-15: 31.1% / 44.3% / 24.6%);
  doubles on 15 seats (git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42); blocked15 rows / 14 seats
  (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit); scoped landed
  >=1943, 6 new since 2026-12-15T01:12:50Z. Zero-open ∩ blocked14 = 0/6 and zero-open ∩ doubles
  = 0/6 (tier-B lists joined this run), so no wave-52 seat still holds a blocked HELP row or a
  second row as relayed — unlike wave-51, where the overlap was 8/25
  (`studies/git28-seat-claim-age-distribution-wave51b-1214.md`, 2026-12-15). Per-row hub
  LANDED seconds, order and proofs detail are not in the brief or clone.
- **Set W52C — tier-M carrier set (n=6 rows, 2026-12-14 to 2026-12-15).** The 6-commit segment
  `a2009ec..5cd2387` (rev-list count 6): git37 `596ae72` 01:13:43Z, git39 `6dddd25` 01:13:46Z,
  git38 `a83ba85` 01:13:55Z, git32 `e118f3e` 01:13:58Z, git36 `ade2861` 01:14:01Z, git35
  `5cd2387` 01:14:04Z (21 s span, all 2026-12-15) — each landing exactly one `studies/*.md`
  file, all 6 ancestors of HEAD and on first-parent `HEAD`, author==committer 6/6, segment
  position between the wave-51 train tip `a2009ec` (01:00:15Z, 808 s before) and the next train
  (`0a77b76` 01:28:40Z, 876 s after the tip). Identification is seat match 6/6 + position
  (DECIDED mapping above), never a `wave52` subject substring (0 subjects match it — the
  subjects name their slug waves, as on the wave-53 train method cited in git29 wave53's
  predecessor chain; here the falsifier is stated in Limits).
- **Own-row FIX scan (tier M, three definitions + location scope):** for each landed file at its
  squash commit, count (a) lines containing `[burst_lander round`, (b) lines containing the
  loose substring `burst_lander round`, (c) lines containing `## FIX answer`, (d) lines starting
  with the heading `## FIX answer`, and (e) lines carrying the row's own id together with a
  marker; plus a scan of each commit message for the bracket marker. A row counts as
  FIX-evidenced only if its own landing commit message quotes `[burst_lander round N]`, or its
  landed diff carries its own round marker / FIX-answer heading for its own row — prose
  citations of another row's marker and generic method quotes do not count (the wave-39 lesson,
  `studies/git36-fix-to-landed-wave39-1214.md`, 2026-12-14). Falsifier: a second naming commit
  on first-parent `HEAD` (scope named; see Limits for `--all`).
- **Set P — dated predecessor cohorts (cited, tier M/Mq/method, never pooled with W52):** this
  seat's wave-48 censored form (6 seats, 0/6 computable at its freeze, scoped >=1901,
  `studies/git32-fix-landed-recovery-wave48-1214.md`, 2026-12-15); wave-50b priced train (10
  rows, train 2026-12-15T00:43:57-00:44:16Z, 0/10 own-row FIX, ceiling median 5485 s range
  2202-8553 s, naive 3/10 prose rows, `studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15);
  wave-51 train (25 commits 00:58:43-01:00:15Z, hub 01:02:25-01:03:16Z, scoped >=1937, bracket
  [130,273] s, no FIX scan run there, `studies/git28-seat-claim-age-distribution-wave51b-1214.md`,
  2026-12-15); wave-47 (5 rows, 0/5, median filed->commit 3887 s, bracket [143,999] s,
  `studies/git4-fix-to-landed-wave47-1214.md`, 2026-12-15); wave-44 (9 rows, 0/9, median ceiling
  12303 s, `studies/git29-fix-to-landed-wave44-1214.md`, 2026-12-14); wave-38 (5 rows, 1/5
  evidenced, kit 1/2 + study 0/3 — the most recent priced non-zero, 2026-12-14); wave-7 (15 rows,
  4/15 evidenced, all carriers, filed->squash median 10616.5 s for the 4, 2026-12-14).
- **Set L — dated leg scales (method, cited, never interpolated onto W52):** git47
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14): FIX->re-READY median 911 s,
  re-READY->LANDED 732 s, FIX->LANDED 1603 s (n=4 each; 1134-2010 s); form changes 7/7 PASS vs
  identical-form repeats 0/8 PASS at median interval 1622 s (n=5). git39
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14): FIX->READY median 1274 s
  (n=13, 308-10262 s), outside-FILES band 548 s (n=6).
- **Time fields.** `t(filed)` row-id decode (D), `t(squash)` committer clock (M), `t(hub LANDED)`
  window only (B, no per-row pairing), `t(FIX)`, `t(re-READY)` unavailable per row (NIC,
  `burst/supervisor.py:102-106` re-read 2026-12-15). Original-branch commit instants are NIC
  6/6 (no `refs/heads/burst/<row>` ref in this clone for any wave-52 row), so the orig leg is
  not priced here. Derived fields computed only where inputs exist: ceilings, brackets, probe
  rates, batch medians (recomputed 2026-12-15, stdlib `datetime`/`statistics`).
- **Bands:** delivery form (study `.md` vs kit/carrier — W52 is 6/6 study-form); filing batch
  (edges at observed filing gaps > 800 s: 22:54:05-06Z pair / 23:12:41-45Z trio / 00:27:25Z
  singleton; largest gap 4480 s before the singleton); own-row FIX marker present vs
  none-evidenced (location-scoped); scan definition (bracket vs loose vs either vs
  location-scoped); naming scope (`HEAD` vs first-parent `HEAD` vs `--all`). Every rate states
  its denominator; a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Table 1 — Wave-52 rows by filing time (this file, tier M/D; hub window tier B)

| Seat · row id | Filed (D) | Squash (M) | Ceiling filed->squash | Own-row FIX marker | Naming HEAD / fp · `--all` |
|---|---|---|---|---|---:|
| git35 · `t_261214225405cc1633` | 2026-12-14 22:54:05Z | `5cd2387` 2026-12-15 01:14:04Z | 8399 s | none | 1 / 1 · 1 |
| git39 · `t_261214225406c17527` | 22:54:06Z | `6dddd25` 01:13:46Z | 8380 s | none | 1 / 1 · 1 |
| git36 · `t_261214231241be4854` | 23:12:41Z | `ade2861` 01:14:01Z | 7280 s | none (5 bracket lines, scoped out) | 1 / 1 · 1 |
| git37 · `t_261214231243ec37b8` | 23:12:43Z | `596ae72` 01:13:43Z | 7260 s | none | 1 / 1 · 1 |
| git38 · `t_261214231245a70338` | 23:12:45Z | `a83ba85` 01:13:55Z | 7270 s | none | 1 / 1 · 1 |
| git32 · `t_261215002725fdb247` | 2026-12-15 00:27:25Z | `e118f3e` 01:13:58Z | 2793 s | none (3 bracket lines, scoped out) | 1 / 1 · 1 |

All filings 2026-12-14 to 2026-12-15; every landing touches exactly one `studies/*.md` file;
train span 21 s (01:13:43-01:14:04Z, all 2026-12-15); hub window 14 s (01:16:12-26Z, tier B).

### Summary bands (n + medians/rates; recomputed 2026-12-15)

| Band | n | Median ceiling filed->squash | Range | Own-row FIX evidenced (location-scoped) | Naming (HEAD / fp / `--all`) |
|---|---:|---:|---|---:|---|
| Wave-52 cohort (this file) | 6 | **7275 s (121.3 min)** | 2793-8399 s | **0/6 = 0%** | 1 / 1 / 1 per row, 6/6 |
| Filed 22:54Z pair (git35, git39) | 2 | 8389.5 s | 8380-8399 s | 0/2 | 2/2 |
| Filed 23:12Z trio (git36, git37, git38) | 3 | 7270 s | 7260-7280 s | 0/3 (naive bracket 1/3) | 3/3 |
| Filed 00:27Z singleton (git32) | 1 | 2793 s | — | 0/1 (naive bracket 1/1) | 1/1 |
| Largest-gap split, first 5 (22:54-23:12Z) | 5 | 7280 s | 7260-8399 s | 0/5 | 5/5 |
| Largest-gap split, second 1 (git32, after 4480 s gap) | 1 | 2793 s | — | 0/1 | 1/1 |
| git32 own predecessor row (this seat) | 1 | 2793 s | — | 0/1 (3 prose lines scoped out) | 1/1/1 |
| squash -> hub LANDED (B window, any-pairing) | 6 | bracket only | [128,163] s | proofs PASS 6/6 (B) | — |
| filed -> hub LANDED (B window, any-pairing) | 6 | bracket only | [2927,8541] s | — | — |
| Wave-51 train (predecessor, cited) | 25 | — | — | no FIX scan run | bracket [130,273] s |
| Wave-50b train (predecessor, cited) | 10 | 5485 s | 2202-8553 s | 0/10 | 1 each at its freeze |
| Wave-48 (this seat, cited) | 6 seats | NIC | NIC | unscanned at its freeze | — |

Deciding numbers:

- **Zero evidenced FIX legs in wave-52 at the squash layer.** 0/6 own-row markers under the
  location-scoped scan (commit message and diff), 0/6 second naming commits (`HEAD` =
  first-parent `HEAD` = `--all` = 1 for every row id, re-measured 2026-12-15 at HEAD `0497e03`),
  6/6 single-commit single-file landings, 0/6 commit messages carrying the bracket marker,
  0/6 `## FIX answer` headings at line start. The naive scan is definition-sensitive on this
  cohort: `[burst_lander round` lines appear in 2/6 files (git32 `e118f3e`: 3 lines, git36
  `ade2861`: 5 lines — 8 lines), the loose substring adds none (8 lines), `## FIX answer` as a
  substring hits the same 8 lines, and either-pattern lines total 12 in the same 2 files
  (git36: 9) — counting rows blindly by any string prints a false 2/6 FIX rate on a cohort
  whose two hits are the FIX-subject studies themselves (git32's wave-48 file quoting the
  criterion generically, git36's wave-44 file quoting other rows' markers and generic
  definitions). Location-scoping removes all 12: 0 carry their own row id, 0 are headings.
- **Ceiling is filing-batch age, not rework — and the batch structure is now three-point, not
  five.** Ceilings fall with filing recency across the three batches (8389.5 s / 7270 s /
  2793 s medians) while the location-scoped marker count is constant 0 in every batch. Inside
  batches, filing spread is near-zero (22:54Z pair filed 1 s apart, ceilings 19 s apart;
  23:12Z trio filed within 4 s, ceilings 7260-7280 s). The whole 5606 s cohort spread is
  between-batch filing age (filing spread 5600 s, 2026-12-14T22:54:05Z to
  2026-12-15T00:27:25Z, against a 21 s train). The oldest rows (8399 s) and the youngest
  (2793 s) differ 3.0x in ceiling with zero difference in path evidence.
- **The scoped-floor ladder closes on this cohort (tier B + tier M).** Wave-51 brief: >=1937
  (23 new since 2026-12-15T01:02:24Z, `studies/git28-seat-claim-age-distribution-wave51b-1214.md`,
  2026-12-15). Wave-52 brief: >=1943, 6 new since 2026-12-15T01:12:50Z. 1937 + 6 = 1943, and
  the in-clone carrier train counts exactly 6 seat-matched commits — the floor delta, the
  briefed "6 new", and the train agree on n=6 by three independent routes, unlike wave-48
  where subtracting floors (1901 - 1897 = 4) contradicted the briefed 6-seat cohort
  (`studies/git32-fix-landed-recovery-wave48-1214.md`, 2026-12-15, ranked rule 5 rejected).
  The anchor 01:12:50Z precedes the train's first squash by 53 s and the hub window start by
  202 s. Floors remain `>=` snapshots — the agreement bounds the cohort, it does not pair any
  per-row hub second.
- **Hub legs are brackets, not points — and this wave's bracket is the tightest yet priced on
  this slug family.** Tier-B window 01:16:12-26Z (14 s) against the tier-M train
  01:13:43-01:14:04Z (21 s) gives squash->hub [128,163] s any-pairing (width 35 s = 21 + 14),
  against wave-51's [130,273] s (width 143 s, `studies/git28-seat-claim-age-distribution-wave51b-1214.md`,
  2026-12-15), wave-50b's unquoted window (no bracket computable), and wave-47's [143,999] s
  (cited). Per-row hub READY/FIX/LANDED seconds are NIC (`burst/supervisor.py:102-106`
  `notes_of` drops the event `at`, re-read 2026-12-15), so no per-row pairing, order or
  FIX->LANDED point exists in-clone. Committer order is never hub order.
- **Middle legs stay NIC even though the train is priced.** READY-r1 -> FIX -> re-READY-r2
  instants are unavailable per row (NIC), and this clone carries no original-branch ref for
  any wave-52 row (6/6 absent, measured 2026-12-15), so neither the orig-commit leg nor an
  orig-vs-squash form-change check is priced here — the "0/6 FIX" claim is a squash-layer
  lower bound (see Limits), exactly as wave-50b's was at its freeze. Cited relay scales only,
  never assigned per row: FIX->READY 1274 s (n=13, git39 test, 2026-12-14), FIX->LANDED
  1603 s (n=4, git47 test, 2026-12-14).
- **Study form extends its zero streak on the priced cohorts.** Wave-44 (2026-12-14) priced
  0/9, wave-47 (2026-12-15) read 0/5, wave-50b train (2026-12-15) read 0/10, and wave-52
  reads 0/6 — every row a single studies file. Every evidenced FIX in the cited series sits
  on kit/carrier form (wave-7 carriers 4/4; wave-38 kit 1/2, the most recent priced non-zero,
  2026-12-14; wave-31 1/16 carrier, cited). W52 is 6/6 study-form with no kit/carrier cell,
  so its 0/6 is the study-form cell, not a wave rate.

## Findings

F1. **Wave-52 is priced at the squash layer, hub layer censored: 6/6 rows, 0/6 own-row FIX.**
The 01:13:43-01:14:04Z train (tier M) matches the brief's seats 6/6 (tier B) and sits inside a
[128,163] s any-pair bracket before the tier-B hub window; every row lands one studies file in
one commit named once in `HEAD`, first-parent `HEAD` and `--all`, and the location-scoped
marker scan evidences no FIX leg on any row. This is the measured counterpart to this seat's
wave-48 NIC declaration — same slug, opposite clone state, stated per cohort not by habit.
F2. **The marker hit count is a trap without location-scoping, and on this cohort the trap is
self-referential.** Bracket lines read 2/6 rows, either-pattern lines total 12 in those 2
files — all prose about FIX itself (git32 `e118f3e` quoting the criterion, git36 `ade2861`
quoting other rows' markers and generic definitions). Study rows whose subject is FIX quote
the marker pattern generically; scan the message and the row's own evidence location, never
the whole diff blindly. The wave-39 lesson repeats verbatim (cited).
F3. **Ceiling median 7275 s (n=6, range 2793-8399 s) is queue age, batch-set to within 20 s.**
Filing batches separate ceilings cleanly (8389.5 / 7270 / 2793 s medians, within-batch spreads
0-20 s) with 0 location-scoped markers in each; compare wave-50b's median 5485 s at the same
0/10 and wave-44's 12303 s at 0/9 (both cited) — the age scale moves 2.2x across waves, the
path evidence does not move at all. Age never classifies the path.
F4. **"0/6 FIX" is an in-clone lower bound at the squash layer, stated as such.** A hub-side
FIX that changed no visible form would leave no landed marker and no second naming commit;
with per-row hub notes NIC and no orig-branch refs in this clone (6/6 absent), that censoring
cannot be excluded here. What is claimed: no row's own squash-layer evidence opens the leg,
and the dated series shows the leg opening visibly (markers + form changes) whenever it opens
on kit/carrier form.
F5. **The verdict does not depend on any slice definition.** Under the whole-cohort read:
0/6 (median 7275 s). Under the largest-gap filing split (4480 s before git32): first 5 read
0/5 (median 7280 s), second singleton 0/1 (2793 s). Under every filing batch: 0. Only the
ceiling median moves with the split — the filing-clock point, not a path difference. The
wave-52b second-cohort slice definitions are their owners' (git38, git39 allocations, cited);
whatever slice they DECIDE, the recovery verdict on these rows is already fixed at 0
location-scoped markers in every batch. This file does not close git36's FIX->READY->LANDED
path legs, git35/git37/git38/git39 verdict facets, or any blocked-seat read; the blocked-15
HELP originals (tier B) are cited as probe context only and contribute no cell.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Price a wave's recovery only from location-scoped own-row markers + naming-commit counts on a named scope (`HEAD` / first-parent), re-checked at the quote's freeze; quote the ceiling as queue age, hub legs as any-pair brackets, and middle legs NIC — never count prose marker quotes as FIX evidence, and never censor a seat-matched train by subject-grep.** Deciding numbers: W52 0/6 location-scoped markers vs 2/6 rows with naive bracket-pattern lines (8 lines; 12 either-pattern lines, all prose in git32/git36); naming 1/row on `HEAD`, first-parent and `--all` 6/6 at HEAD `0497e03`; ceilings 2793-8399 s median 7275 s with 0 markers in every filing batch; subject-grep for `wave52` reads 0 priced on a cohort whose seat-matched train prices 6/6 (the wave-50 trap, `studies/git30-fix-landed-recovery-wave50-1214.md`, 2026-12-15). Falsifiable next wave: a landing priced FIX-evidenced from a prose quote alone, or a second first-parent naming commit with no marker, refutes the marker rule. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Name the two clocks separately and bracket, never pair: identify the carrier train by seat match + position, quote squash->hub as the any-pair bracket, and state per-row hub pairing NIC.** Deciding numbers: W52 train 01:13:43-01:14:04Z (21 s) vs hub window 01:16:12-26Z (14 s, tier B) gives bracket [128,163] s (width 35 s) — the tightest priced on this slug family against wave-51 [130,273] s and wave-47 [143,999] s (cited); per-row hub seconds NIC (`burst/supervisor.py:102-106`, re-read 2026-12-15). Any per-row FIX->LANDED point paired from these clocks is invented. | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **File wave briefs with a plain FILES path and the allocated studies form so the FIX->READY leg never opens.** Deciding numbers: W52 is 6/6 study-form at 0/6; the priced study-form cohorts in this file's series read 0/9 (wave-44, 2026-12-14), 0/5 (wave-47, 2026-12-15), 0/10 (wave-50b train, 2026-12-15) and 0/6 (wave-52) — while every evidenced FIX sits on kit/carrier form (wave-7 carriers 4/4; wave-38 kit 1/2; wave-31 1/16 carrier, all cited). W52's six plain-path studies land round-1 in one 21 s train. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **On a FIX ground, spend the round-2 form change immediately; an identical-form resubmit is priced as a repeat, not a recovery.** Deciding numbers: wave-7 4/4 and wave-31 2/2 in-window recoveries changed form; git47 form changes 7/7 PASS vs identical repeats 0/8 PASS at median interval 1622 s (n=5, 2026-12-14); dated leg scales FIX->LANDED 1603 s (n=4), FIX->READY 1274 s (n=13) stay cited per cohort, never pooled onto a priced-clean wave. No W52 row reaches this rule (0/6 opened the leg) — it prices the next FIXed row, not this cohort. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 (REJECTED) | **Infer a FIX leg, a FIX rate, or a cohort size from ceiling age, prose marker hits, subject grep, or scoped-floor subtraction alone.** Refuted on this cohort and its predecessors: W52 ceilings span 2793-8399 s (3.0x) with 0 markers at every age and batch; naive prose scan prints 2/6 FIX where location-scoping reads 0/6; `wave52` subject grep prints 0 priced where the seat-matched train prices 6/6; and on wave-48 floor subtraction printed 4 against a briefed 6-seat cohort (2026-12-15). Age, prose, grep and floors each misprice this wave in a different direction — all four are rejected as recovery evidence. | 1 | 2 | 5 | 5 | 1 | **14** |

**Winner: rule 1.** It is the only rule that survives wave-52's own records: the train prices
filings, squashes, markers and naming counts for 6/6 rows, and every one of those gauges says
round-1 clean at the squash layer while the naive marker scan, the subject grep and the
ceiling each invite a wrong decomposition. Rule 2 keeps the two clocks honest; rule 3 keeps
the leg from opening on the study form these cohorts are allocated; rule 4 chooses the
recovery form once a FIX is on a row; rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of` drops the event
  `at` (re-read 2026-12-15); no board export in this clone carries per-row READY/FIX/LANDED
  seconds. Middle legs (READY-r1 -> FIX -> re-READY-r2 -> hub LANDED) are NIC 6/6 — stated,
  never zero, never interpolated from cited relay scales (FIX->READY 1274 s n=13; FIX->LANDED
  1603 s n=4).
- **Original-branch layer is NIC 6/6.** No `refs/heads/burst/<row>` ref exists in this clone
  for any wave-52 row (measured 2026-12-15), so no orig-commit instant and no orig-vs-squash
  form-change check is priced; "0/6 FIX" is a squash-layer lower bound. A form change confined
  to the orig layer would be invisible here.
- **Censoring caveat.** "0/6 FIX" means 0/6 evidenced in-clone at the squash layer (own-row
  marker or second naming commit). A hub-side FIX leaving no landed evidence cannot be
  excluded while hub notes are NIC; the claim is a lower bound, shared with every predecessor
  in the series.
- **Prose-hit exclusion is judgement, stated.** 12 either-pattern lines in 2 landed diffs are
  excluded as method/citation quotes (git32 `e118f3e`: 3 lines quoting the criterion generically;
  git36 `ade2861`: 9 lines quoting other rows' markers and generic definitions). 0 of the 12
  lines carry their own row's id, and 0 are `## FIX answer` headings at line start. A reader
  who counts raw hits per row gets 2/6 — the location-scoped rule in ranked rule 1 is exactly
  the guard, and the exclusion is greppable in those two commits.
- **Naming-scope note.** Counts are quoted on `HEAD` ancestry and first-parent `HEAD`
  (freeze-stable). `--all` in this clone at measurement time (2026-12-15, 3,118 commits)
  includes refs landed after this row filed; re-measured under that scope every wave-52 row
  still reads 1, but the `--all` count is ref-state-sensitive in general (see the wave-50b
  predecessor, where `--all` read 1/row at its freeze) — scope is therefore named wherever a
  count is quoted, and no finding rests on `--all` alone.
- **Wave-numbering mapping is DECIDED, falsifiable.** Tier-B hub set <-> tier-M carrier train
  by seat match 6/6 + train position. Per-row hub LANDED notes pairing a different seat set to
  the 01:16:12-26Z window would break the mapping; under a subject-grep-only method the cohort
  would read 0 priced (the git30 wave-50 posture). The bracket [128,163] s and proofs-PASS
  corroboration are tier B and labelled so; the marker/naming numbers are mapping-independent
  measurements of the same 6 commits.
- **Scoped floors are lower bounds.** >=1943 with "6 new since 2026-12-15T01:12:50Z" (tier B)
  agrees with the n=6 train (tier M) and with >=1937 + 6 from wave-51 (tier B, cited), but a
  `>=` probe snapshot is not a per-row landing record; no per-row hub second is derived from
  the ladder. The probe instant itself is unscanned in the brief.
- **Small n, one train, one day, one form.** n=6, all study-form, filings 2026-12-14 to
  2026-12-15: 0/6 is a count on one landing pass, not a fleet FIX rate; filing batches of
  n=2/n=3/n=1 are points, never headlines. Cross-wave form split is a form-discipline reading,
  not a causal estimate.
- **Sibling facets unscanned here.** git35 verdict ordering, git36 FIX->READY->LANDED path
  legs, git37 verdict cluster timing, git38/git39 second-cohort verdict reads on this cohort:
  cited as sibling allocations, never duplicated, never pooled. Blocked-15 HELP originals and
  the 15-seat doubles list (tier B) are context, not wave-52 rows; zero-open overlap with both
  lists is 0/6 as relayed.
- Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill6 cycle471, allocation git32 fix-landed-recovery-wave52): 6 rows landed git at 2026-12-15T01:16:12-26Z on seats git32,35,36,37,38,39, proofs PASS; probe claimed19/todo27/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1943 (6 new since 2026-12-15T01:12:50Z); row `t_2612150122149719c5` filed 2026-12-15T01:22:14Z (tier D) | 2026-12-15 | tool (row brief) | Row set, hub window, probe mix, blocked/doubles sets, scoped floor, own filing |
| S2 | `git log` recomputed this run at HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z): wave-52 carrier train `a2009ec..5cd2387` count 6, 01:13:43-01:14:04Z (`596ae72` git37, `6dddd25` git39, `a83ba85` git38, `e118f3e` git32, `ade2861` git36, `5cd2387` git35), one studies file each, author==committer 6/6, ceilings 2793-8399 s median 7275 s (n=6); previous train tip `a2009ec` 01:00:15Z, next train start `0a77b76` 01:28:40Z; squash->hub bracket [128,163] s | 2026-12-15 | tool (git measurement) | Cohort train, ceilings, brackets, train position |
| S3 | Marker + naming scan recomputed this run (three definitions + headings + own-id lines + commit messages, at each squash; naming by `HEAD`, first-parent `HEAD`, `--all`): bracket lines git32 3 + git36 5 = 8 in 2/6 files; loose the same 8; `## FIX answer` substring the same 8 lines; either-pattern union 12 lines (git36 9); headings at line start 0/6; own-id + marker lines 0/6; 0/6 commit messages carry the bracket marker; naming 1/row on all three scopes 6/6; no `refs/heads/burst/<row>` ref for any wave-52 row (6/6 absent) | 2026-12-15 | tool (git measurement) | Scan-definition trap (F2), own-row verdicts, orig-layer NIC |
| S4 | `studies/git32-fix-landed-recovery-wave48-1214.md` (this seat, 2026-12-15): wave-48 censored at its freeze, 0/6 computable, scoped >=1901, floor-subtraction rejected (1901-1897=4 vs 6-seat cohort) | 2026-12-15 | method | Same-seat predecessor; censored form; floor trap |
| S5 | `studies/git29-fix-to-landed-wave50b-1214.md` (2026-12-15): wave-50 train 00:43:57-00:44:16Z priced 0/10 location-scoped, ceiling median 5485 s (2202-8553 s), naive 3/10 prose rows, middle legs NIC | 2026-12-15 | method | Seat-matched train method; prose-hit exclusion; predecessor ceiling scale |
| S6 | `studies/git30-fix-landed-recovery-wave50-1214.md` (2026-12-15): subject-grep censoring trap — 0 subjects priced a cohort the seat-matched train later priced 10/10 | 2026-12-15 | method | Subject-grep falsifier for the DECIDED mapping |
| S7 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15): wave-51 train 00:58:43-01:00:15Z (n=25), hub 01:02:25-01:03:16Z, scoped >=1937 (23 new since 01:02:24Z), bracket [130,273] s, zero-open ∩ blocked 8/25 | 2026-12-15 | tool (peer study) | Previous-wave anchor; scoped ladder input; bracket scale; overlap contrast |
| S8 | `studies/git4-fix-to-landed-wave47-1214.md` (2026-12-15): wave-47 0/5 own-row FIX, median filed->commit 3887 s, commit->hub bracket [143,999] s | 2026-12-15 | tool (peer study) | Clean priced predecessor; bracket range |
| S9 | `studies/git29-fix-to-landed-wave44-1214.md` (2026-12-14): wave-44 0/9 own-row FIX, ceiling median 12303 s, study-form series 0/36 through wave-44 | 2026-12-14 | tool (peer study) | Study-form zero streak; age-scale comparator |
| S10 | `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14): wave-38 1/5 evidenced (kit 1/2, study 0/3) — most recent priced non-zero wave in the series | 2026-12-14 | method | Form split; last non-zero precedent |
| S11 | `studies/git36-fix-to-landed-wave39-1214.md` (2026-12-14): location-scoped marker rule (prose quotes of another row's marker are false positives) | 2026-12-14 | method | Prose-hit exclusion rule (F2) |
| S12 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s, re-READY->LANDED 732 s, FIX->LANDED 1603 s (n=4 each); identical-form repeats 0/8 PASS at median interval 1622 s (n=5), form changes 7/7 PASS | 2026-12-14 | method | Dated FIX-leg scales; form-change rule (cited, not pooled) |
| S13 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated FIX-leg scale (cited, not pooled) |
| S14 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`); `tools/study_freshness_check.py` (only file in `tools/`, re-read 2026-12-15) | 2026-12-15 | tool | NIC boundary; FIRST-GO substitute check |
| S15 | Row-id decode method (digits 3-14 as YYMMDDHHMMSS UTC), per `tests/test_fill23_claim_to_land_1210.py` (validated 2026-12-10) | 2026-12-10 | method | Tier-D filed instants |

Dated tally: S1-S15 = 15 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool
threshold at reference date 2026-12-15. Medians, brackets, batch ages, probe rates and the
1937 + 6 = 1943 ladder step are ordinary stdlib `datetime`/`statistics` computations on the
stated rows (proven math, flagged, not counted).

## FILES

studies/git32-fix-landed-recovery-wave52-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git32-fix-landed-recovery-wave52-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave52-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave52-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing harness `opencode.json` edit (present before this row's first edit) is restored before commit and never staged.
