# board.py audit follow-up — defect classes vs clean classes, landed audit evidence, and a ranked recipe

Row: t_26121015444329b9f2 (SL-GOAL study, git24). Slug: `board-audit-followup-1210`.
Date of this study: 2026-12-10. Thresholds applied: tools/models/APIs dated after 2026-10-11
(60 days); methods dated after 2024-12-10 (2 years); long-lived interfaces flagged
explicitly and not counted toward the recent-source minimum. This row is a study only:
no code or test files are changed.

## Question

The landed audit of `superleader/board.py` (row t_261210113012b4eec2, commit e3ac5a6,
2026-12-10) left 10 strict-xfail defect tests and 4 green guards in
`tests/audit/test_board_audit.py`. What defect classes did that audit find, which
classes stayed clean, and what is the smallest follow-up that closes the audit while
keeping the client's offline contract (a bad shape raises `BoardError(400, ...)`
before any transport call; retryable statuses stay `_is_retryable`'s set; no token
value in any message; no crash on messy input)?

## Prior work read first

Read before any outside search. Named items, with what each one already proves and
where it stops:

1. `superleader/board.py` (current, 415 lines) — the module under audit. One client
   for the task board REST API: `rows`, `row`, `claim`, `create`, `note`, with an
   injectable transport and a private token. Prior hardening lives in the commits
   below; the module is unchanged since commit e3ac5a6's test-only landing.
2. Commit 9ebfdba (2026-12-06, row t_261206193926e05643): first version of the
   client (`superleader/board.py`). Established the five REST calls, injectable
   transport, `BoardError`, URL encoding and token redaction. `tests/test_board.py`
   (9 tests) pins the baseline contract.
3. Commit 9b4da2d (2026-12-06, row t_261206200512c04d2d): review of SL-KIT-1 to
   SL-KIT-7; no behaviour change counted here beyond confirming the client shape.
4. Commit 866fc57 (2026-12-06, row t_261206203302d8be81): "no secret leaks"
   hardening (`superleader/board.py` +97/- lines). Token redaction in messages and
   repr/str; `tests/test_board.py::test_token_not_in_str_or_repr` pins it.
5. Commit b805fb6 (2026-12-06, row t_261206203219ae3fb3): retry for board reads
   (`superleader/board.py` +42/- lines). `retry.call` around `rows()`/`row()` with
   `_is_retryable` (429, 502, 503, 504, None); backoff sleeps. `tests/test_retry.py`
   (8 tests) pins retry behaviour.
6. Commit 9f0f858 (2026-12-08, row t_261208053321cded4d): edge-case hardening
   (`superleader/board.py` +242/-66, `tests/test_board_edge.py` +612 lines). Coercion
   of base URL, agent/token, status, transport shapes, JSON bodies, IDs, and
   Retry-After; this is where `_coerce_status`, `_coerce_retry_after`, `_as_text`,
   `_id_text` and `_short_message` gained most of their defensive branches.
7. Commit eefdfaa (2026-12-09, row t_2612090946289f0bf5): hosted board gains
   `create` (`superleader/board.py` +38/-1, `tests/test_board_create.py` +136 lines).
   Added `Board.create` with mapping/string/keyword shapes and `BoardError(400, ...)`
   for a missing title. `tests/test_board_create.py` (4 tests) pins it.
8. Commit e3ac5a6 (2026-12-10, row t_261210113012b4eec2, branch
   `burst/t_261210113012b4eec2`): the landed audit row. Changed ONE file only:
   `tests/audit/test_board_audit.py` (+365 lines). The module fixes are the
   READY-PATCH described in that file's docstring; they were not landed, so the 10
   defect tests are `xfail(strict=True)` and the module stays at commit eefdfaa's
   version. This is the prior landed row for this seat (git24).
9. `superleader/retry.py` (used by `board.rows`/`board.row`): retry loop and
   backoff contract that the audit's Retry-After findings must keep consistent
   with `_is_retryable`.
10. Negative search (this tree, before writing): no second audit of this module
    exists beyond the commits above; `tests/audit/test_board_audit.py` is the only
    audit file for it. No board database, notes or tokens were available in this
    worktree, so no board-evidence tallies are claimed below.

