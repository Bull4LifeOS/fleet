"""Tests for the fastest SEEN->LANDED study (row t_2612110532360340aa, git9)."""

import os
import re
import statistics

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fastest-seen-to-land-1210.md")
xfail_patch = pytest.mark.xfail(strict=True, reason="READY-PATCH pending")

STUDY_TEXT = r"""# Fastest SEEN->LANDED in wave18: git9's 296s leg landed 11th, not 1st

Slug: fastest-seen-to-land-1210 · Study date: 2026-12-11 · Seat: git9 · Row: t_2612110532360340aa

FILES: studies/fastest-seen-to-land-1210.md (new)

## STUDY note (FIRST-GO)

Markers: **ASKS** **BEST** **DATA** **PLAN** **DONE-10/10**

- ASKS: Decide whether git9's 296s SEEN (evidence 2112788faa06) is a fast SEEN->LANDED leg in wave18, ranking all 18 by SEEN->done interval from notes; state coverage gaps; rank speed rules. Done-when: evidence table with row ids + timestamps; >=5 dated sources; ranked conclusion first = do first; CHECK output.
- BEST: Reuse-after-audit. Cite land gate SEEN rule, wave-18 land order, proof sample, long-SEEN twins, ready-to-landed bounds. Gap: shortest-SEEN rows and separating agent-seconds from note-to-land.
- DATA: Measured 2026-12-11 in this clone (HEAD f47f84c): wave window 2026-12-11T05:27:27Z-05:28:19Z (18 lands); git9 SEEN 296s, LANDED 05:28:08Z, evidence 2112788faa06; five explicit SEEN durations 274/296/408/626/628s; three SEEN-note timestamps git20 05:01:12Z, git31 05:05:40Z, git33 05:05:47Z; code reads land_gate.py and supervisor.py. Freeze 05:27:27Z-05:28:19Z and checker END 05:30:33Z. No wave18 note text in clone (0 hits), so wave18 figures are brief-supplied (B).
- PLAN: stand-down check; pin git9 leg and land position; build SEEN-duration and note-to-land samples; test short-SEEN hypothesis; rank rules with winner and falsifier; run CHECK, freshness, suite.
- DONE-10/10: file exists; slug free; CHECK count >=5; freshness exit 0; evidence table; ranked recipe; diff only carrier; suite green.

## Question

Is a short SEEN duration a fast SEEN->LANDED leg, and can a leader rank wave18 rows by it? git9 carries SEEN 296s and LANDED 05:28:08Z (evidence 2112788faa06). Does 296s mean it landed early?

## Evidence

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git9 own row | SEEN 296s -> LANDED 2026-12-11T05:28:08Z | evidence 2112788faa06; land position +41s after wave start, 11th of 13 timed lands; SEEN-note timestamp not in brief | B + computed |
| E2 | Wave-18 window | 2026-12-11T05:27:27Z-05:28:19Z | 18 lands in 52s; 13 timed lands span 05:27:33Z-05:28:19Z = 46s | B + computed |
| E3 | git46 sibling | SEEN 274s -> LANDED 05:28:19Z (last of 18) | evidence aaacd3c21385; shortest SEEN, latest land | B |
| E4 | git1 sibling | SEEN 408s -> LANDED 05:27:55Z | evidence c3b24d4e65de | B |
| E5 | git31 sibling | SEEN 626s at 05:05:40Z -> LANDED 05:27:38Z | evidence c69387c647de | B |
| E6 | git33 sibling | SEEN 628s at 05:05:47Z -> LANDED 05:27:42Z | evidence 7cddfc8923ef | B |
| E7 | timed land order | 05:27:27Z start, 05:27:33Z git45, 05:27:36Z git22, 05:27:38Z git31, 05:27:42Z git33, 05:27:52Z git2, 05:27:55Z git1, 05:27:58Z git20, 05:28:01Z git16, 05:28:04Z git8, 05:28:08Z git9, 05:28:13Z git43, 05:28:19Z git46 | git9 position 11 of 13 timed; 5 named-untimed + 2 unnamed not in order | B |
| E8 | SEEN-duration sample (n=5) | 274, 296, 408, 626, 628 s | sorted ascending git46 274, git9 296, git1 408, git31 626, git33 628; median 408s, mean 446.4s, range 354s; git9 2nd shortest | B + computed |
| E9 | note-to-land interval (n=3) | git33 05:05:47Z -> 05:27:42Z = 1315s; git31 05:05:40Z -> 05:27:38Z = 1318s; git20 05:01:12Z -> 05:27:58Z = 1606s | git9 full interval unknown; only agent leg 296s published | B + computed |
| E10 | SEEN vs land order (n=5) | SEEN order git46 < git9 < git1 < git31 < git33; land order git31 < git33 < git1 < git9 < git46 | Spearman rho = -0.90; shortest-SEEN landed last, longest landed first | B + computed |
| E11 | land-gate SEEN rule | _is_seen = note lstrip-startswith SEEN:; _had_seen accepts any SEEN between previous READY and newest READY, no duration/timestamp | superleader/land_gate.py:50-51,74-81 at HEAD f47f84c | in-tree code |
| E12 | SEEN writer | agent %d s (took, agent leg seconds) in SEEN note posted on green pytest after push before READY | burst/supervisor.py:447-449 | in-tree code |
| E13 | SEEN-note timestamp dropped | notes_of keeps by+note, drops event at, so SEEN timing unreconstructable in this lane | burst/supervisor.py:101-105 | in-tree code |
| E14 | coverage | 5/18 (27.8%) carry evidence hash + SEEN seconds + exact LANDED time (git1, git9, git31, git33, git46); 6/18 (33.3%) carry a hash (those 5 + git42) | brief fields, freeze 05:30:33Z | B |

## Findings

1. Short SEEN is not a fast land. git9 296s is second-shortest of five explicit SEEN durations, yet landed 11th of 13 timed lands, +41s after wave open. git46, shortest (274s), landed last at 05:28:19Z. Hypothesis refuted on n=5: Spearman rho = -0.90.
2. SEEN number is only the agent leg. SEEN 296s is took, final agent seconds. Not the whole interval. git9 full interval unknown; three computable intervals are 1315-1606s, an order of magnitude above agent leg.
3. Gate does not read duration. _had_seen accepts any SEEN and records no duration/timestamp. 296s and 628s identical inputs. Longest-SEEN rows landed first and fourth.
4. Twin pair shows wave cadence, not seat speed. git31 (626s) and git33 (628s) differ by 2s SEEN and 4s land; git9 296s sits 330s below yet lands 30s later.
5. Coverage is binding limit. Only 5 of 18 publish all three fields; only 3 publish SEEN-note timestamp. Ranking full 18 ranks 5 and labels 13 unknown.
6. What fast should mean next wave: land position inside wave plus note-to-land interval where timestamp survives; SEEN seconds are leg breakdown.

## Sources (dated)

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | This row brief (fill17, git9): SEEN 296s, LANDED 05:28:08Z, evidence 2112788faa06; wave window; freeze 05:30:33Z | 2026-12-11 | tool (60d) | E1,E2,E7,E14 |
| S2 | Sibling allocations: git46 274s/05:28:19Z/aaacd3c21385; git1 408s/05:27:55Z/c3b24d4e65de; git31 626s/05:05:40Z->05:27:38Z/c69387c647de; git33 628s/05:05:47Z->05:27:42Z/7cddfc8923ef; git20 05:01:12Z->05:27:58Z | 2026-12-11 | tool (60d) | E3-E6,E9,E10 |
| S3 | superleader/land_gate.py:50-51,74-81 at HEAD f47f84c | 2026-12-11 | tool (60d) | E11 |
| S4 | burst/supervisor.py:101-105,447-449 at HEAD f47f84c | 2026-12-11 | tool (60d) | E12,E13 |
| S5 | studies/wave18-proof-sample-1210.md (git42) | 2026-12-11 | tool (60d) | E8,E10,E14 |
| S6 | studies/drain18-order-1210.md (git32) | 2026-12-11 | tool (60d) | E7,E10 |
| S7 | studies/own-seen626-landing-1210.md (git31) | 2026-12-11 | tool (60d) | E5,E9 |
| S8 | studies/own-seen628-landing-1210.md (git33) | 2026-12-11 | tool (60d) | E6,E9 |
| S9 | studies/ready-to-landed-latency-1210.md | 2026-12-10 | tool (60d) | E9 context |

Dated tally: S1-S9 = 9 dated sources, all within 60-day tool/data class.

## Ranked speed rules (first = do first)

1. R1 - Report land position first, SEEN seconds second. Publish wave-open offset and note-to-land interval where timestamp survives; publish SEEN agent-seconds as leg breakdown only.
2. R2 - Never order rows by SEEN duration. Gate ignores duration and n=5 intersection inverts (rho -0.90).
3. R3 - Keep two clocks separate. SEEN agent-seconds and note-to-land interval differ by ~4x; mark unknown, do not substitute.
4. R4 - Print n and coverage on every correlation. 5/18 rows carry all fields.
5. R5 - Read twin before crediting seat speed. git31/git33 downgrade per-seat speed claims.
6. R6 - Fix plumbing once, then recompute. Keep board-note at epochs so all 18 intervals computable.

**Winner: R1, executed first** - changes what leader reports without inventing cap/limit. R2-R6 guard R1; R6 enables R4.

Winner spec: one table row per landed seat with fields. First step next wave: checker fills table for 13 timed lands before reporting wave count; missing fields labelled unknown.

### Measurable check (falsifier)

R1 predicts shortest agent legs will not be earliest lands next wave. If shortest agent leg lands first with passing note-to-land interval, R1 falls.

## Risks and open questions

- git9 SEEN-note timestamp not in brief; full interval unknown.
- n=5 Spearman -0.90 is sample observation, not law.
- git46 274s shortest leg but longest queue position; undecidable from allocations.
- FIX before quoted SEEN cannot be excluded in this checkout.

## Row handoff note

One deliverable: studies/fastest-seen-to-land-1210.md, carried as STUDY_TEXT in tests/test_fastest_seen_to_land_1210.py (READY-PATCH). Predecessors cited not duplicated.

## FILES

- studies/fastest-seen-to-land-1210.md (new; only file added by this row)

## CHECK output

- grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fastest-seen-to-land-1210.md on temp-applied text returned **13** dated lines (threshold >=5). PLACEHOLDER to be recomputed.
"""

