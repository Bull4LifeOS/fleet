# SL-GOAL study: operative ## FILES acceptance — lander FIX grounds before/after brief templates gained ## FILES (git37 fill8, cycle46)

Study date: 2026-12-11
Seat: git37 · Row: t_261210234237217110 · Slug: `files-section-acceptance-1210`

Board goal title quoted from this row's own brief (C13): "SL-GOAL fill8
(cycle46 replacements): eight studies for landed-out seats" — git37's allocation
is the operative-`## FILES` question below. Prior studies keep their own slugs;
this file is the gap study named in the allocation, not a re-run of them.

FILES: studies/files-section-acceptance-1210.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: What does the lander actually accept as "inside FILES", measured
  before/after brief templates gained an operative `## FILES` section — which
  brief shapes still draw a files-outside-FILES FIX (seat-prefixed allocation
  entries, no-heading CHANGE-ONLY briefs, dirty-tree harness files such as
  `opencode.json`), how builders cleared that ground to reach a content
  verdict, and which template fix comes first? Done-when: this file exists
  with a measured evidence table (row ids + timestamps), >=5 dated sources in
  threshold, a ranked recipe whose first item is do-this-first, and the brief
  CHECK (`grep -cE` date count) passing; only this file changed.
- BEST: Reuse, do not rebuild. The fleet already holds the parser the lander
  uses (`superleader/files_disjoint.py:79-118`, `:274-297`, `files_of`
  `:405-414`), the brief lint (`superleader/brief_lint.py:14`), the lander
  census and FIX taxonomy (git7, `tests/test_lander_fix_taxonomy.py`), the
  FILES-compliance study (git14), the builders-landing-lessons census re-run
  (git49), and a FILES-section validator that exists only as a READY-PATCH
  (`tests/test_validate_files_section.py:108-541`, git44). The gap measured
  here, and only here: nobody has put the before-shapes and the after-shapes
  (including this fill8 allocation brief itself) through `files_of` and
  `brief_lint` side by side, and separated the brief-shape cause of G1 from
  the dirty-tree cause that carries the same FIX wording.
- DATA: Measured live in this run at HEAD `2804a73` (2026-12-10 commits):
  (a) `files_of` on this row's own brief-shape — an 8-entry seat-prefixed
  allocation under a `## FILES` heading
  (`- git37: studies/files-section-acceptance-1210.md`, etc.) — returns the
  seat tokens `['git11', 'git14', 'git22', 'git28', 'git30', 'git35',
  'git37', 'git49']`, never a path; (b) the same entry as a plain path
  returns `['studies/files-section-acceptance-1210.md']`;
  (c) a CHANGE-ONLY-only brief (no FILES heading) returns `[]`;
  (d) `brief_lint.lint` does NOT report `missing: FILES` for the
  seat-prefixed shape, but DOES for the CHANGE-ONLY shape — lint and parser
  disagree on exactly the shape fill8 uses; (e) landed census reruns dated
  2026-12-10 put files-outside-FILES first in every run (19/43 named = 44%
  over 182 refs, git7; 16/35 = 45.7% over 166 refs, git49, with the studies
  family at 9 sent back of 11, all G1). Baseline suite before this file at
  this HEAD: 4204 passed, 4 skipped, 206 xfailed in 140.03s. No board
  database is in this clone (`.superleader/` is gitignored,
  `.gitignore:7-8`); hub-note timestamps are cited only where a landed
  artifact quotes them, and the one brief-supplied timestamp is labelled as
  such below — no tally is invented.
- PLAN: (1) read the named predecessors (lander-fix-taxonomy git7,
  ready-proof-quality git9, dispatch-snapshot-timing git40,
  s03-readypatch-pattern git49, preamble-reach git40) and cite only the gap;
  (2) re-measure the three brief shapes through `files_of` + `brief_lint`
  live; (3) tabulate before/after FIX evidence from landed artifacts with
  row ids and dates; (4) score >=3 fixes on rounds prevented, false-positive
  safety, reuse cost and red-green testability; name the winner and its
  first executable step; (5) checker re-runs the brief CHECK, the freshness
  check and the full suite.
