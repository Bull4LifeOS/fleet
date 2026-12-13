# git19 wave263 landing audit: my fill25 row `t_2612130447248789dc` filed 04:47:24Z -> squash `50e6bff` 05:31:01Z -> done 05:37:11Z — filed->done 2987 s (2617 s to squash + 370 s flip) as points, but own READY second NIC: the brief quotes 03:55:34Z, 3110 s before filing, which is the predecessor row's READY (`t_26121303422396d9fa`, wave259 E3), so naive READY->done 6097 s is impossible and own READY->done is only bounded [370, 2987] s; 16 of 22 allocation lines quote READY < filed, 6 quote plausible own READYs (05:10:31Z-05:12:49Z); wave spans squash 376 s vs done 168 s (span difference -208 s), done order == squash order, 3 interleaved squashes; first-try-in-evidence

Slug: `studies/git19-wave263-landing-1212.md` · Study date: 2026-12-13 (fleet slug date; wall-clock freeze below) · Seat: git19
Audited row: `t_2612130447248789dc` (SL-GOAL study git19-wave259-landing-1212 `[fill25]`, cycle259 replacement; filed 2026-12-13T04:47:24Z by row-id decode; done 05:37:11Z per this fill22c brief); its payload is `studies/git19-wave259-landing-1212.md`. This row:
`t_261213054414da5034` (SL-GOAL fill22c, cycle263 replacement; filed
2026-12-13T05:44:14Z by row-id decode).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days before
the study date); method sources after 2024-12-13 (2 years); proven math flagged
any age and not counted.

## Stand-down (Done-when 0, measured before this write)

`test -e studies/git19-wave263-landing-1212.md` -> ABSENT; `git log --all --oneline
-- studies/git19-wave263-landing-1212.md` -> 0 lines; no `wave263` file for any
seat before this write. No other row landed this slug first: **no stand-down**,
this file is written. This brief is readable, so no BRIEF-MIRROR wait applies.

Brief CHECK red first (TDD): on the absent file,
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave263-landing-1212.md` ->
exit 2 (No such file). Measured again on the final content below.

## Freeze times (each stated where used, never smoothed)

- Zeroing wave (tier B, this brief): the burst_lander landed git rows
  `done_at` 05:34:45Z-05:37:33Z (168 s span, D) on 2026-12-13, zeroing the 22
  seats below; leader probes 2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z each
  read OPEN=0 for the identical zero-set (gap 164 s, D); scoped landed >=1264
  (cycle263).
- This row filed 2026-12-13T05:44:14Z (tier D, row-id decode), 354 s after
  probe 1 and 190 s after probe 2 (tier B), and 423 s after the audited flip
  (05:37:11Z, tier B).
- Repo freeze (tier M): HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`,
  committer 2026-12-13T00:46:54-05:00 = 2026-12-13T05:46:54Z; wall-clock freeze
  2026-12-13T05:50:54Z (`date -u`, before the first edit to this file).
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
measured this run, `ls tools/test_study_door.py` -> No such file, and `tools/`
holds only `study_freshness_check.py` for studies, the same gap ridden by this
seat's wave247/wave251/wave255/wave259 studies
(`studies/git19-wave259-landing-1212.md:51-55`). The study door is therefore
satisfied by this in-file note; the door test itself is not claimed to pass.

- **ASKS.** The brief's common audit for my own just-landed row
  `t_2612130447248789dc`: the note chain claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at;
  READY->LANDED latency; first-try or FIX-rounds; then >= 5 dated sources and
  a ranked fleet lesson (first = do first). Constraints: cite row ids + note
  timestamps, state freeze times, never invent numbers; only this one
  allocated file; sources dated 60 d / 2 y / proven math any age, named.
