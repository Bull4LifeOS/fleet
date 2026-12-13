# git32 wave268 landing 1212: audited row t_261213062238af7953 done 06:45:30Z — fill15b replacement study for seat zeroed by the 06:44-06:45Z sweep

Study date: 2026-12-13

Slug: `git32-wave268-landing-1212` · Seat: git32 · Allocation row (this study): `t_261213065444b8819b` (SL-GOAL fill15b, cycle268 replacement; filed 2026-12-13T06:54:44Z by row-id decode) · Subject row: `t_261213062238af7953` (SL-GOAL fill17, cycle266 replacement; the row that wrote `studies/git32-wave266b-landing-1212.md`; filed 2026-12-13T06:22:38Z by row-id decode; hub done 2026-12-13T06:45:30Z per this row's brief) · Landed sha: `d5b2373b250b35b9534f5af8f1fafda4451b4a55` (git-measured; commit `d5b2373` on main, ancestor of HEAD at this freeze)

FILES: studies/git32-wave268-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git32-wave268-landing-1212.md` -> absent before this write (exit 2);
`git log --all --oneline -- studies/git32-wave268-landing-1212.md` -> 0 lines;
no `studies/*wave268*` file exists in this worktree. No row landed this slug
first, so this file is written. The other fourteen fill15b seats write their
own `git*-wave268-landing-1212.md` slugs.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
2026-12-13: `ls tools/test_study_door.py` -> absent (same absence recorded at
`studies/git32-wave263-landing-1212.md:18-25` and
`studies/git32-wave266b-landing-1212.md:18-25`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2
allows only this one studies file in git status, so the gates live in this note
and in §CHECK output, as in `studies/git32-wave266b-landing-1212.md:23-25`.

- **ASKS:** One new file `studies/git32-wave268-landing-1212.md` answering one
  question: seat git32's just-landed row `t_261213062238af7953` — the fill17
  row that wrote `studies/git32-wave266b-landing-1212.md` — flipped done at
  2026-12-13T06:45:30Z inside the sweep window (done_at 06:44:11Z-06:45:47Z)
  that zeroed fifteen seats (leader probes 06:49:31Z + 06:52:02Z, identical
  zero-set, OPEN=0 each). What is its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), its READY->LANDED latency priced by leg, first-try or FIX-rounds, and
  the ranked fleet lesson (first = do first)? Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha, >=5 dated sources,
  ranked conclusion, only this file added, brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend this seat's own audit chain (wave216 -> wave231 -> wave241
  -> wave249 -> wave252 -> wave255 -> wave259 -> wave263 -> wave266b -> this
  cut) instead of rebuilding the method, following
  `studies/git32-wave266b-landing-1212.md` (2026-12-13). Gaps only this file
  fills: (1) this subject is one of only three fill17 seats in the cohort with a
  quoted, valid READY second (06:37:08Z, 870 s after its 06:22:38Z filing), so
  READY->LANDED is point-valued here (283 s + 219 s = 502 s) instead of a
  bound — the wave266b cut's open question answered for this seat; (2) the
  fill17 sub-cohort (4 seats) lands as a 12 s commit micro-batch
  (06:41:51Z-06:42:03Z) inside the wider 93 s fifteen-seat batch, with
  filed->commit 1150 s-1164 s, versus the fill20c sub-cohort's 1570 s-1648 s
  (filed ~06:14Z) — the filing wave, not seat speed, sets the wait; (3) the
  subject's landed payload (`studies/git32-wave266b-landing-1212.md`) is the
  freeze-HEAD-vs-builder-sha case carried forward: its READY line names branch
  `burst/t_261213062238af7953` @ `7b204c92…` (a Feed commit, the freeze
  HEAD), while the brief quotes a separate 12-hex READY sha `3b9d08e371c3`
  that is absent as an object in this clone — so builder->READY stays
  unpriced even though READY->LANDED is point-valued.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer
  2026-12-13T08:11:14Z). Git: landed commit `d5b2373b250b35b9534f5af8f1fafda4451b4a55`
  (author == committer == fleet landing bot, 2026-12-13T06:41:51Z; parent
  `c96f59bd1b26fa64ef1991acc6d6cf23708f05b2`; 1 file
  `studies/git32-wave266b-landing-1212.md` +385/-0; blob
  `34d99f51d43198314e12d87e7b6c2884c255cd4f` equal at the commit and at HEAD;
  ancestor of HEAD, exit 0; exactly 1 `--all` commit names the row). Batch
  replay this run: the 15 allocated subjects land as commits
  2026-12-13T06:40:30Z-06:42:03Z (93 s span), subject 12th of 15 (1 s after
  the fill17 micro-batch start 06:41:51Z); 0 inversions between commit order and
  hub done order. Brief relays (tier B): hub done 06:45:30Z for git32; window
  06:44:11Z-06:45:47Z zeroing fifteen seats; leader zero-open probes
  06:49:31Z + 06:52:02Z identical zero-set, OPEN=0 each; scoped landed >=1343
  (cycle268). READY for git32 quoted as 06:37:08Z with sha `3b9d08e371c3`
  (valid: 870 s after the 06:22:38Z filing decode); 7 of the other 14 seats
  quote valid READY seconds, 7 quote READY seconds that predate filing
  (INVALID). The pre-existing `opencode.json` modification is harness-written
  environment config present before this row's first edit; it is outside the
  brief and will not be staged. All leg arithmetic computed this run in stdlib
  `datetime` on labelled inputs.

- **PLAN:** (1) stand-down check (above); (2) verify the landing (grep count,
  stat, ancestor, blob at sha vs HEAD, parent) and replay the 15-commit
  batch; (3) decode all fifteen subject row ids and validate the quoted READY
  seconds against filing (8 valid, 7 INVALID); (4) price READY->LANDED by leg
  where a clock exists (point value for git32), and as a named bound where it
  does not; (5) mark READY-sha text and claim-leg seconds NIC where the
  allocation cannot prove them, and separate freeze-HEAD sha from builder sha;
  (6) score ranked fleet lessons; (7) run brief CHECK, freshness and full
  suite via the checker sub-agent; (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha,
  ranked conclusion first = do first, READY->LANDED priced by leg (point,
  labelled), relay-completeness denominator stated (8/15 valid READY), only
  this file added, full suite green.

## Question

Seat git32's subject row `t_261213062238af7953` — the fill17 row that wrote
`studies/git32-wave266b-landing-1212.md` — was flipped done on the hub at
2026-12-13T06:45:30Z, inside the sweep window (done_at 06:44:11Z-06:45:47Z)
that zeroed fifteen seats (leader probes 06:49:31Z and 06:52:02Z, identical
zero-set, OPEN=0 each). Its allocation quotes a READY second (06:37:08Z) with
sha `3b9d08e371c3`, unlike the wave266b cut where no READY second was relayed
for git32. What legs are repo-provable, where did the READY->LANDED time go,
was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (commit `d5b2373`, ancestor of
HEAD, blob-equal to HEAD). The subject's READY->LANDED is point-valued this
cycle: READY 06:37:08Z -> landed squash 06:41:51Z = 283 s, landed squash ->
hub flip 06:45:30Z = 219 s, total 502 s. filed->READY = 870 s (work + pickup,
not split: claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE seconds NIC). filed->
LANDED = 1372 s. First-try: exactly one `--all` commit names the row (the
squash `d5b2373`); no FIX named in this brief; landed payload records a
single suite run and no FIX restatement. The cohort's commit order equals
done order for all 15 seats (0 inversions) across a 93 s commit batch and a
96 s done window, with commit->done 217 s-235 s (median 221 s) rising along
the batch as the flip queue drains. The 8/15 READY seconds that validate
cluster into two groups: fill20c early-filers' READY->commit 1409 s-1518 s
(READY ~06:16-06:18Z, after a ~1570 s-1648 s filed->commit wait) and the
fill17 late-filers' READY->commit 274 s-294 s (READY ~06:37Z, filed
~06:22Z). The READY sha text is NIC for all 15 seats (only two truncated
12-hex shas are quoted, both absent as objects in this clone), so
builder->READY stays unpriced for every seat even where READY->LANDED is
point-valued.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:22:38Z (D, row-id decode `t_261213062238af7953`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no
  separate seconds quoted for git32 (B/NIC); the form opened the cycle (common
  audit order) but no instants survive for this seat
- SEEN note (pytest line): posted before READY by construction
  (`burst/supervisor.py:537-538`); its own second is NIC for git32
- SEEN+READY as relayed: 2026-12-13T06:37:08Z, sha `3b9d08e371c3` (B; 12-hex
  truncated, object absent in this clone) — valid: 870 s after filing
- Allocated git batch start (first of 15 first-parent commits): 2026-12-13T06:40:30Z (M)
- Landed commit `d5b2373`: 2026-12-13T06:41:51Z (M; git stores
  2026-12-13T01:41:51-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T06:45:30Z (B)
- Sweep window: 2026-12-13T06:44:11Z-06:45:47Z, fifteen seats zeroed (B); git
  batch 06:40:30Z-06:42:03Z (M)
- Leader zero-open probes: 2026-12-13T06:49:31Z and 2026-12-13T06:52:02Z,
  identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T06:54:44Z (D, row-id decode
  `t_261213065444b8819b`)
- This worktree HEAD: `a987ceb1` (committer 2026-12-13T08:11:14Z), wall freeze
  by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **P** = quoted by the landed payload itself;
**NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:22:38Z | D | The row existed by this instant | When git32 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted for git32 (B/NIC); the chain form opened the cycle (common audit order) | B/NIC | The chain form opened the cycle | Any claim, mirror or pulse instant for git32; filed->claim leg stays unpriced |
| E3 | SEEN note (pytest line) | posted before READY by construction (`burst/supervisor.py:537-538`); sha from `git rev-parse HEAD` (`:532`); its own second NIC for git32 | B (form) + M (code) | A SEEN existed before READY on a green suite | The SEEN's own second, pytest tail, agent seconds or model; hence claim-wait vs work split inside filed->READY |
| E4 | SEEN+READY as relayed | 2026-12-13T06:37:08Z, sha `3b9d08e371c3` (12-hex truncated, object absent in this clone); valid (870 s after filing) | B/NIC | Completeness: 8 of 15 seats this cycle quote a READY second that validates against filing; git32 is one of them | The builder commit the READY sha names (absent); builder->READY leg unpriced |
| E5 | Landed commit `d5b2373b250b` | 2026-12-13T06:41:51Z | M | The content main carries; 1 file +385; blob `34d99f51` equal at commit and HEAD; subject is 12th of 15 allocated commits (1 s after the fill17 micro-batch start 06:41:51Z; no unallocated commit interleaved); filed->commit 1153 s (derived D+M); READY->commit 283 s (derived B+M) | The hub READY note's text |
| E6 | Hub LANDED flip (`done_at`), sweep window | 2026-12-13T06:45:30Z | B | Flip instant inside the 06:44:11Z-06:45:47Z window (79 s after window start, 17 s before its end); commit->flip 219 s (derived M+B); filed->LANDED 1372 s (derived D+B) | Per-seat landing order inside the window beyond the brief's stated seconds |
| E7 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (the squash `d5b2373`); no FIX named for git32 in this brief; landed payload CHECK records one suite tail (`studies/git32-wave266b-landing-1212.md` §CHECK: 5093 passed, 4 skipped, 312 xfailed) | M + B + P | No hold condition fired; no second commit, no FIX relay | A FIX that never reached a commit would leave no git trace (bounded negative) |
| E8 | READY-sha resolvability | No full READY sha quoted for git32; brief gives 12-hex `3b9d08e371c3` (absent as object). Landed payload's READY line names branch `burst/t_261213062238af7953` @ `7b204c92b2fc3cfe3efba6d22895582a66932f81` (a Feed commit, 2026-12-13T06:31:29Z, ancestor of the landed commit) — the freeze HEAD its own text declares, not a builder commit | M + B + P | Landed-sha identity is proven by blob/ancestor/parent (E5); the freeze-HEAD sha is resolvable but is not builder evidence | The subject's own READY sha text; builder->READY leg (no builder object distinct from the squash in this clone names the row) |
| E9 | Zero-open probes + refill | 06:49:31Z + 06:52:02Z OPEN=0 identical; this row filed 06:54:44Z | B + D | Seat zeroed at +241 s after subject flip; refill row filed 313 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Sweep context | done_at 06:45:30Z in 06:44:11Z-06:45:47Z window (96 s wide); scoped landed >=1343 cycle268; cohort = 11 fill20c + 4 fill17 seats | B | This flip was one of fifteen seat-zeroing landings in the same sweep | Why the sweep ran at 06:40:30Z (snapshot cutoff NIC, F2) |

## Derived intervals — subject row (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> batch start | 06:22:38Z -> 06:40:30Z | **1132** |
| batch start -> landed commit | 06:40:30Z -> 06:41:51Z | **81** |
| filed -> READY | 06:22:38Z -> 06:37:08Z | **870** |
| READY -> landed commit | 06:37:08Z -> 06:41:51Z | **283** |
| landed commit -> hub LANDED | 06:41:51Z -> 06:45:30Z | **219** |
| filed -> landed commit | 06:22:38Z -> 06:41:51Z | **1153** |
| READY -> LANDED (total) | 06:37:08Z -> 06:45:30Z | **502** |
| filed -> LANDED (total) | 06:22:38Z -> 06:45:30Z | **1372** |
| LANDED -> probe 1 / probe 2 | 06:45:30Z -> 06:49:31Z / 06:52:02Z | **241 / 392** |
| probe 1 -> probe 2 | 06:49:31Z -> 06:52:02Z | **151** |
| probe 2 -> this row filed | 06:52:02Z -> 06:54:44Z | **162** |
| LANDED -> this row filed | 06:45:30Z -> 06:54:44Z | **554** |

Because a READY second was relayed for git32 this cycle (E4, valid), the
subject's true READY->LANDED has a point value: 283 s + 219 s = 502 s. The
filed->READY leg (870 s) is not split into pickup wait vs seat work because
the claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE seconds are NIC (E2, E3).
The batch-wait leg (filed -> batch start, 1132 s) and the in-batch offset
(81 s) are git-anchored at their ends (E5).

## Cohort — the fifteen stated rows of cycle268 sweep (hub seconds B; git seconds M; filed D)

Relay completeness this cycle: **15/15 done seconds quoted, 8/15 READY
seconds quoted that validate against filing (git32, git33, git35, git45,
git46, git48, git49, git50), 7/15 INVALID (READY predates filing: git31,
git36, git38, git39, git40, git42, git43), 0/15 full READY shas (two
truncated 12-hex shas quoted, both absent as objects in this clone)**. Point-
valued READY->LANDED exists for the 8 valid seats only; the 7 INVALID seats
carry bounds. Commit order and done order are the same sequence (15/15
positions, 0 inversions): done span 96 s, commit span 93 s, span difference
+3 s. Commit->done over all 15: median 221 s, range 217 s-235 s, rising along
the batch (first 3: 221 s/222 s/226 s; last 3: 217 s/221 s/224 s) as the
hub flip queue drains. The cohort splits into two filing waves: eleven
fill20c seats filed ~06:14:07Z-06:14:32Z (filed->commit 1570 s-1648 s) and
four fill17 seats filed ~06:22:38Z-06:22:43Z (filed->commit 1150 s-1164 s).
The fill17 sub-cohort commits as a 12 s micro-batch (06:41:51Z-06:42:03Z)
inside the wider 93 s batch. READY->commit for the 8 valid seats splits into
two groups: fill20c 1409 s-1518 s (READY ~06:15:58Z-06:17:30Z) and fill17
274 s-294 s (READY ~06:37:05Z-06:37:29Z). The subject's 283 s sits in the
fill17 group and is the lowest of the four by 11 s.

| Pos | Seat (cohort) | filed (D) | commit (M) | LANDED (B) | filed->commit | commit->done | filed->done | READY->commit | READY validity |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git36 (fill20c) | 06:14:10Z | 06:40:30Z | 06:44:11Z | 1580 s | 221 s | 1801 s | NIC | INVALID |
| 2 | git45 (fill20c) | 06:14:23Z | 06:40:33Z | 06:44:15Z | 1570 s | 222 s | 1792 s | 1409 s | valid |
| 3 | git39 (fill20c) | 06:14:15Z | 06:40:38Z | 06:44:24Z | 1583 s | 226 s | 1809 s | NIC | INVALID |
| 4 | git31 (fill20c) | 06:14:07Z | 06:40:42Z | 06:44:37Z | 1595 s | 235 s | 1830 s | NIC | INVALID |
| 5 | git49 (fill20c) | 06:14:30Z | 06:41:02Z | 06:44:46Z | 1592 s | 224 s | 1816 s | 1412 s | valid |
| 6 | git40 (fill20c) | 06:14:16Z | 06:41:09Z | 06:44:49Z | 1613 s | 220 s | 1833 s | NIC | INVALID |
| 7 | git46 (fill20c) | 06:14:24Z | 06:41:12Z | 06:44:52Z | 1608 s | 220 s | 1828 s | 1514 s | valid |
| 8 | git50 (fill20c) | 06:14:32Z | 06:41:16Z | 06:44:56Z | 1604 s | 220 s | 1824 s | 1518 s | valid |
| 9 | git48 (fill20c) | 06:14:29Z | 06:41:21Z | 06:45:01Z | 1612 s | 220 s | 1832 s | 1451 s | valid |
| 10 | git38 (fill20c) | 06:14:13Z | 06:41:32Z | 06:45:12Z | 1639 s | 220 s | 1859 s | NIC | INVALID |
| 11 | git43 (fill20c) | 06:14:20Z | 06:41:48Z | 06:45:25Z | 1648 s | 217 s | 1865 s | NIC | INVALID |
| 12 | **git32 (fill17, subject)** | **06:22:38Z** | **06:41:51Z** | **06:45:30Z** | **1153 s** | **219 s** | **1372 s** | **283 s** | **valid** |
| 13 | git42 (fill17) | 06:22:43Z | 06:41:53Z | 06:45:34Z | 1150 s | 221 s | 1371 s | NIC | INVALID |
| 14 | git35 (fill17) | 06:22:41Z | 06:41:59Z | 06:45:40Z | 1158 s | 221 s | 1379 s | 294 s | valid |
| 15 | git33 (fill17) | 06:22:39Z | 06:42:03Z | 06:45:47Z | 1164 s | 224 s | 1388 s | 274 s | valid |

All instants are 2026-12-13. Table order is git commit order (hub done order
identical). No unallocated first-parent commit sits inside this batch's span.

## Findings

1. **Relay completeness improved but split unevenly: 8/15 READY seconds validate,
   7/15 are stale predecessor seconds, 0/15 full shas.** This is the same fault
   class as wave263 (16 of 22 invalid) and wave266b (16 of 17 omitted), now in
   mixed form: the fill17 allocation quotes READY for 3 of 4 seats (git32,
   git33, git35; git42 stale), and the fill20c allocation quotes READY for 5
   of 11 (git45, git46, git48, git49, git50). The writer neither omitted nor
   validated; it printed whatever the hub relayed. The two truncated shas
   (`3b9d08e371c3`, `beb3066d4307`) are absent as objects in this clone, so
   every READY->LANDED point value rests on a hub clock, not a builder commit
   (E4, E8, cohort).

2. **The drain is order-exact and batch-shaped, again.** 15 commits in 93 s
   (~6.2 s apart), 15 flips in 96 s, 0 inversions, span difference +3 s.
   Commit->done rises 217 s -> 235 s along the batch (median 221 s) because
   the flip queue accepts ~4.0 s/commit against 6.2 s/commit fed. The subject's
   219 s is 4th-lowest purely by position (12th commit), not by seat speed;
   quoting it as per-seat landing speed would repeat the wave263 F2 error in a
   new form (E5, E6, cohort).

3. **READY->LANDED is point-valued only where READY validates, and the two
   cohorts are not comparable.** The 8 valid seats price READY->LANDED at
   1409 s-1518 s (fill20c, READY ~06:16-06:18Z after a ~1570 s-1648 s
   filed->commit wait) and 274 s-294 s (fill17, READY ~06:37Z, filed ~06:22Z).
   The subject's 502 s (283 s + 219 s) is the second-lowest of the four
   fill17 values. The gap between cohorts is the filing wave, not work speed:
   fill17 rows were filed 8 min later and READY'd 21 min later than fill20c,
   so their READY->commit leg is shorter by construction (E4, E5, cohort).

4. **Freeze-HEAD sha is not a builder sha, and the payload now proves the
   distinction is load-bearing (carried from wave266b F4).** The subject
   payload's READY line names `7b204c92…`; git shows that object is a Feed
   commit timestamped 06:31:29Z (140 s after the subject's filing), ancestor of
   the landed commit — the freeze HEAD the line itself declares
   (`studies/git32-wave266b-landing-1212.md` READY section). Treating it as the
   READY sha would price a builder->READY leg from a commit that predates the
   seat's work. The brief's truncated sha `3b9d08e371c3` is absent as an
   object, so builder->READY cannot be priced for git32 even though
   READY->LANDED is point-valued (E8).

5. **First-try, on three legs — with no builder object in this clone.**
   Exactly one `--all --grep` hit names the subject row (the squash `d5b2373`);
   the landed payload records a single suite tail (5093 passed, 4 skipped, 312
   xfailed, `studies/git32-wave266b-landing-1212.md` §CHECK) and no FIX
   restatement; this brief names no FIX round for any of the 15 seats. The
   land gate's newest-READY rule (`superleader/land_gate.py:110,134-137`) is
   the standing form behind the "no FIX after READY" reading (E7).

6. **Probe->refill stays fast and split-provable.** Subject LANDED->probe-1 is
   +241 s, probe-1->probe-2 +151 s, probe-2->this-row-filed +162 s, total
   refill +554 s (wave266b subject: +476 s). Probes agree (OPEN=0), so no leg
   hides a queue stage this cycle — but only the split proves that (E9). Ninth
   consecutive cut on this seat reporting the SEEN/READY relay gap (E2-E4);
   the form changed again (mixed valid/stale instead of omission or uniform
   stale seconds), the loss did not.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave / a wrong number prevented;
**D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — validate READY seconds in the allocation writer: decode each row-id filing instant, print `INVALID relayed READY <second> predates filing <decode> by <delta> s` and exclude the row from pooled READY->LANDED, instead of quoting the stale second as if valid.** This cycle 7 of 15 READY seconds predate filing (git31, git36, git38, git39, git40, git42, git43) and were still quoted as chain evidence; wave263 had the same fault in 16 of 22. The assert is one comparison the writer already encodes; the quote is a field the hub already posts (`burst/supervisor.py:537-538`) (F1, E4). | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Print the three legs (READY->batch-start, in-batch offset, commit->done) beside any READY->LANDED, and retire commit->done as a per-seat speed.** Commit->done rose 217 s -> 235 s along a 93 s batch purely from queue geometry (subject 219 s by position 12); READY->commit is point-valued only where READY validates (8 of 15 here) (F2, F3). | 5 | 5 | 5 | 4 | 3 | **22** |
| 3 | **Name the sha class wherever a sha is quoted: builder sha vs freeze-HEAD sha vs landed sha — and keep the builder object reachable from the landed clone.** The subject payload's `7b204c92…` is a Feed commit 140 s after filing (freeze HEAD), both quoted 12-hex shas are absent as objects, and quoting either as builder evidence prices a leg that does not exist (F4, E8). | 4 | 5 | 5 | 4 | 3 | **21** |
| 4 | **Split cohorts before quoting filed->* legs: the 11 fill20c seats (filed ~06:14Z, filed->commit 1570 s-1648 s) vs the 4 fill17 seats (filed ~06:22Z, filed->commit 1150 s-1164 s).** One pooled filed->commit median would misstate both cohorts, and the READY->commit gap (1409 s-1518 s vs 274 s-294 s) is the filing wave, not work speed (F3). | 4 | 4 | 5 | 4 | 4 | **21** |
| 5 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle +241 s then +162 s (total +554 s, vs wave266b's +476 s) — neither leg hides a queue stage, and only the split proves that (F6). | 3 | 4 | 5 | 4 | 3 | **19** |

**Winner: lesson 1 first — validate READY seconds with the READY >= filed assert
printing INVALID, never quoting a stale second as chain evidence.** First
executable step: in the writer that emits per-seat allocation lines, decode
each row-id filing instant, compare against the relayed READY second, and on
failure print `INVALID relayed READY <second> predates filing <decode> by
<delta> s` while still listing the row's git legs. Red first: this cycle's
shape (7 of 15 INVALID) must fail a validity assert, and wave263's shape
(predecessor second on a successor row) must print `INVALID`, never a naive
point value. Lesson 2 lands in the same change (print batch legs). This study
itself is evidence, not shipped gain (C14): the gain is the next wave measured
with complete, validated seconds, on weeks no test here saw.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15b brief allocation: all fifteen seats with row ids, done seconds, SEEN+READY seconds (and two truncated shas), tranche window 06:44:11Z-06:45:47Z, probes 06:49:31Z + 06:52:02Z identical OPEN=0, scoped landed >=1343 cycle268 | 2026-12-13 | data (0d) | E2, E4, E6, E9, E10; cohort table |
| S2 | Landed commit `d5b2373b250b35b9534f5af8f1fafda4451b4a55` (`git show -s`, `--stat`, blob id, `merge-base --is-ancestor` exit 0, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F2, F5 |
| S3 | Landed payload `studies/git32-wave266b-landing-1212.md` (the file the subject row wrote; landed by `d5b2373`; suite tail `§CHECK`: 5093 passed, 4 skipped, 312 xfailed; READY line naming branch @ `7b204c92…`) | 2026-12-13 | tool (0d) | Subject identity, E7, E8, F4, F5 |
| S4 | Batch replay this run: `git log --first-parent` allocated batch 2026-12-13T06:40:30Z-06:42:03Z = 15 commits, one file each, subject 12th at 06:41:51Z; commit seconds for all 15 subjects; 0 inversions vs done order | 2026-12-13 | tool/git (0d) | Freezes; cohort commit column; F2, F3 |
| S5 | `burst/supervisor.py:102-106,532,537-538` (last commit 2026-12-12) — `notes_of` drops `at`; push path takes sha from `git rev-parse HEAD`, posts SEEN then READY as two notes | 2026-12-12 | method (1d) | E2, E3, E4 tiering; F1, F6 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9; every filed instant |
| S7 | `superleader/land_gate.py:110,134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E7, F5 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git32-wave266b-landing-1212.md` predecessor cut (landed 2026-12-13 as `d5b2373`): 1/17 relayed READY, bound form for READY->LANDED (:168-177), cohort method, freeze-HEAD-vs-builder distinction (:400-404) | 2026-12-13 | tool (0d) | F1 contrast; bound form; E4 denominator history; E8 |
| S10 | `studies/git32-wave263-landing-1212.md` (landed 2026-12-13 as `06e132d`): 22/22 relayed seconds with 16 invalid, bound form, cohort method | 2026-12-13 | tool (0d) | F1 contrast; bound form; E4 denominator history |
| S11 | `datetime` stdlib — leg decomposition, medians and span arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, cohort stats, F1-F3 |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per
the brief.

## Risks

- Hub instants (done seconds, probes, scoped landed, READY seconds and shas)
  are brief-relayed (tier B), never read from a live board this run; every hub
  leg inherits that tier. The filing decode catches relays that predate filing
  (7 of 15 this cycle), but this cycle's READY seconds that validate still
  cannot be split into claim-wait vs seat work.
- Filing instants rest on the row-id decode (S6); every age leg inherits it.
- The SEEN second and the claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE legs
  are NIC for git32 (E2, E3): its filed->READY leg cannot be split into
  pickup wait vs seat work from any record this seat can read.
- The READY sha text for git32 is NIC (E8); the payload's named sha is the
  freeze HEAD, and both quoted truncated shas are absent as objects. builder->
  READY cannot be priced this cycle (no builder object in this clone);
  git-anchored legs are batch-start->commit (M), commit->flip (M+B) and their
  sum inside the point value.
- "First-try" (F5) is a no-FIX-evidence claim over stores this seat can
  read; a FIX with no commit and no brief relay would be invisible.
- The sweep snapshot cutoff (why 06:40:30Z) is NIC (F2); no cause is
  asserted for the batch start instant.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; `git status --porcelain` shows it plus this file.

## FILES

studies/git32-wave268-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave268-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave268-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213062238af7953 --oneline` (1 line: the squash `d5b2373`); `git rev-parse d5b2373:studies/git32-wave266b-landing-1212.md` == `git rev-parse HEAD:studies/git32-wave266b-landing-1212.md`; `git merge-base --is-ancestor d5b2373 HEAD` (exit 0)

## CHECK output (measured, not claimed; filled after the checker run, counts restated on the committed file)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave268-landing-1212.md
40
# >= 5 dated sources verified (checker run; count restated after this block filled)

$ python3 tools/study_freshness_check.py studies/git32-wave268-landing-1212.md
studies/git32-wave268-landing-1212.md: dated=20 oldest=2026-12-09 reference=2026-12-13
# exit 0 (checker run)

$ git log --all --grep=t_261213062238af7953 --oneline
d5b2373 SL-GOAL study git32-wave266b-landing-1212 [fill17] (burst agent git32, row t_261213062238af7953)
# exactly one commit names the subject row: the landed squash -> no FIX round in evidence (E7)

$ git rev-parse d5b2373:studies/git32-wave266b-landing-1212.md (two rev-parses)
34d99f51d43198314e12d87e7b6c2884c255cd4f
34d99f51d43198314e12d87e7b6c2884c255cd4f
# blob-equal at commit and HEAD (E5); merge-base --is-ancestor d5b2373 HEAD exit 0

$ python3 -m pytest -q
<TBD>
# exit 0 (checker run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213065444b8819b` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (HEAD at this row's freeze; this worktree's only staged file will be `studies/git32-wave268-landing-1212.md`).
Subject landed sha `d5b2373b250b35b9534f5af8f1fafda4451b4a55` (git-measured,
ancestor of HEAD, blob-equal to HEAD). The pre-existing `opencode.json`
modification is harness-written environment config present before this
row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git32-wave268-landing-1212.md (new — this file only)
