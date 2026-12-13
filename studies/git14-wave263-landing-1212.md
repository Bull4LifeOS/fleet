# git14 wave263 landing 1212: auditing my own fill25 row `t_2612130447179f6f88` — filed 04:47:17Z -> squash `aaf15d8f` 05:27:28Z -> done 05:36:24Z, filed->done 2947 s with squash->flip 536 s as a point (M+B), but the brief-relayed SEEN+READY 04:01:54Z is REFUTED as this row's own READY (2723 s before filing; it is the payload subject's READY) — 16 of the 22 relayed READYs in this wave are impossible the same way, the 6 plausible ones (READY 05:10:31Z-05:12:49Z) cluster at READY->squash 874-932 s, and the wave's pooled READY->done is therefore unquotable until relays are validated; first-try-in-evidence

Slug: `studies/git14-wave263-landing-1212.md` · Study date: 2026-12-13 (fleet slug
date; wall-clock freeze below) · Seat: git14
Audited row: `t_2612130447179f6f88` (SL-GOAL study git14-wave259-landing-1212
`[fill25]`; filed 2026-12-13T04:47:17Z by row-id decode; done 05:36:24Z per this
fill22c brief); its payload is `studies/git14-wave259-landing-1212.md`.
This row: `t_261213054406c4f778` (SL-GOAL fill22c, cycle263 replacement; filed
2026-12-13T05:44:06Z by row-id decode).

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days before
the study date); method sources after 2024-12-13 (2 years); proven math flagged
any age and not counted.

## Stand-down (Done-when 0, measured before this write)

`test -e studies/git14-wave263-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git14-wave263-landing-1212.md` -> 0 lines.
No other row landed this slug first: **no stand-down**, this file is written.
This brief is readable, so no BRIEF-MIRROR wait applies. The pre-existing
unstaged `opencode.json` harness edit is present before this row's first edit
and is never staged by this row (see FILES).

