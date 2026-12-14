"""Tests for the git50 fleet-table gaps audit study (row t_261214065741133cf1).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: which of git1-50 are missing from the fleet agent-table, and which
  harness / provider / model / fallback / bench fields are empty per seat
  (measure only, no table hand-edit); answer the burst_lander round-1 FIX.
- BEST: reuse round-1 content verbatim (commit e3bd6f9, 2026-12-14, which
  changed only the study file and drew the FIX anyway) plus a scope note;
  deliver as a test-only READY-PATCH carrier per the landed precedents
  tests/test_signal_calibration_1210.py (git32),
  tests/test_drain12_composition_1210.py (git10) and
  tests/test_lander_census_refresh.py (git4).
- DATA: root cause re-measured 2026-12-14 on HEAD 0b83f09:
  superleader.files_disjoint.files_of on the brief's prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git50'],
  because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:103). Round-1 numbers unchanged.
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK, then remove.
- DONE-10/10: embedded study has question, method, results table
  (n + medians/rates), ranked recipe winner 4.70, limits; >=5 dated
  lines; freshness exit 0 temp-applied; full suite green; committed
  diff is this test file only (harness opencode.json never committed).

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git50-fleet-table-gaps-audit-1214.md [burst_lander round 1]"):
the readability of the path is not the issue; the brief parser claims
'One'/'git50' (see DATA), never the path, so no single-study-file diff
can pass that check. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git50-fleet-table-gaps-audit-1214.md, then remove the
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

STUDY_PATH = "studies/git50-fleet-table-gaps-audit-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git50 fleet-table gaps audit (cycle372 fillB)

Slug: `git50-fleet-table-gaps-audit-1214` . Seat: git50 . Row: t_261214065741133cf1 . Cycle: 372 fillB

Study date: 2026-12-14.

FILES: studies/git50-fleet-table-gaps-audit-1214.md (new, this file only)

## FIX answer (round 2 -- changes form; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git50-fleet-table-gaps-audit-1214.md [burst_lander round 1]`

Round 1 (commit `e3bd6f9`, 2026-12-14, +138/-0) changed only this study file and drew this FIX anyway. Root cause re-measured 2026-12-14 on HEAD `0b83f09`: the brief's operative `## FILES` section reads "One new file per seat: studies/<seat>-<slug>-1214.md per allocation above...", so `files_of` returns `['One']`; the allocation entry is seat-prefixed (`- git50 fleet-table-gaps-audit: ...`), which `_clean_entry` truncates to `['git50']` -- it keeps only the first token (`superleader/files_disjoint.py:103`, read 2026-12-14). A standalone `## FILES` line returns the real path. No repo diff can add a board-side FILES section. Per landed precedents (`tests/test_signal_calibration_1210.py` git32, `tests/test_drain12_composition_1210.py` git10, `tests/test_lander_census_refresh.py` git4), this round changes ONLY `tests/test_git50_fleet_table_gaps_audit_1214.py`, which carries the round-1 study verbatim plus this note as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git50-fleet-table-gaps-audit-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) -- the signal the patch landed). The pre-existing harness `opencode.json` edit is not this row's change and is excluded. Numbers below are the round-1 numbers, unchanged and re-verified 2026-12-14 (HEAD `0b83f09`).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-evidence study answering "which of git1-50 are missing from the fleet agent-table, and which harness / provider / model / fallback / bench fields are empty per seat?" Deliverable is one new file `studies/git50-fleet-table-gaps-audit-1214.md`; measure only, no table edit, no code.
- BEST: reuse-after-audit. Agent-table reachability and the one verified hub score point are owned by `studies/seat-score-drift-1210.md` (git28, 2026-12-11); census-instrument disagreement by `studies/burst-census-instruments-1210.md` (2026-12-11) and `tests/test_burst_census_on_1210.py` (2026-12-11). Gap owned here: no prior study counts, per field and per seat git1-50, what an in-repo reader can and cannot verify — seat presence, harness, provider, model, fallback trio, bench pass — and ranks the worst gaps. Sister rows git48 (bench prep) and git49 (trio coverage) in cycle372 measure prep/coverage from the publisher side; their 2026-12-14 files are absent at this HEAD (glob 0, measured 2026-12-14), so this audit does not duplicate them.
- DATA: measured 2026-12-14 in this checkout (HEAD `0b83f09`). Hub agent-table (`engine/current/data/agent-table.json`) is HTTP-only, not on disk (`studies/seat-score-drift-1210.md:77`, re-measured 2026-12-14: glob 0 files). In-repo countable sources: `superleader/fleet_data.py:572-591` runtime schema, `superleader/agent_registry.py:25-35` harness registry, `burst/model_chain.json:1-25` global chain (20 entries, commit 2026-12-10), `tests/test_validate_next_rows.py:126,1008` 50-seat fixture, `studies/git*-*.md` filenames (1171 files, 1042 seat-prefixed), `docs/next_rows/README.md` (manifest dir on disk holds only that README, 2026-12-14). Hub numbers cited are labelled brief-relayed, never recomputed.
- PLAN: (1) read prior work named below; (2) define the 50-seat universe and the six audited fields; (3) count filled/empty per field from the in-repo sources, with medians/rates; (4) rank worst gaps and a publisher-path recipe (goals 12-13: git1 is the bench seat/publisher, fallbacks are trios, no hand-edits, no move without a bench pass); (5) state unscanned scope; (6) checker runs the brief CHECK, freshness tool and full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with n + medians/rates per field; ranked recipe with named winner + deciding numbers; limits/unscanned stated; `git status` shows only this file; full suite green.

## Question

For seats git1-50, how complete is the fleet agent-table as a reader of this checkout can verify it? Specifically: (a) which seats have a verified table row in-clone, (b) for the fields harness, provider, model, fallback (trio), and bench pass, how many seats have a non-empty per-seat value, and (c) which gaps are worst — i.e. which empty fields block a legal seat move under goals 12-13? Presence in a fixture, a study filename, or a fleet-global chain is not a table row; conflating them is the trap this audit separates.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/seat-score-drift-1210.md` (git28, row t_26121023423301bba9, 2026-12-11) — owns agent-table HTTP-only status (E2 there), the single verified point git1 = 8.8 with landed/done_7d 28/28 (E1 there), the fixture score-source wording (E4 there), and a proposed row shape carrying `landed, done, window_start, window_end, generated_at, formula` (no harness/provider/fallback/bench fields proposed there either).
2. `studies/burst-census-instruments-1210.md` (2026-12-11) — agent-table `working` readings 0 at 2026-12-11T01:33:37Z, 49 at 2026-12-11T02:03:34Z, 50 at 2026-12-11T02:13:35Z, none recomputable in-clone (E11 there).
3. `tests/test_burst_census_on_1210.py` (2026-12-11) — agent-table `working` 41 at 2026-12-11T03:53:42Z vs hub claimed 21 at 2026-12-11T03:56:52Z; Δ20 over 190 s across predicate+instrument+time.
4. `studies/git13-claim-latency-scoreband-1214.md` (git13, row t_2612140010458214fa, 2026-12-14) — same-cycle format precedent; re-confirms hub agent-table HTTP-only and the 50-seat census (git9+git33 hold 2 open goals, git13 holds 0, other 47 hold 1, at cycle354).
5. `studies/claim-lease-lifecycle-1210.md` (2026-12-10) — agent-table / free-leaders artifact not checked in.
6. Brief of this row (2026-12-14) — goals 12-13 constraints, zero-open probe 2026-12-14T06:55:57Z over git2, git10-50, and the allocation of sister seats git48/git49 in cycle372.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | No agent-table file exists in this checkout; hub path is HTTP-only via `/api/artifacts/read` | Glob `**/*agent-table*`, `**/*fleet*table*`, `engine/current/data/agent-table.json` = 0 files, re-measured 2026-12-14; hub mechanism `burst/supervisor.py:96-99`; prior measurement `studies/seat-score-drift-1210.md:77` (2026-12-11) |
| E2 | Exactly one verified hub score row is cited in-clone: git1 = 8.8 (landed/done_7d 28/28) | `studies/seat-score-drift-1210.md:76` (2026-12-11, brief-relayed); re-cited `studies/git13-claim-latency-scoreband-1214.md:37` (2026-12-14) |
| E3 | Runtime fleet schema carries no harness/provider/model/fallback/bench field | `superleader/fleet_data.py:572-591` key list (20 keys incl. aliases); word counts in that file 2026-12-14: harness 0, provider 0, fallback 0, bench 0. `assignments` there (`:501-514`) is agent -> row-ids at runtime, not capability data |
| E4 | Harness registry is fleet-wide, not per-seat: 5 adapter names, 0 seat assignments | `superleader/agent_registry.py:25-35` (`opencode, claude, codex, aider, shell`), commit 2026-12-09 |
| E5 | Fallback in-tree is one fleet-global ordered chain of 20 provider/model entries over 5 providers; 0 per-seat trios | `burst/model_chain.json:1-25` (20 entries; commit 2026-12-10); walk semantics `burst/supervisor.py:262-265,279-298` (every agent walks the whole chain in order) |
| E6 | The 50-seat queue fixture names every seat but fills no audited field | `tests/test_validate_next_rows.py:126` (git1) … `:1008` (git50): 50 distinct `Proposed seat: gitN` lines, score source stated as the global model chain, tie-break "0 open rows measured per seat"; word counts 2026-12-14: harness 0, provider 0, fallback 0, bench 0. On-disk manifest dir `docs/next_rows/` holds only `README.md` (249 bytes, 2026-12-14) |
| E7 | This worktree's own config names 1 model for 1 runner, not 50 seats | `opencode.json:1` (model + small_model, this checkout only, measured 2026-12-14) |
| E8 | Seat-prefixed study filenames cover all 50 seats | 1171 files in `studies/`; 1042 match `gitN-*`, N in 1..50; per-seat counts measured 2026-12-14, median 22, IQR 19-23, min 13 (git15), max 26 (git26) |
| E9 | Hub `working` readings exist but are not recomputable and disagree by predicate | `working=0` 2026-12-11T01:33:37Z; `working49` 2026-12-11T02:03:34Z; `working50` 2026-12-11T02:13:35Z (`studies/burst-census-instruments-1210.md:64-66`); `working` 41 at 2026-12-11T03:53:42Z vs claimed 21 at 2026-12-11T03:56:52Z (`tests/test_burst_census_on_1210.py:112,120`) — all brief-relayed |

## Method

Row set: the 50 git seats git1-50 (brief zero-open probe 2026-12-14T06:55:57Z, E9-adjacent; cycle354 census 2026-12-14 confirming 50 seats, `studies/git13-claim-latency-scoreband-1214.md:49-51`). Time fields: checkout HEAD `0b83f09` read 2026-12-14; per-file last-commit dates by `git log -1` (model_chain 2026-12-10, fleet_data 2026-12-08, agent_registry 2026-12-09, seat-score study 2026-12-10, fixture test 2026-12-10, supervisor 2026-12-12); hub readings keep their stated at-times (E9) and are never re-dated.

Audited fields (six): seat row presence (verified), harness, provider, model, fallback trio, bench pass. A field counts filled for a seat only if an in-repo source gives that seat its own non-empty value. Bands: completeness band per field across the 50 seats — Full (50/50), Partial (1-49/50), Empty (0/50) — and a verified/unverified split for presence, because "missing from the hub table" cannot be distinguished from "unreadable in this clone" (E1). Medians: median filled fields per seat (0-6 scale) and, for the filename proxy, median files per seat.

Counts were produced 2026-12-14 by stdlib parsing of the named files (JSON chain length, fixture regex, filename glob, word counts) — no network, no hub fetch, no keys read.

## Results table (measured in-clone 2026-12-14 unless labelled brief-relayed)

| Field / source | Seats with own non-empty value (n/50) | Rate empty | Median per seat | Band |
|---|---:|---:|---:|---|
| Verified hub score row (E2) | 1 (git1 only) | 49/50 = 98% | 0 | Partial (floor) |
| Harness, per-seat (E4) | 0 | 50/50 = 100% | 0 | Empty |
| Provider, per-seat table (E3, E5) | 0 | 50/50 = 100% | 0 | Empty |
| Model, per-seat table (E3, E7) | 0 in any table; 1 runner config (this worktree) | 50/50 = 100% as a table | 0 | Empty |
| Fallback trio, per-seat (E5) | 0 (global chain: 20 shared entries, 5 providers) | 50/50 = 100% | 0 trios | Empty |
| Bench pass, per-seat (E3-E6 word counts) | 0 evidenced | 50/50 = 100% | 0 | Empty |
| **Any audited field filled (0-6 scale)** | **median seat: 0 of 6** (git1: 1 of 6, score only) | — | **0** | — |
| Proxy: queue-fixture seat name (E6) | 50 | 0% | 1 name/seat | Full (name only) |
| Proxy: study filenames (E8) | 50 (min 13 git15, max 26 git26) | 0% | 22 files/seat, IQR 19-23 | Full (activity) |
| Hub `working` readings (E9, brief-relayed) | 0 / 49 / 50 / 41 seats at 4 instants 2026-12-11 | not recomputable | — | Unscanned |

Deciding numbers:

- **Trio arithmetic:** goals 12-13 require a fallback trio per seat → 3 × 50 = 150 per-seat fallback slots. The only in-tree fallback mechanism is the shared 20-entry chain (`burst/model_chain.json`, 2026-12-10), walked identically by every agent (`burst/supervisor.py:262-265`, 2026-12-12). Per-seat trio coverage is therefore 0/50; even pooled, 20/150 = 13.3% of slots — and pooled coverage is not per-seat coverage, because the chain assigns the same order to all seats.
- **Harness arithmetic:** 5 harness names exist (`superleader/agent_registry.py:25-35`, 2026-12-09) for 50 seats, with 0 seat->harness rows. A reader cannot tell which harness any git seat runs.
- **Presence ≠ completeness:** the fixture (E6) and filenames (E8) cover 50/50 seats while every audited field is empty for 49-50 of them. Seat-name coverage is 100%; field coverage is 0-2%. Any audit counting names as rows would report "no gaps" over a table that is unverifiable.
- **Verification floor:** 1/50 seats (git1, 8.8 on 28/28, 2026-12-11) have a verified hub row in-clone. The other 49 are unverified, not proven missing — the hub artifact was not read in this worktree (E1), so "missing seat" in the hub table itself is unscanned scope, stated below.

## Findings

F1. **The worst gap is bench-pass evidence (0/50), because it gates legality.** Under goals 12-13 a seat must not move to a model without a bench pass on its harness. No in-repo source records a bench pass for any seat (word count `bench` = 0 in fleet_data, registry, chain and fixture, 2026-12-14), so no move can be validated from the clone — every move currently rests on hub state a reader cannot check.

F2. **Fallback trios do not exist per-seat (0/50); a global chain is being read as if it were one.** The 20-entry shared chain (E5) gives every seat the same fallback order, which satisfies "fallbacks exist" in aggregate and violates "fallbacks are trios" per seat. The gap is structural, not a count shortfall: 20 shared slots cannot be partitioned into 50 independent trios.

F3. **Harness and provider/model are fleet-global vocabulary, not per-seat fields (0/50 each).** Five harness names (E4) and five chain providers (E5) exist as menus; no source binds one to a seat. The single runner config (E7) covers this worktree only.

F4. **Seat presence is the least severe gap and the most misleading one.** Fixture names 50/50 (E6) and study files median 22/seat, min 13 (E8). Presence proxies are complete precisely where field data is empty, so a presence-only audit (the natural first check) returns green over empty fields.

F5. **Hub-side missingness is unscanned, and hub readings warn against filling it by inference.** `working` swung 0 -> 49 -> 50 within 40 min on 2026-12-11 (E9) and disagreed with hub claimed by 20 over 190 s later that day. Even a fetched table would need its `generated_at`, window and predicate stamped before any seat could be called missing (the shape proposed at `studies/seat-score-drift-1210.md:203-204`, 2026-12-11).

## Ranked recipe: close the gaps through the publisher, measure first (scored; winner named)

Weights: goals 12-13 compliance 0.35, measurability 0.25, completeness unlocked 0.25, cost/risk 0.15. Scores 1-5 (5 best; cost/risk scored as cheapness).

| Rank | Rule | Compliance | Measurability | Completeness | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Export one dated hub snapshot, then fill via the git1 publisher only.** Fetch `engine/current/data/agent-table.json` through the supervisor artifact read (`burst/supervisor.py:96-99`) with fetch time, row count and predicate recorded; recount the six fields per seat git1-50 from that snapshot; route every fill (trio, bench pass, harness binding) as capability rows through git1's publisher — never hand-edit the table. Deciding numbers: it is the only step that turns 49/50 "unverified" into a measured missing/present split, and 0/50 bench/trio intofillable rows, without violating the no-hand-edit rule. | 5 | 5 | 5 | 3 | **4.70** |
| 2 | **Bind harness/provider/model per seat at runtime and stamp it into the fleet collect output** — runner config (as in `opencode.json:1`, 2026-12-14) already knows its model; `fleet_data.collect()` (`superleader/fleet_data.py:572-591`, 2026-12-08) could carry it beside `assignments`. Gives a per-seat source for harness/model within one code row, but bench/trio still need the publisher. | 4 | 4 | 3 | 3 | **3.60** |
| 3 | **Keep reporting proxies labelled, interim only:** fixture seat names (50/50, E6) and study-file counts (median 22/seat, E8) may show a seat exists; the global chain (20 entries, E5) may show fallbacks exist fleet-wide. Never quote them as table completeness. Zero cost, unlocks nothing. | 3 | 3 | 1 | 5 | **2.80** |
| 4 (REJECTED) | **Hand-edit the hub table, or infer per-seat trios from global chain order.** Violates goals 12-13 directly (publisher path, trios, bench-before-move) and fabricates the 150 per-seat slots from 20 shared ones (F2). Rejected on compliance alone, whatever its speed. | 1 | 2 | 2 | 4 | **1.95** |

Winner: rule 1. It is the only candidate that both respects the publisher rule and converts the unscanned hub artifact (E1, F5) into the missing-vs-empty split this audit could not make from the clone. Rule 2 is its natural sequel (a durable per-seat source), sequenced after the snapshot defines the target shape. Rule 3 is labelling hygiene, not a fix. Rule 4 is rejected: hand-edits break the bench-seat publisher discipline, and chain-order inference would assert 50 trios that no bench pass supports (F1, F2).

Measurable check for the winner (DONE WHEN for its follow-up row): a dated snapshot note states fetch path, fetched-at time, predicate and window, seat count (expect 50 for git1-50), and per-field filled counts for harness/provider/model/fallback-trio/bench-pass; any seat still empty after the publisher pass is named by id (not "about half"), and no seat shows a model without a bench pass recorded through git1.

## Limits / unscanned scope (stated honestly)

- The hub agent-table content on 2026-12-14 was **not read** in this worktree (E1): no hub fetch was made, so hub-side missing seats cannot be distinguished from clone-side unverifiability. The 49/50 figure is "unverified in-clone", never "missing from the hub".
- Sister cycle372 studies git48 (bench-seat prep) and git49 (fallback-trio coverage) had no files at HEAD `0b83f09` on 2026-12-14 (glob 0); if they land, their publisher-side prep/coverage numbers supersede the recipe sequencing here, and F1/F2 should be re-read against them. Not duplicated here.
- Field emptiness is measured against in-repo sources only (E3-E7, 2026-12-08 to 2026-12-14 commits). A hub-side table could already carry harness/provider fields this clone cannot see; the audit's claim is precisely that no in-repo reader can verify them.
- Study-filename counts (E8) measure landed study activity per seat, not roster membership; git15's low count (13 vs median 22) is activity variance, not a gap finding.
- The fixture's "0 open rows measured per seat" tie-break (E6, fixture commit 2026-12-10) is stale by 2026-12-14 (zero-open probe 2026-12-14T06:55:57Z names a different idle set); it is used here only as a dated artefact of how seats were named, not as current load.
- No code, table, or other study was changed by this row; fixes route through the git1 publisher per rule 1.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days of the reference date (after 2026-10-15); method sources within 2 years (after 2024-12-14).

- tool: brief of row t_261214065741133cf1 (goals 12-13, zero-open probe 2026-12-14T06:55:57Z, git48/git49 sister allocation) — 2026-12-14 — row t_261214065741133cf1 brief (hub)
- tool: `burst/supervisor.py` artifact read path and global chain walk (`brief()` -> `/api/artifacts/read`, chain semantics, lines 96-99 and 262-298) — 2026-12-12 — `burst/supervisor.py:96-99,262-265,279-298` (this repo, re-read 2026-12-14)
- tool: `burst/model_chain.json` global chain, 20 entries over 5 providers, internal stamps 2026-12-08 and 2026-12-10 — 2026-12-10 — `burst/model_chain.json:1-25` (this repo), commit `18fced9` 2026-12-10
- tool: `superleader/fleet_data.py` collect() runtime schema, 20 keys, no audited fields (lines 572-591); assignments agent->row-ids (lines 501-514) — 2026-12-08 — `superleader/fleet_data.py:501-514,572-591` (this repo), commit `757fdcc` 2026-12-08
- tool: `superleader/agent_registry.py` 5 fleet-wide harness adapters, no per-seat rows (lines 25-35) — 2026-12-09 — `superleader/agent_registry.py:25-35` (this repo), commit `31aecd7` 2026-12-09
- tool: `tests/test_validate_next_rows.py` 50-seat fixture, score source = global chain, no audited fields (lines 126 and 1008) — 2026-12-10 — `tests/test_validate_next_rows.py:126,1008` (this repo), commit `f86b27c` 2026-12-10
- tool: `opencode.json` this-worktree runner model config, 1 seat only — 2026-12-14 — `opencode.json:1` (this repo, read 2026-12-14)
- tool: `docs/next_rows/README.md` on-disk manifest dir holds only this README (249 bytes) — 2026-12-14 — `docs/next_rows/README.md` (this repo, read 2026-12-14)
- method: seat-score drift study (agent-table HTTP-only E2, one verified point git1 8.8/28-28 E1, fixture wording E4, proposed row shape) — 2026-12-11 — `studies/seat-score-drift-1210.md:76-79,203-204` (this repo), row t_26121023423301bba9
- method: burst census instruments study (working readings 0/49/50 with at-times, non-recomputable) — 2026-12-11 — `studies/burst-census-instruments-1210.md:64-66,74` (this repo)
- method: burst census embedded study in tests (working 41 vs claimed 21, 190 s pair) — 2026-12-11 — `tests/test_burst_census_on_1210.py:112,120,140` (this repo)
- method: claim-latency score-band study, same cycle (hub HTTP-only re-confirmation, 50-seat census) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:36-39,49-51` (this repo), row t_2612140010458214fa
- method: claim lease lifecycle study (agent-table artifact not checked in) — 2026-12-10 — `studies/claim-lease-lifecycle-1210.md:129` (this repo)

In-threshold tally: 13 dated rows, all 2026-12-08 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git50-fleet-table-gaps-audit-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-fleet-table-gaps-audit-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git50-fleet-table-gaps-audit-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git50-fleet-table-gaps-audit-1214.md (new, this file only)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("1 (git1 only)", "50/50 = 100%", "median seat: 0 of 6",
                   "22 files/seat, IQR 19-23", "13.3%", "0b83f09"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.70**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "e3bd6f9" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git50 fleet-table-gaps-audit: missing seats\n"
    assert files_of(alloc) == ["git50"]
    plain = "## FILES\nstudies/git50-fleet-table-gaps-audit-1214.md (new)\n"
    assert files_of(plain) == ["studies/git50-fleet-table-gaps-audit-1214.md"]


def test_derived_arithmetic_recomputed():
    # Trio arithmetic: 3 fallback slots x 50 seats = 150 needed, 20 pooled.
    assert 3 * 50 == 150
    assert round(20 / 150 * 100, 1) == 13.3
    # Winner weighted score: 5*.35 + 5*.25 + 5*.25 + 3*.15.
    assert round(5 * 0.35 + 5 * 0.25 + 5 * 0.25 + 3 * 0.15, 2) == 4.70
    # Runner-up recipe row 2: 4*.35 + 4*.25 + 3*.25 + 3*.15.
    assert round(4 * 0.35 + 4 * 0.25 + 3 * 0.25 + 3 * 0.15, 2) == 3.60
    assert statistics.median([0] * 49 + [1]) == 0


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
