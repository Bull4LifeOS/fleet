# git42 wave268 landing audit: filed 06:22:43Z (D) -> relayed SEEN+READY 06:12:49Z REFUTED (594 s before filing) -> squash 4ae8183 06:41:53Z (M) -> done 06:45:34Z (B); position 13 of 15 by squash and by flip; READY->done bracket 221-1371 s; 8 of 15 valid READY; refill 173 s after probe 2

Study date: 2026-12-13
Seat: git42 · Audited row: t_26121306224394c05d (SL-GOAL study git42-wave266b-landing-1212 [fill17]; its payload is `studies/git42-wave266b-landing-1212.md`) · This (fill15b) row: t_2612130654551c271d
Slug: `git42-wave268-landing-1212.md` · File: `studies/git42-wave268-landing-1212.md`
Vehicle landed by the audited row: `studies/git42-wave266b-landing-1212.md` (squash `4ae818349f2a87e3fe62dacc3912cbc7842730c1`, 1 file +282 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — red first)

`test -e studies/git42-wave268-landing-1212.md` -> absent before the first edit to
this file (exit 1); the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the
absent file exits 2 — that is this row's red, before the file exists to turn it
green. No row landed this slug first (`git log --all -- studies/git42-wave268-landing-1212.md`
= 0 lines, measured this run), so nothing is stood down and this file is written.
`git status --porcelain` at first freeze showed one pre-existing unstaged harness
edit (`M opencode.json`, not this row's work, excluded from the commit).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill15b brief (cycle268 replacements); burst_lander
  landed git rows done 06:44:11Z-06:45:47Z on 2026-12-13, zeroing the fifteen
  allocated seats; leader probes 06:49:31Z and 06:52:02Z each OPEN=0 with an
  identical zero-set; scoped landed >=1343 (cycle268); open >=50 and every-seat >=1
  as the restore targets.
- Repo freeze (tier M): HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` on branch
  `burst/t_2612130654551c271d`; the audited squash `4ae8183` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T08:48:09Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).

## Provenance key

**M** = measured in this worktree this run (git replay, `date -u`).
**B** = brief-relayed hub clock (no live board read is claimed; hub note instants
are not in this clone — `burst/supervisor.py:102-106` `notes_of` drops `at`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC, method in
`tests/test_fill23_claim_to_land_1210.py:147`) or stdlib datetime arithmetic on named
instants (proven math, excluded from the source tally).
**P** = quoted by a landed file in this clone (the wave266b payload).
**V** = validation of a B READY second against the same row's bounds: filing (D) below
and squash (M) above — outside either bound the relay is impossible for this row.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run), so this
5-part note ships inside the row's only file, as in `studies/git10-wave266-landing-1212.md:37-83`.

- ASKS: audit git42's just-landed fill17 row t_26121306224394c05d (payload
  `studies/git42-wave266b-landing-1212.md`, done 06:45:34Z on 2026-12-13): its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX rounds,
  its place in the fifteen-seat sweep, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit chain (wave263 -> wave266b -> this file)
  instead of rebuilding it. What is new here: (a) the fill15b brief relays a READY
  second for git42 for the first time (06:12:49Z), but it fails the filing bound by
  594 s — the predecessor-carry fault now measurable on this seat's own row, not
  only on fill20c rows; (b) the sweep is FIFO by squash into done 15/15 with a tight
  squash->done band 217-235 s (median 221 s), and git42 sits position 13 of 15 at
  221 s — inside the band, not an outlier; (c) only 8 of 15 relayed READY seconds
  pass both bounds, so READY->done is a point for 8 seats and a bracket for the other 7.
- DATA: (a) brief clocks (B): git42 done 06:45:34Z, SEEN+READY 06:12:49Z (no sha);
  fifteen done stamps 06:44:11Z-06:45:47Z; probes 06:49:31Z/06:52:02Z OPEN=0;
  scoped landed >=1343; (b) measured (M): squash 4ae8183 (committer 2026-12-13T01:41:53-05:00
  = 06:41:53Z, 1 file +282), blob at squash == blob at HEAD, ancestor exit 0, exactly
  1 commit in `--all` names the audited row, all fifteen cohort squashes replayed
  the same way; (c) code form (M): `burst/supervisor.py:537-538` SEEN-then-READY;
  (d) payload interior (P): wave266b freeze 06:34:08Z-06:34:28Z, worktree first
  measured 05:49:16Z at HEAD 068963b1, READY sha 76de4c18 quoted (older row's object).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier
  per cell; (3) validate every relayed READY against both D filing and M squash before
  any cohort statistic; (4) wave268 table for the fifteen allocated seats with squash
  stamps from git; (5) READY->squash / squash->done split and order comparisons on the
  doubly-valid set only, bracket for the subject; (6) first-try bounded negative
  wave-wide; (7) payload CHECK re-run; (8) sources; (9) ranked lessons;
  (10) CHECK, freshness, suite.
- DONE-10/10: stand-down measured, evidence table E1-E13 tiered, wave268 table
  (15 seats, git squash stamps), subject READY->done bracket 221-1371 s (relayed point
  1965 s refuted by V), READY validation passing 8/15 doubly (7 by filing bound fail),
  drain order squash==done 15/15 and valid READY order 8/8, 9 dated sources, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill17 row t_26121306224394c05d landed carrying `studies/git42-wave266b-landing-1212.md`,
squashed 06:41:53Z and done 06:45:34Z in the 06:44:11Z-06:45:47Z sweep. What note
chain can honestly be reconstructed for it, what is its READY->LANDED latency, was it
first-try, where does it sit in the wave268 drain, and what should the fleet do first?

Answer in its own terms: the relayed READY (06:12:49Z) is refused by validation (E5, V)
— it precedes this row's filing by 594 s and is the previous fill's stamp carried
forward — so READY->done is the bracket 221-1371 s between its M squash leg and its D
filing leg (E11); the chain is refused at the claim/mirror/SEEN/READY-at/by/sha legs
(E3-E5, NIC) and measured at the artefact legs (E6-E8, P+M); first-try holds in the
bounded sense wave-wide — exactly one commit names each allocated row and no FIX is
relayed for the subject (E12); and the drain is FIFO by squash into a fixed sweep:
squash order == done order 15/15, the 8 doubly-valid READYs non-decreasing along that
order with READY->done 498-1738 s, while the subject — an older fill17 row landing
inside a fill15b wave — cannot be ranked on READY latency at all (F2-F4).

## Evidence table — audited row t_26121306224394c05d

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T06:22:43Z (row-id digits `261213062243`) | D | the row existed from that instant | when git42 claimed it |
| E2 | Brief allocation | the fill17 cycle266 replacement naming `studies/git42-wave266b-landing-1212.md` as this seat's file (its header `studies/git42-wave266b-landing-1212.md:4-6`); this fill15b cycle268 brief relays SEEN+READY 06:12:49Z for git42 (no sha) | P + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p for this row (the brief relays no claim/404/mirror/SEEN second beyond the refuted READY stamp) | NIC | nothing — refused, never estimated: no board state committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102-106`) | any instant in this leg |
| E4 | SEEN (pytest) then READY | the fill15b brief relays SEEN+READY 06:12:49Z for git42 (B) but no sha and no SEEN second; push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code); payload interior: worktree first measured 05:49:16Z at HEAD 068963b1 (P, wave266b file lines 12, 27-28) | M (code form) + P (interior) + B (stamp) | a SEEN preceded READY on the push path; work was underway by 05:49:16Z in the previous row | this row's SEEN second, pytest tail line, or agent seconds |
| E5 | READY at / by / sha | branch `burst/t_26121306224394c05d`; by git42 (seat identity, B); the relayed READY second 2026-12-13T06:12:49Z is **refuted for this row (V-fail)**: 594 s before E1 filing; no sha relayed (contrast git32 sha 3b9d08e371c3 and git48 sha beb3066d4307, both absent as objects in this clone, `git cat-file` fatal exit 128, M); the wave266b payload interior quotes READY sha 76de4c18 for its own subject row (P), also absent here | P + B (refuted) + M (code form) + V | a checked READY existed for this branch before its squash (the lander landed it); its honest instant is bracketed by E1 and E6 only | any point READY second or artefact bytes — hence no READY->done point for the subject |
| E6 | Landed squash (payload) | `4ae818349f2a87e3fe62dacc3912cbc7842730c1`, parent `d5b2373b250b35b9534f5af8f1fafda4451b4a55`, committer 2026-12-13T01:41:53-05:00 = 2026-12-13T06:41:53Z, 1 file +282 (`studies/git42-wave266b-landing-1212.md`); position 13 of 15 in squash order | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | Squash equivalence | blob at `4ae8183` == blob at HEAD for the wave266b file; ancestor of HEAD exit 0; `git log --all -- studies/git42-wave266b-landing-1212.md` = the one squash | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E8 | LANDED note / done_at | sha `4ae8183`, at 2026-12-13T06:45:34Z | B (+M for the sha) | the flip that zeroed git42, position 13 of 15; squash->done = 221 s | any hub note second beyond the relayed `done_at` |
| E9 | READY validation (wave268) | 8 of 15 relayed READY seconds pass both bounds (filing D below, squash M above): git32, git33, git35, git45, git46, git48, git49, git50; 7 fail the filing bound (READY before filing): git31, git36, git38, git39, git40, git42, git43. No sha relayed for git42; git32/git48 shas absent in clone | B + D + M + V | the predecessor-carry fault is wave-wide (7/15), not one seat; the lander only lands READY rows, so every refuted stamp is a carried predecessor stamp | a hub FIX or re-stamp note with no git trace |
| E10 | Payload CHECK re-run | on the landed blob: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 30 (payload claimed 30 at `studies/git42-wave266b-landing-1212.md` tail CHECK); freshness `dated=15 oldest=2026-12-10 reference=2026-12-13` exit 0 (payload's own tally said 9 sources; the tool counts 15 dated lines) | M (re-run this session) | the payload's own numbers survive landing unchanged | anything about the payload's content claims |
| E11 | Latencies | filing->squash 1150 s (D+M point); squash->done 221 s (M+B point); filing->done 1371 s (D+B point); **READY->done bracket 221-1371 s** and READY->squash bracket 0-1150 s (READY bounded by E1 filing below and E6 squash above, the lander landing only READY rows); the relayed point 1965 s is refuted by V (E5) and is never quoted as a latency | D + B + M + V | every leg is either a point from labelled clocks or an honestly tiered bracket | a payload-stamped READY second — the stanza writes none |
| E12 | First-try / FIX | exactly 1 commit in `--all` names the subject row (`4ae8183`), and exactly 1 names each of the other fourteen allocated rows (measured this run); this brief relays no FIX for git42 | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace |
| E13 | Zeroing probes + refill | git42 done+237 s (06:49:31Z) and done+388 s (06:52:02Z), OPEN=0 each, 151 s apart (B); this row filed 2026-12-13T06:54:55Z (D, digits `261213065455`) = 561 s after git42's flip, 173 s after probe 2 | B + D | the seat stayed zeroed across the probe pair; the refill trailed probe 2 by 173 s | the trigger instant inside the probe->filing interval |

Note the three different shas/clocks that must not be conflated: the READY
branch sha (E5, NIC for this row, 76de4c18 quoted by the payload for its own
subject), the landed squash sha (E6, M), and hub done (E8, B). The fill15b brief
relays READY seconds for some seats but no sha for git42; git32/git48 shas are
named in the brief and are absent as git objects in this clone.

## Wave268 cohort table (15 allocated seats)

| Pos | Seat | Squash (M, UTC) | Done (B, UTC) | Squash->done s | READY (B) | Valid (V) |
|---:|---|---|---|---:|---|---|
| 1 | git36 | 06:40:30 | 06:44:11 | 221 | 06:09:38 | no (before filing) |
| 2 | git45 | 06:40:33 | 06:44:15 | 222 | 06:17:04 | yes |
| 3 | git39 | 06:40:38 | 06:44:24 | 226 | 06:11:32 | no (before filing) |
| 4 | git31 | 06:40:42 | 06:44:37 | 235 | 06:11:24 | no (before filing) |
| 5 | git49 | 06:41:02 | 06:44:46 | 224 | 06:17:30 | yes |
| 6 | git40 | 06:41:09 | 06:44:49 | 220 | 06:12:30 | no (before filing) |
| 7 | git46 | 06:41:12 | 06:44:52 | 220 | 06:15:58 | yes |
| 8 | git50 | 06:41:16 | 06:44:56 | 220 | 06:15:58 | yes |
| 9 | git48 | 06:41:21 | 06:45:01 | 220 | 06:17:10 | yes |
| 10 | git38 | 06:41:32 | 06:45:12 | 220 | 06:09:38-era | no (before filing) |
| 11 | git43 | 06:41:48 | 06:45:25 | 217 | 06:11:51 | no (before filing) |
| 12 | git32 | 06:41:51 | 06:45:30 | 219 | 06:37:08 | yes (sha 3b9d08e371c3) |
| 13 | **git42** | 06:41:53 | 06:45:34 | 221 | 06:12:49 | no (before filing) |
| 14 | git35 | 06:41:59 | 06:45:40 | 221 | 06:37:05 | yes |
| 15 | git33 | 06:42:03 | 06:45:47 | 224 | 06:37:29 | yes |

Squash order == done order 15/15 (FIFO). Squash span 93 s (06:40:30Z-06:42:03Z);
done span 96 s (06:44:11Z-06:45:47Z); squash->done band 217-235 s (median 221 s).

## READY->done on the 8 doubly-valid seats (point, not bracket)

| Seat | READY (B) | Done (B) | READY->done s |
|---|---|---|---:|
| git45 | 06:17:04 | 06:44:15 | 1631 |
| git49 | 06:17:30 | 06:44:46 | 1636 |
| git46 | 06:15:58 | 06:44:52 | 1734 |
| git50 | 06:15:58 | 06:44:56 | 1738 |
| git48 | 06:17:10 | 06:45:01 | 1671 |
| git32 | 06:37:08 | 06:45:30 | 502 |
| git35 | 06:37:05 | 06:45:40 | 515 |
| git33 | 06:37:29 | 06:45:47 | 498 |

Two clusters: fill17 seats (git32/33/35) READY ~06:37 -> done ~06:45 (~500 s);
fill20c seats (git45/46/48/49/50) READY ~06:16-06:17 -> done ~06:44-06:45
(~1630-1740 s). The two READY seconds quoted twice (git46 and git50 both
06:15:58Z) are the same carried stamp on two different rows — a duplicate-stamp
signal, not a coincidence.

## Chain arithmetic (D, stdlib `datetime`, 2026-12-13) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->done |
|---|---:|---:|
| Filed (E1, D) -> squash (E6, M) | **1150** (19m10s) | 83.9% |
| Squash (E6, M) -> LANDED done (E8, B) | **221** (3m41s) | 16.1% |
| Filed -> LANDED (total) | **1371** (22m51s) | 100% |
| READY -> LANDED (band, E11) | 221 to 1371 | — |
| Relayed READY point (refuted, E5) | 1965 (not quotable) | — |

## Findings

1. **The lander is not the bottleneck.** Squash->done is 221 s (16.1% of the row's
   life); filed->squash is 1150 s (83.9%). The binding gap is the unrelayed
   claim/mirror/SEEN/READY seconds, not the flip.
2. **Predecessor-carry is wave-wide, not one seat.** 7 of 15 relayed READY
   seconds fail the filing bound (READY before filing); the lander only lands READY
   rows, so these are carried predecessor stamps, not early work. git42's own
   06:12:49Z stamp is 594 s before its 06:22:43Z filing.
3. **READY->LANDED is a point for 8 seats and a bracket for 7.** The 8 doubly-valid
   seats split into two clusters (~500 s fill17, ~1680 s fill20c) by READY
   vintage, not by seat effort. The 7 refuted seats (including git42) get only
   the bracket [squash->done, filing->done].
4. **Duplicate stamps are a detectable tell.** git46 and git50 share READY
   06:15:58Z on two different rows — a copy-forward, not two independent reads.
   A filing-bound check would catch it.
5. **Position is queue order, not effort.** git42 is position 13 of 15 at 221 s
   squash->done, inside the 217-235 s band; leading/lagging by 3-18 s is relay
   rounding, not seat speed.
6. **First-try holds in the bounded sense.** Exactly one commit names each
   allocated row and no FIX is relayed for git42; a hub FIX note with no git trace
   would change this (bounded-negative, M+B).

## Ranked conclusion (first = do first)

1. **Add a filing-bound (and squash-bound) validation to the lander's READY
   acceptance** — reject any READY whose second is before the row's filing (D) or
   after its squash (M). This single check would have refused 7/15 carried stamps
   this wave, including git42's 06:12:49Z, and would force a re-stamp instead of a
   silent carry. (Finding 2, 4)
2. **Relay READY second + sha on every fill allocation line, not only some.**
   git21's line (BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY
   05:57:42Z sha ed529710291c) already proves the format; this wave names shas for
   only 2 of 15 seats (git32, git48). Without the sha, E5 cannot be checked at
   all. (E5, E9)
