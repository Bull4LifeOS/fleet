# git47 wave249 landing 1212: own fill2f row t_261213010328a72b52 (the wave243 study) — SEEN+READY 2026-12-13T01:29:54Z (B), squash `bf48b38` 01:55:50Z (M), LANDED 02:00:13Z (B) — READY->LANDED 1819 s as a point (1556 s to squash + 263 s squash->done), position 4 of 20 by squash and by flip (FIFO 20/20), filed->LANDED 3405 s with 46.6% pre-SEEN+READY and no FIX recorded

Study date: 2026-12-13
Seat: git47 · Audited row: `t_261213010328a72b52` (SL-GOAL fill2f study row, cycle243 replacements; its payload is `studies/git47-wave243-landing-1212.md`) · This (fill20b) row: `t_261213021052c3d835` (SL-GOAL cycle249 replacements)
Slug: `git47-wave249-landing-1212` · File: `studies/git47-wave249-landing-1212.md` (this file only)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git47-wave249-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red first: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent file ->
`No such file or directory`, exit 2); `git log --all --oneline -- <file>` -> 0 lines;
no `*wave249*` file exists in `studies/`. No other row landed this slug first, so nothing
is stood down and this file is written. This row's brief is readable in full here, so the
brief's "wait for BRIEF-MIRROR" rule for brief-not-readable rows is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20b brief (cycle249 replacements); burst_lander
  landed git rows done_at 2026-12-13T02:00:00Z-02:01:02Z, zeroing the twenty allocated
  seats; leader probes 2026-12-13T02:04:48Z and 2026-12-13T02:07:27Z each OPEN=0,
  identical zero-set; scoped landed >=1098 (cycle249); git47 SEEN+READY 01:29:54Z,
  done 02:00:13Z in this sweep. This worktree branch is
  `burst/t_261213021052c3d835` at HEAD `5134f49200b3c7dba49794e5ae25cb9c43a658cf`,
  committer 2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z (tier M).
