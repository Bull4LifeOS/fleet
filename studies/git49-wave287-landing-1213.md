# git49 wave287 landing 1213: subject row `t_261213095443973daf` (fill19e study git49-wave281) landed 2026-12-13T10:58:46Z as squash `10f5475` — READY sha `def8ad8` survives, push 10:45:51Z -> LANDED 775 s, and the landed payload still carries `<fill after run>` CHECK placeholders

Study date: 2026-12-13

Slug: `git49-wave287-landing-1213` · Seat: git49 · Subject row (just landed, the row to audit): `t_261213095443973daf` (SL-GOAL study git49-wave281-landing-1213 [fill19e]; filed 2026-12-13T09:54:43Z by row-id decode; done 2026-12-13T10:58:46Z per this brief's allocation) · This row (fill19h, cycle287 replacement): `t_261213110006173a2b` (filed 2026-12-13T11:00:06Z by row-id decode)
Vehicle landed by the subject row: `studies/git49-wave281-landing-1213.md` (squash `10f5475d15174480d3b31dd715a8a98dc8c8ed7e`, parent `27938716896e0186c389e316110696f485b2d2b6`, 1 file +160 -0, blob `9f3cc4614281ad5360170821bff332e189fdf788`)

FILES: studies/git49-wave287-landing-1213.md (new; this file only)

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

`tools/test_study_door.py` is absent in this worktree (measured: `ls tools/test_study_door.py` -> exit 2), so this note lives in this file per the seat's wave259/wave263/wave266b/wave269/wave279/wave281 precedent.

- **ASKS:** One new file `studies/git49-wave287-landing-1213.md` for seat git49: audit its own just-landed row `t_261213095443973daf` (done 2026-12-13T10:58:46Z in the 10:58:41-10:58:51Z five-row sweep, zeroing the seat) — its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >= 5 dated sources + ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent numbers. Stand down if the same file landed first from another row.
- **BEST:** Reuse-after-audit, study only. Anchors now measurable in this clone: the subject's build commit `def8ad8` and its surviving branch ref (both `refs/heads/burst/t_261213095443973daf` and `refs/remotes/origin/burst/t_261213095443973daf`, 5/5 of the sweep's remote refs survive), the push reflog (`update by push`, 10:45:51Z), the squash `10f5475`, the landed payload's own unfilled CHECK block (`git49-wave281-landing-1213.md:143-152`, `:160`), the lander gate (`superleader/land_gate.py`, last commit 2026-12-09), the push/note path (`burst/supervisor.py:537-538`, 2026-12-12), the freshness checker (`tools/study_freshness_check.py`, 2026-12-10), and the row-id decode convention (`tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11). No new tool, no code test: FILES allows this one markdown file only, and the brief CHECK grep is the red/green gate (run red first: exit 1, file absent).
- **DATA:** Brief clocks (B): subject done 2026-12-13T10:58:46Z; the sweep window 10:58:41-10:58:51Z; the sibling allocations git10 10:58:41Z, git11 10:58:48Z, git41 10:58:43Z, git46 10:58:51Z; 20 BURST-404 mirror-pending (fill19g, a different cohort), 5 todo backlog, 0 blocked git. Measured this run (M), local freeze 2026-12-13T11:04:47Z (`date -u`), HEAD `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc`. Git (M): build commit `def8ad8` (2026-12-13T10:44:11Z, parent `c1d3673`, message "the agent left these changes uncommitted", 1 file +160, blob `9f3cc46`); push reflog `def8ad8 refs/remotes/origin/burst/t_261213095443973daf@{2026-12-13 10:45:51 +0000}: update by push`; branch created 2026-12-13T10:17:49Z; squash `10f5475` (2026-12-13T10:56:11Z, parent `2793871`, same blob `9f3cc46`, +160 -0); both commits in `--all` name the subject row. Row-id decodes (D): subject filed 2026-12-13T09:54:43Z; this row filed 2026-12-13T11:00:06Z. Payload (P): the landed blob's CHECK output is three literal `<fill after run>` lines at `studies/git49-wave281-landing-1213.md:147,149,151`, and its READY stanza at line 160 reads "first-add sha PENDING". Runner log (M, outside the worktree): `burst_out/git49_t_261213095443973daf.jsonl` covers only the final door, 10:34:24-10:37:11Z, ending in a provider `429` retry (attempt 2). No board token/read is available to this seat (GET of the row route returned HTTP 401, measured this run), so hub note instants remain NIC and are never interpolated. Thresholds tool/code 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10); reference date 2026-12-13.
- **PLAN:** (1) stand-down probe — measured, slug absent, proceed; (2) replay the subject branch, its reflogs, build commit, push instant, squash and blob equality; (3) decode both row ids and compute every leg with stdlib `datetime`; (4) read the landed payload's own CHECK and READY blocks as evidence of what the row proved; (5) price the five-row sweep (squash window, done window, squash->done lags, branch survival); (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + both shas with READY->LANDED priced; ranked conclusion first = do first; only this file added; full suite green; READY note carries branch/sha + real CHECK output (no placeholder).

