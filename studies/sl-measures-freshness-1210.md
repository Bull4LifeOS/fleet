# SL-GOAL study: sl_measures summary freshness under missing/stale sources

Slug: `git46-sl-measures-freshness-1210` · Date: 2026-12-10 · Seat: git46 · Row: t_261210151452ea4d50

FILES: studies/sl-measures-freshness-1210.md (new)

Study date: 2026-12-10.
Row: t_261210151452ea4d50 (seat git46). Topic: how the landed SL-D
leader-numbers summary should flag freshness when a source is missing,
stale, empty, or carries no usable timestamp — flag, never zero — and
the ranked recipe for the follow-up builder row. This row changes this
file only; no code is edited here.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: a dated-source study to a ranked recipe on `sl_measures`
  summary freshness under missing/stale sources: prior-work-read list,
  dated sources table (>= 5 in-threshold), board-evidence tallies with
  timestamps where claimed, >= 3 scored options with a named winner,
  and the first executable builder step. File: this study only.
- BEST: reuse what is already proven in-repo — the SL-D embedded tool
  (`tests/test_sl_measures_summary.py:76-273`) and the git46 audit
  READY-PATCH (`tests/audit/test_sl_measures_summary_audit.py:40-117`)
  — and map its flag taxonomy against the external freshness pattern
  (newest in-data timestamp vs a threshold), instead of inventing a
  new freshness shape.
- DATA: read the three `sl_measures` files plus the study-freshness
  spec in this clone (list below, all read locally before any outside
  source was consulted). Measured today: the two summary test files
  run `16 passed, 14 xfailed`. No live `sl_measures.json` exists in
  this clone, so every behaviour below is fixture-proven, not
  live-proven. Board tallies: none claimed (see Board evidence).
- PLAN: (1) pin current missing/stale/empty/age-unknown behaviour with
  file:line; (2) date external freshness sources and state what each
  proves; (3) score 4 builder options; (4) name the winner and its
  first executable step with expected test output.
- DONE-10/10: prior-work list present; sources table >= 5 dated
  in-threshold rows; board section states actual counts read (zero is
  stated, not padded); recipe scores >= 3 options and names a winner;
  first builder step is a runnable command sequence; brief CHECK
  passes; `git status` shows only this file.

## Prior work read (in this clone, before searching outside)

1. `tests/test_sl_measures_summary.py` — SL-D study note and spec
   (`:1-56`: ASKS at `:4-9`, house pattern at `:10-14`, baseline and
   absent-source DATA at `:15-18`); the tool itself exists only as
   the READY-PATCH block `:76-273` (`BEGIN`/`END` markers `:76`,
   `:273`); its 8 tests at `:276-354`.
2. `tests/audit/test_sl_measures_summary_audit.py` — git46 audit row
   `t_261210141928ecd74f` (`:1`); status of the tool (not landed as
   `tools/sl_measures_summary.py`, `:3-9`); STUDY note (`:11-38`);
   the READY-PATCH recipe with per-fix test names (`:40-102`);
   recorded RESULTS (`:104-117`: embedded copy 8 passed / 14 xfailed,
   `--runxfail` 14 failed / 8 passed, temporarily-applied fixed tool
   22 passed); the 10 proven defect classes (`:119-135`) and honest
   negatives (`:137-149`). Loader prefers the landed tool, else the
   embedded copy (`:165-180`).
3. `tests/test_study_freshness_check.py` — the dated-source rules this
   study must obey: thresholds tool/model/API 60d, method 2y
   (`:4-10`, spec `:44-56`), hand-recomputed boundary values
   (`:21-25`, anchor test `:105-112`, PROVEN by plain date arithmetic
   there: 2026-04-01 is 61d before 2026-06-01, stale; 2026-04-02 is
   exactly 60d, fresh; exactly-2y is fresh).
4. `burst/KIT_PREAMBLE.txt:12` — FIRST-GO 5-part STUDY requirement
   this note follows.
5. House pattern cited by SL-D (`tests/test_sl_measures_summary.py:10-14`):
   pure render functions over plain dicts plus a thin `main` —
   `superleader/fleet_diff.py:338` (`render(diff)`) and
   `superleader/landing_runner.py:661` (`main(argv=None)`), verified
   present by grep.
6. `tests/test_lander_census.py:44-46` — cites the SL-D file only as
   the test-only-branch lander precedent; no freshness content.
