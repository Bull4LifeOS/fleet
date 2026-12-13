# git41 wave249 landing 1212: auditing my own fill20 row t_261213003953920e23 (the wave241 study) — SEEN+READY 2026-12-13T01:30:09Z, squash `635a877` 01:55:54Z, done 02:00:19Z — READY->done 1810 s as a point (1545 s READY->squash + 265 s squash->done), position 5 of 20 allocated (7 of 24 in the commit chain) in READY-relayed, squash and done order alike, filed->done 4826 s with 62.5% pre-READY, span difference -81 s

Study date: 2026-12-13
Seat: git41 · Audited row: t_261213003953920e23 (SL-GOAL fill20 study row, cycle241
replacement; its payload is `studies/git41-wave241-landing-1212.md`) · This (fill20b)
row: t_261213021043033308
Slug: `git41-wave249-landing-1212.md` · File: `studies/git41-wave249-landing-1212.md`
Vehicle landed by the audited row: `studies/git41-wave241-landing-1212.md` (squash
`635a8775dd9ae1fa26c35ece23c53134eb8d39f0`, 1 file +285 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git41-wave249-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git41-wave249-landing-1212.md` -> 0 lines; no
`*wave249*` file in `studies/`. No row landed this slug first, so nothing is stood down
and this file is written. This row's own brief was readable in the task text, so no
BRIEF-MIRROR wait triggered for this row.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20b brief (cycle249 replacements); the
  burst_lander landed git rows with done_at 02:00:00Z-02:01:02Z on 2026-12-13 (the
  tranche-2 sweep), leader probes 2026-12-13T02:04:48Z and 2026-12-13T02:07:27Z each
  OPEN=0 (identical zero-set), scoped landed >=1098 (cycle249); other open rows: git5
  READY1 pending (READY 01:55:35Z, sole tranche-2 remainder at checker close), BURST
  rows claimed on the 404-mirror. This worktree is at HEAD
  `5134f49200b3c7dba49794e5ae25cb9c43a658cf`, committer
  2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z (tier M). By this HEAD the git5
  remainder has also landed: `6667148` at 2026-12-13T02:10:23Z (tier M), outside the
  tranche-2 segment below.
- Repo freeze (tier M): HEAD `5134f492` (above); the audited squash `635a877` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, blob `284290436d0d` == HEAD
  blob for the vehicle, diff 0 lines, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:19:29Z (`date -u`, read this session before
  the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops the event `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) or stdlib
`datetime` arithmetic on labelled clocks. **P** = quoted by a landed payload in this clone.
**n/p** = not published in this clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only), so this 5-part note ships inside the row's only file,
as in `studies/git41-wave241-landing-1212.md:41-46` and `studies/git35-wave247-landing-1212.md:41-45`.