- Repo freeze (tier M): HEAD `5134f49` (above); the audited squash `bf48b38` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:19:22Z (`date -u`, read this session before
  the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored and `notes_of` drops `at`,
`burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC) or stdlib-`datetime`
arithmetic from named instants. **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run), so this
5-part note ships inside the row's only file, as in
`studies/git47-wave243-landing-1212.md:37-70`.

- ASKS: audit git47's just-landed fill2f row `t_261213010328a72b52` (the wave243 study
  payload; brief: SEEN+READY 2026-12-13T01:29:54Z, done 02:00:13Z): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX rounds, its place in the
  twenty-seat tranche-2 drain, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`studies/git47-wave230-landing-1212.md` ->
  `studies/git47-wave243-landing-1212.md`, the vehicle the audited row landed -> this
  file) plus the wave247 cohort method of `studies/git33-wave247-landing-1212.md` and
  `studies/git35-wave247-landing-1212.md`, instead of rebuilding them. What is new here:
  (a) the whole twenty-row squash cluster is measurable in this clone
  (01:55:24Z-01:57:47Z), so squash order vs flip order and the squash->done lag band are
  measured for the cohort, not relayed; (b) READY->LANDED here is 1819 s — outside the
  684-790 s band the wave243 audit recorded for the three newest point-valued audits of
  its day — and its split shows why (READY->squash 1556 s is 85.5% of the leg; the flip
  lag 263 s is ordinary); (c) the wave243 rank-1 ask (relay the claim second) re-checked:
  still absent on this allocation line, second consecutive git47 generation.
- DATA: (a) brief clocks (B): audited row SEEN+READY 01:29:54Z, done 02:00:13Z; the
  other nineteen allocations' done seconds (02:00:00Z-02:01:02Z sweep) and, for
  seventeen of them, SEEN+READY seconds (01:28:55Z-01:39:39Z); leader probes
  02:04:48Z/02:07:27Z OPEN=0; scoped landed >=1098 cycle249; (b) measured in this clone
  (M): squash `bf48b38cd6827f44e58eba25444afaf51af261c5` (parent `b983563fd849`,
  author == committer 2026-12-12T20:55:50-05:00 = 2026-12-13T01:55:50Z, 1 file +224,
  subject names the audited row), vehicle blob `e91a02b106f0` at the squash == blob at
  HEAD, ancestor exit 0, exactly 1 `--all` commit names the row, builder sha
  `cat-file` fatal, no ref for the audited row in local or remote refs; cohort squashes
  replayed the same way for all twenty rows; (c) code form (M):
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `notes_of` at
  `burst/supervisor.py:102-106` dropping `at`.
- PLAN: (1) stand-down check + brief CHECK red first (done, above); (2) evidence table
  with a tier per cell; (3) replay the audited squash (resolve, parent, ancestor, stat,
  blob equality, single-commit negative for FIX); (4) chain arithmetic on disjoint legs
  only, READY->LANDED decomposed at the squash; (5) twenty-seat cohort table (brief
  READY/done pairs + git squash instants), FIFO and span tests recomputed; (6) refill
  leg priced against the probe pair; (7) >=5 dated sources; (8) ranked lessons;
  (9) CHECK, freshness, suite measured by the checker sub-agent and re-run here;
  (10) commit only this file.
- DONE-10/10: committed diff lists only this studies file; evidence table carries the
  row id, timestamps and the LANDED squash sha with freeze times stated; >=5 dated
  sources inside their classes; ranked conclusion with a named first step; brief
  CHECK >=5 on the committed file; suite green; READY block names branch + sha +
  CHECK output.

## Question

For git47's fill2f row `t_261213010328a72b52` that flipped done at 2026-12-13T02:00:13Z
(squash `bf48b38` at 01:55:50Z, SEEN+READY relayed fused at 01:29:54Z), what does its
note chain prove, what is the READY->LANDED latency as a point or a band, was it
first-try or FIX rounds, where did it sit in the twenty-seat tranche-2 drain, and what
should the fleet do first so the next row's largest leg is auditable?

Answer in its own terms: READY->LANDED is a point, **1819 s = 1556 s (READY->squash,
B+M) + 263 s (squash->done, M+B)**, closing exactly. The one rule that decides what
matters here is to split every leg at its own named clock and never pool queue wait into
seat speed: 85.5% of this row's READY->LANDED sat in READY->squash waiting for the
tranche-2 lander cluster (all twenty squashes 01:55:24Z-01:57:47Z), while the flip leg
(263 s) sits inside the cohort band 195-276 s. And the pre-SEEN+READY leg (1586 s,
46.6% of filed->LANDED) still cannot split claim-wait from seat work, because this
brief — like the wave243 brief before it — relays no claim second for git47. That
missing relay is rank 1 below.

## Evidence table (clock and tier named on every time)

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | This file; slug `studies/git47-wave249-landing-1212.md` | ABSENT before writing; `git log --all -- <file>` = 0 lines | M | no stand-down; this row is the first to write this slug | — |
| E2 | Audited row `t_261213010328a72b52` filed | 2026-12-13T01:03:28Z (row-id digits `261213010328`) | D | the filing clock the age legs are measured from | when any seat claimed the row (claim instant NIC) |
| E3 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | no seconds relayed for git47 on this allocation line (brief relays only SEEN+READY + done) | B (negative) | the chain entered at SEEN+READY in the relay; no mirror leg is opened for this seat | any hub second for these legs (NIC); the claim/work split of E10 |
| E4 | SEEN (pytest) line, then READY | SEEN+READY fused second 2026-12-13T01:29:54Z (B); push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code); payload interior: wall freeze 01:18:36Z `date -u` before its first edit (P, wave243 file line 26) | M (code) + B (second) + P (interior) | a SEEN preceded READY on the push path at this second; seat work was demonstrably underway by 01:18:36Z, 678 s before the fused second | the SEEN text, its separate second, or pytest start/end (fused relay) |
| E5 | READY at/by/sha | at 01:29:54Z (B); by git47 (seat identity, B); sha: payload READY stanza names branch `burst/t_261213010328a72b52` and first-add sha `019b04125affdb360c04b80c8bdfacbcb01ca012` (P, wave243 file lines 222-224); that object is absent here (`git cat-file -t` fatal; no ref for the row local or remote) | B + P + M | a checked READY existed at that second carrying a resolved builder sha, in full form in the payload (not a deferred placeholder) | the builder commit itself in this clone (E6 is a different object) |
| E6 | Landed squash | `bf48b38cd6827f44e58eba25444afaf51af261c5`, parent `b983563fd84917b06d8d88cc1066af1838df0c1b`, author == committer 2026-12-12T20:55:50-05:00 = 2026-12-13T01:55:50Z, 1 file +224 (`studies/git47-wave243-landing-1212.md`) | M | the landed vehicle, its identity and its commit-made clock; subject names the audited row | the LANDED-recorded instant (E7 is a different clock) |
| E7 | Squash equivalence | blob `e91a02b106f0b3de8c3883022c82f840ab24f6fc` at `bf48b38` == blob at HEAD `5134f49`; ancestor exit 0; exactly 1 commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (E5 object absent) |
| E8 | LANDED note / done_at | sha `bf48b38`, at 2026-12-13T02:00:13Z | M (sha) + B (at) | the flip that zeroed git47 in the tranche-2 sweep; squash->done = 263 s | hub seconds beyond the relayed `done_at` |
| E9 | READY->LANDED | READY 01:29:54Z -> LANDED 02:00:13Z = **1819 s** (30m19s) = 1556 s READY->squash (85.5%) + 263 s squash->done (14.5%) | B + M | a point value on two named clocks, closing exactly (1556 + 263 = 1819) | the split of the 1556 s into queue wait vs lander pass time (NIC) |
| E10 | Age total | filed -> LANDED = 3405 s (56m45s); filed->SEEN+READY 1586 s = 46.6%; interior P anchor: filing -> payload wall freeze 01:18:36Z = 908 s | D + B + P | where the row's life went at relay granularity; work underway at least 678 s before SEEN+READY | claim-wait vs seat work inside the 1586 s (NIC, E3) |
| E11 | Cohort position | done position 4 of 20 and squash position 4 of 20 (E-table below); READY->done 1819 s is 14th-shortest of the 17 rows carrying both brief clocks (median 1780 s, min 1276 s git44, max 1865 s git29) | B + M + D | git47 sat early in the drain on every order; its latency is cohort arithmetic (F2), not a seat reading | seat effort (position is queue order) |
| E12 | First-try / FIX | exactly 1 squash names the row (M); this brief relays no FIX for git47 | M + B | bounded negative: no FIX recorded after READY stood at flip time | a hub FIX note with no git trace |
| E13 | Zeroing probes + refill | LANDED+275 s (02:04:48Z) and LANDED+434 s (02:07:27Z), OPEN=0 each, 159 s apart (B); this row filed 2026-12-13T02:10:52Z (D) = 639 s after git47's flip, 590 s after the cohort's last flip (git3, 02:01:02Z), 205 s after probe 2 | B + D | the seat stayed zeroed across the probe pair; the refill (this row) trailed probe 2 by 205 s | the trigger instant inside the probe->filing interval |

## Chain arithmetic (D, computed 2026-12-13 with stdlib `datetime`) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E2, D) -> SEEN+READY (E4, B) | **1586** (26m26s) | 46.6% |
| SEEN+READY (E4, B) -> squash (E6, M) | **1556** (25m56s) | 45.7% |
| Squash (E6, M) -> LANDED (E8, B) | **263** (4m23s) | 7.7% |
| READY -> LANDED (total) | **1819** (30m19s) | 53.4% |
| Filed -> LANDED (total) | **3405** (56m45s) | 100% |

The identity closes exactly (1556 + 263 = 1819), so READY->LANDED is a measured point
on two named clocks, not a band. The 1586 s pre-SEEN+READY block is queue-wait + claim
+ work + pytest undifferentiated at relay granularity: the payload's own wall freeze
(P, 908 s after filing) proves work was underway inside it, but no claim second is
relayed, so that split is NIC and is never guessed here.

## Cohort: the twenty tranche-2 seats (done order; READY/done tier B, squash tier M)

All twenty squashes and flips replayed this run (`git log --all --grep=<row id>` per
row, stdlib `datetime` recompute). READY->done is computable only for the 17 rows whose
allocation lines relay a SEEN+READY second; git3/git6/git7 relay done_at only.

| Pos (done order) | Seat | SEEN+READY (B) | Squash (M) | Done (B) | READY->squash s | Squash->done s | READY->done s |
|---:|---|---|---|---|---:|---:|---:|
| 1 | git29 | 01:28:55 | 01:55:24 | 02:00:00 | 1589 | 276 | 1865 |
| 2 | git40 | 01:28:58 | 01:55:27 | 02:00:02 | 1589 | 275 | 1864 |
| 3 | git32 | 01:29:39 | 01:55:46 | 02:00:11 | 1567 | 265 | 1832 |
| 4 | **git47** | **01:29:54** | **01:55:50** | **02:00:13** | **1556** | **263** | **1819** |
| 5 | git41 | 01:30:09 | 01:55:54 | 02:00:19 | 1545 | 265 | 1810 |
| 6 | git43 | 01:30:19 | 01:55:58 | 02:00:22 | 1539 | 264 | 1803 |
| 7 | git50 | 01:30:35 | 01:56:13 | 02:00:27 | 1538 | 254 | 1792 |
| 8 | git39 | 01:30:53 | 01:56:30 | 02:00:33 | 1537 | 243 | 1780 |
| 9 | git31 | 01:30:57 | 01:56:34 | 02:00:35 | 1537 | 241 | 1778 |
| 10 | git36 | 01:30:57 | 01:56:49 | 02:00:38 | 1552 | 229 | 1781 |
| 11 | git45 | 01:31:07 | 01:57:06 | 02:00:40 | 1559 | 214 | 1773 |
| 12 | git46 | 01:31:07 | 01:57:11 | 02:00:43 | 1564 | 212 | 1776 |
| 13 | git34 | 01:31:30 | 01:57:16 | 02:00:45 | 1546 | 209 | 1755 |
| 14 | git37 | 01:31:53 | 01:57:21 | 02:00:48 | 1528 | 207 | 1735 |
| 15 | git48 | 01:32:24 | 01:57:24 | 02:00:51 | 1500 | 207 | 1707 |
| 16 | git38 | 01:32:36 | 01:57:28 | 02:00:53 | 1492 | 205 | 1697 |
| 17 | git44 | 01:39:39 | 01:57:32 | 02:00:55 | 1073 | 203 | 1276 |
| 18 | git6 | — (not relayed) | 01:57:36 | 02:00:58 | — | 202 | — |
| 19 | git7 | — (not relayed) | 01:57:43 | 02:01:00 | — | 197 | — |
| 20 | git3 | — (not relayed) | 01:57:47 | 02:01:02 | — | 195 | — |

Derived cohort numbers (all recomputed this run): squash span **143 s**
(01:55:24Z-01:57:47Z); done span **62 s** (02:00:00Z-02:01:02Z); squash order ==
done order **20/20**; READY order == done order **17/17** among the rows carrying both
brief clocks (READY span 644 s, 01:28:55Z-01:39:39Z, collapses to a 55 s done span on
that subset — span difference **-589 s**); squash->done lags band **195-276 s**, median
**221.5 s** (git47: 263 s, 4th longest of the band — early rows carry the longest flips
because the lander flips in squash order); READY->done (17 rows): min 1276 s (git44,
whose READY second is relayed 483 s after the next-latest READY — an outlier relayed
second, quoted here as relayed, never smoothed), median **1780 s**, mean 1755.5 s,
max 1865 s (git29); git47's 1819 s is 14th-shortest of 17. READY->squash for the
sixteen non-outlier relayed rows bands 1492-1589 s: that leg is the wait for the
01:55:24Z lander cluster opening, measured per row, not seat work.

## Findings

**F1 — READY->LANDED broke out of the old band, and the split shows it is queue wait,
not a slower flip.** The wave243 audit recorded READY->LANDED 684-790 s across its
three point-valued comparisons (git1 wave237 790 s, git38 wave238 684 s, its own
audited row 786 s). This row reads 1819 s (cohort median 1780 s), but decomposed it is
1556 s READY->squash + 263 s squash->done, and the flip leg sits inside the cohort
band (195-276 s, median 221.5 s — the same near-constant the wave247 cohort measured
at 221 s median, `studies/git33-wave247-landing-1212.md` E10). What changed between
waves is when the lander cluster opened relative to READY, not how it flipped. Quoting
1819 s as this seat's landing speed would misread a queue position as a seat property;
quote the split legs (S8).

**F2 — The drain is exact FIFO on both orders.** Squash order == done order at 20/20
positions and READY order == done order at 17/17 relayed positions, with the 644 s
READY span collapsing to a 55 s done span (subset span difference -589 s). Git47 is
position 4 by READY, by squash and by flip, and its READY->done falls mechanically
with position (1865 s at position 1 down to 1697 s at position 16, the git44 relayed
outlier aside). Position in this table is queue arithmetic, never an effort signal —
the same conclusion the wave247 cohort reached at 19/21 with one tie exception;
this wave has no exception and no tie in either order.

**F3 — The largest unsplit leg is again the pre-SEEN one, and the wave243 rank-1 ask
is still unadopted on this line.** Filed->SEEN+READY is 1586 s (46.6% of the row's
life); the payload proves work was underway by 01:18:36Z (908 s after filing, P), yet
no claim/BURST second is relayed for git47 in either the wave243 brief (its own E2/E3
record: pre-SEEN 9604 s unsplit) or this fill20b allocation. Two consecutive git47
generations now carry the same NIC block at its head. The cost of the missing field is
one relayed second per row; without it every pre-SEEN share in this relay stays a
narrative, not a measurement.

**F4 — SEEN+READY fused at one second is a relay shape, not a work duration (again).**
The brief relays a single fused second (01:29:54Z) for both notes, and the push path
writes SEEN then READY back-to-back on green (`burst/supervisor.py:537-538`, M). The
payload's wall freeze 678 s earlier proves the verdict was already known when SEEN was
posted. "0 s from SEEN to READY" would be a category error, exactly as the 1 s legs in
the wave237/wave243 audits were graded there.

**F5 — First-try in the bounded sense: no FIX recorded.** Exactly one squash
(`bf48b38`, M) names the audited row, the brief relays SEEN+READY -> LANDED with no
FIX step, and no FIX is named for git47 in cycle249. Per the house definition (no FIX
after READY = first-try land; S8), the honest claim is "no FIX recorded", tier B — a
hub FIX note outside the brief's chain would change it, and none is visible in this
clone. Note also the builder-sha form improved this generation: the payload READY
stanza carries the resolved first-add sha `019b04125aff` (P) instead of a deferred
placeholder, even though that object is absent in this clone (M, E5).

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **G** = moves goal (auditable landings);
**M** = measurability created; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not a repeat of a prior cut's ask. Ties break on **G**.

| Rank | Option | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Relay the claim second (claim/BURST, as other seats' briefs do) on every fill brief, alongside SEEN+READY: it splits the dominant pre-SEEN leg (1586 s here, 46.6%; 9604 s, 92.4%, on the wave243 audited row) into queue-wait vs seat work.** Still absent on this allocation line — the wave243 rank-1 ask re-checked unadopted at this freeze. First executable step: add one field to the fill-brief template — `claim at <HH:MM:SSZ>` from the hub claim note — before the next replacement cycle is briefed. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Quote READY->LANDED only split at the squash (READY->squash + squash->done), never pooled with filed->LANDED and never as a seat-speed number.** Here 1556 + 263 = 1819 s closes exactly; the flip leg bands 195-276 s (median 221.5 s) across all twenty rows while READY->squash is lander-cluster wait. A pooled 1819 s vs the old 684-790 s band reads as regression where the split shows an unchanged flip. | 5 | 4 | 5 | 5 | 3 | **22** |
| 3 | **Read cohort position as queue arithmetic: report READY/squash/done positions and spans (644 s -> 55 s subset, -589 s), never a per-seat latency ranking.** FIFO held 20/20 (squash) and 17/17 (READY) this wave; latency falls mechanically with position. | 4 | 5 | 5 | 4 | 3 | **21** |
| 4 | **Grade first-try only in the bounded form — "no FIX recorded (tier B)" + squash count (M).** This row and its predecessor both carry zero FIX in evidence; bare "first-try" would overclaim a hub-side negative no clone can prove. | 4 | 4 | 5 | 4 | 4 | **21** |
| 5 | **Keep the identical probe pair after every zeroing flip (here LANDED+275 s and +434 s, OPEN=0 each) and price the refill leg from probe 2 (205 s here).** It is the only evidence a seat stayed zeroed — the premise of every fill allocation — and it costs two hub reads. | 4 | 3 | 5 | 5 | 3 | **20** |

**Winner: lesson 1 first — relay the claim second on every fill brief.** First
executable step: on the next replacement-cycle brief, add the hub claim instant
(`claim at ...Z`) next to the SEEN+READY relay this brief already carries, so the
pre-SEEN leg of the next audited row splits into wait vs work instead of arriving as
one 1586 s NIC block — now the second consecutive git47 generation measured that way.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:4-8,73-77`)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | tool: this row's fill20b brief `t_261213021052c3d835` (cycle249): git47 SEEN+READY 01:29:54Z and done 02:00:13Z on 2026-12-13, probes 02:04:48Z/02:07:27Z OPEN=0, scoped landed >=1098, twenty allocation lines | 2026-12-13 | tool (0d) | E3, E4, E8-E11, E13; cohort brief clocks; freezes |
| S2 | tool: squash replay (`git show`/`rev-parse`/`log --grep` per row): `bf48b38` parent `b983563`, stamps 2026-12-13T01:55:50Z, 1 file +224, blob == HEAD blob; all twenty squash instants 01:55:24Z-01:57:47Z; builder sha `cat-file` fatal | 2026-12-13 | tool (0d) | E5-E9, E11, E12; cohort squash column |
| S3 | tool: predecessor vehicle `studies/git47-wave243-landing-1212.md` (the file the audited row landed, squash `bf48b38`) — payload interior wall freeze 01:18:36Z, READY stanza builder sha, and its own audited-row legs (786 s point, 9604 s pre-SEEN block) | 2026-12-13 | tool (0d) | E4, E5, E10; F1, F3, F5; structure |
| S4 | tool: `studies/git33-wave247-landing-1212.md` — cohort median flip lag 221 s measured on twenty-one rows, FIFO form, fused SEEN+READY relay form | 2026-12-13 | tool (0d) | F1, F2; cohort method |
| S5 | tool: `studies/git35-wave247-landing-1212.md` — READY span 198 s collapsing to 61 s done span, span-difference arithmetic, bounded first-try form | 2026-12-12 | tool (1d) | F2; E12 form |
| S6 | tool: `tools/study_freshness_check.py:4-8,73-77` (last touch commit `1a4a4c6`, 2026-12-10) — 60-day tool / 2-year method classes | 2026-12-10 | tool (3d) | age classes; CHECK |
| S7 | method: row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method recorded in `tests/test_fill23_claim_to_land_1210.py` and validated 2026-12-10 | 2026-12-10 | method (2y) | E2, E10, E13 |
| S8 | method: READY-to-LANDED latency discipline — `studies/ready-to-landed-latency-1210.md` (bounds, never a fabricated median; legs split at READY and at the squash) | 2026-12-10 | method (2y) | F1, F5; ranked lesson 2 |

