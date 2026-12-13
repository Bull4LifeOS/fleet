# git11 wave247 landing 1212: audited row t_2612122357424be8e4 — SEEN+READY 2026-12-13T01:27:24Z (brief tier B) -> squash `b57f3b3` 01:41:02Z (git tier M) -> done 01:44:44Z (B): READY->done 1040 s point (818 s queue + 222 s flip), 10th of 21 in READY, squash and done orders, median total 1039 s, first-try in the bounded FIX sense, and the 198 s READY span compressing to a 61 s done span is sweep position arithmetic, not seat speed

Study date: 2026-12-13
Seat: git11 · Audited row: t_2612122357424be8e4 (SL-GOAL fill4d; its payload is
`studies/git11-wave238-landing-1212.md`) · This (fill21) row: t_261213015148afed05
Slug: `git11-wave247-landing-1212` · File: `studies/git11-wave247-landing-1212.md`
Vehicle landed by the audited row: `studies/git11-wave238-landing-1212.md` (squash
`b57f3b39c150da5922e2a9b2b39bf10fc70907f3`, parent `7dc4fb28dbf49f09d04651018abe809a84a87451`,
tree `acd3ab80c95ade5c3d7bd95a980d692c7c571d97`, 1 file +231 -0, tier M)

FILES: `studies/git11-wave247-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git11-wave247-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git11-wave247-landing-1212.md` -> 0 lines; no
`*wave247*` file exists in `studies/` in this clone. No row landed this slug first, so
nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill21 brief — the burst_lander swept READY rows
  with `done_at` 2026-12-13T01:44:18Z-01:45:19Z, zeroing the twenty-one allocated
  seats; leader probes 2026-12-13T01:46:06Z and 2026-12-13T01:48:55Z identical,
  OPEN=0 each; scoped landed >=1074 (cycle247); restores open >=50 and every-seat >=1.
  Its allocation relays the audited row's SEEN+READY at 01:27:24Z with done 01:44:44Z
  [fill4d], and the other twenty seats' READY/done pairs used in the wave table below.
- Repo freeze (tier M): this worktree HEAD `325df5331888150e7be391e2b932b7100c932c67`
  measured this run; the audited squash `b57f3b3` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M, `date -u`): 2026-12-13T02:04:38Z, read this session
  before the first content edit to this file. The fleet study date stays 2026-12-13
  (the recent `-1212` studies in this tree use 2026-12-13 under a `-1212` slug).
- Subject clocks: filed 2026-12-12T23:57:42Z (tier D, row-id decode
  `261212235742`); SEEN+READY 2026-12-13T01:27:24Z (B); squash committer
  2026-12-13T01:41:02Z (M, converted from `2026-12-12T20:41:02-05:00`); done
  2026-12-13T01:44:44Z (B); probes 01:46:06Z + 01:48:55Z (B); this row filed
  2026-12-13T01:51:48Z (D, decode `261213015148`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
ancestor check). **B** = brief-relayed hub clock (no live board read is claimed; hub
note instants are not in this clone — `notes_of` drops `at`,
`burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed payload in this clone. **NIC** = not in
clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` ->
No such file or directory; `tools/` holds only `study_freshness_check.py`), so this
5-part note ships inside the row's only file, as in
`studies/git11-wave238-landing-1212.md:40-77` and
`studies/git44-wave244-landing-1212.md:15-27`. No claim is made that the named door
test passes; the operative checks are the brief CHECK, the freshness tool and the
full suite.

- ASKS: audit this seat's just-landed row t_2612122357424be8e4 (brief: SEEN+READY
  01:27:24Z, done 01:44:44Z) [fill4d]: its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha -> LANDED note sha/at,
  the READY->LANDED latency, first-try or FIX rounds, its place in the wave247 drain
  of twenty-one seats, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + note timestamps; state freeze times; never
  invent numbers.
- BEST: extend this seat's own audit-of-audit chain (the audited row wrote
  `studies/git11-wave238-landing-1212.md`, which audited the fill10 predecessor) and
  the mass-sweep queue/flip split of `studies/git34-wave241-landing-1212.md`
  (2026-12-13, n=20), updated to this cut's n=21. What is new here: every one of the
  twenty-one squash seconds is git-measurable in this clone (each subject row id
  names exactly one squash), so queue/flip/total are point values for the whole
  wave, and git11 sits 10th in READY, squash and done orders alike — the cleanest
  position-arithmetic case in the chain.
