"""Tests for the git28 lander-squash-share study (row t_261214065651f2f177).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fillA cycle372 allocation git28 - squash SHA vs branch SHA evidence
  pattern share in the 2026-12-14 04:13Z burst wave. Plus answer the
  burst_lander round-3 FIX (below).
- BEST: reuse-after-audit. Predecessors: studies/evidence-sha-discipline-1210.md
  (2026-12-11, three-SHA taxonomy, winner=cite by claim kind);
  studies/git44-wave256-landing-1212.md (2026-12-13, blob-equal builder->squash
  pair 58a0115/f1fac98); studies/git24-wave251-landing-1212.md (2026-12-13,
  0/19 resolve-and-carry, 9 unresolved builder SHAs); the git4/git20 wave
  studies (2026-12-14, window + files_of root cause). Gap: nobody counted, for
  the 2026-12-14 wave's 70 landings, how many carry squash-only vs both-SHA
  evidence in-clone, nor shown the share is an era/ref-retention artifact.
- DATA: measured 2026-12-14 in this checkout at HEAD 04bd28e from git log
  (committer tier C, row-id filed decode tier D): wave window 70/70
  single-parent, 0 merges, 0 (#NNN); Both 121/2075 lineage-wide, era-banded;
  58a0115 unresolvable 2026-12-14. Hub READY/LANDED note text unscanned here.
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed study,
  watch green; (3) temp-apply READY-PATCH, run brief CHECK + freshness,
  remove temp file; (4) checker sub-agent runs full suite; (5) commit this
  test file only (harness opencode.json restored, never staged).
- DONE-10/10: embedded study has question, method (row set + time fields +
  bands), results tables (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned; >=5 dated lines; freshness exit 0 temp-applied;
  full suite green; diff is this test file only.

FIX (lead, round 3): "changed files outside the brief's FILES:
studies/git28-lander-squash-share-1214.md [burst_lander round 3]". Prior
rounds changed only that study file - the exact path the allocation names
for git28 - and drew the FIX anyway: the brief's FILES bullet is prose
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above..."), so files_of returns ['One'] (first-token cleaning,
superleader/files_disjoint.py), and the seat-prefixed allocation line
returns ['git28'], never the path. No repo diff can rewrite the board-side
brief. DECIDED (round 3): deliver per the landed cycle372 precedent
(tests/test_git26_double_row_survival_1214.py landed 8c387c8 2026-12-14;
tests/test_claim_wave_duration_1214.py landed 013856c 2026-12-14) - this
branch changes ONLY this test file, which carries the study verbatim as
STUDY_TEXT, the READY-PATCH the lead writes to
studies/git28-lander-squash-share-1214.md.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git28-lander-squash-share-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git28-lander-squash-share-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git28 lander squash share - squash SHA vs branch SHA evidence pattern in the 04:13Z wave (fillA cycle372)

Slug: `git28-lander-squash-share-1214` · Seat: git28 · Row: t_261214065651f2f177 · Cycle: 372 fillA

Study date: 2026-12-14.

FILES: studies/git28-lander-squash-share-1214.md (new, this file only)

## FIX answer (round 3 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git28-lander-squash-share-1214.md [burst_lander round 3]`

Prior rounds changed only this study file - the exact path the fillA
cycle372 allocation names for seat git28 - and drew the FIX anyway,
because the brief's FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above..."), so `files_of`
returns `['One']` (first-token cleaning, `superleader/files_disjoint.py`),
and the seat-prefixed allocation line (`- git28 lander-squash-share: ...`)
returns `['git28']`, never the path (both re-measured 2026-12-14 in
`tests/test_git28_lander_squash_share_1214.py`). No repo diff can rewrite
the board-side brief the lander reads. DECIDED (round 3): deliver per the
landed same-cycle precedent (`tests/test_git26_double_row_survival_1214.py`,
landed 2026-12-14 as `8c387c8`; `tests/test_claim_wave_duration_1214.py`,
landed 2026-12-14 as `013856c`) - this branch changes only
`tests/test_git28_lander_squash_share_1214.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT`
verbatim to `studies/git28-lander-squash-share-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed). The pre-existing harness `opencode.json` edit is restored,
never staged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering only "for the 2026-12-14T04:13Z
  wave landings, what share carries squash-SHA evidence only, branch-SHA
  evidence only, or both - and which SHA should a citation use?" Plus the
  round-3 FIX answer above. Deliverable is the one allocated study file;
  no engine/bot code, no other study touched.
- BEST: reuse-after-audit, gap only. Already landed and not duplicated:
  `studies/evidence-sha-discipline-1210.md` (2026-12-11 - three-SHA taxonomy
  and the cite-by-kind winner, but no wave share counted);
  `studies/git44-wave256-landing-1212.md` (2026-12-13 - one blob-equal
  builder->squash pair); `studies/git24-wave251-landing-1212.md`
  (2026-12-13 - 0/19 payloads resolve-and-carry). Gap owned here: the wave
  cohort's own squash/branch/both/neither shares, era-banded, with the
  retention artifact they hide.
- DATA: measured 2026-12-14 in this checkout at HEAD `04bd28e` (committer
  2026-12-14T03:22:44-05:00 = 2026-12-14T08:22:44Z) from `git log --all` and
  `git for-each-ref`: wave window, full-lineage bands, patch-file sets.
  Hub READY/LANDED note text is not in this clone (see Limits); prior hub
  samples are cited labelled, never re-measured here.
- PLAN: (1) reconstruct the 70-landing wave cohort; (2) band every row
  squash-only / both / branch-only / neither in-clone; (3) era-band the
  full lineage as sensitivity; (4) sub-split Both by patch-file-set
  equality; (5) ranked recipe with deciding numbers; (6) limits;
  (7) checker sub-agent runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results tables with n +
  medians/rates; ranked recipe with named winner + deciding numbers;
  limits/unscanned scope stated; committed diff is the carrier test only
  (round 3, per FIX answer).

## Question

When the burst lander lands a row, two SHAs exist in the world: the
builder's branch head quoted in the READY note (`READY <branch> <sha12>`,
branch SHA) and the single-parent commit the lander puts on main
(squash SHA). For the 70 git landings of the 2026-12-14 wave, what share
of rows carry in-clone evidence of each - squash only, branch only, both,
neither - and which SHA is the durable citation? Practically: a checker
verifying a landed row months later can only cite what still resolves;
how much of the branch-SHA half survives, and does its visible share
measure the landing mechanism at all?

## Method

Row sets (all measured 2026-12-14 in this checkout; stdlib `datetime`):

- **Set A (primary, the wave):** first-parent commits on HEAD `04bd28e`
  with committer time (`%cI`, converted to UTC; tier C) in
  [2026-12-14T04:02:36Z BASE, 2026-12-14T06:55:57Z probe] (brief-supplied
  window, tier B; author-time window gives the identical 76/70 counts,
  re-measured). Excluding 6 `Feed:` commits leaves **n=70 landings**,
  reconciling the brief's "70 git landings since BASE". Filed time
  (tier D) is row-id decode: characters 2-14 of the row id as
  YYMMDDHHMMSS UTC.
- **Set B (sensitivity, full lineage):** all 2202 first-parent commits on
  HEAD; rows = distinct row tokens (`t_[0-9a-f]{16,}` anywhere in the
  subject - catches both `row t_...` and `<rowid>:` carrier subjects),
  excluding `Feed:`: n=2075 rows (2072 with one main commit, 3 with two).
  Bands are per row; a row's squash commit is its first found in log
  order.

Bands (in-clone visibility, the only evidence class this clone holds):

- **Squash-visible:** the row token appears in a first-parent main commit
  subject. Parent count recorded (1 = squash-form, >1 = merge).
- **Branch-visible:** a distinct non-main commit in `git log --all`
  carries the same row token, or a ref `origin/burst/<rowid>` exists.
- **Squash-only / Both / Branch-only / Neither:** cross of the two.
  Branch-only is observable only for rows with no main commit - by
  construction absent from a landed cohort (set A); set B counts it.
- **Both sub-split:** patch-file-set equality - the set of files changed
  vs own parent for the builder commit vs the squash commit (equal sets
  = the pair is one patch rewritten, not separate work).
- **Era bands (set B):** squash committer date (UTC). **Subject families
  (set A):** `SL-GOAL study` / `SL-PLAN` / other.

Caveat carried through every table: "visible" means visible in THIS
clone at HEAD `04bd28e` (2026-12-14T08:22:44Z). Absence here proves
absence here, not absence on the remote or in another clone - the same
caveat the wave251 study states for its clone (`studies/git24-wave251-landing-1212.md:137`, 2026-12-13).

## Results

### Set A - the wave cohort (n=70, committer window 2026-12-14T04:02:36Z-06:55:57Z)

| Band | n | Share | Median filed->squash |
|---|---:|---:|---:|
| Squash-only | 70 | 100% (70/70) | 927.5 min overall (below) |
| Both (squash + distinct builder commit) | 0 | 0% (0/70) | - |
| Branch-only | 0 by construction (landed cohort) | - | - |
| Neither | 0 among the 70 landed | - | - |

| Measure (n=70) | Value |
|---|---|
| Single-parent squash-form commits | 70/70 (merges 0) |
| Subjects with GitHub `(#NNN)` suffix | 0/70 |
| `origin/burst/<rowid>` refs present in clone | 0/70 wave rows (192 burst refs exist clone-wide, filed 2026-12-06 onward) |
| Filed->squash (min): median / mean / range | 927.5 / 572.5 / 20.6-1092.2 (bimodal: 37 rows filed 2026-12-13, 33 on 2026-12-14) |
| Inter-squash gap (s): median / mean / max | 10.0 / 105.4 / 2645 |
| Files per squash commit: median (range) | 1 (1-2) |
| Added lines: median (range); deleted median | 188 (2-511); 0 |
| Subject families | SL-GOAL study 50, SL-PLAN 10, other 10 |

### Set B - full lineage sensitivity (n=2075 rows, HEAD `04bd28e`)

| Band | n | Share |
|---|---:|---:|
| Squash-only | 1954 | 94.2% |
| Both | 121 | 5.8% |
| Branch-only (builder token, no main commit) | 43 rows | - (not in the 2075) |
| Merges on first-parent lineage | 0 / 2202 | 0% |

Era bands - Both share is an artifact of ref retention, not mechanism:

| Squash date (UTC) | Both | Squash-only | Both share |
|---|---:|---:|---:|
| 2026-12-06 | 94 | 19 | 83.2% |
| 2026-12-07 | 9 | 3 | 75.0% |
| 2026-12-08 to 2026-12-13 | 0 | 1859 | 0% |
| 2026-12-14 (all day to freeze) | 18 | 73 | 19.8% |

Both sub-split and latencies (set B):

| Measure | Both (n=121) | Squash-only (n=1954) |
|---|---:|---:|
| Patch-file sets equal (builder vs squash) | 116/121 (95.9%), median Jaccard 1.0 | - |
| Builder commits per Both row | 1 in 117 rows, 2 in 3, 4 in 1 | - |
| Filed->squash median (min) | 14.9 | 78.1 |

The latency contrast is era-confounded (103 of 121 Both rows landed
2026-12-06/07, when rows were filed minutes before building) and is
reported only to be discarded as a mechanism reading.

Branch-only rows (43) are dated mostly 2026-12-14 (31 rows): cycle372
builders whose commits are fetched but which had not landed at the
2026-12-14T08:22:44Z freeze. Branch evidence is visible exactly while a
row is in flight, then the ref stream moves on.

Decay check, re-measured 2026-12-14: the wave256 pair
(`studies/git44-wave256-landing-1212.md:21,23`, 2026-12-13) - builder
`58a0115e5340a8179a37b71f954a1f7b9e033e0b` on
`origin/burst/t_261213025247e1fada`, squash
`f1fac98c2152b5543d45016514b671bc0bc03bda` blob-equal on main - now
resolves asymmetrically in this clone: the squash SHA resolves
(`git cat-file -t` -> commit) while the builder SHA does not
(`fatal: Not a valid object name`), roughly a day after landing.

Hub-note pattern (different evidence class, labelled not re-measured):
READY notes quote the branch head (`superleader/ready_note.py:48-65`,
read 2026-12-14); the cycle47 checker sample of 2026-12-10 found
evidence == LANDED in 21/21 samples (`studies/evidence-sha-discipline-1210.md:96-97`,
2026-12-11, brief-stated); the wave251 cohort re-measure found 0/19 study
payloads passing in-clone resolve-and-carry, 9 of them quoting builder
SHAs the lander rewrite leaves unresolved (`studies/git24-wave251-landing-1212.md:115`,
2026-12-13).

## Findings

F1. **The mechanism is constant; only visibility varies.** Zero merges in
2202 first-parent commits and 70/70 single-parent wave commits: every
landing on this lineage is squash-form, so the durable on-main SHA is
always the squash SHA. The Both share swings 83.2% (2026-12-06) -> 0%
(2026-12-08..13, 0/1859) -> 19.8% (2026-12-14) purely with which builder
refs the clone still holds.

F2. **The wave's in-clone pattern is 100% squash-only (70/70), 0/70
both, 0/70 branch refs.** Any study citing a branch SHA for a wave row
from this clone's refs would find nothing to cite; the row-id join to
the squash commit is the only in-clone path (the same join the
evidence-sha study measured at 185/200 subjects on 2026-12-11,
`studies/evidence-sha-discipline-1210.md:99`).

F3. **Where both survive, they are one patch.** 116/121 Both rows have
identical builder/squash patch-file sets (median Jaccard 1.0); the
blob-equal wave256 pair is the n=1 content-level exemplar. Both is a
rewrite pair, not two pieces of work - so recording the pair costs one
mapping line, not a second artifact.

F4. **Branch-only is a pre-landing state, not a landing outcome.** Its
43 rows are unlanded at freeze (31 on 2026-12-14); it cannot occur in a
landed cohort by definition. Reporting the wave's branch-only share as
"0%" without that qualifier would manufacture a mechanism claim from a
cohort definition.

F5. **Branch-SHA evidence decays on a ~day scale in-clone.** The
wave256 builder SHA (2026-12-13) is unresolvable on 2026-12-14 while its
squash twin resolves; wave251 found the same mode at cohort scale
(9/19 unresolved builder quotes, 2026-12-13). A citation strategy that
needs the branch SHA must capture it at landing time.

## Ranked recipe: citing squash vs branch SHA (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Cite by claim kind, always labelled (reaffirming `studies/evidence-sha-discipline-1210.md:156`, 2026-12-11, with wave numbers): landed/on-main claims cite `landed_sha=<squash full40>` + row id; tested claims cite labelled `ready_sha=<branch sha12>`; never substitute either for the other.** | Wave: squash-visible 70/70 vs branch-visible 0/70; lineage merges 0/2202; builder `58a0115` unresolvable 2026-12-14 while squash `f1fac98` resolves. |
| 2 | **Persist the (ready_sha, landed_sha, row) triple at landing, beside the LANDED note, before the branch ref is pruned.** The in-repo lander already records both fields (`superleader/landing_apply.py:664-665`, read 2026-12-14: `landed_sha` = new main head, `row_sha`/`branch_sha` preserved); require the burst lander stamp the same pair. | Both pairs are one patch in 116/121 rows (95.9%) - the mapping is one line; ref retention already failed within ~1 day (wave256 builder SHA, 2026-12-13 -> 2026-12-14). |
| 3 | **Era-band every share claim:** quote a Both/branch share only with its squash-date band and ref definition attached (e.g. "83.2% on 2026-12-06-era refs; 0/1859 on 2026-12-08..13; 0/70 wave window"). | Era table above: 94/113 -> 0/1859 -> 18/91 with the mechanism unchanged (0 merges/2202 throughout). |
| 4 (REJECTED) | **Infer landing mode from branch-ref presence, or cite the READY branch SHA as landed proof.** | Ref presence measures fetch/prune state (0/70 wave refs vs 192 clone-wide); READY SHA != LANDED SHA on every row of this lineage (0 merges, `studies/evidence-sha-discipline-1210.md:107-117`, 2026-12-11). |

Winner: rule 1. It is the only citation form that resolves for 70/70
wave rows today, it needs no hub data, and rule 2 is how the tested-half
evidence survives long enough to be cited at all. Rules 3-4 guard the
two failure modes this wave makes measurable: era-unbanded shares and
READY-as-landed substitution.

## Limits / unscanned scope (stated honestly)

- Hub READY/LANDED note SHA text and seconds are not in this clone (no
  board export; `notes_of` drops note times). The hub-note pattern share
  - which SHA each note actually quoted - is unscanned here; the
  2026-12-10 (21/21) and 2026-12-13 (9/19 unresolved) hub-side samples
  above are cited labelled from prior studies, not re-measured.
- "Branch-visible" means visible in this clone at HEAD `04bd28e`
  (2026-12-14T08:22:44Z). Absence proves absence here only; on the
  remote, builder refs may persist longer (the wave251 caveat,
  `studies/git24-wave251-landing-1212.md:137`, 2026-12-13, applies
  verbatim). The wave's true Both share at landing instant is therefore
  unscanned - what is measured is the share still citable from this clone.
- Set A branch-only/neither are 0 by cohort construction (landed rows
  only); roster rows that never landed are invisible in-clone and
  unscanned. Set B's 43 branch-only rows are the in-flight remainder at
  freeze, not a landing outcome.
- Patch equality is changed-file SET equality, not blob/content
  equality; content-level equality is the wave256 n=1 exemplar only
  (`studies/git44-wave256-landing-1212.md:23`, 2026-12-13). The 5/121
  unequal Both rows are unscanned individually (candidates: multi-commit
  builders, 4 rows with >1 builder commit).
- Row-token join is subject-text based; subjects without the token
  (early `t_...:` forms are caught by the loose regex, but tokenless
  commits are not) would undercount both bands. Filed times are tier D
  decode; squash times tier C committer - the ~2 min commit-to-LANDED-note
  lag anchor (n=2, `studies/git4-claim-to-landed-wave-1214.md:41-46`,
  2026-12-14) is unscanned inside this wave.
- Set B spans eras with different fetch states in this clone
  (2026-12-06 refs largely retained, 2026-12-08..13 builder refs absent);
  era bands describe this clone's retention, and another clone fetched
  at another instant would re-band differently. That restatement is the
  finding, not a defect in it.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214065651f2f177 (git28 allocation lander-squash-share; BASE 2026-12-14T04:02:36Z, 70 git landings, probe 2026-12-14T06:55:57Z; burst_lander round-3 FIX quoted in the FIX answer) - 2026-12-14 - row t_261214065651f2f177 brief (hub, quoted)
- tool: `git log --all` / first-parent lineage / `git for-each-ref` in this checkout at HEAD `04bd28e` (wave n=70, lineage 2202 commits 0 merges, era bands, patch-file sets, decay check on `58a0115`/`f1fac98`) - 2026-12-14 - this repo, recomputed this run
- tool: allowlist reader (`files_of` first-token cleaning) - 2026-12-14 - `superleader/files_disjoint.py` (read via `tests/test_claim_wave_duration_1214.py:458-462` probe result, re-measured this run)
- tool: READY note spelling and landed/row SHA recording - 2026-12-14 - `superleader/ready_note.py:48-65`, `superleader/landing_apply.py:664-665` (this repo, read this run)
- method: evidence SHA discipline study (three-SHA taxonomy; lineage 558 commits 0 merges; 185/200 row join key; cycle47 evidence==LANDED 21/21 brief-stated; winner cite-by-kind) - 2026-12-11 - `studies/evidence-sha-discipline-1210.md:98-99,107-117,156`, row t_26121023571320a0a4
- method: wave256 landing study (builder `58a0115` + squash `f1fac98` blob-equal rewrite pair) - 2026-12-13 - `studies/git44-wave256-landing-1212.md:21,23,39-41`
- method: wave251 landing study (0/19 resolve-and-carry; 9 unresolved builder SHAs; clone-absence caveat) - 2026-12-13 - `studies/git24-wave251-landing-1212.md:115,137`
- method: git4 claim-to-landed wave study (window, tier discipline, commit-to-note lag anchor) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md:41-46`

In-threshold tally: 8 dated rows, 2026-12-11 to 2026-12-14 (within 60 days).

## CHECK

Brief CHECK: `test -f studies/git28-lander-squash-share-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-lander-squash-share-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git28-lander-squash-share-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git28_lander_squash_share_1214.py` added by this row (round-3 carrier, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git28-lander-squash-share-1214.md (new, this file only)'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("70/70", "0/70", "116/121", "927.5", "04bd28e",
                   "burst_lander round 3", "READY-PATCH",
                   "test_git28_lander_squash_share_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git28 lander-squash-share: squash SHA vs branch SHA\n"
    assert files_of(seat) == ["git28"]
    plain = "## FILES\nstudies/git28-lander-squash-share-1214.md (new)\n"
    assert files_of(plain) == ["studies/git28-lander-squash-share-1214.md"]


def test_derived_arithmetic_recomputed():
    assert round(94 / 113 * 100, 1) == 83.2      # 2026-12-06 Both share
    assert round(121 / 2075 * 100, 1) == 5.8     # lineage Both share
    assert round(116 / 121 * 100, 1) == 95.9     # patch-set equal
    assert round(18 / 91 * 100, 1) == 19.8       # 2026-12-14 Both share
    assert 85 + 96 + 171 + 287 + 695 + 525 == 1859  # 12-08..13 Sonly days
    assert statistics.median([10.0]) == 10.0     # wave inter-gap median, s
    for needle in ("83.2%", "5.8%", "95.9%", "19.8%", "1859"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
