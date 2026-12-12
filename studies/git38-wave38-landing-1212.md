# git38 wave38 landing at 06:29:27Z: filed-to-LANDED 4094 s, commit-to-LANDED 277 s, 3rd of 21 enumerated

Slug: `git38-wave38-landing-1212` · Date: 2026-12-12 · Seat: git38 · Row: t_2612120648097341e4
Subject row: t_26121205211374c3ed (git38, fill16b wave34; landed file
`studies/git38-wave34-landing-1212.md`, done 2026-12-12T06:29:27Z per fill21c
brief allocation); this fill21c study audits that landing.

FILES: studies/git38-wave38-landing-1212.md (new, this study only)

Stand-down (Done-when 0): `studies/git38-wave38-landing-1212.md` was absent before
this file was written (2026-12-12; brief CHECK red first: no such file, exit 2) — not
landed first from another row.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does
not exist in this checkout (measured 2026-12-12: `tools/` holds
`study_freshness_check.py`, no `test_study_door.py`), so per in-tree precedent
(`studies/git38-wave34-landing-1212.md:14-20`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** Audit git38's just-landed row `t_26121205211374c3ed` (done
  2026-12-12T06:29:27Z per fill21c brief): its note chain (claim/SEEN/mirror ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, then >=5 dated sources + a ranked
  conclusion (first = do first). Verify the landed sha yourself; never invent
  numbers.
- **BEST:** Extend, do not rebuild. The subject's own landed file
  `studies/git38-wave34-landing-1212.md` (2026-12-12) already settled this
  seat's prior landing (commit->LANDED 194 s, 12th of 16 enumerated, offsets
  falling by position); `superleader/land_gate.py` (2026-12-09) is the gate a
  lander mirrors. This study adds only the subject row's own 06:24-06:30Z wave
  landing and its position in that wave — a new cohort point, not a rewrite of
  the frozen file.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (committer
  2026-12-12T01:53:20-05:00 = 2026-12-12T06:53:20Z). Subject commit
  `dd541743f9ef975260c518f574629049bc233f52` (2026-12-12T06:24:50Z) names seat
  git38 + subject row, adds exactly the landed subject file (275 insertions,
  1 file), is an ancestor of HEAD. Filing 2026-12-12T05:21:13Z from the
  row-id encoding. Brief-supplied (tier B): LANDED second
  2026-12-12T06:29:27Z, allocation window 2026-12-12T06:29:22Z-06:30:23Z,
  leader probe 2026-12-12T06:47:42Z OPEN=0. Claim/SEEN/mirror/READY-note
  instants survive nowhere in this clone and stay brackets.
- **PLAN:** (1) stand-down check (above); (2) replay subject commit in git
  (resolve, ancestor, subject, files, UTC conversion) and confirm squash
  content; (3) map all 21 brief-allocated rows to commit times; (4) recompute
  every delta with stdlib `datetime`, per position, never pooled; (5) checker
  sub-agent runs brief CHECK, freshness and full suite.
- **DONE-10/10:** one new file `studies/git38-wave38-landing-1212.md`;
  evidence table with row ids + timestamps and a tier per timestamp; >=5
  dated in-threshold sources; ranked conclusion with winner first; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `git status` shows only
  this file added by this row (pre-existing harness `opencode.json` edit
  predates this row, not committed by this row); full suite green.

## Question

The subject row's own file froze before its own landing existed, as its
predecessors did. Where did its 4094 s (filing -> LANDED) go, leg by leg —
and is its 277 s commit->LANDED tail seat work, or the lander's flip cadence
at its wave position? Definitions: filing = row-id encoded time;
claim/SEEN/READY = hub notes (not stored in this clone); landed commit = git
commit time; LANDED note = board timestamp (brief-supplied).

Freeze times (stated once, never pooled): git commit window for the 21
allocated rows 2026-12-12T06:24:38Z-06:27:21Z (163 s, tier M); hub flip
window for the 21 allocated rows 2026-12-12T06:29:22Z-06:30:23Z (61 s, tier B;
first git24 06:29:22Z, last git6 06:30:23Z); leader probe
2026-12-12T06:47:42Z OPEN=0 for the 21 allocated seats (tier B); this replay
at HEAD `406e2828` on 2026-12-12 (tier M).

