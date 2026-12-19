# SL-RESEARCH r2 Q10 ROUTE-RECOVERY: when a failing model or key is passed over, and when it is tried again

Research cutoff: 2026-12-18. Every source below was published or revised from 2026-10-18 through 2026-12-18, inclusive, and its page carries a visible
date. No product was run and no paid plan was spent; numbers are quoted from the sources only.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Answer only Q10: how current LLM routers and gateways decide when a failing model or key is passed over and when it is tried again
  (circuit breakers, cooldown length, health probes, provider status), so the strongest model is back in use the moment it answers. Deliver one
  document with at least five dated in-window sources, a two-line mechanism each, source-quoted numbers where they exist, and one line per source
  naming which part of build row PROBE-FLAT it changes, ending with a three-line "Take first".
- **BEST:** Prefer primary engineering sources that ship the mechanism (gateway code, release notes, merged/open PRs with measurements) over
  surveys, and prefer sources that report a measured recovery, a failure rate or a latency over mechanism-only claims. Separate the two halves of
  the question: what triggers a pass-over (error class, count, deadline, property) and what triggers a retry (expiry, probe, re-ask, drift check).
- **DATA:** The window is fixed at 2026-10-18..2026-12-18 and no paid products may be run. The PROBE-FLAT brief itself is not in this checkout (no
  board file here holds row t_261218014829132c90), so the "changes which part" lines address Q10's named mechanisms against our own code, read
  live in this worktree: `burst/supervisor.py` holds the door/chain walk with `DOOR_S, COOL_S, ATTEMPTS = 150, 900, 6` (burst/supervisor.py:421),
  `RETRY_TRIES, RETRY_S, STAGGER_S, QUICK_S = 2, (15, 45), 20, 60` (:448), `FAIL_STREAK, STREAK_COOL_S, QUOTA_RECHECK_S = 3, 300, 1800` (:449),
  an in-memory `COOL = {}` keyed `(full, i)` (:452), a 3-strike skip of one key for `STREAK_COOL_S` (`cool()`, :932), a soft-quota re-ask at Pacific
  08:00Z else `now + QUOTA_RECHECK_S` (`quota_reset()`, :914); nothing probes a cooled key and no health state is written to disk. `superleader/retry.py` caps backoff at
  `MAX_DELAY = 30.0` (:11) with `attempts=3, base=0.5` (:33).
- **PLAN:** Open each primary source, record its visible date and quote its own numbers; keep sources that split the pass-over trigger by error
  class, scope the blast radius to the exact failing id, and re-probe before restoring; then give each one PROBE-FLAT implication; re-check a
  random sample of URLs for their on-page dates, run the full suite, and commit only this document.
- **DONE-10/10:** (1) 11 dated sources in window, each with URL, visible date, two-line mechanism, quoted numbers or an explicit absence, and a
  PROBE-FLAT line; (2) both halves of Q10 covered — pass-over trigger and retry trigger; (3) "Take first" names one mechanism in three lines;
  (4) independent re-read of the diff and a random URL/date sample; (5) `python3 -m pytest -q` passes; (6) only `docs/research/sl-q10.md`
  is committed by this row.

## What our fleet does today (read from this checkout)

The pass-over and the retry both exist, but they are one wall-clock rule with no probe and no error-class split. A key that fails three times in a
row is skipped for `STREAK_COOL_S = 300` seconds (burst/supervisor.py:449, :932); a soft quota is re-asked every `QUOTA_RECHECK_S = 1800` seconds or at
the Pacific 08:00Z boundary (`quota_reset()`, :906-914); restore is expiry plus that single re-ask — nothing ever sends a cheap call to find out whether the cooled key
answers again, and health state lives only in the `COOL` dict in memory (:452), so it dies with the process. `superleader/retry.py` backs off
0.5s then 1.0s and clamps every delay at `MAX_DELAY = 30.0` (superleader/retry.py:11, :33, :75). Frontier gateways, in the same 60 days, split these
questions apart and put measurements on both halves.

## Sources

### 1. LiteLLM — the health-check routing cold-start window (documented PR, with measurements)