Brief CHECK red first (TDD): on the absent file,
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave263-landing-1212.md` ->
exit 2 (No such file), and `python3 tools/study_freshness_check.py
studies/git14-wave263-landing-1212.md --today 2026-12-13` -> exit 2
(`error: no such file`). Both are measured again on the final content below.

## Freeze times (each stated where used, never smoothed)

- Zeroing wave (tier B, this brief): the burst_lander swept READY rows
  `done_at` 05:34:45Z-05:37:33Z (168 s span, D) on 2026-12-13, zeroing the 22
  seats below; leader probes 2026-12-13T05:38:20Z and 2026-12-13T05:41:04Z
  each read OPEN=0 for the identical zero-set (gap 164 s, D); scoped landed
  >=1264 (cycle263).
- This row filed 2026-12-13T05:44:06Z (tier D, row-id decode), 182 s after
  probe 2 (tier B) and 462 s after the audited row's flip (05:36:24Z, tier B).
- Repo freeze (tier M): HEAD `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`,
  committer 2026-12-13T00:46:54-05:00 = 2026-12-13T05:46:54Z; wall-clock freeze
  2026-12-13T05:50:17Z (`date -u`, before the first edit to this file).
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
same gap is ridden by this seat's wave247, wave251, wave255 and wave259 studies
(`studies/git14-wave259-landing-1212.md:57-61`). The study door is therefore
satisfied by this in-file note; the door test itself is not claimed to pass.

- **ASKS.** The brief's common audit for my own just-landed row
  `t_2612130447179f6f88`: the note chain claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at;
  READY->LANDED latency; first-try or FIX-rounds; then >= 5 dated sources and
  a ranked fleet lesson (first = do first). Constraints: cite row ids + note
  timestamps, state freeze times, never invent numbers; only this one allocated
  file; sources dated 60 d / 2 y / proven math any age, named.
- **BEST.** Best evidence in order: the landing squash that names the row id
  (`aaf15d8f`, tier M), the 22-squash parent chain around it (tier M, measured
  with 3 interleaved non-allocated commits), the landed wave259 blob and its
  measured Check lines (tier M at squash == HEAD), the brief's relayed
  done seconds for all 22 seats (tier B), and the land-gate code for what
  SEEN/READY/FIX mean (tier M-text). The brief's relayed READY second for
  git14 (04:01:54Z) is tested against the row-id filing decode before use and
  refuted as this row's own, so git14's own READY instant is graded NIC and
  bounded, never pointed. This extends the seat's own chain (wave239 ->
  wave247 -> wave251 -> wave255 -> wave259 -> this wave263 audit).
- **DATA.** Subject filed 2026-12-13T04:47:17Z (D) -> own READY instant NIC,
  bounded (04:47:17Z, 05:27:28Z) by filing and squash, tighter
  (05:04:34Z, 05:27:28Z) by the payload's own wall-clock freeze (P) ->
  squash `aaf15d8f...` 05:27:28Z (M) -> done 05:36:24Z (B); legs
  filed->squash 2411 s, squash->flip 536 s, filed->done 2947 s (all D on the
  labelled tiers); the brief-relayed 04:01:54Z gives filed->READY -2723 s and
  a pseudo READY->done of 5670 s, longer than the row's whole life — refuted
  (D+B, E3). Wave263: 22 allocated squashes 05:26:03Z-05:32:19Z (M, span
  376 s, 3 interleaved non-allocated commits), 22 flips 05:34:45Z-05:37:33Z
  (B, span 168 s); relayed READY seconds split 6 plausible (05:10:31Z-
  05:12:49Z, READY->done 1410-1454 s median 1430 s) and 16 impossible
  (filed->READY -2199 s to -3134 s) (D on B+M).
- **PLAN.** Stand-down measured; write this one file on the seat template
  (wave259 section order, wave263-cohort table); evidence table per leg with
  tiers, the refuted READY relay graded honestly; wave263 table for the 22
  allocated seats only, relayed READYs marked plausible/impossible before any
  latency; spans before seat lags; READY->LANDED point-valued only where the
  relay survives the filing bound, else bounded; first-try as a bounded
  negative; >= 5 dated sources; ranked conclusion with criteria stated before
  scoring; run the brief CHECK, the freshness tool and the full suite, fill
  measured outputs in, commit only this file.
- **DONE-10/10.** (1) Stand-down measured red-first, no stand-down. (2)
  Evidence table covers claim -> SEEN -> READY -> LANDED with per-leg tiers
  and the full 40-hex landed sha, the impossible relay named. (3)
  READY->LANDED bounded for git14 (no point value exists in evidence), point-
  valued (536 s) for squash->flip, identity filed->squash + squash->flip =
  filed->done closing. (4) First-try stated as first-try-in-evidence with hub
  FIX history NIC. (5) >= 5 dated sources inside their classes, freshness
  exit 0. (6) Ranked conclusion, criteria first, first = do first, plus a
  first executable step. (7) Freeze times stated per clock (B/M/D never mixed
  silently). (9) `git status` shows only this file added by this row; the
  harness `opencode.json` edit never staged. (10) Full suite green, last line
  recorded; READY line carries branch/sha + CHECK output. (Item 8 is the
  brief CHECK's own output, recorded in the Check lines below.)

## Question

For row `t_2612130447179f6f88` (git14, SL-GOAL fill25, flipped 05:36:24Z): what
is the full claim -> SEEN -> READY -> LANDED chain with timestamps and the
LANDED sha; what are the READY->LANDED latency numbers and the filing->done
split; was the row first-try or did it take FIX rounds; and what ranked fleet
lesson follows?

Answer in its own terms: git14's own READY->done is **not point-valued in
evidence** — the brief relays 04:01:54Z, which predates the row's filing
(04:47:17Z, tier D) by 2723 s and is exactly the READY second of the payload's
subject row `t_261213034216627b2f` (`studies/git14-wave259-landing-1212.md:204`,
tier M-text), so it is graded refuted-as-own and the own READY instant is NIC,
bounded to (04:47:17Z, 05:27:28Z) by filing and squash (2411 s filed->squash). What is point-valued:
squash->flip **536 s** (squash tier M 05:27:28Z, flip tier B 05:36:24Z);
filed->done 2947 s decomposes as 2411 s filed->squash + 536 s squash->flip
with no remainder. Wave-wide, the same relay defect hits **16 of 22 seats**
(every fill25/fill23/fill10b seat relayed a READY before its filing); the 6
plausible relays (git11, git16, git17, git23, git29, git42) sit at READY
05:10:31Z-05:12:49Z with READY->squash 874-932 s, so any pooled wave263
READY->done median mixes 6 real legs with 16 inherited subject legs and
describes neither; and there is no FIX round in evidence — one squash names
the row, no FIX is relayed for it in the brief.

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git14-wave259-landing-1212.md`
  at `aaf15d8f` (tier M, read this run): its Check record (`:396-421`) carries
  measured values (brief CHECK `39`, freshness `dated=10` oldest 2026-12-09
  reference 2026-12-13, suite `5093 passed, 4 skipped, 312 xfailed`) and its
  READY stanza (`:425`) names builder sha `9d82373946397c0ac16c5162b091bef8a9ba2bbf`
  (unreachable here, E6). Its wave table (`:190-214`) is the source of the
  subject READY seconds this brief re-relays for 11 of the 22 seats (E3/F1).
