# git19 wave259 landing audit: my fill23 row `t_26121303422396d9fa` SEEN+READY 03:55:34Z -> squash `bae33271` 04:25:36Z -> done 04:29:45Z — READY->done 2051 s as a point (1802 s to squash + 249 s flip lag), 24th of 25 ascending only because its READY is the cohort's 2nd earliest; cohort READY span 976 s in two bursts (15 fill23 seats median 2022 s, 10 fill22b seats median 1194 s, 420 s gap) against squash span 110 s and done span 73 s (span difference -37 s), so the pooled median 1764 s sits between clusters and ranks no seat; first-try-in-evidence; READY sha relayed for only 3 of 25 seats (git12, git20, git47), git19 relaying none

Slug: `studies/git19-wave259-landing-1212.md` · Study date: 2026-12-13 (fleet slug date; wall-clock freeze below) · Seat: git19
Audited row: `t_26121303422396d9fa` (SL-GOAL study git19-wave255-landing-1212 `[fill23]`; filed 2026-12-13T03:42:23Z by row-id decode; done 04:29:45Z per this fill25 brief); its payload is `studies/git19-wave255-landing-1212.md`. This row:
`t_2612130447248789dc` (SL-GOAL fill25, cycle259 replacement; filed
2026-12-13T04:47:24Z by row-id decode).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days before
the study date); method sources after 2024-12-13 (2 years); proven math flagged
any age and not counted.

## Stand-down (Done-when 0, measured before this write)

`test -e studies/git19-wave259-landing-1212.md` -> ABSENT; `git log --all --oneline
-- studies/git19-wave259-landing-1212.md` -> 0 lines; no `wave259` file for any seat
before this write. No other row landed this slug first: **no stand-down**, this file
is written. This brief is readable, so no BRIEF-MIRROR wait applies.

Brief CHECK red first (TDD): on the absent file,
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave259-landing-1212.md` ->
exit 2 (No such file), and `python3 tools/study_freshness_check.py
studies/git19-wave259-landing-1212.md --today 2026-12-13` -> exit 2. Both are
measured again on the final content below.

## Freeze times (each stated where used, never smoothed)

- Zeroing wave (tier B, this brief): the burst_lander swept READY rows
  `done_at` 04:29:42Z-04:30:55Z (73 s span, D) on 2026-12-13, zeroing the 25 seats
  below; leader probes 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z each read
  OPEN=0 for the identical zero-set (gap 131 s, D); scoped landed >=1229 (cycle259).
  The allocated seats' own done span is exactly the brief range (73 s, D) — unlike
  wave255, no range mismatch at this freeze.
- This row filed 2026-12-13T04:47:24Z (tier D, row-id decode), 1059 s after the
  audited flip (04:29:45Z, tier B) and 190 s after probe 2 (tier B).
- Repo freeze (tier M): HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`, committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z; wall-clock freeze
  2026-12-13T05:05:07Z (`date -u`, before the first edit to this file).
- Board freeze: the board is not in this clone and `notes_of` drops the note `at`
  (`burst/supervisor.py:102-106`), so hub seconds below are tier B (brief-relayed),
  never recomputed from the board.

Provenance key: **M** = measured in this clone this run (`git show`/`log`/
`rev-parse`/`date -u`); **B** = brief/hub-stated, not re-measurable in clone;
**D** = stdlib arithmetic on labelled inputs, recomputed this run; **P** =
quoted by a landed payload and re-resolved this run; **NIC** = not in this clone,
reported absent and never interpolated.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check; measured
this run, `tools/` holds only `study_freshness_check.py`, and the same gap is
ridden by this seat's wave247, wave251 and wave255 studies
(`studies/git19-wave255-landing-1212.md:54-58`). The study door is therefore
satisfied by this in-file note; the door test itself is not claimed to pass.

