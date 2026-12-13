# git49 wave256 landing: audited row t_26121302364470b6be filed 02:36:44Z -> worktree 03:02:35Z -> builder commit `7cb7fc0` 03:11:35Z -> SEEN+READY 03:13:29Z -> squash `42f1044` 03:45:20Z -> done 03:49:09Z — READY->done 2140 s (hub-clock point), 1701 s wait-for-batch + 210 s to own squash + 229 s flush, position 7 of 22 squashes in a 306 s batch (24 lander squashes in the window, 2 extras interleaved), lag band 189-422 s draining to a 189-194 s plateau

Study date: 2026-12-13
Seat: git49 · Audited row: `t_26121302364470b6be` (SL-GOAL fill22 study row,
cycle256 replacements; its payload is `studies/git49-wave251-landing-1212.md`,
landed by squash `42f104433bbac14b5b6b7c3bc8abc15080b40a67`) · This (fill22b)
row: `t_261213035731573867` · Slug: `git49-wave256-landing-1212` · File:
`studies/git49-wave256-landing-1212.md` · FILES: this one file (new — the only
path this row changes).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured `git status --porcelain` -> ` M opencode.json`, present before
this row's first edit). It is not row work, is left untouched, and is not staged
or committed by this row — the same in-tree precedent this seat recorded for its
last cut (`studies/git49-wave251-landing-1212.md:11-15`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run: `ls tools/` holds only `study_freshness_check.py` and
`tools/test_study_door.py` is absent — the same absence the predecessor cut
recorded (`studies/git49-wave251-landing-1212.md:19-25`). Per that precedent the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git49's own just-landed row
  `t_26121302364470b6be` (fill22; payload `studies/git49-wave251-landing-1212.md`):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency (point if the
  brief relays the READY second, else a bound), first-try vs FIX rounds, its
  place in the 03:48-03:50Z sweep wave (22 seats zeroed; leader probes
  03:51:09Z + 03:54:02Z identical OPEN=0), then >= 5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + note timestamps; state freeze
  times; never invent numbers. Done-when: stand-down measured; evidence table +
  LANDED sha; one file only in `git status`; READY note with branch/sha + CHECK
  output.
- **BEST:** extend, do not rebuild. The audited row IS this seat's immediate
  predecessor cut `studies/git49-wave251-landing-1212.md`: its tiered evidence
  table, freeze-time block, wave-lag table, scored ranked lessons and CHECK
  conventions are reused, with the comparability/cost/measurability criteria
  carried verbatim so wave-over-wave numbers stay like-for-like. What is new
  here: (1) the READY-tip leg wave251 left n/p is closed by git this cycle —
  the remote ref `origin/burst/t_26121302364470b6be` resolves to the builder
  commit `7cb7fc0`, and builder blob == squash blob == HEAD blob; (2) the git
  window replay over the wave is NOT the clean allocated-only chain wave251
  measured: 24 lander squashes span 03:41:50Z-03:46:56Z, 22 allocated plus 2
  interleaved extras, and a 68 s allocated gap with no squash in it at all;
  (3) the lag band's shape changes character — wave251 was perfectly monotone
  213 s -> 172 s (spread 41 s), wave256 drains 422 s -> 189 s then plateaus at
  189-194 s with four micro-bumps, so the prestigious monotone shape was a
  small-spread specimen, not a lander law.
- **DATA:** measured 2026-12-13 in this clone before this edit, at HEAD
  `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` (committer
  2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z). Git: landing squash
  `42f1044` (author == committer = landing bot, 2026-12-12T22:45:20-05:00 =
  2026-12-13T03:45:20Z; 1 file `studies/git49-wave251-landing-1212.md` +386;
  blob `764715aa` == builder-commit blob == blob at HEAD; `git diff 7cb7fc0
  42f1044` on that file = 0 lines; `42f1044` ancestor of HEAD exit 0; builder
  commit `7cb7fc0` is NOT an ancestor of the squash, exit 1 — a rewrite whose
  bytes survived intact; parent `8d0f0f3` = git3's fill20b squash, a
  non-allocated extra inside the window). `git log --all --grep` on the row id
  = exactly 2 hits (1 builder commit `7cb7fc0` at 03:11:35Z + 1 squash);
  the 03:41:50Z-03:46:56Z replay = exactly 24 lander squashes (22 allocated +
  2 extras). Remote ref `origin/burst/t_26121302364470b6be` = `7cb7fc0`;
  no LOCAL ref names the row; `burst_out/` and `.superleader/` absent. Brief
  relays (B): SEEN+READY 03:13:29Z; done 03:49:09Z; wave done_at span
  03:48:52Z-03:50:09Z (22 seats); leader probes 03:51:09Z + 03:54:02Z identical
  OPEN=0; scoped landed >= 1192 cycle256. Code read: `burst/supervisor.py:102,
  474,537-538`; `superleader/ready_note.py`; `superleader/land_gate.py`.
- **PLAN:** (1) stand-down probe before the first body line (below); (2) evidence
  table E1-E12 with a provenance tier per cell and n/p named, never filled;
  (3) derived intervals from the two clocks, flagged; (4) the 22-seat wave table
  (M squash clock joined to B done_at, lag per seat, squash order, extras
  named); (5) findings F1-F6; (6) sources S1-S9 with age classes; (7) scored
  ranked lessons; (8) checker sub-agent runs the brief CHECK, the freshness
  tool and the full suite; (9) commit this one file only (never `opencode.json`)
  and carry branch/sha + CHECK output on the READY/RESULT line.
- **DONE-10/10:** this file exists on the branch and no other path changes; the
  stand-down probe is measured and stated at its instant; the evidence table
  carries the audited row id, the LANDED squash `42f1044` and a tier per cell
  with claim/BURST-404/BRIEF-MIRROR instants published as n/p and the READY sha
  recovered from the remote ref and labelled as such; READY->LANDED ships as the
  2140 s hub-clock point decomposed 1701 + 210 + 229 with cross-clock legs
  flagged; first-try is a bounded negative (1 builder commit + 1 squash name the
  row, no FIX relayed); the wave table carries all 22 allocated seats, the lag
  band and its plateau shape, and the 2 interleaved extras; >= 5 dated sources
  (9 carried) inside their age classes; the ranked conclusion has a scored
  winner and a first action; the brief CHECK count is recorded verbatim (>= 5)
  with the freshness exit and the suite's last line.

## Stand-down (Done-when 0, measured 2026-12-13T04:04:14Z, before the first body line)

`test -e studies/git49-wave256-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git49-wave256-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave256` -> 0. No row landed this slug first, so nothing
is stood down and this file is written. (Other seats' wave256 studies may land
while this row works; this probe is stated at its instant and is not re-measured
later.)

## Question

Seat git49's row `t_26121302364470b6be` — the fill22 payload
`studies/git49-wave251-landing-1212.md` — was flipped done on the hub at
2026-12-13T03:49:09Z inside the burst lander's 03:48-03:50Z sweep wave (22
allocated seats, done_at 03:48:52Z-03:50:09Z). What was its note chain, how long
was READY->LANDED, was it first-try, and what does this wave — the fourth deep
wave in this seat's series, measured against wave251's depth-22 band — say about
the lander that a clean, perfectly monotone wave could not?

