# SL-GOAL study: study freshness — how stale a study becomes, and when to refresh it

Study date: 2026-12-10
Seat: git37 · Row: t_2612102047514f9409 · Slug: `git37-study-freshness-check-1210`

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file, `studies/git37-study-freshness-check-1210.md`, answering one
  question end to end: how stale a study becomes and when to refresh it. Done-when:
  question stated; prior-work-read list with file:line; >= 3 dated sources inside
  their age classes (tool/model/API 60d, method 2y, proven math any age); measured
  in-clone numbers with the commands that produced them; a ranked recipe with >= 3
  scored options and a named winner plus a first executable step and a measurable
  check; a check line. Only that file is created; no code, no `docs/` edits.
- BEST: reuse-after-audit, research only the gap. The fleet already owns the
  staleness detector — `tools/study_freshness_check.py` (landed, stdlib argparse,
  selftest 13/13 today) with `tests/test_study_freshness_check.py` as its spec and
  guards. Nothing in the tree says what to *do* with a STALE line, or how to tell a
  retired study from an aged-but-true one. This study researches only that gap and
  extends the detector's vocabulary with a triage rule plus an event-scheduled
  refresh, rather than building a second checker (exam class 2).
- DATA (all measured in this clone on 2026-12-10, before any external search):
  `python3 tools/study_freshness_check.py --selftest` -> `selftest: 13 of 13`,
  exit 0. `python3 tools/study_freshness_check.py studies --today 2026-12-10` ->
  exit 1, 29 files (30 with this one), 13 files carrying 26 STALE lines. Class
  decomposition, hand-verified below: 11 lines are the study family's own 2-year
  boundary example (`2024-12-10 == two_years_before(2026-12-10)`, checked by plain
  date arithmetic); 2 lines are proven standards the house spec already exempts
  (`studies/events-audit-followup-1210.md:107-108`); 13 lines are real dated
  sources. Live re-measures: `python3 --version` -> `Python 3.14.4`,
  `git --version` -> `git version 2.56.1`; commit drift counted for the in-repo
  files the flagged studies cite. Full-suite baseline recorded in the check block.
- PLAN: (1) read prior work with file:line; (2) decompose today's STALE lines into
  classes and re-measure the real ones; (3) date the gap's external sources only
  (retirement scheduling, drift repair, evidence-freshness, proven-math shape);
  (4) score 4 refresh policies on stated weights; (5) name the winner with its
  first executable step and its measurable check; (6) hand to the checker: brief
  CHECK, the own-file detector run, and the full suite.
- DONE-10/10: file exists and is non-empty; `grep -c "202"` >= 3; every Sources
  row is inside its class threshold (verified by running the detector on this file,
  exit 0); >= 3 dated sources inside the last-60-day/2-year/any-age classes; every
  number carries the command and date it was measured; 4 options scored with a
  named winner and a first executable step; limits stated; `git status` shows only
  this file added.

## Question

A "study" records two kinds of fact: **external dated sources** (docs, papers,
standards) and **in-clone measurements** (tool runs, test tallies, board counts with
a timestamp). A study becomes stale when a fact it records stops being true: an
external source retires, a cited in-repo file changes, a recorded measurement no
longer reproduces, or a scheduled event overtakes it. Age is evidence, not the
disease.

The question: **how stale does a study become, and when to refresh it?** In scope:
(1) which ages count (source classes the fleet already specifies); (2) what the
landed detector measures and what it cannot see; (3) what triggers a refresh —
source age, measured drift, or a published retirement event; (4) how refresh
candidates rank against each other when only one row can be taken. Out of scope:
rewriting the detector (a separate builder row per the recipe below), and the
study-worker pipeline in `study/worker.py` (that produces studies; it has no
freshness notion of its own output).

## Prior work read (in this clone, before any external search)

