# git20 wave263 landing 1212: audited row t_261213044725155f66 done 05:35:19Z — its brief-relayed SEEN+READY 03:56:19Z sha12 `bebf41659158` is its predecessor subject's clock, not its own (filed 04:47:25Z, so filed->relayed-READY = -3066 s); own chain git-provable instead as filed 04:47:25Z -> wall freeze 05:05:23Z -> squash `6176dfe` 05:26:45Z -> done 05:35:19Z (2360 s + 514 s = 2874 s filed->done), so READY->done is a bound [514, 2874] s, never the face-value 5940 s; cohort-wide 16 of the 22 allocated READY seconds predate their own row filing (decode), and git20's flip is 6th of 22 in the 168 s done span — the allocation READY join, not the lander, is this wave's defect

Study date: 2026-12-13

Slug: `git20-wave263-landing-1212` · Seat: git20 · Allocation (this) row: `t_2612130544165ae55a` (SL-GOAL fill22c, cycle263 replacements; filed 2026-12-13T05:44:16Z by row-id decode) · Subject (just-landed) row: `t_261213044725155f66` (SL-GOAL fill25 row that wrote `studies/git20-wave259-landing-1212.md`; hub `done_at` 2026-12-13T05:35:19Z per this row's brief) · Landed squash sha: `6176dfeb572081a5efabcb9207ad224b8152f096` (git-measured; ancestor of HEAD at this freeze)

FILES: studies/git20-wave263-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

RED first: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave263-landing-1212.md`
-> exit 2, No such file or directory (before this write);
`test -e studies/git20-wave263-landing-1212.md` -> absent;
`git log --all --oneline -- studies/git20-wave263-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (The subject row's own
payload `studies/git20-wave259-landing-1212.md` is a different slug and is the
artefact under audit, not a stand-down.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> No such file or directory.
Per the in-tree precedent (`studies/git20-wave259-landing-1212.md:19-24`) the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes.

- **ASKS:** One new file `studies/git20-wave263-landing-1212.md` answering one
  question: seat git20's just-landed row `t_261213044725155f66` — the fill25 row
  that wrote `studies/git20-wave259-landing-1212.md` (itself an audit of the
  fill23 row `t_261213034224f58c3b`) — flipped done at 2026-12-13T05:35:19Z in
  the 05:34:45Z-05:37:33Z sweep that zeroed 22 seats. Audit its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Cite row ids + note timestamps; state freeze times; never invent numbers.
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha, >=5 dated sources ranked with the winner first, only this file
  added (`git status`), brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5,
  full suite green, READY note with branch/sha + CHECK output.

- **BEST:** Extend this seat's own chain, do not rebuild the method:
  wave255 -> wave259 (the subject payload) -> this file, keeping wave259's
  tiers and its session-freeze labelling. Wave259's lesson 1 (split cohort by
  brief tags before quoting pooled medians) is inherited but must be re-priced
  here, because this brief's READY seconds do not pass a filing-time sanity
  check for 16 of 22 seats (see DATA): a tag split cannot rescue clocks that
  belong to predecessor rows. Sibling squash stamps stay NIC; only git20's is
  git-provable.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (wall freeze 2026-12-13T05:51:07Z).
  Git (M): landing squash `6176dfeb572081a5efabcb9207ad224b8152f096`
  (author == committer, 2026-12-13T00:26:45-05:00 = 2026-12-13T05:26:45Z;
  parent `82e44d6a9427d10c081f4c1962d2c4fc581ec16a`; 1 file
  `studies/git20-wave259-landing-1212.md` +412 -0); blob
  `2e9d1eef00195e7cbf3568c5767211f279f0fa6e` equals HEAD's blob for that path;
  squash is an ancestor of HEAD; exactly one commit in `--all` names the
  subject row id; the payload's self-recorded READY sha
  `bee67f665ce137118b46ef6fbb4ddbbb8b753fce`
  (`studies/git20-wave259-landing-1212.md:400`) fails `git cat-file -t`
  (exit 128), and no local branch names the subject row. Brief relays (B):
  subject done_at 05:35:19Z, sweep flips 05:34:45Z-05:37:33Z, leader probes
  05:38:20Z + 05:41:04Z OPEN=0 each (identical zero-set), scoped landed
  >=1264 (cycle263), and the 22-seat allocation table (READY/done seconds per
  seat with [fill25]/[fill23]/[fill7e]/[fill10b] tags). Payload self-stated
  (F/P): wall freeze 2026-12-13T05:05:23Z and frozen HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` at
  `studies/git20-wave259-landing-1212.md:49-50`, `:129`; builder sha and
  branch at `:400`. Relays rejected on decode proof: the brief's
  SEEN+READY 03:56:19Z sha12 `bebf41659158` for this subject equals the
  subject's own subject (`t_261213034224f58c3b`) READY clock and sha12 at
  `studies/git20-wave259-landing-1212.md:123`, `:145`, `:314` — 3066 s before
  this subject was filed. BRIEF-MIRROR / AGENT-PULSE / claim seconds: no
  per-row seconds quoted anywhere in evidence, so those legs are
  ordering-only (NIC).

- **PLAN:** (1) stand-down check (above, RED); (2) replay the subject commit
  (resolve, ancestor, blob equality, single-commit negative for FIX,
  READY-sha resolvability); (3) decode the subject row id and compute every
  leg with stdlib `datetime`, keeping the session-freeze leg labelled and
  reporting READY->done as a bound where no trustworthy own READY second
  exists; (4) sanity-check all 22 allocation READY seconds against their row
  filings (face READY minus filed decode) at brief tier; (5) mark hub-note
  seconds NIC where the clone cannot prove them; (6) score ranked lessons;
  (7) run brief CHECK, freshness tool, full suite via the checker sub-agent;
  (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with a tier
  per cell; ranked conclusion first = do first; relayed-clock defect priced
  (16/22) instead of pooled; only this file added; full suite green.

## Question

Seat git20's subject row `t_261213044725155f66` — the fill25 row that wrote
`studies/git20-wave259-landing-1212.md` — flipped done at 05:35:19Z, 6th of the
22 flips in the 05:34:45Z-05:37:33Z sweep (leader probes 05:38:20Z and
05:41:04Z, OPEN=0 each, identical zero-set). Which chain legs are
repo-provable, how long was READY->LANDED, was it first-try or FIX rounds, is
the brief's relayed READY clock this row's own, and what should the fleet do
first?

Answer: The landed content is stable on main (squash `6176dfe`, ancestor of
HEAD, blob-equal, exactly one commit names the row). filed->done is 2874 s,
decomposing git-measurably into filed->squash 2360 s (82.1%) + squash->done
514 s (17.9%); split by the payload wall freeze it is filed->wall 1078 s
(37.5%) + wall->squash 1282 s (44.6%) + squash->done 514 s. No trustworthy own
READY second is relayed anywhere in evidence: the brief's 03:56:19Z /
`bebf41659158` is the predecessor subject's READY (`t_261213034224f58c3b`,
wave259 audit E4), 3066 s before this row was even filed, so READY->done is
only bounded to [514, 2874] s (READY must fall between filing and landing)
and the face-value 5940 s is rejected, not quoted. Cohort-wide the same defect
hits 16 of the 22 allocated seats (face READY before filing decode) across
[fill23] 5/5, [fill25] 6/7 and [fill10b] 5/6, while the 6 plausible own clocks
yield tight READY->done lags of 1410-1454 s. First-try is a bounded negative
for FIX (one squash, no FIX relayed) — never an unqualified clean run while
hub notes are NIC.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:47:25Z (D, row-id decode `t_261213044725155f66`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted (B grammar / NIC seconds)
- Subject payload wall freeze: 2026-12-13T05:05:23Z (F, payload self-stated at `studies/git20-wave259-landing-1212.md:49-50`, `:129`)
- Subject payload frozen HEAD: `aa0879d1fec5106a736b54768d82127ce755d83f` (F, payload self-stated at `:129`)
- Brief-relayed SEEN+READY for this subject: 2026-12-13T03:56:19Z sha12 `bebf41659158` — REJECTED as this row's clock (E4); it is the predecessor subject's READY
- Subject payload self-recorded READY: branch `burst/t_261213044725155f66`, sha `bee67f665ce137118b46ef6fbb4ddbbb8b753fce`, no second stated (P at `studies/git20-wave259-landing-1212.md:400`; unresolvable, E9)
- Landed squash commit `6176dfe`: 2026-12-13T05:26:45Z (M; committer 2026-12-13T00:26:45-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T05:35:19Z (B)
- Sweep flips (22 seats): 2026-12-13T05:34:45Z-05:37:33Z (B, allocation-table span = 168 s)
- Leader zero-open probes: 2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T05:44:16Z (D, row-id decode `t_2612130544165ae55a`)
- This worktree HEAD: `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`; wall freeze 2026-12-13T05:51:07Z (`date -u` this run)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **F** = self-stated freeze in the landed payload;
**P** = quoted by a landed file in this clone; **NIC** = not in this clone,
named and never filled. Hub note seconds are not recoverable from the clone:
`notes_of` drops `at` (`burst/supervisor.py:102-106`, re-read this run).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | This file | `studies/git20-wave263-landing-1212.md` absent; `git log --all -- <slug>` -> 0 lines | M | no stand-down (Done-when 0) | — |
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:47:25Z | D | the row existed from that instant; any READY second earlier than this cannot be this row's | when git20 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no per-row seconds in brief or clone; grammar in `burst/supervisor.py` (404 BURST note `:474`, SEEN `537` then READY `538` writers) | B (grammar) / NIC (seconds) | the chain shape exists in code | any of those seconds for this row; whether a BURST note was ever posted hub-side |
| E3 | Payload identity | `studies/git20-wave259-landing-1212.md`, subject kind SL-GOAL study `git20-wave259-landing-1212` [fill25], seat git20 (squash subject, E6) | M | what landed for seat git20 | the builder's pre-squash bytes beyond the HEAD blob (E6) |
| E4 | Brief-relayed SEEN+READY — rejected for this row | 03:56:19Z sha12 `bebf41659158`; the same clock+sha is `t_261213034224f58c3b`'s READY in the payload's own audit (`studies/git20-wave259-landing-1212.md:123`, `:145`, `:314`) | B (relayed) + M (payload identity) | the relay names the predecessor subject's READY, [fill23]-tagged | this row's own READY second — filed->relayed-READY = -3066 s (E1), an impossible leg, so READY->done is bounded (Derived intervals), never the face 5940 s |
| E5 | Payload self-recorded READY | branch `burst/t_261213044725155f66`, full sha `bee67f665ce137118b46ef6fbb4ddbbb8b753fce`, no timestamp (`studies/git20-wave259-landing-1212.md:400`) | P | the builder recorded a READY pointer for its own row | its second; blob equivalence (that object is absent, E9) |
| E6 | Landed squash | `6176dfeb572081a5efabcb9207ad224b8152f096`, parent `82e44d6a9427d10c081f4c1962d2c4fc581ec16a`, committer 2026-12-13T00:26:45-05:00 = 2026-12-13T05:26:45Z, author == committer, 1 file +412 -0; `git log --all --grep=t_261213044725155f66` -> exactly 1 commit; path log -> 1 create; squash blob `2e9d1eef0019…` == HEAD blob; ancestor of HEAD | M | the row's payload, single file, and exactly one landing squash names this row id; content on main today is byte-identical to the squash | equality against the builder's pre-squash blob (that object is absent, E9) |
| E7 | LANDED note / done_at | sha `6176dfe`, at 2026-12-13T05:35:19Z | B (+ M for the sha) | the seat was zeroed at this instant; squash->done = 514 s (M+B derived) | any hub note second beyond the relayed `done_at`; this row's own READY second (E4/E5) |
| E8 | Payload self-stated freezes | wall freeze 2026-12-13T05:05:23Z, frozen HEAD `aa0879d1…` (`studies/git20-wave259-landing-1212.md:49-50`, `:129`) | F | a session-freeze instant inside the pre-squash leg: filed->wall 1078 s | that content was finished by the wall freeze — the family session-freeze convention puts the writing inside wall->READY/squash, so the 1282 s wall->squash leg is write-inclusive, not a finish tail |
| E9 | READY-sha resolvability | payload sha `bee67f665ce137118b46ef6fbb4ddbbb8b753fce`: `git cat-file -t` -> fatal: could not get object info (exit 128, this run); no local branch matches `44725` | M | the builder pointer is dead after landing; READY->squash blob equivalence cannot be re-proven here; the leg stays clock-tier | whether the sha exists on a pruned branch hub-side |
| E10 | First-try / FIX | exactly 1 squash names the row (E6); path log = 1 create; this brief relays no FIX and no BURST for the git20 allocation | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:137`) | a hub FIX/BURST note with no git trace and no relay; zero pre-READY attempts hub-side |
| E11 | Wave frame | flips 05:34:45Z-05:37:33Z (22 seats); probes 05:38:20Z / 05:41:04Z OPEN=0 identical zero-set; scoped landed >=1264 (cycle263) | B | git20's flip at 05:35:19Z is position 6/22 at +34 s in the 168 s flip span | sibling squash stamps (not relayed here; only git20's is git-provable, E6) |
| E12 | Refill leg (this fill22c row) | done 05:35:19Z -> probe 1 05:38:20Z (+181 s) -> probe 2 05:41:04Z (+345 s) -> this row filed 05:44:16Z (D) = +537 s after done, +192 s after probe 2 | B + D | the fill22c wave was filed 192 s after the second OPEN=0 probe (wave259 subject: 191 s; wave255 subject: 194 s) | the trigger instant inside the probe->file interval |
| E13 | Cohort face-READY sanity audit | 16 of 22 allocation READY seconds precede their own row's filing decode (stdlib `datetime` on B+D); by tag: [fill23] 5/5, [fill25] 6/7, [fill10b] 5/6, [fill7e] 0/4; the 6 remaining (git11 [fill25], git23 [fill10b], git16/git17/git29/git42 [fill7e]) give READY->done 1410-1454 s | B + D (derived, flagged) | the brief's READY column mixes predecessor-subject clocks with own clocks and cannot be pooled at face value | which son-clock each of the 16 rows truly READied at (hub notes NIC, E2) |

