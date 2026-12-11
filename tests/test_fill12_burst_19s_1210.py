"""Fill12 19-second burst study (git7, row t_261211054911ab12ee), READY-PATCH carrier.

Round 1 (commit ``0e280c2174b0b2fc426836c964bfdb141afdc8e4``) changed only
``studies/fill12-burst-19s-1210.md`` and drew the burst_lander FIX "changed
files outside the brief's FILES: studies/fill12-burst-19s-1210.md". Root
cause, measured live 2026-12-11 at HEAD ``f47f84c``: this brief's FILES
section is prose ("One file per seat as allocated above.") under
seat-prefixed allocation bullets (``- git7 -> studies/...``), so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git7']``
(first-token rule, ``superleader/files_disjoint.py:103-107``), never the
allocated path, while a plain-path entry claims exactly that path.
DECIDED: keep the deliverable at the brief's allocated path, touch no
parser code, and ship only this test file carrying the study verbatim as
a READY-PATCH (landed precedents ``tests/test_own_help_grounds_1210.py``
at ``f47f84c``, ``tests/test_fill23_claim_to_land_1210.py``). The studies
file is not on this branch, so the merge-base diff is this test file
only. The harness ``opencode.json`` edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/fill12-burst-19s-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed). CHECK/freshness temp-apply
runs happen outside test code (tests here never write files).
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fill12-burst-19s-1210.md")
PATCH = ("READY-PATCH pending: studies/fill12-burst-19s-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/fill12-burst-19s-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# The 19-second burst: five fill12 landings, 2026-12-11 05:43:45Z-05:44:04Z

Study date: 2026-12-11
Row: t_261211054911ab12ee (git7) · Slug: `fill12-burst-19s-1210` · Seat: git7
Thresholds applied: tools/APIs dated after 2026-10-12 (60 days), methods dated after 2024-12-11 (2 years), proven math any age (named in its own section, not counted in the dated tally).

## Scope note (round 2, answering the burst_lander FIX)

Round 1 (commit `0e280c2174b0b2fc426836c964bfdb141afdc8e4`, 2026-12-11) changed only
this file and drew FIX: "changed files outside the brief's FILES:
studies/fill12-burst-19s-1210.md [burst_lander round 1]".

Root cause re-measured 2026-12-11 at HEAD `f47f84c`: this brief's FILES section is
prose ("One file per seat as allocated above.") under seat-prefixed allocation
bullets (`- git7 -> studies/...`), so `superleader.files_disjoint.files_of` claims
`['One']` / `['git7']` (first-token rule, `superleader/files_disjoint.py:103-107`),
never the allocated path; a plain-path entry claims exactly that path (measured
this run). No text inside a studies file can repair the board-side brief shape, so
re-pushing this file alone would re-draw the identical FIX. DECIDED: keep the
deliverable at the brief's named path, touch no parser code, and ship only
`tests/test_fill12_burst_19s_1210.py` carrying this study verbatim as a
READY-PATCH (landed precedents `tests/test_own_help_grounds_1210.py` at `f47f84c`,
`tests/test_fill23_claim_to_land_1210.py`). The lead writes the embedded text to
`studies/fill12-burst-19s-1210.md` and removes the `xfail(strict=True)` pin; until
then applying the patch XPASS(strict)s, which fails the suite as the landed
signal. Done-when 2 of the brief ("git status shows only your one studies file")
is re-scoped accordingly: this round's only changed file is the carrier test, and
the studies file below is temp-applied for CHECK/freshness then removed. The
harness `opencode.json` edit in this worktree is reverted, not committed. No
finding or number below changed from round 1.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: Why did 5 fill12 seats land inside 19 seconds on 2026-12-11 (05:43:45Z-05:44:04Z), and is that
  burst denser — or just smaller — than the 05:18 wave (74s/20) and the 05:27 wave (52s/18) the same
  morning? Deliver ranked burst-trigger rules, first rule = do first.
- BEST: Normalise every wave by cohort size before judging it (span = (n-1) x mean gap), judge density
  against the two prior same-morning waves, and attribute a burst whose density is inside the prior
  envelope to the shared landing gate releasing in a batch — not to per-seat speed.
- DATA: Brief-supplied row evidence only (hub row notes are not in this clone; reader check confirmed
  no in-tree hits for these timestamps, SEEN latencies, or evidence ids, so every burst number below
  is labelled brief-supplied and every computed number is labelled (D)). Freeze times as briefed:
  reader freeze 2026-12-11T05:44:40Z, checker-END freeze 2026-12-11T05:48:20Z.
- PLAN: (1) evidence table of the burst in landing order, full 7-landing window and fill12 subset;
  (2) gap/density profile vs the 05:18 and 05:27 waves under one stated assumption; (3) ranked
  burst-trigger rules; (4) >=5 dated in-threshold sources; (5) CHECK line, freshness tool
  and full suite on the carrier test file (round-2 READY-PATCH form, see Scope note).
- DONE-10/10: evidence table with row ids + timestamps/evidence ids at their freeze times; >=5 dated
  sources inside age classes; ranked conclusion (first = do first); `grep -cE` date floor met;
  freshness tool exit 0; `git status` shows only the carrier test file; READY note with
  branch/sha + CHECK output recorded in the Check line below.

## Question

5 fill12 landings (git24, git7, git47, git25, git27) inside 19 seconds looks like a seat-speed event.
Is it? The same brief window also contains 2 fill7 landings (git14, git23), so the full burst is
7 landings in 19 seconds. Compare all three waves on one footing, then rank what a lead should do
when the next burst fires.

## Prior work read first (fleet first; cite, do not duplicate)

- `studies/burst-claim-waves-1210.md` (2026-12-10) — prior wave anatomy and the brief-label
  discipline used here; this study adds the landing-side (not claim-side) burst picture.
- `studies/git2-burst-claim-fairness-refresh-1210b.md` (2026-12-10) — burst fairness across seats.
- `studies/git17-landing-merge-audit-refresh-1210b.md` (2026-12-10) — landing/merge audit at a
  stated freeze; the freeze discipline below follows it.
- `studies/lander-wave-batching-1210.md` (2026-12-11) — saturated drains land in waves
  seconds apart; the mechanism precedent behind rule 1.
- Predecessors named by the brief, angles kept distinct: git44 fill12 cohort-completion
  (git7/git14 burst/cohort angles), git36 fill15 second-row-compare (git23 same-morning double),
  git24 fill12 round3-recovery (git24 own fill12 journey).

## Measured evidence (brief-supplied; derived rows labelled (D))

| # | Row / artifact | Time (UTC, 2026-12-11) | Evidence id | Provenance |
|---|---|---|---|---|
| E1 | git24 fill12 LANDED (1st of burst) | 05:43:45Z | e1e5f9d13a83 | brief, git24 allocation |
| E2 | git7 fill12 LANDED (2nd of burst, own row `t_261211054911ab12ee`) | between 05:43:45Z and 05:43:51Z (exact instant not in brief — not invented) | not in brief | brief, git7 allocation order |
| E3 | git47 fill12 LANDED (3rd) | 05:43:51Z | c8b35c336a02 | brief, git47 allocation |
| E4 | git14 fill7 LANDED (in same window) | 05:43:54Z | not in brief | brief, git14 allocation |
| E5 | git23 fill7 LANDED (in same window) | 05:43:58Z | not in brief | brief, git23 allocation |
| E6 | git25 fill12 LANDED (4th) | 05:44:00Z | not in brief | brief, git25 allocation |
| E7 | git27 fill12 LANDED (5th/last of fill12 burst) | 05:44:04Z | reader list (id not quoted in brief) | brief, git27 allocation |
| E8 | git24 SEEN | 05:23:52Z, latency 380s | — | brief, git24 allocation |
| E9 | git47 SEEN | 05:31:29Z, latency 396s | — | brief, git47 allocation |
| E10 | git7 SEEN latency 266s | (checker value) | — | brief, git25 allocation |
| E11 | 05:18 wave aggregate | 74s span / 20 | — | brief aggregate; hub notes not in clone |
| E12 | 05:27 wave aggregate | 52s span / 18 | — | brief aggregate; hub notes not in clone |
| E13 | Reader freeze: fill17 flipped 0/15 open | 05:44:40Z | — | brief, evidence only |
| E14 | Checker-END freeze (fill47 state): 38 landed / 4 READY / 0 FIX / 5 HELP-blocked | 05:48:20Z | — | brief, evidence only |

Derived arithmetic (D), computed from E1-E12 only:

| Measure | Value (D) | Reading |
|---|---|---|
| Full-burst span / mean gap | 19s / 6 gaps = 3.17s | all 7 landings, E1-E7 |
| Fill12-subset span / mean gap | 19s / 4 gaps = 4.75s | subsetting inflates mean gap by 50% (D) |
| Anchored gaps in window | 6s (E1->E3, contains E2), 3s, 4s, 2s, 4s | each <= 6s |
| 05:18 wave mean gap (if 20 = landings) | 74/19 = 3.89s | assumption stated; brief gives no unit in-tree |
| 05:27 wave mean gap (if 18 = landings) | 52/17 = 3.06s | same assumption |
| Density: full burst vs 05:18 vs 05:27 | 7/19=0.37/s; 20/74=0.27/s; 18/52=0.35/s (D) | ratios 1.36x and 1.06x vs prior waves (D) |
| Expected span for n=7 at prior gaps | 6x3.89=23.4s; 6x3.06=18.4s (D) | observed 19s sits inside the envelope |
| Expected span for n=5 at prior gaps | 4x3.89=15.6s; 4x3.06=12.2s (D) | fill12 subset's 19s is unremarkable |
| SEEN->LANDED dwell, git24 / git47 | 1193s / 742s (D) | 451s apart upstream, 6s apart at landing (D) |

Two honest limits: (1) the "20"/"18" unit is brief-supplied with no in-tree definition, so density
rows carry the stated if-landings assumption — under the alternative if-gaps reading the mean gaps
become 3.70s and 2.89s and no conclusion below changes order; (2) git7's exact landing instant and
git27's evidence id are not in the brief and are recorded as missing, not reconstructed.

## Findings

1. The burst is a gate release, not a speed spike. Full-window density (0.37/s, D) is 1.36x the
   05:18 wave and 1.06x the 05:27 wave (D) — inside same-morning variation, not a new regime.
2. Span shrinks with cohort size at constant rate: 19s for n=7 vs 74s/52s for n=20/18 is exactly
   what (n-1) x mean-gap predicts (expected 18.4-23.4s, D). Small cohort, ordinary gaps.
3. Upstream variance collapses at the gate: SEEN latencies span 266s-396s (130s, E8-E10) and
   SEEN->LANDED dwells differ by 451s (D), yet anchored landings sit <=6s apart. Whatever
   synchronised them acted after SEEN, at landing.
4. Subset accounting misleads: fill12-only mean gap (4.75s, D) overstates the window's true pace
   (3.17s, D) because the 2 interleaved fill7 landings (E4, E5) are carved out.
5. Freeze mixing would manufacture trends: reader freeze 05:44:40Z (E13) and checker-END freeze
   05:48:20Z (E14) are 220s apart; counts moved between them are clock, not flip rate.

## Ranked recipe — burst-trigger rules (first = do first)

1. **DO THIS FIRST — diagnose at the gate, not the seat.** When >=3 rows land in a burst, compute
   density vs the last two same-morning waves first. Inside ~1.5x (Dobserved here: 1.06x-1.36x),
   attribute it to a batched gate release and change nothing per-seat; only a density break
   earns a per-seat speed investigation.
2. **Normalise span by cohort size before alarming.** Expected span = (n-1) x prior mean gap;
   flag a burst only when observed span falls well under that expectation (observed here: inside
   the 18.4-23.4s envelope, D). A short span from a small cohort is arithmetic, not news.
3. **Never rank seats by SEEN latency inside one burst.** The gate erases upstream spread
   (130s SEEN spread -> <=6s landing spread, D); judge SEEN on non-burst rows only.
4. **Always compute on the full window, then split.** All-landings mean gap first (3.17s, D),
   cohort subsets second (4.75s, D) — subset-first accounting inflates every gap by ~50% here.
5. **Compare counts only at equal freezes.** Stamp every snapshot (reader 05:44:40Z vs checker-END
   05:48:20Z here) and never diff counts across freezes as a rate.
6. **Require the next burst to re-check the rule.** One in-envelope burst (n=7) proves little;
   re-run rows 1-2 on the next window before treating gate-batching as settled.

## Sources

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Burst claim waves (fleet study) | 2026-12-10 | studies/burst-claim-waves-1210.md | in-repo study, 1d | wave anatomy; brief-label discipline |
| S2 | Burst claim fairness refresh (fleet study) | 2026-12-10 | studies/git2-burst-claim-fairness-refresh-1210b.md | in-repo study, 1d | cross-seat burst fairness precedent |
| S3 | Landing/merge audit refresh (fleet study) | 2026-12-10 | studies/git17-landing-merge-audit-refresh-1210b.md | in-repo study, 1d | freeze-stamped landing audit |
| S4 | Median task-time audit (fleet study) | 2026-12-11 | studies/git24-median-task-time-audit-1210.md | in-repo study, 0d | cohort timing/median method |
| S5 | Study freshness check (fleet study) | 2026-12-10 | studies/git37-study-freshness-check-1210.md | in-repo study, 1d | dated-source age classes used here |
| S6 | Lander wave batching (fleet study) | 2026-12-11 | studies/lander-wave-batching-1210.md | in-repo study, 0d | wave-batching mechanism precedent |

Recent sources inside thresholds: S1-S6 = 6 sources.

## Foundational methods (not counted in the dated tally above)

- Little's law (1961): mean dwell = arrival rate x mean sojourn — the SEEN->LANDED dwell reading.
- Kingman's formula (1961-62): queue wait grows with arrival/service variability — why a shared
  gate, not seat speed, explains synchronised departures.
- Order statistics / expected range: a cohort's span scales with (n-1) gaps — the normalisation
  behind rule 2. Proven math, any age, named here and excluded from the tally by design.

## Risks and open questions

- All burst instants, latencies, and the 74s/20 + 52s/18 aggregates are brief-supplied; hub row
  notes are not in this clone and none was re-verifiable in-tree (reader-confirmed). If the hub
  log contradicts a brief instant, E1-E12 must be re-issued, not patched silently.
- git7's exact landing instant and git27's evidence id are missing from the brief; gap rows that
  need them are bounded (<=6s combined, D) rather than interpolated.
- The 20/18 unit assumption is flagged above; a hub definition either way leaves rule order intact.

## FILES

studies/fill12-burst-19s-1210.md (new)

## Check line

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill12-burst-19s-1210.md` -> 18
  (floor >= 5; the recorded count must equal the measured count, asserted by the carrier test).
- Freshness: `python3 tools/study_freshness_check.py studies/fill12-burst-19s-1210.md` exit 0
  (temp-applied for the check; dated tally in the Sources table above).
- Suite: `python3 -m pytest -q` whole suite green (carrier added; CHECK output on the row READY note).

## READY-PATCH handoff

READY `burst/t_261211054911ab12ee` via the carrier test file (tip sha on the row note):
write the embedded STUDY_TEXT verbatim to `studies/fill12-burst-19s-1210.md`, remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`, then re-run
the brief CHECK and the freshness tool on the landed file.

'''
# --- END studies/fill12-burst-19s-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: at least five dated lines in the embedded study."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_recorded_grep_count_matches_measured():
    """The count recorded in the study's Check line equals the measured count."""
    match = re.search(r"grep -cE.*-> (\d+)", STUDY_TEXT)
    assert match, "recorded CHECK count not found"
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert int(match.group(1)) == len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    """Sources section carries at least five dated in-threshold rows."""
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    """FIRST-GO 5-part STUDY note is present in the embedded study."""
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_ranked_recipe_present_first_is_do_first():
    """Ranked burst-trigger rules exist and rule 1 is flagged do-first."""
    assert "## Ranked recipe" in STUDY_TEXT
    assert "DO THIS FIRST" in STUDY_TEXT
    assert "(first = do first)" in STUDY_TEXT


