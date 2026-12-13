# git39 wave241 landing 1212: fill13 row t_26121222051953166e SEEN+READY 2026-12-13T00:12:39Z -> squash 5cd7b1c 00:26:31Z -> LANDED 00:30:23Z, flip lag 232 s, READY->LANDED 1064 s, position 6 of 20 in both squash and done order, refill 567 s after its flip with both probes (+210 s, +371 s) already OPEN=0

Slug: `git39-wave241-landing-1212` · Date: 2026-12-13 · Seat: git39 · This row:
t_261213003950b6a40e (SL-GOAL fill20, cycle241) · Audited row:
t_26121222051953166e (SL-GOAL fill13, cycle230) · Vehicle landed by the
audited row: `studies/git39-wave230-landing-1212.md` (squash `5cd7b1c`,
1 file +395, lander-rewritten).

FILES: studies/git39-wave241-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_26121222051953166e (fill13,
  brief `done_at` 2026-12-13T00:30:23Z — time of day relayed, date fixed by
  the filing->squash order below): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources + a ranked fleet lesson (first = do first). One file only;
  stand down first if the slug landed from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload
  `studies/git39-wave230-landing-1212.md` (2026-12-12) fixed the M/B/D/P
  provenance split, the payload-freeze bound, and a banded READY->LANDED
  ([187, 1898] s) because that brief relayed no SEEN+READY instant for
  git39; this brief does relay one (00:12:39Z), so the band collapses to a
  B-tier point (1064 s) whose squash intermediate (832 s) is git-measurable.
  New here, measurable nowhere earlier: (a) git39 sits 6th of 20 in BOTH
  squash order and relayed done order, and the two orders are identical
  20/20 — the drain is FIFO with no overtaking in this wave; (b) the wave's
  READY legs cluster at a median of 1053 s with git41 a 425 s outlier whose
  relayed READY (00:24:34Z) postdates every sibling's, so the leg measures
  readiness-to-burst-wait, not builder effort; (c) the refill leg for this
  seat grew from 362 s (wave230) to 567 s, with both probes after the flip.
- **DATA:** (a) brief clocks (B): audited row done 00:30:23Z; SEEN+READY
  00:12:39Z; nineteen sibling done seconds 00:29:57Z-00:31:39Z and their
  SEEN+READY instants 00:10:04Z-00:24:34Z; leader probes 00:33:53Z +
  00:36:34Z OPEN=0 each, identical; scoped landed >=1046 (cycle241); other
  open: git15/git42 todo-READY pending, git23 FIX round-2 landed 00:31:36Z.
  (b) measured in this clone (M): squash `5cd7b1c` (parent `46266df3` =
  git10's wave228 squash, author == committer = landing bot,
  2026-12-13T00:26:31Z, 1 file +395, blob `35884c54` at the commit == at
  HEAD `515968e`, ancestor exit 0, row-id grep in `--all` exactly 1);
  READY/promised builder objects `fd8ec60...` and the wave230 payload's
  quoted `88c77141...` fatal; all twenty allocated squashes resolve with
  UTC stamps 00:25:43Z-00:27:48Z. (c) code read at HEAD (M): `notes_of`
  drops note `at` (`burst/supervisor.py:102-106`), READY grammar
  `READY <branch> <sha12>` (`superleader/ready_note.py:49-65`),
  `tools/` holds `study_freshness_check.py` only (no study-door test file).
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per
  cell; (3) READY->LANDED as a B point (1064 s) with its M intermediate
  (832 s to squash, 232 s flip), never blended; (4) first-try as a bounded
  negative (commit count measured for the audited row); (5) wave position
  and order concordance (6/20 both orders, orders identical 20/20);
  (6) refill leg for this seat on one clock (567 s after its own flip);
  (7) findings; (8) >=5 dated sources; (9) ranked lessons with each
  wave230 winner re-checked for adoption; (10) brief CHECK, freshness tool
  and full suite via the checker sub-agent, output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the
  pre-existing harness `opencode.json` edit, present at freeze, is excluded
  per the seat precedent); evidence table with row id + timestamps and
  stated freezes; >=5 dated sources inside their classes; ranked conclusion
  with a named first step; brief CHECK >=5 with its own output pasted;
  suite green.

