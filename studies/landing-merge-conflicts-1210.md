# landing_merge conflict patterns: from an uncountable ground to a classified recipe

Study date: 2026-12-10
Row: t_26121014504671afc5 (seat git13, SL-GOAL fill-12)
Reference date for all source ages below: 2026-12-10

## STUDY (FIRST-GO, before the first code edit)

- ASKS: The brief asks for the `landing_merge` conflict patterns behind the
  `conflicts-with-main` ground across rounds, delivered as one dated study
  with board-evidence tallies, a dated sources table, findings, and a ranked
  recipe a builder can execute. Output is exactly this one file; no code
  changes in this row.
- BEST: Read the fleet's own landing modules and the 2026-12-10 lander census
  first, count only what this checkout actually contains, and name the gap
  (the ground string itself is absent here) instead of inventing a tally.
  Then rank recipes by classification gain per builder effort, with the
  winner's first step stated as a file plus a check.
- DATA: Measured in this checkout on 2026-12-10. `conflicts-with-main`:
  0 occurrences repo-wide excluding `.git` and this study file itself
  (measured before this file was written; `grep -rn` count below).
  Lander census (`tests/test_lander_census.py:19-26,395-396,423-428`): 172
  branches examined, counts summing to 172, and no conflict category at all
  (`CATEGORIES` at `tests/test_lander_census.py:154-161`).
  `git log -120` on 2026-12-10: 80 commits dated 2026-12-10 and 40 dated
  2026-12-09; 10 of the 120 subjects name landing/merge/lander (listed under
  Board evidence). Code tallies: 4 definitions of `_conflict_files`, 4 uses
  of `diff --name-only --diff-filter=U` (file:line under Findings).
- PLAN: (1) List prior work actually present and name what is absent.
  (2) Quote only measured tallies with timestamps. (3) Date at least five
  external sources inside the brief thresholds. (4) Rank at least three
  scored options and name the winner. (5) Run the brief CHECK and the full
  suite; paste the CHECK output on the row.
- DONE-10/10: The file exists and passes
  `test -s studies/landing-merge-conflicts-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/landing-merge-conflicts-1210.md) -ge 5`;
  every tally is a number read or measured on 2026-12-10 with its source
  named; the sources table carries at least five explicit dates inside
  threshold; the recipe names a winner, a first file, and a check; and
  `git status` shows no other changed file from this row.

## Question

When `superleader/landing_merge.py` merges the newest `main` into a row
branch (and when `landing_apply.py` merges the branch back into `main`),
which conflict patterns actually occur, which of them does the current code
classify identically even though they need different recoveries, and what is
the smallest builder change that makes each pattern countable by its own
ground — so a future census can say `conflicts-with-main` (or its successor
grounds) with a measured denominator instead of a remembered one?

## Prior work read

Named work actually present in this checkout and read for this study:

1. `skills/superleader/references/verification-landing.md` — the landing
   rules: merge the newest base in before testing (rule 7, line 25), land
   READY branches through one gate (rule 6, line 23), land a batch as a
   queue and reject only the bad branch (rule 8, line 27). Its Evidence
   list (lines 53-60) is the source of three dated sources below.
2. `docs/howto/landing.md` — the six-step landing wiring: step 2 merge
   (`landing_merge.merge`, lines 41-53), step 5 decide/send-back (lines
   97-121), step 6 apply into `main` (lines 123-143), and the two different
   conflict recoveries (lines 145-172).
3. `docs/howto/landing-events.md` — the event log shape: a conflict is a
   `note` event carrying only `outcome` and `reason` (lines 43-55); there is
   no conflict-kind field to census from.
4. `tests/test_lander_census.py` (row SL-E, landed 2026-12-10, commit
   `61e5190`) — the rerunnable census of sent-back branches by exact lander
   check, with its embedded census doc at lines 380-437. This is the
   baseline this study extends: it has no conflict category.
5. `tests/test_study_freshness_check.py` — the dating rules this file obeys:
   tool/model/API sources stale after 60 days from the file's stated date,
   method sources stale after 2 years (lines 5-8, 44-56).
6. `tests/test_lander_fix_taxonomy.py` (round-3 git7 study, embedded as a
   READY-PATCH between its markers) — the lander FIX taxonomy that owns the
   send-back grounds; this study extends it with the conflict-pattern
   classification that taxonomy does not yet make (the lander emits no FIX
   for a conflict; see F5).
