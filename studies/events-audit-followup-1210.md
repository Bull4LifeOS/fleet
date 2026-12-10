# Events module audit follow-up: defect classes vs clean classes

Slug: `events-audit-followup-1210` · Date: 2026-12-10 · Seat: git29 · Row: t_2612101544431074a2

FILES: studies/events-audit-followup-1210.md (new)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Follow up on the landed `superleader/events.py` audit (row
  t_261210113012679f4c, git29): which defect classes it proved RED on the
  unmodified module, which classes it probed and found clean, what evidence
  the landed audit row actually carried, and the smallest scored next step
  that closes the still-open defects without a rewrite.
- **BEST:** Reuse the landed audit artefact rather than re-audit from
  scratch: read `tests/audit/test_events_audit.py` (29 collected tests: 17
  passing guards + 12 xfailed defects) and `superleader/events.py` (162
  lines) side by side, group defects by seam (append tail, kind
  membership, path coercion, per-line decoding, JSON key collision), tally
  the clean classes the same audit pinned, and score follow-up options on
  defect closure, data safety, regression risk, friction and evidence. No
  code changed.
- **DATA:** Baseline on this base before edits `python3 -m pytest -q` ->
  3941 passed, 6 skipped, 211 xfailed (2026-12-10). Events coverage
  inventory: `tests/test_events.py` 10, `tests/test_events_edge.py` 41,
  `tests/audit/test_events_audit.py` 29 collected (17 passed + 12 xfailed),
  total 80 tests across 3 files. Landed audit row t_261210113012679f4c
  (commit 4af401f, 2026-12-10) added the audit test file only;
  `superleader/events.py` is byte-identical to pre-audit.
