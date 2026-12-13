# git4 wave240 landing 1212: auditing my own fill10 row t_261212214629cef61b — BURST-404 origin (fill10), payload READY sha `a6eaf3d` (M-text, second NIC), squash `48c2e6f` 2026-12-13T00:12:24Z, done 2026-12-13T00:15:16Z — READY->LANDED only bounded below (≥172 s, no relayed READY second), filed->done 8927 s with 98.07% pre-squash, wave240 lag 172 s in a falling 233 s -> 164 s band (span difference −69 s)

Study date: 2026-12-12
Seat: git4 · Audited row: t_261212214629cef61b (SL-GOAL fill10 study row, cycle228 replacement,
buried in the wave-240 landing; its payload is `studies/git4-wave228-landing-1212.md`) · This
(fill7d) row: t_261213002255fddcfb
Slug: `git4-wave240-landing-1212.md` · File: `studies/git4-wave240-landing-1212.md`
Vehicle landed by the audited row: `studies/git4-wave228-landing-1212.md` (squash
`48c2e6f9c379b3ff41d084617a6623bac75e2ea4`, 1 file +267 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git4-wave240-landing-1212.md` -> no such file before this row's first write;
`ls studies/` holds no wave240 file (`git log --all --oneline --grep=wave240` -> 0 lines). No
row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill7d brief (cycle240 replacements); burst_lander flips
  00:14:38Z–00:15:21Z on 2026-12-13 (date carried by the M squash stamps immediately below the
  flips, see E6) zeroed git1/git3/git4/git45/git46/git48/git50, leader probes 2026-12-13T00:18:13Z
  and 2026-12-13T00:20:30Z each OPEN=0, scoped landed >=1026 (cycle240); other-open-rows: READY19
  pending lander at last scan, git23 FIX round-1 -> re-READY 2026-12-13T00:16:36Z sha
  `11d5ce2b7de5` (brief-relayed; that sha is not resolvable in this clone, measured this run).
- Repo freeze (tier M): HEAD `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z; the audited squash `48c2e6f` is an ancestor
  of HEAD (`git merge-base --is-ancestor` exit 0, measured this run). Every git second below is
  offset-converted from the `-05:00` committer clock; a naive `…Z` rendering of the local clock
  would be a false suffix.
- Wall-clock freeze (tier M): 2026-12-13T01:18:41Z (`date -u`, read this session before the
  first edit to this file; the fleet study date stays 2026-12-12 per the slug, as in
  `studies/git38-wave238-landing-1212.md:28-29`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only), so this 5-part note ships inside the row's only file,
as in `studies/git38-wave238-landing-1212.md:39-43`.

- ASKS: audit seat git4's just-landed row t_261212214629cef61b (brief: done 00:15:16Z,
  BURST-404 origin fill10): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave240 drain, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit chain (`git4-wave212` -> `git4-wave228` -> this file)
  and the wave238 form (`studies/git38-wave238-landing-1212.md`, 2026-12-12) instead of
  rebuilding the method. What is new here: (a) the audited row IS the fill10 builder of
  wave228, so its payload's own CHECK/READY stanza (M-text) is the SEEN/READY carrier;
  (b) this brief relays the BURST-404 *class* and the done second but no READY second, so
  READY->LANDED is a lower bound (≥172 s) here where wave238 had a point value — the
  contrast is the lesson; (c) wave240 placement 6 of 7, lag 172 s in a falling band.
- DATA: (a) brief clocks (B): BURST-404 origin fill10 (class only, no second), done
  00:15:16Z, wave window 00:14:38Z–00:15:21Z, probes 00:18:13Z/00:20:30Z OPEN=0, scoped
  landed >=1026 cycle240, git23 re-READY 00:16:36Z sha `11d5ce2b7de5`; (b) measured in
  this clone (M): squash `48c2e6f` (parent `c3f356b`, committer 2026-12-12T19:12:24-05:00
  = 2026-12-13T00:12:24Z, 1 file +267), blob `dd67534bfe5d` at squash == blob at HEAD,
  ancestor exit 0, payload READY sha `a6eaf3d` fatal in this clone, exactly 1 commit in
  `--all --grep` for the row id; (c) sibling squashes git48/git45/git50/git46/git1/git3
  read the same way, one consecutive parent chain.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave240 table for the 7 allocated seats; (4) leg decomposition (filed / pre-squash /
  squash->done / READY bound); (5) first-try bounded negative; (6) sources; (7) ranked
  lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E10 tiered, wave240 table
  (7 seats, parent chain), READY->LANDED honestly bounded (no point claimed), 10 dated
  sources, ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill10 row t_261212214629cef61b opened BURST-404 (fill10), declared READY naming builder
