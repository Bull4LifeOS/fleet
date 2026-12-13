# git8 wave247 landing 1212: auditing my own fill20 row t_2612130039291396cb — SEEN+READY 01:27:25Z, squash `6010161` 01:41:06Z, done 01:44:47Z — READY->done 1042 s as a point (821 + 221), 11th of 21 in a 61 s wave, filing->READY 2876 s (73.4% pre-READY), median seat by position, no FIX in evidence, READY sha in neither brief nor payload

Study date: 2026-12-13
Seat: git8 · Audited row: t_2612130039291396cb (SL-GOAL fill20 study row, cycle241
replacement; its payload is `studies/git8-wave241-landing-1212.md`) · This (fill21)
row: t_2612130151447fb72e
Slug: `git8-wave247-landing-1212.md` · File: `studies/git8-wave247-landing-1212.md`
Vehicle landed by the audited row: `studies/git8-wave241-landing-1212.md` (squash
`6010161e6955a5ac79d14e8882dbfa02ba3289d0`, 1 file +291 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git8-wave247-landing-1212.md` -> ABSENT before this row's first
write; `ls studies/ | grep -c wave247` -> 18 of 797 entries (other seats of this
wave landed first, this slug not among them); `git log --all --oneline --
studies/git8-wave247-landing-1212.md` -> no lines. No row landed this slug first,
so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill21 brief (cycle247 replacements); the
  burst_lander swept READY rows done_at 2026-12-13T01:44:18Z-01:45:19Z, leader
  probes 2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z each OPEN=0 (identical
  zero-set, all 21 allocated seats zeroed), scoped landed >=1074 (cycle247).
  Other open rows at brief freeze: remainder of READY46 still pending lander
  (not itemised per seat), and BURST rows on the 404-mirror (fill3g brief seats)
  await BRIEF-MIRROR. This brief relays no FIX round for git8. This worktree
  branch is `burst/t_2612130151447fb72e` at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`.
- Repo freeze (tier M): HEAD `fead2d08` (above); the audited squash `6010161`
  is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this
  run).
- Wall-clock freeze (tier M): 2026-12-13T03:03:28Z (`date -u`, read this session
  before the first edit to this file). The slug keeps the fleet day `1212`;
  every clock below is stated in UTC with its date, never smoothed into the
  slug day.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob
ids, `grep`). **B** = brief-relayed hub clock (no live board read is claimed
this run; hub note instants are not in this clone). **D** = row-id decode (first
12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run:
`tools/` holds `study_freshness_check.py` only), so this 5-part note ships
inside the row's only file, as in `studies/git8-wave241-landing-1212.md` and
`studies/git17-wave247-landing-1212.md:43-48`. The door is not claimed to pass.

- ASKS: audit my own just-landed row t_2612130039291396cb (brief: done
  01:44:47Z on 2026-12-13, SEEN+READY 01:27:25Z, payload the wave241 study):
  its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/sha -> LANDED note sha/at, READY->LANDED latency, first-try
  or FIX rounds, its place in the wave247 drain, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave227 -> wave241 -> this file)
  and the wave247 point-value method, instead of rebuilding the form. What is
  new here: (a) git8 is the wave's exact median seat (11th by READY, 11th by
  done; lag 1042 s vs cohort median 1039 s), so position arithmetic can be
  checked at the centre of the wave, not only at its edges; (b) the READY sha
  survives nowhere — not relayed in this brief, and not quoted as a concrete
  sha12 in the wave241 payload's own READY section, even though that payload's
  winning lesson prescribed stamping it mechanically; (c) the pre-READY share
  fell again (90.1% for the predecessor row in wave241 -> 73.4% here) while
  the landing leg stayed in the same ~1000 s band.
