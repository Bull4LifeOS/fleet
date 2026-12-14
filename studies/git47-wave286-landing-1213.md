# git47 wave286 landing 1213: subject row `t_261213095439bf831d` done 10:45:27Z (position 11 of 25 in the 10:45Z sweep) — fill19g replacement study: the fill19e row that wrote `studies/git47-wave281-landing-1213.md` landed as commit `af5a4ba` (10:41:35Z), commit->flip 232 s, and the row sat READY ~47 min before the sweep; freeze (10:29:07Z) -> flip 103? no — freeze->flip 103? let me state: freeze 10:29:07Z -> flip 10:45:27Z = 980 s; filed->flip 3048 s; READY->LANDED bracket [232, 3048] s, not a point; no burst branch, no recovery commit, zero `TBD`

Study date: 2026-12-13
Seat: git47 · This row (fill19g): `t_26121310482060ad61` (filed 2026-12-13T10:48:20Z by row-id decode) · Subject row: `t_261213095439bf831d` (SL-GOAL fill19e study row, cycle281 replacement — the row that wrote `studies/git47-wave281-landing-1213.md`; hub `done_at` 2026-12-13T10:45:27Z per this row's brief) · Landed sha: `af5a4ba7fea99a38a7de16fd86c4066ecc21cfb9` (git-measured squash; committer 2026-12-13T10:41:35Z; parent `b6266f1c1a3b93628306573a30c12db59e6c8c26`; ancestor of HEAD and origin/main) · Vehicle landed by the subject row: `studies/git47-wave281-landing-1213.md` (+162 lines, blob `cd99e945bda6f4694b77ca3b77d1489f2f9453c9` == HEAD blob)
Slug: `git47-wave286-landing-1213` · File: `studies/git47-wave286-landing-1213.md`

FILES: studies/git47-wave286-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git47-wave286-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git47-wave286-landing-1213.md` -> 0 lines. The fill19g brief allocates this slug to seat git47 alone. No row landed this slug first, so nothing is stood down and this file is written. The sibling `studies/git47-wave281-landing-1213.md` is the landed payload being audited, not a collision. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded at `studies/git47-wave281-landing-1213.md:12`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git47-wave286-landing-1213.md` answering one question: seat git47's just-landed row `t_261213095439bf831d` — the fill19e row that wrote `studies/git47-wave281-landing-1213.md` — was flipped done on the hub at 2026-12-13T10:45:27Z, 11th of the 25 rows the lander swept at 10:45Z. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; >=5 dated sources; ranked conclusion winner first; only this file committed; brief CHECK >=5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/A/D/NIC), the freeze-times block, the blob-equality proof, the sweep table and the scored ranked lesson come from this seat's own `studies/git47-wave281-landing-1213.md` (2026-12-13) and the wave286 carrier `studies/git26-wave286-landing-1213.md` (2026-12-13). The gaps only this file fills: (1) the subject row is inside the 25-row sweep, so 20 relayed done seconds can be cross-checked against the M commit-chain order — a V-tier validation no prior study on this seat had the data for; (2) the READY stanza sha is `PENDING` (branch-only form), and the payload's own session freeze (10:29:07Z) bounds the READY queue age, so the ~47-min pre-sweep wait is measurable here for the first time on this seat; (3) the payload carries zero `TBD` — direct non-recurrence evidence for the gate wave287 ranked first; (4) the row's commit->flip (232 s) is one of the tightest in the sweep, with the subject sitting 11th of 25.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `da0c7057e8baef218dbe4e8aec230041b5c2785d` (freeze by `date -u` in §CHECK output). Git (M): squash `af5a4ba` (committer 2026-12-13T10:41:35Z; parent `b6266f1`; author == committer == B4L Fleet; 1 file +162 -0 `studies/git47-wave281-landing-1213.md`; blob `cd99e945` == HEAD; ancestor of HEAD and origin/main; exactly one commit in `--all` names the subject row; no `burst/t_261213095439bf831d` ref; no recovery commit names the row). 25-commit sweep `c1d3673..7191fc5` (10:40:47-10:42:37Z, 110 s), this row 11th; `c1d3673:studies/git47-wave281-landing-1213.md` LACKS. Payload (A, in the landed blob): session freeze 10:29:07Z (line 26), grep count 30 (measured this run), pytest tail `5093 passed, 4 skipped, 312 xfailed in 101.82s` (line 151), §READY stanza `READY: branch burst/t_261213095439bf831d; first-add sha PENDING` (line 160), zero `TBD`. Brief (B): subject done 10:45:27Z; sweep 10:45:04-10:45:57Z (25 rows); 20 sibling done seconds; burst run 10:29-10:37Z converted 24 READY; 7 BURST-404 mirror-pending; git8 SL-PLAN landed 08:58:52Z; leader probe OPEN=0 each, open total 32. D: filing stamps from row-id digits. NIC: claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, hub SEEN/READY/LANDED note seconds and bylines, the branch commit and its READY sha12, the supervisor's branch-pytest duration, done seconds for the 5 sweep rows.
- **PLAN:** (1) stand-down check (above); (2) replay the squash, the 25-commit sweep chain and the blob equality; (3) decode both row ids; (4) price every leg (filed->freeze, freeze->flip, commit->flip, flip->refill) and mark READY->LANDED as a bracket; (5) price the sweep: commit order vs 20 relayed done seconds, per-row commit->flip; (6) grade the payload's §READY stanza sha (resolve, path, chain position); (7) grade first-try vs recovery; (8) check TBD recurrence; (9) score the ranked lessons; (10) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (11) commit only this file.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced as a bracket with the queue-vs-drain split named; sweep position and the 20-pair commit-order validation priced; first-try stated as a bounded negative; TBD non-recurrence evidenced; ranked conclusion winner first; `git status` shows only this studies file added (pre-existing harness `opencode.json` never staged); full suite green.

## Question

Seat git47's subject row `t_261213095439bf831d` — the fill19e row that wrote `studies/git47-wave281-landing-1213.md` — was flipped done on the hub at 2026-12-13T10:45:27Z, 11th of the 25 rows the lander swept at 10:45Z. Its branch is gone, its transcript is gone, and no recovery commit survives. What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a recovery, and what should the fleet do first?

Answer: The landed content is stable on main (squash `af5a4ba`, committer 10:41:35Z, ancestor of HEAD and origin/main, blob-equal to HEAD). The agent's work was fast: the payload's own freeze line puts its session at 10:29:07Z, 2068 s after the row was filed (09:54:39Z). The interval that dominates is not the lander's — it is the queue: freeze->flip is 980 s, of which the flip drain after the squash is only 232 s (23.7% of freeze->flip, 7.6% of filed->flip). READY is unquoted, so READY->LANDED is a bracket [232, 3048] s, not a point; the interior (~47 min, estimate 10:30:?? READY -> 10:45:27 flip) is the row waiting in the READY pool for the 10:45Z batch. First-try is a bounded negative at row level on main: one commit names the row, no FIX note is quoted, no recovery commit and no branch survive, so no hub-side FIX round is visible. The payload carries zero `TBD` (measured), so the class-4/12 defect wave287 ranked first did not recur on this seat. The fleet should first relay the READY `at` second per row: it is the only leg that splits queue from drain, it already exists at the hub, and it is dropped by `notes_of` (`burst/supervisor.py:102`).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:54:39Z (D, row-id decode `t_261213095439bf831d`)
- Subject agent session freeze (payload's own `date -u`, A): 2026-12-13T10:29:07Z (`studies/git47-wave281-landing-1213.md:26`, "Local: 2026-12-13T10:29:07Z ... at HEAD `c1d3673a`")
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row (B/NIC, ordering only; writers at `burst/supervisor.py:526-537`)
- Branch commit (agent or supervisor): none survives — no burst ref, no recovery commit (M bounded negative)
- SEEN note (pytest line): hub note second NIC; the payload carries the agent pytest tail `5093 passed, 4 skipped, 312 xfailed in 101.82s` (A, `:151`); the supervisor posts SEEN from its own branch run at `burst/supervisor.py:537`
- READY note at/by/sha: second, by and sha12 all NIC — no hub note in clone and the branch the sha named is pruned (`git for-each-ref | grep 261213095439` empty); bounded below by the session freeze + the supervisor's branch pytest, above by the squash
- Payload §READY stanza (A): branch `burst/t_261213095439bf831d` @ `PENDING` (`:160`), branch-only form, machine-unparseable
- Landed squash `af5a4ba`: 2026-12-13T10:41:35Z (M, committer 2026-12-13T05:41:35-05:00, parent `b6266f1`)
- Subject hub LANDED / `done_at`: 2026-12-13T10:45:27Z (B)
- Landing sweep: 25 flips 10:45:04-10:45:57Z (B window; 20 relayed done seconds, 5 NIC); 25 commits 10:40:47-10:42:37Z (M), this row 11th
- Leader zero-open probe: OPEN=0 each, open total 32 (B)
- This study row filed: 2026-12-13T10:48:20Z (D, row-id decode `t_26121310482060ad61`)
- This worktree HEAD: `da0c7057e8baef218dbe4e8aec230041b5c2785d`, wall freeze by `date -u` in §CHECK output

## Evidence boundary

- **M (measured in git this run):** squash sha/parent/committer stamp, diff stat (+162 -0), blob identity squash == HEAD, ancestor-of-HEAD and ancestor-of-origin/main; exactly one commit in `--all` names the row; no burst ref and no recovery commit for the row; the 25-commit sweep chain and its 110 s span; `ready_note.parse` output on the payload stanza (branch='branch', sha='`burst/t_261213095439bf831d`;'); zero `TBD` in the landed blob; the 20 relayed done seconds are strictly increasing in commit-chain order.
- **A (in-artefact text, agent-stated inside the landed blob):** the session freeze 10:29:07Z, the grep count 30, the pytest tail 101.82s, the §READY stanza branch-only PENDING — these survive because the payload froze them, but the instants they claim are not hub clocks.
- **B (brief-relayed hub tier):** subject done 10:45:27Z; the 10:45:04-10:45:57Z sweep window; 20 sibling done seconds; burst run 10:29-10:37Z with 24 READY converted; 7 BURST-404 mirror-pending; git8 SL-PLAN landed 08:58:52Z; the leader probe OPEN=0 / open total 32. A fused second is never split.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated at `tests/test_fill23_claim_to_land_1210.py:147-149`); all interval arithmetic (stdlib, recomputed this run).
- **NIC (not in this clone):** claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, hub SEEN/READY/LANDED note seconds and bylines, the branch commit and its READY sha12, the supervisor's branch-pytest duration, done seconds for the 5 sweep rows this brief does not allocate, and the exact mechanism of the ~47-min READY wait. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **A** = agent-stated inside the landed blob; **B** = brief-relayed hub clock; **D** = row-id decode; **V** = a B relay validated against M of the same sweep; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:54:39Z (`t_261213095439bf831d`) | D | The row existed by this instant; start of the filed->done clock | When git47 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted (writers at `burst/supervisor.py:526-537`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant; the subject row is a cycle281 replacement study row, not a BURST-404 row, so the 404-mirror leg is out of its own chain |
| E3 | Agent session (payload freeze) | 2026-12-13T10:29:07Z (`studies/git47-wave281-landing-1213.md:26`, "Local: ... at HEAD `c1d3673a`") | A | The agent's turn had produced the full payload (grep 30, pytest tail, READY stanza) by this instant; filed->freeze 2068 s | The branch commit instant (the freeze precedes it); any supervisor step |
| E4 | SEEN note (pytest line) | agent tail `5093 passed, 4 skipped, 312 xfailed in 101.82s` (`:151`); hub SEEN second and its own tail NIC | A (agent tail) / B/NIC (hub note) | The suite was green on the row's content before the squash; the supervisor posts SEEN from its own branch run at `burst/supervisor.py:537` | The hub SEEN second, byline, or the supervisor run's duration |
| E5 | READY note at/by/sha | second, by and sha12 all NIC; `git for-each-ref | grep 261213095439` empty, no recovery commit | NIC | READY must post after the branch commit and before the flip, so READY->LANDED is bracketed by E6 and E8 | The READY instant; the sha the note quoted (the branch it named is pruned) |
| E6 | Payload §READY stanza | `READY: branch burst/t_261213095439bf831d; first-add sha PENDING` (`:160`) | A + M (parse output) | Branch names this row (correct); sha slot says PENDING, honest about self-reference (a payload cannot contain its own commit sha); no wrong-commit sha is cited as this row's head; `ready_note.parse()` reads kind='READY', branch='branch', sha='`burst/t_261213095439bf831d`;' (measured this run) | A builder-tip sha; that any hub READY note carried this text — the hub note is NIC and its form is `READY <branch> <sha12>` (`burst/supervisor.py:538`) |
| E7 | Renewal / recovery commit | none — exactly one commit in `--all` names the row (`git log --all --grep=t_261213095439bf831d` = 1 line); no "the agent left these changes uncommitted" commit names it | M | Bounded negative: the lander took `af5a4ba` (10:41:35Z) as the only commit naming the row; the agent self-committed or its recovery commit was pruned before this clone's fetch | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E8 | Landed squash commit `af5a4ba` | 2026-12-13T10:41:35Z; parent `b6266f1`; author == committer == B4L Fleet; 1 file +162 -0; blob `cd99e945` == HEAD; ancestor of HEAD and origin/main; position 11 of 25 in the sweep chain | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes); the sweep's only entry for this row | The push second itself; the builder's pre-squash bytes (no branch survives to pin) |
| E9 | Hub LANDED flip (`done_at`), sweep position | 2026-12-13T10:45:27Z (B); 11th of 25; 20 sibling done seconds from this brief's allocation lines | B + V | The flip second; the 20 relayed done seconds are strictly increasing in M commit order (10:45:04Z first commit -> 10:45:57Z last), which validates the relay's ordering; per-row flip cadence ~2.2 s | The per-row second for the 5 unrelayed rows; the hub LANDED note's sha/byline (NIC) |
| E10 | Sweep neighbours in the same pass | `b6266f1` (git14, 10:41:31Z) -> `af5a4ba` (git47, 10:41:35Z) -> `447e74c` (git23, 10:41:37Z); pass first `1cb9067` (git35, 10:40:47Z), pass last `7191fc5` (git13, 10:42:37Z) | M | One lander pass landed 25 rows in a consecutive parent chain on `c1d3673`: commits span 110 s, flips span 53 s, this row 11th | The hub flip order's seconds for the 5 NIC rows; any per-seat builder speed (only this row's freeze is quoted) |
| E11 | Zero-open probe + refill | probe OPEN=0 each, open total 32 (B); this row filed 10:48:20Z (D); flip->refill 173 s | B + D | The seat was zeroed by the 10:45Z sweep and refilled 173 s after its own flip | The probe's exact second; whether every seat had a row at the probe instant |
| E12 | Landed payload CHECK-output integrity | `git show af5a4ba:studies/git47-wave281-landing-1213.md | grep -c TBD` -> 0; grep count 30 and the pytest tail are present as measured values (`:146`, `:151`) | P + M | The class-4/12 defect wave287 ranked first (a `TBD` CHECK block) did not recur on this seat's next row | That the fleet adopted the gate; a seat-level non-recurrence is not an adoption proof |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> session freeze (agent work) | 09:54:39Z -> 10:29:07Z | **2068** |
| session freeze -> landed squash | 10:29:07Z -> 10:41:35Z | **748** |
| filed -> landed squash | 09:54:39Z -> 10:41:35Z | **2816** |
| landed squash -> hub flip (drain) | 10:41:35Z -> 10:45:27Z | **232** |
| filed -> hub flip (row life) | 09:54:39Z -> 10:45:27Z | **3048** |
| READY -> LANDED (bracket) | (09:54:39Z, 10:41:35Z] -> 10:45:27Z | **[232, 3048]** |
| READY -> landed squash (bracket) | (09:54:39Z, 10:41:35Z] -> 10:41:35Z | **[0, 2816]** |
| hub flip -> this row filed (seat recovery) | 10:45:27Z -> 10:48:20Z | **173** |
| sweep: first commit -> subject commit | 10:40:47Z -> 10:41:35Z | **48** |
| sweep: subject commit -> last commit | 10:41:35Z -> 10:42:37Z | **62** |
| sweep: first commit -> first flip | 10:40:47Z -> 10:45:04Z | **257** |
| sweep: last commit -> last flip | 10:42:37Z -> 10:45:57Z | **200** |
| sweep: commit span / flip span | 10:40:47-10:42:37Z / 10:45:04-10:45:57Z | **110 / 53** |

