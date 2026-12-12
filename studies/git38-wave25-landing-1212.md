# git38 wave-25 landing at 02:13:42Z: filed-to-LANDED 1384 s, commit-to-LANDED 198 s, 23rd of 24 enumerated

Slug: `git38-wave25-landing-1212` · Date: 2026-12-12 · Seat: git38 · Row: t_261212022436e33d99
Subject row: t_26121201503814bc16 (git38, fill21; landed file
`studies/git38-claimland-landing-1212.md`); this fill24 study audits that landing.

FILES: studies/git38-wave25-landing-1212.md (new, this study only)

Stand-down (Done-when 0): `studies/git38-wave25-landing-1212.md` was absent before
this file was written (2026-12-12; brief CHECK red first: grep exit 2, no such
file) — not landed first from another row.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does
not exist in this checkout (measured 2026-12-12), so per in-tree precedent
(`studies/git38-claimland-landing-1212.md:26-29`) the note ships inside the
deliverable.

- **ASKS:** Audit git38's just-landed row `t_26121201503814bc16` (done
  2026-12-12T02:13:42Z per fill24 brief): its note chain (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + a ranked conclusion (first = do first).
  Verify squash equivalence of the landed sha yourself; never invent numbers.
- **BEST:** Extend, do not rebuild. The landed subject file
  `studies/git38-claimland-landing-1212.md` (2026-12-12) already settled the
  prior cohort's 177-182 s commit->LANDED band and bracket discipline;
  `superleader/land_gate.py` (2026-12-09) is the gate a lander mirrors. This
  study adds only the subject row's own 02:12-02:13Z wave landing and its
  position in that wave — new cohort point, not a rewrite of the frozen file.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Subject commit
  `7fcf00f04ae2c3acb09412edf2c2f56d85d1e9c5` (2026-12-12T02:10:24Z) names seat
  git38 + subject row, adds exactly the landed subject file (1 file, 251
  insertions), is an ancestor of HEAD. Filing 2026-12-12T01:50:38Z from the
  row-id encoding. Brief-supplied (tier B): LANDED second 2026-12-12T02:13:42Z,
  wave window 2026-12-12T02:12:49Z-02:13:47Z, leader probe
  2026-12-12T02:24:04Z OPEN=0. Claim/SEEN/READY-note instants survive nowhere
  in this clone and stay brackets.
- **PLAN:** (1) stand-down check (above); (2) replay subject commit in git
  (resolve, ancestor, subject, files, UTC conversion) and confirm squash
  content; (3) map all 24 brief-enumerated rows + the 25th git commit in the
  window (git2) to commit times, split at the lander's 17 s commit gap;
  (4) recompute every delta with stdlib `datetime`, per sub-cohort, never
  pooled; (5) checker sub-agent runs brief CHECK, freshness and full suite.
- **DONE-10/10:** one new file `studies/git38-wave25-landing-1212.md`;
  evidence table with row ids + timestamps and a tier per timestamp; >=5
  dated in-threshold sources; ranked conclusion with winner first; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `git status` shows only
  this file added by this row (pre-existing harness `opencode.json` edit
  predates this row, restored/excluded before commit); full suite green.

## Question

The subject row's own file froze before its own landing existed, as its
predecessors did. Where did its 1384 s (filing -> LANDED) go, leg by leg —
and is its 198 s commit->LANDED tail seat work, or the same lander offset the
whole 2026-12-12T02:09:18Z-02:10:27Z commit wave shares? Definitions: filing
= row-id encoded time; claim/SEEN/READY = hub notes (not stored in this
clone); landed commit = git commit time; LANDED note = board timestamp
(brief-supplied).

Freeze times (stated once, never pooled): git commit wave
2026-12-12T02:09:18Z-02:10:27Z (69 s, 25 commits, tier M); hub flip window
2026-12-12T02:12:49Z-02:13:47Z (58 s, 25 rows brief-stated, tier B); leader
probe 2026-12-12T02:24:04Z OPEN=0 for the 24 allocated seats (tier B); this
replay at HEAD `a6c0856` on 2026-12-12T02:53:28Z (tier M).

Other open rows at that freeze (brief, tier B, context only — not measured
here): 30 READY rows awaiting verdicts (READYs 2026-12-12T02:04Z-02:14Z, incl.
git5 round-2 READY 2026-12-12T02:14:30Z `e61e76fe4fd2`); git15 row
`t_261210102432740d25` PAUSED with FIX row `t_261212021054a428f4` (untouched);
7 HELP-blocked seats (git13/21/28/29/41/5/6; git41's blocked row is separate
from its round-2 row landed in this wave); git4 old READY still blocked.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git38-claimland-landing-1212.md` (git38, 2026-12-12) | The subject row's own landed file for the prior wave: commit->LANDED 182 s in a 177-182 s band (n=23), bracket discipline, READY at `:241-247` | It froze before the subject row itself landed at 2026-12-12T02:13:42Z; this study supplies that landing |
| `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) | The 01:27Z wave's gate-leg reconstruction and pair-by-row-id rule; its own commit `2c669cccb9c8` landed in *this* wave at 2026-12-12T02:09:28Z | Proves the same method on a new wave and a new subject; does not audit git38's row |
| `studies/own-claim-land-wave18-1210.md` (git38, 2026-12-12) | Predecessor carrier for this seat's earlier row; filing encoding validated | Encoding reused; gap is this row's landing only |
| `studies/ready-to-landed-latency-1210.md` (2026-12-10) | Provable READY->LANDED bounds; never fabricate a median | Applied here as brackets, tier-labelled |
| `superleader/land_gate.py` (2026-12-09) | `decide()` at `:110-159`: newest READY, sha prefix-match, SEEN in window, no later FIX | Mirror only; no `burst_lander` code in clone, so hub legs stay NIC |

