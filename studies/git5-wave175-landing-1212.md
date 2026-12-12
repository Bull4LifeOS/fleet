# git5 wave175 landing: filed 2026-12-12T10:33:49Z (D) -> squash 5e5ec3311ba4 2026-12-12T11:40:51Z (G) -> board done 2026-12-12T11:44:42Z (B)

Study date: 2026-12-12
Row: t_261212114904b04e94 (git5, SL-GOAL fill23 / cycle175 replacements)
Slug: studies/git5-wave175-landing-1212.md
Subject row: t_26121210334933ef4a (git5, SL-GOAL fill38 pool-health study;
squash 5e5ec3311ba413f42a5ce8d98f06f3b55d864e52; board done
2026-12-12T11:44:42Z, brief-relayed)
Freeze times: brief wave window quoted 2026-12-12T11:42:44Z-11:44:47Z
(23 s, 25 flips); the 23 allocated done times span
2026-12-12T11:42:44Z-11:44:47Z (23 s, derived from the allocation);
leader probe 2026-12-12T11:46:38Z (OPEN=0 for git5, brief); repo freeze
HEAD 43a2505e042e committer 2026-12-12T07:40:05-05:00 =
2026-12-12T12:40:05Z (G).
At the brief freeze the 7 HELP-blocked rows stayed blocked — cited at
that freeze only; the count decays as verdicts land. Scoped landed >=793
(cycle175).

Scope note: `opencode.json` carries a pre-existing unstaged harness
edit in this worktree, present before this row's first edit; it is not
this row's work and is not committed here. After this row's commit the
committed diff lists exactly one path, this file (in-tree precedent
`studies/git5-wave33-landing-1212.md:19-23`).

## STUDY note (FIRST-GO, before the first edit on this row)