7. The landing modules themselves: `superleader/landing_merge.py`,
   `superleader/landing_process.py`, `superleader/landing_apply.py`,
   `superleader/landing_recover.py`, `superleader/landing_decide.py`,
   `superleader/landing_events.py`, read at the conflict-relevant lines
   cited under Findings.

Prior work named in the brief but **absent from this checkout**, searched
2026-12-10 (`grep -rn` for each slug, 0 standalone files in `studies/`;
only the lander-fix-taxonomy READY-PATCH above is readable):
`ready-proof-quality` (round-3 git9 study) and the round-1/2
`sl-goal-studies` files. The `studies/` directory itself does not exist in
this checkout before this row (`tests/test_study_freshness_check.py:18-20`
states the same). Those topics therefore cannot be cited as read; the gap
this study owns is the conflict-pattern classification the census in item 4
does not yet make.

## Board evidence (measured tallies, no invented totals)

All counts below were measured in this checkout on 2026-12-10. Board notes
for rounds 1-6 are not present in this repo (no board store is checked in),
so no board-note tally is quoted; the only round-spanning tally available
here is the census in `tests/test_lander_census.py`.

| Evidence | Count / value | Source and timestamp |
|---|---|---|
| `conflicts-with-main` occurrences, repo-wide excluding `.git` and excluding this study file | 0 | `grep -rn "conflicts-with-main" --exclude-dir=.git --exclude=landing-merge-conflicts-1210.md . \| wc -l` measured 2026-12-10, before this file was written |
| Census universe (burst branches examined) | 172 | `tests/test_lander_census.py:21-24,395-396`, census run 2026-12-10 |
| files-outside-FILES | 20 | `tests/test_lander_census.py:22-23,423` |
| empty-diff | 4 | `tests/test_lander_census.py:23,424` |
| leak-home/user (primary) / leak flags independent | 1 primary; 2 flagged, 1 both | `tests/test_lander_census.py:23-24,425,431-434` |
| leak-email (primary) / flagged independent | 14 primary; 15 flagged | `tests/test_lander_census.py:23-24,426,431-434` |
| other-send-back (a quoted lander FIX matching no named check) | 2 | `tests/test_lander_census.py:24,427,410-412` |
| no-send-back-evidence | 131 | `tests/test_lander_census.py:24,428` |
| Sum of primary categories | 172 (= examined) | 20+4+1+14+2+131, `tests/test_lander_census.py:429` |
| Conflict category in `CATEGORIES` | absent (6 categories, none is a conflict ground) | `tests/test_lander_census.py:154-161` |
| `git log -120` commits by date | 2026-12-10: 80; 2026-12-09: 40 | measured 2026-12-10 |
| Landing-related subjects in those 120 | 10 | measured 2026-12-10; subjects listed below |
| Definitions of `_conflict_files` in `superleader/` | 4 | `superleader/landing_merge.py:419`, `superleader/landing_process.py:179`, `superleader/landing_apply.py:622`, `superleader/landing_recover.py:316` |
| Uses of `diff --name-only --diff-filter=U` in `superleader/` | 4 | `landing_merge.py:421`, `landing_process.py:182`, `landing_apply.py:625`, `landing_recover.py:320` |

The 10 landing-related commits in `git log -120` (all dated 2026-12-09 or
2026-12-10, measured 2026-12-10): `f21e043` audit `landing_apply.py`
(2026-12-10), `b7b1da4` audit `landing_branch.py` (2026-12-10),
`fdc695e` audit `landing_merge.py` (2026-12-10), `736494c` audit
`landing_verify.py` (2026-12-10), `f05863a` audit `landing_recover.py`
(2026-12-10), `61e5190` SL-E census of sent-back branches (2026-12-10),
`07cb77c` audit `landing_process.py` (2026-12-10), `b7c9315` study
lander FIX taxonomy (2026-12-10), `5dffcf3` build lander round report
(2026-12-10), `0426b57` harden `landing_process.py` (2026-12-09).

What this evidence does and does not support:

- The brief's ground name `conflicts-with-main` is a board/lander-side
  label, not a code ground in this repo: 0 occurrences (measured above),
  and no module emits it. Code grounds are the status word `conflict` plus
  a human reason string (Findings F1-F8). Any round-by-round count of that
  exact ground must be harvested from the board/lander side; this study
  does not invent it.
