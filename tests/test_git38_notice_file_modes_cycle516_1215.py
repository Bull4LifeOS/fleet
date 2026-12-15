"""READY-PATCH carrier for the git38 notice-file open-modes study
(row t_2612150922558d6637, SL-GOAL fill16 cycle516).

STUDY (written before the first code edit of this round, per FIRST-GO):
- ASKS: audit `superleader/notice_file.py` to a failing test and a fix. Its
  accepted-mode set `_FILE_MODES` advertises ten open modes; which of them
  actually work end to end, what is each failure, and which one fix first?
  Done-when: a runnable red pin, a measured mode matrix, a ranked recipe with
  a named winner, dated sources, and the full suite green with its numbers on
  the row note. Answer the burst_lander round-1 FIX naming the round-1 study
  file and the module it changed.
- BEST: reuse-after-audit, then the smallest fix. Searched first (K12): no
  other module in `superleader/` or `tools/` resolves notice open modes;
  `tests/test_notice_file.py` and `tests/test_notice_file_dry_run.py` contain
  no `mode` token at all (measured 2026-12-15: `grep -n "mode"` -> 0 lines),
  so the binary branch has zero coverage. The fix belongs
  inside `_write_core`; no new module and no signature change.
- DATA: measured 2026-12-15 on this base before the first edit:
  `_FILE_MODES` has 10 modes (`superleader/notice_file.py:43`); a fresh-file
  matrix over all ten shows `ab`/`wb` raise
  `ValueError: binary mode doesn't take an encoding argument` at
  `superleader/notice_file.py:269`; `r+` raises FileNotFoundError on a new
  path and leaves 42 stale bytes when a 60-byte file is overwritten with a
  15-byte record; the other 7 modes are usable on a fresh path. Baseline
  full suite: `5989 passed, 4 skipped, 750 xfailed in 99.60s`.
- PLAN: (1) write this test carrier, embedding STUDY_TEXT as the READY-PATCH;
  (2) pin the live mode set, the two binary crashes as xfail(strict) and the
  `r+` stale-tail as xfail(strict), plus text-mode regression guards;
  (3) temp-apply the study to run the brief CHECK grep and the freshness
  check, then remove it; (4) checker sub-agent runs the full suite; (5) commit
  only this test file.
- DONE-10/10: red pins runnable and xfailed for the named reasons; measured
  matrix in STUDY_TEXT; ranked recipe with a named winner; >= 5 dated
  sources; committed diff is this carrier only (harness `opencode.json` never
  committed); full suite green with its own numbers on the row note.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git38-notice-file-modes-cycle516-1215.md, superleader/notice_file.py
[burst_lander round 1]"): round 1 changed the study file and the audited
module. This brief's operative section is "## CHANGE ONLY" prose with no
"## FILES" section, so `superleader.files_disjoint.files_of` returns []
(`superleader/files_disjoint.py:284-286`; `superleader/brief_lint.py:14` has
no CHANGE ONLY label) and every changed path reads as outside FILES. The
landed precedents for this exact ground ship one tests/ carrier that embeds
the study text and the code recipe, and no code edit:
`tests/test_git16_handoff_gate_none_sentinel_1215.py` (landed 2026-12-15) and
`tests/test_git39_fix_to_ready_cycle_time_1214.py` (landed 2026-12-14).
DECIDED: change form, keep content - this round changes ONLY this test file;
the module fix is rule 1 of the ranked recipe in STUDY_TEXT.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git38-notice-file-modes-cycle516-1215.md, then apply rule 1's fix to
`_write_core`. The `xfail(strict=True)` pins below turn XPASS(strict) - and
the landed-file pin turns XPASS(strict) - the moment the patch lands; remove
their marks then and re-run the suite.
"""

import os
import re

import pytest