- **ASKS.** The brief's common audit for my own just-landed row
  `t_26121303422396d9fa`: the note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at; READY->LANDED
  latency; first-try or FIX-rounds; then >= 5 dated sources and a ranked fleet
  lesson (first = do first). Constraints: cite row ids + note timestamps, state
  freeze times, never invent numbers; only this one allocated file; sources dated
  60 d / 2 y / proven math any age, named.
- **BEST.** Best evidence in order: the landing squash that names the row id
  (`bae33271`, tier M), the 25-squash parent chain around it (tier M, measured
  parent-consecutive with no interleaved squash), the landed wave255 blob and its
  measured Check lines (tier M at squash == HEAD), the brief's relayed
  SEEN+READY/done seconds for all 25 seats (tier B), and the supervisor/land-gate
  code for what SEEN/READY/FIX mean (tier M-text). Claim, BURST, BRIEF-MIRROR
  legs and this seat's READY sha are relayed by no source, so those legs are
  graded NIC, never guessed.
- **DATA.** Subject filed 2026-12-13T03:42:23Z (D) -> SEEN+READY 03:55:34Z (B, no
  sha relayed) -> squash `bae33271…` 04:25:36Z (M) -> done 04:29:45Z (B); legs
  791 s / 1802 s / 249 s, READY->done 2051 s, filed->done 2842 s (all D on the
  labelled tiers). Wave259: 25 allocated squashes 04:25:33Z-04:27:23Z (M, span
  110 s, one chain, zero interleaved), 25 flips 04:29:42Z-04:30:55Z (B, span 73 s),
  READY seconds for all 25 seats (B) in two bursts — fill23 03:55:16Z-04:01:54Z
  (15 seats) and fill22b 04:08:54Z-04:11:32Z (10 seats), 420 s gap; pooled
  READY->done median 1764 s (D) sits between the burst medians 2022 s / 1194 s.
- **PLAN.** Stand-down measured; write this one file on the seat template
  (wave255 section order); evidence table per leg with tiers; wave259 table for
  the 25 allocated seats only; spans and burst split before seat lags;
  READY->LANDED point-valued where both seconds are relayed, with squash/flip
  decomposition; first-try as a bounded negative; >= 5 dated sources; ranked
  conclusion with criteria stated before scoring; run the brief CHECK, the
  freshness tool and the full suite, fill measured outputs in, commit only this
  file.
- **DONE-10/10.** (1) Stand-down measured red-first, no stand-down. (2) Evidence
  table covers claim -> SEEN -> READY -> LANDED with per-leg tiers and the full
  40-hex landed sha. (3) READY->LANDED point-valued (2051 s) with the
  1802 s + 249 s identity closing, wave spans, burst split and pooled-median trap
  quoted before any seat rank. (4) First-try stated as first-try-in-evidence with
  hub FIX history NIC. (5) >= 5 dated sources inside their classes, freshness
  exit 0. (6) Ranked conclusion, criteria first, first = do first, plus a first
  executable step. (7) Freeze times stated per clock (B/M/D never mixed
  silently). (8) Brief CHECK's own output recorded. (9) `git status` shows only
  this file added; the harness `opencode.json` rewrite never staged. (10) Full
  suite green, last line recorded; READY line carries branch/sha + CHECK output.

## Question

For row `t_26121303422396d9fa` (git19, SL-GOAL fill23, flipped 04:29:45Z): what is
the full claim -> SEEN -> READY -> LANDED chain with timestamps and the LANDED sha;
what are the READY->LANDED latency and the filing->done split; was the row
first-try or did it take FIX rounds; and what ranked fleet lesson follows?

