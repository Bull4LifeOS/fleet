# git20 wave255 landing 1212: audited row t_2612130236270402dd done 03:32:35Z — SEEN+READY 03:12:26Z, squash `0dcf97b` 03:28:11Z; READY->done 1209 s (945 s + 264 s), filed->READY 2159 s is 64.1% of filed->done 3368 s split as filed->wall-freeze 1673 s / wall-freeze->READY 486 s with the writing inside the 486 s leg; cohort wave255 position 14/23 by done, READY->done 1209 s tied-minimum inside a 21-seat cluster lag range of 72 s — the pooled 2732 s READY span is one outlier (git32, 02:27:17Z) and must be excluded before any span claim (-2653 s pooled vs -66 s cluster)

Study date: 2026-12-13

Slug: `git20-wave255-landing-1212` · Seat: git20 · Allocation row: `t_261213034224f58c3b` (this fill23 row, SL-GOAL fill23 cycle255 replacements; filed 2026-12-13T03:42:24Z by row-id decode) · Subject row: `t_2612130236270402dd` (SL-GOAL fill22 row; the row that wrote `studies/git20-wave251-landing-1212.md`; hub `done_at` 2026-12-13T03:32:35Z per this row's brief) · Landed sha: `0dcf97b559bed98ad200be879044eaddc346130c` (git-measured; ancestor of HEAD at this freeze)

FILES: studies/git20-wave255-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git20-wave255-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git20-wave255-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (The subject row's own
payload `studies/git20-wave251-landing-1212.md` is a different slug and is the
artefact under audit, not a stand-down.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> No such file or directory.
Per the in-tree precedent (`studies/git20-wave251-landing-1212.md:19-24`) the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes.

- **ASKS:** One new file `studies/git20-wave255-landing-1212.md` answering one
  question: seat git20's just-landed row `t_2612130236270402dd` — the fill22 row
  that wrote `studies/git20-wave251-landing-1212.md` (itself an audit of the
  fill21 row `t_26121301520178c0f5`) — flipped done at 2026-12-13T03:32:35Z in
  the 03:31:45Z-03:33:11Z sweep that zeroed 23 seats. Audit its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Cite row ids + note timestamps; state freeze times; never invent numbers.
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha, >=5 dated sources ranked with the winner first, only this file
  added (`git status`), brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5,
  full suite green, READY note with branch/sha + CHECK output.

- **BEST:** Extend this seat's own chain, do not rebuild the method:
  `studies/git20-wave247-landing-1212.md` -> `studies/git20-wave251-landing-1212.md`
  (the subject payload) -> this file, with the newest sibling form
  `studies/git32-wave252-landing-1212.md` (2026-12-13). The subject payload
  already carries the wave251 corrections — its wall freeze is a session freeze
  (`studies/git20-wave251-landing-1212.md:53-54`, `:127`), its READY split at
  the squash is git-provable (`:160-162`), and its builder sha is dead in this
  clone (`:351`) — so this cut inherits those labels and adds what wave255
  newly proves: the 22 relayed READY seconds contain one far outlier
  (git32 02:27:17Z, 2587 s before the next READY), so every pooled span must
  be quoted cluster-excluded or it is an artefact; inside the 21-seat cluster
  git20's 1209 s is tied-minimum, not mid-queue. Sibling squash stamps stay
  NIC; only git20's is git-provable.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de` (wall freeze 2026-12-13T03:49:58Z).
  Git (M): landing squash `0dcf97b559bed98ad200be879044eaddc346130c`
  (author == committer, 2026-12-12T22:28:11-05:00 = 2026-12-13T03:28:11Z;
  parent `22c681c6838d6d83afaf50c92b5d203bac1ed21d`; 1 file
  `studies/git20-wave251-landing-1212.md` +376 -0); blob
  `3cd7dc5bce00eb63672da1348b0d9047a1484273` equals HEAD's blob for that path;
  squash is an ancestor of HEAD; exactly one commit in `--all` names the
  subject row id; builder sha `54f28922a71c3344b429cc788bfe74124bc1583f`
  (payload READY line, `studies/git20-wave251-landing-1212.md:365`) is not a
  resolvable object in this clone (`git cat-file -t` -> fatal, exit 128) and
  no local branch names the subject row. Brief relays (B): SEEN+READY
  03:12:26Z, done_at 03:32:35Z, sweep flips 03:31:45Z-03:33:11Z, leader probes
  03:36:21Z + 03:39:10Z OPEN=0 each (identical zero-set), scoped landed >=1167
  (cycle255), and the 23-seat allocation table (READY/done seconds per seat;
  git6 relays done only). Payload self-stated (F/P): wall freeze
  2026-12-13T03:04:20Z and frozen HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`
  at `studies/git20-wave251-landing-1212.md:53-54`, `:127`, `:332`; builder
  sha, branch and CHECK/suite claims at `:365-370` and `:334-361`.
  BRIEF-MIRROR / AGENT-PULSE / claim seconds: no per-row seconds quoted
  anywhere in evidence, so those legs are ordering-only (NIC).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit
  (resolve, ancestor, blob equality, single-commit negative for FIX, READY-sha
  resolvability); (3) decode both row ids and compute every leg with stdlib
  `datetime`, keeping the session-freeze leg labelled as session-freeze;
  (4) price git20 inside the 23-seat cohort at brief tier, pooled and
  cluster-excluded (READY->done median, done position, span difference);
  (5) mark hub-note seconds NIC where the clone cannot prove them; (6) score
  ranked lessons; (7) run brief CHECK, freshness tool, full suite; (8) commit
  only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with a tier
  per cell; ranked conclusion first = do first; cohort position, outlier
  exclusion and span compression priced; only this file added; full suite green.

## Question

Seat git20's subject row `t_2612130236270402dd` — the fill22 row that wrote
`studies/git20-wave251-landing-1212.md` — posted SEEN+READY at 03:12:26Z and
flipped done at 03:32:35Z, 14th of the 23 flips in the 03:31:45Z-03:33:11Z
sweep (leader probes 03:36:21Z and 03:39:10Z, OPEN=0 each, identical
zero-set). Which chain legs are repo-provable, how long was READY->LANDED,
was it first-try or FIX rounds, where did the pre-READY share actually sit,
where does git20 sit inside its cohort once the one far-outlier READY second
is excluded, and what should the fleet do first?

Answer: The landed content is stable on main (squash `0dcf97b`, ancestor of
HEAD, blob-equal, exactly one commit names the row). READY->done is a point
1209 s at brief tier, decomposing git-measurably into READY->squash 945 s
(78.2%, lander queue wait) + squash->flip 264 s (21.8%, flip tail). Of
filed->done 3368 s, filed->READY is 2159 s (64.1%), and the payload's wall
freeze splits it into filed->wall-freeze 1673 s (49.7%) and
wall-freeze->READY 486 s (14.4%) — a session freeze read when the payload
froze its HEAD (`studies/git20-wave251-landing-1212.md:53-54`, `:127`), so the
486 s leg contains the writing itself and must not be read as a
finish-to-READY tail. Across the 21-seat READY cluster (excluding git6,
done-only, and git32, whose 02:27:17Z READY sits 2587 s before the cluster),
READY->done runs 1209-1281 s (median 1219 s); git20's 1209 s is tied-minimum
(with git16) because its READY at 03:12:26Z sits mid-cluster while flips
compress a 145 s READY span into a 79 s done span (-66 s), and its done
position is 14/23. Pooled with git32 the READY span is 2732 s and the span
difference -2653 s — an artefact of that one row, which waited 3907 s.
First-try is a bounded negative for FIX (one squash, no FIX relayed) — never
an unqualified clean run while hub notes are NIC.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:36:27Z (D, row-id decode `t_2612130236270402dd`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted (B grammar / NIC seconds)
- Subject payload wall freeze: 2026-12-13T03:04:20Z (F, payload self-stated at `studies/git20-wave251-landing-1212.md:53-54`, `:127`)
- Subject payload frozen HEAD: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (F, payload self-stated at `:127`)
- SEEN+READY: 2026-12-13T03:12:26Z (B; payload self-records builder sha `54f28922a71c3344b429cc788bfe74124bc1583f` and branch `burst/t_2612130236270402dd` at `:365`, tier P)
- Landed squash commit `0dcf97b`: 2026-12-13T03:28:11Z (M; committer 2026-12-12T22:28:11-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T03:32:35Z (B)
- Sweep flips (23 seats): 2026-12-13T03:31:45Z-03:33:11Z (B; allocation-table span 03:31:45Z-03:33:04Z = 79 s, the 03:33:11Z upper relay sits 7 s past the last allocated seat git46)
- Leader zero-open probes: 2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T03:42:24Z (D, row-id decode `t_261213034224f58c3b`)
- This worktree HEAD: `d55de4ebc2923effe8c36f67238142ab8e8892de`; wall freeze 2026-12-13T03:49:58Z (`date -u` this run)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **F** = self-stated freeze in the landed payload;
**P** = quoted by a landed file in this clone; **NIC** = not in this clone,
named and never filled. Hub note seconds are not recoverable from the clone:
`notes_of` drops `at` (`burst/supervisor.py:102-106`).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | This file | `studies/git20-wave255-landing-1212.md` absent; `git log --all -- <slug>` -> 0 lines | M | no stand-down (Done-when 0) | — |
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:36:27Z | D | the row existed from that instant | when git20 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no per-row seconds in brief or clone; grammar in `burst/supervisor.py` (404 BURST note `:474-476`, returned `nobrief`) | B (grammar) / NIC (seconds) | the chain shape exists in code | any of those seconds for this row; whether a BURST note was ever posted hub-side |
| E3 | Payload identity | `studies/git20-wave251-landing-1212.md`, subject kind SL-GOAL study `git20-wave251-landing-1212` [fill22], seat git20 (squash subject, E5) | M | what landed for seat git20 | the builder's pre-squash bytes beyond the HEAD blob (E5) |
| E4 | SEEN + READY at / sha | 03:12:26Z; payload READY line names builder sha `54f28922a71c3344b429cc788bfe74124bc1583f`, branch `burst/t_2612130236270402dd`, brief CHECK 39 and suite 5093 passed (`studies/git20-wave251-landing-1212.md:365-370`); SEEN-then-READY written in that order on green (`burst/supervisor.py:537-538`) | B (at) + P (sha, branch, checks) | a checked READY existed | the builder tip's bytes: `git cat-file -t 54f28922…` is fatal here; branch absent. The payload's own note that "a second commit restates that sha" (`:365-367`) means the landed 376-line file's first commit is the blob pointer, not the restate commit |
| E5 | Landed squash | `0dcf97b559bed98ad200be879044eaddc346130c`, parent `22c681c6838d…`, committer 2026-12-12T22:28:11-05:00 = 2026-12-13T03:28:11Z, author == committer, 1 file +376 -0; `git log --all --grep=t_2612130236270402dd` -> exactly 1 commit; path log -> 1 create; squash blob `3cd7dc5bce00…` == HEAD blob; ancestor of HEAD | M | the row's payload, single file, and exactly one landing squash names this row id; content on main today is byte-identical to the squash | equality against the builder's pre-squash blob (that object is absent, E4) |
| E6 | LANDED note / done_at | sha `0dcf97b`, at 2026-12-13T03:32:35Z | B (+ M for the sha) | the seat was zeroed at this instant; squash->flip = 264 s (M+B derived) | any hub note second beyond the relayed `done_at`; separate SEEN vs READY seconds (relay fused, so READY->done 1209 s is a point iff the relay names READY, else an upper bound) |
| E7 | Payload self-stated freezes | wall freeze 2026-12-13T03:04:20Z, frozen HEAD `fead2d08…` (`studies/git20-wave251-landing-1212.md:53-54`, `:127`, `:332`) | F | a session-freeze instant inside the pre-READY leg: filed->wall 1673 s, wall->READY 486 s | that content was finished by the wall freeze — the payload's own session-freeze family convention puts the writing inside wall->READY, so the 486 s leg must be read as write-inclusive |
| E8 | First-try / FIX | exactly 1 squash names the row (E5); path log = 1 create; this brief relays no FIX and no BURST for the git20 allocation | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX/BURST note with no git trace and no relay; zero pre-READY attempts hub-side |
| E9 | READY-sha resolvability | `git cat-file -t 54f28922a71c3344b429cc788bfe74124bc1583f` -> fatal in this clone (exit 128); no local branch matches `261213023627` | M | READY->LANDED blob equivalence cannot be re-proven here; the leg stays B-tier with the squash blob (E5) as the post-landing proof | whether the sha exists on a pruned branch hub-side |
| E10 | Payload row-id spelling | `t_2612130236270402dd` at payload lines 5, 365 (grep, this run); squash subject agrees | M | no payload-internal row mismatch on this row | which spelling the builder's brief carried |
| E11 | Wave frame | flips 03:31:45Z-03:33:11Z (23 seats); probes 03:36:21Z / 03:39:10Z OPEN=0 identical zero-set; scoped landed >=1167 (cycle255) | B | git20's flip at 03:32:35Z is position 14/23 at +50 s in the 79 s allocation-table flip span (03:31:45Z-03:33:04Z) | sibling squash stamps (not relayed here; only git20's is git-provable, E5) |
| E12 | Refill leg (this fill23 row) | done 03:32:35Z -> probe 1 03:36:21Z (+226 s) -> probe 2 03:39:10Z (+395 s) -> this row filed 03:42:24Z (D) = +589 s after done, +194 s after probe 2 | B + D | the fill23 wave was filed 194 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> wall freeze (session) | 2026-12-13T02:36:27Z -> 2026-12-13T03:04:20Z | **1673** (49.7% of filed->done) |
| wall freeze -> SEEN+READY | 03:04:20Z -> 03:12:26Z | **486** (14.4%) |
| filed -> SEEN+READY | 02:36:27Z -> 03:12:26Z | **2159** (64.1%) |
| SEEN+READY -> landed squash | 03:12:26Z -> 03:28:11Z | **945** (78.2% of READY->done) |
| landed squash -> hub LANDED | 03:28:11Z -> 03:32:35Z | **264** (21.8%) |
| READY->LANDED (point, fused-relay bound per E6) | 03:12:26Z -> 03:32:35Z | **1209** (35.9%) |
| filed -> LANDED (total) | 2026-12-13T02:36:27Z -> 2026-12-13T03:32:35Z | **3368** |
| LANDED -> probe 1 / probe 2 | 03:32:35Z -> 03:36:21Z / 03:39:10Z | **226 / 395** |
| probe 2 -> this row filed | 03:39:10Z -> 03:42:24Z | **194** |

Leg identity closes exactly: 1673 + 486 = 2159; 945 + 264 = 1209; 2159 + 1209 =
3368. The wall-freeze leg follows the wave251 correction: the payload's freeze
is a session freeze (`studies/git20-wave251-landing-1212.md:53-54`, `:127`), so
filed->wall (1673 s) is queue + claim + reads + planning up to the freeze, and
wall->READY (486 s) is the leg that contains the writing, the suite run, the
commits and the READY posting. Quoting 486 s as a "finish->READY tail" would
invert the truth: the writing is inside it.

## Wave position — wave255 allocated seats (23 seats, brief tier; git20 squash tier M)

All READY/done seconds are tier B from this row's allocation; only git20's
squash stamp (03:28:11Z, E5) is tier M. READY->done seconds are stdlib-derived
from the two B clocks. One seat (git6) relays a done second only, leaving 22
seats with a priced READY->done. One of those 22 is a far outlier: git32's
READY 02:27:17Z precedes the next READY (git17, 03:10:24Z) by 2587 s and its
READY->done lag is 3907 s against a 1209-1281 s range for the other 21. These
23 are the allocated zeroed seats, not a claimed complete wave census.

Pooled (22 seats with READY):

- READY span: 02:27:17Z (git32) -> 03:12:49Z (git46) = **2732 s**
- Done span (allocation table, 23 seats): 03:31:45Z (git17) -> 03:33:04Z (git46) = **79 s**
- Span difference: 79 - 2732 = **-2653 s**
- READY->done: min 1209 s (git16, git20), max 3907 s (git32), **median 1219.5 s**

Cluster-excluded (21 seats; git6 done-only and git32 outlier removed):

- READY span: 03:10:24Z (git17) -> 03:12:49Z (git46) = **145 s**
- Done span (these 21): 03:31:45Z (git17) -> 03:33:04Z (git46) = **79 s**
- Span difference: 79 - 145 = **-66 s**
- READY->done: min 1209 s (git16, git20), max 1281 s (git17), range **72 s**, **median 1219 s**
- git20: READY->done **1209 s** (tied-minimum of the cluster, 10 s below the
  cluster median); done position **14/23** (+50 s into the 79 s flip window);
  READY position 14/22 pooled, 13/21 cluster (git32 plus twelve earlier
  cluster READYs precede it — late-cluster READY, tied-minimum lag by
  compression)

With flips compressed into 79 s, READY->done is almost pure queue arithmetic:
lag = done - READY inside a near-fixed window, so inside the cluster the
latest READY (git46, 03:12:49Z) carries a mid lag (1215 s) only because its
flip is also last (03:33:04Z), while git20's tied-minimum 1209 s pairs a
late READY (03:12:26Z) with a mid-window flip (03:32:35Z, 14th). The pooled
-2653 s span difference says nothing about compression: it is 2587 s of
git32 outlier gap plus the cluster's -66 s. The median survives the outlier
(1219.5 s pooled vs 1219 s cluster) — spans, ranges and extremes do not.

## Findings

1. **PASS-EQUIV holds for the landed squash: `0dcf97b` blob == HEAD blob for
   `studies/git20-wave251-landing-1212.md`** (`3cd7dc5bce00…` both sides),
   ancestor of HEAD, exactly one commit names the subject row. The subject
   wrote an audit of an audit (wave251 over the fill21 wave247 row); this cut
   audits that audit, and the landed content is byte-for-byte what main
   carries today (E5).

2. **The pre-READY 64.1% is queue+reads, and the only 486 s leg contains the
   writing itself.** filed->READY = 2159 s of filed->done 3368 s (64.1%).
   The payload wall freeze (03:04:20Z) is a session freeze at its frozen HEAD
   (`studies/git20-wave251-landing-1212.md:53-54`, `:127`), so filed->wall
   1673 s (49.7%) is everything up to the session freeze and wall->READY
   486 s (14.4%) holds the write + suite + commits + READY posting. Quoting
   486 s as a finish-to-READY tail would invert the truth (E7, Derived
   intervals).

3. **READY->LANDED 1209 s is a queue point, not a lander speed.** READY->
   squash 945 s (78.2%) is the wait for the sweep; squash->flip 264 s is the
   flip tail. Quoting the 264 s tail as "the wait" would understate this
   row's wait 4.6x (1209/264). The identity closes exactly: 945 + 264 = 1209
   (E6, Derived intervals). The squash stamp is git-provable here but was
   relayed nowhere in the brief — only a git replay recovers the split.

4. **Wave255 pooled spans lie; cluster spans do not.** One READY second
   (git32, 02:27:17Z, a fill15 seat) sits 2587 s before the 21-seat cluster.
   Pooled: READY span 2732 s, span difference -2653 s, lag range 2698 s.
   Cluster: READY span 145 s, span difference -66 s, lag range 72 s. With
   flips compressed into 79 s, cluster READY->done 1209-1281 s is queue
   arithmetic at each seat's READY position (median 1219 s; git20 and git16
   tied-minimum at 1209 s). The pooled extremes (git32 lag 3907 s) measure
   that one row's wait across earlier sweeps, not this sweep's compression
   (E11, Wave position).

5. **Both builder pointers are dead after landing.** The only builder sha in
   evidence is the payload's self-recorded first-commit sha `54f28922…`
   (`studies/git20-wave251-landing-1212.md:365`), which is not resolvable in
   this clone (E9) and which the payload itself says a second commit restated,
   and no local branch names the subject row. Post-landing audits verify by
   squash + HEAD blob (E5); a relayed READY sha would at least make the
   READY->squash leg blob-checkable while the branch lived.

6. **First-try is a bounded negative, not a clean run.** Exactly one commit
   names `t_2612130236270402dd` and the brief chain names no FIX note, so
   there is no FIX round after READY (consistent with
   `superleader/land_gate.py:134-137` holding on a post-READY FIX). Hub-side
   notes are NIC (E2), so the honest grade is "FIX/BURST: none in evidence
   (git + relay)", never bare "first-try" (E8).

7. **Zero->refill is fast and measurable.** done 03:32:35Z -> OPEN=0 probes
   at +226 s and +395 s -> this fill23 row filed at +589 s (194 s after probe
   2, against 187 s in wave251's refill). The probe->filing leg is the queue
   metric the refill waves exist to move, and at 194 s it is well under the
   1209 s lander queue it replaces (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat. Ties
break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — exclude far-outlier READY seconds before quoting any cohort span, and quote pooled and cluster figures side by side.** Here git32's 02:27:17Z READY (2587 s before the cluster) inflates the READY span to 2732 s and the span difference to -2653 s, while the 21-seat cluster reads 145 s / -66 s with a 72 s lag range. A span quoted pooled is an artefact; a lag ranking (git20 tied-minimum 1209 s) is only readable cluster-excluded (F4). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Relay the landed squash sha + stamp beside every done_at, and always split READY->LANDED at it.** Here the brief relays only 03:12:26Z and 03:32:35Z; the 945 s queue + 264 s flip split exists only after a git replay of `0dcf97b`. One clause per allocated seat (squash sha, squash time) makes the dominant leg — the lander queue, 78.2% here — visible without archaeology, and stops the 264 s tail being quoted as the wait (F3). This is wave251's lesson 1, still unadopted in the fill23 brief (tie with rank 3 on 21; ranks first on G). | 5 | 5 | 5 | 4 | 2 | **21** |
| 3 | **Label the wall freeze what it is: a session freeze, not finished content.** Split filed->READY as filed->wall-freeze vs wall-freeze->READY and name them so: here 1673 s / 486 s, where the 486 s leg *contains* the writing. The wave251 payload already names its freeze honestly (`:53-54`, `:127`); carrying the adjective per study row prevents the inverted "finish->READY tail" reading (F2). | 4 | 5 | 5 | 5 | 2 | **21** |
| 4 | **Grade landings in the bounded form and price probe->refill separately.** "FIX/BURST: none in evidence (git + relay)" with carriers named, never bare "first-try" while hub notes are NIC (F6); and track probe2->filing (194 s here, 187 s in wave251) as the zero-open queue metric, independent of lander speed (F7). | 4 | 5 | 5 | 4 | 2 | **20** |
| 5 | **Expect builder shas to be unresolvable post-landing; verify by squash blob == HEAD blob.** The payload's `54f28922…` is fatal here (E9) and its branch is absent, so the READY->squash leg can never be blob-reproven from this clone; the squash blob (E5) is the live pointer. Relay the READY sha labelled content-commit vs branch-tip while the branch lives (F5). | 3 | 5 | 5 | 4 | 2 | **19** |

**Winner: lesson 1 first — cluster-exclude before quoting cohort spans.** It
is the only lesson wave255 newly proves: wave251's cohort had no outlier
(19 priced READYs inside an 888 s span), but this brief's pooled figures
(-2653 s span difference, 2698 s lag range) describe one row's long wait
(git32, 3907 s), not the sweep. The cluster figures (145 s -> 79 s flips,
-66 s; lags 1209-1281 s, median 1219 s) are the sweep's own arithmetic, and
they are what makes git20's tied-minimum 1209 s legible. Decidable today
from the allocation table alone; the sibling precedent
(`studies/git32-wave252-landing-1212.md`, 2026-12-13) already excludes one
brief READY second that precedes its row's own filing.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill23 brief (cycle255 replacements): git20 subject `t_2612130236270402dd` done 03:32:35Z, SEEN+READY 03:12:26Z; 23-seat allocation with READY/done seconds (git6 done-only); flips 03:31:45Z-03:33:11Z; probes 03:36:21Z + 03:39:10Z OPEN=0; scoped landed >=1167 | 2026-12-13 | data (0d) | E4, E6, E11, E12, Wave position |
| S2 | Landing squash `0dcf97b559bed98ad200be879044eaddc346130c` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit `--all --grep`, path log this clone) | 2026-12-13 | tool/git (0d) | E3, E5, E8, E9, F1, F3 |
| S3 | Subject artefact `studies/git20-wave251-landing-1212.md` (the file the subject row wrote; Study date line `:3`, wall-freeze wording `:53-54` / `:127`, READY/builder-sha line `:365`) | 2026-12-13 | tool (0d) | E4, E7, E10, F2, F5 |
| S4 | Seat chain before it — `studies/git20-wave247-landing-1212.md` via S3: session-freeze convention this file extends | 2026-12-13 | method (0d) | E7 tiering, F2 |
| S5 | Newest sibling form — `studies/git32-wave252-landing-1212.md` (Study date 2026-12-13): outlier-READY exclusion precedent in this tree | 2026-12-13 | tool (0d) | structure, lesson 1 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:474-476` (404 BURST note), `:537-538` (SEEN then READY writers) — re-read this session | 2026-12-13 | tool (0d) | E2, E4, E6 |
| S7 | `superleader/land_gate.py:110-137` `decide()` — newest READY decides; no FIX after READY; `superleader/ready_note.py:96-128` note kinds — re-read this session | 2026-12-13 | tool (0d) | E8, F6 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; `tools/study_freshness_check.py` — 60-day / 2-year age classes, re-read this session | 2026-12-13 | method (0d) | E1, E12; source classing, CHECK |
| S9 | stdlib `datetime` — leg decomposition, cohort median/span arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, Wave position |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-13); S9 is proven math, named and excluded per
the brief. No number above rests on an invented timestamp; every hub second
not relayed by S1 is marked NIC.

## Risks and what would refute this study

- If hub notes for `t_2612130236270402dd` surface with a FIX after READY, F6's
  bounded negative falls and the row regrades as a FIX-round landing; the git
  half (one squash) would still hold, which is why the grade is stated in
  two carriers.
- If the fused SEEN+READY relay (E6) in fact names SEEN rather than READY at
  03:12:26Z, then READY->done 1209 s is an upper bound and READY->squash
  945 s inherits that bound; the cohort median comparison is unaffected in
  kind (every seat carries the same relay form).
- If git32's relayed READY second (02:27:17Z) is a brief error rather than a
  real early READY, lesson 1's pooled figures change but its rule stands
  firmer: the exclusion is exactly what a mis-relayed second requires, and
  the cluster figures (145 s / -66 s) are unaffected either way.
- If a sibling wave255 squash stamp later contradicts its brief-tier done
  second by more than the flip tail (264 s here), the cohort table's
  READY->done column must be recomputed at tier M; git20's own legs are
  already git-anchored at the squash end.
- The wall-freeze leg (F2) rests on the payload's self-stated freeze at
  `studies/git20-wave251-landing-1212.md:53-54` / `:127`; if the builder's
  session in fact wrote the file before taking that freeze, the 486 s leg
  would contain only checks/commits — the study states the bound (writing
  inside wall->READY as worded, per the family convention) rather than
  resolving it, and lesson 3 asks only for honest naming.

## FILES

studies/git20-wave255-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave255-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave255-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130236270402dd --oneline` (1 line); `git rev-parse 0dcf97b:studies/git20-wave251-landing-1212.md` == `git rev-parse HEAD:studies/git20-wave251-landing-1212.md`; `git merge-base --is-ancestor 0dcf97b HEAD` (exit 0); `git cat-file -t 54f28922a71c3344b429cc788bfe74124bc1583f` (fails in this clone, E9); `git status --porcelain` shows only this file (plus the pre-existing harness `opencode.json` edit, never staged)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:49:58Z at HEAD `d55de4ebc2923effe8c36f67238142ab8e8892de`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave255-landing-1212.md
38
# >= 5 dated sources verified (count on pre-fill file state)

$ python3 tools/study_freshness_check.py studies/git20-wave255-landing-1212.md
studies/git20-wave255-landing-1212.md: dated=16 oldest=2026-12-13 reference=2026-12-13
# exit 0; dated count above is the pre-fill state (this inserted block adds dated lines, final-state re-run in READY)

$ git log --all --grep=t_2612130236270402dd --oneline
0dcf97b SL-GOAL study git20-wave251-landing-1212 [fill22] (burst agent git20, row t_2612130236270402dd)
# exactly one commit names the subject row -> no FIX round after READY (E8)

$ git rev-parse 0dcf97b:studies/git20-wave251-landing-1212.md ; git rev-parse HEAD:studies/git20-wave251-landing-1212.md
3cd7dc5bce00eb63672da1348b0d9047a1484273
3cd7dc5bce00eb63672da1348b0d9047a1484273
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t 54f28922a71c3344b429cc788bfe74124bc1583f -> fatal: could not get object info (exit 128, E9)

$ git status --porcelain
 M opencode.json
?? studies/git20-wave255-landing-1212.md
# only this studies file added by this row; opencode.json is the pre-existing harness edit, never staged

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 115.92s (0:01:55)
# exit 0, checker sub-agent run; this study adds one markdown file and changes no code
```

## READY

READY: branch `burst/t_261213034224f58c3b`; sha `101105fdc42a7299c74f79eebab088602b5181b9` — the commit
that first added this file alone. A second commit restates that sha with the
measured CHECK outputs above filled in. CHECK output: brief CHECK
39 >= 5 required; freshness exit 0 `dated=18` no STALE (final-state re-run; the block above is the pre-fill run); full suite
5093 passed, 4 skipped, 312 xfailed (exit 0, checker sub-agent). Subject row `t_2612130236270402dd` landed sha
`0dcf97b559bed98ad200be879044eaddc346130c` (E5, blob-equal to HEAD).

## FILES

studies/git20-wave255-landing-1212.md (new — this file only). The `opencode.json`
modification is a pre-existing harness seat edit present before this row's first
edit, left uncommitted (never staged by this row).
