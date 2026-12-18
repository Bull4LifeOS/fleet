# SL-RESEARCH r1 Q3 SCOPE: stopping two agents from editing the same files, and what it measured

Research cutoff: 2026-12-17. Every source below was published or substantively revised from 2026-10-18 through 2026-12-17, inclusive. Products were not run.

## STUDY note (FIRST-GO, written before the research body)

- **ASKS:** Answer only Q3: how the newest multi-agent coding systems prevent concurrent agents from editing the same files, through declared scope, file ownership, claim-then-land, isolation, or reconciliation, and what those mechanisms measured. Deliver one document with at least five sources in the stated 60-day window, a two-line mechanism and source-quoted measurement (or an explicit absence) for each, one design consequence per source, and a three-line “Take first” recommendation.
- **BEST:** Compare current primary papers, engineering documentation, release notes, and repositories rather than repeat older surveys. Prefer mechanisms with an actual conflict, correctness, or productivity measurement; distinguish ex-ante disjoint-scope scheduling, live ownership/locking, isolated worktrees, and ex-post merge/reconciliation. Reuse the repository's existing `superleader.files_disjoint` declared-FILES overlap check as the baseline instead of proposing a duplicate module.
- **DATA:** The brief fixes the inclusive source window at 2026-10-18 through 2026-12-17 and forbids paid product runs. Local inspection before this note found `superleader/files_disjoint.py`, whose docstring says it compares open briefs' declared FILES and returns overlapping pairs so a lead can serialise or merge colliding rows before builders start. The named design file and study-door check are absent in this checkout, so no unseen design requirement or door result is assumed. The only pre-existing working-tree change is `opencode.json`; it is not part of this row.
- **PLAN:** Search recent primary sources across papers, agent frameworks, coding-agent engineering posts, and active repositories; open every candidate and verify its date and exact numbers; retain at least five eligible sources spanning prevention and measurement; map each mechanism onto the existing declared-scope baseline and landing flow; cross-check source text, dates, quotations, scope, and the full test suite; commit only this document.
- **DONE-10/10:** At least five eligible sources each show a working URL, page-supported date, two-line mechanism, exact quoted measurement or “no measured result reported,” and a one-line design consequence; no older source is used without the required newer justification; “Take first” names one mechanism and why in three lines; independent checks re-read the diff and at least three random sources; `python3 -m pytest -q` passes; only `docs/research/sl-q3.md` is committed by this row.

## Our baseline for the design mappings

`superleader/files_disjoint.py:1-8` compares declared `FILES` and returns collisions so a lead can serialise rows before builders start; it performs no I/O (`:20`). The feeder policy requires disjoint files (`docs/MASTER_GOAL.md:44-48`), but the tests call the comparison directly rather than through dispatch. Per-row worktrees and merging the newest main are separate landing safeguards (`docs/howto/landing.md:16-35,41-53`). Thus the open gap is not another overlap parser: it is race-safe ownership at dispatch, enforcement against actual writes, and checked integration.

## Sources

### 1. StackEvolve — expiring path claims plus serial compare-and-swap landing

- **URL:** https://arxiv.org/html/2612.16914v1
- **Date:** 2026-12-10 (v1; shown at the top of the paper and in its submission history).
- **Mechanism:** Before editing, each worker in an isolated Git worktree acquires an expiring, atomic `(area, path-glob)` claim lease; overlapping live claims cannot collide.  
  Completed diffs enter a serial head compare-and-swap queue: a patch lands only if the trunk still equals its tested parent, while a stale overlapping patch is superseded.
- **Measured:** “the evolved stack achieves 2.32x whole-step speedup (2.18x token-normalized; 2.47x non-environment) in paired runs” (abstract). This is a system-level optimization result, **not a claim-lease ablation**; the paper reports no isolated conflict-reduction measurement for the leases.
- **Design change — dispatch and landing:** Turn the existing overlap result into an atomic, expiring path claim and make landing conditional on the exact tested head, rather than treating a worktree or an early disjointness pass as sufficient.

### 2. Aegis OS — transactional shadows, three-way reconciliation, semantic gate

- **URL:** https://arxiv.org/html/2611.08516v1
- **Date:** 2026-10-22 (v1; shown at the top of the paper and in its submission history).
- **Mechanism:** Each agent edits a kernel-sandboxed copy-on-write shadow, so no agent mutates the live tree during exploration.  
  At commit, baseline/host/shadow Diff3 merges disjoint hunks, aborts the whole batch on incompatible overlap, and can run `verify_cmd` before atomically modifying the host, catching disjoint-line semantic conflicts too.
