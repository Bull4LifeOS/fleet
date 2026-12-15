# git50 fix-to-landed-wave44b 1214: FIX->READY->LANDED paths on the wave-44 second cohort — later five filings 0/5 FIX-evidenced, ceiling median 5827 s vs first cohort 14918.5 s at the same 0 rate

Study date: 2026-12-14

Slug: `git50-fix-to-landed-wave44b-1214` · Seat: git50 · This row: `t_261214231249dd17e0`
(SL-GOAL fill9 cycle460; row-id decode filed 2026-12-14T23:12:49Z, tier D) · Scope: of the
nine rows whose landings emptied seats git2, git22, git29, git36, git37, git38, git42, git43,
git50 in the wave-44 train 2026-12-14T22:58:34-55Z (tier M), the **second cohort** is the five
later filings (git29 19:33:35Z, git43 20:11:52Z, git2 21:21:40Z, git36 21:51:46Z, git38
22:11:53Z, tier D); the **first cohort** is the four earlier filings inside one 775 s burst
(git37 18:43:39Z, git50 18:43:45Z, git22 18:56:33Z, git42 18:56:34Z, tier D), followed by a
2221 s filing gap. Probe (tier B, this row's brief): claimed27/todo20/blocked15; doubles
git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; blocked15/14-seat HELP originals
git1,2,9,10,13,14,16,19,21,24,27,34,40,42 cited, not edited; scoped landed >=1869. Question
answered here: on the wave-44 second cohort, did a FIX leg open at all, what legs are
computable in-clone, and which single rule keeps a lead from pricing the second cohort's
ceiling as rework? Gap-only vs the in-flight sibling: git29's `fix-to-landed-wave44` (branch
commit `62bd8ef`, row `t_261214231240511a6f` filed 2026-12-14T23:12:40Z, tier D — 9 s before
this row) prices the pooled 9-row cohort at its freeze HEAD `6a29207`; cited, not duplicated.
This file owns the second-cohort split, git50's own-row path, and the closure + marker
re-checks re-measured at the later freeze HEAD `9f8ddf0` (13 commits on). git36
`fix-landed-recovery-wave44`, git37/git38/git43 verdict facets, git22 claimed-to-land, git2
refill latency and git42 HELP escape own their facets on this cohort; none is pooled here.

FILES: studies/git50-fix-to-landed-wave44b-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git50-fix-to-landed-wave44b-1214.md` answering the fill9
  cycle460 git50 allocation: FIX->READY->LANDED paths wave-44 second cohort. Done-when:
  question; method (row sets + time fields, bands); results table (n + medians/rates); ranked
  recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green;
  only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The four-state leg model (READY-r1 -> FIX -> re-READY-r2 ->
  LANDED, `filed->LANDED` as measurable ceiling), tier discipline (M/D/B/Mq/NIC), the
  location-scoped own-row marker rule and the "middle legs are NIC" boundary come from
  `studies/git46-fix-to-landed-wave7-1214.md`, `studies/git36-fix-to-landed-wave39-1214.md`
  and this seat's `studies/git50-fix-to-landed-wave7b-1214.md` (all 2026-12-14); the pooled
  wave-44 pricing (9/9 priced, 0/9, ceiling median 12303 s) is git29's in-flight
  `studies/git29-fix-to-landed-wave44-1214.md` (commit `62bd8ef`, 2026-12-14), cited not
  re-derived. Gap this file fills: git29 left wave44b explicitly unscanned (its F5) — no file
  had split the cohort by filing burst, priced git50's own row, or re-checked closure and the
  marker trap at a later freeze.
- **DATA:** Measured 2026-12-14 (freeze HEAD `9f8ddf0`, committer 2026-12-14T19:29:08-05:00 =
  2026-12-15T00:29:08Z, tier M) with stdlib `datetime`/`statistics` and `git log`: per-row
  ceilings recomputed (all 9 match git29's table to the second); naming-commit counts
  (`--all` and first-parent) = 1 for 9/9 row ids, still true 13 commits after git29's freeze
  `6a29207`; marker scan run three ways on each landed file at its squash (bracket pattern
  `[burst_lander round`, loose substring `burst_lander round`, `## FIX answer` lines) plus
  commit-message scan (0/9 messages carry the bracket marker). Per-row hub READY/FIX/LANDED
  seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read
  2026-12-14; no board export in this clone). DECIDED cohort split: first = the four filings
  inside the 775 s burst 18:43:39-18:56:34Z; second = the five filings after the 2221 s gap
  (19:33:35Z on). The verdict is split-insensitive (0 markers in every band, see Results).