- DATA: (a) brief clocks (B): filing row id, SEEN+READY 01:27:25Z, done
  01:44:47Z, 21 allocations with READY/done seconds, probes 01:46:06Z/01:48:55Z
  OPEN=0, scoped landed >=1074 cycle247; (b) measured in this clone (M):
  squash `6010161` (parent `b57f3b39c150`, both stamps
  2026-12-12T20:41:06-05:00 = 2026-12-13T01:41:06Z, 1 file +291), blob
  `3c699a4c` at squash == blob at HEAD for the wave241 file (ancestor exit 0),
  exactly 1 squash in `--all` names the audited row id, and exactly 1 commit
  in `--all` touches the wave241 file (the squash itself — no builder commit
  survives in this clone); (c) stdlib `datetime` arithmetic recomputed this
  run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell, interior legs censored where no clock is relayed; (3) wave247 table
  for the 21 allocated seats (READY span, done span, span difference, orders);
  (4) latency decomposition (filing->READY / READY->squash / squash->done,
  shares of filing->done); (5) first-try bounded negative (this brief
  itemises no FIX-round contrast row, so the bound is weaker than wave241's);
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave247 table (21 seats, spans and -137 s compression), legs point-valued
  (2876 s / 821 s / 221 s / 1042 s), dated sources >=5 in-threshold ex proven
  math, ranked conclusion (first = do first), CHECK/freshness/suite measured
  below.

## Question

My fill20 row t_2612130039291396cb posted SEEN+READY at 2026-12-13T01:27:25Z
and landed done at 2026-12-13T01:44:47Z, 11th of 21 seats in the wave247 drain.
What does its note chain prove, what did READY->LANDED cost, was it first-try
or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 1042 s (17m22s) as a point value,
because this brief relays the READY second (01:27:25Z); it decomposes exactly
as READY->squash 821 s + squash->done 221 s. But 73.4% of filing->done
(2876 s of 3918 s) is pre-READY, and inside wave247 that leg is cohort wait,
not seat work. git8 sits at the wave's centre — 11th READY, 11th done, lag
1042 s against a cohort median of 1039 s — which is the compression identity
read at its midpoint: the 21 READY seconds spread over 198 s collapse into a
61 s done window (span difference -137 s), flips run in READY order, so the
centre seat's lag is position arithmetic exactly as the edge seats' lags are.
There is no FIX round in evidence for git8 — one squash names the row — but
this brief itemises no FIX-round contrast row either, so that negative is
weaker than wave241's. The READY sha is this row's open gap twice over: the
brief relays the second, not the sha, and the payload's own READY section
quotes no concrete sha12 either (E4/E5).

## Evidence table — audited row t_2612130039291396cb

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:29Z (row-id digits `261213003929`) | D | the row existed from that instant | when git8 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git8 | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); the brief relays "SEEN+READY 01:27:25Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite | the pytest tail line, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T01:27:25Z (B); sha: none relayed in this brief and none quoted as a concrete sha12 in the payload — its READY section is self-referential ("the tip sha of the commit that adds only `studies/git8-wave241-landing-1212.md` … the supervisor push records it", `studies/git8-wave241-landing-1212.md:288-291`); no builder commit for this row in `--all` (M) | B (at) + P (negative) + M (absent) | the row was READY at a named second; the gate's newest-READY rule reads exactly this note shape (`superleader/land_gate.py` `decide()`) | the builder tip's identity at all — its sha survives in no in-clone artefact |
| E5 | Builder commits | none resolvable: `git log --all --oneline -- studies/git8-wave241-landing-1212.md` -> exactly 1 line, the squash `6010161` (M); the payload prescribes its own winner lesson (stamp READY sha/at mechanically, wave241 lesson 1) but its READY section does not carry a concrete sha | M + P | the seat committed before READY by construction (the squash carries the payload), but no pre-squash commit is auditable in this clone | every commit second, diff, or count before the squash |
| E6 | Landed squash | `6010161e6955a5ac79d14e8882dbfa02ba3289d0`, parent `b57f3b39c150da5922e2a9b2b39bf10fc70907f3`, author == committer = landing bot, both 2026-12-12T20:41:06-05:00 = 2026-12-13T01:41:06Z, 1 file +291 -0 (`studies/git8-wave241-landing-1212.md`), subject `SL-GOAL study git8-wave241-landing-1212 [fill20] (burst agent git8, row t_2612130039291396cb)` | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | squash `6010161`, done_at 2026-12-13T01:44:47Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 221 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `3c699a4c` at `6010161` == blob at HEAD for the wave241 file; `git merge-base --is-ancestor 6010161 HEAD` exit 0 | M | the lander squashed exactly what the push carried (+291 intact) | equality against the builder's pre-squash bytes (NIC, E4/E5) |
| E9 | First-try / FIX | exactly 1 squash names the row; this brief relays no FIX and no BURST note for git8 — and, unlike wave241 (which itemised git23's FIX chain in the same brief), this allocation itemises no FIX-round contrast row for any of the 21 seats | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX or failed pre-READY attempt that left no git trace and no relayed second; the bound is weaker than wave241's because no contrast chain is itemised here |
| E10 | Payload self-reference | correct: payload header names the audited predecessor `t_2612122132210cab4a` as audited and the landing row `t_2612130039291396cb` as "this row" (`studies/git8-wave241-landing-1212.md:4-6`); payload grep for the landing row id -> 3 hits (`:5, :212, :288`) | M | identity resolves from the payload alone, agreeing with the squash subject | that any automated check enforced it (the gate reads hub notes, never payload text) |
| E11 | Latency legs | filing->READY 2876 s (47m56s); READY->squash 821 s (13m41s); squash->done 221 s (3m41s); READY->done 1042 s (17m22s); filing->done 3918 s (1h05m18s); shares of filing->done: pre-READY 73.41%, READY->done 26.59% | B + D + M | every priced leg is a point value (READY second relayed, squash clock measured, done_at relayed); the identity 821 + 221 = 1042 closes exactly | the split of filing->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this fill21 row) | done 01:44:47Z -> probe1 01:46:06Z (79 s, OPEN=0) -> probe2 01:48:55Z (248 s after done, 169 s after probe1, OPEN=0) -> this row filed 2026-12-13T01:51:44Z (D, digits `261213015144`) = 417 s after done, 169 s after probe2 | B + D | the fill21 wave was filed 169 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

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
READY spread into 61 s (mean inter-done gap 61/20 = 3.05 s). Median
READY->done is 1039 s, mean 1041.8 s, lag range 987-1124 s (137 s wide).
Done order equals READY order for every seat except git9/git20, whose READY
seconds tie at 01:26:09Z and whose done order swaps them (3 s apart). git8 is
11th by READY and 11th by done — the exact median seat — and its 1042 s sits
3 s above the cohort median lag (1039 s) and 0.2 s above the mean (1041.8 s).
That is the compression identity at the wave's centre, not a seat-speed
reading — compare wave241, where the same identity ran at -768 s on the
predecessor row (870 s -> 102 s, payload F-section).

