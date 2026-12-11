# Studies freshness audit (1210): 75-file family scan, checker scope bugs, ranked stale list

Study date: 2026-12-10 · Row: t_261210235734aa31fe · Seat: git44 · Slug: study-freshness-audit-1210 · Reference date for every age below: 2026-12-10 (the family reference; the one exception is named in F9)

## STUDY note (FIRST-GO, written before the first edit)

- **ASKS:** Sample the existing `studies/` files for dated-source compliance (tool/data 60d, method 2y, proven math any age named); apply, do not rebuild, `tools/study_freshness_check.py` if present; produce a stale list ranked by reuse risk; evidence = artifact name + at-time; >=5 dated rows in class; ranked recipe (first = do first). Nearest predecessor is `studies/git37-study-freshness-check-1210.md` (29-file family then; 75 now) — study only the gap since that scan.
- **BEST:** Reuse-after-audit, not a second checker (exam class 2): the tool is present and selftests green, so this row re-runs it family-wide, triages every STALE line by context, and simulates the three fixes git37's recipe named but never landed (prose-boundary class, proven-standard class, scope) before ranking any file edit.
- **DATA (all measured in this clone on 2026-12-10, before any edit):** `python3 tools/study_freshness_check.py --selftest` -> `selftest: 13 of 13`, exit 0. `python3 tools/study_freshness_check.py studies --today 2026-12-10` -> exit 1, 75 files, 23 files carrying 68 STALE lines (tool 60, model 4, api 3, method 1). Scoped counts (`dated=`, Sources-section occurrences): >=5 in 73/75 files; exceptions `git40-burst-pickup-recovery-1210.md` dated=3 and `git46-measures-summary-refresh-1210b.md` dated=4. Whole-file date occurrences are >=5 in 75/75 (minimum 7), so the brief grep check and the tool count different things (F1/F9). Three recomputed variants of the tool's own logic (stdlib import, same dates/categories): scope-fix -> 55 lines/22 files; +proven-exempt -> 40/21; +boundary-exempt -> 28/14, and all 28 remaining lines are triaged by hand in F6.
- **PLAN:** (1) read prior work with file:line; (2) run the tool family-wide and per-variant; (3) hand-triage every remaining STALE line to its author label; (4) rank reuse risk by cited-in count + load-bearing vs flagged; (5) write this file only; checker re-runs the brief grep, the tool on this file, the family scan, and the full suite.
- **DONE-10/10:** Evidence table with artifact + at-time for every number; >=5 dated rows in class below; stale list ranked by reuse risk with the first item = do first; `git status` shows only this file added (`opencode.json` was harness-dirtied before this row started and is not staged); checker output recorded in the row READY note.

Note on placement: `burst/KIT_PREAMBLE.txt:12` names `tools/test_study_door.py` as the FIRST-GO check; that file and `tests/test_study_door.py` are both absent in this clone (`tools/` holds only the freshness checker), so the note lives here, as the landed studies do (`studies/git37-study-freshness-check-1210.md:1-44`).

## Question

For the 75 files now in `studies/`: how many actually meet the dated-source rule (tool/data/model/API within 60d of the study reference, method within 2y, proven math/standards any age when flagged), which flagged lines are real staleness versus checker artefacts, and which stale files are most dangerous to reuse — ranked so a leader fixes the riskiest first and re-shelves the rest without a rewrite?

## Prior work read (fleet holdings, this clone, 2026-12-10)

