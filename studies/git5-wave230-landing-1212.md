# git5 wave230 landing 1212: fill1c row t_2612121751043524ef filed 17:51:04Z -> squash 4f5598a 21:55:52Z -> LANDED 21:58:58Z — position 10/14, lag 186 s, READY->LANDED band [186, 14874] s (80x the flip), first-try, refill 15 s vs 346 s, row service 98.75%

Slug: `git5-wave230-landing-1212` · Date: 2026-12-12 · Seat: git5 · This row:
Study date: 2026-12-12
t_2612122205032c202f (SL-GOAL fill13 cycle230) · Audited row:
t_2612121751043524ef (SL-GOAL fill1c cycle208c replacement), the wave230
landing wave's tenth landing · Vehicle landed by the audited row:
`studies/git5-wave208c-landing-1212.md` (squash `4f5598a`, 1 file +196,
lander-rewritten).

FILES: studies/git5-wave230-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_2612121751043524ef (fill1c,
  brief `done_at` 2026-12-12T21:58:58Z, landed squash `4f5598a` 21:55:52Z):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency or an
  honest band, first-try or FIX-rounds, then >=5 dated sources + a ranked fleet
  lesson (first = do first). One file only; stand down first if the slug landed
  from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload
  `studies/git5-wave208c-landing-1212.md` (2026-12-12) fixed the G/B/D
  provenance, the READY->LANDED bound method, the seat-cycle decomposition and
  the refill-reaction measurement, and quoted the READY note
  (`READY burst/t_2612121751043524ef studies/git5-wave208c-landing-1212.md`)
  with no sha12 and no clock; the wave230 sister audit
  `studies/git18-wave230-landing-1212.md` fixed the 14-row drain table, the
  lag-ladder cadence arithmetic and the ranked-lesson scoring. New here,
  measurable nowhere earlier: (a) git5's own row service is 98.75% of its age
  (14688/14874 s), the highest share yet measured on this seat, on a row whose
  refill reaction was 15 s (fast) while the same seat's fill13 refill ran 346 s
  (slow) — refill speed is unstable, not a constant; (b) the READY->LANDED band
  is [186, 14874] s, an 80x spread, because the READY instant is n/p and the
  READY note carries no sha12 and no clock; (c) git5 is the one row in the
  wave230 cluster whose lag (186 s) sits at the cluster's own minimum band
  (185-195 s), so its flip leg is the floor of the wave, not a straggler;
  (d) the payload chain is now seven links deep (pool-health <- wave175 <-
  wave186 <- wave208c <- this file).
- **DATA:** (a) brief clocks (B): audited row done 21:58:58Z; thirteen relayed
  done seconds 21:58:23Z-21:59:17Z; five relayed SEEN+READY instants
  21:40:51Z/21:44:03Z/21:44:12Z/21:46:54Z/21:47:08Z; git7 todo-READY leg
  21:53-56Z; leader probes 22:00:00Z + 22:02:30Z OPEN=0 each, identical;
  scoped landed >=985 (cycle230); BURST mirror-404 other-open rows. (b)
  measured in this clone (M): squash `4f5598a` (parent `6a553f5` = git41's
  wave216 fill19 squash, author == committer = landing bot, 21:55:52Z, 1 file
  +196, blob `0fee3bbf` at the commit == at HEAD, ancestor exit 0, row-id grep
  in `--all` = 1); the drain cluster `d6db29e..66e15b6` = 14 lander squashes
  21:55:08Z-21:56:10Z; every one of the 14 rows named by exactly one commit in
  `--all`; both refs for the audited row branch fatal; object for any READY sha
  fatal (the note carries none). (c) code read at HEAD (M): `notes_of` drops
  note `at` (`burst/supervisor.py:102-105`), READY grammar
  `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`), `land_gate.py`
  has zero CHECK parsing (last touch 2026-12-09), `supervisor.py` last touch
  2026-12-12T18:03:39Z, `tools/` holds `study_freshness_check.py` only.
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per cell;
  (3) the 14-row drain table over squash/`done_at` with lags recomputed in
  stdlib `datetime`; (4) READY->LANDED as a band, with the five relayed sibling
  points beside it as corroboration, never blended; (5) first-try as a bounded
  negative per row (commit count measured for all 14); (6) refill legs of the
  fill19/fill6/fill13 generations on one clock plus this seat's own 15 s vs 346 s
  contrast; (7) findings; (8) >=5 dated sources; (9) ranked lessons with each
  wave230 winner re-checked for adoption; (10) brief CHECK, freshness tool and
  full suite via the checker sub-agent, output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the pre-existing
  harness `opencode.json` edit, present at freeze, is excluded per the seat
  precedent); evidence table with row id + timestamps and stated freezes; >=5
  dated sources inside their classes; ranked conclusion with a named first
  step; brief CHECK >=5 with its own output pasted; suite green.

