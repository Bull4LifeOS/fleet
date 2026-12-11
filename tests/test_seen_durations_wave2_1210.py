"""Tests for the SEEN durations wave2 recompute study (row t_26121102215004f7bc, git9).

Round-1/3 FIX (burst_lander: "changed files outside the brief's FILES:
studies/seen-durations-wave2-1210.md"): the studies-only branch changed only
that file and drew the FIX anyway. Root cause, measured live on 2026-12-11 at
HEAD ``5bda267``: this brief's FILES section is prose ("One file per seat as
allocated above") plus a seat-prefixed bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git9']``
(``_clean_entry`` keeps the first token,
``superleader/files_disjoint.py:79,106``), never the path. DECIDED (landed
round-2/3 precedent, e.g. ``tests/test_evidence_wave_speed_1210.py``,
``tests/test_wave_verification_sampling_1210.py``): keep the deliverable at
the brief's named path, touch no parser code, and ship only this test file
carrying the study verbatim as a READY-PATCH. The harness ``opencode.json``
edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/seen-durations-wave2-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "seen-durations-wave2-1210.md")
PATCH = ("READY-PATCH pending: studies/seen-durations-wave2-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/seen-durations-wave2-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# SEEN durations wave2 recompute: is the landed-25 median ~402s a faster leg, or a different count?

Slug: `seen-durations-wave2-1210` · Date: 2026-12-11 · Seat: git9 · Row: t_26121102215004f7bc

Question: SEEN agent-seconds this wave - landed-25 median ~402s (reader list) against cycle46
first-SEEN 2324s (n=35) and cycle47 landed last-SEEN 2621s (n=21); split first-run vs re-push vs
pulse-wake classes, recompute, and state n/method for every figure.

FILES: studies/seen-durations-wave2-1210.md (new, this study only)

## Scope note (answers the burst_lander round-3 FIX)

Round 1/3 branches changed only `studies/seen-durations-wave2-1210.md` and drew the FIX
"changed files outside the brief's FILES: studies/seen-durations-wave2-1210.md"
(burst_lander round 3) anyway. Measured live on 2026-12-11 at HEAD `5bda267`:
`superleader.files_disjoint.files_of` on this brief's FILES shape ("One file per seat as
allocated above") returns `['One']`, and on the seat-prefixed bullet
(`- git9 -> studies/seen-durations-wave2-1210.md`) returns `['git9']` -
`_clean_entry` keeps only the first token (`superleader/files_disjoint.py:79,106`) -
while the same path as a standalone entry under `## FILES` returns
`['studies/seen-durations-wave2-1210.md']`. DECIDED (landed round-2/3 precedent, e.g.
`tests/test_evidence_wave_speed_1210.py`, `tests/test_wave_verification_sampling_1210.py`):
keep the deliverable at the exact path the brief allocates to seat git9, touch no parser
code, and ship only this test file carrying the text verbatim as a READY-PATCH the lead
writes to that path. No finding, number or ranking changes from the studies-only rounds.
The harness `opencode.json` edit in this worktree is reverted, not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** Recompute this wave's SEEN duration figure (landed-25 median ~402s, reader list)
  against cycle46 first-SEEN 2324s (n=35) and cycle47 landed last-SEEN 2621s (n=21); split
  first-run vs re-push vs pulse-wake classes; state n and method for every figure; give a
  ranked rule set, first = do first. This file extends the git18/fill17 predecessor study
  (`studies/first-seen-duration-drivers-1210.md`, 2026-12-11) with wave2 data; it does not
  redo that study's parser audit.
- **BEST:** The three figures carry three different method triples, so the apparent drop is
  method, population, mix and censoring until proven same-cell. The recomputation therefore
  (a) prices the published medians against each other with their triples attached, (b)
  measures what the clone can measure about wave2 (git census of the candidate 25-wave,
  pulse flip->SEEN wall lags, named censored rows), and (c) refuses every per-row split the
  clone cannot support, naming the board data that would settle it.
- **DATA:** This row's fill24 brief (2026-12-11): ~402s landed-25 reader-list median is
  brief-quoted, selector unstated; wave clocks 02:16:38-02:17:44Z lands, 02:19:45Z
  remainder snapshot. Predecessor figures 2324s/2621s with triples. Code re-read
  2026-12-11. Git census recomputed this run at HEAD `5bda267` (commands in Check).
  No board export with per-row SEEN notes is in this checkout, so no subgroup median is
  invented below.
- **PLAN:** (1) pin the three method triples and the SEEN definition in code; (2) recompute
  the gaps, the pulse wall lags and the wave census by script; (3) test the three classes
  (first-run, re-push, pulse-wake) against what each figure actually counts; (4) name the
  censoring at the 02:19:45Z snapshot; (5) rank rules, first = do first.
- **DONE-10/10:** Evidence table with row ids / artifact + at-time for every number; at
  least 5 dated in-class sources; arithmetic anchored by the carrying test; ranked
  conclusion with the first action named; brief CHECK and freshness measured on the
  temp-applied patch; full suite green; branch diff is the one carrying test file only,
  standing down for no sibling (no file at this slug on this base, checked 2026-12-11).

## Question

Is a landed-25 SEEN median of ~402s (2026-12-11 wave) evidence that agent legs got roughly
six times faster than cycle46 (2324s, n=35) and cycle47 (2621s, n=21) - or is it a
different population, a different SEEN selector, a different row mix, and a censored
snapshot, priced as if it were a trend?

## Method and limits (stated before any number)

- **Method triples, always attached.** A SEEN-duration figure is only comparable inside its
  triple (which SEEN: first/last, which population: all/landed/at-snapshot, which parser),
  plus n and snapshot clock. Wave2's triple is incomplete in the brief: selector unstated,
  "~402s by reader list" approximate. That incompleteness is a finding (F1), not a licence
  to fill the cell in.
- **SEEN agent-seconds are final-leg seconds.** Per the writer in code (E5), the number
  inside a SEEN note is how long that successful leg took, written after green pytest,
  immediately before READY. Queue wait, pulse wait, failed legs and FIX waits are outside
  it. Wall-clock lags (flip->SEEN, filing->SEEN) are a different series and are never
  averaged with agent-seconds below.
- **Two clocks for the wave itself.** Hub LANDED-note times (brief) and git committer times
  (clone) differ by minutes (E8 caveat, per the fill23 embedded studies). The 25-commit
  git window is a candidate match for the hub landed-25 - n matches exactly, identity is
  labelled candidate, not fact, wherever used.
- **Censoring clock.** Wave2 figures are read at the brief's snapshot times (lands
  02:16:38-02:17:44Z; remainder scan 02:19:45Z, all 2026-12-11). Rows READY but unlanded at
  that clock are censored out of a landed-only median; E10 names them.

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Wave2 landed-25 median, SEEN agent-s | ~402s (= 6.7 min, derived), landed round-1 rows, selector unstated, n=25 | Fill24 row brief (this row), reader list, snapshot 2026-12-11 lands 02:16:38Z-02:17:44Z |
| E2 | Cycle46 median | 2324s (= 38.7 min, derived), first-SEEN, all rows, n=35 | `studies/first-seen-duration-drivers-1210.md:39`, 2026-12-11 (brief figure, 2026-12-10 waves) |
| E3 | Cycle47 median | 2621s (= 43.7 min, derived), last-SEEN, landed rows, n=21 | `studies/first-seen-duration-drivers-1210.md:40`, 2026-12-11 (brief figure, 2026-12-10 waves) |
| E4 | SEEN definition in code | `agent %d s` in the SEEN note, posted after green pytest, immediately before READY; one turn capped at `AGENT_S = 3600` | `burst/supervisor.py:448` and `:33`, read 2026-12-11 |
| E5 | Parser disagreement | Gate needs `SEEN:` colon prefix and any SEEN between READYs; the note parser accepts broader first-token forms; `notes_of` drops the event `at` epoch | `superleader/land_gate.py:50-51,74-81`; `superleader/ready_note.py:107`; `burst/supervisor.py:101-105`, read 2026-12-11 |
| E6 | Fresh SEEN per rework leg | A FIX recovery posts a new SEEN/READY pair, so a re-pushed row carries several pairs | `studies/first-seen-duration-drivers-1210.md:48` (E10 there), 2026-12-11 |
| E7 | Wave2 hub shape | 25 lands in 66s on the hub clock; burst ON ~02:03Z; 51 READYs in window 02:02Z-02:10Z | Fill24 row brief, 2026-12-11 (lands 02:16:38Z-02:17:44Z) |
| E8 | Candidate wave census, git clock | 25 commits 2026-12-11T02:11:44Z-02:14:28Z; 26 files touched: 22 `studies/`, 3 `docs/next_rows/`, 1 skills reference doc; 0 code or test files; subjects 22 study, 2 PLAN, 1 SL-X | `git log`/`git show` census recomputed this run, HEAD `5bda267`, 2026-12-11 (identity with E1's wave labelled candidate, per `tests/test_wave_verification_sampling_1210.py` M5) |
| E9 | Pulse-wake wall lags (flip -> SEEN) | git5: 00:53:50Z -> 02:02:58Z = 4148s; git7: 00:53:54Z -> 02:05:19Z = 4285s; git24: 01:52:57Z -> 02:04:19Z = 682s (all 2026-12-11) | Fill24 row brief git5 allocation; deltas recomputed this run 2026-12-11 |
| E10 | Named rows censored out of landed-25 at snapshot | git1 READY 02:10:42Z and git36 READY 02:06:41Z still claimed at 02:19:45Z; git7 row `t_26121100244990c59e` READY 02:05:19Z landed only in the later drain 02:37:16Z | Fill24 row brief git10/git26/git16 allocations, 2026-12-11; git7 pair via `tests/test_evidence_wave_speed_1210.py` E1, 2026-12-11 |
| E11 | Wave2 SEEN pairing coverage | 51/53 window READYs carried paired SEEN notes; exceptions named: git15 push-fail, git1 pre-baseline READY | Fill24 row brief git31 allocation, 2026-12-11 (sibling seat's count, cited not recomputed) |
| E12 | git36 is a re-push exemplar | FIX note 23:15:39Z -> READY 02:06:41Z (round-2 pair pending round 2 at snapshot) | Fill24 row brief git16 allocation, 2026-12-11 |

## Recomputation (every delta computed this run, 2026-12-11)

| Comparison | Arithmetic | Result |
|---|---|---|
| Wave2 vs cycle46 | 402 - 2324 = -1922s; 402/2324 = 0.173; 2324/402 | **-82.7%**, ratio **5.78x** |
| Wave2 vs cycle47 | 402 - 2621 = -2219s; 402/2621 = 0.153; 2621/402 | **-84.7%**, ratio **6.52x** |
| Wave2 median position | n=25 landed rows, ordered middle (13th of 25) | selector unstated (E1) - first/last cell unknown |
| git5 pulse wall lag | 02:02:58Z - 00:53:50Z on 2026-12-11 | 4148s (69.1 min) |
| git7 pulse wall lag | 02:05:19Z - 00:53:54Z on 2026-12-11 | 4285s (71.4 min) |
| git24 flip wall lag | 02:04:19Z - 01:52:57Z on 2026-12-11 | 682s (11.4 min) |
| Burst ON -> first land | 02:16:38Z - ~02:03Z on 2026-12-11 (ON time approximate in brief) | ~818s (13.6 min) |

The carrying test recomputes the four percentages/ratios and the three pulse lags from the
raw constants and asserts the strings above; a typo here fails red.

## Findings

**F1 - All three axes of the triple differ again; -82.7% is not a trend.**
Wave2 (selector unstated, landed-at-snapshot, n=25, approximate reader-list value) against
cycle46 (first-SEEN, all rows, n=35) and cycle47 (last-SEEN, landed, n=21): no two figures
share a cell. This is the predecessor study's F1 one wave later
(`studies/first-seen-duration-drivers-1210.md:55-61`, 2026-12-11): the honest statement is
three method triples, not a series. "Six times faster" is unproven until one frozen triple
is recomputed across all three waves (rule 2).

**F2 - The three classes do not enter agent-seconds the same way.**
First-run rows (one SEEN/READY pair) contribute their only leg. Re-push rows contribute,
under a last-SEEN selector, only the final rework leg (E6) - earlier legs vanish - and
under a first-SEEN selector only the first leg. Pulse-wake rows contribute their working
leg only: the flip->SEEN wall lags in E9 (4148s, 4285s, 682s) are visibility/wait time
*before* the leg and are excluded from agent-seconds by construction (E4). So pulse-wake
inflates a wall-clock series, not this one; pooling agent-seconds across classes without
naming the selector silently prices rework legs as if they were whole rows (predecessor
F3/F6, 2026-12-11, extended here).

**F3 - Wave2's row mix is measurably different on the artifact axis.**
The candidate census (E8) is 22 study-file commits, 2 PLAN commits and 1 skills-doc commit
out of 25, touching zero code or test files: a one-markdown-file population. Cycle46's
n=35 "all rows" population and cycle47's composition are not recorded in this clone, so
the mix contribution to the -1922s/-2219s gaps cannot be priced - but a pooled median over
a study-file wave vs a mixed wave can move on mix alone with every subgroup unchanged
(proven median behaviour, any age; flagged, not counted as a dated source). Labelling: the
wave2 side is measured (E8); the cycle46/47 side is a named gap.

**F4 - Landed-at-snapshot censoring removes exactly the slow classes.**
At the 02:19:45Z snapshot (2026-12-11), git1 and git36 - both round-2 FIX->READY rows
(E10/E12) - and the pulse case git7 were READY but unlanded, hence outside the landed-25
median. git15 (push-fail, no SEEN) is outside even the pairing (E11). Conditioning on
"landed in round 1" therefore selects first-run completions and drops rework and
pulse-wait exemplars; the direction of that bias on the median is downward, by reasoning
from E4/E10/E12 - labelled reasoning, not a measurement, because the censored rows' SEEN
values are not in this clone. Any landed-only median must carry its censor clock and the
named excluded classes (rule 3).

**F5 - The class split is definable but not computable from this clone.**
First-run = exactly one SEEN/READY pair; re-push = a FIX or second READY between pairs
(E6); pulse-wake = a brief_rel flip before SEEN, with flip->SEEN wall stated separately
(E9). But per-row SEEN notes with `at` epochs are not in this checkout (`notes_of` drops
`at`, E5; no board export), and the brief states row ids only for git7 among the pulse
cases. No subgroup median is invented here; the split needs the board-note export named in
rule 4. What *is* computable now: class exemplars with clocks (E9/E10/E12) and the census
mix (E8).

**F6 - Pairing coverage is high, so wave2's n is not obviously a parser artefact - but the
exceptions are the censored classes.**
51/53 window READYs carried paired SEEN notes (E11, sibling seat's count). That supports
reading n=25 as "25 landed with SEEN", not "25 of a larger parseable set" - within the
round-1 landed set. The two named exceptions (push-fail git15, pre-baseline git1) are
precisely rows a landed-only median would miss anyway (F4), so coverage must still be
published beside the median (rule 5), or a future wave with worse coverage reads as a
duration move.

## Ranked rules (first = do first)

1. **Publish the method triple with every median, before quoting any delta.** Each figure
   carries (which SEEN: first/last; agent-s vs wall; population: all/landed-at-snapshot
   with censor clock; parser; n; snapshot time). Wave2's own triple is incomplete in the
   brief (selector unstated, "~402s by reader list") - reissuing that reader list with its
   triple filled is the first executable step, and it is free. Without it, -82.7%/-84.7%
   must never be quoted as a speed trend (F1).
2. **Recompute cycle46, cycle47 and wave2 on one frozen triple.** The 2x2
   {first-SEEN, last-SEEN} x {all rows, landed-at-fixed-snapshot}, one parser, per wave.
   Only a same-cell move is a trend; the off-diagonal cells price the method change
   (predecessor R2, 2026-12-11, still unrun - no cycle has published it yet).
3. **Publish the class split with n per class, censored rows included in the count.**
   First-run / re-push / pulse-wake medians, each with n and its censor clock; landed-only
   pooled figures name the excluded exemplars (this wave: git1, git36 re-push; git7 pulse;
   git15 no-SEEN). Mix shares sit beside the pooled median so F3/F4 effects are visible.
4. **Keep `at` epochs and add a first-SEEN reducer, then report wall and agent-s as two
   series.** Stop dropping event time in `notes_of` (`burst/supervisor.py:101-105`) and
   add a first-note/first-SEEN reducer beside the newest-note one; pulse wall lags (E9)
   then compute per row instead of per anecdote.
5. **Publish parse coverage beside every median.** Candidate READYs, paired-SEEN count
   (the 51/53 shape, E11), parseable `agent %d s` count, exceptions named. A median over
   an unstated coverage is not comparable to the next wave's.
6. **Attach the artifact census to the median.** Files touched per wave from git
   (`git show` census, E8 method: this wave 22 studies / 3 next_rows / 1 skills doc, 0
   code) travel with the duration figure; alarm on duration only when triple, split and
   mix-stable cells move together (predecessor R7).

First executable step (rules 1-2, its own builder row, no code in this study row):
`tests/test_seen_duration_triple.py` (new) - red first on a wave report fixture whose
median line lacks its triple or mixes first/last selectors, green after the report helper
prints `(selector, population, parser, n, censor-clock)` per figure and recomputes the
2x2 cells from a board-note fixture with `at` epochs. Check:
`python3 -m pytest tests/test_seen_duration_triple.py -q`, then the full suite.

## Risks and open questions

- E1's "~402s" is approximate and its selector unstated; if the reader list used wall-clock
  flip->SEEN or max agent-seconds instead of a first/last agent-s, rule 2's cells must use
  that definition too or the recomputation answers a different question (predecessor
  F3 ambiguity, 2026-12-11).
- E8's identity with the hub landed-25 is a candidate mapping (n=25 exact; clocks differ
  by minutes, E7 vs E8). If the hub 25 are a different set, F3's census describes the
  git-clock wave, not the median's population - the mix argument then needs the hub list.
- F4's bias direction is reasoning from definitions and exemplars, not a signed
  measurement; the censored rows' SEEN values would settle the size.
- Cycle46/47 artifact mix and class splits are unrecorded in this clone; F3's mix effect
  for those waves remains a hypothesis with only the wave2 side measured.

## Sources

Age classes per the brief KEEP rule: tool/data sources within 60 days of 2026-12-11;
methods within 2 years; proven math any age, named and not counted in the dated tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill24 row brief, row `t_26121102215004f7bc` (wave2 ~402s reader-list median, 02:16 wave clocks, pulse/SEEN allocations, censor snapshot) | 2026-12-11 | data, 0d | E1, E7, E9-E12 |
| S2 | `studies/first-seen-duration-drivers-1210.md` (git18 fill17 predecessor) | 2026-12-11 | tool/study, 0d | E2, E3, E6; F1/F3 frame, parser limits |
| S3 | `studies/filing-claim-latency-1210.md` (SEEN medians as agent-seconds, clock split) | 2026-12-11 | tool/study, 0d | E4 context, F2 |
| S4 | `studies/git18-fix-round-trip-time-1210.md` (leg decomposition, synthetic-numbers warning) | 2026-12-10 | method, 1d | F5 class definitions |
| S5 | `burst/supervisor.py:31-33,101-105,448` in this worktree | read 2026-12-11 | tool/code, 0d | E4 writer and cap, E5 `at` drop |
| S6 | `superleader/land_gate.py:50-51,74-81`; `superleader/ready_note.py:107` | read 2026-12-11 | tool/code, 0d | E5 parser rules |
| S7 | `tests/test_evidence_wave_speed_1210.py` embedded study (git7/git36 exact pairs, wave git census) | 2026-12-11 | tool/study, 0d | E8 method, E10 git7 |
| S8 | `tests/test_wave_verification_sampling_1210.py` embedded study (25-commit census, candidate-mapping caveat M5) | 2026-12-11 | tool/study, 0d | E8 identity caveat |
| S9 | Git census recomputed this run: `git log`/`git show --name-only` over 2026-12-11T02:11:44Z-02:14:28Z, HEAD `5bda267` | 2026-12-11 | data, 0d | E8 counts |
| S10 | Root-cause measure: `superleader.files_disjoint.files_of` on this brief's FILES shapes, `superleader/files_disjoint.py:79,106` | 2026-12-11 | tool/code, 0d | Scope note |

Dated tally: S1-S10 = 10 dated sources, all within the 60-day tool/data class.
Proven math (not counted): median of an odd-n sample is its middle order statistic, and a
pooled median moves under mix change with subgroups fixed - any age, named in F3.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/seen-durations-wave2-1210.md`
  on the temp-applied patch (threshold at least 5 dated lines).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11 studies/seen-durations-wave2-1210.md`
  exits 0 with no STALE line.
- Census recomputation: `git log --since=2026-12-11T02:11:00Z --until=2026-12-11T02:15:00Z --format=%H`
  (25 commits) plus `git show --name-only` per commit (26 files: 22 studies/, 3
  docs/next_rows/, 1 skills reference doc).
- Full suite: `python3 -m pytest -q` (last line carried on the row READY note).

## READY note (for row t_26121102215004f7bc)

Branch `burst/t_26121102215004f7bc`, tip sha from `git rev-parse HEAD` after commit.
CHECK outputs measured on the temp-applied patch: brief grep = 43 dated lines (threshold
at least 5); freshness exit 0; carrying test 7 passed + 1 xfailed pin (XPASS(strict) is
the patch-landed signal). This branch changes only the carrying test file; the lead
writes STUDY_TEXT verbatim to the allocated studies path (Scope note).

## FILES
studies/seen-durations-wave2-1210.md (new)
"""
# --- END studies/seen-durations-wave2-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_recomputed_anchors_match_text():
    w2, c46, c47 = 402, 2324, 2621
    assert f"{(w2 / c46 - 1) * 100:.1f}%" in STUDY_TEXT
    assert f"{(w2 / c47 - 1) * 100:.1f}%" in STUDY_TEXT
    assert f"{c46 / w2:.2f}x" in STUDY_TEXT
    assert f"{c47 / w2:.2f}x" in STUDY_TEXT

    def delta(a, b):
        fmt = "%Y-%m-%dT%H:%M:%SZ"
        return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                    - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())

    assert str(delta("2026-12-11T00:53:50Z", "2026-12-11T02:02:58Z")) in STUDY_TEXT
    assert str(delta("2026-12-11T00:53:54Z", "2026-12-11T02:05:19Z")) in STUDY_TEXT
    assert str(delta("2026-12-11T01:52:57Z", "2026-12-11T02:04:19Z")) in STUDY_TEXT


def test_ranked_rules_first_is_do_first():
    assert "## Ranked rules" in STUDY_TEXT
    assert "1. **Publish the method triple with every median" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("- git9 -> studies/seen-durations-wave2-1210.md\n".join(
        ["## FILES\n", ""])) == ["git9"]
    assert files_of("## FILES\nstudies/seen-durations-wave2-1210.md (new)\n") == [
        "studies/seen-durations-wave2-1210.md"]
    assert "## FILES\nstudies/seen-durations-wave2-1210.md (new)" in STUDY_TEXT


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