- DONE-10/10: File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/files-section-acceptance-1210.md`
  exits 0 with count >= 5; `python3 tools/study_freshness_check.py` exits 0
  (every dated source in the Sources table inside its age class); ranked
  recipe with a named winner and first executable step (file + check);
  `git status` shows only this studies file added; full suite green.

## Question

When a brief gained an operative `## FILES` section, did the lander's
files-outside-FILES FIX (ground G1) stop firing — and where it still fires,
is the cause the brief's shape, the parser's reading of that shape, or files
the builder never meant to commit? Which single template change removes the
most G1 rounds first?

## Prior work read (named in the allocation; only the gap is studied here)

| Predecessor | What it already settles | Gap this study adds |
|---|---|---|
| Lander FIX taxonomy (git7, row t_261210141929157b66, 2026-12-10; `tests/test_lander_fix_taxonomy.py:71-199`) | G1 is the top ground (19/43 named, 44%) and its root cause on that row: seat-prefixed entries parse to seat tokens (`files_of` -> `['git21', 'git7', 'git9']`), no-heading briefs parse to `[]` | Whether the *new* template shapes (plain-path `## FILES`, fill8 allocation tables) actually parse — measured live below, including this row's own brief |
| Ready-proof quality (git9, round 3; embedded at `tests/test_ready_proof_quality_1210.py:40-70`) | Proof shape (generic `NNNN passed` vs row-specific `CHECK exit=0`) is a separate failure mode from lander grounds | Used only to keep the two apart: clearing G1 reaches a content/proof verdict, it does not fix proof shape |
| Dispatch snapshot timing (git40, fill12; embedded at `tests/test_dispatch_snapshot_timing.py:66-94`) | Filing-to-first-SEEN cannot be tallied from this clone; no board export in repo | Same honest limit applies to per-row FIX timestamps here: hub notes are not in the clone |
| S03 READY-PATCH pattern (git49, fill2; `studies/s03-readypatch-pattern-1210.md:92-94`) | Board notes are not readable from a worktree; tallies are repo counts with the grep/commit timestamp stated | The pattern by which builders "cleared" G1 (test-only branch + embedded study) is measured as a workaround, not a template fix |
| Preamble reach (git40, round 1; `studies/preamble-reach-patterns-1210.md:32-75`) | Measures code/files directly with file:line evidence | Cited for method only; kit-text reach is out of scope here |
| Builders landing lessons (git49, cycle41; `studies/git49-builders-landing-lessons-1210.md:104-199`) | Live census re-run by family; the two G1 sub-causes (no-heading vs seat-prefix); prediction that new-template rows go to 0 send-backs — stated unconfirmed | Tests that prediction against this cycle46 allocation brief and against the dirty-tree FIX shape (git24) |
| FILES-restriction compliance (git14, `studies/git14-files-restriction-compliance-1210.md:140-169`) | Overreach rate = exercised paths outside granted FILES; zero in-tree tools compare diff vs FILES; parser seat-prefix defect measured | Supplies the diff-vs-FILES check the recipe wires in; not re-decided here |

## Measured evidence (row ids + timestamps; landed artifacts + live re-measurement)

### Before templates gained an operative ## FILES