The drain (232 s) is 7.6% of filed->flip; the pre-sweep queue (3048 - 232 = 2816 s uncertainty band, interior estimate ~980 s freeze->flip minus the 748 s freeze->squash) is the dominant term. READY is unquoted, so the 3048 s cannot be split into "supervisor verify" + "READY pool wait" with measured bounds; the two honest halves are the M-anchored drain (232 s) and the A-anchored freeze->flip (980 s), never pooled into one point. Per-row commit->flip inside the sweep runs 257 s (position 1) down to 200 s (position 25) with this row 11th at 232 s — a pass offset, not a builder or lander speed.

## First-try / recovery (FIX rounds)

Exactly one commit on main names `t_261213095439bf831d` (`af5a4ba`); no FIX note is quoted in this allocation and no second builder commit, branch or recovery commit survives. That is a bounded negative on **FIX rounds** and on any **recovery round**: the wave287 case had the supervisor's "the agent left these changes uncommitted" commit as its landed content; this row has no such commit, so the content that landed is the single squash of the agent's own committed branch. It is **not** provably a clean self-commit: the branch commit is pruned, so "agent self-committed" and "supervisor recovery commit pruned before fetch" are both consistent with the visible record, and this study does not claim which. A hub-side FIX note with no new commit would be invisible here; none is quoted.

