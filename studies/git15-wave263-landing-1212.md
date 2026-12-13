# git15 wave263 landing audit: subject squash `c255ac3` 2026-12-13T05:26:26Z -> done 05:35:09Z (523 s), but the brief-stated READY 03:59:46Z predates the subject's filing decode 04:47:20Z by 2854 s and equals its predecessor row's READY — the stated 5723 s READY->done span (5200+523, arithmetic exact) is not this row's landing latency, and 16 of the 22 cohort rows carry the same impossible stated READY

Slug: `studies/git15-wave263-landing-1212.md` · Study date: 2026-12-13 · Seat: git15
This row: `t_261213054408b71c13` (SL-GOAL fill22c, cycle263 replacements;
filed 2026-12-13T05:44:08Z by row-id decode). Subject row:
`t_261213044720171f78` (SL-GOAL fill25, cycle259 replacements; filed
2026-12-13T04:47:20Z by row-id decode), which delivered
`studies/git15-wave259-landing-1212.md` and landed as squash
`c255ac3d8e14de1f18cfe6ff417ccb8b7f02d6e8` (committer
`2026-12-13T00:26:26-05:00` = 2026-12-13T05:26:26Z), 1 file, 326 insertions.

Date: 2026-12-13
Thresholds applied: tool/model/API sources dated after 2026-10-14 (60 days
before the study date); method sources after 2024-12-13 (2 years); proven
math flagged any age and not counted in the dated tally.

FILES: `studies/git15-wave263-landing-1212.md` (new; the only file this row
adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (at row start `git status --porcelain` showed
` M opencode.json`), the same precedent as
`studies/git15-wave259-landing-1212.md:20-27`. It is not row work and no
commit of this row touches it; this row's commits add the study file by
explicit path. A temporary `GATES.md` ledger written at row start is
deleted before the first commit, so the committed diff lists exactly one
path, this file.

## Freeze times (stated once, never pooled)

- **Hub/brief freeze (tier B):** subject brief-stated SEEN+READY `03:59:46Z`,
  done `05:35:09Z`; the burst sweep's 22 allocated rows done
  `05:34:45Z`-`05:37:33Z`; leader probes `05:38:20Z` + `05:41:04Z`
  (OPEN=0 each, identical zero-set); scoped landed >=1264 (cycle263). The
  brief states times of day; the date 2026-12-13 is confirmed by the git
  committer dates (tier M) and bounded by this row's 05:44:08Z filing decode.
- **Git freeze (tier M):** HEAD at row start
  `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`, committer
  `2026-12-13T00:46:54-05:00` = 2026-12-13T05:46:54Z. The subject squash
  `c255ac3` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0).
- **Wall-clock freeze (tier M):** first `date -u` this session
  2026-12-13T05:49:41Z; every git measurement below was taken at or after
  that freeze on this worktree.

## Stand-down (Done-when 0), measured before the first edit

`test -e studies/git15-wave263-landing-1212.md` exited 1 (absent) and the
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the slug exited 2
(red, no such file) before this row's first write; glob for `*wave263*`
under `studies/` returned 0 files. No sibling row has landed this slug
first, so this row writes. Stand-down is per-file: the other twenty-one
wave263 studies are separate slugs, not stand-down triggers for git15.

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** Audit the just-landed seat row's note chain (claim / BURST-404
  -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at) with timestamps; READY->LANDED latency; first-try
  or FIX-rounds; >=5 dated sources; ranked fleet conclusion (first = do
  first). Never invent a number the brief or the clone does not state.
- **BEST:** Decompose the stated span READY->squash + squash->done, then
  test the stated READY second against the row's own filing decode and
  the same seat's predecessor READY — a negative filed->READY span refutes
  the second as this row's own, however exact the arithmetic — and bound
  the subject's true READY between its artifact-internal measurement
  instant and the squash.
