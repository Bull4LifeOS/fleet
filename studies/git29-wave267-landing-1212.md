# git29 wave267 landing 1212: auditing my own fill22c row t_261213054429dc0e51 (the wave263 study) — filed 05:44:29Z, SEEN+READY 05:59:20Z own-row-valid, landed commit `b807b49` 06:25:42Z, done 06:28:45Z, READY->LANDED a 1765 s point (1582 s + 183 s), 5th of 11 allocated seats on both commit and done clocks, commit order == done order 11/11

Study date: 2026-12-13
Seat: git29 · Audited row: t_261213054429dc0e51 (SL-GOAL fill22c study row,
cycle263 replacement; its payload is `studies/git29-wave263-landing-1212.md`) ·
This row: t_261213063846788246 (SL-GOAL fill11b, cycle267 replacements)
Slug: `git29-wave267-landing-1212.md` · File: `studies/git29-wave267-landing-1212.md`
Vehicle landed by the audited row: `studies/git29-wave263-landing-1212.md`
(landed commit `b807b491306cfba8b6ed846f3b35ed9a3f7cc837`,
2026-12-13T01:25:42-05:00 = 2026-12-13T06:25:42Z, 1 file +379 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`studies/git29-wave267-landing-1212.md` was absent before this row's first write
(`ls` -> No such file or directory; `git log --all -- <file>` = 0 lines) and no
commit in `--all` names it. No sibling row landed this slug first, so nothing is
stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill11b brief (cycle267 replacements):
  burst_lander landed git rows with done_at 2026-12-13T06:28:35Z-06:29:03Z,
  leader probes 2026-12-13T06:33:33Z and 2026-12-13T06:36:02Z each OPEN=0 with
  an identical zero-set (2026-12-13), scoped landed >=1318 (cycle267).
  Other open rows at that freeze: READY remainder pending lander at last scan
  (incl. git4 flip 06:28:59Z), and BURST rows claimed/todo on the 404-mirror —
  cited, not audited.
- Repo freeze (tier M): HEAD
  `9a5f64274a4fed10faae40a355afdd5c2bf8d993` this run; the audited landed
  commit `b807b49` is an ancestor of HEAD (`git merge-base --is-ancestor`
  exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T06:49:29Z (`date -u`, read this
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

- ASKS: audit my seat's just-landed row t_261213054429dc0e51 (brief: done
  06:28:45Z, "SEEN+READY 05:59:20Z" [fill22c]): its note chain claim/BURST-404
  -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at, READY->LANDED latency, first-try or FIX-rounds, its place in the
  cycle267 sweep, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
  Done when: evidence table + LANDED sha, >=5 dated sources, ranked conclusion,
  only this studies file added, brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- BEST: extend this seat's audit chain (wave255 payload -> wave257 payload ->
  wave263 payload -> this file) and the tier/clock discipline instead of
  rebuilding them. What is new here: unlike the wave263 cycle, no BURST404 is
  quoted for git29 on this brief, so the life splits cleanly at READY — and
  the dominant leg moved: READY->commit (1582 s, 59.6% of the life) replaces
  last cycle's BURST404->READY leg (3620 s). The 11-seat cohort is trimodal in
  READY age (fresh 64-97 s vs fill22c cluster 1582-1621 s vs aged 4143-4197 s
  READY->commit, all drained in a 47 s commit sweep), so READY->LANDED prices
  lander backlog age, never seat speed.
- DATA: (a) brief clocks (B, 2026-12-13): audited row done 06:28:45Z,
  SEEN+READY 05:59:20Z (no READY sha relayed for git29, unlike git11
  `2206d64b744b` / git37 `2bdcc9adc5e1` on this brief); the other 10
  allocations' done seconds and READY seconds where relayed (git12 SL-PLAN
  relays none); sweep window 06:28:35Z-06:29:03Z; probes
  06:33:33Z/06:36:02Z OPEN=0 identical; scoped landed >=1318 cycle267;
  (b) measured in this clone (M): landed commit
  `b807b491306cfba8b6ed846f3b35ed9a3f7cc837`, author == committer
  2026-12-13T01:25:42-05:00 = 2026-12-13T06:25:42Z, 1 file +379, blob
  `76aa44627c18` at `b807b49` == blob at HEAD, ancestor exit 0, exactly 1
  `--all --grep` hit for the audited row; all 11 allocated seats show exactly
  1 landed commit each, commit times 06:25:33Z-06:26:20Z in done order;
  (c) code form: `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `:102-106` `notes_of` drops `at`; `superleader/land_gate.py` `decide()` at
  line 110.
- PLAN: (1) stand-down check (done first, slug absent); (2) evidence table
  with a tier per cell, stamp-validity checked against the row-id decode;
  (3) chain-leg decomposition (filed / READY / commit / done) with shares;
  (4) 11-seat cohort table in done order from brief clocks + git commits;
  (5) first-try bounded negative; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite via checker.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered with
  stamp validity priced, chain legs exact (891 s / 1582 s / 183 s / 1765 s /
  2656 s) and the claim/mirror detail inside the 891 s leg honestly NIC,
  cohort table (11 seats, spans 47 s commit / 28 s done, order preserved
  11/11), FIX verdict bounded, dated sources >=5 inside thresholds, ranked
  conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill22c row t_261213054429dc0e51 (the wave263 study payload) flipped done at
06:28:45Z in the cycle267 landing, and its brief allocation line quotes
"SEEN+READY 05:59:20Z". What does its note chain prove, how long was
READY->LANDED and where inside the 2656 s life did the wait sit, was it
first-try or FIX rounds, where did it sit in the 11-seat drain, and what
should the fleet do first?

Answer in its own terms: the chain is stamp-valid again — filed
2026-12-13T05:44:29Z (D) <= SEEN+READY 05:59:20Z (B) < landed commit
06:25:42Z (M) < done 06:28:45Z (B) — so READY->LANDED is the 1765 s point
1582 s + 183 s, and 59.6% of the life sits in the READY->commit leg (the
lander queue), reversing last cycle where the BURST404->READY leg dominated.
In the 11-seat allocated cohort git29 is 5th on both the commit clock
(06:25:33Z-06:26:20Z, 47 s span) and the done clock (06:28:35Z-06:29:03Z,
28 s span), commit order == done order 11/11, and there is no FIX round in
evidence — one landed commit names the row.

## Evidence table — audited row t_261213054429dc0e51

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T05:44:29Z (row-id digits `261213054429`) | D | the row existed from that instant; the wave263 payload's own row is this row (`studies/git29-wave263-landing-1212.md:4-6`, 2026-12-13) | when git29 claimed it |
| E2 | Claim / BURST404 | no BURST404 quoted for git29 on this brief (allocation line relays only done + SEEN+READY); claim instant NIC | B (absence) | unlike the fill7e cycle (`studies/git29-wave263-landing-1212.md:118`, 2026-12-13), no 404 stall is in evidence for this row | the claim second, or any mirror wait inside filed->READY |
| E3 | BRIEF-MIRROR / AGENT-PULSE | mirror path not relayed for git29 (NIC between 05:44:29Z and 05:59:20Z) | B (absence) | filed->READY (891 s) bounds claim + build + pytest together | any claim-vs-build-vs-mirror split |
| E4 | SEEN + READY at / sha | 2026-12-13T05:59:20Z fused (B); own-row-valid (after E1, before E6/E7); READY sha not relayed for git29 on this brief (NIC), though git11 `2206d64b744b` / git37 `2bdcc9adc5e1` are | B | READY->LANDED is a point leg (E11) | the builder tip sha/bytes |
| E5 | Builder commits | wave263 payload READY stanza (`studies/git29-wave263-landing-1212.md:371-375`, 2026-12-13) names branch `burst/t_261213054429dc0e51` and defers the sha to the row note; that note is not in this clone | P (form) + NIC (sha/bytes) | a builder commit existed before READY and was superseded by the landed commit | pre-landing commit seconds or diffs |
| E6 | Landed commit | `b807b491306cfba8b6ed846f3b35ed9a3f7cc837`, author == committer, both 2026-12-13T01:25:42-05:00 = 2026-12-13T06:25:42Z, 1 file +379 -0 (`studies/git29-wave263-landing-1212.md`) | M | payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten) |
| E7 | LANDED note / done_at | landed commit `b807b49`, at 2026-12-13T06:28:45Z | B (+M for the commit) | the row left the seat at this instant; commit->done = 183 s | any hub note second beyond the relayed `done_at` |
| E8 | Landed equivalence | blob `76aa44627c18` at `b807b49` == blob at HEAD for the wave263 file; ancestor exit 0 | M | the lander landed exactly what the push carried | equality against builder pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (measured this run); this brief relays no FIX for git29 or any cycle267 seat; gate holds on FIX-after-READY (`superleader/land_gate.py` `decide()`, line 110) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave263 payload lines 4-6 and READY stanza 371-375 spell this row `t_261213054429dc0e51`, matching the landed subject and branch | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 891 s; READY->commit 1582 s; commit->done 183 s; READY->LANDED 1765 s (exact sum); filed->done 2656 s | B + D + M | every relayed leg is point-valued this cycle — no bracket needed, because the READY stamp passes filed <= READY < commit < done (E4) | the claim/mirror/build split inside the 891 s leg (E3) |

## Evidence table — chain legs priced

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1->4) | 891 s (14m51s) | derived (D) -> hub note (B) | measured whole; claim/mirror/build split NIC inside (E3) |
| READY -> landed commit (4->6) | 1582 s (26m22s) | hub note (B) -> committer (M) | measured; lander queue |
| landed commit -> LANDED note (6->7) | 183 s | committer (M) -> hub note (B) | measured; sweep lag |
| READY -> LANDED (4->7) | 1765 s (29m25s) | hub note (B) -> hub note (B) | **point value again this cycle (E4)** |
| filed -> LANDED (1->7) | 2656 s (44m16s) | derived (D) -> hub note (B) | measured; row age at land |
| LANDED (last seat) -> probe 1 (7->refill) | 270 s | hub note -> hub probe (B) | zero-confirmation leg starts |
| probe 1 -> probe 2 | 149 s | hub -> hub (B) | the two-probe confirmation cost |
| probe 2 -> this row filed | 164 s | hub (B) -> derived (D, 2026-12-13T06:38:46Z) | refill cadence |

Share arithmetic (D, recomputed this session, 2026-12-13): of the 2656 s
filed->done life, filed->READY 891 s is 33.5% and READY->LANDED 1765 s is
66.5% (remainder exact); inside READY->LANDED, READY->commit 1582 s is 89.6%
and commit->done 183 s is 10.4%; 891 + 1582 + 183 = 2656 exactly. Predecessor
contrast (wave263 payload, 2026-12-13): the same seat's previous row had a
5074 s life dominated by the BURST404->READY leg (3620 s, 71.3%) with only
1449 s after READY; this cycle there is no quoted 404, the life is 2656 s, and
the wait sits after READY instead — the dominant leg moved, so last cycle's
"split the mirror leg" lesson does not price this row (F1/F2).

## Cycle267 position — allocated seats in done order (11 of 11 relayed)

Tier B done/READY seconds from this brief's allocation lines; tier M landed
commits (`git log --all --grep=<row>`, exactly 1 per seat) with committer
clock in UTC; latencies are stdlib `datetime` arithmetic recomputed this
run (2026-12-13), never inherited. READY shas are shown where this brief
relays them; they are builder tips, not landed commits (E5 form). git12 is
the SL-PLAN round-42 row: no SEEN+READY second is relayed for it, so its
READY legs are n/a.

| Pos (done order) | Seat | SEEN+READY (B) | done (B) | Landed commit (M, UTC) | READY->commit s |
|---|---|---|---|---|---|
| 1 | git26 [fill22c] | 05:58:32 | 06:28:35 | `2b153fc` 06:25:33 | 1621 |
| 2 | git11 [fill22c] | 05:58:40 sha `2206d64b744b` | 06:28:38 | `0078ab7` 06:25:35 | 1615 |
| 3 | git24 [fill22c] | 05:58:41 | 06:28:40 | `20ba090` 06:25:38 | 1617 |
| 4 | git28 [fill22c] | 05:58:59 | 06:28:43 | `5ed311c` 06:25:40 | 1601 |
| 5 | git29 [fill22c] | 05:59:20 | 06:28:45 | `b807b49` 06:25:42 | 1582 |
| 6 | git12 [SL-PLAN] | n/a | 06:28:47 | `a8d3089` 06:25:44 | n/a |
| 7 | git37 [fill20c] | 05:16:43 sha `2bdcc9adc5e1` | 06:28:50 | `f98937d` 06:25:46 | 4143 |
| 8 | git44 [fill20c] | 06:24:19 | 06:28:55 | `cab48c5` 06:25:56 | 97 |
| 9 | git41 [fill20c] | 06:24:49 | 06:28:58 | `4bc3d9f` 06:26:07 | 78 |
| 10 | git47 [fill20c] | 05:16:19 | 06:29:00 | `34cc1fc` 06:26:16 | 4197 |
| 11 | git34 [fill20c] | 06:25:16 | 06:29:03 | `53716bf` 06:26:20 | 64 |

Derived cohort numbers (all stdlib this run, 2026-12-13): landed-commit span
47 s (06:25:33Z-06:26:20Z, M) collapses to a 28 s done span
(06:28:35Z-06:29:03Z, B); landed-commit order == done order at all 11
positions (zero inversions on the M/B clocks); commit->done lags run
163 s..184 s in one tight band — every seat, fresh or aged, gets the same
sweep lag. git29 sits 5th of 11 on both clocks, commit->done 183 s.
READY->commit is trimodal in one sweep: a fresh fill20c cluster (git34 64 s,
git41 78 s, git44 97 s; READY 06:24:19Z-06:25:16Z), the fill22c cluster
(git29 1582 s within 1582 s..1621 s; READY 05:58:32Z-05:59:20Z, a 48 s span),
and two aged fill20c seats (git37 4143 s, git47 4197 s; READY 05:16:19Z and
05:16:43Z) — the same 47 s of commits drained waits aged by ~1 minute and by
~70 minutes indifferently.

## Findings

**F1 — Stamp-valid again: READY->LANDED is a point, and the wait moved legs.**
The quoted SEEN+READY 05:59:20Z passes filed <= READY < commit < done against
the decode (E1/E4/E11), as it did in cycle263
(`studies/git29-wave263-landing-1212.md:103-111`, 2026-12-13). The honest
price is therefore the 1765 s point, not a bracket. But the shape inverted:
last cycle the life was 71.3% BURST404->READY before READY; this cycle no
BURST404 is quoted for git29 and 89.6% of READY->LANDED sits in
READY->commit. Quoting only READY->LANDED (1765 s) as "the wait" still hides
where the row spent its life — it just moved from before READY to after it.

**F2 — READY->commit prices backlog age, in three clusters.** One lander
sweep (47 s of commits, 28 s of dones) landed READY waits of 64 s, ~1600 s
and ~4170 s side by side (cohort table): git34 waited 64 s from READY to
commit and git47 waited 4197 s, a 65x ratio that is pure queue position —
both were READY before the same sweep opened. The fill22c cluster's tight
1582 s..1621 s band (39 s span across 5 seats whose READYs span 48 s) is the
signature of a queue draining in READY order, not of five builders finishing
in lockstep. No seat-speed reading survives this table.

**F3 — Cohort order is exact, spans collapse, sweep lag is uniform.** Commit
span 47 s collapses to a 28 s done span, commit order == done order 11/11,
and commit->done lags sit in a single 163 s..184 s band (cohort table) —
tighter than cycle263's 314 s..536 s (`studies/git29-wave263-landing-1212.md:187-197`,
2026-12-13). git29's 183 s is the band value at position 5, not a speed: the
same seat read 522 s in cycle263 and 191 s in cycle257 queue positions
(2026-12-13). When the lag band is this tight, commit->done measures the
sweep's own stepping, nothing about the seat.

**F4 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed commit names this row (E9/E6), as for all 11 allocated
seats (M); the payload READY stanza names the right branch and defers its
sha honestly (E5, lines 371-375 of `studies/git29-wave263-landing-1212.md`,
2026-12-13); the gate's newest-READY rule (`superleader/land_gate.py`
`decide()`, line 110) means any FIX after READY would have held the land, and
this brief names no FIX for git29 (nor for any cycle267 seat). Board FIX
notes are not in this clone, so "first-try" is honest only as: "1 landed
commit, FIX rounds: none in evidence."

**F5 — The refill is the measured recovery, and it costs two probes.**
Last audited done (06:29:03Z, B) -> probe 1 (06:33:33Z, 270 s) -> probe 2
(06:36:02Z, 149 s later, identical OPEN=0) -> this row filed 06:38:46Z
(164 s after probe 2, 583 s after the last done; 601 s after git29's own
done). The wave263 precedent priced the same cadence at 204 s + 164 s + 205 s
and wave257 at 185 s + 153 s + 172 s (2026-12-13): three cycles, same shape —
the zero is confirmed twice, then refilled within about three minutes of the
second probe. Scoped landed >=1318 (cycle267, B) is census state; no
transition into it is claimed here.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or a tight bracket, and refuse a
refuted stamp), **C2** replayability (a second reader derives the same
numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split READY->LANDED at the landed commit and quote READY-age clusters before any latency: git29 is 1582 s + 183 s (89.6%/10.4% of 1765 s), and one 47 s commit sweep landed READY waits of 64 s, ~1600 s and ~4170 s (F2), so the leg is queue age, never seat speed. A quote that names the cluster ("fill22c cluster, ~1600 s") stays true when the sweep drains; a bare 1765 s does not.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Validate every allocation-line READY stamp against the row-id filing decode before quoting any latency (filed <= READY < commit < done, else bracket NIC) — now confirmed twice running: cycle263 and cycle267 both pass for git29, making 1449 s and 1765 s honest points instead of cycle257-style brackets.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Bound a seat-zero with last-done stamp + two identical probes, never one read: 270 s to probe 1, 149 s probe gap, 164 s probe->refill here; 204+164+205 s in cycle263 and 185+153+172 s in cycle257 (F5) — a three-cycle habit, keep it.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Relay the row's own READY sha on every allocation line (git29's line relays none for the second straight cycle, unlike git11 `2206d64b744b` / git37 `2bdcc9adc5e1` on this brief), so the builder tip is checkable instead of NIC (E4/E5).** | 5 | 4 | 4 | 5 | **18** |
| 5 (REJECTED) | **Quote READY->LANDED (1765 s) as "the wait" or a seat-speed signal for git29.** Same sweep, same lander: git34's READY->commit is 64 s and git47's is 4197 s (F2) — the number prices backlog age and cluster, and 89.6% of it sits in the queue leg, not at the seat. | 3 | 3 | 5 | 2 | **13** |

**Winner: rule 1 (20/20) — DO THIS FIRST: split at the commit and name the
READY-age cluster.** Rule 2 also scores 20/20 but is already the standing
rule and it passes again this cycle; the open defect this cycle is quoting a
single READY->LANDED number across three backlog clusters whose waits differ
65x inside one sweep. Rule 2 lands with it: the stamp check is what makes
the 1765 s point honest. Rule 3 keeps the zero honest, rule 4 closes the
two-cycle READY-sha NIC. Rule 5 is rejected: its 1765 s invites exactly the
seat-speed reading F2 refutes.

## First executable builder step (rank 1, as its own row)

- Extend the landing-leg readout proposed at wave263
  (`studies/git29-wave263-landing-1212.md:274-293`, 2026-12-13) with a
  cluster field: `landing_leg_report(filed_at, ready_at, commit_at, done_at,
  cohort_ready_ages)` returning the legs (filed->READY, READY->commit,
  commit->done), `STAMP-INVALID` whenever any stamp breaks
  filed <= ready < commit < done, and the seat's READY-age cluster label
  (fresh / queued / aged by rank against the cohort's READY->commit legs) —
  verdict never a seat speed, never a cause.
- Red first, then green: replay this row's measured inputs (filed
  2026-12-13T05:44:29Z, READY 2026-12-13T05:59:20Z, commit
  2026-12-13T06:25:42Z, done 2026-12-13T06:28:45Z; cohort READY->commit legs
  64/78/97/1582/1601/1615/1617/1621/4143/4197 s for the 10 READY-quoted seats)
  expecting legs 891 s / 1582 s / 183 s and cluster `queued` (red: no such
  readout exists today); then the cycle263 inputs (filed
  2026-12-13T04:10:22Z, BURST404 2026-12-13T04:10:27Z, READY
  2026-12-13T05:10:47Z, commit 2026-12-13T05:26:14Z, done
  2026-12-13T05:34:56Z) expecting legs 3620 s before READY priced whole with
  `MIRROR-NIC` (green).
- Falsifier: a hub instant for this row's claim or BRIEF-MIRROR note would
  split the 891 s filed->READY leg — the readout must accept those instants
  and price them, not defend the NIC.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q`.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** Done/READY seconds, the
  sweep window, both probes and scoped landed >=1318 are quoted from the
  fill11b brief (2026-12-13); the hub is not readable from this worktree. A
  fresh live probe at study time would supersede the probe stamps here —
  none is claimed.
