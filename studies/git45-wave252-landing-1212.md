# git45 wave252 landing 1212: auditing my own fill20b row t_261213021049d0d323 (the wave249 study) — SEEN+READY 02:30:37Z, squash `a7c4587` 02:41:19Z, done 02:44:11Z — READY->done 814 s as a point (642 s READY->squash + 172 s squash->done, closing exactly), position 11 of 15 in both squash and done order, filed->done 2002 s with 59.3% pre-READY, squash span 63 s collapsing to a 41 s done span (span difference -22 s) with squash order identical to done order at all 15 positions, and git43's todo READY predating its filing by 2426 s excluded from every cohort READY statistic

Study date: 2026-12-13
Seat: git45 · Audited row: t_261213021049d0d323 (SL-GOAL fill20b study row, cycle249
replacement; its payload is `studies/git45-wave249-landing-1212.md`) · This (fill15)
row: t_26121302524961211b
Slug: `git45-wave252-landing-1212` · File: `studies/git45-wave252-landing-1212.md`
Vehicle landed by the audited row: `studies/git45-wave249-landing-1212.md` (squash
`a7c4587a90d30d69ebbbe87ba815082ddda082ae`, 1 file +280 -0)

## Stand-down (Done-when 0, measured 2026-12-13T03:04:43Z this run)

`test -e studies/git45-wave252-landing-1212.md` -> ABSENT before this row's first write
(`ls` No such file or directory, this session); no `*wave252*` file exists in
`studies/`. No row landed this slug first, so nothing is stood down and this file is
written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill15 brief (cycle252 replacements);
  burst_lander landed git rows (done_at 02:43:41Z-02:44:22Z) zeroing the fifteen seats
  allocated below; leader probes 2026-12-13T02:47:23Z and 2026-12-13T02:49:52Z each
  OPEN=0; scoped landed >=1140 (cycle252). Allocation for this seat: audited row done
  02:44:11Z, "(SEEN+READY 02:30:37Z) [fill20b]".
- Repo freeze (tier M): HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z, the git34 wave249 squash); the audited
  squash `a7c4587` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0, measured
  this run).
- Wall-clock freeze (tier M): 2026-12-13T03:04:43Z (`date -u`, read this session before
  the first edit to this file).
- Audited row's clocks: filed 2026-12-13T02:10:49Z (D, row-id digits `261213021049`);
  SEEN+READY relayed conjointly at 02:30:37Z (B); squash 02:41:19Z (M); done
  02:44:11Z (B).
- This row's clocks: filed 2026-12-13T02:52:49Z (D, row-id digits `261213025249`);
  518 s after the audited row's done, 177 s after probe 2.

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
only file, as in `studies/git45-wave249-landing-1212.md:47-52`; no claim is made that
the named door test passes.