- `studies/git14-wave259-landing-1212.md:298-337` (tier P): this seat's ranked
  rules 1-3 — split by READY cohort before pooling, print the spans, relay
  READY at and sha12. Wave263's brief still prints no spans, and its READY
  relay is worse than wave259's: wave259 relayed 25 of 25 true subject READYs
  for its own audited rows; wave263 relays 6 of 22 own READYs and 16 subject
  READYs re-labelled as the replacement rows' own. Rules 2-3 are carried
  below, not claimed done; rule 1's cohort split is superseded this wave by
  the stronger valid/invalid relay split (F1).
- `studies/git14-wave259-landing-1212.md:159-172` (tier P): the evidence-table
  form and the tier key this audit extends leg-for-leg (E1-E10 below).
- `studies/git14-wave255-landing-1212.md` (chain predecessor, tier M-text):
  the span-before-lag order and the ranked form both carried forward here.

## Evidence table — audited row `t_2612130447179f6f88` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-13 unless stamped) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity / filing | `t_2612130447179f6f88`, git14, SL-GOAL fill25; filed 04:47:17Z (row-id digits `261213044717`) | D (+M squash subject) | the row and its filing second from the id and the commit that names it | the claim second (hub, NIC) |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no instant relayed by this brief or found in clone for this row; the brief relays BURST-404 -> mirror legs only for git16/git17/git29/git42 (fill7e) | NIC | an honest negative: this row's pre-squash life (2411 s, E8) cannot be split into claim/wait/work | any BURST class, mirror or pulse instant, or stall split |
| E3 | SEEN + READY at / by / sha | brief relays 04:01:54Z (at only, no sha for git14) — REFUTED as own: filing is 04:47:17Z (E1), so filed->READY = -2723 s (D); 04:01:54Z is the subject row `t_261213034216627b2f`'s READY (`studies/git14-wave259-landing-1212.md:1,165,204`, P); own READY instant held by no source in clone, bounded below; mechanism: a SEEN before the newest READY and no FIX after it is required (`superleader/land_gate.py:110-115`) | B-relay refuted (D) + NIC (own instant/sha) | the relay is a subject field copied onto the replacement row, not this row's note | the own READY second, its sha, or its text; note `at` is dropped by `notes_of` (`burst/supervisor.py:102-106`) |
| E4 | Landed squash | `aaf15d8f963aa7dba59a5e2b8bd49cc6d9e9aaf0`, parent `2ebede2d8f837ca6dbf1a536f881d999870efbdf` (git42, position 12), child is interleaved `31797ca9b085…` (SL-PLAN git9), committer 2026-12-13T00:27:28-05:00 = 05:27:28Z, 1 file / +431 -0 (`studies/git14-wave259-landing-1212.md`), subject `SL-GOAL study git14-wave259-landing-1212 [fill25] (burst agent git14, row t_2612130447179f6f88)` | M | the landing identity, its second, and the row-id pairing | the builder tip bytes behind the READY (NIC, E3/E6) |
| E5 | Squash equivalence | blob `8da11e70b9b51734e9476a9902aa6bd6fad2ff5b` at `aaf15d8f` == blob at HEAD for the wave259 file (measured this run) | M | the lander squashed exactly the landed bytes; nothing changed after landing | equality against the pre-squash builder bytes (NIC) |
| E6 | Payload check-state + READY sha | the landed blob's Check record carries measured values (brief CHECK `39`, freshness `dated=10`, suite `5093 passed, 4 skipped, 312 xfailed` at `studies/git14-wave259-landing-1212.md:396-421`); its READY sha `9d82373946397c0ac16c5162b091bef8a9ba2bbf` (`:425`) is unreachable here (`git cat-file -t` fatal, measured this run); the audited row id is spelled at `:8,172,343,425` (measured hit set) | M + B-text (payload) | this row followed the measured-checks prescription then cited a builder sha the clone cannot resolve | the builder sha's bytes or second (NIC) |
| E7 | LANDED note / done_at | 05:36:24Z; the note's own sha is hub-side | B (this brief) | the flip second on the hub clock; squash->flip lag 536 s (D on M+B) | the LANDED note text/sha in clone (NIC) |
| E8 | Latencies | filed->squash 2411 s; squash->flip 536 s; filed->done 2947 s (49 m 07 s); own READY->done bounded (536 s, 2411+536 s] i.e. READY in (04:47:17Z, 05:27:28Z), narrower (05:04:34Z, 05:27:28Z) after the payload freeze (P at `studies/git14-wave259-landing-1212.md:42-44`); pseudo legs from the refuted relay: filed->READY -2723 s, READY->done 5670 s | D on B+M (+P bound) | every quotable leg is a point value or an honest bound; 2411 + 536 = 2947 closes exactly | any point READY->LANDED value for this row (NIC instant, E3) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names this row (`git log --all --grep=t_2612130447179f6f88` = 1, `aaf15d8f`), and the same measured count holds for every other allocated row (n=1 each, this run); this brief relays no FIX and no BURST for git14; the land gate holds unless the newest READY has SEEN before it and no FIX after it (`superleader/land_gate.py:110-115,134-143`) | M + B | first-try-in-evidence: a bounded negative for a FIX round after READY | a hub FIX note with no git trace (NIC); a FIX-after-READY would need a new READY, and none is evidenced |
| E10 | This row's own chain | fill22c row `t_261213054406c4f778` filed 05:44:06Z (D), 182 s after probe 2 (B) and 462 s after the audited flip (B); worktree branch `burst/t_261213054406c4f778` at HEAD `068963b1...` (M) | D + B + M | the replacement lag for the handoff | this row's future landing (not at this freeze) |