Other open rows at that freeze (brief, tier B, context only — not measured
here): claimed pool is mirror-lag BURST rows (fill16b/fill5b brief-404s); git15
row todo (resumed 2026-12-12T06:25:08Z spine, seat has not claimed yet) —
evidence only; HELP-blocked 7 still blocked (git21/git29/git41 seats have a
blocked row separate from the landed rows audited here — for git38's subject
row no separate blocked row is stated).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git38-wave34-landing-1212.md` (git38, 2026-12-12) | The subject row's own landed file: prior-wave audit, READY form at lines 265-271, commit->LANDED 194 s by position | It froze before the subject row itself landed at 2026-12-12T06:29:27Z; this study supplies that landing |
| `studies/git38-wave32-landing-1212.md` (git38, 2026-12-12) | The landing before that: commit->LANDED 149 s by position | Two cohorts back; does not audit the subject row |
| `studies/git38-wave29-landing-1212.md` (git38, 2026-12-12) | The landing before that: commit->LANDED 233 s by position | Three cohorts back; does not audit the subject row |
| `studies/ready-to-landed-latency-1210.md` (2026-12-10) | Provable READY->LANDED bounds; never fabricate a median | Applied here as brackets, tier-labelled |
| `superleader/land_gate.py` (2026-12-09) | `decide()` proof set: newest READY, sha prefix-match, SEEN in window, no later FIX | Mirror only; no `burst_lander` code in clone, so hub legs stay NIC |

## Evidence table — subject row note chain

Tiers: **M** = measured in git/code this round (2026-12-12); **B** =
brief/hub-stated 2026-12-12, not re-measurable in clone; **NIC** = not in
clone; **D** = derived by stdlib `datetime` this round.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_26121205211374c3ed` -> 05:21:13) | 2026-12-12T05:21:13Z | M (encoding) | Filing instant; left bracket for claim/SEEN/mirror/READY | Claim instant |
| E2 | Landed commit `dd541743f9ef975260c518f574629049bc233f52`, subject names git38 + subject row, adds `studies/git38-wave34-landing-1212.md` only (275 insertions, 1 file); ancestor of HEAD `406e2828` | 2026-12-12T06:24:50Z | M (`git show -s/--stat`, `merge-base --is-ancestor`) | Squash content landed; pair by row id, never by clock | Hub READY/SEEN seconds — git carries no notes |
| E3 | LANDED note for subject row (done_at) | 2026-12-12T06:29:27Z | B | commit->LANDED = 277 s (D); position 3rd of 21 enumerated (D) | Git identity — pairing rests on E2's row id |
| E4 | Claim, SEEN, BURST/mirror, final READY instants (incl. any brief mirror lag for this row) | unknown, inside (E1, E2) | NIC (rule form M, `land_gate.py` proof set) | Nothing alone | Their occurrence/seconds; brackets only (stage table below) |
| E5 | READY form inside landed file: `READY: branch burst/t_26121205211374c3ed, sha on this commit (see row note)` + suite line `5069 passed, 4 skipped, 309 xfailed` (file lines 265-271) | file lines 265-271 | M (file content) | A READY text existed in the landed carrier; branch name survives | The READY note's hub second or by whom — board-side (B) |
| E6 | Original branch ref `burst/t_26121205211374c3ed` absent (`git for-each-ref refs/heads/burst/` lists no `05211374c3ed`, 2026-12-12) | measured 2026-12-12 | M (absence) | Byte-level squash equivalence to the agent-branch commit is unverifiable here | Content equivalence — that is E2, claimed, never sha identity |
| E7 | First-try status: the fill21c brief flags no FIX round for git38's subject row (its separate-row notes concern git21/git29/git41 blocked rows and git15's todo row, neither is this row); landed file carries a single READY (E5), no FIX text for this row | 2026-12-12 | B (absence in brief) + M (file) | First-try landing at brief level | Board-note level: a hub FIX note would refute; none in clone |
| E8 | Cohort commits: 21 allocated commits 2026-12-12T06:24:38Z-06:27:21Z (163 s, M); the git segment inside that window holds exactly those 21 commits (M, measured 2026-12-12; next commit after git6 is the kit commit at 06:39:49Z, previous before git24 at 06:15:43Z so no interleaved rows in the window), and the brief intent counts the same 21 landed rows with done_at in 2026-12-12T06:29:22Z-06:30:23Z (B) — allocation = segment here | 2026-12-12 | M (commits) + B (counts) | Subject is 3rd of 21 enumerated and 3rd of 21 segment commits (LANDED and commits agree in order) | The other flips' commit->LANDED offsets beyond the enumerated seconds (none unenumerated in this window) |
| E9 | Cohort offset shape: LANDED flips span 61 s while the 21 allocated commits span 163 s, so offsets FALL by position from 284 s (position 1) to 182 s (position 21), pooled median 235 s (D); LANDED gaps median 3 s, max 5 s, commit gaps median 8 s, max 15 s | 2026-12-12 | M+B, D | Final leg is lander-cadence-shaped, not seat work; subject 277 s = its position-3 value near the head of the fall | Any single pooled median (235 s misstates position 1 by 49 s and the subject by 42 s) |

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> mirror -> READY | 05:21:13Z -> unknown in (E1, E2) | bracket 0-3817 s | D (E4) |
| final READY -> landed commit | READY in (E1, E2] -> 06:24:50Z | bracket 0-3817 s | D |
| final READY -> LANDED note | READY in (E1, E2] -> 06:29:27Z | bracket 277-4094 s | D (E2/E3/E4) |
| landed commit -> LANDED note | 06:24:50Z -> 06:29:27Z | 277 s (6.8% of total, D) | M+B |
| filing -> landed commit | 05:21:13Z -> 06:24:50Z | 3817 s = 63m37s | D |
| **filing -> LANDED (total)** | 05:21:13Z -> 06:29:27Z | **4094 s = 68m14s** | D |

