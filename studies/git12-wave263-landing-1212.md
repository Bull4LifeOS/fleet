# git12 wave263 landing 1212: auditing my own fill25 row t_26121304471483fad5 — brief-relayed SEEN+READY 03:56:04Z sha `1fc2c0d5987f` REFUTED (precedes filing 04:47:14Z by 3070 s; both are the predecessor row's, `studies/git12-wave259-landing-1212.md:110,135`), squash `82e44d6` 05:26:38Z, done 05:35:14Z (squash->done 516 s; READY->done a bracket 516-2880 s, never the naive 5950 s), position 5/22 in both squash and done order, only 6/22 relayed READYs validate wave-wide (16 equal the predecessor wave's per-seat READY seconds), squash order == done order 22/22, valid READYs non-decreasing along squash order (6/6), lags fall 522 s -> 314 s on a -208 s span difference with five upticks, the 05:25:00Z-05:33:30Z HEAD window holds the 22 allocated commits plus 3 riders breaking the parent chain twice, refill filed 179 s after probe 2

Study date: 2026-12-13
Seat: git12 · Audited row: t_26121304471483fad5 (SL-GOAL study git12-wave259-landing-1212 [fill25]; its payload is `studies/git12-wave259-landing-1212.md`) · This (fill22c) row: t_2612130544033dd84e
Slug: `git12-wave263-landing-1212.md` · File: `studies/git12-wave263-landing-1212.md`
Vehicle landed by the audited row: `studies/git12-wave259-landing-1212.md` (squash `82e44d6a9427d10c081f4c1962d2c4fc581ec16a`, 1 file +348 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git12-wave263-landing-1212.md` -> ABSENT before the first edit to
this file (`TARGET_ABSENT_RED`); `ls studies/ | grep wave263` -> no files;
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave263-landing-1212.md` -> exit 2 on the
absent file — that is this row's red, before the file exists to turn it green. No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22c brief (cycle263 replacements); burst_lander
  swept READY rows done 05:34:45Z-05:37:33Z on 2026-12-13, zeroing the 22 allocated
  seats; leader probes 2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z each OPEN=0,
  identical zero-set; scoped landed >=1264 (cycle263); open >=50 and every-seat >=1 as
  the restore targets.
- Repo freeze (tier M): HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`
  (committer 2026-12-13T00:46:54-05:00 = 05:46:54Z); all 22 allocated wave263
  squashes are on HEAD's log (measured this run, one `git log HEAD --grep <row>` per seat).
- Wall-clock freeze (tier M): 2026-12-13T05:50:19Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone (the audited payload's own READY stanza). **NIC** = not in clone,
named and never filled. **V** = validation of a B second against the D filing instant of
the same row (READY earlier than filing is impossible and is excluded by name).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2;
`tools/study_freshness_check.py` present), so this 5-part note ships inside the row's
only file, as in `studies/git12-wave259-landing-1212.md:39-82`.

- ASKS: audit my own just-landed row t_26121304471483fad5 (brief: done 05:35:14Z):
  its note chain claim/BURST -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX
  rounds, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row
  ids + note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git12-wave251` -> `git12-wave255` ->
  `git12-wave259` -> this file) and apply wave259's own rule 1 (validate the relayed
  READY against filing) to this brief before quoting any latency. What is new here:
  (a) the validation fails at scale — only 6/22 relayed READYs validate, and the 16
  failures are not typos: each relayed second equals that seat's READY second from the
  predecessor wave (wave259 table `studies/git12-wave259-landing-1212.md:129-155` for
  the 04:47-filed seats, wave259b H1/tables for the 04:54-filed seats), i.e. the
  per-seat relay was carried forward across cycles instead of keyed by row id;
  (b) the subject itself is one of the 16: its relayed 03:56:04Z / `1fc2c0d5987f` are
  proved against the predecessor row t_261213034212d6f402 in the landed payload
  (`studies/git12-wave259-landing-1212.md:62,110,135`), and the payload stanza for
  fad5 stamps no time either (`studies/git12-wave259-landing-1212.md:335`), so the
  subject's READY is a bracket [filing, squash], not a point; (c) the drain is still
  FIFO — squash order == done order 22/22 and the 6 valid READYs are non-decreasing
  along squash order — but the parent chain breaks twice where rider commits landed
  inside the window (git35's parent is a SL-PLAN rider, git13's likewise).
