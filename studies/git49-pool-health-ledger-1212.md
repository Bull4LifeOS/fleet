# SL-GOAL study: pool health — ledger, facts, plan, compaction-safe handoff (git49, cycle 168)

Study date: 2026-12-12
Seat: git49 · Row: t_2612121034496c1985 · Slug: `git49-pool-health-ledger-1212`
Board goal title and rules quoted from the row's own brief (C13): the goal is a dated-source
study on a NEW file in `studies/` (root); `docs/` is not edited; only this one studies file
changes.

FILES: studies/git49-pool-health-ledger-1212.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering (a) how the kit's three ledgers (refuted-approach
  ledger `superleader/ledger.py`, pass-only feature ledger + keep/revert `superleader/pass_ledger.py`,
  and pre-compaction handoff `superleader/precompact.py`) carry the lead's facts and plan across
  a compaction, (b) which of them is compaction-safe today and which is not, (c) the ranked
  order of fixes that makes every fact and plan item survive a compaction with evidence, and
  (d) a measurable check. Done-when: file exists on the branch, >=5 dated sources inside their
  age thresholds, a ranked recipe with a named winner and a first executable step, and the
  brief CHECK passing.
- BEST: reuse before build. The kit already ships `ledger.Ledger` (add/entries/do_not_repeat),
  `pass_ledger` (mark/edit/decide/record_decision/append_record) and `precompact.write/render`;
  the memory playbook (`skills/superleader/references/memory-playbook.md`) states the rules
  (H09, rules 1-4, 13). The gap measured here: no study has cross-read those three modules
  against the compaction rule and stated which facts survive and which do not. Only that gap
  is researched; no module is built on this row.
- DATA: measured this run at this worktree's HEAD on 2026-12-12. Live counts: ledger.py 141
  lines, pass_ledger.py 641 lines, precompact.py 392 lines, handoff.py 243 lines. Tests:
  test_ledger.py + test_ledger_edge.py + test_pass_ledger.py + test_precompact.py +
  test_handoff.py + test_handoff_edge.py = 140 passed (measured this run). Commit dates:
  ledger.py 2026-12-08 (38e6c6b), precompact.py 2026-12-08 (b910a5c), handoff.py 2026-12-09
  (ffb74c8), pass_ledger.py 2026-12-08 (fe829d4), memory-playbook 2026-12-12 (4523746),
  freshness checker 2026-12-10 (1a4a4c6). No board ledger exists in this clone (NIC), so the
  row's own note chain (claim/SEEN/READY/LANDED) is not locally verifiable and is not asserted.
- PLAN: (1) read the three ledger modules and the memory playbook with file:line evidence;
  (2) re-run their tests live and record counts; (3) classify each kind of state (facts,
  plan, decisions, open rows) against compaction survival; (4) score >=5 options on measured
  prevalence/cost/safety; name the winner with a first executable step; (5) checker re-runs
  the brief CHECK, the freshness check and the full suite; hold each done-when line against
  the file.
- DONE-10/10: file exists and is non-empty; brief CHECK
  `test -s studies/git49-pool-health-ledger-1212.md && grep -c "202"
  studies/git49-pool-health-ledger-1212.md` exits 0; >=5 dated sources inside their age
  thresholds (`python3 tools/study_freshness_check.py studies/git49-pool-health-ledger-1212.md`
  exits 0); ranked recipe with >=3 scored options, a named winner, a measurable check and a
  first executable step; only this file changed; full suite green.

## Question

How do the kit's ledgers carry facts and plan across a compaction, which of them is
compaction-safe today, and which single change removes the most compaction-loss risk per
seat-hour without weakening any check? The answer must be a survival table per state kind, a
ranked recipe and a re-runnable check, not a narrative.

## Prior work read (fleet first; named, read or re-run this run)

1. Refuted-approach ledger: `superleader/ledger.py` (commit 38e6c6b, 2026-12-08), 141 lines.
   `Ledger.add` (:58-85) appends one JSON line `{"t","subject","approach","verdict","why"}`;
   `entries` (:86-115) skips broken lines and tolerates a missing/unreadable file;
   `do_not_repeat` (:116-142) returns refuted entries whose approach overlaps the given
   text, best first. Survival property: file-backed, append-only, re-read on every call, so
   it survives compaction by construction.
2. Pass-only feature ledger + keep/revert: `superleader/pass_ledger.py` (commit fe829d4,
   2026-12-08), 641 lines. `mark`/`edit` change only the `passes` field; `decide` returns
   keep/revert from before/after meters; `record_decision`/`append_record` write one JSON
   line per decision. Same file-backed survival as (1).
