# git39 wave256 landing 1212: audited row t_2612130252406aa782 (fill15) SEEN+READY 2026-12-13T03:13:47Z sha `0e8d22e7f1be` -> squash `ab082925` 03:46:02Z -> done 03:49:18Z, READY->done 2131 s as a point (1935 s READY->squash + 196 s flip), position 10 of 22 in both squash and done order (orders identical 22/22) with its leg 1.5 s over the n=20 comparable median, filed->done 3398 s with 37.29% pre-READY, refill 485 s after its flip with both probes (+111 s, +284 s) already OPEN=0

Slug: `git39-wave256-landing-1212` · Date: 2026-12-13 · Seat: git39 · This row:
t_26121303572356c79e (SL-GOAL fill22b, cycle256) · Audited row:
t_2612130252406aa782 (SL-GOAL fill15, cycle252) · Vehicle landed by the
audited row: `studies/git39-wave252-landing-1212.md` (squash `ab082925`,
1 file +405, lander-rewritten).

FILES: studies/git39-wave256-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_2612130252406aa782 (fill15,
  brief `done_at` 2026-12-13T03:49:18Z): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources + ranked fleet lesson (first = do first). One file only;
  stand down first if the slug landed from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload
  `studies/git39-wave252-landing-1212.md` (2026-12-13) is the eighth link;
  this brief relays the fused SEEN+READY instant for git39 (03:13:47Z), so
  READY->LANDED is again a B-tier point (2131 s) whose squash intermediate
  (1935 s) is git-measurable. New here, measurable nowhere earlier:
  (a) the READY sha `0e8d22e7f1be` RESOLVES in this clone and its payload
  blob equals the squash blob equals the HEAD blob (`b489cbd5`) — in
  wave252 both READY pointers were fatal here (cat-file exit 128);
  (b) squash order == done order 22/22 again (FIFO, fourth consecutive
  wave exact), git39 position 10/22 in both, leg 2131 s essentially the
  cohort median (n=20 comparable: median 2129.5 s);
  (c) lags fall steeply over the first nine squashes (422 s -> 200 s) then
  flatten at 189-196 s — the wave252 "nearly flat" ladder is now a falling
  head plus a flat tail, and the wave mean (238.64 s) describes neither;
  (d) the refill leg for this seat fell again (530 s -> 485 s) but still
  landed 201 s after probe 2, from a probe pair (+111 s, +284 s) that both
  sat after the flip — the fifth consecutive probe-keyed refill.
- **DATA:** (a) brief clocks (B): audited row done 03:49:18Z; SEEN+READY
  03:13:47Z sha `0e8d22e7f1be`; twenty-one sibling done seconds
  03:48:52Z-03:50:09Z in the allocation lines with SEEN+READY instants
  03:12:59Z-03:22:49Z (git37 relayed as SEEN 03:13:18Z, READY per notes;
  git4 carries no instant); leader probes 03:51:09Z + 03:54:02Z OPEN=0
  each, identical zero-set; scoped landed >=1192 (cycle256). (b) measured
  in this clone (M): squash `ab082925` (parent `86cff6c1`, author ==
  committer = landing identity, 2026-12-13T03:46:02Z, 1 file +405, blob
  `b489cbd5` at the commit == at the builder tip == at HEAD `1d13db1c`,
  ancestor exit 0, exactly one HEAD commit names the row); brief READY
  sha `0e8d22e7f1be` resolves here (cat-file `commit`, exit 0) but is NOT
  an ancestor of HEAD (merge-base exit 1); all twenty-two allocated
  squashes resolve with UTC stamps 03:41:50Z-03:46:56Z. (c) code read at
  HEAD (M): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last
  touch 2026-12-12T18:03:39Z); SEEN-then-READY writers
  (`burst/supervisor.py:537-538`); `tools/` holds
  `study_freshness_check.py` only (no study-door test file).
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per
  cell; (3) READY->LANDED as a B point (2131 s) with its M intermediate
  (1935 s to squash, 196 s flip), never blended; (4) first-try as a bounded
  negative (commit count measured for the audited row); (5) wave position
  and order concordance (10/22 both orders, orders identical 22/22) with
  git37's SEEN-only leg and git4's missing leg quarantined, not averaged;
  (6) refill leg for this seat on one clock (485 s after its own flip);
  (7) findings; (8) >=5 dated sources; (9) ranked lessons with every
  wave252 winner re-checked for adoption; (10) brief CHECK, freshness tool
  and full suite via the checker sub-agent, output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the
  pre-existing harness `opencode.json` edit, present at freeze, is excluded
  per the seat precedent); evidence table with row id + timestamps and
  stated freezes; >=5 dated sources inside their classes; ranked conclusion
  with a named first step; brief CHECK >=5 with its own output pasted;
  suite green.

