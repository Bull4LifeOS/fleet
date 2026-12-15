# git46 fix-to-landed-wave42 1214: FIX->READY->LANDED paths on wave-42 — wave-42 is NIC at this freeze; the path is priced from measured predecessor waves

Study date: 2026-12-14

Slug: `git46-fix-to-landed-wave42-1214` · Seat: git46 · This row: `t_26121422414833a36f`
(SL-GOAL fill2 cycle457; filed 2026-12-14T22:41:48Z by row-id decode, tier D) · Scope: for
wave-42 — the landing wave at whose probe this replacement row was filed (seats git41 and
git46 emptied by routing-out/lease-expiry with no git landing since BASE; probe claimed43 /
todo5 / blocked15; scoped landed >=1848, tier B from this row's brief) — what
FIX->READY->LANDED path did each landed row take: which rows opened a FIX leg at all, which
legs are computable in-clone while hub READY/FIX/LANDED seconds are not, and which single
rule keeps a lead from inventing the middle legs?

Wave-42 is NIC at this freeze: re-measured at HEAD `9f8ddf0` (committer
2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z) zero "wave42" texts exist in
`git log --all` subjects and zero wave42 filenames exist in `--all` history, and — unlike
wave-43, whose brief names 15 seats and a hub window — this row's brief names no wave-42 seat
list and no wave-42 hub window at all, so the cohort size itself is unstated (tier B missing).
Between the wave-41 sweep end (2026-12-14T22:13:48Z, tier M) and the wave-43 hub window start
(2026-12-14T22:47:40Z, tier B) exactly three commits exist in `--all`: two late singles at
22:28:35Z and 22:28:38Z (rows filed 21:51:48Z and 18:21:22Z, tier D) and one duplicate naming
commit at 22:43:16Z for a wave-41 row — no sweep cluster, no wave-42 landing commit. The study
therefore prices zero wave-42 legs, never claims "0 FIX", and derives the ranked rule from the
measured same-evening predecessor series: wave-41 (0/3 own-row FIX markers, hub ~22:16:00Z),
wave-39 (0/4 evidenced FIX, hub 21:46:36-44Z), wave-38 (1/5 evidenced FIX — kit 1/2, study
0/3 — ceiling median 7524 s n=5, bracket [141, 163] s), and this seat's wave-27 cut (1/8,
in-diff stray-file ground, ceiling median 15114 s n=8, row-id join precedent).

Sibling overlap, cited not duplicated: git41 `seat-wave42-pace` is this fill's other seat
(row branch `t_2612142241469b245b`, filed 22:41:46Z tier D, still at BASE `9f8ddf0` when
measured 2026-12-14, no file committed); it owns the seat pace, not the FIX path. The blocked15
rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals, tier B) are cited,
never edited, never counted as wave-42 landings.

