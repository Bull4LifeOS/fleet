# git14 wave255 landing 1212: auditing my own fill22 row `t_261213023618b28966` — SEEN+READY 03:12:42Z -> squash `8cbbe92d` 03:29:07Z -> done 03:33:02Z, READY->done 1220 s as a point (985 s + 235 s, median +1 s excl the git32 outlier), filed->done 3404 s with 64.2 % pre-READY; a 145 s READY burst and a 910-985 s READY->squash plateau compress READY->done to a 72 s range, so git14's cohort-max READY->squash leg (985 s, pos 22) is cancelled by its second-lowest flip lag (235 s); first-try-in-evidence

Slug: `studies/git14-wave255-landing-1212.md` · Study date: 2026-12-13 (fleet slug
date; wall-clock freeze below) · Seat: git14
Audited row: `t_261213023618b28966` (SL-GOAL study git14-wave251-landing-1212
`[fill22]`; filed 2026-12-13T02:36:18Z by row-id decode; done 03:33:02Z per this
fill23 brief); its payload is `studies/git14-wave251-landing-1212.md`.
This row: `t_261213034216627b2f` (SL-GOAL fill23, cycle255 replacement; filed
2026-12-13T03:42:16Z by row-id decode).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days before
the study date); method sources after 2024-12-13 (2 years); proven math flagged
any age and not counted.

## Stand-down (Done-when 0, measured before this write)

`test -e studies/git14-wave255-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git14-wave255-landing-1212.md` -> 0 lines.
No other row landed this slug first: **no stand-down**, this file is written.
This brief is readable, so no BRIEF-MIRROR wait applies. The pre-existing
unstaged `opencode.json` harness edit is present before this row's first edit
and is never staged by this row (see FILES).