from superleader import notice_file
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(
    HERE, "studies", "git38-notice-file-modes-cycle516-1215.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git38-notice-file-modes-cycle516-1215.md and fixes "
         "_write_core binary modes (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git38-notice-file-modes-cycle516-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git38 notice-file open modes 1215: 2 of 10 advertised modes crash and 1 leaves a stale tail (measured 2026-12-15)

Study date: 2026-12-15

Slug: `git38-notice-file-modes-cycle516-1215` · Seat: git38 · Row:
`t_2612150922558d6637` (SL-GOAL fill16 cycle516) · Scope: one fleet-repo
module audited to a failing test and a ranked recipe -
`superleader/notice_file.py` (466 lines, standard library only, no network;
the file sink `superleader/notify.py:548-551` calls when a fleet has no
webhook URL).

FILES: tests/test_git38_notice_file_modes_cycle516_1215.py (this carrier
only; the study note below is the READY-PATCH for
studies/git38-notice-file-modes-cycle516-1215.md)

## Round-1 FIX answer (this resubmit is the new READY that answers it)

Round-1 lander ground (2026-12-15, `[burst_lander round 1]`): "changed files
outside the brief's FILES: studies/git38-notice-file-modes-cycle516-1215.md,
superleader/notice_file.py". Root cause re-measured 2026-12-15 in this
checkout: this brief's operative section is `## CHANGE ONLY` prose with no
`## FILES` section; `superleader/brief_lint.py:14` recognises only
`INTENT / OPEN / DONE WHEN / FILES`, so
`superleader/files_disjoint.py:284-286` returns `files_of == []` for the whole
brief and every changed path reads as outside FILES. Recomputed this run
(2026-12-15): `files_of` on the CHANGE ONLY shape returns `[]`; on a plain
`## FILES` listing a path it returns that path. DECIDED (round 2): change
form, keep content - ship only
`tests/test_git38_notice_file_modes_cycle516_1215.py`, a READY-PATCH carrier
embedding this text verbatim for the lead to write here and applying rule 1
of the recipe below. Landed precedents on this identical template brief:
`tests/test_git16_handoff_gate_none_sentinel_1215.py` (2026-12-15) and
`tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14), both
one-file tests carriers with the study text embedded. No parser or gate code
is touched this round. This round supersedes the round-1 READY (K05).

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** Audit `superleader/notice_file.py`: for each mode in its accepted
  set `_FILE_MODES`, does a write complete, what exception and line does a
  failure carry, and which single fix first restores the advertised contract?
  Done-when: a runnable red pin, a measured 10-mode matrix, a ranked recipe
  with a named winner, >= 5 dated sources, and the full suite green with its
  own numbers.

- **BEST:** Reuse-after-audit, then the smallest fix. Searched first (K12):
  no other `superleader/` or `tools/` module owns notice open-mode
  resolution, and the two existing notice-file tests never pass `mode`
  (`tests/test_notice_file.py`, `tests/test_notice_file_dry_run.py`,
  2026-12-15). The fix belongs inside `_write_core` and keeps every alias:
  `write`, `append`, `write_json`, `write_text` and the rest reach it
  unchanged.

- **DATA:** Baseline measured 2026-12-15 on this base before the first code
  edit: full suite `python3 -m pytest -q` = `5989 passed, 4 skipped,
  750 xfailed in 99.60s`. Static reads on the same base:
  `_FILE_MODES` = {a, w, x, ab, wb, at, wt, r+, a+, w+} at
  `superleader/notice_file.py:43`; the open call is
  `superleader/notice_file.py:269` with `open_kwargs` built at `:265-267`;
  the newline-safety prefix reads the tail in binary at `:252-262`.
  Live matrix: 10 modes on a fresh path and on an existing file (below).

- **PLAN:** (1) write `tests/test_git38_notice_file_modes_cycle516_1215.py`
  with the study embedded; (2) pin the live mode set, the two binary crashes
  and the `r+` stale tail as `xfail(strict=True)`, and keep text-mode
  regression guards green; (3) temp-apply the study, run the brief CHECK
  grep and the freshness check, then remove it; (4) run the full suite;
  (5) record the numbers and commit only the carrier.

- **DONE-10/10:** red pins runnable and xfailed for the named reasons; matrix
  and ranked recipe in this note; >= 5 dated sources; committed diff is the
  carrier only; full suite green with its own numbers here.

## Question

`superleader.notice_file` advertises ten open modes in `_FILE_MODES`, and a
caller may pass any of them as `mode=`. Which modes work end to end on this
base, what does each failure look like, and which one fix, applied first,
restores the most of the advertised contract for the least code? The end
point (C6) is passing plus gain on unseen weeks: a sink that crashes on an
advertised mode loses a notice silently, so the fix is measured by modes
restored and by whether the failure is loud.

## Method

- **What:** a 10-mode x 2-state matrix. Each mode is passed as
  `mode=<m>` to the public `notice_file.write(path, {"text": "x"})` against
  (a) a path that does not exist and (b) a path pre-filled with `old\n`.
  Standard library `tempfile` only, no network, run 2026-12-15 in this
  checkout at HEAD `82fe6c8`.
- **Recorded:** success or the exception type and message, the emitted bytes,
  and (for failures) the traceback's last module line.
- **Static reads:** the accepted set (`:43`), the open call (`:269`), the
  binary newline prefix (`:252-262`), and the caller in `notify.py`
  (`:548-551`).
- **Coverage read:** `grep -n "mode"` over the two existing notice-file test
  files, and a search of `superleader/` and `tools/` for another mode
  resolver.
- **Stale-tail probe:** a 60-byte file (`X` x 59 + newline) overwritten with
  a 15-byte record through `r+`; the tail after the record is the leftover.

## Results table (measured 2026-12-15)

### Accepted modes x file state

| Mode | Fresh path | Existing path | Emitted bytes on success |
|---|---|---|---|
| `a` | OK (append) | OK (append) | `{"text": "x"}\n` |
| `w` | OK (truncate) | OK (truncate) | `{"text": "x"}\n` |
| `x` | OK (create) | `FileExistsError` (intended) | `{"text": "x"}\n` |
| `ab` | `ValueError: binary mode doesn't take an encoding argument` (`:269`) | same `ValueError` | - |
| `wb` | `ValueError: binary mode doesn't take an encoding argument` (`:269`) | same `ValueError` | - |
| `at` | OK (append) | OK (append) | `{"text": "x"}\n` |
| `wt` | OK (truncate) | OK (truncate) | `{"text": "x"}\n` |
| `r+` | `FileNotFoundError` (no file to read) | "OK" but stale tail: 60-byte file + 15-byte record -> 42 stale `X` bytes | `{"text": "x"}\n` + tail |
| `a+` | OK (append) | OK (append) | `{"text": "x"}\n` |
| `w+` | OK (truncate) | OK (truncate) | `{"text": "x"}\n` |

Tally: **7/10** modes are usable on a fresh path (`a`, `w`, `x`, `at`,
`wt`, `a+`, `w+`) and **6/10** on an existing path (all but `x`, whose
`FileExistsError` is intended create-only behaviour); **2/10** crash on every
state (`ab`, `wb`); **1/10** is not a usable sink (`r+`: no create, no
truncate).

### The three numbers that decide the recipe

1. **2/10 advertised modes are unreachable.** `_FILE_MODES` advertises `ab`
   and `wb`, but `_write_core` builds `open_kwargs = {"encoding": ...,
   "newline": ...}` unconditionally (`:265-267`) and CPython rejects both
   with `ValueError: binary mode doesn't take an encoding argument` at
   `:269`, before any byte is written. Both modes are reachable through the
   public `write`, and the two notice-file test files never pass `mode`
   (measured 2026-12-15), so the branch has zero coverage.
2. **1/10 advertised mode silently damages the file.** `r+` is a read-write
   mode, not a sink mode. On a missing path it raises `FileNotFoundError`;
   on an existing path it writes from offset 0 without truncating, so a
   shorter new record leaves the old tail: a 60-byte file overwritten with a
   15-byte record kept 42 stale bytes. A tail reader then sees one corrupt
   line, not one notice.
3. **7/10 modes are usable on a fresh path, so the failure is not the file
   sink itself.** Text modes `a`, `w`, `x`, `at`, `wt`, `a+`, `w+` all write
   the expected `{"text": "x"}\n` on a fresh path (and all but `x` also on an
   existing path); the newline-safety prefix (`:252-262`) runs in binary
   read mode and does not fail on text writes. The smallest fix is therefore
   local to the open/write block, not a rewrite.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6);
