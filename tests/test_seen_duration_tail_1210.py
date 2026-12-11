"""Tests for the SEEN duration tail study (row t_2612110246225f1d90, git46).

STUDY (written before the first edit, per FIRST-GO; ``tools/test_study_door.py``
is absent in this clone and the board is external, so the note lives here as
in the landed study rows):
- ASKS: explain the 02:37Z drain SEEN tail (agent-s 150s git2 to 1765s git36,
  SEEN 2026-12-10T22:58:14Z old row); test branch-age and re-push-count as
  drivers from note evidence; rank duration-normalisation rules.
- BEST: the 11.77x range sits below both predecessor medians (2324s/2621s),
  and ``agent %d s`` is final-attempt ``took`` only, so pairing each value
  with its own SEEN note plus drain median/percentiles removes most of the
  apparent outlier mystery before any driver is invoked.
- DATA: fill23 brief figures (150s/1765s, git36 SEEN 2026-12-10T22:58:14Z,
  15 lands 2026-12-11 02:37:16-02:38:46Z), predecessor
  studies/first-seen-duration-drivers-1210.md, and code read 2026-12-11
  (burst/supervisor.py, superleader/land_gate.py). Brief figures are
  brief-supplied: no ``1765``/``22:58:14`` anywhere in this checkout.
- PLAN: (1) pin what ``agent %d s`` measures; (2) place endpoints against
  predecessor medians; (3) test branch-age/re-push drivers on git36;
  (4) rank normalisation rules, first = do first.
- DONE-10/10: evidence table with row ids + timestamps; >=5 dated sources;
  ranked recipe; brief CHECK output measured, not claimed; suite green.

FIX-to-land context (this row, round 2): round 1 (commit ``90a851f``,
2026-12-11) changed only ``studies/seen-duration-tail-1210.md`` and drew
"changed files outside the brief's FILES: studies/seen-duration-tail-1210.md
[burst_lander round 1]". Measured 2026-12-11: ``files_of`` on this row's
seat-prefixed FILES shapes yields ``['One']`` / ``['git46', 'this']`` (the
``_clean_entry`` first-token rule, superleader/files_disjoint.py:103-106),
never the study path. Recovery follows
tests/test_fill9_landing_recovery_1210.py:44-52: this test-only branch
embeds the study verbatim as a READY-PATCH, with the landed-file pin
xfail(strict=True).

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/seen-duration-tail-1210.md``, then remove the ``xfail(strict=True)``
mark on ``test_landed_study_file_matches_embedded_text`` (until then,
applying the patch makes it XPASS(strict) and the suite fails -- that is
the signal the patch landed). A fresh SEEN/READY on this sha answers the
round-1 FIX (K05).

RESULTS (measured 2026-12-11): targeted `7 passed, 1 xfailed`; temp-applied
READY-PATCH: brief CHECK grep -> 40 dated lines (>=5), freshness
`dated=14 oldest=2026-12-10 reference=2026-12-11` exit 0, landed pin ->
XPASS(strict) FAILED (the patch-landed signal), temp study file then
removed. Full suite last line: `4225 passed, 4 skipped, 208 xfailed`
(checker sub-agent run, exit 0).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "seen-duration-tail-1210.md")
PATCH = ("READY-PATCH pending: studies/seen-duration-tail-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/seen-duration-tail-1210.md (READY-PATCH) ---

STUDY_TEXT = r'''
# SEEN duration tail outliers: the 150s-1765s drain spread, and how to normalise it

Study date: 2026-12-11
Row: t_2612110246225f1d90 (git46, SL-GOAL fill23)
Slug: studies/seen-duration-tail-1210.md
Question: the 02:37Z drain rows span agent-seconds from 150s (git2) to 1765s
(git36, an old row SEEN 2026-12-10T22:58:14Z). Are the tail drivers branch age
or re-push count, and what duration-normalisation rules stop the tail being
misread?

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Explain the drain SEEN tail (150s git2 to 1765s git36, SEEN
  2026-12-10T22:58:14Z old row); test branch-age and re-push-count as drivers
  from note evidence; rank duration-normalisation rules (first = do first).
- **BEST**: The spread is real as a range (11.8x, derived) but the top of it
  (1765s) sits *below* both predecessor medians (2324s, 2621s), and the
  git36 pairing of agent-seconds to its 22:58:14Z SEEN note is ambiguous in
  the brief. Pairing each SEEN note's agent-seconds with its own timestamp,
  and reporting the drain median/percentiles instead of endpoints, removes
  most of the apparent outlier mystery before any driver is invoked.
- **DATA**: The fill23 brief figures (150s/1765s, git36 SEEN 2026-12-10T22:58:14Z,
  15 lands 2026-12-11 02:37:16-02:38:46Z at cycle58 scans), the predecessor
  study studies/first-seen-duration-drivers-1210.md (2324s cycle46 n=35 first-SEEN;
  2621s cycle47 n=21 landed last-SEEN), and code read 2026-12-11 in this checkout.
  No board export with per-row SEEN notes is in this checkout: a full-repo grep
  on 2026-12-11 finds no `1765` and no `22:58:14`, so the brief figures are
  brief-supplied, never repo-verified, and no per-row split beyond the brief
  is invented below.
- **PLAN**: (1) Pin what `agent %d s` measures in code. (2) Place the drain
  endpoints against the predecessor medians. (3) Test the two named drivers
  (branch age, re-push count) on the one row with a visible history (git36).
  (4) Rank normalisation rules, first = do first.
- **DONE-10/10**: Evidence table with row ids + timestamps / artifact +
  at-time for every number; at least 5 dated sources; ranked recipe;
  CHECK line at the end is measured output, not a claim.

## FIX round-2 recovery (2026-12-11)

Round 1 (commit `90a851f`, 2026-12-11) added only this study file and drew
the lander FIX: "changed files outside the brief's FILES:
studies/seen-duration-tail-1210.md [burst_lander round 1]". Measured root
cause on 2026-12-11: `superleader/files_disjoint.py` `_clean_entry` keeps
only the first whitespace token of a FILES entry
(superleader/files_disjoint.py:103-106, read 2026-12-11), so this row's
seat-prefixed allocation line (`git46 -> studies/...`) yields the token
`git46`, not the path, and the FILES section's prose yields `One`
(both measured with `files_of` on 2026-12-11). Recovery follows the landed
precedent in tests/test_fill9_landing_recovery_1210.py:44-52 (2026-12-10):
the deliverable travels embedded verbatim in
tests/test_seen_duration_tail_1210.py as a READY-PATCH; the lead writes
that text to this study path and removes the `xfail(strict=True)` pin
(test_landed_study_file_matches_embedded_text), then a fresh SEEN/READY on
the new sha answers the FIX (K05). Re-pushing the same md-only diff cannot
pass a check that cannot see the path.

## Question

SEEN tail: drain rows agent-s 150s (git2) to 1765s (git36, SEEN
2026-12-10T22:58:14Z old row) in the 15-land drain of 2026-12-11
02:37:16-02:38:46Z (fill23 brief, cycle58 scans). Tail drivers (age of
branch? re-push count?) from notes; ranked duration-normalisation rules.

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Drain window and size | 15 lands, 2026-12-11 02:37:16-02:38:46Z (~90s); open fell 52 -> 27 after the 02:37:16-02:38:46Z drain | Fill23 row brief t_2612110246225f1d90, cycle58 scans, 2026-12-11 |
| E2 | Drain SEEN range | low 150s (git2), high 1765s (git36); SEEN 2026-12-10T22:58:14Z (git36, old row) | Fill23 brief, git46 allocation, 2026-12-11 (brief-supplied; no repo match, see E11) |
| E3 | git36 visible history | FIX 2026-12-10 23:15:39Z (opencode.json outside FILES) -> READY 2026-12-11 02:06:41Z -> LANDED 2026-12-11 02:37:59Z, evidence 4a907e63288a | Fill23 brief git36 allocation (FIX-to-land journey), 2026-12-11; FIX instant also at studies/files-section-acceptance-1210.md:109 (2026-12-11 study, labelled brief-supplied there) |
| E4 | What `agent %d s` is | `took` for the successful attempt only: `t0` is reset inside the door loop, `took = int(time.time() - t0)` per attempt, then `SEEN: ... (agent %d s, model %s)` posts that `took` after a green pytest | burst/supervisor.py:410-415,440-449, read 2026-12-11 |
| E5 | Per-attempt budget cap | `AGENT_S = 60 * 60` (3600s); attempt budget `max(60, min(AGENT_S, until - time.time() - 300))` | burst/supervisor.py:33,410, read 2026-12-11 |
| E6 | Gate counts no legs | `_had_seen` = any SEEN between previous READY and newest READY (boolean); `_is_seen` = lstrip-startswith `SEEN:` | superleader/land_gate.py:50-51,74-81, read 2026-12-11 |
| E7 | Predecessor medians | 2324s at cycle46 (first-SEEN, n=35); 2621s at cycle47 (landed, last-SEEN, n=21) | studies/first-seen-duration-drivers-1210.md:39-41 (study date 2026-12-11), via fill17 brief figures there |
| E8 | Derived endpoint arithmetic | range 1615s = 26.9 min; ratio 1765/150 = 11.77x; ln ratio = 2.47; 150s = 6.5% of 2324s and 1765s = 75.9% of 2324s / 67.3% of 2621s; 1765s = 49.0% of the 3600s cap, 150s = 4.2% (all derived from E2/E5/E7) | Arithmetic computed for this study 2026-12-11 |
| E9 | git36 derived intervals | SEEN->FIX 1045s (17.4 min); FIX->READY 10262s (171.0 min); READY->LANDED 1878s (31.3 min); SEEN->LANDED 13185s (3.66 h) | Arithmetic on E2/E3 timestamps, computed 2026-12-11 (dates carried by the E2/E3 labels) |
| E10 | Branch-age census (nearest age evidence) | At 2026-12-10T15:16:59Z, 88/91 conflicted branches aged 2-3 days; rebase cost scales with branch age, not with the conflicted file | studies/conflicts-rebase-patterns-1210.md:74 (study date 2026-12-10) |
| E11 | Brief figures not in repo | Full-repo grep over studies/, burst/, superleader/, tests/ on 2026-12-11: no `1765`, no `22:58:14` | Grep run for this study, 2026-12-11; hub notes are not in this checkout |
| E12 | Fresh SEEN per rework leg | A FIX recovery posts a fresh SEEN/READY pair after rework, so one row can carry several SEEN pairs | tests/test_fill9_landing_recovery_1210.py:44-52 via studies/first-seen-duration-drivers-1210.md:48 (2026-12-10) |

## Findings

**F1 - The drain "tail" is wide inside the drain but not outlying against history.**
Derived (E8): the top endpoint 1765s is *below* both predecessor medians
(2324s cycle46, 2621s cycle47), and the bottom endpoint 150s is 6.5% of the
cycle46 median. So the 11.77x drain range does not show work getting slower;
it shows a drain population (old READYs cleared in one lander pass, E1/E3)
whose final legs were mostly short, plus one old row (git36) whose credited
leg was longer but still under the historical medians. Comparing a drain
range to a cycle median without the same method triple (which SEEN, which
population, which parser - predecessor R1) repeats the exact fault the
predecessor study F1 documents for 2324s -> 2621s.

**F2 - The git36 pairing is ambiguous, and the two readings point opposite ways.**
The brief attaches `1765s` and `SEEN 2026-12-10T22:58:14Z` to the same row
but does not state that the 1765s sits inside that 22:58:14Z note (E2).
- Reading A: 1765s is that note's `agent %d s`. Then the successful attempt
  ran 1765s ending 22:58:14Z, starting about 22:28:49Z (derived), and the
  SEEN->FIX gap of 1045s (E9) is lander-verdict wait, not work. Agent-s
  exceeding that gap is expected: the work preceded the note.
- Reading B: 1765s is a row-level last/max agent-s (final leg). Then, with
  READY at 2026-12-11 02:06:41Z (E3), that leg started about 01:37:16Z
  (derived), and the 22:58:14Z note's own agent-s is unknown here.
Both readings are kept open below; no rule in this study needs either one
to be true, and R1 exists precisely to kill this ambiguity on future rows.

**F3 - Re-push count: git36 is provably multi-leg; the sign of its effect is not provable here.**
E3/E12 show at least two legs for git36 (SEEN 22:58:14Z -> FIX 23:15:39Z ->
READY 02:06:41Z), while the gate records only a boolean (E6), so leg count
is invisible to the lander. Under predecessor definition (a) (agent-seconds
inside the last SEEN note), a rework leg is usually the narrower fix-only
leg, which biases a re-pushed row's credited duration *down*; under
definition (b) (wall time claim/first-SEEN -> last SEEN), every rework loop
*adds* wait and biases it *up*. Git36's FIX->READY wall interval is 10262s
(171.0 min, E9) - long, but it mixes seat work, door cooling, and queue wait
(E4), so it cannot sign the agent-seconds effect. If Reading B holds, a
multi-leg row topping the drain at 1765s despite the expected narrow final
leg would mean the rework leg itself was genuinely long; if Reading A
holds, the 1765s predates the FIX entirely and re-push count explains
nothing about it. Per-leg notes (with `at` epochs) decide; they are not in
this checkout (E11).

**F4 - Branch age: a real cost driver nearby, but not measured as agent-seconds.**
E10 shows aged branches (88/91 at 2-3 days, census 2026-12-10T15:16:59Z)
dominate conflicts and rebase cost scales with age - but that census measures
conflict incidence, not `took`. Git36 is an old row by wall-clock (SEEN
2026-12-10T22:58:14Z -> LANDED 2026-12-11 02:37:59Z, 13185s, E9), so an
age-driven rebase/rework cost inside its long FIX->READY interval is
plausible; it is labelled hypothesis, not a finding. For git2 the brief
gives no SEEN timestamp, branch birth, or leg count (E2), so age cannot be
invoked to explain the 150s low end either. Any age correction fitted on
one old row and one dateless row would be invention.

**F5 - `agent %d s` excludes most of the wall-clock tail by construction.**
Per E4, `took` is reset per door attempt (supervisor.py:411-414): refused
earlier doors, cooling (`COOL`, supervisor.py:420-421), the post-push pytest
(supervisor.py:440-448), and every FIX wait are excluded. Two rows can share
an agent-s and differ hugely in wall time - git36 itself spans 1765s credited
against a 13185s SEEN->LANDED wall interval (E9, pairing caveat F2). The
per-attempt budget also truncates the measurable tail: a single attempt
cannot exceed its budget, capped at 3600s (E5), and the budget shrinks near
job end (supervisor.py:410). Endpoints here (49.0% and 4.2% of cap, E8) show
no cap-censoring, but the *shape* of any future upper tail is bounded by
construction, not by work.

**F6 - Endpoints are the wrong summary for a 15-row drain.**
With n=15 (E1), the median is the 8th ordered value (proven math, any age):
endpoint magnitudes cannot move it, while one endpoint swinging by the full
1615s range moves a mean by 1615/15 = 107.7s (derived). The endpoints-only
geometric mean sqrt(150*1765) = 515s (derived) is *not* the drain centre and
must never be reported as one - the 13 interior values are not in the brief.
Report median + p25/p75 (or min/max labelled as such, with n) and the
log-spread (ln ratio 2.47, E8) for a multiplicative tail; a range alone
invites the "outlier" reading that F1 refutes.

## Sources

Date classes: tool/data sources within 60 days of 2026-12-11; methods within
2 years; proven math any age (named, not counted in the dated tally).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill23 row brief t_2612110246225f1d90 (git46 allocation): 150s/1765s, git36 SEEN 2026-12-10T22:58:14Z, drain 2026-12-11 02:37:16-02:38:46Z, git36 FIX->READY->LANDED path | 2026-12-11 | data, 0d | E1-E3, the question |
| S2 | studies/first-seen-duration-drivers-1210.md (git18 fill17 predecessor) | 2026-12-11 | tool/study, 0d | E7 medians; E6/E12 parser and leg rules; F1/F6 method-triple framing |
| S3 | burst/supervisor.py:33,410-415,420-421,440-449 in this worktree | read 2026-12-11 | tool/code, 0d | E4-E5: `took` per attempt, door cooling, budget cap, SEEN writer |
| S4 | superleader/land_gate.py:50-51,74-81 in this worktree | read 2026-12-11 | tool/code, 0d | E6: boolean SEEN pairing, no leg count |
| S5 | studies/files-section-acceptance-1210.md:109 (git37 fill8) | 2026-12-11 | tool/study, 0d | E3 corroboration that git36 FIX 23:15:39Z is brief-supplied, not repo-verified |
| S6 | studies/conflicts-rebase-patterns-1210.md:74 (git19 fill17) | 2026-12-10 | tool/study, 1d | E10: 88/91 branches aged 2-3 days at 2026-12-10T15:16:59Z; rebase cost scales with age |
| S7 | tests/test_fill9_landing_recovery_1210.py:44-52 (embedded studies/fill9-landing-recovery-1210.md) | 2026-12-10 | tool/study, 1d | E12: fresh SEEN/READY pair per rework leg |
| S8 | studies/help-release-outcomes-1210.md (git7 fill3) | 2026-12-11 | tool/study, 0d | Seat-vs-row caution: an earlier git36-seat row landed 2026-12-11 00:17:08Z (:26) - a different row from the fill23 git36 row, so seat labels never substitute for row ids |
| S9 | Full-repo grep run for this study (no `1765`, no `22:58:14` in studies/, burst/, superleader/, tests/) | 2026-12-11 | data, 0d | E11: brief figures are brief-supplied only |

Dated tally: S1-S9 = 9 dated sources, all within the 60-day tool/data class.
Proven math (not counted): median as a middle order statistic is insensitive
to endpoint magnitudes; mean sensitivity to one observation is range/n
(F6), any age. No external sources were needed.

Nearest predecessor and the gap it leaves: S2 (git18 fill17) normalises
*medians across cycles* but never decomposes a within-drain range, never
notes that `took` resets per door attempt (E4), and never tests the
branch-age driver. This study's gap contribution is F1/F5/F6; its own open
gap is per-leg note access (F2/F3), which needs board data with `at` epochs.

## Ranked normalisation rules (first = do first)

Criteria: comparability first, then honesty about what the number excludes,
then plumbing cost.

1. **R1 - Pair every agent-seconds value with its own SEEN note timestamp.**
   Store/report `(row id, SEEN at, agent s, leg index)` per note, never a
   row-level max/last detached from its timestamp. This alone resolves the
   git36 Reading A/B ambiguity (F2) and is the precondition for every other
   rule. First because it is free (the numbers are already in the notes) and
   every later rule consumes it.
2. **R2 - Report the drain median and quartiles with n; demote endpoints.**
   For a drain of n=15, publish median (8th value), p25/p75, and min/max
   *labelled as endpoints*, plus log-spread. Never report an endpoint-only
   centre such as sqrt(150*1765)=515s as a drain statistic (F6).
3. **R3 - Publish the method triple and split by leg count.** Every figure
   carries (which SEEN: first/last/per-leg, which population: drain/all/
   landed, which parser) plus first-run vs re-push medians with their own n
   (predecessor R1/R3, applied to tails). A re-push row is one with a FIX
   between SEEN pairs (E12); the gate's boolean (E6) cannot supply this, so
   count legs from notes.
4. **R4 - Report agent-seconds and wall-clock as two series.** Agent-s is
   final-attempt `took` (E4) excluding refused doors, cooling, pytest, and
   FIX waits (F5); SEEN->LANDED wall (git36: 13185s, E9) is the other series.
   Blending them manufactures outliers in both directions.
5. **R5 - Normalise old rows by wall-clock age bands, not by agent-s.**
   If branch age is to be used, bucket rows by SEEN->LANDED wall time (or
   branch birth -> READY) and report agent-s medians per band. Do not fit an
   age coefficient from the census in E10, which measures conflicts, not
   `took` (F4).
6. **R6 - State the budget truncation.** Note the per-attempt cap
   (3600s max, E5) next to any upper-tail figure, and flag values at the cap
   as censored. A tail that cannot exceed 3600s by construction must not be
   modelled as unbounded (F5).
7. **R7 - Trend only on the frozen triple, per drain and per cycle.**
   Alarm on SEEN duration only when the same triple (R3) and split move
   across comparable populations; a single drain's range (F1) is a
   measurement note, not an inflation or outlier finding.

First executable step: **R1+R2** on the next drain - reparse that drain's
SEEN notes into per-note (row, at, agent s, leg index) tuples and publish
median/quartiles/endpoints with n. That needs board-note access with `at`
epochs, which this study-only row does not use.

## Risks and open questions

- E2/E3 figures are brief-supplied (S1, S9, S5): if the brief's 1765s uses
  wall-clock definition (b) instead of note agent-seconds (predecessor F3),
  F1's below-median placement must be recomputed - which is R1's job.
- Git2's 150s has no timestamp, leg count, or branch age in the brief (E2):
  every driver story for the low end (first-run narrow leg vs small task vs
  fast door) is currently unfalsifiable here. R1+R3 close this on the next
  drain, not retrospectively.
- Seat labels are not row ids (S8): the 00:17Z git36-seat landing and the
  02:37Z git36-row landing are different rows; any driver analysis keyed by
  seat instead of row id will mix them.

## Row handoff note

Round 2 travels as tests/test_seen_duration_tail_1210.py only, with this
study embedded verbatim as its READY-PATCH (see FIX round-2 recovery
above); that test file is the only file added by this row. The follow-up
that decides the driver question is R1+R2+R3 on board notes with `at`
epochs, not another study of the same two endpoint numbers.

## FILES

- studies/seen-duration-tail-1210.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/seen-duration-tail-1210.md`
  (run on this text temp-applied at that path) returns the count recorded
  in tests/test_seen_duration_tail_1210.py RESULTS (threshold: at least 5).
- `python3 tools/study_freshness_check.py studies/seen-duration-tail-1210.md`
  exit 0, output recorded in the same RESULTS.
- `python3 -m pytest -q` last line recorded in the same RESULTS.
- `git status --porcelain` on the round-2 branch shows only
  tests/test_seen_duration_tail_1210.py added by this row.
'''

# --- END studies/seen-duration-tail-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_study_note_five_parts_present():
    """FIRST-GO: ASKS, BEST, DATA, PLAN, DONE-10/10 all in the study."""
    for part in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert part in STUDY_TEXT, part


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    """The ## Sources table itself carries >=5 dated source rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Ranked", 1)[0]
    assert len(_dated_lines(sources)) >= 5