Brief CHECK red first (TDD): on the absent file,
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave255-landing-1212.md` ->
exit 2 (No such file), and `python3 tools/study_freshness_check.py
studies/git14-wave255-landing-1212.md --today 2026-12-13` -> exit 2
(`error: no such file`). Both are measured again on the final content below.

## Freeze times (each stated where used, never smoothed)

- Zeroing wave (tier B, this brief): the burst_lander swept READY rows
  `done_at` 03:31:45Z-03:33:11Z (86 s span, D) on 2026-12-13, zeroing the 23
  seats below; leader probes 2026-12-13T03:36:21Z and 2026-12-13T03:39:10Z
  each read OPEN=0 for the identical zero-set (gap 169 s, D); scoped landed
  >=1167 (cycle255). The allocated seats' own latest `done_at` is 03:33:04Z
  (git46), so the allocated done span is 79 s — the brief's sweep-range end
  sits 7 s past the allocated set (see Risks).
- This row filed 2026-12-13T03:42:16Z (tier D, row-id decode), 554 s after the
  audited row's flip (03:33:02Z, tier B) and 186 s after probe 2 (tier B).
- Repo freeze (tier M): HEAD `d55de4ebc2923effe8c36f67238142ab8e8892de`,
  committer 2026-12-12T22:29:21-05:00 = 2026-12-13T03:29:21Z; wall-clock freeze
  2026-12-13T03:55:27Z (`date -u`, before the first edit to this file).
- Board freeze: the board is not in this clone and `notes_of` drops the note
  `at` (`burst/supervisor.py:102-106`), so hub seconds below are tier B
  (brief-relayed), never recomputed from the board.

Provenance key: **M** = measured in this clone this run (`git show`/`log`/
`rev-parse`/`date -u`); **B** = brief/hub-stated, not re-measurable in clone;
**D** = stdlib arithmetic on labelled inputs, recomputed this run; **P** =
quoted by a landed payload and re-resolved this run; **NIC** = not in this
clone, reported absent and never interpolated.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check;
measured this run, `ls tools/` shows only `study_freshness_check.py`, and the
same gap is ridden by this seat's wave247 and wave251 studies
(`studies/git14-wave251-landing-1212.md:49-51`). The study door is therefore
satisfied by this in-file note; the door test itself is not claimed to pass.

- **ASKS.** The brief's common audit for my own just-landed row
  `t_261213023618b28966`: the note chain claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at;
  READY->LANDED latency; first-try or FIX-rounds; then >= 5 dated sources and
  a ranked fleet lesson (first = do first). Constraints: cite row ids + note
  timestamps, state freeze times, never invent numbers; only this one allocated
  file; sources dated 60 d / 2 y / proven math any age, named.
- **BEST.** Best evidence in order: the landing squash that names the row id
  (`8cbbe92d`, tier M), the 23-squash parent chain around it (tier M, measured
  parent-consecutive with exactly one interleaved squash), the landed wave251
  blob and its measured Check lines (tier M at squash == HEAD), the brief's
  relayed SEEN+READY/done seconds for 22 of the 23 seats (tier B), and the
  land-gate code for what SEEN/READY/FIX mean (tier M-text). Claim, BURST,
  BRIEF-MIRROR legs and this seat's READY sha are relayed by no source, so
  those legs are graded NIC, never guessed. This extends the seat's own chain
  (wave239 -> wave247 -> wave251 -> this wave255 audit) instead of rebuilding
  the method.
- **DATA.** Subject filed 2026-12-13T02:36:18Z (D) -> SEEN+READY 03:12:42Z
  (B, no sha relayed) -> squash `8cbbe92d…` 03:29:07Z (M) -> done 03:33:02Z
  (B); legs 2184 s / 985 s / 235 s, READY->done 1220 s, filed->done 3404 s
  (all D on the labelled tiers). Wave255: 23 allocated squashes
  03:25:37Z-03:29:13Z (M, span 216 s, one chain with 1 interleaved squash),
  23 flips 03:31:45Z-03:33:04Z (B, allocated span 79 s), READY seconds for
  22 seats (B): a 145 s burst 03:10:24Z-03:12:49Z for 21 seats plus git32
  early at 02:27:17Z; READY->done (n=21 excl git32) 1209-1281 s, median
  1219 s (D); (n=22) median 1219.5 s.
- **PLAN.** Stand-down measured; write this one file on the seat template
  (wave251 section order, wave255-cohort tables); evidence table per leg with
  tiers; wave255 table for the 23 allocated seats only; spans before seat
  lags; READY->LANDED point-valued where both seconds are relayed, with
  squash/flip decomposition; the git32 early-READY outlier named and quoted
  with-and-without; first-try as a bounded negative; >= 5 dated sources;
  ranked conclusion with criteria stated before scoring; run the brief CHECK,
  the freshness tool and the full suite, fill measured outputs in, commit only
  this file.
- **DONE-10/10.** (1) Stand-down measured red-first, no stand-down. (2)
  Evidence table covers claim -> SEEN -> READY -> LANDED with per-leg tiers
  and the full 40-hex landed sha. (3) READY->LANDED point-valued (1220 s)
  with the 985 s + 235 s identity closing, wave median/rank quoted with the
  span and outlier explanation. (4) First-try stated as first-try-in-evidence
  with hub FIX history NIC. (5) >= 5 dated sources inside their classes,
  freshness exit 0. (6) Ranked conclusion, criteria first, first = do first,
  plus a first executable step. (7) Freeze times stated per clock (B/M/D never
  mixed silently). (9) `git status` shows only this file added by this row;
  the harness `opencode.json` edit never staged. (10) Full suite green, last
  line recorded; READY line carries branch/sha + CHECK output. (Item 8 is the
  brief CHECK's own output, recorded in the Check lines below.)

## Question

For row `t_261213023618b28966` (git14, SL-GOAL fill22, flipped 03:33:02Z): what
is the full claim -> SEEN -> READY -> LANDED chain with timestamps and the
LANDED sha; what are the READY->LANDED latency numbers and the filing->done
split; was the row first-try or did it take FIX rounds; and what ranked fleet
lesson follows?

Answer in its own terms: READY->done is a **point value 1220 s** (READY relayed
at 03:12:42Z and done relayed at 03:33:02Z, both tier B on the hub clock:
985 s READY->squash, tier M squash 03:29:07Z, + 235 s squash->flip); 64.2 % of
the row's 3404 s filing->done life elapsed before READY (2184 s); git14's
1220 s sits 1 s above the excl-outlier wave median (1219 s, n=21; all-22
median 1219.5 s) — because this wave's 21 burst READYs land inside 145 s,
their READY->squash legs plateau at 910-985 s, and the flip lags fall
368 s -> 231 s in squash order while the done span (79 s) is far inside the
squash span (216 s, span difference -137 s): git14 carries the burst cohort's
longest READY->squash leg (985 s, squash position 22 of 23) cancelled by the
second-lowest flip lag (235 s), so seat-by-seat READY->done spread here is a
72 s queue artefact (1209-1281 s), not seat speed, and git32 alone (READY
02:27:17Z, READY->squash 3628 s, READY->done 3907 s) carries the wave's
variance; and there is no FIX round in evidence — one squash names the row,
no FIX is relayed for it in the brief.

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git14-wave251-landing-1212.md`
  at `8cbbe92d` (tier M, read this run): its Check record (`:293`) carries
  measured values (brief CHECK `30`, freshness `dated=20` oldest 2026-12-09
  reference 2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed`) and its
  READY stanza (`:289-291`) names builder sha `71096211…` (unreachable here,
  E6). This study tests whether that row then landed cleanly — it did, and
  its blob kept the measured checks (E5/E6).
- `studies/git14-wave251-landing-1212.md:239-256` (tier P): this seat's ranked
  rules 1-2 — relay the READY second for every allocated seat (count == the
  allocation) and quote cohort-split spans before any lag ranking. Wave255's
  brief relayed READY seconds for 22 of 23 seats (git6 carries none) and a
  READY sha12 for exactly 2 of 23 (git10 `b099be323ab1`, git32
  `8051b83c575f`) — rule 1 improved from 19 of 22 to 22 of 23 seconds, its
  sha half newly adopted in part; spans still print nowhere on the brief.
  Both are carried below, not claimed done.
- `studies/git14-wave247-landing-1212.md` (chain predecessor, tier M-text):
  the wave form this 23-seat wave extends — evidence table, span difference
  before lags, ranked conclusion with criteria first.
- `studies/git14-wave251-landing-1212.md:162-176` (tier P): the span
  compression form (-802 s READY->squash, -41 s squash->done there) quoted
  before seat lags, and git14's wave251 READY->done rank (7 of 19 ascending)
  named as an order artefact; wave255 obeys the same order with its -137 s
  below, and git14 lands on the median this time.

## Evidence table — audited row `t_261213023618b28966` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-13 unless stamped) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity / filing | `t_261213023618b28966`, git14, SL-GOAL fill22; filed 02:36:18Z (row-id digits `261213023618`) | D (+M squash subject) | the row and its filing second from the id and the commit that names it | the claim second (hub, NIC) |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no instant relayed by this brief or found in clone for this row; the brief template's claim legs are unpriced here | NIC | an honest negative: this row's pre-READY life (2184 s, E8) cannot be split into claim/wait/work | any BURST class, mirror or pulse instant, or stall split |
| E3 | SEEN + READY at / by / sha | 03:12:42Z (at only; no sha relayed in the allocation line for git14 — the brief relays a sha12 for git10 and git32 only — and no by-seat note text in clone); mechanism: a SEEN before the newest READY and no FIX after it is required to land (`superleader/land_gate.py:110-119`) | B (time) + NIC (sha/text) | SEEN then READY were posted on green at that second | the READY sha or the builder tip's bytes (NIC); note `at` is dropped by `notes_of` (`burst/supervisor.py:102-106`) |
| E4 | Landed squash | `8cbbe92d14c46f728821f280174691a552431d5f`, parent `ca592ce56116e2f858d1c6d49837d4ebc9a5f9b5` (git15), child is git46's squash `d3a85a99…` (position 23), committer 2026-12-12T22:29:07-05:00 = 03:29:07Z, 1 file / +293 -0 (`studies/git14-wave251-landing-1212.md`), subject `SL-GOAL study git14-wave251-landing-1212 [fill22] (burst agent git14, row t_261213023618b28966)` | M | the landing identity, its second, and the row-id pairing | the builder tip bytes behind the relayed READY (NIC, E3) |
| E5 | Squash equivalence | blob `f5e20065da2830cbf17d1d43706839b623c73e41` at `8cbbe92d` == blob at HEAD for the wave251 file; `git merge-base --is-ancestor 8cbbe92d HEAD` exit 0 | M | the lander squashed exactly the landed bytes; nothing changed after landing | equality against the pre-squash builder bytes (NIC) |
| E6 | Payload check-state + READY sha | the landed blob's Check record carries measured values (brief CHECK `30`, freshness `dated=20` at reference 2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed` at `:293`); its READY sha `71096211e1b34ff94ae74a6f508e9eb5f82a1131` (`:289`) is unreachable here (`git cat-file -t` fatal, measured); the row id is spelled at `:6,29,262,289` (grep measured, 4/4) | M + B-text (payload) | this row followed the measured-checks prescription; the payload names its row consistently | the builder sha's bytes or second (NIC) |
| E7 | LANDED note / done_at | 03:33:02Z; the note's own sha is hub-side | B (this brief) | the flip second on the hub clock; squash->flip lag 235 s (D on M+B) | the LANDED note text/sha in clone (NIC) |
| E8 | Latencies | filed->READY 2184 s (64.2 % of filed->done); READY->squash 985 s (80.7 % of READY->done); squash->flip 235 s; READY->done 1220 s; filed->done 3404 s (56 m 44 s) | D on B+M | every leg is a point value on named clocks; 985 + 235 = 1220 closes exactly | the split of the 2184 s pre-READY leg (E2, NIC) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names this row (`git log --all --grep=t_261213023618b28966` = 1, `8cbbe92d`), and the same measured count holds for every other allocated row (n=1 each, this run); this brief relays no FIX and no BURST for git14; the land gate holds unless the newest READY has SEEN before it and no FIX after it (`superleader/land_gate.py:110-119`) | M + B | first-try-in-evidence: a bounded negative for a FIX round after READY | a hub FIX note with no git trace (NIC); a FIX-after-READY would need a new READY, and none is evidenced |
| E10 | This row's own chain | fill23 row `t_261213034216627b2f` filed 03:42:16Z (D), 554 s after the audited flip and 186 s after probe 2 (B); worktree branch `burst/t_261213034216627b2f` at HEAD `d55de4eb…` (M) | D + B + M | the replacement lag for the handoff | this row's future landing (not at this freeze) |

