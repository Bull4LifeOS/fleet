# git17 wave257 landing 1212: auditing my own fill23 row t_261213034221b26213 — filed 2026-12-13T03:42:21Z, landed squash `1d13db1` 2026-12-13T03:59:20Z, done 2026-12-13T04:02:04Z — the brief-relayed SEEN+READY 03:10:24Z predates filing by 1917 s and is the predecessor row's second, so READY->LANDED is a bracket [164, 1183] s, not a point; filing->squash 1019 s (longest of the five fill23 seats, range 973-1019 s), squash->done 164 s, filing->done 1183 s; 7th of 7 by squash and by done in this allocation, interior NIC, no FIX in evidence

Study date: 2026-12-13
Seat: git17 · Audited row: t_261213034221b26213 (SL-GOAL fill23 study row,
cycle255 replacement; its payload is `studies/git17-wave255-landing-1212.md`) ·
This (fill7e) row: t_261213041020ae708b
Slug: `git17-wave257-landing-1212.md` · File: `studies/git17-wave257-landing-1212.md`
Vehicle landed by the audited row: `studies/git17-wave255-landing-1212.md` (squash
`1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`, 1 file +362 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git17-wave257-landing-1212.md` -> ABSENT before this row's first
write (2026-12-13T05:05:32Z); `ls studies/*wave257*` -> no files; `git log --all
--oneline -- studies/git17-wave257-landing-1212.md` -> 0 lines. No row landed this
slug first, so nothing is stood down and this file is written. The other six
allocations in this brief (git2, git8, git16, git29, git42, git50) are parallel
rows on their own branches; their absence here is expected and must not be bundled
into this row's FILES — this row writes only its own git17 file.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill7e brief (cycle257 replacements); the
  burst_lander swept READY rows done_at 2026-12-13T04:01:47Z-04:02:04Z window
  (the seven allocations below), leader probes 2026-12-13T04:04:57Z and
  2026-12-13T04:07:30Z each OPEN=0 (identical zero-set, all seven allocated
  seats zeroed), scoped landed >=1204 (cycle257). Other open rows at brief
  freeze: READY15 pending lander at checker scan (fill23 pickup wave READY ats
  03:55-04:01Z); BURST20x404 decisive claimed at checker scan (fill22b seats).
  This brief relays no FIX round for git17. This worktree branch is
  `burst/t_261213041020ae708b` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f`.
- Repo freeze (tier M): HEAD `aa0879d1` (above); the audited squash `1d13db1` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:05:32Z (`date -u`, read this session
  before the first edit to this file). The slug keeps the fleet day `1212`; every
  clock below is stated in UTC with its date, never smoothed into the slug day.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
`grep`). **B** = brief-relayed hub clock (no live board read is claimed this run;
hub note instants are not in this clone). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone. **NIC** = not in
clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls`
fatal), so this 5-part note ships inside the row's only file, as in
`studies/git17-wave255-landing-1212.md:45-49`.

- ASKS: audit my own just-landed row t_261213034221b26213 (brief: done 04:02:04Z
  on 2026-12-13, payload the wave255 study): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX rounds, its place in the
  cycle257 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave241 -> wave247 -> wave251 ->
  wave255 -> this file) rather than rebuilding the form. What is new here: the
  brief's relayed SEEN+READY second for this row (03:10:24Z) is impossible — it
  predates the row's filing (03:42:21Z, D) by 1917 s and is byte-identical to the
  predecessor row's SEEN+READY (`studies/git17-wave255-landing-1212.md:1`). So
  READY->LANDED cannot be a point value from this brief; it is a bracket, and the
  legs that do close are filing->squash (D->M) and squash->done (M->B).
- DATA: (a) brief clocks (B): done 2026-12-13T04:02:04Z, the disputed relayed
  SEEN+READY 03:10:24Z, 7 allocations (git2/git8 fill2 filed 03:21Z; git16/git17/
  git29/git42/git50 fill23 filed 03:42Z), probes 2026-12-13T04:04:57Z /
  04:07:30Z OPEN=0, scoped landed >=1204 cycle257; (b) measured in this clone
  (M): squash `1d13db1` (parent `a8ec925b15c5`, committer stamp
  2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z, 1 file +362), blob at
  `1d13db1` == blob at HEAD for the wave255 file (`b44d09bad9bc`), ancestor
  exit 0, builder sha `a6dbc6e1` absent (`git cat-file` fatal), exactly 1
  squash in `--all` names the audited row id; (c) stdlib `datetime` arithmetic
  recomputed this run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell, the disputed READY second quarantined and the interior censored where
  no clock is relayed; (3) cycle257 table for the 7 allocated seats on measured
  legs only (filing D, squash M, done B) plus both span differences; (4) latency
  decomposition (filing->squash / squash->done point legs, READY->done bracket);
  (5) first-try bounded negative (this brief itemises no FIX-round contrast row,
  so the bound stays weak); (6) sources; (7) ranked lessons; (8) CHECK,
  freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered with
  the impossible READY second named and rejected, 7-seat table on measured legs
  (squash span 93 s -> done span 17 s, -76 s; fill23-five 39 s -> 12 s, -27 s),
  point legs 1019 s / 164 s and READY->done bracket [164, 1183] s, >=5 dated
  sources in-threshold ex proven math, ranked conclusion (first = do first),
  CHECK/freshness/suite measured below.

## Question

My fill23 row t_261213034221b26213 filed 2026-12-13T03:42:21Z, its payload landed
as squash `1d13db1` at 2026-12-13T03:59:20Z, and the brief relays done_at
2026-12-13T04:02:04Z — last of the seven seats in this allocation by both clocks.
What does its note chain prove, what did READY->LANDED cost, was it first-try or
FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->LANDED is not a point value this wave, because
the only READY second this brief relays for git17 (03:10:24Z) cannot be this
row's: the row did not exist until 03:42:21Z (D), and 03:10:24Z is exactly the
SEEN+READY second of the predecessor row t_26121302362283bc2d that the wave255
payload audited (`studies/git17-wave255-landing-1212.md:1,89-90`). The legs that
do close exactly are filing->squash 1019 s (16m59s) and squash->done 164 s
(2m44s), summing to filing->done 1183 s (19m43s). READY sits somewhere inside
that window by construction, so READY->done is bracketed [164, 1183] s and
READY->squash bracketed [0, 1019] s — quoting 3100 s (03:10:24Z -> 04:02:04Z)
would price a wait that began 31m57s before the row was filed. There is no FIX
round in evidence for git17 — one squash names the row — but this brief itemises
no FIX-round contrast row either, so that negative is weaker than wave241's. The
READY sha survives only as payload text (`a6dbc6e1`, P-tier), the object absent
from this clone (M). The same predecessor-second pattern infects the brief's
parentheticals for git29 (03:12:17Z), git42 (03:11:57Z) and git50 (03:10:49Z) —
each is that seat's wave255-audited predecessor second — so no fill23 READY
second in this table may be used as a point value.

## Evidence table — audited row t_261213034221b26213

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:42:21Z (row-id digits `261213034221`) | D | the row existed from that instant | when git17 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git17 | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); the brief relays "SEEN+READY 03:10:24Z" for this row | B (relay, disputed) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite | the pytest tail line, pass count, agent seconds or model of the original SEEN note; the relayed second itself (see E4) |
| E4 | READY at / sha | at: **quarantined** — the brief-relayed 2026-12-13T03:10:24Z predates filing (E1) by 1917 s and equals the predecessor row t_26121302362283bc2d's SEEN+READY (`studies/git17-wave255-landing-1212.md:1`); true READY second NIC, bounded by E1 and E6. Sha `a6dbc6e10172b235abea30ab90513bbc94b4c4f2` quoted in the payload's READY section (`studies/git17-wave255-landing-1212.md:348-350`), not relayed in this brief for git17, not resolvable here (`git cat-file` fatal, M) | B (at, rejected) + P (sha) + M (absent) | a named builder head exists as payload text; the gate's newest-READY rule reads exactly this note shape (`superleader/land_gate.py:110-138`) | the builder tip's bytes, the true READY second, or that any relayed second names that sha (no hub note in clone) |
| E5 | Builder commits | payload quotes a first-add (`a6dbc6e1`, this file alone, 362 insertions) and a restating commit carrying the READY line (`studies/git17-wave255-landing-1212.md:348-352`); no local ref for this row in this clone; single landed squash (E6) at +362 | P (commits) + NIC (refs) | the seat committed before READY, and restated READY with measured outputs instead of editing after landing | every commit second and diff before the squash; the second commit's sha |
| E6 | Landed squash | `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`, parent `a8ec925b15c5944eaccbbe1e50a8923bd299878e`, author == committer = landing bot, both 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z, 1 file +362 -0 (`studies/git17-wave255-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | squash `1d13db1`, done_at 2026-12-13T04:02:04Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 164 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `b44d09bad9bc2f3b7131a03102920d088eb43a18` at `1d13db1` == blob at HEAD for the wave255 file; `git merge-base --is-ancestor 1d13db1 HEAD` exit 0 | M | the lander squashed exactly what the push carried; the +362 landed intact | equality against the builder's pre-squash bytes (NIC, E4) |
| E9 | First-try / FIX | exactly 1 squash names the row (measured: `git log --all --grep=261213034221b26213 \| wc -l` = 1); this brief relays no FIX and no BURST note for git17 — and this allocation itemises no FIX-round contrast row for any of the 7 seats | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX or failed pre-READY attempt that left no git trace and no relayed second; the bound is weaker than wave241's because no contrast chain is itemised here |
| E10 | Payload self-reference | payload lines 6, 29, 319, 348 name the landing row `t_261213034221b26213` (4 hits, `studies/git17-wave255-landing-1212.md`); squash subject agrees | M | identity resolves from the payload alone, agreeing with the squash subject | that any automated check enforced it (the gate reads hub notes, never payload text) |
| E11 | Latency legs | filing->squash 1019 s (16m59s); squash->done 164 s (2m44s); filing->done 1183 s (19m43s); READY->done bracketed [164, 1183] s, READY->squash bracketed [0, 1019] s; shares of filing->done: to-squash 86.14%, squash->done 13.86% | D + M + B | the two closable legs are point values (filing decode, squash clock measured, done_at relayed) and sum exactly: 1019 + 164 = 1183 | the READY second, hence any point READY->LANDED value; the split of filing->squash into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this fill7e row) | done 04:02:04Z -> probe1 04:04:57Z (173 s, OPEN=0) -> probe2 04:07:30Z (326 s after done, 153 s after probe1, OPEN=0) -> this row filed 2026-12-13T04:10:20Z (D, digits `261213041020`) = 496 s after done, 170 s after probe2 | B + D | the fill7e wave was filed 170 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Cycle257 position — 7 allocated seats (measured legs only; READY seconds quarantined where impossible)

Tier D filing from row-id digits, tier M squash clock from `git log --all`
(committer stamp, -05:00 converted to UTC), tier B done_at from this brief's
allocation table. Lags, spans and orderings are stdlib `datetime` arithmetic
recomputed this run, never inherited. The brief's parenthetical SEEN+READY
seconds are **not** used: for git29/git42/git50/git17 they are the wave255
predecessors' seconds (each predates or ignores this row's own filing), git16
relays none, and only git2 (03:38:38Z, sha `c29195a63bf2`) and git8 (03:39:18Z,
sha `52a9e3d6b21d`) relay seconds after their own 03:21Z filings — plausible,
but unverifiable from this clone, so they are not priced here either. The
denominator for every number below is 7 of 7 on filing/squash/done, 0 of 7 on a
trustworthy READY point.

| Pos (by done) | Seat | Filed (D) | Squash (M) | done (B) | filing->squash s | squash->done s | filing->done s |
|---|---|---|---|---|---|---|---|
| 1 | git2 | 03:21:34Z | 03:57:47Z (`01ca175`) | 04:01:47Z | 2173 | 240 | 2413 |
| 2 | git8 | 03:21:35Z | 03:58:18Z (`d308184`) | 04:01:50Z | 2203 | 212 | 2415 |
| 3 | git29 | 03:42:28Z | 03:58:41Z (`a9fd428`) | 04:01:52Z | 973 | 191 | 1164 |
| 4 | git16 | 03:42:19Z | 03:58:52Z (`3eaa10b`) | 04:01:55Z | 993 | 183 | 1176 |
| 5 | git50 | 03:42:44Z | 03:59:00Z (`4957b95`) | 04:01:59Z | 976 | 179 | 1155 |
| 6 | git42 | 03:42:37Z | 03:59:15Z (`a8ec925`) | 04:02:01Z | 998 | 166 | 1164 |
| 7 | git17 | 03:42:21Z | 03:59:20Z (`1d13db1`) | 04:02:04Z | 1019 | 164 | 1183 |

Derived cycle257 numbers (all stdlib, this run): all-7 squash span **93 s**
(03:57:47Z git2 -> 03:59:20Z git17), done span **17 s** (04:01:47Z-04:02:04Z),
span difference **-76 s**; squash->done median 183 s, mean 190.7 s, range
164-240 s. The five fill23 seats alone (filed 03:42:19Z-03:42:44Z): squash span
**39 s** (03:58:41Z git29 -> 03:59:20Z git17), done span **12 s**
(04:01:52Z-04:02:04Z), span difference **-27 s**; filing->squash median 993 s,
range 973-1019 s (46 s wide). git17 is 7th of 7 by squash and by done, and its
1019 s filing->squash is the longest of the five fill23 seats — 26 s over their
median, inside a 46 s band, so no per-seat speed reading survives: position
(last filing->squash into a drain that flips in squash order) is the whole
story, exactly as wave255's READY-order identity was. The two fill2 seats
(git2/git8) filed ~20 minutes earlier and carry ~2.2x fill23 filing->squash
legs — a different cohort age, never averaged with fill23 without naming it.
Done order equals squash order for all 7 seats (0 inversions).

## Findings

**F1 — The relayed READY second for git17 is the predecessor's, and must be
quarantined, not priced.** 03:10:24Z predates this row's filing
(2026-12-13T03:42:21Z, D) by 1917 s and is identical to the SEEN+READY second of
t_26121302362283bc2d in `studies/git17-wave255-landing-1212.md:1`. The pattern is
systematic in this brief, not a one-off typo: git29's relayed 03:12:17Z, git42's
03:11:57Z and git50's 03:10:49Z are likewise their wave255-audited predecessors'
seconds. A pricing pipeline that trusts the parenthetical would report git17's
READY->done as 3100 s — longer than the row's entire 1183 s life. The landing
itself is unaffected: the gate reads hub notes, not brief summaries
(`superleader/land_gate.py:110-138`), and the squash/ancestor/blob chain (E6/E8)
is measured. What breaks is only the study arithmetic — which is why the check
belongs at brief-emission time, not in every future study (ranked rule 1).

**F2 — The closable legs close exactly, and READY->done is honestly a bracket.**
Filing->squash 1019 s + squash->done 164 s = filing->done 1183 s (E11). READY is
bounded by construction between filing and squash, so READY->done ∈ [164, 1183] s
and READY->squash ∈ [0, 1019] s. The closeable split is the pre-squash wait
versus the lander's flip leg: 86.14% of this row's life is before the squash,
13.86% after it. Wave255's audited row inverted that emphasis at 61.5% pre-READY
of a 3323 s life (2042 s + 1281 s); this wave's row lived 1183 s total, so the
share comparison must always travel with both legs in seconds, never alone.

**F3 — Fill23 flips run in squash order; the cohort is tight enough that
per-seat speed is noise.** Five filings spread over 25 s (03:42:19Z-03:42:44Z)
squash over 39 s and flip into a 12 s done window (-27 s), in exact squash order
with zero inversions; filing->squash legs fit in a 46 s band (973-1019 s) and
squash->done legs in 164-191 s. git17, latest squash and latest done, carries
the longest filing->squash leg (1019 s) and the shortest squash->done leg
(164 s) of the five — the signature of position in an ordered drain, not of a
slow seat or a fast flip. On all 7 seats the same identity holds (-76 s,
0 inversions), but the two fill2 seats filed 20 minutes earlier; quote the
fill23-five and the all-7 denominators separately, or the filing->squash
comparison averages two cohort ages.

**F4 — The READY sha again rests on payload text alone; relayed only where the
brief already had it.** This brief relays READY shas for git2 (`c29195a63bf2`)
and git8 (`52a9e3d6b21d`) only. git17's sha (`a6dbc6e1...`, first-add +362) is
P-tier payload text (`studies/git17-wave255-landing-1212.md:348-350`) against an
object absent from this clone (M: `git cat-file` fatal). Blob equality at the
squash (E8) proves the lander carried the payload intact; it cannot retro-prove
that the hub READY note named `a6dbc6e1`. Wave255 relayed 2 of 23 shas; this
wave relays 2 of 7, and only on the fill2 seats whose READY seconds are also the
only plausible ones — the fill23 five, git17 included, arrive with neither a
trustworthy second nor a sha. Relay both, per row, at brief emission (rule 2).

**F5 — First-try in the bounded sense: zero FIX rounds in evidence, interior
unclocked, no contrast row.** Exactly one squash names this row (E6/E9), and
this brief relays no FIX for git17. But the bound stays weaker than wave241's:
that brief itemised a full FIX -> re-READY chain in the same table, proving the
brief names FIX rounds when they exist; this brief itemises no such chain for
any seat, and its READY parentheticals are demonstrably mis-joined (F1), so its
silence proves less. Honest grade: "FIX rounds: none in evidence; pre-READY
interior NIC" — never bare "first-try" (E2).

**F6 — Payload self-reference is correct again; the gate still cannot see it
(E10).** The wave255 payload names its landing row 4 times (lines 6/29/319/348),
the fourth consecutive wave on this seat (wave247 -> wave251 -> wave255). Nothing
enforces it: the gate reads hub notes, never payload text
(`superleader/land_gate.py` `decide()`), so a correct header is seat discipline,
not a checked invariant.

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes read
OPEN=0 for every seat, identical (04:04:57Z, 173 s after git17's done;
04:07:30Z, 326 s after done). This fill7e row was filed 170 s after the second
probe (496 s after git17's done). The batch-plus-two-probes shape is the same
recovery unit graded in wave238, wave241, wave247, wave251 and wave255: price
the wave, confirm with two probes, refill in one ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or stop a misreading), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 = a
habit the fleet already has), **C4** no invented data (brackets/NIC where clocks
miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second at brief emission against the row's own filing decode (READY >= filing, READY <= squash) and relay the row's own second, never its predecessor's — this wave's git17/git29/git42/git50 parentheticals are wave255 predecessors' seconds (git17's predates its filing by 1917 s, pricing a phantom 3100 s READY->done on an 1183 s life); until fixed, studies must bracket READY->done ([164, 1183] s here) instead of quoting it.** | 5 | 5 | 4 | 5 | **19** |
| 2 | **Relay the READY sha with the READY second on every fill brief row — this wave relays shas only for git2/git8 (2 of 7) while git17's rests on payload text alone (P-tier `a6dbc6e1`, object absent); the lander demonstrably holds both, so this is a brief-format change, not new measurement.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Quote both span differences with denominators before any cycle257 lag comparison: fill23-five -27 s on 5 seats (squash span 39 s -> done span 12 s, flips in squash order, filing->squash 973-1019 s) and all-7 -76 s on 7 (93 s -> 17 s) — so git17's 1019 s (longest of five, 26 s over median) is position arithmetic in a 46 s band, not speed.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Report the pre-squash share beside the flip leg with both legs in seconds (86.14% here: 1019 s of 1183 s to the squash, 164 s after it), with the filing->squash interior labelled NIC — wave255's row ran 61.5% pre-READY on a 3323 s life, so the share alone reverses meaning between waves.** | 4 | 4 | 5 | 5 | **18** |
| 5 | **Keep the payload-header grep before READY (held four waves running on this seat: wave255 payload names its landing row 4 times) and grade first-try in the bounded form ("FIX rounds: none in evidence" + interior NIC) — the gate reads hub notes, never payload text, and this brief itemises no FIX contrast.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (19/20, wins the tie on C4-severity — it is the only rule whose
failure manufactures a number) — DO THIS FIRST: at fill-brief emission, join each
allocation's READY second/sha by the row's own id and assert filing <= READY <=
squash, because this wave proves the join currently pulls the predecessor study's
second, and every downstream latency study inherits the phantom.** Rules 2 and 3
tie at 19: rule 2 lands next (the lander holds the shas; relaying them is format,
not measurement), rule 3 is the cheapest (stdlib span arithmetic already done by
hand in every wave study). Rule 4 keeps the wait visible beside the flip leg.
Rule 5 is the standing hygiene, four waves proven on this seat's payloads.

### First executable step (follow-up builder row)

1. **Red first:** a fixture fill brief whose allocation parenthetical carries a
   predecessor row's READY second (READY < filing decode); assert the emitter
   refuses it and names the row. Watch it fail today: nothing in-tree validates
   a relayed READY second against the row-id filing decode (`studies/` holds
   studies, not the emitter check).
2. **Wire rules 1+2:** at each fill-brief emission, relay per row the READY
   second *and* sha from that row's own hub notes, assert filing <= READY <=
   squash, and emit filing/squash/done spans with denominators (fill cohort vs
   all seats) beside the done list.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave, every
   relayed READY second falls inside its row's filing->squash window and
   READY->done is a point value again — or a stated bracket where a clock is
   genuinely absent.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within 2 y,
proven math any age flagged and not counted. All dated sources below are fleet
artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill7e brief (row t_261213041020ae708b): audited row done 04:02:04Z, relayed SEEN+READY 03:10:24Z (disputed, E4; shas relayed for git2/git8 only), 7 allocations, probes 04:04:57Z/04:07:30Z OPEN=0, scoped landed >=1204 (cycle257) | 2026-12-13 | row `t_261213041020ae708b` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F1, F4, F5, F7; cycle257 table |
| S2 | git replay this session at HEAD `aa0879d1`: squash `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (parent `a8ec925b15c5`, both stamps 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z, 1 file +362), blob `b44d09bad9bc` == HEAD blob, ancestor exit 0, builder sha `a6dbc6e1` fatal, exactly 1 squash names the row; sibling squashes `01ca175`/`d308184`/`3eaa10b`/`a9fd428`/`a8ec925`/`4957b95` replayed the same way | 2026-12-13 | `git show -s 1d13db1` (this checkout) | Tool/data, within 60 d | E5/E6/E8/E9; F2, F3, F5; cycle257 table |
| S3 | method + payload: the audited row's own landed payload — `studies/git17-wave255-landing-1212.md` (squash `1d13db1`, study date 2026-12-13): line 1 carries the predecessor second 03:10:24Z, lines 4-6 name the landing row, READY section `:348-352` quotes builder sha `a6dbc6e1` and the 362-insertion first-add, its point-value method reused here | 2026-12-13 | `studies/git17-wave255-landing-1212.md` lines 1, 4-6, 348-350 | Method, within 2 y | E4/E5/E10; F1, F4, F6 |
| S4 | method + predecessor payload: `studies/git17-wave251-landing-1212.md` (squash `3eb76d1`, 2026-12-13T03:25:37Z measured in wave255, study date 2026-12-13): the chain's prior point-value audit of the 03:10:24Z row | 2026-12-13 | `studies/git17-wave251-landing-1212.md` (commit `3eb76d1`) | Method, within 2 y | E4; F1, F2 |
| S5 | method: previous-cycle audit — `studies/git11-wave256-landing-1212.md` (study date 2026-12-13, wall freeze 2026-12-13T04:03:54Z): cycle256 sweep shape (done window 03:48:50-03:50:09Z, probes 03:51:09Z/03:54:02Z OPEN=0, scoped landed >=1192) immediately preceding this cycle257 refill | 2026-12-13 | `studies/git11-wave256-landing-1212.md` lines 24-27 | Method, within 2 y | F7; freeze context |
| S6 | method: sibling fill23 audits — `studies/git29-wave255-landing-1212.md` (SEEN+READY 03:12:17Z, done 03:32:31Z) and `studies/git50-wave255-landing-1212.md` (SEEN+READY 2026-12-13T03:10:49Z, done 2026-12-13T03:31:51Z), both study date 2026-12-13: the predecessor seconds this brief mis-relays for git29/git50 | 2026-12-13 | `studies/git29-wave255-landing-1212.md:1`, `studies/git50-wave255-landing-1212.md:1` | Method, within 2 y | E4; F1 |
| S7 | tool: supervisor SEEN/READY writers — `burst/supervisor.py`: sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538` (read this session) | 2026-12-13 | `burst/supervisor.py:532,537-538` | Tool/data, within 60 d | E3/E4; F1 |
| S8 | tool: lander decision gate — `superleader/land_gate.py` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha matches branch head when given (read this session) | 2026-12-13 | `superleader/land_gate.py:110-138` | Tool/data, within 60 d | E4/E9; F5, F6 |
| S9 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (read this session) | 2026-12-13 | `tools/study_freshness_check.py:4-8` | Tool/data, within 60 d | source classing; CHECK |
| S10 | method: READY-to-LANDED latency distribution study — `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10, seat git50, row t_261210235736fb4ced) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | Method, within 2 y | F2 band; F3 |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share, bracket and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; cycle257 table |

Dated tally: S1-S11 = 11 dated sources, 10 in-threshold counted toward the >=5
(S11 proven math not counted); every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp —
the one impossible relayed timestamp is quarantined at E4/F1, never priced.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave257-landing-1212.md`
  -> **38** on this restated file (>= 5 required, Done-when 1; 37 measured by
  the checker sub-agent on the pre-restatement file this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave257-landing-1212.md`
  -> exit 0, `dated=27 oldest=2026-12-09 reference=2026-12-13`, no STALE line
  (checker sub-agent measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed**
  (exit 0, checker sub-agent measured this session; this study adds one
  markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213041020ae708b`; sha
`17af87749d0a20567012ab656c8b437a84af0f08` — the commit that first added this
file alone (one file, 337 insertions); this restating commit names it with the
measured outputs. CHECK output: brief CHECK **38** >= 5 required; freshness
exit 0 `dated=27` no STALE;
full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0, checker sub-agent
run this session).
Audited row's landed squash
`1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (git-measured, ancestor of HEAD,
blob-equal).

## FILES

- studies/git17-wave257-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit (`git diff --stat` measured 2026-12-13: 1 file,
  1 insertion, 1 deletion), left uncommitted and never staged by this row.
