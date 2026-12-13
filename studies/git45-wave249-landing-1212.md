# git45 wave249 landing 1212: auditing my own fill7d row t_26121300225748658e (the wave240 study) — SEEN+READY 01:31:07Z (tied with git46), squash `e5cc6b3` 01:57:06Z, done 02:00:40Z — READY->done 1773 s as a point (1559 s READY->squash + 214 s squash->done, closing exactly), position 11 of 20 in both squash and done order, filed->done 5863 s with 69.8% pre-READY, squash span 143 s collapsing to a 62 s done span (span difference -81 s) with squash order identical to done order at all 20 positions

Study date: 2026-12-13
Seat: git45 · Audited row: t_26121300225748658e (SL-GOAL fill7d study row, cycle240
replacement; its payload is `studies/git45-wave240-landing-1212.md`) · This (fill20b)
row: t_261213021049d0d323
Slug: `git45-wave249-landing-1212` · File: `studies/git45-wave249-landing-1212.md`
Vehicle landed by the audited row: `studies/git45-wave240-landing-1212.md` (squash
`e5cc6b339f9e80f1a862e8a3dfefdf4eb04fec32`, 1 file +238 -0)

## Stand-down (Done-when 0, measured 2026-12-13T02:18:30Z this run)

`test -e studies/git45-wave249-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git45-wave249-landing-1212.md` -> 0 lines; no
`*wave249*` file exists in `studies/`. No row landed this slug first, so nothing is
stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill20b brief (cycle249 replacements);
  burst_lander landed git rows (done_at 02:00:00Z-02:01:02Z) zeroing the twenty seats
  allocated below; leader probes 2026-12-13T02:04:48Z and 2026-12-13T02:07:27Z each
  OPEN=0; scoped landed >=1098 (cycle249); other open rows: READY1 pending (git5,
  READY 01:55:35Z, sole tranche-2 remainder at checker close). Allocation for this
  seat: audited row done 02:00:40Z, "(SEEN+READY 01:31:07Z) [fill7d]".
- Repo freeze (tier M): HEAD `5134f49200b3c7dba49794e5ae25cb9c43a658cf` (committer
  2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z, a Feed commit); the audited squash
  `e5cc6b3` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0, measured
  this run).
- Wall-clock freeze (tier M): 2026-12-13T02:18:30Z (`date -u`, read this session before
  the first edit to this file).
- Audited row's clocks: filed 2026-12-13T00:22:57Z (D, row-id digits `261213002257`);
  SEEN+READY relayed conjointly at 01:31:07Z (B); squash 01:57:06Z (M); done
  02:00:40Z (B).
- This row's clocks: filed 2026-12-13T02:10:49Z (D, row-id digits `261213021049`);
  609 s after the audited row's done, 202 s after probe 2.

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
only file, as in `studies/git45-wave240-landing-1212.md:48-53`; no claim is made that
the named door test passes.

- ASKS: audit my own just-landed row t_26121300225748658e — note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, its place in
  the wave249 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave228 -> wave240 payload -> this file)
  and the span-difference method instead of rebuilding them. What is new here: (a) a
  20-seat cohort whose squash order is identical to its done order at all 20
  positions (squash span 143 s -> done span 62 s, span difference -81 s), so neither
  order reads as seat speed; (b) the audited row's READY second is an exact tie
  (git45 and git46 both 01:31:07Z) resolved only by the squash stamps 5 s apart;
  (c) the READY->squash leg (1559 s, 87.9% of READY->done) is roughly double this
  seat's wave240 leg (834 s), so quoting the 214 s squash->done lag as "the landing
  wait" would hide most of it.