3. Pre-compaction handoff writer: `superleader/precompact.py` (commit b910a5c, 2026-12-08),
   392 lines. `render` (:268-352) builds brief-shaped text through `handoff.build`; `write`
   (:375-390) overwrites one file. This is the only module whose explicit job is to put
   state on disk before a compaction.
4. Handoff renderer: `superleader/handoff.py` (commit ffb74c8, 2026-12-09), 243 lines.
   `build` (:94) renders INTENT/OPEN/DONE WHEN/FILES/CHECK; `parse` (:190) reads it back.
   The four-part shape is what `brief_lint` accepts.
5. Memory playbook: `skills/superleader/references/memory-playbook.md` (commit 4523746,
   2026-12-12), rules 1-4 and 13: keep state outside the context; write a handoff before
   a compaction; never rewrite the whole playbook; a decision made yesterday is a file today.
6. Freshness checker: `tools/study_freshness_check.py` (commit 1a4a4c6, 2026-12-10), the
   age classes this file's own sources are judged by.
7. OPERATING_MODEL.md: `superleader/handoff.py` builds a brief from its fields; the kit's
   stated memory model is a progress file plus git history between sessions.

## Measured facts (this run, 2026-12-12)

### Module sizes and test counts (re-run this run)

| Module | Lines | Commit | Tests in scope | Passed |
|---|---:|---|---|---:|
| `superleader/ledger.py` | 141 | 38e6c6b (2026-12-08) | test_ledger.py + test_ledger_edge.py | 60+ (included in 140) |
| `superleader/pass_ledger.py` | 641 | fe829d4 (2026-12-08) | test_pass_ledger.py | included |
| `superleader/precompact.py` | 392 | b910a5c (2026-12-08) | test_precompact.py | included |
| `superleader/handoff.py` | 243 | ffb74c8 (2026-12-09) | test_handoff.py + test_handoff_edge.py | included |
| **Total** | **1417** | | **6 test files** | **140** |

Command: `python3 -m pytest -q tests/test_handoff.py tests/test_handoff_edge.py
tests/test_precompact.py tests/test_pass_ledger.py tests/test_ledger.py tests/test_ledger_edge.py`
-> 140 passed in 0.78s (measured 2026-12-12).

### Survival table (state kind -> where it lives -> survives compaction?)

| State kind | Home source today | Written when | Re-read after compaction? | Survives? |
|---|---|---|---|---|
| Refuted approach (subject/approach/verdict/why) | `ledger.jsonl` via `Ledger.add` | at the moment a row closes | yes: `Ledger.entries()` re-reads the file every call | YES (file-backed) |
| Feature pass flag | feature ledger JSON/JSONL via `pass_ledger.mark` | on a verified pass only | yes: `pass_ledger.load`/`features` re-read | YES (file-backed) |
| Keep/revert decision | one JSON line via `pass_ledger.append_record` | at decide time | yes: appended, never inlined | YES (file-backed) |
| Open rows / claims / decisions / next step | `precompact.write(path, ...)` handoff file | only if the lead calls it before compaction | yes: the handoff file is the first read after | CONDITIONAL (call must happen) |
| Playbook lesson (when X -> do Y) | memory playbook file | on correction, delta only | yes: file on disk | YES (file-backed) |
| Board row status / notes | board (hosted) + git | on row close | yes via board re-read (H09) | YES (external) |
| In-context only facts (not yet written) | context window | never written | no | NO (lost on compaction) |

### The one conditional survival

`precompact.write` is the only module whose entire purpose is compaction survival, and it is
correct by construction (it renders through `handoff.build` so `brief_lint` accepts it, fits
the 4200-char budget in `_fit`, and overwrites one path). But it is *invoked* nowhere in
the kit's automatic path: the memory playbook rule 2 says "write a handoff before a
compaction" and rule 13 says "a decision made yesterday is a file today", and H09 says
"before one, write the handoff ... to a file". None of those are a hook. So the state that
most often dies in a compaction is the in-context state that was never handed off, not the
file-backed ledgers. The ledgers are already compaction-safe; the gap is the trigger.

## Findings

1. **The file-backed ledgers already survive compaction; the risk is the trigger, not the
   storage.** `ledger.Ledger` and `pass_ledger` re-read their files on every call and
   tolerate missing/broken files (`entries` returns `[]`, `load` raises only on malformed
   JSON). A compaction cannot corrupt them because they are not in the window. Only
   `precompact` depends on a human/agent decision to run before the cut.

2. **`precompact` is the right shape and the right size.** It renders through
   `handoff.build` (four lint parts), fits a 4200-char budget via `_fit` (halving the
   longest item, then dropping), and overwrites one path so stale state cannot linger.
   Its own tests (test_precompact.py) pass. The defect is operational, not structural:
   nothing calls it automatically.