## Evidence table — subject row note chain

Tiers: **M** = measured in git/code this round (2026-12-12); **B** =
brief/hub-stated 2026-12-12, not re-measurable in clone; **NIC** = not in
clone; **D** = derived by stdlib `datetime` this round.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_26121201503814bc16` -> 01:50:38) | 2026-12-12T01:50:38Z | M (encoding) | Filing instant; left bracket for claim/SEEN/READY | Claim instant |
| E2 | Landed commit `7fcf00f04ae2c3acb09412edf2c2f56d85d1e9c5`, subject names git38 + subject row, adds `studies/git38-claimland-landing-1212.md` only (251 insertions, 1 file); ancestor of HEAD `a6c0856` | 2026-12-12T02:10:24Z | M (`git show -s/--stat`, `merge-base --is-ancestor`) | Squash content landed; pair by row id, never by clock | Hub READY/SEEN seconds — git carries no notes |
| E3 | LANDED note for subject row (done_at) | 2026-12-12T02:13:42Z | B | commit->LANDED = 198 s (D); position 23rd of 24 enumerated (D) | Git identity — pairing rests on E2's row id |
| E4 | Claim, SEEN, BURST/mirror, final READY instants | unknown, inside (E1, E2) | NIC (rule form M, `land_gate.py:110-159`) | Nothing alone | Their occurrence/seconds; brackets only (stage table below) |
| E5 | READY form inside landed file: `READY: branch burst/t_26121201503814bc16, sha on this commit (see row note)` + suite line | file lines 241-247 | M (file content) | A READY text existed in the landed carrier; branch name survives | The READY note's hub second or by whom — board-side (B) |
| E6 | Original branch ref `burst/t_26121201503814bc16` absent (`git for-each-ref` empty for `015038`, 2026-12-12) | measured 2026-12-12 | M (absence) | Byte-level squash equivalence to the agent-branch commit is unverifiable here | Content equivalence — that is E2, claimed, never sha identity |
| E7 | First-try status: fill24 brief flags exactly two cohort rows as ROUND-2 FIX recoveries (git14 `t_2612120048395b90af`, git41 `t_26121200484947d669`); subject is not flagged and was filed in the 01:50 fill21 batch (git7 01:50:15Z, git49 01:50:40Z, git50 01:50:41Z, M encoding) | 2026-12-12 | B (D for filing cluster) | First-try landing at brief level | Board-note level: a hub FIX note would refute; none in clone |
| E8 | Cohort commits in window: 25 commits 2026-12-12T02:09:18Z-02:10:27Z (69 s, M); the 25th not in the fill24 allocation is git2 `fcef317fe36b` (row `t_261212015250a40174`, commit 02:09:23Z, 3rd commit, 2 files) whose LANDED second is not enumerated | 2026-12-12 | M (commits) + B (count 25) | Subject is 24th of 25 commits (D); enumerated positions must say "of 24", never "of 25" | git2's commit->LANDED offset (second NIC) |
| E9 | Cohort offset split at the 17 s commit gap (git44 02:09:42Z -> git18 02:09:59Z, M): pre-gap 11 enumerated offsets 209-212 s, median 211 s; post-gap 13 offsets 197-200 s, median 198 s (D) | commits 2026-12-12T02:09:18Z-02:10:27Z | M+B, D | Final leg is lander-paced per sub-burst, not seat work; subject 198 s = post-gap median | Any single pooled median (pooled 197-212 s hides the step) |
| E10 | Predecessor control: same seat's prior row commit->LANDED 182 s, cohort band 177-182 s (n=23) at 2026-12-12T01:39:27Z->01:42:29Z per landed predecessor file | 2026-12-12 | M (predecessor file) | Offset is cohort-shaped across cohorts, and moved (182 s -> 198 s post-gap) between waves | Seat-level speed in either wave |

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> READY | 01:50:38Z -> unknown in (E1, E2) | bracket 0-1186 s | D (E4) |
| final READY -> landed commit | READY in (E1, E2] -> 02:10:24Z | bracket 0-1186 s | D |
| final READY -> LANDED note | READY in (E1, E2] -> 02:13:42Z | bracket 198-1384 s | D (E2/E3/E4) |
| landed commit -> LANDED note | 02:10:24Z -> 02:13:42Z | 198 s (14.3% of total, D) | M+B |
| filing -> landed commit | 01:50:38Z -> 02:10:24Z | 1186 s = 19m46s | D |
| **filing -> LANDED (total)** | 01:50:38Z -> 02:13:42Z | **1384 s = 23m04s** | D |

## Wave position — 24 enumerated LANDED seconds + the 25th commit

All LANDED seconds tier B (fill24 brief, 2026-12-12); commit seconds tier M
(git replay, 2026-12-12); gaps computed 2026-12-12. Commit order and LANDED
order are identical for the 24 enumerated rows, and git2 sits at commit
position 3 with no enumerated LANDED second, so positions are stated
"of 24 enumerated" (LANDED) and "of 25 commits" (git) separately.

| Pos (of 24) | Seat | Commit (M) | LANDED (B) | Offset (s) |
|---|---|---|---|---|
| 1 | git42 | 2026-12-12T02:09:18Z | 2026-12-12T02:12:49Z | 211 |
| 2 | git14 (round-2) | 2026-12-12T02:09:21Z | 2026-12-12T02:12:51Z | 210 |
| — | git2 (25th commit, not allocated) | 2026-12-12T02:09:23Z | not enumerated | NIC |
| 3 | git47 | 2026-12-12T02:09:26Z | 2026-12-12T02:12:55Z | 209 |
| 4 | git37 | 2026-12-12T02:09:28Z | 2026-12-12T02:12:58Z | 210 |
| 5 | git35 | 2026-12-12T02:09:30Z | 2026-12-12T02:13:00Z | 210 |
| 6 | git41 (round-2) | 2026-12-12T02:09:31Z | 2026-12-12T02:13:02Z | 211 |
| 7 | git11 | 2026-12-12T02:09:33Z | 2026-12-12T02:13:04Z | 211 |
| 8 | git48 | 2026-12-12T02:09:35Z | 2026-12-12T02:13:07Z | 212 |
| 9 | git16 | 2026-12-12T02:09:38Z | 2026-12-12T02:13:10Z | 212 |
| 10 | git33 | 2026-12-12T02:09:40Z | 2026-12-12T02:13:12Z | 212 |
| 11 | git44 | 2026-12-12T02:09:42Z | 2026-12-12T02:13:14Z | 212 |
| 12 | git18 | 2026-12-12T02:09:59Z | 2026-12-12T02:13:17Z | 198 |
| 13 | git45 | 2026-12-12T02:10:02Z | 2026-12-12T02:13:20Z | 198 |
| 14 | git17 | 2026-12-12T02:10:04Z | 2026-12-12T02:13:22Z | 198 |
| 15 | git43 | 2026-12-12T02:10:06Z | 2026-12-12T02:13:24Z | 198 |
| 16 | git36 | 2026-12-12T02:10:09Z | 2026-12-12T02:13:26Z | 197 |
| 17 | git46 | 2026-12-12T02:10:11Z | 2026-12-12T02:13:29Z | 198 |
| 18 | git49 | 2026-12-12T02:10:13Z | 2026-12-12T02:13:31Z | 198 |
| 19 | git20 | 2026-12-12T02:10:15Z | 2026-12-12T02:13:33Z | 198 |
| 20 | git50 | 2026-12-12T02:10:18Z | 2026-12-12T02:13:35Z | 197 |
| 21 | git7 | 2026-12-12T02:10:20Z | 2026-12-12T02:13:38Z | 198 |
| 22 | git34 | 2026-12-12T02:10:22Z | 2026-12-12T02:13:40Z | 198 |
| **23** | **git38 (subject)** | **2026-12-12T02:10:24Z** | **2026-12-12T02:13:42Z** | **198** |
| 24 | git32 | 2026-12-12T02:10:27Z | 2026-12-12T02:13:47Z | 200 |

Commit gaps (25 commits, D): median 2 s, max 17 s (git44 -> git18, the only
gap above 3 s). LANDED gaps (24 enumerated, D): median 2 s, min 2 s, max 5 s
(git38 -> git32). The 17 s commit pause produces only a 3 s LANDED gap
(02:13:14Z -> 02:13:17Z), so the note wave absorbs the pause and post-gap
offsets step down by ~13 s (211 s -> 198 s medians, D).

## Findings

1. **The landed sha verifies by row id, and its content is the subject file
   (E2/E6).** `7fcf00f04ae2` exists on main-line HEAD, names git38 + subject
   row, and adds exactly `studies/git38-claimland-landing-1212.md`. Byte-level
   squash equivalence to the agent branch is unverifiable here because the
   branch ref is absent (E6) — claim content-level equivalence, never sha
   identity, exactly as the predecessor file ruled for its own subject row.
2. **The subject's 198 s tail is the post-gap lander median, not seat latency
   (E9).** One 17 s commit pause splits the wave into a 209-212 s pre-gap
   sub-burst (median 211 s, n=11 enumerated) and a 197-200 s post-gap
   sub-burst (median 198 s, n=13, D). The subject sits at the post-gap median;
   pooling the wave would quote a meaningless 197-212 s range. The
   predecessor cohort showed the same shape in miniature (182 s, E10) — the
   offset is cohort-shaped and moves between cohorts.
3. **READY->LANDED remains a bracket with a measured floor (E4).** READY
   precedes the landed commit, so the leg is provably 198-1384 s for this row
   (D). The claim/SEEN/READY instants have no clock in this clone; the landed
   file's own READY text (E5) proves the form, not the hub second. Any
   sentence of the form "SEEN at HH:MM:SS" for this row would invent data.
4. **First-try at brief level, with the two round-2 rows named (E7).** The
   fill24 brief flags git14 and git41 in this cohort as ROUND-2 FIX
   recoveries (FIX 2026-12-12T01:39:21Z/01:39:44Z per brief); the subject is
   not flagged, filed at 01:50:38Z in the fill21 batch whose four seats total
   1371-1403 s filing->LANDED (D). Label it brief-level (B), never
   board-verified.
5. **Enumeration is not the wave (E8).** Git shows 25 commits in the window;
   the allocation enumerates 24 LANDED seconds. The 25th, git2
   `fcef317fe36b` at commit position 3, has no enumerated LANDED second, so
   "23rd" is correct only as "23rd of 24 enumerated" (and 24th of 25 commits).
6. **Meta: the audit target was itself a landing audit (E2).** The landed
   file audited this seat's prior row and froze before its own landing; this
   fill24 study is the next cohort point on the same seat, not a rewrite.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** latency explained,
**C2** replayability (a second reader derives the same legs), **C3** cost
(5 = note habit today), **C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Split commit->LANDED at lander pauses: report pre/post-gap sub-bursts separately** (here 211 s vs 198 s medians around the 17 s commit gap) | 5 | 5 | 5 | 5 | **20** |
| 2 | Publish READY->commit and commit->LANDED as separate stamped legs on the READY row | 5 | 5 | 5 | 5 | **20** |
| 3 | Verify squash landings by git content (message seat/row + 1-file diff + ancestor), noting when the agent branch ref is absent | 5 | 5 | 4 | 5 | 19 |
| 4 | State positions against their denominator ("23rd of 24 enumerated", "24th of 25 commits") and name the unenumerated 25th row | 4 | 5 | 5 | 5 | 19 |
| 5 | Bracket missing claim/SEEN/READY clocks between filing and commit, with the commit-proved floor (here >= 198 s) | 4 | 5 | 4 | 5 | 18 |
| 6 | Label first-try by level (brief cohort list B vs board notes); never upgrade B to fact | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 explains
numbers already being quoted today, rule 2 needs the next READY note).**
DO THIS FIRST: the next landing-wave report splits offsets at any commit gap
above the wave's median gap and quotes sub-burst medians (here 211 s / 198 s),
because a pooled commit->LANDED median for this wave would misstate every
seat's tail by up to 14 s. Rule 2 follows on the next READY note: stamp final
READY, lander commit and LANDED-note instants as three separate legs.

## What would refute

- A hub note for `t_26121201503814bc16` with claim/SEEN/READY outside
  [2026-12-12T01:50:38Z, 2026-12-12T02:10:24Z] refutes E1/E2 as brackets.
- A subject LANDED note at any instant other than 2026-12-12T02:13:42Z refutes
  E3 and the 198 s leg; the brief pins it and the post-gap 197-200 s band
  corroborates its shape.
- A preserved agent-branch commit for the subject row whose tree differs from
  `7fcf00f04ae2` refutes Finding 1's content-equivalence claim.
- A board FIX note for the subject row refutes Finding 4's brief-level
  first-try reading (E7 labelled B for exactly this reason).
- A git2 LANDED second at 2026-12-12T02:12:49Z-02:13:47Z outside the
  enumerated order would refute the "identical order" reading in E8 (commit
  order itself is M and stands regardless).

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | tool: git replay this run (25 commit window, subject resolve/ancestor/stat, branch-ref absence, gap/median arithmetic) at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` | 2026-12-12 | `git log/show/for-each-ref` outputs quoted in E2/E6/E8/E9 | tool (60d) |
| S2 | method: landed subject file, this seat this row (prior-cohort audit, READY form at lines 241-247) | 2026-12-12 | `studies/git38-claimland-landing-1212.md`, commit `7fcf00f04ae2` | method (2y) |
| S3 | method: wave-25 gate-leg precedent (01:27Z wave, pair-by-row-id rule) | 2026-12-12 | `studies/git37-wave25-landing-1212.md` | method (2y) |
| S4 | tool: lander-mirror gate (`decide()` proof set, lines 110-159) | 2026-12-09 | `superleader/land_gate.py` | tool (60d) |
| S5 | method: predecessor carrier for this seat's earlier row (filing encoding) | 2026-12-12 | `studies/own-claim-land-wave18-1210.md` | method (2y) |
| S6 | method: READY-to-LANDED latency bounds (brackets, no fabricated median) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2y) |
| S7 | method: filing-to-claim latency snapshot discipline | 2026-12-11 | `studies/filing-claim-latency-1210.md` | method (2y) |
| S8 | tool: study freshness checker (tool 60d / method 2y rule applied here) | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) |
| S9 | tool: fill24 brief cohort list (24 LANDED seconds, wave window, probe, round-2 flags; tier B throughout) | 2026-12-12 | row `t_261212022436e33d99` (board-side, B) | tool (60d) |

9 dated sources; tool sources S1, S4, S8, S9 within 60 days of 2026-12-12,
method sources S2, S3, S5-S7 within 2 years. Hub note seconds
(claim/SEEN/READY, git2 LANDED) are NIC wherever graded above; nothing
hub-side was re-measured in this clone and no number above rests on an
invented timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave25-landing-1212.md`
  must be >= 5 (exact count on the READY line below).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave25-landing-1212.md` exits 0.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; last line on READY).
- `git status` shows only this studies file added by this row.

## READY

READY: branch `burst/t_261212022436e33d99`, sha on this commit (see row note);
only `studies/git38-wave25-landing-1212.md` added. CHECK (checker sub-agent):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 78 (>=5); freshness
exit 0 (`dated=10 oldest=2026-12-09 reference=2026-12-12`); stage arithmetic
1186/198/1384 s and cohort medians 211 s / 198 s recomputed, all match;
full suite last line:
`5069 passed, 4 skipped, 309 xfailed in 264.09s (0:04:24)`.

## FILES

- studies/git38-wave25-landing-1212.md (new; only file changed on this branch)
