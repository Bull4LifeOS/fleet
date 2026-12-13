# git45 wave240 landing: audited row t_261212214644107a52 squash `3bfdcee` 2026-12-13T00:11:03Z (M), done 00:14:50Z (B), lag 227 s — READY->done 1061 s as a B+B point (READY 2026-12-12T23:57:09Z sha `f1182bb39939`, B; split M+B 834 s + 227 s closes exactly), first-try-visible, filing->done 8886 s with 88.1% before READY; wave240 lags fall 233 s -> 164 s on a -69 s span difference (flip span 43 s minus squash span 112 s), so position is arithmetic, not seat speed

Study date: 2026-12-13
Seat: git45 · Audited row: t_261212214644107a52 (SL-GOAL fill10 study row, cycle228;
its payload is `studies/git45-wave228-landing-1212.md`, the seat's previous cut) ·
This (fill7d) row: t_26121300225748658e
Slug: `git45-wave240-landing-1212` · File: `studies/git45-wave240-landing-1212.md`
Vehicle landed by the audited row: `studies/git45-wave228-landing-1212.md`
(squash `3bfdcee`, 1 file +451 -0)

## Stand-down (Done-when 0, measured 2026-12-13T01:18:36Z this run)

`test -e studies/git45-wave240-landing-1212.md` -> ABSENT before this row's first
write; `git log --all --oneline -- studies/git45-wave240-landing-1212.md` -> 0 lines.
No row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill7d brief (cycle240 replacements);
  burst_lander landed git rows (done_at 00:14:38Z-00:15:21Z) zeroing seven seats
  (git1, git3, git4, git45, git46, git48, git50); leader probes 2026-12-13T00:18:13Z
  and 2026-12-13T00:20:30Z each OPEN=0; scoped landed >=1026 (cycle240); other open
  rows: READY19 pending lander at last scan, git23 FIX round-1 -> re-READY 00:16:36Z
  sha `11d5ce2b7de5`. Allocation for this seat: audited row done 00:14:50Z,
  "(SEEN+READY in todo 23:57:09Z sha f1182bb39939) [fill10]".
- Repo freeze (tier M): HEAD `515968e353b54325358e1757e39c21c7df61283f`
  (committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z, git44's fill5d
  study); the audited squash `3bfdcee` is an ancestor of HEAD
  (`git merge-base --is-ancestor`, exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:18:36Z (`date -u`, read this session
  before the first edit to this file).
- Audited row's clocks: filed 2026-12-12T21:46:44Z (D); pickup 23:02:22Z (R at its
  own cut, P here — the worktree reflog is gone from this clone); SEEN+READY
  relayed conjointly at 23:57:09Z (B); squash 2026-12-13T00:11:03Z (M); done
  00:14:50Z (B).
- This row's clocks: filed 2026-12-13T00:22:57Z (D, row-id digits
  `261213002257`); 487 s after the audited row's done, 147 s after probe 2.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a
