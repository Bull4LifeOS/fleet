# git5 wave241 landing 1212: fill13 row t_2612122205032c202f -> squash 5015080 00:26:48Z -> LANDED 00:30:47Z — position 10/20, lag 239 s, READY->LANDED 1053 s (cluster median), first-try, refill 517 s vs 365 s, row service 87.96%

Slug: `git5-wave241-landing-1212` · Date: 2026-12-12 · Seat: git5
Study date: 2026-12-12
This row: t_261213003924fcfb60 (SL-GOAL fill20 cycle241) · Audited row:
t_2612122205032c202f (SL-GOAL fill13 cycle230), the wave241 landing wave's
tenth landing · Vehicle landed by the audited row:
`studies/git5-wave230-landing-1212.md` (squash `5015080a6f`, 1 file +410,
lander-rewritten). All instants UTC (2026-12-13) unless a filing decode says
otherwise; the slug date is the local landing date, as in the wave238 sister.

FILES: studies/git5-wave241-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_2612122205032c202f (fill13,
  brief `done_at` 2026-12-13T00:30:47Z, landed squash `5015080a6f`
  00:26:48Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + a ranked fleet
  lesson (first = do first). One file only; stand down first if the slug
  landed from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload
  `studies/git5-wave230-landing-1212.md` (2026-12-12) fixed the G/B/D
  provenance, the band method for a missing READY instant, and ranked refill
  on the flip event first; the wave238 sister
  `studies/git38-wave238-landing-1212.md` fixed the point-valued READY form.
  New here, measurable nowhere earlier: (a) for the first time the brief
  relays a SEEN+READY instant for **all twenty** wave rows, so git5's leg is
  a 1053 s point (the cluster median) where wave230 left it a [186, 14874] s
  band — but the relayed READY sha `8d2ed5f156c8` is fatal in this clone, so
  the point is tier B and the lander squash is the only tier-M anchor;
  (b) the flip lag grew wave-on-wave (231-254 s, mean 236.7 s, vs 185-195 s,
  mean 187.7 s in wave230) while the squash-end -> first-flip pause stayed
  flat (129 s vs 133 s) — the growth is per-step cadence, not the pause;
  (c) the cluster is 19 studies + 1 code row (git23's SL-F playbook fix,
  the sole FIX-round row), where wave230 was 14/14 studies;
  (d) refill after this wave still keys on the probe tail (fifth point):
  probes at +134 s/+295 s after the last flip, this fill20 row filed
  +170 s after probe 2, git5's seat idle 517 s after its own flip.
- **DATA:** (a) brief clocks (B): twenty `done_at` seconds
  00:29:57Z-00:31:39Z; twenty SEEN+READY instants 00:10:04Z-00:24:34Z (git41
  last); git5 SEEN+READY 00:13:14Z sha `8d2ed5f156c8`; git23 full FIX chain
  (RED-push 2026-12-12T22:56:15Z -> pulse flip todo 00:02:36Z -> SEEN+READY
  00:04:06Z -> FIX round-1 00:11:28Z -> re-READY 00:16:36Z sha
  `11d5ce2b7de5`); leader probes 00:33:53Z + 00:36:34Z OPEN=0 each,
  identical; todo-READY pending git15/git42; scoped landed >=1046
  (cycle241). (b) measured in this clone (M): squash `5015080a6f` (parent
  `be2afdef`, author == committer = landing bot, 00:26:48Z, 1 file +410,
  blob `ab969317` at the commit == at HEAD `515968e`, ancestor exit 0,
  row-id grep in `--all` = 1); the wave cluster of 20 squashes
  00:25:43Z-00:27:48Z, done order == squash order 20/20; one naming commit
  per row for all 20 ids; both refs for the audited branch fatal; object
  for the relayed READY sha fatal; tail squashes git15 00:40:15Z / git42
  00:40:20Z landed after the brief's probe freeze. (c) code read at HEAD
  (M): `notes_of` drops note `at` (`burst/supervisor.py:102-106`), READY
  grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`),
  `land_gate.py` still has zero CHECK parsing (last touch 2026-12-09),
  `tools/test_study_door.py` absent (only `study_freshness_check.py` in
  `tools/` for studies).
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per
  cell; (3) the 20-row cluster table over squash/`done_at` with lags and
  READY->LANDED recomputed in stdlib `datetime`; (4) READY->LANDED as
  points for all 20 (git23 on its re-READY, first-READY shown separately),
  never blended with the flip lag; (5) first-try as a bounded negative per
  row (commit count measured for all 20, git23's FIX chain from the brief);
  (6) refill legs on one clock (probes, this row's filing decode, wave230's
  legs beside them); (7) findings; (8) >=5 dated sources; (9) ranked
  lessons with each wave230 winner re-checked for adoption; (10) brief
  CHECK, freshness tool and full suite via the checker sub-agent, output
  pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the
  pre-existing harness `opencode.json` edit, present at freeze, is excluded
  per the seat precedent); evidence table with row id + timestamps and
  stated freezes; >=5 dated sources inside their classes; ranked
  conclusion with a named first step; brief CHECK >=5 with its own output
  pasted; suite green.

## Question

The 2026-12-13T00:29:57Z-00:31:39Z burst landing wave swept twenty READY
rows (nineteen plus git41) and zeroed twenty seats, git5's among them, by
landing fill13 row t_2612122205032c202f. What does that row's note chain
prove — claim/SEEN, READY at/by/sha, LANDED sha/at — what is the
READY->LANDED latency, was it first-try, where does it sit in the wave241
drain, and what should the fleet do first for the next wave?

Answer in its own terms: the chain now closes as a point for the first
time on this seat — SEEN+READY 00:13:14Z (B) -> squash `5015080a6f`
00:26:48Z (M) -> LANDED `done_at` 00:30:47Z (B) — so READY->LANDED =
**1053 s**, exactly the twenty-row median, with flip lag 239 s at position
10 of 20, first-try in evidence (exactly one commit names the row; no FIX
relayed for git5). The one rule that decides what to do first is **H01**:
a READY or blocked row frees its seat — yet this wave's refill still filed
from the probe tail (probes +134 s/+295 s after the last flip; this fill20
row filed 00:39:24Z by row-id decode, +170 s after probe 2, while git5's
seat sat zeroed 517 s after its flip). File the next row from the LANDED
event the supervisor already posts, never from the census probe. One link
deeper than the wave230 file's chain, and the refill lesson is now on its
fifth consecutive counter-example.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill20 brief for row t_261213003924fcfb60,
  filed 2026-12-13T00:39:24Z (tier D, row-id decode `261213003924`). It
  relays the twenty `done_at` seconds 00:29:57Z-00:31:39Z, frames the wave
  as zeroing twenty seats, quotes two leader probes 00:33:53Z + 00:36:34Z
  with OPEN=0 each, identical, and lists git15/git42 as todo-READY pending
  lander. Scoped landed >=1046 (cycle241) is quoted, never recounted.
- Repo freeze (tier M): this worktree HEAD `515968e` (committer
  2026-12-13T01:10:19Z). Every wave241 commit cited below is an ancestor
  of HEAD — including the git15/git42 tail squashes (00:40:15Z/00:40:20Z),
  which landed **after** the brief freeze and are therefore reported as a
  post-freeze tail (F6), never back-dated into the brief's pending list.
- Wall-clock freeze (tier M): 2026-12-13T01:19:14Z (`date -u`, read this
  session).
- Wave241 clocks: cluster = 20 lander squashes 00:25:43Z-00:27:48Z (M);
  relayed flips 00:29:57Z-00:31:39Z (B); probes 00:33:53Z + 00:36:34Z (B);
  post-wave tail git15/git42 00:40:15Z-00:40:20Z (M).
- Payload freeze (tier P): `studies/git5-wave230-landing-1212.md` records
  its own freeze clocks and quoted its READY note with a deferred sha
  (`<sha from git rev-parse HEAD>` placeholder, its lines 393-410).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board
read claimed: the board is gitignored and `.superleader/` is absent in this
clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method
validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py`).
**P** = quoted by a landed payload or sister study. **NIC** = not in clone,
named and never filled. A B-tier point is never promoted by an M-tier
neighbour; the tiers are stated per cell.

