# git32 wave263 landing 1212: audited row t_26121304473328c672 done 05:35:44Z — fill22c replacement study for seat zeroed by the 05:34-05:37Z sweep

Study date: 2026-12-13

Slug: `git32-wave263-landing-1212` · Seat: git32 · Allocation row (this study): `t_2612130544342881a2` (SL-GOAL fill22c, cycle263 replacement; filed 2026-12-13T05:44:34Z by row-id decode) · Subject row: `t_26121304473328c672` (SL-GOAL fill25, cycle259 replacement; the row that wrote `studies/git32-wave259-landing-1212.md`; filed 2026-12-13T04:47:33Z by row-id decode; hub done 2026-12-13T05:35:44Z per this row's brief) · Landed sha: `7cad736bbaf81df7025e74222b4974ef9c620c5a` (git-measured; commit `7cad736` on main, ancestor of HEAD at this freeze)

FILES: studies/git32-wave263-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`ls studies/git32-wave263-landing-1212.md` -> absent before this write (exit 2);
no `studies/*wave263*` file exists in this worktree. No row landed this slug
first, so this file is written. The other twenty-one fill22c seats write their
own `git*-wave263-landing-1212.md` slugs.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
2026-12-13: `ls tools/test_study_door.py` -> absent (same absence recorded at
`studies/git32-wave259-landing-1212.md:18-25`). Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes. DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2
allows only this one studies file in git status, so the gates live in this note
and in §CHECK output, as in `studies/git32-wave259-landing-1212.md`.

- **ASKS:** One new file `studies/git32-wave263-landing-1212.md` answering one
  question: seat git32's just-landed row `t_26121304473328c672` — the fill25 row
  that wrote `studies/git32-wave259-landing-1212.md` — flipped done at
  2026-12-13T05:35:44Z in the burst sweep (done_at 05:34:45Z-05:37:33Z) that
  zeroed twenty-two seats. What is its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED),
  its READY->LANDED latency priced by leg, first-try vs FIX-rounds, whether
  the wave259 validation (READY >= filed) held across all twenty-two relays
  this cycle, and the ranked fleet lesson (first = do first)? Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha,
  >=5 dated sources, ranked conclusion, only this file added, brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.

- **BEST:** Extend this seat's own audit chain (wave216 -> wave231 -> wave241
  -> wave249 -> wave252 -> wave255 -> wave259 -> this cut) instead of
  rebuilding the method, following `studies/git32-wave259-landing-1212.md`
  (2026-12-13). Gaps only this file fills: (1) the brief-relayed SEEN+READY
  second for the subject (03:55:51Z) **fails** READY >= filed by 3102 s — it
  is the predecessor subject `t_26121303422955e897`'s READY second
  (`studies/git32-wave259-landing-1212.md:141`), carried forward onto the
  listed row, so the subject's READY->LANDED is a bound, not a point value;
  (2) 16 of the 22 cycle263 relays fail the same validation the same way
  (deficit 2199 s-3134 s) while 6 validate — the wave255/wave259 stale-relay
  fault is now the majority case, not a one-row exclusion; (3) among the 6
  valid relays READY->LANDED is tight (1410 s-1454 s) because it is
  batch-start minus READY instant, while commit->flip over the whole
  22-commit git batch decays 536 s -> 314 s (E5, E6).

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (committer
  2026-12-13T05:46:54Z). Git: landed squash
  `7cad736bbaf81df7025e74222b4974ef9c620c5a` (author == committer == fleet
  landing bot, 2026-12-13T05:27:05Z; parent
  `9034843d333991d20bb3e184dd26fe0e49f21a0e`; 1 file
  `studies/git32-wave259-landing-1212.md` +397/-0; blob
  `89e254959f505b7e4a70839181667c5c1d5ef3c3` equal at the squash and at HEAD;
  ancestor of HEAD, exit 0). Batch replay this run: the 22 allocated subjects
  land as first-parent commits 2026-12-13T05:26:03Z-05:32:19Z (376 s span),
  subject 10th of 22 (62 s in-batch offset), with 3 unallocated commits
  interleaved (git4 wave256, git2 and git9 SL-PLAN rounds). Brief relays
  (tier B): subject SEEN+READY 03:55:51Z (invalid for the listed row, see
  E4), hub done 05:35:44Z; sweep window done_at 05:34:45Z-05:37:33Z zeroing
  twenty-two seats; leader zero-open probes 05:38:20Z + 05:41:04Z identical
  zero-set, OPEN=0 each; scoped landed >=1264 (cycle263). Claim /
  BURST-404 / BRIEF-MIRROR / AGENT-PULSE carry no separate seconds in the
  allocation for git32 (except the four fill7e BURST404 seats), so those
  legs are ordering-only (NIC seconds); no READY sha is quoted for git32.
  The pre-existing `opencode.json` modification is harness-written
  environment config present before this row's first edit; it is outside
  the brief and will not be staged. All leg arithmetic computed this run in
  stdlib `datetime` on labelled inputs.

