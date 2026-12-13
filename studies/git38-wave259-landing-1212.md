# git38 wave259 landing 1212: auditing my own fill23 row t_2612130342344027c1 — SEEN+READY 03:56:37Z (exact, no sha relayed for git38), squash `4bbdce5` 04:26:20Z, done 04:30:16Z — READY->done 2019 s as a point (1783 s READY->squash + 236 s squash->done), filed->done 2862 s with 29.5% pre-READY, position 9 of 25 in squash = done = READY order (one exact READY tie at 04:10:52Z elsewhere, no stale relay this wave), span difference -37 s, two cohorts (15 fill23 + 10 fill22b) in one continuous 25-squash stream plus 10 trailing remainder squashes to HEAD

Study date: 2026-12-13
Seat: git38 · Audited row: t_2612130342344027c1 (SL-GOAL fill23 study row, cycle255
replacement; its payload is `studies/git38-wave255-landing-1212.md`) · This (fill25)
row: t_26121304474077e869
Slug: `git38-wave259-landing-1212.md` · File: `studies/git38-wave259-landing-1212.md`
Vehicle landed by the audited row: `studies/git38-wave255-landing-1212.md` (squash
`4bbdce56c048eadd79de7bab7f14a31b6b2b6a7d`, 1 file +306 -0)

## Stand-down (Done-when 0, measured 2026-12-13T05:05:52Z this run)

`test -e studies/git38-wave259-landing-1212.md` -> ABSENT before this row's first write;
no `wave259` slug exists in `studies/` for any seat (measured this run); brief CHECK red
before the write (grep exit 2, file absent, measured 2026-12-13T05:05:52Z). No row
landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill25 brief (cycle259 replacements for the seats
  zeroed by the 04:29-04:30Z sweep wave); burst_lander done window
  04:29:42Z-04:30:55Z, leader probes 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z
  each OPEN=0 (identical zero-set), scoped landed >=1229 (cycle259). This worktree
  branch is `burst/t_26121304474077e869` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f`, committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z (tier M).
- Repo freeze (tier M): HEAD `aa0879d1` (above), which is itself the last of the 10
  trailing remainder squashes after the 25 allocated squashes of this wave (E9); the
  audited squash `4bbdce56` is an ancestor of HEAD (`git merge-base --is-ancestor`
  exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:05:52Z (`date -u`, read this session before
  the first edit to this file; the slug keeps its fleet `1212` form).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:7-8`, and `notes_of`
drops `at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled. There is no **B~** here: this brief
relays every READY second exact, and unlike wave255 no relayed READY second predates
its row's filing (all 25 pass READY >= filed, E9); the one imperfection is an exact
READY tie (git41/git49, both 04:10:52Z, E9/F6).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git38-wave255-landing-1212.md:45-94`.

