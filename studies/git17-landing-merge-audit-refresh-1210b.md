# landing_merge audit refresh: the landed audit holds green, its quoted-path fix is still module-local, and two sibling detectors report paths that do not exist

Slug: `git17-landing-merge-audit-refresh-1210b` · Date: 2026-12-10 · Seat: git17 · Row: t_26121021191224569e

Study date: 2026-12-10 (reference date for every age claim in this file).
Branch: `burst/t_26121021191224569e` (worktree; the seat never pushes).

FILES: studies/git17-landing-merge-audit-refresh-1210b.md (new)

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: refresh the landed audit of `superleader/landing_merge.py`
  (commit `fdc695e2`, row t_2612101314301f58bf) against the tree it landed
  in: re-run its tests, check for post-audit drift, measure what the audit
  did not close, and return a ranked recipe whose winner has a first
  builder step that is red on the current code. Deliverable is this one
  file; no code changes in this row.
- BEST: reuse, do not rebuild — count the audit's own tests from its
  file, re-read the module and its three sibling detector copies, and
  prove the remaining gap by a live reproduction on a real conflicted
  git tree rather than by asserting it. Name the gap the audit could not
  have seen (its fixes landed in one module; three duplicated detectors
  live elsewhere).
- DATA: measured live in this worktree on 2026-12-10 — audit file
  `tests/audit/test_landing_merge_audit.py` 476 lines / 15 tests /
  15 passed; module 537 lines (458 + 121 - 42 at commit `fdc695e2`);
  no commit touches the module or the audit file since that commit;
  full suite 4203 passed, 4 skipped, 206 xfailed; four `_conflict_files`
  definitions with divergence proved by live repro (quoted path
  reported literally by the `landing_process` and `landing_apply`
  copies, unquoted by the audited `landing_merge` copy); a failed
  checkout still returns status `conflict`; 0 `rerere` matches in
  `superleader/`; no pre-flight overlap computation in `landing_merge`.
- PLAN: re-run the audit tests -> check drift by git log on both paths
  -> read the four detector copies -> live-repro the divergence and the
  checkout-failure status on real trees -> score the options -> run the
  brief CHECK, the freshness tool and the full suite -> commit this
  file only.
- DONE-10/10: the brief CHECK exits 0 with its output pasted below; at
  least five dated sources sit under the Sources heading inside the
  study's own thresholds (tool 60 days / method 2 years, verified by
  `tools/study_freshness_check.py` rc=0); every measured number above
  reproduces from the recorded command; the ranked recipe names a
  winner, a first file and a check that is red now; `git status` shows
  no other changed file from this row.

## Question

The audit of `superleader/landing_merge.py` landed green on 2026-12-10.
A refresh asks three things of the tree that audit landed in: (1) does
the audit still hold — do its 15 tests pass, and has anything drifted
since? (2) what did it deliberately not close — which defects did its
own STUDY note leave outside its FILES scope? (3) for the still-open
gap, what is the smallest builder change that has a check red on the
current code and green after? The question is answered from measurement,
not from memory: every claim below carries a command and its output.

## Prior work read (named, in this checkout)

1. `tests/audit/test_landing_merge_audit.py` — 476 lines, 15 tests: 11
   "Bug found" defect tests plus 4 honest-negative "Pin" tests; its own
   STUDY note at `:3-36` records the red/green history (11 failed on the
   unmodified module, 15 passed after the fixes). The quoted-path defect
   class is at `:68-72` and pinned at `:359-361`.
2. `superleader/landing_merge.py` — 537 lines. `_conflict_files`
   (`:419-446`, three detection tiers, each unquoting through
   `_unquote_path` at `:396-417`); `_do_merge` (`:448-478`); the
   `_bad_ref` pre-flight gate (`:452-455`); `_run_git`'s never-raise
   contract (`:19-37`).
3. The three sibling detector copies the audit did not own:
   `superleader/landing_process.py:179-199` (two tiers, no unquoting),
   `superleader/landing_apply.py:622-638` (two tiers, no unquoting),
   `superleader/landing_recover.py:316+` (three tiers, its own
   `_unquote_git_path` at `:258-310`).
4. `studies/landing-merge-conflicts-1210.md` — the conflict taxonomy
   (F1-F8, P1-P7) and the sources S1-S6 this refresh re-tests; its
   findings F2 (four divergent copies) and F3 (pre-merge failures
   classified as conflicts) are the exact claims re-measured here.
