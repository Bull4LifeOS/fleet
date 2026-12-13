# git12 wave259 landing 1212: auditing my own fill23 row t_261213034212d6f402 — SEEN+READY 03:56:04Z, squash `9ba8085` 04:25:53Z, done 04:30:00Z (READY->done 2036 s point = READY->squash 1789 s + squash->done 247 s), position 5/25 in both READY and squash order, squash order == done order 25/25, READY non-decreasing along squash order with one tied second (git41/git49 04:10:52Z), all 25 relayed READYs validate against filing (min 686 s), READY->done is bimodal by filing cohort (early 1717-2066 s, late 1163-1299 s, 420 s READY gap between cohorts), lags fall 249 s -> 212 s on a -37 s span difference with two +1 s upticks, the 04:24Z-04:28Z HEAD window holds exactly the 25 allocated commits and no riders, refill filed 180 s after probe 2

Study date: 2026-12-13
Seat: git12 · Audited row: t_261213034212d6f402 (SL-GOAL study git12-wave255-landing-1212 [fill23]; its payload is `studies/git12-wave255-landing-1212.md`) · This (fill25) row: t_26121304471483fad5
Slug: `git12-wave259-landing-1212.md` · File: `studies/git12-wave259-landing-1212.md`
Vehicle landed by the audited row: `studies/git12-wave255-landing-1212.md` (squash `9ba8085b3d44dae77f9b311a12eede67296f0937`, 1 file +347 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git12-wave259-landing-1212.md` -> ABSENT before the first edit to
this file (exit 2, `ls` cannot access); `ls studies/ | grep wave259` -> no files;
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave259-landing-1212.md` -> exit 2 on the
absent file — that is this row's red, before the file exists to turn it green. No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill25 brief (cycle259 replacements); burst_lander
  swept READY rows done 04:29:42Z-04:30:55Z on 2026-12-13, zeroing the 25 allocated
  seats; leader probes 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z each OPEN=0,
  identical zero-set; scoped landed >=1229 (cycle259); open >=50 and every-seat >=1 as
  the restore targets.
- Repo freeze (tier M): HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`
  (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z); all 25 allocated wave259
  squashes are on HEAD's log (measured this run, one `git log HEAD --grep <row>` per seat).
- Wall-clock freeze (tier M): 2026-12-13T05:04:22Z (`date -u`, read this session before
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
only file, as in `studies/git12-wave255-landing-1212.md:39-85`.

- ASKS: audit my own just-landed row t_261213034212d6f402 (brief: done 04:30:00Z
  [fill23]): its note chain claim/BURST -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or FIX
  rounds, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite row
  ids + note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git12-wave251` -> `git12-wave255` -> this
  file) instead of rebuilding it. What is new here: (a) the wave259 sweep carries 25
  allocated seats from two cohorts (15 fill23 rows filed 03:42:12Z-03:42:42Z and 10
  fill22b rows filed 03:56:59Z-03:57:31Z), and every relayed READY validates this time —
  filing->READY ranges 686 s (git44) to 1178 s (git14), so the honest denominator stays
  25, unlike wave255 where git32's relayed READY was excluded and the denominator fell
  to 21; (b) READY->done is bimodal by cohort, not one band: early cohort 1717-2066 s,
  late cohort 1163-1299 s, separated by a 420 s READY gap (04:01:54Z -> 04:08:54Z), so
  the pooled 1163-2066 s range (903 s spread) prices filing time, not seat speed;
  (c) the 04:24:00Z-04:28:00Z HEAD window holds exactly the 25 allocated commits and no
  riders, unlike wave255 where the window carried 2 riders; (d) the wave255 payload's
  READY stanza again stamps no time (`studies/git12-wave255-landing-1212.md:334-336`).
