# git45 wave255 landing 1212: auditing my own fill15 row t_26121302524961211b (the wave252 study) — SEEN+READY 03:11:33Z, squash `9d92690` 03:27:23Z, done 03:32:09Z — READY->done 1236 s as a point (950 s READY->squash + 286 s squash->done, closing exactly), position 6 of 23 in both squash and done order, filed->done 2360 s with 47.6% pre-READY, squash span 216 s collapsing to a 79 s allocated done span (span difference -137 s) with squash order identical to done order at all 23 positions, and git32's relayed READY predating its filing by 1515 s excluded from every cohort READY statistic

Study date: 2026-12-13
Seat: git45 · Audited row: t_26121302524961211b (SL-GOAL fill15 study row, cycle252
replacement; its payload is `studies/git45-wave252-landing-1212.md`) · This (fill23)
row: t_261213034239e2e9e1
Slug: `git45-wave255-landing-1212` · File: `studies/git45-wave255-landing-1212.md`
Vehicle landed by the audited row: `studies/git45-wave252-landing-1212.md` (squash
`9d92690d139ea798325fd85166863a7a25893ec5`, 1 file +286 -0)

## Stand-down (Done-when 0, measured 2026-12-13T03:56:02Z this run)

`test -e studies/git45-wave255-landing-1212.md` -> ABSENT before this row's first write
(measured this session); no `*wave255*` file exists in `studies/` of this clone. No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements);
  burst_lander swept READY rows (done_at 03:31:45Z-03:33:11Z), zeroing the
  twenty-three seats allocated below; leader probes 2026-12-13T03:36:21Z and
  2026-12-13T03:39:10Z each OPEN=0; scoped landed >=1167 (cycle255). Allocation
  for this seat: audited row done 03:32:09Z, "(SEEN+READY 03:11:33Z) [fill15]".
- Repo freeze (tier M): HEAD `d55de4ebc2923effe8c36f67238142ab8e8892de` (committer
  2026-12-12T22:29:21-05:00 = 2026-12-13T03:29:21Z, the git5 wave251 squash); the audited
  squash `9d92690` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0, measured
  this run).
- Wall-clock freeze (tier M): 2026-12-13T03:56:02Z (`date -u`, read this session before
  the first edit to this file).
- Audited row's clocks: filed 2026-12-13T02:52:49Z (D, row-id digits `261213025249`);
  SEEN+READY relayed conjointly at 03:11:33Z (B); squash 03:27:23Z (M); done
  03:32:09Z (B).
- This row's clocks: filed 2026-12-13T03:42:39Z (D, row-id digits `261213034239`);
  630 s after the audited row's done, 209 s after probe 2.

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
only file, as in `studies/git45-wave252-landing-1212.md:46-52`; no claim is made that
the named door test passes.

- ASKS: audit my own just-landed row t_26121302524961211b — note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, its place in
  the wave255 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave240 -> wave249 payload -> wave252
  payload -> this file) and the span-difference method instead of rebuilding them.
  What is new here: (a) a 23-seat cohort whose squash order is again identical to its
  done order at all 23 positions, with a larger span difference (-137 s, vs -22 s in
  wave252), so the lag fall (368 s -> 231 s) is bigger and more visible; (b) git32's
  relayed READY (02:27:17Z, sha `8051b83c575f`) is again a carryover: the same
  second/sha fitted a filing at 02:10:32Z in wave252, but this wave's git32 row was
  filed 02:52:32Z, so the relayed READY predates its own row by 1515 s and is
  bracketed out below; (c) this seat's READY->done rose against its wave252 reading
  (1236 s vs 814 s; READY->squash 950 s vs 642 s, squash->done 286 s vs 172 s) while
  the cohort median also rose (1219 s vs 838 s excl. the carryover), so the rise
  reads as a wave effect, not a seat effect; (d) no READY-second ties this wave, but
  only 2 of 23 allocation lines relay a READY sha and neither relayed sha object
  exists in this clone, and git6's line relays no READY second at all.