- **PLAN:** (1) fix both cohorts by row-id decode + squash (tier D/M) with git29's pooled
  table as cross-check; (2) scan own-row markers three ways, location-scoped; (3) re-check
  naming-commit closure at this later HEAD; (4) tabulate git50's own row; (5) score a ranked
  recipe against the dated series; (6) checker sub-agent runs the brief CHECK, freshness and
  full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers and a named winner; limits/unscanned scope stated; freshness exit 0; only
  this file in the committed diff; full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, re-verified
2026-12-14), so the house substitute used by the sibling 1214 studies — this embedded STUDY
note plus the brief CHECK and the freshness tool — is the operative check; no door pass is
claimed. No production code is added (one study file), so there is no new function to
test-first; the brief CHECK + freshness tool + full suite are the tests.

## Question

For the wave-44 second cohort — the five rows filed 2026-12-14T19:33:35Z-22:11:53Z after the
first cohort's filing burst (git29, git43, git2, git36, git38), landed in the one train
22:58:34-55Z — what FIX->READY->LANDED path did each row take: did a FIX->READY leg open at
all, what legs are computable in-clone when hub FIX/READY seconds are not, and how does the
second cohort's path contrast with the first cohort's (including git50's own row, the
second-oldest filing)? Which single rule should a lead quote so a second-cohort ceiling is
never read as rework?

One-line answer: **the second cohort never opened a FIX leg — 0/5 own-row markers under the
location-scoped scan (commit message and landed diff), 0/5 second naming commits at the later
freeze, each landing exactly one studies file in the 21 s train; its computable path is one
leg, filed (D) -> squash (M), ceiling 2819-12303 s, median 5827 s (n=5), against the first
cohort's 14522-15303 s, median 14918.5 s (n=4) at the identical 0/4 marker rate — a 2.56x
ceiling ratio with zero path difference, so the ceiling is a filing clock, never a FIX price.
DECIDED: quote wave-44 by filing cohort with location-scoped markers and naming-commit
closure, ceilings as queue age, middle legs NIC (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run,
D = row-id decode, B = brief/hub relayed, Mq = quoted inside landed content,
NIC = not in clone):

- **Freeze (tier M):** HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00 =
  2026-12-15T00:29:08Z), 13 commits after git29's freeze `6a29207` (2026-12-14T19:13:48-05:00).
  Committer offsets are -05:00; all git times converted to UTC. Commit times are never
  relabelled as hub times.
- **Set W44B-2 — the wave-44 second cohort (tier D + M, n=5, 2026-12-14).** git29
  `t_2612141933353ecb27` filed 19:33:35Z, squash `320f550` 22:58:38Z, ceiling 12303 s; git43
  `t_261214201152e2fc7c` 20:11:52Z, `ab90245` 22:58:34Z, 10002 s; git2 `t_2612142121409a366f`
  21:21:40Z, `fe25e2b` 22:58:47Z, 5827 s; git36 `t_261214215146076a12` 21:51:46Z, `510d8fe`
  22:58:44Z, 4018 s; git38 `t_261214221153bbac95` 22:11:53Z, `c6df5cc` 22:58:52Z, 2819 s.
  All five ceilings recomputed this run and match git29's pooled table exactly.
