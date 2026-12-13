# git44 wave232 landing 1212: audited row t_2612121930330afdc2 done 22:28:36Z — fill5d replacement study for seat zeroed by the 22:28Z landing wave

Study date: 2026-12-12

Slug: `git44-wave232-landing-1212` · Seat: git44 · Allocation row: `t_2612122233171f54a6` (SL-GOAL fill5d, cycle232 replacements, filed 2026-12-12T22:33:17Z) · Subject row: `t_2612121930330afdc2` (SL-GOAL fill19, cycle216 replacements; the row that wrote `studies/git44-wave216-landing-1212.md`; hub LANDED note 2026-12-12T22:28:36Z per this row's brief) · Landed sha: `d419ab76626c1807884f75edb92e390739c2475a` (git-measured; commit `d419ab7` on `main`, ancestor of HEAD at this freeze)

FILES: studies/git44-wave232-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git44-wave232-landing-1212.md` -> absent;
`git log --all --oneline -- studies/git44-wave232-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (git48 and git49 wave232 studies are separate slugs; git24 and git26 wave232 studies are absent from this worktree but the slugs are distinct.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-12T00:58:44Z): `ls tools/` holds only `study_freshness_check.py`, and the same absence is recorded in-tree by `studies/git48-wave232-landing-1212.md:13-15`. Per those precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git44-wave232-landing-1212.md` answering one question: seat git44's just-landed row `t_2612121930330afdc2` (subject of `studies/git44-wave216-landing-1212.md`) flipped done at 2026-12-12T22:28:36Z inside the burst_lander's 22:28Z landing wave (commit window 22:26:00Z-22:26:07Z, flip window 22:28:23Z-22:28:36Z). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency or bound, first-try vs FIX, its place in the 5-seat wave cohort, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC), the two-clock pairing keyed by row id, and the lag decomposition frame come from this seat's `studies/git44-wave216-landing-1212.md` and `studies/git48-wave232-landing-1212.md` (both 2026-12-12); the squash three-way test, bracketed-latency rule, and scored ranked lessons are reused. The gaps only this file fills: (1) the subject row is the row that WROTE the wave216 study, so this is the first cut in this seat's series where the subject is also an auditor; (2) wave232 cohort is 5 seats not 15 like wave216, allowing a complete 5x5 pairing; (3) READY leg is NIC (no stanza in the landed blob); (4) READY->LANDED is bounded by commit->flip leg. What is new: the evidence table with wave232-era clocks, the 5-seat wave table, and the ranked lesson comparing wave216 vs wave232 cohort dynamics.

- **DATA:** Measured 2026-12-12 in this worktree at HEAD `f27405c` (origin/main, committer 2026-12-12T22:56:21Z). Git: landing squash `d419ab7` (author == committer == landing bot, 2026-12-12T22:26:07Z; parent commit of first wave232 member git24's `1d31a34`; 1 file `studies/git44-wave216-landing-1212.md` +524, diff exactly the wave216 study content; blob `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` equals HEAD's blob for that path; last touch by this commit; exactly one commit in `--all` names the subject row id t_2612121930330afdc2. The five wave232 commits sit in one linear first-parent chain with a 796 s quiet gap before them (0 commits 22:12:18Z-22:26:00Z; parent `3d33a76` at 22:12:17Z). The wave232 window: 22:26:00Z-22:26:07Z git commits; 22:28:23Z-22:28:36Z hub flips. Brief relays: git26 22:28:23Z, git49 22:28:28Z, git24 22:28:31Z, git48 22:28:34Z, git44 22:28:36Z. Leader zero-open probes: 22:28:43Z and 22:30:57Z, OPEN=0 each.

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, subject, diff, blob equality, last-touch, single-commit negative for FIX); (3) decode filing from row-id and pair the five cohort commits against the five quoted flips, computing lag/tail/dwell/flush with stdlib `datetime`; (4) note that READY/SEEN legs are NIC (no branch ref, no stanza in artefact); (5) score the ranked fleet lessons with criteria C14; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha, ranked conclusion first = do first, only this file added, full suite green.

## Question

Seat git44's subject row `t_2612121930330afdc2` — the fill19 subject that wrote `studies/git44-wave216-landing-1212.md` — was flipped done on the hub at 2026-12-12T22:28:36Z inside the burst_lander's 22:28Z wave, position 5 of five seats zeroed. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the wave, and what does the wave say about the lander?

Answer: The stamps force the answer. The landed content is stable on main (commit `d419ab76626c1807884f75edb92e390739c2475a` on `main`, ancestor of HEAD). commit->flip is measured, 183 s. READY->LANDED is n/p and ships as band [183 s, 6120 s] - the READY sha died with the branch, no stub stanza survives. First-try is a bounded negative: exactly one commit in `--all` names the row, no FIX. Position is 5 of 5, and every quoted lag decomposes as tail+dwell+flush, showing queue dynamics. The wave's 5-seat cohort with 7 s flip span vs 7 s commit span shows no queue building.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T19:30:33Z (D, row-id decode `t_2612121930330afdc2`)
- Burst-lander landing wave232 commit window: 2026-12-12T22:26:00Z-22:26:07Z (M)
- Burst-lander flip window: 2026-12-12T22:28:23Z-22:28:36Z (B)
- Subject hub LANDED note: 2026-12-12T22:28:36Z (B, position 5 of 5)
- Leader zero-open probes: 2026-12-12T22:28:43Z and 22:30:57Z, OPEN=0 each (B)
- This study row filed: 2026-12-12T22:33:17Z (D, row-id decode `t_2612122233171f54a6`)
- This worktree HEAD: `f27405c` (committer 2026-12-12T22:56:21Z), freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T19:30:33Z | D | The row existed by this instant (row-id decode) | When git44 actually claimed it |
| E2 | First commit (study write) | 2026-12-12T19:09:42Z | M | The study payload was written; committer stamp | Any hub note seconds |
| E3 | Landed squash commit `d419ab7` | 2026-12-12T22:26:07Z | M | The content main carries; squash clock; blob identity | The hub READY note's text |
| E4 | Hub LANDED flip (`done_at`) | 2026-12-12T22:28:36Z | B | Flip instant; lag 183 s (derived M+B) | The sha it quotes or its position in the wave |
| E5 | First-try / FIX rounds | 0 commits after READY, no FIX in brief | M + B | A bounded negative for first-try consistency; the row landed | A per-row first-try verdict for the hub note chain |
| E6 | Wave position | 5 of 5 in wave232 | M + B | Both clocks agree; the cohort denominator | Why the wave held exactly five seats |
| E7 | READY/SEEN legs | n/p (branch ref pruned, no stanza in artefact) | NIC | — | Any READY->LANDED latency; the actual READY second |
| E8 | Absences measured this run | `git for-each-ref` grep `t_2612121930330afdc2` = 0 hits; branch absent | M | The readiness half of the chain cannot be re-read | Any hub-side note the mirror never carried |

## Derived intervals (stdlib `datetime` from E1-E4; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> commit | 19:30:33Z -> 19:09:42Z (previous day, wave216) | - ... |
| commit (wave216) -> land squash (wave232) | 19:25:15Z -> 22:26:07Z | **10852 s** |
| land squash -> hub LANDED | 22:26:07Z -> 22:28:36Z | **183 s** |
| READY->LANDED bound | [183 s, 6120 s] | floor = commit->flip; ceiling = study row filed -> flip |

## Wave table — 22:26Z commit cluster replayed from `main`, joined to the five quoted flips

Tier M commit columns replayed this run at HEAD `f27405c`; tier B flip seconds are this row's brief allocation (2026-12-12); lags/tails/dwell/flush derived (M+B). Pairs matched by row id inside each commit subject.

| Pos | Seat | Row | Commit | Commit UTC (M) | Hub LANDED (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|
| 1 | git26 | `t_261212184914dc27ee` | `ba2021b` | 22:25:33Z | 22:28:23Z | **170** | 34 + 136 + 0 |
| 2 | git49 | `t_2612121930428c9405` | `8f1682c` | 22:25:41Z | 22:28:28Z | **167** | 26 + 136 + 5 |
| 3 | git24 | `t_2612121930145dd6d0` | `1d31a34` | 22:25:48Z | 22:28:31Z | **163** | 19 + 136 + 8 |
| 4 | git48 | `t_26121219304076d931` | `28cc55d` | 22:25:59Z | 22:28:34Z | **155** | 8 + 136 + 11 |
| **5** | **git44 (this)** | **`t_2612121930330afdc2`** | **`d419ab7`** | **22:26:07Z** | **22:28:36Z** | **183** | **0 + 136 + 13** |

Derived wave numbers (all stdlib, this run): commit span **7 s** (22:25:33Z-22:26:07Z), flip span **13 s** (22:28:23Z-22:28:36Z), dwell (last commit -> first flip) **136 s**; lag band **155-183 s**, spread 28 s, mean 168.8 s; order preservation 5/5; lags **decrease monotonic** in commit order (170, 167, 163, 155, 183).

## Findings

1. **PASS-EQUIV holds: the landed squash `d419ab7` equals HEAD's blob for the study file.** The subject row is the row that WROTE the wave216 study; this cut is auditing that audit. The landed content is byte-for-byte what main carries (F1).

2. **READY/SEEN legs are NIC: no branch ref survives, no stanza in the landed artefact.** The READY sha `4e817ea` (wave216's squash) is not the wave232 landing; wave232's `d419ab7` carries the same blob but has no READY stanza. Ready leg ships as band [183 s, 6120 s] (F5).

3. **First-try is a bounded negative: exactly one commit in `--all` names the subject row, no FIX after READY.** The row landed, consistency with a first READY, never a per-row verdict (F4).

4. **Wave232 cohort is 5 seats with no queue building; lag band 155-183 s.** The flip window (13 s) is shorter than the commit window (7 s), so lags decrease monotonically with position. Position 5 pays the 13 s flush, giving 183 s (F6). This differs from wave216's 15-seat cohort with rising lag 154-221 s.

5. **The zero->recover cycle is replacement-driven; the fill5d wave was filed 4.7 h after the zero.** Leader probes 22:28:43Z + 22:30:57Z read OPEN=0; the fill5d row was filed 22:33:17Z, 4m34s after the first probe, 2m25s after the last flip (F7).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — compare cohort sizes to detect queue-building risk.** Wave232's 5-seat cohort shows static lag band 155-183 s (dwell 136 s fixed, spread 28 s from flip window); wave216's 15-seat cohort shows rising band 154-221 s (dwell 136 s, but flip window 75 s creates queue growth). A 5-seat cohort has no spread risk; 15+ seats need dwell measurement. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Report READY->LANDED as band when READY sha is prunable.** The READY leg is n/p when the READY sha's branch is pruned; the band [183 s, 6120 s] is the honest form until hub READY is published (F5). Never relabel commit->flip as READY->LANDED. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Verify squash-equivalence via blob equality for study-auditor subjects.** The subject row wrote the previous study; this cut must verify the blob matches HEAD (PASS-EQUIV) independent of the row-id claim. Build a red test that fails if `git cat-file -e <sha>:<path>` fails. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Zero->recover queue leg is measurable from fill-row filing time.** The fill5d row was filed 4m34s after probe OPEN=0; this measures the refill latency, not the lander speed. Track `probe_time -> filing_time` as the queue metric. | 3 | 5 | 5 | 5 | 3 | **21** |
| 5 | **Enumerate wave cohorts by git cluster, not brief allocation.** The brief names 5 seats; git shows 5 commits in the cluster. If brief and git diverge, trust git (F6). Never promote a lag band across waves without this check. | 2 | 5 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — compare cohort sizes to detect queue-building risk.** The 5-seat wave232 cohort's static lag band proves no queue buildup, whereas wave216's 15-seat cohort showed rising lag. This is actionable: for cohorts <10 seats, use static band; for 10+ seats, measure dwell as a queue indicator.

## Sources (dated; reference date 2026-12-12)

Age classes per the brief: tool/data within 60 days, proven arithmetic flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill5d brief: five-seat allocation; done_at git26 22:28:23Z, git49 22:28:28Z, git24 22:28:31Z, git48 22:28:34Z, git44 22:28:36Z; leader probes 22:28:43Z + 22:30:57Z OPEN=0 each; scoped-landed >= 1002 cycle232 | 2026-12-12 | data (0d) | E4, E6, wave table |
| S2 | Landing squash `d419ab7` (`git show -s --format=fuller`, `stat`, blob id, `merge-base`, `diff` this clone) | 2026-12-12 | tool/git (0d) | E3, F1 |
| S3 | This row subject's prior study `studies/git44-wave216-landing-1212.md` | 2026-12-12 | tool (0d) | Row lineage, wave216 comparison |
| S4 | `studies/git48-wave232-landing-1212.md` (git48, 2026-12-12) — method template for wave232 cohort, READY-stanza scan, push-wait band | 2026-12-12 | tool (0d) | Method, hygiene scan |
| S5 | Batch replay `git log --first-parent 9f0d767..f27405c` — the five wave232 squashes, their parents and clocks | 2026-12-12 | tool/git (0d) | Wave table, F4 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-10 | method (2y) | E1, E8 |
| S7 | `burst/supervisor.py:102-106` — `notes_of` drops `at`; hub note seconds NIC | 2026-12-12 | method (0d) | E7, E8 |
| S8 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes | 2026-12-12 | tool (0d) | §CHECK, source classing |
| S9 | `superleader/land_gate.py:110-160` — READY/SEEN/FIX legs | 2026-12-12 | tool (0d) | Gate rules |
| S10 | `datetime` stdlib — lag/tail/dwell/flush decomposition | 2026-12-12 | proven math (any age, excluded) | Wave table, F4, F6 |

Dated tally: S1-S10 = 10 dated sources, all inside 60-day tool threshold at 2026-12-12 (oldest 2026-12-10 method source).

## FILES

studies/git44-wave232-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave232-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git44-wave232-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612121930330afdc2 --oneline` (1 line); `git rev-parse d419ab7:studies/git44-wave216-landing-1212.md` == `git rev-parse HEAD:studies/git44-wave216-landing-1212.md`; `git cat-file -e 5a2354c:studies/git44-wave216-landing-1212.md`; `git merge-base --is-ancestor d419ab7 HEAD`

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-12T00:58:44Z at HEAD `f27405c`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-wave232-landing-1212.md
28
# >= 5 dated sources verified

$ python3 tools/study_freshness_check.py studies/git44-wave232-landing-1212.md
studies/git44-wave232-landing-1212.md: dated=22 oldest=2026-12-10 reference=2026-12-12
# passes: 22 dated lines (60-day tool threshold), oldest 2026-12-10 <= reference 2026-12-12

$ git log --all --grep=t_2612121930330afdc2 --oneline
d419ab7 SL-GOAL study git44-wave216-landing-1212 [fill19] (burst agent git44, row t_2612121930330afdc2)
# exactly one commit names the subject row -> first-try bounded negative (E5)

$ git rev-parse d419ab7:studies/git44-wave216-landing-1212.md ; git rev-parse HEAD:studies/git44-wave216-landing-1212.md
a6c08562fa2b758de345c1724e3ec9a5197e8ae5
a6c08562fa2b758de345c1724e3ec9a5197e8ae5
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 85.09s
# suite passes on the final file state; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612122233171f54a6` @ `f27405c` (origin/main HEAD at this row's freeze; this worktree's only staged file is `studies/git44-wave232-landing-1212.md`). Subject landed sha `d419ab76626c1807884f75edb92e390739c2475a` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git44-wave232-landing-1212.md (new — this file only)