- Within this repo's own census, a conflict send-back could only hide in
  `other-send-back` (2 of 172) or in `no-send-back-evidence` (131 of 172,
  which the census itself explains is mostly already-landed branches,
  `tests/test_lander_census.py:413-417`). So the measurable statement is a
  bound, not a rate: at most 2 of the 172 examined branches are recorded as
  sent back for an unnamed check, and conflicts that never became a quoted
  FIX are invisible to this census by construction.
- `FIX:` notes in this kit are generated only for test failure
  (`superleader/landing_decide.py:809-815` posts `FIX: <failing_test>`),
  never for a merge conflict. A conflict is its own outcome
  (`superleader/landing_process.py:69` `_OUTCOMES` includes `conflict`
  beside `send_back`), so a FIX-quoting census structurally cannot count
  conflicts. That is the gap the recipe closes.

## Dated sources

Reference date 2026-12-10. Age classes follow the brief — method sources:
dated after 2024-12-10 (within 2 years). Tool sources: dated after
2026-10-11 (within 60 days). Every row below is classed `method`
(the merge method and its manual are the cited artefact, not a model or a
hosted API), and every row is dated inside the 2-year method window.
Proven-math rows are flagged where used.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | `git-merge` manual, version 2.54.0 (ort strategy, conflict presentation, `--abort`/`--continue`, rerere-autoupdate flag) | 2026-04-20 | https://git-scm.com/docs/git-merge | method, within 2y (after 2024-12-10) |
| S2 | `git-diff` manual, version 2.56.0 (`--diff-filter=U` unmerged paths, combined diff for merges) | 2026-09-28 | https://git-scm.com/docs/git-diff | method, within 2y (after 2024-12-10) |
| S3 | `git-rerere` manual, version 2.54.0 (record and reuse hand resolutions of repeated conflicts) | 2026-04-20 | https://git-scm.com/docs/git-rerere | method, within 2y (after 2024-12-10) |
| S4 | Why Do Multi-Agent LLM Systems Fail? (MAST taxonomy; verification-failure share summarised in-repo at `skills/superleader/references/verification-landing.md:56`) | 2025-10-26 | https://arxiv.org/abs/2503.13657 (v3, first submitted 2025-03-17) | method, within 2y (after 2024-12-10) |
| S5 | Effective harnesses for long-running agents (leave the tree in a state appropriate for merging; verify end to end before calling work done) | 2025-11-26 | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | method, within 2y (after 2024-12-10) |
| S6 | Towards self-driving codebases (central integrator removed as a bottleneck; workers resolving conflicts and merging simultaneously caused contention first) | 2026-02-05 | https://cursor.com/blog/self-driving-codebases | method, within 2y (after 2024-12-10) |

Local runner check (method context) on 2026-12-10: `git --version` reports
2.56.1, one patch level past the S2 manual version (method, dated
2026-09-28), so the manuals above describe the git this fleet runs. Three-way
merge itself is proven method (the common-ancestor/stage-1/2/3 model in S1);
no separate ancient citation is load-bearing here, and none is needed for the
recipe.

Note on S6 vs the in-repo summary: `verification-landing.md:59` summarises
S6 as "merge conflicts handled by a neutral third agent". The fetched
method text (dated 2026-02-05) instead records removing the central
integrator because it became a bottleneck, after workers pushing, rebasing,
resolving conflicts, and merging simultaneously created contention. The
neutral-third-agent rule in this repo (rule 7, `verification-landing.md:25`)
is therefore this fleet's own policy, not a finding of S6, and the recipe
below treats it as policy to keep for step-2 conflicts, not as external
evidence.

## Findings

