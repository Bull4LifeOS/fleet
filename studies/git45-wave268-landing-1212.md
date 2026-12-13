# git45 wave268 landing 1212: auditing my own fill20c row t_2612130614238f9fcb (the wave266 study) — SEEN+READY 06:17:04Z, landed commit `c257d0ff` 06:40:33Z, done 06:44:15Z — READY->done 1631 s as a point (1409 s READY->landed + 222 s landed->done, closing exactly), position 2 of 15 in both landed and done order, filed->done 1792 s with 9.0% pre-READY, landed span 93 s against an allocated done span 96 s (span difference +3 s, the first positive in this seat's chain) with landed order identical to done order at all 15 positions but landed->done lags no longer falling monotonically, a sanity gate that fails on the first inequality for 7 of 15 rows (READY predating filing by 106-594 s) and a fill17/fill20c split among the 8 sanity-passing rows (498-515 s vs 1631-1738 s, an empty ~1116 s gap), so the cohort must be quoted as named parts, never one pooled range

Study date: 2026-12-13
Seat: git45 · Audited row: t_2612130614238f9fcb (SL-GOAL fill20c study row, cycle266
replacement; its payload is `studies/git45-wave266-landing-1212.md`) · This (fill15b)
row: t_2612130654586c3a1a
Slug: `git45-wave268-landing-1212` · File: `studies/git45-wave268-landing-1212.md`
Vehicle landed by the audited row: `studies/git45-wave266-landing-1212.md` (landed
commit `c257d0ff610044c13db7a95c2ceda7cb8f2be4f5`, 1 file +321 -0)

## Stand-down (Done-when 0, measured 2026-12-13T08:40:03Z this run)

`test -e studies/git45-wave268-landing-1212.md` -> ABSENT before this row's first write
(measured this session); no `*wave268*` file exists in `studies/` of this clone for this
seat. No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill15b brief (cycle268 replacements);
  burst_lander landed git rows (done_at 06:44:11Z-06:45:47Z), zeroing the fifteen
  seats allocated below; leader probes 2026-12-13T06:49:31Z and 2026-12-13T06:52:02Z
  each OPEN=0 with an identical zero-set; scoped landed >=1343 (cycle268). Allocation
  for this seat: audited row done 06:44:15Z, "(SEEN+READY 06:17:04Z) [fill20c]".
- Repo freeze (tier M): HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (committer
  2026-12-13T03:11:14-05:00 = 2026-12-13T08:11:14Z); the audited landed commit
  `c257d0ff` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0, measured
  this run).
- Wall-clock freeze (tier M): 2026-12-13T08:40:03Z (`date -u`, read this session before
  the first edit to this file).
- Audited row's clocks: filed 2026-12-13T06:14:23Z (D, row-id digits `261213061423`);
  SEEN+READY relayed conjointly at 06:17:04Z (B); landed commit 06:40:33Z (M); done
  06:44:15Z (B).
- This row's clocks: filed 2026-12-13T06:54:58Z (D, row-id digits `261213065458`);
  643 s after the audited row's done, 176 s after probe 2.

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
only file, as in `studies/git45-wave266-landing-1212.md:46-51`; no claim is made that
the named door test passes.