1. `studies/git37-study-freshness-check-1210.md` — the predecessor: family of 29, 13 files / 26 STALE lines triaged P=11 (boundary prose), S=2 (proven standards), T=13 (real); builder recipe R1-R6 at `:258-288` (triage classes in the tool, red-first `tests/test_study_freshness_triage.py`). None of R1-R5 landed: the tool still has only the 4 keyword classes (`tools/study_freshness_check.py:23-28`) and no triage test file exists. Gap this row studies: the family grew 29 -> 75 and the checker gained three scope/class failure modes git37 did not name (F3, F7).
2. `tools/study_freshness_check.py` — present, sole file in `tools/`. Classes `tool|model|api|method` (`:23-28`); tool limit 60d (`:30`); method stale iff before `two_years_before(reference)` (`:65-77`); exactly-at-threshold fresh (`:77`); dated lines counted only under a Sources heading when one exists (`:104-137`); reference = first `Date:`/`Study date:`/`Updated:` line else `--today` else today (`:80-103`); per-file summary + one STALE line per stale date, exit 1 if any stale else 0 (`:222-226`).
3. `tests/test_study_freshness_check.py` —_threshold anchors hand-recomputed (`:100-107`: 2026-04-01 is 61d before 2026-06-01 stale, 2026-04-02 exactly 60d fresh, exactly-2y fresh); the Sources-section preference test (`:203-213`) uses synthetic title `# S`, so it cannot see the H1-trigger bug in F3.
4. `studies/sl-measures-freshness-1210.md` — cited by git37 as a T-class example (its 2026-04-01/02 + 2026-06-01 dates at `:63`); re-audit below shows those dates sit in Prior-work prose and are counted only because the file's H1 contains the word this checker keys on (F3) — a correction to git37 R5(c), stated explicitly rather than inherited.
5. `studies/git40-burst-pickup-recovery-1210.md:37-47` and `studies/git46-measures-summary-refresh-1210b.md:156-170` — the two dated<5 files: 3 and 4 table rows, each row's date 2026-12-10 (fresh, just too few).

## Sources

Age classes per the brief: tool/data/model/API rows within 60 days of 2026-12-10; method rows within 2 years; proven items any age, flagged in the next section and not counted here. Every row below was read or run on 2026-12-10, so under any class its age is 0 days.

| # | Row (artifact read/run 2026-12-10) | Date | Class | Proves |
|---|---|---|---|---|
| 1 | tool: `tools/study_freshness_check.py` family scan, `--today 2026-12-10` | 2026-12-10 | tool, 60d | 75 files, 73 with dated>=5, 23 files / 68 STALE lines, exit 1 (F1-F2) |
| 2 | tool: `tools/study_freshness_check.py --selftest` | 2026-12-10 | tool, 60d | `selftest: 13 of 13`, exit 0 — the checker runs; its failures are classification/scope, not crashes |
| 3 | tool: `tests/test_study_freshness_check.py` (threshold anchors + Sources-preference test) | 2026-12-10 | tool, 60d | 60d/2y boundary semantics and the coverage gap in the scope test (F10) |
| 4 | method: `studies/git37-study-freshness-check-1210.md` (predecessor scan + R1-R6) | 2026-12-10 | method, 2y | 29-file baseline, P/S/T triage method, the unlanded fix recipe this row extends |
| 5 | tool: `studies/` directory enumeration + per-file `dated=` tally | 2026-12-10 | tool, 60d | 75 files; dated<5 exceptions git40 (=3) and git46 (=4); fresh>=5 in 73/75 (F1) |
| 6 | method: scoped-variant recomputation (tool logic imported, stdlib only): head-fix, +proven-exempt, +boundary-exempt | 2026-12-10 | method, 2y | 68 -> 55 -> 40 -> 28 STALE lines; attribution 13 scope + 15 proven/boundary-mention + 12 boundary (F3-F6) |
| 7 | tool: citation proxy — slug substring search over 510 .md/.py/.txt files in studies/tests/docs/superleader/burst | 2026-12-10 | tool, 60d | cited-in counts used only to rank reuse risk (F8); stated as a proxy, not a citation graph |
| 8 | method: hand triage of the 28 remaining STALE lines against each row's author-printed age class | 2026-12-10 | method, 2y | 20 author-method misclassified + 6 author-flagged not-counted/rejected + 2 author `tool, 2y` (F6) |

## Foundational methods

Flagged proven items, any age, not counted toward the dated tally above:

- Date arithmetic anchors (proven by plain calendar math, pinned at `tests/test_study_freshness_check.py:104-107`): 2026-04-01 is 61 days before 2026-06-01 (STALE as a tool row); 2026-04-02 is exactly 60d (fresh); 2024-06-01 is exactly 2 years before 2026-06-01 (fresh as a method). The family boundary date for reference 2026-12-10 is therefore 2024-12-10, and a prose mention of that boundary is not a dated row (F5).
- Proven standards already exempted by house wording in the family: RFC 8259 (2017-12-01) and PEP 519 (2016-05-11) at `studies/events-audit-followup-1210.md:107-108`, each printed "Proven standard, any age — flagged, not counted" — the correct pattern, which the checker still counts because the rows sit inside its counted section (F4).

