# git11 wave263 landing 1212: audited row t_261213044712759cb2 — SEEN+READY 2026-12-13T05:10:31Z (brief tier B, READY sha12 `0cbf4469448c`) -> squash `b25942e` 05:26:03Z (git tier M) -> done 05:34:45Z (B): READY->done 1454 s point (932 s queue + 522 s flip), 1st of 22 in squash and done orders and 1st of the 6 seats whose brief READY relay does not predate its filing, first-try in the bounded squash-form sense at this freeze — but 16 of the 22 brief READY relays predate their row-id filing decode by 2199-3134 s (predecessor clocks), so any pooled READY span, queue or median over all 22 is NIC, not a number

Study date: 2026-12-13
Seat: git11 · Audited row: t_261213044712759cb2 (SL-GOAL fill25; its payload is
`studies/git11-wave259-landing-1212.md`) · This (fill22c) row: t_2612130544023c1fcc
Slug: `git11-wave263-landing-1212` · File: `studies/git11-wave263-landing-1212.md`
Vehicle landed by the audited row: `studies/git11-wave259-landing-1212.md` (squash
`b25942e6eca476661b3f6388e2baf7fb84249887`, parent
`97ef3ba412f648adc91ab00e4f96507ffaf2abac`, tree
`3575d0cf5b1b83ce9ea8e533a681f4527e0cf6b9`, 1 file +363 -0, tier M)

FILES: `studies/git11-wave263-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git11-wave263-landing-1212.md` -> No such file before this row's first
write (measured this run); `git log --all --oneline -- studies/git11-wave263-landing-1212.md`
-> 0 lines (measured this run). No row landed this slug first, so nothing is stood
down and this file is written. (Other seats' wave263 audits may exist on their own
branches in `--all`, never under this slug; that is checked, not assumed.)

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill22c brief — the burst_lander landed git rows
  (`done_at` 2026-12-13T05:34:45Z-05:37:33Z), zeroing the twenty-two allocated
  seats; leader probes 2026-12-13T05:38:20Z and 05:41:04Z identical zero-set,
  OPEN=0 each; scoped landed >=1264 (cycle263); restores open >=50 and every-seat >=1.
  Its allocation relays the audited row's SEEN+READY at 05:10:31Z with READY sha12
  `0cbf4469448c`, done 05:34:45Z [fill25], and the other twenty-one seats' SEEN+READY
  and done pairs (five READY relays carry a sha12 — git11 `0cbf4469448c`, git12
  `1fc2c0d5987f`, git16 `10e01287ecf8`, git20 `bebf41659158`, git23 `a90de686449d`, and
  none for the remaining seventeen).
- Repo freeze (tier M): this worktree HEAD
  `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a` measured this run; the audited squash
  `b25942e` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured
  this run).
- Wall-clock freeze (tier M, `date -u`): 2026-12-13T05:50:38Z, read this session
  before the first content edit to this file. The fleet study date stays 2026-12-13
  (the recent `-1212` studies in this tree use 2026-12-13 under a `-1212` slug).
- Subject clocks: filed 2026-12-13T04:47:12Z (tier D, row-id decode
  `261213044712`); SEEN+READY 2026-12-13T05:10:31Z (B); squash committer
  2026-12-13T05:26:03Z (M, converted from `2026-12-13T00:26:03-05:00`); done
  2026-12-13T05:34:45Z (B); probes 05:38:20Z + 05:41:04Z (B); this row filed
  2026-12-13T05:44:02Z (D, decode `261213054402`).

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
only file, as in `studies/git11-wave259-landing-1212.md:54-100`. No claim is made
that the named door test passes; the operative checks are the brief CHECK, the
freshness tool and the full suite.

- ASKS: audit this seat's just-landed row t_261213044712759cb2 (brief: SEEN+READY
  05:10:31Z sha `0cbf4469448c`, done 05:34:45Z) [fill25]: its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha ->
  LANDED note sha/at, the READY->LANDED latency, first-try or FIX rounds, its place
  in the wave263 drain of twenty-two seats, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit-of-audit chain (the audited row wrote
  `studies/git11-wave259-landing-1212.md`, which audited the fill22b predecessor)
  and its queue/flip split, updated to this cut's n=22. What is new here: only 6
  of the 22 brief READY relays pass the filing check (READY >= row-id filing
  decode); the other 16 relays predate filing by 2199-3134 s and reproduce the
  predecessor wave259 READY seconds for the same seats, so the pooled queue is
  NIC and only the n=6 valid subset (queue median 910.5 s) and the n=22 flip leg
  (median 515.5 s) are point-valued; the squash span (376 s, n=22) contains an
  86 s gap splitting a 13-seat early burst from a 9-seat tail whose flips fall
  strictly 462 s -> 314 s; and no builder ref survives in this clone for any seat
  checked, with none of the five relayed READY sha12 values naming an object here.