## Stand-down (Done-when 0)

Measured this run at 2026-12-13T11:04:47Z: `studies/git49-wave287-landing-1213.md` does not exist (`test -e` exit 1) and `git log --all --oneline -- studies/git49-wave287-landing-1213.md` returns 0 lines, so no same-file landing from another row stands this row down. The brief CHECK was run red before the write (`grep -cE` exit 1, file absent). The row proceeds.

## Freeze times

- Local: 2026-12-13T11:04:47Z (`date -u`, this run) at HEAD `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc`.
- Subject row filed: 2026-12-13T09:54:43Z (D, row-id decode `t_261213095443973daf`).
- Subject work started / branch created: 2026-12-13T10:17:49Z (M, reflog `branch: Created from origin/main`).
- Final agent door in the runner log: 2026-12-13T10:34:24Z-10:37:11Z (M, 167 s, ends on a `429` retry).
- Build commit `def8ad8` (the supervisor's fallback commit of the agent's uncommitted file): 2026-12-13T10:44:11Z (M).
- Push (`update by push`): 2026-12-13T10:45:51Z (M), sha `def8ad8f1c079`.
- SEEN + READY notes: immediately after the push by code order (`burst/supervisor.py:537-538`); the exact hub note seconds are NIC (no board read). READY is priced here at the push instant, 2026-12-13T10:45:51Z, ± the note post.
- Squash `10f5475`: 2026-12-13T10:56:11Z (M).
- LANDED note / done: 2026-12-13T10:58:46Z (B), 155 s after the squash.
- Sweep window (all five seats): 2026-12-13T10:58:41Z-10:58:51Z (B).
- This study row filed: 2026-12-13T11:00:06Z (D, row-id decode `t_261213110006173a2b`).

## Provenance key

