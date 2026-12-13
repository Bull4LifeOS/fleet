# git39 wave249 landing 1212: audited row t_261213003950b6a40e (fill20) SEEN+READY 2026-12-13T01:30:53Z -> squash `9ed04fc` 01:56:30Z -> done 02:00:33Z, READY->done 1780 s as a point (1537 s READY->squash + 243 s flip), position 8 of 20 in both squash and done order and exactly the cohort median leg, filed->done 4843 s with 63.25% pre-READY, refill 607 s after its flip with both probes (+255 s, +414 s) already OPEN=0

Slug: `git39-wave249-landing-1212` · Date: 2026-12-13 · Seat: git39 · This row:
t_2612130210407b261d (SL-GOAL fill20b, cycle249) · Audited row:
t_261213003950b6a40e (SL-GOAL fill20, cycle241) · Vehicle landed by the
audited row: `studies/git39-wave241-landing-1212.md` (squash `9ed04fc`,
1 file +407, lander-rewritten).

FILES: studies/git39-wave249-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_261213003950b6a40e (fill20,
  brief `done_at` 2026-12-13T02:00:33Z): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources + ranked fleet lesson (first = do first). One file only;
  stand down first if the slug landed from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload
  `studies/git39-wave241-landing-1212.md` (2026-12-13) fixed the M/B/D/P
  provenance split and closed git39's wave230 band to a point; this brief
  relays the same joint SEEN+READY instant for git39 (01:30:53Z), so
  READY->LANDED is again a B-tier point (1780 s) whose squash intermediate
  (1537 s) is git-measurable. New here, measurable nowhere earlier:
  (a) git39 is exactly the cohort median leg (1780 s, position 8/20 in BOTH
  squash and done order, orders identical 20/20 — FIFO again);
  (b) the flip lag ladder falls this wave (first-ten mean 257.5 s vs
  last-ten 205.1 s), unlike wave241's flat ladder;
  (c) only 17 of 20 allocation lines relay a READY second (git3/git6/git7,
  the SL-PLAN round-39 rows, relay done only) — a relay regression against
  wave241's 20/20, with git44's 01:39:39Z a late-READY outlier (leg 1276 s);
  (d) the refill leg for this seat grew a third consecutive wave
  (362 s -> 567 s -> 607 s) with both probes after the flip.
- **DATA:** (a) brief clocks (B): audited row done 02:00:33Z; SEEN+READY
  01:30:53Z; nineteen sibling done seconds 02:00:00Z-02:01:02Z and their
  SEEN+READY instants 01:28:55Z-01:39:39Z (17 relayed); leader probes
  02:04:48Z + 02:07:27Z OPEN=0 each, identical; scoped landed >=1098
  (cycle249); other open: git5 READY pending. (b) measured in this clone
  (M): squash `9ed04fc` (parent `78284ee8`, author == committer = landing
  bot, 2026-12-13T01:56:30Z, 1 file +407, blob `6c8fe1e5` at the commit ==
  at HEAD `5134f49`, ancestor exit 0, row-id grep in `--all` exactly 1);
  builder add-commit `8917422...` quoted by the payload is fatal in this
  clone (cat-file exit 128); all twenty allocated squashes resolve with UTC
  stamps 01:55:24Z-01:57:47Z. (c) code read at HEAD (M): `notes_of` drops
  note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12),
  SEEN-then-READY writers (`burst/supervisor.py:537-538`), `tools/` holds
  `study_freshness_check.py` only (no study-door test file).
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per
  cell; (3) READY->LANDED as a B point (1780 s) with its M intermediate
  (1537 s to squash, 243 s flip), never blended; (4) first-try as a bounded
  negative (commit count measured for the audited row); (5) wave position
  and order concordance (8/20 both orders, orders identical 20/20, cohort
  median leg); (6) refill leg for this seat on one clock (607 s after its
  own flip); (7) findings; (8) >=5 dated sources; (9) ranked lessons with
  every wave241 winner re-checked for adoption; (10) brief CHECK, freshness
  tool and full suite via the checker sub-agent, output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the
  pre-existing harness `opencode.json` edit, present at freeze, is excluded
  per the seat precedent); evidence table with row id + timestamps and
  stated freezes; >=5 dated sources inside their classes; ranked conclusion
  with a named first step; brief CHECK >=5 with its own output pasted;
  suite green.