- DATA: (a) brief clocks (B): subject SEEN+READY relay 03:56:04Z sha `1fc2c0d5987f`,
  done 05:35:14Z, tagged [fill23] (its own squash message says [fill25]); 21 sibling
  allocations with SEEN+READY and done seconds (git11 sha `0cbf4469448c`, git16 sha
  `10e01287ecf8`, git20 sha `bebf41659158`, git23 sha `a90de686449d`, BURST404 seconds
  for git16/git17/git29/git42 at 04:10:47Z/04:10:34Z/04:10:27Z/04:10:26Z); probes
  05:38:20Z/05:41:04Z OPEN=0; scoped landed >=1264 cycle263; (b) measured in this clone
  (M): subject squash `82e44d6a9427` (parent `c255ac3d8e14` git15, committer
  2026-12-13T00:26:38-05:00 = 05:26:38Z, 1 file +348), blob `39b419fe7010` == HEAD blob,
  ancestor of HEAD, brief and payload artefact shas both absent (`git cat-file` fatal
  exit 128), exactly 1 commit names the subject row across all refs, and 1 commit names
  each of the other 21 allocated rows; (c) payload clocks (P): READY stanza at
  `studies/git12-wave259-landing-1212.md:333-344` (branch + artefact sha, no timestamp).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier
  per cell; (3) validate every relayed READY against its D filing before any cohort
  statistic; (4) wave263 table for the 22 allocated seats with squash stamps from git;
  (5) READY->squash / squash->done split and order comparisons on the valid subset
  only, bracket for the subject; (6) first-try bounded negative wave-wide; (7) payload
  CHECK re-run; (8) window census; (9) sources; (10) ranked lessons; (11) CHECK,
  freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave263 table
  (22 seats, git squash stamps), subject READY->done bracket 516-2880 s (naive 5950 s
  refuted by V), READY validation passing 6/22 (denominator 6, 16 excluded
  by name as predecessor carries), drain order squash==done 22/22 with valid READYs
  non-decreasing (6/6), 8 dated sources, ranked conclusion (first = do first),
  CHECK/freshness/suite measured below.

## Question

My fill25 row t_26121304471483fad5 landed in the 05:34:45Z-05:37:33Z sweep at
05:35:14Z, carrying `studies/git12-wave259-landing-1212.md`, and the fill22c brief
relays its SEEN+READY as 03:56:04Z sha `1fc2c0d5987f` [fill23]. What note chain can
honestly be reconstructed for it, what is its READY->LANDED latency, was it first-try,
where does it sit in the wave263 drain, and what should the fleet do first?

Answer in its own terms: the relayed READY is refused by validation (E5, V) — it
precedes fad5's filing by 3070 s and belongs to the predecessor row — so the subject's
READY->done is the bracket 516-2880 s between its M squash leg and its D filing leg
(E11); the chain is refused at the hub-note-text legs (E3/E4, NIC) and measured at the
artefact legs (E6-E8, P+M); first-try holds in the bounded sense wave-wide — exactly
one commit names each allocated row and no FIX is relayed for the subject (E9); and
the drain is FIFO by squash into a fixed sweep: squash order == done order 22/22, the
6 valid READYs non-decreasing along that order, READY->done on the valid subset a
tight 1410-1454 s while the 16 invalid relays would have pooled a meaningless
1410-6121 s (F2-F5).