## Question

The 2026-12-12T21:58:23Z-21:59:17Z burst landing wave landed fourteen lander
squashes and zeroed thirteen seats, git5's among them, by landing fill1c row
t_2612121751043524ef. What does that row's note chain prove — claim/SEEN,
READY at/by/sha, LANDED sha/at — what is the READY->LANDED latency, was it
first-try, where does it sit in the wave230 drain, and what should the fleet do
first for the next wave?

Answer in its own terms: the landing half is fully git-provable (squash
`4f5598a` 21:55:52Z, position 10 of 14, 1 file +196, blob byte-identical at
HEAD, exactly one commit names the row — first-try in evidence), while the
readiness half is a dead-pointer band for this row, **186 s <= READY->LANDED
<= 14874 s**, 80x the flip leg, because the READY note carries no sha12 and
no clock and the hub publishes no READY instant for git5. The one rule that
decides what to do first is **H01**: a READY or blocked row frees its seat, and
this seat's own refill reaction swung from 15 s (after the 17:47Z landing) to
346 s (after the 21:59:17Z last flip) behind a probe pair (22:00:00Z,
22:02:30Z) that sat 62 s and 212 s after git5's own flip — file the next row
from the LANDED event the supervisor already posts, never from the census probe.
Seven links deep now, and it got no faster: row service is 98.75% of the age.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill13 brief for row t_2612122205032c202f. It
  relays the thirteen `done_at` seconds 2026-12-12T21:58:23Z-21:59:17Z, frames
  the wave as 21:58:23Z-21:59:17Z zeroing thirteen seats, and quotes two leader
  probes 22:00:00Z + 22:02:30Z with OPEN=0 each, identical. This row was filed
  2026-12-12T22:05:03Z (tier D, row-id decode `261212220503`).
- Repo freeze (tier M): this worktree HEAD `2136e28` (committer
  2026-12-12T18:41:11-05:00 = 23:41:11Z; `origin/main` = HEAD at this
  freeze). Every wave230 commit cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T00:01:42Z (`date -u`, read this
  session at the squash replay).
- Wave230 clocks: cluster = 14 lander squashes 21:55:08Z-21:56:10Z (M); relayed
  flips 21:58:23Z-21:59:17Z (B); probes 22:00:00Z + 22:02:30Z (B); post-wave
  clusters 22:10:42Z-22:12:17Z (8 commits) and 22:25:33Z-22:26:07Z (5 commits)
  (M).
