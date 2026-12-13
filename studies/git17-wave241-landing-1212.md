# git17 wave241 landing 1212: auditing my own fill13 row t_26121222051422c671 — SEEN+READY "in todo" 00:11:35Z sha `61c9304fefaa`, squash `e093986` 00:25:50Z, done 00:30:01Z — READY->done 1106 s as a point, 2nd of 20 in a 102 s wave, filing->READY 7581 s (87.3% pre-READY), interior NIC, no FIX in evidence

Study date: 2026-12-13
Seat: git17 · Audited row: t_26121222051422c671 (SL-GOAL fill13 study row, cycle230 replacement; its
payload is `studies/git17-wave230-landing-1212.md`) · This (fill20) row: t_261213003934b476a8
Slug: `git17-wave241-landing-1212.md` · File: `studies/git17-wave241-landing-1212.md`
Vehicle landed by the audited row: `studies/git17-wave230-landing-1212.md` (squash
`e09398617fcfc13b83167155e2d4642bf6562baf`, 1 file +250 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git17-wave241-landing-1212.md` -> ABSENT before this row's first write;
`ls studies/ | grep -c wave241` -> 0 of 713 entries; no `wave241` slug anywhere in the
checkout. No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20 brief (cycle241 replacements); the burst_lander
  swept READY19 + git41 with done_at 00:29:57Z-00:31:39Z, leader probes 2026-12-13T00:33:53Z
  and 2026-12-13T00:36:34Z each OPEN=0 (identical, all 20 seats zeroed), scoped landed
  >=1046 (cycle241). Other open rows at brief freeze: git15 (00:28:06Z) and git42
  (00:30:20Z) READY pending lander; git23 FIX round-2 LANDED 00:31:36Z with the full chain
  RED-push -> pulse -> READY -> FIX -> re-READY -> LANDED (contrast for E9/F5 below).
  This worktree branch is `burst/t_261213003934b476a8` at HEAD
  `515968e353b54325358e1757e39c21c7df61283f`, committer 2026-12-12T20:10:19-05:00 =
  2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `e093986` is an ancestor
  of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:18:58Z (`date -u`, read this session before
  the first edit to this file). The slug keeps the fleet day `1212`; every clock below is
  stated in UTC with its date, never smoothed into the slug day.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids, `grep`).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC, the
method the wave230 payload itself used for its rows). **P** = quoted by a landed file in
this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only), so this 5-part note ships inside the row's only file,
as in `studies/git17-wave230-landing-1212.md:41-42` and
`studies/git38-wave238-landing-1212.md:41-43`.

- ASKS: audit my own just-landed row t_26121222051422c671 (brief: done 00:30:01Z,
  SEEN+READY in todo 00:11:35Z sha `61c9304fefaa`, payload the wave230 study): its note
  chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, its place in the
  wave241 drain, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave216b -> wave230 -> this file) and the
  wave238 point-value method, instead of rebuilding the form. What is new here: (a) the
  brief relays the READY second, so READY->done is a point value (1106 s) where the
  wave230 payload's own audit was censored; (b) a 20-seat wave whose READY span (870 s)
  compresses into a 102 s done span (-768 s), which reprices every READY->done lag in
  the wave; (c) a payload self-reference mismatch (E10) no prior git17 audit graded.
- DATA: (a) brief clocks (B): filing row id, SEEN+READY 00:11:35Z sha `61c9304fefaa`,
  done 00:30:01Z, 20 allocations with READY seconds, probes 00:33:53Z/00:36:34Z OPEN=0,
  scoped landed >=1046 cycle241; (b) measured in this clone (M): squash `e093986`
  (parent `9f0d767c0846`, both stamps 2026-12-12T19:25:50-05:00 = 2026-12-13T00:25:50Z,
  1 file +250), blob at `e093986` == blob at HEAD for the wave230 file (ancestor exit 0),
  builder sha `61c9304fefaa` absent (`git cat-file` fatal), exactly 1 squash in `--all`
  names the audited row id; (c) stdlib `datetime` arithmetic recomputed this run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell,
  interior legs censored where no clock is relayed; (3) wave241 table for the 20 allocated
  seats (READY span, done span, span difference); (4) latency decomposition
  (filing->READY / READY->squash / squash->done, shares of filing->done); (5) first-try
  bounded negative against the git23 multi-round contrast in the same brief; (6) sources;
  (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave241 table
  (20 seats, spans and -768 s compression), legs point-valued (7581 s / 855 s / 251 s /
  1106 s), 10 dated sources (>=5 in-threshold ex proven math), ranked conclusion
  (first = do first), CHECK/freshness/suite measured below.

## Question

My fill13 row t_26121222051422c671 posted SEEN+READY at 00:11:35Z and landed done at
00:30:01Z, 2nd of 20 seats in the wave241 drain. What does its note chain prove, what did
READY->LANDED cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 1106 s (18m26s) as a point value, because this
brief relays the READY second (00:11:35Z) that the wave230 audit never had; it decomposes
exactly as READY->squash 855 s + squash->done 251 s. But 87.3% of filing->done (7581 s of
8687 s) is pre-READY, and inside wave241 that leg is the cohort wait, not seat work. The
long READY->done lag is wave arithmetic, not slowness: the 20 READY seconds spread over
870 s collapse into a 102 s done window (span difference -768 s), so the earliest READY
seats mechanically carry the longest lags (git17 is 2nd longest of 20, git49 1st). There
is no FIX round in evidence for git17 — one squash names the row, and the same brief
itemises git23's full RED-push -> READY -> FIX -> re-READY chain when a row has one.

## Evidence table — audited row t_26121222051422c671

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:05:14Z (row-id digits `261212220514`) | D | the row existed from that instant | when git17 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git17 (contrast git23, whose allocation itemises RED-push 22:56:15Z and a pulse flip) | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`burst/supervisor.py:537-538`); the brief relays "SEEN+READY in todo 00:11:35Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite, with the sha taken from `git rev-parse HEAD` (`burst/supervisor.py:532`) | the pytest tail line, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | 00:11:35Z (2026-12-13), sha `61c9304fefaa` | B (at/sha) + M (absent here) | the row was READY at a named second naming a named builder head; the gate's newest-READY rule reads exactly this note (`superleader/land_gate.py:110-138`) | the builder tip's bytes: `git cat-file 61c9304fefaa` is fatal here; the branch is gone |
| E5 | Builder commits | no local or origin ref for this row in this clone; single landed squash (E6) | NIC | the seat committed before READY | every commit second and diff before the squash |
| E6 | Landed squash | `e09398617fcfc13b83167155e2d4642bf6562baf`, parent `9f0d767c0846407b393b4ccba15523ea28b8aaa1`, author == committer = landing bot, both 2026-12-12T19:25:50-05:00 = 2026-12-13T00:25:50Z, 1 file +250 -0 (`studies/git17-wave230-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | squash `e093986`, done_at 00:30:01Z (2026-12-13) | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 251 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `8452041ae6d7` at `e093986` == blob at HEAD for the wave230 file; `git merge-base --is-ancestor e093986 HEAD` exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E9 | First-try / FIX | exactly 1 squash names the row; this brief relays no FIX and no BURST note for git17, while itemising git23's FIX round-1 (00:11:28Z) and re-READY in the same allocation table | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:124-135` in `decide()`) | a hub FIX or failed pre-READY attempt that left no git trace and no relayed second |
| E10 | Payload row-id mismatch | wave230 payload lines 1, 4 and 10 name `t_2612121933013cfb9f` (the fill6 predecessor row it audits) as "this row"; the landing squash subject and this brief name the landing row `t_26121222051422c671`; payload grep for `26121222051422c671` -> 0 hits | M + B | the landed payload's self-reference disagrees with the commit that landed it; identity resolves only through the squash subject + brief allocation | which wording the builder's brief carried, or when the divergence entered |
| E11 | Latency legs | filing->READY 7581 s (126m21s); READY->squash 855 s (14m15s); squash->done 251 s (4m11s); READY->done 1106 s (18m26s); filing->done 8687 s (144m47s); shares of filing->done: pre-READY 87.3%, READY->done 12.7% | B + D + M | every priced leg is a point value (READY second relayed, squash clock measured, done_at relayed); the identity 855 + 251 = 1106 closes exactly | the split of filing->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this fill20 row) | done 00:30:01Z -> probe1 00:33:53Z (232 s, OPEN=0) -> probe2 00:36:34Z (393 s after done, 161 s after probe1, OPEN=0) -> this row filed 2026-12-13T00:39:34Z (D) = 573 s after done, 180 s after probe2 | B + D | the fill20 wave was filed 180 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave241 position — 20 allocated seats (brief READY/done clocks, tier B; lags recomputed)