## Evidence table — audited row t_26121304471483fad5

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:47:14Z (row-id digits `261213044714`) | D | the row existed from that instant | when git12 claimed it |
| E2 | Brief allocation | the fill22c cycle263 replacement naming `studies/git12-wave263-landing-1212.md` as this seat's file; the audited row is the fill25 allocation that landed `studies/git12-wave259-landing-1212.md` (its squash message reads [fill25], `82e44d6`; the brief's [fill23] tag is the predecessor's) | P (payload header `studies/git12-wave259-landing-1212.md:4-6`) + B + M | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p for this row (the brief relays BURST404 seconds only for the fill7e seats git16/git17/git29/git42) | NIC | nothing — refused, never estimated: no board state committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102`) | any instant in this leg |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: …` posted only on green, then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model |
| E5 | READY at / by / sha | branch `burst/t_26121304471483fad5`, payload artefact sha `cf4bd63ef39b126ab7aad51fc8703043c3412d07` (payload stanza `studies/git12-wave259-landing-1212.md:335`, **no timestamp**); the brief-relayed READY second 2026-12-13T03:56:04Z and sha `1fc2c0d5987f` are **refuted for this row**: 3070 s before E1 filing (V-fail), and both values are the predecessor row t_261213034212d6f402's READY (`studies/git12-wave259-landing-1212.md:110,135`); both shas fatal (`git cat-file` exit 128) in this clone | P + B (refuted) + M (code form `burst/supervisor.py:538`) + V | a READY existed for this branch before its squash (the lander landed it); its honest instant is bracketed by E1 and E6 only | any point READY second or artefact bytes — hence no READY->done point for the subject |
| E6 | Landed squash | `82e44d6a9427d10c081f4c1962d2c4fc581ec16a`, parent `c255ac3d8e14de1f18cfe6ff417ccb8b7f02d6e8` (git15), committer 2026-12-13T00:26:38-05:00 = 05:26:38Z, 1 file +348 -0 (`studies/git12-wave259-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id; position 5/22 in squash order | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | at 2026-12-13T05:35:14Z (sha `82e44d6` per E6) | B (+M for the sha) | the row left the seat at this instant; squash->done lag = 516 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `39b419fe7010922b19d1d37a1d56aa813d8a8866` at `82e44d6` == blob at HEAD for the wave259 file; ancestor of HEAD exit 0; `git log --all --grep t_26121304471483fad5` = the one squash | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the subject row, and exactly 1 names each of the other 21 allocated rows; this brief relays no FIX for git12; the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`) | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE` = 31 (payload claimed 31 at `studies/git12-wave259-landing-1212.md:313-314`); freshness `dated=16 oldest=2026-12-09 reference=2026-12-13` exit 0 (payload claimed 16) | M (re-run this session) | the payload's own numbers survive landing unchanged — the wave259 F6 result repeated on its successor audit | anything about the payload's content claims |
| E11 | Latencies | filing->squash 2364 s (D+M point); squash->done 516 s (M+B point); filing->done 2880 s (D+B point); **READY->done bracket 516-2880 s** and READY->squash bracket 0-2364 s (READY bounded by E1 filing below and E6 squash above, the lander landing only READY rows); the brief-relayed point 5950 s is refuted by V (E5) and is never quoted as a latency | D + B + M + V | every leg is either a point from labelled clocks or an honestly tiered bracket | a payload-stamped READY second — the stanza writes none |

## Wave position — wave263 allocated seats (22 commits, squash order == done order)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at`
and SEEN+READY seconds from this brief, tier D filing from row-id digits. Seats whose
relayed READY fails V are marked INV and contribute no READY statistic. Rows are
ordered by done instant, which is also squash order (22/22, measured). The parent
chain is contiguous in three segments (positions 1-10, 11-13, 14-22); positions 11
and 14 are rooted at rider commits inside the window (F4). These 22 are the brief's
allocated zeroed seats; the HEAD log searched over 05:25:00Z-05:33:30Z on 2026-12-13
contains exactly these 22 commits plus 3 riders (F6).

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git11 | `b25942e6eca4` | 05:26:03Z | 05:10:31Z valid | 05:34:45Z | 522 | 1454 |
| 2 | git29 | `5a0a422eb239` | 05:26:14Z | 05:10:47Z valid | 05:34:56Z | 522 | 1449 |
| 3 | git16 | `1adf4f979ce4` | 05:26:21Z | 05:10:58Z valid | 05:35:02Z | 521 | 1444 |
| 4 | git15 | `c255ac3d8e14` | 05:26:26Z | 03:59:46Z INV | 05:35:09Z | 523 | refuted |
| 5 | git12 | `82e44d6a9427` | 05:26:38Z | 03:56:04Z INV | 05:35:14Z | 516 | bracket 516-2880 |
| 6 | git20 | `6176dfeb5720` | 05:26:45Z | 03:56:19Z INV | 05:35:19Z | 514 | refuted |
| 7 | git23 | `34b338c72a3b` | 05:26:48Z | 05:11:51Z valid | 05:35:24Z | 516 | 1413 |
| 8 | git17 | `73d5dae19127` | 05:26:54Z | 05:11:56Z valid | 05:35:32Z | 518 | 1416 |
| 9 | git22 | `9034843d3339` | 05:27:03Z | 04:10:49Z INV | 05:35:38Z | 515 | refuted |
| 10 | git32 | `7cad736bbaf8` | 05:27:05Z | 03:55:51Z INV | 05:35:44Z | 519 | refuted |
| 11 | git35 | `ba6181b50801` | 05:27:18Z | 03:57:05Z INV | 05:36:14Z | 536 | refuted |
| 12 | git42 | `2ebede2d8f83` | 05:27:23Z | 05:12:49Z valid | 05:36:19Z | 536 | 1410 |
| 13 | git14 | `aaf15d8f963a` | 05:27:28Z | 04:01:54Z INV | 05:36:24Z | 536 | refuted |
| 14 | git13 | `bbc144337bef` | 05:28:54Z | 04:01:01Z INV | 05:36:36Z | 462 | refuted |
| 15 | git26 | `d504b47e7cb9` | 05:29:30Z | 04:15:49Z INV | 05:36:43Z | 433 | refuted |
| 16 | git28 | `da576c3411f9` | 05:29:54Z | 04:12:50Z INV | 05:36:52Z | 418 | refuted |
| 17 | git25 | `56bdbbc84ad9` | 05:30:15Z | 04:13:28Z INV | 05:37:00Z | 405 | refuted |
| 18 | git19 | `50e6bffcf525` | 05:31:01Z | 03:55:34Z INV | 05:37:11Z | 370 | refuted |
| 19 | git27 | `d933058ee26e` | 05:31:25Z | 03:55:16Z INV | 05:37:17Z | 352 | refuted |
| 20 | git30 | `c1b461fbd9c1` | 05:31:41Z | 04:12:25Z INV | 05:37:22Z | 341 | refuted |
| 21 | git33 | `10c151233738` | 05:32:06Z | 03:56:32Z INV | 05:37:29Z | 323 | refuted |
| 22 | git24 | `16f4ea083129` | 05:32:19Z | 04:14:44Z INV | 05:37:33Z | 314 | refuted |

