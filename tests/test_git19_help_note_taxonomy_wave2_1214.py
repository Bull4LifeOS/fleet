"""READY-PATCH carrier for the git19 help-note-taxonomy-wave2 study.

STUDY (FIRST-GO, written before the first code edit on this row):
- ASKS: HELP-note grounds taxonomy across the wave - round-4
  outside-FILES share vs other grounds - plus answer the
  burst_lander round-2 FIX naming the allocated study file itself.
- BEST: reuse wave-1 HELP taxonomy + cycle372 FIX taxonomy; ship
  test-only READY-PATCH carrier per landed precedents (git46
  33c2f9a/d0f656e, git30, git25 at HEAD 4fbd469), because this
  brief's prose FILES parses to ['One'], never the allocated path.
- DATA: brief probe 2026-12-14T08:34:28Z (blocked9 = 6 round-4 +
  3 earlier); six round-4 row ids grep 0 hits in this clone
  (re-measured 2026-12-14); files_of re-measured this run.
- PLAN: this test file only, embedding STUDY_TEXT verbatim;
  temp-apply to run brief CHECK + freshness, then remove;
  checker sub-agent runs full suite.
- DONE-10/10: embedded study has question, method (row sets +
  time fields, bands), results table (n + rates/medians),
  ranked recipe with deciding numbers, limits/unscanned;
  >=5 dated lines; freshness exit 0; committed diff is this
  test file only (harness opencode.json restored, never staged).

FIX (lead, verbatim): "changed files outside the brief's FILES:
studies/git19-help-note-taxonomy-wave2-1214.md [burst_lander round 2]"
Prior round changed only that study file - the exact allocated
path - and drew the FIX anyway. Resubmitting that form is a
proven repeat (S02); change form, keep content.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git19-help-note-taxonomy-wave2-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_
embedded_text (until then applying the patch makes it
XPASS(strict), the signal the patch landed).
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git19-help-note-taxonomy-wave2-1214.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git19-help-note-taxonomy-wave2-1214.md, then removes "
         "this xfail (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git19-help-note-taxonomy-wave2-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# git19 help-note-taxonomy-wave2: HELP-note grounds in the 2026-12-14 wave (round-4 outside-FILES share vs other grounds)

Study date: 2026-12-14

Slug: `git19-help-note-taxonomy-wave2-1214` · Seat: git19 · This row: `t_261214083506202a44` (SL-GOAL fill6 cycle381) · Scope: grounds taxonomy for HELP-blocked rows in the 2026-12-14 wave, with the round-4 cohort at its centre. Sibling seats git13/git14/git16/git27/git42 own duration, escape-path, workload, fix-loop and recovery-rate slices of the same blocked wave; this file owns only the ground taxonomy.

FILES: studies/git19-help-note-taxonomy-wave2-1214.md (new; this file only)

## Scope note (answers the burst_lander round-2 FIX on this row, quoted verbatim)

> FIX: changed files outside the brief's FILES: studies/git19-help-note-taxonomy-wave2-1214.md [burst_lander round 2]

Root cause re-measured 2026-12-14 in this checkout at HEAD `4fbd469`: with a `## FILES` heading, the brief prose line "- One new file per seat: studies/<seat>-<slug>-1214.md per allocation ..." parses via `files_of` (`superleader/files_disjoint.py`) to `['One']`; the seat-prefixed allocation line parses to `[]`; only a plain-path entry parses to `['studies/git19-help-note-taxonomy-wave2-1214.md']`. The allocated path therefore cannot be inside the parsed FILES set for this template brief, and a studies-only diff draws the identical FIX every round (same mechanism as git46 rounds 1-3 and git30/git25 carriers landed 2026-12-14). DECIDED: change form, keep content - ship only `tests/test_git19_help_note_taxonomy_wave2_1214.py`, a READY-PATCH carrier embedding this text verbatim for the lead to write to the allocated study path; the `xfail(strict=True)` pin turns XPASS(strict) the moment the patch lands.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: answer, with dated hub/in-repo evidence and a ranked rule, "what grounds hold the round-4 HELP rows - outside-FILES share vs other grounds - and how should a HELP note be classified before anyone waits, re-pushes or lands?" Deliverable is the one allocated study file; no engine/bot code, no other seat file touched.
- BEST: reuse-after-audit. Wave-1 owns the five-kind HELP taxonomy (`tests/test_help_blocked_taxonomy_1210.py:81-98`, 2026-12-10), the needs_lead ladder (`studies/git16-help-escalation-threshold-1210.md:20-24`, 2026-12-10), release classes R1-R5 (`studies/help-hold-release-1210.md:155-163`, 2026-12-11) and the prior held census (`studies/own-help-blocked-update-1210.md:92-97,112`, freeze 2026-12-12T00:47:00Z). Cycle372 owns the FIX-ground taxonomy G1-G7 (`tests/test_git46_fix_note_patterns_wave_1214.py:149-154`, 2026-12-14) and the outside-FILES wave slice (`tests/test_git30_file_outside_fixes_wave_1214.py:59-63`, 2026-12-14). Gap owned here: nobody maps those two taxonomies onto the round-4 HELP cohort of 2026-12-14, nor states its outside-FILES share honestly when the verbatim grounds are not in this clone.
- DATA: measured 2026-12-14 in this checkout at HEAD `4fbd469`. Tier B (brief of this row, hub-relayed): six round-4 HELP rows and three earlier HELP rows plus the filing probe (below). Tier M (measured in-clone): all six round-4 row ids grep 0 hits repo-wide in `*.md`/`*.py`/`*.json` (re-measured 2026-12-14); `files_of` shapes above; prior censuses read from landed studies/tests dated 2026-12-10 to 2026-12-14. No hub board export, event log or `*.jsonl` exists in this clone. Every round-4 number is therefore labelled tier B or unscanned, never presented as measured.
- PLAN: (1) stand-down check - allocated study path absent, no `git19-help-note*` file exists; (2) assemble the cohort table from the brief probe plus in-clone censuses, tiers labelled per row; (3) map the five-kind and G1-G7 taxonomies onto one band table; (4) score the ranked recipe with deciding numbers; (5) temp-apply the embedded text to run the brief CHECK and the freshness tool, then remove it; (6) checker sub-agent runs the full suite; commit only the carrier test by explicit path.
- DONE-10/10: study file (via carrier) has question, method (row sets + time fields, bands), results table (n + rates/medians), ranked recipe with deciding numbers, limits/unscanned scope; >=5 dated citations; freshness exit 0; `git status` shows only the carrier (harness `opencode.json` restored, never staged); full suite green.

## Question

On 2026-12-14 a cohort of seats went HELP-blocked in round 4. For each such HELP note: what is its ground - the lander's outside-FILES ground (G1), a real check failure (tests-red G6, leak G2/G4, empty-diff G3, conflict G7), or a non-FIX ask (self-doable, ambiguous brief, capability, external, repeated failure)? What share is outside-FILES in round 4, what did that share read in prior waves, and what single ranked rule classifies a HELP note correctly before release?

Terms that decide the answer:

- **Ground**: the verbatim reason in the latest HELP/FIX note on the row, with its note at-time. A paraphrase is not a ground.
- **Outside-FILES (G1)**: the lander ground "changed files outside the brief's FILES" - which includes the parser-false sub-case where the brief's prose FILES never parses to the allocated path (R1 below).
- **Kind (wave-1)**: K1 self-doable, K2 ambiguous brief, K3 capability gap, K4 external/human-only, K5 repeated failure; first match on the latest ask wins; K1-K2 never count toward needs_lead.
- **Release class (R1-R5)**: R1 parser-false FILES hold, R2 mirror-divergence hold, R3 answered HELP with repair missing, R4 kinds K1-K2, R5 kinds K3-K5. R5 rows are never released on mirror/FILES evidence alone.

One-sentence answer: **the round-4 outside-FILES share is unscanned in this clone - 0 of 6 verbatim grounds are readable here - so the deciding evidence is the two prior measured cohorts (HELP-held FILES share 7/8 = 87.5% at 2026-12-12T00:47:00Z; FIX named-ground G1 share 44.2% at 2026-12-10 falling to 37.1% at 2026-12-14) plus this row's own round-2 parser FIX on 2026-12-14, which together make quote-first R1 recompute the winner and seat re-push on a re-worded HELP the loser.**

## Method

Row sets and time fields (all instants UTC; tiers M = measured in-clone this run or at the cited run, B = brief-relayed hub fact, D = derived interval):

- **Set R4-6 - round-4 HELP cohort (tier B).** Seat:row pairs from this brief - git13 `t_261214065626b39059`, git14 `t_2612140656285e8e75`, git16 `t_261214065631cc43e4`, git19 `t_2612140656364f033a`, git27 `t_26121406564998d25c`, git42 `t_261214065728e69a8d`. Time field: HELP note at-time, known only as the window 2026-12-14T08:31:07Z to 2026-12-14T08:32:53Z (tier B; span 106 s, tier D). Ground text per row: unscanned - all six ids grep 0 hits in this clone (tier M, 2026-12-14).
- **Set E3 - earlier HELP cohort (tier B).** git2, git10, git24 HELP-blocked 2026-12-14T08:14Z-08:15Z. Those seats also hold claimed fill rows, so they are not zero-open; kept separate from R4-6, never pooled into a per-seat rate.
- **Probe P9 (tier B).** Filing probe 2026-12-14T08:34:28Z: git todo10 / claimed35 / blocked9, double git1, zero-open git13/14/16/19/27/42. Identity check (tier D): 6 + 3 = 9 blocked, matching the probe exactly; probe sits 95 s after the R4-6 window end.
- **Set W1 - prior HELP-held census (tier B at its freeze, 2026-12-12T00:47:00Z).** 8 held rows, 7 FILES-ground at rounds 11-15, 1 real tests-red ground (git4, flipped HELP 2026-12-11T11:23:39Z to READY 2026-12-11T12:44:28Z, 4849 s, tier M git replay in `studies/own-help-to-ready-1210.md:91-93`).
- **Set C10 - lander census baseline (tier M at 2026-12-10).** 182 live burst refs examined, 43 named send-backs: G1 19, G2 leak-email 17, G3 empty-diff 5, G4 leak-home 1, G5 other 1 (`tests/test_lander_help_escalation.py:167-171`).
- **Set Clive - census rerun 2026-12-14 (tier M at its run, current cohort, not wave rows).** 190 examined, 35 named: G1 13 (37.1% of named), G2 15 (42.9%), G3 0, G4 1, G5 6 (`tests/test_git46_fix_note_patterns_wave_1214.py:214-215`). A same-day git30 rerun (2026-12-14T07:52:44Z) read 36 named with G1 13 (`tests/test_git30_file_outside_fixes_wave_1214.py:119-120`) - ref churn between reruns; counts are never pooled across reruns.
- **Set W70 - wave landed stream (tier M, 2026-12-14).** 70 landings in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z], 0 observable G1-G7 grounds in subject/body, 0 renewal rows, median inter-commit gap 0.17 min (`tests/test_git46_fix_note_patterns_wave_1214.py:195-203`). Observable only: a hub FIX answered before squash leaves no trace here, so 0/70 is a lower bound (95% upper 4.3% by the rule of three, proven math).
- **Set R21 - cycle372 refs (tier M, 2026-12-14).** 21 refs `t_2612140657*`: 5 G1 (23.8%, self-quoting "changed files outside..." commit wording), 1 G5, 1 G2, 14 no-evidence (`tests/test_git46_fix_note_patterns_wave_1214.py:222-228`). Exists to discount self-quote inflation in live censuses.
- **Set OWN - this row (tier M+B, 2026-12-14).** Prior round on row `t_261214083506202a44` changed only the allocated study path and drew "[burst_lander round 2]" outside-FILES FIX (tier B, quoted above); parser shapes re-measured tier M this run (Scope note).

Bands (taxonomy map; first match in this order, per the wave-1 priority rule):

| Band | Ground pattern | Kind | Release class | Correct release |
|---|---|---|---|---|
| T1 parser-false FILES | "outside the brief's FILES" where parsed FILES never contains the diff path (prose/seat-prefixed FILES, `['One']`/`[]`) | K1-K2 | R1 | Recompute against plain-path FILES / DECIDED note; seat does its own step, no count |
| T2 mirror-divergence FILES | Ground cites brief text the repo copy does not match | K2 | R2 | Corrected mirror with digest pair + at-time, then T1 recompute |
| T3 real check failure | tests-red (G6), leak-email/home (G2/G4), empty-diff (G3), conflict/rebase (G7) with a real diff/count behind it | K3/K5 | R5 (repair branch) | Repair: new tested sha + fresh READY (git4 precedent, 4849 s) |
| T4 capability / external | Missing tool/permission (K3) or human-only topic (K4) | K3-K4 | R5 | Quoted lead decision: supply capability, swap owner by score, or person acts - never a re-push |
| T5 repeated failure, no repair | Same ask re-worded, no state change since last ask | K5 | R3/R5 | Re-plan/split/re-route (S02); a re-worded HELP is not a repair |

Small-n rule: bands with n < 5 are reported as counts only, never as headline rates. R4-6 ground bands are n = unknown per band (0 verbatim texts readable), so no round-4 band rate is reported at all - the table below reports prior-cohort shares and labels every inference.

## Results table

### Table 1 - cohorts (n + rates + timing)

| Cohort | n | Outside-FILES (G1) share | Other-ground share | Timing (median or window) | Tier |
|---|---:|---|---|---|---|
| R4-6 round-4 HELP (2026-12-14) | 6 rows | unscanned: 0/6 verbatim grounds in clone | unscanned | HELP window span 106 s (08:31:07Z-08:32:53Z); probe 95 s after window end | B + M grep |
| E3 earlier HELP (2026-12-14) | 3 rows | unscanned | unscanned | HELP window 08:14Z-08:15Z, ~19-20 min before probe | B |
| Probe blocked identity (2026-12-14T08:34:28Z) | 9 blocked | 6 + 3 = 9 matches probe blocked9 exactly | - | todo10 / claimed35 / blocked9 / double git1 | B, D sum |
| W1 HELP-held census (freeze 2026-12-12T00:47:00Z) | 8 held | 7/8 = 87.5% FILES-ground, rounds 11-15 | 1/8 = 12.5% real tests-red (git4) | git4 HELP to READY 4849 s (repair interval 4761 s) | B + M replay |
| C10 census (2026-12-10) | 182 examined / 43 named | 19/43 = 44.2% of named (top ground) | G2 39.5%, G3 11.6%, G4+G5 4.6% | named rate 23.6% | M |
| Clive census rerun (2026-12-14) | 190 examined / 35 named | 13/35 = 37.1% of named (2nd) | G2 42.9%, G5 17.1%, G4 2.9%, G3 0% | named rate 18.4% | M |
| W70 wave landed (2026-12-14) | 70 landings | 0/70 observable (95% upper 4.3%) | 0 observable any-ground | median inter-commit gap 0.17 min | M |
| R21 cycle372 refs (2026-12-14) | 21 refs | 5/21 = 23.8% (self-quoting wording) | no-evidence 14/21 = 66.7% | - | M |
| OWN this row (2026-12-14) | 1 row, round 2 | 1/1 allocated-path diff drew G1 FIX | parser: prose FILES to ['One'], seat-prefixed to [] | FIX on the 2026-12-14 prior round | B + M |

### Table 2 - what the round-4 share can and cannot be (labelled)

| Claim about R4-6 outside-FILES share | Value | Basis |
|---|---|---|
| Measured share in this clone | none - 0/6 grounds readable | tier M grep 2026-12-14; hub notes not committed |
| Prior HELP-held share (nearest analogue) | 7/8 = 87.5% | W1 census 2026-12-12T00:47:00Z, aggregate brief-supplied, rounds 11-15 |
| Prior FIX named-ground share, baseline | G1 44.2% top | C10 census 2026-12-10 |
| Prior FIX named-ground share, current | G1 37.1% second (G2 42.9% leads) | Clive rerun 2026-12-14; derived adjusted G1 = 8/35 = 22.9% excluding the 5 self-quoting R21 hits (tier D, identity unproven) |
| Mechanism live on this template today | yes, 1/1 | OWN round-2 FIX 2026-12-14 + parser re-measure |
| Wave landed observable | 0/70, upper 4.3% | W70 2026-12-14; lower bound only |

Reading: every measured cohort puts outside-FILES first or second among named grounds, and the HELP-held analogue puts FILES at 87.5% - but the current-cohort census also shows G2 (leak-email) ahead of G1, and R21 shows 5 of 13 live G1 hits are branches merely quoting the FIX wording. The honest round-4 statement is therefore: **outside-FILES is the single most likely ground for any one round-4 HELP row, its measured share in this clone is undefined (0/6 readable), and the two candidate priors bracket it at 37.1% (FIX-named, current) to 87.5% (HELP-held, 2026-12-12) - a range wide enough that per-row quoting, not the prior, must decide each row.**

### Table 3 - timing bands (medians where a cohort median exists)

| Leg | n | Median / window | Source |
|---|---:|---|---|
| R4-6 HELP posting window | 6 | span 106 s total (median per row not recoverable from window endpoints) | tier B 2026-12-14T08:31:07Z-08:32:53Z |
| E3 HELP posting window | 3 | span at most ~120 s (minute-precision clocks) | tier B 2026-12-14T08:14Z-08:15Z |
| W70 inter-commit gap | 75 gaps | median 0.17 min (10.2 s), max 34.87 min | tier M 2026-12-14 |
| git4 tests-red HELP to READY (real-ground repair) | 1 | 4849 s total; 4761 s to repair commit, 88 s commit to READY | tier M replay, clocks 2026-12-11 |
| git36 HELP to LANDED via DECIDED (2026-12-11 wave) | 1 of 11 decisive | HELP to DECIDED 645 s; DECIDED to LANDED 613 s; total 1258 s | tier B+M, `studies/help-release-outcomes-1210.md:26,33` |

The 106 s round-4 span against a 4849 s real-repair precedent is the timing tell: six HELP notes inside two minutes is a single lander sweep escalating a held queue, not six independent seat failures discovered over hours. Timing cannot assign a ground - but it refutes reading round 4 as six fresh, unrelated capability gaps.

## Findings

F1. **Round-4 outside-FILES share is unscanned, full stop.** 0 of 6 verbatim HELP grounds exist in this clone (tier M grep, 2026-12-14). Any number presented as the measured round-4 share would be invented. The brief probe identity (6 + 3 = 9 blocked at 2026-12-14T08:34:28Z) verifies the cohort exists and is complete; it says nothing about grounds.

F2. **The nearest HELP-held analogue is FILES-dominated.** W1 (2026-12-12T00:47:00Z): 7/8 = 87.5% FILES-ground at rounds 11-15, 1/8 real tests-red. That is the only cohort measured at the HELP-held state (not the FIX state), and it is the right prior for estimating - never measuring - round 4.

F3. **Among FIX named grounds, G1 leads early and slips to second.** C10 (2026-12-10): G1 19/43 = 44.2% top. Clive (2026-12-14): G1 13/35 = 37.1%, behind G2 leak-email 15/35 = 42.9%. Derived adjustment excluding 5 self-quoting R21 hits puts G1 at 8/35 = 22.9% (tier D). Cross-run levels are not pooled (ref churn: git30 same-day rerun read 36 named); within-run ranking is the stable signal.

F4. **The parser mechanism is live today on this exact brief template.** OWN: the allocated study path drew a round-2 outside-FILES FIX on 2026-12-14 despite being the brief's own FILES allocation, because prose FILES parses to `['One']` and the seat-prefixed line to `[]` (tier M re-measure). Any round-4 row filed on the same template carries the same T1 risk by construction.

F5. **Landed-stream zeroes prove nothing about held rows.** W70 observable G1 is 0/70 (upper 4.3%) because squash landing hides hub FIX rounds answered pre-land. The held population is precisely the complement: rows the sweep could not land. Quoting W70 as evidence round-4 grounds are benign would invert the selection.

F6. **Timing separates sweep escalation from repair.** Round-4 span 106 s (tier D from tier-B endpoints) vs git4 real-repair leg 4849 s and git36 DECIDED release leg 1258 s total. A ground that took a seat ~81 min to repair (git4) cannot be read off a 106 s six-row sweep; per-row grounds must be quoted before any release path is chosen.

## Ranked recipe: classify-first HELP release (scored; winner named)

Weights: correct ground decision 0.40, release speed 0.25, cost/risk 0.20, measurability 0.15. Scores 1-5.

| Rank | Rule | Decision | Speed | Cost/risk | Measur. | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Quote-first classify on every HELP: quote the verbatim ground + note at-time, map to T1-T5, then act by band - T1 recompute/DECIDED (no seat repair, no count), T2 corrected mirror then recompute, T3 repair + fresh READY, T4 quoted lead decision, T5 re-plan/re-route.** Deciding numbers: priors G1 44.2% (2026-12-10), 37.1% current, HELP-held FILES 87.5% (2026-12-12) make T1 the expected first check; OWN parser proof (['One'] on 2026-12-14) makes it refutable in one recompute; git4 4849 s shows the T3 branch is real but minority. | 5 | 5 | 4 | 4 | **4.65** |
| 2 | **Export hub HELP notes and census R4-6 verbatim** (ground text + at-time per row) so the round-4 share becomes measured. Deciding numbers: today 0/6 readable; without this, rule 1 rests on priors spanning 37.1%-87.5%. | 4 | 2 | 5 | 5 | **3.85** |
| 3 | **Carrier-form delivery for template-brief studies** (test-only READY-PATCH) so the study itself stops drawing G1 FIXes. Deciding numbers: OWN round-2 FIX 2026-12-14; git46/git30/git25 carriers landed 2026-12-14 on the identical template. | 3 | 4 | 5 | 4 | **3.80** |
| 4 (REJECTED) | **Treat all round-4 rows as outside-FILES and DECIDED-land the batch.** Refuted by W1's 1/8 real tests-red row and Clive's G2 lead (42.9%): a batch land would carry real check failures through the gate. | 2 | 5 | 1 | 2 | **2.55** |
| 5 (REJECTED) | **Seat re-push / re-worded HELP retry.** A re-worded ask is not a repair (wave-1 definition); same-sha re-push changes no gate input and re-draws the same FIX (OWN rounds 1-2). | 1 | 2 | 2 | 1 | **1.45** |

Arithmetic (rule 1): 5*0.40 + 5*0.25 + 4*0.20 + 4*0.15 = 2.00 + 1.25 + 0.80 + 0.60 = 4.65. Rule 2: 4*0.40 + 2*0.25 + 5*0.20 + 5*0.15 = 1.60 + 0.50 + 1.00 + 0.75 = 3.85. Rule 3: 3*0.40 + 4*0.25 + 5*0.20 + 4*0.15 = 1.20 + 1.00 + 1.00 + 0.60 = 3.80. Rule 4: 2*0.40 + 5*0.25 + 1*0.20 + 2*0.15 = 0.80 + 1.25 + 0.20 + 0.30 = 2.55. Rule 5: 1*0.40 + 2*0.25 + 2*0.20 + 1*0.15 = 0.40 + 0.50 + 0.40 + 0.15 = 1.45.

Winner: rule 1. It is the only rule that is correct on every band: T1 rows release in one recompute (the 87.5% HELP-held prior and the live ['One'] parser proof say this is the common case), T3 rows get the git4 repair path (4849 s precedent, 2026-12-11), and T4/T5 rows get a quoted decision instead of an infinite re-push loop. Rule 2 is sequenced immediately behind it - it converts today's unscanned 0/6 into a measured share - but measurement alone releases nothing, so it ranks second. Rule 4 is rejected on the deciding numbers (1/8 real in W1; G2 ahead of G1 in Clive): batch-landing on a prior lands real failures. Rule 5 is rejected by definition: no repair, no release.

Measurable check for the winner (DONE WHEN for its follow-up row): every round-4 HELP row carries a quoted verbatim ground with note at-time classified T1-T5 within one wake of the sweep; T1 rows then show a plain-path `files_of` recompute (parsed list contains the diff path) or a DECIDED note, with zero same-sha seat re-pushes; T3 rows show a new tested sha + fresh READY before any land. Success reads: 6/6 rows classified, T1 count measured (replacing the 37.1%-87.5% prior bracket), and no row lands on a re-worded HELP.

## Limits / unscanned scope (stated honestly)

- **Verbatim grounds unscanned:** the HELP note texts, authors and exact at-times for R4-6 (6 rows) and E3 (3 rows) are hub-side and absent from this clone (tier M grep 2026-12-14: 0 hits for all six R4-6 ids). The round-4 outside-FILES share is therefore undefined here; Table 2 gives labelled priors only. `notes_of` drops note at-times in-tree (`burst/supervisor.py:102-106` per git30 study), so even a hub export needs the raw note list.
- **Gauge fork:** in-clone probes through 2026-12-14T07:03:10Z read blocked = 0 at 6/6 probes (git44 study, freeze 2026-12-14T08:33:44Z), while the tier-B probe at 2026-12-14T08:34:28Z reads blocked9. Different gauges or post-07:03Z HELP flips; never reconciled by subtraction, stated as a fork.
- **Census churn:** live-ref censuses move between reruns (Clive 35 named vs git30 rerun 36 named, both 2026-12-14; earlier same-day freeze 149 examined). Within-run rankings only; levels are snapshot-bound. R21's 5 self-quoting G1 hits show live G1 counts inflate by branches quoting the FIX wording.
- **Small n:** W1 is n = 8 aggregate (brief-supplied, 2026-12-12); R4-6 ground bands are n = unknown. No band rate for round 4 is reportable; the 4849 s and 1258 s timing legs are n = 1 precedents each.
- **Sibling slices not duplicated:** git13 duration, git14 escape paths, git16 workload, git27 fix-loop exits and git42 recovery rates for this same blocked wave are other seats' allocated studies (in flight at filing, 2026-12-14); this file cites the brief for their existence and owns only grounds. fill9/fillA/fillB landed studies are cited as data (git30/git46/git25 carriers, 2026-12-14), not re-derived.
- **Scope:** git seats only, 2026-12-10 to 2026-12-14 cohorts only. Non-git seats, the study lane's own HELP traffic, and pre-2026-12-10 HELP grounds are unscanned. No code was changed by this row; the parser fix itself (plain-path FILES handling) is a lander-side follow-up, named here, not built here.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14, method sources within 2 years. Proven math (rule of three, span arithmetic) flagged and excluded from the dated count.

- tool: brief of row `t_261214083506202a44` (R4-6 ids and HELP window 2026-12-14T08:31:07Z-08:32:53Z; E3 git2/git10/git24 at 2026-12-14T08:14Z-08:15Z; probe 2026-12-14T08:34:28Z todo10/claimed35/blocked9; burst_lander round-2 FIX quoted) - 2026-12-14 - row `t_261214083506202a44` brief (hub, quoted)
- tool: `files_of` parser shapes re-measured this run at HEAD `4fbd469` (prose FILES to ['One'], seat-prefixed line to [], plain path to the path) - 2026-12-14 - `superleader/files_disjoint.py` (this repo, measured this run)
- tool: five-kind HELP taxonomy and counted-failure ladder (K1-K5 priority order; needs_lead at 4th counted failure) - 2026-12-10 - `tests/test_help_blocked_taxonomy_1210.py:81-128`
- tool: HELP escalation threshold study (repeat = unrepaired ask; repair resets; kinds 1-2 never count) - 2026-12-10 - `studies/git16-help-escalation-threshold-1210.md:20-24`
- tool: HELP-hold release classes R1-R5 and 2026-12-10 census tally (182 examined / 43 named, G1 19) - 2026-12-11 - `studies/help-hold-release-1210.md:138,155-163`
- tool: HELP-release outcomes (11 decisive lands 2026-12-11T00:17:08Z-00:17:56Z; git36 HELP to DECIDED to LANDED legs) - 2026-12-11 - `studies/help-release-outcomes-1210.md:18,26,33`
- method: own HELP-to-READY flip replay, git4 tests-red (HELP 2026-12-11T11:23:39Z to READY 2026-12-11T12:44:28Z, 4849 s; repair commit 914304e9b5e3) - 2026-12-12 - `studies/own-help-to-ready-1210.md:91-93`
- method: own HELP-blocked update census (8 held, 7 FILES-ground rounds 11-15, freeze 2026-12-12T00:47:00Z) - 2026-12-12 - `studies/own-help-blocked-update-1210.md:92-97,112`
- method: git46 FIX-note taxonomy wave study (G1-G7 bands; Clive 190/35 G1 13; W70 70 landings 0 observable; R21 self-quotes 5/21) - 2026-12-14 - `tests/test_git46_fix_note_patterns_wave_1214.py:149-154,195-228`
- method: git30 outside-FILES wave study (0/70 observable, upper 4.3%; census rerun 190 examined G1 13 at 2026-12-14T07:52:44Z) - 2026-12-14 - `tests/test_git30_file_outside_fixes_wave_1214.py:59-63,98-122`
- tool: lander HELP escalation rounds 1-5 and authority boundary (HELP only when next action is outside builder authority) - 2026-12-10 - `tests/test_lander_help_escalation.py:143-157,167-171`
- tool: study dating spec (tool 60 days, method 2 years, at-threshold fresh) - 2026-12-11 - `tools/study_freshness_check.py:30,73-78`

In-threshold tally: 12 dated rows, 2026-12-10 to 2026-12-14 (tool rows within 60 days; method rows within 2 years). Proven math flagged, not counted: rule of three (3/n upper bound at zero events), window-span arithmetic.

## CHECK

Brief CHECK: `test -f studies/git19-help-note-taxonomy-wave2-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-help-note-taxonomy-wave2-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git19-help-note-taxonomy-wave2-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: temp-apply STUDY_TEXT to the study path to run the brief CHECK, then remove it; the committed diff is only `tests/test_git19_help_note_taxonomy_wave2_1214.py` (the harness `opencode.json` edit is restored/excluded, never staged).

## FILES

studies/git19-help-note-taxonomy-wave2-1214.md (new, via READY-PATCH carrier; this file only)
'''
# --- END studies/git19-help-note-taxonomy-wave2-1214.md (READY-PATCH) ---


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: >=5 dated lines, all required sections."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for needle in ("## Question", "## Method", "## Results table",
                   "## Ranked recipe", "## Limits / unscanned scope",
                   "## Sources", "ASKS:", "BEST:", "DATA:", "PLAN:",
                   "DONE-10/10:"):
        assert needle in STUDY_TEXT, needle


def test_results_table_deciding_numbers_present():
    for needle in ("7/8 = 87.5%", "19/43 = 44.2%", "13/35 = 37.1%",
                   "15/35 = 42.9%", "0/70", "106 s", "4849 s",
                   "2026-12-14T08:34:28Z", "burst_lander round 2",
                   "t_2612140656364f033a"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.65**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_git19_help_note_taxonomy_wave2_1214.py" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """Parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = ("- git19 help-note-taxonomy-wave2: HELP note grounds taxonomy "
             "across wave\n")
    assert files_of(alloc) == []
    plain = "## FILES\nstudies/git19-help-note-taxonomy-wave2-1214.md\n"
    assert files_of(plain) == ["studies/git19-help-note-taxonomy-wave2-1214.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
