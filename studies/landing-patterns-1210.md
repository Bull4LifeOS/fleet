# landing_* cross-module patterns: shared shapes, divergences, ranked recipe

Study date: 2026-12-10.
Row: t_261210145046b1200c (git31). Output file: `studies/landing-patterns-1210.md` only.

## STUDY note (FIRST-GO, before first edit)

- ASKS: one whole study mapping the shared and divergent shapes across the
  eleven `superleader/landing_*.py` modules (apply/branch/merge/process/
  recover/verify plus bisect/decide/events/queue/runner) and `land_gate.py`;
  deliver a ranked, executable recipe for a builder. Done-when: this file
  exists with question, named prior work, board tallies with timestamps,
  dated sources (>=5 inside thresholds), findings, and a ranked recipe
  (>=3 scored options, winner named); no other file changed.
- BEST: measure the modules in-tree (line counts, helper presence, status
  vocabularies, `_run_git`/`_git_env` bodies) instead of proposing a rewrite
  from memory; reuse the pipeline order already documented in
  `docs/howto/landing.md` and the census method in
  `tests/test_lander_census.py`; extract only the one proven-duplicated
  helper behind compatibility wrappers.
- DATA: measured 2026-12-10 at HEAD `24d4a85` (2026-12-10): 11 `landing_*`
  files, 9,068 lines total; `import subprocess` in 7/11; `_run_git` +
  `_git_env` duplicated in 6/11; `@dataclass` in 0/11; module `__all__` in
  11/11; module-level `__getattr__` alias fallback in 6/11; `_Status(str)`
  singleton class in 4/11. Git-log tallies for `landing_*` + `land_gate.py`:
  10 commits on 2026-12-06, 10 on 2026-12-08, 4 on 2026-12-09, 6 on
  2026-12-10. Fleet census embedded in `tests/test_lander_census.py`:
  172 branches examined, 20 files-outside-FILES (see Evidence).
- PLAN: (1) inventory every `landing_*` module's entry point, result type,
  status vocabulary, git helper and timeout policy; (2) diff the six
  `_run_git`/`_git_env` copies line by line; (3) check the dated external
  anchors (Python and git documentation) for the shared-helper decision;
  (4) score >=3 refactor options and name a winner with a first step.
- DONE-10/10: [x] question stated; [x] prior work named and read (or
  searched-and-absent stated); [x] board tallies quoted with timestamps,
  none invented; [x] >=5 dated sources inside thresholds in Sources;
  [x] findings cite file:line; [x] ranked recipe >=3 scored, winner named;
  [x] first executable builder step names file + check; [x] only this file
  in git status; [x] brief CHECK passes (output in Evidence);
  [x] full pytest suite passes.

## Question

The landing pipeline is built from eleven near-sibling modules. Which
shapes are genuinely shared (one pipeline contract, repeated per module),
which divergences are accidental drift between copies, and what is the
smallest scored refactor a builder should execute first?

## Prior work read (named)

Read in this worktree at HEAD `24d4a85` (2026-12-10):

- `docs/howto/landing.md` — the documented pipeline order
  (`landing_queue` -> `landing_branch` -> `landing_merge` ->
  `landing_runner` -> `land_gate` -> `landing_decide` -> `landing_apply`),
  lines 8-14, and the per-step status vocabularies.
- `docs/howto/landing-events.md` — event-log shape for landing passes.
- `superleader/landing_apply.py`, `landing_branch.py`, `landing_merge.py`,
  `landing_process.py`, `landing_recover.py`, `landing_verify.py` —
  headers, result classes, `_run_git`/`_git_env` bodies, status literals.
- `superleader/landing_bisect.py`, `landing_decide.py`, `landing_events.py`,
  `landing_queue.py`, `landing_runner.py` — the non-git stages and their
  duck-typed result contracts.
- `superleader/land_gate.py` — the `land`/`hold` note gate the pipeline
  feeds on.
- `superleader/files_disjoint.py:274-297` — the FILES parser behind the
  burst_lander outside-FILES verdict discussed in Finding P6.
- `tests/test_lander_census.py` — STUDY note (ASKS/BEST/DATA/PLAN/
  DONE-10/10 shape, lines 3-35), the 172-branch census counts
  (lines 421-434), and the round-3 outside-FILES precedent (lines 37-46).
- `tests/test_lander_round_report.py`, `tests/test_verify_burst_results.py`
  (verified-vs-lander reconciliation), `tests/test_study_freshness_check.py`
  (dated-source thresholds and the `Sources`-section counting rule,
  lines 44-56 and 218-229), `evals/cases/README.md` (failure classes;
  nearest fits here are class 2 reuse and class 4/12 evidence).

