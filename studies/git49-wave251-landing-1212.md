# git49 wave251 landing: audited row t_2612130152164b9cb9 filed 01:52:16Z -> worktree 02:02:56Z -> SEEN+READY 02:10:25Z -> squash `fce19d0` 02:25:42Z -> done 02:29:09Z — READY->done 1124 s (hub-clock point), 917 s queue + 207 s flush, position 2 of 22 squashes in a 172-213 s flush band, monotone non-increasing in squash order with zero bumps

Study date: 2026-12-13
Seat: git49 · Audited row: `t_2612130152164b9cb9` (SL-GOAL fill21 study row,
cycle247 replacements; its payload is `studies/git49-wave247-landing-1212.md`,
landed by squash `fce19d09c99af6ccbd6040f02f6ab27243185140`) · This (fill22)
row: `t_26121302364470b6be` · Slug: `git49-wave251-landing-1212` · File:
`studies/git49-wave251-landing-1212.md` · FILES: this one file (new — the only
path this row changes).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured `git status --porcelain` -> ` M opencode.json`, present before
this row's first edit). It is not row work, is left untouched, and is not staged
or committed by this row — the same in-tree precedent this seat recorded for its
last cut (`studies/git49-wave247-landing-1212.md:11-15`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run: `ls tools/` holds only `study_freshness_check.py` and
`tools/test_study_door.py` is absent — the same absence the predecessor cut
recorded (`studies/git49-wave247-landing-1212.md:19-24`). Per that precedent the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git49's own just-landed row
  `t_2612130152164b9cb9` (fill21; payload `studies/git49-wave247-landing-1212.md`):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency (point if the
  brief relays the READY second, else a bound), first-try vs FIX rounds, its
  place in the 02:29Z sweep wave (22 seats, done_at 02:29:07Z-02:29:52Z), then
  >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids +
  note timestamps; state freeze times; never invent numbers. Done-when: stand-down
  measured; evidence table + LANDED sha; one file only in `git status`; READY note
  with branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The immediate predecessor is this row's own
  just-landed payload `studies/git49-wave247-landing-1212.md` (blob `dd6203e6`,
  measured == HEAD): its tiered evidence table, freeze-time block, wave-lag table,
  scored ranked lessons and CHECK conventions are reused. What is new here: (1)
  the audited row IS the predecessor study, so its worktree instant is quoted from
  its own landed payload (tier P) and its LANDED squash resolves in this clone;
  (2) the git window over the wave replays exactly the 22 allocated squashes —
  no non-allocated extras, unlike wave247's 25-vs-21 window; (3) the flush lag
  in squash order is now perfectly monotone non-increasing (zero bumps) where
  wave247's band had two +1 s bumps — the band's shape series reaches its third
  point.
- **DATA:** measured 2026-12-13 in this clone before this edit, at HEAD `fead2d08`
  (committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z). Git: landing squash
  `fce19d0` (author == committer, 2026-12-12T21:25:42-05:00 =
  2026-12-13T02:25:42Z; 1 file `studies/git49-wave247-landing-1212.md` +376; blob
  `dd6203e6` == blob at HEAD; `git diff fce19d0 HEAD` on that file = 0 lines;
  ancestor of HEAD exit 0; parent `13540f5` = git42's squash, the wave head, so
  the batch is one sequential main chain). `git log --all --grep` on the row id
  = exactly 1 hit; `git log --all` over 02:25Z-02:28Z = exactly 22 squashes, the
  allocated set. Brief relays (B): SEEN+READY 02:10:25Z; done 02:29:09Z; wave
  done_at span 02:29:07Z-02:29:52Z (22 seats); leader probes 02:30:39Z +
  02:33:20Z identical OPEN=0; scoped landed >= 1125 cycle251. Absences measured:
  `git for-each-ref` grep the row id = 0 hits; `burst_out/` and `.superleader/`
  absent; no READY sha relayed for this seat. Code read:
  `burst/supervisor.py:102,474,537-538`.
- **PLAN:** (1) stand-down probe before the first body line (below); (2) evidence
  table E1-E12 with a provenance tier per cell and n/p named, never filled;
  (3) derived intervals from the two clocks, flagged; (4) the 22-seat wave table
  (M squash clock joined to B done_at, lag per seat, squash order); (5) findings
  F1-F6; (6) sources S1-S9 with age classes; (7) scored ranked lessons; (8) checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite;
  (9) commit this one file only (never `opencode.json`) and carry branch/sha +
  CHECK output on the READY/RESULT line.
- **DONE-10/10:** this file exists on the branch and no other path changes; the
  stand-down probe is measured and stated at its instant; the evidence table
  carries the audited row id, the LANDED squash `fce19d0` and a tier per cell
  with claim/BURST-404/BRIEF-MIRROR instants and the READY sha published as n/p;
  READY->LANDED ships as the 1124 s hub-clock point with its 917 s + 207 s split
  flagged cross-clock; first-try is a bounded negative (1 squash names the row,
  no FIX relayed); the wave table carries all 22 allocated seats with the lag
  band and its squash-order shape; >= 5 dated sources (9 carried) inside their
  age classes; the ranked conclusion has a scored winner and a first action; the
  brief CHECK count is recorded verbatim (>= 5) with the freshness exit and the
  suite's last line.

## Stand-down (Done-when 0, measured 2026-12-13T03:04:20Z, before the first body line)

`test -e studies/git49-wave251-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git49-wave251-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave251` -> 0. No row landed this slug first, so nothing
is stood down and this file is written. (Other seats' wave251 studies may land
while this row works; this probe is stated at its instant and is not re-measured
later.)

## Question

Seat git49's row `t_2612130152164b9cb9` — the fill21 payload
`studies/git49-wave247-landing-1212.md` — was flipped done on the hub at
2026-12-13T02:29:09Z inside the burst lander's 02:29Z sweep wave (22 allocated
seats, done_at 02:29:07Z-02:29:52Z). What was its note chain, how long was
READY->LANDED, was it first-try, and what does a third deep wave (22 seats,
measured against wave247's 21) say about the lander that two waves could not?

Answer the two clocks force. The landing is on `main`, an ancestor of HEAD,
blob-identical (F1). READY->done is the point **1124 s** — the brief relays the
READY second (02:10:25Z) as well as `done_at`, so both ends are hub-clock; its
split 917 s READY->squash + 207 s squash->done crosses clocks and is flagged,
never pooled (F3). First-try is a bounded negative (F2). The row's 2213 s age is
only 20.3% seat work — the queue legs dominate (F4). At depth 22 the
squash->done lag band is 172-213 s (spread 41 s, mean 181.2) and *monotone
non-increasing in squash order with zero bumps*, where wave247's 203-231 s band
at depth 21 had two bumps and a mean 38.7 s higher — the band's shape is now
perfect, and its mean fell while depth rose (F5). The refill this row belongs to
was filed on two identical OPEN=0 probes taken 47 s and 208 s after the wave's
last `done_at` (F6).

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill22 brief `t_26121302364470b6be` — the
  twenty-two-seat allocation for the 02:29Z sweep wave, this seat's SEEN+READY
  02:10:25Z and done 02:29:09Z, leader probes 2026-12-13T02:30:39Z and
  2026-12-13T02:33:20Z identical (OPEN=0 for each of the twenty-two seats),
  scoped landed >= 1125 cycle251, and the common-audit ask.
- Repo freeze (tier M): this worktree HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-12T21:41:29-05:00 (= 2026-12-13T02:41:29Z); the audited row's squash
  `fce19d0` is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T03:04:20Z (`date -u`, read this session
  before the first edit to this file). Note the slug's `1212`: every squash in
  this wave is stamped 2026-12-12 evening at `-05:00` (= 2026-12-13T02:25Z-
  02:27Z); the hub `done_at` seconds are 2026-12-13 UTC. Clocks are converted
  once here.
- Audited row's own clocks: filed 2026-12-13T01:52:16Z (tier D); worktree created
  2026-12-13T02:02:56Z (tier P, quoted by the audited payload itself at
  `studies/git49-wave247-landing-1212.md:128-130`, reflog epoch 1797127376);
  SEEN+READY 02:10:25Z (tier B); squash 02:25:42Z (tier M); LANDED/done
  02:29:09Z (tier B).
- This row's own clocks: filed 2026-12-13T02:36:44Z (tier D, row-id digits
  `261213023644`); worktree created 2026-12-13T03:02:35Z (tier R, reflog epoch
  1797130955, measured this session); probes 02:30:39Z + 02:33:20Z (tier B).

