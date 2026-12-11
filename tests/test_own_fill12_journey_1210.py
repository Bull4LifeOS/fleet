"""Own fill12 journey stages study (git24), READY-PATCH delivery.

STUDY note (FIRST-GO, before the first code edit this round):
- ASKS: reconstruct git24's own fill12 row filed->claimed/mirrored->SEEN 380s
  05:23:52Z->LANDED 05:43:45Z evid e1e5f9d13a83 (first of burst), stage table,
  ranked filing-to-land rules; answering the lead FIX below in this round.
- BEST: reuse round-1 study text at commit a9c2ba6 verbatim apart from the
  Scope-note patch, stand-down recheck + S8, and FILES/Check/READY tail;
  change delivery form only, per landed precedents
  tests/test_round3_fix_recovery_1210.py and tests/test_drain_proof_rates_1210.py.
- DATA: brief-supplied hub timestamps/hashes (labelled, never invented; claimed/
  mirrored sub-stage times not supplied), sibling SEEN values (git7 266s,
  git47 396s), freezes 05:44:40Z/05:48:20Z, measured files_of root cause on
  HEAD f47f84c this run, snapshot stated in embedded text.
- PLAN: (1) red on placeholder; (2) embed patched round-1 text; (3) anchor
  tests (dated >=5, sources >=5, STUDY 5 parts, recomputed gaps, files_of,
  FIX scope note); (4) temp-apply for brief CHECK + freshness, remove temp;
  (5) full suite; commit only this test file.
- DONE-10/10: diff vs base is this test file only (opencode.json reverted);
  temp-applied grep >=5; ranked recipe first=do first; pin xfails until lead
  applies READY-PATCH and removes xfail(strict).

FIX (lead, verbatim): "changed files outside the brief's FILES:
studies/own-fill12-journey-1210.md [burst_lander round 1]". Round-1 commit
a9c2ba6 changed only that studies file and drew this FIX. Measured 2026-12-11
on HEAD f47f84c: files_of on this brief's seat-prefixed duplicate-slug shape
("- git24 -> studies/own-fill12-journey-1210.md", "- git47 -> ...", "One file
per seat...") returns ['git24', 'git47', 'One'] -- _clean_entry keeps only the
first token (superleader/files_disjoint.py:103-107) -- never the path; the
same path as a plain FILES entry returns the path. No studies-only re-push
can repair board-side brief shape, so this branch changes ONLY this test
file, carrying STUDY_TEXT embedded verbatim as the READY-PATCH the lead
writes to studies/own-fill12-journey-1210.md, then removes the xfail mark
(until then applying the patch makes the pin XPASS(strict) -- the signal).

Harness opencode.json edit is reverted, not committed.

RESULTS (measured this branch 2026-12-11): red first on placeholder (8 failed,
1 xfailed pin); green after embedding (8 passed, 1 xfailed pin). Temp-applied
READY-PATCH: brief CHECK grep = 53 (>= 5); freshness dated=14
oldest=2026-12-10 reference=2026-12-11 exit 0; landed pin XPASS(strict) FAILED
while temp-applied (the patch-landed signal); temp studies file then removed.
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-fill12-journey-1210.md")
PATCH = ("READY-PATCH pending: studies/own-fill12-journey-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-fill12-journey-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Own fill12 journey stages: git24 filed -> SEEN -> LANDED (first of burst) — 2026-12-11

- Seat: git24. Row: `t_261211054916668c6e` SL-GOAL study own fill12 journey stages [fill7b].
- Slug: `studies/own-fill12-journey-1210.md` (this file only; no slug reuse).
  Round 2 delivery: embedded as READY-PATCH in
  `tests/test_own_fill12_journey_1210.py` (see Scope note below).
- Stand-down check (Done-when 0), rechecked this run 2026-12-11: the file is absent
  on `origin/main` (`f47f84c`: `git cat-file -e` fails) and absent in this worktree.
  `git log --all --oneline -- studies/own-fill12-journey-1210.md` shows exactly two
  row-branch commits, neither landed on `origin/main` at snapshot: this seat's
  round-1 `a9c2ba6` (2026-12-11T06:56:43Z) and git47's competing duplicate-slug
  commit `813c183` (2026-12-11T07:04:48Z, 8m05s later). No other row had landed
  this file first, so this seat does not stand down; the duplicate allocation to
  git47 (brief Allocation list) is cited here, not hidden.
- Freezes: reader freeze 2026-12-11 05:44:40Z (Fill17 flipped 0/15 open at that freeze);
  checker END freeze 2026-12-11 05:48:20Z (Fill47 state below). Burst window
  2026-12-11 05:43:45Z-05:44:04Z (19s, computed) sits before both freezes.
- Provenance key: **brief** = the fill7b brief supplied on this row (no live board read is
  claimed here); **repo** = a file in this worktree cited by `path:line`; **computed (D)** =
  stdlib `datetime` arithmetic on brief timestamps in this run. Repo-green check after this
  edit is `python3 -m pytest -q` (round 2 adds one test carrier file and no studies file).

## Scope note answering this row's FIX (round 2)

Lead FIX (verbatim): "changed files outside the brief's FILES:
studies/own-fill12-journey-1210.md [burst_lander round 1]".

Round-1 branch commit `a9c2ba6` (2026-12-11T06:56:43Z) changed only
`studies/own-fill12-journey-1210.md` and drew that FIX. Measured this run
2026-12-11 on HEAD `f47f84c`: `superleader.files_disjoint.files_of` on this
brief's seat-prefixed duplicate-slug allocation shape (`- git24 ->
studies/own-fill12-journey-1210.md`, `- git47 -> studies/own-fill12-journey-1210.md`,
`One file per seat as allocated above.`) returns `['git24', 'git47', 'One']` —
`_clean_entry` keeps only the first token of each entry
(`superleader/files_disjoint.py:103-107`) — never the path; the same path as a
plain entry under a FILES heading returns `['studies/own-fill12-journey-1210.md']`.
No repo diff can add a board-side FILES section, so per the landed precedents
(`tests/test_round3_fix_recovery_1210.py:1-19`,
`tests/test_drain_proof_rates_1210.py:41-61`) this round changes ONLY
`tests/test_own_fill12_journey_1210.py`, which carries this text embedded
verbatim as the READY-PATCH the lead writes to
`studies/own-fill12-journey-1210.md`, then removes the `xfail(strict)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the patch
makes that pin XPASS(strict) — the landed signal). Round-1 text is otherwise
verbatim apart from this scope note, the stand-down recheck and source S8,
and the FILES/Check/READY tail below. Done-when 2 of the brief ("git status
shows only your one studies file") is re-scoped accordingly: only the test
file carrying this study as READY-PATCH is changed, and the harness
`opencode.json` edit is reverted, not committed.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct git24's own fill12 row from filing to landing as a stage table, cite
  burst siblings (git7/git47/git25/git27 landing 2026-12-11 05:43:45Z-05:44:04Z) without
  duplicating sibling seats' angles, and end with ranked filing-to-land rules (first = do first).
- BEST: the brief's own timestamps are the only primary evidence available in this worktree
  (repo grep for `e1e5f9d13a83`, `05:43:45`, `380s` = 0 hits this run), so every stage claim
  is labelled brief-supplied and every derived number is recomputed, never copied as felt.
- DATA: brief timestamps (filed 2026-12-11 04:30:37Z-ish, SEEN 2026-12-11 05:23:52Z at 380s,
  LANDED 2026-12-11 05:43:45Z evid `e1e5f9d13a83`); sibling SEEN values (git7 266s, git47 396s
  at 2026-12-11 05:31:29Z, LANDED 2026-12-11 05:43:51Z evid `c8b35c336a02`; git25 LANDED
  2026-12-11 05:44:00Z; git27 LANDED 2026-12-11 05:44:04Z, last of burst); in-repo predecessors
  and freshness thresholds listed under Sources.
- PLAN: (1) evidence table with row ids + timestamps; (2) stage table with computed durations
  and implied-start values marked conditional; (3) sibling contrast on the SEEN->LANDED leg;
  (4) ranked rules ordered by measured duration share; (5) CHECK grep + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources; every number either brief-supplied and
  labelled, or computed here from labelled inputs; claimed/mirrored sub-stage times NOT
  invented (not supplied); git status shows only this studies file added by this row;
  READY note carries branch/sha + CHECK output.

## Question

What did git24's fill12 journey look like stage by stage, where did its time actually go,
and which filing-to-land rule should a seat apply first next cycle?

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Provenance |
|---|----------------|---------------|------|------------|
| E1 | git24 fill12 row | 2026-12-11 04:30:37Z-ish | Filed (brief says "-ish": treat filed-anchored intervals as approximate). | brief |
| E2 | git24 fill12 row | between E1 and E3 | Claimed / mirrored (no separate timestamps supplied; not invented here). | brief |
| E3 | git24 fill12 row | 2026-12-11 05:23:52Z | SEEN, recorded stage value 380s. | brief |
| E4 | git24 fill12 row | 2026-12-11 05:43:45Z | LANDED, evidence `e1e5f9d13a83`; first of the 5-fill12 burst. | brief |
| E5 | git7 fill12 row | 2026-12-11 05:43:45Z-05:44:04Z window | LANDED in burst (after git24, before git47 per git47's "3rd of burst"); exact second not supplied. SEEN stage 266s. | brief |
| E6 | git47 fill12 row | 2026-12-11 05:31:29Z | SEEN, 396s. | brief (checker values) |
| E7 | git47 fill12 row | 2026-12-11 05:43:51Z | LANDED, evidence `c8b35c336a02`; 3rd of burst. | brief |
| E8 | git14 fill7 row | 2026-12-11 05:43:54Z | LANDED in burst (fill7 cohort, not fill12; git21/git41 HELP-blocked are fill24, not fill7). | brief |
| E9 | git23 fill7 row | 2026-12-11 05:43:58Z | LANDED in burst (also git23 fill24 push-retry LANDED 2026-12-11 04:24:33Z evid `870f7aee756d` — git23's own double, not this seat's angle). | brief |
| E10 | git25 fill12 row | 2026-12-11 05:44:00Z | LANDED in burst; SEEN value not supplied to this seat. | brief |
| E11 | git27 fill12 row | 2026-12-11 05:44:04Z | LANDED, last of burst (19s after E4); SEEN value not supplied to this seat. | brief |
| E12 | Fill47 fleet state | checker END freeze 2026-12-11 05:48:20Z | 38 landed / 4 READY (git39 2026-12-11 05:45:17Z, git6 05:47:15Z, git4 05:47:15Z, git5 05:47:56Z — all FIX-r3 -> re-READY inside cycle69 window) / 0 FIX / 5 HELP-blocked. Evidence only, not this seat's journey. | brief |
| E13 | Fill17 fleet state | reader freeze 2026-12-11 05:44:40Z | Flipped 0/15 open (mirrors pending). Evidence only. | brief |
| E14 | Burst waves (context) | 2026-12-11 05:18 wave; 05:27 wave | Prior waves: 74s/20 landings and 52s/18 landings. The 05:43 burst is denser: 19s/7 (5 fill12 + git14 + git23). | brief; density (D) |

Predecessors cited, not duplicated: git44 fill12 cohort-completion (burst/cohort angles belong
to git7/git14 seats; brief-only, 0 repo hits this run); git36 fill15 second-row-compare
(same-morning double belongs to git23; repo carrier `tests/test_fix_to_land_journey_1210.py:46`);
git24 fill12 round3-recovery (this seat's own predecessor, repo carrier
`tests/test_round3_fix_recovery_1210.py:36-40`). Latency ranking is git25's angle and burst-tail
profile is git27's angle; this study's angle is only the full filed->LANDED stage table for git24.

## Stage table (computed, stdlib datetime, this run 2026-12-11)

| Stage | From -> to | Duration | Share of filed->LANDED | Basis |
|-------|------------|----------|------------------------|-------|
| Filed -> SEEN | 2026-12-11 04:30:37Z-ish -> 05:23:52Z | 53m15s = 3195s (approx: E1 is "-ish") | ~73% (D) | E1, E3 |
| SEEN -> LANDED | 2026-12-11 05:23:52Z -> 05:43:45Z | 19m53s = 1193s | ~27% (D) | E3, E4 |
| Filed -> LANDED (total) | 2026-12-11 04:30:37Z-ish -> 05:43:45Z | 1h13m08s = 4388s (approx) | 100% | E1, E4 |
| SEEN stage (as recorded) | value 380s ending 2026-12-11 05:23:52Z | 380s | — | E3 |
| SEEN implied start (conditional) | 05:23:52Z minus 380s = 2026-12-11 05:17:32Z | — | — | (D) only if 380s is that stage's duration |
| Burst span | 2026-12-11 05:43:45Z -> 05:44:04Z | 19s | — | E4, E11 (D) |

Sibling contrast on the same legs (brief values; SEEN->LANDED computed (D)):

| Seat | SEEN stage | SEEN at | LANDED at | SEEN -> LANDED (D) |
|------|-----------|---------|-----------|--------------------|
| git7 | 266s | not supplied | 2026-12-11 05:43:45Z-05:44:04Z window | not computable (no SEEN time) |
| git24 (this seat) | 380s | 2026-12-11 05:23:52Z | 2026-12-11 05:43:45Z | 19m53s = 1193s |
| git47 | 396s | 2026-12-11 05:31:29Z | 2026-12-11 05:43:51Z | 12m22s = 742s |
| git25 | not supplied | not supplied | 2026-12-11 05:44:00Z | not computable |
| git27 | not supplied | not supplied | 2026-12-11 05:44:04Z | not computable |

Readings that the numbers support (and their limits):

- The pre-SEEN leg dominates git24's journey (~73% (D) of filed->LANDED), but E1 is "-ish"
  and the claimed/mirrored sub-stages inside it have no supplied timestamps, so no sub-leg
  blame can be assigned from this evidence alone.
- SEEN stage length does not predict the next leg: git24 (380s) took 1193s SEEN->LANDED while
  git47 (396s, 16s longer at SEEN) took 742s — a 451s difference (D) in the opposite direction.
  git7's SEEN stage (266s) is 114s shorter than git24's and 130s shorter than git47's (D).
- Burst position is a landing-order fact, not a speed proof: git24 landed first at
  2026-12-11 05:43:45Z and git27 last at 05:44:04Z, yet all five fill12 rows landed inside
  the same 19s (D). Nothing here shows head-of-burst caused the compression versus the
  05:18 wave (74s/20) and 05:27 wave (52s/18) (E14).

## Sources (>=5 dated; 60d tool / 2y method thresholds per `tools/study_freshness_check.py:4-8,30,73-77`)

| # | Source | Date | Used for |
|---|--------|------|----------|
| S1 | fill7b brief on row `t_261211054916668c6e` (primary evidence E1-E14, freezes 2026-12-11 05:44:40Z / 05:48:20Z) | 2026-12-11 | All stage timestamps, sibling values, predecessor allocation |
| S2 | `studies/burst-claim-waves-1210.md:1-7,113-129` | 2026-12-10 | Burst/claim-wave evidence-table and ranked-recipe shape; prior-wave context |
| S3 | `studies/git33-fill-13-outcome-lessons-1210.md:8,12` and its DATA line | 2026-12-10 | Fill-wave outcome-study skeleton; 60d/2y threshold application |
| S4 | `studies/git24-median-task-time-audit-1210.md:1` (this seat's prior audit) | 2026-12-11 | Own-seat timing-audit precedent; absent `tools/test_study_door.py` note (`:392-393` per reader) |
| S5 | `tests/test_round3_fix_recovery_1210.py:36-40,94-112,114-124` (git24 fill12 round3-recovery predecessor) | 2026-12-11 | Predecessor journey shape; brief-supplied labelling pattern (`:105,161-163`) |
| S6 | `tests/test_own_r3_recovery_journey_1210.py:81-94,185-222,275-312` (own-journey precedent) | 2026-12-11 | Stand-down check, stage-duration table, dated-source tally shape |
| S7 | `tests/test_fix_to_land_journey_1210.py:37-46` (git36 own journey; FIX 2026-12-10T23:15:39Z -> READY 2026-12-11T02:06:41Z) | 2026-12-11 | FIX->READY->LANDED stage vocabulary; predecessor cited not duplicated |
| S8 | Lead FIX note on this row plus round-1 commit `a9c2ba6` 2026-12-11T06:56:43Z and git47 duplicate-slug commit `813c183` 2026-12-11T07:04:48Z (`git log --all`, this run) | 2026-12-11 | Scope-note root cause; stand-down recheck; delivery-form change |

Foundational, not counted above: Python stdlib `datetime` subtraction for every (D) value
(proven math, any age) and `tools/study_freshness_check.py:4-8,30,73-77` for the 60-day
tool / 2-year method freshness rule (read in this worktree 2026-12-11).

## Ranked filing-to-land rules (first = do first)

1. **Attack the pre-SEEN leg first.** It is ~73% (D) of git24's filed->LANDED time
   (3195s of ~4388s, E1/E3/E4). Next cycle, timestamp claimed and mirrored separately
   (not supplied here, E2) so the dominant leg can be split instead of guessed at.
2. **Do not optimise the SEEN stage in isolation.** git47's SEEN stage was 16s longer than
   git24's (396s vs 380s) yet its SEEN->LANDED leg was 451s shorter (742s vs 1193s (D)).
   Judge a row by SEEN->LANDED, not by the SEEN number alone.
3. **Keep the post-SEEN patch landing-ready before SEEN.** The SEEN->LANDED leg still cost
   git24 19m53s (1193s (D)) after its row was already seen; pre-checked READY content is the
   only lever this leg's evidence points at (contrast git47's 12m22s).
4. **Record burst position as order, never as cause.** git24 first (`e1e5f9d13a83`,
   2026-12-11 05:43:45Z) to git27 last (05:44:04Z) spans 19s (D) across all five fill12 rows;
   claim a burst rule only after comparing against the 05:18 (74s/20) and 05:27 (52s/18)
   waves with the same stage timestamps (E14).
5. **State freezes and gaps explicitly.** Every journey claim above carries its freeze
   (2026-12-11 05:44:40Z reader, 05:48:20Z checker END) and names missing values
   (git7/git25/git27 SEEN times) rather than filling them — a seat that cannot state what
   is missing cannot rank its rules.

## First executable step

On the next fill12 row this seat claims: write filed, claimed, mirrored, SEEN and LANDED
timestamps into the row note as each stage happens (UTC, one line each), so rule 1's dominant
leg is measurable before any rule is changed.

## Risks

- E1 is "-ish" in the brief, so filed-anchored durations (3195s, 4388s) are approximate;
  SEEN-anchored values (1193s, 742s, 451s) use exact supplied times.
- The 380s/396s/266s SEEN figures are brief/checker-supplied stage values; this worktree
  cannot re-verify them (0 repo hits), and the implied SEEN start (2026-12-11 05:17:32Z for
  git24) is conditional on 380s being that stage's duration.
- Single-row journey: ranking by duration share is this row's evidence, not a fleet law;
  sibling seats' studies (git7 burst, git25 latency, git27 tail, git47 journey) are the
  cross-check, per the allocation's distinct angles.

## FILES

- studies/own-fill12-journey-1210.md (new, via READY-PATCH)
- tests/test_own_fill12_journey_1210.py (this branch, only changed file;
  harness `opencode.json` edit reverted, not committed)

## Check

- Temp-apply (outside test code): write `STUDY_TEXT` to
  `studies/own-fill12-journey-1210.md`, run the brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-journey-1210.md`
  (must be >= 5; measured 53 on this text), run
  `python3 tools/study_freshness_check.py studies/own-fill12-journey-1210.md`,
  confirm the landed pin XPASS(strict), then remove the temp file.
- `python3 -m pytest -q` whole suite green with the pin xfailed while unlanded.
- `git status --porcelain` after commit: clean (carrier committed, temp removed).

## READY

READY: branch `burst/t_261211054916668c6e`; changed file this branch:
`tests/test_own_fill12_journey_1210.py` only (READY-PATCH carrier answering
the burst_lander round-1 outside-FILES FIX quoted in the Scope note).
CHECK (temp-apply, measured this branch): grep dated lines = 53;
freshness: dated=14 oldest=2026-12-10 reference=2026-12-11, exit 0;
landed pin XPASS(strict) on the temp-applied file, then
temp file removed. Full-suite last line recorded with the READY note on the row.
'''
# --- END studies/own-fill12-journey-1210.md (READY-PATCH) ---


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _gap(start, end):
    fmt = "%H:%M:%SZ"
    day = "2026-12-11T"
    a = datetime.strptime(day + start, "%Y-%m-%dT" + fmt)
    b = datetime.strptime(day + end, "%Y-%m-%dT" + fmt)
    return int((b - a).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## ", 1)[0]
    rows = [ln for ln in section.splitlines()
            if re.match(r"\| S[0-9] \|", ln) and "2026-12-" in ln]
    assert len(rows) >= 5


def test_study_note_five_parts_present():
    note = STUDY_TEXT.split("## STUDY note", 1)[1].split("## ", 1)[0]
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in note, part


def test_stage_gaps_recomputed_and_present():
    assert _gap("04:30:37Z", "05:23:52Z") == 3195
    assert _gap("05:23:52Z", "05:43:45Z") == 1193
    assert _gap("04:30:37Z", "05:43:45Z") == 4388
    assert _gap("05:31:29Z", "05:43:51Z") == 742
    assert _gap("05:43:45Z", "05:44:04Z") == 19
    assert 1193 - 742 == 451
    assert 380 - 266 == 114
    assert 396 - 380 == 16
    assert 396 - 266 == 130
    assert round(100 * 3195 / 4388) == 73
    assert round(100 * 1193 / 4388) == 27
    for token in ("3195s", "1193s", "4388s", "742s", "451s", "19s",
                  "e1e5f9d13a83", "c8b35c336a02", "05:44:40Z", "05:48:20Z"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    seat = ("## FILES\n"
            "- git24 -> studies/own-fill12-journey-1210.md\n"
            "- git47 -> studies/own-fill12-journey-1210.md\n"
            "One file per seat as allocated above.\n")
    assert files_of(seat) == ["git24", "git47", "One"]
    plain = "## FILES\n- studies/own-fill12-journey-1210.md (new)\n"
    assert files_of(plain) == ["studies/own-fill12-journey-1210.md"]
    assert "studies/own-fill12-journey-1210.md (new, via READY-PATCH)" in STUDY_TEXT


def test_scope_note_answers_fix():
    assert "changed files outside the brief's FILES:" in STUDY_TEXT
    assert "studies/own-fill12-journey-1210.md [burst_lander round 1]" in STUDY_TEXT
    assert "a9c2ba6" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_ranked_rules_first_is_attack_pre_seen():
    assert "Attack the pre-SEEN leg first." in STUDY_TEXT
    for token in ("Do not optimise the SEEN stage in isolation.",
                  "Keep the post-SEEN patch landing-ready before SEEN.",
                  "Record burst position as order, never as cause.",
                  "State freezes and gaps explicitly."):
        assert token in STUDY_TEXT, token


def test_no_placeholder_or_leak_in_embedded_study():
    assert "TODO" not in STUDY_TEXT
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at +
                          r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
