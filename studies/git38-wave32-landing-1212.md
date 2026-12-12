# git38 wave32 landing at 04:26:54Z: filed-to-LANDED 2745 s, commit-to-LANDED 149 s, 4th of 22 enumerated

Slug: `git38-wave32-landing-1212` · Date: 2026-12-12 · Seat: git38 · Row: t_26121204310683ef02
Subject row: t_261212034109382733 (git38, fill24b; landed file
`studies/git38-wave29-landing-1212.md`, done 2026-12-12T04:26:54Z per fill22
brief allocation); this fill22 study audits that landing.

FILES: studies/git38-wave32-landing-1212.md (new, this study only)

Stand-down (Done-when 0): `studies/git38-wave32-landing-1212.md` was absent before
this file was written (2026-12-12; brief CHECK red first: grep exit 2, no such
file) — not landed first from another row.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does
not exist in this checkout (measured 2026-12-12: `tools/` holds only
`study_freshness_check.py`), so per in-tree precedent
(`studies/git38-wave29-landing-1212.md:14-20`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** Audit git38's just-landed row `t_261212034109382733` (done
  2026-12-12T04:26:54Z per fill22 brief): its note chain (claim/SEEN/mirror ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, then >=5 dated sources + a ranked
  conclusion (first = do first). Verify the landed sha yourself; never invent
  numbers.
- **BEST:** Extend, do not rebuild. The subject's own landed file
  `studies/git38-wave29-landing-1212.md` (2026-12-12) already settled this
  seat's prior landing (commit->LANDED 233 s, 10th of 24 enumerated, offset
  declining by wave position); `superleader/land_gate.py` (2026-12-09) is the
  gate a lander mirrors. This study adds only the subject row's own 04:24-04:27Z
  wave landing and its position in that wave — a new cohort point, not a
  rewrite of the frozen file.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer
  2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z). Subject commit
  `43a710ae7098172071e5a13fbd2f074ab45f5104` (2026-12-12T04:24:25Z) names seat
  git38 + subject row, adds exactly the landed subject file (286 insertions,
  1 file), is an ancestor of HEAD. Filing 2026-12-12T03:41:09Z from the
  row-id encoding. Brief-supplied (tier B): LANDED second
  2026-12-12T04:26:54Z, allocated wave window 2026-12-12T04:26:47Z-04:27:41Z,
  leader probe 2026-12-12T04:30:34Z OPEN=0. Claim/SEEN/mirror/READY-note
  instants survive nowhere in this clone and stay brackets.
- **PLAN:** (1) stand-down check (above); (2) replay subject commit in git
  (resolve, ancestor, subject, files, UTC conversion) and confirm squash
  content; (3) map all 22 brief-allocated rows + the 3 other commits in the
  window (git8/git2/git9) to commit times; (4) recompute every delta with
  stdlib `datetime`, per position, never pooled; (5) checker sub-agent runs
  brief CHECK, freshness and full suite.
- **DONE-10/10:** one new file `studies/git38-wave32-landing-1212.md`;
  evidence table with row ids + timestamps and a tier per timestamp; >=5
  dated in-threshold sources; ranked conclusion with winner first; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `git status` shows only
  this file added by this row (pre-existing harness `opencode.json` edit
  predates this row, restored before commit); full suite green.

## Question

The subject row's own file froze before its own landing existed, as its
predecessors did. Where did its 2745 s (filing -> LANDED) go, leg by leg —
and is its 149 s commit->LANDED tail seat work, or the lander's flip cadence
at its wave position? Definitions: filing = row-id encoded time;
claim/SEEN/READY = hub notes (not stored in this clone); landed commit = git
commit time; LANDED note = board timestamp (brief-supplied).

Freeze times (stated once, never pooled): git commit wave
2026-12-12T04:24:18Z-04:25:00Z (42 s, 25 commits, tier M; the 22 allocated
span the same 42 s); hub flip window for the 22 allocated rows
2026-12-12T04:26:47Z-04:27:41Z (54 s, tier B; the fill22 intent states a
25-row done_at window with the same endpoints, whose other 3 flip seconds
are not enumerated in the allocation); leader probe 2026-12-12T04:30:34Z
OPEN=0 for the 22 allocated seats (tier B); this replay at HEAD `f4ea3047`
on 2026-12-12T04:53:05Z (tier M).

