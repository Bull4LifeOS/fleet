# git19 wave247 landing audit: my fill5e row `t_26121300111838e186` SEEN+READY 01:26:20Z -> squash `5622eac` 01:40:41Z -> done 01:44:30Z — READY->done 1090 s as a point (861 s to squash + 229 s flip lag), 51 s above the 1039 s wave median (rank 17 of 21 ascending, an artefact of READY order: the 198 s READY span compresses into a 61 s done span while the 89 s squash span sits between them, span difference -28 s), filed->done 5592 s with 80.5 % before READY; first-try-in-evidence; no READY sha relayed for any of the 21 allocated seats

Slug: `studies/git19-wave247-landing-1212.md` · Study date: 2026-12-13 (fleet slug date; wall-clock freeze below) · Seat: git19
Audited row: `t_26121300111838e186` (SL-GOAL study git19-wave239-landing-1212 `[fill5e]`;
filed 2026-12-13T00:11:18Z by row-id decode; done 01:44:30Z per this fill21 brief);
its payload is `studies/git19-wave239-landing-1212.md`. This row:
`t_26121301520055bc3e` (SL-GOAL fill21, cycle247 replacement; filed
2026-12-13T01:52:00Z by row-id decode).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days before
the study date); method sources after 2024-12-13 (2 years); proven math flagged
any age and not counted.

## Stand-down (Done-when 0, measured before this write)

`test -e studies/git19-wave247-landing-1212.md` -> ABSENT; `git log --all --oneline
-- studies/git19-wave247-landing-1212.md` -> 0 lines; `ls studies/ | grep wave247`
-> no hit before this write. No other row landed this slug first: **no stand-down**,
this file is written. This brief is readable, so no BRIEF-MIRROR wait applies.

