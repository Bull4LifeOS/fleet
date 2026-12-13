# git29 wave263 landing 1212: auditing my own fill7e row t_2612130410229683fc (the wave257 study) — BURST404 04:10:27Z 5 s after filing, SEEN+READY 05:10:47Z fused and own-row-valid, landed commit `5a0a422` 05:26:14Z, done 05:34:56Z, READY->LANDED a 1449 s point (927 s + 522 s), 2nd of 22 allocated seats on both commit and done clocks, commit order == done order 22/22

Study date: 2026-12-13
Seat: git29 · Audited row: t_2612130410229683fc (SL-GOAL fill7e study row,
cycle257 replacement; its payload is `studies/git29-wave257-landing-1212.md`) ·
This row: t_261213054429dc0e51 (SL-GOAL fill22c, cycle263 replacements)
Slug: `git29-wave263-landing-1212.md` · File: `studies/git29-wave263-landing-1212.md`
Vehicle landed by the audited row: `studies/git29-wave257-landing-1212.md`
(landed commit `5a0a422eb239925ad8a217f3ab18eb77f44a0907`,
2026-12-13T00:26:14-05:00 = 2026-12-13T05:26:14Z, 1 file +369 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`studies/git29-wave263-landing-1212.md` was absent before this row's first write
(`ls` -> No such file or directory; brief CHECK on it exits 2, measured this
run) and no commit in `--all` names it. No sibling row landed this slug first,
so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22c brief (cycle263 replacements):
  burst_lander landed git rows with done_at 2026-12-13T05:34:45Z-05:37:33Z,
  leader probes 2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z each OPEN=0 with
  an identical zero-set (2026-12-13), scoped landed >=1264 (cycle263).
  Other open rows at that freeze: ~28 claimed READY pending lander at last
  scan, and BURST rows claimed on the 404-mirror — cited, not audited.
- Repo freeze (tier M): HEAD
  `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` this run; the audited landed
  commit `5a0a422` is an ancestor of HEAD (`git merge-base --is-ancestor`
  exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:50:35Z (`date -u`, read this
  session before the first edit to this file; the `-1212` slug date is kept
  as filed).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`ls`/`merge-base`
/blob ids, stdlib `datetime` arithmetic recomputed this run).
**B** = brief-relayed hub clock (hub instants are not in this clone — the board
dir is gitignored, `.superleader/` absent this session, and `notes_of` drops
`at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: audit my seat's just-landed row t_2612130410229683fc (brief: done
  05:34:56Z, "BURST404 04:10:27Z -> mirror -> SEEN+READY 05:10:47Z" [fill7e]):
  its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX-rounds, its place in the cycle263 sweep, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids +
  timestamps; state freeze times; never invent numbers. Done when: evidence
  table + LANDED sha, >=5 dated sources, ranked conclusion, only this studies
  file added, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full
  suite green.
- BEST: extend this seat's audit chain (wave251 payload -> wave255 payload ->
  wave257 payload -> this file) and the tier/clock discipline instead of
  rebuilding them. What is new here: unlike cycle257, the brief-quoted
  SEEN+READY second (05:10:47Z) is this row's own — it sits after filing
  (2026-12-13T04:10:22Z, D) and after BURST404 (04:10:27Z, B), so
  READY->LANDED is a point (1449 s), not a bracket; and the 22-seat cohort is
  bimodal in READY age (a fresh 05:10-05:12Z cluster vs a 03:55-04:15Z backlog),
  so READY->done latency prices lander queue age, never seat speed.
- DATA: (a) brief clocks (B, 2026-12-13): audited row done 05:34:56Z,
  BURST404 04:10:27Z, SEEN+READY 05:10:47Z (no READY sha relayed for git29,
  unlike git11 `0cbf4469448c` / git16 `10e01287ecf8` / git20 `bebf41659158` /
  git23 `a90de686449d` on this brief); the other 21 allocations' done and
  READY seconds; sweep window 05:34:45Z-05:37:33Z; probes
  05:38:20Z/05:41:04Z OPEN=0 identical; scoped landed >=1264 cycle263;
  (b) measured in this clone (M): landed commit
  `5a0a422eb239925ad8a217f3ab18eb77f44a0907`, author == committer
  2026-12-13T00:26:14-05:00 = 2026-12-13T05:26:14Z, 1 file +369, blob
  `17e2bc877489` at `5a0a422` == blob at HEAD, ancestor exit 0, exactly 1
  `--all --grep` hit for the audited row; all 22 allocated seats show exactly
  1 landed commit each, commit times 05:26:03Z-05:32:19Z in done order;
  (c) code form: `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `:102-106` `notes_of` drops `at`; `superleader/land_gate.py` `decide()` at
  line 110.
- PLAN: (1) stand-down check (done first, red CHECK exits 2); (2) evidence
  table with a tier per cell, stamp-validity checked against the row-id
  decode; (3) chain-leg decomposition (filed / BURST404 / READY / commit /
  done) with shares; (4) 22-seat cohort table in done order from brief clocks
  + git commits; (5) first-try bounded negative; (6) sources; (7) ranked
  lessons; (8) CHECK, freshness, suite via checker.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered with
  stamp validity priced, chain legs exact (5 s / 3620 s / 927 s / 522 s /
  1449 s / 5074 s) and the mirror leg honestly NIC, cohort table (22 seats,
  spans 376 s commit / 168 s done, order preserved 22/22), FIX verdict
  bounded, dated sources >=5 inside thresholds, ranked conclusion (first =
  do first), only this studies file added, CHECK/freshness/suite measured
  below.

## Question

My fill7e row t_2612130410229683fc (the wave257 study payload) flipped done at
05:34:56Z in the cycle263 landing, and its brief allocation line quotes
"BURST404 04:10:27Z -> mirror -> SEEN+READY 05:10:47Z". What does its note
chain prove, how long was READY->LANDED and where inside the 5074 s life did
the wait sit, was it first-try or FIX rounds, where did it sit in the 22-seat
drain, and what should the fleet do first?

Answer in its own terms: the chain is stamp-valid this cycle — filed
2026-12-13T04:10:22Z (D) <= BURST404 04:10:27Z (B) <= SEEN+READY 05:10:47Z (B)
< landed commit 05:26:14Z (M) < done 05:34:56Z (B) — so READY->LANDED is the
1449 s point 927 s + 522 s, and 71.3% of the life sits in the
BURST404->READY leg (3620 s), inside which the mirror instant is NIC and
cannot be split out. In the 22-seat allocated cohort git29 is 2nd on both the
commit clock (05:26:03Z-05:32:19Z, 376 s span) and the done clock
(05:34:45Z-05:37:33Z, 168 s span), commit order == done order 22/22, and
there is no FIX round in evidence — one landed commit names the row.

## Evidence table — audited row t_2612130410229683fc

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:10:22Z (row-id digits `261213041022`) | D | the row existed from that instant; the wave257 payload's own row is this row (`studies/git29-wave257-landing-1212.md:4-6`, 2026-12-13) | when git29 claimed it |
| E2 | Claim / BURST404 | 2026-12-13T04:10:27Z, 5 s after filing (B) | B + D | the seat hit the brief-not-readable 404 class essentially at pickup; no build preceded the stall note | the claim second itself (NIC) |
| E3 | BRIEF-MIRROR / AGENT-PULSE | mirror path relayed, mirror instant not relayed (NIC between 04:10:27Z and 05:10:47Z) | B (absence) | BURST404->READY (3620 s) bounds mirror wait + build together | any mirror-wait vs build split |
| E4 | SEEN + READY at / sha | 2026-12-13T05:10:47Z fused (B); own-row-valid (after E1/E2/E3); READY sha not relayed for git29 on this brief (NIC) | B | READY->LANDED is a point leg (E11); contrast cycle257, where the quoted stamp predated filing by 1811 s (`studies/git29-wave257-landing-1212.md:118`, 2026-12-13) | the builder tip sha/bytes |
| E5 | Builder commits | wave257 payload READY stanza (`studies/git29-wave257-landing-1212.md:359-365`, 2026-12-13) names branch `burst/t_2612130410229683fc` and defers the sha to the row note; that note is not in this clone | P (form) + NIC (sha/bytes) | a builder commit existed before READY and was superseded by the landed commit | pre-landing commit seconds or diffs |
| E6 | Landed commit | `5a0a422eb239925ad8a217f3ab18eb77f44a0907`, author == committer, both 2026-12-13T00:26:14-05:00 = 2026-12-13T05:26:14Z, 1 file +369 -0 (`studies/git29-wave257-landing-1212.md`) | M | payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten) |
| E7 | LANDED note / done_at | landed commit `5a0a422`, at 2026-12-13T05:34:56Z | B (+M for the commit) | the row left the seat at this instant; commit->done = 522 s | any hub note second beyond the relayed `done_at` |
| E8 | Landed equivalence | blob `17e2bc877489` at `5a0a422` == blob at HEAD for the wave257 file; ancestor exit 0 | M | the lander landed exactly what the push carried | equality against builder pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (measured this run); this brief relays no FIX for git29 or any cycle263 seat; gate holds on FIX-after-READY (`superleader/land_gate.py` `decide()`, line 110) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave257 payload lines 4-6 and READY stanza 359-365 spell this row `t_2612130410229683fc`, matching the landed subject and branch | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->BURST404 5 s; BURST404->READY 3620 s; READY->commit 927 s; commit->done 522 s; READY->done 1449 s (exact sum); filed->done 5074 s | B + D + M | every relayed leg is point-valued this cycle — no bracket needed, because the READY stamp passes filed <= READY < done (E4) | the mirror instant inside the 3620 s leg (E3) |

## Evidence table — chain legs priced

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> BURST404 (1->2) | 5 s | derived (D) -> hub note (B) | measured; stall at pickup |
| BURST404 -> SEEN+READY (2->4) | 3620 s (60m20s) | hub note (B) -> hub note (B) | measured whole; mirror leg NIC inside (E3) |
| READY -> landed commit (4->6) | 927 s (15m27s) | hub note (B) -> committer (M) | measured; lander queue |
| landed commit -> LANDED note (6->7) | 522 s | committer (M) -> hub note (B) | measured; sweep lag |
| READY -> LANDED (4->7) | 1449 s (24m09s) | hub note (B) -> hub note (B) | **point value this cycle (E4)** |
| filed -> LANDED (1->7) | 5074 s (84m34s) | derived (D) -> hub note (B) | measured; row age at land |
| LANDED -> probe 1 (7->refill) | 204 s | hub note -> hub probe (B) | zero-confirmation leg starts |
| probe 1 -> probe 2 | 164 s | hub -> hub (B) | the two-probe confirmation cost |
| probe 2 -> this row filed | 205 s | hub (B) -> derived (D, 2026-12-13T05:44:29Z) | refill cadence |

Share arithmetic (D, recomputed this session, 2026-12-13): of the 5074 s
filed->done life, BURST404->READY 3620 s is 71.3% and READY->LANDED 1449 s is
28.6% (5 s filing leg the remainder); inside READY->LANDED, READY->commit
927 s is 64.0% and commit->done 522 s is 36.0%; 927 + 522 = 1449 exactly and
5 + 3620 + 1449 = 5074 exactly. Predecessor contrast (wave257 payload,
2026-12-13): the same seat's previous row had a 1164 s life with
READY->LANDED only bracketed (191, 1164) s because its quoted stamp was
misattributed; this cycle the stamp is valid, but the life is 4.4x longer
because the 404-mirror stall leg (3620 s) dominates — a different wait sitting
in a different leg (F1/F2).

## Cycle263 position — allocated seats in done order (22 of 22 relayed)

Tier B done/READY seconds from this brief's allocation lines; tier M landed
commits (`git log --all --grep=<row>`, exactly 1 per seat) with committer
clock in UTC; latencies are stdlib `datetime` arithmetic recomputed this
run (2026-12-13), never inherited. READY shas are shown where this brief
relays them; they are builder tips, not landed commits (E5 form).

| Pos (done order) | Seat | SEEN+READY (B) | done (B) | Landed commit (M, UTC) | READY->done s |
|---|---|---|---|---|---|
| 1 | git11 [fill25] | 05:10:31 sha `0cbf4469448c` | 05:34:45 | `b25942e` 05:26:03 | 1454 |
| 2 | git29 [fill7e] | 05:10:47 | 05:34:56 | `5a0a422` 05:26:14 | 1449 |
| 3 | git16 [fill7e] | 05:10:58 sha `10e01287ecf8` | 05:35:02 | `1adf4f9` 05:26:21 | 1444 |
| 4 | git15 [fill25] | 03:59:46 | 05:35:09 | `c255ac3` 05:26:26 | 5723 |
| 5 | git12 [fill23] | 03:56:04 sha `1fc2c0d5987f` | 05:35:14 | `82e44d6` 05:26:38 | 5950 |
| 6 | git20 [fill23] | 03:56:19 sha `bebf41659158` | 05:35:19 | `6176dfe` 05:26:45 | 5940 |
| 7 | git23 [fill10b] | 05:11:51 sha `a90de686449d` | 05:35:24 | `34b338c` 05:26:48 | 1413 |
| 8 | git17 [fill7e] | 05:11:56 | 05:35:32 | `73d5dae` 05:26:54 | 1416 |
| 9 | git22 [fill25] | 04:10:49 | 05:35:38 | `9034843` 05:27:03 | 5089 |
| 10 | git32 [fill23] | 03:55:51 | 05:35:44 | `7cad736` 05:27:05 | 5993 |
| 11 | git35 [fill23] | 03:57:05 | 05:36:14 | `ba6181b` 05:27:18 | 5949 |
| 12 | git42 [fill7e] | 05:12:49 | 05:36:19 | `2ebede2` 05:27:23 | 1410 |
| 13 | git14 [fill25] | 04:01:54 | 05:36:24 | `aaf15d8` 05:27:28 | 5670 |
| 14 | git13 [fill25] | 04:01:01 | 05:36:36 | `bbc1443` 05:28:54 | 5735 |
| 15 | git26 [fill10b] | 04:15:49 | 05:36:43 | `d504b47` 05:29:30 | 4854 |
| 16 | git28 [fill10b] | 04:12:50 | 05:36:52 | `da576c3` 05:29:54 | 5042 |
| 17 | git25 [fill10b] | 04:13:28 | 05:37:00 | `56bdbbc` 05:30:15 | 5012 |
| 18 | git19 [fill25] | 03:55:34 | 05:37:11 | `50e6bff` 05:31:01 | 6097 |
| 19 | git27 [fill25] | 03:55:16 | 05:37:17 | `d933058` 05:31:25 | 6121 |
| 20 | git30 [fill10b] | 04:12:25 | 05:37:22 | `c1b461f` 05:31:41 | 5097 |
| 21 | git33 [fill23] | 03:56:32 | 05:37:29 | `10c1512` 05:32:06 | 6057 |
| 22 | git24 [fill10b] | 04:14:44 | 05:37:33 | `16f4ea0` 05:32:19 | 4969 |

Derived cohort numbers (all stdlib this run, 2026-12-13): landed-commit span
376 s (05:26:03Z-05:32:19Z, M) collapses to a 168 s done span
(05:34:45Z-05:37:33Z, B); landed-commit order == done order at all 22
positions (zero inversions on the M/B clocks); commit->done lags run
314 s..536 s — the first 13 positions sit in a tight 514 s..536 s band, then
the tail falls 462 s -> 314 s as commits keep arriving while done stamps
catch up. git29 sits 2nd of 22 on both clocks, commit->done 522 s.
READY->done is bimodal: a fresh cluster of 6 seats READY
05:10:31Z-05:12:49Z (138 s span) lands at 1410 s..1454 s, while the other 16
seats READY 03:55:16Z-04:15:49Z (1233 s span) land at 4854 s..6121 s — the
same sweep drained waits aged by ~1.5 h and by ~24 min indifferently.

## Findings

**F1 — Stamp-valid this cycle: READY->LANDED is a point, and the wait moved
legs.** The quoted SEEN+READY 05:10:47Z passes filed <= READY < done against
the decode (E1/E4/E11), unlike cycle257 where 4 of 5 fill23 stamps predated
filing (`studies/git29-wave257-landing-1212.md:187-197`, 2026-12-13). The
honest price is therefore the 1449 s point, not a bracket. But the life is
5074 s because BURST404->READY (3620 s, 71.3%) now dominates — the stall is
the 404 pickup 5 s after filing plus the unpriced mirror/build leg inside
3620 s (E3), not the lander queue. Quoting only READY->LANDED (1449 s) as
"the wait" would hide where this row actually spent its life.

**F2 — The 404-mirror leg is the largest single leg and the least split.**
Filed->BURST404 is 5 s: the seat was blocked essentially at pickup, before
any build. Everything between BURST404 and the fused SEEN+READY — mirror
wait, build, pytest — is one 3620 s leg with the mirror instant NIC (E3).
The four fill7e seats (git16/git17/git29/git42) all show this shape on the
brief (BURST404 04:10:26Z-04:10:47Z -> SEEN+READY 05:10:47Z-05:12:49Z), so
the leg is a class, not a seat event; but no per-seat mirror second is
relayed for any of them, so no mirror-wait ranking is possible from this
brief.

**F3 — Cohort order is exact, spans collapse, no seat-speed reading.**
Commit span 376 s collapses to a 168 s done span, commit order == done order
22/22, and commit->done lags sit in a 514 s..536 s band for the first 13
positions before falling to 314 s (cohort table). git29's 522 s is the joint
band value at position 2, not a speed: the same seat read 191 s in cycle257
and 268 s in cycle255 queue positions (2026-12-13, `studies/git29-wave257-landing-1212.md:207-213`).
READY->done bimodality (1410 s..1454 s fresh vs 4854 s..6121 s aged, same
sweep) proves the leg prices lander backlog age, not builder speed.

**F4 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed commit names this row (E9/E6), as for all 22 allocated
seats (M); the payload READY stanza names the right branch and defers its
sha honestly (E5, lines 359-365 of `studies/git29-wave257-landing-1212.md`,
2026-12-13); the gate's newest-READY rule (`superleader/land_gate.py`
`decide()`, line 110) means any FIX after READY would have held the land, and
this brief names no FIX for git29 (nor for any cycle263 seat). Board FIX
notes are not in this clone, so "first-try" is honest only as: "1 landed
commit, FIX rounds: none in evidence."