F1. Two merges, two recoveries, one status word. Step 2 merges `main` into
the row branch (`superleader/landing_merge.py:448-478`: checkout, then
`git merge --no-edit <main>`; any non-zero merge exits as `_STATUS_CONFLICT`
with `_conflict_files` output, lines 474-476) and **leaves the worktree
mid-merge**. Step 6 merges the branch into a clean `main`
(`superleader/landing_apply.py:820-833`) and **aborts its own merge on any
failure**, leaving `main` unchanged. `docs/howto/landing.md:147-172`
documents the asymmetry. Both surface as status `conflict`, so a reader of
the outcome alone cannot tell which merge conflicted or which recovery
applies; the reason string is the only carrier
(`landing_process.py:535-537` "merge conflict in <files>",
`landing_apply.py:827-831` "merge conflict in: <files>; merge aborted, main
unchanged").

F2. Detection is duplicated four times and the copies diverge.
`_conflict_files` is defined in `landing_merge.py:419`,
`landing_process.py:179`, `landing_apply.py:622`, and
`landing_recover.py:316`. All four try `git diff --name-only
--diff-filter=U` first (S2), then porcelain XY codes
`{DD,AU,UD,UA,DU,AA,UU}`. Only `landing_merge.py:432-440` and
`landing_recover.py:337-345` fall back further to `git ls-files -u`
(unmerged stage entries, S1 "inspect the stages with `git ls-files -u`").
Only `landing_recover.py:258-310` unquotes git-quoted paths
(`_unquote_git_path`) and handles rename targets through one helper.
Consequence: the same conflicted tree can yield different file lists
depending on which module is asked — empty from the two-fallback copies
when only stage entries show it, or quoted-literal from the copies without
unquoting. A census built on these reasons inherits that noise.

F3. Non-conflict failures are misclassified as conflicts in step 2. In
`landing_merge._do_merge`, an invalid ref (`landing_merge.py:453`) and a
failed `git checkout <branch>` (lines 459-461) both return
`_STATUS_CONFLICT` with an empty conflict list; any non-zero `git merge`
exit is also `conflict` (lines 474-476) regardless of cause (dirty tree,
bad main ref, hook failure). `landing_process.py:700-703` then re-derives
conflicts, aborts, and falls back to the reason "merge conflict merging
<main>" when the list is empty — a reason that asserts a conflict the merge
may never have reached. Step 6 is stricter: `landing_apply.py:826` calls it
a conflict only if conflicts were found **or** the output contains
"conflict", else `failed` (lines 832-833). The same failure therefore
classifies differently at step 2 vs step 6.

F4. The porcelain codes already distinguish the patterns that need
different answers, but the code keeps none of them. `UU`/`AA` content and
add/add conflicts need an edit; `UD`/`DU` modify/delete and `AU`/`UA`
add/delete need a decision about existence; `DD` both-deleted needs
confirmation. All four copies collapse these to a flat path list
(`landing_merge.py:428`, `landing_process.py:187`,
`landing_apply.py:632`, `landing_recover.py:313,333`). S1's stage model
(stage 1 ancestor, 2 ours, 3 theirs, via `git ls-files -u`) carries the
same distinction in machine-readable form; no module reads stage counts.

F5. A conflict is not a send-back and produces no FIX. `landing_decide`
posts `FIX: <failing_test>` only when tests fail
(`superleader/landing_decide.py:809-815`); the gate in
`superleader/land_gate.py` holds on note/sha grounds, never on conflicts.
Conflicts surface only as the `conflict` outcome
(`landing_process.py:69,698-705`) kept queued with its reason and file
list (`landing_process.py:1005-1012`), and as a `note` event with
`outcome`+`reason` (`superleader/landing_events.py:104-137`). This is why
the SL-E census (which classifies by quoted lander FIX text,
`tests/test_lander_census.py:401-403`) has no conflict bucket: the channel
it reads never carries one. `other-send-back` is 2 of 172 (Board evidence),
so the census bounds unnamed send-backs but cannot measure conflicts.

F6. Recovery depends on who catches the stuck merge. `landing_merge`
leaves `MERGE_HEAD` in place (`superleader/landing_recover.py:1-13`
exists precisely for this); `landing_process` aborts inline
(`landing_process.py:173-176,701`); `landing_apply` aborts inline
(`landing_apply.py:825`); `landing_recover.recover` detects, reports
pre-abort, aborts, verifies the pre-merge head, and requeues
(`landing_recover.py:20-27`). A row whose conflict is caught by the
two-fallback copies (F2) may be reported with an empty or partial file
list even though `landing_recover` would have named the files — the
recovery that works depends on the entry point, not the tree.

F7. The send-back loop re-presents the same conflict by design.
`docs/howto/landing.md:112-116`: on send-back the builder fixes, and the
lander restarts at step 2, merging the newest `main` again. If the same
files overlap again, the same conflict recurs until the builder's side
changes. S3 (`git rerere`, 2026-04-20) exists for exactly this shape:
record a hand resolution once, reuse it on the repeated automerge, while
leaving the index alone for a diff check. No landing module enables or
even mentions rerere (0 matches for `rerere` in `superleader/landing_*.py`,
measured 2026-12-10), so every re-presentation is resolved from scratch.

F8. Pre-flight overlap is computable but unused. Since S1's model, the
files changed on both sides since the merge base
(`git diff --name-only <base>...<main>` intersected with
`git diff --name-only <base>...<branch>`) are a superset of textual
conflict candidates — computable before any merge starts, without touching
the worktree. No landing module performs this check (the merges above go
straight to `git merge`), so the fleet learns about overlap only by
entering the conflicted state and aborting out of it. Prediction is not
detection (both-sides-changed is necessary, not sufficient, for a content
conflict), which is why this is an option below, not the whole recipe.

Patterns summary (the taxonomy a builder should encode):

| Pattern | Tree signature | Current status/reason | Correct handling |
|---|---|---|---|
| P1 content conflict after clean checkout | unmerged stages, UU/AA | `conflict`, files listed | resolve content, retest, fresh READY |
| P2 modify/delete, add/delete (UD/DU/AU/UA) | unmerged stages, existence split | `conflict`, files listed, kind lost | decide existence per file, then resolve |
| P3 both-deleted (DD) | unmerged, both sides deleted | `conflict`, files listed | confirm deletion, drop stages |
| P4 checkout/invalid-ref failure before merge | no unmerged stages, merge never ran | `conflict` with empty list (F3) | not a conflict: fix ref/checkout, retry |
| P5 non-conflict merge failure (dirty tree, hook, bad main) | rc!=0, no stages | `conflict` at step 2; `failed` at step 6 (F3) | surface stderr, fix cause, retry |
| P6 repeated same conflict after send-back loop | same paths/stages as a prior round | `conflict` again, from scratch (F7) | reuse recorded resolution if tracked (S3), else P1/P2 |
| P7 quoted-path conflict (non-ASCII/spaces) | quoted path in porcelain/diff output | literal quoted name from 3 of 4 copies (F2) | unquote before reporting (recover copy only) |

## RANKED recipe

Scored 0-5 per criterion (5 best): **Gain** = conflicts becoming countable
and correctly routed; **Effort** inverted (5 = smallest builder change);
**Safety** = cannot silently mismerge or break `main`; **Proof** = a test
can show red-then-green. Totals are sums of the four.

| Option | Gain | Effort | Safety | Proof | Total |
|---|---:|---:|---:|---:|---:|
| A. One shared conflict classifier in `landing_merge` + distinct non-conflict status | 5 | 4 | 5 | 5 | **19** |
| B. Enable rerere recording for the re-merge loop (S3) | 3 | 5 | 2 | 3 | 13 |
| C. Pre-flight both-sides overlap prediction before step 2 (F8) | 3 | 4 | 4 | 4 | 15 |
| D. Status quo: manual recovery per `docs/howto/landing.md:145-172` | 1 | 5 | 3 | 1 | 10 |

**Winner: Option A.** It is the only option that makes the ground countable:
until detection is one implementation reporting kind + paths + stages, every
later census re-derives conflicts from free-text reasons produced by four
divergent copies (F2, F5). Option C is a worthwhile second step (it avoids
entering the conflicted state for the common overlap case) but predicts
rather than measures. Option B helps only pattern P6 and carries mismerge
risk if a recorded resolution is applied to changed context (S3 itself
requires a diff check before staging); it should follow A, gated on a
measured P6 rate. Option D is the documented baseline and stays the
fallback during the change.

### Winner steps (builder-executable, in order)

1. **First step (file + check).** Add failing tests for the classifier
   contract in the existing merge test files
   (`tests/test_landing_merge.py`, plus `tests/test_landing_merge_edge.py`
   for edges): (a) a checkout failure or invalid ref returns a
   non-conflict status (`failed`/`error`, following the step-6 precedent
   at `landing_apply.py:832-833`), not `conflict`; (b) a conflicted tree
   whose only evidence is `git ls-files -u` stages still lists the files;
   (c) kind is reported per path (`content` for UU/AA, `modify-delete` /
   `add-delete` / `both-deleted` from the XY code, P1-P3).
   Check: `python3 -m pytest tests/test_landing_merge.py tests/test_landing_merge_edge.py -q`
   must go red on the new tests before the change and green after.
2. Extract the one detector: move `landing_recover`'s superset
   (diff-filter=U, porcelain, `ls-files -u`, `_unquote_git_path`,
   `_rename_target`, `landing_recover.py:258-360`) into
   `superleader/landing_merge.py` as the single `_conflict_files` returning
   `(path, kind, stages)` triples, and have `landing_process.py:179` and
   `landing_apply.py:622` call it instead of their local copies. Keep each
   module's recovery behaviour unchanged (process/apply abort inline,
   recover verifies and requeues).
