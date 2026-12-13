# git38 wave241 landing 1212: auditing my own fill4d row t_261212235747a0f13b — SEEN+READY ~00:15:31Z sha `d7d21b1a3a19`, squash `b91100e` 00:27:32Z, done 00:31:28Z — READY->done ~957 s, filing->done 2021 s with 52.6% pre-READY, position 17 of 20 in the wave241 chain, lag 236 s

Study date: 2026-12-13
Seat: git38 · Audited row: t_261212235747a0f13b (SL-GOAL fill4d study row, cycle238 replacement; its
payload is `studies/git38-wave238-landing-1212.md`) · This (fill20) row: t_2612130039480e005b
Slug: `git38-wave241-landing-1212.md` · File: `studies/git38-wave241-landing-1212.md`
Vehicle landed by the audited row: `studies/git38-wave238-landing-1212.md` (squash
`b91100efb845eb2bc17313572a9905f14013c349`, 1 file +223 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git38-wave241-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git38-wave241-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave241` -> 0. No row landed this slug first, so nothing is stood
down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20 brief (cycle241 replacements); burst_lander flips
  00:29:57Z-00:31:39Z zeroed the twenty allocated seats, leader probes 2026-12-13T00:33:53Z
  and 2026-12-13T00:36:34Z each OPEN=0 (00:33:53Z + 00:36:34Z identical), scoped landed
  >=1046 (cycle241), other-open-rows: git15 (00:28:06Z) / git42 (00:30:20Z) READY pending
  lander. This worktree branch is `burst/t_2612130039480e005b` at HEAD
  `515968e353b54325358e1757e39c21c7df61283f`, committer 2026-12-12T20:10:19-05:00 =
  2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `b91100e` is an ancestor
  of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:19:24Z (`date -u`, read this session before
  the first edit to this file; the slug keeps its fleet `1212` form).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
for the audited row are not in this clone except as relayed here).
**B~** = brief-relayed with the brief's own `~` (approximate second, never smoothed to a
point). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC).
**P** = quoted by a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured in the seat chain before
this file: `tools/` holds `study_freshness_check.py` only), so this 5-part note ships
inside the row's only file, as in `studies/git38-wave238-landing-1212.md:39-70`.

- ASKS: audit my own just-landed row t_261212235747a0f13b (brief: fill4d row claimed ->
  SEEN+READY ~00:15:31Z sha `d7d21b1a3a19`, done 00:31:28Z): its note chain
  claim -> SEEN+READY at/by/sha -> LANDED sha/at, READY->LANDED latency, first-try or
  FIX rounds, its place in the wave241 mass landing (00:29:57Z-00:31:39Z), then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git38-wave216` -> `git38-wave238` -> this
  file) instead of rebuilding the method. What is new here: (a) the payload is the wave238
  audit itself, so its READY stanza (line 217) names a *different* builder sha
  `496da12c03c0...` than the hub READY sha this brief relays (`d7d21b1a3a19`) — a two-sha
  join no prior git38 audit graded; (b) the READY second carries the brief's `~`, so the
  READY legs are approximate points, not exact seconds; (c) wave241 is a 20-seat mass
  landing, so position/span arithmetic replaces the 4-seat wave238 reading.
- DATA: (a) brief clocks (B/B~): SEEN+READY ~00:15:31Z sha `d7d21b1a3a19`, done 00:31:28Z,
  flips 00:29:57Z-00:31:39Z, probes 00:33:53Z/00:36:34Z OPEN=0, scoped landed >=1046
  cycle241, sibling READY seconds for all 20 allocated seats; (b) measured in this clone
  (M): squash `b91100e` (parent `8a046ff5` git31, tree `275dfb5a`, author == committer =
  landing bot, both 2026-12-12T19:27:32-05:00 = 2026-12-13T00:27:32Z, 1 file +223), blob at
  `b91100e` == blob at HEAD for the wave238 file (ancestor exit 0, diff 0 lines), both
  builder shas fatal (`git cat-file`), subject branch absent local and remote-tracking
  (147 remote-tracking refs, 0 named `235747`); (c) the full 20-seat parent chain and
  squash stamps read the same way.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave241 table for the 20 allocated seats; (4) leg decomposition (filing / READY~
  / squash / done, plus wait-to-sweep-start); (5) first-try bounded negative;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave241 table
  (20 seats, consecutive parent chain), legs decomposed (1064 s / ~721 s / 236 s),
  9 dated sources, ranked conclusion (first = do first), CHECK/freshness/suite measured
  below.