Other open rows at that freeze (brief, tier B, context only — not measured
here): 11 READY rows still await verdicts; fill16 rows: 16 claimed-stuck
BURST brief-404 (mirror lag) — for git38's subject row no brief-404 is
stated and its brief was readable to land, so any mirror lag for this row
sits inside the E4 bracket; git15 row: WORKFLOW-PATCH proof landed, FIX
closed (fleet main `3adb381`), orchestrator resume pending engine; HELP-blocked
7 still blocked (git13/21/28/29 seats have blocked rows separate from the
landed ones audited here — for git38's subject row no separate blocked row
is stated).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git38-wave29-landing-1212.md` (git38, 2026-12-12) | The subject row's own landed file: prior-wave audit, READY form at lines 274-282, commit->LANDED 233 s by position | It froze before the subject row itself landed at 2026-12-12T04:26:54Z; this study supplies that landing |
| `studies/git38-wave25-landing-1212.md` (git38, 2026-12-12) | The landing before that: commit->LANDED 198 s in its wave, gap-split discipline | Two cohorts back; does not audit the subject row |
| `studies/git38-claimland-landing-1212.md` (git38, 2026-12-12) | The seat's landing before that: commit `7fcf00f04ae2`, 198 s tail in its wave | Three cohorts back; does not audit the subject row |
| `studies/ready-to-landed-latency-1210.md` (2026-12-10) | Provable READY->LANDED bounds; never fabricate a median | Applied here as brackets, tier-labelled |
| `superleader/land_gate.py` (2026-12-09) | `decide()` proof set: newest READY, sha prefix-match, SEEN in window, no later FIX | Mirror only; no `burst_lander` code in clone, so hub legs stay NIC |

## Evidence table — subject row note chain

Tiers: **M** = measured in git/code this round (2026-12-12); **B** =
brief/hub-stated 2026-12-12, not re-measurable in clone; **NIC** = not in
clone; **D** = derived by stdlib `datetime` this round.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_261212034109382733` -> 03:41:09) | 2026-12-12T03:41:09Z | M (encoding) | Filing instant; left bracket for claim/SEEN/mirror/READY | Claim instant |
| E2 | Landed commit `43a710ae7098172071e5a13fbd2f074ab45f5104`, subject names git38 + subject row, adds `studies/git38-wave29-landing-1212.md` only (286 insertions, 1 file); ancestor of HEAD `f4ea3047` | 2026-12-12T04:24:25Z | M (`git show -s/--stat`, `merge-base --is-ancestor`) | Squash content landed; pair by row id, never by clock | Hub READY/SEEN seconds — git carries no notes |
| E3 | LANDED note for subject row (done_at) | 2026-12-12T04:26:54Z | B | commit->LANDED = 149 s (D); position 4th of 22 enumerated (D) | Git identity — pairing rests on E2's row id |
| E4 | Claim, SEEN, BURST/mirror, final READY instants (incl. any brief mirror lag for this row) | unknown, inside (E1, E2) | NIC (rule form M, `land_gate.py` proof set) | Nothing alone | Their occurrence/seconds; brackets only (stage table below) |
| E5 | READY form inside landed file: `READY: branch burst/t_261212034109382733, sha on this commit (see row note)` + suite line `5069 passed, 4 skipped, 309 xfailed` (file lines 274-282) | file lines 274-282 | M (file content) | A READY text existed in the landed carrier; branch name survives | The READY note's hub second or by whom — board-side (B) |
| E6 | Original branch ref `burst/t_261212034109382733` absent (`git for-each-ref` empty for `034109382733`, 2026-12-12) | measured 2026-12-12 | M (absence) | Byte-level squash equivalence to the agent-branch commit is unverifiable here | Content equivalence — that is E2, claimed, never sha identity |
| E7 | First-try status: the fill22 brief flags no FIX round for git38's subject row (its separate-row notes concern git13/28/29 blocked rows and git15's closed FIX `3adb381`, neither is this row); landed file carries a single READY (E5), no FIX text for this row | 2026-12-12 | B (absence in brief) + M (file) | First-try landing at brief level | Board-note level: a hub FIX note would refute; none in clone |
| E8 | Cohort commits in window: 25 commits 2026-12-12T04:24:18Z-04:25:00Z (42 s, M); the 3 not in the fill22 allocation are git8 `f3920975ff9d` (row `t_261212035314ef4d4a`, 04:24:37Z), git2 `cf2d564018d6` (row `t_2612120351486f3969`, 04:24:40Z), git9 `ab61862c2769` (row `t_261212035314a0cd39`, 04:24:41Z), whose LANDED seconds are not enumerated | 2026-12-12 | M (commits) + B (count 25) | Subject is 4th of 22 enumerated (LANDED) and 4th of 25 commits (git); commit order = LANDED order for the 22 (D) | The 3 interleaved rows' commit->LANDED offsets (seconds NIC) |
| E9 | Cohort offset shape: LANDED flips span 54 s while the 22 allocated commits span 42 s, so offsets RISE by position from 149 s (positions 1-4) to 161 s (position 22), pooled median 156.5 s (D); LANDED gaps median 2 s, max 6 s (git44 -> git26), commit gaps median 2 s | 2026-12-12 | M+B, D | Final leg is lander-cadence-shaped, not seat work; subject 149 s = its position-4 value, the early-wave floor. Opposite sign to wave29 (declining 233 -> 200 s), same cause: span difference | Any single pooled median (156.5 s describes no position; misstates position 4 by 7.5 s and position 22 by 4.5 s) |

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> mirror -> READY | 03:41:09Z -> unknown in (E1, E2) | bracket 0-2596 s | D (E4) |
| final READY -> landed commit | READY in (E1, E2] -> 04:24:25Z | bracket 0-2596 s | D |
| final READY -> LANDED note | READY in (E1, E2] -> 04:26:54Z | bracket 149-2745 s | D (E2/E3/E4) |
| landed commit -> LANDED note | 04:24:25Z -> 04:26:54Z | 149 s (5.4% of total, D) | M+B |
| filing -> landed commit | 03:41:09Z -> 04:24:25Z | 2596 s = 43m16s | D |
| **filing -> LANDED (total)** | 03:41:09Z -> 04:26:54Z | **2745 s = 45m45s** | D |