| # | Row / seat | When | Evidence | Reading |
|---|---|---|---|---|
| B1 | t_2612101130120f893f-wave studies rows (9 branches) | census rerun 2026-12-10 (`studies/git49-builders-landing-lessons-1210.md:141-149`) | "brief has no FILES heading, CHANGE ONLY names this sole path (`files_of` returns `[]`)"; 9 of 11 studies-family branches sent back, all files-outside-FILES, none for content | No heading -> parser owns nothing -> sole path reads as outside |
| B2 | git7, t_261210141929157b66, round 1 (`b263ec3`) | FIX quoted 2026-12-10 (`tests/test_lander_fix_taxonomy.py:31-42,121-134`) | FIX: "changed files outside the brief's FILES: `studies/lander-fix-taxonomy-1210.md`" on a branch changing only that file; `files_of` on the seat-prefixed entries returns `['git21', 'git7', 'git9']` | Heading present, seat-prefixed entries -> parser claims seat tokens, real path outside |
| B3 | git44, t_26121014192942e217, round 2 | 2026-12-10 (`tests/test_validate_files_section.py:38-46`) | `files_of` returns `['git44', 'tools/test_validate_files_section.py']` — first token of `- git44: tools/...` is the seat label, so the tool path is dropped | Same seat-prefix defect, second independent row |
| B4 | git21 (own round-3 builder row) | 2026-12-10 (`studies/git49-builders-landing-lessons-1210.md:61-65,189-192`) | Round-3 false positive: seat-prefixed entry parsed to `['git21']` | Defect still live at HEAD then; still live now (live re-measurement below) |
| B5 | Census totals | reruns 2026-12-10 | git7: 182 examined, 43 named, G1 19 (44.2%); git49 clone rerun: 166 refs, 35 named, G1 16 (45.7%), ranking G1>G2>G3>G4 stable across every run | G1 is a shape fault measured at census scale, not an anecdote |

### After templates gained ## FILES — what changed, what did not

| # | Row / seat | When | Evidence | Reading |
|---|---|---|---|---|
| A1 | git49, t_2612102048073cefad (cycle41) | 2026-12-10 (`studies/git49-builders-landing-lessons-1210.md:165,195-199`) | Brief shape `## FILES` + plain path `- studies/git49-...md` -> `files_of` returns exactly that path; prediction: studies send-backs -> 0 on new-template rows, "the number the next census must confirm or refute" | Plain-path shape works; prediction left unconfirmed by its own author |
| A2 | git14, t_261210204717552cad | 2026-12-10 (`studies/git14-files-restriction-compliance-1210.md:54-56,164-169`) | `files_of` on its own brief returns exactly the one deliverable; overreach 0/1 | Single-seat plain briefs pass the parser |
| A3 | git24, t_261210204728fb3bd1 | study dated 2026-12-11 (`studies/git24-median-task-time-audit-1210.md:13-26`) | Brief carries plain `FILES:` single path, yet round-1 FIX lists "outside the brief's FILES: GATES.md, KEEP, UNDECIDED, opencode.json"; builder excludes the harness `opencode.json` edit (unstaged runtime config) and records diff vs base = exactly the FILES entry | Same FIX wording, new cause: dirty-tree/runtime files, not brief shape. This is the "clearing the ground" move — once the diff is exactly FILES, the verdict becomes content |
| A4 | git36 example (brief-supplied) | FIX at 23:15:39Z, read as 2026-12-10 from cycle context (`t_261210234237217110` brief, allocation for git37) | This row's brief cites a git36 `opencode.json` outside-FILES FIX persisting after templates gained `## FILES` | **Brief-supplied, not repo-verified**: full-repo grep at HEAD `2804a73` finds no `23:15:39Z` and no git36 FIX note (hub notes are gitignored). Mechanism corroborated by A3; the timestamp itself is taken on the brief's word and labelled so |
| A5 | git37, t_261210234237217110 (this row, cycle46 fill8) | measured live this run, HEAD `2804a73` | This brief's `## FILES` section is an 8-seat allocation table (`- git37: studies/files-section-acceptance-1210.md`, `- git11: ...`, ...). Live: `files_of` -> `['git11', 'git14', 'git22', 'git28', 'git30', 'git35', 'git37', 'git49']`; `brief_lint` does NOT flag `missing: FILES` for this shape, but DOES for a CHANGE-ONLY-only brief | The template gained the heading and kept the seat prefix — the exact B2/B3 defect, now in the fill8 allocation format. Prediction A1 (send-backs -> 0) cannot hold for allocation-shaped briefs unless the hub slices a plain per-seat brief before the lander reads it |

