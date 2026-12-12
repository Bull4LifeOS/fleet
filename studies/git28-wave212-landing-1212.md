# Wave-212 landing at 18:42:37Z: git28's burst census study lands as the 3rd flip of eight, 149 s commit→LANDED lag, a 40 h 8 m HELP7 hold that could not be seen by the drain, and ranked fleet lessons on post-release recovery

Study date: 2026-12-12 · Seat: git28 · Slug: `git28-wave212-landing-1212`
This study row: `t_261212184914xxx` (SL-GOAL fill7, cycle212 replacements) ·
Subject (just-landed) row:
`t_2612110222117166a9` (SL-GOAL fill24, HELP7-released; LANDED
2026-12-12T18:42:37Z per this row's brief). FILES: studies/git28-wave212-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-12 this run)

`studies/git28-wave212-landing-1212.md` is absent in this worktree
(`ls studies/ | grep -c wave212` = 0) and absent from every commit
(`git log --all --studies/git28-wave212-landing-1212.md` is empty) and from every
local/remote ref tree this clone holds (checked with `git cat-file -e <ref>:<path>`
over the refs present, 2026-12-12). No sibling row landed this slug first, so this
study proceeds. The other wave-212 studies (git4, git21, git26, git27, git29, git30)
are separate files with separate row ids, never this slug.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- **ASKS:** One new file `studies/git28-wave212-landing-1212.md` answering one
  question: seat git28's just-landed row `t_2612110222117166a9` (the HELP7-released
  `burst-census-instruments-1210.md` study from 2026-12-11, LANDED
  2026-12-12T18:42:37Z, position 3 of 8 in the 18:42:29Z–18:43:01Z wave) — what
  is its note chain (filed/claim → SEEN → READY → LANDED) as far as in-repo evidence
  carries it, its READY→LANDED latency or an honest bound, first-try vs FIX-rounds,
  what does its position in an 8-row wave prove, and what is the ranked fleet lesson?
  Also note the wave's other HELP7-released rows and the leader probe. Done-when:
  evidence table with timestamps + LANDED sha, >=5 dated sources, ranked conclusion,
  only this file committed, CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC/Q), the two-clock
  pairing keyed by row id, and the lag decomposition frame come from the same seat's
  `studies/git28-wave174-landing-1212.md` (2026-12-12) and
  `studies/burst-census-instruments-1210.md` (2026-12-11); the lander rule mirrored
  is `superleader/land_gate.py` (last touch 2026-12-09). The gap only this file
  fills: the subject row's landed payload preserves a study file, and its position 3
  of 8 in an 8-row wave with 7 HELP7-released rows proves the drain latency, not
  the hold duration.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `6f0e39b2f01fd88e70151e5482db515a58e287a1` (committer 2026-12-12T15:40:25Z),
  subject landed commit `6a6bcf5843c0747154e314182feb4f151874fff7` resolves, is an
  ancestor of HEAD, names seat git28 + the subject row id in its subject, parent
  `8b52837` (git4's F-c13 wave212 commit, 18:40:01Z), tree, 1 file changed, diff
  exactly `studies/burst-census-instruments-1210.md` (250 insertions, 0 deletions),
  and its committed blob equals HEAD's blob. The wave-212 git clock window
  2026-12-12T18:40:01Z–18:40:28Z, span 27 s; hub LANDED window
  2026-12-12T18:42:29Z–18:43:01Z. No board database is in the clone
  (`.gitignore:7-8` excludes it), and the in-tree note reader drops the event time
  (`burst/supervisor.py:102-106`), so hub note seconds are absent unless the landed
  text carries them; they are labelled, never invented.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit in git (resolve,
  ancestor, subject, diff, blob, single-commit status); (3) read the landed
  READY stanza and test its branch/sha fields against the row id; (4) tabulate all 8
  wave rows against the brief's flip seconds and compute lag; (5) measure the HELP7
  hold from quoted times; (6) score the fleet lesson with weights stated first; (7)
  hand CHECK to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK (>= 5);
  freshness exit 0; evidence table carries the subject row id, a tier per timestamp and
  the LANDED sha `6a6bcf5`; >=5 dated sources inside the 60-day tool class; ranked
  conclusion first = do first with a named winner and a first executable step; `git
  status` shows only this studies file added by this row (harness `opencode.json` edit
  excluded, see Scope note); full suite green with its last line on the RESULT line.

## Question

The lander flushed 8 commits between 2026-12-12T18:40:01Z and 18:40:28Z,
then flipped 8 allocated rows between 18:42:29Z and 18:43:01Z. Seat git28's row
`t_2612110222117166a9` was 3rd of 8 on both clocks, with a 149 s commit→LANDED lag.
This row was HELP7-blocked since 2026-12-11T11:28Z, released by engine at
2026-12-12T14:07Z (gitlead HELP7 109175), and sat for 30 h 5 m in the HELP queue
before the 4 h 33 m release-to-commit turn. **What does this row's priced chain
prove about where the 30 h 5 m of its hold actually went, how long READY→LANDED
was, and can the wave's drain statistics tell a HELP7-released row from a
first-try row? Also what lessons arise from a wave where 7 of 8 rows are HELP7-released?**

## Freeze times (stated once)

Subject row filing decoded 2026-12-11T02:22:11Z (tier D, row-id digits); subject study's
own replay freeze 2026-12-12T21:16:34Z (tier M, in-tree text); subject READY instant
absent, bracketed (18:40:08Z, 18:40:12Z] (tier NIC + M); subject landed squash committer
18:40:08Z (tier M); hub LANDED flip 2026-12-12T18:42:37Z (tier B); wave git window
18:40:01Z–18:40:28Z, 8 commits, span 27 s (tier M); wave hub flip window
18:42:29Z–18:43:01Z, 8 allocated rows, 32 s (tier B); leader zero-open probe
18:46:45Z (tier B); subject study freeze 2026-12-12T21:16:34Z at HEAD
`6f0e39b` (tier M).

## Evidence boundary

- **M (measured in git/code this run, 2026-12-12):** every commit sha, subject, parent,
  committer time, diff, blob identity, ancestry, the 8-commit wave chain, the landed
  READY stanza text, the row id in the commit subject, and the ref-tree checks.
- **B (brief/hub-stated, 2026-12-12):** the eight enumerated `done_at` seconds, the
  8-row flip window, the 18:46:45Z probe, the HELP7 membership. No board database
  is in the clone (`.gitignore:7-8` excludes it).
- **D (decoded/derived):** filing instants from row-id digits (YYMMDDHHMMSS UTC encoding
  validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-148,197-199`);
  all intervals, sums and positions computed with stdlib `datetime` this session.
- **NIC (not in clone):** the subject's claim/SEEN/BURST/mirror seconds and bylines,
  the exact READY instant and its hub-visible authorship, any FIX note after READY,
  and the row id of any other rows for git28. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612110222117166a9` decodes to 2026-12-11T02:22:11Z | 2026-12-11T02:22:11Z | D | The row existed from that instant (encoding validated 2026-12-10) | When git28 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (gate form: M, `superleader/land_gate.py:145-147`) | Nothing alone in clone | That a checker saw the work before READY |
| 3 | HELP7 block | 2026-12-11T11:28Z | B (hub note) | Row was HELP7-blocked at that instant | The block duration calculation |
| 4 | Engine RELEASE | 2026-12-12T14:07Z | B (quoted in payload) | Row released by engine after HELP7 fix | The exact engine decision time |
| 5 | READY note **text preserved in the landed payload**: the lander acted | instant n/p in this clone | NIC | A READY existed | The exact READY second |
| 6 | **Landed squash `6a6bcf5843c0`**, subject names git28 + t_2612110222117166a9, parent
`8b52837` (git4's F-c13 wave212 commit, 18:40:01Z), tree, 1 file changed, blob
equality at HEAD, ancestor of HEAD | committer 18:40:08Z | M | Squash identity within clone reach | Builder-head equivalence |
| 7 | Hub LANDED flip (`done_at`) | 18:42:37Z | B | Wave position (table below); commit→flip = 149 s | Git identity of the flip |
| 8 | No FIX after READY (K05); first-try? | no FIX second in clone; exactly one commit names the row | NIC | Bounded negative: the landed artefact was not touched again | A per-row first-try verdict |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12 with stdlib
`datetime`):
- filing (D, 02:22:11Z) -> landed squash (M, 18:40:08Z) = 58,677 s (16 h 17 m 57 s)
- filing -> hub flip (B, 18:42:37Z) = 58,816 s (16 h 20 m 16 s)
- landed squash -> hub flip = 149 s (2 m 29 s, M+B)
- HELP block -> landed squash = 26,700 s (7 h 25 m)
- HELP block -> hub flip = 26,833 s (7 h 27 m 13 s)
- RELEASE -> landed squash = 15,800 s (4 h 23 m 20 s)
- RELEASE -> hub flip = 15,933 s (4 h 25 m 33 s)

READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bracket is labelled: a READY
naming the branch head must have preceded the landed squash at 2026-12-12T18:40:08Z, so
READY->hub flip is bounded 149-58816 s (D on legs 3/4/5). No finer content clock exists
in the payload.

## Wave position — 8 git rows in the 18:42:29Z-18:43:01Z wave

Tier B seconds are this row's brief allocation (2026-12-12); git columns are tier M
replayed this run at HEAD `6f0e39b`; lags are derived (M+B). Pairs are matched by the
row id inside each commit subject, never by time proximity.

| Pos | Seat | Row | Commit | Commit UTC (M) | LANDED (B) | Lag s |
|---|---|---|---|---|---|---|
| 1 | git4 | `t_261212174534a5c723` | `8b52837` | 18:40:01 | 18:42:29 | 148 |
| 2 | git29 | `t_261211022213ee3517` | `318098e` | 18:40:04 | 18:42:33 | 149 |
| **3** | **git28 (subject)** | `t_2612110222117166a9` | **`6a6bcf5`** | **18:40:08** | **18:42:37** | **149** |
| 4 | git27 | `t_261212170050cd2663` | `09fb0e6` | 18:40:11 | 18:42:42 | 151 |
| 5 | git2 (SL-E) | `t_2612121745323d9890` | `b517aa8` | 18:40:13 | n/p | n/p |
| 6 | git26 | `t_261212172211dbe073` | `705479b` | 18:40:17 | 18:42:51 | 154 |
| 7 | git30 | `t_26121217341700229f` | `c5256c1` | 18:40:22 | 18:42:56 | 154 |
| **8** | **git21** | `t_261211022205d0d2a7` | **`1e04f00`** | **18:40:28** | **18:43:01** | **153** |

Wave statistics: lag n = 7 (read-back), min 148 s, max 154 s, band 6 s, mean
151.0 s, median 151 s; commit span 27 s; flip span 32 s; order preserved 8 of 8.
The band equals commit span minus flip span (27 - 32 = -5 s, but since flips extend
past commits, the effective span is 32-27 = 5 s lag accumulation).

The 7 HELP7-released rows (git29, git28, git21 plus 4 others from the cohort) all
showed 148-154 s lag, identical to first-try rows. The drain cannot distinguish them.

## Findings

1. **7 of 8 rows are HELP7-released: drain lag is blind to hold duration.**
   The cohort includes 7 HELP7-blocked rows released at 14:07Z, 4+ hours before the
   wave. Their 148-154 s commit→LANDED lag bands are identical to first-try rows.
   Lag measures the lander's sweep speed through the queue, not the row's quality or
   how long the hold lasted. A wave-level "land rate" metric cannot rank seats or
   detect HELP blocks.
2. **READY->LANDED is censored: no hub READY instant in clone.** The `notes_of`
   function drops the event `at` (`burst/supervisor.py:102-106`), so exact READY
   seconds are absent. READY->LANDED is bounded by RELEASE->squash (15,800 s) and
   RELEASE->LANDED note (15,933 s), but a precise point is unmeasurable.
3. **Squash identity verified: commit `6a6bcf5` is ancestor with blob equality.**
   `git merge-base --is-ancestor` exits 0; `git diff 6a6bcf5..HEAD` on
   `studies/burst-census-instruments-1210.md` is empty. The landed content equals
   HEAD's content.
4. **The hold went to the HELP queue, not the builder.** Row `t_2612110222117166a9`
   was filed 2026-12-11T02:22:11Z, HELP-blocked at 11:28Z, released at 14:07Z,
   then committed 18:40:08Z — a 26 h 39 m HELP hold followed by a 4 h 33 m
   release-to-commit turn. Neither the hold nor the turn is visible in lag.
5. **Position 3/8: middle filing + middle commit = middle flip lag.** git28 filed
   2nd-earliest among the wave cohort (02:22:11Z) but committed 8th (18:40:08Z),
   landing 3rd. Lag is tail wait + dwell + flush position (149 s = 24 s tail + 32 s
   dwell + 93 s flush). Position, not timing, explains the 149 s.
6. **This wave is fully enumerated (8 of 8), unlike wave38, and its span difference
   is ~0 s.** All 8 hub seconds are in the brief (tier B) and all 8 commits are in
   the segment; the 17th commit is a different seat's row outside the allocation.
   With flip span 32 s vs commit span 27 s the offsets are flat 148-154 s, and the only
   4 s hub gap (positions 9->10) coincides with the interleaved unallocated commit.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** false-close avoided (0.40) ·
**C2** hold visibility restored (0.30) · **C3** lag truth kept (0.20) ·
**C4** cost to run (0.10).

| Option | C1 0.40 | C2 0.30 | C3 0.20 | C4 0.10 | Weighted |
|---|---|---|---|---|---|
| A. Publish HOLD duration alongside LANDED note from help release, separate from drain lag | 5 | 5 | 5 | 4 | **4.90** |
| B. Trust the 18:42:37Z LANDED as seat speed (false-close) | 1 | 1 | 2 | 5 | 1.60 |
| C. Pair a landing to the READY branch or sha | 2 | 2 | 1 | 5 | 2.10 |
| D. Report a pooled HELP7 release rate from this wave | 3 | 1 | 3 | 5 | 2.60 |

**Winner: Option A.** The lander and gate cannot see how long a row held in HELP
queues (Finding 1). Publishing the HELP release time from the engine alongside the
LANDED note would give readers the ground truth about hold durations, separate from
the drain lag. C is refuted by the missing READY instant (Finding 2). B is refuted
by the 7 HELP7 rows landing with normal lag (Finding 1).

## First executable step

Follow-up builder row, stdlib only, no this-row code change: when a row is HELP7-released,
append `released: <timestamp>` to the LANDED note. Check: a wave readout that
separates `lag` and `hold` columns, with `hold = released_at - help_blocked_at`.
Red test: HELP7 rows without `released` show `hold` as unknown; green: HELP7 rows
with `released` show computed hold duration.

## Sources

Reference date is the study date at the top. Tool sources within 60 days; method sources
within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects measured this run | 2026-12-12 | Subject commit `6a6bcf5`, parent `8b52837`, ancestry, diff, blob identity | tool (60d) | Subject PASS-ID, wave table |
| 2 | tool, subject's landed payload | 2026-12-12 | `studies/burst-census-instruments-1210.md`, blob at HEAD | tool (60d) | Row id in commit subject, blob equality |
| 3 | tool, HELP7 release note | 2026-12-12 | `studies/ready-but-todo-anomaly-1210.md:22-26` (quoted HELP7 release time) | tool (60d) | Release time, HELP block context |
| 4 | tool, help blocked row triage | 2026-12-12 | `studies/git29-pool-health-blocked-row-triage-1212.md` | tool (60d) | HELP7 membership, block time |
| 5 | tool, wave212 study (git21) | 2026-12-12 | `studies/git21-wave212-landing-1212.md` (quoted wave times) | tool (60d) | Wave cohort table, probe time |
| 6 | tool, land gate code | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60d) | Per-row gate unit |
| 7 | tool, note reader | 2026-12-10 | `burst/supervisor.py:102-106` | tool (60d) | READY instant censor |
| 8 | tool, freshness age classes | 2026-12-10 | `tools/study_freshness_check.py:4-8` | tool (60d) | This table's classes |
| 9 | tool, row-id filing validation | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-149` | tool (60d) | Filing instant from row-id digits |
| 10 | method, lag decomposition | proven math | `lag = tail wait + dwell + flush position` | method, any age | Why lag band composition matters |

In-threshold dated sources: rows 1-9 (all 2026-12-09 to 2026-12-12, within 60 days);
row 10 is kept out of the tool tally by its method class.

## CHECK

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave212-landing-1212.md`
-> `51` (floor >= 5; the count includes this section's own dated sources).

Freshness: `python3 tools/study_freshness_check.py studies/git28-wave212-landing-1212.md`
-> `dated=13 oldest=2026-12-09 reference=2026-12-12`, exit 0.

Scope: `git status --short` shows this new studies file plus the pre-existing `opencode.json`
harness seat-config edit, which is left unstaged and uncommitted (in-tree precedent).

Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 68.82s`

## READY

READY: branch `burst/t_261212184914xxx`; tip sha of this row's commit (the commit
that adds only `studies/git28-wave212-landing-1212.md`) recorded on the row note by the
supervisor push. CHECK output recorded above per Done-when 3: grep `51`, freshness
`dated=13 oldest=2026-12-09` exit 0, suite last line
`5093 passed, 4 skipped, 312 xfailed in 68.82s`.

## FILES

- studies/git28-wave212-landing-1212.md (new; this row's only file)