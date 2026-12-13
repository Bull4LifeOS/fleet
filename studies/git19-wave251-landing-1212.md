# git19 wave251 landing audit: my fill21 row `t_26121301520055bc3e` SEEN+READY 02:16:47Z -> squash `8f358160` 02:26:48Z -> done 02:29:42Z — READY->done 775 s as a point (601 s to squash + 174 s flip lag), 153 s below the 928 s median (n=19 priced seats, rank 5 of 19 ascending, an artefact of READY order: the 888 s READY span compresses into a 45 s done span while the 86 s squash span sits between them, span difference -41 s), filed->done 2262 s with 65.7 % before READY; first-try-in-evidence; no READY sha relayed for any allocated seat, the second successive fill brief to omit it

Slug: `studies/git19-wave251-landing-1212.md` · Study date: 2026-12-13 (fleet slug date; wall-clock freeze below) · Seat: git19
Audited row: `t_26121301520055bc3e` (SL-GOAL study git19-wave247-landing-1212 `[fill21]`;
filed 2026-12-13T01:52:00Z by row-id decode; done 02:29:42Z per this fill22 brief);
its payload is `studies/git19-wave247-landing-1212.md`. This row:
`t_2612130236266b5924` (SL-GOAL fill22, cycle251 replacement; filed
2026-12-13T02:36:26Z by row-id decode).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days before
the study date); method sources after 2024-12-13 (2 years); proven math flagged
any age and not counted.

## Stand-down (Done-when 0, measured before this write)

`test -e studies/git19-wave251-landing-1212.md` -> ABSENT; `git log --all --oneline
-- studies/git19-wave251-landing-1212.md` -> 0 lines; no `wave251` file for any seat
before this write. No other row landed this slug first: **no stand-down**, this file
is written. This brief is readable, so no BRIEF-MIRROR wait applies.