**M** = measured this session in this worktree or the runner log (`git show`/`rev-parse`/`reflog`/`cat-file`/blob ids; JSONL timestamps).
**B** = brief-relayed hub clock (no live board read is claimed; GET of the row route returned HTTP 401 this run).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or stdlib-`datetime` arithmetic from named instants.
**P** = quoted by the landed payload file in this clone.
**NIC** = not in clone / not readable, named and never filled.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:54:43Z | D | Filing instant; the queue-wait leg below | When git49 actually claimed it (claim note is NIC) |
| E2 | Claim / work start | branch created 2026-12-13T10:17:49Z | M (reflog) | The row's build began 1386 s (23m06s) after filing | The claim-note second; a claim call may precede worktree creation |
| E3 | Claim / BURST-404 | no BURST-404 or claim note for this row in clone; the 20 BURST-404 mirror-pending rows are the separate fill19g cohort | NIC + B-negative | The subject is not one of the 404-mirror rows; that cohort's status must not be transferred to it | Any claim/mirror note second |
| E4 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | NIC | Ordering only (chain form named in the common audit spec) | Mirror/pulse instants |
| E5 | Agent turn tail | final door 2026-12-13T10:34:24Z-10:37:11Z; last event provider `429` retry, attempt 2 | M (runner log) | The turn was rate-limited after the file write and before the agent could run or fill its own checks | Earlier doors (their output was overwritten); the agent's own check seconds |
| E6 | Build commit | `def8ad8f1c079acb2d4396546684df87116bb64a`, 2026-12-13T10:44:11Z, parent `c1d3673`, +160 lines, blob `9f3cc46` | M | The bytes the row shipped, committed by the supervisor's fallback (message "the agent left these changes uncommitted") | That the agent committed them itself (it did not) |
| E7 | Push / READY | `refs/remotes/origin/burst/t_261213095443973daf@{2026-12-13 10:45:51 +0000}: update by push`; sha `def8ad8f1c079` | M (reflog) + code order | The branch tip at the push, 100 s after the build commit; code posts SEEN then READY right after a green push | The exact hub note seconds (NIC); the pytest tail text (NIC) |
| E8 | SEEN pytest line | exact tail NIC; code shape `SEEN: pytest on the branch: <tail> (agent N s, model M)` | NIC + M (code form) | A READY exists, so the supervisor's own `pytest -q` returned green before the note | Its duration/tail; the agent did not run it, the supervisor did |
| E9 | FIX rounds | none; one build commit, one squash, no FIX subject in `--all` | M-negative + B | First-try at row level (no lead FIX round) | That the row was complete: its own CHECK evidence was still a draft (E12) |
| E10 | Squash / LANDED sha | `10f5475d15174480d3b31dd715a8a98dc8c8ed7e`, 2026-12-13T10:56:11Z, parent `2793871`, +160 -0, blob `9f3cc46` | M | The landed payload and its landing instant; blob equal to the build commit's blob | The hub LANDED note's own sha field (NIC); the lead's apply second inside the squash |
| E11 | LANDED note / done | 2026-12-13T10:58:46Z (155 s after the squash) | B (+M for sha) | The row left the seat inside the 10:58:41-10:58:51Z sweep | Any hub note second beyond the relayed done instant |
| E12 | Payload's own evidence | CHECK output has three literal `<fill after run>` lines (`git49-wave281-landing-1213.md:147,149,151`); READY stanza line 160 says "first-add sha PENDING" | P | The landed row did NOT fill its own Done-when 3 (CHECK output) or its own READY sha | — (this is the defect itself) |
| E13 | Branch survival / PASS-EQUIV | both local and remote branch refs exist at `def8ad8`; build blob `9f3cc46` == squash blob `9f3cc46` | M | The builder tip is auditable this wave; landed bytes equal pushed bytes | Builder-tip == squash commit id (it is a squash; ids differ, bytes match) |
| E14 | Sweep composition (5 seats) | squash 10:55:55Z-10:56:19Z (24 s), done 10:58:41Z-10:58:51Z (10 s), squash->done 152-166 s, remote branch ref 5/5 present | M (git) + B (done) | The lander landed five rows as one batch; per-seat flip lag is tight | Why each seat was picked; the lead's exact per-row apply order |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> work start | 09:54:43Z -> 10:17:49Z | **1386** |
| work start -> build commit | 10:17:49Z -> 10:44:11Z | **1582** |
| build commit -> push | 10:44:11Z -> 10:45:51Z | **100** |
| push (READY) -> squash | 10:45:51Z -> 10:56:11Z | **620** |
| squash -> LANDED | 10:56:11Z -> 10:58:46Z | **155** |
| push (READY) -> LANDED | 10:45:51Z -> 10:58:46Z | **775** |
| filed -> LANDED | 09:54:43Z -> 10:58:46Z | **3843** |
| final door tail | 10:34:24Z -> 10:37:11Z | **167** |
| 429 -> fallback commit | 10:37:11Z -> 10:44:11Z | **420** |

## Question

Seat git49's subject row `t_261213095443973daf` — the fill19e row that wrote `studies/git49-wave281-landing-1213.md` — was flipped done at 2026-12-13T10:58:46Z in the five-row sweep, zeroing the seat. What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: the chain is now measurable end to end, not a bracket: filed 09:54:43Z (D) -> work start 10:17:49Z (M reflog) -> build commit `def8ad8` 10:44:11Z (M) -> push/READY `def8ad8` 10:45:51Z (M reflog) -> squash `10f5475` 10:56:11Z (M) -> LANDED 10:58:46Z (B). READY->LANDED = **775 s (12m55s)**, split into 620 s of lead-side wait and 155 s of post-squash note lag. It was **first-try** (no FIX, one build commit, one squash), but first-try did **not** mean complete: the landed payload's own CHECK output is three `<fill after run>` placeholders and its READY stanza says "first-add sha PENDING" (E12). The row shipped because the supervisor's independent `pytest -q` was green and it posted its own SEEN+READY, not because the payload proved its Done-when. The cause is visible in the runner log: a mid-turn `429` at 10:37:11Z cut the turn after the file write and before the agent's own check pass; the supervisor fallback-committed the written file at 10:44:11Z. The write survived, the evidence did not.

## Wave position — the five seats landed in the 10:58:41-10:58:51Z sweep

Tier M squash stamps and branch refs; tier B done instants and filing decodes (D). All five remote branch refs survive, so all five builders are auditable this wave — unlike wave281, where this seat's own study found no surviving branch and a READY bracket [138, 1752] s.

