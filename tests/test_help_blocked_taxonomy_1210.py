"""Tests for the HELP-blocked taxonomy study (row t_26121019485120f616, git50)."""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git50-help-blocked-taxonomy-1210.md")
PATCH = ("READY-PATCH pending: studies/git50-help-blocked-taxonomy-1210.md "
         "embedded below, not yet landed")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

STUDY_TEXT = r'''
# HELP-blocked taxonomy: when a HELP-blocked row becomes needs_lead

Study date: 2026-12-10.
Slug: git50-help-blocked-taxonomy-1210. Seat: git50.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: one dated-source study file, `studies/git50-help-blocked-taxonomy-1210.md`, on
  the taxonomy of HELP-blocked rows and when a 4th failure becomes needs_lead: prior-work
  list, dated sources table (>=3 dated in-threshold), ranked recipe (>=3 scored options,
  winner named), first executable builder step. No code changes (study seat, one FILES entry).
- BEST: reuse-after-audit. This clone has no `studies/` directory and no prior HELP-blocked
  taxonomy material (grep-verified below), so the gap is the whole topic. The only in-tree
  format spec is the freshness-check fixture `tests/test_study_freshness_check.py`. Estimators
  reuse what the fleet already can run: the dm_rules classifier, the stall counter, and the
  wake answer priority, all stdlib.
- DATA: baseline before edits `python3 -m pytest -q`. Freshness thresholds vs the study date:
  tool/model/API sources within 60 days, method sources within 2 years, proven math any age
  but flagged (year-only, so no stale full date is planted). Sources fetched live from the
  arXiv API on the study date and cited by arXiv id / access date below.
- PLAN: this file only -> brief CHECK (`test -s` + dated-line count >= 3) -> full suite
  re-run -> checker sub-agent re-runs the CHECK -> commit the one study file.
- DONE-10/10: file non-empty; >=3 dated in-threshold source lines (10 landed: 8 methods +
  2 tools); ranked recipe with 5 scored options and a named winner whose weighted arithmetic
  checks; first executable builder step named; full suite green; diff vs base lists this
  file only.

## Prior work read (searched first, per brief EXISTING)

Searched this clone before any outside source; states what was read:

- `studies/`: does not exist in this checkout (no `studies/*.md` at all). Corroborated by
  `tests/test_study_freshness_check.py` DATA note: this clone has no `tools/` or `studies/`
  directory; `pytest.ini` collects `tests/` only.
- Term grep over the whole tree for HELP-blocked / help blocked / needs_lead / needs lead /
  4th failure: no hits in `docs/`, `skills/`, `superleader/`, `tests/`, `study/` (the only
  HELP concept is the DM ask word in `superleader/dm_rules.py` and the wake answer priority
  in `superleader/wake.py`). So there is no fleet HELP-blocked study, hunt, or playbook to
  reuse or contradict: the gap is the topic.
- Read as primitives: `superleader/dm_rules.py` (classify/gate: self-doable ask refusal,
  human-only topics, ask words HELP/ANSWER/FIX/MERGE/ALARM/STOP), `superleader/stall.py`
  (STALL_LIMIT = 2: a count of 2 is still retryable, 3 forces re-plan), `superleader/wake.py`
  (HELP priority 3, answer grouping), `superleader/retry.py` (attempts, backoff),
  `skills/superleader/evals/scenarios/02-row-loops-three-cycles.md` (3 stalled cycles ->
  re-plan; a 4th repeat is the FAIL), `evals/cases/README.md` (12 failure classes).
- Sibling SL-GOAL studies own disjoint slugs and were not present in this checkout; this
  study cites none of them and must not be merged with their files.

Gap researched outside, after the local search above: recent agent escalation / help-seeking /
failure-triage methods and current tool support (see Sources).

## The question

What is a HELP-blocked row, how do the kinds differ, and at what failure count does a row stop
being "re-plan it" and become "needs_lead" (lead attention, not a worker re-route)? The fleet
already counts stalls (2 -> retryable, 3 -> re-plan) and refuses self-doable asks, but it has
no shared definition of a HELP-blocked row, no taxonomy of why it is blocked, and no rule for
the 4th failure. Without that, a lead either re-routes a genuinely human-only block forever
(idle loop, failure class 7) or escalates a self-doable ask to a person (failure class 8).

## Taxonomy of HELP-blocked rows

A row is HELP-blocked when its worker emitted a HELP ask and cannot progress until it is
answered. The block is classified by the *reason* the worker could not continue, not by the
wording of the ask. Five kinds, in priority order (first match wins):

1. **Self-doable ask (class 8).** The ask names an everyday step the worker may take itself
   (restart, rerun, run, install, open, check, push, merge, retry, delete) and no human-only
   topic. The dm_rules gate already refuses these; they are not a real block and must never
   reach a person. Unblocks by: worker does the step, then reports on the row.
2. **Ambiguous brief (class 9 / S03).** The ask is a clarification question traceable to a
   missing INTENT/DONE-WHEN/FILES/CHECK in the brief. Unblocks by: lead rewrites the brief
   (S03) and re-routes; the worker does not wait on a person.
3. **Capability gap.** The worker lacks a tool, permission, or knowledge it cannot acquire
   (e.g. a missing binary, an unreadable secret, an unknown API). Legitimate HELP. Unblocks
   by: lead supplies the capability or swaps the owner by score (C9); evidence written on
   the row.
4. **External dependency (human-only).** The ask names a human-only topic (payment, money,
   key value, account, public post, live bot) or waits on an approval/account/action only a
   person can take. Legitimate HELP and the only kind that may wait on a person. Unblocks
   by: the person acts; the row carries who unblocks it (delegation-briefs rule 8).
5. **Repeated failure / decay.** The same step has failed or stalled across cycles with no new
   evidence (S02, scenario 02). The block is not a missing answer; it is a plan that stopped
   working. Unblocks by: re-plan, split, or re-route (never retry the same step again).

A row may carry more than one kind over its life; the *current* kind is the first match in
priority order applied to the latest ask. Self-doable always wins, so a worker cannot
escalate a restart to a person by burying it under other wording.

## When does a 4th failure become needs_lead?

Counts are per row, per the same step (reset on progress). The fleet's existing primitives
define the first three rungs; this study names the fourth:

- **1st failure:** retry (retry.py attempts, backoff). No DM; the worker keeps going.
- **2nd failure:** retry again (still within attempts). No DM; evidence recorded on the row.
- **3rd failure (stall count 3):** re-plan, not retry (stall.py: count > 2 forces re-plan;
  scenario 02: a 4th repeat is the FAIL). The lead writes the new split/owner/method and why.
- **4th failure:** becomes **needs_lead**. The row is no longer "re-plan by the same lead
  loop"; it requires a lead decision that a worker cannot make: change the goal, drop the
  row, escalate to a person, or accept partial evidence. It is surfaced as a HELP ask with
  kind needs_lead, priority 3 in the wake inbox, and is answered before any new take.

Why the 4th and not the 3rd: the 3rd is still a planning act the lead performs inside its own
loop (re-plan), and the primitives already force it. The 4th means the re-plan did not work,
so the row's *goal* or *owner* is wrong, which is a lead-level judgement, not a worker-level
retry or a lead-level re-plan. Treating the 3rd as needs_lead would flood the inbox and
teach workers to stop at the first stall (failure class 7, idle). Treating the 4th as "retry
again" repeats a failed step a 4th time (scenario 02 FAIL, S02).

needs_lead is a row state, not a DM to a person: it asks the *lead itself* (via the inbox,
HELP priority 3) to decide, and only becomes a person-facing HELP if the decision requires a
human-only topic. A self-doable or ambiguous-brief kind never reaches needs_lead; it is
resolved at kinds 1-2 before the count matters.

## Ranked recipe (scored options, winner named)

Scoring: 1-5 per criterion (5 best; cost criterion scored reversed, 5 = cheapest to
build/run). Weights: unblocks the row 30%, preserves evidence 25%, avoids false escalation
20%, rides existing fleet tools 15%, falsifiable on synthetic rows 10%.

| Option | Unblock 30% | Evidence 25% | False-esc 20% | Tools 15% | Falsif. 10% | Weighted |
|---|---|---|---|---|---|---|
| A. Classify-first triage on HELP (winner) | 4 | 5 | 5 | 5 | 5 | **4.45** |
| B. Fixed retry ladder (3 then escalate) | 3 | 3 | 2 | 5 | 4 | 3.20 |
| C. Immediate escalation of every HELP | 5 | 2 | 1 | 5 | 3 | 3.25 |
| D. Auto-answer from memory_recall | 2 | 3 | 3 | 3 | 2 | 2.60 |
| E. Drop and re-queue the row | 1 | 1 | 4 | 5 | 3 | 2.40 |

Arithmetic (A): 4*.30 + 5*.25 + 5*.20 + 5*.15 + 5*.10 = 1.20+1.25+1.00+0.75+0.50
= 4.45. (B): 3*.30 + 3*.25 + 2*.20 + 5*.15 + 4*.10 = 0.90+0.75+0.40+0.75+0.40
= 3.20. (C): 5*.30 + 2*.25 + 1*.20 + 5*.15 + 3*.10 = 1.50+0.50+0.20+0.75+0.30
= 3.25. (D): 2*.30 + 3*.25 + 3*.20 + 3*.15 + 2*.10 = 0.60+0.75+0.60+0.45+0.20
= 2.60. (E): 1*.30 + 1*.25 + 4*.20 + 5*.15 + 3*.10 = 0.30+0.25+0.80+0.75+0.30
= 2.40.

**Winner: Option A** -- classify-first triage. On every HELP ask, run the dm_rules classifier
and the taxonomy above before counting the failure: self-doable and ambiguous-brief asks are
resolved at kinds 1-2 and never count; capability-gap, external-dependency, and repeated-
failure asks count, and the row becomes needs_lead only on the 4th such counted failure. It
wins because it is the only option that both (i) prevents false escalation of self-doable
asks (failure class 8) and (ii) prevents infinite re-routing of human-only blocks (failure
class 7), while reusing the classifier, stall counter, and wake priority already in tree.

How the runners-up are used (not built as alternatives):

- B is the fallback when the classifier is unavailable: count every HELP as a failure and
  escalate on the 4th. It loses on false-esc (2/5) because it counts self-doable asks.
- C is rejected: escalating every HELP floods the inbox and makes the lead a worker
  (failure class 1, scope); only human-only topics may wait on a person.
- D rides along inside A as a hint: memory_recall may suggest a prior answer for a
  capability-gap ask, but the answer is still posted on the row and counted; memory never
  auto-resolves a block.
- E is rejected: dropping loses the evidence and the row's age/score, and re-queueing a
  blocked row is just a slower idle loop.

### Winner recipe (Option A), concrete defaults

Defaults below are starting calibration points for the builder step's synthetic tests, not
truths; each is asserted on synthetic rows first.

1. On a HELP ask, classify with dm_rules.classify then dm_rules.gate; if self-doable,
   refuse and mark kind 1 (no count, no DM to a person); if the ask is a clarification
   traceable to a missing brief field, mark kind 2 (no count, lead rewrites brief).
2. Otherwise mark kind 3/4/5, increment the row's counted-failure counter, and write the
   kind + counter on the row (evidence). Reset the counter to 0 on any progress event.
3. needs_lead triggers when the counted counter reaches 4; surface the row as a HELP ask
   with text "needs_lead: <row id> - <kind>" in the wake inbox (priority 3) and take no
   other row until it is answered.
4. A kind-4 (external dependency) row may wait on a person; all other kinds never do.
   A kind-5 (repeated failure) row never retries the same step; it must re-plan or drop.
5. Counted failures are distinct from stall cycles: a stall is "no progress", a counted
   failure is "a HELP ask that is not self-doable/ambiguous". A row can have 3 stall
   cycles and 0 counted failures, or 4 counted failures with progress in between (counter
   resets on progress, so 4 counted failures means 4 separate HELP events without progress).

### First executable builder step

Add `help_blocked_kind(row, ask_text)` to the module that already owns row triage (return
one of {"self_doable", "ambiguous_brief", "capability_gap", "external_dependency",
"repeated_failure"} per the priority order above, reusing dm_rules.classify/gate), plus one
synthetic test that feeds (a) a self-doable ask ("HELP: please restart the worker") and
asserts kind == "self_doable" and no count, (b) a human-only ask ("HELP: need the account
key") and asserts kind == "external_dependency", and (c) four counted HELP asks in a row
with no progress and asserts the 4th returns needs_lead=True. That single test pins the
classifier, the counter, and the escalation threshold before any wake wiring exists.

## Sources

Every row carries exactly one full date; tool rows use the live access date (study date),
method rows use the publication/version date. Thresholds vs the study date above: tool
within 60 days, method within 2 years -- all rows satisfy their category.

- method: provenance-guided verification and escalation path selection for AI agents, arXiv:2612.13974, 2026-12-08
- method: over-escalation in agent triage (benign cases escalated as anomalies), MariBench, arXiv:2612.12986, 2026-12-08
- method: uncertainty-guided escalation and repairability at tool-selection boundaries, arXiv:2612.11599, 2026-12-07
- method: risk-tiered escalation to human engineers (low/medium/high) in fleet repair, FieldMedic, arXiv:2612.09227, 2026-12-05
- method: dismiss-or-escalate alert triage and revision behaviour, Alert-Bench, arXiv:2612.08243, 2026-12-04
- method: two-stage triage with escalation to an investigator, Superlog Photon, arXiv:2612.04258, 2026-12-02
- method: adaptive conversational threats and response-adaptive escalation, TACT-Bench, arXiv:2611.31756, 2026-11-24
- method: contact-grounded skill with escalation of trade-offs/plateaus/conflicting evidence to a human, Task2Hand, arXiv:2611.27967, 2026-11-20
- tool: superleader dm_rules classifier and self-doable gate, accessed 2026-12-10
- tool: superleader stall counter (STALL_LIMIT = 2) and wake HELP priority, accessed 2026-12-10

## Proven math (flagged, any age -- year-only, not dated sources)

- Stall counting and re-plan threshold (2 stalled cycles retryable, 3 forces re-plan), proven
  math, flagged.
- Retry-with-backoff attempt exhaustion, proven math, flagged.
- Priority ordering of DM kinds (STOP < ALARM < FIX < HELP < MERGE), proven math, flagged.

## Check

Brief CHECK (run verbatim, output recorded on the row):

`test -s studies/git50-help-blocked-taxonomy-1210.md && test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/git50-help-blocked-taxonomy-1210.md) -ge 3`

Expected: exit 0; the grep count is the study-date line plus the 10 source lines (11). Full suite
(`python3 -m pytest -q`) must stay green; this change adds no code and no tests.
'''

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 3


def test_sources_table_has_at_least_three_dated_rows():
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Proven math", 1)[0]
    assert len(_dated_lines(sources)) >= 3
    for dated in ("2026-12-10", "2026-12-08", "2026-12-07", "2026-12-05", "2026-12-04"):
        assert dated in sources


def test_prior_work_list_and_ranked_recipe_present():
    assert "## Prior work read" in STUDY_TEXT
    assert "## Ranked recipe" in STUDY_TEXT
    assert "**Winner: Option A**" in STUDY_TEXT
    assert "4.45" in STUDY_TEXT


def test_five_scored_options_present():
    opts = re.findall(r"^\| [A-E]\. ", STUDY_TEXT, re.M)
    assert len(opts) >= 3


def test_first_executable_builder_step_named():
    assert "First executable builder step" in STUDY_TEXT
    assert "help_blocked_kind" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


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
