# git10 wave247 landing 1212: audited row t_26121300393228bbc6 — SEEN+READY 2026-12-13T01:26:56Z (brief tier B) -> squash `a993d77` 01:40:50Z (git tier M) -> done 01:44:37Z (B): READY->done 1061 s point (834 s queue + 227 s flip), 7th of 21 in READY, squash and done orders, 22 s above the wave median total, first-try-in-evidence on named carriers only, and the audit-of-an-audit seat repeating its predecessor cut's 1083 s within 22 s

Study date: 2026-12-13
Seat: git10 · Audited row: t_26121300393228bbc6 (SL-GOAL fill20; its payload is
`studies/git10-wave241-landing-1212.md`) · This (fill21) row: t_2612130151474f1cc0
Slug: `git10-wave247-landing-1212` · File: `studies/git10-wave247-landing-1212.md`
Vehicle landed by the audited row: `studies/git10-wave241-landing-1212.md` (squash
`a993d773844b42942eb0c208a487b1e28e7e8a78`, parent `761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322`,
tree `39620db4d76f186158673d6f08e5296fc8542f68`, 1 file +563 -0, tier M)

FILES: `studies/git10-wave247-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git10-wave247-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git10-wave247-landing-1212.md` -> 0 lines; the target
slug occurs in no earlier file. Eighteen sibling `studies/*-wave247-landing-1212.md` files
exist in this clone (other seats, other slugs), none collides with this one. No row landed
this slug first, so nothing is stood down and this file is written. The brief CHECK on the
absent file failed red first (grep on a missing file exits nonzero) before the file existed.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill21 brief — the burst_lander swept READY rows with
  `done_at` 2026-12-13T01:44:18Z-01:45:19Z, zeroing the twenty-one allocated seats; leader
  probes 2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z identical, OPEN=0 each; scoped landed
  >=1074 (cycle247); restores open >=50 and every-seat >=1. Its allocation relays the audited
  row's SEEN+READY at 01:26:56Z with done 01:44:37Z [fill20], and the other twenty seats'
  READY/done pairs used in the wave table below.