- **The claim/mirror/build split inside filed->READY (891 s) is NIC (E3).**
  No BURST404 or mirror instant is relayed for git29 this cycle; whether the
  seat claimed instantly or waited on a mirror is unknowable from this brief,
  and no split is guessed anywhere in this file.
- **Own READY sha and builder tip are NIC for git29 for the second straight
  cycle** (E4/E5), though this brief relays READY shas for git11/git37. The
  landed squash `b807b49` is the only sha this audit can measure (M).
- **Cohort is the 11 allocated seats only.** The brief's READY remainder
  pending lander at last scan is cited at freeze tier B only; no
  whole-backlog span or median beyond the allocated set is claimed. git12's
  SL-PLAN row contributes commit/done clocks only (READY n/a).
- **First-try is as-recorded (F4).** A board FIX answered before landing
  would leave no git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (M); READY and
  probe seconds are hub/brief (B); filing is a row-id decode (D). The 183 s
  commit->done lag inherits any uniform skew between the git and hub clocks.
- **This study changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing commits, stamps and probe reads only.

## Sources (dated; reference date 2026-12-13)

Age classes per `tools/study_freshness_check.py`: tool sources within 60
days, method sources within 2 years; proven arithmetic is flagged and not
counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill11b brief (row t_261213063846788246, cycle267): 11 allocations with done/READY seconds (git29 done 06:28:45Z, SEEN+READY 05:59:20Z [fill22c]; git11/git37 with READY shas `2206d64b744b`/`2bdcc9adc5e1`; git12 SL-PLAN with none), sweep window 06:28:35Z-06:29:03Z, probes 06:33:33Z/06:36:02Z OPEN=0 identical, scoped landed >=1318 (cycle267) | 2026-12-13 | tool (60d) | E2-E4/E7/E11; cohort table; F1, F2, F5 |
| S2 | git replay this session at HEAD `9a5f642`: landed commit `b807b491306c` (author == committer 2026-12-13T01:25:42-05:00, 1 file +379), blob `76aa44627c18` == HEAD blob, ancestor exit 0, exactly 1 `--all --grep` hit for the audited row; 11 cohort commits 06:25:33Z-06:26:20Z in done order | 2026-12-13 | tool (60d) | E5/E6/E8/E9/E11; cohort table; F1-F4 |
| S3 | method: predecessor payload (the audited row's own payload) — `studies/git29-wave263-landing-1212.md` (landed commit `b807b49`, 2026-12-13): audited row filed 05:44:29Z, READY stanza lines 371-375, legs 5/3620/927/522/1449/5074 s and probe cadence 204 s + 164 s + 205 s reused as contrast here | 2026-12-13 | method (2y) | E1/E4/E5/E10/E11; F1, F3, F5; form |
| S4 | method: wave257 payload — `studies/git29-wave257-landing-1212.md` (landed commit `5a0a422`, 2026-12-13): stamp-refutation form and probe cadence 185 s + 153 s + 172 s, the same seat's earlier-cycle contrast | 2026-12-13 | method (2y) | F3/F5 contrast; form |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers on green, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (60d) | E2-E4; evidence boundary |
| S6 | tool: lander decision gate — `superleader/land_gate.py` `decide()` at line 110 (last touch `2bc5454`, 2026-12-09): newest READY decides, FIX after it holds | 2026-12-09 | tool (60d) | E9; F4 |
| S7 | tool: lander wave batching — `studies/lander-wave-batching-1210.md` (2026-12-10): lands drain in a tight window after a queue wait, the sweep shape seen again at 06:28:35Z-06:29:03Z | 2026-12-10 | tool (60d) | F2/F3 context |
| S8 | tool: READY-to-LANDED latency distribution — `studies/ready-to-landed-latency-1210.md` (2026-12-10): READY->LANDED legs priced against relayed seconds | 2026-12-10 | tool (60d) | F1/F2 context |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: row-id filing decode — `tests/test_fill23_claim_to_land_1210.py` (commit `ba08c52`, 2026-12-11): first 12 digits as YYMMDDHHMMSS UTC, validated 2026-12-10 | 2026-12-11 | method (2y) | E1/E11 filing legs |

Dated tally: S1-S10 = 10 dated sources (proven `datetime` arithmetic for
every delta, span and share above is not counted), every tool source inside
the 60-day threshold at the 2026-12-13 reference date; no number above rests
on an invented timestamp.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave267-landing-1212.md` -> `52` (exit 0; >=5 required;
  checker sub-agent run this session, 2026-12-13).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave267-landing-1212.md` ->
  `studies/git29-wave267-landing-1212.md: dated=21 oldest=2026-12-09 reference=2026-12-13`
  (exit 0, no STALE line; checker sub-agent run this session, 2026-12-13).
- Arithmetic spot-check (stdlib `datetime`, recomputed this session,
  2026-12-13): legs 891/1582/183/1765/2656 s, shares 33.5%/66.5% and
  89.6%/10.4%, cohort spans 47/28 s, probe legs 270/149/164/583 s — all exact.
- Squash spot-check (measured this session, 2026-12-13): `b807b49` is an
  ancestor of HEAD; blob `76aa44627c18` identical at `b807b49` and HEAD;
  exactly 1 commit in `--all` naming the audited row id; exactly 1 per
  allocated cohort row too.
- Scope: this new studies file is the only file this row adds; the
  pre-existing `opencode.json` harness seat-config edit stays unstaged and
  out of the commit (in-tree precedent,
  `studies/git29-wave263-landing-1212.md` Check section, 2026-12-13).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 96.22s` (exit 0; checker sub-agent run this session, 2026-12-13; this
  row adds no code).

## READY

READY: branch `burst/t_261213063846788246`; sha to be recorded on the row
note after the commit that adds this file alone (one file added;
pre-existing `opencode.json` harness edit left uncommitted and unstaged).
CHECK/freshness/suite outputs go on the row note with the READY, per
Done-when 3.

## FILES

- studies/git29-wave267-landing-1212.md (new; the only file this row adds).