Brief CHECK red first (TDD): on the absent file,
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave251-landing-1212.md` ->
exit 2 (No such file), and `python3 tools/study_freshness_check.py
studies/git19-wave251-landing-1212.md --today 2026-12-13` -> exit 2. Both are
measured in the Check lines section on the final content below.

## Freeze times (each stated where used, never smoothed)

- Zeroing wave (tier B, this brief): the burst_lander swept the 22 allocated rows
  `done_at` 02:29:07Z-02:29:52Z (45 s span, D) on 2026-12-13, zeroing the 22 seats
  below; leader probes 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z each read
  OPEN=0 for the identical zero-set (gap 161 s, D); scoped landed >=1125 (cycle251).
- This row filed 2026-12-13T02:36:26Z (tier D, row-id decode), 404 s after the
  audited row's flip (02:29:42Z, tier B) and 186 s after probe 2 (tier B).
- Repo freeze (tier M): HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z; wall-clock freeze
  2026-12-13T03:03:42Z (`date -u`, before the first edit to this file).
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
ridden by this seat's wave247 study (`studies/git19-wave247-landing-1212.md:53-57`).
The study door is therefore satisfied by this in-file note; the door test itself
is not claimed to pass.

- **ASKS.** The brief's common audit for my own just-landed row
  `t_26121301520055bc3e`: the note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at; READY->LANDED
  latency; first-try or FIX-rounds; then >= 5 dated sources and a ranked fleet
  lesson (first = do first). Constraints: cite row ids + note timestamps, state
  freeze times, never invent numbers; only this one allocated file; sources dated
  60 d / 2 y / proven math any age, named.
- **BEST.** Best evidence in order: the landing squash that names the row id
  (`8f358160`, tier M), the 22-squash parent chain around it (tier M, measured
  parent-consecutive with no interleaved squash), the landed wave247 blob and its
  measured Check lines (tier M at squash == HEAD), the brief's relayed
  SEEN+READY/done seconds for 19 of the 22 seats (tier B), and the
  supervisor/land-gate code for what SEEN/READY/FIX mean (tier M-text). Claim,
  BURST, BRIEF-MIRROR and READY-sha legs are relayed by no source, so those legs
  are graded NIC, never guessed.
- **DATA.** Subject filed 2026-12-13T01:52:00Z (D) -> SEEN+READY 02:16:47Z (B, no
  sha relayed) -> squash `8f358160…` 02:26:48Z (M) -> done 02:29:42Z (B); legs
  1487 s / 601 s / 174 s, READY->done 775 s, filed->done 2262 s (all D on the
  labelled tiers). Wave251: 22 allocated squashes 02:25:34Z-02:27:00Z (M, span
  86 s, one consecutive parent chain, zero interleaved), 22 flips 02:29:07Z-
  02:29:52Z (B, span 45 s), READY seconds for 19 seats 02:10:16Z-02:25:04Z (B,
  span 888 s); READY->done (n=19) 288-1131 s, median 928 s (D).
- **PLAN.** Stand-down measured; write this one file on the seat template
  (wave247 section order); evidence table per leg with tiers; wave251 table for
  the 22 allocated seats only; READY->done as a point only where both seconds are
  relayed (19 of 22 here, tier B) with the squash/flip decomposition per seat;
  first-try as a bounded negative; >= 5 dated sources; ranked conclusion with
  criteria stated before scoring; run the brief CHECK, the freshness tool and the
  full suite, fill measured outputs in, commit only this file.
- **DONE-10/10.** (1) Stand-down measured red-first, no stand-down. (2) Evidence
  table covers claim -> SEEN -> READY -> LANDED with per-leg tiers and the full
  40-hex landed sha. (3) READY->LANDED point-valued (775 s) with the 601 s + 174 s
  identity closing, and the wave median/rank quoted with the span explanation.
  (4) First-try stated as first-try-in-evidence with hub FIX history NIC.
  (5) >= 5 dated sources inside their classes, freshness exit 0. (6) Ranked
  conclusion, criteria first, first = do first, plus a first executable step.
  (7) Freeze times stated per clock (B/M/D never mixed silently). (8) Brief CHECK's
  own output recorded. (9) `git status` shows only this file added; the harness
  `opencode.json` rewrite never staged. (10) Full suite green, last line recorded;
  READY line carries branch/sha + CHECK output.

## Question

For row `t_26121301520055bc3e` (git19, SL-GOAL fill21, flipped 02:29:42Z): what is
the full claim -> SEEN -> READY -> LANDED chain with timestamps and the LANDED sha;
what are the READY->LANDED latency and the filing->done split; was the row
first-try or did it take FIX rounds; and what ranked fleet lesson follows?

Answer in its own terms: READY->done is a **point value 775 s** (READY relayed at
02:16:47Z and done relayed at 02:29:42Z, both tier B on the hub clock: 601 s
READY->squash, tier M squash 02:26:48Z, + 174 s squash->flip); 65.7 % of the row's
2262 s filing->done life elapsed before READY; git19's 775 s sits 153 s below the
wave median 928 s because its READY second is late in an 888 s READY span that
compresses to a 45 s flip span — the earliest READY seats carry the longest
latencies (git42 02:10:16Z -> 1131 s) and the latest the shortest (git50 02:25:04Z
-> 288 s), and the flip lag itself is nearly flat (172-213 s, a 174 s plateau for
squash positions 10-20), so seat-by-seat READY->done rank in this wave is
READY-order plus lander-queue position, not seat speed; and there is no FIX round
in evidence — one squash names the row, no FIX is relayed for it in the brief.

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git19-wave247-landing-1212.md` at
  `8f358160` (tier M, read this run): its Check lines (`:292-312`) carry measured
  values (brief CHECK `32`, freshness `dated=11`, suite `5093 passed, 4 skipped,
  312 xfailed`) and its READY stanza (`:314-320`) names commit-by-row-note, not a
  sha in the blob. This study tests whether that row then landed cleanly — it did,
  and its blob kept the measured checks (E5/E6).
- `studies/git19-wave247-landing-1212.md` ranked rules 1-2 (tier P): print the
  spans/span difference on the brief and relay READY at **and sha12** per seat.
  Wave251's brief does neither (no sha for any seat, no spans printed), so both
  rules are recorded here as unadopted a second successive brief, not as done.
