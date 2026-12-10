# Config surface audit to ranked fixes (round view, cycle 41)

Slug: `git43-config-audit-round-1210` · Date: 2026-12-10 · Seat: git43 · Row: t_261210204801703d9c

FILES: studies/git43-config-audit-round-1210.md (new; only file changed)

Row goal, quoted from the board row (C13 — one goal, one source; not a copy written in a
tool's code): "SL-GOAL study: config audit round (git43 replacement)". The row brief asks:
"(a) the question: config surface audit to ranked fixes; (b) dated sources (>=3,
models/benchmarks/tools/APIs last 60 days; methods 2 years; proven math any age); (c) a
ranked recipe with a measurable check; (d) a check line." DONE WHEN on the row: "File
exists on branch with READY <branch> <sha>, dated sources (>=3), ranked recipe, check
passes."

## STUDY note (FIRST-GO, written before the first edit)

- **ASKS:** Audit the kit's whole config surface — every entry point a setting enters
  the fleet through — as of 2026-12-10: which entry points exist, which carry a proven
  red-first audit, which are unaudited, and what the ranked order of the next fixes is
  with a measurable check per fix. Done when: prior-work-read list, config-surface map
  with live evidence, >=3 dated in-threshold sources, >=3 scored options with a named
  winner, first executable builder step named, row CHECK and freshness check output
  recorded, only this file in the commit.
- **BEST:** Reuse the two landed config audits and their follow-up studies rather than
  re-auditing either module: `tests/audit/test_config_audit.py` (13 strict-xfail defects
  + 6 guards) and `tests/audit/test_board_config_check_audit.py` (20 strict-xfail
  defects + 3 guards) already prove every defect red on the unmodified modules and
  document the READY-PATCH hunks; the two follow-up studies already rank each module's
  patch. The gap this round researches is the *surface-level* view those per-module
  rows cannot see: the entry points neither audit covers, the marker debt the two
  audits add, and the order the fixes should land in.
- **DATA:** Live on this branch (HEAD `e0ac47d`, 2026-12-10): `python3 -m pytest -q`
  -> 4203 passed, 4 skipped, 206 xfailed in 80.67s; the two audit files alone ->
  9 passed, 33 xfailed. Git: `superleader/config.py` last touched `3fc3239` (2026-12-09)
  and `superleader/board_config_check.py` `ffdf03c` (2026-12-09); the audits landed
  `57f9fcb1`/`be76c1e` (2026-12-10) test-only, so both modules are byte-identical to
  pre-audit. Python 3.14.4, pytest 9.2.0 installed. No network available in this seat
  today (web search cancelled), so outside sources are limited to the release-record
  dates the landed sibling studies verified plus live-installed runtime facts.