- DATA: (a) brief clocks (B): subject SEEN+READY in todo 03:56:04Z sha `1fc2c0d5987f`,
  done 04:30:00Z; 24 sibling allocations with SEEN+READY and done seconds (git20 sha
  `bebf41659158`, git47 sha `44840c12a075`); probes 04:42:03Z/04:44:14Z OPEN=0; scoped
  landed >=1229 cycle259; (b) measured in this clone (M): subject squash `9ba8085b3d44`
  (parent `38e1ddd1b392` git32, committer 2026-12-12T23:25:53-05:00 = 04:25:53Z,
  1 file +347), blob `3d08eff6d43c` == HEAD blob, ancestor of HEAD exit 0, brief and
  payload artefact shas both absent (`git cat-file` fatal exit 128), exactly 1 commit
  names the subject row across all refs, and 1 commit names each of the other 24
  allocated rows; (c) payload clocks (P): READY stanza at
  `studies/git12-wave255-landing-1212.md:332-343` (branch + artefact sha, no timestamp).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier
  per cell; (3) validate every relayed READY against its D filing before any cohort
  statistic; (4) wave259 table for the 25 allocated seats with squash stamps from git;
  (5) READY->squash / squash->done split and order comparisons, cohort-split; (6)
  first-try bounded negative wave-wide; (7) payload CHECK re-run; (8) sources; (9)
  ranked lessons; (10) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave259 table
  (25 seats, git squash stamps), subject READY->done point 2036 s split 1789 s + 247 s,
  READY validation passing 25/25 (denominator 25), drain order squash==done 25/25 and
  READY non-decreasing along squash order (one tied second), 8 dated sources, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill23 row t_261213034212d6f402 landed in the 04:29:42Z-04:30:55Z sweep at
04:30:00Z, carrying `studies/git12-wave255-landing-1212.md`. What note chain can
honestly be reconstructed for it, what is its READY->LANDED latency, was it first-try,
where does it sit in the wave259 drain, and what should the fleet do first?

Answer in its own terms: the chain is refused at the hub-note-text legs (E3/E4, NIC) and
measured at the artefact legs (E5-E8, P+M); READY->done is the point 2036 s because the
brief relays the READY second (03:56:04Z) and it validates against filing (E5/E11);
the 2036 s splits into a 1789 s lander queue (READY->squash) and a 247 s hub flip
(squash->done); first-try holds in the bounded sense wave-wide — exactly one commit
names each allocated row and no FIX is relayed for the subject (E9); and the drain is
FIFO by READY into a fixed sweep epoch, cohort by cohort: squash order == done order
25/25, READY order non-decreasing along squash order (the git41/git49 tie at
04:10:52Z is the only equal pair), and READY->done splits into the early cohort's
1717-2066 s and the late cohort's 1163-1299 s bands (F2/F3).