## Question

The 2026-12-13T03:48:50Z-03:50:09Z burst landing wave (03:48-03:50Z sweep
tranche, brief head) landed twenty-two allocated rows and zeroed
twenty-two seats, git39's among them, by landing fill15 row
t_2612130252406aa782. What does that row's note chain prove — claim/SEEN,
READY at/by/sha, LANDED sha/at — what is the READY->LANDED latency, was it
first-try, where does it sit in the wave256 drain, and what should the
fleet do first for the next wave?

Answer in its own terms: READY->done is 2131 s as a point value (brief
relays the fused SEEN+READY second), split 1935 s READY->squash (90.80%,
M-tier intermediate) + 196 s squash->done flip. git39 is position 10 of 22
in both squash and done order (orders identical 22/22) and its 2131 s leg
sits 1.5 s over the n=20 comparable median (2129.5 s); 37.29% of
filed->done (1267 s of 3398 s) is pre-READY wait whose claim/work split is
NIC. There is no FIX round in evidence — two builder commits (add +
annotate-CHECK) and one squash name the row (F4). The one rule that
decides what to do first is **H01**: a READY or blocked row frees its
seat, and this seat was refilled 485 s after its flip — from a probe pair
(03:51:09Z, 03:54:02Z) that sat 111 s and 284 s AFTER that flip — file the
next row from the LANDED event the supervisor already posts, never from
the census probe.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill22b brief for row t_26121303572356c79e,
  filed 2026-12-13T03:57:23Z (tier D, row-id decode `261213035723`). It
  relays twenty-two `done_at` seconds 2026-12-13T03:48:52Z-03:50:09Z in its
  allocation lines, frames the sweep in its head as 03:48:50Z-03:50:09Z
  zeroing twenty-two seats, and quotes two leader probes 03:51:09Z +
  03:54:02Z with OPEN=0 each, identical zero-set. The 2 s head/allocation
  start difference (03:48:50Z vs the earliest allocated 03:48:52Z) is
  stated, not smoothed: it may name a row outside this allocation. The
  relayed clock times carry no date in the allocation lines beyond the
  `done 03:49:18Z` form; the date is forced: the audited row was filed
  2026-12-13T02:52:40Z (tier D, its id) and its squash is git-stamped
  2026-12-13T03:46:02Z, so the 03:13:47Z/03:49:18Z relayed seconds are
  2026-12-13 (B times, D/M date frame).
- Repo freeze (tier M): this worktree HEAD `1d13db1cf8d2` (committer
  2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z). Every wave256 commit
  cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T04:05:39Z (`date -u`, read this
  session before the first body line).
- Wave256 clocks: cluster = 22 allocated lander squashes
  2026-12-13T03:41:50Z-03:46:56Z (M); relayed flips
  2026-12-13T03:48:52Z-03:50:09Z (B, allocation lines); probes 03:51:09Z +
  03:54:02Z (B).
- Payload freeze (tier P): the audited payload
  `studies/git39-wave252-landing-1212.md` records its own CHECK state on
  add-commit `0d2ffd01a828b4898a48a8bdf6e26983c8fda569` (`:394-397`), a
  different object from this brief's relayed READY sha `0e8d22e7f1be` (the
  row's pushed builder tip, resolvable here, E6); the squash carries the
  file complete at 405 lines (`studies/git39-wave252-landing-1212.md` at
  `ab082925`).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board