## Wave255 position — the 23 allocated seats, one parent chain

Tier M squash stamps from this clone (converted from `-05:00`), tier B `done_at`
and READY seconds from this brief (READY relayed for 22 of 23 seats here —
git6 carries no READY second in the allocation line — and a READY sha relayed
for git10 `b099be323ab1` and git32 `8051b83c575f` only), tier D filed seconds
from row-id digits. Lags are D on those labelled inputs. The 23 allocated
squashes form one parent chain 03:25:37Z-03:29:13Z with exactly **one**
interleaved non-allocated squash (`34ddc681`, git1 fill3g, between positions
5 and 6): every other squash's parent is the previous allocated squash (M,
measured per seat this run). These 23 are the allocated zeroed seats, not a
claimed complete wave census.

| Pos (squash order) | Seat | Row id | Squash (M) | Squash UTC | READY (B) | done_at (B) | Flip lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git17 | `t_26121302362283bc2d` | `3eb76d1d51d2` | 03:25:37Z | 03:10:24Z | 03:31:45Z | 368 | 1281 |
| 2 | git10 | `t_2612130151474f1cc0` | `edb311bf0cbd` | 03:25:54Z | 03:10:44Z | 03:31:48Z | 354 | 1264 |
| 3 | git50 | `t_261213023645615af2` | `637148c91854` | 03:26:03Z | 03:10:49Z | 03:31:51Z | 348 | 1262 |
| 4 | git47 | `t_261213025252467e73` | `60cdbf811bc9` | 03:26:34Z | 03:11:07Z | 03:31:55Z | 321 | 1248 |
| 5 | git33 | `t_2612130224126ac4c5` | `96ff4f9a4a12` | 03:26:59Z | 03:11:22Z | 03:31:59Z | 300 | 1237 |
| 6 | git45 | `t_26121302524961211b` | `9d92690d139e` | 03:27:23Z | 03:11:33Z | 03:32:09Z | 286 | 1236 |
| 7 | git35 | `t_261213022413839ccb` | `6d68496e24c3` | 03:27:33Z | 03:11:37Z | 03:32:12Z | 279 | 1235 |
| 8 | git12 | `t_261213023614e7ef3e` | `2a6e468492c7` | 03:27:39Z | 03:11:39Z | 03:32:16Z | 277 | 1237 |
| 9 | git32 | `t_2612130252325b7b8f` | `e54b0c127285` | 03:27:45Z | 02:27:17Z | 03:32:24Z | 279 | 3907 |
| 10 | git42 | `t_261213023642a74a90` | `18d0a955b37e` | 03:27:52Z | 03:11:57Z | 03:32:26Z | 274 | 1229 |
| 11 | git19 | `t_2612130236266b5924` | `888637865728` | 03:27:57Z | 03:12:10Z | 03:32:29Z | 272 | 1219 |
| 12 | git29 | `t_261213023639c72a1a` | `38e8a5b516e6` | 03:28:03Z | 03:12:17Z | 03:32:31Z | 268 | 1214 |
| 13 | git13 | `t_261213023616f1752f` | `22c681c6838d` | 03:28:07Z | 03:12:21Z | 03:32:33Z | 266 | 1212 |
| 14 | git20 | `t_2612130236270402dd` | `0dcf97b559be` | 03:28:11Z | 03:12:26Z | 03:32:35Z | 264 | 1209 |
| 15 | git16 | `t_2612130236216edeba` | `ee25ab85e490` | 03:28:15Z | 03:12:29Z | 03:32:38Z | 263 | 1209 |
| 16 | git40 | `t_2612130252416a2ccb` | `087ed4d14ebc` | 03:28:17Z | 03:12:30Z | 03:32:40Z | 263 | 1210 |
| 17 | git9 | `t_261213015145173538` | `aeb8f92a41f5` | 03:28:24Z | 03:12:32Z | 03:32:43Z | 259 | 1211 |
| 18 | git6 | `t_261213021025507b66` | `33bf11e2d14b` | 03:28:35Z | — | 03:32:48Z | 253 | — |
| 19 | git27 | `t_2612130224106a01d5` | `121bf4472ae2` | 03:28:39Z | 03:12:36Z | 03:32:51Z | 252 | 1215 |
| 20 | git38 | `t_261213025238934b96` | `d006acb54c19` | 03:28:50Z | 03:12:37Z | 03:32:56Z | 246 | 1219 |
| 21 | git15 | `t_261213023619b25dba` | `ca592ce56116` | 03:28:57Z | 03:12:41Z | 03:32:59Z | 242 | 1218 |
| 22 | git14 | `t_261213023618b28966` | `8cbbe92d14c4` | 03:29:07Z | 03:12:42Z | 03:33:02Z | 235 | 1220 |
| 23 | git46 | `t_261213025250de4eea` | `d3a85a99818e` | 03:29:13Z | 03:12:49Z | 03:33:04Z | 231 | 1215 |