Answer in its own terms: READY->done is a **point value 2051 s** (READY relayed at
03:55:34Z and done relayed at 04:29:45Z, both tier B on the hub clock: 1802 s
READY->squash, tier M squash 04:25:36Z, + 249 s squash->flip); only 27.8 % of the
row's 2842 s filing->done life elapsed before READY (791 s), against 63.8 % for
this seat's wave255 audited row — the wait moved to after READY. git19's 2051 s is
24th of 25 ascending pooled and 14th of 15 within its fill23 burst, but that is a
READY-order artefact, not seat speed: git19 holds the cohort's 2nd-earliest READY
second and the 2nd squash, done order follows squash order exactly, and its flip
lag 249 s is the joint-longest of a compressed 212-249 s range (span difference
73 - 110 = -37 s). The pooled median 1764 s is the trap of this wave: READYs form
two bursts 420 s apart, so no seat sits near the pooled median by merit.

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git19-wave255-landing-1212.md` at
  `bae33271` (tier M, read this run): its Check lines (`:352-364`) carry measured
  values (brief CHECK `32`, freshness `dated=10` oldest 2026-12-09 reference
  2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed`) and its READY stanza
  (`:369-375`) names commit-by-row-note, not a sha in the blob. This study tests
  whether that row then landed cleanly — it did, and its blob kept the measured
  checks (E5/E6).
- `studies/git19-wave255-landing-1212.md` ranked rules 1-2 (tier P): print the
  READY/squash/done spans and span difference on the brief, and relay READY at
  **and sha12** per seat. Wave259's brief still prints no spans, and relays a
  sha for exactly 3 of 25 seats (git12 `1fc2c0d5987f`, git20 `bebf41659158`,
  git47 `44840c12a075`) — rule 2 partially adopted a second successive brief,
  rule 1 still unadopted (both carried below, with the new burst-split form, not
  claimed done).
- `studies/git7-wave241-landing-1212.md` (fill20 predecessor, tier M-text): the
  wave form this 25-seat wave extends — evidence table, span-difference before
  lags, ranked conclusion with criteria first.
- `studies/git19-wave255-landing-1212.md:200-214` (tier P): the span difference
  (-137 s there) and the 145 s READY burst quoted before seat lags, with git19 on
  the median that wave; wave259 obeys the same order with its -37 s and two
  bursts below, and git19's pooled rank flips to 24th of 25 — same seat, same
  lander, opposite rank, purely from READY position.

## Evidence table — audited row `t_26121303422396d9fa` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-13 unless stamped) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity / filing | `t_26121303422396d9fa`, git19, SL-GOAL fill23; filed 03:42:23Z | D (+M squash subject) | the row and its filing second from the id and the commit that names it | the claim second (hub, NIC) |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no instant relayed by this brief or found in clone for this row; the brief template's claim legs are unpriced here | NIC | an honest negative: this row's pre-READY life (791 s, E8) cannot be split into claim/wait/work | any BURST class, mirror or pulse instant, or stall split |
| E3 | SEEN + READY at / by / sha | 03:55:34Z (at only; no sha relayed for git19 in the allocation line, no by-seat note text in clone); mechanism: seat posts `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | B (time) + NIC (sha/text) | SEEN then READY were posted on green at that second | the READY sha or the builder tip's bytes (NIC); note `at` is dropped by `notes_of` (`burst/supervisor.py:102-106`) |
| E4 | Landed squash | `bae33271b8a6573f05e9c46a13e4086ad108f5b9`, parent `c4d3a9161f975a376b183893cc98ceadffb670ad` (git27), child `25ec8af073b4…` (git47), committer 2026-12-12T23:25:36-05:00 = 04:25:36Z, 1 file / +388 -0 (`studies/git19-wave255-landing-1212.md`), subject `SL-GOAL study git19-wave255-landing-1212 [fill23] (burst agent git19, row t_26121303422396d9fa)` | M | the landing identity, its second, and the row-id pairing | the builder tip bytes behind the relayed READY (NIC, E3) |
| E5 | Squash equivalence | blob `b73ff10638abcf4421c02dc5515fe4390932a2da` at `bae33271` == blob at HEAD for the wave255 file; `git merge-base --is-ancestor bae33271 HEAD` exit 0 | M | the lander squashed exactly the landed bytes; nothing changed after landing | equality against the pre-squash builder bytes (NIC) |
| E6 | Payload check-state | the landed blob's Check lines carry measured values (brief CHECK `32`, freshness `dated=10` at reference 2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed` at its `:352-364`); it is not a `PENDING` placeholder | M | this row followed the measured-checks prescription: outputs inside the pushed tip | whether the seat's branch pytest recorded identical numbers (SEEN note text NIC) |
| E7 | LANDED note / done_at | 04:29:45Z; the note's own sha is hub-side | B (this brief) | the flip second on the hub clock; squash->flip lag 249 s (D on M+B) | the LANDED note text/sha in clone (NIC) |
| E8 | Latencies | filed->READY 791 s (27.8 % of filed->done); READY->squash 1802 s; squash->flip 249 s; READY->done 2051 s; filed->done 2842 s (47 m 22 s) | D on B+M | every leg is a point value on named clocks; 1802 + 249 = 2051 closes exactly | the split of the 791 s pre-READY leg (E2, NIC) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names this row (`git log --all --grep=t_26121303422396d9fa` = 1, `bae33271`); this brief relays no FIX and no BURST for git19; the land gate holds unless the newest READY has SEEN before it and no FIX after it (`superleader/land_gate.py:110-119`) | M + B | first-try-in-evidence: a bounded negative for a FIX round after READY | a hub FIX note with no git trace (NIC); a FIX-after-READY would need a new READY, and none is evidenced |
| E10 | This row's own chain | fill25 row `t_2612130447248789dc` filed 04:47:24Z (D), 1059 s after the audited flip and 190 s after probe 2 (B); worktree branch `burst/t_2612130447248789dc` at HEAD `aa0879d1…` (M) | D + B + M | the replacement lag for the handoff | this row's future landing (not at this freeze) |