- **DATA:** (B) fill22c brief allocation lines for all 22 rows (stated
  READY/done seconds, probe seconds, scoped landed); (M) git
  log/show/cat-file/merge-base on this worktree (squash second, chain
  neighbours, blob equality, READY-sha resolution); (D) row-id filing
  decodes; (NIC) hub-side claim/mirror/pulse instants and hub FIX ledger —
  no board artefact exists in this clone.
- **PLAN:** (1) stand-down check; (2) evidence table with per-leg clock
  tiers and NIC bounds; (3) cohort table of all 22 rows with latencies and
  filed->READY signs computed by script (python3, datetime) this session;
  (4) ranked options scored on stated criteria with sums checked;
  (5) dated sources inside the 60-day tool window.
- **DONE-10/10:** (done-when 0) stand-down measured, file absent;
  (done-when 1) evidence table with LANDED sha, >=5 dated sources,
  ranked conclusion; (done-when 2) committed diff = this one file only;
  (done-when 3) READY line with branch + first-commit sha and CHECK
  outputs recorded below. Freshness checker and full pytest green.

## Question

For the git15 row the 05:34-05:37Z sweep marked done, is the brief-stated
READY second this row's own, how much of its stated READY->done span was
sweep wait versus a flip lag, was it first-try on the evidence in this
clone, and which fleet lesson should be taken first?

## Evidence boundary (tiers, never pooled)

- **B (brief/hub-stated, 2026-12-13):** the 22 done seconds, the 22 stated
  SEEN+READY seconds, the two OPEN=0 probe seconds, scoped landed >=1264.
  The brief states a READY sha for no row in this cohort.
- **M (measured in this clone this session):** subject squash `c255ac3`
  (committer second, parent, stat, blob), chain neighbours, ancestor-of-
  HEAD, READY-sha resolution, single-commit file history.
- **D (decode):** filing seconds from the row ids (subject
  `t_261213044720171f78` -> 2026-12-13T04:47:20Z; this row
  `t_261213054408b71c13` -> 2026-12-13T05:44:08Z).
- **NIC (not in clone):** the subject row's claim instant, BURST-404
  instant, BRIEF-MIRROR instant, AGENT-PULSE instant, hub FIX ledger,
  hub LANDED-note text, and the lander pass's start second. Every NIC leg
  is bounded between its neighbouring stated instants, never pointed.