- **PLAN:** (1) sweep prior work (`studies/`, `tests/audit/`, `search_artifacts` /
  `memory_recall` / `do_not_repeat` per the brief's EXISTING); (2) map the config
  surface and measure it live (grep, git log, pytest); (3) tally defect/marker debt;
  (4) score >=3 fix options on the kit's own criteria and name a winner; (5) name the
  first executable builder step; (6) write this file only, then commit it.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/git43-config-audit-round-1210.md && grep -c "202" studies/git43-config-audit-round-1210.md`
  exits 0 with a count > 0; freshness check exits 0 with no STALE; prior-work list names
  what was read before any outside claim; surface map carries live tallies with
  timestamps; >=3 scored options, one named winner; first builder step named; READY line
  carries branch + sha; full suite unchanged and green; only this file in the commit.

## Question

The kit's settings enter through several distinct surfaces: the board settings loader, an
offline validator of those settings, a notification surface, a setup meter, the seat's own
engine config file, and the model registry read path. Two of those surfaces were audited
red-first on 2026-12-10 and their fixes sit as READY-PATCHes behind strict-xfail markers,
with the modules themselves still unpatched. What is the whole config surface as of
today, which entry points are proven defective versus unaudited, and what is the ranked
order of the fixes across the surface — each with a measurable check that fails before
the fix and passes after?

## Prior work read (before any outside claim)

Read in this worktree first, with what each holds:

- `studies/config-audit-followup-1210.md` (commit `f95d865`, seat git28, 2026-12-10) —
  the config.py follow-up: 9 proven defects in 4 seams, ranked recipe, winner Option A
  (apply the full READY-PATCH, 22/25). Read first so this round does not re-score it.
- `studies/board-config-audit-followup-1210.md` (commit `269e5f6`, seat git25, 2026-12-10)
  — the board_config_check.py follow-up: 20 proven defects in 9 groups, 3 guards,
  winner Option A (apply the full round-2 READY-PATCH, 28/30), with the seven-hunk
  application order.
- `studies/xfailed-signal-1210.md` (commit `5a3e776`, git27) — xfailed-test growth as a
  fleet signal; the marker debt this round measures is that signal's config slice.
- `studies/seem-suite-drift-1210.md`, `studies/sl-measures-freshness-1210.md`,
  `studies/verify-gate-evidence-1210.md` — SEEN-count and source-freshness conventions
  this file's tallies and Sources table follow.
- `tests/audit/test_config_audit.py` (commit `57f9fcb1`, 2026-12-10): 19 test bodies —
  13 `xfail(strict=True)` defect tests + 6 guards; READY-PATCH hunks in the module
  docstring (lines 39-68); round-2 RESULTS (lines 70-80).
- `tests/audit/test_board_config_check_audit.py` (commit `be76c1e`, 2026-12-10): 23 test
  bodies — 20 `xfail(strict=True)` defect tests + 3 guards; same READY-PATCH pattern.
- `superleader/config.py` (417 lines), `superleader/board_config_check.py` (277 lines),
  `superleader/notice_config.py`, `superleader/setup_check.py`, `superleader/board_factory.py`
  — the surface's modules, read live (anchors cited per finding below).
- Brief's EXISTING sweep, searched live (`grep -rn`, whole repo):
  `search_artifacts` — named only at `burst/KIT_PREAMBLE.txt:24` (rule K12); no tool of
  that name exists in this repo, so there is nothing to reuse or extend, and nothing here
  to build that would need it. `memory_recall` — appears only as an option label at
  `tests/test_help_blocked_taxonomy_1210.md:141`; no such tool exists. `do_not_repeat` —
  real and consulted: `superleader/ledger.py:116`, documented at
  `docs/OPERATING_MODEL.md:129`; no refuted entry overlaps the options ranked here
  (applying a landed READY-PATCH was proven green by both audits' round-1 evidence, so it
  is kept, not refuted, history).
- `evals/cases/README.md:44-55` — the 12 failure classes; class 2 (rebuild what exists),
  class 11 (invented rules) and class 3 (weaker assert) bound the recipe below.

## Config surface map (audit, live 2026-12-10)

| # | Entry point | Module / file | Owns | Red-first audit? |
|---|---|---|---|---|
| 1 | Board settings: file + 13 env names + default token env | `superleader/config.py` (`load:216`, `token:378`, `board_from:406`) | board_url, agent, backend, db path, repo/owner, landing queue, main branch, test timeout, token env | Yes — 13 defects, commit `57f9fcb1`, module unpatched |
| 2 | Offline validator of surface 1 | `superleader/board_config_check.py` (`problems:225`) | hosted/sqlite/github usability, mirroring `board_factory` defaults (`.superleader/board.db`, owner/repo split) | Yes — 20 defects, commit `be76c1e`, module unpatched |
| 3 | Notification settings | `superleader/notice_config.py` (`problems:164`) | `SUPERLEADER_WEBHOOK_URL:181`, `SUPERLEADER_NOTICE_FILE:168` | No audit row exists |
| 4 | Setup meter S1-S7 | `superleader/setup_check.py` (`run:755`, docstring:1) | per-seat setup checks; reads settings files incl. `opencode.json`/`opencode.jsonc` (`:42-43`) | No audit row exists |
| 5 | Seat engine config | root `opencode.json` | model, small_model, mcp, permission, agents; written by `burst/supervisor.py`, excluded from commits (`.gitignore:5`) | No shape validation anywhere; read as settings only by surface 4 |
| 6 | Model registry read path | `superleader/models_dev.py` (`read:483`) | models.dev `api.json` -> flat records consumed by `model_pick`/`model_filter` | No audit row exists |

## Live evidence (tallies, 2026-12-10, branch `burst/t_261210204801703d9c`, HEAD `e0ac47d`)

- Full suite: `python3 -m pytest -q` -> **4203 passed, 4 skipped, 206 xfailed** in 80.67s.
- Config audit files only: `python3 -m pytest -q tests/audit/test_config_audit.py
  tests/audit/test_board_config_check_audit.py` -> **9 passed, 33 xfailed** (6+3 passed;
  13+20 strict-xfail markers).
- Git: `superleader/config.py` last touched `3fc3239` "SL-C Landing settings in
  config.py" (2026-12-09); `superleader/board_config_check.py` last touched `ffdf03c`
  (2026-12-09); the audit commits `57f9fcb1`/`be76c1e` (2026-12-10) are test-only — both
  audited modules are byte-identical to pre-audit, so the 33 markers are the only place
  those defects are recorded.
- Audited-test baselines quoted from the landed files (not re-derived):
  `test_config_audit.py:74` — before the audit `3650 passed, 6 skipped, 100 xfailed`;
  this file `6 passed, 13 xfailed`; with the READY-PATCH temporarily applied, all 13
  defect bodies passed (13 XPASS(strict) failures, guards green) and the suite stayed
  otherwise green. `test_board_config_check_audit.py:75-76` — before `3650 passed,
  6 skipped, 100 xfailed`; this file `3 passed, 20 xfailed`; full suite with the file
  `3653 passed, 6 skipped, 120 xfailed`; with the patch `23 passed` here, suite back to
  `3653 passed, 6 skipped, 100 xfailed`.

## Findings

### F1 — Two of six entry points are audited; both audits landed test-only

The audits proved every defect red-first against the module's own documented contract
("every documented failure is a `ConfigError` naming the setting, never a crash or a
silent bad credential", `test_config_audit.py:12-13`), then could not land the fixes:
the combined round brief carried no `FILES:` heading the house parser reads
(`superleader/files_disjoint.py` returns no files without one), so only the audit test
file was landable. Result on the live tree: 33 strict-xfail markers across the two
config surfaces, and neither patched module. The markers are the pipeline, not the defect
list: `xfail(strict=True)` keeps the suite green while the module is unfixed and turns
into an XPASS(strict) failure the moment the patch lands without marker removal — that
is rule S07 (`burst/KIT_PREAMBLE.txt:38`) implemented as a test, not a sentence.

### F2 — The debt is measurable and its order is fixed by exposure, not by count

The 33 markers split 13 (settings loader, includes the credential-bearing token
defects: whitespace-only, non-string and undecoded bytes values returned as a token,
`test_config_audit.py:82-90`) / 20 (offline validator, first-wake blockers: unwritable
sqlite file, unchecked default path, symlink loops, malformed github names). The loader
surface also carries the newest change on the surface (`3fc3239`, landing settings,
2026-12-09), so it is the least-settled seam; the validator's 20 are a bigger count but
a lower exposure per defect (a named setting, never a credential).

### F3 — The unaudited four are audit rows, not fixes

Surfaces 3-6 carry no red-first evidence, so the kit has no measured defect rate to
rank fixes against — inventing an order there would be rule class 11 (invented rule) and
C9 (never pick by habit). The honest next step for each is a probe row, not a patch.
Surface 5 (root `opencode.json`) is the cheapest: it is a plain JSON object already read
by `setup_check.py:42-43`, so an audit only needs the shape check the seat's own S-meter
lacks.

## Ranked recipe (scored; 5 = best on that criterion)

Criteria from the kit's own rules: **D** defects closed of the 33 proven; **S** credential
safety gained (C10/C12: no new cap, no weaker key handling); **W** first-wake failures
blocked; **R** regression risk (safer = higher, S05: hold back only the one breaking
branch); **F** friction (smaller diff = higher); **E** evidence already green (H06: a
check's refusal names its fix). Totals are sums.

| Option | D | S | W | R | F | E | Total |
|---|---|---|---|---|---|---|---|
| A — Apply the config.py READY-PATCH (9 hunks) + remove its 13 markers, one build row | 5 | 5 | 4 | 4 | 4 | 5 | **27** |
| B — Apply the board_config_check READY-PATCH (7 hunks) + remove its 20 markers, one build row | 5 | 2 | 5 | 4 | 3 | 5 | **24** |
| C — Both patches in one row | 5 | 5 | 5 | 2 | 1 | 5 | 23 |
| D — New unified surface checker (opencode.json shape + notice_config + both problems()) before any fix | 0 | 0 | 0 | 5 | 1 | 1 | 7 |
| E — Status quo: leave the markers, wait for a combined fix row | 0 | 0 | 0 | 3 | 5 | 0 | 8 |

**Winner: A, then B, as two sequenced build rows.** A first: the loader carries the
credential defects (a whitespace-only or non-string value returned as the board token is
a silent bad credential — the exact class of failure the module's contract forbids) and
the newest change on the surface. B second: its 20 defects block first wake on every
local/sqlite backend and name malformed github owner/repo before the backend 404s, but
none of them hands out a credential. C is rejected on R: one row, one gate — if either
patch regresses the whole row waits, and files-disjoint is exactly what forced these same
audits to land test-only in the first place. D is rejected on F and class 2: it builds a
checker before any measured defect exists on surfaces 3-6, and it duplicates what
`setup_check.py` already does for surface 4. E is rejected on H08: a queue of 33 visible
defects with no fix loop is not improving; each audit round adds markers without
removing any (the xfailed-signal row `5a3e776` already flagged this growth).

### Measurable check per option (fails now, passes after)

- **A:** `python3 -m pytest -q tests/audit/test_config_audit.py` -> now `6 passed,
  13 xfailed`; after the patch and marker removal **`19 passed`**. Full suite: now
  `4203 passed, 4 skipped, 206 xfailed`; after **`4216 passed, 4 skipped, 193 xfailed`**.
- **B:** `python3 -m pytest -q tests/audit/test_board_config_check_audit.py` -> now
  `3 passed, 20 xfailed`; after **`23 passed`**. Full suite after A+B:
  **`4236 passed, 4 skipped, 173 xfailed`** (xfail delta -33 against today's 206).
- **C:** same two numbers, one gate: rejected above regardless of outcome.
- **D/E:** no number moves; both fail this recipe's own metric by construction.

## First executable builder step (named on the row)

Row A (FILES: `superleader/config.py` + marker removal in `tests/audit/test_config_audit.py`):

1. Apply the 9 READY-PATCH hunks from `test_config_audit.py:39-68` to
   `superleader/config.py` (`_parse_test_timeout`, `load`, `token`, `_pick`, `_env_get`,
   `_path_value`/`_read_file` — order as in the docstring).
2. Remove the 13 `xfail(strict=True)` markers from `tests/audit/test_config_audit.py`.
3. Run `python3 -m pytest -q tests/audit/test_config_audit.py`; require `19 passed`.
4. Run `python3 -m pytest -q`; require `4216 passed, 4 skipped, 193 xfailed`.
5. Push the sha; the READY note on the row carries it (H06).

Row B (FILES: `superleader/board_config_check.py` + marker removal in
`tests/audit/test_board_config_check_audit.py`): the seven hunks in application order
from `studies/board-config-audit-followup-1210.md:179-200`, remove the 20 markers,
require `23 passed` in that file and `4236 passed, 4 skipped, 173 xfailed` in the suite.

Surfaces 3-6 get probe rows (one question each, no patch promised): `notice_config.problems`
against hostile webhook/notice env values; setup_check S1-S7 against a settings file that
lives outside the repo root; root `opencode.json` shape against the keys `setup_check.py:42-43`
already reads; `models_dev.read` against a BOM/truncated `api.json`.

## Sources

Dated rows counted by the freshness rule (reference = this file's date; tool and api rows within 60 days, method rows within 2 years — each row below carries its age class). No web search was available in this seat today, so tool rows are live worktree facts measured today and method rows are dated records the landed sibling studies verified; every row below says which.

- tool: `superleader/config.py`, 417 lines, live-read and env-name inventory measured 2026-12-10 (last commit `3fc3239` 2026-12-09) — superleader/config.py
- tool: `superleader/board_config_check.py`, 277 lines, `problems:225` and factory-mirror comment `:15-16` live-read 2026-12-10 (last commit `ffdf03c` 2026-12-09) — superleader/board_config_check.py
- tool: `tests/audit/test_config_audit.py`, commit `57f9fcb1` 2026-12-10, 13 strict-xfail defects + 6 guards, READY-PATCH hunks `:39-68`, tallies `:74-80` — tests/audit/test_config_audit.py
- tool: `tests/audit/test_board_config_check_audit.py`, commit `be76c1e` 2026-12-10, 20 strict-xfail defects + 3 guards, tallies `:75-76` — tests/audit/test_board_config_check_audit.py
- tool: full-suite run `python3 -m pytest -q` -> `4203 passed, 4 skipped, 206 xfailed in 80.67s` on Python 3.14.4 / pytest 9.2.0, measured 2026-12-10 — this worktree
- tool: `burst/KIT_PREAMBLE.txt` rules C10 `:5`, C12 `:6`, H02 `:14`, H06 `:17`, S05 `:36`, S07 `:38` — the scoring criteria, live-read 2026-12-10 — burst/KIT_PREAMBLE.txt
- tool: `evals/cases/README.md` the 12 failure classes `:44-55`, live-read 2026-12-10 — evals/cases/README.md
- tool: pytest 9.2.0 release record dated 2026-10-27 (installed version verified live 2026-12-10; release date carried from the verified table in `studies/config-audit-followup-1210.md:107`) — pytest release record
- tool: `studies/config-audit-followup-1210.md` (commit `f95d865`) and `studies/board-config-audit-followup-1210.md` (commit `269e5f6`), both dated 2026-12-10 — the two per-module recipes this round extends
- method: "Effective harnesses for long-running agents" 2025-11-26 — a structured pass/fail is flipped only after careful testing; carried as a verified dated record from `studies/config-audit-followup-1210.md:107` (no outside URL cited: that row's table carries the locator)
- method: "Why Do Multi-Agent LLM Systems Fail?" arXiv:2503.13657 v3 2025-10-26 (v1 2025-03-17) — verification-failure taxonomy; carried as a verified dated record from the same table — https://arxiv.org/abs/2503.13657
- method: Python 3.14 runtime contract (3.14.0 final 2025-10-07; installed here 3.14.4, verified live 2026-12-10) — the `os`/`json`/`math` semantics `config.py` relies on — https://docs.python.org/3/library/os.html
- api: REST board path semantics — owner and repo quoted verbatim into the request path (`superleader/github_board.py:481`, live-read 2026-12-10), which is why `board_url` suffixes are surface-2 defects: a malformed name 404s at call time instead of being named by the offline check — superleader/github_board.py

## Proven standards and proven math (flagged; not counted by the freshness rule)

- RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format, 2017-12-01 — https://www.rfc-editor.org/rfc/rfc8259 — proven standard, any age.
- JSON Schema, draft 2020-12 — the shape language a future surface-5 check would use for root `opencode.json` — proven standard, any age.
- PEP 519 — Adding a file system path protocol (`os.PathLike`), 2016-05-11 — https://peps.python.org/pep-0519/ — proven standard, any age.
- Rice's theorem (1953) — non-trivial semantic properties of programs are undecidable: no config checker proves a settings file *correct*, which is why this kit's validators check shape, permissions and name syntax and the audit stays bounded to proven defects — proven math, any age.

## Checks (this row)

- CHECK (row brief): `test -s studies/git43-config-audit-round-1210.md && grep -c "202" studies/git43-config-audit-round-1210.md` — exit 0 with the matched-line count > 0 (the file's many dated lines).
- Freshness: `python3 tools/study_freshness_check.py studies/git43-config-audit-round-1210.md` — exit 0, no STALE line.
- Suite unchanged by this study: `python3 -m pytest -q` -> `4203 passed, 4 skipped, 206 xfailed` (measured before this commit; a study adds no tests).

READY burst/t_261210204801703d9c 0f66a066922a2a4ab2578e6635dc1017b83f6c5d