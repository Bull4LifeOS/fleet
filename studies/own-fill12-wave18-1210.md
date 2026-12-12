# SL-GOAL study: own fill12 stage table vs burst siblings (git47) — LANDED 2026-12-11 05:43:51Z, evid c8b35c336a02

Study date: 2026-12-12
Seat: git47 · This study row: `t_26121200455749ec04` (SL-GOAL fill27, cycle113 replacements) · Slug: `studies/own-fill12-wave18-1210.md`
Subject row: `t_261211043051655b2f` (seat git47, SL-GOAL fill12) · Events below are 2026-12-11 unless stated; this study row was filed 2026-12-12.

Board goal in this row's own terms (quote, not a tool copy): seats holding zero open goals after the 05:18-06:25Z landing waves each take one study from burst-row evidence to dated sources plus a ranked recipe; cite row ids + note timestamps; state freeze times; never invent numbers.

Freeze times: burst window 2026-12-11 05:43:45Z-05:44:04Z; reader freeze 2026-12-11 05:44:40Z; checker-END freeze 2026-12-11 05:48:20Z. The 05:27 wave18 window (05:27:27Z-05:28:19Z, 18 landings) is a comparison wave only: this subject row landed in the later 05:43 burst, not in wave18, despite the slug's `wave18` label (E10).

Stand-down check (done-when 0), measured 2026-12-12 before writing: `studies/own-fill12-wave18-1210.md` absent from this worktree and no `own-fill12-wave18` hit in-tree, so no other row landed this file first — this row writes it.

