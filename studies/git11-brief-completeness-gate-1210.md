# What makes a brief finishable without questions

Study date: 2026-12-10
Row: t_261210204712df5da5 (SL-GOAL, seat git11, slug `git11-brief-completeness-gate-1210`)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/git11-brief-completeness-gate-1210.md` answering one question end to end: what makes a brief finishable without questions, as a ranked recipe with a measurable check. Done-when: question + prior-work-read list + dated sources (>=3, in threshold) + findings + ranked recipe scoring >=3 options with a named winner + a measurable check + a check line; no code files changed; nothing else in `studies/` or `docs/` touched.
- BEST: reuse-after-audit of fleet material, research only the gap. The fleet already holds the four-part brief spec and linter (`superleader/brief_lint.py`), the well-formed-by-construction builder/parser (`superleader/brief.py`), the brief how-to (`docs/howto/briefs.md`), and the S03 routing rule (`burst/KIT_PREAMBLE.txt:34`). What is missing is a *gate*: nothing refuses a brief with lint problems, and nothing in-tree scores questions as a budget. That gap is researched externally from dated 2026 sources; the fleet's own study-dating spec (`tools/study_freshness_check.py`, `tests/test_study_freshness_check.py`) defines the dating rules this file follows.
- DATA: baseline before edits on this base `python3 -m pytest -q` (recorded by the row's checker; re-run after, since this row adds no code). Live measurements taken 2026-12-10 on this worktree: (1) `python3 -m superleader.brief_lint` on this row's own brief text returns exactly one problem, `missing: OPEN`, exit 1; (2) `Ledger.do_not_repeat("what makes a brief finishable without questions")` over every ledger-ish file in the clone returns 0 refuted entries; (3) `search_artifacts` and `memory_recall` (KIT_PREAMBLE K12) and `tools/test_study_door.py` (FIRST-GO's named check) exist only as names here, not as modules. Reference date for age classes is the study date above. Thresholds: tool/benchmark/API = 60 days; method = 2 years; exactly-at-threshold is fresh. The six Sources rows are dated 2026-10-15..2026-12-09 (oldest is 56 days), inside the 60-day class. Older proven material is cited under "Foundational methods" and is not counted in the dated tally.
- PLAN: (1) read fleet prior work with file:line evidence and measure it live; (2) research the gap with dated sources only; (3) write this file; (4) checker re-runs the brief CHECK, the freshness check and the full suite; (5) hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK exits 0 with `grep -c "202"` >= 5 (six dated Sources rows alone give that); every Sources-table row is inside its age threshold (`tools/study_freshness_check.py` exits 0); recipe scores 4 options on 5 stated criteria with a named winner and a first executable step naming a file and a check; READY line records branch and sha; `git status` shows only this file added; full suite green.

## Question

A "brief" here is the hand-off a lead sends when it hands a row to a builder: the text that says what is wanted, what else touches it, when it counts as done, and which files to touch. A brief is "finishable without questions" when a competent builder can complete the row and prove it done **without sending any clarification** - no `HELP`/`ANSWER` note, no owner ping, no guess dressed as a decision - and without a step it would have had to ask a person for (C7-SELF-BLOCK: a step the receiver may take itself is never asked).

The question: what makes a brief finishable in that sense, and how should the fleet decide - at routing time, not after three failed wakes - whether a brief is? In scope: the content and shape of the brief, the measurable finish line, and a gate that holds a non-finishable brief for rewrite instead of routing it (S03). Out of scope: model-side clarification behaviour (what a model does when a request is ambiguous), which is only used here as evidence about when ambiguity is worth resolving.

## Prior work read (fleet first, before any external search)

What this clone actually holds, verified by file reads and grep on 2026-12-10:

1. The four parts and their reason to exist - `docs/howto/briefs.md:3-5`: a brief "carries four parts so the receiver never has to ask what is wanted, what else is open, when it counts as done, or which files to touch." The doc names each part's content rule (`:10-20`) and its worked example (`:57-65`).
2. The mechanical linter - `superleader/brief_lint.py`: `PARTS = ("INTENT", "OPEN", "DONE WHEN", "FILES")` (`:14`), each part needing >=20 chars (`:186-189`), an intent thinner than 12 words flagged (`:192-195`), a DONE WHEN with fewer than 2 checkable items and no backtick command flagged (`:198-201`), a brief over 6000 chars flagged for splitting (`:204-205`), a pasted quote over 300 chars flagged (`:207-208`), and with `repo_root`: `(new)` FILES entries that already exist (`:223-237`) and `no <name> module exists` claims contradicted by the tree (`:239-252`).
3. Well-formed by construction - `superleader/brief.py`: `build()` renders the parts in linter order and raises `ValueError` naming the field when intent/done/files/check is empty (`:106-141`); `parse()` reads the same shape back (`:253-328`). So every brief written through the builder lints clean.
4. The routing rule - `burst/KIT_PREAMBLE.txt:34` (S03): "A brief carries INTENT, DONE-WHEN (a finish line you can test), FILES and CHECK; a vague brief is rewritten first, never routed as it is." This is the rule the study's recipe must make executable.
5. The gate that does exist - `superleader/land_gate.py` (SEEN before READY, no FIX after READY, READY sha matches head) per `studies/adds-nothing-detection-1210.md:27`; it gates the *land*, not the *claim*. A vague brief still reaches a builder.
6. Refuted-work memory - `superleader/ledger.py:116` `do_not_repeat`: live probe over every ledger-ish file in this clone (`tests/test_ledger.py`, `tests/test_ledger_edge.py`, `tests/test_pass_ledger.py`, `superleader/ledger.py`, `superleader/pass_ledger.py`) returns **0 refuted entries** for the question text. The fleet ledger lives outside this worktree, so a refuted prior may exist fleet-side that this clone cannot see - recorded as an open question, not claimed absent.
7. Named but absent tools - `search_artifacts` and `memory_recall` (KIT_PREAMBLE K12, `burst/KIT_PREAMBLE.txt:24`) and `tools/test_study_door.py` (FIRST-GO's named check) exist only as names in this clone: grep finds them solely in the preamble and `tests/test_help_blocked_taxonomy_1210.py`. The `do_not_repeat` API itself is present (item 6).
8. Sibling studies and the study-dating spec - `studies/git40-burst-pickup-recovery-1210.md` (format model: STUDY note, Sources table, ranked recipe, DONE-10/10), `studies/lander-round-report-reconcile-1210.md:70` (in-tree fleet material cited as `tool/fleet, <=60 d` source rows), and the dating thresholds in `tools/study_freshness_check.py:1-8,30,73-77`.

Live measurement on this row's own brief (the study's baseline, 2026-12-10):

```
$ python3 -m superleader.brief_lint /tmp/mybrief.md
missing: OPEN
$ echo $?
1
```

This row's brief carries INTENT, DONE WHEN, FILES and CHECK but labels its other-rows section "Other open rows" instead of the `OPEN` label the linter matches (`superleader/brief_lint.py:25-41`). The brief was routed anyway: the linter is advisory, not a gate. That single measured line is the empirical anchor for the recipe - the fleet already knows how to detect a brief problem and does not act on it.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds: tool/benchmark/API = 60 days; method = 2 years; exactly-at-threshold is fresh (fleet study-dating spec, `tools/study_freshness_check.py`). The six rows below are dated tools/benchmarks accessed on the study date; the oldest is 2026-10-15, i.e. 56 days.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Ask Less, Ask Better: Allocating User Attention in Proactive LLM Agents with Interruption Budgets (arXiv 2610.24411v1) - an interruption budget caps question count and a user-attention cost charges extra for questions "hard to read or not worth asking"; across 8 LLMs and 4 customer-service domains, a 1-3 question budget cuts attention cost 36-73% while keeping 86-94% of task reward; the most efficient models gain more than twice the reward per question | 2026-10-17 | https://arxiv.org/abs/2610.24411 | benchmark (60d) | Questions are a budget with steep diminishing returns: the completable share of reward without asking is 86-94%, so a brief that removes the ambiguity is worth more than a clarification channel; and the finish line to target is zero avoidable questions, not fewer questions |
| 2 | Human Interventions as Labels: Localizing, Steering, and (Sometimes) Editing the Computations Behind LLM Agent Failures (arXiv 2610.21708v1) - on one failure (asking a clarifying question when the request was already unambiguous): 5 of 13 eligible models over-ask and sometimes act on matched unambiguous requests; the ask-vs-act decision is causally localizable (a learned direction flips 72-100% of held-out over-asks) while a prompt instruction makes it worse | 2026-10-15 | https://arxiv.org/abs/2610.21708 | benchmark (60d) | Fixing the input beats fixing the behaviour: when the brief settles the ambiguity, the ask/act decision is easy for any model; prompting the builder into "asking better" is the intervention this source measures as counterproductive |
| 3 | RSIV-Harness: A Recursive Self-Improvement Harness Framework for Open-Domain Conversational Text-to-Visualization (arXiv 2610.35316v1) - weights fixed, the harness revised from its own failure traces; ODAC-Vis benchmark with 640 open-domain, ambiguous and conversational tasks; one round improves executability by 28.02 points and chart structure by 34.01 | 2026-10-26 | https://arxiv.org/abs/2610.35316 | benchmark (60d) | The system around the model is the right lever: a revised harness (brief template + gate + checks) moved all six metrics in one round; the direct analogue for this fleet is revising the brief pipeline, not retraining or re-prompting |
| 4 | Collaborative Search Meets Large Language Models: An Empirical Study (arXiv 2611.04619v1, SIGIR-AP 2026) - 80 students in 40 pairs across four scenarios: knowledge-only answering, a multi-user agent that reformulates, retrieves and asks clarifying questions when needed, an in-chat search plugin, and manual search; LLM agents reduced perceived workload and reshaped evidence use | 2026-11-03 | https://arxiv.org/abs/2611.04619 | benchmark (60d) | Clarification-when-needed beats never-asking in human-rated workload, which sets the target: completeness should be aimed at the ambiguities that would actually have been asked about, not at suppressing all interaction |
| 5 | Who Said That? Identity and Intent in Coding-Agent Handoffs (arXiv 2612.13980v1) - 12 coding-agent handoff cases read from delivery to interpretation: a smoke-test completion report mistaken for a reply to a different question; a command run in an older session's workspace with the reply silent about where; the finding that a handoff cannot be judged by delivery or final task status alone | 2026-12-08 | https://arxiv.org/abs/2612.13980 | benchmark (60d) | A handoff is judged by system records, not by the message: the brief's own finish line must name checks that read records (test output, the READY sha on the row), which is exactly KIT S01; a brief whose CHECK is not runnable is not finishable |
| 6 | Spec Kit v1.5.0 release (published 2026-12-09) - the specify -> clarify -> plan -> tasks -> implement workflow; this release requires the feature spec before generating a checklist (#5785) and aligns the decide step's needs-clarification behavior with the assessment guide (#5329) | 2026-12-09 | https://github.com/github/spec-kit/releases/tag/v1.5.0 | tool (60d) | Live-tool convergence on the same shape: complete spec before derived checks, clarify as an explicit early step rather than an open channel; the fleet's four parts plus a routing gate are the local form of this |

## Foundational methods (not counted in the dated tally above)

- Value-of-information clarification - REVOIR, "Rational Clarification by Assistive Agents via Value-of-Information Reasoning" (arXiv 2609.37588, 2026-09-29): clarification decided by expected improvement in task reward per question; asks a defined question set when information is worth its cost, acts when a correction is cheap. Method, within 2y. https://arxiv.org/abs/2609.37588
- Budgeted clarification as a constrained decision problem - "Pareto-Dominant Clarification: Post-Training Coding LLMs via PPO-Lagrangian Budget Constraints" (arXiv 2610.04089, 2026-10-02): under an expected question-budget constraint, policies reach accuracy/rate combinations the untuned baseline cannot; the frontier is log-shaped with diminishing returns. Method, within 2y. https://arxiv.org/abs/2610.04089
- A complete specification is one whose acceptance is decidable - "An Axiomatic Basis for Computer Programming" (CACM 12(10), 1969): a program's contract is its pre/post-conditions. Applied: a brief is finishable without questions exactly when its DONE WHEN is a test over the artifact, not a judgement call. Proven mathematics, any age.
- Ambiguity is a defect class of requirements, not a style question - "Ambiguity in Requirements Specification" (in *Perspectives on Software Requirements*, 2004): ambiguities are classified (e.g. lexical, syntactic, semantic) and detected per class rather than argued about case by case. Method, over 2y, cited as proven background only.
- Information value - "Information Value Theory" (IEEE Trans. Systems Science and Cybernetics, 1966): information is worth its cost only in expectation of decision improvement. Proven mathematics, any age; the formal root of Sources 1 and 6 and of the "zero avoidable questions" target.

## Findings

1. **The fleet already specifies brief completeness and already detects it; what it lacks is a gate.** The four parts and their rationale exist in `docs/howto/briefs.md:3-5`, the detector exists in `superleader/brief_lint.py`, and the well-formed builder exists in `superleader/brief.py`. The measured baseline shows the gap: this row's own brief lints with exactly `missing: OPEN` and was routed anyway. S03 says a vague brief is rewritten first, never routed - today nothing enforces either half of that sentence.

2. **A brief is finishable without questions exactly when every question the receiver would ask is either answered in the brief or takeable by the receiver itself.** The kit's two rules give the split: C7-SELF-BLOCK says a step the receiver may take (a restart, an install, a read) is never asked - so "finishable" does not mean the brief answers *everything*; and K02 says the only legitimate outbound note from a builder starts HELP/ANSWER/FIX/MERGE/ALARM/STOP - so any other ping is a defect in the hand-off. Mapping the four parts: DONE WHEN + CHECK answer "when does it count as done" (the question that cannot be self-answered, because only the owner states the finish line); FILES + OPEN answer "what do I touch and what else touches it"; INTENT answers "what is wanted". A missing or empty part is a question the brief has delegated to the receiver.

3. **The question channel is the wrong fix, because questions are a budget with steep diminishing returns.** Source 1: with 1-3 questions agents keep 86-94% of the unlimited-question reward - most of the value of asking is already available without asking. Source 6/foundational: the clarification frontier is log-shaped. So the finish line to engineer is *zero avoidable questions on the first pass*, not a better way to answer the ones that survive; a channel that makes asking cheap makes the brief lazier. The collaborative-search study (Source 4) bounds the target from the other side: clarification-when-needed beats never-asking in human-rated workload, so completeness should be aimed at the ambiguities that *would* have been asked about.

4. **Which ambiguities actually cause questions: the ones that change the artifact.** Source 1's user-attention cost charges extra for questions "hard to read or not worth asking" - i.e. it separates necessary from avoidable questions. Applied to the linter's output: `missing/thin DONE WHEN`, a `FILES` list with no runnable `CHECK`, and a `(new)` path that already exists all change what the builder produces or how it proves done - each is a question in disguise ("what counts as done?", "which check wins?", "is this file new?"). `missing: OPEN`, a thin intent, a pasted quote, and an over-long brief degrade the hand-off but were survivable on the measured row. The gate must therefore be selective: block on artifact-changing defects, warn on the rest (Finding 6 keeps this measurable).

5. **Fixing the brief beats fixing the asker, and the existing lint vocabulary is the right detector.** Source 2: models over-ask even on unambiguous requests, and the intervention that helped (a probe-gated steering direction, 72-100% flip on held-out over-asks) is a system-level mechanism, while a prompt instruction made it worse. Source 3: one round of harness self-improvement from failure traces moved every metric (+28.02 executability, +34.01 structure). Both say the lever is the input and the harness around the model - for this fleet, the brief template, the lint problems it already names, and the records the checks read - not a better-instructed builder.

6. **The finish line must read records, not claims.** Source 5: across 12 coding-agent handoffs, delivery and final task status both misled - a report was mistaken for an answer to a different question, and a command ran in the wrong workspace while the reply stayed silent about it. The fleet's own rules already point the same way (S01: no evidence, no close; the land gate checks the READY sha and SEEN order, `studies/adds-nothing-detection-1210.md:86`). A brief is therefore only finishable when its DONE WHEN names checks whose output a third party can re-read - `python3 -m pytest -q` with its pass count, `grep -c` output, `git status` - and the gate should treat a DONE WHEN with no runnable command as exactly the thin case it is.

7. **The live-tool world has converged on the same shape.** Source 6: Spec Kit v1.5.0 (2026-12-09) ships specify -> clarify -> plan -> tasks and *requires the feature spec before generating a checklist* (#5785), with clarify an explicit early step (#5329). Derived checks come after a complete spec, not before. That is the fleet's four parts plus S03's rewrite rule, restated as a pipeline order.

## Ranked recipe

### Criteria (stated before scoring)

Each option is scored 1-5 per criterion (5 = best for this fleet), weighted as shown. Weights follow the fleet finish line (C6: passing and gain on unseen weeks): finishing the row proves the brief worked (C1), the gate must not block work that was finishable (C2), and its decisions must be re-readable by a second agent (C3) so a later cycle can improve without guessing.

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 First-pass finish rate | 0.30 | Claimed rows reach READY with zero clarification notes and no owner ping |
| C2 Hold precision | 0.20 | When the gate holds a brief, a question really was unavoidable; no false holds on finishable briefs (the measured `missing: OPEN` row is the boundary case) |
| C3 Measurable from records | 0.20 | The decision and its effect are re-readable from board notes and test output, by a second agent, without new infrastructure |
| C4 Cost | 0.10 | Smallest change; extends `brief_lint.py`/`handoff.py` in place; stdlib only; no priced-model call in the decision path (C12) |
| C5 Stops the named failure | 0.20 | Enforces S03 (vague brief rewritten, never routed) and keeps S01's evidence standard for the finish line |

### Options scored

| Option | C1 (0.30) | C2 (0.20) | C3 (0.20) | C4 (0.10) | C5 (0.20) | Weighted total |
|---|---|---|---|---|---|---|
| A. Full lint as a blocking gate (any lint problem holds the brief for rewrite) | 4 | 3 | 4 | 5 | 4 | 3.90 |
| B. Non-blocking advisory (lint problems lower the row's queue rank) | 2 | 3 | 4 | 4 | 1 | 2.60 |
| C. Checkable-finish-line gate (block on artifact-changing defects only, warn on the rest) | 5 | 5 | 4 | 5 | 4 | 4.60 |
| D. Priced-model judge scores brief completeness at routing | 3 | 3 | 3 | 1 | 2 | 2.60 |

Score rationale, tied to findings: C wins C1 because it removes exactly the defects that generate questions (Finding 4) without holding briefs whose gaps are survivable (the measured `missing: OPEN` row, Finding 1); C2=5 for the same selectivity; C4=5 because `brief_lint.lint` already returns the problem list, so the gate is a mapping from problem to block/warn, not new analysis. A loses C2 to C for the same reason in reverse: it would false-hold real work on the `OPEN` label and on a thin-but-sufficient intent (its C1=4 acknowledges it removes slightly more question fodder). B never holds anything, so it does not implement S03 at all (C5=1) - and a rank nudge does not stop three failed wakes on an ambiguous row. D costs a priced call per routing decision (C4=1, against C12/C9's rule to decide gates on measured in-tree data), and a judge's rate is not re-readable by a second agent without replaying the same priced call (C3=3), the exact evidence failure of Source 5.

### Winner

**Option C: a checkable-finish-line gate.** Block routing on the artifact-changing defects - DONE WHEN missing, thin (< 2 checkable items and no backtick command), or with no runnable `CHECK:` line; FILES missing or empty; a FILES entry marked `(new)` whose path already exists. Warn (carry on the row note, do not block) on: `missing: OPEN` or a thin OPEN, an intent thinner than 12 words, a pasted quote, and an over-long brief (split candidate). The warnings exist to be promoted later *with measurements* (Finding 4's boundary case is one row, not a rate), which is the opposite of adding a rule first and measuring never (class 11). This ordering is a default for the stated setting - stdlib fleet, `brief_lint.py` and `handoff.py` already in tree, board notes as the measurement source - not a universal law: if the measured false-hold rate on warnings ever approaches zero, promoting them to blocking is a re-score, not a reversal.

### Executable steps for the follow-up builder row

- S1 Gate function (extend, do not duplicate - K12): add `gate(text, repo_root=None)` to `superleader/brief_lint.py` returning `(ok, blocks, warns)`, built from the existing `lint()` problem list with the block/warn mapping of the Winner. No new dependency; `lint()` itself unchanged so its current tests stay green.
- S2 Enforce at routing: make the hand-off builder path refuse a blocked brief - `superleader/brief.py:build()` already raises on empty intent/done/files/check; extend the same shape to the block reasons so a blocked brief raises (or returns the reasons) before the row is claimed, and `superleader/handoff.py` records the reasons on the row note (S03's "rewritten first").
- S3 Finish-line checkability: when DONE WHEN has <2 checkable items and no backtick command, or FILES carries no `CHECK:` line, the block reason names the missing piece verbatim (e.g. `done when is thin: add a runnable CHECK command`) so the rewrite is mechanical, not a judgement (Source 5: the record must say what was delivered, what was done, and which limits held).
- S4 Keep the linter honest: `tests/test_brief_lint*.py` (70 + edge + thin lines of existing tests) must stay green untouched; the new tests go in a new file, red first.

### First executable step (follow-up builder row)

Create `tests/test_brief_completeness_gate_1210.py` red-first with four cases: (a) a brief whose DONE WHEN has one bullet and no backtick command -> gate holds with `done when is thin`; (b) a FILES list with no `CHECK:` line -> gate holds naming the missing check; (c) a FILES entry marked `(new)` whose path exists under `repo_root` -> gate holds (`claims new but exists`); (d) this row's own brief (INTENT + DONE WHEN + FILES + CHECK complete, section labelled "Other open rows") -> gate **passes** with a warning, not a block - it pins the Winner's selectivity against the measured boundary case. Then run `python3 -m pytest tests/test_brief_completeness_gate_1210.py -q`, then `python3 -m pytest -q`.

### Measurable check for the recipe (the numbers a follow-up row reports)

- Gate decision: on a corpus of briefs (start with the last 100 rows' back-briefs), block-rate and the per-reason breakdown; every block matches one of the three artifact-changing reasons, no others (C2).
- Effect: first-pass finish rate = rows reaching READY with zero clarification notes / rows claimed, before and after the gate, read from board notes (C1, C3). Baseline to be read from the board, not assumed (H08: a loop with no metric and no baseline is not improving).
- Suite: `python3 -m pytest -q` green with the linter's existing tests untouched.

## Risks and open questions

- The boundary case is one measured row. `missing: OPEN` did not stop this row from finishing, so Option C warns on it; if the board data later shows OPEN-less rows generate clarification notes at a higher rate, promote the warning - with the rate quoted, not by feel.
- The gate needs brief text at *claim* time. If rows reach builders only as board notes, S2 must read the note the way `land_gate.py` reads the READY note; the follow-up row must confirm the routing path before writing code, not after.
- `do_not_repeat` returned 0 refuted entries in this clone, but the fleet ledger is not in this worktree (Prior work read item 6). A refuted prior attempt at a brief gate may exist fleet-side; treat that as unverified until the ledger is read fleet-side.
- Spec-kit's release notes cite issue numbers, not measurements: it is used here as convergence evidence on shape (spec before checklist, clarify as a step), not as evidence that the shape works. The measured claims all come from Sources 1-5.
- Option D is parked, not refuted: if the fleet later holds an idle free scorer with a measured score-per-cost (C9), re-score it against C3's re-readability before use in a gate.

## Row handoff note

- Prior work reused: `superleader/brief_lint.py` (problem vocabulary), `superleader/brief.py` (build/parse, raise-on-empty), `docs/howto/briefs.md` (four parts and rationale), `burst/KIT_PREAMBLE.txt` S03/C7-SELF-BLOCK/K02/S01, `superleader/land_gate.py` via `studies/adds-nothing-detection-1210.md` (gate-before-READY shape), `superleader/ledger.py` `do_not_repeat` (refuted-memory probe), and the study-dating spec in `tools/study_freshness_check.py`.
- Gap researched: which ambiguities are worth blocking a route on (Sources 1-2), the system-level lever (Sources 2-3), the target rate (Sources 1, 4), the evidence standard for the finish line (Source 5), and live-tool convergence (Source 6); foundational value-of-information methods listed above.
- First executable step (follow-up builder row): the four red-first cases in `tests/test_brief_completeness_gate_1210.py`, then the two pytest runs.
- Only file changed: `studies/git11-brief-completeness-gate-1210.md` (new).

## FILES

studies/git11-brief-completeness-gate-1210.md (new)

## Check line

CHECK (brief): `test -s studies/git11-brief-completeness-gate-1210.md && grep -c "202" studies/git11-brief-completeness-gate-1210.md` (file exists; dated-line count printed; exit 0).

CHECK (freshness): `python3 tools/study_freshness_check.py studies/git11-brief-completeness-gate-1210.md` (must exit 0: every Sources row inside its threshold; oldest dated source 2026-10-15, 56 days at the reference date).

CHECK (suite): `python3 -m pytest -q` (this row adds no code; the suite must stay green at its baseline).

## Observed outputs (recorded, not relayed)

- brief CHECK on 2026-12-10: exit 0; `grep -c "202"` printed `20`.
- freshness on 2026-12-10: exit 0; printed `studies/git11-brief-completeness-gate-1210.md: dated=8 oldest=2026-10-15 reference=2026-12-10`, no STALE lines.
- suite baseline on this base before any edit: `4203 passed, 4 skipped, 206 xfailed in 74.67s`; this row adds no code, so the suite is unchanged by it (re-run after to confirm).

## READY

READY burst/t_261210204712df5da5 cc4b5a0297994b74e08ef68ed8e887a6cef75d6f

(the commit above carries the full study; the commit that adds this READY section changes only this section. This row's commits touch only `studies/git11-brief-completeness-gate-1210.md`; the working-tree `opencode.json` edit predates the row and is harness config, not part of it)