Answer the two clocks force. The landing is on `main`, an ancestor of HEAD,
blob-identical to the builder commit three ways (F1). READY->done is the point
**2140 s** — the brief relays the READY second (03:13:29Z) as well as `done_at`,
so both ends are hub-clock; its decomposition 1701 s wait-for-batch-start +
210 s to its own squash + 229 s squash->done crosses clocks only in the middle
leg and is flagged, never pooled (F3). First-try is a bounded negative (F2). The
row's 4345 s age is 79.7% queue — the seat leg is again the smallest measured
leg (F4). At depth 22 again, the squash->done lag band is 189-422 s (spread
233 s, mean 238.6, median 193.5): a steep head drain into a 189-194 s plateau
with four micro-bumps of at most 3 s — the width is set by the
first-squash-to-first-post gap, not by depth (F5). The refill this row belongs
to was filed on two identical OPEN=0 probes taken 60 s and 233 s after the
wave's last `done_at` (F6).

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill22b brief `t_261213035731573867` — the
  twenty-two-seat allocation for the 03:48-03:50Z sweep wave, this seat's
  SEEN+READY 03:13:29Z and done 03:49:09Z, wave span 03:48:52Z-03:50:09Z, leader
  probes 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z identical (OPEN=0 for each
  of the twenty-two seats), scoped landed >= 1192 cycle256, and the common-audit
  ask. No READY sha is relayed for any seat in this brief.
- Repo freeze (tier M): this worktree HEAD
  `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`, committer
  2026-12-12T22:59:20-05:00 (= 2026-12-13T03:59:20Z); the audited row's squash
  `42f1044` is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T04:04:14Z (`date -u`, read this session
  before the first edit to this file). Note the slug's `1212`: every squash in
  this wave is stamped 2026-12-12 evening at `-05:00` (= 2026-12-13T03:41Z-
  03:47Z); the hub `done_at` seconds are 2026-12-13 UTC. Clocks are converted
  once here.
