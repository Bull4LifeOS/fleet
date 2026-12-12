# Post-mirror chain times: git20's fill12 chain against the fleet cohort — ranked latency rules

Slug: `postmirror-chain-times-1210` · Study date: 2026-12-12 · Seat: git20 ·
Row: t_261212004519d7cb35 (SL-GOAL fill27, cycle113 replacements) ·
Subject row: t_261211043036b78c08 (git20 fill12, filed 2026-12-11).

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: Price git20's fill12 post-mirror chain (mirror -> SEEN -> READY ->
  LANDED 2026-12-11T05:27:58Z) and compare each priced leg against the fleet
  cohort's SEEN/READY timestamps from notes relayed in sibling carriers; rank
  latency rules, first = do first. One new file only; no code.
- BEST: Reuse-after-audit, extend the gap. The predecessor carrier
  `tests/test_own_postmirror_chain_1210.py` (git20, fill17) priced this chain's
  one computable sum and censored the other legs; `tests/test_fastest_seen_to_land_1210.py`
  (git9) ranked wave-18 SEEN agent-seconds; `tests/test_wave18_feeder_rows_1210.py`
  (git1) holds the wave-18 READY clocks; `tests/test_fill12_cohort_completion_1210.py`
  (git44) holds the fill12 cluster-A commit clocks; `tests/test_own_ready_to_land_wait_1210.py`
  (git18) holds the 05:18 drain READY waits. This file's gap: git20 placed in
  those cohort distributions leg by leg, which no predecessor does.
- DATA: Measured 2026-12-12 in this clone (HEAD `bdd9f42`, branch
  `burst/t_261212004519d7cb35`) from the in-tree carriers above, all dated
  2026-12-11, plus landed studies cited in Sources. Wave-18 hub instants are
  brief-supplied in those carriers (labelled B there) with checker END freeze
  2026-12-11T05:30:33Z; the 05:18 drain freeze is 2026-12-11T05:20:11Z. All
  intervals below were recomputed 2026-12-12 (proven math, any age, not
  counted as sources). `tools/test_study_door.py` named by the kit preamble
  does not exist in this checkout (verified 2026-12-12: `tools/` holds only
  `study_freshness_check.py`), so this note ships in the deliverable.
- PLAN: (1) stand-down check (slug absent from `studies/`, verified by `ls`
  2026-12-12); (2) git20 stage table with each leg priced, bounded, or
  censored; (3) cohort tables (wave-18 primary, 05:18 drain secondary, fill12
  cluster-A commit clock) with n and coverage on every rate; (4) ranked rules
  with a falsifier; (5) checker re-runs the brief CHECK and the full suite.
