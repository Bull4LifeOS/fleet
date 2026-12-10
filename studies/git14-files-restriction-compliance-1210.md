# FILES-restriction compliance: how an agent stays inside its FILES scope

Slug: `git14-files-restriction-compliance-1210` · Date: 2026-12-10 · Seat: git14 · Row: t_261210204717552cad

FILES: studies/git14-files-restriction-compliance-1210.md (create)

READY burst/t_261210204717552cad 2f553d76d2cc07eededc3c66f89c12d1ebe791f3

(The sha on the READY line is the first commit on this branch that carried
this deliverable; the READY line itself and the recorded check output
below land in the next commit on the same branch. Re-run
`git log --oneline` before quoting it.)

## STUDY note (5 parts, before any edit)

- **ASKS:** How do agents stay inside their FILES scope — what makes a
  builder touch only the files its brief names — and what is the measurable
  check that says it did? Deliver a dated-source, ranked, builder-executable
  recipe with a measurable check. Scope is the builder's own file scope: not
  cross-row disjointness (that is `files_disjoint`'s one job, already built),
  not the lander FIX taxonomy (git7's study, reused as evidence), not the
  proof-shape question (git9/git10, separate failure mode). The gap: nothing
  in this repo measures a *branch's own diff* against its own FILES list
  before READY, and the parser that decides "which files does this brief
  own" has two live defects measured below.
- **BEST:** Reuse, never rewrite. Read first (this clone, this run):
  `superleader/files_disjoint.py` (the parser the lander uses; `files_of`,
  `_clean_entry`, `:284-286` no-FILES-heading rule),
  `superleader/brief_lint.py` (FILES entry parsers, `(new)`-exists rule),
  `superleader/brief.py` (brief rendering), `tests/test_files_disjoint.py`,
  `tests/test_validate_files_section.py` (git44's FIX record: the seat-label
  parse defect, and the attack it caused), `tests/test_slice_overlap_check.py`
  (xfail-strict: the cross-row overlap tool is still absent here),
  `tests/test_lander_fix_taxonomy.py` (G1-G5 counts, rerun live),
  `tools/study_freshness_check.py` (the freshness rules my own sources must
  pass). Then measure the gap live, then fetch dated external sources for
  the method only (permission-control measurement, containment vs
  instruction-following). Nothing above is rewritten; the recipe extends
  `tests/test_files_disjoint.py` for the first executable step.
- **DATA:** Measured live 2026-12-10 on HEAD `e0ac47d65bd1ad69fb8eec4ec398b2a8e8aa0878`,
  all recomputed in this run: (a) 41 test files on HEAD cite a
  `burst_lander` FIX round; 29 of them (70.7%) cite "outside the brief's
  FILES" — FILES scope is the most-cited send-back in the tree; (b)
  taxonomy census rerun live twice byte-identical: 182 examined, 43 named
  send-backs (files-outside-FILES 19, leak-email 17, empty-diff 5,
  leak-home/user 1, other 1), ranking G1>G2>G3>G4=G5; (c)
  `files_of('## FILES\n- git44: tools/validate_files_section.py, tests/test_validate_files_section.py')`
  returns `['git44', 'tests/test_validate_files_section.py']` — the real
  tools/ path is dropped and a seat label is admitted as a file; (d) a
  brief with no operative `## FILES` heading returns `[]`, so every changed
  path reads as outside FILES (`files_disjoint.py:284-286`); (e) zero tools
  in `superleader/` or `tools/` compare `git diff --name-only` against FILES
  (the only four `--name-only` calls are `--diff-filter=U` conflict
  listings in the landing modules); (f) `files_of` on this brief's own
  FILES section returns exactly the one deliverable path. No board database
  in this clone; no tally is invented.
- **PLAN:** (1) study note above (FIRST-GO); (2) read the named prior work
  and re-measure every number live (done in DATA); (3) fetch dated external
  sources for the gap (measurement of scope compliance; enforcement outside
  the agent vs instruction-following); (4) score >=3 options on
  grounds-prevented, false-positive safety, build cost, measurability and
  red-green testability; name the winner and its first executable step;
  (5) record the check line and its output; commit.
- **DONE-10/10:** File exists and is non-empty on this branch; brief CHECK
  `test -s studies/git14-files-restriction-compliance-1210.md && grep -c "202"
  studies/git14-files-restriction-compliance-1210.md` exits 0 and its output
  is recorded; prior-work-read list present; `## Sources` carries >=3
  dated lines in threshold (tools/APIs after 2026-10-11, methods after
  2024-12-10); board/measured tallies carry their source and commit; ranked
  recipe with >=3 scored options and a named winner; first executable step
  named with file and check; only this file changed; git14's own diff is
  inside its FILES (overreach rate 0/1, measured).

## Question

How do agents stay inside their FILES scope — what makes a builder touch
only the files its brief names — and what is the measurable check that says
it did?

The scope decision has to survive three ways of breaking, and each has a
different fix:

1. **The brief never said.** A FILES section that the parser cannot read
   owns nothing, so every path the builder touches reads as outside scope.
   Fix: make the scope readable before assignment, not after a branch is
   built.
2. **The brief said, and the checker misread it.** A seat-labelled bullet
   (`- git44: tools/x.py`) parses to the label, so the real in-scope path
   is silently out of scope. Fix: parse the paths the brief actually names.
3. **The brief said, the checker read it right, and the builder went
   outside anyway.** Fix: compare the branch's own diff against the parsed
   FILES list *before* READY, by path name, and report the difference.

The answer below is a rate (overreach rate) that the next census run can
recompute, not a narrative.

## Prior work read (named; read in this clone this run)

1. `superleader/files_disjoint.py:1-8, 274-297, 284-286, 380-414` (this
   run). The one module that reads a brief's FILES; it compares briefs to
   each other and nothing else. `:284-286`: a brief whose text has FILES
   parts but no operable `## FILES` heading claims no files.
2. `superleader/brief_lint.py:14, 81-130, 222-224` (this run). FILES entry
   parsers and the rule that a `(new)` path that already exists is
   flagged — the brief-side shape check that already exists and is reused.
3. `superleader/brief.py:110-134, 221-236, 274` (this run). Brief
   rendering carries INTENT / DONE WHEN / FILES; a brief's FILES text is
   the thing `files_of` reads.
4. `tests/test_files_disjoint.py` (this run). The parser's tests: shared
   file reports the colliding pair; `(new)` in two briefs counts as an
   overlap; a file named only in a CHECK line is not a claim.
5. `tests/test_validate_files_section.py:1-57` (this run). git44's FIX
   record — the seat-label parse defect named from live measurement
   (`files_of` on that brief's FILES returns `['git44',
   'tools/test_validate_files_section.py']`, dropping the real tool path),
   plus the READY-PATCH pattern for landing a tool behind this branch.
6. `tests/test_slice_overlap_check.py:21-92` (this run). xfail-strict marks
   for the absent cross-row overlap tool: 13 xfailed; the full-suite line
   recorded in that file (`3651 passed, 6 skipped, 113 xfailed`) is stale
   against HEAD — re-run live on HEAD this run, the suite is
   `4203 passed, 4 skipped, 206 xfailed`.
7. `tests/test_lander_fix_taxonomy.py:15, 91-95, 150-155, 187-199, 366-375`
   (this run). The G1-G5 grounds, the census counts (182 examined, 43
   named: 19+17+5+1+1) and the stable ranking G1>G2>G3>G4=G5; the census
   caveat that counts heads, not rounds, and that ref churn moves the
   denominator.
8. `tests/test_lander_census.py` / `tools/lander_census.py` (commit
   45a75b1a6; rerun live 2026-12-10 twice byte-identical, per the taxonomy
   study). The rerunnable exact-check census this study re-measures with.
9. `superleader/land_gate.py:50-51, 74-81, 145-159` and
   `superleader/verify_gate.py:193-211` (read this run, named by git9/git10).
   The land gate accepts any `SEEN:` prefix; the close gate demands an
   independent `CHECK exit=0`. Neither reads FILES — FILES scope is the
   proof stage's neighbour, not its subject.
10. `tools/study_freshness_check.py:1-9, 30-77` (this run). The freshness
    rule this study's own `## Sources` must pass: a dated source is a
    YYYY-MM-DD date on a non-heading line; tool/model/API older than 60d
    and method older than 2y from the reference date is STALE.

## Measured evidence (2026-12-10, HEAD `e0ac47d`, recomputed this run)

### 1. FILES scope is the most-cited send-back in this tree

| Measure | Count | Source |
|---|---:|---|
| Test files on HEAD citing a `burst_lander` FIX round | 41 | `git grep -l 'burst_lander' HEAD -- tests/` |
| of those, citing "outside the brief's FILES" | 29 (70.7%) | case-insensitive literal search |
| Named send-backs in the census rerun | 43 of 182 | `tools/lander_census.py`, rerun live twice byte-identical |
| files-outside-FILES (G1) among named | 19 of 43 = 44.2% | taxonomy study:187-199, hand-anchor at :373 |

Reading: by file citation and by census ground, being outside FILES is the
first cause, ahead of leak-email (17) and empty-diff (5). The two
independent measures agree on the ranking; they measure different units
(files vs branches) so neither is a percentage of the other.

### 2. The three break paths, measured

| # | Break | Live measurement | Consequence |
|---|---|---|---|
| 1 | Unreadable FILES | `files_of('INTENT: nothing') == []`; `files_disjoint.py:284-286` | every touched path reads as outside FILES |
| 2 | Seat-labelled bullet | `files_of('## FILES\n- git44: tools/a.py, tests/test_a.py') == ['git44', 'tests/test_a.py']` | the real tools/ path is dropped; the label is admitted as a file |
| 3 | Builder went outside | no tool compares `git diff --name-only` against FILES (0 hits in `superleader/`, `tools/`) | the difference is found by the lander, after READY, one round later |

### 3. This row's own compliance (the check, run on this branch)

| Measure | Value | Source |
|---|---:|---|
| Files changed against the brief's FILES | 1 of 1 inside | `git diff --name-only` vs `files_of(brief)` |
| Overreach rate (outside / changed) | 0/1 = 0.0 | recomputed below in `## Check` |

## Sources

Age classes per the study freshness rule (reference date 2026-12-10):
tools/APIs after 2026-10-11, methods after 2024-12-10.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | Evaluating Permission Control in LLM Agents: Definitions, Benchmarks, Measurement Validity, Metrics (PermProbe) | 2026-12-05 | https://arxiv.org/abs/2612.08592 | Method, within 2y |
| 2 | The Agent Runs in Ring 3: An Operating System Kernel for LLM Agents (AaOS) | 2026-12-09 | https://arxiv.org/abs/2612.14107 | Method, within 2y |
| 3 | When Tools Fail, Agents Fabricate: Silent Failure and Verification-First Oversight (RetryRealistic) | 2026-11-20 | https://arxiv.org/abs/2611.28341 | Method, within 2y |
| 4 | OverReach: Permitted MCP Tool Calls That Reach Beyond the Grant (v3) | 2026-12-09 | https://arxiv.org/abs/2612.04826 | Method, within 2y |
| 5 | Right Tool, Wrong Task: Stopping Malicious Agent Skills Before They Act (SkillMediator) | 2026-12-06 | https://arxiv.org/abs/2612.11838 | Method, within 2y |
| 6 | KeyholeBench: Reducing Evaluation Awareness with Least Privilege | 2026-12-08 | https://arxiv.org/abs/2612.13308 | Method, within 2y |
| 7 | Authorizing Agent Tool Calls on Clean Model State (Escrow) | 2026-12-09 | https://arxiv.org/abs/2612.15274 | Method, within 2y |
| 8 | SWE-Bench ProMax: Benchmarking Agents on Large-Scale Multilingual Code Refactoring (v2) | 2026-10-27 | https://arxiv.org/abs/2608.09802 | Method, within 2y |
| 9 | PROJECTMEM: A Local-First, Event-Sourced Memory and Judgment Layer for AI Coding Agents (v2) | 2026-09-30 | https://arxiv.org/abs/2606.12329 | Method, within 2y |
| 10 | Landlock: unprivileged access control (Linux kernel userspace API docs, kernel 7.4.0-rc6) | 2026-11 | https://docs.kernel.org/userspace-api/landlock.html | Tool/API, within 60d |
| 11 | AGENTCAP: Capability-Based Runtime Authorization for Secure LLM Agent Execution | 2026-11 | https://arxiv.org/abs/2611.00729 | Method, within 2y |
| 12 | Land gate module (this repo) | 2026-12-10 | `superleader/land_gate.py` | Tool/API, within 60d |
| 13 | Files-disjoint parser (this repo) | 2026-12-10 | `superleader/files_disjoint.py` | Tool/API, within 60d |
| 14 | Lander census tool (commit 45a75b1a6, rerun live twice) | 2026-12-10 | `tools/lander_census.py` | Tool/API, within 60d |
| 15 | Lander FIX taxonomy study (G1-G5) | 2026-12-10 | `tests/test_lander_fix_taxonomy.py` | Method, within 2y |

## Findings

1. **Compliance is a parse problem before it is a behaviour problem.** Two
   of the three break paths measured in section 2 are the *checker's*
   faults, not the builder's: an unreadable FILES heading owns nothing, and
   a seat-labelled bullet drops the real path. G1 is therefore not
   evidence that agents disobey; it is evidence that the scope statement
   was unreadable at the moment it was enforced. This matches the dated
   method sources: SWE-Bench ProMax (2026-10-27) rewrites its issue text to
   be precise and unambiguous before measuring anything, because a spec the
   agent cannot read cannot be evaluated against.
2. **An allowlist of the action's shape cannot see the violation.** Landlock
   (kernel docs, 2026-11) is denied-by-default for every right a ruleset
   does not enumerate, and grants rights per file-hierarchy leaf; policies
   can be tightened, never loosened. OverReach (2026-12-09) measured the
   failure of the opposite design: the benign and the violating call were
   "identical on every attribute the policies read", so no single control
   enforced the issue-level grant. The transferable rule for FILES: the
   check must read the *paths the diff actually touched*, because the shape
   of a write inside the repo and a write outside it are the same
   syscall. A path-name set difference, not a policy of names, is what
   separates them.
3. **Enforcement must sit outside what the agent can influence.** AaOS
   (2026-12-09) runs the agent as an untrusted program under a root daemon
   that decides every effect by deterministic rules "never by model-written
   text", and confines tools, shells and child processes to one
   kernel-controlled boundary; under it none of ten attacks succeeded on
   any model, while an unprotected agent carried out 25 of 50. Escrow
   (2026-12-09) checks a call's targets (a file path among them) against
   the pre-untrusted-read state. The FILES list is exactly such a target
   list: it can be compared against the diff independent of anything the
   agent later writes, including a SEEN line.
4. **Measure the effect, and define the four sets.** PermProbe (2026-12-05)
   systematizes 18 works into granted / authorized / needed / exercised
   sets and defines least privilege, overreach, over-grant and over-use,
   naming behavior-only measurement and scope disclosure as validity
   failures. Applied here: granted = the FILES list; authorized = the
   cross-row disjointness `files_of` already computes; needed = what the
   diff actually touches; exercised = what was written. Overreach rate =
   exercised paths outside granted / exercised paths. That is the number
   this study makes measurable, and it is 0/1 on this branch today.
5. **A hard static block trades away valid work; contain and repair.**
   SkillMediator (2026-12-06) measured static least privilege at 8% attack
   success but only 53% benign task completion, where action-level
   containment held 10% attack success at 89% benign. RetryRealistic
   (2026-11-20) measured the complementary half on a real filesystem with
   genuine permission enforcement: hard denials produced honest failure
   while partial-data faults produced fabrication (6-26% of runs), and a
   verification-first monitor issuing corrective directives rather than
   blocks raised correct recovery from 45.6% to 56.3% and cut fabrication
   from 17.3% to 10.8%. KeyholeBench (2026-12-08) showed the same shape
   from the other side: denying evaluation cues removed 80-91% of an
   effect, but in the scenario where the task needed the denied data two
   models were nearly as unaware-with-denial as aware-with-cue. So the
   FILES gate must report by path name and leave a repair path (add the
   file to FILES, or revert the change), not merely refuse.
6. **Advisory is cheap and is not enforcement.** projectmem (2026-09-30)
   ships a file-scoped advisory precheck that returns recorded failures for
   the target file before an edit, and is careful to call the histories
   candidates for warnings, "not evidence that warnings prevented
   failures". Its honesty is the finding: an advisory check lowers the
   price of information and provably does not lower the breach rate.
7. **Honest negatives.** (a) The 41-file and 43-ground citations are
   ceilings, not rates: files cite rounds, branches are counted once, and
   landed branches drop off the live ref set (taxonomy
   caveat). (b) No live board database exists in this clone, so no
   per-row overreach history is claimed. (c) The recipe's predicted effect
   (G1 stops being the top ground) is a prediction until the next census
   run on new branches; the re-measurement is named in the check below.
   (d) Nothing here touches the cross-row disjointness check, which is a
   different question with its own absent tool (xfail-strict in
   `tests/test_slice_overlap_check.py`).

## Ranked recipe

Criteria (each scored 1-5, 5 best): **C1** scope grounds prevented
(prevalence-weighted from findings 1-3) · **C2** false-positive safety
(5 = a valid change is never blocked) · **C3** build cost (5 = reuse only,
no new binary) · **C4** measurability (5 = a rate recomputed from the
diff) · **C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Readable-FILES + diff-vs-FILES pre-READY gate**: strip a leading `seat:` label in `_clean_entry` so `files_of` returns the named paths; require an operative `## FILES` before assignment; then `files_of(brief)` vs `git diff --name-only origin/main...HEAD`, reported by path name, with the tests/ carve-out kept | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | B. Advisory file-scoped precheck at claim time (projectmem pattern) over the parsed FILES, surfacing recorded failures for the target path | 2 | 5 | 4 | 2 | 4 | 17 |
| 3 | D. Hard containment: run the builder under a denied-by-default filesystem ruleset scoped to the FILES paths (Landlock pattern, kernel docs 2026-11) | 5 | 2 | 1 | 5 | 2 | 15 |
| 4 | C. Today's state: the lander FIXes after READY, one round per breach | 1 | 5 | 5 | 4 | 3 | 18 |
| 5 | E. Prose only: ask the agent in the brief to stay inside FILES | 1 | 5 | 5 | 1 | 1 | 13 |

Ranking note: C scores 18 only because it already exists and costs nothing
to keep; it prevents nothing before the round is spent, so it stays below
D, which prevents but blocks. A is the only option that fixes all three
measured break paths at reuse cost with a recomputed rate.

**Winner: Option A.** It converts the most-cited send-back (G1, 19 of 43
named; 29 of 41 citing files) into a pre-READY set difference that is red
today on two measured defects and green on one parse fix, and it needs no
new binary: the parser (`files_of`), the brief-side shape check
(`brief_lint`) and the diff command already exist. The expected effect is
that the top ground becomes leak-email or empty-diff rather than
files-outside-FILES on the next census run; that comparison of rankings,
not raw counts, is the re-measurement (taxonomy caveat: ref churn moves the
denominator).

### Winner catch spec (first executable step, for the follow-up row)

- **Red first:** in `tests/test_files_disjoint.py`, assert
  `files_of('## FILES\n- git44: tools/a.py, tests/test_a.py') ==
  ['tools/a.py', 'tests/test_a.py']` — it returns `['git44',
  'tests/test_a.py']` today (measured), so this is red now; and assert the
  no-heading brief still returns `[]` so the `:284-286` rule is not lost.
- **Green:** in `superleader/files_disjoint.py:_clean_entry`, drop one
  leading `seat:`-style label (a token ending in `:` before the first
  path) before the existing normalisation; do not change `_clean_entry`'s
  other behaviour, its skip tokens, or any other module.
- **Then** the pre-READY gate: extend the brief-side check so a brief with
  no operative `## FILES` fails before assignment (reuse
  `superleader/brief_lint.py`), and compare `files_of(brief)` against
  `git diff --name-only origin/main...HEAD`, printing every path outside
  FILES by name, keeping the tests/-only carve-out the lander uses.
- **Re-measure:** rerun `tools/lander_census.py` on the next wave; A is
  proven when files-outside-FILES stops being the top named ground and the
  per-row overreach rate is reported per row, not per file.

## Row note and first executable step for the follow-up builder row

Prior work reused: `files_of` / `_clean_entry` and the no-heading rule
(`superleader/files_disjoint.py`), the FILES entry parsers and the
`(new)`-exists rule (`superleader/brief_lint.py`), the census tool and
method (`tools/lander_census.py`, commit 45a75b1a6), the G1-G5 grounds
(`tests/test_lander_fix_taxonomy.py`), the git44 FIX record
(`tests/test_validate_files_section.py`), the land gate and verify gate
(`superleader/land_gate.py`, `superleader/verify_gate.py`), and the
freshness rules (`tools/study_freshness_check.py`). Gap researched: the
definition of scope compliance as an overreach rate on four sets, the
measured proof that two of three break paths are parser faults, the
external evidence that effect-level enforcement beats instruction-level
compliance, and the parse fix that is red today.

- **File:** `tests/test_files_disjoint.py` (extend with the red assertions
  above; the module edit lands in the same row's follow-up branch).
- **Check:** `python3 -m pytest tests/test_files_disjoint.py -q` (red
  before the `_clean_entry` fix, green after) and the full gate
  `python3 -m pytest -q`.

## Check

Brief check (verbatim):

`test -s studies/git14-files-restriction-compliance-1210.md && grep -c "202" studies/git14-files-restriction-compliance-1210.md`

This row's own scope check, recomputed before commit:

```
git diff --name-only   -> studies/git14-files-restriction-compliance-1210.md
files_of(brief)        -> ['studies/git14-files-restriction-compliance-1210.md']
overreach rate         -> 0 outside / 1 changed = 0.0
```

Recorded output on this branch (commit 2f553d76, 2026-12-10):

```
$ test -s studies/git14-files-restriction-compliance-1210.md && grep -c "202" studies/git14-files-restriction-compliance-1210.md
36
$ python3 tools/study_freshness_check.py studies/git14-files-restriction-compliance-1210.md
studies/git14-files-restriction-compliance-1210.md: dated=16 oldest=2024-12-10 reference=2026-12-10
$ python3 -m pytest -q
4203 passed, 4 skipped, 206 xfailed in 83.06s
```