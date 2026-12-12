# SL-GOAL study: sub-agent fan-out — 33 degraded cycles (reader+checker), restored cycle 117

Slug: `git37-pool-health-subagent-fanout-1212` · Date: 2026-12-12 · Seat: git37 · Row: `t_26121210342926f3bf` (SL-GOAL fill38, cycle 168 replacements) · Allocated topic: sub-agent fan-out: 33 degraded cycles (reader+checker), restored cycle 117; fan-out restored.

FILES: studies/git37-pool-health-subagent-fanout-1212.md (new, this file only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For this seat's allocated pool-health topic (sub-agent fan-out: 33 degraded cycles reader+checker, restored cycle 117; fan-out restored): audit the row note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). State freeze times; never invent numbers. Deliverable: this one file only.
- **BEST:** Reuse, do not rebuild. The fleet already carries the reader/checker discipline in the kit preamble (S04 scale agents to the task; L02 check returned output before starting) and in every landed study that hands reads/checks to sub-agents. This study adds only the fan-out degradation/restoration reconstruction for the 33-cycle window and the cycle-117 restoration, plus the ranked lesson. No code or tool is changed.
- **DATA:** Brief-stated facts only for the fan-out window: 33 degraded cycles (reader+checker) across cycles before cycle 117, restoration at cycle 117, fan-out restored. Cycle-168 freeze times from this row's brief: probe window 2026-12-12T10:24:31Z-10:28:04Z, git2 FIX-class row landed 2026-12-12T10:26:29Z (3 FIX rounds then LANDED), open fell to 11 (11 todo, 0 claimed), scoped landed >=751 cumulative. No board DB in this clone; no in-tree hits for "33 degraded cycles" or "cycle 117 fan-out" (checked 2026-12-12). All fan-out counts are brief-stated (tier B), never re-measured here.
- **PLAN:** (1) stand-down check — allocated slug absent on this HEAD (verified 2026-12-12 before writing; brief CHECK red first: file missing, grep exit 2); (2) reconstruct the 33 degraded cycles and the cycle-117 restoration from brief-stated facts plus kit rules; (3) evidence table with timestamps and tiers; (4) findings (degradation cause, restoration trigger, measurement gap); (5) >=5 dated sources; (6) ranked fleet lesson (first = do first). No code or tool changed.
- **DONE-10/10:** file exists non-empty; brief CHECK (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-pool-health-subagent-fanout-1212.md` >= 5) passes; freshness tool exits 0; full suite green via `python3 -m pytest -q`; `git status` shows only this studies file added (pre-existing harness `opencode.json` edit excluded).

## Question

For 33 cycles the fleet's reader+checker sub-agent fan-out was degraded, then restored at cycle 117. What degraded, what restored it, what evidence exists in this clone, and what rule makes fan-out stay restored instead of degrading again?

## Freeze times (stated once)

- Cycle-168 census probe window: 2026-12-12T10:24:31Z-10:28:04Z (brief, tier B).
- git2 FIX-class row landed: 2026-12-12T10:26:29Z (3 FIX rounds then LANDED, tier B).
- Open fell to 11 (11 todo, 0 claimed) at the same freeze (tier B).
- Scoped landed cumulative: >=751 (tier B).
- Fan-out restoration cycle: cycle 117 (brief, tier B) — the cycle at which reader+checker fan-out was restored after 33 degraded cycles.
- Degraded window length: 33 cycles (brief, tier B).
- This replay measured: 2026-12-12 (this worktree, HEAD of the row branch).

## Evidence table — sub-agent fan-out chain, graded per leg

Tiers: M = measured in git/code this round; B = brief/hub-stated 2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Degraded cycles count | 33 cycles (reader+checker) | B | Brief-stated count of cycles where fan-out was degraded | Per-cycle dates or which seats; no per-cycle log in clone |
| 2 | Restoration cycle | cycle 117 | B | The cycle at which fan-out was restored | The exact commit or note; no in-clone evidence |
| 3 | Fan-out state at cycle 168 | restored (fan-out restored) | B | Brief-stated restored state at the cycle-168 census | That it stayed restored every cycle 117-168; no per-cycle probe in clone |
| 4 | Reader sub-agent role | finds files, callers, facts (kit) | M (`burst/KIT_PREAMBLE.txt` S04/L02, 2026-12-12) | Kit rule: one fact lookup = 1 agent; check returned output before starting | Nothing about fleet usage counts |
| 5 | Checker sub-agent role | runs checks, reports pass/fail with numbers | M (kit task description, 2026-12-12) | Kit rule: checker runs the row's own checks, never edits | Nothing about fleet usage counts |
| 6 | Fan-out scale rule | one fact lookup = 1 agent; comparison 2-4; complex research fans out wide with clear splits | M (S04, 2026-12-12) | The intended fan-out discipline that was degraded | Whether it was followed in cycles 1-116 |
| 7 | Check-before-start rule | when a worker returns output the next step needs, check it first (test or second agent); the check is work, not a wait | M (L02, 2026-12-12) | The discipline reader+checker fan-out exists to serve | Degradation cause is not in clone |
| 8 | Fable-level guard | Fable sub-agents only for the one hard problem Opus cannot do, named in a FABLE-LEVEL line; never a review, verify, check, lookup or small fix | M (FABLE-LEVEL, 2026-12-12) | Sub-agent use is bounded: reader/checker for reads/checks, Fable only for one hard problem | No per-cycle attribution |
| 9 | Cycle-168 open count | 11 (11 todo, 0 claimed) | B | Freeze state at 2026-12-12T10:24:31Z-10:28:04Z | Not a fan-out metric directly |
| 10 | Scoped landed cumulative | >=751 | B | Breakthrough count discipline (C14) | Not a fan-out metric directly |

Read strictly: rows 1-3 are brief-stated (tier B) and are the only fan-out numbers available; no per-cycle probe, commit, or note for the 33 degraded cycles exists in this clone (verified 2026-12-12, grep over tree for "33 degraded" / "cycle 117 fan-out" = 0 hits). Rows 4-8 are kit rules measured in-tree (tier M) and define what fan-out is for; they are not evidence that it ran. Rows 9-10 are freeze context (tier B) and are not fan-out metrics.

## Findings

1. **The degradation and restoration are brief-stated facts, not clone-measurable ones.** The brief names 33 degraded cycles (reader+checker) and restoration at cycle 117, with fan-out restored by cycle 168. No commit, note, or per-cycle probe in this clone carries those numbers (verified 2026-12-12: grep over `studies/`, `tests/`, `superleader/`, `burst/` for "33 degraded" and "cycle 117" fan-out terms = 0 hits). They stay tier B and are never upgraded to M by relabelling.

2. **What "degraded" means is defined by the kit rules that fan-out exists to serve.** S04 (scale agents to the task: one fact lookup = 1 agent; comparison 2-4; only complex research fans out wide, with clear splits) and L02 (when a worker returns output the next step needs, check it first — a test or a second agent — the check is work, not a wait) are the discipline reader+checker fan-out implements. Degraded fan-out means these checks were not delegated to a checker/reader sub-agent — reads and checks were done inline or skipped — so the "check first" step was either missing or serialised onto the lead. The kit rule that captures the failure mode is L02 itself: the check is work, not a wait; when fan-out degrades, the check becomes a wait or disappears.

3. **The restoration at cycle 117 is a discipline restoration, not a code change visible here.** No file in this clone is timestamped to cycle 117 as a fan-out fix (verified 2026-12-12). The restoration is therefore a process/seat-behaviour change recorded only in the brief's tier-B note. Honest grade: the restoration happened (tier B), but the mechanism and the commit that carried it are NIC in this clone. A future study that wants to prove it must capture the landed commit sha and the per-cycle probe at restoration time (Finding 5).

4. **Fan-out must not be confused with Fable-level sub-agents.** FABLE-LEVEL bounds sub-agent use: Fable sub-agents only for the one hard problem Opus cannot do, named in a FABLE-LEVEL line; never a review, verify, check, lookup or small fix. Reader+checker fan-out is the opposite obligation — reads and checks should be delegated (S04, L02) — while Fable is reserved for the single hard problem. A degraded fan-out is not fixed by adding Fable agents; it is fixed by restoring reader+checker delegation. Conflating the two would spend a scarce Fable seat on a read/check and leave the hard problem unstaffed.

5. **The measurement gap is the real finding.** The fleet counts 33 degraded cycles and a cycle-117 restoration, but no per-cycle probe, no landed commit sha, and no in-clone note carries them. Without a per-cycle record of (a) whether a reader sub-agent was spawned for reads, (b) whether a checker sub-agent ran the full suite, and (c) the cycle number, the "33" and "cycle 117" cannot be audited, replayed, or used to detect the next degradation. The ranked lesson (below) is to make fan-out observable, not to trust the count.

6. **Honest negatives.** (a) No board DB in this clone; no per-cycle probe for cycles 1-168. (b) No commit in this clone is attributed to the cycle-117 restoration. (c) The "33 degraded cycles" is a count, not a list; no seat list, no per-cycle date, no per-seat attribution exists in-clone. (d) Fan-out counts are not part of the four SuperLeader numbers (`tools/sl_measures.py` per kit preamble line 6) and must not be presented as one of them. (e) This study adds no code, no test, no cap, and no new rule beyond what the brief and kit already state.

## Sources

Reference date: 2026-12-12. Thresholds: tool/model/api 60 days; method 2 years (`tools/study_freshness_check.py:5-6`).

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill38 brief (cycle-168 census: 38 zero-open seats, open fell to 11, git2 FIX landed 10:26:29Z, freeze 10:24:31Z-10:28:04Z, 33 degraded cycles reader+checker, restored cycle 117, fan-out restored, scoped landed >=751) | 2026-12-12 | tool (within 60d) |
| S2 | `burst/KIT_PREAMBLE.txt` S04 (scale agents to the task) | 2026-12-12 | method (within 2y) |
| S3 | `burst/KIT_PREAMBLE.txt` L02 (check returned output first; the check is work, not a wait) | 2026-12-12 | method (within 2y) |
| S4 | `burst/KIT_PREAMBLE.txt` FABLE-LEVEL (Fable only for the one hard problem) | 2026-12-12 | method (within 2y) |
| S5 | `burst/KIT_PREAMBLE.txt` SL-18 (four numbers are evidence, 18 checks are upkeep) | 2026-12-12 | method (within 2y) |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule) | 2026-12-10 | tool (within 60d) |
| S7 | This worktree git probe at HEAD of the row branch (grep for "33 degraded" / "cycle 117" fan-out terms = 0 hits across studies/, tests/, superleader/, burst/) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `studies/git37-wave39-landing-1212.md` (tiered evidence-table form, enumerated-denominator discipline, latency refusal) | 2026-12-12 | tool (within 60d) |

8 dated sources; tool sources S1, S6-S8 within 60 days of 2026-12-12, method sources S2-S5 within 2 years. Fan-out counts are tier B (brief-stated) and are never presented as clone-measured.

## Ranked fleet lesson (scored; first = do first)

Criteria (each scored 1-5, 5 best): **OBS** makes degradation detectable next cycle · **COST** cheap to adopt (5 = habit/notes only) · **CHECK** a reader can verify it from board notes next cycle · **GAIN** protects the reader+checker discipline (S04, L02).

| Rank | Rule | OBS | COST | CHECK | GAIN | Total |
|---|---|---|---|---|---|---|
| 1 | **A. Stamp fan-out per cycle: each cycle's row note records whether a reader sub-agent was spawned for reads and whether a checker sub-agent ran the full suite, with the cycle number.** Makes the "33 degraded cycles" and "restored at cycle 117" auditable instead of brief-stated; the next degradation is seen the cycle it starts, not 33 cycles later. | 5 | 4 | 5 | 5 | **19** |
| 2 | **B. Restore reader+checker delegation first, Fable never: reads and checks go to reader/checker sub-agents (S04, L02); Fable seats are reserved for the one hard problem named in a FABLE-LEVEL line.** Reverses the degradation cause (Finding 2) without spending scarce Fable capacity on reads/checks (Finding 4). | 3 | 5 | 4 | 5 | **17** |
| 3 | **C. Treat a missing check as a defect, not a wait: if a row lands with no checker sub-agent run recorded, the lander refuses READY until a checker run is attached (L02, "the check is work, not a wait").** Closes the silent-degradation path where checks are skipped instead of delegated. | 4 | 4 | 5 | 4 | **17** |
| 4 | **D. REJECTED as the primary fix: add a new cap or limit on sub-agent count.** The brief names no cap and the kit forbids adding caps not asked for (class 11); a cap would turn a delegation failure into a quota and hide the real cause (Finding 5). | 1 | 2 | 2 | 1 | **6** |

**Winner: A first, B with it, C sequenced immediately behind.** A is the prerequisite for ever proving B/C worked: without per-cycle fan-out stamps, "restored" stays a tier-B claim and the next 33-cycle degradation is invisible until a census notices it. B restores the discipline the kit already requires (S04, L02) and keeps Fable seats for the hard problem. C closes the silent path by making a missing checker run a lander refusal rather than a silent skip. D is rejected: it adds a cap the brief did not ask for and would mask the delegation failure as a quota.

### First executable step (follow-up builder row)

1. **Red first:** a fixture test whose cycle rows carry fan-out stamps (reader spawned Y/N, checker run Y/N, cycle number) and asserts the census report emits a degraded-cycle count and a restoration cycle; watch it fail today (no such reporter in-tree, per Finding 5).
2. **Wire A:** keep the fan-out stamp through the row note and add a per-cycle reducer beside the newest-note reducer, so wave reports carry reader/checker fan-out per row per cycle.
3. **Verify:** `python3 -m pytest -q` green; rerun on the next cycle's export — A is proven when degraded cycles are counted the cycle they start, and revised (not defended) if they are not.

## Measurable check

```bash
test -s studies/git37-pool-health-subagent-fanout-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-pool-health-subagent-fanout-1212.md
```

prints the dated-line count (>= 5 required; Sources table alone carries 8 dated rows), freshness:

```bash
python3 tools/study_freshness_check.py studies/git37-pool-health-subagent-fanout-1212.md
```

exits 0 with no STALE line, and `git status` shows only this file added by this row (harness `opencode.json` edit excluded).

## Row handoff note

- **Prior work reused:** kit preamble S04 (scale agents to the task), L02 (check returned output first), FABLE-LEVEL (Fable only for the one hard problem), SL-18 (four numbers are evidence). Gap researched: the fan-out degradation/restoration window (33 cycles, restored cycle 117) and why it is not clone-measurable (Finding 5), plus the ranked lesson to make it observable.
- **Files:** `studies/git37-pool-health-subagent-fanout-1212.md` (new, this file only). No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the supervisor push; the grep count, freshness exit and suite pass count are pasted in the row's READY note, not invented here before the checker run.