## Findings

Evidence below is artifact + at-time (all reads/runs 2026-12-10 unless a row says otherwise); no board rows exist in this clone, so no board tallies are claimed.

### F1 — Compliance headline: two different checks, two different verdicts

| Measure (2026-12-10) | Result |
|---|---|
| Files in `studies/` | 75 measured before this file was created, 76 on rescan including this clean file (git37 measured 29 on 2026-12-10 earlier in the day) |
| Tool-scoped `dated>=5` | 73/75 — exceptions `git40-burst-pickup-recovery-1210.md` dated=3, `git46-measures-summary-refresh-1210b.md` dated=4 |
| Fresh dated rows (`dated` minus STALE lines) >=5 | 73/75 — same two exceptions; the next-lowest are exactly 5 (`git4-burst-restart-detection-1210.md`, `git44-notify-audit-round-1210.md`, both dated=5, 0 stale) |
| Whole-file date occurrences >=5 (the brief CHECK shape) | 75/75, minimum 7 (git40, git46) — the brief grep passes files the tool fails |

So the family is compliant on freshness of what it cites, with two files short on count, not age. Median `dated=` is 13, maximum 30 (`git23-open-goal-monitor-1210.md`).

### F2 — Raw checker verdict: 23 files, 68 STALE lines, four failure modes

`python3 tools/study_freshness_check.py studies --today 2026-12-10` exits 1: 68 STALE lines (tool 60, model 4, api 3, method 1) across 23 files, worst-first kelly-sizing (11), volatility-estimators (6), then five files at 4. Hand decomposition of all 68 (variants in F3-F6, each line attributed once): 13 scope artefacts + 11 proven rows + 16 boundary-prose mentions + 20 author-method misclassifications + 6 author-flagged not-counted/rejected rows + 2 author `tool, 2y` rows = 68. **Zero** of the 68 is an unflagged, load-bearing stale tool/model row counted toward its file's quota. That is the headline correction to a naive reading of exit 1.

### F3 — Scope bug: the word in a heading opens the counted section, and some triggers never close it

Mechanics (`tools/study_freshness_check.py:127-132`): any heading whose text matches `\bsources?\b` sets `in_sources=True`; it clears only at a heading of level <= the trigger's level. Three measured consequences:

1. **H1 trigger (9 files).** An H1 containing source(s) sets level 1, so nothing ever clears it and the whole file counts as the counted section: `exam-pattern-grading-1210.md`, `git24-median-task-time-audit-1210.md`, `git27-yield-per-100-by-source-1210.md`, `git5-mirror-sync-freshness-1210.md`, `kelly-sizing-1210.md`, `machine-queue-schedulers-1210.md`, `regime-detection-1210.md`, `rsi-layer-composition-1210.md`, `sl-measures-freshness-1210.md` (all `:1`). Measured effect of fixing only this: `sl-measures-freshness-1210.md` clears entirely (its 3 STALE dates are Prior-work prose at `:63`, the exact lines git37 R5(c) proposed to pin as a real T example — that pin would have cemented the bug), and kelly-sizing drops its Prior-work line-50 pair.
2. **Citation subsection trigger.** Level-3 headings ending `(source N)` re-open the section inside Findings — all 7 such headings are in kelly-sizing (`:139,158,166,199,208,222,231`), which is why its Findings prose dates (2026-04-16, 2026-03-23, 2026-04-04, 2025-08-09, 2026-07-10) count as rows.
3. **Quarantine headings re-open instead of closing.** Headings meant to *exclude* proven material contain the trigger word — `## Method basis (proven math, flagged — not counted as recent sources)` in `git3-quota-aware-queue-scheduling-1210.md:163`, `git35-queue-schedulers-refresh-1210b.md:195`, `git8-lander-queue-fairness-1210.md:122`, `git24-median-task-time-audit-1210.md:244` (self-described purpose: "kept out of Sources so freshness counting sees only dated rows"), plus `## Findings (each carries its source number)` in `git47-regime-study-refresh-1210.md:175`. Today these are latent (their proven rows use bare years, which the date regex ignores), but one ISO-dated proven row under such a heading would be counted stale — the quarantine pattern the family converged on does not work as intended.
4. **No counted-heading file.** `verify-gate-evidence-1210.md` has no heading containing the trigger word, so the whole file counts (`has_sources` false, `:136-137`); dated=21, oldest 2026-12-08, 0 stale today — latent, not active.

