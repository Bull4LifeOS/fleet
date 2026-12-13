# git45 wave259 landing 1212: auditing my own fill23 row t_261213034239e2e9e1 (the wave255 study) — SEEN+READY 04:01:50Z, landed commit `834b6c4` 04:26:35Z, done 04:30:28Z — READY->done 1718 s as a point (1485 s READY->squash + 233 s squash->done, closing exactly), position 14 of 25 in both squash and done order, filed->done 2869 s with 40.1% pre-READY, squash span 110 s collapsing to a 73 s allocated done span (span difference -37 s) with squash order identical to done order at all 25 positions, and a pooled median (1764 s) that sits in neither sub-wave's centre because the 25 READY->done values fall in two clusters with an empty 418 s gap between them (fill22b 1163-1299 s, fill23 1717-2066 s)

Study date: 2026-12-13
Seat: git45 · Audited row: t_261213034239e2e9e1 (SL-GOAL fill23 study row, cycle255
replacement; its payload is `studies/git45-wave255-landing-1212.md`) · This (fill25)
row: t_261213044748d86004
Slug: `git45-wave259-landing-1212` · File: `studies/git45-wave259-landing-1212.md`
Vehicle landed by the audited row: `studies/git45-wave255-landing-1212.md` (landed
commit `834b6c4f3ffad5dff554be6962903ba1895e0b0b`, 1 file +306 -0)

## Stand-down (Done-when 0, measured 2026-12-13T05:05:36Z this run)

`test -e studies/git45-wave259-landing-1212.md` -> ABSENT before this row's first write
(measured this session); no `*wave259*` file exists in `studies/` of this clone. No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill25 brief (cycle259 replacements);
  burst_lander landed git rows (done_at 04:29:42Z-04:30:55Z), zeroing the
  twenty-five seats allocated below; leader probes 2026-12-13T04:42:03Z and
  2026-12-13T04:44:14Z each OPEN=0 with an identical zero-set; scoped landed
  >=1229 (cycle259). Allocation for this seat: audited row done 04:30:28Z,
  "(SEEN+READY 04:01:50Z) [fill23]".
- Repo freeze (tier M): HEAD `aa0879d1fec5106a736b54768d82127ce755d83f` (committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z); the audited landed commit
  `834b6c4` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0, measured
  this run).
- Wall-clock freeze (tier M): 2026-12-13T05:05:36Z (`date -u`, read this session before
  the first edit to this file).
- Audited row's clocks: filed 2026-12-13T03:42:39Z (D, row-id digits `261213034239`);
  SEEN+READY relayed conjointly at 04:01:50Z (B); landed commit 04:26:35Z (M); done
  04:30:28Z (B).
- This row's clocks: filed 2026-12-13T04:47:48Z (D, row-id digits `261213044748`);
  1040 s after the audited row's done, 214 s after probe 2.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — the board dir is gitignored and `notes_of` drops
`at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone. **NIC** = not in
clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/`
holds `study_freshness_check.py` only), so this 5-part note ships inside the row's
only file, as in `studies/git45-wave255-landing-1212.md:45-92`; no claim is made that
the named door test passes.

