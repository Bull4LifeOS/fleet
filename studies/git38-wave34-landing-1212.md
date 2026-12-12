# git38 wave34 landing at 05:14:37Z: filed-to-LANDED 2611 s, commit-to-LANDED 194 s, 12th of 16 enumerated

Slug: `git38-wave34-landing-1212` · Date: 2026-12-12 · Seat: git38 · Row: t_26121205211374c3ed
Subject row: t_26121204310683ef02 (git38, fill22; landed file
`studies/git38-wave32-landing-1212.md`, done 2026-12-12T05:14:37Z per fill16b
brief allocation); this fill16b study audits that landing.

FILES: studies/git38-wave34-landing-1212.md (new, this study only)

Stand-down (Done-when 0): `studies/git38-wave34-landing-1212.md` was absent before
this file was written (2026-12-12; brief CHECK red first: no such file) — not
landed first from another row.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does
not exist in this checkout (measured 2026-12-12: `tools/` holds
`study_freshness_check.py`, no `test_study_door.py`), so per in-tree precedent
(`studies/git38-wave32-landing-1212.md:14-20`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** Audit git38's just-landed row `t_26121204310683ef02` (done
  2026-12-12T05:14:37Z per fill16b brief): its note chain (claim/SEEN/mirror ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, then >=5 dated sources + a ranked
  conclusion (first = do first). Verify the landed sha yourself; never invent
  numbers.
- **BEST:** Extend, do not rebuild. The subject's own landed file
  `studies/git38-wave32-landing-1212.md` (2026-12-12) already settled this
  seat's prior landing (commit->LANDED 149 s, 4th of 22 enumerated, offset
  rising by wave position); `superleader/land_gate.py` (2026-12-09) is the
  gate a lander mirrors. This study adds only the subject row's own
  05:09-05:15Z wave landing and its position in that wave — a new cohort
  point, not a rewrite of the frozen file.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer
  2026-12-12T00:52:54-05:00 = 2026-12-12T05:52:54Z). Subject commit
  `cb972cfde3cfdacc1528001e4fb4097cd62bf6cb` (2026-12-12T05:11:23Z) names seat
  git38 + subject row, adds exactly the landed subject file (298 insertions,
  1 file), is an ancestor of HEAD. Filing 2026-12-12T04:31:06Z from the
  row-id encoding. Brief-supplied (tier B): LANDED second
  2026-12-12T05:14:37Z, allocated wave window 2026-12-12T05:13:55Z-05:14:52Z,
  leader probe 2026-12-12T05:20:55Z OPEN=0. Claim/SEEN/mirror/READY-note
  instants survive nowhere in this clone and stay brackets.
- **PLAN:** (1) stand-down check (above); (2) replay subject commit in git
  (resolve, ancestor, subject, files, UTC conversion) and confirm squash
  content; (3) map all 16 brief-allocated rows to commit times; (4) recompute
  every delta with stdlib `datetime`, per position, never pooled; (5) checker
  sub-agent runs brief CHECK, freshness and full suite.
- **DONE-10/10:** one new file `studies/git38-wave34-landing-1212.md`;
  evidence table with row ids + timestamps and a tier per timestamp; >=5
  dated in-threshold sources; ranked conclusion with winner first; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `git status` shows only
  this file added by this row (pre-existing harness `opencode.json` edit
  predates this row, not committed by this row); full suite green.

## Question

The subject row's own file froze before its own landing existed, as its
predecessors did. Where did its 2611 s (filing -> LANDED) go, leg by leg —
and is its 194 s commit->LANDED tail seat work, or the lander's flip cadence
at its wave position? Definitions: filing = row-id encoded time;
claim/SEEN/READY = hub notes (not stored in this clone); landed commit = git
commit time; LANDED note = board timestamp (brief-supplied).

Freeze times (stated once, never pooled): git commit window for the 16
allocated rows 2026-12-12T05:09:36Z-05:12:04Z (148 s, tier M); hub flip
window for the 25 landed rows in the brief intent
2026-12-12T05:13:55Z-05:14:52Z (57 s, tier B; the 16 allocated flips span
that same window, first git43 05:13:55Z, last git49 05:14:52Z); leader probe
2026-12-12T05:20:55Z OPEN=0 for the 16 allocated seats (tier B); this replay
at HEAD `7b37e40f` on 2026-12-12 (tier M).