## Derived intervals (stdlib `datetime` from E1-E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> wall freeze (session) | 2026-12-13T04:47:25Z -> 2026-12-13T05:05:23Z | **1078** (37.5% of filed->done) |
| wall freeze -> landed squash (write-inclusive) | 05:05:23Z -> 05:26:45Z | **1282** (44.6%) |
| filed -> landed squash | 04:47:25Z -> 05:26:45Z | **2360** (82.1%) |
| landed squash -> hub LANDED | 05:26:45Z -> 05:35:19Z | **514** (17.9%) |
| filed -> LANDED (total) | 2026-12-13T04:47:25Z -> 2026-12-13T05:35:19Z | **2874** |
| READY->LANDED (bound, own READY unrelayed) | READY in (filed, squash] -> 05:35:19Z | **[514, 2874]** |
| REJECTED face legs (brief relay, E4) | filed -> relayed READY 03:56:19Z; relayed READY -> done | **-3066** (impossible); 5940 (do not quote) |
| LANDED -> probe 1 / probe 2 | 05:35:19Z -> 05:38:20Z / 05:41:04Z | **181 / 345** |
| probe 2 -> this row filed | 05:41:04Z -> 05:44:16Z | **192** |

Leg identity closes exactly: 1078 + 1282 = 2360; 2360 + 514 = 2874. The
wall-freeze leg follows the wave251/wave255/wave259 correction: the payload's
freeze is a session freeze (`studies/git20-wave259-landing-1212.md:49-50`,
`:129`), so filed->wall (1078 s) is queue + claim + reads + planning up to the
freeze, and wall->squash (1282 s) contains the writing, the suite run, the
commits and the READY posting. Two checked coincidences, stated as such and
not as seat traits: filed->done 2874 s here vs 2863 s for the predecessor
subject (+11 s, wave259 audit), and probe2->filing 192 s here vs 191 s in
wave259 and 194 s in wave255 — the refill leg is stable at ~190 s across
three waves while the lander legs move.