- DATA: (a) brief clocks (B): audited row SEEN+READY 03:11:33Z (no READY sha relayed
  on the git45 allocation line), done 03:32:09Z; READY shas relayed for git10
  (`b099be323ab1`) and git32 (`8051b83c575f`); the other 21 allocations' READY seconds
  (22 relayed in all; git6 none) and done seconds tabled below; probes 03:36:21Z/
  03:39:10Z OPEN=0; scoped landed >=1167 cycle255; (b) measured in this clone (M):
  squash `9d92690d139e` (parent `34ddc681085c` = git1 wave246, author == committer,
  both 2026-12-12T22:27:23-05:00 = 2026-12-13T03:27:23Z, 1 file +286), blob
  `8e76e07c38e1` at `9d92690` == blob at HEAD for the wave252 file (0-line diff,
  ancestor exit 0), the 2 relayed READY sha prefixes both fatal (`git cat-file`
  exit 128), exactly 1 `--all --grep` hit for the row, and a git-measured squash
  stamp for each of the 23 allocated rows; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave255 table for the 23 allocated seats with squash stamps, span difference,
  and the git32 carryover READY bracketed out; (4) chain decomposition (filed /
  READY / squash / done, shares named); (5) first-try bounded negative; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite via checker.
- DONE-10/10: stand-down measured, evidence table tiered, wave255 table (23 seats,
  span difference -137 s, order identity 23/23, git32 anomaly named), READY->done
  1236 s point-valued with split closure (950 + 286), >=5 dated sources, ranked
  conclusion (first = do first), only this studies file added.

## Question

My fill15 row t_26121302524961211b — the row that wrote this seat's wave252 study —
reached SEEN+READY at 03:11:33Z and flipped done at 03:32:09Z in the cycle255
tranche sweep. What does its note chain prove, how long was READY->LANDED and where
inside it did the wait sit, was it first-try or FIX rounds, where did it sit in the
23-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 1236 s as a *point value* (the brief relays
the fused SEEN+READY second), split 950 s READY->squash (76.9%, M clock 03:27:23Z)
+ 286 s squash->done, closing exactly; 47.6% of filed->done (1124 s of 2360 s) is
pre-READY wait whose claim/work split is NIC; squash order equals done order at all
23 positions and the squash span 216 s collapses to a 79 s allocated done span (span
difference -137 s), so git45's 286 s lag at position 6 of 23 is arithmetic, not a
seat reading; and there is no FIX round in evidence — one landed commit names the
row (E9). The one cohort number that must not be quoted raw is git32's: its relayed
READY (02:27:17Z) predates its filing (02:52:32Z), so its nominal 3907 s
READY->done is a carryover artifact, excluded from every statistic below.