Brief CHECK red first (TDD): on the absent file,
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave247-landing-1212.md` ->
exit 2 (No such file), and `python3 tools/study_freshness_check.py
studies/git19-wave247-landing-1212.md --today 2026-12-13` -> exit 2. Both are
measured in the Check lines section on the final content below.

## Freeze times (each stated where used, never smoothed)

- Zeroing wave (tier B, this brief): the burst_lander swept READY rows
  `done_at` 01:44:18Z-01:45:19Z (61 s span, D) on 2026-12-13, zeroing the 21
  allocated seats; leader probes 2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z
  each read OPEN=0 for the identical zero-set (gap 169 s, D); scoped landed
  >=1074 (cycle247).
- This row filed 2026-12-13T01:52:00Z (tier D, row-id decode), 450 s after the
  audited row's flip (01:44:30Z, tier B) and 185 s after probe 2 (tier B).
- Repo freeze (tier M): HEAD `325df5331888150e7be391e2b932b7100c932c67`, committer
  2026-12-12T21:01:05-05:00 = 2026-12-13T02:01:05Z; wall-clock freeze
  2026-12-13T02:04:29Z (`date -u`, before the first edit to this file; re-read
  2026-12-13T02:05:16Z).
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
ridden by this seat's wave239 study (`studies/git19-wave239-landing-1212.md:52-57`).
The study door is therefore satisfied by this in-file note; the door test itself
is not claimed to pass.

- **ASKS.** The brief's common audit for my own just-landed row
  `t_26121300111838e186`: the note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at; READY->LANDED
  latency; first-try or FIX-rounds; then >= 5 dated sources and a ranked fleet
  lesson (first = do first). Constraints: cite row ids + note timestamps, state
  freeze times, never invent numbers; only this one allocated file; sources dated
  60 d / 2 y / proven math any age, named.
- **BEST.** Best evidence in order: the landing squash that names the row id
  (`5622eac`, tier M), the 21-squash parent chain around it (tier M), the landed
  wave239 blob and its measured Check lines (tier M at squash == HEAD), the brief's
  relayed SEEN+READY/done seconds for all 21 seats (tier B), and the
  supervisor/land-gate code for what SEEN/READY/FIX mean (tier M-text). Claim,
  BURST, BRIEF-MIRROR and READY-sha legs are relayed by no source, so those legs
  are graded NIC, never guessed.
- **DATA.** Subject filed 2026-12-13T00:11:18Z (D) -> SEEN+READY 01:26:20Z (B, no
  sha relayed) -> squash `5622eac…` 01:40:41Z (M) -> done 01:44:30Z (B); legs
  4502 s / 861 s / 229 s, READY->done 1090 s, filed->done 5592 s (all D on the
  labelled tiers). Wave247: 21 allocated squashes 01:40:27Z-01:41:56Z (M, span
  89 s), 21 flips 01:44:18Z-01:45:19Z (B, span 61 s), READY seconds 01:25:34Z-
  01:28:52Z (B, span 198 s); latencies 987-1124 s, median 1039 s (D).
- **PLAN.** Stand-down measured; write this one file on the seat template
  (wave239 section order); evidence table per leg with tiers; wave247 table for
  the 21 allocated seats only; READY->done as a point only where both seconds are
  relayed (all 21 here, tier B) with the squash/flip decomposition per seat;
  first-try as a bounded negative; >= 5 dated sources; ranked conclusion with
  criteria stated before scoring; run the brief CHECK, the freshness tool and the
  full suite, fill measured outputs in, commit only this file.
- **DONE-10/10.** (1) Stand-down measured red-first, no stand-down. (2) Evidence
  table covers claim -> SEEN -> READY -> LANDED with per-leg tiers and the full
  40-hex landed sha. (3) READY->LANDED point-valued (1090 s) with the 861 s + 229 s
  identity closing, and the wave median/rank quoted with the span explanation.
  (4) First-try stated as first-try-in-evidence with hub FIX history NIC.
  (5) >= 5 dated sources inside their classes, freshness exit 0. (6) Ranked
  conclusion, criteria first, first = do first, plus a first executable step.
  (7) Freeze times stated per clock (B/M/D never mixed silently). (8) Brief CHECK's
  own output recorded. (9) `git status` shows only this file added; the harness
  `opencode.json` rewrite never staged. (10) Full suite green, last line recorded;
  READY line carries branch/sha + CHECK output.

## Question

For row `t_26121300111838e186` (git19, SL-GOAL fill5e, flipped 01:44:30Z): what is
the full claim -> SEEN -> READY -> LANDED chain with timestamps and the LANDED sha;
what are the READY->LANDED latency and the filing->done split; was the row
first-try or did it take FIX rounds; and what ranked fleet lesson follows?

Answer in its own terms: READY->done is a **point value 1090 s** (READY relayed at
01:26:20Z and done relayed at 01:44:30Z, both tier B on the hub clock: 861 s
READY->squash, tier M squash 01:40:41Z, + 229 s squash->flip); 80.5 % of the row's
5592 s filing->done life elapsed before READY; git19's 1090 s sits 51 s above the
wave median 1039 s because its READY second is early in a 198 s READY span that
compresses to a 61 s flip span — the earliest READY seat (git22, 01:25:34Z) carries
the longest latency (1124 s) and the latest READY seats the shortest (git30 987 s),
so seat-by-seat latency rank in this wave is READY-order, not lander speed; and
there is no FIX round in evidence — one squash names the row, no FIX is relayed
for it in the brief.

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git19-wave239-landing-1212.md` at
  `5622eac` (tier M, read this run): its Check lines (`:320-332`) carry measured
  values (brief CHECK `40`, freshness `dated=12`, suite `5093 passed, 4 skipped,
  312 xfailed`) and its READY stanza (`:337-343`) names commit-by-row-note, not a
  sha in the blob. This study tests whether that row then landed cleanly — it did,
  and its blob kept the measured checks (E5/E6).
- `studies/git7-wave241-landing-1212.md` (fill20 predecessor, tier M-text): the
  20-seat wave form this 21-seat wave extends — evidence table, span-difference
  before lags, ranked conclusion with adoption re-check (`:206-237`).
- `studies/git44-wave244-landing-1212.md` (tier M-text): latest prior single-seat
  form at HEAD `828c859` (committer 2026-12-12T20:57:32-05:00 = 2026-12-13T01:57:32Z);
  its stand-down pattern (`:9-13`) is the one measured above.
- `studies/git19-wave239-landing-1212.md` F1/F2 (tier P): quote the span difference
  before any lag, and never fill a NIC READY cell. Wave247 obeys both: every
  allocated seat's READY second is relayed here (unlike wave239's 2 of 5), and the
  span difference (-28 s) is quoted before the seat lags below.