landed file in this clone. **R** = reflog at that row's own cut. **NIC** = not in
clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/`
holds `study_freshness_check.py` only), so this 5-part note ships inside the row's
only file, as in `studies/git45-wave228-landing-1212.md:11-18`; no claim is made
that the named door test passes.

- ASKS: audit my own just-landed row t_261212214644107a52 — note chain
  (claim/BURST-404 -> BRIEF-MIRROR/SEEN -> READY at/by/sha -> LANDED sha/at),
  READY->LANDED latency, first-try or FIX-rounds, its place in the wave240 drain,
  then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row
  ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave175 -> wave204 -> wave216 ->
  wave228 -> this file) instead of rebuilding the method. What is new here: (a)
  the brief relays the READY second, so READY->done is a B+B point value (1061 s)
  whose M+B split (834 s + 227 s) closes exactly — wave228 could only bracket
  [150 s, 554 s]; (b) the full seven-seat wave240 squash series is git-measured
  (M) in one consecutive parent chain, giving a -69 s span difference; (c) the
  refill leg is measured to this row's own filing (487 s after done).
- DATA: (a) brief clocks (B): SEEN+READY 23:57:09Z sha `f1182bb39939`, done
  00:14:50Z, wave done_at 00:14:38Z-00:15:21Z, probes 00:18:13Z/00:20:30Z OPEN=0,
  scoped landed >=1026 cycle240, git46 sibling READY 00:04:21Z; (b) measured in
  this clone (M): squash `3bfdcee` (parent `381a886` = git48, author == committer
  = landing bot, both 2026-12-12T19:11:03-05:00 = 2026-12-13T00:11:03Z, 1 file
  +451), blob at `3bfdcee` == blob at HEAD, ancestor exit 0, builder sha
  `f1182bb39939` absent (`git cat-file` fatal), exactly 1 commit in `--all` names
  the row; (c) payload-quoted (P): pickup 23:02:22Z (R at its cut) and the
  readable-brief chain shape.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell; (3) wave240 table for the seven allocated seats from the parent chain;
  (4) READY->done point with identity closure; (5) first-try bounded negative;
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite via checker.
- DONE-10/10: stand-down measured, evidence table tiered, wave240 table (7 seats,
  parent chain), READY->done 1061 s point-valued with split closure, >=5 dated
  sources, ranked conclusion (first = do first), only this file added.

## Question

My fill10 row t_261212214644107a52 — the row that wrote this seat's wave228 study —
landed in wave240 at 00:14:50Z. What does its note chain prove, is READY->LANDED
measurable this time, was it first-try, where does it sit in the seven-seat drain,
and what should the fleet do first?

Answer in its own terms: READY->done is a point value this cut — 1061 s from the
brief-relayed READY second (23:57:09Z) to the brief-relayed done (00:14:50Z) —
because the mid-instant squash is git-measured (00:11:03Z) and the split closes:
834 s + 227 s = 1061 s. But 88.1% of the row's 8886 s life elapsed before READY,
and its 227 s lag is second position in a wave whose lags fall 233 s -> 164 s by
span arithmetic. No FIX round is in evidence.

## Evidence table — audited row t_261212214644107a52

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T21:46:44Z (row-id digits `261212214644`) | D | the row existed from that instant | when git45 claimed it |
| E2 | Claim / pickup | worktree created 23:02:22Z = 4538 s after filing (reflog at its own cut, quoted in `studies/git45-wave228-landing-1212.md:142-145`; absent in this clone now) | P (+ R at its cut) | the seat opened the row by 23:02:22Z; dispatch wait 4538 s (1h15m38s), inside wave228's slow-cluster band | the hub claim note's second (NIC); why the wait |
| E3 | BURST-404 / BRIEF-MIRROR leg | none recorded: the fill10 brief arrived readable (chain-shape note, `studies/git45-wave228-landing-1212.md:181-185`) | P | no mirror wait on this row's chain | anything about the BURST rows the same brief names as claimed-stuck |
| E4 | SEEN note | separate instant n/p; relayed conjointly with READY at 23:57:09Z ("SEEN+READY in todo 23:57:09Z") | B (conjoint) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); same-second posting is the code's normal shape | SEEN's own second or its pytest tail text (hub-side only) |
| E5 | READY note | at 2026-12-12T23:57:09Z, sha `f1182bb39939` | B (at/sha) | a READY naming a builder sha was posted at that second, per the brief allocation | the builder tip's bytes: `git cat-file f1182bb39939` is fatal here; the branch is pruned |
| E6 | Builder commits | exactly 1 commit in `git log --all --grep=t_261212214644107a52` (the squash, E7) | M | no second landed commit names this row | the builder's pre-squash commit count/seconds (branch pruned; lander rewrites) |
| E7 | Landed squash | `3bfdceeeb10c66d1d14e339a125b48734718d6ff`, parent `381a886` (git48), author == committer = landing bot, both 2026-12-12T19:11:03-05:00 = 2026-12-13T00:11:03Z, 1 file +451 -0 (`studies/git45-wave228-landing-1212.md`) | M | the row's payload, identity, single file, and position 2 of 7 in the parent chain | the builder head; the push instant |
| E8 | Squash equivalence | blob `d9b285270cfe…` at `3bfdcee` == blob at HEAD for the wave228 file; `git diff 3bfdcee HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-rewrite bytes (pruned) |
| E9 | LANDED note / done_at | sha `3bfdcee`, at 2026-12-13T00:14:50Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 227 s | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 squash names the row (E6/E7); this fill7d brief relays no FIX for git45; no BURST stall relayed either (E3) | M + B | a bounded negative for a FIX round (the gate holds on FIX-after-READY, `superleader/land_gate.py:110-138`) and for a stall-recovery round in evidence | a hub FIX note with no git trace |
| E11 | Derived intervals | filed->pickup 4538 s; pickup->READY 3287 s; READY->squash 834 s; squash->done 227 s; READY->done 1061 s; filed->done 8886 s | D + P + B + M | READY->done is a point value with exact split closure (834 + 227 = 1061); pre-READY share 88.1% | the split of pickup->READY into work/push (NIC) |
| E12 | Refill leg (this fill7d row) | done 00:14:50Z -> probe 00:18:13Z (203 s, OPEN=0) -> probe 00:20:30Z (340 s, OPEN=0) -> this row filed 00:22:57Z (D) = 487 s after done, 147 s after probe 2 | B + D | the fill7d wave was filed 147 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave240 position — seven allocated seats (one consecutive parent chain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B
`done_at`/READY seconds from this brief, tier D filing from row-id digits. Parent
chain is consecutive: `ba8c4b8` (feed) -> git48 `381a886` -> git45 `3bfdcee` ->
git50 `5865783` -> git46 `82bfac3` -> git1 `c3f356b` -> git4 `48c2e6f` -> git3
`de94799`. These seven are the allocated zeroed seats, not a claimed complete
wave census.

| Pos | Seat | Filed (D) | Squash (M) | READY (B) | Done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---:|---:|
| 1 | git48 | 22:33:19Z | 00:10:45Z | n/p | 00:14:38Z | 233 | n/p |
| 2 | **git45** | **21:46:44Z** | **00:11:03Z** | **23:57:09Z** | **00:14:50Z** | **227** | **1061** |
| 3 | git50 | 21:32:25Z | 00:11:17Z | n/p | 00:14:55Z | 218 | n/p |
| 4 | git46 | 22:05:23Z | 00:11:33Z | 00:04:21Z | 00:15:01Z | 208 | 640 |
| 5 | git1 | 23:40:25Z | 00:11:56Z | n/p | 00:15:09Z | 193 | n/p |
| 6 | git4 | 21:46:29Z | 00:12:24Z | n/p | 00:15:16Z | 172 | n/p |
| 7 | git3 | 22:19:24Z | 00:12:37Z | n/p | 00:15:21Z | 164 | n/p |

Derived wave numbers (stdlib `datetime`, this run): squash span **112 s**
(00:10:45Z-00:12:37Z), flip span **43 s** (00:14:38Z-00:15:21Z), span difference
**-69 s**; lags fall strictly 233 s -> 227 s -> 218 s -> 208 s -> 193 s ->
172 s -> 164 s (mean 202.1 s). git45's lag is position 2 of 7 by construction:
each seat's lag is the accumulated flip gap minus squash gap in the same order.

## Findings

**F1 — READY->done is a point value this cut, and the identity closes (E11).**
Wave228, audited by this very row, shipped a band [150 s, 554 s] because the READY
second was NIC. Here the brief relays it, so READY->done = 1061 s is arithmetic on
two relayed seconds plus one measured squash, and the split 834 s (READY->squash)
+ 227 s (squash->done) reproduces it exactly. The closure is the honesty check: a
relayed READY second that collided with the squash clock would break the sum.
Wave238 (`studies/git38-wave238-landing-1212.md`) first carried a point READY leg;
wave240 confirms the form on a second seat with a different relay shape
("SEEN+READY in todo").

**F2 — The row's life is pre-READY: 88.1% hides outside the landing headline.**
Of 8886 s filing->done, 7825 s (88.1%) elapsed before READY — dispatch 4538 s
(51.1%) plus pickup->READY 3287 s (37.0%). READY->done (1061 s, 11.9%) is the leg
every wave brief headlines, and it is the smallest leg the row has. Quoting only
READY->LANDED latency charges dispatch cadence to the landing leg; the four-leg
decomposition (E11) is the minimum honest form.

**F3 — Wave240 lags taper by span arithmetic, -69 s, never by seat speed.**
Squash span 112 s collapses to flip span 43 s in identical order, so lags fall
strictly 233 s -> 164 s. git45's 227 s is "second squash, second flip", nothing
more (cf. wave228 F5, wave238 F3 — same identity, third seat series).

**F4 — First-try in the bounded sense, with the builder sha pruned as usual.**
Exactly one squash names the row, no FIX is relayed, and no BURST stall is
relayed (E3/E10). The READY sha `f1182bb39939` survives only as a brief relay —
the object is absent, exactly as wave228's payload recorded for its own row
(missing READY objects, branches pruned). The durable half of the readiness
record is the note-level sha, not the branch.

**F5 — The refill is fast this cycle: filed 487 s after done.** Two identical
OPEN=0 probes (00:18:13Z, 00:20:30Z), then this fill7d row filed at 00:22:57Z
(D) — 147 s after probe 2 (E12). Contrast the audited row's own 4538 s
filed->pickup wait last cycle: the probe->file leg is minutes, the
filed->pickup leg is the burst cadence, and conflating them misreads both.

## Ranked conclusion (first = do first)

Criteria, carried from this seat's wave228 cut so the series stays comparable:
**truth** (the rule prevents a wrong number, weight 0.40), **measurability**
(what it makes measurable next wave, 0.30), **cost** (5 = smallest, 0.30).
Scores 1-5.

| Rank | Rule | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Re-measure every relayed instant against the row-id grep, and quote READY->done as a point only when the split closes: READY->squash (B+M) + squash->done (M+B) must equal READY->done (B+B).** Here 834 + 227 = 1061 s exactly; a broken sum demotes the point to a band. One grep per row, one subtraction per leg. | 5 | 5 | 5 | **5.00** |
| 2 | **Relay the READY second and sha on every fill brief, as this brief and wave238's do.** It is what turned wave228's [150 s, 554 s] band notion into a point value at all; cost is one relayed second per allocation line, already fleet habit in the small. | 5 | 5 | 4 | **4.70** |
| 3 | **Quote the span difference (flip span minus squash span) before any lag comparison: wave240 is -69 s (43 s - 112 s), so the 233 s -> 164 s fall is arithmetic.** | 4 | 5 | 5 | **4.60** |
| 4 | **Publish the four-leg decomposition (dispatch / work-to-READY / READY->squash / squash->done) with shares: pre-READY is 88.1% here, so a READY->LANDED headline alone charges cadence to landing.** | 5 | 4 | 4 | **4.40** |
| 5 | **Grade first-try as a bounded negative and name the absent builder sha: "1 squash in `--all`, no FIX relayed, READY sha object absent" — never bare "first-try".** | 4 | 4 | 5 | **4.30** |

**Winner: rule 1 — do this first.** It subsumes the seat's carried rule 1
(re-measure relays) and adds the closure test wave240 makes possible: a relayed
READY second is only quotable as a point when the measured squash splits it
exactly (834 + 227 = 1061 s). Rule 2 keeps feeding it relayed seconds. Rule 3
stops wave lag tables charging position to seats. Rules 4-5 keep the headline
and the grade honest.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill7d brief (cycle240 replacements): audited row done 00:14:50Z, SEEN+READY 23:57:09Z sha `f1182bb39939`, seven allocations, probes 00:18:13Z/00:20:30Z OPEN=0, scoped landed >=1026, git46 READY 00:04:21Z, git23 re-READY | 2026-12-13 | data (0d) | E4/E5/E9/E12; wave table; F1, F5 |
| S2 | git replay this session at HEAD `515968e`: parent chain `ba8c4b8` -> `381a886` (git48) -> `3bfdcee` (git45, full `3bfdceeeb10c66d1d14e339a125b48734718d6ff`, 1 file +451) -> `5865783` -> `82bfac3` -> `c3f356b` -> `48c2e6f` -> `de94799`; blob `d9b28527…` == HEAD blob, ancestor exit 0, builder sha `f1182bb39939` fatal, exactly 1 `--all` hit for the row | 2026-12-13 | tool (60d) | E6/E7/E8/E10; wave table; F3, F4 |
| S3 | method: the audited row's own landed payload — `studies/git45-wave228-landing-1212.md` (2026-12-12): pickup reflog 23:02:22Z (`:142-145`), readable-brief chain shape (`:181-185`), [150 s, 554 s] band and winner rule carried forward | 2026-12-12 | method (2y) | E2/E3; F1, F4 |
| S4 | method: point-READY precedent — `studies/git38-wave238-landing-1212.md` (2026-12-12): READY->done 684 s point value, span-difference reading of wave238 lags | 2026-12-12 | method (2y) | F1, F3; rule 3 |
| S5 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` (2026-12-10, seat git50) | 2026-12-10 | method (2y) | F1 bracket-to-point contrast |
| S6 | tool: supervisor note semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` `:102-106`; SEEN `:537` then READY `:538`, sha from `git rev-parse HEAD` `:532` | 2026-12-12 | tool (60d) | E4; provenance tiers |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` at `:110` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, no FIX after it, READY sha must prefix-match head | 2026-12-09 | tool (60d) | E10; F4 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated 2026-12-10 (`tests/test_fill23_claim_to_land_1210.py`) | 2026-12-10 | method (2y) | E1/E12; wave table filed column |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share, span and lag above, recomputed this session | 2026-12-13 | proven math | E11/E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted toward the 5),
every tool source inside the 60-day threshold and every method source inside the
2-year threshold at the 2026-12-13 reference date; no number above rests on an
invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave240-landing-1212.md` -> **27** (>= 5, Done-when 1; measured this session on this file).
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave240-landing-1212.md` -> exit 0, `dated=18`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, measured this session via the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121300225748658e`; sha
`a3d8b5fc0520b624d9c62ad2f8b2abe42df090fb` — the commit that first added this file
alone (one file, 235 insertions). CHECK output: brief CHECK **27** >= 5 required;
freshness exit 0 `dated=18` no STALE; full suite **5093 passed, 4 skipped,
312 xfailed** (exit 0). Those outputs go on the row note with this READY, per
Done-when 3. This follow-up commit restates that sha with the measured outputs.

## FILES

- studies/git45-wave240-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).