- ASKS: audit my own just-landed row t_261213021049d0d323 — note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, its place in
  the wave252 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave240 -> wave249 payload -> this file)
  and the span-difference method instead of rebuilding them. What is new here: (a) a
  15-seat cohort whose squash order is again identical to its done order at all 15
  positions, but with a much smaller span difference (-22 s, vs -81 s in wave249), so
  the lag fall is smaller and less visible; (b) git43's relayed READY is a todo
  carryover (01:30:19Z, sha `ad308ecca962`, [fill5e]) that predates its own filing
  (02:10:45Z) by 2426 s — including it as a point value would wreck every cohort READY
  statistic, so it is bracketed out below; (c) this seat's READY->done halved against
  its wave249 reading (814 s vs 1773 s; READY->squash 642 s vs 1559 s) at the same
  time as the cohort median halved (838 s excl. git43 vs ~1780 s), so the drop reads
  as a wave effect, not a seat effect; (d) no READY-second ties this wave, but only
  3 of 15 allocation lines relay a READY sha and none of the 4 relayed sha objects
  (incl. git43's todo sha) exists in this clone.
- DATA: (a) brief clocks (B): audited row SEEN+READY 02:30:37Z (no READY sha relayed
  on the git45 allocation line), done 02:44:11Z; READY shas relayed for git32
  (`8051b83c575f`), git39 (`d3836a0ec7c1`) and git40 (`c259aaab0c7e`), and a todo
  READY for git43 (01:30:19Z, `ad308ecca962`); the other 14 allocations' READY seconds
  and done seconds tabled below; probes 02:47:23Z/02:49:52Z OPEN=0; scoped landed
  >=1140 cycle252; (b) measured in this clone (M): squash `a7c4587a90d3` (parent
  `1982a010c60e` = git44, author == committer = landing bot, both
  2026-12-12T21:41:19-05:00 = 2026-12-13T02:41:19Z, 1 file +280), blob `26b8dcdcccbad` at
  `a7c4587` == blob at HEAD for the wave249 file (0-line diff, ancestor exit 0), the 4
  relayed READY sha prefixes all fatal (`git cat-file` exit 128), exactly 1
  `--all --grep` hit for the row, and a git-measured squash stamp for each of the 15
  allocated rows; (c) code form: `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave252 table for the 15 allocated seats with squash stamps, span difference,
  and the git43 carryover READY bracketed out; (4) chain decomposition (filed /
  READY / squash / done, shares named); (5) first-try bounded negative; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite via checker.
- DONE-10/10: stand-down measured, evidence table tiered, wave252 table (15 seats,
  span difference -22 s, order identity 15/15, git43 anomaly named), READY->done
  814 s point-valued with split closure (642 + 172), >=5 dated sources, ranked
  conclusion (first = do first), only this studies file added.

## Question

My fill20b row t_261213021049d0d323 — the row that wrote this seat's wave249 study —
reached SEEN+READY at 02:30:37Z and flipped done at 02:44:11Z in the cycle252
tranche sweep. What does its note chain prove, how long was READY->LANDED and where
inside it did the wait sit, was it first-try or FIX rounds, where did it sit in the
15-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 814 s as a *point value* (the brief relays
the fused SEEN+READY second), split 642 s READY->squash (78.9%, M clock 02:41:19Z)
+ 172 s squash->done, closing exactly; 59.3% of filed->done (1188 s of 2002 s) is
pre-READY wait whose claim/work split is NIC; squash order equals done order at all
15 positions and the squash span 63 s collapses to a 41 s done span (span
difference -22 s), so git45's 172 s lag at position 11 of 15 is arithmetic, not a
seat reading; and there is no FIX round in evidence — one landed commit names the
row (E9). The one cohort number that must not be quoted raw is git43's: its todo
READY (01:30:19Z) predates its filing (02:10:45Z), so its nominal 4416 s
READY->done is a carryover artifact, excluded from every statistic below.

## Evidence table — audited row t_261213021049d0d323

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:10:49Z (row-id digits `261213021049`) | D | the row existed from that instant | when git45 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone, `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git45 allocation line | NIC | the claim sits between filing and the SEEN note, by construction | the claim second; the claim/work split of the 1188 s pre-READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | none relayed for git45 on this allocation line; the brief's generic 404-mirror note names other BURST rows (fill20b/fill3g/fill22 briefs), not this one | B (absence) + NIC | no mirror wait is relayed on this row's chain | that no attempt failed unrelayed; the form exists (`burst/supervisor.py:527` BURST note, `:36` `STALL_S` = 7*60 s) |
| E4 | SEEN note | separate instant n/p; relayed conjointly with READY at 02:30:37Z ("SEEN+READY 02:30:37Z") | B (conjoint) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`, pytest tail at `:530-531`); a fused second is that code's normal shape | SEEN's own second or its pytest tail text (hub-side only) |
| E5 | READY note | at 2026-12-13T02:30:37Z, no sha relayed on this brief's git45 line; the payload's own READY stanza (`studies/git45-wave249-landing-1212.md:269-274`) names branch `burst/t_261213021049d0d323` and states the sha is to be recorded on the row note after the commit. Three sibling lines do relay shas (git32 `8051b83c575f`, git39 `d3836a0ec7c1`, git40 `c259aaab0c7e`); all 4 relayed prefixes incl. git43's todo sha fail `git cat-file` (exit 128) in this clone | B (at) + P (stanza) + M (cat-file) | a READY was posted at that second; relayed builder shas do not survive in this clone | the builder tip's bytes (branch pruned; lander rewrites); whether the hub READY sha was the first-add commit or a follow-up tip |
| E6 | Builder commits | exactly 1 commit in `git log --all --grep=t_261213021049d0d323` (the squash, E7) | M | no second landed commit names this row | the builder's pre-squash commit count/seconds (branch pruned; lander rewrites) |
| E7 | Landed squash | `a7c4587a90d30d69ebbbe87ba815082ddda082ae`, parent `1982a010c60e` (git44 wave249), author == committer = landing bot, both 2026-12-12T21:41:19-05:00 = 2026-12-13T02:41:19Z, 1 file +280 -0 (`studies/git45-wave249-landing-1212.md`) | M | the row's payload, identity, single file, and position 11 of 15 in the squash series | the builder head; the push instant |
| E8 | Squash equivalence | blob `26b8dcdcccbad79d1c66ff4dc88ffc0746e3d1c5` at `a7c4587` == blob at HEAD for the wave249 file; `git diff a7c4587 HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-rewrite bytes (pruned, E5) |
| E9 | LANDED note / done_at | squash `a7c4587`, at 2026-12-13T02:44:11Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 172 s | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 squash names the row (E6/E7); this fill15 brief relays no FIX for git45 | M + B | a bounded negative for a FIX round (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E11 | Payload row-id spelling | payload lines 6, 246 and 269 all spell `t_261213021049d0d323`, matching the landed subject and the branch name | M (grep) | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E12 | Chain latencies | filed->READY 1188 s (19m48s); READY->squash 642 s (10m42s); squash->done 172 s; READY->done 814 s (13m34s); filed->done 2002 s (33m22s) | B + D + M | every leg is a point value; pre-READY share 59.3%, READY->squash share of READY->done 78.9%; the split 642 + 172 reproduces 814 exactly | the split of filed->READY into claim/work (NIC, E2) |
| E13 | Refill leg (this fill15 row) | done 02:44:11Z -> probe 02:47:23Z (192 s, OPEN=0) -> probe 02:49:52Z (341 s after done, 149 s after probe 1) -> this row filed 02:52:49Z (D) = 518 s after done, 177 s after probe 2 | B + D | the fill15 wave was filed 177 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave252 position — 15 allocated seats (squash order = done order)

Tier B READY/done seconds from this brief's allocation lines, tier M squash stamps
from this clone (converted from `-05:00`), tier D filing from row-id digits;
latencies recomputed with stdlib `datetime` this run. All 15 seats relay a READY
second, but git43's is a todo carryover (filed->READY = -2426 s, impossible for this
row) and is bracketed out of the cohort statistics; the 15 are the allocated zeroed
seats, not a claimed complete wave census.

| Pos | Seat | Filed (D) | READY (B) | Squash (M) | Done (B) | READY->done s | Squash->done s |
|---|---|---|---|---|---|---:|---:|
| 1 | git32 | 02:10:32 | 02:27:17 | 02:40:26 | 02:43:41 | 984 | 195 |
| 2 | git40 | 02:10:42 | 02:27:39 | 02:40:32 | 02:43:45 | 966 | 193 |
| 3 | git39 | 02:10:40 | 02:28:06 | 02:40:37 | 02:43:50 | 944 | 193 |
| 4 | git37 | 02:10:37 | 02:29:14 | 02:40:46 | 02:43:53 | 879 | 187 |
| 5 | git43 | 02:10:45 | 01:30:19* | 02:41:00 | 02:43:55 | 4416* | 175 |
| 6 | git31 | 02:10:30 | 02:29:48 | 02:41:06 | 02:43:58 | 850 | 172 |
| 7 | git41 | 02:10:43 | 02:30:02 | 02:41:09 | 02:44:01 | 839 | 172 |
| 8 | git47 | 02:10:52 | 02:30:03 | 02:41:11 | 02:44:04 | 841 | 173 |
| 9 | git38 | 02:10:38 | 02:30:09 | 02:41:13 | 02:44:06 | 837 | 173 |
| 10 | git44 | 02:10:47 | 02:30:30 | 02:41:17 | 02:44:09 | 819 | 172 |
| 11 | **git45** | **02:10:49** | **02:30:37** | **02:41:19** | **02:44:11** | **814** | **172** |
| 12 | git36 | 02:10:35 | 02:30:55 | 02:41:21 | 02:44:14 | 799 | 173 |
| 13 | git48 | 02:10:53 | 02:31:08 | 02:41:23 | 02:44:16 | 788 | 173 |
| 14 | git46 | 02:10:50 | 02:31:29 | 02:41:27 | 02:44:20 | 771 | 173 |
| 15 | git34 | 02:10:34 | 02:32:09 | 02:41:29 | 02:44:22 | 733 | 173 |

* git43 READY relayed as "SEEN+READY in todo 01:30:19Z sha `ad308ecca962` [fill5e]":
a prior-row carryover, 2426 s before this row's filing. Its READY->done 4416 s is
arithmetic on a mismatched pair, not this row's landing wait.

Derived wave numbers (all stdlib, this run): squash span **63 s**
(02:40:26Z-02:41:29Z), done span **41 s** (02:43:41Z-02:44:22Z), span difference
**-22 s**; squash order equals done order at all 15 positions, so squash->done lags
fall 195 s -> 173 s (first-to-last) by span arithmetic alone, with one +2 s ripple
at git47 (172 s -> 173 s at positions 7-8) that the order identity absorbs.
Excluding git43's carryover, the 14 READY seconds span **292 s**
(02:27:17Z-02:32:09Z) with no ties, and READY->done runs 733-984 s (median 838 s,
the mean of the middle pair 837/839); including git43 the READY span is 3710 s and
the range tops at 4416 s. git45's 814 s sits 24 s under that median and its 172 s
lag is position 11 of 15 in both orders by construction. Against this seat's
wave249 reading (READY->done 1773 s, cohort median ~1780 s), both the seat and the
cohort halved — a wave-level change, not a git45 change.

## Findings

**F1 — READY->done is a point value, and 78.9% of its wait sits before the squash.**
READY second (02:30:37Z, B) and done second (02:44:11Z, B) are both relayed, so
READY->done = 814 s = READY->squash 642 s (M clock 02:41:19Z) + squash->done
172 s, closing exactly (E12). The stamps prove *where* the wait sits, not why: the
10m42s READY->squash leg is well under this seat's wave249 leg (1559 s,
`studies/git45-wave249-landing-1212.md:99-100`), and the squash->done leg is also
shorter (172 s vs 214 s). Quoting the 172 s lag as "the landing wait" understates
the leg by 642 s; the two sub-legs need their own stamps.