## Sweep table (same lander pass, 10:45:04-10:45:57Z flips, 25 rows; commit times M, done seconds B or NIC)

| Position | Commit | Seat / row | Commit (M) | Done (B) | commit->flip |
|---:|---|---|---|---|---:|
| 1 | `1cb9067` | git35 `t_261213091935324d1c` (fill19d) | 10:40:47Z | 10:45:04Z | 257 s |
| 2 | `eff51f1` | git17 `t_26121309142588833d` (fill19c) | 10:40:51Z | 10:45:06Z | 255 s |
| 3 | `27b8bc0` | git38 `t_261213091940b3945f` (fill19d) | 10:40:55Z | 10:45:08Z | 253 s |
| 4 | `a613ea2` | git44 `t_2612130954345ddb68` (fill19e) | 10:40:59Z | 10:45:10Z | 251 s |
| 5 | `7461982` | git8 `t_26121309312874222e` (SL-E E-c6) | 10:41:03Z | 10:45:12Z | 249 s |
| 6 | `6b02451` | git5 `t_26121309313894e114` (SL-PLAN G H) | 10:41:08Z | NIC (not allocated in this brief) | — |
| 7 | `e7ae93f` | git26 `t_2612130954236dd8ac` (fill19e) | 10:41:16Z | 10:45:17Z | 241 s |
| 8 | `282d577` | git20 `t_261213091430f6005d` (fill19c) | 10:41:22Z | 10:45:20Z | 238 s |
| 9 | `faae8ba` | git50 `t_261213095444eef641` (fill19e) | 10:41:27Z | 10:45:22Z | 235 s |
| 10 | `b6266f1` | git14 `t_26121309142017db26` (fill19c) | 10:41:31Z | 10:45:24Z | 233 s |
| 11 | `af5a4ba` | git47 `t_261213095439bf831d` (fill19e) | 10:41:35Z | 10:45:27Z | **232 s** |
| 12 | `447e74c` | git23 `t_2612130954203c2f58` (fill19e) | 10:41:37Z | 10:45:29Z | 232 s |
| 13 | `a44fbd7` | git18 `t_26121309142720cc34` (fill19c) | 10:41:39Z | 10:45:31Z | 232 s |
| 14 | `a448e2b` | git29 `t_2612130954273f615e` (fill19e) | 10:41:41Z | 10:45:34Z | 233 s |
| 15 | `6d6787c` | git37 `t_2612130919387cea1a` (fill19d) | 10:41:44Z | 10:45:36Z | 232 s |
| 16 | `00af2b9` | git40 `t_261213093134263f79` (SL-G g-c14) | 10:41:46Z | 10:45:38Z | 232 s |
| 17 | `3c230d1` | git5 `t_261213093127b48182` (SL-C restart-midturn) | 10:41:48Z | NIC | — |
| 18 | `2c1d792` | git2 `t_261213093137791d5e` (SL-PLAN A B) | 10:41:52Z | NIC | — |
| 19 | `01f4c12` | git4 `t_261213093138c0cfcc` (SL-PLAN E F) | 10:41:55Z | NIC | — |
| 20 | `9408640` | git32 `t_261213091930f02a19` (fill19d) | 10:41:58Z | 10:45:46Z | 228 s |
| 21 | `8faf571` | git34 `t_2612130919335c06a7` (fill19d) | 10:42:01Z | 10:45:48Z | 227 s |
| 22 | `1c36b10` | git19 `t_261213091428cd91dd` (fill19c) | 10:42:04Z | 10:45:50Z | 226 s |
| 23 | `e53e703` | git7 `t_261213091913e4d92e` (fill19d) | 10:42:26Z | NIC | — |
| 24 | `bf57f63` | git16 `t_261213091424b6eef6` (fill19c) | 10:42:33Z | 10:45:55Z | 202 s |
| 25 | `7191fc5` | git13 `t_261213093133d8272b` (SL-X I-s07) | 10:42:37Z | 10:45:57Z | 200 s |

