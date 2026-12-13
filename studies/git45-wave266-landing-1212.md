# git45 wave266 landing 1212: auditing my own fill25 row t_261213044748d86004 (the wave259 study) — SEEN+READY 05:17:04Z, landed commit `d55f286c` 06:01:49Z, done 06:06:50Z — READY->done 2986 s as a point (2685 s READY->landed + 301 s landed->done, closing exactly), position 16 of 20 in both landed and done order, filed->done 4742 s with 37.0% pre-READY, landed span 387 s collapsing to an 87 s done span (span difference -300 s) with landed order identical to done order at all 20 positions, a 16-seat main READY cluster (READY->done 2969-3045 s, median 3018.5 s) bracketed by two sanity-failing relayed READYs — git10 predating its filing by 1887 s and git18 postdating its landed stamp by 90 s — so wave259's clean 25/25 sanity pass did not retire the gate

Study date: 2026-12-13
Seat: git45 · Audited row: t_261213044748d86004 (SL-GOAL fill25 study row, cycle259
replacement; its payload is `studies/git45-wave259-landing-1212.md`) · This (fill20c)
row: t_2612130614238f9fcb
Slug: `git45-wave266-landing-1212` · File: `studies/git45-wave266-landing-1212.md`
Vehicle landed by the audited row: `studies/git45-wave259-landing-1212.md` (landed
commit `d55f286cd3e6825867a2d07887dc603411679b60`, 1 file +323 -0)

## Stand-down (Done-when 0, measured 2026-12-13T06:21:27Z this run)

`test -e studies/git45-wave266-landing-1212.md` -> ABSENT before this row's first write
(measured this session); no `*wave266*` file exists in `studies/` of this clone. No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill20c brief (cycle266 replacements);
  burst_lander landed git rows (done_at 06:05:43Z-06:07:10Z), zeroing the twenty
  seats allocated below; leader probes 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z
  each OPEN=0 with an identical zero-set; scoped landed >=1289 (cycle266). Allocation
  for this seat: audited row done 06:06:50Z, "(SEEN+READY 05:17:04Z) [fill25]".
- Repo freeze (tier M): HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer
  2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z); the audited landed commit
  `d55f286c` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0, measured
  this run).
- Wall-clock freeze (tier M): 2026-12-13T06:21:15Z (`date -u`, read this session before
  the first edit to this file).
- Audited row's clocks: filed 2026-12-13T04:47:48Z (D, row-id digits `261213044748`);
  SEEN+READY relayed conjointly at 05:17:04Z (B); landed commit 06:01:49Z (M); done
  06:06:50Z (B).
- This row's clocks: filed 2026-12-13T06:14:23Z (D, row-id digits `261213061423`);
  453 s after the audited row's done, 197 s after probe 2.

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
only file, as in `studies/git45-wave259-landing-1212.md:46-51`; no claim is made that
the named door test passes.

- ASKS: audit my own just-landed row t_261213044748d86004 — note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, its place in
  the wave266 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave252 payload -> wave255 payload ->
  wave259 payload -> this file) and its evidence-table form instead of rebuilding
  them. What is new here: (a) the relayed-READY sanity check that passed 25/25 in
  wave259 fails this wave in both directions — git10's READY predates its filing by
  1887 s and git18's READY postdates its landed stamp by 90 s — so the check is a
  permanent gate, not a one-wave finding; (b) the 16 sanity-passing relayed READYs
  form one tight cluster (READY 05:15:02Z-05:17:30Z, READY->done 2969-3045 s, span
  76 s, median 3018.5 s), unlike wave259's two clusters with a 418 s empty gap;
  (c) the landed span collapses harder than any prior wave in this chain (387 s ->
  87 s, span difference -300 s, lags falling monotonically 525 s -> 225 s) with
  landed order still identical to done order at every position (20/20); (d) only
  4 of 20 allocation lines relay a READY sha and all 4 are fatal objects in this
  clone, git4/git5 relay no READY second at all, and git46/git50 share one READY
  second (05:15:58Z).