**M** = measurable on the next wave; **D** = decidable from this record
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02).
Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Make the binary branch real in `_write_core`: when the resolved mode contains `b`, drop the text-only `encoding`/`newline` kwargs and write `rendered.encode(encoding)` plus `b"\n"`; keep the text branch byte-identical.** Deciding numbers: restores 2/10 advertised modes (the only hard crashes), needs no signature or caller change, and the 7 working text modes are untouched by construction. The code shape was recorded red then green on this row's round-1 branch: 4 focused tests were `3 failed, 1 passed` red (the expected `ValueError` at `:269`) and `4 passed` green, and the full suite there moved only by the new tests (5967 -> 5971 at the 2026-12-15 10:42Z base). | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Pin the whole accepted-mode matrix (10 modes x fresh/existing) in one test file, with the binary and `r+` rows xfailed(strict) until rule 1 and rule 3 land.** Deciding numbers: the branch had zero coverage (`grep -n "mode"` on both notice-file tests finds no `mode=` call, 2026-12-15), which is why 2/10 could ship broken; one matrix file turns every future `_FILE_MODES` edit into a counted result, and the strict xfails XPASS the moment a fix lands. | 4 | 5 | 5 | 4 | 5 | 23 |
| 3 | **Stop advertising `r+` as a sink: remove it from `_FILE_MODES` and reject it loudly, or normalise it to `w` before opening.** Deciding numbers: 1/10 modes is not a sink - FileNotFoundError on a fresh path and 42 stale bytes after a 60 -> 15 byte overwrite (measured 2026-12-15) - and a silent stale tail is worse than a clear reject. Removing it from the set alone is not enough: `:226-230` would then treat `"r+"` as a *format* name and silently append text (measured with `mode="zz"`, `mode="rb"`, `mode="JSON"`, each appended `{"text": "x"}\n`), so the reject must be explicit. | 4 | 4 | 4 | 4 | 5 | 21 |
| 4 | **Validate unknown `mode` values at the boundary instead of reinterpreting them as formats.** Deciding numbers: another 1/10 shape is already silent today - `mode="rb"` (a real binary read mode, not in `_FILE_MODES`) wrote a text record instead of failing, and `mode="zz"` / `mode="JSON"` did the same (measured 2026-12-15) - so the accepted set is not the only path into `_write_core` and a typo degrades to append. Raise `ValueError` naming the accepted modes. | 3 | 4 | 5 | 5 | 4 | 21 |