## Evidence table — audited row t_261213034212d6f402

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:42:12Z (row-id digits `261213034212`) | D | the row existed from that instant | when git12 claimed it |
| E2 | Brief allocation | the fill25 cycle259 replacement naming `studies/git12-wave259-landing-1212.md` as this seat's file; the audited row is the fill23 allocation that landed `studies/git12-wave255-landing-1212.md` | P (payload header `studies/git12-wave255-landing-1212.md:4-6`) + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p | NIC | nothing — refused, never estimated: no board state committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102`); this brief relays no seconds for these legs for git12 | any instant in this leg |
| E4 | SEEN pytest line (instance) | n/p as an instance; the code form is `SEEN: pytest on the branch: …` posted only on green, then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | M (code form) | SEEN precedes READY in the code's normal shape, on green only | this row's SEEN second, pytest tail line, agent seconds or model |
| E5 | READY at / by / sha | branch `burst/t_261213034212d6f402`, payload artefact sha `40fe3839167cdc967b866faf4abe7920b5d3f97d` (payload stanza `studies/git12-wave255-landing-1212.md:334-336`, **no timestamp**); the READY second 2026-12-13T03:56:04Z and sha `1fc2c0d5987f` are brief-relayed and validate: 832 s after E1 filing (V) | P + B + M (code form `burst/supervisor.py:538`) + V | a READY existed before the squash, naming this branch, at a second-precision instant | the artefact's bytes — both `1fc2c0d5987f` and `40fe3839167c` are fatal (`git cat-file` exit 128) in this clone and the branch ref is absent |
| E6 | Landed squash | `9ba8085b3d44dae77f9b311a12eede67296f0937`, parent `38e1ddd1b3927533e42e773abda5d3abe142a028` (git32), committer 2026-12-12T23:25:53-05:00 = 04:25:53Z, 1 file +347 -0 (`studies/git12-wave255-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | LANDED note / done_at | at 2026-12-13T04:30:00Z (sha `9ba8085` per E6) | B (+M for the sha) | the row left the seat at this instant; squash->done lag = 247 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `3d08eff6d43ca66195a0e1321bbbebe645628737` at `9ba8085` == blob at HEAD for the wave255 file; ancestor of HEAD exit 0; `git log --all --grep t_261213034212d6f402` = the one squash | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the subject row, and exactly 1 names each of the other 24 allocated rows; this brief relays no FIX for git12; the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`) | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE` = 33 (payload claimed 33 at `studies/git12-wave255-landing-1212.md:314-315`); freshness `dated=19 oldest=2026-12-09 reference=2026-12-13` exit 0 (payload claimed 19) | M (re-run this session) | the payload's own numbers survive landing unchanged — the wave255 F6 result repeated on its successor audit | anything about the payload's content claims |
| E11 | Latencies | filing->READY 832 s; READY->squash 1789 s; squash->done 247 s; READY->done 2036 s (point, B+M, V-passed); filing->done 2868 s; READY->done is 71.0% of filing->done (2036/2868) | P + B + M + D + V | every leg is a point value: the brief-relayed READY second (E5) is what the payload stanza alone could not give, and it survives validation | a payload-stamped READY second — the stanza writes none |

## Wave position — wave259 allocated seats (25 commits, squash order == done order)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at`
and SEEN+READY seconds from this brief, tier D filing from row-id digits. Lags and ages
are stdlib `datetime` arithmetic recomputed this run, never inherited. Rows are ordered
by done instant, which is also squash order (25/25, measured) and follows one contiguous
parent chain (`c4d3a91` git27 -> git19 -> … -> git39). These 25 are the brief's allocated
zeroed seats; the HEAD log searched over 04:24:00Z-04:28:00Z on 2026-12-13 contains
exactly these 25 commits and no riders — so inside that window the allocated census and
the git segment coincide (contrast wave255, where the window carried 2 riders).

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git27 | `c4d3a9161f97` | 04:25:33Z | 03:55:16Z | 04:29:42Z | 249 | 2066 |
| 2 | git19 | `bae33271b8a6` | 04:25:36Z | 03:55:34Z | 04:29:45Z | 249 | 2051 |
| 3 | git47 | `25ec8af073b4` | 04:25:39Z | 03:55:39Z | 04:29:48Z | 249 | 2049 |
| 4 | git32 | `38e1ddd1b392` | 04:25:45Z | 03:55:51Z | 04:29:52Z | 247 | 2041 |
| 5 | git12 | `9ba8085b3d44` | 04:25:53Z | 03:56:04Z | 04:30:00Z | 247 | 2036 |
| 6 | git20 | `9bf31d6e7d4b` | 04:26:01Z | 03:56:19Z | 04:30:07Z | 246 | 2028 |
| 7 | git46 | `19888981ebb6` | 04:26:05Z | 03:56:28Z | 04:30:11Z | 246 | 2023 |
| 8 | git33 | `ad849b2cbcf1` | 04:26:14Z | 03:56:32Z | 04:30:14Z | 240 | 2022 |
| 9 | git38 | `4bbdce56c048` | 04:26:20Z | 03:56:37Z | 04:30:16Z | 236 | 2019 |
| 10 | git35 | `1b0c9e2cd49d` | 04:26:22Z | 03:57:05Z | 04:30:19Z | 237 | 1994 |
| 11 | git40 | `9cc539462a82` | 04:26:24Z | 03:57:49Z | 04:30:21Z | 237 | 1952 |
| 12 | git15 | `d2c9db86bdaa` | 04:26:27Z | 03:59:46Z | 04:30:23Z | 236 | 1837 |
| 13 | git13 | `544e2e410e34` | 04:26:31Z | 04:01:01Z | 04:30:25Z | 234 | 1764 |
| 14 | git45 | `834b6c4f3ffa` | 04:26:35Z | 04:01:50Z | 04:30:28Z | 233 | 1718 |
| 15 | git14 | `6268c63eaf42` | 04:26:43Z | 04:01:54Z | 04:30:31Z | 228 | 1717 |
| 16 | git44 | `fa3c44acd70b` | 04:26:52Z | 04:08:54Z | 04:30:33Z | 221 | 1299 |
| 17 | git11 | `66df4831c529` | 04:26:56Z | 04:09:33Z | 04:30:35Z | 219 | 1262 |
| 18 | git36 | `bf40ec7aad70` | 04:27:02Z | 04:09:38Z | 04:30:38Z | 216 | 1260 |
| 19 | git18 | `050ff9d4fe0e` | 04:27:06Z | 04:10:14Z | 04:30:40Z | 214 | 1226 |
| 20 | git22 | `2b8bdf02d5ea` | 04:27:09Z | 04:10:49Z | 04:30:42Z | 213 | 1193 |
| 21 | git49 | `5b6183cabcf2` | 04:27:11Z | 04:10:52Z | 04:30:45Z | 214 | 1193 |
| 22 | git41 | `e41088853e46` | 04:27:13Z | 04:10:52Z | 04:30:47Z | 214 | 1195 |
| 23 | git21 | `758ab5524925` | 04:27:16Z | 04:11:20Z | 04:30:49Z | 213 | 1169 |
| 24 | git31 | `eb18fdcac795` | 04:27:18Z | 04:11:24Z | 04:30:51Z | 213 | 1167 |
| 25 | git39 | `d1136446fb94` | 04:27:23Z | 04:11:32Z | 04:30:55Z | 212 | 1163 |