| Seat | Subject row | filed (D) | squash (M) | done (B) | squash->done (s) | remote branch (M) |
|---|---|---|---|---:|---:|---|
| git10 | `t_2612130919165de9ed` | 09:19:16Z | 10:55:55Z | 10:58:41Z | **166** | present `5718dd5` |
| git11 | `t_2612130931302bd8fa` | 09:31:30Z | 10:56:14Z | 10:58:48Z | **154** | present `dc8723c` |
| git41 | `t_2612130954301c9e59` | 09:54:30Z | 10:56:03Z | 10:58:43Z | **160** | present `5995f88` |
| git46 | `t_261213095438211533` | 09:54:38Z | 10:56:19Z | 10:58:51Z | **152** | present `ec106f7` |
| git49 | `t_261213095443973daf` | 09:54:43Z | 10:56:11Z | 10:58:46Z | **155** | present `def8ad8` |

Derived wave numbers (recomputed this run): squash span **24 s** (10:55:55Z-10:56:19Z); done span **10 s** (10:58:41Z-10:58:51Z); squash->done range **152-166 s** (spread 14 s). Git49's 155 s sits mid-cohort. The lander is not the bottleneck at flip time: the batch is tight, and git49's build leg (filed->push 3068 s) is 79.8% of its 3843 s row age.

## Findings

**F1 — The audit chain closed this wave: READY->LANDED is a point (775 s), not a bracket.** Both the build commit (`def8ad8`) and its branch ref survive, and the remote reflog records the push at 10:45:51Z; the squash (`10f5475`) and the done instant (10:58:46Z) then price the rest. This is the improvement over wave281 (no branch, bracket [138, 1752] s): a surviving branch ref plus a push reflog turns the chain's core clock from a bound into a measurement (E7, E10, E11, E13).

**F2 — The landed payload failed its own Done-when 3, and the gate did not see it.** The landed blob contains three literal `<fill after run>` lines in its CHECK output (lines 147, 149, 151) and its READY stanza says "first-add sha PENDING" (line 160). The hub READY note carried a real sha (`def8ad8f1c079`), but the file's own evidence block was a draft. `land_gate.decide()` reads note kinds and the READY sha prefix, not the payload's CHECK block, so an unfilled CHECK section is invisible to the land gate (E12; `superleader/land_gate.py:110-159`). This is exactly exam class 4/12 at row level: "done" without the check's own output, stopped only by the supervisor's independent suite.

**F3 — Cause: the 429 cut the turn after the write and before the checks; the fallback commit preserved the bytes, not the proof.** The runner log's final door runs 10:34:24-10:37:11Z and ends on a provider `429` retry (attempt 2). The build commit is the supervisor's fallback at 10:44:11Z (message "the agent left these changes uncommitted"), and the supervisor then ran `pytest -q` itself before pushing at 10:45:51Z. So the 160-line payload was written, but its own checker pass never happened. The independent suite is a real safety net, but it converts a missing-evidence row into a READY instead of a FIX (E5, E6, E8).

**F4 — The five-row sweep is a tight batch; the flip is not the cost.** Squashes span 24 s and done notes span 10 s; squash->done is 152-166 s, a 14 s spread (E14). With git49's build leg at 3068 s (79.8% of row age), the lander's 155 s is 4.0% of the row's life and 20.2% of READY->LANDED. Optimising the flip cannot move the fleet's throughput; the build leg can. This also means a "slow lander" story is not supported by this sweep — the batch is uniform.

**F5 — First-try must not be read as done-when-complete.** The row is first-try by the only evidence the chain can see: no FIX note subject, one build commit, one squash (E9). It still left a placeholder CHECK block (E12). A FIX-round count measures lead rework, not the row's own evidence obligation; a future audit that equates "first-try" with "complete" would miss exactly this failure (F2).

**F6 — The 429 event carries two clocks, so date from the reflog, not the retry payload.** The retry event at 10:37:11Z carries `retryAfterMs` 48,169,000 ms (~13h22m49s) while its `nextRetryAt` is 10:52:11Z (15 min later). The reflog and git commit stamps are single-clocked and agree with each other; this study prices every leg from those, not from the retry payload (E5, E7).

## Ranked conclusion (first = do first)