Derived wave numbers (all stdlib, this run): allocated squash span **376 s**
(05:26:03Z-05:32:19Z), allocated done span **168 s** (05:34:45Z-05:37:33Z), span
difference **-208 s**; lags fall 522 -> 314 s (endpoints, exactly the span difference)
with five upticks: git16 521 s -> git15 523 s (+2), git20 514 s -> git23 516 s (+2),
git23 516 s -> git17 518 s (+2), git22 515 s -> git32 519 s (+4), git32 519 s -> git35
536 s (+17, across the rider insertions between them, F4). Squash order == done order
22/22 measured. The 6 valid READYs (05:10:31Z git11, 05:10:47Z git29, 05:10:58Z
git16, 05:11:51Z git23, 05:11:56Z git17, 05:12:49Z git42) are non-decreasing along
squash order — 6/6, no inversions. Valid filing->READY ranges 1017 s (git23, filed
04:54:54Z) to 3746 s (git42, filed 04:10:23Z; the four fill7e seats cluster at
3625-3746 s because their READYs waited on BURST-404 -> mirror, brief-relayed BURST404
seconds 04:10:26Z-04:10:47Z against READYs at 05:10:47Z-05:12:49Z). Valid
READY->done ranges 1410-1454 s (44 s spread); valid READY->squash 874-932 s; valid
squash->done 516-536 s. The 16 invalid relays precede their filings by 2199 s (git22)
to 3134 s (git27); pooled blindly they would price READY->done at 1410-6121 s (4711 s
spread) — an artefact of the carry-forward, not a measurement. Refill: last allocated
done 05:37:33Z -> probe 1 05:38:20Z (47 s, OPEN=0) -> probe 2 05:41:04Z (164 s gap,
OPEN=0; 211 s after the last allocated done) -> this row filed 2026-12-13T05:44:03Z
(D) = 179 s after probe 2, 390 s after the last allocated done.