- DATA: (a) brief clocks (B): audited row SEEN+READY 05:17:04Z (no READY sha relayed
  on the git45 allocation line), done 06:06:50Z; READY shas relayed for git10
  (`b099be323ab1`), git34 (`36a103796c1d`), git37 (`2bdcc9adc5e1`) and git48
  (`beb3066d4307`); the other allocations' READY and done seconds tabled below;
  probes 06:08:09Z/06:11:06Z OPEN=0; scoped landed >=1289 cycle266; (b) measured in
  this clone (M): landed commit `d55f286cd3e6` (parent `2d3061b11876` = git37
  wave259, author == committer, both 2026-12-13T01:01:49-05:00 = 2026-12-13T06:01:49Z,
  1 file +323), blob `d226ff02b1d0` at `d55f286c` == blob at HEAD for the wave259
  file (0-line diff, ancestor exit 0), the 4 relayed READY sha prefixes all fatal
  (`git cat-file` exit 128), exactly 1 `--all --grep` hit for each of the 20 allocated
  rows, and a git-measured landed stamp for each of the 20 rows; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `superleader/land_gate.py:110-159`
  `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave266 table for the 20 allocated seats in landed order with stamp spans, the
  main-cluster split, the two sanity failures and the tie named; (4) chain
  decomposition (filed / READY / landed / done, shares named); (5) first-try bounded
  negative; (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite via checker.
- DONE-10/10: stand-down measured, evidence table tiered, wave266 table (20 seats,
  span difference -300 s, order identity 20/20, main-cluster median with the two
  failures bracketed by name), READY->done 2986 s point-valued with split closure
  (2685 + 301), >=5 dated sources, ranked conclusion (first = do first), only this
  studies file added.

## Question

My fill25 row t_261213044748d86004 — the row that wrote this seat's wave259 study —
reached SEEN+READY at 05:17:04Z and flipped done at 06:06:50Z in the cycle266 tranche
sweep. What does its note chain prove, how long was READY->LANDED and where inside it
did the wait sit, was it first-try or FIX rounds, where did it sit in the 20-seat
drain, and what should the fleet do first?

Answer in its own terms: READY->done is 2986 s as a *point value* (the brief relays
the fused SEEN+READY second), split 2685 s READY->landed (89.9%, M clock 06:01:49Z)
+ 301 s landed->done, closing exactly; 37.0% of filed->done (1756 s of 4742 s) is
pre-READY wait whose claim/work split is NIC; landed order equals done order at all
20 positions and the landed span 387 s collapses to an 87 s allocated done span (span
difference -300 s), so git45's 301 s lag at position 16 of 20 is arithmetic, not a
seat reading; the 16 sanity-passing READY->done values span only 76 s (2969-3045 s,
median 3018.5 s) while the two sanity failures (git10 nominal 10527 s, git18 nominal
435 s) must be bracketed out by name before any cohort number is quoted; and there is
no FIX round in evidence — one landed commit names the row (E9). The cohort check
that reverses against wave259: wave259 passed `filed <= READY <= landed` 25/25,
wave266 fails it twice, once on each inequality.

## Evidence table — audited row t_261213044748d86004

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:47:48Z (row-id digits `261213044748`) | D | the row existed from that instant | when git45 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone, `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git45 allocation line | NIC | the claim sits between filing and the SEEN note, by construction | the claim second; the claim/work split of the 1756 s pre-READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | none relayed for git45 on this allocation line; the brief's generic mirror note names the BURST rows it superseded (fill1l/fill7e briefs; the git50 line relays "BURST404 04:11:10Z -> mirror"), not this row | B (absence) + NIC | no mirror wait is relayed on this row's chain | that no attempt failed unrelayed; the forms exist (`burst/supervisor.py:474` brief-not-readable note, `:527` BURST note) |
| E4 | SEEN note | separate instant n/p; relayed conjointly with READY at 05:17:04Z ("SEEN+READY 05:17:04Z") | B (conjoint) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`, pytest tail at `:530-531`); a fused second is that code's normal shape | SEEN's own second or its pytest tail text (hub-side only) |
| E5 | READY note | at 2026-12-13T05:17:04Z, no sha relayed on this brief's git45 line; the payload's own READY stanza (`studies/git45-wave259-landing-1212.md:310-317`) states the sha is to be recorded on the row note after the commit that adds that file alone. Four sibling lines relay shas (git10 `b099be323ab1`, git34 `36a103796c1d`, git37 `2bdcc9adc5e1`, git48 `beb3066d4307`); all 4 relayed prefixes fail `git cat-file` (exit 128) in this clone | B (at) + P (stanza) + M (cat-file) | a READY was posted at that second; relayed builder shas do not survive in this clone | the builder tip's bytes (branch pruned; lander rewrites); whether the hub READY sha was the first-add commit or a follow-up tip |
| E6 | Builder commits | exactly 1 commit in `git log --all --grep=t_261213044748d86004` (the landed commit, E7); the same count holds for each of the other 19 allocated rows | M | no second landed commit names this row (or any allocated row) | the builder's pre-landing commit count/seconds (branch pruned; lander rewrites) |
| E7 | Landed commit | `d55f286cd3e6825867a2d07887dc603411679b60`, parent `2d3061b11876` (git37 wave259), author == committer, both 2026-12-13T01:01:49-05:00 = 2026-12-13T06:01:49Z, 1 file +323 -0 (`studies/git45-wave259-landing-1212.md`) | M | the row's payload, identity, single file, and position 16 of 20 in the landed series | the builder head; the push instant |
| E8 | Landed equivalence | blob `d226ff02b1d0d428e58c25bf9e403031a49004e8` at `d55f286c` == blob at HEAD for the wave259 file; `git diff d55f286c HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-rewrite bytes (pruned, E5) |
| E9 | LANDED note / done_at | landed commit `d55f286c`, at 2026-12-13T06:06:50Z | B (+ M for the commit) | the row left the seat at this instant; landed->done = 301 s | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landed commit names the row (E6/E7) and each of the 20 rows (E6); this fill20c brief relays no FIX for git45 | M + B | a bounded negative for a FIX round (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E11 | Payload row-id spelling | the full row id occurs in the payload at lines 6, 289 and 312 only (`grep -n`, this run), all spelling `t_261213044748d86004` and matching the landed subject | M (grep) | no header mismatch on this row | which spelling the builder's brief carried |
| E12 | Chain latencies | filed->READY 1756 s (29m16s); READY->landed 2685 s (44m45s); landed->done 301 s (5m01s); READY->done 2986 s (49m46s); filed->done 4742 s (1h19m02s) | B + D + M | every leg is a point value; pre-READY share 37.0%, READY->landed share of READY->done 89.9%; the split 2685 + 301 reproduces 2986 exactly | the split of filed->READY into claim/work (NIC, E2) |
| E13 | Refill leg (this fill20c row) | done 06:06:50Z -> probe 06:08:09Z (79 s, OPEN=0) -> probe 06:11:06Z (256 s after done, 177 s after probe 1) -> this row filed 06:14:23Z (D) = 453 s after done, 197 s after probe 2 | B + D | the fill20c wave was filed 197 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave266 position — 20 allocated seats (landed order = done order)

Tier B READY/done seconds from this brief's allocation lines, tier M landed stamps
from this clone (converted from `-05:00`), tier D filing from row-id digits;
latencies recomputed with stdlib `datetime` this run. The 20 are the allocated
zeroed seats drained in one sweep, not a claimed complete cycle266 census
(`studies/` also holds the READY remainder named in the brief). Of the 18 relayed
READY seconds, 16 pass `filed <= READY <= landed`; git10 (†) and git18 (*) fail it,
and git4/git5 relay no READY second at all. The only READY tie is git46/git50 at
05:15:58Z (‡).

| Pos | Seat | Filed (D) | READY (B) | Landed (M) | Done (B) | READY->done s | Landed->done s |
|---|---|---|---|---|---|---:|---:|
| 1 | git18 | 04:47:22 | 05:58:28* | 05:56:58 | 06:05:43 | 435* | 525 |
| 2 | git34 | 04:55:04 | 05:15:02 | 05:57:19 | 06:05:47 | 3045 | 508 |
| 3 | git44 | 04:47:46 | 05:15:17 | 05:58:04 | 06:05:55 | 3038 | 471 |
| 4 | git43 | 04:55:07 | 05:15:27 | 05:58:24 | 06:05:58 | 3031 | 454 |
| 5 | git10 | 03:42:11 | 03:10:44† | 05:58:56 | 06:06:11 | 10527† | 435 |
| 6 | git31 | 04:47:32 | 05:15:51 | 05:59:07 | 06:06:14 | 3023 | 427 |
| 7 | git50 | 04:10:25 | 05:15:58‡ | 05:59:17 | 06:06:17 | 3019 | 420 |
| 8 | git46 | 04:47:49 | 05:15:58‡ | 05:59:25 | 06:06:22 | 3024 | 417 |
| 9 | git36 | 04:47:38 | 05:15:59 | 05:59:30 | 06:06:25 | 3026 | 415 |
| 10 | git41 | 04:47:44 | 05:16:05 | 05:59:35 | 06:06:29 | 3024 | 414 |
| 11 | git38 | 04:47:40 | 05:16:14 | 05:59:41 | 06:06:31 | 3017 | 410 |
| 12 | git39 | 04:47:41 | 05:16:16 | 05:59:46 | 06:06:34 | 3018 | 408 |
| 13 | git47 | 04:47:51 | 05:16:19 | 05:59:52 | 06:06:37 | 3018 | 405 |
| 14 | git40 | 04:47:43 | 05:16:39 | 06:00:02 | 06:06:42 | 3003 | 400 |
| 15 | git37 | 04:55:06 | 05:16:43 | 06:00:26 | 06:06:46 | 3003 | 380 |
| 16 | **git45** | **04:47:48** | **05:17:04** | **06:01:49** | **06:06:50** | **2986** | **301** |
| 17 | git48 | 04:55:09 | 05:17:10 | 06:02:31 | 06:06:53 | 2983 | 262 |
| 18 | git49 | 04:47:53 | 05:17:30 | 06:02:54 | 06:06:59 | 2969 | 245 |
| 19 | git5 | 04:01:50 | — | 06:03:18 | 06:07:07 | — | 229 |
| 20 | git4 | 04:01:48 | — | 06:03:25 | 06:07:10 | — | 225 |

* git18: relayed READY 05:58:28Z is 90 s *after* its landed stamp 05:56:58Z, so
READY->landed computes to -90 s and the nominal READY->done 435 s cannot be a real
READY->done leg. † git10: relayed READY 03:10:44Z is 1887 s *before* its filing
03:42:11Z (D), so the nominal READY->done 10527 s is inflated by at least that
carryover. ‡ git46/git50 READY tie: both allocation lines relay 05:15:58Z; their
landed stamps (05:59:25Z / 05:59:17Z) and done seconds order them consistently.

Derived wave numbers (all stdlib, this run): landed span **387 s**
(05:56:58Z-06:03:25Z), allocated done span **87 s** (06:05:43Z-06:07:10Z — exactly
the brief's sweep window), span difference **-300 s**; landed order equals done
order at all 20 positions, so landed->done lags fall monotonically 525 s -> 225 s
(first-to-last), the fall being exactly the span difference, with no ripples. The
16 sanity-passing READY->done values (positions 2-4, 6-18) span only **76 s**
(2969-3045 s; median 3018.5 s) from READY seconds spanning 148 s
(05:15:02Z-05:17:30Z) — one tight cluster, no empty gap, unlike wave259's bimodal
split. The pooled median over all 18 relayed READYs is also 3018.5 s by coincidence
(the main cluster is 16 of 18), but the pooled range 435-10527 s is meaningless
while both failures stand. git45's 2986 s is the 3rd-lowest main-cluster value,
32.5 s below the main median: git45 READY'd third-latest in the cluster
(05:17:04Z, after git48/git49 only) and landed 16th, so its low READY->done is
READY-position arithmetic, not a seat speed. Its READY->landed leg (2685 s) is
14th of 16 ascending in the main cluster (2537-2724 s, median 2608.5 s), ahead of
the wave's largest landed gap (83 s, git37 06:00:26Z -> git45 06:01:49Z; the next
largest is 45 s). Against this seat's wave259 reading of its predecessor row
(READY->done 1718 s, READY->landed 1485 s, landed->done 233 s, pre-READY 1151 s),
every leg grew (READY->done +1268 s, READY->landed +1200 s, landed->done +68 s,
pre-READY +605 s): the wait grew mostly in the READY->landed leg, secondarily
pre-READY — but both readings are sweep-position arithmetic (F3/F4), so neither
growth is a seat reading.

## Findings

**F1 — The sanity gate fails again, on both inequalities: a clean wave does not retire it.**
Wave259 passed `filed <= READY <= landed` 25/25 and this chain ranked the check as
"keep the gate". Wave266 fails it twice in opposite directions: git10's relayed
READY (03:10:44Z) predates its filing (03:42:11Z, D) by 1887 s, inflating its nominal
READY->done to 10527 s; git18's relayed READY (05:58:28Z) postdates its landed stamp
(05:56:58Z, M) by 90 s, deflating its nominal READY->done to 435 s and making
READY->landed negative. Neither nominal value may enter any cohort statistic. The
check costs one comparison against clocks the brief already relays, and it is the
only thing standing between a reader and two invented latencies. It stays a gate on
every wave, permanently.

**F2 — One tight main cluster this wave: check the failure tails before quoting the centre.**
The 16 sanity-passing READY->done values span 76 s (2969-3045 s, median 3018.5 s) —
an order of magnitude tighter than wave259's per-cluster ranges. The pooled median
(3018.5 s over 18) happens to equal the main median because the failures sit one at
each tail; quoting the pooled *range* or *mean* would still be wrong by thousands of
seconds. git45's 2986 s (3rd-lowest of the 16) follows from READY'ing third-latest
in the cluster; no seat in the main cluster is measurably faster or slower than
another on READY->done. Quote "main cluster (n=16) median 3018.5 s, range
2969-3045 s" with git10/git18 bracketed by name and git4/git5 READY-less.

**F3 — READY->done is a point value, and 89.9% of its wait sits before the landed commit.**
READY second (05:17:04Z, B) and done second (06:06:50Z, B) are both relayed, so
READY->done = 2986 s = READY->landed 2685 s (M clock 06:01:49Z) + landed->done
301 s, closing exactly (E12). The stamps prove *where* the wait sits, not why: the
44m45s READY->landed leg is above this cluster's median (2608.5 s) because git45
landed 16th, behind the wave's largest landed gap (83 s) — but the whole main
cluster's READY->landed legs span only 187 s, so this is position, not pace (F4).
Quoting the 301 s lag as "the landing wait" understates the leg by 2685 s; the two
sub-legs need their own stamps.

**F4 — Landed order is done order, all 20 positions; the lag fall is exactly the span difference.**
Landed span 387 s collapses to an 87 s flip window (span difference -300 s, the
largest magnitude in this seat's chain: -137 s wave255, -37 s wave259), and the flip
preserves landed order perfectly — including git46/git50, whose shared READY second
(05:15:58Z, ‡) cannot order them but whose landed stamps and done seconds can, and
including both sanity failures, whose landed/done order is sound even though their
READY relays are not. git45's 301 s is "16th landed, 16th flip", nothing more; no
seat's lag in this wave is a speed reading. The difference from wave259 is only
magnitude: the compression is -300 s here against -37 s there.

**F5 — First-try in the bounded sense, payload spelling clean, builder shas pruned, two seats READY-less.**
Exactly one landed commit names each of the 20 rows (E6/E10), no FIX is relayed for
git45 in this brief, and the payload spells the row id correctly at lines 6, 289 and
312 (E11) — but the gate reads hub notes, never payload text
(`superleader/land_gate.py:110-159`), so that cleanliness is luck, not enforcement.
Only 4 of 20 allocation lines relay a READY sha (git10, git34, git37, git48 — the
first of them a sanity failure) and all 4 prefixes are fatal objects in this clone
(E5); git4/git5 relay no READY second at all, so their READY->done legs are NIC,
not zero. "First-try" for git45 is honest only in the bounded form: "1 landed
commit, FIX rounds: none in evidence, READY sha object absent, READY second
relayed conjointly."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or a tight bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Sanity-check every relayed READY second against both the row's filing and its landed stamp (`filed <= READY <= landed`) before quoting any latency, and bracket failures out by name with their nominal values flagged invalid: wave266 fails twice in opposite directions (git10 predates filing by 1887 s, nominal 10527 s; git18 postdates landing by 90 s, nominal 435 s) although wave259 passed 25/25 — one clean wave never retires this gate.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the cohort as its named parts, never one pooled range: the 16-seat main cluster (READY->done 2969-3045 s, median 3018.5 s), the bracketed failures (git10, git18) and the READY-less seats (git4, git5, legs NIC) — the pooled median 3018.5 s coincides with the main median only because the failures sit one at each tail, and the pooled range 435-10527 s is meaningless.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split READY->done at the landed stamp and quote both sub-legs: 2685 s READY->landed (89.9%) + 301 s landed->done here, closing exactly to 2986 s; quoting the second sub-leg alone understates the landing wait by the first, and quoting the first alone hides the flip lag.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Quote the span difference and the order identity before any latency comparison: wave266 landed span 387 s -> allocated done span 87 s (difference -300 s) with landed order identical to done order at 20 of 20 positions and lags falling monotonically 525 s -> 225 s, so no seat's number is a speed reading.** | 5 | 4 | 4 | 4 | **17** |
| 5 | **Stamp the pre-READY share beside READY->done (37.0% here) and name its claim/work split NIC until a claim second is relayed; relay the READY sha and second on every allocation line (only 4 of 20 lines relay a sha here, all 4 fatal in clone, git45 relays no sha, git4/git5 relay no READY second, git46/git50 share one READY second); grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" + READY sha object present/absent — never bare "first-try".** | 5 | 4 | 3 | 4 | **16** |

**Winner: rule 1 (20/20) — DO THIS FIRST: run both sanity inequalities on every
relayed READY before any latency is quoted, because wave266 is the first wave in
this seat's chain to fail each inequality once — git10's READY arriving 1887 s
before its own filing and git18's READY arriving 90 s after its own landing — so
even a wave preceded by a clean 25/25 pass (wave259) produces two invented
latencies (10527 s and 435 s against a true main-cluster band of 2969-3045 s) the
moment the check is skipped.** Rule 2 lands next: it keeps the pooled centre honest
by naming the cluster, the failures and the READY-less seats instead of one range.
Rule 3 locates this row's wait (89.9% before the landed commit, not in the 301 s
flip lag). Rule 4 keeps the -300 s arithmetic visible before any seat comparison.
Rule 5 closes the remaining relay gaps this brief exposes (no sha on the git45
line; 0 of 4 relayed sha objects in clone; two seats with no READY second relayed;
one shared READY second) and stops "first-try" overstating a row whose FIX absence
is a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20c brief (row t_2612130614238f9fcb, cycle266): 20 allocations with done seconds (git45 done 06:06:50Z, SEEN+READY 05:17:04Z), READY seconds for 18 seats (git46/git50 tied at 05:15:58Z; git4/git5 none), READY shas for git10/git34/git37/git48, probes 06:08:09Z/06:11:06Z OPEN=0, scoped landed >=1289 (cycle266) | 2026-12-13 | data (0d) | E3/E4/E5/E9/E12/E13; wave table; F1-F5 |
| S2 | git replay this session at HEAD `0a7a21bacc`: landed commit `d55f286cd3e6825867a2d07887dc603411679b60` (parent `2d3061b11876`, author == committer 2026-12-13T01:01:49-05:00 = 2026-12-13T06:01:49Z, 1 file +323), blob `d226ff02b1d0` == HEAD blob, 0-line diff, ancestor exit 0, 4 relayed READY sha prefixes fatal, exactly 1 `--all --grep` hit per allocated row, landed stamps for all 20 allocated rows | 2026-12-13 | tool (60d) | E6/E7/E8/E10; wave table; F1-F5 |
| S3 | method: the audited row's own landed payload — `studies/git45-wave259-landing-1212.md` (landed commit `d55f286c`, study date 2026-12-13): header line 6 and source S1 line 289 row spelling, its 1485 s + 233 s split, -37 s span difference, 25/25 order identity and 25/25 sanity pass reused and re-measured here | 2026-12-13 | method (2y) | E5/E11; F1, F3, F4, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git45-wave255-landing-1212.md` (landed commit `834b6c4`, study date 2026-12-13, the payload the wave259 row audited); the chain this file extends | 2026-12-13 | method (2y) | chain form; F3 |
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

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave266-landing-1212.md` -> **24** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave266-landing-1212.md` -> exit 0, `dated=18 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session via the checker sub-agent).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 98.28s** (exit 0, measured this session via the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130614238f9fcb`; sha to be recorded on the row note after
the commit that adds this file alone (one file added; pre-existing `opencode.json`
harness edit left uncommitted and unstaged). CHECK output: brief CHECK **24** >= 5
required; freshness exit 0 `dated=18` no STALE; full suite **5093 passed, 4 skipped,
312 xfailed in 98.28s** (exit 0). Those outputs go on the row note with this READY,
per Done-when 3.

## FILES

- studies/git45-wave266-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).