- **Measured:** “preserving 100% of disjoint multi-agent edits and catching 10/10 overlapping line conflicts and 10/10 disjoint-line semantic conflicts” (abstract).
- **Design change — landing:** Add a recorded-base three-way merge and whole-change verification gate to the worktree landing path; clean textual merges must not land when the combined change fails its checks.

### 3. CodeTeam v2 — machine-checked file ownership and dependency scheduling

- **URL:** https://arxiv.org/html/2606.22082v2
- **Date:** 2026-11-20 (v2, last revised; v1 was 2026-06-20, so eligibility comes from the substantive v2 revision inside the window).
- **Mechanism:** A machine-checkable design contract assigns every file an owner, responsibility, public interface, and dependencies; invalid ownership/dependency graphs are rejected before implementation.  
  Developers must stay inside that structure and ownership map, while dependency-aware scheduling and lightweight Git coordination propagate interface changes and repairs.
- **Measured:** “CodeTeam improves the mean structural score by 3.84 absolute points over CodeS (53.88 versus 50.04)” (abstract). This measures repository structure, **not same-file conflicts prevented**.
- **Design change — planning:** Extend each row's declared path list with explicit owner, public-interface, and dependency metadata, validate that contract before dispatch, and schedule dependents after their producers instead of treating all disjoint rows as immediately runnable.

### 4. Kith v0.2.1 — atomic ownership, fencing tokens, safe lease renewal

- **URL:** https://github.com/connorhriley/kith/releases/tag/v0.2.1
- **Date:** 2026-11-30 (release page shows “released this 30 Nov 19:56”).
- **Mechanism:** The active-owner check and worktree registration happen in one immediate transaction, so two concurrent adopters cannot both register; overlapping locks use per-agent fencing tokens and stale tokens are rejected.  
  Lease renewal preserves locks the session still owns without stealing locks acquired after a lapse; integration uses an isolated staging copy and a check, leaving the target unchanged on failure.
- **Measured:** “On Linux with Node 22, a pass-through pre-hook median went from about 73 ms to 38 ms, an enforcing check of one claim from about 98 ms to 56 ms, and an enforcing check of 2,050 claims from about 286 ms to 82 ms” (release notes). This measures enforcement overhead, not conflict frequency.
- **Design change — live claims:** Give each ownership claim a session-fenced token, make owner-check-plus-claim atomic, renew only still-owned locks, and track claim-check latency as fleet scope grows.

### 5. sea-lite v0.6.0 — overlapping scopes wait for a change, not model polling

- **URL:** https://github.com/isokron-ai/sea-lite/blob/v0.6.0/CHANGELOG.md
- **Date:** 2026-11-01 (the `[0.6.0]` changelog heading shows `2026-11-01`; the tagged source is the in-window release).
- **Mechanism:** Claims carry path scopes; `sea_claim` and `sea_next` can wait for a held ticket or overlapping scope to free instead of immediately failing or sleep-polling.  
  A waiter holds no lock and retries only after another process commits, an in-process notification, or lease expiry, then acquires the freed scope.
- **Measured:** “sleep-and-retry vs `wait_seconds` — wall 9.07 s → 8.78 s, tool calls 15 → 10, model turns 20 → 10, tickets done by A / B 4 / 0 (B gave up in 3/3 runs) → 2 / 2 (0/3), release→next-claim gap 0.255 s → 0.154 s” (`[0.6.0]`). The changelog explicitly says the shared-file work serialises either way; the gains are fairness and fewer turns, not a large wall-time gain.
- **Design change — queueing:** Keep disjoint rows parallel, but put an intentionally overlapping successor into a change-triggered wait/dependency state and measure fairness and coordination turns as well as elapsed time.

## Take first

Build an **atomic, expiring path-scope lease** at dispatch: reuse `files_disjoint` normalization, insert a session-fenced claim only when no live path/glob overlaps, and make colliding work wait.  
Re-check that lease before writes and at landing, releasing it on finish and expiring dead holders; keep the existing per-row worktree and tested-head landing as backstops.  
This closes the gap between our pure comparison and real concurrent edits with the smallest design change; measure clean integration, collisions/waits, fairness, and claim-check latency.