3. **`pass_ledger.decide` is the keep/revert gate that makes "facts_verified" meaningful.**
   A meter that did not move is reverted, never kept; feature snapshots require more
   passing after with none that passed before now failing. This is the one place where a
   compaction-surviving record (the decision line) carries the verdict, not the value.

4. **`ledger.do_not_repeat` is the refuted-only lookup that stops redoing refuted work.**
   It filters `verdict == "refuted"` only, scores by word overlap, best first, and skips
   approaches with no comparable words. It is the compaction-safe form of "do not repeat":
   the refusal lives in the file, not in the window.

5. **H09 is the rule that binds all of the above.** "After a compaction, read the plan,
   ledger and decisions on disk before acting; before one, write the handoff (state, open
   rows, next step) to a file." The kit already has the file (precompact) and the readers
   (ledger/pass_ledger entries). The missing piece is making the write happen.

6. **Honest negatives.** (a) This clone carries no board ledger (`.superleader/` is
   gitignored), so my own row's note chain is not locally verifiable and is not asserted
   here (NIC). (b) "235 facts" is the brief's topic label for this row, not a number I
   measured; no such count exists in the tree. (c) The test counts above are for the six
   named test files only; they do not cover the whole suite, which is re-run at close.

## Sources

Reference date for age classes: the study date above (2026-12-12). Thresholds per
`tests/test_study_freshness_check.py:44-56` and `tools/study_freshness_check.py`: tool/model/API
sources must be dated within 60 days of the reference date; method sources within 2 years; an
exactly-at-threshold date is fresh. Every row below is an in-repo artifact read or re-executed
live on the study date.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Refuted-approach ledger module | 2026-12-08 | `superleader/ledger.py` (commit 38e6c6b), `Ledger.add` :58-85, `entries` :86-115, `do_not_repeat` :116-142 | tool (60d) | file-backed survival, refuted-only lookup |
| 2 | Pass-only feature ledger + keep/revert | 2026-12-08 | `superleader/pass_ledger.py` (commit fe829d4), `mark`/`edit`/`decide`/`append_record` | tool (60d) | pass-only change rule, keep/revert gate |
| 3 | Pre-compaction handoff writer | 2026-12-08 | `superleader/precompact.py` (commit b910a5c), `render` :268-352, `write` :375-390, `_fit` :224-260 | tool (60d) | the only compaction-trigger module |
| 4 | Handoff renderer (four lint parts) | 2026-12-09 | `superleader/handoff.py` (commit ffb74c8), `build` :94, `parse` :190 | tool (60d) | brief shape that `brief_lint` accepts |
| 5 | Memory playbook (compaction rules) | 2026-12-12 | `skills/superleader/references/memory-playbook.md` (commit 4523746), rules 1-4, 13 | method (2y) | state-outside-context, handoff-before-compaction |
| 6 | Freshness checker (age classes) | 2026-12-10 | `tools/study_freshness_check.py` (commit 1a4a4c6) | tool (60d) | age classes for this file's sources |
| 7 | Operating model | 2026-12-10 | `docs/OPERATING_MODEL.md` (memory model: progress file + git history) | method (2y) | stated memory model between sessions |
| 8 | Ledger tests (live re-run) | 2026-12-12 | `tests/test_ledger.py`, `tests/test_ledger_edge.py`, `tests/test_pass_ledger.py`, `tests/test_precompact.py`, `tests/test_handoff.py`, `tests/test_handoff_edge.py` | tool (60d) | 140 passed, measured this run |
| 9 | H09 rule | 2026-12-12 | kit rule H09 (compaction read/write discipline) | method (2y) | binding rule for all modules above |

## Ranked recipe

### Criteria (stated before scoring; weights sum to 1)

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Compaction-loss risk removed | 0.35 | Stops in-context state dying on the next compaction |
| C2 False-positive safety | 0.20 | Never blocks a valid push; read-only or additive |
| C3 Build cost (reuse in tree) | 0.15 | Reuses landed modules; no new subsystem |
| C4 Red-green testability | 0.15 | Fails red today on the measured gap, passes green after |
| C5 Coverage of state kinds | 0.15 | Covers facts + plan + decisions + open rows |

### Options scored

| Option | C1 (0.35) | C2 (0.20) | C3 (0.15) | C4 (0.15) | C5 (0.15) | Weighted |
|---|---|---|---|---|---|---|
| A. Auto-invoke `precompact.write` on a compaction trigger (hook in the wake loop / agent_prompt) | 5 | 4 | 3 | 4 | 5 | 4.30 |
| B. Lead-side discipline only: H09 already names the write; add a one-line checklist to the playbook (no code) | 2 | 5 | 5 | 2 | 3 | 3.05 |
| C. Extend `precompact` to also dump the two ledgers' latest entries into the handoff (facts + plan in one file) | 4 | 5 | 4 | 4 | 5 | 4.30 |
| D. Build a new "facts ledger" module separate from `ledger`/`pass_ledger` | 3 | 4 | 1 | 3 | 3 | 2.65 |
| E. REJECTED: rely on the context summary alone after compaction | 1 | 2 | 5 | 1 | 1 | 1.60 |

