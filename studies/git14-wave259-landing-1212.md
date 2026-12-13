# git14 wave259 landing 1212: auditing my own fill23 row `t_261213034216627b2f` — SEEN+READY 04:01:54Z -> squash `6268c63e` 04:26:43Z -> done 04:30:31Z, READY->done 1717 s as a point (1489 s + 228 s), filed->done 2895 s with 40.7 % pre-READY; the 25-seat wave pools two READY cohorts (fill23 x15 READY 03:55:16Z-04:01:54Z, fill22b x10 READY 04:08:54Z-04:11:32Z, a 420 s READY gap between them), so the pooled median (1764 s) sits in the empty gap between the subgroup medians (2022 s and 1194 s) and git14 is simultaneously the fill23 minimum (1717 s) and 11th of 25 pooled; first-try-in-evidence

Slug: `studies/git14-wave259-landing-1212.md` · Study date: 2026-12-13 (fleet slug
date; wall-clock freeze below) · Seat: git14
Audited row: `t_261213034216627b2f` (SL-GOAL study git14-wave255-landing-1212
`[fill23]`; filed 2026-12-13T03:42:16Z by row-id decode; done 04:30:31Z per this
fill25 brief); its payload is `studies/git14-wave255-landing-1212.md`.
This row: `t_2612130447179f6f88` (SL-GOAL fill25, cycle259 replacement; filed
2026-12-13T04:47:17Z by row-id decode).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days before
the study date); method sources after 2024-12-13 (2 years); proven math flagged
any age and not counted.

## Stand-down (Done-when 0, measured before this write)

`test -e studies/git14-wave259-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git14-wave259-landing-1212.md` -> 0 lines.
No other row landed this slug first: **no stand-down**, this file is written.
This brief is readable, so no BRIEF-MIRROR wait applies. The pre-existing
unstaged `opencode.json` harness edit is present before this row's first edit
and is never staged by this row (see FILES).

Brief CHECK red first (TDD): on the absent file,
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave259-landing-1212.md` ->
exit 2 (No such file), and `python3 tools/study_freshness_check.py
studies/git14-wave259-landing-1212.md --today 2026-12-13` -> exit 2
(`error: no such file`). Both are measured again on the final content below.

## Freeze times (each stated where used, never smoothed)

- Zeroing wave (tier B, this brief): the burst_lander swept READY rows
  `done_at` 04:29:42Z-04:30:55Z (73 s span, D) on 2026-12-13, zeroing the 25
  seats below; leader probes 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z
  each read OPEN=0 for the identical zero-set (gap 131 s, D); scoped landed
  >=1229 (cycle259). Unlike wave255, the brief's sweep range matches the
  allocated set exactly (earliest flip git27 04:29:42Z, latest git39
  04:30:55Z, both tier B).
- This row filed 2026-12-13T04:47:17Z (tier D, row-id decode), 183 s after
  probe 2 (tier B) and 1006 s after the audited row's flip (04:30:31Z, tier B).
- Repo freeze (tier M): HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`,
  committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z; wall-clock freeze
  2026-12-13T05:04:34Z (`date -u`, before the first edit to this file).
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
same gap is ridden by this seat's wave247, wave251 and wave255 studies
(`studies/git14-wave255-landing-1212.md:57-61`). The study door is therefore
satisfied by this in-file note; the door test itself is not claimed to pass.

- **ASKS.** The brief's common audit for my own just-landed row
  `t_261213034216627b2f`: the note chain claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at;
  READY->LANDED latency; first-try or FIX-rounds; then >= 5 dated sources and
  a ranked fleet lesson (first = do first). Constraints: cite row ids + note
  timestamps, state freeze times, never invent numbers; only this one allocated
  file; sources dated 60 d / 2 y / proven math any age, named.
- **BEST.** Best evidence in order: the landing squash that names the row id
  (`6268c63e`, tier M), the 25-squash parent chain around it (tier M, measured
  consecutive with zero interleaved squashes, but two READY cohorts concatenated),
  the landed wave255 blob and its measured Check lines (tier M at squash == HEAD),
  the brief's relayed SEEN+READY/done seconds for all 25 seats (tier B), and the
  land-gate code for what SEEN/READY/FIX mean (tier M-text). Claim, BURST,
  BRIEF-MIRROR legs and this seat's READY sha are relayed by no source, so
  those legs are graded NIC, never guessed. This extends the seat's own chain
  (wave239 -> wave247 -> wave251 -> wave255 -> this wave259 audit) instead of
  rebuilding the method.
