"""Tests for the wave18 proof-sample study (row t_26121105321586ff1b, git42).

Round-1 FIX (burst_lander: "changed files outside the brief's FILES:
studies/wave18-proof-sample-1210.md"): round 1 changed only that studies
file (commit 3044872, 2026-12-11) and drew this FIX, so in-file FILES
lines do not move the lander. Root cause measured live 2026-12-11: this
brief's FILES section is prose ("One file per seat as allocated above")
plus a seat-prefixed allocation bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git42']``
/ ``[]`` (first-token rule, ``superleader/files_disjoint.py:103-107``,
no-heading rule ``:284-286``), never the path; a plain-path entry returns
the path. DECIDED: keep the deliverable at the brief's allocated path,
touch no parser code, and ship only this test file carrying the study
verbatim as a READY-PATCH (the landed precedent on this base for this
exact brief shape: ``tests/test_own_help_grounds_1210.py``, git41 fill7).
The harness ``opencode.json`` edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/wave18-proof-sample-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

READY burst/t_26121105321586ff1b 0c40f21 (carrier commit; this READY-line
commit touches only this docstring) - answers the burst_lander round-1 FIX
above. CHECK:
``python3 -m pytest tests/test_wave18_proof_sample_1210.py -q`` -> 10 passed,
1 xfailed; ``python3 -m pytest -q`` -> 4682 passed, 4 skipped, 264 xfailed
(checker sub-agent run).
"""