## Wave263 position — the 22 allocated seats, one near-consecutive chain, two relay classes

Tier M squash stamps from this clone (converted from `-05:00`), tier B `done_at`
and relayed READY seconds from this brief, tier D filed seconds from row-id
digits and verdicts. Lags are D on those labelled inputs. The 22 allocated
squashes run 05:26:03Z-05:32:19Z in one parent chain with exactly 3 interleaved
non-allocated commits: `de14105` (git4 wave256, fill22b) and `1913b88b`
(SL-PLAN git2) between positions 10-11, and `31797ca9` (SL-PLAN git9) between
positions 13-14 (all tier M, per-seat parent check). Relayed READY is graded
**OK** when filed <= READY < squash (point-valued legs shown) and **IMP** when
READY < filed, which no own note can satisfy (legs suppressed, `-`). The brief
relays a READY sha12 for git11, git12, git16, git20 and git23 only (5 of 22);
git12's and git20's are their subjects' shas (wave259:147-148, tier P).

| Pos (squash order) | Seat | Row id | Squash (M) | Squash UTC | Filed (D) | Relayed READY (B) | Verdict | done_at (B) | R2S s | S2F s | R2D s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | git11 | `t_261213044712759cb2` | `b25942e6eca4` | 05:26:03Z | 04:47:12Z | 05:10:31Z | OK | 05:34:45Z | 932 | 522 | 1454 |
| 2 | git29 | `t_2612130410229683fc` | `5a0a422eb239` | 05:26:14Z | 04:10:22Z | 05:10:47Z | OK | 05:34:56Z | 927 | 522 | 1449 |
| 3 | git16 | `t_261213041018441ccf` | `1adf4f979ce4` | 05:26:21Z | 04:10:18Z | 05:10:58Z | OK | 05:35:02Z | 923 | 521 | 1444 |
| 4 | git15 | `t_261213044720171f78` | `c255ac3d8e14` | 05:26:26Z | 04:47:20Z | 03:59:46Z | IMP | 05:35:09Z | - | 523 | - |
| 5 | git12 | `t_26121304471483fad5` | `82e44d6a9427` | 05:26:38Z | 04:47:14Z | 03:56:04Z | IMP | 05:35:14Z | - | 516 | - |
| 6 | git20 | `t_261213044725155f66` | `6176dfeb5720` | 05:26:45Z | 04:47:25Z | 03:56:19Z | IMP | 05:35:19Z | - | 514 | - |
| 7 | git23 | `t_26121304545490f3ed` | `34b338c72a3b` | 05:26:48Z | 04:54:54Z | 05:11:51Z | OK | 05:35:24Z | 897 | 516 | 1413 |
| 8 | git17 | `t_261213041020ae708b` | `73d5dae19127` | 05:26:54Z | 04:10:20Z | 05:11:56Z | OK | 05:35:32Z | 898 | 518 | 1416 |
| 9 | git22 | `t_26121304472832f0a0` | `9034843d3339` | 05:27:03Z | 04:47:28Z | 04:10:49Z | IMP | 05:35:38Z | - | 515 | - |
| 10 | git32 | `t_26121304473328c672` | `7cad736bbaf8` | 05:27:05Z | 04:47:33Z | 03:55:51Z | IMP | 05:35:44Z | - | 519 | - |
| 11 | git35 | `t_261213044737377d65` | `ba6181b50801` | 05:27:18Z | 04:47:37Z | 03:57:05Z | IMP | 05:36:14Z | - | 536 | - |
| 12 | git42 | `t_261213041023703e1b` | `2ebede2d8f83` | 05:27:23Z | 04:10:23Z | 05:12:49Z | OK | 05:36:19Z | 874 | 536 | 1410 |
| 13 | git14 | `t_2612130447179f6f88` | `aaf15d8f963a` | 05:27:28Z | 04:47:17Z | 04:01:54Z | IMP | 05:36:24Z | - | 536 | - |
| 14 | git13 | `t_2612130447168204c7` | `bbc144337bef` | 05:28:54Z | 04:47:16Z | 04:01:01Z | IMP | 05:36:36Z | - | 462 | - |
| 15 | git26 | `t_2612130454595bf942` | `d504b47e7cb9` | 05:29:30Z | 04:54:59Z | 04:15:49Z | IMP | 05:36:43Z | - | 433 | - |
| 16 | git28 | `t_261213045501ebcfd6` | `da576c3411f9` | 05:29:54Z | 04:55:01Z | 04:12:50Z | IMP | 05:36:52Z | - | 418 | - |
| 17 | git25 | `t_261213045457c532d1` | `56bdbbc84ad9` | 05:30:15Z | 04:54:57Z | 04:13:28Z | IMP | 05:37:00Z | - | 405 | - |
| 18 | git19 | `t_2612130447248789dc` | `50e6bffcf525` | 05:31:01Z | 04:47:24Z | 03:55:34Z | IMP | 05:37:11Z | - | 370 | - |
| 19 | git27 | `t_261213044730684f3d` | `d933058ee26e` | 05:31:25Z | 04:47:30Z | 03:55:16Z | IMP | 05:37:17Z | - | 352 | - |
| 20 | git30 | `t_261213045502efdf77` | `c1b461fbd9c1` | 05:31:41Z | 04:55:02Z | 04:12:25Z | IMP | 05:37:22Z | - | 341 | - |
| 21 | git33 | `t_261213044735117407` | `10c151233738` | 05:32:06Z | 04:47:35Z | 03:56:32Z | IMP | 05:37:29Z | - | 323 | - |
| 22 | git24 | `t_261213045456e8f5b1` | `16f4ea083129` | 05:32:19Z | 04:54:56Z | 04:14:44Z | IMP | 05:37:33Z | - | 314 | - |

