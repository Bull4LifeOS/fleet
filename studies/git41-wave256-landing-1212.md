# git41 wave256 landing 1212: auditing my own fill15 row t_26121302524357d880 (the wave252 study) — SEEN+READY 2026-12-13T03:13:49Z, squash `47a08d8f` 03:46:10Z, done 03:49:23Z — READY->done 2134 s as a point (1941 s READY->squash + 193 s squash->done), 4.5 s above the 2129.5 s core-20 median, position 11 of 22 in squash and done order (10 of 20 in READY order, git4/git37 excluded), span differences -516 s (core READY->done) and -229 s (squash->done), filed->done 3400 s with 57.1% in READY->squash

Study date: 2026-12-13
Seat: git41 · Audited row: t_26121302524357d880 (SL-GOAL fill15 study row, cycle252;
its payload is `studies/git41-wave252-landing-1212.md`) · This (fill22b) row:
t_261213035725c49fa1
Slug: `git41-wave256-landing-1212.md` · File: `studies/git41-wave256-landing-1212.md`
Vehicle landed by the audited row: `studies/git41-wave252-landing-1212.md` (squash
`47a08d8fb30cfac6cd52b58d22976ce896181c5e`, 1 file +335 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git41-wave256-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git41-wave256-landing-1212.md` -> 0 lines. No row
landed this slug first, so nothing is stood down and this file is written. This row's
own brief was readable in the task text, so no BRIEF-MIRROR wait triggered for this
row. Stand-down check was also the red run of this row's CHECK: the brief's
`grep -cE` on the absent file exited 2 before the first write (measured this run).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22b brief (cycle256 replacements); the
  burst_lander landed git rows (done_at 03:48:50Z-03:50:09Z on 2026-12-13, the sweep
  this row audits; the twenty-two allocation `done_at` values below span
  03:48:52Z-03:50:09Z), leader probes 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z
  each OPEN=0 (identical zero-set), scoped landed >=1192 (cycle256); other open rows:
  READY remainder pending lander (7 claimed READY) + fill23 mirror-only claimed
  awaiting seat runs, BURST rows claimed/todo on the 404-mirror (fill23/fill2 briefs).
- Repo freeze (tier M): HEAD `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`, committer
  2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z — a later fill23 squash, not the
  last audited squash, so every audited squash is an ancestor of HEAD
  (`git merge-base --is-ancestor 47a08d8f HEAD` and for the last allocated squash
  `c4dedcc0`, both exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T04:04:24Z (`date -u`, read this session
  before the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops the event `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) or stdlib
`datetime` arithmetic on labelled clocks. **P** = quoted by a landed payload in this clone.
**n/p** = not published in this clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
no such file), so this 5-part note ships inside the row's only file, as in
`studies/git41-wave252-landing-1212.md:44-83`.

- ASKS: audit my own just-landed fill15 row t_26121302524357d880 (brief: SEEN+READY
  03:13:49Z, done 03:49:23Z, [fill15]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, its place in the cycle256 sweep of
  twenty-two, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave241 -> wave249 -> wave252 -> this file)
  and its span-difference form, instead of rebuilding the method. What is new here,
  against wave252: (a) the twenty-two allocated squashes sit in a 24-commit segment
  with two interior ride-alongs (git3-wave249, git8 SL-X), so "consecutive" must be
  bounded, not asserted; (b) two seats (git4, git37) carry no relayed READY second,
  so the latency population is 20, not 22; (c) this time the builder branch ref
  survives in the clone (`refs/remotes/origin/burst/t_26121302524357d880` tip
  `43f56fc5`), so git41's builder tip is replayable — wave252's builder object was not.