7. Prior study slugs named in the brief (`sl-goal-studies.md`,
   `sl-goal-studies2.md`, `sl-goal-round3.md`, `sl-goal-fill9.md`,
   `sl-goal-fill12.md`): searched in this clone — no `studies/`
   directory exists (confirmed by `ls` and by
   `tests/test_study_freshness_check.py:18-19`), and no file mentions
   those slugs. They are therefore listed as searched-and-absent
   locally, not as read. This file is the first `studies/*.md`.

## Current behaviour: where freshness is honest, where it lies

Everything below is the embedded copy (`tests/test_sl_measures_summary.py:76-273`),
the only code that exists; there is no landed `tools/sl_measures_summary.py`
(audit `:3-9`).

Honest today (flag, never zero):

- Missing file: `_load_json` returns `MISSING: <name>`
  (`:198-202`), `_load_free_notes` likewise (`:213-219`); each metric
  renders `MISSING (<name>)`, never `0.0%` (`:165,170,174,183,194`;
  `_missing_line` docstring `:139-141` "named, never a zero");
  `main` still exits 0 (`:261-270`, pinned `:346-354`).
- Stale file: `_stale_flag` (`:102-112`) compares `generated_at`
  against `now` with a 7-day default (`:144,267`) and reports
  `STALE: <name> (age Xd > Yd)`; the measured value still renders
  (pinned `:318-324`), and fresh renders no flag (`:327-330`).
- Absence vs zero: a genuine `0/total` renders `0.0%`, a missing
  numerator/denominator renders `MISSING`; a missing prior renders
  `(no prior)`, never a zero delta (`:115-136`, pinned `:296-300`).
- Unreadable JSON or non-dict JSON: `UNREADABLE: <name>` (`:203-209`).

Silent-fresh today (the freshness holes this study is about):

- Present-but-empty source prints `OK`. A `{}` measures data has no
  `generated_at`, so `_stale_flag` returns `None` (`:104-108`) and
  the source line falls through to `OK` (`:154-157`) while every
  metric says `MISSING`. Audit defect 6
  (`tests/audit/test_sl_measures_summary_audit.py:81-84,129`),
  proposed fix `EMPTY: <name>` — not in the embedded copy.
- Present source with missing/unparseable `generated_at` prints
  `OK`: `_parse_ts` returns `None` (`:86-99`), `_stale_flag` returns
  `None` (`:106-108`), same fall-through to `OK`. Age is unknown,
  yet indistinguishable from fresh. Lowercase-`z` timestamps hit
  exactly this path and are never stale-checked (audit defect,
  `:131-132`).
- Future `generated_at` is never stale (negative age,
  `:109-111`); the audit lists this as probed and deliberately
  unclaimed (`:144-146`) — no spec exists yet, so a builder must pin
  one by test before claiming it.
- Fresh-but-ageing is invisible: a source 0.1d old and one 6.9d old
  both print a bare `OK` (`:156-157`); only stale sources show their
  age (`:111`). The reader cannot tell fresh from about-to-stale.
- Damaged typed values can kill the whole summary before any
  freshness flag prints: string `"0"` total divides by zero,
  non-numeric/non-finite/bool values crash or render `nan%`/`inf%`,
  float replans crash `%+d` formatting (audit defects 1-3,
  `:119-124`). A crashed summary flags nothing at all.

Proven arithmetic (flagged): age is `(now - stamp).total_seconds() /
86400.0` (`:109`), threshold comparison is strict `>` (`:110`), so
age exactly equal to the limit is fresh — the same boundary shape
hand-proven for the study-freshness tool
(`tests/test_study_freshness_check.py:105-112`). No other math in
this study is load-bearing.

## Board evidence: actual counts read

Board tallies are claimed only where notes were actually read, with
timestamps. In this clone, repo-wide search for `sl_measures`
(2026-12-10) finds exactly 3 files — `tests/test_sl_measures_summary.py`,
`tests/audit/test_sl_measures_summary_audit.py`, and the one-line
precedent citation in `tests/test_lander_census.py:44-46`. There are
0 board notes, 0 READY/FIX/HELP records, and 0 dated tallies
mentioning `sl_measures` readable locally; therefore no board tally
is claimed in this study. The dated numbers in those files are test
fixtures (e.g. `generated_at` 2026-12-10 in
`tests/test_sl_measures_summary.py:63-71`), labelled as fixtures
where used and never counted as board evidence. The one board-shaped
record embedded in-repo is the audit row id
`t_261210141928ecd74f` (`tests/audit/test_sl_measures_summary_audit.py:1`,
landed 2026-12-10, commit `8199395`): its RESULTS block (`:104-117`)
is the provenance for the 22-passed claim used in scoring below.