## Wave259 position — the 25 allocated seats, one parent chain, two READY bursts

Tier M squash stamps from this clone (converted from `-05:00`), tier B `done_at`
and READY seconds from this brief (READY relayed for all 25 seats here, and a
READY sha12 relayed for git12 `1fc2c0d5987f`, git20 `bebf41659158` and git47
`44840c12a075` only), tier D filed seconds from row-id digits. Lags are D on
those labelled inputs. The 25 allocated squashes form one parent chain
04:25:33Z-04:27:23Z with **zero** interleaved non-allocated squash (M, measured:
every squash's parent is the previous allocated squash). These 25 are the
allocated zeroed seats, not a claimed complete wave census.

| Pos (squash order) | Seat | Row | Squash (M) | Squash UTC | READY (B) | done_at (B) | Flip lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git27 | `t_261213034226c65250` | `c4d3a9161f97` | 04:25:33Z | 03:55:16Z | 04:29:42Z | 249 | 2066 |
| 2 | git19 | `t_26121303422396d9fa` | `bae33271b8a6` | 04:25:36Z | 03:55:34Z | 04:29:45Z | 249 | 2051 |
| 3 | git47 | `t_26121303424232a7ee` | `25ec8af073b4` | 04:25:39Z | 03:55:39Z | 04:29:48Z | 249 | 2049 |
| 4 | git32 | `t_26121303422955e897` | `38e1ddd1b392` | 04:25:45Z | 03:55:51Z | 04:29:52Z | 247 | 2041 |
| 5 | git12 | `t_261213034212d6f402` | `9ba8085b3d44` | 04:25:53Z | 03:56:04Z | 04:30:00Z | 247 | 2036 |
| 6 | git20 | `t_261213034224f58c3b` | `9bf31d6e7d4b` | 04:26:01Z | 03:56:19Z | 04:30:07Z | 246 | 2028 |
| 7 | git46 | `t_2612130342410a8577` | `19888981ebb6` | 04:26:05Z | 03:56:28Z | 04:30:11Z | 246 | 2023 |
| 8 | git33 | `t_2612130342317024d2` | `ad849b2cbcf1` | 04:26:14Z | 03:56:32Z | 04:30:14Z | 240 | 2022 |
| 9 | git38 | `t_2612130342344027c1` | `4bbdce56c048` | 04:26:20Z | 03:56:37Z | 04:30:16Z | 236 | 2019 |
| 10 | git35 | `t_261213034232478df8` | `1b0c9e2cd49d` | 04:26:22Z | 03:57:05Z | 04:30:19Z | 237 | 1994 |
| 11 | git40 | `t_2612130342360618f8` | `9cc539462a82` | 04:26:24Z | 03:57:49Z | 04:30:21Z | 237 | 1952 |
| 12 | git15 | `t_2612130342182daab9` | `d2c9db86bdaa` | 04:26:27Z | 03:59:46Z | 04:30:23Z | 236 | 1837 |
| 13 | git13 | `t_261213034215d90125` | `544e2e410e34` | 04:26:31Z | 04:01:01Z | 04:30:25Z | 234 | 1764 |
| 14 | git45 | `t_261213034239e2e9e1` | `834b6c4f3ffa` | 04:26:35Z | 04:01:50Z | 04:30:28Z | 233 | 1718 |
| 15 | git14 | `t_261213034216627b2f` | `6268c63eaf42` | 04:26:43Z | 04:01:54Z | 04:30:31Z | 228 | 1717 |
| 16 | git44 | `t_261213035728cc0bf1` | `fa3c44acd70b` | 04:26:52Z | 04:08:54Z | 04:30:33Z | 221 | 1299 |
| 17 | git11 | `t_26121303565971f03b` | `66df4831c529` | 04:26:56Z | 04:10:14Z | 04:30:35Z | 219 | 1221 |
| 18 | git36 | `t_2612130357194f5aeb` | `bf40ec7aad70` | 04:27:02Z | 04:09:38Z | 04:30:38Z | 216 | 1260 |
| 19 | git18 | `t_261213035701651619` | `050ff9d4fe0e` | 04:27:06Z | 04:10:14Z | 04:30:40Z | 214 | 1226 |
| 20 | git22 | `t_261213035704648598` | `2b8bdf02d5ea` | 04:27:09Z | 04:10:49Z | 04:30:42Z | 213 | 1193 |
| 21 | git49 | `t_261213035731573867` | `5b6183cabcf2` | 04:27:11Z | 04:10:52Z | 04:30:45Z | 214 | 1193 |
| 22 | git41 | `t_261213035725c49fa1` | `e41088853e46` | 04:27:13Z | 04:10:52Z | 04:30:47Z | 214 | 1195 |
| 23 | git21 | `t_261213035702cce378` | `758ab5524925` | 04:27:16Z | 04:11:20Z | 04:30:49Z | 213 | 1169 |
| 24 | git31 | `t_261213035716bda0c1` | `eb18fdcac795` | 04:27:18Z | 04:11:24Z | 04:30:51Z | 213 | 1167 |
| 25 | git39 | `t_26121303572356c79e` | `d1136446fb94` | 04:27:23Z | 04:11:32Z | 04:30:55Z | 212 | 1163 |

Derived wave numbers (D on the labelled tiers, quoted before any seat lag):
squash span 110 s, allocated flip span 73 s, span difference 73 - 110 = **-37 s**;
flip lags fall 249 s -> 212 s in squash order (range 37 s, exactly the span
difference magnitude); READY span 976 s (03:55:16Z-04:11:32Z) split by a 420 s
empty gap into the fill23 burst (15 seats, 03:55:16Z-04:01:54Z, span 398 s) and
the fill22b burst (10 seats, 04:08:54Z-04:11:32Z, span 158 s). READY->done:
fill23 median 2022 s (range 1717-2066 s), fill22b median 1194 s (range
1163-1299 s), pooled median 1764 s (identical to git13's value, the last fill23
seat before the gap) and pooled mean 1656.1 s (D). git19 is 2nd squash, flip lag
249 s (joint longest, tied git27/git47), READY->done 2051 s — 24th of 25 ascending
pooled, 14th of 15 within fill23 — a READY-position artefact (2nd-earliest READY),
not a lander-speed verdict on the seat (contrast wave255, where git19 ranked
exactly on the median at 1219 s: same seat, opposite tail, same artefact family).

## Findings

- **F1 (5) Pooled median over two bursts ranks nobody.** The 420 s READY gap splits
  the wave into clusters 828 s apart at the medians (2022 s vs 1194 s); the pooled
  median 1764 s falls in the empty gap's edge (git13) and describes no cluster.
  Quote burst medians, never only the pooled one. New in this wave vs wave255's
  single burst.
- **F2 (5) Span difference first, still unadopted.** The -37 s span difference
  (squash 110 s -> flip 73 s) explains the 249 s -> 212 s flip-lag fall; done order
  equals squash order for all 25 seats, so READY->done order is READY order
  reversed. Same form as wave255's -137 s and wave251's -41 s. The wave247 study
  ranked printing these spans on the fill brief first; wave251, wave255 and
  wave259 briefs all omit them, so the lesson is carried, not closed.
- **F3 (4) Pre-READY share inverted.** 27.8 % of git19's life was pre-READY
  (791 of 2842 s) vs 63.8 % for this seat's wave255 audited row; the split of that
  leg is NIC (E2), so the share is reported whole and never allocated to
  claim/wait/work. The wait moved after READY (1802 s to squash).
- **F4 (3) Missing READY sha x22, second partial adoption.** The allocation line
  relays SEEN+READY seconds for all 25 seats and a sha12 for git12, git20 and
  git47 only; git19 relays none. Consequence: builder-tip identity grade is NIC
  for 22 of 25 seats (E3); the squash subject + blob is the only identity anchor.
  Wave247 ranked relaying sha12 second; 3 of 25 is progress, not adoption.
- **F5 (3) First-try-in-evidence.** One squash names the row, no FIX relayed
  (E9); bounded negative over git + brief, hub FIX history NIC by construction.
  All 25 allocated rows show exactly 1 naming commit each (M, measured).
- **F6 (3) Measured checks travelled.** The payload's own Check lines are
  measured values at squash == HEAD (E5/E6); this wave's audits should keep
  quoting that blob state, not the hub SEEN text (NIC).
- **F7 (2) Zero interleaved squashes, exact range.** Exactly 0 non-allocated
  squashes sit inside the 25-chain (M, parent-checked per seat) — against
  wave255's 1 — and the brief intro's sweep range (04:29:42Z-04:30:55Z) equals
  the allocated flip span exactly (73 s), closing wave255's 7 s mismatch.

## Ranked conclusion (first = do first)

Criteria stated before scoring, each 1-5: **T** = truthfulness (no NIC cell filled,
no order artefact or pooled-over-bursts statistic scored as a seat verdict);
**M** = measurability next wave (a checker can re-run it on the next fill brief);
**C** = cost (lines/steps to adopt on the brief template or the audit). Total /15,
ties broken toward T.

| Rank | Rule / lesson | T | M | C | Total |
|---|---|---|---|---|---|
| 1 | Print READY span (with burst split when a gap >300 s exists), squash span, flip span and span difference on every fill brief's wave table before any seat lag or rank (F1/F2) | 5 | 5 | 4 | 14 |
| 2 | Relay READY at **and sha12** per allocated seat in the allocation line; a missing sha grades that seat's builder-tip leg NIC (F4) | 5 | 4 | 5 | 14 |
| 3 | Score seats in a compressed or bimodal wave on flip lag (212-249 s here) and pre-READY share, never on pooled READY->done rank (F1/F3) | 5 | 4 | 4 | 13 |
| 4 | Quote READY->done medians per READY burst, pooled median only as a labelled extra (fill23 2022 s, fill22b 1194 s, pooled 1764 s) (F1) | 4 | 4 | 5 | 13 |
| 5 | Keep the bounded-negative first-try form (1-commit grep + no relayed FIX, hub history named NIC) (F5) | 4 | 4 | 4 | 12 |

Ranks 1-2 tie on total and on T; rank 1 goes to the rule first charged in
this seat's chain and now unadopted on four successive briefs (wave247
ranked it, wave251/wave255/wave259 all omit the spans). Rank 2's partial
adoption (3 of 25 shas this brief, vs 2 of 23 last brief) proves the
allocation line can carry a sha12, so its cost objection is spent.