Other open rows at that freeze (brief, tier B, context only — not measured
here): 35 READY rows still await verdicts; git15 row `t_261210102432740d25`
re-offered todo by site 2026-12-12T05:13:35Z (pause ask stands; FIX closed,
fleet main `3adb381`) — evidence only; HELP-blocked 7 still blocked (git41
seat below has a blocked row separate from its landed one audited here — for
git38's subject row no separate blocked row is stated).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git38-wave32-landing-1212.md` (git38, 2026-12-12) | The subject row's own landed file: prior-wave audit, READY form at lines 286-294, commit->LANDED 149 s by position | It froze before the subject row itself landed at 2026-12-12T05:14:37Z; this study supplies that landing |
| `studies/git38-wave29-landing-1212.md` (git38, 2026-12-12) | The landing before that: commit->LANDED 233 s by position | Two cohorts back; does not audit the subject row |
| `studies/git38-wave25-landing-1212.md` (git38, 2026-12-12) | Gap-split discipline and span-difference rule for this seat's earlier rows | Three cohorts back; does not audit the subject row |
| `studies/ready-to-landed-latency-1210.md` (2026-12-10) | Provable READY->LANDED bounds; never fabricate a median | Applied here as brackets, tier-labelled |
| `superleader/land_gate.py` (2026-12-09) | `decide()` proof set: newest READY, sha prefix-match, SEEN in window, no later FIX | Mirror only; no `burst_lander` code in clone, so hub legs stay NIC |

## Evidence table — subject row note chain

Tiers: **M** = measured in git/code this round (2026-12-12); **B** =
brief/hub-stated 2026-12-12, not re-measurable in clone; **NIC** = not in
clone; **D** = derived by stdlib `datetime` this round.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_26121204310683ef02` -> 04:31:06) | 2026-12-12T04:31:06Z | M (encoding) | Filing instant; left bracket for claim/SEEN/mirror/READY | Claim instant |
| E2 | Landed commit `cb972cfde3cfdacc1528001e4fb4097cd62bf6cb`, subject names git38 + subject row, adds `studies/git38-wave32-landing-1212.md` only (298 insertions, 1 file); ancestor of HEAD `7b37e40f` | 2026-12-12T05:11:23Z | M (`git show -s/--stat`, `merge-base --is-ancestor`) | Squash content landed; pair by row id, never by clock | Hub READY/SEEN seconds — git carries no notes |
| E3 | LANDED note for subject row (done_at) | 2026-12-12T05:14:37Z | B | commit->LANDED = 194 s (D); position 12th of 16 enumerated (D) | Git identity — pairing rests on E2's row id |
| E4 | Claim, SEEN, BURST/mirror, final READY instants (incl. any brief mirror lag for this row) | unknown, inside (E1, E2) | NIC (rule form M, `land_gate.py` proof set) | Nothing alone | Their occurrence/seconds; brackets only (stage table below) |
| E5 | READY form inside landed file: `READY: branch burst/t_26121204310683ef02, sha on this commit (see row note)` + suite line `5069 passed, 4 skipped, 309 xfailed` (file lines 286-294) | file lines 286-294 | M (file content) | A READY text existed in the landed carrier; branch name survives | The READY note's hub second or by whom — board-side (B) |
| E6 | Original branch ref `burst/t_26121204310683ef02` absent (`git for-each-ref refs/heads/burst/` lists no `04310683ef02`, 2026-12-12) | measured 2026-12-12 | M (absence) | Byte-level squash equivalence to the agent-branch commit is unverifiable here | Content equivalence — that is E2, claimed, never sha identity |
| E7 | First-try status: the fill16b brief flags no FIX round for git38's subject row (its separate-row notes concern git41's blocked row and git15's closed FIX `3adb381`, neither is this row); landed file carries a single READY (E5), no FIX text for this row | 2026-12-12 | B (absence in brief) + M (file) | First-try landing at brief level | Board-note level: a hub FIX note would refute; none in clone |
| E8 | Cohort commits: 16 allocated commits 2026-12-12T05:09:36Z-05:12:04Z (148 s, M); broader git segment in that window holds 27 commits from git43's commit (fill11 wave33 + fill16 wave31 + fill22 wave32 + SL-PLAN interleaved, M), while the brief intent counts 25 landed rows with done_at in 2026-12-12T05:13:55Z-05:14:52Z (B) — three different denominators | 2026-12-12 | M (commits) + B (counts) | Subject is 12th of 16 enumerated (LANDED and commits agree in order); 20th of 27 segment commits from 05:09:36Z | The other flips' commit->LANDED offsets (seconds NIC for the unenumerated) |
| E9 | Cohort offset shape: LANDED flips span 57 s while the 16 allocated commits span 148 s, so offsets FALL by position from 259 s (position 1) to 168 s (position 16), pooled median 207 s (D); LANDED gaps median 3 s, max 11 s, commit gaps median 5 s, max 60 s (git43 -> git44) | 2026-12-12 | M+B, D | Final leg is lander-cadence-shaped, not seat work; subject 194 s = its position-12 value, after the 207-208 s plateau (positions 3-9). Same sign rule as wave32 (span difference here -91 s; wave32 was +12 s) | Any single pooled median (207 s misstates position 1 by 52 s and the subject by 13 s) |

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> mirror -> READY | 04:31:06Z -> unknown in (E1, E2) | bracket 0-2417 s | D (E4) |
| final READY -> landed commit | READY in (E1, E2] -> 05:11:23Z | bracket 0-2417 s | D |
| final READY -> LANDED note | READY in (E1, E2] -> 05:14:37Z | bracket 194-2611 s | D (E2/E3/E4) |
| landed commit -> LANDED note | 05:11:23Z -> 05:14:37Z | 194 s (7.4% of total, D) | M+B |
| filing -> landed commit | 04:31:06Z -> 05:11:23Z | 2417 s = 40m17s | D |
| **filing -> LANDED (total)** | 04:31:06Z -> 05:14:37Z | **2611 s = 43m31s** | D |

## Wave position — 16 enumerated LANDED seconds

All LANDED seconds tier B (fill16b brief allocation, 2026-12-12); commit
seconds tier M (git replay, 2026-12-12); gaps computed 2026-12-12. Commit
order and LANDED order are identical for the 16 enumerated rows, so position
is stated "of 16 enumerated" separately from the segment counts in E8.

| Pos (of 16) | Seat | Commit (M) | LANDED (B) | Offset (s) |
|---|---|---|---|---|
| 1 | git43 | 2026-12-12T05:09:36Z | 2026-12-12T05:13:55Z | 259 |
| 2 | git44 | 2026-12-12T05:10:36Z | 2026-12-12T05:14:06Z | 210 |
| 3 | git14 | 2026-12-12T05:10:41Z | 2026-12-12T05:14:09Z | 208 |
| 4 | git48 | 2026-12-12T05:10:43Z | 2026-12-12T05:14:11Z | 208 |
| 5 | git42 | 2026-12-12T05:10:45Z | 2026-12-12T05:14:13Z | 208 |
| 6 | git16 | 2026-12-12T05:10:50Z | 2026-12-12T05:14:18Z | 208 |
| 7 | git46 | 2026-12-12T05:10:53Z | 2026-12-12T05:14:20Z | 207 |
| 8 | git47 | 2026-12-12T05:10:58Z | 2026-12-12T05:14:25Z | 207 |
| 9 | git50 | 2026-12-12T05:11:01Z | 2026-12-12T05:14:28Z | 207 |
| 10 | git37 | 2026-12-12T05:11:18Z | 2026-12-12T05:14:32Z | 194 |
| 11 | git36 | 2026-12-12T05:11:21Z | 2026-12-12T05:14:34Z | 193 |
| **12** | **git38 (subject)** | **2026-12-12T05:11:23Z** | **2026-12-12T05:14:37Z** | **194** |
| 13 | git45 | 2026-12-12T05:11:43Z | 2026-12-12T05:14:41Z | 178 |
| 14 | git33 | 2026-12-12T05:11:51Z | 2026-12-12T05:14:46Z | 175 |
| 15 | git41 | 2026-12-12T05:11:54Z | 2026-12-12T05:14:48Z | 174 |
| 16 | git49 | 2026-12-12T05:12:04Z | 2026-12-12T05:14:52Z | 168 |

Commit gaps (16 allocated, D): median 5 s, max 60 s (git43 -> git44).
LANDED gaps (16 enumerated, D): median 3 s, min 2 s, max 11 s (git43 ->
git44) — the widest commit gap produces the widest offset fall (259 s ->
210 s) because the flips were compressed into 57 s against a 148 s commit
spread. Wave32's shape was the mirror (54 s flips vs 42 s commits, offsets
rising 149 s -> 161 s); the rule is the span difference, not a fixed
direction.

## Findings

1. **The landed sha verifies by row id, and its content is the subject file
   (E2/E6).** `cb972cfde3cf` exists on main-line HEAD, names git38 + subject
   row, and adds exactly `studies/git38-wave32-landing-1212.md`. Byte-level
   squash equivalence to the agent branch is unverifiable here because the
   branch ref is absent (E6) — claim content-level equivalence, never sha
   identity, exactly as the predecessor file ruled for its own subject row.
2. **The subject's 194 s tail is lander cadence at position 12, not seat
   latency (E9).** Offsets fall from 259 s at position 1 (a 60 s commit gap
   before position 2 compressed to an 11 s flip gap) through a 207-208 s
   plateau at positions 3-9, then step down to 193-194 s at positions
   10-12 and 168-178 s at positions 13-16, because the flip span (57 s)
   is 91 s shorter than the commit span (148 s). The pooled median
   (207 s) is the plateau value wearing a wave-wide label — it misstates
   the subject by 13 s and position 1 by 52 s.
3. **READY->LANDED remains a bracket with a measured floor (E4).** READY
   precedes the landed commit, so the leg is provably 194-2611 s for this
   row (D). The claim/SEEN/mirror/READY instants have no clock in this
   clone; the landed file's own READY text (E5) proves the form, not the
   hub second, and any mirror lag for this row hides inside the same
   bracket (no brief-404 is stated for this row). Any sentence of the form
   "SEEN at HH:MM:SS" for this row would invent data.
4. **First-try at brief level (E7).** The fill16b brief flags no FIX round
   for this row; the landed carrier holds one READY and no FIX text. The
   brief's blocked-row (git41) and git15-FIX notes concern other seats/rows.
   Label it brief-level (B), never board-verified.
5. **Enumeration is not the wave (E8).** Git shows 27 commits from
   2026-12-12T05:09:36Z to 05:12:04Z plus git7's commit one step earlier;
   the allocation enumerates 16 LANDED seconds and the brief intent counts
   25 landed rows in the same flip window. So "12th" is correct only as
   "12th of 16 enumerated" (and 20th of 27 segment commits). Commit order
   = LANDED order for the 16, which is a measured fact, not an assumption.
6. **Meta: the audit target was itself a landing audit (E2).** The landed
   file audited this seat's prior row and froze before its own landing;
   this fill16b study is the next cohort point on the same seat, not a
   rewrite. Its commit->LANDED tail moved 198 s -> 233 s -> 149 s -> 194 s
   across the seat's successive waves (2026-12-12) while its
   filing->commit wait moved per batch (stage table) — the tail follows
   the wave's span difference and base cadence, never seat speed.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** latency explained,
**C2** replayability (a second reader derives the same legs), **C3** cost
(5 = note habit today), **C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Report commit->LANDED by wave position with the span difference, never pooled: quote floor and fall (here 259 s at position 1 falling to 168 s at position 16, because flips span 57 s vs commits 148 s; wave32 rose the other way)** | 5 | 5 | 5 | 5 | **20** |
| 2 | Publish READY->commit and commit->LANDED as separate stamped legs on the READY row | 5 | 5 | 5 | 5 | **20** |
| 3 | Verify squash landings by git content (message seat/row + 1-file diff + ancestor), noting when the agent branch ref is absent | 5 | 5 | 4 | 5 | 19 |
| 4 | State positions against their denominator ("12th of 16 enumerated", "20th of 27 segment commits", "of 25 landed rows") and name the unenumerated rows | 4 | 5 | 5 | 5 | 19 |
| 5 | Bracket missing claim/SEEN/mirror/READY clocks between filing and commit, with the commit-proved floor (here >= 194 s) | 4 | 5 | 4 | 5 | 18 |
| 6 | Label first-try by level (brief allocation B vs board notes); never upgrade B to fact | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 explains
numbers already being quoted today, rule 2 needs the next READY note).**
DO THIS FIRST: the next landing-wave report quotes commit->LANDED offsets
against wave position with the flip-minus-commit span difference (here
259 s at position 1 falling to 168 s at position 16, span difference
-91 s; wave32 ran +12 s and rose 149 s -> 161 s), because a pooled median
for this wave (207 s) misstates the subject's tail by 13 s, position 1
by 52 s, and hides the sign of the shape. Rule 2 follows on the next
READY note: stamp final READY, lander commit and LANDED-note instants as
three separate legs.

## What would refute

- A hub note for `t_26121204310683ef02` with claim/SEEN/mirror/READY outside
  [2026-12-12T04:31:06Z, 2026-12-12T05:11:23Z] refutes E1/E2 as brackets.
- A subject LANDED note at any instant other than 2026-12-12T05:14:37Z refutes
  E3 and the 194 s leg; the brief pins it and the monotonic offset fall
  corroborates its shape.
- A preserved agent-branch commit for the subject row whose tree differs from
  `cb972cfde3cf` refutes Finding 1's content-equivalence claim.
- A board FIX note for the subject row refutes Finding 4's brief-level
  first-try reading (E7 labelled B for exactly this reason).
- Enumerated LANDED seconds for the unallocated segment rows outside the
  05:13:55Z-05:14:52Z window would refute the "inside the window" reading
  in E8 (commit order itself is M and stands regardless).

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | tool: git replay this run (segment window, subject resolve/ancestor/stat, branch-ref absence, gap/median/offset arithmetic) at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` | 2026-12-12 | `git log/show/for-each-ref` outputs quoted in E2/E6/E8/E9 | tool (60d) |
| S2 | method: landed subject file, this seat this row (prior-wave audit, READY form at lines 286-294) | 2026-12-12 | `studies/git38-wave32-landing-1212.md`, commit `cb972cfde3cf` | method (2y) |
| S3 | method: predecessor carriers for this seat's earlier rows (filing encoding, gap discipline) | 2026-12-12 | `studies/git38-wave29-landing-1212.md`, `studies/git38-wave25-landing-1212.md`, `studies/git38-claimland-landing-1212.md` | method (2y) |
| S4 | tool: lander-mirror gate (proof set: newest READY, sha match, SEEN window, no later FIX) | 2026-12-09 | `superleader/land_gate.py` | tool (60d) |
| S5 | method: READY-to-LANDED latency bounds (brackets, no fabricated median) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2y) |
| S6 | method: filing-to-claim latency snapshot discipline | 2026-12-10 | `studies/filing-claim-latency-1210.md` | method (2y) |
| S7 | tool: study freshness checker (tool 60d / method 2y rule applied here) | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) |
| S8 | tool: fill16b brief cohort list (16 LANDED seconds, wave window, probe, other-open-rows; tier B throughout) | 2026-12-12 | row `t_26121205211374c3ed` (board-side, B) | tool (60d) |

8 dated sources; tool sources S1, S4, S7, S8 within 60 days of 2026-12-12,
method sources S2, S3, S5, S6 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY, the unenumerated LANDED seconds) are NIC
wherever graded above; nothing hub-side was re-measured in this clone and
no number above rests on an invented timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave34-landing-1212.md`
  must be >= 5 (exact count on the READY line below).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave34-landing-1212.md` exits 0.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; last line on READY).
- `git status` shows only this studies file added by this row.

## READY

READY: branch `burst/t_26121205211374c3ed`, sha on this commit (see row note);
only `studies/git38-wave34-landing-1212.md` added. CHECK (checker sub-agent):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 65 (>=5); freshness
exit 0 (`dated=9 oldest=2026-12-09 reference=2026-12-12`); stage arithmetic
2417/194/2611 s recomputed, all match;
full suite last line:
`5069 passed, 4 skipped, 309 xfailed in 162.54s (0:02:42)`.

## FILES

- studies/git38-wave34-landing-1212.md (new; only file changed on this branch)
