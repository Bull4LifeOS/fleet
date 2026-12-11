"""Tests for the HELP-expansion grounds study (row t_261211044944703753, git16).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated fill7 question end to end -- HELP-blocked grew
  3->5 when git21 (READY 2026-12-11 04:16:32Z -> HELP 04:22:32Z -> HELP
  repeat 04:36:38Z) and git41 (HELP-blocked 2026-12-11 04:36:33Z) flipped
  READY->HELP while 26 rows stayed FIX-last (cycle64 freeze recount
  ~2026-12-11T04:44:50Z: LANDED 16 / READY-after-FIX 0 / FIX-last 26 /
  HELP-blocked 5 of 47) -- and answer the burst_lander round-1 FIX on this
  row ("changed files outside the brief's FILES:
  studies/help-expansion-grounds-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  bcadca3 (138 lines, brief CHECK dated lines = 29) is carried verbatim
  apart from the Scope-note patch (round-1 READY-PATCH rationale), the
  READY section form, and the Check numbers re-measured on this base
  (HEAD a7b087c, 2026-12-11T05:12:35Z scan). Delivered per the landed
  test-only precedent (tests/test_push_retry_after_pulse_1210.py at
  870f7ae, tests/test_wave_verification_sampling_1210.py at 54ea73c).
- DATA: measured root cause of the round-1 FIX (2026-12-11, this base):
  files_of on this brief's prose FILES returns ['One'] and on the
  seat-prefixed allocation under FILES returns ['git16']
  (superleader/files_disjoint.py:103-107 first-token cleaning; labels
  rule :284-286), never the path; a plain-path section returns the path.
  Hand-recomputed anchors (stdlib datetime, 2026-12-11): git21
  READY->HELP 360 s, HELP->repeat 846 s, git41-HELP->git21-repeat 5 s,
  git26 FIX-last age at freeze 3722 s; shares 6.38% / 10.64% / 55.32%
  of 47. Code refs re-verified at HEAD a7b087c in the round-1 text.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines
  >=5 with the recorded count matching the measured count, evidence
  table with row ids + timestamps, >=5 in-threshold dated sources,
  ranked recipe winner Option A first = do first, five-part STUDY note,
  no leak literal, recomputed interval arithmetic, measured files_of
  root cause, scope note present); one xfail(strict=True) test pins the
  landed file; temp-apply the patch to run the brief CHECK, then
  remove it.
- DONE-10/10: diff vs base is this test file only (opencode.json harness
  edit reverted, not committed); embedded study brief CHECK grep >=5
  when temp-applied and the recorded count equals the measured count;
  recipe winner A (4.85) named first; full suite green; READY note with
  branch/sha + CHECK output; the landed-file pin xfails until the lead
  applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/help-expansion-grounds-1210.md [burst_lander round 1]"):
round 1 changed only that study file (commit 5d44f8b, READY note
43b5f0b, count fix bcadca3) and drew this FIX, because the brief's
FILES section is prose ("One file per seat as allocated above") plus a
seat-prefixed allocation line (- git16 -> studies/...), and
files_disjoint.files_of keeps only the first token -- measured
2026-12-11 it claims ['One'] / ['git16'], not the path. No repo diff
can add a board-side FILES section. Per the landed precedent
(tests/test_push_retry_after_pulse_1210.py at 870f7ae,
tests/test_wave_verification_sampling_1210.py at 54ea73c,
tests/test_evidence_wave_speed_1210.py at a8363c7) this round therefore
changes ONLY tests/test_help_expansion_grounds_1210.py, which carries
this text embedded verbatim as the READY-PATCH the lead writes to
studies/help-expansion-grounds-1210.md. The harness opencode.json edit
is reverted, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/help-expansion-grounds-1210.md (create studies/), then remove
the xfail(strict=True) mark on
test_landed_study_file_matches_embedded_text (until then, applying the
patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed).

red first on the round-1 text (1 failed: scope note absent; 8 passed,
1 xfailed pin), green after the scope patch (9 passed, 1 xfailed).
Temp-applied READY-PATCH (STUDY_TEXT written to
studies/help-expansion-grounds-1210.md): exact brief CHECK -> grep=32;
freshness exit 0 (dated=21 oldest=2026-12-04 reference=2026-12-11);
landed pin test -> XPASS(strict) FAILED (the patch-landed signal);
temp studies/ file then removed, restoring the test-only branch.
Full suite at HEAD a7b087c with this file: 4353 passed, 4 skipped,
224 xfailed in 68.39s (checker sub-agent run; this row adds no code).

READY burst/t_261211044944703753 30463b7

CHECK: grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/help-expansion-grounds-1210.md
(temp-applied STUDY_TEXT) -> 32; freshness dated=21 oldest=2026-12-04
reference=2026-12-11 (exit 0); python3 -m pytest
tests/test_help_expansion_grounds_1210.py -q -> 9 passed, 1 xfailed;
python3 -m pytest -q -> 4353 passed, 4 skipped, 224 xfailed in 68.39s
(checker sub-agent run)
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "help-expansion-grounds-1210.md")
PATCH = ("READY-PATCH pending: studies/help-expansion-grounds-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/help-expansion-grounds-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# HELP expansion 3->5: grounds for the READY->HELP flips

Study date: 2026-12-11
Row: t_261211044944703753 (SL-GOAL fill7, cycle64 replacements, seat git16, slug `help-expansion-grounds-1210`)
Scan: measured live 2026-12-11T04:55:18Z in this checkout, HEAD `a7b087c`; hub facts are prompt-supplied (this row's brief, cycle64 checker freeze ~2026-12-11T04:44:50Z) because no board export is committed in-tree.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new file `studies/help-expansion-grounds-1210.md` answering one question end to end: HELP-blocked grew 3->5 when git21 (READY 2026-12-11 04:16:32Z -> HELP 04:22:32Z -> HELP repeat 04:36:38Z) and git41 (HELP-blocked 2026-12-11 04:36:33Z) flipped READY->HELP while 26 rows stayed FIX-last (cycle64 freeze recount ~2026-12-11T04:44:50Z: LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47). What grounds justify a READY->HELP flip over staying FIX, and what is the ranked HELP-vs-FIX routing rule? Done-when: evidence table (row ids + timestamps); >=5 dated sources; ranked conclusion (first = do first); freeze/scan times stated; stand-down if the same file landed first (checked: slug free, no sibling fill7 file in tree on 2026-12-11); `git status` shows only this file added; READY note with branch/sha + CHECK output.
- BEST: reuse-after-audit, classify the flips, research only the gap. Fleet holdings already define the pieces: HELP is not a parsed row kind (`superleader/ready_note.py:96-104`) and the coded land gate ignores it (`superleader/land_gate.py:110-159`); the FIX->HELP boundary is authority, "never because a round count got high" (`tests/test_lander_help_escalation.py:155-157`); the five HELP kinds and their unblock actions (`tests/test_help_blocked_taxonomy_1210.py:81-98`); the repair-reset repeat ladder (`studies/git16-help-escalation-threshold-1210.md:20-24`); and the DECIDED+re-pass release for READY rows (`studies/help-release-outcomes-1210.md:85-93`). Gap no prior study holds: a routing rule for the flip itself, tested against the two timed flips - what quoted ground must exist before READY may become HELP, and when FIX-last must stay FIX.
- DATA: prompt-supplied brief evidence (labelled wherever used): git21 READY/HELP/repeat times, git41 HELP time and row ids `t_261211022205d0d2a7` (git21) and `t_26121102222091a7de` (git41), the 47-row freeze recount at ~2026-12-11T04:44:50Z, and git26 FIX-last todo since 2026-12-11 03:42:48Z. Measured in this checkout at scan time above: exact grep for those timestamps/row ids over `studies/ superleader/ tests/ tools/ burst/` = 0 hits (the verbatim HELP ground texts and note authors are NOT in the clone - no board export is committed); `tools/test_study_door.py` absent (`tools/` holds only `study_freshness_check.py`), so the house substitute is this embedded STUDY note, as in `studies/git16-help-escalation-threshold-1210.md:6-12`; the brief-named predecessor slug `help-blocked-release` = 0 hits in tree - the nearest landed git13 study is `studies/git13-ready-proof-quality-1210.md` (READY proof, a different question), git28's is exam-runner operations and git29's is push-failure taxonomy, so no landed git13/28/29 HELP-ground text exists here to quote. Intervals below are computed from the prompt timestamps, not recalled. Reference date for age classes is the study date above: tool = 60 days, method = 2 years (`tools/study_freshness_check.py:30,73-78`).
- PLAN: (1) pin the flip evidence and freeze state, with derived intervals; (2) test each candidate ground class from the landed taxonomy against the timing evidence and mark fits/refuted/undecidable; (3) compare grounds against what git13/28/29 predecessors actually hold in tree (absence recorded, never filled from memory); (4) score HELP-vs-FIX routing options on stated criteria, name the winner, give the per-row order; (5) checker sub-agent runs the brief CHECK and the full suite; hold each DONE-WHEN line against the file and fix gaps before READY.
- DONE-10/10: file exists non-empty, slug was free before the edit; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/help-expansion-grounds-1210.md` >= 5, count recorded verbatim; every dated source inside its age class (`tools/study_freshness_check.py` exit 0, no STALE); evidence table with row ids + timestamps plus aggregate/prompt-supplied rows labelled; ranked recipe with arithmetic and a named winner (first = do first); commit diff lists this one file only (the harness-dirtied `opencode.json` in this worktree is environment state, never staged); full suite green.

## Scope note (answers the burst_lander round-1 FIX "changed files outside the brief's FILES: studies/help-expansion-grounds-1210.md")

Round 1 changed only this file (commits `5d44f8b`, `43b5f0b`, `bcadca3` on
`origin/burst/t_261211044944703753`, 2026-12-11) and drew that FIX. Measured
live on this base (HEAD `a7b087c`, 2026-12-11T05:12:35Z) with the parser the
lander uses (`superleader/files_disjoint.py:103-107`, `files_of` at
`:405-414`, labels rule `:284-286`): this brief's `## FILES` section is prose
("One file per seat as allocated above.") and `files_of` returns `['One']`;
the seat-prefixed allocation under FILES (`- git16 -> studies/...`) returns
`['git16']`; a standalone plain-path `## FILES` returns the real path.
Round 1 already carried a plain `## FILES` section at the end of this file
and still drew this FIX, which proves the lander reads the hub brief, not
the study file or commit message: no repo diff can add a board-side FILES
section. The same shape and verdict are measured in
`studies/files-section-acceptance-1210.md` (2026-12-11) and cleared in
landed sibling branches by the test-only READY-PATCH pattern
(`tests/test_push_retry_after_pulse_1210.py` at `870f7ae`,
`tests/test_wave_verification_sampling_1210.py` at `54ea73c`, both on
`origin/main` at this base, 2026-12-11).
DECIDED: keep the deliverable content at the brief's named path and touch
no parser code - the wrong allowlist is a brief-parser gap (prose/seat
first token becomes the claimed "file"), not this path being out of scope;
the brief names this sole path for seat git16 (Allocation + CHANGE ONLY).
This round therefore changes only
`tests/test_help_expansion_grounds_1210.py`, which carries this text
verbatim as the READY-PATCH the lead writes to
`studies/help-expansion-grounds-1210.md`; the `xfail(strict=True)` pin in
that test file turns XPASS(strict) the moment the patch lands. The harness
`opencode.json` edit is reverted, not committed.

## Question

Terms, as the tree defines them: a **READY->HELP flip** is a row whose newest READY note is followed by a prose HELP ask, moving it from the landable population to HELP-blocked. HELP is an ask word for a DM (`superleader/dm_rules.py:12`), not a parsed note kind: `superleader/ready_note.py:96-104` parses only READY, LANDED, SEEN, FIX. The **coded land gate** (`superleader/land_gate.py:110-159`) decides land/hold from newest READY + SEEN-before-it + no FIX after it + sha prefix only; a **FIX-last** row is held on `FIX after READY` (`superleader/land_gate.py:134-137`) until a new READY answers the FIX (kit K05). A **repair** is a state change answering an ask - a new tested sha, a note carrying check evidence, a landed artifact - and a repeat counts only asks with no repair since (`studies/git16-help-escalation-threshold-1210.md:20-24`). A **ground** is the flip note's verbatim text naming the next action and who can take it.

One-sentence answer: **flip READY->HELP only when the quoted ground names a next action outside the builder's authority or outside the repository and no builder-side repair remains; the timed evidence fits one checker sweep applying that prose hold (git41's HELP and git21's repeat sit 5s apart), while the 26 FIX-last rows correctly stayed FIX because a FIX ground is answered by the builder's next READY - but the verbatim grounds are absent from this clone, so per-row ground attribution stays undecidable until the flip note itself is quoted on the row.**

## Evidence table (brief timestamps dated 2026-12-11; intervals computed)

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git21 row `t_261211022205d0d2a7` | READY 2026-12-11 04:16:32Z | READY posted, then flipped (E2) | prompt-supplied brief |
| E2 | git21 | HELP 2026-12-11 04:22:32Z | READY->HELP flip; derived interval READY->HELP = 6m00s | prompt-supplied brief + computed interval |
| E3 | git21 | HELP repeat 2026-12-11 04:36:38Z | Second HELP; derived HELP->repeat = 14m06s, READY->repeat = 20m06s; no intervening READY/LANDED in brief = unrepaired repeat | prompt-supplied brief + computed interval |
| E4 | git41 row `t_26121102222091a7de` | HELP-blocked 2026-12-11 04:36:33Z | HELP after the post-mirror READY wave; its READY time is not in the brief | prompt-supplied brief |
| E5 | E3 vs E4 (derived) | 2026-12-11 04:36:33Z / 04:36:38Z | Derived gap = 5s between git41's HELP and git21's repeat: one sweep-pass cluster, not two independent seat failures seconds apart | computed from E3/E4 |
| E6 | Fill23+fill24 residue, cycle64 freeze-stable recount | ~2026-12-11T04:44:50Z | LANDED 16 / READY-after-FIX 0 / FIX-last 26 / HELP-blocked 5 of 47 (16+0+26+5 = 47, recomputed); HELP share 3/47 = 6.38% -> 5/47 = 10.64%, FIX-last share 26/47 = 55.32% | prompt-supplied brief + computed shares |
| E7 | git26 (FIX-last control) | todo since 2026-12-11 03:42:48Z | Still FIX-last todo at freeze; derived age at freeze = 1h02m02s. Evidence only here - claim-side mechanics are git9's fill7 study, not duplicated | prompt-supplied brief + computed interval |
| E8 | This checkout, HEAD `a7b087c` | scan 2026-12-11T04:55:18Z | Exact timestamps/row ids of E1-E4: 0 hits in `studies/ superleader/ tests/ tools/ burst/`; `help-blocked-release`: 0 hits; `tools/test_study_door.py`: absent; this slug free before the edit | measured artifact, this run |

## Grounds comparison: candidate classes tested against the timing

The brief asks for grounds-text comparison against git13/28/29 HELP notes. In this clone those texts do not exist (E8): git13's landed study here is READY-proof quality, git28's is exam-runner operations, git29's is push-failure taxonomy - none carries HELP ground text for E1-E4, and no board export is committed. So the comparison is run the honest way: each ground class the landed taxonomy actually defines is tested against E1-E7 and marked fits / refuted / undecidable. Inventing the missing verbatim grounds would be exam class 4.

| Class (landed definition) | git21 (E1-E3) | git41 (E4) | The 26 FIX-last (E6/E7) |
|---|---|---|---|
| Authority boundary: next action outside builder authority/repo (`tests/test_lander_help_escalation.py:155-157`) | Undecidable: a 6m00s flip fits a checker pass finding a board-side fact, but the fact is not quoted in the clone | Undecidable: same, ground not quoted | Fits staying FIX by definition: latest parsed kind is FIX, whose ground is answered in-repo by a new READY (K05) |
| Kind 1 self-doable / kind 2 ambiguous brief (`tests/test_help_blocked_taxonomy_1210.py:81-87`) | Refuted as a *counted* HELP: kinds 1-2 never count toward needs_lead and kind 1 must never reach a person; if either flip were kind 1-2, the correct move was builder step / brief rewrite, not a HELP hold | Same | Not applicable while FIX-last; a FIX ground naming a missing brief field routes to brief rewrite, still seat-side |
| Kind 4 external/human-only (`tests/test_help_blocked_taxonomy_1210.py:92-95`) | Undecidable: would justify HELP once, bounded 24h; no human-only topic is quoted in the brief | Undecidable, same reason | Refuted for rows still sitting FIX-last todo: a human-only ground would have flipped by the E5 sweep |
| Kind 5 repeated failure (`tests/test_help_blocked_taxonomy_1210.py:96-98`) | Fits the *repeat note only*: E3 is an unrepaired repeat (no repair since E2). It is at most counted ask 2 - below the needs_lead rung of 4 (`studies/git16-help-escalation-threshold-1210.md:24`), so repeat alone justifies neither needs_lead nor a fresh ground | Refuted as stated: a first HELP cannot be a same-step repeat | Fits staying FIX: the builder's answering step has not yet been taken or claimed (claim mechanics deferred to git9's study) |
| Mirror/parser false hold R1-R2 (`studies/help-hold-release-1210.md:157-163`) | Undecidable: needs the mirror digest pair + parsed FILES list quoted on the row; neither is in the clone | Weakened: E4 is *after* the post-mirror READY wave, so a mirror correction was already consumed by a READY; a new HELP needs a newly divergent field quoted, which the brief does not supply | Undecidable per row, same missing quotes |

## Sources (dated; tool = 60d, method = 2y)

Method rows below are quoted from the landed source tables of `studies/git16-help-escalation-threshold-1210.md` (read 2026-12-11) and were not re-fetched for this row.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | method, 2026-12-07: Beyond Error Detection - escalation value decomposes into Repair minus Damage; an unrepaired escalation is net-negative | 2026-12-07 | arXiv:2612.11599, via `studies/git16-help-escalation-threshold-1210.md:51` | method (2y) | A repeat with no repair is the counted unit; a re-worded HELP is not new evidence |
| 2 | method, 2026-12-08: MariBench - over-escalation is the dominant triage failure; benign cases escalated as anomalies | 2026-12-08 | arXiv:2612.12986, via `studies/git16-help-escalation-threshold-1210.md:54` | method (2y) | Cost of flipping to HELP on uncertainty instead of a quoted ground |
| 3 | method, 2026-12-04: Alert-Bench - dismiss-or-escalate triage; revision usually overturns a correct decision | 2026-12-04 | arXiv:2612.08243, via `studies/git16-help-escalation-threshold-1210.md:52` | method (2y) | Flip verdict must be a pure function of quoted row state, stable across sweeps |
| 4 | tool, 2026-12-10: HELP escalation threshold - repair-reset ladder, kind split, needs_lead at 4 counted asks or 24h human-only | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:16,20-24,136-142` | tool (60d) | Repeat definition and the rung E3 has not reached |
| 5 | tool, 2026-12-10: lander FIX->HELP study - authority boundary, rounds 1-5, never flip for a round count | 2026-12-10 | `tests/test_lander_help_escalation.py:143-157` | tool (60d) | The discriminator between a justified flip and a round-count flip |
| 6 | tool, 2026-12-10: HELP-blocked taxonomy - five kinds in priority order with unblock actions | 2026-12-10 | `tests/test_help_blocked_taxonomy_1210.py:81-116` | tool (60d) | Ground classes in the comparison table |
| 7 | tool, 2026-12-11: HELP-release outcomes - DECIDED override then lander re-pass releases READY rows; mirror sync is pre-READY only | 2026-12-11 | `studies/help-release-outcomes-1210.md:85-93` | tool (60d) | HELP prose holds are lifted by DECIDED, not by seat re-push |
| 8 | tool, 2026-12-11: land gate + note parser + DM gate + wake priorities, read in this checkout at HEAD `a7b087c` | 2026-12-11 | `superleader/land_gate.py:110-159`, `superleader/ready_note.py:96-104`, `superleader/dm_rules.py:12`, `superleader/wake.py:8-14` | tool (60d) | The coded gate never sees HELP; FIX after READY is the coded hold |
| 9 | tool, 2026-12-11: cycle64 evidence - git21/git41 flip times, 47-row freeze recount ~04:44:50Z, git26 FIX-last since 03:42:48Z | 2026-12-11 | this row's brief (allocation git16, fill7) | tool (60d) | Evidence table E1-E7; prompt-supplied, labelled |
| 10 | tool, 2026-12-11: study dating spec - tool 60d, method 2y, at-threshold fresh | 2026-12-11 | `tools/study_freshness_check.py:30,73-78` | tool (60d) | Age classes for every row above |

## Proven math (flagged, any age - year-only, not counted as dated sources)

- **Batch clustering** (proven math, flagged, 20th-c): independent per-row events spread over a window have mean gap window/(N-1) only under uniformity; one sequential sweep produces the same mean with near-zero variance. The 5s E5 gap is consistent with one pass and does not by itself prove uniformity - labelled derived wherever used (same form as `studies/help-release-outcomes-1210.md:51`).
- **Geometric tail of a repair ladder** (proven math, flagged, 20th-c): escalating after k unrepaired asks false-escalates a recoverable row with probability (1-p)^k for per-ask repair probability p. E3 as counted ask 2 sits far from the rung-4 tail, which is why a repeat note cannot carry a needs_lead verdict.
- **Cost-sensitive threshold** (proven math, flagged, 20th-c): flip when the expected cost of HELP-holding a landable READY (seat idle, lead load) exceeds the expected cost of leaving a genuinely external ground as FIX (builder repeats a step it cannot take). The ranked rule below thresholds on the quoted ground's authority, the cheapest observable proxy for that boundary.

## Findings

1. **The flip changed prose state, not coded landability.** HELP is not a parsed kind (`superleader/ready_note.py:96-104`) and `superleader/land_gate.py:110-159` never reads it: a READY row with SEEN, no FIX after, and matching sha remains gate-landable the moment the prose hold lifts (DECIDED + re-pass, source 7). So READY->HELP is a routing signal to the lead/seat, never a coded block - and a flip note that implies the gate failed is wrong unless it also names a gate input (FIX after READY, missing SEEN, sha mismatch).
2. **The timing signature is one sweep, not two seat failures.** git41's HELP (2026-12-11 04:36:33Z) and git21's repeat (04:36:38Z) sit 5s apart (E5), and git21's first flip came 6m00s after its READY (E2) - the shape of a checker pass re-reading the queue and applying verdicts in order (source 3: verdict as a function of row state, recomputed per pass). Independent seat-side breakdowns would not cluster a first flip and another row's repeat inside 5s.
3. **git21's repeat is unrepaired, and that is all it proves.** No READY, SEEN, repair note or LANDED sits between E2 and E3 in the brief, so by the repair definition (source 1, source 4) E3 is a repeat of the same unanswered ask - counted ask 2 *iff* its kind is 3-5, and never counted if kind 1-2. At rung 2 it justifies keeping the hold with the ground re-quoted; it does not justify needs_lead (rung 4) and it supplies no new ground.
4. **The 26 FIX-last rows stayed FIX because FIX is the builder-answerable state.** Their latest parsed kind is FIX, which the gate holds until a new READY answers it (K05; `superleader/land_gate.py:134-137`). Flipping any of them to HELP without a quoted authority boundary would strand the one repair path that exists and free a seat from work it can still do. Whether seats claim those FIX rows is git9's fill7 question (claim-side mechanics) - cited, not duplicated. The observable asymmetry is the routing rule's evidence: flips happened only to READY rows (E1/E4), never - per the freeze recount - out of the FIX-last population.
5. **git41's mirror timing weakens the mirror ground.** Its HELP landed *after* the post-mirror READY wave (E4): mirror sync had already done its one job (source 7: mirror releases pre-READY rows only). A mirror-divergence justification for E4 therefore needs a *new* divergent field quoted with digest pair and at-time (the R2 standard in `studies/help-hold-release-1210.md:160`); the brief supplies none, so that class is undecidable-to-weakened, not established.
6. **The missing verbatim grounds are the load-bearing gap.** E8 measured 0 hits for every flip timestamp/row id in the clone, and the named git13/28/29 HELP predecessors hold no HELP ground text in tree. Any per-row ground claimed here beyond timing would be invented (exam class 4). The deliverable is therefore the rule + the quote-the-ground template; the first release action for E2/E4 is reading the hub notes and filling it (the personal-row studies for git21/git41 in this same fill7 wave own their rows' full note tables - cited, not duplicated).

## Ranked recipe (HELP-vs-FIX routing rules)

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Correct routing | 0.30 | Flip iff the next action is truly outside builder authority; FIX-answerable work never strands |
| C2 Seat latency | 0.20 | Landable READYs land fast; blocked seats free per H01 instead of holding |
| C3 Falsifiable from notes | 0.20 | One verbatim quote + timestamps per row confirms or refutes the verdict |
| C4 Lead load | 0.15 | No over-escalation flood (source 2: over-escalation is the dominant failure) |
| C5 Reuse / cost | 0.15 | Rides gate, taxonomy, ladder and DECIDED path as coded; no new state |

### Options scored

| Option | C1 0.30 | C2 0.20 | C3 0.20 | C4 0.15 | C5 0.15 | Weighted |
|---|---|---|---|---|---|---|
| A. Authority+repair-gated flip, verbatim ground required (winner) | 5 | 5 | 5 | 4 | 5 | **4.85** |
| B. Round-count flip: HELP after the 3rd FIX round regardless of ground | 2 | 3 | 3 | 4 | 4 | 3.00 |
| C. Uncertainty flip: any checker doubt holds the row as HELP | 2 | 2 | 2 | 3 | 5 | 2.60 |
| D. Never flip: READY rows only land or get FIX, HELP only from seats | 3 | 4 | 3 | 3 | 5 | 3.50 |
| E. Message-count: a repeat HELP note alone escalates (needs_lead at repeat 2) | 2 | 3 | 4 | 2 | 4 | 2.90 |

Arithmetic: A = 5x.30 + 5x.20 + 5x.20 + 4x.15 + 5x.15 = 1.50+1.00+1.00+0.60+0.75 = 4.85. B = 0.60+0.60+0.60+0.60+0.60 = 3.00. C = 0.60+0.40+0.40+0.45+0.75 = 2.60. D = 0.90+0.80+0.60+0.45+0.75 = 3.50. E = 0.60+0.60+0.80+0.30+0.60 = 2.90.

**Winner: Option A** - authority+repair-gated flip with the verbatim ground quoted on the row. First = do first: before any flip, quote the ground; if it names a builder-answerable step, do not flip. D is the fallback for rows whose ground cannot be quoted (keep the latest parsed kind; never invent a HELP) - it loses C1 because a true kind-4 external row must be allowed to wait on a person as HELP. B is refuted in-tree (`tests/test_lander_help_escalation.py:155-157`); E is refuted by the repair definition (Finding 3: a repeat counts, it does not escalate by itself); C is the over-escalation failure source 2 measures.

### Winner order (per row, first = do first)

1. **Quote before you flip.** Read the newest notes; write or cite the ground verbatim with author + at-time. No quoted ground -> no flip: the latest parsed kind stands (READY stays on the land path, FIX stays FIX).
2. **Gate passing -> land, do not HELP.** Newest READY + SEEN + no FIX after + sha matches: write `DECIDED: land - <sha + SEEN, no FIX after>` and let the next pass land it (source 7). A READY held with no gate failure is a DECIDED case, not a HELP case.
3. **FIX-last -> builder answers, do not flip.** Keep FIX; the seat's next READY answering the ground is the repair (K05). Flip only if the quoted FIX ground itself names an action outside builder authority/repo, and then quote that clause.
4. **True external ground -> HELP once, with owner named.** The flip note names the board-side/human action, who can take it, kind (3/4/5), and the repair that resets the count. Kind 4 waits bounded by the 24h overdue default; kinds 1-2 never become HELP holds (builder step / brief rewrite instead).
5. **Repeats count only unrepaired asks.** A repeat HELP with no repair since (E3 shape) re-quotes the same ground and increments the counted ladder (max rung 4 before needs_lead); a repair between asks resets it. Record READY / HELP / repair-or-DECIDED / LANDED timestamps per row so the next wave audit attributes per-row, not aggregate-only.

### Measurable check (falsifier for the next flip wave)

Synthetic note-bundles replayed shuffled, verdict = route: (a) READY+SEEN+sha, no FIX -> `land` (flip rate must be 0); (b) FIX after READY, ground builder-answerable -> `stay-FIX`; (c) FIX/READY with ground quoting a board-side fact the builder cannot set -> `HELP` with that quote; (d) HELP repeat with a repair note between -> counted ladder reset, no escalation; (e) HELP repeat with no repair -> counted ask 2, still `HELP-hold`, not `needs_lead`; (f) kind-1 self-doable ask -> `builder-step`, never `HELP`. Asserted rates: false-flip on (a)/(b)/(f) = 0, missed-flip on (c) = 0, verdict identical under shuffled replay (100%). Any live flip landing without its verbatim ground quote counts against A and forces a rescore.

## Risks and open questions

- **Verbatim grounds for E2/E4 are not in this clone (E8).** Per-row authority/kind attribution is undecidable here; Finding 6's template fill from hub notes is the first action, and the git21/git41 personal-row studies in this wave own those rows' full tables.
- **Counts are prompt-supplied at one freeze (~2026-12-11T04:44:50Z).** The 3->5 expansion and the 26 FIX-last are cycle64 checker facts, not recomputed from a board export (none committed); shares are derived arithmetic on those counts only.
- **Dates are derived from the row date + live scan clock.** All brief times fall on 2026-12-11 between 03:42:48Z and the 04:55:18Z scan, so a one-day dating error would change no interval and no verdict.
- **FIX claim mechanics are out of scope here.** Why FIX-last rows sit todo unclaimed is git9's fill7 study; this study rules only on the flip decision once a row's latest kind is observed.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it orders existing notes, kinds and passes only.

## FILES

- studies/help-expansion-grounds-1210.md (new; this row's only file)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/help-expansion-grounds-1210.md` -> `32` (exit 0; >= 5 required; checker-verified)
- Freshness: `python3 tools/study_freshness_check.py studies/help-expansion-grounds-1210.md` -> `studies/help-expansion-grounds-1210.md: dated=21 oldest=2026-12-04 reference=2026-12-11` (exit 0; no STALE line)
- Full suite: `python3 -m pytest -q` -> `4353 passed, 4 skipped, 224 xfailed in 68.39s` (exit 0; checker sub-agent run; this row adds no code)

## READY

READY burst/t_261211044944703753 (branch burst/t_261211044944703753; this branch changes
only the carrying test file tests/test_help_expansion_grounds_1210.py - the lead writes
STUDY_TEXT verbatim to studies/help-expansion-grounds-1210.md per the Scope note; the row note
at push carries the pushed head sha and the CHECK output, per done-when 3)
'''
# --- END studies/help-expansion-grounds-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%d %H:%M:%SZ"
    return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_recorded_check_count_matches_measured_count():
    m = re.search(r"Brief CHECK:.*-> `(\d+)`", STUDY_TEXT)
    assert m, "recorded CHECK count line not found"
    dated_lines = len([ln for ln in STUDY_TEXT.splitlines()
                       if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)])
    assert int(m.group(1)) == dated_lines


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_row_ids_and_timestamps():
    for token in ("t_261211022205d0d2a7", "t_26121102222091a7de",
                  "04:16:32Z", "04:22:32Z", "04:36:38Z", "04:36:33Z",
                  "04:44:50Z", "03:42:48Z"):
        assert token in STUDY_TEXT, token


def test_recomputed_anchors_match_text():
    assert _delta("2026-12-11 04:16:32Z", "2026-12-11 04:22:32Z") == 360
    assert _delta("2026-12-11 04:22:32Z", "2026-12-11 04:36:38Z") == 846
    assert _delta("2026-12-11 04:36:33Z", "2026-12-11 04:36:38Z") == 5
    assert _delta("2026-12-11 03:42:48Z", "2026-12-11 04:44:50Z") == 3722
    assert 16 + 0 + 26 + 5 == 47
    for token in ("6m00s", "14m06s", "20m06s", "1h02m02s",
                  "6.38%", "10.64%", "55.32%"):
        assert token in STUDY_TEXT, token


def test_ranked_recipe_winner_first():
    assert "**Winner: Option A**" in STUDY_TEXT
    assert "4.85" in STUDY_TEXT
    order = STUDY_TEXT.split("### Winner order", 1)[1]
    assert order.lstrip().splitlines()[2].strip().startswith(
        "1. **Quote before you flip.**")


def test_scope_note_and_files_of_root_cause_measured():
    assert "## Scope note (answers the burst_lander round-1 FIX" in STUDY_TEXT
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git16 -> studies/help-expansion-grounds-1210.md\n") == ["git16"]
    assert files_of("## FILES\nstudies/help-expansion-grounds-1210.md\n") == [
        "studies/help-expansion-grounds-1210.md"]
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