Derived wave numbers (all stdlib, this run): allocated squash span **110 s**
(04:25:33Z-04:27:23Z), allocated done span **73 s** (04:29:42Z-04:30:55Z — exactly the
brief sweep window), span difference **-37 s**; READY span **976 s**
(03:55:16Z-04:11:32Z) over 25 valid READYs. Lags fall 249 -> 212 s (endpoints, exactly
the span difference) and are non-increasing at every step except two +1 s upticks:
git38 236 s -> git35 237 s (squash gap 2 s against done gap 3 s) and git22 213 s ->
git49 214 s. Squash order == done order 25/25 measured; READY instants are
non-decreasing along squash/done order — the only equal pair is the tied second
git41/git49 at 04:10:52Z, whose squash order (git49 04:27:11Z before git41 04:27:13Z)
breaks the tie. READY->done by cohort: early (positions 1-15, filings
03:42:12Z-03:42:42Z) 1717-2066 s; late (positions 16-25, filings
03:56:59Z-03:57:31Z) 1163-1299 s; the cohorts' READY bands are separated by a 420 s gap
(04:01:54Z -> 04:08:54Z) and their READY->done bands by 418 s (1717-1299). Valid
READY->squash ranges 951 s (git39) to 1817 s (git27); squash->done ranges 212-249 s.
Refill: last allocated done 04:30:55Z -> probe 1 04:42:03Z (668 s, OPEN=0) -> probe 2
04:44:14Z (131 s gap, OPEN=0; 799 s after the last allocated done) -> this row filed
2026-12-13T04:47:14Z (D) = 180 s after probe 2, 979 s after the last allocated done.

## Findings