- DATA: (a) brief clocks (B): SEEN+READY 05:10:31Z, done 05:34:45Z, sweep window
  05:34:45Z-05:37:33Z (from the 22 allocations' done seconds), probes
  05:38:20Z/05:41:04Z OPEN=0, scoped landed >=1264 cycle263, plus the other
  twenty-one allocations' READY and done seconds, five relayed READY sha12 values
  and four BURST404 seconds (git16 04:10:47Z, git17 04:10:34Z, git29 04:10:27Z,
  git42 04:10:26Z); (b) measured in this clone (M): squash `b25942e` (parent
  `97ef3ba4`, tree `3575d0cf`, author == committer = fleet identity in git
  metadata, both 2026-12-13T00:26:03-05:00 = 2026-12-13T05:26:03Z, 1 file +363),
  blob at squash == blob at HEAD (`7271090a7a3f`, see E7), ancestor exit 0, no
  surviving builder ref for the audited row (`git show-ref` names none, measured
  this run), READY sha12 `0cbf4469448c` is not a valid object in this clone
  (`git cat-file -t` exit 128, measured this run), raw and squash-form `--grep`
  both exactly 1 hit for every one of the 22 rows at the 2026-12-13T05:50:38Z wall
  freeze (E8); (c) the other twenty-one squashes read the same way by row id
  (wave table below, tier M).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave263 table for the 22 allocated seats (filing D, READY relay B with a
  validity flag against D, squash M, done B), in squash order; (4) latency
  decomposition (filing / queue / flip legs, valid-subset spans, the 86 s squash
  gap and the flip tail); (5) first-try bounded negative in squash form with its
  grep freeze, and the stale-relay check; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave263
  table (22 seats, squash seconds git-measured, READY point-valued only where the
  relay passes the filing check: 6 of 22), latencies point-valued for the audited
  row (1399 s / 932 s / 522 s / 1454 s), stale-relay defect measured, 10 dated
  sources, ranked conclusion (first = do first), CHECK/freshness/suite measured
  below.

## Question

My fill25 row t_261213044712759cb2 posted SEEN+READY at 05:10:31Z and landed in
wave263 at 05:34:45Z, one of twenty-two seats zeroed in a 168 s sweep window. What
does its note chain prove, what did READY->LANDED cost, was it first-try or FIX
rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 1454 s as a *point value* (READY->squash
932 s + squash->flip 522 s) — not a seat-speed reading: this row is 1st of 22 in
squash and done orders and 1st of the 6 READY-valid seats. The valid READY seconds
span only 138 s (05:10:31Z-05:12:49Z, n=6) while the squash span is 376 s (n=22)
and the done span 168 s (n=22) — three spans over two different n, none of which
may be pooled into a compression number. And there is no FIX round and no relayed
stall for this row at this freeze in squash form (F4) — while 16 of the 22 brief
READY relays predate their own filing and must be excluded as predecessor clocks
(F2), and no builder ref survives in this clone, so the READY sha12 for this row
(`0cbf4469448c`, B) is a relayed label, not a recoverable object here (F6).

## Evidence table — audited row t_261213044712759cb2

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:47:12Z (row-id digits `261213044712`) | D | the row existed from that instant | when git11 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | ordering only for this row; no seconds and no BURST-404 are relayed for git11 in the brief allocation or in this clone (board not in clone). Four companion fill7e seats do relay a BURST404 second (git16 04:10:47Z, git17 04:10:34Z, git29 04:10:27Z, git42 04:10:26Z, B) -> mirror (instant NIC) -> SEEN+READY | B ordering + NIC seconds | the chain form the fleet uses before SEEN (`notes_of` keeps `by`+`note`, drops `at`, `burst/supervisor.py:102-106`) | any claim, mirror or pulse second for this row; the claim->work split; the mirror instant for the four companions |
| E3 | SEEN + READY at | 2026-12-13T05:10:31Z | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha = `git rev-parse HEAD` truncated to 12 at `:532,538`); the relay passes the filing check (05:10:31Z >= 04:47:12Z, D) | the pytest tail text or agent/model seconds on the SEEN note |
| E4 | READY sha / builder tip | relay `0cbf4469448c` (B); `git cat-file -t 0cbf4469448c` -> exit 128, not a valid object in this clone (measured this run); `git show-ref` in this clone names no ref for `burst/t_261213044712759cb2` (measured this run); the payload's own READY stanza defers the sha to the row note (`studies/git11-wave259-landing-1212.md:352-358`) | B (relay) + M (absence) | the builder tip is *not* recoverable from this clone — as in the predecessor cut (wave259 E4); the relayed sha12 differs from the squash sha (E5) and is a separate labelled clock (code form above) | that the relayed sha12 equals any object in this clone; for git12/git20 the brief sha12 relays (`1fc2c0d5987f` / `bebf41659158`, B) are predecessor-wave relays (F2) and likewise name no object here (exit 128 each, measured) |
| E5 | Landed squash | `b25942e6eca476661b3f6388e2baf7fb84249887`, parent `97ef3ba412f648adc91ab00e4f96507ffaf2abac`, tree `3575d0cf5b1b83ce9ea8e533a681f4527e0cf6b9`, author == committer = fleet identity in git metadata, both 2026-12-13T00:26:03-05:00 = 2026-12-13T05:26:03Z, 1 file +363 -0 (`studies/git11-wave259-landing-1212.md`) | M | the row's payload, identity and single file; exactly one squash-form landing names this row id | the builder head (lander-rewritten; E4 names no surviving builder tip this cut) |
| E6 | LANDED note / done_at | sha `b25942e`, at 2026-12-13T05:34:45Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 522 s, inside the 05:34:45Z-05:37:33Z sweep window | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `7271090a7a3fe5aaea7ce27aaa676e179f1392e8` at `b25942e` == blob at HEAD for the wave259 file; ancestor exit 0 | M | the lander squashed exactly what the current main carries for this path; nothing was lost after landing | equality against the builder's pre-squash bytes (builder tip NIC, E4) |
| E8 | First-try / FIX | raw `--grep` for the row = 1 hit at the 2026-12-13T05:50:38Z freeze (the squash alone; no builder commit naming the row id survives in `--all` here); squash-form filter (subject carries `(burst agent`) = exactly 1. Every one of the 22 wave263 rows shows the same shape this run: raw 1, squash-form 1. This brief relays no FIX and no stall attempt for git11 | M + B | a bounded negative for a FIX round after READY at this freeze (the gate holds on FIX-after-READY, `superleader/land_gate.py:110-117` `decide()`) — freeze-stamped, because the raw count is a property of which refs this clone fetched, not of the row's history (F4) | a hub FIX note with no git trace; any failed attempt before the SEEN note; the count at any later freeze or in a clone holding the builder refs |
| E9 | Latencies (subject) | filing->READY 1399 s; READY->squash 932 s; squash->done 522 s; READY->done 1454 s (24m14s); filing->done 2853 s (47m33s); pre-READY share 49.0%, READY->done share 51.0% | B + D + M | every leg is a point value (READY relay passes the filing check; done relayed, squash measured) | the split of filing->READY into claim/work/wait (NIC, E2) |
| E10 | Wave position (n=22) | valid READY span 138 s (n=6: 05:10:31Z-05:12:49Z) -> squash span 376 s (n=22: 05:26:03Z-05:32:19Z) -> done span 168 s (n=22: 05:34:45Z-05:37:33Z); git11 is 1st of 22 in squash and done orders, 1st of 6 in valid READY order, and 17th if all 22 relays are sorted naively; queue (n=6 valid) 874-932 s median 910.5 s, flip (n=22) 314-536 s median 515.5 s, total (n=6 valid) 1410-1454 s median 1430 s; naive pooled queue over all 22 relays would read median 4705.5 s (invalid, F2) | B + D + M | squash and done orders are identical across all 22 seats (wave table); git11's legs are its 1st position, not a speed; the n=6 and n=22 spans describe different subsets and cannot be differenced into a compression | any per-seat speed ranking from these legs (position is set by the squash second; true READY seconds for the 16 stale-relay seats are NIC) |
| E11 | Refill leg (this fill22c row) | done 05:34:45Z -> probe 05:38:20Z (215 s, OPEN=0) -> probe 05:41:04Z (164 s later, OPEN=0) -> this row filed 2026-12-13T05:44:02Z (D) = 557 s after done, 178 s after probe 2 | B + D | the fill22c wave was filed 178 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave263 table — the 22 allocated seats (filing D, READY relay B, squash M, done B)