Variant C (trigger only at level>=2 with the word heading the title: `Sources`, `Dated sources`, `3. Sources`, `(b) Sources`, `Prior tool sources`) removes exactly 13 lines: sl-measures 3, kelly-sizing 9 (2 Prior-work + 7 Findings), exam-pattern-grading 1 (its 2025-09-04 Findings re-citation). 68 -> 55 lines, 23 -> 22 files.

### F4 — Proven rows inside the counted section are counted as tools (11 lines)

Rows the author printed as proven/any-age, sitting in the counted table, classified `tool`/`model` by keyword proximity or the default (`:62`, `:50-62`): kelly-sizing 2021-09-07 + 2001-05-01 (fractional-Kelly identity, Wilson interval comparison; `:112,114`), mean-reversion-evidence 1979-06-01 + 1991-09-01 + 1930-09-01 (ADF/Hurst/OU definitions; `:137-140`), events-audit-followup 2017-12-01 + 2016-05-11 (RFC 8259, PEP 519; `:107-108`), exam-pattern-grading 2021-07-07 (pass@k identity; `:97`), volatility-estimators 1986-04-01 (GARCH definition; `:165`), walk-forward-pbo 2014-09-30 + 2015-10-09 (deflated Sharpe, multiple-testing hurdle; `:87,89`). All are correctly flagged by their authors; the checker has no proven class (`:23-28`), so any-age is indistinguishable from stale. Variant D (exempt a line printing `proven-math|proven math|proven standard`) removes these 11 plus 4 boundary lines that mention proven math in the same sentence: 55 -> 40.

### F5 — Boundary prose: the family's own threshold date counted as a stale tool row (16 lines)

16 counted lines carry the date 2024-12-10, which is `two_years_before(2026-12-10)` — the family's own "methods after 2024-12-10" threshold sentence, not a publication date. As a `tool` (the default class when no keyword is near, `:62`) its age is 730d > 60d, hence STALE; as a method at exactly 2y it would be fresh (`:76-77`). Seven files have this as their *only* STALE line and are otherwise clean — re-shelve, never refresh: `board-audit-followup-1210.md`, `exam-grading-round2-1210.md`, `landing-apply-followup-1210.md`, `landing-apply-patterns-1210.md`, `landing-branch-patterns-1210.md`, `landing-patterns-1210.md`, `seem-suite-drift-1210.md`. Variant E (exempt the boundary date) removes the remaining 12 boundary lines after D's 4: 40 -> 28. git37 measured the same class as P=11 of 26 then; it grew with the family, it did not shrink.

### F6 — The remaining 28 lines: every one carries an author label the checker ignores

Hand-read against each row's printed age class (2026-12-10):

**A. Author-labelled method/background, misclassified (20 lines).** Three mechanisms, all in `line_category` (`:50-62`): (i) first-occurrence proximity — a title word beats the age-class column: `board-sync-export-1210.md:106-109` (3 rows labelled `method-2y`, titles say API/tool), `preamble-reach-patterns-1210.md:98` (labelled `2y-method`, title "Model Context Protocol" -> model; the row prints the date 3 times counting as 2 STALE), `exam-pattern-grading-1210.md:96` (labelled `method (<=2y)`, title "Large Language Model" -> model), `mean-reversion-evidence-1210.md:136` (labelled `method (reference implementation)`, title "API reference" -> api), `volatility-estimators-1210.md:148,151` (labelled `2y-method`, titles contain model forms) and `:157,159` (labelled `background`, explicitly not counted); (ii) default-to-tool when the class word is on the previous line — the wrapped-row shape below (F7); (iii) a counted explanation line after the table with no keyword (`landing-merge-conflicts-1210.md:171` re-citing its S2 date; `push-failure-taxonomy-1210.md:163` labelled `method, fresh (<=2y)`).

