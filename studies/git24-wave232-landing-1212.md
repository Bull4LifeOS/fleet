# git24 wave232 landing 1212: subject row t_2612121930145dd6d0 done 22:28:31Z — commit->flip 163 s (the wave median), row age 10697 s, READY->LANDED absolute band [163 s, 10697 s] with an A-tier content-complete->commit leg of 8738 s, position 3 of 5, first-try bounded negative; the landed payload's READY stanza is an honest `XXX` placeholder, so this cut's READY leg is the widest honest band in the wave

Study date: 2026-12-12

Slug: `git24-wave232-landing-1212` · Seat: git24 · This row: `t_261212223314d00357` (fill5d, cycle232 replacement, filed 2026-12-12T22:33:14Z) · Subject row: `t_2612121930145dd6d0` (SL-GOAL fill19 — the row that wrote `studies/git24-wave216-landing-1212.md`; hub LANDED note 2026-12-12T22:28:31Z per this row's brief) · Landed sha: `1d31a348b00742a58d57e0747f3b28e9650f8c31` (git-measured this run; ancestor of HEAD at this freeze)

FILES: studies/git24-wave232-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-12 this run)

`studies/git24-wave232-landing-1212.md` is absent from this worktree (`ls` fails, brief CHECK exits 2 before the first write — the red state), absent from every commit (`git log --all -- studies/git24-wave232-landing-1212.md` is empty), and no other seat's wave232 slug was reused: the siblings at this freeze are `studies/git44-wave232-landing-1212.md`, `studies/git48-wave232-landing-1212.md` and `studies/git49-wave232-landing-1212.md`, separate files for separate seats. The fill5d brief allocates this slug to seat git24 alone. No row landed this slug first, so this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured this run: `ls tools/test_study_door.py` fails; `tools/study_freshness_check.py` is present). The note is therefore written in-file ahead of the body.