- `studies/git7-wave241-landing-1212.md` (fill20 predecessor, tier M-text): the
  wave form this 22-seat wave extends — evidence table, span-difference before
  lags, ranked conclusion with criteria first.
- `studies/git19-wave247-landing-1212.md:185-193` (tier P): the span difference
  (-28 s there) quoted before seat lags; wave251 obeys the same order with its
  -41 s below.

## Evidence table — audited row `t_26121301520055bc3e` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-13 unless stamped) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity / filing | `t_26121301520055bc3e`, git19, SL-GOAL fill21; filed 01:52:00Z | D (+M squash subject) | the row and its filing second from the id and the commit that names it | the claim second (hub, NIC) |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no instant relayed by this brief or found in clone for this row; the brief template's claim legs are unpriced here | NIC | an honest negative: this row's pre-READY life (1487 s, E8) cannot be split into claim/wait/work | any BURST class, mirror or pulse instant, or stall split |
| E3 | SEEN + READY at / by / sha | 02:16:47Z (at only; no sha relayed in the allocation line, no by-seat note text in clone); mechanism: seat posts `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | B (time) + NIC (sha/text) | SEEN then READY were posted on green at that second | the READY sha or the builder tip's bytes (NIC); note `at` is dropped by `notes_of` (`burst/supervisor.py:102-106`) |
| E4 | Landed squash | `8f3581600d4f59bdc9e0411489c008aaf3bc6c07`, parent `2c82c765cb37d036f131b2a250fb48e8e7897946` (git17), child `9b32b85f28f5…` (git11), committer 2026-12-12T21:26:48-05:00 = 02:26:48Z, 1 file / +331 -0 (`studies/git19-wave247-landing-1212.md`), subject `SL-GOAL study git19-wave247-landing-1212 [fill21] (burst agent git19, row t_26121301520055bc3e)` | M | the landing identity, its second, and the row-id pairing | the builder tip bytes behind the relayed READY (NIC, E3) |
| E5 | Squash equivalence | blob `bcb74314ed740eda63629609e2be25543f6d4a67` at `8f358160` == blob at HEAD for the wave247 file; `git merge-base --is-ancestor 8f358160 HEAD` exit 0 | M | the lander squashed exactly the landed bytes; nothing changed after landing | equality against the pre-squash builder bytes (NIC) |
| E6 | Payload check-state | the landed blob's Check lines carry measured values (brief CHECK `32`, freshness `dated=11` at reference 2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed` at its `:292-312`); it is not a `PENDING` placeholder | M | this row followed the measured-checks prescription: outputs inside the pushed tip | whether the seat's branch pytest recorded identical numbers (SEEN note text NIC) |
| E7 | LANDED note / done_at | 02:29:42Z; the note's own sha is hub-side | B (this brief) | the flip second on the hub clock; squash->flip lag 174 s (D on M+B) | the LANDED note text/sha in clone (NIC) |
| E8 | Latencies | filed->READY 1487 s (65.7 % of filed->done); READY->squash 601 s; squash->flip 174 s; READY->done 775 s; filed->done 2262 s (37 m 42 s) | D on B+M | every leg is a point value on named clocks; 601 + 174 = 775 closes exactly | the split of the 1487 s pre-READY leg (E2, NIC) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names this row (`git log --all --grep=t_26121301520055bc3e` = 1, `8f358160`); this brief relays no FIX and no BURST for git19; the land gate holds unless the newest READY has SEEN before it and no FIX after it (`superleader/land_gate.py:110-119`) | M + B | first-try-in-evidence: a bounded negative for a FIX round after READY | a hub FIX note with no git trace (NIC); a FIX-after-READY would need a new READY, and none is evidenced |
| E10 | This row's own chain | fill22 row `t_2612130236266b5924` filed 02:36:26Z (D), 404 s after the audited flip and 186 s after probe 2 (B); worktree branch `burst/t_2612130236266b5924` at HEAD `fead2d08…` (M) | D + B + M | the replacement lag for the handoff | this row's future landing (not at this freeze) |