- **BEST.** Best evidence in order: the landing squash naming the row id
  (`50e6bff`, tier M), the 22-squash parent chain around it with 3 interleaved
  squashes (tier M), the landed wave259 blob and its measured Check lines
  (tier M at squash == HEAD), the brief's relayed `done_at` seconds for all 22
  seats (tier B), and the brief's quoted READY seconds after a filing-time
  validity check — which fails for git19 (E3). Claim, SEEN text and this
  seat's READY sha are relayed by no source, so those legs are graded NIC.
- **DATA.** Subject filed 2026-12-13T04:47:24Z (D) -> own READY second NIC
  (bounded: after filing, at/before squash; READY->done in [370, 2987] s, D)
  -> squash `50e6bff…` 05:31:01Z (M) -> done 05:37:11Z (B); legs 2617 s /
  370 s, filed->done 2987 s (all D on labelled tiers). Wave263: 22 allocated
  squashes 05:26:03Z-05:32:19Z (M, span 376 s, 3 interleaved), 22 flips
  05:34:45Z-05:37:33Z (B, span 168 s), span difference -208 s; quoted READYs
  split 16 predecessor (< filing) / 6 plausible own (05:10:31Z-05:12:49Z).
- **PLAN.** Stand-down measured; write this one file on the seat template
  (wave259 section order); evidence table per leg with tiers, E3 grading the
  brief-quoted READY as contradicted-by-filing and bounding the own READY;
  wave263 table for the 22 allocated seats only with READY<filed flags;
  spans before seat lags; READY->LANDED point-valued only where the quoted
  READY passes the filing check, else bounded; first-try as a bounded
  negative; >= 5 dated sources; ranked conclusion with criteria stated before
  scoring; run the brief CHECK, the freshness tool and the full suite, fill
  measured outputs in, commit only this file.
- **DONE-10/10.** (1) Stand-down measured red-first, no stand-down. (2)
  Evidence table covers claim -> SEEN -> READY -> LANDED with per-leg tiers
  and the full 40-hex landed sha. (3) filed->done point-valued (2987 s) with
  the 2617 s + 370 s identity closing; READY->done bounded [370, 2987] s
  because the quoted READY precedes filing by 3110 s; wave spans and span
  difference quoted before any seat rank. (4) First-try stated as
  first-try-in-evidence with hub FIX history NIC. (5) >= 5 dated sources
  inside their classes, freshness exit 0. (6) Ranked conclusion, criteria
  first, first = do first, plus a first executable step. (7) Freeze times
  stated per clock (B/M/D never mixed silently). (8) Brief CHECK's own output
  recorded. (9) `git status` shows only this file added by this row; the
  harness `opencode.json` rewrite never staged. (10) Full suite green, last
  line recorded; READY line carries branch/sha + CHECK output.

## Question

For row `t_2612130447248789dc` (git19, SL-GOAL fill25, flipped 05:37:11Z): what
is the full claim -> SEEN -> READY -> LANDED chain with timestamps and the
LANDED sha; what are the READY->LANDED latency and the filing->done split; was
the row first-try or did it take FIX rounds; and what ranked fleet lesson
follows?

Answer in its own terms: filed->done is a **point value 2987 s** (filed
04:47:24Z tier D, squash 05:31:01Z tier M, done 05:37:11Z tier B: 2617 s
filed->squash + 370 s squash->flip). READY->done is **not** a point value
from this brief: the quoted 03:55:34Z precedes filing by 3110 s and is the
READY second of predecessor `t_26121303422396d9fa`
(`studies/git19-wave259-landing-1212.md:1`, E3 there at `:150`), so the naive
6097 s includes 3110 s before the row existed. Own READY->done is bounded
[370, 2987] s (READY after filing, at/before squash, D). git19 is 18th of 22
in squash order with flip lag 370 s (5th smallest of 314-536 s); done order
equals squash order for all 22, so any pooled READY->done rank built on the
quoted seconds ranks filing artefacts for 16 seats and real waits only for 6.

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git19-wave259-landing-1212.md`
  at `50e6bff` (tier M, read this run): its Check lines (`:339-354`) carry
  measured values (brief CHECK `32`, freshness `dated=11` oldest 2026-12-09
  reference 2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed`) and its
  READY stanza (`:358-362`) names commit-by-row-note, not a sha in the blob.
  This study tests whether that row then landed cleanly — it did, and its
  blob kept the measured checks (E5/E6).