- Audited row's own clocks: filed 2026-12-13T02:36:44Z (tier D); worktree created
  2026-12-13T03:02:35Z (tier R via its landed payload,
  `studies/git49-wave251-landing-1212.md:134-136`, reflog epoch 1797130955);
  builder commit 03:11:35Z (tier M); SEEN+READY 03:13:29Z (tier B); squash
  03:45:20Z (tier M); LANDED/done 03:49:09Z (tier B).
- This row's own clocks: filed 2026-12-13T03:57:31Z (tier D, row-id digits
  `261213035731`); worktree created 2026-12-13T04:02:11Z (tier R, reflog epoch
  1797134531, measured this session); probes 03:51:09Z + 03:54:02Z (tier B).

## Provenance key

**M** = git-measured this session (`show`/`log`/`rev-parse`/`merge-base`/blob ids/
`diff`/`for-each-ref`). **R** = reflog-measured (folded under M, named where it
is the only source of an instant). **B** = brief-relayed hub clock (no live board
read is claimed; `.superleader/` is absent in this clone). **D** = row-id decode
(first 12 digits YYMMDDHHMMSS UTC; method validated
`tests/test_fill23_claim_to_land_1210.py:147`). **P** = quoted by a landed payload
itself. **n/p** = not published: searched for, absent, never interpolated.

## Evidence table — audited row t_26121302364470b6be (2026-12-13, UTC)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:36:44Z (row-id digits `261213023644`) | D | the row existed from that instant | when git49 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE notes | instants n/p; template measured: BURST-404 `the brief ... is not readable by this seat (HTTP %s); the row waits ...` (`burst/supervisor.py:474`) | M + n/p | the wait carrier exists and is machine-written; no 404 is relayed for this row in the brief | any of these notes' instants, or that a 404 happened at all |
| E3 | Worktree / branch created | 2026-12-13T03:02:35Z — 1551 s after filing (pickup queue), quoted by its own landed payload | P | dispatch cost for this row | re-live this run: the instant is the payload's reflog quote, not re-measured here |
| E4 | SEEN note | instant n/p (relayed only fused with READY, 03:13:29Z); template `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`), posted before READY on green | M + n/p | the chain's test carrier exists with pytest tail, agent seconds and model | this row's pytest tail, agent seconds and model — hub-side, and `notes_of` drops the event `at` (`:102`) |
| E5 | READY note | 2026-12-13T03:13:29Z; the brief relays no sha for any seat, but the remote ref `origin/burst/t_26121302364470b6be` resolves to `7cb7fc038a0301221b3cf15234f477c43f90a8ee` (builder commit, 03:11:35Z); template `READY <branch> <sha12>` (`:538`) | B + M | the READY second the lander was handed, and a tip sha12 `7cb7fc038a03` recovered from git | that the hub note carried exactly that sha12 — recovered by ref equality and blob identity (E7), not by relay |
| E6 | Landed squash | `42f104433bbac14b5b6b7c3bc8abc15080b40a67`, author == committer = landing bot, 2026-12-12T22:45:20-05:00 = 03:45:20Z; 1 file `studies/git49-wave251-landing-1212.md` +386; parent `8d0f0f3` (git3 fill20b squash — a non-allocated extra between git36 and this row) | M | the row's payload, identity, single file and the lander's own squash clock | the builder's pre-squash branch shape: the builder commit is not an ancestor of the squash (E7) |
| E7 | Squash equivalence | blob `7cb7fc0:studies/git49-wave251-landing-1212.md` == blob `42f1044:...` == blob at HEAD (`764715aa`); `git diff 7cb7fc0 42f1044` on that file = 0 lines; `42f1044` ancestor of HEAD exit 0; `7cb7fc0` ancestor of `42f1044` exit 1 (rewrite, expected) | M | the lander squashed byte-for-byte the builder commit the remote ref still points at, and nothing was lost after landing | the hub READY note's own text (E5) |
| E8 | LANDED note / done | sha `42f1044` (E6), at 2026-12-13T03:49:09Z | B (+M sha) | the row left the seat at this instant; 7th of 22 allocated `done_at` values (03:48:52Z-03:50:09Z), 7th squash too — both clocks agree on position | any hub note second beyond the relayed `done_at` |
| E9 | First-try / FIX | exactly 2 commits in `--all` name the row: 1 builder commit (`7cb7fc0`, author = the seat) + 1 squash; exactly those 2 touch the payload; this brief relays no FIX for it | M + B | a bounded negative for a lead FIX round on this row | a FIX that produced no note and no new commit would still be invisible |
| E10 | Batch position | 7th of 22 allocated squashes (03:41:50Z-03:46:56Z); the window replay holds 24 lander squashes — the 22 allocated plus extras `8d0f0f3` (03:44:59Z, between git36 and the audited row) and `40c812b` (03:46:50Z, between git7 and git11); one allocated gap (git37->git18, 68 s) contains no squash at all | M + B | the allocated wave landed through a busy main chain, still in slice order on both clocks | lander intent per gap: a gap is cadence or pause, not seat effort |
| E11 | Absences measured this run | READY sha relayed by the brief: none (E5); local ref naming the row: 0 (`for-each-ref refs/heads`); remote ref present and == builder commit (E5); `burst_out/` absent; `.superleader/` absent | M | the READY tip survives only as the remote ref in this clone; the hub legs are unrecoverable here | the branch tip's bytes before the lander's rewrite beyond the payload blob (E7) |
| E12 | Refill leg (this row) | probes 03:51:09Z + 03:54:02Z (B) -> filed 03:57:31Z (D) -> worktree 04:02:11Z (R): pickup 280 s | B + D + R | the fill22b wave was filed on the zero-seat probes and this row's own queue time is measured | the trigger of the probes' OPEN=0 reading |