Batch check (D, filing encoding): the 16 rows filed
2026-12-12T03:40:42Z-03:41:19Z (the subject's batch) took 2596-2654 s
filing->commit; git11/git12/git44/git45 filed 03:16:22Z-03:16:39Z took
4064-4114 s; git31 filed 03:23:50Z took 3637 s; git29 filed 03:51:55Z took
1981 s. The commit->LANDED leg ignores these batch waits entirely (E9) —
it starts at the commit, not the filing.

## Wave position — 22 enumerated LANDED seconds + the 3 interleaved commits

All LANDED seconds tier B (fill22 brief allocation, 2026-12-12); commit
seconds tier M (git replay, 2026-12-12); gaps computed 2026-12-12. Commit
order and LANDED order are identical for the 22 enumerated rows, and the
3 interleaved commits (git8 04:24:37Z, git2 04:24:40Z, git9 04:24:41Z) sit
at commit positions 11, 13, 14 of 25 with no enumerated LANDED second, so
positions are stated "of 22 enumerated" (LANDED) and "of 25 commits" (git)
separately.

| Pos (of 22) | Seat | Commit (M) | LANDED (B) | Offset (s) |
|---|---|---|---|---|
| 1 | git32 | 2026-12-12T04:24:18Z | 2026-12-12T04:26:47Z | 149 |
| 2 | git28 | 2026-12-12T04:24:20Z | 2026-12-12T04:26:49Z | 149 |
| 3 | git45 | 2026-12-12T04:24:23Z | 2026-12-12T04:26:52Z | 149 |
| **4** | **git38 (subject)** | **2026-12-12T04:24:25Z** | **2026-12-12T04:26:54Z** | **149** |
| 5 | git31 | 2026-12-12T04:24:27Z | 2026-12-12T04:26:57Z | 150 |
| 6 | git39 | 2026-12-12T04:24:28Z | 2026-12-12T04:26:59Z | 151 |
| 7 | git13 | 2026-12-12T04:24:30Z | 2026-12-12T04:27:01Z | 151 |
| 8 | git43 | 2026-12-12T04:24:31Z | 2026-12-12T04:27:03Z | 152 |
| 9 | git49 | 2026-12-12T04:24:33Z | 2026-12-12T04:27:07Z | 154 |
| 10 | git50 | 2026-12-12T04:24:35Z | 2026-12-12T04:27:09Z | 154 |
| 11 | git44 | 2026-12-12T04:24:38Z | 2026-12-12T04:27:14Z | 156 |
| 12 | git26 | 2026-12-12T04:24:43Z | 2026-12-12T04:27:20Z | 157 |
| 13 | git11 | 2026-12-12T04:24:45Z | 2026-12-12T04:27:22Z | 157 |
| 14 | git40 | 2026-12-12T04:24:46Z | 2026-12-12T04:27:25Z | 159 |
| 15 | git30 | 2026-12-12T04:24:48Z | 2026-12-12T04:27:27Z | 159 |
| 16 | git27 | 2026-12-12T04:24:50Z | 2026-12-12T04:27:29Z | 159 |
| 17 | git46 | 2026-12-12T04:24:52Z | 2026-12-12T04:27:31Z | 159 |
| 18 | git25 | 2026-12-12T04:24:53Z | 2026-12-12T04:27:33Z | 160 |
| 19 | git35 | 2026-12-12T04:24:55Z | 2026-12-12T04:27:35Z | 160 |
| 20 | git29 | 2026-12-12T04:24:56Z | 2026-12-12T04:27:37Z | 161 |
| 21 | git12 | 2026-12-12T04:24:58Z | 2026-12-12T04:27:39Z | 161 |
| 22 | git23 | 2026-12-12T04:25:00Z | 2026-12-12T04:27:41Z | 161 |
| — | git8/git2/git9 (interleaved commits 11/13/14 of 25) | 2026-12-12T04:24:37Z/04:24:40Z/04:24:41Z | not enumerated | NIC |

Commit gaps (22 allocated, D): median 2 s, max 5 s (git44 -> git26).
LANDED gaps (22 enumerated, D): median 2 s, min 2 s, max 6 s (git44 ->
git26) — the widest flip gap lands on the widest commit gap, and the
cumulative 12 s span difference (54 s flips vs 42 s commits) is exactly
the 149 s -> 161 s offset rise. Wave29's shape was the mirror (66 s flips
vs 98 s commits, offsets falling 233 s -> 200 s); the rule is the span
difference, not a fixed direction.