- **DATA.** Subject filed 2026-12-13T03:42:16Z (D) -> SEEN+READY 04:01:54Z
  (B, no sha relayed) -> squash `6268c63e…` 04:26:43Z (M) -> done 04:30:31Z
  (B); legs 1178 s / 1489 s / 228 s, READY->done 1717 s, filed->done 2895 s
  (all D on the labelled tiers). Wave259: 25 allocated squashes
  04:26:43Z-anchored chain 04:25:33Z-04:27:23Z (M, span 110 s, one chain with
  0 interleaved squashes, positions 1-15 fill23 then 16-25 fill22b),
  25 flips 04:29:42Z-04:30:55Z (B, span 73 s), READY seconds for all 25
  seats (B): fill23 03:55:16Z-04:01:54Z (398 s span), a 420 s gap, then
  fill22b 04:08:54Z-04:11:32Z (158 s span); READY->done fill23 (n=15)
  1717-2066 s median 2022 s, fill22b (n=10) 1163-1299 s median 1194 s,
  pooled (n=25) median 1764 s sitting between the cohorts (D).
- **PLAN.** Stand-down measured; write this one file on the seat template
  (wave255 section order, wave259-cohort table); evidence table per leg with
  tiers; wave259 table for the 25 allocated seats only, split by cohort;
  spans before seat lags; READY->LANDED point-valued where both seconds are
  relayed, with squash/flip decomposition per subgroup (never pooled without
  the subgroup quote); first-try as a bounded negative; >= 5 dated sources;
  ranked conclusion with criteria stated before scoring; run the brief CHECK,
  the freshness tool and the full suite, fill measured outputs in, commit only
  this file.
- **DONE-10/10.** (1) Stand-down measured red-first, no stand-down. (2)
  Evidence table covers claim -> SEEN -> READY -> LANDED with per-leg tiers
  and the full 40-hex landed sha. (3) READY->LANDED point-valued (1717 s)
  with the 1489 s + 228 s identity closing, subgroup medians quoted before
  the pooled rank. (4) First-try stated as first-try-in-evidence
  with hub FIX history NIC. (5) >= 5 dated sources inside their classes,
  freshness exit 0. (6) Ranked conclusion, criteria first, first = do first,
  plus a first executable step. (7) Freeze times stated per clock (B/M/D never
  mixed silently). (9) `git status` shows only this file added by this row;
  the harness `opencode.json` edit never staged. (10) Full suite green, last
  line recorded; READY line carries branch/sha + CHECK output. (Item 8 is the
  brief CHECK's own output, recorded in the Check lines below.)

## Question

For row `t_261213034216627b2f` (git14, SL-GOAL fill23, flipped 04:30:31Z): what
is the full claim -> SEEN -> READY -> LANDED chain with timestamps and the
LANDED sha; what are the READY->LANDED latency numbers and the filing->done
split; was the row first-try or did it take FIX rounds; and what ranked fleet
lesson follows?

Answer in its own terms: READY->done is a **point value 1717 s** (READY relayed
at 04:01:54Z and done relayed at 04:30:31Z, both tier B on the hub clock:
1489 s READY->squash, tier M squash 04:26:43Z, + 228 s squash->flip); 40.7 % of
the row's 2895 s filing->done life elapsed before READY (1178 s, the cohort
maximum); git14 is the **minimum READY->done of the fill23 subgroup** (1717 s,
median -305 s) yet **11th of 25 pooled**, because this wave concatenates two
READY cohorts — fill23 squashed first (positions 1-15) and fill22b second
(positions 16-25), whose READYs are 420 s later, so every fill22b seat's
READY->done (1163-1299 s) undercuts every fill23 seat's (1717-2066 s) regardless
of seat: the pooled median 1764 s falls in the empty gap between the subgroup
medians and describes no actual cohort; and there is no FIX round in evidence
— one squash names the row, no FIX is relayed for it in the brief.

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git14-wave255-landing-1212.md`
  at `6268c63e` (tier M, read this run): its Check record (`:384-401`) carries
  measured values (brief CHECK `39`, freshness `dated=10` oldest 2026-12-09
  reference 2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed`) and its
  READY stanza (`:408`) names builder sha `362070ac31405adecbc786696866c6ebc02c204e`
  (unreachable here, E6). This study tests whether that row then landed cleanly
  — it did, and its blob kept the measured checks (E5/E6).