## Evidence table (subject row `t_261213044720171f78`)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Filed (row-id decode) | 2026-12-13T04:47:20Z | — | D; `studies/git15-wave259-landing-1212.md:4-5` |
| E2 | Claim | NIC; bounded (E1, E7) | unknown, in [0, 2346] s from E1 | B-negative: no board artefact in clone |
| E3 | BURST-404: brief unreadable on the 404 mirror | NIC; bounded (E1, E7); not stated for this row in this brief | unknown, in [0, 2346] s from E1 | B-negative |
| E4 | BRIEF-MIRROR: brief arrives through the mirror | NIC; bounded (E1, E7) | — | B-negative; mirror mechanism only, no instant claimed |
| E5 | AGENT-PULSE: row flips to `todo` | NIC; bounded (E2, true READY) | — | B-negative |
| E6 | SEEN + READY: artifact-internal READY line `9dd3a0afe6b1705a524b68b9b89d1acbcb408b4f` (`studies/git15-wave259-landing-1212.md:320`) does not resolve in this clone (`git cat-file -t` exit 128, M). Brief-stated READY 03:59:46Z is refuted as this row's own: it precedes E1 by 2854 s and equals this seat's predecessor row READY (`studies/git15-wave259-landing-1212.md:1,141`). True READY instant NIC, bounded below by the subject study's own wall-clock freeze 05:04:24Z (`:44-46`, its measurements precede its READY) and above by E7 | stated 2026-12-13T03:59:46Z; true in [05:04:24Z, 05:26:26Z] | stated: -2854 s from E1; true READY->E7 in [0, 1322] s | B (this brief, git15 allocation) + M (sha non-resolution, neighbours) + D (E1) |
| E7 | LANDED: squash `c255ac3d8e14de1f18cfe6ff417ccb8b7f02d6e8`, 1 file, 326 insertions, parent `1adf4f9` (git16 wave257 squash, 05:26:21Z); successor `82e44d6` git12 wave259 squash 05:26:38Z (M) | 2026-12-13T05:26:26Z | 5 s after predecessor squash, 12 s before successor squash | M: `git show c255ac3` (committer `2026-12-13T00:26:26-05:00` converted) |
| E8 | Row done at the hub (the LANDED note's at-second) | 2026-12-13T05:35:09Z | 523 s after E7 | B (this brief) |
| E9 | Leader probes OPEN=0, identical zero-set, twice | 2026-12-13T05:38:20Z and 05:41:04Z | 191 s and 355 s after E8 | B (this brief, Intent) |
| E10 | Landed blob equals HEAD blob; `git log --follow` for the subject study file lists exactly one commit (`c255ac3`) | measured 2026-12-13T05:49:41Z+ | blob `2b78ecbc...` both sides | M: `git rev-parse`, `git log --follow` |

Decomposition check (zero residual, by construction on stated clocks):
stated READY->done 5723 s = stated READY->squash 5200 s + squash->done
523 s (5200 + 523 = 5723). But the stated READY leg is semantically
invalid (E6): filed->stated-READY = -2854 s. The subject's true spans are
bounds, not points: filed->done 2869 s (04:47:20Z -> 05:35:09Z), true
READY->squash in [0, 1322] s, filed->squash 2346 s. Squash->done (523 s,
9.1% of the stated span) is the only subject leg measured on two
independent clocks (M squash, B done) that agree in ordering.

## Cohort table (all 22 sweep rows, brief seconds tier B; latencies and filed decodes computed this session)

| Seat | Group | Filed (D) | Stated SEEN+READY (B) | Done (B) | Stated READY->done | Verdict |
|---|---|---|---|---|---|---|
| git11 | fill25 | 04:47:12Z | 05:10:31Z | 05:34:45Z | 24m14s (1454 s) | filed->READY +1399 s, admissible |
| git12 | fill23 | 04:47:14Z | 03:56:04Z | 05:35:14Z | 99m10s (5950 s) | filed->READY -3070 s, impossible |
| git13 | fill25 | 04:47:16Z | 04:01:01Z | 05:36:36Z | 95m35s (5735 s) | filed->READY -2775 s, impossible |
| git14 | fill25 | 04:47:17Z | 04:01:54Z | 05:36:24Z | 94m30s (5670 s) | filed->READY -2723 s, impossible |
| **git15 (subject)** | **fill25** | **04:47:20Z** | **03:59:46Z** | **05:35:09Z** | **95m23s (5723 s)** | **filed->READY -2854 s, impossible; stated second = predecessor's READY** |
| git16 | fill7e | 04:10:18Z | 05:10:58Z | 05:35:02Z | 24m04s (1444 s) | filed->READY +3640 s, admissible |
| git17 | fill7e | 04:10:20Z | 05:11:56Z | 05:35:32Z | 23m36s (1416 s) | filed->READY +3696 s, admissible |
| git19 | fill25 | 04:47:24Z | 03:55:34Z | 05:37:11Z | 101m37s (6097 s) | filed->READY -3110 s, impossible |
| git20 | fill23 | 04:47:25Z | 03:56:19Z | 05:35:19Z | 99m00s (5940 s) | filed->READY -3066 s, impossible |
| git22 | fill25 | 04:47:28Z | 04:10:49Z | 05:35:38Z | 84m49s (5089 s) | filed->READY -2199 s, impossible |
| git23 | fill10b | 04:54:54Z | 05:11:51Z | 05:35:24Z | 23m33s (1413 s) | filed->READY +1017 s, admissible |
| git24 | fill10b | 04:54:56Z | 04:14:44Z | 05:37:33Z | 82m49s (4969 s) | filed->READY -2412 s, impossible |
| git25 | fill10b | 04:54:57Z | 04:13:28Z | 05:37:00Z | 83m32s (5012 s) | filed->READY -2489 s, impossible |
| git26 | fill10b | 04:54:59Z | 04:15:49Z | 05:36:43Z | 80m54s (4854 s) | filed->READY -2350 s, impossible |
| git27 | fill25 | 04:47:30Z | 03:55:16Z | 05:37:17Z | 102m01s (6121 s) | filed->READY -3134 s, impossible |
| git28 | fill10b | 04:55:01Z | 04:12:50Z | 05:36:52Z | 84m02s (5042 s) | filed->READY -2531 s, impossible |
| git29 | fill7e | 04:10:22Z | 05:10:47Z | 05:34:56Z | 24m09s (1449 s) | filed->READY +3625 s, admissible |
| git30 | fill10b | 04:55:02Z | 04:12:25Z | 05:37:22Z | 84m57s (5097 s) | filed->READY -2557 s, impossible |
| git32 | fill23 | 04:47:33Z | 03:55:51Z | 05:35:44Z | 99m53s (5993 s) | filed->READY -3102 s, impossible |
| git33 | fill23 | 04:47:35Z | 03:56:32Z | 05:37:29Z | 100m57s (6057 s) | filed->READY -3063 s, impossible |
| git35 | fill23 | 04:47:37Z | 03:57:05Z | 05:36:14Z | 99m09s (5949 s) | filed->READY -3032 s, impossible |
| git42 | fill7e | 04:10:23Z | 05:12:49Z | 05:36:19Z | 23m30s (1410 s) | filed->READY +3746 s, admissible |

Cohort arithmetic (computed this session, python3 datetime, tiers B+D):
stated READY seconds span 4653 s (03:55:16Z-05:12:49Z); done seconds span
168 s (05:34:45Z-05:37:33Z) — a 27.7x compression. The 6 admissible rows
(git11, git16, git17, git23, git29, git42) have stated READY->done
1410-1454 s (range 44 s). The 16 impossible rows have 4854-6121 s, every
one with filed->stated-READY in [-3134, -2199] s. The two bands are
disjoint (gap 3400 s): the band measures which rows carry a stale
seat-level READY second, not landing speed. For the subject the refutation
is direct, not inferred: the stated second is verbatim its predecessor
row's READY (`studies/git15-wave259-landing-1212.md:1,141`, where
03:59:46Z was that earlier row's own admissible READY).

## Findings

- **F1. The stated READY->done decomposition is exact arithmetic on a
  wrong-row second.** 5723 = 5200 + 523 has zero residual, yet the
  03:59:46Z leg precedes the subject's filing by 2854 s and is its
  predecessor's READY (E6). Exactness of a sum does not validate its
  inputs; the only trustworthy subject latency legs are squash->done
  (523 s, M+B) and the bounded true READY->squash in [0, 1322] s.
- **F2. `done_at` is again a batch flip, not per-row work.** 22 stated
  READYs spread over 4653 s collapse into 168 s of dones. Any per-row
  landing speed read off `done_at` mostly re-measures sweep phase.
- **F3. The subject's in-pass position is seconds; its flip lag is
  523 s.** Neighbouring squashes sit 5 s before and 12 s after the
  subject squash (M, E7). The 523 s squash->done lag is 9.1% of the
  stated span — the misattribution term if `done_at` is quoted as the
  landing second (wave259 F1 found the same term at 236 s;
  `studies/git15-wave259-landing-1212.md:176-180`).
- **F4. The cohort is bimodal by construction, not by speed.** 6 rows at
  1410-1454 s and 16 impossible rows at 4854-6121 s, same 168 s done
  window (cohort table). The split correlates with the stated second's
  admissibility against the filing decode, which a per-row READY lookup
  keyed by row id (not seat) would eliminate at the source.
- **F5. The true pre-READY span is bounded, its interior NIC.** Filed->
  squash is 2346 s; the subject study's own wall-clock freeze (05:04:24Z,
  wave259 `:44-46`) precedes its READY, so true READY->squash lies in
  [0, 1322] s. Claim/BURST-404/mirror/pulse interiors are bounded jointly
  by [04:47:20Z, 05:26:26Z]; no leg inside is pointed.
