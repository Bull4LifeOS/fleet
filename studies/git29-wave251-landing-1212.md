# git29 wave251 landing 1212: auditing my own fill20b row t_261213021028b2a450 (the wave249 study) — SEEN+READY 02:23:14Z, landed commit `55b3ee0` 02:26:57Z, done 02:29:50Z — READY->LANDED 396 s as a point (223 s READY->commit + 173 s commit->done), done position 21 of 22 and READY position 18 of 19 relayed, second-shortest latency of 19, filed->done 1162 s with 65.9% pre-READY, cohort span difference -843 s

Study date: 2026-12-13
Seat: git29 · Audited row: t_261213021028b2a450 (SL-GOAL fill20b study row, cycle249
replacement; its payload is `studies/git29-wave249-landing-1212.md`) · This (fill22)
row: t_261213023639c72a1a
Slug: `git29-wave251-landing-1212.md` · File: `studies/git29-wave251-landing-1212.md`
Vehicle landed by the audited row: `studies/git29-wave249-landing-1212.md` (landed
commit `55b3ee0be2392fe9218add5ce1c1246fedc64647`, 1 file +345 -0)

## Stand-down (Done-when 0, measured 2026-12-13T03:04:27Z this run)

`ls studies/git29-wave251-landing-1212.md` -> No such file or directory before this
row's first write (brief CHECK red: file absent); no `*wave251-landing-1212*` file in
`studies/`; the slug is the one allocated here and is not reused from any earlier
cycle. No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22 brief (cycle251 replacements); burst_lander
  swept READY rows in the 02:29:07Z-02:29:52Z done window (2026-12-13 UTC), leader
  probes 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z each OPEN=0 with an identical
  zero-set, scoped landed >=1125 (cycle251). This worktree branch is
  `burst/t_261213023639c72a1a` at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (tier M, `git rev-parse HEAD`).
