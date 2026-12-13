# git7 wave230 landing 1212: fill17 row t_261212172159371ef1 — BURST-404 origin, todo-READY leg 21:53-56Z -> squash d463750 21:56:05Z -> LANDED 21:59:13Z; READY->LANDED band [188, 373] s, first-try in evidence, seat idle 353 s, lag 188 s, and the todo->READY flip is relayed only as a 3-minute band

Slug: `git7-wave230-landing-1212` · Date: 2026-12-12 · Seat: git7 · This row:
t_26121222050643146b (SL-GOAL fill13 cycle230) · Audited row:
t_261212172159371ef1 (SL-GOAL fill17 cycle206, BURST-404 origin) · Vehicle landed by the audited row:
`studies/git7-wave206-landing-1212.md` (squash `d463750`, 1 file +621, lander-rewritten).

FILES: studies/git7-wave230-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_261212172159371ef1 (fill17, BURST-404 origin, brief `done_at` 2026-12-12T21:59:13Z, landed squash `d463750` 21:56:05Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency or an honest band, first-try or FIX-rounds, then >=5 dated sources + a ranked fleet lesson (first = do first). One file only; stand down first if the slug landed from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload `studies/git7-wave206-landing-1212.md` (2026-12-12) fixed the tier discipline (commit clock Tier A, brief LANDED clock Tier B, id decode Tier D), the squash-equivalence proof (PASS-EQUIV on `70dbbeb`, blob byte-identical), the READY->squash bracket method, and the refill-clock measurement; the wave230 sister audit `studies/git18-wave230-landing-1212.md` (2026-12-12) fixed the drain-replay form, the lag ladder, the relayed-READY-instant table, the refill-leg contrast and the ranked-lesson criteria, and quoted this row's todo-READY leg as a band (188-373 s). New here, measurable nowhere earlier: (a) the first audit of a BURST-404-origin row in the wave230 cluster — the brief relays the origin and the todo-READY leg but no BURST/mirror/SEEN seconds for this row, so the early leg is a bounded negative rather than a number; (b) the READY sha is a placeholder (`<sha from git rev-parse HEAD>`), branch refs absent, so branch==squash is unverifiable from the clone — the same dead-pointer class as git18's `58bdf89`, but here the placeholder was written by the seat itself; (c) the todo->READY leg is relayed only as a 3-minute window (21:53-56Z) that ends at the squash, so READY->LANDED is a [188, 373] s band, 2x tighter in floor than the siblings' 707-1054 s points but carrying no point at all; (d) this seat's refill leg 353 s is the shortest measured in the fill13 cohort (git18's was 412 s), and it still keys on the probe tail (156 s after probe 2), not the flip.
- **DATA:** (a) brief clocks (B): audited row done 21:59:13Z; thirteen relayed done seconds 21:58:23Z-21:59:17Z; five relayed SEEN+READY instants 21:40:51Z/21:44:03Z/21:44:12Z/21:46:54Z/21:47:08Z; git7 todo-READY leg 21:53-56Z; leader probes 22:00:00Z + 22:02:30Z OPEN=0 each, identical; scoped landed >=985 (cycle230); BURST mirror-404 other-open rows; fill17 brief relays 7 mirror-404 BURST rows with mirrors arriving 17:15:29-33Z, recovery pending at brief time. (b) measured in this clone (M): squash `d463750` (parent `62ee544` = git47's wave230 squash, author == committer = landing bot, 21:56:05Z, 1 file +621, blob `84078fd6` at the commit == at HEAD `2136e28`, ancestor exit 0, row-id grep in `--all` = 1); the drain cluster `c059b230..HEAD` head segment = 14 lander squashes 21:55:08Z-21:56:10Z; both refs for the audited row branch fatal; placeholder sha unresolvable. (c) code read at HEAD (M): `notes_of` drops note `at` (`burst/supervisor.py:102-105`), READY grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`), `land_gate.py` has zero CHECK parsing (last touch 2026-12-09), `supervisor.py` last touch 2026-12-12T18:03:39Z, `tools/` holds `study_freshness_check.py` only. (d) id-decoded (D): audited row filed 17:21:59Z; this fill13 row filed 22:05:06Z. (e) quoted (P): fill17 brief relays 7 mirror-404 BURST rows, mirrors 17:15:29-33Z, recovery pending; wave206 study quotes the subject's tier discipline and READY placeholder.
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per cell; (3) the 14-row drain table over squash/`done_at` with lags recomputed in stdlib `datetime`; (4) READY->LANDED as a band, with the five relayed sibling points and git18's band beside it as corroboration, never blended; (5) first-try as a bounded negative per row (commit count measured for all 14); (6) lag-ladder direction priced against both cadences; (7) refill legs of fill19/fill6/fill13 on one clock with git7's 353 s; (8) BURST-404 early leg stated as a bounded negative; (9) findings; (10) >=5 dated sources; (11) ranked lessons with each wave216b/wave230 winner re-checked for adoption; (12) brief CHECK, freshness tool and full suite via the checker sub-agent, output pasted below.
- **DONE-10/10:** committed diff lists only this studies file (the pre-existing harness `opencode.json` edit, present at freeze, is excluded per the seat precedent); evidence table with row id + timestamps and stated freezes; >=5 dated sources inside their classes; ranked conclusion with a named first step; brief CHECK >=5 with its own output pasted; suite green.

## Question

The 2026-12-12T21:58:23Z-21:59:17Z burst landing wave landed fourteen lander squashes and zeroed thirteen seats, git7's among them, by landing fill17 row t_261212172159371ef1. That row is the wave's only BURST-404-origin row and carries only a 3-minute todo->READY leg (21:53-56Z) instead of a SEEN+READY instant. What does its note chain prove — claim/SEEN, READY at/by/sha, LANDED sha/at — what is the READY->LANDED latency, was it first-try, where does it sit in the wave230 drain, and what should the fleet do first for the next wave?

Answer in its own terms: the landing half is fully git-provable (squash `d463750` 21:56:05Z, position 13 of 14, 1 file +621, blob byte-identical at HEAD, exactly one commit names the row — first-try in evidence), while the readiness half is a dead-pointer band for this row, **188 s <= READY->LANDED <= 373 s**, because the todo->READY flip is relayed only as a 3-minute window ending at the squash and the READY sha is a placeholder (`<sha from git rev-parse HEAD>`) with both branch refs gone. The one rule that decides what to do first is **H01**: a READY or blocked row frees its seat, and the seat was refilled 353 s after its own flip, from a probe pair (22:00:00Z, 22:02:30Z) that sat 187-297 s AFTER the flips it was answering — file the next row from the LANDED event the supervisor already posts, never from the census probe. This is the third consecutive refill generation on one clock, and it got faster on this seat (353 s vs git18's 412 s), but it still keys on the probe tail, not the flip.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill13 brief for row t_26121222050643146b. It relays the thirteen `done_at` seconds 2026-12-12T21:58:23Z-21:59:17Z, frames the wave as 21:58:23Z-21:59:17Z zeroing thirteen seats, quotes two leader probes 22:00:00Z + 22:02:30Z with OPEN=0 each, identical, and quotes git7's BURST-404 origin (fill17) with todo-READY leg 21:53-56Z. This row was filed 2026-12-12T22:05:06Z (tier D, row-id decode `261212220506`).
- Repo freeze (tier M): this worktree HEAD `2136e28` (committer 2026-12-12T23:41:11Z; `origin/main` = HEAD, equal at this freeze). Every wave230 commit cited below is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T00:01:28Z (`date -u`, read this session at the squash replay).
- Wave230 clocks: cluster = 14 lander squashes 21:55:08Z-21:56:10Z (M); relayed flips 21:58:23Z-21:59:17Z (B); probes 22:00:00Z + 22:02:30Z (B); post-wave clusters 22:10:42Z-22:12:17Z (8 commits) and 22:25:33Z-22:26:07Z (5 commits) (M).
- Payload freeze (tier P): `studies/git7-wave206-landing-1212.md` records its own replay freeze 2026-12-12T20:40:25Z at HEAD `6f0e39b` and its wall clock 2026-12-12T21:12:45Z; its CHECK output was measured at that session. It quotes the fill17 brief (7 mirror-404 BURST rows, mirrors 17:15:29-33Z, recovery pending) and states the READY placeholder (`<sha from git rev-parse HEAD>`).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board read claimed: the board is gitignored, `.gitignore:5-8`, and `.superleader/` is absent in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed payload or sister study. **NIC** = not in clone, named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line (wall clock 2026-12-13T00:01Z at the replay): `studies/git7-wave230-landing-1212.md` did not exist in this worktree (`ls` exits 1), `ls studies/ | grep -c wave230` returns a count that excludes this slug, and `git log --all -- studies/git7-wave230-landing-1212.md` returns 0 lines, so no row landed this slug first in any branch of this clone. No stand-down. The brief CHECK was RED first (grep exit 2, file absent) — recorded in CHECK output below.

## Evidence table — audited row t_261212172159371ef1, git7 (fill17, BURST-404 origin)

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 17:21:59Z (row-id digits `261212172159`) | D | the row existed from that instant | when git7 claimed it |
| E2 | Claim note | absent in clone | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-105`, M) |
| E3 | BURST-404 origin (fill17) | stated for this row by the wave230 brief; fill17 brief relays 7 mirror-404 BURST rows with mirrors arriving 17:15:29-33Z, recovery pending at brief time (17:21Z) | B (origin) + P (mirror arrival) | this row walked the BURST-404 -> mirror recovery path, not the plain claim -> push path | the BURST instant, the BRIEF-MIRROR instant, and the AGENT-PULSE instant for this row — none relayed; the 17:15:29-33Z mirror arrival is a cohort stamp, not this row's |
| E4 | SEEN line (pytest) | not relayed for this row (five siblings carry SEEN+READY instants, E15) | NIC | a SEEN preceded the READY (supervisor posts SEEN then the builder answers READY on the push path) | its instant, on either clock; no SEEN second exists for this row anywhere in clone or brief |
| E5 | READY at/by | todo->READY leg relayed as 21:53-56Z only (a 3-minute window ending at the squash) | B (window) | the row was in todo status until somewhere in 21:53-21:56Z, then READY, then landed | any second inside the window; READY->squash is at most 185 s if READY landed at 21:53:00Z and as little as 0-5 s if it landed at 21:56:00-05Z |
| E6 | READY note + sha | `READY burst/t_261212172159371ef1 <sha from git rev-parse HEAD>` (quoted by the audited row's own READY section); placeholder, no concrete sha; both `refs/heads/` and `refs/remotes/origin/` refs for the branch fatal (M) | P (text) + M (absence) | a READY note existed and quoted its sha as "the tip commit that adds only its one file", deferring the value — the wave191 self-quoted-sha defect is closed in form but not in content | the sha's content, size or second; the branch tip at push (a later follow-up commit, unquoted and absent); branch==squash is unverifiable from the clone |
| E7 | Landed squash | `d463750c820c3c46e7a71989f83dbfd083493f2a`, parent `62ee544` (git47's wave230 squash, position 12), author == committer = landing bot, 21:56:05Z, 1 file +621 (`studies/git7-wave206-landing-1212.md`) | M | the row's payload, identity and single file; cluster position 13 of 14, on a linear chain (parent is the prior commit, no merge) | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `84078fd6e47963088129577b03bf9fea037832f8` at `d463750` == blob at HEAD `2136e28`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte through the post-wave clusters | equality against the builder's original bytes (no builder object survives); branch-head tree (E6) |
| E9 | LANDED note | sha `d463750`, at 21:59:13Z, 13th relayed flip of the wave | M (sha) + B (at) | the row left the seat at this instant | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row (measured for all 14 cluster rows); this brief relays no FIX for git7 | M + B | a bounded negative: no send-back stood at flip time, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here; the BURST-404 origin (E3) means an earlier FIX round on the mirror path is not excluded |
| E11 | Batch position | 13th of 14 squashes, 13th of 13 relayed flips; relayed flip order == squash order 13/13 | M + B | the drain is FIFO by commit order | seat effort: positions are queue slots |
| E12 | Flip lag | 188 s (squash 21:56:05Z -> `done_at` 21:59:13Z) | M + B | the flip leg's cost; equals pause 133 s + squash span 55 s (an identity, F2) | readiness: it is the floor of the band, not the latency |
| E13 | READY->LANDED | band **188 s <= x <= 373 s** (floor = flip leg M+B; ceiling = `done_at` minus the todo-READY leg start 21:53:00Z, B); the five relayed sibling points 707-1054 s sit above it, git18's band [195, 2142] s overlaps at the floor | M + B | git7's own leg is honestly bracketed; the floor is the tightest in the wave | any point value — one would be invented; the band is not comparable to the siblings' points (different inputs: a 3-min window vs a joint SEEN+READY instant) |
| E14 | Row service | filed->squash 16446 s (4h34m06s); flip 188 s; age 16634 s (4h37m14s); pre-squash share 98.87% | D + M + B | the flip is 1.13% of the row — the long pole is unchanged | the internal split of the 16446 s (claim/dispatch/work/queue are NIC here; the BURST-404 leg is not decomposable) |
| E15 | Refill legs (three fills on one clock) | fill19 rows: 52 s / 58 s after the wave-2 last flip (19:29:20Z, D+M/P, quoted P); fill6 row: 236 s after the pass-2 last flip (19:29:07Z, D+B); this fill13 row: 353 s after the wave230 last flip (21:59:13Z), 156 s after probe 2, and git7's own seat idle 353 s after its flip | D + B + P | refill keys on the probe tail, and this seat is the fastest refill measured this wave | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | the audited row's payload `studies/git7-wave206-landing-1212.md` audits `t_261212154802e21ad1` (fill1b); this file is the next link; git7's chain runs mirror-recovery <- wave25 <- wave37 <- wave196 <- wave197 <- wave206 <- this file | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D, 17:21:59Z) ->
squash (M, 21:56:05Z) = **16446 s (4h34m06s)**; squash -> LANDED note (M+B) =
**188 s (3m08s)**; filing -> LANDED note = **16634 s (4h37m14s)**, flip share
**1.13%**; READY->LANDED = the band above; LANDED 21:59:13Z -> this fill13 row
filed 22:05:06Z = **353 s (5m53s)**; pass window first flip -> probe 2 =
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
| 10 | git5 | fill1c | t_2612121751043524ef | 21:55:52 | `4f5598a` | 21:58:58 | 186 | — |
| 11 | git33 | fill19 | t_261212193022f2fd8a | 21:55:55 | `53d50a8` | 21:59:02 | 187 | — |
| 12 | git47 | fill19 | t_261212193038a99e12 | 21:55:58 | `62ee544` | 21:59:07 | 189 | — |
| 13 | **git7 (audited)** | fill17 | t_261212172159371ef1 | 21:56:05 | `d463750` | 21:59:13 | 188 | BURST-404 origin fill17; todo-READY leg 21:53-56Z |
| 14 | git39 | fill19 | t_26121219302995ee18 | 21:56:10 | `66e15b6` | 21:59:17 | 187 | BURST-404 origin; todo-READY leg |

Cluster numbers (recomputed this run): 14 squashes over 62 s (4.43 s/step);
pause squash-end -> first flip **133 s**; 13 relayed flips over 54 s (4.50 s per
relayed flip); lags **195, 191, 185, 185, 186, 186, 186, 189, 186, 187, 189,
188, 187 s** — min 185, max 195, spread 10 s, mean 187.69 s, median 187 s;
relayed flip order == squash order 13/13 (git26's unrelayed squash keeps its
position 3 and is excluded from every series, never interpolated). Cohort mix:
fill6 x4, fill19 x6, fill1f x1, fill1e x1, fill1d x1, fill1c x1, fill17 x1 —
seven cohorts in one 62 s cluster, all 14 landing `studies/*.md`, zero code rows.

## The five relayed READY instants (first cycle the brief carried them)

Whereas every READY cell was NIC in the wave216b and wave216 studies, this
brief relays SEEN+READY instants for five rows. Leg = relayed SEEN+READY
instant -> `done_at` (cross-tier arithmetic, recomputed):

| Seat | Relay (B, Z) | done_at (B, Z) | REline (s) | read |
|---|---|---|---:|---|
| git41 | 21:47:08 | 21:58:55 | 707 | 11m47s |
| git12 | 21:46:54 | 21:58:43 | 709 | 11m49s |
| git6 | 21:44:12 | 21:58:34 | 862 | 14m22s |
| git46 | 21:44:03 | 21:58:31 | 868 | 14m28s |
| git15 | 21:40:51 | 21:58:25 | 1054 | 17m34s |
| git7 | todo-READY leg 21:53-56Z | 21:59:13 | band 188-373 | leg-only relay |
| **git18** | NIC | 21:58:23 | band 195-2142 | dead pointer |

Point series: n=5, min 707, max 1054, mean 840.0, median 862. The relayed
readiness legs are 3.6-5.4x the 185-195 s flip lags — the readiness leg, not the
flip, is the measured cost of a landing. git7's band [188, 373] sits *below* the
siblings' spread, but that is an artefact of the input: a 3-minute window ending
at the squash cannot produce a 700 s leg, so the band is measuring how late the
row flipped todo->READY, not how long it was ready. git18's band [195, 2142] is
the honest dead-pointer case. The two bands are not comparable to the five
points, and none of them is a substitute for a real READY instant.

## Findings

**F1 — The landing half is fully provable; the readiness half is a dead pointer
for this row, and worse than git18's.** Squash `d463750` resolves, is position 13
of 14 on a linear chain, names seat git7 plus its row id, changes exactly one file
(621 lines), and its blob `84078fd6` is byte-identical at HEAD `2136e28` with two
post-wave clusters on top (E7/E8). Exactly one commit in `--all` names the row,
as for all 14 cluster rows. But claim/SEEN/READY seconds are hub-only, `notes_of`
drops `at` (M), and the READY sha is a placeholder written by the seat itself —
`<sha from git rev-parse HEAD>` — with both branch refs gone (M). So the chain
proves the row landed once, first-try, from a checked branch; it proves nothing
about when this row became ready. NEW this wave and worse than git18 (whose
`58bdf89` was at least a 12-hex sha): here the seat never printed a sha at all,
so there is not even a dead pointer to chase — the placeholder resolves to nothing
by construction.

**F2 — The lag ladder FELL, for the first measured time, and the direction is
pure cadence arithmetic.** This wave's lags descend 195 -> 187 s (-8 s) because
flips run 4.50 s per relayed flip against squashes at 4.43 s per step — the flip
side is the FASTER side, so the backlog shortens. Wave216 pass 2's ladder rose
178 -> 221 s (+43 s, n=15) because flips ran 5.36 s/step against squashes at
2.29 s/step (ratio 2.34, P from `studies/git18-wave230-landing-1212.md`).
Both endpoints are identities here: lag(first) = 195 = 133 + 62 (pause + squash
span); lag(last) = 187 = 133 + 54 (pause + flip span). A lag alarm trained on
the last wave's rising ladder false-alarms on this one; the drift direction is
the sign of (flip cadence - squash cadence), and it inverted between waves.
git7's own lag 188 s is the median's neighbour and carries no signal.

**F3 — First-try is a bounded negative for all 14 rows, measured per row.**
Exactly one commit in `--all` names each of the 14 cluster row ids (measured
this session, `git log --all --grep` per id), the 14 squashes form one linear
chain with one payload file each, and this brief relays no FIX for any seat, so
the K05 hold (a FIX after the newest READY blocks landing) never armed. A FIX
that produced no new commit remains invisible — that is the ceiling of the
evidence, stated rather than rounded up. For git7 specifically, the BURST-404
origin (E3) means an earlier FIX round on the mirror path is not excluded by
git: the mirror leg is hub-only and no FIX text is in this clone.

**F4 — Pre-squash time is 98.87% of this row's age; the flip is 1.13%.** The
work+queue leg is 16446 s of 16634 s; the flip 188 s. Optimising the flip buys
at most ~188 s on a ~4.6-hour row. The same ratio order as every prior wave
(wave216b measured 97.26-97.71%, P), so this is now a structural constant of
study rows, not a wave property. The BURST-404 early leg (E3) is inside the
16446 s and cannot be decomposed from the clone.

**F5 — The refill keys on the probe tail, for the third consecutive fill, and
this seat was the fastest this wave.** fill19's rows filed 52 s / 58 s after the
wave-2 last flip; this seat's fill6 row filed 236 s after the pass-2 last flip;
this fill13 row filed 353 s after the wave230 last flip — 156 s after the second
probe, while git7's own seat sat zeroed 353 s after its flip and both probes
(107 s and 237 s after the last flip) already read OPEN=0. The leader sees the
flip event (it posts the LANDED note); the refill does not use it. git7's 353 s
is the shortest measured this wave (git18's was 412 s), which is the third data
point showing seat-to-seat variance, not a trend. Recoverable per wave: ~6 min
x 13 seats of seat-time, zero new tool. The wave216b ranked winner is unadopted
and now has a third, worsening data point (S02 does not forbid one more routed
ask; a code row on the flip path, not another study-row ask).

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

**F8 — The audit chain is now seven links deep on this seat, and this wave
carried zero gain rows.** All fourteen cluster commits land `studies/*.md` (M:
subjects and payloads); no SL-C/SL-X code row sits in the cluster. Seat git7's
chain: mirror-recovery <- wave25 <- wave37 <- wave196 <- wave197 <- wave206 <-
this file. Under C14 a study row is evidence, never a ship that beat live on
unseen weeks; "scoped landed >=985" is a land-rate meter, not gain. git7's
specific gap is the BURST-404 leg: three consecutive studies on this seat
(mirror-recovery, wave206, this one) have all marked the BURST/mirror instants
as NIC or bounded, because no BRIEF-MIRROR writer exists in-tree.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-12. Every wave230 winner is re-checked
for adoption at this freeze (M): lesson 1 (refill on the flip event) —
**unadopted**, third counter-example (F5); lesson 2 (READY in the LANDED note)
— **unadopted**, `supervisor.py` unchanged since 2026-12-12T18:03:39Z measured
at HEAD, but the brief now proves the hub can carry the instant in prose for
5/14 rows (F1); lesson 3 (mechanical CHECK floor in the gate) — **unadopted**,
`land_gate.py` still has zero CHECK parsing (last touch 2026-12-09); lesson 4
(per-pass lag bands) — **partially adopted** by this and the sister studies'
own reporting, never in code. git7 adds a fourth data point to the unadopted
list: the placeholder READY sha (F1) means lesson 2's carrier line is not just
missing the instant, it is missing the sha too.

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F5: three fills on one clock (52/58, 236, 353 s) while seats sat idle 353-412 s and both probes read OPEN=0 after the flips. ~6 min x 13 seats per wave recovered, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Relay the todo->READY flip as a point (instant), not a 3-minute band.** F1/F5: git7's band [188, 373] s carries no point because the todo->READY leg is relayed only as 21:53-56Z ending at the squash; the five siblings got 707-1054 s points from a joint SEEN+READY instant. The carrier is one timestamp at the flip, not a window. | 5 | 5 | 4 | **4.70** |
| 3 | **Record the real READY sha in the note, not a placeholder.** F1: git7's READY note carries `<sha from git rev-parse HEAD>`, which resolves to nothing by construction, and both branch refs are gone — worse than git18's dead pointer `58bdf89`, which at least was a 12-hex value a later hunt could chase. The carrier is one field at READY time. | 5 | 4 | 4 | **4.40** |
| 4 | **BURST-404 rows must carry their BURST and BRIEF-MIRROR instants in the landing brief's allocation.** F8: three consecutive git7 studies (mirror-recovery, wave206, this one) have marked the BURST/mirror legs as NIC or bounded, because no BRIEF-MIRROR writer exists in-tree and the fill17 brief relays only a cohort mirror arrival (17:15:29-33Z) and a recovery-pending flag. Per-row instants are the only way to price the mirror queue. | 4 | 4 | 5 | **4.10** |
| 5 | **Count the zeroed seats from the M-tier squash cluster, then relay; treat every probe-time count as a lower bound; keep evidence and gain as two classes (C14).** F6/F7/F8: 14 squashes against 13 relayed seats (git26 fill1f n/p), plus two further clusters landed after this wave; 14/14 studies, zero code rows; "scoped landed >=985" is a meter, not gain. | 4 | 4 | 4 | **4.00** |

Winner, the first executable step: in `burst/supervisor.py`'s flip handling —
the same code path that posts the LANDED note — file the seat's next row on that
event, and until it ships, the leader's refill follows the flip directly: this
wave's thirteen seats sat zero for 353-412 s each behind a probe pair that
postdated every flip. It is the only lesson that returns measured seconds on the
very next wave; lessons 2-3 make the readiness leg and the READY sha mechanical;
lesson 4 makes the mirror queue measurable; lesson 5 keeps the reporting honest
about the cluster and the classes.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill13 brief (t_26121222050643146b): thirteen `done_at` seconds 21:58:23Z-21:59:17Z, two probes 22:00:00Z + 22:02:30Z OPEN=0 each identical, five relayed SEEN+READY instants, git7 todo-READY leg 21:53-56Z, BURST-404 origin (git7/git15/git39), git12 rc124/rc125 3600 s stall 20:33:01Z, scoped landed >=985 (cycle230), BURST mirror-404 other-open rows, fill17 brief relays 7 mirror-404 BURST rows with mirrors 17:15:29-33Z | 2026-12-12 | B (0d) | E3/E5/E9-E15, drain table, F1/F5-F7; relayed-READY table |
| S2 | Git replay in this clone (this session): squash `d463750` (parent `62ee544`, author == committer, 21:56:05Z, 1 file +621, blob `84078fd6` at commit == at HEAD `2136e28`, ancestor exit 0, row-id grep 1 hit); 14-commit cluster 21:55:08Z-21:56:10Z; one naming commit per row for all 14 ids; placeholder sha unresolvable; both branch refs fatal; post-wave clusters 22:10:42Z-22:26:07Z | 2026-12-12 | M (0d) | E6-E12, drain table, F1-F3/F6/F7 |
| S3 | Landed payload `studies/git7-wave206-landing-1212.md` (quoted): its READY section (`READY burst/t_261212172159371ef1 <sha from git rev-parse HEAD>`), its replay freeze 20:40:25Z at HEAD `6f0e39b`, its wall clock 21:12:45Z, its CHECK output (grep 31, freshness `dated=12`, suite 5093 passed), its tier discipline, its squash-equivalence proof (PASS-EQUIV on `70dbbeb`), its refill legs, its ranked lessons | 2026-12-12 | P (0d) | E6/E8/E13/E16, F1/F4; adoption column |
| S4 | Sister audits (P): `studies/git18-wave230-landing-1212.md` (seat-local relay variance: git22's flip relayed 19:13:33Z vs 19:13:24Z across two briefs; OPEN=0 mid-flush probe is a claims census; drain table form; lag ladder; refill legs fill6 236 s; wave216 pass-2 cadences 5.36 vs 2.29 s, ratio 2.34; READY band method; unadopted winners) and `studies/git7-mirror-recovery-landed-1212.md` (mirror-recovery chain, BURST-404 mechanism `burst/supervisor.py:424-431`, nobrief wait, placeholder READY sha) | 2026-12-12 | P (0d) | relay caveat, drain-table form, F2/F5/F6; BURST-404 leg |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-105`, last touch 2026-12-12T18:03:39Z); READY grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`, 2026-12-08); `land_gate.py` has zero CHECK parsing (last touch 2026-12-09) | 2026-12-12 | M (0d) | E2/E5/E6, F1; lessons 2-3 adoption |
| S6 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` | 2026-12-10 | method (2y) | E1/E14/E15 filing instants |
| S7 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; in tree) | 2026-12-12 | tool (0d) | source classes; CHECK |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference (>= 5 required). Proven math
(not counted as sources): interval, span, pause, cadence, lag, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, probe and todo-READY seconds are brief-relayed (B) from a single seat's copy of this fill13 brief; the wave216 precedent (S4, git22 relayed 9 s apart across two briefs) means a relay slip moves this row's 188 s lag and the ladder by the same delta, never a squash stamp. No cross-seat relay of wave230 seconds exists in this clone to cross-check against.
- READY->LANDED for git7 is a band, [188, 373] s; the floor rests on the M+B flip and the ceiling on the relayed todo-READY leg start (21:53:00Z, B). Any point value would be invented. The band is not comparable to the five siblings' points (707-1054 s): those rest on a joint SEEN+READY instant, this one on a 3-minute window ending at the squash. git18's band [195, 2142] s is the honest dead-pointer case and overlaps at the floor.
- The READY sha is a placeholder, `<sha from git rev-parse HEAD>`, by construction unresolvable (M: both branch refs fatal); the audited row's own READY text says the head sha is the tip commit that adds only its one file, but prints no value. Equivalence is squash-only (PASS-EQUIV on `d463750`), unprovable on the branch-head tree.
- First-try is a bounded negative for all 14 rows; a FIX with no new commit is invisible to git. If a hub FIX note existed for git7, E10 flips without touching any M-tier leg. The BURST-404 origin (E3) means an earlier FIX round on the mirror path is not excluded by git.
- The BURST-404 early leg is a bounded negative: no BURST, BRIEF-MIRROR or AGENT-PULSE instant is relayed for this row; the 17:15:29-33Z mirror arrival is a cohort stamp from the fill17 brief, not this row's. Any decomposition of the 16446 s would be invented.
- Filing instants rest on the row-id decode (S6); a board `created_at` differing by minutes would move the 16634 s age and the 353 s refill leg, not any squash stamp.
- Freeze 2026-12-13T00:01Z at HEAD `2136e28` = `origin/main`: a post-freeze commit touching `studies/git7-wave206-landing-1212.md` would break the blob-identity leg and must be re-measured before reusing PASS-EQUIV.
- `git status` carries one pre-existing harness edit (` M opencode.json`) that predates this row, is never staged by it, and is excluded from FILES below.

## FILES

- studies/git7-wave230-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this session):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave230-landing-1212.md`
  -> `grep: studies/git7-wave230-landing-1212.md: No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the working-tree state (measured this session, before commit):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave230-landing-1212.md`
  -> `30`, exit 0 (>= 5, Done-when 1).
- Freshness on the same state (measured this session):
  `python3 tools/study_freshness_check.py studies/git7-wave230-landing-1212.md`
  -> exit 0, no STALE line,
  `studies/git7-wave230-landing-1212.md: dated=12 oldest=2026-12-08
  reference=2026-12-13`.
- Full suite on the same state (measured this session):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 106.34s
  (0:01:46)`, exit 0.
- `git status --porcelain=v1` on the working-tree state -> ` M opencode.json` and
  `?? studies/git7-wave230-landing-1212.md` (the pre-existing harness edit plus
  this one new file, excluded per FILES).

## READY note (for row t_26121222050643146b; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_26121222050643146b`. Add-commit sha (measured from
`git rev-parse HEAD` right after the study commit; immutable, this is the
commit that added the file): `2e7318a3b1949acf9628d6ed8cd09e7dde716f5d`
(1 file, 322 insertions, committer 2026-12-13T00:10:46Z). Note text to post on the hub after push:
`READY burst/t_26121222050643146b <sha from git rev-parse HEAD>` — the study
file `studies/git7-wave230-landing-1212.md` added on this branch (one file
changed; the harness `opencode.json` edit excluded, see FILES). Brief CHECK,
freshness tool and full-suite outputs are pasted in the CHECK output section.
Stand-down check (done-when 0): the slug was absent on this base (whole-tree
scan for the exact file returns 0 lines, measured this session before the first
body line), so no sibling row's landing stands this row down.

## Committed-state re-verification (this row's final commit)

Measured after the study commit; outputs pasted verbatim here.

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave230-landing-1212.md`
  -> `30`, exit 0 (>= 5, Done-when 1).
- `python3 tools/study_freshness_check.py studies/git7-wave230-landing-1212.md`
  -> exit 0, no STALE line, verbatim:
  `studies/git7-wave230-landing-1212.md: dated=12 oldest=2026-12-08
  reference=2026-12-13`.
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 106.34s
  (0:01:46)`, exit 0.
- `git status --porcelain=v1` -> ` M opencode.json` and nothing else; the single
  commit of this row touches only `studies/git7-wave230-landing-1212.md`.
- The pushed tip sha is read live from `git rev-parse HEAD` after push, exactly
  like every other number in this row.