- **Set W44B-1 — the wave-44 first cohort (tier D + M, n=4, 2026-12-14, contrast).** git37
  `t_261214184339f200a1` 18:43:39Z, `4a7237b` 22:58:42Z, 15303 s; git50
  `t_2612141843450a7883` 18:43:45Z, `f58f86b` 22:58:40Z, 15295 s; git22
  `t_26121418563361f354` 18:56:33Z, `a57b216` 22:58:55Z, 14542 s; git42
  `t_261214185634a2649a` 18:56:34Z, `76d44b7` 22:58:36Z, 14522 s. Filing gaps inside the
  burst: 6 s, 768 s, 1 s; gap to the second cohort's first filing: 2221 s.
- **Own-row FIX scan (tier M, three definitions, location-scoped verdict).** For each of the
  9 landed files at its squash commit: count lines containing `[burst_lander round` (bracket
  pattern), lines containing the loose substring `burst_lander round`, and lines containing
  `## FIX answer`; plus a scan of the commit message for the bracket marker. A row is
  FIX-evidenced only if its own message quotes `[burst_lander round N]` or its landed diff
  carries its own round marker / FIX-answer section for its own row (the wave-39 lesson,
  `studies/git36-fix-to-landed-wave39-1214.md`, 2026-12-14); prose citations of another row's
  marker and generic method quotes do not count.
- **Closure re-check (tier M).** `git log --all --oneline --grep=<row id> | wc -l` and the
  first-parent variant, for all 9 row ids, at HEAD `9f8ddf0` — 13 commits after git29's
  freeze. A post-land FIX would appear as a second naming commit; none exists.
- **Set C — context, never pooled (2026-12-14).** git29's pooled wave-44 pricing (0/9,
  median 12303 s, n=9); wave-31 (1/16 own-row FIX, median board age 11605.5 s,
  `studies/git29-fix-to-landed-wave31-1214.md`); wave-7 second cohort (0/8, median 1437 s,
  `studies/git50-fix-to-landed-wave7b-1214.md`); dated leg scales git39 (outside-FILES band
  548 s, n=6; P13 median 1274 s, n=13) and git47 (FIX->re-READY 911 s, FIX->LANDED 1603 s,
  n=4 each; identical-form repeats 0/8 PASS at median interval 1622 s, n=5).
- **Bands.** Filing cohort (first burst 18:43-18:56Z vs second 19:33-22:11Z, split at the
  2221 s gap, DECIDED above); delivery form (W44 is 9/9 study-form, no carrier cell);
  own-row FIX marker present vs none-evidenced; scan definition (bracket vs loose vs
  location-scoped). Every rate states its denominator; a band with n < 5 is a count or a
  point, never a headline.

## Results table (n + medians/rates)

### Wave-44 rows by filing cohort (tier D filed / tier M squash; recomputed 2026-12-14)

| Cohort · seat · row | Filed (D) | Squash (M) | Ceiling filed->squash | Own-row FIX (location-scoped) | Naming commits (--all / first-parent) |
|---|---|---|---:|---|---:|
| 1st · git37 · `t_261214184339f200a1` | 18:43:39Z | `4a7237b` 22:58:42Z | 15303 s | none | 1 / 1 |
| 1st · git50 · `t_2612141843450a7883` | 18:43:45Z | `f58f86b` 22:58:40Z | 15295 s | none (1 loose prose line, scoped out) | 1 / 1 |
| 1st · git22 · `t_26121418563361f354` | 18:56:33Z | `a57b216` 22:58:55Z | 14542 s | none | 1 / 1 |
| 1st · git42 · `t_261214185634a2649a` | 18:56:34Z | `76d44b7` 22:58:36Z | 14522 s | none | 1 / 1 |
| 2nd · git29 · `t_2612141933353ecb27` | 19:33:35Z | `320f550` 22:58:38Z | 12303 s | none (5 prose pattern lines, scoped out) | 1 / 1 |
| 2nd · git43 · `t_261214201152e2fc7c` | 20:11:52Z | `ab90245` 22:58:34Z | 10002 s | none | 1 / 1 |
| 2nd · git2 · `t_2612142121409a366f` | 21:21:40Z | `fe25e2b` 22:58:47Z | 5827 s | none | 1 / 1 |
| 2nd · git36 · `t_261214215146076a12` | 21:51:46Z | `510d8fe` 22:58:44Z | 4018 s | none (1 prose pattern line, scoped out) | 1 / 1 |
| 2nd · git38 · `t_261214221153bbac95` | 22:11:53Z | `c6df5cc` 22:58:52Z | 2819 s | none | 1 / 1 |