- DATA: (a) brief clocks (B): SEEN+READY 01:27:24Z, done 01:44:44Z, sweep window
  01:44:18Z-01:45:19Z, probes 01:46:06Z/01:48:55Z OPEN=0, scoped landed >=1074
  cycle247, plus the other twenty READY/done pairs; (b) measured in this clone (M):
  squash `b57f3b3` (parent `7dc4fb28`, tree `acd3ab80`, author == committer =
  B4L Fleet, both 2026-12-12T20:41:02-05:00 = 2026-12-13T01:41:02Z, 1 file +231),
  blob at squash == blob at HEAD (`cbfd4e70e1d3`, see E7), ancestor exit 0, exactly
  1 commit in `--all` names the row id, no ref names the row branch, builder sha
  `db48c2b35ecc8e426fb7bc917ff282e990c71fb2` (quoted by the payload) absent
  (`git cat-file` fatal); (c) the other twenty squashes read the same way by row id
  (wave table below, tier M).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave247 table for the 21 allocated seats (READY B, squash M, done B);
  (4) latency decomposition (filing / queue / flip legs, span differences);
  (5) first-try bounded negative; (6) sources; (7) ranked lessons; (8) CHECK,
  freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave247
  table (21 seats, squash seconds git-measured), latencies point-valued
  (818 s / 222 s / 1040 s / 6422 s), 9 dated sources, ranked conclusion
  (first = do first), CHECK/freshness/suite measured below.

## Question

My fill4d row t_2612122357424be8e4 posted SEEN+READY at 01:27:24Z and landed in
wave247 at 01:44:44Z, one of twenty-one seats zeroed in a 61 s sweep window. What
does its note chain prove, what did READY->LANDED cost, was it first-try or FIX
rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 1040 s as a *point value* (READY->squash
818 s + squash->flip 222 s), essentially the wave median (1039 s, +1 s) — not a
seat-speed reading: READY seconds spread over 198 s collapse through an 89 s squash
span into a 61 s done span (span difference -137 s), so position in the sweep, not
the seat, sets the leg. 83.8% of filing->done (5382 s of 6422 s) is pre-READY wait
with no measurable split in this clone; and there is no FIX round and no relayed
stall for this row (F4).