- DATA: (a) brief clocks (B): SEEN+READY 03:13:49Z, done 03:49:23Z, probes
  03:51:09Z / 03:54:02Z OPEN=0, scoped landed >=1192 cycle256, twenty-two allocations
  with `done_at` for all twenty-two, READY seconds for twenty (git37 SEEN-only at
  03:13:18Z; git4 none relayed), a 12-char builder-sha prefix for git39
  (`0e8d22e7f1be`) only; (b) measured in this clone (M): squash `47a08d8f` (parent
  `ab082925` git39, tree `972f048c`, author == committer, both
  2026-12-12T22:46:10-05:00 = 2026-12-13T03:46:10Z, 1 file +335), blob `d68be093`
  at the squash == blob at HEAD, branch ref surviving (above), exactly 1 squash per
  allocated row (swept over all twenty-two); (c) the 24-commit segment
  `6d0fb38f^..c4dedcc0` (03:41:50Z-03:46:56Z) read the same way (table below), plus
  a producer-row sweep over the twenty-two vehicles.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) sweep table for the 22 allocated seats in squash order, ride-alongs named;
  (4) latency decomposition (filed / READY / squash / done) with both span
  differences and the git4/git37 exclusion; (5) first-try bounded negative, checked
  against the surviving branch ref; (6) producer-row sweep; (7) sources;
  (8) ranked lessons; (9) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with LANDED sha,
  sweep table (22 allocated in a bounded 24-commit segment), point latencies
  (1266 s + 1941 s + 193 s; READY->done 2134 s), span differences -516 s and -229 s,
  8 dated counted sources, ranked conclusion (first = do first),
  CHECK/freshness/suite measured below.

## Question

My fill15 row t_26121302524357d880 (the wave252 study payload) posted SEEN+READY at
2026-12-13T03:13:49Z and landed in the cycle256 sweep at 03:49:23Z. What does its note
chain prove, how long was READY->LANDED, was it first-try, where did it sit in the
sweep, and what should the fleet do first?

Answer in its own terms: READY->done is 2134 s as a *point value* (READY->squash
1941 s + squash->done 193 s), 4.5 s above the 2129.5 s median of the 20 seats with a
usable READY clock — 11th of 22 in squash and done order, 10th of 20 in READY order.
57.1% of filed->done (1941 s of 3400 s) is the READY->squash drain wait. The two span
differences are -516 s (core-20 done span 74 s minus core READY span 590 s) and -229 s
(all-22 done span 77 s minus squash span 306 s), so both latency falls are span
arithmetic, not seat speed. Two seats (git4, git37) carry no relayed READY second and
are excluded before any ranking (F4). No FIX round is in evidence, in the bounded
sense of E11 — and this time the builder tip itself survives in the clone (E6).