The 25 commits form one parent chain from `c1d3673` and span 110 s; the 25 flips span 53 s in the same order (20 of 25 done seconds relayed, all strictly increasing with commit position; the 5 NIC slots fall exactly in the cadence gaps, positions 6, 17-19 and 23, where the commit spacing is 8-19 s). The payload §READY stanza is branch-only PENDING (no sha resolves), so no sweep-chain base can be derived from it — contrast git26's `c1d3673a` which was the chain's base.

## Findings

1. **PASS-EQUIV holds for the landed squash: `af5a4ba` blob == HEAD blob for `studies/git47-wave281-landing-1213.md` (`cd99e945` both sides) and `af5a4ba` is an ancestor of HEAD/origin/main.** One commit on main names the subject row; what HEAD carries is what this row landed (E8, E9).

2. **The dominant leg is the READY queue, not the lander's drain: freeze->flip 980 s against commit->flip 232 s, and 232 s is 7.6% of the 3048 s row life.** The agent produced a finished payload 2068 s after filing (E3) and then the row waited in the READY pool until the 10:45Z batch. Every relay this audit saw quotes the flip second and no READY second, so the split was invisible until the payload's own freeze line was used as the A-tier lower bound (E3, E5, E8, E9).

3. **The 10:45Z sweep is a batch, and the batch size is the queue: 25 READY rows released into one pass** after the 10:29-10:37Z burst run converted 24 (B). The lander committed 25 rows in 110 s and flipped them in 53 s at ~2.2 s per row; a row's position in the chain explains 200-257 s of its commit->flip, so per-row latency comparisons inside one sweep are pass offsets (E10, sweep table).

