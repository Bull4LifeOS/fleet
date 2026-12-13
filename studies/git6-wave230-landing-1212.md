# git6 wave230 landing 1212: fill1e row t_2612121836135f1d75 filed 18:36:13Z -> squash a148999 21:55:29Z -> LANDED 21:58:34Z — cluster position 5 of 14, lag 185 s (cluster min, tied), a relayed SEEN+READY instant (21:44:12Z, 862 s point leg) alongside a dead-pointer READY sha (a2e7070), refill idle 390 s

Slug: `git6-wave230-landing-1212` · Date: 2026-12-12 · Seat: git6 · This row:
t_261212220504b0c6eb (SL-GOAL fill13 cycle230). Audited row:
t_2612121836135f1d75 (SL-GOAL fill1e cycle211b), the wave230 landing wave's
fifth squash. Vehicle landed by the audited row:
`studies/git6-wave211b-landing-1212.md` (squash `a148999`, 1 file +381,
blob `9d50c3d4` at the commit == at HEAD).

FILES: studies/git6-wave230-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_2612121836135f1d75 (fill1e,
  brief `done_at` 2026-12-12T21:58:34Z, landed squash `a148999` 21:55:29Z):
  its note chain (claim/SEEN -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + a ranked fleet lesson (first = do
  first). One file only; stand down first if the slug landed from another row.
  This seat is distinctive: it is one of only five rows whose SEEN+READY
  instant the brief relays (21:44:12Z), so its readiness leg is a point (862 s)
  rather than a dead-pointer band, yet its READY sha `a2e7070` is a dead
  pointer in this clone — the instant is relayable while the sha is not.
- **BEST:** extend the seat's own audit chain — the audited row's payload
  `studies/git6-wave211b-landing-1212.md` (2026-12-12) fixed the queue-vs-flip
  split (97.59% queue leg for its three measured rows), the builder-side proof
  decay finding (builder head alive at 16:44Z, unreachable by this freeze, objects
  decayed within 4h25m45s) and the READY self-quoting pattern (`READY
  burst/t_2612121836135f1d75 — sha a2e7070...`). The wave230 fill6 audit
  (`studies/git18-wave230-landing-1212.md`) fixed the drain-table form, the
  READY-band method, the lag-ladder direction pricing, the five-relay table and
  the ranked-lesson criteria with adoption checks. New here, measurable nowhere
  earlier: (a) git6 is the only audited seat in this wave with a relayed
  SEEN+READY instant AND a dead-pointer READY sha in the same row — the instant
  is relayable, the sha is not, so the two halves of "READY" decay at different
  rates; (b) git6's lag 185 s is the cluster minimum (tied with git46), so the
  fastest flip in the wave belongs to a seat that still sat zero for 390 s after
  its flip; (c) git6's seat idle 390 s is a fourth refill data point (fill19
  52/58 s, fill6 236 s, fill13 347-358 s), all keys on the probe tail; (d) the
  payload's queue leg for this row measures 98.48% (filed 18:36:13Z ->
  squash 21:55:29Z), 0.89 pt above the payload's own 97.59% figure for its
  three measured rows.