Test-run tally measured for this study (not board data):
`python3 -m pytest tests/test_sl_measures_summary.py tests/audit/test_sl_measures_summary_audit.py -q`
on 2026-12-10 -> `16 passed, 14 xfailed` (8 SL-D tests + 8 audit
guards passing; 14 audit defect tests xfailed pending the patch).

## Sources

| # | Source (type) | Date | What it proves for this recipe |
|---|---|---|---|
| 1 | tool: dbt freshness configuration docs, current branch, accessed 2026-12-10 | 2026-12-10 | Freshness = age of the newest `loaded_at_field` value vs `warn_after`/`error_after` thresholds; a resource with no freshness block is not checked, and `freshness: null` opts out explicitly. Pattern to borrow: threshold is per-source and opt-out is explicit, never silent. |
| 2 | tool: Soda freshness check docs, accessed 2026-12-10 | 2026-12-10 | Freshness check verifies data is not too old by measuring current time minus the most recent timestamp in a column against a `threshold` (`must_be_less_than`, unit hour/day). Pattern to borrow: age is computed from the newest in-data timestamp, not from file metadata. |
| 3 | tool: Great Expectations freshness use-case docs, accessed 2026-12-10 | 2026-12-10 | `ExpectColumnMaxToBeBetween` validates the most recent timestamp in a column lies in a now-relative range; combine max/min expectations for fuller coverage. Pattern to borrow: max-timestamp-vs-now is the freshness assertion; bounds are explicit. |
| 4 | tool: `tests/test_sl_measures_summary.py` SL-D suite, commit 4011015 | 2026-12-10 | The flag-don't-zero contract itself: missing named never 0 (`:303-315`), stale named with value shown (`:318-324`), exit 0 on absence (`:346-354`). |
| 5 | tool: `tests/audit/test_sl_measures_summary_audit.py` audit suite, commit 8199395 | 2026-12-10 | 14 defect tests RED-proven on the embedded copy and a READY-PATCH fix set that passed 22/22 when temporarily applied (`:104-117`); includes the `EMPTY:` fix for present-but-empty sources (`:81-84`). |
| 6 | tool: `tests/test_study_freshness_check.py` dated-source spec, commit 77a391d | 2026-12-10 | House freshness thresholds (tool/model/API 60d, method 2y) and the rule that a `Date:`/`Study date:` line is the reference, not a source (`:44-56`) — the dating discipline of this very study. |

External docs are dated by access (2026-12-10, current docs) because
the pages state no publication date; that limitation is stated here
rather than hidden. The three external sources agree on one pattern,
which is the load-bearing external claim: freshness is judged from
the newest timestamp *inside the data* (`loaded_at_field`, max
column timestamp) against an explicit threshold — never from the
absence of an error, and never silently assumed when no timestamp
exists. That is exactly the embedded copy's hole: no usable
`generated_at` currently degrades to `OK` instead of an explicit
unknown-age flag.

## Ranked recipe (builder follow-up, not done in this row)

Scoring: 1-5 per criterion, 25 max. Criteria: correctness across
missing/stale/empty/unknown-age states; crash-safety on damaged
input; smallness/risk of diff; existing test proof; preservation of
the landed contract (flag-by-name, value shown when stale, exit 0).

### Option A — land the audit READY-PATCH, plus two freshness flags (WINNER, 21/25)

Land `tools/sl_measures_summary.py` from the embedded block with the
audit's import/`__main__` completion and its per-test fixes
(`_num` guard, replans `%g`, `utf-8-sig`/`os.fsdecode`/case-insensitive
`.json`, naive-`now` as UTC, `_one_line`), then add the two flags the
audit does not cover but the external pattern demands:

- `AGE-UNKNOWN: <name>` when a present, non-empty source has no
  parseable `generated_at` (value still shown; `EMPTY` takes
  precedence for `{}`); covered by new red-first tests.
- Source line always shows known age (`OK (age 1.2d)`), so
  fresh-vs-about-to-stale is visible; a future `generated_at`
  renders `FUTURE: <name> (age -Xd)` with the value shown, pinned by
  a new test (this pins the spec the audit left unclaimed).