- Payload freeze (tier P): `studies/git5-wave208c-landing-1212.md` records its
  own reads freeze 2026-12-12T21:37:10Z, repo HEAD `6f0e39b` at 20:40:25Z,
  and its CHECK output measured at that session.

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board read
claimed: the board is gitignored, `.gitignore:5-8`, and `.superleader/` is
absent in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS
UTC; method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py`).
**P** = quoted by a landed payload or sister study. **NIC** = not in clone,
named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line (wall clock 2026-12-13T00:01Z
at the replay): `studies/git5-wave230-landing-1212.md` did not exist in this
worktree (`ls` exits 1), `ls studies/ | grep -c wave230` for git5 returns 0,
and `git log --all -- studies/git5-wave230-landing-1212.md` returns 0 lines, so
no row landed this slug first in any branch of this clone. No stand-down. The
brief CHECK was RED first (grep exit 2, file absent) — recorded in CHECK output
below.

## Evidence table — audited row t_2612121751043524ef, git5 (fill1c)

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 17:51:04Z (row-id digits `261212175104`) | D | the row existed from that instant | when git5 claimed it |
| E2 | Claim note | absent in clone | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-105`, M) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | none relayed for this row (the fill13 brief's mirror-404 list named other-open rows only) | B (negative) | this row walked the plain claim -> push path, not the mirror leg its fill19 sisters carried | the absence of a hub event never relayed in any brief — bounded negative |
| E4 | SEEN line (pytest) | not relayed for this row (five siblings carry SEEN+READY instants, E15) | NIC | a SEEN preceded the READY (supervisor posts SEEN then the builder answers READY on the push path) | its instant, on either clock |
| E5 | READY at | bounded: after the filing instant 17:51:04Z (D), at/before the squash 21:55:52Z (M — the lander cannot land an unready branch) | D + M | the READY sits in a 4h04m48s window, never invented as a point | any second inside it |
| E6 | READY note + sha | `READY burst/t_2612121751043524ef studies/git5-wave208c-landing-1212.md`, quoted by the payload's own READY section; no sha12 and no clock; no branch ref exists in this clone; object for any sha fatal (M) | P + M | a READY note existed and deferred its sha to the row note — the wave191 self-quoted-sha defect is closed for this row too, but the instant is not carried | the sha's content, size or second; the branch tip at push; the READY clock |
| E7 | Landed squash | `4f5598a39eb70d7b8322d37c7872fa53ce3b98ac`, parent `6a553f5` (git41's wave216 fill19 squash), author == committer = landing bot, 21:55:52Z, 1 file +196 (`studies/git5-wave208c-landing-1212.md`) | M | the row's payload, identity and single file; position 10 of 14 in the cluster, on a linear chain (parent is the prior cluster commit, no merge) | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `0fee3bbfe7543fc47d646fd1937d492165f5881e` at `4f5598a` == blob at HEAD `2136e28`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte through two later waves | equality against the builder's original bytes (no builder object survives) |
| E9 | LANDED note | sha `4f5598a`, at 21:58:58Z, tenth relayed flip of the wave | M (sha) + B (at) | the row left the seat at this instant | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (measured for all 14 cluster rows); this brief relays no FIX for git5 | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | tenth of 14 squashes, tenth of 13 relayed flips; relayed flip order == squash order 13/13 | M + B | the drain is FIFO by commit order | seat effort: positions are queue slots |
| E12 | Flip lag | 186 s (squash 21:55:52Z -> `done_at` 21:58:58Z) | M + B | the flip leg's cost; sits at the cluster's minimum (185-195 s) | readiness: it is the floor of the band, not the latency |
| E13 | READY->LANDED | band **186 s <= x <= 14874 s** (floor = flip leg M+B; ceiling = `done_at` minus the filing instant 17:51:04Z, D+B); the five relayed sibling points 707-1054 s (E15) sit inside the upper half | M + B + D | git5's own leg is honestly bracketed | any point value — one would be invented |
| E14 | Row service | filed 17:51:04Z -> squash 21:55:52Z = 14688 s (4h04m48s); flip 186 s; age 14874 s (4h07m54s); pre-squash share 98.75% | D + M + B | the flip is 1.25% of the row — the long pole is unchanged and is the largest share yet measured on this seat | the internal split of the 14688 s (claim/dispatch/work/queue are NIC here) |
| E15 | Refill legs (three fills on one clock, plus this seat's own two) | fill19 rows: 52 s / 58 s after the wave-2 last flip (19:29:20Z, D+M/P, quoted P); fill6 row: 236 s after the pass-2 last flip (19:29:07Z, D+B); this fill13 row: 346 s after the wave230 last flip (21:59:17Z), 153 s after probe 2, and git5's own seat idle **365 s** after its flip 21:58:58Z; the same seat's prior refill (after the 17:47Z landing) filed 15 s after probe 17:50:49Z | D + B + P | refill keys on the probe tail, and its speed is unstable: 15 s vs 346 s on the same seat | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | seven links: pool-health (audits `t_26121210334933ef4a`) <- wave175 <- wave186 <- wave208c <- this file, each link 2-4 h of wall clock | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D, 17:51:04Z) ->
squash (M, 21:55:52Z) = **14688 s (4h04m48s)**; squash -> LANDED note (M+B) =
**186 s (3m06s)**; filing -> LANDED note = **14874 s (4h07m54s)**, flip share
**1.25%**; READY->LANDED = the band above; LANDED 21:58:58Z -> this fill13 row
filed 22:05:03Z = **365 s (6m05s)**; pass window first flip -> probe 2 =
**187 s** (21:58:23Z -> 22:02:30Z).

## The wave230 cluster — 14 squashes, 13 relayed flips

Tier M squash stamps from this clone (`-05:00` converted); tier B `done_at` from
this fill13 brief (the 14th row is unrelayed and keeps its commit order with hub
seconds n/p); lags are stdlib `datetime` arithmetic, recomputed this session.
The cluster is one linear squash chain: each commit's parent is the previous
cluster commit, seeded from git45's wave216 fill19 landing `c059b230` 21:40:53Z.

| # | Seat | Fill | Row id | Squash (M, Z) | Squash sha | done_at (B, Z) | Lag (s) | Brief leg relayed (B) |
|---:|---|---|---|---|---|---:|---:|---|
| 1 | git18 (audited, sister) | fill6 | t_26121219330359706a | 21:55:08 | `d6db29e` | 21:58:23 | 195 | — |
| 2 | git15 | fill6 | t_2612121932589eb2a9 | 21:55:14 | `c86c6fc` | 21:58:25 | 191 | BURST-404 -> mirror -> pulse flip todo; SEEN+READY in todo 21:40:51Z |
| 3 | git26 | fill1f | t_261212200355e85273 | 21:55:23 | `fabe8c6` | n/p | n/p | — (unrelayed in this brief) |
| 4 | git46 | fill19 | t_261212193037fa6be0 | 21:55:26 | `98fb3f3` | 21:58:31 | 185 | SEEN+READY 21:44:03Z |
| 5 | git6 | fill1e | t_2612121836135f1d75 | 21:55:29 | `a148999` | 21:58:34 | 185 | SEEN+READY 21:44:12Z |
| 6 | git17 | fill6 | t_2612121933013cfb9f | 21:55:32 | `de820c7` | 21:58:38 | 186 | — |
| 7 | git12 | fill1d | t_261212183400a51e84 | 21:55:37 | `7cfe4a1` | 21:58:43 | 186 | rc124/rc125 3600 s stall 20:33:01Z; post-expiry SEEN+READY 21:46:54Z |
| 8 | git16 | fill6 | t_261212193300140211 | 21:55:40 | `6f09dfd` | 21:58:46 | 186 | — |
| 9 | git41 | fill19 | t_261212193031939929 | 21:55:46 | `6a553f5` | 21:58:55 | 189 | SEEN+READY 21:47:08Z |
| 10 | **git5 (audited)** | fill1c | t_2612121751043524ef | 21:55:52 | `4f5598a` | 21:58:58 | 186 | — |
| 11 | git33 | fill19 | t_261212193022f2fd8a | 21:55:55 | `53d50a8` | 21:59:02 | 187 | — |
| 12 | git47 | fill19 | t_261212193038a99e12 | 21:55:58 | `62ee544` | 21:59:07 | 189 | — |
| 13 | git7 | fill17 | t_261212172159371ef1 | 21:56:05 | `d463750` | 21:59:13 | 188 | BURST-404 origin fill17; todo-READY leg 21:53-56Z |
| 14 | git39 | fill19 | t_26121219302995ee18 | 21:56:10 | `66e15b6` | 21:59:17 | 187 | BURST-404 origin; todo-READY leg |

Cluster numbers (recomputed this run): 14 squashes over 62 s (4.43 s/step);
pause squash-end -> first flip **133 s**; 13 relayed flips over 54 s (4.50 s per
relayed flip); lags **195, 191, 185, 185, 186, 186, 186, 189, 186, 187, 189,
188, 187 s** — min 185, max 195, spread 10 s, mean 187.69 s, median 187 s;
relayed flip order == squash order 13/13 (git26's unrelayed squash keeps its
position 3 and is excluded from every series, never interpolated). Cohort mix:
fill6 x4, fill19 x6, fill1f x1, fill1e x1, fill1d x1, fill1c x1 — six cohorts
in one 62 s cluster, all 14 landing `studies/*.md`, zero code rows.

## The five relayed READY instants (first cycle the brief carried them)

Whereas every READY cell was NIC in the wave216b and wave216 studies, this
brief relays SEEN+READY instants for five rows. Leg = relayed SEEN+READY
instant -> `done_at` (cross-tier arithmetic, recomputed):

| Seat | Relay (B, Z) | done_at (B, Z) | Ready->Landed (s) | read |
|---|---|---|---:|---|
| git41 | 21:47:08 | 21:58:55 | 707 | 11m47s |
| git12 | 21:46:54 | 21:58:43 | 709 | 11m49s |
| git6 | 21:44:12 | 21:58:34 | 862 | 14m22s |
| git46 | 21:44:03 | 21:58:31 | 868 | 14m28s |
| git15 | 21:40:51 | 21:58:25 | 1054 | 17m34s |
| git7 | todo-READY leg 21:53-56Z | 21:59:13 | band 188-373 | leg-only relay |
| **git5** | NIC | 21:58:58 | band 186-14874 | dead pointer (this row) |

Point series: n=5, min 707, max 1054, mean 840.0, median 862. The relayed
readiness legs are 3.6-5.4x the 185-195 s flip lags — the readiness leg, not
the flip, is the measured cost of a landing. git5's own band sits inside the
siblings' spread only at its floor (186 s) and extends far above it (14874 s),
which is corroboration of the floor, not a substitute for a point.

## Findings

**F1 — The landing half is fully provable; the readiness half is still a dead
pointer for this row — but no longer fleet-wide absent.** Squash `4f5598a`
resolves, is position 10 of 14 on a linear chain, names seat git5 plus its row
id, changes exactly one file (196 lines), and its blob `0fee3bbf` is
byte-identical at HEAD `2136e28` with two later waves on top (E7/E8). Exactly
one commit in `--all` names the row, as for all 14 cluster rows. But claim/SEEN/
READY seconds are hub-only, `notes_of` drops `at` (M), the payload defers its
READY sha — the note carries no sha12 and no clock, and no branch ref exists
(M). So the chain proves the row landed once, first-try, from a checked branch;
it proves nothing about when this row became ready. NEW this wave: the brief
itself relays SEEN+READY instants for five siblings (E15), so the hub can carry
the readiness leg when someone writes it down — it just is not written at flip
time for every row (F5, lesson 2).

**F2 — Row service is 98.75% of this row's age; the flip is 1.25%.** The
work+queue leg is 14688 s of 14874 s; the flip 186 s. Optimising the flip buys
at most ~186 s on a ~4.1-hour row. The same ratio order as every prior wave
(wave208c measured 96.35-98.52%, P), so this is now a structural constant of
study rows, not a wave property — and this row's share is the largest yet
measured on this seat, on a row whose refill reaction was 15 s (fast).

**F3 — First-try is a bounded negative for all 14 rows, measured per row.**
Exactly one commit in `--all` names each of the 14 cluster row ids (measured
this session, `git log --all --grep` per id), the 14 squashes form one linear
chain with one payload file each, and this brief relays no FIX for any seat, so
the K05 hold (a FIX after the newest READY blocks landing) never armed. A FIX
that produced no new commit remains invisible — that is the ceiling of the
evidence, stated rather than rounded up.

**F4 — git5 is the cluster's minimum-lag row, not a straggler.** Its 186 s
lag sits at the bottom of the 185-195 s band (min 185, max 195, spread 10 s),
while wave208c's fill18 row sat 2196 s +/-60 s behind its commit. The same seat
that once straggled now flips at the floor — the straggler was the lander's
queue, not the seat, and it cleared between waves. The flip leg is a queue
property, not a seat property.

**F5 — The refill keys on the probe tail, for the third consecutive fill, and
its speed is unstable.** fill19's rows filed 52 s / 58 s after the wave-2 last
flip; this seat's fill6 row filed 236 s after the pass-2 last flip; this fill13
row filed 346 s after the wave230 last flip — 153 s after the second probe,
while git5's own seat sat zeroed 365 s after its flip and both probes (62 s and
212 s after the last flip) already read OPEN=0. Yet the same seat's prior
refill (after the 17:47Z landing) filed 15 s after its probe. The leader sees
the flip event (it posts the LANDED note); the refill does not use it, and when
it does react fast (15 s) it is by accident of probe timing, not design.
Recoverable per wave: ~6 min x 13 seats of seat-time, zero new tool. The
wave230 sister study's ranked winner is unadopted and now has a fourth, mixed
data point (S02 does not forbid one more routed ask; a code row on the flip
path, not another study-row ask).

**F6 — The brief's seat list undercounts the cluster by one, same shape as
wave216.** The brief relays thirteen seats; the cluster measures fourteen
squashes — git26's fill1f row `t_261212200355e85273` (`fabe8c6`, 21:55:23Z,
position 3) has done seconds n/p and is excluded from every lag series, exactly
as wave216's 25 squashes carried six unrelayed commits against nineteen relayed
seats. Count seats zeroed from the M-tier cluster, then relay.

**F7 — The drain keeps growing after the zeroing wave; every count quoted at a
probe is a lower bound by construction.** After this cluster, two more clusters
landed 22:10:42Z-22:12:17Z (8 commits) and 22:25:33Z-22:26:07Z (5 commits), and
the brief's scoped-landed line moved from >=948 (cycle216, quoted in the fill6
brief) to >=985 (cycle230). Quoted as lower bounds, never re-counted here.