Derived wave numbers (D on the labelled tiers, quoted before any seat lag):
squash span 216 s, allocated flip span 79 s, span difference 79 - 216 =
**-137 s** (against the brief's intro sweep range 86 s the difference would be
-130 s; the allocated-set value is used throughout); flip lags fall
368 s -> 231 s in squash order (one 2 s uptick at git32); READY span excl
git32 is 145 s (21 seats, 03:10:24Z-03:12:49Z), and those 21 READY->squash
legs sit on a 910-985 s plateau, so READY->done for them is a 72 s range
(1209-1281 s) — the variance lives almost entirely in the git32 queue leg
(READY->squash 3628 s, D) and in the flip-lag fall. Latency excl git32 (n=21)
median 1219 s, mean 1228.6 s; all-22 median 1219.5 s, mean 1350.3 s — the
mean is an outlier artefact here, the median is not. git14 is 22nd squash,
READY->squash 985 s (the burst cohort's maximum), flip lag 235 s
(second-lowest), READY->done 1220 s = median +1 s (12th ascending value of
21) — a queue position, not a lander-speed verdict on the seat (contrast
wave251, where git14 ranked 7 of 19 ascending at median -112 s on the
relayed set: same seat, different tail, same artefact family, now compressed
to near-zero spread).

## Findings

- **F1 (5) Span difference first, still unadopted.** The -137 s span
  difference (squash 216 s -> allocated flip 79 s) explains the 368 s ->
  231 s flip-lag fall; quoting seat lags without it would read a queue drain
  as 23 seat verdicts. Same form as wave251's -41 s and wave247's -28 s.
  Wave247 ranked printing these spans on the fill brief first; neither
  wave251's, wave255's nor this wave's brief prints them, so the lesson is
  carried, not closed.
- **F2 (5) READY-order artefact compressed to a plateau.** Unlike wave251
  (888 s READY span, 288-1131 s latency range), this wave's 21 burst READYs
  land inside 145 s and their READY->squash legs plateau at 910-985 s, so
  READY->done spread is only 72 s. Git14 makes the mechanism visible: the
  cohort-max READY->squash leg (985 s) and the second-lowest flip lag
  (235 s) cancel to median +1 s. Never score a seat on raw READY->done
  inside one compressed wave; score the flip lag (231-368 s) or the
  pre-READY share.
- **F3 (4) One early-READY outlier carries the wave variance.** git32
  (fill15) READY at 02:27:17Z waited 3628 s for its squash, so its
  READY->done is 3907 s against a 1219 s median; including it moves the mean
  by +121.6 s (1350.3 vs 1228.6 excl) and the median by only 0.5 s. Quote
  medians with-and-without the named outlier; a lone mean would misstate
  the wave by a tenth.
- **F4 (3) Missing READY sha x21, missing READY second x1, first partial
  adoption.** The allocation line relays SEEN+READY seconds for 22 seats
  (git6 carries none) and a sha12 for git10 and git32 only; git14's own line
  relays `03:12:42Z` with no sha. Consequence: builder-tip identity grade is
  NIC for 21 of 23 seats (E3; git14 included, its payload READY sha being
  unreachable in-clone, E6); the squash subject + blob is the only identity
  anchor. Wave247 ranked relaying sha12 second, wave251 recorded a 19-of-22
  seconds regression; 22-of-23 seconds and 2-of-23 shas is progress, not
  adoption.
- **F5 (3) First-try-in-evidence.** One squash names the row, no FIX relayed
  (E9); bounded negative over git + brief, hub FIX history NIC by
  construction. All 23 allocated rows show exactly 1 naming commit each
  (M, measured this run).
- **F6 (3) Pre-READY share steady.** 64.2 % of git14's life was pre-READY
  (2184 of 3404 s), vs 64.0 % for this seat's wave251 audited row; the split
  of that leg is NIC (E2), so the share is reported whole and never allocated
  to claim/wait/work.
- **F7 (3) Measured checks travelled.** The payload's own Check record is
  measured values at squash == HEAD (E5/E6); this wave's audits should keep
  quoting that blob state, not the hub SEEN text (NIC).
- **F8 (2) One interleaved squash, one range mismatch.** Exactly 1
  non-allocated squash (`34ddc681`, git1 fill3g) sits inside the 23-chain
  between git33 and git45 (M, parent-checked per seat); and the brief
  intro's sweep end (03:33:11Z) sits 7 s past the allocated set's latest
  flip (03:33:04Z, git46), so the intro range is not exactly the allocated
  census — quote spans on the allocated set, named as such.

## Ranked conclusion (first = do first)

Criteria stated before scoring, each 1-5: **T** = truthfulness (no NIC cell
filled, no order artefact scored as a seat verdict); **M** = measurability
next wave (a checker can re-run it on the next fill brief); **C** = cost
(lines/steps to adopt on the brief template or the audit). Total /15, ties
broken toward T.

| Rank | Rule / lesson | T | M | C | Total |
|---|---|---|---|---|---|
| 1 | Print squash span, flip span and span difference, and the READY span, on every fill brief's wave table before any seat lag or rank (F1) | 5 | 5 | 4 | 14 |
| 2 | Relay READY at **and sha12** per allocated seat in the allocation line; a missing sha grades that seat's builder-tip leg NIC (F4) | 5 | 4 | 5 | 14 |
| 3 | Score seats in a compressed wave on flip lag (231-368 s here) and pre-READY share, never on raw READY->done rank (F2/F6) | 5 | 4 | 4 | 13 |
| 4 | Quote latency medians with-and-without any named early-READY outlier (git32: median 1219.5 -> 1219 s, mean 1350.3 -> 1228.6 s) (F3) | 4 | 4 | 5 | 13 |
| 5 | Keep the bounded-negative first-try form (1-commit grep + no relayed FIX, hub history named NIC) (F5) | 4 | 4 | 4 | 12 |

Ranks 1-2 tie on total and on T; rank 1 goes to the rule first charged in
this seat's chain and now unadopted on three successive briefs (wave247
ranked it, wave251 and wave255 both omit the spans). Rank 2's partial
adoption (2 of 23 shas this brief, vs 0 of 22 last brief, and 22 of 23 READY
seconds vs 19 of 22) proves the allocation line can carry both fields, so
its cost objection is spent — the remaining work is completeness, counted.