Dated sources inside their class: S1-S8 = 8 dated sources (>= 5 required).

## Risks and open questions

- Hub instants (SEEN+READY fused second, LANDED `done_at`, the +275 s/+434 s probes,
  `>=1098`) are brief-relayed (B), not read from a live board in this run; the squash
  stamp is the only git-side instant. READY->squash (1556 s) therefore crosses B and M
  clocks — named, tiered, and it closes the 1819 s identity exactly.
- The claim instant for the audited row is NIC: filed->SEEN+READY (1586 s) cannot split
  unclaimed-wait from seat work, and no interior stamp (claim, pytest start/end) is
  relayed. The payload wall freeze (P) bounds work-underway, it does not supply the
  claim second.
- Git44's relayed SEEN+READY second (01:39:39Z) sits 483 s after the next-latest
  relayed READY in the cohort and produces the lone 1276 s READY->done; it is quoted
  as relayed (B) in every table here. If that relay second is ever corrected, the
  cohort median (1780 s) barely moves but the READY span (644 s) and span difference
  (-589 s) must be recomputed.
- The builder sha `019b04125aff` (P) is not in this clone (`cat-file` fatal, M):
  whether it survives on a pruned burst branch is unproven here, so builder-side
  history past READY is bounded, not reconstructed.
- "No FIX recorded" is a bounded negative over the brief's chain + one squash (M+B);
  a hub FIX note outside that chain would change F5.