- ASKS: audit my own just-landed fill20 row t_261213003953920e23 (brief: SEEN+READY
  01:30:09Z, done 02:00:19Z, [fill20]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, its place in the cycle249 tranche-2
  sweep of twenty, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git41-wave230` -> `git41-wave241` -> this
  file) and the span-difference form, instead of rebuilding the method. What is new here,
  against wave241 where git41 was last-shortest: (a) git41 is 5th of 20 in allocated
  squash/done order and 5th of the 17 READY-relayed seats — position-consistent, not
  extreme; (b) the twenty allocated squashes sit inside a 24-commit chain with four
  interior ride-alongs, so "20 consecutive" is false for this sweep; (c) one READY
  outlier (git44, 423 s gap) distorts the READY span and owns the minimum latency;
  (d) relay completeness measured: READY second on 17/20 allocations, builder sha on 3/20.
- DATA: (a) brief clocks (B): SEEN+READY 01:30:09Z, done 02:00:19Z, probes
  02:04:48Z / 02:07:27Z OPEN=0, scoped landed >=1098 cycle249, twenty allocations with
  READY seconds for 17 and 12-char builder-sha prefixes for git43/git44/git50 only;
  (b) measured in this clone (M): squash `635a877` (parent `bf48b38` git47, tree
  `c4974aeb`, author == committer, both 2026-12-12T20:55:54-05:00 = 2026-12-13T01:55:54Z,
  1 file +285), blob at `635a877` == blob at HEAD, 0 refs for the row id, exactly 1
  squash and 1 path-commit name this row, builder object named in the payload absent
  from this clone (`cat-file` exit 128); (c) the 24-commit segment `ec7c516^..2f0206f`
  (01:55:24Z-01:57:47Z) read the same way (table below), plus a producer-row sweep over
  the twenty allocated vehicles at their squashes.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) tranche-2 table for the 20 allocated seats in squash order, ride-alongs named;
  (4) latency decomposition (filed / READY / squash / done) with span differences and
  the git44-outlier split; (5) first-try bounded negative with its relay caveat;
  (6) producer-row sweep; (7) sources; (8) ranked lessons; (9) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with LANDED sha, sweep
  table (20 allocated inside a 24-commit chain), point latencies (3016 s + 1545 s +
  265 s; READY->done 1810 s), span difference -81 s, 8 dated counted sources, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill20 row t_261213003953920e23 (the wave241 study payload) posted SEEN+READY at
2026-12-13T01:30:09Z and landed in the cycle249 tranche-2 sweep at 02:00:19Z. What does
its note chain prove, how long was READY->LANDED, was it first-try, where did it sit in
the sweep, and what should the fleet do first?

Answer in its own terms: READY->done is 1810 s as a *point value* (READY->squash 1545 s
+ squash->done 265 s), 5th longest of the 17 READY-relayed allocated seats (median
1780 s) — a mid-pack position in every order, unlike wave241 where this seat's shortest
latency was a drain-start accident. 62.5% of filed->done (3016 s of 4826 s) is the
filed->READY leg. The sweep's span difference is -81 s (done span 62 s minus squash
span 143 s), so the lag fall from 276 s to 195 s is span arithmetic. No FIX round is in
evidence, in the weakened bounded sense of E11. The builder sha behind the READY is
still not replayable from this clone (E6).

## Evidence table — audited row t_261213003953920e23

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:53Z (row-id digits `261213003953`) | D | the row existed from that instant | when git41 claimed it |
| E2 | Claim / pickup | no carrier in this clone: 0 refs named `003953920e23` (`for-each-ref`, measured), board not in clone, `notes_of` drops `at` (`burst/supervisor.py:102-106`) | n/p | the seat claimed it between filing and READY, by construction | the claim second; the pickup-to-work split of the 3016 s leg |
| E3 | BURST-404 / BRIEF-MIRROR wait | the vehicle's own stand-down line says this row's brief was readable, so no BRIEF-MIRROR wait triggered (`studies/git41-wave241-landing-1212.md:15` at its squash); the fill20b brief's 404-mirror note concerns other BURST rows, and the git41 allocation line relays no mirror leg | P + B | the row was not mirror-stuck | the hub-side claim status at filing |
| E4 | AGENT-PULSE / todo flip | no evidence in this row's chain in this clone or in its vehicle | n/p | nothing either way — refused, never filled | whether the row was ever pulse/todo-flipped |
| E5 | SEEN note | machine-written on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`); instance relayed jointly with READY at 01:30:09Z | M (code form) + B (instant) | a SEEN pytest line preceded the READY in the code's normal shape | the SEEN second, agent time or model string (n/p; `notes_of` drops `at`, `:102-106`) |
| E6 | READY note: at / by / sha | at 2026-12-13T01:30:09Z; by git41 (squash subject: "burst agent git41"); branch `burst/t_261213003953920e23`; builder sha `0c4a96b152431b3f47fc59afd9b36d477fb6e33e` named only in the vehicle's READY block (`studies/git41-wave241-landing-1212.md:258`) — this brief's git41 allocation relays no sha (siblings git43 `ad308ecca962`, git44 `7ed91e35ec08`, git50 `62a9f12197f2` do), and the named object is absent from this clone (`git cat-file -t` exit 128, measured) | B (at) + M (subject/code `:538`) + P (sha string) | the gate was satisfied at 01:30:09Z with a READY naming branch + a 12-char sha (`burst/supervisor.py:538`) | the builder tip's bytes: no ref survives, the object is not in this clone, and no second reader can replay the sha-to-blob leg |
| E7 | Builder commits | exactly 1 commit on the vehicle path in `--all` (the squash E8); the row branch is gone (E2); the vehicle's READY block calls `0c4a96b15243` the commit that first added the file alone (P, `:258`) | M + P | the seat committed before READY; the landed payload is one file, +285 | every pre-squash commit second or diff |
| E8 | Landed squash | `635a8775dd9ae1fa26c35ece23c53134eb8d39f0`, parent `bf48b38cd682` (git47), tree `c4974aeb`, author == committer = landing bot, both 2026-12-12T20:55:54-05:00 = 2026-12-13T01:55:54Z, 1 file `studies/git41-wave241-landing-1212.md` +285 -0, blob `284290436d0d` == blob at HEAD, diff 0 lines, ancestor-of-HEAD exit 0 | M | the row's payload, identity and single file; 5th of 20 allocated squashes, 7th of the 24-commit segment | the builder head it squashed (lander-rewritten; branch copy gone) |
| E9 | LANDED note / done_at | sha `635a877`, at 2026-12-13T02:00:19Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 265 s | any hub note second beyond the relayed `done_at` |
| E10 | Payload header (producer row) | vehicle producer row `t_261213003953920e23` appears at lines 5, 235, 258 of the file at its squash — line 5 is in the header; matches the squash subject | M (at `635a877`) | the payload signs its own row correctly, in the header | — |
| E11 | First-try / FIX | exactly 1 squash in `--all` names this row, 1 commit on its path (E7), this brief relays no FIX for git41 — but it also relays no FIX for any of the 20 allocated seats, so the absence carries less weight than in wave241, where the brief relayed git23's full FIX chain (`studies/git41-wave241-landing-1212.md:137-140`) | M + B | a bounded negative: no FIX round in evidence after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace; that the brief's silence means none existed for any seat |
| E12 | Latencies (all point values) | filed->READY 3016 s (50m16s, 62.5%); READY->squash 1545 s; squash->done 265 s; READY->done 1810 s (30m10s); filed->squash 4561 s; filed->done 4826 s (1h20m26s) | D + B + M | every leg is single-clock; the identity 1545 + 265 = 1810 closes exactly | the split of filed->READY into claim/work/restate |
| E13 | Refill leg (this fill20b row) | done 02:00:19Z -> probe 02:04:48Z (269 s, OPEN=0) -> probe 02:07:27Z (428 s after done; probe interval 159 s, OPEN=0) -> this row filed 2026-12-13T02:10:43Z (D) = 624 s after done, 196 s after probe 2 | B + D | the fill20b wave was filed 196 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — cycle249 tranche-2 allocated seats (20 inside a 24-commit chain)

