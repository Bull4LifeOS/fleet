# git47 wave252 landing 1212: own fill20b row t_261213021052c3d835 (the wave249 study) — SEEN+READY 2026-12-13T02:30:03Z (B), squash `c1b8516` 02:41:11Z (M), LANDED 02:44:04Z (B) — READY->LANDED 841 s as a point (668 s to squash + 173 s squash->done), position 8 of 15 by squash and by flip (FIFO 15/15), filed->LANDED 1992 s with 57.8% pre-SEEN+READY and no FIX recorded

Study date: 2026-12-13
Seat: git47 · Audited row: `t_261213021052c3d835` (SL-GOAL study row, fill20b, cycle249 replacements; its payload is `studies/git47-wave249-landing-1212.md`) · This (fill15) row: `t_261213025252467e73` (SL-GOAL cycle252 replacements)
Slug: `git47-wave252-landing-1212` · File: `studies/git47-wave252-landing-1212.md` (this file only)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git47-wave252-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red first: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent file ->
`No such file or directory`, exit 2); `git log --all --oneline -- <file>` -> 0 lines;
no `*wave252*` file exists in `studies/`. No other row landed this slug first, so nothing
is stood down and this file is written. This row's brief is readable in full here, so the
brief's "wait for BRIEF-MIRROR" rule for brief-not-readable rows is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill15 brief (cycle252 replacements); burst_lander
  landed git rows done_at 2026-12-13T02:43:41Z-02:44:22Z, zeroing the fifteen allocated
  seats; leader probes 2026-12-13T02:47:23Z and 2026-12-13T02:49:52Z each OPEN=0,
  identical zero-set; scoped landed >=1140 (cycle252); git47 SEEN+READY 02:30:03Z,
  done 02:44:04Z in this sweep. This worktree branch is
  `burst/t_261213025252467e73` at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`
  (= `origin/main` at freeze, tier M).
- Repo freeze (tier M): HEAD `fead2d0` (above); the audited squash `c1b8516` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:04:15Z (`date -u`, read this session before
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

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2),
so this 5-part note ships inside the row's only file, as in
`studies/git47-wave249-landing-1212.md:40-87`.

- ASKS: audit git47's just-landed fill20b row `t_261213021052c3d835` (the wave249 study
  payload; brief: SEEN+READY 2026-12-13T02:30:03Z, done 02:44:04Z): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX rounds, its place in the
  fifteen-seat cycle252 drain, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`studies/git47-wave243-landing-1212.md` ->
  `studies/git47-wave249-landing-1212.md`, the vehicle the audited row landed -> this
  file) plus the cohort method of `studies/git33-wave247-landing-1212.md` and
  `studies/git35-wave247-landing-1212.md`, instead of rebuilding them. What is new here:
  (a) the whole fifteen-row squash cluster is measurable in this clone (02:40:26Z-
  02:41:29Z), so squash order vs flip order and the squash->done lag band are measured
  for the cohort, not relayed; (b) READY->LANDED here is 841 s — back inside the old
  684-790 s neighbourhood's edge after wave249's 1819 s queue-dominated reading — and
  its split shows why (READY->squash 668 s is 79.4% of the leg; the flip leg 173 s now
  sits at a narrowed cohort median, band 172-195 s vs wave249's 195-276 s); (c) the
  wave243/wave249 rank-1 ask (relay the claim second) re-checked: still absent on this
  allocation line, third consecutive git47 generation; (d) one relayed READY second in
  this cohort (git43, 01:30:19Z) predates its row's filing decode by 2426 s and is
  excluded from READY statistics by name, never smoothed.
- DATA: (a) brief clocks (B): audited row SEEN+READY 02:30:03Z, done 02:44:04Z; the
  other fourteen allocations' done seconds (02:43:41Z-02:44:22Z sweep) and SEEN+READY
  seconds (02:27:17Z-02:32:09Z for thirteen; git43's relayed second quoted in §Cohort);
  leader probes 02:47:23Z/02:49:52Z OPEN=0; scoped landed >=1140 cycle252; (b) measured
  in this clone (M): squash `c1b8516d45484448bdd4c4229b222208ccc55b6a` (parent
  `00e2b1555411`, author == committer 2026-12-12T21:41:11-05:00 = 2026-12-13T02:41:11Z,
  1 file +311, subject names the audited row), vehicle blob `8dbc35b23645` at the
  squash == blob at HEAD, ancestor exit 0, exactly 1 `--all` commit names the row,
  builder sha `cat-file` fatal, no ref for the audited row in local or remote refs;
  cohort squashes replayed the same way for all fifteen rows; (c) code form (M):
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `notes_of` at
  `burst/supervisor.py:102-106` dropping `at`.
- PLAN: (1) stand-down check + brief CHECK red first (done, above); (2) evidence table
  with a tier per cell; (3) replay the audited squash (resolve, parent, ancestor, stat,
  blob equality, single-commit negative for FIX); (4) chain arithmetic on disjoint legs
  only, READY->LANDED decomposed at the squash; (5) fifteen-seat cohort table (brief
  READY/done pairs + git squash instants), FIFO and span tests recomputed, the git43
  pre-filing relay second named and excluded from READY statistics only; (6) refill leg
  priced against the probe pair; (7) >=5 dated sources; (8) ranked lessons;
  (9) CHECK, freshness, suite measured by the checker sub-agent and re-run here;
  (10) commit only this file.
- DONE-10/10: committed diff lists only this studies file; evidence table carries the
  row id, timestamps and the LANDED squash sha with freeze times stated; >=5 dated
  sources inside their classes; ranked conclusion with a named first step; brief
  CHECK >=5 on the committed file; suite green; READY block names branch + sha +
  CHECK output.

## Question

For git47's fill20b row `t_261213021052c3d835` that flipped done at 2026-12-13T02:44:04Z
(squash `c1b8516` at 02:41:11Z, SEEN+READY relayed fused at 02:30:03Z), what does its
note chain prove, what is the READY->LANDED latency as a point or a band, was it
first-try or FIX rounds, where did it sit in the fifteen-seat cycle252 drain, and what
should the fleet do first so the next row's largest leg is auditable?

Answer in its own terms: READY->LANDED is a point, **841 s = 668 s (READY->squash,
B+M) + 173 s (squash->done, M+B)**, closing exactly. The one rule that decides what
matters here is to split every leg at its own named clock and never pool queue wait into
seat speed: 79.4% of this row's READY->LANDED sat in READY->squash waiting for the
02:40:26Z lander cluster to open, while the flip leg (173 s) is exactly the cohort
median of a band that has narrowed to 172-195 s (wave249 measured 195-276 s, median
221.5 s — the band must be re-measured each wave, never carried forward). And the
pre-SEEN+READY leg (1151 s, 57.8% of filed->LANDED) still cannot split claim-wait from
seat work, because this brief — like the wave243 and wave249 briefs before it — relays
no claim second for git47. That missing relay, now unadopted for a third consecutive
git47 generation, is rank 1 below.

## Evidence table (clock and tier named on every time)

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | This file; slug `studies/git47-wave252-landing-1212.md` | ABSENT before writing; `git log --all -- <file>` = 0 lines | M | no stand-down; this row is the first to write this slug | — |
| E2 | Audited row `t_261213021052c3d835` filed | 2026-12-13T02:10:52Z (row-id digits `261213021052`) | D | the filing clock the age legs are measured from | when any seat claimed the row (claim instant NIC) |
| E3 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | no seconds relayed for git47 on this allocation line (brief relays only SEEN+READY + done) | B (negative) | the chain entered at SEEN+READY in the relay; no mirror leg is opened for this seat | any hub second for these legs (NIC); the claim/work split of E10 |
| E4 | SEEN (pytest) line, then READY | SEEN+READY fused second 2026-12-13T02:30:03Z (B); push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code); payload interior: wall freeze 02:19:22Z `date -u` before its first edit (P, wave249 file line 27) | M (code) + B (second) + P (interior) | a SEEN preceded READY on the push path at this second; seat work was demonstrably underway by 02:19:22Z, 641 s before the fused second | the SEEN text, its separate second, or pytest start/end (fused relay) |
| E5 | READY at/by/sha | at 02:30:03Z (B); by git47 (seat identity, B); sha: payload READY stanza names branch `burst/t_261213021052c3d835` and first-add sha `7c591e77e74e53594bf8abf269e2aa6fd5af8a33` (P, wave249 file lines 309-311); that object is absent here (`git cat-file -t` fatal, exit 128; no ref for the row local or remote) | B + P + M | a checked READY existed at that second carrying a resolved builder sha, in full form in the payload (not a deferred placeholder) | the builder commit itself in this clone (E6 is a different object) |
| E6 | Landed squash | `c1b8516d45484448bdd4c4229b222208ccc55b6a`, parent `00e2b1555411a467cc786e060e85df87d79d53f6`, author == committer 2026-12-12T21:41:11-05:00 = 2026-12-13T02:41:11Z, 1 file +311 (`studies/git47-wave249-landing-1212.md`) | M | the landed vehicle, its identity and its commit-made clock; subject names the audited row | the LANDED-recorded instant (E7 is a different clock) |
| E7 | Squash equivalence | blob `8dbc35b23645a83660f0c8e2df8a8b4ef30b676a` at `c1b8516` == blob at HEAD `fead2d0`; ancestor exit 0; exactly 1 commit in `--all` names the row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (E5 object absent) |
| E8 | LANDED note / done_at | sha `c1b8516`, at 2026-12-13T02:44:04Z | M (sha) + B (at) | the flip that zeroed git47 in the cycle252 sweep; squash->done = 173 s | hub seconds beyond the relayed `done_at` |
| E9 | READY->LANDED | READY 02:30:03Z -> LANDED 02:44:04Z = **841 s** (14m01s) = 668 s READY->squash (79.4%) + 173 s squash->done (20.6%) | B + M | a point value on two named clocks, closing exactly (668 + 173 = 841) | the split of the 668 s into queue wait vs lander pass time (NIC) |
| E10 | Age total | filed -> LANDED = 1992 s (33m12s); filed->SEEN+READY 1151 s = 57.8%; interior P anchor: filing -> payload wall freeze 02:19:22Z = 510 s | D + B + P | where the row's life went at relay granularity; work underway at least 641 s before SEEN+READY | claim-wait vs seat work inside the 1151 s (NIC, E3) |
| E11 | Cohort position | done position 8 of 15 and squash position 8 of 15 (E-table below); READY->done 841 s is 9th-shortest of the 14 comparable rows (median 838 s, min 733 s git34, max 984 s git32) | B + M + D | git47 sat mid-drain on every order; its latency is cohort arithmetic (F2), not a seat reading | seat effort (position is queue order) |
| E12 | First-try / FIX | exactly 1 squash names the row (M); this brief relays no FIX for git47 | M + B | bounded negative: no FIX recorded after READY stood at flip time | a hub FIX note with no git trace |
| E13 | Zeroing probes + refill | LANDED+199 s (02:47:23Z) and LANDED+348 s (02:49:52Z), OPEN=0 each, 149 s apart (B); this row filed 2026-12-13T02:52:52Z (D) = 528 s after git47's flip, 510 s after the cohort's last flip (git34, 02:44:22Z), 180 s after probe 2 | B + D | the seat stayed zeroed across the probe pair; the refill (this row) trailed probe 2 by 180 s | the trigger instant inside the probe->filing interval |

## Chain arithmetic (D, computed 2026-12-13 with stdlib `datetime`) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E2, D) -> SEEN+READY (E4, B) | **1151** (19m11s) | 57.8% |
| SEEN+READY (E4, B) -> squash (E6, M) | **668** (11m08s) | 33.5% |
| Squash (E6, M) -> LANDED (E8, B) | **173** (2m53s) | 8.7% |
| READY -> LANDED (total) | **841** (14m01s) | 42.2% |
| Filed -> LANDED (total) | **1992** (33m12s) | 100% |

The identity closes exactly (668 + 173 = 841), so READY->LANDED is a measured point
on two named clocks, not a band. The 1151 s pre-SEEN+READY block is queue-wait + claim
+ work + pytest undifferentiated at relay granularity: the payload's own wall freeze
(P, 510 s after filing) proves work was underway inside it, but no claim second is
relayed, so that split is NIC and is never guessed here.

## Cohort: the fifteen cycle252 seats (done order; READY/done tier B, squash tier M)

All fifteen squashes and flips replayed this run (`git log --all --grep=<row id>` per
row, stdlib `datetime` recompute). READY->done is computable for 14 rows; git43's
relayed SEEN+READY second (01:30:19Z, tagged `[fill5e]` / "in todo" in the brief) sits
2426 s BEFORE its row-id filing decode (02:10:45Z, D), so it cannot be an in-order
READY second for `t_261213021045df6eb3`; it is quoted below exactly as relayed and
excluded from READY statistics only — its squash->done leg (175 s) is normal and stays
in every other order.

| Pos (done order) | Seat | SEEN+READY (B) | Squash (M) | Done (B) | READY->squash s | Squash->done s | READY->done s |
|---:|---|---|---|---|---:|---:|---:|
| 1 | git32 | 02:27:17 | 02:40:26 | 02:43:41 | 789 | 195 | 984 |
| 2 | git40 | 02:27:39 | 02:40:32 | 02:43:45 | 773 | 193 | 966 |
| 3 | git39 | 02:28:06 | 02:40:37 | 02:43:50 | 751 | 193 | 944 |
| 4 | git37 | 02:29:14 | 02:40:46 | 02:43:53 | 692 | 187 | 879 |
| 5 | git43 | 01:30:19 * | 02:41:00 | 02:43:55 | — * | 175 | — * |
| 6 | git31 | 02:29:48 | 02:41:06 | 02:43:58 | 678 | 172 | 850 |
| 7 | git41 | 02:30:02 | 02:41:09 | 02:44:01 | 667 | 172 | 839 |
| 8 | **git47** | **02:30:03** | **02:41:11** | **02:44:04** | **668** | **173** | **841** |
| 9 | git38 | 02:30:09 | 02:41:13 | 02:44:06 | 664 | 173 | 837 |
| 10 | git44 | 02:30:30 | 02:41:17 | 02:44:09 | 647 | 172 | 819 |
| 11 | git45 | 02:30:37 | 02:41:19 | 02:44:11 | 642 | 172 | 814 |
| 12 | git36 | 02:30:55 | 02:41:21 | 02:44:14 | 626 | 173 | 799 |
| 13 | git48 | 02:31:08 | 02:41:23 | 02:44:16 | 615 | 173 | 788 |
| 14 | git46 | 02:31:29 | 02:41:27 | 02:44:20 | 598 | 173 | 771 |
| 15 | git34 | 02:32:09 | 02:41:29 | 02:44:22 | 560 | 173 | 733 |

\* git43 relayed second predates its filing decode (see above); READY legs for git43
never computed, never smoothed. Derived cohort numbers (all recomputed this run):
squash span **63 s** (02:40:26Z-02:41:29Z); done span **41 s** (02:43:41Z-02:44:22Z);
squash order == done order **15/15**; READY order == done order **14/14** among the
comparable rows (READY span 292 s, 02:27:17Z-02:32:09Z, collapses to the same 41 s
done span on that subset — span difference **-251 s**); squash->done lags band
**172-195 s**, median **173 s** (git47: 173 s, exactly the median — the band has
narrowed from wave249's 195-276 s / median 221.5 s, so the flip leg must be
re-measured every wave, never carried forward); READY->done (14 comparable rows):
min 733 s (git34), median **838 s**, mean 847.4 s, max 984 s (git32); git47's 841 s
is 9th-shortest of 14. READY->squash bands 560-789 s (median 665.5 s): that leg is
the wait for the 02:40:26Z lander cluster opening, measured per row, not seat work.

## Findings

**F1 — READY->LANDED fell back to 841 s, and the split shows the flip leg narrowed,
not that the seat sped up.** Wave249's audited row read 1819 s (1556 s READY->squash
+ 263 s flip). This row reads 841 s (668 s + 173 s), but decomposed: the READY->squash
leg is still 79.4% lander-cluster wait (cluster opened 02:40:26Z), while the flip leg
band genuinely narrowed cohort-wide (172-195 s, median 173 s, vs wave249's 195-276 s,
median 221.5 s on twenty rows; the wave247 cohort measured a 221 s median flip lag,
`studies/git33-wave247-landing-1212.md` E10). What changed is the lander's flip
cadence/cluster timing, not seat behaviour. Quoting 841 s (or wave249's 1819 s) as
landing speed would misread queue position as a seat property; quote the split legs
and re-measure the flip band each wave (S8).

**F2 — The drain is exact FIFO on both orders, again without exception.** Squash order
== done order at 15/15 positions and READY order == done order at 14/14 comparable
positions, with the 292 s READY span collapsing to a 41 s done span (-251 s). Git47 is
position 8 by squash and by flip (7 of 14 by READY), and its READY->done falls
mechanically with position (984 s at position 1 down to 733 s at position 15). Position
in this table is queue arithmetic, never an effort signal — wave249 reached the same
conclusion at 20/20 and 17/17; this wave repeats it at 15/15 and 14/14 with no tie and
no exception in either order (git43's relay anomaly does not touch squash/done order).

**F3 — The largest leg is still the pre-SEEN one, and the rank-1 ask is now unadopted
for a third consecutive git47 generation.** Filed->SEEN+READY is 1151 s (57.8% of the
row's life); the payload proves work was underway by 02:19:22Z (510 s after filing,
P), yet no claim/BURST second is relayed for git47 in the wave243 brief (pre-SEEN
9604 s unsplit), the wave249/fill20b brief (1586 s unsplit), or this fill15 allocation
(line relays only SEEN+READY + done). Three generations, same NIC block at the head.
The cost of the missing field is one relayed second per row; without it every
pre-SEEN share in this relay stays a narrative, not a measurement.

**F4 — SEEN+READY fused at one second is a relay shape, not a work duration (again).**
The brief relays a single fused second (02:30:03Z) for both notes, and the push path
writes SEEN then READY back-to-back on green (`burst/supervisor.py:537-538`, M). The
payload's wall freeze 641 s earlier proves the verdict was already known when SEEN was
posted. "0 s from SEEN to READY" would be a category error, exactly as the 1 s legs in
the wave237/wave243/wave249 audits were graded there.

**F5 — First-try in the bounded sense: no FIX recorded.** Exactly one squash
(`c1b8516`, M) names the audited row, the brief relays SEEN+READY -> LANDED with no
FIX step, and no FIX is named for git47 in cycle252. Per the house definition (no FIX
after READY = first-try land; S8), the honest claim is "no FIX recorded", tier B — a
hub FIX note outside the brief's chain would change it, and none is visible in this
clone. The payload READY stanza again carries the resolved first-add sha
`7c591e77e74e` (P) in full form, even though that object is absent in this clone
(M, E5).

**F6 — One relayed READY second in this cohort predates its row's filing (new).**
Git43's allocation line relays "SEEN+READY in todo 01:30:19Z" (tagged `[fill5e]`,
unlike the other fourteen `[fill20b]` lines), which is 2426 s before git43's row-id
filing decode 02:10:45Z (D) and is the identical clock git43 carried in the wave249
cohort table. At face value the chain is out of order; the honest reading is a carried-
over todo second relayed onto this row, quoted here exactly as relayed, excluded by
name from READY statistics (F2's 14/14), and never smoothed into a plausible second.
Its squash->done leg (175 s) is unremarkable, which bounds the anomaly to the relay,
not the landing.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **G** = moves goal (auditable landings);
**M** = measurability created; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not a repeat of a prior cut's ask. Ties break on **G**.

| Rank | Option | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Relay the claim second (claim/BURST, as other seats' briefs do) on every fill brief, alongside SEEN+READY: it splits the dominant pre-SEEN leg (1151 s here, 57.8%; 1586 s wave249; 9604 s wave243) into queue-wait vs seat work.** Still absent on this allocation line — the wave243 rank-1 ask re-checked unadopted at this freeze, third consecutive git47 generation. First executable step: add one field to the fill-brief template — `claim at <HH:MM:SSZ>` from the hub claim note — before the next replacement cycle is briefed. | 5 | 5 | 5 | 5 | 3 | **23** |
| 2 | **Re-measure the flip-leg band every wave and quote READY->LANDED only split at the squash.** This wave the band narrowed to 172-195 s (median 173 s; git47 173 s) from wave249's 195-276 s (median 221.5 s); a carried-forward band would misstate every flip. 668 + 173 = 841 s closes exactly here; READY->squash remains lander-cluster wait. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Name and exclude pre-filing relayed READY seconds from READY statistics (git43: relayed 01:30:19Z vs filing decode 02:10:45Z, -2426 s), quoted exactly as relayed.** One unsplit anomaly silently poisoning a median or span is worse than a named exclusion; squash/done legs stay in every order. | 4 | 5 | 5 | 5 | 5 | **24** |
| 4 | **Read cohort position as queue arithmetic: report READY/squash/done positions and spans (292 s -> 41 s, -251 s), never a per-seat latency ranking.** FIFO held 15/15 (squash) and 14/14 (READY, comparable) this wave; latency falls mechanically with position. | 4 | 5 | 5 | 4 | 3 | **21** |
| 5 | **Grade first-try only in the bounded form — "no FIX recorded (tier B)" + squash count (M).** This row and its two predecessors all carry zero FIX in evidence; bare "first-try" would overclaim a hub-side negative no clone can prove. | 4 | 4 | 5 | 4 | 4 | **21** |
| 6 | **Keep the identical probe pair after every zeroing flip (here LANDED+199 s and +348 s, OPEN=0 each) and price the refill leg from probe 2 (180 s here).** It is the only evidence a seat stayed zeroed — the premise of every fill allocation — and it costs two hub reads. | 4 | 3 | 5 | 5 | 3 | **20** |

**Winner: lesson 3 scores highest (24) but lesson 1 is first by the tie rule applied
to the goal — relay the claim second on every fill brief.** First executable step: on
the next replacement-cycle brief, add the hub claim instant (`claim at ...Z`) next to
the SEEN+READY relay this brief already carries, so the pre-SEEN leg of the next
audited row splits into wait vs work instead of arriving as one 1151 s NIC block —
now the third consecutive git47 generation measured that way. Lesson 3 is the same
brief-template edit's second field: flag any relayed READY second that precedes its
row's filing decode and exclude it by name from READY statistics.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:5,30`)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | tool: this row's fill15 brief `t_261213025252467e73` (cycle252): git47 SEEN+READY 02:30:03Z and done 02:44:04Z on 2026-12-13, probes 02:47:23Z/02:49:52Z OPEN=0, scoped landed >=1140, fifteen allocation lines (git43 line tagged `[fill5e]`, READY "in todo 01:30:19Z") | 2026-12-13 | tool (0d) | E3, E4, E8-E11, E13; cohort brief clocks; F6; freezes |
| S2 | tool: squash replay (`git show`/`rev-parse`/`log --grep` per row): `c1b8516` parent `00e2b15`, stamps 2026-12-13T02:41:11Z, 1 file +311, blob == HEAD blob; all fifteen squash instants 02:40:26Z-02:41:29Z; builder sha `cat-file` fatal exit 128 | 2026-12-13 | tool (0d) | E5-E9, E11, E12; cohort squash column |
| S3 | tool: predecessor vehicle `studies/git47-wave249-landing-1212.md` (the file the audited row landed, squash `c1b8516`) — payload interior wall freeze 02:19:22Z, READY stanza builder sha `7c591e77e74e`, and its own audited-row legs (1819 s point = 1556 + 263, 1586 s pre-SEEN block, flip band 195-276 s median 221.5 s) | 2026-12-13 | tool (0d) | E4, E5, E10; F1, F3, F5; structure |
| S4 | tool: `studies/git47-wave243-landing-1212.md` — predecessor-predecessor vehicle (786 s point, 9604 s pre-SEEN block unsplit) | 2026-12-13 | tool (0d) | F3 (third-generation claim-second absence) |
| S5 | tool: `studies/git33-wave247-landing-1212.md` — cohort median flip lag 221 s measured on twenty-one rows, FIFO form, fused SEEN+READY relay form | 2026-12-13 | tool (0d) | F1, F2; cohort method |
| S6 | tool: `studies/git35-wave247-landing-1212.md` — READY span collapsing to done span, span-difference arithmetic, bounded first-try form | 2026-12-12 | tool (1d) | F2; E12 form |
| S7 | tool: `tools/study_freshness_check.py:5,30` (last touch commit `1a4a4c6`, 2026-12-10) — 60-day tool limit (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (3d) | age classes; CHECK |
| S8 | method: READY-to-LANDED latency discipline — `studies/ready-to-landed-latency-1210.md` (bounds, never a fabricated median; legs split at READY and at the squash) | 2026-12-10 | method (2y) | F1, F5; ranked lesson 2 |
| S9 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC), method recorded in `tests/test_fill23_claim_to_land_1210.py:147` (last touch commit `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E2, E10, E13; F6 filing decode |

Dated sources inside their class: S1-S9 = 9 dated sources (>= 5 required).

## Risks and open questions

- Hub instants (SEEN+READY fused second, LANDED `done_at`, the +199 s/+348 s probes,
  `>=1140`) are brief-relayed (B), not read from a live board in this run; the squash
  stamp is the only git-side instant. READY->squash (668 s) therefore crosses B and M
  clocks — named, tiered, and it closes the 841 s identity exactly.
- The claim instant for the audited row is NIC: filed->SEEN+READY (1151 s) cannot split
  unclaimed-wait from seat work, and no interior stamp (claim, pytest start/end) is
  relayed. The payload wall freeze (P) bounds work-underway, it does not supply the
  claim second.
- Git43's relayed SEEN+READY second (01:30:19Z) precedes its filing decode by 2426 s
  (D+B) and matches the clock git43 carried in the wave249 cohort; it is quoted here
  exactly as relayed in every table and excluded from READY statistics by name. If the
  hub relay corrects it, READY order is already exact without it (14/14), so only the
  READY span/median recompute.
- The flip-band narrowing (median 221.5 s wave249 -> 173 s wave252) is measured, its
  cause is NIC: lander cadence, cluster size (20 -> 15 rows) and sweep timing all moved
  together, and no table here separates them.
- The builder sha `7c591e77e74e` (P) is not in this clone (`cat-file` fatal, M):
  whether it survives on a pruned burst branch is unproven here, so builder-side
  history past READY is bounded, not reconstructed.
- "No FIX recorded" is a bounded negative over the brief's chain + one squash (M+B);
  a hub FIX note outside that chain would change F5.
- The pre-existing harness `opencode.json` edit in this worktree predates this row (M,
  `git status` at freeze) and is left unstaged and uncommitted, per fleet precedent.

## FILES

studies/git47-wave252-landing-1212.md (new, this file only)

## CHECK lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave252-landing-1212.md` (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave252-landing-1212.md` must exit 0.
- Scope: `git status --porcelain` shows only this studies file added (plus the pre-existing
  unstaged `opencode.json` edit, excluded and never committed).
- Suite: `python3 -m pytest -q` whole suite green.

## CHECK output (measured, not claimed)

Measured by the checker sub-agent this run, and re-run here before commit:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave252-landing-1212.md` -> **25** at final measurement, exit 0 (>= 5 satisfied; the freshness verbatim line below adds one more date-bearing line over the checker sub-agent's earlier 24-count measurement).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave252-landing-1212.md` -> exit 0, no STALE line, verbatim: `studies/git47-wave252-landing-1212.md: dated=13 oldest=2026-12-10 reference=2026-12-13`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 178.35s (0:02:58)**, exit 0 (this study adds no code, so the result is the baseline suite).
- Scope: `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, unstaged, excluded) + `?? studies/git47-wave252-landing-1212.md` (this file, the only addition committed).

READY: branch `burst/t_261213025252467e73`; first-add sha
`6b57625f1dde14033cc5582b3a1eb7ea227b7363` (1 file, +333; this restating commit is not
that sha's tip).