- Repo freeze (tier M): this worktree HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`
  (committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z), measured this run; the audited
  squash `a993d77` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured).
- Wall-clock freeze (tier M, `date -u`): 2026-12-13T03:03:53Z, read this session before the
  first content edit to this file. The fleet study date is 2026-12-13 under a `-1212` slug,
  as in the recent wave247 cuts in this tree.
- Subject clocks: filed 2026-12-13T00:39:32Z (tier D, row-id decode `261213003932`);
  SEEN+READY 2026-12-13T01:26:56Z (B); squash committer 2026-12-13T01:40:50Z (M, converted
  from `2026-12-12T20:40:50-05:00`); done 2026-12-13T01:44:37Z (B); probes 01:46:06Z +
  01:48:55Z (B); this fill21 row filed 2026-12-13T01:51:47Z (D, decode `261213015147`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids, ancestor
check). **B** = brief-relayed hub clock (no live board read is claimed; hub note instants are
not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`). **D** = row-id
decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed payload in this
clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls tools/` ->
only `study_freshness_check.py`), so this 5-part note ships inside the row's only file, as in
`studies/git10-wave241-landing-1212.md:59-118` and `studies/git11-wave247-landing-1212.md:49-92`.
No claim is made that the named door test passes; the operative checks are the brief CHECK,
the freshness tool and the full suite.

- ASKS: audit this seat's just-landed row t_26121300393228bbc6 (brief: SEEN+READY 01:26:56Z,
  done 01:44:37Z) [fill20]: its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/sha -> LANDED note sha/at, the READY->LANDED latency,
  first-try or FIX rounds, its place in the wave247 drain of twenty-one seats, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps;
  state freeze times; never invent numbers. Deliverable: this one studies file.
- BEST: extend this seat's own audit-of-audit chain instead of rebuilding the method. The
  audited row wrote `studies/git10-wave241-landing-1212.md`, which audited the wave228
  predecessor `t_26121221463367969d` and fixed the tier discipline, the fused-relay bound,
  the squash-clock rule and the FIX-carrier rule (one squash is what a FIX round looks like
  after landing, its Finding 5). The mass-sweep queue/flip split with point values on all
  three clocks comes from `studies/git11-wave247-landing-1212.md` (2026-12-13, n=21), whose
  wave table already carries this row at position 7. What is new here: git10 is the only seat
  whose two consecutive mass-sweep totals can be paired row-to-row (1083 s in wave241 for its
  subject, 1061 s in wave247 for itself), and its payload is the wave241 study that proved the
  FIX-carrier point — so its own first-try verdict is the bounded negative, not a proof.
- DATA: (a) brief clocks (B): SEEN+READY 01:26:56Z, done 01:44:37Z, sweep window
  01:44:18Z-01:45:19Z, probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074 cycle247, plus
  the other twenty READY/done pairs; (b) measured in this clone (M): squash `a993d77` (parent
  `761ab407`, tree `39620db4`, author == committer = B4L Fleet, both
  2026-12-12T20:40:50-05:00 = 2026-12-13T01:40:50Z, 1 file +563), blob at squash == blob at
  HEAD (`18e3e99fffe80e22964fb77d2b0b6c568684bc29`), ancestor exit 0, exactly 1 commit in
  `--all` names the row id, no ref names the row branch, payload-quoted builder sha
  `481d17fa9e6b7e04eec2306450a1818e73487f1f` absent (`git cat-file` fatal, exit 128);
  (c) the other twenty squashes read the same way by row id (wave table below, tier M,
  re-measured this run: exactly 1 hit each, 21/21).
- PLAN: (1) stand-down check and brief CHECK red first (done); (2) evidence table with a
  tier per cell; (3) wave247 table for the 21 allocated seats (READY B, squash M, done B),
  recomputed with stdlib `datetime` this run; (4) latency decomposition (filing / queue /
  flip legs, span differences) and the wave241-vs-wave247 same-seat pairing; (5) first-try
  bounded negative on named carriers; (6) sources; (7) ranked lessons; (8) CHECK, freshness,
  suite, re-run by the checker sub-agent.
- DONE-10/10: 10/10 — stand-down measured, evidence table E0-E11 tiered, wave247 table
  (21 seats, squash seconds git-measured), latencies point-valued (834 s / 227 s / 1061 s /
  3905 s), >=5 dated sources with a tally, ranked conclusion (first = do first), only this
  studies file committed, CHECK/freshness/suite measured below.

## Question

My fill20 row t_26121300393228bbc6 posted SEEN+READY at 01:26:56Z and landed in wave247 at
01:44:37Z, one of twenty-one seats zeroed in a 61 s sweep window. What does its note chain
prove, what did READY->LANDED cost, was it first-try or FIX rounds, and what should the
fleet do first?

Answer in its own terms: READY->done is 1061 s as a *point value* (READY->squash 834 s +
squash->flip 227 s), 22 s above the wave median total (1039 s) — not a seat-speed reading:
READY seconds spread over 198 s collapse through an 89 s squash span into a 61 s done span
(span difference -137 s), so position in the sweep sets the leg. git10 is 7th in READY,
squash and done orders alike. 72.83% of filing->done (2844 s of 3905 s) is pre-READY wait
with no measurable split in this clone; and there is no relayed FIX round for this row (F4).

## Evidence table — audited row t_26121300393228bbc6

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | This slug | `studies/git10-wave247-landing-1212.md` absent before writing; 0 commits in its path log | M | no stand-down (Done-when 0) | — |
| E1 | Filing | 2026-12-13T00:39:32Z (row-id digits `261213003932`) | D | the row existed from that instant | when git10 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | ordering only; no seconds for this row in the brief allocation or in this clone (board not in clone, `.superleader/` gitignored at `.gitignore:8`) | B ordering + NIC seconds | the chain form the fleet uses before SEEN (`notes_of` keeps `by`+`note`, drops `at`, `burst/supervisor.py:102-106`) | any claim, mirror or pulse second; the claim->work split |
| E3 | SEEN + READY at | 2026-12-13T01:26:56Z (fused relay) | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha = `git rev-parse HEAD` truncated to 12) | the pytest tail text, or separate SEEN vs READY seconds — 1061 s is the point if the relay names READY, an upper bound if it names SEEN |
| E4 | READY sha / builder tip | `481d17fa9e6b7e04eec2306450a1818e73487f1f` quoted by the payload (`studies/git10-wave241-landing-1212.md:554-556`); `git cat-file` fatal here (exit 128, measured); no ref names `burst/t_26121300393228bbc6` (0 hits) | P + M (absence) | the payload recorded its content commit as its READY sha; the branch copy is gone from this clone | the builder tip's bytes, or equality against the squash by sha identity |
| E5 | Landed squash | `a993d773844b42942eb0c208a487b1e28e7e8a78`, parent `761ab4075f7bbc8e9e1fdbab1c14b14ba8f58322`, tree `39620db4d76f186158673d6f08e5296fc8542f68`, author == committer = B4L Fleet, both 2026-12-12T20:40:50-05:00 = 2026-12-13T01:40:50Z, 1 file +563 -0 (`studies/git10-wave241-landing-1212.md`); child `dc35370` (git42) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the destroyed leg, E4) |
| E6 | LANDED note / done_at | sha `a993d77`, at 2026-12-13T01:44:37Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 227 s, inside the 01:44:18Z-01:45:19Z sweep window | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `18e3e99fffe80e22964fb77d2b0b6c568684bc29` at `a993d77` == blob at HEAD for `studies/git10-wave241-landing-1212.md`; parent has no such path (single create); ancestor exit 0 | M | the lander squashed exactly what current main carries for this path; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row (`--grep` = 1 hit, measured this run); path log single create (E7); this brief relays no FIX and no stall/BURST attempt for git10 | M + B | a bounded negative for a FIX round after READY on named carriers (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX note with no git trace — the wave241 git23 counterexample (F4) |
| E9 | Latencies (subject) | filing->READY 2844 s; READY->squash 834 s; squash->done 227 s; READY->done 1061 s (17m41s); filing->done 3905 s (1h05m05s); pre-READY share 72.83%, READY->done share 27.17% | B + D + M | every leg is a point value (READY and done relayed, squash measured) | the split of filing->READY into claim/work/wait (NIC, E2) |
| E10 | Wave position (n=21) | READY span 198 s (01:25:34Z-01:28:52Z) -> squash span 89 s (01:40:27Z-01:41:56Z) -> done span 61 s (01:44:18Z-01:45:19Z); git10 is 7th of 21 in READY, squash and done orders; queue 783-893 s (median 816 s), flip 203-231 s (median 221 s), total 987-1124 s (median 1039 s) | B + M | the sweep compresses spans (-109 s into squash, -28 s into flip, -137 s overall) and git10's 1061 s is the median total +22 s | any per-seat speed ranking from these legs (position is set by the READY second) |
| E11 | Refill leg (this fill21 row) | done 01:44:37Z -> probe 01:46:06Z (89 s, OPEN=0) -> probe 01:48:55Z (169 s later, OPEN=0) -> this row filed 2026-12-13T01:51:47Z (D) = 430 s after done, 172 s after probe 2 | B + D | the fill21 wave was filed 172 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave247 table — the 21 allocated seats (READY B, squash M, done B)

Squash seconds are the committer stamps of the single squash naming each subject row id,
converted to UTC and recomputed this run (stdlib `datetime`; exactly 1 `--grep` hit per row,
21/21); READY and done seconds are the brief relays. Queue = squash - READY; flip = done -
squash; total = done - READY. Rows in READY order (the git9/git20 READY tie at 01:26:09Z is
listed done-order first; git20's squash precedes git9's by 4 s). The audited seat is git10.

| Pos | Seat | READY (B) | Squash (M) | Done (B) | Queue | Flip | Total | Squash sha12 |
|---:|---|---|---|---|---:|---:|---:|---|
| 1 | git22 | 01:25:34 | 01:40:27 | 01:44:18 | 893 | 231 | 1124 | `2b88b83cef95` |
| 2 | git20 | 01:26:09 | 01:40:30 | 01:44:20 | 861 | 230 | 1091 | `fae06468a154` |
| 3 | git9 | 01:26:09 | 01:40:34 | 01:44:23 | 865 | 229 | 1094 | `ba3552b2965d` |
| 4 | git13 | 01:26:15 | 01:40:37 | 01:44:27 | 862 | 230 | 1092 | `a1eed100e618` |
| 5 | git19 | 01:26:20 | 01:40:41 | 01:44:30 | 861 | 229 | 1090 | `5622eac94499` |
| 6 | git16 | 01:26:42 | 01:40:45 | 01:44:33 | 843 | 228 | 1071 | `761ab4075f7b` |
| 7 | **git10** | **01:26:56** | **01:40:50** | **01:44:37** | **834** | **227** | **1061** | **`a993d773844b`** |
| 8 | git42 | 01:27:10 | 01:40:53 | 01:44:39 | 823 | 226 | 1049 | `dc35370de511` |
| 9 | git35 | 01:27:22 | 01:40:58 | 01:44:41 | 816 | 223 | 1039 | `7dc4fb28dbf4` |
| 10 | git11 | 01:27:24 | 01:41:02 | 01:44:44 | 818 | 222 | 1040 | `b57f3b39c150` |
| 11 | git8 | 01:27:25 | 01:41:06 | 01:44:47 | 821 | 221 | 1042 | `6010161e6955` |
| 12 | git14 | 01:27:41 | 01:41:10 | 01:44:50 | 809 | 220 | 1029 | `6cb6a9e97d3d` |
| 13 | git33 | 01:27:46 | 01:41:12 | 01:44:53 | 806 | 221 | 1027 | `357ccf07eeb0` |
| 14 | git49 | 01:27:56 | 01:41:18 | 01:44:58 | 802 | 220 | 1022 | `809ec0ec2032` |
| 15 | git15 | 01:28:04 | 01:41:24 | 01:45:02 | 800 | 218 | 1018 | `18dd16a3815c` |
| 16 | git23 | 01:28:11 | 01:41:29 | 01:45:04 | 798 | 215 | 1013 | `9659ca4fbc18` |
| 17 | git26 | 01:28:15 | 01:41:39 | 01:45:08 | 804 | 209 | 1013 | `d2cbc61d23d2` |
| 18 | git17 | 01:28:33 | 01:41:45 | 01:45:11 | 792 | 206 | 998 | `2fe50d1a99f1` |
| 19 | git12 | 01:28:45 | 01:41:48 | 01:45:14 | 783 | 206 | 989 | `c9e44afd84b1` |
| 20 | git24 | 01:28:47 | 01:41:52 | 01:45:16 | 785 | 204 | 989 | `a00f75a8dc5a` |
| 21 | git30 | 01:28:52 | 01:41:56 | 01:45:19 | 784 | 203 | 987 | `755639af1160` |

Summary (recomputed this run over the table): READY span 198 s, squash span 89 s, done span
61 s (span differences -109 s, -28 s, -137 s overall); queue 783-893 s (range 110 s, median
816 s), flip 203-231 s (range 28 s, median 221 s), total 987-1124 s (range 137 s, median
1039 s). git10 (7th in all three orders) has queue 834 s, flip 227 s, total 1061 s. The queue
leg carries most of the total variance (110 s of the 137 s range) because the earliest READY
waits longest for the squash burst; the flip leg is tight (28 s range) because it is the
sweep's note phase. The only order swap in the wave is inside the git9/git20 READY tie.

## Findings

- **F1 — Point decomposition, early-median seat.** READY->done 1061 s = queue 834 s (READY B
  -> squash M) + flip 227 s (squash M -> done B) (E9). Against the wave medians (queue
  816 s, flip 221 s, total 1039 s) git10 is +18 s / +6 s / +22 s — an early seat (7th of 21),
  not an outlier in any leg (E10). Quoting the 227 s flip as "the wait" would understate
  READY->done 4.67x (1061/227); the payload's own wave241 subject carried the same trap at
  4.63x (1083/234, `studies/git10-wave241-landing-1212.md:364-370`) — unchanged, re-proven.
- **F2 — Span compression is position arithmetic, and git10's rank was knowable at READY.**
  READY seconds spread over 198 s collapse to an 89 s squash span and a 61 s done span (E10).
  Earliest READY (git22, 01:25:34Z) mechanically carries the largest queue (893 s) and total
  (1124 s); latest READY (git30, 01:28:52Z) the smallest total (987 s). git10's READY was the
  7th distinct second relayed; it finished 7th. Any ranking of seats by READY->done in a mass
  sweep ranks their READY second, not their speed.
- **F3 — Pre-READY dominates and is unmeasurable in-clone.** Filing->done is 3905 s, of which
  filing->READY is 2844 s (72.83%) (E9). The claim/BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE
  seconds are NIC (E2: `notes_of` drops `at`, `burst/supervisor.py:102-106`), so the 2844 s
  cannot be split into claim, work and queueing from this clone. The share is lower than the
  predecessor cut's 88.98% (`studies/git10-wave241-landing-1212.md:371-374`) because this
  row's filing->READY leg is 2844 s against that subject's 8743 s — a filed-clock difference,
  not a lander difference; the two must not be pooled.
- **F4 — First-try-in-evidence, bounded — and this payload is why the bound is load-bearing.**
  Exactly one commit in `--all` names the row (the squash, E5/E8), the path log is a single
  create (E7), and the brief relays no FIX for git10. But the payload this row landed proved
  on wave241 that a brief-proven FIX row (git23 there) presents identically in git: one
  squash, blob equal, ancestor of HEAD (`studies/git10-wave241-landing-1212.md:381-392`). So
  "first-try" for git10 means *no FIX on the named carriers* (git + brief relay), never a
  push count; a hub FIX note with no git trace and no brief relay would be invisible here.
- **F5 — Same-seat pairing across two mass sweeps: 1083 s -> 1061 s.** The audited row's own
  subject (wave228 study `t_26121221463367969d`, landed in wave241) measured READY->done
  1083 s = queue 849 s + flip 234 s at position 5 of 20. This row measures 1061 s = queue
  834 s + flip 227 s at position 7 of 21. Leg deltas: queue -15 s, flip -7 s, total -22 s,
  while the queue medians are 816 s (n=21 here) against a pos-1-19 median frame there —
  i.e. the seat's total moved 2%, inside the position effect (F2). Reported as two waves'
  arithmetic on one seat, not as a seat-speed trend: n, fill mix and READY second all differ.
- **F6 — Destroyed builder leg, payload self-contained by restatement.** The payload quotes
  builder sha `481d17fa9e6b7e04eec2306450a1818e73487f1f` (`studies/git10-wave241-landing-1212.md:554-556`),
  but that object is absent in this clone and no branch ref survives (E4, tier M). What
  survives is blob-level: the squash blob `18e3e99f` equals HEAD's blob for the path (E7).
  READY sha and squash sha are therefore separate labelled clocks: `481d17f` (P) proves a
  READY was posted with that tip; `a993d77` (M) proves what landed. Never read one as the other.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (same shape as the wave241/wave247 cuts):
**G** = moves the goal, passing and gain on unseen weeks (kit C6/C14), not more evidence;
**M** = measurability created, or a wrong number prevented, on the next similar wave;
**D** = decidable from records that exist today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat of a prior cut's ask (5 = new evidence this cut). Ties break on **G**.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **In a mass sweep, publish queue, flip, span differences and arrival rank separately, and never rank seats by READY->done.** Wave247 re-proves the split at n=21: queue 783-893 s (range 110 s) carries the total variance (987-1124 s) while flip holds 203-231 s (range 28 s); READY span 198 s -> done span 61 s (-137 s) makes git10's 1061 s a position (7th of 21 in all orders, median +22 s), not a speed. Pooling flip across sweep sizes (227 s here vs 234 s at n=20 in wave241 vs 222 s for git11 here) manufactures a trend out of n. | 3 | 5 | 5 | 5 | 4 | **22** |
| 2 | **Grade first-try only with a FIX carrier, and label it "in-evidence".** git10 passes every git carrier (1 squash, single create, blob == HEAD, ancestor) and carries no brief FIX relay — yet its own payload proved git23 in wave241 passed the identical carriers while carrying a brief-proven FIX round between two READYs. A first-try verdict without the hub FIX note (or its brief relay) is a bounded negative and must be printed as one. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Keep the three clocks tiered in every brief and study: READY (B), squash committer (M), done (B).** This cut is point-valued only because all three exist per seat (1061 s = 834 s + 227 s for git10; the full 21-seat table the same way). Where a READY sha is absent in the auditing clone, quote READY->LANDED at brief tier and the squash->flip leg at git tier — never relabel one as the other (F6). | 3 | 5 | 5 | 5 | 3 | **21** |
| 4 | **Report the pre-READY share beside every filing->done headline.** 72.83% here (2844 s of 3905 s, E9) against 88.98% for this seat's predecessor subject: the share is a filed-clock statement whose internal split is NIC in this clone (E2). A filing->done ranking without the share rewards rows filed late, not rows landed fast. | 3 | 4 | 5 | 5 | 3 | **20** |
| 5 | **Keep the payload self-contained before the first push: READY sha and CHECK outputs in the first pushed bytes, and refill on the double probe.** The wave241 payload's READY stanza (`481d17f`) survives in the landed blob while the builder object and branch are gone here (F6); and the fill21 wave was filed 172 s after probe 2 (430 s after git10's done, E11). Ranked last jointly: each half was already asked by a prior cut. | 4 | 4 | 4 | 4 | 2 | **18** |

**Winner: rule 2 by score (23/25) — DO THIS FIRST: no first-try verdict without its FIX
carrier; print "first-try-in-evidence" with the carriers named.** Rule 1 (22/25) is the
standing reporting rule the wave table already executes; rule 2 wins on this cut because
git10 is the one seat where the counterexample and the verdict live in the same chain: the
payload that landed in `a993d77` is the study that proved a single squash cannot grade
first-try (F4), and applying its own rule to itself is the only honest verdict available.
First executable step: (a) the next mass-wave brief relays, per seat, the READY second and
done second (this fill21 brief does) *and* an explicit FIX-carrier line (`none relayed` or
the FIX/re-READY chain with instants, as this brief's wave241 predecessor did for git23);
(b) the next landing study prints per-seat queue/flip/total with sweep n, span differences
per leg, position in READY/squash/done orders, and the first-try carrier list before any
pooled number; (c) rules 3-5 are reporting rules on the next landing studies, no code and
no new rule on the lander.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any
age named. The freshness tool thresholds are 60-day tool / 2-year method
(`tools/study_freshness_check.py:2-8`).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill21 brief (t_2612130151474f1cc0): audited row t_26121300393228bbc6 SEEN+READY 01:26:56Z done 01:44:37Z [fill20]; the other twenty allocations' READY/done pairs; sweep window 01:44:18Z-01:45:19Z; probes 01:46:06Z + 01:48:55Z OPEN=0 identical; scoped landed >=1074 (cycle247); BURST rows on 404-mirror wait for BRIEF-MIRROR | 2026-12-13 | data (0d) | E3, E6, E9-E11; wave table READY/done columns; F1-F3 |
| S2 | Landed squash `a993d773844b42942eb0c208a487b1e28e7e8a78` (`git show -s`/`--stat`/`rev-parse`/`merge-base`, this clone): parent `761ab407`, tree `39620db4`, author == committer 2026-12-12T20:40:50-05:00 = 2026-12-13T01:40:50Z, 1 file `studies/git10-wave241-landing-1212.md` +563 -0, blob `18e3e99f` == blob at HEAD, ancestor exit 0 | 2026-12-13 | tool/git (0d) | E5, E7-E8; F1, F4, F6 |
| S3 | Wave247 squash sequence (tool/git, this clone, 2026-12-13): the twenty companion squashes read by `git log --all --grep <row id>` per allocated row (exactly 1 hit each, 21/21 with the subject), committer stamps 01:40:27Z-01:41:56Z converted from -0500; their READY/done relays are S1 | 2026-12-13 | tool/git (0d) | E10; F1-F2, F5; wave table squash column |
| S4 | Subject payload `studies/git10-wave241-landing-1212.md` (Study date line in that file: 2026-12-12): predecessor subject 1083 s = 849 s + 234 s at `:229-241`, 88.98% pre-READY share at `:371-374`, FIX-carrier counterexample at `:381-392`, payload READY sha quote at `:554-556` | 2026-12-12 | tool (1d) | E4; F1, F3-F6; audit-of-audit chain |
| S5 | Mass-sweep method and corroborating wave table: `studies/git11-wave247-landing-1212.md` (Study date 2026-12-13): its row for git10 at its wave table (position 7, queue 834 s, flip 227 s, total 1061 s), span discipline and ranked-lesson criteria shape | 2026-12-13 | method (0d) | E10; F1-F2; Ranked conclusion criteria |
| S6 | Push-path and gate code (tool, this clone): `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:474-476` (BURST 404 note, `nobrief`), `:537-538` (SEEN then `READY <branch> <sha12>` writers; last touch `d5cdeba`, 2026-12-12); `superleader/land_gate.py:51,110-159` (`decide()`: newest READY decides, FIX after it holds, READY sha prefix-match; last touch `2bc5454`, 2026-12-09) | 2026-12-12 | tool (1d) | E2-E3, E8; F3-F4 |
| S7 | Row-id decode convention: `tests/test_fill23_claim_to_land_1210.py:147` ("first 12 digits as YYMMDDHHMMSS UTC; validated 2026-12-10" in that file's definitions) | 2026-12-10 | method (3d) | E1, E9, E11; filing instants |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, `:2-8`; last commit in this clone `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (3d) | source age classes; CHECK |
| S9 | Proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, median and share above | 2026-12-13 | proven math | E9-E11; wave table; Findings |