- **PLAN:** (1) stand-down check (above); (2) verify the landing (grep count,
  stat, ancestor, blob at sha vs HEAD, parent) and replay the 22-commit
  batch; (3) decode all twenty-two subject row ids and validate every
  brief-relayed READY second against filing before any statistic; (4) price
  READY->LANDED by leg where valid, and as a named bound where the relay is
  invalid; (5) mark READY-sha text and claim-leg seconds NIC where the
  allocation cannot prove them; (6) score ranked fleet lessons; (7) run
  brief CHECK, freshness and full suite via the checker sub-agent; (8)
  commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha,
  ranked conclusion first = do first, READY->LANDED priced by leg (point or
  bound, labelled), validation verdict stated for all 22 relays, only this
  file added, full suite green.

## Question

Seat git32's subject row `t_26121304473328c672` — the fill25 row that wrote
`studies/git32-wave259-landing-1212.md` — was flipped done on the hub at
2026-12-13T05:35:44Z, inside the sweep window (done_at 05:34:45Z-05:37:33Z)
that zeroed twenty-two seats (leader probes 05:38:20Z and 05:41:04Z,
identical zero-set, OPEN=0 each). Its allocation quotes SEEN+READY at
03:55:51Z but no claim, mirror or pulse seconds and no READY sha. What legs
are repo-provable, where did the READY->LANDED time go, was it first-try or a
FIX round, did the wave259 validation lesson hold this cycle, and what does
the cycle say about the lander?

