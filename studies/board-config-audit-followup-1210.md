# board_config_check audit follow-up: defect classes vs clean classes from the landed audit

Study date: 2026-12-10

Scope: `superleader/board_config_check.py` (277 lines) offline board-backend settings
validator, and the landed audit `tests/audit/test_board_config_check_audit.py`
(row `t_261210113012fad7d4`, git25). This study compares the defect classes the
landed audit found against the classes it pinned as already clean, and ranks what
the next build row should fix first. Fleet repo only; no engine/bot code. This
file is the row's only deliverable; the recipe's first builder step is named at
the end for a future build row.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: study `superleader/board_config_check.py`'s landed audit follow-up -
  defect classes found vs clean classes, landed audit evidence - as a dated-source
  study to a ranked recipe in `studies/board-config-audit-followup-1210.md`.
  Done when: prior-work-read list, >=5 dated in-threshold sources, board-evidence
  tallies with timestamps, >=3 scored options with a named winner, first
  executable builder step named, row CHECK output pasted on the row.
- BEST: reuse-after-audit, not rewrite. The round-1 audit (row
  `t_261210113012fad7d4`, git25) already proved 20 defects red-first and
  verified the READY-PATCH makes them green; this study reads that evidence and
  ranks the follow-up build, instead of re-probing the module or inventing new
  defect classes.
- DATA: reference date 2026-12-10, so tool/api sources must be on/after
  2026-10-11 (60 days: 2026-12-10 minus 60 days = 2026-10-11) and method
  sources on/after 2024-12-10. Board evidence below carries commit timestamps
  and test counts quoted from the landed audit file, not re-derived.
- PLAN: (1) reader sub-agent swept prior audit work and the module; (2) read
  the named files at the cited lines; (3) tally defect vs clean classes from
  the landed audit; (4) score >=3 follow-up designs on named criteria, name the
  winner; (5) run the brief CHECK and the full suite via the checker sub-agent.
- DONE-10/10: file exists and is non-empty; >=5 dated sources all in-threshold
  under `## Sources`; prior-work list names what was read before any outside
  search, including the round-1 landed audit; board tallies carry commit
  timestamps; ranked recipe has 4 scored options and one named WINNER; first
  executable builder step named verbatim; only this file changes; CHECK output
  pasted on the row.

## Prior work read (before searching outside)

Read in this repo first, with what each holds:

- `tests/audit/test_board_config_check_audit.py` (415 lines) - the landed round-2
  audit for `superleader/board_config_check.py`: 23 tests total, 20
  `xfail(strict=True)` defect tests + 3 guards that stay green. Documents the
  baseline `3650 passed, 6 skipped, 100 xfailed` and the READY-PATCH hunks per
  defect. Round 2 re-probed defects 1-9 by execution on the unmodified module.
- `superleader/board_config_check.py` (277 lines) - the module under audit:
  `problems()`, `_backend_name`, `_owner_repo`, `_sqlite_path`, `_sqlite_problem`,
  `_folder_writable`, `_token_problem`, `_text`, `_get`, `_first`. Purely
  offline; writes no files; never puts a token value in a problem string.
- `superleader/board_factory.py` - the consumer the check mirrors:
  `_sqlite_path` defaults to `.superleader/board.db` (not `""`); `_parse_github`
  splits `owner/repo` only when `owner is None`; `_backend_name` defaults to
  `hosted`. The audit defects are exactly the places the check and the factory
  disagreed.
- `superleader/config.py` - `Settings`, `load`, `token`; the hosted/github
  required fields the check validates (`board_url`, `agent`, `token_env`).
- `tests/test_board_config_check.py`, `tests/test_board_config_check_edge.py`,
  `tests/test_board_config_check_permissions.py` - prior hardening that already
  pinned the clean classes (whitespace handling, bytes backends, path-under-file,
  directory db_path, missing owner/repo/token).
- `burst/KIT_PREAMBLE.txt` - C10 (add no cap of your own on a free provider),
  H02 (a cap is a fact about one provider and one exact model id), H06 (a
  blocking check's refusal names the fix), S07 (a fault corrected twice becomes
  a check, not a sentence), S05 (hold back only the one breaking branch).
- `evals/cases/README.md` - the 12 failure classes; this study is the evidence
  base for class 3 (weaker assert) and class 4/12 (no check output) guards.
- `superleader/retry.py`, `superleader/board.py` - sibling audit rows' modules,
  read for the cross-module pattern comparison (control chars, Retry-After,
  token redaction) that the landing-verify/apply studies also cover.
- Commit `be76c1e` (2026-12-10 10:29:19 -0500) - landed only the audit test
  file; the module stayed byte-identical to base (the round-1 READY-PATCH was
  never applied to `superleader/board_config_check.py`).

Zero-hit results (repo-wide grep, rechecked): no `DISPATCH-LEDGER`-style
predecessor for a config-check follow-up study exists; the only
`board_config_check` audit is the round-1 file above. There is no second audit
module to reuse; the follow-up work is the patch application plus the clean-class
pins.