## Question

The 2026-12-13T02:00:00Z-02:01:02Z burst landing wave (tranche-2 sweep)
landed twenty allocated squashes and zeroed twenty seats, git39's among
them, by landing fill20 row t_261213003950b6a40e. What does that row's note
chain prove — claim/SEEN, READY at/by/sha, LANDED sha/at — what is the
READY->LANDED latency, was it first-try, where does it sit in the wave249
drain, and what should the fleet do first for the next wave?

Answer in its own terms: READY->done is 1780 s as a point value (brief relays
the fused SEEN+READY second), split 1537 s READY->squash (86.35%, M-tier
intermediate) + 243 s squash->done flip. git39 is position 8 of 20 in both
squash and done order (orders identical 20/20) and its 1780 s leg is exactly
the cohort median of the 17 relayed legs; 63.25% of filed->done (3063 s of
4843 s) is pre-READY wait whose claim/work split is NIC. There is no FIX
round in evidence — exactly one commit names the row (F4). The one rule that
decides what to do first is **H01**: a READY or blocked row frees its seat,
and this seat was refilled 607 s after its flip — from a probe pair
(02:04:48Z, 02:07:27Z) that sat 255 s and 414 s AFTER that flip — file the
next row from the LANDED event the supervisor already posts, never from the
census probe.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill20b brief for row t_2612130210407b261d,
  filed 2026-12-13T02:10:40Z (tier D, row-id decode `261213021040`). It
  relays twenty `done_at` seconds 2026-12-13T02:00:00Z-02:01:02Z, frames the
  sweep as 02:00:00Z-02:01:02Z zeroing twenty seats, and quotes two leader
  probes 02:04:48Z + 02:07:27Z with OPEN=0 each, identical. The relayed
  clock times carry no date; the date is forced: the audited row was filed
  2026-12-13T00:39:50Z (tier D, its id) and its squash is git-stamped
  2026-12-13T01:56:30Z, so the 01:30:53Z/02:00:33Z relayed seconds are
  2026-12-13 (B times, D/M date frame; a 2026-12-12 reading would precede
  the row's own filing by hours and is rejected).
- Repo freeze (tier M): this worktree HEAD `5134f49200b3` (committer
  2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z). Every wave249 commit
  cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T02:18:32Z (`date -u`, read this
  session before the first body line).
- Wave249 clocks: cluster = 20 allocated lander squashes
  2026-12-13T01:55:24Z-01:57:47Z (M); relayed flips
  2026-12-13T02:00:00Z-02:01:02Z (B); probes 02:04:48Z + 02:07:27Z (B).
- Payload freeze (tier P): the audited payload
  `studies/git39-wave241-landing-1212.md` records its own wall-clock freeze
  2026-12-13T01:18:33Z at repo HEAD `515968e` (`:99-100`), and its READY
  section quotes the add-commit sha `8917422e8f79...` (381 insertions,
  `:377-380`) whose object this clone proves absent (cat-file exit 128);
  the squash carries the file complete at 407 lines.

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board
read claimed: the board is not in this clone). **D** = row-id decode (first
12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed
payload or sister study. **NIC** = not in clone, named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line (wall clock
2026-12-13T02:18:32Z): `studies/git39-wave249-landing-1212.md` did not
exist in this worktree (`ls` exits 2), `git ls-files studies/ | grep -c
wave249` returns 0, and `git log --all --oneline --grep=t_261213003950b6a40e`
returns exactly 1 line (the audited row's own squash `9ed04fc`, not this
slug), so no row landed this slug first in any branch of this clone. No
stand-down. The brief CHECK was RED first (grep on an absent file, exit 2)
— recorded in CHECK output below.

## Evidence table — audited row t_261213003950b6a40e, git39 (fill20)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:50Z (row-id digits `261213003950`) | D | the row existed from that instant | when git39 claimed it |
| E2 | Claim note | absent in clone; no claim second relayed on the git39 allocation line | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | BURST-404 / mirror leg | not relayed for git39 in this brief (allocation line carries SEEN+READY + done only); no instant relayed | NIC (second) | no pre-READY stall is relayed for this row | any second on the mirror leg, or that no attempt failed unrelayed |
| E4 | SEEN pytest line + READY instant | SEEN+READY 2026-12-13T01:30:53Z, relayed joint instant, git39 named alone on its allocation line; payload CHECK quotes `5093 passed, 4 skipped, 312 xfailed` (`studies/git39-wave241-landing-1212.md:366-369`) | B (instant) + P (pytest line) + M (code form) | the readiness half is a point; SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`) | the split SEEN vs READY inside the fused second, or by whom |
| E5 | Payload freeze | wall freeze 2026-12-13T01:18:33Z at HEAD `515968e`, quoted by the payload itself (`studies/git39-wave241-landing-1212.md:99-100`) | P | the file's CHECK numbers were measured before the relayed READY instant, consistent ordering | a single payload second |
| E6 | READY note + sha | `READY burst/t_261213003950b6a40e <pushed-tip sha>` with add-commit `8917422e8f795ea21d16620d84e5d4fec617fd59` (381 insertions, payload `:377-383`); object fatal in this clone (cat-file exit 128, M) | P + M | a READY note existed naming the first commit carrying the file; the sha is deferred-then-quoted, never resolvable here | the sha's content or second; the pushed tip |
| E7 | Landed squash | `9ed04fc04baffd2232c2aa59cf676da937391071`, parent `78284ee8`, author == committer = landing bot, 2026-12-13T01:56:30Z (2026-12-12T20:56:30-05:00), 1 file +407 (`studies/git39-wave241-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `6c8fe1e5dceae516451252b886602f934f2dbac5` at `9ed04fc` == blob at HEAD `5134f49`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (no builder object survives) |
| E9 | LANDED note / done_at | sha `9ed04fc`, at 2026-12-13T02:00:33Z (`done_at`) | M (sha) + B (at) | the row left the seat at this instant; wave249 flips close at 02:01:02Z | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (measured this session); this brief relays no FIX for git39 (its only other-open line is git5 READY pending) | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 8th of 20 squashes and 8th of 20 relayed flips; squash order == done order 20/20 (recomputed this session) | M + B | the drain is FIFO by commit order with zero overtaking this wave; git39 is early-center, not first or last | seat effort: positions are queue slots |
| E12 | Flip lag | 243 s (squash 01:56:30Z -> `done_at` 02:00:33Z) | M + B | the flip leg's cost; above the wave median lag 221.5 s (n=20, min 195, max 276, mean 231.3) | readiness: it is the tail of the leg, not the latency |
| E13 | READY->LANDED | **1780 s** (01:30:53Z -> 02:00:33Z); M intermediate: 1537 s READY->squash + 243 s flip. Wave legs (17 relayed): min 1276 (git44 outlier), max 1865 (git29), mean 1755.47, median 1780 — git39 is exactly the median | B + M | this row's leg is a point and a representative one | the SEEN/READY split inside the joint relay instant |
| E14 | Row service | filed->READY 3063 s; READY->done 1780 s; filed->done 4843 s (1h20m43s); pre-READY share 63.25%, flip share of READY->done 13.65% | D + B + M | the long pole is pre-READY work+queue (63.25%), unchanged in shape from wave241 | the internal split of the 3063 s (claim/dispatch/work/queue are NIC here) |
| E15 | Refill leg | this fill20b row filed 2026-12-13T02:10:40Z (D) = **607 s** after git39's flip 02:00:33Z (B), 193 s after probe 2 (02:07:27Z, B); probes sat 255 s and 414 s after this flip, both OPEN=0 | D + B | the seat sat idle 607 s while both probes already read OPEN=0 — the third consecutive growth for this seat (362 s wave230 -> 567 s wave241 -> 607 s here) | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | seven links measured in-tree: `studies/git39-wave176-landing-1212.md` <- wave191 <- wave206 <- wave216 <- wave230 <- wave241 (the audited payload) <- this file, each link one landing wave apart | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D,
2026-12-13T00:39:50Z) -> SEEN+READY (B, 2026-12-13T01:30:53Z) = **3063 s**;
READY -> squash (B+M) = **1537 s**; squash -> LANDED note (M+B) = **243 s**;
READY->LANDED (B) = **1780 s (29m40s)**; filing -> LANDED note = **4843 s
(1h20m43s)**, pre-READY share **63.25%**; LANDED 02:00:33Z -> this fill20b
row filed 02:10:40Z = **607 s (10m07s)**; probe 1 -> probe 2 = **159 s**, both
after every flip of the wave (last flip 02:01:02Z, probe 1 at +226 s).

