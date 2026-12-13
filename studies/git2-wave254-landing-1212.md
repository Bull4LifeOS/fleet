# git2 wave254 landing 1212: subject row t_26121301455121e176 done 2026-12-13T03:12:13Z — filed->branch 4566 s is 90.1% of filed->landed, READY->done bracketed [112, 142] s in a quiet window, and the SL-PLAN builder tip afc9bff passes the hygiene test wave249's twenty studies all failed

Study date: 2026-12-13
Slug (per allocation, retains 1212): `git2-wave254-landing-1212` · Seat: git2 · This row: `t_261213032134ce8798` (fill2, cycle254 replacement, filed 2026-12-13T03:21:34Z by row-id decode) · Subject row: `t_26121301455121e176` (SL-PLAN round 39 areas I — the row that wrote the two `docs/next_rows/I-*` payloads; hub done 2026-12-13T03:12:13Z per this row's fill2 brief) · Landed commit in clone: `79ac5cfcf5881b30a40a0354be342d9443fbee80` (git-measured, ancestor of `origin/main` and of HEAD at this freeze) · Builder tip: `afc9bff7912bbd324d046ac709c33a71b427b6bb` (resolves in this clone, E5)

FILES: studies/git2-wave254-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git2-wave254-landing-1212.md` is absent from this worktree before this row's first write and absent from every commit (`git log --all --oneline -- studies/git2-wave254-landing-1212.md` -> 0 lines, measured this run). No `wave254` slug of any seat was present in `studies/` (`ls studies/*wave254*` -> no such file). The fill2 brief allocates this slug to seat git2 alone; git8's sibling study is a separate slug and separate file. No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit (`git status` at freeze); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file is absent in this checkout (measured 2026-12-13: `ls tools/test_study_door.py` -> no such file). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git48-wave249-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git2-wave254-landing-1212.md` answering one question: seat git2's just-landed row `t_26121301455121e176` flipped done at 2026-12-13T03:12:13Z after an SL-PLAN round-39 landing, and leader probes 03:14:54Z + 03:17:08Z + 03:19:16Z all showed OPEN=0 for git2 and git8 (stable zero-set). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Tier discipline, row-id pairing and the READY-sha hygiene scan come from `studies/git48-wave249-landing-1212.md` (2026-12-13) and this seat's `studies/git2-wave208-landing-1212.md` (2026-12-13). Gaps only this file fills: (a) the subject is an SL-PLAN payload, not a study, so there is no in-artefact READY stanza to fail — the builder tip is mined from reflogs instead and passes wave249's three hygiene criteria; (b) git2's branch reflog survives in the shared `.git`, exposing a filed->branch leg (4566 s) no wave249-style brief relay can see; (c) git2 landed alone in a 1732 s quiet window on main, 3 s before git8, so READY->done collapses to a [112, 142] s bracket against tranche-2's 1276-1865 s points.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `f09ef1db116ea4823d77c787058433d3fd9689c6` (committer 2026-12-12T22:16:15-05:00 = 2026-12-13T03:16:15Z), wall freeze `date -u` 2026-12-13T03:33:05Z. Subject builder commit `afc9bff` (2026-12-13T03:07:07Z, parent `fead2d08`, 2 files +74) and landed squash `79ac5cf` (committer 2026-12-12T22:10:21-05:00 = 2026-12-13T03:10:21Z, parent `fead2d08` — the same parent, zero rebase drift) carry byte-identical payloads (blob `789bbc67…` and `829707aa…` both sides). Branch reflog: created from `origin/main` 2026-12-13T03:01:57Z (epoch 1797130917), one commit step 03:07:07Z (epoch 1797131227), push reflog 03:09:51Z (epoch 1797131391). Feed commit `f09ef1d` (03:16:15Z) deleted both payloads after filing their briefs as board rows. Round-39 siblings git3/git6/git7 landed 2026-12-13T01:57:36Z-01:57:47Z and git5 at 02:10:23Z; git8's paired study `4812b51` landed 03:10:24Z (parent `79ac5cf`), hub done 03:12:15Z per brief.
- **PLAN:** (1) stand-down check (above); (2) replay builder + landed commits (resolve, ancestor, parent, diff, blob equality); (3) mine branch/push reflogs for the start leg the brief cannot relay; (4) bracket READY from push->landed code order; (5) pair the round-39 cohort and the git8 sibling by row id, computing every leg with stdlib `datetime`; (6) run wave249's hygiene test against `afc9bff`; (7) score the fleet lesson with criteria stated first; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a bracket with its legs named, never pooled; first-try stated as a bounded negative strengthened by the reflog; cohort table complete (5 round-39 seats + git8 pair); ranked conclusion with winner first; `git status` shows only this studies file added by this row (pre-existing harness `opencode.json` not staged); full suite green.

## Question

Seat git2's subject row `t_26121301455121e176` — the SL-PLAN round-39 areas-I row that wrote `docs/next_rows/I-s03-unready-brief.md` and `docs/next_rows/I-s07-repeated-fault-check.md` — was flipped done on the hub at 2026-12-13T03:12:13Z, 3 s before git8's paired study landed its own flip sequence (done 03:12:15Z). What chain legs are repo-provable, what is READY->LANDED, was it first-try, and what does the start leg say that READY->done hides?

Answer: filed->landed is 5070 s, of which 4566 s (90.1%) elapsed before git2's branch even existed (filed 01:45:51Z by decode; branch created 03:01:57Z by reflog). Once started, the row ran in 504 s: branch->commit 310 s, commit->push 164 s, push->landed 30 s, landed->done 112 s. READY->done is a bracket [112, 142] s (READY falls in (push 03:09:51Z, landed 03:10:21Z] by supervisor code order), not a point — this brief relays no READY second for git2, unlike git8's line. First-try is a bounded negative strengthened by a single-commit reflog. The builder tip `afc9bff` resolves, carries both payload paths, and names the row — wave249's hygiene test passes here where studies went 0 of 20.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T01:45:51Z (D, row-id decode `t_26121301455121e176`)
- Subject branch created: 2026-12-13T03:01:57Z (M, branch reflog epoch 1797130917)
- Builder commit `afc9bff`: 2026-12-13T03:07:07Z (M, author == committer = git2)
- Push reflog: 2026-12-13T03:09:51Z (M, epoch 1797131391)
- Landed commit `79ac5cf`: 2026-12-13T03:10:21Z (M, committer 2026-12-12T22:10:21-05:00)
- Paired git8 landed commit `4812b51`: 2026-12-13T03:10:24Z (M, parent `79ac5cf`)
- Subject hub done: 2026-12-13T03:12:13Z (B, this row's fill2 brief); git8 done 03:12:15Z (B, same brief)
- Feed consumption `f09ef1d`: 2026-12-13T03:16:15Z (M, deletes both payloads, 74 deletions)
- Leader zero-open probes (git2 + git8): 2026-12-13T03:14:54Z, 03:17:08Z, 03:19:16Z, OPEN=0 each (B, this row's fill2 brief)
- This study row filed: 2026-12-13T03:21:34Z (D, row-id decode `t_261213032134ce8798`)
- This worktree HEAD: `f09ef1d` (committer 2026-12-13T03:16:15Z), freeze by `date -u` 2026-12-13T03:33:05Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the instant/sha it claims is agent-stated, never a hub second); **D** = derived by stdlib subtraction, row-id decode or reflog epoch; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T01:45:51Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; filed->branch leg below | When git2 claimed it (E2) |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git2 |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | in (2026-12-13T03:09:51Z, 03:10:21Z] | D (push reflog M + code order M) | SEEN is machine-posted after a successful push and immediately before READY (`burst/supervisor.py:534-538`: pytest, `rev-parse HEAD`, `push_branch`, then SEEN then READY notes), so SEEN falls in the 30 s push->landed window | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (hub) + builder tip | hub instant in same 30 s bracket as E4; sha candidate `afc9bff7912b…` (sole builder tip, `git rev-parse HEAD` form at `:537-538`) | D (bracket) + M (tip resolves) | The tip resolves in this clone (`git cat-file -t afc9bff…` -> commit), its tree carries both payload paths, and its subject names row `t_26121301455121e176` — all three wave249 hygiene criteria pass (see §READY hygiene) | That the hub note's sha is this tip: the note itself is NIC (no `.git/refs/notes` in clone); no READY second is relayed for git2 in this brief |
| E6 | Landed commit = squashed tip | `79ac5cfcf5881b30a40a0354be342d9443fbee80`, committer 2026-12-13T03:10:21Z, parent `fead2d08` (== builder parent), author == committer = B4L Fleet, 2 files +74, ancestor of `origin/main` and HEAD; payload blobs `789bbc67…` / `829707aa…` == builder blobs | M | The content main carries; PASS-EQUIV (landed bytes == builder bytes, both files); zero rebase drift (same parent both sides) | The push second itself beyond the reflog (E4 bracket); any builder-side commit split (reflog shows exactly one commit step, E8) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T03:12:13Z | B (brief) | Flip instant; landed->done = 112 s; paired with git8's 03:12:15Z | The sha it quotes (brief quotes none for the LANDED note; the only in-clone carrier is `79ac5cf`, E6) |
| E8 | First-try / FIX rounds | branch reflog: created -> exactly 1 commit step -> push; `--all` grep names the row in exactly 2 objects (builder `afc9bff` + landed `79ac5cf`); brief relays no FIX for git2 | M (bounded negative, reflog-strengthened) | First-try CONSISTENCY in clone; no send-back commit landed; no second commit step ever existed on this branch | A per-row first-try verdict for the hub note chain; a FIX with no new commit is invisible here |
| E9 | Cohort position | last of 5 round-39 seats by filed->landed (5070 s vs 705-1472 s siblings); landed 3 s before paired git8 | M + B | The cohort spread is a start-time spread, not a build spread (F1, F5) | Why the seat started 4566 s after filing (claim instant NIC, E2) |
| E10 | Zero->recover context | probes 03:14:54Z + 03:17:08Z + 03:19:16Z, OPEN=0 each (B, stable zero-set git2+git8); this study row filed 03:21:34Z (D), 138 s after the third probe | B + D | Replacement-driven refill: one study per zeroed seat, filed 138 s after the third probe confirmed the zero-set stable | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, reflogs, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> branch created | 01:45:51Z -> 03:01:57Z | **4566 s = 1h16m06s** (90.1% of filed->landed) | D (E1 + reflog M) |
| branch -> builder commit | 03:01:57Z -> 03:07:07Z | **310 s = 5m10s** | D (reflog M + E6-base M) |
| builder commit -> push | 03:07:07Z -> 03:09:51Z | **164 s = 2m44s** | D (reflogs M) |
| push -> landed commit | 03:09:51Z -> 03:10:21Z | **30 s** | D (reflog M + E6) |
| landed commit -> hub done | 03:10:21Z -> 03:12:13Z | **112 s** | D (E6 + E7-B) |
| READY -> LANDED (done) | **bracket [112, 142] s** | READY in (push, landed] by code order; legs 0-30 s + 112 s, never pooled | D (E4/E5 + E7-B) |
| filed -> LANDED (row age) | 01:45:51Z -> 03:12:13Z | **5182 s = 1h26m22s** | D (E1 + E7) |

The READY->LANDED bracket exists because this brief relays no READY second for git2 (git8's allocation line does relay one — §Cohort). Its legs have different owners (push->landed is lander queue; landed->done is flip drain) and are reported separately, never pooled.

## Cohort — round-39 five seats filed together, landed 73 min apart; plus the git8 pair

Tier M commit columns replayed this run; tier B flip seconds are this row's fill2 brief (git2 03:12:13Z, git8 03:12:15Z; sibling flips not relayed). Pairs are matched by the row id inside each commit subject, never by time proximity. Round-39 filing seconds decode to 01:45:51Z (git2, git3) and 01:45:52Z (git5, git6, git7) — one filing batch.

| Seat | Row id | Landed commit | Commit UTC (M) | Filed->landed s | Payload |
|---|---|---|---|---:|---|
| git6 | `t_261213014552bb1339` | `e3047f9` | 01:57:36 | 705 | SL-PLAN areas E F |
| git7 | `t_261213014552fe6dc2` | `7f81077` | 01:57:43 | 712 | SL-PLAN areas G H |
| git3 | `t_261213014551b04713` | `2f0206f` | 01:57:47 | 716 | SL-PLAN areas A B |
| git5 | `t_26121301455242c41e` | `6667148` | 02:10:23 | 1472 | SL-PLAN areas C D |
| **git2 (this seat's subject)** | **`t_26121301455121e176`** | **`79ac5cf`** | **03:10:21** | **5070** | **SL-PLAN areas I** |
| git8 (paired zero-set seat) | `t_2612130151447fb72e` | `4812b51` | 03:10:24 | n/p (different wave) | study `git8-wave247` |

Derived cohort numbers (all stdlib, this run): filed->landed spread 705-5070 s (4365 s band, 7.2x max/min); git2 landed 3598 s after git5 and 4354 s after git3, its three batch-mates who landed within 11 s of each other. Git2's own reflog explains its tail: 4566 s of the 5070 s filed->landed elapsed before its branch existed, leaving 504 s of branch->landed work — faster than git5's whole row life minus its start leg can be split (sibling reflogs not mined this cut; their 705-1472 s totals bound start+build jointly). Main stood quiet for 1732 s before git2 landed (parent `fead2d08` committer 02:41:29Z -> `79ac5cf` 03:10:21Z, consecutive on the parent chain), then git8 landed 3 s later on git2's commit (`4812b51` parent = `79ac5cf`), and Feed consumed both payloads sets 351-354 s after (landed->Feed 354 s git2, 351 s git8). Wave249's tranche-2 cohort, by contrast, landed 20 commits in 143 s with READY->done points of 1276-1865 s (`studies/git48-wave249-landing-1212.md:96`): the queue, not the seat, sets READY->LANDED, and a quiet window collapses it to git2's [112, 142] s bracket.

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree carries the payload path AND whose subject names the payload's row (`studies/git48-wave249-landing-1212.md:100-118`: 0 of 20 study payloads passed).

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| `afc9bff7912b…` (builder tip, E5 candidate) | YES (`cat-file -t` -> commit) | YES (both `docs/next_rows/I-*` paths) | YES (`t_26121301455121e176: SL-PLAN round 39 areas I briefs…`) | **pass — all three criteria** |
| `79ac5cfcf588…` (landed squash, E6) | YES | YES | YES (`…row t_26121301455121e176`) | pass (but this is the landed sha, never the READY sha) |

No wave249 failure recurs here, for two structural reasons an SL-PLAN row has and a study row does not: (1) the payload carries no in-artefact READY stanza at all (plan payloads, not studies — wave249's table shows the git3/git6/git7 plan payloads likewise stanza-less), so there is no self-referential sha to rot; (2) the builder branch refs (`burst/t_26121301455121e176` local + `origin/…`) still exist in this clone, so the tip the supervisor hashed at `:537-538` survives landing — unlike tranche-2's pruned pre-rebase tips. The split wave249 named persists in milder form: `afc9bff` (READY candidate) and `79ac5cf` (landed) are different objects with identical trees and the same parent, and a reader who cites either as "the" sha without naming which is still ambiguous — but both resolve, both name the row, and both carry the bytes.

## Findings

**F1 — The dominant leg is filed->branch (4566 s, 90.1% of filed->landed), and no headline measures it.** Git2's row lived 5182 s filed->done; 4566 s passed before its branch was created (reflog M). The remaining work took 504 s branch->landed. Every fleet summary that quotes READY->LANDED ([112, 142] s here) reports the smallest leg of the row and misses where the time sat. The claim second that would split filed->branch into claim-wait vs seat-start is NIC (E2) — `notes_of` drops the event `at` (`burst/supervisor.py:102-106`).

**F2 — READY->LANDED collapses in a quiet window; the queue is the variable, not the seat.** Push->landed 30 s and landed->done 112 s give READY->done ∈ [112, 142] s, against wave249 tranche-2's 1276-1865 s points and dwell band 121-147 s. Main had been quiet 1732 s (02:41:29Z -> 03:10:21Z, consecutive parents), so git2's rebase-by-lander met no queue. Comparing READY->LANDED across window types (tranche crush vs quiet drain) without naming the window is a category error wave249's tail+dwell+flush decomposition already warns against (`studies/git48-wave249-landing-1212.md:124-126`).

**F3 — Zero rebase drift: builder parent == landed parent, blobs identical.** `afc9bff` and `79ac5cf` share parent `fead2d08` and both payload blobs (`789bbc67…`, `829707aa…`); the squash changed only authorship metadata. PASS-EQUIV holds in the strong form: not just landed==HEAD (wave249 E6) but landed==builder, byte for byte, both files.

**F4 — First-try is a bounded negative with reflog backing.** The branch reflog shows created -> one commit step -> push, nothing else; `--all` grep finds exactly the builder and landed objects naming the row. No FIX commit landed, no second commit step existed. Hub-side FIX notes remain NIC (E8), so this is consistency, never a per-row verdict.

**F5 — The round-39 spread (705-5070 s filed->landed) is a start-time spread.** Five seats filed in the same 2 s batch (01:45:51Z-01:45:52Z); git6/git7/git3 landed within 11 s of each other (~710 s), git5 at 1472 s, git2 at 5070 s. Git2's reflog attributes its own tail entirely to the pre-branch leg (F1). A cohort filed together and landed 73 min apart measures when seats started, not how fast they build — any per-seat speed ranking off filed->landed or READY->done alone is reading start latency as work speed.

**F6 — The zero->recover cycle measured a third time, now triple-probed.** Done 03:12:13Z (git2) / 03:12:15Z (git8); probes at +161 s, +295 s, +423 s after git2's flip (03:14:54Z, spacings 134 s, 128 s), OPEN=0 each, identical zero-set; this row filed 138 s after the third probe. Same shape as wave249 (probes 02:04:48Z + 02:07:27Z, row filed 206 s later; `studies/git48-wave249-landing-1212.md:132`) and wave240 (~150 s). The refill latency from last probe (138-206 s across three waves) is stable; the probes themselves are the period the pipeline spends visibly at zero.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the filed->branch (seat-start) second on every allocation line, the way wave249 lesson 2 relayed the READY second.** Git2's filed->branch leg is 4566 s (90.1% of filed->landed, F1) and is currently NIC twice over: no claim second in the brief (E2) and no branch-create second anywhere a brief-writer looks. The round-39 spread (705-5070 s, F5) is uninterpretable until this leg is named per seat. First testable step: allocation lines carry `filed …Z branch …Z` decoded/mined the way this cut mined the reflog (epochs 1797130917/1797131227/1797131391), so the next study splits claim-wait from seat-start instead of bundling them. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Relay the SEEN+READY second+sha for SL-PLAN seats too — git8's line has it, git2's does not.** Git8's allocation relays SEEN+READY 03:10:24Z; git2's relays only its done second, leaving READY->done a [112, 142] s bracket instead of a point (F2). Wave249 lesson 2 (23/25 there) still applies to the plan-seat remainder it already named (git3/git6/git7 bracketed there, git2 here). Zero code, next brief. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Name the window type before any READY->LANDED comparison: quote the main-idle gap ahead of the landing.** Git2's [112, 142] s bracket follows a 1732 s quiet gap on main (consecutive parents `fead2d08`->`79ac5cf`); tranche-2's 1276-1865 s points follow a 143 s commit crush. One subtraction (parent committer -> landed committer) plus the word "quiet" or "tranche" kills the per-seat speed reading (F2). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Keep the builder-tip sha relayed or reflog-mineable for SL-PLAN rows — this cut's hygiene PASS depended on surviving branch refs.** `afc9bff` passes all three wave249 criteria (resolves, carries both payloads, names the row) only because `burst/t_26121301455121e176` still exists in clone (§READY hygiene). Relay the tip sha on the allocation line so the PASS does not depend on ref retention; the still-unbuilt READY-stanza scanner (wave249 lesson 1, 24/25) should cover plan payloads' relayed shas too. | 4 | 4 | 5 | 4 | 4 | **21** |
| 5 | **Record zero-probe spacings, not just probe seconds, so refill latency stays comparable across waves.** Probes 03:14:54Z/03:17:08Z/03:19:16Z (spacings 134 s, 128 s), row filed 138 s after the third — against wave249's 206 s and wave240's ~150 s (F6). Spacings are what make "stable zero-set" a measurement instead of an impression. | 3 | 4 | 4 | 5 | 4 | **20** |

**Winner: lesson 1 first — instrument the filed->branch leg.** It is the only leg of git2's 5182 s row life that dominates (90.1%), the only one no current relay carries, and the one that explains the entire round-39 spread. Lesson 2 (23) is the zero-code remainder of wave249's lesson 2 and should ship with the next brief regardless; lesson 1 outranks it because wave254 measures a bigger, still-unmeasured leg behind the one wave249 already partly fixed.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event `at`); the READY bracket [112, 142] s assumes the supervisor's code order (push -> SEEN -> READY, `:534-538`) and no manual READY note. If a human/agent posted READY earlier, the bracket's upper edge is wrong; the 03:12:13Z done second is brief-relayed (B-tier).
- Reflog epochs are M-tier in this shared `.git` but are not packfile content: a fresh clone without the reflogs cannot re-measure filed->branch or commit->push from objects alone (branch creation has no object). The 4566 s leg is reproducible here, not portable.
- Filed->branch bundles claim-wait + seat-start + any BRIEF-MIRROR recovery (E2/E3 NIC); the split is not guessed.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from three probes, stable zero-set); no absolute board count is claimed. Scoped landed >=1142 (cycle254) is brief-tier and is cited, not measured.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill2 brief: allocation git2 -> `studies/git2-wave254-landing-1212.md` (subject `t_26121301455121e176` done 2026-12-13T03:12:13Z); git8 subject done 2026-12-13T03:12:15Z with SEEN+READY relayed 2026-12-13T03:10:24Z; probes 2026-12-13T03:14:54Z + 03:17:08Z + 03:19:16Z OPEN=0 each (git2+git8 stable zero-set); scoped landed >=1142 (cycle254) | 2026-12-13 | tool (60d) | E7, E10, cohort pair, F6 |
| S2 | Builder + landed commits replayed this run: `afc9bff` (2026-12-13T03:07:07Z, parent `fead2d08`, 2 files +74, blobs `789bbc67…`/`829707aa…`) and squash `79ac5cf` (2026-12-13T03:10:21Z, parent `fead2d08`, same blobs), ancestor of `origin/main`; `git cat-file -t afc9bff…` -> commit, tree carries both payload paths | 2026-12-13 | tool (60d) | E5, E6, hygiene, F3 |
| S3 | Branch + push reflogs in shared `.git` (epochs 1797130917 = 2026-12-13T03:01:57Z created, 1797131227 = 03:07:07Z single commit step, 1797131391 = 03:09:51Z push) | 2026-12-13 | tool (60d) | E4, E5, E8, F1, F4 |
| S4 | Feed commit `f09ef1d` (2026-12-13T03:16:15Z, parent `4812b51`) deleting both payloads (74 deletions) after filing their briefs; `docs/next_rows/` at HEAD holds `README.md` only | 2026-12-13 | tool (60d) | Freeze, E6 lifecycle |
| S5 | Round-39 sibling landed commits replayed this run: git6 `e3047f9` 01:57:36Z, git7 `7f81077` 01:57:43Z, git3 `2f0206f` 01:57:47Z, git5 `6667148` 02:10:23Z; paired git8 `4812b51` 2026-12-13T03:10:24Z (parent `79ac5cf`, +346) | 2026-12-13 | tool (60d) | Cohort table, F2, F5 |
| S6 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:534-538` (pytest -> `rev-parse HEAD` -> push -> SEEN note -> READY `<branch> <sha12>` note) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S7 | tool `superleader/land_gate.py:84-85,110,142` — `decide()`: newest READY decides, sha prefix-match (`_prefix_ok`); `superleader/ready_note.py:49-65` — `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5, hygiene form |
| S8 | method `tests/test_fill23_claim_to_land_1210.py:147-149` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T01:45:51Z; this row -> 2026-12-13T03:21:34Z; cohort -> 01:45:51Z-01:45:52Z | 2026-12-10 | method (2y) | E1, E10, cohort |
| S9 | `studies/git48-wave249-landing-1212.md` (git48, 2026-12-13) — predecessor cut: tier table, 0-of-20 hygiene scan, tail+dwell+flush, READY-second relay ranking, zero->recover measurements | 2026-12-13 | method (2y) | Hygiene, F2, F6, lessons |
| S10 | tool `tools/study_freshness_check.py` — 60-day tool / 2-year method thresholds (`TOOL_LIMIT_DAYS = 60`, :30) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S10 = 10 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-10). Proven math: every duration, bracket width, share, spread and spacing (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git2-wave254-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave254-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git2-wave254-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --oneline --grep=t_26121301455121e176` (2 lines: builder + landed); `git rev-parse afc9bff:docs/next_rows/I-s03-unready-brief.md` == `git rev-parse 79ac5cf:docs/next_rows/I-s03-unready-brief.md`; `git cat-file -t afc9bff7912bbd324d046ac709c33a71b427b6bb` (resolves); `git merge-base --is-ancestor 79ac5cf origin/main` (rc 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13 at HEAD `f09ef1d`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave254-landing-1212.md
41
# >=5 dated sources verified (10 sources S1-S10 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git2-wave254-landing-1212.md
studies/git2-wave254-landing-1212.md: dated=26 oldest=2026-12-10 reference=2026-12-13
# exit 0; passes: 26 dated lines (60-day tool threshold), oldest 2026-12-10
$ git log --all --oneline --grep=t_26121301455121e176
afc9bff t_26121301455121e176: SL-PLAN round 39 areas I briefs for S03 and S07
79ac5cf SL-PLAN round 39 (areas I): plan the next 20 rows (burst agent git2, row t_26121301455121e176)
# exactly builder + landed objects name the subject row -> first-try bounded negative (E8, F4)
$ git rev-parse afc9bff:docs/next_rows/I-s03-unready-brief.md ; git rev-parse 79ac5cf:docs/next_rows/I-s03-unready-brief.md
789bbc67cd5a564c8af3bc22325a86ce4e92d16a
789bbc67cd5a564c8af3bc22325a86ce4e92d16a
# PASS-EQUIV: builder blob == landed blob (E6, F3)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 74.51s (0:01:14)
# suite green on the final file state (checker sub-agent run, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213032134ce8798` @ `21a45680fbd05cd4fb02a42d518fff161227abef` — the first commit that carried this file alone (1 file, 191 insertions); this READY line lands in the follow-up commit, so the line and the sha it names are never the same object (wave249 F1's structural pattern, stated rather than hidden). CHECK output for the row note: brief CHECK grep count **41** >= 5; freshness exit 0 `dated=26 oldest=2026-12-10 reference=2026-12-13`; full suite `5093 passed, 4 skipped, 312 xfailed` (checker sub-agent run, exit 0). Subject landed commit `79ac5cfcf5881b30a40a0354be342d9443fbee80` (git-measured, ancestor of `origin/main`, blob-equal to builder tip `afc9bff7912bbd324d046ac709c33a71b427b6bb`). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git2-wave254-landing-1212.md (new — this file only)
