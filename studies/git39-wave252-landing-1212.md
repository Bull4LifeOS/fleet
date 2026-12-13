# git39 wave252 landing 1212: audited row t_2612130210407b261d (fill20b) SEEN+READY 2026-12-13T02:28:06Z sha `d3836a0ec7c1` -> squash `cab2a425` 02:40:37Z -> done 02:43:50Z, READY->done 944 s as a point (751 s READY->squash + 193 s flip), position 3 of 15 in both squash and done order (orders identical 15/15) with the third-longest leg of the 14 comparable legs, filed->done 1990 s with 52.56% pre-READY, refill 530 s after its flip with both probes (+213 s, +362 s) already OPEN=0

Slug: `git39-wave252-landing-1212` · Date: 2026-12-13 · Seat: git39 · This row:
t_2612130252406aa782 (SL-GOAL fill15, cycle252) · Audited row:
t_2612130210407b261d (SL-GOAL fill20b, cycle252) · Vehicle landed by the
audited row: `studies/git39-wave249-landing-1212.md` (squash `cab2a425`,
1 file +406, lander-rewritten).

FILES: studies/git39-wave252-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_2612130210407b261d (fill20b,
  brief `done_at` 2026-12-13T02:43:50Z): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources + ranked fleet lesson (first = do first). One file only;
  stand down first if the slug landed from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload
  `studies/git39-wave249-landing-1212.md` (2026-12-13) is the seventh link;
  this brief relays the joint SEEN+READY instant for git39 (02:28:06Z), so
  READY->LANDED is again a B-tier point (944 s) whose squash intermediate
  (751 s) is git-measurable. New here, measurable nowhere earlier:
  (a) all fifteen allocation lines relay a second (15/15, against wave249's
  17/20), but git43's relayed 01:30:19Z precedes its own filing decode by
  2426 s, so exactly one leg is temporally impossible as relayed;
  (b) squash order == done order 15/15 again (FIFO), git39 position 3/15 in
  both, leg 944 s = third-longest of the 14 comparable legs (median 838 s);
  (c) lags compress to 172-195 s (mean 177.93, median 173) against wave249's
  195-276 s, and the ladder is nearly flat (183.86 -> 172.71);
  (d) the refill leg for this seat fell (607 s -> 530 s) but still landed
  168 s after probe 2, the fourth consecutive probe-keyed refill.
- **DATA:** (a) brief clocks (B): audited row done 02:43:50Z; SEEN+READY
  02:28:06Z sha `d3836a0ec7c1`; fourteen sibling done seconds
  02:43:41Z-02:44:22Z and their SEEN+READY instants 02:27:17Z-02:32:09Z (13
  cycle252 lines) plus git43's 01:30:19Z "[fill5e] in todo" instant; leader
  probes 02:47:23Z + 02:49:52Z OPEN=0 each, identical zero-set; scoped
  landed >=1140 (cycle252). (b) measured in this clone (M): squash
  `cab2a425` (parent `b628616e`, author == committer = landing identity,
  2026-12-13T02:40:37Z, 1 file +406, blob `7c77dd6c` at the commit == at
  HEAD `fead2d08`, ancestor exit 0, row-id grep in `--all` exactly 1);
  brief READY sha `d3836a0ec7c1` is fatal in this clone (cat-file exit 128);
  all fifteen allocated squashes resolve with UTC stamps
  02:40:26Z-02:41:29Z. (c) code read at HEAD (M): `notes_of` drops note `at`
  (`burst/supervisor.py:102-106`, last touch 2026-12-12); SEEN-then-READY
  writers (`burst/supervisor.py:537-538`); `tools/` holds
  `study_freshness_check.py` only (no study-door test file).
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per
  cell; (3) READY->LANDED as a B point (944 s) with its M intermediate
  (751 s to squash, 193 s flip), never blended; (4) first-try as a bounded
  negative (commit count measured for the audited row); (5) wave position
  and order concordance (3/15 both orders, orders identical 15/15) with
  git43's impossible leg quarantined, not averaged; (6) refill leg for
  this seat on one clock (530 s after its own flip); (7) findings; (8) >=5
  dated sources; (9) ranked lessons with every wave249 winner re-checked
  for adoption; (10) brief CHECK, freshness tool and full suite via the
  checker sub-agent, output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the
  pre-existing harness `opencode.json` edit, present at freeze, is excluded
  per the seat precedent); evidence table with row id + timestamps and
  stated freezes; >=5 dated sources inside their classes; ranked conclusion
  with a named first step; brief CHECK >=5 with its own output pasted;
  suite green.