## Stand-down check (done-when 0)

Measured this session before the first body line: `ls
studies/git5-wave241-landing-1212.md` exits 1 (absent), a whole-tree grep
for `wave241` returns 0 lines, and `git log --all --oneline --
studies/git5-wave241-landing-1212.md` is empty, so no row landed this slug
first in any branch of this clone. Highest prior wave in tree is wave238
(`studies/git38-wave238-landing-1212.md`). No stand-down. The brief CHECK
was RED first (grep exit 2, file absent) — recorded in CHECK output below.

## Evidence table — audited row t_2612122205032c202f, git5 (fill13)

| # | Chain step | Value / instant (2026-12-13 UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:05:03Z (row-id digits `261212220503`) | D | the row existed from that instant | when git5 claimed it |
| E2 | Claim note | absent in clone | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE legs | none relayed for this row in the fill20 brief (its mirror-404 other-open rows are fill5e/fill1i/fill7d briefs on other seats) | B (negative) | this row walked the plain claim -> push path in every relay available here | a hub mirror event never relayed in any brief — bounded negative |
| E4 | SEEN line (pytest) | joint SEEN+READY instant 00:13:14Z relayed (E5); the wave230 payload's own CHECK section quotes its suite line (`5093 passed, 4 skipped, 312 xfailed`, P) | B + P | a SEEN preceded the READY and the suite was green at push in evidence | the SEEN second separately from the READY second — the relay is joint |
| E5 | READY at/by/sha | at 00:13:14Z, sha `8d2ed5f156c8` (12 hex shown; brief relay); branch `burst/t_2612122205032c202f` (P, payload READY section); object for the sha fatal in this clone (M) | B + P + M | a READY note existed with a stated instant and sha; the sha is builder-tip provenance only — the lander squash (E7) is the provable anchor | the sha's content or second; any point split of SEEN vs READY |
| E6 | READY->LANDED | **1053 s** (00:13:14Z -> `done_at` 00:30:47Z); ready->squash 814 s (M+B) | B (+M leg) | git5's leg is now a point, and it is the twenty-row median (F1) | a git-proven instant: both ends are brief-relayed (B) |
| E7 | Landed squash | `5015080a6fad8361b6752baa25ae02604de77f9e`, parent `be2afdef` (git40's squash), author == committer = landing bot, 00:26:48Z, 1 file +410 (`studies/git5-wave230-landing-1212.md`) | M | the row's payload, identity and single file; position 10 of 20 in the cluster, on a linear chain | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `ab969317571fd5ece5369432b07006c9ba3cec0a` at `5015080` == blob at HEAD `515968e`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (no builder object survives) |
| E9 | LANDED note | sha `5015080a6f`, at 00:30:47Z, tenth relayed flip of the wave | M (sha) + B (at) | the row left the seat at this instant | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (measured for all 20 cluster rows); this brief relays no FIX for git5 (the wave's only FIX chain is git23's, F3) | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed for this row | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | tenth of 20 squashes, tenth of 20 relayed flips; relayed flip order == squash order 20/20 (measured) | M + B | the drain is FIFO by commit order | seat effort: positions are queue slots |
| E12 | Flip lag | 239 s (squash 00:26:48Z -> `done_at` 00:30:47Z) | M + B | the flip leg's cost; inside the wave band 231-254 s, near its top | readiness: it is the minor leg of the 1053 s point |
| E13 | Row service | filed 22:05:03Z -> SEEN+READY 7691 s (2h08m11s); ready->done 1053 s; filed->squash 8505 s; filed->done 8744 s (2h25m44s); pre-ready share **87.96%** of age | D + B + M | the pre-ready leg dominates this row too, though less than wave230's audited row (98.75%, P) — the share varies by row, the dominance does not | the internal split of the 7691 s (claim/dispatch/work/queue are NIC here) |
| E14 | Refill legs | last flip 00:31:39Z; probes 00:33:53Z (+134 s) and 00:36:34Z (+295 s) both OPEN=0; this fill20 row filed 00:39:24Z (D) = +170 s after probe 2, +331 s after probe 1; git5's own seat idle **517 s** after its flip 00:30:47Z. Wave230 legs beside it (P): 52/58 s, 236 s, 346 s, and this seat's own prior 15 s | D + B + P | refill keys on the probe tail for the fifth measured fill; its speed is unstable (15 s to 517 s on this seat across waves) | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E15 | Payload chain | one link deeper: pool-health <- wave175 <- wave186 <- wave208c <- wave230 <- this file, each link one replacement fill | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D,
2026-12-12T22:05:03Z) -> SEEN+READY (B, 00:13:14Z) = **7691 s**;
READY -> squash (B+M) = **814 s**; squash -> LANDED note (M+B) = **239 s**;
READY -> LANDED (B) = **1053 s**; filing -> LANDED note = **8744 s**, flip
share **2.73%**; LANDED 00:30:47Z -> this fill20 row filed 00:39:24Z =
**517 s**; probes after the last flip = **134 s / 295 s**.