- ASKS: audit my own just-landed fill23 row t_2612130342344027c1 (brief: SEEN+READY
  03:56:37Z, done 04:30:16Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave259 sweep, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit chain (wave252 payload -> wave255 payload -> this
  file) instead of rebuilding the method. What is new here: (a) the 25 allocated
  squashes are one continuous 35-commit stream slice at HEAD — the 25 allocated first
  (15 fill23 seats, then 10 fill22b seats, parent chain unbroken, no interleaves),
  then exactly the 10 remainder seats this brief listed as pending at last scan
  (git23/24/25/26/28/30/34/43/48 + git37) as trailing squashes; (b) READY->done is
  bimodal by cohort (fill23 median 2022 s, fill22b median 1194 s) so the pooled
  median 1764 s describes no seat; (c) no stale READY relay this wave (25/25 pass
  READY >= filed) but one exact READY tie (git41/git49 at 04:10:52Z); (d) git38's
  READY->done 2019 s is sweep arithmetic (1736 s wait-to-first-squash + 47 s position
  + 236 s flip lag), not a seat reading.
- DATA: (a) brief clocks (B): audited row SEEN+READY 03:56:37Z with no READY sha on
  the git38 allocation line (sha relayed for git12 `1fc2c0d5987f`, git20
  `bebf41659158` and git47 `44840c12a075` of the 25), done 04:30:16Z; the other 24
  allocations' done seconds and READY seconds tabled below; sweep done window
  04:29:42Z-04:30:55Z; probes 04:42:03Z/04:44:14Z OPEN=0; scoped landed >=1229
  cycle259; (b) measured in this clone (M): squash `4bbdce56` (parent `ad849b2c`
  git33, tree `2871cd52`, author == committer, both 2026-12-12T23:26:20-05:00 =
  2026-12-13T04:26:20Z, 1 file +306), blob `82efae09` at `4bbdce56` == blob at HEAD
  for the wave255 file (0-line diff, ancestor exit 0), `b921d1c7..HEAD` = exactly
  35 commits (25 allocated + 10 trailing remainder), payload READY sha
  `041bd2c1...` fatal to `git cat-file`, all 3 relayed shas absent in-clone, subject
  branch absent local; (c) code form: `burst/supervisor.py:537-538` SEEN-then-READY
  writers, `superleader/land_gate.py:110` `decide()` (body :110-143).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave259 table for the 25 allocated seats with cohort tags, squash stamps, span
  differences and order identity (tie named); (4) chain decomposition (filed / READY /
  squash / done, shares named); (5) first-try bounded negative and the two-sha join
  graded as in wave255; (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave259 table
  (25 seats, two cohorts, orders identical modulo the one tie, span difference -37 s),
  chain legs point-valued (843 s / 1783 s / 236 s; READY->done 2019 s), FIX verdict
  bounded, no-stale/tie named with its 25/25 decode proof, dated sources >=5 inside
  thresholds, ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill23 row t_2612130342344027c1 (the wave255 study payload) reached SEEN+READY at
03:56:37Z and flipped done at 04:30:16Z in the 04:29-04:30Z sweep. What does its note
chain prove, how long was READY->LANDED and where inside it did the wait sit, was it
first-try or FIX rounds, where did it sit in the 25-seat sweep, and what should the
fleet do first?

Answer in its own terms: READY->done is 2019 s as a *point value* (this brief relays the
READY second exact, and git38's ordering is valid), split 1783 s READY->squash (88.3%, of
which 1736 s is wait for the sweep's first allocated squash at 04:25:33Z and 47 s is
position) + 236 s squash->done; 29.5% of filed->done (843 s of 2862 s) is pre-READY
whose claim/work split is NIC; squash order = done order over all 25, and = READY order
except for one exact tie (git41/git49 both 04:10:52Z, squash order git49 then git41) —
git38 is 9 of 25 in all three orders; its 236 s lag sits in a 212-249 s band falling by
span arithmetic (squash span 110 s, done span 73 s, difference -37 s); READY->done is
bimodal by cohort — fill23 seats (15) run 1717-2066 s (median 2022 s) and fill22b seats
(10) run 1163-1299 s (median 1194 s) — so git38's 2019 s is early-fill23 sweep arithmetic
(its READY second sits in that cohort's first minute), not a seat-speed reading of the
pooled 1764 s median; and there is no FIX round in evidence — one squash names the row
(E8).

## Evidence table — audited row t_2612130342344027c1

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:42:34Z (row-id digits `261213034234`) | D | the row existed from that instant | when git38 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR/AGENT-PULSE leg | no carrier in this clone: board gitignored (`.gitignore:7-8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); this brief relays no claim second and no BURST/MIRROR/PULSE note for git38; subject branch `burst/t_2612130342344027c1` absent local (`git branch -a --list '*0342344027c1*'` empty, measured) | NIC + B (absence) | the seat claimed it between filing and SEEN+READY, by construction | any 404/mirror/pulse leg; the claim/work split of the 843 s pre-READY leg |
| E3 | SEEN + READY at / sha | 03:56:37Z exact (no `~`), no sha relayed on the git38 allocation line (sha relayed for 3 of the 25: git12 `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075`; all 3 absent in-clone, `git cat-file -t` rc 128 each, measured) | B (at) + M (code form, sha absence) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha `[:12]` at `:538`); a fused second is that code's normal shape, so READY->done is a point value | the READY sha from the brief; the builder tip's bytes (E4) |
| E4 | Builder commits | payload READY stanza (`studies/git38-wave255-landing-1212.md:300`, tier P): first-add sha `041bd2c1a58e629b15c8f41d5aa9e4befad998d3`, "the commit that first added this file alone (one file +304 lines)" — but the landed squash carries +306 lines (E5, M), a 2-line P-vs-M discrepancy | P + M (absence) | at least one builder commit existed before READY and named itself in the payload | that sha's bytes or parentage: `git cat-file -t 041bd2c1...` is fatal (rc 128) in this clone, and no hub sha is relayed to join it against (E3) |
| E5 | Landed squash | `4bbdce56c048eadd79de7bab7f14a31b6b2b6a7d`, parent `ad849b2cbcf1` (git33), tree `2871cd52`, author == committer, both 2026-12-12T23:26:20-05:00 = 2026-12-13T04:26:20Z, 1 file +306 -0 (`studies/git38-wave255-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in the stream names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | squash `4bbdce56`, at 04:30:16Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 236 s | any hub note second beyond the relayed `done_at` |
| E7 | Landed equivalence | blob `82efae091cdc4b43f295739a8f91b8005f7d349d` at `4bbdce56` == blob at HEAD for the wave255 file; `git diff 4bbdce56..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the merged tree carried; nothing was lost after landing | equality against the builder sha's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly one landing squash names the row in the HEAD stream and exactly one `--all --grep` hit names the row id (measured); this brief relays no BURST and no FIX for git38; the gate holds on FIX-after-READY (`superleader/land_gate.py:110` `decide()`, body :110-143) | M + B | a bounded negative for a FIX round after READY and for a relayed BURST round before it | a hub FIX/BURST note with no git trace and no brief relay |
| E9 | Wave stream is a 35-commit slice; no stale READY, one tie | `git log b921d1c7..HEAD` (first allocated squash's parent `b921d1c7` = Feed brief-filing, 2026-12-12T23:17:20-05:00 = 2026-12-13T04:17:20Z) yields exactly 35 commits — the 25 allocated (continuous parent chain, measured seat-by-seat: 15 fill23 then 10 fill22b, no interleaves), then 10 trailing squashes (git43 `ead2a1ad` 04:40:41Z, git30, git23, git28, git48, git34, git25, git24, git26, git37 `aa0879d1` at HEAD 04:44:37Z) whose seat set is exactly the remainder this brief listed as pending at last scan (M). All 25 relayed READY seconds are >= their decoded filings (D+M, 25/25); git41 and git49 relay the same READY second 04:10:52Z (tie) | M + D + B | the allocated twenty-five sit in one measured slice whose trailing extras are named, so positions are stream positions, not subset guesses; the brief's pending set and the git trailing set join exactly; no READY second needs quarantining this wave | git41's vs git49's order inside the tie second (NIC at 1 s granularity; squash order git49 04:27:11Z before git41 04:27:13Z is the only break) |
| E10 | Payload internal clocks | wave255 payload freezes: HEAD committer 2026-12-13T03:29:21Z, wall freeze 2026-12-13T03:48:44Z (`studies/git38-wave255-landing-1212.md:24-31`, tier P) | P + B + M | READY 03:56:37Z is 473 s after the payload's wall freeze and squash 04:26:20Z is a further 1783 s on: the payload's own clocks and the hub clocks are monotonic with this row's READY second between writing and landing | the builder's bench seconds inside 03:56:37Z (the SEEN note text is NIC, E2/E3) |
| E11 | Chain latencies | filed->READY 843 s (14m03s); READY->squash 1783 s (29m43s) = 1736 s wait-to-first-squash + 47 s position; squash->done 236 s; READY->done 2019 s (33m39s); filed->squash 2626 s; filed->done 2862 s (47m42s) | D + B + M | every leg is a point value (filed decoded, READY relayed exact, squash measured, done relayed); pre-READY share 29.5%, READY->squash share of READY->done 88.3% | the split of filed->READY into claim/work (NIC, E2) |
| E12 | Refill leg (this fill25 row) | done 04:30:16Z -> probe 2026-12-13T04:42:03Z (707 s, OPEN=0) -> probe 2026-12-13T04:44:14Z (838 s after done, 131 s after probe 1, OPEN=0) -> this row filed 2026-12-13T04:47:40Z (D, row-id digits `261213044740`) = 1044 s after done, 206 s after probe 2 | B + D | the fill25 wave was filed 206 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave259 allocated seats (25 seats, one 35-commit stream slice)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B READY seconds
(all 25 relayed exact, 25/25 ordering-valid, one tie) and `done_at` from this brief,
tier D filing where used. Latencies are stdlib `datetime` arithmetic recomputed this
run, never inherited. Squash order and done order are identical over all 25; READY
order is the same order except git41/git49 share a READY second. Parent of each squash
is the previous landing in the stream with no interleaves (E9): git27 `c4d3a916` ->
git19 `bae33271` -> git47 `25ec8af0` -> git32 `38e1ddd1` -> git12 `9ba8085b` -> git20
`9bf31d6e` -> git46 `19888981` -> git33 `ad849b2c` -> git38 `4bbdce56` -> git35
`1b0c9e2c` -> git40 `9cc53946` -> git15 `d2c9db86` -> git13 `544e2e41` -> git45
`834b6c4f` -> git14 `6268c63e` -> git44 `fa3c44ac` -> git11 `66df4831` -> git36
`bf40ec7a` -> git18 `050ff9d4` -> git22 `2b8bdf02` -> git49 `5b6183ca` -> git41
`e4108885` -> git21 `758ab552` -> git31 `eb18fdcac795` -> git39 `d1136446` (last
allocated), then the 10 trailing remainder squashes to HEAD `aa0879d1` (E9). The
parent of the first allocated squash is `b921d1c7` (Feed filing, 04:17:20Z, M).

| Pos | Seat | Cohort | Squash | Squash UTC (M) | READY (B) | done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git27 | fill23 | `c4d3a9161f97` | 04:25:33Z | 03:55:16Z | 04:29:42Z | 249 | 2066 |
| 2 | git19 | fill23 | `bae33271b8a6` | 04:25:36Z | 03:55:34Z | 04:29:45Z | 249 | 2051 |
| 3 | git47 | fill23 | `25ec8af073b4` | 04:25:39Z | 03:55:39Z sha `44840c12a075` | 04:29:48Z | 249 | 2049 |
| 4 | git32 | fill23 | `38e1ddd1b392` | 04:25:45Z | 03:55:51Z | 04:29:52Z | 247 | 2041 |
| 5 | git12 | fill23 | `9ba8085b3d44` | 04:25:53Z | 03:56:04Z sha `1fc2c0d5987f` | 04:30:00Z | 247 | 2036 |
| 6 | git20 | fill23 | `9bf31d6e7d4b` | 04:26:01Z | 03:56:19Z sha `bebf41659158` | 04:30:07Z | 246 | 2028 |
| 7 | git46 | fill23 | `19888981ebb6` | 04:26:05Z | 03:56:28Z | 04:30:11Z | 246 | 2023 |
| 8 | git33 | fill23 | `ad849b2cbcf1` | 04:26:14Z | 03:56:32Z | 04:30:14Z | 240 | 2022 |
| 9 | git38 | fill23 | `4bbdce56c048` | 04:26:20Z | 03:56:37Z | 04:30:16Z | 236 | 2019 |
| 10 | git35 | fill23 | `1b0c9e2cd49d` | 04:26:22Z | 03:57:05Z | 04:30:19Z | 237 | 1994 |
| 11 | git40 | fill23 | `9cc539462a82` | 04:26:24Z | 03:57:49Z | 04:30:21Z | 237 | 1952 |
| 12 | git15 | fill23 | `d2c9db86bdaa` | 04:26:27Z | 03:59:46Z | 04:30:23Z | 236 | 1837 |
| 13 | git13 | fill23 | `544e2e410e34` | 04:26:31Z | 04:01:01Z | 04:30:25Z | 234 | 1764 |
| 14 | git45 | fill23 | `834b6c4f3ffa` | 04:26:35Z | 04:01:50Z | 04:30:28Z | 233 | 1718 |
| 15 | git14 | fill23 | `6268c63eaf42` | 04:26:43Z | 04:01:54Z | 04:30:31Z | 228 | 1717 |
| 16 | git44 | fill22b | `fa3c44acd70b` | 04:26:52Z | 04:08:54Z | 04:30:33Z | 221 | 1299 |
| 17 | git11 | fill22b | `66df4831c529` | 04:26:56Z | 04:09:33Z | 04:30:35Z | 219 | 1262 |
| 18 | git36 | fill22b | `bf40ec7aad70` | 04:27:02Z | 04:09:38Z | 04:30:38Z | 216 | 1260 |
| 19 | git18 | fill22b | `050ff9d4fe0e` | 04:27:06Z | 04:10:14Z | 04:30:40Z | 214 | 1226 |
| 20 | git22 | fill22b | `2b8bdf02d5ea` | 04:27:09Z | 04:10:49Z | 04:30:42Z | 213 | 1193 |
| 21 | git49 | fill22b | `5b6183cabcf2` | 04:27:11Z | 04:10:52Z (tie) | 04:30:45Z | 214 | 1193 |
| 22 | git41 | fill22b | `e41088853e46` | 04:27:13Z | 04:10:52Z (tie) | 04:30:47Z | 214 | 1195 |
| 23 | git21 | fill22b | `758ab5524925` | 04:27:16Z | 04:11:20Z | 04:30:49Z | 213 | 1169 |
| 24 | git31 | fill22b | `eb18fdcac795` | 04:27:18Z | 04:11:24Z | 04:30:51Z | 213 | 1167 |
| 25 | git39 | fill22b | `d1136446fb94` | 04:27:23Z | 04:11:32Z | 04:30:55Z | 212 | 1163 |

Derived wave numbers (all stdlib, this run): allocated squash span **110 s**
(04:25:33Z-04:27:23Z), allocated done span **73 s** (04:29:42Z-04:30:55Z, the brief's
sweep window), span difference (done minus squash) **-37 s**; lags fall 249 s -> 212 s
across positions 1-25 (median 234 s over all 25). READY span over the 25 is **976 s**
(03:55:16Z-04:11:32Z), of which a **420 s** cohort gap sits between the last fill23
READY (git14, 04:01:54Z) and the first fill22b READY (git44, 04:08:54Z) with no relayed
READY inside it. READY->done over all 25 runs 1163-2066 s with pooled median 1764 s
(git13), but the distribution is two cohorts, not one: fill23 (15 seats) 1717-2066 s,
median 2022 s; fill22b (10 seats) 1163-1299 s, median 1194 s (mean of the middle two).
READY->squash runs 951-1817 s (median 1530 s). git38's 2019 s is 1736 s wait for the
first squash + 47 s position + 236 s lag because its READY second (03:56:37Z) is the
9th of 25 in a cohort that READY'd 900+ s before the sweep: a cohort-membership
reading, not a seat-speed reading (F2).

## Findings

**F1 — READY->done 2019 s is a point value, and 88.3% of it sits before the squash.**
READY second (03:56:37Z, B exact), done second (04:30:16Z, B) and the squash stamp
(04:26:20Z, M) are all pinned and ordering-valid, so the split 1783 s + 236 s is exact
arithmetic, not a bracket. Quoting the 236 s squash->done leg as "the landing wait"
would understate the post-READY leg by 1783 s; quoting 2019 s without the split would
hide that the wait is 1736 s of sweep-start + 47 s of position (E11, wave table).

**F2 — READY->done is bimodal by cohort; the pooled median describes no seat.** The 25
allocated squashes are one stream but two READY cohorts (fill23 READYs 03:55:16Z-
04:01:54Z, fill22b READYs 04:08:54Z-04:11:32Z, 420 s apart). Within cohorts the
medians are 2022 s (fill23) and 1194 s (fill22b); pooled, 1764 s (git13) sits in the
empty gap between them. git38's 2019 s is 3 s under its own cohort median purely
because its READY second is in that cohort's first minute (positions 1-9 of the
cohort READY'd within 81 s of each other). Any cross-seat speed comparison that
pools wave259 is wrong by construction even though every clock is exact.

**F3 — The pre-READY leg shrank to 29.5% (was 49.6% in wave255), still carrier-less.**
Filed->done is 2862 s; 843 s elapsed before the SEEN+READY second, with no claim
second and no BURST-404/BRIEF-MIRROR/AGENT-PULSE leg relayed or present (E2). The
payload's own wall freeze (03:48:44Z, E10) proves at least the last 473 s of that leg
is bench work after writing began; the split before it stays NIC. A headline quoting
only READY->done (2019 s, 70.5%) still hides where this row's life went, just less
than in wave255.

**F4 — The sha join is still the weak leg: 3 of 25 relayed, 0 of 3 in-clone, git38's
payload sha absent, and a 2-line count mismatch (opposite sign to wave255).** This
brief relays a sha for git12 (`1fc2c0d5987f`), git20 (`bebf41659158`) and git47
(`44840c12a075`) and not for git38, while the payload's own READY sha `041bd2c1...`
is fatal to `git cat-file` (E4) and its claimed "+304 lines" disagrees with the
squash's +306 (M) — wave255's payload claimed +286 against +283 the other way. The
only provable join is row id -> squash `4bbdce56` (M). A reader joining by sha alone
fails four times over here; joining by row id + squash succeeds. Relay-the-sha
remains the cheapest fix in this table and this brief shows it applied to 3 seats
of 25.

**F5 — First-try in the bounded sense: zero FIX rounds and zero BURST rounds in
evidence.** Exactly one squash names this row in the stream slice and one `--all
--grep` hit names the row id (E8), the gate's newest-READY rule means the landed
READY is the 03:56:37Z one with SEEN fused before it and no FIX after it in any
relayed evidence (`superleader/land_gate.py:110`, body :110-143), and this brief
narrates no failure leg for git38. "First-try in evidence, claim leg NIC" is
provable; bare "first-try" is not (E2).

**F6 — No stale READY relay this wave; one tie instead.** All 25 relayed READY
seconds pass the decode check (READY >= filed, E9) — the wave255 git32 failure
(-1515 s, second consecutive occurrence there) does not recur, so no quarantine is
needed before cohort statistics. The only READY-order wrinkle is exact: git41 and
git49 both relay 04:10:52Z, and squash order (git49 04:27:11Z, git41 04:27:13Z) is
the sole tie-break available at 1 s granularity. A one-line decode check at
brief-writing time (READY >= filed, ties named) would have caught both the old
failure mode and this one's only wrinkle; keeping the check costs nothing now that
it passes.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet
already has), **C4** no invented data (brackets/ties/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Decompose by cohort before any pooled latency claim: wave259 READY->done splits fill23 1717-2066 s (median 2022 s, 15 seats) vs fill22b 1163-1299 s (median 1194 s, 10 seats) around a 420 s READY gap; quote spans (squash 110 s, done 73 s, difference -37 s) and per-cohort medians, never the pooled 1764 s. git38's 2019 s = 1736 s wait-to-first-squash + 47 s position + 236 s lag.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Run the decode check before READY-order claims (READY >= filed for every relayed second, ties named): wave259 passes 25/25 with one tie (git41/git49 at 04:10:52Z, broken only by squash stamps 2 s apart) — the check that quarantined git32 in wave255 now costs one pass and proves the negative.** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Relay the READY sha beside the second on every allocation line: this brief relays a sha for only 3 of 25 seats (0 of 3 present in-clone) and none for git38, whose payload sha `041bd2c1...` is absent in-clone (and claims +304 lines against the squash's +306) — leaving row id + squash as the only join.** | 5 | 5 | 3 | 5 | **18** |
| 4 | **Stamp the pre-READY share beside READY->done (29.5% here, filed->READY 843 s of 2862 s), and name its claim/BURST/mirror split NIC until a claim second is relayed.** | 5 | 4 | 5 | 4 | **18** |
| 5 | **Grade clean landings in the bounded form — "first-try in evidence, claim leg NIC" + squash/FIX counts in evidence — and state slice completeness from the parent..HEAD count (here exactly 35: 25 allocated + the 10 trailing remainder seats this brief listed as pending, joining seat-for-seat), never bare "first-try" when the claim carrier is absent.** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20, tied with rule 2 on criteria and ranked first on
latency-truth impact) — DO THIS FIRST: split wave259 by cohort and quote the span
decomposition before comparing seats, because with span difference -37 s and a 420 s
cohort gap in READY, git38's 2019 s and 236 s lag are sweep arithmetic inside the
fill23 cohort, not seat readings, and the pooled median 1764 s describes no seat
that landed.** Rule 2 lands next and is this wave's clean-bill lesson: the decode
check passes 25/25 (one tie named), so the quarantine habit from wave255 now proves
a negative instead of removing a row. Rule 3 restores the payload-to-hub sha join
(0 of 3 relayed shas present in-clone here). Rule 4 keeps the 29.5% pre-READY share
visible. Rule 5 stops "first-try" overstating a chain whose claim leg is not in the
clone, and credits the verified 35-commit slice completeness (25 allocated + 10
trailing remainder matching this brief's pending list seat-for-seat).

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill25 brief (row t_26121304474077e869, cycle259): 25 allocations with done seconds (git38 SEEN+READY 03:56:37Z, done 04:30:16Z; sha relayed only for git12 `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075`), sweep done window 04:29:42Z-04:30:55Z, probes 04:42:03Z/04:44:14Z OPEN=0, scoped landed >=1229 (cycle259), READY remainder list (git23,24,25,26,28,30,34,43,48 + git37) | 2026-12-13 | tool (60d) | E2/E3/E6/E8/E9/E12; wave table; F1-F6 |
| S2 | git replay this session at HEAD `aa0879d1`: 25 allocated squashes in the `b921d1c7..HEAD` slice (git38 `4bbdce56c048eadd79de7bab7f14a31b6b2b6a7d`, parent `ad849b2cbcf1`, tree `2871cd52`, 1 file +306), slice = exactly 35 commits (10 trailing remainder squashes named), continuous parent chain over the 25, blob `82efae09` == HEAD blob, 0-line diff, ancestor exit 0, exactly 1 `--all --grep` hit for the audited row, payload sha `041bd2c1...` and all 3 relayed shas fatal/absent, subject branch absent local | 2026-12-13 | tool (60d) | E3/E4/E5/E7/E8/E9; wave table; F1, F2, F4, F5, F6 |
| S3 | method: the audited row's own landed payload — `studies/git38-wave255-landing-1212.md` (squash `4bbdce56`, 2026-12-13 UTC): header clocks lines 24-31, READY stanza line 300 naming first-add sha `041bd2c1...` (+304 claimed) | 2026-12-13 | method (2y) | E4/E10; F3, F4 |
| S4 | method: the seat chain before it — `studies/git38-wave252-landing-1212.md` (squash `d006acb`, 2026-12-13 UTC) and `studies/git38-wave249-landing-1212.md` (squash `9bb3b6e`, 2026-12-13 UTC), the predecessor waves' git32 stale relays quarantined there | 2026-12-13 | method (2y) | E9/F6 contrast; F2 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` :102-106, SEEN :537 / READY :538 writers (sha `[:12]` :538) | 2026-12-12 | tool (60d) | E2/E3; F3, F5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E8; F5 |
| S7 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` and `studies/ready-to-landed-wait-1210.md` (2026-12-10 committer clock) | 2026-12-10 | method (2y) | E3/E11 classing; F1 bracket-to-point contrast |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and median above | 2026-12-13 | proven math | E11/E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave259-landing-1212.md` -> **27** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave259-landing-1212.md` -> exit 0, `dated=17 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, measured this session before this file's first write at wall freeze 2026-12-13T05:05:52Z; studies are not collected by `pytest.ini` testpaths, and this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_26121304474077e869`; sha `fd6f88e7869ca8a5b77a4884cd1a19ac769b87c0` — the commit that first added this file alone (one file +307 lines). CHECK output: brief CHECK **27** >= 5 required; freshness exit 0 `dated=17 oldest=2026-12-09` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A follow-up commit on this row restates that sha in this stanza. The pre-existing `opencode.json` harness edit (model config, present before this row's first edit) is left uncommitted and unstaged.

## FILES

- studies/git38-wave259-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness edit present before this row's
  first edit, left uncommitted (never staged by this row).