## Evidence table — audited row t_2612122357424be8e4

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T23:57:42Z (row-id digits `261212235742`) | D | the row existed from that instant | when git11 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | ordering only; no seconds for this row in the brief allocation or in this clone (board not in clone, `.superleader/` gitignored) | B ordering + NIC seconds | the chain form the fleet uses before SEEN (`notes_of` keeps `by`+`note`, drops `at`, `burst/supervisor.py:102-106`) | any claim, mirror or pulse second; the claim->work split |
| E3 | SEEN + READY at | 2026-12-13T01:27:24Z | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha = `git rev-parse HEAD` truncated to 12 at `:532,538`) | the pytest tail text or agent/model seconds on the SEEN note |
| E4 | READY sha / builder tip | `db48c2b35ecc8e426fb7bc917ff282e990c71fb2` quoted by the payload (`studies/git11-wave238-landing-1212.md:225`); `git cat-file` fatal here; no ref names `burst/t_2612122357424be8e4` | P + M (absence) | the payload recorded its first-added commit as its READY sha; the branch copy is gone from this clone | the builder tip's bytes, or equality against the squash by sha identity |
| E5 | Landed squash | `b57f3b39c150da5922e2a9b2b39bf10fc70907f3`, parent `7dc4fb28dbf49f09d04651018abe809a84a87451`, tree `acd3ab80c95ade5c3d7bd95a980d692c7c571d97`, author == committer = B4L Fleet, both 2026-12-12T20:41:02-05:00 = 2026-12-13T01:41:02Z, 1 file +231 -0 (`studies/git11-wave238-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the destroyed leg, E4) |
| E6 | LANDED note / done_at | sha `b57f3b3`, at 2026-12-13T01:44:44Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 222 s, inside the 01:44:18Z-01:45:19Z sweep window | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `cbfd4e70e1d3cfb1a9979d461f73e8492bb4587e` at `b57f3b3` == blob at HEAD for the wave238 file; ancestor exit 0 | M | the lander squashed exactly what the current main carries for this path; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row (`--grep` = 1 hit, measured); this brief relays no FIX and no stall/BURST attempt for git11 | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX note with no git trace; any failed attempt before the SEEN note |
| E9 | Latencies (subject) | filing->READY 5382 s; READY->squash 818 s; squash->done 222 s; READY->done 1040 s (17m20s); filing->done 6422 s (1h47m02s); pre-READY share 83.8%, READY->done share 16.2% | B + D + M | every leg is a point value (READY and done relayed, squash measured) | the split of filing->READY into claim/work/wait (NIC, E2) |
| E10 | Wave position (n=21) | READY span 198 s (01:25:34Z-01:28:52Z) -> squash span 89 s (01:40:27Z-01:41:56Z) -> done span 61 s (01:44:18Z-01:45:19Z); git11 is 10th of 21 in READY, squash and done orders; queue 783-893 s (median 816 s), flip 203-231 s (median 221 s), total 987-1124 s (median 1039 s) | B + M | the sweep compresses spans (-109 s into squash, -28 s into flip, -137 s overall) and git11's 1040 s is the median total +1 s | any per-seat speed ranking from these legs (position is set by the READY second) |
| E11 | Refill leg (this fill21 row) | done 01:44:44Z -> probe 01:46:06Z (82 s, OPEN=0) -> probe 01:48:55Z (169 s later, OPEN=0) -> this row filed 2026-12-13T01:51:48Z (D) = 424 s after done, 173 s after probe 2 | B + D | the fill21 wave was filed 173 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave247 table — the 21 allocated seats (READY B, squash M, done B)

Squash seconds are the committer stamps of the single squash naming each subject row
id, converted to UTC this run; READY and done seconds are the brief relays. Queue =
squash - READY; flip = done - squash; total = done - READY. Rows in READY order.
The audited seat is the git11 row.

| Pos | Seat | READY (B) | Squash (M) | Done (B) | Queue | Flip | Total | Squash sha12 |
|---:|---|---|---|---|---:|---:|---:|---|
| 1 | git22 | 01:25:34 | 01:40:27 | 01:44:18 | 893 | 231 | 1124 | `2b88b83cef95` |
| 2 | git9 | 01:26:09 | 01:40:34 | 01:44:23 | 865 | 229 | 1094 | `ba3552b2965d` |
| 3 | git20 | 01:26:09 | 01:40:30 | 01:44:20 | 861 | 230 | 1091 | `fae06468a154` |
| 4 | git13 | 01:26:15 | 01:40:37 | 01:44:27 | 862 | 230 | 1092 | `a1eed100e618` |
| 5 | git19 | 01:26:20 | 01:40:41 | 01:44:30 | 861 | 229 | 1090 | `5622eac94499` |
| 6 | git16 | 01:26:42 | 01:40:45 | 01:44:33 | 843 | 228 | 1071 | `761ab4075f7b` |
| 7 | git10 | 01:26:56 | 01:40:50 | 01:44:37 | 834 | 227 | 1061 | `a993d773844b` |
| 8 | git42 | 01:27:10 | 01:40:53 | 01:44:39 | 823 | 226 | 1049 | `dc35370de511` |
| 9 | git35 | 01:27:22 | 01:40:58 | 01:44:41 | 816 | 223 | 1039 | `7dc4fb28dbf4` |
| 10 | **git11** | **01:27:24** | **01:41:02** | **01:44:44** | **818** | **222** | **1040** | **`b57f3b39c150`** |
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

Summary (stdlib `datetime` recomputation over the table): READY span 198 s, squash
span 89 s, done span 61 s (span differences -109 s, -28 s, -137 s overall); queue
783-893 s (range 110 s, median 816 s), flip 203-231 s (range 28 s, median 221 s),
total 987-1124 s (range 137 s, median 1039 s). Git11 (`b57f3b39c150`, 10th in all
three orders) has queue 818 s, flip 222 s, total 1040 s. The queue leg carries most
of the total variance (110 s of the 137 s range) because the earliest READY waits
longest for the squash burst; the flip leg is tight (28 s range) because it is the
sweep's note phase after the burst. The one order swap in the whole wave is the
git9/git20 READY tie at 01:26:09Z (positions 2-3 in both orders by the tie-break
used here).

## Findings

- **F1 — Point decomposition, median seat.** READY->done 1040 s = queue 818 s
  (READY B -> squash M) + flip 222 s (squash M -> done B) (E9). Against the wave
  medians (queue 816 s, flip 221 s, total 1039 s) git11 is +2 s / +1 s / +1 s —
  the median seat, not an outlier in any leg (E10). The predecessor cut on this
  seat (`studies/git11-wave238-landing-1212.md`, n=4) was 915 s with a 188 s flip;
  the two must not be pooled — sweep size differs (21 vs 4) and the flip here is
  mass-sweep note-phase wait, the wave241 discipline (S4).
- **F2 — Span compression is position arithmetic.** READY seconds spread over
  198 s collapse to an 89 s squash span and a 61 s done span (E10, wave table).
  Earliest READY (git22, 01:25:34Z) mechanically carries the largest queue
  (893 s) and total (1124 s); latest READY (git30, 01:28:52Z) the smallest total
  (987 s). Any ranking of seats by READY->done in a mass sweep ranks their READY
  second, not their speed.
- **F3 — Pre-READY dominates and is unmeasurable in-clone.** Filing->done is
  6422 s, of which filing->READY is 5382 s (83.8%) (E9). The claim/BURST-404 ->
  BRIEF-MIRROR -> AGENT-PULSE seconds are NIC (E2: `notes_of` drops `at`,
  `burst/supervisor.py:102-106`), so the 5382 s cannot be split into claim, work
  and queueing from this clone. Publishing the 83.8% beside the headline keeps
  that honesty visible; the predecessor cut measured 87.0% the same way
  (`studies/git11-wave238-landing-1212.md:105`).
- **F4 — First-try, bounded.** Exactly one commit in `--all` names the row
  (the squash, E5/E8); the brief relays no FIX note and no stall attempt for
  git11. The gate would hold a FIX-after-READY landing
  (`superleader/land_gate.py` `decide()`), so a FIX round that reached landing
  would have had to clear a new READY — none is relayed. This is a bounded
  negative about FIX rounds after READY, not a push count (E4 is NIC).
- **F5 — Destroyed builder leg, payload self-contained by restatement.** The
  payload quotes builder sha `db48c2b35ecc8e426fb7bc917ff282e990c71fb2` as the
  commit that first added the wave238 file (`studies/git11-wave238-landing-1212.md:225`),
  but that object is absent in this clone and no branch ref survives (E4, tier M).
  What survives is blob-level: the squash blob `cbfd4e70e1d3` equals HEAD's blob
  for the path (E7). READY sha and squash sha are therefore separate labelled
  clocks: `db48c2b` (P) proves a READY was posted with that tip;
  `b57f3b3` (M) proves what landed. Never read one as the other.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (same shape as the wave241/wave244 cuts):
**G** = moves the goal, passing and gain on unseen weeks (kit C6/C14), not more
evidence; **M** = measurability created, or a wrong number prevented, on the next
similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 = new
evidence this cut). Ties break on **G**.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **In a mass sweep, publish queue, flip and the span differences separately, and never rank seats by READY->done.** Wave247 proves the split is load-bearing a second consecutive mass cut: queue 783-893 s (range 110 s) carries the total variance (987-1124 s) while flip holds 203-231 s (range 28 s) as sweep note-phase wait after an 89 s squash burst; READY span 198 s -> done span 61 s (-137 s) makes git11's 1040 s a position (10th of 21 in all orders, median +1 s), not a speed. Pooling flip across sweep sizes (222 s here vs 188 s at n=4 vs 233 s at n=20) manufactures a trend out of n. | 3 | 5 | 5 | 5 | 4 | **22** |
| 2 | **Keep the three clocks tiered in every brief and study: READY (B), squash committer (M), done (B).** This cut is point-valued only because all three exist per seat (1040 s = 818 s + 222 s for git11; the full 21-seat table the same way). Where a READY sha is absent in the auditing clone, quote READY->LANDED at brief tier and the squash->flip leg at git tier — never relabel one as the other (F5). | 3 | 5 | 5 | 5 | 3 | **21** |
| 3 | **Report the pre-READY share beside every filing->done headline.** 83.8% here (5382 s of 6422 s, E9): it is the only leg no landing clock measures, and its internal split is NIC in this clone (E2). A filing->done ranking without the share rewards rows filed late, not rows landed fast. | 3 | 4 | 5 | 5 | 3 | **20** |
| 4 | **Refill on the double probe, and publish the probe->filing leg beside the flip.** Probes 169 s apart both OPEN=0 (01:46:06Z, 01:48:55Z); this row filed 173 s after probe 2 (424 s after git11's done, E11). Filing is fast; the filed->branch dispatch leg is the wait a zeroed seat actually feels, and it belongs in the next cut beside queue/flip. | 3 | 4 | 4 | 4 | 3 | **18** |
| 5 | **Keep the payload self-contained before the first push: READY sha and CHECK outputs in the first pushed bytes.** Proved again on this seat: the wave238 payload's READY stanza survives in the landed blob (F5) while the builder object `db48c2b` and the branch are gone here (E4). Ranked last only because the predecessor cut already asked it. | 4 | 4 | 4 | 4 | 1 | **17** |

**Winner: rule 1 (22/25) — DO THIS FIRST: publish queue, flip and span differences
per mass sweep, never pool flip across sweep sizes, and never rank seats by
READY->done.** First executable step: (a) the wave table above is the template —
the next mass-wave study for any seat publishes per-seat queue/flip/total with
sweep n, span differences per leg, and position in READY/squash/done orders before
any pooled number; (b) briefs relaying a wave carry the single READY second and
done second per seat (this fill21 brief does), and the squash seconds are read
from git by row id (this cut: exactly one squash per subject row, 21/21);
(c) rules 2-5 are reporting rules on the next landing studies, no code and no new
rule on the lander.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
math any age named. The freshness tool thresholds are 60-day tool / 2-year method
(`tools/study_freshness_check.py:2-8`).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill21 brief (t_261213015148afed05): audited row t_2612122357424be8e4 SEEN+READY 01:27:24Z done 01:44:44Z [fill4d]; the other twenty allocations' READY/done pairs; sweep window 01:44:18Z-01:45:19Z; probes 01:46:06Z + 01:48:55Z OPEN=0 identical; scoped landed >=1074 (cycle247); BURST rows on 404-mirror wait for BRIEF-MIRROR | 2026-12-13 | data (0d) | E3, E6, E9-E11; wave table READY/done columns; F1-F2 |
| S2 | Landed squash `b57f3b39c150da5922e2a9b2b39bf10fc70907f3` (`git show -s`/`--stat`/`rev-parse`/`merge-base`, this clone): parent `7dc4fb28`, tree `acd3ab80`, author == committer 2026-12-12T20:41:02-05:00 = 2026-12-13T01:41:02Z, 1 file `studies/git11-wave238-landing-1212.md` +231 -0, blob `cbfd4e70e1d3` == blob at HEAD, ancestor exit 0 | 2026-12-13 | tool/git (0d) | E5, E7-E8; F1, F4-F5 |
| S3 | Wave247 squash sequence (tool/git, this clone, 2026-12-13): the twenty companion squashes read by `git log --all --grep <row id>` per allocated row (exactly 1 hit each), committer stamps 01:40:27Z-01:41:56Z converted from -0500; their READY/done relays are S1 | 2026-12-13 | tool/git (0d) | E10; F1-F2; wave table squash column |
| S4 | Subject payload `studies/git11-wave238-landing-1212.md` (Studies date line in that file: 2026-12-12): its identity as this row's vehicle, payload READY sha quote at `:225`, predecessor latencies at `:105` | 2026-12-12 | tool (1d) | E4; F3, F5; audit-of-audit chain |
| S5 | Mass-sweep method: `studies/git34-wave241-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=20, span discipline, ranked-lesson criteria shape | 2026-12-13 | method (0d) | F1-F2; Ranked conclusion criteria |
| S6 | Newest-cycle method: `studies/git44-wave244-landing-1212.md` (Study date 2026-12-13): tiered freeze/evidence form, single-squash negative for FIX, probe->refill legs | 2026-12-13 | method (0d) | E8, E11; F4 |
| S7 | Latency bounds discipline: `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10) and `studies/ready-verdict-latency-1212.md` (Study date 2026-12-12) | 2026-12-10 | method (3d) | leg framing; F1 |
| S8 | Push-path and gate code (tool, this clone): `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then `READY <branch> <sha12>` writers); `superleader/land_gate.py:110-117` (`decide()`: newest READY decides, no FIX after it) | 2026-12-13 | tool (0d) | E2-E3, E8; F4 |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, `:2-8`; last commit in this clone 2026-12-10 as recorded at `studies/git11-wave238-landing-1212.md:210`) | 2026-12-10 | tool (3d) | source age classes; CHECK |
| S10 | Proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, median and share above | 2026-12-13 | proven math | E9-E11; wave table; Findings |