Every landing touches exactly one `studies/*.md` file; train span 21 s (22:58:34-55Z); all
filings and squashes 2026-12-14.

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Median ceiling filed->squash | Range | Own-row FIX evidenced | Naming commits |
|---|---:|---:|---|---:|---:|
| Wave-44 second cohort (this file) | 5 | **5827 s (97.1 min)** | 2819-12303 s | **0/5 = 0%** | 1 each, 5/5 |
| Wave-44 first cohort (contrast) | 4 | **14918.5 s (248.6 min)** | 14522-15303 s | **0/4 = 0%** | 1 each, 4/4 |
| Wave-44 pooled (git29, cited) | 9 | 12303 s (205.1 min) | 2819-15303 s | 0/9 | 1 each, 9/9 |
| git50 own row (this seat) | 1 | 15295 s (254.9 min) | — | 0/1 | 1 / 1 |
| Wave-31 (cited) | 16 | 11605.5 s board age | 1370-22689 s | 1/16 = 6.25% (carrier) | — |
| Wave-7 second cohort (cited) | 8 | 1437 s | 1396-1451 s | 0/8 | 8/8 |

Deciding numbers:

- **No FIX leg opened in either cohort: 0/5 second, 0/4 first, 0/9 pooled** under the
  location-scoped scan, with 0/9 commit messages carrying the bracket marker and 9/9 naming
  counts still 1 in `--all` and first-parent at HEAD `9f8ddf0` — 13 commits after git29's
  freeze, so the closure falsifier stayed green on the later clock (re-measured 2026-12-14).
- **The scan definition decides the naive count — this file's gap finding.** Bracket-pattern
  lines (`[burst_lander round`) appear in 2/9 landed files (git29's wave-31 study: 4 lines
  quoting git38's and another row's markers; git36's wave-39 study: 1 generic method quote),
  plus 1 `## FIX answer` definition line in git29's file — git29's "6 lines in 2 diffs". A
  looser substring scan (`burst_lander round` anywhere) additionally hits git50's own wave-28
  file at line 63 ("0/16 with `burst_lander round N` or FIX heading for own path", a generic
  method statement): naive-row counts read 2/9 by bracket definition and 3/9 by loose
  definition on a cohort with 0/9 own-row evidence either way. Location-scoping removes all 7
  lines; counting rows blindly by either string prints a false FIX rate.
- **Ceiling separates by filing cohort, never by path.** First-cohort median 14918.5 s vs
  second-cohort 5827 s = 2.56x, with marker counts identical (0) in both bands and in every
  sub-band of git29's finer split (18:43-18:56Z 0/4; 19:33-21:51Z 0/4; 22:11Z 0/1). The
  split point is insensitive: at the largest filing gap (4188 s before git2, second cohort
  n=3: git2/git36/git38, median 4018 s) the marker count is still 0. Age prices the queue.
- **git50's own row is the cohort's second-oldest ceiling at 0 markers.** Filed 18:43:45Z
  (6 s after git37's filing), squash `f58f86b` 22:58:40Z — fourth into the train, age
  15295 s, landing exactly `studies/git50-fix-to-landed-wave28-1214.md`, one naming commit
  on both gauges. The oldest row in the cohort opened no leg either; the ceiling ordering
  (git37 15303 > git50 15295 > git22 14542 > git42 14522) is the filing-recency ordering
  read backwards, nothing more.
- **Middle legs stay NIC in both cohorts.** Per-row hub READY/FIX/LANDED seconds are not in
  this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14) and this cycle's brief
  quotes no wave-44 hub window, so READY-r1 -> FIX -> re-READY-r2 -> hub LANDED points are
  NIC 9/9. Cited relay scales only, never assigned per row: wave-38 bracket [141,163] s;
  wave-45 window offsets 147-240 s (commits `be76c64` lineage, 2026-12-14).

## Findings

F1. **The wave-44 second cohort opened zero FIX legs (0/5), same as the first (0/4).** The
    second cohort's path collapses to one leg per row: filed (D) -> squash (M), no
    FIX->re-READY and no re-READY->LANDED leg to price. The pooled 0/9 (git29) is confirmed
    band-by-band at a later freeze; no band hides a recovery.
F2. **Closure held 13 commits later.** At HEAD `9f8ddf0` (2026-12-15T00:29:08Z) every wave-44
    row id is still named by exactly one commit in `--all` and on first-parent — no
    post-land FIX and no double-landing appeared between git29's freeze `6a29207`
    (2026-12-15T00:13:48Z) and this one. A second-cohort "clean" quote is re-checked, not
    relayed.
F3. **The naive marker count is definition-sensitive (2/9 vs 3/9 rows); the location-scoped
    count is 0/9 under both.** git50's own landed file carries the loose-substring hit (line
    63, generic method text) that the bracket pattern misses, while git29's and git36's files
    carry the bracket hits. Any scan that does not scope by row and location invents FIX
    legs on study-form rows whose subject is FIX itself.