- `studies/git19-wave259-landing-1212.md:1,150,173` (tier P): the predecessor
  row `t_26121303422396d9fa` READY 03:55:34Z. That exact second is quoted in
  this brief's git19 allocation line for `t_2612130447248789dc`, filed
  04:47:24Z — the identification behind E3's contradicted grade.
- `studies/git19-wave259-landing-1212.md:128-134,229-233` (tier P): ranked
  rules 1-2 there (print spans; relay READY at **and sha12**) — this brief
  still prints no spans, and relays a sha for 4 of 22 seats, of which git12
  `1fc2c0d5987f` and git20 `bebf41659158` are the predecessor rows' shas
  (same values as wave259 `:131-132`), leaving 2 plausible own-row shas
  (git11 `0cbf4469448c`, git23 `a90de686449d`). Rule 2 therefore regressed:
  relayed fields exist, but two carry the predecessor's identity.
- `studies/git19-wave259-landing-1212.md:198-210` (tier P): wave259's span
  difference was -37 s and done order equalled squash order; wave263 keeps
  the form with -208 s and 3 interleaved squashes (F2).

## Evidence table — audited row `t_2612130447248789dc` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-13 unless stamped) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity / filing | `t_2612130447248789dc`, git19, SL-GOAL fill25; filed 04:47:24Z | D (+M squash subject) | the row and its filing second from the id and the commit that names it | the claim second (hub, NIC) |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no instant relayed by this brief or found in clone for this row; the brief's BURST-404 legs are stated only for the fill7e seats (git16/git17/git29/git42), not git19; this brief is readable, so no mirror wait | NIC (git19 legs) + B (fill7e legs) | an honest negative: the 2617 s filing->squash leg cannot be split into claim/wait/work, and git19 took no BURST-404 path in evidence | any claim, mirror or pulse instant for git19 |
| E3 | SEEN + READY at / by / sha | **brief-quoted 03:55:34Z contradicted**: 3110 s before filing (E1), = predecessor `t_26121303422396d9fa` READY (wave259 `:1,150,173`, P); own READY second NIC, bounded (filed 04:47:24Z, at/before squash 05:31:01Z); no sha relayed for git19; mechanism: seat posts `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | B-quoted + P (identification) + NIC (own second/sha) | the quoted second is not this row's READY; own READY->done in [370, 2987] s (D on E1/E4/E7) | the own READY second, by-seat or sha (NIC); note `at` dropped by `notes_of` (`burst/supervisor.py:102-106`) |
| E4 | Landed squash | `50e6bffcf5252ba01f0c5cc920095120ef840e68`, parent `56bdbbc84ad9cb1318d93cadbbc0bf37fc74439d` (git25), child `d933058ee26e…` (git27), committer 2026-12-13T00:31:01-05:00 = 05:31:01Z, 1 file / +375 -0 (`studies/git19-wave259-landing-1212.md`), subject `SL-GOAL study git19-wave259-landing-1212 [fill25] (burst agent git19, row t_2612130447248789dc)` | M | the landing identity, its second, and the row-id pairing | the builder tip bytes behind the READY (NIC, E3) |
| E5 | Squash equivalence | blob `ec72630a9bbc9304823381b21c0faad76906963e` at `50e6bff` == blob at HEAD for the wave259 file; `git merge-base --is-ancestor 50e6bff HEAD` exit 0 | M | the lander squashed exactly the landed bytes; nothing changed after landing | equality against the pre-squash builder bytes (NIC) |
| E6 | Payload check-state | the landed blob's Check lines carry measured values (brief CHECK `32`, freshness `dated=11` at reference 2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed` at its `:339-354`); it is not a `PENDING` placeholder | M | this row followed the measured-checks prescription: outputs inside the pushed tip | whether the seat's branch pytest recorded identical numbers (SEEN note text NIC) |
| E7 | LANDED note / done_at | 05:37:11Z; the note's own sha is hub-side | B (this brief) | the flip second on the hub clock; squash->flip lag 370 s (D on M+B) | the LANDED note text/sha in clone (NIC) |
| E8 | Latencies | filed->squash 2617 s; squash->flip 370 s; filed->done 2987 s (49 m 47 s); READY->squash in [0, 2617] s; READY->done in [370, 2987] s; naive quoted 6097 s impossible (3110 s pre-filing) | D on D+M+B | every computable leg is a point or a labelled bound; 2617 + 370 = 2987 closes exactly | a point READY->LANDED (E3, NIC) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names this row (`git log --all --grep=t_2612130447248789dc` = 1, `50e6bff`); this brief relays no FIX and no BURST for git19; the land gate holds unless the newest READY has SEEN before it and no FIX after it (`superleader/land_gate.py:110-119`) | M + B | first-try-in-evidence: a bounded negative for a FIX round after READY | a hub FIX note with no git trace (NIC); a FIX-after-READY would need a new READY, and none is evidenced |
| E10 | This row's own chain | fill22c row `t_261213054414da5034` filed 05:44:14Z (D), 423 s after the audited flip (B) and 190 s after probe 2 (B); worktree branch `burst/t_261213054414da5034` at HEAD `068963b1…` (M) | D + B + M | the replacement lag for the handoff | this row's future landing (not at this freeze) |

