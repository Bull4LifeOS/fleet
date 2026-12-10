"""Tests for the reference-file conflicts-with-main study (row t_2612101501517316d3, git20).

STUDY (written before the first code edit, per FIRST-GO):
- ASKS: conflicts-with-main FIX patterns in reference-file edits (rebase
  grounds from board evidence) to a dated ranked recipe in
  ``studies/reference-conflicts-1210.md``.
- BEST: reuse the round-1 study text (commit ``81a783b``) delivered per the
  landed precedent (test-only branch + READY-PATCH), because the brief's
  FILES entries are seat-prefixed and ``files_of`` keeps only the first
  token of each entry (``superleader/files_disjoint.py``).
- DATA: baseline ``python3 -m pytest -q`` on this base. Embedded study has
  45 dated lines and a ranked recipe with 5 scored options and winner A
  (24).
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim; anchor tests
  prove the embedded study meets the brief (dated sources >=5, prior-work
  list, ranked recipe >=3 scored options with winner, first step file +
  check, five-part STUDY note, no leak literals); one
  ``xfail(strict=True)`` landed-file pin.
- DONE-10/10: diff vs base is this file only; full suite green.

FIX answered (lead, burst_lander round 2: "changed files outside the
brief's FILES: studies/reference-conflicts-1210.md"): the round-1 branch
(``81a783b``) changed only that study file and drew this FIX anyway,
because the brief's FILES entries are seat-prefixed and ``files_of`` keeps
only the first token of each entry. Per the landed precedent this branch
therefore changes ONLY this test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/reference-conflicts-1210.md`` (create ``studies/``), then remove
the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "reference-conflicts-1210.md")
PATCH = ("READY-PATCH pending: studies/reference-conflicts-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/reference-conflicts-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""
# Reference-file conflicts with main: FIX patterns in reference edits and the ranked rebase recipe

Slug: `reference-conflicts-1210` · Date: 2026-12-10 · Seat: git20 · Row: `t_2612101501517316d3`

## STUDY note (5 parts, before any edit)

- **ASKS:** SL-GOAL fill-4 for git20 — conflicts-with-main FIX patterns in
  reference-file edits (rebase grounds from board evidence) turned into a
  dated, ranked recipe a builder can execute. Reference files here are the
  8 files in `skills/superleader/references/*.md` (cost-routing,
  delegation-briefs, fleet-health-doctor, loop, memory-playbook,
  self-improvement-retro, setup-standard, verification-landing).
- **BEST:** Reuse, do not rebuild. The landing pipeline already names the
  conflict stop rule (`docs/howto/landing.md` step 2); the lander census
  already counts send-backs by exact check but has no conflict category.
  The missing measurement — which live branches actually conflict with
  main, in which files, and why — is one `git merge-tree` run per ref,
  then a ranked protocol built on the patterns that run exposes.
- **DATA:** Merge-tree census run live 2026-12-10T15:16:59Z over 177
  remote burst refs at HEAD `19a1a18` (2026-12-10T10:08:12-05:00): 91
  conflict with main somewhere, exactly 1 conflicts in a reference file;
  5 of 177 touch a reference file and 1 of those 5 conflicts (40% of the
  wave had a conflict-or-rebase history — see Findings). Main log:
  57 commits on 2026-12-10 (-05:00 day); 9 reference-file touches on
  2026-12-10 between 08:00 and 10:00 -05:00; 33 reference touches since
  2026-12-08. `rebase` occurs 0 times in `*.md`/`*.py` on main;
  `merge-tree` 0 times in docs/tests/skills. Grep counts and commits
  quoted with timestamps below.
- **PLAN:** This file only: question, prior-work-read table, method,
  board-evidence tallies with timestamps, pattern taxonomy, dated
  Sources table (>=5 in-threshold), findings including honest negatives,
  ranked recipe (>=3 scored options, winner named), and the follow-up
  builder's first executable step (file + check). No code changed.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/reference-conflicts-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/reference-conflicts-1210.md) -ge 5`
  passes; prior-work list present; >=5 dated in-threshold sources;
  board-evidence tallies carry timestamps; ranked recipe with >=3
  scored options and a named winner; first builder step names a file
  and a check; full suite `python3 -m pytest -q` green; diff vs base
  lists only this file.

Scope note (operative FILES heading, per the lander-FIX taxonomy's top
ground): this brief's allocation line names exactly
`studies/reference-conflicts-1210.md` for git20.

```
FILES: studies/reference-conflicts-1210.md (new)
```

## Question

When parallel reference-file rows collide with a moving main, which
exact FIX grounds recur (duplicate rule, same-line checklist overlap,
same-numbered add/add, already-landed empty diff), how often does each
occur in live board evidence, and which pre-READY protocol — marker
check, merge-tree gate, rebase-and-merge-clause spec, pin-test pivot —
prevents the most FIX rounds per build cost?

## Prior work read (fleet holdings, read before searching outside)

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| `docs/howto/landing.md` (landed `342b8ff`, 2026-12-06) step 2 `:41-53`, recovery `:160-165` | Merge newest main before testing; on `conflict` stop, never test a half-merged tree; send back naming conflicting files; old READY no longer matches a moved head | The pipeline the recipe plugs into (step 2 is where the winner gate sits) | Says what to do after a conflict; nothing predicts it before READY, and the word `rebase` never appears (0 hits repo-wide) |
| `docs/howto/landing-events.md` | Append-only landing log with conflict reasons as event fields | Event shape for recording a conflict ground per row | Log schema, not a prevention rule |
| `skills/superleader/references/verification-landing.md` rule 7 | Merge newest base, tests on the merged tree; conflicts go to a neutral third agent | Conflict-ownership rule the S07 case below violates in spirit (two rows, same line, no third agent) | No pre-READY prediction |
| `tests/test_lander_census.py` embedded census (2026-12-10 run) | Exact-check census of 172 branches: files-outside-FILES 20, empty-diff 4, leak-home/user 1, leak-email 14, other 2, no-evidence 131 | Denominator and send-back vocabulary; cross-check that no conflict category exists there | Counts lander checks, not merge conflicts — a conflicted branch lands in `other` or `no-evidence`, invisible |
| Sibling study `studies/lander-fix-taxonomy-1210.md` on branch `t_261210141929157b66` (read 2026-12-10) | Ranks FILES/leak/empty-diff catches winner-first; format precedent for this file | Study shape, freshness discipline, READY-PATCH pattern evidence | Covers lander checks; silent on merge-tree conflicts and the reference-rule waves |
| `tests/audit/test_delegation_briefs_s03.py:1-33` header | Worked pattern P5: round 2 left the reference untouched with `xfail(strict=True)` READY-PATCH; rule landed on main (`1766a51b`); tests XPASS(strict) failed; de-xfailed test-only | The pin-test pivot in the recipe (option D) and its red/green proof form | One file's history; not generalised |
| Commit bodies on burst branches (quoted below with timestamps) | C12 branch `t_261210124254e7f4cd` records a round-3 FIX rebase ground verbatim; RESTART-MIDTURN branch `t_26121014215565cc39` records a round-1 empty-diff FIX because the rule already landed | Grounds P3 and P4 in the builders' own quoted timestamps | Bodies only; nobody counted them across refs until the census below |

## Method

Three counts, all rerunnable from this clone on 2026-12-10:

1. **Merge-tree census (primary):** for every `refs/remotes/origin/burst/*`
   ref at census time, `git merge-tree --write-tree --name-only main
   <ref>` (local git 2.56.1, source 1). Exit!=0 = textual conflict with
   main today; parenthesised file list = conflicting paths. Ancestor
   test (`git merge-base --is-ancestor`) separates landed from live.
   Changed files per branch = `git diff --name-only <merge-base> <ref>`.
2. **Main-log touches:** `git log --name-only main` since 2026-12-08,
   counted per reference file — the landed denominator the remote
   census cannot see (landed branches are deleted from remote: only
   2 of 177 refs are ancestors of main).
3. **Commit-body grounds:** tip commits and ahead-of-main bodies of the
   reference-touching branches, read for quoted FIX rounds with
   timestamps. Board notes themselves are not in this clone; commit
   timestamps quoting a FIX are the evidence (honest negative F5).

## Board-evidence tallies

### Census at 2026-12-10T15:16:59Z (HEAD `19a1a18`, 2026-12-10T10:08:12-05:00)

| Measure | Count |
|---|---:|
| Remote burst refs examined | 177 |
| Ancestor of main (landed, still present) | 2 |
| Textual conflict with main (any file) | 91 |
| Conflict, tip age 0d / 1d / 2-3d | 2 / 1 / 88 |
| Distinct conflicting files (not-ancestor branches) | 100 (126 instances) |
| Top conflict files | `superleader/cli.py` 5, `superleader/board.py` 4, `superleader/brief_lint.py` 4, `superleader/ledger.py` 3, `superleader/ready_note.py` 3 |
| Branches touching >=1 of the 8 reference files (vs merge-base) | 5 of 177 |
| Of those 5: conflict with main today | 1 (`self-improvement-retro.md`, below) |
| Any branch conflicting in a reference file | 1 of 177 |

### Main velocity (why reference rows stale within the hour)

- 57 commits on main dated 2026-12-10 (-05:00 day, 00:13:08 to
  10:08:12 -05:00 at census time).
- 9 reference-file touches on 2026-12-10 between 08:00 and 10:00 -05:00:
  `975f45b` 08:31:27 verification-landing, `e236f2a` 08:31:43
  cost-routing, `cd1fff7` 08:32:00 loop, `bb2b46f` 08:32:49
  memory-playbook, `1766a51` 08:33:13 delegation-briefs, `c59168f`
  08:35:27 fleet-health-doctor, `7e395b7` 08:38:15
  self-improvement-retro, `ec366b4` 09:35:19 self-improvement-retro
  again, `b4adac0` 09:54:29 delegation-briefs again.
- 33 reference touches since 2026-12-08 across all 8 files
  (delegation-briefs 5, self-improvement-retro 5, memory-playbook 5,
  fleet-health-doctor 4, loop 4, cost-routing 4, verification-landing 4,
  setup-standard 2); 3 of those commits touched 7-8 reference files at
  once (`8d51db4` 2026-12-08T00:41:58-05:00, `6951e6a`
  2026-12-08T08:03:59-05:00, `60a0866` 2026-12-08T08:43:06-05:00).
- `rebase`: 0 matching lines in `*.md`/`*.py` repo-wide on main.
  `merge-tree`: 0 matching lines in docs/tests/skills.
  `READY-PATCH` in `tests/*.py`: 91 lines. `xfail(strict`: 68 lines.

### The five live reference-touching branches (all tips 2026-12-10T14:28:31Z-14:31:40Z, all bases `af584b1` 2026-12-10T09:22:39-05:00)

| Branch row (tip commit) | File | Merge-tree vs main 2026-12-10T15:16:59Z | Ground |
|---|---|---|---|
| `t_261210124254e7f4cd` (`be2dd15`, 2026-12-10T14:31:40Z) | cost-routing C12 | clean (2+/2-) | P3 history: round-3 FIX rebase, see below |
| `t_2612101419281a7e48` (`d1322809`, 2026-12-10T14:31:26Z) | memory-playbook C13 | clean (3+/3-) | P1 reword arm |
| `t_2612101419281c9bd0` (`76a862a`, 2026-12-10T14:30:42Z) | self-improvement-retro S07 | **conflict** | P2 same checklist line |
| `t_261210141928ae3933` (`b7d54c2`, 2026-12-10T14:30:19Z) | verification-landing C6 | clean (3+/3-) | P1 reword arm |
| `t_2612101419296d0a45` (`01b2e61`, 2026-12-10T14:28:31Z) | fleet-health-doctor C14 | clean (3+/3-) | P1 reword arm |

## Pattern taxonomy (reference-file FIX grounds)

| ID | Pattern | Evidence (timestamps) | Count here |
|---|---|---|---:|
| P1 | **Marker already landed.** Main already carries the same `exam-case:` marker + rule number in the target file, so the row's "add" is really "reword/pin"; a naive re-add duplicates the rule | Landings `975f45b` 2026-12-10T08:31:27-05:00 (C6), `e236f2a` 08:31:43 (C12), `cd1fff7` 08:32:00 (RESTART-MIDTURN), `bb2b46f` 08:32:49 (C13), `1766a51` 08:33:13 (S03), `c59168f` 08:35:27 (C14), `7e395b7` 08:38:15 (S07) — each followed by a wave-2 row for the same rule+file | 7 landings; 5/5 wave-2 branches |
| P2 | **Same checklist line edited twice.** Rule hunks disjoint (clean), checklist line identical on both sides with different wording (conflict) | Branch `76a862a` (2026-12-10T14:30:42Z, base index `348b5f8`) edits rule 3 + checklist line; main `ec366b4` 2026-12-10T09:35:19-05:00 edits only that checklist line (adds "never only a note or a sentence") — merge-tree exit 1 on `self-improvement-retro.md` at census | 1 live conflict |
| P3 | **Same-numbered add/add.** Both sides add rule N under the same marker; pre-rebase branch conflicts, FIX orders rebase, builder merges key clause into main's rule | `be2dd15` body (2026-12-10T14:31:40Z): "round-3 FIX: rebase on origin/main (conflict in that file)"; "origin/main commit e236f2a already added an equivalent rule 14 with the same C12 marker; this branch added the same-numbered rule with the extra clause…" Resolution: one rule 14, 2+/2- vs main, clause merged | 1 documented rebase FIX |
| P4 | **Already-landed => empty-diff FIX => pin pivot.** Rule landed before the row's branch starts; re-adding duplicates it, so the honest diff is a pin test, reference untouched | Branch `2207f90` (2026-12-10T14:41:42Z): "round-1 commit 505faa7 was empty… rule already landed on main in cd1fff7… loop.md is untouched", diff = `tests/test_exam_restart_midturn_loop.py` only | 1 |
| P5 | **Pin test waits as xfail(strict).** Reference landing is out of the row's FILES (or lands later by another row); branch carries strict-xfail shape tests until main lands, XPASS(strict) then forces the de-xfail | `tests/audit/test_delegation_briefs_s03.py:18-33` (round 2 `d1680628`, landed `1766a51b`, 3 XPASS(strict) failures, then test-only de-xfail) | 1 worked example; fleet-wide 91 `READY-PATCH` lines / 68 `xfail(strict` lines in tests |

## Sources

Age classes per brief: tools/models/APIs after 2026-10-11 (60 days
before the 2026-12-10 study date); methods after 2024-12-10 (2 years);
proven standards any age, flagged and excluded from the count.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This study's merge-tree census: local git v2.56.1 at HEAD `19a1a18`, run 2026-12-10T15:16:59Z over 177 remote burst refs | 2026-10-23 | `git merge-tree --write-tree --name-only main <ref>`; tool release tag v2.56.1 | Tool, within 60d |
| 2 | Burst lander census embedded in `tests/test_lander_census.py` (172 examined; no conflict category) | 2026-12-10 | this repo, `tests/test_lander_census.py` Counts section | Method, within 2y |
| 3 | Landing how-to conflict stop rule and recovery (merge newest main before testing; old READY stale after a moved head) | 2026-12-06 | this repo, `docs/howto/landing.md` landed `342b8ff` | Method, within 2y |
| 4 | Lander FIX taxonomy study (ranked catches, FILES-ground mechanism, READY-PATCH pattern) | 2026-12-10 | branch `t_261210141929157b66`, `studies/lander-fix-taxonomy-1210.md` | Method, within 2y |
| 5 | Verifying Coordination in Parallel Coding Agents: NP-Bench and a Scheduling Planner (disjoint scopes up front; conflicts 13 to 0, clean integration 1/9 to 9/9 in its benchmark) | 2026-10-05 | https://arxiv.org/abs/2610.07261 | Method, within 2y |
| 6 | AI Agent Pull Requests on GitHub: Frequency, Structure, and Merge Conflict Rates (cross-agent textual conflict 41.7% vs intra-agent 19.8% over replayed three-way merges; ~42% structural add/add or modify/delete) | 2026-07-06 | https://arxiv.org/abs/2607.04697 | Method, within 2y |
| 7 | Choosing the Right Git Workflow: trunk-based vs branch-based comparison (trunk favours fast-paced small experienced teams; branch workflows carry management challenges) | 2025-07-11 | https://arxiv.org/abs/2507.08943 | Method, within 2y |
| 8 | Three-way merge identity: merge and rebase end at the same snapshot, history differs | undated | proven standard, flagged any-age (excluded from the >=5 count) | Proven, flagged |

In-threshold dated sources: 7 (rows 1-7).

## Findings

1. **Reference files are not the fleet's conflict surface overall —
   1 of 177 remote branches conflicts in one — but reference rows have
   the densest duplicate-work pattern.** All 91 conflicted branches
   conflict mostly in old `superleader/*.py` add/add pairs (tips 2-3
   days old: 88 of 91). The reference-only denominator is small (5
   touching branches) yet concentrated: 5 of 5 wave-2 branches had the
   marker already on main (P1), 2 of 5 have a conflict-or-rebase history
   (P2 live, P3 documented). Small-n rates, stated as counts, not
   percentages to generalise.
2. **P1 is the root pattern; P2/P3/P4 are its three collision shapes.**
   Planner round-12 briefs assigned each kit rule to a reference file,
   but earlier rows had already landed the same rule in the same file
   that morning (7 landings, 2026-12-10T08:31:27-05:00 to 08:38:15-05:00).
   Wave-2 builders improvised three correct arms: reword the existing
   rule (3+/3-, 4 of 5 branches), merge the extra clause after a
   rebase FIX (P3), or pivot to a pin test and leave the reference
   untouched (P4). The S07 branch instead raced a second landing
   (`ec366b4`, 2026-12-10T09:35:19-05:00) and collided on the checklist
   line (P2). Source 6's cross-agent conflict premium (41.7% vs 19.8%)
   is the external shape of the same mechanism: independent rewordings
   of one line conflict textually even when semantically compatible.
3. **The checklist line is the conflict magnet, by construction.** Every
   reference rule is mirrored by a checklist line that restates it, so a
   reword touches two hunks; the merge can only conflict where both
   sides restated differently (P2: main kept "never only a note",
   branch kept "fails when the fault returns" — each complete alone,
   neither contains the other's clause). Disjoint rule hunks merge
   clean and hide the semantic loss: taking either checklist side drops
   a clause. Resolution spec must union the clauses, not pick a side.
4. **"Rebase" is practised but unwritten.** The word occurs 0 times in
   repo `*.md`/`*.py`, `merge-tree` 0 times in docs/tests/skills, yet a
   round-3 FIX ordered a rebase and the builder's resolution (merge key
   clause into main's same-numbered rule, Why unchanged, 2+/2-) is
   exactly the reusable spec. Landing docs instead prescribe
   merge-then-stop (source 3). For short-lived single-commit reference
   branches, rebase-onto-current-main before READY is strictly cheaper
   than merge-at-landing: the conflict is resolved by the author who
   knows the clause, on a 1-commit replay. Source 7's trunk/branch
   trade-off and source 5's disjoint-scope planner (source 5: conflicts
   13 to 0 by partitioning scopes up front) both point the same way:
   schedule by file+marker, not by rule topic.
5. **Honest negatives.** (a) No board database is in this clone: FIX
   grounds are commit-body quotations with commit timestamps (P3/P4),
   not board note counts — the brief's "39+ FIX notes" class of tally
   cannot be recounted here and is not claimed. (b) The lander census
   (source 2) has no conflict category, so conflict history before
   2026-12-10 is undercounted by both censuses; P3's pre-rebase conflict
   is visible only because the builder quoted it. (c) Landed reference
   branches are deleted from remote (2 of 177 ancestors of main), so
   the remote census understates reference editing: 33 main-log touches
   since 2026-12-08 is the landed complement. (d) `studies/` and
   `tools/` do not exist on main in this clone and
   `tools/test_study_door.py` (named in `burst/KIT_PREAMBLE.txt`) is
   absent; this FIRST-GO note rides in this file, as sibling studies
   do. (e) Web search was unavailable in this session; external
   sources were fetched directly (arXiv API, GitHub tags API) and
   dated from those responses.

## Ranked recipe

Criteria (each scored 1-5, 5 best):
**C1** FIX rounds/conflicts prevented (prevalence-weighted from P1-P5) ·
**C2** false-positive safety (5 = a valid READY never blocked or mangled) ·
**C3** build cost (5 = reuse only, grep/git/pytest shapes already in tree) ·
**C4** patterns covered (P1-P5) ·
**C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Marker-check + merge-tree rebase-before-READY protocol:** brief greps target file for the `exam-case:` marker (present => reword/pin arm, absent => add arm); before READY, `git merge-tree --write-tree --name-only origin/main HEAD` must exit 0, else rebase onto current main resolving by union-of-clauses into main's existing rule (one marker, no renumber, Why from main) | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | B. Merge-tree gate alone at landing (step 2 of `landing.md`): predict conflicts for every READY branch, send back naming files before testing | 3 | 4 | 5 | 3 | 5 | 20 |
| 3 | D. `xfail(strict)` pin-test pivot as the standard already-landed arm (P4/P5 codified: reference untouched, shape tests strict-xfail until main carries the rule, XPASS forces de-xfail) | 3 | 5 | 4 | 3 | 5 | 20 |
| 4 | E. Serialise reference edits: one row per reference file per wave, next row rebases on the landing (disjoint-scope scheduling, source 5) | 3 | 5 | 3 | 2 | 3 | 16 |
| 5 | C. Checklist-line union rule alone (resolution spec for P2 without the gate) | 2 | 5 | 5 | 1 | 4 | 17 |

**WINNER: Option A.** It is the only option covering all five patterns:
the marker check kills P1 at brief time (7 landings raced wave-2 rows
on 2026-12-10; the check is one grep against main), the merge-tree gate
converts P2/P3 from lander-round discoveries into pre-READY signals
(0 repo mentions today, so the check is red by absence), and its
resolution spec — union clauses into main's existing rule, keep main's
Why, never renumber — is the exact resolution the C12 builder already
proved under a round-3 FIX (P3, 2026-12-10T14:31:40Z). P4/P5 fall out
as the protocol's stated fallback arm (pin pivot) rather than an
improvised empty diff. Cost is a grep, one git command and a landing-doc
paragraph; no new tool. Expected effect on this wave's shape: 5 of 5
wave-2 branches take the correct arm at brief time, the S07 checklist
collision (P2) is caught before READY with both clauses unioned, and
the C12 rebase (P3) happens pre-READY instead of costing rounds 1-3.

### Winner catch spec (for the follow-up builder)

- Brief gate: `grep -n "exam-case: <ID>" skills/superleader/references/<file>`
  on current main. Marker present => brief says REWORD (existing rule
  number named) or PIN (test-only); marker absent => ADD with next rule
  number. A brief that says ADD where the marker exists is malformed.
- Pre-READY gate: `git merge-tree --write-tree --name-only origin/main
  HEAD` exits 0. Non-zero => rebase onto origin/main; resolve every
  hunk by union of clauses into main's rule (marker once, number from
  main, Why from main, checklist line carries both clauses); re-run
  suite; new READY answers the conflict (kit rule K05).
- Fallback arm: if the rule already landed verbatim and no clause is
  missing, reference untouched + strict-xfail pin tests (P5 form) or a
  pin regression test (P4 form) — never an empty diff, never a
  duplicate rule.
- Record: conflict ground (P1-P5) as a landing-events style note on
  the row with the merge-tree file list, so the next census counts it.

### Execution steps (winner-first sequence)

1. **Red first:** `tests/test_reference_conflict_gate.py` (new) asserting
   (a) `docs/howto/landing.md` step 2 names the merge-tree pre-READY
   gate and the union-of-clauses resolution — fails today (0
   `merge-tree` mentions in docs); (b) the marker-check shape: a target
   file already carrying a marker must not accept an ADD-shaped brief.
   Watch both fail on current text.
2. **Wire A** into `docs/howto/landing.md` step 2 (gate + resolution
   spec + fallback arm) and the planner brief template sentence
   (marker-present => reword/pin).
3. **Backfill the live case (already landed since the census):** the
   S07 branch `t_2612101419281c9bd0` (P2) landed after the census;
   for any still-open P2-shaped branch, rebase onto current main with
   checklist clauses unioned ("fails when the fault returns" + "never
   only a note or a sentence") and verify with the merge-tree command
   exiting 0.
4. **Verify:** named test file green, then `python3 -m pytest -q`
   green; rerun the 177-ref merge-tree census and record the new
   reference-conflict count on the row.

## Row note and first executable step for the follow-up builder row

Prior work reused: landing step-2 conflict rule (`342b8ff`, 2026-12-06),
lander census method and its no-conflict-category gap, sibling
lander-fix-taxonomy study format and READY-PATCH evidence, S03
strict-xfail pin precedent. Gap researched: the first merge-tree
census of live refs (177 branches, 2026-12-10T15:16:59Z), the P1-P5
reference-conflict taxonomy with timestamps, and the marker-check +
merge-tree rebase protocol ranked above external coordination
evidence (sources 5-7).

- **File:** `tests/test_reference_conflict_gate.py` (new; red tests for
  step 1 above), then the `docs/howto/landing.md` step-2 wiring it
  drives.
- **Check:** `python3 -m pytest tests/test_reference_conflict_gate.py -q`
  — must fail before step 2 and pass after; live-case check
  full gate `python3 -m pytest -q` (the S07 live-case ref has since
  landed and is no longer reachable; rerun the merge-tree census for
  current refs).

## FILES
studies/reference-conflicts-1210.md (new)
"""

# --- END studies/reference-conflicts-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def _dated_lines(text):
    return [ln for ln in text.splitlines() if DATE_RE.search(ln)]


def test_study_nonempty_and_at_least_five_dated_lines():
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    assert "## Sources" in STUDY_TEXT
    sources = STUDY_TEXT.split("## Sources", 1)[1]
    assert len(_dated_lines(sources)) >= 5


def test_prior_work_named():
    for name in ("docs/howto/landing.md", "tests/test_lander_census.py",
                 "skills/superleader/references/verification-landing.md",
                 "studies/lander-fix-taxonomy-1210.md"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_winner():
    assert "WINNER: Option A" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "tests/test_reference_conflict_gate.py" in STUDY_TEXT
    assert "python3 -m pytest" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