5. `studies/landing-verify-patterns-1210.md` — the same seat's prior
   SL-GOAL study: the house pattern for turning a landed audit into a
   dated ranked recipe (commit `51b3d30`).
6. `studies/kelly-uncertainty-1210.md` — the newest SL-GOAL study in
   tree; its STUDY-note + CHECK-output shape is followed here.
7. `tests/test_study_freshness_check.py:44-56` — the dating spec this
   file obeys (dated source = a valid YYYY-MM-DD on a non-heading line;
   tool/model/api stale after 60 days, method after 2 years; a Sources
   heading restricts counting to its own section).
8. `docs/howto/landing.md` — the two-recovery asymmetry (step 2 merges
   `main` in and leaves the worktree mid-merge; step 6 aborts its own
   merge), which is why the same failure can classify differently at the
   two steps.

Searched and absent in this worktree (2026-12-10): no prior study is a
refresh study — `grep -i refresh studies/*.md` returns exactly one hit,
`studies/push-failure-taxonomy-1210.md:64`, a negative reference to a
`lander-census-refresh` topic. No test feeds a git-quoted path or a
stages-only tree through the `landing_process` or `landing_apply`
detector copies (the only "303" hits in `tests/*.py` are
`tests/test_worktree_changes_edge.py:183-184`, which fakes porcelain
input for a different module, and the audit file itself).

## Refresh measurement (live, 2026-12-10, this worktree)

| Measurement | Value | Command |
|---|---|---|
| Audit file holds | 15 passed in 1.94s | `python3 -m pytest tests/audit/test_landing_merge_audit.py -q` |
| Full suite baseline | 4203 passed, 4 skipped, 206 xfailed in 78.19s | `python3 -m pytest -q` |
| Post-audit drift, module | none — `fdc695e2` is the newest commit on the path | `git log --oneline --follow -- superleader/landing_merge.py` |
| Post-audit drift, audit file | none — exactly one commit since creation | `git log --oneline -- tests/audit/test_landing_merge_audit.py` |
| Audit landing commit | `fdc695e2c2fbc6480d90c8c7f6f40a9bd755009d`, 2026-12-10T10:28:00-05:00, module +121/-42, audit file +476/-0 | `git log -1 --date=iso-strict fdc695e`; `git show --stat` |
| Module size | 537 lines (458 baseline + 121 - 42) | `wc -l superleader/landing_merge.py` |
| Duplicated detectors | 4 definitions (`landing_merge.py:419`, `landing_process.py:179`, `landing_apply.py:622`, `landing_recover.py:316`); 4 uses of `diff --name-only --diff-filter=U` | `grep -n "def _conflict_files" superleader/landing_*.py` |
| Unquoting present | `landing_merge` (`_unquote_path`, 3 tiers) and `landing_recover` (`_unquote_git_path`, 3 tiers); absent from `landing_process` and `landing_apply` | `grep -n "_unquote" superleader/landing_*.py` |
| rerere | 0 matches in `superleader/` | `grep -rn rerere superleader/ \| wc -l` |
| Pre-flight overlap | none in `landing_merge` — only the `_bad_ref` gate at `:452-455`; no `merge-tree`, no `diff <base>...<branch>` intersection | `grep -n "merge-tree\|diff --name-only .*\.\.\." superleader/landing_*.py` |
| Quoted-path divergence (live repro, see below) | `landing_merge`: `café.txt`; `landing_process` and `landing_apply`: `"caf\303\251.txt"` | real conflicted tree, `git --version` = 2.56.1 |
| Checkout-failure status (live repro) | `status: conflict`, `conflicts: []`, `returncode: 1`, stderr `error: pathspec 'no-such-branch' did not match any file(s) known to git` | `landing_merge.merge(<repo>, branch="no-such-branch", main="main")` |

### Live reproduction R-0 (verbatim output, 2026-12-10)

Build: `git init` a repo on `main`; commit `café.txt` = base; branch
`row`; on `row` set `café.txt` = "row side"; on `main` set it to
"main side"; checkout `row`; `git merge --no-edit main` (rc 1, conflict).

```
raw diff-filter=U: ['"caf\\303\\251.txt"']
landing_merge._conflict_files:   ['café.txt']
landing_process._conflict_files: ['"caf\\303\\251.txt"']
landing_apply._conflict_files:   ['"caf\\303\\251.txt"']
checkout-failure status: conflict  conflicts: []  returncode: 1
  stderr: error: pathspec 'no-such-branch' did not match any file(s) known to git
clean-merge control: status merged, ok True
```