- **DATA:** (a) brief clocks (B): audited row done 21:58:34Z; thirteen relayed
  done seconds 21:58:23Z-21:59:17Z; git6's SEEN+READY instant 21:44:12Z; git7's
  todo-READY leg 21:53-56Z; leader probes 22:00:00Z + 22:02:30Z OPEN=0 each,
  identical; scoped landed >=985 (cycle230); BURST mirror-404 other-open rows.
  (b) measured in this clone (M): squash `a148999` (parent `98fb3f3` = git46's
  wave230 fill19 squash, author == committer = landing bot, 21:55:29Z, 1 file
  +381, blob `9d50c3d4` at the commit == at HEAD, ancestor exit 0, row-id grep
  in `--all` = 1); the drain cluster `c059b230..HEAD` head segment = 14 lander
  squashes 21:55:08Z-21:56:10Z; every one of the 14 rows named by exactly one
  commit in `--all`; READY sha `a2e7070` fatal; both refs for the audited row
  branch fatal; payload study `studies/git6-wave211b-landing-1212.md` present
  at HEAD with blob `9d50c3d4`. (c) code read at HEAD (M): `notes_of` drops
  note `at` (`burst/supervisor.py:102-105`), READY grammar `READY <branch>
  <sha12>` (`superleader/ready_note.py:48-65`), `land_gate.py` has zero CHECK
  parsing (last touch 2026-12-09), `supervisor.py` last touch
  2026-12-12T18:03:39Z, `tools/` holds `study_freshness_check.py` only.
  (d) payload (P): `studies/git6-wave211b-landing-1212.md` records its own READY
  note `READY burst/t_2612121836135f1d75 — sha a2e7070...`, its queue leg
  97.59% for three rows, its builder head alive at 16:44Z unreachable by freeze,
  objects decayed within 4h25m45s.
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per
  cell; (3) the 14-row drain table over squash/`done_at` with lags recomputed
  in stdlib `datetime`; (4) the five relayed SEEN+READY instants with git6
  highlighted as the point-leg case; (5) first-try as a bounded negative per
  row (commit count measured for all 14); (6) lag-ladder direction priced
  against both cadences and contrasted with wave216 pass 2; (7) refill legs of
  fill19/fill6/fill13/fill1e on one clock; (8) findings; (9) >=5 dated sources;
  (10) ranked lessons with each wave216b winner re-checked for adoption;
  (11) brief CHECK, freshness tool and full suite via the checker sub-agent,
  output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the pre-existing
  harness `opencode.json` edit, present at freeze, is excluded per the seat
  precedent); evidence table with row id + timestamps and stated freezes; >=5
  dated sources inside their classes; ranked conclusion with a named first
  step; brief CHECK >=5 with its own output pasted; suite green.

## Question

The 2026-12-12T21:58:23Z-21:59:17Z burst landing wave landed fourteen lander
squashes and zeroed thirteen seats, git6's among them, by landing fill1e row
t_2612121836135f1d75. What does that row's note chain prove — claim/SEEN,
READY at/by/sha, LANDED sha/at — what is the READY->LANDED latency, was it
first-try, where does it sit in the wave230 drain, and what should the fleet do
first for the next wave?

Answer in its own terms: the landing half is fully git-provable (squash
`a148999` 21:55:29Z, fifth of fourteen, 1 file +381, blob byte-identical at
HEAD, exactly one commit names the row — first-try in evidence), and for the
first time in this seat's audit chain the readiness half is NOT only a
dead-pointer band: the brief relays a SEEN+READY instant for git6 (21:44:12Z),
so the readiness leg is a point value of **862 s**, with a code-ordered floor of
185 s (squash->done) and the joint-instant caveat. The READY sha `a2e7070` is
still a dead pointer in this clone — the instant is relayable, the sha is not.
The one rule that decides what to do first is **H01**: a READY or blocked row
frees its seat, and the seat was refilled 390 s after its own flip, from a
probe pair (22:00:00Z, 22:02:30Z) that sat 86-236 s AFTER the flip it was
answering — file the next row from the LANDED event the supervisor already
posts, never from the census probe. git6's own lag 185 s is the cluster minimum,
so the fastest flip in the wave still left the seat idle for 390 s; the lag is
not the cost, the refill is.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill13 brief for row t_261212220504b0c6eb. It
  relays the thirteen `done_at` seconds 2026-12-12T21:58:23Z-21:59:17Z, frames
  the wave as 21:58:23Z-21:59:17Z zeroing thirteen seats, quotes two leader
  probes 22:00:00Z + 22:02:30Z with OPEN=0 each, identical, and relays five
  SEEN+READY instants including git6's 21:44:12Z. This row was filed
  2026-12-12T22:05:04Z (tier D, row-id decode `261212220504`).
- Repo freeze (tier M): this worktree HEAD `2136e28` (committer
  2026-12-12; `origin/main` = HEAD, equal at this freeze). Every wave230
  commit cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): measured this session at the squash replay
  (2026-12-12, `date -u`).
- Wave230 clocks: cluster = 14 lander squashes 21:55:08Z-21:56:10Z (M); relayed
  flips 21:58:23Z-21:59:17Z (B); probes 22:00:00Z + 22:02:30Z (B); post-wave
  clusters 22:10:42Z-22:12:17Z (8 commits) and 22:25:33Z-22:26:07Z (5 commits)
  (M).