### Live shape table (this run, HEAD 2804a73, recomputed)

| Brief shape | `files_of` | `brief_lint` FILES verdict | Lander reading |
|---|---|---|---|
| Allocation table, seat-prefixed (this row) | seat tokens only | no `missing: FILES` | deliverable outside FILES (B2/B3/A5) |
| Plain path under `## FILES` (A1/A2 shape) | exact path(s) | no `missing: FILES` | inside FILES |
| CHANGE ONLY only, no heading (B1 shape) | `[]` | `missing: FILES` | everything outside FILES |
| Plain `FILES:` line (A3 shape) | exact path (+ trailing prose tokens on long lines) | no `missing: FILES` | inside FILES — unless the *diff* carries runtime files (A3/A4) |

Root-cause lines: first-token cleaning `superleader/files_disjoint.py:103-107`
(`_clean_entry` keeps `tokens[0]`), no-heading rule `:284-286`, `files_of`
`:405-414`; lint parts `superleader/brief_lint.py:14`. The validator that
would catch A5's shape at filing (`tools/validate_files_section.py`) is not
landed in `tools/` — `tools/` holds only `study_freshness_check.py` at this
HEAD; the validator survives as a READY-PATCH inside
`tests/test_validate_files_section.py:108-541` (git44, 2026-12-10).

### How builders cleared the ground (measured, three distinct moves)

1. **Exclude the runtime edit, commit exactly FILES** — git24 (A3): harness
   `opencode.json` left uncommitted, `git diff origin/main --name-only` then
   lists exactly the one FILES path. Same move in git7's record: "The harness
   `opencode.json` edit is reverted, not committed"
   (`tests/test_lander_fix_taxonomy.py:133-134`).
2. **READY-PATCH dodge** — git7 round 2 and git44: change only a `tests/`
   file (inside the parsed FILES), embed the deliverable, and let the lead
   write it to the named path; the study file itself never lands on the
   builder branch (`tests/test_lander_fix_taxonomy.py:38-49`;
   `tests/test_validate_files_section.py:44-57`). This clears the *round*,
   not the template: each use costs a lead apply-round.
3. **Plain-path template** — git49/git14 rows (A1/A2): when the brief itself
   carries a plain path, no clearing move is needed; `files_of` and the diff
   agree by construction.

## Sources

Reference date: the study date above (2026-12-11). Age classes per this
row's brief: tool/API sources dated within 60 days of the reference date
(after 2026-10-12); method sources within 2 years (after 2024-12-11). Every
row is an in-repo artifact read or re-executed live this run; no external
fetch was available from this seat, so no external source is claimed.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | method + tool: lander census rerun and FIX taxonomy (182 examined, G1 19/43), git7 study | 2026-12-10 | `tests/test_lander_fix_taxonomy.py:13-19,89-105,187-199` (commit b7c9315) | tool, within 60d |
| 2 | tool: files-disjoint parser (`files_of`, `_clean_entry` first-token rule, no-heading rule) | 2026-12-08 | `superleader/files_disjoint.py:79-118,274-297,405-414` (commit 34de7b2) | tool, within 60d |
| 3 | tool: brief lint four-part gate (FILES part; seat-prefix gap measured live this run) | 2026-12-08 | `superleader/brief_lint.py:14,152-189` (commit 298aad1) | tool, within 60d |
| 4 | method: builders landing lessons census re-run + family cross-tab + A1 prediction, git49 study | 2026-12-10 | `studies/git49-builders-landing-lessons-1210.md:104-199` (commit 5f8bda6) | method, within 2y |
| 5 | method: FILES restriction compliance, overreach-rate definition, diff-vs-FILES gap, git14 study | 2026-12-10 | `studies/git14-files-restriction-compliance-1210.md:140-169,226-234` (commit 2836db5) | method, within 2y |
| 6 | method: median-task-time audit study carrying the dirty-tree round-1 FIX record, git24 study | 2026-12-11 | `studies/git24-median-task-time-audit-1210.md:3,13-26` (commit 147a889) | method, within 2y |
| 7 | tool: FILES-section validator spec + READY-PATCH (unlanded in `tools/` at this HEAD), git44 test | 2026-12-10 | `tests/test_validate_files_section.py:1-65,108-541` (commit 690b743) | tool, within 60d |
| 8 | tool: study freshness checker and its age-class rules | 2026-12-10 | `tools/study_freshness_check.py:1-9,30,73-77` (commit 1a4a4c6) | tool, within 60d |