## Findings

1. **The landed sha verifies by row id, and its content is the subject file
   (E2/E6).** `43a710ae7098` exists on main-line HEAD, names git38 + subject
   row, and adds exactly `studies/git38-wave29-landing-1212.md`. Byte-level
   squash equivalence to the agent branch is unverifiable here because the
   branch ref is absent (E6) — claim content-level equivalence, never sha
   identity, exactly as the predecessor file ruled for its own subject row.
2. **The subject's 149 s tail is the early-wave lander floor, not seat
   latency (E9).** Positions 1-4 all land 149 s after their commits; the
   subject at position 4 sits on that floor. Offsets then rise monotonically
   to 161 s at position 22 because the flip span (54 s) exceeds the commit
   span (42 s) by 12 s. The pooled median (156.5 s) is therefore a
   mid-wave number wearing a wave-wide label — and this wave's rise is the
   exact mirror of wave29's fall (233 s -> 200 s, span difference -32 s).
3. **READY->LANDED remains a bracket with a measured floor (E4).** READY
   precedes the landed commit, so the leg is provably 149-2745 s for this
   row (D). The claim/SEEN/mirror/READY instants have no clock in this
   clone; the landed file's own READY text (E5) proves the form, not the
   hub second, and any mirror lag for this row hides inside the same
   bracket (no brief-404 is stated for this row; the fill16 cohort's 404s
   are a separate, brief-level fact). Any sentence of the form "SEEN at
   HH:MM:SS" for this row would invent data.
4. **First-try at brief level (E7).** The fill22 brief flags no FIX round
   for this row; the landed carrier holds one READY and no FIX text. The
   brief's blocked-row (git13/28/29) and git15-FIX notes concern other
   seats/rows. Label it brief-level (B), never board-verified.
5. **Enumeration is not the wave (E8).** Git shows 25 commits in the 42 s
   window; the allocation enumerates 22 LANDED seconds. The 3 interleaved
   commits (git8 `f3920975ff9d`, git2 `cf2d564018d6`, git9 `ab61862c2769`)
   have no enumerated LANDED second, so "4th" is correct only as "4th of
   22 enumerated" (and 4th of 25 commits). The intent's 25-row done_at
   window has the same endpoints (04:26:47Z-04:27:41Z) as the enumerated
   22, consistent with interleaved flips inside the window but not
   attributed here, because their seconds are NIC.
6. **Meta: the audit target was itself a landing audit (E2).** The landed
   file audited this seat's prior row and froze before its own landing;
   this fill22 study is the next cohort point on the same seat, not a
   rewrite. Its commit->LANDED tail moved 198 s (2026-12-12T02:10:24Z wave)
   -> 233 s (2026-12-12T03:29:11Z wave) -> 149 s (this wave) while its
   filing->commit wait moved per batch (stage table) — the tail follows
   the wave's span difference and base cadence, never seat speed.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** latency explained,