## Evidence table — audited row `t_26121300111838e186` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-13 unless stamped) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity / filing | `t_26121300111838e186`, git19, SL-GOAL fill5e; filed 00:11:18Z | D (+M squash subject) | the row and its filing second from the id and the commit that names it | the claim second (hub, NIC) |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no instant relayed by this brief or found in clone for this row; the brief template's claim legs are unpriced here | NIC | an honest negative: this row's pre-READY life (4502 s, E8) cannot be split into claim/wait/work | any BURST class, mirror or pulse instant, or stall split |
| E3 | SEEN + READY at / by / sha | 01:26:20Z (at only; no sha relayed in the allocation line, no by-seat note text in clone); mechanism: seat posts `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | B (time) + NIC (sha/text) | SEEN then READY were posted on green at that second | the READY sha or the builder tip's bytes (NIC); note `at` is dropped by `notes_of` (`burst/supervisor.py:102-106`) |
| E4 | Landed squash | `5622eac94499e02bc37c78451d498673da47f2b1`, parent `a1eed100e6181b89b687e4a0de591f770e0bd784` (git13), child `761ab4075f7b…` (git16), committer 2026-12-12T20:40:41-05:00 = 01:40:41Z, 1 file / +355 -0 (`studies/git19-wave239-landing-1212.md`), subject `SL-GOAL study git19-wave239-landing-1212 [fill5e] (burst agent git19, row t_26121300111838e186)` | M | the landing identity, its second, and the row-id pairing | the builder tip bytes behind the relayed READY (NIC, E3) |
| E5 | Squash equivalence | blob `eb38f0bb165a26a52282b2a09ebf25a1614c9839` at `5622eac` == blob at HEAD for the wave239 file; `git merge-base --is-ancestor 5622eac HEAD` exit 0 | M | the lander squashed exactly the landed bytes; nothing changed after landing | equality against the pre-squash builder bytes (NIC) |
| E6 | Payload check-state | the landed blob's Check lines carry measured values (brief CHECK `40`, freshness `dated=12` at reference 2026-12-12, suite `5093 passed, 4 skipped, 312 xfailed` at its `:320-332`); it is not a `PENDING` placeholder | M | this row followed the measured-checks prescription: outputs inside the pushed tip | whether the seat's branch pytest recorded identical numbers (SEEN note text NIC) |
| E7 | LANDED note / done_at | 01:44:30Z; the note's own sha is hub-side | B (this brief) | the flip second on the hub clock; squash->flip lag 229 s (D on M+B) | the LANDED note text/sha in clone (NIC) |
| E8 | Latencies | filed->READY 4502 s (80.5 % of filed->done); READY->squash 861 s; squash->flip 229 s; READY->done 1090 s; filed->done 5592 s (1 h 33 m 12 s) | D on B+M | every leg is a point value on named clocks; 861 + 229 = 1090 closes exactly | the split of the 4502 s pre-READY leg (E2, NIC) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names this row (`git log --all --grep=t_26121300111838e186` = 1, `5622eac`); this brief relays no FIX and no BURST for git19; the land gate holds unless the newest READY has SEEN before it and no FIX after it (`superleader/land_gate.py:110-119`) | M + B | first-try-in-evidence: a bounded negative for a FIX round after READY | a hub FIX note with no git trace (NIC); a FIX-after-READY would need a new READY, and none is evidenced |
| E10 | This row's own chain | fill21 row `t_26121301520055bc3e` filed 01:52:00Z (D), 450 s after the audited flip and 185 s after probe 2 (B); worktree branch `burst/t_26121301520055bc3e` at HEAD `325df533…` (M) | D + B + M | the replacement lag for the handoff | this row's future landing (not at this freeze) |

## Wave247 position — the 21 allocated seats, one parent chain

Tier M squash stamps from this clone (converted from `-05:00`), tier B `done_at`
and READY seconds from this brief (READY relayed for all 21 seats here, but no
READY sha for any seat), tier D filed seconds from row-id digits. Lags are D on
those labelled inputs. The 21 allocated squashes form one parent-consecutive chain
01:40:27Z-01:41:56Z with two interleaved non-allocated squashes inside it
(`42b4661f…` git7 fill20 at 01:41:15Z between git33 and git49; `d382ce4a…` git3 at
01:41:33Z between git23 and git26, tier M). These 21 are the allocated zeroed
seats, not a claimed complete wave census.

| Pos (squash order) | Seat | Row id | Squash (M) | Squash UTC | READY (B) | done_at (B) | Flip lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git22 | `t_2612122146370a83b4` | `2b88b83cef95` | 01:40:27Z | 01:25:34Z | 01:44:18Z | 231 | 1124 |
| 2 | git20 | `t_261212235745d21a53` | `fae06468a154` | 01:40:30Z | 01:26:09Z | 01:44:20Z | 230 | 1091 |
| 3 | git9 | `t_261213003930057640` | `ba3552b2965d` | 01:40:34Z | 01:26:09Z | 01:44:23Z | 229 | 1094 |
| 4 | git13 | `t_261212235743088fc9` | `a1eed100e618` | 01:40:37Z | 01:26:15Z | 01:44:27Z | 230 | 1092 |
| 5 | git19 | `t_26121300111838e186` | `5622eac94499` | 01:40:41Z | 01:26:20Z | 01:44:30Z | 229 | 1090 |
| 6 | git16 | `t_261213001116192723` | `761ab4075f7b` | 01:40:45Z | 01:26:42Z | 01:44:33Z | 228 | 1071 |
| 7 | git10 | `t_26121300393228bbc6` | `a993d773844b` | 01:40:50Z | 01:26:56Z | 01:44:37Z | 227 | 1061 |
| 8 | git42 | `t_261213004956b676e5` | `dc35370de511` | 01:40:53Z | 01:27:10Z | 01:44:39Z | 226 | 1049 |
| 9 | git35 | `t_261213003943df16f5` | `7dc4fb28dbf4` | 01:40:58Z | 01:27:22Z | 01:44:41Z | 223 | 1039 |
| 10 | git11 | `t_2612122357424be8e4` | `b57f3b39c150` | 01:41:02Z | 01:27:24Z | 01:44:44Z | 222 | 1040 |
| 11 | git8 | `t_2612130039291396cb` | `6010161e6955` | 01:41:06Z | 01:27:25Z | 01:44:47Z | 221 | 1042 |
| 12 | git14 | `t_261213001115682ef7` | `6cb6a9e97d3d` | 01:41:10Z | 01:27:41Z | 01:44:50Z | 220 | 1029 |
| 13 | git33 | `t_261213003940f65e71` | `357ccf07eeb0` | 01:41:12Z | 01:27:46Z | 01:44:53Z | 221 | 1027 |
| 14 | git49 | `t_261213003955330de6` | `809ec0ec2032` | 01:41:18Z | 01:27:56Z | 01:44:58Z | 220 | 1022 |
| 15 | git15 | `t_261213004955492a39` | `18dd16a3815c` | 01:41:24Z | 01:28:04Z | 01:45:02Z | 218 | 1018 |
| 16 | git23 | `t_2612130039351fe81a` | `9659ca4fbc18` | 01:41:29Z | 01:28:11Z | 01:45:04Z | 215 | 1013 |
| 17 | git26 | `t_2612122233167236fb` | `d2cbc61d23d2` | 01:41:39Z | 01:28:15Z | 01:45:08Z | 209 | 1013 |
| 18 | git17 | `t_261213003934b476a8` | `2fe50d1a99f1` | 01:41:45Z | 01:28:33Z | 01:45:11Z | 206 | 998 |
| 19 | git12 | `t_26121300111375914d` | `c9e44afd84b1` | 01:41:48Z | 01:28:45Z | 01:45:14Z | 206 | 989 |
| 20 | git24 | `t_261212223314d00357` | `a00f75a8dc5a` | 01:41:52Z | 01:28:47Z | 01:45:16Z | 204 | 989 |
| 21 | git30 | `t_2612122219358f9217` | `755639af1160` | 01:41:56Z | 01:28:52Z | 01:45:19Z | 203 | 987 |

Derived wave numbers (D on the labelled tiers, quoted before any seat lag):
squash span 89 s, flip span 61 s, span difference 61 - 89 = **-28 s**; flip lags
fall 231 s -> 203 s almost monotonically in squash order (one +1 s step at git13,
one at git33); READY span 198 s compresses through the squash span into the flip
span, so READY->done falls as READY gets later (earliest READY git22 longest at
1124 s; git30 shortest at 987 s). Latency median 1039 s, mean 1041.8 s, range
987-1124 s (D, n=21). git19 is 5th squash, flip lag 229 s (4th joint-highest
behind 231/230/230), READY->done 1090 s = median +51 s, rank 17 of 21 ascending —
a READY-order position, not a lander-speed verdict on the seat.

## Findings

- **F1 (5) Span difference first.** The -28 s span difference (squash 89 s -> flip
  61 s) explains the near-monotonic 231 s -> 203 s flip-lag fall; quoting seat lags
  without it would read a queue drain as 21 seat verdicts. Same form as wave239's
  -107 s (squash 133 s -> flip 26 s) at `studies/git19-wave239-landing-1212.md:170-176`.
- **F2 (5) READY-order artefact.** READY->done rank is dominated by READY-second
  order inside the 198 s READY span: Spearman-free eyeball is enough — the table
  sorted by READY is the table sorted by latency descending. Never score a seat
  on READY->done inside one compressed wave; score the flip lag (M+B, range
  203-231 s) or the pre-READY share instead.
- **F3 (4) Mediocre pre-READY share retained.** 80.5 % of git19's life was
  pre-READY (4502 of 5592 s); the split of that leg is NIC (E2), so the share is
  reported whole and never allocated to claim/wait/work.
- **F4 (4) Missing READY sha x21.** The allocation line relays SEEN+READY seconds
  for all 21 seats but no sha for any — worse than wave239's brief, which relayed
  shas for its 2 priced seats. Consequence: builder-tip identity grade is NIC for
  the whole wave (E3); the squash subject + blob is the only identity anchor.
- **F5 (3) First-try-in-evidence.** One squash names the row, no FIX relayed (E9);
  bounded negative over git + brief, hub FIX history NIC by construction.
- **F6 (3) Measured checks travelled.** The payload's own Check lines are measured
  values at squash == HEAD (E5/E6); this wave's audits should keep quoting that
  blob state, not the hub SEEN text (NIC).

## Ranked conclusion (first = do first)

Criteria stated before scoring, each 1-5: **T** = truthfulness (no NIC cell filled,
no order artefact scored as a seat verdict); **M** = measurability next wave (a
checker can re-run it on the next fill brief); **C** = cost (lines/steps to adopt
on the brief template or the audit). Total /15, ties broken toward T.

| Rank | Rule / lesson | T | M | C | Total |
|---|---|---|---|---|---|
| 1 | Print squash span, flip span and span difference, and the READY span, on every fill brief's wave table before any seat lag or rank (F1/F2) | 5 | 5 | 4 | 14 |
| 2 | Relay READY at **and sha12** per allocated seat in the allocation line; a missing sha grades the whole wave's builder-tip leg NIC (F4) | 5 | 4 | 5 | 14 |
| 3 | Score seats in a compressed wave on flip lag (203-231 s here) and pre-READY share, never on raw READY->done rank (F2/F3) | 4 | 5 | 4 | 13 |
| 4 | Keep the bounded-negative first-try form (1-commit grep + no relayed FIX, hub history named NIC) (F5) | 4 | 4 | 4 | 12 |
| 5 | Require measured Check lines inside the payload blob at squash (F6) | 3 | 4 | 5 | 12 |

**Winner:** rule 1. It costs one line on the brief template, its inputs are already
relayed (READY seconds, done_at) or git-measurable (squash stamps), and it
prevents the exact misreading this wave invites — calling git19 (rank 17) or
git22 (slowest) slow seats when their READY seconds are simply early.

**First executable step:** on the next fill brief, add under the allocation table
`spans (s): READY .., squash .., done .., span-diff (done-squash) ..` computed by
the leader from the relayed seconds and the squash chain, red-first: a wave table
whose span difference is absent fails the audit's DONE-10/10 item 3.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-9,30`, reference 2026-12-13)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill21 brief (cycle247 replacements) | 2026-12-13 | row `t_26121301520055bc3e` brief | data (0 d) | 21 `done_at` stamps, SEEN+READY seconds (no shas), probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074; E3/E7, wave table |
| S2 | Wave247 squash chain replay | 2026-12-13 | `2b88b83c` (git22) -> `5622eac9` (git19, full `5622eac94499e02bc37c78451d498673da47f2b1`) -> `755639af` (git30), 21 allocated + interleaved `42b4661f`/`d382ce4a` | tool (60 d) | E4/E5, squash stamps 01:40:27Z-01:41:56Z, blob `eb38f0bb…` equality, parent chain |
| S3 | The audited payload (this seat's wave239 study) | 2026-12-12 | `studies/git19-wave239-landing-1212.md` at `5622eac`: Check lines `:320-332`, READY stanza `:337-343` | tool (60 d) | E4/E6: measured checks in the landed blob |
| S4 | Predecessor fill20 wave241 audit (same method) | 2026-12-12 | `studies/git7-wave241-landing-1212.md` at `42b4661f` (committer 2026-12-12T20:41:15-05:00) | tool (60 d) | section order, span-before-lag form, ranked-criteria pattern |
| S5 | Latest prior wave244 audit | 2026-12-12 | `studies/git44-wave244-landing-1212.md` at `828c859c` (committer 2026-12-12T20:57:32-05:00) | tool (60 d) | stand-down pattern (`:9-13`) |
| S6 | Supervisor SEEN/READY writers and notes handling | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY), last touch `d5cdeba7` | method (2 y) | E3/E9 mechanisms |
| S7 | Land gate decision rule | 2026-12-09 | `superleader/land_gate.py:110-119` `decide()`: newest READY, SEEN before it, no FIX after it | tool (60 d) | E9/F5 first-try grading |
| S8 | Study freshness checker (thresholds + output format) | 2026-12-10 | `tools/study_freshness_check.py:4-9,30` (commit `1a4a4c6c`) | tool (60 d) | age classes; CHECK lines below |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven math (flagged, any age,
not counted): interval subtraction on one named clock; leg-share = leg / age;
span difference = flip span minus squash span; median/range of 21 labelled lags;
the 861 + 229 = 1090 identity; row-id decode by fixed field offsets.