## Findings

**F1 — READY->done is a point value this wave, and it closes exactly.** 1042 s
= READY->squash 821 s (B READY second to M squash clock) + squash->done 221 s
(M squash to B done_at). The identity needs the relayed READY second, which
this brief gives; it does not need the READY sha, which neither artefact
carries (E4). The squash->done leg (221 s) sits inside the band the recent
waves measured for this seat's predecessor (236 s in wave241) — no leg needs
a special cause. The READY->squash leg (821 s) repeats wave241's predecessor
band as well (820 s): the landing leg of this seat has now priced
821-1042 s across three consecutive wave audits, stable while the pre-READY
leg moved by thousands of seconds (F2).

**F2 — The priced leg is the small leg; 73.4% of the row's life is pre-READY,
and the share keeps falling.** Filing->READY is 2876 s of the 3918 s
filing->done (E11). READY->done at 1042 s is 26.59%. Neither headline alone
is the row: filing->done hides the landing leg, READY->done hides the wait.
The split *inside* filing->READY (claim / BURST-404 / BRIEF-MIRROR /
AGENT-PULSE / work) stays NIC (E2): no second is relayed for git8, so no part
of the 2876 s may be attributed to seat work. The pre-READY share fell from
90.1% for this seat's predecessor row (9638 s of ~10694 s, wave241) to 73.4%
here — filing->READY compressed from 9638 s to 2876 s while READY->done
stayed in the same ~1000 s band (1056 s -> 1042 s). The wait shrank; the
landing leg did not. Quoting READY->done across these waves as a speed trend
would invert the real movement.

**F3 — Wave247 flips run in READY order; lags fall by READY second (-137 s),
and the median seat proves it at the centre.** READY span 198 s -> done span
61 s = -137 s, and done order == READY order except the tied git9/git20 swap.
With that, READY->done is a near-decreasing function of READY second by
construction: earliest READY git22 carries the longest lag (1124 s), the
median seat git8 carries 1042 s, latest git30 the shortest (987 s). Ranking
seats by READY->done in this wave ranks them by READY time — at the centre
too: git8 is 11th READY, 11th done, and its "median lag" is what any
11th-position seat would show under an order-preserving flip. The effect is
smaller than wave241 (-137 s vs -768 s; lag range 137 s vs 768 s), so the
misreading risk is smaller — but the ordering artefact is exact, not
approximate, because the flip order is the READY order.

