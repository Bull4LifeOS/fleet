# git11 wave259 landing 1212: audited row t_26121303565971f03b — SEEN+READY 2026-12-13T04:09:33Z (brief tier B) -> squash `66df483` 04:26:56Z (git tier M) -> done 04:30:35Z (B): READY->done 1262 s point (1043 s queue + 219 s flip), 17th of 25 in READY, squash and done orders alike, READY span 976 s compressing to a 110 s squash span and a 73 s done span, first-try in the bounded squash-form sense at this freeze — with the READY span pooling two filing cohorts (fill23, 15 seats; fill22b, 10 seats) split by a 420 s gap, and no builder ref surviving in this clone for the audited row

Study date: 2026-12-13
Seat: git11 · Audited row: t_26121303565971f03b (SL-GOAL fill22b; its payload is
`studies/git11-wave256-landing-1212.md`) · This (fill25) row: t_261213044712759cb2
Slug: `git11-wave259-landing-1212` · File: `studies/git11-wave259-landing-1212.md`
Vehicle landed by the audited row: `studies/git11-wave256-landing-1212.md` (squash
`66df4831c529237a463302b77ec66e614f571584`, parent
`fa3c44acd70bff784b44bb948633ef58e0e25228`, tree
`768aae84154d5b4e997c1d4c0009ae9ef465ddd9`, 1 file +362 -0, tier M)

FILES: `studies/git11-wave259-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git11-wave259-landing-1212.md` -> No such file before this row's first
write (measured this run); `git log --all --oneline -- studies/git11-wave259-landing-1212.md`
-> 0 lines (measured this run). No row landed this slug first, so nothing is stood
down and this file is written. (Other seats' wave259 audits may exist on their own
branches in `--all`, never under this slug; that is checked, not assumed.)

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill25 brief — the burst_lander landed git rows
  (`done_at` 2026-12-13T04:29:42Z-04:30:55Z), zeroing the twenty-five allocated
  seats; leader probes 2026-12-13T04:42:03Z and 04:44:14Z identical zero-set,
  OPEN=0 each; scoped landed >=1229 (cycle259); restores open >=50 and every-seat >=1.
  Its allocation relays the audited row's SEEN+READY at 04:09:33Z with done
  04:30:35Z [fill22b], and the other twenty-four seats' SEEN+READY and done pairs
  (all 25 relay a READY second this cut; three also relay a READY sha12 — git12
  `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075`).