## Findings

1. **A `## FILES` heading is necessary but not operative.** The lander reads
   what `files_of` parses, not what a human sees. Three shapes, three
   verdicts (live table above): no heading -> `[]`; seat-prefixed entries ->
   seat tokens (`_clean_entry` keeps the first token,
   `superleader/files_disjoint.py:103-107`); plain paths -> exact paths. The
   template fix that landed was the heading; the allocation format kept the
   seat prefix, so for multi-seat allocation briefs (this fill8 row included)
   the operative acceptance is unchanged from B2/B3. A1's prediction
   (send-backs -> 0) holds only for single-seat plain-path briefs.
2. **Lint and parser disagree on the seat-prefixed shape.** `brief_lint`
   accepts the heading (no `missing: FILES`) while `files_of` claims seat
   tokens — so a brief can pass the routing-time gate and still be born
   outside-FILES. There are now three definitions of "has FILES" in play:
   lint's heading test, the parser's token test, and the unlanded validator's
   concrete-path test (`tests/test_validate_files_section.py:110-127`). Until
   they agree, G1 keeps firing on briefs every gate waved through.
3. **The same FIX wording now covers two different causes with different
   owners.** (a) Brief-shape parse faults (B1-B5, A5): fixed at filing time
   by the template/helped by the parser, never by the builder. (b) Dirty-tree
   runtime files (A3 git24, A4 git36 brief-supplied): `opencode.json` and
   similar harness artefacts in an unstaged or committed diff read as
   outside-FILES even when the brief is perfect. Cause (b) is the persisting
   post-template ground; its fix is pre-push diff hygiene, and it is cleared
   by builder move 1 above, after which the lander reaches a content verdict.
4. **Builders have been clearing G1, not fixing it.** Move 1 (exclude/revert
   harness edits, commit exactly FILES) is sound and costs nothing. Move 2
   (READY-PATCH: test-only branch, lead applies) clears the round by routing
   around the parser and costs a lead apply-round per use; git49 already
   scored this shape last and rejected it as a recipe
   (`studies/git49-builders-landing-lessons-1210.md:284,295-297`). Neither
   move changes the next brief, which is why the census ranking has not
   moved: G1 first in every 2026-12-10 run (B5), 44-46% of named send-backs.
5. **The diff-vs-FILES comparison still has no in-tree owner.** git14
   measured zero tools in `superleader/` or `tools/` comparing
   `git diff --name-only` against FILES
   (`studies/git14-files-restriction-compliance-1210.md:51-53,162`); at this
   HEAD the only `--name-only` comparisons remain landing-side. So cause (b)
   is found by the lander after READY, one round late, exactly as cause (a)
   was before templates changed.
6. **Honest negatives.** (a) Hub row notes are not in this clone
   (`.gitignore:7-8`); the git36 23:15:39Z timestamp is brief-supplied and
   unverified here (A4) — its mechanism, not its timestamp, is what A3
   corroborates. (b) Census counts heads, not rounds, and ref churn moves
   the denominator (182 vs 166 refs across runs); rankings are comparable,
   raw counts are not. (c) Whether the hub slices a plain per-seat brief
   before the lander reads allocation briefs cannot be seen from this clone;
   A5 is measured on the brief text this seat received. If slicing already
   happens hub-side, A5's risk is already mitigated there and the fix below
   is belt-and-braces — the census-by-shape re-run (recipe step 5) decides.