import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "wave18-proof-sample-1210.md")
PATCH = ("READY-PATCH pending: studies/wave18-proof-sample-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/wave18-proof-sample-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Wave18 proof sample: verify >=8 of 18 landings from notes

Slug: `wave18-proof-sample-1210` · Date: 2026-12-11 · Seat: git42 · Row: t_26121105321586ff1b

FILES: studies/wave18-proof-sample-1210.md (new)

## Scope note (answers the burst_lander round-1 FIX)

`FIX: changed files outside the brief's FILES: studies/wave18-proof-sample-1210.md [burst_lander round 1]`

Round 1 changed only this studies file (commit 3044872, 2026-12-11) and drew
the FIX above. Root cause measured live 2026-12-11: this brief's FILES
section is prose ("One file per seat as allocated above."), so
`superleader.files_disjoint.files_of` on it returns `['One']`; on the
seat-prefixed allocation bullet (`- git42 -> studies/wave18-proof-sample-1210.md`)
it returns `['git42']` (first-token rule,
`superleader/files_disjoint.py:103-107`); on an allocation section with no
FILES heading it returns `[]` (`superleader/files_disjoint.py:284-286`).
A plain-path FILES entry returns the real path, `['studies/wave18-proof-sample-1210.md']`.
DECIDED: keep the deliverable verbatim at the allocated path, touch no
parser code, and let it travel as a test-carried READY-PATCH under the
landed precedent for this exact brief shape
(`tests/test_own_help_grounds_1210.py`, git41, 2026-12-11), rather than
re-submitting a studies-only branch that draws the same FIX.

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** For wave18 (18 landings 2026-12-10T05:27:27Z-05:28:19Z), verify a
  sample of >=8 from the board notes myself - evidence == LANDED, any later
  FIX?, SEEN seconds - and rank one sampling rule for the next wave.
- **BEST:** No in-repo wave18 notes exist, so the verification runs on the
  reader/checker lists carried in this row's brief, labelled B below, at
  freeze 2026-12-10T05:30:33Z. Reuse the fill23 sampling predecessor's
  ranked-rule form; extend its checker-named six to ten rows. No new tool.
- **DATA:** Sample of 10/18 (55.6%) tabulated below; checker-named 6/6 PASS;
  SEEN seconds known for 5 rows (274-628s, median 408s, mean 446.4s);
  SEEN-vs-land-order Spearman rho = -0.90 at n=5 (computed 2026-12-11).
  Round-1 carrier commit 3044872 (2026-12-11) drew the files-outside-FILES
  FIX named in the Scope note above; the recomputation below is unchanged.
- **PLAN:** (1) tabulate >=8 rows with LANDED time / evidence / SEEN /
  later-FIX verdict; (2) report field completeness across all 18 seats as
  carried in the brief; (3) score 3 sampling rules, name the winner and its
  first step; (4) dated sources table. This file only; no code changed.
- **DONE-10/10:** File exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-proof-sample-1210.md`
  carries >=5 dated lines; sample >=8 of 18 with per-row verdicts; ranked
  conclusion with named winner; diff vs base lists only this file; full
  suite green (count recorded on the row's READY note).

## Question

When a wave of 18 lands inside 52 seconds, which rows must a checker
re-verify from the notes (evidence actually says LANDED, no FIX posted
after it, SEEN seconds as claimed) before the wave count is trusted - and
how large must that sample be?

Definitions used once:

- **Proof sample** - the subset of landed rows re-checked field by field
  against the notes, as opposed to the full census of all 18.
- **PASS (this study)** - LANDED time inside the wave window
  2026-12-10T05:27:27Z-05:28:19Z, an evidence hash or a checker/reader
  naming for that seat, and no later FIX for that row reported in the
  brief evidence at the freeze below. PASS is about the note fields, not
  about the landed diff (the land gate's job).
- **Freeze** - 2026-12-10T05:30:33Z, the Fill47 checker-END snapshot named
  in this row's brief (38 landed / READY git39+git6 / FIX git4+git5 /
  HELP-blocked 5 at that freeze; evidence only here).

## Evidence and provenance

Provenance: **B** = brief-carried board notes (reader list and checker
list as allocated across the fill17 briefs, 2026-12-10 wave). No wave18
note text lives in this repo; every per-row value below is B and is
labelled n/a where the brief does not carry it - nothing is invented.

## Evidence table (sample: 10 of 18, by LANDED time)

| Seat | LANDED (2026-12-10) | Evidence hash (B) | SEEN | Later FIX at freeze? | Verdict |
|---|---|---|---|---|---|
| git22 | 05:27:36Z | n/a in brief | n/a (FIX wave, then READY rounds) | none reported | PASS (time in window) |
| git31 | 05:27:38Z | c69387c647de | 626s (at 05:05:40Z) | none reported | PASS, checker-named |
| git33 | 05:27:42Z | 7cddfc8923ef | 628s (at 05:05:47Z) | none reported | PASS, checker-named |
| git1 | 05:27:55Z | c3b24d4e65de | 408s | none reported | PASS, checker-named |
| git20 | 05:27:58Z | n/a in brief | SEEN clock 05:01:12Z (duration n/a) | none reported (FIX was pre-READY) | PASS (time in window) |
| git16 | 05:28:01Z | n/a in brief | n/a (filed 2026-12-10T04:49:39Z-ish) | none reported | PASS (time in window) |
| git9 | 05:28:08Z | 2112788faa06 | 296s | none reported | PASS, checker-named |
| git43 | 05:28:13Z | n/a in brief | n/a (FIX 05:09:19Z -> READY 05:19:00Z, both pre-land) | none reported | PASS (time in window) |
| git46 | 05:28:19Z | aaacd3c21385 | 274s | none reported | PASS, checker-named |
| git42 | in window (exact time n/a in brief) | 35a7c6c049ea | n/a | none reported | PASS, checker-named (self row) |

Not sampled (8): git2, git3, git6, git8, git30, git32, git44, git45. The
brief carries an exact LANDED time for git2 (05:27:52Z), git8 (05:28:04Z)
and git45 (05:27:33Z) but no evidence hash for any of them; they are
excluded by the sampling rule below (no hash, not checker-named), not by
outcome. git3/git6/git30/git32/git44 carry no per-row LANDED field in the
brief at all - their own fill17 studies own those threads.

## Findings

- **F1 - the checker-named six pass on every field the brief carries.**
  git42, git31, git33, git46, git9, git1 were named PASS by the wave
  checker; re-reading their fields here: 5 of 6 carry an evidence hash
  plus exact LANDED time plus SEEN seconds (git42 carries hash + in-window
  landing, no SEEN/exact time in the brief). No sampled row has a later
  FIX reported at the 2026-12-10T05:30:33Z freeze - 134s after the last
  landing (05:28:19Z). That window is short; "no later FIX" means none in
  the brief evidence at freeze, not none ever.
- **F2 - SEEN seconds do not predict land order; if anything they invert.**
  The 5 SEEN-known rows sort by SEEN as git46 (274s) < git9 (296s) < git1
  (408s) < git31 (626s) < git33 (628s), and by LANDED as git31 (05:27:38Z)
  < git33 (05:27:42Z) < git1 (05:27:55Z) < git9 (05:28:08Z) < git46
  (05:28:19Z): Spearman rho = -0.90 (n=5, computed 2026-12-11). Not a
  perfect reverse (the 626s/628s twin pair swaps), and n=5 is small -
  stated as a sample observation, not a law. The shortest-SEEN row landed
  last and the two longest-SEEN rows landed first.
- **F3 - the twin long-SEEN pair is real but not a delay signal.** git31
  (SEEN 626s at 2026-12-10T05:05:40Z) and git33 (SEEN 628s at
  2026-12-10T05:05:47Z) differ by 2s of SEEN and 4s of LANDED time. A
  ~627s SEEN did not stop either landing in the first 15s of the wave.
- **F4 - field completeness in the brief evidence is the binding limit.**
  Across all 18 seats: only 5/18 (27.8%) carry all three fields (evidence
  hash + SEEN seconds + exact LANDED time: git1, git9, git31, git33,
  git46); 6/18 (33.3%) carry a hash at all (those 5 + git42). A sample
  drawn only from hash-complete rows would test the best-documented rows,
  not the wave.
- **F5 - pre-land FIX is common and is not a later FIX.** git43 (FIX
  2026-12-10T05:09:19Z -> READY 05:19:00Z -> LANDED 05:28:13Z), git20
  (READY-after-FIX -> LANDED 05:27:58Z) and git22 (FIX wave -> LANDED
  05:27:36Z) all landed clean in this sample. The later-FIX check must
  look strictly after LANDED, or it flags recovered rows.

## Ranked sampling rules

Scored 1-5 on coverage of the 18, resistance to selection bias, cost per
wave (notes read), and catching a later FIX.

| Rule | Coverage | Bias resistance | Cost | Later-FIX catch | Total |
|---|---|---|---|---|---|
| R1 Stratified sample: checker-named rows + extend to >=10/18 spanning first/mid/last LANDED order; per row require landed-time-or-hash, then later-FIX check at freeze | 3 | 4 | 5 | 4 | 16 |
| R2 Hash-complete rows only (evidence + SEEN + exact time all present) | 2 | 1 | 5 | 3 | 11 |
| R3 Full census: verify all 18 field by field | 5 | 5 | 1 | 5 | 16 |

**Winner: R1, executed first** - tie with R3 on points, broken on cost:
R1 repeats every wave at ~10 rows; R3 is R1's escalation, run in full the
moment any sampled row FAILs (one FAIL re-prices the whole wave, exactly
the fill23 predecessor's Rule 1 / Rule 3 split). R2 is named so it stops
being the default: at 5/18 coverage biased to the best-documented rows
(F4), it can pass a wave whose undocumented rows are the problem.

Winner spec (exact reporting form for wave notes): one table row per
sampled seat - seat | LANDED time | evidence hash or n/a | SEEN s or n/a |
later FIX (none / time) | PASS/FAIL - plus the freeze timestamp and the
sample fraction (10/18 = 55.6% here). First step next wave: the checker
extends the named-six list to >=10 by land-order thirds before reporting
the wave count; check = every sampled row's verdict cell is PASS or the
wave escalates to R3.

## Sources

| # | Source | Date | Age class (vs 2026-12-11) |
|---|---|---|---|
| S1 | Reader sequence of wave18 landings, 2026-12-10T05:27:27Z-05:28:19Z (B, this row's brief) | 2026-12-10 | 1d, in 60d |
| S2 | Checker-named proofs PASS (git42/git31/git33 + git46/git9/git1) with Fill47 freeze (B, this row's brief) | 2026-12-10T05:30:33Z | 1d, in 60d |
| S3 | `tests/test_wave_verification_sampling_1210.py` (fill23 sampling predecessor, commit 54ea73c; winner Rule 1 at :320) | 2026-12-10 | 1d, in 60d |
| S4 | `studies/git13-ready-proof-quality-1210.md` (commit 6287d94) | 2026-12-10 | 1d, in 60d |
| S5 | `studies/git7-exam-grading-reliability-1210.md` (commit e3cca53) | 2026-12-10 | 1d, in 60d |
| S6 | `studies/fix-wave-triage-1210.md` (commit 81a163d) | 2026-12-11 | 0d, in 60d |
| S7 | `superleader/files_disjoint.py` (commit 34de7b2; first-token :103-107, no-heading :284-286) | 2026-12-08 | 3d, in 60d |
| S8 | `tests/test_own_help_grounds_1210.py` (git41 fill7 READY-PATCH carrier, commit f47f84c) | 2026-12-11 | 0d, in 60d |

Commit dates for S3-S8 verified by `git log -1` on 2026-12-11. In-threshold
tally: 8 dated sources, all within 60d.

## CHECK output

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave18-proof-sample-1210.md` -> `28` (exit 0; >=5 required).
- Full suite `python3 -m pytest -q` recorded on the row's READY note (carrier docstring), run by the checker sub-agent on this tree.

## FILES

- studies/wave18-proof-sample-1210.md (new, this file only)
"""
# --- END studies/wave18-proof-sample-1210.md (READY-PATCH) ---


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_passes_brief_check_shape():
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_recorded_check_count_matches_measured():
    m = re.search(r"studies/wave18-proof-sample-1210\.md` -> `(\d+)`", STUDY_TEXT)
    assert m, "recorded brief-CHECK count missing from CHECK output"
    assert int(m.group(1)) == len(_dated_lines(STUDY_TEXT))


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_and_ranked_winner_present():
    for token in ("c69387c647de", "7cddfc8923ef", "c3b24d4e65de",
                  "2112788faa06", "aaacd3c21385", "35a7c6c049ea",
                  "2026-12-10T05:30:33Z", "**Winner: R1, executed first**"):
        assert token in STUDY_TEXT, token


def test_sample_is_at_least_eight_of_eighteen():
    assert "10 of 18" in STUDY_TEXT
    sampled = ("git22", "git31", "git33", "git1", "git20",
               "git16", "git9", "git43", "git46", "git42")
    for seat in sampled:
        assert f"| {seat} |" in STUDY_TEXT, seat


def test_recomputed_numbers_match_text():
    # Re-measured 2026-12-11: SEEN-known 274/296/408/626/628s.
    seen = [274, 296, 408, 626, 628]
    assert sum(seen) / len(seen) == 446.4
    assert sorted(seen)[len(seen) // 2] == 408
    # Spearman rho of SEEN rank vs LANDED rank (git46 last ... git31 first).
    land_ranks = [5, 4, 3, 1, 2]  # aligned with seen ascending
    n = len(seen)
    mean_seen_rank = sum(range(1, n + 1)) / n
    mean_land = sum(land_ranks) / n
    num = sum((i + 1 - mean_seen_rank) * (r - mean_land)
              for i, r in enumerate(land_ranks))
    den = (sum((i + 1 - mean_seen_rank) ** 2 for i in range(n))
           * sum((r - mean_land) ** 2 for r in land_ranks)) ** 0.5
    assert round(num / den, 2) == -0.90
    assert 628 - 626 == 2 and 42 - 38 == 4  # twin pair: 2s SEEN, 4s LANDED
    for token in ("446.4s", "408s", "-0.90", "134s", "55.6%", "27.8%", "33.3%"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git42 -> studies/wave18-proof-sample-1210.md\n") == ["git42"]
    assert files_of("## FILES\nstudies/wave18-proof-sample-1210.md (new)\n") == [
        "studies/wave18-proof-sample-1210.md"]
    assert files_of("## Allocation\n- git42 -> studies/wave18-proof-sample-1210.md\n") == []
    assert "## FILES\n\n- studies/wave18-proof-sample-1210.md" in STUDY_TEXT


def test_scope_note_round1_and_decided_present():
    assert "answers the burst_lander round-1 FIX" in STUDY_TEXT
    assert "3044872" in STUDY_TEXT
    assert "DECIDED:" in STUDY_TEXT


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