Provenance key: **B** = brief-supplied hub values for this fill27 row and its cycle69 predecessors (labelled, never re-presented as clone-measured); **G** = measured in this clone this run (`git log` / file reads, cited `path:line`); **D** = stdlib `datetime` arithmetic on the labelled clocks, computed this run. Hub row notes are not in this clone, so no B clock is upgraded to G.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: reconstruct git47's own fill12 row as a stage table (filed -> SEEN clock -> git commit -> LANDED) and set it against its burst siblings git24/git7/git25/git27, with a ranked conclusion (first = do first). Done when the file carries an evidence table (row ids + timestamps / artifact + at-time), >=5 dated sources, a ranked conclusion, `git status` shows only this file added, and the READY note carries branch/sha + CHECK output.
- BEST: reuse-after-audit, not a fifth burst study. The burst window (git7), git24's journey, git25's latency split and git27's tail profile already exist as landed carriers (Prior work); this seat's own fill7b journey already exists too. The gap only this file fills: a clock-only stage table for git47 vs the four siblings that separates the SEEN-clock leg from the SEEN agent-seconds value, which the predecessor's known-leg share mixed.
- DATA: measured 2026-12-12 in this worktree at HEAD `bdd9f42`: subject commit `c8b35c336a02` and sibling commits resolve in-clone (E2-E6, committer clocks G); SEEN clocks/agent-seconds and LANDED clocks are B (cycle69 brief values carried by the predecessor carriers); every duration below is D on those labelled clocks. Supervisor SEEN semantics re-read this run: `burst/supervisor.py:447-450`.
- PLAN: (1) evidence table with provenance per clock; (2) stage table on disjoint clock legs, agent-seconds reported separately and never added to a clock leg; (3) sibling contrast on the same legs; (4) ranked rules scored on stated criteria, winner first; (5) checker sub-agent re-runs the brief CHECK, the freshness tool and the full suite, and each done-when line is held against the file.
- DONE-10/10: file exists and is non-empty; stand-down clean; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-wave18-1210.md` >= 5; `python3 tools/study_freshness_check.py studies/own-fill12-wave18-1210.md` exit 0; >=5 dated in-threshold sources; ranked rules with a named winner and first executable step; committed diff is this studies file only (harness `opencode.json` edit reverted this run, not committed); full suite green.

## Question

For git47's fill12 row (LANDED 2026-12-11 05:43:51Z, evid `c8b35c336a02`, 3rd of the five fill12 landings in the 19-second burst): how is its filing-to-LANDED time split across disjoint clock stages, how does each stage compare with git24/git7/git25/git27, and which legs are a SEEN agent-seconds value rather than a clock leg at all? Out of scope: the burst trigger (git7's angle), git24's full journey, git25's latency ranking and git27's tail profile — cited, not duplicated.

## Prior work read first (cite, do not duplicate)

1. This seat's fill7b journey carrier — `tests/test_git47_own_fill12_journey_1210.py:1-6,74-82,113-149,185-195` (2026-12-11): subject row `t_261211043051655b2f`, SEEN 396s ending 05:31:29Z, LANDED 05:43:51Z evid `c8b35c336a02`, commit 05:40:32Z, offset 199s. Its "two known legs" share (396s + 742s) is audited in Finding 1 below.
2. Burst window study (git7, fill7b) — `tests/test_fill12_burst_19s_1210.py:97-151` (2026-12-11): 7 landings in 19s (19/6 = 3.17s mean gap, D), fill12 subset 5, freezes 05:44:40Z / 05:48:20Z, prior waves 05:18 (74s/20) and 05:27 wave18 (52s/18).
3. Head journey (git24, fill7b) — `tests/test_own_fill12_journey_1210.py:139-193` (2026-12-11): filed 04:30:37Z-ish, SEEN 380s at 05:23:52Z, LANDED 05:43:45Z evid `e1e5f9d13a83`; sibling contrast table (git47 SEEN->LANDED 742s vs git24 1193s).
4. Latency split (git25, fill7b) — `tests/test_own_fill12_latency_1210.py:207-241,289-315` (2026-12-11): in-clone filed/commit clocks for all seven burst rows, known-4 filed->LANDED spread 22s, SEEN agent-seconds spread 130s (n=3). The sibling table in this file recomputes the same clocks for the git47-vs-siblings contrast and adds the disjoint-leg share.
5. Burst tail (git27, fill7b) — `tests/test_own_fill12_burst_tail_1210.py:211-254` (2026-12-11): head/tail offsets, tail gap 4s, evidence-completeness gradient across the burst.
6. SEEN posting semantics (code, re-read 2026-12-12) — `burst/supervisor.py:447-450`: SEEN is posted only after a green pytest run and a successful push, carries `agent %d s` turn seconds, and READY follows in the same breath. The agent-seconds value is therefore turn time inside the work, not a disjoint clock leg between two hub stamps.
7. Predecessors named by the brief (fill23/fill24/fill12/fill7/fill7b/fill15/fill17): their angles on these rows are cited above as carriers 1-5; no angle is re-owned here. Remaining fill27 seats own their own rows per the allocation list.

## Evidence table (2026-12-11 unless stated; clock named on every time)

| # | Row / artifact + at-time | Fact | Prov. |
|---|---|---|---|
| E0 | This file, slug `studies/own-fill12-wave18-1210.md`; study row `t_26121200455749ec04` | File absent at HEAD `bdd9f42` and no in-tree slug hit, measured 2026-12-12: no stand-down | G |
| E1 | Subject row `t_261211043051655b2f` (git47, fill12); filed 04:30:51Z from the row-id timestamp | Latest filing of the five fill12 rows (siblings 04:30:31Z-04:30:42Z, filed spread 20s D) | G (row id) + D |
| E2 | Subject commit `c8b35c336a02006ac6ccf0aeb37b244b474eac6d`, committer 2026-12-11T00:40:32-05:00 = 05:40:32Z; 1 file `tests/test_help_fix_to_land_1210.py`, 450 insertions | Git-clock commit for the subject row; names the subject row in its subject | G (`git log`/`git show` this run) |
| E3 | SEEN clock 05:31:29Z, SEEN agent-seconds 396s | SEEN stage ending 05:31:29Z for the subject row | B (cycle69 brief via carrier 1) |
| E4 | LANDED 05:43:51Z, evid `c8b35c336a02` | Hub LANDED clock, 3rd of the five fill12 landings; 6s after head git24, 13s before tail git27 (D) | B + D |
| E5 | Burst siblings (fill12): git24 filed 04:30:37Z, SEEN 380s at 05:23:52Z, commit 05:39:16Z, LANDED 05:43:45Z evid `e1e5f9d13a83`; git7 filed 04:30:31Z, SEEN 266s (clock not published), commit 05:40:06Z, LANDED in (05:43:45Z, 05:43:51Z); git25 filed 04:30:39Z, commit 05:41:27Z, LANDED 05:44:00Z; git27 filed 04:30:42Z, commit 05:41:34Z, LANDED 05:44:04Z | Sibling stage clocks for the contrast table; git7/git25/git27 SEEN clocks not published in the brief, recorded as missing, never reconstructed | B + G (commits) + D |
| E6 | Fill7 pair in the same window: git14 LANDED 05:43:54Z, git23 LANDED 05:43:58Z | Full window is 7 landings in 19s, not 5 (subset accounting warning, Finding 4) | B |
| E7 | Freezes: reader 05:44:40Z (fill17 0/15 open), checker-END 05:48:20Z (fill47: 38 landed / 4 READY / 0 FIX / 5 HELP-blocked) | Every burst count is true only at its freeze; the freezes are 220s apart (D) | B + D |
| E8 | Earlier waves: 05:18 wave 74s/20, 05:27 wave18 52s/18 | Comparison waves only; their units are brief-supplied aggregates | B |
| E9 | SEEN semantics `burst/supervisor.py:447-450`; freshness rule `tools/study_freshness_check.py:4-8` | Agent-seconds is turn time posted after push; tool sources stale after 60d, method after 2y | G (code read 2026-12-12) |
| E10 | Slug label vs clocks: `wave18` in this slug, LANDED 05:43:51Z in E4 | The subject row is a 05:43-burst landing, not a 05:27 wave18 landing; the slug names the refill wave, not this row's landing wave | B + D |

## Stage table — disjoint clock legs (D, computed 2026-12-12) vs agent-seconds (B, non-additive)

Clock legs are disjoint and sum to filed->LANDED. The SEEN agent-seconds value is turn time (E9) inside the filed->commit work; it is printed for contrast and never added to a clock leg.

| Seat | Filed -> SEEN clock | SEEN clock -> LANDED | Filed -> LANDED | Filed -> commit (G) | Commit -> LANDED | SEEN agent-s (B, non-additive) |
|---|---|---|---|---|---|---|
| git7 | clock not published | not computable | 4394-4400s (bound, E5) | 4175s | 219-225s (bound) | 266s |
| git24 | 3195s (72.8%) | 1193s (27.2%) | 4388s | 4119s | 269s | 380s |
| **git47 (this row)** | **3638s (83.1%)** | **742s (16.9%)** | **4380s** | **4181s** | **199s** | **396s** |
| git25 | clock not published | not computable | 4401s | 4248s | 153s | not published |
| git27 | clock not published | not computable | 4402s | 4252s | 150s | not published |

Subject-row legs in full: filed 04:30:51Z -> SEEN clock 05:31:29Z = 3638s; SEEN clock -> git commit 05:40:32Z = 543s; git commit -> LANDED 05:43:51Z = 199s; SEEN clock -> LANDED = 742s; filed -> LANDED = 4380s (73m00s). Compression across stages (D): git24->git47 gaps shrink 457s (SEEN clocks 05:23:52Z->05:31:29Z) -> 76s (commits 05:39:16Z->05:40:32Z) -> 6s (LANDED 05:43:45Z->05:43:51Z).

## Findings

1. **Clock-only, the subject row's dominant leg is pre-SEEN, and the predecessor share mixed two kinds of seconds.** Filed->SEEN clock is 3638s of 4380s (83.1%, D) against SEEN-clock->LANDED 742s (16.9%, D) — the same shape as git24 (72.8% / 27.2%, D). The fill7b predecessor quoted post-SEEN as 65.2% of "the two known legs" (396s + 742s, carrier 1); that denominator adds turn-time agent-seconds (E9) to a clock dwell, so the share compares unlike quantities. On disjoint clocks the ranking inverts: pre-SEEN dominates on both SEEN-clocked rows. Any leg share must state whether its legs are clock legs or agent-seconds.
2. **Longest SEEN, shortest total: the two readings rank this row oppositely.** Git47 has the largest published SEEN agent-seconds (396s; spread 266s-396s = 130s, n=3, B) yet the smallest exact filed->LANDED total among the known four (4380s vs git24 4388s, git25 4401s, git27 4402s; spread 22s, D). It also filed latest (04:30:51Z, 9-20s after its siblings, E1/E5) — late filing plus the shortest SEEN->LANDED clock leg (742s vs git24 1193s, D) is the whole explanation, and neither leg is visible in the agent-seconds column.
3. **Burst position is drain-set, not a leg ranking.** A 457s SEEN-clock gap and a 76s commit gap compress to 6s at LANDED (D, stage table). Commit->LANDED shrinks monotonically along the burst for the exactly-clocked rows (269s git24 -> 199s git47 -> 153s git25 -> 150s git27, D): the lander drained a queue in order. Position 3 of 5 (offset +6s from the head, 13s to the tail) records queue order, not seat speed.
4. **Full-window accounting beats subset accounting.** The window is 7 landings in 19s (mean gap 19/6 = 3.17s, D), not 5 in 19s (4.75s mean gap over the fill12 subset): carving out the fill7 pair (E6) inflates every gap by ~50% and manufactures a slower burst. Against wave18 (52s/18, mean gap 52/17 = 3.06s, D) and the 05:18 wave (74s/20, 3.89s, D) the burst mean gap sits inside the same-morning band — a small-cohort span, not a new density regime (carrier 2, recomputed).
5. **Honest negatives.** (a) Git7's exact LANDED clock and git25/git27 SEEN clocks/agent-seconds are not published (E5), so their SEEN legs are bounds or missing, never values. (b) The 396s leg's start instant is not quoted; only its ending SEEN clock (05:31:29Z, B) is used here. (c) n=2 for SEEN-clock leg pairs (git24, git47) and n=3 for agent-seconds: shares are per-row statements, never a pooled wave rate. (d) The subject row's allocated study artifact of its own landing (`studies/help-to-fix-to-land-1210.md`) was still absent at the predecessor's freeze (carrier 1, E8 there): LANDED closes the row, not the artifact chain.

## Ranked rules (first = do first)

Criteria (stated before scoring, 1-5, 5 best): LEG — targets the largest measured clock leg; EVID — decidable from row-id-joined stamps already required; COST — seat cycles saved; NOIMIX — never mixes agent-seconds with clock legs; REUSE — uses the landed gate/checks, builds nothing new.

| Rank | Option | LEG | EVID | COST | NOIMIX | REUSE | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. Report every row as a disjoint clock-leg table (filed/SEEN-clock/commit/LANDED, each clock named) with agent-seconds in a separate, labelled column — never added (winner) | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | B. Attack the pre-SEEN clock leg first (3638s, 83.1% here; 3195s, 72.8% git24): stamp claim/mirror instants so the dominant leg splits instead of staying one block | 5 | 3 | 4 | 4 | 4 | 20 |
| 3 | C. Arrive at SEEN bundle-complete (diff == FILES, suite green, CHECK posted) so the 742s SEEN->LANDED leg is only READY post + drain | 3 | 4 | 4 | 4 | 5 | 20 |
| 4 | D. Normalise bursts on the full window (n, span, mean gap, one clock) before calling density or speed (19s/7 here vs 52s/18 wave18) | 3 | 4 | 3 | 5 | 3 | 18 |
| 5 | E. REJECTED: rank seats by SEEN agent-seconds or by LANDED position inside one burst (396s-longest seat has the shortest total; 457s compresses to 6s) | 1 | 1 | 3 | 1 | 2 | 8 |

**Winner: A.** Finding 1 is the deciding evidence: the only published share for this row's dominant leg was computed on a mixed denominator, and on disjoint clocks the dominant leg flips from post-SEEN (predecessor framing) to pre-SEEN (83.1%). Without rule A, every later rule targets the wrong leg. B follows because it is the only option that makes the 3638s pre-SEEN block splittable (the claim/mirror instants are the missing stamps, E5); C is sequenced after the measurement is honest, and its target leg (742s) is the smaller one on both SEEN-clocked rows. D prevents the subset/burst misreads of Findings 3-4. E is refuted by Finding 2 (rankings invert) and Finding 3 (position is queue order).

### First executable step (follow-up builder row)

On the next claimed row for this seat: post filed, claim, mirror, SEEN-clock, commit and LANDED stamps on the row as each happens (UTC, clock source, sha), with agent-seconds quoted only as `agent %d s` turn time. Check: the next journey audit recomputes leg shares from clock legs only and sums to filed->LANDED per row; any share whose legs include agent-seconds fails the audit; `python3 -m pytest -q` green.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:4-8,73-77`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Tool, 2026-12-12: this row's fill27 brief — allocation, freezes, sibling values, done-when | 2026-12-12 | row `t_26121200455749ec04` brief | tool (60d) | E0/E4/E7/E8/E10, always labelled B |
| S2 | Tool, 2026-12-11: subject + sibling commits in-clone (committer clocks, files) | 2026-12-11 | `c8b35c336a02`, `e1e5f9d13a83`, `ef36685`, `58aa93d`, `ba08c52` (`git log` this run) | tool (60d) | E1/E2/E5 commit legs |
| S3 | Method, 2026-12-11: git47 fill7b journey carrier (predecessor, audited in Finding 1) | 2026-12-11 | `tests/test_git47_own_fill12_journey_1210.py:1-6,185-195` | method (2y) | E3/E4; predecessor share |
| S4 | Method, 2026-12-11: git7 burst-window carrier (full-window gaps, freezes) | 2026-12-11 | `tests/test_fill12_burst_19s_1210.py:97-151` | method (2y) | E6/E7/E8; Finding 4 |
| S5 | Method, 2026-12-11: git25 latency carrier (in-clone filed/commit clocks, known-4 spread) | 2026-12-11 | `tests/test_own_fill12_latency_1210.py:207-241` | method (2y) | E5; Finding 2 totals |
| S6 | Method, 2026-12-11: git27 burst-tail carrier (offsets, completeness gradient) | 2026-12-11 | `tests/test_own_fill12_burst_tail_1210.py:211-254` | method (2y) | Finding 3 position reading |
| S7 | Tool, 2026-12-12: supervisor SEEN posting + freshness checker, re-read this run | 2026-12-12 | `burst/supervisor.py:447-450`; `tools/study_freshness_check.py:4-8` | tool (60d) | E9; agent-seconds semantics |
| S8 | Method, 2026-12-11: git24 journey carrier (head-row stage table, sibling contrast) | 2026-12-11 | `tests/test_own_fill12_journey_1210.py:161-193` | method (2y) | E5 git24 legs; Finding 1 pair |