**B. Author-flagged not-counted / rejected / reference-only (6 lines).** Honest flags the checker cannot see: `regime-detection-1210.md:62-64` (3 tool rows printed "outside 60d ... do not count" / "**stale** >2y; flagged, must not be counted as fresh" — including the hmmlearn 2024-10-31 row), `lander-hygiene-scanners-1210.md:95` (detect-secrets 2024-05-06 "**Rejected: stale**"), `walk-forward-pbo-1210.md:85` (2024-07-24 "outside 2y window; not counted"), `push-failure-taxonomy-1210.md:166` (git-push manual "reference only, outside the 60-day tool window, not counted toward the 5"). These rows are reuse-safe *because* flagged; the risk is a future editor stripping the flag, not the date.

**C. Author grants a tool a 2-year window (2 lines).** `machine-queue-schedulers-1210.md:68-69` labels pueue v4.0.0 (2025-03-09) and systemd v262 (2026-09-22) `tool, 2y` — a deliberate long-lived-interface judgement (`:5` flags long-lived interfaces) that contradicts the house 60d tool rule. Not a misclassification: a rule deviation to adjudicate once, in the open (R5).

Also in A by author label: `events-audit-followup-1210.md:105,111` — Python 3.14 runtime rows (2025-10-07) labelled "Runtime, within 2y". A runtime is tool-like under the house classes but its semantics here are stable-interface claims; counted in A's 20, flagged here because the class call is genuinely arguable — the recipe (R3) makes the author label win, which records the call instead of hiding it.

### F7 — Wrapped rows: the class word and its date on different lines (5 of A's 20)

`lander-round-economics-1210.md:203-210` and `builder-landing-lessons-1210.md:245-250` write rows as `- method: <title> (long parenthetical` / `continuation) - <date> - <url>`. The date line contains no keyword, so it defaults to `tool` (`:62`) and any method older than 60d flags: 2026-08-21, 2026-02-16 (both files) and 2026-02-02 (lander-round only). The same `- tool:`/`- method:` prefix shape is used unwrapped elsewhere in those very tables (`:201-202`, `:243-244`) and works. Fix cost is one joined line per row; the checker-side fix (R3) protects every future wrap.

### F8 — Stale list ranked by reuse risk (cited-in = slug hits in 510 corpus files, 2026-12-10)

Reuse risk = cited-in (how likely another study/ hand-build leans on it) x load-bearing (counted toward quota / in a winning recipe) x hidden (checker-quiet). Ranked:

| Rank | File | Why this rank (evidence at 2026-12-10) | Disposition |
|---|---|---|---|
| 1 | `git40-burst-pickup-recovery-1210.md` | cited-in 15 (highest in family sample), dated=3 <5, 0 STALE — passes the tool while failing the count rule; readers trusting its tally inherit a 3-row base | Add >=2 dated rows at next touch (R6); until then cite with the count caveat |
| 2 | `push-failure-taxonomy-1210.md` | cited-in 7; 3 STALE lines are boundary (1) + author-method (1) + flagged reference-only git-push manual (1); a refresh study already exists (`git29-...-refresh-1210.md`, clean) | Re-shelve; reuse the refresh, not this file, for current manual facts |
| 3 | `lander-round-economics-1210.md` | cited-in 6; 4 STALE = 1 boundary + 3 wrapped-method (F7); findings lean on the wrapped rows | Join the 3 wrapped lines (R3); no date refresh needed |
| 4 | `builder-landing-lessons-1210.md` | cited-in 4 (incl. a test file); 3 STALE = 1 boundary-mention + 2 wrapped-method | Same 2-line join |
| 5 | `sl-measures-freshness-1210.md` | cited-in 5; all 3 STALE are H1-scope artefacts of Prior-work prose (F3) — checker-quiet after R1, but git37's recipe would have "refreshed" prose dates | Re-shelve after R1; do not edit dates |
| 6 | `machine-queue-schedulers-1210.md` | cited-in 0; the only true rule deviation (C: `tool, 2y` x2) | Adjudicate once (R5): quarantine as long-lived-interface or refresh dates |
| 7 | `board-sync-export-1210.md` | cited-in 1; 3 STALE all author `method-2y` misclassified by API/tool title words | Re-shelve after R3 |
| 8 | `volatility-estimators-1210.md` | cited-in 2; 6 STALE = 1 boundary + 1 proven + 2 author-method + 2 background-not-counted | Re-shelve after R1-R3 |
| 9 | `kelly-sizing-1210.md` | cited-in 2; worst raw count (11) but 9 are scope artefacts and 2 proven — highest artefact share in family | Re-shelve after R1+R2; no refresh row |
| 10 | Boundary-only seven (F5) | 1 STALE each, all the threshold-prose date; `landing-patterns-1210.md` cited-in 4 is the busiest of them | Re-shelve, no refresh row (git37's saving, re-measured) |
| 11 | Flagged-not-counted rows (regime-detection, lander-hygiene-scanners, walk-forward-pbo) | Stale dates are printed as stale/rejected/outside-window by their authors | Keep flags; refresh only when the row is next edited for substance |
| 12 | `git46-measures-summary-refresh-1210b.md` | cited-in 0; dated=4 <5 but all fresh; lowest reuse exposure | Add 1 dated row at next touch |

### F9 — Reference dates and the two counting rules

74 files state reference 2026-12-10; the sole exception is `git24-median-task-time-audit-1210.md:3` (Study date 2026-12-11, dated=23, 0 stale at its own reference). Every age in this study is computed at the file's stated reference, matching the tool (`:103`); a family scan pinned at `--today 2026-12-10` therefore measures the family as authored, and the same scan on a later date will flag genuinely-aged tool rows first — that drift is the detector working, and R7 pins the pin-date with the counts.

### F10 — Test coverage gap that let F3/F4/F7 ship

`tests/test_study_freshness_check.py:203-213` proves Findings prose is not counted, but with title `# S`: no fixture has a trigger word in the H1, a `(source N)` subsection, a quarantine heading containing the trigger word, a proven row inside the counted table, a wrapped class/date row, or a title keyword competing with the age-class column. The selftest's 13 checks (`tools/study_freshness_check.py:170-188`) cover category/threshold primitives only. Each failure mode in F3-F7 maps to one missing fixture in R1-R3 — all six are buildable from the real lines cited above, red-first.

## Ranked recipe

First = do first. Steps 1-3 are one builder row (tool + tests, no study edits); steps 4-6 record dispositions so no refresh row opens for an artefact; step 7 keeps the gate honest. Expected family effect is measured, not hoped: raw 68 lines / 23 files -> after R1: 55/22 -> after R2: 28/14 -> after R3: 8 lines in 5 files (the 6 flagged rows of F6-B plus machine-queue's 2 adjudicated rows) -> after R5 adjudication: 6/4 flagged-only lines, printed but never exit-blocking.

| Step | Action | Measured basis / expected effect |
|---|---|---|
| R1 (first) | Fix the counted-section trigger in `check_file`: trigger only on a level>=2 heading whose title *heads* with the counted-noun (allow `3.`, `(b)`, `Dated`, `Prior tool` prefixes); H1 never triggers; a level<=trigger heading containing the word in a parenthetical (quarantine/`Method basis`/`Findings (... source ...)`) ends the section instead of opening it. Red-first fixtures from F3: H1-with-trigger-word (sl-measures/kelly shape), `(source N)` subsection (kelly `:139`), quarantine heading reopening (git24 `:244` shape), plus the existing `:203` test kept green | Removes exactly the 13 scope lines (F3 variant C); sl-measures clears with no file edit |
| R2 | Add print-only triage classes (extend git37 R1, still unlanded): P when the date equals `two_years_before(reference)` on a threshold-sentence line; S when the line prints a proven flag; keep exit semantics until R3 lands, then P/S lines print but do not fail. Fixtures: boundary sentence (F5 list), RFC row (events `:107`) | 55 -> 28 lines exit-relevant (F4+F5 variants D/E); the 7 boundary-only files re-shelve with evidence |
| R3 | Let the author's printed class win: an explicit age-class token adjacent to the row (`- method:`, a trailing `method, 2y`/`2y-method`/`tool (60d)` column) outranks title-keyword proximity; join wrapped rows (class prefix line + date continuation) before classifying | Removes F6-A's 20 lines incl. the 5 wrapped (F7) and title-word cases (board-sync, preamble, exam-pattern, mean-reversion, volatility); author class calls like events' runtime-2y become explicit instead of accidental |
| R4 | Record re-shelves (no rows opened): boundary-only seven + kelly-sizing + sl-measures + volatility + board-sync + preamble-reach + exam-pattern + mean-reversion + lander-round/builder after their line joins | F8 ranks 3-5, 7-10; saves the refresh rows git37's Option A exists to avoid |
| R5 | Adjudicate the residue in the open: machine-queue's two `tool, 2y` rows either move under a flagged long-lived-interface heading (printed, not counted) or get refreshed release dates; the 6 flagged rows (regime hmmlearn/ruptures/statsmodels, detect-secrets rejected, walk-forward S9, git-push reference-only) stay flagged and refresh only with a substantive edit | F6-B/C; closes the only true rule deviation, keeps honest flags honest |
| R6 | Top up the two short files, riskiest first: git40 +2 dated rows (cited-in 15), git46 +1 (cited-in 0). Until topped up, cite git40 with "3 dated rows" attached | F1/F8 rank 1 and 12 |
| R7 | Gate: every new study runs the tool on its own file (exit 0 at its stated reference) before READY, and the family scan is re-pinned quarterly-style at a stated `--today` with expected counts (76 files including this study; raw 68 STALE lines today) recorded in the scan note, so drift is a measured delta, not a surprise | F9; pins the two counting rules (brief grep vs tool `dated=`) so F1's disagreement cannot recur silently |

First executable step (follow-up builder row): write `tests/test_study_freshness_triage.py` red-first with six fixtures built from the real lines cited in F3-F7 (H1 trigger, citation subsection, quarantine heading, proven row in the counted table, wrapped method row, title-keyword vs age-class column), run it against the current tool to red, then land R1-R3 in `tools/study_freshness_check.py` until green, keeping `--selftest` at 13 of 13 (extended only by added checks) and the family scan at the R7-pinned counts for its variant.

## Limits

- Variants C/D/E are this study's recomputation by importing the tool's own functions (stdlib only, 2026-12-10); they predict the fixed tool's family counts but are not landed behaviour — R1-R3 must reproduce 55/40/28 on the same scan or the difference is a finding against this study.
- Cited-in is a slug-substring proxy over 510 in-repo text files (row 7 above); board notes referencing studies by row id are invisible to it, so F8 ranks reuse *within the repo*, stated as such.
- Row labels were taken as author intent; I did not re-verify the underlying external sources (no network), so "author-labelled method" means the study's own printed class, not an independent reclassification of the literature.
- All ages are at the fixed family reference 2026-12-10 (F9); on any later scan date the tool rows age into STALE legitimately and the counts in F2/F8 must be re-measured, not quoted.
- No live board exists in this clone; hub row ids are therefore not cited — every number rests on a named repo artifact at 2026-12-10, per the brief's evidence rule for this row.

## FILES

studies/study-freshness-audit-1210.md (new — the only file changed by this row)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/study-freshness-audit-1210.md` (expected >=5; this file carries its dated rows in the table above plus dated evidence throughout Findings).
CHECK (own file fresh): `python3 tools/study_freshness_check.py studies/study-freshness-audit-1210.md` (expected exit 0 at its stated 2026-12-10 reference; every dated row in class).
CHECK (family scan, recorded): `python3 tools/study_freshness_check.py studies --today 2026-12-10` (exit 1; 75 files, 23 flagged / 68 STALE lines before this file, triaged in F2-F6).
CHECK (suite): `python3 -m pytest -q` (full suite; recorded by the row's checker in the READY note).
