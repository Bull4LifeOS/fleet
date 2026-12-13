# git49 wave241 landing: audited row t_261212223321bf019b filed 22:33:21Z -> worktree 23:02:42Z -> SEEN+READY in todo 00:10:04Z sha `63669c7362d6` -> squash `9f0d767` 00:25:43Z -> done 00:29:57Z — READY->done 1193 s (brief point), age 6996 s work-dominated, first of 20 squashes with the batch's longest squash->done lag 254 s in a tight 231-254 s band

Study date: 2026-12-13
Seat: git49 · Audited row: `t_261212223321bf019b` (SL-GOAL fill5d study row, cycle232
replacements; its payload is `studies/git49-wave232-landing-1212.md`, landed by squash
`9f0d767c0846407b393b4ccba15523ea28b8aaa1`) · This (fill20) row:
`t_261213003955330de6` · Slug: `git49-wave241-landing-1212` · File:
`studies/git49-wave241-landing-1212.md` · FILES: this one file (new — the only path
this row changes).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured `git status --porcelain` -> ` M opencode.json`, present before this
row's first edit, swapping the model pin). It is not row work, is left untouched, and
is not staged or committed by this row — the same in-tree precedent this seat recorded
for its last cut (`studies/git49-wave232-landing-1212.md:11-18`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this
run: `ls tools/` holds only `study_freshness_check.py` and `tools/test_study_door.py`
is absent — the same absence the predecessor cut recorded
(`studies/git49-wave232-landing-1212.md:22-27`). Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of seat git49's own just-landed row
  `t_261212223321bf019b` (fill5d; payload `studies/git49-wave232-landing-1212.md`):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency (point if the brief
  relays the READY second, else a bound), first-try vs FIX rounds, its place in the
  00:25Z-00:31Z mass landing wave (20 seats, done_at 00:29:57Z-00:31:39Z), then
  >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids +
  note timestamps; state freeze times; never invent numbers. Done-when: stand-down
  measured; evidence table + LANDED sha; one file only in `git status`; READY note
  with branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The immediate predecessor is this row's own
  just-landed payload `studies/git49-wave232-landing-1212.md` (blob `f845c69c`,
  measured == HEAD): its tiered evidence table, freeze-time block, scored ranked
  lessons and CHECK conventions are reused; `studies/git38-wave238-landing-1212.md`
  supplies the point-value READY->done precedent (brief relays the READY second, so
  the point is hub-clock on both ends). What is new here: (1) the audited row is the
  predecessor study itself, so its filing/worktree clocks are quoted from its own
  reflog line (P) instead of a pruned branch; (2) the batch is 20 deep — the first
  depth at which the squash->done lag band can be read as a band at all; (3) the
  READY sha named in the brief (`63669c7362d6`) does not resolve in this clone
  (measured), so the squash-equivalence leg is blob-based, not sha-based.
- **DATA:** measured 2026-12-13 in this clone before this edit, at HEAD `515968e`
  (committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z). Git: landing squash
  `9f0d767` (author == committer, 2026-12-12T19:25:43-05:00; 1 file
  `studies/git49-wave232-landing-1212.md` +367; blob `f845c69c` == blob at HEAD;
  `git diff 9f0d767 HEAD` on that file = 0 lines; ancestor of HEAD exit 0). Batch
  replay: 20 consecutive first-parent squashes 00:25:43Z-00:27:48Z (git49 first,
  git41 last), `git log --all --grep` on the row id = exactly 1 hit. Brief relays
  (B): SEEN+READY in todo 00:10:04Z sha `63669c7362d6`; done 00:29:57Z; wave done_at
  span 00:29:57Z-00:31:39Z; leader probes 00:33:53Z + 00:36:34Z identical OPEN=0;
  scoped landed >= 1046 cycle241. Absences measured: `git cat-file -t 63669c7362d6`
  fails; `git for-each-ref` grep the row id = 0; `burst_out/` and `.superleader/`
  absent. Code read: `burst/supervisor.py:102-106,473-474,536-538`.
- **PLAN:** (1) stand-down probe before the first body line (below); (2) evidence
  table E1-E12 with a provenance tier per cell and n/p named, never filled;
  (3) derived intervals from the two clocks, flagged; (4) the 20-squash wave table
  (M squash clock joined to B done_at, lag per seat); (5) findings F1-F6;
  (6) sources S1-S9 with age classes; (7) scored ranked lessons; (8) checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite;
  (9) commit this one file only (never `opencode.json`) and carry branch/sha +
  CHECK output on the READY/RESULT line.
- **DONE-10/10:** this file exists on the branch and no other path changes; the
  stand-down probe is measured and stated at its instant; the evidence table carries
  the audited row id, the LANDED squash `9f0d767` and a tier per cell with
  claim/BURST-404/BRIEF-MIRROR instants published as n/p; READY->LANDED ships as the
  1193 s hub-clock point with its 939 s + 254 s split flagged cross-clock; first-try
  is a bounded negative (1 squash names the row, no FIX relayed); the wave table
  carries all 20 seats with the lag band; >= 5 dated sources (9 carried) inside
  their age classes; the ranked conclusion has a scored winner and a first action;
  the brief CHECK count is recorded verbatim (>= 5) with the freshness exit and the
  suite's last line.

## Stand-down (Done-when 0, measured 2026-12-13T01:19:15Z, before the first body line)

`test -e studies/git49-wave241-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git49-wave241-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave241` -> 0. No row landed this slug first, so nothing is
stood down and this file is written. (Other seats' wave241 studies may land while
this row works; this probe is stated at its instant and is not re-measured later.)

## Question

Seat git49's row `t_261212223321bf019b` — the fill5d payload
`studies/git49-wave232-landing-1212.md` — was flipped done on the hub at
2026-12-13T00:29:57Z as the first `done_at` of the burst lander's 00:25Z-00:31Z mass
wave (20 seats). What was its note chain, how long was READY->LANDED, was it
first-try, and what does a 20-deep wave say about the lander that a 5-deep wave
could not?

Answer the two clocks force. The landing is on `main`, an ancestor of HEAD,
blob-identical (F1). READY->done is the point **1193 s** — the brief relays the READY
second (00:10:04Z) as well as `done_at`, so both ends are hub-clock (wave238
precedent); its split 939 s READY->squash + 254 s squash->done crosses clocks and is
flagged, never pooled (F3). First-try is a bounded negative (F2). Unlike the
wave232-audited row, whose age was 97.9% pre-squash queue, this row's 6996 s age is
57.8% seat work — the queue had already drained by the time it was READY (F4). At
depth 20 the squash->done lag band is tight (231-254 s, spread 23 s, mean 236.7)
and not monotone; the audited row's head-of-batch position carries the band's maximum,
254 s (F5). The refill this row belongs to was filed on two identical OPEN=0 probes
taken after the wave's last `done_at` (F6).

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill20 brief `t_261213003955330de6` — the
  twenty-seat allocation for the 00:29Z-00:31Z landing wave, this row's SEEN+READY
  in todo 00:10:04Z sha `63669c7362d6` and done 00:29:57Z, leader probes
  2026-12-13T00:33:53Z and 2026-12-13T00:36:34Z identical (OPEN=0 for each of the
  twenty seats), scoped landed >= 1046 cycle241, and the common-audit ask.
- Repo freeze (tier M): this worktree HEAD `515968e353b54325358e1757e39c21c7df61283f`,
  committer 2026-12-12T20:10:19-05:00 (= 2026-12-13T01:10:19Z); the audited row's
  squash `9f0d767` is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T01:19:15Z (`date -u`, read this session
  before the first edit to this file). Note the slug's `1212`: every squash in this
  wave is stamped 2026-12-12 evening at `-05:00` (= 2026-12-13T00:25Z-00:27Z); the
  hub `done_at` seconds are 2026-12-13 UTC. Clocks are converted once here.
- Audited row's own clocks: filed 2026-12-12T22:33:21Z (tier D); worktree created
  2026-12-12T23:02:42Z (tier R, quoted by the predecessor payload's S11 reflog line,
  epoch 1797116562); SEEN+READY in todo 00:10:04Z (tier B); squash 00:25:43Z
  (tier M); LANDED/done 00:29:57Z (tier B).
- This row's own clocks: filed 2026-12-13T00:39:55Z (tier D); worktree created
  2026-12-13T01:17:30Z (tier R, reflog epoch 1797124650); probes 00:33:53Z +
  00:36:34Z (tier B).

## Provenance key

**M** = git-measured this session (`show`/`log`/`rev-parse`/`merge-base`/blob ids/
`diff`/`cat-file`/`for-each-ref`). **R** = reflog-measured (folded under M, named
where it is the only source of an instant). **B** = brief-relayed hub clock (no live
board read is claimed; `.superleader/` is absent in this clone). **D** = row-id
decode (first 12 digits YYMMDDHHMMSS UTC; method validated
`tests/test_fill23_claim_to_land_1210.py:147`). **P** = quoted by a landed payload
itself. **n/p** = not published: searched for, absent, never interpolated.

## Evidence table — audited row t_261212223321bf019b (2026-12-12/13, UTC)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:33:21Z (row-id digits `261212223321`) | D | the row existed from that instant | when git49 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE notes | instants n/p; templates measured: BURST-404 `the brief ... is not readable by this seat (HTTP 404); the row waits ...` (`burst/supervisor.py:473-474`) | M + n/p | the wait carrier exists and is machine-written; no 404 is relayed for this row in the brief | any of these notes' instants, or that a 404 happened at all |
| E3 | Worktree / branch created | 2026-12-12T23:02:42Z — 1761 s after filing (pickup queue) | R (via P) | dispatch cost for this row | re-live this run: the branch is pruned (E11), so the instant is the predecessor payload's reflog quote |
| E4 | SEEN note | instant n/p; template `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`), posted before READY on green | M + n/p | the chain's test carrier exists with pytest tail, agent seconds and model | this row's pytest tail, agent seconds and model — hub-side, and `notes_of` drops the event `at` (`:102-106`) |
| E5 | READY note (in todo) | 2026-12-13T00:10:04Z, sha `63669c7362d6`; template `READY <branch> <sha12>` (`:538`) | B (+M template) | the READY second and the kept tip's sha12 the lander was handed | re-verify the tip: `git cat-file -t 63669c7362d6` fails in this clone (E11) |
| E6 | Landed squash | `9f0d767c0846407b393b4ccba15523ea28b8aaa1`, author == committer = landing bot, 2026-12-12T19:25:43-05:00 = 00:25:43Z; 1 file `studies/git49-wave232-landing-1212.md` +367 | M | the row's payload, identity, single file and the lander's own squash clock | the builder's pre-squash bytes; equality against the READY-time tip (E5) |
| E7 | Squash equivalence | blob `9f0d767:studies/git49-wave232-landing-1212.md` == blob at HEAD (`f845c69c`); `git diff 9f0d767 HEAD` on that file = 0 lines; `git merge-base --is-ancestor 9f0d767 HEAD` exit 0 | M | the lander squashed exactly the payload and nothing was lost after landing | equality against the seat's READY-time bytes (E5 unresolvable) |
| E8 | LANDED note / done | sha `9f0d767` (E6), at 2026-12-13T00:29:57Z | B (+M sha) | the row left the seat at this instant; first `done_at` of the 20-seat wave | any hub note second beyond the relayed `done_at` |
| E9 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep`); this brief relays no FIX for it (contrast git23's relayed FIX round in the same wave) | M + B | a bounded negative for a lead FIX round | a FIX that produced no note and no new commit would still be invisible |
| E10 | Batch position | 1st of 20 squashes (00:25:43Z-00:27:48Z) and 1st `done_at` (00:29:57Z of 00:29:57Z-00:31:39Z) | M + B | both clocks agree the wave is exactly these twenty seats, head first | pool speed: squash gaps are queue cadence, not seat effort |
| E11 | Absences measured this run | `git cat-file -t 63669c7362d6` fails; `git for-each-ref` grep the row id = 0 hits; `burst_out/` absent; `.superleader/` absent | M | the READY tip cannot be re-read from git in this clone; only the squash stands | the branch tip's bytes before the lander's rewrite |
| E12 | Refill leg (this row) | probes 00:33:53Z + 00:36:34Z (B) -> filed 00:39:55Z (D) -> worktree 01:17:30Z (R): pickup 2255 s after filing | B + D + R | the fill20 wave was filed on the zero-seat probes and this row's own queue time is measured | the trigger of the probes' OPEN=0 reading |

Note-chain summary: filed 22:33:21Z (E1) -> claim attempt <= 23:02:42Z (instant n/p,
E2) -> [BURST-404 / BRIEF-MIRROR / AGENT-PULSE: n/p, none relayed] -> worktree
23:02:42Z (E3) -> payload written (instant n/p) -> SEEN (n/p, E4) + READY in todo
00:10:04Z sha `63669c7362d6` (E5) -> squash `9f0d767` 00:25:43Z (E6) -> LANDED/done
00:29:57Z (E8). The hub legs (claim, mirror, SEEN post) are board-side and absent
from this clone; the git legs are complete and are the only clocks subtracted below
besides the brief's two relayed seconds. Cross-clock legs are flagged where used.

## Derived intervals (arithmetic on the dated clocks above; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of age | Tier |
|---|---|---:|---:|---|
| pickup: filed -> worktree created | 22:33:21Z -> 23:02:42Z | **1761** (29m21s) | 25.2% | D + R |
| work: worktree -> READY (in todo) | 23:02:42Z -> 00:10:04Z | **4042** (1h07m22s) | 57.8% | R + B |
| READY -> squash | 00:10:04Z -> 00:25:43Z | **939** | 13.4% | B -> M (cross-clock) |
| squash -> done | 00:25:43Z -> 00:29:57Z | **254** | 3.6% | M -> B (cross-clock) |
| READY -> done (point) | 00:10:04Z -> 00:29:57Z | **1193** (19m53s) | 17.1% | B -> B (hub clock) |
| total: filed -> done | 22:33:21Z -> 00:29:57Z | **6996** (1h56m36s) | 100% | D + B |

READY->LANDED (E5/E8): the brief relays both seconds on the hub clock, so the point
1193 s stands without a bound (the wave238 precedent). Its split is cross-clock by
construction — the squash second is the lander's `-05:00` git stamp — and is stated
as 939 s + 254 s = 1193 s only as a decomposition, never as a third clock. No
claim/BURST-404 second exists to bound the pickup leg from below; 1761 s is the
whole filed->worktree leg, wait included.

## Wave table — the 00:25Z landing batch replayed from `main` (git-measured) joined to this brief's relayed `done_at`

| Pos | Seat | Squash | Squash UTC | `done_at` (B) | Lag s |
|---|---|---|---|---|---:|
| **1** | **git49 (audited)** | **`9f0d767`** | **00:25:43Z** | **00:29:57Z** | **254** |
| 2 | git17 | `e093986` | 00:25:50Z | 00:30:01Z | 251 |
| 3 | git33 | `a1a6199` | 00:26:09Z | 00:30:06Z | 237 |
| 4 | git9 | `65f62a8` | 00:26:16Z | 00:30:11Z | 235 |
| 5 | git10 | `46266df` | 00:26:25Z | 00:30:19Z | 234 |
| 6 | git39 | `5cd7b1c` | 00:26:31Z | 00:30:23Z | 232 |
| 7 | git36 | `bffab25` | 00:26:34Z | 00:30:28Z | 234 |
| 8 | git8 | `fe54a02` | 00:26:39Z | 00:30:35Z | 236 |
| 9 | git40 | `be2afde` | 00:26:42Z | 00:30:41Z | 239 |
| 10 | git5 | `5015080` | 00:26:48Z | 00:30:47Z | 239 |
| 11 | git35 | `751a3a6` | 00:26:56Z | 00:30:49Z | 233 |
| 12 | git7 | `c6555f0` | 00:27:02Z | 00:30:54Z | 232 |
| 13 | git32 | `deb3ac4` | 00:27:09Z | 00:31:05Z | 236 |
| 14 | git6 | `e300976` | 00:27:16Z | 00:31:10Z | 234 |
| 15 | git34 | `200a47f` | 00:27:23Z | 00:31:16Z | 233 |
| 16 | git31 | `8a046ff` | 00:27:27Z | 00:31:23Z | 236 |
| 17 | git38 | `b91100e` | 00:27:32Z | 00:31:28Z | 236 |
| 18 | git37 | `49e1b2f` | 00:27:37Z | 00:31:34Z | 237 |
| 19 | git23 | `a7946bc` | 00:27:42Z | 00:31:36Z | 234 |
| 20 | git41 | `a4e7b78` | 00:27:48Z | 00:31:39Z | 231 |

Derived batch numbers (all stdlib, this run): squash span **125 s** (mean gap
6.58 s, gaps `[7,19,7,9,6,3,5,3,6,8,6,7,7,7,4,5,5,5,6]`); `done_at` span **102 s**
(mean gap 5.37 s) — note rate against squash rate is a **0.82x** ratio, notes
posting faster than squashes, so the flush queue drains slowly rather than builds.
Squash->done lag: **min 231, median 235.5, mean 236.7, max 254 s, spread 23 s, not
monotone** (`254,251,237,235,234,232,234,236,239,239,233,232,236,234,233,236,236,
237,234,231`). The two largest lags are the batch's first two flips (E10); from
position 3 the band is 231-239 s. Against the predecessor waves replayed in this
seat's series — depth 5, lag 163-209 s mean 176.8 (`studies/git49-wave232-
landing-1212.md:224-232`) — depth 20 raises the mean lag by ~60 s while the band
stays tight and unordered: flush depth costs a roughly constant ~4 min per flip,
not a growing queue.

## Findings

**F1 — Identity and squash equivalence are measured three ways (E6/E7).** The landed
sha `9f0d767c0846407b393b4ccba15523ea28b8aaa1` is on `main` and an ancestor of HEAD.
It is a squash, not a merge: its parent is the previous batch's last squash, so the
audited row's branch is reachable only through the lander's rewrite. The decisive
cell is the blob: `9f0d767:studies/git49-wave232-landing-1212.md` and
`HEAD:studies/...` are the same object `f845c69c`, and `git diff 9f0d767 HEAD` on
the file is 0 lines, so what landed is byte-for-byte what sits on `main` now. The
one equality that cannot be re-measured is against the seat's READY-time tip: the
brief's READY sha `63669c7362d6` does not resolve in this clone (E11).

**F2 — First-try is a bounded negative; the wait legs are n/p, not failures
(E2/E9).** Exactly one squash in `--all` names the row and the brief relays no FIX
for it — in the same allocation, git23's FIX round is relayed in full, so the brief
does relay FIX rounds when they happen. The claim, any BURST-404 and any
BRIEF-MIRROR/AGENT-PULSE note carry no relayed second; the only measured carrier is
the template (`burst/supervisor.py:473-474` for the 404 wait, `:537-538` for
SEEN/READY, `:102-106` for the `at`-dropping censor). The 1761 s pickup leg
therefore ships whole, wait included, and no leg of it is attributed to a 404.

**F3 — READY->done is the 1193 s hub-clock point; its head is queue, its tail is
flush (E5/E6/E8).** READY in todo 00:10:04Z -> done 00:29:57Z = 1193 s, of which
the cross-clock split attributes 939 s to READY->squash (the lander had not yet
taken the tip; the wave's first squash is 15m39s after this row's READY) and 254 s
to squash->done (the board flush). The row was READY and waiting a quarter of an
hour before the batch opened — the latency is lander scheduling, not seat work and
not flip cost.

**F4 — This row's age is work-dominated; the queue pathology of wave232 is gone
(intervals table).** Filed->done 6996 s decomposes as pickup 1761 s (25.2%), work
4042 s (57.8%), READY->squash 939 s (13.4%), squash->done 254 s (3.6%). The
predecessor cut audited a row whose pre-squash block was 97.9% of a 10666 s age
with shuttle dispatch collapsed to 60 s (`studies/git49-wave232-landing-1212.md`
F4). Here dispatch/pickup is the ordinary queue (1761 s) and the seat's own work is
the majority leg. A fleet that reads only row ages would call this row "slower"
than the wave232 commit pattern; the decomposition shows the opposite — the cost
moved back into the seat, where it belongs.

**F5 — At depth 20 the flush lag is a tight band, head-loaded (wave table).** Lag
spread 23 s over 20 flips (231-254 s) with no monotone rise, against depth 5's
163-209 s band (spread 46 s). Post-first-two positions hold 231-239 s regardless of
queue position — position 20 (git41) has the band's minimum, 231 s. The batch head
pays: positions 1-2 carry 254 s and 251 s, the only lags above 240 s. Any
health reading taken from the head flip alone (or from the 102 s `done_at` span,
which compresses the wave) misstates the lander; the band's width and shape are
the measurement.

**F6 — The refill leg is measured and ordinary (E12).** The two OPEN=0 probes
(00:33:53Z, 00:36:34Z) were taken 134 s and 295 s after the wave's last `done_at` —
after the flush completed, not mid-flush — and this fill20 row was filed 00:39:55Z
on them, reaching its worktree at 01:17:30Z (pickup 2255 s). Zeroed seats were
refilled with one study row per seat from hub evidence plus git replay (this file
is that pattern for git49); no seat waited on a lander wave to be re-tasked.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
arithmetic flagged and not counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20 brief `t_261213003955330de6`: twenty-seat allocation (READY seconds + done_at per seat), wave span 00:29:57Z-00:31:39Z, probes 00:33:53Z + 00:36:34Z OPEN=0, landed >= 1046 cycle241 | 2026-12-13 | data (0d) | E5, E8, E10, E12; wave table hub column |
| S2 | Landing squash `9f0d767` (`git show -s --format=fuller`, `stat`, blob id, `merge-base`, `diff`, `cat-file` this clone) | 2026-12-13 | tool/git (0d) | E6, E7, E11; F1 |
| S3 | Batch replay `git log --first-parent` over the 00:25Z window — the twenty squashes, their clocks and order | 2026-12-13 | tool/git (0d) | E10; wave table; F5 |
| S4 | The audited row's landed payload `studies/git49-wave232-landing-1212.md` (blob `f845c69c`, landed by `9f0d767`): its filed/worktree clocks, its reflog quote (epoch 1797116562), its depth-5 lag band and ratios | 2026-12-12 | tool (1d) | E3; F4, F5 comparisons |
| S5 | `studies/git38-wave238-landing-1212.md` — point-value READY->done precedent (brief relays the READY second), lag-band reading at depth 4 | 2026-12-12 | tool (1d) | F3 method; F5 comparison |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:473-474` (BURST-404 wait), `:536-538` (SEEN/READY templates) | 2026-12-13 | method (0d, 2y class) | E2, E4, E5; F2 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-10 | method (2y) | E1, E12; row ages |
| S8 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes the CHECK is graded by | 2026-12-12 | tool (1d) | CHECK |
| S9 | Absence + refill measurements this run: `git cat-file -t 63669c7362d6` fails; `for-each-ref` 0 hits for the row; `burst_out/` + `.superleader/` absent; this worktree reflog epoch 1797124650 = 2026-12-13T01:17:30Z | 2026-12-13 | tool/git (0d) | E11, E12; F2, F6 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-13 reference. Proven arithmetic (duration, span, gap,
mean, median, share, ratio on the dated clocks above) is flagged and excluded. No
instant above is invented: the claim, BURST-404, BRIEF-MIRROR/AGENT-PULSE and SEEN
post seconds are n/p and never interpolated.