**C2** replayability (a second reader derives the same legs), **C3** cost
(5 = note habit today), **C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Report commit->LANDED by wave position with the span difference, never pooled: quote floor and rise (here 149 s at positions 1-4 rising to 161 s at position 22, because flips span 54 s vs commits 42 s; wave29 fell the other way)** | 5 | 5 | 5 | 5 | **20** |
| 2 | Publish READY->commit and commit->LANDED as separate stamped legs on the READY row | 5 | 5 | 5 | 5 | **20** |
| 3 | Verify squash landings by git content (message seat/row + 1-file diff + ancestor), noting when the agent branch ref is absent | 5 | 5 | 4 | 5 | 19 |
| 4 | State positions against their denominator ("4th of 22 enumerated", "4th of 25 commits") and name the unenumerated interleaved rows | 4 | 5 | 5 | 5 | 19 |
| 5 | Bracket missing claim/SEEN/mirror/READY clocks between filing and commit, with the commit-proved floor (here >= 149 s) | 4 | 5 | 4 | 5 | 18 |
| 6 | Label first-try by level (brief allocation B vs board notes); never upgrade B to fact | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 explains
numbers already being quoted today, rule 2 needs the next READY note).**
DO THIS FIRST: the next landing-wave report quotes commit->LANDED offsets
against wave position with the flip-minus-commit span difference (here
149 s early-wave rising to 161 s at position 22, span difference +12 s;
wave29 ran -32 s and fell 233 s -> 200 s), because a pooled median for
this wave (156.5 s) misstates every seat's tail and hides the sign of the
shape. Rule 2 follows on the next READY note: stamp final READY, lander
commit and LANDED-note instants as three separate legs.

## What would refute

- A hub note for `t_261212034109382733` with claim/SEEN/mirror/READY outside
  [2026-12-12T03:41:09Z, 2026-12-12T04:24:25Z] refutes E1/E2 as brackets.
- A subject LANDED note at any instant other than 2026-12-12T04:26:54Z refutes
  E3 and the 149 s leg; the brief pins it and the position-1-to-4 floor
  corroborates its shape.
- A preserved agent-branch commit for the subject row whose tree differs from
  `43a710ae7098` refutes Finding 1's content-equivalence claim.
- A board FIX note for the subject row refutes Finding 4's brief-level
  first-try reading (E7 labelled B for exactly this reason).
- Enumerated LANDED seconds for git8/git2/git9 outside the 04:26:47Z-04:27:41Z
  window would refute the "inside the window" reading in E8 (commit order
  itself is M and stands regardless).

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | tool: git replay this run (25-commit window, subject resolve/ancestor/stat, branch-ref absence, gap/median/offset arithmetic) at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` | 2026-12-12 | `git log/show/for-each-ref` outputs quoted in E2/E6/E8/E9 | tool (60d) |
| S2 | method: landed subject file, this seat this row (prior-wave audit, READY form at lines 274-282) | 2026-12-12 | `studies/git38-wave29-landing-1212.md`, commit `43a710ae7098` | method (2y) |
| S3 | method: predecessor carriers for this seat's earlier rows (filing encoding, gap discipline) | 2026-12-12 | `studies/git38-wave25-landing-1212.md`, `studies/git38-claimland-landing-1212.md` | method (2y) |
| S4 | tool: lander-mirror gate (proof set: newest READY, sha match, SEEN window, no later FIX) | 2026-12-09 | `superleader/land_gate.py` | tool (60d) |
| S5 | method: READY-to-LANDED latency bounds (brackets, no fabricated median) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2y) |
| S6 | method: filing-to-claim latency snapshot discipline | 2026-12-10 | `studies/filing-claim-latency-1210.md` | method (2y) |
| S7 | tool: study freshness checker (tool 60d / method 2y rule applied here) | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) |
| S8 | tool: fill22 brief cohort list (22 LANDED seconds, wave window, probe, other-open-rows; tier B throughout) | 2026-12-12 | row `t_26121204310683ef02` (board-side, B) | tool (60d) |

8 dated sources; tool sources S1, S4, S7, S8 within 60 days of 2026-12-12,
method sources S2, S3, S5, S6 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY, the 3 interleaved LANDED seconds) are NIC
wherever graded above; nothing hub-side was re-measured in this clone and
no number above rests on an invented timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave32-landing-1212.md`
  must be >= 5 (exact count on the READY line below).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave32-landing-1212.md` exits 0.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; last line on READY).
- `git status` shows only this studies file added by this row.

## READY

READY: branch `burst/t_26121204310683ef02`, sha on this commit (see row note);
only `studies/git38-wave32-landing-1212.md` added. CHECK (checker sub-agent):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 72 (>=5); freshness
exit 0 (`dated=9 oldest=2026-12-09 reference=2026-12-12`); stage arithmetic
2596/149/2745 s recomputed, all match;
full suite last line:
`5069 passed, 4 skipped, 309 xfailed in 177.48s (0:02:57)`.

## FILES

- studies/git38-wave32-landing-1212.md (new; only file changed on this branch)
