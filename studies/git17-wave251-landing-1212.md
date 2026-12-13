# git17 wave251 landing 1212: auditing my own fill21 row t_26121301515821bb65 — SEEN+READY 02:16:44Z, squash `2c82c76` 02:26:45Z, done 02:29:39Z — READY->done 775 s as a point (601 + 174), 14th READY of 19 timed / 16th done of 22, READY span 888 s compressing to a 45 s done span (-843 s), filing->READY 1486 s (65.7% pre-READY), interior NIC, no FIX in evidence

Study date: 2026-12-13
Seat: git17 · Audited row: t_26121301515821bb65 (SL-GOAL fill21 study row, cycle247
replacement; its payload is `studies/git17-wave247-landing-1212.md`) · This (fill22)
row: t_26121302362283bc2d
Slug: `git17-wave251-landing-1212.md` · File: `studies/git17-wave251-landing-1212.md`
Vehicle landed by the audited row: `studies/git17-wave247-landing-1212.md` (squash
`2c82c765cb37d036f131b2a250fb48e8e7897946`, 1 file +319 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git17-wave251-landing-1212.md` -> ABSENT before this row's first
write; `ls studies/ | grep -c wave251` -> 0 of 797 entries; `git log --all --oneline
-- studies/git17-wave251-landing-1212.md` -> no lines. No row landed this slug
first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22 brief (cycle251 replacements); the
  burst_lander swept READY rows done_at 2026-12-13T02:29:07Z-02:29:52Z, leader probes
  2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z each OPEN=0 (identical zero-set, all
  22 allocated seats zeroed), scoped landed >=1125 (cycle251). Other open rows at
  brief freeze: READY remainder pending lander: git32/git39/git40 (READY
  2026-12-13T02:27-02:28Z at last scan) + BURST404 claimed remainder
  (fill3g/fill20b/fill4e mirrors). This brief relays no FIX round for git17. This
  worktree branch is `burst/t_26121302362283bc2d` at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`.
- Repo freeze (tier M): HEAD `fead2d08` (above); the audited squash `2c82c76` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:03:59Z (`date -u`, read this session
  before the first edit to this file). The slug keeps the fleet day `1212`; every
  clock below is stated in UTC with its date, never smoothed into the slug day.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
`grep`). **B** = brief-relayed hub clock (no live board read is claimed this run;
hub note instants are not in this clone). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone. **NIC** = not in
clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run), so this
5-part note ships inside the row's only file, as in
`studies/git17-wave247-landing-1212.md:43-48`.

- ASKS: audit my own just-landed row t_26121301515821bb65 (brief: done 02:29:39Z on
  2026-12-13, SEEN+READY 02:16:44Z, payload the wave247 study): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, its place in
  the wave251 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave241 -> wave247 -> this file) rather
  than rebuilding the form. What is new here: (a) a 22-seat wave of which only 19
  carry a relayed READY second — the 3 SL rows (git5/git18/git28) are done-timed
  only, so any timed statistic must state its 19-of-22 denominator; (b) the READY
  cohort is bimodal — 17 seats at 2026-12-13T02:10:16Z-02:17:15Z, then a 359 s gap,
  then the two fill20b seats at 02:23:14Z/02:25:04Z — so the headline span
  difference (-843 s) and the first-17 span difference (-380 s) must both be quoted;
  (c) the READY sha is again not relayed by the brief (second wave running), resting
  on payload text only.