## Sources

Every source carries a date. Age class uses the row thresholds above: 60d = tool/API
release after 2026-10-11; 2y = method/tool after 2024-12-10; flagged = long-lived
interface of any age, not counted toward the recent-source minimum.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | commit 9ebfdba, first `board` client | 2026-12-06 | superleader/board.py (git 9ebfdba) | tool, 60d |
| S2 | commit 9b4da2d, SL-KIT-1..7 review | 2026-12-06 | git 9b4da2d | tool, 60d |
| S3 | commit 866fc57, no secret leaks | 2026-12-06 | superleader/board.py (git 866fc57) | tool, 60d |
| S4 | commit b805fb6, retry for board reads | 2026-12-06 | superleader/board.py (git b805fb6) | tool, 60d |
| S5 | commit 9f0f858, edge-case hardening | 2026-12-08 | superleader/board.py + tests/test_board_edge.py (git 9f0f858) | tool, 60d |
| S6 | commit eefdfaa, hosted `create` call | 2026-12-09 | superleader/board.py + tests/test_board_create.py (git eefdfaa) | tool, 60d |
| S7 | commit e3ac5a6, landed audit row (test file only) | 2026-12-10 | tests/audit/test_board_audit.py (git e3ac5a6) | tool, 60d |
| S8 | audit READY-PATCH docstring (defect list + honest negatives) | 2026-12-10 | tests/audit/test_board_audit.py:24-120 | method, 2y |
| S9 | Python `urllib.parse.quote` / `json` (encoding and parsing interfaces used throughout) | long-lived | https://docs.python.org/3/library/urllib.parse.html | flagged long-lived interface, any age |
| S10 | full suite baseline on this clone | 2026-12-10 | `python3 -m pytest -q` -> 3941 passed, 6 skipped, 211 xfailed | measurement, 60d |

Recent sources inside thresholds: S1, S2, S3, S4, S5, S6, S7, S8, S10 = 9 sources.
S9 is flagged proven/long-lived and is not counted in that number.

## Findings

### Defect classes the landed audit found (10 strict-xfail cases)

Each row names the audit test that proves it. Counts are collected test cases; the
audit file has 14 test functions total, 10 of them strict-xfail and 4 green guards.

| Class | Cases | Audit test | Root cause (current module) |
|---|---|---|---|
| A. ID coercion and encoding | 2 | `test_none_id_does_not_target_literal_none_segment`, `test_dot_segment_ids_are_percent_encoded` | `_id_text(None)` is `'None'`, so `row`/`claim`/`note` target `/tasks/None` instead of an empty segment (`board.py:32-39`); `quote(safe='')` never encodes `.`, so a bare `'.'` or `'..'` id survives as a dot-segment that a server/proxy may normalise away (`board.py:360-363, 370-374, 411-415`). |
| B. Blank text titles accepted | 1 | `test_create_blank_text_title_raises_before_request` | `create` rejects only `None`/`''` (`board.py:396-398`); whitespace-only `str`, empty/blank `bytes`/`bytearray`/`memoryview` and a blank mapping title are sent to the server. The hosted `''` refusal is the module's own rule, applied unevenly. |
| C. Hostile mapping leaks RuntimeError | 1 | `test_create_hostile_mapping_raises_board_error_not_runtime` | `row.update(first)` in `create` (`board.py:385-386`) is not guarded; a `Mapping` whose accessors raise propagates `RuntimeError` out of `create` instead of `BoardError(400, ...)`. |
| D. Retry-After scoping and coercion | 3 | `test_retry_after_honoured_on_retryable_5xx_statuses`, `test_invalid_retry_after_candidate_falls_through_to_valid_one`, `test_negative_and_bool_retry_after_are_not_stored` | Retry-After is parsed only on 429 (`board.py:321-324`) although 502/503/504 are retryable (`_is_retryable`, `board.py:181-184`); the first candidate wins even when garbage, suppressing valid body/duplicate-header/alternate-key values; `_coerce_retry_after` (`board.py:56-64`) stores negative finite values and JSON `true` as `1.0`. |
| E. Non-list `tasks` returned verbatim | 1 | `test_rows_non_list_tasks_returns_empty_list` | `rows` returns `tasks` whenever it is not `None` (`board.py:357-358`), so a string/dict/int `tasks` value is returned verbatim and callers iterate characters or keys. |
| F. Error message sanitisation and redaction | 2 | `test_error_message_has_no_control_characters`, `test_long_token_split_by_truncation_does_not_leak` | `_short_message` flattens only `'\n'` (`board.py:165-168`), so CR/NUL/BEL/ESC/TAB survive into `BoardError`; the token is redacted only after the 160-char truncation (`_redact` at the call sites), so a long or boundary-straddling token leaks its leading fragment. |