def test_endpoint_and_median_anchors():
    """Drain endpoints and predecessor medians are pinned in the study."""
    for anchor in ("150s (git2)", "1765s (git36)", "2324s", "2621s",
                   "2026-12-10T22:58:14Z", "3600s", "t_2612110246225f1d90"):
        assert anchor in STUDY_TEXT, anchor
    assert "R1 - Pair every agent-seconds value" in STUDY_TEXT


def test_supervisor_seen_measures_final_attempt_took():
    """E4/E5 pin: SEEN posts per-attempt `took`; budget cap is AGENT_S."""
    src = open(os.path.join(HERE, "burst", "supervisor.py"),
               encoding="utf-8").read()
    assert "AGENT_S = 60 * 60" in src
    assert "took = int(time.time() - t0)" in src
    assert "(agent %d s, model %s)" in src


def test_land_gate_seen_pairing_is_boolean():
    """E6 pin: the gate sees a boolean SEEN, never a leg count/duration."""
    from superleader.land_gate import _had_seen, _is_seen

    assert _is_seen("SEEN: pytest (agent 150 s)")
    assert not _is_seen("READY burst/x abc")
    notes = ["SEEN: first leg", "FIX: redo", "SEEN: second leg", "READY b s"]
    assert _had_seen(notes, [3], 0) is True
    assert _had_seen(["READY b s"], [0], 0) is False


def test_no_leak_literal_in_embedded_study():
    """No email-shaped or home-path literal ships in the study text."""
    at = chr(64)
    email_re = re.compile(
        r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "ghp_" not in STUDY_TEXT and "sk-" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    """Landed-file pin: after READY-PATCH lands, xfail goes XPASS(strict)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