Note-chain summary: filed 02:36:44Z (E1) -> claim attempt <= 03:02:35Z (instant
n/p, E2) -> [BURST-404 / BRIEF-MIRROR / AGENT-PULSE: n/p, none relayed] -> worktree
03:02:35Z (E3) -> payload written, builder commit `7cb7fc0` 03:11:35Z (M) -> SEEN
(n/p, E4) + READY 03:13:29Z sha recovered `7cb7fc038a03` (E5) -> squash `42f1044`
03:45:20Z (E6) -> LANDED/done 03:49:09Z (E8). The hub legs (claim, mirror, SEEN
post) are board-side and absent from this clone; the git legs are complete and are
the only clocks subtracted below besides the brief's two relayed seconds.
Cross-clock legs are flagged where used. Unlike wave251, this cycle's git legs
close one leg the relay leaves open: the READY tip sha is recoverable from the
remote ref and sealed by blob equality (E5/E7) — but it is still recovered, not
relayed, so the relay-shape lesson stands (ranked rule 4).

## Derived intervals (arithmetic on the dated clocks above; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of age | Tier |
|---|---|---:|---:|---|
| pickup: filed -> worktree created | 02:36:44Z -> 03:02:35Z | **1551** (25m51s) | 35.7% | D + P |
| work: worktree -> READY | 03:02:35Z -> 03:13:29Z | **654** (10m54s) | 15.1% | P + B |
| READY -> batch start (first allocated squash) | 03:13:29Z -> 03:41:50Z | **1701** | 39.2% | B -> M (cross-clock) |
| batch start -> own squash | 03:41:50Z -> 03:45:20Z | **210** | 4.8% | M -> M |
| READY -> squash | 03:13:29Z -> 03:45:20Z | **1911** | 44.0% | B -> M (cross-clock) |
| squash -> done | 03:45:20Z -> 03:49:09Z | **229** | 5.3% | M -> B (cross-clock) |
| READY -> done (point) | 03:13:29Z -> 03:49:09Z | **2140** (35m40s) | 49.3% | B -> B (hub clock) |
| total: filed -> done | 02:36:44Z -> 03:49:09Z | **4345** (1h12m25s) | 100% | D + B |

READY->LANDED (E5/E8): the brief relays both seconds on the hub clock, so the
point 2140 s stands without a bound (the wave251 precedent). Its decomposition
1701 + 210 + 229 = 2140 s is stated with the batch-start leg cross-clock by
construction — the squash seconds are the lander's `-05:00` git stamps — and is
never pooled as a third clock. Inside the work leg, the builder commit lands at
540 s (03:11:35Z) and READY follows 114 s later, so checker/fix/commit tail is
the measured remainder of the seat's own leg. Wave context (derived below): the
20 seats with relayed SEEN+READY seconds span 1637-2153 s READY->done (mean
2044.7, median 2129.5); this row's 2140 s is joint 5th largest of the 20, 10.5 s
above the median — a head-of-cluster value, not an outlier. No claim/BURST-404
second exists to bound the pickup leg from below; 1551 s is the whole
filed->worktree leg, wait included.

## Wave table — the 22 allocated seats: brief `done_at` (B) joined to the git squash clock (M), squash order

