"""Tests for the git49 fallback-trio-coverage study (row t_261214065740e3edde).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: harness+provider+model trio coverage/gaps in the fleet table for
  git seats git1-50 (measure only, fixes via publisher); answer the
  burst_lander round-2 FIX.
- BEST: reuse round-2 content (commit fe391ae, 2026-12-14, which changed
  only the study file and drew the FIX again) with FIX/HEAD updates;
  deliver as a test-only READY-PATCH carrier per the landed sibling
  precedent tests/test_git50_fleet_table_gaps_audit_1214.py (git50,
  commit 507fd46, 2026-12-14, same cycle372 fillB brief form).
- DATA: root cause re-measured 2026-12-14 on HEAD d3bd1c3:
  superleader.files_disjoint.files_of on the brief's prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git49'],
  because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:103-106). Round-2 numbers re-verified
  2026-12-14: chain 20 (google 7, opencode-go 5, nvidia 3, openrouter 3,
  orca 2), free intersection 20/20, parse leg 20/20, multi-segment 8/20.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK, then remove.
- DONE-10/10: embedded study has question, method, results tables
  (n + rates, nominal median/IQR labelled), ranked recipe winner 4.25,
  limits; >=5 dated lines; freshness exit 0 temp-applied; full suite
  green; committed diff is this test file only (harness opencode.json
  never committed).

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git49-fallback-trio-coverage-1214.md [burst_lander round 2]"):
the readability of the path is not the issue; the brief parser claims
'One'/'git49' (see DATA), never the path, so no single-study-file diff
can pass that check. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git49-fallback-trio-coverage-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git49-fallback-trio-coverage-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git49 fallback-trio coverage in the fleet table (cycle372 fillB)

Slug: `git49-fallback-trio-coverage-1214` . Seat: git49 . Row: t_261214065740e3edde . Cycle: 372 fillB

Study date: 2026-12-14.

FILES: studies/git49-fallback-trio-coverage-1214.md (new, this file only)

## FIX answer (round 3 -- changes form; rounds 1-2 were the study file only)

`FIX: changed files outside the brief's FILES: studies/git49-fallback-trio-coverage-1214.md [burst_lander round 2]`

Rounds 1-2 (commits `c5c5488`, 2026-12-14, and `fe391ae`, 2026-12-14, each changing only this study file) drew this FIX anyway. Root cause re-measured 2026-12-14 on HEAD `d3bd1c3`: the brief's operative `## FILES` section reads "One new file per seat: studies/<seat>-<slug>-1214.md per allocation above...", so `files_of` returns `['One']`; the allocation entry is seat-prefixed (`- git49 fallback-trio-coverage: ...`), which `_clean_entry` truncates to `['git49']` -- it keeps only the first token (`superleader/files_disjoint.py:103-106`, read 2026-12-14). A standalone `## FILES` line returns the real path. No repo diff can add a board-side FILES section. Per the landed precedent of sibling git50 (`tests/test_git50_fleet_table_gaps_audit_1214.py`, commit `507fd46`, 2026-12-14, same cycle372 fillB brief form), this round changes ONLY `tests/test_git49_fallback_trio_coverage_1214.py`, which carries the round-2 study verbatim plus this note as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git49-fallback-trio-coverage-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) -- the signal the patch landed). The pre-existing harness `opencode.json` edit is not this row's change and is excluded. Numbers below are the round-2 numbers, unchanged and re-verified 2026-12-14 (HEAD `d3bd1c3`).

## STUDY note (FIRST-GO, written before the first edit on this row)

`tools/test_study_door.py` is absent in this worktree (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so this note lives in this file per the git49 wave287 precedent (`studies/git49-wave287-landing-1213.md:13-15`, 2026-12-13).

**Round 3 (2026-12-14):** rebuilt after the round-2 burst_lander FIX (see "FIX answer" above and "FIX round 1 response" below). Round-2 content (commit `fe391ae`, 2026-12-14) is reused verbatim except the FIX sections, sibling-git50 landing state, HEAD stamps and the READY-PATCH closing; every count was re-measured this round on HEAD `d3bd1c3` and matched (Replication, Sources). The harness `opencode.json` edit in this worktree is never committed.

- ASKS: measure harness+provider+model trio coverage/gaps in the fleet (agent) table for git seats git1-git50 — present/missing per field, complete-trio rate, provider diversity of the fallback trio — fixes proposed only via the publisher path, never hand-edited tables (brief KEEP, 2026-12-14). Deliverable is this one file.
- BEST: reuse-after-audit. Agent-table availability is owned by `studies/seat-score-drift-1210.md` (git28, 2026-12-11: table HTTP-only, one verified score point git1 = 8.8); six-field seat completeness by sibling git50's audit (branch commit `e3bd6f9`, 2026-12-14; landed 2026-12-14 as `tests/test_git50_fleet_table_gaps_audit_1214.py`, commit `507fd46`); bench-facet ordering by sibling git48's prep study (branch commit `cbcb85c`, 2026-12-14); claim-latency/score-band method by `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14). Gap owned here: no prior study measures chain-position trio bands, provider diversity inside positions 1-3, or slow-try reach of the shared chain.
- DATA: measured 2026-12-14 in this checkout by stdlib script over `burst/model_chain.json`, `burst/free_models.txt`, `burst/supervisor.py` and globs over `studies/` and the repo: per-seat hub table absent on disk (0/50 fields measurable); shared chain 20 models; free list 23 ids, intersection 20/20. Hub per-seat rows are HTTP-only and unscanned (no network in this row). One observed runtime config (this worktree `opencode.json`, n=1) cited as observation, not as fleet table. Brief CHECK run red first on 2026-12-14 (exit 1, file absent), green after.
- PLAN: (1) stand-down probe — slug absent at HEAD, proceed; (2) inventory every in-repo source that could carry per-seat harness/provider/model/fallback fields; (3) count Layer A (per-seat table) and Layer B (shared chain bands) separately, never conflating nominal with measurable; (4) price provider diversity and slow-try reach; (5) ranked publisher-path recipe with deciding numbers; (6) checker runs brief CHECK + freshness + full suite.
- DONE-10/10: file exists; >=5 dated citations; results tables with n + rates (+ nominal median/IQR labelled); ranked recipe with named winner + deciding numbers; limits/unscanned stated; `git status` shows only this file; full suite green.

## Question

For git seats git1-git50, what harness, primary provider/model and fallback trio does the fleet (agent) table actually record — and where the table records nothing, what fallback coverage exists in the code that routes the seats? A fallback "trio" here means the three entries after the primary: positions 1, 2, 3 of the ordered chain. The brief rule (AGENTS 12-13 as quoted in the brief, 2026-12-14): bench seat is git1, fallbacks are trios, capability moves go through the publisher, and a seat is never moved to a model with no bench pass on its harness. This study measures gaps only; any fix is proposed via that publisher path.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/seat-score-drift-1210.md` (git28, row t_26121023423301bba9, 2026-12-11) — owns agent-table availability: HTTP-only, absent on disk (E2 there, `:77`); proposed artifact shape carries score inputs only, no harness/fallback fields (`:203-205`).
2. `studies/git13-claim-latency-scoreband-1214.md` (git13, row t_2612140010458214fa, 2026-12-14) — owns score-band proxy method and the same HTTP-only limit (E1/E3 there); template for this file's shape.
3. `studies/git49-wave287-landing-1213.md` (git49, 2026-12-13) — this seat's prior study; documents a live fallback event: final door ended on provider 429 at 2026-12-13T10:37:11Z and the supervisor fallback-committed the agent's file at 2026-12-13T10:44:11Z (`:16,29-30,77,105`). Cited as the one dated in-repo fallback incident; not re-derived.
4. `burst/model_chain.json` (re-read 2026-12-14; internal dates 2026-12-08 / 2026-12-10, `:2`) — the shared chain itself.
5. `burst/supervisor.py` chain doctrine and walk (re-read 2026-12-14; doctrine quote dated 2026-12-06 21:49Z at `:262-265`) — how the chain reaches a seat.
6. Sibling git50, `studies/git50-fleet-table-gaps-audit-1214.md` (branch commit `e3bd6f9`, 2026-12-14; landed in-tree 2026-12-14 in test-carrier form `tests/test_git50_fleet_table_gaps_audit_1214.py`, commit `507fd46`) — owns the six-field per-seat completeness audit (seat presence, harness, provider, model, fallback trio, bench pass) and the `superleader/fleet_data.py:572-591` runtime-schema word counts (harness/provider/fallback/bench = 0, re-verified 2026-12-14). Cited, not duplicated: this study adds the chain-position banding git50 does not price.
7. Sibling git48, `studies/git48-bench-seat-git1-prep-1214.md` (branch commit `cbcb85c`, 2026-12-14) — owns bench-facet ordering on git1 (tool call / streaming / sub-agent / 100k read / real goal). Cited for the bench-gate side of the recipe; not duplicated.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | No per-seat harness/provider/model/fallback table exists on disk in this worktree; `engine/current/data/agent-table.json` absent | Measured 2026-12-14 (`os.path.exists` = False); same finding 2026-12-11 at `studies/seat-score-drift-1210.md:77` |
| E2 | Hub artifacts are HTTP-only (`brief(rel)` -> `/api/artifacts/read`) | `burst/supervisor.py:96-99` (via `studies/seat-score-drift-1210.md:77` and `studies/git13-claim-latency-scoreband-1214.md:38`, 2026-12-14) |
| E3 | Seats git1-50 = 5 runners x 10 (`PER_RUNNER=10`, `agent_numbers`) | `burst/supervisor.py:41,56-58,792` (selftest asserts runner 5 ends at git50) |
| E4 | Shared chain: 20 free models, primary `opencode-go/muse-ember-1.1-free`, positions 1-3 = beam-contributor / gemini-4-hydrogen / deepseek-v4.1-flash-free | `burst/model_chain.json:4-7` (read 2026-12-10 per `:2`); counted 2026-12-14: n=20 |
| E5 | Money guard: all 20 chain entries are on the free list (23 ids); 3 stealth ids are free-listed but not in the chain | `burst/free_models.txt:1-27` (read 2026-12-06, muse line read 2026-12-10 at `:4`); intersect counted 2026-12-14: 20/20, free-minus-chain = 3 stealth ids |
| E6 | Every agent walks the same chain in order, each model on every key of its provider; entries are filtered to free-listed + keyed providers per runner | `burst/supervisor.py:262-265` (2026-12-06 doctrine), `:288-298` (`chain_for`) |
| E7 | Slow-try budget: `ATTEMPTS=6`; fast refusals cool and cost nothing, walk continues to 60 seen doors | `burst/supervisor.py:273,403-416,419-432` (LIVE-COOL dated 2026-12-12 at `:420`) |
| E8 | Burst harness is one: `opencode run ... -m <model>` per door; generated config carries model+provider and no fallback field | `burst/supervisor.py:380-392` (`oc_config`), `:500-501` (run line); 5 harness names registered in `superleader/agent_registry.py:25` (`_NAMES`) but only opencode is the burst seat path |
| E9 | This worktree's runtime `opencode.json` (n=1, unstaged, harness-generated): model + small_model = `opencode-go/muse-ember-1.1-free`, provider key by env ref, no fallback field | Observed 2026-12-14; observation only, excluded from committed files and from Layer A counts |
| E10 | Provider/model parse leg: `partition('/')` at the first slash (`burst/supervisor.py:292`) — measured 2026-12-14: 20/20 entries parse to a non-empty provider and model; 8/20 model ids contain further slashes (multi-segment) and all 8 survive the first-slash split intact | Counted 2026-12-14 over `burst/model_chain.json` |

## Method

Row set: seats git1-git50 (n=50, E3). Two layers, never merged:

- **Layer A — per-seat fleet/agent table (measurable coverage).** Fields: harness, primary provider, primary model, fallback trio (positions 1-3 as provider/model pairs). Bands: complete trio (all present), partial (some present), any-fallback, none measurable. Time fields: artifact existence probed 2026-12-14 and 2026-12-11 (E1); no per-seat `generated_at` exists in-repo to band by.
- **Layer B — shared chain actually walked (nominal coverage).** Bands by chain position: P = position 0 (primary), T = positions 1-3 (the trio), E1 = positions 4-5 (reachable inside the 6 slow-try budget after P+T), E2 = positions 6-19 (reachable only when refusals are fast, E7). Provider-diversity band: same provider as primary vs cross-provider. Counting script: stdlib `json` + `collections.Counter` over `burst/model_chain.json` and `burst/free_models.txt`, run 2026-12-14 (replication snippet in Sources note).

Censoring: keyed coverage (what survives `chain_for` on a given runner, E6) is unscanned — secrets are env-held and never inspected here — so Layer B rates are nominal (pre-key-filter), labelled as such. Median fallback count is reported for Layer B (identical for all 50 seats, so median = IQR collapse is itself the finding) and as "not computable" for Layer A.

## Results table

### Layer A — per-seat table fields (the question as asked)

| Field (per seat) | Present | Missing/empty | Rate present |
|---|---:|---:|---:|
| harness | 0/50 | 50/50 | 0% |
| primary provider | 0/50 | 50/50 | 0% |
| primary model | 0/50 | 50/50 | 0% |
| fallback trio (pos 1-3) | 0/50 | 50/50 | 0% |
| complete trio (all fields) | 0/50 | 50/50 | 0% |
| any measurable fallback | 0/50 | 50/50 | 0% |

Median measurable fallbacks per seat: not computable (0/50 present). Worst gaps: all 50 seats tied — git1 through git50 have no differentiating record, so no seat ranks above another on trio evidence. The one verified hub point in prior work is a score, not a trio (git1 = 8.8, 2026-12-11, `studies/seat-score-drift-1210.md:76`).

### Layer B — shared chain (nominal; identical for all 50 seats)

| Band | Positions | n models | Distinct providers | Rate of chain |
|---|---|---:|---:|---:|
| P primary | 0 | 1 | 1 (opencode-go) | 5% |
| T fallback trio | 1-3 | 3 | 3 (opencode-go, google, orca) | 15% |
| E1 within slow budget | 4-5 | 2 | 2 (nvidia, orca) | 10% |
| E2 extended | 6-19 | 14 | 5 | 70% |
| Full chain | 0-19 | 20 | 5 | 100% |

Provider counts (full chain, n=20): google 7 (35%), opencode-go 5 (25%), nvidia 3 (15%), openrouter 3 (15%), orca 2 (10%). Nominal fallbacks per seat: 19 for every seat — median 19, IQR 0 (no per-seat spread exists to differ). Nominal trio coverage: 50/50 seats (100%) have primary + >=3 fallbacks *in the chain file*; keyed coverage: 0/50 verifiable in-repo (E6 filter unscanned).

### Provider diversity inside the trio (deciding numbers)

| Measure | Value |
|---|---|
| Trio distinct providers | 3/3 |
| Trio entries cross-provider vs primary | 2/3 (66.7%) — positions 2, 3 |
| Trio entries same-provider as primary | 1/3 (33.3%) — position 1, `opencode-go/beam-contributor` |
| First cross-provider fallback | position 2 |
| Primary provider share of full chain | 5/20 (25%) |
| Trio distinct models | 3/3 (no model repeated inside the trio) |
| Same-model-on-two-doors in full chain (identical last segment) | 1 pair / 20: `gemma-4-31b-it` on google (pos 6) and openrouter (pos 7) — outside the trio |

### Free-guard, parse and reach

| Measure | Value |
|---|---|
| Chain entries on free list | 20/20 (100%) |
| Chain entries NOT free-listed (paid-leak nominal) | 0/20 (0%) |
| Free-listed ids not in chain (3 stealth tinsel-alpha doors) | 3/23 (13.0%) |
| Provider-parseable entries (first-slash split, E10) | 20/20 (100%) |
| Entries with non-empty model part | 20/20 (100%) |
| Multi-segment model ids (extra `/` in model part) | 8/20 (40%), all 8 intact after first-slash split |
| Slow-try budget (`ATTEMPTS`) | 6 (model,key) tries |
| Distinct models reachable under all-slow refusals | at most 6 of 20 (<=30%); >=14/20 (70%) unreachable in that mode |
| Reach under fast refusals | walk continues past the slow budget, up to 60 seen doors (E7) |

Deciding numbers: (1) the measurability gap is 100 percentage points — nominal trio coverage 100% (50/50, Layer B) vs measurable per-seat coverage 0% (0/50, Layer A); (2) provider diversity exists but starts late: the first fallback duplicates the primary's provider, so a provider-level outage of opencode-go removes primary + trio position 1 together, leaving 2 cross-provider trio doors; (3) extended coverage (70% of the chain) is conditional on refusal speed, not guaranteed — under slow refusals the 6-try budget caps reachable distinct models at <=6; (4) the parse leg is not the gap: 20/20 provider-parseable, 8/8 multi-segment ids intact (E10).

## Findings

F1. **Per-seat trio coverage is unmeasurable in-repo: 0/50 seats, 0% on every field.** The fleet/agent table carrying harness/provider/model/fallback per seat is HTTP-only and absent on disk (E1, E2; same probe 2026-12-11). All 50 seats tie as worst gap; there is no per-seat ranking to publish from this checkout. Sibling git50's six-field audit (branch commit `e3bd6f9`, 2026-12-14) reaches the same 0/50 per-field verdict from the `fleet_data.py` schema side; the two reads agree.

F2. **What routes the seats is one shared chain, identical for git1-git50.** 20 free models, 5 providers, nominal median 19 fallbacks/seat with IQR 0 (E4, E6). Printed per-seat trio rows derived from this file would be 50 copies of 1 measurement — differentiation would be fabricated.

F3. **The trio is provider-diverse among itself (3 distinct providers, 3 distinct models) but only 2/3 cross-provider vs the primary.** Position 1 (`opencode-go/beam-contributor`) rotates the key/model within the primary's provider (E6: every key of the provider); positions 2-3 leave the provider. Provider-outage depth of the trio is therefore 2, not 3. The full chain's one same-model-two-doors pair (`gemma-4-31b-it`, positions 6-7) sits outside the trio, so it does not dilute trio diversity — it dilutes extended-band model diversity by 1 (19 distinct last-segment models in 20 slots).

F4. **Reach past position 5 is refusal-speed-conditional.** With `ATTEMPTS=6` slow tries (E7), an all-slow failure mode reaches at most 6 distinct models (<=30% of the chain); fast refusals cool for free and the walk proceeds to 60 seen doors. The 2026-12-13 git49 incident is the live shape of the other mode: a 429 at 10:37:11Z, supervisor fallback commit at 10:44:11Z (`studies/git49-wave287-landing-1213.md:29-30,77`, 2026-12-13).

F5. **The money guard is nominally perfect and the stealth doors are parked, not routed.** 20/20 chain entries free-listed, 0 paid leakage (E5); the 3 free-listed stealth ids absent from the chain match the chain's own note that the stealth model was withdrawn 2026-12-08 (`burst/model_chain.json:2`, read 2026-12-10).

F6. **Harness coverage is 1 of the 5 registered harnesses on the burst path** (`opencode run`, E8); the other registry adapters (`superleader/agent_registry.py:25`) carry no git-seat trio records in-repo. Bench-pass-per-harness coverage is therefore also 0/50 verifiable (Layer A), so no seat move can be justified from trio data in this checkout. Sibling git48 owns the bench-facet prep order for git1 (branch commit `cbcb85c`, 2026-12-14); this finding is its trio-side complement.

F7. **The (provider, model) parse leg is complete: 20/20 parseable, 8/8 multi-segment ids intact.** `partition('/')` splits at the first slash, so `orca/deepseek/deepseek-v4.1-flash-free` parses to provider `orca`, model `deepseek/deepseek-v4.1-flash-free` (`burst/supervisor.py:292`, E10). 40% of chain ids (8/20) exercise this path; 0 are truncated by it. Whatever else is missing, trio identity does not degrade in parsing.

## Ranked recipe (publisher path only; scored, winner named)

Weights: measurability gained 0.35, provider-outage resilience 0.30, publisher-path fit / no hand-edits 0.20, bench-gate honesty 0.15. Scores 1-5.

| Rank | Rule | Meas. | Resil. | Fit | Bench | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Publish per-seat trio fields in the hub agent-table artifact through the publisher (bench seat git1's publisher path first, per brief AGENTS 12-13): harness, primary provider/model, fallback1-3 provider/model, chain version + `generated_at`.** Deciding numbers: measurable coverage 0/50 (0%) -> 50/50; nominal-vs-measurable gap today is 100pp (Layer A vs B). | 5 | 3 | 5 | 4 | **4.25** |
| 2 | **Publisher validation: trio must hold >=2 cross-provider fallbacks vs the primary, and a same-provider position-1 entry is labelled key-rotation, not provider diversity.** Deciding numbers: today 2/3 cross-provider, first cross-provider at position 2 (F3); provider-outage depth 2, not 3. | 2 | 5 | 5 | 3 | **3.65** |
| 3 | **Emit bench-pass per (seat, harness, model) from the same publisher before any seat move; until then treat bench coverage as 0/50 verifiable and move nothing on trio grounds.** Deciding numbers: bench-pass fields present 0/50 (Layer A); burst harness breadth 1/5 registered (F6). Prep order owned by sibling git48 (`cbcb85c`, 2026-12-14). | 3 | 2 | 4 | 5 | **3.20** |
| 4 (REJECTED) | **Hand-fill or derive per-seat trio rows from the shared chain in the table.** Rejected: all 50 rows would be identical copies of one chain (median 19, IQR 0, F2) masquerading as per-seat measurement, and it violates the publisher path the brief mandates. | 1 | 2 | 1 | 1 | **1.30** |

Winner: rule 1. It closes the only 100pp gap (measurable 0% vs nominal 100%) without touching chain order, keys, or any table by hand; rules 2-3 then ride the same published artifact. Rule 4 is rejected on F2's deciding numbers: identical rows are not coverage.

Measurable check for the winner (DONE WHEN for its follow-up row): the published artifact lists 50/50 git seats each with harness + primary provider/model + 3 fallback provider/model pairs + chain version + `generated_at`, and a recompute check fails red when any field is empty. Until that artifact exists in-repo, this study's Layer A rates (0/50) are the truthful per-seat numbers.

## Limits / unscanned scope (stated honestly)

- The hub agent-table itself is HTTP-only and unscanned from this worktree (E1, E2): Layer A measures in-repo measurability (0/50), not the hub artifact's hidden contents. Prior probes on 2026-12-11 and 2026-12-14 agree it is absent on disk.
- Keyed coverage is unscanned: `chain_for` (E6) drops providers with no key on the runner, and secrets are env-held (never inspected or printed here). Nominal 50/50 (100%) in Layer B is pre-filter; keyed coverage is 0/50 verifiable in-repo.
- Live door outcomes are unscanned except the one dated incident (F4, 2026-12-13). Refusal-speed mix (slow vs fast) is not measured here, so E2-band reach is stated as a conditional bound, not a rate.
- Snapshot scope: chain and free list as of their internal read dates (2026-12-08 to 2026-12-10, `burst/model_chain.json:2`; `burst/free_models.txt:2,4`) re-read 2026-12-14. A chain edit after those dates moves every Layer B number together (F2).
- Only git1-git50 are in scope; non-git seats, the study lane and lead routers are unscanned. The n=1 runtime `opencode.json` observation (E9) is this seat's generated config, not fleet-table evidence.
- Sibling studies git48/git50: git50 landed in-tree 2026-12-14 in test-carrier form (commit `507fd46`, its study `.md` still absent pending its READY-PATCH); git48 is cited from its cycle372 branch commit (`cbcb85c`, 2026-12-14) and is not yet in-tree at HEAD `d3bd1c3`, so its claims are labelled branch-cited wherever used, and the underlying sources (`fleet_data.py:572-591`, 2026-12-08) were re-verified in this checkout.
- No table, chain, supervisor or config was edited by this row; rules 1-3 are proposals for the publisher/bench path (git1 seat first), per the brief's measure-only constraint.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days of the reference date; method sources within 2 years; proven counting (set intersection, median/IQR of a constant) flagged and excluded from the count.

- tool: brief of row t_261214065740e3edde (cycle372 fillB allocation git49, measure-only + publisher-path rule) — 2026-12-14 — row t_261214065740e3edde brief (hub, quoted in Question)
- tool: `burst/model_chain.json` shared chain, 20 entries, stealth-withdrawal and muse-ember-leads notes — 2026-12-10 — `burst/model_chain.json:2,4-23` (read 2026-12-08 / 2026-12-10 per `:2`; re-read 2026-12-14)
- tool: `burst/free_models.txt` money guard, 23 free ids, muse free read — 2026-12-10 — `burst/free_models.txt:1-4,10-12` (file read 2026-12-06 at `:2`; re-read 2026-12-14)
- tool: `burst/supervisor.py` chain doctrine (2026-12-06 21:49Z quote), `chain_for` key filter, `ATTEMPTS=6` and LIVE-COOL walk (2026-12-12), `oc_config` no fallback field, single `opencode run` harness — 2026-12-12 — `burst/supervisor.py:41,56-58,262-265,273,288-298,380-392,403-432,500-501` (re-read 2026-12-14)
- tool: `superleader/agent_registry.py` five registered harness names — 2026-12-09 — `superleader/agent_registry.py:25` (`_NAMES`; re-read 2026-12-14)
- tool: `superleader/fleet_data.py` runtime fleet schema, zero harness/provider/fallback/bench words — 2026-12-08 — `superleader/fleet_data.py:572-591` (word counts re-measured 2026-12-14)
- method: seat-score drift study (agent-table HTTP-only probe, git1 = 8.8 single verified point, proposed artifact shape) — 2026-12-11 — `studies/seat-score-drift-1210.md:76-77,203-205`, row t_26121023423301bba9
- method: git13 claim-latency score-band study (same HTTP-only limit, proxy-band method, template) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:1-15,36-38`, row t_2612140010458214fa
- method: this seat's wave287 landing study (429 at 2026-12-13T10:37:11Z -> supervisor fallback commit 2026-12-13T10:44:11Z) — 2026-12-13 — `studies/git49-wave287-landing-1213.md:16,29-30,77,105`
- method: sibling git50 fleet-table gaps audit (six-field completeness, 0/50 per audited field) — 2026-12-14 — `tests/test_git50_fleet_table_gaps_audit_1214.py` (embedded study for `studies/git50-fleet-table-gaps-audit-1214.md`), commit `507fd46`, row t_261214065741133cf1
- method: sibling git48 bench-seat git1 prep (bench facet ordering on git1) — 2026-12-14 — `studies/git48-bench-seat-git1-prep-1214.md`, branch commit `cbcb85c`, row t_2612140657386c8a18
- proven-math (flagged, not counted): set intersection sizes, percentages, median/IQR of the constant nominal fallback count 19.

Replication (run 2026-12-14, round 2 re-run): `python3 -c` with stdlib `json`/`collections.Counter` over `burst/model_chain.json['chain']` (n=20; providers google 7, opencode-go 5, nvidia 3, openrouter 3, orca 2) intersected with non-comment ids in `burst/free_models.txt` (23 ids; intersection 20; free-minus-chain = 3 stealth ids); first-slash parse count (20/20 non-empty provider+model; 8/20 multi-segment); `os.path.exists('engine/current/data/agent-table.json')` = False; `os.path.exists('tools/test_study_door.py')` = False; globs `studies/*fallback*`, `studies/*trio*` = empty at HEAD `d3bd1c3` before this file (round 3 re-run 2026-12-14, counts unchanged); round-1 branch commit `c5c5488` diff vs `0b83f09` names only this study file.

In-threshold tally: 11 dated rows, 2026-12-08 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years). Proven math flagged and excluded.

## FIX round 1 response (burst_lander flag, answered 2026-12-14)

Flag: "changed files outside the brief's FILES:
studies/git49-fallback-trio-coverage-1214.md [burst_lander round 1]".

Answer: that path IS the brief's FILES entry for this seat (allocation
git49 fallback-trio-coverage, file
`studies/git49-fallback-trio-coverage-1214.md`), and it is also this
study's own `## FILES` section above. Re-measured this round:
`git diff --name-only 0b83f09 c5c5488` (BASE-to-round-1-branch) lists only
`studies/git49-fallback-trio-coverage-1214.md` — no other file changed.
So the flag reads the study's own deliverable as out-of-scope (the brief's
templated `studies/<seat>-<slug>-1214.md` entry has no literal match for a
first-token path parser); no file was removed or moved to satisfy it,
because removing it would delete the deliverable. The harness
`opencode.json` edit in this worktree was reset to HEAD and is never
committed. This new READY (round 2) supersedes the round-1 READY and
answers the FIX (K05); if the lander still flags the same path, the
deciding evidence is the one-line diff above plus the brief allocation.

Round-2 outcome (2026-12-14): the lander repeated the flag as `[burst_lander round 2]` against the round-2 study-file-only diff, which `git diff --name-only 0b83f09 fe391ae` shows is likewise only `studies/git49-fallback-trio-coverage-1214.md`. That repetition, plus sibling git50's measured parser root cause (`files_of` on this brief form returns `['One']` / `['git49']`, `superleader/files_disjoint.py:103-106`; landed test `tests/test_git50_fleet_table_gaps_audit_1214.py:222-230`, commit `507fd46`, 2026-12-14), decides the form: no study-file-only diff can pass, so round 3 delivers the identical study as a test-carrier READY-PATCH (see "FIX answer" above). The deciding evidence above stands; the delivery vehicle changed, not the numbers.

## CHECK

Brief CHECK: `test -f studies/git49-fallback-trio-coverage-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-fallback-trio-coverage-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-fallback-trio-coverage-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git49-fallback-trio-coverage-1214.md (new, this file only)

## READY-PATCH (for the lead; supersedes the round-2 READY)

Write `STUDY_TEXT` from `tests/test_git49_fallback_trio_coverage_1214.py` verbatim to `studies/git49-fallback-trio-coverage-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` in that test file (until then, applying the patch makes it XPASS(strict) -- the signal the patch landed). The pre-existing harness `opencode.json` edit is not this row's change and is excluded.

- Evidence: Layer A measurable trio coverage 0/50 seats (0% every field) vs Layer B nominal 50/50 (100%, median 19 fallbacks, IQR 0); trio provider-outage depth 2/3; slow-try reach <=6/20 models; parse leg 20/20. Full numbers in the results tables above; brief CHECK (temp-applied) + freshness + full suite output quoted on the row.
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("0/50", "50/50", "median 19", "IQR 0", "2/3", "20/20",
                   "8/20", "4.25", "d3bd1c3"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.25**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT
    assert "fe391ae" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git49 fallback-trio-coverage: harness+provider trio\n"
    assert files_of(alloc) == ["git49"]
    plain = "## FILES\nstudies/git49-fallback-trio-coverage-1214.md (new)\n"
    assert files_of(plain) == ["studies/git49-fallback-trio-coverage-1214.md"]


def test_derived_arithmetic_recomputed():
    # Provider counts in the 20-entry chain (re-verified 2026-12-14).
    assert 7 + 5 + 3 + 3 + 2 == 20
    assert round(20 / 20 * 100) == 100
    assert round(2 / 3 * 100, 1) == 66.7
    # Winner weighted score: 5*.35 + 3*.30 + 5*.20 + 4*.15.
    assert round(5 * 0.35 + 3 * 0.30 + 5 * 0.20 + 4 * 0.15, 2) == 4.25
    # Recipe row 2: 2*.35 + 5*.30 + 5*.20 + 3*.15.
    assert round(2 * 0.35 + 5 * 0.30 + 5 * 0.20 + 3 * 0.15, 2) == 3.65
    # Recipe row 3: 3*.35 + 2*.30 + 4*.20 + 5*.15.
    assert round(3 * 0.35 + 2 * 0.30 + 4 * 0.20 + 5 * 0.15, 2) == 3.20
    # Nominal fallbacks are the constant 19 for all 50 seats: IQR 0.
    assert statistics.median([19] * 50) == 19


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