**F1 — The subject's READY point still comes from the brief, not the payload (E5/E11).**
The wave255 payload stanza (`studies/git12-wave255-landing-1212.md:334-336`) carries
branch + artefact sha and no timestamp — the same gap wave247 named, wave251's rule 3
said to fix, and the wave255 successor still carries. The fill25 brief again relays a
second-precision READY (03:56:04Z) for git12, and it validates (832 s after filing), so
READY->done is again the point 2036 s (1789 s to squash + 247 s to done). A reader with
only the landed file still cannot price the leg.

**F2 — Every relayed READY validates this wave; the denominator stays 25 (V).**
Filing->READY ranges 686 s (git44, whose row filed 03:57:28Z against a 04:08:54Z READY)
to 1178 s (git14); no READY precedes its filing, so no exclusion is needed and every
READY series in this wave carries denominator 25. That is the control case wave255
lacked: there, git32's relayed READY preceded its filing by 1515 s
(`studies/git12-wave255-landing-1212.md:158-166`) and the denominator fell to 21. The
validation rule is what tells the two waves apart — run it either way, publish the
denominator it returns.

**F3 — READY->done is bimodal by filing cohort, so the pooled range prices filing
time, not seat speed.** The 25 seats were filed in two bursts 15 min apart (15 rows at
03:42:12Z-03:42:42Z, 10 rows at 03:56:59Z-03:57:31Z) and READY'd in two clusters
(03:55:16Z-04:01:54Z and 04:08:54Z-04:11:32Z, 420 s gap) into one 73 s done window.
Pooled READY->done spans 1163-2066 s (903 s), but cohort-split it is 1717-2066 s
(early) and 1163-1299 s (late) — two bands separated by 418 s with no overlap. The
961-1817 s READY->squash leg carries the same split (early 1485-1817 s, late
951-1078 s). Git12's 2036 s at position 5/25 (READY rank 5/25) is early-cohort queue
arithmetic, not a seat-speed reading.

**F4 — The lag fall is exactly the span difference, with two +1 s upticks.** Done span
73 s minus squash span 110 s = -37 s, and endpoint lags fall 249 -> 212 s = 37 s by
construction. The two rises are git38 236 s -> git35 237 s (squash gap 2 s, done gap
3 s) and git22 213 s -> git49 214 s (squash gap 2 s, done gap 3 s); every other step
decreases or plateaus (249 s three times at the head, 247/246 pairs, 214 s three
times). The endpoints identity is plumbing, not a per-seat law.

**F5 — Two different owners hide inside READY->done, and the queue leg dominates.**
READY->squash (the lander queue) ranges 951-1817 s (866 s spread, cohort-driven);
squash->done (the hub flip after the push) ranges 212-249 s (37 s spread, span-driven).
Pooling them into one 1163-2066 s READY->done hides both the cohort split and which
owner moved. The subject's split, 1789 s + 247 s, is near the queue leg's early-cohort
top and mid-fall on the flip leg — invisible in the pooled 2036 s. (First-try, E9:
exactly one commit names each allocated row and no FIX is relayed for the subject, so
no FIX round after READY is visible in git evidence for any of the 25 — bounded form
only, as in wave255 F5.)