Squash seconds are the committer stamps of the single squash-form commit naming
each subject row id (subject carries `(burst agent`), converted to UTC this run;
READY and done seconds are the brief relays. A READY relay is **valid** only where
READY >= the row-id filing decode (D); the 16 invalid relays predate filing and
reproduce predecessor-wave seconds, so their queue/total are NIC — never computed.
Queue = squash - READY (valid seats only); flip = done - squash (all 22);
total = done - READY (valid seats only). Rows in squash order — which is also the
done order for all 22 seats (verified this run). The audited seat is the git11 row.

| Pos | Seat | Filing (D) | READY relay (B) | Valid? | Squash (M) | Done (B) | Queue | Flip | Total | Squash sha12 |
|---:|---|---|---|---|---|---|---:|---:|---:|---|
| 1 | **git11** | **04:47:12** | **05:10:31** | **yes** | **05:26:03** | **05:34:45** | **932** | **522** | **1454** | **`b25942e6eca4`** |
| 2 | git29 | 04:10:22 | 05:10:47 | yes | 05:26:14 | 05:34:56 | 927 | 522 | 1449 | `5a0a422eb239` |
| 3 | git16 | 04:10:18 | 05:10:58 | yes | 05:26:21 | 05:35:02 | 923 | 521 | 1444 | `1adf4f979ce4` |
| 4 | git15 | 04:47:20 | 03:59:46 | no | 05:26:26 | 05:35:09 | NIC | 523 | NIC | `c255ac3d8e14` |
| 5 | git12 | 04:47:14 | 03:56:04 | no | 05:26:38 | 05:35:14 | NIC | 516 | NIC | `82e44d6a9427` |
| 6 | git20 | 04:47:25 | 03:56:19 | no | 05:26:45 | 05:35:19 | NIC | 514 | NIC | `6176dfeb5720` |
| 7 | git23 | 04:54:54 | 05:11:51 | yes | 05:26:48 | 05:35:24 | 897 | 516 | 1413 | `34b338c72a3b` |
| 8 | git17 | 04:10:20 | 05:11:56 | yes | 05:26:54 | 05:35:32 | 898 | 518 | 1416 | `73d5dae19127` |
| 9 | git22 | 04:47:28 | 04:10:49 | no | 05:27:03 | 05:35:38 | NIC | 515 | NIC | `9034843d3339` |
| 10 | git32 | 04:47:33 | 03:55:51 | no | 05:27:05 | 05:35:44 | NIC | 519 | NIC | `7cad736bbaf8` |
| 11 | git35 | 04:47:37 | 03:57:05 | no | 05:27:18 | 05:36:14 | NIC | 536 | NIC | `ba6181b50801` |
| 12 | git42 | 04:10:23 | 05:12:49 | yes | 05:27:23 | 05:36:19 | 874 | 536 | 1410 | `2ebede2d8f83` |
| 13 | git14 | 04:47:17 | 04:01:54 | no | 05:27:28 | 05:36:24 | NIC | 536 | NIC | `aaf15d8f963a` |
| 14 | git13 | 04:47:16 | 04:01:01 | no | 05:28:54 | 05:36:36 | NIC | 462 | NIC | `bbc144337bef` |
| 15 | git26 | 04:54:59 | 04:15:49 | no | 05:29:30 | 05:36:43 | NIC | 433 | NIC | `d504b47e7cb9` |
| 16 | git28 | 04:55:01 | 04:12:50 | no | 05:29:54 | 05:36:52 | NIC | 418 | NIC | `da576c3411f9` |
| 17 | git25 | 04:54:57 | 04:13:28 | no | 05:30:15 | 05:37:00 | NIC | 405 | NIC | `56bdbbc84ad9` |
| 18 | git19 | 04:47:24 | 03:55:34 | no | 05:31:01 | 05:37:11 | NIC | 370 | NIC | `50e6bffcf525` |
| 19 | git27 | 04:47:30 | 03:55:16 | no | 05:31:25 | 05:37:17 | NIC | 352 | NIC | `d933058ee26e` |
| 20 | git30 | 04:55:02 | 04:12:25 | no | 05:31:41 | 05:37:22 | NIC | 341 | NIC | `c1b461fbd9c1` |
| 21 | git33 | 04:47:35 | 03:56:32 | no | 05:32:06 | 05:37:29 | NIC | 323 | NIC | `10c151233738` |
| 22 | git24 | 04:54:56 | 04:14:44 | no | 05:32:19 | 05:37:33 | NIC | 314 | NIC | `16f4ea083129` |