- `studies/git14-wave255-landing-1212.md:283-320` (tier P): this seat's ranked
  rules 1-2 — print squash/flip spans and the span difference on every fill
  brief, and relay READY at **and sha12** per allocated seat. Wave259's brief
  still prints no spans; it relayed READY seconds for all 25 seats (wave255:
  22 of 23) but a READY sha12 for only 3 of 25 (git12 `1fc2c0d5987f`, git20
  `bebf41659158`, git47 `44840c12a075`) — rule 2's seconds half full, its sha
  half regressed (2 of 23 -> 3 of 25 is the same near-zero adoption). Both
  are carried below, not claimed done.
- `studies/git14-wave255-landing-1212.md:215-231` (tier P): the span-before-lag
  form (-137 s there) and git14's wave255 median-+1 s verdict; wave259 obeys
  the same order with its -37 s below, and git14's rank artefact changes shape
  (cohort-pooled, F1/F3) instead of disappearing.
- `studies/git14-wave251-landing-1212.md` (chain predecessor, tier M-text):
  the wave form this 25-seat two-cohort wave extends — evidence table,
  span difference before lags, ranked conclusion with criteria first.

## Evidence table — audited row `t_261213034216627b2f` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-13 unless stamped) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity / filing | `t_261213034216627b2f`, git14, SL-GOAL fill23; filed 03:42:16Z (row-id digits `261213034216`) | D (+M squash subject) | the row and its filing second from the id and the commit that names it | the claim second (hub, NIC) |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no instant relayed by this brief or found in clone for this row; the brief template's claim legs are unpriced here | NIC | an honest negative: this row's pre-READY life (1178 s, E8) cannot be split into claim/wait/work | any BURST class, mirror or pulse instant, or stall split |
| E3 | SEEN + READY at / by / sha | 04:01:54Z (at only; no sha relayed in the allocation line for git14 — the brief relays a sha12 for git12, git20 and git47 only — and no by-seat note text in clone); mechanism: a SEEN before the newest READY and no FIX after it is required to land (`superleader/land_gate.py:110-119`) | B (time) + NIC (sha/text) | SEEN then READY were posted on green at that second | the READY sha or the builder tip's bytes (NIC); note `at` is dropped by `notes_of` (`burst/supervisor.py:102-106`) |
| E4 | Landed squash | `6268c63eaf4247a7e2ea0fc3082b988a79233acd`, parent `834b6c4f3ffad5dff554be6962903ba1895e0b0b` (git45), child is git44's squash `fa3c44acd70b…` (position 16, the first fill22b seat), committer 2026-12-12T23:26:43-05:00 = 04:26:43Z, 1 file / +414 -0 (`studies/git14-wave255-landing-1212.md`), subject `SL-GOAL study git14-wave255-landing-1212 [fill23] (burst agent git14, row t_261213034216627b2f)` | M | the landing identity, its second, and the row-id pairing | the builder tip bytes behind the relayed READY (NIC, E3) |
| E5 | Squash equivalence | blob `4579dd99883a55039772f9d9f86c4f88d6b5d717` at `6268c63e` == blob at HEAD for the wave255 file; `git merge-base --is-ancestor 6268c63e HEAD` exit 0 | M | the lander squashed exactly the landed bytes; nothing changed after landing | equality against the pre-squash builder bytes (NIC) |
| E6 | Payload check-state + READY sha | the landed blob's Check record carries measured values (brief CHECK `39`, freshness `dated=10` at reference 2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed` at `:399-401`); its READY sha `362070ac31405adecbc786696866c6ebc02c204e` (`:408`) is unreachable here (`git cat-file -t` fatal, measured); the row id is spelled at `:8,174,326,408` (grep measured, 4 hits) | M + B-text (payload) | this row followed the measured-checks prescription; the payload names its row consistently | the builder sha's bytes or second (NIC) |
| E7 | LANDED note / done_at | 04:30:31Z; the note's own sha is hub-side | B (this brief) | the flip second on the hub clock; squash->flip lag 228 s (D on M+B) | the LANDED note text/sha in clone (NIC) |
| E8 | Latencies | filed->READY 1178 s (40.7 % of filed->done, cohort maximum); READY->squash 1489 s (86.7 % of READY->done); squash->flip 228 s; READY->done 1717 s; filed->done 2895 s (48 m 15 s) | D on B+M | every leg is a point value on named clocks; 1489 + 228 = 1717 closes exactly | the split of the 1178 s pre-READY leg (E2, NIC) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names this row (`git log --all --grep=t_261213034216627b2f` = 1, `6268c63e`), and the same measured count holds for every other allocated row (n=1 each, this run); this brief relays no FIX and no BURST for git14; the land gate holds unless the newest READY has SEEN before it and no FIX after it (`superleader/land_gate.py:110-119`) | M + B | first-try-in-evidence: a bounded negative for a FIX round after READY | a hub FIX note with no git trace (NIC); a FIX-after-READY would need a new READY, and none is evidenced |
| E10 | This row's own chain | fill25 row `t_2612130447179f6f88` filed 04:47:17Z (D), 1006 s after the audited flip and 183 s after probe 2 (B); worktree branch `burst/t_2612130447179f6f88` at HEAD `aa0879d1…` (M) | D + B + M | the replacement lag for the handoff | this row's future landing (not at this freeze) |

