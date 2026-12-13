# git44 wave244 landing 1212: audited row t_2612122233171f54a6 done 01:12:25Z — fill1k replacement study for seat zeroed by the rc-recovery landing

Study date: 2026-12-13

Slug: `git44-wave244-landing-1212` · Seat: git44 · Allocation row: `t_261213011743380874` (SL-GOAL fill1k, cycle244 replacement, filed 2026-12-13T01:17:43Z by row-id decode) · Subject row: `t_2612122233171f54a6` (SL-GOAL fill5d, cycle232 replacement; the row that wrote `studies/git44-wave232-landing-1212.md`; hub LANDED note 2026-12-13T01:12:25Z per this row's brief) · Landed sha: `515968e353b54325358e1757e39c21c7df61283f` (git-measured; commit `515968e` on `main`, ancestor of HEAD at this freeze)

FILES: studies/git44-wave244-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git44-wave244-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git44-wave244-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (Wave240/241/242/243 studies by other seats are separate slugs; no `*wave244*` file exists in this worktree.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, and the same absence is recorded in-tree by `studies/git44-wave232-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git44-wave244-landing-1212.md` answering one question: seat git44's just-landed row `t_2612122233171f54a6` — the fill5d subject that wrote `studies/git44-wave232-landing-1212.md` — flipped done at 2026-12-13T01:12:25Z after a stall-and-reclaim cycle. What is its note chain (claim/BURST-404 22:33:52Z -> BRIEF-MIRROR -> AGENT-PULSE -> rc0 stall BURST 00:40:53Z -> reclaim 00:40:55Z -> SEEN+READY 01:04:21Z sha `f5801d559b57` -> LANDED 01:12:25Z fleet `515968e353b5`), its stall-recovery latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from this seat's `studies/git44-wave232-landing-1212.md` (2026-12-12) and the wave240 studies `studies/git1-wave240-landing-1212.md` / `studies/git4-wave240-landing-1212.md` (2026-12-13 in this tree). The gaps only this file fills: (1) this subject row itself carried an rc0 stall and a 2 s reclaim after an 80%-of-total claim->LANDED stall leg, a form the wave232 cut did not have to price; (2) the READY sha `f5801d559b57` is not resolvable in this clone (`git cat-file -t` fails), so READY->LANDED is brief-tier only while commit->flip is git-measurable; (3) this is an audit of an audit: the subject wrote the wave232 study, which audited the wave216 row. What is new: the stall-leg decomposition (claim->stall / reclaim->READY / READY->LANDED) and the zero-open probe -> refill-filing legs.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `d70e0c0` (committer 2026-12-13T01:25:22Z). Git: landing squash `515968e353b54325358e1757e39c21c7df61283f` (author == committer == landing bot, 2026-12-13T01:10:19Z; parent `982aaee`; 1 file `studies/git44-wave232-landing-1212.md` +170; blob `2449d98fd154f84c8ababec99dbd0d165ab0e826` equals HEAD's blob for that path; ancestor of HEAD; exactly one commit in `--all` names the subject row id). `git cat-file -t f5801d559b57` -> "Not a valid object name" in this clone. Brief relays (tier B): claim/BURST-404 22:33:52Z, rc0 stall BURST 00:40:53Z, reclaim 00:40:55Z, SEEN+READY 01:04:21Z sha `f5801d559b57`, LANDED 01:12:25Z fleet `515968e353b5`; leader zero-open probes 01:13:17Z + 01:15:25Z, OPEN=0 each; scoped landed >=1050 (cycle244). BRIEF-MIRROR and AGENT-PULSE carry no seconds in the allocation, so those legs are ordering-only (NIC seconds).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, subject, diff stat, blob equality, single-commit negative for FIX); (3) decode both row ids and compute every leg with stdlib `datetime`, keeping the stall leg separate from work legs; (4) mark READY-sha and hub-note seconds NIC where the clone cannot prove them; (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, stall-recovery latency priced, only this file added, full suite green.

## Question

Seat git44's subject row `t_2612122233171f54a6` — the fill5d row that wrote `studies/git44-wave232-landing-1212.md` — was flipped done on the hub at 2026-12-13T01:12:25Z, zeroing the seat (leader probes 01:13:17Z and 01:15:25Z, OPEN=0 each). Its chain contains an rc0 stall BURST at 00:40:53Z and a reclaim 2 s later, before SEEN+READY at 01:04:21Z. What legs are repo-provable, what did the stall cost, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `515968e353b54325358e1757e39c21c7df61283f`, ancestor of HEAD, blob-equal). READY->LANDED is 484 s at brief tier, decomposing into READY->commit 358 s (brief->git) + commit->flip 126 s (git->brief). The stall leg claim->rc0-BURST is 7621 s, 80.1% of the 9513 s claim->LANDED total; after reclaim the row closed in 1892 s. First-try is a bounded negative for FIX: exactly one commit names the row and the brief chain names no FIX note, but the rc0 stall+reclaim is a recovery restart, not a clean first run — the two must not be pooled. The READY sha `f5801d559b57` is not in this clone, so its blob cannot be re-proven here.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T22:33:17Z (D, row-id decode `t_2612122233171f54a6`)
- Subject claim / BURST-404: 2026-12-12T22:33:52Z (B, +35 s after filing decode; date is the filing day, the allocation quotes the clock only)
- BRIEF-MIRROR -> AGENT-PULSE: ordering only, no seconds quoted (B/NIC)
- rc0 stall BURST: 2026-12-13T00:40:53Z (B)
- Reclaim: 2026-12-13T00:40:55Z (B, +2 s after stall BURST)
- SEEN+READY, sha `f5801d559b57`: 2026-12-13T01:04:21Z (B)
- Landed squash commit `515968e`: 2026-12-13T01:10:19Z (M)
- Subject hub LANDED note / `done_at`: 2026-12-13T01:12:25Z (B)
- Leader zero-open probes: 2026-12-13T01:13:17Z and 2026-12-13T01:15:25Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T01:17:43Z (D, row-id decode `t_261213011743380874`)
- This worktree HEAD: `d70e0c0` (committer 2026-12-13T01:25:22Z), wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T22:33:17Z | D | The row existed by this instant | When git44 actually claimed it |
| E2 | Claim / BURST-404 | 2026-12-12T22:33:52Z | B | Claim followed filing by 35 s; brief-not-readable leg opened the chain | BRIEF-MIRROR / AGENT-PULSE seconds (none quoted) |
| E3 | rc0 stall BURST | 2026-12-13T00:40:53Z | B | The seat stalled at rc0; stall leg = 7621 s from claim | Why rc0 — no cause quoted in the allocation |
| E4 | Reclaim | 2026-12-13T00:40:55Z | B | Recovery trigger fired 2 s after the stall BURST | Which process reclaimed it, or any work before the stall |
| E5 | SEEN+READY, sha `f5801d559b57` | 2026-12-13T01:04:21Z | B | A checked READY existed; reclaim->READY = 1406 s | The sha's tree/blob — object absent in this clone (E9) |
| E6 | Landed squash commit `515968e353b5` | 2026-12-13T01:10:19Z | M | The content main carries; 1 file, +170; blob-equal to HEAD | The hub READY note's text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T01:12:25Z | B | Flip instant; commit->flip 126 s (derived M+B); READY->LANDED 484 s (B) | — |
| E8 | First-try / FIX rounds | 1 commit in `--all` names the row; no FIX in brief chain | M + B | Bounded negative: landed with no FIX round after READY | A clean first-run verdict — the rc0 stall+reclaim was a restart |
| E9 | READY sha resolvability | `git cat-file -t f5801d559b57` fails in this clone | M | READY->LANDED blob equivalence cannot be re-proven here; leg stays B-tier | Whether the sha exists on the hub / a pruned branch |
| E10 | Zero-open probes + refill | 01:13:17Z + 01:15:25Z OPEN=0; this row filed 01:17:43Z | B + D | Seat zeroed at +52 s; refill row filed 318 s after the flip, 138 s after probe 2 | Leader intent or other seats' rows (out of scope) |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> claim | 22:33:17Z -> 22:33:52Z (2026-12-12) | **35** |
| claim -> rc0 stall BURST | 22:33:52Z -> 00:40:53Z (next day) | **7621** |
| rc0 stall -> reclaim | 00:40:53Z -> 00:40:55Z | **2** |
| reclaim -> SEEN+READY | 00:40:55Z -> 01:04:21Z | **1406** |
| SEEN+READY -> landed commit | 01:04:21Z -> 01:10:19Z | **358** |
| landed commit -> hub LANDED | 01:10:19Z -> 01:12:25Z | **126** |
| READY->LANDED (brief clock) | 01:04:21Z -> 01:12:25Z | **484** |
| claim -> LANDED (total) | 22:33:52Z -> 01:12:25Z | **9513** |
| filed -> LANDED (total) | 22:33:17Z -> 01:12:25Z | **9548** |
| LANDED -> probe 1 / probe 2 | 01:12:25Z -> 01:13:17Z / 01:15:25Z | **52 / 180** |
| probe 2 -> this row filed | 01:15:25Z -> 01:17:43Z | **138** |

Stall share of the claim->LANDED total: 7621 / 9513 = 80.1%. Post-reclaim close: 2 + 1406 + 484 = 1892 s (19.9%). The stall leg is therefore not an agent-speed signal; pooling it into "work time" would misprice this seat by ~4x (9513 s pooled vs 1892 s post-recovery).

## Findings

1. **PASS-EQUIV holds for the landed squash: `515968e` blob == HEAD blob for `studies/git44-wave232-landing-1212.md`** (`2449d98fd154f84c8ababec99dbd0d165ab0e826` both sides). The subject row wrote the wave232 study; this cut audits that audit, and the landed content is byte-for-byte what main carries (E6).

2. **The cycle's cost is the stall, not the work.** claim->LANDED = 9513 s, of which claim->rc0-BURST = 7621 s (80.1%). After reclaim, READY took 1406 s and LANDED followed 484 s later. Any fleet metric that pools the stall leg into builder speed misreads this row by ~4x (E2-E7).

3. **Recovery trigger latency is 2 s; stall cause is not in evidence.** rc0 stall BURST 00:40:53Z -> reclaim 00:40:55Z is near-instant, but the allocation quotes no rc0 cause, so "why it stalled for 7621 s" stays NIC. A fast reclaim after a long silent stall is the pattern to instrument, not to celebrate or blame (E3, E4).

4. **First-try is a bounded negative, not a clean run.** Exactly one commit in `--all` names `t_2612122233171f54a6` and the brief chain names no FIX note, so there is no FIX round after READY (consistent with `superleader/land_gate.py` holding on a post-READY FIX). But the rc0 stall + reclaim is a restart recovery: counting this row as plain "first-try" erases the recovery leg from the record (E8).

5. **READY->LANDED is brief-tier here because the READY sha is not in this clone.** `f5801d559b57` fails `git cat-file -t`; READY->commit 358 s and commit->flip 126 s can be derived, but blob equivalence of the READY sha cannot be re-proven from this worktree. The honest form is "READY->LANDED 484 s (B); commit->flip 126 s (M+B)" (E5, E7, E9).

6. **Zero->refill is fast and measurable.** LANDED 01:12:25Z -> probe OPEN=0 at +52 s and +180 s -> this fill1k row filed at +318 s (138 s after probe 2). The refill latency leg (probe -> filing) is the queue metric H01 cares about, and it is small next to the 7621 s stall leg (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — price the stall leg separately from work legs.** Report claim->stall, stall->reclaim, reclaim->READY and READY->LANDED as four legs, never one pooled claim->LANDED time. This cycle: 7621 s stall (80.1%) vs 1892 s post-reclaim close; pooling misprices the seat ~4x and hides the recoverable cause (F2, F3). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Record the stall cause at BURST time.** The reclaim fired in 2 s but the 7621 s rc0 stall has no quoted cause, so the longest leg of the cycle is the least explainable. One cause line on the stall BURST note makes the next stall decidable (F3). | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Classify stall+reclaim separately from FIX rounds.** "No FIX after READY" (one commit names the row) and "restarted after rc0 stall" are different events; first-try rates that pool them are inflated. Keep three buckets: clean first-try, FIX-round, stall-recovered (F4). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Keep READY->LANDED at its measured tier.** When the READY sha is not resolvable in the auditing clone (`f5801d559b57` here), quote READY->LANDED as brief-tier and commit->flip (126 s) as the git-anchored leg; never relabel one as the other (F5). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric.** OPEN=0 probes at +52 s/+180 s and the refill row filed at +318 s measure seat-recovery speed independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look fast (F6). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — price the stall leg separately from work legs.** It costs nothing (the four timestamps already exist on the row), it is decidable today from E2-E7, and it reverses the obvious wrong conclusion from the pooled 9513 s total.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill1k brief allocation: git44 subject `t_2612122233171f54a6` done 01:12:25Z; chain claim/BURST-404 22:33:52Z -> BRIEF-MIRROR -> AGENT-PULSE -> rc0 stall BURST 00:40:53Z -> reclaim 00:40:55Z -> SEEN+READY 01:04:21Z sha `f5801d559b57` -> LANDED 01:12:25Z fleet `515968e353b5`; probes 01:13:17Z + 01:15:25Z OPEN=0; scoped landed >=1050 cycle244 | 2026-12-13 | data (0d) | E2-E5, E7, E10 |
| S2 | Landing squash `515968e353b54325358e1757e39c21c7df61283f` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit grep this clone) | 2026-12-13 | tool/git (0d) | E6, E8, E9, F1 |
| S3 | Subject artefact `studies/git44-wave232-landing-1212.md` (the file the subject row wrote; its Study date line) | 2026-12-12 | tool (1d) | Subject identity, F1 |
| S4 | `studies/git1-wave240-landing-1212.md` and `studies/git4-wave240-landing-1212.md` — wave240 freeze/provenance method in this tree | 2026-12-13 | tool (0d) | Method template |
| S5 | `studies/git48-wave232-landing-1212.md` — sibling wave232 method (READY-stanza scan, push-wait band) | 2026-12-12 | tool (1d) | Method template |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode, as cited at `studies/git44-wave232-landing-1212.md:120` | 2026-12-11 | method (2d) | E1, E10 |
| S7 | `burst/supervisor.py:102-106` — `notes_of` drops `at`; hub note seconds are not carried into this clone | 2026-12-13 | method (0d) | E9 tiering |
| S8 | `superleader/land_gate.py:110-149` — newest READY decides; a FIX after READY holds the landing | 2026-12-13 | tool (0d) | E8, F4 |
| S9 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `datetime` stdlib — leg decomposition and stall-share arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2 |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S10 is proven math, named and excluded per the brief.

## FILES

studies/git44-wave244-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave244-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave244-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612122233171f54a6 --oneline` (1 line); `git rev-parse 515968e353b5:studies/git44-wave232-landing-1212.md` == `git rev-parse HEAD:studies/git44-wave232-landing-1212.md`; `git merge-base --is-ancestor 515968e353b5 HEAD` (exit 0); `git cat-file -t f5801d559b57` (fails in this clone, E9)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T01:36:23Z at HEAD `d70e0c0`, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave244-landing-1212.md
41
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git44-wave244-landing-1212.md
studies/git44-wave244-landing-1212.md: dated=17 oldest=2026-12-10 reference=2026-12-13
# exit 0; 17 dated lines in Sources (60-day tool threshold), oldest 2026-12-10

$ git log --all --grep=t_2612122233171f54a6 --oneline
515968e SL-GOAL study git44-wave232-landing-1212 [fill5d] (burst agent git44, row t_2612122233171f54a6)
# exactly one commit names the subject row -> no FIX round (E8)

$ git rev-parse 515968e353b5:studies/git44-wave232-landing-1212.md ; git rev-parse HEAD:studies/git44-wave232-landing-1212.md
2449d98fd154f84c8ababec99dbd0d165ab0e826
2449d98fd154f84c8ababec99dbd0d165ab0e826
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t f5801d559b57 -> fatal: Not a valid object name (E9)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 92.84s (0:01:32)
# suite passes on the final file state; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213011743380874` @ `d70e0c0` (HEAD at this row's freeze; this worktree's only staged file is `studies/git44-wave244-landing-1212.md`). Subject landed sha `515968e353b54325358e1757e39c21c7df61283f` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git44-wave244-landing-1212.md (new — this file only)