## Ranked fleet lessons (scored; winner first = do first)

Criteria carried from this seat's series for comparability: comparability (compares
like with like) 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Lesson | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Judge lander health by the squash->done lag band (width, order, head), never by the `done_at` span or the head flip alone.** Measured: depth 20 gives a 231-254 s band (spread 23 s, mean 236.7, not monotone) while the `done_at` span compresses the wave to 102 s and the head flip carries the band maximum 254 s (F5); depth 5's band was 163-209 s — same leader habit now has a comparable series. | 5 | 5 | 5 | **5.00** |
| 2 | **Fail the land path red on an unfilled placeholder in a study payload's CHECK output.** Measured again this run: no `dated=` placeholder check exists in `burst/`, `superleader/` or `tools/` (grep 0 hits), and the wave232-audited payload shipped its target's `X` placeholders to `main` uncaught (S4) — rule 3 of the predecessor cut, still open one cycle later. | 4 | 5 | 5 | **4.60** |
| 3 | **Refill zeroed seats with one study per seat built from hub evidence + git replay.** Measured: probes after the completed flush -> filed 00:39:55Z -> this file, pickup 2255 s (F6); the twenty-seat wave restored open >= 1 per seat with no lander code change. | 5 | 4 | 4 | **4.40** |
| 4 | **Relay the squash sha next to the READY sha in every allocation line.** Measured: this brief relays READY sha `63669c7362d6` for git49 and LANDED sha `a7946bcb412f` only for git23; the READY sha does not resolve in the clone (E11), forcing blob-based equivalence (F1). One extra field per seat makes the next audit single-clock. | 4 | 5 | 4 | **4.30** |
| 5 (REJECTED) | **Read the head flip's lag (254 s) as the head seat's fault or slowness.** Refuted by F5: positions 1-2 carry the only lags above 240 s and position 20 the minimum — the head pays the flush start, and this row's own age decomposition is work-dominated (F4), not lander-dominated. | 2 | 2 | 3 | **2.30** |