## Wave259 position — the 25 allocated seats, one parent chain, two READY cohorts

Tier M squash stamps from this clone (converted from `-05:00`), tier B `done_at`
and READY seconds from this brief (READY relayed for all 25 seats here, and a
READY sha12 relayed for git12 `1fc2c0d5987f`, git20 `bebf41659158` and git47
`44840c12a075` only), tier D filed seconds from row-id digits. Lags are D on
those labelled inputs. The 25 allocated squashes form one parent-consecutive
chain 04:25:33Z-04:27:23Z with **zero** interleaved non-allocated squashes:
every squash's parent is the previous allocated squash except position 1,
whose parent `b921d1c79506…` precedes the cohort (M, measured per seat this
run). Positions 1-15 are the fill23 cohort, 16-25 the fill22b cohort — the
chain concatenates the two waves in READY order, it does not interleave them.
These 25 are the allocated zeroed seats, not a claimed complete wave census.

| Pos (squash order) | Seat | Row id | Squash (M) | Squash UTC | READY (B) | done_at (B) | R2S s | Flip s | R2D s |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git27 | `t_261213034226c65250` | `c4d3a9161f97` | 04:25:33Z | 03:55:16Z | 04:29:42Z | 1817 | 249 | 2066 |
| 2 | git19 | `t_26121303422396d9fa` | `bae33271b8a6` | 04:25:36Z | 03:55:34Z | 04:29:45Z | 1802 | 249 | 2051 |
| 3 | git47 | `t_26121303424232a7ee` | `25ec8af073b4` | 04:25:39Z | 03:55:39Z | 04:29:48Z | 1800 | 249 | 2049 |
| 4 | git32 | `t_26121303422955e897` | `38e1ddd1b392` | 04:25:45Z | 03:55:51Z | 04:29:52Z | 1794 | 247 | 2041 |
| 5 | git12 | `t_261213034212d6f402` | `9ba8085b3d44` | 04:25:53Z | 03:56:04Z | 04:30:00Z | 1789 | 247 | 2036 |
| 6 | git20 | `t_261213034224f58c3b` | `9bf31d6e7d4b` | 04:26:01Z | 03:56:19Z | 04:30:07Z | 1782 | 246 | 2028 |
| 7 | git46 | `t_2612130342410a8577` | `19888981ebb6` | 04:26:05Z | 03:56:28Z | 04:30:11Z | 1777 | 246 | 2023 |
| 8 | git33 | `t_2612130342317024d2` | `ad849b2cbcf1` | 04:26:14Z | 03:56:32Z | 04:30:14Z | 1782 | 240 | 2022 |
| 9 | git38 | `t_2612130342344027c1` | `4bbdce56c048` | 04:26:20Z | 03:56:37Z | 04:30:16Z | 1783 | 236 | 2019 |
| 10 | git35 | `t_261213034232478df8` | `1b0c9e2cd49d` | 04:26:22Z | 03:57:05Z | 04:30:19Z | 1757 | 237 | 1994 |
| 11 | git40 | `t_2612130342360618f8` | `9cc539462a82` | 04:26:24Z | 03:57:49Z | 04:30:21Z | 1715 | 237 | 1952 |
| 12 | git15 | `t_2612130342182daab9` | `d2c9db86bdaa` | 04:26:27Z | 03:59:46Z | 04:30:23Z | 1601 | 236 | 1837 |
| 13 | git13 | `t_261213034215d90125` | `544e2e410e34` | 04:26:31Z | 04:01:01Z | 04:30:25Z | 1530 | 234 | 1764 |
| 14 | git45 | `t_261213034239e2e9e1` | `834b6c4f3ffa` | 04:26:35Z | 04:01:50Z | 04:30:28Z | 1485 | 233 | 1718 |
| 15 | git14 | `t_261213034216627b2f` | `6268c63eaf42` | 04:26:43Z | 04:01:54Z | 04:30:31Z | 1489 | 228 | 1717 |
| 16 | git44 | `t_261213035728cc0bf1` | `fa3c44acd70b` | 04:26:52Z | 04:08:54Z | 04:30:33Z | 1078 | 221 | 1299 |
| 17 | git11 | `t_26121303565971f03b` | `66df4831c529` | 04:26:56Z | 04:09:33Z | 04:30:35Z | 1043 | 219 | 1262 |
| 18 | git36 | `t_2612130357194f5aeb` | `bf40ec7aad70` | 04:27:02Z | 04:09:38Z | 04:30:38Z | 1044 | 216 | 1260 |
| 19 | git18 | `t_261213035701651619` | `050ff9d4fe0e` | 04:27:06Z | 04:10:14Z | 04:30:40Z | 1012 | 214 | 1226 |
| 20 | git22 | `t_261213035704648598` | `2b8bdf02d5ea` | 04:27:09Z | 04:10:49Z | 04:30:42Z | 980 | 213 | 1193 |
| 21 | git49 | `t_261213035731573867` | `5b6183cabcf2` | 04:27:11Z | 04:10:52Z | 04:30:45Z | 979 | 214 | 1193 |
| 22 | git41 | `t_261213035725c49fa1` | `e41088853e46` | 04:27:13Z | 04:10:52Z | 04:30:47Z | 981 | 214 | 1195 |
| 23 | git21 | `t_261213035702cce378` | `758ab5524925` | 04:27:16Z | 04:11:20Z | 04:30:49Z | 956 | 213 | 1169 |
| 24 | git31 | `t_261213035716bda0c1` | `eb18fdcac795` | 04:27:18Z | 04:11:24Z | 04:30:51Z | 954 | 213 | 1167 |
| 25 | git39 | `t_26121303572356c79e` | `d1136446fb94` | 04:27:23Z | 04:11:32Z | 04:30:55Z | 951 | 212 | 1163 |

