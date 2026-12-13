# git7 wave241 landing 1212: fill13 row t_26121222050643146b — SEEN+READY 2026-12-13T00:13:21Z -> squash c6555f0 00:27:02Z -> LANDED 00:30:54Z; READY->LANDED 1053 s (point, not a band), flip lag 232 s, first-try in evidence, seat idle 513 s to its refill filing, and the wave241 lag ladder fell 254 -> 231 s on cadence alone

Slug: `git7-wave241-landing-1212` · Date: 2026-12-13 · Seat: git7 · This row:
t_26121300392731385c (SL-GOAL fill20 cycle241) · Audited row:
t_26121222050643146b (SL-GOAL fill13 cycle230) · Vehicle landed by the audited row:
`studies/git7-wave230-landing-1212.md` (squash `c6555f0`, 1 file +322).

FILES: studies/git7-wave241-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_26121222050643146b (fill13, brief `done_at` 2026-12-13T00:30:54Z, SEEN+READY relayed 00:13:21Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + a ranked fleet lesson (first = do first). One file only; stand down first if the slug landed from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload `studies/git7-wave230-landing-1212.md` (2026-12-12) fixed the tier discipline (M/B/D/P/NIC), the squash-equivalence proof, the drain-table form, the lag-ladder identity and the refill-leg clock, and left git7 itself as a [188, 373] s band because only a 3-minute todo->READY window was relayed. New here, measurable nowhere earlier: (a) git7 now carries a joint SEEN+READY point (00:13:21Z), so READY->LANDED is a measured 1053 s point, not a band; (b) the wave241 sweep landed git23 only after a FIX -> re-READY round (K05 held, then released), the wave's one non-first-try row, beside git41 whose READY arrived just 194 s before its squash yet still made the same sweep; (c) git7's refill leg grew to 513 s (vs 353 s in wave230) while both probes already read OPEN=0 — the probe-keyed refill the wave230 winner named is still unadopted.
- **DATA:** (a) brief clocks (B): audited row SEEN+READY 00:13:21Z, done 00:30:54Z; twenty relayed done seconds 2026-12-13T00:29:57Z-00:31:39Z and twenty relayed readiness instants 00:10:04Z-00:24:34Z; leader probes 00:33:53Z + 00:36:34Z OPEN=0 each, identical; scoped landed >=1046 (cycle241); todo-READY pending at brief time: git15 (00:28:06Z), git42 (00:30:20Z); git23 chain RED-push 2026-12-12T22:56:15Z -> pulse flip todo 00:02:36Z -> SEEN+READY 00:04:06Z -> FIX 00:11:28Z -> re-READY 00:16:36Z sha `11d5ce2b7de5` -> LANDED `a7946bcb412f`. (b) measured in this clone (M): squash `c6555f0` (parent `751a3a6` = git35, author == committer = landing bot, 00:27:02Z, 1 file +322, blob `a3e38470` at squash == at HEAD `515968e`, ancestor exit 0, exactly 1 commit in `--all` names the row); the 20-commit linear cluster `9f0d767^..a4e7b78` 00:25:43Z-00:27:48Z, parent of each is the previous cluster commit; quoted builder shas (`8d2ed5f156c8` for git5, `2e7318a3b194...` quoted inside the audited payload) are not objects in this clone; both refs for the audited branch fatal. (c) code read at HEAD (M): `notes_of` drops note `at` (`burst/supervisor.py:102-105`), READY grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`), `land_gate.py` has zero CHECK parsing (no `CHECK` match, last touch 2026-12-09), `supervisor.py` last touch 2026-12-12T18:03:39Z, `tools/` holds `study_freshness_check.py` only (no `test_study_door.py`). (d) id-decoded (D): audited row filed 2026-12-12T22:05:06Z; this fill20 row filed 2026-12-13T00:39:27Z. (e) quoted (P): the wave230 payload's own tiers, placeholder-era READY text and refill legs (353 s for git7).
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per cell; (3) the 20-row drain table over squash/`done_at`/readiness instant with lags and READY->LANDED recomputed in stdlib `datetime`; (4) lag-ladder direction priced as pause + spans and against both cadences; (5) first-try as a bounded negative per row (commit count measured for all 20; git23's FIX chain read from the brief, never blended into the first-try series); (6) refill leg for this seat on the probe clock; (7) findings; (8) >=5 dated sources; (9) ranked lessons with each wave230 winner re-checked for adoption; (10) brief CHECK, freshness tool and full suite via the checker sub-agent, output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the pre-existing harness `opencode.json` edit, present at freeze, is excluded per seat precedent); evidence table with row id + timestamps and stated freezes; >=5 dated sources inside their classes; ranked conclusion with a named first step; brief CHECK >=5 with its own output pasted; suite green.

## Question

The 2026-12-13T00:29:57Z-00:31:39Z burst landing wave swept twenty lander squashes (00:25:43Z-00:27:48Z in git) and zeroed twenty seats, git7's among them, by landing fill13 row t_26121222050643146b — the same row whose own study of the wave230 landing is the payload of this landing. What does its note chain prove — claim/SEEN, READY at/by/sha, LANDED sha/at — what is the READY->LANDED latency, was it first-try, where does it sit in the wave241 drain, and what should the fleet do first for the next wave?

Answer in its own terms: the landing half is fully git-provable (squash `c6555f0` 00:27:02Z, position 12 of 20, 1 file +322, blob byte-identical at HEAD, exactly one commit names the row — first-try in evidence), and unlike wave230 the readiness half is now a **point**: the brief relays a joint SEEN+READY instant for this row (00:13:21Z), so READY->LANDED = **1053 s** (821 s to the squash + 232 s flip lag), the median of the twenty relayed READY->LANDED values. The one rule that decides what to do first is **H01**: a READY or blocked row frees its seat, and this seat sat idle 513 s after its flip before this fill20 row was filed (00:39:27Z) — 173 s after the second of two probes (00:33:53Z, 00:36:34Z) that already read OPEN=0 — so file the next row from the LANDED event the supervisor already posts, never from the census probe. That winner is now unadopted for a fourth consecutive refill generation, and on this seat it got slower (513 s vs 353 s in wave230).

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill20 brief for row t_26121300392731385c. It relays the twenty `done_at` seconds 2026-12-13T00:29:57Z-00:31:39Z, frames the wave as 00:29:57Z-00:31:39Z zeroing twenty seats (READY19 + git41 swept 00:29:57Z-00:31:39Z), quotes two leader probes 00:33:53Z + 00:36:34Z with OPEN=0 each, identical, scoped landed >=1046 (cycle241), and quotes this seat's SEEN+READY 00:13:21Z / done 00:30:54Z. This row was filed 2026-12-13T00:39:27Z (tier D, row-id decode `261213003927`).
- Repo freeze (tier M): this worktree HEAD `515968e` (committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z). Every wave241 commit cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T01:18:17Z (`date -u`, read this session at the squash replay).
- Wave241 clocks: cluster = 20 lander squashes 00:25:43Z-00:27:48Z (M); relayed flips 00:29:57Z-00:31:39Z (B); probes 00:33:53Z + 00:36:34Z (B); post-wave commits in HEAD: git15 `196ca49` 00:40:15Z, git42 `7018b61` 00:40:20Z (the two todo-READY rows pending at brief time), git47 `982aaee` 00:55:45Z, git44 `515968e` 01:10:19Z (M).
- Payload freeze (tier P): the audited payload `studies/git7-wave230-landing-1212.md` records its repo freeze HEAD `2136e28` (2026-12-12T23:41:11Z) and wall clock 2026-12-13T00:01:28Z; it quotes git7's wave230 band [188, 373] s and refill leg 353 s. Its squash in this clone is `c6555f0` (00:27:02Z), blob `a3e3847092d6ecb533c4c159767f03049439556c`.

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board read claimed: the board is gitignored, `.gitignore:7-8`, and `.superleader/` is absent in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed payload or sister study. **NIC** = not in clone, named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line (wall clock 2026-12-13T01:18Z): `studies/git7-wave241-landing-1212.md` did not exist in this worktree (`ls` exits 1), `ls studies/ | grep -c wave241` returns 0, and `git log --all -- studies/git7-wave241-landing-1212.md` returns 0 lines, so no row landed this slug first in any branch of this clone. No stand-down. The brief CHECK was RED first (grep exit 2, file absent, measured this session) — recorded in CHECK output below.

## Evidence table — audited row t_26121222050643146b, git7 (fill13 cycle230)

| # | Chain step | Value / instant (2026-12-13 unless filed date shown) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:05:06Z (row-id digits `261212220506`) | D | the row existed from that instant | when git7 claimed it |
| E2 | Claim note | absent in clone | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-105`, M) |
| E3 | BURST-404 / mirror / pulse leg | not relayed for this row in the fill20 brief (the brief's BURST other-open note names fill5e/fill1i/fill7d claimed rows, not this one) | NIC | a plain claim -> push path is consistent with everything relayed | any BURST, BRIEF-MIRROR or AGENT-PULSE instant for this row — none relayed; never invented here |
| E4 | SEEN line (pytest) | joint SEEN+READY instant relayed 00:13:21Z (same relay form as the nineteen siblings, E13) | B | a SEEN preceded the READY at (or by) this instant | separate SEEN and READY seconds — the relay is joint, so neither leg splits |
| E5 | READY at/by | 00:13:21Z (joint relay, E4); `by` is the seat git7 per the brief allocation | B | the readiness clock starts here for the READY->LANDED point | hub seconds beyond the relay; a relay slip moves every derived leg by the same delta |
| E6 | READY note + sha | no READY sha relayed for git7 in this brief (siblings git5/git17/git38/git49 carry 12-hex values, e.g. git5 `8d2ed5f156c8`); both `refs/heads/` and `refs/remotes/origin/` refs for `burst/t_26121222050643146b` fatal (M); the payload's own quoted add-commit `2e7318a3b194...` is not an object in this clone (M, `cat-file` exit 128) | B (siblings) + M (absence) | a READY note existed (E4/E5) and the landed squash is the only sha that survives in git | the builder branch tip; branch==squash is unverifiable from the clone — a dead pointer, as in wave230, now on the relayed siblings too |
| E7 | Landed squash | `c6555f0514aafd0fc29228e19bfa76d29f97b0a3`, parent `751a3a6` (git35's wave241 squash, position 11), author == committer = landing bot, 00:27:02Z, 1 file +322 (`studies/git7-wave230-landing-1212.md`) | M | the row's payload, identity and single file; cluster position 12 of 20 on a linear chain | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `a3e3847092d6ecb533c4c159767f03049439556c` at `c6555f0` == blob at HEAD `515968e`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte through the four post-wave commits | equality against the builder's original bytes (no builder object survives, E6) |
| E9 | LANDED note | sha `c6555f0`, at 00:30:54Z, 12th relayed flip of the wave | M (sha) + B (at) | the row left the seat at this instant | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (measured for all 20 cluster rows); this brief relays no FIX for git7 (git23 is the wave's only FIX row, F3) | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed for this row | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 12th of 20 squashes, 12th of 20 relayed flips; flip order == squash order 20/20 | M + B | the drain is FIFO by commit order across the whole wave | seat effort: positions are queue slots |
| E12 | Flip lag | 232 s (squash 00:27:02Z -> `done_at` 00:30:54Z) | M + B | the flip leg's cost; sits 3-22 s under the cluster's 231-254 s band | readiness: it is 22.0% of the READY->LANDED point, not the latency |
| E13 | READY->LANDED | **1053 s** point (joint relay 00:13:21Z -> `done_at` 00:30:54Z, both B; split 821 s to the squash M+B + 232 s flip M+B); cluster median 1053 s, range 425-1193 s (F4) | B + M | git7's leg is a point this wave, not wave230's [188, 373] s band, and it is exactly the cluster median | a builder-work duration: the leg is dominated by sweep wait (F4), and B-relay seconds are single-source |
| E14 | Row service | filed->squash 8516 s (2h21m56s); flip 232 s; age 8748 s (2h25m48s); pre-squash share 97.35%, flip share 2.65% | D + M + B | the flip is a small share of the row — the long pole is unchanged from wave230 (97.35% vs 98.87%) | the internal split of the 8516 s (claim/dispatch/work/queue are NIC from filing to the joint relay; filed->relay alone is 7695 s) |
| E15 | Refill leg (this seat) | this fill20 row filed 00:39:27Z (D): 513 s after git7's flip 00:30:54Z, 468 s after the wave241 last flip 00:31:39Z, 173 s after probe 2 (00:36:34Z); both probes already OPEN=0, probe 1 at +179 s and probe 2 at +340 s after git7's flip | D + B | refill still keys on the probe tail, and this seat's leg grew vs wave230 (513 s vs 353 s) | the trigger rule inside the leader (probe vs delayed event) — brief-relayed only |
| E16 | Payload chain | the audited row's payload audits wave230 row t_261212172159371ef1 (fill17); this file is the next link; git7's chain runs mirror-recovery <- wave25 <- wave37 <- wave196 <- wave197 <- wave206 <- wave230 <- this file | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D, 2026-12-12T22:05:06Z) ->
joint relay (B, 00:13:21Z) = **7695 s (2h08m15s)**; relay -> squash (M+B) =
**821 s (13m41s)**; squash -> LANDED note (M+B) = **232 s (3m52s)**;
READY->LANDED (B) = **1053 s (17m33s)**, flip share **22.0%**;
filing -> LANDED note = **8748 s (2h25m48s)**, flip share **2.65%**;
LANDED 00:30:54Z -> this fill20 row filed 00:39:27Z (D) = **513 s (8m33s)**;
probe pair gap 00:33:53Z -> 00:36:34Z = **161 s**.

## The wave241 cluster — 20 squashes, 20 relayed flips

Tier M squash stamps from this clone (`-05:00` converted to Z); tier B `done_at`
and readiness instants from this fill20 brief; lags and READY->LANDED are stdlib
`datetime` arithmetic, recomputed this session. The cluster is one linear squash
chain: each commit's parent is the previous cluster commit, seeded from
`de94799` (git3 wave231, 00:12:37Z). Flip order == squash order 20/20. Unlike
wave230, no seat is unrelayed: every row carries both a `done_at` and a readiness
instant, so no row is excluded from any series.

| # | Seat | Fill | Row id | Squash (M, Z) | Squash sha | done_at (B, Z) | Lag (s) | Readiness relay (B, Z) | READY->LANDED (s) |
|---:|---|---|---|---|---|---:|---:|---|---:|
| 1 | git49 | fill5d | t_261212223321bf019b | 00:25:43 | `9f0d767` | 00:29:57 | 254 | 00:10:04 (in todo) | 1193 |
| 2 | git17 | fill13 | t_26121222051422c671 | 00:25:50 | `e093986` | 00:30:01 | 251 | 00:11:35 (in todo) | 1106 |
| 3 | git33 | fill13 | t_261212220517ffe501 | 00:26:09 | `a1a6199` | 00:30:06 | 237 | 00:11:51 | 1095 |
| 4 | git9 | fill10 | t_261212214631c50e5b | 00:26:16 | `65f62a8` | 00:30:11 | 235 | 00:12:09 | 1082 |
| 5 | git10 | fill10 | t_26121221463367969d | 00:26:25 | `46266df` | 00:30:19 | 234 | 00:12:16 | 1083 |
| 6 | git39 | fill13 | t_26121222051953166e | 00:26:31 | `5cd7b1c` | 00:30:23 | 232 | 00:12:39 | 1064 |
| 7 | git36 | fill11 | t_261212221940799e09 | 00:26:34 | `bffab25` | 00:30:28 | 234 | 00:12:54 | 1054 |
| 8 | git8 | fill3d | t_2612122132210cab4a | 00:26:39 | `fe54a02` | 00:30:35 | 236 | 00:12:59 | 1056 |
| 9 | git40 | fill11 | t_261212221943b0053b | 00:26:42 | `be2afde` | 00:30:41 | 239 | 00:13:03 | 1058 |
| 10 | git5 | fill13 | t_2612122205032c202f | 00:26:48 | `5015080` | 00:30:47 | 239 | 00:13:14 | 1053 |
| 11 | git35 | fill10 | t_261212214640dd83fa | 00:26:56 | `751a3a6` | 00:30:49 | 233 | 00:13:16 | 1053 |
| 12 | **git7 (audited)** | fill13 | t_26121222050643146b | 00:27:02 | `c6555f0` | 00:30:54 | 232 | 00:13:21 | 1053 |
| 13 | git32 | fill11 | t_2612122219391ab039 | 00:27:09 | `deb3ac4` | 00:31:05 | 236 | 00:13:41 | 1044 |
| 14 | git6 | fill13 | t_261212220504b0c6eb | 00:27:16 | `e300976` | 00:31:10 | 234 | 00:14:14 | 1016 |
| 15 | git34 | fill2d | t_2612122305091004b4 | 00:27:23 | `200a47f` | 00:31:16 | 233 | 00:14:46 | 990 |
| 16 | git31 | fill11 | t_2612122219371eecfb | 00:27:27 | `8a046ff` | 00:31:23 | 236 | 00:15:07 | 976 |
| 17 | git38 | fill4d | t_261212235747a0f13b | 00:27:32 | `b91100e` | 00:31:28 | 236 | ~00:15:31 | 957 |
| 18 | git37 | fill11 | t_2612122219425b626d | 00:27:37 | `49e1b2f` | 00:31:34 | 237 | 00:16:29 | 905 |
| 19 | git23 | SL-F | t_26121222460092533a | 00:27:42 | `a7946bc` | 00:31:36 | 234 | 00:16:36 (re-READY, F3) | 900 |
| 20 | git41 | fill13 | t_261212220521361a54 | 00:27:48 | `a4e7b78` | 00:31:39 | 231 | 00:24:34 | 425 |

Cluster numbers (recomputed this run): 20 squashes over 125 s (6.58 s/step);
pause squash-end -> first flip **129 s**; 20 flips over 102 s (5.37 s/flip
step); lags **254, 251, 237, 235, 234, 232, 234, 236, 239, 239, 233, 232, 236,
234, 233, 236, 236, 237, 234, 231 s** — min 231, max 254, spread 23 s, mean
236.65 s, median 235.5 s. Cohort mix: fill13 x7, fill11 x5, fill10 x3, fill3d
x1, fill2d x1, fill4d x1, fill5d x1, SL-F x1 — eight cohorts in one 125 s
cluster. Payloads: 19 `studies/*.md` (1 file each) + git23's code row
(`skills/superleader/references/memory-playbook.md`, 1 file +2/-2, M).

READY->LANDED series (B endpoints, recomputed): n=20, min 425, max 1193,
mean 1008.15 s, median **1053 s** — git7's own value. Excluding git41's late
READY (425 s, F4): n=19, min 900 (git23 re-READY), max 1193, mean 1038.84 s,
median 1053 s. The nineteen non-git41 values descend almost monotonically with
squash position (1193 -> 900 s) because the readiness instants cluster at
00:10-00:16Z while the flips run 00:29:57Z-00:31:36Z: position in the sweep,
not builder duration, orders the series.

## Findings

**F1 — The landing half is git-provable and the readiness half is now a point
for git7; the sha half is still a dead pointer.** Squash `c6555f0` resolves, is
position 12 of 20 on a linear chain, names seat git7 plus its row id, changes
exactly one file (322 lines), and its blob `a3e38470` is byte-identical at HEAD
`515968e` with four post-wave commits on top (E7/E8). Exactly one commit in
`--all` names the row, as for all 20 cluster rows (measured per row id). The
brief now relays a joint SEEN+READY instant for every seat including git7
(00:13:21Z), which closes wave230's [188, 373] s band for this seat with a
1053 s point. But no READY sha is relayed for git7, both branch refs are gone
(M), and the builder sha quoted inside the audited payload (`2e7318a3b194...`)
is not an object in this clone (M) — the same dead-pointer class the wave230
study ranked third, now confirmed on the relayed siblings' shas as well
(git5's `8d2ed5f156c8` likewise unresolvable, M).

**F2 — The lag ladder fell 254 -> 231 s, and the direction is again pure
cadence arithmetic; the level rose because the cluster is bigger.** Lags descend
254 -> 231 s (-23 s) because flips run 5.37 s/step against squashes at
6.58 s/step — the flip side is the faster side, so the backlog shortens. Both
endpoints are identities: lag(first) = 254 = 129 (pause) + 125 (squash span);
lag(last) = 231 = 129 + 102 (pause + flip span). Wave230's lags were 185-195 s
(mean 187.69 s, P) with pause 133 s and squash span 62 s over 14 commits;
wave241's pause is near-identical (129 s) but the span doubled (125 s over
20), which lifts the whole ladder by roughly the span difference. A lag alarm
keyed on absolute seconds false-alarms across cluster sizes; the drift
direction is the sign of (flip cadence - squash cadence), and the level is
pause + span. git7's own lag 232 s is ordinary and carries no signal.

**F3 — First-try is a bounded negative for 19 of 20 rows; git23 is the wave's
one measured FIX round, and K05 held it correctly.** Exactly one commit in
`--all` names each of the 20 cluster row ids (measured this session), the 20
squashes form one linear chain with one payload file each, and this brief
relays a FIX for git23 only: RED-push 2026-12-12T22:56:15Z -> pulse flip todo
00:02:36Z -> SEEN+READY 00:04:06Z -> **FIX round-1 00:11:28Z** (opencode.json
outside FILES) -> **re-READY 00:16:36Z** sha `11d5ce2b7de5` -> LANDED
`a7946bcb412f` 00:31:36Z (B chain; squash sha and 00:27:42Z stamp M). So
git23's 900 s READY->LANDED in the table is measured from its *re*-READY; from
its first SEEN+READY (00:04:06Z) the leg is 1650 s, and RED-push -> LANDED is
5721 s. The K05 hold (a FIX after READY blocks landing until a new READY
answers it) armed and released exactly as written — the chain the brief itself
calls complete. A FIX that produced no new commit on any other row remains
invisible; that is the ceiling of the evidence, stated rather than rounded up.

**F4 — READY->LANDED in a sweep measures queue position, not builder
duration; git41 proves there is no early READY cutoff.** Nineteen seats relay
readiness instants within 00:10:04Z-00:16:36Z and flips within a 102 s window,
producing a near-monotone 1193 -> 900 s descent by squash position (the median,
1053 s, is shared by git5, git35 and git7). git41 breaks the pattern
informatively: READY relayed 00:24:34Z, squash 00:27:48Z — only 194 s later —
yet it still landed in the same sweep (425 s READY->LANDED, the wave minimum).
A seat can therefore become READY *during* the sweep and still be swept; the
landing instant is set by the lander's pass, not by a per-row latency budget.
Quoting the 1053 s median as builder speed would invert cause and effect.

**F5 — The refill still keys on the probe tail, fourth generation running,
and this seat's leg grew.** Wave230 measured git7's refill at 353 s after its
flip (156 s after probe 2); wave241 measures 513 s after git7's flip (173 s
after probe 2, 468 s after the last flip), with both probes (00:33:53Z at
+179 s and 00:36:34Z at +340 s after git7's flip) already reading OPEN=0. The
leader sees each flip event (it posts the LANDED note); the refill does not use
it. `burst/supervisor.py` is unchanged since 2026-12-12T18:03:39Z (M), so the
wave230 winner remains unadopted in code. Recoverable per wave at this wave's
numbers: ~8.5 min x 20 seats of seat-time. The two todo-READY rows pending at
brief time (git15, git42) landed at 00:40:15Z/00:40:20Z (M), after this fill20
row was already filed — the drain keeps moving after the probe snapshot.

**F6 — Every seat zeroed is now relayed (20/20), and the payload mix changed;
neither fact is gain.** Wave230 carried one unrelayed squash (git26) excluded
from every series; wave241 relays all twenty `done_at` seconds and all twenty
readiness instants (B), matching the M-tier cluster count 20/20 (F1) — the
seat census and the git census agree this wave. Payloads: 19 studies + 1 code
row (git23's playbook reword, +2/-2, M), against wave230's 14/14 studies. Under
C14 neither class counts as gain here: a study is evidence, and one 2-line
playbook edit is not a ship that beat live on unseen weeks. "Scoped landed
>=1046 (cycle241)" is a land-rate meter relayed by the brief, not a gain
measurement, and post-wave commits (git15/git42/git47/git44, M) already raised
the true count past it.

**F7 — Pre-squash time is 97.35% of this row's age; the flip is 2.65%.** Filed
2026-12-12T22:05:06Z -> squash 8516 s, flip 232 s, total 8748 s (E14). Wave230
measured 98.87% / 1.13% on a 16634 s row (P); the share moved because this
row's total age is about half the wave230 row's, not because the flip improved
(232 s vs 188 s). Optimising the flip buys at most ~232 s on a ~2.4-hour row;
the filed->relay leg alone is 7695 s and is NIC-decomposable only at its
endpoints (E2/E3/E14).

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-13. Every wave230 winner is re-checked
for adoption at this freeze (M): lesson 1 (refill on the flip event) —
**unadopted**, fourth counter-example (F5; `supervisor.py` unchanged since
2026-12-12T18:03:39Z); lesson 2 (relay the todo->READY flip as a point) —
**adopted in the brief**: all twenty seats carry readiness instants this wave
(F1/F6), though still as joint SEEN+READY relays with git49/git17 worded "in
todo" and git38 approximate (~00:15:31Z); lesson 3 (record the real READY sha)
— **unadopted**: relayed builder shas do not resolve in this clone (F1);
lesson 4 (BURST-404 instants in the allocation) — **unadopted for this row**
(E3: no BURST/mirror/pulse instant relayed); lesson 5 (count seats from the
M-tier cluster; evidence != gain) — **adopted this wave by agreement** (20/20
B == M, F6), still unadopted as code.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F5: four refill generations on the probe tail (52/58 s, 236 s, 353 s, now 513 s on this seat) while both probes read OPEN=0 after every flip. ~8.5 min x 20 seats per wave recovered, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Split the joint SEEN+READY relay into its two instants, and drop the approximations.** F1/F4: git38's "~00:15:31Z" and git49/git17's "in todo" relays are the remaining non-points in an otherwise point-relayed wave; without separate SEEN and READY seconds neither leg of the 1053 s median can be priced. The carrier is one timestamp per note kind (`notes_of` drops `at`, `burst/supervisor.py:102-105`). | 5 | 5 | 4 | **4.70** |
| 3 | **Record the real READY sha where a reader can resolve it (the landed squash sha in the LANDED note already does this; the builder sha does not).** F1: every builder sha quoted this wave (`8d2ed5f156c8`, `61c9304fefaa`, `d7d21b1a3a19`, `63669c7362d6`, and git7's own `2e7318a3b194...`) is absent from this clone, so branch==squash stays unverifiable. | 5 | 4 | 4 | **4.40** |
| 4 | **State the sweep rule for late READY in the lander, not as folklore.** F4: git41 became READY 194 s before its squash and still landed in the pass — either the sweep admits READY rows found mid-pass by design (then say so, and the READY->LANDED median is a queue statistic) or it was luck (then a cutoff exists and git41 sat near it). One sentence in the lander closes the ambiguity. | 4 | 4 | 5 | **4.10** |
| 5 | **Keep counting seats from the M-tier cluster and keep evidence and gain as two classes (C14).** F6: 20/20 B == M this wave (wave230 was 13/14 relayed); 19 studies + 1 small code edit; "scoped landed >=1046" is a meter already stale by four post-wave commits (M). | 4 | 4 | 4 | **4.00** |

Winner, the first executable step: in `burst/supervisor.py`'s flip handling —
the same code path that posts the LANDED note — file the seat's next row on that
event, and until it ships, the leader's refill follows the flip directly: this
wave's twenty seats sat zero for 468-513 s each behind a probe pair that
postdated every flip. It is the only lesson that returns measured minutes on
the very next wave; lessons 2-3 make the two readiness legs and the READY sha
mechanical; lesson 4 settles the sweep semantics git41 exposed; lesson 5 keeps
the reporting honest about the census and the classes.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20 brief (t_26121300392731385c): twenty `done_at` seconds 00:29:57Z-00:31:39Z, twenty readiness instants 00:10:04Z-00:24:34Z (git7 00:13:21Z), probes 00:33:53Z + 00:36:34Z OPEN=0 each identical, scoped landed >=1046 (cycle241), git15/git42 todo-READY pending, git23 full FIX chain (RED-push 2026-12-12T22:56:15Z, FIX 00:11:28Z, re-READY 00:16:36Z sha `11d5ce2b7de5`, LANDED `a7946bcb412f`) | 2026-12-13 | B (0d) | E4/E5/E9/E10/E13/E15, drain table, F1/F3-F6 |
| S2 | Git replay in this clone (this session): squash `c6555f0` (parent `751a3a6`, author == committer, 00:27:02Z, 1 file +322, blob `a3e38470` at squash == at HEAD `515968e`, ancestor exit 0, row-id grep 1 hit); 20-commit linear cluster `9f0d767^..a4e7b78` 00:25:43Z-00:27:48Z seeded from `de94799`; one naming commit per row for all 20 ids; git23 payload `memory-playbook.md` +2/-2; post-wave commits git15/git42/git47/git44 00:40:15Z-01:10:19Z; quoted builder shas unresolvable; both audited-branch refs fatal | 2026-12-13 | M (0d) | E6-E12, drain table, F1-F3/F6 |
| S3 | Landed payload `studies/git7-wave230-landing-1212.md` (the audited row's own study, squash `c6555f0`): tier discipline, wave230 band [188, 373] s for git7, refill leg 353 s, lag identity (pause 133 s + span 62 s), its READY-section add-commit sha `2e7318a3b1949acf9628d6ed8cd09e7dde716f5d` (committer 2026-12-13T00:10:46Z as quoted there; object absent in this clone, M), its ranked winners | 2026-12-12 | P (1d) | E6/E8/E13-E16, F1/F2/F5/F7; adoption column |
| S4 | Sister audits landed in the same cluster (P): `studies/git5-wave230-landing-1212.md` (`5015080`, 00:26:48Z) and the nineteen sibling payloads listed in the drain table with their squash shas/stamps (M) | 2026-12-13 | P (0d) | drain-table form, cohort mix, F6 |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-105`, last touch 2026-12-12T18:03:39Z); READY grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`, last touch 2026-12-08); `land_gate.py` has zero `CHECK` matches (last touch 2026-12-09); `tools/` holds `study_freshness_check.py` only | 2026-12-13 | M (0d) | E2/E6, F1; lessons 1-3 adoption |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` | 2026-12-10 | method (2y) | E1/E14/E15 filing instants (audited row and this row) |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; in tree) | 2026-12-13 | tool (0d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (>= 5 required). Proven math
(not counted as sources): interval, span, pause, cadence, lag, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, probe and readiness seconds are brief-relayed (B) from a single fill20 brief; a relay slip moves lags, the 1053 s point and the ladder by the same delta, never a squash stamp. No cross-seat relay of wave241 seconds exists in this clone to cross-check against (the sibling studies landed in the same cluster relay the same prior waves, not this one's hub seconds).
- READY->LANDED values rest on joint SEEN+READY relays (E4/E13): the SEEN and READY legs cannot be split, git38's instant is approximate (~00:15:31Z) and git49/git17 are worded "in todo". Any per-leg pricing (lesson 2) needs the split relay.
- The READY sha is relayed only for siblings and resolves nowhere in this clone (F1); equivalence is squash-only (PASS-EQUIV on `c6555f0`), unprovable on the branch-head tree.
- First-try is a bounded negative for 19 rows (F3); a FIX with no new commit is invisible to git. git23's chain is brief-relayed in full — if its FIX instant (00:11:28Z) were wrong, its 1650 s first-leg figure moves, but its re-READY->LANDED 900 s and the M-tier squash do not.
- Filing instants rest on the row-id decode (S6); a board `created_at` differing by minutes would move the 8748 s age and the 513 s refill leg, not any squash stamp. The refill leg additionally assumes this fill20 row is git7's refill (brief allocation, B).
- Freeze 2026-12-13T01:18Z at HEAD `515968e`: a post-freeze commit touching `studies/git7-wave230-landing-1212.md` would break the blob-identity leg and must be re-measured before reusing PASS-EQUIV.
- `git status` carries one pre-existing harness edit (` M opencode.json`) that predates this row, is never staged by it, and is excluded from FILES below.

## FILES

- studies/git7-wave241-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this session):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave241-landing-1212.md`
  -> `grep: studies/git7-wave241-landing-1212.md: No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the working-tree state (measured this session, before commit):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave241-landing-1212.md`
  -> `32`, exit 0 (>= 5, Done-when 1; count includes the dated lines of this
  CHECK section itself, re-measured after it was written).
- Freshness on the same state (measured this session):
  `python3 tools/study_freshness_check.py studies/git7-wave241-landing-1212.md`
  -> exit 0, no STALE line,
  `studies/git7-wave241-landing-1212.md: dated=14 oldest=2026-12-08
  reference=2026-12-13`.
- Full suite on the same state (measured by the checker sub-agent this session):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 184.53s
  (0:03:04)`, exit 0.
- `git status --porcelain=v1` on the working-tree state -> ` M opencode.json` and
  `?? studies/git7-wave241-landing-1212.md` (the pre-existing harness edit plus
  this one new file, excluded per FILES).

## READY note (for row t_26121300392731385c)

Branch: `burst/t_26121300392731385c`. Add-commit sha (measured from
`git rev-parse HEAD` right after the first study commit; immutable, this is
the commit that added the file): `29cb35d4bc8fd05324afdb25c7056f7fe58c83a6`
(1 file, 289 insertions). Post the READY note with the pushed tip sha read
live from `git rev-parse HEAD` after push (the tip supersedes the add-commit
once this READY section itself is committed — the self-reference limit lesson
3 prices): `READY burst/t_26121300392731385c <pushed tip sha12>`. Brief CHECK,
freshness tool and full-suite outputs are pasted in the CHECK output section.
Stand-down check (done-when 0): the slug was absent on this base (whole-tree
scan for wave241 studies returns 0, measured this session before the first
body line), so no sibling row's landing stands this row down.

## Committed-state re-verification

Measured on the committed state (this section adds no dated line, so the
counts below are the counts of the committed blob):

- Brief CHECK grep -> `32`, exit 0 (>= 5, Done-when 1).
- Freshness tool -> exit 0, no STALE line, `dated=14` (full line in CHECK
  output above).
- Full suite was measured by the checker sub-agent on the working-tree state
  containing this file (output in CHECK output above); only this READY
  section changed after that run, and the committed blob is re-checked by
  the suite at land time.
- `git status --porcelain=v1` after commit -> only the pre-existing harness
  edit remains unstaged; every commit of this row touches only this file.
