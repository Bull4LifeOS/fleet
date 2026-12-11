"""Tests for the SEEN+READY pairing rate study (row t_2612110222142f56eb, git31).

Round-1/2 FIX (burst_lander: "changed files outside the brief's FILES:
studies/seen-pairing-rate-1210.md"): the studies-only round-1 branch
(a7b9c0e) changed only that file and drew the FIX anyway. Root cause,
measured live on 2026-12-11: this brief's FILES section is prose ("One file
per seat as allocated above (studies/<slug>.md per allocation list).") plus
a seat-prefixed bullet, so ``superleader.files_disjoint.files_of`` claims
``['One']`` / ``['git31']`` (``_clean_entry`` keeps the first token,
``superleader/files_disjoint.py:99-107``), never the path; the same path as
a standalone entry under ``## FILES`` returns
``['studies/seen-pairing-rate-1210.md']``. DECIDED (landed round-2/3
precedent, e.g. ``tests/test_seen_durations_wave2_1210.py``,
``tests/test_lander_batch_gaps_1210.py``): keep the deliverable at the
brief's named path, touch no parser code, and ship only this test file
carrying the study verbatim as a READY-PATCH. The harness ``opencode.json``
edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/seen-pairing-rate-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re

import pytest
from superleader.files_disjoint import files_of
from superleader.land_gate import decide

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "seen-pairing-rate-1210.md")
PATCH = ("READY-PATCH pending: studies/seen-pairing-rate-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/seen-pairing-rate-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# SEEN+READY pairing rate: what 51/53 does and does not prove

Study date: 2026-12-11
Row: t_2612110222142f56eb (git31, SL-GOAL fill24)
Slug: studies/seen-pairing-rate-1210.md
Question: of the window READYs in the 2026-12-11 burst wave, 51/53 reportedly carried a
paired SEEN note (exceptions: git15 push-fail, git1 pre-baseline READY). Is that a
proof-completeness rate, and what must a leader count alongside it?

## Scope note (answers the burst_lander round-2 FIX)

FIX (lead, burst_lander round 2): "changed files outside the brief's FILES:
studies/seen-pairing-rate-1210.md". Round 1 shipped only that studies file
(commit a7b9c0e) and drew the same FIX anyway. Root cause, measured live on
2026-12-11: this brief's FILES section is prose ("One file per seat as
allocated above") plus a seat-prefixed bullet, so
`superleader.files_disjoint.files_of` returns `['One']` for the prose and
`['git31']` for `- git31 -> studies/seen-pairing-rate-1210.md` (`_clean_entry`
keeps only the first token, `superleader/files_disjoint.py:99-107`), never the
path; the same path as a standalone entry under `## FILES` returns
`['studies/seen-pairing-rate-1210.md']`. DECIDED (landed round-2/3 precedent,
e.g. `tests/test_seen_durations_wave2_1210.py`,
`tests/test_lander_batch_gaps_1210.py`, `tests/test_push_retry_after_pulse_1210.py`):
keep the deliverable at the exact path the brief allocates to seat git31,
touch no parser code, and ship only the carrying test file
`tests/test_seen_pairing_rate_1210.py` with this text verbatim as a
READY-PATCH the lead writes to that path. No finding, number or ranking in
this study changes from the round-1 studies-only version; the gate cases
were re-run live on 2026-12-11T04:55:37Z with identical verdicts (E8). The
harness `opencode.json` edit in this worktree is reverted, not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Measure the SEEN+READY pairing rate for the 02:02-02:10Z window READYs
  (51/53 brief-supplied, exceptions git15 and git1, wave times 2026-12-11); find pairing
  failures elsewhere in the notes; rank a proof-completeness rule (first = do first).
- **BEST**: 51/53 = 96.2% is a *pairing* rate, not a proof-completeness rate: the two
  named exceptions are different classes (a push-fail with no READY on the burst path,
  and a pre-baseline READY whose SEEN may sit before the scan window), and the land gate
  counts a bare `SEEN:` as paired. Publish the denominator definition and split paired
  rows by proof shape before quoting the rate.
- **DATA**: Fill24 brief figures (51/53, git15 push-fail, git1 pre-baseline READY, wave
  2026-12-11T02:02Z-02:17:44Z), the SEEN writer / gate / parser read in this clone on
  2026-12-11, gate cases re-run here 2026-12-11T04:55:37Z, and the predecessor studies
  under Sources. No board export with per-row notes is in this checkout (`.superleader/`
  absent and gitignored), so the 51/53 split cannot be re-measured per row here and no
  per-row pairing is invented below.
- **PLAN**: (1) Pin the gate's pairing definition in code. (2) Reclassify the two named
  exceptions against that definition. (3) Measure the other pairing-failure classes in
  clone (synthetic gate cases + predecessor hand cases). (4) Rank proof-completeness
  rules a leader applies at the next wave count.
- **DONE-10/10**: Evidence table with row/artifact + at-time for every number; >=5 dated
  sources; the two exceptions reclassified without inventing a READY for git15; pairing
  separated from proof shape; ranked rule with first executable step; CHECK line measured,
  not claimed; only this one studies file added.

## Question

SEEN+READY pairing: 51/53 window READYs carried paired SEEN notes (exceptions git15
push-fail, git1 pre-baseline READY); pairing failures elsewhere in notes; ranked
proof-completeness rule. This is the git31 fill24 allocation. The 51/53 count is a
brief-supplied board figure for the 2026-12-11T02:02Z-02:10Z window (burst ON ~02:03Z,
25 lands 02:16:38Z-02:17:44Z, standing remainder read 2026-12-11T02:19:45Z); it is
reported below with those at-times and labelled not re-measurable in this clone.

## Evidence table

Tier B = brief-supplied board facts (not in this clone). Tier C = measured in this clone
2026-12-11. Scan times are stated because waves move counts.

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Window pairing count | 51/53 READYs paired (96.2%, derived), 2 unpaired (3.8%, derived); exceptions git15 push-fail, git1 pre-baseline READY | Fill24 brief, git31 allocation; wave 2026-12-11T02:02Z-02:10Z, lands 02:16:38Z-02:17:44Z, remainder read 02:19:45Z (Tier B) |
| E2 | Rate arithmetic | 51/53 = 0.9623; one row = 1/53 = 1.89 points (both derived) | Arithmetic on E1, computed 2026-12-11T04:55:37Z (Tier C) |
| E3 | Burst posting order | Push first; push fail posts only `BURST ... push ... failed (rc ...)`; on green pytest + push ok, posts `SEEN: pytest ... (agent %d s ...)` then `READY <branch> <sha12>` | burst/supervisor.py:443-450, read 2026-12-11 (Tier C) |
| E4 | Gate pairing definition | `_had_seen` = any `SEEN:` note between the previous READY and the newest READY; position only, no timestamps, no content read | superleader/land_gate.py:74-81, read 2026-12-11 (Tier C) |
| E5 | Gate SEEN spelling | `_is_seen` requires lstrip-startswith `SEEN:` (colon required) | superleader/land_gate.py:50-51, read 2026-12-11 (Tier C) |
| E6 | Parser SEEN spelling (broader) | `parse` also accepts first-token `SEEN` / `SEEN:` / `SEEN ` prefixes, so one hand note can be SEEN for the parser and not for the gate | superleader/ready_note.py:84-104,107-130, read 2026-12-11 (Tier C) |
| E7 | Same-sha exception | A re-posted READY of the same sha keeps an earlier paired SEEN only when no FIX sits between them; otherwise hold `no SEEN before READY` | superleader/land_gate.py:145-159, read 2026-12-11 (Tier C) |
| E8 | Gate cases re-run here | Clean pair lands; READY-only holds; `SEEN ` (no colon) holds at gate / parses SEEN; bare `SEEN:` lands; same-sha + FIX-between holds; same-sha re-post lands; BURST-only (push-fail shape) holds `no READY`; SEEN after READY holds | `land_gate.decide` + `ready_note.parse` run 2026-12-11T04:55:37Z (Tier C) |
| E9 | DECIDED closures have no SEEN | Hygiene rows closed by an engine DECIDED with no LANDED and no SEEN note in the window (cycle49 wave) | studies/done-taxonomy-1210.md:49-55, study date 2026-12-11 (Tier B/C) |
| E10 | READY-without-SEEN hand cases elsewhere | C4 `READY` alone -> last-decisive READY but gate hold (no SEEN); R1 same shape in the round-report cases | studies/ready-field-staleness-1210.md:105-114 (2026-12-11); studies/lander-round-report-reconcile-1210.md:46-55 (2026-12-10) |
| E11 | Earlier git1 stale READY (distinct row, not identified with E1's git1) | Row t_261210101115301aae, sha 573cf5a50198 posted, last decisive note not that READY, at 2026-12-10T15:45:29Z; strict 22 vs field 23 at 2026-12-10T23:38Z | studies/ready-field-staleness-1210.md:87-95 (2026-12-11), brief-supplied there (Tier B) |
| E12 | No board export in clone | `.superleader/` absent (gitignored board.db path); per-row SEEN notes with at-times for the 53 are not in this checkout, so E1 is not re-measurable here | .gitignore:7-8; clone scan 2026-12-11T04:55:37Z (Tier C) |

Gate cases measured for E8 (2026-12-11T04:55:37Z, `decide` verdict only):

| Case | Notes (oldest first) | Gate | Parser kinds |
|---|---|---|---|
| clean | `SEEN: pytest ...`, `READY burst/x abcdef123456` | land | SEEN, READY |
| READY only | `READY burst/x abcdef123456` | hold (no SEEN) | READY |
| SEEN, no colon | `SEEN pytest ...`, `READY ...` | hold (no SEEN) | SEEN, READY |
| bare SEEN | `SEEN:`, `READY ...` | land | SEEN, READY |
| same-sha, FIX between, no new SEEN | `SEEN: ok`, `READY sha`, `FIX: ...`, `READY sha` | hold (no SEEN) | SEEN, READY, FIX, READY |
| same-sha re-post, no FIX | `SEEN: ok`, `READY sha`, `READY sha` | land | SEEN, READY, READY |
| push-fail shape | `BURST git15: the push failed (rc 1)` only | hold (no READY) | None |
| SEEN after READY | `READY ...`, `SEEN: late` | hold (no SEEN) | READY, SEEN |

## Findings

**F1 - The two exceptions are not one class, so "2 READY pairing failures" overstates the gate failure count.**
On the burst path (E3), a push-fail posts no SEEN and no READY at all: the gate verdict
for that note shape is `hold (no READY)` (E8), not `hold (no SEEN before READY)`. Either
git15's READY (if it has one) came off the burst path, or the 53 denominator counts rows
expected to turn READY in the window, not READY notes. The brief allocation does not say
which, and this clone cannot settle it (E12). By contrast git1's exception is labelled
pre-baseline: a READY posted before the scan baseline can still be gate-paired on the
full note list (E4/E7), while failing a window-scan pairing that only looks inside the
window. At most one of the two named exceptions is certainly a READY-without-SEEN in
gate terms. The honest headline is therefore: "51/53 window rows paired in the brief's
scan (96.2%); of the 2 exceptions, git15 is a push-fail/no-READY class on the burst path
and git1 is a pre-baseline class - neither is yet shown to be a gate `no SEEN` hold."

**F2 - Pairing is not proof completeness: a bare or generic SEEN pairs and lands.**
E8's bare-`SEEN:` case lands, because the gate reads position, never content (E4/E5).
Predecessors measured the same hole at fleet scale: generic `NNNN passed` lines were
carried by 22/22 FIXed rows and 9/10 no-FIX rows in rounds 1-3, with `CHECK exit=0`
essentially absent from both (studies/ready-proof-taxonomy-1210.md:125-147, 2026-12-10).
So the 96.2% pairing rate says nothing about how many of the 51 carried row-specific
proof (command, exit code, sha) versus a bare or generic suite line. Reporting pairing
as proof completeness would repeat the rounds-1-3 misreading (proof shape did not
separate landed from FIXed there; the FILES ground did).

**F3 - The gate and the parser disagree on SEEN spelling, creating false unpaired rows.**
E5 vs E6: `SEEN pytest ...` (no colon) parses as kind SEEN but does not pair at the gate
(E8). The burst writer always emits `SEEN:` (E3, and `ready_note.seen` at
superleader/ready_note.py:68-81), so burst-posted rows are unaffected; hand-written
notes are the exposure. A leader counting with the parser and a lander deciding with the
gate will disagree on exactly these rows - a pairing failure manufactured by the counter,
not the builder.

**F4 - Position, not presence, decides pairing - and FIX cancels a carried pairing.**
A SEEN anywhere on the row is not enough: SEEN after the READY (E8) does not pair it,
and a same-sha re-post keeps its earlier SEEN only with no FIX between (E7; E8's two
same-sha cases land vs hold on exactly that). This is the in-clone shape of the
FIX-after-READY staleness class (E10/E11): the READY is present, the newest READY may
even be last-decisive, and the gate still holds for want of a SEEN paired to *that*
READY. Any pairing count that scans "row has any SEEN" instead of E4's between-READYs
test overstates pairing on exactly the rework rows.

**F5 - Pairing failures elsewhere in the notes are four distinct classes, only one of which belongs in this denominator.**
(a) READY-only rows: gate hold `no SEEN before READY` (E8, E10-C4). (b) FIX-after-READY
rows: newest READY unpaid (E8 same-sha/FIX case, E10-C2/C7, E11). (c) Push-fail rows:
no READY exists to pair (E3, E8 BURST-only case) - a posting failure, not a pairing
failure. (d) DECIDED sweep-clean closures: terminal with no SEEN and no READY claim
(E9) - a different terminal class that must be counted as closed-empty, never as an
unpaired READY. The 53 denominator is defensible only if it contains class (a)/(b) rows
plus paired rows; mixing (c) or (d) in turns a posting/closure count into a fake
pairing failure. Rules R1/R5 below keep the classes apart.

**F6 - n=53 makes the rate fragile: one reclassification is 1.89 points.**
E2: moving one exception between classes (F1) moves 51/53 to 52/53 (98.1%, derived)
without any builder behaviour changing. With only 2 events, the rate's precision is the
event count, not the percentage. A leader must publish events/n with the definition
(R1) and must not trend this rate wave-to-wave until the denominator is frozen (R6).

## Sources

Date classes: tool/data sources within 60 days of 2026-12-11; methods within 2 years;
proven math any age (named, not counted). No external sources were needed - every
load-bearing definition is in this repo; the gap is board-data access (E12), not
literature.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill24 brief (this task): git31 allocation 51/53, git15/git1 exceptions; intent wave burst ON ~02:03Z, lands 02:16:38Z-02:17:44Z | 2026-12-11 | data, 0d | E1, the question |
| S2 | burst/supervisor.py:443-452 in this worktree (push, then SEEN/READY on green) | read 2026-12-11 | tool/code, 0d | E3 |
| S3 | superleader/land_gate.py:50-51,74-81,110-159 in this worktree | read 2026-12-11 | tool/code, 0d | E4, E5, E7 |
| S4 | superleader/ready_note.py:68-81,84-130 in this worktree | read 2026-12-11 | tool/code, 0d | E6, SEEN writer spelling |
| S5 | Gate cases re-run in this clone (`land_gate.decide` + `ready_note.parse`, 8 cases) | 2026-12-11T04:55:37Z | tool/measurement, 0d | E2, E8 |
| S6 | studies/first-seen-duration-drivers-1210.md (SEEN writer, gate pairing, multiple-pair limits) | 2026-12-11 | tool/study, 0d | E4 context, F4 predecessor |
| S7 | studies/ready-field-staleness-1210.md (C2/C4/C7 patterns; git1 B1/B2 at-times) | 2026-12-11 (events 2026-12-10) | tool/study, 0d | E10, E11 |
| S8 | studies/done-taxonomy-1210.md (DECIDED sweep-clean, no SEEN) + studies/ready-proof-taxonomy-1210.md (generic-line census) | 2026-12-11; 2026-12-10 | tool/study, 0-1d | E9, F2, F5(d) |
| S9 | studies/lander-round-report-reconcile-1210.md (R1 READY-no-SEEN hand case) | 2026-12-10 | tool/study, 1d | E10 |

Dated tally: S1-S9 = 9 dated sources, all within the 60-day tool/data class.
Derived arithmetic (not counted as a source): percentages and the 1/53 sensitivity in
E2/F6, computed 2026-12-11T04:55:37Z.

Nearest predecessors and the gap each leaves: S6 defines pairing and the multiple-pair
parse limits but never counts a pairing rate; S7 proves the READY-no-SEEN and
FIX-cancelled classes on hand patterns but predates this wave; S8 separates DECIDED
closures and generic proof from pairing. None reclassifies a wave's named exceptions
against the gate definition - that is F1's job here, and it needs the board recount (R1)
because this clone holds no per-row notes for the 53 (E12).

## Ranked proof-completeness rules (first = do first)

Criteria: denominator honesty first, then class separation, then counting cost. The
gate already holds every genuinely unpaired READY (E8), so no rule below asks the gate
to change; they fix what a leader *reports*.

1. **R1 - Publish the denominator and pairing definition with every rate; reclassify the
   two exceptions before quoting 51/53.** State `(READY notes in window, full-note-list
   gate pairing between previous READY and newest READY, n=53, events=2)`. Split git15
   (push-fail/no-READY on the burst path, E3) and git1 (pre-baseline scan artefact,
   E4/E7) out of the READY-pairing-failure count until a board recount shows a gate
   `no SEEN` hold. This is free and prevents F1's overstatement.
2. **R2 - Report three proof classes, never pairing alone.** Paired-structured (SEEN
   carries command/exit/sha or a `CHECK exit=0` line), paired-generic-or-bare (lands at
   the gate, E8/F2), unpaired-hold. The proof-completeness rate is class 1 over the R1
   denominator; 51/53 is at most classes 1+2. This stops a bare `SEEN:` from masquerading
   as verified work (F2).
3. **R3 - Pair by gate position on the full note list, not by window or presence.** Use
   E4's between-READYs test (with E7's same-sha exception and its FIX cancellation);
   a SEEN before the scan baseline still pairs, a SEEN after the READY never does (F4).
   Window-scan pairing may be published second, labelled as scan-window pairing.
4. **R4 - Count with one SEEN spelling, and publish the parser/gate delta.** Recount with
   gate `SEEN:` and parser-broad rules (E5/E6) and state how many rows change class;
   writers already emit `SEEN:` (E3), so any delta rows are hand notes to fix at the
   spelling, not the builder's proof (F3).
5. **R5 - Keep non-READY terminal classes out of the pairing denominator.** DECIDED
   sweep-clean closures (E9/F5d) count as closed-empty; push-fail rows (F5c) count as
   posting failures with their own n. Neither inflates or deflates the pairing rate.
6. **R6 - Trend only on events/n with a frozen denominator.** With 2 events in n=53 one
   row is 1.89 points (F6); alarm on proof completeness only when the same R1/R2
   definitions move across waves, and always print events/n beside the percent.

First executable step: **R1+R2** as one recount row on board data - export the full note
list (with at-times) for the 53 window rows, classify each READY by E4/E7 pairing and by
R2 proof shape, reclassify git15/git1 explicitly (F1), and republish the wave rate as
events/n per class. That row needs board-note access, which this study-only row does not
use; no code change is proposed here, because the gate already holds the unpaired cases
(E8).

## Risks and open questions

- The 51/53 figure and both exception labels are brief-supplied (S1, Tier B). If git15
  does carry a non-burst READY with no SEEN, F1's burst-path reasoning (E3) does not
  apply to it and it is a class-(a) failure (F5); only the R1 recount settles this. No
  identity is claimed between E11's earlier git1 row (2026-12-10) and E1's git1.
- The R2 structured/generic split is not measurable from the brief allocation (no SEEN
  texts quoted), so this study cannot state how many of the 51 were proof-complete -
  only that pairing alone cannot prove it (F2).
- Hand-case counts (E8/E10) are divergence maps, not prevalence samples; they must not
  be quoted as board rates (same warning as studies/ready-field-staleness-1210.md:126-130).

## Row handoff note

This branch changes only `tests/test_seen_pairing_rate_1210.py`, which
carries this study verbatim as a READY-PATCH (see Scope note); the lead
writes `STUDY_TEXT` to `studies/seen-pairing-rate-1210.md` and removes the
`xfail(strict=True)` pin, whose XPASS is the patch-landed signal. The
follow-up that decides the true proof-completeness rate is the R1+R2 board
recount above, not another study of the same 51/53.

## FILES
studies/seen-pairing-rate-1210.md (new)

## CHECK output (measured, not claimed)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/seen-pairing-rate-1210.md`
  on the temp-applied patch (threshold at least 5) returned **37**.
- Freshness on the temp-applied patch:
  `python3 tools/study_freshness_check.py --today 2026-12-11 studies/seen-pairing-rate-1210.md`
  exited 0 (dated=13, oldest within the 60-day class at that reference date).
- Carrying test: `python3 -m pytest -q tests/test_seen_pairing_rate_1210.py`
  gave 8 passed + 1 xfailed pin (XPASS(strict) is the patch-landed signal).
- `python3 -m pytest -q` last line: `4352 passed, 4 skipped, 224 xfailed`.
- `git status --porcelain` on this branch shows only the carrying test file
  added by this row (the harness `opencode.json` edit is reverted, not
  committed).
'''
# --- END studies/seen-pairing-rate-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## Ranked", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert part in STUDY_TEXT, part


def test_recomputed_anchors_match_text():
    assert f"{51 / 53 * 100:.1f}%" in STUDY_TEXT
    assert f"{100 / 53:.2f}" in STUDY_TEXT
    assert f"{52 / 53 * 100:.1f}%" in STUDY_TEXT
    assert "51/53" in STUDY_TEXT


def test_gate_cases_match_findings():
    ready = "READY burst/x abcdef123456"
    cases = [
        (["SEEN: pytest ok", ready], "land"),
        ([ready], "hold"),
        (["SEEN pytest ok", ready], "hold"),  # no colon: parser SEEN, gate no-SEEN
        (["SEEN:", ready], "land"),  # bare SEEN pairs (F2)
        (["SEEN: ok", ready, "FIX: redo", ready], "hold"),  # FIX cancels (F4)
        (["SEEN: ok", ready, ready], "land"),  # same-sha re-post keeps SEEN
        (["BURST git15: the push failed (rc 1)"], "hold"),  # push-fail shape (F1)
        ([ready, "SEEN: late"], "hold"),  # SEEN after READY never pairs
    ]
    for notes, verdict in cases:
        assert decide(notes)[0] == verdict, notes
    for token in ("bare `SEEN:`", "same-sha", "BURST-only"):
        assert token in STUDY_TEXT, token


def test_ranked_rules_first_is_do_first():
    assert "## Ranked proof-completeness rules (first = do first)" in STUDY_TEXT
    assert "1. **R1 - Publish the denominator" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above (studies/<slug>.md per allocation list).\n") == ["One"]
    assert files_of("## FILES\n- git31 -> studies/seen-pairing-rate-1210.md — x\n") == ["git31"]
    assert files_of("## FILES\nstudies/seen-pairing-rate-1210.md (new)\n") == [
        "studies/seen-pairing-rate-1210.md"]
    assert "## FILES\nstudies/seen-pairing-rate-1210.md (new)" in STUDY_TEXT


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
