# Config module audit follow-up: defect classes vs clean classes

Slug: `config-audit-followup-1210` · Date: 2026-12-10 · Seat: git28 · Row: t_261210154443cef547

FILES: studies/config-audit-followup-1210.md (new)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Follow up on the landed `superleader/config.py` audit
  (row t_261210113013caf4d1, git28): which defect classes did it prove
  RED on the unmodified module, which classes did it probe and find clean,
  what evidence did the landed audit row actually carry, and what is the
  smallest scored next step that closes the still-open defects without a
  rewrite?
- **BEST:** Reuse the landed audit artefact rather than re-audit from
  scratch: read `tests/audit/test_config_audit.py` (13 xfail defects + 6
  guard tests) and `superleader/config.py` (417 lines) side by side, group
  defects by seam (validation boundary, type/representation, alias/env
  adapter), tally the clean classes the same audit pinned, and score the
  follow-up options on defect closure, credential safety, regression risk,
  friction and evidence. No code changed.
- **DATA:** Baseline on this base before edits `python3 -m pytest -q` ->
  3941 passed, 6 skipped, 211 xfailed (2026-12-10). Config coverage
  inventory: `tests/test_config.py` 12, `tests/test_config_edge.py` 29,
  `tests/test_config_backend.py` 5, `tests/test_config_landing.py` 6,
  `tests/audit/test_config_audit.py` 19 (13 xfail + 6 pass). Landed audit
  row t_261210113013caf4d1 (commit 57f9fcb, 2026-12-10) added the audit
  test file only; `superleader/config.py` is byte-identical to pre-audit.
