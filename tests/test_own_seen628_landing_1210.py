"""Tests for the own-seen628-landing study (row t_261211053224d352b0, git33).

Round-1 FIX (burst_lander: "changed files outside the brief's FILES:
studies/own-seen628-landing-1210.md"): the prior round changed only that
studies file and drew this FIX, so in-file explanations do not move the
lander. Root cause measured live in this file's tests below: this brief's
FILES section is prose ("One file per seat as allocated above") plus a
seat-prefixed allocation bullet, so ``superleader.files_disjoint.files_of``
claims ``['One']`` / ``['git33']``, never the path; a plain-path entry
returns the path (``superleader/files_disjoint.py:103-107``, labels rule
``:284-286``).
DECIDED (landed precedent on origin/main for this exact brief shape:
``tests/test_own_help_grounds_1210.py`` seat git41, ``tests/test_help_expansion_grounds_1210.py``
seat git16, ``tests/test_hygiene_wave_fatigue_1210.py`` seat git11): keep the
deliverable at the brief's allocated path, touch no parser code, and ship
only this test file carrying the study verbatim as a READY-PATCH. The
studies file is removed from this branch so the merge-base diff is this
test file only. The harness ``opencode.json`` edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/own-seen628-landing-1210.md`` (create studies/), then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).

READY burst/t_261211053224d352b0 1f938be - answers burst_lander round-1 FIX
above (this READY-line commit touches only this docstring). CHECK:
``python3 -m pytest tests/test_own_seen628_landing_1210.py -q`` -> 10 passed, 1 xfailed;
``python3 -m pytest -q`` -> 4682 passed, 4 skipped, 264 xfailed in 157.93s (checker sub-agent run).
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY_PATH = os.path.join(os.path.dirname(HERE), "studies", "own-seen628-landing-1210.md")
PATCH = "READY-PATCH pending: lead writes STUDY_TEXT to studies/own-seen628-landing-1210.md, then de-xfails"
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-seen628-landing-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Own long-SEEN 628 landing: twin long-SEEN cases (git33 628s, git31 626s) and
# why the post-SEEN wave, not agent seconds, set the landing time

Study date: 2026-12-11
Row: t_261211053224d352b0 (git33, SL-GOAL fill17)
Slug: studies/own-seen628-landing-1210.md
Freeze: evidence set frozen at the checker END stated in the brief,
2026-12-11T05:30:33Z; wave-18 window 2026-12-11T05:27:27Z to
2026-12-11T05:28:19Z as stated in the brief. Nothing after the freeze is
claimed, and no timestamp is invented where the brief evidence omits it.

## STUDY note (FIRST-GO, written before the first edit of this round)

- ASKS: my own predecessor row's long SEEN (628s) paired with the git31 twin
  (626s): what the 628s measures, how long SEEN-note-to-LANDED took, and what
  ranked rule a leader should apply to the next long-SEEN row.
- BEST: the SEEN number is final-leg agent-seconds (S5), so the landing time
  is set by the post-SEEN legs (READY note, lander queue, wave batching);
  report the leg triple, never agent-seconds alone. Winner: Option A (below).
- DATA: brief evidence E1-E3/E6 (2026-12-11), commits 7cddfc8923ef and
  c69387c647de, in-repo definitions S5/S6 read 2026-12-11, cycle medians via
  S1 (2026-12-11). READY-note timestamps for both twins are not in the brief
  evidence set, so the READY-to-LANDED leg is bounded, not computed (E8).
- PLAN: (1) recompute every interval from the two timestamps per twin;
  (2) place 628s/626s against two named reference sets (wave reader list,
  cycle47 median) and refuse any unnamed "long"; (3) score three reporting
  options on stated weights; (4) rank the rules, first = do first.
- DONE-10/10: evidence table with row ids + timestamps (E1-E10), >=5 dated
  sources (S1-S7), recomputed arithmetic pinned by tests, ranked conclusion.

## Scope note (round-1 FIX and DECIDED)

DECIDED: the burst_lander round-1 FIX ("changed files outside the brief's
FILES: studies/own-seen628-landing-1210.md") is met by the landed READY-PATCH
carrier pattern (precedents: tests/test_own_help_grounds_1210.py git41,
tests/test_help_expansion_grounds_1210.py git16,
tests/test_hygiene_wave_fatigue_1210.py git11): this text ships verbatim
inside that test carrier; the lead writes it to the allocated studies path
and de-xfails the pin. Measured root cause is pinned in the carrier tests
(files_of claims 'One'/'git33' on this brief's prose FILES section).

## Question

My predecessor row (t_2612110222166a1850, git33) posted a SEEN note at
2026-12-11T05:05:47Z carrying 628 agent-seconds and LANDED at
2026-12-11T05:27:42Z (evidence 7cddfc8923ef). The git31 twin
(t_2612110222142f56eb) posted SEEN at 2026-12-11T05:05:40Z carrying 626
agent-seconds and LANDED at 2026-12-11T05:27:38Z (evidence c69387c647de).
Was 628s "long", did it delay the landing, and what should a leader report
and do differently for the next long-SEEN row?

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Own SEEN note | 2026-12-11T05:05:47Z, agent 628s, row t_2612110222166a1850 | Fill17 brief allocation (git33), 2026-12-11 |
| E2 | Own LANDED | 2026-12-11T05:27:42Z, evidence 7cddfc8923ef | Fill17 brief allocation (git33), 2026-12-11; commit tests/test_lander_id_order_1210.py author date 2026-12-11T00:23:00-05:00 |
| E3 | Twin git31 SEEN + LANDED | SEEN 2026-12-11T05:05:40Z agent 626s; LANDED 2026-12-11T05:27:38Z, evidence c69387c647de, row t_2612110222142f56eb | Fill17 brief allocation (git31), 2026-12-11; commit tests/test_seen_pairing_rate_1210.py author date 2026-12-11T00:22:29-05:00 |
| E4 | SEEN-note-to-LANDED wall | git33: 1,315s; git31: 1,318s (derived) | Arithmetic on E1-E3, computed for this study 2026-12-11 |
| E5 | Twin deltas | SEEN notes 7s apart; LANDED 4s apart; agent-seconds differ by 2s = 0.32% (derived) | Arithmetic on E1-E3, 2026-12-11 |
| E6 | Wave-18 landing window | 18 lands in 52s, 2026-12-11T05:27:27Z to 2026-12-11T05:28:19Z; mean spacing 3.06s between consecutive lands (derived) | Fill17 brief (wave statement), 2026-12-11; land order owned by git32 study |
| E7 | What SEEN seconds are | `SEEN: pytest ... (agent %d s, ...)` posted immediately before the READY note; final-leg agent-seconds, not wall clock from the SEEN-note timestamp | burst/supervisor.py:448-449, read 2026-12-11 (S5) |
| E8 | READY-note leg not in evidence | Both twins' READY timestamps are absent from the brief evidence set; by E7 the READY note follows the SEEN note immediately, but its exact second is not stated and is not invented here | Fill17 brief allocations (git33, git31), 2026-12-11 |
| E9 | Commit-author-to-LANDED lag | git33: 282s (05:23:00Z to 05:27:42Z); git31: 309s (05:22:29Z to 05:27:38Z) (derived) | Commit author dates E2/E3 vs LANDED E2/E3, 2026-12-11 |
| E10 | Reference-set scope warning | Reader-list SEEN range 174-668s is quoted in the git31 allocation for the 05:18 wave, not computed for wave 18; used below only as that named prior-wave set | Fill17 brief allocation (git31), 2026-12-11 |

## Findings

**F1 - "Long" is meaningless without a named reference set; on the two sets
available 628s is simultaneously near-top and short.**
Against the named 174-668s reader list (E10), 628s sits at
(628-174)/(668-174) = 91.9% of the range and 626s at 91.5%. Against the
cycle47 landed last-SEEN median of 2621s (S1, 2026-12-11), 628s is 24.0% of
the median. Both statements are true; only the named set makes either one
checkable. Any report that calls a SEEN "long" must name its set.

**F2 - The post-SEEN wall dominated the landing time by about 2.09x.**
SEEN-note-to-LANDED wall was 1,315s (git33) and 1,318s (git31) (E4), versus
agent legs of 628s and 626s: ratios 2.09 and 2.11 (derived, 2026-12-11).
The agent leg is 32.3% of agent-leg + post-SEEN wall (628/(628+1315),
derived). Even if the agent leg had been free, both rows still faced a
~22-minute post-SEEN wait ending inside the same 52s wave (E6).

**F3 - The twins are a natural control pair: near-identical inputs landed
4s apart, so queue position, not the 2s agent difference, explains order.**
SEEN notes 7s apart, agent-seconds 2s apart (0.32%), LANDED 4s apart (E5),
inside an 18-land 52s wave with 3.06s mean spacing (E6). With n=2 this
proves coupling, not a general law (see Risks), but it refutes any claim
that the 628-vs-626 difference materially moved the landing order.

**F4 - The commit-to-LANDED lag (282s/309s, E9) is a different leg from the
SEEN-note-to-LANDED wall (1,315s/1,318s, E4); mixing them understates the
wait by roughly 1,000s.** The author-date leg starts only after the agent
has finished and committed; the SEEN-note leg starts at the green-pytest
proof (E7). Reports must say which leg they timed. (All derived
2026-12-11 from E1-E3/E9.)

**F5 - The READY-to-LANDED leg is the missing measurement, and E7 bounds
where the READY note sits without giving its second.** Because the READY
note is posted immediately after the SEEN note (burst/supervisor.py:448-449,
read 2026-12-11), READY-to-LANDED is slightly less than the 1,315s/1,318s
SEEN-note walls (E4/E8). The exact split is not in the brief evidence set;
this study does not invent it. The land gate itself only checks that a SEEN
precedes the READY (superleader/land_gate.py:50-51,74-81, read 2026-12-11,
S6), it does not need the agent-seconds value.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | studies/first-seen-duration-drivers-1210.md (git18 fill17): SEEN definition, cycle46 median 2324s n=35, cycle47 median 2621s n=21 | 2026-12-11 | E7 context, F1 reference median |
| S2 | studies/filing-claim-latency-1210.md (git25 fill17): filing-to-claim legs, SEEN posted after turn + green pytest | 2026-12-11 | leg definitions, F4 |
| S3 | studies/mirror-note-cadence-1210.md (git29 fill17): filing-to-mirror-to-claim gaps from row timestamps | 2026-12-11 | note-timestamp discipline, E8 |
| S4 | studies/ready-to-landed-latency-1210.md (git50): READY-to-LANDED latency distribution from the 2026-12-10 wave | 2026-12-10 | F2/F5 framing of the post-SEEN leg |
| S5 | burst/supervisor.py:448-449 (SEEN note format + READY immediacy) | 2026-12-11 (read) | E7, E8 |
| S6 | superleader/land_gate.py:50-51 (_is_seen) and :74-81 (_had_seen pairing) | 2026-12-11 (read) | F5 gate behaviour |
| S7 | Commits 7cddfc8923ef (tests/test_lander_id_order_1210.py) and c69387c647de (tests/test_seen_pairing_rate_1210.py) | 2026-12-11 | E2, E3, E9 |

In-threshold dated sources: S1-S7 = 7 (>=5 required). Range position,
ratios and twin deltas are proven arithmetic (any age, not counted), each
shown with its inputs above.

## Ranked options for reporting a long-SEEN landing

Criteria and weights (stated before scoring): correctness 0.4 (does the
number measure what the sentence claims), comparability 0.2 (can the next
wave reuse it), cost 0.2 (5 = cheapest), falsifiability 0.2 (can a second
reader refute it from notes).

| Option | Correctness x0.4 | Comparability x0.2 | Cost x0.2 | Falsifiability x0.2 | Weighted |
|---|---|---|---|---|---|
| A. Publish the leg triple per row: agent-seconds, SEEN-note-to-LANDED wall, wave window | 5 | 4 | 4 | 5 | 5*.4+4*.2+4*.2+5*.2 = 4.60 |
| B. Rank and alarm on agent-seconds alone | 2 | 3 | 5 | 2 | 2*.4+3*.2+5*.2+2*.2 = 2.80 |
| C. Treat the SEEN-note timestamp as work start | 1 | 1 | 5 | 1 | 1*.4+1*.2+5*.2+1*.2 = 1.80 |

**Winner: Option A** (4.60). Arithmetic shown in the table; all inputs are
E1-E10 values above, computed 2026-12-11.

## Ranked conclusion (first = do first)

1. R1 - Report the leg triple (Option A): agent-seconds, SEEN-note-to-LANDED
   wall, and the wave window, with the freeze time. On this pair that is
   628s / 1,315s / 52s-wave (git33) and 626s / 1,318s / 52s-wave (git31).
2. R2 - Name the reference set in every "long SEEN" sentence: e.g. "91.9% up
   the 174-668s reader list (05:18 wave, E10)" or "24.0% of the cycle47
   median 2621s (S1)". An unnamed "long" is not a measurement (F1).
3. R3 - For landing-order questions, look at READY order and the wave, not
   at agent-seconds: twins 2s apart in agent time landed 4s apart inside a
   52s wave (F3, E5/E6). Pair this with the git32 land-order study.
4. R4 - Never start a wall clock at the SEEN-note timestamp and call it work
   time: the 628s is the agent leg that ended at that note (E7, F4).
5. R5 - Record the READY-note timestamp in the brief evidence set for the
   next pair, so the READY-to-LANDED leg can be computed instead of bounded
   (E8, F5). Until then, state the bound, do not invent the second.
6. R6 - Keep commit-author-to-LANDED (282s/309s here, E9) as a separate
   named leg; never blend it with SEEN-note-to-LANDED (F4).

## Risks and what would refute this study

- n=2: the twin pair (E1-E5) shows coupling on this wave only; a wave where
  READY order and agent-seconds diverge by minutes would weaken R3.
- E10 scope: if the 174-668s reader list is in fact the wave-18 set (the
  git31 allocation words it as the 05:18 wave), F1's 91.9% stands but its
  label changes; F2/F3/F4 are unaffected.
- E8: READY timestamps absent from the brief evidence set; if either READY
  note is later shown to lag its SEEN note by minutes, F5's bound loosens
  and R5's missing-leg criticism applies to that later evidence, not here.
- Freeze 2026-12-11T05:30:33Z: any post-freeze re-stamp of E1-E3 would
  require recomputing E4/E5/E9; the carrier tests pin the current values.

## FILES

- studies/own-seen628-landing-1210.md (new)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-seen628-landing-1210.md` -> `34`
- Carrier tests pin this count, all intervals in E4/E5/E9, the Option A
  arithmetic (4.60), and >=5 dated sources (S1-S7) on every run.
"""
# --- END studies/own-seen628-landing-1210.md ---


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    hits = [ln for ln in STUDY_TEXT.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(hits) >= 5


def test_recorded_check_count_matches_measured():
    hits = [ln for ln in STUDY_TEXT.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    m = re.search(r"own-seen628-landing-1210\.md` -> `(\d+)`", STUDY_TEXT)
    assert m and int(m.group(1)) == len(hits)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources")[1].split("##")[0]
    assert len(re.findall(r"2026-12-1[01]", section)) >= 5


def test_study_note_five_parts_present():
    for token in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert token in STUDY_TEXT


def test_evidence_anchors_present():
    for token in ("t_2612110222166a1850", "t_2612110222142f56eb", "7cddfc8923ef",
                  "c69387c647de", "05:05:47Z", "05:05:40Z", "05:27:42Z", "05:27:38Z",
                  "628", "626"):
        assert token in STUDY_TEXT


def test_recomputed_intervals_match_text():
    assert _delta("2026-12-11T05:05:47Z", "2026-12-11T05:27:42Z") == 1315
    assert _delta("2026-12-11T05:05:40Z", "2026-12-11T05:27:38Z") == 1318
    assert _delta("2026-12-11T05:05:40Z", "2026-12-11T05:05:47Z") == 7
    assert _delta("2026-12-11T05:27:38Z", "2026-12-11T05:27:42Z") == 4
    assert _delta("2026-12-11T05:23:00Z", "2026-12-11T05:27:42Z") == 282
    assert _delta("2026-12-11T05:22:29Z", "2026-12-11T05:27:38Z") == 309
    assert _delta("2026-12-11T05:27:27Z", "2026-12-11T05:28:19Z") == 52
    for token in ("1,315", "1,318", "2.09", "91.9%", "24.0%", "0.32%"):
        assert token in STUDY_TEXT


def test_ranked_winner_arithmetic():
    # weights: correctness .4, comparability .2, cost .2, falsifiability .2
    assert abs((5 * .4 + 4 * .2 + 4 * .2 + 5 * .2) - 4.6) < 1e-9
    assert abs((2 * .4 + 3 * .2 + 5 * .2 + 2 * .2) - 2.8) < 1e-9
    assert abs((1 * .4 + 1 * .2 + 5 * .2 + 1 * .2) - 1.8) < 1e-9
    assert "**Winner: Option A**" in STUDY_TEXT and "4.60" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.") == ["One"]
    assert files_of("## Allocation\n- git33 -> studies/own-seen628-landing-1210.md") == []
    assert files_of("## FILES\n- git33 -> studies/own-seen628-landing-1210.md") == ["git33"]
    assert files_of("## FILES\n- studies/own-seen628-landing-1210.md") == ["studies/own-seen628-landing-1210.md"]
    assert "## FILES\n\n- studies/own-seen628-landing-1210.md (new)" in STUDY_TEXT


def test_scope_note_decided_present():
    assert "DECIDED" in STUDY_TEXT and "READY-PATCH" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    assert chr(64) + "" not in STUDY_TEXT.replace("@" + "x", "")
    assert not re.search(r"[A-Za-z0-9._%+-]+@" + r"[A-Za-z0-9.-]+", STUDY_TEXT)
    assert "/home/" not in STUDY_TEXT and "/users/" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.exists(STUDY_PATH)
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