**Winner:** rule 1, unchanged from wave247/wave251/wave255 and still unadopted —
now with a sharper reason: this wave's pooled median (1764 s) is not merely a
queue artefact but a between-bursts value that no cluster has. It costs one line
on the brief template, its inputs are already relayed (READY seconds, done_at)
or git-measurable (squash stamps), and it prevents calling git19 (2051 s, 24th of
25) a slow seat when its READY second is simply the cohort's 2nd earliest and
its flip lag is joint-longest only because it squashed 2nd.

**First executable step:** on the next fill brief, add under the allocation table
`spans (s): READY .. (bursts .. / .., gap ..), squash .., done .., span-diff (done-squash) ..`
computed by the leader from the relayed seconds and the squash chain, red-first:
a wave table whose span difference or burst split is absent fails the audit's
DONE-10/10 item 3. Relay the READY sha12 for every seat in the same line
(rule 2) — the template edit is one line either way, and wave259's three relayed
shas show the field already exists.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-9,30`, reference 2026-12-13)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill25 brief (cycle259 replacements) | 2026-12-13 | row `t_2612130447248789dc` brief | data (0 d) | 25 `done_at` stamps, SEEN+READY seconds for 25 seats, READY shas for git12/git20/git47, probes 04:42:03Z/04:44:14Z OPEN=0, scoped landed >=1229; E3/E7, wave table |
| S2 | Wave259 squash chain replay | 2026-12-13 | `c4d3a916` (git27) -> `bae33271` (git19, full `bae33271b8a6573f05e9c46a13e4086ad108f5b9`) -> `d1136446` (git39), 25 allocated, 0 interleaved | tool (60 d) | E4/E5, squash stamps 04:25:33Z-04:27:23Z, blob `b73ff106…` equality, parent chain |
| S3 | The audited payload (this seat's wave255 study) | 2026-12-13 | `studies/git19-wave255-landing-1212.md` at `bae33271`: Check lines `:352-364`, READY stanza `:369-375` | tool (60 d) | E4/E6: measured checks in the landed blob; ranked rules 1-2 status (F2/F4) |
| S4 | Predecessor fill20 wave241 audit (same method) | 2026-12-13 | `studies/git7-wave241-landing-1212.md` at `42b4661f` (committer 2026-12-12T20:41:15-05:00 = 2026-12-13T01:41:15Z) | tool (60 d) | section order, span-before-lag form, ranked-criteria pattern |
| S5 | Supervisor SEEN/READY writers and notes handling | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY), last touch `d5cdeba7` | method (2 y) | E3/E9 mechanisms |
| S6 | Land gate decision rule | 2026-12-09 | `superleader/land_gate.py:110-119` `decide()`: newest READY, SEEN before it, no FIX after it | tool (60 d) | E9/F5 first-try grading |
| S7 | Study freshness checker (thresholds + output format) | 2026-12-10 | `tools/study_freshness_check.py:4-9,30` (commit `1a4a4c6c`) | tool (60 d) | age classes; CHECK lines below |
| S8 | Row-id filing decode (bounded definition) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC) | method (2 y) | E1/E10 filing seconds |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven math (flagged, any age,
not counted): interval subtraction on one named clock; leg-share = leg / age;
span difference = flip span minus squash span; median/range of labelled lags
per burst and pooled; the 1802 + 249 = 2051 identity; row-id decode by fixed
field offsets; a >300 s READY gap splitting bursts (420 s gap measured here).

## Risks and open questions

- Claim/BURST/BRIEF-MIRROR/AGENT-PULSE instants for the audited row are NIC (E2):
  if hub notes were ever exported into the clone, the 791 s pre-READY leg would
  split and F3 would sharpen; until then no split is written.
- READY shas for 22 of 25 seats are NIC (F4): builder-tip identity rests on the
  squash subject + blob equality (E4/E5) only.
- First-try (E9/F5) is a bounded negative over git + this brief; a hub FIX note
  with no git trace would overturn it and is NIC by construction
  (`notes_of` drops `at`, `burst/supervisor.py:102-106`).
- Ranked rules 1-2 from wave247/wave251/wave255 remain unadopted in this brief
  except rule 2's 3-of-25 partial relay (F2/F4); if the template is edited, this
  study's wave table is the before-state.
- The kit's FIRST-GO check tool (`tools/test_study_door.py`) does not exist in
  this checkout (measured: `ls tools/` shows only `study_freshness_check.py`);
  this row rides the in-file STUDY note above, the same ride as the seat's
  wave247, wave251 and wave255 precedents.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- READY remainder pending lander at last scan: git23,24,25,26,28,30,34,43,48
  plus git37 (SEEN 04:29:14Z per brief) — context only; this study touches none
  of them.
- BURST rows claimed/todo on the 404-mirror (fill22b/fill7e briefs per brief):
  this brief is readable, so no BRIEF-MIRROR wait was taken.
- Scoped landed >=1229 (cycle259) — context only; this study adds no count.

## FILES

`studies/git19-wave259-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the final
content of this file in this clone:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave259-landing-1212.md` -> `32` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave259-landing-1212.md --today 2026-12-13` ->
  `studies/git19-wave259-landing-1212.md: dated=11 oldest=2026-12-09
  reference=2026-12-13` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git19-wave259-landing-1212.md` -> 0 commits before this write; brief CHECK and freshness both exit 2 on the absent file (red first, recorded above).
- Subject identity: `git show -s bae33271` -> committer 2026-12-12T23:25:36-05:00 =
  04:25:36Z, parent `c4d3a9161f97`, 1 file / +388; blobs at `bae33271` and HEAD both
  `b73ff10638abcf4421c02dc5515fe4390932a2da`; `git merge-base --is-ancestor
  bae33271 HEAD` exit 0; `git log --all --grep=t_26121303422396d9fa` -> 1 line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  119.31s (0:01:59)` (exit 0; this study adds one markdown file and changes no code).