3. Split the statuses: in `_do_merge`
   (`superleader/landing_merge.py:448-478`), invalid ref and checkout
   failure return `failed` with stderr preserved; only an rc!=0 merge
   **with unmerged stages present** returns `conflict`; rc!=0 without
   stages returns `failed` with the combined output — matching step 6's
   rule (`landing_apply.py:826`) at step 2. `landing_process` maps
   `failed` to its existing `error` outcome (`landing_process.py:69`)
   instead of the misleading "merge conflict merging <main>" fallback
   (`landing_process.py:702-703`).
4. Carry the ground forward: include `kind` counts in the conflict reason
   (e.g. `merge conflict (content: a.py; modify-delete: b.py)`) so the
   `note` event (`landing_events.py:131-135`) becomes censusable without a
   schema change; optionally add a `conflicts` extra field later.
5. Re-run the SL-E census shape with a conflict bucket: extend
   `CATEGORIES` in the census (`tests/test_lander_census.py:154-161`) with
   the new grounds once step 4 has produced at least one landing wave of
   reasons, and require category counts to sum to examined, as the census
   already does (172 = sum of primaries).
6. Only then consider Option B: if the new census shows P6 (same path+kind
   recurring across rounds for a row) at a measured rate, enable rerere
   recording (`merge.rerere.enabled`, S3) in the landing git environment
   (`landing_process._git_env`, `landing_process.py:72-81`) with
   `--no-rerere-autoupdate` semantics — record and propose, never
   auto-stage — and require the step-3 tests to pass on the reused
   resolution before deciding.

