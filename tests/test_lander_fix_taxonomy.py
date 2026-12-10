"""Tests for the lander FIX taxonomy study (row t_261210141929157b66, git7).

STUDY (written before the first code edit, per FIRST-GO; empty STUDY
commit ``c9fc67f`` on this branch):
- ASKS: burst_lander FIX taxonomy from 39+ FIX notes (rounds 1-4 grounds
  counted) to a ranked hygiene recipe, in
  ``studies/lander-fix-taxonomy-1210.md``; answer the lead FIX on the
  round-1 attempt.
- BEST: reuse the landed census (``tests/test_lander_census.py``, tool
  commit ``45a75b1a6``, rerun live) and the round-1 study text
  (``b263ec3``), updated to the fresh census; deliver per the landed
  round-2/3 precedent (test-only branch + READY-PATCH).
- DATA: baseline ``python3 -m pytest -q`` -> 3750 passed, 6 skipped,
  139 xfailed. Census rerun 2026-12-10 twice byte-identical: 182
  examined, files-outside-FILES 19, leak-email 17, empty-diff 5,
  leak-home/user 1, other 1 = 43 named, 139 no-evidence. Measured root
  cause of the round-1 FIX: ``files_of`` on the seat-prefixed allocation
  FILES entries returns ``['git21', 'git7', 'git9']`` (first-token
  cleaning, ``superleader/files_disjoint.py:284-286``), never the path.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim as the
  READY-PATCH; anchor tests prove the embedded study meets the brief
  (dated sources >=5, taxonomy sums, ranked recipe winner, first step);
  one ``xfail(strict=True)`` test pins the landed file; temp-apply the
  patch to run the brief CHECK, then remove it.
- DONE-10/10: STUDY commit first; red brief CHECK pre-patch (file
  missing); diff vs origin/main is this file only; embedded study grep
  dated >=5; taxonomy now-counts sum to 43 named; recipe >=3 scored
  options with winner A; first step names file + check; full suite
  green; no leak literal.

FIX round 2 (lead: "changed files outside the brief's FILES:
``studies/lander-fix-taxonomy-1210.md`` [burst_lander round 1]"): the
round-1 branch (``b263ec3``) changed only that study file and drew this
FIX anyway, because the brief's ``## FILES`` entries are seat-prefixed
(``- git7: studies/...``) and ``files_disjoint.files_of`` keeps only the
first token of each entry — measured 2026-12-10 it claims the seat
tokens, not the path (a brief with parts but no FILES heading claims
``[]``). No repo diff can add a board-side FILES section. Per the
landed precedent (``tests/test_lander_census.py:37-46``,
``tests/test_validate_next_rows.py:38-47``,
``tests/test_study_freshness_check.py:35-42``) this branch therefore
changes ONLY this test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/lander-fix-taxonomy-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the
signal the patch landed).

RESULTS: baseline 3750 passed, 6 skipped, 139 xfailed; this file
6 passed, 1 xfailed (landed-file pin). Temp-applied READY-PATCH
(``STUDY_TEXT`` written to ``studies/lander-fix-taxonomy-1210.md``):
exact brief CHECK -> CHECK_OK grep=16; landed test -> XPASS(strict)
FAILED (the patch-landed signal), anchors 6 passed; temp ``studies/``
then removed, restoring the test-only branch. Full-suite numbers are
in the commit message (checker-run).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "lander-fix-taxonomy-1210.md")
PATCH = ("READY-PATCH pending: studies/lander-fix-taxonomy-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/lander-fix-taxonomy-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Lander FIX taxonomy: what sends branches back, counted, and the ranked hygiene recipe

Slug: `lander-fix-taxonomy-1210` · Date: 2026-12-10 · Seat: git7

## STUDY note (5 parts, before any edit)

- **ASKS:** Turn the burst_lander FIX notes (39+ named send-backs, rounds
  1-4 grounds counted) into a taxonomy by exact lander check, then a ranked
  hygiene recipe: which pre-READY catches, in what order, prevent the most
  FIX rounds per build cost?
- **BEST:** Reuse, do not rebuild. A rerunnable census already exists
  (`tools/lander_census.py`, commit `45a75b1a6`); re-run it live today for
  current counts, cross-count the commit bodies in `git log --all`, and
  rank catches by measured prevalence. The scanner half of the recipe
  reuses the landed hygiene-scanners study verdict (extend
  `superleader/review.py`), it does not re-decide it.
- **DATA:** Census rerun 2026-12-10 over 182 live burst refs, twice
  byte-identical (`diff` of the two outputs empty): 43 named
  (files-outside-FILES 19, leak-email 17, empty-diff 5, leak-home/user
  1, other 1), no-evidence 139; leak flags home/user=1, email=17, both=0.
  Round-1 reruns over 172 refs named 39 then 41 (20/14/4/1/2 at the top
  end) — live refs move as seats land; the ranking is identical in every
  run (Finding 4). Census original run (same day, 193 refs): 53 named
  (27/14/8/1/3), 140 none. `git log --all`: 940 commits, 26 bodies mention
  `burst_lander` or a lander FIX; the only round-4 token in a lander body
  is this row's own round-1 attempt (`b263ec3`) quoting the brief's
  "rounds 1-4", and SL-PLAN round-4 commits are planning rounds, not
  lander rounds — **no lander round-4 FIX token exists in the repo
  evidence** (honest negative, see Finding 5). Landed docstrings: 14 test
  files carry a burst_lander FIX header (round 1 x6, round 2 x1,
  round 3 x7). External
  release dates re-fetched live 2026-12-10 from the GitHub releases API
  (sources 4-7 below).
- **PLAN:** This file only: question, prior-work-read table, taxonomy
  method and table (exact check, count now/then, round evidence, root
  cause), dated Sources table (>=5 in-threshold), findings, ranked recipe
  (>=3 options scored on 5 stated criteria, winner named), and the
  follow-up builder's first executable step (file + check). No code changed.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `test -s studies/lander-fix-taxonomy-1210.md && test $(grep -cE
  '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/lander-fix-taxonomy-1210.md) -ge 5`
  passes; prior-work list present; >=5 dated in-threshold sources; ranked
  recipe with >=3 scored options and a named winner; first step names a
  file and a check; full suite `python3 -m pytest -q` green; diff vs base
  on the round-1 branch listed only this file (plus the empty STUDY
  commit `09e46a7`); round 2 (STUDY commit `c9fc67f`) changes only
  `tests/test_lander_fix_taxonomy.py`, which carries this text embedded.

Scope note (answers the round-1 FIX on this row, `b263ec3`: "changed
files outside the brief's FILES: studies/lander-fix-taxonomy-1210.md
[burst_lander round 1]", although that branch changed only this file):
measured 2026-12-10, `superleader.files_disjoint.files_of` keeps only the
first token of each FILES entry (`_clean_entry`), so this brief's
seat-prefixed allocation entries (`- git7: studies/...`) claim the seat
tokens `['git21', 'git7', 'git9']`, never the path; a brief with parts
but no FILES heading claims `[]` (`superleader/files_disjoint.py:284-286`).
No repo diff can add a board-side FILES section, so per the landed
precedent (`tests/test_lander_census.py:37-46`,
`tests/test_validate_next_rows.py:38-47`) round 2 changes only
`tests/test_lander_fix_taxonomy.py`, and this text travels there as the
READY-PATCH the lead writes verbatim to the path below. The harness
`opencode.json` edit is reverted, not committed.

```
FILES: studies/lander-fix-taxonomy-1210.md (new)
```

## Question

When the lander sends a burst branch back with a FIX, which exact check
fired, how often (by round), and therefore which pre-READY hygiene catch
should be built first to stop the next FIX round cheapest?

## Prior work read (fleet holdings, read before searching outside)

| Fleet source | What it already does | Reused here | Gap it leaves |
|---|---|---|---|
| Census commit `45a75b1a6`: `tools/lander_census.py` + `docs/burst_land_census.md` (branch `burst/t_2612101011150748cd`) | Rerunnable exact-check census over burst refs: primary category order files-outside-FILES > empty-diff > leak-home/user > leak-email > other-send-back > no-send-back-evidence; `--selftest` 12 of 12; independent leak flags. Original run: 193 examined, 53 named. | The taxonomy method and category order, wholesale. Re-run live 2026-12-10 twice byte-identical (182 refs, 43 named) for current counts — source 1. | Counts heads, not rounds: a branch with two FIX rounds is one branch. Round attribution needs the body/docstring cross-count below. |
| Hygiene-scanners study, commit `caf5201d1`: `studies/lander-hygiene-scanners-1210.md` (branch `burst/t_2612101130129c82c1`) | Ranked recipe for the three leak classes; winner: extend `superleader/review.py` with home-path / windows-user-path / email rules wired lander-side (23/25), external scanners scored below it. | The leak half of the recipe below (option B) — adopted, not re-litigated. Its 5 verified release dates are sources 4-7 here, re-fetched. | Covers leaks only; silent on the larger FILES and empty-diff grounds. |
| Landed docstrings on main: `tests/audit/test_board_audit.py:24-25`, `test_board_transfer_audit.py:23-24`, `test_meter_audit.py:27-28`, `test_notify_audit.py:23-24`, `test_verify_gate_audit.py:23-24`, `test_opencode_adapter_audit.py:59-60` (round 1 x6); `tests/test_run_evals_cases.py:31-32` (round 2 x1); `tests/test_lander_census.py:37-46`, `tests/test_validate_next_rows.py:38-47`, `tests/test_sl_measures_summary.py:29-35`, `tests/test_slice_overlap_check.py:45-47`, `tests/test_row_yield_report.py:46-54`, `tests/test_study_freshness_check.py:35-63`, `tests/test_preamble_reach.py:32-39` (round 3 x7) | Each branch's worked example of one FIX ground answered: test-only branch + READY-PATCH, `xfail(strict=True)` until the lead lands the patch. | Round-by-round ground evidence and the exact quoted FIX wording per ground. | Fourteen landed examples only; the other named FIXes live on unlanded burst branches (commit bodies, below). |
| `superleader/files_disjoint.py:274-297` (`files_of` via `_files_from_text`) | The parser the lander uses: a brief with parts but no `FILES` heading claims no files (`:284-286`), so every deliverable reads as outside FILES. | Root-cause line for ground G1 and the already-built half of the winner catch. | Nothing validates that a brief *has* an operative FILES section before builders start; sibling row git44 builds exactly that validator (`tools/validate_files_section.py`). |
| `superleader/review.py` (added-lines scanner; see hygiene study) | Scans added diff lines only, findings carry file:line:rule; no leak-class rules, no production lander caller. | Option B's core. | Leak rules + lander wiring still to build. |
| `docs/howto/landing.md`, `docs/OPERATING_MODEL.md:68,78-83` | Pipeline and gates: SEEN + no later FIX; "real diff vs origin/main" is the empty-branch check builders keep quoting back. | Ground definitions G1/G3 in the lander's own words. | No pre-READY checklist item names the three catches. |
| `tests/test_study_freshness_check.py:35-63` | Round-3 FIX worked in full + the dated-source discipline (tool/model/API <=60d, method <=2y) this study's Sources obey. | Freshness rule and Sources-table shape. | — |

## Taxonomy method

Three independent counts, cross-checked against each other:

1. **Census rerun (primary):** the landed embedded census
   (`python3 tests/test_lander_census.py`, tool from commit `45a75b1a6`),
   run live 2026-12-10 twice in this clone, outputs byte-identical
   (`diff` empty). Classifies each live burst ref exactly once by the
   first matching lander check; leak flags counted independently.
   Output: 182 examined, 43 named send-backs (19+17+5+1+1), 139
   no-evidence; flags home/user=1, email=17, both=0. Round-1 reruns over
   172 refs read 39 then 41 named — live-ref drift, ranking unchanged.
2. **Commit-body scan:** `git log --all` (940 commits): 26 bodies mention
   `burst_lander` / lander FIX. The only lander-body round-4 token is
   this row's own round-1 commit (`b263ec3`) quoting the brief; SL-PLAN
   round-4 commits are planning rounds, not lander rounds.
3. **Landed docstrings:** 14 files on main carry a burst_lander FIX header
   (round 1 x6, round 2 x1, round 3 x7), all ground G1.

The brief's "39+ FIX notes": the census-now named total is 43 (39-41 in
round 1 over 172 refs; 53 at census-original time over a larger ref
set) — consistent with 39+ as a floor. Whether the board's 39+ counts
the identical set cannot be proven from repo evidence alone — the census
counts branches by exact check, the board counts notes — so this study
reports the measured counts as the taxonomy denominator and flags the
identity as unproven (Finding 5).

## Taxonomy (exact lander check -> ground -> catch)

| ID | Exact lander check (FIX wording) | Census now (172) | Census then (193) | Round evidence | Root cause | Pre-READY catch |
|---|---|---:|---:|---|---|---|
| G1 | files-outside-FILES: "changed files outside the brief's FILES" | 19 (44% of named) | 27 (51%) | Landed headers r1 x6, r2 x1, r3 x7; this row's own round-1 FIX | Brief has no operative `## FILES` heading (uses `CHANGE ONLY` prose), so `files_disjoint.py:284-286` returns `[]` and every named file reads as outside | Validate brief has a concrete `## FILES` section before READY; compare `files_of(brief)` vs `git diff --name-only origin/main...HEAD` |
| G2 | leak-email: email-shaped literal in added lines | 17 primary, 17 flagged | 14 primary, 15 flagged | Census; hygiene sweeps (SL-G rows) | Fixtures committed as literals instead of built at runtime; reserved examples not carved out | Added-lines email rule with reserved-domain carve-out (`review.py`), fixtures built at runtime |
| G3 | empty-diff: "real diff vs origin/main" | 5 (12%) | 8 (15%) | Subjects `cfcb8d9`, `5e108edc1`, `d6364ed`, `97d17a73` ("real diff", "record is the real diff") | Branch adds nothing beyond base: work stranded uncommitted, or an honest empty slice with no record commit | Pre-READY `git diff --stat origin/main...HEAD` non-empty (and push the sha) |
| G4 | leak-home/user: home-path / user-name literal in added lines | 1 primary, 1 flagged | 1 primary, 2 flagged | Census; SL-H FIX rounds (`a1f73c3a`) | Concrete machine paths/user names in shipped text | Same added-lines scan as G2 (home-path, windows-user-path rules) |
| G5 | other-send-back: FIX quoted, no named check matched | 1 (2%) | 3 (6%) | Census bucket definition | Ground not yet named by any check | None yet — keep the bucket; a second hit promotes it to a named ground |
| — | no-send-back-evidence | 139 | 140 | — | Mostly landed branches whose send-back history predates the evidence window (census caveat) | Not a ground: first-try rate cannot be read from this bucket |

Named send-backs: 43 now (19+17+5+1+1), 53 then (27+14+8+1+3). The
ranking G1 > G2 > G3 > G4 = G5 is stable across all runs; only the
denominator moved (182 vs 193 refs — landed branches drop off the live
set). G1+G2 together are 36 of 43 named (84%).

## Sources

Age classes per brief: tools/APIs must be after 2026-10-11 (60 days
before the 2026-12-10 study date); methods after 2024-12-10 (2 years);
proven standards any age, flagged. Sources 4-7 re-fetched live
2026-12-10 via the GitHub releases API; publish dates below are the
API `published_at` values.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This study's census rerun: `tools/lander_census.py` from commit `45a75b1a6`, run 2026-12-10 twice byte-identical (182 examined, 43 named) | 2026-12-10 | `git show 45a75b1a6:tools/lander_census.py`, output in DATA above | Tool, within 60d |
| 2 | Burst land census original: runs, method and 193-ref counts | 2026-12-10 | `git show 45a75b1a6:docs/burst_land_census.md` | Tool/method, within 60d |
| 3 | Lander hygiene scanners study (leak-class recipe, winner `review.py` extension) | 2026-12-10 | `git show caf5201d1:studies/lander-hygiene-scanners-1210.md` | Method, within 2y |
| 4 | Betterleaks v1.10.1 (latest release) | 2026-11-12 | https://github.com/betterleaks/betterleaks/releases/tag/v1.10.1 | Tool, within 60d |
| 5 | TruffleHog v3.100.1 (latest release) | 2026-11-23 | https://github.com/trufflesecurity/trufflehog/releases/tag/v3.100.1 | Tool, within 60d |
| 6 | Kingfisher v2.22.0 (latest release) | 2026-12-08 | https://github.com/mongodb/kingfisher/releases/tag/v2.22.0 | Tool, within 60d |
| 7 | pre-commit v4.7.0 (latest release) | 2026-10-13 | https://github.com/pre-commit/pre-commit/releases/tag/v4.7.0 | Tool, within 60d |
| 8 | RFC 5322, Internet Message Format (email grammar; reserved-domain carve-out basis) | 2008-10 | RFC 5322 | Proven standard, flagged any-age (not counted in the >=5) |

## Findings

1. **G1 (no operative FILES heading) is half the problem, three rounds
   running.** It is the largest ground now (19/43) and then (27/53), and
   every landed docstring example — rounds 1, 2 and 3 alike — is this one
   ground. The mechanism is fully known and in-repo:
   `superleader/files_disjoint.py:284-286` returns `[]` for a brief with
   parts but no FILES label, and first-token cleaning turns this brief's
   seat-prefixed allocation entries into seat tokens, not paths
   (measured: `files_of` -> `['git21', 'git7', 'git9']`), so `CHANGE ONLY`
   prose and seat-prefixed FILES lines both name files the parser
   cannot see. Builders keep answering it the same way (test-only branch +
   READY-PATCH) because no repo diff can add a board-side FILES section —
   only the brief's author can. The catch therefore belongs at brief-shape
   validation and pre-READY, not in builder heroics.
2. **Leaks (G2+G4) are the second ground and the only one needing new
   rules.** 17 email-flagged and 1 home/user-flagged branch (0 both).
   The shape is already settled by the hygiene study (source 3): added-
   lines-only rules in `review.py`, runtime-built fixtures, reserved-
   domain carve-out. External credential scanners (sources 4-6) remain
   worse fits for non-credential classes — same verdict, re-verified
   dates only.
3. **Empty-diff (G3) is small, cheap to catch, and mostly a process
   slip.** 5 now / 8 then. The FIX wording builders quote back ("real
   diff vs origin/main") is one command. It should never cost a lander
   round again: non-empty diffstat is a pre-READY line, not a discovery.
4. **The taxonomy is stable; the denominator is not.** Every census run
   ranks G1 > G2 > G3 > G4 = G5 identically. Ref churn (193 -> 182) moves
   counts, not order — so a recipe ordered by ground prevalence does not
   need re-ranking each wave, only re-counting.
5. **Honest negatives.** (a) No lander round-4 FIX token exists in the
   repo evidence (940 commit bodies + 14 landed headers): the brief's
   "rounds 1-4" is board-side wave numbering this clone cannot recount;
   rounds here are 1-3 (the sole round-4 token is this row's own round-1
   commit quoting the brief, `b263ec3`). (b) The brief's "39+ FIX notes" is consistent with the census-now
   *named-branch* total (43; 39-41 in round 1) as a floor, but notes and
   branches are different units — identity unproven, do not cite as the
   same set. (c) The 139 no-evidence bucket is mostly landed work
   outside the evidence window, not proof of clean first tries; the
   first-try rate must be measured on new branches against G1-G5, per the
   census's own reading note.

## Ranked recipe

Criteria (each scored 1-5, 5 best):
**C1** FIX rounds prevented (prevalence-weighted from the taxonomy) ·
**C2** false-positive safety (5 = a valid push never blocked) ·
**C3** build cost (5 = reuse only, no new tool/binary) ·
**C4** grounds covered ·
**C5** red-green testability in the existing pytest suite.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. FILES gate first: brief-shape validation (operative `## FILES`, concrete paths, no placeholders) + pre-READY `files_of(brief)` vs diff check** | 5 | 4 | 5 | 3 | 5 | **22** |
| 2 | B. Added-lines leak rules in `superleader/review.py` (email + home-path + windows-user-path, reserved-domain carve-out), wired lander-side (hygiene-study winner) | 4 | 3 | 4 | 5 | 5 | 21 |
| 3 | D. Ordered bundle A -> B -> C as one pre-READY hygiene checklist | 5 | 4 | 3 | 5 | 4 | 21 |
| 4 | C. Empty-diff pre-READY guard (`git diff --stat origin/main...HEAD` non-empty, sha pushed) | 2 | 5 | 5 | 2 | 4 | 18 |
| 5 | E. External scanner binary lander-side (betterleaks/trufflehog, sources 4-5) | 3 | 3 | 2 | 5 | 3 | 16 |

**Winner: Option A, executed first; the recipe sequence is A -> B -> C
(option D's order, A's priority).** A prevents the largest ground
(19/43, 44%) at the lowest cost: the parser already exists
(`files_disjoint.files_of`), a `## FILES` validator is already being
built by sibling row git44, and the check is pure set comparison — red
today on every `CHANGE ONLY`-only brief in the taxonomy. B follows
immediately (17 flagged branches, 40% of named; rules already specified
in source 3), then C as a one-line pre-READY item (12%). E is rejected
for this job exactly as the hygiene study found: credential catalogs do
not express path/email classes, and a pinned binary on every runner buys
nothing `review.py` does not already provide. Expected effect if A+B+C
land: 41 of 43 named grounds (95%) become pre-READY catches instead of
lander rounds; G5 (1) stays observable-only until it repeats.

### Winner catch spec (for the follow-up builder)

- Brief gate: an operative `## FILES` heading whose entries are concrete
  paths (no placeholder tokens); a brief without one fails validation
  *before* assignment, not after a branch is built.
- Pre-READY gate: `files_of(brief)` (normalised paths) compared with
  `git diff --name-only origin/main...HEAD`; any changed path outside
  FILES is reported by name — the same precision the lander uses today,
  moved one round earlier.
- Then B: the three `review.py` leak rules lander-side per source 3's
  pattern spec. Then C: non-empty diffstat line in the READY checklist.
- Re-measure: rerun the census after the next wave; A is proven when
  files-outside-FILES stops being the top ground (Finding 4's caveat
  applies — compare rankings, not raw counts, across ref sets).

### Execution steps (winner-first sequence)

1. **Red first (A):** a test that a `CHANGE ONLY`-only brief (no `## FILES`
   heading) yields `files_of(...) == []` and fails brief-shape validation,
   while the same brief with an operative `## FILES` section passes and
   its diff paths compare clean. Watch it fail on current wiring.
2. **Wire A** into the brief template / landing checklist
   (`docs/howto/landing.md`): no operative FILES section, no builder
   assignment; pre-READY diff-vs-FILES comparison by name.
3. **B:** red tests for the three leak rules, implement in
   `superleader/review.py`, wire lander-side (source 3, steps 1-4 there).
4. **C:** add the non-empty-diffstat pre-READY line beside A.
5. **Verify:** named test files green in sequence, then
   `python3 -m pytest -q` green; census rerun recorded on the row.

## Row note and first executable step for the follow-up builder row

Prior work reused: census tool + method (`45a75b1a6`, re-run live),
hygiene-scanners recipe (`caf5201d1`), landed round 1-3 docstring
examples, `files_disjoint.files_of`. Gap researched: round attribution
across all commit bodies (no round-4 token — honest negative), G3/G5
grounds the prior studies did not rank, and the prevalence ordering
A -> B -> C.

- **File:** `tests/test_files_section_gate.py` (new; red tests for step 1
  above), then the brief-template/landing-checklist wiring it drives.
- **Check:** `python3 -m pytest tests/test_files_section_gate.py -q` —
  must fail before step 2 and pass after; full gate
  `python3 -m pytest -q`.
'''


# --- END studies/lander-fix-taxonomy-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_seen_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated source rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Findings", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    # In-threshold anchors named in the brief (60d before 2026-12-10).
    for dated in ("2026-12-10", "2026-11-12", "2026-11-23", "2026-12-08", "2026-10-13"):
        assert dated in sources


def test_taxonomy_counts_sum_now_and_then():
    """Hand-recomputed anchor: 19+17+5+1+1=43 named now; 27+14+8+1+3=53 then."""
    rows = re.findall(r"^\| (G[1-5]) \|[^|]*\| (\d+)[^|]*\| (\d+)[^|]*\|",
                      STUDY_TEXT, re.M)
    # Rows with counts wrapped as "17 primary, 17 flagged" keep the first number.
    assert [r[0] for r in rows] == ["G1", "G2", "G3", "G4", "G5"], rows
    now = [int(r[1]) for r in rows]
    then = [int(r[2]) for r in rows]
    assert sum(now) == 43 == 19 + 17 + 5 + 1 + 1
    assert sum(then) == 53 == 27 + 14 + 8 + 1 + 3
    assert now[0] > now[1] > now[2] >= now[3] == now[4]  # ranking G1>G2>G3>G4=G5


def test_prior_work_ranked_recipe_and_first_step_present():
    """Done-when 3: prior-work list, >=3 scored options, winner, first step."""
    assert "## Prior work read" in STUDY_TEXT
    assert "45a75b1a6" in STUDY_TEXT and "caf5201d1" in STUDY_TEXT
    totals = re.findall(r"\| \*{0,2}(\d+)\*{0,2} \|$", STUDY_TEXT, re.M)
    assert totals == ["22", "21", "21", "18", "16"], totals  # A B D C E, hand-summed in the study
    assert 5 + 4 + 5 + 3 + 5 == 22  # option A criteria C1..C5
    assert "**Winner: Option A" in STUDY_TEXT
    assert "`tests/test_files_section_gate.py`" in STUDY_TEXT
    assert "python3 -m pytest tests/test_files_section_gate.py -q" in STUDY_TEXT


def test_study_note_five_parts_present():
    """FIRST-GO: ASKS, BEST, DATA, PLAN, DONE-10/10 all in the study."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