## The twenty allocated legs (wave249, for scale)

Relayed by this brief (B); squash stamps measured in this clone (M). Leg =
relayed SEEN+READY instant -> that row's `done_at`; lag = squash -> done.
Rows sorted by squash stamp (== done order, 20/20):

| Seat | Squash (M, 2026-12-13Z) | done_at (B) | Lag (s) | Leg (s) |
|---|---|---|---:|---:|
| git29 | 01:55:24 | 02:00:00 | 276 | 1865 |
| git40 | 01:55:27 | 02:00:02 | 275 | 1864 |
| git32 | 01:55:46 | 02:00:11 | 265 | 1832 |
| git47 | 01:55:50 | 02:00:13 | 263 | 1819 |
| git41 | 01:55:54 | 02:00:19 | 265 | 1810 |
| git43 | 01:55:58 | 02:00:22 | 264 | 1803 |
| git50 | 01:56:13 | 02:00:27 | 254 | 1792 |
| **git39** | **01:56:30** | **02:00:33** | **243** | **1780** |
| git31 | 01:56:34 | 02:00:35 | 241 | 1778 |
| git36 | 01:56:49 | 02:00:38 | 229 | 1781 |
| git45 | 01:57:06 | 02:00:40 | 214 | 1773 |
| git46 | 01:57:11 | 02:00:43 | 212 | 1776 |
| git34 | 01:57:16 | 02:00:45 | 209 | 1755 |
| git37 | 01:57:21 | 02:00:48 | 207 | 1735 |
| git48 | 01:57:24 | 02:00:51 | 207 | 1707 |
| git38 | 01:57:28 | 02:00:53 | 205 | 1697 |
| git44 | 01:57:32 | 02:00:55 | 203 | 1276 |
| git6 | 01:57:36 | 02:00:58 | 202 | — (no READY relayed) |
| git7 | 01:57:43 | 02:01:00 | 197 | — (no READY relayed) |
| git3 | 01:57:47 | 02:01:02 | 195 | — (no READY relayed) |