## Wave position — wave263 allocated seats (22 seats, brief tier; git20 squash tier M)

All done seconds are tier B from this row's allocation; only git20's squash
stamp (05:26:45Z, E6) is tier M. The allocation's READY column fails its own
sanity check for most seats (E13), so this section prices the done span (which
carries one relay form for every seat) and the READY audit separately, and
pools no READY-derived lag across all 22.

- Done span: 05:34:45Z (git11) -> 05:37:33Z (git24) = **168 s**
- git20 done position: **6/22** (+34 s into the span; order git11, git29,
  git16, git15, git12, then git20)
- Face-READY audit (READY minus filed decode, stdlib-derived): **16/22
  negative** ([fill23] 5/5, [fill25] 6/7, [fill10b] 5/6, [fill7e] 0/4) — those
  seconds are predecessor-subject clocks, as proven for git20 at E4 (identical
  clock+sha to its subject's READY in wave259)
- The 6 plausible own clocks: READY->done **1410 s (git42), 1413 s (git23),
  1416 s (git17), 1444 s (git16), 1449 s (git29), 1454 s (git11)** — range
  1410-1454 s, median 1430 s (face tier; own-READY status inferred from
  filing sanity only, not hub-verified)

With flips compressed into 168 s, a true READY->done would be almost pure
queue arithmetic (done minus READY inside a near-fixed window), which is why
the 6 plausible clocks cluster within 44 s of each other. The 16
predecessor clocks, taken at face value, instead fabricate lags of roughly
4900-6100 s and would invert this wave's lesson: git20 would read as a
5940 s outlier instead of a mid-sweep seat at done position 6/22 whose only
provable legs are 2360 s to squash and 514 s squash->done. Quoting any pooled
READY median over all 22 repeats, in aggregate form, the wave255 outlier
error and the wave259 pooled-cohort error at once: one number standing in
for two different clock populations.

## Findings

1. **PASS-EQUIV holds for the landed squash: `6176dfe` blob == HEAD blob for
   `studies/git20-wave259-landing-1212.md`** (`2e9d1eef0019…` both sides),
   ancestor of HEAD, exactly one commit names the subject row. The subject
   wrote an audit of an audit (wave259 over the fill23 wave255 row); this cut
   audits that audit in turn, and the landed content is byte-for-byte what
   main carries today (E6).

2. **The brief's READY relay for this seat is provably the predecessor's
   clock.** 03:56:19Z / `bebf41659158` is `t_261213034224f58c3b`'s SEEN+READY
   (payload audit at `studies/git20-wave259-landing-1212.md:123`, `:145`,
   `:314`), and it precedes this subject's filing (04:47:25Z, E1) by 3066 s.
   The face READY->done of 5940 s is therefore not a measurement; the honest
   own-row figure is the bound [514, 2874] s (Derived intervals). This is the
   first wave in this seat's chain where the relay, not the work, is the
   anomaly — wave259's relay for the same clock was correct for its subject.

3. **The defect is cohort-wide, in the allocation join, not seat-level.**
   16 of 22 face READY seconds predate their filing decode (E13), split by
   tag as [fill23] 5/5, [fill25] 6/7, [fill10b] 5/6, [fill7e] 0/4. The 6
   seats whose clocks pass the sanity check (git11, git16, git17, git23,
   git29, git42) cluster at READY->done 1410-1454 s — so the brief generator
   relays own clocks for some seats and predecessor clocks for others, and
   only a per-seat filed-vs-READY guard can tell them apart.

4. **filed->done 2874 s splits 2360 s + 514 s at the squash (82.1% / 17.9%).**
   Quoting the 514 s squash->done tail as "the wait" would understate this
   row's filed->LANDED span 5.6x (2874/514). The identity closes exactly:
   1078 + 1282 = 2360; 2360 + 514 = 2874 (E6-E8, Derived intervals). The
   squash stamp is git-provable here but relayed nowhere in the brief — only
   a git replay recovers the split.

5. **The payload wall freeze (05:05:23Z) is a session freeze, and this wave
   has no READY leg to hang it on — which is the point.** filed->wall 1078 s
   (37.5%) is everything up to the session freeze at its frozen HEAD
   (`studies/git20-wave259-landing-1212.md:49-50`, `:129`); wall->squash
   1282 s (44.6%) holds writing + checks + commits + READY. Wave259 could
   split filed->READY at the wall because its subject's READY second was
   soundly relayed; here the missing own READY second is exactly what the
   guard in lesson 1 would have caught at brief-filing time (E8).

6. **First-try is a bounded negative, not a clean run.** Exactly one commit
   names `t_261213044725155f66` and the brief chain names no FIX note, so
   there is no FIX round after READY (consistent with
   `superleader/land_gate.py:137` holding on a post-READY FIX). Hub-side
   notes are NIC (E2), so the honest grade is "FIX/BURST: none in evidence
   (git + relay)", never bare "first-try" (E10). The builder pointer
   `bee67f66…` is unresolvable in this clone (E9), as in both predecessor
   waves — post-landing verification runs on squash blob == HEAD blob (F1).

7. **Zero->refill re-measured at 192 s, the third stable reading.** done
   05:35:19Z -> OPEN=0 probes at +181 s and +345 s -> this fill22c row filed
   at +537 s (192 s after probe 2, against 191 s in wave259 and 194 s in
   wave255). The probe->filing leg is stable at ~190 s across three waves and
   is the queue metric the refill waves exist to move, independent of the
   2360 s pre-squash leg it replaces (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat. Ties
break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — guard the allocation READY join: relay each row's OWN READY second, and reject any relayed READY earlier than the row's filing decode.** Here 16/22 allocated READY seconds predate filing (git20: -3066 s, E4/E13) because predecessor-subject clocks were joined onto allocation rows; the guard is one stdlib decode + comparison at brief-filing time, and it converts this wave's fabricated 4900-6100 s face lags into the bounded form used here. Decidable and checkable today from the allocation table alone (F3). | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Relay the landed squash sha + stamp beside every done_at, and always split filed->LANDED at it.** Here the brief relays only done times; the 2360 s-to-squash + 514 s flip split exists only after a git replay of `6176dfe`. One clause per allocated seat makes the dominant leg visible without archaeology and stops the 514 s tail being quoted as the wait (F4). This is wave259's lesson 2, still unadopted in the fill22c brief. | 5 | 5 | 5 | 4 | 2 | **21** |
| 3 | **Report READY->done as a bound, never a face-value point, when the row's own READY second is unrelayed or fails the filing guard.** git20's honest figure is [514, 2874] s (READY between filing and squash); the face 5940 s is a predecessor artefact. Bounds keep the queue claim decidable without inventing a READY note the clone cannot see (F2). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Grade landings in the bounded form and price probe->refill separately.** "FIX/BURST: none in evidence (git + relay)" with carriers named, never bare "first-try" while hub notes are NIC (F6); and track probe2->filing (192 s here; 191 s wave259; 194 s wave255) as the zero-open queue metric, independent of lander speed (F7). | 4 | 5 | 5 | 4 | 2 | **20** |
| 5 | **Expect builder shas to be unresolvable post-landing; verify by squash blob == HEAD blob.** The payload's `bee67f66…` fails in this clone (E9), as both predecessor pointers did; the squash blob `2e9d1eef0019…` (E6) is the live pointer. Relay one full READY sha labelled content-commit vs branch-tip while the branch lives (F6). | 3 | 5 | 5 | 4 | 2 | **19** |

**Winner: lesson 1 first — guard the allocation READY join against the filing
decode.** The evidence is a pure records check, no hub access needed: decode
each allocation row id, subtract from its relayed READY second, and 16 of 22
legs come out negative (range -2199 s to -3134 s among the [fill23]/[fill25]
seats), while the 6 survivors cluster within 44 s on READY->done. One
comparison at brief-filing time therefore separates two clock populations
that the current brief blends into a single column — and every downstream
study in this wave (22 seats) inherits the blended column unless it re-derives
the guard itself, as this one does at E13. Cost is a few lines in the brief
generator; the tags needed for the split are already in the brief.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22c brief (cycle263 replacements): 22-seat allocation with row ids, done/READY seconds and [fill25]/[fill23]/[fill7e]/[fill10b] tags (git20 line: `t_261213044725155f66` done 05:35:19Z, SEEN+READY 03:56:19Z sha12 `bebf41659158` [fill23]); flips 05:34:45Z-05:37:33Z; probes 05:38:20Z + 05:41:04Z OPEN=0; scoped landed >=1264 | 2026-12-13 | data (0d) | E4, E7, E11, E12, E13, Wave position |
| S2 | Landing squash `6176dfeb572081a5efabcb9207ad224b8152f096` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit `--all --grep`, path log this clone) | 2026-12-13 | tool/git (0d) | E3, E6, E9, E10, F1, F4 |
| S3 | Subject artefact `studies/git20-wave259-landing-1212.md` (the file the subject row wrote; wall-freeze wording `:49-50` / `:129`, predecessor READY identity `:123` / `:145` / `:314`, builder READY line `:400`) | 2026-12-13 | tool (0d) | E4, E5, E8, F2, F5 |
| S4 | Predecessor form — `studies/git20-wave259-landing-1212.md` structure, tiers and its lesson 1/2, re-priced here as a filing guard and a bound | 2026-12-13 | method (0d) | structure, lessons 1-3 |
| S5 | Seat chain before it — `studies/git20-wave255-landing-1212.md` via S3/S4: session-freeze convention this file extends | 2026-12-13 | method (0d) | E8 tiering, F5 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:474` (404 BURST note), `:537-538` (SEEN then READY writers, READY sha `[:12]`) — re-read this session | 2026-12-13 | tool (0d) | E2, E4 |
| S7 | `superleader/land_gate.py:137` (hold on FIX after READY) — re-read this session | 2026-12-13 | tool (0d) | E10, F6 |
| S8 | `tools/study_freshness_check.py` — 60-day / 2-year age classes | 2026-12-13 | method (0d) | source classing, CHECK |
| S9 | stdlib `datetime` — leg decomposition, filing-decode guard, cohort span/median arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, E13, Wave position |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-13); S9 is proven math, named and excluded per
the brief. No number above rests on an invented timestamp; every hub second
not relayed by S1 is marked NIC, and every relayed READY second that fails
the filing guard is rejected by name (E4/E13), never silently dropped.

## Risks and what would refute this study

- If hub notes for `t_261213044725155f66` surface with a FIX after READY, F6's
  bounded negative falls and the row regrades as a FIX-round landing; the git
  half (one squash) would still hold, which is why the grade is stated in
  two carriers.
- If row-id decode does not encode filing time for the allocation rows, E13's
  guard weakens — but the decode is the family convention (wave259 filed
  stamps at `:119`/`:128` decode identically), git20's case is independently
  proven by the payload's own identity claim (E4), and a refutation would
  have to move 16 filings at once.
- If the brief's READY column was intended as predecessor-subject clocks for
  [fill23]/[fill25] seats (a labelling choice, not a join bug), lesson 1
  still stands as worded — relay each clock labelled by the row it belongs
  to — but F3's "16/22 defect" count would regrade as a labelling defect.
  Either way the face lags must not be pooled, which is the load-bearing claim.
- If a sibling wave263 squash stamp later contradicts its brief-tier done
  second by more than the flip tail (514 s here), the cohort done-span figures
  must be recomputed at tier M; git20's own legs are already git-anchored at
  the squash end.
- The wall-freeze leg (F5) rests on the payload's self-stated freeze at
  `studies/git20-wave259-landing-1212.md:49-50` / `:129`; if the builder's
  session in fact wrote the file before taking that freeze, the 1282 s leg
  would contain only checks/commits — the study states the bound (writing
  inside wall->squash as worded, per the family convention) rather than
  resolving it, and the lessons ask only for honest READY labelling.

## FILES

studies/git20-wave263-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave263-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave263-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213044725155f66 --oneline` (1 line); `git rev-parse 6176dfe:studies/git20-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git20-wave259-landing-1212.md`; `git merge-base --is-ancestor 6176dfe HEAD` (exit 0); `git cat-file -t bee67f665ce137118b46ef6fbb4ddbbb8b753fce` (fails in this clone, E9); `git status --porcelain` shows only this file added (plus the pre-existing harness `opencode.json` edit, never staged)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:51:07Z at HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave263-landing-1212.md
36
# >= 5 dated sources verified (count on pre-fill file state)

$ python3 tools/study_freshness_check.py studies/git20-wave263-landing-1212.md
studies/git20-wave263-landing-1212.md: dated=15 oldest=2026-12-13 reference=2026-12-13
# exit 0; dated count above is the pre-fill state (this inserted block adds dated lines, final-state re-run in READY)

$ git log --all --grep=t_261213044725155f66 --oneline
6176dfe SL-GOAL study git20-wave259-landing-1212 [fill25] (burst agent git20, row t_261213044725155f66)
# exactly one commit names the subject row -> no FIX round after READY (E10)

$ git rev-parse 6176dfe:studies/git20-wave259-landing-1212.md ; git rev-parse HEAD:studies/git20-wave259-landing-1212.md
2e9d1eef00195e7cbf3568c5767211f279f0fa6e
2e9d1eef00195e7cbf3568c5767211f279f0fa6e
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t bee67f665ce137118b46ef6fbb4ddbbb8b753fce -> fatal: could not get object info (exit 128, E9)

$ git status --porcelain
 M opencode.json
?? studies/git20-wave263-landing-1212.md
# only this studies file added by this row; opencode.json is the pre-existing harness edit, never staged

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 145.44s (0:02:25)
# exit 0, checker sub-agent run; this study adds one markdown file and changes no code
```

## READY

READY: branch `burst/t_2612130544165ae55a`; sha `59061856dd1f7c77484357dbb5071a8e7c404f21` — the commit
that first added this file alone. A second commit restates that sha with the
measured CHECK outputs above filled in. CHECK output: brief CHECK
37 >= 5 required; freshness exit 0 `dated=17` no STALE (final-state re-run;
the block above is the pre-fill run); full suite
5093 passed, 4 skipped, 312 xfailed (exit 0, checker sub-agent). Subject row `t_261213044725155f66`
landed sha `6176dfeb572081a5efabcb9207ad224b8152f096` (E6, blob-equal to HEAD).

## FILES

studies/git20-wave263-landing-1212.md (new — this file only). The `opencode.json`
modification is a pre-existing harness seat edit present before this row's first
edit, left uncommitted (never staged by this row).