| Pos | Seat | Squash | Squash UTC | `done_at` (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---:|---:|
| 1 | git26 | `6d0fb38` | 03:41:50Z | 03:48:52Z | 422 | 2153 |
| 2 | git21 | `e0b56c2` | 03:42:18Z | 03:48:54Z | 396 | 2147 |
| 3 | git23 | `104e79c` | 03:42:40Z | 03:48:57Z | 377 | 2146 |
| 4 | git37 | `fc75803` | 03:43:03Z | 03:49:00Z | 357 | n/p* |
| 5 | git18 | `ffa2d2e` | 03:44:11Z | 03:49:02Z | 291 | 2141 |
| 6 | git36 | `d5f850c` | 03:44:35Z | 03:49:04Z | 269 | 2135 |
| **7** | **git49 (audited)** | **`42f1044`** | **03:45:20Z** | **03:49:09Z** | **229** | **2140** |
| 8 | git30 | `3a6e73d` | 03:45:39Z | 03:49:11Z | 212 | 2140 |
| 9 | git31 | `86cff6c` | 03:45:53Z | 03:49:13Z | 200 | 2129 |
| 10 | git39 | `ab08292` | 03:46:02Z | 03:49:18Z | 196 | 2131 |
| 11 | git41 | `47a08d8` | 03:46:10Z | 03:49:23Z | 193 | 2134 |
| 12 | git24 | `7728e49` | 03:46:18Z | 03:49:30Z | 192 | 2126 |
| 13 | git48 | `3c6f9f4` | 03:46:23Z | 03:49:35Z | 192 | 2130 |
| 14 | git43 | `aaabd3f` | 03:46:27Z | 03:49:38Z | 191 | 2081 |
| 15 | git25 | `72991bd` | 03:46:32Z | 03:49:41Z | 189 | 2075 |
| 16 | git28 | `21480f4` | 03:46:35Z | 03:49:46Z | 191 | 2061 |
| 17 | git34 | `6cdef9b` | 03:46:37Z | 03:49:49Z | 192 | 1980 |
| 18 | git44 | `f1fac98` | 03:46:40Z | 03:49:51Z | 191 | 1849 |
| 19 | git22 | `d0a3d95` | 03:46:42Z | 03:49:54Z | 192 | 1819 |
| 20 | git7 | `8a83fa5` | 03:46:47Z | 03:49:58Z | 191 | 1739 |
| 21 | git11 | `4697ed7` | 03:46:52Z | 03:50:06Z | 194 | 1637 |
| 22 | git4 | `c4dedcc` | 03:46:56Z | 03:50:09Z | 193 | n/p |

\* git37 relays a SEEN second (03:13:18Z) with READY per notes but no fused
READY second; git4 (an SL-PLAN row) relays no READY second at all. Both are
excluded from every READY->done statistic; the lag column needs no READY second.

Non-allocated extras inside the same window, in main-chain order: `8d0f0f3`
(git3 fill20b, 03:44:59Z, between positions 6 and 7 — it is also the audited
row's squash parent) and `40c812b` (git8 I-s07, 03:46:50Z, between positions 20
and 21). Window replay: exactly 24 lander squashes, 03:41:50Z-03:46:56Z.

Derived batch numbers (all stdlib, this run): allocated squash span **306 s**
(mean gap 14.57 s, gaps `[28,22,23,68,24,45,19,14,9,8,8,5,4,5,3,2,3,2,5,5,4]`);
`done_at` span **77 s** (mean gap 3.67 s) — the flush posts the whole wave in a
quarter of the time the squashes took, and `done_at` is strictly ascending in
squash order, so the flush queue drains rather than builds. Squash->done lag in
squash order: `422,396,377,357,291,269,229,212,200,196,193,192,192,191,189,191,
192,191,192,191,194,193` — **min 189, median 193.5, mean 238.6, max 422 s,
spread 233 s**; non-increasing for the first 15 steps (422 -> 189), then a
189-194 s plateau carrying all four bumps (+2 s at git28, +1 s at git34, +1 s at
git22, +3 s at git11). The head flip (git26) carries the maximum 422 s — exactly
the first-squash (03:41:50Z) to first-post (03:48:52Z) gap — and the audited row
at position 7 carries 229 s, still inside the head drain. READY->done over the
20 relayed seats: min 1637, median 2129.5, mean 2044.7, max 2153 s — the first
13 seats cluster at 2126-2153 s because their READY seconds cluster at
03:12:59Z-03:16:49Z and the flush then compresses them; the tail seats
(git11 1637 s, git7 1739 s) are late READYs (03:22:49Z, 03:20:59Z), not fast
treatment. READY span over the 20 is 590 s, wider than the entire 306 s squash
span.

## Findings

**F1 — Identity and squash equivalence are measured three ways, and the READY-tip
leg closes this cycle (E5/E6/E7).** The landed sha
`42f104433bbac14b5b6b7c3bc8abc15080b40a67` is on `main` and an ancestor of HEAD.
It is a lander rewrite — the builder commit `7cb7fc0` is not its ancestor (exit
1) and its parent is a non-allocated extra's squash (`8d0f0f3`) — yet the bytes
survive exactly: blob `764715aa` at builder commit, squash and HEAD alike, and
`git diff` between builder and squash on the payload is 0 lines. The leg
wave251 recorded as n/p is closed here by a different route than relay: the
remote ref `origin/burst/t_26121302364470b6be` still resolves to `7cb7fc0`, so
the READY-time tip is recoverable from git even though the brief relays no sha
for any seat. What remains unprovable is the hub note's own text: that it carried
sha12 `7cb7fc038a03` is inferred from ref + blob equality, not read off the
board.

**F2 — First-try is a bounded negative; the audited row is also the wave's
cleanest builder count (E2/E9, wave replay).** Exactly one builder commit and
one squash name this row in `--all`; the brief relays no FIX. Wave-wide, every
allocated row has exactly one squash, with 1-3 builder commits naming it (the
multi-commit counts carry READY-restate-shaped subjects; the audit does not
attribute any of them to FIX rounds from git alone). The claim, any BURST-404
and any BRIEF-MIRROR/AGENT-PULSE note carry no relayed second, and the SEEN leg
is fused again (one relayed second for SEEN+READY), so the *order* of the two
hub notes is template-asserted (`burst/supervisor.py:537-538`), not
second-measured — the same relay shape as wave251, now with git37's SEEN-only
relay showing the fusion is a convention, not a guarantee.

**F3 — READY->done is the 2140 s hub-clock point; 79.5% of it is waiting for the
batch to start, not for this row's turn (E5/E6/E8, intervals).** READY
03:13:29Z -> first allocated squash 03:41:50Z = 1701 s of pure batch-start wait;
the audited row's own turn follows 210 s into the batch at position 7; the
squash->done flush is 229 s. Reading the 2140 s total as lander treatment would
misattribute more than three-quarters of it. The batch's first `done_at`
(03:48:52Z) is 422 s after its first squash — the flush started late relative to
the batch in this wave (in wave251 the head lag was 213 s) — which is why the
head of the lag band carries the wave's whole spread (F5).

**F4 — This row's age is queue-dominated for the second straight cut, and the
seat leg is still the smallest measured leg (intervals table).** Filed->done
4345 s decomposes as pickup 1551 s (35.7%), work 654 s (15.1%), READY->squash
1911 s (44.0%), squash->done 229 s (5.3%). Queue legs (pickup + READY->squash)
are 3462 s, 79.7% of the age. Against the predecessor audited row (wave247
payload: pickup 640 s, work 449 s, total 2213 s), every leg of this seat's next
row is longer — pickup 2.4x, work 1.5x — yet the shape is identical and the seat
leg remains an order below the queue legs. A fleet that reads only row ages
would call this row "slow" (4345 s vs 2213 s); the decomposition shows the seat
got modestly slower (654 s vs 449 s work) *and* the queue grew far more —
opposite causes, which is why the legs ship separately.

**F5 — At depth 22 again, the lag band's width is a flush-start property, not a
depth property; wave251's perfect monotone was a specimen (wave table).** Lag
spread 233 s over 22 flips (189-422 s, mean 238.6) against wave251's 172-213 s
band at the same depth 22 (spread 41 s, mean 181.2, zero bumps) and wave247's
203-231 s at depth 21. The mechanism is again in the gaps: head squash gaps run
19-68 s while `done_at` gaps run ~3.7 s mean, so lag drains fast at the head
(422 -> 189 in fifteen flips), then squash cadence settles to 2-5 s — matching
the note cadence — and the lag plateaus at 189-194 s. Two readings follow.
First, the head maximum is an identity, not a treatment measure: it is exactly
batch-start to first-post (03:41:50Z -> 03:48:52Z). Second, the plateau is the
steady state: once squash cadence and post cadence match, lag holds at the
post-cadence-times-queue-depth value (~191 s) with only micro-bumps of at most
3 s — noise-level steps, four of them, none a trend. Depth alone prices neither
the width (41 s vs 233 s at depth 22 twice) nor the mean (181.2 vs 238.6 s):
what moved wave-over-wave is when the flush started relative to the batch.

**F6 — The refill leg is measured and ordinary, but the window is busy (E10/E12).**
The two OPEN=0 probes (03:51:09Z, 03:54:02Z) were taken 60 s and 233 s after the
wave's last allocated `done_at` (03:50:09Z) — after the flush completed, not
mid-flush — and this fill22b row was filed 03:57:31Z on them (209 s after the
second probe), reaching its worktree at 04:02:11Z (pickup 280 s, far shorter
than the audited row's 1551 s pickup in the fill22 wave). Zeroed seats were
refilled with one study row per seat from hub evidence plus git replay (this
file is that pattern). The busy-main caveat is new this wave: the allocated
squashes landed interleaved with 2 non-wave squashes (`8d0f0f3`, `40c812b`), so
an audit that assumes the allocated set is the whole window miscounts chain
position — while the single largest allocated gap (git37->git18, 68 s) contains
no squash at all, so gaps cannot be blamed on interleaving by default either.
The two-probe rule fires only on a completed flush's zero-set: an identical
probe pair taken mid-flush would refill seats still holding pending flips.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven arithmetic flagged and not counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22b brief `t_261213035731573867`: twenty-two-seat allocation (READY seconds + done_at per seat), wave span 03:48:52Z-03:50:09Z, probes 03:51:09Z + 03:54:02Z OPEN=0, landed >= 1192 cycle256 | 2026-12-13 | data (0d) | E5, E8, E12; wave table hub column |
| S2 | Landing squash `42f1044` (`git show -s --format=fuller`, `stat`, blob id, `merge-base`, `diff` this clone) | 2026-12-13 | tool/git (0d) | E6, E7; F1 |
| S3 | Builder commit `7cb7fc0` (2026-12-13T03:11:35Z) + remote ref `origin/burst/t_26121302364470b6be` resolving to the same sha (`rev-parse`, `for-each-ref`) | 2026-12-13 | tool/git (0d) | E5, E7, E9, E11; F1, F2 |
| S4 | Window replay `git log --all` over 03:41:50Z-03:46:56Z — exactly 24 lander squashes (22 allocated + 2 extras), their clocks and order, joined to the brief's 22 `done_at` values by row-id grep | 2026-12-13 | tool/git (0d) | E10; wave table; F5, F6 |
| S5 | The audited row's landed payload `studies/git49-wave251-landing-1212.md` (blob `764715aa`, landed by `42f1044`): its filed/worktree clocks (reflog epoch 1797130955), its depth-22 lag band and decomposition method | 2026-12-13 | tool (0d) | E1, E3; F4, F5 comparisons |
| S6 | `burst/supervisor.py:102` (`notes_of` drops `at`), `:474` (BURST-404 wait), `:537-538` (SEEN/READY templates); last commit 2026-12-12 | 2026-12-12 | method (1d, 2y class) | E2, E4, E5; F2 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d, 2y class) | E1, E12; row ages |
| S8 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes the CHECK is graded by; last commit 2026-12-10 | 2026-12-10 | tool (3d) | CHECK |
| S9 | Absence + refill measurements this run: local refs 0 for the row, remote ref present (S3); `burst_out/` + `.superleader/` absent; this worktree reflog epoch 1797134531 = 2026-12-13T04:02:11Z | 2026-12-13 | tool/git (0d) | E11, E12; F2, F6 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven arithmetic (duration,
span, gap, mean, median, share, ratio on the dated clocks above) is flagged and
excluded. No instant above is invented: the claim, BURST-404, BRIEF-MIRROR/
AGENT-PULSE and SEEN post seconds are n/p and never interpolated; the READY sha
is recovered from git and labelled recovered, never relayed.

## Ranked fleet lessons (scored; winner first = do first)

Criteria carried from this seat's series for comparability: comparability
(compares like with like) 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Lesson | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Decompose every READY->LANDED into wait-for-batch-start + queue position + squash->done flush, and read the flush lag as an ordered band whose head width is the batch-start-to-first-post gap — never by total, `done_at` span or head flip alone.** Measured: the audited row's 2140 s is 79.5% batch-start wait (F3); wave256's band is 189-422 s (spread 233 s) where wave251 at the same depth was 172-213 s (spread 41 s, zero bumps) — the shape changed character (head drain into a 189-194 s plateau, F5) while depth did not move, so the band's shape and its head identity, not its totals, carry the lander news for the fourth wave in a row. | 5 | 5 | 5 | **5.00** |
| 2 | **Record the batch-start second (first squash) and the first-post second in every refill brief, beside the `done_at` span.** Measured: the wave's maximum lag 422 s is exactly 03:41:50Z -> 03:48:52Z, and without those two seconds the 233 s spread reads as lander slowness instead of a late flush start (F5). Two seconds per wave in the brief makes every later audit single-clock at the head where the spread lives. | 5 | 5 | 4 | **4.70** |
| 3 | **Replay the full main-chain window; never assume the allocated set is the window.** Measured: 24 lander squashes span the wave, 2 of them non-allocated extras interleaved between allocated positions (approaching the audited row itself, E10) — yet the largest allocated gap, 68 s between git37 and git18, contains no squash at all (F6). Position and gap audits that skip the replay miscount both ways. | 5 | 4 | 4 | **4.40** |
| 4 | **Relay the READY sha (and LANDED sha) in every allocation line.** Measured for the third straight wave: this brief relays neither sha for git49 — the READY tip `7cb7fc038a03` is recoverable only because the remote ref still points at the builder commit and the blobs match (E5/E7). One extra field per seat retires the recovery step and the inference that rides on it. | 4 | 5 | 4 | **4.30** |
| 5 (REJECTED) | **Read the audited row's 2140 s READY->done (joint 5th largest of 20) or the wave's 233 s lag spread as seat git49 slowness, or as the lander degrading at depth 22.** Refuted by F3/F4/F5: 79.5% of the total is batch-start wait, the seat leg (654 s) is the smallest measured leg of its age, the plateau settles at 189-194 s, and the same depth produced a 41 s spread last wave — spread moved because the flush started 422 s after the batch, not because depth or the seat changed. | 2 | 2 | 3 | **2.30** |

**Winner: rule 1 (5.00).** DO THIS FIRST: the leader's wave health read is the
ordered lag band replayed from `git log` (full window, extras named — rule 3)
joined to the brief's `done_at` column — head identity (batch-start to
first-post), drain shape, plateau level and micro-bump count — plus the two
relay seconds of rule 2 recorded in the refill brief, so a widening head or a
rising plateau is visible wave-over-wave instead of being discovered from a
compressed `done_at` span or a single head flip. Rules 2 and 4 cost one relayed
second-pair and one field per allocation line respectively; rule 3 costs one
window replay per audit.