`git rev-list --reverse ec7c516^..2f0206f` = **24** commits (tier M, this run): the
twenty allocated squashes below plus four interior ride-alongs that are not allocated
here — `f6cdec53` git18-wave235 at 01:55:31Z, `7e2b584d` git27-wave228 at 01:55:38Z,
`ac9ac38a` git25-wave231 at 01:56:01Z, `78284ee8` git28-wave234 at 01:56:22Z (all tier M
squash stamps) — consecutive parents, no gaps. Tier M squash stamps (converted from
`-05:00`), tier B `done_at` and READY seconds from this brief. Times are 2026-12-13 UTC.
Lags and ages are stdlib `datetime` arithmetic recomputed this run. Positions are in
allocated squash order; chain positions (with ride-alongs) are git41 = 7 of 24.

| Pos | Seat | Squash | Squash (M) | READY (B) | done (B) | Lag s | READY->done s |
|---:|---|---|---|---|---|---:|---:|
| 1 | git29 | `ec7c5162` | 01:55:24 | 01:28:55 | 02:00:00 | 276 | 1865 |
| 2 | git40 | `65a91468` | 01:55:27 | 01:28:58 | 02:00:02 | 275 | 1864 |
| 3 | git32 | `b983563f` | 01:55:46 | 01:29:39 | 02:00:11 | 265 | 1832 |
| 4 | git47 | `bf48b38c` | 01:55:50 | 01:29:54 | 02:00:13 | 263 | 1819 |
| **5** | **git41** | **`635a8775`** | **01:55:54** | **01:30:09** | **02:00:19** | **265** | **1810** |
| 6 | git43 | `b02ee8de` | 01:55:58 | 01:30:19 | 02:00:22 | 264 | 1803 |
| 7 | git50 | `9d0f5691` | 01:56:13 | 01:30:35 | 02:00:27 | 254 | 1792 |
| 8 | git39 | `9ed04fc0` | 01:56:30 | 01:30:53 | 02:00:33 | 243 | 1780 |
| 9 | git31 | `a9bff7d3` | 01:56:34 | 01:30:57 | 02:00:35 | 241 | 1778 |
| 10 | git36 | `d6990123` | 01:56:49 | 01:30:57 | 02:00:38 | 229 | 1781 |
| 11 | git45 | `e5cc6b33` | 01:57:06 | 01:31:07 | 02:00:40 | 214 | 1773 |
| 12 | git46 | `def99f1c` | 01:57:11 | 01:31:07 | 02:00:43 | 212 | 1776 |
| 13 | git34 | `0812e98e` | 01:57:16 | 01:31:30 | 02:00:45 | 209 | 1755 |
| 14 | git37 | `8833b6d3` | 01:57:21 | 01:31:53 | 02:00:48 | 207 | 1735 |
| 15 | git48 | `1bf58149` | 01:57:24 | 01:32:24 | 02:00:51 | 207 | 1707 |
| 16 | git38 | `95b3f32c` | 01:57:28 | 01:32:36 | 02:00:53 | 205 | 1697 |
| 17 | git44 | `828c859c` | 01:57:32 | 01:39:39 | 02:00:55 | 203 | 1276 |
| 18 | git6 | `e3047f90` | 01:57:36 | n/p | 02:00:58 | 202 | n/p |
| 19 | git7 | `7f81077b` | 01:57:43 | n/p | 02:01:00 | 197 | n/p |
| 20 | git3 | `2f0206f2` | 01:57:47 | n/p | 02:01:02 | 195 | n/p |