Total: 2 + 1 + 1 + 3 + 1 + 2 = 10, matching the audit's 10 strict-xfail cases.

### Clean classes the audit pinned as honest negatives

These passed before and after the proposed fixes; they are recorded as probed, not
defects, and a follow-up must not disturb them:

- IDs: `'...'`, `'a..b'` and `'..\\win'` are not dot-segments and keep their
  current encoding (`test_dot_like_but_not_dot_segment_ids_unchanged`).
- IDs: `0` and `False` go through `str()`; bytes/bytearray IDs decode rather than
  becoming `"b'...'"` (pinned in `tests/test_board_edge.py`).
- Create titles: a padded real title such as `' padded '` is sent unchanged; only
  blank titles are rejected (`test_create_padded_title_is_sent_unchanged`).
- Create: extra positional arguments past `cost` are ignored, as in the
  SQLite/GitHub backends (`test_create_extra_positional_args_ignored`).
- Create: numeric, bool and list titles are still sent; other backends accept any
  non-`None` title (`audit docstring, honest negatives`).
- Retry-After: a non-retryable 401 carries no `retry_after` even when the header is
  present (`test_retry_after_not_parsed_for_non_retryable_401`).
- Retry-After: huge/non-finite values and huge ints do not crash and are not stored
  (`tests/test_board_edge.py::test_retry_after_huge_and_non_finite_do_not_crash`).
- Reads: a 500 is not a retryable read status by design; `_is_retryable` stays
  `(429, 502, 503, 504, None)`.
- Error messages: long unicode errors still truncate to exactly 160 characters with
  a trailing `...` (`tests/test_board_edge.py::test_unicode_and_very_long_note_and_error`).
- Guards that must stay green: `rows()` returns `[]` for `null`/missing/empty
  `tasks`, bare JSON lists are returned, transport shapes and injected failures
  become `BoardError` (pinned in `tests/test_board_edge.py`).

### Evidence base (no board notes read)

No board database, notes or tokens were available in this worktree, so no
READY/FIX/HELP/LANDED tallies with timestamps are claimed. Evidence is the commits
above plus the test files. Module test inventory on this clone:
`tests/test_board.py` 9 + `tests/test_board_edge.py` 23 + `tests/test_board_create.py` 4 +
`tests/test_retry.py` 8 + `tests/audit/test_board_audit.py` 14 (10 strict-xfail + 4
green) = 58 collected cases. Full suite baseline on this clone (2026-12-10):
3941 passed, 6 skipped, 211 xfailed. Audit file baseline on this clone:
`python3 -m pytest tests/audit/test_board_audit.py -q` -> 4 passed, 10 xfailed.

## Ranked recipe

Follow-up goal: close the 10 audit defects with the smallest change that keeps the
client's offline contract and the test classes above. Options (builder row scope):

| Rank | Option | C1 closes all 10 | C2 keeps contract | C3 matches retry set | C4 minimal diff | C5 xfail removed | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. Apply the full READY-PATCH in one builder row | 5 | 5 | 5 | 3 | 5 | 23 |
| 2 | B. Split by defect class (6 rows) | 4 | 5 | 5 | 4 | 4 | 22 |
| 3 | C. Fix only redaction + ID classes (A, F) | 2 | 5 | 4 | 5 | 3 | 19 |
| 4 | D. Leave the audit test-only (no module change) | 0 | 5 | 5 | 5 | 1 | 16 |

