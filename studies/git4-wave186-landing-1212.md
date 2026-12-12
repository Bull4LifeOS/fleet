# Wave-186 landing at 13:44:42Z: git4 fill2b row — 16th of 18 flips, 194 s commit->LANDED, and a READY stanza whose branch drops `12` and whose sha is reused on another row

Study date: 2026-12-12 · Seat: git4 · Slug: `git4-wave186-landing-1212`
This study row: `t_261212134746b0d879` (SL-GOAL fill18) · Subject (just-landed) row:
`t_2612121252487a69e8` (SL-GOAL fill2b, artefact `studies/git4-wave181-landing-1212.md`,
LANDED `63ba517d9c18` at 2026-12-12T13:44:42Z).
FILES: studies/git4-wave186-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(1 line changed, present before this row's first edit, read 2026-12-12). It is not this
row's file, is excluded from the commit, and is never committed by this row. The
in-tree precedent is `studies/git4-wave181-landing-1212.md:10-13` (2026-12-12).

## Stand-down check (Done-when 0, measured 2026-12-12 this run)

`studies/git4-wave186-landing-1212.md` is absent from this worktree
(`ls studies/ | grep -c wave186` = 0) and absent from every commit
(`git log --all -- studies/git4-wave186-landing-1212.md` is empty) and from every
local/remote ref tree this clone holds (checked with `git cat-file -e <ref>:<path>`
over the refs present, 2026-12-12). No sibling row landed this slug first, so this
study proceeds. The other fill18 audits already on remote branches cover other seats
(`git2`, `git5`, `git8`, `git14`, `git17`, `git23`, `git25`, `git26`, `git29`, `git32`,
`git35`, `git38`, `git43`, `git44`, `git50`), never this slug.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- **ASKS:** One new file `studies/git4-wave186-landing-1212.md` answering one question:
  seat git4's just-landed row `t_2612121252487a69e8` (the fill2b study that produced
  `studies/git4-wave181-landing-1212.md`) flipped done at 2026-12-12T13:44:42Z, 16th of
  the 18 allocated seat flips in the 13:43:50Z-13:44:47Z wave; what is its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED sha/at) as far as in-repo evidence carries
  it, its READY->LANDED latency and first-try status, what does its position in a
  19-commit wave prove, and what is the ranked fleet lesson? Also note git4's separate
  READY-flipped blocked row and the old same-seat row. Done-when: evidence table with
  timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file
  committed, CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC/Q), the two-clock
  pairing keyed by row id, the per-wave lag table and the weighted ranked-lesson frame
  come from the same seat's `studies/git4-wave176-landing-1212.md` (2026-12-12),
  `studies/git4-wave27b-landing-1212.md` (2026-12-12) and the subject's own payload
  `studies/git4-wave181-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (last touch 2026-12-09). The gap only this file fills:
  the subject's landed payload preserves a gate-shaped READY stanza (branch + sha),
  while the sibling wave-186 audits' payloads carry a placeholder or no READY at all —
  and here that preserved stanza is **defective in two measurable ways** (its branch
  suffix drops the `12` of the row id, and its short sha `b28cd7ca` also appears on the
  seat's previous study row). No predecessor could test READY-field hygiene because no
  predecessor had a READY stanza to read.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer 2026-12-12T15:40:04Z), replay
  freeze 2026-12-12T17:32:35Z. Subject landed commit `63ba517d9c18d1fd52be85ab52d8fc82da4f8506`
  resolves, is an ancestor of HEAD, names seat git4 + the subject row id in its subject,
  parent `7437969` (the git47 wave-175 commit), diff exactly
  `studies/git4-wave181-landing-1212.md` (1 file, 368 insertions, 0 deletions), and its
  committed blob equals the blob at HEAD (`1a2956cf8a53...`). The 19-commit wave
  2026-12-12T13:40:06Z-13:41:37Z is one linear parent chain; 18 of its rows are the
  brief's allocation, the 19th is git11's unallocated row. Brief-stated (tier B): the
  eighteen `done_at` seconds 13:43:50Z-13:44:47Z, the subject's 13:44:42Z, the 13:44:47Z
  zero-open probe, and the other-open-rows context. No board database is in the clone
  (`.gitignore:7-8` excludes it), and the in-tree note reader drops the event time
  (`burst/supervisor.py:102-106`), so hub note seconds are absent unless the landed text
  carries them; they are labelled, never invented. The old same-seat row is re-measured,
  not carried forward: it landed at 2026-12-12T14:10:06Z.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit in git (resolve,
  ancestor, subject, parent, diff, blob, single-commit status); (3) read the landed
  READY stanza and test its branch/sha fields against the row id and against the seat's
  other payloads; (4) tabulate all 18 allocated rows plus the 19th commit against the
  brief's flip seconds and compute lag, tail wait, dwell and flush position; (5) re-measure
  the old same-seat row and the separate blocked row; (6) score the fleet lesson with
  weights stated first; (7) hand CHECK (grep, freshness, full suite, scope) to the
  checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK (>= 5);
  freshness exit 0; evidence table carries the subject row id, a tier per timestamp and
  the LANDED sha `63ba517d9c18`; >=5 dated sources inside the 60-day tool class; ranked
  conclusion first = do first with a named winner and a first executable step; `git
  status` shows only this studies file added by this row (harness `opencode.json` edit
  excluded, see Scope note); full suite green with its last line on the RESULT line.

## Question

The lander flushed 19 commits between 2026-12-12T13:40:06Z and 13:41:37Z, then flipped
18 allocated rows between 13:43:50Z and 13:44:47Z. Seat git4's row `t_2612121252487a69e8`
was 16th of 18 on both clocks, with a 194 s commit->LANDED lag and a READY stanza that
the landed payload preserves. What does that chain prove about latency and first-try
landing; why can neither the READY branch nor the READY sha be used as the row's identity;
and what must a lander or a later audit do about a seat's other rows when the previous
audit's "still standing" list has already gone stale?

Deciding terms:

- **Per-row state.** The gate decides one row's note list: newest READY, SEEN before it,
  no FIX after it (`superleader/land_gate.py:110-159`). No code flips a second row id when
  one row lands.
- **Squash identity** is ancestor-of-HEAD plus the landed diff/blob, not sha equality.
  A READY sha that is not an object in the clone cannot be diffed, so the grade stops at
  PASS-ID (the commit names the row id and is an ancestor) — never PASS-EQUIV.
- **Two clocks, never subtracted across.** Git committer times and hub `done_at` times are
  labelled separately; an interval is derived only when both ends are quoted for the same
  row, and a cross-clock interval is always marked derived (D).

## Freeze times (stated once)

Subject row filing decoded 2026-12-12T12:52:48Z (tier D, row-id digits); subject study's
own replay freeze 2026-12-12T13:23:42Z (tier M, in-tree text); subject READY instant
absent, bracketed (13:23:42Z, 13:41:28Z] (tier NIC + M); subject landed squash committer
2026-12-12T13:41:28Z (tier M); hub LANDED flip 2026-12-12T13:44:42Z (tier B); wave commit
window 2026-12-12T13:40:06Z-13:41:37Z, 19 commits, 91 s (tier M); wave flip window
2026-12-12T13:43:50Z-13:44:47Z, 18 allocated rows, 57 s (tier B); leader zero-open probe
2026-12-12T13:44:47Z (tier B); old same-seat row landed 2026-12-12T14:10:06Z (tier M);
this replay freeze 2026-12-12T17:32:35Z at HEAD `a578f34` (tier M).

## Evidence boundary

- **M (measured in git/code this run, 2026-12-12):** every commit sha, subject, parent,
  committer time, diff, blob identity, ancestry, the 19-commit chain, the landed READY
  stanza text, READY-sha reuse across payloads, all lag/tail/flush arithmetic, the old
  row's landed commit, and the ref-tree checks (`git log`, `git show`, `git diff`,
  `git merge-base`, `git cat-file`, `git for-each-ref`, stdlib `python3`).
- **B (brief/hub-stated, 2026-12-12):** the eighteen enumerated `done_at` seconds, the
  19-row flip window, the 13:44:47Z probe, the "Other open rows" context (fill16 brief-404
  lag, git15 rc125 doors, 7 HELP-blocked rows, git20/git11-plan READY rows, scoped landed
  >= 827), and the separate blocked-row notes. No board artefact in the clone carries them.
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py:147-148,197-199`);
  all intervals, sums and positions computed with stdlib `datetime` this session.