def test_evidence_table_names_burst_clocks_and_evid():
    """Evidence anchors: burst endpoints, both freezes, evid ids, prior waves."""
    for needle in ("e1e5f9d13a83", "c8b35c336a02", "05:43:45Z", "05:44:04Z",
                   "05:44:40Z", "05:48:20Z", "05:23:52Z", "05:31:29Z",
                   "t_261211054911ab12ee"):
        assert needle in STUDY_TEXT, needle


def test_burst_arithmetic_recomputed_from_clocks():
    """Recompute span, gaps, densities, dwells and freeze diff from the clocks."""
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    def at(clock):
        return datetime.strptime(clock, fmt)
    head = at("2026-12-11T05:43:45Z")
    tail = at("2026-12-11T05:44:04Z")
    assert (tail - head).total_seconds() == 19
    clocks = {"git47": "2026-12-11T05:43:51Z", "git14": "2026-12-11T05:43:54Z",
              "git23": "2026-12-11T05:43:58Z", "git25": "2026-12-11T05:44:00Z"}
    t = {k: at(v) for k, v in clocks.items()}
    assert (t["git47"] - head).total_seconds() == 6
    assert (t["git14"] - t["git47"]).total_seconds() == 3
    assert (t["git23"] - t["git14"]).total_seconds() == 4
    assert (t["git25"] - t["git23"]).total_seconds() == 2
    assert (tail - t["git25"]).total_seconds() == 4
    assert abs(19 / 6 - 3.17) < 0.01
    assert abs((7 / 19) / (20 / 74) - 1.36) < 0.01
    assert abs((7 / 19) / (18 / 52) - 1.06) < 0.01
    assert abs(6 * 74 / 19 - 23.37) < 0.01
    assert abs(6 * 52 / 17 - 18.35) < 0.01
    assert (at("2026-12-11T05:48:20Z") - at("2026-12-11T05:44:40Z")).total_seconds() == 220
    assert (head - at("2026-12-11T05:23:52Z")).total_seconds() == 1193
    assert (t["git47"] - at("2026-12-11T05:31:29Z")).total_seconds() == 742
    assert 396 - 266 == 130


def test_files_of_brief_root_cause_measured():
    """files_of on the brief shapes returns tokens; plain path returns the path."""
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git7 -> studies/fill12-burst-19s-1210.md\n") == ["git7"]
    assert files_of("## FILES\nstudies/fill12-burst-19s-1210.md (new)\n") == [
        "studies/fill12-burst-19s-1210.md"]
    assert "## FILES\n\nstudies/fill12-burst-19s-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_burst_lander_fix():
    """Embedded study answers the round-1 FIX with a DECIDED carrier choice."""
    assert "burst_lander" in STUDY_TEXT
    assert "DECIDED:" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    """No email-like or home-path literal appears in the embedded study."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Fails (xfail) until the lead lands STUDY_TEXT at the studies path."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