Summary (stdlib `datetime` recomputation over the table): valid READY span 138 s
(n=6: git11, git29, git16, git23, git17, git42 — 05:10:31Z-05:12:49Z); the naive
all-22 READY span would be 4653 s (03:55:16Z-05:12:49Z) and is invalid (F2);
squash span 376 s (n=22: 05:26:03Z-05:32:19Z; gaps 2-86 s, one 86 s gap between
positions 13 and 14); done span 168 s (n=22: 05:34:45Z-05:37:33Z). Queue (n=6
valid) 874-932 s (range 58 s, median 910.5 s), flip (n=22) 314-536 s (range 222 s,
median 515.5 s), total (n=6 valid) 1410-1454 s (range 44 s, median 1430 s). Git11
(`b25942e`, 1st in squash, done and valid-READY orders) has queue 932 s (the
maximum of the valid six), flip 522 s, total 1454 s (also the valid maximum) —
position facts, not a speed ranking. The four BURST404 seats' filing->READY legs
(3625-3746 s, F5) are work-plus-mirror-wait with the mirror instant NIC.

## Findings

- **F1 — 1st in every order that exists; the naive order is an artefact.** READY->done
  1454 s = queue 932 s (READY B -> squash M) + flip 522 s (squash M -> done B)
  (E9). Git11 is 1st of 22 in squash and done orders (identical orders, wave
  table) and 1st of the 6 valid READY relays. Sorted naively by all 22 READY
  relays git11 reads 17th — because 16 relays are predecessor seconds that sort
  before its filing (F2). Against the valid medians (queue 910.5 s, total 1430 s)
  git11 is +21.5 s / +24 s: the valid maximum by position, inside a 58 s / 44 s
  range. The predecessor cut on this seat (wave259, n=25) read 17th everywhere at
  1262 s total (1043 s + 219 s); the two cuts must not be pooled — n, validity
  and position all differ, and the flip leg alone moved 219 s -> 522 s.
