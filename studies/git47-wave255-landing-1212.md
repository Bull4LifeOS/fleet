# git47 wave255 landing 1212: own fill15 row t_261213025252467e73 (the wave252 study) — SEEN+READY 2026-12-13T03:11:07Z (B), squash `60cdbf8` 03:26:34Z (M), LANDED 03:31:55Z (B) — READY->LANDED 1248 s as a point (927 s to squash + 321 s squash->done), position 4 of 23 by squash and by flip (FIFO 23/23), filed->LANDED 2343 s with 46.7% pre-SEEN+READY and no FIX recorded

Study date: 2026-12-13
Seat: git47 · Audited row: `t_261213025252467e73` (SL-GOAL study row, fill15, cycle252 replacements; its payload is `studies/git47-wave252-landing-1212.md`) · This (fill23) row: `t_26121303424232a7ee` (SL-GOAL cycle255 replacements)
Slug: `git47-wave255-landing-1212` · File: `studies/git47-wave255-landing-1212.md` (this file only)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git47-wave255-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red first: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent file ->
`No such file or directory`, exit 2); `git log --all --oneline -- <file>` -> 0 lines;
no `*wave255*` file exists in `studies/`. No other row landed this slug first, so nothing
is stood down and this file is written. This row's brief is readable in full here, so the
brief's "wait for BRIEF-MIRROR" rule for brief-not-readable rows is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements); burst_lander
  swept READY rows done_at 2026-12-13T03:31:45Z-03:33:11Z (brief intro window; the
  twenty-three allocation dones below span 03:31:45Z-03:33:04Z, tier B), zeroing the
  twenty-three allocated seats; leader probes 2026-12-13T03:36:21Z and
  2026-12-13T03:39:10Z each OPEN=0, identical zero-set; scoped landed >=1167
  (cycle255); git47 SEEN+READY 03:11:07Z, done 03:31:55Z in this sweep. This worktree
  branch is `burst/t_26121303424232a7ee` at HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de` (tier M).
- Repo freeze (tier M): HEAD `d55de4e` (above); the audited squash `60cdbf8` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:49:33Z (`date -u`, read this session before
  the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored and `notes_of` drops `at`,
`burst/supervisor.py:102-106`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or stdlib-`datetime`
arithmetic from named instants. **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2,
only `study_freshness_check.py` in `tools/`), so this 5-part note ships inside the
row's only file, as in `studies/git47-wave252-landing-1212.md:40-44`.

- ASKS: audit git47's just-landed fill15 row `t_261213025252467e73` (the wave252 study
  payload; brief: SEEN+READY 2026-12-13T03:11:07Z, done 03:31:55Z): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX rounds, its place in the
  twenty-three-seat cycle255 drain, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`studies/git47-wave243-landing-1212.md` ->
  `studies/git47-wave249-landing-1212.md` -> `studies/git47-wave252-landing-1212.md`, the
  vehicle the audited row landed -> this file) instead of rebuilding it. What is new here:
  (a) git47's READY->LANDED is 1248 s, back up from wave252's 841 s, and the split shows
  why — READY->squash 927 s is 74.3% lander-cluster wait (cluster opened 03:25:37Z),
  while the flip leg (321 s for git47) now sits in a cohort band that widened again to
  231-368 s, median 268 s (wave252 measured 172-195 s, median 173 s; wave249 195-276 s,
  median 221.5 s — the band must be re-measured each wave, never carried forward);
  (b) the twenty-three-row squash cluster is measurable in this clone (03:25:37Z-
  03:29:13Z), so squash order vs flip order is measured 23/23, not relayed;
  (c) the wave243/wave249/wave252 rank-1 ask (relay the claim second) re-checked: still
  absent on this allocation line, fourth consecutive git47 generation;
  (d) two relay anomalies in this cohort are handled by name: git32's relayed READY
  second (02:27:17Z) predates its row's filing decode by 1515 s and is excluded from
  READY statistics, and git6's allocation line relays no SEEN+READY second at all.
- DATA: (a) brief clocks (B): audited row SEEN+READY 03:11:07Z, done 03:31:55Z; the
  other twenty-two allocations' done seconds (03:31:45Z-03:33:04Z allocation span) and
  SEEN+READY seconds (03:10:24Z-03:12:49Z for twenty-one; git32's relayed second and
  git6's missing second quoted in §Cohort); leader probes 03:36:21Z/03:39:10Z OPEN=0;
  scoped landed >=1167 cycle255; (b) measured in this clone (M): squash
  `60cdbf811bc9afd502554cad374e2efc02fad2d3` (parent `637148c91854001e40069aa61ba4368259db7ee4`,
  author == committer 2026-12-12T22:26:34-05:00 = 2026-12-13T03:26:34Z, 1 file +334,
  subject names the audited row), vehicle blob `3e05e8c208b4e83df80c4f4d7d704c6bd33f350d`
  at the squash == blob at HEAD, ancestor exit 0, exactly 1 `--all` commit names the row,
  builder sha `cat-file` fatal, no ref needed for the audited row; cohort squashes
  replayed the same way for all twenty-three rows; (c) code form (M):
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `notes_of` at
  `burst/supervisor.py:102-106` dropping `at`.
- PLAN: (1) stand-down check + brief CHECK red first (done, above); (2) evidence table
  with a tier per cell; (3) replay the audited squash (resolve, parent, ancestor, stat,
  blob equality, single-commit negative for FIX); (4) chain arithmetic on disjoint legs
  only, READY->LANDED decomposed at the squash; (5) twenty-three-seat cohort table
  (brief READY/done pairs + git squash instants), FIFO and span tests recomputed, the
  git32 pre-filing relay second and git6's absent relay second named and excluded from
  READY statistics only; (6) refill leg priced against the probe pair; (7) >=5 dated
  sources; (8) ranked lessons; (9) CHECK, freshness, suite measured by the checker
  sub-agent and re-run here; (10) commit only this file.
- DONE-10/10: committed diff lists only this studies file; evidence table carries the
  row id, timestamps and the LANDED squash sha with freeze times stated; >=5 dated
  sources inside their classes; ranked conclusion with a named first step; brief
  CHECK >=5 on the committed file; suite green; READY block names branch + sha +
  CHECK output.

## Question

For git47's fill15 row `t_261213025252467e73` that flipped done at 2026-12-13T03:31:55Z
(squash `60cdbf8` at 03:26:34Z, SEEN+READY relayed fused at 03:11:07Z), what does its
note chain prove, what is the READY->LANDED latency as a point or a band, was it
first-try or FIX rounds, where did it sit in the twenty-three-seat cycle255 drain, and
what should the fleet do first so the next row's largest leg is auditable?

Answer in its own terms: READY->LANDED is a point, **1248 s = 927 s (READY->squash,
B+M) + 321 s (squash->done, M+B)**, closing exactly. The one rule that decides what
matters here is to split every leg at its own named clock and never pool queue wait into
seat speed: 74.3% of this row's READY->LANDED sat in READY->squash waiting for the
03:25:37Z lander cluster to open, while the flip leg (321 s) sits inside a cohort band
that has widened again to 231-368 s, median 268 s (wave252 measured 172-195 s, median
173 s — the band must be re-measured each wave, never carried forward). And the
pre-SEEN+READY leg (1095 s, 46.7% of filed->LANDED) still cannot split claim-wait from
seat work, because this brief — like the wave243, wave249 and wave252 briefs before it —
relays no claim second for git47. That missing relay, now unadopted for a fourth
consecutive git47 generation, is rank 1 below.

## Evidence table (clock and tier named on every time)

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | This file; slug `studies/git47-wave255-landing-1212.md` | ABSENT before writing; `git log --all -- <file>` = 0 lines | M | no stand-down; this row is the first to write this slug | — |
| E2 | Audited row `t_261213025252467e73` filed | 2026-12-13T02:52:52Z (row-id digits `261213025252`) | D | the filing clock the age legs are measured from | when any seat claimed the row (claim instant NIC) |
| E3 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | no seconds relayed for git47 on this allocation line (brief relays only SEEN+READY + done) | B (negative) | the chain entered at SEEN+READY in the relay; no mirror leg is opened for this seat | any hub second for these legs (NIC); the claim/work split of E10 |
| E4 | SEEN (pytest) line, then READY | SEEN+READY fused second 2026-12-13T03:11:07Z (B); push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code); payload interior: wall freeze 03:04:15Z `date -u` before its first edit (P, wave252 file line 27) | M (code) + B (second) + P (interior) | a SEEN preceded READY on the push path at this second; seat work was demonstrably underway by 03:04:15Z, 412 s before the fused second | the SEEN text, its separate second, or pytest start/end (fused relay) |
| E5 | READY at/by/sha | at 03:11:07Z (B); by git47 (seat identity, B); sha: payload READY stanza names branch `burst/t_261213025252467e73` and first-add sha `6b57625f1dde14033cc5582b3a1eb7ea227b7363` (P, wave252 file lines 332-334); that object is absent here (`git cat-file -t` fatal, exit 128) | B + P + M | a checked READY existed at that second carrying a resolved builder sha, in full form in the payload (not a deferred placeholder) | the builder commit itself in this clone (E6 is a different object) |
| E6 | Landed squash | `60cdbf811bc9afd502554cad374e2efc02fad2d3`, parent `637148c91854001e40069aa61ba4368259db7ee4`, author == committer 2026-12-12T22:26:34-05:00 = 2026-12-13T03:26:34Z, 1 file +334 (`studies/git47-wave252-landing-1212.md`) | M | the landed vehicle, its identity and its commit-made clock; subject names the audited row | the LANDED-recorded instant (E7 is a different clock) |
| E7 | Squash equivalence | blob `3e05e8c208b4e83df80c4f4d7d704c6bd33f350d` at `60cdbf8` == blob at HEAD `d55de4e`; ancestor exit 0; exactly 1 commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (E5 object absent) |
| E8 | LANDED note / done_at | sha `60cdbf8`, at 2026-12-13T03:31:55Z | M (sha) + B (at) | the flip that zeroed git47 in the cycle255 sweep; squash->done = 321 s | hub seconds beyond the relayed `done_at` |
| E9 | READY->LANDED | READY 03:11:07Z -> LANDED 03:31:55Z = **1248 s** (20m48s) = 927 s READY->squash (74.3%) + 321 s squash->done (25.7%) | B + M | a point value on two named clocks, closing exactly (927 + 321 = 1248) | the split of the 927 s into queue wait vs lander pass time (NIC) |
| E10 | Age total | filed -> LANDED = 2343 s (39m03s); filed->SEEN+READY 1095 s = 46.7%; interior P anchor: filing -> payload wall freeze 03:04:15Z = 683 s | D + B + P | where the row's life went at relay granularity; work underway at least 412 s before SEEN+READY | claim-wait vs seat work inside the 1095 s (NIC, E3) |
| E11 | Cohort position | done position 4 of 23 and squash position 4 of 23 (E-table below); READY->done 1248 s is 18th-shortest of the 21 comparable rows (median 1219 s, min 1209 s git20/git16, max 1281 s git17, excl. git32/git6) | B + M + D | git47 sat early-drain on every order; its latency is cohort arithmetic (F2), not a seat reading | seat effort (position is queue order) |
| E12 | First-try / FIX | exactly 1 squash names the row (M); this brief relays no FIX for git47 | M + B | bounded negative: no FIX recorded after READY stood at flip time | a hub FIX note with no git trace |
| E13 | Zeroing probes + refill | git47 LANDED+266 s (03:36:21Z) and LANDED+435 s (03:39:10Z), OPEN=0 each, 169 s apart (B); this row filed 2026-12-13T03:42:42Z (D) = 647 s after git47's flip, 578 s after the cohort's last allocation flip (git46, 03:33:04Z), 212 s after probe 2 | B + D | the seat stayed zeroed across the probe pair; the refill (this row) trailed probe 2 by 212 s | the trigger instant inside the probe->filing interval |

## Chain arithmetic (D, computed 2026-12-13 with stdlib `datetime`) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E2, D) -> SEEN+READY (E4, B) | **1095** (18m15s) | 46.7% |
| SEEN+READY (E4, B) -> squash (E6, M) | **927** (15m27s) | 39.6% |
| Squash (E6, M) -> LANDED (E8, B) | **321** (5m21s) | 13.7% |
| READY -> LANDED (total) | **1248** (20m48s) | 53.3% |
| Filed -> LANDED (total) | **2343** (39m03s) | 100% |

The identity closes exactly (927 + 321 = 1248), so READY->LANDED is a measured point
on two named clocks, not a band. The 1095 s pre-SEEN+READY block is queue-wait + claim
+ work + pytest undifferentiated at relay granularity: the payload's own wall freeze
(P, 683 s after filing) proves work was underway inside it, but no claim second is
relayed, so that split is NIC and is never guessed here.

## Cohort: the twenty-three cycle255 seats (done order; READY/done tier B, squash tier M)

All twenty-three squashes and flips replayed this run (`git log --all --grep=<row id>`
per row, stdlib `datetime` recompute). READY->done is computable for 21 rows; git32's
relayed SEEN+READY second (02:27:17Z, sha `8051b83c575f` in the brief) sits 1515 s
BEFORE its row-id filing decode (02:52:32Z, D), so it cannot be an in-order READY
second for `t_2612130252325b7b8f`; it is quoted below exactly as relayed and excluded
from READY statistics only — its squash->done leg (279 s) is normal and stays in every
other order. Git6's allocation line relays no SEEN+READY second at all (done only), so
git6 is likewise absent from READY statistics while its squash/done legs stay in.

| Pos (done order) | Seat | SEEN+READY (B) | Squash (M) | Done (B) | READY->squash s | Squash->done s | READY->done s |
|---:|---|---|---|---|---:|---:|---:|
| 1 | git17 | 03:10:24 | 03:25:37 | 03:31:45 | 913 | 368 | 1281 |
| 2 | git10 | 03:10:44 | 03:25:54 | 03:31:48 | 910 | 354 | 1264 |
| 3 | git50 | 03:10:49 | 03:26:03 | 03:31:51 | 914 | 348 | 1262 |
| 4 | **git47** | **03:11:07** | **03:26:34** | **03:31:55** | **927** | **321** | **1248** |
| 5 | git33 | 03:11:22 | 03:26:59 | 03:31:59 | 937 | 300 | 1237 |
| 6 | git45 | 03:11:33 | 03:27:23 | 03:32:09 | 950 | 286 | 1236 |
| 7 | git35 | 03:11:37 | 03:27:33 | 03:32:12 | 956 | 279 | 1235 |
| 8 | git12 | 03:11:39 | 03:27:39 | 03:32:16 | 960 | 277 | 1237 |
| 9 | git32 | 02:27:17 * | 03:27:45 | 03:32:24 | — * | 279 | — * |
| 10 | git42 | 03:11:57 | 03:27:52 | 03:32:26 | 955 | 274 | 1229 |
| 11 | git19 | 03:12:10 | 03:27:57 | 03:32:29 | 947 | 272 | 1219 |
| 12 | git29 | 03:12:17 | 03:28:03 | 03:32:31 | 946 | 268 | 1214 |
| 13 | git13 | 03:12:21 | 03:28:07 | 03:32:33 | 946 | 266 | 1212 |
| 14 | git20 | 03:12:26 | 03:28:11 | 03:32:35 | 945 | 264 | 1209 |
| 15 | git16 | 03:12:29 | 03:28:15 | 03:32:38 | 946 | 263 | 1209 |
| 16 | git40 | 03:12:30 | 03:28:17 | 03:32:40 | 947 | 263 | 1210 |
| 17 | git9 | 03:12:32 | 03:28:24 | 03:32:43 | 952 | 259 | 1211 |
| 18 | git6 | — † | 03:28:35 | 03:32:48 | — † | 253 | — † |
| 19 | git27 | 03:12:36 | 03:28:39 | 03:32:51 | 963 | 252 | 1215 |
| 20 | git38 | 03:12:37 | 03:28:50 | 03:32:56 | 973 | 246 | 1219 |
| 21 | git15 | 03:12:41 | 03:28:57 | 03:32:59 | 976 | 242 | 1218 |
| 22 | git14 | 03:12:42 | 03:29:07 | 03:33:02 | 985 | 235 | 1220 |
| 23 | git46 | 03:12:49 | 03:29:13 | 03:33:04 | 984 | 231 | 1215 |

\* git32 relayed second predates its filing decode (see above); READY legs for git32
never computed, never smoothed. † git6: no SEEN+READY second relayed on its allocation
line; READY legs never computed. Derived cohort numbers (all recomputed this run):
squash span **216 s** (03:25:37Z-03:29:13Z); done span **79 s** (03:31:45Z-03:33:04Z
allocation span; brief intro window 03:31:45Z-03:33:11Z quoted in §Freeze times);
squash order == done order **23/23**; READY order == done order **21/21** among the
comparable rows (READY span 145 s, 03:10:24Z-03:12:49Z, collapses to the same 79 s
done span on that subset — span difference **-66 s**); squash->done lags band
**231-368 s**, median **268 s** (git47: 321 s — the band has widened again from
wave252's 172-195 s / median 173 s and wave249's 195-276 s / median 221.5 s, so the
flip leg must be re-measured every wave, never carried forward); READY->done
(21 comparable rows): min 1209 s (git20/git16), median **1219 s**, mean 1228.6 s,
max 1281 s (git17); git47's 1248 s is 18th-shortest of 21. READY->squash bands
910-985 s (median 947 s): that leg is the wait for the 03:25:37Z lander cluster
opening, measured per row, not seat work.

## Findings

**F1 — READY->LANDED rose to 1248 s, and the split shows the flip leg widened again,
not that the seat slowed down.** Wave252's audited row read 841 s (668 s READY->squash
+ 173 s flip). This row reads 1248 s (927 s + 321 s), but decomposed: the READY->squash
leg is still 74.3% lander-cluster wait (cluster opened 03:25:37Z), while the flip leg
band genuinely widened cohort-wide (231-368 s, median 268 s, vs wave252's 172-195 s,
median 173 s on fifteen rows and wave249's 195-276 s, median 221.5 s on twenty rows;
the wave247 cohort measured a 221 s median flip lag,
`studies/git33-wave247-landing-1212.md` E10). What changed is the lander's flip
cadence/cluster timing, not seat behaviour. Quoting 1248 s (or wave252's 841 s) as
landing speed would misread queue position as a seat property; quote the split legs
and re-measure the flip band each wave (S8).

**F2 — The drain is exact FIFO on both orders, again without exception.** Squash order
== done order at 23/23 positions and READY order == done order at 21/21 comparable
positions, with the 145 s READY span collapsing to a 79 s done span (-66 s). Git47 is
position 4 by squash, by flip and by READY (comparable subset), and its READY->done
sits mid-cohort (1248 s vs median 1219 s on 21 rows) purely because its flip leg
(321 s) is early-drain long while later rows flip faster (median falls with position:
368 s at position 1 down to 231 s at position 23). Position in this table is queue
arithmetic, never an effort signal — wave252 reached the same conclusion at 15/15 and
14/14; this wave repeats it at 23/23 and 21/21 with no tie and no exception in either
order (git32's relay anomaly and git6's absent relay second do not touch squash/done
order).

**F3 — The largest leg is still split between pre-SEEN and pre-squash, and the rank-1
ask is now unadopted for a fourth consecutive git47 generation.** Filed->SEEN+READY is
1095 s (46.7% of the row's life); the payload proves work was underway by 03:04:15Z
(683 s after filing, P), yet no claim/BURST second is relayed for git47 in the wave243
brief (pre-SEEN 9604 s unsplit), the wave249/fill20b brief (1586 s unsplit), the
wave252/fill15 allocation (1151 s unsplit), or this fill23 allocation line (relays
only SEEN+READY + done). Four generations, same NIC block at the head. The cost of
the missing field is one relayed second per row; without it every pre-SEEN share in
this relay stays a narrative, not a measurement.

**F4 — SEEN+READY fused at one second is a relay shape, not a work duration (again).**
The brief relays a single fused second (03:11:07Z) for both notes, and the push path
writes SEEN then READY back-to-back on green (`burst/supervisor.py:537-538`, M). The
payload's wall freeze 412 s earlier proves the verdict was already known when SEEN was
posted. "0 s from SEEN to READY" would be a category error, exactly as the fused legs
in the wave237/wave243/wave249/wave252 audits were graded there.

**F5 — First-try in the bounded sense: no FIX recorded.** Exactly one squash
(`60cdbf8`, M) names the audited row, the brief relays SEEN+READY -> LANDED with no
FIX step, and no FIX is named for git47 in cycle255. Per the house definition (no FIX
after READY = first-try land; S8), the honest claim is "no FIX recorded", tier B — a
hub FIX note outside the brief's chain would change it, and none is visible in this
clone. The payload READY stanza again carries the resolved first-add sha
`6b57625f1dde` (P) in full form, even though that object is absent in this clone
(M, E5).

**F6 — Two relay defects in this cohort, each bounded by name (new).** Git32's
allocation line relays "SEEN+READY 02:27:17Z" which is 1515 s before git32's row-id
filing decode 02:52:32Z (D) and is the identical clock git32 carried in the wave252
cohort table — a carried-over second relayed onto this row, quoted here exactly as
relayed, excluded by name from READY statistics (F2's 21/21), never smoothed. Its
squash->done leg (279 s) is unremarkable, which bounds the anomaly to the relay, not
the landing. Git6's line relays no READY second at all; its READY legs are likewise
absent by name rather than invented. Both defects are brief-template fields, not seat
faults: one pre-filing guard and one required-field check would make both impossible
to relay silently.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **G** = moves goal (auditable landings);
**M** = measurability created; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not a repeat of a prior cut's ask. Totals descend in rank
order; the largest-leg tie-break is not needed this wave.

| Rank | Option | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Relay the claim second (claim/BURST, as other seats' briefs do) on every fill brief, alongside SEEN+READY: it splits the dominant unsplit legs (1095 s pre-SEEN here, 46.7%; 1151 s wave252; 1586 s wave249; 9604 s wave243) into queue-wait vs seat work.** Still absent on this allocation line — the wave243 rank-1 ask re-checked unadopted at this freeze, fourth consecutive git47 generation. First executable step: add one field to the fill-brief template — `claim at <HH:MM:SSZ>` from the hub claim note — before the next replacement cycle is briefed. | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Re-measure the flip-leg band every wave and quote READY->LANDED only split at the squash.** This wave the band widened to 231-368 s (median 268 s; git47 321 s) from wave252's 172-195 s (median 173 s); a carried-forward band would misstate every flip. 927 + 321 = 1248 s closes exactly here; READY->squash remains lander-cluster wait. | 5 | 5 | 5 | 4 | 3 | **22** |
| 3 | **Name and exclude pre-filing relayed READY seconds from READY statistics (git32: relayed 02:27:17Z vs filing decode 02:52:32Z, -1515 s), quoted exactly as relayed, and require a READY second on every allocation line (git6 relays none).** One unsplit anomaly silently poisoning a median or span is worse than a named exclusion; squash/done legs stay in every order. | 4 | 5 | 5 | 4 | 3 | **21** |
| 4 | **Read cohort position as queue arithmetic: report READY/squash/done positions and spans (145 s -> 79 s, -66 s), never a per-seat latency ranking.** FIFO held 23/23 (squash) and 21/21 (READY, comparable) this wave; flip lag falls mechanically with position (368 s -> 231 s). | 4 | 5 | 5 | 3 | 3 | **20** |
| 5 | **Grade first-try only in the bounded form — "no FIX recorded (tier B)" + squash count (M).** This row and its three predecessors all carry zero FIX in evidence; bare "first-try" would overclaim a hub-side negative no clone can prove. | 4 | 4 | 5 | 3 | 3 | **19** |
| 6 | **Keep the identical probe pair after every zeroing flip (here LANDED+266 s and +435 s, OPEN=0 each) and price the refill leg from probe 2 (212 s here).** It is the only evidence a seat stayed zeroed — the premise of every fill allocation — and it costs two hub reads. | 4 | 3 | 5 | 3 | 3 | **18** |

**Winner: lesson 1 — relay the claim second on every fill brief.** First executable
step: on the next replacement-cycle brief, add the hub claim instant (`claim at ...Z`)
next to the SEEN+READY relay this brief already carries, so the pre-SEEN leg of the
next audited row splits into wait vs work instead of arriving as one 1095 s NIC block —
now the fourth consecutive git47 generation measured that way. Lesson 3 is the same
brief-template edit's second field: flag any relayed READY second that precedes its
row's filing decode (and any allocation line relaying none) and exclude it by name
from READY statistics.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:5,30`)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | tool: this row's fill23 brief `t_26121303424232a7ee` (cycle255): git47 SEEN+READY 03:11:07Z and done 03:31:55Z on 2026-12-13, probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167, twenty-three allocation lines (git32 line READY 02:27:17Z sha `8051b83c575f`; git6 line relays done only) | 2026-12-13 | tool (0d) | E3, E4, E8-E11, E13; cohort brief clocks; F6; freezes |
| S2 | tool: squash replay (`git show`/`rev-parse`/`log --grep` per row): `60cdbf8` parent `637148c`, stamps 2026-12-13T03:26:34Z, 1 file +334, blob == HEAD blob; all twenty-three squash instants 03:25:37Z-03:29:13Z; builder sha `cat-file` fatal exit 128 | 2026-12-13 | tool (0d) | E5-E9, E11, E12; cohort squash column |
| S3 | tool: predecessor vehicle `studies/git47-wave252-landing-1212.md` (the file the audited row landed, squash `60cdbf8`) — payload interior wall freeze 03:04:15Z, READY stanza builder sha `6b57625f1dde`, and its own audited-row legs (841 s point = 668 + 173, 1151 s pre-SEEN block, flip band 172-195 s median 173 s) | 2026-12-13 | tool (0d) | E4, E5, E10; F1, F3, F5; structure |
| S4 | tool: `studies/git47-wave249-landing-1212.md` (the file the wave252 row landed, squash `c1b8516`) — 1819 s point = 1556 + 263, 1586 s pre-SEEN block, flip band 195-276 s median 221.5 s | 2026-12-13 | tool (0d) | F1, F3, F5; flip-band series |
| S5 | tool: `studies/git47-wave243-landing-1212.md` — predecessor vehicle (786 s point, 9604 s pre-SEEN block unsplit) | 2026-12-12 | tool (1d) | F3 (fourth-generation claim-second absence) |
| S6 | tool: `studies/git33-wave247-landing-1212.md` — cohort median flip lag 221 s measured on twenty-one rows, FIFO form, fused SEEN+READY relay form | 2026-12-13 | tool (0d) | F1, F2; cohort method |
| S7 | tool: `studies/git35-wave247-landing-1212.md` — READY span collapsing to done span, span-difference arithmetic, bounded first-try form | 2026-12-12 | tool (1d) | F2; E12 form |
| S8 | tool: `tools/study_freshness_check.py:5,30` (last touch commit `1a4a4c6`, 2026-12-10) — 60-day tool limit (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (3d) | age classes; CHECK |
| S9 | method: READY-to-LANDED latency discipline — `studies/ready-to-landed-latency-1210.md` (bounds, never a fabricated median; legs split at READY and at the squash) | 2026-12-10 | method (2y) | F1, F5; ranked lesson 2 |
| S10 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC), method recorded in `tests/test_fill23_claim_to_land_1210.py:147` (last touch commit `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E2, E10, E13; F6 filing decode |

Dated sources inside their class: S1-S10 = 10 dated sources (>= 5 required).

## Risks and open questions

- Hub instants (SEEN+READY fused second, LANDED `done_at`, the +266 s/+435 s probes,
  `>=1167`) are brief-relayed (B), not read from a live board in this run; the squash
  stamp is the only git-side instant. READY->squash (927 s) therefore crosses B and M
  clocks — named, tiered, and it closes the 1248 s identity exactly.
- The claim instant for the audited row is NIC: filed->SEEN+READY (1095 s) cannot split
  unclaimed-wait from seat work, and no interior stamp (claim, pytest start/end) is
  relayed. The payload wall freeze (P) bounds work-underway, it does not supply the
  claim second.
- Git32's relayed SEEN+READY second (02:27:17Z) precedes its filing decode by 1515 s
  (D+B) and matches the clock git32 carried in the wave252 cohort; it is quoted here
  exactly as relayed in every table and excluded from READY statistics by name. Git6's
  line relays no READY second. If the hub relay corrects either, READY order is
  already exact without them (21/21), so only the READY span/median recompute.
- The flip-band widening (median 173 s wave252 -> 268 s wave255) is measured, its
  cause is NIC: lander cadence, cluster size (15 -> 23 rows) and sweep timing all moved
  together, and no table here separates them.
- The brief intro sweep window (03:31:45Z-03:33:11Z) ends 7 s after the last allocation
  done (git46, 03:33:04Z); both are quoted tier B where used and never merged.
- The builder sha `6b57625f1dde` (P) is not in this clone (`cat-file` fatal, M):
  whether it survives on a pruned burst branch is unproven here, so builder-side
  history past READY is bounded, not reconstructed.
- "No FIX recorded" is a bounded negative over the brief's chain + one squash (M+B);
  a hub FIX note outside that chain would change F5.
- The pre-existing harness `opencode.json` edit in this worktree predates this row (M,
  `git status` at freeze) and is left unstaged and uncommitted, per fleet precedent.

## FILES

studies/git47-wave255-landing-1212.md (new, this file only)

## CHECK lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave255-landing-1212.md` (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave255-landing-1212.md` must exit 0.
- Scope: `git status --porcelain` shows only this studies file added (plus the pre-existing
  unstaged `opencode.json` edit, excluded and never committed).
- Suite: `python3 -m pytest -q` whole suite green.

## CHECK output (measured, not claimed)

Measured by the checker sub-agent this run, and re-run here before commit:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave255-landing-1212.md` -> **27** at final measurement, exit 0 (>= 5 satisfied; 26 at the checker sub-agent's measurement, the freshness verbatim line below adds one more date-bearing line).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave255-landing-1212.md` -> exit 0, no STALE line, verbatim: `studies/git47-wave255-landing-1212.md: dated=14 oldest=2026-12-10 reference=2026-12-13`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 100.92s (0:01:40)**, exit 0 (this study adds no code, so the result is the baseline suite).
- Scope: `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, unstaged, excluded) + `?? studies/git47-wave255-landing-1212.md` (this file, the only addition committed).

READY: branch `burst/t_26121303424232a7ee`; first-add sha
`db6a3991c4f39caaa5bc44daef52503a8e69df80` (1 file, +358; this restating commit is not
that sha's tip).