## Wave position — 21 enumerated LANDED seconds

All LANDED seconds tier B (fill21c brief allocation, 2026-12-12); commit
seconds tier M (git replay, 2026-12-12); gaps computed 2026-12-12. Commit
order and LANDED order are identical for the 21 enumerated rows, so position
is stated "of 21 enumerated" (which here equals the segment count, E8).
Filing batches differ by cohort: fill16b wave34 rows filed
2026-12-12T05:21:13Z-05:21:30Z, fill23 wave35 rows filed
2026-12-12T05:49:05Z-05:49:42Z (M, row-id encoding); commit order interleaves
both batches, so filing time does not determine position.

| Pos (of 21) | Seat | Commit (M) | LANDED (B) | Offset (s) |
|---|---|---|---|---|
| 1 | git24 | 2026-12-12T06:24:38Z | 2026-12-12T06:29:22Z | 284 |
| 2 | git18 | 2026-12-12T06:24:42Z | 2026-12-12T06:29:24Z | 282 |
| **3** | **git38 (subject)** | **2026-12-12T06:24:50Z** | **2026-12-12T06:29:27Z** | **277** |
| 4 | git21 | 2026-12-12T06:24:59Z | 2026-12-12T06:29:29Z | 270 |
| 5 | git27 | 2026-12-12T06:25:10Z | 2026-12-12T06:29:32Z | 262 |
| 6 | git35 | 2026-12-12T06:25:15Z | 2026-12-12T06:29:35Z | 260 |
| 7 | git31 | 2026-12-12T06:25:27Z | 2026-12-12T06:29:37Z | 250 |
| 8 | git29 | 2026-12-12T06:25:35Z | 2026-12-12T06:29:41Z | 246 |
| 9 | git30 | 2026-12-12T06:25:44Z | 2026-12-12T06:29:43Z | 239 |
| 10 | git47 | 2026-12-12T06:25:50Z | 2026-12-12T06:29:46Z | 236 |
| 11 | git41 | 2026-12-12T06:25:55Z | 2026-12-12T06:29:50Z | 235 |
| 12 | git48 | 2026-12-12T06:26:01Z | 2026-12-12T06:29:52Z | 231 |
| 13 | git49 | 2026-12-12T06:26:09Z | 2026-12-12T06:29:57Z | 228 |
| 14 | git43 | 2026-12-12T06:26:13Z | 2026-12-12T06:30:01Z | 228 |
| 15 | git45 | 2026-12-12T06:26:22Z | 2026-12-12T06:30:05Z | 223 |
| 16 | git44 | 2026-12-12T06:26:28Z | 2026-12-12T06:30:08Z | 220 |
| 17 | git46 | 2026-12-12T06:26:34Z | 2026-12-12T06:30:12Z | 218 |
| 18 | git50 | 2026-12-12T06:26:39Z | 2026-12-12T06:30:15Z | 216 |
| 19 | git42 | 2026-12-12T06:26:54Z | 2026-12-12T06:30:18Z | 204 |
| 20 | git3 | 2026-12-12T06:27:09Z | 2026-12-12T06:30:20Z | 191 |
| 21 | git6 | 2026-12-12T06:27:21Z | 2026-12-12T06:30:23Z | 182 |