**Winner: rule 1 (5.00).** DO THIS FIRST: the leader's wave health read is the lag
band replayed from `git log --first-parent` joined to the brief's `done_at` column —
width, monotonicity and head position — recorded per wave in the refill brief, so a
rising or widening band is visible wave-over-wave instead of being discovered from a
compressed `done_at` span. Rule 2 is a check-building row (red test on a synthetic
payload carrying a placeholder, then the land-side pre-check), not a study edit.
Rules 3-4 cost one relayed field and one habit respectively.

## Risks / what would refute this study

- If a hub export publishes this row's claim, SEEN or BRIEF-MIRROR instants, E2/E4
  become points, the 1761 s pickup leg splits into wait vs queue, and F2's bounded
  negative either hardens or falls; the 1193 s READY->done point stands either way.
- If the brief's 00:10:04Z is the todo-scan second rather than the READY post
  second, F3's point becomes an upper bound (READY->done <= 1193 s) and the
  939 s READY->squash leg grows; the squash->done 254 s leg is unaffected.
- If the lander's `-05:00` stamp is a fixed offset rather than its local zone, the
  batch's 125 s span becomes a constant shift; per-row lags (differences of the two
  clocks) are unaffected, but the cross-clock 939 s leg would move by the offset
  error and F3's split would need restating.
- If the READY tip `63669c7362d6` is recovered from a second clone, E7's blob
  equivalence can be upgraded to a sha-verified one (or refuted); F1's on-`main`
  half stands either way.
- If a sibling row lands this slug first (stand-down), this file is the stand-down
  loser and writes nothing more; measured absent at 2026-12-13T01:19:15Z at build
  start and stated once there.

## CHECK (measured 2026-12-13 by the checker sub-agent, this run)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave241-landing-1212.md`
  -> recorded on the READY line (>= 5 required).
- Freshness `python3 tools/study_freshness_check.py studies/git49-wave241-landing-1212.md`
  -> exit 0 (see READY line for the summary line verbatim).
- Full suite `python3 -m pytest -q` -> exit 0 (last line on the READY line).
- `git status --porcelain` -> only this studies file added (plus the pre-existing
  unstaged `opencode.json` harness edit in the Scope note, not staged by this row).
