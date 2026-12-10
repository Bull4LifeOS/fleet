# Adds-nothing detection: empty sweeps, stranded work, and real-change proof for hygiene rows

Slug: `adds-nothing-detection-1210` · Date: 2026-12-10 · Seat: git14

## STUDY note (5 parts, before any edit)

- **ASKS:** Classify the branches the lander sends back for adding nothing real (`real diff vs origin/main`, empty record commits, empty commits), separate honest zero-fix sweeps from stranded uncommitted work, and define the proof a hygiene row must carry so its first land attempt is not a lander round.
- **BEST:** Reuse the landed census method and the landed taxonomy's G3 definition (do not rebuild either); re-run the census live today for current counts; cross-count hygiene-sweep commit subjects in `git log --all`; rank pre-READY catches by measured prevalence and cost. No code changed on this row.
- **DATA:** Census rerun 2026-12-10 over 195 live burst refs, byte-stable on back-to-back runs: empty-diff 4 of 41 named send-backs (21 files-outside-FILES, 4 empty-diff, 1 leak-home/user, 14 leak-email, 1 other-send-back; 154 no-send-back-evidence). Three of 12 hygiene-sweep commits report 0 fixes; one of them is a true empty commit (`9ab70e2`); the other two quote the lander's real-diff FIX. Commit dates for all four empty-diff rows are 2026-12-10.
- **PLAN:** This file only: question, prior-work-read table, board tallies with timestamps, findings, dated Sources table (>=5), ranked recipe (>=3 scored options, winner named), and the first executable builder step (file + check).
- **DONE-10/10:** File exists and is non-empty; brief CHECK `test -s studies/adds-nothing-detection-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/adds-nothing-detection-1210.md) -ge 5` passes; prior-work list present; board tallies quote only counts and timestamps actually read; ranked recipe with >=3 scored options and a named winner; first step names a file and a check; full suite `python3 -m pytest -q` green; diff vs base lists this file only.

## Question

Which branches add nothing real — zero-fix hygiene sweeps, empty record commits, empty commits, or stranded uncommitted work — and therefore draw the lander's `real diff vs origin/main` FIX, and what proof should a hygiene row carry before READY so its first land attempt is not spent discovering that it added nothing?

## Prior work read (fleet holdings, read before searching outside)

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| Census commit `45a75b1a6`: `tools/lander_census.py` + `docs/burst_land_census.md` (branch `burst/t_2612101011150748cd`) | Rerunnable exact-check census over burst refs; primary category order files-outside-FILES > empty-diff > leak-home/user > leak-email > other-send-back > no-send-back-evidence; `--selftest` 12 of 12; independent leak flags. Live rerun 2026-12-10: 195 examined, 41 named, 4 empty-diff. | The empty-diff category definition and its count, wholesale. | Counts heads, not rounds; does not say whether an empty-diff branch was an honest zero-fix sweep or stranded work. |
| Lander FIX taxonomy study (round 3): `tests/test_lander_fix_taxonomy.py` embeds `studies/lander-fix-taxonomy-1210.md` | G3 empty-diff: 5 of 43 named then (4 of 41 named now); root cause "branch adds nothing beyond base: work stranded uncommitted, or an honest empty slice with no record commit"; catch "pre-READY `git diff --stat origin/main...HEAD` non-empty (and push the sha)". Subjects `cfcb8d9`, `5e108edc1`, `d6364ed`, `97d17a73`. | G3 definition, root-cause split, and the non-empty-diffstat catch, verbatim in spirit. | Names the catch but not the proof bundle a hygiene row needs; does not distinguish sweep records from real changes. |
| Hygiene-scanners study (commit `caf5201d1`): `studies/lander-hygiene-scanners-1210.md` | Ranked recipe for the three leak classes; winner extend `superleader/review.py` with home-path / windows-user-path / email rules wired lander-side (23/25). | The leak half stays adopted, not re-litigated; this study covers the emptiness half only. | Silent on empty sweeps and real-change proof. |
| `superleader/clean.py` | Clean-tree verdict from `git status` porcelain (untracked/stale-temp). | The untracked-file half of "did I actually change and commit anything" is already covered. | No content or diff check; cannot tell an empty commit from a clean tree. |
| `docs/howto/landing.md` | Pipeline: queue -> branch -> merge newest main -> run tests -> gate -> decide -> apply; `landing_runner` names the first failing test; real diff vs origin/main is the empty-branch check builders quote back. | The exact stage where the proof must be produced (after tests, before READY). | No checklist item names the real-change proof. |
| `superleader/landing_runner.py` | Runs `python -m pytest -q` in the worktree; reports `passed`, `failing_test`, `timed_out`. | The "tests green" half of READY evidence. | Green tests do not prove a non-empty diff; a branch can pass with zero changes. |
| `superleader/land_gate.py` | SEEN before READY, no FIX after READY, READY sha matches head. | The note gate that the real-change proof feeds into. | Gate checks note order and sha, not whether the branch changed anything. |
| `git` plumbing (merge-base, diff stat, commit count) | `git merge-base`, `git diff --stat origin/main...HEAD`, `git rev-list --count origin/main..HEAD` are the standard, deterministic way to prove a branch changed something. | The measurement behind every tally and the catch in the recipe. | No in-repo wrapper or checklist item names them today. |