**F4 — The READY sha survived in neither artefact; this seat's own winner
lesson is still unshipped.** Wave241's brief for the predecessor row relayed
READY sha for only 5/20 seats, and that payload's rank-1 lesson was to stamp
the READY sha/at mechanically in the LANDED note. One wave later, for this
row: the fill21 brief relays the READY second and no sha (as for all 21
allocations), and the wave241 payload's READY section quotes no concrete
sha12 — it is self-referential ("the tip sha of the commit that adds only
this file"), a form that names no checkable object (E4/E5, P-negative + M:
no builder commit in `--all`). A peer payload this wave does quote its
builder sha (git17-wave241 quotes `edb704d8`), so the habit exists; git8's
payload did not use it, and the brief did not supply it. Blob equality at the
squash (E8) proves the lander carried the payload intact; it cannot
retro-prove a hub READY note's sha. Relay the sha with the second, or stamp
it in the LANDED note as wave241 prescribed — either closes E4; neither has
happened yet for this seat.

**F5 — Payload self-reference is correct; the gate still cannot see it
(E10).** The wave241 payload names its landing row correctly (3 hits, header
`:4-6`) where seat predecessors in earlier waves misnamed theirs. The habit
was applied. Nothing enforces it: the gate reads hub notes, never payload
text (`superleader/land_gate.py` `decide()`), so a correct header is seat
discipline, not a checked invariant. One grep of payload header row id
against the branch row before READY keeps it a habit worth having; a checker
would make it a rule.

**F6 — First-try in the bounded sense: zero FIX rounds in evidence, interior
unclocked, no contrast row.** Exactly one squash names this row (E6/E9), and
this brief relays no FIX for git8. But the bound is weaker than wave241's:
that brief itemised git23's full FIX -> re-READY chain in the same table,
proving the brief names FIX rounds when they exist; this brief itemises no
such chain for any seat, so silence here proves less. Honest grade: "FIX
rounds: none in evidence; pre-READY interior NIC" — never bare "first-try"
(E2).

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes read
OPEN=0 for every seat, identical (01:46:06Z, 79 s after git8's done;
01:48:55Z, 248 s after done). This fill21 row was filed 169 s after the
second probe (417 s after git8's done) — coincidentally the same 169 s as
the probe->probe interval, a measured coincidence, not a mechanism. The
batch-plus-two-probes shape is the same recovery unit graded in wave230,
wave238 and wave241: price the wave, confirm with two probes, refill in one
ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or stop a misreading), **C2**
replayability (a second reader derives the same numbers from labelled
clocks), **C3** cost (5 = a habit the fleet already has), **C4** no invented
data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus READY span) before any wave247 lag comparison: it is -137 s (61 s - 198 s) and flips ran in READY order, so even the median seat's 1042 s (11th READY, 11th done, 3 s above the cohort median) is position arithmetic, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha with the READY second on every fill brief — and stamp it in the LANDED note, as this seat's wave241 payload prescribed and neither artefact did: this wave's sha for git8 survives nowhere (brief silent, payload self-referential, no builder commit in `--all`), so E4 cannot be closed even at tier P.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Report the pre-READY share beside READY->done (73.4% here: 2876 s of 3918 s), with the filing->READY interior labelled NIC until claim/BURST/mirror seconds are relayed — 1042 s alone hides where the row lived, and the share's fall from 90.1% (wave241 predecessor) is the wave's real movement.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Keep the payload-header grep before READY (it worked here: wave241 payload names its landing row, 3 hits, header `:4-6`) — and move it from habit to check, since the gate reads hub notes, never payload text.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade first-try in the bounded form — "FIX rounds: none in evidence" + interior NIC — never bare "first-try" when no claim/BURST second is relayed; and note this brief itemises no FIX contrast row, so the negative is weaker than wave241's.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -137 s span difference
(and the READY-order flip) before any wave247 lag, because at an exact
READY-order flip the 1124 s -> 987 s lag fall is arithmetic, and git8's
1042 s at the wave's centre means nothing until that is said.** Rule 2 lands
next: it is the one link this seat prescribed in wave241 and this wave's
brief still dropped — restoring it closes E4. Rule 3 keeps the 73.4%
pre-READY wait visible beside the landing headline. Rule 4 is the cheapest
hygiene fix in the table (one grep before READY, already proven on this
payload). Rule 5 stops "first-try" overstating a row whose interior is
unclocked and whose brief names no FIX contrast.

### First executable step (follow-up builder row)

1. **Red first:** a fixture wave report asserting it prints, per wave, READY
   span, done span, their difference and whether done order equals READY
   order, and refuses a per-seat READY->done ranking when the span difference
   is negative (compression) without printing the difference beside it.
   Watch it fail today: no in-tree reporter prices a wave's spans from
   relayed clocks (`studies/` holds studies, not the reporter).