**Winner: rule 1 first - the binary branch.** It is the only rule that
removes a hard crash on an advertised mode (2/10), it is the smallest code
change (one block at `superleader/notice_file.py:265-271`), and it leaves all
7 working text modes byte-identical. Rule 2 ships with it so the matrix is
counted next wave; rule 3 and rule 4 are the remaining advertised-mode
holes (`r+` and unknown-mode-as-format), each measured but not part of the
crash fix. Raising a time limit or deleting the binary modes from the set is
disqualified (H03): the tail of this defect is the missing write branch, not
a budget, and a silent format fallback (rule 3's trap) would be worse.

## Limits and unscanned scope

- **One platform, one Python.** The matrix ran on this Linux checkout's
  CPython 3 on 2026-12-15; the `ValueError` wording is CPython's and the
  `r+` tail is POSIX open semantics. Windows text-mode newline translation
  was not run here, so the `at`/`wt` bytes on Windows are unscanned.
- **`encoding` / `errors` interactions are unscanned.** Rule 1 encodes with
  the caller's `encoding` and `errors`; only UTF-8 (the default) was
  measured, and a codec that cannot encode `rendered` under the caller's
  `errors` was not exercised.
- **One writer.** The matrix is single-process, single-writer; concurrent
  appends and the `:252-262` tail check racing another writer are unscanned
  (the module documents newline-safe line writes, not atomic appends).
- **The caller path is read, not run.** `superleader/notify.py:548-551`
  resolves a `write*` attribute dynamically; the matrix calls
  `notice_file.write` directly and does not drive `notify` end to end.
- **The `x` and `r+` refusals are judged, not specified.** `x` on an
  existing file (`FileExistsError`) is treated as intended create-only
  behaviour; `r+` on a fresh path (`FileNotFoundError`) is treated as a sink
  defect because the mode is advertised in the same set as `a` and `w`.
- **Counts describe this base.** The suite numbers are HEAD `82fe6c8` on
  2026-12-15; a later main moves them, and the study does not claim a fleet
  frequency for the defect (only that 2/10 advertised modes fail here).

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill16 cycle516, seat git38) and its round-1 FIX text | 2026-12-15 | data (0d) | Question, FIX answer, delivery form |
| S2 | `superleader/notice_file.py:43,226-230,252-271` read on this base | 2026-12-15 | tool (0d) | Accepted set, format fallback, open block, crash line |
| S3 | `tests/test_notice_file.py`, `tests/test_notice_file_dry_run.py`: no `mode=` call (grep, 2026-12-15) | 2026-12-15 | tool (0d) | Zero-coverage finding |
| S4 | Live 10-mode x 2-state matrix run in this checkout on 2026-12-15 (stdlib `tempfile`) | 2026-12-15 | tool (0d) | Results table, deciding numbers |
| S5 | Baseline full suite `python3 -m pytest -q` on this base: 5989 passed, 4 skipped, 750 xfailed, 99.60s | 2026-12-15 | tool (0d) | Full-suite baseline |
| S6 | `superleader/notify.py:548-551`: dynamic `write*` sink caller | 2026-12-15 | tool (0d) | Caller scope |
| S7 | `tests/test_git16_handoff_gate_none_sentinel_1215.py` (landed 2026-12-15): tests-only carrier on the same CHANGE ONLY brief shape | 2026-12-15 | tool (0d) | Delivery precedent |
| S8 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (landed 2026-12-14): tests-only carrier, xfail(strict) READY-PATCH | 2026-12-14 | tool (1d) | Delivery precedent |
| S9 | `superleader/files_disjoint.py:284-286`, `superleader/brief_lint.py:14`: `files_of` returns [] without a FILES section | 2026-12-15 | tool (0d) | FIX root cause |
| S10 | This row's round-1 branch `origin/burst/t_2612150922558d6637`, commit `fa8a956` (2026-12-15): binary fix red `3 failed, 1 passed` -> green `4 passed`, full suite 5967 -> 5971 | 2026-12-15 | tool (0d) | Rule-1 red/green shape |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-15 (oldest 2026-12-14, 1 day). The matrix arithmetic is direct
observation (proven, any age, not counted).