Dated tally: S1-S9 = 9 dated sources, every tool/data source inside the 60-day
threshold and every method source inside the 2-year threshold at the 2026-12-13
reference; S10 is proven math, named and excluded from the tally per the brief.
No number above rests on an invented timestamp: hub seconds without a relay are
NIC (E2), and the builder tip absent from this clone is named, never filled (E4).

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill21 brief, cited at its 2026-12-13T01:48:55Z probe and never
re-measured: READY rows still pending the lander from the remainder of READY46 not
in this wave; BURST rows claimed on the 404-mirror (fill3g brief seats git1/git4/git21
+ others) — a claimed row whose brief is not readable waits for BRIEF-MIRROR or a
leader slice rather than rebuilding the brief; scoped landed >=1074 (cycle247).
None of these is this row's work and none is re-counted here.

## Risks

- Hub instants (the READY 01:27:24Z, the done_at 01:44:44Z, both probes, the
  twenty companions' READY/done relays, scoped landed) are brief-relayed, not
  read from a live board this run.
- The builder tip sha12 is quoted by the payload but the object is absent in this
  clone (E4); "first-try" is a bounded negative about FIX rounds, not a push
  count, and the push count is NIC.
- Filing instants rest on the row-id decode (S1 allocation ids); the pre-READY
  share inherits that proxy, and its internal split is NIC (E2).
- The git9/git20 READY tie at 01:26:09Z makes positions 2-3 order-dependent on
  the tie-break; git11's position 10 is unaffected (no tie at 01:27:24Z).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave247-landing-1212.md`
  -> floor >= 5 (Done-when 1); measured output below on the final file state.
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave247-landing-1212.md`
  -> exit 0, no STALE line expected (all sources dated 2026-12-10 or later).
- Replay proofs: `git log --all --grep=t_2612122357424be8e4 --oneline` (1 line);
  `git rev-parse b57f3b3:studies/git11-wave238-landing-1212.md` ==
  `git rev-parse HEAD:studies/git11-wave238-landing-1212.md`;
  `git merge-base --is-ancestor b57f3b3 HEAD` (exit 0);
  `git cat-file -t db48c2b35ecc8e426fb7bc917ff282e990c71fb2` (fails in this clone, E4).
- Suite: `python3 -m pytest -q` -> whole suite green expected; this row adds one
  markdown file and changes no code.

## CHECK output (measured on the final file state; see READY note on the row)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave247-landing-1212.md
35
$ python3 tools/study_freshness_check.py studies/git11-wave247-landing-1212.md
studies/git11-wave247-landing-1212.md: dated=20 oldest=2026-12-10 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 162.40s (exit 0; checker sub-agent run on the same suite: 5093 passed, 4 skipped, 312 xfailed)
```

## READY

READY: branch `burst/t_261213015148afed05`; sha recorded on the row note with the
CHECK outputs above, per Done-when 3 (branch/sha + CHECK output). Subject landed
sha `b57f3b39c150da5922e2a9b2b39bf10fc70907f3` (git-measured, ancestor of HEAD,
blob-equal). The harness-written `opencode.json` modification present in this
worktree is outside this row's FILES and is not staged by this row.

## FILES

- studies/git11-wave247-landing-1212.md (new; the only file this row adds).