## Row note

- Prior work reused: `docs/howto/landing.md`,
  `docs/howto/landing-events.md`,
  `skills/superleader/references/verification-landing.md`,
  `tests/test_lander_census.py` (SL-E census, 172 examined, 2026-12-10),
  `tests/test_study_freshness_check.py`,
  `tests/test_lander_fix_taxonomy.py` (round-3 git7 lander FIX taxonomy,
  embedded READY-PATCH), and the six `landing_*` modules listed under
  Prior work. Round-3 git9 `ready-proof-quality` study and the round-1/2
  `sl-goal-studies` files are absent from this checkout (0 standalone
  files, 2026-12-10) and are not cited as read.
- Gap researched: `conflicts-with-main` has 0 occurrences in this repo
  outside this study file and conflicts produce no FIX note and no census
  bucket (F5), so the pattern taxonomy (P1-P7), the four-copy detection
  divergence (F2), and the step-2 misclassification of non-conflict
  failures (F3) were derived from the landing code plus dated sources S1-S6,
  with no invented board tally.
- First executable builder step: add the failing classifier tests to
  `tests/test_landing_merge.py` (checkout-failure != conflict;
  `ls-files -u`-only evidence still lists files; per-path kind reported);
  check `python3 -m pytest tests/test_landing_merge.py tests/test_landing_merge_edge.py -q`
  red before the change, green after. Winner steps 1-6 above then land the
  shared classifier in `superleader/landing_merge.py`.

## CHECK output

Run on 2026-12-10 by the checker sub-agent (exit 0), pasted verbatim in
substance:

```
$ test -s studies/landing-merge-conflicts-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/landing-merge-conflicts-1210.md) -ge 5
$ echo $?
0
$ grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/landing-merge-conflicts-1210.md
47
$ grep -rn "conflicts-with-main" --exclude-dir=.git --exclude=landing-merge-conflicts-1210.md . | wc -l
0
$ python3 -m pytest -q
3941 passed, 6 skipped, 211 xfailed in 88.25s
```

Residual risk: the board-side `conflicts-with-main` ground lives outside
this repo, so the historical round-by-round conflict rate cannot be
recomputed from this checkout; step 5 of the recipe is what makes it
recomputable from the next landing wave onward.