Derived wave numbers (D on the labelled tiers, quoted before any seat lag):
squash span 110 s, flip span 73 s, span difference 73 - 110 = **-37 s**;
by subgroup, fill23 (n=15): squash span 70 s, READY span 398 s, flip span
49 s, span difference -21 s, READY->done 1717-2066 s median 2022 s mean
1954.5 s; fill22b (n=10): squash span 31 s, READY span 158 s, flip span
22 s, span difference -9 s, READY->done 1163-1299 s median 1194 s mean
1212.7 s. The pooled READY span is 976 s, but 420 s of it is the empty gap
between git14's READY (04:01:54Z, last fill23) and git44's (04:08:54Z, first
fill22b); pooled READY->done median 1764 s (git13) and mean 1657.8 s both sit
between the subgroups and describe neither. Flip lags fall 249 s -> 212 s in
squash order (range 37 s, two +1 s upticks at git35 and git49/git41). Inside
fill23, the first 11 READYs land in a 153 s burst (03:55:16Z-03:57:49Z) and
their READY->squash legs plateau at 1715-1817 s; the tail four (git15, git13,
git45, git14, READY 03:59:46Z-04:01:54Z) drop to 1485-1601 s. Git14 is squash
position 15 of 25 (last fill23 seat), READY->squash 1489 s (second-lowest of
fill23, after git45's 1485 s), flip lag 228 s (lowest of fill23; 11th ascending
pooled), READY->done 1717 s = fill23 minimum and pooled rank 11 of 25 —
a cohort-boundary position, not a lander-speed verdict on the seat (contrast
wave255, where git14 sat at median +1 s inside one compressed cohort: same
seat, different pooling artefact, now a two-cohort one).

## Findings

- **F1 (5) Two cohorts pooled: the pooled median describes neither.** Every
  fill22b READY->done (1163-1299 s) undercuts every fill23 seat's (1717-2066 s)
  because the lander squashed fill23 first and fill22b's READYs are 420 s
  later (READY gap) while the squash chain is only 110 s end-to-end. The
  pooled median (1764 s) and mean (1657.8 s) fall in the empty interval
  between the subgroup medians (2022 s / 1194 s, gap 828 s). Any pooled rank
  here is a cohort label read as a seat verdict: git14 is fill23's minimum
  and pooled 11th at the same 1717 s. Split by READY cohort (the fill tag in
  the allocation line, or the READY-second gap) before quoting any median,
  rank or mean; quote the pooled figures only alongside both subgroups.