## Ranked recipe

Criteria (stated before scoring; 5 best): **C1** G1 rounds prevented
(prevalence-weighted: G1 is 44-46% of named send-backs, B5) · **C2**
false-positive safety (a valid push is never blocked) · **C3** reuse cost
(landed pieces only) · **C4** red-green testability in the existing suite ·
**C5** covers both causes (brief-shape and dirty-tree).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Per-seat plain-path FILES slice at filing + pre-push diff-vs-FILES bundle** (below) | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | B. Parser fix: strip a leading `seat:` label in `_clean_entry` so seat-prefixed entries claim their paths (git14 spec) | 4 | 4 | 4 | 5 | 2 | 19 |
| 3 | C. Land the validator (`tools/validate_files_section.py` READY-PATCH) and wire its concrete-path rule into `brief_lint` so lint and parser agree | 4 | 4 | 4 | 5 | 2 | 19 |
| 4 | D. Pre-push hygiene only: builders revert/exclude harness files (`opencode.json` et al.) and commit exactly the FILES set | 2 | 5 | 5 | 3 | 3 | 18 |
| 5 | E. Status quo: READY-PATCH dodges + lander FIX after READY | 1 | 5 | 3 | 2 | 1 | 12 |

### Winner — do this first

**Option A.** At filing time, emit each seat its own brief slice whose
`## FILES` section lists that seat's path(s) as plain paths — no seat
prefix, no multi-seat allocation table in the operative section (the
allocation table may stay in prose; it must not be the section the parser
reads). Paired with it, the builder/bot pre-push bundle: `files_of(brief)`
from the sliced brief must equal `git diff --name-only origin/main...HEAD`
exactly, with harness runtime files (`opencode.json`, `GATES.md`-class
artefacts) reverted or excluded before READY. This is the only option that
kills both causes (Finding 3) with no new module: the parser, the diff
command and the git14 overreach definition already exist. B and C follow as
belt-and-braces (parser tolerance for legacy briefs; lint/parser agreement);
D is the manual form of A's second half and is worth doing today on any row
whose brief cannot be re-sliced.

### First executable step (follow-up builder row)

- **File:** `tests/test_validate_files_section.py` (extend; git44's file) —
  red first: assert the fill8 allocation shape (8 seat-prefixed entries
  under `## FILES`) is flagged non-operative (entries are not concrete
  paths), while a plain-path per-seat slice and this row's own `## FILES`
  section pass; then add the seat-prefix/concrete-path rule to the embedded
  validator and to `superleader/brief_lint.py` until green. In the same row,
  add the `_clean_entry` seat-label strip (option B spec,
  `studies/git14-files-restriction-compliance-1210.md:300-308`) red-first in
  `tests/test_files_disjoint.py`.
- **Check:** `python3 -m pytest -q tests/test_validate_files_section.py
  tests/test_files_disjoint.py` fails before the rule, passes after; then
  `python3 -m pytest -q`. Outcome measure: next census re-run sliced by
  brief shape (plain / seat-prefixed / no-heading) — A5-class rows at 0
  G1 send-backs, and G1 no longer the top named ground (target: below
  leak-email's 17/43 from the 2026-12-10 census, B5).

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/files-section-acceptance-1210.md` — must exit 0; count >= 5 dated
sources (mechanical floor; the Sources table above carries 8).

CHECK (this row's own measurements, recorded this run at HEAD `2804a73`):
`files_of(allocation shape)` = seat tokens; `files_of(plain shape)` = exact
path; `files_of(CHANGE-ONLY shape)` = `[]`; `brief_lint` flags only the
CHANGE-ONLY shape. Baseline suite before this file: 4204 passed, 4 skipped,
206 xfailed in 140.03s; this row changes no code, so the full suite must
stay green — checker output recorded on the row's READY note.

## FILES

studies/files-section-acceptance-1210.md (new, this file only)