## Findings

**F1 — The subject's READY point does not exist in any honest tier (E5/E11).**
The wave259 payload stanza (`studies/git12-wave259-landing-1212.md:335`) carries
branch + artefact sha and no timestamp — the fifth successor running on this seat
carrying that gap (wave247 named it, wave251 rule 3 / wave259 rule 4 said to fix it;
the wave255, wave259 and now this audit still measure around it). This wave the brief
tier, which saved the point in wave259, is itself refuted for git12: 03:56:04Z /
`1fc2c0d5987f` are the predecessor row's values, proved in the landed payload
(`studies/git12-wave259-landing-1212.md:110,135`), and impossible for fad5 (3070 s
before its filing). The subject's honest READY->done is therefore the bracket
516-2880 s, and any 5950 s figure is a stale relay wearing a point's clothes.

**F2 — Validation fails 16/22 this wave, by exact predecessor carry-forward (V).**
Every invalid relayed second equals that seat's predecessor-wave READY second:
for the twelve 04:47-filed seats the wave259 table
(`studies/git12-wave259-landing-1212.md:129-155`: git27 03:55:16Z, git19 03:55:34Z,
git32 03:55:51Z, git12 03:56:04Z, git20 03:56:19Z, git33 03:56:32Z, git35 03:57:05Z,
git15 03:59:46Z, git13 04:01:01Z, git14 04:01:54Z, git22 04:10:49Z), and for the
04:54-filed fill10b seats the wave259b H1/tables (git24 04:14:44Z at
`studies/git24-wave259b-landing-1212.md:1`, git25 04:13:28Z, git26 04:15:49Z, git28
04:12:50Z, git30 04:12:25Z in its table lines 179-186). The relay is keyed by seat,
not by row id: row id and done_at were refreshed, READY second (and for git12/git20/
git32/git33/git35 the [fill23] tag) were not. The 6 valid relays are exactly the
seats whose seconds are current-cycle (the four fill7e mirror seats plus git11 and
git23). Wave255 fell to 21/22 on one stale relay; wave259 passed 25/25; wave263
passes 6/22 — the denominator published by rule 1 is what keeps the three waves
comparable at all.

**F3 — On the valid subset the drain is tight and FIFO; pooled, it is fiction.**
Valid READY->done 1410-1454 s (44 s spread) split into READY->squash 874-932 s and
squash->done 516-536 s: a queue leg and a flip leg, both narrow, shared by seats
filed in three different bursts (04:10 fill7e, 04:47 git11, 04:54 git23). The subject
sits at squash position 5/22 with lag 516 s — the valid cohort's flip-leg floor —
but its queue leg is only bracketed (0-2364 s), so no seat-speed reading attaches to
git12 this wave. The pooled 1410-6121 s range a blind reader would quote prices the
carry-forward lag (predecessor READY to current done), nothing else.

