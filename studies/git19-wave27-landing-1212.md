# Wave-27 landing at 02:27:46Z: git19 fill8 row — squash `0898239` replayed, 3rd of 25 in git order

Slug: `git19-wave27-landing-1212` · Date: 2026-12-12 · Seat: git19 · Row: t_261212023455e7c33a · Subject row: t_261212012817bcac62

FILES: studies/git19-wave27-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/fill19-fill27-landed-rate-1212.md:14-16` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git19, SL-GOAL fill8 `fill19-fill27-landed-rate-1212`,
  t_261212012817bcac62, brief-stated done 2026-12-12T02:27:46Z) as part of fill20's
  twenty studies for seats zeroed by the 02:27:41Z-02:28:38Z landing wave: its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Deliverable is this one file; nothing else changes.
  Done-when 0 checked first: the allocated slug was absent from `studies/` on
  2026-12-12 (no `*wave27*`, no `git19-wave27*`), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline and gate-leg table shape come
  from `studies/git37-wave25-landing-1212.md` (2026-12-12); the two-clock method
  (git committer time kept apart from hub `done_at`, paired by row id only) is owned
  by the subject study itself, `studies/fill19-fill27-landed-rate-1212.md`
  (2026-12-12); the lander rule mirrored is `superleader/land_gate.py` (2026-12-09).
  The gap only this file fills: this wave's full 25-commit git chain is replayable
  in the clone, so git order, hub order and both lags can be checked for all
  20 enumerated flips plus the 5 unenumerated git commits — hub note seconds
  (READY/SEEN/FIX) stay tier B/NIC and are never upgraded.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T02:57:53Z,
  HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Subject commit
  `0898239b9f526c42134eeaa0c34afbf3a4d55be2` resolves, is an ancestor of HEAD,
  names seat git19 + subject row id in its subject, has parent `1c5f831e2c20`
  (the git21 wave commit), tree `0b35f6d1a6bfb20ff6c8051af8f5e4d188e8a1d7`, and
  adds exactly `studies/fill19-fill27-landed-rate-1212.md` (1 file, 350 insertions);
  its blob at the landed commit equals its blob at HEAD
  (`37638aab9aa8faa1ec314023f92e1098e745aedb`, empty `git diff` for the path).
  Brief-stated (tier B, hub): wave flip window 2026-12-12T02:27:41Z-02:28:38Z
  (57 s span), subject flip 2026-12-12T02:27:46Z, leader probe 2026-12-12T02:34:33Z
  (OPEN=0 for the 20 allocated seats). No board DB in clone (`.gitignore:8`
  excludes `.superleader/`), and `tools/test_study_door.py` named by the kit does
  not exist in this checkout (`tools/` holds only `study_freshness_check.py`,
  verified 2026-12-12), so this STUDY note ships inside the deliverable per
  precedent (`studies/fill19-fill27-landed-rate-1212.md:20-23`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent
  file, 2026-12-12T02:57:53Z); (2) replay the subject commit in git (resolve,
  ancestor, subject, parent, tree, files, committer UTC converted from -05:00)
  and verify squash equivalence as far as the clone allows — parent diff is the
  single allocated file and the blob is unchanged at HEAD, and exactly one commit
  in `git log --all` carries the subject tree, so the builder's original head is
  not reachable to diff against (labelled a limit, not a proof against it);
  (3) replay all 25 commits of the wave chain `dc13aad^..e89b71a` and the 20
  enumerated hub seconds, compare orders and compute lags/gaps with stdlib
  `datetime`; (4) grade each note-chain leg M / B / D / NIC; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave27-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries
  the subject row id + a tier per timestamp and the LANDED sha; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first;
  `git status` shows only this studies file added by this row (pre-existing harness
  `opencode.json` edit excluded, see Scope note); `python3 -m pytest -q` green with
  its last line on the RESULT line.

## Question

The subject row's own study answered the fill19/fill27 landed rates at the earlier
2026-12-12T01:27:04Z freeze (`studies/fill19-fill27-landed-rate-1212.md:1`,
2026-12-12). This study audits that row's *second* landing: when the burst_lander
flipped it at the brief-stated second 2026-12-12T02:27:46Z, what could a clone
verify afterward — the note chain, the READY->LANDED latency, first-try vs
FIX-rounds — and what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T01:28:17Z (tier D,
row-id digits); subject git committer stamp 2026-12-12T02:24:17Z (tier M, from
2026-12-11T21:24:17-05:00); hub flip window 2026-12-12T02:27:41Z-02:28:38Z
(tier B); git wave chain window 2026-12-12T02:24:12Z-02:25:20Z (tier M);
leader probe 2026-12-12T02:34:33Z (tier B); this replay freeze
2026-12-12T02:57:53Z at HEAD `a6c0856` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time and blob below (`git log --all`, `git show`,
  `git diff`, `git merge-base`).
- **B (brief/hub-stated 2026-12-12):** the 20 enumerated `done_at` seconds, the
  first/last-flip labels, the probe, and the other-open-rows context. No board
  artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions
  computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for
  the subject row. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612...` decodes to 2026-12-12T01:28:17Z | 2026-12-12T01:28:17Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git19 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:51,145-147`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; builder head sha not reachable | NIC (form: M, `superleader/land_gate.py:45-47,139-143`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Landed squash commit `0898239b9f52`, subject names git19 + t_261212012817bcac62, parent `1c5f831e2c20` (git21 wave commit), 1 file (`studies/fill19-fill27-landed-rate-1212.md`, 350 insertions) | committer 2026-12-12T02:24:17Z | M | Squash equivalence within clone reach: parent->commit diff is exactly the allocated file (`A` only), blob at landed == blob at HEAD `a6c0856` (empty path diff), commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries tree `0b35f6d1a6bf` | Identity against the builder's original head — that tree is not in this clone (searched 2026-12-12), so no direct tree-diff vs the READY sha is possible; labelled PASS-ID, not PASS-EQUIV |
| 5 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T02:27:46Z | B | Wave position (table below); apparent lag vs row 4 is 209 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 209 s proximity |
| 6 | No FIX after the newest READY (K05); first-try? | no FIX second in clone | NIC (rule: M, `superleader/land_gate.py:134-137`) | A hold condition that did not visibly fire: one landed commit, no FIX artefact | A per-row first-try verdict — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 01:28:17Z) -> git squash (M, 02:24:17Z) = 3360 s (56m00s); filing ->
hub flip (B, 02:27:46Z) = 3569 s (59m29s); git squash -> hub flip = 209 s (M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no
READY->squash or READY->flip interval is stated anywhere in this study. One
bound is labelled inference, not a timestamp: if the lander applied the gate in
`superleader/land_gate.py:110-159` (2026-12-09), a READY naming the landed sha
must have preceded the squash at 2026-12-12T02:24:17Z. The subject file's own
writing-time HEAD (`73d19559f212`, committer 2026-12-12T01:52:47Z, at
`studies/fill19-fill27-landed-rate-1212.md:10-12`) puts the finished file in the
clone 1890 s (31m30s) before its squash stamp — a content-existence bound
(M+B-derived), not the READY second.

## Wave position — 20 enumerated hub flips against the 25-commit git chain

Tier B seconds and stamps are the brief's allocation (2026-12-12); git columns
are tier M replayed 2026-12-12 at HEAD `a6c0856`; lags/gaps are derived (M+B).
The brief states git13 was the FIRST flip and git2 the LAST of the 25-wave
(2026-12-12, tier B); the git chain independently starts at the git13 commit
(`dc13aad`, 2026-12-12T02:24:12Z) and ends at the git2 commit (`e89b71a`,
2026-12-12T02:25:20Z).

| Pos (of 20 enum.) | Seat | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git13 | `dc13aad` | 2026-12-12T02:24:12Z | 2026-12-12T02:27:41Z | 209 |
| 2 | git21 | `1c5f831` | 2026-12-12T02:24:14Z | 2026-12-12T02:27:44Z | 210 |
| 3 | **git19 (subject)** | **`0898239`** | **2026-12-12T02:24:17Z** | **2026-12-12T02:27:46Z** | **209** |
| 4 | git28 | `c3cace1` | 2026-12-12T02:24:19Z | 2026-12-12T02:27:49Z | 210 |
| 5 | git12 | `3f45433` | 2026-12-12T02:24:23Z | 2026-12-12T02:27:53Z | 210 |
| 6 | git39 | `4362bdd` | 2026-12-12T02:24:25Z | 2026-12-12T02:27:55Z | 210 |
| 7 | git40 | `1d7f6fb` | 2026-12-12T02:24:29Z | 2026-12-12T02:28:01Z | 212 |
| 8 | git31 | `af5f17a` | 2026-12-12T02:24:31Z | 2026-12-12T02:28:03Z | 212 |
| 9 | git10 | `ab4dcaf` | 2026-12-12T02:24:33Z | 2026-12-12T02:28:06Z | 213 |
| 10 | git24 | `6a799f7` | 2026-12-12T02:24:37Z | 2026-12-12T02:28:10Z | 213 |
| 11 | git26 | `0a32087` | 2026-12-12T02:24:38Z | 2026-12-12T02:28:12Z | 214 |
| 12 | git9 | `ac98029` | 2026-12-12T02:24:40Z | 2026-12-12T02:28:15Z | 215 |
| 13 | git22 | `1868a78` | 2026-12-12T02:24:42Z | 2026-12-12T02:28:17Z | 215 |
| 14 | git29 | `38f2a4e` | 2026-12-12T02:24:44Z | 2026-12-12T02:28:19Z | 215 |
| 15 | git25 | `96c8a31` | 2026-12-12T02:24:46Z | 2026-12-12T02:28:23Z | 217 |
| 16 | git27 | `0bbcd8e` | 2026-12-12T02:24:49Z | 2026-12-12T02:28:26Z | 217 |
| 17 | git23 | `e3dd4d0` | 2026-12-12T02:24:52Z | 2026-12-12T02:28:28Z | 216 |
| 18 | git8 | `41b12d7` | 2026-12-12T02:25:11Z | 2026-12-12T02:28:30Z | 199 |
| 19 | git30 | `9f94255` | 2026-12-12T02:25:18Z | 2026-12-12T02:28:36Z | 198 |
| 20 | git2 | `e89b71a` | 2026-12-12T02:25:20Z | 2026-12-12T02:28:38Z | 198 |

Git order and hub order are identical for all 20 enumerated seats (M+B,
2026-12-12): position 3 of 20 enumerated on both clocks, 5 s after the first
enumerated flip on both. Lags run 198-217 s (median 212 s, derived M+B); the
subject's 209 s sits inside that band. Enumerated hub gaps: median 3 s, min 2 s,
max 6 s (19 gaps, derived B). The 5 git-chain commits the allocation does not
enumerate (tier M, 2026-12-12; hub seconds not in the brief) are git4
`608e5b4` 2026-12-12T02:24:21Z (row t_261212015251040d7e), git3 `b3ef155`
2026-12-12T02:24:27Z (t_261212015251694371), git6 `cc0443d`
2026-12-12T02:24:35Z (t_261212015252eca9f8), git5 `924eab8`
2026-12-12T02:25:14Z (t_261212015251a7368f) and git1 `4f01c64`
2026-12-12T02:25:16Z (t_26121201500828dac8). With them, the subject is 3rd of
25 in git order (tier M); it is stated as 3rd of 20 enumerated on the hub clock
(tier B), never "3rd of 25" on that clock. One git-clock feature stands out:
a 19 s commit-free gap between git23 (2026-12-12T02:24:52Z) and git8
(2026-12-12T02:25:11Z) inside an otherwise 1-4 s cadence, after which the
enumerated lags drop from 216 s to 199/198/198 s (derived M+B) — consistent
with a lander pause between sub-batches, labelled inference, not a measured
cause.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_261212023455e7c33a (2026-12-12, tier B; no second is
stated for the cycle125 freeze): 5 READY rows still awaited verdicts (git1,
git3, git4, git5, git6; READYs 2026-12-12T02:11Z-02:14Z, git5 the round-2 FIX
recovery); fill24 had 23 rows still todo unclaimed at the cycle125 freeze
(runner pickup lag — this study does not duplicate them); git15's row stood at
a PAUSED-note/FIX-row t_261212021054a428f4 with an engine DECIDED (evidence
only); and 7 HELP-blocked rows (git13/21/28/29/41/5/6) remained blocked as
separate rows — several seats above (git13, git21, git28, git29) landed
*different* rows in this wave, which does not clear their blocked rows. The
clone's git chain shows git1/git3/git4/git5/git6 squash commits inside this
wave (tier M, table above); whether the brief's awaiting-verdict READY rows are
those same row ids is not stated in the brief, so the two are never merged here.

## Findings

1. **Squash identity for the subject is clean, single-file and chain-linked.**
   Commit `0898239b9f52` (2026-12-12T02:24:17Z, tier M) names git19 + the
   subject row id, its parent is the immediately preceding wave commit
   (`1c5f831`, git21), its parent diff adds only
   `studies/fill19-fill27-landed-rate-1212.md` (350 insertions), the file blob
   is unchanged at HEAD `a6c0856`, and the commit is an ancestor of HEAD.
   No wrong-sha or extra-file land hides in this row.
2. **Builder-side equivalence is the one leg the clone cannot close.** Exactly
   one commit in `git log --all` (2026-12-12) carries the subject tree
   `0b35f6d1a6bf`, so the builder's original READY head is unreachable here and
   no direct tree-diff against it exists. The honest grade is PASS-ID
   (subject/parent/files/blob) with the READY-sha diff NIC — the brief's
   "verify squash equivalence yourself" is discharged to exactly that limit.
3. **READY->LANDED latency and first-try are unmeasurable for this row.**
   Claim/SEEN/READY/FIX seconds are NIC (no board DB in clone,
   `.gitignore:8`); the computable intervals are filing->squash 3360 s (D+M)
   and filing->flip 3569 s (D+B), with squash->flip 209 s (M+B). Any sentence
   of the form "git19 landed first-try after a N-minute READY wait" would
   invent a READY second; this study writes none.
4. **Two clocks, same order, ~210 s apart.** Git squash stamps
   (2026-12-12T02:24:12Z-02:25:20Z, tier M) and hub flips
   (2026-12-12T02:27:41Z-02:28:38Z, tier B) enumerate the 20 seats in identical
   order, lags 198-217 s (median 212 s). Order agreement corroborates the
   pairing; identity still rests on the row id inside each commit subject.
5. **The wave is two git sub-batches with a 19 s pause, invisible on the hub
   clock's enumerated seconds** (max gap 6 s, tier B). The pause sits between
   git23 and git8 (tier M) and the lags step down across it (216 s -> 199 s ->
   198 s, derived M+B) — the hub flips kept a steadier cadence than the squashes
   were created. Position claims must therefore name their clock.
6. **Seat landing does not clear a seat's other rows.** git13/git21/git28/git29
   landed wave rows here while their separate HELP-blocked rows stayed blocked
   (brief, tier B, 2026-12-12), and git1/git3/git4/git5/git6 appear both as
   in-chain squash commits (tier M) and as seats with READY rows awaiting
   verdicts (tier B, possibly different rows). Audits keyed by seat instead of
   row id would merge these; this audit keys by row id throughout.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a
   git-reachable artefact** — newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, builder head sha — before the burst branch dies. This wave
   is the cost again: for the subject row on 2026-12-12 every gate-leg second
   is NIC forever from clone evidence, and only the squash commit survives.
2. **Record the builder head sha where the squash can be diffed against it**
   (landed commit body or LANDED note). Here the subject tree is unique in the
   clone (2026-12-12), so equivalence stops at PASS-ID; a recorded head sha
   would have made it a direct tree-diff.
3. **Grade every landing in separate totals** — git identity (M), gate legs
   (B/NIC), strict evidence==LANDED (NIC in clone) — and never merge them into
   one "verified". Subject verdict: PASS-ID (M), flip second tier B, latency
   and first-try NIC.
4. **State clock, tier and freeze per timestamp; pair by row id.** Git stamps
   (M, converted from -05:00) and hub seconds (B) differ by 209 s for the
   subject (2026-12-12T02:24:17Z vs 2026-12-12T02:27:46Z); deriving a lag is
   allowed with tiers labelled, deriving identity from proximity or from
   order-agreement alone is not.
5. **Enumerate the whole wave before ranking hub positions.** The allocation
   names 20 of 25 hub seconds (2026-12-12, tier B); the other 5 hub seconds
   are missing even though their git commits are in-chain (tier M). Until
   enumerated, write "3rd of 20 enumerated (hub) / 3rd of 25 (git)".
6. **Keep seat and row apart in every fleet count.** A seat landing one row in
   a wave (git13/21/28/29 here, tier B+M, 2026-12-12) leaves its separate
   blocked/awaiting rows untouched; seat-keyed tallies would silently clear
   or double-count them.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/fill19-fill27-landed-rate-1212.md` (subject study landed by commit `0898239`: two-clock method, writing-time HEAD bound, harness-edit precedent) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 45-67,110-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S3 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S4 | `studies/git37-wave25-landing-1212.md` (precedent wave audit: tier grades, PASS-ID discipline, position wording) | 2026-12-12 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S6 | Brief for row t_261212023455e7c33a (hub tier B: 57 s flip window 2026-12-12T02:27:41Z-02:28:38Z, 20 enumerated `done_at` incl. subject 02:27:46Z, probe 2026-12-12T02:34:33Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S7 | This round's git replay at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`, freeze 2026-12-12T02:57:53Z (25-commit chain `dc13aad^..e89b71a`, subject parent/tree/blob, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `studies/evidence-sha-discipline-1210.md` (landed / READY / evidence-target SHA definitions) | 2026-12-11 | tool (within 60d) |

8 dated sources; all are within 60 days of 2026-12-12, so the 2-year method
class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone, and no
number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave27-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by checker re-run and re-measured after this line: grep count `90` (exit 0);
`python3 tools/study_freshness_check.py studies/git19-wave27-landing-1212.md`
exit 0 — `dated=13 oldest=2026-12-09 reference=2026-12-12`.