- The pre-existing harness `opencode.json` edit in this worktree predates this row (M,
  `git status` at freeze) and is left unstaged and uncommitted, per fleet precedent.

## FILES

studies/git47-wave249-landing-1212.md (new, this file only)

## CHECK lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave249-landing-1212.md` (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave249-landing-1212.md` must exit 0.
- Scope: `git status --porcelain` shows only this studies file added (plus the pre-existing
  unstaged `opencode.json` edit, excluded and never committed).
- Suite: `python3 -m pytest -q` whole suite green.

## CHECK output (measured, not claimed)

Measured by the checker sub-agent this run, and re-run here before commit:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave249-landing-1212.md` -> **25** at final measurement, exit 0 (>= 5 satisfied; the freshness verbatim line below adds one more date-bearing line over the earlier 24-count measurement).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave249-landing-1212.md` -> exit 0, no STALE line, verbatim: `studies/git47-wave249-landing-1212.md: dated=12 oldest=2026-12-10 reference=2026-12-13`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 208.15s (0:03:28)**, exit 0 (this study adds no code, so the result is the baseline suite).
- Scope: `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, unstaged, excluded) + `?? studies/git47-wave249-landing-1212.md` (this file, the only addition committed).

READY: branch `burst/t_261213021052c3d835`; first-add sha
`7c591e77e74e53594bf8abf269e2aa6fd5af8a33` (1 file, +310; this restating commit is not that
sha's tip).