- DATA: (a) brief clocks (B): audited row SEEN+READY 01:31:07Z (no READY sha relayed
  on the git45 allocation line), done 02:00:40Z; the other 19 allocations' READY
  seconds (17 of 20 relayed; git3/git6/git7 relay none) and done seconds tabled
  below; probes 02:04:48Z/02:07:27Z OPEN=0; scoped landed >=1098 cycle249; (b)
  measured in this clone (M): squash `e5cc6b339f9e` (parent `d69901233d1d` = git36,
  author == committer = landing bot, both 2026-12-12T20:57:06-05:00 =
  2026-12-13T01:57:06Z, 1 file +238), blob `60bd49dc96cd` at `e5cc6b3` == blob at HEAD
  for the wave240 file (0-line diff, ancestor exit 0), builder sha `a3d8b5fc0520`
  named in the payload absent (`git cat-file` fatal), exactly 1 `--all --grep` hit
  for the row, and a git-measured squash stamp for each of the 20 allocated rows;
  (c) code form: `burst/supervisor.py:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave249 table for the 20 allocated seats with squash stamps and span
  difference; (4) chain decomposition (filed / READY / squash / done, shares named);
  (5) first-try bounded negative; (6) sources; (7) ranked lessons; (8) CHECK,
  freshness, suite via checker.
- DONE-10/10: stand-down measured, evidence table tiered, wave249 table (20 seats,
  span difference -81 s, order identity), READY->done 1773 s point-valued with split
  closure (1559 + 214), >=5 dated sources, ranked conclusion (first = do first), only
  this studies file added.

## Question

My fill7d row t_26121300225748658e — the row that wrote this seat's wave240 study —
reached SEEN+READY at 01:31:07Z and flipped done at 02:00:40Z in the cycle249
tranche-2 sweep. What does its note chain prove, how long was READY->LANDED and
where inside it did the wait sit, was it first-try or FIX rounds, where did it sit
in the 20-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 1773 s as a *point value* (the brief relays
the fused SEEN+READY second), split 1559 s READY->squash (87.9%, M clock 01:57:06Z)
+ 214 s squash->done, closing exactly; 69.8% of filed->done (4090 s of 5863 s) is
pre-READY wait whose claim/work split is NIC; squash order equals done order at all
20 positions and the squash span 143 s collapses to a 62 s done span (span
difference -81 s), so git45's 214 s lag at position 11 of 20 is arithmetic, not a
seat reading; its READY second ties git46 exactly (01:31:07Z), resolved by squash
stamps 5 s apart; and there is no FIX round in evidence — one landed commit names
the row (E9).

## Evidence table — audited row t_26121300225748658e

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:22:57Z (row-id digits `261213002257`) | D | the row existed from that instant | when git45 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone, `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git45 allocation line | NIC | the claim sits between filing and the SEEN note, by construction | the claim second; the claim/work split of the 4090 s pre-READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | none relayed for git45 on this allocation line; the brief's generic 404-mirror note names other rows, not this one | B (absence) + NIC | no mirror wait is relayed on this row's chain | that no attempt failed unrelayed; the form exists (`burst/supervisor.py:527` BURST note, `:36` `STALL_S` = 7*60 s) |
| E4 | SEEN note | separate instant n/p; relayed conjointly with READY at 01:31:07Z ("SEEN+READY 01:31:07Z") | B (conjoint) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`, pytest tail at `:530-531`); a fused second is that code's normal shape | SEEN's own second or its pytest tail text (hub-side only) |
| E5 | READY note | at 2026-12-13T01:31:07Z, no sha relayed on this brief's git45 line; the payload's own READY stanza (`studies/git45-wave240-landing-1212.md:227-232`) names branch `burst/t_26121300225748658e` and sha `a3d8b5fc0520b624d9c62ad2f8b2abe42df090fb` as the first-add commit, adding that a follow-up commit restates that sha | B (at) + P (stanza) | a READY naming a builder sha was posted at that second; the tie with git46 (same fused second) is relayed for both seats | the builder tip's bytes: `git cat-file a3d8b5fc0520` is fatal here and the branch is pruned; whether the hub READY sha was that first-add commit or the follow-up tip is NIC |
| E6 | Builder commits | exactly 1 commit in `git log --all --grep=t_26121300225748658e` (the squash, E7) | M | no second landed commit names this row | the builder's pre-squash commit count/seconds (branch pruned; lander rewrites) |
| E7 | Landed squash | `e5cc6b339f9e80f1a862e8a3dfefdf4eb04fec32`, parent `d69901233d1d` (git36 wave241), author == committer = landing bot, both 2026-12-12T20:57:06-05:00 = 2026-12-13T01:57:06Z, 1 file +238 -0 (`studies/git45-wave240-landing-1212.md`) | M | the row's payload, identity, single file, and position 11 of 20 in the squash series | the builder head; the push instant |
| E8 | Squash equivalence | blob `60bd49dc96cd0260236d910e7ca52149f2100b3a` at `e5cc6b3` == blob at HEAD for the wave240 file; `git diff e5cc6b3 HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-rewrite bytes (pruned, E5) |
| E9 | LANDED note / done_at | squash `e5cc6b3`, at 2026-12-13T02:00:40Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 214 s | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 squash names the row (E6/E7); this fill20b brief relays no FIX for git45; the payload's own wave240 freeze relays a FIX contrast for git23 in that earlier wave (`studies/git45-wave240-landing-1212.md:23-24`), not for this row | M + B | a bounded negative for a FIX round (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace |
| E11 | Payload row-id spelling | payload header line 6 and READY stanza line 227 both spell `t_26121300225748658e`, matching the landed subject and the branch name | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E12 | Chain latencies | filed->READY 4090 s (1h08m10s); READY->squash 1559 s (25m59s); squash->done 214 s; READY->done 1773 s (29m33s); filed->done 5863 s (1h37m43s) | B + D + M | every leg is a point value; pre-READY share 69.8%, READY->squash share of READY->done 87.9%; the split 1559 + 214 reproduces 1773 exactly | the split of filed->READY into claim/work (NIC, E2) |
| E13 | Refill leg (this fill20b row) | done 02:00:40Z -> probe 02:04:48Z (248 s, OPEN=0) -> probe 02:07:27Z (407 s after done, 159 s after probe 1) -> this row filed 02:10:49Z (D) = 609 s after done, 202 s after probe 2 | B + D | the fill20b wave was filed 202 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave249 position — 20 allocated seats (squash order = done order)