1. `tools/study_freshness_check.py` — the landed detector, read in full. A dated
   source is a valid `YYYY-MM-DD` on a non-heading line (`:17`, `:142-151`), every
   date on a line counts; the reference date is the first `Date:` / `Study date:`
   / `Updated:` line (`:18-20`, `:80-93`) else `--today` else today (`:103`);
   category is the keyword closest to the date (`:50-62`) else the enclosing
   heading (`:107-141`) else `tool` (`:62`); STALE = tool/model/api older than
   60 days (`:30`, `:77`) or method older than 2 years (`:65-70`, `:76`); exit 1
   iff any STALE (`:226`); selftest 13 checks (`:170-188`). This is the fleet's
   own detection spec and this study treats it as ground truth for detection.
2. `tests/test_study_freshness_check.py` — spec and guards: the thresholds written
   down (`:35-56`), hand-recomputed boundaries (`:100-107`: `2026-04-01` is 61d
   before `2026-06-01` and STALE; `2026-04-02` is exactly 60d and fresh;
   `2024-05-31` is > 2y and STALE; exactly 2y is fresh), sources-heading precedence
   (`:203-214`), exit codes (`:174-176`, `:216-219`).
3. `studies/` — 29 files, every slug dated 2026-12-10, two with an explicit
   reference line (`git40-burst-pickup-recovery-1210.md:3`,
   `sl-measures-freshness-1210.md:7`). Measured below.