**F2 — Squash order is done order, all 15 positions; the lag fall is span arithmetic.**
Squash span 63 s collapses to a 41 s flip window (span difference -22 s, exactly
the 195 s -> 173 s first-to-last lag fall), and the flip preserves squash order
perfectly — including git43, whose READY second is unusable but whose squash stamp
(02:41:00Z, position 5) still orders it. git45's 172 s is "11th squash, 11th flip",
nothing more; no seat's lag in this wave is a speed reading. The difference from
wave249 is only magnitude: -81 s there, -22 s here.

**F3 — The largest leg is pre-READY (59.3%), and git43 proves a relayed READY can predate its row.**
Filed->done is 2002 s; 1188 s elapsed before the fused SEEN+READY second, with no
claim second or BURST/MIRROR note relayed for git45 (E2/E3), so that leg cannot be
split into claim/work/stall from evidence in this clone. The cohort adds a sharper
warning: git43's brief-relayed READY (01:30:19Z, "in todo", [fill5e] sha
`ad308ecca962`) is 2426 s *before* its filing (02:10:45Z, D). Quoted raw, it
inflates the READY span from 292 s to 3710 s and READY->done from a 733-984 s band
to a false 4416 s outlier. A READY second is a point value only after it passes
`filed <= READY <= squash`; git43's fails the first inequality and must be named a
carryover, not averaged.