(The reproduction ran outside the repo under study, in a `tempfile`
directory; stdlib plus the three landing modules' own `_run_git`. It
touches no network and no committed file.)

## Findings

R1. **The audit holds; there is nothing to repair.** All 15 audit tests
pass (15 passed in 1.94s) and no commit has touched either
`superleader/landing_merge.py` or `tests/audit/test_landing_merge_audit.py`
since `fdc695e2` landed them (`git log --follow` on both paths). The full
suite is green at 4203 passed / 4 skipped / 206 xfailed. A refresh's
value is therefore not re-fixing; it is measuring what the audit left
open, which is exactly what its own STUDY note scoped out: its FILES
were the module and the one new audit file, so fixes landed only where
the audit row owned.

R2. **The quoted-path fix is module-local; two live detectors still
report paths that do not exist.** Four copies of `_conflict_files`
(`landing_merge.py:419`, `landing_process.py:179`, `landing_apply.py:622`,
`landing_recover.py:316`) each start from `git diff --name-only
--diff-filter=U`, which C-quotes non-ASCII paths. The audit pinned and
fixed that in `landing_merge` (`_unquote_path`, `:396-446`; defect at
`tests/audit/test_landing_merge_audit.py:359-361`) and `landing_recover`
already had its own `_unquote_git_path` (`:258-310`). The other two
copies do not unquote. The live repro R-0 shows the consequence on a
real tree: the same conflicted worktree yields `café.txt` from the
audited module and the literal `"caf\303\251.txt"` from
`landing_process` and `landing_apply`. A caller acting on those strings
acts on a path that does not exist — precisely the failure the audit
closed one module over. This is F2 of
`studies/landing-merge-conflicts-1210.md`, still live and now measured
with a reproduction.

R3. **The two un-updated copies also lost the third detection tier.**
Only `landing_merge.py:433-441` and `landing_recover.py:337-345` fall
back to `git ls-files -u` (unmerged stage entries). A tree whose only
conflict evidence is its stages is reported with an empty list by the
`landing_process` and `landing_apply` copies — and those are the copies
the landing loop actually consults: `landing_process.py:698-705`
re-derives conflicts to decide the row's outcome, and
`landing_apply.py:826` decides `conflict` versus `failed` from its own
copy. The hardened detector sits in the entry module while the decision
path runs the degraded copies.

R4. **Pre-merge failures are still classified as conflicts at step 2.**
`_do_merge` returns `_STATUS_CONFLICT` for an invalid ref or path
(`landing_merge.py:452-455`) and for a failed checkout (`:457-462`).
Live repro R-0: a nonexistent branch returns `status: conflict`,
`conflicts: []`, `returncode: 1`, with stderr naming the pathspec. Step 6
already distinguishes the two (`landing_apply.py:826`: conflict only if
conflicts were found or the output says "conflict", else `failed`), so
the same failure is a `conflict` on the way in and a `failed` on the way
out. This is F3 of the conflicts study, still live.

R5. **Nothing has changed about re-presented conflicts or pre-flight
overlap.** 0 `rerere` matches under `superleader/`, and no `merge-tree`
dry run or both-sides overlap computation exists in `landing_merge`
(only the `_bad_ref` gate). Every send-back re-presents the same
conflict and resolves it from scratch, and overlap is learned only by
entering the conflicted state and aborting out of it (F7/F8 of the
conflicts study).

R6. **The divergence cannot regress visibly — no test covers the sibling
copies.** With no test feeding a quoted path or a stages-only tree
through `landing_process._conflict_files` or
`landing_apply._conflict_files`, the suite stays green while the two
live detectors return unusable strings. That is why a green audit and a
green full suite coexist with R2: the failing behaviour is outside the
audited module's test surface. The fix must therefore start with a test
that is red today (the repro R-0 is that test, already executed).

## Ranked recipe (scored)

Criteria, 1-5 (5 best): **C1 gain** = fleet risk removed or defects made
countable; **C2 effort** inverted (5 = smallest builder change);
**C3 safety** = cannot silently mismerge or break `main`; **C4 proof** =
a test shows red-then-green on the current tree; **C5 reuse** = extends
what exists, builds no new module (house rules K12/S08).

| # | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. One shared detector: `landing_process` and `landing_apply` call `landing_merge._conflict_files`** (winner) | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | B. Split step-2 status: invalid ref / failed checkout returns `failed`, not `conflict` (step-6 precedent at `landing_apply.py:826`) | 4 | 4 | 5 | 5 | 4 | 22 |
| 3 | C. Carry the porcelain kind into the conflict reason so conflicts become censusable | 4 | 4 | 4 | 4 | 4 | 20 |
| 4 | D. Pre-flight both-sides overlap prediction before step 2 (`diff <base>...<main>` ∩ `diff <base>...<branch>`, or `merge-tree`) | 3 | 3 | 4 | 4 | 4 | 18 |
| 5 | E. rerere recording for re-presented conflicts (gated on a measured repeat rate) | 2 | 5 | 2 | 3 | 3 | 15 |
| 6 | F. Status quo: manual recovery per `docs/howto/landing.md:145-172` | 1 | 5 | 2 | 1 | 5 | 14 |

**Winner: Option A.** It is the only option whose red state is already
proved by execution on the current tree (repro R-0): two of the four
detector copies report a path string that does not exist, and the
landing loop's decision and record paths run exactly those copies (R2,
R3). A's cost is small because `landing_process` already imports and
calls `landing_merge` (`landing_process.py:34,680`),
`landing_apply` needs one import (or the detector moves to a shared
helper all four call), and every behaviour the audit pinned in
`landing_merge` is inherited by the callers instead of being
re-implemented a fifth time. B follows immediately (same `_do_merge`
function, one status split, already red per R-4); C then makes the
ground countable; D and E stay gated behind a measured rate, exactly as
the sibling conflicts study ranked them.

### Winner steps (builder-executable, in order)

1. **First step (file + check).** Extend the existing audit file
   `tests/audit/test_landing_merge_audit.py` with a real-git test class
   that builds the R-0 tree and asserts: (a)
   `landing_process._conflict_files(repo) == ["café.txt"]` and (b)
   `landing_apply._conflict_files(repo) == ["café.txt"]` — red on the
   current copies (both return `"caf\303\251.txt"` today, measured);
   (c) a stages-only tree (index cleared, unmerged stages kept) is still
   listed through the detector the copies will call. Keep the file's
   house style: faked subprocess where the module allows it, real git
   only for the conflict-tree tests, no network.
   Check: `python3 -m pytest tests/audit/test_landing_merge_audit.py -q`
   must be red on (a)/(b) before the change and green after; then the
   full gate `python3 -m pytest -q`.
2. **Land A.** Point `landing_process.py:179` and `landing_apply.py:622`
   at `landing_merge._conflict_files` (process imports it already;
   apply gains `from . import landing_merge` or the detector moves to one
   shared helper all four call). Each module keeps its own recovery
   behaviour (process/apply abort inline; recover verifies and requeues).
   The reason strings keep their module wording so existing pins hold.
3. **Land B.** In `_do_merge` (`landing_merge.py:448-478`), invalid ref,
   `\x00` path, and failed checkout return `failed` with stderr
   preserved; only rc != 0 with unmerged stages present returns
   `conflict` — matching step 6 (`landing_apply.py:826`). `landing_process`
   maps `failed` to its existing `error` outcome instead of the
   "merge conflict merging <main>" fallback (`landing_process.py:702-703`).
4. **Then C.** Include kind counts in the conflict reason (e.g.
   `merge conflict (content: a.py; modify-delete: b.py)`) so the `note`
   event (`landing_events.py:131-135`) becomes censusable without a
   schema change. D and E only after the new census shows a measured
   repeat rate, gated as in the conflicts study.

## Row note (handoff)

- Prior work reused: the landed audit itself (`fdc695e2`), its test file
  and STUDY note; the conflicts study (`studies/landing-merge-conflicts-1210.md`,
  F2/F3/F7/F8 and sources S1-S6); the sibling landed-audit study pattern
  (`studies/landing-verify-patterns-1210.md`, commit `51b3d30`); the
  study dating spec (`tests/test_study_freshness_check.py:44-56`) and
  its tool. No code was changed in this row.
- Gap researched: what a green audit leaves behind — module-local fixes
  beside duplicated live detectors (R2/R3), a status split already made
  at step 6 but not step 2 (R4), and a test surface that cannot see
  either (R6). Covered by the dated sources below.
- First executable builder step: extend
  `tests/audit/test_landing_merge_audit.py` with the R-0 real-git tests
  (quoted path and stages-only tree through the `landing_process` and
  `landing_apply` copies); check
  `python3 -m pytest tests/audit/test_landing_merge_audit.py -q` red
  before the change, green after; full gate `python3 -m pytest -q`.
