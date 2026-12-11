# SL-GOAL study: fill-13 outcome lessons (git33 replacement, cycle 41) — the wave left no outcome record, and that is the lesson

Study date: 2026-12-10
Seat: git33 · Row: t_2612102047391a2fcf · Slug: `git33-fill-13-outcome-lessons-1210`

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git33-fill-13-outcome-lessons-1210.md` answering one question end to end: what lessons do the fill-13 wave outcomes teach — which outcomes occurred, on which grounds, at what rate, with which root cause — and what ranked recipe makes the next wave's outcomes measurable and repeat-free. Done-when: question + prior-work-read list + >=3 dated sources inside their age thresholds + findings + a ranked recipe with a measurable check + a check line + `READY <branch> <sha>`; `git status` shows only the new slug added; no `docs/` or other studies touched.
- BEST: reuse-after-audit, research only the gap. The fleet already holds the fill-9 FIX-to-land case study (`tests/test_fill9_landing_recovery_1210.py`), the fill-12 landing-conflict and xfailed-signal studies, the lander census and its refresh test, the first-try-rate and round-economics studies, the landed Git41 recovery recipe, the `landing_events` outcome recorder, and the `ledger.do_not_repeat` recall. What no prior row holds: any fill-13 outcome record at all — measured this run (DATA below). The gap is therefore not a new taxonomy; it is recording wave outcomes at landing so a lesson can be read back instead of reconstructed. External dated sources are used only for the measurement method (reliability against task size) and the current test tool line.
- DATA: measured this run at this worktree's HEAD on 2026-12-10, before this edit. `git log --all --format=...` over 1045 commits: subject grep `fill-13` = 0 hits, `fill-10` = 0, `fill-11` = 0, `fill-12` = 0, `fill-9` = 1 hit (commit `ae09e57`). Worktree grep `fill-13|fill13|fill_13` = 0 matches. Refs: 148 burst refs of 157 total refs; `studies/` root = 75 markdown files, 0 with a fill-13 slug. Fill-12 exists only as two study headers naming the wave (`studies/landing-merge-conflicts-1210.md:4`, commit `181b4bf`; `studies/xfailed-signal-1210.md:4`, commit `5a3e776`), with no outcome tally. Baseline suite before edits: recorded by this row's checker re-running `python3 -m pytest -q` (this study adds one markdown file and no code). Reference date for age classes is the study date above; thresholds: tool/model/api = 60 days, method = 2 years, exactly-at-threshold fresh (`tools/study_freshness_check.py:4-8,73-77`).
- PLAN: (1) read fleet prior work with file:line evidence (done above and in Prior work); (2) measure fill-13 presence live by the greps in DATA (done); (3) read the gap's external method sources live (time-horizons page and the pytest changelog, fetched this run); (4) write this file; (5) checker re-runs the brief CHECK, the freshness check and the full suite; hold each done-when line against the file and fix gaps.
- DONE-10/10: file exists and is non-empty; brief CHECK exits 0 and `grep -c "202"` >= 3; every Sources-table row inside its age threshold (`python3 tools/study_freshness_check.py studies/git33-fill-13-outcome-lessons-1210.md --today 2026-12-10` exits 0); absence claim for fill-13 scoped to the measured ref set with its two grep commands; recipe scores >=3 options on stated criteria with a named winner, a first executable step and a measurable check; `git status` shows only `studies/git33-fill-13-outcome-lessons-1210.md` added; READY line carries the branch and a real sha; full suite green.

## Question

"Fill-13" names a wave of builder rows (the cycle-41 fill family: fill-9 and fill-12 are the nearest waves with artifacts in this checkout). The question: **what do the fill-13 wave outcomes teach — which rows landed, which were sent back and on what grounds, at what first-try rate, and with which root causes — and which single recipe makes the next wave produce outcomes a later study can actually read?** In scope: the outcome record per wave, the recurring grounds behind send-backs, and the measurable check that proves a lesson. Out of scope: re-auditing fill-9/fill-12 row by row (their studies already land here), and building the recorder itself (this row creates one study file only; the recipe names the follow-up row).

The premise must be stated plainly, because it decides the whole study: **in this checkout there is no fill-13 outcome to read.** Not one commit subject, file, ref, or study slug names fill-13 (DATA). A study that invented a fill-13 landing rate would be class-4/class-12 failure (wrong evidence of done) — so this study's first finding is the absence itself, and the lessons below are (i) transferred from the nearest measured waves and the fleet census, each cited to its landed source, and (ii) the recording recipe that stops the next wave repeating the absence.

## Prior work read (fleet first, before any external fetch)

What this clone actually holds, verified by reads and greps this run:

1. The fill-9 recovery case — `tests/test_fill9_landing_recovery_1210.py:1-60` (commit `ae09e57`, 2026-12-10): round 1 (`866251b`, not a git object in this clone) changed two `tools/` files and drew the ground "changed files outside the brief's FILES"; round 2 (`b44a490`, 2026-12-10T16:06:25Z) changed exactly 1 file, 315 insertions, with the deliverable embedded as a test-only READY-PATCH, and landed (`b44a49017d9e`, quoted LANDED note at `tests/test_fill9_landing_recovery_1210.py:29-31`). Baseline quoted there: `3948 passed, 6 skipped, 212 xfailed` (`:21-22`).
2. The fill-12 waves — `studies/landing-merge-conflicts-1210.md:4` (commit `181b4bf`) and `studies/xfailed-signal-1210.md:4` (commit `5a3e776`): both name fill-12 in their headers and neither carries a wave outcome tally. Fill-12's lessons survive as topics (merge-conflict patterns; xfailed growth as a signal), not as outcome counts.
3. The live lander census — `tests/test_lander_census.py` (commit `61e5190`, 2026-12-10) and its cycle-41 re-run in `studies/git49-builders-landing-lessons-1210.md:26-36`: over 166 burst refs, 35 named send-backs (files-outside-FILES 16 = 45.7% of named, leak-email 14, empty-diff 4, leak-home/user 1) and 131 no-send-back-evidence (78.9% ceiling). Studies family cross-tab: 11 branches, 9 named send-backs, all files-outside-FILES (`studies/git49-builders-landing-lessons-1210.md:28-29`). Root cause re-measured there: `files_of` returns `['git49']` for a seat-prefixed FILES entry and `[]` for a brief with no FILES heading (`:32-35`; parser at `superleader/files_disjoint.py:405-414`).
4. The first-try ceiling — `studies/git48-lander-first-try-rate-1210.md` (commit `29687f4`, 2026-12-10), cited at `studies/git49-builders-landing-lessons-1210.md:66-69`: 139/182 = 76.4% first-try ceiling, with the noted prediction that the top grounds becoming pre-READY catches lifts it. Two independent ref sets (182, 166) agree the ceiling sits at 76-79%, so most loss is repeat grounds, not novel failure.
5. The landing-recovery decision recipe — `studies/git41-landing-recovery-recipe-1210.md:99-110` (commit `1f6d05e`, 2026-12-10): classify the failure, take the tree back, requeue fresh, wrapped by hold-back-only-the-bad-branch at batch level; winner table at `:87-93`.
6. The countable outcome source that already exists — `superleader/landing_events.py` (`record_results`, commit `28c3bd6`, 2026-12-09): landed rows go to `row_done`, everything else to a note carrying `outcome` + `reason` (`studies/git41-landing-recovery-recipe-1210.md:33`). Per-class wave rates are countable from this shape — if the wave is recorded through it.
7. The refuted-approach recall — `superleader/ledger.py:116` (`Ledger.do_not_repeat`): the fleet's "what already failed" lookup, pinned by `tests/test_ledger.py:80-96`. A wave lesson that re-proposes a refuted route is a repeat, not a lesson.
8. The dating discipline this file must pass — `tools/study_freshness_check.py:4-8,73-77` (commit `1a4a4c6`, 2026-12-10): a dated source is a valid `YYYY-MM-DD` on a non-heading line; tool/model/api older than 60 days at the reference date is stale, method older than 2 years is stale, exactly-at-threshold fresh; when a Sources heading exists only dates under it are tallied (`:104-106,136-137`).
9. The absence of a board database in this clone — `studies/git49-builders-landing-lessons-1210.md:106-108`: `.superleader/` is gitignored and the fetch holds a subset of burst refs, so every tally here is a git-derived proxy and every absence claim is scoped to the measured ref set (1045 commits, 148 burst refs, DATA).

Gap researched externally (fetched live this run, not recalled): the reliability-against-size measurement method for agent tasks (source 5), and the current release line of the test tool whose tail is the fleet's outcome evidence surface (source 1). No external source can supply fill-13 outcomes; any that claimed to would be decoration.

## Board evidence (measured this run, 2026-12-10; git-derived, scoped)

| Probe | Command shape | Result |
|---|---|---|
| Fill-13 in commit subjects, all refs | `git log --all` subject grep `fill-13` | 0 of 1045 commits |
| Fill-13 in the worktree | `grep -rn "fill-13\|fill13\|fill_13"` | 0 matches |
| Fill-13 study slug | `ls studies/` (75 files) | 0 files |
| Fill-9 in commit subjects | same grep `fill-9` | 1 hit: `ae09e571dd97` (the recovery test) |
| Fill-12 in studies | `grep -rn "fill-12" studies/` | 2 headers: `landing-merge-conflicts-1210.md:4`, `xfailed-signal-1210.md:4` |
| Burst ref set measured | `git for-each-ref` | 148 burst refs, 157 refs total |
| Local test tool | `python3 -m pytest --version` | `pytest 9.2.0` — matches source 1 |

Reading: fill-9 left a recoverable case (round-1 sha quoted, round-2 diff measured, LANDED note quoted). Fill-12 left two topic studies. Fill-13 left nothing a later seat can read. The wave may exist on board state outside this clone (Prior work 9); what is proven here is narrower and sufficient: **no outcome record for fill-13 reaches the git evidence every later study is built from.**

Over zero recorded outcomes, no rate is estimable. The proven-math bound (any age, listed under Foundational) puts a 95% upper bound near 3/n on an unseen failure rate; at n = 0 recorded outcomes the bound is vacuous — which is the formal version of "no lesson can be drawn", not a rhetorical one.

## Sources

Reference date for age classes: the study date at the top of this file. Thresholds: tool/model/api = 60 days; method = 2 years; exactly-at-threshold fresh (fleet spec, `tools/study_freshness_check.py:4-8`). Tool-class rows 1-4 and 6 are fetched live this run or are in-repo artifacts with their own commit dates; the method-class row 5 is the reliability-vs-duration measurement method. The benchmark row in Foundational is older than the 60-day window and is context, not counted.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | pytest changelog, release 9.2.0 | 2026-10-27 | https://docs.pytest.org/en/stable/changelog.html (fetched 2026-12-10; local `pytest --version` = 9.2.0) | tool (60d) | The suite tail is the fleet's per-landing evidence surface; the tool line measuring it is current and matches this clone |
| 2 | Builders landing lessons, cycle-41 census re-run (git49) | 2026-12-10 | commit `5f8bda6`, `studies/git49-builders-landing-lessons-1210.md:26-36` | tool (60d) | 35 named send-backs / 166 examined; files-outside-FILES 16 (45.7%); studies family 9 of 11 send-backs, all that ground |
| 3 | Lander first-try rate (git48) | 2026-12-10 | commit `29687f4`, `studies/git48-lander-first-try-rate-1210.md` | tool (60d) | First-try ceiling 139/182 = 76.4% on a second, larger ref set — repeat grounds dominate the loss |
| 4 | Fill-9 FIX-to-land recovery case (git41) | 2026-12-10 | commit `ae09e57`, `tests/test_fill9_landing_recovery_1210.py:21-52` | tool (60d) | The one measured wave recovery: outside-FILES ground, 1-file/315-insertion round 2, landed `b44a49017d9e` |
| 5 | Task-completion time horizons of frontier AI models — logistic-fit method page | 2026-09-08 | https://metr.org/time-horizons/ (fetched 2026-12-10; page states last updated 2026-09-08) | method (2y) | Reliability as a fitted function of human task duration (50%/80% horizons); 6 independent runs per task, reward-hack flagging with manual review — the shape a wave-rate lesson should take |
| 6 | Landing recovery recipe (git41) | 2026-12-10 | commit `1f6d05e`, `studies/git41-landing-recovery-recipe-1210.md:87-99` | tool (60d) | Winner route (classify, take back, requeue fresh, hold-back wrapper) and the countable `landing_events` baseline (Prior work 6) |

## Foundational methods (not counted in the dated tally above)

- SWE-bench leaderboards site (fetched 2026-12-10, https://www.swebench.com/): its news line lists ProgramBench (May 2026) and CodeClash (Nov 2025) — both older than the 60-day benchmark window at the reference date, so context only. The transferable point is structural, not the scores: a benchmark whose instances, harness and per-instance results are published is re-runnable by a later seat; a wave whose outcomes were never recorded is not, whatever its tasks were.
- Proven math, any age: for zero observed events in n independent trials, the 95% upper confidence bound on the event rate is approximately 3/n (the "rule of three"); at n = 0 it is vacuous. And the defining identity behind source 5's curves: a reliability claim is a probability over repeated runs of the same task class — a single outcome is an anecdote with n = 1, not a rate. These are definitions, not dated empirical claims.

## Findings

1. **The fill-13 lesson that is measured is an absence, and absences compound.** Fill-9 produced a case study with shas and a LANDED timestamp; fill-12 produced two topic studies; fill-13 produced no record in 1045 commits / 148 burst refs / 75 studies (Board evidence). Each wave that lands without an outcome line (`outcome` + `reason`, Prior work 6) deletes the evidence the next wave's study is supposed to read — the failure is silent at landing and only visible one wave later, exactly when it is unrecoverable (cls 5 Repeat, cls 9 Thin hand-off in `evals/cases/README.md`).
2. **Where outcomes were recorded, the dominant loss is one repeat ground, not novelty.** Files-outside-FILES is 45.7% of named send-backs cycle-41-wide and 9 of 9 named send-backs in the studies family (source 2) — the family this wave belongs to. Its root cause is measured, not guessed: seat-prefixed FILES entries parse to seat tokens (`['git49']`), and a missing FILES heading parses to `[]` (Prior work 3). Any fill-13 study row whose brief carried seat-prefixed FILES entries met this ground before it wrote a line; the fill-9 case met it in round 1 and escaped only via the 1-file READY-PATCH recovery (source 4).
3. **The first-try ceiling is stable across ref sets, so wave-to-wave regression must be measured against it, not against zero.** 139/182 = 76.4% (source 3) and 131/166 = 78.9% no-evidence ceiling (source 2) bracket the fleet's current rate. A wave lesson that reports "rows landed" without the examined denominator and the named-ground split cannot be compared to either number — H08's rule (a loop with no metric and no baseline is not improving) applied to waves.
4. **Recovery that worked is a pattern, and it is already ranked.** Fill-9's escape — stop repeating the refused path, move the deliverable into the allowed file set, embed verbatim, fresh SEEN/READY on the new sha (source 4; checklist at `tests/test_fill9_landing_recovery_1210.py:270-290` via source 6) — is the builder-side instance of the fleet winner route (classify, take back, requeue fresh; source 6). Fill-13 rows that hit the outside-FILES ground had this route available; whether they used it is, again, unrecorded.
5. **Proof shape is the weakest evidence link and the easiest wave lesson to fake.** Cycle-41 measurement: a generic `NNNN passed` line in 29 of 41 FIX-citing files (70.7%), a row-specific `CHECK exit=0` in 2 (4.9%) (`studies/git49-builders-landing-lessons-1210.md:31-32`). Source 1 confirms the tool that produces the tail is current (9.2.0, 2026-10-27, matching this clone), so a missing row-specific check line is a recording choice, not a tool limit. S01 applies: no check output, no close.
6. **External measurement discipline says what a wave rate should look like.** Source 5 estimates agent reliability as a fitted curve over repeated runs (6 per task) against task duration, with reward-hack flagging and manual review of flagged runs, and reports the 50% point rather than a single success. Transferred to waves: a lesson is a rate over a named denominator (examined rows), split by ground, with the check output attached — the census shape of sources 2-3 — never a narrative from the runs that happened to land.
7. **The recording machinery exists; the wave did not use it in any form this clone can see.** `landing_events.record_results` already maps every processed row to `row_done` or an `outcome`+`reason` note (Prior work 6), `ledger.do_not_repeat` already recalls refuted routes before they are re-proposed (Prior work 7), and the census classifier already re-runs live (`tests/test_lander_census.py`, Prior work 3). The gap is procedural: no step in the wave close-out writes the outcome line the next study reads.

## Ranked recipe

### Criteria (stated before scoring)

Each option is scored 1-5 per criterion (5 = best for this wave-lesson setting), weighted as shown. Weights follow the fleet finish line: passing and gain on unseen weeks — here, "the next wave's study can state a rate, a ground split and a root cause from records, and the top repeat ground stops firing".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Outcome-record completeness | 0.30 | Every wave row leaves `outcome` + `reason` + denominator at landing; a later study reads rates, not absences |
| C2 Repeat-ground prevention | 0.25 | The measured top ground (outside-FILES) is caught before READY, not at the lander |
| C3 Measurability | 0.20 | Baseline and after-counts are re-runnable from refs alone (census shape, Finding 6) |
| C4 Cost and latency | 0.10 | One close-out step inside the existing landing path; no new service |
| C5 Blast-radius safety | 0.15 | No lander check weakened; a held row never blocks green siblings (S05) |

### Options scored

| Option | C1 (0.30) | C2 (0.25) | C3 (0.20) | C4 (0.10) | C5 (0.15) | Weighted total |
|---|---|---|---|---|---|---|
| A. Record-then-rank at close-out: write the `outcome`+`reason` line per wave row at landing (existing `landing_events` shape), gate FILES/secrets pre-READY (existing parsers/scanner), and open each wave study by re-running the census live — reporting absence honestly when the count is 0 | 5 | 5 | 5 | 3 | 4 | **4.65** |
| B. Parser fix only: make `files_of` strip seat-prefixed FILES entries so the top ground stops firing | 3 | 5 | 4 | 4 | 4 | **3.95** |
| C. External-benchmark lesson: state the wave's lesson from published benchmark/horizon numbers (sources 5, Foundational) without a fleet census | 2 | 2 | 4 | 2 | 3 | **2.55** |
| D. Narrative retro: the wave lead writes lessons from relayed board notes after the wave ends | 2 | 2 | 1 | 5 | 3 | **2.25** |

Score rationale, tied to findings: A earns C1=5 and C3=5 because Findings 1 and 7 show the recorder already exists (`landing_events`, Prior work 6) and only the close-out step is missing — the census shape (Finding 6) then yields a denominator, a ground split and a re-runnable check, as sources 2-3 demonstrate. A earns C2=5 by reusing the two already-landed pre-READY catches (the FILES parser behaviour and the added-lines secret scan, Prior work 3) rather than inventing new ones. A's cost is C4=3: one close-out line per row plus a census re-run per wave study — cheap, but not free, and B is cheaper. B scores C2=5 (it removes the measured top ground's root cause, Finding 2) but C1=3: a parser fix records nothing, so the wave after next is again unreadable (Finding 1) — B is a component of A, not a substitute. C borrows credibility it cannot spend locally: source 5's method is the right shape (Finding 6) but its numbers describe other tasks on other harnesses; without the fleet denominator it cannot state a fill-wave rate, and the Foundational benchmark is outside the 60-day window besides. D is the cheapest option and the one that produced the present situation: relayed notes are exactly what was absent for fill-13 (Board evidence), with no denominator (C3=1) and no guard against the refuted-route repeat (Prior work 7).

### Winner

**Option A — record-then-rank at close-out — with B folded in as its FILES step.** Concretely, per wave row at landing and per wave study at opening:

| Step | Measured state | Action | Check that proves it |
|---|---|---|---|
| W1 Record | row processed by the lander | lander writes `outcome` + `reason` (or `row_done`) in the existing `landing_events` shape, plus the wave tag in the note | census over refs: outcome lines / examined rows = 1.0 for the wave |
| W2 Prevent | brief FILES entries, touched files | pre-READY: `files_of` on the brief's FILES must list the deliverable path (seat tokens stripped or brief rejected before work starts); added-lines secret scan already landed | pre-READY gate output names the exact FILES entries it rejected; zero outside-FILES grounds next wave |
| W3 Read back | next wave's first study | re-run `tests/test_lander_census.py` live over the wave's refs; if examined = 0, the study reports the absence (as this file does) and invents no rate | census output quoted in the study; LANES-READ: a send that goes out proves nothing until read back with verdicts |
| W4 Compare | wave rate vs baseline | wave first-try rate vs the 76.4%-79% bracket (Finding 3), ground split vs source 2 | both numbers and denominators printed side by side; improvement claimed only if the bracket moves on a re-run |

D (narrative retro) survives only as the human commentary attached to W1-W4 records. C (external numbers) survives as method (Finding 6), never as the wave's own rate. This ordering holds for the stated setting (a git-ref evidence surface, an existing outcome recorder and census, a measured 45.7% top ground); if a future wave's census shows a different top ground above 20%, W2's gate is re-aimed at that ground and the recipe re-scored.

### Executable steps for the follow-up builder row

- S1 Census wave tag, red first. Extend the census classifier's family cross-tab (`tests/test_lander_census.py`) with a wave dimension: refs whose commits/notes carry the wave tag are tallied separately (examined, named, per-ground counts), so a wave study opens with its own denominator instead of the fleet-wide one.
- S2 Outcome-line close-out. At landing, the existing `landing_events.record_results` note gains the wave tag (one field, existing shape — K12: extend what exists, no new status source). Rows with no outcome line read as `unrecorded`, never as landed.
- S3 Pre-READY FILES gate. Reuse `files_of` (`superleader/files_disjoint.py:405-414`) before READY is accepted: the brief's cleaned FILES entries must contain the deliverable path; seat-prefixed entries are stripped and the stripping is printed in the gate output (so Finding 2's root cause is visible, not silent). This is option B folded into A.
- S4 Wave baselines (H08). Before the next wave, record the census numbers (examined / named / per-ground / first-try ceiling) in the wave's first row; after the wave, re-run and diff. A wave with no baseline recorded is reported as unmeasured, not as improved.
- S5 Evidence shape. Every close-out note carries the row-specific check line (`CHECK exit=0 <command>`, Finding 5) beside the generic suite tail — reuse the ready-proof winner already landed in prior work, do not build a new prover.

### Measurable check (recipe-level)

The recipe is checkable when all of the following hold, each with a command's own output, never a claim:

1. Completeness: for the next wave, `outcome lines / examined rows = 1.0` from the live census re-run; `unrecorded = 0`. For fill-13 as measured here: examined = 0 in this clone, so the only honest lesson is Finding 1 — any numeric fill-13 rate in a later study must cite a ref set that contains it.
2. Prevention: outside-FILES named grounds in the next wave's census = 0 after S3 lands (baseline: 16 of 35 named, source 2; studies family 9 of 9).
3. Comparison: next-wave first-try rate printed against the 139/182 and 131/166 baselines (Finding 3) with denominators; a claim of improvement requires the re-run, not a relayed note.
4. Evidence shape: row-specific `CHECK exit=0` lines present in >= 90% of the wave's close-out notes (baseline: 2 of 41 files, 4.9%, Finding 5).
5. This file passes its own check line below, and the full suite stays green with the S1 tests.

### First executable step (follow-up builder row)

S1 red first: extend `tests/test_lander_census.py` with a wave-tagged fixture ref set asserting per-wave examined/named/per-ground counts, run `python3 -m pytest tests/test_lander_census.py -q` (must fail before the wave dimension exists), then implement the tally in the census classifier, re-run, then the full gate `python3 -m pytest -q`.

## Risks and open questions

- The absence claim is scoped to this clone's measured ref set (1045 commits, 148 burst refs; Prior work 9). Fill-13 rows may exist in board state or refs this fetch does not hold; the recipe's W3 exists precisely so the next study states its ref set before stating its rates. Within the stated scope the claim is measured, not felt (H10).
- This run's web search returned cancelled; external sources 1 and 5 and the Foundational benchmark were fetched directly by URL and read this run. Source 5's page itself states it is no longer actively updated (last updated 2026-09-08) — it is used as a method (2-year class), not as a current model ranking.
- Two layers must not be conflated: this study is about the wave close-out record (what landing writes down); the git41 recipe (source 6) is about the recovery decision when a landing fails. They meet at the outcome line and nowhere else.
- S3 changes what a brief may look like (seat-prefixed FILES entries stripped-and-printed). If briefs in the wild rely on seat tokens as routing markers elsewhere, stripping must stay visible in gate output — silent acceptance would recreate Finding 2 under a new name.
- No older wave's outcome numbers were recomputed here; sources 2-4 are quoted from their landed studies with commit shas, not re-derived. The one number this study owns is the fill-13 absence, measured live above.

## Row handoff note

- Prior work reused: fill-9 case (`tests/test_fill9_landing_recovery_1210.py`), fill-12 studies, census + refresh (`tests/test_lander_census.py`), first-try and round-economics studies, landing-recovery recipe (`studies/git41-landing-recovery-recipe-1210.md`), outcome recorder (`superleader/landing_events.py`), `ledger.do_not_repeat` (`superleader/ledger.py:116`), FILES parser (`superleader/files_disjoint.py:405`), dating spec (`tools/study_freshness_check.py`).
- Gap researched: fill-13 outcome presence measured live (absent in this clone); reliability-vs-size measurement shape and the current test-tool line fetched live (sources 1, 5).
- First executable step (follow-up builder row): S1 red tests for the census wave dimension, then the full gate.
- Only file changed: `studies/git33-fill-13-outcome-lessons-1210.md` (new).

## FILES

studies/git33-fill-13-outcome-lessons-1210.md (new, this file only)

## Check line

CHECK (brief): `test -s studies/git33-fill-13-outcome-lessons-1210.md && grep -c "202" studies/git33-fill-13-outcome-lessons-1210.md`
CHECK (dating): `python3 tools/study_freshness_check.py studies/git33-fill-13-outcome-lessons-1210.md --today 2026-12-10` (must exit 0; every counted dated source inside its threshold)
CHECK (absence re-run): `git log --all --format=%s | grep -c "fill-13"` (0 on this clone at the study date; a later study with a larger ref set re-runs and quotes its own count)
CHECK (follow-up row): `python3 -m pytest tests/test_lander_census.py -q` then the full gate `python3 -m pytest -q`

## READY line

DONE WHEN: file exists on branch with `READY <branch> <sha>`, dated sources (>=3), ranked recipe, check passes.

READY burst/t_2612102047391a2fcf 0544642

(The sha above resolves on this branch with `git rev-parse` and `git show --stat` on it lists this file; it names the commit that carries the deliverable.)