- ASKS: audit git5's wave175 landing end to end on labelled clocks —
  filing -> claim/SEEN/mirror (as far as evidence reaches) -> READY
  (at/by/sha) -> squash -> board LANDED — measure READY->LANDED or
  bound it honestly, decide first-try vs FIX-rounds and whether any
  brief-404/mirror lag is named for this row, record the separate
  still-blocked git5 HELP row without conflating the two rows, and
  rank the fleet lesson. Done-when: evidence table with row ids +
  timestamps + LANDED sha; >=5 dated sources inside thresholds;
  ranked conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave175-landing-1212.md`
  >= 5; freshness exit 0; only this file in the committed diff.
- BEST: reuse the landed git5 round-2 shape
  (`studies/git5-round2-landed-1212.md`: labelled G/B/D legs, absent
  instants named never interpolated, squash verified mechanically)
  and the wave33 two-clock discipline, then measure only this row's
  new legs. Stand-down check first: target file absent before any
  edit (`ls studies/*wave175*` = none), so done-when 0 is not
  triggered.
- DATA: git-measured here on 2026-12-12 (`git show` / `git log` /
  `git ls-tree` / pin-test re-run in this worktree) plus hub times
  quoted from this row's fill23 brief and labelled B. Row-id filings
  decode from the visible `t_YYMMDDHHMMSS` prefix and are labelled D,
  subordinate to note clocks. No board DB/`.superleader/` export
  exists in this clone, so no hub clock is recomputed.
  `tools/test_study_door.py` does not exist on this base (`tools/`
  shows only `study_freshness_check.py`), so per the git5-round2 /
  git29 precedents this embedded note is the FIRST-GO record and the
  door is not claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D
  clocks, every interval recomputed by stdlib `datetime`;
  (3) squash-equivalence check (subject, stat, blob identity, parent
  chain, absent branch object named); (4) cohort batch table for the
  23 wave175 flips; (5) separate blocked-row state; (6) >=5 dated
  sources; (7) ranked fleet lessons, first first; (8) checker
  sub-agent re-runs the brief CHECK, freshness and full suite.
- DONE-10/10: evidence table with timestamps; LANDED (squash) sha
  named and verified; READY->LANDED stated as bound with the missing
  READY instant named; first-try/FIX and mirror-lag verdicts answered
  as far as evidence reaches; separate blocked HELP row accounted;
  >=5 dated sources; ranked conclusion; brief CHECK count, freshness
  exit 0 and full-suite last line recorded; committed diff shows
  only this file.

## Question

Subject row t_26121210334933ef4a was filed 2026-12-12T10:33:49Z (D)
and landed by squash 5e5ec3311ba4 at 2026-12-12T11:40:51Z (G), board
done 2026-12-12T11:44:42Z (B), 22nd of the 23 allocated flips in both
squash order and board-done order (derived). Its landed artifact
carries a pool-health study on git5's own HELP-blocked row
t_261211022144710a13 (1 file, +197 lines). By the probe at
2026-12-12T11:46:38Z (B) the git5 seat read OPEN=0 again, while
git5's different HELP-blocked row stayed blocked. Which legs are
repo-provable, what is READY->LANDED (exact or only bounded), was
this first-try, and did any brief-404/mirror lag touch this row?

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash 5e5ec3311ba413f42a5ce8d98f06f3b55d864e52
  (subject names seat git5 + row t_26121210334933ef4a; committer
  2026-12-12T06:40:51-05:00 = 2026-12-12T11:40:51Z; 1 file,
  197 insertions, parent efa3b22d84ac = git8's wave175 squash, so the
  23 squashes are one contiguous first-parent chain); measured
  2026-12-12: `git branch -a` has no `burst/t_26121210334933ef4a`
  (branch object absent in this clone); the only in-tree hit for the
  full row id is `studies/git5-pool-health-blocked-row-triage-1212.md`.
- **Brief-relayed (label B):** board done_at 2026-12-12T11:44:42Z for
  the subject row, the 23 allocated done times and the quoted wave
  window 2026-12-12T11:42:44Z-11:44:47Z, leader probe
  2026-12-12T11:46:38Z (OPEN=0 each), and the statement that the 7
  HELP-blocked rows were still blocked at that freeze. No board file in
  this clone carries them, so they are quoted, never recomputed. Note
  the allocation list itself gives the same done span
  (11:42:44Z-11:44:47Z); the window start is brief-quoted, consistent
  with the 23 allocated times.
- **Gate-coded (label G-code):** a landable state needs a SEEN note
  before the newest READY, no FIX after it, and the READY naming the
  branch head (`superleader/land_gate.py:100-159`). So a READY (and a
  prior SEEN) must have existed hub-side before the squash; their
  instants and the READY sha are not in this clone.
- **Decoded from row id (label D):** t_26121210334933ef4a reads
  2026-12-12T10:33:49Z and this row t_261212114904b04e94 reads
  2026-12-12T11:49:04Z. Minting is hub-side; D clocks are labelled
  inferences and no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN note instants, any
  mirror/BURST-404 leg and its lag, the READY at/by/sha, any FIX note
  text, and the subject branch object. The brief allocation for git5
  names none of these (contrast git3/git4/git6, labelled fill3
  `BURST 404 -> mirror -> READY -> LANDED`, and git9, labelled
  fill15 chain, in prior waves). Absence here bounds claims; it is
  never read as a measured zero.

## Evidence table — subject-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row t_26121210334933ef4a filed (id-stamped) | 2026-12-12T10:33:49Z | 0 (origin) | D: row id |
| E2 | Landed artifact `studies/git5-pool-health-blocked-row-triage-1212.md` (pool-health study on git5's blocked row, 197 lines) | dated 2026-12-12 (no time) | between E1 and E5, exact instant n/p | G: squash 5e5ec33 stat |
| E3 | Pin test baseline quoted in E2: none names this row in tests/ (only `files_of` token assertions in `test_git2_pool_health_1212b/c.py`); no pin test for this study | read 2026-12-12 | — | G: grep tests/ this session |
| E4 | Claim / SEEN / mirror / READY legs (at/by/sha) | n/p | — | Absent in clone (boundary); existence of SEEN+READY before squash is G-code (`land_gate.py:100-159`), instants unknown |
| E5 | Squash 5e5ec3311ba4 on main: `SL-GOAL study git5-pool-health-1212 [fill38] (burst agent git5, row t_26121210334933ef4a)`, 1 file / +197, parent efa3b22d (git8) | 2026-12-12T11:40:51Z | 4022 s after E1 | G: `git show`/`git ls-tree` this session |
| E6 | Board LANDED flip for the subject row | 2026-12-12T11:44:42Z | 231 s after E5; 4253 s after E1 | B: fill23 brief allocation (git5) |
| E7 | Wave position: 22nd of 23 allocated flips in board-done order and 22nd of 23 in first-parent squash order (identical order, derived) | 2026-12-12T11:44:42Z | 118 s after first allocated done 11:42:44Z; 118 s after quoted window start 11:42:44Z | B+G-derived: allocation times + `git log --first-parent` |
| E8 | Leader probe freeze: OPEN=0 for git5 | 2026-12-12T11:46:38Z | 116 s after E6; 347 s after E5 | B: fill23 brief intent |
| E9 | This row t_261212114904b04e94 filed (the refill, id-stamped) | 2026-12-12T11:49:04Z | 146 s after E8; 262 s after E6 | D: this row id; deltas vs B clocks |
| E10 | Repo freeze HEAD 43a2505e042e (`SL-X I-s03: an unready brief...`) | 2026-12-12T12:40:05Z | 3323 s after E6 | G: `git show -s HEAD` this session (`2026-12-12T07:40:05-05:00`) |

n/p = not present in this clone. Derived legs (recomputed this
round, stdlib `datetime`, 2026-12-12):

- Filed->squash 4022 s = 67.03 min; squash->board 231 s;
  filed->board 4253 s = 70.88 min. Board->probe 116 s;
  probe->this-row filing 146 s (D vs B); board->this-row 262 s.
- READY->LANDED: the READY instant is absent (E4), so no exact
  value exists in this clone. Bounded, conditional on READY falling
  after filing and before the squash (G-code): 231 s < READY->board
  LANDED <= 4253 s. The lower bound is the squash->board leg itself;
  the upper bound is filed->board. Anything tighter would invent a
  READY instant.
- First-try verdict: **first-try-visible, not first-try-proven.** No
  FIX round is named for this row in the brief allocation and none
  is in the clone (the only hit is the STUDY note + landed study);
  named FIX rounds = 0. A hub-side FIX before the squash cannot be
  excluded from this clone, so "no FIX" is an evidence statement,
  not a hub fact. Contrast the git5 round-2 row, where two brief-
  named FIX rounds are the whole chain
  (`studies/git5-round2-landed-1212.md`).
- Brief-404/mirror verdict: **none named for this row; lag therefore
  unmeasurable, not zero.** The same brief labels git3/git4/git6
  with a fill3 BURST-404 -> mirror chain and git9 with a fill15
  BURST -> mirror chain in prior waves; git5's allocation carries no
  such label, and no in-clone artifact names a mirror wait for
  t_26121210334933ef4a. So no mirror lag is claimed and none is
  denied — the leg is absent from the evidence, full stop.

## Cohort batch table — the 23 wave175 flips (one lander pass)

Squash times are G (`git log --grep=<row id>` committer, converted
to UTC); done times are B (fill23 allocation). Squash span
2026-12-12T11:39:53Z-11:40:53Z = 60 s; allocated done span
2026-12-12T11:42:44Z-11:44:47Z = 123 s. Order is identical in both
clocks (derived).

| Pos | Seat | Squash (G, UTC) | Board done (B) | Squash->done | Filed (D) -> squash |
|---|---|---|---|---|---|
| 1 | git19 | 2026-12-12T11:39:53Z | 2026-12-12T11:42:44Z | 171 s | 3954 s |
| 2 | git29 | 2026-12-12T11:39:57Z | 2026-12-12T11:42:56Z | 179 s | 3941 s |
| 3 | git35 | 2026-12-12T11:40:00Z | 2026-12-12T11:43:08Z | 188 s | 3934 s |
| 4 | git33 | 2026-12-12T11:40:02Z | 2026-12-12T11:43:13Z | 191 s | 3939 s |
| 5 | git31 | 2026-12-12T11:40:05Z | 2026-12-12T11:43:16Z | 191 s | 3946 s |
| 6 | git27 | 2026-12-12T11:40:08Z | 2026-12-12T11:43:19Z | 191 s | 3955 s |
| 7 | git46 | 2026-12-12T11:40:10Z | 2026-12-12T11:43:21Z | 191 s | 3926 s |
| 8 | git34 | 2026-12-12T11:40:13Z | 2026-12-12T11:43:27Z | 194 s | 3949 s |
| 9 | git32 | 2026-12-12T11:40:16Z | 2026-12-12T11:43:29Z | 193 s | 3955 s |
| 10 | git36 | 2026-12-12T11:40:18Z | 2026-12-12T11:43:32Z | 194 s | 3950 s |
| 11 | git37 | 2026-12-12T11:40:21Z | 2026-12-12T11:43:35Z | 194 s | 3952 s |
| 12 | git44 | 2026-12-12T11:40:26Z | 2026-12-12T11:43:40Z | 194 s | 3945 s |
| 13 | git10 | 2026-12-12T11:40:29Z | 2026-12-12T11:43:43Z | 194 s | 6332 s |
| 14 | git50 | 2026-12-12T11:40:31Z | 2026-12-12T11:43:46Z | 195 s | 3940 s |
| 15 | git41 | 2026-12-12T11:40:33Z | 2026-12-12T11:43:56Z | 203 s | 3957 s |
| 16 | git48 | 2026-12-12T11:40:35Z | 2026-12-12T11:44:02Z | 207 s | 3948 s |
| 17 | git49 | 2026-12-12T11:40:38Z | 2026-12-12T11:44:13Z | 215 s | 3949 s |
| 18 | git47 | 2026-12-12T11:40:40Z | 2026-12-12T11:44:17Z | 217 s | 3954 s |
| 19 | git40 | 2026-12-12T11:40:42Z | 2026-12-12T11:44:23Z | 221 s | 3967 s |
| 20 | git45 | 2026-12-12T11:40:44Z | 2026-12-12T11:44:27Z | 223 s | 3961 s |
| 21 | git8 | 2026-12-12T11:40:48Z | 2026-12-12T11:44:34Z | 226 s | 6351 s |
| 22 | git5 | 2026-12-12T11:40:51Z | 2026-12-12T11:44:42Z | 231 s | 4022 s |
| 23 | git7 | 2026-12-12T11:40:53Z | 2026-12-12T11:44:47Z | 234 s | 6367 s |

Read: squash->done is 171-234 s for every seat — a batch cadence
(~3 min after the squash run), not per-row lander work. Filed->
squash clusters by filing wave, not by seat speed: the
10:33:49Z-10:34:51Z filings (git5/git19/git27/.../git50) cluster at
3926-4022 s; the 09:54:46Z-09:54:57Z filings (git7/git8/git10) at
6332-6367 s. The spread is filing-time spread landing in one batch, so
filed->done grades the queue, not the seat. Git5 at 4022 s is the
longest leg in the 10:33 wave (filed earliest at 10:33:49) — the
spread is filing-order spread into one batch, not seat speed; no
per-seat speed claim follows. Note git40/git45 squash
times (11:40:42/44) sit after git5's (11:40:51)? No: 11:40:42 < 11:40:51,
so squash order places git40 before git5; both clocks agree (git5 is
22nd in board-done order at 11:44:42, after git40 at 11:44:23 and git45
at 11:44:27). Order is preserved across clocks.

## Squash equivalence (verified here, not assumed from the lander note)

- Subject names seat + row id; stat is exactly one file
  (`studies/git5-pool-health-blocked-row-triage-1212.md`,
  197 insertions, 0 deletions, parent efa3b22d84aca6ddde1da20a0c327bf608d1fb51
  = git8's wave175 squash, so git5 landed after git47/git48/git49/git40/git45
  and before git7 in one contiguous first-parent chain, E7).
- Diff content: a 197-line pool-health study on git5's own HELP-blocked
  row t_261211022144710a13 plus the 7-row HELP pattern, re-measured
  2026-12-12 via `git show 5e5ec33` (1 file only).
- The READY branch object `burst/t_26121210334933ef4a` is absent in
  this clone (`git branch -a` = no hit, measured 2026-12-12), so a
  READY-tree -> squash-tree diff cannot be run here; `LANDED.sha !=
  READY.sha` is the normal squash case. The strong claim available
  is exactly: squash-to-main byte identity + subject/stat naming
  this row. Nothing stronger is claimed.

## Separate blocked row (do not conflate with the subject row)

Git5's own blocked row is a different row from the subject row
above: HELP round 7 / HELP-blocked since 2026-12-11T11:28Z, original
landing bf11b638ddebcddf54aa29acf9bc5a8f50f45296 at
2026-12-11T05:46:31Z (G), still HELP-blocked at the
2026-12-12T11:46:38Z probe freeze (B) as one of the 7 HELP-blocked
rows (`studies/git5-pool-health-blocked-row-triage-1212.md`). Landing
the subject row at E6 released nothing about this row: a blocked row
frees its seat, not its assignee — the seat was refilled by E9 (146 s
after the probe, D vs B) while the blocked row stayed lead-owned. Its
release order stands as ranked in the landed addendum (quote ground +
count/kind verdict + gate triple first, then `files_of` recompute;
`studies/git5-pool-health-blocked-row-triage-1212.md` ranked
conclusion R1-R6); this study does not re-decide it, and the blocked
row's own id/ground text is not in this clone beyond what the pool-
health study recorded. The brief's note that git29 and git41 carry
separate blocked rows also holds for git5 here, recorded separately
and not merged into the subject row.

## Findings

**F1 — Wave board times are a batch stamp, not lander work.**
Squash->board is 171-234 s for all 23 rows while the squashes
themselves span 60 s (cohort table). Git5's 231 s (E5->E6) measures
batch cadence ~3 min after the squash run, identical in kind for
every seat. Any READY->LANDED or seat-speed ranking built on these
done times would be ranking the batch clock.

**F2 — Order is preserved across clocks; position proves enqueue
order only.** Git5 is 22nd in G squash order and 22nd in B board
order, mid-batch on both. That agreement validates the two clocks
against each other for this wave; it says nothing about recovery
speed, which lived entirely before E5 in legs this clone cannot
see (E4).

**F3 — READY->LANDED is bounded, not measured, for this row.**
G-code proves a SEEN+READY existed before the squash
(`land_gate.py:100-159`); neither instant nor the READY sha is in
the clone, so READY->LANDED(board) is only 231 s < x <= 4253 s
(E1/E5/E6). Reporting a point value (e.g. treating squash->board
231 s as READY->LANDED) would understate it by the whole invisible
READY->squash leg. The fix is evidentiary, not analytic: carry the
READY instant/sha in a clone-visible artifact.

**F4 — First-try-visible; mirror lag absent-not-zero.** No FIX
round and no brief-404/mirror leg is named for this row in the
brief or the clone (E4, boundary), although prior waves label
fill3/fill15 mirror chains for git3/git4/git6/git9. The honest
verdicts are: named FIX rounds = 0 (hub FIX not excludable), mirror
lag = unmeasurable (never 0 by default). Silence in the allocation
is data about the allocation, not proof about the hub.

**F5 — Filed->done spread is filing spread.** Cohort filed->
squash clusters at 3926-4022 s (10:33 wave) and 6332-6367 s (09:54
wave) into one 60 s squash batch. Git5's 4022 s leg is mid-band in
the 10:33 wave; grading seats on filed->done for a batched wave would
punish earlier filing. The measurable waste here is queue age at
batch time, not per-seat work speed.

**F6 — Honest negatives.** (a) Claim/SEEN/READY instants, READY
sha/by, FIX texts and any mirror wait are absent from this clone
(E4); every leg touching them is bounded or named absent. (b) The
subject branch object is absent, so no READY->squash tree diff is
possible; equivalence rests on squash-to-main byte identity.
(c) The quoted window start 2026-12-12T11:42:44Z equals the first
allocated done, so the 23 s done span is consistent; no gap to
resolve. (d) The 7-HELP snapshot is frozen at the stated freezes and
decays immediately. Each missing item bounds a named claim; none is
filled.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's fill23 brief (t_261212114904b04e94, git5 allocation done 11:44:42Z + wave/probe intent + freeze snapshot) | 2026-12-12 | method (2y) | E6-E8; question; blocked-row freeze state |
| S2 | tool: squash commit 5e5ec3311ba4 `git show`/`git ls-tree`/`git log --first-parent`/`git branch -a` re-measured in this worktree | 2026-12-12 | tool (60d) | E5, E7, E10; cohort table; squash-equivalence section |
| S3 | tool: landed subject artifact `studies/git5-pool-health-blocked-row-triage-1212.md` (pool-health study) | 2026-12-12 | tool (60d) | E2; blocked-row section |
| S4 | tool: `tests/test_git2_pool_health_1212b.py` / `test_git2_pool_health_1212c.py` (files_of token assertions, read 2026-12-12) | 2026-12-12 | tool (60d) | E3 (no pin test for this study) |
| S5 | tool: `studies/git5-wave33-landing-1212.md` (git5 two-clock + blocked-row method) | 2026-12-12 | tool (60d) | E4 boundary form; blocked-row section; F4 contrast |
| S6 | tool: `studies/git5-pool-health-blocked-row-triage-1212.md` (HELP r7 timeline + release order) | 2026-12-12 | tool (60d) | Blocked-row section (ranked release) |
| S7 | tool: `studies/git5-round2-landed-1212.md` (git5 two-clock + blocked-row method) | 2026-12-12 | tool (60d) | E4 boundary form; F4 contrast |
| S8 | tool: `superleader/land_gate.py` decide gate (SEEN before READY, no FIX after, READY names head) | 2026-12-12 | tool (60d) | E4 existence bound; F3 |
| S9 | tool: `tools/study_freshness_check.py` (60d tool / 2y method thresholds, reference-date rule) | 2026-12-12 (in tree) | tool (60d) | Sources classification; CHECK section |

In-threshold dated sources: S1-S9 = 9 (>=5 required). S4 is dated
2026-12-12 at source (test read date); every other source is
2026-12-12, all inside the 60-day tool threshold at the
2026-12-12 reference.

## Proven math (any age, not counted above)

- Arithmetic: filed->squash 4022 s = 11:40:51 - 10:33:49 = 67 min 2 s;
  squash->board 231 s; filed->board 4253 s = 70 min 53 s.
- Little's law: with one lander pass serving 23 READY rows, a
  seat's filed->done time is dominated by queue age at batch time;
  the measurable term here is the filing-wave clustering
  (3926-4022 s for the 10:33 wave, 6332-6367 s for the 09:54 wave
  into one batch), not seat throughput.
- Rule of three: with one wave175 batch (n=23, one pass), no rate
  is stated; the 171-234 s squash->done band is an observation on
  this batch, not a distribution.

## Ranked conclusion (first = do first)

1. **R1 — Keep B (board) and G (git) clocks in separate labelled
   columns and verify the squash mechanically (subject + stat +
   blob identity + parent chain); treat wave done times as batch
   stamps (171-234 s squash->done, 60 s squash span, F1/F2).**
   Never rank seats or lander speed on batched board times.
2. **R2 — Make the READY leg clone-visible: carry READY at/by/sha
   (and SEEN) in an artifact that lands or is mirrored with the
   row, so READY->LANDED is measured, not bounded.** For this row
   it is only 231 s < x <= 4253 s (F3); a point value today would
   be invented.
3. **R3 — Label absence as absence: no FIX named and no mirror leg
   named means "first-try-visible / lag unmeasurable", never
   "first-try proven / lag 0" (F4).** Briefs that label the chain
   (fill3/fill15 formations in prior waves) are what make the verdict
   decidable; ask for the label every time.
4. **R4 — Grade batches by READY age at lander-pass time, not by
   filed->done: the 6332-6367 s 09:54 legs and git5's 4022 s leg
   landed in the same 60 s batch (F5).** Filing-wave spread is queue
   state; surface the oldest READY first in the pass.
5. **R5 — Never merge a seat's rows: landing the subject row at
   2026-12-12T11:44:42Z left the separate HELP row blocked
   (blocked since 2026-12-11T11:28Z); refill the seat (done in
   146 s D-vs-B here, E9), keep the blocked row lead-owned, release
   it only on its own ranked evidence
   (`studies/git5-pool-health-blocked-row-triage-1212.md`).**
6. **R6 — State every freeze on the line that uses it: quoted wave
   2026-12-12T11:42:44Z-11:44:47Z, allocated span
   11:42:44Z-11:44:47Z, probe 2026-12-12T11:46:38Z, repo HEAD
   2026-12-12T12:40:05Z; the 7-HELP snapshot is freeze state, not
   current state (F6).**

## FILES

- studies/git5-wave175-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-wave175-landing-1212.md`
  -> recorded on the row READY note with the suite last line
  (checker sub-agent run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git5-wave175-landing-1212.md`
  -> exit 0 recorded on the row note (checker sub-agent run,
  2026-12-12).

READY burst/t_261212114904b04e94 studies/git5-wave175-landing-1212.md;
sha and CHECK output in the row note for this commit; branch pushed
by the supervisor.