Dated tally: S1-S8 = 8 dated sources, every tool/data source inside the 60-day threshold and
every method source inside the 2-year threshold at the 2026-12-13 reference; S9 is proven
math, named and excluded from the tally per the brief. No number above rests on an invented
timestamp: hub seconds without a relay are NIC (E2), and the builder tip absent from this
clone is named, never filled (E4).

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill21 brief, cited at its 2026-12-13T01:48:55Z probe and never re-measured:
READY rows still pending the lander from the remainder of READY46 not in this wave; BURST
rows claimed on the 404-mirror (fill3g brief seats git1/git4/git21 + others) — a claimed row
whose brief is not readable waits for BRIEF-MIRROR or a leader slice rather than rebuilding
the brief; scoped landed >=1074 (cycle247). None of these is this row's work and none is
re-counted here.

## Risks

- Hub instants (the READY 01:26:56Z, the done_at 01:44:37Z, both probes, the twenty
  companions' READY/done relays, scoped landed) are brief-relayed, not read from a live
  board this run.
- The SEEN and READY seconds are relayed fused (E3): 1061 s is the point if the relay names
  the READY second and an upper bound if it names the SEEN second.
- The builder tip sha is quoted by the payload but the object is absent in this clone (E4);
  "first-try-in-evidence" is a bounded negative about FIX rounds on named carriers, not a
  push count, and the push count is NIC (F4).
- Filing instants rest on the row-id decode (S7); the pre-READY share inherits that proxy,
  and its internal split is NIC (E2).
- The git9/git20 READY tie at 01:26:09Z makes positions 2-3 order-dependent on the
  tie-break and swaps their squash order; git10's position 7 is unaffected (no tie at
  01:26:56Z, and its squash/done neighbours are unambiguous).