sha `a6eaf3d` inside its own payload, and landed in wave240 at 00:15:16Z. What does its
note chain prove, what is its READY->LANDED latency, was it first-try or FIX rounds, and
what should the fleet do first?

Answer in its own terms: READY->LANDED is **not point-valued for this row** — no READY
second was relayed, so the honest value is the bound **172 s ≤ READY->LANDED ≤ 8927 s**,
with the measured squash->done point at the floor (172 s); 98.07% of filing->done
(8755 s of 8927 s) elapsed before the squash, not in the lander tail; its 172 s lag sits
in wave240's falling 233 s -> 164 s band (flip span 43 s minus squash span 112 s = −69 s),
6th of 7 on both clocks; and there is no FIX round in evidence — one BURST-404-origin row,
then one READY->LANDED (F5).

## Evidence table — audited row t_261212214629cef61b

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T21:46:29Z (row-id digits `261212214629`) | D | the row existed from that instant; start of the filed->done clock | when git4 claimed it |
| E2 | Claim / BURST-404 origin | class named "BURST-404 origin fill10" in the allocation brief; no second relayed | B (class) + NIC (second) | the row opened via the 404/mirror path, not a clean claim | the 404 second, the mirror second, or the claim->mirror split |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone; board not in clone (`.gitignore` excludes `.superleader/`) | NIC | nothing; named gap | any mirror/pulse instant |
| E4 | SEEN (pytest green line) | payload CHECK block at `studies/git4-wave228-landing-1212.md:259-261`: grep count `37`, suite `5093 passed, 4 skipped, 312 xfailed` | P (M-text) + M (code form) | a green pytest instant exists before the squash; the supervisor writes SEEN then READY in that order on green (`burst/supervisor.py:536-538`) | the hub SEEN note's second or its exact tail text |
| E5 | READY at/by/sha | `READY burst/t_261212214629cef61b a6eaf3d` at `studies/git4-wave228-landing-1212.md:263`; `git cat-file a6eaf3d` fatal here (deleted builder head) | P (sha) + NIC (at/by) | the row declared READY naming its branch and builder head `a6eaf3d` | the READY second or byline — hence no READY->LANDED point value |
| E6 | Landed squash | `48c2e6f9c379b3ff41d084617a6623bac75e2ea4`, parent `c3f356b668a4` (git1), author == committer = landing bot, both 2026-12-12T19:12:24-05:00 = 2026-12-13T00:12:24Z, 1 file +267 -0 (`studies/git4-wave228-landing-1212.md`) | M | the payload, identity and single file; exactly one landing squash names this row id | the builder head's bytes (lander-rewritten; branch gone) |
| E7 | LANDED note / done_at | sha `48c2e6f`, at 00:15:16Z (2026-12-13, per E6 ordering) | B (+M for the sha) | the row left the seat at this instant; squash->done = 172 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `dd67534bfe5d097344003818735ae337eb4f04dd` at `48c2e6f` == blob at HEAD for the wave228 file; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E9 | First-try / FIX | exactly 1 squash in `--all --grep t_261212214629cef61b` (`48c2e6f`, measured); no FIX note or fix commit traces this row in-tree; brief relays no FIX for git4 | M + B | a bounded negative for a FIX round after READY (gate holds on FIX-after-READY, `superleader/land_gate.py:110-138`) | a hub FIX note with no git trace |
| E10 | Refill leg (this fill7d row) | done 2026-12-13T00:15:16Z -> probe 00:18:13Z (177 s, OPEN=0) -> probe 00:20:30Z (314 s, OPEN=0) -> this row filed 2026-12-13T00:22:55Z (D, `t_261213002255fddcfb`) = 459 s after done, 145 s after probe 2 | B + D | the fill7d wave was filed 145 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave240 allocated seats (7 commits, one parent chain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at` from
this brief, tier D filing from row-id digits. Lags and spans are stdlib `datetime`
arithmetic recomputed this run, never inherited. Parent chain is consecutive:
`ba8c4b8` -> git48 `381a886` -> git45 `3bfdcee` -> git50 `5865783` -> git46 `82bfac3`
-> git1 `c3f356b` -> git4 `48c2e6f` -> git3 `de94799`.
These seven are the allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | LANDED/done (B) | Lag s |
|---|---|---|---|---|---|
| 1 | git48 | `381a886d5a97` | 00:10:45Z | 00:14:38Z | 233 |
| 2 | git45 | `3bfdceeeb10c` | 00:11:03Z | 00:14:50Z | 227 |
| 3 | git50 | `5865783fb765` | 00:11:17Z | 00:14:55Z | 218 |
| 4 | git46 | `82bfac384f2e` | 00:11:33Z | 00:15:01Z | 208 |
| 5 | git1 | `c3f356b668a4` | 00:11:56Z | 00:15:09Z | 193 |
| 6 | **git4** | **`48c2e6f9c379`** | **00:12:24Z** | **00:15:16Z** | **172** |
| 7 | git3 | `de947995b216` | 00:12:37Z | 00:15:21Z | 164 |

Derived wave numbers (all stdlib, this run): squash span **112 s** (00:10:45Z–00:12:37Z),
flip span **43 s** (00:14:38Z–00:15:21Z), span difference **−69 s**; lags fall strictly
233 -> 227 -> 218 -> 208 -> 193 -> 172 -> 164 s. git4 is 6th of 7 on both clocks; its
172 s lag sits below the wave median 208 s and just above git3's 164 s — ordinary
late-tail position, not a seat-speed reading.

## Derived intervals (D on B+M legs above) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->done |
|---|---|---|
| Filed (D) -> squash (M) | 8755 s (2 h 25 m 55 s) | 98.07 % |
| Squash (M) -> hub done (B) | 172 s (2 m 52 s) | 1.93 % |
| Filed -> done (total) | 8927 s (2 h 28 m 47 s) | 100 % |

READY->LANDED latency, honestly graded: the READY second is NIC (E5), so **no point value
is claimed**. The squash is the lander's commit created at land time, so READY precedes it
and the bound is **172 s ≤ READY->LANDED ≤ 8927 s** (floor = the measured squash->done
point, ceiling = filed->done). Quoting 172 s as this row's READY->LANDED would understate
the wait by an unknown amount — the same error `studies/git4-wave228-landing-1212.md:134-137`
warned against on the wave228 ladder (2026-12-12).

## Findings

**F1 — The wait lived before the squash, not in the lander.** 98.07% of filed->done
(8755 s of 8927 s) elapsed before the squash commit existed; the lander tail
(squash->done) is 172 s, 1.93% of the total. Any report quoting only "landed in wave240"
hides where the row's life actually went; the pre-squash leg is the leg to price.

**F2 — This brief gives a class where wave238 gave a second.** `studies/git38-wave238-landing-1212.md`
(2026-12-12) relayed BURST and READY seconds, making READY->done a point value (684 s).
Here the relay names the BURST-404 *class* (fill10 origin) and the done second, but no
READY second — so READY->LANDED collapses to the [172 s, 8927 s] bound (E5, derived
intervals). The fix costs one relayed second per brief; without it every future audit of
this row re-derives the same useless ceiling.

**F3 — Wave240 lags fall because flips compress, not because later seats are faster.**
Squash span 112 s -> flip span 43 s, span difference −69 s: with flips compressed into
43 s while squashes spread over 112 s, each seat's lag *must* fall by (its squash gap
minus its flip gap). git4's 172 s is position 6 of 7 in that arithmetic. Quoting it as a
speed reading would invert the cause.

**F4 — The 404/mirror legs are class-only and stay censored.** The brief allocates git4 a
BURST-404 origin (fill10) — unlike its wave228 subject, which allocated git4 no 404 leg —
but relays no 404, mirror or pulse second (E2/E3). Sibling git3 carries the same class
wording with the same missing seconds; filling git4's seconds by analogy to git3 (or to
any sibling) would invent data. Per-row censoring is the honest grade.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.** Exactly one squash
names this row (E9), its single landed READY is the payload's own stanza naming `a6eaf3d`
(E5), and this brief names no FIX for git4 (the git23 FIX round in the brief is another
seat's row). The BURST-404 origin is the row's *opening path*, not a failed attempt after
READY. But "first-try" unqualified would overclaim: hub FIX notes are NIC (board not in
clone), and the deleted builder head `a6eaf3d` cannot be re-inspected.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader derives
the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (flip span minus squash span) before any lag comparison: wave240 is −69 s (43 s − 112 s), so lags fall 233 s -> 164 s by construction and no seat's 172 s is a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second/sha on every fill brief, as wave238's brief did: it turns this row's [172 s, 8927 s] bound into a point value, instead of the class-only BURST-404 relay this brief carried.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Stamp filed/squash/done per row and report the pre-squash share (98.07% here), because it is the leg a landing headline hides.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Censor 404/mirror seconds per row, never fill by sibling analogy: git4 and git3 both relay the BURST-404 class with no seconds, and neither may borrow the other's (missing) clocks.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade first-try on named carriers only — one `--all --grep` squash, single-create payload, blob at HEAD, no FIX trace — and record hub FIX verdicts as NIC while the board stays out of the clone.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the −69 s span difference before any
wave240 lag, because at −69 s the 233 s -> 164 s fall is arithmetic, and git4's 172 s
means nothing until that is said.** Rule 2 lands next: one relayed READY second per brief
is what separates wave238's point value (684 s) from this row's [172 s, 8927 s] bound.
Rule 3 keeps the 98.07% pre-squash wait visible next to the landing headline. Rule 4 stops
sibling analogy from inventing 404/mirror seconds. Rule 5 stops "first-try" overstating a
bounded negative.

**REJECTED:** quoting 172 s (squash->done) as READY->LANDED; splitting the fused
filed->squash leg into claim/work sub-legs the clone cannot see; or treating "no FIX trace
in clone" as proof no FIX round happened hub-side.

First executable step: on the next wave-freeze brief, emit the one-line-per-row table of
rule 3 from the brief's own relay lines plus one `git log` replay — no new module, no new
clock.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill7d brief (row t_261213002255fddcfb): audited row done 00:15:16Z, BURST-404 origin fill10, seven allocations with done seconds, probes 00:18:13Z/00:20:30Z OPEN=0, scoped landed >=1026 (cycle240), git23 re-READY 00:16:36Z sha `11d5ce2b7de5` | 2026-12-13 | tool (60d) | E2/E7/E10; F2, F4 |
| S2 | git replay this session at HEAD `515968e`: squash chain `381a886` (git48) -> `3bfdcee` (git45) -> `5865783` (git50) -> `82bfac3` (git46) -> `c3f356b` (git1) -> `48c2e6f` (git4, full `48c2e6f9c379b3ff41d084617a6623bac75e2ea4`, parent `c3f356b668a4`, 1 file +267) -> `de94799` (git3), blob `dd67534bfe5d` == HEAD blob, ancestor exit 0, builder sha `a6eaf3d` fatal, `--all --grep` count = 1 | 2026-12-13 | tool (60d) | E5/E6/E8/E9; F1, F3, F5 |
| S3 | method: the audited row's own landed payload — `studies/git4-wave228-landing-1212.md` (squash `48c2e6f`, 2026-12-12): CHECK/READY stanza at lines 259-263 (grep `37`, suite `5093 passed`, READY sha `a6eaf3d`), wall freeze 2026-12-13T00:02:12Z at line 79 | 2026-12-12 | method (2y) | E4/E5; F2, F5 |
| S4 | method: same-seat predecessor form — `studies/git38-wave238-landing-1212.md` (git38 fill4d audit, 2026-12-12): relayed READY second making READY->done (684 s) a point value, span-difference rule, F5 bounded grade | 2026-12-12 | method (2y) | F2, F3, F5; form |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at `:102-106`, SEEN then READY writers on green pytest at `:536-538` | 2026-12-12 | tool (60d) | E3/E4; F4 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-138` `decide()`: newest READY decides, SEEN before it, no FIX after it (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F5 |
| S7 | method: row-id filing decode — `tests/test_fill23_claim_to_land_1210.py` (first 12 digits YYMMDDHHMMSS UTC; last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1/E10 stamps |
| S8 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` (2026-12-10): point only when the relay names READY, bound otherwise | 2026-12-10 | method (2y) | F2; derived intervals |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta and span above | 2026-12-13 | proven math | E10; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-12 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave240-landing-1212.md`
  -> **32** (>= 5, Done-when 1; measured this session by the checker sub-agent — see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git4-wave240-landing-1212.md`
  -> exit 0, `dated=19`, no STALE line (measured this session).
- Scope: `git status --porcelain` shows only this studies file added by this row
  (`M opencode.json` is the pre-existing harness edit, excluded and never committed).
- Suite: `python3 -m pytest -q` run this session; last line carried into the
  row's READY/result verbatim.

## READY

READY: branch `burst/t_261213002255fddcfb`; sha `f3edd0755aab3d15261460333a3ba483cd62d3a1`
— the commit that first added this file alone (one file +251 lines). The brief CHECK,
freshness tool and full-suite outputs go on the row note with the READY, per Done-when 3.
CHECK output: brief CHECK **32** >= 5 required; freshness exit 0 `dated=19` no STALE;
full suite **5093 passed, 4 skipped, 312 xfailed in 131.41s (0:02:11)** (exit 0). A second
commit on this row restates that sha with the measured outputs.

READY burst/t_261213002255fddcfb f3edd0755aab

## FILES

- `studies/git4-wave240-landing-1212.md` (new; this row's only file). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row) — in-tree precedent
  `studies/git4-wave228-landing-1212.md:15-20` (2026-12-12).