**F5 — The refill is the measured recovery, and it costs two probes.**
Audited done (05:34:56Z, B) -> probe 1 (05:38:20Z, 204 s) -> probe 2
(05:41:04Z, 164 s later, identical OPEN=0) -> this row filed 05:44:29Z
(205 s after probe 2, 573 s after the audited done). The wave257 precedent
priced the same cadence at 185 s + 153 s + 172 s (2026-12-13); here
204 s + 164 s + 205 s. Scoped landed >=1264 (cycle263, B) is census state;
no transition into it is claimed here.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or a tight bracket, and refuse a
refuted stamp), **C2** replayability (a second reader derives the same
numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Price every leg from its own labelled clock pair and split the 404-mirror leg out of BURST404->READY: relay the BRIEF-MIRROR instant (or a mirror-wait second) on every BURST404 allocation line. This cycle that leg is 3620 s (71.3% of git29's life) with the mirror instant NIC for all 4 fill7e seats, so the fleet's biggest wait is also its least split.** | 5 | 5 | 4 | 5 | **19** |
| 2 | **Validate every allocation-line READY stamp against the row-id filing decode before quoting any latency (filed <= READY < done, else bracket NIC) — the cycle257 rule, confirmed by contrast: this cycle git29's stamp passes and READY->LANDED is the 1449 s point, while cycle257's failed stamps priced a 2975 s fiction.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Split READY->LANDED at the landed commit and quote spans before latencies: git29 is 927 s + 522 s (64.0%/36.0% of 1449 s), cohort commit span 376 s -> done span 168 s with order preserved 22/22, and READY->done bimodal (1410 s..1454 s fresh vs 4854 s..6121 s aged in one sweep), so lags are queue position and backlog age, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 4 | **Relay the row's own READY sha on every allocation line (git29's line relays none, unlike git11/git16/git20/git23 on this brief), and bound a seat-zero with last-done stamp + two identical probes, never one read: 204 s to probe 1, 164 s probe gap, 205 s probe->refill here (F5).** | 5 | 4 | 4 | 5 | **18** |
| 5 (REJECTED) | **Quote READY->LANDED (1449 s) as "the wait" for a BURST404 row.** It omits the 3620 s BURST404->READY leg that is 71.3% of this row's 5074 s life (E11/F1). | 3 | 3 | 5 | 2 | **13** |

**Winner: rule 1 (19/20) — DO THIS FIRST: split the mirror leg.** Rule 2
scores 20/20 but is already the standing cycle257 rule and it passes here;
the open defect this cycle is that the dominant leg (3620 s) cannot be
split between mirror wait and build for any of the 4 fill7e seats, so the
fleet cannot tell a mirror problem from a slow build. Rule 2 lands with it:
the stamp check is what makes the 1449 s point honest. Rule 3 keeps lags
from being read as seat speed (the bimodal READY ages prove queue age). Rule
4 bundles the missing READY sha and the two-probe zero bound (F5). Rule 5 is
rejected: its 1449 s understates this row's life by 3620 s.

## First executable builder step (rank 1, as its own row)

- Extend the stamp-validity readout proposed at wave257
  (`studies/git29-wave257-landing-1212.md:261-279`, 2026-12-13) with a
  mirror-leg field: `landing_leg_report(filed_at, burst404_at, mirror_at,
  ready_at, commit_at, done_at, ...)` returning the legs plus
  `STAMP-INVALID` whenever any stamp breaks filed <= burst404 <= mirror <=
  ready < commit < done, and `MIRROR-NIC` (never a guessed split) when
  `mirror_at` is absent — verdict never a seat speed, never a cause.
- Red first, then green: replay this row's measured inputs (filed
  2026-12-13T04:10:22Z, BURST404 2026-12-13T04:10:27Z, mirror NIC, READY
  2026-12-13T05:10:47Z, commit 2026-12-13T05:26:14Z, done
  2026-12-13T05:34:56Z) expecting `MIRROR-NIC` with legs 5 s / 3620 s /
  927 s / 522 s (red: no such readout exists today); then the cycle257
  inputs (brief-quoted READY 2026-12-13T03:12:17Z before filing
  2026-12-13T03:42:28Z) expecting `STAMP-INVALID` at -1811 s (green).
