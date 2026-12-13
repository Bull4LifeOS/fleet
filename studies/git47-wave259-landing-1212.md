# git47 wave259 landing 1212: own fill23 row t_26121303424232a7ee (the wave255 study) — SEEN+READY 2026-12-13T03:55:39Z (B), squash `25ec8af` 04:25:39Z (M), LANDED 04:29:48Z (B) — READY->LANDED 2049 s as a point (1800 s to squash + 249 s squash->done), position 3 of 25 by READY, squash and flip (squash==done 25/25; READY==done 23/25 exact, other two a tied READY second), filed->LANDED 2826 s with 27.5% pre-SEEN+READY and no FIX recorded

Study date: 2026-12-13
Seat: git47 · Audited row: `t_26121303424232a7ee` (SL-GOAL study row, fill23, cycle255 replacements; its payload is `studies/git47-wave255-landing-1212.md`) · This (fill25) row: `t_261213044751b2887c` (SL-GOAL cycle259 replacements)
Slug: `git47-wave259-landing-1212` · File: `studies/git47-wave259-landing-1212.md` (this file only)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git47-wave259-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red first: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent file ->
`No such file or directory`, exit 2); `git log --all --oneline -- <file>` -> 0 lines;
no `*wave259*` file exists in `studies/`. No other row landed this slug first, so nothing
is stood down and this file is written. This row's brief is readable in full here, so the
brief's "wait for BRIEF-MIRROR" rule for brief-not-readable rows is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill25 brief (cycle259 replacements); burst_lander
  swept READY rows done_at 2026-12-13T04:29:42Z-04:30:55Z (brief intro window; the
  twenty-five allocation dones below span exactly the same window, tier B), zeroing the
  twenty-five allocated seats; leader probes 2026-12-13T04:42:03Z and
  2026-12-13T04:44:14Z each OPEN=0, identical zero-set; scoped landed >=1229
  (cycle259); git47 SEEN+READY 03:55:39Z, done 04:29:48Z in this sweep. This worktree
  branch is `burst/t_261213044751b2887c` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` (tier M).
- Repo freeze (tier M): HEAD `aa0879d` (above); the audited squash `25ec8af` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:05:17Z (`date -u`, read this session before
  the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored and `notes_of` drops `at`,
`burst/supervisor.py:102-106` per the wave255 precedent).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or stdlib-`datetime`
arithmetic from named instants. **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2,
only `study_freshness_check.py` in `tools/`), so this 5-part note ships inside the
row's only file, as in `studies/git47-wave255-landing-1212.md:41-45`.

- ASKS: audit git47's just-landed fill23 row `t_26121303424232a7ee` (the wave255 study
  payload; brief: SEEN+READY 2026-12-13T03:55:39Z, done 04:29:48Z): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX rounds, its place in the
  twenty-five-seat cycle259 drain, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave243 -> wave249 -> wave252 -> wave255,
  the vehicle the audited row landed -> this file) instead of rebuilding it. What is new
  here: (a) READY->LANDED is 2049 s, but 1800 s (87.8%) is READY->squash wait for the
  04:25:33Z lander cluster, and the flip leg band narrowed again to 212-249 s
  (median 234 s; wave255 measured 231-368 s median 268 s, wave252 172-195 s median
  173 s — re-measure every wave, never carry forward); (b) the twenty-five-row squash
  cluster is measurable in this clone (04:25:33Z-04:27:23Z UTC), squash order == done
  order 25/25; (c) READY order == done order only 23/25 exact — the sole divergence is
  git41/git49 sharing one READY second (04:10:52Z), a tie, not a FIFO break;
  (d) the claim second is still not relayed on git47's allocation line — fifth
  consecutive git47 generation (wave243, wave249, wave252, wave255, wave259).
- DATA: (a) brief clocks (B): audited row SEEN+READY 03:55:39Z, done 04:29:48Z, READY
  sha `44840c12a075`; the other twenty-four allocations' READY/done pairs
  (READY span 03:55:16Z-04:11:32Z, done span 04:29:42Z-04:30:55Z); leader probes
  04:42:03Z/04:44:14Z OPEN=0; scoped landed >=1229 cycle259; (b) measured in this clone
  (M): squash `25ec8af073b4fdeedc0ba077ebc7ec1af9f735b8` (author == committer
  2026-12-12T23:25:39-05:00 = 2026-12-13T04:25:39Z, 1 file +359, subject names the
  audited row), payload blob `f9832d19...` at the squash == blob at HEAD, ancestor
  exit 0, exactly 1 `--all` commit names the row, both relayed builder-sha prefixes
  `cat-file` fatal; cohort squashes replayed the same way for all twenty-five rows;
  (c) code form (M): `burst/supervisor.py:537-538` SEEN-then-READY writers.
- PLAN: (1) stand-down check + brief CHECK red first (done, above); (2) evidence table
  with a tier per cell, the two builder shas named and never merged; (3) replay the
  audited squash (resolve, ancestor, stat, blob equality, single-commit negative for
  FIX); (4) chain arithmetic on disjoint legs only, READY->LANDED decomposed at the
  squash; (5) twenty-five-seat cohort table (brief READY/done pairs + git squash
  instants), FIFO and span tests recomputed, the git41/git49 READY tie named;
  (6) refill leg priced against the probe pair; (7) >=5 dated sources; (8) ranked
  lessons; (9) CHECK, freshness and suite measured by the checker sub-agent and re-run
  here; (10) commit only this file.
- DONE-10/10: committed diff lists only this studies file; evidence table carries the
  row id, timestamps and the LANDED squash sha with freeze times stated; >=5 dated
  sources inside their classes; ranked conclusion with a named first step; brief
  CHECK >=5 on the committed file; suite green; READY block names branch + sha +
  CHECK output.

## Question

For git47's fill23 row `t_26121303424232a7ee` that flipped done at 2026-12-13T04:29:48Z
(squash `25ec8af` at 04:25:39Z, SEEN+READY relayed fused at 03:55:39Z), what does its
note chain prove, what is the READY->LANDED latency as a point or a band, was it
first-try or FIX rounds, where did it sit in the twenty-five-seat cycle259 drain, and
what should the fleet do first so the next row's largest leg is auditable?

Answer in its own terms: READY->LANDED is a point, **2049 s = 1800 s (READY->squash,
B+M) + 249 s (squash->done, M+B)**, closing exactly. The one rule that decides what
matters here is to split every leg at its own named clock and never pool queue wait into
seat speed: 87.8% of this row's READY->LANDED sat in READY->squash waiting for the
04:25:33Z lander cluster to open, while the flip leg (249 s, joint cohort maximum)
sits in a band that narrowed again to 212-249 s, median 234 s. And the pre-SEEN+READY
leg (777 s, 27.5% of filed->LANDED) still cannot split claim-wait from seat work,
because this brief — like the wave243, wave249, wave252 and wave255 briefs before it —
relays no claim second for git47. That missing relay, now unadopted for a fifth
consecutive git47 generation, is rank 1 below.

## Evidence table (clock and tier named on every time)

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | This file; slug `studies/git47-wave259-landing-1212.md` | ABSENT before writing; `git log --all -- <file>` = 0 lines | M | no stand-down; this row is the first to write this slug | — |
| E2 | Audited row `t_26121303424232a7ee` filed | 2026-12-13T03:42:42Z (row-id digits `261213034242`) | D | the filing clock the age legs are measured from | when any seat claimed the row (claim instant NIC) |
| E3 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | no seconds relayed for git47 on this allocation line (brief relays only SEEN+READY + done) | B (negative) | the chain entered at SEEN+READY in the relay; no mirror leg is opened for this seat | any hub second for these legs (NIC); the claim/work split of E10 |
| E4 | SEEN (pytest) line, then READY | SEEN+READY fused second 2026-12-13T03:55:39Z (B); push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code); payload interior: wall freeze 03:49:33Z `date -u` before its first edit (P, wave255 file line 28) | M (code) + B (second) + P (interior) | a SEEN preceded READY on the push path at this second; seat work was demonstrably underway by 03:49:33Z, 366 s before the fused second | the SEEN text, its separate second, or pytest start/end (fused relay) |
| E5 | READY at/by/sha | at 03:55:39Z (B); by git47 (seat identity, B); sha: brief allocation relays `44840c12a075` (B), payload READY stanza names branch `burst/t_26121303424232a7ee` and first-add sha `db6a3991c4f39caaa5bc44daef52503a8e69df80` noting "this restating commit is not that sha's tip" (P, wave255 file lines 357-358); both prefixes absent here (`git cat-file -t` fatal, exit 128) | B + P + M | a checked READY existed at that second carrying a resolved builder sha; the two named shas are different objects at different chain points (first-add vs relayed tip) and are never merged | either builder commit itself in this clone (E6 is a different object) |
| E6 | Landed squash | `25ec8af073b4fdeedc0ba077ebc7ec1af9f735b8`, parent `bae33271`, author == committer 2026-12-12T23:25:39-05:00 = 2026-12-13T04:25:39Z, 1 file +359 (`studies/git47-wave255-landing-1212.md`) | M | the landed vehicle, its identity and its commit-made clock; subject names the audited row | the LANDED-recorded instant (E7 is a different clock) |
| E7 | Squash equivalence | blob `f9832d19f453f3a7da62b42d69a11a529cf7cbbb` at `25ec8af` == blob at HEAD `aa0879d`; ancestor exit 0; exactly 1 commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (E5 objects absent) |
| E8 | LANDED note / done_at | sha `25ec8af`, at 2026-12-13T04:29:48Z | M (sha) + B (at) | the flip that zeroed git47 in the cycle259 sweep; squash->done = 249 s | hub seconds beyond the relayed `done_at` |
| E9 | READY->LANDED | READY 03:55:39Z -> LANDED 04:29:48Z = **2049 s** (34m09s) = 1800 s READY->squash (87.8%) + 249 s squash->done (12.2%) | B + M | a point value on two named clocks, closing exactly (1800 + 249 = 2049) | the split of the 1800 s into queue wait vs lander pass time (NIC) |
| E10 | Age total | filed -> LANDED = 2826 s (47m06s); filed->SEEN+READY 777 s = 27.5%; interior P anchor: filing -> payload wall freeze 03:49:33Z = 411 s | D + B + P | where the row's life went at relay granularity; work underway at least 366 s before SEEN+READY | claim-wait vs seat work inside the 777 s (NIC, E3) |
| E11 | Cohort position | position 3 of 25 by READY, by squash and by flip (E-table below); READY->done 2049 s is 3rd-longest of 25 (median 1764 s, min 1163 s git39, max 2066 s git27) | B + M + D | git47 sat early-drain on every order; its latency is cohort arithmetic (F1/F2), not a seat reading | seat effort (position is queue order) |
| E12 | First-try / FIX | exactly 1 squash names the row (M); this brief relays no FIX for git47 | M + B | bounded negative: no FIX recorded after READY stood at flip time | a hub FIX note with no git trace |
| E13 | Zeroing probes + refill | git47 LANDED+735 s (04:42:03Z) and LANDED+866 s (04:44:14Z), OPEN=0 each, 131 s apart (B); this row filed 2026-12-13T04:47:51Z (D, digits `261213044751`) = 1083 s after git47's flip, 217 s after probe 2 | B + D | the seat stayed zeroed across the probe pair; the refill (this row) trailed probe 2 by 217 s | the trigger instant inside the probe->filing interval |

## Chain arithmetic (D, computed 2026-12-13 with stdlib `datetime`) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E2, D) -> SEEN+READY (E4, B) | **777** (12m57s) | 27.5% |
| SEEN+READY (E4, B) -> squash (E6, M) | **1800** (30m00s) | 63.7% |
| Squash (E6, M) -> LANDED (E8, B) | **249** (4m09s) | 8.8% |
| READY -> LANDED (total) | **2049** (34m09s) | 72.5% |
| Filed -> LANDED (total) | **2826** (47m06s) | 100% |

The identity closes exactly (1800 + 249 = 2049), so READY->LANDED is a measured point
on two named clocks, not a band. The 777 s pre-SEEN+READY block is queue-wait + claim
+ work + pytest undifferentiated at relay granularity: the payload's own wall freeze
(P, 411 s after filing) proves work was underway inside it, but no claim second is
relayed, so that split is NIC and is never guessed here.

## Cohort: the twenty-five cycle259 seats (done order; READY/done tier B, squash tier M, UTC)

All twenty-five squashes and flips replayed this run (`git log --all --grep=<row id>`
per row, stdlib `datetime` recompute; squash committer stamps read in UTC). READY->done
is computable for all 25 rows. Squash order == done order **25/25**. READY order ==
done order **23/25** exact: the only divergence is positions 21/22, where git49 and
git41 share the identical relayed READY second 04:10:52Z (B), so their relative order
is a tie in the relay, not a FIFO break — both orders quoted exactly as relayed.

| Pos (done order) | Seat | SEEN+READY (B) | Squash (M) | Done (B) | READY->squash s | Squash->done s | READY->done s |
|---:|---|---|---|---|---:|---:|---:|
| 1 | git27 | 03:55:16 | 04:25:33 | 04:29:42 | 1817 | 249 | 2066 |
| 2 | git19 | 03:55:34 | 04:25:36 | 04:29:45 | 1802 | 249 | 2051 |
| 3 | **git47** | **03:55:39** | **04:25:39** | **04:29:48** | **1800** | **249** | **2049** |
| 4 | git32 | 03:55:51 | 04:25:45 | 04:29:52 | 1794 | 247 | 2041 |
| 5 | git12 | 03:56:04 | 04:25:53 | 04:30:00 | 1789 | 247 | 2036 |
| 6 | git20 | 03:56:19 | 04:26:01 | 04:30:07 | 1782 | 246 | 2028 |
| 7 | git46 | 03:56:28 | 04:26:05 | 04:30:11 | 1777 | 246 | 2023 |
| 8 | git33 | 03:56:32 | 04:26:14 | 04:30:14 | 1782 | 240 | 2022 |
| 9 | git38 | 03:56:37 | 04:26:20 | 04:30:16 | 1783 | 236 | 2019 |
| 10 | git35 | 03:57:05 | 04:26:22 | 04:30:19 | 1757 | 237 | 1994 |
| 11 | git40 | 03:57:49 | 04:26:24 | 04:30:21 | 1715 | 237 | 1952 |
| 12 | git15 | 03:59:46 | 04:26:27 | 04:30:23 | 1601 | 236 | 1837 |
| 13 | git13 | 04:01:01 | 04:26:31 | 04:30:25 | 1530 | 234 | 1764 |
| 14 | git45 | 04:01:50 | 04:26:35 | 04:30:28 | 1485 | 233 | 1718 |
| 15 | git14 | 04:01:54 | 04:26:43 | 04:30:31 | 1489 | 228 | 1717 |
| 16 | git44 | 04:08:54 | 04:26:52 | 04:30:33 | 1078 | 221 | 1299 |
| 17 | git11 | 04:09:33 | 04:26:56 | 04:30:35 | 1043 | 219 | 1262 |
| 18 | git36 | 04:09:38 | 04:27:02 | 04:30:38 | 1044 | 216 | 1260 |
| 19 | git18 | 04:10:14 | 04:27:06 | 04:30:40 | 1012 | 214 | 1226 |
| 20 | git22 | 04:10:49 | 04:27:09 | 04:30:42 | 980 | 213 | 1193 |
| 21 | git49 | 04:10:52 * | 04:27:11 | 04:30:45 | 979 | 214 | 1193 |
| 22 | git41 | 04:10:52 * | 04:27:13 | 04:30:47 | 981 | 214 | 1195 |
| 23 | git21 | 04:11:20 | 04:27:16 | 04:30:49 | 956 | 213 | 1169 |
| 24 | git31 | 04:11:24 | 04:27:18 | 04:30:51 | 954 | 213 | 1167 |
| 25 | git39 | 04:11:32 | 04:27:23 | 04:30:55 | 951 | 212 | 1163 |

\* git41 and git49 share the identical relayed READY second 04:10:52Z (B); quoted
exactly as relayed for both, order between them undefined at relay granularity.
Derived cohort numbers (all recomputed this run): squash span **110 s**
(04:25:33Z-04:27:23Z); done span **73 s** (04:29:42Z-04:30:55Z, identical to the brief
intro window); READY span **976 s** (03:55:16Z-04:11:32Z) collapsing to the 73 s done
span (**-903 s**); squash->done band **212-249 s**, median **234 s** (git47: 249 s,
joint maximum with git27/git19 — the band narrowed from wave255's 231-368 s / median
268 s, so it must be re-measured every wave, never carried forward); READY->squash
band 951-1817 s, median 1530 s (that leg is the wait for the 04:25:33Z lander cluster
opening, measured per row, not seat work); READY->done (25 rows): min 1163 s (git39),
median **1764 s**, mean 1657.8 s, max 2066 s (git27); git47's 2049 s is 3rd-longest.

## Findings

**F1 — READY->LANDED reads 2049 s, and 87.8% of it is lander-cluster wait, not seat
speed.** The split is exact: 1800 s READY->squash (the cluster opened 04:25:33Z, 6 s
before git47's squash) + 249 s flip. Git47's READY was 3rd-earliest of 25, so its long
READY->squash leg is queue position arithmetic: READY->squash falls mechanically from
1817 s at position 1 to 951 s at position 25 as READY times approach the cluster-open
instant. Quoting 2049 s (or any cohort READY->done) as landing or seat speed would
misread queue position as a seat property; quote the split legs (S5, S6).

**F2 — The drain is exact FIFO, with one tied READY second handled by name (new).**
Squash order == done order at 25/25 positions. READY order == done order at 23/25
exact positions; positions 21/22 (git49/git41) share the identical relayed READY
second 04:10:52Z, so "READY order" between them is undefined in the relay and their
swap is a tie, never a break. The 976 s READY span collapses to a 73 s done span
(-903 s). Git47 is position 3 by READY, squash and flip alike. Position is queue
arithmetic, never an effort signal — wave255 reached the same conclusion at 23/23 and
21/21 comparable; this wave repeats it at 25/25 and 23/25-plus-one-tie.

**F3 — The largest unsplit leg is now pre-squash cluster wait, but the head block is
still NIC, and the rank-1 ask is unadopted for a fifth consecutive git47 generation.**
Filed->SEEN+READY is 777 s (27.5% of the row's life); the payload proves work was
underway by 03:49:33Z (411 s after filing, P), yet no claim/BURST second is relayed
for git47 in the wave243 brief, the wave249/fill20b brief, the wave252/fill15
allocation, the wave255/fill23 allocation, or this fill25 allocation line. Five
generations, same NIC block at the head. One relayed second per row would split it;
without it the pre-SEEN share stays narrative, not measurement.

**F4 — SEEN+READY fused at one second is a relay shape, not a work duration (again).**
The brief relays a single fused second (03:55:39Z) for both notes, and the push path
writes SEEN then READY back-to-back on green (`burst/supervisor.py:537-538`, M). The
payload's wall freeze 366 s earlier proves the verdict was already known when SEEN was
posted. "0 s from SEEN to READY" would be a category error, exactly as in the
wave237/wave243/wave249/wave252/wave255 audits.

**F5 — First-try in the bounded sense: no FIX recorded.** Exactly one squash
(`25ec8af`, M) names the audited row, the brief relays SEEN+READY -> LANDED with no
FIX step, and no FIX is named for git47 in cycle259. Per the house definition (no FIX
after READY = first-try land; S5), the honest claim is "no FIX recorded", tier B — a
hub FIX note outside the brief's chain would change it, and none is visible in this
clone.

**F6 — Two builder shas are named for this row and neither is in this clone (named,
never merged).** The brief allocation relays READY sha `44840c12a075` (B); the payload
READY stanza (P) names first-add sha `db6a3991c4f3...` and warns its restating commit
is not that sha's tip. Both prefixes fail `git cat-file -t` in this clone (M). The
landed squash `25ec8af` is a third, distinct object (M). Treating any pair as the same
object would fabricate a chain link: first-add, relayed tip and squash are three
named clocks/objects, quoted separately in E5/E6/E8.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **G** = moves goal (auditable landings);
**M** = measurability created; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not a repeat of a prior cut's ask. Totals descend in rank
order; no tie needs the largest-leg break this wave.

| Rank | Option | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Relay the claim second (claim/BURST, as other seats' briefs do) on every fill brief, alongside SEEN+READY: it splits the dominant unsplit head block (777 s pre-SEEN here, 27.5%; 1095 s wave255; 1151 s wave252; 1586 s wave249; 9604 s wave243) into queue-wait vs seat work.** Still absent on this allocation line — fifth consecutive git47 generation. First executable step: add one field to the fill-brief template — `claim at <HH:MM:SSZ>` from the hub claim note — before the next replacement cycle is briefed. | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Quote READY->LANDED only split at the squash, and re-measure the flip-leg band every wave.** This wave: 1800 + 249 = 2049 s closes exactly; flip band 212-249 s (median 234 s; git47 249 s) narrowed from wave255's 231-368 s (median 268 s). A carried-forward band would misstate every flip. | 5 | 5 | 5 | 4 | 3 | **22** |
| 3 | **Grade FIFO with ties named: exact-position count plus the tied pair quoted (git41/git49 both READY 04:10:52Z).** Squash==done held 25/25 this wave; READY==done 23/25 exact + 1 tied pair. Counting a relay tie as a break would invent disorder the relay cannot express. | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Name first-add, relayed-tip and squash shas as three distinct objects (git47: `db6a3991c4f3` P, `44840c12a075` B, `25ec8af` M); never merge or substitute one for another in a chain table.** | 4 | 4 | 5 | 5 | 4 | **22** |
| 5 | **Grade first-try only in the bounded form — "no FIX recorded (tier B)" + squash count (M).** This row and its four predecessors all carry zero FIX in evidence; bare "first-try" would overclaim a hub-side negative no clone can prove. | 4 | 4 | 5 | 3 | 3 | **19** |
| 6 | **Keep the identical probe pair after every zeroing flip (here LANDED+735 s and +866 s, OPEN=0 each) and price the refill leg from probe 2 (217 s here).** It is the only evidence a seat stayed zeroed — the premise of every fill allocation — and it costs two hub reads. | 4 | 3 | 5 | 3 | 3 | **18** |

**Winner: lesson 1 — relay the claim second on every fill brief.** First executable
step: on the next replacement-cycle brief, add the hub claim instant (`claim at ...Z`)
next to the SEEN+READY relay this brief already carries, so the pre-SEEN leg of the
next audited row splits into wait vs work instead of arriving as one 777 s NIC block —
now the fifth consecutive git47 generation measured that way. Lessons 3 and 4 are the
same brief-template discipline applied to seconds and shas: quote ties and distinct
objects by name instead of smoothing them into a single invented order or identity.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:5,30`)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | tool: this row's fill25 brief `t_261213044751b2887c` (cycle259): git47 SEEN+READY 03:55:39Z, READY sha `44840c12a075`, done 04:29:48Z on 2026-12-13, probes 04:42:03Z/04:44:14Z OPEN=0, scoped landed >=1229, twenty-five allocation lines (git41/git49 both READY 04:10:52Z) | 2026-12-13 | tool (0d) | E3, E4, E5, E8-E11, E13; cohort brief clocks; F6; freezes |
| S2 | tool: squash replay (`git show`/`rev-parse`/`log --grep` per row, measured this run): `25ec8af` parent `bae33271`, stamps 2026-12-13T04:25:39Z, 1 file +359, blob == HEAD blob; all twenty-five squash instants 04:25:33Z-04:27:23Z; both builder-sha prefixes `cat-file` fatal exit 128 | 2026-12-13 | tool (0d) | E5-E9, E11, E12; cohort squash column |
| S3 | tool: predecessor vehicle `studies/git47-wave255-landing-1212.md` (the file the audited row landed, squash `25ec8af`) — payload interior wall freeze 03:49:33Z, READY stanza first-add sha `db6a3991c4f3`, and its own audited-row legs (1248 s point = 927 + 321, 1095 s pre-SEEN block, flip band 231-368 s median 268 s) | 2026-12-13 | tool (0d) | E4, E5, E10; F1, F3, F5; structure |
| S4 | tool: `studies/git47-wave252-landing-1212.md` (the file the wave255 row landed, squash `60cdbf8`) — 841 s point = 668 + 173, 1151 s pre-SEEN block, flip band 172-195 s median 173 s | 2026-12-13 | tool (0d) | F1, F3, F5; flip-band series |
| S5 | method: READY-to-LANDED latency discipline — `studies/ready-to-landed-latency-1210.md` (bounds, never a fabricated median; legs split at READY and at the squash) | 2026-12-10 | method (2y) | F1, F5; ranked lesson 2 |
| S6 | tool: `studies/lander-wave-batching-1210.md` — lander wave batching/cluster form (cluster-open instant, drain spans) | 2026-12-11 | tool (2d) | F1, F2; cluster arithmetic |
| S7 | tool: `tools/study_freshness_check.py:5,30` (last touch commit `1a4a4c6`, 2026-12-10) — 60-day tool limit (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (3d) | age classes; CHECK |
| S8 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC), method recorded in `tests/test_fill23_claim_to_land_1210.py:147` (last touch commit `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E2, E10, E13; filing decode |

Dated sources inside their class: S1-S8 = 8 dated sources (>= 5 required).

## Risks and open questions

- Hub instants (SEEN+READY fused second, LANDED `done_at`, the +735 s/+866 s probes,
  `>=1229`) are brief-relayed (B), not read from a live board in this run; the squash
  stamp is the only git-side instant. READY->squash (1800 s) therefore crosses B and M
  clocks — named, tiered, and it closes the 2049 s identity exactly.
- The claim instant for the audited row is NIC: filed->SEEN+READY (777 s) cannot split
  unclaimed-wait from seat work, and no interior stamp (claim, pytest start/end) is
  relayed. The payload wall freeze (P) bounds work-underway, it does not supply the
  claim second.
- The git41/git49 READY tie (both 04:10:52Z, B) bounds READY-order grading at relay
  granularity: if the hub relay corrects either second, READY order is already exact
  without them (squash==done 25/25 is M), so only the READY position count recomputes.
- The flip-band narrowing (median 268 s wave255 -> 234 s wave259) is measured, its
  cause is NIC: lander cadence, cluster size (23 -> 25 rows) and sweep timing all
  moved together, and no table here separates them.
- Neither builder sha (`44840c12a075` B, `db6a3991c4f3` P) is in this clone
  (`cat-file` fatal, M): whether either survives on a pruned burst branch is unproven
  here, so builder-side history past READY is bounded, not reconstructed.
- "No FIX recorded" is a bounded negative over the brief's chain + one squash (M+B);
  a hub FIX note outside that chain would change F5.
- The pre-existing harness `opencode.json` edit in this worktree predates this row (M,
  `git status` at freeze) and is left unstaged and uncommitted, per fleet precedent.

## FILES

studies/git47-wave259-landing-1212.md (new, this file only)

## CHECK lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave259-landing-1212.md` (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave259-landing-1212.md` must exit 0.
- Scope: `git status --porcelain` shows only this studies file added (plus the pre-existing
  unstaged `opencode.json` edit, excluded and never committed).
- Suite: `python3 -m pytest -q` whole suite green.

## CHECK output (measured, not claimed)

Measured by the checker sub-agent this run, and re-run here before commit:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave259-landing-1212.md` -> **25** at final measurement (24 at the checker sub-agent's measurement; the freshness verbatim line below adds one more date-bearing line), exit 0 (>= 5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave259-landing-1212.md` -> exit 0, no STALE line, verbatim: `studies/git47-wave259-landing-1212.md: dated=12 oldest=2026-12-10 reference=2026-12-13`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 188.19s (0:03:08)**, exit 0 (this study adds no code, so the result is the baseline suite).
- Scope: `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, unstaged, excluded) + `?? studies/git47-wave259-landing-1212.md` (this file, the only addition committed).

READY: branch `burst/t_261213044751b2887c`; first-add sha
`d00726824b65d011959ebb22c42e66e85d6a737a` (1 file, +326; this restating commit is not
that sha's tip).