Criteria stated before scoring (0-5, 5 best): C1 = all 10 strict-xfail cases turn
green; C2 = no crash on messy input, no token leak, `BoardError(400, ...)` before
any transport call for bad shapes; C3 = Retry-After handling stays consistent with
`_is_retryable` and never stores a negative/bool value; C4 = smallest edit surface
and lowest regression risk; C5 = xfail markers can be removed and the audit file
stays green.

Winner: Option A — apply the full READY-PATCH in one builder row. It is the only
option that actually closes the audit; the diff is confined to
`superleader/board.py` and the marker removals in the audit test file, and every
defect already has a named red test. Exception clause: if one class fails to turn
green (L03), split that class into its own recovery row and keep the classes that
passed with their evidence.

## Recipe steps (for the follow-up builder row, in order)

1. Baseline: run `python3 -m pytest tests/audit/test_board_audit.py -q` and record
   10 xfailed / 4 passed on the unmodified module.
2. Fix class A (`_id_text` + a `_quoted_id` helper): return `''` for `None`; quote
   with `safe=''` and replace `.` in a bare `'.'`/`'..'` id with `%2E`; use the
   helper in `row`/`claim`/`note`. Remove the two xfail markers; rerun the file.
3. Fix class B (`create`): reject a title that is `None` or a text-like value
   (str/bytes/bytearray/memoryview) blank after `strip()`, without stripping a real
   title. Remove the one xfail marker; rerun.
4. Fix class C (`create`): wrap `row.update(first)` so a mapping whose accessors
   raise becomes `BoardError(400, ...)` before any transport call. Remove the one
   xfail marker; rerun.
5. Fix class D (`_request` + `_parse_retry_after` + `_coerce_retry_after`): parse
   Retry-After on every status in `_is_retryable`'s set, not only 429; collect
   every candidate and return the first `_coerce_retry_after` accepts; reject
   `bool` and negative finite values. Remove the three xfail markers; rerun.
6. Fix class E (`rows`): return `tasks` only when it is a list, else `[]`.
   Remove the one xfail marker; rerun.
7. Fix class F (`_short_message` + call sites): flatten every character with
   `ord < 32` or `== 127` to a space, including the status-fallback text; add a
   `secret=` parameter and replace the token with `[redacted]` before the 160-char
   truncation, keeping the existing `_redact` afterwards. Remove the two xfail
   markers; rerun.
8. Remove every remaining `@pytest.mark.xfail(strict=True)` from the 10 defect
   tests (they now pass; leaving them makes the suite fail on XPASS).
9. Run `python3 -m pytest -q`; expect the pass count to rise by 10 and xfailed to
   fall by 10, with no new failures.
10. Keep the contract: bad shapes raise before any transport call; Retry-After
    stays scoped to `_is_retryable`; problem/message text names only rows, statuses
    and paths, never token values.

## First executable builder step

Run `python3 -m pytest tests/audit/test_board_audit.py -q` on the unmodified
module and record 10 xfailed / 4 passed. Then make the smallest edit to `_id_text`
in `superleader/board.py` so `None` returns `''`, add the `_quoted_id` helper that
encodes bare `'.'`/`'..'` ids, use it in `row`/`claim`/`note`, remove those two
tests' `@pytest.mark.xfail(strict=True)` markers, and rerun that file before
touching any other defect class. Check: the two named tests pass and the file still
shows 8 xfailed / 6 passed.

## Row note (prior work / gap / first step)

- Prior work reused: commit 9ebfdba (2026-12-06) first client; commit 866fc57
  (2026-12-06) secret-leak hardening; commit b805fb6 (2026-12-06) read retry;
  commit 9f0f858 (2026-12-08) edge-case hardening; commit eefdfaa (2026-12-09)
  hosted `create`; commit e3ac5a6 (2026-12-10) landed audit row (test file only,
  row t_261210113012b4eec2); `superleader/retry.py` as the retry contract.
- Gap researched: the 10 audit defects above (classes A-F) are still open because
  the audit row landed only its test file; no code fix has been applied. The clean
  classes are pinned and must survive the fix.
- First executable step for the follow-up builder row: as stated above — baseline
  the audit file, then fix class A first. Check:
  `python3 -m pytest tests/audit/test_board_audit.py -q`.
- No code is changed by this study row; the module fixes above are the next row's
  job.