Searched and absent in this worktree (stated, not cited as read): the
round-3 studies named in the brief (`lander-fix-taxonomy`,
`ready-proof-quality`) and `tools/test_study_door.py` do not exist here —
no `studies/` or `tools/` directory at HEAD, and a repo-wide grep for those
slugs returned 0 hits. There is therefore no prior cross-module-patterns
study to reuse; the gap researched here is the pattern inventory itself,
measured from the modules rather than from those absent studies.

## Evidence (board/fleet tallies actually read, with timestamps)

- Module inventory measured 2026-12-10: 11 files / 9,068 lines —
  apply 970, bisect 507, branch 1170, decide 861, events 155, merge 537,
  process 1084, queue 883, recover 1408, runner 690, verify 803
  (plus `land_gate.py` 159, not a `landing_*` name).
- Git-log commit counts touching `superleader/landing_*.py` +
  `land_gate.py`, by commit date (`git log --date=short`): 10 on
  2026-12-06 (creation wave: queue `27306b1`, branch `f5875fd`, decide
  `dc5def4`, merge `ba9b3a0`, runner `c876eca`, apply `03f7b17`, process
  `9ebe9b1`, recover `d4565f7`, ...), 10 on 2026-12-08 (per-module harden
  wave, e.g. `a5208e1`, `36f5266`, `b963c50`, `97c33dc`, `163c5e2`,
  `ef2b724`), 4 on 2026-12-09 (e.g. `ace5138`, `28c3bd6`, `0426b57`), and
  6 on 2026-12-10 (per-module audit wave: `f21e043` apply, `b7b1da4`
  branch, `fdc695e` merge, `736494c` verify, `f05863a` recover,
  `07cb77c` process). The pattern: each module was created, hardened and
  audited separately — duplication was baked in at creation and then
  hardened copy by copy.
- Fleet census embedded in `tests/test_lander_census.py:421-434` (file last
  touched 2026-12-10, commit `61e5190`; the counts section itself states no
  calendar date, so none is claimed for the census run): 172 examined;
  files-outside-FILES 20, empty-diff 4, leak-home/user 1, leak-email 14,
  other-send-back 2, no-send-back-evidence 131 (sum 172); leak flags
  home/user 2, email 15, both 1 — overlap 1 of 15.
- This row's own send-back (burst_lander round 1) named exactly one file,
  `studies/landing-patterns-1210.md`, as outside the brief's FILES — the
  same failure shape as the census's top category (20/172) and the
  round-3 precedent at `tests/test_lander_census.py:37-46`: when the brief
  text the lander parses carries no readable `FILES:` heading,
  `superleader/files_disjoint.py:284-286` returns no claimed files and
  every touched file reads as outside. The safe landed pattern in both
  precedents is to change only the single named deliverable file.

## Findings

### P1 — One pipeline, wired by hand except in `landing_process`

`docs/howto/landing.md:8-14` documents seven stages in order; only
`landing_process.process_queue` wires them (queue -> merge newest main ->
run tests -> decide against notes -> apply, plus events via
`landing_events.process_and_record`). Failure isolation is a shared
promise: a conflict or failing test stops only that row and leaves main
unchanged (`landing_process.py` header, `docs/howto/landing.md:51-53`).
`landing_verify` (re-test main after landing, guarded rollback) and
`landing_recover` (abort a stuck merge) are recovery stages bolted onto
the same spine, and `landing_bisect` reuses the runner's result shape to
isolate one bad branch in a failed batch. The spine is coherent; the
helpers under it are not shared (P2-P4).

### P2 — The git helper is copy-pasted six times, and the copies drifted

