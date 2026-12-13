# git23 wave259b landing 1212: auditing my own fill22b row t_261213035706fb10b3 — filed 2026-12-13T03:57:06Z (row-id decode), SEEN+READY 04:12:47Z, LANDED squash `36163409dfdf` 2026-12-13T04:40:50Z, done 04:47:08Z — first-try as relayed (no FIX relayed on any of the 10 allocation lines; payload-named builder first-add `ce880742` absent in this clone), READY->done 2061 s (6th-shortest of the 9 timed seats, 4th-longest), READY->squash 1683 s (81.7% of READY->done), filed->READY 941 s = 31.3% of filed->done 3002 s, 3rd by done_at of 10

Study date: 2026-12-13
Seat: git23 · Audited row: t_261213035706fb10b3 (fill22b SL-GOAL study; its landed payload is
`studies/git23-wave256-landing-1212.md`, 1 file) · This (fill10b) row: t_26121304545490f3ed
Slug: `git23-wave259b-landing-1212.md` · File: `studies/git23-wave259b-landing-1212.md`

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git23-wave259b-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git23-wave259b-landing-1212.md` -> 0 lines. No other row
landed this slug first, so nothing is stood down and this file is written. This row's brief
is readable in full (git23 allocation line, FILES, Done-when, CHECK present), so the KEEP
"wait for BRIEF-MIRROR" rule is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill10b brief (cycle259 replacements); the burst_lander
  landed git rows (done_at 04:46:41Z-04:47:36Z on 2026-12-13, per the 10 allocation lines),
  zeroing the ten allocated seats, leader probes 04:50:16Z and 04:52:22Z each with an
  identical OPEN=0 zero-set, scoped landed >=1239 (cycle259). The brief states fill25's 25
  rows were created successfully despite a leader-side timeout and are NOT part of this
  wave, so they are excluded from every count below. This worktree branch is
  `burst/t_26121304545490f3ed` at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f` (tier M).
- Repo freeze (tier M): HEAD `aa0879d1` (above); the audited squash `36163409dfdf` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:04:35Z (`date -u`, read this session before the
  first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC).
**P** = payload-quoted (stated inside the landed file). **NIC** = not in clone, named and
never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run; `tools/` holds
only `study_freshness_check.py`), so this 5-part note ships inside the row's only file, as in
`studies/git23-wave256-landing-1212.md:36-40`.

