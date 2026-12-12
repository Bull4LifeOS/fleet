# git38 wave-29 landing at 03:29:11Z: filed-to-LANDED 3875 s, commit-to-LANDED 233 s, 10th of 24 enumerated

Slug: `git38-wave29-landing-1212` · Date: 2026-12-12 · Seat: git38 · Row: t_261212034109382733
Subject row: t_261212022436e33d99 (git38, fill24; landed file
`studies/git38-wave25-landing-1212.md`, done 2026-12-12T03:29:11Z per fill24b
brief allocation); this fill24b study audits that landing.

FILES: studies/git38-wave29-landing-1212.md (new, this study only)

Stand-down (Done-when 0): `studies/git38-wave29-landing-1212.md` was absent before
this file was written (2026-12-12; brief CHECK red first: grep exit 2, no such
file) — not landed first from another row.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does
not exist in this checkout (measured 2026-12-12: `tools/` holds only
`study_freshness_check.py`), so per in-tree precedent
(`studies/git38-wave25-landing-1212.md:13-18`) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** Audit git38's just-landed row `t_261212022436e33d99` (done
  2026-12-12T03:29:11Z per fill24b brief): its note chain (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + a ranked conclusion (first = do first).
  Verify the landed sha yourself; never invent numbers.
- **BEST:** Extend, do not rebuild. The subject's own landed file
  `studies/git38-wave25-landing-1212.md` (2026-12-12) already settled this
  seat's prior landing (commit->LANDED 198 s, post-gap median of its wave);
  `superleader/land_gate.py` (2026-12-09) is the gate a lander mirrors. This
  study adds only the subject row's own 03:28-03:29Z wave landing and its
  position in that wave — a new cohort point, not a rewrite of the frozen file.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (committer
  2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z). Subject commit
  `246c51c1e4385d9e64b22ce6b51177ad4df8233d` (2026-12-12T03:25:18Z) names seat
  git38 + subject row, adds exactly the landed subject file (1 file, 271
  insertions), is an ancestor of HEAD. Filing 2026-12-12T02:24:36Z from the
  row-id encoding. Brief-supplied (tier B): LANDED second
  2026-12-12T03:29:11Z, allocated wave window 2026-12-12T03:28:45Z-03:29:51Z,
  leader probe 2026-12-12T03:40:27Z OPEN=0. Claim/SEEN/READY-note instants
  survive nowhere in this clone and stay brackets.
- **PLAN:** (1) stand-down check (above); (2) replay subject commit in git
  (resolve, ancestor, subject, files, UTC conversion) and confirm squash
  content; (3) map all 24 brief-allocated rows + the 25th commit in the window
  (git6) to commit times; (4) recompute every delta with stdlib `datetime`,
  per position, never pooled; (5) checker sub-agent runs brief CHECK,
  freshness and full suite.
- **DONE-10/10:** one new file `studies/git38-wave29-landing-1212.md`;
  evidence table with row ids + timestamps and a tier per timestamp; >=5
  dated in-threshold sources; ranked conclusion with winner first; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `git status` shows only
  this file added by this row (pre-existing harness `opencode.json` edit
  predates this row, restored/excluded before commit); full suite green.

## Question

The subject row's own file froze before its own landing existed, as its
predecessors did. Where did its 3875 s (filing -> LANDED) go, leg by leg —
and is its 233 s commit->LANDED tail seat work, or the lander's fixed-cadence
flip offset at its wave position? Definitions: filing = row-id encoded time;
claim/SEEN/READY = hub notes (not stored in this clone); landed commit = git
commit time; LANDED note = board timestamp (brief-supplied).

Freeze times (stated once, never pooled): git commit wave
2026-12-12T03:24:53Z-03:26:33Z (100 s, 25 commits, tier M; the 24 allocated
span 03:24:53Z-03:26:31Z, 98 s); hub flip window for the 24 allocated rows
2026-12-12T03:28:45Z-03:29:51Z (66 s, tier B; the fill24b intent states a
25-row done_at window ending 2026-12-12T03:29:55Z, whose 25th second is not
enumerated in the allocation); leader probe 2026-12-12T03:40:27Z OPEN=0 for
the 24 allocated seats (tier B); this replay at HEAD `a6574fd0` on
2026-12-12T03:53:11Z (tier M).

Other open rows at that freeze (brief, tier B, context only — not measured
here): 7 READY rows still await verdicts (git2/git3/git4/git5/git7/git8/git29);
fill15/fill3/fill2 rows: 20 claimed-stuck BURST brief-404 (mirror lag); git15
row pause applied, FIX landed on fleet main `405c3d3` (supervisor patch),
proof pending next burst run; HELP-blocked 7 still blocked (git13/21/28 seats
have blocked rows separate from the landed ones audited here — for git38's
subject row no separate blocked row is stated).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git38-wave25-landing-1212.md` (git38, 2026-12-12) | The subject row's own landed file: prior-wave audit, READY form at lines 259-267, gap-split discipline (211 s / 198 s medians) | It froze before the subject row itself landed at 2026-12-12T03:29:11Z; this study supplies that landing |
| `studies/git38-claimland-landing-1212.md` (git38, 2026-12-12) | The seat's landing before that: commit `7fcf00f04ae2`, 198 s tail in its wave | Two cohorts back; does not audit the subject row |
| `studies/git9-wave27-landing-1212.md` (2026-12-12) | Fill20/wave27 cohort method: evidence/stage tables, `n/p` for missing hub clocks | Same LANDED wave as the subject (03:29Z); a sibling seat, not this one |
| `studies/ready-to-landed-latency-1210.md` (2026-12-10) | Provable READY->LANDED bounds; never fabricate a median | Applied here as brackets, tier-labelled |
| `superleader/land_gate.py` (2026-12-09) | `decide()` proof set: newest READY, sha prefix-match, SEEN in window, no later FIX | Mirror only; no `burst_lander` code in clone, so hub legs stay NIC |

## Evidence table — subject row note chain

Tiers: **M** = measured in git/code this round (2026-12-12); **B** =
brief/hub-stated 2026-12-12, not re-measurable in clone; **NIC** = not in
clone; **D** = derived by stdlib `datetime` this round.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id `t_261212022436e33d99` -> 02:24:36) | 2026-12-12T02:24:36Z | M (encoding) | Filing instant; left bracket for claim/SEEN/READY | Claim instant |
| E2 | Landed commit `246c51c1e4385d9e64b22ce6b51177ad4df8233d`, subject names git38 + subject row, adds `studies/git38-wave25-landing-1212.md` only (271 insertions, 1 file); ancestor of HEAD `a6574fd0` | 2026-12-12T03:25:18Z | M (`git show -s/--stat`, `merge-base --is-ancestor`) | Squash content landed; pair by row id, never by clock | Hub READY/SEEN seconds — git carries no notes |
| E3 | LANDED note for subject row (done_at) | 2026-12-12T03:29:11Z | B | commit->LANDED = 233 s (D); position 10th of 24 enumerated (D) | Git identity — pairing rests on E2's row id |
| E4 | Claim, SEEN, BURST/mirror, final READY instants | unknown, inside (E1, E2) | NIC (rule form M, `land_gate.py` proof set) | Nothing alone | Their occurrence/seconds; brackets only (stage table below) |
| E5 | READY form inside landed file: `READY: branch burst/t_261212022436e33d99, sha on this commit (see row note)` + suite line `5069 passed, 4 skipped, 309 xfailed` (file lines 259-267) | file lines 259-267 | M (file content) | A READY text existed in the landed carrier; branch name survives | The READY note's hub second or by whom — board-side (B) |
| E6 | Original branch ref `burst/t_261212022436e33d99` absent (`git for-each-ref` empty for `022436`, 2026-12-12) | measured 2026-12-12 | M (absence) | Byte-level squash equivalence to the agent-branch commit is unverifiable here | Content equivalence — that is E2, claimed, never sha identity |
| E7 | First-try status: the fill24b brief flags no FIX round for git38's subject row (its separate-row notes concern git13/21/28 blocked rows and git15's pause/FIX `405c3d3`, neither is this row); landed file carries a single READY (E5), no FIX text for this row | 2026-12-12 | B (absence in brief) + M (file) | First-try landing at brief level | Board-note level: a hub FIX note would refute; none in clone |
| E8 | Cohort commits in window: 25 commits 2026-12-12T03:24:53Z-03:26:33Z (100 s, M); the 25th not in the fill24b allocation is git6 `8818f13a4127` (row `t_2612120253140d8cbe`, commit 03:26:33Z, 25th and last) whose LANDED second is not enumerated | 2026-12-12 | M (commits) + B (count 25) | Subject is 10th of 24 enumerated (LANDED) and 10th of 25 commits (git); commit order = LANDED order for the 24 (D) | git6's commit->LANDED offset (second NIC) |
| E9 | Cohort offset shape: LANDED flips run at a fixed cadence (24 gaps 2-3 s, median 3 s, D) while commits stretch over 98 s (median gap 3 s, max 12 s, M); offsets therefore decline by position from 232-233 s (positions 1-12) to 200 s (position 24), pooled median 230.5 s (D) | commits 2026-12-12T03:24:53Z-03:26:31Z | M+B, D | Final leg is lander-cadence-shaped, not seat work; subject 233 s = its position-10 value, the early-wave plateau | Any single pooled median (230.5 s describes positions 1-12, misstates position 24 by 30 s) |

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from E1/E2/E3)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> READY | 02:24:36Z -> unknown in (E1, E2) | bracket 0-3642 s | D (E4) |
| final READY -> landed commit | READY in (E1, E2] -> 03:25:18Z | bracket 0-3642 s | D |
| final READY -> LANDED note | READY in (E1, E2] -> 03:29:11Z | bracket 233-3875 s | D (E2/E3/E4) |
| landed commit -> LANDED note | 03:25:18Z -> 03:29:11Z | 233 s (6.0% of total, D) | M+B |
| filing -> landed commit | 02:24:36Z -> 03:25:18Z | 3642 s = 60m42s | D |
| **filing -> LANDED (total)** | 02:24:36Z -> 03:29:11Z | **3875 s = 64m35s** | D |

Batch check (D, filing encoding): the 11 fill24 rows in this wave were filed
2026-12-12T02:24:27Z-02:24:53Z and took 3609-3678 s filing->commit; the 12
fill20 rows filed 2026-12-12T02:34:53Z-02:35:17Z took 2989-3090 s; git1's SL-C
row filed 2026-12-12T02:52:50Z took 1939 s. The commit->LANDED leg ignores
these batch waits entirely (E9) — it starts at the commit, not the filing.

## Wave position — 24 enumerated LANDED seconds + the 25th commit

All LANDED seconds tier B (fill24b brief allocation, 2026-12-12); commit
seconds tier M (git replay, 2026-12-12); gaps computed 2026-12-12. Commit
order and LANDED order are identical for the 24 enumerated rows, and git6
sits at commit position 25 with no enumerated LANDED second, so positions
are stated "of 24 enumerated" (LANDED) and "of 25 commits" (git) separately.

| Pos (of 24) | Seat | Commit (M) | LANDED (B) | Offset (s) |
|---|---|---|---|---|
| 1 | git36 | 2026-12-12T03:24:53Z | 2026-12-12T03:28:45Z | 232 |
| 2 | git13 | 2026-12-12T03:24:56Z | 2026-12-12T03:28:48Z | 232 |
| 3 | git26 | 2026-12-12T03:24:58Z | 2026-12-12T03:28:51Z | 233 |
| 4 | git49 | 2026-12-12T03:25:01Z | 2026-12-12T03:28:54Z | 233 |
| 5 | git39 | 2026-12-12T03:25:04Z | 2026-12-12T03:28:57Z | 233 |
| 6 | git23 | 2026-12-12T03:25:07Z | 2026-12-12T03:28:59Z | 232 |
| 7 | git1 | 2026-12-12T03:25:09Z | 2026-12-12T03:29:02Z | 233 |
| 8 | git37 | 2026-12-12T03:25:12Z | 2026-12-12T03:29:05Z | 233 |
| 9 | git35 | 2026-12-12T03:25:15Z | 2026-12-12T03:29:08Z | 233 |
| **10** | **git38 (subject)** | **2026-12-12T03:25:18Z** | **2026-12-12T03:29:11Z** | **233** |
| 11 | git34 | 2026-12-12T03:25:21Z | 2026-12-12T03:29:14Z | 233 |
| 12 | git46 | 2026-12-12T03:25:25Z | 2026-12-12T03:29:17Z | 232 |
| 13 | git33 | 2026-12-12T03:25:31Z | 2026-12-12T03:29:20Z | 229 |
| 14 | git32 | 2026-12-12T03:25:35Z | 2026-12-12T03:29:23Z | 228 |
| 15 | git43 | 2026-12-12T03:25:38Z | 2026-12-12T03:29:26Z | 228 |
| 16 | git27 | 2026-12-12T03:25:41Z | 2026-12-12T03:29:29Z | 228 |
| 17 | git28 | 2026-12-12T03:25:45Z | 2026-12-12T03:29:32Z | 227 |
| 18 | git21 | 2026-12-12T03:25:48Z | 2026-12-12T03:29:35Z | 227 |
| 19 | git30 | 2026-12-12T03:25:54Z | 2026-12-12T03:29:38Z | 224 |
| 20 | git40 | 2026-12-12T03:26:00Z | 2026-12-12T03:29:41Z | 221 |
| 21 | git50 | 2026-12-12T03:26:11Z | 2026-12-12T03:29:44Z | 213 |
| 22 | git25 | 2026-12-12T03:26:15Z | 2026-12-12T03:29:46Z | 211 |
| 23 | git22 | 2026-12-12T03:26:27Z | 2026-12-12T03:29:49Z | 202 |
| 24 | git24 | 2026-12-12T03:26:31Z | 2026-12-12T03:29:51Z | 200 |
| — | git6 (25th commit, not allocated) | 2026-12-12T03:26:33Z | not enumerated | NIC |

Commit gaps (24 allocated, D): median 3 s, max 12 s (git25 -> git22), second
11 s (git40 -> git50). LANDED gaps (24 enumerated, D): median 3 s, min 2 s,
max 3 s — the flip cadence never stretches, so every extra commit gap second
after position 12 comes straight off that seat's offset (233 s -> 200 s).
There is no single pause to split at this time, unlike the subject file's own
wave (one 17 s gap, E9 in that file); here the decline is cumulative.

## Findings

1. **The landed sha verifies by row id, and its content is the subject file
   (E2/E6).** `246c51c1e438` exists on main-line HEAD, names git38 + subject
   row, and adds exactly `studies/git38-wave25-landing-1212.md`. Byte-level
   squash equivalence to the agent branch is unverifiable here because the
   branch ref is absent (E6) — claim content-level equivalence, never sha
   identity, exactly as the predecessor file ruled for its own subject row.
2. **The subject's 233 s tail is the early-wave lander plateau, not seat
   latency (E9).** Positions 1-12 all land 232-233 s after their commits;
   the subject at position 10 sits on that plateau. After position 12 the
   offset falls monotonically to 200 s as wider commit gaps meet the lander's
   unvarying ~3 s flip cadence. The pooled median (230.5 s) is therefore a
   position-1-to-12 number wearing a wave-wide label.
3. **READY->LANDED remains a bracket with a measured floor (E4).** READY
   precedes the landed commit, so the leg is provably 233-3875 s for this
   row (D). The claim/SEEN/READY instants have no clock in this clone; the
   landed file's own READY text (E5) proves the form, not the hub second.
   Any sentence of the form "SEEN at HH:MM:SS" for this row would invent data.
4. **First-try at brief level (E7).** The fill24b brief flags no FIX round
   for this row; the landed carrier holds one READY and no FIX text. The
   brief's blocked-row and git15-FIX notes concern other seats/rows. Label
   it brief-level (B), never board-verified.
5. **Enumeration is not the wave (E8).** Git shows 25 commits in the window;
   the allocation enumerates 24 LANDED seconds. The 25th, git6 `8818f13a4127`
   at commit position 25 (2026-12-12T03:26:33Z), has no enumerated LANDED
   second, so "10th" is correct only as "10th of 24 enumerated" (and 10th of
   25 commits). The intent's 25-row window end (2026-12-12T03:29:55Z) is
   consistent with a 25th flip after git24's 03:29:51Z but is not attributed
   here, because its second is NIC.
6. **Meta: the audit target was itself a landing audit (E2).** The landed
   file audited this seat's prior row and froze before its own landing; this
   fill24b study is the next cohort point on the same seat, not a rewrite.
   Its commit->LANDED tail moved 198 s (2026-12-12T02:10:24Z wave) -> 233 s
   (this wave) while its filing->commit wait moved the other way per batch
   (stage table) — cohort shape, never seat speed.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** latency explained,
**C2** replayability (a second reader derives the same legs), **C3** cost
(5 = note habit today), **C4** no invented data (brackets where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Report commit->LANDED by wave position, never pooled: quote the plateau and the decline (here 232-233 s at positions 1-12 falling to 200 s at position 24, because flips cadence at ~3 s while commits stretch)** | 5 | 5 | 5 | 5 | **20** |
| 2 | Publish READY->commit and commit->LANDED as separate stamped legs on the READY row | 5 | 5 | 5 | 5 | **20** |
| 3 | Verify squash landings by git content (message seat/row + 1-file diff + ancestor), noting when the agent branch ref is absent | 5 | 5 | 4 | 5 | 19 |
| 4 | State positions against their denominator ("10th of 24 enumerated", "10th of 25 commits") and name the unenumerated 25th row | 4 | 5 | 5 | 5 | 19 |
| 5 | Bracket missing claim/SEEN/READY clocks between filing and commit, with the commit-proved floor (here >= 233 s) | 4 | 5 | 4 | 5 | 18 |
| 6 | Label first-try by level (brief allocation B vs board notes); never upgrade B to fact | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20/20, tie with rule 2 broken by order — rule 1 explains
numbers already being quoted today, rule 2 needs the next READY note).**
DO THIS FIRST: the next landing-wave report quotes commit->LANDED offsets
against wave position (plateau and decline, here 233 s early-wave falling to
200 s at position 24, LANDED gaps 2-3 s vs commit gaps up to 12 s), because a
pooled median for this wave (230.5 s) would misstate the last seats' tails by
up to 30 s. Rule 2 follows on the next READY note: stamp final READY, lander
commit and LANDED-note instants as three separate legs.

## What would refute

- A hub note for `t_261212022436e33d99` with claim/SEEN/READY outside
  [2026-12-12T02:24:36Z, 2026-12-12T03:25:18Z] refutes E1/E2 as brackets.
- A subject LANDED note at any instant other than 2026-12-12T03:29:11Z refutes
  E3 and the 233 s leg; the brief pins it and the position-1-to-12 plateau
  corroborates its shape.
- A preserved agent-branch commit for the subject row whose tree differs from
  `246c51c1e438` refutes Finding 1's content-equivalence claim.
- A board FIX note for the subject row refutes Finding 4's brief-level
  first-try reading (E7 labelled B for exactly this reason).
- A git6 LANDED second at 2026-12-12T03:26:33Z-adjacent time outside the
  enumerated order would refute the "identical order" reading in E8 (commit
  order itself is M and stands regardless).

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | tool: git replay this run (25-commit window, subject resolve/ancestor/stat, branch-ref absence, gap/median/offset arithmetic) at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` | 2026-12-12 | `git log/show/for-each-ref` outputs quoted in E2/E6/E8/E9 | tool (60d) |
| S2 | method: landed subject file, this seat this row (prior-wave audit, READY form at lines 259-267) | 2026-12-12 | `studies/git38-wave25-landing-1212.md`, commit `246c51c1e438` | method (2y) |
| S3 | method: fill20/wave27 cohort exemplar (same 03:29Z wave, sibling seat) | 2026-12-12 | `studies/git9-wave27-landing-1212.md` | method (2y) |
| S4 | tool: lander-mirror gate (proof set: newest READY, sha match, SEEN window, no later FIX) | 2026-12-09 | `superleader/land_gate.py` | tool (60d) |
| S5 | method: predecessor carrier for this seat's earlier row (filing encoding) | 2026-12-12 | `studies/own-claim-land-wave18-1210.md` | method (2y) |
| S6 | method: READY-to-LANDED latency bounds (brackets, no fabricated median) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2y) |
| S7 | method: filing-to-claim latency snapshot discipline | 2026-12-11 | `studies/filing-claim-latency-1210.md` | method (2y) |
| S8 | tool: study freshness checker (tool 60d / method 2y rule applied here) | 2026-12-10 | `tools/study_freshness_check.py` | tool (60d) |
| S9 | tool: fill24b brief cohort list (24 LANDED seconds, wave window, probe, other-open-rows; tier B throughout) | 2026-12-12 | row `t_261212034109382733` (board-side, B) | tool (60d) |

9 dated sources; tool sources S1, S4, S8, S9 within 60 days of 2026-12-12,
method sources S2, S3, S5-S7 within 2 years. Hub note seconds
(claim/SEEN/READY, git6 LANDED) are NIC wherever graded above; nothing
hub-side was re-measured in this clone and no number above rests on an
invented timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave29-landing-1212.md`
  must be >= 5 (exact count on the READY line below).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave29-landing-1212.md` exits 0.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; last line on READY).
- `git status` shows only this studies file added by this row.

## READY

READY: branch `burst/t_261212034109382733`, sha on this commit (see row note);
only `studies/git38-wave29-landing-1212.md` added. CHECK (checker sub-agent):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 80 (>=5); freshness
exit 0 (`dated=10 oldest=2026-12-09 reference=2026-12-12`); stage arithmetic
3642/233/3875 s recomputed, all match;
full suite last line:
`5069 passed, 4 skipped, 309 xfailed in 206.28s (0:03:26)`.

## FILES

- studies/git38-wave29-landing-1212.md (new; only file changed on this branch)