## Evidence table — audited row t_26121302524961211b

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:52:49Z (row-id digits `261213025249`) | D | the row existed from that instant | when git45 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone, `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git45 allocation line | NIC | the claim sits between filing and the SEEN note, by construction | the claim second; the claim/work split of the 1124 s pre-READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | none relayed for git45 on this allocation line; the brief's generic 404-mirror note names other BURST rows (fill2 seats, fill20b/fill15 mirrors), not this one | B (absence) + NIC | no mirror wait is relayed on this row's chain | that no attempt failed unrelayed; the form exists (`burst/supervisor.py:527` BURST note, `:36` `STALL_S` = 7*60 s) |
| E4 | SEEN note | separate instant n/p; relayed conjointly with READY at 03:11:33Z ("SEEN+READY 03:11:33Z") | B (conjoint) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`, pytest tail at `:530-531`); a fused second is that code's normal shape | SEEN's own second or its pytest tail text (hub-side only) |
| E5 | READY note | at 2026-12-13T03:11:33Z, no sha relayed on this brief's git45 line; the payload's own READY stanza (`studies/git45-wave252-landing-1212.md:275-280`) names branch `burst/t_26121302524961211b` and states the sha is to be recorded on the row note after the commit. Two sibling lines relay shas (git10 `b099be323ab1`, git32 `8051b83c575f`); both relayed prefixes fail `git cat-file` (exit 128) in this clone | B (at) + P (stanza) + M (cat-file) | a READY was posted at that second; relayed builder shas do not survive in this clone | the builder tip's bytes (branch pruned; lander rewrites); whether the hub READY sha was the first-add commit or a follow-up tip |
| E6 | Builder commits | exactly 1 commit in `git log --all --grep=t_26121302524961211b` (the squash, E7) | M | no second landed commit names this row | the builder's pre-squash commit count/seconds (branch pruned; lander rewrites) |
| E7 | Landed squash | `9d92690d139ea798325fd85166863a7a25893ec5`, parent `34ddc681085c` (git1 wave246), author == committer, both 2026-12-12T22:27:23-05:00 = 2026-12-13T03:27:23Z, 1 file +286 -0 (`studies/git45-wave252-landing-1212.md`) | M | the row's payload, identity, single file, and position 6 of 23 in the squash series | the builder head; the push instant |
| E8 | Squash equivalence | blob `8e76e07c38e1df402fc08f64117c8fa727785826` at `9d92690` == blob at HEAD for the wave252 file; `git diff 9d92690 HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-rewrite bytes (pruned, E5) |
| E9 | LANDED note / done_at | squash `9d92690`, at 2026-12-13T03:32:09Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 286 s | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 squash names the row (E6/E7); this fill23 brief relays no FIX for git45 | M + B | a bounded negative for a FIX round (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E11 | Payload row-id spelling | payload lines 6, 252 and 275 all spell `t_26121302524961211b`, matching the landed subject and the branch name | M (grep) | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E12 | Chain latencies | filed->READY 1124 s (18m44s); READY->squash 950 s (15m50s); squash->done 286 s; READY->done 1236 s (20m36s); filed->done 2360 s (39m20s) | B + D + M | every leg is a point value; pre-READY share 47.6%, READY->squash share of READY->done 76.9%; the split 950 + 286 reproduces 1236 exactly | the split of filed->READY into claim/work (NIC, E2) |
| E13 | Refill leg (this fill23 row) | done 03:32:09Z -> probe 03:36:21Z (252 s, OPEN=0) -> probe 03:39:10Z (421 s after done, 169 s after probe 1) -> this row filed 03:42:39Z (D) = 630 s after done, 209 s after probe 2 | B + D | the fill23 wave was filed 209 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave255 position — 23 allocated seats (squash order = done order)

Tier B READY/done seconds from this brief's allocation lines, tier M squash stamps
from this clone (converted from `-05:00`), tier D filing from row-id digits;
latencies recomputed with stdlib `datetime` this run. Of the 23, git6 relays no
READY second and git32's relayed READY is a carryover (filed->READY = -1515 s,
impossible for this row); both are bracketed out of the cohort READY statistics;
the 23 are the allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Filed (D) | READY (B) | Squash (M) | Done (B) | READY->done s | Squash->done s |
|---|---|---|---|---|---|---:|---:|
| 1 | git17 | 02:36:22 | 03:10:24 | 03:25:37 | 03:31:45 | 1281 | 368 |
| 2 | git10 | 01:51:47 | 03:10:44 | 03:25:54 | 03:31:48 | 1264 | 354 |
| 3 | git50 | 02:36:45 | 03:10:49 | 03:26:03 | 03:31:51 | 1262 | 348 |
| 4 | git47 | 02:52:52 | 03:11:07 | 03:26:34 | 03:31:55 | 1248 | 321 |
| 5 | git33 | 02:24:12 | 03:11:22 | 03:26:59 | 03:31:59 | 1237 | 300 |
| 6 | **git45** | **02:52:49** | **03:11:33** | **03:27:23** | **03:32:09** | **1236** | **286** |
| 7 | git35 | 02:24:13 | 03:11:37 | 03:27:33 | 03:32:12 | 1235 | 279 |
| 8 | git12 | 02:36:14 | 03:11:39 | 03:27:39 | 03:32:16 | 1237 | 277 |
| 9 | git32 | 02:52:32 | 02:27:17* | 03:27:45 | 03:32:24 | 3907* | 279 |
| 10 | git42 | 02:36:42 | 03:11:57 | 03:27:52 | 03:32:26 | 1229 | 274 |
| 11 | git19 | 02:36:26 | 03:12:10 | 03:27:57 | 03:32:29 | 1219 | 272 |
| 12 | git29 | 02:36:39 | 03:12:17 | 03:28:03 | 03:32:31 | 1214 | 268 |
| 13 | git13 | 02:36:16 | 03:12:21 | 03:28:07 | 03:32:33 | 1212 | 266 |
| 14 | git20 | 02:36:27 | 03:12:26 | 03:28:11 | 03:32:35 | 1209 | 264 |
| 15 | git16 | 02:36:21 | 03:12:29 | 03:28:15 | 03:32:38 | 1209 | 263 |
| 16 | git40 | 02:52:41 | 03:12:30 | 03:28:17 | 03:32:40 | 1210 | 263 |
| 17 | git9 | 01:51:45 | 03:12:32 | 03:28:24 | 03:32:43 | 1211 | 259 |
| 18 | git6 | 02:10:25 | —† | 03:28:35 | 03:32:48 | —† | 253 |
| 19 | git27 | 02:24:10 | 03:12:36 | 03:28:39 | 03:32:51 | 1215 | 252 |
| 20 | git38 | 02:52:38 | 03:12:37 | 03:28:50 | 03:32:56 | 1219 | 246 |
| 21 | git15 | 02:36:19 | 03:12:41 | 03:28:57 | 03:32:59 | 1218 | 242 |
| 22 | git14 | 02:36:18 | 03:12:42 | 03:29:07 | 03:33:02 | 1220 | 235 |
| 23 | git46 | 02:52:50 | 03:12:49 | 03:29:13 | 03:33:04 | 1215 | 231 |

* git32 READY relayed as "SEEN+READY 02:27:17Z sha `8051b83c575f` [fill15]": the
same second/sha that fitted wave252's git32 row (filed 02:10:32Z there,
`studies/git45-wave252-landing-1212.md:71-73`), relayed here for a row filed
02:52:32Z — 1515 s after the relayed READY. Its READY->done 3907 s is arithmetic
on a mismatched pair, not this row's landing wait.
† git6's allocation line relays only "done 03:32:48Z [fill20b]": no READY second,
so no READY->done point value exists for git6 in this brief.

Derived wave numbers (all stdlib, this run): squash span **216 s**
(03:25:37Z-03:29:13Z), allocated done span **79 s** (03:31:45Z-03:33:04Z; the
brief's sweep window runs to 03:33:11Z, 7 s past the last allocated seat), span
difference **-137 s**; squash order equals done order at all 23 positions, so
squash->done lags fall 368 s -> 231 s (first-to-last) by span arithmetic alone,
with one +2 s ripple at git32 (277 s -> 279 s at positions 8-9) and one 263 s tie
(git16/git40, positions 15-16) that the order identity absorbs. Excluding git32's
carryover and git6's missing second, the 21 usable READY seconds span **125 s**
(03:10:44Z-03:12:49Z) with no ties, and READY->done runs 1209-1281 s (median
1219 s); including git32 the READY span is 2732 s and the range tops at 3907 s.
git45's 1236 s sits 17 s above that median and its 286 s lag is position 6 of 23
in both orders by construction. Against this seat's wave252 reading (READY->done
814 s, cohort median 838 s), both the seat and the cohort rose — a wave-level
change, not a git45 change.

## Findings

**F1 — READY->done is a point value, and 76.9% of its wait sits before the squash.**
READY second (03:11:33Z, B) and done second (03:32:09Z, B) are both relayed, so
READY->done = 1236 s = READY->squash 950 s (M clock 03:27:23Z) + squash->done
286 s, closing exactly (E12). The stamps prove *where* the wait sits, not why: the
15m50s READY->squash leg is well above this seat's wave252 leg (642 s,
`studies/git45-wave252-landing-1212.md:102-104`), and the squash->done leg is also
longer (286 s vs 172 s) — but the cohort median rose with it (838 s -> 1219 s), so
neither leg is a seat reading. Quoting the 286 s lag as "the landing wait"
understates the leg by 950 s; the two sub-legs need their own stamps.

**F2 — Squash order is done order, all 23 positions; the lag fall is span arithmetic.**
Squash span 216 s collapses to a 79 s flip window (span difference -137 s, exactly
the 368 s -> 231 s first-to-last lag fall), and the flip preserves squash order
perfectly — including git32, whose READY second is unusable but whose squash stamp
(03:27:45Z, position 9) still orders it, and git6, whose READY second is missing
but whose squash stamp (03:28:35Z, position 18) still orders it. git45's 286 s is
"6th squash, 6th flip", nothing more; no seat's lag in this wave is a speed
reading. The difference from wave252 is only magnitude: -22 s there, -137 s here.

**F3 — The largest single leg is pre-READY (47.6%), and git32 proves a relayed READY can predate its row.**
Filed->done is 2360 s; 1124 s elapsed before the fused SEEN+READY second, with no
claim second or BURST/MIRROR note relayed for git45 (E2/E3), so that leg cannot be
split into claim/work/stall from evidence in this clone. The cohort adds a sharper
warning: git32's brief-relayed READY (02:27:17Z, sha `8051b83c575f`) is 1515 s
*before* its filing (02:52:32Z, D) — and it is the same second/sha pair that was
legitimate for a different git32 row in wave252 (filed 02:10:32Z). Quoted raw, it
inflates the READY span from 125 s to 2732 s and READY->done from a 1209-1281 s
band to a false 3907 s outlier. A READY second is a point value only after it
passes `filed <= READY <= squash`; git32's fails the first inequality and must be
named a carryover, not averaged.

**F4 — No READY ties this wave, but READY shas are still mostly unrelayed and never in-clone, and git6 relays no READY at all.**
Unlike wave252's fused-second structure, all 22 relayed READY seconds here are
distinct, so no tiebreak is needed. The sha leg is worse, not better: only git10
(`b099be323ab1`) and git32 (`8051b83c575f`) relay a READY sha on their allocation
lines (git45 relays none, as in wave252), and both relayed prefixes are fatal
objects in this clone (E5). git6 is the remaining gap: its line relays a done
second but no READY second, so its READY->done is NIC from this brief even though
its squash and done stamps order it normally. The READY->squash leg can therefore
be timed but never byte-verified against the builder tip from this clone; the
squash stamp is the only in-clone landing clock.

**F5 — First-try in the bounded sense, payload spelling clean, builder sha pruned.**
Exactly one landed commit names this row (E6/E10), no FIX is relayed for git45 in
this brief, and the payload spells the row id correctly at lines 6, 252 and 275
(E11) — but the gate reads hub notes, never payload text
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
| 1 | **Sanity-check every relayed READY second against the row's own filing and squash (`filed <= READY <= squash`) before quoting any latency, and bracket out carryover READYs by name: git32's relayed READY (02:27:17Z, sha `8051b83c575f`) predates its filing by 1515 s, and quoting it raw inflates the wave READY span 125 s -> 2732 s and invents a 3907 s READY->done against a true 1209-1281 s band.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->done at the squash stamp and quote both sub-legs: 950 s READY->squash (76.9%) + 286 s squash->done here, closing exactly to 1236 s; quoting the second sub-leg alone understates the landing wait by the first.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Quote the span difference and the order identity before any latency comparison: wave255 squash span 216 s -> allocated done span 79 s (difference -137 s) with squash order identical to done order at 23 of 23 positions, so lags fall 368 s -> 231 s by construction and no seat's number is a speed reading.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Stamp the pre-READY share beside READY->done (47.6% here) and name its claim/work split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 5 | **Relay the READY sha and second on every allocation line (git6 relays no READY second here; git45 relays no sha), grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" + READY sha object present/absent — never bare "first-try"; and grep the payload row id against the branch name before READY, since the gate reads notes, not payload text.** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: check `filed <= READY <= squash` on every
relayed READY second before it enters any wave statistic, because git32's relayed
READY is the one number in this brief that is wrong as relayed for its own row,
it silently corrupts spans, ranges and medians if averaged in, and the check costs
one subtraction the fleet already performs for every other leg.** Rule 2 lands next:
it is what locates this row's wait (76.9% before the squash, not in the 286 s flip
lag). Rule 3 keeps the -137 s arithmetic visible before any seat comparison. Rule 4
keeps the 47.6% pre-READY share visible. Rule 5 closes the remaining relay gaps this
brief exposes (no READY second on the git6 line, no sha on the git45 line; 0 of 2
relayed sha objects in clone) and stops "first-try" overstating a row whose FIX
absence is a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill23 brief (row t_261213034239e2e9e1, cycle255): 23 allocations with done seconds (git45 done 03:32:09Z, SEEN+READY 03:11:33Z), READY seconds for 22 seats (git6 none), READY shas for git10/git32, probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167 (cycle255) | 2026-12-13 | data (0d) | E3/E4/E5/E9/E12/E13; wave table; F1-F4 |
| S2 | git replay this session at HEAD `d55de4eb`: squash `9d92690d139ea798325fd85166863a7a25893ec5` (parent `34ddc681085c`, author == committer 2026-12-12T22:27:23-05:00 = 2026-12-13T03:27:23Z, 1 file +286), blob `8e76e07c38e1` == HEAD blob, 0-line diff, ancestor exit 0, 2 relayed READY sha prefixes fatal, exactly 1 `--all --grep` hit for the row, squash stamps for all 23 allocated rows | 2026-12-13 | tool (60d) | E6/E7/E8/E10; wave table; F1, F2, F4, F5 |
| S3 | method: the audited row's own landed payload — `studies/git45-wave252-landing-1212.md` (squash `9d92690`, study date 2026-12-13): header line 6, source S1 line 252 and READY stanza lines 275-280 row spelling/sha form, its 642 s + 172 s split, -22 s span difference and 15/15 order identity reused and re-measured here | 2026-12-13 | method (2y) | E5/E11; F1, F2, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git45-wave249-landing-1212.md` (squash `a7c4587`, 2026-12-13T02:41:19Z, the payload the wave252 row audited); the chain this file extends | 2026-12-13 | method (2y) | chain form; F1 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers, pytest tail `:530-531`, sha from `git rev-parse HEAD` `:532`, `notes_of` drops `at` `:102-106`, BURST note `:527`, `STALL_S = 7*60` `:36` | 2026-12-12 | tool (60d) | E2/E3/E4; provenance tiers |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E10; F5 |
| S7 | method: READY->LANDED latency bounds at a stated freeze — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | F1; ranking |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above, recomputed this session | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold and every method source inside the 2-year
threshold at the 2026-12-13 reference date; no number above rests on an invented
timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave255-landing-1212.md` -> **25** (>= 5, Done-when 1; measured this session via the checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave255-landing-1212.md` -> exit 0, `dated=18 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session via the checker sub-agent).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 85.72s** (exit 0, measured this session via the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121302524961211b`; sha to be recorded on the row note after
the commit that adds this file alone (one file added; pre-existing `opencode.json`
harness edit left uncommitted and unstaged). CHECK output: brief CHECK **25** >= 5
required; freshness exit 0 `dated=18` no STALE; full suite **5093 passed, 4 skipped,
312 xfailed in 85.72s** (exit 0). Those outputs go on the row
note with this READY, per Done-when 3.

## FILES

- studies/git45-wave255-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).