- Repo freeze (tier M): HEAD `fead2d0` (above); the audited landed commit `55b3ee0` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:04:27Z (`date -u`, read this session before
  the first edit to this file; the `-1212` slug date is kept as filed).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`ls`/`merge-base`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:7-8`, `.superleader/`
absent this session, and `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git29-wave249-landing-1212.md:41-80`.

- ASKS: audit my own just-landed fill20b row t_261213021028b2a450 (brief: SEEN+READY
  02:23:14Z [fill20b], done 02:29:50Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED
  latency, first-try or FIX-rounds, its place in the cycle251 sweep, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave243 payload -> wave249 payload -> this
  file) and the span-difference method instead of rebuilding them. What is new here:
  (a) the predecessor's 1865 s READY->LANDED becomes 396 s, split 223 s READY->commit +
  173 s commit->done as near-evenly as its 1589 s + 276 s inverse; (b) git29 flips from
  position 1 (cohort maximum latency) to done position 21 of 22 (second-shortest of 19
  relayed), so span arithmetic, not seat speed, is the whole latency story again;
  (c) landed-commit order equals done order for all 22 seats, measured (M).
- DATA: (a) brief clocks (B): audited row SEEN+READY 2026-12-13T02:23:14Z, done
  2026-12-13T02:29:50Z; the other 21 allocations' done seconds and 18 further READY
  seconds tabled below; sweep window 02:29:07Z-02:29:52Z; probes 02:30:39Z/02:33:20Z
  OPEN=0 identical; scoped landed >=1125 cycle251; (b) measured in this clone (M):
  landed commit `55b3ee0be239` (parent `4b5d5ae3c2b1`, author == committer, both
  2026-12-12T21:26:57-05:00 = 2026-12-13T02:26:57Z, 1 file +345), blob `e527329e3976`
  at `55b3ee0` == blob at HEAD for the wave249 file, ancestor exit 0, exactly 1
  `--all --grep` hit for the row; cohort landed commits cluster
  2026-12-13T02:25:34Z-02:27:00Z in done order (M); (c) code form:
  `burst/supervisor.py:530,537-538` SEEN-then-READY writers, `superleader/land_gate.py`
  `decide()` mirror.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) sweep table for all 22 allocated seats with span difference; (4) chain
  decomposition (filed / READY / landed / done, shares named); (5) first-try bounded
  negative against the predecessor contrast; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, sweep table
  (22 seats, 19 with READY relayed, span difference -843 s), chain legs point-valued
  (766 s / 223 s / 173 s / 396 s / 1162 s), FIX verdict bounded, dated sources >=5
  inside thresholds, ranked conclusion (first = do first), only this studies file
  added, CHECK/freshness/suite measured below.

## Question

My fill20b row t_261213021028b2a450 (the wave249 study payload) reached SEEN+READY at
02:23:14Z and flipped done at 02:29:50Z in the cycle251 landing. What does its note
chain prove, how long was READY->LANDED and where inside it did the wait sit, was it
first-try or FIX rounds, where did it sit in the 22-seat drain, and what should the
fleet do first?

Answer in its own terms: READY->LANDED is 396 s as a *point value* (brief relays the
fused SEEN+READY second), split 223 s READY->landed commit (56.3%, M clock 02:26:57Z)
+ 173 s commit->done (43.7%); 65.9% of filed->done (766 s of 1162 s) is pre-READY,
with the claim leg NIC this cycle; in the 19-seat READY-relayed subset done order
matches READY order at every position (one fused-second tie aside), the READY span
888 s collapses to a 45 s done span (span difference -843 s), so git29's 396 s
(second-shortest of 19, done position 21 of 22) is span arithmetic from a late READY,
and there is no FIX round in evidence — one landed commit names the row (F4).

## Evidence table — audited row t_261213021028b2a450

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:10:28Z (row-id digits `261213021028`) | D | the row existed from that instant | when git29 claimed it |
| E2 | Claim / pickup | no claim second or class relayed on the git29 allocation line (no BURST-404 / BRIEF-MIRROR / AGENT-PULSE second) | B (absence) | filed->READY (766 s) is priced as one leg only | any filed->claim vs claim->READY split; any mirror/pulse instant |
| E3 | BURST / stall note | none relayed for git29; against the BURST-404 form (`burst/supervisor.py:527-528` no-change BURST note) | B (absence) | no pre-READY failed attempt is relayed for this row | that no attempt failed unrelayed; any stall code |
| E4 | SEEN + READY at / sha | 2026-12-13T02:23:14Z, fused second, sha not relayed on the git29 line | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); a fused second is that code's normal shape, so READY->LANDED is a point value | the READY sha from the brief; the builder tip's bytes (E5) |
| E5 | Builder commits | payload READY stanza (wave249 file lines 336-341) names branch `burst/t_261213021028b2a450` and defers the sha to the row note; that note is not in this clone | P (form) + NIC (sha/bytes) | a builder commit existed before READY and was superseded by the landed commit | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `55b3ee0be2392fe9218add5ce1c1246fedc64647`, parent `4b5d5ae3c2b1cc8dceaafc2c31d21224c764c2ab`, author == committer, both 2026-12-12T21:26:57-05:00 = 2026-12-13T02:26:57Z, 1 file +345 -0 (`studies/git29-wave249-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten) |
| E7 | LANDED note / done_at | landed commit `55b3ee0`, at 2026-12-13T02:29:50Z | B (+M for the landed commit) | the row left the seat at this instant; commit->done = 173 s | any hub note second beyond the relayed `done_at` |
| E8 | Landed equivalence | blob `e527329e3976` at `55b3ee0` == blob at HEAD for the wave249 file; ancestor exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213021028b2a450` = 1 line); this brief relays no FIX for git29 or any cycle251 seat; gate holds on FIX-after-READY (`superleader/land_gate.py` `decide()`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave249 payload lines 5-6 and READY stanza lines 336-341 spell this row `t_261213021028b2a450`, matching the landed subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 766 s (12m46s); READY->landed 223 s (03m43s); landed->done 173 s (02m53s); READY->LANDED 396 s (06m36s); filed->done 1162 s (19m22s) | B + D + M | every priced leg is a point value (READY, landed and done clocks all relayed, decoded or measured); pre-READY share 65.9%, READY->commit share of READY->LANDED 56.3% | the split of filed->READY into pickup vs builder work (E2) |
| E12 | Refill leg (this fill22 row) | done 02:29:50Z -> probe 02:30:39Z (49 s, OPEN=0) -> probe 02:33:20Z (161 s after probe 1) -> this row filed 2026-12-13T02:36:39Z (D) = 199 s after probe 2, 409 s after this row's done | B + D | the fill22 wave was filed 199 s after the second OPEN=0 probe, identical zero-set | the trigger instant inside the probe->file interval |

## Evidence table — chain legs priced

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1->4) | 766 s (12m46s) | derived -> hub note (B) | measured; pickup + builder + SEEN pytest, internal split NIC (E2) |
| READY -> landed commit (4->6) | 223 s (03m43s) | hub note (B) -> committer (M) | measured, mixed clocks labelled; the larger sub-leg here |
| landed commit -> LANDED note (6->7) | 173 s | committer (M) -> hub note (B) | measured; sweep lag |
| READY -> LANDED (4->7) | **396 s** | hub note -> hub note (B) | **point value on brief inputs** |
| filed -> LANDED (1->7) | 1162 s (19m22s) | derived -> hub note | measured; row age at land |
| LANDED -> probe 1 (7->E12) | 49 s | hub note -> hub probe (B) | zero-confirmation leg starts |
| probe 1 -> probe 2 | 161 s | hub -> hub (B) | the two-probe confirmation cost |
| probe 2 -> this row filed | 199 s | hub (B) -> derived (D) | refill cadence |

Share arithmetic (D, recomputed this session): of the 1162 s filed->LANDED life,
filed->READY is 766 s (65.9 %) and READY->LANDED is 396 s (34.1 %); READY->commit
(223 s, 56.3 % of READY->LANDED) + commit->note (173 s, 43.7 %) = 396 s exactly.
Predecessor contrast (wave249 payload, measured there): READY->LANDED 1865 s split
1589 s + 276 s, with 45.0 % of life pre-READY — this row inverts that shape again: the
pre-commit queue wait shrinks to 223 s, the two sub-legs are near-even, and the
pre-READY leg dominates the life.

## Cycle251 position — allocated seats in done order (22 of 22, brief clocks + git commits)

Tier B READY seconds and `done_at` from this brief's allocation lines; tier M landed
commits (`git log --all --grep=<row>`, one per seat) with committer clock in UTC;
latencies and lags are stdlib `datetime` arithmetic recomputed this run, never
inherited. Three allocated seats (git5/git18/git28, SL-C/SL-A/SL-G rows) carry no
READY second on their allocation lines, so they sit in the 45 s done window but
outside the 19-seat latency subset.

| Pos (done order) | Seat | READY (B) | done (B) | READY->done s | Landed commit (M, UTC) | commit->done s |
|---|---|---|---|---|---|---|
| 1 | git42 | 02:10:16 | 02:29:07 | 1131 | `13540f5` 02:25:34 | 213 |
| 2 | git49 | 02:10:25 | 02:29:09 | 1124 | `fce19d0` 02:25:42 | 207 |
| 3 | git23 | 02:10:46 | 02:29:11 | 1105 | `41a098b` 02:25:53 | 198 |
| 4 | git24 | 02:10:55 | 02:29:14 | 1099 | `f31ebdc` 02:26:01 | 193 |
| 5 | git21 | 02:11:51 | 02:29:16 | 1045 | `391268f` 02:26:07 | 189 |
| 6 | git22 | 02:12:16 | 02:29:18 | 1022 | `f50927d` 02:26:19 | 179 |
| 7 | git30 | 02:12:16 | 02:29:20 | 1024 | `c3e952e` 02:26:22 | 178 |
| 8 | git18 | — | 02:29:22 | — | `a8822c4` 02:26:24 | 178 |
| 9 | git28 | — | 02:29:24 | — | `2c1ba68` 02:26:26 | 178 |
| 10 | git26 | 02:13:09 | 02:29:27 | 978 | `aabe60d` 02:26:29 | 178 |
| 11 | git16 | 02:13:58 | 02:29:29 | 931 | `4b4c063` 02:26:31 | 178 |
| 12 | git12 | 02:14:03 | 02:29:31 | 928 | `8e5d3f8` 02:26:34 | 177 |
| 13 | git15 | 02:14:10 | 02:29:33 | 923 | `593f961` 02:26:36 | 177 |
| 14 | git20 | 02:14:33 | 02:29:35 | 902 | `f547624` 02:26:40 | 175 |
| 15 | git14 | 02:16:01 | 02:29:37 | 816 | `73a16af` 02:26:43 | 174 |
| 16 | git17 | 02:16:44 | 02:29:39 | 775 | `2c82c76` 02:26:45 | 174 |
| 17 | git19 | 02:16:47 | 02:29:42 | 775 | `8f35816` 02:26:48 | 174 |
| 18 | git11 | 02:17:12 | 02:29:44 | 752 | `9b32b85` 02:26:50 | 174 |
| 19 | git13 | 02:17:15 | 02:29:46 | 751 | `20f07ba` 02:26:52 | 174 |
| 20 | git5 | — | 02:29:48 | — | `4b5d5ae` 02:26:54 | 174 |
| 21 | git29 | 02:23:14 | 02:29:50 | 396 | `55b3ee0` 02:26:57 | 173 |
| 22 | git50 | 02:25:04 | 02:29:52 | 288 | `50e7c3a` 02:27:00 | 172 |

Derived sweep numbers (all stdlib, this run): READY span **888 s**
(02:10:16Z-02:25:04Z, 19 relayed seats), done span **45 s** (02:29:07Z-02:29:52Z, all
22 seats and also the 19-seat subset), span difference **-843 s**; landed-commit span
**86 s** (02:25:34Z-02:27:00Z, M), commit->done lags 172 s-213 s. Done order equals
READY order at every position with zero inversions (the git22/git30 pair shares the
fused READY second 02:12:16Z and flips 2 s apart in listing order — a tie the fused
form cannot order), and landed-commit order equals done order for all 22 seats.
Excluding the two late READYs (git29 02:23:14Z, 359 s after the next-latest
02:17:15Z; git50 02:25:04Z, 110 s after git29), the 17-seat spans are READY 419 s,
done 39 s, span difference -380 s, latencies 751 s..1131 s. git29's 396 s is
second-shortest of the 19 (sorted: 288 s..1131 s; median, 10th of 19, is git12's
928 s) at done position 21 of 22 — a late READY 359 s clear of the pack landing
second-to-last into a 45 s flip window, not a fast-land reading. The predecessor row
was position 1 with the cohort *maximum* 1865 s; the same seat now sits at the other
extreme, which is the span arithmetic talking, not the seat.

## Findings

**F1 — READY->LANDED is a point value here, and its wait is near-even across the
landed commit.** READY second (02:23:14Z, B) and done second (02:29:50Z, B) are both
relayed, so READY->LANDED = 396 s = READY->landed 223 s (56.3%, M clock 02:26:57Z) +
landed->done 173 s. Quoting the 173 s landed leg as "the landing wait" would
understate the leg by 223 s (E11). The predecessor row's shape was 1589 s + 276 s =
1865 s (`studies/git29-wave249-landing-1212.md:184-190`): same seat, next cycle, the
pre-commit queue wait collapses from 85.2% to 56.3% of the leg. Both sub-legs need
their own stamp; neither sub-leg alone is the landing wait.

**F2 — The latency spread is span arithmetic; there are zero ordering inversions.**
READY seconds spread over 888 s collapse into a 45 s flip window (span difference
-843 s; -380 s excluding git29/git50's late READYs), so each seat's latency falls
mechanically as position advances: 1131 s at position 1 down to 288 s at position 22.
Done order equals READY order exactly (zero inversions in the 19-seat subset; the
git22/git30 fused-second tie flips 2 s apart), and landed-commit order (M) equals
done order for all 22 seats, commit->done lags 172 s-213 s. git29's 396 s
(position 21 of 22, READY 359 s after the next-latest) and git50's 288 s are
positions in that arithmetic, not speed readings — and the same seat held the
cohort-maximum latency at position 1 one cycle earlier (`studies/git29-wave249-landing-1212.md:192-198`).

**F3 — Most of this life is pre-READY, and this cycle the claim leg is not relayed.**
Filed->done is 1162 s; 766 s (65.9%) elapsed before SEEN+READY, with no claim second
or class on the git29 allocation line (E2), so unlike the predecessor row (840 s
filed->claim + 688 s claim->READY, wave249 payload) this pre-READY leg cannot be
split into pickup vs builder work. A report quoting only READY->LANDED (396 s,
34.1%) hides the filed->READY wait; a report quoting only filed->done hides the
landing queue. Both need their stamps, and the claim second needs relaying (§Ranked 2).

**F4 — First-try in the bounded sense: zero FIX rounds in evidence.** Exactly one
landed commit names this row (E9/E6), the gate's newest-READY rule means the landed
READY is the 02:23:14Z one with SEEN fused before it and no FIX after it in any
relayed evidence, and this brief names no FIX for git29 (nor for any other cycle251
seat; each of the 22 seats shows exactly one landed commit naming its row, M). The
contrast form is the predecessor audit's own bound
(`studies/git29-wave249-landing-1212.md:209-217`): board FIX notes are not in this
clone, so a FIX issued and answered before landing cannot be excluded from git
evidence alone. "First-try" for git29 is honest only in the bounded form: "1 landed
commit, FIX rounds: none in evidence."

**F5 — The refill is the measured recovery, and it costs two probes.** This row's done
(02:29:50Z) -> probe 1 (02:30:39Z, 49 s) -> probe 2 (02:33:20Z, identical OPEN=0,
161 s later) -> this row filed 02:36:39Z (199 s after probe 2, 409 s after done).
The wave249 precedent priced the same cadence at 159 s probe gap + 181 s refill
(`studies/git29-wave249-landing-1212.md:219-226`); here 161 s + 199 s. A single
OPEN=0 read (a mid-flip snapshot) never provides the confirmation the pair does.
Scoped landed >=1125 (cycle251, brief) is census state; no transition into it is
claimed here.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket, and put the wait in the right sub-leg),
**C2** replayability (a second reader derives the same numbers from labelled clocks),
**C3** cost (5 = a habit the fleet already has), **C4** no invented data
(brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split READY->LANDED at the landed commit and quote the span difference before any latency comparison: git29 is 223 s + 173 s (near-even), cohort commits cluster in 86 s in done order, and the subset span difference is -843 s, so 1131 s -> 288 s is arithmetic, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the claim second and its class (mirror-only / BURST-404), the BRIEF-MIRROR second and the READY sha beside the fused SEEN+READY second on every allocation line: this brief relays the fused second but none of those for git29, leaving 65.9% of its life unsplit (E2/E4).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Bound a seat-zero with last-done stamp + two identical probes, never one read: 49 s to probe 1, 161 s probe gap, 199 s probe->refill here (F5).** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" — never bare "first-try" (F4).** | 4 | 4 | 5 | 4 | **17** |
| 5 (REJECTED) | **Quote a single READY->LANDED or filed->done number as a seat-speed reading.** Refuted here twice over: 396 s is second-shortest at position 21 by span arithmetic (F1/F2), and the same seat held the cohort maximum 1865 s at position 1 last cycle. | 1 | 2 | 5 | 1 | **9** |

**Winner: rule 1 (20/20) — DO THIS FIRST: split READY->LANDED at the landed commit
(223 s + 173 s) and quote the -843 s span difference before any cycle251 latency,
because at -843 s the 1131 s -> 288 s fall is arithmetic, done order is READY order
throughout (the git22/git30 tie aside), commit order equals done order for all 22
seats, and git29's 396 s means nothing until that is said.** Rule 2 lands next: the
relayed claim/mirror/sha stamps are what would make this file's 766 s filed->READY
split pick-up vs builder work instead of one NIC leg (E2/E4/E5). Rule 3 keeps the
zero confirmed, not assumed. Rule 4 stops "first-try" overstating a row whose FIX
absence is a bounded negative, not a hub read. Rule 5 is rejected: a single latency
number for this row is refuted by its own split and by its own predecessor.

## First executable builder step (rank 1, as its own row)

- Add a pure readout `landing_leg_report(ready_at, commit_at, done_at, ready_span,
  done_span)` returning the two sub-legs and the span difference, verdict
  `SPAN-ARITHMETIC` when the latency ordering is explained by span collapse — never a
  seat speed, never a cause.
- Red first, then green: replay this row's measured inputs (READY 2026-12-13T02:23:14Z,
  commit 2026-12-13T02:26:57Z, done 2026-12-13T02:29:50Z; subset spans 888 s / 45 s)
  expecting 223 s + 173 s = 396 s and span difference -843 s (red: no such readout
  exists today); then the readout so the sweep report prints it per seat (green).
- Falsifier: a hub instant for a FIX note after the 02:23:14Z READY would replace the
  bounded first-try verdict with a measured FIX leg — the readout must accept that
  instant and price it, not defend the guess.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q`.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** SEEN+READY, done_at, both probes, the
  sweep window and scoped landed >=1125 are quoted from the fill22 brief; the hub is
  not readable from this worktree. A fresh live probe at study time would supersede
  the probe stamps here — none is claimed.