F4. **Ceiling gaps are filing gaps.** The 2221 s filing gap after the first burst maps to a
    2.56x median-ceiling gap between cohorts (14918.5 s vs 5827 s) with identical path
    evidence. Within the second cohort the ceiling still falls monotonically with filing
    recency (12303 / 10002 / 5827 / 4018 / 2819 s) at constant 0 markers — the queue-age
    reading git29 established pooled, now shown inside the second cohort alone.
F5. **git50's own-row path is a first-cohort single leg, quoted as such.** Age 15295 s is a
    filing timestamp (18:43:45Z burst member, 6 s behind git37's filing), not 4.25 h of
    rework; the row landed its allocated wave-28 study in the train's fourth slot with no
    marker, no second commit, and no hub second in-clone. This mirrors the seat's wave-28
    single-row quote discipline (`studies/git50-fix-to-landed-wave28-1214.md`, 2026-12-14).

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Quote a wave by filing cohort, priced only from location-scoped own-row markers + naming-commit closure re-checked at the quote's freeze; ceilings are queue age, middle legs NIC — never an invented FIX->READY->LANDED decomposition, and never a pooled rate.** Deciding numbers: second cohort 0/5 vs first 0/4 at medians 5827 s vs 14918.5 s (2.56x, same path); naive marker rows 2/9 (bracket) vs 3/9 (loose) vs 0/9 location-scoped; closure 9/9 still 1/1 thirteen commits after the pooled freeze (2026-12-14). Falsifiable next wave: a second-cohort row with a second naming commit or an own-row marker the location scope admits refutes the clean quote. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **File wave briefs with a plain FILES path and the allocated studies form so the FIX->READY leg never opens.** Deciding numbers: wave-44 is 9/9 study-form at 0/9; the dated series stays 0/36 study-form landings with an evidenced leg (wave-7 batch 0/11 + wave-7 second 0/8 + wave-20b 0/5 + wave-38 study 0/3 + wave-44 0/9) while every evidenced FIX sits on kit/carrier form (wave-7 carriers 4/4; wave-38 kit 1/2; wave-31 1/16 carrier). | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Ground-check before pricing a recovery: stray-file ground -> delete the stray file and land the allocated file alone, form unchanged; parse-ground -> change the delivery form; identical-form resubmit rejected.** Deciding numbers: wave-38 git1 stray-file recovery 1/1 (`GATES.md` absent, landed `5a2961e`); wave-7 parser-ground carriers 4/4 with identical repeats 0/8 PASS at median interval 1622 s (n=5, git47) vs form changes 7/7 PASS. No wave-44 row reaches this rule (0/9 opened the leg). | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State the scan definition and both denominators whenever a marker count is quoted.** Deciding numbers: on this cohort the same nine files read 2/9 rows (bracket pattern), 3/9 rows (loose substring), 0/9 rows (location-scoped) — a lead quoting any naked count misprices the cohort by construction (2026-12-14). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 (REJECTED) | **Infer a FIX leg, or its seconds, from ceiling age or train position.** Deciding numbers against: ceilings fall 15303 -> 2819 s across the cohort at constant 0 markers; the oldest row (git37, 15303 s) and newest (git38, 2819 s) differ 5.4x in ceiling with identical paths; wave-31's 6/16 ages inside wave-7's FIX band carry 1/16 markers. Age separates nothing on three consecutive cohorts. | 1 | 2 | 5 | 4 | 1 | **13** |

**Winner: rule 1.** It is the only rule this cohort's own records decide twice over: the
filing split prices the ceiling gap (2.56x) at identical evidence, and the later-freeze
re-check shows the closure gauge — not the pooled quote — is what stays true as commits land.
Rule 2 keeps the leg from opening on the allocated study form; rule 3 prices the next FIXed
row by ground; rule 4 keeps marker quotes honest; rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub seconds are NIC per row.** `burst/supervisor.py:102-106` `notes_of` drops the event
  `at` (re-read 2026-12-14); no board export in this clone carries per-row READY/FIX/LANDED
  seconds. Middle legs are NIC 9/9 (both cohorts), stated, never zero, never interpolated
  from cited relay brackets ([141,163] s wave-38; 147-240 s wave-45).
- **Cohort split is DECIDED, stated, and sensitivity-checked.** "Second cohort" = filings
  after the 2221 s gap that follows the 775 s first burst (n=5). At the largest-gap split
  (4188 s before git2; second n=3, median 4018 s) the marker count is still 0 — the FIX
  verdict does not depend on the split; only the ceiling median moves, which is the point.
- **Sibling pricing is branch-only at this freeze.** git29's wave-44 study (commit `62bd8ef`)
  and git22's wave-44 study (commit `e6018bf`) are reachable in `git log --all` but are not
  ancestors of HEAD `9f8ddf0`; their numbers are cited as in-flight sibling rows (2026-12-14)
  and every load-bearing cell here (ceilings, markers, naming counts) was recomputed this
  run rather than relayed.
- **Censoring caveat.** "0/5" and "0/4" mean 0 evidenced in-clone. A hub-side FIX leaving no
  landed marker and no second naming commit cannot be excluded while hub notes are NIC; the
  clean rates are lower bounds, shared with every predecessor in the series.
- **Prose-hit exclusions are judgement, stated and greppable.** 7 pattern lines scoped out:
  git29 file 4 bracket lines quoting git38's wave-31 round-1 marker (3) and another row's
  round-3 marker (1), plus 1 `## FIX answer` definition line; git36 file 1 generic bracket
  quote; git50 file 1 loose generic line (`burst_lander round N`, line 63). Exclusion rule:
  location + own-row scope (ranked rules 1 and 4).
- **Small n, one batch, one day.** Second cohort n=5, first n=4, all study-form, all
  2026-12-14: 0/5 is a count on one landing pass, not a fleet FIX rate; the 2.56x ceiling
  ratio is a filing-clock reading on 9 rows, not a causal estimate.
- **Scoped-floor delta unscanned.** Scoped landed >=1869 (this brief, tier B) against a
  9-commit train; the floor-vs-train delta (git29 counted +6 across wave-44) is a probe
  snapshot difference, not reconciled here by inventing rows.
- **Sibling facets unscanned here.** git36's recovery classification, git37/git38/git43
  verdict timing/ordering on this cohort, git2 refill latency, git42 HELP escape over the
  blocked originals: cited as sibling allocations, never duplicated, never pooled. Blocked15
  HELP originals (tier B) are probe context, not wave-44 rows, and are not edited.
- Fleet repo only; this round one study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle460, allocation git50 fix-to-landed-wave44b): zero-open git2,22,29,36,37,38,42,43,50; probe claimed27/todo20/blocked15; doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1869; row `t_261214231249dd17e0` filed 2026-12-14T23:12:49Z (tier D) | 2026-12-14 | tool (row brief) | Row set, probe mix, blocked set, scoped floor, own filing |
| S2 | `git log` recomputed this run at HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00): wave-44 train 22:58:34-55Z (`ab90245`, `76d44b7`, `320f550`, `f58f86b`, `4a7237b`, `510d8fe`, `fe25e2b`, `c6df5cc`, `a57b216`), one studies file each; ceilings 2819-15303 s, second-cohort median 5827 s (n=5), first-cohort median 14918.5 s (n=4); naming counts 1/1 (`--all` and first-parent) for 9/9 row ids | 2026-12-14 | tool (git measurement) | Cohort split, ceilings, closure re-check |
| S3 | Marker scan recomputed this run (three definitions + commit messages, at each squash): bracket lines git29 file 4 + git36 file 1; `## FIX answer` lines git29 file 1; loose-only hit git50 file line 63; 0/9 commit messages carry the bracket marker | 2026-12-14 | tool (git measurement) | Scan-definition trap (F3), own-row verdicts |
| S4 | `studies/git29-fix-to-landed-wave44-1214.md` on branch commit `62bd8ef` (row `t_261214231240511a6f` filed 2026-12-14T23:12:40Z): pooled 9/9 priced, 0/9 own-row FIX, ceiling median 12303 s, filing bands 14918.5/7914.5/2819 s, wave44b left unscanned (its F5) | 2026-12-14 | tool (peer study, branch-only) | Pooled pricing cited, gap definition |
| S5 | `studies/git50-fix-to-landed-wave7b-1214.md` (this seat, 2026-12-14): wave-7 second cohort 0/8 own-row markers, median filed->squash 1437 s (n=8), batch split 0/11 study+plan vs 4/4 carriers, `files_of` ground | 2026-12-14 | method | Second-cohort form, study-form rule |
| S6 | `studies/git50-fix-to-landed-wave28-1214.md` (this seat, 2026-12-14): git50 single-row path discipline (one leg filed->squash 22513 s, 0/1 markers, cohort cited not duplicated) | 2026-12-14 | method | Own-row quote discipline (F5) |
| S7 | `studies/git36-fix-to-landed-wave39-1214.md` (2026-12-14): location-scoped marker rule (prose quotes of another row's marker are false positives) | 2026-12-14 | method | Prose-hit exclusion (F3) |
| S8 | `studies/git29-fix-to-landed-wave31-1214.md` (2026-12-14): 16 rows, 1/16 own-row FIX (git38 round 1, `ac3291c9` 2026-12-14T19:14:22Z), median board age 11605.5 s | 2026-12-14 | tool (peer study) | Predecessor contrast, age band |
| S9 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`); no `*.jsonl`/`*.sqlite*` board export in `git log --all` | 2026-12-14 | tool | NIC boundary for every per-row hub second |
| S10 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY outside-FILES band 548 s (n=6), P13 median 1274 s (n=13, 308-10262) | 2026-12-14 | method | Dated FIX-leg scale (cited, not pooled) |
| S11 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s, FIX->LANDED 1603 s (n=4 each); identical-form repeats 0/8 PASS at median interval 1622 s (n=5), form changes 7/7 PASS | 2026-12-14 | method | Form-change split, recovery-ground rule |

Dated tally: S1-S11 = 11 dated sources, 2026-12-14, inside the 60-day tool threshold at
reference date 2026-12-14. Medians and interval arithmetic are ordinary stdlib
`datetime`/`statistics` computations on the stated rows (proven math, flagged, not counted).

## FILES

studies/git50-fix-to-landed-wave44b-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git50-fix-to-landed-wave44b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-fix-to-landed-wave44b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git50-fix-to-landed-wave44b-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work; the pre-existing
harness `opencode.json` edit (present before this row's first edit) is restored before commit
and never staged.