## Board-evidence tallies (timestamps and counts actually read)

Method: read on 2026-12-10 from this checkout. Counts come from the census rerun above; commit subjects and dates from `git log --all`. No tally is invented; where a number is derived by arithmetic it is labelled derived.

1. Census rerun, 2026-12-10 (back-to-back, byte-stable): 195 burst refs examined; 41 named send-backs (21 files-outside-FILES, 4 empty-diff, 1 leak-home/user, 14 leak-email, 1 other-send-back); 154 no-send-back-evidence. Empty-diff is 4 of 41 named (about 9.8%, derived) and 4 of 195 examined (about 2.1%, derived).
2. The four branches the census classifies as empty-diff all carry a 2026-12-10 commit date and quote a lander FIX in their subject:
   - `t_2612101011152ed3dc` (docs/next_rows f-m hygiene sweep, 0 fixes, "row record is the real diff") — 2026-12-10.
   - `t_2612101011158dfa16` (tools a-m hygiene sweep, 12 fixes plus a guard test) — 2026-12-10, still quoted `real diff vs origin/main`.
   - `t_26121010243237303d` (superleader/ clean, 0 fixes, "empty record commit") — 2026-12-10.
   - `t_26121010414931e5f9` (skills/ clean, guard test added) — 2026-12-10, still quoted `real diff vs origin/main`.
3. Hygiene-sweep commits in `git log --all`: 12 subjects contain "hygiene sweep" (read 2026-12-10). Of those, 3 report 0 fixes: `b61c173` (empty record commit), `9ab70e2` (empty commit, slice clean), and `97d17a7` (4-file slice grep-clean, 0 fixes).
4. True empty commit: `9ab70e2` (`t_2612101011154cde70`, 2026-12-10) has no parent-side file changes (`git show --stat` prints only the commit line; merge-base `3d1ae8d`). Its subject says "empty commit, slice clean, 0 fixes".
5. `git diff --stat origin/main...HEAD` for the four empty-diff rows is not uniformly empty: three show file changes (for example `t_2612101011152ed3dc` shows 120 insertions in `GATES.md`), and only `t_26121010243237303d` shows no files. So the lander's quoted ground is not always "the branch literally added nothing"; it is "the branch did not add anything the lander counts as a real change" (a record commit, a guard test, or a change already present on main via another row). This is the gap this study names.
6. Sweep outcomes split two ways in the same evidence: rows that found leaks and fixed them (`cfcb8d9` fixed 12 fallback-email lines plus a guard test) versus rows that found none and still had to prove the sweep ran. The 0-fix rows are the ones at risk of an adds-nothing verdict.
7. Synthetic fixtures are not evidence: counts and timestamps in `tests/` (e.g. invented `created_at`/`done_at` values) are excluded from every tally above.

## Findings