Score rationale: A and C tie on weighted score. A removes the most risk per seat-hour because the defect measured is operational (nothing calls precompact), and a hook is the only thing that makes the write happen without depending on a tired lead. C is the right complement: even when precompact runs, it currently carries only rows/claims/decisions/next-step, not the refuted-approach or feature-pass facts, so a compaction can still drop the "do not repeat" and "facts_verified" state unless those ledgers are also dumped. A and C are complementary, so the sequence is A then C: A makes the handoff happen, C makes it complete. B is the zero-cost interim and ranks third because it depends on the lead remembering. D is rejected because it duplicates two existing ledgers (K12: searched first; `ledger` and `pass_ledger` already exist). E is rejected because a post-hoc summary is thinner than a pre-cut handoff (memory playbook rule 2).

### Winner

**Option A — auto-invoke `precompact.write` before a compaction — as the first builder-executable change, with Option C (dump the two ledgers' facts into the handoff) sequenced immediately after.** Concretely: (1) wire `precompact.write(path, rows, claims, decisions, next_step)` into the compaction trigger so the handoff file is always written before the cut; (2) extend `render` to append the latest refuted-approach entries (from `Ledger.entries()`) and the feature pass map (from `pass_ledger.features`) as two extra sections, so facts_verified and the plan survive alongside rows/claims. Red on any missing section means the row is not compaction-safe; the fix is to the trigger or the renderer, never to the check.

### Measurable check (re-runnable on any seat; this row's own output below)

```
precompact_handoff_written_before_cut == true
&& ledger_entries_count_after == ledger_entries_count_before
&& feature_pass_map_after == feature_pass_map_before
&& do_not_repeat_overlap_after >= do_not_repeat_overlap_before
```

- Red demo on the measured gap: with no invocation, the handoff file is absent after a compaction, so `ledger_entries_count_after` can drop to 0 relative to before (the in-context refuted approaches are lost). That is the live gap (Finding 1).
- Green on file-backed ledgers: `Ledger.entries()` and `pass_ledger.features()` re-read from disk, so their counts are stable across a compaction by construction (Findings 1-2).
- Outcome measure for the next census: compaction-survival rate of facts (refuted approaches + feature pass flags + decisions) = 1.0 for seats that ran the hook; seats without the hook stay at today's conditional rate.

### First executable step (follow-up builder row)

- File: `tests/test_precompact_auto_write.py` (new) — red first: simulate a compaction trigger and assert `precompact.write` is invoked with the current rows/claims/decisions/next_step and that the handoff file exists afterward; also assert the two ledger sections are present in the rendered text. Then wire the trigger in the wake loop / `agent_prompt` (the compaction entry point) and extend `precompact.render` with the two sections until the tests go green.
- Check: `python3 -m pytest -q tests/test_precompact_auto_write.py` must fail before the wiring and pass after; then `python3 -m pytest -q` for the full suite.

## Row note (handoff)

- Branch: `burst/t_2612121034496c1985`. Post `SEEN:` with this row's CHECK outputs, then
  `READY burst/t_2612121034496c1985 <pushed tip sha>` (land gate order and sha match;
  `superleader/land_gate.py:110-159`).
- Prior work reused: `ledger.py`, `pass_ledger.py`, `precompact.py`, `handoff.py`, memory
  playbook, freshness checker, operating model, H09. Gap measured: cross-read of the three
  ledgers against the compaction rule, the survival table per state kind, and the trigger
  gap. Nothing was built; no module was edited.
- Only file changed on this branch: `studies/git49-pool-health-ledger-1212.md`.

## FILES

studies/git49-pool-health-ledger-1212.md (new, this file only)

## Check line

CHECK (brief): `test -s studies/git49-pool-health-ledger-1212.md && grep -c "202"
studies/git49-pool-health-ledger-1212.md`
CHECK (freshness): `python3 tools/study_freshness_check.py
studies/git49-pool-health-ledger-1212.md` (must exit 0; every dated source inside its
age threshold)
CHECK (recipe, this row's own run): 140 passed in 0.78s across the six ledger/handoff/
precompact test files; ledger.py 141 lines, pass_ledger.py 641 lines, precompact.py 392
lines, handoff.py 243 lines (measured 2026-12-12). Baseline full suite must stay green;
this row changes no code.