# git17 wave255 landing 1212: auditing my own fill22 row t_26121302362283bc2d — SEEN+READY 03:10:24Z, squash `3eb76d1` 03:25:37Z, done 03:31:45Z — READY->done 1281 s as a point (913 + 368), 1st done of 23 / 2nd READY of 22 timed (1st of the 21-seat main cohort), main-cohort READY span 145 s compressing to a 79 s done span (-66 s), full-timed span difference -2653 s dominated by one carryover, filing->READY 2042 s (61.5% pre-READY), interior NIC, no FIX in evidence

Study date: 2026-12-13
Seat: git17 · Audited row: t_26121302362283bc2d (SL-GOAL fill22 study row, cycle251
replacement; its payload is `studies/git17-wave251-landing-1212.md`) · This (fill23)
row: t_261213034221b26213
Slug: `git17-wave255-landing-1212.md` · File: `studies/git17-wave255-landing-1212.md`
Vehicle landed by the audited row: `studies/git17-wave251-landing-1212.md` (squash
`3eb76d1d51d256f59f47a4630099264a53a28045`, 1 file +343 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git17-wave255-landing-1212.md` -> ABSENT before this row's first
write; `ls studies/*wave255*` -> no files of 823 entries; `git log --all --oneline
-- studies/git17-wave255-landing-1212.md` -> no lines. No row landed this slug
first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill23 brief (cycle255 replacements); the
  burst_lander swept READY rows done_at 2026-12-13T03:31:45Z-03:33:11Z window
  (allocations below span 03:31:45Z-03:33:04Z), leader probes
  2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z each OPEN=0 (identical zero-set,
  all 23 allocated seats zeroed), scoped landed >=1167 (cycle255). Other open
  rows at brief freeze: READY remainder git39 (fill15 READY 2026-12-13T03:13:47Z)
  + 29 claimed READY incl git1 second row; todo-READY git7 (03:20:59Z); BURST
  rows on 404-mirror (fill2 seats git2/git8 + fill20b/fill15 mirrors). This
  brief relays no FIX round for git17. This worktree branch is
  `burst/t_261213034221b26213` at HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de`.
- Repo freeze (tier M): HEAD `d55de4eb` (above); the audited squash `3eb76d1` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:48:41Z (`date -u`, read this session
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
`studies/git17-wave251-landing-1212.md:43-48`.

- ASKS: audit my own just-landed row t_26121302362283bc2d (brief: done 03:31:45Z on
  2026-12-13, SEEN+READY 03:10:24Z, payload the wave251 study): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, its place in
  the wave255 drain, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave241 -> wave247 -> wave251 -> this
  file) rather than rebuilding the form. What is new here: (a) the timed
  denominator is 22 of 23 (git6 relays no READY second); (b) two span differences
  must be quoted — the full-timed -2653 s is dominated by git32, a carryover READY
  at 02:27:17Z, 2587 s before the next READY, while the 21-seat main cohort runs
  145 s -> 79 s = -66 s with done order exactly equal to READY order and lags in
  a 72 s band (1209-1281 s); (c) only 2 of 23 READY shas are relayed by this brief
  (git10, git32), so git17's sha again rests on payload text only.
- DATA: (a) brief clocks (B): filing row id, SEEN+READY 03:10:24Z, done 03:31:45Z,
  23 allocations (22 with READY seconds, git6 done-only), probes
  2026-12-13T03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167 cycle255; (b) measured
  in this clone (M): squash `3eb76d1` (parent `f09ef1db116e`, both stamps
  2026-12-12T22:25:37-05:00 = 2026-12-13T03:25:37Z, 1 file +343), blob at `3eb76d1`
  == blob at HEAD for the wave251 file (`dd29198c4c3c`), ancestor exit 0, builder
  sha `db3d3f41` absent (`git cat-file` fatal), exactly 1 squash in `--all` names
  the audited row id; (c) stdlib `datetime` arithmetic recomputed this run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell,
  interior legs censored where no clock is relayed; (3) wave255 table for the 22
  timed seats plus the main-cohort split (READY span, done span, span difference,
  orders, git32 carryover noted); (4) latency decomposition (filing->READY /
  READY->squash / squash->done, shares of filing->done); (5) first-try bounded
  negative (this brief itemises no FIX-round contrast row, so the bound stays
  weaker than wave241's); (6) sources; (7) ranked lessons; (8) CHECK, freshness,
  suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave255
  table (22 timed seats, main-cohort spans 145 s -> 79 s, -66 s; full-timed
  -2653 s with the git32 carryover named), legs point-valued (2042 s / 913 s /
  368 s / 1281 s), >=5 dated sources in-threshold ex proven math, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill22 row t_26121302362283bc2d posted SEEN+READY at 2026-12-13T03:10:24Z and
landed done at 2026-12-13T03:31:45Z, 1st of 23 seats in the wave255 drain (2nd of
22 timed seats by READY; 1st READY of the 21-seat main cohort). What does its note
chain prove, what did READY->LANDED cost, was it first-try or FIX rounds, and what
should the fleet do first?

Answer in its own terms: READY->done is 1281 s (21m21s) as a point value, because
this brief relays the READY second (03:10:24Z); it decomposes exactly as
READY->squash 913 s + squash->done 368 s. But 61.5% of filing->done (2042 s of
3323 s) is pre-READY. Inside the main cohort that leg is nearly the whole story:
21 READY seconds spread over only 145 s collapse into a 79 s done window (span
difference -66 s), flips run in exact READY order, and every main-cohort lag
sits in a 72 s band (1209-1281 s) — so git17, earliest READY of the cohort and
earliest done, carries the cohort's longest lag (1281 s) by position, not by
speed. The full-timed span difference (-2653 s) is a different animal: 2587 s of
the 2732 s READY span is the empty gap before git32's carryover READY
(02:27:17Z), which flips 9th — all 8 inversions in the wave are git32's. There is
no FIX round in evidence for git17 — one squash names the row — but this brief
itemises no FIX-round contrast row either, so that negative is weaker than
wave241's. The READY sha is still not relayed for git17: the brief relays shas
for only 2 of 23 seats (git10, git32); git17's sha (`db3d3f41`, first-add commit)
survives only quoted in the payload, and the object is not in this clone. One
seat (git6) relays a done second and no READY second.

## Evidence table — audited row t_26121302362283bc2d

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:36:22Z (row-id digits `261213023622`) | D | the row existed from that instant | when git17 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git17 | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); the brief relays "SEEN+READY 03:10:24Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite | the pytest tail line, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T03:10:24Z (B); sha `db3d3f41b171dd3372d908abe77f28eb8b28dfcc` quoted in the payload's READY section (`studies/git17-wave251-landing-1212.md:329-331`), not relayed in this brief for git17 (only git10 `b099be323ab1` and git32 `8051b83c575f` carry shas) and not resolvable here (`git cat-file` fatal, M) | B (at) + P (sha) + M (absent) | the row was READY at a named second; a named builder head exists as payload text; the gate's newest-READY rule reads exactly this note shape (`superleader/land_gate.py:110-138`) | the builder tip's bytes, or that the brief's READY second names that sha (no hub note in clone) |
| E5 | Builder commits | payload quotes a first-add (`db3d3f41`, this file alone, 342 insertions) then a restating commit (`studies/git17-wave251-landing-1212.md:329-336`); no local ref for this row in this clone; single landed squash (E6) at +343 | P (commits) + NIC (refs) | the seat committed before READY, and restated READY with measured outputs instead of editing after landing | every commit second and diff before the squash; the second commit's sha |
| E6 | Landed squash | `3eb76d1d51d256f59f47a4630099264a53a28045`, parent `f09ef1db116ea4823d77c787058433d3fd9689c6`, author == committer = landing bot, both 2026-12-12T22:25:37-05:00 = 2026-12-13T03:25:37Z, 1 file +343 -0 (`studies/git17-wave251-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | squash `3eb76d1`, done_at 2026-12-13T03:31:45Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 368 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `dd29198c4c3c354117d2aa9e8b1dd3ac981900bf` at `3eb76d1` == blob at HEAD for the wave251 file; `git merge-base --is-ancestor 3eb76d1 HEAD` exit 0 | M | the lander squashed exactly what the push carried; the +343 (vs quoted +342 first-add) is the restatement, landed intact | equality against the builder's pre-squash bytes (NIC, E4) |
| E9 | First-try / FIX | exactly 1 squash names the row (measured: `git log --all --grep=26121302362283bc2d \| wc -l` = 1); this brief relays no FIX and no BURST note for git17 — and this allocation itemises no FIX-round contrast row for any of the 23 seats | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX or failed pre-READY attempt that left no git trace and no relayed second; the bound is weaker than wave241's because no contrast chain is itemised here |
| E10 | Payload self-reference | correct again: payload lines 4-6 name the landing row `t_26121302362283bc2d` as "this row"; payload grep for the landing row id -> 4 hits (`studies/git17-wave251-landing-1212.md:6,27,300,329`) | M | identity resolves from the payload alone, agreeing with the squash subject | that any automated check enforced it (the gate reads hub notes, never payload text) |
| E11 | Latency legs | filing->READY 2042 s (34m02s); READY->squash 913 s (15m13s); squash->done 368 s (6m08s); READY->done 1281 s (21m21s); filing->done 3323 s (55m23s); shares of filing->done: pre-READY 61.45%, READY->done 38.55% | B + D + M | every priced leg is a point value (READY second relayed, squash clock measured, done_at relayed); the identity 913 + 368 = 1281 closes exactly | the split of filing->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this fill23 row) | done 03:31:45Z -> probe1 03:36:21Z (276 s, OPEN=0) -> probe2 03:39:10Z (445 s after done, 169 s after probe1, OPEN=0) -> this row filed 2026-12-13T03:42:21Z (D, digits `261213034221`) = 636 s after done, 191 s after probe2 | B + D | the fill23 wave was filed 191 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave255 position — 22 timed seats (brief READY/done clocks, tier B; lags recomputed)

Tier B READY seconds and `done_at` from this brief's allocation table; tier D
filing from row-id digits where used. Lags, spans and orderings are stdlib
`datetime` arithmetic recomputed this run, never inherited. The 22 below are the
timed allocated seats; git6 (done 03:32:48Z) relays no READY second and is
excluded from every timed span — the denominator is 22 of 23, stated wherever
a timed number is used. git32's READY (02:27:17Z, fill15, sha `8051b83c575f`
relayed) precedes the next READY by 2587 s and is a carryover into this drain,
not part of the 21-seat main cohort (READYs 03:10:24Z-03:12:49Z); both
denominators are quoted below.

| Pos (by done) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git17 | 03:10:24Z | 03:31:45Z | 1281 |
| 2 | git10 | 03:10:44Z | 03:31:48Z | 1264 |
| 3 | git50 | 03:10:49Z | 03:31:51Z | 1262 |
| 4 | git47 | 03:11:07Z | 03:31:55Z | 1248 |
| 5 | git33 | 03:11:22Z | 03:31:59Z | 1237 |
| 6 | git45 | 03:11:33Z | 03:32:09Z | 1236 |
| 7 | git35 | 03:11:37Z | 03:32:12Z | 1235 |
| 8 | git12 | 03:11:39Z | 03:32:16Z | 1237 |
| 9 | git32 | 02:27:17Z | 03:32:24Z | 3907 |
| 10 | git42 | 03:11:57Z | 03:32:26Z | 1229 |
| 11 | git19 | 03:12:10Z | 03:32:29Z | 1219 |
| 12 | git29 | 03:12:17Z | 03:32:31Z | 1214 |
| 13 | git13 | 03:12:21Z | 03:32:33Z | 1212 |
| 14 | git20 | 03:12:26Z | 03:32:35Z | 1209 |
| 15 | git16 | 03:12:29Z | 03:32:38Z | 1209 |
| 16 | git40 | 03:12:30Z | 03:32:40Z | 1210 |
| 17 | git9 | 03:12:32Z | 03:32:43Z | 1211 |
| 18 | git27 | 03:12:36Z | 03:32:51Z | 1215 |
| 19 | git38 | 03:12:37Z | 03:32:56Z | 1219 |
| 20 | git15 | 03:12:41Z | 03:32:59Z | 1218 |
| 21 | git14 | 03:12:42Z | 03:33:02Z | 1220 |
| 22 | git46 | 03:12:49Z | 03:33:04Z | 1215 |

Derived wave numbers (all stdlib, this run): READY span **2732 s**
(02:27:17Z git32 -> 03:12:49Z git46), done span **79 s**
(03:31:45Z-03:33:04Z on the timed seats; git6's 03:32:48Z sits inside it), span
difference **-2653 s** on all 22 timed seats. Median READY->done is 1219.5 s,
mean 1350.3 s, lag range 1209-3907 s — but the range and the span difference are
git32's alone: its READY precedes the cohort's earliest by 2587 s, and it flips
9th, contributing all 8 inversions against READY order. Excluding that one
carryover, the 21-seat main cohort runs READY span **145 s** -> done span
**79 s** = **-66 s**; median lag 1219 s, mean 1228.6 s, lag range 1209-1281 s
(72 s wide); done order equals READY order exactly (0 inversions). git17 is 1st
by done of all 23 (git6 flips 03:32:48Z, between git9 and git27), 2nd by READY
of 22 timed, 1st READY of the main cohort, and its 1281 s is the longest
main-cohort lag — because it READY'd first into a drain that flips in READY
order ~21 minutes later. That is the compression identity at its tightest yet
for this seat: compare wave251 (-843 s full / -380 s first-17) and wave247
(-137 s). The mean inter-done gap for the main cohort is 79/20 = 3.95 s.

## Findings

**F1 — READY->done is a point value this wave, and it closes exactly.** 1281 s =
READY->squash 913 s (B READY second to M squash clock) + squash->done 368 s (M
squash to B done_at). The identity needs the relayed READY second, which this
brief gives for git17; it does not need the READY sha, which this brief omits
for git17 (E4). The squash->done leg (368 s) is longer than wave251's audited
row (174 s) and wave247's (206 s) — the lander leg, not the seat leg, took the
extra time this wave.

**F2 — The priced leg is still the smaller leg; 61.5% of the row's life is
pre-READY.** Filing->READY is 2042 s of the 3323 s filing->done (E11).
READY->done at 1281 s is 38.55%. Neither headline alone is the row: filing->done
hides the landing leg, READY->done hides the wait. The split *inside*
filing->READY (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE / work) stays NIC
(E2): no second is relayed for git17, so no part of the 2042 s may be attributed
to seat work. The pre-READY share fell again for this seat's chain: wave241
87.3% -> wave247 74.7% -> wave251 65.7% -> this row 61.5%; but this wave both
legs grew in absolute terms (filing->READY 1486 s -> 2042 s, READY->done
775 s -> 1281 s) — the share fell because the landing leg grew faster, not
because the wait shrank. Quoting the share without the legs would misread this
wave as a wait improvement.

**F3 — Main-cohort flips run in exact READY order; lags fall by READY second
(-66 s), and the whole cohort's lags fit in 72 s.** Main-cohort READY span
145 s -> done span 79 s = -66 s, done order == READY order for all 21 seats.
Earliest READY git17 carries the longest main lag (1281 s), the last five
READYs (git9/git27/git38/git15/git14/git46) cluster at 1211-1220 s. Ranking
main-cohort seats by READY->done ranks them by READY time; the 72 s lag range
is the entire spread, so any per-seat speed reading inside the cohort is noise
under this wave's arithmetic. On the full 22 timed seats the span difference
(-2653 s) must never be quoted alone — see F4.

**F4 — One carryover dominates the full-timed span; quote both denominators.**
git32 READY'd at 02:27:17Z (fill15, sha relayed), 2587 s before git17's READY,
waited 3907 s, and flipped 9th (03:32:24Z). That single row is 2587/2732 = 94.7%
of the full READY span and all 8 order inversions. The full-timed numbers
(-2653 s, median 1219.5 s, mean 1350.3 s, range 1209-3907 s) and the
main-cohort numbers (-66 s, median 1219 s, mean 1228.6 s, range 1209-1281 s)
answer different questions: the first prices a drain that absorbed a stale
READY, the second prices this wave's own cohort. A wave report must name the
carryover and quote the cohort split, or the -2653 s reads as compression
evidence it is not.

**F5 — The READY sha improved to 2 of 23 seats; git17's sha still rests on
payload text alone, and one seat is untimed.** Wave241's brief relayed READY
second *and* sha. Waves 247/251 relayed seconds and no shas. This wave relays
shas for git10 (`b099be323ab1`) and git32 (`8051b83c575f`) — progress, but 21 of
23 rows still carry no sha, git17 among them. The sha chain for git17 therefore
rests on payload text (P, E4/E5: `db3d3f41`, 342-insertion first-add) against an
unresolvable object (M: `git cat-file` fatal). Blob equality at the squash (E8)
proves the lander carried the payload intact; it cannot retro-prove that the
hub READY note named `db3d3f41`. git6 relays a done second (03:32:48Z) and no
READY second, so the timed denominator is 22 of 23. Relay the sha with the
second on every row — the brief now proves the lander has both — and a READY
second (or a stated none) for every seat, or future audits carry a P-tier E4
and a partial denominator by construction.

**F6 — Payload self-reference is correct again; the gate still cannot see it
(E10).** The wave251 payload names its landing row correctly (4 hits, lines
6/27/300/329), the third consecutive wave on this seat (after wave247's payload,
graded wave251 F6). Nothing enforces it: the gate reads hub notes, never payload
text (`superleader/land_gate.py` `decide()`), so a correct header is seat
discipline, not a checked invariant.

**F7 — First-try in the bounded sense: zero FIX rounds in evidence, interior
unclocked, no contrast row.** Exactly one squash names this row (E6/E9), and
this brief relays no FIX for git17. But the bound stays weaker than wave241's:
that brief itemised git23's full FIX -> re-READY chain in the same table,
proving the brief names FIX rounds when they exist; this brief itemises no such
chain for any seat, so silence here proves less. Honest grade: "FIX rounds: none
in evidence; pre-READY interior NIC" — never bare "first-try" (E2).

**F8 — Zero was confirmed twice, then refilled fast (E12).** Both probes read
OPEN=0 for every seat, identical (03:36:21Z, 276 s after git17's done;
03:39:10Z, 445 s after done). This fill23 row was filed 191 s after the second
probe (636 s after git17's done). The batch-plus-two-probes shape is the same
recovery unit graded in wave238, wave241, wave247 and wave251: price the wave,
confirm with two probes, refill in one ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or stop a misreading), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 = a
habit the fleet already has), **C4** no invented data (brackets/NIC where clocks
miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote both span differences with denominators before any wave255 lag comparison: main cohort -66 s on 21 timed seats (79 s - 145 s, flips in exact READY order, lags 1209-1281 s) and full-timed -2653 s on 22 (one carryover git32, READY 2587 s early, flip 9th) — so git17's 1281 s (1st READY of the cohort, longest main lag, 1st done) is position arithmetic, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha with the READY second on every fill brief — this wave proved the lander has both (git10/git32 shas relayed) yet 21 of 23 rows carry none, git17's resting on payload text alone (P-tier `db3d3f41`, object absent); relay a READY second (or a stated none) for every seat (git6 is untimed here).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Report the pre-READY share beside READY->done with both legs in seconds (61.5% here: 2042 s of 3323 s; share fell 87.3% -> 74.7% -> 65.7% -> 61.5% across this seat's chain while both legs grew this wave — 1486 s -> 2042 s and 775 s -> 1281 s), with the filing->READY interior labelled NIC.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Split a carryover READY out of a wave's timed table before quoting span, median or mean: git32 alone is 94.7% of the READY span and all 8 inversions (3907 s lag vs a 1209-1281 s cohort) — quote it as its own line, as wave251 split its late pair.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Keep the payload-header grep before READY (held three waves running on this seat: wave251 payload names its landing row 4 times) and grade first-try in the bounded form ("FIX rounds: none in evidence" + interior NIC) — the gate reads hub notes, never payload text, and this brief itemises no FIX contrast.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -66 s main-cohort span
difference (and the 21-of-23 / 22-of-23 denominators, carryover named) before
any wave255 lag, because at an exact READY-order flip the 1281 s -> 1209 s lag
fall is arithmetic, and git17's 1281 s means nothing until that is said.** Rule 2
lands next: the lander demonstrably holds the shas this wave, so relaying them
for all 23 is a brief-format change, not new measurement. Rule 3 keeps the
pre-READY wait visible beside the landing headline — and this wave, both legs
in seconds, because the share alone would have hidden that both legs grew.
Rule 4 stops a single stale READY dominating a wave's span arithmetic. Rule 5
is the cheapest hygiene in the table (one grep before READY, three waves
proven on this seat's payloads).

### First executable step (follow-up builder row)

1. **Red first:** a fixture wave report asserting it prints, per wave, the timed
   denominator (READY-timed seats of N), any untimed seats by name, carryover
   READYs (READY second more than, say, 600 s before the cohort's earliest),
   READY span, done span, their difference for the full timed set and for the
   main cohort, and whether done order equals READY order in each; and refuses
   a per-seat READY->done ranking when a span difference is negative without
   printing the difference beside it. Watch it fail today: no in-tree reporter
   prices a wave's spans from relayed clocks (`studies/` holds studies, not
   the reporter).
2. **Wire rules 1+2:** at each burst_lander pass / fill-brief emission, relay
   per row the READY second *and* sha (sha from the READY note), a READY second
   for every seat (or an explicit none), the squash sha/at; emit both span
   differences with the done list, naming any carryover.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave, the
   report prints both span differences, the flip orders and the denominators,
   and no seat is ranked by raw READY->done alone.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within 2 y,
proven math any age flagged and not counted. All dated sources below are fleet
artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill23 brief (row t_261213034221b26213): audited row done 03:31:45Z, SEEN+READY 03:10:24Z (no sha relayed for git17; shas relayed for git10/git32 only), 23 allocations (22 READY seconds, git6 done-only), probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167 (cycle255) | 2026-12-13 | row `t_261213034221b26213` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F1, F4, F5, F7, F8; wave table |
| S2 | git replay this session at HEAD `d55de4eb`: squash `3eb76d1d51d256f59f47a4630099264a53a28045` (parent `f09ef1db116e`, both stamps 2026-12-12T22:25:37-05:00 = 2026-12-13T03:25:37Z, 1 file +343), blob `dd29198c4c3c` == HEAD blob, ancestor exit 0, builder sha `db3d3f41` fatal, exactly 1 squash names the row | 2026-12-13 | `git show -s 3eb76d1` (this checkout) | Tool/data, within 60 d | E5/E6/E8/E9; F1, F7 |
| S3 | method + payload: the audited row's own landed payload — `studies/git17-wave251-landing-1212.md` (squash `3eb76d1`, study date 2026-12-13): lines 4-6 name the landing row, READY section `:329-336` quotes builder sha `db3d3f41` and the 342-insertion first-add, its wave251 span method reused and extended here | 2026-12-13 | `studies/git17-wave251-landing-1212.md` lines 4-6, 329-331 | Method, within 2 y | E4/E5/E10; F5, F6 |
| S4 | method + predecessor payload: `studies/git17-wave247-landing-1212.md` (squash `2c82c76`, 2026-12-13T02:26:45Z, study date 2026-12-13): the chain's prior point-value audit | 2026-12-13 | `studies/git17-wave247-landing-1212.md` (commit `2c82c76`) | Method, within 2 y | E10; F2, F6, F7 |
| S5 | method: wave247 sibling audit — `studies/git11-wave247-landing-1212.md` (study date 2026-12-13): same lander, READY->squash / squash->done split and -137 s span arithmetic for that wave | 2026-12-13 | `studies/git11-wave247-landing-1212.md` | Method, within 2 y | F1 band; F3 |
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

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave255-landing-1212.md`
  -> **32** (>= 5 required, Done-when 1; checker sub-agent measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git17-wave255-landing-1212.md`
  -> exit 0, `dated=27`, oldest within threshold, no STALE line (checker
  sub-agent measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed**
  (exit 0, checker sub-agent measured this session; this study adds one
  markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213034221b26213`; sha
`a6dbc6e10172b235abea30ab90513bbc94b4c4f2` — the commit that first added this
file alone (one file, 362 insertions). CHECK output: brief CHECK **32** >= 5 required; freshness exit
0 `dated=27` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed**
(exit 0). This second commit restates that sha with the measured outputs
(Done-when 3). Audited row's landed squash
`3eb76d1d51d256f59f47a4630099264a53a28045` (git-measured, ancestor of HEAD,
blob-equal).

## FILES

- studies/git17-wave255-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit (`git diff --stat` measured 2026-12-13: 1 file,
  1 insertion, 1 deletion), left uncommitted and never staged by this row.
