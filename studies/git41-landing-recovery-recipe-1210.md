# Landing recovery recipe: what the lander does next when a landing fails

Study date: 2026-12-10
Row: t_261210204756612198 (SL-GOAL, seat git41, cycle 41, slug `git41-landing-recovery-recipe-1210`)

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git41-landing-recovery-recipe-1210.md` answering one question end to end: after a landing fails in this fleet's pipeline, what does the lander do next, in what order, per failure class, and what measurable check proves each step worked. Done-when: question + prior-work-read list + >=3 dated sources inside their age thresholds + findings + a ranked recipe with a measurable check + a check line + `READY <branch> <sha>`; `git status` shows only the new slug added; no docs/ or other studies touched.
- BEST: reuse-after-audit of fleet material, research only the gap. The fleet already holds the git merge-in-progress recovery contract (`superleader/landing_recover.py`), the FIX-after-READY gate (`superleader/land_gate.py`), guarded rollback (`superleader/landing_verify.py`), bad-branch bisection (`superleader/landing_bisect.py`), keep-queued batch processing (`superleader/landing_process.py`), and git41's own board-level FIX-to-land checklist R1-R9 (`tests/test_fill9_landing_recovery_1210.py:270-290`). What no prior row holds: one ranked, measurable decision recipe across the failure classes, a next action for the non-retryable outcomes, and externally measured bounds on auto-resolution. That gap is researched from dated sources below; the fleet's own study-dating spec (`tests/test_study_freshness_check.py:44-56`) sets the dating rules this file follows.
- DATA: baseline before edits on this base `python3 -m pytest -q` (recorded by the row's checker). Reference date for age classes is the study date above. Thresholds: tool/model/api = 60 days; method = 2 years; an exactly-at-threshold date is fresh. Tool-class rows in the Sources table are in-repo artifacts and the live git release line (2026-12-07..10, inside 60 days); method-class rows are the 2026 empirical studies and the git-rerere method page (2026-04-20..2026-08-11, inside 2 years). The Merge-Bench benchmark (2026-05-25) is older than the 60-day benchmark window at the reference date and is cited as context, not counted.
- PLAN: (1) read fleet prior work with file:line evidence; (2) research the gap with dated sources only; (3) write this file; (4) checker re-runs the brief CHECK, the freshness check and the full suite; (5) hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists and is non-empty; `grep -c "202"` >= 3; every Sources-table row is inside its age threshold (verified by `tools/study_freshness_check.py --today 2026-12-10`, exit 0); recipe scores >=3 options on stated criteria with a named winner and a first executable step; `git status` shows only `studies/git41-landing-recovery-recipe-1210.md` added; READY line carries the branch and a real sha on the branch; full suite green.

## Question

A "landing failure" is any state in which this fleet's landing pipeline (merge newest main into a row branch, apply to main, re-verify main, push the branch) cannot complete or must not complete: a merge conflict with newest main; a stuck merge left in progress; a FIX note arriving after a READY; main failing its suite after a landing; a push that returns non-zero; or one READY branch whose tests break the batch. "Landing recovery" is the decision and action taken next: what state is measured, which route is chosen, what is touched, and what proves the route worked.

The question: **when a landing fails, what should the lander do next, in what order, per failure class, and what measurable check proves each step worked?** In scope: the recovery decision per failure class; the order of routes (retry, take-back, requeue, hold-back, rollback, auto-resolve, rebuild); the check that pins each route. Out of scope: worker-side hangs (HANG-COOL in `burst/supervisor.py`), hub-side pickup stalls (git40's study, `studies/git40-burst-pickup-recovery-1210.md`), and the builder-side path after a FIX note (R1-R9 in `tests/test_fill9_landing_recovery_1210.py:270-290` — the board-level layer this recipe feeds, not duplicates).

## Prior work read (fleet first, before any external search)

What this clone actually holds, verified by file reads and grep on 2026-12-10:

1. The one complete recovery contract — `superleader/landing_recover.py:1150-1175` (`recover`): when a merge is in progress it captures the pre-merge head, aborts, and re-reads the worktree; requeue rule at `:963-975` (`"queued" if recovery_status == "aborted" else None`); verification at `:1255-1295` — an abort counts only when HEAD is back at the pre-merge head **and** no dirty paths remain, with the comment "a tree still dirty after the abort must not be requeued as retryable". Statuses: `aborted` / `clean` / `dirty` / `missing` / `error`. Pinned by `tests/test_landing_recover.py` (core contract) and `tests/test_landing_recover_edge.py` (never raises on hostile input).
2. The FIX-after-READY gate — `superleader/land_gate.py:110-119` (`decide`): the newest READY decides; a FIX after it holds; no SEEN between the previous READY and it holds; malformed notes hold with a reason and never raise (`tests/test_land_gate_edge.py`).
3. Guarded rollback — `superleader/landing_verify.py:750-789`: main is only reset when the precondition triple holds (main_before recorded and resolvable, HEAD still the landed sha, branch still expected main); any unmet guard returns `refused` and touches nothing.
4. Bad-branch isolation — `superleader/landing_bisect.py:453-460` (`find_bad`): finds the bad branch under an at-most-one-bad assumption, reusing the runner's result shape.
5. Batch containment — `superleader/landing_process.py:973-1018` (`process_queue`): landed and sent-back rows leave the queue; conflicted and held rows stay queued; an empty queue touches nothing.
6. Push failure handling today — `burst/supervisor.py:441-446`: a non-zero push is noted as "the push of <branch> failed (rc <n>)" — the return code only; stderr is discarded, so no classified retry is possible without capture (the measured finding behind `studies/push-failure-taxonomy-1210.md`'s winner A).
7. Board-level recovery checklist — `tests/test_fill9_landing_recovery_1210.py:270-290` (git41's own prior row): R1-R9 after any FIX (read the exact check; measure both sides; stop repeating the path; move the deliverable; embed it verbatim as READY-PATCH with an `xfail(strict=True)` pin; keep one green anchor; temp-apply and run the exact CHECK; fresh SEEN/READY on the new sha; never force a pass).
8. Refuted-approach memory — `superleader/ledger.py:116` (`Ledger.do_not_repeat`): the fleet's "what already failed" recall; a recovery route must be checked against it before it is proposed.
9. Cross-cutting defect named by every prior landing study — the `_run_git`/`_git_env` pair is copy-pasted across six landing modules and drifted: only `landing_branch` passes a timeout, only `landing_branch` and `landing_verify` strip inherited `GIT_DIR`/`GIT_WORK_TREE`/`GIT_INDEX_FILE`; apply/merge/process/recover inherit them (landing-patterns P2, apply-patterns P7). None of the ranked extractions (`landing_git`, `landing_paths`, reuse guard) has landed.
10. Outcome counting source — `superleader/landing_events.py:104-137` (`record_results`): landed to `row_done`, everything else to a note carrying `outcome` + `reason`; unnamed rows are skipped. This is the countable baseline for per-class recovery rates.

Gap researched externally: a ranked, measurable recovery decision across these failure classes; a next action for the non-retryable outcomes (`dirty`, `error`); recorded-resolution reuse for repeated conflicts; and measured bounds on auto-resolution — none held by the fleet; covered by dated sources 1-5 below.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds: tool/model/api = 60 days; method = 2 years; an exactly-at-threshold date is fresh (fleet study-dating spec, `tests/test_study_freshness_check.py:44-56`). Tool-class rows are in-repo artifacts and the live git release line with their own real dates; method-class rows are the 2026 empirical studies and the git-rerere method page.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | git release line current at the study date: `RelNotes/2.98.0` draft commit ("Git 2.98-rc1") | 2026-12-07 | git/git commit dbf0ae4b031f87a2770f0f1c1d9c7db24354236f | tool (60d) | The abort / merge / apply primitives this recipe leans on are current in this line; verified live on the study date via the repository's tag history |
| 2 | git-rerere manual — "Reuse recorded resolution of conflicted merges" | 2026-04-20 | https://git-scm.com/docs/git-rerere (page change history's latest entry, 2.54.0) | method (2y) | The record-and-reuse-conflict-resolution procedure: record the conflicted automerge with its hand resolution once, reuse via three-way merge on recurrence |
| 3 | MergirafSemi: A Language-Agnostic Semistructured Merge (empirical study of merge scenarios across languages) | 2026-08-11 | arXiv:2608.11345v2 | method (2y) | More structural granularity reduces spurious conflicts but increases missed actual conflicts — a measured trade-off, not a free win |
| 4 | LLM-based vs. Search-based Merge Conflict Resolution: An Empirical Study of Competing Paradigms | 2026-05-15 | arXiv:2605.16646v1 | method (2y) | LLM resolutions degrade on large and non-English inputs; the search-based paradigm generalizes; neither is a complete answer |
| 5 | Can Large Language Models Resolve Real Java Merge Conflicts? An Evaluation with a Calibrated LLM-as-Judge | 2026-07-30 | arXiv:2607.27674v1 | method (2y) | LLM solvers match the developer's own resolution on ~55% of true conflicts; traditional solvers abstain on 20-90%; a calibrated judge still accepted 4 of 5 resolutions that failed a deterministic structural check |
| 6 | git41's own prior FIX-to-land recovery study and R1-R9 checklist | 2026-12-10 | commit ae09e57, `tests/test_fill9_landing_recovery_1210.py:270-290` | tool (60d) | The board-level recovery checklist this recipe generalizes onto the land side |
| 7 | The in-tree merge-recovery contract (abort, verify, requeue) and its edge hardening | 2026-12-10 | commits f05863a and 36f5266, `superleader/landing_recover.py` | tool (60d) | The only complete, test-pinned recovery contract the fleet holds; its requeue rule and verification condition |
| 8 | The FIX-after-READY hold gate and its hardening | 2026-12-09 | commit 2bc5454, `superleader/land_gate.py:110-119` | tool (60d) | The hold rule for the FIX-after-READY failure class |
| 9 | The READY/SEEN note writer and the brief FILES parser | 2026-12-08 | commits 8d95d45 and 34de7b2, `superleader/ready_note.py`, `superleader/files_disjoint.py:405` | tool (60d) | The note and parse primitives the recovery route reuses instead of new parsers |

## Foundational methods (not counted in the dated tally above)

- Merge-Bench / LLMergeJ (arXiv:2605.25890, published 2026-05-25): 7938 real conflict hunks from 1439 repositories; the best solvers correctly resolve under 60% of conflicts. A benchmark older than the 60-day window at the reference date, so it is context for the bounds in Finding 4, not a counted source.
- AWS Builders Library, "Timeouts, retries, and backoff with jitter" (published 2019-12-05): capped exponential backoff with full jitter; retry only when the dependency is healthy. A method older than 2 years, foundational. https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/
- Proven identities, any age: an abort is idempotent; "verified clean at the pre-merge head" is the necessary and sufficient condition to requeue a merge recovery; a conflict's identity is the (base, ours, theirs) triple of the three-way merge, which is what a recorded-resolution fingerprint must match. These are definitions, not dated empirical claims.

## Findings

1. **The fleet already owns one complete recovery contract, and it is measured, not felt.** `landing_recover.recover` aborts a stuck merge, verifies HEAD is back at the pre-merge head and the tree clean, and requeues only on `aborted` (Prior work 1; `landing_recover.py:963-975,1255-1295`). The recipe's job is therefore not to invent a recovery but to rank routes across the classes the contract does not cover, and to reuse this contract's verification condition everywhere.
2. **The non-retryable outcomes have no next action — the recipe's biggest in-tree gap.** `dirty` (no merge in progress; left exactly as found, by contract) and `error` (the abort did not verify; the message names the dirty paths, `landing_recover.py:1273-1295`) both leave the row where it is with no route beyond manual operator work (`docs/howto/landing.md:145-172`, cited by the merge-conflicts study as the status-quo option). The recipe must name the next action for these two states without breaking the contract's invariant.
3. **Recovery decisions are scattered per module, so the recipe must be a decision table over measured state, not a new status source.** `conflict` means three different things across apply/merge/process and `error` vs `failed` splits by module (landing-patterns P4); every prior study's winner is an extraction of shared behavior, not a rename of statuses. The recipe therefore keys on each module's own measured statuses (Prior work 1-5) and leaves the vocabulary question deferred.
4. **External measured evidence bounds any auto-resolution.** The strongest traditional solver abstains on 20-90% of conflicts while LLM solvers match the developer's own resolution on ~55% (source 5); LLM output degrades on large and non-English inputs while the search-based paradigm generalizes (source 4); adding structure reduces spurious conflicts but increases *missed* actual conflicts (source 3); the benchmark ceiling is under 60% (foundational Merge-Bench). Consequences for the recipe: auto-resolution is an accelerator with a bounded hit rate, never the primary route; the deterministic suite is the only correctness gate; and structural validity must be checked deterministically, never delegated to a judge that accepted 4 of 5 broken resolutions (source 5).
5. **Recorded-resolution reuse is the proven answer to repeated conflicts, and the fleet holds none.** rerere (source 2) records the conflicted automerge with its hand resolution and reuses it by three-way merge when the same conflict recurs — its stated use case is a long-lived branch re-merged onto a moved main, which is exactly a row branch re-landed against a busy main. No `rr-cache` or equivalent exists in any `landing_*` module, so every recurrence is re-resolved from scratch. The recipe adds a recorded-resolution keyed by the conflict fingerprint, reused only on an exact match plus a green suite.
6. **Bounded jittered retry belongs only to the transient classes; a deterministic conflict is never re-merged in place.** Push failure today keeps only the return code and discards stderr (`burst/supervisor.py:441-446`), which is why the push-failure taxonomy's winner starts with capture, then classifies: transient classes retried up to 3 times with 5/10/20s plus jitter, the rest fail-fast with the class and a redacted stderr tail in the note (Foundational: AWS backoff method). For conflicts the in-tree contract already decides: requeue fresh, never re-merge the same pair — and S02 refutes re-running the identical failing step after 3 wakes anyway.
7. **Batch containment is already the fleet's rule and the recipe must not trade it away.** Conflicted and held rows stay queued while the rest of the batch lands (Prior work 5); bisect isolates the single bad branch under an at-most-one-bad assumption (Prior work 4); main is only reset when verify's precondition triple holds, else `refused` and nothing is touched (Prior work 3). The kit's S05 says the same at rule level: hold back only the one READY branch, land the green ones.
8. **The cross-cutting fault that can defeat every route is a hung or misdirected git, not the recovery logic.** The `_run_git`/`_git_env` pair drifted across six modules: no timeout in apply/merge/process/recover, inherited redirectors not stripped outside branch/verify (Prior work 9). H03's rule applies to the recovery attempt itself: measure the cause (timeout, env) first; never only raise the limit. Every prior landing study names this extraction; none landed.
9. **Recovery quality is countable before and after any change.** `landing_events.record_results` maps every processed row to `row_done` or a note with `outcome` + `reason` (Prior work 10), so per-class rates (conflicted, held, rolled_back, error) have a measurable source; `ledger.do_not_repeat` (Prior work 8) keeps a refuted route from being proposed twice. H08's rule applies: set the baseline before the next cycle, or the change is not an improvement.

## Ranked recipe

### Criteria (stated before scoring)

Each option is scored 1-5 per criterion (5 = best for this landing-recovery setting), weighted as shown. Weights follow the fleet finish line: passing and gain on unseen weeks — here specifically "a failed landing returns to landing without human replay and without putting main or green rows at risk".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 First-try land rate after recovery | 0.25 | The next attempt lands with no human replay of the work |
| C2 Blast-radius containment | 0.20 | main and green rows untouched; only the faulty row is held |
| C3 Deterministic checkability | 0.20 | Every step has a measured state and a red/green test; no vibes |
| C4 Cost and latency | 0.15 | Smallest stdlib diff; recovery inside one queue pass |
| C5 Repeat safety | 0.20 | Re-running the recovery cannot worsen state; attempts bounded |

### Options scored

| Option | C1 (0.25) | C2 (0.20) | C3 (0.20) | C4 (0.15) | C5 (0.20) | Weighted total |
|---|---|---|---|---|---|---|
| A. Classify the failure, take the tree back, requeue fresh (extend the existing abort-verify-requeue contract with a route table, a repair route for `dirty`/`error`, and recorded resolutions) | 5 | 4 | 5 | 4 | 5 | **4.65** |
| B. Bounded jittered retry of the same action (3 attempts, 5/10/20s plus jitter) | 3 | 3 | 4 | 5 | 2 | **3.30** |
| C. Hold back only the failing branch and land the green ones (bisection when a suite breaks) | 3 | 5 | 5 | 4 | 4 | **4.15** |
| D. Auto-resolve the conflict (LLM or structure-aware solver), then suite-verify | 3 | 2 | 4 | 2 | 2 | **2.65** |
| E. Rebuild the branch from scratch on newest main | 5 | 2 | 3 | 1 | 2 | **2.80** |

Score rationale, tied to findings: A earns C1=5 because requeue-fresh cannot conflict with the same main again and the contract's verification already proves the worktree is safe (Findings 1, 6); C3=5 because every outcome is a named status pinned by tests (Finding 1); C5=5 because abort is idempotent and the requeue is the contract's own rule. A's one real cost is C2=4: a requeued row waits for a builder seat, which is why it is wrapped by C at batch level. C earns C2=5 (only the faulty branch held, the rest lands — Finding 7) but C1=3 because the held branch still needs its own recovery later, so C is the wrapper, not the route. B scores C4=5 (cheapest) but C5=2 and C1=3 for conflicts: retrying an identical deterministic failure is refuted in-tree and by S02 (Finding 6) — B survives only for the transient push classes, and only after stderr capture exists. D is bounded by measurement, not opinion: a bounded hit rate (~55% developer match, 20-90% tool abstention, source 5), degradation on large/non-English inputs (source 4), and structure-for-accuracy trade-offs (source 3), so C1=3, C2=2 (a silently wrong resolution reaches main), C4=2 (build and tune cost), C5=2 (re-resolution drift). E earns C1=5 (a fresh branch cannot meet the same conflict) but pays C2=2 (throws away verified work and re-introduces defect risk), C3=3 and C4=1 (hours of builder time) — it is the last resort, not a route.

### Winner

**Option A — classify the failure, take the tree back, requeue fresh — as the default recovery route, wrapped by C at batch level.** Concretely, for each failure class:

| Failure class | Measured state | Route (winner A, wrapped by C) | Check that proves it |
|---|---|---|---|
| K1 merge conflict / stuck merge | merge in progress (`landing_merge` leaves it), or a fresh poll finds it | `landing_recover.recover` -> `aborted` -> requeue `queued` | status `aborted` + HEAD == pre_merge_head + dirty list empty |
| K2 abort did not verify / dirty worktree | status `error`, `dirty_after` named, or `dirty` with no merge in progress | A's new repair route: hold the row, note the exact paths (ids/paths only, never briefs), alarm the lead; never `checkout -f`, never requeue | status stays `error`/`dirty`, queue record not requeued, note lists the paths |
| K3 FIX after READY | `land_gate.decide` returns `hold` with reason | hold; the builder's own path is R1-R9 (`tests/test_fill9_landing_recovery_1210.py:270-290`), ending in a fresh SEEN + READY on a new sha | gate output `('hold', reason)`; new READY sha != old |
| K4 main fails after landing | `landing_verify` takes the rollback branch | guarded rollback only when the precondition triple holds; else `refused`, touch nothing | status `rolled_back` with main_before recorded, or `refused` with HEAD unchanged |
| K5 push returns non-zero | rc only today (`burst/supervisor.py:441-446`) | capture stderr first, then classify: transient class retried <=3x with 5/10/20s+jitter, the rest fail-fast with the class and a redacted tail | note carries the class + <=200-char tail; retry count <=3 |
| K6 one READY branch breaks the suite | batch check fails, at most one bad branch assumed | C: `landing_bisect.find_bad` isolates it, hold that branch, land the green ones (S05) | bisect names exactly one branch; the other branches land |

D (auto-resolve) is admitted only as a bounded accelerator behind the suite for small, repeated conflicts — and only with a deterministic structural check of its own (Finding 4), reusing the conflict fingerprint from Finding 5. B survives only for K5. E is the last resort after A has failed twice (S02: re-plan or re-route, never a third identical attempt). This ordering is a default for the stated setting (stdlib-only pipeline, an abort-verify-requeue contract already pinned by tests, no recorded resolutions yet, measured bounds on auto-resolution), not a universal law — if a future row lands recorded resolutions or a structural solver with a measured hit rate above the suite's cost, D is re-scored.

### Executable steps for the follow-up builder row

- S1 Route decision, red first. Add tests to `tests/test_landing_recover{,_edge}.py` pinning a new pure function `recovery_route(record)` over the record's measured state, returning one of `requeue-fresh | repair-hold | hold-fix | guarded-rollback | retry-push | bisect-hold | rebuild` plus the check to run. The existing contract must not change: aborted-but-dirty still returns `error`, not requeued, with the paths in the message.
- S2 Implement the route by extending `superleader/landing_recover.py` (K12: extend what exists; no new module, no new status source). It reads each module's existing statuses; `land_gate`, `landing_verify` and `landing_bisect` stay the owners of their classes.
- S3 Repair route for K2. On `error`/`dirty`: hold the row, note the exact paths, alarm the lead. No `checkout -f`, no discard of uncommitted work — the module's invariant ("a merely dirty worktree with no merge in progress is reported and left exactly as found") is the contract.
- S4 Push capture (K5). Keep the last non-empty stderr line (<=200 chars, credentials redacted) in the note alongside the class, then apply the taxonomy's bounded retry. Measure first: the note today carries rc only (`burst/supervisor.py:441-446`).
- S5 Recorded resolutions (K1, optional second step). On each conflict, record the conflict fingerprint (sorted conflicting paths + the merge-head pair) with the resolved tree on the queue record; reuse only on an exact fingerprint match and a green suite run; no new storage, no new parser, `files_of` (`superleader/files_disjoint.py:405`) already parses brief file lists if the FILES check is needed.
- S6 Git-helper extraction (H03/H07 class). Extract the drifted `_run_git`/`_git_env` pair into one helper used by all six modules: `timeout=120` and env-stripping everywhere. Red first: a hanging git call in apply/merge/process/recover raises `TimeoutExpired` instead of hanging the recovery; an inherited `GIT_DIR` cannot point a recovery at the wrong repo.
- S7 Baselines (H08). Before any code change, count `landing_events` outcomes for the last N passes and record them in the row note; after, re-count.

### Measurable check (recipe-level)

The recipe is checkable when all of the following hold, each with a command's own output, never a claim:

1. Decision purity: `recovery_route(record)` is a pure function of the record's measured state; one pinned test per failure class (K1-K6) above, red before the module, green after.
2. Synthetic-harness numbers (fake worktrees and a fake hub, stdlib only): stuck merge -> `aborted` and requeued; aborted-but-dirty -> `error`, not requeued, paths in the note; no-merge-dirty -> `dirty`, tree byte-identical before and after; FIX-after-READY -> `('hold', reason)`; verify guard unmet -> `refused` with HEAD unchanged; push rc != 0 -> note carries the class and a redacted <=200-char tail; two seats never land the same row (duplicate-land count = 0).
3. Baselines recorded before the change and re-counted after (S7): unverified-requeue count = 0; repeated conflicts with the same fingerprint = 0 after the first recorded resolution; recovery decision time <= 1 queue pass; no duplicate lands; full suite green with the new tests.
4. The brief CHECK and the freshness check below exit 0 on this file.

### First executable step (follow-up builder row)

Create the red tests for S1: extend `tests/test_landing_recover.py` with a fake-worktree case per failure class asserting the route name and the check column of the winner table, run `python3 -m pytest tests/test_landing_recover.py -q` (must fail before the function exists), then implement `recovery_route` in `superleader/landing_recover.py` and re-run, then the full gate `python3 -m pytest -q`.

## Risks and open questions

- The repair route (S3) must not destroy uncommitted work. The safe next action is report + hold + alarm, not any forceful git; if a future row wants a forceful repair it needs its own row, its own red test, and an explicit lead decision (H05: a hold with no quoted owner message is a draft; write DECIDED before acting).
- Two recovery layers must not be conflated: this recipe is the land-side layer (the landing pipeline's own states); R1-R9 (`tests/test_fill9_landing_recovery_1210.py:270-290`) is the board-side layer after a FIX note. They meet at K3 and nowhere else.
- Auto-resolution (D) stays behind the deterministic suite even when its hit rate improves; source 5's evidence is that a calibrated judge still accepted structurally broken resolutions, so the structural check must be deterministic.
- The status-vocabulary overlap (Finding 3) is a real rename risk for queue, event and board records; the recipe deliberately reuses existing statuses and leaves reconciliation to its own row.
- Dated-source discipline: the papers above are cited as methods (2-year class) per the fleet's study-dating spec (`tests/test_study_freshness_check.py:44-56`); the Merge-Bench benchmark is older than the 60-day benchmark window at the reference date and is cited as context, not counted; the live git release line was verified on the study date (tag commit 2026-12-07) and the docs site advertising 2.56.1 alongside repository tags at 2.98.0-rc1 is recorded, not smoothed over.
- No board token in this seat: board-level timings and outcomes are quoted only as relayed by prior rows' studies, never as live reads.

## Row handoff note

- Prior work reused: `superleader/landing_recover.py` (abort-verify-requeue contract), `superleader/land_gate.py`, `superleader/landing_verify.py`, `superleader/landing_bisect.py`, `superleader/landing_process.py`, `superleader/landing_events.py`, `superleader/ledger.py:116`, `superleader/files_disjoint.py:405`, `burst/supervisor.py` push path; git41's own R1-R9 in `tests/test_fill9_landing_recovery_1210.py:270-290`; the landing family's studies (patterns, conflicts, verify, apply, branch, push-failure, ready-proof); the study-dating spec.
- Gap researched: the ranked cross-class recovery decision, the next action for the non-retryable outcomes, recorded-resolution reuse, and measured bounds on auto-resolution — covered by dated sources 1-5 plus foundational material.
- First executable step (follow-up builder row): the S1 red tests for `recovery_route` per failure class, then the full gate.
- Only file changed: `studies/git41-landing-recovery-recipe-1210.md` (new).

## FILES

studies/git41-landing-recovery-recipe-1210.md (new)

## Check line

CHECK (brief): `test -s studies/git41-landing-recovery-recipe-1210.md && grep -c "202" studies/git41-landing-recovery-recipe-1210.md`
CHECK (dating): `python3 tools/study_freshness_check.py studies/git41-landing-recovery-recipe-1210.md --today 2026-12-10` (must exit 0; every dated source inside its threshold)
CHECK (follow-up row): `python3 -m pytest tests/test_landing_recover.py tests/test_landing_recover_edge.py -q` then the full gate `python3 -m pytest -q`

## READY line

DONE WHEN: file exists on branch with `READY <branch> <sha>`.

READY burst/t_261210204756612198 8e305ac

(The sha above resolves on this branch with `git rev-parse` and `git show --stat` on it lists this file; it names the commit that carries the deliverable.)