## Risks and open questions

- Claim/BURST/BRIEF-MIRROR/AGENT-PULSE instants for the audited row are NIC (E2):
  if hub notes were ever exported into the clone, the 4502 s pre-READY leg would
  split and F3 would sharpen; until then no split is written.
- READY shas for all 21 seats are NIC (F4): builder-tip identity rests on the
  squash subject + blob equality (E4/E5) only.
- First-try (E9/F5) is a bounded negative over git + this brief; a hub FIX note
  with no git trace would overturn it and is NIC by construction
  (`notes_of` drops `at`, `burst/supervisor.py:102-106`).
- The two interleaved squashes (`42b4661f`, `d382ce4a`) are not allocated seats;
  the wave table claims the 21 allocated seats only, never a complete census.
- The kit's FIRST-GO check tool (`tools/test_study_door.py`) does not exist in
  this checkout (measured: `ls tools/` shows only `study_freshness_check.py`);
  this row rides the in-file STUDY note above, the same ride as the seat's
  wave239 precedent.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- READY still pending lander at last scan: remainder of READY46 not in this wave —
  context only; this study touches none of them.
- BURST rows claimed on the 404-mirror (fill3g brief seats git1/git4/git21 and
  others): this brief is readable, so no BRIEF-MIRROR wait was taken.