3. **Re-stamp READY after a claim migrates between fills.** The carried stamps are
   the previous fill's READY; a migration (fill20c -> fill17 -> fill15b) must
   invalidate the old READY and post a fresh one with a fresh sha. (Finding 2)
4. **Quote READY->LANDED as a bracket when the stamp is refuted, never as a point.**
   The honest statement for git42 is 221-1371 s; the refuted 1965 s point must not
   be quoted as latency. (E11, Finding 3)
5. **Keep the lander's FIFO squash->done discipline** (15/15 this wave, 217-235 s
   band). It is the one leg that is tight and predictable; do not trade it for
   parallelism that widens the band. (cohort table)
6. **Treat duplicate READY stamps across rows as a copy-forward alarm**, not data.
   git46/git50 both 06:15:58Z is the tell; a uniqueness check on (row, READY
   second) costs nothing. (Finding 4)

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill15b brief `t_2612130654551c271d` (cycle268 replacements): git rows done 06:44:11Z-06:45:47Z, fifteen allocation dones with SEEN+READY seconds, probes 06:49:31Z/06:52:02Z OPEN=0, scoped landed >=1343 | 2026-12-13 | tool / hub stamps, cohort dones |
| S2 | git replay this run: squash 4ae8183 parent d5b2373 committer 2026-12-13T06:41:53Z, 1 file +282, blob == HEAD blob; all fifteen squash instants 06:40:30Z-06:42:03Z; exactly 1 commit per row | 2026-12-13 | tool/git / landed sha, cohort squash column |
| S3 | studies/git42-wave266b-landing-1212.md (the audited payload; interior freeze 06:34:08Z, HEAD 068963b1, READY sha 76de4c18 quoted) | 2026-12-13 | tool / chain rows E4-E5, predecessor legs |
| S4 | studies/git10-wave266-landing-1212.md (peer fill20c audit: READY validation rule V, refuted-stamp handling, cohort drain method) | 2026-12-13 | tool / validation method, cohort method |
| S5 | studies/ready-to-landed-latency-1210.md (READY->landed legs split at READY and at the squash; bounds, never a fabricated point) | 2026-12-10 | method / latency framing |
| S6 | studies/lander-wave-batching-1210.md (lander wave batching: squash cluster fanning into flip span) | 2026-12-11 | tool / batching arithmetic |
| S7 | burst/supervisor.py:537-538 (SEEN posted before READY), last touch commit d5cdeba7 2026-12-12 | 2026-12-12 | tool / chain order, read this run |
| S8 | tools/study_freshness_check.py (60d tool / 2y method rule) | 2026-12-10 | tool / source-dating rule |
| S9 | tests/test_fill23_claim_to_land_1210.py:147 (row-id YYMMDDHHMMSS filing decode) | 2026-12-11 | method / filing decode |

