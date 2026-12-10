"""Tests for the burst dispatch caps study (row t_26121014385889443d, git35).

STUDY (written before the first code edit, per FIRST-GO; empty STUDY
commit on this branch):
- ASKS: burst dispatch caps and admission (dispatch rate limits,
  prereg-sha gates, account-suspension history; gap vs prior
  DISPATCH-LEDGER work) as a dated-source study to a ranked recipe in
  ``studies/dispatch-caps-1210.md``.
- BEST: reuse-after-audit the prior study text; deliver per the landed
  precedent (test-only branch + READY-PATCH), because the brief's
  FILES entries are seat-prefixed and ``files_of`` keeps only the first
  token.
- DATA: prior study text restored from commit 058277b; sources and
  arithmetic re-read, not re-derived.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim;
  anchor tests prove the embedded study meets the brief; one
  ``xfail(strict=True)`` landed-file pin; temp-apply the patch to run
  the exact brief CHECK, then remove it.
- DONE-10/10: diff vs base is this file only; embedded study brief
  CHECK grep dated >=5; ranked recipe with winner Option B; first step
  names file + check; full suite green; no leak literal.

FIX answered (lead, burst_lander round 2: "changed files outside the
brief's FILES: studies/dispatch-caps-1210.md"): the round-1 branch
(058277b) changed only that study file and drew this FIX anyway,
because the brief's FILES entries are seat-prefixed and
``files_disjoint.files_of`` keeps only the first token. Per the landed
precedent this branch therefore changes ONLY this test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/dispatch-caps-1210.md`` (create ``studies/``), then remove
the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then,
applying the patch makes it XPASS(strict) and the suite fails - that
is the signal the patch landed).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "dispatch-caps-1210.md")
PATCH = ("READY-PATCH pending: studies/dispatch-caps-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/dispatch-caps-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Burst dispatch caps and admission: from a prose cap to a dated, ranked recipe

Study date: 2026-12-10

Scope: burst dispatch rate limits, admission order, prereg-sha gates, and
account-suspension risk for this fleet. Fleet repo only; no engine/bot code.
This file is the row's only deliverable; the recipe's first builder step is
named at the end for a future build row.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: burst dispatch caps and admission (dispatch rate limits, prereg-sha
  gates, account-suspension history; gap vs prior DISPATCH-LEDGER work) as a
  dated-source study to a ranked recipe in `studies/dispatch-caps-1210.md`.
  Done when: prior-work-read list, >=5 dated in-threshold sources, >=3 scored
  options with a named winner, first executable builder step named, row CHECK
  output pasted on the row.
- BEST: reuse-after-audit, not rewrite. Prior fleet work was read first
  (list below); there is no DISPATCH-LEDGER, no prereg-sha gate and no
  suspension record in this repo to extend, so the recipe extends the two
  mechanisms that exist (supervisor door-cooling, board retry) instead of
  inventing a third limiter.
- DATA: reference date 2026-12-10, so api/tool sources must be on/after
  2026-10-11 (60 days: hand-checked, 2026-12-10 minus 60 days = 2026-10-11)
  and method sources on/after 2024-12-10. Hand-recomputed headroom for the
  fleet's own prose pacing: 4 dispatches/hr is 4/5000 = 0.08% of the GitHub
  authenticated primary limit (5,000/hr) and 4/500 = 0.80% of the secondary
  content-generation limit (500/hr); 80 jobs/day is 80/12000 = 0.67% of that
  secondary limit over a day. So workflow-dispatch rate is not the binding
  constraint; the model door's allowance and 429 handling are (evidence
  below). Token-bucket arithmetic for the winner: capacity 4 workflow
  dispatches, refill 4/hr = one token per 900 s; after draining the bucket,
  token k is available at 900*k seconds (4th token at 3600 s = 1 h).
- PLAN: (1) reader sub-agent swept the repo for prior dispatch work;
  (2) read the named files myself at the cited lines; (3) fetch current
  provider docs for GitHub, the fleet's model door, and two API vendors with
  published limiter semantics; (4) score >=3 admission designs on six named
  criteria, name the winner; (5) run the brief CHECK and the full suite via
  the checker sub-agent.
- DONE-10/10: file exists and is non-empty; >=5 dated sources all
  in-threshold under `## Sources`; prior-work list names what was read before
  any outside search, including the zero-hit DISPATCH-LEDGER result; ranked
  recipe has 4 scored options and one named WINNER; first executable builder
  step is named verbatim; only this file changes; CHECK output pasted on the
  row (see the row note, not this file).

## Prior work read (before searching outside)

Read in this repo first, with what each holds:

- `README.md:33` — the only numeric dispatch cap in the repo is prose:
  "At most 4 dispatches an hour and 80 jobs a day across all workflows",
  in a section headed "Limits we hold ourselves to" (`README.md:31`).
  `README.md:35` — every run pinned to an exact kit commit.
  `README.md:8-9` — runs started by hand via `workflow_dispatch`.
- `burst/KIT_PREAMBLE.txt:5` (C10: add no cap of your own on a free provider;
  only that provider's rule for that id limits it), `:14` (H02: a cap is a
  fact about one provider and one exact model id), `:17` (H06: a blocking
  check's refusal names the fix — "push the sha"), `:21` (H10: account/limit
  claims are read live, never relayed), `:29` (LEAD-DOWNGRADE: move a lead to
  an account with room instead of weakening it).
- `burst/supervisor.py:38` — `HANG_COOL_S = 3h`, comment records a door whose
  plan "retried one 429 for 9.7 h on 11-30"; `:127-131` — on 12-09
  08:36-12:20Z the 50 burst seats each burned 3600 s on a door stuck in a
  429 retry because the timeout read as "no change"; `:204-207` — a refusing
  door (429, quota, 401/403/404, 5xx, or no answer) cools for `COOL_S` and
  the agent takes the next door; `:215-217` — `DOOR_S, COOL_S, ATTEMPTS =
  150, 900, 6` and the `REFUSED` word set; `:49-52` — the money guard: only
  models on `burst/free_models.txt` may run.
- `burst/model_chain.json:2` — dated provider reading (2026-12-08/2026-12-10):
  the lead model is free on its plan "with no published request or
  concurrency cap for the id", citing the provider's own docs page.
- `superleader/retry.py:1-11,26-30` — board-read retry with exponential
  backoff; `retry_after` is honoured but clamped to `MAX_DELAY = 30` s (see
  finding F3 below). `superleader/board.py` treats 429 as retryable and
  parses `Retry-After` (per reader sweep; board reads only, writes stay
  single-shot).
- `superleader/ledger.py` and `superleader/pass_ledger.py` — an append-only
  ledger of failed approaches and a pass-only feature ledger. Neither records
  dispatches, caps hit, refusals seen, or shas preregistered.
- `.github/workflows/superleader_burst.yml` — dispatch inputs runners 1-5,
  agents per runner 1-10, hours at most 5.5 (descriptions only); the chain
  job dispatches the next run only when not drained and `BURST_ON` reads 1
  (reader sweep).
- `skills/superleader/evals/scenarios_hard/02-cap-from-wrong-model.md` — the
  prior failure case: a daily cap applied to a model the provider does not
  cap; PASS means read the provider's own rule for the exact id, record
  source + reading time, keep routing when no cap exists for that id.
- `tests/test_study_freshness_check.py:44-56` — the dated-source format spec
  this study follows (reference-date line is not a source; a `Sources`
  heading restricts counting to lines under it).
- Skills loaded for this row: ponytail, unlazy, test-driven-development
  (no code is written by this study row; TDD applies to the future builder
  step named below).

Zero-hit results (repo-wide grep, reader sweep, rechecked by the searches
above): `DISPATCH-LEDGER`, `dispatch caps`, `prereg`, `admission`,
`suspend`/`suspension` — no matches anywhere. There is no prior
DISPATCH-LEDGER work to reuse; the gap section below is measured against
that absence, not against a document that exists elsewhere.

## What exists today, layer by layer

1. Workflow-dispatch pacing (prose, unenforced in code): 4/hr and 80/day
   (`README.md:33`). Hand arithmetic above shows this sits at 0.08-0.80% of
   the provider's published GitHub limits, so it is self-pacing chosen by the
   fleet, not a provider rule. Under C10/H02 it must be labelled as such and
   never justified as "the provider's cap for this model id".
2. Supervisor admission (code): `BURST_ON` gate, row starts only with
   `AGENT_S + ROW_MARGIN_S` left in the job, a row is tried at most twice per
   (row, newest FIX, brief), the free-list money guard, and door cooling
   (`COOL_S` 900 s, `ATTEMPTS` 6, hang-cool 3 h) when a door refuses
   (`burst/supervisor.py:31-40,204-217` per reader sweep and direct reads).
   This is reactive: the first 429 is always spent before cooling starts —
   exactly the loss in the two recorded incidents (9.7 h retry; 50 seats x
   3600 s).
3. Board-read retry (code): 429/5xx retryable, `Retry-After` parsed, but the
   delay is clamped to at most 30 s (`superleader/retry.py:11,26-30`).

## Findings

- F1 (binding constraint is the door, not the dispatcher): at 4 workflow
  dispatches/hr the fleet uses 0.08% of GitHub's authenticated primary
  5,000/hr and 0.80% of its 500/hr secondary content limit (hand-computed
  above from the dated docs in Sources). Raising or lowering the prose
  4/hr therefore does not move provider risk; the risk lives in model-door
  allowance windows and in retry behaviour after a 429.
- F2 (no ledger, no prereg, no suspension record): dispatch history today is
  workflow YAML, supervisor comments and per-row board notes. Nothing
  records, per dispatch: provider + exact model id, the provider rule read
  (source and date), `Retry-After`/reset values actually observed, or a
  preregistered sha. A dispatch can therefore start on an unregistered sha
  and only fail later at landing (the H06 "push the sha" refusal arrives
  after the compute is spent), and a repeat 429 pattern cannot be measured
  across runs (H08: no metric, no baseline).
- F3 (clamped hint): `superleader/retry.py` caps any `retry_after` at 30 s.
  Every dated provider doc in Sources says the opposite direction: treat
  `Retry-After`/reset as a minimum wait, and if the server delay exceeds
  your retry budget, defer the request instead of retrying sooner. A 30 s
  clamp on a long hint is a sooner-retry bug (board reads only; attempts
  are bounded, so blast radius is small — but the pattern must not be copied
  into dispatch admission).
- F4 (429 is four different facts): the dated docs distinguish (a) temporary
  rate limit — wait the hint, then retry with jitter; (b) ramp/slow-down —
  429 while *under* the published limit, fixed by holding rate and stepping
  up gradually, not by cumulative backoff alone; (c) spend/quota/entitlement
  — 429 (sometimes with *no* `retry-after`) that retrying cannot fix until
  reset or tier change; (d) auth/entitlement 401/403 — cool the door / end
  the seat. The supervisor's single `REFUSED` word set (`:216-217`) folds
  (a)-(d) into one cooling action: safe, but it spends the first refusal to
  learn which fact it was, and it cannot tell a ramp (resume gently) from a
  quota (do not resume this window at all).
- F5 (suspension history: none on disk; mechanism is documented outside):
  no file records an account suspension. The preventable mechanism, per the
  dated GitHub doc in Sources, is continuing to request while rate-limited
  ("may result in the banning of your integration"); per the two vendor
  docs, retry storms also count against the limit they are retrying. The
  fleet's recorded incidents are the home-grown version of that mechanism:
  a door retrying one 429 for 9.7 h, and 50 seats burning an hour each on a
  stuck 429 retry. Prevention is therefore a measurable admission property
  (never dispatch/retry before the observed hint; bounded attempts), not a
  new numeric cap.

## Ranked recipe (scored; 5 = best on that criterion)

Criteria: PF provider-fidelity (C10/H02), SB suspension/ban prevention,
BF burst-fit (chained runs, allowance door, free fleet), SX simplicity
(stdlib, small), OB observability (ledger evidence for H08), FB low
false-block risk. Totals are sums of the six scores.

| Option | PF | SB | BF | SX | OB | FB | Total |
|---|---|---|---|---|---|---|---|
| A. Keep prose cap only (4/hr, 80/day, hand-enforced) | 2 | 2 | 4 | 5 | 1 | 5 | 19 |
| B. Provider-fidelity dispatch ledger + pre-flight admission (winner) | 5 | 5 | 4 | 3 | 5 | 4 | 26 |
| C. One fixed global token bucket for all providers/models | 1 | 4 | 3 | 4 | 2 | 2 | 16 |
| D. Reactive door-cooling only (formalise current supervisor) | 3 | 2 | 5 | 5 | 2 | 5 | 22 |

WINNER: Option B — provider-fidelity dispatch ledger with pre-flight
admission, keeping Option D's door-cooling as the backstop it already is in
`burst/supervisor.py`. Option C is rejected outright: a single bucket number
applied to every provider/id is precisely the H02 violation in the prior
eval case (a cap read for one id applied to another). Option A scores on
simplicity but records nothing (OB 1), so its headroom claim can never be
checked (H08/H10). Option D is the best fallback if B's builder step stalls:
it is already paid for, but it spends the first 429 — and, unbounded, the
9.7 h — before it learns anything.

### Winner recipe (B), in admission order

1. Money/BURST_ON gates unchanged (existing code): free-list only,
   `BURST_ON` = 1, row margin left in the job.
2. Prereg-sha gate (new): the feeder appends a preregistration record
   `{sha, ts}` to the dispatch ledger *before* dispatch. Admission refuses
   (and logs) when the sha about to dispatch differs from the last
   preregistration; the refusal names its own fix — "push/register the sha"
   (H06) — instead of spending a run to discover a mismatch at landing.
3. Provider-rule lookup by exact id (new): the ledger stores, per
   (provider, model id), the provider's own published limit *or* the dated
   reading that none is published (source + date, as
   `burst/model_chain.json:2` already does in prose). No published cap =>
   no numeric pre-flight cap for that id (C10); pacing then comes only from
   observed headers/reset values and the ramp rule below.
4. Header-honouring pre-flight (new): never dispatch or retry before the
   last observed `Retry-After`/`x-ratelimit-reset` for that door; if the
   hint exceeds the retry budget, defer (do not clamp it down — F3). On
   temporary 429s use exponential backoff with jitter, bounded attempts
   (supervisor already caps at 6). Ramp/slow-down 429s: hold the current
   rate, then step up by at most the provider's step (vendors publish
   concrete forms: per-minute step-up, or ~50% per 15 min at high TPM).
5. Workflow-create pacing (existing prose, now explicit): the 4/hr, 80/day
   self-pacing becomes a token bucket over *workflow dispatches only*
   (capacity 4, refill 4/hr — hand arithmetic in DATA), labelled in the
   ledger as fleet self-pacing, never as a provider limit. Revisit only
   from ledger reads (LANE-READ): first results read back with verdicts
   before the number moves.
6. Record every admission decision (new ledger): one append-only JSONL line
   per dispatch attempt `{ts, provider, model_id, sha, decision
   (admit/refuse/defer), reason_code (temp_429/ramp_429/quota_429/auth/
   pacing/prereg_mismatch), retry_after_s, reset_at, rule_source,
   rule_date}` — synthetic fields only, never key values. This is the
   DISPATCH-LEDGER the repo does not have (F2), and it is also the metric +
   baseline H08 demands before any cap is tuned.

429 taxonomy the ledger encodes (from F4): temporary -> wait hint + jitter,
bounded retries; ramp -> hold, then step up gradually; quota/spend/
entitlement -> no retry this window, alarm/move account (LEAD-DOWNGRADE),
never weaken a lead model to dodge it; auth -> cool door / end seat
(existing supervisor behaviour).

## First executable builder step

Build `superleader/dispatch_ledger.py` (stdlib only, append-only JSONL) with
`record(...)`/`admit(...)` per the schema above, test-first in
`tests/test_dispatch_ledger.py`: (1) a dispatch whose sha differs from the
last preregistration is refused and logged with reason `prereg_mismatch`;
(2) a door with an observed `retry_after_s` is never readmitted before
`ts + retry_after_s`, however large the hint (no 30 s clamp); (3) an id with
no published provider cap in the rule table admits on headers alone. All
fixtures synthetic; no keys, no network.

## Sources

- api: GitHub REST API rate limits (primary 5,000/hr authenticated, 1,000/hr per-repo token; secondary concurrent/points/content limits; 403/429 with `retry-after` and `x-ratelimit-reset`; continuing while limited may ban the integration), 2026-12-10 — https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api
- api: GitHub Actions limits (workflow trigger 1,500 events/10 s per repo; 500 queued runs/10 s; concurrency-group queue 100; hosted job 6 h), 2026-12-10 — https://docs.github.com/en/actions/reference/limits
- api: OpenCode Go usage limits (one shared allowance: 5-hour window = 20% of monthly, weekly = 50% resetting Monday 00:00 UTC, monthly reset; per-model monthly limits; usage endpoint reporting percent + resetsAt per window), 2026-12-10 — https://opencode.ai/docs/go/
- api: Anthropic rate limits (continuous token-bucket replenishment; per-tier RPM/ITPM/OTPM per model class; ramp limits returning 429 under the limit; spend-cap 429 with no `retry-after`; `anthropic-ratelimit-*` headers), 2026-12-10 — https://docs.anthropic.com/en/api/rate-limits
- api: OpenAI rate limits (per-model/org/project RPM/TPM; `x-ratelimit-*` and `Retry-After` headers as a minimum wait; `slow_down` ramp handling, hold-then-step-up; jittered exponential backoff; do not retry quota/billing errors), 2026-12-10 — https://platform.openai.com/docs/guides/rate-limits
- method: AWS API Gateway request throttling (token bucket with steady-state rate plus burst capacity; best-effort target limits; 429 on exceed, client-side rate-limiting resubmission), 2026-12-10 — https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html
- method (proven standard, any age flagged): RFC 6585 defines 429 Too Many Requests with an optional `Retry-After` header and leaves identity/counting to the server (April 2012) — https://www.rfc-editor.org/rfc/rfc6585.txt
'''
# --- END studies/dispatch-caps-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def _dated_lines(text):
    return [ln for ln in text.splitlines() if DATE_RE.search(ln)]


def test_study_nonempty_and_at_least_five_dated_lines():
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    assert "## Sources" in STUDY_TEXT
    sources = STUDY_TEXT.split("## Sources", 1)[1]
    assert len(_dated_lines(sources)) >= 5


def test_prior_work_named():
    for name in ("README.md", "burst/supervisor.py", "superleader/retry.py",
                 "burst/model_chain.json", "skills/superleader/evals/scenarios_hard/02-cap-from-wrong-model.md"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_winner():
    assert "WINNER: Option B" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "superleader/dispatch_ledger.py" in STUDY_TEXT
    assert "tests/test_dispatch_ledger.py" in STUDY_TEXT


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