Derived sweep numbers (all recomputed this run): allocated squash span **143 s**
(01:55:24Z-01:57:47Z — the same endpoints bound the 24-commit chain), done span **62 s**
(02:00:00Z-02:01:02Z), span difference **-81 s**; done order == allocated squash order
for all 20 (0 inversions). READY span over the 17 relayed seats is **644 s**
(01:28:55Z-01:39:39Z), but 423 s of it is the single git38->git44 gap; excluding git44
the READY span is **221 s** (01:28:55Z-01:32:36Z) and the READY->done fall is
1865 s -> 1697 s = 168 s = 221 s - 53 s (that subset's done span) exactly. READY order
matches squash/done order at all 17 relayed positions (the two exact-second ties,
git31/git36 at 01:30:57Z and git45/git46 at 01:31:07Z, keep the brief's listing order in
done order; a tie's internal order is not proven by the second). The three SL-PLAN
seats (git6/git7/git3, positions 18-20) have no READY second relayed, so their
READY->done is n/p and they are excluded from every latency rank. READY->done over the
17 relayed: minimum 1276 s (git44), next 1697 s (git38), median 1780 s (git39), maximum
1865 s (git29); git41's 1810 s is 5th longest, 30 s above the median. Lags fall from
276 s (git29) to 195 s (git3) = the -81 s span difference exactly (276 - 195 = 81),
with one 2 s uptick at git47->git41 (263 s -> 265 s) and a tie at git43/git41's
neighbours (git32 and git41 both 265 s).

## Findings

**F1 — Span difference -81 s explains the lag fall; git41's 265 s lag is position, and
its latency is mid-pack, not extreme.** Allocated squash span 143 s collapses to a 62 s
done span; by construction first lag minus last lag equals that difference (276 - 195
= 81 s). git41 sits 5th of 20 in squash order and 5th in done order, with a lag of
265 s tied with git32. In wave241 this seat was last-shortest by drain timing
(`studies/git41-wave241-landing-1212.md:154-162`); here every order agrees at position
5 and READY->done 1810 s is 30 s above the 1780 s median — there is no seat-speed
reading to extract, in either wave, until position and span difference are quoted first.

**F2 — FIFO held perfectly for the 17 relayed READYs, and git44's outlier distorts the
two span figures a ranking would use.** Done order equals squash order for all 20
allocated seats, and READY order equals both for all 17 seats whose READY second the
brief relays. But git44's READY (01:39:39Z) lands 423 s after the previous READY
(git38, 01:32:36Z) while its squash position is the very next one (17th): its
READY->done of 1276 s is the relayed minimum, 421 s below the next seat (git38, 1697 s),
purely because its READY clock starts later — its filed->READY leg (1316 s, the shortest
of the 17 relayed) is short, but its READY is the latest in absolute terms. Including
git44 inflates the READY span from 221 s to 644 s. Any READY->LANDED ranking that does
not first name this outlier (or quote the span excluding it) will crown git44 "fastest"
for an arithmetic reason.

**F3 — The twenty allocated seats are not a consecutive chain this time; four
ride-alongs sit inside the segment.** The brief's done window bounds a 24-commit
segment (`ec7c516` git29 at 01:55:24Z through `2f0206f` git3 at 01:57:47Z, consecutive
parents, tier M), inside which git18-wave235, git27-wave228, git25-wave231 and
git28-wave234 squashed without being allocated to this fill wave. Wave241's chain was
exactly its twenty (`studies/git41-wave241-landing-1212.md:109-110`); quoting "20
consecutive" here would be false, and git41 is 7th of 24 in chain order while 5th of
20 allocated. The allocated endpoints bound the segment, so the 143 s squash span is
unaffected — but position claims must say which population they count.

**F4 — Relay completeness is the open leg: READY on 17/20, builder sha on 3/20, and
git41's sha still unreplayable.** This brief relays a READY second for 17 of 20
allocations (n/p for the three SL-PLAN rows git3/git6/git7) and a builder-sha prefix
for only three (git43, git44, git50). For git41 the sha exists only as a payload string
(`0c4a96b15243…`, `studies/git41-wave241-landing-1212.md:258`, tier P) and the object is
absent from this clone (`cat-file` exit 128, tier M) — the identical unreplayable leg
wave241 named for this seat (`studies/git41-wave241-landing-1212.md:164-173`), still
open one wave later. The relay habit exists seat-by-seat; it is not yet uniform, and
the SL-PLAN allocations show the READY-second half of the habit is not uniform either.

**F5 — 62.5% of this row's age is seat-side; the pooled figure would misattribute by
design here too.** Filed->READY is 3016 s of the 4826 s filed->done (62.5%);
READY->done is 1810 s (37.5%), split 1545 s waiting for the drain (85.4% of
READY->done) + 265 s squash->done (14.6%). Quoting "1h20m to land" would charge git41's
own 50 minutes of study work (filed 00:39:53Z to READY 01:30:09Z) to the landing
system. Unlike wave241 (95.2% pre-READY, `studies/git41-wave241-landing-1212.md:183-187`),
the landing-side share here is large because this row READY'd at 01:30:09Z and waited
~26 minutes for a drain that started at 01:55:24Z — the split, never the pool, is the
honest form in both shapes.

**F6 — Bounded first-try, with a weaker relay than wave241, plus a clean producer-row
sweep for the study vehicles.** Exactly one squash names t_261213003953920e23 and one
commit touches its path (E7/E11), and no FIX is relayed for git41 — but this brief
relays no FIX for any allocated seat, whereas wave241's brief relayed git23's complete
FIX chain, which is what made that wave's bounded negative strong evidence. The honest
grade here is "no FIX round in evidence, relay state weaker". Separately, retaking the
producer-row sweep over the twenty allocated vehicles at their squashes (tier M): all
17 study vehicles name their producer row id somewhere in the file; 16 of 17 do so in
the first 12 lines (git31's first hit is line 16, then 74, 365, 367, 374 — deep, not
absent); the three SL-PLAN vehicles (`docs/next_rows/A-…`, `E-…`/`F-…`, `G-…`) name
their producer row zero times — a different vehicle form, named here rather than graded
as the study defect. git41's own vehicle is clean (E10: header line 5).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or stop a false ranking), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (brackets/refusals where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference and the READY-outlier split before any lag or READY->done comparison: wave249 tranche-2 span difference is -81 s (done span 62 s minus squash span 143 s), so the 276 s -> 195 s lag fall is arithmetic; and quote the READY span excluding git44 (221 s, not the outlier-inflated 644 s), because git44's 1276 s minimum latency is a late READY clock, 421 s below the next seat (F1, F2).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second and the 12-char builder sha on every fill allocation, SL-PLAN rows included: this brief relays READY on 17/20 and a sha on 3/20 (git43/git44/git50), leaving git3/git6/git7 latency-unrankable and git41's sha payload-only with its object absent from the clone (E6, F4).** | 4 | 5 | 5 | 5 | **19** |
| 3 | **Split filed->READY from READY->squash from squash->done in every landing report, never a pooled time-to-land: this row is 3016 s / 1545 s / 265 s (62.5% seat-side), and the pooled 4826 s misattributes the drain wait to the seat (F5).** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Bound the chain segment before quoting positions: name the 24-commit segment and its four interior ride-alongs (git18/git27/git25/git28), because git41 is 7 of 24 in chain order but 5 of 20 allocated, and "20 consecutive" is false for this sweep (F3).** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Grade "first-try" only in the bounded form — squash count + path commits + brief-relay state — and grep each study vehicle for its producer row before READY: this brief relays no FIX for any seat (weaker than wave241's git23 contrast), while 17/17 study vehicles carry the producer id somewhere and git31's sits at line 16 (E11, F6).** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -81 s span difference (and the
221 s READY span excluding git44's 423 s gap) before ranking any tranche-2 seat by lag
or READY->done, because at -81 s the lag fall is arithmetic and git44's minimum latency
is READY timing, not speed.** Rule 2 lands next (tied 19 with rule 3, ordered first
because it closes n/p legs): it costs one relayed second and one 12-char sha per
allocation and would have made the SL-PLAN seats rankable and git41's builder head
checkable. Rule 3 keeps the 62.5% seat-side share from being read as landing time.
Rules 4-5 are the cheap hygiene pair (name ride-alongs; bounded grading + one grep).

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20b brief (row t_261213021043033308): twenty allocations with done_at 02:00:00Z-02:01:02Z, READY seconds for 17 seats, builder-sha prefixes for git43/git44/git50 only, git41 SEEN+READY 01:30:09Z done 02:00:19Z; probes 02:04:48Z/02:07:27Z OPEN=0; scoped landed >=1098 (cycle249); git5 READY1 pending | 2026-12-13 | tool (60d) | E3/E5/E6/E9/E11/E13; wave table; F2, F4, F6 |
| S2 | git replay this session at HEAD `5134f492`: 24-commit segment `ec7c516` -> ... -> `2f0206f` (01:55:24Z-01:57:47Z, consecutive parents, 4 interior ride-alongs), subject squash `635a8775dd9ae1fa26c35ece23c53134eb8d39f0` (parent `bf48b38cd682`, tree `c4974aeb`, 1 file +285, blob `284290436d0d` == HEAD, ancestor exit 0, 0 refs for the row, 1 squash / 1 path commit, builder object `0c4a96b1…` absent exit 128) | 2026-12-13 | tool (60d) | E2/E6/E7/E8/E10/E11; wave table; F1, F3, F4, F6 |
| S3 | method: the audited row's own landed payload — `studies/git41-wave241-landing-1212.md` (squash `635a877`, study date 2026-12-13): brief-readable line 15, READY block line 258 naming builder sha `0c4a96b152431b3f47fc59afd9b36d477fb6e33e`, deploy of the span-difference and bounded-first-try forms reused here | 2026-12-13 | method (2y) | E3/E6/E7/E10; F1, F4, F6 |
| S4 | tool: burst supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops event `at` `:102-106`, SEEN writer `:537`, READY writer `:538` (branch + 12-char sha from `git rev-parse HEAD` `:532`) | 2026-12-12 | tool (60d) | E2/E5/E6; F4 |
| S5 | tool: lander decision gate — `superleader/land_gate.py` `decide()` `:110-159` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after READY holds (`:134-137`), READY sha must match branch head when given (`:139-143`) | 2026-12-09 | tool (60d) | E11; F6 |
| S6 | method: span-difference and fused-second precedent — `studies/git35-wave247-landing-1212.md` (study date 2026-12-12): READY->done as a point value from a fused SEEN+READY second, span difference -137 s explaining a latency fall by construction, bounded first-try grading | 2026-12-12 | method (2y) | E12 form; F1, F2, F6 |
| S7 | method: this seat's prior audit — `studies/git41-wave230-landing-1212.md` (study date 2026-12-12, the row the audited payload itself audits): M/B/D tiers, two-clock split and producer-row header form extended here, not rebuilt | 2026-12-12 | method (2y) | E10/E11/E12 form; F5, F6 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S9 = 9 dated sources, 8 counted toward the 5 (S9 proven math not counted),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave249-landing-1212.md` -> **28** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave249-landing-1212.md` -> exit 0, `dated=16`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (measured this session by the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).
- Scope: `git status --porcelain` shows only this studies file added; the pre-existing `opencode.json` harness edit is excluded and named in Risks.

## READY

READY: branch `burst/t_261213021043033308`; sha
`4e73c4541301a2d0b8b897369c48b25ac3378607` — the commit that first added this file alone
(one file +326). CHECK output: brief CHECK **28** >= 5
required; freshness exit 0 `dated=16` no STALE; full suite **5093 passed, 4 skipped,
312 xfailed** (exit 0). A restating
commit carries those outputs, so the first commit is not this row's tip. The audited
row's own READY leg is E6/E12 above: SEEN+READY 2026-12-13T01:30:09Z -> squash
`635a877` 01:55:54Z -> LANDED 02:00:19Z, 1810 s — which is why rule 1 ranks first: at a
-81 s span difference (and a 423 s READY gap before git44) the sweep's lag fall and
minimum latency are position arithmetic, and this seat's builder sha is still n/p in
this clone.

## FILES

- studies/git41-wave249-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).

## Risks

- Hub instants (the seventeen READY seconds, the twenty `done_at` values, the probes,
  git5's READY1 second, scoped landed >=1098) are brief-relayed, not read from a live
  board this run; the squash stamps are the only git-side instants in the wave table.
- SEEN and READY are relayed jointly at 01:30:09Z; if the hub stamped them at different
  seconds the 1810 s leg inherits the relay's precision (second values assumed exact as
  relayed). The builder sha's object, claim second and AGENT-PULSE leg are n/p (E2/E4/E6).
- The three SL-PLAN seats have no relayed READY second, so their READY->done legs and
  READY-order positions are refused (n/p), never interpolated from squash order.
- The segment bound `ec7c516^..2f0206f` is defined by this brief's done window
  (02:00:00Z-02:01:02Z) cross-read against consecutive parents; a ride-along whose
  `done_at` fell outside that window would not be in the allocated twenty by
  construction, so the sweep is the brief's twenty inside the measured segment, not a
  claimed complete census of everything the lander touched that night.
- The producer-row sweep keys on the exact producer row id string at each vehicle's
  squash blob; the three SL-PLAN docs are a different vehicle form and are reported
  separately (0 hits), not graded as study defects.
- The pre-existing harness edit to `opencode.json` (present before this row's first edit,
  ` M opencode.json` in `git status --porcelain`) is not this row's work and is left
  unstaged; no key, token or account name is read, written or committed by this row.
