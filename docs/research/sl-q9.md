# SL-RESEARCH r2 Q9 STATE-OWNERS: owning, aging, and validating non-git routing state

Research cutoff: 2026-12-18. Every source below was published or substantively revised from 2026-10-18 through 2026-12-18, inclusive. Sources were read only; no product was run and no paid access was used.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Answer only Q9: current mechanisms for owning, aging, and validating non-git holds, cooldowns, pins, and caches so stale state cannot steer routing. For build row `STATE-OWNERS t_261218012307009f80`, deliver at least five sources in the stated window, each with a working URL and visible date, a two-line mechanism, an exact quoted measurement or explicit absence, and a one-line design consequence; finish with a three-line “Take first” recommendation.
- **BEST:** Prefer recent primary papers and concrete engineering releases that distinguish ownership, observation age, expiry, dependency validity, and execution-time revalidation. Favor fail-closed admission and selective repair over a universal TTL, while recording hold rates, latency, and unnecessary recomputation so safety does not become an unmeasured availability loss. Reuse the repository's routing, agent-activity, and worktree-age findings as the local baseline rather than proposing another git-staleness module.
- **DATA:** The inclusive source window is 2026-10-18 through 2026-12-18. Local inspection found that `superleader/routing.py` accepts a bare pin, `superleader/zombie.py` classifies claims from session/activity evidence, and `superleader/worktree_stale.py` reports git commit age while refusing to treat unknown age as idle; none is a general owner/generation/freshness envelope for non-git routing state. The only pre-existing working-tree change is `opencode.json`, which is unrelated to this row.
- **PLAN:** Open each primary source, verify its page-supported date and exact numbers, retain mechanisms spanning ownership, aging, dependency invalidation, executable validation, and commit-time fencing, map every finding to the build row, then independently re-read the document and sample sources. Run the full test suite and commit only `docs/research/sl-q9.md`.
- **DONE-10/10:** At least five eligible sources have working URLs, visible in-window dates, two-line mechanisms, exact measurements or explicit absences, and one-line consequences; the response covers only Q9 and names one mechanism in exactly three “Take first” lines; independent source/diff checks and `python3 -m pytest -q` pass; only this research document is committed by this row.

## Our baseline for the design mappings

`superleader/routing.py:90-113` reads `row['pinned']` as a bare seat name and honors it when the seat is free and strong enough. The value has no owner, generation, observed/expiry time, or dependency certificate to admit before it influences the route. `superleader/zombie.py:635-698` usefully ranks measured claim, liveness, and silence evidence above self-report, but it classifies agents rather than validating arbitrary holds, cooldowns, pins, or cached route facts. `superleader/worktree_stale.py:283-379` computes last-commit age and excludes unknown-age, dirty, or locked worktrees from cleanup candidates; it is deliberately git-specific and only reports candidates. The open gap is therefore a common **read-time admission boundary** for non-git routing state, with conservative cleanup behind it—not another age classifier.

## Sources

### 1. Selective skill maintenance — executable checks before cache reuse

- **URL:** https://arxiv.org/abs/2611.22525
- **Date:** 2026-11-17 (v1; the abstract page shows “Submitted on 17 Nov 2026” and its submission history gives the same date).
- **Mechanism:** Selective maintenance replays checks captured from successful executions before reusing retained skill state, then tests whether current observed differences conflict with particular saved content.  
  It repairs only affected content, validates candidate updates, and rebuilds without the stale state when localization or repair is insufficient; unchanged, supported content remains reusable.
- **Measured:** “Relative to reusing stale state, maintenance improves task accuracy by up to 67pp and reduces execution steps by up to 37%” (abstract). These are task-setting maxima, not routing-cache benchmarks.
- **Consequence for `STATE-OWNERS t_261218012307009f80`:** Attach executable preconditions to cached route hints, quarantine conflicts before admission, and validate a scoped repair or discard the entry instead of treating age alone as proof of validity.

### 2. Material-support provenance — invalidate dependent conclusions, not just their source

- **URL:** https://arxiv.org/abs/2611.35443
- **Date:** 2026-11-26 (v1; the abstract page shows “Submitted on 26 Nov 2026” and its submission history gives the same date).
- **Mechanism:** Material-support provenance links a derived memory to the parent values that support it; when a source is corrected, reachable descendants are invalidated and re-derived rather than leaving downstream conclusions active.  
  A certificate—a parent subset sufficient to force the stored conclusion—shows which lineage edges can be omitted, while full-parent re-derivation restores the affected value after invalidation.
- **Measured:** “In the controlled testbed, LLM material-support provenance reaches 95-100% of stale state despite covering only about half of structural descendants at greater depth” (abstract); it also reports “post-repair accuracy within 0.02 of oracle path repair” on public lookup chains.
- **Consequence for `STATE-OWNERS t_261218012307009f80`:** Version each hold, cooldown, pin, and cache entry by the seat/policy/dependency facts it consumed, then invalidate and recompute affected descendants when one changes instead of refreshing only the root or flushing everything.

### 3. GATE-DT — evidence-gated admission plus version-bound execution

