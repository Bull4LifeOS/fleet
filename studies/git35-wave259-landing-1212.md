# git35 wave259 landing 1212: auditing my own fill23 row t_261213034232478df8 (the wave255 study) — filed 03:42:32Z (D), SEEN+READY 03:57:05Z (B, passes filing-decode), landed commit `1b0c9e2` 04:26:22Z (M), done 04:30:19Z (B); READY->LANDED 1757 s as a point (filed->READY 873 s + READY->landed 1757 s + landed->done 237 s = filed->done 2867 s), position 10 of 15 fill23 seats (10 of 25 overall) in both commit and flip order, and the wave259 relay census is 25 of 25 relayed READY seconds passing decode — but 1708 s of git35's 1757 s READY->landed is wait for the train to start, not queue position in it

Study date: 2026-12-13
Seat: git35 · Audited row: t_261213034232478df8 (SL-GOAL fill23 study row, cycle255
replacement; its payload is `studies/git35-wave255-landing-1212.md`) · This (fill25)
row: t_261213044737377d65
Slug: `git35-wave259-landing-1212.md` · File: `studies/git35-wave259-landing-1212.md`
Vehicle landed by the audited row: `studies/git35-wave255-landing-1212.md` (landed
commit `1b0c9e2cd49d1af0ac734ad2482cf0a6ded3307f`, 1 file +303 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git35-wave259-landing-1212.md` -> ABSENT before this row's first write;
`git log --all --oneline -- studies/git35-wave259-landing-1212.md` -> 0 lines;
`ls studies/*wave259*` -> no such file. No row landed this slug first, so nothing is
stood down and this file is written. The pre-existing harness `opencode.json`
modification in this worktree is left unstaged and uncommitted (only this studies
file is added; see FILES).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill25 brief (cycle259 replacements); the
  burst_lander swept READY rows with `done_at` 04:29:42Z-04:30:55Z (2026-12-13 UTC),
  zeroing the twenty-five allocated seats; leader probes 04:42:03Z and 04:44:14Z each
  OPEN=0; scoped landed >=1229 (cycle259). This worktree branch is
  `burst/t_261213044737377d65` at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`,
  committer 2026-12-13T04:44:37Z (tier M).
- Repo freeze (tier M): HEAD `aa0879d` (above); the audited landed commit `1b0c9e2` is
  an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T05:05:00Z (`date -u`, read this session before
  the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py` definitions).
**P** = quoted by a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `ls` exit 2;
`tools/study_freshness_check.py` is present), so this 5-part note ships inside the
row's only file, as in `studies/git35-wave255-landing-1212.md:41-45`.

- ASKS: audit my own just-landed fill23 row t_261213034232478df8 (brief: done
  04:30:19Z, SEEN+READY 03:57:05Z): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX-rounds, its place among the
  allocated wave259 seats, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers — test every relayed READY second against its row's filing.
- BEST: extend this seat's own audit chain (wave250 payload -> wave255 payload ->
  this file) and the tier/span method, instead of rebuilding them. What is new here:
  (a) the relayed READY second passes decode (again) and the census improves to
  25/25 — git32's predecessor-copy fault from wave255 is absent on its wave259 line;
  (b) the leg dominance inverts wave255: READY->landed (1757 s, 61.3%) now outweighs
  filed->READY (873 s, 30.4%), and 97.2% of READY->landed is wait for the landing
  train to start (1708 s), not position in it (49 s); (c) the 25 landed commits are
  one consecutive train (04:25:33Z-04:27:23Z, 110 s) with order preserved 25/25
  between commit and flip.
- DATA: (a) brief clocks (B): audited row done 04:30:19Z, SEEN+READY 03:57:05Z
  (no sha relayed on the git35 line; git12/git20/git47 lines relay builder shas);
  sweep window 04:29:42Z-04:30:55Z; probes 04:42:03Z/04:44:14Z OPEN=0; scoped
  landed >=1229 cycle259; (b) measured in this clone (M): landed commit
  `1b0c9e2cd49d` (parent `4bbdce56c048` git38, author == committer "B4L Fleet", both
  2026-12-12T23:26:22-05:00 = 2026-12-13T04:26:22Z, 1 file +303), blob
  `5ec2248c5942` at `1b0c9e2` == blob at HEAD (ancestor exit 0), exactly 1
  `--all --grep` hit for the row, relayed sibling builder shas absent as objects
  (`git cat-file -t` exit 128 x3); (c) code form: `burst/supervisor.py:102-106`
  `notes_of` drops `at`, `:36` `STALL_S`; `superleader/land_gate.py:110` `decide()`,
  `:137` FIX-after-READY hold.
- PLAN: (1) stand-down check (done first); (2) replay the audited commit and the
  24 sibling allocated commits (resolve, ancestor, parent chain, diff, blob
  equality, single-commit negative for FIX); (3) decode filing for this row and
  test its relayed READY second against it; (4) census all 25 wave259 allocation
  lines against their filings; (5) evidence table tiered cell by cell; (6) cohort
  table with train start, spans and lags; (7) sources; (8) ranked lessons;
  (9) CHECK, freshness, suite via the checker sub-agent; (10) commit only this file.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with the relay
  tested (own second passes, +873 s after filing; census 25/25 pass), cohort table
  (15 fill23 seats, span difference -21 s fill23 / -37 s overall), legs as points
  (filed->READY 873 s, READY->landed 1757 s split 1708 s pre-train + 49 s in-train,
  landed->done 237 s), FIX verdict bounded, dated sources >=5 inside thresholds,
  ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill23 row t_261213034232478df8 (the wave255 study payload) flipped done at
04:30:19Z in the cycle259 sweep that zeroed twenty-five seats. The brief also
relays a fused SEEN+READY second of 03:57:05Z for it. What does its note chain
prove, what is READY->LANDED, was it first-try or FIX rounds, where did it sit
among the allocated seats, and what should the fleet do first?

Answer in its own terms: the relayed READY second belongs to this row — 03:57:05Z
is 873 s after its decoded filing (03:42:32Z) and is not its predecessor's fused
second (03:11:37Z, wave255) — so READY->LANDED is a point, 1757 s, and the legs
split filed->READY 873 s (30.4%) / READY->landed 1757 s (61.3%) / landed->done
237 s (8.3%) of the 2867 s filed->done. Unlike wave255 (pre-READY dominant), the
landed leg dominates here, and almost all of it (1708 s, 97.2%) elapsed before the
train's first commit at 04:25:33Z: git35's own commit is only 49 s into the train.
Position is 10 of 15 fill23 seats (10 of 25 overall) in both commit and flip order;
the 228-249 s lag band is the -21 s span difference plus batch dwell. There is no
FIX round in evidence — one landed commit names the row. The census improved to
25/25 passing decode, but no generator gate enforces it in this clone.

## Evidence table — audited row t_261213034232478df8

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:42:32Z (row-id digits `261213034232`) | D | the row existed from that instant; the validity test every relayed second must pass | when git35 claimed it |
| E2 | Claim / pickup | no carrier in this clone: `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git35 allocation line | NIC | the seat claimed it between filing and the landed commit, by construction | the claim second; the claim/work split of filed->READY |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE | none relayed for git35 on this allocation line; the brief's 404-mirror wait-note names fill22b/fill7e seats generally, not a git35 second | B (absence) | no pre-landing failed attempt is relayed for this row | that no attempt failed unrelayed; any stall instant (`burst/supervisor.py:36` `STALL_S = 7*60` s is the door's form, never an instant here) |
| E4 | SEEN + READY at / sha | brief relays SEEN+READY 03:57:05Z — **accepted**: 873 s after E1 (D), and not the predecessor row's fused second 03:11:37Z (`studies/git35-wave255-landing-1212.md:119`, `:147-149`); no READY sha relayed on the git35 line (contrast git12/git20/git47 lines, which relay one); the payload's READY stanza defers the sha to the row note (wave255 payload, READY section) | B (at) + D + M (code form) | SEEN then READY are machine-written in that order on green, so a fused second is that code's normal shape; this row's own second passes the decode test | the READY sha; the SEEN pytest tail text (hub note seconds/text are not in this clone) |
| E5 | Builder commits | the wave255 payload's READY stanza defers the sha to the row note; that note is not in this clone; no builder tip for `burst/t_261213034232478df8` resolves here | P (form) + NIC (sha/bytes) | a builder commit existed before landing and was superseded by the landed commit; the deferral form quotes no dead sha | every pre-landing commit second or diff (branch copy gone) |
| E6 | Landed commit | `1b0c9e2cd49d1af0ac734ad2482cf0a6ded3307f`, parent `4bbdce56c048` (git38 wave255 [fill23]), author == committer "B4L Fleet", both 2026-12-12T23:26:22-05:00 = 2026-12-13T04:26:22Z, 1 file +303 -0 (`studies/git35-wave255-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head (lander-rewritten); the push second |
| E7 | LANDED note / done_at | landed commit `1b0c9e2`, at 04:30:19Z (brief) | B (+M for the landed commit) | the row left the seat at this instant; landed->done = 237 s | any hub note second beyond the relayed `done_at`; the sha the LANDED note quotes (brief quotes none; the only in-clone candidate carrying the file is `1b0c9e2`, E6) |
| E8 | Landed equivalence | blob `5ec2248c5942` at `1b0c9e2` == blob at HEAD for the wave255 file; ancestor exit 0 | M | the lander landed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-landing bytes (NIC, E5) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (`git log --all --grep=t_261213034232478df8` = 1 line); this brief relays no FIX for git35 | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:137`) | a hub FIX note with no git trace |
| E10 | Payload row-id spelling | wave255 payload header (line 6) spells this row `t_261213034232478df8`, matching the landed subject and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 873 s (30.4% of filed->done); READY->landed 1757 s (61.3%) = 1708 s READY->train-start (04:25:33Z) + 49 s in-train to its own commit; landed->done 237 s (8.3%); filed->landed 2630 s; READY->done 1994 s; filed->done 2867 s — all points, because E4 passes | D + M + B | every leg is a point; the pre-train wait, not in-train queue position, carries the landed leg | the split of filed->READY into claim/work |
| E12 | Refill leg (this fill25 row) | done 04:30:19Z -> probe 04:42:03Z (704 s, OPEN=0) -> probe 04:44:14Z (835 s after done, 131 s after probe 1) -> this row filed 2026-12-13T04:47:37Z (D) = 1098 s after done, 203 s after probe 2 | B + D | the fill25 wave (25 allocated seats) was filed 203 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Cohort — the 15 fill23 seats in wave259 (brief flips, git-measured commits)

Tier B `done_at` and SEEN+READY seconds from this brief's allocation lines; tier M
commit seconds and parent chain measured this run; tier D filings decoded this run.
The 15 fill23 landed commits form the first 15 positions of one consecutive
25-commit train (04:25:33Z-04:27:23Z): `c4d3a91` (git27) -> `bae3327` (git19) ->
`25ec8af` (git47) -> `38e1ddd` (git32) -> `9ba8085` (git12) -> `9bf31d6` (git20) ->
`1988898` (git46) -> `ad849b2` (git33) -> `4bbdce5` (git38) -> `1b0c9e2` (**git35**)
-> `9cc5394` (git40) -> `d2c9db8` (git15) -> `544e2e4` (git13) -> `834b6c4` (git45)
-> `6268c63` (git14), then the 10 fill22b/wave256 commits `fa3c44a` (git44) ->
`66df483` (git11) -> `bf40ec7` (git36) -> `050ff9d` (git18) -> `2b8bdf0` (git22) ->
`5b6183c` (git49) -> `e410888` (git41) -> `758ab55` (git21) -> `eb18fdc` (git31) ->
`d113644` (git39). No non-allocated commit interleaves the train (measured this run).

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub `done_at` (B) | Lag s | Filed (D) | SEEN+READY (B) | Filed->READY s | READY->landed s |
|---|---|---|---|---|---|---:|---|---|---:|---:|
| 1 | git27 | `t_261213034226c65250` | `c4d3a91` | 04:25:33 | 04:29:42 | 249 | 03:42:26 | 03:55:16 | 770 | 1817 |
| 2 | git19 | `t_26121303422396d9fa` | `bae3327` | 04:25:36 | 04:29:45 | 249 | 03:42:23 | 03:55:34 | 791 | 1802 |
| 3 | git47 | `t_26121303424232a7ee` | `25ec8af` | 04:25:39 | 04:29:48 | 249 | 03:42:42 | 03:55:39 | 777 | 1800 |
| 4 | git32 | `t_26121303422955e897` | `38e1ddd` | 04:25:45 | 04:29:52 | 247 | 03:42:29 | 03:55:51 | 802 | 1794 |
| 5 | git12 | `t_261213034212d6f402` | `9ba8085` | 04:25:53 | 04:30:00 | 247 | 03:42:12 | 03:56:04 | 832 | 1789 |
| 6 | git20 | `t_261213034224f58c3b` | `9bf31d6` | 04:26:01 | 04:30:07 | 246 | 03:42:24 | 03:56:19 | 835 | 1782 |
| 7 | git46 | `t_2612130342410a8577` | `1988898` | 04:26:05 | 04:30:11 | 246 | 03:42:41 | 03:56:28 | 827 | 1777 |
| 8 | git33 | `t_2612130342317024d2` | `ad849b2` | 04:26:14 | 04:30:14 | 240 | 03:42:31 | 03:56:32 | 841 | 1782 |
| 9 | git38 | `t_2612130342344027c1` | `4bbdce5` | 04:26:20 | 04:30:16 | 236 | 03:42:34 | 03:56:37 | 843 | 1783 |
| 10 | **git35 (this seat)** | `t_261213034232478df8` | `1b0c9e2` | 04:26:22 | 04:30:19 | 237 | 03:42:32 | 03:57:05 | 873 | 1757 |
| 11 | git40 | `t_2612130342360618f8` | `9cc5394` | 04:26:24 | 04:30:21 | 237 | 03:42:36 | 03:57:49 | 913 | 1715 |
| 12 | git15 | `t_2612130342182daab9` | `d2c9db8` | 04:26:27 | 04:30:23 | 236 | 03:42:18 | 03:59:46 | 1048 | 1601 |
| 13 | git13 | `t_261213034215d90125` | `544e2e4` | 04:26:31 | 04:30:25 | 234 | 03:42:15 | 04:01:01 | 1126 | 1530 |
| 14 | git45 | `t_261213034239e2e9e1` | `834b6c4` | 04:26:35 | 04:30:28 | 233 | 03:42:39 | 04:01:50 | 1151 | 1485 |
| 15 | git14 | `t_261213034216627b2f` | `6268c63` | 04:26:43 | 04:30:31 | 228 | 03:42:16 | 04:01:54 | 1178 | 1489 |

Derived cohort numbers (all stdlib `datetime`, computed this run): fill23 commit span
**70 s** (04:25:33Z-04:26:43Z), flip span **49 s** (04:29:42Z-04:30:31Z), span
difference **-21 s**, dwell (last fill23 commit -> first fill23 flip) **179 s**;
lags 228-249 s, band 21 s; order preservation 15/15. Overall 25-seat train: commit
span **110 s** (04:25:33Z-04:27:23Z), flip span **73 s** (04:29:42Z-04:30:55Z), span
difference **-37 s**, dwell (last commit -> first flip) **139 s**; lags 212-249 s
(wave256 tail: git39 212 s), band 37 s; order preservation 25/25. Filed->READY legs
(fill23) run 770-1178 s; READY->landed legs run 1485-1817 s and shrink as READY
moves later (READY spread 398 s compresses to a 70 s commit spread) — convergence
on the fixed train start, not per-seat speed. All 25 landed commits: author ==
committer, ancestors of HEAD (parent chain consecutive, measured this run).

### Wave259 relay census — all 25 allocation lines tested against filing (D)

Each allocation line's relayed SEEN+READY second (B) was compared with its row's
decoded filing (D), stdlib `datetime`, this run: **25 of 25 lines relay a second;
25 pass (second >= filing); 0 predate filing.** Passing filed->READY legs span
686-1178 s (git44 686 s, git14 1178 s). Contrast wave255, where 21 of 22 relayed
seconds passed and git32's line carried its predecessor's second (-1515 s,
`studies/git35-wave255-landing-1212.md:161-174`): on wave259 git32's line relays
03:55:51Z for a row filed 03:42:29Z (+802 s) — the fault is absent this wave. Three
lines (git12 `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075`) also relay a
READY sha; none of the three resolves as an object in this clone (`git cat-file -t`
exit 128, measured this run) and none equals its landed squash commit — they are
builder-tip shas superseded by landing, a different tier from the LANDED sha (E6).
The census test still ran by hand in this audit: no brief-generator gate for
"READY before filed" was found in this clone (searched `tools/` and `tests/`).

## Findings

**F1 — This row's relayed READY second passes decode; READY->LANDED is a genuine point.**
03:57:05Z follows filing (03:42:32Z) by 873 s and differs from the predecessor's
fused second (03:11:37Z) that wave255 accepted for its own row. The three legs are
therefore points: filed->READY 873 s, READY->landed 1757 s, landed->done 237 s
(sums to filed->done 2867 s, verified).

**F2 — Leg dominance inverts wave255: the landed leg now carries the row, and it is
pre-train wait.** Wave255's git35 row was filed->READY-dominant (2844 s of 4079 s,
69.7%); wave259's is READY->landed-dominant (1757 s of 2867 s, 61.3%) with
filed->READY only 873 s. Inside READY->landed, 1708 s (97.2%) precedes the train's
first commit (04:25:33Z) and only 49 s is in-train passage to git35's own commit.
Across fill23 the same convergence holds: READY seconds spread 398 s
(03:55:16Z-04:01:54Z) yet commits land within 70 s, so READY->landed (1485-1817 s)
mostly measures when the sweep ran, not how fast the seat was. Quoting
READY->landed as seat speed without the train-start split misattributes ~1700 s.

**F3 — One consecutive train, perfect order preservation, lag band = span difference.**
All 25 allocated commits are consecutive in time and parent chain (110 s), fill23
first then fill22b, with no interleaved non-allocated commit (contrast wave255's
interleaved 3-seat subset). Commit order equals flip order 25/25; fill23 span
70 s collapses to a 49 s flip span (-21 s), overall 110 s to 73 s (-37 s), and the
lag bands equal those differences exactly (228-249 s fill23, 212-249 s overall).
git35's position 10 (lag 237 s) is its place in that arithmetic, by the wave255
tail+dwell+flush form: 21 s tail (its commit -> last fill23 commit 04:26:43Z) +
179 s dwell (last commit -> first flip 04:29:42Z) + 37 s flush (first flip ->
its flip 04:30:19Z) = 237 s, verified.

**F4 — The relay habit reached 25/25 this wave, but remains a habit, not a gate.**
Wave250 measured own-row seconds absent or predecessor copies; wave255 measured
21/22 with git32 still carrying its predecessor's second; wave259 measures 25/25
with git32 fixed (+802 s on its own row). Two-wave improvement by hand is exactly
the state S07 warns about: without a red check on "READY before filed" in the
generator, the next generator change can regress silently and every downstream
READY->landed point built on a false second is wrong by the same amount.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence, and builder shas
are not landed shas.** Exactly one landed commit names this row (E9/E6), and this
brief names no FIX for git35. The three relayed READY shas on sibling lines
(git12/git20/git47) resolve to no object in this clone and match no landed commit:
they name builder tips the lander rewrote. Any audit that checks a relayed READY
sha against the landed squash sha will false-fail those three rows; the tiers must
stay distinct.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **G** = moves goal (passing/gain,
C6/C14), not more evidence; **M** = measurable next wave; **D** = decidable from
records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02).
Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Lock the decode test into the brief generator as a gate: a relayed SEEN+READY second must be >= its row's decoded filing and keyed by exact row id, else the line relays `n/p` and the leg is reported as a bracket.** Wave259 proves the habit can reach 25/25 (wave255: 21/22, git32 -1515 s); without the gate that is luck, not property. One decode compare per line (`tests/test_fill23_claim_to_land_1210.py` definitions); red on a predecessor-copy line, green on all 25 wave259 lines. The S07-shaped fix for a fault measured, then hand-fixed, across two waves. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Split READY->landed at train start before quoting it: report READY->train-start (wait for the sweep) and in-train passage separately.** git35: 1708 s + 49 s = 1757 s; fill23 READY spread 398 s compresses to a 70 s commit span. A pooled READY->landed ranks seats by sweep timing, not speed. | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Quote span difference, dwell and order preservation before any cohort latency comparison: wave259 span difference -37 s overall (-21 s fill23), dwell 139 s overall (179 s fill23), lags 212-249 s; state the train is consecutive when it is.** | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Report the three legs separately with their shares: filed->READY 873 s (30.4%) / READY->landed 1757 s (61.3%) / landed->done 237 s (8.3%) here; never pool into one "sweep wait", and never compare a pre-READY-dominant row (wave255 git35) with a landed-dominant row (wave259 git35) as if the pooling were the same quantity.** | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" — never bare "first-try"; keep relayed builder READY shas (NIC here, exit 128 x3) distinct from landed squash shas (`1b0c9e2`).** | 4 | 4 | 5 | 4 | 4 | **21** |

**Winner: rule 1 (24/25, tied with rule 2 on points, ahead because rule 1 is the
check that makes every other leg in every future wave trustworthy) — DO THIS FIRST:
decode-validate every relayed READY second in the generator.** Rule 2 is the honest
arithmetic once the seconds are trusted (1708 s pre-train + 49 s in-train here).
Rule 1 wins the tie because wave259 shows the voluntary habit reaching 25/25 and
still shipping with no gate: a red check on "READY before filed" is the only form
that survives a generator change. Rules 3-4 keep the arithmetic and the leg split
visible; rule 5 stops "first-try" overstating a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill25 brief (row t_261213044737377d65, cycle259): 25 allocations with done seconds (git35 2026-12-13T04:30:19Z) and SEEN+READY seconds (git35 03:57:05Z, git12 03:56:04Z sha `1fc2c0d5987f`, git20 03:56:19Z sha `bebf41659158`, git47 03:55:39Z sha `44840c12a075`), sweep window 04:29:42Z-04:30:55Z, probes 04:42:03Z/04:44:14Z OPEN=0, scoped landed >=1229 (cycle259) | 2026-12-13 | tool (60d) | E3/E4/E7/E9/E12; cohort flips; census; F1, F4 |
| S2 | git replay this session at HEAD `aa0879d`: landed commit `1b0c9e2cd49d` (git35, parent `4bbdce5`, committer 2026-12-13T04:26:22Z, 1 file +303), blob `5ec2248c5942` == HEAD blob, ancestor of HEAD, exactly 1 `--all --grep` hit for the row; 25-commit train `c4d3a91` 04:25:33Z -> `d113644` 04:27:23Z consecutive; relayed builder shas `1fc2c0d5987f`/`bebf41659158`/`44840c12a075` absent as objects (exit 128) | 2026-12-13 | tool (60d) | E6/E8/E9; cohort commits; F3, F5 |
| S3 | the audited row's own landed payload — `studies/git35-wave255-landing-1212.md` (landed commit `1b0c9e2`, 2026-12-13T04:26:22Z; its Study date line 3 is 2026-12-13): predecessor SEEN+READY 03:11:37Z accepted at lines 100-110/119, relay census 21/22 with git32's -1515 s at lines 161-174, header line 6 and READY stanza row spelling and sha deferral | 2026-12-13 | method (2y) | E4/E5/E10; F1, F4, F5 |
| S4 | predecessor audit chain referenced by S3 — `studies/git35-wave250-landing-1212.md` (Study date 2026-12-13): the 01:27:22Z second and 0/4 relay census this seat's chain distinguishes from | 2026-12-13 | method (2y) | E4; F1, F4 |
| S5 | sibling-seat predecessor audit — `studies/git11-wave256-landing-1212.md` (Study date 2026-12-13): wave256/fill22b half of the wave259 train (10 commits 04:26:52Z-04:27:23Z, flips 04:30:33Z-04:30:55Z) and the READY->done split form reused here | 2026-12-13 | method (2y) | cohort; F3 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `STALL_S = 7*60` `:36`, `notes_of` drops `at` `:102-106`, SEEN/READY `hub.note` pair on green | 2026-12-12 | tool (60d) | E2/E3/E4; F2 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110` `decide()` (last touch `2bc5454`, 2026-12-09): FIX after newest READY holds (`:137`) | 2026-12-09 | tool (60d) | E9; F5 |
| S8 | method: row-id filing decode — `tests/test_fill23_claim_to_land_1210.py` definitions (first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10; file last touch `ba08c52`, 2026-12-11); this row's, the cohort's and all 25 census filings decoded with it | 2026-12-11 | method (2y) | E1/E11/E12; census; F1, F4 |
| S9 | method: nearest-wave form and relay census — `studies/git35-wave255-landing-1212.md` lines 161-174 (S3 above): the 21/22 measurement and tail+dwell+flush form this wave extends to 25/25 and a consecutive train | 2026-12-13 | method (2y) | F3, F4; ranking |
| S10 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |

Dated tally: S1-S10 = 10 dated sources (proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number
above rests on an invented timestamp. Proven math: every duration, share, span,
lag, train-start split and the 25/25 census (stdlib `datetime` subtraction and
decode compares, computed this run).

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave259-landing-1212.md` -> measured below on the committed file (see READY).
- Freshness: `python3 tools/study_freshness_check.py studies/git35-wave259-landing-1212.md` -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one markdown file and changes no code, no test and no module).
- Replay proofs: `git log --all --grep=t_261213034232478df8 --oneline` (1 line); `git rev-parse 1b0c9e2:studies/git35-wave255-landing-1212.md` == `git rev-parse HEAD:studies/git35-wave255-landing-1212.md`; parent chain `c4d3a91` -> ... -> `1b0c9e2` -> ... -> `d113644` (25 consecutive commits).

## CHECK output (measured this run by the checker sub-agent, exit 0 each)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-wave259-landing-1212.md
24
# >=5 dated sources verified (10 sources S1-S10 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git35-wave259-landing-1212.md
studies/git35-wave259-landing-1212.md: dated=24 oldest=2026-12-09 reference=2026-12-13
# exit 0; passes: 24 dated occurrences (60-day tool threshold), oldest 2026-12-09
$ git log --all --grep=t_261213034232478df8 --oneline
1b0c9e2 SL-GOAL study git35-wave255-landing-1212 [fill23] (burst agent git35, row t_261213034232478df8)
# exactly one commit names the subject row -> first-try bounded negative (E9, F5)
$ git rev-parse 1b0c9e2:studies/git35-wave255-landing-1212.md ; git rev-parse HEAD:studies/git35-wave255-landing-1212.md
5ec2248c5942d833554f288d8e82a826702f8a50
5ec2248c5942d833554f288d8e82a826702f8a50
# PASS-EQUIV: landed blob == HEAD blob (E8)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 183.62s (0:03:03)
# suite green (checker sub-agent run on the final file, exit 0); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213044737377d65`; sha to be recorded on the row note after the
commit that adds this file alone (one file added; pre-existing `opencode.json` harness
edit left unstaged and uncommitted). CHECK/freshness/suite outputs go on the row note
with the READY, per Done-when 3. Subject landed commit
`1b0c9e2cd49d1af0ac734ad2482cf0a6ded3307f` (git-measured, ancestor of HEAD,
blob-equal `5ec2248c5942`).

## FILES

- studies/git35-wave259-landing-1212.md (new; the only file this row adds).