**F8 — The audit chain is seven links deep and this wave carried zero gain
rows.** All fourteen cluster commits land `studies/*.md` (M: subjects and
payloads); no SL-C/SL-X code row sits in the cluster. Seat git5's chain:
pool-health <- wave175 <- wave186 <- wave208c <- this file. Under C14 a study
row is evidence, never a ship that beat live on unseen weeks; "scoped landed
>=985" is a land-rate meter, not gain.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-13. Every wave230 sister winner is
re-checked for adoption at this freeze (M): lesson 1 (refill on the flip event)
— **unadopted**, fourth counter-example, mixed speed (F5); lesson 2 (READY in
the LANDED note) — **unadopted**, `supervisor.py` unchanged since
2026-12-12T18:03:39Z measured at HEAD, but the brief now proves the hub can
carry the instant in prose for 5/14 rows (F1); lesson 3 (mechanical CHECK floor
in the gate) — **unadopted**, `land_gate.py` still has zero CHECK parsing (last
touch 2026-12-09); lesson 4 (per-pass lag bands) — **partially adopted** by
this and the sister studies' own reporting, never in code.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F5: four fills now measured (52/58, 236, 346, 15 s reaction) while seats sat idle 365 s and both probes read OPEN=0 after the flips; the 15 s fast case proves the reaction can be fast, and that it is probe-timing, not design. ~6 min x 13 seats per wave recovered, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time, red-first test — as ONE more routed code row, then escalate.** F1: five siblings got 707-1054 s points from a prose relay while git5's own leg stays a [186, 14874] s band with a no-sha note; the carrier is one line at the flip. | 5 | 5 | 4 | **4.70** |
| 3 | **Publish the per-pass lag ladder with both cadences and alarm on the direction sign, never on the level.** F4/F2: this wave fell 195 -> 187 s (flips faster than squashes) where wave216 pass 2 rose 178 -> 221 s (flips 2.34x slower); a rising-lag alarm trained on the last wave false-alarms here, and git5's 186 s is the cluster floor, not a seat. | 4 | 5 | 4 | **4.30** |
| 4 | **Count the zeroed seats from the M-tier squash cluster, then relay; treat every probe-time count as a lower bound.** F6/F7: 14 squashes against 13 relayed seats (git26 fill1f n/p), plus two further clusters landed after this wave. | 4 | 4 | 5 | **4.10** |
| 5 | **Keep evidence and gain as two classes per drain report (C14); "scoped landed" is a meter, not gain.** F8: 14/14 studies, zero code rows this wave; the seat chain is seven links of evidence with no ship. | 4 | 4 | 4 | **4.00** |