- **F2 (5) Span difference first, still unprinted.** The -37 s span
  difference (squash 110 s -> flip 73 s; subgroups -21 s and -9 s) explains
  the 249 s -> 212 s flip-lag fall; quoting seat lags without it would read
  a queue drain as 25 seat verdicts. Same form as wave255's -137 s. Wave247
  ranked printing these spans on the fill brief first; wave251, wave255 and
  wave259 briefs all omit them, so the lesson is carried, not closed. This
  brief's intro sweep range (04:29:42Z-04:30:55Z) does match the allocated
  flip span exactly here — the range mismatch of wave255 (F8 there) is gone.
- **F3 (4) Git14's rank flips by leg scored.** Same row, three legs: cohort
  maximum filed->READY (1178 s, 40.7 % of filed->done — the longest pre-READY
  wait of all 25, because git14 was filed 03:42:16Z, third-earliest, yet
  READY last among fill23 at 04:01:54Z); fill23 minimum READY->done (1717 s);
  fill23 minimum flip lag (228 s). A long pre-READY leg mechanically shortens
  the READY->done leg when the squash chain is READY-ordered, so scoring the
  seat on READY->done alone rewards the wait. Score the pre-READY share, the
  READY->squash leg and the flip lag as separate legs (as E8 does), never one
  summed rank inside a READY-ordered sweep.
- **F4 (4) Burst plateau, then cohort tail.** Fill23's first 11 READYs land
  inside 153 s and plateau at READY->squash 1715-1817 s (102 s range); the
  tail four READYs (03:59:46Z-04:01:54Z) fall to 1485-1601 s, and the whole
  fill22b cohort sits at 951-1078 s. Within-cohort READY->done spread is thus
  a READY-second artefact (fill23: 349 s total, all of it the tail), as in
  wave255's 72 s plateau but now stretched by the tail and the second cohort.
  Never score a seat on raw READY->done inside one sweep; score the flip lag
  (212-249 s) or the pre-READY share.
- **F5 (3) READY seconds complete (25 of 25), READY shas near-zero (3 of 25).**
  The allocation line relays SEEN+READY seconds for every seat (wave255:
  22 of 23) and a sha12 for git12, git20 and git47 only; git14's own line
  relays `04:01:54Z` with no sha. Consequence: builder-tip identity grade is
  NIC for 22 of 25 seats (E3; git14 included, its payload READY sha being
  unreachable in-clone, E6); the squash subject + blob is the only identity
  anchor. Wave247 ranked relaying sha12 second, wave251/wave255 recorded the
  seconds regression and partial adoption; 25-of-25 seconds is the seconds
  half completed, the sha half is still 3 seats.
- **F6 (3) First-try-in-evidence.** One squash names the row, no FIX relayed
  (E9); bounded negative over git + brief, hub FIX history NIC by
  construction. All 25 allocated rows show exactly 1 naming commit each
  (M, measured this run).
- **F7 (3) Measured checks travelled.** The payload's own Check record is
  measured values at squash == HEAD (E5/E6); this wave's audits should keep
  quoting that blob state, not the hub SEEN text (NIC).
- **F8 (2) One consecutive chain, zero interleaved, cohort boundary at the
  seam.** Positions 1-25 are parent-consecutive (M, per-seat parent check):
  wave255's single interleaved squash is gone, and the fill23/fill22b seam
  sits inside the chain between git14 (position 15, parent git45) and git44
  (position 16, parent git14) — the audited seat is the last of its cohort
  and the parent of the next cohort's first seat, which is precisely why its
  pooled rank (F1/F3) is a boundary artefact.

## Ranked conclusion (first = do first)

Criteria stated before scoring, each 1-5: **T** = truthfulness (no NIC cell
filled, no cohort/order artefact scored as a seat verdict); **M** = measurability
next wave (a checker can re-run it on the next fill brief); **C** = cost
(lines/steps to adopt on the brief template or the audit). Total /15, ties
broken toward T.