- ASKS: audit my own just-landed fill22b row t_261213035706fb10b3 (brief chain: SEEN+READY
  2026-12-13T04:12:47Z -> LANDED squash `36163409dfdf`, done 04:47:08Z): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX rounds, then >=5 dated
  sources + ranked fleet lesson (first = do first). Cite row ids + timestamps; state
  freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (git23 wave256, same tiered-table form) instead
  of rebuilding the method. What is new here over wave256: the longest leg flips for the
  first time in this seat's chain — READY->squash (1683 s, 56.1% of the life) now exceeds
  filed->READY (941 s, 31.3%), where wave256 and wave251 both had the pre-READY leg longest
  at ~50.5%; the builder chain regresses (payload-named first-add `ce880742` is fatal in
  this clone, where wave256's builder pair resolved); and the done order of the 9 timed
  seats exactly equals their READY order inside a 55 s done window against a 238 s READY
  spread, with git37 again SEEN-only (no READY second relayed).
- DATA: (a) brief clocks (B): SEEN+READY 04:12:47Z, done 04:47:08Z, probes
  04:50:16Z/04:52:22Z OPEN=0 (identical zero-set), scoped landed >=1239 cycle259, 9 sibling
  allocation lines (git37 SEEN-only at 04:29:14Z); (b) measured in this clone (M): squash
  `36163409dfdf` (parent `543a9bbc1ae5` git30-wave256, author == committer, both
  2026-12-12T23:40:50-05:00 = 2026-12-13T04:40:50Z, 1 file +260 -0; chain child
  `09e984bc7673` git28-wave256 squash 2026-12-13T04:40:54Z), blob `80e2b5784d27` at the
  squash == blob at HEAD for the payload, ancestor exit 0, exactly 1 commit in `--all`
  names the audited row id (the squash itself), payload-named builder sha `ce88074205eb`
  fatal (`git cat-file`); payload freeze (P) 2026-12-13T04:03:55Z at HEAD `1d13db1c`
  (`studies/git23-wave256-landing-1212.md:21-26`); (c) the 9 sibling allocations'
  SEEN+READY/done seconds (9 timed; git37 relays no READY second) from the same brief for
  the wave259b band.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) leg decomposition (filed / freeze / READY / squash / done);
  (4) wave259b position of the 10 allocated seats by done_at and READY->done;
  (5) first-try graded as a bounded negative, builder-chain absence distinguished from a
  FIX; (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, every leg
  point-valued from relayed or measured clocks with tiers named, first-try graded in
  bounded form with the builder-chain absence measured, 8 counted dated sources, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill22b row t_261213035706fb10b3 went SEEN+READY -> LANDED in the wave259b sweep. What
does its note chain prove, where did its 3002 s of life actually go, was it first-try, and
what should the fleet do first?

Answer in its own terms: first-try as relayed — no allocation line in this brief relays a
FIX for any seat, and exactly one commit in `--all` names this row id (the squash, tier M);
READY->done is 2061 s, 6th-shortest of the 9 timed seats (4th-longest) yet 3rd by done_at
of all 10; 1683 s of READY->done (81.7%) is READY->squash lander wait; and for the first
time in this seat's chain the longest leg is that lander wait (1683 s = 56.1% of the life),
not filing->READY (941 s = 31.3%). Unlike wave256, the builder chain does NOT resolve here:
the payload's READY line names first-add `ce88074205eb`, which is absent in this clone (E5).

## Evidence table — audited row t_261213035706fb10b3

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:57:06Z (row-id digits `261213035706`; same instant stated in-tree at `studies/git23-wave256-landing-1212.md:107`) | D | the row existed from that instant | when git23 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | not relayed by the fill10b brief for this row | B-negative | the brief gives this seat no claim-side clocks, so none are quoted | any claim/pulse second (NIC: brief silent, hub notes absent here) |
| E3 | SEEN + READY at / by / sha | 2026-12-13T04:12:47Z, both notes that second (brief relay); READY sha12 text not relayed | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, READY sha = branch HEAD sha12 at push); same-second posting is the code's normal shape | the READY note's sha text (NIC: brief relays none; code implies the pushed tip sha12, see E6) |
| E4 | Payload freeze | 2026-12-13T04:03:55Z at HEAD `1d13db1cf8d2` (`studies/git23-wave256-landing-1212.md:21-26`) | P | content was final by then; READY cannot precede it | that the push happened then (bounded only by E5/E3) |
| E5 | Builder chain | payload READY line names `ce88074205eb9a9239e314f2583f768c0c5a8863` as "the commit that first added this file alone" and states a second commit restates it (`studies/git23-wave256-landing-1212.md:254`); that sha is fatal here (`git cat-file` -> "could not get object info", measured this run); exactly 1 commit in `--all` names this row id (the squash) | P (sha text) + M-negative | the builder commits are NOT resolvable in this clone this wave (wave256's pair resolved, `studies/git23-wave256-landing-1212.md:100`); the first-add is bounded freeze 04:03:55Z <= push <= READY 04:12:47Z | the builder tip sha, the restate sha, or either commit second (NIC) |
| E6 | READY line inside the payload | names `ce88074205eb` (first-add) as the row's sha (`studies/git23-wave256-landing-1212.md:254`) | P + M-negative | the payload's sha is the FIRST builder commit, which does not resolve here | the hub READY note's sha12 (NIC): by code form (`burst/supervisor.py:538`) it would be the pushed tip, neither named nor resolvable here |
| E7 | FIX rounds | none relayed for git23 or any of the 10 allocation lines; exactly 1 commit in `--all` names this row id (the squash, E5), no FIX subject | B-negative + M | as relayed, the row landed on its first READY (first-try, bounded) | that a FIX with no brief trace never existed (hub notes are not in this clone), or the builder-side round count (branch commits NIC, E5) |
| E8 | Landed squash | `36163409dfdfb3a93d69dd68f9f72f0d4a126daf`, parent `543a9bbc1ae5` (git30-wave256 squash, 2026-12-12T23:40:45-05:00), author == committer, both 2026-12-12T23:40:50-05:00 = 2026-12-13T04:40:50Z, 1 file +260 -0 (`studies/git23-wave256-landing-1212.md`); chain child `09e984bc7673` (git28-wave256) squashed 2026-12-13T04:40:54Z | M | the payload, its single file and its landing instant, 5 s after its parent squash and 4 s before its chain child | the pre-squash builder bytes (tip NIC, E5); E9 covers only squash == HEAD |
| E9 | Squash equivalence | blob `80e2b5784d27` at `36163409dfdf` == blob at HEAD for the payload; ancestor exit 0 | M | the landed payload is unchanged at this clone's HEAD | builder-tip == squash equality (tip absent here, unlike wave256 E9) |
| E10 | LANDED note / done_at | sha `36163409dfdf`, done 2026-12-13T04:47:08Z, 378 s after the squash commit | B (+M for sha) | the row left the seat at this instant; squash->done = 378 s | any hub note second beyond the relayed `done_at` |
| E11 | Leg latencies | filed->freeze 409 s; freeze->READY 532 s; filed->READY 941 s; READY->squash 1683 s; squash->done 378 s; READY->done 2061 s; filed->done 3002 s (50m02s) | B + D + M + P | every leg a point value (tier-mixed, named per leg); READY->squash = 81.7% of READY->done and 56.1% of the life; filed->READY = 31.3% | the split of filed->freeze into claim/wait/work (NIC, E2) and of freeze->READY into commit/push/posting (builder NIC, E5) |
| E12 | Refill leg (this fill10b row) | done 04:47:08Z -> probe 04:50:16Z (188 s, OPEN=0) -> probe 04:52:22Z (314 s after done, OPEN=0, identical zero-set) -> this row filed 2026-12-13T04:54:54Z (D) = 466 s after done, 152 s after probe 2 | B + D | this wave was filed 152 s after the second OPEN=0 probe (wave256: 184 s, `studies/git23-wave256-landing-1212.md:107`; wave251: 192 s there) | the trigger instant inside the probe->file interval; fill25's 25 timeout-created rows are excluded from this wave per the brief |

## Wave position — wave259b allocated seats (10, by done_at)

Tier B SEEN+READY/done seconds from this brief, tier M squash stamp for git23 only, tier D
filing. READY->done recomputed this run (stdlib `datetime`). These ten are the allocated
zeroed seats, not a claimed complete wave census. One seat relays no READY second (git37,
SEEN-only at 04:29:14Z), so it carries no latency and is counted in the 10 but not in the
9 timed seats.

| Pos | Seat | SEEN+READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git43 | 04:11:51Z | 04:46:41Z | 2090 |
| 2 | git30 | 04:12:25Z | 04:46:59Z | 2074 |
| 3 | git23 | 04:12:47Z | 04:47:08Z | 2061 |
| 4 | git28 | 04:12:50Z | 04:47:12Z | 2062 |
| 5 | git48 | 04:13:04Z | 04:47:15Z | 2051 |
| 6 | git34 | 04:13:05Z | 04:47:18Z | 2053 |
| 7 | git25 | 04:13:28Z | 04:47:21Z | 2033 |
| 8 | git24 | 04:14:44Z | 04:47:25Z | 1961 |
| 9 | git26 | 04:15:49Z | 04:47:32Z | 1903 |
| 10 | git37 | — (SEEN 04:29:14Z only) | 04:47:36Z | — |

Derived wave numbers (all recomputed this run): done span **55 s** (04:46:41Z-04:47:36Z);
READY seconds spread **238 s** (04:11:51Z-04:15:49Z); READY->done range **1903-2090 s**
(187 s band), median 2053 s over the 9 timed seats. Git23's 2061 s is 6th-shortest of the
9 (4th-longest) yet its done_at is 3rd of 10 and its READY second is also 3rd-earliest of
the 9 (git43 04:11:51Z, git30 04:12:25Z, git23 04:12:47Z). The done order of the 9 timed
seats is exactly their READY order — no inversions this wave — because the done flips
compress into the 55 s window while READY seconds sit 238 s wide: READY->done is
mechanically the inverted READY ranking plus flip jitter of a few seconds (git28 edges
git23 by 1 s, git34 edges git48 by 2 s). Git23's squash sits 5 s behind its parent squash
(git30, `543a9bbc1ae5`, 2026-12-13T04:40:45Z, tier M) and 4 s ahead of its chain child
(git28, `09e984bc7673`, 2026-12-13T04:40:54Z, tier M): squashes were committed in rapid
sequence, then done flips posted in the 55 s window above. No allocated brief line relays
a FIX; git23 is first-try as relayed, joining all 9 siblings (tier B bounded negative: a
sibling FIX with no brief trace would not show). Git37 relays no READY second, so even its
first-try grade rests on the same bounded negative with one fewer clock (SEEN->done
1102 s is the only priced leg).

## Findings

**F1 — First-try as relayed, the payload is FILES-clean, but this wave the builder chain
does not resolve.** No FIX relayed (E7, B-negative); the only commit in `--all` naming this
row id is the squash (E5, M); the squash diff is the single study file (E8, M). Wave256
closed this gap by resolving both builder commits in-clone
(`studies/git23-wave256-landing-1212.md:159-167`); wave259b reopens it — the payload-named
first-add `ce88074205eb` is fatal here and the restate commit is unnamed, so neither
builder second nor the pushed tip can be priced (E5/E6). Grading must keep the tiers
separate: "no FIX" is B, "one file at the squash" is M, "builder round count" is NIC.

**F2 — READY->done 2061 s is 81.7% lander wait, the third consecutive git23 audit inside
2 points.** READY->squash (1683 s) + squash->done (378 s) compose the headline; the seat's
work ended at READY by construction (`burst/supervisor.py:538` posts READY at the branch
head). Wave256 measured 82.4% (1769 s of 2146 s) and wave251 82.1% (907 s of 1105 s): the
lander share is stable at 81.7-82.4% across three waves while the absolute tail swings
1105 s -> 2146 s -> 2061 s, because the tail is set by the sweep schedule, not by seat work.
The squash chain itself is tight: parent 5 s before, child 4 s after (E8), so the 1683 s is
queue/batch wait before the drain, not landing work.

**F3 — The sweep compresses again, tighter: done order == READY order, band 187 s.**
READY seconds span 238 s, done seconds 55 s — a 4.3x ratio (wave256: 590 s vs 77 s;
wave251: 888 s vs 45 s). Git23 is 3rd-earliest by READY second, 3rd by done_at, and
4th-longest by READY->done; the full 9-seat READY->done band is only 187 s (1903-2090 s),
against 516 s in wave256. When the done window is this tight, READY->done carries no
seat-speed signal at all: it is the READY ranking read backwards, plus flip jitter of
1-2 s at adjacent positions. Rank by READY order if a rank is needed; never by done_at or
by READY->done.

**F4 — The longest leg flips: lander wait (1683 s, 56.1%) now exceeds the pre-READY leg
(941 s, 31.3%) — the first git23 audit where filing->READY is not the longest leg.**
Wave256: filed->READY 2199 s = 50.6% of 4345 s, the largest leg for the fourth consecutive
audit there; wave251: 50.4%. This wave the pre-READY leg shrinks to 941 s (freeze at
04:03:55Z, filed->freeze 409 s still NIC-split per E2, freeze->READY 532 s B-bounded with
the builder commits NIC per E5, so wave256's priced 577 s tail cannot be reproduced here).
The fleet lesson is the split, not the flip: quote every leg's share beside the headline,
because which leg dominates is a wave property, not a seat property.

**F5 — The refill cadence loosens slightly, and git37 is SEEN-only for the second
consecutive wave.** Done->probe2->this-row-filed: probe2->filed is 152 s this wave against
184 s (wave256) and 192 s (wave251) (E12) — the ~190 s cadence of the last two waves does
not hold exactly, so quote the measured 152 s rather than the habit. Git37 again relays
SEEN (04:29:14Z) with no READY second (wave256: git37 and git4 both untimed); an allocated
seat with no relayed READY second cannot be latency-audited at all, only done-ordered.
Naming both builder shas (first-add `ce88074205eb` from the payload, pushed tip NIC) is
the wave256 F5 habit that would have closed E6 here had the tip been relayed.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency/scope truth (does the
rule remove a measured leg or a measured misattribution), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split every landed row's READY->done at the squash second — READY->squash (1683 s here, 81.7%) and squash->done (378 s) quoted separately — because the seat's work ends at READY (`burst/supervisor.py:538`) and the first leg is lander-queue time, not builder speed; the share is now measured stable at 81.7-82.4% over three consecutive git23 audits.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Never rank seats by done_at or by READY->done in a sweep (git23: 3rd of 10 by done_at, 3rd-earliest by READY, yet 4th-longest by READY->done at 2061 s; the 9-seat band is 187 s and done order exactly equals READY order): both numbers are sweep artefacts, READY->done is the READY ranking read backwards.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Grade first-try in bounded form — "first-try as relayed (B, no FIX on the allocation lines) / payload single-file at the squash (M)" — and relay the builder tip sha beside the payload's first-add sha on the READY note: this wave the first-add `ce88074205eb` did not resolve in-clone and the tip is NIC, so the builder leg is un-auditable (E5/E6).** | 4 | 5 | 5 | 5 | **19** |
| 4 | **Quote every leg's share beside the headline latency (READY->squash 56.1% of the 3002 s life here; filed->READY 31.3%): the dominant leg flipped this wave for the first time in this seat's chain, so last wave's "pre-READY is longest" habit would misattribute this row.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Relay claim-side clocks (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE) and a READY second for every allocated seat (git37 SEEN-only again here) on allocation lines as routinely as done_at: without them the filed->freeze head (409 s) stays NIC and 1 of 10 seats stays un-auditable.** | 4 | 5 | 3 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote READY->squash and squash->done separately on
every landing audit, because 81.7% of this row's headline latency is lander wait — the third
consecutive audit measuring 81.7-82.4% — and no seat-speed conclusion survives without the
split.** Rule 2 lands next: this wave proves the ranking inversion mechanically again, with
done order identical to READY order inside a 55 s window. Rule 3 keeps the first-try verdict
honest in both directions (B negative, M payload) and closes the builder-sha NIC gap F1
measures. Rule 4 keeps leg shares beside every headline because the dominant leg flipped
this wave (F4). Rule 5 names the instrumentation gap F5 measures: the claim-side head and
the SEEN-only seat carry no relayed clocks to audit against.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill10b brief (row t_26121304545490f3ed): git23 allocation line (SEEN+READY 04:12:47Z, done 04:47:08Z), 9 sibling allocations with READY/done seconds (git37 done-only), probes 04:50:16Z/04:52:22Z OPEN=0 identical zero-set, scoped landed >=1239 (cycle259), fill25 exclusion note | 2026-12-13 | tool (60d) | E2-E4, E7, E10-E12; wave table; F1-F5 |
| S2 | git replay this session at HEAD `aa0879d1`: squash `36163409dfdf` (parent `543a9bbc1ae5`, author == committer 2026-12-12T23:40:50-05:00, 1 file +260 -0), chain child `09e984bc7673`, blob `80e2b5784d27` == HEAD blob, ancestor exit 0, exactly 1 commit in `--all` names the row id, builder sha `ce88074205eb` fatal | 2026-12-13 | tool (60d) | E5-E9; F1, F2 |
| S3 | tool: landed payload — `studies/git23-wave256-landing-1212.md` at squash `36163409dfdf` and at HEAD (260 lines, blob `80e2b5784d27`), freeze lines `:21-26`, READY line `:254`, prior refill instant `:107` | 2026-12-13 | tool (60d) | E1, E4-E6, E12; F4, F5 |
| S4 | tool: burst supervisor note writers — `burst/supervisor.py:537-538` SEEN then READY-with-sha (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E3, E6; F2 |
| S5 | tool: lander gate — `superleader/land_gate.py` `decide()` newest-READY-decides and FIX-after-READY hold (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E7; F1 |
| S6 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S7 | method: seat precedent — `studies/git23-wave256-landing-1212.md` (landed 2026-12-13 at squash `36163409dfdf`; study date 2026-12-13): 82.4% lander share, sweep-inversion ranking warning, 184 s probe->file refill, resolved builder chain, tiered evidence form reused here | 2026-12-13 | method (2y) | F1-F5; form |
| S8 | method: READY->LANDED latency leg definitions — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | E11 leg form; F2 |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, share and rank above | 2026-12-13 | proven math | E11, E12; wave table |

Dated tally: S1-S8 = 8 dated sources (S9 proven math not counted toward the 5), every tool
source inside the 60-day threshold at the 2026-12-13 reference date; no number above rests
on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave259b-landing-1212.md` -> **29** (>= 5, Done-when 1; measured this session and by the checker).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave259b-landing-1212.md` -> exit 0, `dated=17 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session and by the checker).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, in 187.51 s; ran by the checker sub-agent. This study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121304545490f3ed`; sha `3181b103b3f432f1af1e764cd7898266221ad212` — the commit that first added this file alone (one file). The brief CHECK, freshness and full-suite outputs above go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **29** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs.

## FILES

- studies/git23-wave259b-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