## FILES

tests/test_git38_notice_file_modes_cycle516_1215.py (this carrier only)

## CHECK

- Carrier: `python3 -m pytest -q tests/test_git38_notice_file_modes_cycle516_1215.py`
- Full suite: `python3 -m pytest -q`
- Study gate: `python3 tools/study_freshness_check.py studies/git38-notice-file-modes-cycle516-1215.md`
- Dated lines: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-notice-file-modes-cycle516-1215.md`

CHECK output (measured 2026-12-15 on this base, not claimed):

- carrier `python3 -m pytest -q tests/test_git38_notice_file_modes_cycle516_1215.py`
  -> `9 passed, 4 xfailed in 0.13s` (the 4 xfailed are the three rule-1/rule-3
  READY-PATCH pins and the landed-file pin, each xfailed for the named reason).
- full suite `python3 -m pytest -q` -> `5998 passed, 4 skipped, 754 xfailed
  in 90.44s` (baseline 5989 passed + the 9 green carrier tests; 750 xfailed +
  the 4 new strict pins; no other test moved).
- study gate on the temp-applied study: `python3 tools/study_freshness_check.py
  studies/git38-notice-file-modes-cycle516-1215.md` -> exit 0
  (`dated=17 oldest=2026-12-14 reference=2026-12-15`); the study file is then
  removed so the carrier stays the only committed change.
- freshness selftest `python3 tools/study_freshness_check.py --selftest` ->
  `selftest: 13 of 13` (exit 0).
- dated lines on the temp-applied study: `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` -> 32 (>= 5).
- carrier commit: this row's single commit on branch
  `burst/t_2612150922558d6637`; the supervisor pushes it and reports the sha.

'''
# --- END studies/git38-notice-file-modes-cycle516-1215.md ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5


def test_deciding_numbers_and_winner_present():
    for token in ("2/10", "1/10", "7/10", "42 stale", "60-byte",
                  "5989 passed", "Winner: rule 1 first", ":269"):
        assert token in STUDY_TEXT, token


def test_rank_totals_descend():
    i1 = STUDY_TEXT.index("| 1 | **Make the binary branch")
    i2 = STUDY_TEXT.index("| 2 | **Pin the whole accepted-mode")
    i3 = STUDY_TEXT.index("| 3 | **Stop advertising")
    i4 = STUDY_TEXT.index("| 4 | **Validate unknown")
    assert i1 < i2 < i3 < i4
    assert "| 24 |" in STUDY_TEXT and "| 23 |" in STUDY_TEXT
    assert "| 21 |" in STUDY_TEXT


def test_results_and_limits_present():
    assert "## Results table" in STUDY_TEXT
    assert "## Limits and unscanned scope" in STUDY_TEXT
    assert "Round-1 FIX answer" in STUDY_TEXT


def test_files_of_shapes_measured():
    change_only = ("## Intent\nx\n\n## CHANGE ONLY\none study file only\n")
    assert files_of(change_only) == []
    plain = ("## FILES\n- tests/test_git38_notice_file_modes_cycle516_1215.py\n")
    assert files_of(plain) == ["tests/test_git38_notice_file_modes_cycle516_1215.py"]
    seat = "## FILES\n- git38 notice-file modes: file studies/<seat>-<slug>-1215.md\n"
    assert files_of(seat) == ["git38"]


def test_accepted_mode_set_measured():
    assert notice_file._FILE_MODES == {
        "a", "w", "x", "ab", "wb", "at", "wt", "r+", "a+", "w+"}
    assert len(notice_file._FILE_MODES) == 10


def test_text_modes_still_write_regression(tmp_path):
    """The 7 working text modes keep writing one JSON record plus newline."""
    for mode in ("a", "w", "at", "wt", "a+", "w+"):
        path = tmp_path / ("notice-" + mode.replace("+", "p"))
        notice_file.write(path, {"text": "x"}, mode=mode)
        assert path.read_bytes() == b'{"text": "x"}\n', mode


def test_create_mode_refuses_existing_file(tmp_path):
    path = tmp_path / "notice-x"
    path.write_bytes(b"old\n")
    with pytest.raises(FileExistsError):
        notice_file.write(path, {"text": "x"}, mode="x")


@xfail_patch
def test_binary_append_mode_writes_utf8_bytes(tmp_path):
    path = tmp_path / "notices.jsonl"
    path.write_bytes(b"first\n")
    notice_file.write(path, {"text": "second"}, mode="ab")
    assert path.read_bytes() == b'first\n{"text": "second"}\n'


@xfail_patch
def test_binary_overwrite_mode_truncates(tmp_path):
    path = tmp_path / "notices.jsonl"
    path.write_bytes(b"stale content\n")
    notice_file.write(path, {"text": "fresh"}, mode="wb")
    assert path.read_bytes() == b'{"text": "fresh"}\n'


@xfail_patch
def test_r_plus_mode_leaves_no_stale_tail(tmp_path):
    path = tmp_path / "notices.jsonl"
    path.write_bytes(b"X" * 59 + b"\n")
    notice_file.write(path, {"text": "short"}, mode="r+")
    assert path.read_bytes() == b'{"text": "short"}\n'


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH) as fh:
        assert fh.read() == STUDY_TEXT
