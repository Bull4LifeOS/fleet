# Sweep-vs-audit precedence outcomes: sequenced overlaps, first-land-wins, and ranked sequencing rules

Slug: `sweep-precedence-outcomes-1210` · Date: 2026-12-11 · Seat: git16 · Row: `t_261210235714ad9a57`

## STUDY note (5 parts, before any edit)

- **ASKS:** In the sequenced overlaps between a hygiene sweep and module audits (the named case: git16's `superleader/` sweep vs the `landing_*` module audits), which side landed first in the observed cases, what conflict / adds-nothing notes were recorded, and what ranked sequencing rules follow?
- **BEST:** Reuse, do not rebuild: the landed adds-nothing census (empty-diff classification), the audit files' own STUDY blocks (each names its sweep overlap), and `git log` ancestry in this checkout. No code changed on this row; this study is the deliverable.
- **DATA:** Read 2026-12-11 from this checkout at HEAD `2804a73` (commit date 2026-12-10T20:27:30-05:00). Landed on 2026-12-10 in HEAD ancestry: 6 hygiene-sweep commits and 19 module-audit commits (subject-matched, counted by script below); file overlap between the two sets = 0 files (47 sweep files vs 27 audit files). git16's own sweep row `t_26121010243237303d` (`superleader/` slice, 0 fixes, empty record commit `b61c173`) landed no tree change. Hub board notes are not in this repo: `.superleader/` is gitignored (`.gitignore:7-8`) and absent in this clone (checked 2026-12-11), so hub row timestamps for the sweep/audit pairs are stated as unavailable, never invented; commit timestamps and in-tree headers carry the ordering instead.
- **PLAN:** This file only: question, prior-work-read table, evidence table (row ids + commit timestamps at-time), findings, dated sources (>=5, age classes named), ranked sequencing rules (>=3 scored options, winner named, arithmetic shown), done-when checks.
- **DONE-10/10:** File exists and is non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/sweep-precedence-outcomes-1210.md` returns >= 5; evidence table quotes only row ids, shas and timestamps actually read; ranked recipe with >=3 scored options and a named winner; full suite `python3 -m pytest -q` green; `git status` shows only this studies file added by this row.

## Question

When a hygiene sweep (leak-pattern removal over a slice) and module audits (defect hunts over `superleader/*.py`) touch the same area in one wave, what actually decided precedence in the observed 2026-12-10 cases: land order (first-land-wins), a brief-imposed sequence, or a partition that made land order irrelevant? And what should a lead do first next time a sweep and an audit overlap?

## Prior work read (fleet holdings first)

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/adds-nothing-detection-1210.md` (2026-12-10, seat git14) | Census rerun over 195 burst refs: empty-diff is 4 of 41 named send-backs; 3 of 12 hygiene-sweep subjects report 0 fixes; a sweep that changed files already landed by another row shows a diff vs its old base but no delta vs current main (`:48`, `:52`), drawing the lander's `real diff vs origin/main` FIX | The first-land-wins mechanism and its prevalence, wholesale | Classifies the loser's verdict; does not order sweep vs audit when both land |
| Audit STUDY blocks: `tests/audit/test_landing_process_audit.py:15-18,71-72`, `test_landing_verify_audit.py:19-20,80-81`, `test_landing_apply_audit.py:16-19`, `test_landing_merge_audit.py:20-22` (2026-12-10) | Each landing-module audit declares its git16-sweep overlap before landing: "none" by line class (no fix line is a leak-string line), or "status could not be read here; no fix touches a leak-string-only line" | The partition declarations and the one unreadable-status case, verbatim | Declarations are per-row; nobody tallied the wave or dated the lands |
| `studies/landing-patterns-1210.md:98-102` (2026-12-10) | Names the 2026-12-10 per-module audit wave: `f21e043` apply, `b7b1da4` branch, `fdc695e` merge, `736494c` verify, `f05863a` recover, `07cb77c` process | The audit-wave membership and shas | Lists the wave; does not set it against the sweep wave |
| `studies/landing-merge-conflicts-1210.md` F8 (`:274-280`) (2026-12-10) | Finding F8: pre-flight both-sides overlap is computable but unused; the fleet learns about overlap only at merge | The recipe hook: predict overlap before dispatch | Written for merge conflicts generally, not sweep/audit sequencing |
| `superleader/files_disjoint.py:39` (`overlaps`, `is_disjoint`) | Predicts brief-FILES overlap between rows before they run | The existing prediction tool for the recipe | Predicts brief claims, not git-level line overlap |
| `tests/test_reference_conflicts_1210.py:189-192` (2026-12-10) | Precedent P4: rule already landed on main (`cd1fff7`, 2026-12-10T08:32:00-05:00) => second row's round-1 commit was empty => honest diff is a pin test, target file untouched | The rework-on-losing pattern for the second side | Rule-row precedent, not sweep/audit |

## Evidence table (row ids + timestamps actually read)

Method: `git log HEAD` / `git diff-tree` read 2026-12-11 at HEAD `2804a73`; subjects matched on 2026-12-10. Times quoted as committed (-05:00) with UTC in findings where it matters. Commit objects `b61c173`, `9ab70e2`, `97d17a7`, `5e108ed`, `2207f90` are **not resolvable in this clone** (checked 2026-12-11: `git cat-file -t` fails) — they are cited only through the landed 2026-12-10 studies above, never as live git evidence.

| # | Case | Sweep side | Audit side | Who landed first / outcome |
|---|---|---|---|---|
| E1 | git16 sweep vs `landing_process` audit | Row `t_26121010243237303d`, `superleader/` slice, 0 fixes, empty record commit `b61c173`, 2026-12-10 (`adds-nothing-detection-1210.md:38-40`) | `07cb77c`, row `t_261210131430f9eb14`, 2026-12-10T09:55:59-05:00 (14:55:59Z); header `test_landing_process_audit.py:15-18` names the git16 sweep row and declares no overlap | Audit landed (ancestor of HEAD). Sweep landed **nothing** — the slice was clean, so there was no tree change to win with. No conflict note; overlap avoided by line class. |
| E2 | git16 sweep vs `landing_verify` audit | Same git16 sweep row/territory | `736494c`, row `t_261210131430024157`, 2026-12-10T09:58:11-05:00; header `test_landing_verify_audit.py:19-20,80-81`: "No leak-string lines touched (git16 sweep territory)… as the brief's sequencing requires" | Audit landed (ancestor of HEAD). Precedence was brief-imposed partition, not a race and not a wait. |
| E3 | git16 sweep vs `landing_apply` audit | Same git16 sweep | `f21e043`, row `t_2612101314309342f1`, 2026-12-10T10:32:49-05:00 (15:32:49Z); header `test_landing_apply_audit.py:16-19`: "none of the fix lines is a leak-string line (the pre-existing identity strings are untouched)" | Audit landed (ancestor of HEAD). Same outcome as E1/E2. |
| E4 | git16 sweep vs `landing_merge` audit | Same git16 sweep, status unreadable in that worktree | `fdc695e`, row `t_2612101314301f58bf`, 2026-12-10T10:28:00-05:00; header `test_landing_merge_audit.py:20-22`: "the git16 sweep status could not be read here; no fix below touches a leak-string-only line" | Audit landed anyway (ancestor of HEAD). The one case where sequencing could not even be checked — and nothing collided, because the partition held without the check. |
| E5 | Fleet sweep wave vs audit wave, same morning | 6 landed sweeps 2026-12-10T07:51:54-05:00 (`e6dad3c`, row `t_261210101115616510`) → 09:05:30-05:00 (`4456368`, row `t_261210101115eb4649`), incl. root-tests sweep `7b98b7b` 08:00:33-05:00 (row `t_26121010243242b126`, 26 files) | 19 landed audits 2026-12-10T07:59:41-05:00 (`345122c`, row `t_26121011301269f742`) → 15:18:34-05:00 (`15db8d4`, row `t_2612101130122941cc`) | Interleaved, not blocked: audits landed at 07:59:41 (between sweeps), 08:01:01 (28 s after `7b98b7b`), and 09:05:09 (21 s before the last sweep). File overlap sweep-vs-audit = **0** (47 vs 27 files, script-counted 2026-12-11). |
| E6 | Same-module pair: root-tests sweep vs landing audits | `7b98b7b` 2026-12-10T08:00:33-05:00 touched `tests/test_landing_apply.py`, `test_landing_branch.py`, `test_landing_verify.py`, `test_landing_merge*.py`, `test_landing_process.py`, `test_landing_recover*.py` | Landing audits 115.4–152.3 min later touched `superleader/landing_*.py` + new `tests/audit/test_landing_*_audit.py` | Same modules, disjoint files, sweep first by 1 h 55 min – 2 h 32 min (derived from read timestamps) — but file overlap is 0, so land order decided nothing here either. |
| E7 | First-land-wins mechanism (general sweep case) | Sweeps `97d17a7`, `5e108ed` changed files already landed by another row (`adds-nothing-detection-1210.md:48`) | — (the other row is the winner) | Second side drew `real diff vs origin/main`. Census 2026-12-10: empty-diff 4 of 41 named send-backs; 3 of those 4 still showed file changes vs their merge-base (`:42,52`). Objects absent from this clone (see method note). |
| E8 | Already-landed precedent (rule rows) | Wave-2 row branch `2207f90`, round-1 commit `505faa7` empty, 2026-12-10T14:41:42Z (`test_reference_conflicts_1210.py:192`) | `cd1fff7` landed 2026-12-10T08:32:00-05:00 | First side landed; second side reworked to a pin test instead of re-adding. The losing side's honest move was a pivot, not a re-land. |

Conflict notes: **none** of E1–E6 carries a sweep-vs-audit merge-conflict note. Every in-tree "conflict" hit for these modules is about `landing_merge`'s own merge-conflict handling, not a sweep/audit collision (grep of `tests/audit/` and `studies/landing-*`, 2026-12-11). The adds-nothing notes are E7's `real diff vs origin/main` FIX shape.

## Findings

1. **In the named git16 case, precedence was never raced.** git16's `superleader/` sweep found 0 fixes and landed no tree change (E1). The four landing-module audits that name it all landed in HEAD (E1–E4) under a brief-imposed line-class partition: leak-string lines belong to the sweep, bug-fix lines proven red by a test belong to the audit. "Which side landed first?" has a non-obvious true answer for E1–E4: the audit side landed first *and only*, because the sweep side had nothing to land. Sequencing the audits behind the sweep's land would have waited on an empty record.
2. **At wave level, the two waves interleaved and never touched the same file.** 6 sweeps and 19 audits landed across 07:51–15:18 -05:00 on 2026-12-10 with audits landing seconds from sweeps (E5) and zero file overlap. Precedence-by-partition, applied at dispatch (disjoint slices, disjoint line classes), is what the evidence shows working — not a sweep-then-audit queue.
3. **Even same-module, the partition was file-level.** The root-tests sweep touched the landing integration/edge tests; the audits touched the modules plus new audit files (E6). Both sides landed, same day, no conflict note.
4. **First-land-wins is real, but it bites the side that duplicates, not the side that partitions.** E7/E8: when the second row re-adds lines the first already landed, its delta vs current main is empty and the lander returns `real diff vs origin/main` (4 of 41 named send-backs, census 2026-12-10). The operative comparison is against current main, not the row's starting base — three of the four empty-diff rows had real changes vs their own base.
5. **The losing side's recorded winning move is a pivot, not a retry.** E8's second row became a pin test; the adds-nothing study's proof bundle (guard test / recorded scan / slice ledger) is the sweep-side version of the same move. Re-landing the duplicated lines cannot win; there is nothing left to land.
6. **One audit could not even read the sweep's status and still landed clean** (E4). That is evidence the partition carried the safety by itself — but also evidence of the tooling gap F8 names: overlap was checked by declaration in prose, not computed before dispatch.

## Dated sources

Age classes per brief: tools/data within 60 days of the 2026-12-11 read date (after 2026-10-12); methods within 2 years (after 2024-12-11); proven math any age, flagged and not counted in the dated tally.

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | Tool: git ancestry + diff-tree census of the 2026-12-10 sweep/audit waves (6 sweeps, 19 audits, 0 file overlap) | 2026-12-11 (read) / 2026-12-10 (commits) | `git log HEAD`, `git diff-tree` in this checkout at `2804a73`; evidence table E5/E6 | Tool/data, within 60d |
| 2 | Method: adds-nothing census rerun (195 refs, 4 empty-diff of 41 named; first-land-wins mechanism) | 2026-12-10 | `studies/adds-nothing-detection-1210.md:9,34-52` | Method, within 2y |
| 3 | Tool: landing_process audit STUDY block naming git16 sweep row `t_26121010243237303d` | 2026-12-10 | `tests/audit/test_landing_process_audit.py:15-18,71-72` (commit `07cb77c`) | Tool/data, within 60d |
| 4 | Method: landing_verify audit sequencing declaration ("no leak-string lines… as the brief's sequencing requires") | 2026-12-10 | `tests/audit/test_landing_verify_audit.py:19-20,80-81` (commit `736494c`) | Method, within 2y |
| 5 | Tool: landing_merge audit negative evidence (sweep status unreadable, audit landed anyway) | 2026-12-10 | `tests/audit/test_landing_merge_audit.py:20-22` (commit `fdc695e`) | Tool/data, within 60d |
| 6 | Method: already-landed => pin pivot precedent (`cd1fff7` 2026-12-10T08:32:00-05:00) | 2026-12-10 | `tests/test_reference_conflicts_1210.py:189-192` | Method, within 2y |
| 7 | Method: pre-flight overlap computable but unused (F8); brief-overlap predictor | 2026-12-10 | `studies/landing-merge-conflicts-1210.md:274-280`; `superleader/files_disjoint.py:39` | Method, within 2y |
| F | Foundational (not counted): topological ordering — a sequencing constraint is a partial order, not a queue; disjoint elements have no order constraint | 1962 | Kahn, topological sorting of large networks, *Communications of the ACM* 5(11), 1962 — proven math, any age, flagged | Proven math, any age |

## Ranked recipe (first = do first)

Scoring 1–5 per criterion; weights: avoids collisions 0.35, low wait cost 0.25, survives an empty (0-fix) sweep 0.20, measurable 0.10, reuses existing tools 0.10. Arithmetic computed 2026-12-11.

| Rank | Option | Avoids | Wait | Empty-sweep | Meas. | Reuse | Weighted |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **A. Partition-first: disjoint slices + line classes at dispatch, no sequencing wait** | 5 | 5 | 5 | 4 | 4 | **4.80** |
| 2 | **C. Audit-first, sweep re-diffs after and pivots if empty** | 3 | 4 | 3 | 4 | 3 | 3.35 |
| 3 | **D. Race both sides, lander resolves (status quo)** | 1 | 5 | 2 | 2 | 5 | 2.70 |
| 4 | **B. Sweep-first sequencing: audits wait for the sweep to land** | 4 | 1 | 1 | 4 | 3 | 2.55 |

Winner: **A**. It is the only option matching what actually worked in E1–E6 (zero file overlap, zero conflict notes, no waits), and the only one that survives E1's shape — a 0-fix sweep that will never produce a landable diff to wait for. B fails exactly there: sequencing behind an empty record waits forever on nothing (adds-nothing study, finding 3). D is what produced E7's empty-diff FIXes. C is the right fallback when a partition was missed, not the plan.

Sequencing rules for the lead, in order:

1. **Partition before dispatch, by file and by line class.** Sweep owns leak-string lines in its slice; audits own bug-fix lines in their modules. State the partition in both briefs (the E2 header's "as the brief's sequencing requires" is the shape). Check brief overlap with `superleader/files_disjoint.py` (`overlaps`/`is_disjoint`) before claiming either row.
2. **Never sequence an audit behind a sweep's land.** A sweep that finds nothing lands nothing (E1); require its proof bundle instead (guard test, recorded scan, or slice-ledger entry — adds-nothing recipe) and let the audit proceed on its disjoint lines immediately.
3. **If both sides must touch the same file, sequence by who changes lines, not by who starts first.** A sweep with actual leak fixes in that file lands first and the audit rebases onto it; a clean sweep does not block. Verify with `git diff --name-only` on both branches before the second land attempt (closes F8 at git level, not just brief level).
4. **First-land-wins is absolute against current main.** If the second side's `git diff origin/main...HEAD` comes back empty because the first already landed those lines, do not re-land: pivot to a pin/guard test or a recorded scan (E7/E8). The pivot is the win condition for the loser.
5. **Name the overlap on the row, with evidence.** Each audit header in E1–E4 declared "sweep overlap: none" plus its ground (line class or unreadable status). Keep that line mandatory; "status could not be read" (E4) is an acceptable declaration, silence is not.

First executable builder step: in the next wave that pairs a sweep slice with module audits, run the partition check (`files_disjoint.overlaps` on both briefs, then `git diff --name-only` per branch) and record both outputs on the audit row; CHECK `grep -c 'sweep overlap' tests/audit/test_landing_*_audit.py` stays >= 4 and no audit row lands with the line missing.

## Row note

- STUDY (FIRST-GO): ASKS sweep-vs-audit precedence outcomes. BEST reuse adds-nothing census + audit STUDY blocks + git ancestry, no rebuild. DATA (read 2026-12-11 at `2804a73`): 6 landed sweeps vs 19 landed audits on 2026-12-10, 0 file overlap, interleaved lands (28 s and 21 s gaps); git16 sweep row `t_26121010243237303d` 0 fixes / empty record `b61c173`, audits `07cb77c`/`736494c`/`fdc695e`/`f21e043` all landed; first-land-wins bites only the duplicating second side (4 of 41 empty-diff, census 2026-12-10). PLAN evidence table E1–E8, ranked rules A > C > D > B. DONE-10/10: this file only, >=5 dated sources, scored recipe, checks below.
- Limits stated, not papered over: hub board timestamps for these pairs are unavailable in this clone (`.superleader/` gitignored, absent 2026-12-11); commit objects `b61c173`/`97d17a7`/`5e108ed`/`2207f90` do not resolve here and are cited only via the landed 2026-12-10 studies.
- CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/sweep-precedence-outcomes-1210.md` -> recorded in the row's final check output (must be >= 5).

## FILES

- studies/sweep-precedence-outcomes-1210.md
