# git36 fix-to-landed-wave52 1214: FIX->READY->LANDED paths on the wave-52 pass — 6/6 rows priced in-clone from the 01:13:43-01:14:04Z train, 0/6 own-row FIX markers, ceiling median 7275 s, middle legs NIC per row

Study date: 2026-12-15

Slug: `git36-fix-to-landed-wave52-1214` · Seat: git36 · This row: `t_261215012217962bf2`
(SL-GOAL fill6 cycle471; row-id decode filed 2026-12-15T01:22:17Z, tier D) · Scope: of the
six rows whose landings emptied seats git32, git35, git36, git37, git38, git39 in the
wave-52 pass (tier B zero-open list at probe; tier M carrier train
2026-12-15T01:13:43-01:14:04Z, 21 s span, one single-file studies landing per seat, all
ancestors of HEAD `0497e03`; probe claimed19/todo27/blocked15; blocked15/14-seat HELP
originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42 cited, not edited; scoped landed
>=1943, 6 new since 2026-12-15T01:12:50Z), what FIX->READY->LANDED path did each row take
— did a FIX leg open at all, which legs are computable in-clone while hub
READY/FIX/LANDED seconds are not — and which single rule keeps a lead from inventing the
middle legs?

Unlike wave-39 (this seat's two-commit pass), wave-52 IS a single-commit train in-clone:
its six carrier commits are the contiguous HEAD-ancestry segment
`a2009ec..5cd2387` (rev-list count 6, tier M), each landing exactly one `studies/*.md`
file with descriptive subjects, 0 salvage subjects, and author==committer timestamps
6/6. Every row's path is priced as filed (D) -> squash (M) ceiling plus the own-row
FIX-marker scan and naming-commit count; the middle legs READY-r1 -> FIX -> re-READY-r2
and the per-row hub LANDED second remain NIC 6/6 (`burst/supervisor.py:102-106`
`notes_of` drops the event `at`, re-read 2026-12-15), and the hub window is tier B only:
2026-12-15T01:16:12-26Z for the six rows (14 s span), so commit->hub is quoted as a
bracket per row, never as an assigned instant.

Sibling overlap, cited not duplicated: git32 `fix-landed-recovery-wave52` owns recovery
classification of this pass, git35 `verdict-wave52-ordering`, git37
`verdict-cluster-timing-wave52`, git38 `verdict-wave52b-ordering` and git39
`verdict-cluster-timing-wave52b` own the verdict facets of the same cohort — none covers
the FIX->READY->LANDED path legs, none is pooled here, and no wave-52 file for any seat
exists in this clone at freeze HEAD `0497e03` (2026-12-15). Gap this file owns: the
wave-52 FIX-path pricing, the filing-batch (fill-cycle) split, and git36's own-row path
(landed file `studies/git36-fix-landed-recovery-wave44-1214.md` at `ade2861`).

FILES: studies/git36-fix-to-landed-wave52-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git36-fix-to-landed-wave52-1214.md` answering the fill6
  cycle471 git36 allocation: FIX->READY->LANDED paths wave-52. Done-when: question;
  method (row sets + time fields, bands); results table (n + medians/rates); ranked
  recipe with deciding numbers; limits/unscanned scope; >= 5 dated citations; full suite
  green; only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The four-state leg model (READY-r1 -> FIX ->
  re-READY-r2 -> LANDED with `filed->LANDED` as the measurable ceiling), the tier
  discipline (M/D/B/NIC), the own-row FIX-marker scan and the "middle legs are NIC"
  boundary come from the direct predecessors `studies/git29-fix-to-landed-wave50b-1214.md`
  (2026-12-15) and `studies/git4-fix-to-landed-wave47-1214.md` (2026-12-15); the
  location-scoped marker rule (a payload that quotes the marker is a false positive,
  scoped to the commit message / own evidence, never the whole diff) comes from this
  seat's `studies/git36-fix-to-landed-wave39-1214.md` (2026-12-14) and was re-run on
  wave-50b (2026-12-15); the dated FIX-leg scales come from
  `tests/test_git39_fix_to_ready_cycle_time_1214.py` and
  `tests/test_git47_post_fix_ready_quality_1214.py` (both 2026-12-14). Gap only this file
  fills: no file had priced wave-52's FIX paths, split its filings by fill cycle, or
  re-checked closure at a freeze 25+ commits after the train tip.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03` (tier M committer
  clock, -05:00 converted to UTC throughout) with stdlib `datetime`/`statistics` and
  `git log`: the wave-52 train is the 6 commits 01:13:43-01:14:04Z on 2026-12-15
  (`596ae72` git37, `6dddd25` git39, `a83ba85` git38, `e118f3e` git32, `ade2861` git36,
  `5cd2387` git35), the contiguous segment `a2009ec..5cd2387` (rev-list count 6), seats
  matching the brief's zero-open list 6/6, each touching exactly one `studies/*.md`
  file (+189 to +464 lines), each an ancestor of HEAD, author==committer timestamps
  6/6, each row id named by exactly 1 commit in `--all`, on first-parent `main`, and in
  `HEAD`; own-row FIX-marker scan of commit message + landed diff (location-scoped)
  finds 0/6 (8 `[burst_lander round` lines and 12 either-pattern lines, all prose method
  quotes in the 2 FIX-subject payloads, none carrying its own row id, none a
  `## FIX answer` heading at line start). Row filings decoded from row-id
  first-12-digits (tier D); ceilings filed->squash recomputed this run, median 7275 s
  (n=6, range 2793-8399 s). Brief facts (tier B): zero-open seats, hub LANDED window
  2026-12-15T01:16:12-26Z with proofs PASS, probe claimed19/todo27/blocked15, doubles
  git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42, blocked15 HELP originals, scoped landed
  >=1943 (6 new since 2026-12-15T01:12:50Z). Per-row hub READY/FIX/LANDED seconds are
  NIC (`notes_of` drops the event `at`, re-read 2026-12-15; no branch/board export in
  this clone carries them).
- **PLAN:** (1) identify the wave-52 train in HEAD ancestry by seat match + position
  between the previous train tip `a2009ec` (2026-12-15T01:00:15Z, 808 s before the
  train's first commit) and the next train start `0a77b76` (2026-12-15T01:28:40Z, 876 s
  after the wave-52 tip) (tier M+B); (2) decode filings, compute ceilings and the
  commit->hub bracket from the tier-B hub window; (3) own-row FIX-marker scan (message
  + diff, location-scoped, three definitions) and naming-commit counts at this freeze;
  (4) band by filing batch / fill cycle and by payload subject; (5) score the ranked
  recipe with deciding numbers against the dated predecessor series (wave-39 this seat,
  wave-44, wave-47, wave-50b); (6) state limits/unscanned scope (hub seconds NIC,
  per-row hub instant unassignable, scoped-floor delta); (7) checker sub-agent runs the
  brief CHECK, the freshness tool and the full suite; (8) commit only this file by
  explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method
  (row sets + time fields + bands) present; results table with n + medians/rates;
  ranked recipe with deciding numbers and a named winner; limits/unscanned scope stated
  (middle legs NIC, no invented leg); freshness exit 0 at reference 2026-12-15; only
  this file in the committed diff; full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check;
that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only,
re-verified 2026-12-15). The house substitute used here and by the sibling 1214 studies
is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is
claimed. No production code is added by this row (one study file), so there is no new
function to test-first; the brief CHECK + freshness tool + full suite are the tests.

