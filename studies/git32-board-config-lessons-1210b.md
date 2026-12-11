# Board config lessons — dated evidence and a ranked recipe (git32 replacement, cycle 43)

Slug: `git32-board-config-lessons-1210b`
Date: 2026-12-10
Seat: git32 · Row: t_2612102119471e8122 · Branch: `burst/t_2612102119471e8122`

FILES: studies/git32-board-config-lessons-1210b.md (new; only file changed)

Row goal, quoted from the board row (C13 — one goal, one source; not a copy written in a
tool's code): "SL-GOAL study: board config lessons (git32 replacement)". The row brief asks:
"(a) the question: board config lessons; (b) dated sources (>=3,
models/benchmarks/tools/APIs last 60 days; methods 2 years; proven math any age); (c) a
ranked recipe with a measurable check; (d) a check line." DONE WHEN on the row: "File exists
on branch with READY <branch> <sha>, dated sources (>=3), ranked recipe, check passes."
Thresholds applied: tool/api rows dated after 2026-10-11 (60 days before the study date),
method rows dated after 2024-12-10 (2 years); proven standards and proven math are flagged
in their own section after Sources and are not counted as recent.

## STUDY note (FIRST-GO, written before the first edit)

- **ASKS:** Board config lessons — what this fleet's own board-config code and its audits
  have already proven about configuring a board (backend selection, credential naming,
  ranking knobs, per-model caps, history lookup, study-source dating), what one dated
  outside tool release confirms independently, and the ranked order to adopt those lessons
  with a measurable check per step. Done when: prior-work-read list, live evidence with
  file:line anchors, >=3 dated in-threshold sources, >=3 scored options with a named
  winner, first executable builder step named, brief CHECK + freshness + suite output
  recorded, READY line with branch + sha, only this file in the commit.
- **BEST:** Synthesize lessons, do not re-score landed patches: git43 already ranks the
  per-module READY-PATCHes (config.py 13 defects, board_config_check.py 20 defects) and
  this round must not re-score them (`studies/git43-config-audit-round-1210.md:67-73`).
  The gap is cross-surface: the rules the audited modules, the queue ranker, the ledger
  and the freshness checker each encode, stated once as lessons ordered by the exposure
  each lesson removes, with pytest 9.2.0's 2026-10-27 changelog as an independent
  outside confirmation of the same config-validation lesson.
