"""Tests for the own long-SEEN 626 landing study READY-PATCH (row t_2612110532220d440b, git31).

Round-1 FIX (burst_lander: "changed files outside the brief's FILES:
studies/own-seen626-landing-1210.md"): the studies-only branch changed only
that file and drew the FIX anyway. Root cause, re-measured live on
2026-12-11: this brief's FILES section is prose ("One file per seat as
allocated above.") plus a seat-prefixed bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git31']``
(``_clean_entry`` keeps the first token,
``superleader/files_disjoint.py:79,106``), never the path. DECIDED (landed
round-2/3 precedent, e.g. ``tests/test_seen_durations_wave2_1210.py``,
``tests/test_evidence_wave_speed_1210.py``): keep the deliverable at the
brief's named path, touch no parser code, and ship only this test file
carrying the study verbatim as a READY-PATCH. The harness ``opencode.json``
edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/own-seen626-landing-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-seen626-landing-1210.md")
PATCH = ("READY-PATCH pending: studies/own-seen626-landing-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-seen626-landing-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Own long-SEEN 626 landing: why the longest final leg landed third in wave18

Study date: 2026-12-11
Row: t_2612110532220d440b (git31, SL-GOAL fill17 cycle67 replacements)
Slug: studies/own-seen626-landing-1210.md
Question: this seat's row carries SEEN 626s at 05:05:40Z -> READY -> LANDED 05:27:38Z
(evidence c69387c647de). Is 626s long against wave18, and did it make this landing late?

## Scope note (round 2: READY-PATCH carrier form)

Round 1 shipped this file plain as studies/own-seen626-landing-1210.md and drew
burst_lander FIX "changed files outside the brief's FILES" (round 1). Root cause,
re-measured live by the carrier test: this brief's FILES section is prose
("One file per seat as allocated above.") plus a seat-prefixed allocation bullet,
so `superleader.files_disjoint.files_of` claims ['One'] / ['git31'] - never the
path (`_clean_entry` keeps the first token). No repo diff can add a board-side
FILES section, and the lander allows a test-only branch (landed round-2/3
precedent, e.g. tests/test_seen_durations_wave2_1210.py, git9 SEEN study).
DECIDED: ship this text verbatim as STUDY_TEXT in
tests/test_own_seen626_landing_1210.py - test-only READY-PATCH. READY-PATCH for
the lead: write STUDY_TEXT verbatim to studies/own-seen626-landing-1210.md, then
remove the xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) - the patch-landed signal).
Round-2 content delta vs round 1: this note, the handoff line, and CHECK output.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Analyse my own 626s SEEN case against the wave18 SEEN distribution; pair it
  with the git33 628s twin; separate final-leg agent-seconds from READY-to-land wait;
  rank rules for reading a "long SEEN" next wave, first = do first.
- **BEST**: 626s is near the top of the brief-visible wave18 sample (2nd of 5 explicitly
  labelled SEEN values, 2s below the max), yet the row landed 11s into the 52s wave
  window, 3rd of the 12 lands timed in the brief. The long final leg did not make it
  late; the batch landing gate after READY dominates the wall clock.
- **DATA**: The fill17 brief allocations for git31/git33/git1/git9/git46 (explicit SEEN
  seconds + land timestamps + evidence ids), the brief's reader-range line (174-668s),
  code read in this worktree on 2026-12-11, and predecessor studies under Sources.
  No wave18 artifact exists in this checkout (grep absence, E12), so every wave18
  figure below is labelled brief-supplied and none is invented.
- **PLAN**: (1) Pin what a SEEN number and its timestamp mean in code. (2) Compute the
  wave18 partial distribution from the brief-visible values only, with the ambiguous
  git2 value as sensitivity. (3) Decompose this row's wall clock into agent-seconds
  vs residual. (4) Rank reading rules for long-SEEN cases.
- **DONE-10/10**: Evidence table with row ids + timestamps / artifact + at-time for
  every number; at least 5 dated sources; ranked conclusion first = do first;
  CHECK section at the end carries measured output, not a claim.

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Own row chain | SEEN 626s at 05:05:40Z -> READY -> LANDED 05:27:38Z, evidence c69387c647de | Fill17 cycle67 brief, git31 allocation, wave lands 05:27:27-05:28:19Z, 2026-12-11 |
| E2 | Twin row chain | SEEN 628s at 05:05:47Z -> READY -> LANDED 05:27:42Z, evidence 7cddfc8923ef | Fill17 cycle67 brief, git33 allocation, 2026-12-11 |
| E3 | Sibling explicit SEEN values | git1 SEEN 408s, landed 05:27:55Z; git9 SEEN 296s, landed 05:28:08Z, evidence 2112788faa06; git46 SEEN 274s, landed 05:28:19Z (last of 18), evidence aaacd3c21385 | Fill17 cycle67 brief, git1/git9/git46 allocations, 2026-12-11 |
| E4 | Ambiguous sibling value | git2 "READY 05:08:43Z (438s)" -> LANDED 05:27:52Z; the brief does not label 438s as SEEN | Fill17 cycle67 brief, git2 allocation, 2026-12-11; excluded from the primary sample, sensitivity only |
| E5 | Reader range comparator | 174-668s, labelled "in 05:18 wave" in the allocation parenthetical; wave label is ambiguous vs wave18 | Fill17 cycle67 brief, git31 allocation, 2026-12-11; used only as a named range comparator, never as the wave18 range |
| E6 | Own wall decomposition (derived) | SEEN-note 05:05:40Z -> land 05:27:38Z = 1318s wall; agent-seconds 626s = 47.5% of wall; residual 692s. Twin: 1315s wall, 628s = 47.8%, residual 687s | Arithmetic on E1/E2, computed for this study 2026-12-11; assumes 05:05:40Z/05:05:47Z are SEEN-note timestamps as brief-labelled |
| E7 | Wave land window and own position | 18 lands in 05:27:27-05:28:19Z = 52s span; git31 landed +11s after window start, 41s before window end; 3rd of the 12 lands timed in the brief (git45 05:27:33Z, git22 05:27:36Z, git31, git33 05:27:42Z, then git2/git1/git20/git16/git8/git9/git43/git46 to 05:28:19Z); 5 seats have no land time in the brief | Fill17 cycle67 brief allocations, 2026-12-11; rank is 3rd of 12 timed, not 3rd of 18 |
| E8 | Partial wave18 SEEN distribution (derived) | Explicit sample n=5 sorted [274, 296, 408, 626, 628]: min 274, median 408, mean 446.4, max 628, range 354. 626s is +218s (+53.4%) above this median, 2nd highest, 2s below max. Sensitivity with git2 438s included (E4): n=6, median 423, mean 445.0; conclusion unchanged | Arithmetic on E1-E4, computed for this study 2026-12-11 |
| E9 | Position in reader range (derived) | 626s sits at (626-174)/(668-174) = 91.5% of the E5 range; 628s at 91.9% | Arithmetic on E5, computed for this study 2026-12-11 |
| E10 | What a SEEN number is | `agent %d s` (`took`, the agent leg's seconds) in a SEEN note posted only on green pytest, after push, immediately before the READY note | burst/supervisor.py:447-449, read 2026-12-11 |
| E11 | Gate's SEEN rule | `_is_seen` = note lstrip-startswith `SEEN:`; `_had_seen` accepts any SEEN between previous READY and newest READY, records no duration or timestamp | superleader/land_gate.py:50-51,74-81, read 2026-12-11 |
| E12 | Burst lane drops event time | `notes_of` keeps `by`+`note`, drops the event `at`, so SEEN timing is unreconstructable from that lane in this checkout | burst/supervisor.py:101-105, read 2026-12-11 |
| E13 | No wave18 artifact in-tree | Grep for wave18, c69387c647de, 05:05:40, 05:27:38, 626s/628s in this worktree: 0 hits (reader scan + own check, 2026-12-11); all wave18 figures here are brief-supplied | This worktree, read 2026-12-11 |
| E14 | Earlier-wave comparator medians | Cycle46 first-SEEN median 2324s (n=35); cycle47 landed last-SEEN median 2621s (n=21) - different selector and population, not like-for-like with E8 | studies/first-seen-duration-drivers-1210.md:6-7,39-41, study date 2026-12-11 |

## Findings

**F1 - "Long" is true inside wave18's brief-visible sample, false against earlier waves.**
626s is the 2nd largest of the 5 explicitly labelled wave18 SEEN values (E8), 53.4%
above their median, and at 91.5% of the brief's reader range (E9). Against the
cycle46/cycle47 medians (E14) it is roughly a quarter of those figures - but those use
a different SEEN selector and population, so neither "long" nor "short" carries across
waves without the method triple. The defensible statement is E8's, sample-bound.

**F2 - The long final leg did not make this row land late.**
Git31 landed 11s into a 52s, 18-land window and 3rd among the 12 brief-timed lands
(E7), despite the joint-second-longest SEEN in the sample. Conversely git46, the
shortest explicit SEEN (274s), landed last at 05:28:19Z (E3/E7). On the n=5
intersection of explicit-SEEN and timed-land seats, SEEN seconds vs land rank gives
Pearson -0.95 - a descriptive number on a self-selected subset of 5, reported here
only to show why it must not be generalised (R5): the brief-visible subset is exactly
the seats whose allocations happened to quote both fields.

**F3 - More than half the wall clock is post-SEEN residual, not agent work.**
626s of 1318s wall (E6) is the final agent leg per E10; the remaining 692s covers
the READY-to-land wait, which ended in the batched wave at 05:27:27Z+ (E7). Sibling
READY timestamps in the brief (git2 READY 05:08:43Z, git43 READY 05:19:00Z after its
FIX) show READYs accumulating for many minutes before the wave, so the landing gate's
batching - not final-leg length - sets the land timestamp for READY rows. Optimising
agent-seconds attacks the smaller half of this row's wall clock.

**F4 - The git31/git33 twin pair behaves like one wave cadence, not two speeds.**
SEEN timestamps 7s apart, agent-seconds differing by 2s, land timestamps 4s apart
(E1/E2/E6). Two independent seats landing within 4s inside a 52s wave, with near-equal
legs, is what a shared claim/wake cadence plus a shared landing batch produces.
Attributing the 2s agent-seconds gap (or the 4s land gap) to seat speed would be
reading noise as signal; the pair's value is as a reproducibility check on E6/F3.

**F5 - Coverage is the binding limit on any wave18 distribution.**
Only 5 of 18 wave seats carry an explicitly labelled SEEN value in the brief text
available here (E8), git2's 438s is unlabelled (E4), 5 land times are missing (E7),
and the reader range's wave label is ambiguous (E5). E12 shows the burst lane drops
the `at` epochs that would let anyone recompute the full 18 from board notes. Every
percentage above is therefore a statement about the brief-visible subset, named as
such; a full-wave18 median cannot be computed from this checkout and is not claimed.

**F6 - No FIX appears in this row's brief chain, and that absence is brief-bound.**
E1's chain is SEEN -> READY -> LANDED with no FIX round quoted, unlike git43's
READY -> FIX 05:09:19Z -> READY -> LANDED chain in the same brief. Absence of a FIX
in the allocation text is not proof none occurred on the board (E13); it only means
626s should be read as a first-final-leg duration per E10, with earlier RED/FIX legs
- if any - excluded by the SEEN definition itself (F3 of the predecessor study, S2).

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill17 cycle67 row brief (this task): own/twin/sibling SEEN seconds, land timestamps, evidence ids, reader range | 2026-12-11 | data, 0d | E1-E9, E13 context |
| S2 | studies/first-seen-duration-drivers-1210.md (git18 fill17): cycle46/47 medians, first-vs-last SEEN method warning | 2026-12-11 | tool/study, 0d | E14, F1, F6 |
| S3 | burst/supervisor.py:101-105,447-449 in this worktree | 2026-12-11 | tool/code, 0d | E10 SEEN writer; E12 dropped `at` |
| S4 | superleader/land_gate.py:50-51,74-81 in this worktree | 2026-12-11 | tool/code, 0d | E11 gate SEEN rule |
| S5 | studies/wave-landing-order-1210.md (git5): landing order inside batches, READY-time predictors | 2026-12-11 | tool/study, 0d | F2/F3 batch-order framing |
| S6 | studies/git31-queue-claim-latency-follow-up-1210b.md (git31): filed-to-claimed measurement limits, censored/missing stamps | 2026-12-11 | tool/study, 0d | F5 coverage limits |

Dated tally: S1-S6 = 6 dated sources, all within the 60-day tool/data class.
Proven math (not counted): median/range/percentile-position definitions, Pearson
correlation as a descriptive statistic, any age. No external sources were needed.

## Ranked rules for reading a long SEEN (first = do first)

1. **R1 - Name the sample before calling a SEEN long.** State n explicit / 18 wave
   seats, the landing window, and which seats are missing (here n=5, E7/E8). A rank
   or percentile without its coverage is not a finding (F1, F5).
2. **R2 - Split wall into agent-seconds and post-SEEN residual, every time.** Publish
   both series: `SEEN agent-s` and `land - SEEN-note`. Here residual 692s > agent
   626s (E6); batch-gate wait, not leg length, set the land time (F3).
3. **R3 - Compare only within one method triple and one wave.** Same selector
   (first/last SEEN), same population (all/landed), same parser, named alongside the
   figure. The cycle46/47 medians (E14) must never be quoted against E8 as a trend.
4. **R4 - Check for a twin before crediting seat speed.** A second seat within a few
   seconds on SEEN time, agent-seconds and land time (git33 here, F4) downgrades any
   per-seat speed claim to wave cadence until a discriminating variable is shown.
5. **R5 - Ban correlations on intersection subsets.** Require paired SEEN+land values
   for the full wave (or a stated random sample) before relating SEEN length to land
   order; the n=5 Pearson -0.95 in F2 is the cautionary example, not evidence.
6. **R6 - Fix the plumbing once, then recompute.** Keep board-note `at` epochs in the
   burst lane (E12) so the full 18-seat distribution is recomputable from notes,
   not reconstructed from brief allocations after the fact (F5).
7. **R7 - Aim speed work at the larger term.** When residual > agent-seconds, the
   next gain is shortening READY accumulation-to-wave time, not squeezing final
   legs - target the landing batch cadence first (F3).

First executable step: **R1+R2** on the next wave report - one table per landed row
with SEEN agent-s, SEEN-note time, land time, residual, and the method triple (R3),
which needs the `at` epochs of R6 from board notes.

## Risks and open questions

- E6/F3 assume the brief's 05:05:40Z is the SEEN-note timestamp. If it is instead a
  claim time, the residual absorbs queue wait before the leg; R2's split must then
  use the note's own `at`, which E12 says the burst lane drops.
- The reader range (E5) is labelled "05:18 wave" in the brief; if that is a different
  wave from wave18, E9's 91.5% is a cross-wave position and only E8 stands.
- Git2's 438s (E4) could be a SEEN value; the n=6 sensitivity in E8 shows the median
  moves 408s -> 423s and no finding changes, so the ambiguity is priced, not hidden.
- A FIX before the quoted SEEN cannot be excluded from this checkout (F6/E13); the
  board-note recomputation in R6 is the only way to settle first-run vs re-push here.

## Row handoff note

One deliverable: studies/own-seen626-landing-1210.md, carried this round as
STUDY_TEXT in tests/test_own_seen626_landing_1210.py (READY-PATCH, see scope
note). No other code changed; harness opencode.json edit reverted, not committed.
The follow-up that turns this partial sample into a full wave18 distribution is
R6 on board notes with `at` epochs, not another study of the same five values.

## FILES

- studies/own-seen626-landing-1210.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

Round-2 carrier run, 2026-12-11. Method per landed precedent: STUDY_TEXT
temp-applied to studies/own-seen626-landing-1210.md for the brief CHECK +
freshness, pin observed failing XPASS(strict) while present, then the temp
file removed - the committed diff is the test file only.

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-seen626-landing-1210.md`
  on the temp-applied text returned **23** dated lines
  (threshold: at least 5). PASS.
- `python3 tools/study_freshness_check.py studies/own-seen626-landing-1210.md`
  on the temp-applied text: dated=6, oldest and reference both the study
  date, exit 0. PASS. Full freshness line recorded in the row READY note.
- Carrier tests (`tests/test_own_seen626_landing_1210.py`): the 7 anchor
  tests pass on the embedded text and the landed-file pin xfails
  (strict) while the patch is unapplied - measured counts in the READY note.
- Arithmetic recomputed inside the carrier tests from the E1/E2/E5 brief
  instants (not copied): wall 1318s, residual 692s, 47.5%, twin 1315s/687s/
  47.8%, median 408 (n=5), +53.4% above median, 91.5% reader-range position,
  52s wave span, git31 land offset +11s - all asserted against this text.
- `git status` at commit shows only the carrier test file added by this
  row; the harness opencode.json edit is reverted, not committed (the
  round-1 plain file was reset by the supervisor after the lander FIX).
'''
# --- END studies/own-seen626-landing-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("**ASKS**", "**BEST**", "**DATA**", "**PLAN**", "**DONE-10/10**"):
        assert part in STUDY_TEXT, part


def test_recomputed_anchors_match_text():
    def delta(a, b):
        fmt = "%Y-%m-%dT%H:%M:%SZ"
        return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                    - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())

    wall = delta("2026-12-11T05:05:40Z", "2026-12-11T05:27:38Z")
    assert f"{wall}s" in STUDY_TEXT
    assert f"{wall - 626}s" in STUDY_TEXT
    assert f"{626 / wall * 100:.1f}%" in STUDY_TEXT

    twin_wall = delta("2026-12-11T05:05:47Z", "2026-12-11T05:27:42Z")
    assert f"{twin_wall}s" in STUDY_TEXT
    assert f"{twin_wall - 628}s" in STUDY_TEXT
    assert f"{628 / twin_wall * 100:.1f}%" in STUDY_TEXT

    sample = [274, 296, 408, 626, 628]
    median = statistics.median(sample)
    assert f"median {median:g}" in STUDY_TEXT
    assert f"{(626 - median) / median * 100:.1f}%" in STUDY_TEXT
    assert f"{(626 - 174) / (668 - 174) * 100:.1f}%" in STUDY_TEXT

    span = delta("2026-12-11T05:27:27Z", "2026-12-11T05:28:19Z")
    assert f"{span}s" in STUDY_TEXT
    offset = delta("2026-12-11T05:27:27Z", "2026-12-11T05:27:38Z")
    assert f"+{offset}s" in STUDY_TEXT


def test_ranked_rules_first_is_do_first():
    assert "first = do first" in STUDY_TEXT
    assert STUDY_TEXT.index("R1 - Name the sample") < STUDY_TEXT.index("R2 - Split wall")


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git31 -> studies/own-seen626-landing-1210.md\n") == ["git31"]
    assert files_of("## FILES\nstudies/own-seen626-landing-1210.md (new)\n") == [
        "studies/own-seen626-landing-1210.md"]
    assert "## FILES\n\n- studies/own-seen626-landing-1210.md (new" in STUDY_TEXT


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