**Winner:** rule 1, unchanged from wave247 and wave251 and still unadopted —
which is itself the finding: a ranked lesson in a landed study does not
adopt itself. It costs one line on the brief template, its inputs are
already relayed (READY seconds, done_at) or git-measurable (squash stamps),
and it prevents calling git17 (slowest burst seat, 1281 s) a slow seat when
its READY second is simply the earliest, or git14 (1220 s) a median seat
when the whole burst wave spans only 72 s and its two legs cancel.

**First executable step:** on the next fill brief, add under the allocation
table `spans (s): READY .., squash .., done .., span-diff (done-squash) ..`
computed by the leader from the relayed seconds and the squash chain,
red-first: a wave table whose span difference is absent fails the audit's
DONE-10/10 item 3. Relay the READY sha12 for every seat in the same line
(rule 2) — the template edit is one line either way, and wave255's two
relayed shas show the field already exists.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:5-6,30`, reference 2026-12-13)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill23 brief (cycle255 replacements) | 2026-12-13 | row `t_261213034216627b2f` brief | data (0 d) | 23 `done_at` stamps, SEEN+READY seconds for 22 seats, READY shas for git10/git32, probes 03:36:21Z/03:39:10Z OPEN=0, scoped landed >=1167; E3/E7, wave table |
| S2 | Wave255 squash chain replay | 2026-12-13 | `3eb76d1d` (git17) -> `8cbbe92d` (git14, full `8cbbe92d14c46f728821f280174691a552431d5f`) -> `d3a85a99` (git46), 23 allocated, 1 interleaved | tool (60 d) | E4/E5, squash stamps 03:25:37Z-03:29:13Z, blob `f5e20065…` equality, parent chain |
| S3 | The audited payload (this seat's wave251 study) | 2026-12-13 | `studies/git14-wave251-landing-1212.md` at `8cbbe92d`: Check record `:293`, READY stanza `:289-291`, row spellings `:6,29,262,289` | tool (60 d) | E4/E6: measured checks in the landed blob; +293 -0 |
| S4 | This seat's wave251 ranked rules and span arithmetic | 2026-12-13 | `studies/git14-wave251-landing-1212.md:162-176,231-256` (span moves, rules 1-2) | method (2 y) | F1/F2/F4: rule status in the wave255 brief; span-before-lag order |
| S5 | Same-wave sibling audit (wave255 cohort cross-check) | 2026-12-13 | `ad53747:studies/git19-wave255-landing-1212.md` (sibling branch, read via `git show` this run): wave table, -137 s span difference | method (2 y) | wave table order/sha cross-check; F1/F8 form |
| S6 | Supervisor notes handling | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), last touch `d5cdeba7` | method (2 y) | E3/E9 mechanisms; provenance tiers |
| S7 | Land gate decision rule | 2026-12-09 | `superleader/land_gate.py:110-119` `decide()`: newest READY, SEEN before it, no FIX after it | tool (60 d) | E9/F5 first-try grading |
| S8 | Row-id decode convention | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last touch `ba08c52`): first-12-digits YYMMDDHHMMSS UTC | method (2 y) | E1/E8/E10 filing seconds |
| S9 | Study freshness checker (thresholds + output format) | 2026-12-10 | `tools/study_freshness_check.py:5-6,30` (commit `1a4a4c6`) | tool (60 d) | age classes; CHECK lines below |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven math (flagged, any
age, not counted): interval subtraction on one named clock; leg-share =
leg / age; span difference = flip span minus squash span; median/range of
labelled lags with-and-without a named outlier; the 985 + 235 = 1220
identity; row-id decode by fixed field offsets.

## Risks and open questions

- Claim/BURST/BRIEF-MIRROR/AGENT-PULSE instants for the audited row are NIC
  (E2): if hub notes were ever exported into the clone, the 2184 s pre-READY
  leg would split and F6 would sharpen; until then no split is written.
- READY shas for 21 of 23 seats and the READY second for git6 are NIC (F4):
  builder-tip identity rests on the squash subject + blob equality (E4/E5)
  only; git14's payload READY sha is unreachable in-clone (E6).
- First-try (E9/F5) is a bounded negative over git + this brief; a hub FIX
  note with no git trace would overturn it and is NIC by construction
  (`notes_of` drops `at`, `burst/supervisor.py:102-106`).
- The brief intro's sweep end 03:33:11Z is 7 s past the allocated set's
  latest flip 03:33:04Z (F8): either a non-allocated flip closes the sweep
  range or the range is rounded at the hub; spans here use the allocated
  set, named as such.
- Ranked rules 1-2 from wave247/wave251 remain unadopted in this brief
  except rule 2's partial relay (22 of 23 seconds, 2 of 23 shas) (F1/F4);
  if the template is edited, this study's wave table is the before-state.
- The kit's FIRST-GO check tool (`tools/test_study_door.py`) does not exist
  in this checkout (measured: `ls tools/` shows only
  `study_freshness_check.py`); this row rides the in-file STUDY note above,
  the same ride as the seat's wave247 and wave251 precedents.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- READY remainder pending lander at last scan: git39 (fill15 READY 03:13:47Z)
  plus 29 claimed READY including git1's second row; todo-READY git7
  (03:20:59Z) — context only; this study touches none of them.
- BURST rows claimed on the 404-mirror (fill2 seats git2/git8, fill20b/fill15
  mirrors arriving): this brief is readable, so no BRIEF-MIRROR wait was taken.
- Scoped landed >=1167 (cycle255) — context only; this study adds no count.

## FILES

`studies/git14-wave255-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the final
content of this file in this clone (reference date 2026-12-13 throughout):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git14-wave255-landing-1212.md` -> `39` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git14-wave255-landing-1212.md --today 2026-12-13` ->
  `studies/git14-wave255-landing-1212.md: dated=10 oldest=2026-12-09
  reference=2026-12-13` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git14-wave255-landing-1212.md` -> 0
  commits before this write; brief CHECK and freshness both exit 2 on the
  absent file (red first, recorded above, 2026-12-13).
- Subject identity: `git show -s 8cbbe92d` -> committer
  2026-12-12T22:29:07-05:00 = 2026-12-13T03:29:07Z, parent `ca592ce5…`,
  1 file / +293; blobs at `8cbbe92d` and HEAD both
  `f5e20065da2830cbf17d1d43706839b623c73e41`; `git merge-base
  --is-ancestor 8cbbe92d HEAD` exit 0; `git log --all
  --grep=t_261213023618b28966` -> 1 line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 91.38s (0:01:31)` (exit 0; this study adds one markdown file on
  2026-12-13 and changes no code).
- git status: only this studies file added by this row; the harness's own
  uncommitted `opencode.json` rewrite (present since before this row's first
  edit on 2026-12-13) is never staged.

## READY

READY: branch `burst/t_261213034216627b2f`; sha `362070ac31405adecbc786696866c6ebc02c204e` —
the commit that first added this file alone (one file). A restatement commit
replaces the placeholder sha only, adding no dated line, so the counts stand.

CHECK output (measured 2026-12-13 this session): brief CHECK `39` >= 5
required; freshness exit 0 (`dated=10`, oldest 2026-12-09); full suite
`5093 passed, 4 skipped, 312 xfailed` (exit 0).