Commit gaps (21 allocated, D): median 8 s, max 15 s (git42 -> git3 and
git50 -> git42 region). LANDED gaps (21 enumerated, D): median 3 s, min 2 s,
max 5 s — the flips were compressed into 61 s against a 163 s commit spread,
so offsets fall monotonically (one flat pair, positions 13-14 at 228 s)
because the span difference is -102 s. Wave34's shape was the same sign
(57 s flips vs 148 s commits, offsets falling 259 s -> 168 s, span difference
-91 s); wave32 was the mirror. The rule is the span difference, not a fixed
direction.

## Findings

1. **The landed sha verifies by row id, and its content is the subject file
   (E2/E6).** `dd541743f9ef` exists on main-line HEAD, names git38 + subject
   row, and adds exactly `studies/git38-wave34-landing-1212.md`. Byte-level
   squash equivalence to the agent branch is unverifiable here because the
   branch ref is absent (E6) — claim content-level equivalence, never sha
   identity, exactly as the predecessor file ruled for its own subject row.
2. **The subject's 277 s tail is lander cadence at position 3, not seat
   latency (E9).** Offsets fall from 284 s at position 1 through 277 s at
   position 3 and 235 s (the pooled median) at position 11 to 182 s at
   position 21, because the flip span (61 s) is 102 s shorter than the commit
   span (163 s). The pooled median (235 s) is the position-11 value wearing a
   wave-wide label — it misstates the subject by 42 s and position 1 by 49 s.
3. **READY->LANDED remains a bracket with a measured floor (E4).** READY
   precedes the landed commit, so the leg is provably 277-4094 s for this
   row (D). The claim/SEEN/mirror/READY instants have no clock in this
   clone; the landed file's own READY text (E5) proves the form, not the
   hub second, and any mirror lag for this row hides inside the same
   bracket (no brief-404 is stated for this row; brief-404s are stated for
   the claimed pool, tier B, other rows). Any sentence of the form
   "SEEN at HH:MM:SS" for this row would invent data.
4. **First-try at brief level (E7).** The fill21c brief flags no FIX round
   for this row; the landed carrier holds one READY and no FIX text. The
   brief's blocked-row notes concern git21/git29/git41 seats and the git15
   todo row, not this row. Label it brief-level (B), never board-verified.
5. **Enumeration equals the segment here, unlike wave34 (E8).** Git shows
   exactly 21 commits from 2026-12-12T06:24:38Z to 06:27:21Z and they are the
   21 allocated rows; the brief intent counts the same 21 landed rows. So
   "3rd" is correct as "3rd of 21 enumerated" and also "3rd of 21 segment
   commits" — stated with both denominators anyway, because wave34 showed
   the denominators can silently differ. Commit order = LANDED order for
   the 21, which is a measured fact, not an assumption. The segment mixes
   two filing cohorts (fill16b filed 05:21Z, fill23 filed 05:49Z) landed in
   one flip wave, so filing->commit (3817 s for the subject) mostly measures
   cohort wait for the lander batch, not seat work.
6. **Meta: the audit target was itself a landing audit (E2).** The landed
   file audited this seat's prior row and froze before its own landing;
   this fill21c study is the next cohort point on the same seat, not a
   rewrite. Its commit->LANDED tail moved 198 s -> 233 s -> 149 s -> 194 s
   -> 277 s across the seat's successive waves (2026-12-12) while its
   filing->commit wait moved per batch (stage table) — the tail follows
   the wave's span difference and base cadence, never seat speed.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** latency explained,