Derived wave numbers (D on the labelled tiers, quoted before any seat lag):
squash span 376 s, flip span 168 s, span difference 168 - 376 = **-208 s**.
By relay class: OK (n=6, git11/git29/git16/git23/git17/git42): READY span 138 s,
READY->squash 874-932 s (58 s range), READY->done 1410-1454 s median 1430 s,
filed->READY 1017-3746 s (the four fill7e seats carry the BURST-404 mirror wait,
3625-3746 s). IMP (n=16): filed->relay ranges -3134 s to -2199 s; 11 of the 16
relayed seconds match the wave259 table exactly seat-for-seat (tier P,
`studies/git14-wave259-landing-1212.md:190-214` measured: git27 03:55:16Z,
git19 03:55:34Z, git32 03:55:51Z, git12 03:56:04Z, git20 03:56:19Z, git33
03:56:32Z, git35 03:57:05Z, git15 03:59:46Z, git13 04:01:01Z, git14 04:01:54Z,
git22 04:10:49Z) and the 5 fill10b relays (04:12:25Z-04:15:49Z) appear in the
wave259b payloads (`studies/git24-wave259b-landing-1212.md` et al., grep hits
this run). Squash->flip falls 522 s -> 314 s across the chain (median 515.5 s;
positions 1-13 hold 514-536 s, positions 14-22 fall 462 s -> 314 s) — the queue
drain the -208 s span difference predicts. Git14 is squash position 13 of 22
(last allocated seat before the second interleave), squash->flip 536 s tied
highest, filed->done 2947 s; its pooled READY->done rank does not exist because
its relay is IMP — the only honest cohort label this wave is OK/IMP, and git14
sits in IMP. These 22 are the allocated zeroed seats, not a claimed complete
wave census.