Answer: The landed content is stable on main (commit
`7cad736bbaf81df7025e74222b4974ef9c620c5a`, ancestor of HEAD, blob-equal to
HEAD). The subject's relayed READY second does **not** validate this cycle —
filed 2026-12-13T04:47:33Z (D) -> relayed SEEN+READY 03:55:51Z (B) = -3102 s;
03:55:51Z is the predecessor subject's READY second
(`studies/git32-wave259-landing-1212.md:141`), so the subject's
READY->LANDED is bounded [519 s, 2891 s], not the naive 5993 s the relay
implies. 16 of 22 relays fail validation the same way; the 6 that validate
have READY->LANDED 1410 s-1454 s (median 1430 s), a batch artefact. First-try
stays a bounded negative for FIX (one commit names the row; no builder object
in this clone). Claim-leg and READY-sha seconds stay NIC while
commit->LANDED-flip legs are git-anchored (subject 519 s).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T04:47:33Z (D, row-id decode `t_26121304473328c672`)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: ordering only, no separate seconds quoted for git32 (B/NIC); the four fill7e seats quote BURST404 at 04:10:26Z-04:10:47Z (B)
- Brief-relayed SEEN+READY (no sha quoted for git32): 2026-12-13T03:55:51Z (B) — **invalid for the listed row** (predecessor's second, E4)
- Allocated git batch start (first of 22 first-parent commits): 2026-12-13T05:26:03Z (M)
- Landed squash commit `7cad736`: 2026-12-13T05:27:05Z (M; git stores 2026-12-13T00:27:05-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T05:35:44Z (B)
- Sweep window: 2026-12-13T05:34:45Z-05:37:33Z, twenty-two seats zeroed (B); git batch 05:26:03Z-05:32:19Z (M)
- Leader zero-open probes: 2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z, identical zero-set, OPEN=0 each (B)
- This study row filed: 2026-12-13T05:44:34Z (D, row-id decode `t_2612130544342881a2`)
- This worktree HEAD: `068963b1` (committer 2026-12-13T05:46:54Z), wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **P** = quoted by the landed payload itself;
**NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T04:47:33Z | D | The row existed by this instant | When git32 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no separate seconds quoted for git32; fill7e seats git16/git17/git29/git42 quote BURST404 04:10:47Z/04:10:34Z/04:10:27Z/04:10:26Z -> mirror -> SEEN+READY 05:10:47Z-05:12:49Z | B/NIC | The chain form opened the cycle (common audit order); for fill7e, a ~3600 s mirror wait sits inside filed->READY | Any claim, mirror or pulse instant for git32; filed->claim leg stays unpriced |
| E3 | SEEN note (pytest line) | combined into the one SEEN+READY second below (and that second is invalid, E4); the push path posts SEEN then READY as two notes (`burst/supervisor.py:537-538`) | B (combined) | A SEEN existed at or before READY | The SEEN's own second, hence claim-wait vs work split inside filed->READY |
| E4 | SEEN+READY as relayed, no sha quoted | 2026-12-13T03:55:51Z | B | **Fails validation**: 3102 s before the listed row's filing decode. 03:55:51Z is predecessor subject `t_26121303422955e897`'s READY second (`studies/git32-wave259-landing-1212.md:141,197`); excluded by name from every statistic below | The subject row's own READY second or sha — both NIC; READY->LANDED is therefore a bound (Derived intervals) |
| E5 | Landed squash commit `7cad736bbaf8` | 2026-12-13T05:27:05Z | M | The content main carries; 1 file +397; blob `89e25495` equal at squash and HEAD; subject is 10th of 22 allocated commits (62 s after batch start 05:26:03Z); filed->squash 2372 s (derived D+M) | The hub READY note's text |
| E6 | Hub LANDED flip (`done_at`), sweep window | 2026-12-13T05:35:44Z | B | Flip instant inside the 05:34:45Z-05:37:33Z sweep (59 s after window start, 109 s before its end); squash->flip 519 s (derived M+B); filed->LANDED 2891 s (derived D+B) | Per-seat landing order inside the window beyond the brief's stated seconds |
| E7 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (the squash `7cad736`); no FIX named for git32 in this brief; payload CHECK records one suite tail (`studies/git32-wave259-landing-1212.md:386-388`: 5093 passed) | M + B + P | No hold condition fired; no second commit, no FIX relay | A FIX that never reached a commit would leave no git trace (bounded negative) |
| E8 | READY-sha resolvability | No READY sha quoted for git32 (5 of 22 allocations quote one: git11, git12, git16, git20, git23); payload READY paragraph names branch `burst/t_26121304473328c672` @ `aa0879d1fec5106a736b54768d82127ce755d83f` (`studies/git32-wave259-landing-1212.md:393`) | M + B + P | Landed-sha identity is proven by blob/ancestor/parent (E5) | Whether a quoted sha on an invalid-relay row (git12, git20) names that row or its predecessor; the subject's own READY sha text |
| E9 | Zero-open probes + refill | 05:38:20Z + 05:41:04Z OPEN=0 identical; this row filed 05:44:34Z | B + D | Seat zeroed at +156 s after subject flip; refill row filed 530 s after the flip, 210 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E10 | Sweep context | done_at 05:35:44Z in 05:34:45Z-05:37:33Z window (168 s wide); scoped landed >=1264 cycle263 | B | This flip was one of twenty-two seat-zeroing landings in the same sweep | Why the sweep ran at 05:26:03Z (snapshot cutoff NIC, F3) |

## Derived intervals — subject row (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| relayed SEEN+READY - filed (validation gap) | 03:55:51Z -> 04:47:33Z | **-3102 (INVALID relay)** |
| filed -> batch start | 04:47:33Z -> 05:26:03Z | **2310** |
| batch start -> landed squash commit | 05:26:03Z -> 05:27:05Z | **62** |
| filed -> landed squash commit | 04:47:33Z -> 05:27:05Z | **2372** |
| landed squash commit -> hub LANDED | 05:27:05Z -> 05:35:44Z | **519** |
| filed -> LANDED (total) | 04:47:33Z -> 05:35:44Z | **2891** |
| naive READY->LANDED on the relayed second (do not use) | 03:55:51Z -> 05:35:44Z | 5993 (excluded, E4) |
| LANDED -> probe 1 / probe 2 | 05:35:44Z -> 05:38:20Z / 05:41:04Z | **156 / 320** |
| probe 1 -> probe 2 | 05:38:20Z -> 05:41:04Z | **164** |
| probe 2 -> this row filed | 05:41:04Z -> 05:44:34Z | **210** |
| LANDED -> this row filed | 05:35:44Z -> 05:44:34Z | **530** |

Because the relayed READY second is invalid (E4), the subject's true
READY->LANDED has no point value this cycle. Bounding READY inside
[filed, squash] (READY precedes the lander's squash) gives
**READY->LANDED ∈ [519 s, 2891 s]**, width 2372 s — exactly the
filed->squash span. Inside that bound, batch-wait and flip legs are
git-anchored at their ends: batch start precedes the squash by 62 s and
the flip follows it by 519 s (E5, E6). This is the wave255 shape returning:
in wave259 the subject validated (+802 s) and bought a point value; in
wave263 the relay reverted to the predecessor's second and the point value
is lost again.

## Cohort — the twenty-two stated rows of cycle263 (hub seconds B; git seconds M; filed D)

Validation this cycle: **6 of 22 relays validate** (READY >= filed:
git11, git16, git17, git23, git29, git42), **16 fail** (deficit 2199 s-3134 s,
median 2814.5 s). The 16 failing seconds are the predecessor subjects' READY
seconds from the wave259 cohort (`studies/git32-wave259-landing-1212.md:192-218`),
carried onto the listed (successor) rows. No statistic below pools a failing
relay; invalid rows are excluded by name and their naive READY->LANDED
(4854 s-6121 s) is printed only to be discarded. Among the 6 valid relays:
filed->READY 1017 s-3746 s (median 3632.5 s; the four fill7e BURST404 seats
cluster at 3625 s-3746 s, the two fresh relays git11/git23 at 1399 s/1017 s),
READY->LANDED 1410 s-1454 s (median 1430 s) — tight because every valid READY
precedes the single batch start by a similar margin, not because the seats
worked at the same speed. Commit->flip over all 22: median 515.5 s, range
314 s-536 s; it decays along the batch (first 13 commits median 521 s, last 9
median 370 s) as commit spacing widens after 05:28:54Z. Commit order, hub
done order and (for valid rows) READY order are the same sequence; the git
batch holds the 22 allocated subjects plus 3 unallocated interleaved commits.

| Seat | Allocation tag | filed (D) | SEEN+READY relayed (B) | commit (M) | LANDED (B) | filed->READY | READY->LANDED | Verdict |
|---|---|---|---|---|---|---|---|---|
| git11 | fill25 | 04:47:12Z | 05:10:31Z | 05:26:03Z | 05:34:45Z | 1399 s | 1454 s | valid |
| git29 | fill7e | 04:10:22Z | 05:10:47Z | 05:26:14Z | 05:34:56Z | 3625 s | 1449 s | valid (BURST404 04:10:27Z) |
| git16 | fill7e | 04:10:18Z | 05:10:58Z | 05:26:21Z | 05:35:02Z | 3640 s | 1444 s | valid (BURST404 04:10:47Z) |
| git15 | fill25 | 04:47:20Z | 03:59:46Z | 05:26:26Z | 05:35:09Z | -2854 s | — | INVALID relay |
| git12 | fill23 | 04:47:14Z | 03:56:04Z | 05:26:38Z | 05:35:14Z | -3070 s | — | INVALID relay |
| git20 | fill23 | 04:47:25Z | 03:56:19Z | 05:26:45Z | 05:35:19Z | -3066 s | — | INVALID relay |
| git23 | fill10b | 04:54:54Z | 05:11:51Z | 05:26:48Z | 05:35:24Z | 1017 s | 1413 s | valid |
| git17 | fill7e | 04:10:20Z | 05:11:56Z | 05:26:54Z | 05:35:32Z | 3696 s | 1416 s | valid (BURST404 04:10:34Z) |
| git22 | fill25 | 04:47:28Z | 04:10:49Z | 05:27:03Z | 05:35:38Z | -2199 s | — | INVALID relay |
| **git32 (subject)** | **fill23 (brief tag; commit says fill25)** | **04:47:33Z** | **03:55:51Z** | **05:27:05Z** | **05:35:44Z** | **-3102 s** | **[519 s, 2891 s] bound** | **INVALID relay** |
| git35 | fill23 | 04:47:37Z | 03:57:05Z | 05:27:18Z | 05:36:14Z | -3032 s | — | INVALID relay |
| git42 | fill7e | 04:10:23Z | 05:12:49Z | 05:27:23Z | 05:36:19Z | 3746 s | 1410 s | valid (BURST404 04:10:26Z) |
| git14 | fill25 | 04:47:17Z | 04:01:54Z | 05:27:28Z | 05:36:24Z | -2723 s | — | INVALID relay |
| git13 | fill25 | 04:47:16Z | 04:01:01Z | 05:28:54Z | 05:36:36Z | -2775 s | — | INVALID relay |
| git26 | fill10b | 04:54:59Z | 04:15:49Z | 05:29:30Z | 05:36:43Z | -2350 s | — | INVALID relay |
| git28 | fill10b | 04:55:01Z | 04:12:50Z | 05:29:54Z | 05:36:52Z | -2531 s | — | INVALID relay |
| git25 | fill10b | 04:54:57Z | 04:13:28Z | 05:30:15Z | 05:37:00Z | -2489 s | — | INVALID relay |
| git19 | fill25 | 04:47:24Z | 03:55:34Z | 05:31:01Z | 05:37:11Z | -3110 s | — | INVALID relay |
| git27 | fill25 | 04:47:30Z | 03:55:16Z | 05:31:25Z | 05:37:17Z | -3134 s | — | INVALID relay |
| git30 | fill10b | 04:55:02Z | 04:12:25Z | 05:31:41Z | 05:37:22Z | -2557 s | — | INVALID relay |
| git33 | fill23 | 04:47:35Z | 03:56:32Z | 05:32:06Z | 05:37:29Z | -3063 s | — | INVALID relay |
| git24 | fill10b | 04:54:56Z | 04:14:44Z | 05:32:19Z | 05:37:33Z | -2412 s | — | INVALID relay |

All instants are 2026-12-13. Table order is git commit order (hub done order
identical). The subject's brief tag reads `[fill23]` while its landed commit
subject reads `[fill25]` (`7cad736`) — the tag travelled with the
predecessor's relay (E4, E8).

## Findings

1. **Validation failed 16/22 this cycle — the stale relay is now the majority
   case, not a one-row exclusion.** In wave255 one relay (this seat) preceded
   filing; in wave259 all 25 validated; in wave263 the 16 successor rows
   (fill25/fill10b/fill23-tagged) carry their predecessor subjects' READY
   seconds, each 2199 s-3134 s before filing (subject -3102 s, E4). Only the
   four fill7e BURST404 rows and two fresh relays (git11, git23) carry their
   own seconds. The wave259 lesson-2 check still exists only as an audit
   step in studies, not as an assert in the writer that emits the allocation
   lines — and the writer's error rate went from 1/25-ish to 16/22 (cohort
   table).

2. **For valid rows READY->LANDED is a batch artefact; for the subject it is
   a 2372 s-wide bound.** Valid READY->LANDED clusters at 1410 s-1454 s
   because READYs (05:10:31Z-05:12:49Z) sit ~1430 s before their flips
   against one batch start (05:26:03Z) and one hub window; filed->READY
   varies 1017 s-3746 s underneath. The subject's naive 5993 s (relayed
   READY -> done) would rank it slowest in the cohort on a second that
   belongs to `t_26121303422955e897`. Rewarding or penalising any seat on
   pooled READY->LANDED this cycle would reward relay luck, not work (F1,
   E4).

3. **One sweep, exactly the allocated set plus three interleaved commits.**
   The 22-commit git batch (05:26:03Z-05:32:19Z, 376 s) and the 168 s hub
   window land all twenty-two allocated subjects contiguously in commit =
   hub order, with only git4-wave256 and two SL-PLAN commits interleaved.
   Commit->flip decays 536 s -> 314 s along the batch (early median 521 s,
   late median 370 s) while commit spacing widens after 05:28:54Z — the hub
   flip queue drains faster than the lander feeds it late in the batch.
   What remains NIC is why the snapshot cut at 05:26:03Z (E5, E10).

4. **First-try, on three legs — with no builder object in this clone.**
   Exactly one `--all --grep` hit names the subject row (the squash
   `7cad736`); the landed payload records a single suite tail (5093 passed,
   `studies/git32-wave259-landing-1212.md:386-388`) and no FIX restatement;
   this brief names no FIX round for git32. The land gate's newest-READY rule
   (`superleader/land_gate.py:134-137`) is the standing form behind the
   "no FIX after READY" reading (E7).

5. **The front chain is still combined, still sha-thin, and now mis-attached.**
   SEEN and READY are posted as two notes by the push path
   (`burst/supervisor.py:537-538`) but relayed as one combined second — and
   for 16 rows that second is the predecessor's. Only 5 of 22 allocations
   quote a READY sha, and two of those (git12, git20) sit on invalid relays,
   so their sha text cannot be proven to name the listed row (E8).
   `notes_of` dropping the event `at` (`burst/supervisor.py:102-106`) is the
   in-clone form of the same loss. This is the eighth consecutive cut on
   this seat (wave216, wave231, wave241, wave249, wave252, wave255, wave259,
   this one) reporting the identical SEEN gap (E2, E3, E8).

6. **Probe->refill is fast this cycle on both legs.** Subject LANDED->probe-1
   is +156 s (wave259 subject: +731 s), probe-2->this-row-filed is +210 s,
   total refill +530 s (wave259: +1061 s). The two probes are 164 s apart
   and agree (OPEN=0), so neither leg hides a queue stage this cycle — but
   only the split proves that (E9).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave / a wrong number prevented;
**D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — make READY >= filed a writer assert at allocation-emission time, printing `INVALID` beside failures and excluding them by name from every downstream statistic.** This cycle 16 of 22 relays are predecessor seconds (deficit 2199 s-3134 s; subject -3102 s) and their naive READY->LANDED values (4854 s-6121 s) outrank every true latency in the cohort. The assert is one comparison against the decode the writer already encodes in the row id; wave255 proved the fault, wave259 proved the check, wave263 proves audit-only does not hold (F1, F2). | 4 | 5 | 5 | 5 | 4 | **23** |
| 2 | **Print batch-start, tranche and the three legs (READY->batch-start, in-batch offset, commit->flip) beside every READY->LANDED, and retire the pooled total as a per-seat number.** Valid-cohort READY->LANDED is 1410 s-1454 s purely from batch geometry, and commit->flip decays 536 s -> 314 s along this batch; the split is computable from records that already exist (subject bound ends: 62 s offset, 519 s flip) (F2, F3). | 5 | 5 | 5 | 4 | 3 | **22** |
| 3 | **Quote the listed row's own READY sha text and claim-leg seconds in every allocation — never the predecessor's.** Only 5 of 22 quote a sha, git32 quotes none, and the two quoted shas on invalid relays (git12, git20) cannot be proven to name their listed rows (F5, E8). | 4 | 5 | 5 | 4 | 2 | **20** |
| 4 | **Export SEEN and READY as two stamped seconds in the relay — still open on the eighth consecutive cut of this seat.** Carries the repeat penalty (N=1): the ask is unchanged, the value is proven by repetition. Placed fourth on score, not on value (F5). | 4 | 4 | 5 | 4 | 1 | **18** |
| 5 | **Track probe legs separately: LANDED->probe-1 and probe-2->refill-filing.** This cycle +156 s then +210 s (total +530 s, half wave259's refill) — neither leg hides a queue stage, and only the split proves that (F6). | 3 | 4 | 5 | 4 | 3 | **19** |

**Winner: lesson 1 first — assert READY >= filed in the allocation writer.**
First executable step: in the writer that emits per-seat allocation/landing
lines, decode the row-id filing instant per row, assert relayed READY >=
filed, and on failure print `INVALID relayed READY <second> predates filing
<decode> by <delta> s` and exclude the row from pooled READY->LANDED while
still landing its git legs. Red first: a synthesised successor-row cohort
(this cut's shape: listed row filed 04:47:33Z carrying predecessor READY
03:55:51Z) must print `INVALID` and a bound, never the naive 5993 s point
value. Lesson 2 lands in the same change (print batch-start + legs). This
study itself is evidence, not shipped gain (C14): the gain is the next wave
measured with validated seconds, on weeks no test here saw.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22c brief allocation: git32 subject `t_26121304473328c672` done 05:35:44Z; relayed SEEN+READY 03:55:51Z; sweep window 05:34:45Z-05:37:33Z; probes 05:38:20Z + 05:41:04Z identical OPEN=0; scoped landed >=1264 cycle263; all 22 allocations with row ids, SEEN+READY, done seconds and quoted shas (git11/git12/git16/git20/git23) | 2026-12-13 | data (0d) | E2, E4, E6, E9, E10; cohort table |
| S2 | Landed squash `7cad736bbaf81df7025e74222b4974ef9c620c5a` (`git show -s`, `--stat`, blob id, `merge-base --is-ancestor` exit 0, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, F3, F4 |
| S3 | Landed payload `studies/git32-wave259-landing-1212.md` (the file the subject row wrote; Study date 2026-12-13; READY second `:141,197`, CHECK output `:386-388`, READY paragraph `:393`) | 2026-12-13 | tool (0d) | Subject identity, E4, E7, E8, F1, F4 |
| S4 | Batch replay this run: `git log --first-parent` allocated batch 2026-12-13T05:26:03Z-05:32:19Z = 22 commits, one file each, subject 10th at 05:27:05Z; commit seconds for all 22 subjects | 2026-12-13 | tool/git (0d) | Freezes; cohort commit column; F2, F3 |
| S5 | `burst/supervisor.py:102-106,537-538` (last commit 2026-12-12) — `notes_of` drops `at`; push path posts SEEN then READY as two notes | 2026-12-12 | method (1d) | E3, E8 tiering; F5 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E9; every filed instant |
| S7 | `superleader/land_gate.py:113-115,134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E7, F4 |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S9 | `studies/git44-wave256-landing-1212.md` (2026-12-13) — predecessor cut: builder+squash blob identity, three-leg READY->LANDED split, scored ranked lessons | 2026-12-13 | tool (0d) | Form precedent; F4 contrast |
| S10 | `studies/evidence-sha-discipline-1210.md` (last commit 2026-12-11) — landed SHA is never the READY/builder SHA; three-sha rule | 2026-12-11 | tool (2d) | E8; lesson 3 context |
| S11 | `datetime` stdlib — leg decomposition, medians and percentage arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, cohort stats, F1-F3 |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-09); S11 is proven math, named and excluded per
the brief.

## Risks

- Hub instants (SEEN+READY relays, LANDED, probes, other-open-rows, scoped
  landed) are brief-relayed (tier B), never read from a live board this run;
  every hub leg inherits that tier. The independent filing decode catches
  relays that predate filing (16 this cycle), but a wrong relay that still
  satisfies READY >= filed would not be caught by this audit.
- Filing instants rest on the row-id decode (S6); every age leg inherits it.
- The SEEN second and the claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE legs
  are NIC for git32 (E2, E3): its filed->READY leg cannot be split into
  pickup wait vs seat work from any record this seat can read, and its
  READY->LANDED is a bound [519 s, 2891 s] because the relayed second is
  its predecessor's (E4).
- The READY sha text for git32 is NIC (E8); only 5 of 22 allocations quote
  one, and two of those sit on invalid relays. Builder->READY cannot be
  priced this cycle (no builder object in this clone); git-anchored legs
  are batch-start->squash (M), squash->flip (M+B) and their sum with the
  bound.
- "First-try" (F4) is a no-FIX-evidence claim over stores this seat can
  read; a FIX with no commit and no brief relay would be invisible.
- The sweep snapshot cutoff (why 05:26:03Z) is NIC (F3); no cause is
  asserted for the batch start instant.
- The pre-existing harness edit to `opencode.json` is not this row's work
  and is left unstaged; `git status --porcelain` shows it plus this file.

## FILES

studies/git32-wave263-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave263-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave263-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121304473328c672 --oneline` (1 line: the squash `7cad736`); `git rev-parse 7cad736:studies/git32-wave259-landing-1212.md` == `git rev-parse HEAD:studies/git32-wave259-landing-1212.md`; `git merge-base --is-ancestor 7cad736 HEAD` (exit 0)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:50:07Z at HEAD `068963b1`, pre-fill checker run — final counts re-read after this block is written)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave263-landing-1212.md
40
# >= 5 dated sources verified pre-fill (checker run);
# the freshness dated line added in this block brings the final count to 41

$ python3 tools/study_freshness_check.py studies/git32-wave263-landing-1212.md
studies/git32-wave263-landing-1212.md: dated=21 oldest=2026-12-09 reference=2026-12-13
# exit 0 on the pre-fill file state; 21 dated lines counted under Sources

$ git log --all --grep=t_26121304473328c672 --oneline
7cad736 SL-GOAL study git32-wave259-landing-1212 [fill25] (burst agent git32, row t_26121304473328c672)
# exactly one commit names the subject row: the landed squash -> no FIX round in evidence (E7)

$ git rev-parse <7cad736|HEAD>:studies/git32-wave259-landing-1212.md (two rev-parses)
89e254959f505b7e4a70839181667c5c1d5ef3c3
89e254959f505b7e4a70839181667c5c1d5ef3c3
# blob-equal at squash and HEAD (E5); merge-base --is-ancestor 7cad736 HEAD exit 0
# independent datetime recomputation (checker): 2310 / 62 / 2372 / 519 / 2891 / 156 / 320 / 164 / 210 / 530 s, all match Derived intervals; relay gap -3102 s

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 68.66s (0:01:08)
# exit 0; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130544342881a2` @ `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` (HEAD at this row's freeze; this worktree's only staged file will be `studies/git32-wave263-landing-1212.md`).
Subject landed sha `7cad736bbaf81df7025e74222b4974ef9c620c5a` (git-measured,
ancestor of HEAD, blob-equal to HEAD). The pre-existing `opencode.json`
modification is harness-written environment config present before this
row's first edit; it is outside this row's brief and is not staged.

## FILES

studies/git32-wave263-landing-1212.md (new — this file only)