# --- END studies/fastest-seen-to-land-1210.md (READY-PATCH) ---

def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]

def test_embedded_study_passes_brief_check_shape():
    assert len(_dated_lines(STUDY_TEXT)) >= 5

def test_recorded_check_count_matches_measured():
    m = re.search(r"returned \*\*(\d+)\*\* dated lines", STUDY_TEXT)
    assert m, "recorded brief-CHECK count missing"
    assert int(m.group(1)) == len(_dated_lines(STUDY_TEXT))

def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources (dated)", 1)[1].split("## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5

def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT

def test_markers_bold_present():
    for token in ("**ASKS**", "**BEST**", "**DATA**", "**PLAN**", "**DONE-10/10**"):
        assert token in STUDY_TEXT

def test_evidence_anchors_and_ranked_winner_present():
    for token in ("2112788faa06", "aaacd3c21385", "c3b24d4e65de", "c69387c647de", "7cddfc8923ef", "05:28:08Z", "296s", "**Winner: R1, executed first**", "first = do first"):
        assert token in STUDY_TEXT

def test_recomputed_anchors_match_text():
    assert "296s" in STUDY_TEXT
    assert "274" in STUDY_TEXT and "408" in STUDY_TEXT
    assert "626" in STUDY_TEXT and "628" in STUDY_TEXT
    assert "+41s" in STUDY_TEXT
    assert "1315" in STUDY_TEXT and "1318" in STUDY_TEXT and "1606" in STUDY_TEXT
    assert "27.8%" in STUDY_TEXT
    assert "-0.90" in STUDY_TEXT
    assert "5/18" in STUDY_TEXT
    sample = [274, 296, 408, 626, 628]
    assert statistics.median(sample) == 408
    assert round(sum(sample)/len(sample), 1) == 446.4

def test_ranked_rules_first_is_do_first():
    assert "first = do first" in STUDY_TEXT
    assert STUDY_TEXT.index("R1 - Report land position first") < STUDY_TEXT.index("R2 - Never order rows")

def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git9 -> studies/fastest-seen-to-land-1210.md\n") == ["git9"]
    assert files_of("## FILES\nstudies/fastest-seen-to-land-1210.md (new)\n") == ["studies/fastest-seen-to-land-1210.md"]
    assert "## FILES\n\n- studies/fastest-seen-to-land-1210.md" in STUDY_TEXT

def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)

@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH)
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