FILES: studies/git46-fix-to-landed-wave42-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git46-fix-to-landed-wave42-1214.md` answering the fill2
  cycle457 git46 allocation: FIX->READY->LANDED paths wave-42. Done-when: question; method
  (row sets + time fields, bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >= 5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Extend, do not rebuild. The four-state leg model (READY-r1 -> FIX -> re-READY-r2 ->
  LANDED with `filed->LANDED` as the measurable ceiling), the tier discipline (M/D/B/Mq/NIC),
  and the "middle legs are NIC" boundary come from this seat's own
  `studies/git46-fix-to-landed-wave27-1214.md` and `studies/git46-fix-to-landed-wave7-1214.md`
  (both 2026-12-14); the censored-cohort form (0 rows priced, "0 FIX" not claimed, rule priced
  from measured predecessors) comes from `studies/git4-fix-to-landed-wave43-1214.md` (2026-12-14)
  and `studies/git33-fix-landed-recovery-wave40-1214.md` (2026-12-14); the dated leg scales come
  from `tests/test_git39_fix_to_ready_cycle_time_1214.py` and
  `tests/test_git47_post_fix_ready_quality_1214.py` (both 2026-12-14). The gap only this file
  fills: no wave-42 row can be priced at all — the brief itself names no cohort — so the file
  states the censoring (n unstated, 0 priced, unscanned not zero) and derives the rule from the
  dated series instead.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `9f8ddf0` (committer
  2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z, tier M) with stdlib `datetime`, `git log
  --all` (subjects and filenames grepped for wave42: 0 hits), a committer-clock cluster scan
  2026-12-14T20:30Z-23:59Z (120 s break), `git show --stat` on the three commits between the
  wave-41 sweep end and the wave-43 hub window, row-id decode (first 12 digits YYMMDDHHMMSS
  UTC, tier D) for this row (filed 22:41:48Z) and the git41 sibling branch
  `t_2612142241469b245b` (filed 22:41:46Z, tip still BASE `9f8ddf0`), and a live `files_of`
  re-measure (prose -> `['One']`, seat-prefixed -> `['git46', 'only']`, plain path -> the real
  path). Per-row hub READY/FIX/LANDED seconds are NIC (`burst/supervisor.py:102-106`
  `notes_of` drops the event `at`, re-read 2026-12-14; no `*.jsonl`/`*.sqlite*` board export
  in-tree).
- **PLAN:** (1) re-confirm wave-42 absence from `git log --all` at this HEAD (subjects +
  filenames, tier M); (2) fix the wave-42 row set from the brief (tier B: probe mix and scoped
  count only; cohort n, seats and hub window unstated, every per-row field NIC); (3) bound the
  gap by the three in-clone commits between the wave-41 sweep and the wave-43 window without
  assigning them to wave-42; (4) price the measured comparator bands (wave-41 0/3, wave-39 0/4,
  wave-38 1/5, wave-27 1/8, git39/git47 leg scales) without pooling tiers; (5) score the ranked
  recipe with deciding numbers; (6) state limits/unscanned scope; (7) checker sub-agent runs
  the brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit
  path (the pre-existing harness `opencode.json` edit is restored before commit, never staged).
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope stated (wave-42 NIC, no invented
  leg); freshness exit 0 at reference 2026-12-14; only this file in the committed diff; full
  suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, re-verified
2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For wave-42 — the wave at whose probe (2026-12-14T22:41:48Z, tier D; claimed43/todo5/blocked15;
scoped landed >=1848, tier B) the two replacement seats git41 and git46 were emptied by
routing-out/lease-expiry with no git landing since BASE — what FIX->READY->LANDED path did each
landed row take: which rows opened a FIX leg at all, what legs are computable in-clone when hub
READY/FIX/LANDED seconds are not in this clone and the brief names no cohort, and what should a
lead quote instead of reconstructing the middle legs?

One-line answer: **wave-42 is not measurable — no wave-42 row id, landing squash, seat list or
hub second exists in this clone at HEAD `9f8ddf0` (re-measured 2026-12-14: 0 wave42 hits in
`git log --all`), the brief states no wave-42 cohort size or window, so 0 rows can be priced
and "0 FIX" is not claimed (it is unscanned, not zero). The path is priced from the measured
same-evening series instead: study-form rows evidenced 0 FIX legs in wave-38 (0/3), wave-39
(0/4) and wave-41 (0/3) — a 0/10 count sum with denominators stated — while the kit/carrier
rows and the one in-diff stray-file row carry every evidenced FIX (wave-38 kit 1/2, wave-27
git24 1/8), and a ground check — did round 1 add a path FILES did not name? — decides
delete-vs-form-change before any resubmit. DECIDED: price wave-42 as censored (probe quoted as
tier B, legs NIC, rule from the measured series), never as an invented FIX->READY->LANDED
decomposition (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D = row-id
decode, B = brief/hub relayed, NIC = not in clone):

- **Freeze (tier M):** HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00 =
  2026-12-15T00:29:08Z). All git times are recomputed from git-clock committer times at this
  freeze; commit times are never relabelled as hub times. The fleet is live; later commits are
  context, never re-read into a table below.
- **Set W42 — the wave-42 cohort (tier B only, n unstated, 2026-12-14):** this row's brief names
  no seats and no hub window for wave-42; it gives the filing probe only — claimed43 / todo5 /
  blocked15; doubles = the blocked15 seat list git1,2,9,10,13,14,16,19,21,24,27,34,40,42
  (15 rows, 14 seats, HELP originals, cited not edited); zero-open git41,46 (the two
  replacement seats, emptied by routing-out/lease-expiry with no git landing since BASE);
  scoped landed >=1848. Time fields — `t(filed)`, `t(squash)`, `t(FIX)`, `t(re-READY)`,
  `t(hub LANDED)` — are unavailable for every wave-42 row (tier B probe only); per-row hub
  seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read
  2026-12-14). This row itself, `t_26121422414833a36f` filed 22:41:48Z (tier D), is a
  replacement fill at the probe and is not part of W42.
- **Set G — the in-clone gap between wave-41 and wave-43 (tier M, n=3 commits, 2026-12-14):**
  between the wave-41 sweep end 22:13:48Z and the wave-43 hub window start 22:47:40Z (tier B),
  `git log --all` holds exactly three commits: `732d107` 22:28:35Z (git41 seat-wave39-pace,
  row `t_261214215148e7122e` filed 21:51:48Z tier D, 1 file, 150 insertions), `16813e3`
  22:28:38Z (git46 fix-to-landed-wave27, row `t_261214182122b87a7e` filed 18:21:22Z tier D,
  1 file, 335 insertions), and `c414f46` 22:43:16Z (git6 claimed-to-land-wave26, second naming
  commit for wave-41 row `t_261214181136b61a3e`, 1 file, 250 insertions). None is assigned to
  wave-42 here: the first two are late singles of earlier fills, the third is a wave-41 row's
  duplicate — they bound the gap, they do not define a cohort.
- **Set W41 — measured predecessor (tier M + D, n=3 rows, 2026-12-14):** the wave-41 sweep
  22:13:38-48Z (hub ~22:16:00Z, tier B), seats git32/git34/git6: git32 `946ee44` 22:13:38Z,
  git34 `83d5ce8` 22:13:44Z, git6 `2f05501` 22:13:48Z — quoted from
  `studies/git32-fix-landed-recovery-wave41-1214.md` (2026-12-14): 0/3 own-row FIX markers,
  3/3 round-1 clean, 3/3 materialized, filed->commit ages as published median 10904 s, range
  5429-14532 s (n=3).
- **Set W39 — measured predecessor (tier M + B, n=4 rows, 2026-12-14):** hub 21:46:36-44Z,
  seats git8,31,36,41, proofs PASS, quoted from `studies/git36-fix-to-landed-wave39-1214.md`
  (2026-12-14): 0/4 evidenced FIX markers, 4/4 first-try, ceiling median 171.36 min (range
  55.05-578.78 min), carrier->merge 157-468 s (median 197 s), merge->hub bracket [158, 174] s.
- **Set W38 — measured predecessor (tier M + D, n=5 rows, 2026-12-14):** the wave-38 sweep
  21:13:37-49Z (hub window 21:16:10-20Z, tier B), seats git1,2,3,4,10, quoted from
  `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14): ceiling filed->squash 5534-9251 s,
  median 7524 s (n=5); bracket [141, 163] s; 1/5 evidenced FIX (git1 kit row, stray
  `GATES.md`); study-form 0/3, kit-form 1/2.