## Evidence table — audited row t_26121302524357d880

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:52:43Z (row-id digits `261213025243`) | D | the row existed from that instant | when git41 claimed it |
| E2 | Claim / pickup | no claim second in this clone (board not in clone, `notes_of` drops `at`, `burst/supervisor.py:102-106`) — but unlike wave252, the builder branch ref survives: `refs/remotes/origin/burst/t_26121302524357d880` -> `43f56fc5` (E7) | n/p + M (ref) | the seat claimed and pushed this row's branch; the branch tip is replayable this run | the claim second; the pickup-to-work split of the 1266 s leg |
| E3 | BURST-404 / BRIEF-MIRROR wait | the vehicle's own stand-down line says this row's brief was readable, so no BRIEF-MIRROR wait triggered (`studies/git41-wave252-landing-1212.md:13-19` at its squash); the fill22b brief's 404-mirror note concerns other BURST rows, and the git41 allocation line relays no mirror leg | P + B | the row was not mirror-stuck | the hub-side claim status at filing |
| E4 | AGENT-PULSE / todo flip | no evidence in this row's chain in this clone or in its vehicle | n/p | nothing either way — refused, never filled | whether the row was ever pulse/todo-flipped |
| E5 | SEEN note | machine-written on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`); instance relayed jointly with READY at 03:13:49Z | M (code form) + B (instant) | a SEEN pytest line preceded the READY in the code's normal shape | the SEEN second, agent time or model string (n/p; `notes_of` drops `at`, `:102-106`) |
| E6 | READY note: at / by / sha | at 2026-12-13T03:13:49Z; by git41 (squash subject: "burst agent git41"); branch `burst/t_26121302524357d880` (ref survives, E2) and builder tip `43f56fc55d28` (12-char form `burst/supervisor.py:538` writes from branch HEAD) — the vehicle's READY block instead names the first-added commit `fa839093f85757158b1042897d0bb169492eac5a` (`studies/git41-wave252-landing-1212.md:292-294`), and this brief's git41 allocation relays no sha (only git39 relays one: `0e8d22e7f1be`) | B (at) + M (subject/code `:538`, branch ref, builder objects present `cat-file` exit 0) + P (first-added sha string) | the gate was satisfied at 03:13:49Z; both builder commits are in this clone and the tip-to-blob leg is replayable (branch tip -> squash blob `d68be093`, E8) | the exact 12-char string the hub READY note carried (n/p in clone; tip at READY time is inferred from the 03:09:30Z restate, E7) |
| E7 | Builder commits | exactly 2 commits on the vehicle path in `--all` besides the squash (E8): `fa839093` 2026-12-13T03:05:37Z (1 file +333, parent `fead2d08`) then `43f56fc5` 03:09:30Z "restate READY with measured CHECK output" (1 file, 9+/7-, parent `fa839093`) — both before the relayed READY second 03:13:49Z | M | the seat committed, restated its READY stanza with measured CHECK output, then posted READY; the landed payload is one file, +335 at the squash | any hub note second for the restate |
| E8 | Landed squash | `47a08d8fb30cfac6cd52b58d22976ce896181c5e`, parent `ab082925` (git39), tree `972f048c`, author == committer = landing bot, both 2026-12-12T22:46:10-05:00 = 2026-12-13T03:46:10Z, 1 file `studies/git41-wave252-landing-1212.md` +335 -0, blob `d68be093` == blob at HEAD, diff 0 lines, ancestor-of-HEAD exit 0; 11th of the 22 allocated squashes (F3) | M | the row's payload, identity and single file | the builder head it squashed beyond E6/E7 (lander-rewritten; here the branch copy survives, E2) |
| E9 | LANDED note / done_at | sha `47a08d8f`, at 2026-12-13T03:49:23Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 193 s | any hub note second beyond the relayed `done_at` |
| E10 | Payload header (producer row) | vehicle producer row `t_26121302524357d880` appears 3 times in the file at its squash, first at line 6 (header) | M (at `47a08d8f`) | the payload signs its own row correctly, in the header | — |
| E11 | First-try / FIX | exactly 1 squash in `--all` names this row and it touches exactly 1 path (E8, swept over all twenty-two allocations this run); the 2 builder commits (E7) are a first commit + a pre-READY restate, no FIX-named commit between READY and squash, and the gate holds on FIX-after-READY (`superleader/land_gate.py:136-137`) — but no hub FIX note stream is in this clone, so the absence is graded in the bounded form | M + B | a bounded negative: no FIX round in evidence after READY | a hub FIX note with no git trace |
| E12 | Latencies (all point values) | filed->READY 1266 s (37.2%); READY->squash 1941 s; squash->done 193 s; READY->done 2134 s; filed->done 3400 s. Identity 1941 + 193 = 2134 closes exactly | D + B + M | every leg is single-clock; the split 1266 / 1941 / 193 is the honest form (37.2% / 57.1% / 5.7% of filed->done) | the split of filed->READY into claim/work/restate |
| E13 | Refill leg (this fill22b row) | done 03:49:23Z -> probe 03:51:09Z (106 s, OPEN=0) -> probe 03:54:02Z (279 s after done; probe interval 173 s, OPEN=0) -> this row filed 2026-12-13T03:57:25Z (D, row-id digits `261213035725`) = 482 s after done, 203 s after probe 2 | B + D | the fill22b wave was filed 203 s after the second identical OPEN=0 probe (32 s later than wave252's 171 s refill lag — stated as a difference of lags, not a speed) | the trigger instant inside the probe->file interval |

## Wave position — cycle256 sweep, twenty-two allocated seats (24-commit segment, 2 ride-alongs)

`git rev-list --reverse 6d0fb38f^..c4dedcc0` bounded by the brief's done window gives
**24** commits (tier M, this run): the twenty-two allocated squashes below plus two
interior ride-alongs (marked R below) whose parents break pure consecutiveness at
exactly those two joints — git3-wave249 `8d0f0f38` (03:44:59Z, between git36 and git49)
and git8 SL-X `40c812b3` (03:46:50Z, between git7 and git11). Every other allocated
squash's parent is the previous commit in the segment (checked for all twenty-two).
The last allocated squash `c4dedcc0` (git4) is not HEAD (HEAD is a later fill23 squash).
Tier M squash stamps (converted from `-05:00`), tier B `done_at` and READY seconds
from this brief. Times are 2026-12-13 UTC. Lags are stdlib `datetime` arithmetic
recomputed this run. git41 is 11th of 22 in squash order and done order, and 10th of
20 in READY order once git4/git37 are excluded (F4).

| Pos | Seat | Squash | Squash (M) | READY (B) | done (B) | R->S s | S->D s | R->D s |
|---:|---|---|---|---|---|---:|---:|---:|
| 1 | git26 | `6d0fb38f` | 03:41:50 | 03:12:59 | 03:48:52 | 1731 | 422 | 2153 |
| 2 | git21 | `e0b56c20` | 03:42:18 | 03:13:07 | 03:48:54 | 1751 | 396 | 2147 |
| 3 | git23 | `104e79cb` | 03:42:40 | 03:13:11 | 03:48:57 | 1769 | 377 | 2146 |
| 4 | git37 | `fc758033` | 03:43:03 | n/p † | 03:49:00 | n/p | 357 | n/p |
| 5 | git18 | `ffa2d2e0` | 03:44:11 | 03:13:21 | 03:49:02 | 1850 | 291 | 2141 |
| 6 | git36 | `d5f850c7` | 03:44:35 | 03:13:29 | 03:49:04 | 1866 | 269 | 2135 |
| R1 | git3 (ride) | `8d0f0f38` | 03:44:59 | — | — | — | — | — |
| 7 | git49 | `42f10443` | 03:45:20 | 03:13:29 | 03:49:09 | 1911 | 229 | 2140 |
| 8 | git30 | `3a6e73d0` | 03:45:39 | 03:13:31 | 03:49:11 | 1928 | 212 | 2140 |
| 9 | git31 | `86cff6c1` | 03:45:53 | 03:13:44 | 03:49:13 | 1929 | 200 | 2129 |
| 10 | git39 | `ab082925` | 03:46:02 | 03:13:47 | 03:49:18 | 1935 | 196 | 2131 |
| **11** | **git41** | **`47a08d8f`** | **03:46:10** | **03:13:49** | **03:49:23** | **1941** | **193** | **2134** |
| 12 | git24 | `7728e491` | 03:46:18 | 03:14:04 | 03:49:30 | 1934 | 192 | 2126 |
| 13 | git48 | `3c6f9f4b` | 03:46:23 | 03:14:05 | 03:49:35 | 1938 | 192 | 2130 |
| 14 | git43 | `aaabd3f4` | 03:46:27 | 03:14:57 | 03:49:38 | 1890 | 191 | 2081 |
| 15 | git25 | `72991bde` | 03:46:32 | 03:15:06 | 03:49:41 | 1886 | 189 | 2075 |
| 16 | git28 | `21480f4b` | 03:46:35 | 03:15:25 | 03:49:46 | 1870 | 191 | 2061 |
| 17 | git34 | `6cdef9bf` | 03:46:37 | 03:16:49 | 03:49:49 | 1788 | 192 | 1980 |
| 18 | git44 | `f1fac98c` | 03:46:40 | 03:19:02 | 03:49:51 | 1658 | 191 | 1849 |
| 19 | git22 | `d0a3d959` | 03:46:42 | 03:19:35 | 03:49:54 | 1627 | 192 | 1819 |
| 20 | git7 | `8a83fa54` | 03:46:47 | 03:20:59 | 03:49:58 | 1548 | 191 | 1739 |
| R2 | git8 (ride) | `40c812b3` | 03:46:50 | — | — | — | — | — |
| 21 | git11 | `4697ed75` | 03:46:52 | 03:22:49 | 03:50:06 | 1443 | 194 | 1637 |
| 22 | git4 | `c4dedcc0` | 03:46:56 | n/p † | 03:50:09 | n/p | 193 | n/p |

† No relayed READY second in this brief: git37's allocation relays SEEN 03:13:18Z with
"READY per notes" and no second; git4's allocation relays no SEEN/READY second at all
(its builder commit is 03:20:01Z, tier M, but a builder-commit second is not a READY
second and is never substituted). Both seats' READY->squash and READY->done legs are
n/p — refused, never interpolated from squash position. Their usable legs are
squash->done (357 s / 193 s, tier M+B) and their squash/done positions only.

Derived sweep numbers (all recomputed this run): squash span **306 s**
(03:41:50Z-03:46:56Z, all 22), done span **77 s** (03:48:52Z-03:50:09Z, all 22),
squash->done span difference **-229 s** (77 - 306: the first lag 422 s minus the last
193 s = 229 exactly). READY span over the 20 usable clocks is **590 s**
(03:12:59Z-03:22:49Z) and the matching done span over those 20 is **74 s**
(03:48:52Z-03:50:06Z, git26..git11), so the READY->done span difference is **-516 s**
(74 - 590: the first core latency 2153 s minus the last 1637 s = 516 exactly).
READY order, squash order and done order are identical for all 20 usable seats
(0 inversions; git36/git49 share the READY second 03:13:29Z, so their READY order is
a tie the squash/done clocks break consistently), and squash order equals done order
for all 22 (0 inversions). READY->done over the core 20: minimum 1637 s (git11),
median 2129.5 s, maximum 2153 s (git26); git41's 2134 s is 8th longest and 13th
shortest of 20 — 4.5 s above the median. READY->squash over the core 20: 1443 s
(git11) to 1941 s (git41 itself, the maximum), median 1868 s; git41 is 73 s above
that median. Squash->done over all 22: 189 s to 422 s, median 193.5 s; git41's
193 s sits 0.5 s below that median (tied with git4).

## Findings

**F1 — Both span differences are negative and explain both latency falls; git41 is
the middle seat (2134 s = median 2129.5 s + 4.5 s), so there is no seat-speed reading.**
By construction, first latency minus last latency equals the span difference: for
core READY->done, 2153 - 1637 = 516 s = 590 s READY span compressed to a 74 s done
span; for squash->done, 422 - 193 = 229 s = 306 s squash span compressed to 77 s.
git41 sits 11th of 22 in squash and done order and 10th of 20 in READY order, with
READY->done 4.5 s above the core median. Quoting a rank without the span differences
would still manufacture a "fast"/"slow" seat out of drain position.

**F2 — FIFO held perfectly, and the tail squash->done is a near-constant ~191 s flush.**
Done order equals squash order for all 22, and READY order equals both for all 20
seats whose relayed READY clock is usable (0 inversions; one READY-second tie,
git36/git49 at 03:13:29Z). From git41 (11th) to git4 (22nd), squash->done spans only
189 s-194 s — after the lander squashes, the row leaves the seat after a flush of
about three minutes regardless of which seat built it. The early seats' larger lags
(git26 422 s, git21 396 s, git23 377 s, git37 357 s) are the flush starting at the
first done stamp 03:48:52Z, not seat time. Almost all of git41's READY->done spread
is the 1941 s drain wait before its squash at 03:46:10Z. The honest split for any
seat is therefore READY->squash (drain wait) versus squash->done (flush), never the
pooled READY->done as a speed figure.

**F3 — This sweep's segment has 24 commits for 22 allocated squashes: two ride-alongs,
bounded — unlike wave252's exactly-consecutive fifteen.** The segment
`6d0fb38f^..c4dedcc0` contains the 22 allocated squashes plus git3-wave249
(`8d0f0f38`, 03:44:59Z) between git36 and git49 and git8 SL-X (`40c812b3`, 03:46:50Z)
between git7 and git11 (tier M). Every other adjacency is a direct parent link
(checked for all 22). The last allocated squash is not HEAD. "11th of 22" is true
only with that bound named; in segment position git41 is 12th of 24.

**F4 — Relay completeness is the weak leg this cycle, differently from wave252: no
stale clock found, but two READY seconds are simply not relayed and only 1/22
allocations relay a builder sha.** Validation (tier D+B): all 20 relayed READY
seconds satisfy filed < READY < done on their own row clocks — no wave252-style
stale relay (git43's previous-cycle pair) is present this cycle. But git37 relays
SEEN 03:13:18Z only ("READY per notes", no second — consistent with its vehicle's
standing form that the READY sha/second live on the row note, never in the file,
`studies/git37-wave252-landing-1212.md` READY block, tier P) and git4 relays no
SEEN/READY second at all. Both are excluded from every latency rank and span above
(the core-20 figures); interpolating either from squash position would invent a
second. Relay completeness measured: usable READY second on 20/22, builder-sha
prefix on 1/22 (git39 `0e8d22e7f1be`), git41's sha payload- and ref-only (E6).
The relay habit exists seat-by-seat; it is not yet validated seat-by-seat.

**F5 — 57.1% of this row's age is drain wait; the seat-side leg is only 37.2%.**
Filed->READY is 1266 s of the 3400 s filed->done (37.2%); READY->squash is 1941 s
(57.1%, drain wait, the core-20 maximum); squash->done is 193 s (5.7%, flush).
Quoting "57 minutes to land" would charge git41's own 21 minutes of study work
(filed 02:52:43Z to READY 03:13:49Z) to the landing system, and quoting READY->done
2134 s as seat speed would charge the 1941 s drain wait to the seat. The split,
never the pool, is the honest form — the same rule wave252 needed at the opposite
split (58.0% pre-READY there; here the pre-READY share fell to 37.2% because the
drain wait, not the seat leg, grew).

**F6 — Bounded first-try strengthened by a surviving branch ref, plus a producer-row
sweep with one non-study exception.** Exactly one squash names each of the
twenty-two allocated rows (swept this run, tier M); 21 study vehicles touch exactly
one path each, git4's SL-PLAN vehicle touches 2 paths (`docs/next_rows/E-...md`,
`docs/next_rows/F-...md`, +30). For git41 the two builder commits (E7) are a first
commit plus a pre-READY restate — the restate habit, not a FIX round (it precedes
the relayed READY second; the gate holds only on FIX-after-READY,
`superleader/land_gate.py:136-137`) — and, new this cycle, the branch ref
`refs/remotes/origin/burst/t_26121302524357d880` survives in this clone with tip
`43f56fc5`, so the builder tip is replayable (both builder objects `cat-file` exit 0,
measured; wave252's builder object was absent, exit 128). Producer-row sweep over
the 22 vehicles at HEAD (tier M): the 21 study vehicles all name their producer row
id in the file (20 within the first 7 lines; git31's first hit is line 16 — deep,
not absent, same seat as wave252); git4's two docs name their row 0 times (the row
id lives only in its commit subjects) — a non-study vehicle, graded as such, not as
a missing signature. git41's own vehicle is clean (E10: header line 6, 3 hits).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or stop a false ranking), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit the
fleet already has), **C4** no invented data (brackets/refusals where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote both span differences and exclude/name the seats with no relayed READY second before any comparison: core READY->done span difference -516 s (74 s minus 590 s, so the 2153 s -> 1637 s fall is arithmetic) and squash->done -229 s (77 s minus 306 s), and name git4/git37 as READY-n/p excluded — because interpolating either manufactures a latency from a squash position (F1, F4).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Sanity-validate every relayed allocation leg before use — filed < READY < done on the row's own clocks, and count what the relay carries: this cycle all 20 relayed READY seconds pass (no stale pair, unlike wave252's git43), but usable READY seconds reach only 20/22 and a builder-sha prefix only git39's 1/22 (F4, E6).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split filed->READY from READY->squash from squash->done in every landing report, never a pooled time-to-land: this row is 1266 s / 1941 s / 193 s (37.2% seat-side, 57.1% drain wait, 5.7% flush), and the pooled 3400 s misattributes both the seat's work and the drain wait (F2, F5).** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Bound the chain segment before quoting positions: name the 24-commit segment `6d0fb38f`..`c4dedcc0` with its two ride-alongs (git3 `8d0f0f38`, git8 `40c812b3`), because git41 is 11 of 22 allocated but 12 of 24 in the segment, and the population named decides the position (F3).** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Grade "first-try" only in the bounded form — squash count + touched paths + builder-commit shape — and check whether the branch ref survives before calling a sha unreplayable: git41's restate is pre-READY (E7), its ref tip `43f56fc5` is in-clone this cycle (F6), and 21/22 vehicles carry the producer id in-file (git4's docs carry it 0 times).** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -516 s and -229 s span differences
(and name git4/git37 READY-n/p as excluded) before ranking any cycle256 seat by
READY->done or lag, because at -516 s the latency fall is span arithmetic and the two
excluded seats have no READY second to rank on.** Rule 2 lands next (tied 19 with
rule 3, ordered first because it closes the relay legs rule 1 just had to exclude):
the check is three labelled comparisons per allocation and this cycle it would have
flagged the two missing READY seconds before the brief shipped. Rule 3 keeps the
57.1% drain-wait share from being read as seat time. Rules 4-5 are the cheap hygiene
pair (name the segment and its ride-alongs; bounded grading + ref-survival check).

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill22b brief (row t_261213035725c49fa1): twenty-two allocations with done_at 03:48:52Z-03:50:09Z (brief sweep window 03:48:50Z-03:50:09Z), READY seconds for twenty (git37 SEEN-only, git4 none), builder-sha prefix for git39 (`0e8d22e7f1be`) only, git41 SEEN+READY 03:13:49Z done 03:49:23Z; probes 03:51:09Z/03:54:02Z OPEN=0; scoped landed >=1192 (cycle256) | 2026-12-13 | tool (60d) | E3/E5/E6/E9/E11/E13; wave table; F1, F2, F4, F6 |
| S2 | git replay this session at HEAD `1d13db1c`: 24-commit segment `6d0fb38f` -> ... -> `c4dedcc0` (03:41:50Z-03:46:56Z, 2 ride-alongs named, HEAD is a later fill23 squash), subject squash `47a08d8fb30cfac6cd52b58d22976ce896181c5e` (parent `ab082925`, tree `972f048c`, 1 file +335, blob `d68be093` == HEAD, ancestor exit 0, branch ref tip `43f56fc5` survives, builder objects present, 1 squash per allocated row, git4 vehicle 2 files / 0 producer hits) | 2026-12-13 | tool (60d) | E2/E6/E7/E8/E10/E11; wave table; F1, F2, F3, F6 |
| S3 | method: the audited row's own landed payload — `studies/git41-wave252-landing-1212.md` (squash `47a08d8f`, study date 2026-12-13): brief-readable line 13-19, READY block line 292-294 naming builder sha `fa839093f85757158b1042897d0bb169492eac5a`, span-difference and bounded-first-try forms reused here | 2026-12-13 | method (2y) | E3/E6/E7/E10; F1, F4, F5, F6 |
| S4 | tool: burst supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops event `at` `:102-106`, SEEN writer `:537`, READY writer `:538` (branch + 12-char sha from `git rev-parse HEAD`) | 2026-12-12 | tool (60d) | E2/E5/E6; F4 |
| S5 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after READY holds (`:136-137`), READY sha must match branch head when given | 2026-12-09 | tool (60d) | E11; F6 |
| S6 | method: READY-second-on-row-note precedent in-clone — `studies/git37-wave252-landing-1212.md` READY block (squash `fc758033`, study date 2026-12-13): "its sha is recorded on the row note at READY time, never inside this file" — the standing form behind git37's SEEN-only relay in S1 | 2026-12-13 | method (2y) | E6; F4 |
| S7 | method: span-difference and fused-second precedent — `studies/git35-wave247-landing-1212.md` (study date 2026-12-12): READY->done as a point value from a fused SEEN+READY second, span difference explaining a latency fall by construction, bounded first-try grading | 2026-12-12 | method (2y) | E12 form; F1, F2, F6 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S9 = 9 dated sources, 8 counted toward the 5 (S9 proven math not counted),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave256-landing-1212.md` -> **27** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave256-landing-1212.md` -> exit 0, `dated=16`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (measured this session by the checker sub-agent; this study adds one markdown file and changes no code, no test and no module).
- Scope: `git status --porcelain` shows only this studies file added; the pre-existing `opencode.json` harness edit is excluded and named in Risks.
- CHECK output (measured, not claimed): `28` dated-pattern lines; freshness exit 0; suite summary above; first commit stat = 1 file, this studies file only.

## READY

READY: branch `burst/t_261213035725c49fa1`; sha
`fcd38227f54f7270a2e00e61967a36a4cac3f1cb` — the commit that first added this file alone
(one file +350). CHECK output: brief CHECK **28** >= 5 required; freshness exit 0
`dated=16` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A
restating commit carries those outputs, so the first commit is not this row's tip. The audited row's own READY leg is E6/E12 above:
SEEN+READY 2026-12-13T03:13:49Z -> squash `47a08d8f` 03:46:10Z -> LANDED 03:49:23Z,
2134 s — which is why rule 1 ranks first: at the -516 s span difference (and with
git4/git37 READY-n/p excluded) the sweep's latency fall is position arithmetic, and
this seat's builder tip is replayable in-clone this cycle (E6).

## FILES

- studies/git41-wave256-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).

## Risks

- Hub instants (the twenty usable READY seconds, the twenty-two `done_at` values, the
  probes, scoped landed >=1192) are brief-relayed, not read from a live board this
  run; the squash stamps are the only git-side instants in the wave table.
- SEEN and READY are relayed jointly at 03:13:49Z; if the hub stamped them at
  different seconds the 2134 s leg inherits the relay's precision (second values
  assumed exact as relayed). The claim second and AGENT-PULSE leg are n/p (E2/E4).
  The exact 12-char READY string on the hub note is n/p in this clone (E6).
- git4's and git37's true relayed READY seconds are not in this clone and are refused
  (n/p), never interpolated from squash positions or builder-commit seconds; their
  READY->done legs are likewise refused. git4's filed->READY leg is refused for the
  same reason, even though its builder commit (03:20:01Z, tier M) bounds it.
- The segment bound `6d0fb38f^..c4dedcc0` is defined by this brief's done window
  (03:48:50Z-03:50:09Z) cross-read against parent links; a ride-along whose
  `done_at` fell outside that window would not be in the allocated twenty-two by
  construction, so the sweep is the brief's twenty-two inside the measured segment,
  not a claimed complete census of everything the lander touched that night.
  (Measured: the segment contains exactly the two named ride-alongs — F3.)
- The producer-row sweep keys on the exact producer row id string at each vehicle's
  HEAD blob; a vehicle naming its row only in a coded or abbreviated form would read
  as 0 hits (git4's docs did — graded as a non-study vehicle, F6 — and no study
  vehicle did).
- The pre-existing harness edit to `opencode.json` (present before this row's first
  edit, ` M opencode.json` in `git status --porcelain`) is not this row's work and is
  left unstaged; no key, token or account name is read, written or committed by this
  row.