## Question

The 2026-12-13T02:43:41Z-02:44:22Z burst landing wave (02:43-02:44Z sweep
tranche) landed fifteen allocated squashes and zeroed fifteen seats, git39's
among them, by landing fill20b row t_2612130210407b261d. What does that
row's note chain prove — claim/SEEN, READY at/by/sha, LANDED sha/at — what
is the READY->LANDED latency, was it first-try, where does it sit in the
wave252 drain, and what should the fleet do first for the next wave?

Answer in its own terms: READY->done is 944 s as a point value (brief relays
the fused SEEN+READY second), split 751 s READY->squash (79.56%, M-tier
intermediate) + 193 s squash->done flip. git39 is position 3 of 15 in both
squash and done order (orders identical 15/15) and its 944 s leg is the
third-longest of the 14 comparable legs (median 838 s, max 984 s); 52.56%
of filed->done (1046 s of 1990 s) is pre-READY wait whose claim/work split
is NIC. There is no FIX round in evidence — exactly one commit names the
row (F4). The one rule that decides what to do first is **H01**: a READY or
blocked row frees its seat, and this seat was refilled 530 s after its flip
— from a probe pair (02:47:23Z, 02:49:52Z) that sat 213 s and 362 s AFTER
that flip — file the next row from the LANDED event the supervisor already
posts, never from the census probe.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill15 brief for row t_2612130252406aa782,
  filed 2026-12-13T02:52:40Z (tier D, row-id decode `261213025240`). It
  relays fifteen `done_at` seconds 2026-12-13T02:43:41Z-02:44:22Z, frames
  the sweep as 02:43:41Z-02:44:22Z zeroing fifteen seats, and quotes two
  leader probes 02:47:23Z + 02:49:52Z with OPEN=0 each, identical zero-set.
  The relayed clock times carry no date in the allocation lines beyond the
  `done 02:43:50Z` form; the date is forced: the audited row was filed
  2026-12-13T02:10:40Z (tier D, its id) and its squash is git-stamped
  2026-12-13T02:40:37Z, so the 02:28:06Z/02:43:50Z relayed seconds are
  2026-12-13 (B times, D/M date frame).
- Repo freeze (tier M): this worktree HEAD `fead2d08ae95` (committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z). Every wave252 commit
  cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T03:04:49Z (`date -u`, read this
  session before the first body line).
- Wave252 clocks: cluster = 15 allocated lander squashes
  2026-12-13T02:40:26Z-02:41:29Z (M); relayed flips
  2026-12-13T02:43:41Z-02:44:22Z (B); probes 02:47:23Z + 02:49:52Z (B).
- Payload freeze (tier P): the audited payload
  `studies/git39-wave249-landing-1212.md` records its own CHECK state on
  add-commit `12db54e0670299b19858b6210ddab8addf529994` (`:394-397`), a
  different object from this brief's relayed READY sha `d3836a0ec7c1`
  (unresolvable in this clone, E6); the squash carries the file complete
  at 406 lines (`studies/git39-wave249-landing-1212.md` at `cab2a425`).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board