- **URL:** https://arxiv.org/html/2611.38067v1
- **Date:** 2026-11-26 (v1; the paper header shows “26 Nov 2026”).
- **Mechanism:** Every state element retains source, timestamp, and version metadata; missing or unverifiable required evidence scores zero, and unavailable evidence causes denial or pause rather than reuse of outdated state.  
  Action-specific freshness and reliability vetoes gate proposals, while affected services atomically recheck state versions at commit and reject mismatches for reauthorization.
- **Measured:** “Stale-state execution declined from 5.9% to 0.9%” under compound stress, with “an additional 19 ms of p95 authorization latency and an increase in legitimate holds from 0.9% to 4.1%” (abstract). The evaluation covers the combined control architecture, not a routing-specific or freshness-only result.
- **Consequence for `STATE-OWNERS t_261218012307009f80`:** Deny admission when owner/time/version evidence is absent or unreadable, choose freshness limits by routing action, recheck versions before dispatch, and track both stale admissions and legitimate holds/latency.

### 4. REVISE v2 — dependency certificates rechecked at commit

- **URL:** https://arxiv.org/html/2609.00643v2
- **Date:** 2026-11-16 (v2; the paper header shows “16 Nov 2026”; v1 was 2026-09-01, so eligibility comes from the substantive v2 revision inside the window).
- **Mechanism:** Each attempt carries a certificate containing its start version, final data/control reads, parent attempts, and provenance mode; revision deltas taint intersecting readers and descendants, while unknown provenance expands recovery conservatively.  
  Revision and commit serialize, reused results and staged effects are checked against every intervening delta and current parent, and conflicting, unknown, or obsolete attempts are rejected.
- **Measured:** “Table 1 summarizes 15,939 executions. Every run matches its latest-version/full-restart oracle, with no stale output or committed effect” (§4.1); “Across 800 commit checks, certificate validation costs 0.0026 ms p50, 0.0076 ms p95, and 0.0344 ms maximum” (Appendix A.2). The authors bound this to in-process validity/effect safety, not distributed consensus or crash recovery.
- **Consequence for `STATE-OWNERS t_261218012307009f80`:** Treat pins and cached routes as provisional certificates, revalidate their final dependencies immediately before use, and recompute rather than admit an entry whose provenance is unknown.

### 5. VENOM — invocation fencing and historical evidence isolation

- **URL:** https://arxiv.org/html/2612.18131v1
- **Date:** 2026-12-11 (v1; the paper header shows “11 Dec 2026”).
- **Mechanism:** Every dispatched invocation carries task and invocation identities; under ghost-return isolation, a late callback from canceled work is archived as evidence but cannot update active work or reactivate the task.  
  Events and returned memories retain observation timestamps and source references, separating last-known historical evidence from verified current state and requiring renewed confirmation where appropriate.
- **Measured:** **No measured result reported** for ghost-return isolation or for preventing stale memory from changing routing. The report specifies delayed-return fault injection and a trajectory-grounded evaluation protocol, but gives no numerical implementation outcome for those mechanisms.
- **Consequence for `STATE-OWNERS t_261218012307009f80`:** Fence every mutable hold/cooldown/pin by owner and generation, archive late completions without mutating live routing state, and label cached observations with source and observation time rather than presenting them as current facts.

### 6. Kith 0.2.5 — bounded snapshot cleanup that preserves live owners

- **URL:** https://github.com/connorhriley/kith/blob/v0.2.6/CHANGELOG.md
- **Date:** 2026-12-14 (the tagged changelog's `0.2.5 — 2026-12-14` heading supplies the date; the URL fixes the document at tag v0.2.6).
- **Mechanism:** Read-only database snapshots are reflinked where possible and large WALs are compacted; snapshot removal runs on success, failure, process exit, and termination signals, with a startup sweep for leftovers older than 60 minutes.  
  Age does not override ownership: a leftover whose marker names a still-live process is kept, separating abandoned-cache reclamation from live-state deletion.
- **Measured:** “the reported copies were about 167 MB each” before the fix, and “A WAL larger than 1 MB is compacted to the logical database before the rest of the read” (`0.2.5`). These bound storage/copy behavior; the release reports no stale-routing correctness measurement.
- **Consequence for `STATE-OWNERS t_261218012307009f80`:** Make cache expiry a reclamation hint guarded by owner-liveness and abandonment evidence, never permission to delete live/unknown state or proof that a surviving cached route is semantically fresh.

## Take first

Build one **read-time state-admission envelope** for every non-git hold, cooldown, pin, and cache—owner, generation, observed/expiry times, dependency versions, and an executable precondition—and quarantine missing, expired, superseded, or unverifiable entries instead of letting them steer routing.  
At lookup, run the precondition and compare dependency versions; selectively invalidate affected entries, then recheck owner/generation/version immediately before dispatch or commit and accept late writes only as history.  
This combines the sources' fail-closed admission with selective validation rather than a TTL-only flush, directly closing our bare-pin gap; measure stale-route admissions, legitimate holds, recomputation, admission latency, and reclaimed cache bytes.