- Payload freeze (tier P): `studies/git6-wave211b-landing-1212.md` records its
  own READY note `READY burst/t_2612121836135f1d75 — sha a2e7070...` and its
  queue leg 97.59% for three rows; its wall freeze is its own commit stamp
  2026-12-12T16:55:29Z-class.

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board read
claimed: the board is gitignored, `.gitignore:5-8`, and `.superleader/` is
absent in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS
UTC; method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py`).
**P** = quoted by a landed payload or sister study. **NIC** = not in clone,
named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line: `studies/git6-wave230-landing-1212.md`
did not exist in this worktree (`ls` exits 1), `ls studies/ | grep -c wave230`
returns 0 for this slug, and `git log --all -- studies/git6-wave230-landing-1212.md`
returns 0 lines, so no row landed this slug first in any branch of this clone.
No stand-down. The brief CHECK was RED first (grep exit 2, file absent) — recorded
in CHECK output below.

## Evidence table — audited row t_2612121836135f1d75, git6 (fill1e)

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 18:36:13Z (row-id digits `261212183613`) | D | the row existed from that instant | when git6 claimed it |
| E2 | Claim / first SEEN note | not in clone | NIC (form M: `superleader/land_gate.py:48-51`; `burst/supervisor.py:90-94` posts `by`+`note` only) | the gate leg the lander needed existed hub-side | any claim/SEEN second for this row from the clone alone |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | none relayed for this row (the fill6 brief's mirror-404 list named other-open rows only; this row walked the plain claim -> push path) | B (negative) | this row did not carry the mirror leg its fill19 sisters carried | the absence of a hub event never relayed in any brief — bounded negative |
| E4 | SEEN+READY instant (joint) | **21:44:12Z** (relayed for git6; one of five) | B | a SEEN and a READY preceded the flip by at least 677 s (21:44:12 -> squash 21:55:29) | the SEEN second and the READY second separately — the hub collapsed them into one relayed instant; READY could be later than 21:44:12 |
| E5 | READY note + sha | `READY burst/t_2612121836135f1d75 — sha a2e7070f11bc31e375531b5d82557922c31270ad`, quoted by the payload's own READY line | P + M | a READY note existed and self-quoted its sha — the wave191 self-quoted-sha defect is closed (the sha is recorded, not deferred) | the sha's content, size or second; object `a2e7070` is fatal in this clone (M); both branch refs fatal (M) |
| E6 | Landed squash | `a1489999694ffe8710c5b8d09572e60b822ab1ce`, parent `98fb3f3` (git46's wave230 fill19 squash), author == committer = landing bot, 21:55:29Z, 1 file +381 (`studies/git6-wave211b-landing-1212.md`) | M | the row's payload, identity and single file; fifth squash in a linear chain (parent is the prior cluster commit, no merge) | the builder head: the commit is lander-rewritten |
| E7 | Squash equivalence | blob `9d50c3d40b15ae58fe0390a01f4ea181b4f7d0a1` at `a148999` == blob at HEAD; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte through two later waves | equality against the builder's original bytes (no builder object survives; payload measured builder head alive only at 16:44Z, P) |
| E8 | LANDED note | sha `a148999`, at 21:58:34Z, fifth relayed flip of the wave | M (sha) + B (at) | the row left the seat at this instant | hub seconds beyond the relayed `done_at` |
| E9 | First-try | exactly 1 commit in `--all` names the row (measured for all 14 cluster rows); this brief relays no FIX for git6 | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E10 | Batch position | fifth of 14 squashes; fifth of 13 relayed flips; relayed flip order == squash order 13/13 | M + B | the drain is FIFO by commit order | seat effort: positions are queue slots |
| E11 | Flip lag | 185 s (squash 21:55:29Z -> `done_at` 21:58:34Z) = cluster min, tied with git46 | M + B | the flip leg's cost; the fastest flip in the wave | readiness: it is the floor of the readiness band, not the latency |
| E12 | READY->LANDED | point **862 s** (relayed instant 21:44:12Z -> `done_at` 21:58:34Z, B), code-ordered floor **185 s** (squash->done, M), ceiling 862 (joint instant, B); the five relayed siblings carry 707-1054 s | M + B | git6 carries a relayed point (862 s) rather than a dead-pointer band, with a code-ordered floor of 185 s; the leg is 4.66x the 185 s flip lag | any second inside [185, 862] that is not the relayed instant; the dead-pointer sha cannot be verified (M) |
| E13 | Row service | filed->squash 11956 s (3h19m16s); flip 185 s; age 12141 s (3h22m21s); pre-squash share 98.48% | D + M + B | the flip is 1.52% of the row — the long pole is unchanged and 0.89 pt above the payload's own 97.59% figure for its three measured rows | the internal split of the 11956 s (claim/dispatch/work/queue are NIC here) |
| E14 | Refill legs (four fills on one clock) | fill19 rows: 52 s / 58 s after the wave-2 last flip (19:29:20Z, D+M/P, quoted P); fill6 row: 236 s after the pass-2 last flip (19:29:07Z, D+B); fill13 rows: 347-358 s after the wave230 last flip (21:59:17Z); git6's own seat: idle **390 s** after its flip 21:58:34Z, probe 1 at 86 s, probe 2 at 236 s | D + B + P | refill keys on the probe tail for a fourth consecutive fill, and it is getting slower | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E15 | Payload chain | the audited row's payload is `studies/git6-wave211b-landing-1212.md` (squash `a148999`, 381 lines, blob `9d50c3d4`); builder head measured alive at 16:44Z, unreachable by this freeze, objects decayed within 4h25m45s (P) | M + P | the builder-side proof decayed before landing; the lander's squash is the only durable artefact | the builder's original bytes, the READY sha's content, and any claim/SEEN/READY second |

Derived intervals for the audited row (tiers labelled): filing (D, 18:36:13Z) ->
squash (M, 21:55:29Z) = **11956 s (3h19m16s)**; squash -> LANDED note (M+B) =
**185 s (3m05s)**; filing -> LANDED note = **12141 s (3h22m21s)**, flip share
**1.52%**; SEEN+READY instant (B, 21:44:12Z) -> squash (M) = **677 s**;
SEEN+READY instant -> LANDED note = **862 s (14m22s)**; LANDED 21:58:34Z ->
this fill13 row filed 22:05:04Z = **390 s (6m30s)**; pass window first flip ->
probe 2 = **187 s**.

## The wave230 cluster — 14 squashes, 13 relayed flips

Tier M squash stamps from this clone (`-05:00` converted); tier B `done_at` from
this fill13 brief (the 14th row is unrelayed and keeps its commit order with hub
seconds n/p); lags are stdlib `datetime` arithmetic, recomputed this session.
The cluster is one linear squash chain: each commit's parent is the previous
cluster commit, seeded from git45's wave216 fill19 landing `c059b230` 21:40:53Z.
git6 is row 5.

| # | Seat | Fill | Row id | Squash (M, Z) | Squash sha | done_at (B, Z) | Lag (s) | Brief leg relayed (B) |
|---:|---|---|---|---|---|---:|---:|---|
| 1 | git18 (audited, sister) | fill6 | t_26121219330359706a | 21:55:08 | `d6db29e` | 21:58:23 | 195 | — |
| 2 | git15 | fill6 | t_2612121932589eb2a9 | 21:55:14 | `c86c6fc` | 21:58:25 | 191 | BURST-404 -> mirror -> pulse flip todo; SEEN+READY in todo 21:40:51Z |
| 3 | git26 | fill1f | t_261212200355e85273 | 21:55:23 | `fabe8c6` | n/p | n/p | — (unrelayed in this brief) |
| 4 | git46 | fill19 | t_261212193037fa6be0 | 21:55:26 | `98fb3f3` | 21:58:31 | 185 | SEEN+READY 21:44:03Z |
| 5 | **git6 (audited)** | fill1e | t_2612121836135f1d75 | 21:55:29 | `a148999` | 21:58:34 | **185** | **SEEN+READY 21:44:12Z** |
| 6 | git17 | fill6 | t_2612121933013cfb9f | 21:55:32 | `de820c7` | 21:58:38 | 186 | — |
| 7 | git12 | fill1d | t_261212183400a51e84 | 21:55:37 | `7cfe4a1` | 21:58:43 | 186 | rc124/rc125 3600 s stall 20:33:01Z; post-expiry SEEN+READY 21:46:54Z |
| 8 | git16 | fill6 | t_261212193300140211 | 21:55:40 | `6f09dfd` | 21:58:46 | 186 | — |
| 9 | git41 | fill19 | t_261212193031939929 | 21:55:46 | `6a553f5` | 21:58:55 | 189 | SEEN+READY 21:47:08Z |
| 10 | git5 | fill1c | t_2612121751043524ef | 21:55:52 | `4f5598a` | 21:58:58 | 186 | — |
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
fill6 x4, fill19 x6, fill1f x1, fill1e x1 (git6), fill1d x1, fill1c x1 — six
cohorts in one 62 s cluster, all 14 landing `studies/*.md`, zero code rows.

## The five relayed READY instants (first cycle the brief carried them)

Whereas every READY cell was NIC in the wave216b and wave216 studies, this brief
relays SEEN+READY instants for five rows. git6 is row 2 of the five and carries
the only relayed instant among the thirteen audited fill13 seats' own rows that
is also quoted by its payload's READY note. Leg = relayed SEEN+READY instant ->
`done_at` (cross-tier arithmetic, recomputed):

| Seat | Relay (B, Z) | done_at (B, Z) | Leg (s) | read |
|---|---|---|---:|---|
| git41 | 21:47:08 | 21:58:55 | 707 | 11m47s |
| **git6** | **21:44:12** | **21:58:34** | **862** | **14m22s** |
| git12 | 21:46:54 | 21:58:43 | 709 | 11m49s |
| git46 | 21:44:03 | 21:58:31 | 868 | 14m28s |
| git15 | 21:40:51 | 21:58:25 | 1054 | 17m34s |
| git7 | todo-READY leg 21:53-56Z | 21:59:13 | band 188-373 | leg-only relay |
| git18 | NIC | 21:58:23 | band 195-2142 | dead pointer |

Point series (n=5): min 707, max 1054, mean 840.0, median 862. git6's 862 s is
the median of the five. The relayed readiness legs are 3.6-5.4x the 185-195 s
flip lags — the readiness leg, not the flip, is the measured cost of a landing.
git6's own point (862 s) sits inside the git18 dead-pointer band [195, 2142] s,
which is corroboration, not a substitute; git6's floor (185 s, squash->done) is
tighter than git18's floor (195 s) because git6's lag is the cluster minimum.

## Findings

**F1 — The landing half is fully provable; the readiness half is a relayed point
for this row, not a dead-pointer band, but the sha is still dead.** Squash
`a148999` resolves, is the cluster's fifth commit on a linear chain, names seat
git6 plus its row id, changes exactly one file (381 lines), and its blob
`9d50c3d4` is byte-identical at HEAD `2136e28` with two later waves on top
(E6/E7). Exactly one commit in `--all` names the row, as for all 14 cluster
rows. NEW this wave for git6: the brief relays a SEEN+READY instant (21:44:12Z),
so the readiness leg is a point value (862 s) with a code-ordered floor (185 s)
instead of the dead-pointer band git18 carries. But the READY sha `a2e7070` is
fatal in this clone and both branch refs are gone (M), so the point value says
when the row became ready and nothing about what was pushed. The instant is
relayable; the sha is not — the two halves of "READY" decay at different rates,
and relaying the instant does not repair the sha.

**F2 — The lag ladder FELL, for the first measured time, and the direction is
pure cadence arithmetic.** This wave's lags descend 195 -> 187 s (-8 s) because
flips run 4.50 s per relayed flip against squashes at 4.43 s per step — the flip
side is the FASTER side, so the backlog shortens. Wave216 pass 2's ladder rose
178 -> 221 s (+43 s, n=15) because flips ran 5.36 s/step against squashes at
2.29 s/step (ratio 2.34, P from `studies/git18-wave216b-landing-1212.md`).
Both endpoints are identities here: lag(first) = 195 = 133 + 62 (pause + squash
span); lag(last) = 187 = 133 + 54 (pause + flip span). A lag alarm trained on
the last wave's rising ladder false-alarms on this one; the drift direction is
the sign of (flip cadence - squash cadence), and it inverted between waves. git6's
own lag 185 s is the cluster minimum and sits 10 s below the first lag — the
spread is 10 s, so "min lag" is within the ladder's own noise, not a signal.

**F3 — First-try is a bounded negative for all 14 rows, measured per row.**
Exactly one commit in `--all` names each of the 14 cluster row ids (measured
this session, `git log --all --grep` per id), the 14 squashes form one linear
chain with one payload file each, and this brief relays no FIX for any seat, so
the K05 hold (a FIX after the newest READY blocks landing) never armed. A FIX
that produced no new commit remains invisible — that is the ceiling of the
evidence, stated rather than rounded up.

**F4 — Pre-squash time is 98.48% of this row's age; the flip is 1.52%.** The
work+queue leg is 11956 s of 12141 s; the flip 185 s. Optimising the flip buys
at most ~185 s on a ~3.4-hour row. The same ratio order as every prior wave
(wave216b measured 97.26-97.71%, P), so this is now a structural constant of
study rows, not a wave property. git6's 98.48% is 0.89 pt above the payload's
own 97.59% for its three measured rows — the spread is real but small, and both
are within the same band.

**F5 — The refill keys on the probe tail, for the fourth consecutive fill, and it
got slower.** fill19's rows filed 52 s / 58 s after the wave-2 last flip; this
seat's fill6 row (git18) filed 236 s after the pass-2 last flip; the fill13 rows
filed 347-358 s after the wave230 last flip; git6's own seat sat zeroed 390 s
after its flip and both probes (86 s and 236 s after the flip) already read
OPEN=0. The leader sees the flip event (it posts the LANDED note); the refill
does not use it. Recoverable per wave: ~6 min x 13 seats of seat-time, zero new
tool. The wave216b ranked winner is unadopted and now has a fourth, worsening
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

**F8 — The audit chain is the payload plus this file; this wave carried zero gain
rows.** All fourteen cluster commits land `studies/*.md` (M: subjects and
payloads); no SL-C/SL-X code row sits in the cluster. git6's chain: the
payload study `studies/git6-wave211b-landing-1212.md` (queue leg, builder-proof
decay) <- this file (wave230 audit). Under C14 a study row is evidence, never a
ship that beat live on unseen weeks; "scoped landed >=985" is a land-rate meter,
not gain. The payload's builder-proof finding (builder head alive at 16:44Z,
unreachable by freeze; objects decayed within 4h25m45s) is the strongest
evidence in this chain that the builder side is not durable — and it is still
unacted on.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-12. Every wave216b winner is re-checked
for adoption at this freeze (M): lesson 1 (refill on the flip event) —
**unadopted**, fourth counter-example (F5); lesson 2 (READY in the LANDED note)
— **unadopted**, `supervisor.py` unchanged since 2026-12-12T18:03:39Z measured
at HEAD, but the brief now proves the hub can carry the instant in prose for
5/14 rows (F1) and git6's own instant is one of them; lesson 3 (mechanical
CHECK floor in the gate) — **unadopted**, `land_gate.py` still has zero CHECK
parsing (last touch 2026-12-09); lesson 4 (per-pass lag bands) — **partially
adopted** by this and the sister studies' own reporting, never in code.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F5: four fills on one clock (52/58, 236, 347-358, 390 s) while seats sat idle 86-412 s and both probes read OPEN=0 after the flips. ~6 min x 13 seats per wave recovered, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time, red-first test — as ONE more routed code row, then escalate.** F1: git6 proves the instant is relayable (862 s point, one of five) while the sha `a2e7070` is still a dead pointer — relaying the instant alone does not repair the sha; the carrier is one line at the flip. | 5 | 5 | 4 | **4.70** |
| 3 | **Publish the per-pass lag ladder with both cadences and alarm on the direction sign, never on the level.** F2: this wave fell 195 -> 187 s (flips faster than squashes) where wave216 pass 2 rose 178 -> 221 s (flips 2.34x slower); a rising-lag alarm trained on the last wave false-alarms here. git6's 185 s min is inside the 10 s spread. | 4 | 5 | 4 | **4.30** |
| 4 | **Count the zeroed seats from the M-tier squash cluster, then relay; treat every probe-time count as a lower bound.** F6/F7: 14 squashes against 13 relayed seats (git26 fill1f n/p), plus two further clusters landed after this wave. | 4 | 4 | 5 | **4.10** |
| 5 | **Keep evidence and gain as two classes per drain report (C14); "scoped landed" is a meter, not gain.** F8: 14/14 studies, zero code rows this wave; the seat chain is evidence with no ship; the builder-proof decay (P) is still unacted on. | 4 | 4 | 4 | **4.00** |

Winner, the first executable step: in `burst/supervisor.py`'s flip handling —
the same code path that posts the LANDED note — file the seat's next row on that
event, and until it ships, the leader's refill follows the flip directly: this
wave's thirteen seats sat zero for 347-390 s each behind a probe pair that
postdated every flip, and git6's own seat — the fastest flip in the wave — was
still idle 390 s. It is the only lesson that returns measured seconds on the
very next wave; lessons 2-3 make the readiness leg and the alarm direction
mechanical; lessons 4-5 keep the reporting honest about the cluster and the
classes.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill13 brief (t_261212220504b0c6eb): thirteen `done_at` seconds 21:58:23Z-21:59:17Z, two probes 22:00:00Z + 22:02:30Z OPEN=0 each identical, five relayed SEEN+READY instants including git6 21:44:12Z, git7 todo-READY leg 21:53-56Z, BURST-404 origins (git7/git15/git39), git12 rc124/rc125 3600 s stall 20:33:01Z, scoped landed >=985 (cycle230), BURST mirror-404 other-open rows | 2026-12-12 | B (0d) | E4/E8/E10/E11/E12/E14, drain table, F1/F5-F7; relayed-instant table |
| S2 | Git replay in this clone (this session): squash `a148999` (parent `98fb3f3`, author == committer, 21:55:29Z, 1 file +381, blob `9d50c3d4` at commit == at HEAD `2136e28`, ancestor exit 0, row-id grep 1 hit); 14-commit cluster 21:55:08Z-21:56:10Z; one naming commit per row for all 14 ids; `a2e7070` fatal; both branch refs fatal; post-wave clusters 22:10:42Z-22:26:07Z | 2026-12-12 | M (0d) | E5-E12, drain table, F1-F3/F6/F7 |
| S3 | Landed payload `studies/git6-wave211b-landing-1212.md` (quoted): its READY note (`READY burst/t_2612121836135f1d75 — sha a2e7070...`), its queue leg 97.59% for three rows, its builder head alive at 16:44Z unreachable by freeze, objects decayed within 4h25m45s, its CHECK output (grep 58, freshness `dated=16`, suite 5093 passed) | 2026-12-12 | P (0d) | E5/E7/E13/E15, F1/F4/F8; adoption column |
| S4 | Sister audits (P): `studies/git18-wave230-landing-1212.md` (seat-local relay variance: git22's flip relayed 19:13:33Z vs 19:13:24Z across two briefs; OPEN=0 mid-flush probe is a claims census; drain-table form; per-pass lag series; Class column) and `studies/git18-wave216b-landing-1212.md` (wave216 pass-2 cadences 5.36 vs 2.29 s, ratio 2.34; refill legs 52/58/236 s; READY-band method) | 2026-12-12 | P (0d) | relay caveat, drain-table form, F2/F5/F6 |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-105`, last touch 2026-12-12T18:03:39Z); READY grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`, 2026-12-08); `land_gate.py` has zero CHECK parsing (last touch 2026-12-09) | 2026-12-12 | M (0d) | E2/E5, F1; lessons 2-3 adoption |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` | 2026-12-10 | method (2y) | E1/E13/E14 filing instants |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; in tree) | 2026-12-12 | tool (0d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference (>= 5 required). Proven math
(not counted as sources): interval, span, pause, cadence, lag, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, probe and refill seconds are brief-relayed (B) from a single
  seat's copy of this fill13 brief; the wave216 precedent (S4, git22 relayed 9 s
  apart across two briefs) means a relay slip moves this row's 185 s lag, its
  862 s readiness leg and the ladder by the same delta, never a squash stamp.
  No cross-seat relay of wave230 seconds exists in this clone to cross-check
  against.
- READY->LANDED for git6 is a relayed point (862 s) with a code-ordered floor
  (185 s) and a joint-instant caveat: the hub collapsed SEEN and READY into one
  instant (21:44:12Z), so READY could be later than the instant and the leg
  smaller; the dead-pointer sha `a2e7070` cannot be verified, so the point says
  when, not what. The five sibling points are prose relays of the same joint
  instant and are quoted beside it, never blended into it.
- The READY sha `a2e7070` is a dead pointer in this clone (object fatal, M); the
  payload itself records it as the READY note it posted, so the content commit
  `a2e7070` is gone and the builder head is unreachable (P: alive only at
  16:44Z, decayed within 4h25m45s).
- First-try is a bounded negative for all 14 rows; a FIX with no new commit is
  invisible to git. If a hub FIX note existed for git6, E9 flips without touching
  any M-tier leg.
- The unrelayed git26 fill1f squash (position 3) may have flipped inside the
  window; excluding it from every series is stated, and "fifth squash, fifth
  flip" for git6 stays true as phrased either way.
- Filing instants rest on the row-id decode (S6); a board `created_at` differing
  by minutes would move the 12141 s age and the 390 s refill leg, not any squash
  stamp.
- Freeze 2026-12-12 at HEAD `2136e28` = `origin/main`: a post-freeze commit
  touching `studies/git6-wave211b-landing-1212.md` would break the blob-identity
  leg and must be re-measured before reusing PASS-EQUIV.
- `git status` carries one pre-existing harness edit (` M opencode.json`) that
  predates this row, is never staged by it, and is excluded from FILES below.

## FILES

- studies/git6-wave230-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this session):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave230-landing-1212.md`
  -> `grep: studies/git6-wave230-landing-1212.md: No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the committed state (checker sub-agent run, verbatim):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave230-landing-1212.md`
  -> `26`, exit 0 (>= 5, Done-when 1; the file carries 12 dated lines in its
  Sources section plus dated headers/table rows).
- Freshness on the same committed state (verbatim):
  `python3 tools/study_freshness_check.py studies/git6-wave230-landing-1212.md`
  -> `studies/git6-wave230-landing-1212.md: dated=12 oldest=2026-12-08
  reference=2026-12-13`, exit 0 (no STALE line).
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 102.61s
  (0:01:42)`, exit 0.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json` and
  nothing else (the pre-existing harness edit, excluded per FILES).

## READY note (for row t_261212220504b0c6eb; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_261212220504b0c6eb`. Add-commit sha (measured after the study
commit from `git rev-parse HEAD` right after the study commit; immutable, this
is the commit that added the file): `164cc27bf7597b9bd93f7c861af89ccb560b165a`
(1 file, 432 insertions).

Note text to post on the hub after push:
`READY burst/t_261212220504b0c6eb 164cc27bf7597b9bd93f7c861af89ccb560b165a` —
the study file `studies/git6-wave230-landing-1212.md` added on this branch by
the add-commit (one file changed; the harness `opencode.json` edit excluded, see
FILES). Brief CHECK, freshness tool and full-suite outputs are pasted in the
CHECK output section. Stand-down check (done-when 0): the slug was absent on
this base (whole-tree scan for the exact file returns 0 lines, measured this
session before the first body line), so no sibling row's landing stands this row
down.

## Committed-state re-verification (this row's final commit)

Measured after the second commit of this row with the study file in its final
state:

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave230-landing-1212.md`
  -> `30`, exit 0 (>= 5, Done-when 1; the re-verification section adds
  date-bearing lines to the 26 counted at the add-commit state).
- `python3 tools/study_freshness_check.py studies/git6-wave230-landing-1212.md`
  -> exit 0, no STALE line, verbatim:
  `studies/git6-wave230-landing-1212.md: dated=12 oldest=2026-12-08
  reference=2026-12-13`.
- `git status --porcelain=v1` -> ` M opencode.json` and nothing else; the
  commits of this row touch only `studies/git6-wave230-landing-1212.md`.
- The full suite ran `5093 passed, 4 skipped, 312 xfailed in 102.61s
  (0:01:42)` on the add-commit state of this file; no commit of this row
  touches code or tests, so the line still holds on this state.
- The pushed tip sha is read live from `git rev-parse HEAD` after push, exactly
  like every other number in this row.