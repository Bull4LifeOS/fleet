# git49 wave259 landing: audited row t_261213035731573867 filed 03:57:31Z -> worktree 04:02:11Z -> builder commit n/p in this clone -> SEEN+READY 04:10:52Z -> squash `5b6183c` 04:27:11Z -> done 04:30:45Z — READY->done 1193 s (hub-clock point), 881 s wait-for-batch + 98 s to own squash + 214 s flush, position 21 of 25 squashes in a 110 s batch (25 allocated, 0 extras), lag band 249 s -> 212 s (spread 37 s) draining to a 212-214 s plateau

Study date: 2026-12-13
Seat: git49 · Audited row: `t_261213035731573867` (SL-GOAL fill22b study row,
cycle256 replacements; its payload is `studies/git49-wave256-landing-1212.md`,
landed by squash `5b6183cabcf2f5d238950c898cc92e11c99cd989`) · This (fill25)
row: `t_26121304475351c890` · Slug: `git49-wave259-landing-1212` · File:
`studies/git49-wave259-landing-1212.md` · FILES: this one file (new — the only
path this row changes).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured `git status --porcelain` -> ` M opencode.json`, present before
this row's first edit). It is not row work, is left untouched, and is not staged
or committed by this row — the same in-tree precedent this seat recorded for its
last cut (`studies/git49-wave256-landing-1212.md:11-15`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run: `ls tools/` holds only `study_freshness_check.py` and
`tools/test_study_door.py` is absent — the same absence the predecessor cut
recorded (`studies/git49-wave256-landing-1212.md:19-25`). Per that precedent the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of seat git49's own just-landed row
  `t_261213035731573867` (fill22b; payload `studies/git49-wave256-landing-1212.md`):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line
  -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency (point if the
  brief relays the READY second, else a bound), first-try vs FIX rounds, its
  place in the 04:29-04:30Z sweep wave (25 seats zeroed; leader probes
  04:42:03Z + 04:44:14Z identical OPEN=0), then >= 5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + note timestamps; state freeze
  times; never invent numbers. Done-when: stand-down measured; evidence table +
  LANDED sha; one file only in `git status`; READY note with branch/sha + CHECK
  output.
- **BEST:** extend, do not rebuild. The audited row IS this seat's immediate
  predecessor cut `studies/git49-wave256-landing-1212.md`: its tiered evidence
  table, freeze-time block, wave-lag table, scored ranked lessons and CHECK
  conventions are reused, with the comparability/cost/measurability criteria
  carried verbatim so wave-over-wave numbers stay like-for-like. What is new
  here: (1) the READY-tip leg wave256 closed by git is OPEN again this cycle —
  the brief relays no sha for this seat (it relays sha12 for only 3 of 25
  seats), no remote ref names the audited row in this clone, and even the 3
  relayed sha12s resolve to no commit object here, so builder==squash blob
  equality degrades from wave256's three-way to a two-way (squash == HEAD);
  (2) the git window replay is the clean allocated-only chain wave256 was not:
  exactly 25 lander squashes span 04:25:33Z-04:27:23Z (110 s, largest gap 9 s,
  0 interleaved extras), where wave256 measured 24 squashes for 22 seats with
  2 extras and a 68 s hole; (3) READY->done is bimodal by READY cohort —
  fill23 (15 seats, READY 03:55:16Z-04:01:54Z) median 2022 s vs fill22b
  (10 seats, READY 04:08:54Z-04:11:32Z) median 1194 s into the same batch, so
  the pooled mean 1657.8 s is a cohort mixture, not a lane speed; (4) the lag
  band at depth 25 is narrow again (249 s -> 212 s, spread 37 s, near-monotone
  with two +1 s micro-bumps) — wave256's 233 s spread was a first-post head
  effect (422 s), not a depth law.
- **DATA:** measured 2026-12-13 in this clone before this edit, at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` (committer
  2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z). Git: landing squash
  `5b6183c` (author == committer = landing bot, 2026-12-12T23:27:11-05:00 =
  2026-12-13T04:27:11Z; 1 file `studies/git49-wave256-landing-1212.md` +435;
  blob `2e864ff4` == blob at HEAD; `5b6183c` ancestor of HEAD exit 0; parent
  `2b8bdf0` = git22's squash, in-wave). `git log --all --grep` on the row id
  = exactly 1 hit (the squash; no builder commit and no remote ref naming the
  row in this clone — `origin/burst/*` holds 139 refs, none for this row);
  the 04:25:33Z-04:27:23Z replay = exactly 25 lander squashes (25 allocated +
  0 extras). Brief relays (B): SEEN+READY 04:10:52Z; done 04:30:45Z; wave
  done_at span 04:29:42Z-04:30:55Z (25 seats); leader probes 04:42:03Z +
  04:44:14Z identical OPEN=0; scoped landed >= 1229 cycle259. Code read:
  `burst/supervisor.py:102,474,537-538`; `tests/test_fill23_claim_to_land_1210.py:147`.
- **PLAN:** (1) stand-down probe before the first body line (below); (2) evidence
  table E1-E12 with a provenance tier per cell and n/p named, never filled;
  (3) derived intervals from the two clocks, flagged, split by cohort;
  (4) the 25-seat wave table (M squash clock joined to B done_at, lag per seat,
  squash order, cohort per seat, remainder batch named and excluded);
  (5) findings F1-F6; (6) sources S1-S9 with age classes; (7) scored ranked
  lessons; (8) checker sub-agent runs the brief CHECK, the freshness tool and
  the full suite; (9) commit this one file only (never `opencode.json`) and
  carry branch/sha + CHECK output on the READY/RESULT line.
- **DONE-10/10:** this file exists on the branch and no other path changes; the
  stand-down probe is measured and stated at its instant; the evidence table
  carries the audited row id, the LANDED squash `5b6183c` and a tier per cell
  with claim/BURST-404/BRIEF-MIRROR instants and the READY sha published as n/p
  (regression vs wave256 named, not papered over); READY->LANDED ships as the
  1193 s hub-clock point decomposed 881 + 98 + 214 with cross-clock legs
  flagged and the cohort split beside the pooled number; first-try is a weaker
  bounded negative (1 commit names the row, no FIX relayed, builder tip
  invisible here); the wave table carries all 25 allocated seats, the lag band
  and its plateau shape, and the post-freeze remainder batch excluded by name;
  >= 5 dated sources (9 carried) inside their age classes; the ranked conclusion
  has a scored winner and a first action; the brief CHECK count is recorded
  verbatim (>= 5) with the freshness exit and the suite's last line.

## Stand-down (Done-when 0, measured 2026-12-13T05:04:53Z, before the first body line)

`test -e studies/git49-wave259-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git49-wave259-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave259` -> 0. No row landed this slug first, so nothing
is stood down and this file is written. (Other seats' wave259 studies may land
while this row works; this probe is stated at its instant and is not re-measured
later.)

## Question

Seat git49's row `t_261213035731573867` — the fill22b payload
`studies/git49-wave256-landing-1212.md` — was flipped done on the hub at
2026-12-13T04:30:45Z inside the burst lander's 04:29-04:30Z sweep wave (25
allocated seats, done_at 04:29:42Z-04:30:55Z). What was its note chain, how long
was READY->LANDED, was it first-try, and what does this wave — the fifth deep
wave in this seat's series, measured against wave256's depth-22 band and its
busy 24-squash window — say about the lander and about how READY->LANDED must
be reported when two READY cohorts share one batch?

Answer the two clocks force. The landing is on `main`, an ancestor of HEAD,
blob-identical at HEAD (F1) — but the builder commit that sealed wave256's
three-way identity is absent from this clone, so the READY sha is n/p here (F2).
READY->done is the point **1193 s** — the brief relays the READY second
(04:10:52Z) as well as `done_at`, so both ends are hub-clock; its decomposition
881 s wait-for-batch-start + 98 s to its own squash + 214 s squash->done crosses
clocks only in the middle leg and is flagged, never pooled (F3). Pooled across
the wave, READY->done is bimodal: fill23 median 2022 s vs fill22b median
1194 s into the same 04:25:33Z batch start, and this row's 1193 s sits 1 s under
its own cohort median — the pooled mean 1657.8 s describes no seat (F4). At
depth 25, the squash->done lag band is 212-249 s (spread 37 s, mean 230.5,
median 234): a near-monotone drain into a 212-214 s plateau with two +1 s
micro-bumps — depth did not widen the band; wave256's width was its 422 s first
lag, a first-post effect (F5). The refill this row belongs to was filed on two
identical OPEN=0 probes taken 04:42:03Z + 04:44:14Z, during a separate remainder
sweep that this study's repo freeze already contains and therefore names and
excludes (F6).

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill25 brief `t_26121304475351c890` — the
  twenty-five-seat allocation for the 04:29-04:30Z sweep wave, this seat's
  SEEN+READY 04:10:52Z and done 04:30:45Z, wave span 04:29:42Z-04:30:55Z, leader
  probes 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z identical (OPEN=0 for each
  of the twenty-five seats), scoped landed >= 1229 cycle259, and the common-audit
  ask. The brief relays a READY sha12 for 3 of 25 seats only (git12
  `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075`); none for this seat.
  At this freeze the READY remainder (git23,24,25,26,28,30,34,43,48 + git37
  SEEN) is still pending.
- Repo freeze (tier M): this worktree HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f`, committer
  2026-12-12T23:44:37-05:00 (= 2026-12-13T04:44:37Z); the audited row's squash
  `5b6183c` is an ancestor of HEAD. By this freeze the brief-freeze remainder
  has already swept (10 squashes, 04:40:41Z-04:44:37Z) — it is named in F6 and
  excluded from every wave259 statistic below.
- Wall-clock freeze (tier M): 2026-12-13T05:04:53Z (`date -u`, read this session
  before the first edit to this file). Note the slug's `1212`: every squash in
  this wave is stamped 2026-12-12 evening at `-05:00` (= 2026-12-13T04:25Z-
  04:27Z); the hub `done_at` seconds are 2026-12-13 UTC. Clocks are converted
  once here.
- Audited row's own clocks: filed 2026-12-13T03:57:31Z (tier D); worktree created
  2026-12-13T04:02:11Z (tier P via its landed payload,
  `studies/git49-wave256-landing-1212.md:147-149`, reflog epoch 1797134531);
  builder commit n/p in this clone (tier n/p, E9); SEEN+READY 04:10:52Z (tier B);
  squash 04:27:11Z (tier M); LANDED/done 04:30:45Z (tier B).
- This row's own clocks: filed 2026-12-13T04:47:53Z (tier D, row-id digits
  `261213044753`); worktree created 2026-12-13T05:03:32Z (tier R, reflog epoch
  1797138212, measured this session); probes 04:42:03Z + 04:44:14Z (tier B).

## Provenance key

**M** = git-measured this session (`show`/`log`/`rev-parse`/`merge-base`/blob ids/
`diff`/`for-each-ref`). **R** = reflog-measured (folded under M, named where it
is the only source of an instant). **B** = brief-relayed hub clock (no live board
read is claimed; `.superleader/` is absent in this clone). **D** = row-id decode
(first 12 digits YYMMDDHHMMSS UTC; method validated
`tests/test_fill23_claim_to_land_1210.py:147`). **P** = quoted by a landed payload
itself. **n/p** = not published: searched for, absent, never interpolated.

## Evidence table — audited row t_261213035731573867 (2026-12-13, UTC)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:57:31Z (row-id digits `261213035731`) | D | the row existed from that instant | when git49 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE notes | instants n/p; template measured: BURST-404 `the brief ... is not readable by this seat (HTTP %s); the row waits ...` (`burst/supervisor.py:474`) | M + n/p | the wait carrier exists and is machine-written; no 404 is relayed for this row in the brief | any of these notes' instants, or that a 404 happened at all |
| E3 | Worktree / branch created | 2026-12-13T04:02:11Z — 280 s after filing (pickup queue), quoted by its own landed payload (`studies/git49-wave256-landing-1212.md:147-149`) | P | dispatch cost for this row | re-live this run: the instant is the payload's reflog quote, and no local or remote ref naming the row survives in this clone (E11) |
| E4 | SEEN note | instant n/p (relayed only fused with READY, 04:10:52Z); template `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`), posted before READY on green | M + n/p | the chain's test carrier exists with pytest tail, agent seconds and model | this row's pytest tail, agent seconds and model — hub-side, and `notes_of` drops the event `at` (`:102`) |
| E5 | READY note | 2026-12-13T04:10:52Z; the brief relays no sha for this seat — it relays sha12 for 3 of 25 seats (git12 `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075`), and none of those 3 resolves to a commit object in this clone (`rev-parse --verify` exit 128); no remote ref names this row (E11); template `READY <branch> <sha12>` (`:538`) | B + M (absence) | the READY second the lander was handed, and that the sha leg is unrecoverable here — a regression vs wave256, whose audited row's remote ref resolved to its builder commit | the hub note's sha12, the builder tip, or that the relayed sha12s of the other 3 seats name commits reachable from this clone |
| E6 | Landed squash | `5b6183cabcf2f5d238950c898cc92e11c99cd989`, author == committer = landing bot, 2026-12-12T23:27:11-05:00 = 04:27:11Z; 1 file `studies/git49-wave256-landing-1212.md` +435; parent `2b8bdf0` (git22's fill22b squash, in-wave, position 20) | M | the row's payload, identity, single file and the lander's own squash clock | the builder's pre-squash branch shape: no builder commit is in this clone (E7/E9) |
| E7 | Squash equivalence | blob `5b6183c:studies/git49-wave256-landing-1212.md` == blob at HEAD (`2e864ff4`); `5b6183c` ancestor of HEAD exit 0; builder-commit blob: n/p (no builder commit in clone, E5) | M + n/p | the landed bytes survived byte-for-byte from squash to HEAD (04:44:37Z) and nothing was lost after landing | that the squash preserved the builder tip byte-for-byte — wave256 sealed this three-way (builder == squash == HEAD); here only two legs exist |
| E8 | LANDED note / done | sha `5b6183c` (E6), at 2026-12-13T04:30:45Z | B (+M sha) | the row left the seat at this instant; 21st of 25 allocated `done_at` values (04:29:42Z-04:30:55Z), 21st squash too — both clocks agree on position for all 25 seats | any hub note second beyond the relayed `done_at` |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (the squash); exactly that 1 touches the payload; no builder commit and no remote ref naming the row in this clone; this brief relays no FIX for it | M + B | a bounded negative for a lead FIX round that left a note or a new commit in git | that the seat needed no fix round before READY: a builder-side fix whose tip never reached this clone would be invisible (weaker than wave256's 2-commit bound) |
| E10 | Batch position | 21st of 25 allocated squashes (04:25:33Z-04:27:23Z); the window replay holds exactly the 25 allocated squashes — 0 extras, largest inter-squash gap 9 s (twice: git33->git38 is 6 s; the cohort seam git14->git44 is 9 s and git27's batch-start follows a 493 s hush after the 04:17:20Z Feed commit, outside the batch) | M + B | the allocated wave landed as one clean allocated-only chain, still in slice order on both clocks, fill23 cohort (positions 1-15) then fill22b cohort (16-25) | lander intent per gap: a gap is cadence or pause, not seat effort |
| E11 | Absences measured this run | READY sha relayed for this seat: none (E5); relayed sha12s resolving in clone: 0 of 3; remote ref naming the row: absent (`rev-parse origin/burst/t_261213035731573867` exit 128; `origin/burst/*` = 139 refs, local `refs/heads` holds only this row's own branch); `burst_out/` absent; `.superleader/` absent | M | the READY tip survives only as the hub note and the squash in this clone; the git legs beyond the squash are unrecoverable here | the branch tip's bytes before the lander's rewrite beyond the payload blob at HEAD (E7) |
| E12 | Refill leg (this row) | probes 04:42:03Z + 04:44:14Z (B) -> filed 04:47:53Z (D) -> worktree 05:03:32Z (R): probe2->filed 219 s, filed->worktree 939 s | B + D + R | the fill25 wave was filed on the zero-seat probes (taken during the separate remainder sweep, F6) and this row's own queue time is measured | the trigger of the probes' OPEN=0 reading |

Note-chain summary: filed 03:57:31Z (E1) -> claim attempt <= 04:02:11Z (instant
n/p, E2) -> [BURST-404 / BRIEF-MIRROR / AGENT-PULSE: n/p, none relayed] -> worktree
04:02:11Z (E3) -> payload written, builder commit instant + sha n/p in this clone
(E5/E9) -> SEEN (n/p, E4) + READY 04:10:52Z, sha n/p (E5) -> squash `5b6183c`
04:27:11Z (E6) -> LANDED/done 04:30:45Z (E8). The hub legs (claim, mirror, SEEN
post) are board-side and absent from this clone; the git legs are complete from
the squash onward. Cross-clock legs are flagged where used. Unlike wave256, this
cycle's git legs close NO leg the relay leaves open: the READY tip sha is neither
relayed for this seat nor recoverable from a remote ref, and the 3 sha12s the
brief does relay resolve to nothing here — the relay-shape lesson returns,
sharper (ranked rule 3).

## Derived intervals (arithmetic on the dated clocks above; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of age | Tier |
|---|---|---:|---:|---|
| pickup: filed -> worktree created | 03:57:31Z -> 04:02:11Z | **280** (4m40s) | 14.0% | D + P |
| work: worktree -> READY | 04:02:11Z -> 04:10:52Z | **521** (8m41s) | 26.1% | P + B |
| READY -> batch start (first allocated squash) | 04:10:52Z -> 04:25:33Z | **881** | 44.2% | B -> M (cross-clock) |
| batch start -> own squash | 04:25:33Z -> 04:27:11Z | **98** | 4.9% | M -> M |
| READY -> squash | 04:10:52Z -> 04:27:11Z | **979** | 49.1% | B -> M (cross-clock) |
| squash -> done | 04:27:11Z -> 04:30:45Z | **214** | 10.7% | M -> B (cross-clock) |
| READY -> done (point) | 04:10:52Z -> 04:30:45Z | **1193** (19m53s) | 59.8% | B -> B (hub clock) |
| total: filed -> done | 03:57:31Z -> 04:30:45Z | **1994** (33m14s) | 100% | D + B |

READY->LANDED (E5/E8): the brief relays both seconds on the hub clock, so the
point 1193 s stands without a bound. Its decomposition 881 + 98 + 214 = 1193 s
is stated with the batch-start leg cross-clock by construction — the squash
seconds are the lander's `-05:00` git stamps — and is never pooled as a third
clock. Inside the work leg, no builder-commit second exists in this clone (E9),
so the wave256 split (commit at 540 s, READY tail 114 s) cannot be repeated;
521 s is the whole worktree->READY leg, checker/fix/commit tail included.
Cohort context (derived below): fill22b READY->done spans 1163-1299 s (mean
1212.7, median 1194) and this row's 1193 s is joint 4th smallest of its 10
seats, 1 s under its cohort median — a median seat of its cohort, while the
pooled-wave median 1764 s describes neither cohort. No claim/BURST-404 second
exists to bound the pickup leg from below; 280 s is the whole
filed->worktree leg, wait included.

## Wave table — the 25 allocated seats: brief `done_at` (B) joined to the git squash clock (M), squash order

| Pos | Seat | Cohort | Squash | Squash UTC | `done_at` (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---:|---:|
| 1 | git27 | fill23 | `c4d3a916` | 04:25:33Z | 04:29:42Z | 249 | 2066 |
| 2 | git19 | fill23 | `bae33271` | 04:25:36Z | 04:29:45Z | 249 | 2051 |
| 3 | git47 | fill23 | `25ec8af0` | 04:25:39Z | 04:29:48Z | 249 | 2049 |
| 4 | git32 | fill23 | `38e1ddd1` | 04:25:45Z | 04:29:52Z | 247 | 2041 |
| 5 | git12 | fill23 | `9ba8085b` | 04:25:53Z | 04:30:00Z | 247 | 2036 |
| 6 | git20 | fill23 | `9bf31d6e` | 04:26:01Z | 04:30:07Z | 246 | 2028 |
| 7 | git46 | fill23 | `19888981` | 04:26:05Z | 04:30:11Z | 246 | 2023 |
| 8 | git33 | fill23 | `ad849b2c` | 04:26:14Z | 04:30:14Z | 240 | 2022 |
| 9 | git38 | fill23 | `4bbdce56` | 04:26:20Z | 04:30:16Z | 236 | 2019 |
| 10 | git35 | fill23 | `1b0c9e2c` | 04:26:22Z | 04:30:19Z | 237 | 1994 |
| 11 | git40 | fill23 | `9cc53946` | 04:26:24Z | 04:30:21Z | 237 | 1952 |
| 12 | git15 | fill23 | `d2c9db86` | 04:26:27Z | 04:30:23Z | 236 | 1837 |
| 13 | git13 | fill23 | `544e2e41` | 04:26:31Z | 04:30:25Z | 234 | 1764 |
| 14 | git45 | fill23 | `834b6c4f` | 04:26:35Z | 04:30:28Z | 233 | 1718 |
| 15 | git14 | fill23 | `6268c63e` | 04:26:43Z | 04:30:31Z | 228 | 1717 |
| 16 | git44 | fill22b | `fa3c44ac` | 04:26:52Z | 04:30:33Z | 221 | 1299 |
| 17 | git11 | fill22b | `66df4831` | 04:26:56Z | 04:30:35Z | 219 | 1262 |
| 18 | git36 | fill22b | `bf40ec7a` | 04:27:02Z | 04:30:38Z | 216 | 1260 |
| 19 | git18 | fill22b | `050ff9d4` | 04:27:06Z | 04:30:40Z | 214 | 1226 |
| 20 | git22 | fill22b | `2b8bdf02` | 04:27:09Z | 04:30:42Z | 213 | 1193 |
| 21 | **git49** | **fill22b** | **`5b6183ca`** | **04:27:11Z** | **04:30:45Z** | **214** | **1193** |
| 22 | git41 | fill22b | `e4108885` | 04:27:13Z | 04:30:47Z | 214 | 1195 |
| 23 | git21 | fill22b | `758ab552` | 04:27:16Z | 04:30:49Z | 213 | 1169 |
| 24 | git31 | fill22b | `eb18fdcac` | 04:27:18Z | 04:30:51Z | 213 | 1167 |
| 25 | git39 | fill22b | `d1136446` | 04:27:23Z | 04:30:55Z | 212 | 1163 |

Derived batch paragraph (all arithmetic on B+M instants above; the remainder
sweep of F6 is excluded): squash span 04:25:33Z-04:27:23Z = 110 s for 25
squashes (mean gap 4.6 s, largest gap 9 s, at the cohort seam git14->git44);
`done_at` span 04:29:42Z-04:30:55Z = 73 s; squash order == `done_at` order for
all 25 seats (both clocks monotone together). Lag band (squash->done): min 212,
max 249, spread 37, mean 230.5, median 234 — a drain 249 -> 228 over the fill23
cohort, then 221 -> 212 over fill22b, with exactly two +1 s micro-bumps
(git38 236 -> git35 237; git22 213 -> git49 214) and a closing plateau of
212-214 s over the last eight seats. READY->done pooled: min 1163, max 2066,
mean 1657.8, median 1764 — but split by cohort it is two tight bands that do not
overlap: fill23 (15 seats, READY 03:55:16Z-04:01:54Z) 1717-2066 s, mean 1954.5,
median 2022; fill22b (10 seats, READY 04:08:54Z-04:11:32Z) 1163-1299 s, mean
1212.7, median 1194. The cohort seam is exact arithmetic, not impression: the
READY gap across the seam is 420 s (git14 READY 04:01:54Z -> git44 READY
04:08:54Z), the `done_at` gap across the seam is 2 s (04:30:31Z -> 04:30:33Z),
and the READY->done drop across the seam is 418 s (1717 -> 1299) — 420 - 2 = 418.
Earlier READY into a common batch start waits longer, second for second.

## Findings

**F1 — Identity holds two-way; the third leg is gone.** The squash
`5b6183cabcf2f5d238950c898cc92e11c99cd989` is an ancestor of HEAD, adds exactly
the payload file (+435), and its blob `2e864ff4` is still the blob at HEAD
(E6/E7). What wave251 and wave256 sealed three-way (builder commit blob ==
squash blob == HEAD blob, diff 0) cannot be sealed here: no builder commit for
the audited row exists in this clone (E5/E9/E11). The row's landing is proven;
the builder tip that the lander rewrote is not reachable from this clone.

**F2 — First-try is a weaker bounded negative, and the sha leg regressed.**
Exactly one commit in `--all` names the row (the squash), exactly one touches
the payload, and the brief relays no FIX (E9) — so no FIX round that left git
or hub evidence in this clone's view happened. But wave256's bound rested on
2 commits (builder + squash) with the builder recovered from a remote ref;
here the builder tip is invisible, so a pre-READY fix round on the seat would
leave no trace this study can see. The relay shape also regressed: the brief
relays a READY sha12 for 3 of 25 seats (git12, git20, git47) and none of the
three resolves to a commit object in this clone (E5). A sha12 that resolves to
nothing and a sha omitted for 22 seats are the same defect at two strengths.

**F3 — READY->LANDED 1193 s decomposes 881 + 98 + 214; the seat leg is again
the smallest measured leg.** READY->batch-start 881 s (44.2% of the row's
1994 s age) + batch->own-squash 98 s (4.9%) + squash->done flush 214 s (10.7%)
(E8, derived table). Queue legs (pickup 280 s + READY->batch 881 s = 1161 s,
58.2% of age) dominate; the work leg is 521 s (26.1%) and, unlike wave256,
cannot be split at the builder commit because that instant is n/p here (E9).
On the hub clock the row waited 1193 s for a 98 s slice of lander attention —
the queue is the latency, again.

**F4 — Pooled READY->done is a cohort mixture; split, it is two tight bands.**
fill23 median 2022 s (mean 1954.5, 1717-2066) vs fill22b median 1194 s (mean
1212.7, 1163-1299), non-overlapping, with the seam identity 420 - 2 = 418
(wave table). Two cohorts READY 7-15 min apart shared one batch start
(04:25:33Z); the earlier cohort's extra queue time passes through to
READY->done second-for-second. This row's 1193 s is 1 s under its cohort
median — unremarkable inside fill22b, 571 s under the pooled median 1764 s,
which is why the pooled number must never be quoted alone: it ranks git49
"faster" than every fill23 seat for the accidental reason that its cohort
READYed later. Wave251/wave256 waves each carried one dominant READY cohort,
so their pooled READY->done numbers were like-for-like by luck of filing
shape, not by reporting discipline.

**F5 — The lag band narrowed at greater depth; width is a head effect, not a
depth law.** Depth 25: band 212-249 s, spread 37 s, near-monotone with two
+1 s bumps and a 212-214 s closing plateau (wave table). Depth 22 wave251:
spread 41 s (213 -> 172). Depth 22 wave256: spread 233 s (422 -> 189) — the
wide band was one anomalous first lag (422 s vs a ~193 s plateau), i.e. the
first-squash->first-post flush gap, not 22 seats clogging anything. Wave259
confirms: first lag 249 s, plateau ~213 s, head excess ~36 s. A lander that
squashes 25 rows in 110 s (mean gap 4.6 s) is not width-limited by depth; the
flush after the first post is the only measured head term.

**F6 — Clean allocated-only batch this wave; the remainder swept between
freezes and is excluded, not pooled.** The 04:25:33Z-04:27:23Z replay holds
exactly the 25 allocated squashes, 0 extras, largest gap 9 s (E10) — against
wave256's 24-for-22 with a 68 s hole. Separately, the brief-freeze remainder
(git23,24,25,26,28,30,34,43,48 + git37 SEEN) swept at 04:40:41Z-04:44:37Z
(10 squashes, measured in this clone at the repo freeze) — after the wave259
`done_at` span and overlapping this row's refill probes (04:42:03Z +
04:44:14Z, E12). Those 10 are wave256-payload landings of the previous filing,
not wave259 seats; pooling them would corrupt both waves' spans. Exclusion by
freeze, with the instants named, is the only honest handling — and it is what
the brief freeze (pending) vs repo freeze (landed) timestamps jointly require.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill25 brief `t_26121304475351c890`: 25-seat allocation (READY seconds + done_at + cohort tag per seat), wave span 04:29:42Z-04:30:55Z, probes 04:42:03Z + 04:44:14Z OPEN=0, remainder pending, landed >= 1229 cycle259 | 2026-12-13 | data (0d) | E2,E5,E8,E12; wave table B clock; freeze B |
| S2 | Landing squash `5b6183cabcf2f5d238950c898cc92e11c99cd989` (`show`/`stat`/blob/parent/`merge-base` this run): 1 file +435, committer 2026-12-12T23:27:11-05:00 = 2026-12-13T04:27:11Z | 2026-12-13 | data (0d) | E6,E7,E8; batch start |
| S3 | Window replay this run (`git log --all` 04:25:33Z-04:27:23Z = 25 study squashes, 0 extras; 04:40:41Z-04:44:37Z = 10 remainder squashes) + HEAD `aa0879d1` 2026-12-13T04:44:37Z | 2026-12-13 | data (0d) | E10,E11; wave table M clock; F6 |
| S4 | Audited row's landed payload `studies/git49-wave256-landing-1212.md` (blob `2e864ff4` at squash and HEAD; its freeze quotes this row's worktree 04:02:11Z at `:147-149`) | 2026-12-13 | data (0d) | E3; audited-row clocks |
| S5 | Predecessor-predecessor study `studies/git49-wave251-landing-1212.md` (squash `42f104433bbac14b5b6b7c3bc8abc15080b40a67`, 2026-12-13T03:45:20Z) via S4's series | 2026-12-13 | data (0d) | F5 wave251 band 213->172 s comparison |
| S6 | `burst/supervisor.py:102,474,537-538` (last commit 2026-12-12T13:03:39-05:00): `notes_of` drops event `at`; BURST-404 wait note; SEEN and READY templates | 2026-12-12 | method (1d, 2y class) | E2,E4,E5 templates |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11T00:41:34-05:00): row-id filing decode, validated 2026-12-10 | 2026-12-11 | method (2d, 2y class) | E1,E12 tier D |
| S8 | `tools/study_freshness_check.py` (last commit 2026-12-10T14:27:49-05:00) | 2026-12-10 | tool (3d, 60d class) | CHECK freshness run |
| S9 | Absence + refill measurements this run (`for-each-ref`, `rev-parse` exit 128 x4, `ls -d burst_out .superleader` absent, reflog epochs 1797134531 quoted by S4 / 1797138212 measured, wall freeze 2026-12-13T05:04:53Z) | 2026-12-13 | data (0d) | E5,E9,E11,E12 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference. Proven arithmetic (interval
subtractions, cohort means/medians, the 420 - 2 = 418 seam identity, lag-band
statistics) is flagged in place and excluded from the tally. No instant above
is invented: every second is M, R, B, D or P tier as labelled, and n/p cells
are named, never interpolated.

## Ranked fleet lessons (scored; winner first = do first)

Criteria (carried verbatim from wave256 for like-for-like scoring):
comparability 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Lesson | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 | **Report READY->LANDED per READY cohort/batch, never pooled across cohorts sharing one lander batch — relay the batch-start squash second in every fill brief. (WINNER)** Measured: fill23 median 2022 s vs fill22b median 1194 s into the same 04:25:33Z batch start, seam identity 420 - 2 = 418 (F4, wave table). | 5 | 5 | 5 | **5.00** |
| 2 | **Judge a lander wave's lag band by head excess (first lag minus plateau), not by spread or depth.** Measured: depth 25 spread 37 s (249 -> 212) vs depth 22 wave256 spread 233 s driven by one 422 s first lag (F5). | 4 | 5 | 5 | 4.60 |
| 3 | **Relay a resolvable READY sha for every seat (full builder sha, verified against the clone), or keep the builder ref.** Measured: 22 of 25 seats relay none; the 3 relayed sha12s resolve to no commit here; audited row's builder tip is unreachable and blob equality degraded three-way -> two-way (E5/E7/E11, F1/F2). | 4 | 4 | 5 | 4.30 |
| 4 | **When a READY remainder sweeps between brief freeze and repo freeze, name it as its own batch with its instants — never pool it into the wave it followed.** Measured: 10 squashes 04:40:41Z-04:44:37Z excluded from all wave259 statistics here (F6, S3). | 5 | 3 | 4 | 4.10 |
| 5 | **REJECTED: pool all seats' READY->done into one mean/median and rank seats or cohorts by it.** Measured: the pooled mean 1657.8 s / median 1764 s describe neither cohort and would rank every fill23 seat ~800 s "slower" for READYing minutes earlier into the same batch (F4). (REJECTED) | 1 | 5 | 1 | 2.20 |

**Winner: rule 1 (5.00).** DO THIS FIRST: in the next fill brief, relay per-seat
cohort + batch-start (first squash second) beside SEEN+READY and `done_at`, and
publish READY->done split at the largest READY gap in the wave (here the 420 s
seam) — pool only inside a cohort. Cost is one extra field the lander already
knows; it removes the one number in this wave that currently misranks seats by
construction.

## Risks / what would refute this study

- If the audited row's builder commit surfaces later (a remote ref fetched after
  this repo freeze), E5/E9 become `n/p` -> measured and the F2 bound strengthens
  or breaks: a builder timestamp after 04:10:52Z would refute the READY second,
  and a second builder commit would refute first-try. The 1193 s hub point and
  the cohort split (F3/F4) stand either way — they use no gitbuilder leg.
- If a relayed `done_at` or SEEN+READY second in the brief is mis-copied, the
  affected seat's lag and READY->done shift by the error. The perfect
  squash-order == `done_at`-order agreement across all 25 seats cross-validates
  the relay's ordinals, not its seconds; a uniform shift would move every lag
  together and leave the spread (37 s) and cohort bands intact.
- The fused SEEN+READY relay publishes one second for two notes (E4). If the
  lander acted on a READY posted after the fused second, every READY->done leg
  here is an upper bound by that fused gap; cohort means shift together and the
  418 s seam identity (a difference of differences) is unaffected.
- Cross-clock legs (881 s, 979 s, 214 s) trust the squashes' `-05:00` committer
  stamps. A skewed lander clock would move batch legs together; the hub-clock
  point (1193 s) and both cohort bands are clock-pure and stand.
- Stand-down loser: if another row lands `studies/git49-wave259-landing-1212.md`
  after this row's probe (2026-12-13T05:04:53Z) but before this branch lands,
  this file loses by Done-when 0 and the seat's study is the other row's — this
  study's wave numbers remain quotable, its slug does not survive.

## CHECK (measured 2026-12-13 by the checker sub-agent, this run)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave259-landing-1212.md`
  -> **37** (>= 5 required), exit 0. (Checker measured 34 before this section
  was filled; recount after filling: 37.)
- Freshness `python3 tools/study_freshness_check.py --today 2026-12-13 studies/git49-wave259-landing-1212.md`
  -> exit 0: `studies/git49-wave259-landing-1212.md: dated=19 oldest=2026-12-10 reference=2026-12-13`.
- Full suite `python3 -m pytest -q` -> exit 0:
  `5093 passed, 4 skipped, 312 xfailed in 268.12s (0:04:28)`.
- `git status --porcelain` -> only this studies file added (plus the pre-existing
  unstaged `opencode.json` harness edit in the Scope note, not staged by this row).