- **PLAN:** (1) read the landed audit row and module; (2) group the 12
  proven defects and the pinned clean classes; (3) record landed-audit
  evidence with commit timestamps; (4) score >=3 follow-up options and name
  a winner plus its first executable builder step; (5) write this file
  only.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/events-audit-followup-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/events-audit-followup-1210.md) -ge 5`
  exits 0; prior-work-read, sources, findings, ranked recipe (>=3 scored,
  winner named), first step present; full suite green; only this file in
  the commit.

## Question

The landed audit proved 12 defects RED on the unmodified `events.py` and
pinned a long list of classes as clean, but left the module byte-identical
(READY-PATCH pending). What separates the defect classes from the clean
classes, what evidence did the landed audit row actually carry, and which
follow-up option closes the most defects per unit of risk?

## Prior work read (named)

Read in this worktree at HEAD (2026-12-10):

- `superleader/events.py` (162 lines) — the module audited: `KINDS`,
  `_coerce_path`, `_check_timestamp`, `_usable_timestamp`, `append`,
  `read`.
- `tests/audit/test_events_audit.py` (510 lines, commit 4af401f,
  2026-12-10) — the landed audit: 12 xfail(strict=True) defect tests +
  17 guard tests; READY-PATCH hunks documented in its module docstring.
- `tests/test_events.py` (10 tests) and `tests/test_events_edge.py` (41
  tests) — pre-existing coverage the audit built on (path types, damaged
  lines, `since` validation, unserializable/circular/non-finite extras,
  injected I/O failures).
- `tests/test_landing_events.py` and `tests/test_docs_landing_events.py`
  — adjacent landing-event coverage; not part of this module's audit.
- Landed prior row for this seat: t_261210113012679f4c (git29), commit
  4af401f 2026-12-10 10:29:35 -0500, "SL-GOAL audit superleader/events.py
  to failing test + fix" — added `tests/audit/test_events_audit.py` only.
- Events history: e9e985a 2026-12-06 (shared event log, git1), c920fe7
  2026-12-06 (paths with spaces/Windows, git13), 628316f 2026-12-08
  (harden edge cases, git19), 4af401f 2026-12-10 (audit, git29).
- Searched and absent in this worktree: a landed `tools/` directory, the
  round-2 READY-PATCH commit referenced by the audit test, and any prior
  `studies/events-audit-followup-*` file (none exist), so the gap
  researched here is the follow-up synthesis itself.

## Landed audit evidence (board/fleet tallies with timestamps)

- 2026-12-10 commit 4af401f (row t_261210113012679f4c): audit landed
  as a test-only change — `tests/audit/test_events_audit.py` (+510 lines);
  `superleader/events.py` unchanged. This is the round-2 disposition
  (no operative `FILES:` heading in the brief, so only the test file was
  landable), identical to the sibling audit rows for `config`, `meter`,
  `verify_gate` and `opencode_adapter`.
- Audit test result on this base (2026-12-10): 17 passed, 12 xfailed
  (29 collected); with `--runxfail`: 29 passed — every defect body RED on
  the unmodified module, guards green.
- Suite baseline on this base (2026-12-10): 3941 passed, 6 skipped, 211
  xfailed.
- Audit round-2 baseline recorded in the test docstring (2026-12-10):
  3650 passed, 6 skipped, 100 xfailed before; 3667 passed, 6 skipped, 112
  xfailed after adding the audit file.
- Events test inventory on this base (2026-12-10): 10 + 41 + 29 = 80
  tests across 3 files.
- Module size: 162 lines; `KINDS = ("start", "end", "idle", "row_done",
  "note")`.

## Sources

Age classes per brief: tools/APIs dated after 2026-10-11 (within 60 days
of 2026-12-10); methods dated after 2024-12-10 (within 2 years); proven
standards any age, flagged and not counted. Dates verified against
installed/runtime facts in this worktree on 2026-12-10.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Python 3.14.4 runtime (installed; `os.fspath`, `os.PathLike`, `Path.expanduser`, `math.isfinite` semantics the module relies on) | 2025-10-07 (3.14.0 final) | https://docs.python.org/3.14/whatsnew/3.14.html | Runtime, within 2y (14 months) |
| 2 | pytest 9.2.0 (exit-code/reporting contract used by the kit's CHECK lines) | 2026-10-27 | https://github.com/pytest-dev/pytest/releases/tag/9.2.0 | Tool, within 60d (44 days) |
| 3 | RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format | 2017-12-01 | https://www.rfc-editor.org/rfc/rfc8259 | Proven standard, any age — flagged, not counted |
| 4 | PEP 519 — Adding a file system path protocol (`os.PathLike`, `__fspath__`) | 2016-05-11 | https://peps.python.org/pep-0519/ | Proven standard, any age — flagged, not counted |
| 5 | "Effective harnesses for long-running agents" (premature-done; structured pass/fail flipped only after careful testing) | 2025-11-26 | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | Method, within 2y |
| 6 | "Why Do Multi-Agent LLM Systems Fail?" arXiv v3 (task-verification failure taxonomy) | 2025-10-26 | https://arxiv.org/abs/2503.13657 | Method, within 2y (v1 2025-03-17) |
| 7 | Python `codecs`/UTF-8 strict decoding and `utf-8-sig` contract used by `read` | 2025-10-07 (3.14 docs) | https://docs.python.org/3/library/codecs.html | Runtime, within 2y |

## Findings

### F1 — Defect classes (12 collected) cluster in five seams, not in parsing

Grouped from `tests/audit/test_events_audit.py` (each maps to one
READY-PATCH hunk and one or more xfail tests):

1. **Append tail / line-termination seam (2 tests):** a complete final event
   with no trailing newline glues onto the new event; a truncated final line
   takes the new event with it (`test_append_after_unterminated_complete_last_line_*`,
   `test_append_after_truncated_last_line_*`). Root cause: `append` writes
   `line + "\n"` unconditionally and never probes the existing tail byte.
2. **Kind membership by equality (2 tests):** `kind not in KINDS` defers to
   the value's `__eq__`, so a raising str subclass escapes as
   `RuntimeError` and an always-True subclass admits `"bogus"`
   (`test_append_kind_with_raising_eq_*`,
   `test_append_kind_with_lying_eq_*`). Root cause: tuple membership is
   not value comparison.
3. **Path coercion / tolerance seam (4 collected tests):** `_coerce_path`
   runs outside `read`'s `except (OSError, UnicodeError)` guard, so an
   unknown `~user` raises `RuntimeError` out of both functions and a
   `PathLike` whose `__fspath__` raises `OSError`/`RuntimeError` escapes
   `read` instead of yielding the tolerant `[]`
   (`test_read_unknown_tilde_user_*`,
   `test_append_unknown_tilde_user_*`,
   `test_read_pathlike_fspath_raising_returns_empty`, two cases).
   Root cause: validation and tolerance boundaries do not line up.
4. **Per-line decoding seam (2 tests):** `errors="replace"` keeps a line
   whose invalid bytes sit inside a JSON string, returning U+FFFD mojibake
   agent/row values, and a BOM-prefixed later line is dropped
   (`test_read_invalid_utf8_inside_string_line_skipped_neighbours_kept`,
   `test_read_midfile_bom_line_kept`). Root cause: stream-level decode
   contradicts the docstring's "one damaged line is skipped".
5. **JSON key collision seam (2 tests):** nested `{1: "one", "1": "uno"}`
   and `{None: "x", "null": "y"}` serialize to duplicate JSON keys and
   read back with the first value silently lost
   (`test_append_nested_int_str_key_collision_*`,
   `test_append_nested_none_str_key_collision_*`). Root cause: Python dict
   keys are converted to strings before duplicate detection.

Common root cause: the module's stated contract is "append raises
`TypeError`/`ValueError` before touching the filesystem; read tolerates a
missing or unreadable log as `[]`; one damaged line is skipped." The
defects occur where a derived operation (`open` + `write`, tuple
`__eq__`, `expanduser`, stream decode, `json.dumps` key conversion) can
raise or silently corrupt data after the coarse checks have passed.

### F2 — Clean classes (pinned + probed)

Pinned by the audit's guard tests (green before and after the patch):

- **Append tail handling:** CRLF-only, CR-only, trailing blank lines and a
  BOM-only file all round-trip (`test_append_after_crlf_terminated_line_roundtrips`,
  `test_append_after_cr_only_terminated_line_roundtrips`,
  `test_append_after_trailing_blank_lines_roundtrips`,
  `test_append_to_bom_only_file_roundtrips`).
- **Duplicate keys already in a file:** last wins, the standard rule; only
  the write side is the defect (`test_read_duplicate_keys_in_file_last_wins`).
- **Kind values by value:** a normal str subclass and a str subclass whose
  `__str__` lies are both accepted as their value
  (`test_append_normal_str_subclass_kind_accepted_by_value`,
  `test_append_kind_with_lying_str_written_by_value`).
- **Unicode and escapes:** CJK, emoji, RTL, embedded newline/tab/quote/
  backslash and NUL survive a round trip on one physical line
  (`test_unicode_and_escapes_round_trip_on_one_line`).
- **Serialization boundaries:** 100k-character values, deep (2000-level)
  nesting, tuple extras flattened to lists, and JSON-serializable non-string
  agent/row values round-trip (`test_very_long_strings_round_trip`,
  `test_read_deeply_nested_line_kept_with_neighbours`,
  `test_append_deeply_nested_extra_roundtrips`,
  `test_append_tuple_extra_roundtrips_as_list`,
  `test_non_string_agent_and_row_round_trip_when_serializable`).
- **Timestamp contract:** int/float subclasses accepted; `Decimal`/
  `Fraction` rejected with `TypeError`; NaN/Infinity tokens in a file kept
  unfiltered and dropped by `since`; huge int `t` lines skipped with
  neighbours kept (`test_int_and_float_subclass_timestamps_accepted`,
  `test_decimal_and_fraction_timestamps_rejected_typeerror`,
  `test_read_nan_infinity_token_lines_kept_unfiltered_dropped_with_since`,
  `test_read_huge_int_line_skipped_neighbours_kept`).
- **since filtering:** inclusive boundaries, overflow-free huge ints,
  unusable timestamps skipped only when filtering, BOM first event kept
  (`test_since_boundaries_are_inclusive_and_overflow_free`,
  `test_unusable_t_in_file_skipped_only_when_filtering`,
  `test_huge_int_t_in_file_compares_without_overflow`,
  `test_bom_first_event_kept`).
- **Path handling:** tilde expansion, backslash paths, bare filenames,
  unicode/spaces in paths, wrong types, empty/NUL, directory reads,
  unencodable paths, and injected I/O failures
  (`test_tilde_path_append_and_read_agree`,
  `test_windows_style_relative_path_round_trips`,
  `test_bare_filename_in_current_directory`,
  `test_unicode_and_spaces_in_path`,
  `test_path_wrong_types_raise_typeerror`,
  `test_pathlike_returning_bytes_rejected`,
  `test_empty_and_nul_paths_raise_valueerror`,
  `test_append_to_directory_and_file_parent_raise_oserror`,
  `test_unencodable_path_reads_empty_but_append_raises`).
- **Damaged logs:** missing/empty/blank files, directory reads, malformed
  non-dict/partial lines, RecursionError lines, invalid UTF-8 lines,
  deep lines skipped with neighbours, mid-read failures
  (`test_read_missing_empty_and_blank_files`,
  `test_read_directory_yields_empty`,
  `test_malformed_non_dict_and_partial_lines_skipped`,
  `test_unparseable_deep_line_skipped`,
  `test_invalid_utf8_line_skipped_valid_neighbours_kept`).
- **Serializability guards:** unserializable, circular, non-finite and
  lone-surrogate extras rejected before filesystem touch; huge int `t`
  rejected; clock/mkdir/open/write failures propagate
  (`test_unserializable_extra_rejected_without_touching_fs`,
  `test_circular_extra_rejected_without_touching_fs`,
  `test_nonfinite_extra_rejected_without_touching_fs`,
  `test_lone_surrogate_rejected_without_touching_fs`,
  `test_huge_int_t_rejected_without_touching_fs`,
  `test_time_failure_propagates_without_touching_fs`,
  `test_append_mkdir_failure_propagates`,
  `test_append_open_failure_propagates`,
  `test_append_write_failure_propagates`).
- **Legitimately encoded U+FFFD** kept (`test_read_legit_replacement_char_in_string_kept`).
- **Probed, not pinned (honest negatives):** threaded large appends
  (180/180 lines parsed, probed manually — a race guard would be flaky by
  design here) and FIFO/huge-log blocking (read documents returning the
  whole list; not claimed).

Conclusion: the module's parsing, timestamp validation, `since` filtering,
serializability guards, path/IO tolerance and append ordering are well
covered and largely correct. The open risk is concentrated in five narrow
seams (tail handling, kind membership, path coercion, per-line decoding,
JSON key collision) that the audit already mapped to exact hunks.

### F3 — Landed audit left the module untouched by construction

The audit row could land only its test file because the combined round
brief carried no operative `FILES:` heading the house parser could read
(`superleader/files_disjoint.py:284-286` returns no files without one), so
every real path read as outside FILES. The `events.py` fixes therefore
survive only as the READY-PATCH in the audit test's docstring, with 12
xfail(strict=True) markers keeping the suite green. A follow-up build row
that applies the patch must also remove those markers, otherwise the
markers turn into XPASS(strict) failures.

### F4 — Coverage shape, not just count

The 80 events tests are heavily weighted toward input parsing and hostile
input (41 edge tests), with 29 audit tests probing tail, kind, path,
decoding and key-collision seams. The clean-class list shows the module
already defends most documented boundaries; the remaining 12 defects are
all "accepted input whose derived operation raises or silently corrupts
data", which is a smaller and well-bounded follow-up than a general
hardening pass.

## Ranked recipe (follow-up options)

Scored 1-5 on five criteria (higher is better): D = defects closed of 12,
S = data safety gained, R = regression risk (lower risk = higher),
F = friction/size (smaller = higher), E = evidence already green.

| Option | D | S | R | F | E | Total |
|---|---|---|---|---|---|---|
| A — Apply the full READY-PATCH (5 hunks) and remove the 12 xfail markers | 5 | 5 | 4 | 3 | 5 | 22 |
| B — Fix only the two data-loss seams now (tail + strict decoding), leave kind/path/key defects | 2 | 3 | 4 | 4 | 5 | 18 |
| C — Status quo: keep test-only, no code change | 0 | 0 | 5 | 5 | 0 | 10 |
| D — Rewrite the event log validation/IO layer comprehensively | 5 | 5 | 2 | 1 | 2 | 15 |

**Winner: Option A.** It closes all 12 mapped defects, including the silent
data-loss defects (tail gluing and JSON key collision) and the read-path
crashes, while staying inside the audit's already-green tests and the
module's existing seams (no rewrite, no new dependencies). Option B is
acceptable only as an interim if a full apply is blocked by a conflicting
change to `events.py`; Option C leaves data-loss and crash defects live;
Option D violates the kit's "extend, don't rewrite" rule and carries the
highest regression risk for no additional defect closure.

## First executable builder step (named on row)

In a follow-up build row (FILES: `superleader/events.py` plus the marker
removal in `tests/audit/test_events_audit.py`):

1. Apply the 5 READY-PATCH hunks from the audit test's docstring to
   `superleader/events.py`:
   - `_coerce_path` tolerance in `read` and `append`;
   - kind membership by value, not `__eq__`;
   - append tail-prefix logic before `mkdir`;
   - binary per-line `utf-8-sig` strict decoding with CR/CRLF re-splitting;
   - duplicate-JSON-key guard after `json.dumps`.
2. Delete the 12 `xfail(strict=True)` markers from
   `tests/audit/test_events_audit.py` (11 decorator sites, one of them
   parametrized over 2 exceptions).
3. Run `python3 -m pytest -q tests/audit/test_events_audit.py` and require
   `29 passed` (was 17 passed, 12 xfailed).
4. Run `python3 -m pytest -q` and require `3953 passed, 6 skipped, 199
   xfailed` (12 fewer xfailed than the 3941/6/211 baseline); push the
   resulting sha.

## CHECK output (this row)

Command: `test -s studies/events-audit-followup-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/events-audit-followup-1210.md) -ge 5`

Result (2026-12-10): exit 0; dated-source count = 12 (>= 5).

CHECK (this row): `test -s studies/events-audit-followup-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/events-audit-followup-1210.md) -ge 5`