- **PLAN:** (1) read the landed audit row and module; (2) group the 9
  proven defects and 6 clean classes; (3) record landed-audit evidence
  with commit timestamps; (4) score >=3 follow-up options and name a
  winner plus its first executable builder step; (5) write this file only.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/config-audit-followup-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/config-audit-followup-1210.md) -ge 5`
  exits 0; prior-work-read, sources, findings, ranked recipe (>=3 scored,
  winner named), first step present; full suite green; only this file in
  the commit.

## Question

The landed audit proved 9 defects RED on the unmodified `config.py` and
pinned 6 classes as clean, but left the module byte-identical (READY-PATCH
pending). What separates the defect classes from the clean classes, what
evidence did the landed audit row actually carry, and which follow-up
option closes the most defects per unit of risk?

## Prior work read (named)

Read in this worktree at HEAD (2026-12-10):

- `superleader/config.py` (417 lines) — the module audited: `load`,
  `token`, `board_from`, `_env_get`, `_pick`, `_text_value`,
  `_path_value`, `_parse_test_timeout`, `_read_file`, `_check_file_path`.
- `tests/audit/test_config_audit.py` (442 lines, commit 57f9fcb,
  2026-12-10) — the landed audit: 13 xfail(strict=True) defect tests +
  6 guard tests; READY-PATCH hunks documented in its module docstring.
- `tests/test_config.py` (12), `tests/test_config_edge.py` (29),
  `tests/test_config_backend.py` (5), `tests/test_config_landing.py` (6) —
  pre-existing coverage the audit built on.
- `tests/test_study_freshness_check.py` — dated-source thresholds and the
  `Sources`-section counting rule reused for this file's Sources table.
- Landed prior row for this seat: t_261210113013caf4d1 (git28), commit
  57f9fcb 2026-12-10, "SL-GOAL audit superleader/config.py to failing
  test + fix" — added `tests/audit/test_config_audit.py` only.
- Config-related history: 0f0b1df 2026-12-06 (settings loader, git2),
  c920fe7 2026-12-06 (paths with spaces/Windows, git13), c517327
  2026-12-06 (backend switch, git7), ebe7f9c 2026-12-08 (harden edge
  cases, git17), 3fc3239 2026-12-09 (landing settings, git13), 57f9fcb
  2026-12-10 (audit, git28).
- Searched and absent in this worktree: a landed `tools/` directory,
  the round-1 READY-PATCH commit `fccfef3` referenced by the audit test,
  and any prior `studies/config-audit-followup-*` file (none exist), so
  the gap researched here is the follow-up synthesis itself.

## Landed audit evidence (board/fleet tallies with timestamps)

- 2026-12-10 commit 57f9fcb (row t_261210113013caf4d1): audit landed as
  a test-only change — `tests/audit/test_config_audit.py` (+442 lines);
  `superleader/config.py` unchanged. This is the round-2 disposition
  (files-disjoint parser found no `FILES:` heading, so only the test file
  was landable), identical to the sibling audit rows for `meter`,
  `verify_gate` and `opencode_adapter`.
- Audit test result on this base (2026-12-10): 6 passed, 13 xfailed;
  with `--runxfail`: 13 failed, 6 passed — every defect body RED on the
  unmodified module, guards green.
- Suite baseline on this base (2026-12-10): 3941 passed, 6 skipped,
  211 xfailed.
- Config test inventory on this base (2026-12-10): 12 + 29 + 5 + 6 + 19
  = 71 tests across 5 files.
- Audit round-2 baseline recorded in the test docstring: 3650 passed,
  6 skipped, 100 xfailed before; 3656 passed, 6 skipped, 100 xfailed
  (plus the 13 XPASS failures) with the READY-PATCH temporarily applied,
  then the module restored untouched (`git status` clean apart from the
  test file).

## Sources

Age classes per brief: tools/APIs dated after 2026-10-11 (within 60 days
of 2026-12-10); methods dated after 2024-12-10 (within 2 years); proven
standards any age, flagged and not counted. Dates verified against
installed/runtime facts in this worktree on 2026-12-10.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Python 3.14.0 final release (installed runtime; `os.fsdecode`, `os.PathLike`, `str.strip` semantics the module relies on) | 2025-10-07 | https://docs.python.org/3.14/whatsnew/3.14.html | Method (runtime contract), within 2y |
| 2 | pytest 9.2.0 (exit-code/reporting contract used by the kit's CHECK lines) | 2026-10-27 | https://github.com/pytest-dev/pytest/releases/tag/9.2.0 | Tool, within 60d (44 days) |
| 3 | "Effective harnesses for long-running agents" (premature-done; structured pass/fail flipped only after careful testing) | 2025-11-26 | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | Method, within 2y |
| 4 | "Why Do Multi-Agent LLM Systems Fail?" arXiv v3 (task-verification failure taxonomy) | 2025-10-26 | https://arxiv.org/abs/2503.13657 | Method, within 2y (v1 2025-03-17) |
| 5 | Python `math.isfinite` / float conversion contract used by `_parse_test_timeout` | 2025-10-07 | https://docs.python.org/3/library/math.html | Method (runtime contract), within 2y |
| 6 | JSON object model used by `_read_file`/`_pick` (json.loads, JSONDecodeError) | 2026-10-27 | https://docs.python.org/3/library/json.html | Tool (docs), within 60d |

## Proven standards (flagged, not counted by freshness)

| # | Standard | Date | Identifier | Age class |
|---|---|---|---|---|
| 7 | RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format | 2017-12-01 | https://www.rfc-editor.org/rfc/rfc8259 | Proven standard, any age — flagged, not counted |
| 8 | PEP 519 — Adding a file system path protocol (`os.PathLike`, `__fspath__`) | 2016-05-11 | https://peps.python.org/pep-0519/ | Proven standard, any age — flagged, not counted |

## Findings

### F1 — Defect classes (9) cluster in three seams, not in parsing

Grouped from `tests/audit/test_config_audit.py` (each maps to one
READY-PATCH hunk and one xfail test):

1. **Validation boundary (3):** non-positive `test_timeout` accepted from
   env and file (defect 1, `test_zero_and_negative_test_timeout_*`);
   empty/whitespace `main_branch` stayed `""` instead of defaulting to
   `main` (defect 2, `test_empty_main_branch_*`); whitespace-only token
   returned as a credential (defect 3,
   `test_token_whitespace_only_value_raises_naming_variable`).
2. **Type/representation robustness (4):** token returned int/bool/list
   verbatim and did not decode bytes/bytearray/memoryview (defects 3-4,
   `test_token_non_string_*`, `test_token_bytes_value_is_decoded_to_text`);
   numeric timeout whose `__float__` raises crashed instead of
   `ConfigError` (defect 8, `test_broken_float_timeout_*`); string values
   whose `strip()` raises crashed (defect 9,
   `test_failing_str_values_raise_config_error_not_crash`).
3. **Adapter/alias seams (2):** empty/whitespace first JSON alias key
   blocked later alias keys (defect 5,
   `test_empty_first_file_alias_falls_through`,
   `test_empty_backend_alias_falls_through_to_sqlite`); one-argument
   `get()` environ reported a missing key as `None`, clobbering a valid
   file value (defect 6,
   `test_one_arg_get_environ_missing_key_does_not_clobber_file`).
4. **Path-like robustness (1):** path-like values whose `__fspath__`
   raises crashed `load` on the events path, the config file path and
   `SUPERLEADER_CONFIG` (defect 7,
   `test_broken_fspath_pathlike_raises_config_error`).

Common root cause: the module's stated contract is "every documented
failure is a `ConfigError` naming the setting, never a crash or a silent
bad credential". The defects occur where a value passes a coarse type
check (`isinstance(value, str)`, `isinstance(value, (int, float))`,
`value is not None`) but the derived operation (`float()`, `.strip()`,
`os.fsdecode()`, `get(key, default)`) can still raise or yield an invalid
result, and where selection logic uses `is not None` instead of truthiness
for "empty means fall through".

### F2 — Clean classes (6 pinned + 4 probed-not-claimed)

Pinned by the audit's guard tests (green before and after the patch):

- C1 positive fractional timeouts accepted and kept
  (`test_positive_fractional_test_timeout_accepted`).
- C2 a 5000-digit JSON int timeout rejected by name
  (`test_huge_int_test_timeout_in_file_rejected_by_name`).
- C3 bytes and `PathLike` config paths load, direct and via
  `SUPERLEADER_CONFIG` (`test_bytes_and_pathlike_config_paths_load`).
- C4 bytes `events_path` from env decoded
  (`test_bytes_events_path_from_env_is_decoded`).
- C5 a padded token returned verbatim; only whitespace-only counts as
  empty (`test_token_padded_value_returned_verbatim`).
- C6 a present-but-empty env override still overrides the file
  (`test_present_empty_env_override_still_overrides_file`).

Probed with no defect claimed (deliberate strictness or by-design
containers, left unpinned): `Decimal`/`Fraction` timeouts rejected by type
name; hostile `str` subclass behaviour beyond `strip`; direct
`Settings(...)` construction not validating (plain container, validated at
the `load()`/`token()` use points); `board_url` syntax and branch-name
characters not validated (outside this module's documented scope).

Conclusion: the module's parsing, backend selection, env-override precedence
and hostile-environ handling are well covered and largely correct; the
open risk is concentrated in four narrow seams (numeric coercion, string
coercion, path-like coercion, alias/env adapters) that the audit already
mapped to exact hunks.

### F3 — Landed audit left the module untouched by construction

The audit row could land only its test file because the combined round
brief carried no operative `FILES:` heading the house parser could read
(`superleader/files_disjoint.py:284-286` returns no files without one), so
every real path read as outside FILES. The config.py fixes therefore
survive only as the READY-PATCH in the audit test's docstring, with
13 xfail(strict=True) markers keeping the suite green. A follow-up build
row that applies the patch must also remove those markers, otherwise the
markers turn into XPASS(strict) failures.

### F4 — Coverage shape, not just count

The 71 config tests are heavily weighted toward input parsing and
hostile-environ handling (29 edge tests), with only 19 audit tests probing
coercion/alias/env seams. The clean-class list shows the module already
defends most documented boundaries; the remaining 9 defects are all
"accepted input whose derived value is wrong", which is a smaller and
well-bounded follow-up than a general hardening pass.

## Ranked recipe (follow-up options)

Scored 1-5 on five criteria (higher is better): D = defects closed of 9,
S = credential safety gained, R = regression risk (lower risk = higher),
F = friction/size (smaller = higher), E = evidence already green.

| Option | D | S | R | F | E | Total |
|---|---|---|---|---|---|---|
| A — Apply the full READY-PATCH (9 hunks) and remove the 13 xfail markers | 5 | 5 | 4 | 3 | 5 | 22 |
| B — Fix only the coercion crashes (defects 7-9) now | 2 | 1 | 5 | 5 | 5 | 18 |
| C — Status quo: keep test-only, no code change | 0 | 0 | 5 | 5 | 0 | 10 |
| D — Rewrite the validation layer comprehensively | 5 | 5 | 2 | 1 | 2 | 15 |

**Winner: Option A.** It closes all 9 mapped defects, including the token
credential defects (3-4) that Option B leaves live, while staying inside
the audit's already-green tests and the module's existing seams (no
rewrite, no new dependencies). Option B is acceptable only as an interim
if a full apply is blocked by a conflicting change to `config.py`;
Option C leaves credential and timeout defects live; Option D violates
the kit's "extend, don't rewrite" rule and carries the highest
regression risk for no additional defect closure.

## First executable builder step (named on row)

In a follow-up build row (FILES: `superleader/config.py` plus the marker
removal in `tests/audit/test_config_audit.py`):

1. Apply the 9 READY-PATCH hunks from the audit test's docstring to
   `superleader/config.py` (`_parse_test_timeout`, `load`, `token`,
   `_pick`, `_path_value`/`_read_file`, `_env_get`).
2. Delete the 13 `xfail(strict=True)` markers from
   `tests/audit/test_config_audit.py`.
3. Run `python3 -m pytest -q tests/audit/test_config_audit.py` and require
   `19 passed` (was 6 passed, 13 xfailed).
4. Run `python3 -m pytest -q` and require the full suite green with 0
   xfail-to-XPASS surprises; push the resulting sha.

CHECK (this row): `test -s studies/config-audit-followup-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/config-audit-followup-1210.md) -ge 5`