- ASKS: audit my own just-landed row t_2612130614238f9fcb — note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, its place in
  the wave268 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave255 payload -> wave259 payload ->
  wave266 payload -> this file) and its evidence-table form instead of rebuilding
  them. What is new here: (a) the relayed-READY sanity gate that failed twice in
  wave266 (git10 predating filing by 1887 s, git18 postdating landing by 90 s) fails
  far worse here — 7 of 15 rows (git31, git36, git38, git39, git40, git42, git43)
  carry a READY second 106-594 s before their own filing, inflating their nominal
  READY->done to 1939-2134 s against the sanity-passing band of 498-1738 s, so one
  clean-ish wave never retires this gate and this wave is the worst in the chain;
  (b) among the 8 sanity-passing rows, READY->done splits into two non-touching
  clusters — fill17 (git32, git33, git35: 498-515 s, median 502 s) and fill20c
  (git45, git46, git48, git49, git50: 1631-1738 s, median 1671 s) with an empty
  ~1116 s gap between 515 s and 1631 s, while the lander drained all 15 in one 93 s
  landed series (order identity 15/15); (c) the span difference flips sign for the
  first time in this seat's chain — landed span 93 s against an allocated done span
  96 s (+3 s) — so landed->done lags no longer fall monotonically and ripple
  (217-235 s) instead of the steady 525 s -> 225 s fall of wave266; (d) two READY
  ties this wave (git36/git38 at 06:09:38Z and git46/git50 at 06:15:58Z) and only
  2 of 15 allocation lines relay a READY sha (git32 `3b9d08e371c3`, git48
  `beb3066d4307`), both fatal objects in this clone; (e) the audited row sits in
  the fill20c sanity-passing cluster at the lowest READY->done of the 5 (1631 s),
  with READY->landed 1409 s (86.4%) and landed->done 222 s, pre-READY only 161 s
  (9.0%) — the growth against its wave266 reading (READY->done 2986 s,
  READY->landed 2685 s, landed->done 301 s, pre-READY 1756 s) is position
  arithmetic in a tighter 15-seat drain, not a seat speed.