- **Set W27 — this seat's measured predecessor (tier M + D + Mq, n=8 rows, 2026-12-14):**
  quoted from `studies/git46-fix-to-landed-wave27-1214.md` (2026-12-14): 1/8 own-row FIX
  (git24 round-1 stray `GATES.md`, in-diff ground, same-form repair, landed in the same 13 s
  pass 18:13:21-34Z); ceiling median 15114 s (n=8), range 5865-21570 s; cited leg sum 1643 s
  (git47, n=4) gives a 9.2x ceiling overread; Set J row-id join failure precedent (a sibling
  recovery claim grafting wave-13's row onto a clean wave-27 row).
- **Set W43S — successor context (tier B, never pooled):** wave-43 hub 22:47:40-48:12Z, 15 rows,
  scoped landed >=1863 with "15 new since 22:41:48Z" — this row's filing instant is the
  successor's baseline (`studies/git4-fix-to-landed-wave43-1214.md`, 2026-12-14). The
  subtraction 1863 - 1848 = 15 (tier-B inputs, proven arithmetic) matches the successor cohort,
  not a wave-42 size.
- **Set C — dated leg scales (method, cited, never interpolated onto W42):** FIX->re-READY
  911 s, re-READY->LANDED 732 s, FIX->LANDED 1603 s (n=4 each, median; ranges 308-1303,
  553-900, 1134-2010 s); identical-form repeats 0/8 PASS at median interval 1622 s (n=5) vs
  form changes 7/7 PASS (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14);
  FIX->READY outside-FILES band 548 s (n=6), P13 median 1274 s (n=13, 308-10262 s), main-conflict
  band 1597.5 s (n=4) (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14).
- **Bands:** delivery form (study `.md` vs kit/carrier); own-row FIX marker (present vs
  none-evidenced — unscannable for W42 because its cohort is unnamed and its landed content
  absent); naming-commit closure (0 reachable for W42); hub offset pairing (unavailable per
  row — committer order is never hub order). Every rate states its denominator; a band with
  n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Table 1 — Wave-42 (this file, tier B/NIC) against the measured predecessor bands

| Measure | Wave-42 (this file) | Wave-41 (measured) | Wave-39 (measured) | Wave-38 (measured) |
|---|---:|---:|---:|---:|
| Rows in cohort | **unstated in brief** | 3 | 4 | 5 |
| Rows priced in-clone | **0** (all NIC) | 3 | 4 | 5 |
| Own-row FIX evidenced | unscanned — cohort unnamed, NIC | **0/3** | **0/4** | **1/5** (kit 1/2, study 0/3) |
| Cohort ceiling filed->squash | not available | median 10904 s (n=3), 5429-14532 s | median 171.36 min (n=4), 55.05-578.78 min | median 7524 s (n=5), 5534-9251 s |
| Sweep/hub bracket | not assignable (no window) | hub ~22:16:00Z (tier B) | merge->hub [158, 174] s | [141, 163] s, in-order 151-153 s |
| Naming commits per row | **0 reachable** | 1 fp each at its freeze, 3/3 | 1 carrier each, 4/4 | 1 each, 5/5 |
| FIX->READY / FIX->LANDED points | NIC (all rows) | NIC 3/3 (no leg) | NIC 4/4 (no leg) | NIC 5/5 |

### Summary bands (n + medians/rates; W42 contributes no measured cell)

| Band | n | Median age filed->squash | Range | Own-row FIX evidenced | Materialized at landing | Naming commits |
|---|---:|---:|---|---:|---:|---:|
| Wave-42 cohort (this file) | unstated | not available | not available | **unscanned** (not zero) | NIC | 0 reachable |
| Wave-41 cohort (measured) | 3 | 10904 s (181.7 min) | 5429-14532 s | **0/3 = 0%** | 3/3 | 3/3 (at freeze) |
| Wave-39 cohort (measured) | 4 | 171.36 min (10282 s) | 55.05-578.78 min | **0/4 = 0%** | 4/4 | 4/4 |
| Wave-38 study-form (measured) | 3 | 6011 s (100.2 min) | 5534-6011 s | **0/3 = 0%** | 3/3 | 3/3 |
| Wave-38 kit-form (measured) | 2 | 8387.5 s (139.8 min) | 7524-9251 s | **1/2 = 50%** | 2/2 | 2/2 |
| Wave-27 cohort (this seat) | 8 | 15114 s (251.9 min) | 5865-21570 s | **1/8 = 12.5%** (in-diff ground) | 8/8 | 8/8 |

Deciding numbers:

- **Zero computable wave-42 legs, and no cohort to compute them on.** No "wave42" text in
  `git log --all` subjects and no wave42 filename in `--all` history at HEAD `9f8ddf0`
  (re-measured 2026-12-14); the brief gives no seat list, no hub window and no cohort size —
  only the filing probe (claimed43/todo5/blocked15, scoped landed >=1848, tier B). Every
  wave-42 filed->squash leg, FIX->READY point and FIX->LANDED point is therefore unavailable,
  and the cohort contributes no cell to any median above.
- **"0 FIX" is not claimed for wave-42.** The own-row FIX scan cannot be run (cohort unnamed,
  landed content absent) and hub FIX notes are NIC; the count is unscanned, not zero. The
  in-clone falsifier — a second naming commit for a row id — cannot be applied because no
  first naming commit for a wave-42 row exists here.
- **The gap between wave-41 and wave-43 holds no sweep.** Exactly 3 commits fall between the
  wave-41 sweep end (22:13:48Z) and the wave-43 hub window (22:47:40Z): late singles
  `732d107` 22:28:35Z and `16813e3` 22:28:38Z (rows filed 21:51:48Z / 18:21:22Z, tier D) and
  git6's duplicate `c414f46` 22:43:16Z naming wave-41 row `t_261214181136b61a3e` a second time
  (first `2f05501` 22:13:48Z). A 120 s-break cluster scan finds no wave-42 batch in the gap;
  assigning the singles to wave-42 would invent a cohort.
- **Study form evidenced no FIX leg in the same-evening measured trio.** Wave-38 study-form
  0/3, wave-39 0/4 (all study-form), wave-41 0/3 (all study `.md`) — a 0/10 count sum, quoted
  as counts with denominators, not a fleet rate — while every same-evening evidenced FIX sits
  on kit form (wave-38 kit 1/2, stray `GATES.md`, form unchanged after deletion) or, in
  wave-27, on an in-diff stray-file ground repaired same-form (git24 1/8). That ground split
  decides recovery: delete a stray file when round 1 added a path FILES did not name; change
  the delivery form when there is no such path (identical-form repeats 0/8 PASS at median
  interval 1622 s n=5, git47).
- **Nothing about wave-42 can be inferred from the probe counts.** Claimed43/todo5/blocked15
  and scoped >=1848 are board-shape numbers at filing (tier B), not path legs; the successor
  wave-43 brief's baseline "15 new since 22:41:48Z" (scoped >=1863) dates this row's filing
  instant, and 1863 - 1848 = 15 (proven subtraction on tier-B counts) lands on the successor
  cohort, not on wave-42.

## Findings

F1. **Wave-42 is NIC: 0 rows priced, no leg invented.** No wave-42 row id, landing squash, seat
list or hub second exists in this clone at HEAD `9f8ddf0` (re-measured 2026-12-14), and the
brief names no cohort to price. Every middle leg (READY-r1 -> FIX -> re-READY-r2 -> LANDED) is
stated as NIC, never as zero, never interpolated.
F2. **The count is unscanned, not zero.** "0 FIX-evidenced" cannot be printed for wave-42: the
own-row FIX-marker scan has no rows to scan, and a hub-side FIX that changed no visible form
would leave no landed marker anyway (the censoring caveat shared with the wave-40 and wave-43
studies, 2026-12-14).
F3. **The measurable path shape is marker + ceiling + bracket, priced from predecessors.**
Where a row is measurable the computable path is filed (D) -> squash (M) plus the sweep->hub
bracket (wave-41: ages 5429-14532 s median 10904 s n=3, hub ~22:16:00Z tier B; wave-39: ceiling
median 171.36 min n=4, bracket [158, 174] s; wave-38: ceiling 5534-9251 s median 7524 s n=5,
bracket [141, 163] s); the middle legs are cited at dated scales (git39 outside-FILES band
548 s n=6; git47 FIX->re-READY 911 s / FIX->LANDED 1603 s n=4 each), never pooled onto W42.
F4. **The leg decision is a ground check, not a rate.** A stray-file outside-FILES FIX recovers
by deleting the stray file and landing the allocated file alone, form unchanged (wave-38 git1:
`GATES.md` absent from the branch, landed `5a2961e`; wave-27 git24: round-1 FIX verified absent
at commit, landed `39d72505` in-pass); a brief-parse outside-FILES FIX recovers only by a
delivery-form change (wave-7 carriers 4/4, identical repeats 0/8 PASS). Live re-measure this
run (2026-12-14): `files_of` prose -> `['One']`, seat-prefixed -> `['git46', 'only']`, plain
path -> the real path — this row's own brief carries the seat-prefixed shape, so its exposure
is the brief-parse ground, not counted here.
F5. **The three commits in the gap are bound, not assigned.** `732d107` (22:28:35Z) and
`16813e3` (22:28:38Z) are late landings of rows filed 21:51:48Z and 18:21:22Z (tier D);
`c414f46` (22:43:16Z) is a second naming commit for a wave-41 row (double-landing facet,
cited not pooled). None evidences a wave-42 sweep, and none is counted in any wave-42 number.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Price wave-42 as censored, never as zero: quote the tier-B probe (claimed43/todo5/blocked15, scoped >=1848) with 0 rows priced and every leg NIC, never invent a cohort or a FIX->READY->LANDED decomposition, and price the path from the measured series instead (marker + ceiling + bracket where a row is measurable; study-form rule for the leg decision).** Deciding numbers: W42 no row id / no squash / no seat list / no window in this clone at HEAD `9f8ddf0` (re-measured 2026-12-14, 0 wave42 hits in `--all`); per-row hub READY/FIX/LANDED NIC (`burst/supervisor.py:102-106`); gap scan finds only the 3 bound commits (22:28:35Z, 22:28:38Z, 22:43:16Z) and no sweep; same-evening study-form floor 0/3 wave-38 + 0/4 wave-39 + 0/3 wave-41 = 0/10 counts, kit/carrier rows carry every evidenced FIX (wave-38 kit 1/2, wave-27 in-diff 1/8). Falsifiable next wave: any W42 row priced with a FIX->READY point and no READY sha quoted for that row, or any study-form row opening a leg, refutes it. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Join on the row id before quoting any FIX path: a recovery claim's round marker, landing commit and filed decode must all name the same row — `git log --all --grep=<row>` returns the quoted squash and the decode returns the quoted filed time; a wave label is not a join.** Deciding numbers: wave-27 8/8 cohort rows join clean while git32's landed wave-27 claim failed two of three fields (row `t_26121413403841392c` quoted with `e40cbf6`/10:07:40Z, both `t_2612141007408c761b`'s), which would graft wave-13's 2-round escalator onto a clean wave-27 row (`studies/git46-fix-to-landed-wave27-1214.md` Set J, 2026-12-14). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Ground-check before pricing a recovery: stray-file ground (round 1 added a path FILES did not name) -> delete the stray file and land the allocated file alone, form unchanged; parse-ground (no such path) -> change the delivery form; an identical-form resubmit is rejected.** Deciding numbers: wave-38 git1 1/1 and wave-27 git24 1/1 on the stray-file ground (same-form repairs landed); wave-7 4/4 on the parser ground with identical-form repeats 0/8 PASS at median interval 1622 s (n=5, git47); live `files_of` re-measure this run: prose -> `['One']`, seat-prefixed -> `['git46', 'only']`, plain path -> the real path. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **File wave briefs with a plain FILES path and the allocated studies form so the FIX->READY leg never opens; read each wave's FIX rate by delivery form with both denominators stated, never as a pooled wave rate.** Deciding numbers: same-evening study-form 0/10 counts (0/3 + 0/4 + 0/3) vs kit 1/2 wave-38; wave-40's censored tier-B read (n=7, hub 19:44:09-19:45:23Z, scoped >=1843) shows the plain-path form is the decidable default when no leg data exists. | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 (REJECTED) | **Infer FIX seconds — or a wave-42 cohort — from board age, probe counts or the commits that happen to sit in the window gap.** Deciding numbers against: wave-41 ages span 5429-14532 s with 0 recoveries at either end; wave-27's two longest ceilings (21570 s git24 FIX, 21561 s git46 clean) are one filing pair; the gap's three commits are two late singles and a wave-41 duplicate — age and gap-filling separate and assign nothing. | 1 | 2 | 5 | 4 | 1 | **13** |

**Winner: rule 1.** It is the only rule decidable today from wave-42's own records: W42
contributes 0 priced rows, no cohort size and no leg, so anything more specific (a FIX->READY
point, a per-row bracket, a clean rate, a cohort assembled from gap commits) invents data the
clone does not hold. Rule 2 keeps any future recovery claim on its own row; rule 3 chooses the
recovery by ground once a FIX is on a row; rule 4 keeps the leg from opening on the study form
the cohort was allocated; rule 5 is rejected on the numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, every
wave-numbered study that quotes a FIX path names a row id with exactly one naming commit whose
committer time equals the quoted squash and a decode equal to the quoted filed time; any
mismatch is a finding row, not a wave statistic (wave-42 baseline: 0 priced rows, cohort
unstated, 2026-12-14).

## Limits and unscanned scope

- **Wave-42 is NIC in full.** No "wave42" text, no wave42 filename, no landing commit, no
  per-row hub second exists in this clone at HEAD `9f8ddf0` (re-measured 2026-12-14), and the
  brief states neither a cohort size nor a hub window. All W42 per-row fields (filed, squash,
  FIX, re-READY, hub LANDED, offset bracket, naming commits, closure) are unscanned; none is
  estimated, and "0 FIX" is explicitly not claimed.
- **Gap commits are bound, not assigned.** `732d107` 22:28:35Z and `16813e3` 22:28:38Z (rows
  filed 21:51:48Z / 18:21:22Z tier D) and git6's duplicate `c414f46` 22:43:16Z sit between the
  wave-41 sweep and the wave-43 hub window; whether the supervisor's wave-42 counter included
  any of them is hub-side and unscanned (no board export in-clone).
- **This row and its sibling are replacements, not cohort members.** `t_26121422414833a36f`
  filed 22:41:48Z (tier D) and the git41 row `t_2612142241469b245b` filed 22:41:46Z (tier D,
  branch tip still BASE `9f8ddf0` at measurement, no file committed) were filed at the probe
  that emptied those seats; neither path is measured here.
- **Small n on measured comparators.** n=3 wave-41, n=4 wave-39, n=5 wave-38, n=8 wave-27;
  0/10 is a count sum across three same-evening batches, not a fleet rate; the cross-wave form
  split is a form-discipline reading, not a causal estimate.
- **Hub seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of` drops the event
  `at` (re-read 2026-12-14) and no board row log is committed. Dated predecessor leg scales are
  cited, never interpolated onto W42. Wave numbers are labels, not chronology (wave-40's hub
  window 19:44:09-19:45:23Z precedes wave-39's 21:46:36-44Z on 2026-12-14).
- **Sibling overlap, bounded.** git41 owns seat-wave42-pace (branch-only at BASE, cited not
  duplicated); git46 owns the wave-7/wave-27 leg model; git32 wave-41, git36 wave-39, git4
  wave-38/wave-43, git33 wave-40 own their cohorts — cited where they touch this question. The
  blocked-15/14-seat HELP originals (tier B) are cited, never edited, never counted as wave-42
  landings.
- Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill2 cycle457, allocation git46 fix-to-landed-wave42): seats git41,46 emptied by routing-out/lease-expiry with no git landing since BASE; probe claimed43/todo5/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git41,46; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1848; no wave-42 seat list or hub window stated | 2026-12-14 | tool (row brief) | Row set limits, probe mix, blocked set |
| S2 | `git log --all` recomputed this run at HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00): 0 "wave42" subject hits, 0 wave42 filenames in `--all` history; 120 s-break cluster scan 2026-12-14T20:30Z-23:59Z; exactly 3 commits between 22:13:48Z and 22:47:40Z — `732d107` 22:28:35Z (row `t_261214215148e7122e`), `16813e3` 22:28:38Z (row `t_261214182122b87a7e`), `c414f46` 22:43:16Z duplicate for `t_261214181136b61a3e`; own row filed 22:41:48Z (tier D); sibling branch `t_2612142241469b245b` filed 22:41:46Z at BASE | 2026-12-14 | tool (git measurement) | Wave-42 NIC determination, gap bound, tier-D filed instants |
| S3 | `studies/git32-fix-landed-recovery-wave41-1214.md` (2026-12-14): wave-41 sweep 22:13:38-48Z, hub ~22:16:00Z, seats git32/git34/git6 (`946ee44`/`83d5ce8`/`2f05501`); 0/3 own-row FIX markers, 3/3 round-1 clean, 3/3 materialized; filed->commit ages as published median 10904 s, range 5429-14532 s (n=3) | 2026-12-14 | tool (peer study) | Nearest measured predecessor, study-form floor |
| S4 | `studies/git36-fix-to-landed-wave39-1214.md` (2026-12-14): wave-39 hub 21:46:36-44Z, seats git8,31,36,41; 0/4 evidenced FIX, 4/4 first-try; ceiling median 171.36 min (55.05-578.78 min); carrier->merge median 197 s (157-468 s); merge->hub bracket [158, 174] s | 2026-12-14 | tool (peer study) | Predecessor ceiling, bracket, zero-recovery read |
| S5 | `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14, via `studies/git4-fix-to-landed-wave43-1214.md` S3): wave-38 sweep 21:13:37-49Z, hub window 21:16:10-20Z; ceiling median 7524 s (n=5), range 5534-9251 s; bracket [141, 163] s; 1/5 evidenced FIX (git1 kit, stray `GATES.md`); study-form 0/3, kit-form 1/2 | 2026-12-14 | tool (peer study) | Form split, stray-file ground, bracket |
| S6 | `studies/git46-fix-to-landed-wave27-1214.md` (this seat, 2026-12-14): wave-27 1/8 own-row FIX (git24 stray `GATES.md`, in-diff, same-form); ceiling median 15114 s (n=8), range 5865-21570 s; leg sum 1643 s = 9.2x overread; Set J row-id join failure (2 of 3 fields on the wrong row) | 2026-12-14 | method | Leg model, join rule, overread rejection |
| S7 | `studies/git4-fix-to-landed-wave43-1214.md` (2026-12-14): wave-43 successor hub 22:47:40-48:12Z, 15 rows, scoped landed >=1863, "15 new since 22:41:48Z"; censored-cohort form (0/15 priced at its freeze, "0 FIX" not claimed) | 2026-12-14 | tool (peer study) | Successor baseline, censored form precedent |
| S8 | `studies/git33-fix-landed-recovery-wave40-1214.md` (2026-12-14): wave-40 tier-B cohort n=7, hub 19:44:09-19:45:23Z, scoped landed >=1843, 0 commits in window in-clone; legs NIC, comparators cited | 2026-12-14 | tool (peer study) | Tier-B censored precedent, scoped-count family |
| S9 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s, re-READY->LANDED 732 s, FIX->LANDED 1603 s (n=4 each); identical-form repeats 0/8 PASS at median interval 1622 s (n=5), form changes 7/7 PASS | 2026-12-14 | method | Dated FIX-leg scale (cited, not pooled) |
| S10 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY outside-FILES band 548 s (n=6), P13 median 1274 s (n=13, 308-10262 s), main-conflict band 1597.5 s (n=4, 1241-2064 s) | 2026-12-14 | method | Dated FIX-leg scale (cited, not pooled) |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read this run); no `*.jsonl`/`*.sqlite*` board export in-tree | 2026-12-14 | tool | NIC boundary for every per-row hub second |
| S12 | `superleader/files_disjoint.py` `files_of` live re-measure this run (2026-12-14): prose -> `['One']`, seat-prefixed -> `['git46', 'only']`, plain path -> `['studies/git46-fix-to-landed-wave42-1214.md', 'only']` | 2026-12-14 | tool | Parser-ground vs stray-file-ground distinction |

Dated tally: S1-S12 = 12 dated sources, 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14. Medians, the 1863 - 1848 = 15 subtraction and interval arithmetic are ordinary computations on the stated values (proven math, flagged, not counted).

## FILES

studies/git46-fix-to-landed-wave42-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git46-fix-to-landed-wave42-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-fix-to-landed-wave42-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git46-fix-to-landed-wave42-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing harness `opencode.json` edit (present before this row's first edit) is restored before commit and never staged.