- **URL:** https://github.com/BerriAI/litellm-docs/pull/3764
- **Date:** Dec 16, 2026 (the PR page shows "commented Dec 16, 2026"; the linked report is BerriAI/litellm#50084).
- **Mechanism:** "Health check routing treats every deployment as healthy until the first background health check cycle has written its results", so a
  backend that is already down when the proxy starts keeps taking traffic: "requests in that window wait for the deployment's `timeout` before they fall
  back". The page adds that the first cycle ends when its slowest probe returns and names `health_check_timeout` as the setting that shortens the window.
- **Measured:** "With the order-1 provider blocked at startup, the first request took 17.6 s and fell back after that deployment's 15 s timeout, and the
  next requests took 1.3 to 1.9 s." — the cost of a cold-start probe window on the first real request.
- **Changes PROBE-FLAT:** our restore must not wait for a timer: the first failure of a live row should itself probe the cooled key (a cheap call with a
  short deadline) instead of trusting `QUOTA_RECHECK_S`, and the probe deadline must be shorter than the row's own timeout or the first real turn pays
  the whole wait (17.6s here vs 1.3-1.9s after).

### 2. LiteLLM — cooldown scoped to the failing unit, by error class

- **URL:** https://github.com/BerriAI/litellm-docs/pull/3747
- **Date:** Dec 16, 2026 (PR page dates).
- **Mechanism:** "a failing pod is now cooled down on its own instead of taking the whole deployment out of rotation"; the blast radius differs by error
  class: "a 429 or failure-threshold cooldown applies to the pod that failed, shared through the router Redis, and only for the deployment whose request
  failed, while a 401 or 404 still cools the whole deployment". Health-check failures are pooled ("`allowed_fails` adds up the failures of all a
  deployment's pods") and a session "follows its retry to the next pod and stays there".
- **Measured:** no success rate; the observable evidence is the new metric named on the page, `litellm_deployment_pod_cooled_down`, i.e. a cooled unit is
  exported as a measured event rather than an internal dict entry.
- **Changes PROBE-FLAT:** our `COOL` entry must be keyed on the exact failing id (key+model, never a family or prefix — H02), and the scope must follow
  the error class: a rate-limit or timeout cools that one key briefly, a hard refusal (bad key, unknown model) cools that key alone without blacklisting
  the provider's other keys; and a cooldown should be emitted as a fleet event we can count.

### 3. LiteLLM — what happens to the caller that was riding the failed model

- **URL:** https://github.com/BerriAI/litellm/pull/48206
- **Date:** Oct 24, 2026 (PR page shows merge date Oct 24, 2026).
- **Mechanism:** An opt-in setting (`session_affinity_repin_on_failover`, default off) states that "Sessions can opt into staying on a successful
  replacement after their pinned deployment enters cooldown or is removed"; "failed replacements never take over the pin", and a session whose pinned
  deployment is in cooldown or removed "can move to the deployment that answered a completed replacement". The PR page also carries the referenced failure report of Oct 30, 2026:
  "Router: sessions still scatter across vendors on 17% of calls (stale session pin on a dead row), losing ~112M cached tokens a week".
- **Measured:** "17% of calls" hopping vendors and "~112M cached tokens a week" lost, as quoted on the PR page from the referenced issue; no success-rate
  number in the PR itself.
- **Changes PROBE-FLAT:** when a row's strongest key is passed over mid-task, PROBE-FLAT must say what happens to work already in flight on the
  replacement — for our fleet the default is re-pick by score on the next turn (we hold no provider prompt cache), but the hop itself must be recorded on
  the row so the recovery delay is measurable rather than invisible.

### 4. LiteLLM v1.114.0 — a deadline, not only a failure count, triggers the fallback

- **URL:** https://docs.litellm.ai/release_notes/v1.114.0/v1-114-0 (dated release page: https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- **Date:** Dec 16, 2026 (the GitHub release page shows "released this 16 Dec 19:32"; the docs page header carries last_updated 2026-12-18).
- **Mechanism:** Two routing changes: "Routing and fallbacks: added `stream_ttft_timeout` to bound time to first streamed output and trigger fallbacks"
  (PR #55735) and "fixed fallbacks not being tried for requests that use a `model_group_alias`" (PR #55818); the same release notes also record "Fixed
  `health_check_max_tokens` being ignored by `mode: responses` health checks" (PR #56384), so the probe must be shaped like the route it probes.
- **Measured:** no percentages; the notes state the mechanism and the regression class fixed.
- **Changes PROBE-FLAT:** pass-over is also a deadline, not just an error count — a key that answers 200 but never produces a first token must be passed
  over and measured as a slow failure; and the probe call must use the same route shape as the real call or it validates a different endpoint (our
  OpenAI-shaped and Anthropic-shaped doors are not interchangeable).
- **Design implication:** add `probe_deadline` (seconds to first answer) beside `FAIL_STREAK`, and probe through the same door shape the row uses.

### 5. LiteLLM v1.113.1 — the failover is billed at the deployment actually reached

- **URL:** https://docs.litellm.ai/release_notes/v1.113.1/v1-113-1 (dated release page: https://github.com/BerriAI/litellm/releases/tag/v1.113.1)
- **Date:** Dec 9, 2026 (the GitHub release page shows "released this 09 Dec 23:03"; the docs page header carries last_updated 2026-12-18).
- **Mechanism:** "Cost tracking and pricing: Fixed `/v1/messages` retries and fallbacks being billed at the price of the wrong deployment, broken since
  v1.113.0" (PR #57490) — after a failover, spend follows the deployment that answered, not the one that was called.
- **Measured:** no percentages; the notes name the broken window (since v1.113.0) and the fix.
- **Changes PROBE-FLAT:** every hop must record which key actually answered, or our $0 verification (C12) silently drifts: a row that fell back to a paid
  sibling while its record still says "free route" is the same bug in our ledger that this release fixed.

### 6. Vercel AI Gateway — route and fail over by a property that is re-audited, not by a status page

- **URL:** https://vercel.com/changelog/audited-zdr-is-now-live-on-ai-gateway
- **Date:** December 17, 2026 (page shows "Published: December 17, 2026").
- **Mechanism:** A gateway tier that can "route and fail over requests only to providers with published, independent zero data retention (ZDR) audits", in
  two modes — "Standard: Includes independently audited providers, plus select cloud providers and frontier model developers with ZDR offerings" and
  "Strict: Limits routing and failover to providers with a published independent audit" — with the six audit requirements including "Strict ZDR routing and
  failover, with no fallback to non-ZDR endpoints". Between audits the gateway "run[s] canary ZDR audits to check for signs that prompt content was accessed
  outside of inference".
- **Measured:** "Baseten and Modal are the first providers to complete the audit, both repeating it every quarter" — the refresh cadence is quarterly, with
  canary checks in between.
- **Changes PROBE-FLAT:** the exclusion test is a property with an expiry, not a liveness flag — our analogue is "verified $0 for that exact key and route,
  with its free terms still named", re-checked on a cadence, plus a cheap canary in between so a provider that quietly changes terms is caught before the
  quarterly re-check.

### 7. Recovery Gone Too Far (arXiv 2611.19886) — the substitute after a failure is where the risk lives

- **URL:** https://arxiv.org/abs/2611.19886
- **Date:** 2026-11-15 (v1 submission date on the abstract page).
- **Mechanism:** When a tool fails with "a rate limit or a timeout", the agent's substitute "can cross an action boundary in another" environment; the
  repair, nrepair, "scores the agent's context with a monitor whose threshold is calibrated on normal runs alone; when the monitor triggers, it withholds
  the call once and returns the decision to the agent".
- **Measured:** "reduces action-boundary violations on all four models, by up to 76.0% (from 67.5% to 16.2%), at a negligible runtime cost. On most models,
  the normal success rate drops by less than 7%."
- **Changes PROBE-FLAT:** check the substitute before the hop, not only the primary — a pass-over must confirm the replacement key still satisfies our
  own gate (verified $0 for that exact key and route; a free sibling or a free listing proves nothing on price), so recovery never lands on a route that
  breaks a different rule.

### 8. AgentHeal (arXiv 2610.39234) — classify the barrier before you retry or pivot

- **URL:** https://arxiv.org/abs/2610.39234
- **Date:** 2026-10-29 (v1 submission date on the abstract page).
- **Mechanism:** The benchmark measures "goal-preserving resource recovery, defined as the ability of web agents to detect non-transient access barriers,
  pivot to legitimate alternative sources, and fulfill the user's exact original objective", across "nine barrier families" in both a sandbox and
  real-website replay; the diagnostics note agents that "waste computation on futile retries".
- **Measured:** "average task success drops sharply from 89.4% to 43.7% under access barriers."
- **Changes PROBE-FLAT:** the failure class decides the action — transient (429/408/timeout) retries the same key with backoff inside
  `superleader/retry.py`'s existing clamp; persistent (401/404/hard refusal, or a probe that keeps failing) skips that key for the cool window. Today
  `FAIL_STREAK` treats both as one streak, so a rate limit and a dead key cost the same 300 seconds (burst/supervisor.py:449, :932).

### 9. SYLVA (arXiv 2611.28148) — a circuit breaker on drift, not only on errors

- **URL:** https://arxiv.org/abs/2611.28148
- **Date:** 2026-11-19 (v1 submission date on the abstract page).
- **Mechanism:** A market protocol over frozen foundation models with "a verifiable context-aware router compiling proven chains into 1-call skills with
  drift circuit breakers", where chain performance is re-checked as local rules shift and the router "recovers rapidly after rule drift"; validated on
  "6,543 live deepseek-flash API calls".
- **Measured:** "reaches 82.1% completion in 64-agent simulations and 98.3% on live LLM workflows (vs. 0.0% single frozen LLM and 45.6% static MCP/A2A)";
  "1-call skill compilation saves 78.3% of real LLM tokens". The drift-recovery claim is qualitative in the abstract ("recovers rapidly").
- **Changes PROBE-FLAT:** a successful ping is not proof of fitness for our work — the restore probe should carry a small task-shaped check (the same
  shape as the row's brief), so a model that answers but has drifted is not restored to the top of the chain over one that still fits.

### 10. MANGO Arena (arXiv 2611.23613) — API failures must not enter the metrics as ordinary outcomes

- **URL:** https://arxiv.org/abs/2611.23613
- **Date:** 2026-11-17 (v1 submission date on the abstract page).
- **Mechanism:** A four-agent supply-chain testbed that logs every blocked attempt and reports its own measurement failures: "API failures (rate limits and
  runaway hidden reasoning) entered the metrics silently as 'no order' decisions", and re-running "with the same seeds and no failed calls" changed
  upstream bullwhip "by up to 17 times between runs".
- **Measured:** "with three seeds, conclusions about how a disruption affects a given model did not survive a rerun."
- **Changes PROBE-FLAT:** count the hops and the failed calls as their own event kind (a fallback taken, a probe passed, a probe failed) so the recovery
  delay is a number we read; if a pass-over is recorded as a normal row outcome, a model that never comes back looks like a plateau we cannot see.

### 11. HiLO (arXiv 2610.34844) — pre-validated degraded states instead of an ad-hoc weaker model

- **URL:** https://arxiv.org/abs/2610.34844
- **Date:** 2026-10-26 (v1 submission date on the abstract page; to appear in USENIX NSDI '27).
- **Mechanism:** Product-level graceful degradation maps load to "a small set of pre-validated product states" resolved at design time, explicitly
  complementing "service-level mechanisms such as load shedding and circuit breakers", and applied "unchanged across heterogeneous services, including
  GPU-intensive deep models, LLMs and their serving layers"; degradation is decided from measured load rather than per-request failure.
- **Measured:** HiLO at Microsoft "manages on average two traffic surges per week across all datacenters, bounding OneDCG (relevance) drop to under 0.5
  points (the operational target) even under sustained load exceeding 2$\times$ baseline peak."
- **Changes PROBE-FLAT:** the pass-over target should be a pre-validated, ranked fallback state (our existing `FALLBACK_CHAIN`, verified for that exact
  key and route) rather than "whatever is cheapest right now", and the quality cost of the degraded state must be recorded so a long cool window shows its
  price instead of hiding it.

## Supporting reference (page body carries no publication date, not counted toward the five)

LiteLLM's Health Check Routing page, https://docs.litellm.ai/docs/proxy/health_check_routing, is the live description of the mechanism behind sources 1 and
2 (a background loop on `health_check_interval` default `300`, a `health_check_staleness_threshold` default `600`, per-error-type thresholds in
`allowed_fails_policy` where "`0` means cooldown on the first failure. `2` means cooldown on the third", the rule that "cooldown_time ... must be >
health_check_interval" or failures never accumulate, `health_check_ignore_transient_errors` for 429/408, a group allowlist, and the safety nets "If all
deployments are unhealthy, the filter is bypassed"). It is cited for the builder's reference only: the page body carries no publication date (its header only
stamps last_updated 2026-12-18), so it is not one of the counted sources, and the dated PRs and releases above carry the same content.

## Take first

Build **class-scoped, per-key cooldown with a restore probe**: key the pass-over on the exact key+model id (never a family or prefix), split the trigger
by error class — a transient 429/408/timeout cools that one key for a short window and is retried inside the same call, a hard 401/404 or a failed restore
probe cools that key alone — and replace wall-clock expiry with one cheap probe through the same door shape the row uses, so the strongest verified key
returns the moment it answers.
Why first: today one 300-second wall-clock rule covers both failure classes, nothing ever re-checks a cooled key, and the health state dies with the
process (burst/supervisor.py:449, :452, :932), so a recovery costs minutes of idle fallback instead of the 1.3-1.9s the frontier gateways report after a failover.
It comes first because it shortens the strongest model's absence with parts we already run — `FAIL_STREAK`, `STREAK_COOL_S` and the door walk — and its
effect is countable from day one as hops-per-recovery falling toward the probe's deadline.