2. **Wire rules 1+2:** at each burst_lander pass / fill-brief emission, relay
   per row the READY second *and* sha (sha from the READY note) and the
   squash sha/at, and emit the span difference with the done list.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave, the
   report prints the span difference, the flip order, and no seat is ranked
   by raw READY->done alone.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within 2 y,
proven math any age flagged and not counted. All dated sources below are fleet
artifacts dated 2026-12-06 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill21 brief (row t_2612130151447fb72e): audited row done 01:44:47Z, SEEN+READY 01:27:25Z (no sha relayed), 21 allocations with READY/done seconds, probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074 (cycle247) | 2026-12-13 | row `t_2612130151447fb72e` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F1, F4, F6, F7; wave table |
| S2 | git replay this session at HEAD `fead2d08`: squash `6010161e6955a5ac79d14e8882dbfa02ba3289d0` (parent `b57f3b39c150`, both stamps 2026-12-12T20:41:06-05:00 = 2026-12-13T01:41:06Z, 1 file +291), blob `3c699a4c` == HEAD blob, ancestor exit 0, exactly 1 squash names the row, exactly 1 commit in `--all` touches the payload file | 2026-12-13 | `git show -s 6010161` (this checkout) | Tool/data, within 60 d | E5/E6/E8/E9; F1, F4, F6 |
| S3 | method + payload: the audited row's own landed payload — `studies/git8-wave241-landing-1212.md` (squash `6010161`, study date 2026-12-13): header `:4-6` names audited predecessor and landing row, READY section `:288-291` quotes no concrete sha12 (self-referential tip-sha form), rank-1 lesson prescribes mechanical READY sha/at stamping, predecessor legs 9638 s / 820 s / 236 s / 1056 s | 2026-12-13 | `studies/git8-wave241-landing-1212.md` lines 4-6, 212, 288-291 | Method, within 2 y | E4/E5/E10; F1, F2, F4, F5 |
| S4 | method: the seat chain before it — `studies/git8-wave227-landing-1212.md` (squash `fe54a02861daddcb02e00def541de17b279f733d`, 2026-12-12T19:26:39-05:00 = 2026-12-13T00:26:39Z) | 2026-12-13 | `studies/git8-wave227-landing-1212.md` (commit `fe54a028`) | Method, within 2 y | E10; F2, F5 |
| S5 | method: wave247 sibling audit — `studies/git17-wave247-landing-1212.md` (squash `2c82c76`, 2026-12-12T21:26:45-05:00 = 2026-12-13T02:26:45Z): same wave, its payload quotes builder sha `edb704d8` where git8's does not; its -137 s span method reused and recomputed here | 2026-12-13 | `studies/git17-wave247-landing-1212.md` (commit `2c82c76`) | Method, within 2 y | E4/E5; F3, F4 |
| S6 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538` | 2026-12-12 | `burst/supervisor.py:532,537-538` | Tool/data, within 60 d | E3/E4; F1 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py` `decide()` (commit `2bc5454`) | Tool/data, within 60 d | E4/E9; F5, F6 |
| S8 | tool: study freshness checker (60 d tool / 2 y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S9 | tool: fleet runners README (Index table), installed 2026-12-06 | 2026-12-06 | `README.md` (commit `969db3b`) | Tool/data, within 60 d | context; CHECK form |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S10 = 10 dated sources, 9 in-threshold counted toward the >=5
(S10 proven math not counted); every tool source inside the 60-day threshold at
the 2026-12-13 reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave247-landing-1212.md`
  -> **30** (>= 5 required, Done-when 1; re-measured this session after the
  checker sub-agent's 29 on the first draft).
- Freshness: `python3 tools/study_freshness_check.py studies/git8-wave247-landing-1212.md --today 2026-12-13`
  -> exit 0, `dated=26 oldest=2026-12-06 reference=2026-12-13`, no STALE line
  (checker sub-agent measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed
  in 148.12s** (exit 0, checker sub-agent measured this session; this study
  adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_2612130151447fb72e`; sha
`f66cdcf85e531dbc99231c59f0f34007b25b8851` — the commit that first added this
file alone (one file, 344 insertions). This second commit restates that sha
with the measured CHECK output above (Done-when 3). Audited row's landed
squash `6010161e6955a5ac79d14e8882dbfa02ba3289d0` (git-measured, ancestor of
HEAD, blob-equal).

## FILES

- studies/git8-wave247-landing-1212.md (new; the only file this row adds).