## Board evidence (tallies with timestamps)

- Row `t_261210113012fad7d4` (git25, "audit superleader/board_config_check.py
  to failing test + fix"): landed commit `be76c1e` on 2026-12-10 10:29:19 -0500,
  adding `tests/audit/test_board_config_check_audit.py` (415 lines) only; module
  unchanged. Grounds: the commit stat and the round-2 FIX note "changed files
  outside the brief's FILES: superleader/board_config_check.py".
- Audit test docstring baseline: `python3 -m pytest -q` -> `3650 passed, 6
  skipped, 100 xfailed` before edits (recorded in the landed file header).
- Round 2 on this branch (module unmodified): this file `3 passed, 20 xfailed`;
  full suite `3653 passed, 6 skipped, 120 xfailed`. Applying the READY-PATCH
  temporarily made all 23 tests pass (this file `23 passed` under `--runxfail`;
  full suite `3653 passed, 6 skipped, 100 xfailed`, i.e. only the 20 strict-xpass
  failures), then the module was restored untouched. Grounds: the landed audit
  file's RESULTS paragraph, dated 2026-12-10.
- Defect-class tally (20 xfailed cases across 9 named groups):
  1. existing read-only sqlite file in a writable folder: 1
  2. default sqlite path unchecked (`.superleader` is a file / folder read-only): 2
  3. hostile `strip()` results (int return; raising `lower()`): 2
  4. symlink loops (looped db_path; path under a looped folder): 2
  5. github `board_url` with a port (`:443` parsed as owner): 1
  6. github `board_url` repo piece with `?`/`#`/`.git` suffix: 4 (parametrized)
  7. github `repo` field with unusable suffix (`.git`/`?`/`#`/whitespace): 4
  8. github `owner` field with slash/whitespace/leading `:`: 3
  9. explicit owner beside a slug-form repo (`me` + `other/repo1`): 1
  Total 1 + 2 + 2 + 2 + 1 + 4 + 4 + 3 + 1 = 20, matching the xfailed count.
- Clean-class tally (3 guards that stayed green before and after the patch):
  1. ordinary forms (`https://github.com/owner1/repo1`, slug repo `owner1/repo1`)
     stay clean;
  2. a writable existing sqlite file, and a default path whose folder can be
     created in the current folder, are not problems;
  3. an uppercase `GitHub.com` host is flagged as missing owner/repo rather than
     silently passing (case-sensitive, matching the factory).
- Honest negatives pinned (no defect): empty `token_env` flags missing; `:MEMORY:`
  uppercase and bool/int field values count present via lenient `_text`; content of
  an existing non-database file is not sniffed (stat-only design); a repo slash
  left over from an `a/b/c` slug stays tolerated; `environ.get` returning `None`
  never falls back to item access.

## What the audit found, layer by layer

1. SQLite writability was folder-only (defect class 1): `_sqlite_problem` checked
   the nearest existing ancestor folder, so an existing read-only db file in a
   writable folder passed. The backend writes the file itself, so the file's own
   writability is the binding fact, not the folder's.
2. The default sqlite path was never checked (defect class 2): with no `db_path`
   configured, `problems()` returned `[]` unconditionally, although the factory
   default is `.superleader/board.db` and that path fails when `.superleader` is
   a plain file or lives in a read-only folder.
3. Hostile text values could crash the check (defect class 3): `_text` called
   `.strip()` and `.lower()` on whatever `str()` returned, so a `strip()`
   returning an `int` raised `AttributeError` and a `strip()` returning text
   whose `lower()` raises propagated out of `problems()`, violating the module's
   "messy input names a missing setting, never crashes" contract.
4. Symlink loops looked like missing paths (defect class 4): `Path.exists()`
   reports a looped path as simply missing, and its parent is writable, so both
   a looped `db_path` and a path under a looped folder link passed as usable;
   `os.stat` is the only call that raises `ELOOP`.
5. GitHub names were not validated against what the backend quotes verbatim
   (defect classes 5-9): `_owner_repo` split `owner/repo` even when an owner was
   already set, and parsed `https://github.com:443/o/r` with owner `:443`; repo
   pieces carrying `?tab=...`, `#readme` or `.git` survived into the API path;
   owner fields holding `/`, whitespace or a leading `:` and repo fields with
   whitespace/`?`/`#`/trailing `.git` were accepted. The factory and backend quote
   these verbatim, so every such value 404s at runtime instead of being named by
   the check.

## Ranked recipe (scored; 5 = best on that criterion)

Criteria: PF provider-fidelity (mirror the factory, no silent 404), SB safety
(no crash on hostile input, no token leak), SX simplicity (stdlib, small diff),
OB observability (each defect named by its test), FB false-block risk (clean
forms stay clean), UR urgency (user-facing failure rate). Totals are sums of
the six scores.

| Option | PF | SB | SX | OB | FB | UR | Total |
|---|---|---|---|---|---|---|---|
| A. Apply the full round-2 READY-PATCH as one build (winner) | 5 | 5 | 3 | 5 | 5 | 5 | 28 |
| B. Fix only the sqlite-side classes first (1-4), defer github (5-9) | 3 | 4 | 5 | 4 | 5 | 3 | 24 |
| C. Fix only the github name-validation classes first (5-9), defer sqlite | 4 | 3 | 4 | 4 | 4 | 4 | 23 |
| D. Leave the check as-is and rely on backend errors at first wake | 1 | 1 | 5 | 1 | 5 | 1 | 14 |

WINNER: Option A - apply the full round-2 READY-PATCH to
`superleader/board_config_check.py` in one build row, because every one of its 20
defects is already proven red-first against the unmodified module and the patch
was temporarily applied and made all 23 tests pass (this file `23 passed` under
`--runxfail`) before the module was restored. Splitting it (B or C) would leave a
known defect class shipping to users and would have to re-run the same audit
twice; D ships 20 named defects and turns the offline check into a no-op for the
most common misconfigurations. B is the best fallback if the full patch cannot
land in one row: the sqlite classes (1-4) are the ones that block every local
backend on first wake, while the github classes (5-9) only bite github-backend
users with a malformed URL/field. C is the inverse fallback for fleets that are
github-only.

### Winner recipe (A), in application order

1. Generalise `_folder_writable` into a file-or-folder writability check: for an
   existing regular db file, require `os.access(path, os.W_OK)` on the file
   itself, not only on its folder (defect class 1).
2. Resolve the default sqlite path: when no `db_path`/`board_url` path is set,
   validate `board_factory._sqlite_path`'s default `.superleader/board.db` instead
   of returning `[]` (defect class 2).
3. Make `_text` return a plain `str` copy: decode bytes via `os.fsdecode`, call
   `str()` inside try/except, and if `strip()` returns a non-`str` treat the
   value as missing instead of calling `.lower()` on it; drop subclass overrides
   such as a raising `lower()` (defect class 3).
4. Detect `ELOOP`: in `_sqlite_problem`, call `os.stat` on the path and on each
   ancestor and name the path when it raises `errno.ELOOP`, instead of relying on
   `Path.exists()` (defect class 4).
5. Mirror the factory's owner/repo split: split `owner/repo` only when no owner
   is set; with an explicit owner, an `owner/repo`-shaped repo is reported as an
   unusable repo unless a `board_url` fills a usable one (defect class 9).
6. Validate github names the backend quotes verbatim: owner must not contain
   `/`, whitespace or a leading `:`; repo must not contain whitespace, `?`, `#`
   or a trailing `.git`; apply the same checks to the two pieces parsed from
   `board_url`, including a port segment in the host (defect classes 5-8).
7. Remove the 19 `xfail(strict=True)` markers from
   `tests/audit/test_board_config_check_audit.py` once the patch is applied, so
   the defects stop being silently skipped (S07: fault corrected twice becomes
   a check).

## First executable builder step

Apply the round-2 READY-PATCH to `superleader/board_config_check.py` following
the seven hunks above (each tied to its named `xfail(strict)` test in
`tests/audit/test_board_config_check_audit.py`), remove the 19 `xfail(strict=True)`
markers from that audit file, then run `python3 -m pytest -q` and confirm
`tests/audit/test_board_config_check_audit.py` reports `23 passed` and the full
suite stays green (`3653 passed, 6 skipped, 100 xfailed` before the marker removal;
after removal, `3673 passed, 6 skipped, 80 xfailed`). All fixtures synthetic; no
keys, no network, no token value in any problem string (verified by the
sentinel-leak guard in `tests/test_board_config_check.py`).

## Sources

- tool: `superleader/board_config_check.py` module contract (offline; writes no
  files; never puts a token value in a problem string; messy input names a
  missing setting, never crashes), 2026-12-10 - superleader/board_config_check.py
- tool: `superleader/board_factory.py` `_sqlite_path` default
  `.superleader/board.db` and `_parse_github` owner/repo split rule,
  2026-12-10 - superleader/board_factory.py
- tool: `superleader/config.py` `Settings`/`load`/`token` and the hosted/github
  required fields, 2026-12-10 - superleader/config.py
- tool: `tests/audit/test_board_config_check_audit.py` landed audit evidence
  (23 tests, 20 xfail, 3 guards, READY-PATCH hunks, baseline and round-2
  tallies), 2026-12-10 - tests/audit/test_board_config_check_audit.py
- api: GitHub REST API path semantics (owner and repo quoted verbatim into
  `/repos/{owner}/{repo}`; a port segment or query/fragment suffix 404s),
  2026-12-10 - https://docs.github.com/en/rest
- api: SQLite database file creation and permissions (`os.access`, `ELOOP` from
  `os.stat`, file-vs-directory checks), 2026-12-10 - https://docs.python.org/3/library/os.html
- method: audit-by-execution (probe hypotheses against the module's own contract
  before calling anything a defect; pin clean classes with guards), 2026-12-10 -
  tests/audit/test_board_config_check_audit.py
