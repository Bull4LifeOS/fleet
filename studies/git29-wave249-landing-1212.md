# git29 wave249 landing 1212: auditing my own fill2f row t_261213010327def102 (the wave243 study) — claimed mirror-only 01:17:27Z, SEEN+READY 01:28:55Z, landed commit `ec7c516` 01:55:24Z, done 02:00:00Z — READY->LANDED 1865 s as a point (1589 s READY->commit + 276 s commit->done), position 1 of 17 READY-relayed seats in both orders, filed->done 3393 s with 45.0% pre-READY, cohort span difference -589 s

Study date: 2026-12-13
Seat: git29 · Audited row: t_261213010327def102 (SL-GOAL fill2f study row, cycle243
replacement; its payload is `studies/git29-wave243-landing-1212.md`) · This (fill20b)
row: t_261213021028b2a450
Slug: `git29-wave249-landing-1212.md` · File: `studies/git29-wave249-landing-1212.md`
Vehicle landed by the audited row: `studies/git29-wave243-landing-1212.md` (landed
commit `ec7c51622338b738632fa863d2c86b2bc4a0d8ac`, 1 file +374 -0)

## Stand-down (Done-when 0, measured 2026-12-13T02:18:36Z this run)

`ls studies/git29-wave249-landing-1212.md` -> No such file or directory before this
row's first write (brief CHECK red: file absent); no `*wave249-landing-1212*` file in
`studies/`; `git log --all --oneline -- studies/git29-wave249-landing-1212.md` -> 0
lines. No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20b brief (cycle249 replacements); burst_lander
  swept READY rows in tranche 2, done_at window 02:00:00Z-02:01:02Z (2026-12-13 UTC),
  leader probes 2026-12-13T02:04:48Z and 2026-12-13T02:07:27Z each OPEN=0 with an
  identical zero-set, scoped landed >=1098 (cycle249). This worktree branch is
  `burst/t_261213021028b2a450` at HEAD
  `5134f49200b3c7dba49794e5ae25cb9c43a658cf`, committer
  2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z (tier M).
