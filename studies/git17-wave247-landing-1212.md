# git17 wave247 landing 1212: auditing my own fill20 row t_261213003934b476a8 — SEEN+READY 01:28:33Z, squash `2fe50d1` 01:41:45Z, done 01:45:11Z — READY->done 998 s as a point (792 + 206), 18th of 21 in a 61 s wave, filing->READY 2939 s (74.7% pre-READY), interior NIC, no FIX in evidence

Study date: 2026-12-13
Seat: git17 · Audited row: t_261213003934b476a8 (SL-GOAL fill20 study row, cycle241
replacement; its payload is `studies/git17-wave241-landing-1212.md`) · This (fill21)
row: t_26121301515821bb65
Slug: `git17-wave247-landing-1212.md` · File: `studies/git17-wave247-landing-1212.md`
Vehicle landed by the audited row: `studies/git17-wave241-landing-1212.md` (squash
`2fe50d1a99f116b01bb0dabb4a49b55aa2266cea`, 1 file +281 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git17-wave247-landing-1212.md` -> ABSENT before this row's first
write; `ls studies/ | grep -c wave247` -> 0 of 761 entries; `git log --all --oneline
-- studies/git17-wave247-landing-1212.md` -> no lines. No row landed this slug
first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill21 brief (cycle247 replacements); the
  burst_lander swept READY rows done_at 2026-12-13T01:44:18Z-01:45:19Z, leader probes
  2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z each OPEN=0 (identical zero-set, all
  21 allocated seats zeroed), scoped landed >=1074 (cycle247). Other open rows at
  brief freeze: remainder of READY46 still pending lander (not itemised per seat),
  and BURST rows on the 404-mirror (fill3g brief seats) await BRIEF-MIRROR. This
  brief relays no FIX round for git17. This worktree branch is
  `burst/t_26121301515821bb65` at HEAD
  `325df5331888150e7be391e2b932b7100c932c67`.
- Repo freeze (tier M): HEAD `325df533` (above); the audited squash `2fe50d1` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:04:07Z (`date -u`, read this session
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
`studies/git17-wave241-landing-1212.md:41-46` and
`studies/git44-wave244-landing-1212.md:17`.

- ASKS: audit my own just-landed row t_261213003934b476a8 (brief: done 01:45:11Z on
  2026-12-13, SEEN+READY 01:28:33Z, payload the wave241 study): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, its place in
  the wave247 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave216b -> wave230 -> wave241 -> this
  file) and the wave244 point-value method, instead of rebuilding the form. What is
  new here: (a) this fill21 brief relays the READY second but not the READY sha —
  the sha survives only as quoted text inside the payload (P), unlike wave241,
  whose brief relayed both; (b) a 21-seat wave whose flips run in READY order
  (one tied swap), so the done order is the READY order; (c) the payload's
  self-reference, wrong in wave230 (graded wave241 F4), is correct here (E10).
- DATA: (a) brief clocks (B): filing row id, SEEN+READY 01:28:33Z, done 01:45:11Z,
  21 allocations with READY/done seconds, probes 01:46:06Z/01:48:55Z OPEN=0,
  scoped landed >=1074 cycle247; (b) measured in this clone (M): squash `2fe50d1`
  (parent `d2cbc61d23d2`, both stamps 2026-12-12T20:41:45-05:00 =
  2026-12-13T01:41:45Z, 1 file +281), blob at `2fe50d1` == blob at HEAD for the
  wave241 file (ancestor exit 0), builder sha `edb704d8` absent (`git cat-file`
  fatal), exactly 1 squash in `--all` names the audited row id; (c) stdlib
  `datetime` arithmetic recomputed this run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell,
  interior legs censored where no clock is relayed; (3) wave247 table for the 21
  allocated seats (READY span, done span, span difference, orders); (4) latency
  decomposition (filing->READY / READY->squash / squash->done, shares of
  filing->done); (5) first-try bounded negative (this brief itemises no FIX-round
  contrast row, so the bound is weaker than wave241's); (6) sources; (7) ranked
  lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave247
  table (21 seats, spans and -137 s compression), legs point-valued (2939 s /
  792 s / 206 s / 998 s), 10 dated sources (>=5 in-threshold ex proven math),
  ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill20 row t_261213003934b476a8 posted SEEN+READY at 2026-12-13T01:28:33Z and
landed done at 2026-12-13T01:45:11Z, 18th of 21 seats in the wave247 drain. What
does its note chain prove, what did READY->LANDED cost, was it first-try or FIX
rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 998 s (16m38s) as a point value, because
this brief relays the READY second (01:28:33Z); it decomposes exactly as
READY->squash 792 s + squash->done 206 s. But 74.7% of filing->done (2939 s of
3937 s) is pre-READY, and inside wave247 that leg is cohort wait, not seat work.
The READY->done lag is wave arithmetic on a smaller scale than wave241: the 21
READY seconds spread over 198 s collapse into a 61 s done window (span difference
-137 s), flips run in READY order, so git17 — 18th READY, 18th done — carries the
4th-shortest lag (998 s) by position, not by speed. There is no FIX round in
evidence for git17 — one squash names the row — but this brief itemises no
FIX-round contrast row either, so that negative is weaker than wave241's. The
READY sha itself is this wave's gap: the brief relays the second, not the sha;
the sha (`edb704d8`, first-add commit) survives only quoted in the payload, and
the object is not in this clone.

## Evidence table — audited row t_261213003934b476a8

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:34Z (row-id digits `261213003934`) | D | the row existed from that instant | when git17 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git17 | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); the brief relays "SEEN+READY 01:28:33Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite | the pytest tail line, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T01:28:33Z (B); sha `edb704d8abd37075c2a5d1287498ea7b58a4f0d0` quoted in the payload's READY section (`studies/git17-wave241-landing-1212.md:270-271`), not relayed in this brief and not resolvable here (`git cat-file` fatal, M) | B (at) + P (sha) + M (absent) | the row was READY at a named second; a named builder head exists as payload text; the gate's newest-READY rule reads exactly this note shape (`superleader/land_gate.py:110-138`) | the builder tip's bytes, or that the brief's READY second names that sha (no hub note in clone) |
| E5 | Builder commits | payload quotes two: first-add `edb704d8` (this file alone, 279 insertions) then a restating commit (`studies/git17-wave241-landing-1212.md:270-274`); no local or origin ref for this row in this clone; single landed squash (E6) | P (commits) + NIC (refs) | the seat committed before READY, and restated READY with measured outputs instead of editing after landing | every commit second and diff before the squash; the second commit's sha |
| E6 | Landed squash | `2fe50d1a99f116b01bb0dabb4a49b55aa2266cea`, parent `d2cbc61d23d204de2696c5e953af185bb55250dc`, author == committer = landing bot, both 2026-12-12T20:41:45-05:00 = 2026-12-13T01:41:45Z, 1 file +281 -0 (`studies/git17-wave241-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | squash `2fe50d1`, done_at 2026-12-13T01:45:11Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 206 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `207b9b8d06b8` at `2fe50d1` == blob at HEAD for the wave241 file; `git merge-base --is-ancestor 2fe50d1 HEAD` exit 0 | M | the lander squashed exactly what the push carried; the +281 (vs quoted +279 first-add) is the payload's own second-commit restatement, landed intact | equality against the builder's pre-squash bytes (NIC, E4) |
| E9 | First-try / FIX | exactly 1 squash names the row; this brief relays no FIX and no BURST note for git17 — and, unlike wave241 (which itemised git23's FIX chain), this allocation itemises no FIX-round contrast row for any of the 21 seats | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX or failed pre-READY attempt that left no git trace and no relayed second; the bound is weaker than wave241's because no contrast chain is itemised here |
| E10 | Payload self-reference | correct this time: payload lines 4-6 name the audited predecessor `t_26121222051422c671` as audited and the landing row `t_261213003934b476a8` as "this (fill20) row"; payload grep for the landing row id -> 5 hits (`studies/git17-wave241-landing-1212.md:5,24,242,260,262` area) | M | identity resolves from the payload alone, agreeing with the squash subject — the wave230 mismatch graded in wave241 F4 did not recur | that any automated check enforced it (the gate reads hub notes, never payload text) |
| E11 | Latency legs | filing->READY 2939 s (48m59s); READY->squash 792 s (13m12s); squash->done 206 s (3m26s); READY->done 998 s (16m38s); filing->done 3937 s (1h05m37s); shares of filing->done: pre-READY 74.65%, READY->done 25.35% | B + D + M | every priced leg is a point value (READY second relayed, squash clock measured, done_at relayed); the identity 792 + 206 = 998 closes exactly | the split of filing->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this fill21 row) | done 01:45:11Z -> probe1 01:46:06Z (55 s, OPEN=0) -> probe2 01:48:55Z (224 s after done, 169 s after probe1, OPEN=0) -> this row filed 2026-12-13T01:51:58Z (D, digits `261213015158`) = 407 s after done, 183 s after probe2 | B + D | the fill21 wave was filed 183 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave247 position — 21 allocated seats (brief READY/done clocks, tier B; lags recomputed)

Tier B READY seconds and `done_at` from this brief's allocation table; tier D
filing from row-id digits where used. Lags, spans and orderings are stdlib
`datetime` arithmetic recomputed this run, never inherited. These 21 are the
allocated zeroed seats, not a claimed complete wave census.

| Pos (by done) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git22 | 01:25:34Z | 01:44:18Z | 1124 |
| 2 | git20 | 01:26:09Z | 01:44:20Z | 1091 |
| 3 | git9 | 01:26:09Z | 01:44:23Z | 1094 |
| 4 | git13 | 01:26:15Z | 01:44:27Z | 1092 |
| 5 | git19 | 01:26:20Z | 01:44:30Z | 1090 |
| 6 | git16 | 01:26:42Z | 01:44:33Z | 1071 |
| 7 | git10 | 01:26:56Z | 01:44:37Z | 1061 |
| 8 | git42 | 01:27:10Z | 01:44:39Z | 1049 |
| 9 | git35 | 01:27:22Z | 01:44:41Z | 1039 |
| 10 | git11 | 01:27:24Z | 01:44:44Z | 1040 |
| 11 | git8 | 01:27:25Z | 01:44:47Z | 1042 |
| 12 | git14 | 01:27:41Z | 01:44:50Z | 1029 |
| 13 | git33 | 01:27:46Z | 01:44:53Z | 1027 |
| 14 | git49 | 01:27:56Z | 01:44:58Z | 1022 |
| 15 | git15 | 01:28:04Z | 01:45:02Z | 1018 |
| 16 | git23 | 01:28:11Z | 01:45:04Z | 1013 |
| 17 | git26 | 01:28:15Z | 01:45:08Z | 1013 |
| 18 | git17 | 01:28:33Z | 01:45:11Z | 998 |
| 19 | git12 | 01:28:45Z | 01:45:14Z | 989 |
| 20 | git24 | 01:28:47Z | 01:45:16Z | 989 |
| 21 | git30 | 01:28:52Z | 01:45:19Z | 987 |

Derived wave numbers (all stdlib, this run): READY span **198 s**
(01:25:34Z git22 -> 01:28:52Z git30), done span **61 s**
(01:44:18Z-01:45:19Z), span difference **-137 s**: the flips compress a 198 s
READY spread into 61 s (mean inter-done gap 61/20 = 3.05 s). Median READY->done
is 1039 s, mean 1041.8 s, lag range 987-1124 s (137 s wide). Done order equals
READY order for every seat except git9/git20, whose READY seconds tie at
01:26:09Z and whose done order swaps them (2 s apart). git17 is 18th by READY
and 18th by done; its 998 s is the 4th-shortest lag of 21. That is the
compression identity on a tighter wave, not a seat-speed reading — compare
wave241, where the same identity ran at -768 s (870 s -> 102 s).

## Findings

**F1 — READY->done is a point value this wave, and it closes exactly.** 998 s =
READY->squash 792 s (B READY second to M squash clock) + squash->done 206 s (M
squash to B done_at). The identity needs the relayed READY second, which this
brief gives; it does not need the READY sha, which this brief omits (E4). The
squash->done leg (206 s) sits inside the band the recent waves measured (wave241
251 s for this seat's audited row; wave242 124 s) — no leg needs a special cause.

**F2 — The priced leg is the small leg; 74.7% of the row's life is pre-READY.**
Filing->READY is 2939 s of the 3937 s filing->done (E11). READY->done at 998 s
is 25.35%. Neither headline alone is the row: filing->done hides the landing
leg, READY->done hides the wait. The split *inside* filing->READY (claim /
BURST-404 / BRIEF-MIRROR / AGENT-PULSE / work) stays NIC (E2): no second is
relayed for git17, so no part of the 2939 s may be attributed to seat work. The
pre-READY share fell from wave241's 87.3% for this seat's predecessor row to
74.7% here — filing->READY compressed from 7581 s to 2939 s while READY->done
stayed in the same ~1000 s band (1106 s -> 998 s). The wait shrank; the landing
leg did not.

**F3 — Wave247 flips run in READY order; lags fall by READY second (-137 s).**
READY span 198 s -> done span 61 s = -137 s, and done order == READY order
except the tied git9/git20 swap. With that, READY->done is a near-decreasing
function of READY second by construction: earliest READY git22 carries the
longest lag (1124 s), git17 (18th READY) carries 998 s, latest git30 the
shortest (987 s). Ranking seats by READY->done in this wave ranks them by READY
time. The effect is smaller than wave241 (-137 s vs -768 s; lag range 137 s vs
768 s), so the misreading risk is smaller — but the ordering artefact is exact,
not approximate, because the flip order is the READY order.

**F4 — The READY sha did not survive the brief; only the payload quotes it.**
Wave241's brief relayed READY second *and* sha (`61c9304fefaa`), closing that
audit's E4 at tier B. This wave's brief relays the second (01:28:33Z) and no
sha for git17 (nor for any of the 21 allocations). The sha chain therefore
rests on payload text (P, E4/E5: `edb704d8`, 279-insertion first-add) against an
unresolvable object (M: `git cat-file` fatal). Blob equality at the squash
(E8) proves the lander carried the payload intact; it cannot retro-prove that
the hub READY note named `edb704d8`. Relay the sha with the second, as wave241
did, or every future audit of this wave carries a P-tier E4.

**F5 — Payload self-reference is correct here; the gate still cannot see it
(E10).** The wave241 payload names its landing row correctly (5 hits, lines
4-6 area) where its own predecessor wave230 payload misnamed its row (graded
wave241 F4). The habit was applied this time. Nothing enforces it: the gate
reads hub notes, never payload text (`superleader/land_gate.py` `decide()`),
so a correct header is seat discipline, not a checked invariant. One grep of
payload header row id against the branch row before READY keeps it a habit
worth having; a checker would make it a rule.

**F6 — First-try in the bounded sense: zero FIX rounds in evidence, interior
unclocked, no contrast row.** Exactly one squash names this row (E6/E9), and
this brief relays no FIX for git17. But the bound is weaker than wave241's: that
brief itemised git23's full FIX -> re-READY chain in the same table, proving
the brief names FIX rounds when they exist; this brief itemises no such chain
for any seat, so silence here proves less. Honest grade: "FIX rounds: none in
evidence; pre-READY interior NIC" — never bare "first-try" (E2).

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes read
OPEN=0 for every seat, identical (01:46:06Z, 55 s after git17's done;
01:48:55Z, 224 s after done). This fill21 row was filed 183 s after the second
probe (407 s after git17's done). The batch-plus-two-probes shape is the same
recovery unit graded in wave230, wave238 and wave241: price the wave, confirm
with two probes, refill in one ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or stop a misreading), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 = a
habit the fleet already has), **C4** no invented data (brackets/NIC where clocks
miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus READY span) before any wave247 lag comparison: it is -137 s (61 s - 198 s) and flips ran in READY order, so git17's 998 s (18th READY, 18th done, 4th-shortest lag) is position arithmetic, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha with the READY second on every fill brief, as wave241's brief did and this one did not: this wave's sha rests on payload text alone (P-tier `edb704d8`, object absent), so E4 cannot be closed at tier B for any of the 21 seats.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Report the pre-READY share beside READY->done (74.7% here: 2939 s of 3937 s), with the filing->READY interior labelled NIC until claim/BURST/mirror seconds are relayed — 998 s alone hides where the row lived, and the share's fall from 87.3% (wave241) is the wave's real movement.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Keep the payload-header grep before READY (it worked here: wave241 payload names its landing row 5 times, correcting wave230's mismatch) — and move it from habit to check, since the gate reads hub notes, never payload text.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade first-try in the bounded form — "FIX rounds: none in evidence" + interior NIC — never bare "first-try" when no claim/BURST second is relayed; and note this brief itemises no FIX contrast row, so the negative is weaker than wave241's.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -137 s span difference
(and the READY-order flip) before any wave247 lag, because at an exact
READY-order flip the 1124 s -> 987 s lag fall is arithmetic, and git17's
998 s means nothing until that is said.** Rule 2 lands next: it is the one
link this wave's brief dropped, and restoring it closes E4 at tier B. Rule 3
keeps the 74.7% pre-READY wait visible beside the landing headline. Rule 4 is
the cheapest hygiene fix in the table (one grep before READY, already proven
on this payload). Rule 5 stops "first-try" overstating a row whose interior
is unclocked and whose brief names no FIX contrast.

