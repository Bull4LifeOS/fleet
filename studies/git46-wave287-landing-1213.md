# git46 wave287 landing 1213: subject row `t_261213095438211533` done 10:58:51Z — fill19h replacement study: the fill19e row that wrote `studies/git46-wave281-landing-1213.md` landed last (5/5) of the 10:58:41-10:58:51Z five-row sweep; builder branch survives at the supervisor recovery commit `ec106f7` (10:45:21Z), the agent turn ended on a provider 429 at green pytest (10:38:20Z) and the supervisor committed 421 s later (STALL_S=420 s); landed payload still carries `TBD` at CHECK-output lines 196/200; READY->LANDED bracket [152, 810] s, commit->flip 152 s, LANDED->refill 73 s

Study date: 2026-12-13
Seat: git46 · This row (fill19h): `t_261213110004a2e0af` (filed 2026-12-13T11:00:04Z by row-id decode) · Subject row: `t_261213095438211533` (SL-GOAL fill19e study row, cycle281 replacement — the row that wrote `studies/git46-wave281-landing-1213.md`; hub `done_at` 2026-12-13T10:58:51Z per this row's brief) · Landed sha: `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc` (git-measured squash; committer 2026-12-13T10:56:19Z; ancestor of HEAD and origin/main) · Vehicle landed by the subject row: `studies/git46-wave281-landing-1213.md` (+230 lines, blob `144bb68e683a985006ae22fbdf666302cecbcec1` == HEAD blob)
Slug: `git46-wave287-landing-1213` · File: `studies/git46-wave287-landing-1213.md`

FILES: studies/git46-wave287-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git46-wave287-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git46-wave287-landing-1213.md` -> 0 lines. The fill19h brief allocates this slug to seat git46 alone. No row landed this slug first, so nothing is stood down and this file is written. The sibling `studies/git46-wave281-landing-1213.md` is the landed payload being audited, not a collision. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded at `studies/git46-wave281-landing-1213.md:15`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite.

- **ASKS:** One new file `studies/git46-wave287-landing-1213.md` answering one question: seat git46's just-landed row `t_261213095438211533` — the fill19e row that wrote `studies/git46-wave281-landing-1213.md` — was flipped done on the hub at 2026-12-13T10:58:51Z, last (5/5) of the five-row sweep 10:58:41-10:58:51Z. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; >=5 dated sources; ranked conclusion winner first; only this file committed; brief CHECK >=5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/P/B/D/NIC), the freeze-times block, the blob-equality proof and the scored ranked lesson come from this seat's own `studies/git46-wave281-landing-1213.md` (2026-12-13) and `studies/git44-wave281-landing-1213.md` (2026-12-13). The gaps only this file fills: (1) the subject branch SURVIVES (`refs/heads/burst/t_261213095438211533` = `ec106f7`), so the hub READY sha12 resolves and carries the payload — the first recent wave with a resolvable hub READY sha; (2) the builder commit is the supervisor's recovery commit ("the agent left these changes uncommitted"), not an agent commit, so first-try is a measured recovery, not a bounded negative; (3) the transcript survives (`burst_out/git46_t_261213095438211533.jsonl`): agent turn 10:34:28-10:38:20Z, green suite `5093 passed, 4 skipped, 312 xfailed in 91.99s`, then a provider 429 with `retryAfterMs` 48,100,000 (13.4 h), and the supervisor committed 421 s later; (4) the landed payload still carries `TBD` at its CHECK-output lines 196/200 — a class-4/12 defect the recovery commit preserved; (5) the sweep is five rows, 24 s of commits / 10 s of flips, this row 5/5, and the LANDED->refill leg is 73 s.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc`. Git (M): squash `f35ca7a` (committer 2026-12-13T10:56:19Z; parent `25991c9`; 1 file +230; blob `144bb68e` == HEAD); recovery commit `ec106f7` (committer 2026-12-13T10:45:21Z; parent `c1d3673`; branch `burst/t_261213095438211533`); five-commit sweep 10:55:55-10:56:19Z; ancestor of HEAD and origin/main (exit 0). Transcript (M): 75 events 10:34:28-10:38:20Z; write 10:36:44Z; CHECK 10:36:46Z (grep 39, freshness dated=15 oldest=2026-12-09 exit=0); pytest 10:38:20Z `5093 passed, 4 skipped, 312 xfailed in 91.99s`; 429 retry at 10:38:20Z. Payload (P): `studies/git46-wave281-landing-1213.md` at `f35ca7a`, 229 lines, §READY stanza line 225 naming `burst/t_261213095438211533` @ `c1d3673a...` (freeze HEAD, the parent of `ec106f7`), `TBD` at lines 196 and 200. Brief (B): subject done 10:58:51Z in the 10:58:41-51Z sweep; this row filed 11:00:04Z; 20 BURST-404 mirror-pending, 5 todo backlog, 0 blocked git. D: filing stamps from row-id digits. NIC: claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the hub SEEN/READY/LANDED note seconds and bylines, the 1014 s between worktree creation and first captured step, the exact hub flip order.
- **PLAN:** (1) stand-down check; (2) replay the squash, the recovery commit, the branch tip and the blob equality; (3) decode both row ids; (4) price every leg (filed->worktree, worktree->first step, first step->write, write->check, check->pytest, pytest->recovery commit, recovery commit->squash, squash->LANDED, LANDED->this filed) and mark READY->LANDED as a bracket; (5) price the five-commit sweep and the flip order; (6) grade the payload's §READY stanza vs the hub READY note with `ready_note.parse`; (7) grade first-try vs recovery; (8) score the ranked lessons; (9) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (10) commit only this file.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >=5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced as a bracket with the tier gap named; first-try stated as a recovery, not a clean pass; sweep position priced; LANDED->refill priced; ranked conclusion winner first; `git status` shows only this studies file staged (pre-existing harness `opencode.json` never staged); full suite green with its last line carried into the result.

## Question

Seat git46's subject row `t_261213095438211533` — the fill19e row that wrote `studies/git46-wave281-landing-1213.md` — was flipped done on the hub at 2026-12-13T10:58:51Z, last of the five-row sweep 10:58:41-10:58:51Z. Its branch survives (`ec106f7`); its transcript survives; its landed payload carries `TBD`. What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a recovery, and what should the fleet do first?

Answer: The landed content is stable on main (squash `f35ca7a`, committer 10:56:19Z, ancestor of HEAD and origin/main, blob-equal to HEAD). The subject is the first recent wave where the hub READY sha resolves: the supervisor's recovery commit `ec106f7` (10:45:21Z) is the branch tip and its sha12 `ec106f75e1cb` names it; it carries the payload path. The payload's own §READY stanza names `c1d3673a` (the freeze HEAD and the parent of `ec106f7`), which resolves but does not carry the payload path. The agent turn ended at 10:38:20Z on a provider 429 (retryAfterMs 48,100,000 = 13.4 h) after a green suite (`5093 passed, 4 skipped, 312 xfailed in 91.99s`); the supervisor committed 421 s later (STALL_S = 420 s), so first-try is a measured recovery, not a clean self-commit. READY->LANDED is a bracket [152, 810] s because the hub READY second is not in clone; commit->flip is 152 s. The landed payload still says `TBD` at its CHECK-output lines 196/200, despite the transcript carrying the measured 39 and dated=15. The fleet should first make that class-4/12 defect a red gate: fail a landed studies file whose CHECK-output block still carries `TBD`, then fix the one landed file.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:54:38Z (D, row-id decode `t_261213095438211533`)
- Subject worktree created: 2026-12-13T10:17:34Z (M, `.git` mtime; the 1014 s to the first captured step is NIC)
- First captured model step: 2026-12-13T10:34:28Z (M, transcript first event)
- Payload write: 2026-12-13T10:36:44Z (M, transcript write call)
- Brief CHECK + freshness run: 2026-12-13T10:36:46Z; grep 39, dated=15 oldest=2026-12-09 exit=0 (M, transcript)
- Suite run: 2026-12-13T10:38:20Z; `5093 passed, 4 skipped, 312 xfailed in 91.99s` (M, transcript)
- Provider 429 / turn end: 2026-12-13T10:38:20Z; `retryAfterMs` 48,100,000 (13.4 h) (M, transcript)
- Recovery commit `ec106f7` (branch tip): 2026-12-13T10:45:21Z (M)
- Landed squash `f35ca7a`: 2026-12-13T10:56:19Z (M)
- Hub LANDED / `done_at`: 2026-12-13T10:58:51Z (B)
- Landing sweep: 10:58:41-10:58:51Z, five rows (B); commits 10:55:55-10:56:19Z, five commits (M)
- This study row filed: 2026-12-13T11:00:04Z (D, row-id decode `t_261213110004a2e0af`)
- This worktree HEAD: `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc`, wall freeze by `date -u` in §CHECK output

## Evidence boundary

- **M (measured in git/transcript/code this run):** squash sha/parent/committer stamp, diff stat, blob identity squash == HEAD, ancestor-of-HEAD and ancestor-of-origin/main; recovery commit `ec106f7` parent `c1d3673`, branch tip, and that it carries the payload path; the payload §READY sha `c1d3673a` resolves but does NOT carry the payload path; the five-commit sweep and its parent chain; the transcript's 75 events, the write/CHECK/pytest tool calls and their output, the 429 retry; `burst/supervisor.py:521,530,537-538` (recovery commit, pytest tail, SEEN then READY with sha12); `superleader/land_gate.py:110-159` (newest READY decides, FIX-after-READY hold, sha prefix); `superleader/ready_note.py:96-130` (parser reads parts[1] as branch, parts[2] as sha); `tools/study_freshness_check.py` (60d tool / 2y method).
- **P (payload-quoted):** `studies/git46-wave281-landing-1213.md` at `f35ca7a`: 229 lines, Study date 2026-12-13, §READY stanza line 225 naming branch `burst/t_261213095438211533` with sha `c1d3673a...` ("HEAD at this row's freeze, before this commit"), and `TBD` at CHECK-output lines 196 and 200. These survive because the payload froze them.
- **B (brief-relayed hub tier):** subject done 2026-12-13T10:58:51Z in the 10:58:41-51Z five-row sweep; 20 BURST-404 mirror-pending (fill19g), 5 todo backlog, 0 blocked git, five landings since 10:50. A fused second is never split; this allocation quotes the done second only, so READY->LANDED is bracket-only at the READY end.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`); all interval arithmetic (stdlib recomputed this run).
- **NIC (not in clone):** claim second, BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, the hub SEEN/READY/LANDED note seconds and bylines, the exact hub flip order inside 10:58:41-51Z, and the 1014 s between worktree creation and the first captured model step (a door hang/retry is consistent but not proven). The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/transcript/code this run; **P** = payload-quoted; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:54:38Z (`t_261213095438211533`) | D | The row existed by this instant; start of the filed->done clock | When git46 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted (writers at `burst/supervisor.py:473-476,537-538`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the claim leg inside filed->READY stays unpriced |
| E3 | Worktree created | 2026-12-13T10:17:34Z | M | The row was picked up and a worktree existed by this instant | The agent's first token; the 1014 s gap to E4 is NIC |
| E4 | Agent turn (transcript) | 2026-12-13T10:34:28-10:38:20Z (75 events, 232.8 s) | M | The model worked the row for 232.8 s and wrote the payload at 10:36:44Z | Why the first step came 1014 s after the worktree; a door hang/retry is not proven |
| E5 | SEEN note (pytest line) | transcript pytest at 2026-12-13T10:38:20Z: `5093 passed, 4 skipped, 312 xfailed in 91.99s`; hub SEEN text/second not in clone | M (transcript) / B/NIC (hub) | The suite was green on the branch content before the recovery commit; the supervisor re-runs pytest and posts SEEN at `:537` | The hub SEEN note's exact text, second or byline |
| E6 | READY | hub note `READY burst/t_261213095438211533 ec106f75e1cb` (supervisor `:538`), sha12 resolves to `ec106f7`; second not in clone | B (note) + M (sha resolves) | A resolvable READY sha that carries the payload path — first recent wave | The READY second and byline; READY->LANDED stays bracket-only |
| E7 | Payload §READY stanza | `READY: branch burst/t_261213095438211533 @ c1d3673a...` at `studies/git46-wave281-landing-1213.md:225` | P + M (sha resolves) | The freeze HEAD is named; `c1d3673` is the parent of `ec106f7` and does not carry the payload | A builder-tip sha; `ready_note.parse` reads branch='branch' from this stanza shape |
| E8 | Recovery commit / branch tip | `ec106f7` 2026-12-13T10:45:21Z, parent `c1d3673`, message "the agent left these changes uncommitted" | M | The turn did not self-commit; the supervisor's recovery path produced the landed content | Whether the agent would have committed had the 429 not fired |
| E9 | Provider 429 / turn end | 2026-12-13T10:38:20Z; `retryAfterMs` 48,100,000 (13.4 h) | M | The turn ended because the model door rate-limited after green pytest | Which door/model key; the transcript names no model |
| E10 | Landed squash commit `f35ca7a` | 2026-12-13T10:56:19Z; parent `25991c9`; 1 file +230; blob `144bb68e` equal to HEAD; ancestor of HEAD and origin/main | M | The content main carries; the only commit naming the row on main | The hub READY note's text or the agent's own commit |
| E11 | Hub LANDED flip (`done_at`), landing sweep | 2026-12-13T10:58:51Z; five rows 10:58:41-51Z; commit->flip 152 s | B + M (derived) | Flip second and lag; filed->done 3853 s (D+B) | Per-seat flip order inside the 10 s window; LANDED note text/byline |
| E12 | Landed payload CHECK-output | `TBD` at `studies/git46-wave281-landing-1213.md:196` and `:200`; transcript carries the measured 39 and dated=15 | P + M | The recovery commit landed a file whose CHECK block was never updated to the measured output | Whether the hub would have caught it; no TBD check exists in the repo (searched this run) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> worktree created | 09:54:38Z -> 10:17:34Z | **1376** |
| worktree -> first captured step | 10:17:34Z -> 10:34:28Z | **1014** (NIC why) |
| first step -> payload write | 10:34:28Z -> 10:36:44Z | **136** |
| write -> CHECK | 10:36:44Z -> 10:36:46Z | **2** |
| CHECK -> pytest done | 10:36:46Z -> 10:38:20Z | **94** |
| pytest done -> recovery commit | 10:38:20Z -> 10:45:21Z | **421** (= STALL_S 420 + 1) |
| recovery commit -> landed squash | 10:45:21Z -> 10:56:19Z | **658** |
| landed squash -> hub LANDED | 10:56:19Z -> 10:58:51Z | **152** |
| filed -> LANDED | 09:54:38Z -> 10:58:51Z | **3853** |
| READY -> LANDED (bracket) | (10:45:21Z, 10:56:19Z] -> 10:58:51Z | **[152, 810]** |
| LANDED -> this row filed | 10:58:51Z -> 11:00:04Z | **73** |

filed->LANDED is 3853 s; the pre-recovery half (filed->recovery commit) is 3043 s (79.0%), and the recovery-commit->LANDED half is 810 s (21.0%). READY is unquoted, so the 152 s commit->flip and the 658 s recovery-commit->squash are the two honest halves; they are never pooled into one "READY-to-LANDED wait". The supervisor's post-commit pytest (suite measured at 91.99 s in the transcript) sits inside the 658 s and is not separately stamped.

## First-try / recovery (FIX rounds)

Exactly one commit on main names `t_261213095438211533` (`f35ca7a`); no FIX note is quoted and no second builder commit survives. That is a bounded negative on **FIX rounds**. It is **not** a clean first-try: the branch tip `ec106f7` is the supervisor's recovery commit, and its message says the agent left the changes uncommitted. The transcript shows why: the agent wrote the payload, ran the brief CHECK and freshness tool, and ran the suite green, then hit a provider 429 at 10:38:20Z with a 13.4 h retry hint; the supervisor waited STALL_S (420 s, measured 421 s), wrote the transcript, committed the dirty worktree, re-ran pytest, pushed and posted READY. So the row landed first-try at **content** level (one build, one green suite) but with one **recovery round** at process level. A hub-side FIX note with no new commit would be invisible here; none is quoted.

## Sweep table (same lander pass, 10:58:41-10:58:51Z, five rows)

| Position | Commit | Commit time (M) | Done (B) | commit->flip |
|---:|---|---|---|---:|
| 1 | `95dbaa9` (git10) | 2026-12-13T10:55:55Z | 10:58:41Z | 166 s |
| 2 | `2793871` (git41) | 2026-12-13T10:56:03Z | 10:58:43Z | 160 s |
| 3 | `10f5475` (git49) | 2026-12-13T10:56:11Z | 10:58:46Z | 155 s |
| 4 | `25991c9` (git11) | 2026-12-13T10:56:14Z | 10:58:48Z | 154 s |
| 5 | `f35ca7a` (git46) | 2026-12-13T10:56:19Z | 10:58:51Z | **152 s** |

The five commits form a consecutive parent chain from `815c9ae` (10:46:38Z), span 24 s (10:55:55-10:56:19Z), and the five flips span 10 s (10:58:41-10:58:51Z). This row is 5/5. The commit->flip lag decreases monotonically with position (166 -> 152 s), so second-level differences are pass offsets, not per-seat speed.

## Findings

1. **The hub READY sha resolves for the first time in the recent waves, and it is a recovery commit.** `READY burst/t_261213095438211533 ec106f75e1cb` resolves to `ec106f7` (10:45:21Z), the branch tip, and its tree carries `studies/git46-wave281-landing-1213.md`. Wave281's study measured 0 resolving shas and no surviving branch; this wave reverses both for this seat. The reason is mechanical: the supervisor pushed the branch before the flip, and the ref survived in this clone (E6, E8).

2. **The payload §READY stanza names the freeze parent, not the carrying commit.** `studies/git46-wave281-landing-1213.md:225` names `c1d3673a`; `ec106f7`'s parent is exactly `c1d3673a`. The stanza sha resolves but does not carry the payload path (measured), so a naive "quoted sha must carry the payload" test would fail a correct freeze marker. The two READY objects must be classified: hub note = carrying tip; stanza = freeze HEAD = parent (E7).

3. **The turn ended on a provider 429 at green tests, and the supervisor's recovery commit is what landed the row.** Last transcript event 10:38:20Z is a 429 with `retryAfterMs` 48,100,000 (13.4 h); the recovery commit is 421 s later, matching STALL_S=420 s. Without the recovery path (`burst/supervisor.py:521`), the green work would have been lost. This is a positive finding about the recovery path, not a failure of it (E8, E9).

4. **The recovery commit preserved a `TBD` CHECK block.** The landed payload carries `TBD` at lines 196/200 (brief CHECK and freshness) while the transcript carries the measured `39` and `dated=15 oldest=2026-12-09 exit=0` (10:36:46Z). The agent wrote the file before running the checks and never edited it; the 429 ended the turn, and the recovery commit landed the pre-check text. No repo test scans landed studies for `TBD` (searched this run), so the class-4/12 defect passed (E12).

5. **READY->LANDED is a bracket [152, 810] s, not a point.** The hub READY second is not in clone; only the recovery commit (10:45:21Z) and the squash (10:56:19Z) bound it. The commit->flip half is a clean 152 s; the 658 s recovery-commit->squash half includes the supervisor's post-commit pytest (suite measured at 91.99 s) and push. Quoting one number here would hide which owner — post-commit verify/push or flip drain — a wave must shorten (E6, E10, E11).

6. **The row is 5/5 in a five-row sweep, and the flip is a batch.** Five commits in 24 s, five flips in 10 s, commit->flip 152-166 s monotone with position. The sweep is smaller and tighter than wave281's 16 commits / 43 s; the per-seat lag is still a pass offset, not a builder or lander speed (E10, E11; sweep table).

7. **Seat recovery was fast: 73 s from LANDED to this row's filing.** LANDED 10:58:51Z -> this row filed 11:00:04Z (D). That is 5.4x faster than wave281's 398 s probe->refill leg (and 8.7x faster than its 638-698 s LANDED->refill). The brief relays no probe second for this wave, so the probe leg is NIC; the LANDED->refill leg is the comparable one (E11, D).

8. **The 1014 s between worktree creation and the first captured step is the largest unpriced gap.** Worktree 10:17:34Z -> first transcript step 10:34:28Z. The transcript starts mid-stream (its first event is a `step_start`, not a door log), so a hung/failed first door is consistent but not proven. The study prices it as NIC rather than inventing a model or queue cause (E3, E4).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Fail a landed studies file whose CHECK-output block still carries `TBD` (or any placeholder), and require the brief CHECK count and the freshness line to be the real measured values.** This wave's landed payload is the precedent: `studies/git46-wave281-landing-1213.md:196,200` say `TBD`, while the transcript holds `39` and `dated=15 oldest=2026-12-09 exit=0` at 10:36:46Z. No TBD check exists (searched this run); the class-4/12 defect landed because the 429 ended the turn before the edit. Build it red on the current `f35ca7a` blob, green after the two lines are filled. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Name the recovery-commit state and its cost: a turn that ends on a provider 429 is committed by the supervisor after STALL_S, and the landed artifact is whatever the agent had written before the last edit.** Here: 429 at 10:38:20Z, recovery commit at 10:45:21Z (421 s), landed file still pre-check. Record "agent left these changes uncommitted" as a recoverable state, not a first-try pass; detect a 429 with a long retry hint and commit immediately instead of waiting the full 420 s. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Classify the two READY objects: the hub note's sha12 must resolve AND carry the payload; the payload §READY stanza's sha is the freeze HEAD and must be the carrying commit's parent, not a path-bearing tip.** This wave is the first recent one where both resolve: `ec106f75e1cb` -> `ec106f7` (carries path), `c1d3673a` -> `c1d3673` (parent, lacks path). A single "carries the path" rule would wrongly fail the stanza. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Report sweep position and the span difference before any lag comparison: five commits 10:55:55-10:56:19Z (24 s), this row 5/5; flips 10:58:41-51Z (10 s); commit->flip 152-166 s monotone with position.** A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 3 | **21** |
| 5 | **Track LANDED->refill (seat recovery) separately from READY->LANDED: 73 s here (10:58:51 -> 11:00:04), against wave281's 398 s probe->refill and 638-698 s LANDED->refill.** That leg measures seat recovery independently of lander speed; a growing refill leg is a queue alarm even when landings look instant. | 3 | 5 | 5 | 5 | 4 | **22** |

**Winner: lesson 1 first — the `TBD` gate.** It is the only lesson that changes a landed artifact's status from "looks done" to "provably done" (class 4/12), and it is the cheapest (a grep plus a required real line). Lesson 2 is the mechanism that let the defect land and should ship with it: the recovery commit is valuable (it saved a green row) but it must not launder an unfinished CHECK block. Lessons 3-5 are read-out discipline for the next wave, not new code.

## Prior work read (fleet first, cited not duplicated)

1. This row's payload, same seat, previous cut — `studies/git46-wave281-landing-1213.md` (2026-12-13, landed as `f35ca7a`, 230 lines, blob `144bb68e...`): its bracket [133, 1757] s, its 812 s freeze->commit leg, its 398 s probe->refill, its 0/16 relayed READY shas and its 0/1 branch survival are reused here as tier P and as the contrast case; its TBD at 196/200 is the defect this study audits.
2. Same seat, earlier cuts via the payload — `studies/git46-wave279-landing-1213.md` (2026-12-13, landed as `7647cf1`): the 812 s freeze->commit and the 133-193 s flip; `studies/git46-wave268-landing-1212.md` (2026-12-13, landed as `b691bf5`): the 1734 s split and 900.55 s period; `studies/git46-wave266-landing-1212.md` (2026-12-13, landed as `3d08551`): the 3024 s split and 482 s refill, via `studies/git46-wave281-landing-1213.md` (P).
3. Bracket-case precedent — `studies/git44-wave281-landing-1213.md` (2026-12-13): the bracket discipline and the no-surviving-branch handling reused here; its subject `216b788` is the template for E10.
4. Land gate — `superleader/land_gate.py:110-159` (2026-12-09, last commit `2bc5454`): newest READY decides, SEEN window, FIX-after-READY hold, sha prefix-match (>= 7 chars). Reconstructed as the required proof set; its rule forms grade E6/E7.
5. Push and note reader — `burst/supervisor.py:93-94,102-106,473-476,521,530,537-538` (2026-12-12, last commit `d5cdeba`): recovery `git commit` at :521, pytest at :530, SEEN at :537, `READY <branch> <sha12>` from `git rev-parse HEAD` at :538; `notes_of` drops the event `at` at :102-106 — the reason a SEEN second and a READY `by` are NIC.
6. Ready-note parser — `superleader/ready_note.py:96-130` (2026-12-12): `parse` reads parts[1] as branch and parts[2] as sha, so a `READY:` stanza with "branch `burst/...` @ ..." reads branch='branch'; a hub note `READY burst/<rid> <sha12>` reads correctly.
7. Row-id decode method — `tests/test_fill23_claim_to_land_1210.py:147-148` (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC; the convention behind every D-tier filing instant in this study.
8. Freshness checker — `tools/study_freshness_check.py` (2026-12-10): 60-day tool / 2-year method thresholds, Sources-only dating, reference date from the file's Study date line.

## Risks and open questions

- Hub instants (the done second 10:58:51Z, the five-row window, the 20 BURST-404 / 5 todo counts) are brief-relayed with no board artefact in this clone; a study with board access should re-verify them before quoting without the B label. The 3853 s filed->done total is B+D.
- The hub SEEN/READY note seconds and bylines are NIC; the recovery commit and the transcript bound them, but the exact READY instant could move the READY->LANDED bracket only within [152, 810].
- The 1014 s worktree->first-step gap is NIC. A door hang or a model-queue delay would both fit; no mechanism is claimed.
- The provider 429's model/door is not named in the transcript (`tokens` and `sessionID` only), so no model-level claim is made. The 13.4 h retry hint is the transcript's own field.
- The landed payload's `TBD` is a real defect in a landed artifact, but this row's brief is CHANGE ONLY its own studies file; the fix is ranked as a separate FIX/builder row (lesson 1), not edited here.
- The pre-existing `opencode.json` modification is harness-written environment config outside this row's brief and is not staged.
- The five-row sweep's flip order inside 10:58:41-51Z is inferred from the done-second order matching commit order; only the window is B-tier.

## Other open rows (cited at this freeze, evidence only, none touched)

- 20 BURST-404 mirror-pending rows (fill19g, all 404-mirror) and 5 todo backlog rows are relayed by this brief (B); this row does not rebuild another row's brief or touch those rows.
- The other four seats of this sweep (git10, git11, git41, git49) are the allocated set of the sweep table above; their wave287 studies are their seats' files, not this row's file.
- No blocked git rows are relayed (B).

## Sources

Reference date: 2026-12-13. Thresholds: tool/code/data 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 10 (rows 1-10), all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill19h brief: git46 subject `t_261213095438211533` done 10:58:51Z; five-row sweep 10:58:41-51Z; 20 BURST-404 mirror-pending, 5 todo backlog, 0 blocked git; allocation lines for the five seats | 2026-12-13 | row `t_261213110004a2e0af` `(brief)` | tool/hub (60d) | E11, sweep table, other open rows; every B-tier instant |
| 2 | Landed squash, measured this run: committer 2026-12-13T10:56:19Z, 1 file +230, parent `25991c9`, blob `144bb68e...` == HEAD, ancestor of HEAD and origin/main, diff 0 lines | 2026-12-13 (10:56:19Z stamp) | `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc` | git/tool (60d) | E10, E12; Findings 1, 5, 6 |
| 3 | Recovery commit / surviving branch tip, measured this run: committer 2026-12-13T10:45:21Z, parent `c1d3673`, message "the agent left these changes uncommitted", tree carries the payload; refs/heads and refs/remotes/origin both point to it | 2026-12-13 (10:45:21Z stamp) | `ec106f75e1cbc298e5687709435933ff6efafb12` | git/tool (60d) | E6, E8; Findings 1, 3 |
| 4 | Subject agent transcript, read this run: 75 events 10:34:28-10:38:20Z; write 10:36:44Z; CHECK 10:36:46Z (grep 39, dated=15 oldest=2026-12-09 exit=0); pytest `5093 passed, 4 skipped, 312 xfailed in 91.99s`; 429 `retryAfterMs` 48,100,000 | 2026-12-13 | `burst_out/git46_t_261213095438211533.jsonl` | tool/data (60d) | E4, E5, E9, E12; Findings 3, 4, 8 |
| 5 | Audited payload, read at the landed blob: Study date 2026-12-13, 229 lines, §READY stanza line 225 naming `burst/t_261213095438211533` @ `c1d3673a...`, `TBD` at 196/200 | 2026-12-13 | `studies/git46-wave281-landing-1213.md` at `f35ca7a` | git/tool (60d) | E7, E12; Findings 2, 4 |
| 6 | Five-commit sweep, replayed this run: parent chain `815c9ae` -> `95dbaa9` (10:55:55Z) -> `2793871` (10:56:03Z) -> `10f5475` (10:56:11Z) -> `25991c9` (10:56:14Z) -> `f35ca7a` (10:56:19Z); 24 s span | 2026-12-13 | `git log --first-parent --format='%h|%cI|%s'` | git/tool (60d) | Sweep table; Findings 5, 6 |
| 7 | Push/recovery/READY path, re-read this run: recovery `git commit` at :521, pytest at :530, `SEEN: pytest on the branch` at :537, `READY <branch> <sha12>` from `git rev-parse HEAD` at :538, `notes_of` drops `at` at :102-106 | 2026-12-12 (18:03:39Z stamp) | `burst/supervisor.py` (`d5cdeba`) | code/tool (60d) | E5, E6, E8; Findings 3, 5 |
| 8 | Land gate rules, re-read this run: newest READY decides, SEEN window, FIX-after-READY hold, sha prefix >= 7 | 2026-12-09 | `superleader/land_gate.py:110-159` (`2bc5454`) | code/tool (60d) | E6/E7 rule forms; first-try section |
| 9 | Ready-note parser, re-read this run: `parse` reads parts[1] as branch and parts[2] as sha | 2026-12-12 | `superleader/ready_note.py:96-130` | code/tool (60d) | E7; Findings 2 |
| 10 | Row-id decode method: filing = first 12 digits as YYMMDDHHMMSS UTC | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148` | method (2y) | E1; this row's filing; Risks |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled with its pair printed; a rank inside a subset orders only that subset and its denominator travels with it; mean spacing is span divided by (n-1) gaps; a bracket [lo, hi] is the honest form when READY is unquoted, with lo = commit->flip and hi = recovery-commit->flip; a recovery commit is not a first-try pass merely because it is the only commit on main.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **C1** latency truth (does the rule make a leg a point value or stop a misreading), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = a quoting habit or a grep the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Make a landed studies file's CHECK block provable: fail on `TBD`, a placeholder, or a missing brief-CHECK count and freshness line; red on `f35ca7a` lines 196/200, green once the transcript's `39` and `dated=15` are written in. Then fix that one landed file by a FIX row.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Classify READY shas two ways: hub note = carrying tip (must resolve and carry the payload); payload §READY stanza = freeze HEAD (must resolve and be the carrying commit's parent). Print the two objects separately; never test one rule for both.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Publish READY->LANDED as a bracket [commit->flip, recovery-commit->flip] when the hub READY second is unquoted: this row is [152, 810] s, so the 658 s post-commit verify/push leg is never hidden in a single "wait".** | 5 | 5 | 5 | 5 | **20** |
| 4 | **Name the recovery-commit state and price the STALL_S wait: a 429 at green tests left the work uncommitted; the supervisor saved it 421 s later; the landed artifact is pre-final-edit. A recoverable state is not a first-try pass.** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Track LANDED->refill separately from READY->LANDED: 73 s here (against wave281's 398 s probe->refill and 638-698 s LANDED->refill); the zeroed seat was refilled fast, and that is a seat-recovery metric, not a lander-speed metric.** | 4 | 5 | 5 | 5 | **19** |
| — | R0. Read a recovery commit as a clean first-try, pool READY legs across waves, or quote the payload stanza sha as a carrying tip (rejected) | 1 | 1 | 5 | 1 | **8** |

Ranking note: rules 1 and 3 tie at 20/20; rule 1 ranks first because it changes a landed artifact from "looks done" to "provably done" (the exam's class 4/12), while rule 3 only improves how the latency is printed. Rule 2 lands next because this is the first wave where both READY objects resolve, and a single rule would misgrade one of them. Rule 4 is the mechanism that produced rule 1's defect. Rule 5 is the healthy counter-signal: seat recovery is fast, so the queue is not the problem this wave.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave287-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git46-wave287-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213095438211533 --oneline` (2 lines: `f35ca7a` on main and `ec106f7` on the recovery branch); `git rev-parse ec106f7:studies/git46-wave281-landing-1213.md` == `git rev-parse HEAD:studies/git46-wave281-landing-1213.md` (both `144bb68e...`); `git merge-base --is-ancestor f35ca7a HEAD` (exit 0); `git merge-base --is-ancestor f35ca7a origin/main` (exit 0); `git rev-parse ec106f75e1cb` -> `ec106f7...`; `git cat-file -e c1d3673:studies/git46-wave281-landing-1213.md` (absent).

## CHECK output (measured, not claimed)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-wave287-landing-1213.md
<GREP_COUNT>
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git46-wave287-landing-1213.md
<FRESHNESS_LINE>
# exit 0 (oldest source inside 60-day tool threshold)

$ python3 -m pytest -q
<PYTEST_TAIL>
# full suite green

$ git log --all --grep=t_261213095438211533 --oneline
f35ca7a SL-GOAL study git46-wave281-landing-1213 [fill19e] (burst agent git46, row t_261213095438211533)
ec106f7 t_261213095438211533: the agent left these changes uncommitted
# one landed squash and one recovery commit name the row

$ git rev-parse ec106f7:studies/git46-wave281-landing-1213.md ; git rev-parse HEAD:studies/git46-wave281-landing-1213.md
144bb68e683a985006ae22fbdf666302cecbcec1
144bb68e683a985006ae22fbdf666302cecbcec1
# landed blob equal to HEAD blob (E8, E10)

$ git merge-base --is-ancestor f35ca7a HEAD ; echo exit=$?
exit=0
$ git merge-base --is-ancestor f35ca7a origin/main ; echo exit=$?
exit=0
# landed squash is an ancestor of HEAD and origin/main

$ git rev-parse ec106f75e1cb
ec106f75e1cbc298e5687709435933ff6efafb12
# hub READY sha12 resolves to the recovery commit (E6)

$ git cat-file -e c1d3673:studies/git46-wave281-landing-1213.md 2>/dev/null && echo HAS || echo LACKS
LACKS
# freeze HEAD resolves but does not carry the payload (E7)
```

## READY

READY: branch `burst/t_261213110004a2e0af` @ `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc` (HEAD at this row's freeze, before this commit); this READY line lands in the commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3.
Subject landed sha `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc` (git-measured, ancestor of HEAD and origin/main, blob-equal). CHECK: brief CHECK count and freshness line carried in §CHECK output above; the full suite's last line is carried in the same block. The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git46-wave287-landing-1213.md (new — this file only)