Tier B READY seconds and `done_at` from this brief's allocation table; tier D filing from
row-id digits where used. Lags, spans and orderings are stdlib `datetime` arithmetic
recomputed this run, never inherited. git38's READY second is relayed as an approximation
(`~00:15:31Z`), so its lag is approximate; every span endpoint used below is exactly
relayed. These 20 are the allocated zeroed seats, not a claimed complete wave census.

| Pos (by done) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git49 | 00:10:04Z | 00:29:57Z | 1193 |
| 2 | git17 | 00:11:35Z | 00:30:01Z | 1106 |
| 3 | git33 | 00:11:51Z | 00:30:06Z | 1095 |
| 4 | git9 | 00:12:09Z | 00:30:11Z | 1082 |
| 5 | git10 | 00:12:16Z | 00:30:19Z | 1083 |
| 6 | git39 | 00:12:39Z | 00:30:23Z | 1064 |
| 7 | git36 | 00:12:54Z | 00:30:28Z | 1054 |
| 8 | git8 | 00:12:59Z | 00:30:35Z | 1056 |
| 9 | git40 | 00:13:03Z | 00:30:41Z | 1058 |
| 10 | git5 | 00:13:14Z | 00:30:47Z | 1053 |
| 11 | git35 | 00:13:16Z | 00:30:49Z | 1053 |
| 12 | git7 | 00:13:21Z | 00:30:54Z | 1053 |
| 13 | git32 | 00:13:41Z | 00:31:05Z | 1044 |
| 14 | git6 | 00:14:14Z | 00:31:10Z | 1016 |
| 15 | git34 | 00:14:46Z | 00:31:16Z | 990 |
| 16 | git31 | 00:15:07Z | 00:31:23Z | 976 |
| 17 | git38 | ~00:15:31Z | 00:31:28Z | ~957 |
| 18 | git37 | 00:16:29Z | 00:31:34Z | 905 |
| 19 | git23 | 00:16:36Z (re-READY) | 00:31:36Z | 900 |
| 20 | git41 | 00:24:34Z | 00:31:39Z | 425 |

