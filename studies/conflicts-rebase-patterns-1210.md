# Conflicts-with-main FIX class: rebase, union, or rework — tells from the notes (fill17 git19)

Study date: 2026-12-10
Row: t_261210235719e03a1c (seat git19, SL-GOAL fill17, cycle47 replacements)

## STUDY (FIRST-GO, written before the first edit on this row)

- **ASKS:** When the lander sends a branch back with a conflicts-with-main
  FIX, how does the builder tell a trivial rebase/pin from a union-merge
  from a real rework — before spending the round? Evidence rows named in
  the brief: git20's builder conflict rounds. Ranked recovery recipe,
  first step first.
- **BEST:** Classify from artifacts already quoted in-repo (commit bodies,
  lander docs, census at-time) — no hub-note DB is checked into this repo,
  so board FIX notes are cited only where a commit body or a predecessor
  study quotes them verbatim.
- **DATA:** `tests/test_reference_conflicts_1210.py` (git20 fill-4 study,
  census 2026-12-10T15:16:59Z); `studies/landing-merge-conflicts-1210.md`
  (git13, row t_26121014504671afc5, commit 181b4bf 2026-12-10T15:38:17-05:00);
  `studies/git20-builders-lessons-c12-1210b.md` (git20 cycle-43);
  `studies/builder-landing-lessons-1210.md` (git21 S07 pin row
  t_2612101419281c9bd0); `docs/howto/landing.md` steps 2/history; K05 in
  `burst/KIT_PREAMBLE.txt`.
- **PLAN:** (1) evidence table: one row per observed conflict shape, with
  row id / commit + timestamp; (2) tells table: rebase vs union vs rework;
  (3) ranked recipe scored on wasted rounds avoided.