## Wave263 position — the 22 allocated seats, one chain, 3 interleaved, READY<filed x16

Tier M squash stamps from this clone (converted from `-05:00`), tier B
`done_at` and quoted READY seconds from this brief, tier D filed seconds from
row-id digits. Lags are D on those labelled inputs. The 22 allocated squashes
sit in one parent chain 05:26:03Z-05:32:19Z (M, measured: the 25-commit
interval parent(first)..last contains all 22 allocated plus exactly 3
interleaved squashes — git4 wave256 `de141050`, SL-PLAN git2 `1913b88b`,
SL-PLAN git9 `31797ca9` — with 0 parent breaks). These 22 are the allocated
zeroed seats, not a claimed complete wave census. Flag `PRED` means the
brief-quoted READY precedes the row's decoded filing second, so the quoted
second belongs to the payload-internal predecessor row (same identification
as E3, measured per seat below); flag `own?` means quoted READY >= filed
(plausible own-row READY, tier B, not verified in clone).

| Pos (squash order) | Seat | Row | Squash (M) | Squash UTC | Filed (D) | Quoted READY (B) | done_at (B) | Flip lag s | READY flag |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git11 | `t_261213044712759cb2` | `b25942e6eca4` | 05:26:03Z | 04:47:12Z | 05:10:31Z sha `0cbf4469448c` | 05:34:45Z | 522 | own? |
| 2 | git29 | `t_2612130410229683fc` | `5a0a422eb239` | 05:26:14Z | 04:10:22Z | 05:10:47Z | 05:34:56Z | 522 | own? |
| 3 | git16 | `t_261213041018441ccf` | `1adf4f979ce4` | 05:26:21Z | 04:10:18Z | 05:10:58Z | 05:35:02Z | 521 | own? |
| 4 | git15 | `t_261213044720171f78` | `c255ac3d8e14` | 05:26:26Z | 04:47:20Z | 03:59:46Z | 05:35:09Z | 523 | PRED |
| 5 | git12 | `t_26121304471483fad5` | `82e44d6a9427` | 05:26:38Z | 04:47:14Z | 03:56:04Z sha `1fc2c0d5987f` | 05:35:14Z | 516 | PRED |
| 6 | git20 | `t_261213044725155f66` | `6176dfeb5720` | 05:26:45Z | 04:47:25Z | 03:56:19Z sha `bebf41659158` | 05:35:19Z | 514 | PRED |
| 7 | git23 | `t_26121304545490f3ed` | `34b338c72a3b` | 05:26:48Z | 04:54:54Z | 05:11:51Z sha `a90de686449d` | 05:35:24Z | 516 | own? |
| 8 | git17 | `t_261213041020ae708b` | `73d5dae19127` | 05:26:54Z | 04:10:20Z | 05:11:56Z | 05:35:32Z | 518 | own? |
| 9 | git22 | `t_26121304472832f0a0` | `9034843d3339` | 05:27:03Z | 04:47:28Z | 04:10:49Z | 05:35:38Z | 515 | PRED |
| 10 | git32 | `t_26121304473328c672` | `7cad736bbaf8` | 05:27:05Z | 04:47:33Z | 03:55:51Z | 05:35:44Z | 519 | PRED |
| 11 | git35 | `t_261213044737377d65` | `ba6181b50801` | 05:27:18Z | 04:47:37Z | 03:57:05Z | 05:36:14Z | 536 | PRED |
| 12 | git42 | `t_261213041023703e1b` | `2ebede2d8f83` | 05:27:23Z | 04:10:23Z | 05:12:49Z | 05:36:19Z | 536 | own? |
| 13 | git14 | `t_2612130447179f6f88` | `aaf15d8f963a` | 05:27:28Z | 04:47:17Z | 04:01:54Z | 05:36:24Z | 536 | PRED |
| 14 | git13 | `t_2612130447168204c7` | `bbc144337bef` | 05:28:54Z | 04:47:16Z | 04:01:01Z | 05:36:36Z | 462 | PRED |
| 15 | git26 | `t_2612130454595bf942` | `d504b47e7cb9` | 05:29:30Z | 04:54:59Z | 04:15:49Z | 05:36:43Z | 433 | PRED |
| 16 | git28 | `t_261213045501ebcfd6` | `da576c3411f9` | 05:29:54Z | 04:55:01Z | 04:12:50Z | 05:36:52Z | 418 | PRED |
| 17 | git25 | `t_261213045457c532d1` | `56bdbbc84ad9` | 05:30:15Z | 04:54:57Z | 04:13:28Z | 05:37:00Z | 405 | PRED |
| 18 | git19 | `t_2612130447248789dc` | `50e6bffcf525` | 05:31:01Z | 04:47:24Z | 03:55:34Z | 05:37:11Z | 370 | PRED |
| 19 | git27 | `t_261213044730684f3d` | `d933058ee26e` | 05:31:25Z | 04:47:30Z | 03:55:16Z | 05:37:17Z | 352 | PRED |
| 20 | git30 | `t_261213045502efdf77` | `c1b461fbd9c1` | 05:31:41Z | 04:55:02Z | 04:12:25Z | 05:37:22Z | 341 | PRED |
| 21 | git33 | `t_261213044735117407` | `10c151233738` | 05:32:06Z | 04:47:35Z | 03:56:32Z | 05:37:29Z | 323 | PRED |
| 22 | git24 | `t_261213045456e8f5b1` | `16f4ea083129` | 05:32:19Z | 04:54:56Z | 04:14:44Z | 05:37:33Z | 314 | PRED |