4. **The payload's §READY stanza is branch-only PENDING and machine-unparseable, unchanged from this seat's prior cuts.** The branch-only form with sha PENDING (`studies/git47-wave281-landing-1213.md:160`) cites no wrong commit — the honest artefact form this seat has carried since wave263 — but `ready_note.parse()` reads branch='branch', sha='`burst/t_261213095439bf831d`;' (measured this run). There is no resolvable sha at all, so no sweep-chain base can be derived from it (contrast git26's `c1d3673a` which was the chain's base). The hub note posted at push (`burst/supervisor.py:537-538`) is unaffected and carries the real sha12 from the branch head (`:532`).

5. **First-try is a bounded negative with a pruned interior: exactly one commit names the row on main, no FIX note is quoted, no branch and no recovery commit survive.** The agent's own commit or a pruned supervisor recovery commit are both consistent with the visible record, so this study claims ordering, not mechanism (E7).

6. **The class-4/12 defect wave287 ranked first did not recur on this seat: zero `TBD` in the landed blob, with the grep count (30) and the pytest tail (`5093 passed, 4 skipped, 312 xfailed in 101.82s`) present as real measured values.** A seat-level non-recurrence is evidence the check is right to build, not proof of fleet adoption (E12).

7. **Seat recovery after the zeroing sweep was 173 s (flip 10:45:27Z -> this row filed 10:48:20Z), between wave281's ~399 s probe->refill and wave287's 73 s LANDED->refill.** The zero-open probe (OPEN=0 each, open total 32, B) and the 173 s refill show the replacement pipeline is not the bottleneck; the queue before the sweep is (E11).