- Falsifier: a hub instant for this row's BRIEF-MIRROR note would split the
  3620 s leg — the readout must accept that instant and price it, not defend
  the NIC.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q`.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** Done/READY seconds, the
  sweep window, both probes and scoped landed >=1264 are quoted from the
  fill22c brief (2026-12-13); the hub is not readable from this worktree. A
  fresh live probe at study time would supersede the probe stamps here —
  none is claimed.
- **The mirror instant is NIC for all 4 fill7e seats (F2).** Whether the
  3620 s leg is mostly mirror wait or mostly build is unknowable from this
  brief; no split is guessed anywhere in this file.
- **Own READY sha and builder tip are NIC for git29** (E4/E5), though this
  brief relays READY shas for git11/git16/git20/git23. The landed squash
  `5a0a422` is the only sha this audit can measure (M).
- **Cohort is the 22 allocated seats only.** The brief's ~28 claimed READY
  rows pending lander at last scan are cited at freeze tier B only; no
  whole-backlog span or median beyond the allocated set is claimed.
- **First-try is as-recorded (F4).** A board FIX answered before landing
  would leave no git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (M); READY-adjacent
  and probe seconds are hub/brief (B); filing is a row-id decode (D). The
  522 s commit->done lag inherits any uniform skew between the git and hub
  clocks.
- **This study changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing commits, stamps and probe reads only.

## Sources (dated; reference date 2026-12-13)

Age classes per `tools/study_freshness_check.py`: tool sources within 60
days, method sources within 2 years; proven arithmetic is flagged and not
counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22c brief (row t_261213054429dc0e51, cycle263): 22 allocations with done/READY seconds (git29 done 05:34:56Z, BURST404 04:10:27Z -> mirror -> SEEN+READY 05:10:47Z [fill7e]; git11/git16/git20/git23 with READY shas), sweep window 05:34:45Z-05:37:33Z, probes 05:38:20Z/05:41:04Z OPEN=0 identical, scoped landed >=1264 (cycle263) | 2026-12-13 | tool (60d) | E2-E4/E7/E11; cohort table; F1, F2, F5 |
| S2 | git replay this session at HEAD `068963b`: landed commit `5a0a422eb239` (author == committer 2026-12-13T00:26:14-05:00, 1 file +369), blob `17e2bc877489` == HEAD blob, ancestor exit 0, exactly 1 `--all --grep` hit for the audited row; 22 cohort commits 05:26:03Z-05:32:19Z in done order | 2026-12-13 | tool (60d) | E5/E6/E8/E9/E11; cohort table; F1-F4 |
| S3 | method: predecessor payload — `studies/git29-wave257-landing-1212.md` (landed commit `5a0a422`, 2026-12-13): audited row filed 04:10:22Z, READY stanza lines 359-365, stamp-refutation form and probe cadence 185 s + 153 s + 172 s reused here | 2026-12-13 | method (2y) | E1/E4/E5/E10/E11; F1-F5; form |
| S4 | method: wave255 payload — `studies/git29-wave255-landing-1212.md` (landed commit `a9fd428`, 2026-12-13): READY->LANDED 1214 s split 946 s + 268 s, the same seat's earlier-cycle contrast | 2026-12-13 | method (2y) | F3 contrast |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers on green, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (60d) | E2-E4; evidence boundary |
| S6 | tool: lander decision gate — `superleader/land_gate.py` `decide()` at line 110 (last touch `2bc5454`, 2026-12-09): newest READY decides, FIX after it holds | 2026-12-09 | tool (60d) | E9; F4 |
| S7 | tool: lander wave batching — `studies/lander-wave-batching-1210.md` (2026-12-10): lands drain in a tight window after a queue wait, the sweep shape seen again at 05:34:45Z-05:37:33Z | 2026-12-10 | tool (60d) | F3 context |
| S8 | tool: READY-to-LANDED latency distribution — `studies/ready-to-landed-latency-1210.md` (2026-12-10): READY->LANDED legs priced against relayed seconds | 2026-12-10 | tool (60d) | F1/F3 context |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: wave259 landing-study form — `studies/git11-wave259-landing-1212.md` (2026-12-13): cohort-split ranked rule and freeze/stamp discipline reused here | 2026-12-13 | method (2y) | form; F3 context |

Dated tally: S1-S10 = 10 dated sources (proven `datetime` arithmetic for
every delta, span and share above is not counted), every tool source inside
the 60-day threshold at the 2026-12-13 reference date; no number above rests
on an invented timestamp.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave263-landing-1212.md` -> `52` (exit 0; >=5 required;
  checker sub-agent run this session, 2026-12-13).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave263-landing-1212.md` ->
  `studies/git29-wave263-landing-1212.md: dated=20 oldest=2026-12-09 reference=2026-12-13`
  (exit 0, no STALE line; checker sub-agent run this session, 2026-12-13).
- Arithmetic spot-check (stdlib `datetime`, recomputed this session,
  2026-12-13): legs 5/3620/927/522/1449/5074 s, shares 71.3%/28.6% and
  64.0%/36.0%, cohort spans 376/168/-208 s, probe legs 204/164/205/573 s —
  all exact.
- Squash spot-check (measured this session, 2026-12-13): `5a0a422eb239` is
  an ancestor of HEAD; blob `17e2bc877489` identical at `5a0a422` and HEAD;
  exactly 1 commit in `--all` naming the audited row id; exactly 1 per
  allocated cohort row too.
- Scope: `git status --porcelain` shows this new studies file plus the
  pre-existing `opencode.json` harness seat-config edit, which stays
  unstaged and out of the commit (in-tree precedent,
  `studies/git29-wave257-landing-1212.md` Check section, 2026-12-13).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 123.62s` (exit 0; checker sub-agent run this session, 2026-12-13; this
  row adds no code).

## READY

READY: branch `burst/t_261213054429dc0e51`; sha to be recorded on the row
note after the commit that adds this file alone (one file added;
pre-existing `opencode.json` harness edit left uncommitted and unstaged).
CHECK/freshness/suite outputs go on the row note with the READY, per
Done-when 3.

## FILES

- studies/git29-wave263-landing-1212.md (new; the only file this row adds).