## Risks / what would refute this study

- If the brief's 03:13:29Z is a todo-scan second rather than the READY post
  second (the allocation line fuses SEEN+READY with no provenance label, and
  git37's line shows the fusion is not even uniform), the 2140 s point becomes
  an upper bound (READY->done <= 2140 s) and the 1701 s wait leg grows; the
  229 s squash->done leg is unaffected. Rule 2 exists to retire exactly this
  risk and is still unimplemented in the relay shape.
- If the remote ref `origin/burst/t_26121302364470b6be` advanced after READY —
  e.g. a post-READY commit carrying the same payload blob — then E5's recovered
  sha12 is the ref tip, not provably the READY-time tip; the blob equality (E7)
  bounds the damage to the sha label only, since exactly one builder commit
  names the row (E9).
- If the lander's `-05:00` stamp is a fixed offset rather than its local zone,
  the batch's 306 s span becomes a constant shift; per-row lags (differences of
  the two clocks) are unaffected within a wave, but the cross-clock
  1701 s/1911 s legs would move by the offset error and F3's split would need
  restating.
- If git4 (no READY second relayed) or git37 (SEEN-only relay) in fact had
  READY seconds outside 03:12:59Z-03:22:49Z, the 590 s READY span and the
  1637-2153 s range widen; the lag band, the batch-start reading and F5's shape
  stand, since all three sit at squash positions 4 and 22 with in-band lags
  (357 s head drain, 193 s plateau).
- If a sibling row lands this slug first (stand-down), this file is the
  stand-down loser and writes nothing more; measured absent at
  2026-12-13T04:04:14Z at build start and stated once there.

## CHECK (measured 2026-12-13 by the checker sub-agent, this run)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave256-landing-1212.md`
  -> **36** (>= 5 required), exit 0.
- Freshness `python3 tools/study_freshness_check.py studies/git49-wave256-landing-1212.md`
  -> exit 0: `studies/git49-wave256-landing-1212.md: dated=15 oldest=2026-12-10 reference=2026-12-13`.
- Full suite `python3 -m pytest -q` -> exit 0:
  `5093 passed, 4 skipped, 312 xfailed in 111.88s (0:01:51)`.
- `git status --porcelain` -> only this studies file added (plus the pre-existing
  unstaged `opencode.json` harness edit in the Scope note, not staged by this row).