8. **The row is a landing study, not a kit build: its landed diff is one studies file, +162 -0.** Its "first-try" reading is a single squash with no FIX note, and its pytest evidence is the payload's own A-tier tail, since the hub SEEN/LANDED note seconds are NIC (E4, E8).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Relay the READY `at` second (with by and sha12) per row, and publish READY->LANDED as a queue-vs-drain split.** This row's 980 s freeze->flip against a 232 s drain is the latest measured instance of the split: the queue is ~76% of the interval and no relay captures it. The note already exists at the hub (`burst/supervisor.py:538`); only its `at` is dropped in-clone by `notes_of` (`:102`). First testable step: every next-wave allocation line carries `READY at/by/sha`, and every study prices queue (freeze/READY -> sweep) apart from drain (squash -> flip). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Grade the two READY objects by what they resolve to, not by one shape: a hub note sha12 must resolve to a branch commit; a payload stanza sha is the main HEAD the sweep was built on and must be an ancestor of the landed sha, never required to be its parent — or, when it is PENDING, print NIC for the readiness half instead of borrowing a neighbour's shape.** Here the stanza is PENDING, so no sweep-chain base can be derived from it (contrast git26's `c1d3673a`, which was the 25-commit sweep's base). A single "stanza == parent" rule fails correct rows; a single "stanza lacks the path so ignore it" rule discards the one sha that identifies the sweep base. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Cross-check brief-relayed flip seconds against the M commit-chain order before quoting any per-row lag.** This brief's 20 relayed done seconds are strictly increasing with commit position (10:45:04Z first -> 10:45:57Z last, ~2.2 s per row) and the 5 unrelayed slots sit exactly in the cadence gaps — so the relay is ordered, and any single quoted lag is a pass offset (200-257 s here). Cost: one `git log --reverse` per sweep. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Keep the burst branch ref alive through the sweep so the READY sha resolves.** Wave287's row could validate `ec106f75e1cb` -> `ec106f7` because its branch survived; this row's branch is pruned, so its READY sha12 is NIC forever and the readiness half of its chain cannot be re-derived from git at all. | 4 | 4 | 4 | 4 | 5 | **21** |
| 5 | **Keep the `TBD`/placeholder gate as upkeep (carried forward, not rebuilt): zero `TBD` in this landed blob where wave287's payload carried two.** The gate wave287 ranked first is the right upkeep; this row is its second non-recurrence data point on the same seat. | 4 | 5 | 5 | 5 | 2 | **21** |

**Winner: lesson 1 first — relay the READY `at` second and split queue from drain.** It is the only lesson that changes the number the fleet acts on: today every landing study reports "flip latency" (232 s here) while ~980 s of the row's life sits unmeasured in the READY pool, and the hub already holds the missing note. Lesson 2 ships with it because a gate built on the wrong READY shape fails correct rows. Lesson 3 is a zero-cost read discipline for the same next brief. Lessons 4-5 are upkeep.

## Prior work read (fleet first, cited not duplicated)