- DATA: (a) brief clocks (B): filing row id, SEEN+READY 02:16:44Z, done 02:29:39Z,
  22 allocations (19 with READY seconds, 3 SL rows done-only), probes
  2026-12-13T02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125 cycle251; (b) measured
  in this clone (M): squash `2c82c76` (parent `73a16aff746b`, both stamps
  2026-12-12T21:26:45-05:00 = 2026-12-13T02:26:45Z, 1 file +319), blob at `2c82c76`
  == blob at HEAD for the wave247 file (ancestor exit 0), builder sha `87a217d0`
  absent (`git cat-file` fatal), exactly 1 squash in `--all` names the audited row
  id; (c) stdlib `datetime` arithmetic recomputed this run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell,
  interior legs censored where no clock is relayed; (3) wave251 table for the 19
  timed seats (READY span, done span, span difference, orders) plus the 3 untimed
  done rows noted; (4) latency decomposition (filing->READY / READY->squash /
  squash->done, shares of filing->done); (5) first-try bounded negative (this brief
  itemises no FIX-round contrast row, so the bound is weaker than wave241's);
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave251
  table (19 timed seats, spans 888 s -> 45 s, -843 s; first-17 -380 s), legs
  point-valued (1486 s / 601 s / 174 s / 775 s), 10 dated sources (>=5 in-threshold
  ex proven math), ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill21 row t_26121301515821bb65 posted SEEN+READY at 2026-12-13T02:16:44Z and
landed done at 2026-12-13T02:29:39Z, 16th of 22 seats in the wave251 drain (14th of
19 timed seats by READY). What does its note chain prove, what did READY->LANDED
cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 775 s (12m55s) as a point value, because
this brief relays the READY second (02:16:44Z); it decomposes exactly as
READY->squash 601 s + squash->done 174 s. But 65.7% of filing->done (1486 s of
2261 s) is pre-READY, and inside wave251 that leg is cohort wait, not seat work.
The READY->done lag is wave arithmetic on a larger scale than wave247: the 19
timed READY seconds spread over 888 s collapse into a 45 s done window (span
difference -843 s), flips run in READY order, so git17 — 14th READY, joint
5th-shortest lag — carries 775 s by position, not by speed. There is no FIX round
in evidence for git17 — one squash names the row — but this brief itemises no
FIX-round contrast row either, so that negative is weaker than wave241's. The
READY sha itself is this wave's recurring gap: the brief relays the second, not
the sha; the sha (`87a217d0`, first-add commit) survives only quoted in the
payload, and the object is not in this clone. Three of the 22 seats relay no
READY second at all.

## Evidence table — audited row t_26121301515821bb65

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:51:58Z (row-id digits `261213015158`) | D | the row existed from that instant | when git17 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git17 | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); the brief relays "SEEN+READY 02:16:44Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite | the pytest tail line, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T02:16:44Z (B); sha `87a217d09de37083d1d4417dfe11f507455410f0` quoted in the payload's READY section (`studies/git17-wave247-landing-1212.md:305-307`), not relayed in this brief and not resolvable here (`git cat-file` fatal, M) | B (at) + P (sha) + M (absent) | the row was READY at a named second; a named builder head exists as payload text; the gate's newest-READY rule reads exactly this note shape (`superleader/land_gate.py:110-138`) | the builder tip's bytes, or that the brief's READY second names that sha (no hub note in clone) |
| E5 | Builder commits | payload quotes a first-add (`87a217d0`, this file alone, 316 insertions) then a restating commit (`studies/git17-wave247-landing-1212.md:305-312`); no local or origin ref for this row in this clone; single landed squash (E6) at +319 | P (commits) + NIC (refs) | the seat committed before READY, and restated READY with measured outputs instead of editing after landing | every commit second and diff before the squash; the second commit's sha |
| E6 | Landed squash | `2c82c765cb37d036f131b2a250fb48e8e7897946`, parent `73a16aff746bf9fd21cd304b81ecd8829f637491`, author == committer = landing bot, both 2026-12-12T21:26:45-05:00 = 2026-12-13T02:26:45Z, 1 file +319 -0 (`studies/git17-wave247-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | squash `2c82c76`, done_at 2026-12-13T02:29:39Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 174 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `d0446bedc13f` at `2c82c76` == blob at HEAD for the wave247 file; `git merge-base --is-ancestor 2c82c76 HEAD` exit 0 | M | the lander squashed exactly what the push carried; the +319 (vs quoted +316 first-add) is the restatement, landed intact | equality against the builder's pre-squash bytes (NIC, E4) |
| E9 | First-try / FIX | exactly 1 squash names the row (measured: `git log --all --grep=01515821bb65 \| wc -l` = 1); this brief relays no FIX and no BURST note for git17 — and, as in wave247, this allocation itemises no FIX-round contrast row for any of the 22 seats | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX or failed pre-READY attempt that left no git trace and no relayed second; the bound is weaker than wave241's because no contrast chain is itemised here |
| E10 | Payload self-reference | correct again: payload lines 4-6 name the audited predecessor `t_261213003934b476a8` as audited and the landing row `t_26121301515821bb65` as "this row"; payload grep for the landing row id -> 4 hits (`studies/git17-wave247-landing-1212.md:6,27,276,305`) | M | identity resolves from the payload alone, agreeing with the squash subject | that any automated check enforced it (the gate reads hub notes, never payload text) |
| E11 | Latency legs | filing->READY 1486 s (24m46s); READY->squash 601 s (10m01s); squash->done 174 s (2m54s); READY->done 775 s (12m55s); filing->done 2261 s (37m41s); shares of filing->done: pre-READY 65.72%, READY->done 34.28% | B + D + M | every priced leg is a point value (READY second relayed, squash clock measured, done_at relayed); the identity 601 + 174 = 775 closes exactly | the split of filing->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this fill22 row) | done 02:29:39Z -> probe1 02:30:39Z (60 s, OPEN=0) -> probe2 02:33:20Z (221 s after done, 161 s after probe1, OPEN=0) -> this row filed 2026-12-13T02:36:22Z (D, digits `261213023622`) = 403 s after done, 182 s after probe2 | B + D | the fill22 wave was filed 182 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave251 position — 19 timed seats (brief READY/done clocks, tier B; lags recomputed)

Tier B READY seconds and `done_at` from this brief's allocation table; tier D
filing from row-id digits where used. Lags, spans and orderings are stdlib
`datetime` arithmetic recomputed this run, never inherited. The 19 below are the
timed allocated seats; git5 (done 02:29:48Z), git18 (done 02:29:22Z) and git28
(done 02:29:24Z) relay no READY second and are excluded from every timed span —
the denominator is 19 of 22, stated wherever a timed number is used.

| Pos (by done) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git42 | 02:10:16Z | 02:29:07Z | 1131 |
| 2 | git49 | 02:10:25Z | 02:29:09Z | 1124 |
| 3 | git23 | 02:10:46Z | 02:29:11Z | 1105 |
| 4 | git24 | 02:10:55Z | 02:29:14Z | 1099 |
| 5 | git21 | 02:11:51Z | 02:29:16Z | 1045 |
| 6 | git22 | 02:12:16Z | 02:29:18Z | 1022 |
| 7 | git30 | 02:12:16Z | 02:29:20Z | 1024 |
| 8 | git26 | 02:13:09Z | 02:29:27Z | 978 |
| 9 | git16 | 02:13:58Z | 02:29:29Z | 931 |
| 10 | git12 | 02:14:03Z | 02:29:31Z | 928 |
| 11 | git15 | 02:14:10Z | 02:29:33Z | 923 |
| 12 | git20 | 02:14:33Z | 02:29:35Z | 902 |
| 13 | git14 | 02:16:01Z | 02:29:37Z | 816 |
| 14 | git17 | 02:16:44Z | 02:29:39Z | 775 |
| 15 | git19 | 02:16:47Z | 02:29:42Z | 775 |
| 16 | git11 | 02:17:12Z | 02:29:44Z | 752 |
| 17 | git13 | 02:17:15Z | 02:29:46Z | 751 |
| 18 | git29 | 02:23:14Z | 02:29:50Z | 396 |
| 19 | git50 | 02:25:04Z | 02:29:52Z | 288 |

Derived wave numbers (all stdlib, this run): READY span **888 s**
(02:10:16Z git42 -> 02:25:04Z git50), done span **45 s**
(02:29:07Z-02:29:52Z, the same 45 s on all 22 seats), span difference **-843 s**:
the flips compress an 888 s READY spread into 45 s (mean inter-done gap for the
19 timed seats 45/18 = 2.5 s). Median READY->done is 928 s, mean 882.4 s, lag
range 288-1131 s (843 s wide — exactly the span-difference magnitude). Done order
equals READY order for every timed seat: the only READY tie, git22/git30 at
02:12:16Z, flips in allocation order 2 s apart. The cohort is bimodal: the first
17 timed seats READY at 02:10:16Z-02:17:15Z (span 419 s), then a 359 s gap, then
the two fill20b seats git29/git50 at 02:23:14Z/02:25:04Z. On the first 17 alone
the span difference is 39 s - 419 s = **-380 s**. git17 is 14th by READY (timed),
16th by done of all 22 (the untimed git18/git28/git5 flip at 02:29:22Z/02:29:24Z/
02:29:48Z around it); its 775 s ties git19's and is the joint 5th-shortest lag of
19. That is the compression identity on a wider wave, not a seat-speed
reading — compare wave247, where the same identity ran at -137 s (198 s -> 61 s).

## Findings

**F1 — READY->done is a point value this wave, and it closes exactly.** 775 s =
READY->squash 601 s (B READY second to M squash clock) + squash->done 174 s (M
squash to B done_at). The identity needs the relayed READY second, which this
brief gives for git17; it does not need the READY sha, which this brief omits
(E4), nor does it exist for the 3 untimed SL seats. The squash->done leg (174 s)
sits with the band the recent waves measured (wave247 206 s for this seat's
audited row) — no leg needs a special cause.

**F2 — The priced leg is still the smaller leg; 65.7% of the row's life is
pre-READY.** Filing->READY is 1486 s of the 2261 s filing->done (E11).
READY->done at 775 s is 34.28%. Neither headline alone is the row: filing->done
hides the landing leg, READY->done hides the wait. The split *inside*
filing->READY (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE / work) stays NIC
(E2): no second is relayed for git17, so no part of the 1486 s may be attributed
to seat work. The pre-READY share fell again for this seat's chain: wave241
87.3% -> wave247 74.7% -> this row 65.7%; filing->READY compressed 7581 s ->
2939 s -> 1486 s while READY->done moved 1106 s -> 998 s -> 775 s. The wait is
shrinking faster than the landing leg.

**F3 — Wave251 flips run in READY order; lags fall by READY second (-843 s).**
READY span 888 s -> done span 45 s = -843 s, and done order == READY order for
all 19 timed seats (the git22/git30 READY tie flips in allocation order). With
that, READY->done is a near-decreasing function of READY second by construction:
earliest READY git42 carries the longest lag (1131 s), git17 (14th READY) carries
775 s, latest git50 the shortest (288 s). Ranking seats by READY->done in this
wave ranks them by READY time. The effect is far larger than wave247 (-843 s vs
-137 s; lag range 843 s vs 137 s), so the misreading risk is larger — and the
ordering artefact is exact, not approximate, because the flip order is the
READY order.

**F4 — The cohort is bimodal; the headline span difference mixes two waves.**
Seventeen seats READY inside 419 s (02:10:16Z-02:17:15Z); git29/git50 READY
359 s later at 02:23:14Z/02:25:04Z (both fill20b, per the allocation's own
tags). Their lags (396 s, 288 s) are short because they READY'd into a drain
that was already flipping, not because those seats landed faster: 359 s of the
888 s READY span is the inter-cohort gap. The first-17 span difference (-380 s)
is the clean same-cohort number (wave249's git29 audit found the same shape at
-589 s); the full-19 number (-843 s) must be quoted with its denominator and
its gap, or the comparison inherits a cohort-mix artefact on top of the
position artefact.

**F5 — The READY sha did not survive the brief a second wave running; three
seats relay no READY second at all.** Wave241's brief relayed READY second *and*
sha. Wave247's brief relayed the second and no sha for any of its 21 seats
(graded wave247 F4). This wave's brief relays git17's second (02:16:44Z), no sha
for any seat, and no READY second for the 3 SL rows (git5/git18/git28) — those
seats cannot enter any timed table (denominator 19 of 22). The sha chain for
git17 therefore rests on payload text (P, E4/E5: `87a217d0`, 316-insertion
first-add) against an unresolvable object (M: `git cat-file` fatal). Blob
equality at the squash (E8) proves the lander carried the payload intact; it
cannot retro-prove that the hub READY note named `87a217d0`. Relay the sha with
the second, and a second (or a stated none) for SL rows, or every future audit
of these waves carries a P-tier E4 and a partial denominator.

**F6 — Payload self-reference is correct again; the gate still cannot see it
(E10).** The wave247 payload names its landing row correctly (4 hits, lines
6/27/276/305) where its wave230 predecessor misnamed its row (graded wave241
F4). The habit has now held for two consecutive waves on this seat. Nothing
enforces it: the gate reads hub notes, never payload text
(`superleader/land_gate.py` `decide()`), so a correct header is seat discipline,
not a checked invariant.

**F7 — First-try in the bounded sense: zero FIX rounds in evidence, interior
unclocked, no contrast row.** Exactly one squash names this row (E6/E9), and
this brief relays no FIX for git17. But the bound is weaker than wave241's: that
brief itemised git23's full FIX -> re-READY chain in the same table, proving the
brief names FIX rounds when they exist; this brief itemises no such chain for
any seat, so silence here proves less. Honest grade: "FIX rounds: none in
evidence; pre-READY interior NIC" — never bare "first-try" (E2).

**F8 — Zero was confirmed twice, then refilled fast (E12).** Both probes read
OPEN=0 for every seat, identical (02:30:39Z, 60 s after git17's done; 02:33:20Z,
221 s after done). This fill22 row was filed 182 s after the second probe
(403 s after git17's done). The batch-plus-two-probes shape is the same recovery
unit graded in wave238, wave241 and wave247: price the wave, confirm with two
probes, refill in one ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or stop a misreading), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 = a
habit the fleet already has), **C4** no invented data (brackets/NIC where clocks
miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus READY span) and the timed denominator before any wave251 lag comparison: -843 s on 19 timed seats (45 s - 888 s; first-17 alone -380 s), flips in READY order, 3 of 22 seats untimed — so git17's 775 s (14th READY, joint 5th-shortest lag) is position arithmetic, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha with the READY second on every fill brief, as wave241's brief did and waves 247/251 did not — and relay a READY second (or a stated none) for SL rows: this wave's sha rests on payload text alone (P-tier `87a217d0`, object absent) and 3 seats cannot enter a timed table at all.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Report the pre-READY share beside READY->done (65.7% here: 1486 s of 2261 s), with the filing->READY interior labelled NIC until claim/BURST/mirror seconds are relayed — 775 s alone hides where the row lived, and the share's fall 87.3% -> 74.7% -> 65.7% across this seat's chain is the real movement.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Split bimodal READY cohorts before quoting a span: 17 seats in 419 s, a 359 s gap, then a late pair (396 s/288 s lags) whose short lags are drain position, not speed — quote the first-17 span difference (-380 s) beside the full-19 one (-843 s), with denominators.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Keep the payload-header grep before READY (it has now held two waves running on this seat: wave247 payload names its landing row 4 times) and grade first-try in the bounded form ("FIX rounds: none in evidence" + interior NIC) — the gate reads hub notes, never payload text, and this brief itemises no FIX contrast.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -843 s span difference (and
the 19-of-22 denominator) before any wave251 lag, because at an exact
READY-order flip the 1131 s -> 288 s lag fall is arithmetic, and git17's 775 s
means nothing until that is said.** Rule 2 lands next: it is the link waves 247
and 251 both dropped, plus this wave's untimed SL rows. Rule 3 keeps the 65.7%
pre-READY wait visible beside the landing headline. Rule 4 stops the late
fill20b pair's short lags being read as seat speed. Rule 5 is the cheapest
hygiene in the table (one grep before READY, already proven on this payload).

### First executable step (follow-up builder row)

1. **Red first:** a fixture wave report asserting it prints, per wave, the timed
   denominator (READY-timed seats of N), READY span, done span, their difference
   and whether done order equals READY order, and refuses a per-seat
   READY->done ranking when the span difference is negative (compression)
   without printing the difference beside it. Watch it fail today: no in-tree
   reporter prices a wave's spans from relayed clocks (`studies/` holds
   studies, not the reporter).
2. **Wire rules 1+2:** at each burst_lander pass / fill-brief emission, relay
   per row the READY second *and* sha (sha from the READY note), a READY second
   for SL rows (or an explicit none), and the squash sha/at; emit the span
   difference with the done list.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave, the
   report prints the span difference, the flip order and the denominator, and
   no seat is ranked by raw READY->done alone.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within 2 y,
proven math any age flagged and not counted. All dated sources below are fleet
artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill22 brief (row t_26121302362283bc2d): audited row done 02:29:39Z, SEEN+READY 02:16:44Z (no sha relayed), 22 allocations (19 READY seconds, 3 SL rows done-only), probes 02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125 (cycle251) | 2026-12-13 | row `t_26121302362283bc2d` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F1, F5, F7, F8; wave table |
| S2 | git replay this session at HEAD `fead2d08`: squash `2c82c765cb37d036f131b2a250fb48e8e7897946` (parent `73a16aff746b`, both stamps 2026-12-12T21:26:45-05:00 = 2026-12-13T02:26:45Z, 1 file +319), blob `d0446bedc13f` == HEAD blob, ancestor exit 0, builder sha `87a217d0` fatal, exactly 1 squash names the row | 2026-12-13 | `git show -s 2c82c76` (this checkout) | Tool/data, within 60 d | E5/E6/E8/E9; F1, F7 |
| S3 | method + payload: the audited row's own landed payload — `studies/git17-wave247-landing-1212.md` (squash `2c82c76`, study date 2026-12-13): lines 4-6 name the audited predecessor and the landing row, READY section `:305-312` quotes builder sha `87a217d0` and the 316-insertion first-add, its wave247 span method reused and extended here | 2026-12-13 | `studies/git17-wave247-landing-1212.md` lines 4-6, 305-307 | Method, within 2 y | E4/E5/E10; F5, F6 |
| S4 | method + predecessor payload: `studies/git17-wave241-landing-1212.md` (squash `2fe50d1`, 2026-12-13T01:41:45Z, study date 2026-12-13): the chain's prior point-value audit and its brief-relayed READY sha | 2026-12-13 | `studies/git17-wave241-landing-1212.md` (commit `2fe50d1`) | Method, within 2 y | E10; F2, F6, F7 |
| S5 | method: wave247 sibling audit — `studies/git11-wave247-landing-1212.md` (study date 2026-12-13): same lander, READY->squash / squash->done split and -137 s span arithmetic for the prior wave | 2026-12-13 | `studies/git11-wave247-landing-1212.md` | Method, within 2 y | F1 band; F3 |
| S6 | method: newest-cycle audit — `studies/git29-wave249-landing-1212.md` (study date 2026-12-13): bimodal-cohort span difference (-589 s) and claim-relayed chain form | 2026-12-13 | `studies/git29-wave249-landing-1212.md` | Method, within 2 y | F4; tiers |
| S7 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538` | 2026-12-12 | `burst/supervisor.py:532,537-538` | Tool/data, within 60 d | E3/E4; F1 |
| S8 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py:110-138` (commit `2bc5454`) | Tool/data, within 60 d | E4/E9; F6, F7 |
| S9 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S10 | method: READY-to-LANDED latency distribution study — `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10, seat git50, row t_261210235736fb4ced) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | Method, within 2 y | F1 band; F3 |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S11 = 11 dated sources, 10 in-threshold counted toward the >=5
(S11 proven math not counted); every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave251-landing-1212.md`
  -> **33** (>= 5 required, Done-when 1; checker sub-agent measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave251-landing-1212.md`
  -> exit 0, `dated=27`, oldest within threshold, no STALE line (checker
  sub-agent measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed**
  (exit 0, checker sub-agent measured this session; this study adds one
  markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121302362283bc2d`; sha
`db3d3f41b171dd3372d908abe77f28eb8b28dfcc` — the commit that first added this
file alone (one file, 342 insertions). CHECK output: brief CHECK **33** >= 5 required; freshness exit
0 `dated=27` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed**
(exit 0). This second commit restates that sha with the measured outputs
(Done-when 3). Audited row's landed squash
`2c82c765cb37d036f131b2a250fb48e8e7897946` (git-measured, ancestor of HEAD,
blob-equal).

## FILES

- studies/git17-wave251-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit (`git diff --stat` measured 2026-12-13: 1 file,
  1 insertion, 1 deletion), left uncommitted and never staged by this row.