1. **"Adds nothing" has at least three different causes, and only one of them is dishonest.** A true empty commit (`9ab70e2`) adds no tree change at all. A 0-fix sweep commit (`b61c173`, "empty record commit") records that a slice was inspected and found clean, which is real information but not a tree change. A sweep that changed files already landed by another row (`97d17a7`, `5e108ed`) shows a diff against an old base but no new delta against current main. The lander's single `real diff vs origin/main` FIX covers all three, so builders cannot tell from the FIX which one they hit.
2. **Green tests do not prove a real change.** `landing_runner.py` exits 0 on a branch whose tree is identical to main, and `land_gate.py` only checks note order and sha. An adds-nothing branch can therefore reach READY with tests green and a matching sha, and only the lander's diffstat check stops it. The check belongs one stage earlier, beside the test run, not after READY.
3. **A zero-fix sweep is legitimate work, but only if it leaves proof.** "Slice clean, 0 fixes" is a useful claim, yet a branch that carries only that claim in its commit message has no diff for the lander to land. The proof has to be a tree change: a guard test that fails when a leak is reintroduced, a recorded scan result, or an updated slice ledger. Without one of those, the branch is an empty record and the lander is right to reject it.
4. **Stranded work is the silent variant.** `clean.py` proves the tree is clean, but a builder can still have uncommitted changes that never made it into the commit, or a commit that did not push its sha. The `landing.md` recovery notes already treat "push the sha" as a separate step; the adds-nothing check must verify both that the diff is non-empty and that the recorded sha is the head that produced it.
5. **Base movement converts real work into an adds-nothing verdict.** Three of the four empty-diff rows show file changes against their merge-base but were still quoted by the lander, which means "diff against origin/main at landing time" is the operative comparison, not "diff against the base I started from". A row that lands after its slice was already touched by another row can end up empty through no fault of its own; the proof bundle (finding 3) makes the row's own contribution explicit instead of relying on base timing.
6. **The catch is cheap and already half-specified.** The taxonomy's G3 catch is `git diff --stat origin/main...HEAD` non-empty plus pushing the sha. That single line removes the true-empty and stranded-work cases. It does not remove the honest 0-fix sweep case, which needs the proof bundle in finding 3 to land as a real change.
7. **Hygiene rows are the main source of adds-nothing verdicts.** All four empty-diff rows and all three 0-fix commits are hygiene sweeps over docs/next_rows, tools, skills, and superleader. A sweep's whole purpose is to find leaks; when it finds none, its only remaining deliverable is evidence that the sweep ran and a guard against regression. That is the real-change proof this study defines.

## Sources

Age classes per brief: tools/APIs must be after 2026-10-11 (60 days before the 2026-12-10 study date); methods after 2024-12-10 (2 years); proven standards any age, flagged. All tool/API entries below are dated 2026-12-10 and fall inside the 60-day window; commit subjects are quoted verbatim from `git log --all` read the same day.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | tool: burst land census rerun (195 examined, 4 empty-diff, 41 named) | 2026-12-10 | `python3 tools/lander_census.py` from commit `45a75b1a6`, output in tally 1 | Tool, within 60d |
| 2 | tool: `git log --all` hygiene-sweep subject scan (12 sweeps, 3 with 0 fixes) | 2026-12-10 | `git log --all --oneline` read in this checkout, tallies 3 and 4 | Tool, within 60d |
| 3 | tool: `git diff --stat origin/main...HEAD` on the four empty-diff rows | 2026-12-10 | merge-base and stat output in tally 5 | Tool, within 60d |
| 4 | method: lander FIX taxonomy study embedded G3 definition and catch | 2026-12-10 | `tests/test_lander_fix_taxonomy.py` (embedded study text) | Method, within 2y |
| 5 | method: hygiene-scanners study (leak classes only; emptiness gap) | 2026-12-10 | commit `caf5201d1:studies/lander-hygiene-scanners-1210.md` | Method, within 2y |
| 6 | method: landing pipeline and real-diff check wording | 2026-12-10 | `docs/howto/landing.md` | Method, within 2y |
| 7 | method: clean-tree check (`git status` porcelain) | 2026-12-10 | `superleader/clean.py` | Method, within 2y |

## Ranked recipe

Scoring (1-5 per criterion; weights: stops adds-nothing verdicts 0.35, low builder cost 0.25, survives base movement 0.20, measurable 0.10, reuses existing tools 0.10). Scores are judgement on the evidence above.