## Findings

- **F1 (5) The relayed READY field is inherited, 16 of 22 times.** Every IMP
  relay predates its row's filing by 2199-3134 s (D), and 11 match the
  payload-subject READY seat-for-seat in the wave259 table (P); the 5 fill10b
  relays match wave259b subjects the same way. The brief generator copied the
  subject row's SEEN+READY (and for git12/git20 their READY sha12s) onto the
  replacement row. Any latency pooled over the relayed field mixes 6 own legs
  (READY->done 1410-1454 s) with 16 subject legs (pseudo READY->done
  4854-6121 s) and measures the copy, not the landing. Validate
  filed <= READY < squash (row-id decode, tier D) before quoting any
  READY-derived number; grade failures IMP/NIC and bound them.
- **F2 (5) The 6 plausible relays are tight and self-consistent.** READY
  05:10:31Z-05:12:49Z (138 s span), READY->squash 874-932 s, READY->done
  1410-1454 s: a single READY-ordered landing cohort with no outlier. Four of
  the six carry the brief-relayed BURST-404 -> mirror leg (git16/git17/git29/
  git42, filed->READY 3625-3746 s) and two do not (git11 1399 s, git23 1017 s),
  yet all six converge to the same READY->squash band — the mirror wait is
  absorbed pre-READY and never reaches the lander queue. Score the mirror leg
  on filed->READY, the landing leg on the OK class only.
- **F3 (4) Span difference -208 s, flip lag drains in two plateaus.** Squash
  span 376 s compresses to flip span 168 s; squash->flip holds 514-536 s for
  positions 1-13 then falls 462 s -> 314 s for positions 14-22. Quoting seat
  squash->flip ranks without the span difference reads one queue drain as 22
  seat verdicts (the -37 s wave259 form, now larger). Print squash span, flip
  span and span difference on the brief before any seat lag.
- **F4 (4) Git14's own READY is bound-only, and its builder sha is a ghost.**
  No source in clone gives this row's READY second (E3: NIC) or a resolvable
  builder sha (E6: `9d823739...` fatal on `cat-file`); the payload's READY
  stanza therefore cannot be replayed, only the squash subject + blob anchor
  identity (E4/E5). The honest READY->done statement is the bound
  (536 s, 2947 s], with the payload-freeze bound trimming it to
  (536 s, 1910 s] (P+D). A READY sha that does not resolve must be graded NIC
  wherever it is relayed — 5 of 22 this wave, git14's included by absence.
- **F5 (3) First-try-in-evidence, 22 of 22.** Exactly one commit names each
  allocated row (M, measured this run); no FIX is relayed for any of them in
  the brief. Bounded negative over git + brief; hub FIX history NIC (E9).
- **F6 (3) One chain, three interleaved squashes.** Positions are
  parent-consecutive except for `de14105` (git4 wave256 fill22b), `1913b88b`
  (SL-PLAN git2) and `31797ca9` (SL-PLAN git9) — leftovers of adjacent sweeps
  landing inside the same lander run, not wave263 seats. Chain-completeness
  claims must count them (22 allocated + 3 interleaved = 25 commits,
  `b25942e6` parent is the pre-cohort head).
- **F7 (2) READY sha relay regressed to subject shas.** 5 of 22 seats relay a
  sha12; git12's `1fc2c0d5987f` and git20's `bebf41659158` are their subjects'
  READY shas (wave259:147-148, P), so the own-sha relay count is 3 of 22
  (git11, git16, git23 — all in the OK class). Wave259 ranked relaying sha12
  third; adoption is still carried, not closed.

## Ranked conclusion (first = do first)