- **DONE-10/10:** target file absent before writing (Done-when 0);
  >=5 dated sources in the Sources section; git status shows only this
  file added by me; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` passes;
  full pytest suite green.

## Question

A conflicts-with-main FIX is not one fault. The same FIX wording
("rebase on origin/main") covers at least four shapes, and the wrong
response wastes a round each: re-adding an already-landed rule duplicates
it; picking one side of a union conflict drops a clause; rebasing a
2–3-day-old branch onto moved code produces a second conflict round.

## Prior work read

- `studies/landing-merge-conflicts-1210.md` (git13, fill-12): landing_merge
  taxonomy P1–P7 and the finding that a conflict is *not* a send-back —
  the lander only emits a FIX when tests fail after its merge attempt, so
  conflicts-with-main FIX counts cannot be harvested from the repo.
- `tests/test_reference_conflicts_1210.py` (git20, fill-4): the merge-tree
  census and patterns P1–P4 with commit-level evidence (its standalone
  `studies/reference-conflicts-1210.md` never landed; git20 confirms this
  in `studies/git20-builders-lessons-c12-1210b.md`).
- `studies/git20-builders-lessons-c12-1210b.md` (git20, cycle-43): round-3
  rebase FIX case, clause-coverage oracle, re-ranked winner.
- `studies/builder-landing-lessons-1210.md` (git21): S07 pin row,
  round 1 conflict/rebase → round 2 landed.
- `docs/howto/landing.md`: step 2 (stop on `conflict`, do not test a
  half-merged tree) and the recovery paragraph (send back naming the
  conflicting files; old READY no longer matches the moved head).

Gap this study fills: predecessors taxonomise *where* conflicts occur;
none ranks the builder-side decision (rebase / union / pin / rework) by
the tells visible in the FIX note and the branch before the round starts.

## Board evidence (artifact + at-time; nothing invented)

Hub row notes are not in this repo (`.superleader/` is gitignored), so
evidence is cited as row id + artifact (commit/study quoting it) + the
timestamp that artifact carries. Counts are at-time snapshots, not rates.

| # | Shape | Evidence (row / artifact, at-time) | Outcome |
|---|---|---|---|
| E1 | P3 add/add, same rule number | git20 C12 row t_261210124254e7f4cd; branch tip `be2dd15` body 2026-12-10T14:31:40Z: "round-3 FIX: rebase on origin/main (conflict in that file)"; main `e236f2a` (2026-12-10T08:31:43-05:00) already added equivalent rule 14 with same C12 marker (`tests/test_reference_conflicts_1210.py` P3) | One rule 14, 2+/2− vs main, extra clause merged in — union, not blind rebase; branch still conflicted at git20's later run per `studies/git20-builders-lessons-c12-1210b.md` |
| E2 | P2 same checklist line | git20 S07 branch `76a862a` 2026-12-10T14:30:42Z vs main `ec366b4` 2026-12-10T09:35:19-05:00, merge-tree exit 1 on `self-improvement-retro.md` (`tests/test_reference_conflicts_1210.py` P2) | Rule hunks disjoint/clean; only the shared checklist line conflicts → union both clauses |
| E3 | P1 marker already landed → pin | S07 row t_2612101419281c9bd0, C6 row t_261210141928ae3933, C13 row t_2612101419281a7e48: each carries the lead FIX "conflict in this file; rebase on origin/main", resolving to HEAD==origin/main, reference untouched, check added (`tests/audit/test_self_improvement_retro_s07.py`, `tests/audit/test_verification_landing_c06.py`, `tests/audit/test_memory_playbook_c13.py`) | "Rebase" was a no-op pin: keep landed wording, add the missing test; S07 landed round 2 (`7e395b7`/`ec366b40`) |
| E4 | P4 already-landed → empty diff → pin pivot | Branch `2207f90` 2026-12-10T14:41:42Z: "round-1 commit 505faa7 was empty… rule already landed on main in cd1fff7" (`tests/test_reference_conflicts_1210.py` P4) | Diff reduced to the pin test only; reference file untouched |
| E5 | Census context (at-time) | 2026-12-10T15:16:59Z, HEAD `19a1a18`, 177 remote burst refs: 91 conflict with main somewhere, exactly 1 in a reference file, 5 touch a reference file; 88/91 aged 2–3 days, mostly old `superleader/*.py` add/add pairs (`tests/test_reference_conflicts_1210.py`) | Most conflicts are stale-branch add/add — rebase cost scales with branch age, not with the conflicted file |
| E6 | Lander side | `docs/howto/landing.md` step 2: "If the status is `conflict`, stop — do not run tests on a half-merged tree"; recovery: send back naming conflicting files, old READY no longer matches new head | The FIX round starts from the lander's named files, not a cold rebase |

## Findings

1. **The FIX wording under-specifies the fault.** "Rebase on origin/main"
   appears in E1 (needs a clause union), E3 (needs a no-op pin), and
   would appear in E2 (needs a one-line union). Acting on the wording
   instead of classifying the shape is the wasted round.
2. **P1 (marker already on main) is the root shape.** In the reference-file
   wave, every wave-2 branch (5/5) found its marker already landed; E3's
   three rows and E4 all reduce to "keep main's wording, add the missing
   check". A grep of main for the row's marker before rebasing decides
   this in seconds.
3. **Union, never pick-a-side (E1, E2).** Both observed textual conflicts
   resolved only by unioning clauses: one rule 14 with the extra clause
   merged (E1), or both checklist wordings kept (E2). Picking a side
   silently drops the other side's clause — the exact failure the C12
   clause-coverage oracle in `studies/git20-builders-lessons-c12-1210b.md`
   was built to catch.
4. **Branch age is the rework tell (E5).** 88 of 91 conflicted branches at
   census were 2–3 days old, conflicting mostly in moved `superleader/*.py`
   code. A young branch (same-day, few commits) rebases cleanly; an old
   branch touching code main has since rewritten is a rework, and a
   rebase attempt just buys a second conflict round.
5. **After resolution the old READY is void (E6, K05).** Any rebase/union
   moves the head; per K05 a branch whose FIX followed READY is not
   landable until a new READY answers the FIX. Re-posting the new SHA
   with tests re-run is part of the recovery, not paperwork.

### Tells: rebase vs union vs pin vs rework

| Tell (visible before the round) | Class | Response |
|---|---|---|
| Marker + rule already on main, wording equivalent | Pin (E3/E4) | HEAD=main; diff = missing check only; reference untouched |
| Marker on main, branch adds one extra clause | Union (E1) | Merge clause into main's rule; expect a tiny vs-main diff (2+/2−) |
| Disjoint rule hunks, one shared line edited both sides | Union (E2) | Union both clauses on that line; do not pick a side |
| Branch <1 day old, conflicts only in its own FILES | Rebase | Rebase, re-run tests, new READY |
| Branch 2–3d old, conflicts in code main moved/rewrote, or rule semantics changed on main | Rework | Stop; rewrite the row's diff against current main (new brief if FILES changed meaning) |

## Sources

Dated sources (tools/data class, 2026-12-10 — within the 60-day window;
methods undated and labelled):

1. `tests/test_reference_conflicts_1210.py` — merge-tree census at
   2026-12-10T15:16:59Z (177 refs, 91 conflicts, 1 reference-file
   conflict) and patterns P1–P4 with commit timestamps 2026-12-10.
2. `studies/landing-merge-conflicts-1210.md` — git13 fill-12 study,
   commit 181b4bf 2026-12-10T15:38:17-05:00 (row t_26121014504671afc5).
3. `studies/git20-builders-lessons-c12-1210b.md` — git20 cycle-43 study of
   the C12 round-3 rebase FIX, 2026-12-10.
4. `studies/builder-landing-lessons-1210.md` — git21 S07 pin row
   t_2612101419281c9bd0 (round 1 conflict/rebase → round 2 landed),
   2026-12-10.
5. `tests/audit/test_self_improvement_retro_s07.py`,
   `tests/audit/test_verification_landing_c06.py`,
   `tests/audit/test_memory_playbook_c13.py` — S07/C6/C13 rows quoting the
   lead FIX and the HEAD==origin/main pin resolution, 2026-12-10.
6. Commit 23ce3a9 2026-12-10T16:06:08-05:00 — git20 reference-conflict
   study landing (row t_2612101501517316d3).
7. `docs/howto/landing.md` step 2 + recovery paragraph — method,
   undated in repo; the stop-on-conflict and new-READY rules.

## RANKED recipe (first = do first)

Scored by expected rounds saved per conflict FIX, on the evidence above.

| Rank | Step | Why first |
|---|---|---|
| 1 | **Classify before touching anything:** fetch, then `git merge-tree` / landing step-2 status; name the conflicting files. Stop on `conflict` — never test a half-merged tree (`docs/howto/landing.md`) | Every wrong response below starts by skipping this; it costs one command |
| 2 | **Marker check on main:** grep origin/main for the row's marker + rule number in the target file. Equivalent wording → pin class (E3/E4): keep main's text, diff = missing check, reference untouched | Decides the most common shape (5/5 wave-2 branches) in seconds; prevents duplicate-rule landings |
| 3 | **Clause union:** if main has the rule but the branch adds a clause, or both sides edited one shared line, union the clauses — never pick a side (E1/E2). Verify with a clause-coverage grep | Pick-a-side silently drops a clause; the union diff stays tiny (E1: 2+/2−) |
| 4 | **Age check:** branch ≥2 days old or conflicts in code main rewrote → declare rework immediately; rewrite the diff against current main instead of rebasing | 88/91 census conflicts were 2–3d-old branches (E5); a doomed rebase costs a full round |
| 5 | **Plain rebase only for the young branch** whose conflicts are confined to its own FILES; re-run the row's tests after | The only shape where "rebase on origin/main" is literally the whole fix |
| 6 | **New READY for the new head (K05):** post fresh READY naming the new SHA + test output, answering the FIX; never reuse the pre-FIX READY | The old READY no longer matches any resolvable head (E6) |

Winner: step 2→3 ordering — classify by marker first, union second,
rebase last — because the observed FIX wording ("rebase") was the correct
literal action in only the youngest-branch shape, while pin and union
shapes dominated the reference-file wave.

## Row note

Row t_261210235719e03a1c (git19, fill17): study of the conflicts-with-main
FIX class at `studies/conflicts-rebase-patterns-1210.md`. Done-when 0
checked live before writing: target file absent, no other row on this
file in-repo. Evidence is artifact+at-time (hub notes are not checked
into the repo and are not invented). Pre-existing dirty `opencode.json`
in this worktree was left untouched and is not part of this change.

## CHECK output

Run this run (checker, fresh):

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/conflicts-rebase-patterns-1210.md
15
$ python3 -m pytest -q
4204 passed, 4 skipped, 206 xfailed in 147.21s (0:02:27)
```

`git status --porcelain` before commit showed only
`?? studies/conflicts-rebase-patterns-1210.md` from this row (plus the
pre-existing ` M opencode.json`, untouched).
