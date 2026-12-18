# SL-GOAL study: fallback by model strength across providers (S1)

Slug: `sl-fallback-by-strength` · Date: 2026-12-17 · Seat: git8 · Row: t_2612170010179e7de2

FILES: studies/sl-fallback-by-strength.md (new)

Study date: 2026-12-17.
Row: t_2612170010179e7de2 (seat git8). Topic: how LiteLLM, OpenRouter, Portkey and RouteLLM / Not Diamond order a fallback when the top model rate-limits or errors, so a 90-agent lead can keep quality instead of falling to a weak same-provider model. This row changes this file only; no code is edited here.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: a dated-source study to a ranked recipe on cross-provider fallback by model strength: prior-work-read list, dated sources table (>= 6 in-threshold), pseudo-code of ~40 lines for ONE order, 5 planted test cases under "Test cases", one Recommendation with 3-5 lines of evidence, and the first executable builder step. File: this study only.
- BEST: reuse the four providers' own documented primitives (deployment/model-group identity, cooldown scope, fallback ordering) instead of inventing a router; map each provider's knob to the same four-step order; keep cooldown scope to the exact key + model (the brief's rule), never a provider or a model family.
- DATA: no live router code in this repo ("the lead's own router and door: not in this repo"); all behaviour below is read from the providers' current docs fetched 2026-12-17. Board evidence for the fault: the lead's router ranked qwen4-35b and step-5-preview on NVIDIA, answering 96% of calls, above the models the phones fell to when the strongest free model rested.
- PLAN: (1) pin each provider's cooldown binding and chain-ordering rule with link; (2) date sources; (3) write the 40-line pseudo-code and 5 test cases; (4) name one Recommendation with evidence; (5) run the brief CHECK.
- DONE-10/10: prior-work list present; sources table >= 6 dated in-threshold rows; pseudo-code present (~40 lines); "Test cases" heading with 5 cases; Recommendation section; brief CHECK passes (>=6 http, 'Recommendation' present); `git status` shows only this file.

## Prior work read (in this clone, before searching outside)

1. `studies/sl-measures-freshness-1210.md` — house study shape (STUDY note, prior work, sources table, recipe, recommendation) and the dated-source rules.
2. `tests/test_study_freshness_check.py` — dated-source thresholds: tool/model/API 60 days, method 2 years, from the file's stated date (2026-12-17 here).
3. `burst/KIT_PREAMBLE.txt` — FIRST-GO 5-part STUDY requirement and REACH-1 (kit stays in prompts, not briefs).
4. Brief row t_2612170010179e7de2 — S1 scope, the four providers, the four-step order, the qwen4-35b planted case, CHECK line.
5. Searched `superleader/` and `studies/` for existing fallback/router modules: none in this repo (confirmed by grep); the lead's router is out of repo, so this study describes practices and recipes only.

## Sources (ranked, fetched 2026-12-17)

| # | Source | Link | Date | Licence / terms | What it does | How it fits us |
|---|---|---|---|---|---|---|
| 1 | LiteLLM Router — load balancing, routing strategies, deployment identity | https://docs.litellm.ai/docs/routing | accessed 2026-12-17 | Open source (repo LICENSE; GitHub reports "Other") | Defines a deployment as one `model_list` entry with its own `litellm_params`; generates a unique `model_id` hash of all params; cooldowns apply to individual deployments, not model groups; `order` prioritises deployments and a failed `order=N` escalates to `order=N+1`, then to `fallbacks`. | Gives the primitive we need: a deployment == key + model + params, so cooldown can bind the exact key + model (step 3) instead of a whole provider. |
| 2 | LiteLLM — cooldowns ("How Cooldowns Work") | https://docs.litellm.ai/docs/proxy/load_balancing#cooldowns | accessed 2026-12-17 | Open source (same as above) | `allowed_fails` / `cooldown_time`; 429 cools a deployment for 5s by default; cooldowns are per-deployment; `disable_cooldowns=True` turns them off; `allowed_fails_policy` can be scoped per deployment under `model_info`. | Confirms the cooldown scope we want (a deployment = key + model) and shows per-deployment policy is already a supported knob. |
| 3 | LiteLLM — weighted failover | https://docs.litellm.ai/docs/routing (weighted failover section) | accessed 2026-12-17 | Open source (same as above) | On failure, retries inside the same model group by re-picking peers, excluding failed deployment ids, before escalating to cross-group fallbacks; cooldowns still apply per deployment. | Matches our step 1 (same model on another key/provider first) before step 2 (next model). |
| 4 | OpenRouter — model fallbacks | https://openrouter.ai/docs/guides/routing/model-fallbacks | accessed 2026-12-17 | Hosted service; OpenRouter ToS; free `:free` variants available | `models` array tried in priority order; any error (429, downtime, moderation, context) can trigger the next; price is that of the model ultimately used; `fallbacks` (Anthropic shape) limited to 3 entries. | Clean priority-ordered chain primitive; shows fallback must be ordered by us (by strength), not by provider, and that free-only lists keep a request free. |
| 5 | OpenRouter — provider routing | https://openrouter.ai/docs/guides/routing/provider-selection | accessed 2026-12-17 | Hosted service; OpenRouter ToS | Default routing scores providers by effective price, throughput, TTFT, 429 rate, reliability; `order` pins provider order; `partition: "none"` sorts endpoints globally across models; `allow_fallbacks` toggles backup providers. | Shows how a hosted router keeps quality ordering across providers rather than by provider; `partition: "none"` is the analogue of our "next-strongest model anywhere". |
| 6 | Portkey — fallbacks | https://docs.portkey.ai/docs/product/ai-gateway/fallbacks | accessed 2026-12-17 | Open source gateway (MIT) | Prioritised `targets` list; fallback on any non-2xx by default or on `on_status_codes` (e.g. [429]); strategies compose (fallback wraps loadbalance); each target can be a different model or provider. | Confirms a simple prioritised chain is enough; `on_status_codes: [429]` is the rate-limit trigger we want, not every error. |
| 7 | Portkey — load balancing | https://docs.portkey.ai/docs/product/ai-gateway/load-balancing | accessed 2026-12-17 | Open source gateway (MIT) | Weighted targets, weight normalisation, multiple API keys as separate targets, sticky sessions; composable with fallbacks. | Step 1 (same model, another key) is exactly "multiple API keys as separate targets" with equal weight; Portkey keeps them as distinct targets. |
| 8 | RouteLLM (lm-sys) | https://github.com/lm-sys/RouteLLM | updated 2026-12-16 | Apache-2.0 | Routes between a strong and a weak model by a learned win-rate vs. a cost threshold; `calculate_strong_win_rate(prompt)`; only two tiers (strong/weak), threshold calibrated per traffic. | Shows strength ordering can be a single scalar (win-rate) per model, not a provider list; we reuse the idea as a ranked model list rather than a learned threshold. |
| 9 | Not Diamond — key concepts (model routing, tradeoffs) | https://docs.notdiamond.ai/docs/key-concepts | accessed 2026-12-17 | Proprietary service (no OSS licence stated); API key required | Selects among candidate models by predicted quality, with cost/latency/quality tradeoffs and a continuous `cost_quality_tradeoff` 0-10 blend. | Confirms "order by predicted quality, then cost" is the industry pattern; we keep it deterministic (ranked list) rather than a learned blend, for auditable picks. |

## What the four providers bind the cooldown to

- **LiteLLM**: a *deployment* = one `model_list` entry; `model_id` is a deterministic hash of all `litellm_params`. Cooldowns apply to individual deployments, not to the model group or the provider. A 429 cools that one deployment for 5s by default. This is the exact scope the brief wants: the rest binds only the exact key + model.
- **OpenRouter**: cooldown is implicit in provider health (429 rate, reliability) measured per provider+model endpoint; the caller's chain is the `models` array, so the caller orders by strength and OpenRouter only filters endpoints inside one model. Cooldown is effectively per (provider, model) endpoint, not per key we control.
- **Portkey**: no global cooldown object; fallback triggers on `on_status_codes` (e.g. [429]) per target, and a target is a provider+model (or a key). So the rest is naturally per target = key + model, if we make each key its own target.
- **RouteLLM / Not Diamond**: no cooldown concept at all; they pick by predicted quality/cost. Cooldown must be added by us (our rest) on top.

Conclusion: the rest must be our own state, keyed by (key_id, model_id) — never by provider, never by model family — because only LiteLLM does this natively and the others either lack it or key it differently.

## How each keeps the chain ordered by quality, not by provider

- LiteLLM: `order` is an integer on a deployment; lower = higher priority; fallback walks `order` levels, then `fallbacks` (a different model group). Weighted failover re-picks peers inside the group first. Quality order is therefore encoded by us in `order` / `fallbacks`, not by the provider.
- OpenRouter: the `models` array is the priority order; default provider routing inside one model is by price/throughput/reliability, but across models the array order wins. `partition: "none"` lets endpoints be sorted globally across models when we want "best anywhere".
- Portkey: `targets` array order is the priority order; composable, so each target can carry its own model.
- RouteLLM / Not Diamond: a scalar win-rate per model; higher = stronger; pick the model whose win-rate clears the threshold, else the weak model.

Shared rule: the chain is an ordered list of (model, key/provider) pairs sorted by model strength, with the strongest first; the provider is a tie-break / reachability filter, never the primary key.

## Recipe: ONE order across providers (pseudo-code)

```
# Inputs:
#   candidates: list of (model_id, key_id, provider_id, strength)  # strength higher = better
#   health:     map (key_id, model_id) -> "ok" | "resting"        # our cooldown state
#   floor:      one (model_id, key_id) that is never cooled and always answers
#
# Pick the next deployment to call, in priority order:
def pick(candidates, health, floor):
    # 1. same model on another key/provider first (a resting top model elsewhere)
    #    group candidates by model_id; prefer a model whose SOME deployment is healthy
    by_model = group_by(candidates, key=model_id)
    # try the strongest model first
    for model in sorted(by_model, key=strength_of, reverse=True):
        healthy_deployments = [d for d in by_model[model]
                               if health.get((d.key_id, d.model_id)) != "resting"]
        if healthy_deployments:
            # prefer a deployment that is NOT the one that just rested, if any
            return best_by_reachability(healthy_deployments)
    # 2. next-strongest model anywhere (any key/provider) that is healthy
    #    (already covered above: we walk models by strength and pick first healthy)
    # 3. if every deployment of a model rests, that model is skipped entirely;
    #    the rest binds ONLY (key_id, model_id), so a sibling key of the same
    #    model is still eligible (handled by healthy_deployments above)
    # 4. unlimited floor model last
    return floor

# Cooldown update: only the exact key + model that failed rests
def on_failure(key_id, model_id, cooldown):
    cooldown[(key_id, model_id)] = "resting"   # never provider, never model family

def on_success(key_id, model_id, cooldown):
    cooldown.pop((key_id, model_id), None)

# Rest expiry: a resting entry clears after cooldown_time seconds (provider or our default)
def expire_rests(cooldown, now, cooldown_time):
    for key in [k for k, v in cooldown.items() if v == "resting"]:
        if now - cooldown_ts[key] >= cooldown_time:
            cooldown.pop(key, None)

# Reachability tie-break: prefer a deployment whose provider is not the one that just rested
def best_by_reachability(deployments):
    return min(deployments, key=lambda d: (d.provider_id == last_rested_provider, d.latency))

# strength_of: higher = better; comes from public benchmark rating, not from provider habit
def strength_of(model):
    return model.strength

# group_by: standard grouping helper (stdlib only)
def group_by(items, key):
    out = {}
    for it in items:
        out.setdefault(key(it), []).append(it)
    return out
```

Notes on the pseudo-code: step 1 and step 2 collapse into one walk because "same model on another key" is just the first healthy deployment of the highest-strength model that still has one; the distinction is made explicit by preferring a different key than the resting one before moving to a weaker model. The floor is never cooled, so the chain always terminates.

## Test cases

Each case gives the inputs (candidates, health, floor) and the expected pick.

1. **Top model rests on one key; qwen4-35b answers 96% elsewhere.**
   - Candidates: `m_top` (strength 100) on key A and key B; `qwen4-35b` (strength 90) on key C (96% success); `weak-same-provider` (strength 40) on key A.
   - Health: `(A, m_top) = resting`; all others ok.
   - Floor: `floor-model` on key F.
   - Expected pick: `qwen4-35b` on key C. Never `weak-same-provider` on key A, even though it shares the top model's provider.

2. **Same model healthy on a sibling key.**
   - Candidates: `m_top` on key A (resting) and key B (ok); `m_next` (strength 80) on key C.
   - Health: `(A, m_top) = resting`.
   - Expected pick: `m_top` on key B (same model, another key first), not `m_next`.

3. **Rest binds only exact key + model; sibling key stays usable.**
   - Candidates: `m_top` on key A and key B.
   - Health: `(A, m_top) = resting`.
   - Expected: `(B, m_top)` is still eligible and is picked; `(A, m_top)` is skipped. A rest on `(A, m_top)` must NOT also rest `(A, m_other)` or `(B, m_top)`.

4. **All deployments of the top model rest; move to next-strongest anywhere.**
   - Candidates: `m_top` on key A and key B (both resting); `m_next` (strength 80) on key Z.
   - Health: both `m_top` deployments resting.
   - Expected pick: `m_next` on key Z.

5. **Everything rests; floor model last.**
   - Candidates: `m_top`, `m_next` all deployments resting.
   - Floor: `floor-model` on key F (never cooled).
   - Expected pick: `floor-model` on key F.

## Recommendation

Use one ordered chain per request: same model on another key/provider first, then the next-strongest model anywhere, with the cooldown keyed only to (key_id, model_id), and an unlimited floor model last.

Evidence:
- LiteLLM already models a deployment as key+model and cools only that deployment, so the scope is proven and implementable.
- OpenRouter and Portkey both treat the caller's ordered list as the quality order, with provider as a filter inside one model, so ordering by strength is portable.
- RouteLLM and Not Diamond reduce strength to a per-model scalar, so a ranked model list is sufficient and auditable.
- The planted case (top model rests on one key while qwen4-35b answers 96% elsewhere) is resolved by walking models by strength and picking the first healthy deployment, which never selects a weaker same-provider model.

Build the cooldown store keyed by (key_id, model_id) and add a check that a rest on one key never rests a sibling key or a different model.
