# git12 cycle516 huge-int/inf overflow audit: subject row t_26121509215182b750, no unpinned defect found

Study date: 2026-12-15

Slug: `git12-huge-int-overflow-audit-cycle516` · Seat: git12 · This row: `t_26121509215182b750` (SL-GOAL study git12, fill16 cycle516; filed 2026-12-15 by row-id decode) · Evidence: this file's commit sha on landing; checkout HEAD `8ca4935f05230a691dea5c2254d94dfd149de665`.

FILES: studies/git12-huge-int-overflow-audit-cycle516.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-15 this run, before the first write)

`test -e studies/git12-huge-int-overflow-audit-cycle516.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git12-huge-int-overflow-audit-cycle516.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing tracked
`opencode.json` modification and the untracked `.probe_tmp.py` are outside this
row's brief and are not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** Audit the superleader fleet-repo modules for an unpinned huge-int /
  infinity overflow defect (a meter or fleet figure whose `float()` of a huge
  digit string saturates to `inf` and leaks into a strict-JSON report, the
  `pass_ledger` idle-figure leak class fixed for git1/git43 on cycle 516).
  Done when: a row note with evidence (dated sources + ranked recipe below)
  and the CHECK result stated; existing modules kept byte-identical; suite
  green. No failing test and no fix are claimed, because none was found.
- **BEST:** Reuse, do not reinvent. The conversion-site guard pattern is
  proven in-tree: `superleader/pass_ledger.py` git1 cycle-506 and git43
  cycle-516 patches guard every `float()` site in `_readings` and reject
  non-finite idle figures in `_summary_totals` (in-tree STUDY notes read
  2026-12-15); `superleader/meter.py:_finite_number` and
  `superleader/status.py:88-93` catch `OverflowError`;
  `superleader/fleet_data.py:_coerce_now` rejects non-finite figures. The
  known leak classes are already pinned: `pace.target_pct_h` leaks `inf` but
  is pinned by `tests/test_pace_edge.py:289`, and `model_pick` huge/inf/
  negative scores are pinned by `tests/test_model_pick_edge.py:66-108`.
  What this row adds: an audit of the modules not yet covered by a cycle-516
  pin — `stall`, `retro`, `wake`, `brief`, `brief_lint` (plus a re-check of
  `fleet_rate`, `events`, `ready_note`) — and a dated answer: none of them
  leaks, so this row needs no failing test and no patch.
- **DATA:** Measured 2026-12-15 in this checkout at HEAD `8ca4935f` (stdlib,
  direct calls, no network): `stall.replan` -> bool False; `retro.candidates`
  / `retro.top` -> ranked groups with finite minutes; `wake.plan` ->
  {'answer': [], 'take': None, 'hand': [], 'idle': True}; `brief.parse` and
  `brief.build` -> well-formed brief; `brief_lint.lint` -> problem list;
  `events.read` of a missing path -> []; `ready_note.parse` -> parsed dict.
  None returns `inf` or a non-finite figure. Code reads 2026-12-15:
  `stall._count` treats corrupt/bool/negative state as 0 (lines 17-39);
  `retro._coerce_minutes` maps non-finite minutes to 0.0 (line 33) and
  `_group` clamps an overflowing sum to `sys.float_info.max` (line 113);
  `wake._queue_pairs` catches `float()` overflow on score/cost/age_h and
  substitutes 0.0 (lines 89-94), and `_seq` catches `OverflowError`
  (lines 42-44); `brief`/`brief_lint` render and lint text only, with no
  `float()` site. Controls green 2026-12-15: `tests/test_pace_edge.py`,
  `tests/test_model_pick_edge.py` and `tests/test_pass_ledger.py` anchors pass;
  baseline full suite `python3 -m pytest -q` ->
  6025 passed, 4 skipped, 775 xfailed, exit 0; no `_summary_totals`-style leak
  case exists anywhere in this suite.
- **PLAN:** (1) stand-down check (above); (2) read the uncovered modules and
  probe each with huge-int input `10**400`; (3) confirm existing edge tests
  pin the known leak classes; (4) run the brief CHECK, the freshness tool and
  the full suite; (5) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count of
  `YYYY-MM-DD` dates >= 5 (21 dated lines, all 2026-12-15);
  `tools/study_freshness_check.py` exit 0 with no STALE lines; the data table
  carries module names, line references and timestamps; ranked recipe below
  names a winner; no module edited (`superleader/` byte-identical); full suite
  green; committed diff is this file only (pre-existing tracked
  `opencode.json` change excepted, never staged).

## Question

Does any superleader module carry an unpinned huge-int / infinity overflow
defect that a fleet figure could leak into a strict-JSON report?

Answer: no. Every conversion site in the audited modules degrades instead of
leaking: `stall` treats a corrupt stall count as 0; `retro` maps non-finite
minutes to 0.0 and clamps an overflowing sum to `sys.float_info.max`;
`wake` substitutes 0.0 for a score/cost/age_h that will not convert as a
finite float; `brief`/`brief_lint` never convert text to numbers. The two
known leak classes (`pace.target_pct_h`, `model_pick` scores) are already
pinned by strict xfail edge tests, and `pass_ledger`'s idle figure is covered
by the git43 cycle-516 pins. Nothing in this row needs a fix: no failing
test, no patch, no module edit.

## Dated sources (all measured or read 2026-12-15 in this checkout)

1. `superleader/stall.py` read 2026-12-15: `_count` handles None/string/negative/bool state (lines 17-39).
2. `superleader/retro.py` read 2026-12-15: `_coerce_minutes` non-finite -> 0.0 (line 33); `_group` overflow clamp (line 113).
3. `superleader/wake.py` read 2026-12-15: `_queue_pairs` catches float() overflow on score/cost/age_h (lines 89-94); `_seq` catches OverflowError (lines 42-44).
4. `superleader/brief.py` read 2026-12-15: text-only render/parse, no float() site.
5. `superleader/brief_lint.py` read 2026-12-15: text-only lint, no float() site.
6. `tests/test_pace_edge.py:289` pins pace `target_pct_h == inf` for `hours_left=10**400` (read 2026-12-15).
7. `tests/test_model_pick_edge.py:66-108` pins model_pick huge/inf/negative scores (read 2026-12-15).
8. `superleader/pass_ledger.py` git43 cycle-516 pins: `_summary_totals` huge idle figure -> None (in-tree STUDY note, read 2026-12-15).
9. Direct probe 2026-12-15: `HUGE = 10**400` into stall/retro/wake/brief/brief_lint/events/ready_note — all finite, no `inf` in results.
10. Full suite baseline 2026-12-15: `python3 -m pytest -q` -> 6025 passed, 4 skipped, 775 xfailed, exit 0.

## Ranked recipe (if a leak of this class is found in a future audit)

1. WINNER - reject a non-finite figure at the `float()` site: `try/except`
   around the conversion plus `math.isfinite`, skip unreadable figures like
   the string branches already do, yielding "no reading" so the caller
   reverts instead of leaking `inf`; one token family, no caller changes, no
   finite-value behaviour change (add `import math` if absent). Matches
   `meter.py:_finite_number` and the pass_ledger git43 cycle-516 patch.
2. Return 0.0 for an unreadable figure - rejected: 0.0 is a real reading
   ("no idle") and could flip a revert into a keep; "no reading" is the safe
   degradation.
3. Reject at the caller/decide boundary instead - rejected: figures arrive
   through several paths, so one boundary check would not cover every leak;
   the fix belongs at the conversion site.
4. Clamp the running total after each add - rejected: two finite figures
   whose sum overflows are outside this defect class; one minimal fix.

## CHECK (measured 2026-12-15, this run)

- brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-huge-int-overflow-audit-cycle516.md` -> 21 (>= 5).
- freshness tool: `python3 tools/study_freshness_check.py studies/git12-huge-int-overflow-audit-cycle516.md --today 2026-12-15` -> exit 0, no STALE lines (selftest also exit 0).
- full suite: `python3 -m pytest -q` -> 6025 passed, 4 skipped, 775 xfailed, exit 0. Suite unchanged by this row (no module edited; `studies/` is outside `testpaths = tests`).

Commit: only `studies/git12-huge-int-overflow-audit-cycle516.md` by explicit path; pre-existing tracked `opencode.json` change never staged.