Criteria stated before scoring, each 1-5: **T** = truthfulness (no IMP relay
pooled, no subject field scored as the row's own, no NIC cell filled); **M** =
measurability next wave (a checker can re-run it on the next fill brief); **C**
= cost (lines/steps to adopt on the brief template or the audit). Total /15,
ties broken toward T.

| Rank | Rule / lesson | T | M | C | Total |
|---|---|---|---|---|---|
| 1 | Validate every relayed READY against the row-id filing decode (filed <= READY < squash) before any latency is pooled; IMP relays are graded NIC/bounded, never averaged (F1) | 5 | 5 | 5 | 15 |
| 2 | Print squash span, flip span, span difference and the OK/IMP split on every fill brief's wave table before any seat lag or rank (F2/F3) | 5 | 5 | 4 | 14 |
| 3 | Relay READY at **and sha12** from the row's own hub note per allocated seat; a subject-inherited or unresolvable sha grades that seat NIC (F4/F7) | 5 | 4 | 5 | 14 |
| 4 | Score legs separately (filed->READY incl. mirror wait, READY->squash on the OK class, squash->flip with its span difference), never a pooled READY->done across relay classes (F1/F2/F3) | 5 | 4 | 4 | 13 |
| 5 | Keep the bounded-negative first-try form (1-commit grep + no relayed FIX, hub history named NIC) (F5) | 4 | 4 | 4 | 12 |

Rank 1 is new this wave and outranks the carried rules on truthfulness alone:
all 16 of its IMP cases need no new data — the filing second is already inside
every row id on the allocation line, so the check is free, and without it
ranks 2-4 are computed over subject legs that were never these rows' notes.
Ranks 2-3 tie on total and on T; rank 2 keeps its wave247 priority (first
charged in this seat's chain, still unprinted four waves on). Rank 3's cost
objection is spent by the 3 genuinely-own shas this brief did relay.

**Winner:** rule 1, validate the relay before pooling. It costs nothing (the
decode is in the row id) and it prevents quoting a wave263 "READY->done
median" built from 16 legs that predate the rows they describe, or scoring
git14 on a 5670 s READY->done for a row that lived 2947 s in total.

**First executable step:** on the next fill brief, add under the allocation
table `relay check: OK n=.. IMP n=.. (filed<=READY<squash by row-id decode)`
computed by the leader from the relayed seconds, red-first: a wave table that
quotes a READY-derived median over IMP relays fails this audit's DONE-10/10
item 3. Print the spans (rule 2) and relay the own READY sha12 for every seat
(rule 3) in the same template edit — wave263's 6 clean relays show both fields
already exist on the correct rows.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:2-8`, reference 2026-12-13)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22c brief (cycle263 replacements) | 2026-12-13 | row `t_261213054406c4f778` brief | data (0 d) | 22 `done_at` stamps, relayed SEEN+READY seconds + 5 READY sha12s, BURST-404 legs for git16/git17/git29/git42, probes 05:38:20Z/05:41:04Z OPEN=0, scoped landed >=1264; E3/E7, wave table |
| S2 | Wave263 squash chain replay | 2026-12-13 | `b25942e6` (git11) -> `aaf15d8f` (git14, full `aaf15d8f963aa7dba59a5e2b8bd49cc6d9e9aaf0`) -> `16f4ea08` (git24), 22 allocated + 3 interleaved (`de14105`, `1913b88b`, `31797ca9`) | tool (60 d) | E4/E5, squash stamps 05:26:03Z-05:32:19Z, blob `8da11e70...` equality, parent chain |
| S3 | The audited payload (this seat's wave259 study) | 2026-12-13 | `studies/git14-wave259-landing-1212.md` at `aaf15d8f`: Check record `:396-421`, READY stanza `:425`, subject READY table `:190-214` | tool (60 d) | E3/E6: subject READY identification; measured checks in the landed blob; +431 -0 |
| S4 | This seat's wave259 ranked rules and evidence form | 2026-12-13 | `studies/git14-wave259-landing-1212.md:159-172,298-337` (evidence legs, rules 1-3) | method (2 y) | F1/F7: rule status in the wave263 brief; template order |
| S5 | Same-family wave259b payloads (fill10b subjects) | 2026-12-13 | `studies/git24-wave259b-landing-1212.md` et al. (`git23/24/25/26/28/30-wave259b-1212.md`), grep hits for 04:12:25Z-04:15:49Z | method (2 y) | F1: the 5 fill10b IMP relays identified as subject READYs |
| S6 | Supervisor notes handling | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), last touch `d5cdeba7` | method (2 y) | E3/E9 mechanisms; provenance tiers |
| S7 | Land gate decision rule | 2026-12-09 | `superleader/land_gate.py:110-115` `decide()`: newest READY, SEEN before it, no FIX after it; sha check `:139-143` | tool (60 d) | E9/F5 first-try grading |
| S8 | Row-id decode convention | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148` (last touch `ba08c52`): first-12-digits YYMMDDHHMMSS UTC | method (2 y) | E1/E8/E10 filing seconds; F1 validation bound |
| S9 | Study freshness checker (thresholds + output format) | 2026-12-10 | `tools/study_freshness_check.py:2-8` (commit `1a4a4c6`) | tool (60 d) | age classes; CHECK lines below |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven math (flagged, any
age, not counted): interval subtraction on one named clock; leg-share =
leg / total; span difference = flip span minus squash span; median/range of
labelled lags within a named relay class; the 2411 + 536 = 2947 identity;
row-id decode by fixed field offsets; the filed <= READY < squash bound.

## Risks and open questions

- Git14's own READY instant and every IMP seat's own READY instant are NIC
  (E3/F1/F4): if hub notes were ever exported into the clone, the 16 bounded
  legs would point-value and rule 1 could be re-checked seat by seat; until
  then no OK-class membership beyond the filed bound is written.
- The subject-inheritance mechanism (F1) is inferred from exact second
  matches (11 measured seat-for-seat, 5 by grep presence in wave259b
  payloads), not from the brief generator's code, which is not in this clone;
  a generator that deliberately relayed subject legs for context would still
  violate the allocation line's own-note semantics as graded here.
- First-try (E9/F5) is a bounded negative over git + this brief; a hub FIX
  note with no git trace would overturn it and is NIC by construction
  (`notes_of` drops `at`, `burst/supervisor.py:102-106`).
- The OK/IMP split is read from the row-id decode and the relayed seconds in
  this brief; if the lander itself keyed on the relayed (subject) READY
  seconds, the split is an audit rule, not a lander rule — stated as such,
  never as lander code.
- Ranked rules from wave247/wave251/wave255/wave259 remain unadopted in this
  brief (no spans printed, own sha12 on 3 of 22) (F3/F7); if the template is
  edited, this study's wave table is the before-state.
- The kit's FIRST-GO check tool (`tools/test_study_door.py`) does not exist
  in this checkout (measured: `ls tools/` shows only
  `study_freshness_check.py`); this row rides the in-file STUDY note above,
  the same ride as the seat's wave247, wave251, wave255 and wave259 precedents.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- READY remainder pending lander at last scan: ~28 claimed READY (incl. the
  git1/git4/git5 second-row flips 05:19:44Z-05:20:33Z era + git37) — may
  sweep any moment; context only, this study touches none of them.
- BURST rows claimed/todo on the 404-mirror (fill1l seat git21 + fill7e
  mirrors): this brief is readable, so no BRIEF-MIRROR wait was taken.
- Scoped landed >=1264 (cycle263) — context only; this study adds no count.

## FILES

`studies/git14-wave263-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the final
content of this file in this clone (reference date 2026-12-13 throughout):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git14-wave263-landing-1212.md` -> 35 (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git14-wave263-landing-1212.md --today 2026-12-13` ->
  `studies/git14-wave263-landing-1212.md: dated=10 oldest=2026-12-09
  reference=2026-12-13` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git14-wave263-landing-1212.md` -> 0
  commits before this write; brief CHECK and freshness both exit 2 on the
  absent file (red first, recorded above, 2026-12-13).
- Subject identity: `git show -s aaf15d8f` -> committer
  2026-12-13T00:27:28-05:00 = 2026-12-13T05:27:28Z, parent `2ebede2d...`,
  1 file / +431; blobs at `aaf15d8f` and HEAD both
  `8da11e70b9b51734e9476a9902aa6bd6fad2ff5b`; `git log --all
  --grep=t_2612130447179f6f88` -> 1 line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 144.81s (0:02:24)` (exit 0; this study adds one markdown file and
  changes no code).
- git status: only this studies file added by this row; the harness's own
  uncommitted `opencode.json` rewrite (present since before this row's first
  edit) is never staged.

## READY

READY: branch `burst/t_261213054406c4f778`; sha `e377ebed0533d7a42c1918b1a053e348c1bf07e8` —
the commit that first added this file alone (one file). A restatement commit
replaces the placeholder sha only, adding no dated line, so the counts stand,
and unlike the audited payload's READY sha the quoted sha resolves in-clone
(the restatement names its parent commit).

CHECK output (measured this session): brief CHECK 35 >= 5 required;
freshness exit 0 (`dated=10`, oldest 2026-12-09); full suite
`5093 passed, 4 skipped, 312 xfailed` (exit 0).
