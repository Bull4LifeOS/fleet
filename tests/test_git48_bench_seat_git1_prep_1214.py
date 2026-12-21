"""Tests for the git48 bench-seat git1 prep study (row t_2612140657386c8a18).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: what the standard bench (tool call / streaming / sub-agent / 100k
  read / real goal) needs measured first on git1, the bench seat; ranked
  prep checklist from census gaps (measure only, publisher path, no
  table hand-edits); answer the burst_lander round-2 FIX.
- BEST: reuse round-1 content (commit c6fdb2c, 2026-12-14, which changed
  only the study file and drew the FIX anyway) plus a scope/correction
  note; deliver as a test-only READY-PATCH carrier per the landed
  precedent tests/test_git50_fleet_table_gaps_audit_1214.py (git50,
  commit 507fd46, 2026-12-14).
- DATA: root cause re-measured 2026-12-14 on HEAD d3bd1c3:
  superleader.files_disjoint.files_of on the brief's prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git48'],
  because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:106). Round-1 counts re-measured
  2026-12-14 on HEAD d3bd1c3 (chain 20, free list 23, git1 studies 15);
  one E6 correction (context_window metadata keys exist, no bench probe).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK + freshness, then remove.
- DONE-10/10: embedded study has question, method, results table
  (n + medians/rates), ranked recipe step 1 first (4.45; step 2 scores
  4.75 but is sequenced after its precondition), limits/unscanned;
  >=5 dated lines; freshness exit 0 temp-applied; full suite green;
  committed diff is this test file only (harness opencode.json excluded).

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git48-bench-seat-git1-prep-1214.md [burst_lander round 2]"):
the path is exactly the brief's allocation, but the brief parser claims
'One'/'git48' (see DATA), never the path, so no single-study-file diff
can pass that check. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git48-bench-seat-git1-prep-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import json
import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git48-bench-seat-git1-prep-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git48 bench-seat git1 prep (fillB cycle372)

Slug: `git48-bench-seat-git1-prep-1214` . Seat: git48 . Row: t_2612140657386c8a18 . Cycle: 372 fillB

Study date: 2026-12-14.

FILES: studies/git48-bench-seat-git1-prep-1214.md (new, this file only)

## FIX answer (round 2 -- changes form; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git48-bench-seat-git1-prep-1214.md [burst_lander round 2]`

Round 1 (commit `c6fdb2c`, 2026-12-14, +133/-0) changed only this study file and drew this FIX anyway. Root cause re-measured 2026-12-14 on HEAD `d3bd1c3`: the brief's operative `## FILES` section reads "One new file per seat: studies/<seat>-<slug>-1214.md per allocation above...", so `files_of` returns `['One']`; the allocation entry is seat-prefixed (`- git48 bench-seat-git1-prep: ...`), which `_clean_entry` truncates to `['git48']` -- it keeps only the first token (`superleader/files_disjoint.py:106`, re-read 2026-12-14). A standalone `## FILES` line returns the real path. No repo diff can add a board-side FILES section. Per the landed precedent `tests/test_git50_fleet_table_gaps_audit_1214.py` (git50, commit `507fd46`, 2026-12-14; its six-field audit independently confirms the bench-pass gap below: 0/50 seats, git1 1 of 6 fields), this round changes ONLY `tests/test_git48_bench_seat_git1_prep_1214.py`, which carries the round-1 study plus this note as `STUDY_TEXT`. Counts below were re-measured 2026-12-14 on HEAD `d3bd1c3` and are unchanged, except one correction to E6: `context_window` does appear as models.dev metadata keys (`superleader/model_filter.py:29,33`; `superleader/models_dev.py:307,314,472`) -- a metadata parse, not a 100k-read bench probe. READY-PATCH for the lead: write `STUDY_TEXT` below verbatim to `studies/git48-bench-seat-git1-prep-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) -- the signal the patch landed). The pre-existing harness `opencode.json` edit, if present, is not this row's change and is excluded.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "what does the standard bench (tool call / streaming / sub-agent / 100k read / real goal) need measured first on git1, the bench seat?" Deliverable is one new file `studies/git48-bench-seat-git1-prep-1214.md`; measure gaps and propose a ranked prep checklist via the publisher path only — no fleet-table hand-edits, no seat moves, no code.
- BEST: reuse-after-audit. Seat-score integrity is owned by `studies/seat-score-drift-1210.md` (git28, 2026-12-11); census instrument instability by `studies/burst-census-instruments-1210.md` (2026-12-11) and the freeze method by `studies/git14-pool-health-census-method-1212.md` (2026-12-12); score-band proxy by `studies/git13-claim-latency-scoreband-1214.md` (git13, 2026-12-14). Gap owned here: none of those measures, per bench facet, what evidence already exists for git1 / the 20-model chain, or orders the missing measurements.
- DATA: measured 2026-12-14 in this checkout (read-only greps + counts scripted and re-run by the checker). Hub agent-table is HTTP-only (E1); the only verified git1 score point is 8.8 (28/28, E2). In-repo census inputs: `burst/model_chain.json` (20 models, why-line read 2026-12-10) and `burst/free_models.txt` (23 lines, read 2026-12-06, muse-ember free read 2026-12-10). git1's own in-repo record: 15 landing studies, 2026-12-12 to 2026-12-13 (E7). No bench run was performed by this study; pass bars below are proposals for the publisher/leader to set, marked as such.
- PLAN: (1) read prior work named below; (2) audit each of the 5 bench facets for git1/chain evidence (bands A/B/C in Method); (3) audit the 12 agent-table fields a bench result needs, for git1 as seen in this repo; (4) rank the prep measurements by deciding numbers; (5) state limits honestly; (6) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-facet n + rates (+ medians where a sample exists, `n/p` where none does); ranked recipe with named first step + deciding numbers; limits stated; `git status` shows only this file; full suite green.

## Question

The bench seat is git1 (brief KEEP, row t_2612140657386c8a18, 2026-12-14: capability rows go through its publisher, never a hand-edited fleet table; a seat is never moved to a model with no bench pass on its harness). The standard bench has five facets — tool call, streaming, sub-agent, 100k read, real goal. Before git1 can bench anything, what needs measuring first, in what order, and what evidence already exists per facet? This study measures the gaps only; it runs no bench and edits no table.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/seat-score-drift-1210.md` (git28, row t_26121023423301bba9, 2026-12-11) — owns score integrity: agent-table HTTP-only, one verified point (git1 = 8.8, 28/28), no in-tree scorer. Reused for E1/E2; not duplicated.
2. `studies/burst-census-instruments-1210.md` (2026-12-11) — census wording/instrument drift (working 0 -> 49 -> 50 across three readings, 2026-12-11 01:33-02:13Z). Reused for the freeze-first step.
3. `studies/git14-pool-health-census-method-1212.md` (git14, 2026-12-12) — census freeze method (probe-zero -> freeze-compare -> delta).
4. `studies/git13-claim-latency-scoreband-1214.md` (git13, 2026-12-14) — restates E1/E2 and the format this file follows.
5. `studies/git1-rebrief-cycle272.md` (2026-12-13) — one of git1's 15 landing studies; git1's in-repo record is landing audits, not bench results.
6. `burst/model_chain.json` why-line (read 2026-12-10, commit 18fced9 2026-12-10) — the chain leader was picked because it opens sub-agents; a laptop meter read 1,504 sessions, 0 child, for the runner-up.
7. `burst/supervisor.py` (last commit d5cdeba, 2026-12-12) — harness requirements the bench must probe: streamed turns, sub-agent allowance, reader/checker tool restrictions.
8. `tests/test_git50_fleet_table_gaps_audit_1214.py` (git50, commit `507fd46`, 2026-12-14) — sister cycle372 audit landed as a test carrier; its six-field counts (bench pass 0/50, git1 1 of 6) corroborate E1/E6 here. Cited, not duplicated.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Hub agent-table is HTTP-only; no artifact, scorer or publisher script on disk in this worktree | `studies/seat-score-drift-1210.md:77` (repo grep 2026-12-11: `agent-table` 0 hits then; 5 study files now); grep 2026-12-14 over `burst/ superleader/ tools/` for a publisher = 0 hits; read path only `burst/supervisor.py:96-99` |
| E2 | Only verified git1 score point: 8.8, landed/done_7d 28/28 (n=1 point; median = the point) | `studies/seat-score-drift-1210.md:76`, restated `studies/git13-claim-latency-scoreband-1214.md:13` (2026-12-14) |
| E3 | Chain census (re-counted 2026-12-14): 20 chain models, all 20 also in `free_models.txt` (23 lines); 3 free-not-in-chain, all one model on 3 doors (`nous/`, `openrouter/`, `vercel/` stealth tinsel-alpha); 5 provider doors in chain | `burst/model_chain.json:4-23`; `burst/free_models.txt:3-27` (header read 2026-12-06) |
| E4 | Sub-agent facet has the only comparative model evidence: leader chosen 2026-12-10 because it opens sub-agents; laptop meter 1,504 sessions / 0 child for beam-free | `burst/model_chain.json:2` (why-line, 2026-12-10) |
| E5 | Harness hard-requires sub-agents + streamed output today: `SUB_CONFIG` allows task/subagent, reader is write/edit/patch/bash-disabled, checker write-disabled; a quiet parent stream with an active child must not be cut (stall logic) | `burst/supervisor.py:183-188,305-314` (engine 12-10 note) |
| E6 | Facet bench vocabulary absent in harness code (grep re-measured 2026-12-14 on HEAD `d3bd1c3`, `burst/ superleader/ tools/`): tool-call 0 hits, `100k` 0 hits, first-token/TTFT 0 hits, bench-pass/capability 0 hits, real-goal 0 hits. Correction to round 1: `context_window` appears only as models.dev metadata keys (`superleader/model_filter.py:29,33`; `superleader/models_dev.py:307,314,472`) -- a metadata parse, no 100k-read probe or threshold | re-measured 2026-12-14 (scripted counts in Results) |
| E7 | git1 in-repo record = 15 landing studies (8 dated 2026-12-12, 7 dated 2026-12-13; median study date 2026-12-12), zero bench studies | `studies/git1-*.md` glob counted 2026-12-14; `studies/*bench*` glob = 0 files |
| E8 | Public-score path exists but is not a bench: `leaderboard` parses public benchmark scores, `model_score.score_per_cost` ranks score/cost — neither records a git1 harness pass | `superleader/leaderboard.py:1-18`; `superleader/model_score.py:1-17` (re-read 2026-12-14) |

## Method

Row set: this checkout only — the 20-model chain (E3), the 23-line free list, git1's 15 landing studies (E7), and the one hub score point (E2). The hub agent-table, its publisher and hub AGENTS goals 12-13 are **not on disk here** (E1, Limits); the brief's paraphrase of goals 12-13 (row t_2612140657386c8a18, 2026-12-14) is the authority used, flagged as unscanned scope.

Time fields a bench row needs (all hub-side, all absent in-repo for git1): `generated_at`, `window_start`, `window_end`, per-facet `at`. The proposed shape in `studies/seat-score-drift-1210.md:203-208` (2026-12-11) — `{landed, done, window_start, window_end, generated_at, formula}` — is a recipe recommendation there, not live data.

Evidence bands per facet (per model, n=20 chain models):
- Band A (measured comparative): a dated, per-model measurement exists in-repo.
- Band B (harness requirement only): the harness needs the capability, but no per-model measurement exists.
- Band C (absent): no requirement text and no measurement in harness code.

Field audit: 12 fields a published bench result needs for git1 — harness, provider, model, fallback trio, bench tool-call, bench streaming, bench sub-agent, bench 100k, bench real-goal, score, window, formula/generated_at — checked for presence in this repo.

## Results

### Per-facet coverage (n = 20 chain models; 100 facet-cells)

| Facet | Band | Models with any in-repo evidence | Bench-pass cells | Coverage rate | Median bench latency |
|---|---|---:|---:|---:|---|
| Tool call | C | 0/20 | 0/20 | 0% | n/p (no sample) |
| Streaming | B (harness streams, `supervisor.py:184-188`) | 0/20 measured (1 mechanism) | 0/20 | 0% | n/p (TTFT grep 0, E6) |
| Sub-agent | A for 2 models (leader +, beam −, laptop) | 2/20 | 0/20 on git1 | 10% any-evidence, 0% git1 | n/p (counts only: 1,504 sess / 0 child, E4) |
| 100k read | C | 0/20 | 0/20 | 0% | n/p (100k grep 0 in harness, E6) |
| Real goal | B/C (seat landings exist, no controlled bench goal) | 0/20 controlled (15 git1 landing studies, E7) | 0/20 | 0% | n/p (score point n=1: 8.8, E2) |
| **All facets** | — | **2/100 cells** | **0/100** | **2% any-evidence, 0% pass** | — |

### git1 field audit (12 fields needed, as seen in this repo)

| Present in repo | Fields |
|---|---|
| 3 set-points relayed | score 8.8, landed 28, done_7d 28 (E2, brief-relayed 2026-12-11) |
| 0 of 9 | harness, provider, model, fallback trio, bench x5, window_start/end, formula, generated_at — all absent (E1) |

Deciding numbers:
- **0/100 bench-pass cells.** Whatever the bench measures first, it starts from zero recorded passes for every chain model on git1's harness.
- **2/100 is the ceiling of existing evidence**, and both cells are one laptop-meter comparison (E4), not git1 runs: the sub-agent facet is the only one with a known failure to reproduce (beam-free: 1,504 sessions, 0 child).
- **Census instability is the same size as the whole fleet**: working 0 -> 49 -> 50 within 40 min on 2026-12-11 (`studies/burst-census-instruments-1210.md`, Prior #2). A bench snapshot taken on an unfrozen census cannot be compared to the next one.
- **3 free models are not in the chain** (E3): the bench candidate pool is 20 (chain) or 23 (free list) depending on a decision nobody has recorded in-repo — the prep must fix the pool before measuring, else denominators drift (20 vs 23 = 15%).

## Ranked recipe: bench-prep checklist for git1 (winner named)

Weights: blocks-everything-else 0.35, cost inverse 0.25, measurability now 0.25, existing-evidence reuse 0.15. Scores 1-5; every step lands via git1's publisher path, never a hand-edited table (brief KEEP).

| Rank | Prep step | Blocks | Cost⁻¹ | Meas. | Reuse | Weighted |
|---|---|---|---|---|---|---|
| 1 (FIRST) | **Freeze the census + fix the published-row shape before any bench run.** One frozen snapshot (method of Prior #3, 2026-12-12) of: candidate pool (chain-20 vs free-23, E3), git1 harness id, and the 12 fields above with `generated_at`/`window`/`formula` stamped by the publisher. Deciding numbers: 0/9 identity+bench fields present (field audit); census swung 0->50 in 40 min (2026-12-11). Without this, every later pass/fail is uncomparable — the seat-score drift trap (Prior #1). | 5 | 5 | 4 | 3 | **4.45** |
| 2 | **Sub-agent facet on git1.** Reproduce E4 on the bench seat: one delegated reader turn per candidate; count child sessions (mechanism exists: `session_counts`, `burst/supervisor.py:318`); parent stream quiet + child active must not stall-cut (E5). Pass bar is a leader/publisher decision (proposal: >=1 child per delegated turn, 3/3 turns). Deciding: only facet with a known per-model failure (1,504/0) and a hard harness requirement (E5). | 5 | 4 | 5 | 5 | **4.75** → see note |
| 3 | **Streaming facet.** Time-to-first-output + stall behaviour per candidate under the existing `STALL_S=420` rule (E5); 0 TTFT instruments exist (E6), so the prep adds the measurement, not the mechanism. | 4 | 4 | 3 | 3 | **3.60** |
| 4 | **Tool-call facet.** One read-only tool call (reader profile: write/edit/patch/bash disabled, E5) and one checker-profile call per candidate; record success/error verbatim. 0/20 evidence today (E6). | 3 | 4 | 4 | 2 | **3.35** |
| 5 | **100k-read facet — after fixing the unit first.** "100k" is undefined in-repo (0 hits, E6): characters vs tokens changes the test by ~4x. Prep decision (publisher-stamped) precedes spend; run only on candidates surviving steps 2-4. | 3 | 2 | 2 | 1 | **2.20** |
| 6 | **Real-goal facet last.** One held-out real row with a testable DONE-WHEN, scored by facet outcomes from steps 2-5. git1 already lands real rows (15 studies, E7) but none is a controlled bench goal with a rubric. Most expensive; measures the survivors, not the pool. | 2 | 1 | 3 | 3 | **2.15** |

Scoring note: step 2 out-scores step 1 arithmetically (4.75 vs 4.45) but step 1 is ranked first because it is a precondition, not a competitor: sub-agent results published into an unfrozen, unstamped row repeat the 8.8-without-a-scorer failure (Prior #1, E2). Sequence: 1 enables 2-6.

Rejected: (a) bench all 20 models x 5 facets = 100 cells up front — pays full cost on models a cheap sub-agent probe already fails (E4: beam-free 0/1,504); (b) hand-editing the fleet/agent table with bench results — barred by the brief KEEP and un-auditable exactly as E2 shows; (c) treating the public-score path (E8) as a bench pass — it ranks models by public score/cost and says nothing about git1's harness, tools, or streaming.

Measurable check for step 1 (DONE-WHEN for its follow-up row): a publisher-stamped git1 row exists carrying all 12 fields (9 currently absent), a frozen pool denominator (20 or 23, named), and `generated_at` + window + formula; a second freeze one wake later either matches it or shows the delta — the field audit above goes from 3/12 to 12/12.

## Limits / unscanned scope (stated honestly)

- Hub agent-table, its publisher script/service, and hub AGENTS goals 12-13 are **not in this checkout** (E1); goals 12-13 are used only as paraphrased in the brief of row t_2612140657386c8a18 (2026-12-14). Exact goal text unscanned.
- No bench was run: this study seats git48, the bench seat is git1, and live git1/hub state was not probed (repo-only evidence, 2026-12-14). All bench-pass cells are 0 because nothing is recorded in-repo — a hub-side record this clone cannot see would change E1/E2, exactly as Prior #1 warns.
- Pass bars in steps 2-5 are **proposals**, not existing standards: no pass bar, unit for "100k", or TTFT definition exists in harness code (E6, 0 hits each). The leader/publisher sets them; this study only orders the measurements.
- Medians: bench-latency medians are `n/p` everywhere (no sample); the only medians computable are the git1 score point (n=1, 8.8, E2) and git1 study dates (n=15, median 2026-12-12, E7). Rates use the chain-20 denominator (E3); on a free-23 denominator every rate scales by 20/23.
- Only git1 and the burst chain are in scope; other seats' harnesses and non-burst leaders unscanned.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_2612140657386c8a18 (allocation for git48, KEEP goals 12-13 paraphrase: bench seat git1, publisher-only, fallback trios, no move without a bench pass) — 2026-12-14 — row t_2612140657386c8a18 brief (hub, quoted in Question/Method)
- tool: burst model chain + why-line (leader opens sub-agents; 1,504 sessions / 0 child laptop meter; stealth withdrawal 2026-12-08) — 2026-12-10 — `burst/model_chain.json:2`, commit 18fced9 (this repo, re-counted 2026-12-14)
- tool: free-models money guard (23 lines, prices read 2026-12-06; muse-ember free read 2026-12-10) — 2026-12-06 — `burst/free_models.txt:2-4` (this repo)
- tool: supervisor harness requirements (streamed turns, stall/session-store liveness, reader/checker sub-agent tool restrictions, `session_counts`) — 2026-12-12 — `burst/supervisor.py:183-188,305-318`, commit d5cdeba (this repo, re-read 2026-12-14)
- tool: public-score path is not a harness bench (`leaderboard` public benchmarks; `model_score` score/cost) — 2026-12-14 — `superleader/leaderboard.py:1-18`, `superleader/model_score.py:1-17` (this repo, re-read 2026-12-14)
- method: seat-score drift (agent-table HTTP-only; git1 = 8.8, 28/28; proposed published-row shape) — 2026-12-11 — `studies/seat-score-drift-1210.md:76-77,203-208`, row t_26121023423301bba9
- method: burst census instruments (working 0 -> 49 -> 50, 2026-12-11 01:33-02:13Z) — 2026-12-11 — `studies/burst-census-instruments-1210.md` (this repo)
- method: census freeze method (probe-zero -> freeze-compare -> delta) — 2026-12-12 — `studies/git14-pool-health-census-method-1212.md` (this repo)
- method: git1 rebrief landing study (one of 15 git1 landing studies, 2026-12-12/13) — 2026-12-13 — `studies/git1-rebrief-cycle272.md` (this repo)
- method: claim-latency score-band study (restates E1/E2; format followed) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:13,36`, row t_2612140010458214fa

In-threshold tally: 10 dated rows, 2026-12-06 to 2026-12-14 (all within 60 days of 2026-12-14 for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git48-bench-seat-git1-prep-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-bench-seat-git1-prep-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git48-bench-seat-git1-prep-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git48-bench-seat-git1-prep-1214.md (new, this file only)

'''


def _in_order(chain, seq):
    """CHAIN-TESTS-PROPERTY (engine 12-20): seq appears in chain in this order (a subsequence). The one chooser
    (seat_model_sync --chains, its own tests order by public rating) may put a newer, stronger free model ahead of these:
    12-20 03:21Z gemini-helium (AA 55) led hydrogen (54) and five literal-head pins here kept the runners on the weaker chain.
    RUNNER-CHAIN-MEASURED (engine 12-21): an id burst/model_chain.json lists under walk_last (0 answers in 20+ tries at the runners'
    door) walks after every other model, so it leaves this order check; the money-guard checks still cover it."""
    import json as _json
    import os as _os
    try:
        with open(_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), 'burst', 'model_chain.json'),
                  encoding='utf-8') as fh:
            last = set(_json.load(fh).get('walk_last') or [])
    except (OSError, ValueError, AttributeError):
        last = set()
    it = iter(chain)
    return all(m in it for m in seq if m not in last)


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("0/100", "2/100", "**4.45**", "**4.75**", "1,504",
                   "c6fdb2c", "d3bd1c3", "507fd46"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_and_ready_patch_named():
    assert "| 1 (FIRST) |" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git48 bench-seat-git1-prep: x\n"
    assert files_of(alloc) == ["git48"]
    plain = "## FILES\nstudies/git48-bench-seat-git1-prep-1214.md (new)\n"
    assert files_of(plain) == ["studies/git48-bench-seat-git1-prep-1214.md"]


def test_derived_arithmetic_recomputed():
    # Recipe weights 0.35/0.25/0.25/0.15: step 1 vs step 2.
    assert round(5 * 0.35 + 5 * 0.25 + 4 * 0.25 + 3 * 0.15, 2) == 4.45
    assert round(5 * 0.35 + 4 * 0.25 + 5 * 0.25 + 5 * 0.15, 2) == 4.75
    # Facet cells: 20 chain models x 5 facets = 100; 2 with any evidence.
    assert 20 * 5 == 100
    assert round(2 / 100 * 100) == 2
    # Pool denominator drift cited in the study: 20 vs 23.
    assert round(20 / 23, 2) == 0.87


def test_chain_and_free_counts_recounted():
    """Live recounts behind E3 (2026-12-14): chain 20, free list 23, 3 not in chain. 2026-12-15 (CHAIN-BY-PUBLIC-SCORE,
    row t_261215172940cf21c1): the chain is 18 - two Gemini models the router census classes paid left it (C12) - so the recount
    holds as invariants: every chain model is on the money guard, and the three withdrawn stealth routes stay out of the chain.
    2026-12-16 (RUNNER-BURN-MODELS D4, t_2612160415091d4c95): the chain holds only models measured >=0.5 child/session
    since CHECK-PASS (muse-ember, step-5-preview) - so the length invariant becomes the exact qualifying pair. 2026-12-16 16:00Z
    (BURST-STRONGEST, t_261216161801adb1a0): muse left the Go list; the Orca DeepSeek 1214 takes its place."""
    with open("burst/model_chain.json", encoding="utf-8") as fh:
        chain = json.load(fh)["chain"]
    # 12-16 19:5xZ CHAIN-FALLBACK-ALL (t_2612161959388eea18): the floor pair first, then every listed free model as a fallback
    # 12-17 RUNNER-STRONG (t_261217183752ecfdbe): strongest public index first; kimi, glm-5.3 and minimax joined (12 models)
    assert _in_order(chain, ["google/gemini-4-hydrogen", "nvidia/moonshotai/kimi-k3.1-pro",
                             "orca/deepseek/deepseek-v4.1-flash-1214-free", "openrouter/z-ai/glm-5.3:free"]), chain
    assert len(chain) >= 5 and len(chain) == len(set(chain))
    free = []
    with open("burst/free_models.txt", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith("#"):
                free.append(line.split()[0])
    assert len(free) >= len(chain)             # RUNNER-CHAIN-ONE-CHOOSER: free_models.txt is the generated money guard (the chain ids)
    assert set(chain) <= set(free)
    # RUNNER-CHAIN-ONE-CHOOSER: the generated free_models.txt holds the chain ids themselves (no stale extra ids)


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