Derived wave numbers (D on the labelled tiers, quoted before any seat lag):
squash span 376 s, flip span 168 s, span difference 168 - 376 = **-208 s**;
flip lags run 522 s (first) -> 314 s (last) with range 314-536 s (222 s, max
mid-chain at git35/git42/git14, 536 s); done order equals squash order for
all 22 seats. Quoted READYs: 16 PRED (03:55:16Z-04:15:49Z, all before their
rows' filings) and 6 own? (05:10:31Z-05:12:49Z, span 138 s, naive
READY->done 1410-1454 s). The naive pooled READY->done over all 22 mixes
4854-6121 s predecessor artefacts with 1410-1454 s plausible waits and ranks
nothing. git19 is 18th squash, flip lag 370 s (5th smallest), filed->done
2987 s; its pooled rank on quoted seconds would be an artefact of the
predecessor's 03:55:34Z, not seat speed.

## Findings

- **F1 (5) Quoted READY precedes filing for 16 of 22 seats.** The check is
  mechanical (quoted READY >= decoded filing second; method S8): 16
  allocation lines fail it, including git19 by 3110 s, and the quoted
  seconds are exactly the predecessor rows' READYs inside the landed
  payloads (P, E3 identification). Only the 6 own? seats (git11, git16,
  git17, git23, git29, git42) carry a READY second that can belong to the
  named row. New in this wave vs wave259, where all 25 quoted READYs were
  own-row values. Any READY->LANDED point built on a PRED seat is false.