Series (recomputed this session from the two tables above): lags n=20,
min 195, max 276, mean 231.3, median 221.5; legs n=17, min 1276, max 1865,
mean 1755.47, median 1780 (git39 exactly). First-ten lag mean 257.5 vs
last-ten 205.1 — a 52.4 s sag, a falling ladder, unlike wave241's flat
239.1/234.2. Squash span 143 s, done span 62 s: flips compressed the queue
by 81 s across twenty steps (~4.3 s/step). READY span over the 17 relayed
legs is 644 s (01:28:55Z-01:39:39Z), of which git44's 01:39:39Z is an
outlier ~7-11 min after the cohort; excluding git44 the READY span is
221 s and the span difference (done minus READY) is -159 s, or -582 s
including git44. Latencies fall by that span arithmetic, not by seat speed.

## Findings

**F1 — The point replaced the band again, for 17 of 20 seats.** Wave241's
git39 leg was a point (1064 s); this wave git39's leg is a point too
(1780 s = 1537 s READY->squash, M intermediate, + 243 s flip). But three
allocation lines (git3/git6/git7, the SL-PLAN round-39 rows) relay done
seconds only, no SEEN+READY instant, so their legs stay NIC here — against
wave241 where the brief relayed instants for 20/20. The hub can carry the
instant; the code that reads notes still cannot keep it — `notes_of` drops
`at` (`burst/supervisor.py:102-106`, M at HEAD, last touch 2026-12-12).
Prose relay is adoption of the lesson's letter, not its mechanism, and
this wave the prose itself thinned from 20/20 to 17/20.