- DONE-10/10: evidence table (row ids + timestamps, freeze times stated);
  >= 5 dated sources in threshold (freshness exit 0); ranked conclusion,
  winner first; `git status` shows only this file added (harness
  `opencode.json` edit left uncommitted and reverted before commit);
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` count and the full
  `python3 -m pytest -q` last line pasted on the READY note.

## Question

After the mirror note exists, where does git20's fill12 row's time go before
LANDED 2026-12-11T05:27:58Z — and is that profile typical of the fleet cohort
landing in the same waves, or an outlier a leader should treat differently?

## Prior work read (named, read 2026-12-12 before writing)

1. Predecessor (same seat, same subject chain), embedded in
   `tests/test_own_postmirror_chain_1210.py:44-90,147-189` — git20's
   SEEN->LANDED sum (1606 s), censoring of mirror/READY legs, and the
   row-id attribution collision warning. Cited here, not re-derived.
2. Fastest SEEN->LANDED (git9), `tests/test_fastest_seen_to_land_1210.py:36-51,78-93`
   — wave-18 SEEN agent-seconds n=5, note-to-land n=3, Spearman rho -0.90.
3. Wave-18 feeder rows (git1), `tests/test_wave18_feeder_rows_1210.py:132-144,376-394`
   — the only wave-18 decisive READY clocks (git2, git43) and the timed land order.
4. Fill12 cohort completion (git44), `tests/test_fill12_cohort_completion_1210.py:126-148,323-328`
   — cluster-A filed/commit clocks and commit->hub lags for git20/git44/git46.
5. Own READY-to-LANDED wait (git18), `tests/test_own_ready_to_land_wait_1210.py:181-202`
   — 05:18 drain exact READY waits and SEEN-bounded waits, freeze 2026-12-11T05:20:11Z.
6. Mirror-note cadence, `studies/mirror-note-cadence-1210.md` — filing->mirror
   cadence and the rule that a censored leg is reported as a bound, never a number.
7. Ready-to-landed wait / latency, `studies/ready-to-landed-wait-1210.md` and
   `studies/ready-to-landed-latency-1210.md` — waits end at waves; cited for
   wave mechanics only.

## Method and freezes

Four stages, three legs: `mirror_at -> seen_at -> ready_at -> landed_at`,
plus two side clocks that are not stages: the landed-commit committer instant
and the row-id filed instant. A leg is priced only when both endpoints are
relayed; with one endpoint it is bounded; with neither it is censored.
SEEN agent-seconds (the `agent %d s` in the SEEN note) are a work-leg
breakdown, never a wall interval. Freezes: wave-18 evidence as of checker END
2026-12-11T05:30:33Z (wave window 2026-12-11T05:27:27Z-05:28:19Z, 18 lands in
52 s); 05:18 drain evidence as of 2026-12-11T05:20:11Z (window
2026-12-11T05:18:17Z-05:19:31Z, 20 lands in 74 s). Anything after those
freezes is out of scope and unclaimed.

## Evidence table 1 — git20 subject chain (row t_261211043036b78c08)

| Stage / leg | Instant (UTC) | Source | Duration (recomputed 2026-12-12) |
|---|---|---|---|
| filed (row-id clock, derived) | 2026-12-11T04:30:36Z | row id `t_261211043036b78c08`; `tests/test_fill12_cohort_completion_1210.py:131` | filed->LANDED 3442 s (57m22s) |
| mirror_at | not relayed numerically (order only: before SEEN) | `tests/test_own_postmirror_chain_1210.py:163` | mirror->SEEN censored (>= 0); filed->SEEN 1836 s is a different leg — never substitute it |
| seen_at (SEEN note) | 2026-12-11T05:01:12Z | brief-relayed, `tests/test_own_postmirror_chain_1210.py:53-54,164` | SEEN agent-seconds not relayed for git20 — cannot be placed in the cohort range (Table 2) |
| decisive ready_at (after FIX) | not relayed numerically (SEEN < READY < LANDED; FIX was pre-READY) | `tests/test_own_postmirror_chain_1210.py:165`; `tests/test_wave18_proof_sample_1210.py:129` | SEEN->READY and READY->LANDED censored, each bounded <= 1606 s |
| landed commit (committer clock) | 2026-12-11T05:24:30Z, `b611e8fd7d1d` | `tests/test_fill12_cohort_completion_1210.py:131` | filed->commit 3234 s; commit->hub LANDED 208 s |
| landed_at (hub note) | 2026-12-11T05:27:58Z, evid id not relayed for git20 | brief allocation git20; `tests/test_own_postmirror_chain_1210.py:166` | SEEN->LANDED 1606 s (26m46s); +31 s into the 52 s wave, 21 s before close |
| wave-18 window (context) | 2026-12-11T05:27:27Z-05:28:19Z, 18 lands | brief Intent via `tests/test_own_postmirror_chain_1210.py:167` | SEEN->wave-open 1575 s = 98.1% of SEEN->LANDED; wave rate 20.8 lands/min (derived) |

Attribution warning (inherited, load-bearing): one carrier attaches a READY
2026-12-11T03:52:49Z -> LANDED 2026-12-11T04:11:48Z pair to this same row id
(`tests/test_ready_after_fix_waits_1210.py:182`), but the id-decoded filing
04:30:36Z is after that LANDED instant. The predecessor keys that pair to
`t_26121102455236bde1` instead (`tests/test_own_postmirror_chain_1210.py:181-189`).
This study excludes the pair from git20's chain; seat names are reused,
row ids are not.

## Evidence table 2 — wave-18 fleet cohort (freeze 2026-12-11T05:30:33Z)

| Leg (separate clocks, never mixed) | n / coverage | Values (2026-12-11) | Median / mean / range (recomputed) | git20 placement |
|---|---|---|---|---|
| SEEN agent-seconds | n=5, 5/18 = 27.8% | git46 274 s (evid `aaacd3c21385`), git9 296 s (`2112788faa06`), git1 408 s (`c3b24d4e65de`), git31 626 s (`c69387c647de`), git33 628 s (`7cddfc8923ef`) | median 408 s, mean 446.4 s, range 354 s | not relayed — unplaceable, not zero |
| SEEN-note ts -> LANDED (wall) | n=3, 3/18 = 16.7% | git33 05:05:47Z->05:27:42Z = 1315 s; git31 05:05:40Z->05:27:38Z = 1318 s; git20 05:01:12Z->05:27:58Z = 1606 s | median 1318 s, mean 1413.0 s, range 291 s | maximum; +288 s over median, +288/+291 s over the twins |
| decisive READY -> LANDED (wall) | n=2, 2/18 = 11.1% | git2 READY 05:08:43Z->LANDED 05:27:52Z = 1149 s; git43 READY 05:19:00Z (after FIX 05:09:19Z)->LANDED 05:28:13Z = 553 s | median 851 s, mean 851.0 s, range 596 s | censored; wall bound <= 1606 s |
| SEEN->LANDED order check | n=5 (agent-s) / n=3 (note ts) | SEEN order git46 < git9 < git1 < git31 < git33; land order git31 < git33 < git1 < git9 < git46 | Spearman rho -0.90 (recomputed, d2 = 38) | earliest SEEN note ts of the n=3, yet landed after both twins (+20 s vs git31, +16 s vs git33) despite SEEN ts 268/275 s earlier |

Sources for Table 2: `tests/test_fastest_seen_to_land_1210.py:38-51` and
`tests/test_wave18_feeder_rows_1210.py:134-141,376-394` (all 2026-12-11,
brief-supplied hub instants labelled there).

## Evidence table 3 — secondary cohorts (same wave mechanics, other clocks)

05:18 drain (window 2026-12-11T05:18:17Z-05:19:31Z, 20 lands in 74 s =
16.2 lands/min derived; freeze 2026-12-11T05:20:11Z), from
`tests/test_own_ready_to_land_wait_1210.py:186-199`:

| Leg | n | Values | Median / mean / range (recomputed) |
|---|---|---|---|
| decisive READY -> LANDED exact | 3 | git26 854 s (READY r3 05:05:15Z->05:19:29Z, evid `a624103bb085`); git11 1029 s (SEEN+READY 05:01:14Z->05:18:23Z, `5a939735048a`); git18 7710 s (READY 03:10:21Z->05:18:51Z, `fbf731b4308d`) | median 1029 s, mean 3197.7 s, range 6856 s; git18 = 7.5x median (derived) |
| SEEN -> LANDED bound only | 3 | git17 <= 935 s; git19 <= 1005 s; git40 <= 11568 s | bounds, not points — no median claimed |

Fill12 cluster-A commit clock (cohort filed together 2026-12-11T04:30:36Z-
04:30:49Z, span 13 s), from `tests/test_fill12_cohort_completion_1210.py:131,137-138`:

| Seat | Row id | Filed -> commit | Commit committer instant | Commit -> hub LANDED |
|---|---|---|---|---|
| git20 (subject) | `t_261211043036b78c08` | 3234 s | 05:24:30Z (`b611e8f`) | 208 s (LANDED 05:27:58Z) |
| git44 | `t_261211043047ea501a` | 3258 s | 05:25:05Z (`03972a1`) | 142-194 s (LANDED inside wave window, bounded not pointed) |
| git46 | `t_261211043049eaec7d` | 3261 s | 05:25:10Z (`aaacd3c`) | 189 s (LANDED 05:28:19Z, evid `aaacd3c21385`) |

Commit span across cluster A is 40 s (05:24:30Z-05:25:10Z, derived) against a
filed span of 13 s — the cohort was filed and committed as a batch, then
landed inside one 52 s wave.

## Findings

F1. **The post-SEEN wait is wave wait, in git20 and in the cohort.** 1575 s of
git20's 1606 s SEEN->LANDED (98.1%) elapsed before wave-18 even opened. The
two exact wave-18 READY waits start 617 s apart (git2 05:08:43Z, git43
05:19:00Z) yet land 21 s apart (05:27:52Z, 05:28:13Z): a 617 s READY spread
compressed to 21 s at landing (derived). READY timestamp predicts wave
membership, not position inside the wave.

F2. **git20 is the wall-clock maximum of the note-to-land trio, and that says
nothing about its seat leg.** git20 1606 s vs twins git31/git33 1318/1315 s:
git20's SEEN note is the earliest (05:01:12Z, 268/275 s before the twins) but
its SEEN agent-seconds are not relayed, so it cannot be ranked in the 274-628 s
cohort range. Earliest note timestamp landed latest of the three.

F3. **Three clocks, three magnitudes — mixing them manufactures latencies.**
Cohort medians recomputed: SEEN agent-seconds 408 s (n=5) vs SEEN-note->LANDED
wall 1318 s (n=3, 3.2x the agent median, derived) vs cluster-A commit->hub
189-208 s (n=3 clocks). One carrier already mislabels git20's 1606 s wall
interval as a "SEEN duration" (`tests/test_wave18_feeder_rows_1210.py:141`
as flagged at `tests/test_own_postmirror_chain_1210.py:172-173`); quoted as an
agent leg it would falsely make git20 2.6x the cohort maximum (1606/628,
derived).

F4. **READY coverage, not seat speed, is the binding measurement limit.**
Exact decisive READY instants: 2/18 wave-18 rows (11.1%), 3/20 drain rows
(15.0%, derived denominator). Every READY->LANDED statement about wave-18 —
including git20's own censored leg — is a bound until notes publish the
decisive READY (post-FIX) timestamp.

F5. **The outlier shape repeats across waves.** Drain-20 exact READY waits
cluster at 854/1029 s with one 7710 s first-READY span (git18, 7.5x median);
wave-18's two exact waits are 553/1149 s. A long span ending in a wave is a
missed-pass/first-vs-decisive-READY artefact class, not evidence of a slow
seat — the decisive (last, post-FIX) READY clock is the one the lander sees
(git43: FIX 05:09:19Z -> READY 05:19:00Z = 581 s -> LANDED 553 s later).

## Sources (dated)

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | This row's brief + predecessor carrier text: git20 SEEN 2026-12-11T05:01:12Z, LANDED 05:27:58Z, mirror/READY censored, collision warning (`tests/test_own_postmirror_chain_1210.py:44-90,163-189`) | 2026-12-11 | tool (60d) | Table 1, F2, F4 |
| S2 | Fastest SEEN->LANDED carrier, git9: n=5 agent-seconds, n=3 note->land, rho -0.90, coverage 5/18 (`tests/test_fastest_seen_to_land_1210.py:36-51,153-155`) | 2026-12-11 | tool (60d) | Table 2, F2, F3 |
| S3 | Wave-18 feeder rows carrier, git1: git2 READY 05:08:43Z->1149 s, git43 FIX->READY->553 s, timed land order (`tests/test_wave18_feeder_rows_1210.py:132-144,390-394`) | 2026-12-11 | tool (60d) | Table 2, F1, F5 |
| S4 | Fill12 cohort completion carrier, git44: cluster-A filed/commit/lag clocks (`tests/test_fill12_cohort_completion_1210.py:126-148,323-328`) | 2026-12-11 | tool (60d) | Table 1, Table 3, F3 |
| S5 | Own READY-to-LANDED wait carrier, git18: 05:18 drain exact waits 854/1029/7710 s and SEEN bounds (`tests/test_own_ready_to_land_wait_1210.py:181-202`) | 2026-12-11 | tool (60d) | Table 3, F5 |
| S6 | Mirror-note cadence study, git29 (`studies/mirror-note-cadence-1210.md`): filing->mirror 625-627 s, censoring rule | 2026-12-11 | tool (60d) | Method, Table 1 |
| S7 | Ready-to-landed wait study, git48 (`studies/ready-to-landed-wait-1210.md`): 912 s anchor, wave-quantized wait | 2026-12-11 | tool (60d) | F1 context |
| S8 | Ready-to-landed latency study, git50 (`studies/ready-to-landed-latency-1210.md`): waits end in bursts, per-wave rates | 2026-12-10 | tool (60d) | F1 context |

Dated tally: S1-S8 = 8 dated sources, all within the 60-day tool class at the
study date 2026-12-12. Interval arithmetic above is proven math (any age) and
is excluded from this count.

## Ranked latency rules (first = do first)

1. **R1 — Beat the wave snapshot, then stop: decisive READY standing before
   the lander pass is the only post-SEEN latency a seat controls.** git20 spent
   98.1% of SEEN->LANDED waiting for a wave to open; git2/git43 READYs 617 s
   apart landed 21 s apart. After decisive READY, re-probes and re-pushes buy
   nothing inside the wave. Falsifier: a row whose decisive READY follows the
   pass snapshot yet lands in that same wave ahead of pre-pass READYs.
2. **R2 — Stamp five clocks at note time, second precision: mirror ts, SEEN
   note ts and SEEN agent-seconds as separate fields, decisive (post-FIX)
   READY ts, commit ts, LANDED ts + evid.** Cuts no minutes itself; it is what
   makes R1 verifiable next wave. Today exact READY coverage is 2/18 (wave-18)
   and git20's own mirror/READY/evid are unrelayed — measured, not assumed.
3. **R3 — Never order rows by SEEN agent-seconds or SEEN timestamp; report
   wave offset (+31 s for git20) and land position first.** n=5 Spearman
   rho -0.90 recomputed; the n=3 wall order inverts the SEEN-ts order.
4. **R4 — Keep the three clocks in separate columns forever: agent-seconds,
   wall note->land, commit->hub.** Medians 408 s / 1318 s / ~200 s; quoting
   git20's 1606 s wall as a SEEN duration already happened once in-tree (F3).
5. **R5 — Censored legs are bounds with n printed, never points or zeros; and
   the READY clock resets at the decisive post-FIX READY.** git43's first-READY
   age would misstate its wait; its decisive wait is 553 s after a 581 s
   FIX->READY leg. Print `n=2/18` beside every wave-18 READY rate.

**Winner: R1, executed first** — it governs the leg that actually contains
the minutes (1575 s of 1606 s for the subject row). R2 enables measuring R1
next wave; R3-R5 stop the misreadings R1's numbers invite.

## Risks and open questions

- git20's mirror_at, decisive ready_at, SEEN agent-seconds, and LANDED evid
  id are not relayed in any in-clone source found 2026-12-12; three of four
  post-mirror legs remain censored. A hub/board export with those four fields
  would price this chain exactly and test F1-F2 directly.
- Wave-18 hub instants are brief-supplied through sibling carriers, not
  board-note text in this clone (0 hits for `05:01:12` in `studies/` on
  2026-12-11 per the predecessor; the clocks now sit in `tests/` carriers).
  If a hub export contradicts a brief instant, medians over n=2/n=3 move first.
- n=2 and n=3 medians are descriptive cutoffs of small samples, not laws;
  the drain-20 git18 span (7710 s) shows how a first-READY clock inflates a
  cohort mean (3197.7 s) far above its median (1029 s).
- The `t_261211043036b78c08` attribution collision (Table 1 warning) is
  unresolved in the older carrier; this study follows the predecessor's
  row-id-decoding resolution and excludes that pair.

## FILES

studies/postmirror-chain-times-1210.md (new; the only file added by this row)

## CHECK output

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/postmirror-chain-times-1210.md`
  (>= 5 dated lines required) returned **39** dated lines (checker run,
  threshold met).
- Freshness: `python3 tools/study_freshness_check.py studies/postmirror-chain-times-1210.md`
  exited 0 (10 dated sources counted by the tool, reference = study date).
- Full suite: `python3 -m pytest -q` last line (checker run):
  `5060 passed, 4 skipped, 309 xfailed in 153.61s (0:02:33)`.