- **F2 (5) Span difference, still unadopted, now -208 s.** Squash span
  376 s compresses to flip span 168 s; first flip lag 522 s falls to 314 s
  last. Same form as wave259's -37 s, wave255's -137 s, wave251's -41 s.
  The wave247 study ranked printing these spans on the fill brief first;
  wave251/wave255/wave259/wave263 briefs all omit them, so the lesson is
  carried, not closed.
- **F3 (4) git19's wait is bounded, not point-valued.** filed->done 2987 s
  splits 2617 s to squash + 370 s flip (E8); READY->done in [370, 2987] s
  because own READY is NIC (E3). The 6 own? seats cluster at naive
  1410-1454 s, but that cluster is not transferred to git19 — bounds only.
- **F4 (3) Relayed shas regressed: 2 of 4 are predecessor shas.** git12
  `1fc2c0d5987f` and git20 `bebf41659158` repeat wave259's predecessor
  READY shas (`studies/git19-wave259-landing-1212.md:131-132`); git11
  `0cbf4469448c` and git23 `a90de686449d` pass the filing check (tier B
  only). Builder-tip identity for the other 18 seats rests on squash
  subject + blob (E4/E5).
- **F5 (3) First-try-in-evidence.** One squash names the row, no FIX
  relayed (E9); bounded negative over git + brief, hub FIX history NIC by
  construction. All 22 allocated rows show exactly 1 naming commit each
  (M, measured).
- **F6 (3) Measured checks travelled.** The payload's own Check lines are
  measured values at squash == HEAD (E5/E6); this wave's audits should
  keep quoting that blob state, not the hub SEEN text (NIC).
- **F7 (2) 3 interleaved squashes inside the wave chain.** git4 wave256
  `de141050` and SL-PLAN git2 `1913b88b` / git9 `31797ca9` sit inside the
  22-squash interval (M, parent-checked, 0 breaks) — against wave259's 0.
  The interval is one chain with landings from other rows interleaved, so
  "allocated span" must name the 3 exclusions.

## Ranked conclusion (first = do first)

Criteria stated before scoring, each 1-5: **T** = truthfulness (no NIC or
predecessor cell filled as own-row, no order artefact scored as a seat
verdict); **M** = measurability next wave (a checker can re-run it on the
next fill brief); **C** = cost (lines/steps to adopt on the brief template
or the audit). Total /15, ties broken toward T.

| Rank | Rule / lesson | T | M | C | Total |
|---|---|---|---|---|---|
| 1 | Filing-check every quoted READY on the brief (quoted READY >= decoded filing second); a PRED value grades that seat's READY leg NIC/bounded, never a latency point (F1/F3) | 5 | 5 | 5 | 15 |
| 2 | Print squash span, flip span and span difference on every fill brief's wave table before any seat lag or rank (F2) | 5 | 5 | 4 | 14 |
| 3 | Relay **own-row** READY at and sha12 per allocated seat, filing-checked; a predecessor sha is worse than none (F4) | 5 | 4 | 5 | 14 |
| 4 | Score seats in a compressed wave on flip lag and filed->done split, never on pooled quoted READY->done (F1/F2) | 5 | 4 | 4 | 13 |
| 5 | Keep the bounded-negative first-try form (1-commit grep + no relayed FIX, hub history named NIC) (F5) | 4 | 4 | 4 | 12 |