Dated sources inside their class: S1-S8 = 8. Proven math (flagged, any age, not counted): interval subtraction on one clock; leg-share = leg / sum of disjoint clock legs on the same row; mean gap = span / (n-1) on one clock; order compression across stages (457s -> 76s -> 6s).

## Risks and open questions

- **Missing sibling clocks stay missing.** Git7 LANDED exact clock and git25/git27 SEEN clocks (E5) can only be settled by hub-note quotes; until then their legs are bounds, and no pooled rate is claimed from them.
- **The 396s agent-seconds leg endpoints are unnamed.** If the checker value is not supervisor turn time for the subject row, Finding 1's mixing charge against the predecessor share weakens — but the clock-only shares (83.1% / 16.9%) stand on E1/E3/E4 alone, and the winner does not depend on that reading.
- **n=2 / n=3 thinness.** Two SEEN-clocked rows and three agent-seconds values cannot support a fleet law; rule B's first step is the stamp that makes the next audit decidable, and the ranked order should be rescored when a third SEEN-clocked row publishes.
- **Slug/wave mismatch (E10).** If a later allocation defines `wave18` membership by refill wave rather than landing wave, E10's wording flips without any number changing; the stage table is unaffected.

## FILES

studies/own-fill12-wave18-1210.md (new, this file only)

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-fill12-wave18-1210.md` -> `27` (floor >= 5; measured before this line was finalised, recorded count must equal measured count).
- Freshness: `python3 tools/study_freshness_check.py studies/own-fill12-wave18-1210.md` -> `dated=16 oldest=2026-12-11 reference=2026-12-12`, exit 0 (measured 2026-12-12).
- Scope: `git status --short` shows only this studies file added (harness `opencode.json` edit reverted this run, not committed).
- Suite: `python3 -m pytest -q` whole suite green, reported by the checker sub-agent before the READY note.

READY burst/t_26121200455749ec04 <tip sha at push; supervisor pushes this branch>