- DATA: (a) brief clocks (B): audited row SEEN+READY 06:17:04Z (no READY sha relayed
  on the git45 allocation line), done 06:44:15Z; READY shas relayed for git32
  (`3b9d08e371c3`) and git48 (`beb3066d4307`); the other 13 allocations' READY and
  done seconds tabled below; probes 06:49:31Z/06:52:02Z OPEN=0; scoped landed >=1343
  cycle268; (b) measured in this clone (M): landed commit `c257d0ff6100`
  (parent `1c612fa6edb7` = git36 wave266, author == committer, both
  2026-12-13T01:40:33-05:00 = 2026-12-13T06:40:33Z, 1 file +321), blob
  `360ef79e0ee0` at `c257d0ff` == blob at HEAD for the wave266 file (0-line diff,
  ancestor exit 0), the 2 relayed READY sha prefixes both fatal (`git cat-file`
  exit 128), exactly 1 `--all --grep` hit for each of the 15 allocated rows, and a
  git-measured landed stamp for each of the 15 rows; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `superleader/land_gate.py:110-159`
  `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave268 table for the 15 allocated seats in landed order with stamp spans,
  the sanity failures, the two READY clusters and both ties named; (4) chain
  decomposition (filed / READY / landed / done, shares named); (5) first-try bounded
  negative; (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite via checker.
- DONE-10/10: stand-down measured, evidence table tiered, wave268 table (15 seats,
  span difference +3 s, order identity 15/15, two clusters with medians and the 7
  sanity failures bracketed by name), READY->done 1631 s point-valued with split
  closure (1409 + 222), >=5 dated sources, ranked conclusion (first = do first),
  only this studies file added.

## Question

My fill20c row t_2612130614238f9fcb — the row that wrote this seat's wave266 study —
reached SEEN+READY at 06:17:04Z and flipped done at 06:44:15Z in the cycle268 tranche
sweep. What does its note chain prove, how long was READY->LANDED and where inside it
did the wait sit, was it first-try or FIX rounds, where did it sit in the 15-seat
drain, and what should the fleet do first?

Answer in its own terms: READY->done is 1631 s as a *point value* (the brief relays
the fused SEEN+READY second), split 1409 s READY->landed (86.4%, M clock 06:40:33Z)
+ 222 s landed->done, closing exactly; 9.0% of filed->done (161 s of 1792 s) is
pre-READY wait whose claim/work split is NIC; landed order equals done order at all
15 positions and the landed span 93 s sits 3 s inside the 96 s allocated done span
(span difference +3 s), so git45's 222 s lag at position 2 of 15 is position
arithmetic, not a seat reading, and for the first time in this seat's chain the
landed->done lags ripple (217-235 s) instead of falling monotonically; the 8
sanity-passing READY->done values split into two non-touching clusters (fill17
498-515 s, median 502 s; fill20c 1631-1738 s, median 1671 s) with an empty
~1116 s gap, so the pooled centre describes neither; and there is no FIX round in
evidence — one landed commit names the row (E9). The cohort check that changes
verdict against wave266: wave266 failed the sanity gate twice in opposite
directions (git10 predating filing by 1887 s, git18 postdating landing by 90 s),
while this wave fails it seven times in one direction — seven rows (git31, git36,
git38, git39, git40, git42, git43) carry a READY second 106-594 s before their own
filing — so even a wave whose sweep looks clean (order identity 15/15, span
difference +3 s) produces seven invented latencies (1939-2134 s against a true
sanity-passing band of 498-1738 s) the moment the check is skipped.

## Evidence table — audited row t_2612130614238f9fcb

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T06:14:23Z (row-id digits `261213061423`) | D | the row existed from that instant | when git45 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone, `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git45 allocation line | NIC | the claim sits between filing and the SEEN note, by construction | the claim second; the claim/work split of the 161 s pre-READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | none relayed for git45 on this allocation line; the brief's generic mirror note names the BURST rows it superseded (fill11b/fill17 briefs), not this row | B (absence) + NIC | no mirror wait is relayed on this row's chain | that no attempt failed unrelayed; the forms exist (`burst/supervisor.py:474` brief-not-readable note, `:527` BURST note) |
| E4 | SEEN note | separate instant n/p; relayed conjointly with READY at 06:17:04Z ("SEEN+READY 06:17:04Z") | B (conjoint) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`, pytest tail at `:530-531`); a fused second is that code's normal shape | SEEN's own second or its pytest tail text (hub-side only) |
| E5 | READY note | at 2026-12-13T06:17:04Z, no sha relayed on this brief's git45 line; the payload's own READY stanza (`studies/git45-wave266-landing-1212.md:308-315`) states the sha is to be recorded on the row note after the commit that adds that file alone. Two sibling lines relay shas (git32 `3b9d08e371c3`, git48 `beb3066d4307`); both relayed prefixes fail `git cat-file` (exit 128) in this clone | B (at) + P (stanza) + M (cat-file) | a READY was posted at that second; relayed builder shas do not survive in this clone | the builder tip's bytes (branch pruned; lander rewrites); whether the hub READY sha was the first-add commit or a follow-up tip |
| E6 | Builder commits | exactly 1 commit in `git log --all --grep=t_2612130614238f9fcb` (the landed commit, E7); the same count holds for each of the other 14 allocated rows | M | no second landed commit names this row (or any allocated row) | the builder's pre-landing commit count/seconds (branch pruned; lander rewrites) |
| E7 | Landed commit | `c257d0ff610044c13db7a95c2ceda7cb8f2be4f5`, parent `1c612fa6edb7` (git36 wave266), author == committer, both 2026-12-13T01:40:33-05:00 = 2026-12-13T06:40:33Z, 1 file +321 -0 (`studies/git45-wave266-landing-1212.md`) | M | the row's payload, identity, single file, and position 2 of 15 in the landed series | the builder head; the push instant |
| E8 | Landed equivalence | blob `360ef79e0ee078589da6ef5f43c063157bef3d06` at `c257d0ff` == blob at HEAD for the wave266 file; `git diff c257d0ff HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-rewrite bytes (pruned, E5) |
| E9 | LANDED note / done_at | landed commit `c257d0ff`, at 2026-12-13T06:44:15Z | B (+ M for the commit) | the row left the seat at this instant; landed->done = 222 s | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landed commit names the row (E6/E7) and each of the 15 rows (E6); this fill15b brief relays no FIX for git45 | M + B | a bounded negative for a FIX round (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E11 | Payload row-id spelling | the full row id occurs in the payload at lines 6, 287 and 310 only (`grep -n`, this run), all spelling `t_2612130614238f9fcb` and matching the landed subject | M (grep) | no header mismatch on this row | which spelling the builder's brief carried |
| E12 | Chain latencies | filed->READY 161 s (2m41s); READY->landed 1409 s (23m29s); landed->done 222 s (3m42s); READY->done 1631 s (27m11s); filed->done 1792 s (29m52s) | B + D + M | every leg is a point value; pre-READY share 9.0%, READY->landed share of READY->done 86.4%; the split 1409 + 222 reproduces 1631 exactly | the split of filed->READY into claim/work (NIC, E2) |
| E13 | Refill leg (this fill15b row) | done 06:44:15Z -> probe 06:49:31Z (316 s, OPEN=0) -> probe 06:52:02Z (467 s after done, 151 s after probe 1) -> this row filed 06:54:58Z (D) = 643 s after done, 176 s after probe 2 | B + D | the fill15b wave was filed 176 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave268 position — 15 allocated seats (landed order = done order)

Tier B READY/done seconds from this brief's allocation lines, tier M landed stamps
from this clone (converted from `-05:00`), tier D filing from row-id digits;
latencies recomputed with stdlib `datetime` this run. The 15 are the allocated
zeroed seats drained in one sweep, not a claimed complete cycle268 census
(`studies/` also holds the READY remainder named in the brief). Of the 15 relayed
READY seconds, 8 pass `filed <= READY <= landed` (git32, git33, git35, git45,
git46, git48, git49, git50); 7 fail the first inequality (marked *, READY predating
filing by 106-594 s). All 15 pass `READY <= landed`. The READY ties are git36/git38
at 06:09:38Z and git46/git50 at 06:15:58Z (marked ‡); git42 is brief-labelled
fill17 but carries a READY second in the fill20c band and fails sanity.

| Pos | Seat | Filed (D) | READY (B) | Landed (M) | Done (B) | READY->done s | Landed->done s |
|---|---|---|---|---|---|---:|---:|
| 1 | git36 | 06:14:10 | 06:09:38*‡ | 06:40:30 | 06:44:11 | 2073* | 221 |
| 2 | **git45** | **06:14:23** | **06:17:04** | **06:40:33** | **06:44:15** | **1631** | **222** |
| 3 | git39 | 06:14:15 | 06:11:32* | 06:40:38 | 06:44:24 | 1972* | 226 |
| 4 | git31 | 06:14:07 | 06:11:24* | 06:40:42 | 06:44:37 | 1993* | 235 |
| 5 | git49 | 06:14:30 | 06:17:30 | 06:41:02 | 06:44:46 | 1636 | 224 |
| 6 | git40 | 06:14:16 | 06:12:30* | 06:41:09 | 06:44:49 | 1939* | 220 |
| 7 | git46 | 06:14:24 | 06:15:58‡ | 06:41:12 | 06:44:52 | 1734 | 220 |
| 8 | git50 | 06:14:32 | 06:15:58‡ | 06:41:16 | 06:44:56 | 1738 | 220 |
| 9 | git48 | 06:14:29 | 06:17:10 | 06:41:21 | 06:45:01 | 1671 | 220 |
| 10 | git38 | 06:14:13 | 06:09:38*‡ | 06:41:32 | 06:45:12 | 2134* | 220 |
| 11 | git43 | 06:14:20 | 06:11:51* | 06:41:48 | 06:45:25 | 2014* | 217 |
| 12 | git32 | 06:22:38 | 06:37:08 | 06:41:51 | 06:45:30 | 502 | 219 |
| 13 | git42 | 06:22:43 | 06:12:49* | 06:41:53 | 06:45:34 | 1965* | 221 |
| 14 | git35 | 06:22:41 | 06:37:05 | 06:41:59 | 06:45:40 | 515 | 221 |
| 15 | git33 | 06:22:39 | 06:37:29 | 06:42:03 | 06:45:47 | 498 | 224 |

* sanity failure: relayed READY predates the row's filing (D), so the nominal READY->done
is inflated by at least the carryover (filed - READY: 106-594 s) and must not enter any
cohort statistic. ‡ READY tie: both allocation lines relay the same fused second, which
cannot order the pair; their landed stamps and done seconds can, and both orders agree.

Derived wave numbers (all stdlib, this run): landed span **93 s**
(06:40:30Z-06:42:03Z), allocated done span **96 s** (06:44:11Z-06:45:47Z — exactly
the brief's sweep window), span difference **+3 s** (the first positive in this
seat's chain: -137 s wave255, -37 s wave259, -300 s wave266); landed order equals
done order at all 15 positions, so the flip preserves order, but landed->done lags
no longer fall monotonically — they ripple between 217 s and 235 s (positions 1-15:
221, 222, 226, 235, 224, 220, 220, 220, 220, 220, 217, 219, 221, 221, 224)
because the done span now slightly exceeds the landed span. The 8 sanity-passing
READY->done values split by READY band, not by lander sweep: fill17 (git32, git33,
git35; READY 06:37:05Z-06:37:29Z) runs 498-515 s (median 502 s, span 17 s); fill20c
(git45, git46, git48, git49, git50; READY 06:15:58Z-06:17:30Z) runs 1631-1738 s
(median 1671 s, span 107 s); the empty gap between the clusters is ~1116 s
(515 s -> 1631 s) and no seat falls in it. The pooled median over the 8 would sit in
that gap and describe neither centre. git45's 1631 s is the lowest value in the
fill20c cluster, 40 s below its median: git45 READY'd second in that cluster
(06:17:04Z, after the git46/git50 tie at 06:15:58Z) and landed 2nd of 15, so its
low READY->done is READY-position arithmetic, not a seat speed. Its READY->landed
leg (1409 s) is the 2nd-lowest of the 5 fill20c values (1409, 1412, 1451, 1514,
1518 s; median 1451 s) and again tracks READY position. Against this seat's wave266
reading (READY->done 2986 s, READY->landed 2685 s, landed->done 301 s, pre-READY
1756 s), every leg shrank (READY->done -1355 s, READY->landed -1276 s,
landed->done -79 s, pre-READY -1595 s): the wait moved out of both the pre-READY and
post-READY legs because the drain is 15 seats in 93 s instead of 20 seats in 387 s
— but both readings are sweep-position arithmetic (F3/F4), so neither growth nor
shrinkage is a seat reading.

## Findings

**F1 — The sanity gate fails seven times in one direction: a clean sweep does not retire it.**
Wave259 passed `filed <= READY <= landed` 25/25; wave266 failed it twice in
opposite directions (git10 1887 s before filing, git18 90 s after landing); this
wave fails it seven times the same way — git31, git36, git38, git39, git40, git42
and git43 all carry a READY second 106-594 s before their own filing, inflating
their nominal READY->done to 1939-2134 s against the sanity-passing band of
498-1738 s. All 15 rows still pass `READY <= landed`, so the defect is purely on
the filing side: relayed READY seconds that predate the rows that supposedly
produced them. The check costs one comparison against clocks the brief already
relays, and it is the only thing standing between a reader and seven invented
latencies. It stays a gate on every wave, permanently, and this wave is the worst
in this seat's chain so far.

**F2 — One sweep, two READY clusters: the pooled READY->done centre describes neither.**
The lander drained 15 rows in one continuous 93 s landed series (order identity
15/15, span difference +3 s), but the builders' READY seconds sit in two bands 420 s
apart in wall clock (fill17 06:37, fill20c 06:15-06:17), so READY->done splits
into 498-515 s (fill17, median 502 s) and 1631-1738 s (fill20c, median 1671 s)
with an empty ~1116 s gap. The pooled median over the 8 sanity-passing rows would
land in that gap and overstate every fill17 row by ~1100 s and understate every
fill20c row by ~100 s. Any cross-seat or cross-wave latency comparison must split
on the READY band (or the fill wave) first; the sweep that lands them together does
not make them one cohort for timing. git45's 1631 s is the lowest fill20c value
because it READY'd second-latest in that band, not because it is fast.

**F3 — READY->done is a point value, and 86.4% of its wait sits before the landed commit.**
READY second (06:17:04Z, B) and done second (06:44:15Z, B) are both relayed, so
READY->done = 1631 s = READY->landed 1409 s (M clock 06:40:33Z) + landed->done
222 s, closing exactly (E12). The stamps prove *where* the wait sits, not why: the
23m29s READY->landed leg is the 2nd-lowest of the 5 fill20c values (1409, 1412,
1451, 1514, 1518 s) because git45 landed 2nd of 15, behind only the 3 s gap to
git36. Quoting the 222 s lag as "the landing wait" understates the leg by 1409 s;
the two sub-legs need their own stamps.

**F4 — Landed order is done order, all 15 positions, but the span difference flips sign and the lags ripple.**
Landed span 93 s against an allocated done span 96 s gives a span difference of +3 s,
the first positive in this seat's chain (wave255 -137 s, wave259 -37 s, wave266
-300 s). Because the done span now slightly exceeds the landed span, the
landed->done lags no longer fall monotonically: they run 221, 222, 226, 235, 224,
220, 220, 220, 220, 220, 217, 219, 221, 221, 224 s across the 15 positions, with
a 9 s peak-to-trough ripple at position 4 (git31, 235 s) and a 3 s trough at
position 11 (git43, 217 s). git45's 222 s is "2nd landed, 2nd flip", nothing more;
no seat's lag in this wave is a speed reading. The difference from wave266 is not
magnitude alone: wave266's -300 s came with monotonic fall, this wave's +3 s does
not, so "span difference sign" is itself a diagnostic to quote alongside the number.

**F5 — First-try in the bounded sense, payload spelling clean, builder shas pruned, seven rows READY-less in validity.**
Exactly one landed commit names each of the 15 rows (E6/E10), no FIX is relayed for
git45 in this brief, and the payload spells the row id correctly at lines 6, 287
and 310 (E11) — but the gate reads hub notes, never payload text
(`superleader/land_gate.py:110-159`), so that cleanliness is luck, not enforcement.
Only 2 of 15 allocation lines relay a READY sha (git32, git48) and both prefixes are
fatal objects in this clone (E5); the other 13 relay no sha at all, so their
READY->landed legs can be timed but never byte-verified against the builder tip from
this clone. Seven rows fail the sanity gate outright, so their READY->done legs are
inflated, not zero. "First-try" for git45 is honest only in the bounded form:
"1 landed commit, FIX rounds: none in evidence, READY sha object absent, READY
second relayed conjointly."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or a tight bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Sanity-check every relayed READY second against both the row's filing and its landed stamp (`filed <= READY <= landed`) before quoting any latency, and bracket failures out by name with their nominal values flagged invalid: this wave fails the first inequality seven times (git31, git36, git38, git39, git40, git42, git43; READY 106-594 s before filing; nominal 1939-2134 s) while wave266 failed it twice and wave259 passed 25/25 — one clean wave never retires this gate, and this wave is the worst in the chain.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split the cohort on its READY band (fill wave) before quoting any median or seat ranking: fill17 READY->done 498-515 s (median 502 s) and fill20c 1631-1738 s (median 1671 s) with an empty ~1116 s gap, while the lander drained all 15 in one 93 s series (order identity 15/15); the pooled median over the 8 sanity-passing rows would sit in the gap and describe neither centre.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split READY->done at the landed stamp and quote both sub-legs: 1409 s READY->landed (86.4%) + 222 s landed->done here, closing exactly to 1631 s; quoting the second sub-leg alone understates the landing wait by the first, and quoting the first alone hides the flip lag.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Quote the span difference and its sign, plus the order identity, before any latency comparison: this wave landed span 93 s against an allocated done span 96 s (difference +3 s, the first positive in this seat's chain) with landed order identical to done order at 15 of 15 positions, so landed->done lags ripple 217-235 s instead of falling monotonically and no seat's number is a speed reading.** | 5 | 4 | 4 | 4 | **17** |
| 5 | **Stamp the pre-READY share beside READY->done (9.0% here) and name its claim/work split NIC until a claim second is relayed; relay the READY sha and second on every allocation line (only 2 of 15 lines relay a sha here, both fatal in clone, git45 relays none; seven rows fail the sanity gate and two READY ties exist); grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" + READY sha object present/absent — never bare "first-try".** | 5 | 4 | 3 | 4 | **16** |

**Winner: rule 1 (20/20) — DO THIS FIRST: run both sanity inequalities on every
relayed READY before any latency is quoted, because this wave is the first in this
seat's chain to fail the first inequality seven times in one direction — seven
rows whose READY second (06:09-06:12Z) arrives 106-594 s before their own filing
(06:14-06:22Z), inflating their nominal READY->done to 1939-2134 s against a
true sanity-passing band of 498-1738 s. Wave259 passed 25/25 and wave266 failed
twice, so neither a clean wave nor a lightly dirty one retires the gate; the
moment it is skipped, seven of fifteen latencies are inventions.** Rule 2 lands
next: it keeps the pooled centre honest by naming the two READY bands and the
empty gap instead of one range. Rule 3 locates this row's wait (86.4% before the
landed commit, not in the 222 s flip lag). Rule 4 keeps the +3 s arithmetic and
its sign change visible before any seat comparison. Rule 5 closes the remaining
relay gaps this brief exposes (no sha on the git45 line; 0 of 2 relayed sha
objects in clone; seven sanity-failing rows; two shared READY seconds) and stops
"first-try" overstating a row whose FIX absence is a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill15b brief (row t_2612130654586c3a1a, cycle268): 15 allocations with done seconds (git45 done 06:44:15Z, SEEN+READY 06:17:04Z), READY seconds for all 15 seats (git36/git38 and git46/git50 tied), READY shas for git32/git48, probes 06:49:31Z/06:52:02Z OPEN=0, scoped landed >=1343 (cycle268) | 2026-12-13 | data (0d) | E3/E4/E5/E9/E12/E13; wave table; F1-F5 |
| S2 | git replay this session at HEAD `a987ceb1`: landed commit `c257d0ff610044c13db7a95c2ceda7cb8f2be4f5` (parent `1c612fa6edb7`, author == committer 2026-12-13T01:40:33-05:00 = 2026-12-13T06:40:33Z, 1 file +321), blob `360ef79e0ee0` == HEAD blob, 0-line diff, ancestor exit 0, 2 relayed READY sha prefixes fatal, exactly 1 `--all --grep` hit per allocated row, landed stamps for all 15 allocated rows | 2026-12-13 | tool (60d) | E6/E7/E8/E10; wave table; F1, F3, F4, F5 |
| S3 | method: the audited row's own landed payload — `studies/git45-wave266-landing-1212.md` (landed commit `c257d0ff`, study date 2026-12-13): header line 6 and source S1 line 289 row spelling, its 2685 s + 301 s split, -300 s span difference, 20/20 order identity, 2 sanity failures and 16-seat main cluster reused and re-measured here | 2026-12-13 | method (2y) | E5/E11; F1, F2, F3, F4, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git45-wave259-landing-1212.md` (landed commit `834b6c4`, study date 2026-12-13, the payload the wave266 row audited); the chain this file extends | 2026-12-13 | method (2y) | chain form; F2, F3 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers, pytest tail `:530-531`, sha from `git rev-parse HEAD` `:532`, `notes_of` drops `at` `:102-106`, brief-not-readable note `:474`, BURST note `:527` | 2026-12-12 | tool (60d) | E2/E3/E4; provenance tiers |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-159` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E10; F5 |
| S7 | method: READY->LANDED latency bounds at a stated freeze — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | F1, F3; ranking |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above, recomputed this session | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold and every method source inside the 2-year
threshold at the 2026-12-13 reference date; no number above rests on an invented
timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave268-landing-1212.md` -> **23** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave268-landing-1212.md` -> exit 0, `dated=18 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 84.55s** (exit 0, measured this session; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130654586c3a1a`; sha to be recorded on the row note after
the commit that adds this file alone (one file added; pre-existing `opencode.json`
harness edit left uncommitted and unstaged). CHECK output: brief CHECK **23** >= 5
required; freshness exit 0 `dated=18` no STALE; full suite **5093 passed, 4 skipped,
312 xfailed in 84.55s** (exit 0). Those outputs go on the row note with this READY,
per Done-when 3.

## FILES

- studies/git45-wave268-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).