- Repo freeze (tier M): this worktree HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` measured this run; the audited squash
  `66df483` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured
  this run).
- Wall-clock freeze (tier M, `date -u`): 2026-12-13T05:03:41Z, read this session
  before the first content edit to this file. The fleet study date stays 2026-12-13
  (the recent `-1212` studies in this tree use 2026-12-13 under a `-1212` slug).
- Subject clocks: filed 2026-12-13T03:56:59Z (tier D, row-id decode
  `261213035659`); SEEN+READY 2026-12-13T04:09:33Z (B); squash committer
  2026-12-13T04:26:56Z (M, converted from `2026-12-12T23:26:56-05:00`); done
  2026-12-13T04:30:35Z (B); probes 04:42:03Z + 04:44:14Z (B); this row filed
  2026-12-13T04:47:12Z (D, decode `261213044712`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
ancestor check). **B** = brief-relayed hub clock (no live board read is claimed; hub
note instants are not in this clone — `notes_of` drops `at`,
`burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits after `t_`
as YYMMDDHHMMSS UTC). **P** = quoted by a landed payload in this clone. **NIC** = not
in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls tools/`
holds only `study_freshness_check.py`), so this 5-part note ships inside the row's
only file, as in `studies/git11-wave256-landing-1212.md:55-102`. No claim is made
that the named door test passes; the operative checks are the brief CHECK, the
freshness tool and the full suite.

- ASKS: audit this seat's just-landed row t_26121303565971f03b (brief: SEEN+READY
  04:09:33Z, done 04:30:35Z) [fill22b]: its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha -> LANDED note
  sha/at, the READY->LANDED latency, first-try or FIX rounds, its place in the
  wave259 drain of twenty-five seats, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit-of-audit chain (the audited row wrote
  `studies/git11-wave256-landing-1212.md`, which audited the fill22 predecessor)
  and its queue/flip split, updated to this cut's n=25. What is new here: every
  seat relays a READY second (25 of 25 point-valued, against 20 of 22 last cut);
  the READY span pools two filing cohorts — fill23 (15 seats, READY
  03:55:16Z-04:01:54Z) and fill22b (10 seats, READY 04:08:54Z-04:11:32Z) — split by
  a 420 s gap, with queue medians 802 s apart; the squash span tightens to 110 s
  (against 306 s last cut); and no builder ref survives in this clone for any seat
  checked, so the builder tip regressed to NIC where last cut it was recoverable.
- DATA: (a) brief clocks (B): SEEN+READY 04:09:33Z, done 04:30:35Z, sweep window
  04:29:42Z-04:30:55Z (from the 25 allocations' done seconds), probes
  04:42:03Z/04:44:14Z OPEN=0, scoped landed >=1229 cycle259, plus the other
  twenty-four allocations' READY and done seconds and the three relayed READY
  sha12 values; (b) measured in this clone (M): squash `66df483` (parent
  `fa3c44ac`, tree `768aae84`, author == committer = fleet identity in git
  metadata, both 2026-12-12T23:26:56-05:00 = 2026-12-13T04:26:56Z, 1 file +362),
  blob at squash == blob at HEAD (`649f3f57acc4`, see E7), ancestor exit 0, no
  surviving builder ref for the audited row (`git show-ref` names none, measured
  this run), raw and squash-form `--grep` both exactly 1 hit for every one of the
  25 rows at the 2026-12-13T05:03:41Z wall freeze (E8); (c) the other twenty-four
  squashes read the same way by row id (wave table below, tier M).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave259 table for the 25 allocated seats (READY B, squash M, done B), in
  squash order, split by filing cohort; (4) latency decomposition (filing / queue /
  flip legs, span differences, cohort split); (5) first-try bounded negative in
  squash form with its grep freeze; (6) sources; (7) ranked lessons; (8) CHECK,
  freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave259
  table (25 seats, squash seconds git-measured, READY point-valued 25/25),
  latencies point-valued (1043 s / 219 s / 1262 s / 2016 s), cohort split measured,
  10 dated sources, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill22b row t_26121303565971f03b posted SEEN+READY at 04:09:33Z and landed in
wave259 at 04:30:35Z, one of twenty-five seats zeroed in a 73 s sweep window. What
does its note chain prove, what did READY->LANDED cost, was it first-try or FIX
rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 1262 s as a *point value* (READY->squash
1043 s + squash->flip 219 s) — not a seat-speed reading: this row is 17th of 25 in
READY, squash and done orders alike. READY seconds spread over 976 s collapse
through a 110 s squash span into a 73 s done span (span difference -903 s); but
the 976 s pools two filing cohorts split by a 420 s gap (fill23 queue median
1782 s against fill22b 980.5 s), so the pooled READY span and median describe
neither cohort. And there is no FIX round and no relayed stall for this row at
this freeze in squash form (F4) — while no builder ref survives in this clone, so
the READY sha12 for this row stays NIC (F6).

## Evidence table — audited row t_26121303565971f03b

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:56:59Z (row-id digits `261213035659`) | D | the row existed from that instant | when git11 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | ordering only; no seconds for this row in the brief allocation or in this clone (board not in clone) | B ordering + NIC seconds | the chain form the fleet uses before SEEN (`notes_of` keeps `by`+`note`, drops `at`, `burst/supervisor.py:102-106`) | any claim, mirror or pulse second; the claim->work split |
| E3 | SEEN + READY at | 2026-12-13T04:09:33Z | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha = `git rev-parse HEAD` truncated to 12 at `:532,538`) | the pytest tail text or agent/model seconds on the SEEN note |
| E4 | READY sha / builder tip | NIC for this row: `git show-ref` in this clone names no ref for `burst/t_26121303565971f03b` (measured this run) and the brief allocation relays no READY sha12 for git11; the payload's own READY stanza defers the sha to the row note (`studies/git11-wave256-landing-1212.md:353-358`) | M (absence) + NIC (value) | the builder tip is *not* recoverable this cut — a regression against the predecessor cut, where the origin ref survived (wave256 E4) | that any relayed sha12 equals the builder tip; for git12/git20/git47 the brief's READY sha12 (`1fc2c0d5987f` / `bebf41659158` / `44840c12a075`, B) is a different labelled clock from their squash shas (E5), never to be pooled with them |
| E5 | Landed squash | `66df4831c529237a463302b77ec66e614f571584`, parent `fa3c44acd70bff784b44bb948633ef58e0e25228`, tree `768aae84154d5b4e997c1d4c0009ae9ef465ddd9`, author == committer = fleet identity in git metadata, both 2026-12-12T23:26:56-05:00 = 2026-12-13T04:26:56Z, 1 file +362 -0 (`studies/git11-wave256-landing-1212.md`) | M | the row's payload, identity and single file; exactly one squash-form landing names this row id | the builder head (lander-rewritten; E4 names no surviving builder tip this cut) |
| E6 | LANDED note / done_at | sha `66df483`, at 2026-12-13T04:30:35Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 219 s, inside the 04:29:42Z-04:30:55Z sweep window | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `649f3f57acc4a019e214653b91fc755a84d5fca6` at `66df483` == blob at HEAD for the wave256 file; ancestor exit 0 | M | the lander squashed exactly what the current main carries for this path; nothing was lost after landing | equality against the builder's pre-squash bytes (builder tip NIC, E4) |
| E8 | First-try / FIX | raw `--grep` for the row = 1 hit at the 2026-12-13T05:03:41Z freeze (the squash alone; no builder commit naming the row id survives in `--all` here); squash-form filter (subject carries `(burst agent`) = exactly 1. Every one of the 25 wave259 rows shows the same shape this run: raw 1, squash-form 1. This brief relays no FIX and no stall/BURST attempt for git11 | M + B | a bounded negative for a FIX round after READY at this freeze (the gate holds on FIX-after-READY, `superleader/land_gate.py:110-117` `decide()`) — freeze-stamped, because the raw count is a property of which refs this clone fetched, not of the row's history (F4) | a hub FIX note with no git trace; any failed attempt before the SEEN note; the count at any later freeze or in a clone holding the builder refs |
| E9 | Latencies (subject) | filing->READY 754 s; READY->squash 1043 s; squash->done 219 s; READY->done 1262 s (21m02s); filing->done 2016 s (33m36s); pre-READY share 37.4%, READY->done share 62.6% | B + D + M | every leg is a point value (READY and done relayed, squash measured) | the split of filing->READY into claim/work/wait (NIC, E2) |
| E10 | Wave position (n=25) | READY span 976 s (25 known: 03:55:16Z-04:11:32Z, in two cohorts — fill23 03:55:16Z-04:01:54Z span 398 s, then a 420 s gap, then fill22b 04:08:54Z-04:11:32Z span 158 s) -> squash span 110 s (04:25:33Z-04:27:23Z, all 25) -> done span 73 s (04:29:42Z-04:30:55Z, all 25); git11 is 17th of 25 in READY, squash and done orders; queue (n=25) 951-1817 s median 1530 s (fill23 median 1782 s, fill22b median 980.5 s), flip (n=25) 212-249 s median 234 s, total (n=25) 1163-2066 s median 1764 s (fill23 median 2022 s, fill22b median 1194 s) | B + M | the sweep compresses spans (-866 s into squash, -37 s into flip, -903 s overall) and git11's legs are its 17th position, not a speed | any per-seat speed ranking from these legs (position is set by the READY second and the filing cohort) |
| E11 | Refill leg (this fill25 row) | done 04:30:35Z -> probe 04:42:03Z (688 s, OPEN=0) -> probe 04:44:14Z (131 s later, OPEN=0) -> this row filed 2026-12-13T04:47:12Z (D) = 997 s after done, 178 s after probe 2 | B + D | the fill25 wave was filed 178 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave259 table — the 25 allocated seats (READY B, squash M, done B)

Squash seconds are the committer stamps of the single squash-form commit naming
each subject row id (subject carries `(burst agent`), converted to UTC this run;
READY and done seconds are the brief relays. Queue = squash - READY; flip =
done - squash; total = done - READY. Rows in squash order — which is also the
done order for all 25 seats (verified this run). Every seat relays a READY
second this cut, so every queue and total is point-valued (n=25, no NIC legs).
The audited seat is the git11 row.

| Pos | Seat | READY (B) | Squash (M) | Done (B) | Queue | Flip | Total | Squash sha12 |
|---:|---|---|---|---|---:|---:|---:|---|
| 1 | git27 | 03:55:16 | 04:25:33 | 04:29:42 | 1817 | 249 | 2066 | `c4d3a9161f97` |
| 2 | git19 | 03:55:34 | 04:25:36 | 04:29:45 | 1802 | 249 | 2051 | `bae33271b8a6` |
| 3 | git47 | 03:55:39 | 04:25:39 | 04:29:48 | 1800 | 249 | 2049 | `25ec8af073b4` |
| 4 | git32 | 03:55:51 | 04:25:45 | 04:29:52 | 1794 | 247 | 2041 | `38e1ddd1b392` |
| 5 | git12 | 03:56:04 | 04:25:53 | 04:30:00 | 1789 | 247 | 2036 | `9ba8085b3d44` |
| 6 | git20 | 03:56:19 | 04:26:01 | 04:30:07 | 1782 | 246 | 2028 | `9bf31d6e7d4b` |
| 7 | git46 | 03:56:28 | 04:26:05 | 04:30:11 | 1777 | 246 | 2023 | `19888981ebb6` |
| 8 | git33 | 03:56:32 | 04:26:14 | 04:30:14 | 1782 | 240 | 2022 | `ad849b2cbcf1` |
| 9 | git38 | 03:56:37 | 04:26:20 | 04:30:16 | 1783 | 236 | 2019 | `4bbdce56c048` |
| 10 | git35 | 03:57:05 | 04:26:22 | 04:30:19 | 1757 | 237 | 1994 | `1b0c9e2cd49d` |
| 11 | git40 | 03:57:49 | 04:26:24 | 04:30:21 | 1715 | 237 | 1952 | `9cc539462a82` |
| 12 | git15 | 03:59:46 | 04:26:27 | 04:30:23 | 1601 | 236 | 1837 | `d2c9db86bdaa` |
| 13 | git13 | 04:01:01 | 04:26:31 | 04:30:25 | 1530 | 234 | 1764 | `544e2e410e34` |
| 14 | git45 | 04:01:50 | 04:26:35 | 04:30:28 | 1485 | 233 | 1718 | `834b6c4f3ffd` |
| 15 | git14 | 04:01:54 | 04:26:43 | 04:30:31 | 1489 | 228 | 1717 | `6268c63eaf42` |
| 16 | git44 | 04:08:54 | 04:26:52 | 04:30:33 | 1078 | 221 | 1299 | `fa3c44acd70b` |
| 17 | **git11** | **04:09:33** | **04:26:56** | **04:30:35** | **1043** | **219** | **1262** | **`66df4831c529`** |
| 18 | git36 | 04:09:38 | 04:27:02 | 04:30:38 | 1044 | 216 | 1260 | `bf40ec7aad70` |
| 19 | git18 | 04:10:14 | 04:27:06 | 04:30:40 | 1012 | 214 | 1226 | `050ff9d4fe0e` |
| 20 | git22 | 04:10:49 | 04:27:09 | 04:30:42 | 980 | 213 | 1193 | `2b8bdf02d5ea` |
| 21 | git49 | 04:10:52 | 04:27:11 | 04:30:45 | 979 | 214 | 1193 | `5b6183cabcf2` |
| 22 | git41 | 04:10:52 | 04:27:13 | 04:30:47 | 981 | 214 | 1195 | `e41088853e46` |
| 23 | git21 | 04:11:20 | 04:27:16 | 04:30:49 | 956 | 213 | 1169 | `758ab5524925` |
| 24 | git31 | 04:11:20 | 04:27:18 | 04:30:51 | 958 | 213 | 1171 | `eb18fdcac795` |
| 25 | git39 | 04:11:32 | 04:27:23 | 04:30:55 | 951 | 212 | 1163 | `d1136446fb94` |

Summary (stdlib `datetime` recomputation over the table): READY span 976 s (n=25;
fill23 cohort 398 s over 15 seats, 420 s gap, fill22b cohort 158 s over 10 seats),
squash span 110 s, done span 73 s (span differences -866 s, -37 s, -903 s overall);
queue 951-1817 s (range 866 s, median 1530 s pooled — 1782 s fill23, 980.5 s
fill22b), flip 212-249 s (range 37 s, median 234 s), total 1163-2066 s (range
903 s, median 1764 s pooled — 2022 s fill23, 1194 s fill22b). Git11 (`66df483`,
17th in all three orders) has queue 1043 s, flip 219 s, total 1262 s — second in
the fill22b cohort by READY, mid-pack by position, not by speed. Squash gaps run
2-9 s (110 s over 24 gaps); the flip range is only 37 s because the squash burst
is tight. Two READY ties (git41/git49 at 04:10:52Z, git21/git31 at 04:11:20Z)
resolve in squash order git49 then git41, git21 then git31 — the same order as
the done notes.

## Findings

- **F1 — 17th in every order: position, not speed, at mid-pack.** READY->done
  1262 s = queue 1043 s (READY B -> squash M) + flip 219 s (squash M -> done B)
  (E9). Git11 is 17th of 25 in READY, squash and done orders — the orders are
  identical for squash/done across all 25 seats (wave table). Against the pooled
  medians (queue 1530 s, total 1764 s) git11 is -487 s / -502 s, and against its
  own fill22b cohort medians (980.5 s / 1194 s) +62.5 s / +68 s: which median a
  reader picks decides whether this seat looks fast or slow, which is exactly
  why F2's cohort split comes first. The predecessor cut on this seat (wave256,
  n=22) was last READY-known at 1637 s total; the two must not be pooled — sweep
  size, cohorts and position all differ.
- **F2 — The pooled READY span mixes two filing cohorts 420 s apart.** fill23
  READYs run 03:55:16Z-04:01:54Z (15 seats, span 398 s, queue median 1782 s);
  fill22b READYs run 04:08:54Z-04:11:32Z (10 seats,
  span 158 s, queue median 980.5 s) (E10). The 420 s empty gap between git14
  (04:01:54Z) and git44 (04:08:54Z) is the filing-wave boundary, not a stall.
  The pooled queue median (1530 s) falls in the gap and describes neither
  cohort; total medians split 2022 s vs 1194 s (828 s apart). Any span, median
  or ranking published for this sweep without the cohort split is wrong by
  construction — the split costs one line in the allocation.
- **F3 — Span compression is now mostly the squash burst.** READY over 976 s
  collapse to a 110 s squash span and a 73 s done span (E10, wave table): -866 s
  into squash, -37 s into flip, -903 s overall. Against wave256 (590 s -> 306 s
  -> 77 s) the squash burst itself tightened (110 s, gaps 2-9 s, against 306 s
  there) while the done span held at ~73-77 s. Earliest READY (git27, 03:55:16Z)
  carries total 2066 s (the maximum); the last READY (git39, 04:11:32Z) the
  minimum (1163 s) — a monotone-by-position total, not a seat ranking.
- **F4 — First-try, bounded, squash-form; raw count is a clone property.** At
  the 2026-12-13T05:03:41Z freeze the raw `--grep` for the audited row returns
  exactly 1 hit — the squash — and so does every one of the 25 wave259 rows
  (measured this run). Last cut the same replay returned 2-4 raw hits (builder
  and restatement commits naming the row were present in `--all`); this cut no
  builder commit naming any wave259 row survives here, so raw == squash-form.
  The bounded negative for a FIX round after READY stands in squash form (the
  gate would have held such a landing, `superleader/land_gate.py:110-117`), and
  no brief relays a FIX note for git11 — but a raw count quoted without its
  freeze and its clone's ref set proves nothing about attempts (E8). Keep the
  squash-form filter and the freeze stamp from wave256's rule 1.
- **F5 — Flip is a narrow note-phase leg this cut; pre-READY share swung.** Flip
  ranges only 212-249 s (range 37 s, median 234 s) over squash order
  249,249,249,247,247,246,246,240,236,237,237,236,234,233,228,221,219,216,214,
  213,214,214,213,213,212: non-increasing at 22 of 24 steps, tail plateau
  212-219 s over the last 9 positions. With a 110 s squash span there is little
  burst-gap absorption left to decay (wave256's flip range was 233 s). Filing->
  done is 2016 s, of which filing->READY is 754 s (37.4%) (E9) — against 63.1%
  on this seat's predecessor cut: same seat, next wave, the share moved because
  the filing waves moved. Publish beside the headline, split by cohort, never
  trend it.
- **F6 — Builder leg regressed to NIC; READY sha and squash sha parted.** No
  builder ref survives in this clone for the audited row (`git show-ref` names
  none, E4), against wave256 where the origin ref survived; the brief relays a
  READY sha12 for only 3 of 25 seats (git12, git20, git47), and in each case
  that sha12 differs from the seat's squash sha (`1fc2c0d5987f` vs squash
  `9ba8085b3d44`; `bebf41659158` vs `9bf31d6e7d4b`; `44840c12a075` vs
  `25ec8af073b4`, B+M) — correctly, per the code form (READY sha is the branch
  HEAD at SEEN time, `burst/supervisor.py:532,538`; the squash is the lander's
  rewrite). Recovery of the builder tip this cut depended on the brief relaying
  it for 3 seats and on nothing for the other 22; the squash blob still equals
  HEAD's blob (E7), so the payload is intact, but the artifact is not
  self-contained. READY sha and squash sha remain separate labelled clocks.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (same shape as the wave251/wave256 cuts):
**G** = moves the goal, passing and gain on unseen weeks (kit C6/C14), not more
evidence; **M** = measurability created, or a wrong number prevented, on the next
similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 = new
evidence this cut). Ties break on **G**.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Split every mass-sweep READY span and median by filing cohort before publishing it.** New this cut (F2): fill23 (15 seats) and fill22b (10 seats) READYs sit 420 s apart with queue medians 802 s apart (1782 s vs 980.5 s); the pooled median 1530 s lies in the empty gap and describes no seat. One cohort tag per allocation line (the brief already carries `[fill23]`/`[fill22b]` per seat) prevents a pooled number that is wrong for every seat in the wave. | 3 | 5 | 5 | 5 | 5 | **23** |
| 2 | **Apply the squash-form filter and a freeze stamp to every first-try grep, and label READY sha and squash sha as separate clocks.** Carried from wave256 rule 1, re-proved here from the other side (F4, F6): this cut raw == squash-form (1 hit, all 25 rows) only because no builder refs were fetched — the count is a clone property. And the three brief-relayed READY sha12 values all differ from their squash shas; an unlabelled replay reading either as "the sha" manufactures a mismatch or a phantom attempt. | 3 | 5 | 5 | 5 | 4 | **22** |
| 3 | **Publish queue, flip, total and the span differences per mass sweep — never rank seats by READY->done.** Proved a fifth consecutive mass cut: totals run 2066 s (earliest READY, git27) down to 1163 s (last READY, git39) in position order, and git11 (17th everywhere, total 1262 s) sits -502 s from the pooled median and +68 s from its own cohort median — the comparator, not the seat, moves. READY 976 s -> squash 110 s -> done 73 s (-903 s) is the compression to publish. | 3 | 5 | 5 | 5 | 3 | **21** |
| 4 | **Keep the payload self-contained before the first push: builder sha and CHECK outputs in the first pushed bytes.** The builder tip survived zero of 25 seats in this clone this cut (F6, E4) — against wave256 where the ref happened to survive — and the brief relayed a READY sha12 for only 3 seats. Ranked below rule 1-3 only because the squash blob equality (E7) still proves the payload intact; what is lost is the builder clock, not the bytes. | 4 | 4 | 4 | 4 | 3 | **19** |
| 5 | **Keep relaying a READY second for every seat — done this cut, do not regress.** Point-valued 25 of 25 here against 20 of 22 in wave256 (git4/git37 NIC there); every queue leg and median in this cut is n=25. Ranked last because it is already satisfied: the ask is to keep the allocation form and mark any future missing second NIC explicitly rather than silently. | 3 | 4 | 5 | 5 | 1 | **18** |

**Winner: rule 1 (23/25) — DO THIS FIRST: split the READY cohort by filing wave
in every landing study's allocation table.** First executable step: (a) the
wave259 table above is the template — cohort column from the brief's
`[fill23]`/`[fill22b]` tags, cohort span and queue/total medians beside the pooled
ones; (b) the squash-form replay in E8 is unchanged (filter + freeze stamp, rule
2); (c) rules 3-5 are reporting rules on the next landing studies, no code and no
new rule on the lander.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
math any age named. The freshness tool thresholds are 60-day tool / 2-year method
(`tools/study_freshness_check.py:2-8`).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill25 brief (t_261213044712759cb2): audited row t_26121303565971f03b SEEN+READY 04:09:33Z done 04:30:35Z [fill22b]; the other twenty-four allocations' READY and done seconds (all 25 point-valued) and three READY sha12 relays (git12 `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075`); sweep window from the allocations 04:29:42Z-04:30:55Z; probes 04:42:03Z + 04:44:14Z OPEN=0 identical; scoped landed >=1229 (cycle259); READY remainder pending the lander (git23,24,25,26,28,30,34,43,48 + git37 SEEN 04:29:14Z) | 2026-12-13 | data (0d) | E3, E6, E9-E11; wave table READY/done columns; F1-F3 |
| S2 | Landed squash `66df4831c529237a463302b77ec66e614f571584` (`git show -s`/`--stat`/`rev-parse`/`merge-base`, this clone): parent `fa3c44ac`, tree `768aae84`, author == committer 2026-12-12T23:26:56-05:00 = 2026-12-13T04:26:56Z, 1 file `studies/git11-wave256-landing-1212.md` +362 -0, blob `649f3f57acc4` == blob at HEAD, ancestor exit 0 | 2026-12-13 | tool/git (0d) | E5-E8; F4, F6 |
| S3 | Wave259 squash sequence (tool/git, this clone, 2026-12-13): the twenty-four companion squashes read by `git log --all --grep <row id>` per allocated row, filtered to the squash form (exactly 1 each, raw also 1 each this run), committer stamps 04:25:33Z-04:27:23Z converted from -0500; their READY/done relays are S1 | 2026-12-13 | tool/git (0d) | E10; F1-F3, F5; wave table squash column |
| S4 | Subject payload `studies/git11-wave256-landing-1212.md` (Study date line in that file: 2026-12-13): its identity as this row's vehicle at `:4-10`, predecessor latencies at `:134`, READY stanza deferring the sha to the row note at `:353-358` | 2026-12-13 | tool (0d) | E4, E9; F5-F6; audit-of-audit chain |
| S5 | Absence measurement (tool/git, this clone, 2026-12-13): `git show-ref` names no ref for `burst/t_26121303565971f03b`, and `git log --all --grep=t_26121303565971f03b` returns the single squash-form hit `66df483` — no builder commit naming the row survives in `--all` here | 2026-12-13 | tool/git (0d) | E4, E8; F4, F6 |
| S6 | Predecessor method: `studies/git11-wave256-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=22, span compression 590 s -> 306 s -> 77 s, raw-grep decay exhibit (2-4 raw hits per row) and the squash-form replay asked for there | 2026-12-13 | method (0d) | F1, F3-F5; Ranked conclusion criteria; rule 2 |
| S7 | Predecessor method: `studies/git11-wave251-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=22, tiered freeze/evidence form, bounded first-try negative | 2026-12-13 | method (0d) | F1, F5; audit-of-audit chain |
| S8 | Newest-cycle cohort form: `studies/git17-wave255-landing-1212.md` (Study date 2026-12-13): cohort tables, probe->refill legs, replay-proof CHECK form at a fresher freeze | 2026-12-13 | method (0d) | E10-E11; wave table shape |
| S9 | Latency bounds discipline: `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10, `:3`); mass-sweep method `studies/git11-wave247-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=21, flip as mass-sweep note-phase wait | 2026-12-10 | method (3d) | leg framing; F1, F5 |
| S10 | Push-path and gate code plus grep exhibits (tool, this clone, 2026-12-13): `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then `READY <branch> <sha12>` writers); `superleader/land_gate.py:110-117` (`decide()`: newest READY decides, no FIX after it); raw and squash-form `--grep` counts per wave259 row (1 and 1 each for all 25, measured this run); `tools/study_freshness_check.py:2-8` (60-day tool / 2-year method thresholds) | 2026-12-13 | tool (0d) | E2-E3, E8; F4, F6; Ranked rule 2; CHECK |