- Only file changed by this row: `studies/git17-landing-merge-audit-refresh-1210b.md` (new).

## Sources

Age classes per the brief: tool/model/API sources dated after 2026-10-11
(within 60 days of the 2026-12-10 study date); method sources dated after 2024-12-10 (within
2 years). Rows marked "held" were dated by an earlier
in-tree artefact and are cited with that artefact; every other row was
produced by a command run in this worktree on 2026-12-10.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | landed landing_merge audit + module fixes (audit file 476 lines, 15 tests; module 458 -> 537 lines) | tool 2026-12-10 | commit `fdc695e2c2fbc6480d90c8c7f6f40a9bd755009d`, `tests/audit/test_landing_merge_audit.py` | Tool, within 60d |
| 2 | live re-run of that audit (15 passed) | tool 2026-12-10 | `python3 -m pytest tests/audit/test_landing_merge_audit.py -q`, run in this worktree | Tool, within 60d |
| 3 | full-suite baseline (4203 passed, 4 skipped, 206 xfailed) | tool 2026-12-10 | `python3 -m pytest -q`, run in this worktree | Tool, within 60d |
| 4 | git runtime performing the merges in repro R-0 | tool 2026-12-10 | `git --version` -> 2.56.1, local binary, accessed 2026-12-10 | Tool, within 60d |
| 5 | Python and pytest runtimes of the checks above | tool 2026-12-10 | Python 3.14.4; pytest 9.2.0 (release held in-tree at `studies/config-audit-followup-1210.md:100`), installed, accessed 2026-12-10 | Tool, within 60d |
| 6 | sibling landed-audit study, the house pattern this file follows | method 2026-12-10 | commit `51b3d30`, `studies/landing-verify-patterns-1210.md` | Method, within 2y |
| 7 | conflict-pattern study whose F2/F3/F7/F8 this refresh re-tests | method 2026-12-10 | `studies/landing-merge-conflicts-1210.md` (held; its S1-S6 at `:160-167`) | Method, within 2y |
| 8 | `git-merge` manual, version 2.54.0 (three-way merge; stages 1/2/3; rerere flag semantics) | method 2026-04-20 | https://git-scm.com/docs/git-merge (held at `studies/landing-merge-conflicts-1210.md:162`) | Method, within 2y |
| 9 | `git-diff` manual, version 2.56.0 (`--diff-filter=U` unmerged paths — the tier all four copies call) | method 2026-09-28 | https://git-scm.com/docs/git-diff (held at `studies/landing-merge-conflicts-1210.md:163`) | Method, within 2y |
| 10 | `git-rerere` manual, version 2.54.0 (record and reuse hand resolutions of repeated conflicts) | method 2026-04-20 | https://git-scm.com/docs/git-rerere (held at `studies/landing-merge-conflicts-1210.md:164`) | Method, within 2y |
| 11 | failure-mode taxonomy for multi-agent systems (verification failures as a first class) | method 2025-10-26 | arXiv:2503.13657 v3 (held at `studies/landing-merge-conflicts-1210.md:165`) | Method, within 2y |

Proven math / mechanics flagged (not counted by freshness): git C-quoting
of non-ASCII paths when `core.quotepath` is on (the `\303\251` escape in
repro R-0 is that quoting, observed live against git 2.56.1); both-sides
changed files since the merge base as a superset of textual conflict
candidates; unmerged index stages as the machine-readable conflict
signature (`git ls-files -u`).

## CHECK output (measured, not claimed)

Brief check on the committed file, run 2026-12-10 (exit 0):

```
$ test -s studies/git17-landing-merge-audit-refresh-1210b.md && grep -c "202" studies/git17-landing-merge-audit-refresh-1210b.md
28
$ echo $?
0
```

Study-freshness gate on this file, run 2026-12-10 (exit 0, 17 dated
sources, oldest 2024-12-10, no STALE line):

```
$ python3 tools/study_freshness_check.py studies/git17-landing-merge-audit-refresh-1210b.md
studies/git17-landing-merge-audit-refresh-1210b.md: dated=17 oldest=2024-12-10 reference=2026-12-10
```

Full suite gate, run 2026-12-10 with this file in the tree: re-run by the
checker sub-agent and recorded on the row; no `tests/` file reads
`studies/` (verified this session), so the baseline above
(4203 passed, 4 skipped, 206 xfailed) is the expected value.

READY burst/t_26121021191224569e 196f2591b512742e340b562d9e2154899dce3b7f