### First executable step (follow-up builder row)

1. **Red first:** a fixture wave report asserting it prints, per wave, READY
   span, done span, their difference and whether done order equals READY
   order, and refuses a per-seat READY->done ranking when the span difference
   is negative (compression) without printing the difference beside it.
   Watch it fail today: no in-tree reporter prices a wave's spans from relayed
   clocks (`studies/` holds studies, not the reporter).
2. **Wire rules 1+2:** at each burst_lander pass / fill-brief emission, relay
   per row the READY second *and* sha (sha from the READY note) and the squash
   sha/at, and emit the span difference with the done list.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave, the
   report prints the span difference, the flip order, and no seat is ranked
   by raw READY->done alone.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within 2 y,
proven math any age flagged and not counted. All dated sources below are fleet
artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill21 brief (row t_26121301515821bb65): audited row done 01:45:11Z, SEEN+READY 01:28:33Z (no sha relayed), 21 allocations with READY/done seconds, probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074 (cycle247) | 2026-12-13 | row `t_26121301515821bb65` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F1, F4, F6, F7; wave table |
| S2 | git replay this session at HEAD `325df533`: squash `2fe50d1a99f116b01bb0dabb4a49b55aa2266cea` (parent `d2cbc61d23d2`, both stamps 2026-12-12T20:41:45-05:00 = 2026-12-13T01:41:45Z, 1 file +281), blob `207b9b8d06b8` == HEAD blob, ancestor exit 0, builder sha `edb704d8` fatal, exactly 1 squash names the row | 2026-12-13 | `git show -s 2fe50d1` (this checkout) | Tool/data, within 60 d | E5/E6/E8/E9; F1, F6 |
| S3 | method + payload: the audited row's own landed payload — `studies/git17-wave241-landing-1212.md` (squash `2fe50d1`, study date 2026-12-13): lines 4-6 name the audited predecessor and the landing row, READY section `:270-274` quotes builder sha `edb704d8` and the 279-insertion first-add, its wave241 span method reused here | 2026-12-13 | `studies/git17-wave241-landing-1212.md` lines 4-6, 270-274 | Method, within 2 y | E4/E5/E10; F4, F5 |
| S4 | method: the seat chain before it — `studies/git17-wave230-landing-1212.md` (squash `e093986`, 2026-12-13T00:25:50Z) with its payload row-id mismatch, and `studies/git17-wave216b-landing-1212.md` | 2026-12-13 | `studies/git17-wave230-landing-1212.md` (commit `e093986`) | Method, within 2 y | E10; F5 |
| S5 | method: wave242 sibling audits — `studies/git15-wave242-landing-1212.md` (squash `18dd16a3`, 2026-12-13T01:41:24Z) and `studies/git42-wave242-landing-1212.md` (squash `dc35370d`, 2026-12-13T01:40:53Z): READY->squash / squash->done splits for the same lander | 2026-12-13 | `studies/git15-wave242-landing-1212.md`, `studies/git42-wave242-landing-1212.md` | Method, within 2 y | F1 band; F2 |
| S6 | method: wave244 stall-recovery audit — `studies/git44-wave244-landing-1212.md` (squash `828c859c`, 2026-12-13T01:57:32Z): tier discipline (B brief clocks never relabelled M) and bounded first-try form | 2026-12-13 | `studies/git44-wave244-landing-1212.md` (commit `828c859c`) | Method, within 2 y | tiers; F6 |
| S7 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538` | 2026-12-12 | `burst/supervisor.py:532,537-538` | Tool/data, within 60 d | E3/E4; F1 |
| S8 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py:110-138` (commit `2bc5454`) | Tool/data, within 60 d | E4/E9; F5, F6 |
| S9 | tool: study freshness checker (60 d tool / 2 y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S10 | tool: fleet runners README (Index table), installed 2026-12-06 | 2026-12-06 | `README.md` (commit `969db3b`) | Tool/data, within 60 d | context; CHECK form |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S11 = 11 dated sources, 10 in-threshold counted toward the >=5
(S11 proven math not counted); every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave247-landing-1212.md`
  -> **31** (>= 5 required, Done-when 1; checker sub-agent measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave247-landing-1212.md`
  -> exit 0, `dated=27`, oldest within threshold, no STALE line (checker
  sub-agent measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed**
  (exit 0, checker sub-agent measured this session; this study adds one
  markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121301515821bb65`; sha
`87a217d09de37083d1d4417dfe11f507455410f0` — the commit that first added this
file alone (one file, 316 insertions). CHECK output: brief CHECK **31** >= 5
required; freshness exit 0 `dated=27` no STALE; full suite **5093 passed,
4 skipped, 312 xfailed** (exit 0). This second commit restates that sha with
the measured outputs (Done-when 3). Audited row's landed squash
`2fe50d1a99f116b01bb0dabb4a49b55aa2266cea` (git-measured, ancestor of HEAD,
blob-equal).

## FILES

- studies/git17-wave247-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit (`git diff --stat` measured 2026-12-13: 1 file,
  1 insertion, 1 deletion), left uncommitted and never staged by this row.
