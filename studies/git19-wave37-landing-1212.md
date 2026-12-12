# Wave-37 landing at 06:19:46Z: git19 fill23b row — squash `ef202ab1` replayed, 18th in git order from `efb463ec`

Slug: `git19-wave37-landing-1212` · Date: 2026-12-12 · Seat: git19 · Row: t_26121206233083b38c (this study) · Subject row: t_26121205491705f2f7

FILES: studies/git19-wave37-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git19, SL-GOAL fill23 `git19-wave35-landing-1212`,
  t_26121205491705f2f7, brief-stated done 2026-12-12T06:19:46Z) as part of fill23b's
  twenty-three studies for seats zeroed by the 2026-12-12T06:18:08Z-06:20:17Z landing
  wave (129 s enumerated span, 25+ git rows checker-counted, tier B): its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, brief-404/mirror lag if any, then >=5 dated sources and
  a ranked fleet lesson (first = do first). Deliverable is this one file; nothing
  else changes. Done-when 0 checked first: the allocated slug was absent from
  `studies/` on 2026-12-12 (brief CHECK red, grep exit 2), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline, two-clock pairing by row id
  and gate-leg table shape come from the subject row's own delivered study,
  `studies/git19-wave35-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gap only this file fills: this wave's
  git chain is replayable in the clone (2026-12-12) and continues past the brief's
  23 enumerated flips, so git order, hub order and both lags can be checked for all
  23 enumerated flips plus the unenumerated commits in-chain — hub note seconds
  (READY/SEEN/FIX) stay tier B/NIC and are never upgraded by analogy to the prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T06:57:13Z,
  HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (committer
  2026-12-12T01:53:20-05:00 = 2026-12-12T06:53:20Z). Subject commit
  `ef202ab14162adaf7baf9ccbf7cdcef27d303751` resolves, is an ancestor of HEAD,
  names seat git19 + subject row id in its subject, has parent
  `bef123b5d8d6e934596bb6f789ccb0baaea146f7` (the git16 wave34 commit), tree
  `646ac699100e937113a5b087125994a6472a6c79`, and adds exactly
  `studies/git19-wave35-landing-1212.md` (1 file, 308 insertions); its blob at the
  landed commit equals its blob at HEAD
  (`7066a697ca74ec275191997ba08057bfd6612fab`, empty `git diff` for the path).
  Brief-stated (tier B, hub): wave flip window 2026-12-12T06:18:08Z-06:20:17Z
  (129 s enumerated span), subject flip 2026-12-12T06:19:46Z, leader probe
  2026-12-12T06:23:03Z (OPEN=0 for the twenty-three allocated seats). No board DB in
  clone (`.gitignore:8` excludes `.superleader/`), and `tools/test_study_door.py`
  named by the kit does not exist in this checkout (`tools/` holds only
  `study_freshness_check.py`, verified 2026-12-12), so this STUDY note ships inside
  the deliverable per precedent (`studies/git19-wave35-landing-1212.md:42-48`,
  2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent
  file, 2026-12-12); (2) replay the subject commit in git (resolve, ancestor,
  subject, parent, tree, files, committer UTC converted from -05:00) and verify
  squash equivalence as far as the clone allows — parent diff is the single
  allocated file and the blob is unchanged at HEAD, and exactly one commit in
  `git log --all` carries the subject tree, so the builder's original head is
  not reachable to diff against (labelled a limit, not a proof against it);
  (3) replay the linear git chain from `efb463ec` (parent `2a2d6991d561`) through
  the 23 enumerated hub seconds and onward past git40, compare orders and compute
  lags/gaps with stdlib `datetime`; (4) grade each note-chain leg M / B / D / NIC;
  (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave37-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries
  the subject row id + a tier per timestamp and the LANDED sha; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first;
  `git status` shows only this studies file added by this row (pre-existing harness
  `opencode.json` edit excluded, see Scope note); `python3 -m pytest -q` green with
  its last line on the RESULT line.

## Question

The subject row's own study answered what a clone could verify about the previous
wave's landing (`studies/git19-wave35-landing-1212.md:1`, 2026-12-12). This study
audits that row's *own* landing in the next wave: when the burst_lander flipped it
at the brief-stated second 2026-12-12T06:19:46Z, what could a clone verify
afterward — the note chain, the READY->LANDED latency, first-try vs FIX-rounds,
any brief-404/mirror lag — and what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T05:49:17Z (tier D,
row-id digits); subject git committer stamp 2026-12-12T06:13:53Z (tier M, from
2026-12-12T01:13:53-05:00); hub flip window 2026-12-12T06:18:08Z-06:20:17Z
(tier B, enumerated); first-25 git chain window 2026-12-12T06:09:55Z-06:15:43Z
(tier M); leader probe 2026-12-12T06:23:03Z (tier B); this replay freeze
2026-12-12T06:57:13Z at HEAD `406e2828` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time and blob below (`git log --all`, `git show`,
  `git diff`, `git merge-base`).
- **B (brief/hub-stated 2026-12-12):** the 23 enumerated `done_at` seconds, the
  wave window, the first-flip label, the probe, and the other-open-rows
  context. No board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-148`); lags, gaps and positions
  computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for
  the subject row, and any brief-404/mirror-lag artefact for it. Absence is
  reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612...` decodes to 2026-12-12T05:49:17Z | 2026-12-12T05:49:17Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git19 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; builder head sha not reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Landed squash commit `ef202ab14162`, subject names git19 + t_26121205491705f2f7, parent `bef123b5d8d6` (git16 wave34 commit), 1 file (`studies/git19-wave35-landing-1212.md`, 308 insertions) | committer 2026-12-12T06:13:53Z | M | Squash equivalence within clone reach: parent->commit diff is exactly the allocated file (`A` only), blob at landed == blob at HEAD `406e2828` (empty path diff), commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries tree `646ac699100e` | Identity against the builder's original head — that tree is not in this clone (searched 2026-12-12), so no direct tree-diff vs the READY sha is possible; labelled PASS-ID, not PASS-EQUIV |
| 5 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T06:19:46Z | B | Wave position (table below); apparent lag vs row 4 is 353 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 353 s proximity |
| 6 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | A hold condition that did not visibly fire: one landed commit, no FIX artefact | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 05:49:17Z) -> git squash (M, 06:13:53Z) = 1476 s (24m36s); filing ->
hub flip (B, 06:19:46Z) = 1829 s (30m29s); git squash -> hub flip = 353 s (M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no
READY->squash or READY->flip interval is stated anywhere in this study. One
bound is labelled inference, not a timestamp: if the lander applied the gate in
`superleader/land_gate.py:110-159` (2026-12-09), a READY naming the landed sha
must have preceded the squash at 2026-12-12T06:13:53Z. The subject file's own
writing-time freeze (`2026-12-12T05:56:14Z` at
`studies/git19-wave35-landing-1212.md:31`) puts the finished file 1059 s
(17m39s) before its squash stamp — a content-existence bound (M+B-derived),
not the READY second.

## Wave position — 23 enumerated hub flips against the git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `406e2828`; lags/gaps are derived (M+B). The brief
states git2 was the FIRST flip (2026-12-12T06:18:08Z, tier B); the git chain
independently starts at the git2 commit (`efb463ec`, 2026-12-12T06:09:55Z,
parent `2a2d6991d561`, the git9 wave33 commit) and its 23 enumerated seats end
at the git40 commit (`1bea9e64`, 2026-12-12T06:15:43Z, 25th commit from
`efb463ec`). The commits form one linear parent chain (each parent is the
previous chain commit, tier M), and the chain does not stop at git40: it
continues 21 more commits (tier M, committer 2026-12-12T06:24:38Z-06:27:21Z,
ending `3ac874c7` git6 wave35) before the Feed HEAD commit `406e2828`
(2026-12-12T06:53:20Z, tier M). Hub seconds for those later commits are not in
the brief, so the brief's window end is the last *enumerated* flip, not the
last flip of the wave.

| Pos (of 23 enum.) | Seat | Git pos (from `efb463ec`) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git2 | 1 | `efb463ec` | 2026-12-12T06:09:55Z | 2026-12-12T06:18:08Z | 493 |
| 2 | git4 | 2 | `1dc31dea` | 2026-12-12T06:10:16Z | 2026-12-12T06:18:14Z | 478 |
| 3 | git1 | 3 | `b3fad8bf` | 2026-12-12T06:10:40Z | 2026-12-12T06:18:21Z | 461 |
| 4 | git5 | 4 | `3b9cfcc7` | 2026-12-12T06:11:06Z | 2026-12-12T06:18:25Z | 439 |
| 5 | git7 | 6 | `204c0454` | 2026-12-12T06:12:04Z | 2026-12-12T06:18:42Z | 398 |
| 6 | git33 | 7 | `6d693c9f` | 2026-12-12T06:12:15Z | 2026-12-12T06:18:50Z | 395 |
| 7 | git20 | 8 | `30895987` | 2026-12-12T06:12:21Z | 2026-12-12T06:18:55Z | 394 |
| 8 | git32 | 9 | `b3bd1a62` | 2026-12-12T06:12:26Z | 2026-12-12T06:18:58Z | 392 |
| 9 | git26 | 10 | `ef4e6254` | 2026-12-12T06:12:39Z | 2026-12-12T06:19:02Z | 383 |
| 10 | git28 | 11 | `b0fa3ec2` | 2026-12-12T06:12:45Z | 2026-12-12T06:19:08Z | 383 |
| 11 | git13 | 12 | `8c4b27b8` | 2026-12-12T06:12:55Z | 2026-12-12T06:19:13Z | 378 |
| 12 | git22 | 13 | `18fd2f15` | 2026-12-12T06:13:11Z | 2026-12-12T06:19:19Z | 368 |
| 13 | git12 | 14 | `eea772fd` | 2026-12-12T06:13:24Z | 2026-12-12T06:19:27Z | 363 |
| 14 | git14 | 15 | `00f91f0d` | 2026-12-12T06:13:31Z | 2026-12-12T06:19:31Z | 360 |
| 15 | git36 | 16 | `3d2b15e8` | 2026-12-12T06:13:38Z | 2026-12-12T06:19:36Z | 358 |
| 16 | git16 | 17 | `bef123b5` | 2026-12-12T06:13:45Z | 2026-12-12T06:19:42Z | 357 |
| 17 | **git19 (subject)** | **18** | **`ef202ab1`** | **2026-12-12T06:13:53Z** | **2026-12-12T06:19:46Z** | **353** |
| 18 | git37 | 19 | `9d9e9262` | 2026-12-12T06:14:03Z | 2026-12-12T06:19:51Z | 348 |
| 19 | git17 | 20 | `9c95806f` | 2026-12-12T06:14:25Z | 2026-12-12T06:19:54Z | 329 |
| 20 | git34 | 21 | `c07b04c5` | 2026-12-12T06:15:02Z | 2026-12-12T06:19:58Z | 296 |
| 21 | git23 | 22 | `57ae91f2` | 2026-12-12T06:15:12Z | 2026-12-12T06:20:06Z | 294 |
| 22 | git39 | 24 | `3cf525ba` | 2026-12-12T06:15:35Z | 2026-12-12T06:20:15Z | 280 |
| 23 | git40 | 25 | `1bea9e64` | 2026-12-12T06:15:43Z | 2026-12-12T06:20:17Z | 274 |

Git order and hub order are identical for all 23 enumerated seats (M+B,
2026-12-12): position 17 of 23 enumerated on the hub clock, 18th from
`efb463ec` on the git clock, 98 s after the first enumerated flip on the hub
clock (derived B) and 238 s after the first chain commit on the git clock
(derived M). Lags run 274-493 s (median 368 s, derived M+B) and decrease
monotonically across the enumerated seats; the subject's 353 s sits inside
that band, 15 s below the median. Enumerated hub gaps: median 5 s, min 2 s,
max 17 s (22 gaps, derived B) — the 17 s gap (git5 2026-12-12T06:18:25Z ->
git7 2026-12-12T06:18:42Z) spans the unenumerated git3 SL-PLAN commit
(`9a4dd8a1`, 2026-12-12T06:11:33Z, tier M) between them, so it overstates any
true hub pause; the next-largest enumerated gap, 9 s (git23 -> git39), spans
the unenumerated git6 SL-PLAN commit (`375a53e8`, 2026-12-12T06:15:23Z, tier M).
The 2 git-chain commits inside the first 25 that the allocation does not
enumerate (tier M, 2026-12-12; hub seconds not in the brief) are git3
`9a4dd8a1` 2026-12-12T06:11:33Z (SL-PLAN round 32 areas I, row
t_2612120552575c3eae) and git6 `375a53e8` 2026-12-12T06:15:23Z (SL-PLAN round
32 areas E F, row t_261212055258ad8e44). Git-clock gaps across the first 25
chain: median 11 s, min 5 s, max 37 s (derived M), the 37 s gap sitting
between git17 (2026-12-12T06:14:25Z) and git34 (2026-12-12T06:15:02Z). Lags
shrink monotonically across the enumerated wave (493 s at the head to 274 s
at the tail, derived M+B) because the git clock runs at a median 11 s/commit
in this block while the hub clock runs at a median 5 s/flip — a cadence
description, labelled inference, not a measured cause and never a per-row
latency. The last enumerated hub second is git40 at 2026-12-12T06:20:17Z
(tier B); it is the brief's window end but not the git chain's end (tier M,
chain continues to `3ac874c7` at 2026-12-12T06:27:21Z), so identity of that
last enumerated flip still rests on the row id in its subject, never on the
two clocks agreeing.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_26121206233083b38c (2026-12-12, tier B): the
burst_lander landed 25+ git rows on 2026-12-12 (done_at
2026-12-12T06:18:08Z-06:20:17Z checker-counted; wave may have continued),
zeroing the twenty-three allocated seats (leader probe 2026-12-12T06:23:03Z
OPEN=0 each); ~26 claimed git rows remained post-wave (READY-no-verdict
pre-wave snapshot) — cite that state at the brief freeze, never later;
Fill16b/fill5b rows stood claimed-stuck on a BURST brief-404 (mirror lag) —
for other seats, not this subject row, and its branch is not rebuilt here;
git15's row stood todo re-offered with its FIX closed (main `3adb381`, tier B)
and orchestrator resume pending engine (evidence only — never merged with any
git stamp here); and 7 HELP-blocked rows still stood blocked as separate rows —
for git13 and git28 the brief states explicitly that their blocked rows are
separate from the landed rows audited here (git19 carries no such note).
Seats landing one row in this wave does not clear any other row of the same
seat; this audit keys by row id throughout.

## Findings

1. **Squash identity for the subject is clean, single-file and chain-linked.**
   Commit `ef202ab14162` (2026-12-12T06:13:53Z, tier M) names git19 + the
   subject row id, its parent is the immediately preceding wave commit
   (`bef123b5`, git16 wave34), its parent diff adds only
   `studies/git19-wave35-landing-1212.md` (308 insertions), the file blob
   is unchanged at HEAD `406e2828`, and the commit is an ancestor of HEAD.
   No wrong-sha or extra-file land hides in this row.
2. **Builder-side equivalence is the one leg the clone cannot close.** Exactly
   one commit in `git log --all` (2026-12-12) carries the subject tree
   `646ac699100e`, so the builder's original READY head is unreachable here and
   no direct tree-diff against it exists. The honest grade is PASS-ID
   (subject/parent/files/blob) with the READY-sha diff NIC — the brief's
   "verify squash equivalence yourself" is discharged to exactly that limit.
3. **READY->LANDED latency and first-try are unmeasurable for this row.**
   Claim/SEEN/READY/FIX seconds are NIC (no board DB in clone,
   `.gitignore:8`); the computable intervals are filing->squash 1476 s (D+M)
   and filing->flip 1829 s (D+B), with squash->flip 353 s (M+B). Any sentence
   of the form "git19 landed first-try after a N-minute READY wait" would
   invent a READY second; this study writes none. No brief-404/mirror-lag
   artefact for this row is in the clone either (NIC); the brief's Fill16b
   brief-404 note covers other seats' rows and proves nothing here.
4. **Two clocks, same order for the enumerated 23, ~368 s apart (median).**
   Git squash stamps (2026-12-12T06:09:55Z-06:15:43Z for the first 25, tier M)
   and hub flips (2026-12-12T06:18:08Z-06:20:17Z enumerated, tier B) enumerate
   the 23 seats in identical order, lags 274-493 s (median 368 s, derived
   M+B), decreasing monotonically — 141 s above the prior wave's enumerated
   median of 227 s (`studies/git19-wave35-landing-1212.md:165`, 2026-12-12;
   derived M+B then), a cadence change to describe, never pooled into a
   per-row latency. Order agreement corroborates the pairing; identity still
   rests on the row id inside each commit subject.
5. **The enumerated block is 25 git commits / 23 hub seconds, and the chain
   continues past it.** The 2 unenumerated commits inside the first 25
   (tier M) are git3 (`9a4dd8a1`, 2026-12-12T06:11:33Z) and git6 (`375a53e8`,
   2026-12-12T06:15:23Z), so the subject is "17th of 23 enumerated (hub) /
   18th from `efb463ec` (git)" — never "18th of 25" on the hub clock. Unlike
   the prior wave, git40 is not the chain's last commit: 21 further linear
   commits follow it in git (tier M, 2026-12-12T06:24:38Z-06:27:21Z) whose hub
   seconds the brief does not enumerate, so the brief's window end
   2026-12-12T06:20:17Z (tier B) must be read as last-enumerated, not
   last-flipped. Enumerated-gap statistics (max 17 s) span unenumerated
   flips and must not be read as hub pauses.
6. **Seat landing does not clear a seat's other rows.** git13 and git28
   landed rows in this wave (tier B+M, 2026-12-12) while their separate
   HELP-blocked rows stayed blocked (brief, tier B). Audits keyed by seat
   instead of row id would merge these; this audit keys by row id throughout.
   The same recursion applies to this study family itself: the subject row
   landed by writing the prior wave's audit, and this audit of that landing
   is itself a row whose landing will be audited only if keyed by its own
   row id.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a
   git-reachable artefact** — newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, builder head sha — before the burst branch dies. This wave
   is the cost again: for the subject row on 2026-12-12 every gate-leg second
   is NIC forever from clone evidence, and only the squash commit survives.
2. **Enumerate every hub `done_at` second for a wave, including its
   continuation, before ranking hub positions.** Here the brief enumerates
   23 flips (2026-12-12, tier B) while the git chain runs at least 46 commits
   from `efb463ec` to `3ac874c7` (tier M) plus the unenumerated git3/git6
   SL-PLAN commits inside the first 25; until enumerated, write "17th of 23
   enumerated (hub) / 18th from `efb463ec` (git)" and never name a hub second
   for `9a4dd8a1`, `375a53e8` or any commit past git40 from the git clock.
3. **Record the builder head sha where the squash can be diffed against it**
   (landed commit body or LANDED note). Here the subject tree is unique in the
   clone (2026-12-12), so equivalence stops at PASS-ID; a recorded head sha
   would have made it a direct tree-diff.
4. **Grade every landing in separate totals** — git identity (M), gate legs
   (B/NIC), strict evidence==LANDED (NIC in clone) — and never merge them into
   one "verified". Subject verdict: PASS-ID (M), flip second tier B, latency
   and first-try NIC. A median lag (368 s here, 2026-12-12, derived M+B; 227 s
   in the prior wave) is a description of the lander cadence, never a per-row
   latency proof.
5. **State clock, tier and freeze per timestamp; pair by row id.** Git stamps
   (M, converted from -05:00) and hub seconds (B) differ by 353 s for the
   subject (2026-12-12T06:13:53Z vs 2026-12-12T06:19:46Z); deriving a lag is
   allowed with tiers labelled, deriving identity from proximity or from
   order-agreement alone is not.
6. **Keep seat and row apart in every fleet count.** A seat landing one row in
   a wave (git13/git28 here, tier B+M, 2026-12-12) leaves its separate blocked
   rows untouched; seat-keyed tallies would silently clear or double-count
   them — and would double-count audit-of-audit rows whose subject is itself
   a landing study.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git19-wave35-landing-1212.md` (subject study landed by commit `ef202ab1`: tier discipline, two-clock method, writing-time freeze bound at line 31, harness-edit precedent, prior median lag at line 165) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S3 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-148, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S4 | `studies/git19-wave28-landing-1212.md` (precedent wave audit: tier grades, PASS-ID discipline, position wording) | 2026-12-12 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S6 | Brief for row t_26121206233083b38c (hub tier B: flip window 2026-12-12T06:18:08Z-06:20:17Z, 23 enumerated `done_at` incl. subject 06:19:46Z, probe 2026-12-12T06:23:03Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S7 | This round's git replay at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1`, freeze 2026-12-12T06:57:13Z (linear chain from parent `2a2d6991d561`, subject parent/tree/blob, lag/gap arithmetic, continuation to `3ac874c7`) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `studies/evidence-sha-discipline-1210.md` (landed / READY / evidence-target SHA definitions; Date line 3) | 2026-12-11 | tool (within 60d) |

8 dated sources; all are within 60 days of 2026-12-12, so the 2-year method
class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone, and no
number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave37-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by checker re-run and re-measured after this line: grep count `107` (exit 0);
`python3 tools/study_freshness_check.py studies/git19-wave37-landing-1212.md` exit 0 (`dated=13 oldest=2026-12-09 reference=2026-12-12`, on this same dated line).
