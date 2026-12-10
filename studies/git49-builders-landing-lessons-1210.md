# SL-GOAL study: builders landing lessons (git49 replacement, cycle 41) — what the landed corpus measures now

Study date: 2026-12-10
Seat: git49 · Row: t_2612102048073cefad · Slug: `git49-builders-landing-lessons-1210`
Board goal title and rules quoted from the row's own brief (C13): the goal is a dated-source
study to a ranked recipe on a NEW file; prior work stays untouched; the file goes in
`studies/` (root); `docs/` is not edited.

FILES: studies/git49-builders-landing-lessons-1210.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering (a) which lessons from builder rows landing are
  measured in the fleet's own landed corpus as of cycle 41 — which send-back grounds still
  fire, on which row family, at what rate, with which root cause — and (c) a ranked recipe
  with a measurable check that removes the most lander rounds per seat-hour, plus (d) a
  check line. Done-when: file exists on the branch with READY <branch> <sha>, >=3 dated
  in-threshold sources, a ranked recipe with a named winner, and the brief CHECK passing.
- BEST: reuse-after-measurement, not recall. The fleet already holds the census classifier
  (`tests/test_lander_census.py`), the FIX taxonomy, the round-economics and first-try
  studies, the files-disjoint parser, the brief lint and the land gate; the added-lines
  secret scanner landed today. The gap measured here: no study has re-run the census live
  and cross-tabulated it by row family, and none has separated the two live sub-causes of
  the top ground (no-FILES-heading briefs vs seat-prefixed FILES entries). Only that gap is
  researched; no module is built on this row.
- DATA: measured this run at this worktree's HEAD on 2026-12-10. Live census over the 166
  burst refs in this clone: 35 named send-backs (files-outside-FILES 16, leak-email 14,
  empty-diff 4, leak-home/user 1) and 131 no-send-back-evidence. Studies family: 11
  branches, 9 named send-backs, all files-outside-FILES. FIX-marker population over
  `tests/`: 41 test files cite a burst_lander FIX round, max-round distribution 23/7/11,
  first-ground outside-FILES in 33 of 41. Proof shape on the same 41: generic `NNNN passed`
  line in 29 (70.7%), row-specific `CHECK exit=0` in 2 (4.9%). Root cause re-measured live:
  `files_of` returns `['git49']` for a seat-prefixed FILES entry and `[]` for a brief with
  no FILES heading; the landing record for the studies family is fully explained by those
  two parser behaviours. Baseline suite before this file: 4203 passed, 4 skipped, 206
  xfailed in 86.18s.
- PLAN: (1) read prior landed work (named below); (2) re-run the census and the round
  markers live and record output; (3) re-measure the G1 root causes and the brief-lint
  counterfactual; (4) score >=5 options on measured prevalence, cost and safety; name the
  winner with a first executable step; (5) checker re-runs the brief CHECK, the freshness
  check and the full suite; hold each done-when line against the file.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `test -s studies/git49-builders-landing-lessons-1210.md && grep -c "202"
  studies/git49-builders-landing-lessons-1210.md` exits 0; >=3 dated sources, all inside
  their age threshold (`python3 tools/study_freshness_check.py
  studies/git49-builders-landing-lessons-1210.md` exits 0); ranked recipe with >=3 scored
  options, a named winner, a measurable check and a first executable step; prior-work-read
  list present with file:line evidence; every derived number recomputed this run; only this
  file changed; full suite green.

## Question

What do builder rows landing teach, measured on the fleet's own landed corpus as of cycle
41 — which send-back grounds still fire, on which row family, at what rate, and with which
root cause — and which single builder-executable change removes the most lander rounds per
seat-hour now, without weakening any lander check? The answer must be a rate, a family
cross-tab and a re-runnable check, not a narrative.

## Prior work read (fleet first; named, read or re-run this run)

1. Builder landing lessons, own round-3 builder (seat git21, row t_261210162534c07b63):
   commit bf36bc2, 2026-12-10, `studies/builder-landing-lessons-1210.md`. The one-row
   study this cycle-41 file extends: 2 rounds to land, one false-positive ground (the
   seat-prefixed FILES entry parsed to `['git21']`), census 172 examined / 41 named /
   outside-FILES 20 (48.8% of named), winner "pin, don't patch".
