# git20 wave247 landing 1212: audited row t_261212235745d21a53 done 01:44:20Z — SEEN+READY 01:26:09Z, squash `fae0646` 01:40:30Z; READY->done 1091 s (861 s + 230 s), filed->wall-freeze 4901 s is 76.6% of filed->done 6395 s, and the payload wall freeze is a session freeze (not finished-content proof), so the honest pre-READY split is 4901 s / 403 s; cohort wave247 position 2/21 by done, READY->done 4th longest of 21 inside a -137 s span compression

Study date: 2026-12-13

Slug: `git20-wave247-landing-1212` · Seat: git20 · Allocation row: `t_26121301520178c0f5` (this fill21 row, SL-GOAL fill21 cycle247 replacements; filed 2026-12-13T01:52:01Z by row-id decode) · Subject row: `t_261212235745d21a53` (SL-GOAL fill4d row; the row that wrote `studies/git20-wave238-landing-1212.md`; hub `done_at` 2026-12-13T01:44:20Z per this row's brief) · Landed sha: `fae06468a154538ae9d64f70eee6f25c814e6553` (git-measured; on `main`, ancestor of HEAD at this freeze)

FILES: studies/git20-wave247-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git20-wave247-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git20-wave247-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (The subject row's own
payload `studies/git20-wave238-landing-1212.md` is a different slug and is the
artefact under audit, not a stand-down.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> No such file or directory.
Per the in-tree precedent (`studies/git20-wave238-landing-1212.md:47-49`,
`studies/git44-wave244-landing-1212.md:17`) the note ships inside the deliverable
and the operative checks are the brief CHECK, the freshness tool and the full
suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git20-wave247-landing-1212.md` answering one
  question: seat git20's just-landed row `t_261212235745d21a53` — the fill4d row
  that wrote `studies/git20-wave238-landing-1212.md` (itself an audit of the
  fill10 row `t_261212214636b7175c`) — flipped done at 2026-12-13T01:44:20Z in
  the 01:44:18Z-01:45:19Z sweep that zeroed 21 seats. Audit its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Cite row ids + note timestamps; state freeze times; never invent numbers.
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha, >=5 dated sources ranked with the winner first, only this file
  added (`git status`), brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5,
  full suite green, READY note with branch/sha + CHECK output.

- **BEST:** Extend this seat's own chain, do not rebuild the method:
  `studies/git20-wave216b-landing-1212.md` -> `studies/git20-wave228-landing-1212.md`
  -> `studies/git20-wave238-landing-1212.md` (the subject payload) -> this file,
  with the newest sibling form `studies/git44-wave244-landing-1212.md`
  (2026-12-13). Two gaps only this file fills: (1) the subject payload's wall
  freeze (`studies/git20-wave238-landing-1212.md:32-34`) is self-described as
  read "before the first edit to this file", so the inherited family label
  "finished-content" (wave238 E7/F1 reading its own subject) cannot be carried
  over unexamined — the split must be re-labelled filed->session-freeze vs
  freeze->READY; (2) wave247 is a 21-seat cohort (not 4), so READY->done can be
  placed against a real median (1039 s) and the -137 s span compression priced,
  but only git20's own squash stamp is git-provable in this clone — sibling
  squash stamps stay NIC and the cohort table stays brief-tier.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `325df5331888150e7be391e2b932b7100c932c67` (wall freeze 2026-12-13T02:05:27Z).
  Git (M): landing squash `fae06468a154538ae9d64f70eee6f25c814e6553` (author ==
  committer == landing bot, 2026-12-12T20:40:30-05:00 = 2026-12-13T01:40:30Z;
  parent `2b88b83cef950eb6351b6c23590d5620d9490912`; tree
  `267e5989fbd19f70d361f652d43358cd74dc11cc`; 1 file
  `studies/git20-wave238-landing-1212.md` +247 -0); blob
  `733ecc832cc90e92fb95b408166333c157867e68` equals HEAD's blob for that path;
  squash is an ancestor of HEAD; exactly one commit in `--all` names the subject
  row id; path log = 1 create; builder sha `5465943964cd…` (payload READY line)
  is not a resolvable object in this clone. Brief relays (B): SEEN+READY
  01:26:09Z (no READY sha relayed for git20 in this allocation), done_at
  01:44:20Z, sweep flips 01:44:18Z-01:45:19Z, leader probes 01:46:06Z +
  01:48:55Z OPEN=0 each (identical zero-set), scoped landed >=1074 (cycle247),
  and the 21-seat allocation table (READY/done seconds per seat). Payload
  self-stated (F/P): wall freeze 2026-12-13T01:19:26Z and frozen HEAD
  `515968e…` at `studies/git20-wave238-landing-1212.md:27-34`; builder first-commit
  sha and branch at `:241`. BRIEF-MIRROR / AGENT-PULSE / claim seconds: no per-row
  seconds quoted anywhere in evidence, so those legs are ordering-only (NIC).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve,
  ancestors, blob equality, single-commit negative for FIX, READY-sha
  resolvability); (3) decode both row ids and compute every leg with stdlib
  `datetime`, keeping the session-freeze leg labelled as session-freeze;
  (4) build the 21-seat cohort table at brief tier and price git20's position
  (done order, READY->done rank, span difference); (5) mark hub-note seconds NIC
  where the clone cannot prove them; (6) score ranked lessons; (7) run brief
  CHECK, freshness tool, full suite; (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with a tier
  per cell; ranked conclusion first = do first; cohort position and span
  compression priced; only this file added; full suite green.

## Question

Seat git20's subject row `t_261212235745d21a53` — the fill4d row that wrote
`studies/git20-wave238-landing-1212.md` — posted SEEN+READY at 01:26:09Z and
flipped done at 01:44:20Z, second-earliest of the 21 flips in the
01:44:18Z-01:45:19Z sweep (leader probes 01:46:06Z and 01:48:55Z, OPEN=0 each,
identical zero-set). Which chain legs are repo-provable, how long was
READY->LANDED, was it first-try or FIX rounds, where did the 82.9% pre-READY
share actually sit, and what should the fleet do first?

Answer: The landed content is stable on main (squash `fae0646`, ancestor of
HEAD, blob-equal, exactly one commit names the row). READY->done is a point
1091 s at brief tier, decomposing git-measurably into READY->squash 861 s
(78.9%, lander queue wait) + squash->flip 230 s (21.1%, flip tail). Of
filed->done 6395 s, filed->READY is 5304 s (82.9%), and the payload's wall
freeze splits it into filed->wall-freeze 4901 s (76.6%) and wall-freeze->READY
403 s (6.3%) — but the wall freeze is a session freeze read before the first
edit (`studies/git20-wave238-landing-1212.md:32-34`), not proof of finished
content, so the 403 s leg contains the writing itself and must not be read as
a finish-to-READY tail. Across the 21-seat cohort, READY->done runs 987-1124 s
(median 1039 s); git20's 1091 s is 4th longest purely because its READY sat at
the front of a compressing queue (READY span 198 s -> done span 61 s, span
difference -137 s), and its done position is 2/21. First-try is a bounded
negative for FIX (one squash, no FIX relayed) — never an unqualified clean run
while hub notes are NIC.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-12T23:57:45Z (D, row-id decode `t_261212235745d21a53`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted (B grammar / NIC seconds)
- Subject payload wall freeze: 2026-12-13T01:19:26Z (F, payload self-stated at `studies/git20-wave238-landing-1212.md:32-34`; read before its first edit, per that line)
- Subject payload frozen HEAD: `515968e353b54325358e1757e39c21c7df61283f`, committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z (M, re-measured this run)
- SEEN+READY: 2026-12-13T01:26:09Z (B; this allocation relays no READY sha for git20 — the payload self-records builder sha `5465943964cdf7c25daa1245346b4745a001fb2c` at `:241`, tier P)
- Landed squash commit `fae0646`: 2026-12-13T01:40:30Z (M)
- Subject hub LANDED note / `done_at`: 2026-12-13T01:44:20Z (B)
- Sweep flips (21 seats): 2026-12-13T01:44:18Z-01:45:19Z (B)
- Leader zero-open probes: 2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T01:52:01Z (D, row-id decode `t_26121301520178c0f5`)
- This worktree HEAD: `325df5331888150e7be391e2b932b7100c932c67`; wall freeze 2026-12-13T02:05:27Z (`date -u` this run)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **F** = self-stated freeze in the landed payload;
**P** = quoted by a landed file in this clone; **NIC** = not in this clone,
named and never filled. Hub note seconds are not recoverable from the clone:
`notes_of` drops `at` (`burst/supervisor.py:102-106`).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | This file | `studies/git20-wave247-landing-1212.md` absent; `git log --all -- <slug>` -> 0 lines | M | no stand-down (Done-when 0) | — |
| E1 | Subject row filed (row-id encoded) | 2026-12-12T23:57:45Z | D | the row existed from that instant | when git20 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no per-row seconds in brief or clone; grammar in `burst/supervisor.py` (404 BURST note `:473-476`, returned `nobrief`) | B (grammar) / NIC (seconds) | the chain shape exists in code | any of those seconds for this row; whether a BURST note was ever posted hub-side |
| E3 | Payload identity | `studies/git20-wave238-landing-1212.md`, subject kind SL-GOAL study `git20-wave238-landing-1212` [fill4d], seat git20 (squash subject, E5) | M | what landed for seat git20 | the builder's pre-squash bytes beyond the HEAD blob (E5) |
| E4 | SEEN + READY at / sha | 01:26:09Z; no sha relayed in this allocation for git20; payload READY line names builder sha `5465943964cdf7c25daa1245346b4745a001fb2c` (first commit, one file +249 lines per `:241`) | B (at) + P (sha) | a checked READY existed; SEEN-then-READY is machine-written in that order on green (`burst/supervisor.py:537-538`) | the builder tip's bytes: `git cat-file 5465943964cd…` is fatal here; branch gone. The payload's own note that "a second commit restates that sha" (`:241`) means the landed 247-line file is not byte-identical to that first commit's +249 claim — the squash blob (E5) is the live pointer |
| E5 | Landed squash | `fae06468a154538ae9d64f70eee6f25c814e6553`, parent `2b88b83cef95…`, tree `267e5989fbd1…`, committer 2026-12-12T20:40:30-05:00 = 2026-12-13T01:40:30Z, author == committer (landing bot), 1 file +247 -0; `git log --all --grep=t_261212235745d21a53` -> exactly 1 commit; path log -> 1 create; squash blob `733ecc832cc9…` == HEAD blob; ancestor of HEAD | M | the row's payload, single file, and exactly one landing squash names this row id; content on main today is byte-identical to the squash | equality against the builder's pre-squash blob (that object is absent, E4) |
| E6 | LANDED note / done_at | sha `fae0646`, at 2026-12-13T01:44:20Z | B (+ M for the sha) | the seat was zeroed at this instant; squash->flip = 230 s (M+B derived) | any hub note second beyond the relayed `done_at`; separate SEEN vs READY seconds (relay fused, so READY->done 1091 s is a point iff the relay names READY, else an upper bound) |
| E7 | Payload self-stated freezes | wall freeze 2026-12-13T01:19:26Z, "read this session before the first edit to this file" (`studies/git20-wave238-landing-1212.md:32-34`); frozen HEAD `515968e…` committer 2026-12-13T01:10:19Z re-measured M | F (wall) / M (frozen sha+date) | a session-freeze instant inside the pre-READY leg: filed->wall 4901 s, wall->READY 403 s | that content was finished by the wall freeze — the payload's own wording puts the freeze *before* the first edit, so the writing sits inside wall->READY, not before it (contrast the wave238 payload's E7/F1, which labelled its own subject's wall freeze "finished-content") |
| E8 | First-try / FIX | exactly 1 squash names the row (E5); path log = 1 create; this brief relays no FIX and no BURST for the git20 allocation | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX/BURST note with no git trace and no relay; zero pre-READY attempts hub-side |
| E9 | READY-sha resolvability | `git cat-file -t 5465943964cdf7c25daa1245346b4745a001fb2c` -> fatal in this clone | M | READY->LANDED blob equivalence cannot be re-proven here; the leg stays B-tier with the squash blob (E5) as the post-landing proof | whether the sha exists on a pruned branch hub-side |
| E10 | Payload row-id spelling | `t_261212235745d21a53` at payload lines 6, 26, 217, 241 (grep count 4, this run); squash subject agrees | M | no payload-internal row mismatch on this row | which spelling the builder's brief carried |
| E11 | Wave frame | flips 01:44:18Z-01:45:19Z (21 seats); probes 01:46:06Z / 01:48:55Z OPEN=0 identical zero-set; scoped landed >=1074 (cycle247) | B | git20's flip at 01:44:20Z is position 2/21 in the 61 s flip window | sibling squash stamps (not relayed here; only git20's is git-provable, E5) |
| E12 | Refill leg (this fill21 row) | done 01:44:20Z -> probe 1 01:46:06Z (+106 s) -> probe 2 01:48:55Z (+275 s) -> this row filed 01:52:01Z (D) = +461 s after done, +186 s after probe 2 | B + D | the fill21 wave was filed 186 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> wall freeze (session) | 2026-12-12T23:57:45Z -> 2026-12-13T01:19:26Z | **4901** (76.6% of filed->done) |
| wall freeze -> SEEN+READY | 01:19:26Z -> 01:26:09Z | **403** (6.3%) |
| filed -> SEEN+READY | 23:57:45Z -> 01:26:09Z | **5304** (82.9%) |
| SEEN+READY -> landed squash | 01:26:09Z -> 01:40:30Z | **861** (78.9% of READY->done) |
| landed squash -> hub LANDED | 01:40:30Z -> 01:44:20Z | **230** (21.1%) |
| READY->LANDED (point, fused-relay bound per E6) | 01:26:09Z -> 01:44:20Z | **1091** (17.1%) |
| filed -> LANDED (total) | 2026-12-12T23:57:45Z -> 2026-12-13T01:44:20Z | **6395** |
| LANDED -> probe 1 / probe 2 | 01:44:20Z -> 01:46:06Z / 01:48:55Z | **106 / 275** |
| probe 2 -> this row filed | 01:48:55Z -> 01:52:01Z | **186** |

Leg identity closes exactly: 4901 + 403 = 5304; 861 + 230 = 1091; 5304 + 1091 =
6395. The wall-freeze leg must not be pooled with the prior family's
"filed->finished" numbers: the wave238 payload's own sentence (`:32-34`) dates
the freeze to *before* its first edit, so filed->wall (4901 s) is queue +
claim + reads + planning up to the freeze, and wall->READY (403 s) is the
leg that contains the actual writing, the suite run, the commits and the
READY posting. Quoting 403 s as a "finish->READY tail" would invert the
truth: the writing is inside it.

## Wave position — wave247 allocated seats (21 seats, brief tier; git20 squash tier M)

All READY/done seconds are tier B from this row's allocation; only git20's
squash stamp (01:40:30Z, E5) is tier M. READY->done seconds are stdlib-derived
from the two B clocks. These 21 are the allocated zeroed seats, not a claimed
complete wave census.

| Seat | SEEN+READY (B) | done (B) | READY->done s | Done pos |
|---|---|---|---:|---:|
| git22 | 01:25:34Z | 01:44:18Z | 1124 | 1 |
| git20 | 01:26:09Z | 01:44:20Z | 1091 | **2** |
| git9 | 01:26:09Z | 01:44:23Z | 1094 | 3 |
| git13 | 01:26:15Z | 01:44:27Z | 1092 | 4 |
| git19 | 01:26:20Z | 01:44:30Z | 1090 | 5 |
| git16 | 01:26:42Z | 01:44:33Z | 1071 | 6 |
| git10 | 01:26:56Z | 01:44:37Z | 1061 | 7 |
| git42 | 01:27:10Z | 01:44:39Z | 1049 | 8 |
| git35 | 01:27:22Z | 01:44:41Z | 1039 | 9 |
| git11 | 01:27:24Z | 01:44:44Z | 1040 | 10 |
| git8 | 01:27:25Z | 01:44:47Z | 1042 | 11 |
| git14 | 01:27:41Z | 01:44:50Z | 1029 | 12 |
| git33 | 01:27:46Z | 01:44:53Z | 1027 | 13 |
| git49 | 01:27:56Z | 01:44:58Z | 1022 | 14 |
| git15 | 01:28:04Z | 01:45:02Z | 1018 | 15 |
| git23 | 01:28:11Z | 01:45:04Z | 1013 | 16 |
| git26 | 01:28:15Z | 01:45:08Z | 1013 | 17 |
| git17 | 01:28:33Z | 01:45:11Z | 998 | 18 |
| git12 | 01:28:45Z | 01:45:14Z | 989 | 19 |
| git24 | 01:28:47Z | 01:45:16Z | 989 | 20 |
| git30 | 01:28:52Z | 01:45:19Z | 987 | 21 |

Cohort numbers (n=21, recomputed this run): READY->done min 987 s, max 1124 s,
median 1039 s, mean 1041.8 s; git20's 1091 s is the **4th longest** of 21.
READY span 198 s (01:25:34Z-01:28:52Z) collapses into the 61 s flip span
(01:44:18Z-01:45:19Z): span difference **-137 s**. READY order == done order
for 20/21 seats; the single inversion is the git9/git20 pair, whose READY
seconds tie at 01:26:09Z — one fused-relay second, not a queue reorder prize.
Because flips compress, earlier READY mechanically waits longer: git20's
above-median 1091 s is position arithmetic (tied-2nd READY, 2nd flip), not a
seat-speed reading.

## Findings

1. **PASS-EQUIV holds for the landed squash: `fae0646` blob == HEAD blob for
   `studies/git20-wave238-landing-1212.md`** (`733ecc832cc9…` both sides),
   ancestor of HEAD, exactly one commit names the subject row. The subject
   wrote an audit of an audit (wave238 over the fill10 wave228 row); this cut
   audits that audit, and the landed content is byte-for-byte what main
   carries today (E5).

2. **The pre-READY 82.9% is queue+reads, and the only 403 s leg contains the
   writing itself.** filed->READY = 5304 s of filed->done 6395 s (82.9%).
   The payload wall freeze (01:19:26Z) was read *before the first edit*
   (payload `:32-34`), so filed->wall 4901 s (76.6%) is everything up to the
   session freeze and wall->READY 403 s (6.3%) holds the write + suite +
   commits + READY posting. The inherited family label "finished-content"
   (wave238 E7/F1 for its subject) would misplace the writing leg entirely;
   this payload's own wording is the correction (E7, Derived intervals).

3. **READY->LANDED 1091 s is a queue point, not a lander speed.** READY->
   squash 861 s (78.9%) is the wait for the sweep; squash->flip 230 s is the
   flip tail. Quoting the 230 s tail as "the wait" would understate this
   row's wait 4.7x (1091/230). The identity closes exactly: 861 + 230 = 1091
   (E6, Derived intervals).

4. **Wave247 lags fall because flips compress (-137 s span difference).**
   READY span 198 s -> flip span 61 s. With 21 flips inside 61 s, earlier
   READY must wait longer by construction: READY->done falls almost
   monotonically 1124 s -> 987 s across the cohort (median 1039 s), and
   git20's 1091 s (tied-2nd READY, 2nd flip) is that arithmetic. The only
   order inversion is the git9/git20 READY tie at 01:26:09Z (E11, cohort
   table).

5. **The allocation relayed no READY sha for git20, and both builder pointers
   are dead after landing.** This brief's git20 line carries SEEN+READY
   01:26:09Z with no sha (contrast its wave238 brief, which relayed
   `765dbad5c5a9`); the only builder sha in evidence is the payload's
   self-recorded first-commit sha `5465943964cd…` (`:241`), which is not
   resolvable in this clone (E4, E9) and which the payload itself says a
   second commit restated. Post-landing audits verify by squash + HEAD blob
   (E5); a relayed READY sha would at least make the READY->squash leg
   blob-checkable while the branch lived.

6. **First-try is a bounded negative, not a clean run.** Exactly one commit
   names `t_261212235745d21a53` and the brief chain names no FIX note, so
   there is no FIX round after READY (consistent with
   `superleader/land_gate.py` holding on a post-READY FIX). Hub-side notes
   are NIC (E2), so the honest grade is "FIX/BURST: none in evidence (git +
   relay)", never bare "first-try" (E8).

7. **Zero->refill is fast and measurable.** done 01:44:20Z -> OPEN=0 probes
   at +106 s and +275 s -> this fill21 row filed at +461 s (186 s after
   probe 2). The probe->filing leg is the queue metric the refill waves
   exist to move, and at 186 s it is two orders below the pre-READY leg it
   replaces (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat. Ties
break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — label the wall freeze what it is: a session freeze, not finished content.** Split filed->READY as filed->wall-freeze vs wall-freeze->READY and name them so: here 4901 s / 403 s, where the 403 s leg *contains* the writing. The inherited "finished->READY tail" reading (wave238 E7/F1) points fixes at a leg the writing never sat in; one honest adjective per study row prevents the inversion (F2). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Quote the span difference before any lag comparison.** Wave247: READY span 198 s, flip span 61 s, difference -137 s — so READY->done falling 1124 s -> 987 s and git20's 1091 s sitting 4th-longest are queue arithmetic (tied-2nd READY), not seat speed. No cohort lag gets ranked without its span difference attached (F4). | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Decompose READY->LANDED into READY->squash + squash->flip, never quote the flip tail as the wait.** Here 861 s + 230 s = 1091 s; the tail alone understates the wait 4.7x and flatters the lander (F3). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Relay the READY sha for every allocated seat, labelled content-commit vs branch-tip.** This allocation omitted git20's; the payload's self-recorded `5465943964cd…` is the only builder pointer and it is unresolvable post-landing (E4, E9). Two labelled shas cost one clause per seat (F5). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Grade landings in the bounded form and price probe->refill separately.** "FIX/BURST: none in evidence (git + relay)" with carriers named, never bare "first-try" while hub notes are NIC (F6); and track probe2->filing (186 s here) as the zero-open queue metric, independent of lander speed (F7). | 4 | 5 | 5 | 4 | 4 | **22** |

**Winner: lesson 1 first — label the wall freeze honestly (session freeze, not
finished content).** It costs nothing (the freeze line already exists on every
payload; only its name changes), it is decidable today from
`studies/git20-wave238-landing-1212.md:32-34`, and it reverses the direction of
the obvious fix: a fleet that reads "403 s finish->READY tail" optimises the
wrong leg, while the reachable leg is the 4901 s queue+reads freeze leg and
the 403 s write-inclusive tail.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill21 brief (cycle247 replacements): git20 subject `t_261212235745d21a53` done 01:44:20Z, SEEN+READY 01:26:09Z; 21-seat allocation with READY/done seconds; flips 01:44:18Z-01:45:19Z; probes 01:46:06Z + 01:48:55Z OPEN=0; scoped landed >=1074 | 2026-12-13 | data (0d) | E4, E6, E11, cohort table |
| S2 | Landing squash `fae06468a154538ae9d64f70eee6f25c814e6553` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit `--all --grep`, path log this clone) | 2026-12-13 | tool/git (0d) | E3, E5, E8, E9, F1 |
| S3 | Subject artefact `studies/git20-wave238-landing-1212.md` (the file the subject row wrote; Study date line `:3`, wall-freeze wording `:32-34`, READY/builder-sha line `:241`) | 2026-12-12 | tool (1d) | E4, E7, E10, F2, F5 |
| S4 | Seat chain before it — `studies/git20-wave228-landing-1212.md` and `studies/git20-wave216b-landing-1212.md` via S3: wall-freeze and READY->LANDED conventions this file corrects and extends | 2026-12-12 | method (1d) | E7 tiering, F2 |
| S5 | Same-wave sibling audit — `studies/git38-wave238-landing-1212.md` (2026-12-12): wave238 parent-chain table and span-difference arithmetic reused here at n=21 | 2026-12-12 | method (1d) | cohort method, F4 |
| S6 | Newest sibling form — `studies/git44-wave244-landing-1212.md` (2026-12-13): freeze/provenance/scoring template in this tree | 2026-12-13 | tool (0d) | structure, scoring |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:473-476` (404 BURST note), `:537-538` (SEEN then READY writers) — re-read this session | 2026-12-13 | tool (0d) | E2, E4, E6 |
| S8 | `superleader/land_gate.py` `decide()` — newest READY decides; no FIX after READY; READY sha prefix-matches branch head | 2026-12-13 | tool (0d) | E8, F6 |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; `tools/study_freshness_check.py:1-8` — 60-day / 2-year age classes (last commit 2026-12-10) | 2026-12-11 | method (2d) | E1, E12; source classing, CHECK |
| S10 | stdlib `datetime` — leg decomposition, cohort median/span arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, cohort table |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-11); S10 is proven math, named and excluded per
the brief. No number above rests on an invented timestamp; every hub second
not relayed by S1 is marked NIC.

## Risks and what would refute this study

- If hub notes for `t_261212235745d21a53` surface with a FIX after READY, F6's
  bounded negative falls and the row regrades as a FIX-round landing; the git
  half (one squash) would still hold, which is why the grade is stated in
  two carriers.
- If the fused SEEN+READY relay (E6) in fact names SEEN rather than READY at
  01:26:09Z, then READY->done 1091 s is an upper bound and READY->squash 861 s
  inherits that bound; the cohort median comparison is unaffected in kind
  (every seat carries the same relay form).
- If a sibling wave247 squash stamp later contradicts its brief-tier done
  second by more than the flip tail (230 s here), the cohort table's
  READY->done column must be recomputed at tier M; git20's own legs are
  already git-anchored at the squash end.
- The wall-freeze correction (F2) rests on the payload's own sentence at
  `:32-34`; if the builder's session in fact wrote the file before taking
  that freeze, the 403 s leg would contain only checks/commits — the study
  states the bound (writing inside wall->READY as worded) rather than
  resolving it, and lesson 1 asks only for honest naming.

## FILES

studies/git20-wave247-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave247-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave247-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261212235745d21a53 --oneline` (1 line); `git rev-parse fae0646:studies/git20-wave238-landing-1212.md` == `git rev-parse HEAD:studies/git20-wave238-landing-1212.md`; `git merge-base --is-ancestor fae0646 HEAD` (exit 0); `git cat-file -t 5465943964cdf7c25daa1245346b4745a001fb2c` (fails in this clone, E9); `git status --porcelain` shows only this file (plus the pre-existing harness `opencode.json` edit, never staged)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T02:05:27Z at HEAD `325df5331888150e7be391e2b932b7100c932c67`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave247-landing-1212.md
41
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git20-wave247-landing-1212.md
studies/git20-wave247-landing-1212.md: dated=19 oldest=2026-12-10 reference=2026-12-13
# exit 0; 19 dated lines, oldest 2026-12-10 inside the 60-day tool threshold

$ git log --all --grep=t_261212235745d21a53 --oneline
fae0646 SL-GOAL study git20-wave238-landing-1212 [fill4d] (burst agent git20, row t_261212235745d21a53)
# exactly one commit names the subject row -> no FIX round after READY (E8)

$ git rev-parse fae0646:studies/git20-wave238-landing-1212.md ; git rev-parse HEAD:studies/git20-wave238-landing-1212.md
733ecc832cc90e92fb95b408166333c157867e68
733ecc832cc90e92fb95b408166333c157867e68
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t 5465943964cdf7c25daa1245346b4745a001fb2c -> fatal: could not get object info (exit 128, E9)

$ git status --porcelain
 M opencode.json
?? studies/git20-wave247-landing-1212.md
# only this studies file added by this row; opencode.json is the pre-existing harness edit, never staged

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 249.46s (0:04:09)
# exit 0, checker sub-agent run; this study adds one markdown file and changes no code
```

## READY

READY: branch `burst/t_26121301520178c0f5`; sha `cef81221bbeae1a6cc0125e1e9b36b6d27f9d599` — the commit that first added this file alone (one file, +387 lines). This second commit restates that sha with the measured CHECK outputs above. CHECK output: brief CHECK **41** >= 5 required; freshness exit 0 `dated=21` no STALE (final-state re-run; the block above is the checker run on the pre-READY state); full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). Subject row `t_261212235745d21a53` landed sha `fae06468a154538ae9d64f70eee6f25c814e6553` (E5, blob-equal to HEAD).

## FILES

studies/git20-wave247-landing-1212.md (new — this file only). The `opencode.json`
modification is a pre-existing harness seat edit present before this row's first
edit, left uncommitted (never staged by this row).