| Rank | Rule / lesson | T | M | C | Total |
|---|---|---|---|---|---|
| 1 | Split every wave table by READY cohort (fill tag / READY-second gap) before any median, rank or mean; quote subgroup medians alongside any pooled figure, and flag a pooled median that falls between cohorts (F1) | 5 | 5 | 5 | 15 |
| 2 | Print squash span, flip span and span difference, and the READY span, on every fill brief's wave table before any seat lag or rank (F2) | 5 | 5 | 4 | 14 |
| 3 | Relay READY at **and sha12** per allocated seat in the allocation line; a missing sha grades that seat's builder-tip leg NIC (F5) | 5 | 4 | 5 | 14 |
| 4 | Score seats on the three legs separately (pre-READY share, READY->squash, flip lag), never on raw READY->done rank inside a READY-ordered sweep (F3/F4) | 5 | 4 | 4 | 13 |
| 5 | Keep the bounded-negative first-try form (1-commit grep + no relayed FIX, hub history named NIC) (F6) | 4 | 4 | 4 | 12 |

Rank 1 is new this wave and outranks the carried rules 1-2 on cost alone: it
needs no template change — the fill tag and READY second are already on every
allocation line — and without it ranks 2-4 are computed on a pooled wave that
mixes two READY cohorts 420 s apart, so their spans and lags are still pooled
artefacts. Ranks 2-3 tie on total and on T; rank 2 keeps its wave247 priority
(first charged in this seat's chain, unadopted on four successive briefs).
Rank 3's seconds half is now complete (25 of 25) while its sha half sits at
3 of 25, so its remaining cost objection is spent — the work is completeness,
counted per seat.

**Winner:** rule 1, split-by-cohort before any pooled statistic. It costs
nothing on the brief (the cohort tag is already in every allocation line) and
it prevents calling git14 (1717 s) a mid-pack seat when it is its cohort's
minimum, or quoting a 1764 s "wave median" that no cohort in the wave
actually sits near (fill23 median 2022 s, fill22b median 1194 s).

**First executable step:** on the next fill brief, add under the allocation
table `cohorts: <fillA> n=.. READY .. squash .. done .. medians ..; <fillB>
n=..` computed by the leader from the relayed seconds and the squash chain,
red-first: a wave table that quotes a pooled READY->done median across a
READY gap >120 s without the subgroup medians fails the audit's DONE-10/10
item 3. Print the spans (rule 2) and relay the READY sha12 for every seat
(rule 3) in the same template edit — wave259's three relayed shas and
25-of-25 READY seconds show both fields already exist.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:5-6,30`, reference 2026-12-13)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill25 brief (cycle259 replacements) | 2026-12-13 | row `t_2612130447179f6f88` brief | data (0 d) | 25 `done_at` stamps, SEEN+READY seconds for all 25 seats, READY shas for git12/git20/git47, probes 04:42:03Z/04:44:14Z OPEN=0, scoped landed >=1229; E3/E7, wave table |
| S2 | Wave259 squash chain replay | 2026-12-13 | `c4d3a916` (git27) -> `6268c63e` (git14, full `6268c63eaf4247a7e2ea0fc3082b988a79233acd`) -> `d1136446` (git39), 25 allocated, 0 interleaved | tool (60 d) | E4/E5, squash stamps 04:25:33Z-04:27:23Z, blob `4579dd99…` equality, parent chain |
| S3 | The audited payload (this seat's wave255 study) | 2026-12-13 | `studies/git14-wave255-landing-1212.md` at `6268c63e`: Check record `:384-401`, READY stanza `:408`, row spellings `:8,174,326,408` | tool (60 d) | E4/E6: measured checks in the landed blob; +414 -0 |
| S4 | This seat's wave255 ranked rules and span arithmetic | 2026-12-13 | `studies/git14-wave255-landing-1212.md:215-231,283-320` (span moves, rules 1-2) | method (2 y) | F2/F5: rule status in the wave259 brief; span-before-lag order |
| S5 | Same-wave sibling audit (wave255 cohort cross-check for the seam seat) | 2026-12-13 | `studies/git13-wave255-landing-1212.md` at `544e2e41` (position 13 this wave): wave table, -137 s span difference (wave255) | method (2 y) | wave table order/sha cross-check; F1/F8 form |
| S6 | Supervisor notes handling | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), last touch `d5cdeba7` | method (2 y) | E3/E9 mechanisms; provenance tiers |
| S7 | Land gate decision rule | 2026-12-09 | `superleader/land_gate.py:110-119` `decide()`: newest READY, SEEN before it, no FIX after it | tool (60 d) | E9/F6 first-try grading |
| S8 | Row-id decode convention | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last touch `ba08c52`): first-12-digits YYMMDDHHMMSS UTC | method (2 y) | E1/E8/E10 filing seconds |
| S9 | Study freshness checker (thresholds + output format) | 2026-12-10 | `tools/study_freshness_check.py:5-6,30` (commit `1a4a4c6`) | tool (60 d) | age classes; CHECK lines below |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven math (flagged, any
age, not counted): interval subtraction on one named clock; leg-share =
leg / age; span difference = flip span minus squash span; median/range of
labelled lags with-and-without a named cohort split; the 1489 + 228 = 1717
identity; row-id decode by fixed field offsets.

## Risks and open questions

- Claim/BURST/BRIEF-MIRROR/AGENT-PULSE instants for the audited row are NIC
  (E2): if hub notes were ever exported into the clone, the 1178 s pre-READY
  leg would split and F3 would sharpen; until then no split is written.
- READY shas for 22 of 25 seats are NIC (F5): builder-tip identity rests on
  the squash subject + blob equality (E4/E5) only; git14's payload READY sha
  is unreachable in-clone (E6).
- First-try (E9/F6) is a bounded negative over git + this brief; a hub FIX
  note with no git trace would overturn it and is NIC by construction
  (`notes_of` drops `at`, `burst/supervisor.py:102-106`).
- The cohort split (F1) is read from the fill tags and the 420 s READY gap
  in this brief; if the lander in fact swept the two cohorts as one READY
  queue (which the parent-consecutive chain suggests), the split is an audit
  presentation rule, not a lander rule — stated as such, never as lander code.
- Ranked rules from wave247/wave251/wave255 remain unadopted in this brief
  except rule 3's seconds half (25 of 25 READY seconds) (F2/F5); if the
  template is edited, this study's wave table is the before-state.
- The kit's FIRST-GO check tool (`tools/test_study_door.py`) does not exist
  in this checkout (measured: `ls tools/` shows only
  `study_freshness_check.py`); this row rides the in-file STUDY note above,
  the same ride as the seat's wave247, wave251 and wave255 precedents.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- READY remainder pending lander at last scan: git23, git24, git25, git26,
  git28, git30, git34, git43, git48 (9) plus git37 (SEEN 04:29:14Z) — may
  sweep any moment; context only, this study touches none of them.
- BURST rows claimed/todo on the 404-mirror (fill22b/fill7e briefs): this
  brief is readable, so no BRIEF-MIRROR wait was taken.
- Scoped landed >=1229 (cycle259) — context only; this study adds no count.

## FILES

`studies/git14-wave259-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the final
content of this file in this clone (reference date 2026-12-13 throughout):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git14-wave259-landing-1212.md` -> 39 (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git14-wave259-landing-1212.md --today 2026-12-13` ->
  `studies/git14-wave259-landing-1212.md: dated=10 oldest=2026-12-09
  reference=2026-12-13` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git14-wave259-landing-1212.md` -> 0
  commits before this write; brief CHECK and freshness both exit 2 on the
  absent file (red first, recorded above, 2026-12-13).
- Subject identity: `git show -s 6268c63e` -> committer
  2026-12-12T23:26:43-05:00 = 2026-12-13T04:26:43Z, parent `834b6c4f…`,
  1 file / +414; blobs at `6268c63e` and HEAD both
  `4579dd99883a55039772f9d9f86c4f88d6b5d717`; `git merge-base
  --is-ancestor 6268c63e HEAD` exit 0; `git log --all
  --grep=t_261213034216627b2f` -> 1 line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 157.96s (0:02:37)` (exit 0; this study adds
  one markdown file on 2026-12-13 and changes no code).
- git status: only this studies file added by this row; the harness's own
  uncommitted `opencode.json` rewrite (present since before this row's first
  edit on 2026-12-13) is never staged.

## READY

READY: branch `burst/t_2612130447179f6f88`; sha `9d82373946397c0ac16c5162b091bef8a9ba2bbf` —
the commit that first added this file alone (one file). A restatement commit
replaces the placeholder sha only, adding no dated line, so the counts stand.

CHECK output (measured 2026-12-13 this session): brief CHECK 39 >= 5
required; freshness exit 0 (`dated=10`, oldest 2026-12-09); full suite
`5093 passed, 4 skipped, 312 xfailed` (exit 0).