- git status: only this studies file added by this row; the harness's own
  uncommitted `opencode.json` rewrite is never staged (tracked file, modified
  before this row's first edit).

## READY line

READY burst/t_2612130447248789dc — branch `burst/t_2612130447248789dc`; the commit
that adds this file's complete content is named in the row note with this READY
(the supervisor posts `READY burst/t_2612130447248789dc <sha12>`,
`burst/supervisor.py:538`). The CHECK outputs above go on the row note with the
READY, per Done-when 3, and the suite pass count travels on the closing RESULT line.

## Row handoff note (for row `t_2612130447248789dc`)

- ASKS -> BEST -> DATA -> PLAN in one line: audit the fill23 wave259 git19 landing
  from git and the byte-stable landed blob (hub NIC by construction), publish
  READY->done as a 2051 s point (1802 s + 249 s flip) on relayed seconds, quote
  the -37 s span difference, the 976 s READY span and its two bursts (420 s gap,
  medians 2022 s / 1194 s vs pooled 1764 s) before any seat rank, name the 22
  missing READY shas, and land one file with measured checks.
- First executable step (ranked rule 1): print READY/squash/done spans, span
  difference and burst split on the next fill brief under the allocation table;
  relay READY sha12 for every seat in the same line (rule 2).
- Only file changed by this row: `studies/git19-wave259-landing-1212.md` (new).