## Question

My fill4d row t_261212235747a0f13b (the wave238 audit) was claimed, posted
SEEN+READY ~00:15:31Z with sha `d7d21b1a3a19`, and landed in the wave241 mass landing at
00:31:28Z. What does its note chain prove, what did READY->LANDED cost, was it first-try
or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is ~957 s as an *approximate* point (the brief's `~`
on 00:15:31Z), split ~721 s READY~->squash + 236 s squash->flip; 52.6% of filing->done
(1064 s of 2021 s) is pre-READY claim/work with no carrier in this clone; its squash is
position 17 of 20 in one consecutive parent chain (squash span 125 s, flip span 102 s,
span difference -23 s), so its 236 s lag sits mid-band (231-254 s) by sweep position, not
seat speed; and there is no FIX or BURST round in evidence — one relayed SEEN+READY, then
one LANDed squash (F5).

## Evidence table — audited row t_261212235747a0f13b

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T23:57:47Z (row-id digits `261212235747`) | D | the row existed from that instant | when git38 claimed it |
| E2 | Claim / pickup (+ any BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg) | no carrier in this clone: subject branch `burst/t_261212235747a0f13b` absent local and among 147 remote-tracking refs (0 named `235747`, measured); this brief relays only the word "claimed" with no second and no BURST/MIRROR/PULSE note for git38 | NIC + B (word only) | the seat claimed it between filing and SEEN+READY, by construction | the claim second; any 404/mirror/pulse leg; the claim-to-work split |
| E3 | SEEN + READY at / sha | ~00:15:31Z (2026-12-13), sha `d7d21b1a3a19` | B~ (at/sha) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha = `git rev-parse HEAD` then `[:12]` at `:532,538`); same-second posting is the code's normal shape | the exact READY second (the `~` is unquantified in the brief); the builder tip's bytes: `git cat-file -t d7d21b1a3a19` is fatal here |
| E4 | Builder commits | payload's own READY stanza (`studies/git38-wave238-landing-1212.md:217`, tier P): first-add sha `496da12c03c0c0b872d2b22f6125d3158fe94448`, "A second commit on this row restates that sha"; hub READY sha (E3) is `d7d21b1a3a19` | P + B + M (absence) | at least two distinct builder shas are named for this row in two independent records, and the payload itself claims >=2 commits (first-add + a second) | which sha is ancestor of which, or that `d7d21b1a3a19` *is* the second commit's tip — that join is consistent with the payload wording but unprovable here: both shas are fatal to `git cat-file` in this clone |
| E5 | Landed squash | `b91100efb845eb2bc17313572a9905f14013c349`, parent `8a046ff5159a` (git31), tree `275dfb5a`, author == committer = landing bot, both 2026-12-12T19:27:32-05:00 = 2026-12-13T00:27:32Z, 1 file +223 -0 (`studies/git38-wave238-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id in `--all` | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | sha `b91100e`, at 00:31:28Z (2026-12-13) | B (+M for the sha) | the row left the seat at this instant; squash->flip = 236 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `968d24407930` at `b91100e` == blob at HEAD for the wave238 file; `git diff b91100e..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the merged tree carried; nothing was lost after landing | equality against either builder sha's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row; this brief relays no BURST and no FIX for git38 (its only FIX narrative is git23's, allocation + other-open-rows); the gate holds on FIX-after-READY (`superleader/land_gate.py:110-138`) | M + B | a bounded negative for a FIX round after READY and for a relayed BURST round before it | a hub FIX/BURST note with no git trace and no brief relay |
| E9 | Two builder shas, one squash | payload READY sha `496da12c03c0...` (P, wave238 file line 217) vs hub READY sha `d7d21b1a3a19` (B~, E3); squash `b91100e` (M, E5) is the only sha that joins both records in this clone | M + B + P | the discrepancy is structural, not a typo hunt: payload names its first-add commit, hub names the branch head at READY, and the lander rewrites both into `b91100e` | the parentage `496da12c` -> `d7d21b1a` claimed by inference in E4 |
| E10 | READY latencies | filing->READY~ 1064 s; READY~->squash ~721 s; squash->done 236 s; READY~->done ~957 s; filing->squash 1785 s; filing->done 2021 s (33m41s) | D + B~ + B + M | READY->done decomposes exactly as ~721 + 236 = ~957, and ~721 itself splits as 612 s ready-to-sweep-start (00:15:31Z -> 00:25:43Z) + 109 s sweep position (00:25:43Z -> 00:27:32Z); pre-READY share 52.6%, READY~->done share 47.4% | any sub-second precision on the READY legs (the `~`); the split of filing->READY~ into claim/work (E2) |
| E11 | Refill leg (this fill20 row) | done 00:31:28Z -> probe 00:33:53Z (145 s, OPEN=0) -> probe 2026-12-13T00:36:34Z (306 s, OPEN=0) -> this row filed 2026-12-13T00:39:48Z (D) = 500 s after done, 194 s after probe 2 | B + D | the fill20 wave was filed 194 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave241 allocated seats (20 commits, one parent chain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at` and
READY seconds from this brief (git38's READY carries the brief's `~`, E3), tier D filing
from row-id digits where used. Lags and ages are stdlib `datetime` arithmetic recomputed
this run, never inherited. Parent chain is consecutive (each squash's parent is the
previous seat's squash): `de947995` -> git49 `9f0d767c` -> git17 `e0939861` -> git33
`a1a61993` -> git9 `65f62a84` -> git10 `46266df3` -> git39 `5cd7b1c3` -> git36
`bffab256` -> git8 `fe54a028` -> git40 `be2afdef` -> git5 `5015080a` -> git35 `751a3a6f`
-> git7 `c6555f05` -> git32 `deb3ac40` -> git6 `e300976f` -> git34 `200a47f3` -> git31
`8a046ff5` -> git38 `b91100ef` -> git37 `49e1b2f2` -> git23 `a7946bcb` -> git41
`a4e7b78a`. These twenty are the allocated zeroed seats, not a claimed complete wave census
(git15/git42 were still READY-pending per the brief's other-open-rows).

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git49 | `9f0d767c0846` | 00:25:43Z | 00:10:04Z sha `63669c7362d6` | 00:29:57Z | 254 | 1193 |
| 2 | git17 | `e09398617fcf` | 00:25:50Z | 00:11:35Z sha `61c9304fefaa` | 00:30:01Z | 251 | 1106 |
| 3 | git33 | `a1a619931dab` | 00:26:09Z | 00:11:51Z | 00:30:06Z | 237 | 1095 |
| 4 | git9 | `65f62a84f5ee` | 00:26:16Z | 00:12:09Z | 00:30:11Z | 235 | 1082 |
| 5 | git10 | `46266df30ae4` | 00:26:25Z | 00:12:16Z | 00:30:19Z | 234 | 1083 |
| 6 | git39 | `5cd7b1c39ee2` | 00:26:31Z | 00:12:39Z | 00:30:23Z | 232 | 1064 |
| 7 | git36 | `bffab2565c54` | 00:26:34Z | 00:12:54Z | 00:30:28Z | 234 | 1054 |
| 8 | git8 | `fe54a02861da` | 00:26:39Z | 00:12:59Z | 00:30:35Z | 236 | 1056 |
| 9 | git40 | `be2afdefd0c3` | 00:26:42Z | 00:13:03Z | 00:30:41Z | 239 | 1058 |
| 10 | git5 | `5015080a6fad` | 00:26:48Z | 00:13:14Z sha `8d2ed5f156c8` | 00:30:47Z | 239 | 1053 |
| 11 | git35 | `751a3a6fac19` | 00:26:56Z | 00:13:16Z | 00:30:49Z | 233 | 1053 |
| 12 | git7 | `c6555f0514aa` | 00:27:02Z | 00:13:21Z | 00:30:54Z | 232 | 1053 |
| 13 | git32 | `deb3ac409268` | 00:27:09Z | 00:13:41Z | 00:31:05Z | 236 | 1044 |
| 14 | git6 | `e300976f5cf9` | 00:27:16Z | 00:14:14Z | 00:31:10Z | 234 | 1016 |
| 15 | git34 | `200a47f31a26` | 00:27:23Z | 00:14:46Z | 00:31:16Z | 233 | 990 |
| 16 | git31 | `8a046ff5159a` | 00:27:27Z | 00:15:07Z | 00:31:23Z | 236 | 976 |
| 17 | git38 | `b91100efb845` | 00:27:32Z | ~00:15:31Z sha `d7d21b1a3a19` | 00:31:28Z | 236 | ~957 |
| 18 | git37 | `49e1b2f2ea37` | 00:27:37Z | 00:16:29Z | 00:31:34Z | 237 | 905 |
| 19 | git23 | `a7946bcb412f` | 00:27:42Z | 00:16:36Z sha `11d5ce2b7de5` (re-READY) | 00:31:36Z | 234 | 900 |
| 20 | git41 | `a4e7b78a0986` | 00:27:48Z | 00:24:34Z | 00:31:39Z | 231 | 425 |

Derived wave numbers (all stdlib, this run): squash span **125 s** (00:25:43Z-00:27:48Z),
flip span **102 s** (00:29:57Z-00:31:39Z), span difference **-23 s**; lags stay in
231-254 s (median 235.5 s) while READY seconds spread over **870 s** (00:10:04Z-00:24:34Z,
with git41's READY 478 s after the next-latest, an outlier that also explains its 425 s
READY->done against a 1053 s wave median). git38's READY~->done ~957 s is simply its
00:15:31Z READY second minus the fixed sweep: 612 s waiting for the sweep to start at
00:25:43Z, then 109 s to its position-17 squash, then the 236 s flip lag. Later READY
seconds wait less by construction; no seat here is faster or slower in any leg the clone
can measure.

## Findings

**F1 — READY->done ~957 s is a sweep-wait reading, not a seat-speed reading (E10, wave
table).** The lander's first wave241 squash stamps at 00:25:43Z. Every READY before that
instant waits (sweep-start minus READY) plus its squash position offset; git38's
00:15:31Z READY therefore carries 612 s of pure wait-to-sweep plus 109 s of position.
Quoting "~957 s" or the 236 s lag as git38 performance would credit/blame the seat for the
sweep's start time and its place in the chain. Compare wave238's F3 span arithmetic: the
same identity, now over 20 seats with span difference -23 s.

**F2 — The `~` on this row's READY second is the only approximate clock in the wave
(E3/E10).** Nineteen siblings carry exact READY seconds in this brief; git38's carries
`~00:15:31Z`. The tilde propagates to READY~->squash (~721 s) and READY~->done (~957 s)
but touches nothing else: filing (D), squash (M) and done (B) are exact, so
filing->done 2021 s and the 236 s lag stay point values. Wave238's brief relaying an exact
READY second is what turned that audit's band into a point (its F2); this brief's tilde
hands this audit a half-point. The fix is one relayed second, already fleet habit.

**F3 — Two builder shas name one row, and only the squash joins them (E4/E9).** The
payload's READY stanza names its first-add commit `496da12c03c0...` and says a second
commit restates it; the hub READY this brief relays names `d7d21b1a3a19`. Neither object
exists in this clone, so the parentage between them is inference, not proof — but the
*wiring* is provable: payload-first-add (P) + hub-head (B) + squash `b91100e` (M) are
three records of one landing, and the squash subject carries the row id both audits need.
A reader joining payload to hub by sha alone would fail; joining by row id + squash
succeeds. That is the replayable join today, and it should be named as such.

**F4 — Over half this row's life is pre-READY and carrier-less (E1/E2/E10).** Filing
23:57:47Z -> READY~ 00:15:31Z is 1064 s (52.6% of filing->done) with no claim second, no
BURST-404, BRIEF-MIRROR or AGENT-PULSE leg in evidence: the branch is gone and the brief
relays only the word "claimed". Against wave238's audited row (85.6% pre-BURST cohort
wait over a 4h13m life), this fill4d row is a short refill-life row — filed 844 s (D+B,
wave238 E12) after the previous wave's done — so its pre-READY leg is claim/work latency
the clone cannot split. Reporting "2021 s filing->done" without the 52.6% would hide that
more than half of it is the unobserved leg.

**F5 — First-try in the bounded sense: zero FIX rounds and zero BURST rounds in
evidence.** Exactly one squash names this row (E8), the gate's newest-READY rule means
the landed READY is the ~00:15:31Z one with SEEN before it and no relayed FIX after it
(`superleader/land_gate.py:110-138`), and this brief — which narrates git23's full
RED-push -> FIX -> re-READY chain in detail — narrates no failure leg for git38. The
bounded form matters because the claim/BURST carriers are NIC (E2): "first-try in
evidence, claim leg not in clone" is provable; bare "first-try" is not.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (brackets/tildes where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the sweep decomposition before any READY->done or lag comparison in a mass landing: wave241 squash span 125 s, flip span 102 s (difference -23 s), lags 231-254 s; git38's ~957 s = 612 s wait-to-sweep-start + 109 s position + 236 s flip lag.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second exact, never with a bare `~`: this brief's `~00:15:31Z` is the wave's only approximate clock and it downgrades READY~->squash (~721 s) and READY~->done (~957 s) while filing/squash/done stay exact.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Join payload to hub by row id + squash sha, and label builder-sha relations as inference: payload first-add `496da12c03c0...` (P) vs hub READY head `d7d21b1a3a19` (B~) are both absent in-clone; squash `b91100e` is the only provable join.** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Stamp four clocks per row — filed, claimed-or-NIC, READY, squash/flip — and report the pre-READY share (52.6% here), because it is the leg no carrier in the clone can split.** | 5 | 4 | 5 | 4 | **18** |
| 5 | **Grade clean landings in the bounded form — "first-try in evidence, claim leg NIC" + FIX/BURST counts in evidence — never bare "first-try" when the claim carrier is absent.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: decompose every wave241 READY->done into
wait-to-sweep-start + position + flip lag before comparing seats, because at span
difference -23 s and a 870 s READY spread collapsing into 125 s of squashes, git38's
~957 s and 236 s lag are sweep arithmetic, not seat readings.** Rule 2 lands next: one
exact relayed READY second per brief restores point values and costs nothing the fleet
does not already do for nineteen of twenty seats. Rule 3 keeps the two-sha join honest.
Rule 4 keeps the 52.6% pre-READY share visible. Rule 5 stops "first-try" overstating a
chain whose claim leg is not in the clone.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20 brief (row t_2612130039480e005b): audited row SEEN+READY ~00:15:31Z sha `d7d21b1a3a19`, done 00:31:28Z, twenty allocations with READY seconds/shas, flips 00:29:57Z-00:31:39Z, probes 00:33:53Z/00:36:34Z OPEN=0, scoped landed >=1046 (cycle241), git15/git42 READY pending | 2026-12-13 | tool (60d) | E2/E3/E6/E8/E10/E11; F1, F2, F5 |
| S2 | git replay this session at HEAD `515968e`: 20-squash consecutive parent chain `de947995` -> git49 `9f0d767c` -> ... -> git38 `b91100e` (full `b91100efb845eb2bc17313572a9905f14013c349`, parent `8a046ff5159a`, tree `275dfb5a`, 1 file +223) -> git41 `a4e7b78a`, blob `968d24407930` == HEAD blob, ancestor exit 0, builder shas `d7d21b1a3a19`/`496da12c03c0...` fatal, subject branch absent local/remote-tracking | 2026-12-13 | tool (60d) | E4/E5/E7/E9; F1, F3 |
| S3 | method: the audited row's own landed payload — `studies/git38-wave238-landing-1212.md` (squash `b91100e`, 2026-12-13 UTC): header line 5 row id, line 217 READY stanza naming first-add sha `496da12c03c0...` and the second-commit restatement, E12 refill clocks reused | 2026-12-13 | method (2y) | E4/E9/E11; F3, F4 |
| S4 | method: the seat chain before it — `studies/git38-wave216-landing-1212.md` and `studies/git38-wave206-landing-1212.md` (git38 landing audits, 2026-12-12) | 2026-12-12 | method (2y) | chain form; F2 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `STALL_S` :36, rc 124/125 cut :216, door-fault handling :398, SEEN :537 / READY :538 writers (sha `[:12]` :538) | 2026-12-12 | tool (60d) | E3; F5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-138` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E8; F5 |
| S7 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` (2026-12-10) and `studies/ready-to-landed-wait-1210.md` (2026-12-10); rc125 forensics — `studies/push-failure-forensics-1210.md` (2026-12-10) | 2026-12-10 | method (2y) | E3 classing; F2 bracket-to-point contrast |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E10/E11; wave table |

Dated tally: S1-S9 = 9 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave241-landing-1212.md` -> **25** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave241-landing-1212.md` -> exit 0, `dated=18 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, measured this session; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130039480e005b`; sha `9d56c7374da42e4ac80038ba40df14740ff9706a` — the commit that first added this file alone (one file +258 lines). The brief CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **25** >= 5 required; freshness exit 0 `dated=18` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git38-wave241-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