1. **Make the land gate read the payload's own evidence: fail red on `<fill after run>` or "PENDING" before LANDED.** The exact fault is a landed row whose CHECK block is a draft (F2). Add the check first (red on the landed blob `9f3cc46`), then green on a filled file; do not fix it with a sentence in notes (S07). This is the one action that would have stopped this row's defect at the gate rather than relying on a human reading the payload.
2. **Publish the push instant and READY sha on every allocation line, from the reflog.** The data is already in the clone (`update by push`, 10:45:51Z; branch ref `def8ad8`), and it converts READY->LANDED from a bracket to a point (F1). The wave281 study's first lesson was the same relay gap; this wave proves the data exists and was simply not put on the row.
3. **Treat a missing payload CHECK block as a FIX, not a READY.** The supervisor's independent green suite is necessary but not sufficient: if the file still says `<fill after run>` or "sha PENDING", post a FIX asking for the evidence, or post READY with the payload's incompleteness named. This closes F3's path where a rate-limited turn ships a draft.
4. **Keep branch refs for every readied row as a checked invariant.** This sweep is 5/5 surviving; wave281 was 0/16. A surviving ref plus its push reflog is what makes a row auditable end to end (F1, E13). A lander that prunes branches before the audit deletes its own evidence.
5. **Stop pricing the lander's flip as the fleet bottleneck.** At 152-166 s across five rows, the flip is 4.0% of git49's row age; the build leg is 79.8% (F4). Spend the next improvement on the build/queue leg, and quote the sweep numbers with their tiers so the conclusion is not re-derived from a single row.

## Sources (dated)

| # | Source | Date | Tier | Used in |
|---|---|---|---|---|
| S1 | Brief allocation for fill19h (this row): subject done 10:58:46Z; sibling done times git10 10:58:41Z, git11 10:58:48Z, git41 10:58:43Z, git46 10:58:51Z; sweep 10:58:41-10:58:51Z; 20 BURST-404 mirror-pending (fill19g), 5 todo backlog | 2026-12-13 | B | E3, E11, E14, wave table |
| S2 | Git replay this run at HEAD `f35ca7a`: build `def8ad8` (10:44:11Z, parent `c1d3673`, +160, blob `9f3cc46`); branch created 10:17:49Z; push reflog 10:45:51Z; squash `10f5475` (10:56:11Z, parent `2793871`, same blob); both refs present; two commits in `--all` name the row | 2026-12-13 | M | E1, E2, E6, E7, E10, E13 |
| S3 | Subject payload `studies/git49-wave281-landing-1213.md` (landed blob `9f3cc46`): CHECK output `<fill after run>` at lines 147/149/151; READY stanza line 160 "first-add sha PENDING" | 2026-12-13 | P | E12, F2 |
| S4 | `burst/supervisor.py` `d5cdeba`: fallback commit of agent changes, independent `pytest -q`, push, then SEEN+READY at lines 537-538 | 2026-12-12 | tool (60d) | E6, E7, E8, F3 |
| S5 | `superleader/land_gate.py` `2bc5454`: `decide()` reads note kinds + READY sha, not the payload's CHECK block (110-159) | 2026-12-09 | tool (60d) | F2, ranked 1 |
| S6 | `superleader/ready_note.py` `8d95d45`: `ready()`/`seen()` note formats | 2026-12-08 | tool (60d) | E7, E8 |
| S7 | `tests/test_fill23_claim_to_land_1210.py` `ba08c52`: row-id decode convention (147-148) | 2026-12-11 | tool (60d) | E1, wave table |
| S8 | `tools/study_freshness_check.py` `1a4a4c6`: 60-day tool / 2-year method thresholds | 2026-12-10 | tool (60d) / method (2y) | CHECK |
| S9 | Runner log `burst_out/git49_t_261213095443973daf.jsonl` (outside the worktree): final door 10:34:24-10:37:11Z, provider `429` retry attempt 2 | 2026-12-13 | M | E5, F3, F6 |
| S10 | Prior wave281 study `studies/git49-wave281-landing-1213.md`: no branch survived; READY->LANDED bracket [138, 1752] s (contrast this wave's point) | 2026-12-13 | P | F1, ranked 2, ranked 4 |

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave287-landing-1213.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git49-wave287-landing-1213.md`
- Suite: `python3 -m pytest -q`

## CHECK output

Measured this run (freeze `date -u` 2026-12-13T11:04:47Z), then re-run by the checker sub-agent; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave287-landing-1213.md
37
$ python3 tools/study_freshness_check.py studies/git49-wave287-landing-1213.md
studies/git49-wave287-landing-1213.md: dated=10 oldest=2026-12-08 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 96.44s (0:01:36)
```

## FILES

- studies/git49-wave287-landing-1213.md (new, this file only)

## READY

READY: branch `burst/t_261213110006173a2b`; first-add sha `e22432acf2892febf91f4f0ccb696d7157c28b13` (the first-add commit; a later commit restates this READY line and the CHECK output). CHECK output above is real: grep 37, freshness dated=10 oldest=2026-12-08 exit 0, suite 5093 passed.