- The same-seat pairing (F5) compares two different waves (n=20 fill20-cycle241 vs n=21
  fill21-cycle247) with different fill mixes; it is reported as arithmetic, not a trend.
- `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present
  before this row's first edit; model/MCP/subagent config). It is not this row's work, stays
  unstaged, and is never committed by this row; the commit adds this study file by explicit
  path, never `git add -A` (in-tree precedent `studies/git10-wave241-landing-1212.md:42-47`).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave247-landing-1212.md`
  -> floor >= 5 (Done-when 1); measured output below on the final file state.
- Freshness: `python3 tools/study_freshness_check.py studies/git10-wave247-landing-1212.md`
  -> exit 0, no STALE line expected (all sources dated 2026-12-09 or later).
- Replay proofs: `git log --all --grep=t_26121300393228bbc6 --oneline` (1 line);
  `git rev-parse a993d77:studies/git10-wave241-landing-1212.md` ==
  `git rev-parse HEAD:studies/git10-wave241-landing-1212.md`;
  `git merge-base --is-ancestor a993d77 HEAD` (exit 0);
  `git cat-file -t 481d17fa9e6b7e04eec2306450a1818e73487f1f` (fails in this clone, E4).
- Suite: `python3 -m pytest -q` -> whole suite green expected; this row adds one markdown
  file and changes no code.

## CHECK output (measured on the final file state; see READY note on the row)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-wave247-landing-1212.md
33
$ python3 tools/study_freshness_check.py studies/git10-wave247-landing-1212.md
studies/git10-wave247-landing-1212.md: dated=19 oldest=2026-12-09 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 183.75s (checker sub-agent run, exit 0)
```

## READY

READY: branch `burst/t_2612130151474f1cc0`; sha recorded on the row note with the CHECK
outputs above, per Done-when 3 (branch/sha + CHECK output). Subject landed sha
`a993d773844b42942eb0c208a487b1e28e7e8a78` (git-measured, ancestor of HEAD, blob-equal).
The harness-written `opencode.json` modification present in this worktree is outside this
row's FILES and is not staged by this row.

## FILES

- studies/git10-wave247-landing-1212.md (new; the only file this row adds).