- Repo freeze (tier M): HEAD `5134f49` (above); the audited landed commit `ec7c516` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:19:01Z (`date -u`, read this session before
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
as in `studies/git29-wave243-landing-1212.md:44-95`.

- ASKS: audit my own just-landed fill2f row t_261213010327def102 (brief: claimed
  01:17:27Z mirror-only -> SEEN+READY 01:28:55Z, done 02:00:00Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX-rounds, its place in the
  tranche-2 drain, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave212 payload -> wave243 payload -> this
  file) and the span-difference method from wave247 instead of rebuilding them. What is
  new here: (a) the predecessor's 168 s READY->LANDED becomes 1865 s, split 1589 s
  READY->commit + 276 s commit->done, so the wait sits before the landed commit, not
  after it; (b) the claim leg is relayed this time (mirror-only, 01:17:27Z), so
  filed->READY splits 840 s filed->claim + 688 s claim->READY instead of staying NIC;
  (c) a 17-seat READY-relayed subset of a 20-seat sweep whose done span is 62 s.
- DATA: (a) brief clocks (B): audited row claimed 2026-12-13T01:17:27Z mirror-only,
  SEEN+READY 2026-12-13T01:28:55Z, done 2026-12-13T02:00:00Z; the other 19 allocations'
  done seconds and 16 further READY seconds tabled below; sweep window
  02:00:00Z-02:01:02Z; probes 02:04:48Z/02:07:27Z OPEN=0; scoped landed >=1098
  cycle249; (b) measured in this clone (M): landed commit `ec7c51622338` (parent
  `92509ab4942f`, author == committer, both 2026-12-12T20:55:24-05:00 =
  2026-12-13T01:55:24Z, 1 file +374), blob `756ce071c189` at `ec7c516` == blob at HEAD
  for the wave243 file, ancestor exit 0, exactly 1 `--all --grep` hit for the row;
  cohort landed commits cluster 2026-12-13T01:55:24Z-01:57:32Z (M); (c) code form:
  `burst/supervisor.py:530,537-538` SEEN-then-READY writers, `superleader/land_gate.py:110-143`
  `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) tranche-2 table for the 17 READY-relayed allocated seats with span difference;
  (4) chain decomposition (filed / claimed / READY / landed / done, shares named);
  (5) first-try bounded negative against the predecessor wave's contrast; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, tranche-2 table
  (17 seats with READY relayed, span difference -589 s), chain legs point-valued
  (840 s / 688 s / 1589 s / 276 s; READY->LANDED 1865 s), FIX verdict bounded, dated
  sources >=5 inside thresholds, ranked conclusion (first = do first), only this studies
  file added, CHECK/freshness/suite measured below.

## Question

My fill2f row t_261213010327def102 (the wave243 study payload) was claimed mirror-only
at 01:17:27Z, reached SEEN+READY at 01:28:55Z and flipped done at 02:00:00Z in the
cycle249 tranche-2 landing. What does its note chain prove, how long was READY->LANDED
and where inside it did the wait sit, was it first-try or FIX rounds, where did it sit
in the 20-seat drain, and what should the fleet do first?

Answer in its own terms: READY->LANDED is 1865 s as a *point value* (brief relays the
fused SEEN+READY second), split 1589 s READY->landed commit (85.2%, M clock 01:55:24Z)
+ 276 s commit->done; 45.0% of filed->done (1528 s of 3393 s) is pre-READY, split
840 s filed->claim + 688 s claim->READY; in the 17-seat READY-relayed subset done order
matches READY order at every non-tied position, READY span 644 s collapses to a 55 s
done span (span difference -589 s), so the latency fall 1865 s -> 1276 s is span
arithmetic plus git44's late READY, and git29's 1865 s (position 1 of 17 in both
orders, the cohort maximum latency) is a position in that arithmetic, not a seat
reading; and there is no FIX round in evidence — one landed commit names the row (F4).

## Evidence table — audited row t_261213010327def102

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:03:27Z (row-id digits `261213010327`) | D | the row existed from that instant | when git29 claimed it |
| E2 | Claim / pickup | claimed 2026-12-13T01:17:27Z, mirror-only (no BURST-404 relayed for this row) | B | claim leg relayed with class; filed->claim = 840 s | any BRIEF-MIRROR/AGENT-PULSE second (none relayed on the git29 allocation line) |
| E3 | BURST / stall note | none relayed for git29; mirror-only is the relayed class, against the BURST-404 form (`burst/supervisor.py:527-528` no-change BURST note) | B (absence) | no pre-READY failed attempt is relayed for this row | that no attempt failed unrelayed; any stall code (`STALL_S` door form, never an instant here) |
| E4 | SEEN + READY at / sha | 2026-12-13T01:28:55Z, fused second, sha not relayed on the git29 line | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); a fused second is that code's normal shape, so READY->LANDED is a point value | the READY sha from the brief; the builder tip's bytes (E5) |
| E5 | Builder commits | payload READY stanza (wave243 file lines 372-374) names branch `burst/t_261213010327def102` and defers the sha to the row note; that note is not in this clone | P (form) + NIC (sha/bytes) | a builder commit existed before READY and was superseded by the landed commit | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `ec7c51622338b738632fa863d2c86b2bc4a0d8ac`, parent `92509ab4942fc3d9e4dc9c951b93e909c43f6930`, author == committer, both 2026-12-12T20:55:24-05:00 = 2026-12-13T01:55:24Z, 1 file +374 -0 (`studies/git29-wave243-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten) |
| E7 | LANDED note / done_at | landed commit `ec7c516`, at 2026-12-13T02:00:00Z | B (+M for the landed commit) | the row left the seat at this instant; commit->done = 276 s | any hub note second beyond the relayed `done_at` |
| E8 | Landed equivalence | blob `756ce071c189` at `ec7c516` == blob at HEAD for the wave243 file; ancestor exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213010327def102` = 1 line); this brief relays no FIX for git29 or any tranche-2 seat; gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave243 payload line 4 and READY stanza lines 372-374 spell this row `t_261213010327def102`, matching the landed subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->claim 840 s (14m00s); claim->READY 688 s (11m28s); filed->READY 1528 s; READY->landed 1589 s (26m29s); landed->done 276 s; READY->LANDED 1865 s (31m05s); filed->done 3393 s (56m33s) | B + D + M | every leg is a point value (all five clocks relayed, decoded or measured); pre-READY share 45.0%, READY->landed share of READY->LANDED 85.2% | the split of claim->READY into mirror-wait vs builder work (E2) |
| E12 | Refill leg (this fill20b row) | done 02:00:00Z -> probe 02:04:48Z (288 s, OPEN=0) -> probe 02:07:27Z (447 s after done, 159 s after probe 1) -> this row filed 2026-12-13T02:10:28Z (D) = 628 s after done, 181 s after probe 2 | B + D | the fill20b wave was filed 181 s after the second OPEN=0 probe, identical zero-set | the trigger instant inside the probe->file interval |

## Evidence table — chain legs priced

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> claim (1->2) | 840 s (14m00s) | derived -> hub note (B) | measured on brief inputs; mirror-only pickup wait |
| claim -> SEEN+READY (2->4) | 688 s (11m28s) | hub note -> hub note (B) | measured; builder + SEEN pytest leg, internal split NIC |
| READY -> landed commit (4->6) | 1589 s (26m29s) | hub note (B) -> committer (M) | measured, mixed clocks labelled; the wait sits here |
| landed commit -> LANDED note (6->7) | 276 s | committer (M) -> hub note (B) | measured; sweep lag |
| READY -> LANDED (4->7) | **1865 s** | hub note -> hub note (B) | **point value on brief inputs** |
| filed -> LANDED (1->7) | 3393 s (56m33s) | derived -> hub note | measured; row age at land |
| LANDED -> probe 1 (7->E12) | 288 s | hub note -> hub probe (B) | zero-confirmation leg starts |
| probe 1 -> probe 2 | 159 s | hub -> hub (B) | the two-probe confirmation cost |
| probe 2 -> this row filed | 181 s | hub (B) -> derived (D) | refill cadence |

Share arithmetic (D, recomputed this session): of the 3393 s filed->LANDED life,
filed->READY is 1528 s (45.0 %) and READY->LANDED is 1865 s (55.0 %); READY->commit
(1589 s, 85.2 % of READY->LANDED) + commit->note (276 s, 14.8 %) = 1865 s exactly.
Predecessor contrast (wave243 payload, measured there): READY->LANDED 168 s split
27 s + 141 s, with 98.2 % of life pre-READY — this row inverts that shape: the claim
leg is relayed and short, and the landing-queue leg before the commit dominates.

## Tranche-2 position — allocated seats with READY relayed (17 of 20, brief clocks)

Tier B READY seconds and `done_at` from this brief's allocation lines; latencies are
stdlib `datetime` arithmetic recomputed this run, never inherited. The 20 allocated
zeroed seats are the brief's set; git3/git6/git7 (SL-PLAN round 39 rows, done
02:01:02Z / 02:00:58Z / 02:01:00Z) carry no READY second on their allocation lines, so
they sit in the 62 s done window but outside this latency table. READY1 pending at
brief time: git5 (READY 01:55:35Z, sole tranche-2 remainder at checker close, brief).

| Pos (done order) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git29 | 01:28:55 | 02:00:00 | 1865 |
| 2 | git40 | 01:28:58 | 02:00:02 | 1864 |
| 3 | git32 | 01:29:39 | 02:00:11 | 1832 |
| 4 | git47 | 01:29:54 | 02:00:13 | 1819 |
| 5 | git41 | 01:30:09 | 02:00:19 | 1810 |
| 6 | git43 | 01:30:19 | 02:00:22 | 1803 |
| 7 | git50 | 01:30:35 | 02:00:27 | 1792 |
| 8 | git39 | 01:30:53 | 02:00:33 | 1780 |
| 9 | git31 | 01:30:57 | 02:00:35 | 1778 |
| 10 | git36 | 01:30:57 | 02:00:38 | 1781 |
| 11 | git45 | 01:31:07 | 02:00:40 | 1773 |
| 12 | git46 | 01:31:07 | 02:00:43 | 1776 |
| 13 | git34 | 01:31:30 | 02:00:45 | 1755 |
| 14 | git37 | 01:31:53 | 02:00:48 | 1735 |
| 15 | git48 | 01:32:24 | 02:00:51 | 1707 |
| 16 | git38 | 01:32:36 | 02:00:53 | 1697 |
| 17 | git44 | 01:39:39 | 02:00:55 | 1276 |

Derived tranche numbers (all stdlib, this run): READY span **644 s**
(01:28:55Z-01:39:39Z), done span **55 s** (02:00:00Z-02:00:55Z) for this subset, span
difference **-589 s**; full 20-seat done window is 62 s (02:00:00Z-02:01:02Z). Done
order matches READY order at every position except the two exact READY-second ties
(git31/git36 both 01:30:57Z, done 3 s apart in that listing order; git45/git46 both
01:31:07Z, done 3 s apart) — ties a fused second cannot order, not seat-speed readings.
Excluding git44 (READY 01:39:39Z, 423 s after the next-latest READY at 01:32:36Z), the
16-seat spans are READY 221 s, done 53 s, span difference -168 s, and latencies fall
1865 s -> 1697 s by that arithmetic alone. git29's 1865 s is position 1 in both orders
and the cohort maximum latency (sorted latencies run 1276 s..1865 s; the median, 9th of
17, is git39's 1780 s). Landed-commit clocks (M) for these 17 rows cluster
01:55:24Z-01:57:32Z (128 s span), commit order beginning with git29 `ec7c516` at
01:55:24Z — so the READY->commit wait (1589 s for git29) is queue wait for the sweep,
not builder time after READY.

## Findings

**F1 — READY->LANDED is a point value here, and its wait sits before the landed commit.**
READY second (01:28:55Z, B) and done second (02:00:00Z, B) are both relayed, so
READY->LANDED = 1865 s = READY->landed 1589 s (85.2%, M clock 01:55:24Z) + landed->done
276 s. Quoting the 276 s landed leg as "the landing wait" would understate the leg by
1589 s (E11). The predecessor row's shape was the inverse (27 s + 141 s = 168 s,
`studies/git29-wave243-landing-1212.md:163-168`): same seat, next cycle, the wait moved
from post-commit sweep lag to pre-commit queue wait. Both sub-legs need their own stamp.

**F2 — The latency fall is span arithmetic; the only ordering exceptions are ties.**
READY seconds spread over 644 s collapse into a 55 s flip window (span difference
-589 s; -168 s excluding git44's late READY), so each seat's latency falls mechanically
as position advances. Done order equals READY order except at the two fused-second
ties (git31/git36, git45/git46, each done 3 s apart) — a tie the fused-second form
cannot order. git29's 1865 s (position 1, the maximum) and git44's 1276 s (position 17,
READY 423 s after the next latest) are positions in that arithmetic, not speed readings.

**F3 — The pre-READY leg is now split by the relayed claim second, and it is not the
dominant leg.** Filed->done is 3393 s; 1528 s (45.0%) elapsed before SEEN+READY, split
840 s filed->claim (mirror-only pickup) + 688 s claim->READY (builder + SEEN pytest,
internal split NIC, E2/E11). Against the predecessor's 98.2% pre-READY life with claim
instant n/p (`studies/git29-wave243-landing-1212.md:179-185`), the relayed claim second
is what turns a censored leg into two priced legs. A report quoting only READY->LANDED
(1865 s, 55.0%) hides the pickup wait; a report quoting only filed->done hides the
landing queue. Both need their stamps.

**F4 — First-try in the bounded sense: zero FIX rounds in evidence.** Exactly one
landed commit names this row (E9/E6), the gate's newest-READY rule means the landed
READY is the 01:28:55Z one with SEEN fused before it and no FIX after it in any relayed
evidence, and this brief names no FIX for git29 (nor for any other tranche-2 seat). The
contrast form is the predecessor audit's own bound
(`studies/git29-wave243-landing-1212.md:189-200`): board FIX notes are not in this
clone, so a FIX issued and answered before landing cannot be excluded from git evidence
alone. "First-try" for git29 is honest only in the bounded form: "1 landed commit,
FIX rounds: none in evidence."

**F5 — The refill is the measured recovery, and it costs two probes.** Done
(02:00:00Z) -> probe 1 (02:04:48Z, 288 s) -> probe 2 (02:07:27Z, identical OPEN=0,
159 s later) -> this row filed 02:10:28Z (181 s after probe 2, 628 s after done).
The wave243 precedent priced the same cadence at 129 s probe gap + 143 s refill
(`studies/git29-wave243-landing-1212.md:172-177,247-254`); here 159 s + 181 s. A
single OPEN=0 read (a mid-flip snapshot) never provides the confirmation the pair
does. Scoped landed >=1098 (cycle249, brief) is census state; no transition into it
is claimed here.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket, and put the wait in the right sub-leg),
**C2** replayability (a second reader derives the same numbers from labelled clocks),
**C3** cost (5 = a habit the fleet already has), **C4** no invented data
(brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split READY->LANDED at the landed commit and quote the span difference before any latency comparison: git29 is 1589 s + 276 s (85.2% pre-commit queue wait), cohort commits cluster in 128 s, and the subset span difference is -589 s, so 1865 s -> 1276 s is arithmetic, not seat speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the claim second and its class (mirror-only / BURST-404) beside the fused SEEN+READY second on every allocation line, as this brief does: it is what splits filed->READY into 840 s pickup + 688 s claim->READY here instead of leaving 98.2% of a life censored.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Bound a seat-zero with last-done stamp + two identical probes, never one read: 288 s to probe 1, 159 s probe gap, 181 s probe->refill here (F5), cause UNCOUNTED until a hub instant for an intervening row exists.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" — never bare "first-try" (F4).** | 4 | 4 | 5 | 4 | **17** |
| 5 (REJECTED) | **Quote a single READY->LANDED or filed->done number as a seat-speed reading.** Refuted here twice over: 1865 s is the cohort maximum at position 1 by span arithmetic (F1/F2), and 45.0% of the same life is pre-READY pickup (F3). | 1 | 2 | 5 | 1 | **9** |

**Winner: rule 1 (20/20) — DO THIS FIRST: split READY->LANDED at the landed commit
(1589 s + 276 s) and quote the -589 s span difference before any tranche-2 latency,
because at -589 s the 1865 s -> 1276 s fall is arithmetic, done order is READY order
throughout (the two fused-second ties aside), and git29's maximum
1865 s means nothing until that is said.** Rule 2 lands next: the relayed mirror-only
claim second is what made this file's 840 s / 688 s split a point value (the git29 line
still relays no BRIEF-MIRROR second or READY sha — E2/E4). Rule 3 keeps the zero
confirmed, not assumed. Rule 4 stops "first-try" overstating a row whose FIX absence is
a bounded negative, not a hub read. Rule 5 is rejected: a single latency number for
this row is refuted by its own split.

## First executable builder step (rank 1, as its own row)

- Add a pure readout `landing_leg_report(ready_at, commit_at, done_at, ready_span,
  done_span)` returning the two sub-legs and the span difference, verdict
  `SPAN-ARITHMETIC` when the latency ordering is explained by span collapse — never a
  seat speed, never a cause.
- Red first, then green: replay this row's measured inputs (READY 2026-12-13T01:28:55Z,
  commit 2026-12-13T01:55:24Z, done 2026-12-13T02:00:00Z; subset spans 644 s / 55 s)
  expecting 1589 s + 276 s = 1865 s and span difference -589 s (red: no such readout
  exists today); then the readout so the sweep report prints it per seat (green).
- Falsifier: a hub instant for a FIX note after the 01:28:55Z READY would replace the
  bounded first-try verdict with a measured FIX leg — the readout must accept that
  instant and price it, not defend the guess.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q`.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** Claim, SEEN+READY, done_at, both
  probes, the sweep window and scoped landed >=1098 are quoted from the fill20b brief;
  the hub is not readable from this worktree. A fresh live probe at study time would
  supersede the probe stamps here — none is claimed.