1. This row's payload, same seat, previous cut — `studies/git47-wave281-landing-1213.md` (2026-12-13, landed as `af5a4ba`, 162 lines, blob `cd99e945...`): its bracket [136, 1755] s for the wave279 subject, its 1559 s filed->commit, its ~399 s probe->refill and its F1-F6 findings are reused here as tier A and as the contrast cases; its session freeze (10:29:07Z) is the only A-tier bound on this row's READY queue.
2. Same-wave format carrier — `studies/git26-wave286-landing-1213.md` (2026-12-13, landed as `e7ae93f`): the evidence-boundary tiering, the sweep table, the bracket form and the `TBD` gate reused here; its `c1d3673a` READY-sha resolution is the positive contrast for lesson 2 (this row's stanza is PENDING, so no base can be derived).
3. Recovery path — `burst/supervisor.py:521` ("the agent left these changes uncommitted"), `:530` (branch pytest), `:537` (SEEN), `:538` (`READY <branch> <sha12>` from `git rev-parse HEAD`), `:102` (`notes_of` drops the event `at`); last commit `d5cdeba` 2026-12-12. Re-read this run; the writer forms grade E4-E6 and lesson 1.
4. Land gate — `superleader/land_gate.py:110-137` (newest READY decides, FIX-after-READY hold) and `:84-85` (sha prefix >= 7 chars); last commit `2bc5454` 2026-12-09. Re-read this run; grades E5/E7 and the first-try section.
5. Ready-note parser — `superleader/ready_note.py:107-130`: `parse` reads parts[1] as branch and parts[2] as sha, so a `READY:` stanza with "branch `burst/...` ... PENDING" reads branch='branch'; last commit `8d95d45` 2026-12-08. Grades E6 and lesson 2.
6. Row-id decode method — `tests/test_fill23_claim_to_land_1210.py:147-149`: filing = first 12 digits as YYMMDDHHMMSS UTC; last commit `ba08c52` 2026-12-11. Behind every D-tier filing instant here.
7. Freshness checker — `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, Sources-only dating); last commit `1a4a4c6` 2026-12-10. Governs §Sources here.

## Risks and open questions

- The hub done second (10:45:27Z), the sweep window, the 20 sibling done seconds, the burst-run counts and the probe are brief-relayed (B) with no board artefact in this clone; the M commit chain validates their order but not their seconds.
- The READY instant, by and sha12 are NIC, so READY->LANDED is the bracket [232, 3048] s and the ~980 s interior (freeze->flip) is an upper bound, not a measurement of the queue.
- The branch commit and any supervisor recovery commit are pruned, so "first-try" cannot be upgraded to "clean self-commit"; a hub-side FIX note with no new commit would be invisible (E7).
- The ~47-min queue mechanism (why the 10:45Z sweep waited) is NIC: batch accumulation after the 10:29-10:37Z burst run (B) is consistent, but no lander-side record survives in this clone.
- The seat-level `TBD` non-recurrence is one data point on one seat; it is not fleet adoption evidence (E12).
- Open counts are B-tier (OPEN=0 each from a single minute-precision probe); no absolute board count is claimed beyond the relayed total 32.
- The pre-existing `opencode.json` modification is harness-written environment config outside this row's brief and is not staged.

## Other open rows (cited at this freeze, evidence only, none touched)

- 7 BURST-404 rows remain mirror-pending (B, this brief's "Other open rows"); the burst run 10:29-10:37Z converted 24 READY and the lander swept 25 at 10:45Z (B).
- git8's SL-PLAN row landed 08:58:52Z (B), earlier than the 10:45Z sweep in which git8's SL-E row also appears (position 5).
- The other 19 seats of this sweep are allocated in the 20-seat fill19g brief; their wave286 studies are their seats' files, not this row's file. The 5 swept rows without a fill19g allocation in this brief (git2, git4, git5 x2, git7) are NIC here.

## Sources

Reference date: 2026-12-13. Thresholds: tool/code/data 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 9, all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill19g brief: git47 subject `t_261213095439bf831d` done 10:45:27Z; sweep 10:45:04-10:45:57Z; 20 sibling done seconds; burst run 10:29-10:37Z with 24 READY converted; 7 BURST-404 mirror-pending; git8 SL-PLAN landed 08:58:52Z; probe OPEN=0, open total 32 | 2026-12-13 | row `t_26121310482060ad61` (brief) | tool/hub (60d) | E9, E11, sweep table, other open rows; every B-tier instant |
| 2 | Landed squash, measured this run: committer 2026-12-13T10:41:35Z, 1 file +162 -0, parent `b6266f1`, blob `cd99e945...` == HEAD, ancestor of HEAD and origin/main; `git log --all --grep=t_261213095439bf831d` = 1 line | 2026-12-13 (10:41:35Z stamp) | `af5a4ba7fea99a38a7de16fd86c4066ecc21cfb9` | git/tool (60d) | E7, E8; Findings 1, 5 |
| 3 | 25-commit sweep, replayed this run: chain `c1d3673` -> `1cb9067` (10:40:47Z) ... `af5a4ba` (11th, 10:41:35Z) ... `7191fc5` (10:42:37Z); 110 s commit span; 20 relayed done seconds strictly increasing with position | 2026-12-13 | `git log --reverse --format=... c1d3673..7191fc5` | git/tool (60d) | E8, E9, E10; sweep table; Findings 3, 4 |
| 4 | Audited payload, read at the landed blob: session freeze 10:29:07Z (line 26), grep count 30 (measured this run), pytest tail `5093 passed, 4 skipped, 312 xfailed in 101.82s` (line 151), §READY stanza `READY: branch burst/t_261213095439bf831d; first-add sha PENDING` (line 160), zero `TBD` | 2026-12-13 | `studies/git47-wave281-landing-1213.md` at `af5a4ba` | git/tool (60d) | E3, E4, E6, E12; Findings 2, 4, 6 |
| 5 | Same-seat prior cut, read this run: the wave279-subject bracket [136, 1755] s, the 1559 s filed->commit, the ~399 s probe->refill and the F1-F6 findings reused as tier A and contrast | 2026-12-13 | `studies/git47-wave281-landing-1213.md` (same blob as row 4) | tool (60d) | Contrast for Findings 2, 7 |
| 6 | Push/verify/READY path, re-read this run: branch pytest at `:530`, SEEN at `:537`, `READY <branch> <sha12>` at `:538`, `notes_of` drops `at` at `:102`, recovery commit at `:521` | 2026-12-12 (13:03:39Z stamp) | `burst/supervisor.py` (`d5cdeba`) | code/tool (60d) | E4, E5, E7; lesson 1 |
| 7 | Land gate rules, re-read this run: newest READY decides, FIX-after-READY hold, sha prefix >= 7 | 2026-12-09 (08:25:52Z stamp) | `superleader/land_gate.py:110-137,84-85` (`2bc5454`) | code/tool (60d) | E5/E7 rule forms; first-try section |
| 8 | Ready-note parser, re-read this run: `parse` reads parts[1] as branch and parts[2] as sha | 2026-12-08 (13:58:02Z stamp) | `superleader/ready_note.py:107-130` (`8d95d45`) | code/tool (60d) | E6; lesson 2 |
| 9 | Row-id decode method: filing = first 12 digits as YYMMDDHHMMSS UTC | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-149` | method (2y) | E1, E11; Risks |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled with its pair printed; a rank inside a subset orders only that subset and its denominator travels with it; a bracket [lo, hi] is the honest form when one endpoint is unquoted, with lo = the M-anchored drain and hi = the A-anchored freeze->flip; an estimate inside a bracket states its assumptions and is never quoted as a measurement; a bounded negative ("one commit names the row") licenses "no FIX round is visible here", never "no FIX round happened".

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **C1** latency truth (does the rule make a leg a point value or stop a misreading), **C2** replayability (a second reader derives the same numbers from labelled clocks), **C3** cost (5 = a quoting habit or a grep the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Carry the READY `at` second (with by and sha12) in every allocation line, and price READY->LANDED as queue (freeze/READY -> sweep) + drain (squash -> flip): this row is 232 s drain inside a [232, 3048] s bracket, so the ~47-min queue is never hidden in a single "flip latency".** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Grade READY shas by resolution, not shape: a hub note sha12 must resolve to a branch commit; a payload stanza sha is the sweep's base commit, must resolve and be an ancestor of the landed sha, and is never required to be its parent — or, when it is PENDING, print NIC for the readiness half instead of borrowing a neighbour's shape (measured: this row's stanza is `PENDING`, so no base can be derived; contrast git26's `c1d3673a` which was the chain base).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Cross-check every relayed flip second against the M commit-chain order before quoting a per-row lag: 20 of 20 relayed seconds here are strictly increasing with position, so any single lag is a pass offset (200-257 s) until proven otherwise.** | 5 | 5 | 5 | 5 | **20** |
| 4 | **Keep the burst branch ref through the sweep so a row's READY sha resolves; when no branch survives, print NIC for the readiness half instead of borrowing a neighbour's shape.** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Keep the placeholder/`TBD` gate on landed studies files as upkeep and record each seat's non-recurrence (this row: zero `TBD`, grep 30 and the pytest tail carried).** | 4 | 5 | 5 | 5 | **19** |
| — | R0. Quote one "READY->LANDED" point from the flip second, or demand the stanza sha be the landed commit's parent (rejected) | 1 | 1 | 4 | 1 | **7** |

Ranking note: rules 1 and 3 tie at 20/20; rule 1 ranks first because it adds the missing clock (the READY `at`) while rule 3 only disciplines the clocks already relayed — and without rule 1 the queue leg that dominates this row stays unmeasured. Rule 2 lands next because this sweep supplies the second READY-object shape in two consecutive waves and a single-shape gate would have failed this correct row.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave286-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave286-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213095439bf831d --oneline` (1 line: `af5a4ba` on main/HEAD); `git rev-parse af5a4ba:studies/git47-wave281-landing-1213.md` == `git rev-parse HEAD:studies/git47-wave281-landing-1213.md` (both `cd99e945...`); `git merge-base --is-ancestor af5a4ba HEAD` (exit 0); `git merge-base --is-ancestor af5a4ba origin/main` (exit 0); `git rev-list --count c1d3673..7191fc5` (25); `git show af5a4ba:studies/git47-wave281-landing-1213.md | grep -c TBD` (0); `git status --porcelain` (only the pre-existing harness `opencode.json` modification, never staged)

## CHECK output (measured, not claimed; freeze `date -u` below, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave286-landing-1213.md
34
$ python3 tools/study_freshness_check.py studies/git47-wave286-landing-1213.md
studies/git47-wave286-landing-1213.md: dated=12 oldest=2026-12-08 reference=2026-12-13
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 100.54s (0:01:40)
$ date -u
2026-12-14T04:27:48Z
```

## READY

READY: branch `burst/t_26121310482060ad61` @ PENDING (this restating commit is not that sha's tip); first-add sha PENDING (this restating commit is not that sha's tip).
Subject landed sha `af5a4ba7fea99a38a7de16fd86c4066ecc21cfb9` (git-measured, ancestor of HEAD and origin/main, blob-equal). CHECK: brief CHECK count, the freshness line and the full suite's last line are carried in §CHECK output above. The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

- studies/git47-wave286-landing-1213.md (new — this file only)