- **F2 — 16 of 22 brief READY relays predate filing: predecessor clocks, queue NIC.**
  For git12, git13, git14, git15, git19, git20, git22, git24, git25, git26, git27,
  git28, git30, git32, git33 and git35 the relayed READY second falls 2199-3134 s
  *before* the row-id filing decode (D) — a negative filing->READY leg, impossible
  for the named row. Each such second reproduces that seat's predecessor READY in
  the wave259 table (e.g. git12 03:56:04Z, git20 03:56:19Z, git27 03:55:16Z;
  `studies/git11-wave259-landing-1212.md:147-171`), and the two sha12 relays on
  invalid seats (git12 `1fc2c0d5987f`, git20 `bebf41659158`) are the same
  predecessor relays. Pooling them anyway manufactures a queue median of 4705.5 s
  (max 5769 s) against the valid 910.5 s, and a READY span of 4653 s against the
  valid 138 s. The check that catches this costs nothing: READY >= filing decode,
  decidable from the allocation line and the row id alone. Only 6 relays pass
  (git11, git16, git17, git23, git29, git42 — all 05:10:31Z-05:12:49Z, the lanes
  whose squashes land first, positions 1-3, 7, 8, 12).
- **F3 — One 86 s squash gap splits an early burst from a decaying flip tail.**
  Squash gaps run 2-86 s over 21 gaps: thirteen squashes in the first 85 s
  (05:26:03Z-05:27:28Z), then an 86 s gap, then nine squashes over 205 s
  (05:28:54Z-05:32:19Z). The early thirteen flips cluster 514-536 s (range 22 s);
  the tail nine (positions 14-22) fall strictly 462, 433, 418, 405, 370, 352, 341,
  323, 314 s in squash order — monotone at 8 of 8 steps, -148 s overall. Flip is
  point-valued for all 22 (squash M, done B), so this shape is measured, not
  inferred: against wave259's narrow flip (212-249 s) this cut's flip range is
  222 s and its median 515.5 s is more than double. Whether the gap is a lander
  pause or a batch boundary is NIC — the seconds alone are the evidence. Spans
  over different n (valid READY n=6, squash/done n=22) must be published labelled,
  never differenced into a compression (E10).
- **F4 — First-try, bounded, squash-form; raw count is a clone property.** At the
  2026-12-13T05:50:38Z freeze the raw `--grep` for the audited row returns exactly
  1 hit — the squash — and so does every one of the 22 wave263 rows (measured this
  run). No builder commit naming any wave263 row survives here, so raw ==
  squash-form. The bounded negative for a FIX round after READY stands in squash
  form (the gate would have held such a landing, `superleader/land_gate.py:110-117`),
  and no brief relays a FIX note for git11 — but a raw count quoted without its
  freeze and its clone's ref set proves nothing about attempts (E8). Keep the
  squash-form filter and the freeze stamp from wave259's rule 2.