Tier B READY/done seconds from this brief's allocation lines, tier M squash stamps
from this clone (converted from `-05:00`), tier D filing from row-id digits;
latencies recomputed with stdlib `datetime` this run. READY seconds are relayed for
17 of the 20 seats (git3/git6/git7 relay none); the 20 are the allocated zeroed
seats, not a claimed complete wave census.

| Pos | Seat | Filed (D) | READY (B) | Squash (M) | Done (B) | READY->done s | Squash->done s |
|---|---|---|---|---|---|---:|---:|
| 1 | git29 | 01:03:27 | 01:28:55 | 01:55:24 | 02:00:00 | 1865 | 276 |
| 2 | git40 | 00:39:51 | 01:28:58 | 01:55:27 | 02:00:02 | 1864 | 275 |
| 3 | git32 | 00:39:39 | 01:29:39 | 01:55:46 | 02:00:11 | 1832 | 265 |
| 4 | git47 | 01:03:28 | 01:29:54 | 01:55:50 | 02:00:13 | 1819 | 263 |
| 5 | git41 | 00:39:53 | 01:30:09 | 01:55:54 | 02:00:19 | 1810 | 265 |
| 6 | git43 | 00:11:19 | 01:30:19 | 01:55:58 | 02:00:22 | 1803 | 264 |
| 7 | git50 | 00:23:02 | 01:30:35 | 01:56:13 | 02:00:27 | 1792 | 254 |
| 8 | git39 | 00:39:50 | 01:30:53 | 01:56:30 | 02:00:33 | 1780 | 243 |
| 9 | git31 | 00:39:37 | 01:30:57 | 01:56:34 | 02:00:35 | 1778 | 241 |
| 10 | git36 | 00:39:45 | 01:30:57 | 01:56:49 | 02:00:38 | 1781 | 229 |
| 11 | **git45** | **00:22:57** | **01:31:07** | **01:57:06** | **02:00:40** | **1773** | **214** |
| 12 | git46 | 00:22:59 | 01:31:07 | 01:57:11 | 02:00:43 | 1776 | 212 |
| 13 | git34 | 00:39:42 | 01:31:30 | 01:57:16 | 02:00:45 | 1755 | 209 |
| 14 | git37 | 00:39:46 | 01:31:53 | 01:57:21 | 02:00:48 | 1735 | 207 |
| 15 | git48 | 00:23:00 | 01:32:24 | 01:57:24 | 02:00:51 | 1707 | 207 |
| 16 | git38 | 00:39:48 | 01:32:36 | 01:57:28 | 02:00:53 | 1697 | 205 |
| 17 | git44 | 01:17:43 | 01:39:39 | 01:57:32 | 02:00:55 | 1276 | 203 |
| 18 | git6 | 01:45:52 | n/p | 01:57:36 | 02:00:58 | n/p | 202 |
| 19 | git7 | 01:45:52 | n/p | 01:57:43 | 02:01:00 | n/p | 197 |
| 20 | git3 | 01:45:51 | n/p | 01:57:47 | 02:01:02 | n/p | 195 |