Derived wave numbers (all stdlib, this run): READY span **870 s** (00:10:04Z git49 ->
00:24:34Z git41), done span **102 s** (00:29:57Z-00:31:39Z), span difference **-768 s**:
the flips compress an 870 s READY spread into 102 s (mean inter-done gap 102/19 = 5.4 s).
Median READY->done is 1053 s. Nineteen of 20 lags lie in a 900-1193 s band ordered almost
exactly by READY second (earlier READY, positionally longer lag); git41 alone is short
(425 s) because it READY'd last (00:24:34Z) yet flipped last. git17's 1106 s is the
2nd-longest lag of 20 — but it is also the 2nd-earliest READY. That is the compression
identity, not a seat-speed reading.

## Findings

**F1 — READY->done is a point value this wave, and it closes exactly.** 1106 s =
READY->squash 855 s (B READY second to M squash clock) + squash->done 251 s (M squash to
B done_at). The wave230 payload could only censor this leg (its Finding 3, READY->LANDED
unpriced); the fill20 brief's relayed READY second (00:11:35Z) is what turns it into a
point. The relay habit, not a new clock, is the improvement — and it is already fleet
habit in the small (wave238's F2 made the same point for its stall leg).

**F2 — The priced leg is the small leg; 87.3% of the row's life is pre-READY cohort wait.**
Filing->READY is 7581 s of the 8687 s filing->done (E11). READY->done at 1106 s is 12.7%.
A headline quoting only READY->LANDED hides where the row actually spent its life; a
headline quoting only filing->done hides the landing leg entirely. The split *inside*
filing->READY (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE / work) stays NIC (E2):
no second is relayed for git17, so no part of the 7581 s may be attributed to seat work.

**F3 — Wave241 lags fall because flips compress, not because later seats are faster.**
READY span 870 s -> done span 102 s = -768 s. With that compression, READY->done is
nearly a decreasing function of READY second by construction (table above): the two
earliest READY seats (git49 00:10:04Z, git17 00:11:35Z) carry the two longest lags
(1193 s, 1106 s), and the latest READY (git41 00:24:34Z) carries the shortest (425 s)
while still flipping last. Ranking seats by READY->done in this wave ranks them by
READY time. Quote the -768 s span difference first, or the lag table misleads.

**F4 — The landed payload misnames its own landing row, and the gate cannot see it (E10).**
The wave230 payload's header and ASKS name `t_2612121933013cfb9f` — the fill6 row it
audits — as "this row"; the squash subject and this brief name the fill13 landing row
`t_26121222051422c671`, which appears 0 times in the payload. The gate reads hub notes,
never payload text (`superleader/land_gate.py` `decide()`), so the error lands cleanly
and this audit resolves identity only through the squash subject. One grep of payload
header row id against the branch/landing row before READY would have caught it; nothing
in the chain checks it today (same hole graded in wave238's F4).

**F5 — First-try in the bounded sense: zero FIX rounds in evidence, interior unclocked.**
Exactly one squash names this row (E6/E9), and this brief itemises a FIX round for git23
in the same allocation table while relaying none for git17 — the brief demonstrably
names FIX rounds when they exist. But "first-try" unqualified would overclaim: with no
claim/BURST second relayed (E2), a failed pre-READY attempt that left no git trace
cannot be excluded. Honest grade: "no FIX round in evidence; pre-READY interior NIC".

**F6 — Zero was confirmed twice, then refilled fast (E12).** Both probes read OPEN=0 for
every seat, identical (00:33:53Z, 232 s after git17's done; 00:36:34Z, 393 s after).
This fill20 row was filed 180 s after the second probe (573 s after git17's done). The
batch-plus-two-probes shape is the same recovery unit graded in wave230 (13 seats, 54 s)
and wave238 (4 seats, 8 s flip span): price the wave, confirm with two probes, refill
in one ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or stop a misreading), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus READY span) before any wave241 lag comparison: it is -768 s (102 s - 870 s), so READY->done falls by READY order and git17's 1106 s (2nd longest) is position arithmetic, not slowness.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second/sha and the landed squash sha/at on every fill brief, as this one does (READY 00:11:35Z `61c9304fefaa`, squash `e093986` 00:25:50Z, done 00:30:01Z): it closes READY->done as 855 s + 251 s = 1106 s instead of the wave230 payload's censored leg.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Report the pre-READY share beside READY->done (87.3% here: 7581 s of 8687 s), with the filing->READY interior labelled NIC until claim/BURST/mirror seconds are relayed — 1106 s alone hides where the row lived.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Grep the payload header/READY row id against the branch and landing row before posting READY: the wave230 payload named `t_2612121933013cfb9f` as its own row against the landed `t_26121222051422c671`, and the gate reads hub notes, not payload text.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade first-try in the bounded form — "FIX rounds: none in evidence" + interior NIC — never bare "first-try" when no claim/BURST second is relayed (git23's itemised FIX chain in this same brief is the contrast that makes the bounded form checkable).** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -768 s span difference before any
wave241 lag, because at -768 s the 1193 s -> 425 s lag fall is arithmetic (earliest READY
carries the longest lag), and git17's 1106 s means nothing until that is said.** Rule 2
lands next: it is what made this file's 1106 s a point value at all. Rule 3 keeps the
87.3% pre-READY wait visible next to the landing headline. Rule 4 is the cheapest hygiene
fix in the table (one grep before READY). Rule 5 stops "first-try" overstating a row
whose interior is unclocked.

### First executable step (follow-up builder row)

1. **Red first:** a fixture wave report asserting it prints, per wave, READY span, done
   span and their difference, and refuses a per-seat READY->done ranking when the span
   difference is negative (compression) without printing the difference beside it.
   Watch it fail today: no in-tree reporter prices a wave's spans from relayed clocks
   (`studies/` holds studies, not the reporter).
2. **Wire rules 1+2:** at each burst_lander pass, stamp per row the READY second/sha
   (already relayed in fill briefs) and the squash sha/at, and emit the span difference
   with the done list.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave, the report
   prints the span difference and no seat is ranked by raw READY->done alone.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within 2 y, proven
math any age flagged and not counted. All dated sources below are fleet artifacts dated
2026-12-06 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill20 brief (row t_261213003934b476a8): audited row done 00:30:01Z, SEEN+READY in todo 00:11:35Z sha `61c9304fefaa`, 20 allocations with READY seconds, probes 00:33:53Z/00:36:34Z OPEN=0, git23 FIX chain, scoped landed >=1046 (cycle241) | 2026-12-13 | row `t_261213003934b476a8` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F1, F2, F5, F6 |
| S2 | git replay this session at HEAD `515968e`: squash `e09398617fcfc13b83167155e2d4642bf6562baf` (parent `9f0d767c0846`, both stamps 2026-12-12T19:25:50-05:00 = 2026-12-13T00:25:50Z, 1 file +250), blob `8452041ae6d7` == HEAD blob, ancestor exit 0, builder sha `61c9304fefaa` fatal, exactly 1 squash names the row | 2026-12-13 | `git show -s e093986` (this checkout) | Tool/data, within 60 d | E5/E6/E8/E9; F1, F5 |
| S3 | method: the audited row's own landed payload — `studies/git17-wave230-landing-1212.md` (squash `e093986`, study date 2026-12-12): lines 1/4/10 name `t_2612121933013cfb9f` as its row, its censored READY->LANDED leg (Finding 3), its tier discipline reused here | 2026-12-12 | `studies/git17-wave230-landing-1212.md` lines 1, 4, 10 | Method, within 2 y | E10; F1, F4 |
| S4 | method: the seat chain before it — `studies/git17-wave216b-landing-1212.md` (git17 fill6 audit, commit `de820c7`, 2026-12-12T21:55:32Z) and `studies/git17-pool-health-mirror-lag-1212.md` | 2026-12-12 | `studies/git17-wave216b-landing-1212.md` (commit `de820c7`) | Method, within 2 y | chain form; F5 |
| S5 | method: wave238 point-value + payload-mismatch precedent — `studies/git38-wave238-landing-1212.md` (commit `b91100e`, study date 2026-12-12): relayed READY second closing a bracket (F2), span-difference rule (F3), payload row-id mismatch (F4/E10) | 2026-12-12 | `studies/git38-wave238-landing-1212.md` (commit `b91100e`) | Method, within 2 y | F1, F3, F4 |
| S6 | method: wave237 freeze/provenance form — `studies/git1-wave237-landing-1212.md` (commit `c3f356b`, study date 2026-12-12) | 2026-12-12 | `studies/git1-wave237-landing-1212.md` (commit `c3f356b`) | Method, within 2 y | freezes; tiers |
| S7 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538` | 2026-12-12 | `burst/supervisor.py:532,537-538` | Tool/data, within 60 d | E3/E4; F1 |
| S8 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py:110-138` (commit `2bc5454`) | Tool/data, within 60 d | E4/E9; F4, F5 |
| S9 | tool: study freshness checker (60 d tool / 2 y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S10 | tool: fleet runners README (Index table), installed 2026-12-06 | 2026-12-06 | `README.md` (commit `969db3b`) | Tool/data, within 60 d | context; CHECK form |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S11 = 11 dated sources, 10 in-threshold counted toward the >=5 (S11 proven
math not counted); every tool source inside the 60-day threshold at the 2026-12-13
reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave241-landing-1212.md`
  -> **29** (>= 5 required, Done-when 1; checker sub-agent measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave241-landing-1212.md`
  -> exit 0, `dated=26`, no STALE line (checker sub-agent measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed**
  (exit 0, checker sub-agent measured this session; this study adds one markdown file
  and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213003934b476a8`; sha `edb704d8abd37075c2a5d1287498ea7b58a4f0d0`
— the commit that first added this file alone (one file, 279 insertions). CHECK output:
brief CHECK **29** >= 5 required; freshness exit 0 `dated=26` no STALE; full suite
**5093 passed, 4 skipped, 312 xfailed** (exit 0). This second commit restates that sha
with the measured outputs (Done-when 3).

## FILES

- studies/git17-wave241-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit (`git diff --stat` measured 2026-12-13: 1 file, 1 insertion,
  1 deletion), left uncommitted and never staged by this row.