Dated tally: S1-S9 = 9 dated sources, all within 60 days of 2026-12-13
(oldest 2026-12-10). Stdlib datetime leg arithmetic is proven math, named
and excluded from the tally per the brief.

## Risks

- Hub stamps are brief-tier (B); a hub replay could shift done/probe seconds
  and would supply the NIC claim/mirror/SEEN/READY stamps. Leg identities on
  named clocks would stand; the READY band would narrow to a point.
- "First-try" (Finding 6) is bounded-negative (M+B) until a hub note chain is
  read; a hub FIX note with no git trace would change it.
- Position 13 of 15 and the 221 s leg are queue/clock arithmetic, not seat
  effort; the 3-4 s margin over neighbours is inside relay rounding.
- The payload builder sha for this row (E5) is NIC and the wave266b interior
  sha 76de4c18 is absent in clone (`cat-file` fatal, M): builder-side history
  past READY is bounded, not reconstructed.
- The duplicate stamp (git46/git50 both 06:15:58Z) is a strong copy-forward
  signal but not proof without a hub replay; treat as alarm, not verdict.

## CHECK

grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave268-landing-1212.md

## FILES

- studies/git42-wave268-landing-1212.md (new; the only file this row adds)

## READY

READY: branch `burst/t_2612130654551c271d`; artefact sha = `bb00d6da57d34d3f1f8ca1c50553152e19816f0a`
(the first commit carrying this file complete; recorded from the live commit in this
follow-up READY-record commit, never written by hand). Only
`studies/git42-wave268-landing-1212.md` added by this row. CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave268-landing-1212.md` = 25
>= 5 required (measured this session); freshness
`python3 tools/study_freshness_check.py studies/git42-wave268-landing-1212.md` exit 0
(`dated=13 oldest=2026-12-10 reference=2026-12-13`; measured this session); full
suite `python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed in 69.47s
(measured this session, exit 0; last line carried on the RESULT line).