read claimed: the board is not in this clone). **D** = row-id decode (first
12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed
payload or sister study. **NIC** = not in clone, named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line (wall clock
2026-12-13T03:04:49Z): `studies/git39-wave252-landing-1212.md` did not
exist in this worktree (`ls` exits 2), `git log --all --oneline --
studies/git39-wave252-landing-1212.md` returns no lines, and
`git log --all --oneline --grep=t_2612130210407b261d` returns exactly 1 line
(the audited row's own squash `cab2a425`, not this slug), so no row landed
this slug first in any branch of this clone. No stand-down. The brief CHECK
was RED first (grep on an absent file, exit 2) — recorded in CHECK output
below.

## Evidence table — audited row t_2612130210407b261d, git39 (fill20b)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:10:40Z (row-id digits `261213021040`) | D | the row existed from that instant | when git39 claimed it |
| E2 | Claim note | absent in clone; no claim second relayed on the git39 allocation line | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | not relayed for git39 in this brief (allocation line carries SEEN+READY + done only); no instant relayed | NIC (second) | no pre-READY stall is relayed for this row | any second on the mirror/pulse leg, or that no attempt failed unrelayed |
| E4 | SEEN pytest line + READY instant | SEEN+READY 2026-12-13T02:28:06Z, relayed joint instant, git39 named alone on its allocation line; payload CHECK quotes `5093 passed, 4 skipped, 312 xfailed` (`studies/git39-wave249-landing-1212.md:379-382`) | B (instant) + P (pytest line) + M (code form) | the readiness half is a point; SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`) | the split SEEN vs READY inside the fused second, or by whom |
| E5 | Payload freeze | CHECK state on add-commit `12db54e...`, quoted by the payload itself (`studies/git39-wave249-landing-1212.md:371-397`) | P | the file's CHECK numbers were measured before the relayed READY instant, consistent ordering | a single payload second |
| E6 | READY note + sha | `READY burst/t_2612130210407b261d d3836a0ec7c1` (brief relay); object fatal in this clone (cat-file exit 128, M); the payload's own add-commit is `12db54e...` (`studies/git39-wave249-landing-1212.md:394-397`) | B + P + M | a READY note existed naming a pushed tip; that pointer is deferred-then-superseded and never resolvable here | either sha's content or second; which object was the tip at the flip |
| E7 | Landed squash | `cab2a425bc789356b8bc417fad512f1de3c57c7e`, parent `b628616e`, author == committer = landing identity, 2026-12-13T02:40:37Z (2026-12-12T21:40:37-05:00), 1 file +406 (`studies/git39-wave249-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `7c77dd6cea5a...` at `cab2a425` == blob at HEAD `fead2d08`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (no builder object survives) |
| E9 | LANDED note / done_at | sha `cab2a425`, at 2026-12-13T02:43:50Z (`done_at`) | M (sha) + B (at) | the row left the seat at this instant; wave252 flips close at 02:44:22Z | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (measured this session); this brief relays no FIX for git39 | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 3rd of 15 squashes and 3rd of 15 relayed flips; squash order == done order 15/15 (recomputed this session) | M + B | the drain is FIFO by commit order with zero overtaking this wave; git39 is head-third, not first or last | seat effort: positions are queue slots |
| E12 | Flip lag | 193 s (squash 02:40:37Z -> `done_at` 02:43:50Z) | M + B | the flip leg's cost; above the wave median lag 173 s (n=15, min 172, max 195, mean 177.93) | readiness: it is the tail of the leg, not the latency |
| E13 | READY->LANDED | **944 s** (02:28:06Z -> 02:43:50Z); M intermediate: 751 s READY->squash + 193 s flip. Wave legs (14 comparable): min 733 (git34), max 984 (git32), mean 847.43, median 838 — git39 is third-longest, +106 s over the median | B + M | this row's leg is a point, early in queue order because its READY second is third-earliest | the SEEN/READY split inside the joint relay instant |
| E14 | Row service | filed->READY 1046 s; READY->done 944 s; filed->done 1990 s (33m10s); pre-READY share 52.56%, flip share of READY->done 20.44% | D + B + M | the long pole is still pre-READY work+queue (52.56%), but the row is less than half wave249's 4843 s age | the internal split of the 1046 s (claim/dispatch/work/queue are NIC here) |
| E15 | Refill leg | this fill15 row filed 2026-12-13T02:52:40Z (D) = **530 s** after git39's flip 02:43:50Z (B), 168 s after probe 2 (02:49:52Z, B); probes sat 213 s and 362 s after this flip, both OPEN=0 | D + B | the seat sat idle 530 s while both probes already read OPEN=0 — down from 607 s in wave249, still the fourth consecutive probe-keyed refill for this seat | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | eight links measured in-tree: `studies/git39-wave176-landing-1212.md` <- wave191 <- wave206 <- wave216 <- wave230 <- wave241 <- wave249 (the audited payload) <- this file, each link one landing wave apart | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D,
2026-12-13T02:10:40Z) -> SEEN+READY (B, 2026-12-13T02:28:06Z) = **1046 s**;
READY -> squash (B+M) = **751 s**; squash -> LANDED note (M+B) = **193 s**;
READY->LANDED (B) = **944 s (15m44s)**; filing -> LANDED note = **1990 s
(33m10s)**, pre-READY share **52.56%**; LANDED 02:43:50Z -> this fill15 row
filed 02:52:40Z = **530 s (8m50s)**; probe 1 -> probe 2 = **149 s**, both
after every flip of the wave (last flip 02:44:22Z, probe 1 at +181 s).

## The fifteen allocated legs (wave252, for scale)

Relayed by this brief (B); squash stamps measured in this clone (M). Leg =
relayed SEEN+READY instant -> that row's `done_at`; lag = squash -> done.
Rows sorted by squash stamp (== done order, 15/15):

| Seat | Squash (M, 2026-12-13Z) | done_at (B) | Lag (s) | Leg (s) |
|---|---|---|---:|---:|
| git32 | 02:40:26 | 02:43:41 | 195 | 984 |
| git40 | 02:40:32 | 02:43:45 | 193 | 966 |
| **git39** | **02:40:37** | **02:43:50** | **193** | **944** |
| git37 | 02:40:46 | 02:43:53 | 187 | 879 |
| git43 | 02:41:00 | 02:43:55 | 175 | 4416* (see F1) |
| git31 | 02:41:06 | 02:43:58 | 172 | 850 |
| git41 | 02:41:09 | 02:44:01 | 172 | 839 |
| git47 | 02:41:11 | 02:44:04 | 173 | 841 |
| git38 | 02:41:13 | 02:44:06 | 173 | 837 |
| git44 | 02:41:17 | 02:44:09 | 172 | 819 |
| git45 | 02:41:19 | 02:44:11 | 172 | 814 |
| git36 | 02:41:21 | 02:44:14 | 173 | 799 |
| git48 | 02:41:23 | 02:44:16 | 173 | 788 |
| git46 | 02:41:27 | 02:44:20 | 173 | 771 |
| git34 | 02:41:29 | 02:44:22 | 173 | 733 |

Series (recomputed this session from the two tables above): lags n=15,
min 172, max 195, mean 177.93, median 173; legs n=14 comparable, min 733,
max 984, mean 847.43, median 838 (git39 third-longest at 944). First-seven
lag mean 183.86 vs last-seven 172.71 — an 11.15 s sag, nearly flat, against
wave249's 52.4 s falling ladder at a higher level (231.3 mean). Squash span
63 s, done span 41 s: flips compressed the queue by 22 s across fifteen
steps (~1.57 s/step). READY span over the 14 comparable legs is 292 s
(02:27:17Z-02:32:09Z), so the span difference (done minus READY) is -251 s:
latencies fall by that arithmetic, not by seat speed.

## Findings

**F1 — Instant relay recovered to 15/15 in form, 14/15 in substance: git43's
leg is impossible as relayed.** Every allocation line now relays a
SEEN+READY second, against wave249's 17/20. But git43's line relays
`01:30:19Z ... [fill5e]` while its row id decodes to filing
2026-12-13T02:10:45Z (D) and its sha `ad308ecca962` resolves nowhere in this
clone (M, cat-file exit 128 class): the relayed instant precedes the row's
own filing by 2426 s, so the naive 4416 s leg cannot be this row's
READY->done. It is an inherited todo instant from a predecessor cycle,
quarantined here (excluded from every series above), not a slow seat. The
prose fix of wave249's lesson 2 is adopted in form; this wave it carried
one stale instant through unexamined.

**F2 — git39 is the wave's head-third seat, leg third-longest.** Position
3/15 in squash order and 3/15 in done order, leg 944 s vs cohort median
838 s (n=14), lag 193 s vs median 173 s. Its READY second (02:28:06Z) is
third-earliest and its squash is third data point of a 63 s drain: the long
leg is a queue position, not slower work — the same span arithmetic as
wave249's median leg (F2 there), now inverted in sign (+106 s over median).

**F3 — Order concordance is exact a third wave running, and the lag ladder
is nearly flat at a lower level.** Squash order == done order 15/15 (table
above, M vs B). The lander's queue is FIFO at the flip boundary again. Lags
now sit in a 23 s band (172-195 s, mean 177.93) against wave249's 81 s band
(195-276 s, mean 231.3): the flip leg got ~53 s cheaper on average and its
direction sagged only 11.15 s across halves. A level alarm calibrated on
wave249 (mean 231 s) would now false-alarm nothing and detect nothing; a
band alarm must be re-based per wave.

**F4 — First-try is a bounded negative, measured for this row.** Exactly
one commit in `--all` names t_2612130210407b261d (measured this session),
the squash carries one payload file, and this brief relays no FIX for
git39, so the K05 hold never armed. A FIX with no new commit remains
invisible — stated, not rounded up.

**F5 — Pre-READY time fell to 52.56% of this row's age; the flip is
20.44% of the leg.** Work+queue is 1046 s of 1990 s (E14), against
wave249's 3063 s of 4843 s. The row aged less than half as long and two
fifths of the saving is pre-READY. Optimising the flip buys at most 193 s
on a 1990 s row; the flip share rose (13.65% -> 20.44%) only because the
leg shrank around a near-constant flip, not because the flip grew.

**F6 — The refill leg fell to 530 s but stayed probe-keyed: probes at
+213/+362 s, filing 168 s after probe 2.** This fill15 row filed 530 s
after git39's flip (E15); both probes already read OPEN=0, identical
zero-set. Same-seat history: 362 s (wave230, probes +43/+193) -> 567 s
(wave241, probes +210/+371) -> 607 s (wave249, probes +255/+414) -> 530 s
here (probes +213/+362). The leg moved down for the first time in four
waves, yet the trigger is still the probe pair, not the flip: the leader
sees the flip event (it posts the LANDED note) and the refill does not use
it. Recoverable here: 530 s of seat-time for this seat alone, zero new
tool needed to key on the event the supervisor already emits. The wave241,
wave247 and wave249 sister winners for this lesson remain unadopted at this
freeze (M: `burst/supervisor.py` unchanged since 2026-12-12; no flip-keyed
refill in the tree measured).

**F7 — The READY sha is a dead pointer by construction, again — twice
over.** The brief relays READY sha `d3836a0ec7c1`; the payload's own READY
section names add-commit `12db54e...` and defers the tip to push time
(`studies/git39-wave249-landing-1212.md:394-399`). Neither object resolves
in this clone (M: `d3836a0ec7c1` cat-file exit 128). At landing the lander
rewrites the commit anyway, so no builder object survives. The only
resolvable READY->LANDED carrier at flip time is the LANDED note itself,
which already posts the squash sha `cab2a425`.

**F8 — The audit chain is eight links deep, and the wave is studies-shaped.**
All fifteen allocated squashes land `studies/*.md` (M, table above); seat
git39's chain is wave176 <- wave191 <- wave206 <- wave216 <- wave230 <-
wave241 <- wave249 <- this file (E16). Under C14 a study row is evidence,
never a ship that beat live on unseen weeks; "scoped landed >=1140" is a
land-rate meter, not gain. The fifteen-seat wave (against twenty in
wave249) also restores OPEN>=50 only if the refill files arrive — F6 is
that arithmetic done per seat.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-13. Every wave249 sister winner is
re-checked for adoption at this freeze (M): lesson 1 (refill on the flip
event) — **unadopted**, fourth consecutive counter-example for this seat
(F6, leg 607 -> 530 s, still 168 s after probe 2); lesson 2 (READY instant
relayed on every line, then kept in code) — **adopted in prose, regressed
in substance once**: 15/15 lines relay a second vs 17/20 in wave249, but
git43's relayed instant predates its filing by 2426 s (F1) and `notes_of`
still drops `at`; lesson 3 (quote the span difference) — **applied here**,
-251 s excluding quarantined git43; lesson 4 (rewrite dead READY sha to
the squash sha) — **unadopted** (F7, two dead pointers now); lesson 5
(lag-ladder and bounded first-try grading) — **applied here**, ladder
nearly flat (183.86 -> 172.71) at a re-based level (F3).

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F6: this seat sat idle 530 s while probes at +213 s and +362 s already read OPEN=0; refill came 168 s after probe 2. Recoverable per wave: minutes x seats, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Relay the SEEN+READY instant on EVERY allocation line (15/15 this wave) AND stamp its cycle: a relayed instant that predates the row's filing decode is quarantined, never averaged (git43, F1); then write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time (and stop dropping `at` in `notes_of`).** F1/F7: prose adoption carried one stale instant; the code path still discards the field the board already stores. | 5 | 5 | 4 | **4.70** |
| 3 | **Quote the span difference (done span minus READY span) before any latency comparison: -251 s this wave, done span 41 s vs READY span 292 s, so latencies fall by construction and git39's third-longest 944 s leg is a position, not a speed reading.** F2. | 5 | 5 | 4 | **4.70** |
| 4 | **At flip time, rewrite the dead READY sha to the squash sha in the LANDED note.** F7: this wave offers two dead pointers (`d3836a0ec7c1` brief-relayed, `12db54e...` payload-quoted, neither resolvable); the lander already posts the squash sha at the flip, so the resolvable chain costs one line. | 4 | 5 | 5 | **4.60** |
| 5 | **Publish the per-pass lag/leg ladder and alarm on the direction sign, never on the level; grade first-try in the bounded form (commits naming the row + "FIX rounds: none in evidence").** F3/F4: lags band 172-195 s this wave vs 195-276 s in wave249 — a level alarm must be re-based every wave or it detects nothing. | 4 | 5 | 4 | **4.30** |

Winner, the first executable step: in `burst/supervisor.py`'s flip
handling — the same code path that posts the LANDED note — file the seat's
next row on that event; until it ships, the leader's refill follows the
flip directly: this wave's git39 seat sat zero for 530 s behind a probe
pair that postdated every flip, and the leg fell only because the probes
themselves landed closer. It is the only lesson that returns measured
seconds on the very next wave; lessons 2-4 make the readiness leg, the
span arithmetic and the READY chain mechanical at the flip that already
happens; lesson 5 keeps the reporting honest about the ladder and the
bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15 brief (t_2612130252406aa782): fifteen `done_at` seconds 02:43:41Z-02:44:22Z with git39 SEEN+READY 02:28:06Z sha `d3836a0ec7c1` and done 02:43:50Z, git43 line relaying 01:30:19Z "[fill5e]", two probes 02:47:23Z + 02:49:52Z OPEN=0 each identical, scoped landed >=1140 (cycle252) | 2026-12-13 | B (0d) brief tool | E4/E6/E9-E13/E15, legs table, F1/F4/F6/F8 |
| S2 | Git replay in this clone (this session): squash `cab2a425` (parent `b628616e`, author == committer = landing identity, 2026-12-13T02:40:37Z, 1 file +406, blob `7c77dd6c` at commit == at HEAD `fead2d08`, ancestor exit 0, row-id grep 1 hit); brief sha `d3836a0ec7c1` and payload sha `12db54e...` unresolvable here; HEAD `fead2d08` 2026-12-13T02:41:29Z; all fifteen allocated squash stamps 02:40:26Z-02:41:29Z | 2026-12-13 | M (0d) | E6-E13/E16, legs table, F2-F5/F7/F8 |
| S3 | Landed payload `studies/git39-wave249-landing-1212.md` (quoted): READY section (`:394-399`) naming add-commit `12db54e0670299...` and deferring the tip to push time, pytest line `5093 passed, 4 skipped, 312 xfailed` (`:379-382`), its own READY->done point 1780 s and refill 607 s for its audited row | 2026-12-13 | P (0d) | E5/E6/E13/E15, F5/F6/F7; wave249 adoption baseline |
| S4 | Sister fill21 method `studies/git35-wave247-landing-1212.md` (2026-12-12): span-difference discipline, bounded first-try grading, refill-on-flip winner re-checked unadopted there too; and `studies/git39-wave241-landing-1212.md` (2026-12-13) for the same seat's earlier chain form | 2026-12-12 | method (1d, 2y class) | F2/F4/F6; ranking rules 3/5; adoption checks |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12); SEEN-then-READY writers (`burst/supervisor.py:537-538`) | 2026-12-13 | M (0d) tool | E2/E4/E10, F1/F6; adoption checks |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` (last touch 2026-12-11, read this session) | 2026-12-10 | method (3d, 2y class) | E1/E14/E15 filing instants, F1 git43 impossibility, brief-freeze date frame |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; last touch 2026-12-10, read this session) | 2026-12-10 | tool (3d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (>= 5 required). Proven
math (not counted as sources): interval, span, lag, leg, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, SEEN+READY and probe seconds are brief-relayed (B) from a
  single seat's copy of this fill15 brief; the relayed clock times carry no
  date on the allocation lines, and the 2026-12-13 date frame is forced by
  the D/M filing and squash stamps (stated in Freeze times). A relay slip
  moves the 193 s lag, the 944 s leg and the 530 s refill by the same
  delta, never a squash stamp. Sister wave252 studies may relay the same
  seconds from the same brief — corroboration, not independent hub
  verification.
- READY->LANDED (944 s) rests on one joint SEEN+READY relay instant: it
  cannot separate the SEEN second from the READY second, and if the relay
  instant were the SEEN note rather than the READY note, the true READY
  leg would be shorter by the SEEN->READY gap. The M-tier squash
  intermediate (751 s) is unaffected.
- git43's leg is quarantined as temporally impossible as relayed (F1): if
  its row-id decode were wrong, or the 01:30:19Z instant belongs to a
  predecessor row the seat legitimately carried, the n=15 series (legs
  median 839 s including it) replaces the n=14 series used here. Both
  forms are computable from the table; neither touches git39's own leg.
- The READY shas (`d3836a0ec7c1`, `12db54e...`) are dead pointers in this
  clone (M) by the payload's own construction (F7); the pushed builder
  tip is unknown here, and E12/E13 do not depend on it.
- First-try is a bounded negative for this row; a FIX with no new commit
  is invisible to git. If a hub FIX note existed for git39, E10 flips
  without touching any M-tier leg.
- Filing instants rest on the row-id decode (S6); a board `created_at`
  differing by minutes would move the 1990 s age and the 530 s refill
  leg, not any squash stamp.
- Freeze 2026-12-13T03:04:49Z at HEAD `fead2d08`: a post-freeze commit
  touching `studies/git39-wave249-landing-1212.md` would break the
  blob-identity leg (E8) and must be re-measured before reusing it.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from
  FILES below.

## FILES

- studies/git39-wave252-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this
  session): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave252-landing-1212.md` -> `No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the committed state of `0d2ffd0` (checker sub-agent run,
  2026-12-13, verbatim): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave252-landing-1212.md` -> `39`, exit 0 (>= 5, Done-when 1).
- Freshness on the same committed state (verbatim):
  `python3 tools/study_freshness_check.py
  studies/git39-wave252-landing-1212.md` ->
  `studies/git39-wave252-landing-1212.md: dated=16 oldest=2026-12-10
  reference=2026-12-13`, exit 0, no STALE line.
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  185.79s (0:03:05)`, exit 0. This row adds one markdown file and changes
  no code, no test and no module, so the suite is the baseline suite.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json`
  and nothing else (the pre-existing harness edit, excluded per FILES);
  `git show --stat HEAD` on `0d2ffd0` -> `1 file changed, 384
  insertions(+)`. This annotation commit touches only this studies file —
  no code, no tests, no module — adds date-bearing lines and removes none,
  so the grep count on this state is >= 39 and the suite line still holds.
  The pushed tip sha is read live from `git rev-parse HEAD` after push,
  exactly like every other number in this row.

## READY note (for row t_2612130252406aa782; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_2612130252406aa782`. Add-commit sha (immutable, the commit
that first added this file):
`0d2ffd01a828b4898a48a8bdf6e26983c8fda569` (1 file, 384 insertions); this
final annotation commit records the measured CHECK outputs above, so it is
the row's tip, not the add-commit. Note text to post on the hub after
push: `READY burst/t_2612130252406aa782 <sha from git rev-parse HEAD>` —
the study file `studies/git39-wave252-landing-1212.md` added on this
branch (one file; the harness `opencode.json` edit excluded, see FILES).
Brief CHECK, freshness tool and full-suite outputs go on the row note
with the READY, per Done-when 3. Stand-down check (done-when 0): the slug
was absent on this base (`ls` exit 2, measured this session before the
first body line), so no sibling row's landing stands this row down.