- **Q (quoted from an earlier in-tree study, not re-measured):** the old row's READY
  second 2026-12-11T12:44:28Z, quoted at `studies/git4-wave176-landing-1212.md:136`
  (2026-12-12). Its landed commit is re-measured (M); its READY instant is not.
- **NIC (not in clone):** the subject's claim/SEEN/BURST/mirror seconds and bylines, the
  exact READY instant and its hub-visible authorship, the READY sha `b28cd7ca` as an
  object (it does not resolve), any FIX note after READY, any brief-404/mirror-lag
  artefact for this row, and the row id of git4's separate READY-flipped blocked row.
  Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612121252487a69e8` decodes to 2026-12-12T12:52:48Z | 2026-12-12T12:52:48Z | D | The row was filed at that instant (encoding validated 2026-12-10) | When git4 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (gate form: M, `superleader/land_gate.py:145-147`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and a clone cannot replay |
| 3 | READY note **text preserved in the landed payload**: `READY burst/t_26121252487a69e8 b28cd7ca` (`studies/git4-wave181-landing-1212.md:364`, blob `1a2956c`) | text M in-tree; instant NIC; by git4 (commit subject, M) | M (text) / NIC (instant) | A READY note of the gate's shape existed for this row; its branch suffix is `26121252487a69e8` while the row id suffix is `2612121252487a69e8` (the branch string drops the `12` at index 6-7) | The READY second; that the branch string names the real branch; that the sha names this row's builder head |
| 4 | READY sha `b28cd7ca` | not a valid object (`git cat-file -t` fails, 2026-12-12); the same short sha appears as the READY sha of the seat's previous study row `t_2612121202087d96d6` (`studies/git4-wave176-landing-1212.md:325`) | M (text) / NIC (object) | The READY sha is not a per-row identity in this payload family: one short sha cannot be the true builder head of two different rows | Which row (if either) it named, or any builder-side diff |
| 5 | Landed squash `63ba517d9c18d1fd52be85ab52d8fc82da4f8506`, subject names git4 + `t_2612121252487a69e8`, parent `7437969` (the git47 wave-175 commit), 1 file changed (`studies/git4-wave181-landing-1212.md`, 368 insertions, 0 deletions); blob at HEAD equals the landed blob; ancestor of HEAD; exactly one commit in `git log --all` carries this row id at freeze | committer 2026-12-12T13:41:28Z | M | Squash identity within clone reach: single file, single commit, linear chain, row id in subject, blob equality | Builder-head equivalence — `b28cd7ca` is unreachable, so PASS-EQUIV is ungradeable; PASS-ID only |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T13:44:42Z; sha `63ba517d9c18` measured | B (time) + M (sha) | Wave position (table below); commit->flip = 194 s (derived M+B) | Git identity of the flip — pairing rests on the row id in the commit subject, never on 194 s of proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX second in clone; `git log 63ba517..HEAD -- studies/git4-wave181-landing-1212.md` is empty; one commit names the row | NIC (rule: M, `superleader/land_gate.py:134-137`) | Bounded negatives only: the landed artefact was not touched again on HEAD's ancestry, and no second commit names the row at freeze | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a NIC negative, never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12 with stdlib
`datetime`):
filing (D, 12:52:48Z) -> landed squash (M, 13:41:28Z) = 2920 s (48m40s);
filing -> hub flip (B, 13:44:42Z) = 3114 s (51m54s);
landed squash -> hub flip = 194 s (3m14s, M+B);
subject study freeze (M, 13:23:42Z) -> landed squash = 1066 s (17m46s);
subject study freeze -> hub flip = 1260 s (21m00s).

READY->LANDED is a **bracket, not a point**, because the READY instant is not in the
clone: the READY stanza was added by the final builder commit after the study freeze,
so the instant lies in (13:23:42Z, 13:41:28Z]. Hence READY->squash <= 1066 s and
READY->hub flip <= 1260 s. The 194 s above is commit->LANDED, a different stage pair,
and is never relabelled as READY->LANDED.

## Wave position — 18 allocated hub flips against the 19-commit git chain

Tier B seconds are this row's brief allocation (2026-12-12); git columns are tier M
replayed this run at HEAD `a578f34`; lags/tails/flush are derived (M+B). Pairs are
matched by the row id inside each commit subject, never by time proximity. The brief
states 19 git rows landed in the 13:43:50Z-13:44:47Z window; git independently shows 19
study commits from `f13d8bc` (git2, 13:40:06Z) to `a963a12` (git25, 13:41:37Z) in one
linear first-parent chain, 18 allocated plus git11's unallocated row `2f2cec3`
(13:40:13Z, flip second not quoted).

| Pos (of 18) | Seat | Commit | Commit UTC (M) | Hub `done_at` (B) | Lag s | Tail s | Flush s |
|---|---|---|---|---|---|---|---|
| 1 | git2 | `f13d8bc` | 13:40:06 | 13:43:50 | 224 | 91 | 0 |
| 2 | git23 | `b469c96` | 13:40:22 | 13:43:56 | 214 | 75 | 6 |
| 3 | git32 | `207a33e` | 13:40:28 | 13:43:59 | 211 | 69 | 9 |
| 4 | git41 | `031f743` | 13:40:33 | 13:44:02 | 209 | 64 | 12 |
| 5 | git8 | `1147bc7` | 13:40:36 | 13:44:05 | 209 | 61 | 15 |
| 6 | git17 | `c3f1fb6` | 13:40:39 | 13:44:07 | 208 | 58 | 17 |
| 7 | git26 | `ec65d0a` | 13:40:43 | 13:44:11 | 208 | 54 | 21 |
| 8 | git5 | `875e7ef` | 13:40:47 | 13:44:13 | 206 | 50 | 23 |
| 9 | git44 | `344ac1f` | 13:40:52 | 13:44:17 | 205 | 45 | 27 |
| 10 | git50 | `7a5cb77` | 13:40:59 | 13:44:19 | 200 | 38 | 29 |
| 11 | git14 | `e6c34ab` | 13:41:05 | 13:44:22 | 197 | 32 | 32 |
| 12 | git38 | `2a0621a` | 13:41:11 | 13:44:26 | 195 | 26 | 36 |
| 13 | git29 | `a46a9a7` | 13:41:16 | 13:44:30 | 194 | 21 | 40 |
| 14 | git35 | `406be38` | 13:41:20 | 13:44:33 | 193 | 17 | 43 |
| 15 | git47 | `7437969` | 13:41:24 | 13:44:37 | 193 | 13 | 47 |
| **16** | **git4 (subject)** | **`63ba517`** | **13:41:28** | **13:44:42** | **194** | **9** | **52** |
| 17 | git43 | `1829908` | 13:41:33 | 13:44:44 | 191 | 4 | 54 |
| 18 | git25 | `a963a12` | 13:41:37 | 13:44:47 | 190 | 0 | 57 |

Wave statistics computed this run: lag n = 18, min 190 s, max 224 s, band 34 s, mean
202.3 s, median 202.5 s; commit span 91 s; flip span 57 s; dwell (last commit -> first
flip) 133 s. Allocated flip order equals commit order **18 of 18, zero inversions**.
The band equals commit span minus flip span (91 - 57 = 34 s) exactly. The subject is
16th of 18 on both clocks (17th of all 19 commits, counting git11's unallocated row).

Each lag decomposes algebraically as `tail wait + dwell + flush position`, where tail
wait is last commit minus this commit, dwell is first flip minus last commit, and flush
position is this flip minus first flip. For the subject: 9 s + 133 s + 52 s = 194 s.
The large first-row lag (224 s) and the small last-row lag (190 s) are wave composition,
not a per-row lander-speed difference; the same decomposition holds for all 18 rows.

## Same-seat rows this landing does not clear

1. **The old standing row `t_261211022142176eae` has now landed — re-measured, not
   carried forward.** The predecessor audit measured it unlanded at its 13:23:42Z freeze.
   At this freeze it is an ancestor of HEAD: commit
   `f6e67c9d841c1bc4fd551b7a8a6eb506bb96b8f8`, committer 2026-12-12T14:10:06Z, subject
   names seat git4 + `t_261211022142176eae`, parent `0e3896c`, one file changed
   (`studies/ready-wave-composition-1210.md`, 217 insertions), and that file is present
   at HEAD with blob `20eff30`. Its READY of 2026-12-11T12:44:28Z (tier Q, quoted at
   `studies/git4-wave176-landing-1212.md:136`) therefore waited 91538 s (25h25m38s,
   derived Q+M) before landing, and it landed 1524 s (25m24s) after the subject's wave
   flip. The old row's remote branch sha quoted by the predecessor (`914304e9b5e3`) no
   longer resolves in this clone; the landed commit, not the old branch tip, is the
   evidence. A seat-keyed audit, or an audit that carried the predecessor's list forward,
   would now be wrong in both directions: it would call a landed row standing while
   calling the seat "cleared" by the new landing.
2. **git4's separate READY-flipped blocked row** is named by the brief (tier B) but its
   row id is NIC in this clone; the landing of `t_2612121252487a69e8` does not clear it,
   because the gate decides one row id at a time.
3. **The 7 HELP-blocked rows still stand blocked** (tier B), and the separate blocked
   rows of the git29/git41 seats are separate from those seats' landed rows. A landing
   wave zeroes seats, not every row a seat holds.
4. **This study row** `t_261212134746b0d879` is itself separate: filed 2026-12-12T13:47:46Z
   (D, row-id digits), after the wave, and its landing will be audited only if keyed by
   its own row id.

## Findings

1. **Squash identity is clean at PASS-ID, and no better.** `63ba517` names the row id,
   is an ancestor of HEAD, changes only the allocated study file (368 insertions), and
   its blob equals the blob at HEAD. But the READY sha `b28cd7ca` is not an object, so
   there is no builder head to diff; PASS-EQUIV is ungradeable for this row from this
   clone. The same ceiling as the sibling wave-186 audits, stated rather than hidden.
2. **The landed READY stanza is defective as identity, in two measurable ways.** Its
   branch suffix is `26121252487a69e8`, while the row id suffix is `2612121252487a69e8`:
   the branch string drops the `12` at index 6-7 (the day digits). Its short sha
   `b28cd7ca` also appears as the READY sha of the seat's previous study row
   `t_2612121202087d96d6` (`studies/git4-wave176-landing-1212.md:325`); one short sha
   cannot be the true builder head of two different rows, and neither reference resolves.
   A lander that paired READY to a branch or trusted the READY sha as the row's identity
   would fail or mispair; what actually identifies the landing is the row id inside the
   commit subject. This is a text-level finding: the real branch may have been correct,
   and the clone cannot tell — but the gate reads the text, so the text is what matters.
3. **READY->LANDED must stay a bracket here.** The READY instant is not in the clone;
   the in-tree note reader drops the `at` field (`burst/supervisor.py:102-106`), and the
   landed stanza carries no time. The instant is bracketed by the study freeze
   (13:23:42Z) and the squash (13:41:28Z), giving READY->squash <= 1066 s and
   READY->flip <= 1260 s. The 194 s commit->LANDED is a point and a different stage pair;
   quoting it as READY latency would be a 5x-6x understatement of the possible wait.
4. **The lag band is wave composition, not lander speed.** Lags run 190-224 s for rows
   served by one lander in one drain; the identity `lag = tail wait + dwell + flush
   position` holds for all 18, and the band equals commit span minus flip span. The
   subject's 194 s = 9 s tail + 133 s dwell + 52 s flush. Order is preserved 18 of 18 on
   both clocks, so a row's lag says where it sat in the drain, not how fast the lander
   worked on it. Do not tune a per-row latency target from one wave.
5. **A frozen "standing" list goes stale in minutes, not days.** The old same-seat row
   was correctly unlanded at the predecessor's 13:23:42Z freeze and correctly landed at
   14:10:06Z, 25m24s after the wave flip. Both audits were right at their own freeze, and
   copying either list forward past its freeze would be wrong. The unit that stays true
   is the row id plus a live re-measure at the current HEAD, not the seat and not a
   snapshot.
6. **The wave is fully enumerated on both clocks.** 18 allocated hub flips (tier B) and
   19 git commits (tier M) with the 19th named (git11's unallocated row); no hub second
   is borrowed from the git clock and no order inversion exists. The subject's 194 s lag
   is 4 s above the band minimum and 30 s below the maximum — a position, not a pause.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (1-5, 5 best): **C1** false-close avoided (0.40) ·
**C2** stale/standing rows re-measured at freeze (0.30) · **C3** per-row latency and
identity truth kept (0.20) · **C4** cost to run (0.10, 5 = cheapest).

| Option | C1 0.40 | C2 0.30 | C3 0.20 | C4 0.10 | Weighted |
|---|---|---|---|---|---|
| A. Per-row-id sweep at every batch, re-measuring each standing row at the current HEAD, and machine-checking the READY branch against the row id and a READY sha for reuse (winner) | 5 | 5 | 5 | 4 | **4.90** |
| B. Trust the zero-open probe / seat-level "cleared" as per-row landed evidence | 1 | 1 | 2 | 5 | 1.60 |
| C. Pair a landing to the READY branch string or the READY sha | 2 | 2 | 1 | 5 | 2.10 |
| D. Carry the previous audit's standing-row list forward | 3 | 1 | 3 | 5 | 2.60 |

Arithmetic: A = 2.00+1.50+1.00+0.40 = 4.90. B = 0.40+0.30+0.40+0.50 = 1.60.
C = 0.80+0.60+0.20+0.50 = 2.10. D = 1.20+0.30+0.60+0.50 = 2.60.

**Winner: Option A.** It is the only option that reads state in the unit the gate decides
(row id, Finding 6) and it keeps both the latency and the identity honest (Findings 3-4).
C is refuted by the malformed branch and the reused sha (Finding 2). B is refuted by the
old row landing 1524 s after the wave while the seat probe read zero open (Finding 5).
D produced a correct-but-expired list within 25 minutes (Finding 5). This is the
predecessor's per-row sweep winner, now with two new red facts — a defective READY branch
and a reused READY sha — and it should become a check (red then green), not stay a
sentence in notes, per the kit rule for a fault corrected twice.

## First executable step

Follow-up builder row, stdlib only, no this-row code change: a check over `studies/`
that, for every landed study payload, (a) extracts the file's own study row id and its
`READY <branch> <sha>` line and fails when `branch != burst/<rowid>`, (b) fails when the
same READY sha appears on two different study rows, and (c) sweeps rows reported
standing in an earlier study and flags any that now has an ancestor commit naming it.
Red test cases: the `git4-wave181` payload (malformed branch + reused `b28cd7ca`) ->
flag; corrected branch and unique sha -> clean; the old row `t_261211022142176eae`
landed after the predecessor freeze -> no standing flag; a row with no landed commit ->
standing flag; FIX after READY -> hold, no flag.

## Risks and open questions

- **Hub note times are not in the clone.** `burst/supervisor.py:102-106` drops the event
  `at`, so claim/SEEN/FIX seconds and the exact READY instant are unreadable here; only
  the brief's quoted flip seconds and the landed text are usable, and both are labelled.
- **READY sha `b28cd7ca` is unresolvable and shared.** It cannot be diffed and cannot be
  a per-row identity in both places it appears. Why it was reused is not in the clone.
- **The branch typo may be text-only.** The real branch may have been named correctly;
  the landed stanza is the evidence, and the gate reads text. The mechanism is not claimed.
- **The old row's READY second is tier Q.** It comes from a predecessor study, not a live
  note read; the 91538 s wait is a quoted bound, not a re-measured point.
- **Ref reads are fetch-time.** No network calls were made; remote tips are whatever this
  clone held at the 17:32:35Z freeze.
- **"19 rows" vs "18 seats".** The 19th commit is git11's unallocated row; its flip second
  is not in the brief, so its lag is not stated.

## Sources

Reference date is the study date at the top. Tool sources within 60 days; method sources
within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects measured this run | 2026-12-12 | `63ba517`, parent `7437969`, `f6e67c9`, 19-commit chain; commands at 17:32:35Z, HEAD `a578f34` | tool (60d) | Subject PASS-ID, wave table, old row now landed |
| 2 | tool, subject's landed payload | 2026-12-12 | `studies/git4-wave181-landing-1212.md:1-368`, blob `1a2956c` | tool (60d) | READY stanza, freeze 13:23:42Z, branch/sha fields |
| 3 | tool, same-seat predecessor | 2026-12-12 | `studies/git4-wave176-landing-1212.md:1-329` (landed `9443cae`, 12:39:58Z) | tool (60d) | Tier method; old-row READY at `:136`; reused READY sha at `:325` |
| 4 | tool, same-seat wave-27b audit | 2026-12-12 | `studies/git4-wave27b-landing-1212.md:1-295` | tool (60d) | Per-row sweep winner and READY bracket method |
| 5 | tool, double-landing audit (R1-R5) | 2026-12-11 | `studies/git2-double-landing-1212.md:102,190-212` | tool (60d) | Commit->LANDED is a proxy; first-try cohort norm |
| 6 | tool, land gate and note reader | 2026-12-09 | `superleader/land_gate.py:43-59,110-159`; `burst/supervisor.py:102-106` | tool (60d) | Per-row gate unit; the `at` field is dropped |
| 7 | tool, freshness age classes | 2026-12-10 | `tools/study_freshness_check.py:30,73-77` | tool (60d) | This table's classes |
| 8 | tool, row-id filing validation | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148,197-199` | tool (60d) | Filing instant from row-id digits (D tier) |
| 9 | tool, sibling fill18 audit of the same wave (independent) | 2026-12-12 | commit `608f921`, `studies/git2-wave186-landing-1212.md` | tool (60d) | Corroboration only: 19 commits, 190-224 s band, dwell 133 s, order 18 of 18 |
| 10 | method, queueing identity (proven math, named any-age, kept out of the dated count) | no date (proven math) | `lag = tail wait + dwell + flush position` on one work-conserving drain | method, any age named | Why the lag band is composition, not per-row speed |

In-threshold dated sources: rows 1-9 (all 2026-12-09 to 2026-12-12, within 60 days);
row 10 is kept out of the tool tally by its method class; the >=5 floor is met by rows 1-9
alone.

## FILES

- studies/git4-wave186-landing-1212.md (new; this row's only file)

## CHECK

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave186-landing-1212.md`
-> `48` (floor >= 5).
Freshness: `python3 tools/study_freshness_check.py studies/git4-wave186-landing-1212.md`
-> `dated=11 oldest=2026-12-09 reference=2026-12-12`, exit 0.
Scope: `git status --porcelain` before commit shows ` M opencode.json` (pre-existing
harness edit, excluded) and `?? studies/git4-wave186-landing-1212.md`; this row commits
only the studies file.
Suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 83.43s`
(checker sub-agent run, 2026-12-12).

## READY

READY burst/t_261212134746b0d879 e570ad24

(The sha names the commit carrying this study's check lines; the final commit adds only
this READY line.)