Dated tally: S1-S10 = 10 dated sources, every tool/data source inside the 60-day
threshold and every method source inside the 2-year threshold at the 2026-12-13
reference. No number above rests on an invented timestamp: hub seconds without a
relay are NIC (E2, E4), and the builder tip absent from this clone is named, never
filled (E4, F6). Stdlib `datetime` arithmetic (proven math, any age, not counted)
produced every delta, span, median and share above.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill25 brief, cited at its 2026-12-13T04:44:14Z probe and never
re-measured: READY remainder pending the lander (git23, git24, git25, git26,
git28, git30, git34, git43, git48, plus git37 SEEN 04:29:14Z) — may sweep any
moment; BURST rows claimed/todo on the 404-mirror (fill22b/fill7e briefs), where a
claimed row whose brief reports 404 waits for BRIEF-MIRROR rather than rebuilding
the brief; scoped landed >=1229 (cycle259). None of these is this row's work and
none is re-counted here.

## Risks

- Hub instants (the READY 04:09:33Z, the done_at 04:30:35Z, both probes, the
  twenty-four companions' relays, scoped landed) are brief-relayed, not read from
  a live board this run.
- The READY sha12 string for the audited row is not in this clone (E4): "first-try"
  is a bounded negative about FIX rounds in squash form at the stated freeze, not
  a push count, and the push count is NIC.
- The raw first-try grep count is a property of this clone's fetched refs (F4):
  a reader in a clone holding the builder refs will get a larger number for rows
  in this wave — the freeze stamp and squash-form filter are what make the count
  evidence.
- Filing instants rest on the row-id decode (S1 allocation ids); the pre-READY
  share inherits that proxy, and its internal split is NIC (E2).
- The two READY ties (04:10:52Z, 04:11:20Z) make positions 20-24 order-dependent
  on the tie-break; git11's position (17th, no tie at 04:09:33Z) is unaffected.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave259-landing-1212.md`
  -> floor >= 5 (Done-when 1); measured output below on the final file state.
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave259-landing-1212.md`
  -> exit 0, no STALE line expected (all sources dated 2026-12-10 or later).
- Replay proofs: `git log --all --grep=t_26121303565971f03b --format='%H %cI %s'`
  (1 line at the 2026-12-13T05:03:41Z freeze: squash `66df483`; see F4);
  `git rev-parse 66df483:studies/git11-wave256-landing-1212.md` ==
  `git rev-parse HEAD:studies/git11-wave256-landing-1212.md`;
  `git merge-base --is-ancestor 66df483 HEAD` (exit 0);
  `git show-ref` names no ref for `burst/t_26121303565971f03b` (E4 absence).
- Suite: `python3 -m pytest -q` -> whole suite green expected; this row adds one
  markdown file and changes no code.

## CHECK output (measured on the final file state; see READY note on the row)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave259-landing-1212.md
38
$ python3 tools/study_freshness_check.py studies/git11-wave259-landing-1212.md
studies/git11-wave259-landing-1212.md: dated=22 oldest=2026-12-10 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 130.16s (0:02:10) (checker sub-agent run: same counts, exit 0)
```

## READY

READY: branch `burst/t_261213044712759cb2`; sha recorded on the row note with the
CHECK outputs above, per Done-when 3 (branch/sha + CHECK output). Subject landed
sha `66df4831c529237a463302b77ec66e614f571584` (git-measured, ancestor of HEAD,
blob-equal); builder tip NIC in this clone (no surviving ref, E4). The
harness-written `opencode.json` modification present in this worktree is outside
this row's FILES and is not staged by this row.

## FILES

- studies/git11-wave259-landing-1212.md (new; the only file this row adds).