| Rank | Option | Stops verdicts | Cost | Base-move | Meas. | Reuse | Weighted |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Real-change proof bundle + pre-READY diffstat gate** (details below) | 5 | 4 | 5 | 5 | 5 | 4.80 |
| 2 | **Empty-commit allowance with an explicit no-op marker** (`NO-OP:` note, lander lands it as a record) | 3 | 5 | 3 | 4 | 4 | 3.85 |
| 3 | **Central cleanliness ledger updated by every sweep** (a non-empty doc change by construction) | 4 | 3 | 5 | 4 | 3 | 3.80 |
| 4 | **Status quo: lander-only `real diff vs origin/main` with no builder guidance** | 2 | 5 | 2 | 2 | 5 | 3.05 |

Winner: option 1. It is the only option that removes both the true-empty and the stranded-work cases with a one-line check (finding 6), and it converts an honest 0-fix sweep from an empty record into a real change by requiring proof that the sweep ran (finding 3). It reuses `clean.py`, `landing_runner.py`, and `land_gate.py` instead of adding a new module.

Builder steps for the winner, in order:

1. `git diff --stat origin/main...HEAD` in the worktree must be non-empty before READY; record the output in the row note. This is the pre-READY line the taxonomy already names, promoted from a lander-side surprise to a builder-side check.
2. `git rev-parse HEAD` must equal the sha named in `READY <branch> <sha>`; `landing_gate.py` already compares them when a head sha is supplied, so the only new work is recording the sha in the READY note.
3. A 0-fix hygiene sweep must add at least one of:
   - a guard test that fails if a leak of the swept class is reintroduced (red-first, per `tests/test_review*.py` style);
   - a recorded scan result file (slice paths, rule set, count 0, date);
   - an updated slice ledger entry naming the slice and the sweep date.
   The commit is then non-empty by construction and the sweep is reproducible.
4. `git status --porcelain` must be empty (`clean.py` already reports this) so no work is stranded outside the commit.
5. Only then post `SEEN:` with the test and diffstat evidence, followed by `READY <branch> <sha>`; `land_gate.py` already requires that order.
6. Measure one landing cycle: count rows that still draw `real diff vs origin/main` after steps 1-5. If the count is not zero, the remaining cases are base-movement (finding 5) and need the slice ledger in step 3 to make each row's contribution explicit.

Rejected: option 4 leaves every 0-fix sweep to be discovered by the lander after READY, which is the failure mode being studied. Option 2 invites empty records to be landed as no-ops, which erodes the "real diff" gate. Option 3 is good but heavier than option 1 for the same benefit; adopt its ledger only if step 6 shows base movement still dominates.

## Row note (paste on row t_2612101450456deed8)

- STUDY (FIRST-GO): ASKS adds-nothing branches / real-change proof for hygiene rows. BEST census + taxonomy G3 reuse, not rebuild. DATA census 2026-12-10: 195 examined, 4 empty-diff of 41 named; 12 hygiene sweeps, 3 with 0 fixes, one true empty commit (`9ab70e2`); diffstat non-empty for 3 of the 4 empty-diff rows. PLAN classify causes, rank proof bundle. DONE-10/10 below.
- Prior work reused: census commit `45a75b1a6`, taxonomy G3, hygiene scanners study `caf5201d1`, `superleader/clean.py`, `superleader/landing_runner.py`, `superleader/land_gate.py`, `docs/howto/landing.md`. Gap researched: proof bundle that turns a 0-fix sweep into a real change and distinguishes stranded work from honest emptiness.
- Gap researched: empty-diff is 4 of 41 named send-backs; 3 of 4 show file changes against their merge-base, so the operative comparison is against current main, not the starting base.
- FIX answered (burst_lander round 1, "changed files outside the brief's FILES"): this row changes only `studies/adds-nothing-detection-1210.md`; the brief's seat-prefixed FILES entries parse to seat tokens, not paths, so the output travels as this file only.
- First executable builder step: in the worktree, run `git diff --stat origin/main...HEAD` and record a non-empty result in the row note, then `git status --porcelain` and record empty; CHECK `test -n "$(git diff --stat origin/main...HEAD)" && test -z "$(git status --porcelain)"`.

## FILES

- studies/adds-nothing-detection-1210.md