- Scoped landed >=1074 (cycle247) — context only; this study adds no count.

## FILES

`studies/git19-wave247-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the final
content of this file in this clone:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave247-landing-1212.md` -> `32` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave247-landing-1212.md --today 2026-12-13` ->
  `studies/git19-wave247-landing-1212.md: dated=11 oldest=2026-12-09
  reference=2026-12-13` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git19-wave247-landing-1212.md` -> 0 commits before this write; brief CHECK and freshness both exit 2 on the absent file (red first, recorded above).
- Subject identity: `git show -s 5622eac` -> committer 2026-12-12T20:40:41-05:00 =
  01:40:41Z, parent `a1eed100e618`, 1 file / +355; blobs at `5622eac` and HEAD both
  `eb38f0bb165a26a52282b2a09ebf25a1614c9839`; `git merge-base --is-ancestor
  5622eac HEAD` exit 0; `git log --all --grep=t_26121300111838e186` -> 1 line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  262.76s (0:04:22)` (exit 0; this study adds one markdown file and changes no code).
- git status: only this studies file added by this row; the harness's own
  uncommitted `opencode.json` rewrite is never staged (tracked file, modified
  before this row's first edit).

## READY line

READY burst/t_26121301520055bc3e — branch `burst/t_26121301520055bc3e`; the commit
that adds this file's complete content is named in the row note with this READY
(the supervisor posts `READY burst/t_26121301520055bc3e <sha12>`,
`burst/supervisor.py:538`). The CHECK outputs above go on the row note with the
READY, per Done-when 3, and the suite pass count travels on the closing RESULT line.

## Row handoff note (for row `t_26121301520055bc3e`)

- ASKS -> BEST -> DATA -> PLAN in one line: audit the fill5e wave247 git19 landing
  from git and the byte-stable landed blob (hub NIC by construction), publish
  READY->done as a 1090 s point on relayed seconds, quote the -28 s span difference
  and the READY-order artefact before any seat rank, name the x21 missing READY
  sha, and land one file with measured checks.
- First executable step (ranked rule 1): print READY/squash/done spans and the
  span difference on the next fill brief under the allocation table.
- Only file changed by this row: `studies/git19-wave247-landing-1212.md` (new).