**F4 — The lag fall is the span difference; the upticks and chain breaks are riders.**
Done span 168 s minus squash span 376 s = -208 s, and endpoint lags fall 522 -> 314 s
by construction. The HEAD window 05:25:00Z-05:33:30Z holds 25 commits: the 22
allocated plus 3 riders — git4's fill22b wave256 study `de14105` (05:27:10Z), git2's
SL-PLAN round 41 (areas I) `1913b88` (05:27:14Z, the parent of position 11 git35),
and git9's SL-PLAN round 41 (areas G H) `31797ca` (05:28:13Z, parent of position 14
git13). The allocated parent chain is therefore three contiguous segments, not one
(contrast wave259's single chain with no riders). The largest lag uptick, git32
519 s -> git35 536 s (+17 s), spans exactly those two rider insertions (squash gap
13 s against a done gap of 30 s); the plunge git14 536 s -> git13 462 s (-74 s) is
git13's squash arriving 86 s after git14's across the git9 rider against a 12 s done
gap. Rider insertions, not seat behaviour, move the interior lags.

**F5 — Two owners inside READY->done, now with a third honesty condition.**
READY->squash (lander queue) and squash->done (hub flip) remain different owners
with different spreads (valid subset 58 s vs 20 s), and pooling them hides both —
wave259's rule 3 stands. This wave adds the precondition: neither leg exists as a
point for 16 of 22 seats until the relay is re-keyed, so the split must be reported
on the valid subset (denominator stated) or as brackets. (First-try, E9: exactly one
commit names each allocated row and no FIX is relayed for the subject, so no FIX
round after READY is visible in git evidence for any of the 22 — bounded form only,
as in wave255/wave259.)

**F6 — The payload's own CHECK block reproduces again, the window carries riders this
time, and refill is 179 s (E10, wave table).** Re-running the landed wave259
artefact's named commands on its landed blob: `grep -cE` = 31 = claimed 31; freshness
`dated=16 oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed 16. The
05:25:00Z-05:33:30Z HEAD window holds 25 commits — 22 allocated plus the 3 riders
named in F4 — so a window census and the brief's allocated census diverge here,
unlike wave259's exact window and like wave255's two riders. On refill: probe 2
(05:41:04Z, OPEN=0) -> this row filed (05:44:03Z, D) is 179 s, against wave259's
180 s — same order of magnitude, with the caveat that this file measures only its
own row's filing instant.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
stop a stale/queue/cohort artefact being read as seat speed), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets/tier labels where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second against the row-id filing decode (D) before any cohort use, publish the denominator it returns, and on failure name the value refuted: here 6/22 validate (filing->READY 1017-3746 s) and 16 are excluded as predecessor carries (2199-3134 s before filing); the subject's READY->done is then a bracket (516-2880 s), never the naive 5950 s. Wave255 fell to 21/22 on this check, wave259 passed 25/25, wave263 to 6/22 — the check is the only thing making the waves comparable.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Key the brief relay by row id, never by seat: the allocation generator must pull SEEN+READY (and the cycle tag) from the row it files, not carry the seat's previous line forward with a fresh row id and done_at. Here 16/22 relays are the predecessor wave's seconds under this wave's row ids; re-keying by row id removes the failure class at the source instead of catching it downstream.** | 5 | 4 | 3 | 5 | **17** |
| 3 | **Quote filing cohorts and the sweep epoch before any pooled latency, and restrict READY statistics to the validated subset with its denominator: valid READY->done 1410-1454 s here (fill7e seats waited ~3600 s on BURST-404 -> mirror before READY, so filing->READY must also be cohort-split), squash==done order 22/22, the -208 s span difference, and the fixed done window 05:34:45Z-05:37:33Z.** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Split READY->done at the squash on the validated subset (READY->squash 874-932 s lander queue; squash->done 516-536 s hub flip, here), tier-labelled; for invalid relays report the bracket [squash->done lag, filing->done], never one pooled number across the valid/invalid mix.** | 5 | 5 | 4 | 4 | **18** |
| 5 | **Write the READY second in the payload READY stanza as well as relaying it on the brief: this subject measures no point at all because the landed wave259 stanza (`studies/git12-wave259-landing-1212.md:335`) stamps no time and the brief relay is the predecessor's — five successors running on this seat have carried the gap.** | 4 | 5 | 4 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: validate the relayed READY second against
the D filing decode before computing any cohort latency, because this wave proves the
failure is systematic, not a typo: 16 of 22 relays are the previous cycle's seconds,
and every pooled number built on them (READY->done 1410-6121 s, cohort bands, seat
ranks) is fiction until the denominator (6/22) is settled.** Rule 2 lands next: it
removes the carry-forward at the generator so rule 1 passes clean instead of
excluding three quarters of the wave. Rule 3 keeps the valid subset's tight
1410-1454 s from being read as one cohort's speed across three filing bursts.
Rule 4 assigns the queue and flip legs to their owners. Rule 5 closes the
payload-tier gap five successors have carried.

First executable step (rule 1, as its own builder row — no code in this study row):
in the allocation/brief generator, compare each relayed `SEEN+READY` second to the
row-id filing decode of the row being filed; on failure print the row with
`READY INVALID (precedes filing by N s)` and a corrected relay keyed by that row id
or explicit NIC, never the seat's previous second; on success print the valid count
(`READY 6/22 valid`) beside the allocation so the denominator travels with the brief.
Check: the brief CHECK, the freshness tool and `python3 -m pytest -q` green on that
row, plus a fixture row whose READY precedes filing. No new cap: a validation and a
label, not a limit.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22c brief (row t_2612130544033dd84e): sweep done 05:34:45Z-05:37:33Z, subject git12 relayed SEEN+READY 03:56:04Z sha `1fc2c0d5987f` done 05:35:14Z, 21 sibling allocations with SEEN+READY/done seconds (git11 sha `0cbf4469448c`, git16 sha `10e01287ecf8`, git20 sha `bebf41659158`, git23 sha `a90de686449d`), BURST404 seconds for git16/git17/git29/git42, probes 05:38:20Z/05:41:04Z OPEN=0, scoped landed >=1264 (cycle263) | 2026-12-13 | tool (60d) | E2/E5/E7; wave table; F1-F3, F6 |
| S2 | git replay this session at HEAD `068963b1`: 22 allocated squashes 05:26:03Z-05:32:19Z in three parent segments (subject `82e44d6a`, parent `c255ac3d`, committer 05:26:38Z, 1 file +348), blob `39b419fe` == HEAD blob, ancestors exit 0, both artefact shas fatal, exactly 1 commit names each allocated row; HEAD window 05:25:00Z-05:33:30Z contains those 22 plus 3 riders (`de14105`, `1913b88`, `31797ca`) | 2026-12-13 | tool (60d) | E6/E8/E9; wave table; F3-F6 |
| S3 | method: the audited row's own landed payload — `studies/git12-wave259-landing-1212.md` (squash `82e44d6`, 2026-12-13): READY stanza lines 333-344 (branch + artefact sha, no timestamp), its CHECK claims (31 / dated 16) at lines 311-331, its wave259 READY table at lines 129-155 proving the predecessor seconds, and its rule-1 validation at lines 240,246-250; form reused here | 2026-12-13 | method (2y) | E2/E5/E10; F1, F2, F6 |
| S4 | method: the seat chain before it — `studies/git12-wave255-landing-1212.md` (2026-12-13, landed `9ba8085`) | 2026-12-13 | method (2y) | chain form; F1, F2 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` `:102`, SEEN `:537` / READY `:538` writers on green pytest only | 2026-12-12 | tool (60d) | E3/E4/E5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()`: newest READY decides, SEEN before it, a FIX after it holds (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E9; F5 |
| S7 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC) — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1; refill filing instants; V (F2) |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (last touch `1a4a4c6`, 2026-12-10); `tools/test_study_door.py` absent in this checkout (measured this run) | 2026-12-10 | tool (60d) | E10; source classing; CHECK |

Dated tally: S1-S8 = 8 dated sources, every tool source inside the 60-day threshold at
the 2026-12-13 reference date; interval, ordering, span and share arithmetic over the
labelled clocks is proven math (stdlib `datetime`, 2026-12-13), flagged here and
excluded from that count. Hub claim/SEEN note texts are n/p wherever graded above; no
number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN note texts, E3/E4's n/p cells
  can be filled and the chain extended; F1-F6 do not depend on them.
- If a corrected READY second for fad5 (keyed by its own row id) is later relayed, E5's
  bracket collapses to that point, E11's 516-2880 s bracket is replaced by the point,
  and F3's subject sentence is recomputed — the V-failure of the 03:56:04Z relay itself
  does not move, since it precedes filing under any reading.
- If the carry-forward mechanism (F2) is later shown to be instead a todo-snapshot
  artefact — the brief printing each seat's latest todo READY rather than its filed
  row's — the remedy in rule 2 is unchanged (key by row id) but the generator's fault
  line moves from the allocation writer to the snapshot reader; the 6/22 denominator
  and every refuted second stand either way.
- If the artefact commits `1fc2c0d5987f…` / `cf4bd63ef39b…` are recovered from a runner
  reflog or origin, E5's n/p branch-tip leg can be re-measured for squash equivalence;
  nothing else moves.
- If a FIX round for the audited row (or any allocated row) is later found, it would
  appear as a second commit naming that row id — E9's one-commit-per-row count would be
  refuted and F5 would weaken.
- The 22 wave263 rows are the brief's allocated zeroed seats; the claim that the
  05:25:00Z-05:33:30Z HEAD window carries exactly 3 riders is a searched-window claim
  (2026-12-13, this session), not a whole-day census: commits outside that window
  could widen spans on a fuller recount, and F4's -208 s would be recomputed, not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at a later
  freeze supersedes the B cells and every derived value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave263-landing-1212.md`
  -> **31** (>= 5 required, Done-when 1; measured this session on the written file).
- Freshness: `python3 tools/study_freshness_check.py studies/git12-wave263-landing-1212.md`
  -> exit 0, no STALE line, dated count 16 (measured this session).
- Payload re-run (E10/F6): subject artefact CHECK reproduces — `grep -cE` = 31 = claimed 31;
  freshness `dated=16 oldest=2026-12-09 reference=2026-12-13` = claimed 16 (measured this session).
- Derived-number audit (stdlib, this run): subject legs filing->squash 2364 s,
  squash->done 516 s, filing->done 2880 s, READY->done bracket 516-2880 s, refuted relay
  point 5950 s (-3070 s filing->relayed-READY); valid subset 6/22 (filing->READY
  1017-3746 s, READY->done 1410-1454 s, READY->squash 874-932 s, squash->done 516-536 s);
  invalid relays precede filings by 2199-3134 s (16 seats named in the wave table);
  allocated squash span 376 s; allocated done span 168 s; span difference -208 s;
  lags 522->314 s with five upticks (git15, git23, git17, git32, git35); squash==done
  order 22/22, valid READYs non-decreasing along squash order (6/6); refill 47 s/164 s/179 s.
  All match the tables above.
- Identity probes (M): both artefact objects absent (`git cat-file` exit 128);
  exactly 1 commit names the subject row across all refs (and each allocated sibling);
  all 22 wave263 squashes on HEAD `068963b1`; HEAD window 05:25:00Z-05:33:30Z on
  2026-12-13 contains the 22 allocated squashes plus 3 riders (`de14105` git4,
  `1913b88` git2, `31797ca` git9).
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## READY

READY: branch `burst/t_2612130544033dd84e`; artefact sha = 3446c0327b747c175e3f082c5609fb5f9703a986
(recorded from the live commit in this follow-up READY-record commit, never written by hand).
Only `studies/git12-wave263-landing-1212.md` added by this row (the pre-existing harness
`opencode.json` edit is left uncommitted and unstaged by this row). CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave263-landing-1212.md` = 31
>= 5 required (measured this session); freshness
`python3 tools/study_freshness_check.py studies/git12-wave263-landing-1212.md` exit 0
(no STALE line, dated count 16; measured this session); full suite `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## FILES

- studies/git12-wave263-landing-1212.md (new; the only file this row adds)