2. Lander first-try rate (seat git48, row t_2612101948517f1432): commit 29687f4,
   2026-12-10, `studies/git48-lander-first-try-rate-1210.md`. Ceiling 139/182 = 76.4%,
   G1 the ground of all 22 FIXed rows in the cross-tab, winner A (pre-READY FILES gate) at
   22/25, predicted 98.9% first-try if G1+G2+G3 become pre-READY catches.
3. Lander round economics (seat git11, row t_2612101544431190fa): commit aeebbb8,
   2026-12-10, `studies/lander-round-economics-1210.md`. Round-marker method over the test
   tree (23 files then; 41 now, re-measured this run) and rounds priced per family.
4. Lander census (row t_2612101011150748cd): commit 61e5190, 2026-12-10,
   `tests/test_lander_census.py` (classes at :135-266, render at :296-298). The embedded
   counts (172 examined) and the classifiers this run re-executes live. Its live rerun is
   the refresh test, commit 33c940d, 2026-12-10, `tests/test_lander_census_refresh.py:96-105`
   (182 examined there; this clone's ref set differs, see Findings 7).
5. Files-disjoint parser: `superleader/files_disjoint.py` (commit 34de7b2, 2026-12-08),
   `files_of` at :405-414, the no-FILES-heading rule at :284-286, `_clean_entry` at
   :79-121. The ground the lander enforces and the two root causes re-measured below.
6. Brief lint: `superleader/brief_lint.py` (commit 298aad1, 2026-12-08), four parts
   INTENT/OPEN/DONE WHEN/FILES at :14, `lint` at :154-240. The already-built routing-time
   gate the recipe extends.
7. Land gate and ready note: `superleader/land_gate.py:110-159` (commit 2bc5454,
   2026-12-09) — newest READY decides, a FIX after it holds, the READY sha must name the
   branch head; `superleader/ready_note.py` (commit 8d95d45, 2026-12-08) — SEEN content is
   unconstrained, which is why proof shape stays weak (Finding 6).
8. Added-lines secret scanning: `tests/test_added_lines_secret_scanning.py` (commit
   20a1ef4, 2026-12-10). The landed pre-READY catch for leak-email / leak-home lines; the
   recipe reuses it instead of building a scanner.
9. Ready-proof quality (seat git9, row t_2612101419296e478d): its study text survives as
   the READY-PATCH embedded at `tests/test_ready_proof_quality_1210.py:46-211` (the
   `studies/ready-proof-quality-1210.md` file itself is not in this checkout). Winner:
   the bot posts row-specific `CHECK exit=0 <command>` beside SEEN.
10. Study dating spec: `tests/test_study_freshness_check.py:44-56` and the checker
    `tools/study_freshness_check.py` (commit 1a4a4c6, 2026-12-10) — tool/model/API 60 days,
    method 2 years, exactly-at-threshold fresh; `Study date:` is the reference, not a
    source; dated lines under `## Sources` are the tally.
11. Memory playbook: `skills/superleader/references/memory-playbook.md` (commit 7525ed8,
    2026-12-10), rule 3 ("do not redo refuted work") — the EXISTING lookup this row ran
    first: no landed study re-ran the census live with a family cross-tab, so the gap is
    real and only the gap is researched.

## Board evidence (measured this run, 2026-12-10; git-derived proxies, nothing invented)

This clone carries no board database (`.superleader/` is gitignored) and its fetch holds
166 of the fleet's burst refs, so every tally below is a git-derived proxy, recomputed
this run by re-executing the landed classifiers.

### Live census over this clone's 166 burst refs (re-run of `tests/test_lander_census.py`)

| Ground | Count this run | Share of named | Embedded counts (61e5190, 172 examined) |
|---|---:|---:|---:|
| files-outside-FILES (G1) | 16 | 45.7% | 20 |
| leak-email (G2) | 14 | 40.0% | 14 |
| empty-diff (G3) | 4 | 11.4% | 4 |
| leak-home/user (G4) | 1 | 2.9% | 1 |
| other (G5) | 0 | 0.0% | 2 |
| no-send-back-evidence | 131 | (ceiling) | 131 |
| **examined** | **166** | | 172 |

- Named send-backs: 35/166 = 21.1% (recomputed). No-evidence ceiling: 131/166 = 78.9%.
- Ranking is stable across both runs: G1 > G2 > G3 > G4 >= G5. The top ground is still
  files-outside-FILES five study generations after git21 measured it.

### Family cross-tab (this run; family = top-level paths the branch's diff touches)

| Family | Branches | Named send-backs | Grounds carried |
|---|---:|---:|---|
| superleader+tests | 82 | 14 | leak-email 12, leak-home/user 1, empty-diff 1 |
| studies | 11 | 9 (81.8%) | files-outside-FILES 9 (all of them) |
| docs | 20 | 2 | files-outside-FILES 2 |
| examples+tests | 9 | 1 | leak-email 1 |
| tests only / other mixes | 44 | 9 | files-outside-FILES 5, empty-diff 3, leak 1 |

- The studies family — this row's own family — has the worst landing record in the corpus:
  9 of 11 branches were sent back, every one for files-outside-FILES.
- leak-email, the #2 ground, is a superleader+tests-family phenomenon (12 of 14 cases);
  the added-lines scanner landed for exactly this shape.

### The 9 studies-family FIXes, with their own evidence (commit subjects)

Eight of the nine record the same cause: the brief carried no FILES heading and named the
sole path only in a CHANGE ONLY line — e.g. `t_2612101130120f893f` ("brief has no FILES
heading, CHANGE ONLY names this sole path (files_of returns [])"),
`t_2612101130123bac2a`-wave rows naming the allocation-table template. The ninth,
`t_261210113012b63195`, was sent back at round 3 for the same class even though the
branch's only file was the path the brief named. No studies-family send-back names a
content defect: no failed test, no leak, no empty diff.

### FIX-marker population over tests/ (re-measured; git11 measured 23 files)

| Measure | This run | git48's run (lineage 19a1a18) |
|---|---:|---:|
| Test files citing a burst_lander FIX round | 41 | 22 |
| Max round 1 / 2 / 3 | 23 / 7 / 11 | 13 / 1 / 9 |
| First-ground files-outside-FILES | 33 of 41 | 22 of 22 |
| Carrying a generic `NNNN passed` line | 29 of 41 (70.7%) | 22 of 22 (100%) |
| Row-specific `CHECK exit=0` | 2 of 41 (4.9%) | 1 of 22 (4.5%) |

### Root causes re-measured live at this HEAD (`files_of`, `brief_lint`)

| Input | `files_of` | `brief_lint.lint` |
|---|---|---|
| `## FILES` + `- studies/git49-...md (create)` (this row's brief shape) | `['studies/git49-builders-landing-lessons-1210.md']` | only `missing: OPEN` (the "Other open rows" heading is not an OPEN label) |
| `## FILES` + `- git49: studies/...md` (seat-prefixed, the git9/git21/git45 era) | `['git49']` | (not reached: allowlist names the seat) |
| CHANGE ONLY only, no FILES heading (the 9 studies rows) | `[]` | `missing: OPEN`, `missing: FILES`, `done when is thin` |

Counterfactual, measured: the old brief shape fails the already-landed four-part brief
lint at routing time (`missing: FILES`), so those 9 rounds were preventable before any
builder turn was spent; the seat-prefix sub-cause is still live in the parser at HEAD
(`_clean_entry` keeps only the first token of an entry).

## Findings

1. **The top ground is unchanged and is a brief-shape fault, not a builder-content
   fault.** files-outside-FILES is 16 of 35 named send-backs (45.7%) this run and 20 of 41
   in the landed census — the same ranking git21 and git48 measured. Every studies-family
   send-back (9 of 11 branches, 81.8%) is this ground, and their own commit evidence names
   the cause: no FILES heading, or a seat-prefixed FILES entry the parser reads as the
   seat name. The lander was right on every one of them; the briefs were wrong.

2. **The two live sub-causes of G1 need two different fixes, and this row's brief shows
   the template already moved.** (i) No-FILES-heading briefs: `files_of` returns `[]`
   without a FILES heading (`superleader/files_disjoint.py:284-286`), so the sole declared
   file is "outside FILES" — the 9 studies rows. The landed brief lint already fails such
   a brief at routing (`missing: FILES`), and the current brief template now carries an
   operative FILES entry, which `files_of` reads correctly (measured above). (ii)
   Seat-prefixed entries: `_clean_entry` at `:79-121` keeps only the first token, so
   `- git49: studies/x.md` claims the seat name as its allowlist — still live at HEAD, and
   the cause of git21's round-3 false positive. Fix (i) is brief-side and landed in
   template; fix (ii) is parser-side and is not landed.

3. **The studies family's 81.8% send-back rate is the cycle-41 headline and it is already
   falling for new-template rows.** This row's brief carries a plain-path FILES entry;
   `files_of` on it returns exactly the one path the branch changes, so the pre-READY
   bundle in the recipe is green on this row by construction (demonstrated in the check
   section). The measurable prediction: studies-family send-backs go to 0 for
   new-template rows, and that is the number the next census must confirm or refute.

4. **leak-email is the #2 ground and it is a family-specific, already-caught fault.** 14
   of 35 named (40.0%), 12 of them in superleader+tests branches — email literals in
   added lines. The landed scanner (`tests/test_added_lines_secret_scanning.py`, landed
   2026-12-10, commit 20a1ef4) catches exactly this shape before READY; no new tool is
   needed, only wiring it into the row's pre-READY bundle.

5. **Rounds are still paid for shape, and the FIXed population keeps growing.** 41 test
   files now cite a FIX round (git48 measured 22); max-round distribution 23/7/11; 33 of
   41 name an outside-FILES ground first. Each avoided round is one seat-hour
   (`AGENT_S = 3600` in `burst/supervisor.py`), so shape faults are the dominant
   seat-hour tax in the corpus.

6. **Proof shape improved slower than the grounds: 29 of 41 FIX-citing files (70.7%) still
   carry only the generic `NNNN passed` suite line; 2 of 41 (4.9%) carry a row-specific
   `CHECK exit=0`.** The land gate does not read SEEN content
   (`superleader/land_gate.py:145-147`) and `ready_note.seen` truncates at 300 chars
   (`superleader/ready_note.py`), so the weak line is well-formed. The ready-proof
   winner (bot posts `CHECK exit=0 <command>`) addresses this at the proof stage; it is a
   separate failure mode from the lander grounds and must not be conflated with them.

7. **Honest negatives.** (a) This clone's 166 refs are fewer than the refresh run's 182,
   so counts are comparable in ranking, not in level. (b) The no-evidence bucket
   (131/166 = 78.9%) is a ceiling on the first-try rate, not a measurement of it. (c)
   Board notes are gitignored; every tally is a git-derived proxy and says so. (d) The
   family cross-tab classifies by diff paths, not by brief family, so mixed-family rows
   land in the row that names their dominant path.

## Sources

Reference date for age classes: the study date above. Thresholds per the spec in
`tests/test_study_freshness_check.py:44-56`: tool/model/API sources must be dated within
60 days of the reference date; method sources within 2 years; an exactly-at-threshold
date is fresh. Every row below is an in-repo artifact read or re-executed live on the
study date; dates are the artifacts' own commit dates or the live run date. No external
fetch was available from this seat, so no external source is claimed.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Lander census tool + live rerun (this run) | 2026-12-10 | `tests/test_lander_census.py` (commit 61e5190), classifiers at :135-266 | tool (60d) | Ground counts and the exact-once classification rule re-executed over 166 refs |
| 2 | Census refresh test (prior live rerun, 182 examined) | 2026-12-10 | `tests/test_lander_census_refresh.py` (commit 33c940d) | tool (60d) | The comparison lineage; shows the ref-set caveat in Finding 7 |
| 3 | Files-disjoint parser | 2026-12-08 | `superleader/files_disjoint.py` (commit 34de7b2), `files_of` :405-414, `_clean_entry` :79-121, no-heading rule :284-286 | tool (60d) | Both live G1 sub-causes, re-measured at HEAD |
| 4 | Brief lint (four-part gate) | 2026-12-08 | `superleader/brief_lint.py` (commit 298aad1), `lint` :154-240 | tool (60d) | The routing-time counterfactual: the old brief shape fails before a builder turn |
| 5 | Added-lines secret-scanning test | 2026-12-10 | `tests/test_added_lines_secret_scanning.py` (commit 20a1ef4) | tool (60d) | The already-landed leak-email / leak-home pre-READY catch the recipe reuses |
| 6 | Land gate | 2026-12-09 | `superleader/land_gate.py` (commit 2bc5454), `decide` :110-159 | tool (60d) | Why a weak SEEN line still lands, and why a FIX after READY holds |
| 7 | Ready note | 2026-12-08 | `superleader/ready_note.py` (commit 8d95d45) | tool (60d) | SEEN content is unconstrained and truncated at 300 chars |
| 8 | Study freshness checker + dating spec | 2026-12-10 | `tools/study_freshness_check.py` (commit 1a4a4c6); spec `tests/test_study_freshness_check.py:44-56` | tool (60d) | The age classes this file's own sources are judged by |
| 9 | Builder landing lessons study (git21) | 2026-12-10 | `studies/builder-landing-lessons-1210.md` (commit bf36bc2) | method (2y) | The one-row study this file extends; its G1 false positive is sub-cause (ii) |
| 10 | Lander first-try rate study (git48) | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` (commit 29687f4) | method (2y) | The ceiling/prediction method and the cross-tab this run re-measures |
| 11 | Lander round economics study (git11) | 2026-12-10 | `studies/lander-round-economics-1210.md` (commit aeebbb8) | method (2y) | The round-marker measurement method, re-run here over 41 files |
| 12 | Memory playbook (do-not-repeat lookup) | 2026-12-10 | `skills/superleader/references/memory-playbook.md` (commit 7525ed8) | method (2y) | The EXISTING-first step: no refuted overlap with a live family cross-tab |

## Foundational methods (not counted in the dated tally above)

- Exact-once classification: a census counts each branch in exactly one ground and its
  no-evidence bucket is an upper bound on any rate, never a measurement. This is the
  landed census's own definition (`tests/test_lander_census.py:252-266`), restated so the
  findings above are not read as a first-try rate.
- Reuse-before-build: a refuted or already-landed approach is looked up before new code
  (memory playbook rule 3, `do_not_repeat` in `superleader/ledger.py:116`). Applied here:
  the recipe reuses the landed census, parser, lint, gate and scanner; it builds nothing.
- A check must fail red before it is trusted: the recipe's first step is specified red
  first (S07), so a fix that cannot be shown failing on the old brief shape is not a fix.

## Ranked recipe

### Criteria (stated before scoring; weights sum to 1)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Named rounds prevented (prevalence-weighted) | 0.35 | Catches the grounds that actually fired: G1 16 + G2 14 + G3 4 of 35 named |
| C2 False-positive safety | 0.20 | A valid push is never blocked; read-only or additive checks only |
| C3 Build cost (reuse in tree) | 0.15 | Reuses landed modules and tests; no new subsystem |
| C4 Red-green testability | 0.15 | Fails red today on the measured root cause, passes green after the fix |
| C5 Family / ground coverage | 0.15 | Covers the studies family's G1 and the superleader+tests family's G2/G3 |

### Options scored

| Option | C1 (0.35) | C2 (0.20) | C3 (0.15) | C4 (0.15) | C5 (0.15) | Weighted |
|---|---|---|---|---|---|---|
| A. Routing-time FILES-shape gate: `brief_lint` requires an operative FILES entry that is a concrete path; a seat-prefixed entry or a CHANGE-ONLY-only brief fails before assignment | 5 | 4 | 4 | 5 | 2 | 4.20 |
| B. Pre-READY bundle on every row: `files_of(brief)` vs `git diff --name-only origin/main...HEAD` + non-empty diffstat + the landed added-lines leak scan | 4 | 5 | 5 | 5 | 5 | 4.65 |
| C. Row-specific `CHECK exit=0 <command>` as the SEEN/READY default (ready-proof winner) | 1 | 4 | 4 | 4 | 1 | 2.50 |
| D. Parser root cause: `_clean_entry` keeps the full path after a seat prefix (`- git49: studies/x.md` claims `studies/x.md`) | 4 | 4 | 3 | 5 | 2 | 3.70 |
| E. REJECTED: embed the study in a tests/ READY-PATCH to dodge the FILES check (the git9/git45 workaround) | 1 | 2 | 3 | 2 | 1 | 1.65 |

Score rationale, tied to the findings: B wins C1+C5 because it is the only option covering
G1+G2+G3 together (34 of 35 named grounds, 97.1%) using only in-tree pieces — the parser,
the diff and the landed scanner (Findings 1-4) — and it is read-only (C2=5). Its C1 is 4
rather than 5 because it depends on the builder running it; A scores C1=5 because it is
enforced at routing, but it covers only G1 (C5=2) and needs a code change (C3=4). A and B
are complementary, so the sequence is A then B: A makes the right brief shape the default,
B catches whatever still slips through and is available today with no code. D fixes
sub-cause (ii) at the root but is one parser change with no coverage of G2/G3. C is a real
failure mode but belongs to the proof stage (Finding 6): it does not touch the lander
grounds, so it prevents close-gate holds, not send-back rounds. E is rejected because it
converts a lander round into a lead apply-round, leaves the named file unlanded, and is
the exact "hide the fault" shape the do-not-repeat ledger exists to stop.

### Winner

**Option B — the pre-READY bundle — as the builder-executable change for cycle 41, with
Option A sequenced immediately after it at routing time.** Concretely, before any SEEN or
READY note, the builder (or the bot) runs three read-only checks and pastes their output:
(1) `files_of(brief)` equals the set from `git diff --name-only origin/main...HEAD`; (2)
`git diff --stat origin/main...HEAD` is non-empty; (3) the added-lines scan is clean. Red
on any one means the row is not READY; the fix is to the brief or the branch, never to the
check.

### Measurable check (re-runnable on any row; this row's own output below)

```
files_of(brief) == changed_paths && diffstat_non_empty && leak_scan_clean
```

- Red demo on the measured root cause: a brief with no FILES heading gives `files_of ->
  []`, which cannot equal a one-file diff; a seat-prefixed entry gives `['git49']`, same
  failure. Both are the live G1 sub-causes (Findings 1-2).
- Green on new-template rows: this row's brief gives
  `['studies/git49-builders-landing-lessons-1210.md']`, the branch changes exactly that
  path, the diffstat is non-empty and the added-lines scan is clean (check section).
- Outcome measure for the next census run: studies-family named send-backs 0 on
  new-template rows and files-outside-FILES no longer the top ground (target named rate
  <= 10%, from 21.1%). Compare rankings across ref sets, per the census caveat.

### First executable step (follow-up builder row, Option A)

- File: `tests/test_brief_files_shape.py` (new) — red first: a CHANGE-ONLY-only brief and a
  seat-prefixed FILES brief both fail the new lint rule, while this row's brief shape
  passes; then extend `superleader/brief_lint.py` with the FILES-shape rule (entries must
  be concrete paths; a leading `seat:` token is flagged) until the tests go green.
- Check: `python3 -m pytest -q tests/test_brief_files_shape.py` must fail before the rule
  and pass after; then `python3 -m pytest -q` for the full suite. Option B needs no code:
  it is the three-line bundle above wired into the landing checklist
  (`docs/howto/landing.md`, a planner-owned file — not this row's).

## Row note (handoff)

- Branch: `burst/t_2612102048073cefad`. At push, post `SEEN:` with this row's CHECK
  outputs, then `READY burst/t_2612102048073cefad <pushed tip sha>` (the land gate's
  required order and sha match; `superleader/land_gate.py:110-159`).
- Prior work reused: census classifiers and counts (61e5190), census refresh (33c940d),
  git21/git48/git11 studies, files-disjoint parser, brief lint, land gate, ready note,
  added-lines scanner, freshness spec. Gap measured: a live census re-run cross-tabulated
  by row family, the two live G1 sub-causes re-measured at HEAD, and the routing-time
  counterfactual. Nothing was built; no module was edited.
- First executable step for the follow-up row: `tests/test_brief_files_shape.py` red,
  then the FILES-shape rule in `brief_lint.py`, then the pre-READY bundle in the landing
  checklist; re-run the census to measure the outcome.
- Only file changed on this branch: `studies/git49-builders-landing-lessons-1210.md`.

## FILES

studies/git49-builders-landing-lessons-1210.md (new, this file only)

## Check line

CHECK (brief): `test -s studies/git49-builders-landing-lessons-1210.md && grep -c "202"
studies/git49-builders-landing-lessons-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py
studies/git49-builders-landing-lessons-1210.md` (must exit 0; every dated source inside
its age threshold)
CHECK (recipe, this row's own run): `files_of(brief)` =
`['studies/git49-builders-landing-lessons-1210.md']`; `git diff --name-only
origin/main...HEAD` lists exactly that path; `git diff --stat origin/main...HEAD`
non-empty; added-lines scan clean. Baseline suite before this file: 4203 passed, 4
skipped, 206 xfailed; this row changes no code, so the full suite must stay green.