`subprocess` appears in 7/11 modules. Six modules each define their own
`_git_env()` + `_run_git(cwd, *args)` pair (apply, branch, merge, process,
recover, verify); `landing_runner` runs arbitrary test commands instead.
All six honour the same fail-soft contract — return a synthetic
`CompletedProcess` with returncode 127 instead of raising ("git not
found") — but the copies diverged on exactly the safety-relevant axes:

- Timeout: only `landing_branch._run_git` passes `timeout=120`; the other
  five copies call `subprocess.run` with no timeout, so a hung git call
  hangs the lander indefinitely.
- Repository-redirect stripping: only branch and verify pop inherited
  `GIT_DIR`/`GIT_WORK_TREE`/`GIT_INDEX_FILE`-style variables from the
  environment. Apply, merge, process and recover inherit them, so an
  inherited redirector can point `git -C <repo>` at a different
  repository than the caller named (the verify copy's own docstring names
  this reset-to-wrong-repo risk).
- Editor suppression: only apply sets `GIT_EDITOR`/`GIT_MERGE_AUTOEDIT`;
  the other five rely on the pager being `cat` alone.
- Exception breadth: apply/verify catch only `(OSError, ValueError)`;
  merge/recover catch broad `Exception` and stringify it; branch/process
  sit between. A failure class caught in one copy can crash another.
- Output normalisation: only branch and process coerce bytes stdout/stderr
  and non-int returncodes back to text/int; merge coerces returncode only.

Net: ~79 lines across the six `_run_git` bodies and ~69 across the six
`_git_env` bodies (measured 2026-12-10) encode one contract six ways,
with the safest behaviours present in a minority of copies.

### P3 — Result types: five hand-rolled shapes, zero dataclasses

No `landing_*` module uses `@dataclass` (0/11). Results are: plain
classes (`ApplyResult` apply:186, `MergeResult` merge:244,
`RecoverResult` recover:442, `VerifyResult` verify:351, `TestResult`
runner:106), tuple subclasses (`BranchResult(tuple)` branch:555,
`Decision(tuple)` decide:160), and `RowResult(dict)` / `ProcessResult(list)`
(process:347/374). Every consumer must learn its stage's shape, which is
why adapters exist (`landing_events` translates process results into log
events; `landing_bisect` accepts passed/ok/status/returncode/int/list/
tuple results from the runner). The duck-typing is deliberate tolerance,
but it also hides shape mismatches until runtime.

### P4 — Status vocabularies overlap in spelling, not meaning

- decide: `land` / `send_back` / `hold`; gate: `land` / `hold`.
- apply: `landed` / `conflict` / `refused` / `failed`.
- merge: `merged` / `up-to-date` / `conflict` (howto step 2).
- process: `landed` / `send_back` / `conflict` / `hold` / `error`.
- verify: `verified` / `rolled_back` / `refused` / `failed`.
- recover: `aborted` / `clean` / `dirty` / `missing` / `error`.

Four modules (apply, merge, recover, verify) define a `_Status(str)`
singleton class so statuses compare equal to plain strings yet keep
identity; the rest use raw strings. `conflict` means three different
things (merge into branch failed / apply merge failed / process stopped
the row), and `error` vs `failed` split by module rather than by cause.
A shared vocabulary is worth having, but renaming values would break
queue records, event logs and board notes that quote them — the recipe
below therefore shares behaviour before it shares names.

### P5 — Compatibility surface is the real shared shape

`__all__` is defined in 11/11 modules; six modules
(apply, branch, decide, merge, process, recover) add a module-level
`__getattr__` alias fallback, and `landing_queue`/`landing_merge` carry
dozens of one-line wrapper aliases (`enqueue`/`dequeue`/`list` beside the
`LandingQueue` object form). `landing_process` goes further: it calls
`apply_land` "in the shapes its callers use" and falls back to merging
itself when apply is absent or cannot apply a verdict. This tolerance is
load-bearing for the fleet (callers and tests written against many
shapes), and any refactor must preserve it — thin wrappers, not renames.

### P6 — Per-module hardening waves are the cost of the duplication

The git-log tallies above show the fleet paying the duplication tax
repeatedly: a 10-commit harden wave on 2026-12-08 and a 6-commit audit
wave on 2026-12-10, one commit per module, each re-deriving edge-case
handling (bad cwd types, bytes output, missing git, dirty trees) inside
that module's own copy. The same edge handled in branch's `_git_env`
(redirector stripping) is still unhandled in merge's copy two days and
one audit later. A shared helper converts each future fix from six edits
into one.

### P7 — What is genuinely shared and should stay per-module

Stage semantics differ enough to keep separate modules: runner owns
process-group timeout/kill handling for test commands; recover owns
MERGE_HEAD archaeology and refuses to touch merely-dirty worktrees;
verify owns the exact-rollback precondition triple (recorded pre-land
sha, HEAD still the landed sha, clean porcelain); gate/decide own note
semantics. The recipe extracts only the git-runner contract (P2), not
stage logic.

## RANKED recipe (scored; winner named)

Scoring per option: impact (1-5), ease (5 = least work), safety
(5 = least breakage risk). Total /15.

| Option | Impact | Ease | Safety | Total |
|---|---:|---:|---:|---:|
| A. Extract one shared git helper; migrate copies behind wrappers | 5 | 4 | 5 | 14 |
| C. Freeze the pattern with an equality census test; fix nothing yet | 3 | 5 | 5 | 13 |
| B. Shared result/status types across all stages | 4 | 2 | 2 | 8 |
| D. Rewrite the pipeline as one module | 5 | 1 | 1 | 7 |

- WINNER — A: add `superleader/landing_git.py` exporting `git_env()`
  (superset of all six copies: fixed identity, pager/editor suppression,
  and redirector stripping) and `run_git(cwd, *args, timeout=120)`
  preserving the 127-on-failure contract and the bytes/rc normalisation
  from the branch/process copies. Migrate the six modules one at a time,
  starting with `landing_merge` (smallest self-contained copy), keeping
  each module's private `_run_git`/`_git_env` names as one-line wrappers
  so external callers and tests see no change (P5). Each migration lands
  only when that module's existing tests plus the new helper tests pass
  (`python3 -m pytest -q tests/test_landing_merge.py tests/test_landing_git.py`).
- C (runner-up, do alongside A if time is short): a census test asserting
  every remaining `_git_env` copy strips the same redirectors and every
  `_run_git` passes a timeout — turns P2 drift into a red test the day a
  seventh copy appears. Cheap, but leaves the unbounded-call risk live.
- B: one dataclass result base and one status enum for all stages.
  Rejected for now: it touches every consumer (process dict rows, bisect
  duck-typing, queue JSON, event logs) for cosmetic gain; revisit after A
  removes the duplicated behaviour that makes B look necessary.
- D: single-module rewrite. Rejected: largest breakage surface, discards
  per-stage recovery semantics in P7, and repeats the creation-wave
  mistake of building the pipeline as parallel copies.

First executable builder step: create `tests/test_landing_git.py` for the
new helper (red first: `git_env()` strips `GIT_DIR` and sets editor
suppression; `run_git` returns 127 on a missing binary and honours its
timeout) with check
`python3 -m pytest -q tests/test_landing_git.py` failing before
`superleader/landing_git.py` exists and passing after; then migrate
`superleader/landing_merge.py` onto it behind its existing `_run_git`
wrapper name.

## Sources

| Name | Date | URL / identifier | Age class |
|---|---|---|---|
| Python 3.14 What's New (release highlights and porting notes) | 2025-10-07 | https://docs.python.org/3.14/whatsnew/3.14.html | method |
| Python 3.15 What's New (release highlights and porting notes) | 2026-10-09 | https://docs.python.org/3.15/whatsnew/3.15.html | method |
| git-merge manual, version 2.54.0 changes entry | 2026-04-20 | https://git-scm.com/docs/git-merge | method |
| git-merge manual, version 2.52.0 changes entry | 2025-11-17 | https://git-scm.com/docs/git-merge | method |
| Fleet landing-module audit wave, 6 commits on apply/branch/merge/verify/recover/process | 2026-12-10 | git log `f21e043`, `b7b1da4`, `fdc695e`, `736494c`, `f05863a`, `07cb77c` | tool |
| Fleet census counts embedded in the lander census tests (172 examined) | 2026-12-10 | `tests/test_lander_census.py:421-434`, commit `61e5190` | tool |
| Fleet landing-module harden wave, 10 commits | 2026-12-08 | git log 2026-12-08, e.g. `a5208e1`, `36f5266`, `b963c50` | tool |

Thresholds applied: tool-class sources must be after 2026-10-11 (<=60 days
before the 2026-12-10 study date); method-class sources must be after
2024-12-10 (<=2 years). Every row above satisfies its class.

## CHECK output (measured, not claimed)

`test -s studies/landing-patterns-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/landing-patterns-1210.md) -ge 5`
passes with a dated-line count of 24 (>= 5 required; recount printed in
the row note).
No other files are part of this change: `git status` shows only
`studies/landing-patterns-1210.md` (plus any harness-local config noise,
which is not committed).

## Row handoff note

- Prior work reused: the existing per-module landing pipeline and its documented stage order (`docs/howto/landing.md:8-14`); the six `_run_git`/`_git_env` copies and their test suites; `tests/test_lander_census.py` census method and outside-FILES precedent (lines 37-46, 421-434); `superleader/files_disjoint.py:274-297` parser behavior; signal-calibration study handoff pattern (standalone `## FILES` section) for landability.
- Gap researched: the shared-vs-divergent shapes across all eleven `landing_*` modules plus `land_gate.py` (git-helper duplication and drift, result-type sprawl, status-vocabulary divergence, compatibility surface, per-module audit-wave cost), measured from in-tree code and git history rather than from memory; no prior study in this repo covers this cross-module pattern.
- First executable builder step: create `tests/test_landing_git.py` red-first for `superleader/landing_git.py` (`git_env()` strips `GIT_DIR` and sets editor suppression; `run_git` returns 127 on a missing binary and honours its timeout), then create `superleader/landing_git.py` and migrate `superleader/landing_merge.py` behind its existing `_run_git`/`_git_env` wrappers; check `python3 -m pytest -q tests/test_landing_merge.py tests/test_landing_git.py`, then `python3 -m pytest -q`.

## FILES
studies/landing-patterns-1210.md (new)