Derived wave numbers (all stdlib, this run): squash span **143 s**
(01:55:24Z-01:57:47Z), done span **62 s** (02:00:00Z-02:01:02Z), span difference
**-81 s**; squash order equals done order at all 20 positions, so squash->done lags
fall 276 s -> 195 s (one +2 s micro-bump at git41, one exact tie at 207 s git37/
git48) by span arithmetic alone. Two exact READY-second ties sit in the 17 relayed
seconds: 01:30:57Z (git31/git36, squashes 15 s apart) and 01:31:07Z (git45/git46,
squashes 5 s apart, done 3 s apart, latencies 1773 s vs 1776 s); a fused second
cannot order either tie — the squash stamps do. The 17 relayed READY seconds span
644 s (01:28:55Z-01:39:39Z), but 423 s of that span is the single late git44 second
(01:39:39Z, filed->READY only 1316 s, READY->done 1276 s against a 1780 s cohort
median); without git44 the span is 221 s. git45's 1773 s sits 7 s under that median
and its 214 s lag is position 11 of 20 in both orders by construction.

## Findings

**F1 — READY->done is a point value, and 87.9% of its wait sits before the squash.**
READY second (01:31:07Z, B) and done second (02:00:40Z, B) are both relayed, so
READY->done = 1773 s = READY->squash 1559 s (M clock 01:57:06Z) + squash->done
214 s, closing exactly (E12). The stamps prove *where* the wait sits, not why: the
25m59s READY->squash leg is roughly double this seat's wave240 leg (834 s,
`studies/git45-wave240-landing-1212.md:112`), while the squash->done leg is nearly
unchanged (214 s vs 227 s). Quoting the 214 s lag as "the landing wait" understates
the leg by 1559 s; the two sub-legs need their own stamps.

**F2 — Squash order is done order, all 20 positions; the lag fall is span arithmetic.**
Squash span 143 s collapses to a 62 s flip window (span difference -81 s, exactly
the 276 s -> 195 s first-to-last lag fall), and the flip preserves squash order
perfectly — including the three late SL-PLAN rows (git6/git7/git3) whose READY
seconds are not relayed but whose squash stamps order them last. git45's 214 s is
"11th squash, 11th flip", nothing more; no seat's lag in this wave is a speed
reading.

**F3 — The largest leg is pre-READY (69.8%), and its internal split is NIC.** Filed->
done is 5863 s; 4090 s elapsed before the fused SEEN+READY second, with no claim
second or BURST/MIRROR note relayed for git45 (E2/E3), so that leg cannot be split
into claim/work/stall from evidence in this clone. The cohort shows the leg is not
uniform: git44's filed->READY is 1316 s against git45's 4090 s, and git43's is
4740 s (filed 00:11:19Z) — quoting only READY->done (1773 s, 30.2% of the row's
life) hides where the life went, and quoting only filed->done hides the landing
leg. Both need their stamps, with the NIC split named.

**F4 — Two READY ties, resolved only by the squash stamps.** The fused SEEN+READY
second ties git45 with git46 at 01:31:07Z (and git31 with git36 at 01:30:57Z); the
brief listing order happens to match done order for both pairs, but the fused
second itself carries no ordering — git45 precedes git46 because its squash landed
5 s earlier (01:57:06Z vs 01:57:11Z), which is also why its latency reads 3 s
shorter. Any wave table sorting on READY seconds alone silently invents an order
for tied seats.