- ASKS: audit my own just-landed row t_261213034239e2e9e1 — note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, its place in
  the wave259 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave252 payload -> wave255 payload ->
  this file) and the span-difference method instead of rebuilding them. What is new
  here: (a) the 25 allocated seats merge two fill waves — 15 fill23 rows (READY
  03:55:16Z-04:01:54Z) and 10 fill22b rows (READY 04:08:54Z-04:11:32Z) — into one
  lander sweep, so READY->done is bimodal (fill23 1717-2066 s, fill22b 1163-1299 s,
  an empty 418 s gap between the clusters) and the pooled median 1764 s sits in
  neither sub-wave's centre; (b) squash order is again identical to done order at
  every position (25/25), now across the fill boundary — the fill23/fill22b squash
  boundary is a 9 s gap (04:26:43Z -> 04:26:52Z), not a pause; (c) the relayed-READY
  sanity check that failed in wave255 (`filed <= READY`, git32 by 1515 s) passes for
  all 25 rows here, while a new relay defect appears: git41 and git49 share one
  READY second (04:10:52Z, the wave's only tie) and only 3 of 25 allocation lines
  relay a READY sha, none of them an object in this clone; (d) this seat's
  READY->done rose again against its wave255 reading (1718 s vs 1236 s;
  READY->squash 1485 s vs 950 s, squash->done 233 s vs 286 s) while its pre-READY leg
  barely moved (1151 s vs 1124 s), so the growth is in the READY->squash leg — and
  within its own fill23 sub-wave git45 is 2nd-lowest READY->done (1718 s vs the
  2022 s fill23 median), a position effect of holding the second-latest fill23 READY.
- DATA: (a) brief clocks (B): audited row SEEN+READY 04:01:50Z (no READY sha relayed
  on the git45 allocation line), done 04:30:28Z; READY shas relayed for git12
  (`1fc2c0d5987f`), git20 (`bebf41659158`) and git47 (`44840c12a075`); the other 22
  allocations' READY and done seconds tabled below; probes 04:42:03Z/04:44:14Z
  OPEN=0; scoped landed >=1229 cycle259; (b) measured in this clone (M): landed
  commit `834b6c4f3ffa` (parent `544e2e410e34` = git13 wave255, author == committer,
  both 2026-12-12T23:26:35-05:00 = 2026-12-13T04:26:35Z, 1 file +306), blob
  `d743c9b9ac14` at `834b6c4` == blob at HEAD for the wave255 file (0-line diff,
  ancestor exit 0), the 3 relayed READY sha prefixes all fatal (`git cat-file`
  exit 128), exactly 1 `--all --grep` hit for each of the 25 allocated rows, and a
  git-measured landed stamp for each of the 25 rows; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave259 table for the 25 allocated seats in landed order with stamp spans,
  the fill-cluster split, and the tie named; (4) chain decomposition (filed /
  READY / landed / done, shares named); (5) first-try bounded negative; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite via checker.
- DONE-10/10: stand-down measured, evidence table tiered, wave259 table (25 seats,
  span difference -37 s, order identity 25/25, pooled-median warning named),
  READY->done 1718 s point-valued with split closure (1485 + 233), >=5 dated
  sources, ranked conclusion (first = do first), only this studies file added.

## Question

My fill23 row t_261213034239e2e9e1 — the row that wrote this seat's wave255 study —
reached SEEN+READY at 04:01:50Z and flipped done at 04:30:28Z in the cycle259
tranche sweep. What does its note chain prove, how long was READY->LANDED and where
inside it did the wait sit, was it first-try or FIX rounds, where did it sit in the
25-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 1718 s as a *point value* (the brief relays
the fused SEEN+READY second), split 1485 s READY->landed (86.4%, M clock 04:26:35Z)
+ 233 s landed->done, closing exactly; 40.1% of filed->done (1151 s of 2869 s) is
pre-READY wait whose claim/work split is NIC; landed order equals done order at all
25 positions and the landed span 110 s collapses to a 73 s allocated done span (span
difference -37 s), so git45's 233 s lag at position 14 of 25 is arithmetic, not a
seat reading; the 25 READY->done values form two clusters (fill23 median 2022 s,
fill22b median 1194 s) with no seat in between, so the pooled median 1764 s must
never be quoted as either sub-wave's centre; and there is no FIX round in evidence —
one landed commit names the row (E9). The one cohort check that changes verdict
against wave255: every relayed READY here satisfies `filed <= READY <= landed`
(25/25), where wave255's git32 broke the first inequality by 1515 s.

## Evidence table — audited row t_261213034239e2e9e1

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:42:39Z (row-id digits `261213034239`) | D | the row existed from that instant | when git45 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone, `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git45 allocation line | NIC | the claim sits between filing and the SEEN note, by construction | the claim second; the claim/work split of the 1151 s pre-READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | none relayed for git45 on this allocation line; the brief's generic 404-mirror note names other BURST rows (fill22b/fill7e briefs), not this one | B (absence) + NIC | no mirror wait is relayed on this row's chain | that no attempt failed unrelayed; the form exists (`burst/supervisor.py:527` BURST note) |
| E4 | SEEN note | separate instant n/p; relayed conjointly with READY at 04:01:50Z ("SEEN+READY 04:01:50Z") | B (conjoint) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`, pytest tail at `:530-531`); a fused second is that code's normal shape | SEEN's own second or its pytest tail text (hub-side only) |
| E5 | READY note | at 2026-12-13T04:01:50Z, no sha relayed on this brief's git45 line; the payload's own READY stanza (`studies/git45-wave255-landing-1212.md:293-300`) states the sha is to be recorded on the row note after the commit that adds that file alone. Three sibling lines relay shas (git12 `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075`); all 3 relayed prefixes fail `git cat-file` (exit 128) in this clone | B (at) + P (stanza) + M (cat-file) | a READY was posted at that second; relayed builder shas do not survive in this clone | the builder tip's bytes (branch pruned; lander rewrites); whether the hub READY sha was the first-add commit or a follow-up tip |
| E6 | Builder commits | exactly 1 commit in `git log --all --grep=t_261213034239e2e9e1` (the landed commit, E7); the same count holds for each of the other 24 allocated rows | M | no second landed commit names this row (or any allocated row) | the builder's pre-landing commit count/seconds (branch pruned; lander rewrites) |
| E7 | Landed commit | `834b6c4f3ffad5dff554be6962903ba1895e0b0b`, parent `544e2e410e34` (git13 wave255), author == committer, both 2026-12-12T23:26:35-05:00 = 2026-12-13T04:26:35Z, 1 file +306 -0 (`studies/git45-wave255-landing-1212.md`) | M | the row's payload, identity, single file, and position 14 of 25 in the landed series | the builder head; the push instant |
| E8 | Landed equivalence | blob `d743c9b9ac14eeddb87e87412362e8fe806379b0` at `834b6c4` == blob at HEAD for the wave255 file; `git diff 834b6c4 HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-rewrite bytes (pruned, E5) |
| E9 | LANDED note / done_at | landed commit `834b6c4`, at 2026-12-13T04:30:28Z | B (+ M for the commit) | the row left the seat at this instant; landed->done = 233 s | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landed commit names the row (E6/E7) and each of the 25 rows (E6); this fill25 brief relays no FIX for git45 | M + B | a bounded negative for a FIX round (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E11 | Payload row-id spelling | the full row id occurs in the payload at lines 6 and 272 only (`grep -n`, this run), both spelling `t_261213034239e2e9e1` and matching the landed subject | M (grep) | no header mismatch on this row | which spelling the builder's brief carried |
| E12 | Chain latencies | filed->READY 1151 s (19m11s); READY->landed 1485 s (24m45s); landed->done 233 s (3m53s); READY->done 1718 s (28m38s); filed->done 2869 s (47m49s) | B + D + M | every leg is a point value; pre-READY share 40.1%, READY->landed share of READY->done 86.4%; the split 1485 + 233 reproduces 1718 exactly | the split of filed->READY into claim/work (NIC, E2) |
| E13 | Refill leg (this fill25 row) | done 04:30:28Z -> probe 04:42:03Z (695 s, OPEN=0) -> probe 04:44:14Z (826 s after done, 131 s after probe 1) -> this row filed 04:47:48Z (D) = 1040 s after done, 214 s after probe 2 | B + D | the fill25 wave was filed 214 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave259 position — 25 allocated seats (landed order = done order)

Tier B READY/done seconds from this brief's allocation lines, tier M landed stamps
from this clone (converted from `-05:00`), tier D filing from row-id digits;
latencies recomputed with stdlib `datetime` this run. The 25 are the allocated
zeroed seats from two fill waves drained in one sweep, not a claimed complete
cycle259 census (`studies/` also holds the READY remainder named in the brief).
Every row passes `filed <= READY <= landed` (E12 form); the only READY tie is
git41/git49 at 04:10:52Z.

| Pos | Seat | Filed (D) | READY (B) | Landed (M) | Done (B) | READY->done s | Landed->done s |
|---|---|---|---|---|---|---:|---:|
| 1 | git27 | 03:42:26 | 03:55:16 | 04:25:33 | 04:29:42 | 2066 | 249 |
| 2 | git19 | 03:42:23 | 03:55:34 | 04:25:36 | 04:29:45 | 2051 | 249 |
| 3 | git47 | 03:42:42 | 03:55:39 | 04:25:39 | 04:29:48 | 2049 | 249 |
| 4 | git32 | 03:42:29 | 03:55:51 | 04:25:45 | 04:29:52 | 2041 | 247 |
| 5 | git12 | 03:42:12 | 03:56:04 | 04:25:53 | 04:30:00 | 2036 | 247 |
| 6 | git20 | 03:42:24 | 03:56:19 | 04:26:01 | 04:30:07 | 2028 | 246 |
| 7 | git46 | 03:42:41 | 03:56:28 | 04:26:05 | 04:30:11 | 2023 | 246 |
| 8 | git33 | 03:42:31 | 03:56:32 | 04:26:14 | 04:30:14 | 2022 | 240 |
| 9 | git38 | 03:42:34 | 03:56:37 | 04:26:20 | 04:30:16 | 2019 | 236 |
| 10 | git35 | 03:42:32 | 03:57:05 | 04:26:22 | 04:30:19 | 1994 | 237 |
| 11 | git40 | 03:42:36 | 03:57:49 | 04:26:24 | 04:30:21 | 1952 | 237 |
| 12 | git15 | 03:42:18 | 03:59:46 | 04:26:27 | 04:30:23 | 1837 | 236 |
| 13 | git13 | 03:42:15 | 04:01:01 | 04:26:31 | 04:30:25 | 1764 | 234 |
| 14 | **git45** | **03:42:39** | **04:01:50** | **04:26:35** | **04:30:28** | **1718** | **233** |
| 15 | git14 | 03:42:16 | 04:01:54 | 04:26:43 | 04:30:31 | 1717 | 228 |
| 16 | git44 | 03:57:28 | 04:08:54 | 04:26:52 | 04:30:33 | 1299 | 221 |
| 17 | git11 | 03:56:59 | 04:09:33 | 04:26:56 | 04:30:35 | 1262 | 219 |
| 18 | git36 | 03:57:19 | 04:09:38 | 04:27:02 | 04:30:38 | 1260 | 216 |
| 19 | git18 | 03:57:01 | 04:10:14 | 04:27:06 | 04:30:40 | 1226 | 214 |
| 20 | git22 | 03:57:04 | 04:10:49 | 04:27:09 | 04:30:42 | 1193 | 213 |
| 21 | git49 | 03:57:31 | 04:10:52* | 04:27:11 | 04:30:45 | 1193 | 214 |
| 22 | git41 | 03:57:25 | 04:10:52* | 04:27:13 | 04:30:47 | 1195 | 214 |
| 23 | git21 | 03:57:02 | 04:11:20 | 04:27:16 | 04:30:49 | 1169 | 213 |
| 24 | git31 | 03:57:16 | 04:11:24 | 04:27:18 | 04:30:51 | 1167 | 213 |
| 25 | git39 | 03:57:23 | 04:11:32 | 04:27:23 | 04:30:55 | 1163 | 212 |

* git41/git49 READY tie: both allocation lines relay "SEEN+READY 04:10:52Z". Their
READY->done values differ by 2 s only because their done seconds differ (04:30:47Z
vs 04:30:45Z); the fused second cannot order them, but their landed stamps
(04:27:13Z vs 04:27:11Z) and done seconds can, and both orders agree.

Derived wave numbers (all stdlib, this run): landed span **110 s**
(04:25:33Z-04:27:23Z), allocated done span **73 s** (04:29:42Z-04:30:55Z — exactly
the brief's sweep window), span difference **-37 s**; landed order equals done
order at all 25 positions, so landed->done lags fall 249 s -> 212 s (first-to-last)
by span arithmetic alone, with two +1 s ripples (git38->git35, 236 s -> 237 s at
positions 9-10; git22->git49, 213 s -> 214 s at positions 20-21) that the order
identity absorbs. The fill boundary (position 15->16) is a 9 s landed gap and a
2 s done gap: one continuous drain, not two sweeps. READY seconds span 976 s
overall but cluster by fill wave: fill23 (positions 1-15) 03:55:16Z-04:01:54Z
(span 398 s), fill22b (positions 16-25) 04:08:54Z-04:11:32Z (span 158 s), with a
420 s empty READY gap between the clusters. READY->done is therefore bimodal:
fill23 runs 1717-2066 s (median 2022 s), fill22b runs 1163-1299 s (median 1194 s),
and no seat falls in the empty 418 s interval between 1299 s and 1717 s. The pooled
median 1764 s (git13, position 13) is the 3rd-lowest fill23 value — 47 s above the
fill23 minimum, 258 s below the fill23 median and 570 s above the fill22b median —
so it describes neither sub-wave's centre. git45's 1718 s sits 46 s below that
pooled median but 304 s below its own fill23 median: git45 READY'd second-latest
in fill23 (04:01:50Z, 4 s before git14) yet landed 14th of 15 fill23 rows, so its
low READY->done within fill23 is the READY-position arithmetic, not a seat speed.
Against this seat's wave255 reading (READY->done 1236 s, READY->landed 950 s,
landed->done 286 s, pre-READY 1124 s), the pre-READY leg grew by only 27 s while
READY->landed grew by 535 s: the wait moved into the post-READY leg.

## Findings

**F1 — One sweep, two READY clusters: the pooled READY->done median describes neither sub-wave.**
The lander drained 15 fill23 and 10 fill22b rows in one continuous 110 s landed
series (fill boundary = 9 s), but the builders' READY seconds sit in two clusters
420 s apart, so READY->done splits into 1717-2066 s (fill23, median 2022 s) and
1163-1299 s (fill22b, median 1194 s) with an empty 418 s gap. The pooled median
1764 s is a real fill23 value (git13) but the 3rd-lowest of its sub-wave; quoting
it as "the wave259 median" overstates every fill22b row by at least 465 s and
understates the typical fill23 row by 258 s. Any cross-seat or cross-wave latency
comparison must split on the READY cluster (or the fill wave) first; the sweep
that lands them together does not make them one cohort for timing.

**F2 — READY->done is a point value, and 86.4% of its wait sits before the landed commit.**
READY second (04:01:50Z, B) and done second (04:30:28Z, B) are both relayed, so
READY->done = 1718 s = READY->landed 1485 s (M clock 04:26:35Z) + landed->done
233 s, closing exactly (E12). The stamps prove *where* the wait sits, not why: the
24m45s READY->landed leg is well above this seat's wave255 leg (950 s), while the
landed->done leg is shorter (233 s vs 286 s) — but both legs are position
arithmetic in a 110 s landed series (F3), so neither leg is a seat reading.
Quoting the 233 s lag as "the landing wait" understates the leg by 1485 s; the two
sub-legs need their own stamps.

**F3 — Landed order is done order, all 25 positions; the lag fall is span arithmetic.**
Landed span 110 s collapses to a 73 s flip window (span difference -37 s, exactly
the 249 s -> 212 s first-to-last lag fall), and the flip preserves landed order
perfectly across the fill boundary — including git41/git49, whose shared READY
second (04:10:52Z) cannot order them but whose landed stamps (positions 21-22)
and done seconds can. git45's 233 s is "14th landed, 14th flip", nothing more; no
seat's lag in this wave is a speed reading. The difference from wave255 is only
magnitude: -137 s there, -37 s here.

**F4 — The relayed-READY sanity check passes 25/25 this wave; the defects moved to ties and missing shas.**
Wave255's headline defect was git32's relayed READY predating its filing by
1515 s. Here every relayed READY satisfies `filed <= READY <= landed`: the check
that would have caught the wave255 carryover now passes clean, so it is a gate to
keep, not a finding to chase. What remains broken is the relay surface: git41 and
git49 share the wave's only READY second (04:10:52Z), only 3 of 25 allocation
lines relay a READY sha (git12, git20, git47 — all fill23), and all 3 relayed
prefixes are fatal objects in this clone (E5). The READY->landed leg can therefore
be timed but never byte-verified against the builder tip from this clone; the
landed stamp is the only in-clone landing clock. The largest single leg remains
pre-READY (40.1% of filed->done) with its claim/work split NIC (E2/E12).

**F5 — First-try in the bounded sense, payload spelling clean, builder sha pruned.**
Exactly one landed commit names each of the 25 rows (E6/E10), no FIX is relayed
for git45 in this brief, and the payload spells the row id correctly at lines 6
and 272 (E11) — but the gate reads hub notes, never payload text
(`superleader/land_gate.py:110-143`), so that cleanliness is luck, not enforcement.
"First-try" for git45 is honest only in the bounded form: "1 landed commit, FIX
rounds: none in evidence, READY sha object absent."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or a tight bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split the cohort on its READY cluster (here: fill wave) before quoting any median or seat ranking: fill23 READY->done median 2022 s (1717-2066 s) and fill22b median 1194 s (1163-1299 s) with an empty 418 s gap, while the pooled median 1764 s is merely the 3rd-lowest fill23 value and describes neither centre — even though one lander sweep drained both in 110 s.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Sanity-check every relayed READY second against the row's own filing and landed stamp (`filed <= READY <= landed`) before quoting any latency, and bracket out carryovers by name: wave259 passes 25/25, but wave255's git32 failed the first inequality by 1515 s and quoting it raw invented a 3907 s READY->done against a true 1209-1281 s band.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split READY->done at the landed stamp and quote both sub-legs: 1485 s READY->landed (86.4%) + 233 s landed->done here, closing exactly to 1718 s; quoting the second sub-leg alone understates the landing wait by the first.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Quote the span difference and the order identity before any latency comparison: wave259 landed span 110 s -> allocated done span 73 s (difference -37 s) with landed order identical to done order at 25 of 25 positions, so lags fall 249 s -> 212 s by construction and no seat's number is a speed reading.** | 5 | 5 | 4 | 4 | **18** |
| 5 | **Stamp the pre-READY share beside READY->done (40.1% here) and name its claim/work split NIC until a claim second is relayed; relay the READY sha and second on every allocation line (only 3 of 25 lines relay a sha here, all 3 fatal in clone, git45 relays none, and git41/git49 share one READY second); grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" + READY sha object present/absent — never bare "first-try".** | 5 | 4 | 4 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: split on the READY cluster before any
cohort median, because wave259 is the first wave in this seat's chain where one
sweep demonstrably drained two timing cohorts together — the landed series is
continuous (9 s boundary gap, order 25/25) while the READY->done values never
touch (418 s empty gap) — so every pooled statistic computed on the 25 as one
cohort is a weighted artefact of the 15/10 mix, and the check costs one look at
the READY column the fleet already relays.** Rule 2 lands next: it is the gate
that passed 25/25 here and caught wave255's one impossible READY. Rule 3 locates
this row's wait (86.4% before the landed commit, not in the 233 s flip lag).
Rule 4 keeps the -37 s arithmetic visible before any seat comparison. Rule 5
closes the remaining relay gaps this brief exposes (no sha on the git45 line; 0
of 3 relayed sha objects in clone; one shared READY second) and stops
"first-try" overstating a row whose FIX absence is a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill25 brief (row t_261213044748d86004, cycle259): 25 allocations with done seconds (git45 done 04:30:28Z, SEEN+READY 04:01:50Z), READY seconds for all 25 seats (git41/git49 tied at 04:10:52Z), READY shas for git12/git20/git47, probes 04:42:03Z/04:44:14Z OPEN=0, scoped landed >=1229 (cycle259) | 2026-12-13 | data (0d) | E3/E4/E5/E9/E12/E13; wave table; F1-F4 |
| S2 | git replay this session at HEAD `aa0879d1`: landed commit `834b6c4f3ffad5dff554be6962903ba1895e0b0b` (parent `544e2e410e34`, author == committer 2026-12-12T23:26:35-05:00 = 2026-12-13T04:26:35Z, 1 file +306), blob `d743c9b9ac14` == HEAD blob, 0-line diff, ancestor exit 0, 3 relayed READY sha prefixes fatal, exactly 1 `--all --grep` hit per allocated row, landed stamps for all 25 allocated rows | 2026-12-13 | tool (60d) | E6/E7/E8/E10; wave table; F1, F2, F3, F5 |
| S3 | method: the audited row's own landed payload — `studies/git45-wave255-landing-1212.md` (landed commit `834b6c4`, study date 2026-12-13): header line 6 and source S1 line 272 row spelling, its 950 s + 286 s split, -137 s span difference, 23/23 order identity and git32 carryover (1515 s) reused and re-measured here | 2026-12-13 | method (2y) | E5/E11; F2, F3, F4, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git45-wave252-landing-1212.md` (landed commit `9d92690`, study date 2026-12-13, the payload the wave255 row audited); the chain this file extends | 2026-12-13 | method (2y) | chain form; F2 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers, pytest tail `:530-531`, sha from `git rev-parse HEAD` `:532`, `notes_of` drops `at` `:102-106`, BURST note `:527` | 2026-12-12 | tool (60d) | E2/E3/E4; provenance tiers |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E10; F5 |
| S7 | method: READY->LANDED latency bounds at a stated freeze — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | F1, F2; ranking |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above, recomputed this session | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold and every method source inside the 2-year
threshold at the 2026-12-13 reference date; no number above rests on an invented
timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave259-landing-1212.md` -> **25** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave259-landing-1212.md` -> exit 0, `dated=18 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session via the checker sub-agent).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 254.43s** (exit 0, measured this session via the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213044748d86004`; sha to be recorded on the row note after
the commit that adds this file alone (one file added; pre-existing `opencode.json`
harness edit left uncommitted and unstaged). CHECK output: brief CHECK **25** >= 5
required; freshness exit 0 `dated=18` no STALE; full suite **5093 passed, 4 skipped,
312 xfailed in 254.43s** (exit 0). Those outputs go on the row
note with this READY, per Done-when 3.

## FILES

- studies/git45-wave259-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).