**F2 — git39 is the wave's median seat in the leg.** Position 8/20 in
squash order and 8/20 in done order, leg 1780 s = the exact cohort median
(n=17; excluding git44's outlier leg the median is 1780.5 s), lag 243 s vs
median 221.5. Nothing about this row's landing is exceptional; that is the
finding — the audit relay's seventh link is a representative draw, so fleet
lessons drawn from it transfer to the cohort, as in wave241 (position 6,
leg +11 s off median).

**F3 — Order concordance is exact again, and the lag ladder falls.**
Squash order == done order 20/20 (table above, M vs B). The lander's queue
is FIFO at the flip boundary again. New this wave: lags fall monotonically
through the drain (first-ten mean 257.5 s -> last-ten 205.1 s, min is the
last squash git3 at 195 s), where wave241's ladder was flat. A level alarm
on lag would false-alarm the head (276 s) and miss the tail's direction;
the sign carries the signal.

**F4 — First-try is a bounded negative, measured for this row.** Exactly
one commit in `--all` names t_261213003950b6a40e (measured this session),
the squash carries one payload file, and this brief relays no FIX for
git39, so the K05 hold never armed. The contrast form is the predecessor
wave's git23 FIX chain (F5 of wave241). A FIX with no new commit remains
invisible — stated, not rounded up.

**F5 — Pre-READY time is 63.25% of this row's age; the flip is 5.02%.**
Work+queue is 3063 s of 4843 s (E14); none of it precedes even the
SEEN+READY relay in a splittable way (claim/work split NIC, E2/E3).
Optimising the flip buys at most ~243 s on a ~1.35-hour row. The ratio is
smaller than wave247 git35's 73.3% pre-READY share but the same shape:
the landing leg is the tail, not the row.

**F6 — The refill leg grew a third time: 607 s, probes at +255/+414 s.**
This fill20b row filed 607 s after git39's flip (E15), 193 s after probe 2;
both probes already read OPEN=0, identical zero-set. Same-seat history:
362 s (wave230, probes +43/+193) -> 567 s (wave241, probes +210/+371) ->
607 s here (probes +255/+414). The leader sees the flip event (it posts
the LANDED note); the refill does not use it. Recoverable here: 607 s of
seat-time for this seat alone, zero new tool needed to key on the event
the supervisor already emits. The wave241 and wave247 sister winners for
this lesson remain unadopted at this freeze (M: `burst/supervisor.py`
unchanged since 2026-12-12T13:03:39-05:00; no flip-keyed refill in the
tree measured).

**F7 — The READY sha is a dead pointer by construction, again.** The
audited payload's READY section states the line and the sha are never the
same object: the sha names the first complete commit (`8917422...`,
381 insertions) while the measured CHECK numbers land in a follow-up; the
squash carries 407 lines. At landing the lander rewrites the commit anyway,
so neither builder object survives in the clone (M: `8917422...` cat-file
exit 128). The only resolvable READY->LANDED carrier at flip time is the
LANDED note itself, which already posts the squash sha.

**F8 — git44's 1276 s leg is a relay artifact until proven otherwise, and
the audit chain is seven links deep.** git44's relayed SEEN+READY
(01:39:39Z, with a sha relayed) is ~7-11 minutes after every sibling's,
yet its squash is 17th and its done is 17th with a mid-pack lag (203 s).
Either git44 genuinely finished ~8 minutes after the cohort, or its READY
relay lagged its readiness; the B/M evidence here cannot split those
(same shape as wave241's git41 outlier). Separately: 19 of 20 allocated
squashes land `studies/*.md`; seat git39's chain is wave176 <- wave191 <-
wave206 <- wave216 <- wave230 <- wave241 <- this file (E16). Under C14 a
study row is evidence, never a ship that beat live on unseen weeks;
"scoped landed >=1098" is a land-rate meter, not gain.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-13. Every wave241 sister winner is
re-checked for adoption at this freeze (M): lesson 1 (refill on the flip
event) — **unadopted**, sixth consecutive counter-example across fills
(F6, leg grew 567 -> 607 s); lesson 2 (READY instant relayed, then kept in
code) — **regressed in prose**: 17/20 instants relayed this wave vs 20/20
in wave241 (git3/git6/git7 done-only, F1), and `notes_of` still drops `at`;
lesson 3 (rewrite dead READY sha to the squash sha) — **unadopted** (F7);
lesson 4 (lag-direction alarm) — **unadopted in code**, and this wave's
ladder falls (257.5 -> 205.1, F3), so a level alarm would false-alarm the
276 s head; lesson 5 (count seats from the M-tier cluster, keep C14
classes apart) — **adopted by the studies, not code**.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F6: this seat sat idle 607 s while probes at +255 s and +414 s already read OPEN=0; refill came 193 s after probe 2. Recoverable per wave: minutes x seats, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Relay the SEEN+READY instant on EVERY allocation line (17/20 this wave — git3/git6/git7 done-only), then write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time (and stop dropping `at` in `notes_of`).** F1: the prose thinned against wave241's 20/20; the code path still discards the field the board already stores. | 5 | 5 | 4 | **4.70** |
| 3 | **Quote the span difference (done span minus READY span) before any latency comparison: -159 s excluding git44's outlier (-582 s including it), done span 62 s vs READY span 221 s/644 s, so latencies fall by construction and git39's median 1780 s is a position, not a speed reading.** F2/F8. | 5 | 5 | 4 | **4.70** |
| 4 | **At flip time, rewrite the dead READY sha to the squash sha in the LANDED note.** F7: the payload itself proves READY sha and landed object are never the same commit (builder object exit 128); the lander already posts the squash sha at the flip, so the resolvable chain costs one line. | 4 | 5 | 5 | **4.60** |
| 5 | **Publish the per-pass lag/leg ladder and alarm on the direction sign, never on the level; grade first-try in the bounded form (commits naming the row + "FIX rounds: none in evidence").** F3/F4: lags fall 257.5 -> 205.1 across halves; a level alarm false-alarms the head. | 4 | 5 | 4 | **4.30** |

Winner, the first executable step: in `burst/supervisor.py`'s flip
handling — the same code path that posts the LANDED note — file the seat's
next row on that event; until it ships, the leader's refill follows the
flip directly: this wave's git39 seat sat zero for 607 s behind a probe
pair that postdated every flip, the third consecutive growth of that leg
for this seat. It is the only lesson that returns measured seconds on the
very next wave; lessons 2-4 make the readiness leg, the span arithmetic
and the READY chain mechanical at the flip that already happens; lesson 5
keeps the reporting honest about the ladder and the bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20b brief (t_2612130210407b261d): twenty `done_at` seconds 02:00:00Z-02:01:02Z with git39 SEEN+READY 01:30:53Z and done 02:00:33Z, 17 relayed READY seconds, two probes 02:04:48Z + 02:07:27Z OPEN=0 each identical, scoped landed >=1098 (cycle249), other-open git5 READY pending | 2026-12-13 | B (0d) brief tool | E4/E9/E11-E13/E15, legs table, F1/F4/F6/F8 |
| S2 | Git replay in this clone (this session): squash `9ed04fc` (parent `78284ee8`, author == committer = landing bot, 2026-12-13T01:56:30Z, 1 file +407, blob `6c8fe1e5` at commit == at HEAD `5134f49`, ancestor exit 0, row-id grep 1 hit); builder object `8917422...` cat-file exit 128; HEAD `5134f49` 2026-12-13T02:16:05Z; all twenty allocated squash stamps 01:55:24Z-01:57:47Z | 2026-12-13 | M (0d) | E6-E13/E16, legs table, F2-F5/F7/F8 |
| S3 | Landed payload `studies/git39-wave241-landing-1212.md` (quoted): wall freeze 2026-12-13T01:18:33Z at HEAD `515968e` (`:99-100`), its READY->LANDED point 1064 s and refill 567 s for its audited row, READY section (`:377-383`) naming add-commit `8917422e8f79...` at 381 insertions and deferring CHECK numbers to a follow-up, pytest line (`:366-369`) | 2026-12-13 | P (0d) | E5/E6/E13/E15, F1/F6/F7; wave241 adoption baseline |
| S4 | Sister fill21 method `studies/git35-wave247-landing-1212.md` (2026-12-12): span-difference discipline, bounded first-try grading, refill-on-flip winner re-checked unadopted there too; and `studies/git33-wave247-landing-1212.md` (2026-12-13) for the same wave's chain form | 2026-12-12 | method (1d, 2y class) | F2/F4/F6; ranking rules 3/5; adoption checks |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12T13:03:39-05:00); SEEN-then-READY writers (`burst/supervisor.py:537-538`); lander gate `superleader/land_gate.py:110-143` (last touch 2026-12-09) | 2026-12-13 | M (0d) tool | E2/E4/E10, F1/F6; adoption checks |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` (last touch 2026-12-11, read this session) | 2026-12-10 | method (3d, 2y class) | E1/E14/E15 filing instants, brief-freeze date frame |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; last touch 2026-12-10, read this session) | 2026-12-10 | tool (3d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (>= 5 required). Proven
math (not counted as sources): interval, span, lag, leg, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, SEEN+READY and probe seconds are brief-relayed (B) from a
  single seat's copy of this fill20b brief; the relayed clock times carry
  no date, and the 2026-12-13 date frame is forced by the D/M filing and
  squash stamps (stated in Freeze times). A relay slip moves the 243 s
  lag, the 1780 s leg and the 607 s refill by the same delta, never a
  squash stamp. Sister wave249 studies may relay the same seconds from
  the same brief — corroboration, not independent hub verification.
- READY->LANDED (1780 s) rests on one joint SEEN+READY relay instant: it
  cannot separate the SEEN second from the READY second (notably for
  F8's git44 outlier), and if the relay instant were the SEEN note rather
  than the READY note, the true READY leg would be shorter by the
  SEEN->READY gap. The M-tier squash intermediate (1537 s) is unaffected.
- Three legs (git3/git6/git7) have no relayed READY second at all: their
  legs are NIC, not zero, and the n=17 series statistics (median 1780 s,
  span 644 s) carry that absence explicitly. Excluding git44 instead, the
  READY span is 221 s — both spans are quoted wherever used.
- The READY sha `8917422...` is a dead pointer in this clone (cat-file
  exit 128, M) by the payload's own construction (F7); the pushed builder
  tip is unknown here, and E12/E13 do not depend on it.
- First-try is a bounded negative for this row; a FIX with no new commit
  is invisible to git. If a hub FIX note existed for git39, E10 flips
  without touching any M-tier leg.
- Filing instants rest on the row-id decode (S6); a board `created_at`
  differing by minutes would move the 4843 s age and the 607 s refill
  leg, not any squash stamp.
- Freeze 2026-12-13T02:18:32Z at HEAD `5134f49`: a post-freeze commit
  touching `studies/git39-wave241-landing-1212.md` would break the
  blob-identity leg (E8) and must be re-measured before reusing it.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from
  FILES below.

## FILES

- studies/git39-wave249-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this
  session): `ls studies/git39-wave249-landing-1212.md` -> `No such file or
  directory`, exit 2 (the file is the thing being built).
- Brief CHECK on the committed state of `12db54e` (checker sub-agent run,
  2026-12-13, verbatim): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave249-landing-1212.md` -> `41`, exit 0 (>= 5, Done-when 1).
- Freshness on the same committed state (verbatim):
  `python3 tools/study_freshness_check.py
  studies/git39-wave249-landing-1212.md` ->
  `studies/git39-wave249-landing-1212.md: dated=18 oldest=2026-12-09
  reference=2026-12-13`, exit 0, no STALE line.
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  176.94s (0:02:56)`, exit 0. This row adds one markdown file and changes
  no code, no test and no module, so the suite is the baseline suite.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json`
  and nothing else (the pre-existing harness edit, excluded per FILES);
  `git show --stat HEAD` on `12db54e` -> `1 file changed, 388
  insertions(+)`. This annotation commit touches only this studies file —
  no code, no tests, no module — adds date-bearing lines and removes none,
  so the grep count on this state is >= 41 and the suite line still holds.
  The pushed tip sha is read live from `git rev-parse HEAD` after push,
  exactly like every other number in this row.

## READY note (for row t_2612130210407b261d; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_2612130210407b261d`. Add-commit sha (immutable, the commit
that first added this file):
`12db54e0670299b19858b6210ddab8addf529994` (1 file, 388 insertions); this
final annotation commit records the measured CHECK outputs above, so it is
the row's tip, not the add-commit. Note text to post on the hub after
push: `READY burst/t_2612130210407b261d <sha from git rev-parse HEAD>` —
the study file `studies/git39-wave249-landing-1212.md` added on this
branch (one file; the harness `opencode.json` edit excluded, see FILES).
Brief CHECK, freshness tool and full-suite outputs go on the row note
with the READY, per Done-when 3. Stand-down check (done-when 0): the slug
was absent on this base (`ls` exit 2 and `wave249` returns 0 hits, measured
this session before the first body line), so no sibling row's landing
stands this row down.