## The wave241 cluster — 20 squashes, 20 relayed flips

Tier M squash stamps from this clone; tier B `done_at` and SEEN+READY
instants from this fill20 brief; lags and READY->LANDED are stdlib
`datetime` arithmetic, recomputed this session. The cluster is one linear
squash chain (git5's parent is the prior cluster commit `be2afdef`): each
commit's parent is the previous cluster commit. git23's READY leg uses its
re-READY instant; its first-READY leg is shown in F3, never blended.

| # | Seat | Fill | Row id | Squash (M, Z) | Squash sha | done_at (B, Z) | Lag (s) | SEEN+READY (B, Z) | Ready->Landed (s) |
|---:|---|---|---|---|---|---:|---:|---|---:|
| 1 | git49 | fill5d | t_261212223321bf019b | 00:25:43 | `9f0d767c08` | 00:29:57 | 254 | 00:10:04 (todo) | 1193 |
| 2 | git17 | fill13 | t_26121222051422c671 | 00:25:50 | `e09398617f` | 00:30:01 | 251 | 00:11:35 (todo) | 1106 |
| 3 | git33 | fill13 | t_261212220517ffe501 | 00:26:09 | `a1a619931d` | 00:30:06 | 237 | 00:11:51 | 1095 |
| 4 | git9 | fill10 | t_261212214631c50e5b | 00:26:16 | `65f62a84f5` | 00:30:11 | 235 | 00:12:09 | 1082 |
| 5 | git10 | fill10 | t_26121221463367969d | 00:26:25 | `46266df30a` | 00:30:19 | 234 | 00:12:16 | 1083 |
| 6 | git39 | fill13 | t_26121222051953166e | 00:26:31 | `5cd7b1c39e` | 00:30:23 | 232 | 00:12:39 | 1064 |
| 7 | git36 | fill11 | t_261212221940799e09 | 00:26:34 | `bffab2565c` | 00:30:28 | 234 | 00:12:54 | 1054 |
| 8 | git8 | fill3d | t_2612122132210cab4a | 00:26:39 | `fe54a02861` | 00:30:35 | 236 | 00:12:59 | 1056 |
| 9 | git40 | fill11 | t_261212221943b0053b | 00:26:42 | `be2afdefd0` | 00:30:41 | 239 | 00:13:03 | 1058 |
| 10 | **git5 (audited)** | fill13 | t_2612122205032c202f | 00:26:48 | `5015080a6f` | 00:30:47 | 239 | 00:13:14 | 1053 |
| 11 | git35 | fill10 | t_261212214640dd83fa | 00:26:56 | `751a3a6fac` | 00:30:49 | 233 | 00:13:16 | 1053 |
| 12 | git7 | fill13 | t_26121222050643146b | 00:27:02 | `c6555f0514` | 00:30:54 | 232 | 00:13:21 | 1053 |
| 13 | git32 | fill11 | t_2612122219391ab039 | 00:27:09 | `deb3ac4092` | 00:31:05 | 236 | 00:13:41 | 1044 |
| 14 | git6 | fill13 | t_261212220504b0c6eb | 00:27:16 | `e300976f5c` | 00:31:10 | 234 | 00:14:14 | 1016 |
| 15 | git34 | fill2d | t_2612122305091004b4 | 00:27:23 | `200a47f31a` | 00:31:16 | 233 | 00:14:46 | 990 |
| 16 | git31 | fill11 | t_2612122219371eecfb | 00:27:27 | `8a046ff515` | 00:31:23 | 236 | 00:15:07 | 976 |
| 17 | git38 | fill4d | t_261212235747a0f13b | 00:27:32 | `b91100efb8` | 00:31:28 | 236 | ~00:15:31 | 957 |
| 18 | git37 | fill11 | t_2612122219425b626d | 00:27:37 | `49e1b2f2ea` | 00:31:34 | 237 | 00:16:29 | 905 |
| 19 | git23 | SL-F | t_26121222460092533a | 00:27:42 | `a7946bcb41` | 00:31:36 | 234 | 00:16:36 re-READY | 900 |
| 20 | git41 | fill13 | t_261212220521361a54 | 00:27:48 | `a4e7b78a09` | 00:31:39 | 231 | 00:24:34 | 425 |

Cluster numbers (recomputed this run): 20 squashes over 125 s (6.58 s/step,
vs wave230's 62 s over 13 steps = 4.43 s/step); pause squash-end -> first
flip **129 s** (00:27:48Z -> 00:29:57Z; wave230 measured 133 s — flat);
20 relayed flips over 102 s (5.37 s per flip); lags **254, 251, 237, 235,
234, 232, 234, 236, 239, 239, 233, 232, 236, 234, 233, 236, 236, 237, 234,
231 s** — min 231, max 254, spread 23 s, mean 236.65 s, median 235.5 s
(wave230: min 185, max 195, mean 187.69 s, median 187 s — the flip lag grew
~49 s wave-on-wave while the pause did not move); relayed flip order ==
squash order 20/20 (measured, no unrelayed squash this wave). Cohort mix:
fill13 x6, fill11 x4, fill10 x3, fill5d/fill4d/fill3d/fill2d x1 each,
SL-F x1 — nineteen `studies/*.md` payloads plus one code row (git23,
`skills/superleader/references/memory-playbook.md`, 2+/2-, M).

READY->LANDED series (recomputed, git23 on re-READY): n=20, min 425 (git41,
the tail — F4), max 1193 (git49), mean 1008.1 s, median **1053 s**; without
the git41 tail, n=19 mean 1038.8 s and the median is unchanged. git5's own
1053 s is the median value itself (three rows share it: git5/git35/git7).
The readiness leg (median 1053 s) is 4.5x the flip lag (median 235.5 s) —
the readiness-to-squash wait, not the flip, is the measured cost of a
landing, exactly as wave230 measured with only five relayed points.

## Findings

**F1 — The chain closes as a point for all twenty rows; the sha does not
close at all.** Where wave230 left git5 a [186, 14874] s band (READY
instant NIC, no-sha note), this brief relays a joint SEEN+READY instant for
every row, so READY->LANDED is a measured point series (median 1053 s) and
git5 sits on the median. But the relayed READY sha `8d2ed5f156c8` resolves
to no object in this clone (M: `cat-file` fatal, as are both branch refs),
the SEEN and READY seconds cannot be split, and `notes_of` still drops `at`
(M). The hub can carry the instant in prose when the brief-writer writes it
down; nothing in code guarantees it. The provable anchor remains the lander
squash `5015080a6f` (E7/E8).

**F2 — The flip lag grew ~26% wave-on-wave; the pause did not.** Lags
231-254 s (mean 236.65 s) vs wave230's 185-195 s (mean 187.69 s): +49 s on
the mean. The squash-end -> first-flip pause is 129 s vs 133 s — flat. The
per-step squash cadence slowed (6.58 vs 4.43 s/step) and the flip cadence
similarly (5.37 vs 4.50 s/flip on the relayed series). Whatever grew sits in
the per-commit legs of the drain, not in a queue pause before it. An alarm
trained on wave230's lag level both false-alarms here and would have missed
the cadence change; alarm on the step cadence and the direction sign.

**F3 — First-try is 19/20 in evidence; git23 is the sole FIX-round row, and
its chain is complete.** Exactly one commit names each of the 20 rows (M),
and the brief relays a FIX for no seat but git23: RED-push
2026-12-12T22:56:15Z -> pulse flip todo 00:02:36Z (3981 s) -> SEEN+READY
00:04:06Z (+90 s) -> FIX round-1 00:11:28Z, `opencode.json` outside FILES
(+442 s) -> re-READY 00:16:36Z sha `11d5ce2b7de5` (+308 s) -> LANDED squash
`a7946bcb41` 00:27:42Z (M, 1 file 2+/2-) -> `done_at` 00:31:36Z. On its
first READY the leg is 1650 s; on its re-READY, 900 s — blending the two
would poison both the first-try rate and the READY->LANDED series. The K05
hold worked as designed: the FIX after the first READY blocked landing
until the re-READY answered it. A FIX that produced no new commit remains
invisible for the other 19 — that is the ceiling of the evidence.

**F4 — git41 is the tail, and the lander waited for it.** git41's READY
(00:24:34Z) is 485 s after the next-latest READY (git37, 00:16:29Z) and its
ready->squash leg is 194 s against 666-939 s for every other row (M+B). It
is also the last squash (position 20) and the last flip (00:31:39Z). The
425 s READY->LANDED minimum is therefore a tail artifact — the drain
cleared in ~3 minutes once the last READY landed — not a fast seat. The
series median (1053 s) is robust to it; the mean is not (1008.1 vs 1038.8 s
without it).

**F5 — Refill still keys on the probe tail: fifth consecutive fill.** Both
probes (00:33:53Z, 00:36:34Z) postdated every flip (last 00:31:39Z) and
read OPEN=0 identical; this fill20 row filed 00:39:24Z (D), +170 s after
probe 2, with git5's seat idle 517 s after its own flip. Wave230 measured
the same shape (346 s after the last flip, 153 s after probe 2, seat idle
365 s) beside legs of 52/58 s, 236 s, and one 15 s fast case on this seat.
The leader sees the flip event (it posts the LANDED note); the refill does
not use it. Recoverable per wave: ~170-517 s x 20 seats of seat-time, zero
new tool. Wave230's ranked winner remains unadopted on its fifth
counter-example (S02 does not forbid one more routed ask; a code row on the
flip path, not another study-row ask).

**F6 — The drain outgrew the brief's freeze: git15/git42 landed after the
probes.** The brief lists git15 (00:28:06Z todo-READY) and git42 (00:30:20Z)
as pending lander; in this clone their squashes landed 00:40:15Z
(`196ca4986e`, 1 file +503) and 00:40:20Z (`7018b615f8`, 1 file +101) — after
both OPEN=0 probes and after this fill20 row itself filed. Every count
quoted at a probe is a lower bound by construction; scoped landed >=1046
(cycle241, B) is quoted as a lower bound, never recounted here.

**F7 — Pre-ready service still dominates; its share is row-variable.**
git5's audited row spent 87.96% of its 8744 s age before READY (7691 s),
12.04% in ready->done, 2.73% in the flip itself. Wave230's audited row
measured 98.75% pre-squash share. The dominance is structural across both
waves; the exact share is a per-row draw, so optimising the flip (239 s)
buys at most ~2.7% of a row's age on either wave.

**F8 — The wave carried one code row; evidence and gain stay two classes.**
Nineteen of twenty payloads are `studies/*.md` (M); the exception is git23's
SL-F playbook fix (F3). Under C14 that code row is a ship candidate whose
gain is only countable on unseen weeks; "scoped landed >=1046" is a
land-rate meter, not gain. The seat chain (E15) is evidence relayed one
wave deep, not a shipped improvement.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-13. Every wave230 sister winner is
re-checked for adoption at this freeze (M): lesson 1 (refill on the flip
event) — **unadopted**, fifth counter-example, probe-tail again (F5);
lesson 2 (READY at/sha in the LANDED note) — **partially adopted in prose**:
the brief now relays all twenty instants (F1), but `supervisor.py` is
unchanged since 2026-12-12T18:03:39Z and the relayed sha resolves to no
object (M), so nothing in code guarantees the instant; lesson 3
(mechanical CHECK floor in the gate) — **unadopted**, `land_gate.py` still
has zero CHECK parsing (last touch 2026-12-09, M); lesson 4 (per-pass lag
bands) — **partially adopted** by this and the sister studies' own
reporting, never in code.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F5: five fills now measured (52/58, 236, 346, 15 s, and this wave's 170 s after probe 2 / 517 s seat-idle) while both probes read OPEN=0 after every flip; the 15 s case proves the reaction speed is probe timing, not design. ~170-517 s x 20 seats per wave recovered, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time, red-first test — as ONE routed code row.** F1: the brief now proves the hub can carry all twenty instants in prose (median 1053 s) while git5's sha `8d2ed5f156c8` is an unresolvable pointer and `notes_of` drops `at`; the carrier is one line at the flip. | 5 | 5 | 4 | **4.70** |
| 3 | **Alarm on per-step drain cadence and lag direction, never on the lag level.** F2: lags rose 187.7 s -> 236.7 s mean wave-on-wave (+26%) while the pre-flip pause stayed flat (133 s -> 129 s) and squash cadence slowed 4.43 -> 6.58 s/step; a level alarm trained on wave230 false-alarms here. | 4 | 5 | 4 | **4.30** |
| 4 | **Keep FIX-round rows separate in every rate: first-try, READY->LANDED, lag.** F3: git23's first-READY leg is 1650 s vs its re-READY leg 900 s, and it is the wave's only code payload; blending it hides both the K05 hold working and the 19/20 first-try split. | 4 | 4 | 5 | **4.10** |
| 5 | **Count the zeroed seats from the M-tier squash cluster plus its post-freeze tail; treat every probe-time count as a lower bound (C14 classes kept apart).** F6/F8: git15/git42 landed 00:40Z after both probes declared OPEN=0, and scoped landed >=1046 is a meter, not gain. | 4 | 4 | 4 | **4.00** |

Winner, the first executable step: in `burst/supervisor.py`'s flip handling —
the same code path that posts the LANDED note — file the seat's next row on
that event, and until it ships, the leader's refill follows the flip
directly: this wave's twenty seats sat zero for 170-517 s each behind a
probe pair that postdated every flip. It is the only lesson that returns
measured seconds on the very next wave; lessons 2-3 make the readiness leg
and the cadence alarm mechanical; lessons 4-5 keep the reporting honest
about FIX rounds, tails, and the evidence/gain classes.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20 brief (t_261213003924fcfb60, cycle241): twenty `done_at` seconds 00:29:57Z-00:31:39Z, twenty SEEN+READY instants (git5 00:13:14Z sha `8d2ed5f156c8`, git41 00:24:34Z last, git17/git49 todo legs with shas), git23 full FIX chain, two probes 00:33:53Z + 00:36:34Z OPEN=0 each identical, todo-READY pending git15/git42, scoped landed >=1046 | 2026-12-12 | B (0d) | E3-E6, E9-E14, cluster table, F1/F3-F6 |
| S2 | Git replay in this clone (this session): squash `5015080a6f` (parent `be2afdef`, author == committer, 00:26:48Z, 1 file +410, blob `ab969317` at commit == at HEAD `515968e`, ancestor exit 0, row-id grep 1 hit); 20-commit cluster 00:25:43Z-00:27:48Z with flip order == squash order; one naming commit per row for all 20 ids; READY-sha object and both branch refs fatal; tail squashes git15 `196ca4986e` 00:40:15Z / git42 `7018b615f8` 00:40:20Z; git23 squash `a7946bcb41` 1 file 2+/2- | 2026-12-12 | M (0d) | E5-E12, cluster table, F1-F4/F6/F8 |
| S3 | Landed payload `studies/git5-wave230-landing-1212.md` (quoted): its [186, 14874] s band for this same row's predecessor leg, its READY section with deferred sha placeholder, its lag ladder (185-195 s, pause 133 s, cadence 4.43 s/step), its refill legs (52/58 s, 236 s, 346 s, 15 s), its ranked lessons 1-4 with adoption checks, its CHECK output (grep 32, freshness `dated=7`) | 2026-12-12 | P (0d) | E12-E15, F2/F5/F7; adoption column |
| S4 | Sister audits (P): `studies/git38-wave238-landing-1212.md` (point-valued READY form, stand-down probe shape) and `studies/git1-wave237-landing-1212.md` (full claim/BURST-404 -> BRIEF-MIRROR -> SEEN pytest -> READY sha -> LANDED chain shape); `studies/ready-to-landed-latency-1210.md` bounds-not-median discipline | 2026-12-12 | P (0d) | evidence-table form, F1, E3/E4 shape |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12T18:03:39Z); READY grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`, last touch 2026-12-08); `land_gate.py` has zero CHECK parsing (last touch 2026-12-09); `tools/test_study_door.py` absent | 2026-12-12 | M (0d) | E2/E5; lessons 2-3 adoption |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` | 2026-12-10 | method (2y) | E1/E13/E14 filing instants |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; in tree) | 2026-12-12 | tool (0d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference (>= 5 required). Proven math
(not counted as sources): interval, span, pause, cadence, lag, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, SEEN+READY and probe seconds are brief-relayed (B) from a
  single seat's copy of this fill20 brief; a relay slip moves git5's 239 s
  lag, its 1053 s point, and the ladder by the same delta, never a squash
  stamp. No second relay of wave241 seconds exists in this clone to
  cross-check against (the wave230 precedent measured a 9 s relay slip
  across two briefs).
- READY->LANDED for all twenty rows rests on joint SEEN+READY instants:
  the SEEN second and the READY second cannot be separated from the relay,
  and git5's relayed sha `8d2ed5f156c8` resolves to no object here (M), so
  the point is tier B end-to-end. If the hub publishes the READY at/by for
  t_2612122205032c202f, E6 drops from a B point to a proven point — and the
  sha leg can be checked for the first time.
- First-try is a bounded negative for the 19 non-FIX rows; a FIX with no
  new commit is invisible to git. If a hub FIX note existed for git5, E10
  flips without touching any M-tier leg. git23's chain is brief-relayed
  (B) except its squash (M).
- Filing instants rest on the row-id decode (S6); a board `created_at`
  differing by minutes would move the 8744 s age, the 87.96% share and the
  517 s refill leg, not any squash stamp.
- The git15/git42 tail landed after the brief freeze and is included as
  tier M at this repo freeze; excluding it would not change any wave241
  table cell, but quoting the brief's pending list as current would already
  be false at HEAD.
- Freeze 2026-12-13T01:19Z at HEAD `515968e`: a post-freeze commit touching
  `studies/git5-wave230-landing-1212.md` would break the blob-identity leg
  and must be re-measured before reusing PASS-EQUIV.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from FILES
  below (the wave230 seat precedent, S3).

## FILES

- studies/git5-wave241-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this session):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave241-landing-1212.md`
  -> `grep: studies/git5-wave241-landing-1212.md: No such file or
  directory`, exit 2 (the file is the thing being built).
- Brief CHECK on the committed state (checker sub-agent run, verbatim):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git5-wave241-landing-1212.md` -> `28`, exit 0 (>= 5, Done-when 1)
  on the add-commit; re-run on this final file after the edits below ->
  `31`, exit 0 (the edits added the Study-date line and the quoted
  freshness lines, each a dated line; the number quoted here is the
  measured count on the final committed file).
- Freshness on the same committed state (checker sub-agent, verbatim; the
  header then lacked a standalone Study-date line, so the reference fell
  back to the run date): `python3 tools/study_freshness_check.py
  studies/git5-wave241-landing-1212.md` -> exit 0, no STALE line, output
  `dated=12 oldest=2026-12-08 reference=2026-12-13`. Builder re-run after
  adding that line, verbatim: same command -> `dated=12
  oldest=2026-12-08 reference=2026-12-12`, exit 0, no STALE line.
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  138.72s (0:02:18)`, exit 0. This row adds one markdown file and changes
  no code, no test and no module, so the suite is the baseline suite.
- `git status --porcelain=v1` on the committed state -> ` M opencode.json`
  and nothing else (the pre-existing harness edit, excluded per FILES);
  `git show --stat HEAD` on the add-commit -> `1 file changed, 419
  insertions(+)`.

## READY note (for row t_261213003924fcfb60; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_261213003924fcfb60`. Add-commit sha (measured from
`git rev-parse HEAD` right after the study commit; immutable, this is the
commit that added the file): `ef6895dc92acd8ed4c22fd4950b7163fc641d0c2`
(1 file, 419 insertions). This final commit records the measured CHECK
outputs and states this sha here, so it is the row's tip, not the
add-commit.

Note text to post on the hub after push:
`READY burst/t_261213003924fcfb60 <sha from git rev-parse HEAD>` — the
study file `studies/git5-wave241-landing-1212.md` added on this branch by
the add-commit (one file changed; the harness `opencode.json` edit
excluded, see FILES). Brief CHECK, freshness tool and full-suite outputs
are pasted in the CHECK output section. Stand-down check (done-when 0):
the slug was absent on this base (whole-tree scan for the exact file
returns 0 lines, measured this session before the first body line), so no
sibling row's landing stands this row down.