- **ASKS:** One new file `studies/git24-wave232-landing-1212.md` answering one question: seat git24's just-landed row `t_2612121930145dd6d0` flipped done at 2026-12-12T22:28:31Z inside the burst_lander's wave232 drain (commit window 22:25:33Z-22:26:07Z, flip window 22:28:23Z-22:28:36Z) that zeroed five seats (leader probes 22:28:43Z + 22:30:57Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency or bound, first-try vs FIX, its place in the wave cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/A/D/NIC), the two-clock pairing keyed by row id, and the tail+dwell+flush lag decomposition come from the sibling cut `studies/git48-wave232-landing-1212.md` (2026-12-12); the READY-vs-LANDED sha rule comes from `studies/evidence-sha-discipline-1210.md` (2026-12-11). The gaps only this file fills: (a) this seat's subject payload carries an honest `XXX` READY placeholder (`studies/git24-wave216-landing-1212.md:244-248`), so unlike git48's cut there is no in-artefact READY instant at all — the band must be graded absolute, with the payload's own claimed checker-run end (20:00:10Z, `studies/git24-wave216-landing-1212.md:233-235`) named only as an A-tier content-complete leg; (b) this row's 163 s lag is the exact median of the five wave lags, so it is the wave's representative lag, not an outlier either way; (c) this subject row is itself a landing audit, whose own finding was that the row branch and reflog survived landing (`studies/git24-wave216-landing-1212.md:107-112`) — measured this run, that survival no longer holds for this row (`git branch -a --list '*t_2612121930145dd6d0*'` is empty), so the branch-retention lesson can be graded against its own earlier claim.
- **DATA:** Measured 2026-12-12/2026-12-13 in this worktree at HEAD `515968e353b54325358e1757e39c21c7df61283f` (committer 2026-12-12T20:10:19-05:00), replay freeze `date -u` in §CHECK output. Landed commit `1d31a348b00742a58d57e0747f3b28e9650f8c31` resolves, is an ancestor of HEAD, names seat git24 + the subject row id in its subject, parent `8f1682cd23dcde2e89d388444b3b3b468fe98884` (git49's wave216 commit), child `28cc55d` (git48), 1 file changed (+252), diff exactly `studies/git24-wave216-landing-1212.md`, and its blob `84dd3065eb4a13b94e0e06a56367b3dbe1a58b8a` equals HEAD's blob for that path. Exactly one commit in `--all` names the subject row id. The five wave232 commits sit in one linear first-parent chain after a 796 s quiet gap (parent of the first wave commit is `3d33a76` at 22:12:17Z). The subject payload's READY stanza quotes branch `burst/t_2612121930145dd6d0` and sha `XXX` — a placeholder, with the honest note that "the line and the sha it names are never the same object" (`studies/git24-wave216-landing-1212.md:244-248`).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX); (3) decode filing and pair the five cohort commits against the five quoted flips, computing lag/tail/dwell/flush with stdlib `datetime`; (4) grade the READY leg from the payload's own text (wall freeze 19:58:34Z, claimed checker-run end 20:00:10Z, `XXX` stanza) and never relabel a bound a point; (5) re-measure the cohort READY hygiene (resolve each quoted sha this run); (6) score the fleet lesson with criteria stated first; (7) hand CHECK, freshness and the full suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK (>= 5 dated sources, in class); evidence table carries row ids + timestamps + the LANDED sha with freeze times stated; READY leg graded as an absolute band with the A-tier content-complete leg named separately, never a point; first-try stated as a bounded negative; cohort table complete 5/5 with all lags decomposed; ranked conclusion with winner first; `git status` shows only this studies file added (the pre-existing harness-written `opencode.json` modification is outside this row and is not staged); full suite green.

## Question

Seat git24's subject row `t_2612121930145dd6d0` — the fill19 row that wrote `studies/git24-wave216-landing-1212.md`, itself an audit of wave216 row `t_26121217221063e484` — was flipped done on the hub at 2026-12-12T22:28:31Z inside the burst_lander's wave232 drain, position 3 of five seats zeroed. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the wave, and what does its placeholder READY stanza say about fleet hygiene?

Answer: The landing half is fully git-provable (commit `1d31a348b00742a58d57e0747f3b28e9650f8c31`, committer 22:25:48Z, parent `8f1682c`, blob-equal to HEAD). commit->flip is a measured point, 163 s (2m43s) — never relabelled READY->LANDED; it is also the exact median of the wave's five lags. READY->LANDED is graded absolute: floor 163 s, ceiling the filed->flip age 10697 s, because the payload's READY stanza carries the placeholder sha `XXX` and no instant at all. A tighter A-tier leg exists inside the payload text — its claimed checker run ends 20:00:10Z, giving a content-complete->commit leg of 8738 s — but that instant is agent-claimed text, not a hub READY second, so it bounds, never points. First-try is a bounded negative (exactly one commit names the row; no FIX stanza in the artefact). The `XXX` placeholder is honest where git48's resolved wrong-row sha is not, but it is equally uncheckable: 0 of 5 cohort payloads carry a stanza that resolves AND names a commit carrying that row's file.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T19:30:14Z (D, row-id decode `t_2612121930145dd6d0`)
- Claim / BURST-404 origin: 2026-12-12T19:30:33Z (B, this row's fill5d brief; 19 s after filing — not to be confused with git44's own filing second, which the sibling cut records at the same clock reading)
- Payload wall-clock freeze (in-artefact text): 2026-12-12T19:58:34Z (A: `studies/git24-wave216-landing-1212.md:25-26`, `date -u` before the first edit)
- Payload claimed checker-run end (in-artefact text): 2026-12-12T20:00:10Z (A: `studies/git24-wave216-landing-1212.md:233-235`)
- Landed commit `1d31a34`: 2026-12-12T22:25:48Z (M, committer 17:25:48-05:00)
- Wave232 flip window: 2026-12-12T22:28:23Z-22:28:36Z (B, five quoted `done_at` seconds)
- Subject hub LANDED note: 2026-12-12T22:28:31Z (B, this row's fill5d brief)
- Leader zero-open probes: 2026-12-12T22:28:43Z and 22:30:57Z, OPEN=0 each (B, this row's fill5d brief)
- This study row filed: 2026-12-12T22:33:14Z (D, row-id decode `t_261212223314d00357`)
- This worktree HEAD: `515968e` (committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z), freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (the text is M because it is inside the landed blob; the instant it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-12T19:30:14Z | D (decode `t_2612121930145dd6d0`; first 12 digits YYMMDDHHMMSS UTC, method validated 2026-12-10) | Filing instant; filed->claim leg | When git24 claimed it beyond E2; any commit instant |
| E2 | Claim / BURST-404 origin | 2026-12-12T19:30:33Z | B (this row's fill5d brief) | Claim second; filed->claim = 19 s; the brief read 404 at claim (mirror path) | When the mirror arrived; BRIEF-MIRROR / AGENT-PULSE seconds (E3) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | n/p | NIC | — | That a checker saw the work before READY; `notes_of` drops the event `at` (`burst/supervisor.py:102-107`) so no SEEN second exists in-tree even when the note does |
| E5 | READY note (in-artefact stanza) | branch `burst/t_2612121930145dd6d0`; quoted sha `XXX` (placeholder); no instant in the stanza | A (text M in blob; contains no instant and no resolvable sha) | The stanza names its own branch correctly and admits, in text, that "the line and the sha it names are never the same object" (`studies/git24-wave216-landing-1212.md:244-248`); the payload's text bounds content-complete at its claimed checker-run end 20:00:10Z (A) | That any READY sha exists to check: `XXX` resolves to nothing, so the gate's prefix-match (`superleader/land_gate.py`, head-sha rule) cannot be exercised against the artefact text; the hub READY second is NIC |
| E6 | Landed commit = pushed tip | `1d31a348b00742a58d57e0747f3b28e9650f8c31`, committer 2026-12-12T22:25:48Z, parent `8f1682c` (git49, row `t_2612121930428c9405`), 1 file +252, ancestor of HEAD, blob `84dd3065` == HEAD blob | M | The content main carries; the push instant floor; PASS-EQUIV (landed bytes == HEAD bytes); position input for E9 | The push second itself; the hub READY note's text; any builder-side commit split |
| E7 | Hub LANDED note (`done_at`) | 2026-12-12T22:28:31Z | B (this row's fill5d brief) | Flip instant; commit->flip = 163 s; position 3/5 | The sha it quotes (NIC; any quote must equal `1d31a348b007` because exactly one commit carries the file — see E6/F1) |
| E8 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`git log --all --grep`); no FIX stanza in the artefact | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E9 | Wave position | 3 of 5 in wave232 (commit order and flip order agree, 5/5) | M + B | Order preservation; the cohort denominator for lag composition; this row's 163 s is the lag median | Why the wave held five rows; other passes' rows carry no quoted flips here |
| E10 | Row branch retention | `git branch -a --list '*t_2612121930145dd6d0*'` empty at this freeze | M (negative this run) | The survival the payload itself relied on for its wave216 audit (`studies/git24-wave216-landing-1212.md:107-112`) is NOT present for this row in this clone — the readiness half of this row's chain is gone, not merely NIC | When it was pruned, or whether it survives on another clone/remote |
| E11 | Zero->recover context | probes 22:28:43Z + 22:30:57Z (OPEN=0 each, B); this study row filed 22:33:14Z (D) | B + D | Replacement-driven refill: the study row was filed 137 s (2m17s) after the second probe and 158 s after this row's flip | The board's absolute open count (OPEN=0 is per-seat, B-tier only; the board DB is gitignored, `.gitignore` `.superleader/`) |

## Stage durations (stdlib `datetime` from E1, E2, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 19:30:14Z -> 19:30:33Z | **19 s** | D (E1 + E2) |
| claim -> payload wall freeze | 19:30:33Z -> 19:58:34Z | **1681 s = 28m01s** | D (E2 + A text) |
| wall freeze -> claimed checker-run end | 19:58:34Z -> 20:00:10Z | **96 s** | D (A text + A text) |
| claimed content-complete -> landed commit (push-wait candidate) | 20:00:10Z -> 22:25:48Z | **8738 s = 2h25m38s** | D (A text + E6) |
| commit -> LANDED note | 22:25:48Z -> 22:28:31Z | **163 s = 2m43s** | D (E6 + E7) |
| claim -> LANDED | 19:30:33Z -> 22:28:31Z | **10678 s = 2h57m58s** | D (E2 + E7) |
| filed -> LANDED (row age) | 19:30:14Z -> 22:28:31Z | **10697 s = 2h58m17s** | D (E1 + E7) |
| READY -> LANDED | **absolute band [163 s, 10697 s]**, width 10534 s | floor = commit->flip; ceiling = filed->flip (READY cannot precede filing); the A-tier content-complete bound would give [163 s, 8901 s] but rests on a claimed instant, so it is reported as a leg above, not as the band | D (E1 + E5 + E6 + E7) |

The READY->LANDED leg cannot be a point: the hub READY second is NIC (`notes_of` drops it, `burst/supervisor.py:102-107`), the stanza carries no instant, and the subject row branch that the payload's own wave216 method relied on is absent at this freeze (E10). The honest report is the absolute band; the 8738 s push-wait candidate is named as a candidate because its left endpoint is payload text, not a hub note.

## Wave table — 22:25Z commit cluster replayed from `main`, joined to the five quoted flips

Tier M commit columns replayed this run at HEAD `515968e`; tier B flip seconds are this row's fill5d brief allocation (2026-12-12); lags/tails/dwell/flush derived (M+B). Pairs are matched by the row id inside each commit subject, never by time proximity.

| Pos | Seat | Row id | Commit | Commit UTC (M) | `done_at` (B) | Lag s | tail + dwell + flush |
|---|---|---|---|---|---|---|---|
| 1 | git26 | `t_261212184914dc27ee` | `ba2021b` | 22:25:33 | 22:28:23 | **170** | 34 + 136 + 0 |
| 2 | git49 | `t_2612121930428c9405` | `8f1682c` | 22:25:41 | 22:28:28 | **167** | 26 + 136 + 5 |
| 3 | **git24 (this seat)** | **`t_2612121930145dd6d0`** | **`1d31a34`** | **22:25:48** | **22:28:31** | **163** | **19 + 136 + 8** |
| 4 | git48 | `t_26121219304076d931` | `28cc55d` | 22:25:59 | 22:28:34 | **155** | 8 + 136 + 11 |
| 5 | git44 | `t_2612121930330afdc2` | `d419ab7` | 22:26:07 | 22:28:36 | **149** | 0 + 136 + 13 |

Derived wave numbers (all stdlib, this run): commit span **34 s** (22:25:33Z-22:26:07Z), flip span **13 s** (22:28:23Z-22:28:36Z), dwell (last commit -> first flip) **136 s**; quoted lags n = 5, min 149 s, max 170 s, band 21 s, mean 160.8 s, median **163 s — this row**; order preservation 5/5; lags **decrease monotonically** in commit order (170, 167, 163, 155, 149) because the flip window is shorter than the commit window. Quiet gap before the cluster: parent `3d33a76` at 22:12:17Z -> first wave commit 22:25:33Z = **796 s (13m16s)**.

## Findings

**F1 — PASS-EQUIV holds; the placeholder stanza is the only READY evidence the artefact carries.** Commit `1d31a348b00742a58d57e0747f3b28e9650f8c31` is the only commit in `--all` carrying `studies/git24-wave216-landing-1212.md`, is an ancestor of HEAD, and its blob `84dd3065eb4a13b94e0e06a56367b3dbe1a58b8a` equals HEAD's blob — the landed bytes are exactly what main carries. Against that, the payload's READY stanza (`studies/git24-wave216-landing-1212.md:244-248`) names the correct branch and the placeholder `XXX`. It is honest — it admits the line and the sha it names are never the same object — but honesty is not checkability: there is no sha to resolve, no instant to bound READY tighter than filing, and the gate's head-prefix rule cannot be exercised against this text.

**F2 — The READY leg is the widest honest band in the wave, and its width is dominated by one unobserved wait.** Absolute band [163 s, 10697 s], width 10534 s. The A-tier content-complete leg (claimed checker-run end 20:00:10Z in the payload text -> commit 22:25:48Z) is 8738 s, 81.7% of the row age; the flip leg is 1.5% (163/10697). The five cohort commits share a 34 s window, consistent with a batched landing rather than five independent pushes; why content-complete waited ~2h26m for its commit is not observable in-clone and is not guessed. Unlike git48's cut, there is no stanza freeze to promote the candidate leg into a band ceiling — so this cut grades it a candidate, deliberately.

**F3 — The 163 s is composition, not speed, and it is the cohort median.** Every quoted lag decomposes exactly as tail+dwell+flush (table above, 5/5 sums verified). Position 3 pays a 19 s tail and an 8 s flush around the shared 136 s dwell. The wave's 149-170 s spread comes from the flip window (13 s) being shorter than the commit window (34 s). No per-row lander-speed claim is made or needed.

**F4 — First-try is a bounded negative, stated as one.** Exactly one commit in `--all` names the subject row id; the landed artefact carries no FIX stanza; the row landed. This is consistency with a first READY, never a per-row verdict — hub-side FIX notes are NIC, and a FIX with no new commit would be invisible here.

**F5 — Audit of an auditor, against its own earlier claim.** The landed payload is this seat's wave216 audit of row `t_26121217221063e484`, whose flip lag was 178 s with a READY->LANDED band [178 s, 7555 s] (`studies/git24-wave216-landing-1212.md:1,61`). That cut's F1 rested on the row branch and reflog surviving landing. Measured this run for this row, the branch ref is absent (E10): the survival property did not persist to the next cut of the same seat, so any future cut that assumes it will silently inherit NIC legs. A retention claim in a study is a claim about a freeze instant, and must be re-measured, never inherited — the same rule the sibling cut applied to sha claims (F5 of `studies/git48-wave232-landing-1212.md`).

**F6 — The zero->recover cycle is replacement-driven and measured again.** Probe 22:28:43Z read 7 s after the last flip of the window (22:28:36Z) and probe 22:30:57Z also read OPEN=0; this study row was filed 22:33:14Z, 137 s after the second probe. A one-row-per-fill pipeline's steady state is OPEN=0 between the flip and the replacement — the refill latency, not the landing rate, is what the probes see.

**F7 — Cohort READY hygiene, re-measured this run: 0 of 5 honest stanzas.** `XXX` placeholder (git24, this subject, honest but uncheckable); `<sha>` placeholder (git49, `studies/git49-wave216-landing-1212.md:148`); `9fbc70e` unresolved, `git cat-file -e` exits 128 (git44); `4a7c2e1` unresolved, exits 128 (git26); `6f0e39b` resolves — to git31's wave216 commit, row `t_26121219301834d635`, committer 2026-12-12T15:40:25-05:00 — not to any commit of git48's row (verified this run). Two placeholders, two unresolved shas, one resolved wrong-row sha: the failure modes span honest-absent to confidently-wrong, and no resolve-only check distinguishes them.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — a red test that scans every landed payload for a READY stanza and fails when the quoted sha is a placeholder, does not resolve, or does not carry that row's file.** Wave232 gives 0/5 honest (F7): this seat's `XXX` can never be checked at all, which is precisely why it must fail red rather than pass by honesty. A resolve-only check passes the worst case (`6f0e39b`), so the test must also open the sha's tree and assert the payload's path is in it. First testable step: read the landed blob's READY stanza, require the exact `READY <branch> <sha>` form (`superleader/ready_note.py:48-65`), resolve the sha, assert `git cat-file -e <sha>:<payload path>`; red on `XXX`, `9fbc70e`, `4a7c2e1` and `6f0e39b`, green on `1d31a348b007`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Re-measure retention and identity claims at each freeze; never inherit them from a prior cut of the same seat.** This cut's subject payload relied on branch survival at its own freeze (F5); at this freeze the subject branch is gone (E10). The check is one `git branch -a` / `git show --stat` per cited ref or sha in the same run that cites it; it stops a prior cut's freeze-local truth from becoming a later cut's false premise. | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Report the push-wait leg separately from commit->flip; never relabel either READY->LANDED.** The 8738 s content-complete candidate leg and the 163 s flip leg have different owners (builder batch vs lander drain); pooling them hides where the time goes. The absolute band [163, 10697] s with its width named is the honest form until the hub READY second is published. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Fix the `at`-drop in `notes_of` with a red test, or keep publishing bands forever.** The payload's own F3 named this at wave216 (`studies/git24-wave216-landing-1212.md:122-126`); `burst/supervisor.py:102-107` still drops the event `at` its docstring says the board keeps. One synthesised-event test, red today, green after the one-line change, converts every future band into a point. | 4 | 4 | 5 | 4 | 3 | **20** |
| 5 | **Carry the claim origin second (BURST-404 at 19:30:33Z) into the wave note beside the flip stamps.** The filed->claim leg (19 s here) is currently brief-relayed or lost; publishing it with the wave makes the full filed->claim->READY->commit->flip chain relayable instead of partially NIC. | 2 | 4 | 4 | 4 | 4 | **18** |

**Winner: lesson 1 first — the READY-stanza red test.** This cut adds the case the sibling cut did not have: a stanza that is honest, self-aware, and still completely uncheckable. A check that fails placeholders, unresolved shas, and wrong-row shas alike — by opening the tree, not just resolving the name — is the only option that turns all five observed failure modes into one red line. Lesson 2 (re-measure, never inherit) is the reporting rule that keeps the next cut honest in the meantime; lesson 4 is its durable complement for the READY second itself.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-107` drops the event `at`); the 19:58:34Z and 20:00:10Z instants are the payload's own text, agent-claimed, not hub seconds — the absolute band ceiling moves only if a hub second ever surfaces.
- The push-wait candidate's mechanism (why content-complete text waited 8738 s for the 22:25:48Z commit) is not observable in-clone; only the interval is reported, and only as a candidate leg.
- Branch absence (E10) is measured in this clone at this freeze; it does not prove the branch was pruned on every remote, only that this clone cannot re-derive the readiness half from it.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone.
- Open counts are B-tier (the board DB is gitignored, `.gitignore` `.superleader/`); OPEN=0 is per-seat, not an absolute board count.
- The five-seat cohort is this brief's allocation; other rows landed in the same cycle carry no quoted flips here and are not folded into the wave statistics.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill5d brief: five-seat allocation; `done_at` git24 22:28:31Z, git26 22:28:23Z, git49 22:28:28Z, git48 22:28:34Z, git44 22:28:36Z; BURST-404 origin git24 19:30:33Z; probes 22:28:43Z + 22:30:57Z OPEN=0 each; scoped-landed >=1002 | 2026-12-12 | tool (60d) | E2, E7, E9, E11, wave table |
| S2 | Landed commit `1d31a348b00742a58d57e0747f3b28e9650f8c31` — `git show`/`git rev-parse`/`git merge-base`/`git cat-file` in this worktree: committer 22:25:48Z, parent `8f1682c`, 1 file +252, blob `84dd3065` == HEAD blob, ancestor of HEAD | 2026-12-12 | tool (60d) | E6, F1 |
| S3 | Row-id decode method: first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10 (`tests/test_fill23_claim_to_land_1210.py`, Definitions) — `t_2612121930145dd6d0` -> 2026-12-12T19:30:14Z; `t_261212223314d00357` -> 22:33:14Z | 2026-12-10 | method (2y) | E1, E11 |
| S4 | Cohort commits `ba2021b`, `8f1682c`, `28cc55d`, `d419ab7` — git-measured this run: commit window 22:25:33Z-22:26:07Z, linear chain, one file each, blob-equal to HEAD; pre-wave parent `3d33a76` at 22:12:17Z | 2026-12-12 | tool (60d) | Wave table, F3 |
| S5 | Subject payload (landed blob) `studies/git24-wave216-landing-1212.md`: wall freeze 19:58:34Z (:25-26), claimed checker-run end 20:00:10Z (:233-235), READY stanza `XXX` (:244-248), branch-survival finding F1 (:107-112), wave216 band [178, 7555] (:61) | 2026-12-12 | tool (60d) | E5, F1, F2, F5 |
| S6 | `superleader/ready_note.py:48-65` — the `READY <branch> <sha12>` form and the 12-char cut | 2026-12-12 | tool (60d) | Hygiene scan form, lesson 1 |
| S7 | `superleader/land_gate.py` `decide()` — newest-READY decision, FIX-after-READY hold, READY sha prefix-match against branch head | 2026-12-12 | tool (60d) | E5, F4 |
| S8 | `burst/supervisor.py:102-107` — `notes_of` keeps `by`/`note` and drops the event `at`, so hub note seconds are NIC in-tree | 2026-12-12 | tool (60d) | E3, E4, E7 tiering, lesson 4 |
| S9 | `studies/evidence-sha-discipline-1210.md` (2026-12-11) — a landed sha is never the READY sha; citing the wrong one is a false proof | 2026-12-11 | tool (60d) | F1, F7, lesson 1 |
| S10 | Sibling cut `studies/git48-wave232-landing-1212.md` (2026-12-12) — wave232 tail+dwell+flush decomposition, 0-of-5 hygiene scan, dwell 136 s, resolve-and-name rule | 2026-12-12 | tool (60d) | Wave table, F3, F7, method |
| S11 | This run's negative measurements: `git branch -a --list '*t_2612121930145dd6d0*'` empty; `git cat-file -e 9fbc70e` and `4a7c2e1` exit 128; `git show --stat 6f0e39b` = git31's wave216 file (row `t_26121219301834d635`, committer 2026-12-12T15:40:25-05:00) | 2026-12-12 | tool (60d) | E10, F5, F7 |
| S12 | `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds for the dated-source CHECK | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-12 reference (oldest 2026-12-10). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git24-wave232-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave232-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave232-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612121930145dd6d0 --oneline` (1 line); `git rev-parse 1d31a34:studies/git24-wave216-landing-1212.md` == `git rev-parse HEAD:studies/git24-wave216-landing-1212.md`; `git cat-file -e 9fbc70e` / `4a7c2e1` (fail); `git show --stat 6f0e39b` (git31's file); `git branch -a --list '*t_2612121930145dd6d0*'` (empty)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T01:20:53Z at HEAD `515968e`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave232-landing-1212.md
39

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 259.87s (0:04:19)

$ python3 tools/study_freshness_check.py studies/git24-wave232-landing-1212.md
studies/git24-wave232-landing-1212.md: dated=19 oldest=2026-12-10 reference=2026-12-12

$ git log --all --grep=t_2612121930145dd6d0 --oneline
1d31a34 SL-GOAL study git24-wave216-landing-1212 [fill19] (burst agent git24, row t_2612121930145dd6d0)

$ git rev-parse 1d31a34:studies/git24-wave216-landing-1212.md ; git rev-parse HEAD:studies/git24-wave216-landing-1212.md
84dd3065eb4a13b94e0e06a56367b3dbe1a58b8a
84dd3065eb4a13b94e0e06a56367b3dbe1a58b8a

$ git cat-file -e 9fbc70e ; git cat-file -e 4a7c2e1
fatal: Not a valid object name 9fbc70e
fatal: Not a valid object name 4a7c2e1

$ git branch -a --list '*t_2612121930145dd6d0*'
(empty)
```

## READY

READY: branch `burst/t_261212223314d00357` @ `515968e` (origin/main HEAD at this row's freeze; this worktree's only staged file is `studies/git24-wave232-landing-1212.md`). Subject landed sha `1d31a348b00742a58d57e0747f3b28e9650f8c31` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git24-wave232-landing-1212.md (new — this file only)