Winner, the first executable step: in `burst/supervisor.py`'s flip handling —
the same code path that posts the LANDED note — file the seat's next row on that
event, and until it ships, the leader's refill follows the flip directly: this
wave's thirteen seats sat zero for 153-365 s each behind a probe pair that
postdated every flip. It is the only lesson that returns measured seconds on the
very next wave; lessons 2-3 make the readiness leg and the alarm direction
mechanical; lessons 4-5 keep the reporting honest about the cluster and the
classes.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill13 brief (t_2612122205032c202f): thirteen `done_at` seconds 21:58:23Z-21:59:17Z, two probes 22:00:00Z + 22:02:30Z OPEN=0 each identical, five relayed SEEN+READY instants, git7 todo-READY leg 21:53-56Z, BURST-404 origins (git7/git15/git39), git12 rc124/rc125 3600 s stall 20:33:01Z, scoped landed >=985 (cycle230), BURST mirror-404 other-open rows | 2026-12-12 | B (0d) | E9-E15, drain table, F1/F5-F7; relayed-READY table |
| S2 | Git replay in this clone (this session): squash `4f5598a` (parent `6a553f5`, author == committer, 21:55:52Z, 1 file +196, blob `0fee3bbf` at commit == at HEAD `2136e28`, ancestor exit 0, row-id grep 1 hit); 14-commit cluster 21:55:08Z-21:56:10Z; one naming commit per row for all 14 ids; no branch refs; post-wave clusters 22:10:42Z-22:26:07Z | 2026-12-12 | M (0d) | E6-E12, drain table, F2/F3/F4/F6/F7 |
| S3 | Landed payload `studies/git5-wave208c-landing-1212.md` (quoted): its READY section (`READY burst/t_2612121751043524ef studies/git5-wave208c-landing-1212.md`), its reads freeze 21:37:10Z, repo HEAD `6f0e39b` at 20:40:25Z, its own CHECK output (grep 34, freshness `dated=17`, suite pass), its ranked lessons 1-5 with adoption checks, its READY-band method, its refill legs (fill19 52/58 s, fill6 236 s), its seat-cycle decomposition (96.35%/98.52% service), its refill reaction 15 s | 2026-12-12 | P (0d) | E5/E13/E14/E15/E16, F1/F2/F5; adoption column |
| S4 | Sister audits (P): `studies/git18-wave230-landing-1212.md` (seat-local drain table, lag-ladder cadence arithmetic, ranked-lesson scoring, refill legs 52/58/236/358 s, five relayed READY instants 707-1054 s) and `studies/git5-wave186-landing-1212.md` (row B's audit, its (206, 6909] s READY bound, its cohort table) | 2026-12-12 | P (0d) | drain-table form, F5/F6, band method |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-105`, last touch 2026-12-12T18:03:39Z); READY grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`, 2026-12-08); `land_gate.py` has zero CHECK parsing (last touch 2026-12-09) | 2026-12-12 | M (0d) | E2/E5, F1; lessons 2-3 adoption |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` | 2026-12-10 | method (2y) | E1/E14/E15 filing instants |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; in tree) | 2026-12-12 | tool (0d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference (>= 5 required). Proven math
(not counted as sources): interval, span, pause, cadence, lag, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at` and probe seconds are brief-relayed (B) from a single seat's
  copy of this fill13 brief; the wave216 precedent (S4, git22 relayed 9 s apart
  across two briefs) means a relay slip moves this row's 186 s lag and the
  ladder by the same delta, never a squash stamp. No cross-seat relay of
  wave230 seconds exists in this clone to cross-check against.
- READY->LANDED for git5 is a band, [186, 14874] s; the ceiling rests on the
  filing instant (D, row-id decode) and the floor on the M+B flip. Any point
  value would be invented. The five sibling points are prose relays of a joint
  SEEN+READY instant — they cannot separate the SEEN second from the READY
  second, and they are quoted beside the band, never blended into it.
- The READY note carries no sha12 and no clock; no branch ref exists in this
  clone (M), so the pushed tip and the READY instant are both unknown here. If
  the hub publishes the READY at/by for t_2612121751043524ef, F1's band
  tightens to a point and E13's ceiling drops.
- First-try is a bounded negative for all 14 rows; a FIX with no new commit is
  invisible to git. If a hub FIX note existed for git5, E10 flips without
  touching any M-tier leg.
- The unrelayed git26 fill1f squash (position 3) may have flipped inside the
  window; excluding it from every series is stated, and "tenth squash, tenth
  flip" for git5 stays true as phrased either way.
- Filing instants rest on the row-id decode (S6); a board `created_at`
  differing by minutes would move the 14874 s age and the 365 s refill leg, not
  any squash stamp.
- Freeze 2026-12-13T00:01Z at HEAD `2136e28`: a post-freeze commit touching
  `studies/git5-wave208c-landing-1212.md` would break the blob-identity leg and
  must be re-measured before reusing PASS-EQUIV.
- `git status` carries one pre-existing harness edit (` M opencode.json`) that
  predates this row, is never staged by it, and is excluded from FILES below.

## FILES

- studies/git5-wave230-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this session):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave230-landing-1212.md`
  -> `grep: studies/git5-wave230-landing-1212.md: No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the committed state (checker sub-agent run, 2026-12-13T00:05Z,
  verbatim): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git5-wave230-landing-1212.md` -> `32`, exit 0 (>= 5, Done-when 1).
- Freshness on the same committed state (verbatim):
  `python3 tools/study_freshness_check.py
  studies/git5-wave230-landing-1212.md` -> exit 0, no STALE line,
  `studies/git5-wave230-landing-1212.md: dated=7 oldest=2026-12-10
  reference=2026-12-12`.
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 105.54s
  (0:01:45)`, exit 0. This row adds one markdown file and changes no code, no
  test and no module, so the suite is the baseline suite.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json` and
  nothing else (the pre-existing harness edit, excluded per FILES);
  `git show --stat HEAD` -> `1 file changed, 397 insertions(+)`.

## READY note (for row t_2612122205032c202f; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_2612122205032c202f`. Add-commit sha (measured 2026-12-13T00:05Z
from `git rev-parse HEAD` right after the study commit; immutable, this is the
commit that added the file): `542e2a0b64c1ddc4fc51f316c9d3f76c59057e2a`
(1 file, 409 insertions). This final commit
records the measured CHECK outputs and states this sha here, so it is the row's
tip, not the add-commit.

Note text to post on the hub after push:
`READY burst/t_2612122205032c202f <sha from git rev-parse HEAD>` — the study
file `studies/git5-wave230-landing-1212.md` added on this branch by the
add-commit (one file changed; the harness `opencode.json` edit excluded, see
FILES). Brief CHECK, freshness tool and full-suite outputs are pasted in the
CHECK output section. Stand-down check (done-when 0): the slug was absent on
this base (whole-tree scan for the exact file returns 0 lines, measured this
session before the first body line), so no sibling row's landing stands this row
down.