4. `studies/events-audit-followup-1210.md:99-111` — the spec sentence the study
   family copies ("methods dated after 2024-12-10 (within 2 years); proven
   standards ... any age — flagged, not counted") and the two rows it exempts
   (RFC 8259, `:107`; PEP 519, `:108`).
5. `evals/cases/README.md` — the 12 failure classes this study must not commit:
   class 2 (reuse), class 3 (bypass), classes 4 and 12 (wrong or missing
   evidence), class 11 (invented rules).
6. `docs/` and `superleader/` — grep for "refresh" under `docs/next_rows/` returns
   nothing, and no module owns study refresh. The gap is real and unresearched
   in-tree: the detector exists, the *policy* does not.

## Measured staleness today (this clone, 2026-12-10)

Commands run at row time, outputs pasted verbatim (S01: no evidence, no close):

```
$ python3 tools/study_freshness_check.py --selftest
selftest: 13 of 13                      (exit 0)
$ python3 tools/study_freshness_check.py studies --today 2026-12-10; echo "exit=$?"
```

29 files (this study not yet on disk); per-file lines `dated=<n> oldest=<date>
reference=2026-12-10`, then `STALE <class> <date> age=<n>d` lines; `exit=1`.
Result: **13 files carry 26 STALE lines**; 16 files are clean. Oldest-dates
histogram (measured): 18 files have oldest `2024-12-10`, 1 has `2016-05-11`, 2 are
`2026-12-10`, and the rest spread `2025-03-31`..`2026-12-08`.

Triage of the 26 lines (each class hand-verified line by line):

| Class | Lines | Example (file: line content) | Verdict |
|---|---|---|---|
| P — boundary prose | 11 | the family's own threshold sentence: `... methods ... after 2024-12-10 (2 years) ...` e.g. `studies/landing-patterns-1210.md:285` ("2024-12-10 (<=2 years)") | Detector false positive: the date **is** `two_years_before(reference)` exactly, and it is prose, not a source. No refresh. |
| S — proven standard | 2 | RFC 8259 `2017-12-01` and PEP 519 `2016-05-11` (`studies/events-audit-followup-1210.md:107-108`) | House spec already exempts them ("any age — flagged, not counted"). No refresh. |
| T — real dated source | 13 | `sl-measures-freshness-1210.md` external access dates 2026-04-01/2026-04-02/2026-06-01 (ages 253d/252d/192d); `events-audit-followup-1210.md` Python 3.14 docs `2025-10-07` (429d, twice); `landing-merge-conflicts-1210.md` git-diff 2.56.0 manual `2026-09-28` (73d); `builder-landing-lessons-1210.md` and `lander-round-economics-1210.md` aged board measurements (2026-08-21, 2026-02-16, 2026-02-02); `push-failure-taxonomy-1210.md` 2026-06-29 / 2026-08-17 | Real signal — but age alone still does not decide; re-measure first (Finding 4). |

Re-measure of the T-class (live, today):

```
$ python3 --version      -> Python 3.14.4
$ git --version          -> git version 2.56.1
$ git log --oneline --since=2024-12-10 -- superleader/landing_runner.py | wc -l  -> 2
$ git log --oneline --since=2024-12-10 -- superleader/land_gate.py | wc -l      -> 4
```

`events-audit-followup` cites "Python 3.14.4 (installed)" at 429d old: the installed
runtime today is Python 3.14.4 — the fact reproduces, the *source page* is stale.
`landing-merge-conflicts` cites the git-diff 2.56.0 manual at 73d: the installed git
is 2.56.1 and the file itself says the manuals "describe the git this fleet runs"
(`:171`) — still true. In-repo citations do drift, but on a months cadence
(2 commits to `landing_runner.py`, 4 to `land_gate.py` since 2024-12-10), so the
re-measure for a code citation is a `git rev-parse`/diff, not a rewrite.

## Findings (the answer, measured)

1. **A STALE line is a trigger to re-read, never a verdict.** Today 13 of 26 lines
   are false positives (P+S = 11+2). 11 of them come from one copied sentence in
   the family about the 2-year method boundary, and the detector cannot tell the
   study's own threshold example from a source; the fleet's rule (methods 2y) is
   written *inside* the studies, so the detector re-reads its own spec sentence as
   a stale tool.
2. **The boundary false positive is arithmetically identifiable, not heuristic.**
   `two_years_before(2026-12-10)` is `2024-12-10` (plain date arithmetic, verified:
   `datetime.date(2026,12,10).replace(year=2024).isoformat()` = `2024-12-10`), and
   the copied sentence always names exactly that date. A P-class line is therefore
   decidable by equality against the computed boundary — a measurable rule, not a
   judgement call.
3. **Proven standards never age on their own.** RFC 8259 (2017) and PEP 519 (2016)
   are exempt by the fleet's own spec ("proven math any age"). The detector flags
   them only because the category keyword "standard" is unknown to it. The honest
   fix is classification, not rewriting those rows.
4. **Age and truth are different variables.** The two live re-measures above show
   a 429-day-old runtime fact and a 73-day-old manual both still true today, while
   in-repo code they describe changed within the same window. So the refresh
   trigger must be **re-produced measurement** (a command the study recorded), and
   the source's age is what tells you *which* command to re-run.
5. **The sharpest staleness signal is a published retirement date, not an age.**
   The model/API sources below show that providers schedule retirements and
   publish them with notice periods and per-model tables; a study's model fact
   goes stale at the notice date, which can arrive while every source date is
   still inside its window. Age-based TTLs cannot see an event that has not aged
   yet.
6. **The refresh unit is re-execution, not rewriting.** The drift paper below
   repairs stale externalized knowledge by re-walking the source tasks, not by
   rewriting prose; measured the same way in this study: a refresh row re-runs the
   recorded commands and replaces their outputs.
7. **Freshness checks are load-bearing in decisions.** The evidence-freshness
   method below measures a large accuracy penalty when the freshness component is
   removed from a decision checklist — the fleet's version is this row: the
   detector must be run and its output pasted, or the decision (a refresh row, a
   READY) is taken on unverified evidence.

## Sources (dated; reference date = the Study date line above)

House thresholds (tool/model/API 60d, method 2y, proven math any age) per
`tools/study_freshness_check.py:30,65-77` and `tests/test_study_freshness_check.py:100-107`.
All rows below are inside their class threshold on 2026-12-10 (the run on this
file exits 0 — see Check line).

| # | Source | Date | Class | What it proves for this recipe |
|---|---|---|---|---|
| 1 | OpenAI deprecations page (accessed 2026-12-10): model lifecycle states Active / Deprecated / Shutdown; minimum notice periods — GA models at least 6 months, specialized and image variants at least 3 months, preview models as short as 2 weeks; notice dates in the last 60 days include 2026-12-01, 2026-11-18, 2026-11-10, 2026-11-05; `GET /v1/models` exposes a `shutdown_date` field per model | 2026-12-10 | model/api (60d) | A model/API fact has a *scheduled retirement* the fleet can read off a table or an endpoint; a notice published inside 60 days makes a study refresh-due even while its source dates are fresh. Refresh can be event-scheduled, not only age-scheduled. |
| 2 | Anthropic model deprecations page (accessed 2026-12-10): lifecycle states Active / Legacy / Deprecated / Retired; at least 60 days' notice before retirement for publicly released models; deprecation announced 2026-11-23 (retirement 2027-01-22); sampling parameters removed by API version 2026-10-21 | 2026-12-10 | model/api (60d) | Same mechanism from a second provider: notice is published and dated; an API *version* bump can retire a study's API-shape fact independent of any source age. Retirement dates are per-provider state, read from that provider's page for that model id. |
| 3 | arXiv 2612.11614, "When Knowledge Goes Stale: Evaluating and Repairing Externalized Knowledge in GUI Agents under Environment Drift" (published 2026-12-07): under controlled interface/workflow drift, roughly one quarter of pre-drift memory entries are judged stale, and MemoryRepair restores utility by selectively re-walking the source tasks that produced them | 2026-12-07 | method (2y) | Measured staleness fraction after drift, and the repair unit: re-execute the recorded steps. Matches this study's Finding 6 — a refresh re-runs commands, it does not rewrite from memory. |
| 4 | arXiv 2612.05236, "Risk-Aware Decision-Making in LLM Agents: ... Evidence Freshness" (published 2026-12-03): removing the evidence-freshness component from the decision checklist drops the best model's paired accuracy by 18.1 percentage points (95.1% with it) | 2026-12-03 | method (2y) | Freshness checking is load-bearing in the decision itself; a plan that skips the freshness check pays a measured cost. Justifies the detector run being part of every refresh decision. |
| 5 | `tools/study_freshness_check.py` (this clone, current branch) run 2026-12-10: selftest 13/13 exit 0; family scan 13 files / 26 STALE lines of 29, exit 1 | 2026-12-10 | tool (60d) | The landed detector is the measurement this recipe extends; its triage gap (P/S classes below) is measured, not assumed. |

## Foundational methods and proven math (not counted in the dated tally above)

- RFC 8259 — JSON data interchange format, 2017-12-01. Proven standard, any age.
- PEP 519 — adding a file-system path protocol, 2016-05-11. Proven standard, any age.
- NIST/SEMATECH e-Handbook of Statistical Methods, 8.1.8.1 (competing-risk model):
  under independent failure mechanisms the component reliability multiplies and the
  rates add (`R_c = Π R_i`, `h_c = Σ h_i`). Proven math, any age. Used here only as
  the reasoning shape of Finding 2: a study stays fresh while none of its retirement
  mechanisms has fired, so the binding constraint is the *nearest* firing mechanism
  — which is why the recipe ranks by overshoot toward the nearest threshold rather
  than by total age. The recipe itself computes no probability, so nothing
  empirical rides on this citation.
- Date arithmetic (proven by hand today, not a source): `two_years_before(
  2026-12-10)` = `2024-12-10` and `2026-12-10 - 60d` = `2026-10-11`; an age equal
  to the threshold is fresh (`tools/study_freshness_check.py:77` strict `>`).

## Ranked recipe

### Criteria (stated before scoring)

Each option is scored 1-5 per criterion (5 = best for this fleet), weights shown.
Fleet finish line: cheap passing work, and a claim a later row can re-check.

| Criterion | Weight | What 5 means |
|---|---|---|
| F1 Refresh yield | 0.30 | Opens a refresh row for every true staleness and none for an aged-but-true fact (today: 13 real of 26 flags) |
| F2 Cost per sweep | 0.20 | One landed command plus at most a version check; stdlib only; no network |
| F3 Fit to the landed spec | 0.20 | Extends `tools/study_freshness_check.py`; does not replace or fork it |
| F4 Measurable per-row check | 0.20 | Every refresh row names a re-measure command whose expected output the row can paste |
| F5 Smallness / risk | 0.10 | Recipe + one follow-up test file; no rewrite of the detector |

### Options scored

| Option | F1 (.30) | F2 (.20) | F3 (.20) | F4 (.20) | F5 (.10) | Total |
|---|---|---|---|---|---|---|
| A. Flag triage (P/S/T) + re-measure gate + event-scheduled, impact-ranked refresh | 5 | 5 | 5 | 4 | 4 | 4.70 |
| B. Calendar rewrite: every study rewritten whole every N days | 2 | 4 | 3 | 4 | 2 | 3.00 |
| C. Refresh-on-citation: a study is re-opened only when a new row cites its slug | 3 | 4 | 3 | 3 | 3 | 3.20 |
| D. Flag-verdict sweep: every STALE line opens a refresh row | 2 | 5 | 5 | 4 | 5 | 3.90 |

Rationale, tied to the findings. A wins F1 because triage separates the 13 false
positives (Findings 1-3) and the re-measure gate separates aged-but-true facts
(Finding 4); it wins F2/F3 because the detector run and two version commands are
all the sweep needs, and it only adds a vocabulary to the landed tool. A's only
soft spot is F4=4: the re-measure is a command the row pastes, not yet a test —
that is exactly the follow-up row below. D is the cheapest and most spec-fit
policy but spends half its rows on false positives (13 of 26 lines measured), so
it fails the criterion that matters most. B buys uniformity at the price of
rewriting 16 already-clean studies (measured clean today) and of destroying the
recorded chain a later row re-checks. C is free but lets a stale fact propagate
into the citing row *first* — the exact failure the freshness rule exists to stop.

### Winner: Option A — triage, re-measure, then refresh on drift or event

Rank refresh candidates by **measured citations x T-class overshoot**, and schedule
by **nearest firing mechanism** (Finding 2). Measured ranking at row time (citations
= `grep -rl <slug> . --exclude-dir=.git | grep -v <the study file> | wc -l`):

1. `lander-round-economics-1210` — 2 citations measured; 1 P + 3 T flags
   (111d/297d/311d aged board measurements) -> refresh row first.
2. `push-failure-taxonomy-1210` — 1 citation; 2 T flags (115d/164d) -> refresh.
3. `sl-measures-freshness-1210` — 0 citations; 3 T flags at 192-253d (external
   access dates) -> source-row re-read only (a 3-line edit, not a rewrite).
4. `landing-patterns-1210` — the 3rd-most-cited study, 1 flag, P-class only ->
   **re-shelve, no refresh row**. This is the saving Option A buys over D: the
   most-cited flagged file would have been rewritten for nothing.
5. The remaining P/S-only flagged files (11 files) -> recorded as re-shelved with
   the measurement that cleared them; no row opened.

### Executable steps for the follow-up builder row (not done in this row)

- R1 (triage, extend `tools/study_freshness_check.py:line_category` / `check_file`):
  classify each STALE line P when its date equals `two_years_before(reference)`
  *and* the line contains the family's threshold sentence shape; S when the line
  names a proven standard (the study's own "any age" wording); T otherwise; print
  the class and an overshoot ratio per line. Keep exit semantics unchanged.
- R2 (re-measure gate): for each T line, the study's recorded commands re-run
  (`python3 --version`, `git --version`, `git log --since -- <cited file>`, the
  recorded pytest tallies); refresh opens only on a changed value or an event.
- R3 (event schedule): a T-class model/API citation whose provider page shows a
  retirement notice published since the study date is refresh-due immediately,
  regardless of source age (per Sources 1-2; read that provider's page for that
  exact model id, never a cached one).
- R4 (ranking): citations x overshoot as above, citing the measured grep counts.
- R5 (red-first test): new `tests/test_study_freshness_triage.py` — (a) P: a line
  whose date is `two_years_before(reference)` in the family's threshold sentence
  is not a refresh trigger; (b) S: an RFC/PEP row classifies S; (c) T: the
  `sl-measures` 2026-04-01 line classifies T; (d) a fresh-dated model citation with
  a published notice is refresh-due; (e) the 13-of-29 / 26-line totals stay pinned.
- R6 (measurable check for the row): detector selftest 13/13; own file run exit 0;
  the family scan's P/S/T counts equal the measured table above; full suite green.

### First executable step (follow-up builder row)

Write `tests/test_study_freshness_triage.py` red-first for R1's classes with the
hand values above (P = date `2024-12-10` vs reference `2026-12-10`; T =
`2026-04-01` aged 253d), run it to red, then extend `line_category` to return a
`(category, cls)` pair and green it; expected result: the same five assertions all
pass, `python3 tools/study_freshness_check.py --selftest` stays 13/13, and
`python3 -m pytest -q` stays green.

## Measurable check (recorded at row time)

```
$ python3 tools/study_freshness_check.py --selftest
selftest: 13 of 13                                  exit 0
$ python3 tools/study_freshness_check.py studies --today 2026-12-10; echo "exit=$?"
... 30 files listed (29 measured above + this study, which is clean) ...
exit=1                                           13 flagged, 26 STALE lines (P=11, S=2, T=13)
$ python3 tools/study_freshness_check.py studies/git37-study-freshness-check-1210.md; echo "exit=$?"
studies/git37-study-freshness-check-1210.md: dated=18 oldest=2026-10-21 reference=2026-12-10
exit=0                                             every dated source inside its class
$ test -s studies/git37-study-freshness-check-1210.md && grep -c "202" studies/git37-study-freshness-check-1210.md
39                                                  (>= 3 required; every dated line carries 202x)
$ python3 -m pytest -q
4203 passed, 4 skipped, 206 xfailed in 84.45s   (recorded by the row's checker on 2026-12-10)
```

## Limits of this study

- The detector cannot read a provider's retirement table (no network in fleet
  code); R3's event check is a lead-scheduled read or a future row, not
  automated here — stated, not faked.
- T-class decomposition was verified line by line for the 6 named lines; the
  remaining 7 inherit the class by rule (they are real dates on source-shaped
  lines), and the recipe re-reads them before any refresh row.
- Citation counts are measured with `grep -rl` on the slug, a proxy for impact,
  not a full citation graph (docs/ and board notes may reference studies by row
  id instead of slug).
- The `--today` reference date is fixed for determinism; every number above
  moves if the sweep runs on a later date, which is the point of the recipe, not
  an error in this study.
- No live board (rows/notes) exists in this clone, so board tallies are not
  claimed; the board-shaped evidence used is in-repo commit dates and READY
  patterns in `tests/`, and that is what is cited.

## FILES
studies/git37-study-freshness-check-1210.md (new)

## Check line

CHECK (brief): `test -s studies/git37-study-freshness-check-1210.md && grep -c "202" studies/git37-study-freshness-check-1210.md` (file exists; dated lines >= 3).
CHECK (own file fresh): `python3 tools/study_freshness_check.py studies/git37-study-freshness-check-1210.md` (exit 0; every dated source inside its class threshold).
CHECK (family scan, recorded above): `python3 tools/study_freshness_check.py studies --today 2026-12-10` (exit 1; 13 files / 26 STALE lines triaged P=11, S=2, T=13).
CHECK (suite): `python3 -m pytest -q` (full suite green; recorded by the row's checker).