**F6 — The payload's own CHECK block reproduces again, the git window is exact this
time, and refill is 180 s (E10, wave table).** Re-running the landed wave255 artefact's
named commands on its landed blob: `grep -cE` = 33 = claimed 33; freshness
`dated=19 oldest=2026-12-09 reference=2026-12-13` exit 0 = claimed 19. The
04:24:00Z-04:28:00Z HEAD window holds exactly 25 commits — the 25 allocated in one
parent chain and no riders — so a window census and the brief's allocated census
coincide here, unlike wave255. On refill: probe 2 (04:44:14Z, OPEN=0) -> this row filed
(04:47:14Z, D) is 180 s, against wave255's 182 s — same order of magnitude, with the
caveat that this file measures only its own row's filing instant.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
stop a stale/queue/cohort artefact being read as seat speed), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets/tier labels where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second against the row-id filing decode (D) before any cohort use, and publish the denominator it returns: here 25/25 validate (filing->READY 686-1178 s) so the denominator stays 25; in wave255 the same check excluded git32 (READY 1515 s before filing) and the denominator fell to 21. The check is one subtraction per row and decides which wave's numbers are comparable.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote filing cohorts and the sweep epoch before any pooled latency: READY clusters (early 03:55:16Z-04:01:54Z, late 04:08:54Z-04:11:32Z, 420 s gap), squash==done order (25/25 here), the -37 s span difference, and the fixed done window 04:29:42Z-04:30:55Z — pooled READY->done 1163-2066 s is then labelled cohort arithmetic (early 1717-2066 s, late 1163-1299 s), never seat speed.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split READY->done at the squash: report READY->squash (lander queue, cohort-split 1485-1817 s / 951-1078 s here) and squash->done (hub flip, 212-249 s) separately and tier-labelled, never one pooled number.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Write the READY second in the payload READY stanza as well as relaying it on the brief: this subject measures a point only because the brief relays 03:56:04Z — the landed wave255 stanza (`:334-336`) still stamps no time, four successors running on this seat.** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Grade first-try in the bounded form — commits naming the row + FIX relayed — never bare "first-try": here 1 commit per allocated row (25/25) and no FIX relayed, with the hub-note qualifier stated; quote refill beside it (180 s here).** | 4 | 4 | 4 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: validate the relayed READY second against
the D filing decode before computing any cohort latency, because it is the one check
that decides whether a wave's READY series is usable at all — wave259 passes 25/25 and
keeps its denominator, wave255 failed one row and fell to 21, and no downstream
statistic (range, rank, cohort band) is honest until that denominator is settled.**
Rule 2 lands next: it stops the pooled 903 s READY->done spread being read as seat
speed when it is two filing cohorts queued into one 73 s sweep. Rule 3 assigns the
1789 s queue leg and 247 s flip leg to their different owners. Rule 4 closes the
payload-tier gap four successors have carried. Rule 5 keeps "first-try" honest at git
tier.

First executable step (rule 1, as its own builder row — no code in this study row):
in the allocation/brief generator, compare each relayed `SEEN+READY` second to the
row-id filing decode; on failure print the row with `READY INVALID (precedes filing
by N s)` and a corrected relay or explicit NIC (the git6-of-wave255 shape), never the
stale second; on success print the valid count (`READY 25/25 valid`) beside the
allocation so the denominator travels with the brief. Check: the brief CHECK, the
freshness tool and `python3 -m pytest -q` green on that row, plus a fixture row whose
READY precedes filing. No new cap: a validation and a label, not a limit.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill25 brief (row t_26121304471483fad5): sweep done 04:29:42Z-04:30:55Z, subject git12 SEEN+READY in todo 03:56:04Z sha `1fc2c0d5987f` done 04:30:00Z, 24 sibling allocations with SEEN+READY/done seconds (git20 sha `bebf41659158`, git47 sha `44840c12a075`), probes 04:42:03Z/04:44:14Z OPEN=0, scoped landed >=1229 (cycle259) | 2026-12-13 | tool (60d) | E2/E5/E7; wave table; F1-F3, F6 |
| S2 | git replay this session at HEAD `aa0879d1`: 25 allocated squashes 04:25:33Z-04:27:23Z in one parent chain (subject `9ba8085b`, parent `38e1ddd1`, committer 04:25:53Z, 1 file +347), blob `3d08eff6d43c` == HEAD blob, ancestors exit 0, both artefact shas fatal, exactly 1 commit names each allocated row; HEAD log 04:24:00Z-04:28:00Z contains exactly those 25 commits | 2026-12-13 | tool (60d) | E6/E8/E9; wave table; F3-F6 |
| S3 | method: the audited row's own landed payload — `studies/git12-wave255-landing-1212.md` (squash `9ba8085`, 2026-12-13): READY stanza lines 332-343 (branch + artefact sha, no timestamp), its CHECK claims (33 / dated 19) at lines 312-330, and the wave255 validation exclusion at lines 158-166; form reused here | 2026-12-13 | method (2y) | E2/E5/E10; F1, F2, F6 |
| S4 | method: the seat chain before it — `studies/git12-wave251-landing-1212.md` (2026-12-13, landed `2a6e468`) | 2026-12-13 | method (2y) | chain form; F1 |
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
- If the brief's `SEEN+READY in todo 03:56:04Z` instant is a todo-snapshot time rather
  than the hub READY note instant, E11's READY legs shift by the snapshot gap; the
  2036 s point would become a bracket and F1's "brief tier saves the point" grade
  would soften — the M legs (squash, blob, order) do not move.