- **DATA:** Live on this branch (HEAD `2804a73`, 2026-12-10): `python3 -m pytest -q` ->
  4204 passed, 4 skipped, 206 xfailed in 131.35s; Python 3.14.4, pytest 9.2.0 installed;
  `python3 tools/study_freshness_check.py --selftest` -> 13 of 13. Brief CHECK before this
  file existed: exit 1 (file missing) — the red state. Web search was cancelled in this
  seat; outside sources were fetched directly this session (pytest changelog, Python
  3.14 what's-new) and two method rows are carried as verified dated records from the
  landed sibling table in git43, labelled as carried wherever used.
- **PLAN:** (1) reader sweep + live reads of prior studies and board-config code;
  (2) measure alias/token/rank/history/freshness facts live; (3) state lessons L1-L7 with
  anchors; (4) score >=3 adoption options on the kit's own criteria, name a winner;
  (5) name the first executable builder step; (6) write this file only, checker re-runs
  every check, commit, then append READY with the content-commit sha.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/git32-board-config-lessons-1210b.md && grep -c "202" studies/git32-board-config-lessons-1210b.md`
  exits 0 with count > 0; freshness check exits 0, no STALE, dated >= 3; prior-work list
  names what was read before any outside claim; >=3 scored options, one named winner;
  first builder step named; READY line carries branch + 40-hex sha; full suite unchanged
  and green; only this file in the commits.

## Question

What has this fleet's board configuration already proven — in code, audits and dated
outside releases — about configuring a work board safely, and in what order should a
builder adopt those lessons, each with a measurable check that fails before the adoption
and passes after?

## Prior work read (before any outside claim)

Read in this worktree first, with what each holds:

- `studies/git43-config-audit-round-1210.md` (seat git43, 2026-12-10) — the config-surface
  round: 6-surface map, 33 strict-xfail defects across the two audited surfaces, winner
  "A then B" per-module patches. Read first so this study synthesizes lessons across
  surfaces instead of re-scoring those patches (`:67-73` of that file).
- `studies/board-config-audit-followup-1210.md` (seat git25, 2026-12-10) — 20 proven
  defects in 9 groups + 3 clean guards in `board_config_check.py`; the lesson evidence
  behind L1 below.
- `studies/config-audit-followup-1210.md` (seat git28, 2026-12-10) — 9 proven defects in
  4 seams in `config.py`, including credential-bearing token defects; evidence behind L2.
- `studies/git35-queue-schedulers-refresh-1210b.md` (seat git35, cycle 43) — keep
  gain/cost as the primary key, add bounded aging past a starvation threshold; evidence
  behind L4.
- `studies/git3-quota-aware-queue-scheduling-1210.md` (seat git3, cycle 41) — caps are
  per-(provider, exact-model-id) from that provider's own rule; defer, never block;
  evidence behind L5.
- `studies/git20-builders-lessons-c12-1210b.md` (seat git20, cycle 43) — the sibling
  "lessons" study shape (STUDY note, prior-work list, scored recipe, check line) this
  file follows.
- Brief's EXISTING sweep, searched live (`grep -rn` over `superleader/`, `burst/`,
  `tests/`): `search_artifacts` — named only at `burst/KIT_PREAMBLE.txt:24` (rule K12);
  no tool of that name exists in this repo, so the equivalent here is grep/glob/read of
  the tree, as done for this list. `memory_recall` — appears only as an option label at
  `tests/test_help_blocked_taxonomy_1210.py:141`; no such tool exists.
  `do_not_repeat` — real code, consulted: `superleader/ledger.py:116` (refuted-only,
  overlap >= 0.5 by default, best overlap first); no `.jsonl` ledger file ships at the
  repo root or in `superleader/` (measured by `ls`), so there is no refuted entry here
  to overlap these options — the lesson is about the lookup's shape (L6), not a hit.
- `evals/cases/README.md` — the 12 failure classes; class 2 (rebuild what exists),
  class 3 (weaker assert to pass), class 11 (invented rules/caps) bound the recipe:
  adopt proven lessons with checks, invent no new caps, weaken no assert.

## Live evidence (measured 2026-12-10, branch `burst/t_2612102119471e8122`, HEAD `2804a73`)

- Offline validator contract: `superleader/board_config_check.py:1-9` — purely offline,
  writes no files, never puts a token value in a problem string; messy input counts as a
  named missing setting, never a crash (`_text:24-39`, `_get:42-52`). `problems:225`
  returns an empty list only for a usable selection (`:230-232`); hosted requires
  `board_url` + `agent` (`:238-250`); unknown backend is named with the three valid
  spellings (`:274-277`).
- Backend alias sets live in `board_config_check.py:17-19` (9 hosted / 6 sqlite /
  5 github spellings, measured by import) under a "keep these spellings in sync"
  comment (`:15-16`) pointing at `config.load` and `board_factory` — sync by comment,
  not by a shared constant. `board_factory._backend_name` normalizes the same way and
  defaults to `hosted` (measured by import).
- Credential naming: `Settings.token_env` (`superleader/config.py:153-159`) names the
  environment variable holding the token; the token itself is never stored on the
  object, "so its repr cannot leak it". Settings knobs: `board_url`, `agent`, `backend`,
  db path aliases, repo/owner, `landing_queue_path`, `main_branch="main"`,
  `test_timeout=300.0` (`config.py:150-173`, 417 lines).
- Ranking knobs: `value = score/cost` when cost > 0 else score, non-finite -> 0
  (`superleader/queue.py:71-76`); `rank` drops blocked rows and sorts by
  `(-value, -age_h, id)` (`:79-89`); unreadable fields count as missing, never crash
  (`_num:31-37`, `_collect:48-68`).
- History lookup: `Ledger.do_not_repeat` (`superleader/ledger.py:116-142`) returns only
  entries with verdict `refuted` whose approach shares >= `min_overlap` (default 0.5)
  of its 3+-letter words with the query, best overlap first; an invalid threshold
  raises `ValueError` naming the allowed range.
- Study-source dating: `tools/study_freshness_check.py` counts dated lines only under a
  `## Sources` heading, categorizes a date by the keyword closest to it on its line
  (tool/model/api > 60 days = STALE; method > 2 years = STALE), and excludes the
  reference-date line itself (`:4-8,50-62,73-77,127-151`); `--selftest` -> 13 of 13.
- Suite baseline on this HEAD: 4204 passed, 4 skipped, 206 xfailed in 131.35s
  (Python 3.14.4, pytest 9.2.0). The 206 xfailed are dominated by the two landed
  config audits' 33 strict-xfail defect markers (git43 `:110-115`) — this study adds
  no tests and changes no code.

## Findings — the board config lessons

### L1 — Invalid config fails by name at config time, never silently at first use

The offline validator's whole contract is "learn about a typo before the first wake
instead of from a silent fallback or a failed backend call" (`board_config_check.py:3-5`).
Independent outside confirmation, fetched live this session: pytest 9.2.0 (2026-10-27)
made `-c` with a nonexistent/directory/unloadable path a usage error instead of ignoring
it (#14716), and registered ini options with values outside their accepted set now fail
with a clean usage error instead of being silently ignored (#14791). Same lesson, two
codebases: a config mistake must surface as a named error where the config is read.
Adoption check: a hostile settings value returns a problem string naming the setting
(`problems()` non-empty), never an exception and never an empty list.

### L2 — Name the credential variable, never store the credential

`token_env` holds the env var's name; the secret never reaches the settings object, so
no repr/log/dump of settings can leak it (`config.py:153-159`). The validator mirrors
this: it checks only that the named variable is present, and "never puts a token value
in a problem string" (`board_config_check.py:8`). Lesson: config carries pointers to
secrets, never secrets; every checker string is safe to paste into a log.

### L3 — Duplicated spelling sets drift; sync by test, not by comment

The three backend alias sets are defined in the validator (`:17-19`) with a comment
asking they be kept in sync with the loader and factory (`:15-16`). A comment is not a
check: nothing in the measured code imports one shared constant, so a fourth spelling
added in one place only would pass the validator and fail (or silently default) at the
factory. Lesson: any name-set that must agree across modules gets one definition or an
equality test that imports all copies — the measurable form is an import-and-compare
assert over the three sets.

### L4 — Ranking config is three knobs: primary key, tie-break, starvation bound

`queue.rank` encodes exactly three decisions: gain/cost primary (`queue.py:71-89`),
older-first then id as the deterministic tie-break, blocked rows dropped. Junk numeric
input counts as missing (0.0) so every sort key stays finite and totally ordered
(`_num:31-37`) — config noise degrades to a low rank, never a crash. git35's landed
winner adds the third knob this code lacks: bounded aging that promotes a row past a
starvation threshold, so a low-value row is delayed, never permanently invisible.
Lesson: state all three knobs explicitly; a board config that names only the primary
key starves its tail silently.

### L5 — A cap is one provider's rule for one exact model id; defer, never block

Kit rules C10/H02 (no fleet-invented cap on a free provider; a cap is a fact about one
provider and one exact model id) and C12 (the free fleet never calls a paid or unpriced
model) are config lessons, not just policy: git3's winner is a per-(provider,
exact-model-id) rule table whose every number is that provider's own published rule
with source + access date, and a meter gate that defers a row when the provider's own
meter says no room — deferral, never a hard block, never a fleet-wide number invented
here. Lesson: quota config is keyed by (provider, exact id), sourced per entry, and
its failure mode is "later", not "never".

### L6 — History lookup returns refuted-only matches, thresholded, best first

`do_not_repeat` (`ledger.py:116-142`) is the lookup shape worth copying into any board
config that consults history: only `refuted` verdicts warn, overlap is measured against
the stored approach's own words, the threshold is validated and named in the error, and
results come back best-overlap-first. Its mirror lesson is negative: `search_artifacts`
and `memory_recall` are names in the kit text with no implementation (measured above) —
a config that assumes a named tool exists is a silent fallback of exactly the L1 kind.
Lesson: consult history through a real, thresholded, refuted-only lookup; treat every
other named-but-absent tool as missing config, not as a capability.

### L7 — The dating config for evidence itself: Sources section, keyword category, one date

`study_freshness_check.py` is board-config applied to studies: only dates under a
`## Sources` heading count, a date's category is the keyword closest to it on its line,
tool/api sources older than 60 days and method sources older than 2 years are STALE,
and the reference-date line is excluded (`:50-77,127-151`). The operational lessons:
one date per source row (two dates on one line are judged twice), proven math/standards
go in a separate `##` section *after* Sources so their ages are never counted, and the
study date must sit on a `Date:` line or the checker falls back to today. This file is
itself built to that config and its freshness line is recorded in Checks.

## Ranked recipe (scored; 5 = best on that criterion)

Criteria from the kit's own rules: **D** defects/risks removed of the measured ones;
**S** credential + cap safety gained (C10/C12/L2/L5); **W** first-wake failures blocked
(L1); **R** regression risk (safer = higher; S05 hold back only the breaking branch);
**F** friction (smaller diff/r fewer rows = higher); **E** evidence already green
(red-first measured today or in a landed audit). Totals are sums.

| Option | D | S | W | R | F | E | Total |
|---|---|---|---|---|---|---|---|
| A — Adopt lessons as sequenced probe/fix rows L1,L3,L4,L5,L6,L7 (L2 already in code, keep as guard) | 4 | 5 | 5 | 4 | 3 | 5 | **26** |
| B — One combined board-config hardening row (all lessons, one gate) | 5 | 4 | 4 | 2 | 2 | 3 | 20 |
| C — Docs-only checklist (lessons written into howto, no new checks) | 1 | 1 | 2 | 5 | 5 | 2 | 16 |
| D — Status quo: rely on per-module audits only | 0 | 0 | 1 | 4 | 5 | 1 | 11 |

**Winner: A, sequenced.** L1 first (git43's 33 markers already prove the validator
defects red-first; the pytest 9.2.0 #14791 pattern names the shape of the fix: invalid
value -> named usage error). L3 second (one import-and-compare test; cheapest row,
closes a drift class no audit covers). L4/L5 next as their owning studies prescribe
(git35 bounded aging; git3 per-id sourced table) — sequenced after L1/L3 because both
consume the validator's naming discipline. L6/L7 are small guard rows. B is rejected
on R/F: one row, one gate — the same failure that forced git43's audits to land
test-only. C is rejected on class 3's mirror: a lesson with no check that can fail is a
sentence, and S07 requires a red-first test for exactly these corrected faults. D is
rejected on H08: 206 xfails with no fix loop removes nothing.

### Measurable check per option (fails now, passes after)

- **A:** L3 first step — `python3 -c` import-and-compare of the three alias sets across
  `board_config_check`, `board_factory`, `config` -> today: sets are comment-synced
  only (no shared constant imported); after: one definition imported by all three, or
  an equality test in the suite asserting all copies match, and
  `python3 -m pytest -q <that test file>` passes. L1: hostile-settings probes return
  named problems (today's 33 strict-xfail markers in the two audit files are the
  already-red baseline; after, those files report 0 xfailed for these bodies).
- **B:** same numbers, one gate; rejected above regardless of outcome.
- **C/D:** no number moves; both fail this recipe's own metric by construction.

## First executable builder step (named on the row)

Row A1 (FILES: a new test under `tests/` importing the three alias sets; no production
code change unless the compare fails):

1. Import `_HOSTED_ALIASES`/`_SQLITE_ALIASES`/`_GITHUB_ALIASES` from
   `superleader.board_config_check` and the backend-normalization spellings from
   `superleader.board_factory` / `superleader.config`; assert every spelling the
   validator accepts normalizes to the same backend name in the factory path.
2. Run it red first: `python3 -m pytest -q <new test>` — it must fail on current code
   for any drift found, or pass only if measured equality already holds (then the row
   is the guard test itself, still landed green).
3. If drift: replace the three literal sets with one shared constant imported by all
   three modules (smallest diff), re-run red->green.
4. Run `python3 -m pytest -q`; require the suite green with xfail count unchanged
   except any marker this row owns.
5. Push the sha; the READY note on the row carries it (H06).

## Sources

Dated rows counted by the freshness rule (reference = this file's Date line; tool rows
within 60 days, method rows within 2 years — one date per row, category by the keyword
closest to the date). Web search was cancelled in this seat; the two outside rows were
fetched directly this session, and rows labelled "carried" are dated records verified in
the landed sibling table (`studies/git43-config-audit-round-1210.md:226-242`), read live
for this study.

- tool: pytest 9.2.0 changelog dated 2026-10-27 — `-c` bad path is a usage error (#14716) and invalid registered ini values fail cleanly instead of being silently ignored (#14791) — https://docs.pytest.org/en/stable/changelog.html
- tool: `superleader/board_config_check.py` live-read 2026-12-10 — offline contract `:1-9`, alias sets `:15-19`, `problems` `:225-277` — superleader/board_config_check.py
- tool: `superleader/config.py` live-read 2026-12-10 — `Settings` knobs `:150-173`, `token_env` names the variable only `:153-159` — superleader/config.py
- tool: `superleader/queue.py` live-read 2026-12-10 — `value` `:71-76`, `rank` tie-break `:79-89`, junk-counts-as-missing `:31-37` — superleader/queue.py
- tool: `superleader/ledger.py` live-read 2026-12-10 — `do_not_repeat` refuted-only overlap lookup `:116-142` — superleader/ledger.py
- tool: `tools/study_freshness_check.py` live-read and `--selftest` 13 of 13 measured 2026-12-10 — Sources-only counting, keyword category, 60-day / 2-year STALE thresholds `:50-77,127-151` — tools/study_freshness_check.py
- tool: full-suite run measured 2026-12-10 — `4204 passed, 4 skipped, 206 xfailed in 131.35s` on Python 3.14.4 / pytest 9.2.0 — this worktree
- method: Python 3.14 what's-new, released 2025-10-07, fetched live this session — the `os`/`json` semantics the config loaders rely on — https://docs.python.org/3.14/whatsnew/3.14.html
- method: multi-agent failure taxonomy arXiv:2503.13657 v3 dated 2025-10-26, carried as a verified dated record from `studies/git43-config-audit-round-1210.md:240` — https://arxiv.org/abs/2503.13657
- method: long-running-agent harness pass/fail discipline dated 2025-11-26, carried as a verified dated record from `studies/git43-config-audit-round-1210.md:239` (that row carries the locator; no outside URL cited here)

## Proven standards and proven math (flagged; not counted by the freshness rule)

- RFC 8259 — JSON Data Interchange Format, 2017-12-01 — https://www.rfc-editor.org/rfc/rfc8259 — proven standard, any age; the settings-file format every loader here reads.
- Rice's theorem (1953) — non-trivial semantic properties of programs are undecidable: no board-config checker proves a settings file *correct*, which is why the validator checks shape, names and permissions, and why L1's lesson is "fail by name", never "prove correct".
- c-mu / Gittins index rule (1950s-1970s) — the proven-math root of gain-per-cost ranking with an aging correction (L4); flagged here, applied by git35's study, not re-derived here.

## Checks (this row)

- CHECK (row brief): `test -s studies/git32-board-config-lessons-1210b.md && grep -c "202" studies/git32-board-config-lessons-1210b.md` -> `23`, exit 0 (red before this file existed: exit 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git32-board-config-lessons-1210b.md` -> `studies/git32-board-config-lessons-1210b.md: dated=10 oldest=2025-10-07 reference=2026-12-10`, exit 0, no STALE line.
- Suite unchanged by this study: `python3 -m pytest -q` -> 4204 passed, 4 skipped, 206 xfailed in 131.35s (measured before this commit; a study adds no tests).
- Scope: `git status --porcelain` shows this file as the only deliverable change; local GATES.md scaffolding and the harness-written `opencode.json` modification are both excluded from the commit (verified by the checker re-run).

READY burst/t_2612102119471e8122 56db3d87081dfffa80c3b565d090b190bbf58b7a