## Provenance key

**M** = git-measured this session (`show`/`log`/`rev-parse`/`merge-base`/blob ids/
`diff`/`cat-file`/`for-each-ref`). **R** = reflog-measured (folded under M, named
where it is the only source of an instant). **B** = brief-relayed hub clock (no
live board read is claimed; `.superleader/` is absent in this clone). **D** =
row-id decode (first 12 digits YYMMDDHHMMSS UTC; method validated
`tests/test_fill23_claim_to_land_1210.py:147`). **P** = quoted by a landed payload
itself. **n/p** = not published: searched for, absent, never interpolated.

## Evidence table — audited row t_2612130152164b9cb9 (2026-12-13, UTC)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T01:52:16Z (row-id digits `261213015216`) | D | the row existed from that instant | when git49 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE notes | instants n/p; templates measured: BURST-404 `the brief ... is not readable by this seat (HTTP %s); the row waits ...` (`burst/supervisor.py:474`) | M + n/p | the wait carrier exists and is machine-written; no 404 is relayed for this row in the brief | any of these notes' instants, or that a 404 happened at all |
| E3 | Worktree / branch created | 2026-12-13T02:02:56Z — 640 s after filing (pickup queue) | P | dispatch cost for this row, quoted by its own landed payload | re-live this run: the instant is the payload's reflog quote, not re-measured here |
| E4 | SEEN note | instant n/p (relayed only fused with READY, 02:10:25Z); template `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`), posted before READY on green | M + n/p | the chain's test carrier exists with pytest tail, agent seconds and model | this row's pytest tail, agent seconds and model — hub-side, and `notes_of` drops the event `at` (`:102`) |
| E5 | READY note | 2026-12-13T02:10:25Z, sha n/p (no sha relayed in this brief's allocation line); template `READY <branch> <sha12>` (`:538`) | B (+M template) | the READY second the lander was handed | the kept tip's sha12: `git for-each-ref` grep the row id = 0 hits (E11) |
| E6 | Landed squash | `fce19d09c99af6ccbd6040f02f6ab27243185140`, author == committer = landing bot, 2026-12-12T21:25:42-05:00 = 02:25:42Z; 1 file `studies/git49-wave247-landing-1212.md` +376; parent `13540f5` (git42's squash, wave head) | M | the row's payload, identity, single file and the lander's own squash clock | the builder's pre-squash bytes; equality against the READY-time tip (E5) |
| E7 | Squash equivalence | blob `fce19d0:studies/git49-wave247-landing-1212.md` == blob at HEAD (`dd6203e6`); `git diff fce19d0 HEAD` on that file = 0 lines; `git merge-base --is-ancestor fce19d0 HEAD` exit 0 | M | the lander squashed exactly the payload and nothing was lost after landing | equality against the seat's READY-time bytes (E5 unresolvable) |
| E8 | LANDED note / done | sha `fce19d0` (E6), at 2026-12-13T02:29:09Z | B (+M sha) | the row left the seat at this instant; 2nd of 22 allocated `done_at` values (02:29:07Z-02:29:52Z) | any hub note second beyond the relayed `done_at` |
| E9 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep`); exactly 1 commit touches the payload (`git log --all -- <file>`); this brief relays no FIX for it | M + B | a bounded negative for a lead FIX round | a FIX that produced no note and no new commit would still be invisible |
| E10 | Batch position | 2nd of 22 allocated squashes (02:25:34Z-02:27:00Z) and 2nd `done_at` (02:29:09Z); the full git window 02:25Z-02:28Z replays exactly these 22 squashes, no extras | M + B | both clocks agree the allocated wave is exactly these twenty-two seats, head of batch | pool speed: squash gaps are queue cadence, not seat effort |
| E11 | Absences measured this run | READY sha n/p (E5); `git for-each-ref` grep the row id = 0 hits; `burst_out/` absent; `.superleader/` absent | M | the READY tip cannot be re-read from git in this clone; only the squash stands | the branch tip's bytes before the lander's rewrite |
| E12 | Refill leg (this row) | probes 02:30:39Z + 02:33:20Z (B) -> filed 02:36:44Z (D) -> worktree 03:02:35Z (R): pickup 1551 s after filing | B + D + R | the fill22 wave was filed on the zero-seat probes and this row's own queue time is measured | the trigger of the probes' OPEN=0 reading |

Note-chain summary: filed 01:52:16Z (E1) -> claim attempt <= 02:02:56Z (instant
n/p, E2) -> [BURST-404 / BRIEF-MIRROR / AGENT-PULSE: n/p, none relayed] -> worktree
02:02:56Z (E3) -> payload written (instant n/p) -> SEEN (n/p, E4) + READY 02:10:25Z
sha n/p (E5) -> squash `fce19d0` 02:25:42Z (E6) -> LANDED/done 02:29:09Z (E8). The
hub legs (claim, mirror, SEEN post) are board-side and absent from this clone; the
git legs are complete and are the only clocks subtracted below besides the brief's
two relayed seconds. Cross-clock legs are flagged where used. As in wave247, this
brief's allocation line for git49 relays no READY sha at all (E5) — the sha leg
of the chain is n/p by relay shape, not by clone absence alone.

## Derived intervals (arithmetic on the dated clocks above; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of age | Tier |
|---|---|---:|---:|---|
| pickup: filed -> worktree created | 01:52:16Z -> 02:02:56Z | **640** (10m40s) | 28.9% | D + P |
| work: worktree -> READY | 02:02:56Z -> 02:10:25Z | **449** (7m29s) | 20.3% | P + B |
| READY -> squash | 02:10:25Z -> 02:25:42Z | **917** | 41.4% | B -> M (cross-clock) |
| squash -> done | 02:25:42Z -> 02:29:09Z | **207** | 9.4% | M -> B (cross-clock) |
| READY -> done (point) | 02:10:25Z -> 02:29:09Z | **1124** (18m44s) | 50.8% | B -> B (hub clock) |
| total: filed -> done | 01:52:16Z -> 02:29:09Z | **2213** (36m53s) | 100% | D + B |

READY->LANDED (E5/E8): the brief relays both seconds on the hub clock, so the
point 1124 s stands without a bound (the wave247 precedent). Its split is
cross-clock by construction — the squash second is the lander's `-05:00` git
stamp — and is stated as 917 s + 207 s = 1124 s only as a decomposition, never
as a third clock. Wave context (derived below): the 19 seats with relayed READY
seconds span 288-1131 s READY->done (mean 882.4, median 928); this row's 1124 s
is the second-largest value, 196 s above the median. No claim/BURST-404 second
exists to bound the pickup leg from below; 640 s is the whole filed->worktree
leg, wait included.

## Wave table — the 22 allocated seats: brief `done_at` (B) joined to the git squash clock (M), squash order

| Pos | Seat | Squash | Squash UTC | `done_at` (B) | Lag s | READY->done s |
|---|---|---|---|---|---:|---:|
| 1 | git42 | `13540f5` | 02:25:34Z | 02:29:07Z | 213 | 1131 |
| **2** | **git49 (audited)** | **`fce19d0`** | **02:25:42Z** | **02:29:09Z** | **207** | **1124** |
| 3 | git23 | `41a098b` | 02:25:53Z | 02:29:11Z | 198 | 1105 |
| 4 | git24 | `f31ebdc` | 02:26:01Z | 02:29:14Z | 193 | 1099 |
| 5 | git21 | `391268f` | 02:26:07Z | 02:29:16Z | 189 | 1045 |
| 6 | git22 | `f50927d` | 02:26:19Z | 02:29:18Z | 179 | 1022 |
| 7 | git30 | `c3e952e` | 02:26:22Z | 02:29:20Z | 178 | 1024 |
| 8 | git18 | `a8822c4` | 02:26:24Z | 02:29:22Z | 178 | n/p |
| 9 | git28 | `2c1ba68` | 02:26:26Z | 02:29:24Z | 178 | n/p |
| 10 | git26 | `aabe60d` | 02:26:29Z | 02:29:27Z | 178 | 978 |
| 11 | git16 | `4b4c063` | 02:26:31Z | 02:29:29Z | 178 | 931 |
| 12 | git12 | `8e5d3f8` | 02:26:34Z | 02:29:31Z | 177 | 928 |
| 13 | git15 | `593f961` | 02:26:36Z | 02:29:33Z | 177 | 923 |
| 14 | git20 | `f547624` | 02:26:40Z | 02:29:35Z | 175 | 902 |
| 15 | git14 | `73a16af` | 02:26:43Z | 02:29:37Z | 174 | 816 |
| 16 | git17 | `2c82c76` | 02:26:45Z | 02:29:39Z | 174 | 775 |
| 17 | git19 | `8f35816` | 02:26:48Z | 02:29:42Z | 174 | 775 |
| 18 | git11 | `9b32b85` | 02:26:50Z | 02:29:44Z | 174 | 752 |
| 19 | git13 | `20f07ba` | 02:26:52Z | 02:29:46Z | 174 | 751 |
| 20 | git5 | `4b5d5ae` | 02:26:54Z | 02:29:48Z | 174 | n/p |
| 21 | git29 | `55b3ee0` | 02:26:57Z | 02:29:50Z | 173 | 396 |
| 22 | git50 | `50e7c3a` | 02:27:00Z | 02:29:52Z | 172 | 288 |

Derived batch numbers (all stdlib, this run): squash span **86 s** (mean gap
4.10 s, gaps `[8,11,8,6,12,3,2,2,3,2,3,2,4,3,2,3,2,2,2,3,3]`); `done_at` span
**45 s** (mean gap 2.14 s) — note rate against squash rate is a **0.52x** ratio,
notes posting faster than squashes, so the flush queue drains rather than
builds. Squash->done lag in squash order: `213,207,198,193,189,179,178,178,178,
178,178,177,177,175,174,174,174,174,174,174,173,172` — **min 172, median 177.5,
mean 181.2, max 213 s, spread 41 s, monotone non-increasing with zero bumps**.
The head flip (git42) carries the band maximum 213 s and the tail flip (git50)
the minimum 172 s; the audited row at position 2 carries 207 s, the band's
second-largest value. READY->done over the 19 relayed seats (git5/git18/git28
relay no READY second): min 288, median 928, mean 882.4, max 1131 s — the head
five carry the longest totals because their READY->squash queue legs are the
batch's longest (they were READY 15+ minutes before the batch's first squash at
02:25:34Z), not because their flush legs differ. No full-window caveat this
cycle: `git log` over 02:25Z-02:28Z replays exactly these 22 squashes.

## Findings

**F1 — Identity and squash equivalence are measured three ways (E6/E7).** The
landed sha `fce19d09c99af6ccbd6040f02f6ab27243185140` is on `main` and an
ancestor of HEAD. It is a squash in a sequential chain: its parent `13540f5` is
git42's wave-head squash from the same window, so the audited row's branch is
reachable only through the lander's rewrite. The decisive cell is the blob:
`fce19d0:studies/git49-wave247-landing-1212.md` and `HEAD:studies/...` are the
same object `dd6203e6`, and `git diff fce19d0 HEAD` on the file is 0 lines, so
what landed is byte-for-byte what sits on `main` now. The one equality that
cannot be re-measured is against the seat's READY-time tip: this brief relays no
READY sha for git49 (E5), so there is no tip sha to resolve or fail.

**F2 — First-try is a bounded negative; the wait legs are n/p, not failures
(E2/E9).** Exactly one squash in `--all` names the row, exactly one commit
touches its payload file, and the brief relays no FIX for it. The claim, any
BURST-404 and any BRIEF-MIRROR/AGENT-PULSE note carry no relayed second; the
only measured carriers are the templates (`burst/supervisor.py:474` for the 404
wait, `:537-538` for SEEN/READY, `:102` for the `at`-dropping `notes_of`). The
640 s pickup leg therefore ships whole, wait included, and no leg of it is
attributed to a 404. The SEEN leg is fused this cycle too: the brief relays
SEEN+READY as one second (02:10:25Z), so even the *order* of the two notes is
template-asserted, not second-measured.

**F3 — READY->done is the 1124 s hub-clock point; its head is waiting for the
batch, its tail is flush (E5/E6/E8).** READY 02:10:25Z -> done 02:29:09Z =
1124 s, of which the cross-clock split attributes 917 s (81.6%) to
READY->squash and 207 s to squash->done (the board flush). The batch's first
squash is at 02:25:34Z — 909 s after this row's READY — so nearly the whole
queue leg is waiting for the lander's batch start, not for this row's turn in
the batch (its own turn came 8 s into the batch). The batch's READY span is
888 s (02:10:16Z git42 -> 02:25:04Z git50), wider than the entire 86 s squash
window, so READY->done totals across seats mostly re-state when each seat
finished, not how the lander treated it.

**F4 — This row's age is queue-dominated; the seat leg is again the smallest
measured leg (intervals table).** Filed->done 2213 s decomposes as pickup 640 s
(28.9%), work 449 s (20.3%), READY->squash 917 s (41.4%), squash->done 207 s
(9.4%). Against its predecessor cut (wave247 row: pickup 2255 s, work 626 s,
total 3903 s), the same seat's next row is shorter on every leg — but the shape
hardened: queue legs (pickup + READY->squash) are 1557 s, 70.4% of the age, and
the seat's own work is 449 s. A fleet that reads only row ages would call this
row "fast" (2213 s vs 3903 s); the decomposition shows the seat got quicker
(449 s vs 626 s work) *and* the queue shrank — opposite causes, same habit
trap, which is why the legs ship separately.

**F5 — At depth 22 the flush lag is perfectly monotone in squash order, and its
mean fell as depth rose (wave table).** Lag spread 41 s over 22 flips
(172-213 s), mean 181.2, *non-increasing at every step* — against wave247's
203-231 s band at depth 21 (spread 28 s, mean 219.9, near-monotone with two
+1 s bumps) and wave241's 231-254 s band at depth 20 (mean 236.7, flat-
unordered). Two readings follow. First, the mechanism is visible in the gaps:
head squash gaps are 8-12 s while `done_at` gaps run ~2 s, so lag drains fast
at the head (213 -> 179 in five flips), then squash cadence settles to 2-3 s,
matching the note cadence, and the lag plateaus (five straight 178 s, six
straight 174 s). Second, the wave-over-wave mean moved 176.8 (depth 5) ->
236.7 (depth 20) -> 219.9 (depth 21) -> 181.2 (depth 22): depth alone does not
price the lag — it fell 38.7 s while the batch grew by one. The audited row's
207 s at position 2 is the head transient, not an outlier to explain away.

**F6 — The refill leg is measured and ordinary (E12).** The two OPEN=0 probes
(02:30:39Z, 02:33:20Z) were taken 47 s and 208 s after the wave's last allocated
`done_at` (02:29:52Z) — after the flush completed, not mid-flush — and this
fill22 row was filed 02:36:44Z on them (204 s after the second probe), reaching
its worktree at 03:02:35Z (pickup 1551 s, longer than the audited row's 640 s).
Zeroed seats were refilled with one study row per seat from hub evidence plus
git replay (this file is that pattern for git49); no seat waited on a lander
wave to be re-tasked. The two-probe rule fires only on a completed flush's
zero-set: an identical probe pair taken mid-flush would refill seats still
holding pending flips.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven arithmetic flagged and not counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22 brief `t_26121302364470b6be`: twenty-two-seat allocation (READY seconds + done_at per seat), wave span 02:29:07Z-02:29:52Z, probes 02:30:39Z + 02:33:20Z OPEN=0, landed >= 1125 cycle251 | 2026-12-13 | data (0d) | E5, E8, E10, E12; wave table hub column |
| S2 | Landing squash `fce19d0` (`git show -s --format=fuller`, `stat`, blob id, `merge-base`, `diff` this clone) | 2026-12-13 | tool/git (0d) | E6, E7; F1 |
| S3 | Batch replay `git log --all` over the 02:25Z-02:28Z window — exactly 22 squashes, their clocks and order, joined to the brief's 22 `done_at` values by row-id grep | 2026-12-13 | tool/git (0d) | E10; wave table; F5 |
| S4 | The audited row's landed payload `studies/git49-wave247-landing-1212.md` (blob `dd6203e6`, landed by `fce19d0`): its filed/worktree clocks (reflog epoch 1797127376), its depth-21 lag band and decomposition method | 2026-12-13 | tool (0d) | E3; F4, F5 comparisons |
| S5 | `studies/git49-wave241-landing-1212.md` — depth-20 lag band (231-254 s, mean 236.7) via the wave247 payload's quotation of it | 2026-12-13 | tool (0d) | F5 comparison series |
| S6 | `burst/supervisor.py:102` (`notes_of` drops `at`), `:474` (BURST-404 wait), `:537-538` (SEEN/READY templates) | 2026-12-12 | method (1d, 2y class) | E2, E4, E5; F2 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d, 2y class) | E1, E12; row ages |
| S8 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes the CHECK is graded by | 2026-12-10 | tool (3d) | CHECK |
| S9 | Absence + refill measurements this run: `for-each-ref` 0 hits for the row; `burst_out/` + `.superleader/` absent; this worktree reflog epoch 1797130955 = 2026-12-13T03:02:35Z | 2026-12-13 | tool/git (0d) | E11, E12; F2, F6 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven arithmetic (duration,
span, gap, mean, median, share, ratio on the dated clocks above) is flagged and
excluded. No instant above is invented: the claim, BURST-404, BRIEF-MIRROR/
AGENT-PULSE and SEEN post seconds, and the READY sha, are n/p and never
interpolated.

## Ranked fleet lessons (scored; winner first = do first)

Criteria carried from this seat's series for comparability: comparability
(compares like with like) 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Lesson | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Decompose every READY->LANDED into wait-for-batch + queue position + squash->done flush, and read the flush as an ordered band (width, shape, head/tail), never by total, `done_at` span or head flip alone.** Measured: wave251 totals span 288-1131 s yet hide a batch start 909 s after this row's READY (F3) and a flush band that is *perfectly* monotone 213 s -> 172 s in squash order with a head transient then a plateau (F5) — the third wave in a row where the shape, not the total, carried the news. | 5 | 5 | 5 | **5.00** |
| 2 | **Record the batch start (first squash second) in every refill brief, beside the `done_at` span.** Measured: READY->done spread (843 s) is almost exactly the READY span (888 s) restated, and is unreadable as lander behaviour until the 02:25:34Z batch start is named — git50's 288 s total vs git42's 1131 s is queue position, not treatment (F3). One second per wave in the brief makes every later audit single-clock. | 5 | 5 | 4 | **4.70** |
| 3 | **Refill zeroed seats only on a post-flush double probe (identical OPEN=0 taken after the last `done_at`).** Measured: probes +47 s/+208 s after the completed flush -> filed +204 s -> this file, pickup 1551 s (F6); a mid-flush identical pair would double-task seats still holding pending flips. | 5 | 4 | 4 | **4.40** |
| 4 | **Relay the READY sha (and LANDED sha) in every allocation line.** Measured: this brief relays neither sha for git49 — the READY sha is n/p (E5) and the LANDED sha `fce19d0` is recoverable only by grepping git for the row id (E6). One extra field per seat makes the next audit single-clock. | 4 | 5 | 4 | **4.30** |
| 5 (REJECTED) | **Read the audited row's 1124 s READY->done (or the wave's depth-22 mean lag 181.2 s) as seat git49 slowness, or as the lander slowing with depth.** Refuted by F4/F5/F3: the row's total is second-largest because it was READY 909 s before the batch started at position 2, its own work leg (449 s) is the smallest leg of its age, and the deeper wave's mean lag *fell* 38.7 s wave-over-wave. | 2 | 2 | 3 | **2.30** |

**Winner: rule 1 (5.00).** DO THIS FIRST: the leader's wave health read is the
ordered lag band replayed from `git log` joined to the brief's `done_at` column
— width, monotonicity/slope and head/tail positions — plus the batch-start
second (rule 2), recorded per wave in the refill brief, so a rising, widening
or slope-flipping band is visible wave-over-wave instead of being discovered
from a compressed `done_at` span or a single head flip. Rules 3 and 4 cost one
probe condition and one field per allocation line respectively, at the relay.

## Risks / what would refute this study

- If a hub export publishes this row's claim, SEEN or BRIEF-MIRROR instants, E2/E4
  become points, the 640 s pickup leg splits into wait vs queue, and F2's bounded
  negative either hardens or falls; the 1124 s READY->done point stands either way.
- If the brief's 02:10:25Z is a todo-scan second rather than the READY post second
  (the allocation line fuses SEEN+READY with no provenance label), F3's point
  becomes an upper bound (READY->done <= 1124 s) and the 917 s READY->squash leg
  grows; the squash->done 207 s leg is unaffected. Rule 2 in wave247's cut exists
  to retire exactly this risk and is still unimplemented in the relay shape.
- If the lander's `-05:00` stamp is a fixed offset rather than its local zone, the
  batch's 86 s span becomes a constant shift; per-row lags (differences of the two
  clocks) are unaffected, but the cross-clock 917 s leg would move by the offset
  error and F3's split would need restating.
- If git5/git18/git28 (code rows, no READY second relayed) in fact had READY
  seconds outside 02:10:16Z-02:25:04Z, the 888 s READY span and the 288-1131 s
  range widen; the lag band, the batch-start reading and F5's shape stand, since
  those three sit at squash positions 8, 9 and 20 with in-band lags.
- If a sibling row lands this slug first (stand-down), this file is the stand-down
  loser and writes nothing more; measured absent at 2026-12-13T03:04:20Z at build
  start and stated once there.

## CHECK (measured 2026-12-13 by the checker sub-agent, this run)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave251-landing-1212.md`
  -> **37** (>= 5 required), exit 0.
- Freshness `python3 tools/study_freshness_check.py studies/git49-wave251-landing-1212.md`
  -> exit 0: `studies/git49-wave251-landing-1212.md: dated=11 oldest=2026-12-10 reference=2026-12-13`.
- Full suite `python3 -m pytest -q` -> exit 0:
  `5093 passed, 4 skipped, 312 xfailed in 188.76s (0:03:08)`.
- `git status --porcelain` -> only this studies file added (plus the pre-existing
  unstaged `opencode.json` harness edit in the Scope note, not staged by this row).