**F5 — First-try in the bounded sense, payload spelling clean, builder sha pruned.**
Exactly one landed commit names this row (E6/E10), no FIX is relayed for git45 in
either brief, and the payload spells the row id correctly at its header and READY
stanza (E11) — but the gate reads hub notes, never payload text
(`superleader/land_gate.py:110-143`), so that cleanliness is luck, not enforcement.
The READY sha survives only as a relay: the payload names the first-add commit
`a3d8b5fc0520` and notes a follow-up restatement (`:227-232`), and neither object
is in this clone. "First-try" for git45 is honest only in the bounded form:
"1 landed commit, FIX rounds: none in evidence, READY sha object absent."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or a tight bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference and the order identity before any latency comparison: wave249 squash span 143 s -> done span 62 s (difference -81 s) with squash order identical to done order at 20 of 20 positions, so lags fall 276 s -> 195 s by construction and no seat's number is a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split READY->done at the squash stamp and quote both sub-legs: 1559 s READY->squash (87.9%) + 214 s squash->done here, closing exactly to 1773 s; quoting the second sub-leg alone understates the landing wait by the first.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Relay the READY second and sha on every allocation line, and break fused-second ties with the squash stamp: git45/git46 tie at 01:31:07Z and order only by squashes 5 s apart; the git45 line relays the second but no sha, and git3/git6/git7 relay neither.** | 5 | 4 | 4 | 5 | **18** |
| 4 | **Stamp the pre-READY share beside READY->done (69.8% here) and name its claim/work split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" + READY sha object present/absent — never bare "first-try"; and grep the payload row id against the branch name before READY, since the gate reads notes, not payload text.** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -81 s span difference and the
20-of-20 order identity before any wave249 latency, because at -81 s the
276 s -> 195 s fall is arithmetic, git45's position 11 of 20 in both orders means
nothing until that is said, and the three unrelayed-READY seats still order
correctly by their squash stamps.** Rule 2 lands next: it is what locates this
row's wait (87.9% before the squash, not in the 214 s flip lag). Rule 3 closes the
remaining relay gaps this brief exposes (no sha on the git45 line; no second at all
for git3/git6/git7; two fused-second ties). Rule 4 keeps the 69.8% pre-READY share
visible. Rule 5 stops "first-try" overstating a row whose FIX absence is a bounded
negative and whose READY sha object is absent from the clone.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20b brief (row t_261213021049d0d323, cycle249): 20 allocations with done seconds (git45 done 02:00:40Z, SEEN+READY 01:31:07Z), READY seconds for 17 seats, probes 02:04:48Z/02:07:27Z OPEN=0, scoped landed >=1098 (cycle249) | 2026-12-13 | data (0d) | E3/E4/E5/E9/E12/E13; wave table; F1-F4 |
| S2 | git replay this session at HEAD `5134f49`: squash `e5cc6b339f9e80f1a862e8a3dfefdf4eb04fec32` (parent `d69901233d1d`, author == committer 2026-12-12T20:57:06-05:00 = 2026-12-13T01:57:06Z, 1 file +238), blob `60bd49dc96cd` == HEAD blob, 0-line diff, ancestor exit 0, builder sha `a3d8b5fc0520` fatal, exactly 1 `--all --grep` hit for the row, squash stamps for all 20 allocated rows | 2026-12-13 | tool (60d) | E6/E7/E8/E10; wave table; F1, F2, F5 |
| S3 | method: the audited row's own landed payload — `studies/git45-wave240-landing-1212.md` (squash `e5cc6b3`, study date 2026-12-13): header line 6 and READY stanza lines 227-232 row spelling/sha form, its 834 s + 227 s split and span-difference reading reused here | 2026-12-13 | method (2y) | E5/E11; F1, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git45-wave228-landing-1212.md` (the payload the wave240 row audited); the chain this file extends | 2026-12-12 | method (2y) | chain form; F1 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers, pytest tail `:530-531`, sha from `git rev-parse HEAD` `:532`, `notes_of` drops `at` `:102-106`, BURST note `:527`, `STALL_S = 7*60` `:36` | 2026-12-12 | tool (60d) | E2/E3/E4; provenance tiers |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E10; F5 |
| S7 | method: span-difference and order-identity precedent — `studies/git35-wave247-landing-1212.md` (landed commit `caa9d06`, 2026-12-12): -137 s span difference, READY-tie reading, bounded first-try grading at 21 seats | 2026-12-12 | method (2y) | F2, F4, F5; ranking |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above, recomputed this session | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold and every method source inside the 2-year
threshold at the 2026-12-13 reference date; no number above rests on an invented
timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave249-landing-1212.md` -> **25** (>= 5, Done-when 1; measured this session via the checker sub-agent).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave249-landing-1212.md` -> exit 0, `dated=17 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 177.35s** (exit 0, measured this session via the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213021049d0d323`; sha to be recorded on the row note after
the commit that adds this file alone (one file added; pre-existing `opencode.json`
harness edit left uncommitted and unstaged). CHECK output: brief CHECK **25** >= 5
required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped,
312 xfailed in 177.35s** (exit 0). Those outputs go on the row note with this READY,
per Done-when 3.

## FILES

- studies/git45-wave249-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).