- **READY sha and BRIEF-MIRROR/AGENT-PULSE seconds are NIC.** The allocation line relays
  the claim second and class and the fused SEEN+READY second, but no READY sha and no
  mirror/pulse second (E2/E4/E5); the landed squash `ec7c516` is the only sha this
  audit can measure (M).
- **Three of 20 allocated seats carry no READY second** (git3/git6/git7, SL-PLAN round
  39 rows): they are inside the 62 s done window but outside every latency number here.
  Any "20-seat latency" claim would invent their READY seconds.
- **First-try is as-recorded (F4).** A board FIX answered before landing would leave no
  git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (M); LANDED, claim and probe
  seconds are hub/brief (B). Same-zone subtraction is guarded by stating both; the
  276 s commit->done lag inherits any uniform skew.
- **This study changes no code and no provider/model rule** (C10/C12 unaffected): it
  orders existing commits, carriers and probe reads only.

## Sources (dated; reference date 2026-12-13)

Age classes per `tools/study_freshness_check.py:30,73-77`: tool sources within 60 days,
method sources within 2 years; proven arithmetic is flagged and not counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20b brief (row t_261213021028b2a450, cycle249): 20 allocations with done seconds (git29 claimed mirror-only 01:17:27Z, SEEN+READY 01:28:55Z, done 02:00:00Z), sweep window 02:00:00Z-02:01:02Z, probes 02:04:48Z/02:07:27Z OPEN=0 identical, scoped landed >=1098 (cycle249), READY1 git5 pending | 2026-12-13 | tool (60d) | E2-E4/E7/E11/E12; tranche table; F3, F5 |
| S2 | git replay this session at HEAD `5134f49`: landed commit `ec7c51622338b738632fa863d2c86b2bc4a0d8ac` (parent `92509ab4942f`, author == committer 2026-12-12T20:55:24-05:00, 1 file +374), blob `756ce071c189` == HEAD blob, ancestor exit 0, exactly 1 `--all --grep` hit for the row; cohort commits 01:55:24Z-01:57:32Z | 2026-12-13 | tool (60d) | E5/E6/E8/E9/E11; F1, F4 |
| S3 | method: the audited row's own landed payload — `studies/git29-wave243-landing-1212.md` (landed commit `ec7c516`, 2026-12-13): predecessor chain 27 s + 141 s = 168 s, 98.2% pre-READY bound, bounded first-try form and tier/clock form reused here | 2026-12-13 | method (2y) | E5/E10; F1-F5; form |
| S4 | method: wave247 span-difference precedent — `studies/git35-wave247-landing-1212.md` (study date 2026-12-12): point-value READY->done discipline, span difference -137 s, tie handling | 2026-12-12 | method (2y) | F2; ranking rule 1 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers on green pytest `:530`, `notes_of` drops `at` `:102-106` | 2026-12-12 | tool (60d) | E2-E4; evidence boundary |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, FIX after it holds (`:134-137`) | 2026-12-09 | tool (60d) | E9; F4 |
| S7 | tool: lander wave batching — `studies/lander-wave-batching-1210.md` (2026-12-11): lands drain in a tight window after a queue wait, the tranche shape seen again at 02:00:00Z-02:01:02Z | 2026-12-11 | tool (60d) | F1/F2 context |
| S8 | tool: READY-to-LANDED latency distribution — `studies/ready-to-landed-latency-1210.md` (2026-12-10): READY->LANDED legs priced as point values against relayed seconds | 2026-12-10 | tool (60d) | F1 context |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |

Dated tally: S1-S9 = 9 dated sources (proven `datetime` arithmetic for every delta,
span and share above is not counted), every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave249-landing-1212.md`
  -> `31` (exit 0; ≥5 required; checker sub-agent run this session, re-run after
  this Check section was filled in).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave249-landing-1212.md` -> `studies/git29-wave249-landing-1212.md:
  dated=18 oldest=2026-12-09 reference=2026-12-13` (exit 0, no STALE line;
  checker sub-agent run this session).
- Arithmetic spot-check (stdlib `datetime`, recomputed this session and by the
  checker): legs 840/688/1528/1589/276/1865/3393 s, shares 45.0%/85.2%, subset
  spans 644/55/-589 s, excl-git44 spans 221/53/-168 s, median 1780 s, commit
  cluster 128 s, probe legs 288/159/181/628 s — all exact, no mismatch found.
- Squash spot-check (measured this session): `ec7c51622338` is an ancestor of
  HEAD; blob `756ce071c189` identical at `ec7c516` and HEAD; exactly 1 commit
  in `--all` naming the row id.
- Scope: `git status --porcelain` shows this new studies file (untracked) plus
  the pre-existing `opencode.json` harness seat-config edit, which stays
  unstaged and out of the commit (in-tree precedent,
  `studies/git29-wave243-landing-1212.md:358-361`).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  82.53s (0:01:22)` (exit 0; checker sub-agent run this session; this row adds
  no code).

## READY

READY: branch `burst/t_261213021028b2a450`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit left uncommitted and unstaged). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3.

## FILES

- studies/git29-wave249-landing-1212.md (new; the only file this row adds).