## Question

For the wave-52 cohort — the 6 rows landed in the 2026-12-15T01:13:43-01:14:04Z train on
seats git32, git35, git36, git37, git38, git39, hub LANDED 2026-12-15T01:16:12-26Z
(tier B, proofs PASS; tier M commits matching the tier-B zero-open list exactly) — what
FIX->READY->LANDED path did each row take: which rows opened a FIX leg at all, what legs
are computable in-clone when hub READY/FIX/LANDED seconds are not in this clone, and
what should a lead quote instead of reconstructing the middle legs?

One-line answer: **wave-52 priced in-clone: 6/6 rows land round-1 clean — 0/6 carry an
own-row FIX marker (message or location-scoped diff scan) or a second naming commit,
each lands as exactly one single-file studies commit with a descriptive subject and no
salvage form, and the computable path per row is filed (D) -> squash (M) -> hub window
(B) with ceiling range 2793-8399 s, median 7275 s (n=6, 121.3 min) and commit->hub
bracket [128,163] s; the middle legs (READY-r1 -> FIX -> re-READY-r2 -> per-row hub
LANDED) are NIC 6/6 and are never quoted as zero. The naive marker scan finds
`[burst_lander round` lines in 2 of 6 diffs (git32: 3 lines, git36: 5 lines; 12
either-pattern lines total) — all are prose method quotes in the two FIX-subject
payloads, none carries its own row id and none is a `## FIX answer` heading at line
start, so location-scoping removes all 12 and the naive scan would misprice 2/6 = 33%
of this wave as recoveries. Wave-52 extends the dated study-form series on the same
form: wave-39 read 0/4 (2026-12-14), wave-47 read 0/5 and wave-50b read 0/10
(2026-12-15) — while every evidenced FIX in the cited series sits on kit/carrier form.
DECIDED: price a wave's FIX path only from location-scoped own-row markers +
naming-commit closure re-checked at the quote's freeze, quote the ceiling as queue age
bracketed to the hub window, and state middle legs as NIC — never an invented
FIX->READY->LANDED decomposition (ranked rule 1).**

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository
> and their own agents, and a lead agent plans, hands out, checks and lands work without a
> person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read
> 2026-12-15 (quoted in `studies/git36-fix-to-landed-wave39-1214.md:111-114`, 2026-12-14).

This study serves that goal through the leader's path-reading rule: a leader who cannot
tell a first-try landing from a recovery misprices both the wait and the rework, and a
leader whose rework detector fires on a study that merely mentions the marker routes
work that never happened.

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D =
row-id decode, B = brief/hub relayed, NIC = not in clone):