- If any sibling READY second is later corrected to a value preceding its filing, F2's
  25/25 validation is replaced by the corrected count and the denominator falls by
  one per correction; the cohort bands in F3 would be recomputed, not patched.
- If the artefact commits `1fc2c0d5987f…` / `40fe3839167c…` are recovered from a runner
  reflog or origin, E5's n/p branch-tip leg can be re-measured for squash equivalence;
  nothing else moves.
- If a FIX round for the audited row (or any allocated row) is later found, it would
  appear as a second commit naming that row id — E9's one-commit-per-row count would be
  refuted and F5 would weaken.
- The 25 wave259 rows are the brief's allocated zeroed seats; the claim that the
  04:24:00Z-04:28:00Z HEAD window carries no riders is a searched-window claim
  (2026-12-13, this session), not a whole-day census: commits outside that window
  could widen spans on a fuller recount, and F4's -37 s would be recomputed, not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at a later
  freeze supersedes the B cells and every derived value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave259-landing-1212.md`
  -> **31** (>= 5 required, Done-when 1; measured this session on the written file).
- Freshness: `python3 tools/study_freshness_check.py studies/git12-wave259-landing-1212.md`
  -> exit 0, no STALE line, dated count 16 (measured this session).
- Payload re-run (E10/F6): subject artefact CHECK reproduces — `grep -cE` = 33 = claimed 33;
  freshness `dated=19 oldest=2026-12-09 reference=2026-12-13` = claimed 19 (measured this session).
- Derived-number audit (stdlib, this run): subject legs 832/1789/247/2036/2868 s and
  71.0% share; filing->READY 686-1178 s over 25 valid READYs (no exclusion); cohort
  READY->done early 1717-2066 s / late 1163-1299 s with a 418 s inter-band gap and a
  420 s READY gap; allocated squash span 110 s; allocated done span 73 s; span
  difference -37 s; lags 249->212 s with two +1 s upticks (git35, git49); valid
  READY->squash 951-1817 s; squash->done 212-249 s; squash==done order 25/25, READY
  non-decreasing along squash order (one tied second git41/git49); refill
  668 s/131 s/180 s. All match the tables above.
- Identity probes (M): both artefact objects absent (`git cat-file` exit 128);
  exactly 1 commit names the subject row across all refs (and each allocated sibling);
  all 25 wave259 squashes on HEAD `aa0879d1`; HEAD log window 04:24:00Z-04:28:00Z on
  2026-12-13 contains exactly the 25 allocated squashes and no riders.
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## READY

READY: branch `burst/t_26121304471483fad5`; artefact sha = cf4bd63ef39b126ab7aad51fc8703043c3412d07
(the first commit carrying this file complete; recorded from the live commit in this
follow-up READY-record commit, never written by hand). Only
`studies/git12-wave259-landing-1212.md` added by this row (the pre-existing harness
`opencode.json` edit is left uncommitted and unstaged by this row; `git status --porcelain`
after the artefact commit lists exactly this one path staged). CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave259-landing-1212.md` = 31
>= 5 required (measured this session); freshness
`python3 tools/study_freshness_check.py studies/git12-wave259-landing-1212.md` exit 0
(no STALE line, dated count 16; measured this session); full suite `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## FILES

- studies/git12-wave259-landing-1212.md (new; the only file this row adds)