- **F5 — The four BURST404 seats carry the mirror wait inside filing->READY.** git16,
  git17, git29 and git42 were filed 04:10:18Z-04:10:23Z (D), relay a BURST404
  second 3-29 s later (B: 04:10:26Z-04:10:47Z), then SEEN+READY at
  05:10:47Z-05:12:49Z (B): filing->READY legs of 3640, 3696, 3625 and 3746 s
  respectively, against git11's 1399 s and git23's 1017 s on the two non-404
  valid seats. The mirror instant between BURST404 and READY is NIC for all four
  (no relay), so the split of that leg into mirror-wait versus work is unknown —
  only its size is measured. Their queue legs (874-927 s) sit inside the same
  valid band as git11's, so the wait did not leak past READY. This row's own
  filing->READY share is 1399/2853 s = 49.0% (E9), a subject fact only.
- **F6 — Builder leg NIC again; five READY sha12 relays, none an object here.** No
  builder ref survives in this clone for the audited row (`git show-ref` names
  none, E4), and none of the five brief-relayed READY sha12 values (`0cbf4469448c`,
  `1fc2c0d5987f`, `10e01287ecf8`, `bebf41659158`, `a90de686449d`) names a valid
  object in this clone (`git cat-file -t` exit 128 each, measured this run). Two
  of the five are predecessor relays on invalid seats (F2); the three valid ones
  (git11, git16, git23) still differ from their seats' squash shas (`b25942e6eca4`,
  `1adf4f979ce4`, `34b338c72a3b`) — correctly, per the code form (READY sha is the
  branch HEAD at SEEN time, `burst/supervisor.py:532,538`; the squash is the
  lander's rewrite). The squash blob still equals HEAD's blob (E7), so the payload
  is intact, but the artifact is not self-contained. READY sha and squash sha
  remain separate labelled clocks.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (same shape as the wave256/wave259 cuts):
**G** = moves the goal, passing and gain on unseen weeks (kit C6/C14), not more
evidence; **M** = measurability created, or a wrong number prevented, on the next
similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 = new
evidence this cut). Ties break on **G**.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Gate every brief READY relay with READY >= filing decode before any queue, span or median; publish n_valid beside every leg.** New and decisive this cut (F2): 16 of 22 relays predate their row-id filing by 2199-3134 s and reproduce predecessor-wave seconds; pooling them manufactures a queue median of 4705.5 s against the valid 910.5 s (n=6) and moves the audited seat from 1st to 17th in READY order. The check is one comparison per allocation line (READY B against filing D) and turns an invented fleet number into an honest NIC. | 3 | 5 | 5 | 5 | 5 | **23** |
| 2 | **Apply the squash-form filter and a freeze stamp to every first-try grep, and label READY sha and squash sha as separate clocks.** Carried from wave259 rule 2, re-proved here (F4, F6): raw == squash-form (1 hit, all 22 rows) only because no builder refs were fetched — the count is a clone property. And all five READY sha12 relays name no object in this clone, two of them predecessor relays; an unlabelled replay reading either sha as "the sha" manufactures a mismatch or a phantom attempt. | 3 | 5 | 5 | 5 | 4 | **22** |
| 3 | **Publish queue, flip and total per labelled n — never pool different-n spans, never rank seats by READY->done.** New form this cut (F3, E10): queue/total are point-valued at n=6 valid while flip and squash/done spans are n=22; differencing a 138 s n=6 READY span against a 376 s n=22 squash span would invent a compression that no subset supports. Within labelled n the legs are publishable (valid queue 874-932 s, flip 314-536 s with its 86 s-gap tail); seat order is position, not speed (git11 1st at 1454 s, the valid maximum). | 3 | 5 | 5 | 5 | 3 | **21** |
| 4 | **Relay the BRIEF-MIRROR instant for BURST404 rows, so filing->READY splits into mirror-wait versus work.** New this cut (F5): the four fill7e valid seats carry 3625-3746 s filing->READY legs against 1017-1399 s on the non-404 valid seats, with the mirror instant NIC for all four — the largest single leg in the wave is also the least decomposed. One relayed second per 404 row closes it; until then the leg must be published whole and labelled. | 3 | 4 | 4 | 4 | 5 | **20** |
| 5 | **Keep the payload self-contained before the first push: builder sha and CHECK outputs in the first pushed bytes.** Carried from wave259 rule 4, re-proved here (F6, E4): the builder tip survived zero checked seats in this clone and all five READY sha12 relays are unresolvable here. Ranked last only because the squash blob equality (E7) still proves the payload intact; what is lost is the builder clock, not the bytes. | 4 | 4 | 4 | 4 | 2 | **18** |