read claimed: the board is not in this clone). **D** = row-id decode (first
12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed
payload or sister study. **NIC** = not in clone, named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line (wall clock
2026-12-13T04:05:39Z): `studies/git39-wave256-landing-1212.md` did not
exist in this worktree (`ls` exits 2), `git log --all --oneline --
studies/git39-wave256-landing-1212.md` returns no lines, and
`git log HEAD --oneline --grep=t_2612130252406aa782` returns exactly 1
line (the audited row's own squash `ab082925`, not this slug), so no row
landed this slug first in any branch of this clone. No stand-down. The
brief CHECK was RED first (grep on an absent file, exit 2) — recorded in
CHECK output below.

## Evidence table — audited row t_2612130252406aa782, git39 (fill15)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:52:40Z (row-id digits `261213025240`) | D | the row existed from that instant | when git39 claimed it |
| E2 | Claim note | absent in clone; no claim second relayed on the git39 allocation line | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | not relayed for git39 in this brief (allocation line carries SEEN+READY + done only); no instant relayed | NIC (second) | no pre-READY stall is relayed for this row | any second on the mirror/pulse leg, or that no attempt failed unrelayed |
| E4 | SEEN pytest line + READY instant | SEEN+READY 2026-12-13T03:13:47Z, relayed joint instant, git39 named alone on its allocation line; payload CHECK quotes `5093 passed, 4 skipped, 312 xfailed` (`studies/git39-wave252-landing-1212.md:379-382`); sister `studies/git17-wave255-landing-1212.md:25` independently relays `READY remainder git39 (fill15 READY 2026-12-13T03:13:47Z)` | B (instant) + P (pytest line, corroboration) + M (code form) | the readiness half is a point; SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`) | the split SEEN vs READY inside the fused second, or by whom |
| E5 | Payload freeze | CHECK state on add-commit `0d2ffd0...`, quoted by the payload itself (`studies/git39-wave252-landing-1212.md:371-397`) | P | the file's CHECK numbers were measured before the relayed READY instant, consistent ordering | a single payload second |
| E6 | READY note + sha | `READY burst/t_2612130252406aa782 0e8d22e7f1be` (brief relay); object RESOLVES in this clone (cat-file `commit`, exit 0, M) — the wave252 dead-pointer case inverted; its payload blob `b489cbd5` == squash blob == HEAD blob (M); builder tip is NOT an ancestor of HEAD (merge-base exit 1, M) | B + P + M | a READY note existed naming a pushed tip whose content is byte-identical to what landed; the tip survives here only via the fetched remote branch ref, not the mainline | a mainline-only reader reaching the tip by ancestry; either sha's second beyond git stamps |
| E7 | Landed squash | `ab0829254373bed1aea68ce6c319b62394793d9a`, parent `86cff6c1` (git31's wave256 squash — the queue runs parent-to-child in squash order), author == committer = landing identity, 2026-12-13T03:46:02Z (2026-12-12T22:46:02-05:00), 1 file +405 (`studies/git39-wave252-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `b489cbd5` at `ab082925` == blob at builder tip `0e8d22e` == blob at HEAD `1d13db1c`; ancestor exit 0; exactly one commit in HEAD ancestry names the row | M | nothing was lost after landing and the landed bytes equal the READY-tip bytes | mainline ancestry for the builder object (exit 1, E6) |
| E9 | LANDED note / done_at | sha `ab082925`, at 2026-12-13T03:49:18Z (`done_at`) | M (sha) + B (at) | the row left the seat at this instant; wave256 flips close at 03:50:09Z | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 3 commits in `--all` name the row (M): builder add `0d2ffd0` 03:05:26Z, builder annotate `0e8d22e` 03:09:15Z, squash `ab082925`; no FIX subject among them; this brief relays no FIX for git39 | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 10th of 22 squashes and 10th of 22 relayed flips; squash order == done order 22/22 (recomputed this session) | M + B | the drain is FIFO by commit order with zero overtaking this wave; git39 is mid-queue, not head or tail | seat effort: positions are queue slots |
| E12 | Flip lag | 196 s (squash 03:46:02Z -> `done_at` 03:49:18Z) | M + B | the flip leg's cost; near the flat tail band (189-196 s) and the cohort median lag 193.5 s (n=22) | readiness: it is the tail of the leg, not the latency |
| E13 | READY->LANDED | **2131 s** (03:13:47Z -> 03:49:18Z); M intermediate: 1935 s READY->squash + 196 s flip. Comparable legs (n=20, git37 SEEN-only and git4 NIC excluded): min 1637 (git11), max 2153 (git26), mean 2044.65, median 2129.5 — git39 at 2131 s is +1.5 s over the median | B + M | this row's leg is a point at the cohort's centre, because its READY and done seconds both sit mid-cluster | the SEEN/READY split inside the joint relay instant |
| E14 | Row service | filed->READY 1267 s; READY->done 2131 s; filed->done 3398 s (56m38s); pre-READY share 37.29%, flip share of READY->done 9.20% | D + B + M | the long pole is now the READY->squash queue wait (1935 s, 90.80% of the leg), not pre-READY work; the row is a third longer than wave252's audited row age in absolute legs but a smaller pre-READY share | the internal split of the 1267 s (claim/dispatch/work/queue are NIC here) |
| E15 | Refill leg | this fill22b row filed 2026-12-13T03:57:23Z (D) = **485 s** after git39's flip 03:49:18Z (B), 201 s after probe 2 (03:54:02Z, B); probes sat 111 s and 284 s after this flip, both OPEN=0 | D + B | the seat sat idle 485 s while both probes already read OPEN=0 — down from 530 s in wave252, still the fifth consecutive probe-keyed refill for this seat | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | nine links measured in-tree: `studies/git39-wave176-landing-1212.md` <- wave191 <- wave206 <- wave216 <- wave230 <- wave241 <- wave249 <- wave252 (the audited payload) <- this file, each link one landing wave apart | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D,
2026-12-13T02:52:40Z) -> SEEN+READY (B, 2026-12-13T03:13:47Z) = **1267 s**;
READY -> squash (B+M) = **1935 s**; squash -> LANDED note (M+B) = **196 s**;
READY->LANDED (B) = **2131 s (35m31s)**; filing -> LANDED note = **3398 s
(56m38s)**, pre-READY share **37.29%**; LANDED 03:49:18Z -> this fill22b row
filed 03:57:23Z = **485 s (8m05s)**; probe 1 -> probe 2 = **173 s**, both
after every flip of the wave (last flip 03:50:09Z, probe 1 at +60 s).

## The twenty-two allocated legs (wave256, for scale)

Relayed by this brief (B); squash stamps measured in this clone (M). Leg =
relayed SEEN+READY instant -> that row's `done_at`; lag = squash -> done.
Rows sorted by squash stamp (== done order, 22/22):

| Seat | Squash (M, 2026-12-13Z) | done_at (B) | Lag (s) | Leg (s) |
|---|---|---|---:|---:|
| git26 | 03:41:50 | 03:48:52 | 422 | 2153 |
| git21 | 03:42:18 | 03:48:54 | 396 | 2147 |
| git23 | 03:42:40 | 03:48:57 | 377 | 2146 |
| git37 | 03:43:03 | 03:49:00 | 357 | 2142* (see F1) |
| git18 | 03:44:11 | 03:49:02 | 291 | 2141 |
| git36 | 03:44:35 | 03:49:04 | 269 | 2135 |
| git49 | 03:45:20 | 03:49:09 | 229 | 2140 |
| git30 | 03:45:39 | 03:49:11 | 212 | 2140 |
| git31 | 03:45:53 | 03:49:13 | 200 | 2129 |
| **git39** | **03:46:02** | **03:49:18** | **196** | **2131** |
| git41 | 03:46:10 | 03:49:23 | 193 | 2134 |
| git24 | 03:46:18 | 03:49:30 | 192 | 2126 |
| git48 | 03:46:23 | 03:49:35 | 192 | 2130 |
| git43 | 03:46:27 | 03:49:38 | 191 | 2081 |
| git25 | 03:46:32 | 03:49:41 | 189 | 2075 |
| git28 | 03:46:35 | 03:49:46 | 191 | 2061 |
| git34 | 03:46:37 | 03:49:49 | 192 | 1980 |
| git44 | 03:46:40 | 03:49:51 | 191 | 1849 |
| git22 | 03:46:42 | 03:49:54 | 192 | 1819 |
| git7 | 03:46:47 | 03:49:58 | 191 | 1739 |
| git11 | 03:46:52 | 03:50:06 | 194 | 1637 |
| git4 | 03:46:56 | 03:50:09 | 193 | NIC (no instant relayed) |

Series (recomputed this session from the two tables above): lags n=22,
min 189, max 422, mean 238.64, median 193.5; legs n=20 comparable
(excluding git37's SEEN-only upper bound and git4's missing instant),
min 1637, max 2153, mean 2044.65, median 2129.5 (git39 at 2131, +1.5 s
over the median). The lag ladder is two regimes, not one: the first nine
lags fall 422 -> 200 s (286 s of the fall in the first eleven-step
comparison: first-eleven mean 285.64 vs last-eleven 191.64), then thirteen
lags sit in a 189-196 s band. Squash span 306 s, done span 77 s: flips
compressed the queue by 229 s across twenty-two steps (~10.90 s/step).
READY span over the 20 comparable legs is 590 s (03:12:59Z-03:22:49Z), so
the span difference (done minus READY) is -513 s: the long, near-identical
legs (~2130 s for the thirteen earliest-READY seats) are clock positions
inside two tight clusters, not seat speeds.

## Findings

**F1 — Instant relay reached 21/22 in form, 20/22 as READY points, with no
impossible leg.** Every allocation line except git4's now relays a second
against wave252's effective 14/15 comparable. Two qualifications: git4's
line (SL-PLAN round 40) relays no SEEN+READY instant at all, so its leg is
NIC; git37's line relays `SEEN 03:13:18Z; READY per notes`, so its 2142 s
is a SEEN->done upper bound, quarantined from the n=20 series above (the
n=21-with-git37 median, 2130 s, moves git39's offset from +1.5 s to +1 s —
immaterial, stated for reproducibility). No relayed instant among the 21
predates its row's filing decode (D, recomputed this session) — wave252's
git43 impossibility does not recur.

**F2 — git39 is the wave's median seat in every ordering.** Position
10/22 in squash order and 10/22 in done order, leg 2131 s vs cohort median
2129.5 s (n=20), lag 196 s vs median 193.5 s (n=22). Its READY second
(03:13:47Z) and its squash (10th of a 306 s drain) are both mid-cluster:
the median leg is a queue position, not a speed reading — the span
arithmetic of wave252 quote 3, now with the sign and size (-513 s) in the
series paragraph.

**F3 — Order concordance is exact a fourth wave running, but the lag
ladder changed shape.** Squash order == done order 22/22 (table above, M
vs B). The lander's queue is FIFO at the flip boundary again. Lags split
into a falling head (422, 396, 377, 357, 291, 269, 229, 212, 200) and a
flat tail (196...189, thirteen values in 189-196 s): against wave252's
23 s band at a 177.93 s mean, this wave's mean (238.64 s) is dragged up by
the head alone. A level alarm at either wave's mean detects the wrong
thing next wave; the tail band (189-196 s) is the stable carrier, and the
head fall is the lander burning down a backlog it started the drain with.

**F4 — First-try is a bounded negative, measured for this row.** Exactly
three `--all` commits name t_2612130252406aa782 (M): the builder add
(`0d2ffd0`, 03:05:26Z), the builder's own annotate-CHECK commit
(`0e8d22e`, 03:09:15Z — the row's deferred-tip pattern, not a send-back),
and the squash. No FIX subject, and this brief relays no FIX for git39,
so the K05 hold never armed. A FIX with no new commit remains invisible —
stated, not rounded up.

**F5 — The long pole moved downstream: READY->squash is 90.80% of the
leg.** Pre-READY fell to 37.29% of filed->done (1267 s of 3398 s, against
wave252's 52.56% of 1990 s); the flip is now only 9.20% of the leg (196 s
of 2131 s, against 20.44%). The row waited 1935 s between its READY second
and its squash while the lander drained twenty-two squashes in 306 s —
the queue, not the flip and not the work, is where the leg now lives.
Optimising the flip buys at most 196 s on a 3398 s row.

**F6 — The refill leg fell to 485 s but stayed probe-keyed: probes at
+111/+284 s, filing 201 s after probe 2.** This fill22b row filed 485 s
after git39's flip (E15); both probes already read OPEN=0, identical
zero-set. Same-seat history: 362 s (wave230, probes +43/+193) -> 567 s
(wave241, probes +210/+371) -> 607 s (wave249, probes +255/+414) -> 530 s
(wave252, probes +213/+362) -> 485 s here (probes +111/+284). The leg has
fallen three waves running only because the probe pair itself landed
closer to the flips; the trigger is still the probe pair, not the flip:
the leader sees the flip event (it posts the LANDED note) and the refill
does not use it. Recoverable here: 485 s of seat-time for this seat alone,
zero new tool needed to key on the event the supervisor already emits.
The wave252 sister winner for this lesson remains unadopted at this freeze
(M: `burst/supervisor.py` unchanged since 2026-12-12T18:03:39Z; no
flip-keyed refill in the tree measured).

**F7 — The READY sha resolves this wave — but only off-mainline.** The
brief relays READY sha `0e8d22e7f1be`; unlike wave252's two fatal
pointers, it resolves in this clone (M, cat-file `commit`) and its payload
blob is byte-identical to the squash's and to HEAD's (`b489cbd5`, M): the
READY->LANDED content chain is proven end to end for this row. The
qualification is ancestry: the builder tip is not an ancestor of HEAD
(merge-base exit 1) because the lander rewrote it into squash `ab082925`
(parent `86cff6c1`, git31's squash). A reader with only the mainline
history still cannot reach the READY object by ancestry; the LANDED note
carrying the squash sha remains the only mainline-resolvable carrier.

**F8 — The audit chain is nine links deep, and the wave is studies-shaped
21/22.** Twenty-one of the twenty-two allocated squashes land exactly one
`studies/*.md` file (M, recomputed this session); the exception is git4's
SL-PLAN squash `c4dedcc0`, landing two `docs/next_rows/` files — the same
row whose allocation line relays no READY instant (F1). Seat git39's chain
is wave176 <- wave191 <- wave206 <- wave216 <- wave230 <- wave241 <-
wave249 <- wave252 <- this file (E16). Under C14 a study row is evidence,
never a ship that beat live on unseen weeks; "scoped landed >=1192"
(cycle256, +52 over wave252's >=1140) is a land-rate meter, not gain. The
twenty-two-seat wave restores OPEN>=50 only if the refill files arrive —
F6 is that arithmetic done per seat.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-13. Every wave252 sister winner is
re-checked for adoption at this freeze (M): lesson 1 (refill on the flip
event) — **unadopted**, fifth consecutive counter-example for this seat
(F6, leg 530 -> 485 s, still 201 s after probe 2); lesson 2 (READY instant
relayed on every line, then kept in code) — **adopted in prose, still
gapped twice**: 21/22 lines relay a second vs 15/15 in wave252, zero
impossible legs, but git4 relays none and git37's is SEEN-only (F1), and
`notes_of` still drops `at`; lesson 3 (quote the span difference) —
**applied here**, -513 s over the n=20 comparable legs; lesson 4 (rewrite
the dead READY sha to the squash sha) — **partially superseded**: the
READY sha resolves and is blob-identical this wave (F7), but only via the
fetched remote ref, not mainline ancestry; lesson 5 (lag-ladder and
bounded first-try grading) — **applied here**, ladder now falling-head /
flat-tail (F3), first-try bounded (F4).

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F6: this seat sat idle 485 s while probes at +111 s and +284 s already read OPEN=0; refill came 201 s after probe 2. Recoverable per wave: minutes x seats, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Relay the SEEN+READY instant on EVERY allocation line (21/22 this wave; git4 none, git37 SEEN-only) AND stamp its cycle: a relayed instant that predates the row's filing decode is quarantined, never averaged (no case this wave); then write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time (and stop dropping `at` in `notes_of`).** F1: prose adoption is now nearly complete; the code path still discards the field the board already stores. | 5 | 5 | 4 | **4.70** |
| 3 | **Quote the span difference (done span minus READY span) before any latency comparison: -513 s this wave, done span 77 s vs READY span 590 s, so the ~2130 s legs are clock positions in two tight clusters and git39's median 2131 s leg is a position, not a speed reading.** F2. | 5 | 5 | 4 | **4.70** |
| 4 | **At flip time, write the squash sha beside the READY sha in the LANDED note (the READY object now resolves and is blob-identical this wave, F7, but is not a mainline ancestor).** The lander already posts the squash sha at the flip, so the mainline-resolvable chain costs one line. | 4 | 5 | 5 | **4.60** |
| 5 | **Publish the per-pass lag/leg ladder and alarm on the tail band, never on the wave mean; grade first-try in the bounded form (commits naming the row + "FIX rounds: none in evidence").** F3/F4: lag mean 238.64 s this wave is a falling head (422 -> 200) over a flat 189-196 s tail — a mean-level alarm detects the backlog, not the ladder. | 4 | 5 | 4 | **4.30** |

Winner, the first executable step: in `burst/supervisor.py`'s flip
handling — the same code path that posts the LANDED note — file the seat's
next row on that event; until it ships, the leader's refill follows the
flip directly: this wave's git39 seat sat zero for 485 s behind a probe
pair that postdated every flip, and the leg keeps falling only because
the probes themselves land closer. It is the only lesson that returns
measured seconds on the very next wave; lessons 2-4 make the readiness
leg, the span arithmetic and the READY chain mechanical at the flip that
already happens; lesson 5 keeps the reporting honest about the ladder
shape and the bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22b brief (t_26121303572356c79e): twenty-two `done_at` seconds 03:48:52Z-03:50:09Z with git39 SEEN+READY 03:13:47Z sha `0e8d22e7f1be` and done 03:49:18Z, git37 line relaying SEEN 03:13:18Z + READY per notes, git4 line with no instant, two probes 03:51:09Z + 03:54:02Z OPEN=0 each identical, scoped landed >=1192 (cycle256) | 2026-12-13 | B (0d) brief tool | E4/E6/E9-E15, legs table, F1/F2/F4/F6/F8 |
| S2 | Git replay in this clone (this session): squash `ab082925` (parent `86cff6c1`, author == committer = landing identity, 2026-12-13T03:46:02Z, 1 file +405, blob `b489cbd5` at commit == at builder tip == at HEAD `1d13db1c`, ancestor exit 0, HEAD row-id grep 1 hit); builder tip `0e8d22e` resolves here but is not a HEAD ancestor; HEAD `1d13db1c` 2026-12-13T03:59:20Z; all twenty-two allocated squash stamps 03:41:50Z-03:46:56Z, 21 landing one studies file and git4 landing two docs/next_rows files | 2026-12-13 | M (0d) | E6-E13/E16, legs table, F2-F5/F7/F8 |
| S3 | Landed payload `studies/git39-wave252-landing-1212.md` (quoted): READY section (`:394-399`) naming add-commit `0d2ffd0...` and deferring the tip to push time, pytest line `5093 passed, 4 skipped, 312 xfailed` (`:379-382`), its own READY->done point 944 s, refill 530 s and the wave252 winner set for its audited row | 2026-12-13 | P (0d) | E5/E6/E13/E15, F5/F6/F7; wave252 adoption baseline |
| S4 | Sister wave255 studies `studies/git17-wave255-landing-1212.md` (`:25` relays `fill15 READY 2026-12-13T03:13:47Z` for git39 as a READY remainder at its freeze) and `studies/git50-wave255-landing-1212.md` (same remainder, corroborating form), both landed 2026-12-13 | 2026-12-13 | P (0d) | E4 corroboration; READY-remainder context |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12T18:03:39Z); SEEN-then-READY writers (`burst/supervisor.py:537-538`) | 2026-12-13 | M (0d) tool | E2/E4/E10, F1/F6; adoption checks |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` (last touch 2026-12-11, read this session) | 2026-12-10 | method (3d, 2y class) | E1/E14/E15 filing instants, F1 zero-impossible check, brief-freeze date frame |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; last touch 2026-12-10, read this session) | 2026-12-10 | tool (3d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (>= 5 required). Proven
math (not counted as sources): interval, span, lag, leg, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, SEEN+READY and probe seconds are brief-relayed (B) from a
  single seat's copy of this fill22b brief; the relayed clock times carry
  no date on the allocation lines, and the 2026-12-13 date frame is forced
  by the D/M filing and squash stamps (stated in Freeze times). A relay
  slip moves the 196 s lag, the 2131 s leg and the 485 s refill by the same
  delta, never a squash stamp. Sister wave255 studies relay the same
  03:13:47Z READY second from their own freeze — corroboration, not
  independent hub verification.
- READY->LANDED (2131 s) rests on one joint SEEN+READY relay instant: it
  cannot separate the SEEN second from the READY second, and if the relay
  instant were the SEEN note rather than the READY note, the true READY
  leg would be shorter by the SEEN->READY gap. The M-tier squash
  intermediate (1935 s) is unaffected. git37's leg is exactly this case and
  is quarantined (F1).
- git4's leg is NIC: if its READY instant exists on the hub but was not
  relayed, the n=20 comparable series gains one leg and the median moves
  by at most one position in the sorted list; neither touches git39's own
  leg or position numbers, which are M/B mixed but seat-local.
- The READY sha resolves in THIS clone only because the remote burst
  branch was fetched here (F7); a mainline-only clone would see it as
  wave252's clone did. E8's blob equality is measured against the fetched
  builder object, stated as such.
- First-try is a bounded negative for this row; a FIX with no new commit
  is invisible to git. If a hub FIX note existed for git39, E10 flips
  without touching any M-tier leg.
- Filing instants rest on the row-id decode (S6); a board `created_at`
  differing by minutes would move the 3398 s age and the 485 s refill leg,
  not any squash stamp.
- Freeze 2026-12-13T04:05:39Z at HEAD `1d13db1c`: a post-freeze commit
  touching `studies/git39-wave252-landing-1212.md` would break the
  blob-identity leg (E8) and must be re-measured before reusing it.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from
  FILES below.

## FILES

- studies/git39-wave256-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this
  session): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave256-landing-1212.md` -> `No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the committed state of `6e86469` (checker sub-agent run,
  2026-12-13, verbatim): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave256-landing-1212.md` -> `38`, exit 0 (>= 5, Done-when 1).
- Freshness on the same committed state (verbatim):
  `python3 tools/study_freshness_check.py
  studies/git39-wave256-landing-1212.md` ->
  `studies/git39-wave256-landing-1212.md: dated=16 oldest=2026-12-10
  reference=2026-12-13`, exit 0, no STALE line.
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  120.98s (0:02:00)`, exit 0. This row adds one markdown file and changes
  no code, no test and no module, so the suite is the baseline suite.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json`
  and nothing else (the pre-existing harness edit, excluded per FILES);
  `git show --stat HEAD` on `6e86469` -> `1 file changed, 422
  insertions(+)`. This annotation commit touches only this studies file —
  no code, no tests, no module — adds date-bearing lines and removes none,
  so the grep count on this state is >= 38 and the suite line still holds.
  The pushed tip sha is read live from `git rev-parse HEAD` after push,
  exactly like every other number in this row.

## READY note (for row t_26121303572356c79e; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_26121303572356c79e`. Add-commit sha (immutable, the commit
that first added this file):
`6e86469cdd1671531826929834a9e75f35555962` (1 file, 422 insertions); this
final annotation commit records the measured CHECK outputs above, so it is
the row's tip, not the add-commit. Note text to post on the hub after push:
`READY burst/t_26121303572356c79e <sha from git rev-parse HEAD>` — the
study file `studies/git39-wave256-landing-1212.md` added on this branch
(one file; the harness `opencode.json` edit excluded, see FILES).
Brief CHECK, freshness tool and full-suite outputs go on the row note
with the READY, per Done-when 3. Stand-down check (done-when 0): the slug
was absent on this base (`ls` exit 2, measured this session before the
first body line), so no sibling row's landing stands this row down.