## Question

The 2026-12-13T00:29:57Z-00:31:39Z burst landing wave landed twenty
allocated squashes (plus git23's code row) and zeroed twenty seats, git39's
among them, by landing fill13 row t_26121222051953166e. What does that
row's note chain prove — claim/SEEN, READY at/by/sha, LANDED sha/at — what
is the READY->LANDED latency, was it first-try, where does it sit in the
wave241 drain, and what should the fleet do first for the next wave?

Answer in its own terms: unlike wave230 (words only for git39), this wave's
landing half and readiness half are both bracketed by measured legs — the
squash `5cd7b1c` at 2026-12-13T00:26:31Z and the relayed SEEN+READY instant
00:12:39Z give **READY->LANDED = 1064 s** (B-tier endpoints, M-tier squash
832 s in, flip lag 232 s out), first-try in evidence (exactly one commit
names the row, no FIX relayed for git39). The one rule that decides what to
do first is **H01**: a READY or blocked row frees its seat, and this seat
was refilled 567 s after its flip — from a probe pair (00:33:53Z, 00:36:34Z)
that sat 210 s and 371 s AFTER that flip — file the next row from the
LANDED event the supervisor already posts, never from the census probe.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill20 brief for row t_261213003950b6a40e,
  filed 2026-12-13T00:39:50Z (tier D, row-id decode `261213003950`). It
  relays twenty `done_at` seconds 2026-12-13T00:29:57Z-00:31:39Z, frames
  the wave as 00:29:57Z-00:31:39Z zeroing twenty seats, and quotes two
  leader probes 00:33:53Z + 00:36:34Z with OPEN=0 each, identical. The
  relayed clock times carry no date; the date is forced: the audited row
  was filed 2026-12-12 (its id) and its squash is git-stamped
  2026-12-13T00:26:31Z, so the 00:12:39Z/00:30:23Z relayed seconds are
  2026-12-13 (B times, D/M date frame; a 2026-12-12 reading would precede
  the row's own filing by hours and is rejected).
- Repo freeze (tier M): this worktree HEAD `515968e353b5` (committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z). Every wave241 commit
  cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T01:18:33Z (`date -u`, read this
  session before the first body line).
- Wave241 clocks: cluster = 20 allocated lander squashes
  2026-12-13T00:25:43Z-00:27:48Z (M); relayed flips
  2026-12-13T00:29:57Z-00:31:39Z (B); probes 00:33:53Z + 00:36:34Z (B).
- Payload freeze (tier P): the audited payload
  `studies/git39-wave230-landing-1212.md` records its own wall-clock freeze
  2026-12-13T00:04:55Z at repo HEAD `ba8c4b8`, and its READY section quotes
  the add-commit sha `fd8ec60ff9ce...` (371 insertions) whose object this
  clone proves absent; the squash carries the file complete at 395 lines.

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board
read claimed: the board is not in this clone). **D** = row-id decode (first
12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed
payload or sister study. **NIC** = not in clone, named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line (wall clock
2026-12-13T01:18:33Z): `studies/git39-wave241-landing-1212.md` did not
exist in this worktree (`ls` exits 1), `git ls-files studies/ | grep -c
wave241` returns 0, and `git log --all --oneline --grep=t_261213003950b6a40e`
returns 0 lines, so no row landed this slug first in any branch of this
clone. No stand-down. The brief CHECK was RED first (grep exit 2, file
absent) — recorded in CHECK output below.

## Evidence table — audited row t_26121222051953166e, git39 (fill13)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:05:19Z (row-id digits `261212220519`) | D | the row existed from that instant | when git39 claimed it |
| E2 | Claim note | absent in clone | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | BURST-404 / mirror leg | not relayed for git39 in this brief (the wave230 payload records its audited row's BURST-404 origin, P); no instant relayed | B (words, prior wave) + NIC (second) | the mirror/todo leg is a prior-wave property, not re-asserted here | any second on this leg in wave241 |
| E4 | SEEN pytest line + READY instant | SEEN+READY 2026-12-13T00:12:39Z, relayed joint instant, git39 named alone on its allocation line | B | the readiness half is a point this wave, not wave230's band; the SEEN second cannot be separated from the READY second | by whom, or the split SEEN vs READY |
| E5 | Payload freeze | reads/wall freeze 2026-12-13T00:04:55Z at HEAD `ba8c4b8`, quoted by the payload itself (`studies/git39-wave230-landing-1212.md:103-104`) | P | the file's CHECK numbers were measured before the relayed READY instant, consistent ordering | a single payload second |
| E6 | READY note + sha | `READY burst/t_26121222051953166e <pushed-tip sha>` with add-commit `fd8ec60ff9ce00d6ae16a205ea4c414c94406d70` (371 insertions, payload `:366-382`); object fatal in this clone (M) | P + M | a READY note existed naming the first commit carrying the file complete; the sha is deferred-then-quoted, never resolvable here | the sha's content or second; the pushed tip |
| E7 | Landed squash | `5cd7b1c39ee2b262f64815996cb7796ce6cca6c4`, parent `46266df3` (git10's wave228 squash), author == committer = landing bot, 2026-12-13T00:26:31Z (2026-12-12T19:26:31-05:00), 1 file +395 (`studies/git39-wave230-landing-1212.md`) | M | the row's payload, identity and single file; a linear chain position (parent is the prior allocated squash in file order, no merge) | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `35884c54a05cafe0caca384930f630f21a2eca53` at `5cd7b1c` == blob at HEAD `515968e`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (no builder object survives) |
| E9 | LANDED note | sha `5cd7b1c`, at 2026-12-13T00:30:23Z (`done_at`) | M (sha) + B (at) | the row left the seat at this instant; wave241 flips close at 00:31:39Z | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (measured this session); this brief relays no FIX for git39 (git23's FIX round is relayed separately as other-open) | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 6th of 20 squashes and 6th of 20 relayed flips; squash order == done order 20/20 (M stamps vs B seconds, recomputed this session) | M + B | the drain is FIFO by commit order with zero overtaking this wave; git39 is early-dead-center, not first or last | seat effort: positions are queue slots |
| E12 | Flip lag | 232 s (squash 00:26:31Z -> `done_at` 00:30:23Z) | M + B | the flip leg's cost; near the wave median lag 235.5 s (n=20, min 231, max 254, mean 236.65) | readiness: it is the tail of the leg, not the latency |
| E13 | READY->LANDED | **1064 s** (00:12:39Z -> 00:30:23Z); M intermediate: 832 s READY->squash + 232 s flip. Wave legs (B+M): n=20, min 425 (git41), max 1193 (git49), mean 1008.15, median 1053 — git39 is +11 s off the median | B + M | this row's leg is a point (wave230's [187, 1898] s band is closed by the relayed instant) and a representative one | the SEEN/READY split inside the joint relay instant |
| E14 | Row service | filed->squash 8472 s (2h21m12s); flip 232 s; age 8704 s (2h25m04s); pre-squash share 97.33% | D + M + B | the flip is 2.67% of the row — the long pole is pre-squash work+queue, unchanged in shape | the internal split of the 8472 s (claim/dispatch/work/queue are NIC here) |
| E15 | Refill leg | this fill20 row filed 2026-12-13T00:39:50Z (D) = **567 s** after git39's flip 00:30:23Z (B), 196 s after probe 2 (00:36:34Z, B); probes sat 210 s and 371 s after this flip, both OPEN=0 | D + B | the seat sat idle 567 s while both probes already read OPEN=0 — longer than wave230's 362 s for the same seat | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | six links measured in-tree: `studies/git39-wave176-landing-1212.md` <- wave191 <- wave206 <- wave216 <- wave230 (the audited payload) <- this file, each link one landing wave apart | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D,
2026-12-12T22:05:19Z) -> SEEN+READY (B, 2026-12-13T00:12:39Z) = **7640 s**;
READY -> squash (B+M) = **832 s**; squash -> LANDED note (M+B) = **232 s**;
READY->LANDED (B) = **1064 s (17m44s)**; filing -> LANDED note = **8704 s
(2h25m04s)**, flip share **2.67%**; LANDED 00:30:23Z -> this fill20 row
filed 00:39:50Z = **567 s (9m27s)**; probe 1 -> probe 2 = **161 s**, both
after every flip of the wave (last flip 00:31:39Z, probe 1 at +134 s).

## The twenty allocated legs (wave241, for scale)

Relayed by this brief (B); squash stamps measured in this clone (M). Leg =
relayed SEEN+READY instant -> that row's `done_at`; lag = squash -> done.
Rows sorted by squash stamp (== done order, 20/20):

| Seat | Squash (M, 2026-12-13Z) | done_at (B) | Lag (s) | Leg (s) |
|---|---|---|---:|---:|
| git49 | 00:25:43 | 00:29:57 | 254 | 1193 |
| git17 | 00:25:50 | 00:30:01 | 251 | 1106 |
| git33 | 00:26:09 | 00:30:06 | 237 | 1095 |
| git9 | 00:26:16 | 00:30:11 | 235 | 1082 |
| git10 | 00:26:25 | 00:30:19 | 234 | 1083 |
| **git39** | **00:26:31** | **00:30:23** | **232** | **1064** |
| git36 | 00:26:34 | 00:30:28 | 234 | 1054 |
| git8 | 00:26:39 | 00:30:35 | 236 | 1056 |
| git40 | 00:26:42 | 00:30:41 | 239 | 1058 |
| git5 | 00:26:48 | 00:30:47 | 239 | 1053 |
| git35 | 00:26:56 | 00:30:49 | 233 | 1053 |
| git7 | 00:27:02 | 00:30:54 | 232 | 1053 |
| git32 | 00:27:09 | 00:31:05 | 236 | 1044 |
| git6 | 00:27:16 | 00:31:10 | 234 | 1016 |
| git34 | 00:27:23 | 00:31:16 | 233 | 990 |
| git31 | 00:27:27 | 00:31:23 | 236 | 976 |
| git38 | 00:27:32 | 00:31:28 | 236 | 957 |
| git37 | 00:27:37 | 00:31:34 | 237 | 905 |
| git23 | 00:27:42 | 00:31:36 | 234 | 900 |
| git41 | 00:27:48 | 00:31:39 | 231 | 425 |

Series (recomputed this session from the two tables above): lags n=20,
min 231, max 254, mean 236.65, median 235.5; legs n=20, min 425, max 1193,
mean 1008.15, median 1053. First-ten lag mean 239.1 vs last-ten 234.2 — a
4.9 s sag, inside the series noise, not a wave216-style rising ladder.
Squash span 125 s, done span 102 s: flips compressed the queue by 23 s
across twenty steps (~1.2 s/step), same sign as wave230's close.

## Findings

**F1 — The point replaced the band, in prose only.** Wave230's git39 leg
was words only with a [187, 1898] s band; this brief relays a joint
SEEN+READY instant for git39 and for all nineteen allocated siblings, so
READY->LANDED is a B-tier point (1064 s) with an M-tier intermediate
(832 s to the squash). The hub can carry the instant; the code that reads
notes still cannot keep it — `notes_of` drops `at`
(`burst/supervisor.py:102-106`, M at HEAD), and `supervisor.py`'s last
touch (2026-12-12T13:03:39-05:00) predates this wave. Prose relay is
adoption of the lesson's letter, not its mechanism.

**F2 — git39 is the wave's median seat in both legs.** Position 6/20 in
squash order and 6/20 in done order, lag 232 s vs median 235.5, leg 1064 s
vs median 1053 (E11-E13). Nothing about this row's landing is exceptional;
that is the finding — the audit relay's sixth link is a representative
draw, so fleet lessons drawn from it transfer to the cohort, unlike
wave230 where git39 closed the cluster.

**F3 — Order concordance is exact: squash order == done order 20/20.**
Every flip preserves commit order (table above, M vs B). The lander's
queue is FIFO at the flip boundary this wave; a seat's position is set at
squash time and never improves. (git23, a code row with a FIX round,
sits 19th in both orders — its re-READY at 00:16:36Z is the latest
non-outlier readiness relay, B.)

**F4 — First-try is a bounded negative, measured for this row.** Exactly
one commit in `--all` names t_26121222051953166e (measured this session),
the squash carries one payload file, and this brief relays no FIX for
git39, so the K05 hold never armed. The same brief relays git23's full
FIX chain as other-open evidence that the hold is live for rows that earn
it. A FIX with no new commit remains invisible — stated, not rounded up.

**F5 — Pre-squash time is 97.33% of this row's age; the flip is 2.67%.**
Work+queue is 8472 s of 8704 s (E14); 7640 s of that precedes even the
SEEN+READY relay. Optimising the flip buys at most ~232 s on a
~2.4-hour row. The ratio matches wave230's 97.91% for this seat — a
structural constant of study rows across cycles, not a wave property.

**F6 — The refill leg grew: 567 s, probes at +210/+371 s.** This fill20
row filed 567 s after git39's flip (E15), 196 s after probe 2; both
probes already read OPEN=0. Wave230's same-seat leg was 362 s with probes
at +43/+193 s. The leader sees the flip event (it posts the LANDED note);
the refill does not use it. Recoverable here: 567 s of seat-time for this
seat alone, zero new tool needed to key on the event the supervisor
already emits. The wave216b and wave230 sister winners for this lesson
remain unadopted at this freeze (M: `burst/supervisor.py` unchanged since
2026-12-12T13:03:39-05:00; no flip-keyed refill in the tree measured).

**F7 — The READY sha is a dead pointer by construction, again.** The
audited payload's READY section states the line and the sha are never the
same object: the sha names the first complete commit (`fd8ec60...`,
371 insertions) while the measured CHECK numbers land in a follow-up;
the squash carries 395 lines. At landing the lander rewrites the commit
anyway, so neither builder object survives in the clone (M: `fd8ec60...`
fatal, `88c77141...` fatal). The only resolvable READY->LANDED carrier at
flip time is the LANDED note itself, which already posts the squash sha.

**F8 — The audit chain is six links deep and this wave carried one code
row in twenty.** Nineteen of twenty allocated squashes land
`studies/*.md` (M via the table above); git23's `a7946bc` is code (B/M).
Seat git39's chain: wave176 <- wave191 <- wave206 <- wave216 <- wave230 <-
this file (E16). Under C14 a study row is evidence, never a ship that
beat live on unseen weeks; "scoped landed >=1046" is a land-rate meter,
not gain.

**F9 — git41's 425 s leg is a relay artifact until proven otherwise.** Its
relayed SEEN+READY (00:24:34Z) is ~8 minutes after every sibling's, yet
its squash is last and its done is last with the wave's shortest lag
(231 s). Either git41 genuinely finished ~8 minutes after the cohort, or
its READY relay lagged its readiness; the B/M evidence here cannot split
those. Named as the series outlier (next-shortest leg 900 s) and excluded
from no series — medians carry it honestly.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-13. Every wave230 sister winner is
re-checked for adoption at this freeze (M): lesson 1 (refill on the flip
event) — **unadopted**, fifth consecutive counter-example across fills
(F6, leg grew 362 -> 567 s); lesson 2 (READY instant relayed, then in the
LANDED note) — **partially adopted in prose**: this brief relays instants
for 20/20 allocated rows including git39 (F1), but `notes_of` still drops
`at` and the LANDED note gains no instant; lesson 3 (rewrite dead READY
sha to the squash sha) — **unadopted** (F7); lesson 4 (lag-direction
alarm) — **unadopted in code**, and this wave's ladder is flat
(first-ten 239.1 vs last-ten 234.2, F3 table), so a level alarm would
false-alarm on the 254 s head; lesson 5 (count seats from the M-tier
cluster, keep C14 classes apart) — **adopted by the studies, not code**.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F6: this seat sat idle 567 s while probes at +210 s and +371 s already read OPEN=0; refill came 196 s after probe 2. Recoverable per wave: minutes x seats, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Keep the per-row SEEN+READY instant relay for EVERY allocated row, then write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time (and stop dropping `at` in `notes_of`).** F1: prose now carries 20/20 instants including BURST-404/todo legs; the code path still discards the field the board already stores. | 5 | 5 | 4 | **4.70** |
| 3 | **At flip time, rewrite the dead READY sha to the squash sha in the LANDED note.** F7: the payload itself proves READY sha and landed object are never the same commit; the lander already posts the squash sha at the flip, so the resolvable chain READY->LANDED costs one line. | 4 | 5 | 5 | **4.60** |
| 4 | **Publish the per-pass lag/leg ladder with both cadences and alarm on the direction sign, never on the level.** Wave241 table: lags flat 231-254 s (first-ten 239.1, last-ten 234.2), legs 425-1193 s with git41 an outlier (F9); a level alarm false-alarms the head or the outlier. | 4 | 5 | 4 | **4.30** |
| 5 | **Count zeroed seats and order from the M-tier squash cluster, then relay; keep evidence and gain as two classes (C14).** F8: 20 allocated squashes measured in-clone, orders concordant 20/20 (F3); 19/20 studies, "scoped landed >=1046" is a meter, not gain. | 4 | 4 | 5 | **4.10** |

Winner, the first executable step: in `burst/supervisor.py`'s flip
handling — the same code path that posts the LANDED note — file the
seat's next row on that event; until it ships, the leader's refill
follows the flip directly: this wave's git39 seat sat zero for 567 s
behind a probe pair that postdated every flip. It is the only lesson
that returns measured seconds on the very next wave; lessons 2-3 make
the readiness leg and the READY chain mechanical at the flip that
already happens; lessons 4-5 keep the reporting honest about the
cluster, the outlier, and the classes.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20 brief (t_261213003950b6a40e): twenty `done_at` seconds 00:29:57Z-00:31:39Z with git39 SEEN+READY 00:12:39Z and done 00:30:23Z, two probes 00:33:53Z + 00:36:34Z OPEN=0 each identical, scoped landed >=1046 (cycle241), other-open git15/git42 todo-READY and git23 FIX round-2 landed 00:31:36Z | 2026-12-13 | B (0d) brief tool | E4/E9/E11-E13/E15, legs table, F1/F4/F6/F9 |
| S2 | Git replay in this clone (this session): squash `5cd7b1c` (parent `46266df3`, author == committer = landing bot, 2026-12-13T00:26:31Z, 1 file +395, blob `35884c54` at commit == at HEAD `515968e`, ancestor exit 0, row-id grep 1 hit); builder objects `fd8ec60...`/`88c77141...` fatal; HEAD `515968e` 2026-12-13T01:10:19Z; all twenty allocated squash stamps 00:25:43Z-00:27:48Z | 2026-12-13 | M (0d) | E6-E13/E16, legs table, F2-F5/F7/F8 |
| S3 | Landed payload `studies/git39-wave230-landing-1212.md` (quoted): wall freeze 2026-12-13T00:04:55Z at HEAD `ba8c4b8` (`:103-104`), its banded READY->LANDED [187, 1898] s for its audited row (`:149`), READY section (`:366-382`) naming add-commit `fd8ec60ff9ce...` at 371 insertions and deferring CHECK numbers to a follow-up | 2026-12-12 | P (1d) | E5/E6/E13, F1/F7; wave230 adoption baseline |
| S4 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12T13:03:39-05:00); READY grammar `READY <branch> <sha12>` (`superleader/ready_note.py:49-65`, last touch 2026-12-08) | 2026-12-13 | M (0d) tool | E2/E6, F1/F7; adoption checks |
| S5 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` (present at HEAD, read this session) | 2026-12-10 | method (3d, 2y class) | E1/E14/E15 filing instants, brief-freeze date frame |
| S6 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; read this session) | 2026-12-10 | tool (3d) | source classes; CHECK |

Dated tally: S1-S6 = 6 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (>= 5 required). Proven
math (not counted as sources): interval, span, lag, leg, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, SEEN+READY and probe seconds are brief-relayed (B) from a
  single seat's copy of this fill20 brief; the relayed clock times carry
  no date, and the 2026-12-13 date frame is forced by the D/M filing and
  squash stamps (stated in Freeze times). A relay slip moves the 232 s
  lag, the 1064 s leg and the 567 s refill by the same delta, never a
  squash stamp. Sister wave241 studies may relay the same seconds from
  the same brief — corroboration, not independent hub verification.
- READY->LANDED (1064 s) rests on one joint SEEN+READY relay instant: it
  cannot separate the SEEN second from the READY second (notably for F9's
  git41 outlier), and if the relay instant were the SEEN note rather than
  the READY note, the true READY leg would be shorter by the SEEN->READY
  gap. The M-tier squash intermediate (832 s) is unaffected.
- The READY sha `fd8ec60...` is a dead pointer in this clone (object
  fatal, M) by the payload's own construction (F7); the pushed builder
  tip is unknown here, and E12/E13 do not depend on it.
- First-try is a bounded negative for this row; a FIX with no new commit
  is invisible to git. If a hub FIX note existed for git39, E10 flips
  without touching any M-tier leg.
- Filing instants rest on the row-id decode (S5); a board `created_at`
  differing by minutes would move the 8704 s age and the 567 s refill
  leg, not any squash stamp.
- Freeze 2026-12-13T01:18:33Z at HEAD `515968e`: a post-freeze commit
  touching `studies/git39-wave230-landing-1212.md` would break the
  blob-identity leg (E8) and must be re-measured before reusing it.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from
  FILES below.

## FILES

- studies/git39-wave241-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this
  session): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave241-landing-1212.md` -> `grep: ... No such file or
  directory`, exit 2 (the file is the thing being built).
- Brief CHECK on the committed state of `8917422` (checker sub-agent run,
  2026-12-13, verbatim): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave241-landing-1212.md` -> `40`, exit 0 (>= 5, Done-when 1).
- Freshness on the same committed state (verbatim):
  `python3 tools/study_freshness_check.py
  studies/git39-wave241-landing-1212.md` ->
  `studies/git39-wave241-landing-1212.md: dated=13 oldest=2026-12-08
  reference=2026-12-13`, exit 0, no STALE line.
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  252.61s (0:04:12)`, exit 0. This row adds one markdown file and changes
  no code, no test and no module, so the suite is the baseline suite.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json`
  and nothing else (the pre-existing harness edit, excluded per FILES);
  `git show --stat HEAD` on `8917422` -> `1 file changed, 381
  insertions(+)`.

## READY note (for row t_261213003950b6a40e; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_261213003950b6a40e`. Add-commit sha (measured this
session from `git rev-parse HEAD` right after the study commit; immutable,
this is the commit that added the file):
`8917422e8f795ea21d16620d84e5d4fec617fd59` (1 file, 381 insertions). This
final annotation commit records the measured CHECK outputs and states
that sha here, so it is the row's tip, not the add-commit; the pushed tip
sha is read live from `git rev-parse HEAD` after push.

Note text to post on the hub after push:
`READY burst/t_261213003950b6a40e <sha from git rev-parse HEAD>` — the
study file `studies/git39-wave241-landing-1212.md` added on this branch
(one file; the harness `opencode.json` edit excluded, see FILES). Brief
CHECK, freshness tool and full-suite outputs are pasted below in the
committed-state re-verification. Stand-down check (done-when 0): the slug
was absent on this base (whole-tree scan for the exact file returns 0
lines and `wave241` returns 0 hits, measured this session before the
first body line), so no sibling row's landing stands this row down.

## Committed-state re-verification (this row's final commit)

Measured on the `8917422` state (the add-commit): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git39-wave241-landing-1212.md` -> `40`, exit 0; freshness exit 0,
`dated=13 oldest=2026-12-08 reference=2026-12-13`; full suite
`5093 passed, 4 skipped, 312 xfailed in 252.61s (0:04:12)`, exit 0
(checker sub-agent, verbatim above). This annotation commit touches only
this studies file — no code, no tests, no module — adds date-bearing
lines and removes none, so the grep count on this state is >= 40 and the
suite line still holds. The pushed tip sha is read live from
`git rev-parse HEAD` after push, exactly like every other number in this
row.