**Winner: rule 1 (23/25) — DO THIS FIRST: gate every READY relay against its filing
decode and publish n_valid with every leg.** First executable step: (a) in the next
landing brief, each allocation line carries filing (D) beside READY (B) and a
valid/stale flag — a relay older than filing is printed NIC (stale), never silently
carried; (b) the wave263 table above is the template (valid? column, queue/total
NIC on invalid rows, flip still n=22); (c) rules 2-5 are reporting rules on the next
landing studies, no code and no new rule on the lander.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
math any age named. The freshness tool thresholds are 60-day tool / 2-year method
(`tools/study_freshness_check.py:2-8`).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22c brief (t_2612130544023c1fcc): audited row t_261213044712759cb2 SEEN+READY 05:10:31Z sha `0cbf4469448c` done 05:34:45Z [fill25]; the other twenty-one allocations' READY and done seconds, five READY sha12 relays (git12 `1fc2c0d5987f`, git16 `10e01287ecf8`, git20 `bebf41659158`, git23 `a90de686449d` besides git11) and four BURST404 seconds; sweep window from the allocations 05:34:45Z-05:37:33Z; probes 05:38:20Z + 05:41:04Z OPEN=0 identical; scoped landed >=1264 (cycle263); READY remainder pending the lander (~28 claimed READY incl. git1/git4/git5 second rows + git37) | 2026-12-13 | data (0d) | E2-E3, E6, E9-E11; wave table READY/done columns; F1-F3, F5 |
| S2 | Landed squash `b25942e6eca476661b3f6388e2baf7fb84249887` (`git show -s`/`--stat`/`rev-parse`/`merge-base`, this clone): parent `97ef3ba4`, tree `3575d0cf`, author == committer 2026-12-13T00:26:03-05:00 = 2026-12-13T05:26:03Z, 1 file `studies/git11-wave259-landing-1212.md` +363 -0, blob `7271090a7a3f` == blob at HEAD, ancestor exit 0 | 2026-12-13 | tool/git (0d) | E5-E8; F4, F6 |
| S3 | Wave263 squash sequence (tool/git, this clone, 2026-12-13): the twenty-one companion squashes read by `git log --all --grep <row id>` per allocated row, filtered to the squash form (exactly 1 each, raw also 1 each this run), committer stamps 05:26:14Z-05:32:19Z converted from -0500; their filing decodes are row-id digits (D) and their READY/done relays are S1 | 2026-12-13 | tool/git (0d) | E10; F1-F3; wave table squash column |
| S4 | Subject payload `studies/git11-wave259-landing-1212.md` (Study date line in that file: 2026-12-13): its identity as this row's vehicle at `:4-12`, predecessor latencies at `:131-133`, READY stanza deferring the sha to the row note at `:352-358` | 2026-12-13 | tool (0d) | E4, E9; F1, F6; audit-of-audit chain |
| S5 | Absence measurement (tool/git, this clone, 2026-12-13): `git show-ref` names no ref for `burst/t_261213044712759cb2`, `git cat-file -t` exits 128 for each of the five relayed READY sha12 values, and `git log --all --grep=t_261213044712759cb2` returns the single squash-form hit `b25942e` — no builder commit naming the row survives in `--all` here | 2026-12-13 | tool/git (0d) | E4, E8; F4, F6 |
| S6 | Predecessor method and stale-relay exhibit: `studies/git11-wave259-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=25, cohort split by filing wave, and the wave259 READY seconds at `:147-171` (git12 03:56:04Z, git20 03:56:19Z, git27 03:55:16Z, git19 03:55:34Z, ...) whose verbatim recurrence as wave263 relays on rows filed 2026-12-13T04:47Z is the F2 defect | 2026-12-13 | method (0d) | F1-F3; Ranked conclusion criteria; rule 1-2 |
| S7 | Predecessor method: `studies/git11-wave256-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=22, span compression form, bounded first-try negative in squash form | 2026-12-13 | method (0d) | F1, F4; audit-of-audit chain |
| S8 | Predecessor method: `studies/git11-wave251-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=22, tiered freeze/evidence form, bounded first-try negative | 2026-12-13 | method (0d) | F1; audit-of-audit chain |
| S9 | Latency bounds discipline: `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10, `:3`); cohort form `studies/git17-wave255-landing-1212.md` (Study date 2026-12-13): cohort tables, probe->refill legs, replay-proof CHECK form at a fresher freeze | 2026-12-10 | method (3d) | leg framing; E10-E11; F3, F5 |
| S10 | Push-path and gate code plus grep exhibits (tool, this clone, 2026-12-13): `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then `READY <branch> <sha12>` writers); `superleader/land_gate.py:110-117` (`decide()`: newest READY decides, no FIX after it); raw and squash-form `--grep` counts per wave263 row (1 and 1 each for all 22, measured this run); `tools/study_freshness_check.py:2-8` (60-day tool / 2-year method thresholds) | 2026-12-13 | tool (0d) | E2-E3, E8; F4, F6; Ranked rule 2; CHECK |

Dated tally: S1-S10 = 10 dated sources, every tool/data source inside the 60-day
threshold and every method source inside the 2-year threshold at the 2026-12-13
reference. No number above rests on an invented timestamp: hub seconds without a
valid relay are NIC (E2, E4, F2), and the builder tip absent from this clone is
named, never filled (E4, F6). Stdlib `datetime` arithmetic (proven math, any age,
not counted) produced every delta, span, median and share above.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill22c brief, cited at its 2026-12-13T05:41:04Z probe and never
re-measured: READY remainder pending the lander (~28 claimed READY, including the
second rows git1/git4/git5 flips of the 05:19:44Z-05:20:33Z era + git37) — may
sweep any moment; BURST rows claimed on the 404-mirror (fill1l seat git21 + fill7e
mirrors), where a claimed row whose brief reports 404 waits for BRIEF-MIRROR rather
than rebuilding the brief; scoped landed >=1264 (cycle263). None of these is this
row's work and none is re-counted here.

## Risks

- Hub instants (the READY 05:10:31Z, the done_at 05:34:45Z, both probes, the
  twenty-one companions' relays, scoped landed) are brief-relayed, not read from
  a live board this run. Sixteen of those relays fail the filing check and are
  treated as predecessor clocks (F2) — if the brief generator intended them as
  this row's seconds, the row-id filing decode (D) would have to be wrong for
  sixteen seats at once, which the squash subjects contradict.
- The READY sha12 string for the audited row names no object in this clone (E4):
  "first-try" is a bounded negative about FIX rounds in squash form at the stated
  freeze, not a push count, and the push count is NIC.
- The raw first-try grep count is a property of this clone's fetched refs (F4):
  a reader in a clone holding the builder refs will get a larger number for rows
  in this wave — the freeze stamp and squash-form filter are what make the count
  evidence.
- Filing instants rest on the row-id decode (S1 allocation ids); the pre-READY
  share inherits that proxy, and its internal split is NIC (E2).
- The 86 s squash gap and the monotone flip tail (F3) are measured seconds only;
  any lander-batch interpretation is NIC and is not claimed.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave263-landing-1212.md`
  -> floor >= 5 (Done-when 1); measured output below on the final file state.
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave263-landing-1212.md`
  -> exit 0, no STALE line expected (all sources dated 2026-12-10 or later).
- Replay proofs: `git log --all --grep=t_261213044712759cb2 --format='%H %cI %s'`
  (1 line at the 2026-12-13T05:50:38Z freeze: squash `b25942e`; see F4);
  `git rev-parse b25942e:studies/git11-wave259-landing-1212.md` ==
  `git rev-parse HEAD:studies/git11-wave259-landing-1212.md`;
  `git merge-base --is-ancestor b25942e HEAD` (exit 0);
  `git show-ref` names no ref for `burst/t_261213044712759cb2` (E4 absence);
  `git cat-file -t 0cbf4469448c` -> exit 128 (E4).
- Suite: `python3 -m pytest -q` -> whole suite green expected; this row adds one
  markdown file and changes no code.

## CHECK output (measured on the final file state; see READY note on the row)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave263-landing-1212.md
38
$ python3 tools/study_freshness_check.py studies/git11-wave263-landing-1212.md
studies/git11-wave263-landing-1212.md: dated=23 oldest=2026-12-10 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed, 2 warnings in 116.02s (0:01:56) (checker sub-agent run: same counts, exit 0)
```

## READY

READY: branch `burst/t_2612130544023c1fcc`; sha recorded on the row note with the
CHECK outputs above, per Done-when 3 (branch/sha + CHECK output). Subject landed
sha `b25942e6eca476661b3f6388e2baf7fb84249887` (git-measured, ancestor of HEAD,
blob-equal); builder tip NIC in this clone (no surviving ref, E4). The
harness-written `opencode.json` modification present in this worktree is outside
this row's FILES and is not staged by this row.

## FILES

- studies/git11-wave263-landing-1212.md (new; the only file this row adds).