Ranks 2-3 tie on total and T; rank 2 goes first because spans were charged
before this wave (wave247) and remain unadopted on four successive briefs,
while rank 3's filing-check half is already rank 1. Within this wave the
new, cheapest truthfulness fix is rank 1: one comparison per seat, inputs
already on the brief (row id) and in git (squash subject).

**Winner:** rule 1, new this wave — 16 of 22 quoted READYs cannot belong to
the rows they label, so every pooled READY->LANDED statistic over this wave
is false by 2600-3900 s per PRED seat. It costs one decode-and-compare per
allocation line, its inputs are already relayed (row id, quoted second) or
git-measurable (filing decode, S8), and it prevents calling git19 (naive
6097 s, the wave's near-maximum) a slow seat when its row did not exist for
3110 s of that interval.

**First executable step:** on the next fill brief, add a filing check to the
allocation renderer: for each seat compute `filed = decode(row_id)` and
emit `READY` only when `quoted_READY >= filed`, else emit
`READY NIC (quoted < filed)`; red-first: a wave table quoting a READY
before filing fails the audit's DONE-10/10 item 3. Print the span line
(`spans (s): squash .., done .., span-diff ..`) in the same edit (rule 2).

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-9,30`, reference 2026-12-13)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22c brief (cycle263 replacements) | 2026-12-13 | row `t_261213054414da5034` brief | data (0 d) | 22 `done_at` stamps, quoted SEEN+READY seconds and 4 shas, BURST-404 legs for fill7e seats, probes 05:38:20Z/05:41:04Z OPEN=0, scoped landed >=1264; E2/E3/E7, wave table |
| S2 | Wave263 squash chain replay | 2026-12-13 | `b25942e6` (git11) -> `50e6bffcf5252ba01f0c5cc920095120ef840e68` (git19, full) -> `16f4ea08` (git24), 22 allocated + 3 interleaved | tool (60 d) | E4/E5, squash stamps 05:26:03Z-05:32:19Z, blob `ec72630a…` equality, parent chain |
| S3 | The audited payload (this seat's wave259 study) | 2026-12-13 | `studies/git19-wave259-landing-1212.md` at `50e6bff`: title/E3 `:1,150`, wave table `:173`, Check lines `:339-354` | tool (60 d) | E3 predecessor identification, E6 measured checks, ranked rules status (F1/F4) |
| S4 | Supervisor SEEN/READY writers and notes handling | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY), last touch `d5cdeba7` | method (2 y) | E2/E3/E9 mechanisms |
| S5 | Land gate decision rule | 2026-12-09 | `superleader/land_gate.py:110-119` `decide()`: newest READY, SEEN before it, no FIX after it | tool (60 d) | E9/F5 first-try grading |
| S6 | Study freshness checker (thresholds + output format) | 2026-12-10 | `tools/study_freshness_check.py:4-9,30` (commit `1a4a4c6c`) | tool (60 d) | age classes; CHECK lines below |
| S7 | Row-id filing decode (bounded definition) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC) | method (2 y) | E1/E3/E10 filing seconds, PRED flag |

Dated tally: S1-S7 = 7 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven math (flagged, any
age, not counted): interval subtraction on one named clock; leg-share and
bound arithmetic (READY in (filed, squash] => READY->done in [flip,
filed->done]); span difference = flip span minus squash span; row-id decode
by fixed field offsets; a quoted instant before filing cannot be that
row's READY (order logic).

## Risks and open questions

- Own READY seconds for the 16 PRED seats are NIC (F1): if hub notes were
  ever exported into the clone, point latencies would replace bounds and
  F3 would sharpen; until then no point is written. The 6 own? seats'
  quoted seconds are tier B only (filing check passed, notes NIC).
- READY shas for 18 of 22 seats are NIC (F4), and 2 relayed shas are
  predecessor values: builder-tip identity rests on squash subject + blob
  equality (E4/E5) only.
- First-try (E9/F5) is a bounded negative over git + this brief; a hub FIX
  note with no git trace would overturn it and is NIC by construction
  (`notes_of` drops `at`, `burst/supervisor.py:102-106`).
- Ranked rules from wave247/wave251/wave255/wave259 (spans, sha relay)
  remain unadopted here except partial own-row shas for git11/git23; rule 1
  (filing check) is new this wave — if the template is edited, this study's
  wave table is the before-state.
- The kit's FIRST-GO check tool (`tools/test_study_door.py`) does not exist
  in this checkout (measured: `ls tools/test_study_door.py` -> No such
  file); this row rides the in-file STUDY note above, the same ride as the
  seat's wave247, wave251, wave255 and wave259 precedents.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- READY remainder pending lander at last scan: ~28 claimed READY (incl.
  second rows git1/git4/git5 flips 05:19:44-05:20:33Z era + git37) —
  context only; this study touches none of them. Note git4's wave256
  squash `de141050` is interleaved in this wave's chain (F7, tier M) but
  its row is not an allocated seat here.
- BURST rows claimed on the 404-mirror (fill1l seat git21 + fill7e
  mirrors per brief): this brief rendered for git19, and the fill7e
  BURST-404 legs are quoted in S1; no BRIEF-MIRROR wait was taken.
- Scoped landed >=1264 (cycle263) — context only; this study adds no count.

## FILES

`studies/git19-wave263-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the
final content of this file in this clone:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave263-landing-1212.md` -> `30` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave263-landing-1212.md --today 2026-12-13` ->
  `studies/git19-wave263-landing-1212.md: dated=8 oldest=2026-12-09
  reference=2026-12-13` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git19-wave263-landing-1212.md` -> 0
  commits before this write; brief CHECK exit 2 on the absent file (red
  first, recorded above).
- Subject identity: `git show -s 50e6bff` -> committer
  2026-12-13T00:31:01-05:00 = 05:31:01Z, parent `56bdbbc84ad9`, 1 file /
  +375; blobs at `50e6bff` and HEAD both
  `ec72630a9bbc9304823381b21c0faad76906963e`; `git merge-base
  --is-ancestor 50e6bff HEAD` exit 0; `git log --all
  --grep=t_2612130447248789dc` -> 1 line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312
  xfailed in 143.55s (0:02:23)` (exit 0; this study adds one markdown file
  and changes no code).
- git status: only this studies file added by this row; the harness's own
  uncommitted `opencode.json` rewrite is never staged (tracked file,
  modified before this row's first edit).

## READY line

READY burst/t_261213054414da5034 — branch `burst/t_261213054414da5034`; the
commit that adds this file's complete content is named in the row note with
this READY (the supervisor posts `READY burst/t_261213054414da5034 <sha12>`,
`burst/supervisor.py:538`). The CHECK outputs above go on the row note with
the READY, per Done-when 3, and the suite pass count travels on the closing
RESULT line.

## Row handoff note (for row `t_261213054414da5034`)

- ASKS -> BEST -> DATA -> PLAN in one line: audit the fill25 wave263 git19
  landing from git and the byte-stable landed blob (hub NIC by
  construction), publish filed->done as a 2987 s point (2617 s + 370 s
  flip), bound READY->done [370, 2987] s because the brief-quoted 03:55:34Z
  precedes filing by 3110 s, filing-check all 22 quoted READYs (16 PRED /
  6 own?), quote the -208 s span difference before any seat rank, and land
  one file with measured checks.
- First executable step (ranked rule 1): filing-check quoted READYs in the
  allocation renderer (quoted >= decoded filing, else `READY NIC`); print
  squash/done/span-diff spans in the same edit (rule 2).
- Only file changed by this row: `studies/git19-wave263-landing-1212.md`
  (new).