- **Freeze (tier M):** HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 =
  2026-12-15T01:43:42Z), 25 commits after the wave-52 train tip `5cd2387`. Committer
  offsets in this clone are -05:00; all git times below are converted to UTC first (the
  -05:00 trap is owned by `studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14).
  Commit times are never relabelled as hub times.
- **Set W52 — the wave-52 landed cohort (tier M train + tier B seat/hub corroboration,
  n=6 rows / 6 seats, 2026-12-14 to 2026-12-15):** the 6-commit train
  01:13:43-01:14:04Z (21 s span) — git37 `596ae72`, git39 `6dddd25`, git38 `a83ba85`,
  git32 `e118f3e`, git36 `ade2861`, git35 `5cd2387` — the contiguous segment
  `a2009ec..5cd2387` (rev-list count 6; parent of `596ae72` is `a2009ec`), each landing
  exactly one `studies/*.md` file, all 6 ancestors of HEAD, author==committer
  timestamps 6/6, each row id named by exactly 1 commit in `git log --all`, 1 on
  first-parent `main`, and 1 in `HEAD`, 0 refs naming any cohort row id, 0 unreachable
  objects (`git fsck`). Identification: this train sits between the previous train tip
  `a2009ec` (2026-12-15T01:00:15Z, 808 s before) and the next train start `0a77b76`
  (2026-12-15T01:28:40Z, 876 s after), and its seats match the cycle471 brief's
  zero-open list (git32,35,36,37,38,39) 6/6 (tier B). Context from the same probe
  (tier B): claimed19/todo27/blocked15; doubles
  git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42; blocked15/14-seat HELP originals
  git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (cited, never edited, never counted as
  wave-52 landings); scoped landed >=1943 (6 new since 2026-12-15T01:12:50Z). Time
  fields — `t(filed)` row-id decode (D), `t(squash)` committer clock (M), `t(hub
  LANDED)` tier-B window 2026-12-15T01:16:12-26Z only, `t(FIX)`, `t(re-READY)` — the
  last two unavailable per row (NIC). This row itself, `t_261215012217962bf2` filed
  2026-12-15T01:22:17Z (D), is a post-train fill and is not part of W52. Git36's own
  wave-52 row is `t_261214231241be4854` (filed 2026-12-14T23:12:41Z, D; landed file
  `studies/git36-fix-landed-recovery-wave44-1214.md` at `ade2861`) — a point cell in
  the 23:12 filing batch below, quoted as such, never a headline.
- **Own-row FIX scan (tier M, three definitions + location scope):** for each landed
  file at its squash commit, count (a) lines containing `[burst_lander round`, (b)
  lines containing the loose substring `burst_lander round`, (c) lines containing
  `## FIX answer` anywhere, (d) added lines starting with the heading `## FIX answer`,
  and (e) lines carrying the row's own id together with a marker; plus a scan of each
  commit message for the bracket marker. A row counts as FIX-evidenced only if its own
  landing commit message quotes `[burst_lander round N]`, or its landed diff carries
  its own round marker / FIX-answer heading for its own row — prose citations of
  another row's marker and generic method quotes do not count (the wave-39 lesson,
  `studies/git36-fix-to-landed-wave39-1214.md`, 2026-12-14). Falsifier: a second
  naming commit for the row id (`--all`, first-parent, or HEAD), or a test file naming
  the row id (READY-PATCH pin; measured 0/6 this run).
- **Set P — dated predecessor cohorts (cited, never pooled with W52):** wave-39 (4 rows,
  two-commit carriers; 0/4 recoveries, 1/4 salvage, carrier->merge median 197 s,
  merge->hub 165-166 s order-preserved, bracket 158-174 s, ceiling median 171.36 min,
  `studies/git36-fix-to-landed-wave39-1214.md`, 2026-12-14); wave-47 (n=5, hub window
  2026-12-15T00:01:17-26Z, 0/5 own-row FIX, median filed->commit 3887 s, commit->hub
  bracket [143,999] s, `studies/git4-fix-to-landed-wave47-1214.md`, 2026-12-15);
  wave-50b (n=10, train 2026-12-15T00:43:57-00:44:16Z, 0/10 own-row FIX, ceiling median
  5485 s, naive scan false-positive 3/10, `studies/git29-fix-to-landed-wave50b-1214.md`,
  2026-12-15); wave-44 (9 rows, 0/9, ceiling median 12303 s, study-form series 0/36
  through wave-44, same source). Wave-49b cited bracket [128,184] s
  (`studies/git12-claimed-to-land-cycle-time-wave49b-1214.md`, 2026-12-15, via
  wave-50b).
- **Set C — dated leg scales (method, cited, never interpolated onto W52):** FIX->READY
  outside-FILES band 548 s (n=6), P13 median 1274 s (n=13, 308-10262),
  main-conflict band 1597.5 s (n=4, 1241-2064)
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14); FIX->re-READY
  911 s, re-READY->LANDED 732 s, FIX->LANDED 1603 s (n=4 each); identical-form repeats
  0/8 PASS at median interval 1622 s (n=5) vs form changes 7/7 PASS
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14).
- **Bands.** Delivery/payload form (FIX-subject study vs verdict/cluster study — W52 is
  6/6 studies `.md`); filing batch / fill cycle (cycle458 pair filed 22:54:05-06Z on
  2026-12-14 / cycle460 triple filed 23:12:41-45Z / cycle466 singleton filed 00:27:25Z
  on 2026-12-15; inter-batch filing gaps 1115 s and 880 s); own-row FIX marker present
  vs none-evidenced (location-scoped); scan definition (bracket vs loose vs either vs
  location-scoped). Every rate states its denominator; a band with n < 5 is a count or
  a point, never a headline.

## Results (n + medians/rates)

### Table 1 — the wave-52 cohort, row by row (tier M/D/B; committer clock `%cI`, -05:00 converted)

| # | Seat | Row id | Filed (D) | Squash @ commit (M) | filed->squash | commit->hub LANDED bracket (B) | filed->hub bracket | Payload (+lines) | Own-row FIX marker |
|---|---|---|---|---|---:|---|---|---|---|
| 1 | git35 | `t_261214225405cc1633` | 2026-12-14 22:54:05Z | `5cd2387` 2026-12-15T01:14:04Z | 8399 s | [128,142] s | [8527,8541] s | `studies/git35-verdict-wave43-ordering-1214.md`, +464 | none (0 bracket lines) |
| 2 | git39 | `t_261214225406c17527` | 22:54:06Z | `6dddd25` 01:13:46Z | 8380 s | [146,160] s | [8526,8540] s | `studies/git39-verdict-cluster-timing-wave43-1214.md`, +213 | none (0) |
| 3 | git36 | `t_261214231241be4854` | 23:12:41Z | `ade2861` 01:14:01Z | 7280 s | [131,145] s | [7411,7425] s | `studies/git36-fix-landed-recovery-wave44-1214.md`, +321 | none (5 bracket / 9 either lines, scoped out) |
| 4 | git37 | `t_261214231243ec37b8` | 23:12:43Z | `596ae72` 01:13:43Z | 7260 s | [149,163] s | [7409,7423] s | `studies/git37-verdict-cluster-timing-wave44-1214.md`, +189 | none (0) |
| 5 | git38 | `t_261214231245a70338` | 23:12:45Z | `a83ba85` 01:13:55Z | 7270 s | [137,151] s | [7407,7421] s | `studies/git38-verdict-wave44-ordering-1214.md`, +201 | none (0) |
| 6 | git32 | `t_261215002725fdb247` | 2026-12-15 00:27:25Z | `e118f3e` 01:13:58Z | 2793 s | [134,148] s | [2927,2941] s | `studies/git32-fix-landed-recovery-wave48-1214.md`, +335 | none (3 bracket / 3 either lines, scoped out) |

commit->hub bracket = [hub window start − commit, hub window end − commit] over the
tier-B window 2026-12-15T01:16:12-26Z; filed->hub = filed->squash + that bracket.
Payload insertions: 189-464, median 267 (sorted 189, 201, 213, 321, 335, 464).
Form census (n=6): 6/6 study `.md` payloads, 6/6 descriptive subjects ("SL-GOAL study
gitXX ... (burst agent gitXX, row <id>)"), 0/6 salvage subjects ("left these changes
uncommitted"), 0/6 test carriers, 0/6 READY-PATCH pins (no file in `tests/` names any
cohort row id).

### Table 2 — path census and marker protocol, marker scoped by location (n=6; measured this run)

| Measure | Value | Reading |
|---|---|---|
| Rows named by exactly one commit (`--all` / first-parent main / HEAD) | 6/6 = 1/1/1 each | one-commit identity; no separate branch carrier or merge commit on wave-52 |
| Refs naming a cohort row id (`for-each-ref`) | 0/6 | no branch tip survives in-clone to price a carrier->merge leg |
| Unreachable commit objects (`git fsck`) | 0 | nothing hidden |
| Lander round-1 marker in the commit **message** | 0/6 | no quoted round-1 FIX ground in any message |
| Marker string present in **payload prose** (`[burst_lander round`) | 2/6 carriers, 8 lines (git32: 3, git36: 5) | the grep-level false positive: both are FIX-subject studies describing the protocol |
| Either-pattern lines (`burst_lander round` or `## FIX answer` anywhere) | 12 lines in the same 2/6 files (git32: 3, git36: 9) | all prose method/subject quotes |
| `## FIX answer` heading at line start (added lines) | 0/6 | no own-row FIX-answer section |
| Lines carrying own row id + a marker | 0/6 (of 12 either-pattern lines) | location scope removes every hit |
| Test files naming a cohort row id (READY-PATCH pin) | 0/6 | no pin |
| **Evidenced FIX recoveries** | **0/6 = 0%** | Set R52 empty by measurement |
| **Landing-time salvage carries** | **0/6 = 0%** | 0 salvage subjects (wave-39 read 1/4) |
| First-try paths (READY -> LANDED, no FIX leg evidenced) | 6/6 = 100% | Set N52 |

### Table 3 — legs, bands and pass structure (tier M/D/B)

| Measure | Value |
|---|---|
| filed -> squash (s) | 2793, 7260, 7270, 7280, 8380, 8399 |
| Median filed -> squash | **7275 s = 121.25 min** (range 2793-8399 s, spread 5606 s, max/min 3.01x) |
| commit -> hub LANDED, unordered bracket (any pairing) | [128, 163] s |
| commit -> hub LANDED, order-preserved endpoints | 149 s (earliest↔earliest) and 142 s (latest↔latest) |
| filed -> hub LANDED midpoints | 2934, 7414, 7416, 7418, 8533, 8534 s — median 7417 s |
| Train span (M) | 21 s, 01:13:43-01:14:04Z (2026-12-15) |
| Hub LANDED window (B) | 14 s span, 01:16:12-01:16:26Z |
| Neighbour trains (M) | previous tip `a2009ec` 808 s before; next start `0a77b76` 876 s after |
| Commit order vs ceiling | git37 (7260), git39 (8380), git38 (7270), git32 (2793), git36 (7280), git35 (8399) — neither filed order (git35, git39, git36, git37, git38, git32) nor ceiling order; the oldest row (git35) commits last, the newest (git32) 4th |

| Band | n | Median filed->squash | Range | Naive bracket rows | Own-row FIX evidenced (scoped) | Naming commits |
|---|---:|---:|---|---:|---:|---:|
| Wave-52 cohort (all 6 seats) | 6 | **7275 s** | 2793-8399 s | 2/6 | **0/6 = 0%** | 1/1/1 each, 6/6 |
| Filed 22:54Z batch — fill15 cycle458 (git35, git39) | 2 | 8389.5 s | 8380-8399 s | 0/2 | 0/2 | 2/2 |
| Filed 23:12Z batch — fill9 cycle460 (git36, git37, git38) | 3 | 7270 s | 7260-7280 s | 1/3 | 0/3 | 3/3 |
| Filed 00:27Z singleton — fill6 cycle466 (git32) | 1 | 2793 s | — | 1/1 | 0/1 | 1/1 |
| FIX-subject payloads (git32, git36) | 2 | 5036.5 s | 2793-7280 s | 2/2 | 0/2 | 2/2 |
| Verdict/cluster payloads (git35, git37, git38, git39) | 4 | 7825 s | 7270-8399 s | 0/4 | 0/4 | 4/4 |
| Wave-47 (cited, 2026-12-15) | 5 | 3887 s filed->commit | 1316-15427 s | — | 0/5 | 2/2/2/2/1 (`--all`) |
| Wave-50b (cited, 2026-12-15) | 10 | 5485 s | 2202-8553 s | 3/10 rows | 0/10 | 1 each, 10/10 |

Deciding numbers:

- **Zero evidenced FIX legs in wave-52.** 0/6 own-row markers under the
  location-scoped scan (commit message and diff), 0/6 second naming commits, 0/6
  READY-PATCH pins, 0 unreachable objects, 6/6 single-commit single-file landings,
  6/6 author==committer clocks. Re-checked at a freeze 25 commits after the train tip
  (HEAD `0497e03`, 2026-12-15T01:43:42Z).
- **The naive scan's false-positive rate is concentrated on FIX-subject studies:**
  bracket lines read 2/6 rows (git32: 3 lines, git36: 5 lines — 8 lines), loose
  substring reads the same 2/6 (8 lines), either-pattern reads 12 lines in the same
  2/6 files — and those 2/6 are exactly the 2/2 payloads whose subject is FIX
  recovery (`git32-fix-landed-recovery-wave48`, `git36-fix-landed-recovery-wave44`),
  while the 4 verdict/cluster payloads read 0/4 under every definition. Counting
  rows blindly by any string prints a false 2/6 = 33% FIX rate on a cohort whose
  rows never opened the leg in-clone; location-scoping removes all 12 lines (0
  carry their own row id, 0 are `## FIX answer` headings at line start).
- **Ceiling is filing-batch age, not rework.** Ceiling medians fall monotonically
  with filing recency across the three batches (8389.5 s / 7270 s / 2793 s) while
  the scoped marker count is constant 0 in every batch. Inside batches the ceiling
  spread is 19-20 s (22:54Z pair filed 1 s apart, commits 18 s apart; 23:12Z triple
  filed within 4 s, ceilings 7260-7280 s) — essentially the whole 5606 s cohort
  spread is between-batch filing age. The oldest row (git35, 8399 s) and the newest
  (git32, 2793 s) differ 3.01x in ceiling with zero difference in evidenced path.
- **Wave-52 reverts to the single-commit landing form.** Unlike wave-39 (separate
  branch carrier + main merge per row, 1/4 salvage, carrier->merge legs 157-468 s),
  wave-52 has 1 naming commit per row on `--all`, first-parent and HEAD alike, 0
  surviving refs, 0 salvage subjects — there is no carrier->merge leg to price, so
  the path is filed (D) -> squash (M) -> hub window (B), three clocks, not four.
- **The hub bracket sits at the low end of the family.** Order-preserved endpoints
  are 149 s and 142 s; the any-pairing bracket is [128,163] s — inside wave-49b's
  cited [128,184] s and overlapping wave-39's 157-188 s union only at 157-163 s.
  Per-row brackets [128,142] s (git35) to [149,163] s (git37) are quoted per row;
  no per-row hub instant inside the 14 s window is assignable, and commit order is
  never hub order.

## Findings

F1. **Wave-52 is a zero-recovery wave: 0/6 rows carry any evidenced FIX marker, so
6/6 rows took a first-try path — and the form is single-commit, not wave-39's
two-commit form.** The location-scoped protocol gives 0/6 marker quotes in commit
messages, 0/12 either-pattern lines carrying their own row id, 0/6 `## FIX answer`
headings, 0/6 READY-PATCH pins, 1 naming commit per row on every ref view measured,
0 refs, 0 unreachable objects, 0 salvage subjects. The four-state recovery path still
exists in the machinery (wave-7's 4/15, `studies/git46-fix-to-landed-wave7-1214.md`,
2026-12-14, via wave-39) and was unused in this pass. The dated study-form series
extends: wave-39 0/4 (2026-12-14) -> wave-47 0/5 (2026-12-15) -> wave-50b 0/10
(2026-12-15) -> wave-52 0/6 (2026-12-15), every row a single studies file.

F2. **The marker protocol's false-positive mode fires on exactly the FIX-subject
studies: 2/6 of this wave, 2/2 of that band.** git32's and git36's carriers contain
the bracket string 3x and 5x — every occurrence inside payload prose describing the
protocol itself (criterion quote, scan-result tables, ranked-rule text), none in its
message, none with its own row id. A grep-level rework detector scores both rows
recoveries and misprices 33% of wave-52; the 4 verdict/cluster payloads score 0
under the same grep, so the detector's error is predictable from the payload's
subject alone. This is the wave-39/wave-50b lesson repeating on this seat's own row:
the marker must be scoped to the message or the row's own evidence location before
it counts (S07 shape: a detector that fails on a real case needs a check, not a
sentence).

F3. **Ceiling median 7275 s (n=6, range 2793-8399 s) is queue age, batch-set to
within 20 s.** Filing batches separate ceilings cleanly (8389.5 / 7270 / 2793 s
medians; within-batch spreads 0-20 s) with 0 scoped markers in each; compare
wave-47's median 3887 s and wave-50b's 5485 s at the same 0-count — the age scale
moves between waves, the path evidence does not move at all. Age never classifies
the path.

F4. **The pass is a release, not a rework lane.** A 21 s train (and a 14 s hub
window) absorbs a 5606 s ceiling spread (3.01x); commit order is neither filed
order nor ceiling order (the 8399 s oldest row commits last, the 2793 s newest row
4th). Same absorption property as wave-30's 22 s pass, wave-39's 8 s merge span and
wave-50b's 19 s train — cited, not pooled.

F5. **Anchor a wave by its hub window plus its seat set, never by its label or its
payloads' slugs.** "wave-52" in this row's brief is the 2026-12-15T01:16:12-26Z
pass on seats git32,35,36,37,38,39; the six payloads carry earlier waves' names
(wave43 x2, wave44 x3, wave48 x1) because they are studies *of* those waves landing
*in* this pass. Reading the payload slug as the pass label misdates the cohort by
up to 9 waves. The sibling wave-52 allocations (git32 recovery, git35/git37/git38/
git39 verdict facets) are other facets of the same pass, cited gap-only.

## Ranked recipe (scored; winner first = do first; ties break on G)

Criteria (stated before scoring, same scheme as the predecessor studies): **G** =
moves the goal (passing + gain, C6); **M** = measurable next wave; **D** = decidable
from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat
(S02). Scores 1-5, total /25.

| Rank | Rule | G | M | D | C | N | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Price a wave's FIX path only from location-scoped own-row markers + naming-commit closure re-checked at the quote's freeze; quote the ceiling as queue age bracketed to the hub window, and state middle legs NIC 6/6 — never invent a FIX->READY->LANDED decomposition or count prose marker quotes as FIX evidence.** Deciding numbers: wave-52 0/6 location-scoped markers vs 2/6 rows with naive bracket-pattern lines (8 lines; 12 either-pattern lines, all prose in the 2 FIX-subject payloads git32/git36); 6/6 rows naming-count 1 in `--all`, first-parent and HEAD at a freeze 25 commits after the train tip; ceilings 2793-8399 s median 7275 s with 0 markers in every filing batch; commit->hub bracket [128,163] s. Falsifiable next wave: a landing priced FIX-evidenced from a prose quote alone, or a second naming commit with no marker, refutes the marker rule. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **File wave briefs with a plain FILES path and the allocated studies form so the FIX->READY leg never opens.** Deciding numbers: wave-52 is 6/6 study-form at 0/6 scoped FIX; the priced study-form cohorts in this file's series read 0/4 (wave-39, 2026-12-14), 0/5 (wave-47, 2026-12-15) and 0/10 (wave-50b, 2026-12-15) — while every evidenced FIX sits on kit/carrier form (wave-7 carriers 4/4; wave-31 1/16 carrier, cited via wave-50b). All six plain-path studies here land round-1 in one 21 s train. | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Bracket the hub window from the train endpoints and quote per-row brackets; never assign a per-row hub instant or read commit order as hub order.** Deciding numbers: any-pairing bracket [128,163] s, order-preserved endpoints 149 s / 142 s, per-row brackets [128,142] s to [149,163] s over a 14 s hub window; commit order (git37, git39, git38, git32, git36, git35) is neither filed order nor ceiling order on n=6. Inside wave-49b's cited [128,184] s; overlaps wave-39's 157-188 s union only at 157-163 s. | 4 | 5 | 5 | 4 | 3 | **21** |
| 4 | **Anchor a wave id by hub window + seat set, never by the label or the payload slugs; state the scan definition, the slice definition and both denominators whenever a marker count or a cohort median is quoted.** Deciding numbers: the wave-52 payloads are named wave43/wave44/wave48 and land in the 01:16:12Z pass; on this cohort the same six files read 2/6 rows (bracket or loose pattern) vs 0/6 location-scoped, and the same six rows read median 7275 s as one cohort, 8389.5 s / 7270 s / 2793 s by filing batch — a naked count, label or median misprices the cohort by construction (2026-12-15). | 3 | 5 | 5 | 4 | 4 | **21** |
| 5 (REJECTED) | **Infer a FIX (or a recovery) from the marker string appearing anywhere in the diff, from ceiling age, or from payload size.** Against: 2/6 wave-52 carriers contain the string in prose with 0/6 in any message and 0/6 on their own row id (F2); the 8399 s oldest row is a clean first-try and the 2793 s newest row is a clean first-try (F3); the +464-line payload (git35) and the +189-line payload (git37) are both first-try with 0 marker lines. Refuted on this cohort's own numbers. | 1 | 2 | 3 | 3 | 1 | **10** |

Arithmetic (G,M,D,C,N weights equal): rule 1 = 5+5+5+5+4 = 24; rule 2 = 4+5+5+4+4
= 22; rule 3 = 4+5+5+4+3 = 21; rule 4 = 3+5+5+4+4 = 21 (rule 3 ranks above rule 4
on the G tie-break); rule 5 = 1+2+3+3+1 = 10.

**Winner: rule 1.** It is the only rule that survives wave-52's own records: the
train prices filings, squashes, markers and naming counts for 6/6 rows, and every
one of those gauges says round-1 clean while the naive marker scan and the ceiling
both invite a wrong decomposition. Rule 2 keeps the leg from opening on the study
form these cohorts are allocated; rules 3-4 instrument and bound it; rule 5 is the
error this facet exists to stop.

### First executable step (this wake, no code change)

This row's one-line answer carries the DECIDED line for rule 1 (H05). The next
wave's path read should record, per landing: row id, filed (D), squash sha + time,
filed->squash ceiling, marker flags **scoped** (message quote y/n, payload-prose
quote y/n with line counts per definition, own-id+marker lines, `## FIX answer`
headings, READY-PATCH test y/n), naming commits (`--all` / first-parent / HEAD),
surviving refs, unreachable objects, and the hub window minus the train span. A
second seat can then re-run the same table without re-deriving the scoping rule.

### Measurable check (falsifier for the next wave)

Run the same location-scoped protocol on the next landing wave and record per row:
naming commits y/n per view, marker in message y/n, marker in payload prose y/n
(bracket / loose / either counts), own-id+marker lines, `## FIX answer` headings,
READY-PATCH test y/n, filed->squash ceiling, commit->hub bracket. Rule 1 predicts:
(a) a row is counted a recovery only when the marker is in the message or a lander
note — no own-row marker, no recovery, whatever the diff contains; (b) the
commit->hub any-pairing bracket stays inside the family envelope ([128,184] s
wave-49b cited; wave-52 [128,163] s); (c) ceilings remain batch-set queue age with
0 scoped markers at every age.

Three falsifiers: (a) a hub-side FIX note names one of the six rows — the protocol
under-counts, and the fix is the hub-side note (authoritative; NIC in-clone is the
boundary, not a claim of no-FIX); (b) the commit->hub bracket leaves [128,184] s —
the clock model is wrong and the train must be re-matched; (c) a second commit
naming a wave-52 row id appears, or a branch tip lands at a cohort row — the
one-commit identity check makes it visible immediately.

## Limits / unscanned scope

- **Every hub-side READY/FIX/re-READY second is NIC, wave-52 included.** Hub note
  seconds are not in this clone: `burst/supervisor.py:102-106` `notes_of` keeps only
  `by` and `note` and drops the event `at` (verbatim re-read 2026-12-15), and no
  board export or local event log exists in this clone (no `.superleader/` data;
  0 `*.jsonl`/`*.sqlite*` in `git log --all`). So L1/L2/L3 are NIC for 6/6 rows and
  the "0/6 recoveries" reading is an in-clone marker count, never a count of FIX
  events.
- **0/6 markers is not 0 FIX events.** A FIX whose round-1 artifact was never
  committed (no message marker, no carrier test) is invisible in-clone; only
  hub-side notes would see it. The honest reading is "no evidenced recovery",
  never "no FIX occurred".
- **The hub LANDED window is tier B from this row's brief and per-row instants are
  unassignable.** The 14 s window brackets all six rows; unordered, the
  commit->hub bracket is [128,163] s; order-preserved endpoints are 149 s / 142 s.
  Commit order is never hub order, so no per-row hub offset is quoted beyond its
  bracket.
- **Branch legs are unobservable in this clone.** 0 refs name any cohort row id and
  each row names exactly 1 commit on `--all`; a branch carrier that was deleted
  after squashing would leave no separate leg to price. The one-commit identity,
  the 0 unreachable objects and the 0 salvage subjects bound this: any second
  round that reached git would name the row twice.
- **The "wave-52" label is brief-assigned and collides with payload slugs.** This
  row's wave-52 is the 2026-12-15T01:16:12-26Z pass (this row's brief); the six
  payloads are studies of waves 43/44/48. The two are never mixed: payload wave
  numbers name cited content, never the cohort.
- **Prose-hit exclusion is judgement, stated.** 12 either-pattern lines in 2 landed
  diffs are excluded as method/subject quotes (git32 `e118f3e`: 3 lines — criterion
  quote, scan-table row, ranked-rule text; git36 `ade2861`: 9 either-pattern / 5
  bracket lines — protocol description, scan-result prose, ranked-rule text). 0 of
  the 12 lines carry their own row's id, and 0 are `## FIX answer` headings at line
  start. A reader who counts raw hits per row gets 2/6 — the location-scoped rule
  in ranked rule 1 is exactly the guard, and the exclusion is greppable in those
  two commits.
- **Scoped-floor delta unscanned.** The brief's scoped floor is >=1943 (6 new since
  2026-12-15T01:12:50Z). A `>=` probe snapshot at a different instant/filter is not
  a wave-52 landing count; the priced cohort here is the in-clone train (n=6,
  seats 6/6 vs zero-open), and any floor-vs-train delta is unscanned — not
  reconciled by inventing rows.
- **n=6 on one pass, one date, one form.** Bands are counts, not rates; the
  cycle458 batch holds 2 rows, the cycle466 singleton 1. Cross-wave rows in
  Table 3 are separately-filed cohorts and pool no rate. Seats outside the 6,
  non-git seats, and engine/bot rows are unscanned. Sibling wave-52 facets
  (git32 recovery classification, git35/git37/git38/git39 verdict reads) are in
  flight with no wave-52 file in this clone at freeze — cited as allocations,
  never duplicated, never pooled.
- **Payload fate measured at HEAD only.** 6/6 wave-52 payloads are present at HEAD
  (each is its squash commit's sole file); a later consumption commit would not
  change the path census but would change Table 1's payload column.
- **Study only.** This row changes no other file, edits no blocked row, and owns
  no engine/bot behaviour; no keys, tokens or account ids appear here.

## Dated sources (all accessed/read on the study date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (read this run): tool/model/API
sources within 60 days of 2026-12-15; method sources within 2 years; proven math
flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill6 cycle471 brief (row `t_261215012217962bf2`): 6 rows landed git at 2026-12-15T01:16:12-26Z (seats git32,35,36,37,38,39; proofs PASS); probe claimed19/todo27/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git32,35,36,37,38,39; blocked15/14-seat HELP originals; scoped landed >=1943 (6 new since 2026-12-15T01:12:50Z); sibling allocations git32/git35/git37/git38/git39-wave52 | 2026-12-15 | data (0d) | Cohort seats, hub window, probe mix, blocked set, scoped floor, sibling boundary |
| S2 | `git log`/`git show`/`git rev-list`/`git for-each-ref`/`git fsck` measured this run at HEAD `0497e03` (committer 2026-12-15T01:43:42Z, `%cI` -05:00 converted): train `596ae72` `6dddd25` `a83ba85` `e118f3e` `ade2861` `5cd2387` at 01:13:43-01:14:04Z, segment `a2009ec..5cd2387` count 6, one studies file each (+189..+464), author==committer 6/6, naming counts 1/1/1 (`--all`, first-parent main, HEAD), 0 refs, 0 unreachable, 0 salvage subjects, previous tip `a2009ec` 01:00:15Z, next start `0a77b76` 01:28:40Z, ceilings 2793-8399 s median 7275 s (n=6) | 2026-12-15 | tool (git measurement) | Tables 1-3, F1, F3, F4 |
| S3 | Marker scan recomputed this run (three definitions + headings + own-id lines + commit messages + tests grep, at each squash): bracket lines git32 3 + git36 5 = 8 in 2/6 files; loose adds 0 lines (8); either-pattern lines 12 in the same 2 files (git32: 3, git36: 9); `## FIX answer` headings at line start 0/6; lines carrying own row id with a marker 0/6; 0/6 commit messages carry the bracket marker; 0/6 row ids named in `tests/` | 2026-12-15 | tool (git measurement) | Scan-definition trap (F2), own-row verdicts |
| S4 | `studies/git29-fix-to-landed-wave50b-1214.md` (2026-12-15): wave-50b 0/10 own-row FIX, ceiling median 5485 s, naive scan false-positive 3/10, wave-44 series 0/36, wave-49b bracket [128,184] s via S7 | 2026-12-15 | tool (peer study) | Direct predecessor form, series extension, bracket envelope |
| S5 | `studies/git4-fix-to-landed-wave47-1214.md` (2026-12-15): wave-47 hub window 2026-12-15T00:01:17-26Z, 0/5 own-row FIX, median filed->commit 3887 s, commit->hub bracket [143,999] s | 2026-12-15 | tool (peer study) | Previous dated cohort, bracket scale |
| S6 | `studies/git36-fix-to-landed-wave39-1214.md` (this seat, 2026-12-14): location-scoped marker rule (payload prose quotes are false positives), two-commit form 0/4 recoveries with 1/4 salvage, carrier->merge median 197 s, merge->hub 165-166 s, board-goal quote at lines 111-114 | 2026-12-14 | method (peer study) | Prose-hit exclusion rule (F2), form contrast (F1) |
| S7 | `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (2026-12-15, via S4): b-slice definition (zero-open-at-probe slice), wave-49 train, commit->hub bracket [128,184] s | 2026-12-15 | method | Bracket envelope, slice precedent |
| S8 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY outside-FILES band 548 s (n=6), P13 median 1274 s (n=13, 308-10262) | 2026-12-14 | method | Dated FIX-leg scale (cited, not pooled) |
| S9 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s, FIX->LANDED 1603 s (n=4 each); identical-form repeats 0/8 PASS at median interval 1622 s (n=5), form changes 7/7 PASS | 2026-12-14 | method | Form-change split, recovery-ground rule |
| S10 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`; re-read 2026-12-15) with no board export in this clone (0 `*.jsonl`/`*.sqlite*` in `git log --all`); `tools/study_freshness_check.py` (only file in `tools/`, re-read 2026-12-15) | 2026-12-15 | tool | NIC boundary, FIRST-GO substitute check |
| S11 | Row-id decode method (first 12 digits as YYMMDDHHMMSS UTC), per `tests/test_fill23_claim_to_land_1210.py` (2026-12-10, via S5) | 2026-12-10 | method | Tier-D filed instants |
| S12 | `docs/MASTER_GOAL.md:3-5` (board's own goal, quoted above; read 2026-12-15) | 2026-12-15 | data | Goal quote (C13) |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, inside the
60-day tool threshold at reference date 2026-12-15. Medians and interval
arithmetic are ordinary stdlib `datetime`/`statistics` computations on the stated
rows (proven math, flagged, not counted): median 7275 = (7270+7280)/2 over
[2793,7260,7270,7280,8380,8399]; 5606 = 8399-2793; 3.01x = 8399/2793; 267 =
(213+321)/2 over [189,201,213,321,335,464]; [128,163] = [01:16:12-01:14:04,
01:16:26-01:13:43].

## FILES

studies/git36-fix-to-landed-wave52-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git36-fix-to-landed-wave52-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-fix-to-landed-wave52-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git36-fix-to-landed-wave52-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the
pre-existing harness `opencode.json` edit (present before this row's first edit)
is restored before commit and never staged.

CHECK output (filled from this run, checker sub-agent + main re-run):

- `test -f studies/git36-fix-to-landed-wave52-1214.md` → OK (FILE-OK, exit 0; checker run 2026-12-15).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-fix-to-landed-wave52-1214.md` → `80` at checker time, `83` in the final file (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git36-fix-to-landed-wave52-1214.md --today 2026-12-15` → exit 0: `dated=30 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 158.58s`, exit 0 (checker run 2026-12-15; this row adds no code).
- `git status --porcelain` at checker time → ` M opencode.json` (pre-existing harness edit) plus `?? studies/git36-fix-to-landed-wave52-1214.md` only; the harness edit is restored to HEAD before commit and never staged, so the committed diff holds this file only.
- Spot-checks (checker, 2026-12-15): rev-list `a2009ec..5cd2387` = 6 with 21 s train span; git32 ceiling 2793 s; `ade2861` bracket lines = 5 — all PASS.