Freshness precedence per source (first match wins): `MISSING` >
`UNREADABLE` > `EMPTY` > `AGE-UNKNOWN`/`FUTURE` > `STALE` >
`OK (age Xd)`. Exit code stays 0 in all states. Scores: correctness
5, crash-safety 5, smallness 3, proof 4 (22 audit tests already
green on the temporary tool; the two new flags need new tests),
contract 4. Total 21/25.

### Option B — freshness-only minimal patch (16/25)

Add only `EMPTY`, `AGE-UNKNOWN`, and lowercase-`z` parsing; leave
the other audit defects xfailed. Scores: correctness 3,
crash-safety 1 (a `"0"` string total still crashes the summary, so
no flags print at all on damaged input), smallness 5, proof 2,
contract 5. Total 16/25. Rejected: it repairs the label while the
summary can still die before labelling.

### Option C — two-tier warn/error redesign (10/25)

Rework the format around a status enum with dbt-style
`warn_after`/`error_after` tiers and new output lines. Scores:
correctness 4, crash-safety 3, smallness 1, proof 1 (no tests exist
for the new shape), contract 1 (breaks every pinned render string
for a one-page summary). Total 10/25. Rejected for now: the two-tier
idea is sound later, but it spends the whole diff on format churn
while known crash defects sit unfixed.

### Option D — fail closed: exit non-zero on missing/stale (8/25)

Scores: correctness 2 (in this clone the live case is absence, so
the tool would always fail), crash-safety 3, smallness 4, proof 1,
contract 0 (breaks the pinned `main == 0` behaviour,
`tests/test_sl_measures_summary.py:354`). Rejected: absence is
already reported in-band; the landed contract is report-not-fail.

Winner: Option A. It is the only option that makes every freshness
state explicit (missing, unreadable, empty, age-unknown, future,
stale, fresh-with-age) without breaking the pinned contract, and
most of its code already exists as a proven patch rather than new
writing. File-mtime fallback was considered and rejected inside
Option A: copying or touching a file changes mtime without
regenerating data, so mtime would fabricate freshness — the
external sources judge the newest in-data timestamp, and when that
is absent the honest flag is `AGE-UNKNOWN`, not a guessed age.

### First executable builder step (Option A, test-first)

1. Create `tools/sl_measures_summary.py` verbatim from
   `tests/test_sl_measures_summary.py:76-273`, adding only the
   missing imports (`json`, `math`, `os`,
   `from datetime import datetime, timezone`) and the `__main__`
   guard (audit defect D14, `tests/audit/test_sl_measures_summary_audit.py:46-56`).
2. Red proof: `python3 -m pytest tests/audit/test_sl_measures_summary_audit.py --runxfail -q`
   -> expect `14 failed, 8 passed` (the unmodified-copy result
   recorded at `tests/audit/test_sl_measures_summary_audit.py:106-107`).
3. Apply the audit fixes in its listed order (`:57-99`), re-run the
   same command -> expect `22 passed`; then remove the
   `xfail(strict=True)` marks (`:191-194`) and de-embed the block
   from the SL-D test file per its own READY-PATCH note
   (`tests/test_sl_measures_summary.py:37-45`).
4. Red-first additions for `AGE-UNKNOWN`, `FUTURE`, and `OK (age Xd)`
   (new tests in the landed tool's test file, watched failing
   before the flags are implemented), then implement to green.
5. Full suite `python3 -m pytest -q` green; smoke:
   `python3 tools/sl_measures_summary.py` with absent sources exits
   0 printing the `MISSING:` lines.

## Limits of this study

- No live `sl_measures.json` or free-leader notes exist in this
  clone (`tests/test_sl_measures_summary.py:15-18`); every behaviour
  claim is fixture- or audit-proven, none is live-proven.
- External sources are access-dated (2026-12-10), not
  publication-dated; the pages state no publication date.
- `AGE-UNKNOWN`/`FUTURE`/age-on-OK are proposals: no test or spec
  pins them yet, and the audit deliberately left future timestamps
  unclaimed (`tests/audit/test_sl_measures_summary_audit.py:144-146`).
  The builder must pin them red-first, per step 4 above.
- Board evidence readable locally is zero notes; if the board
  system holds READY/FIX notes for SL-D beyond this clone, they were
  out of reach here and are not counted.

## FILES
studies/sl-measures-freshness-1210.md (new)

## Check

`test -s studies/sl-measures-freshness-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/sl-measures-freshness-1210.md) -ge 5`