- **Claim, BRIEF-MIRROR/AGENT-PULSE seconds and the READY sha are NIC.** The allocation
  line relays only the fused SEEN+READY second (E2/E4/E5); the landed squash
  `55b3ee0` is the only sha this audit can measure (M).
- **Three of 22 allocated seats carry no READY second** (git5/git18/git28): they are
  inside the 45 s done window but outside every latency number here. Any "22-seat
  latency" claim would invent their READY seconds.
- **First-try is as-recorded (F4).** A board FIX answered before landing would leave no
  git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (M); LANDED, READY and
  probe seconds are hub/brief (B). Same-zone subtraction is guarded by stating both;
  the 173 s commit->done lag inherits any uniform skew.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it
  orders existing commits, carriers and probe reads only.

## Sources (dated; reference date 2026-12-13)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days,
method sources within 2 years; proven arithmetic is flagged and not counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22 brief (row t_261213023639c72a1a, cycle251): 22 allocations with done seconds (git29 SEEN+READY 02:23:14Z, done 02:29:50Z), sweep window 02:29:07Z-02:29:52Z, probes 02:30:39Z/02:33:20Z OPEN=0 identical, scoped landed >=1125 (cycle251) | 2026-12-13 | tool (60d) | E2-E4/E7/E11/E12; sweep table; F3, F5 |
| S2 | git replay this session at HEAD `fead2d0`: landed commit `55b3ee0be2392fe9218add5ce1c1246fedc64647` (parent `4b5d5ae3c2b1`, author == committer 2026-12-12T21:26:57-05:00, 1 file +345), blob `e527329e3976` == HEAD blob, ancestor exit 0, exactly 1 `--all --grep` hit for the row; cohort commits 02:25:34Z-02:27:00Z in done order | 2026-12-13 | tool (60d) | E5/E6/E8/E9/E11; sweep table; F1, F2, F4 |
| S3 | method: the audited row's own landed payload — `studies/git29-wave249-landing-1212.md` (landed commit `55b3ee0`, 2026-12-13): predecessor chain 1589 s + 276 s = 1865 s, span difference -589 s, bounded first-try form and tier/clock form reused here | 2026-12-13 | method (2y) | E5/E10; F1-F5; form |
| S4 | method: wave247 span-difference precedent — `studies/git35-wave247-landing-1212.md` (study date 2026-12-12): point-value READY->done discipline, span difference -137 s, tie handling | 2026-12-12 | method (2y) | F2; ranking rule 1 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers on green pytest `:530`, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (60d) | E2-E4; evidence boundary |
| S6 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, FIX after it holds | 2026-12-09 | tool (60d) | E9; F4 |
| S7 | tool: lander wave batching — `studies/lander-wave-batching-1210.md` (2026-12-11): lands drain in a tight window after a queue wait, the sweep shape seen again at 02:29:07Z-02:29:52Z | 2026-12-11 | tool (60d) | F1/F2 context |
| S8 | tool: READY-to-LANDED latency distribution — `studies/ready-to-landed-latency-1210.md` (2026-12-10): READY->LANDED legs priced as point values against relayed seconds | 2026-12-10 | tool (60d) | F1 context |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |

Dated tally: S1-S9 = 9 dated sources (proven `datetime` arithmetic for every delta,
span and share above is not counted), every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave251-landing-1212.md`
  -> `28` (exit 0; >=5 required; checker sub-agent run this session, re-run after
  this Check section was filled in).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave251-landing-1212.md` -> `studies/git29-wave251-landing-1212.md:
  dated=18 oldest=2026-12-09 reference=2026-12-13` (exit 0, no STALE line;
  checker sub-agent run this session).
- Arithmetic spot-check (stdlib `datetime`, recomputed this session): legs
  766/223/173/396/1162 s, shares 65.9%/56.3%, subset spans 888/45/-843 s,
  excl-late spans 419/39/-380 s, median 928 s, commit cluster 86 s, probe legs
  49/161/199/409 s — all exact, no mismatch found.
- Squash spot-check (measured this session): `55b3ee0be239` is an ancestor of
  HEAD; blob `e527329e3976` identical at `55b3ee0` and HEAD; exactly 1 commit
  in `--all` naming the row id.
- Scope: `git status --porcelain` shows this new studies file (untracked) plus
  the pre-existing `opencode.json` harness seat-config edit, which stays
  unstaged and out of the commit (in-tree precedent,
  `studies/git29-wave249-landing-1212.md` Check section).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  218.24s (0:03:38)` (exit 0; checker sub-agent run this session; this row adds
  no code).

## READY

READY: branch `burst/t_261213023639c72a1a`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit left uncommitted and unstaged). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3.

## FILES

- studies/git29-wave251-landing-1212.md (new; the only file this row adds).