- **F6. First-try on every in-clone measure; hub FIX rounds are NIC.**
  The subject study file has exactly one commit in its history (E10),
  the landed blob equals the HEAD blob (E10), and the subject study's
  own check block records a single green pytest run
  (`studies/git15-wave259-landing-1212.md:309`). No FIX round is visible
  in the clone. Against that: the builder READY sha `9dd3a0af...` does
  not resolve here (E6, exit 128), and the hub FIX ledger is not in this
  clone, so "no FIX round" is not claimed for the hub side.

## Ranked conclusion (first = do first)

Criteria, scored 1-5 as labelled judgement (5 best): **EVID** =
decisiveness of this wave's evidence for the option; **REUSE** = fleet-
wide reuse across seats/waves; **COST** = cheapness to adopt (5 =
cheapest); **CHECK** = how directly the outcome can be re-measured.

| # | Option | EVID | REUSE | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| A | **Key the allocation READY lookup by row id, not seat, and reject any stated READY that precedes the row's filing decode (regenerate the line before the brief ships).** | 5 | 5 | 4 | 5 | **19** |
| B | Report latency as READY->squash with the squash sha + committer second on the LANDED note, `done` kept as a separate field (wave259 option A, still unadopted in this brief's stated seconds). | 5 | 5 | 5 | 4 | **19** |
| C | Record filed->READY with NIC-marked interiors on every refill row, so the pre-READY leg stops being invisible in landing audits. | 4 | 4 | 5 | 4 | **17** |

Arithmetic: A 5+5+4+5=19; B 5+5+5+4=19; C 4+4+5+4=17. Tie A/B on total;
**A first** on the tie-break that matters here: F4 shows 16 of 22 stated
READYs are wrong-row seconds, which corrupts every downstream latency
including option B's READY->squash — B cannot be computed correctly until
A keys the READY by row. B removes the 523 s flip-lag misattribution (F3)
with a note-format change and follows immediately after.

### Winner recipe (A, then B; C when the refill row is next filed)

1. Allocation lines carry the READY second of the exact row id landed,
   fetched by row id; a seat-history READY is never substituted.
2. Brief generation asserts stated READY >= filing decode for every
   allocation line; a violation blocks the brief, it does not ship.
3. The LANDED note writes `LANDED <squash sha> <committer second>` and
   latency is reported READY->squash, with squash->done quoted alongside.

### First executable step

Next refill brief generation: add the READY>=filed assertion over its
allocation lines and re-run this cohort's 22 lines — the 16 impossible
rows must drop to 0 before any latency from that brief is quoted.

### Measurable check

**Red:** any allocation line whose stated READY precedes its row-id
filing decode (16 of 22 in this wave), or a LANDED note without a squash
sha + committer second. **Green:** 0 impossible lines on recomputation,
and READY->squash recomputed from the two stated seconds matches the
quoted value exactly.

## Sources (8 dated tool sources; all after 2026-10-14)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22c brief — intent, probes, all 22 allocation lines (stated READY/done seconds) | 2026-12-13 | row `t_261213054408b71c13` | tool | E6 (stated), E8, E9; cohort table; F2, F4 |
| S2 | Subject study itself — filing lines, wall-clock freeze, READY line, check block | 2026-12-13 | `studies/git15-wave259-landing-1212.md` (squash `c255ac3`, 05:26:26Z) | tool | E1, E5 bounds, E6; F5, F6 |
| S3 | Subject squash commit — committer second, parent, stat, neighbours | 2026-12-13 | `c255ac3d8e14de1f18cfe6ff417ccb8b7f02d6e8` (05:26:26Z) | tool | E7, E10; F1, F3 |
| S4 | Predecessor-seat wave — READY 03:59:46Z as that row's own admissible second | 2026-12-13 | `studies/git15-wave255-landing-1212.md` (squash `d2c9db8`, committer `2026-12-12T23:26:27-05:00` = 04:26:27Z) | tool | E6 refutation lineage |
| S5 | Prior wave's ranked conclusion (squash-clock option A) and flip-lag finding | 2026-12-13 | `studies/git15-wave259-landing-1212.md:215-255` | tool | F3 contrast; option B lineage |
| S6 | Same-sweep mechanics precedent (fill22b seat) — stand-down and chain-neighbour shape | 2026-12-13 | `studies/git31-wave256-landing-1212.md` (committer `2026-12-12T23:27:18-05:00` = 04:27:18Z) | tool | format |
| S7 | Study freshness thresholds (60 d tool / 2 y method) | 2026-12-10 | `tools/study_freshness_check.py` (last touch `2026-12-10T14:27:49-05:00`) | tool | Source dating rule |
| S8 | Landing gate (SEEN before READY, no intervening FIX) | 2026-12-09 | `superleader/land_gate.py` (last touch `2bc5454`, `2026-12-09T08:25:52-05:00`) | tool | F6 boundary |

Tally: S1-S8 = 8 dated tool sources (>= 5 required); oldest dated
source 2026-12-09, inside the 60-day window at the 2026-12-13 reference.

## Risks and honest negatives

- **The stated READY seconds are tier B and, for 16 rows, wrong-row.**
  E6 refutes the subject's stated second directly; the other 15
  impossible rows are refuted by the same decode test (tier D), which
  assumes the row-id clock is UTC filing time — the in-tree precedent
  (`studies/git15-wave259-landing-1212.md:102-104`). If that decode
  assumption failed, the cohort verdicts would need the hub's own
  timestamps; no finding above depends on any single decode except F4's
  count, and the subject's refutation (E6) additionally rests on the
  verbatim predecessor-second match.
- **Hub-side seconds are tier B only.** Done and probe seconds come from
  the brief; no board artefact in this clone corroborates them. Every
  latency mixing B and M clocks is labelled as such.
- **The pass start is NIC.** F3 measures the subject's in-pass offset
  from its squash neighbours (seconds, M); the pre-pass wait is bounded
  by the true READY window [05:04:24Z, 05:26:26Z], never pointed.
- **First-try is an in-clone claim (F6).** The hub FIX ledger and the
  non-resolving builder READY sha (exit 128) bound what can be said.
- **n=1 subject, n=22 cohort.** Subject-leg findings are exact or
  bounded for this row; the fleet claim (F4) rests on the cohort's
  stated seconds failing an arithmetic decode test, not on hub data.
- **`opencode.json` is a pre-existing unstaged harness edit**, present
  before this row's first edit and disowned in the scope note; no
  commit of this row touches it.

## FILES

`studies/git15-wave263-landing-1212.md` (new, this file only).

## Check lines

- Stand-down (done-when 0): `test -e studies/git15-wave263-landing-1212.md`
  before first edit -> exit 1; brief CHECK before edit -> exit 2 (red);
  `*wave263*` glob -> 0 files.
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave263-landing-1212.md`
  -> `32` (exit 0; floor >= 5 met; the Sources table alone carries 8
  dated sources).
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave263-landing-1212.md --today 2026-12-13`
  -> `studies/git15-wave263-landing-1212.md: dated=14 oldest=2026-12-09 reference=2026-12-13`
  (exit 0; no STALE — the oldest dated source is 4 days before the
  reference).
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 87.57s (0:01:27)`
  (exit 0, checker sub-agent run; a study row changes no code, so this
  is the baseline's own suite).
- Commit scope: `git status --porcelain` before commit -> only this
  study file added by this row. The disowned pre-existing
  `opencode.json` harness edit (scope note above) is never committed;
  the temporary `GATES.md` ledger is deleted before commit, so the
  committed diff lists exactly one path.

## READY line

`READY burst/t_261213054408b71c13 3d774df8653a9c2674c669b72a45d913a2ca16ce`

(the sha above is this study's first commit on the branch; this READY
line lands in the follow-up commit, the in-tree precedent of
`studies/git15-wave259-landing-1212.md:318-326`. CHECK outputs recorded
above: grep count 32, freshness dated=14 exit 0, pytest 5093 passed /
4 skipped / 312 xfailed.)