**F4 — No READY ties this wave, but READY shas are still mostly unrelayed and never in-clone.**
Unlike wave249 (two exact fused-second ties), all 14 usable READY seconds here are
distinct, so no tiebreak is needed. The sha leg is worse, not better: only git32,
git39 and git40 relay a READY sha on their allocation lines (git45 relays none, as
in wave249), and all four relayed prefixes — those three plus git43's todo sha —
are fatal objects in this clone (E5). The READY->squash leg can therefore be timed
but never byte-verified against the builder tip from this clone; the squash stamp
is the only in-clone landing clock.

**F5 — First-try in the bounded sense, payload spelling clean, builder sha pruned.**
Exactly one landed commit names this row (E6/E10), no FIX is relayed for git45 in
this brief, and the payload spells the row id correctly at lines 6, 246 and 269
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
| 1 | **Sanity-check every relayed READY second against the row's own filing and squash (`filed <= READY <= squash`) before quoting any latency, and bracket out carryover READYs by name: git43's todo READY (01:30:19Z) predates its filing by 2426 s, and quoting it raw inflates the wave READY span 292 s -> 3710 s and invents a 4416 s READY->done against a true 733-984 s band.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->done at the squash stamp and quote both sub-legs: 642 s READY->squash (78.9%) + 172 s squash->done here, closing exactly to 814 s; quoting the second sub-leg alone understates the landing wait by the first.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Quote the span difference and the order identity before any latency comparison: wave252 squash span 63 s -> done span 41 s (difference -22 s) with squash order identical to done order at 15 of 15 positions, so lags fall 195 s -> 173 s by construction and no seat's number is a speed reading.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Stamp the pre-READY share beside READY->done (59.3% here) and name its claim/work split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 5 | **Relay the READY sha on every allocation line, grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" + READY sha object present/absent — never bare "first-try"; and grep the payload row id against the branch name before READY, since the gate reads notes, not payload text.** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: check `filed <= READY <= squash` on every
relayed READY second before it enters any wave statistic, because git43's todo
carryover is the one number in this brief that is wrong as relayed for its own row,
it silently corrupts spans, ranges and medians if averaged in, and the check costs
one subtraction the fleet already performs for every other leg.** Rule 2 lands next:
it is what locates this row's wait (78.9% before the squash, not in the 172 s flip
lag). Rule 3 keeps the -22 s arithmetic visible before any seat comparison. Rule 4
keeps the 59.3% pre-READY share visible. Rule 5 closes the remaining relay gaps this
brief exposes (no sha on the git45 line; 0 of 4 relayed sha objects in clone) and
stops "first-try" overstating a row whose FIX absence is a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill15 brief (row t_26121302524961211b, cycle252): 15 allocations with done seconds (git45 done 02:44:11Z, SEEN+READY 02:30:37Z), READY seconds for all 15 seats, READY shas for git32/git39/git40, git43 todo READY 01:30:19Z, probes 02:47:23Z/02:49:52Z OPEN=0, scoped landed >=1140 (cycle252) | 2026-12-13 | data (0d) | E3/E4/E5/E9/E12/E13; wave table; F1-F4 |
| S2 | git replay this session at HEAD `fead2d08`: squash `a7c4587a90d30d69ebbbe87ba815082ddda082ae` (parent `1982a010c60e`, author == committer 2026-12-12T21:41:19-05:00 = 2026-12-13T02:41:19Z, 1 file +280), blob `26b8dcdcccbad` == HEAD blob, 0-line diff, ancestor exit 0, 4 relayed READY sha prefixes fatal, exactly 1 `--all --grep` hit for the row, squash stamps for all 15 allocated rows | 2026-12-13 | tool (60d) | E6/E7/E8/E10; wave table; F1, F2, F4, F5 |
| S3 | method: the audited row's own landed payload — `studies/git45-wave249-landing-1212.md` (squash `a7c4587`, study date 2026-12-13): header line 6, source S1 line 246 and READY stanza lines 269-274 row spelling/sha form, its 1559 s + 214 s split, -81 s span difference and 20/20 order identity reused and re-measured here | 2026-12-13 | method (2y) | E5/E11; F1, F2, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git45-wave240-landing-1212.md` (squash `e5cc6b3`, 2026-12-13T01:57:06Z, the payload the wave249 row audited); the chain this file extends | 2026-12-13 | method (2y) | chain form; F1 |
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

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave252-landing-1212.md` -> **24** (>= 5, Done-when 1; measured this session via the checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave252-landing-1212.md` -> exit 0, `dated=18 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session via the checker sub-agent).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 193.30s** (exit 0, measured this session via the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121302524961211b`; sha to be recorded on the row note after
the commit that adds this file alone (one file added; pre-existing `opencode.json`
harness edit left uncommitted and unstaged). CHECK output: brief CHECK **24** >= 5
required; freshness exit 0 `dated=18` no STALE; full suite **5093 passed, 4 skipped,
312 xfailed in 193.30s** (exit 0). Those outputs go on the row note with this READY,
per Done-when 3.

## FILES

- studies/git45-wave252-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).