## Wave251 position — the 22 allocated seats, one parent chain

Tier M squash stamps from this clone (converted from `-05:00`), tier B `done_at`
and READY seconds from this brief (READY relayed for 19 of 22 seats here — git5,
git18 and git28 carry no READY second in the allocation line — and no READY sha
for any seat), tier D filed seconds from row-id digits. Lags are D on those
labelled inputs. The 22 allocated squashes form one parent-consecutive chain
02:25:34Z-02:27:00Z with **zero** interleaved non-allocated squashes (unlike
wave247's two): every squash's parent is the previous allocated squash (M,
measured per seat this run). These 22 are the allocated zeroed seats, not a
claimed complete wave census.

| Pos (squash order) | Seat | Row id | Squash (M) | Squash UTC | READY (B) | done_at (B) | Flip lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git42 | `t_2612130152146991d6` | `13540f5ca3d5` | 02:25:34Z | 02:10:16Z | 02:29:07Z | 213 | 1131 |
| 2 | git49 | `t_2612130152164b9cb9` | `fce19d09c99a` | 02:25:42Z | 02:10:25Z | 02:29:09Z | 207 | 1124 |
| 3 | git23 | `t_261213015205048f74` | `41a098b0c3c0` | 02:25:53Z | 02:10:46Z | 02:29:11Z | 198 | 1105 |
| 4 | git24 | `t_2612130152060a681e` | `f31ebdcf60f0` | 02:26:01Z | 02:10:55Z | 02:29:14Z | 193 | 1099 |
| 5 | git21 | `t_261213013645f3ea8f` | `391268fd893f` | 02:26:07Z | 02:11:51Z | 02:29:16Z | 189 | 1045 |
| 6 | git22 | `t_26121301520399a330` | `f50927d4306d` | 02:26:19Z | 02:12:16Z | 02:29:18Z | 179 | 1022 |
| 7 | git30 | `t_261213015210923074` | `c3e952e48f67` | 02:26:22Z | 02:12:16Z | 02:29:20Z | 178 | 1024 |
| 8 | git18 | `t_26121302010015c850` | `a8822c4da438` | 02:26:24Z | — | 02:29:22Z | 178 | — |
| 9 | git28 | `t_261213020106435711` | `2c1ba68aace1` | 02:26:26Z | — | 02:29:24Z | 178 | — |
| 10 | git26 | `t_261213015208be0670` | `aabe60d65153` | 02:26:29Z | 02:13:09Z | 02:29:27Z | 178 | 978 |
| 11 | git16 | `t_26121301515606cbfc` | `4b4c063c90b3` | 02:26:31Z | 02:13:58Z | 02:29:29Z | 178 | 931 |
| 12 | git12 | `t_2612130151503aa8ea` | `8e5d3f8af3d0` | 02:26:34Z | 02:14:03Z | 02:29:31Z | 177 | 928 |
| 13 | git15 | `t_26121301515569d7c1` | `593f9616223a` | 02:26:36Z | 02:14:10Z | 02:29:33Z | 177 | 923 |
| 14 | git20 | `t_26121301520178c0f5` | `f547624303d3` | 02:26:40Z | 02:14:33Z | 02:29:35Z | 175 | 902 |
| 15 | git14 | `t_2612130151534ebb4f` | `73a16aff746b` | 02:26:43Z | 02:16:01Z | 02:29:37Z | 174 | 816 |
| 16 | git17 | `t_26121301515821bb65` | `2c82c765cb37` | 02:26:45Z | 02:16:44Z | 02:29:39Z | 174 | 775 |
| 17 | git19 | `t_26121301520055bc3e` | `8f3581600d4f` | 02:26:48Z | 02:16:47Z | 02:29:42Z | 174 | 775 |
| 18 | git11 | `t_261213015148afed05` | `9b32b85f28f5` | 02:26:50Z | 02:17:12Z | 02:29:44Z | 174 | 752 |
| 19 | git13 | `t_261213015152640e84` | `20f07ba26161` | 02:26:52Z | 02:17:15Z | 02:29:46Z | 174 | 751 |
| 20 | git5 | `t_261213021606e5c389` | `4b5d5ae3c2b1` | 02:26:54Z | — | 02:29:48Z | 174 | — |
| 21 | git29 | `t_261213021028b2a450` | `55b3ee0be239` | 02:26:57Z | 02:23:14Z | 02:29:50Z | 173 | 396 |
| 22 | git50 | `t_2612130210553c04f3` | `50e7c3a0d496` | 02:27:00Z | 02:25:04Z | 02:29:52Z | 172 | 288 |

Derived wave numbers (D on the labelled tiers, quoted before any seat lag):
squash span 86 s, flip span 45 s, span difference 45 - 86 = **-41 s**; flip lags
fall 213 s -> 172 s in squash order and sit on a 174 s plateau for positions
10-20; READY span 888 s (n=19 priced) compresses through the squash span into
the flip span, so READY->done falls as READY gets later (earliest READY git42
longest at 1131 s; git50 shortest at 288 s) — the variance lives in the
READY->squash queue leg (116 s for git50 to 918 s for git42, D), not in the
flip. Latency (n=19) median 928 s, mean 882.4 s, range 288-1131 s (D). git19
is 17th squash, flip lag 174 s (on the plateau), READY->done 775 s = median
-153 s, rank 5 of 19 ascending — a READY-order/queue position, not a
lander-speed verdict on the seat (contrast wave247, where git19 ranked 17 of
21 ascending at median +51 s: same seat, opposite tail, same artefact).

## Findings

- **F1 (5) Span difference first, again unadopted.** The -41 s span difference
  (squash 86 s -> flip 45 s) explains the 213 s -> 172 s flip-lag fall onto its
  174 s plateau; quoting seat lags without it would read a queue drain as 22
  seat verdicts. Same form as wave247's -28 s. The wave247 study ranked
  printing these spans on the fill brief first; wave251's brief still prints
  none, so the lesson is carried, not closed.
- **F2 (5) READY-order artefact, queue leg named.** READY->done rank is
  dominated by READY-second order inside the 888 s READY span: the table sorted
  by READY is (git22/git30 tie aside) the table sorted by latency descending.
  The live leg is READY->squash (116-918 s): early-READY seats waited for the
  lander sweep, late-READY fill20b seats (git29/git50) were squashed within
  103-116 s of READY. Never score a seat on raw READY->done inside one
  compressed wave; score the flip lag (172-213 s) or the pre-READY share.
- **F3 (4) Pre-READY share improved, split still NIC.** 65.7 % of git19's life
  was pre-READY (1487 of 2262 s), down from 80.5 % in wave247; the split of
  that leg is NIC (E2), so the share is reported whole and never allocated to
  claim/wait/work.
- **F4 (4) Missing READY sha x22, second successive brief.** The allocation
  line relays SEEN+READY seconds for 19 seats and no sha for any of the 22;
  git5/git18/git28 relay not even a READY second. Consequence: builder-tip
  identity grade is NIC for the whole wave (E3); the squash subject + blob is
  the only identity anchor. Wave247 ranked relaying sha12 second; unadopted.
- **F5 (3) First-try-in-evidence.** One squash names the row, no FIX relayed
  (E9); bounded negative over git + brief, hub FIX history NIC by construction.
  All 22 allocated rows show exactly 1 naming commit each (M, measured).
- **F6 (3) Measured checks travelled.** The payload's own Check lines are
  measured values at squash == HEAD (E5/E6); this wave's audits should keep
  quoting that blob state, not the hub SEEN text (NIC).
- **F7 (3) Clean single chain.** Zero interleaved squashes inside the 22-chain
  (M, parent-checked per seat), cleaner than wave247's 21+2; the wave census
  claim is exactly the 22 allocated seats, no more.

## Ranked conclusion (first = do first)

Criteria stated before scoring, each 1-5: **T** = truthfulness (no NIC cell filled,
no order artefact scored as a seat verdict); **M** = measurability next wave (a
checker can re-run it on the next fill brief); **C** = cost (lines/steps to adopt
on the brief template or the audit). Total /15, ties broken toward T.

| Rank | Rule / lesson | T | M | C | Total |
|---|---|---|---|---|---|
| 1 | Print squash span, flip span and span difference, and the READY span, on every fill brief's wave table before any seat lag or rank (F1/F2) | 5 | 5 | 4 | 14 |
| 2 | Relay READY at **and sha12** per allocated seat in the allocation line; a missing sha grades the whole wave's builder-tip leg NIC (F4) | 5 | 4 | 5 | 14 |
| 3 | Score seats in a compressed wave on flip lag (172-213 s here) and pre-READY share, never on raw READY->done rank (F2/F3) | 4 | 5 | 4 | 13 |
| 4 | Keep the bounded-negative first-try form (1-commit grep + no relayed FIX, hub history named NIC) (F5) | 4 | 4 | 4 | 12 |
| 5 | Require measured Check lines inside the payload blob at squash (F6) | 3 | 4 | 5 | 12 |

**Winner:** rule 1, unchanged from wave247 and still unadopted there — which is
itself the finding: a ranked lesson in a landed study does not adopt itself.
It costs one line on the brief template, its inputs are already relayed (READY
seconds, done_at) or git-measurable (squash stamps), and it prevents the exact
misreading this wave invites — calling git42 (slowest, 1131 s) a slow seat when
its READY second is simply the earliest, or git50 (fastest, 288 s) a fast one
when its READY landed 116 s before its squash.

**First executable step:** on the next fill brief, add under the allocation table
`spans (s): READY .., squash .., done .., span-diff (done-squash) ..` computed by
the leader from the relayed seconds and the squash chain, red-first: a wave table
whose span difference is absent fails the audit's DONE-10/10 item 3. Relay the
READY sha12 in the same line (rule 2) — the template edit is one line either way.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-9,30`, reference 2026-12-13)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22 brief (cycle251 replacements) | 2026-12-13 | row `t_2612130236266b5924` brief | data (0 d) | 22 `done_at` stamps, SEEN+READY seconds for 19 seats (no shas), probes 02:30:39Z/02:33:20Z OPEN=0, scoped landed >=1125; E3/E7, wave table |
| S2 | Wave251 squash chain replay | 2026-12-13 | `13540f5c` (git42) -> `8f358160` (git19, full `8f3581600d4f59bdc9e0411489c008aaf3bc6c07`) -> `50e7c3a0` (git50), 22 allocated, 0 interleaved | tool (60 d) | E4/E5, squash stamps 02:25:34Z-02:27:00Z, blob `bcb74314…` equality, parent chain |
| S3 | The audited payload (this seat's wave247 study) | 2026-12-13 | `studies/git19-wave247-landing-1212.md` at `8f358160`: Check lines `:292-312`, READY stanza `:314-320` | tool (60 d) | E4/E6: measured checks in the landed blob; ranked rules 1-2 unadopted (F1/F4) |
| S4 | Predecessor fill20 wave241 audit (same method) | 2026-12-12 | `studies/git7-wave241-landing-1212.md` at `42b4661f` (committer 2026-12-12T20:41:15-05:00) | tool (60 d) | section order, span-before-lag form, ranked-criteria pattern |
| S5 | This seat's wave247 span arithmetic | 2026-12-13 | `studies/git19-wave247-landing-1212.md:185-193` (span difference -28 s, median 1039 s) | method (2 y) | span-before-lag order; git19 tail flip between waves (F2) |
| S6 | Supervisor SEEN/READY writers and notes handling | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY), last touch `d5cdeba7` | method (2 y) | E3/E9 mechanisms |
| S7 | Land gate decision rule | 2026-12-09 | `superleader/land_gate.py:110-119` `decide()`: newest READY, SEEN before it, no FIX after it | tool (60 d) | E9/F5 first-try grading |
| S8 | Study freshness checker (thresholds + output format) | 2026-12-10 | `tools/study_freshness_check.py:4-9,30` (commit `1a4a4c6c`) | tool (60 d) | age classes; CHECK lines below |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven math (flagged, any age,
not counted): interval subtraction on one named clock; leg-share = leg / age;
span difference = flip span minus squash span; median/range of 19 labelled lags;
the 601 + 174 = 775 identity; row-id decode by fixed field offsets.

## Risks and open questions

- Claim/BURST/BRIEF-MIRROR/AGENT-PULSE instants for the audited row are NIC (E2):
  if hub notes were ever exported into the clone, the 1487 s pre-READY leg would
  split and F3 would sharpen; until then no split is written.
- READY shas for all 22 seats and READY seconds for git5/git18/git28 are NIC
  (F4): builder-tip identity rests on the squash subject + blob equality
  (E4/E5) only.
- First-try (E9/F5) is a bounded negative over git + this brief; a hub FIX note
  with no git trace would overturn it and is NIC by construction
  (`notes_of` drops `at`, `burst/supervisor.py:102-106`).
- Ranked rules 1-2 from wave247 remain unadopted in this brief (F1/F4); if the
  template is edited, this study's wave table is the before-state.
- The kit's FIRST-GO check tool (`tools/test_study_door.py`) does not exist in
  this checkout (measured: `ls tools/` shows only `study_freshness_check.py`);
  this row rides the in-file STUDY note above, the same ride as the seat's
  wave247 precedent.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- READY remainder pending lander at last scan: git32/git39/git40 (READY
  02:27-02:28Z at last scan) — context only; this study touches none of them.
- BURST404 claimed remainder (fill3g/fill20b/fill4e mirrors): this brief is
  readable, so no BRIEF-MIRROR wait was taken.
- Scoped landed >=1125 (cycle251) — context only; this study adds no count.

## FILES

`studies/git19-wave251-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the final
content of this file in this clone:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave251-landing-1212.md` -> `30` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave251-landing-1212.md --today 2026-12-13` ->
  `studies/git19-wave251-landing-1212.md: dated=10 oldest=2026-12-09
  reference=2026-12-13` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git19-wave251-landing-1212.md` -> 0 commits before this write; brief CHECK and freshness both exit 2 on the absent file (red first, recorded above).
- Subject identity: `git show -s 8f358160` -> committer 2026-12-12T21:26:48-05:00 =
  02:26:48Z, parent `2c82c765cb37`, 1 file / +331; blobs at `8f358160` and HEAD both
  `bcb74314ed740eda63629609e2be25543f6d4a67`; `git merge-base --is-ancestor
  8f358160 HEAD` exit 0; `git log --all --grep=t_26121301520055bc3e` -> 1 line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  145.81s (0:02:25)` (exit 0; this study adds one markdown file and changes no code).
- git status: only this studies file added by this row; the harness's own
  uncommitted `opencode.json` rewrite is never staged (tracked file, modified
  before this row's first edit).

## READY line

READY burst/t_2612130236266b5924 — branch `burst/t_2612130236266b5924`; the commit
that adds this file's complete content is named in the row note with this READY
(the supervisor posts `READY burst/t_2612130236266b5924 <sha12>`,
`burst/supervisor.py:538`). The CHECK outputs above go on the row note with the
READY, per Done-when 3, and the suite pass count travels on the closing RESULT line.

## Row handoff note (for row `t_2612130236266b5924`)

- ASKS -> BEST -> DATA -> PLAN in one line: audit the fill21 wave251 git19 landing
  from git and the byte-stable landed blob (hub NIC by construction), publish
  READY->done as a 775 s point on relayed seconds, quote the -41 s span difference
  and the READY-order/queue artefact before any seat rank, name the x22 missing
  READY sha, and land one file with measured checks.
- First executable step (ranked rule 1): print READY/squash/done spans and the
  span difference on the next fill brief under the allocation table; relay READY
  sha12 in the same line (rule 2).
- Only file changed by this row: `studies/git19-wave251-landing-1212.md` (new).