**C2** replayability (a second reader derives the same legs), **C3** cost
(5 = note habit today), **C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Report commit->LANDED by wave position with the span difference, never pooled: quote floor and fall (here 284 s at position 1 falling to 182 s at position 21, because flips span 61 s vs commits 163 s; wave34 fell the same way, wave32 rose)** | 5 | 5 | 5 | 5 | **20** |
| 2 | Publish READY->commit and commit->LANDED as separate stamped legs on the READY row | 5 | 5 | 5 | 5 | **20** |
| 3 | Verify squash landings by git content (message seat/row + 1-file diff + ancestor), noting when the agent branch ref is absent | 5 | 5 | 4 | 5 | 19 |
| 4 | State positions against their denominator ("3rd of 21 enumerated", "3rd of 21 segment commits") and name the filing cohorts mixed in one flip wave | 4 | 5 | 5 | 5 | 19 |
| 5 | Bracket missing claim/SEEN/mirror/READY clocks between filing and commit, with the commit-proved floor (here >= 277 s) | 4 | 5 | 4 | 5 | 18 |
| 6 | Label first-try by level (brief allocation B vs board notes); never upgrade B to fact | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 explains
numbers already being quoted today, rule 2 needs the next READY note).**
DO THIS FIRST: the next landing-wave report quotes commit->LANDED offsets
against wave position with the flip-minus-commit span difference (here
284 s at position 1 falling to 182 s at position 21, span difference
-102 s; wave34 ran -91 s and fell 259 s -> 168 s, wave32 ran the opposite
sign), because a pooled median for this wave (235 s) misstates the
subject's tail by 42 s, position 1 by 49 s, and hides the sign of the
shape. Rule 2 follows on the next READY note: stamp final READY, lander
commit and LANDED-note instants as three separate legs.

## What would refute

- A hub note for `t_26121205211374c3ed` with claim/SEEN/mirror/READY outside
  [2026-12-12T05:21:13Z, 2026-12-12T06:24:50Z] refutes E1/E2 as brackets.
- A subject LANDED note at any instant other than 2026-12-12T06:29:27Z refutes
  E3 and the 277 s leg; the brief pins it and the monotonic offset fall
  corroborates its shape.
- A preserved agent-branch commit for the subject row whose tree differs from
  `dd541743f9ef` refutes Finding 1's content-equivalence claim.
- A board FIX note for the subject row refutes Finding 4's brief-level
  first-try reading (E7 labelled B for exactly this reason).
- A git commit between 2026-12-12T06:24:38Z and 06:27:21Z outside the 21
  allocated rows would refute E8's segment equality (the replay found none).

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | tool: git replay this run (segment window, subject resolve/ancestor/stat, branch-ref absence, gap/median/offset arithmetic) at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` | 2026-12-12 | `git log/show/for-each-ref` outputs quoted in E2/E6/E8/E9 | tool (60d) |
| S2 | method: landed subject file, this seat this row (prior-wave audit, READY form at lines 265-271) | 2026-12-12 | `studies/git38-wave34-landing-1212.md`, commit `dd541743f9ef` | method (2y) |
| S3 | method: predecessor carriers for this seat's earlier rows (filing encoding, gap discipline, span-difference rule) | 2026-12-12 | `studies/git38-wave32-landing-1212.md`, `studies/git38-wave29-landing-1212.md`, `studies/git38-wave25-landing-1212.md` | method (2y) |
| S4 | tool: lander-mirror gate (proof set: newest READY, sha match, SEEN window, no later FIX) | 2026-12-09 | `superleader/land_gate.py` | tool (60d) |
| S5 | method: READY-to-LANDED latency bounds (brackets, no fabricated median) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2y) |
| S6 | method: filing-to-claim latency snapshot discipline | 2026-12-10 | `studies/filing-claim-latency-1210.md` | method (2y) |
| S7 | tool: study freshness checker (tool 60d / method 2y rule applied here) | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) |
| S8 | tool: fill21c brief cohort list (21 LANDED seconds, wave window, probe, other-open-rows; tier B throughout) | 2026-12-12 | row `t_2612120648097341e4` (board-side, B) | tool (60d) |

8 dated sources; tool sources S1, S4, S7, S8 within 60 days of 2026-12-12,
method sources S2, S3, S5, S6 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY) are NIC wherever graded above; nothing hub-side
was re-measured in this clone and no number above rests on an invented
timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave38-landing-1212.md`
  must be >= 5 (exact count on the READY line below).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave38-landing-1212.md` exits 0.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; last line on READY).
- `git status` shows only this studies file added by this row.

## READY

READY: branch `burst/t_2612120648097341e4`, sha on this commit (see row note);
only `studies/git38-wave38-landing-1212.md` added. CHECK (checker sub-agent):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = PENDING >=5; freshness
exit PENDING (`dated=PENDING oldest=2026-12-09 reference=2026-12-12`); stage arithmetic
3817/277/4094 s recomputed, all match;
full suite last line:
`PENDING`.

## FILES

- studies/git38-wave38-landing-1212.md (new; only file changed on this branch)
