# Wave-31 landing at 04:13:01Z: git19 fill15 row — squash `fc4cd6f` replayed, 21st of 25 in git order

Slug: `git19-wave31-landing-1212` · Date: 2026-12-12 · Seat: git19 · Row: t_261212041840d98f3e (this study) · Subject row: t_26121203163107c298

FILES: studies/git19-wave31-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave28-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git19, SL-GOAL fill15 `git19-wave28-landing-1212`,
  t_26121203163107c298, brief-stated done 2026-12-12T04:13:01Z) as part of fill16's
  sixteen studies for seats zeroed by the 04:12:13Z-04:13:10Z landing wave (25 git rows
  in 57 s, tier B): its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if any, then
  >=5 dated sources and a ranked fleet lesson (first = do first). Deliverable is this
  one file; nothing else changes. Done-when 0 checked first: the allocated slug was
  absent from `studies/` on 2026-12-12 (brief CHECK red, grep exit 2), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline, two-clock pairing by row id and
  gate-leg table shape come from the subject row's own delivered study,
  `studies/git19-wave28-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gap only this file fills: this wave's
  full 25-commit git chain is replayable in the clone (2026-12-12), so git order, hub
  order and both lags can be checked for all 16 enumerated flips plus the 9
  unenumerated git commits — hub note seconds (READY/SEEN/FIX) stay tier B/NIC and are
  never upgraded by analogy to the prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T04:57:02Z,
  HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer
  2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z). Subject commit
  `fc4cd6ff7f6b4c3053ca9f6b534cffcaa86acb57` resolves, is an ancestor of HEAD,
  names seat git19 + subject row id in its subject, has parent
  `214a91acf27237e706e9b872132c3356f748f671` (the git41 wave commit), tree
  `6f3a5dd1f8f8c2d7d2d50b4b0418be8941172e46`, and adds exactly
  `studies/git19-wave28-landing-1212.md` (1 file, 290 insertions); its blob at the
  landed commit equals its blob at HEAD
  (`c822fb64d39af3f5e93791b8b4614f3a92fc4945`, empty `git diff` for the path).
  Brief-stated (tier B, hub): wave flip window 2026-12-12T04:12:13Z-04:13:10Z
  (57 s span), subject flip 2026-12-12T04:13:01Z, leader probe 2026-12-12T04:18:25Z
  (OPEN=0 for the sixteen allocated seats). No board DB in clone (`.gitignore:8`
  excludes `.superleader/`), and `tools/test_study_door.py` named by the kit does
  not exist in this checkout (`tools/` holds only `study_freshness_check.py`,
  verified 2026-12-12), so this STUDY note ships inside the deliverable per
  precedent (`studies/git19-wave28-landing-1212.md:42-45`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent
  file, 2026-12-12); (2) replay the subject commit in git (resolve, ancestor,
  subject, parent, tree, files, committer UTC converted from -05:00) and verify
  squash equivalence as far as the clone allows — parent diff is the single
  allocated file and the blob is unchanged at HEAD, and exactly one commit in
  `git log --all` carries the subject tree, so the builder's original head is
  not reachable to diff against (labelled a limit, not a proof against it);
  (3) replay all 25 commits of the wave chain (first parent `a6574fd07902`) and
  the 16 enumerated hub seconds, compare orders and compute lags/gaps with
  stdlib `datetime`; (4) grade each note-chain leg M / B / D / NIC;
  (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave31-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries
  the subject row id + a tier per timestamp and the LANDED sha; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first;
  `git status` shows only this studies file added by this row (pre-existing harness
  `opencode.json` edit excluded, see Scope note); `python3 -m pytest -q` green with
  its last line on the RESULT line.

## Question

The subject row's own study answered what a clone could verify about the previous
wave's landing (`studies/git19-wave28-landing-1212.md:1`, 2026-12-12). This study
audits that row's *own* landing in the next wave: when the burst_lander flipped it
at the brief-stated second 2026-12-12T04:13:01Z, what could a clone verify
afterward — the note chain, the READY->LANDED latency, first-try vs FIX-rounds,
any brief-404/mirror lag — and what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T03:16:31Z (tier D,
row-id digits); subject git committer stamp 2026-12-12T04:10:03Z (tier M, from
2026-12-11T23:10:03-05:00); hub flip window 2026-12-12T04:12:13Z-04:13:10Z
(tier B); git wave chain window 2026-12-12T04:09:16Z-04:10:09Z (tier M);
leader probe 2026-12-12T04:18:25Z (tier B); this replay freeze
2026-12-12T04:57:02Z at HEAD `f4ea304` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time and blob below (`git log --all`, `git show`,
  `git diff`, `git merge-base`).
- **B (brief/hub-stated 2026-12-12):** the 16 enumerated `done_at` seconds, the
  wave window, the last-flip label, the probe, and the other-open-rows context.
  No board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions
  computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for
  the subject row, and any brief-404/mirror-lag artefact for it. Absence is
  reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612...` decodes to 2026-12-12T03:16:31Z | 2026-12-12T03:16:31Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git19 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; builder head sha not reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Landed squash commit `fc4cd6ff7f6b`, subject names git19 + t_26121203163107c298, parent `214a91acf272` (git41 wave commit), 1 file (`studies/git19-wave28-landing-1212.md`, 290 insertions) | committer 2026-12-12T04:10:03Z | M | Squash equivalence within clone reach: parent->commit diff is exactly the allocated file (`A` only), blob at landed == blob at HEAD `f4ea304` (empty path diff), commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries tree `6f3a5dd1f8f8` | Identity against the builder's original head — that tree is not in this clone (searched 2026-12-12), so no direct tree-diff vs the READY sha is possible; labelled PASS-ID, not PASS-EQUIV |
| 5 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T04:13:01Z | B | Wave position (table below); apparent lag vs row 4 is 178 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 178 s proximity |
| 6 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | A hold condition that did not visibly fire: one landed commit, no FIX artefact | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 03:16:31Z) -> git squash (M, 04:10:03Z) = 3212 s (53m32s); filing ->
hub flip (B, 04:13:01Z) = 3390 s (56m30s); git squash -> hub flip = 178 s (M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no
READY->squash or READY->flip interval is stated anywhere in this study. One
bound is labelled inference, not a timestamp: if the lander applied the gate in
`superleader/land_gate.py:110-159` (2026-12-09), a READY naming the landed sha
must have preceded the squash at 2026-12-12T04:10:03Z. The subject file's own
writing-time freeze (`2026-12-12T03:57:03Z` at
`studies/git19-wave28-landing-1212.md:30-31`) puts the finished file 780 s
(13m00s) before its squash stamp — a content-existence bound (M+B-derived),
not the READY second.

## Wave position — 16 enumerated hub flips against the 25-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `f4ea304`; lags/gaps are derived (M+B). The brief
states git18 was the LAST flip of the 25-wave (2026-12-12, tier B); the git
chain independently starts at the git4 commit (`58424804`, 2026-12-12T04:09:16Z)
and ends at the git18 commit (`ff871c1f`, 2026-12-12T04:10:09Z). The 25 commits
form one linear parent chain (each parent is the previous chain commit, tier M),
first parent `a6574fd07902`.

| Pos (of 16 enum.) | Seat | Git pos (of 25) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git14 | 5 | `c791499f` | 2026-12-12T04:09:25Z | 2026-12-12T04:12:21Z | 176 |
| 2 | git20 | 9 | `e846c824` | 2026-12-12T04:09:32Z | 2026-12-12T04:12:30Z | 178 |
| 3 | git34 | 10 | `15d78e21` | 2026-12-12T04:09:34Z | 2026-12-12T04:12:33Z | 179 |
| 4 | git48 | 12 | `430e4977` | 2026-12-12T04:09:37Z | 2026-12-12T04:12:37Z | 180 |
| 5 | git33 | 13 | `72e32927` | 2026-12-12T04:09:39Z | 2026-12-12T04:12:39Z | 180 |
| 6 | git37 | 14 | `86de7de7` | 2026-12-12T04:09:41Z | 2026-12-12T04:12:42Z | 181 |
| 7 | git47 | 16 | `ff037d60` | 2026-12-12T04:09:44Z | 2026-12-12T04:12:49Z | 185 |
| 8 | git17 | 17 | `00167a07` | 2026-12-12T04:09:46Z | 2026-12-12T04:12:51Z | 185 |
| 9 | git16 | 18 | `19460073` | 2026-12-12T04:09:57Z | 2026-12-12T04:12:54Z | 177 |
| 10 | git21 | 19 | `78ee3114` | 2026-12-12T04:09:59Z | 2026-12-12T04:12:56Z | 177 |
| 11 | git41 | 20 | `214a91ac` | 2026-12-12T04:10:01Z | 2026-12-12T04:12:58Z | 177 |
| 12 | **git19 (subject)** | **21** | **`fc4cd6ff`** | **2026-12-12T04:10:03Z** | **2026-12-12T04:13:01Z** | **178** |
| 13 | git42 | 22 | `e706201a` | 2026-12-12T04:10:04Z | 2026-12-12T04:13:03Z | 179 |
| 14 | git24 | 23 | `0d00abf4` | 2026-12-12T04:10:06Z | 2026-12-12T04:13:05Z | 179 |
| 15 | git36 | 24 | `b7871b56` | 2026-12-12T04:10:08Z | 2026-12-12T04:13:08Z | 180 |
| 16 | git18 | 25 | `ff871c1f` | 2026-12-12T04:10:09Z | 2026-12-12T04:13:10Z | 181 |

Git order and hub order are identical for all 16 enumerated seats (M+B,
2026-12-12): position 12 of 16 enumerated on the hub clock, 21st of 25 on the
git clock, 40 s after the first enumerated flip on the hub clock (derived B)
and 47 s after the first chain commit on the git clock (derived M). Lags run
176-185 s (median 179 s, derived M+B); the subject's 178 s sits inside that
band. Enumerated hub gaps: median 3 s, min 2 s, max 9 s (15 gaps, derived
B) — the 9 s gap (git14 2026-12-12T04:12:21Z -> git20 2026-12-12T04:12:30Z)
spans the three unenumerated git-chain commits between them, so it overstates
any true hub pause. The 9 git-chain commits the allocation does not enumerate
(tier M, 2026-12-12; hub seconds not in the brief) are git4 `58424804`
2026-12-12T04:09:16Z, git11 `2990836c` 2026-12-12T04:09:18Z, git3 `6bef4fb3`
2026-12-12T04:09:20Z, git12 `6c6a4dfe` 2026-12-12T04:09:23Z, git10 `9b195f11`
2026-12-12T04:09:27Z, git1 `74beb8a7` 2026-12-12T04:09:28Z, git5 `822d6782`
2026-12-12T04:09:30Z, git6 `eda106d9` 2026-12-12T04:09:36Z and git7 `86552c12`
2026-12-12T04:09:42Z. Git-clock gaps across the 25 chain: median 2 s, min 1 s,
max 11 s (derived M), the 11 s gap sitting between git17
(2026-12-12T04:09:46Z) and git16 (2026-12-12T04:09:57Z), across which the
enumerated lags step down from 185 s to 177 s (derived M+B) — consistent with
a lander pause between sub-batches, labelled inference, not a measured cause.
The last enumerated hub second is git18 at 2026-12-12T04:13:10Z (tier B),
which is also the brief's window end and its stated last flip (tier B), and
git18 is the chain's last commit (tier M); identity of that last flip still
rests on the row id in its subject, never on the two clocks agreeing.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_261212041840d98f3e (2026-12-12, tier B): the burst_lander
landed 25 git rows at 2026-12-12T04:12:13Z-04:13:10Z (57 s span), zeroing the
sixteen allocated seats (leader probe 2026-12-12T04:18:25Z OPEN=0 each); 36 READY
rows still awaited verdicts — cite that state at the brief freeze, never later;
git15's WORKFLOW-PATCH proof landed 2026-12-12T04:01:19Z (tier B), its FIX row
t_261212021054a428f4 stood DONE with fleet main `3adb381` (tier B), and its
orchestrator resume stood pending engine (evidence only — never merged with any
git stamp here); and 7 HELP-blocked rows still stood blocked as separate rows —
for git21 and git41 the brief states explicitly that their blocked rows are
separate from the landed rows t_26121203404310a391 and t_261212031634ee3ff2
audited in the table above. Seats landing one row in this wave does not clear
any other row of the same seat; this audit keys by row id throughout.

## Findings

1. **Squash identity for the subject is clean, single-file and chain-linked.**
   Commit `fc4cd6ff7f6b` (2026-12-12T04:10:03Z, tier M) names git19 + the
   subject row id, its parent is the immediately preceding wave commit
   (`214a91ac`, git41), its parent diff adds only
   `studies/git19-wave28-landing-1212.md` (290 insertions), the file blob
   is unchanged at HEAD `f4ea304`, and the commit is an ancestor of HEAD.
   No wrong-sha or extra-file land hides in this row.
2. **Builder-side equivalence is the one leg the clone cannot close.** Exactly
   one commit in `git log --all` (2026-12-12) carries the subject tree
   `6f3a5dd1f8f8`, so the builder's original READY head is unreachable here and
   no direct tree-diff against it exists. The honest grade is PASS-ID
   (subject/parent/files/blob) with the READY-sha diff NIC — the brief's
   "verify squash equivalence yourself" is discharged to exactly that limit.
3. **READY->LANDED latency and first-try are unmeasurable for this row.**
   Claim/SEEN/READY/FIX seconds are NIC (no board DB in clone,
   `.gitignore:8`); the computable intervals are filing->squash 3212 s (D+M)
   and filing->flip 3390 s (D+B), with squash->flip 178 s (M+B). Any sentence
   of the form "git19 landed first-try after a N-minute READY wait" would
   invent a READY second; this study writes none. No brief-404/mirror-lag
   artefact for this row is in the clone either (NIC); the in-chain git7
   mirror-recovery commit is a different seat's row and proves nothing here.
4. **Two clocks, same order for the enumerated 16, ~179 s apart (median).**
   Git squash stamps (2026-12-12T04:09:16Z-04:10:09Z, tier M) and hub flips
   (2026-12-12T04:12:21Z-04:13:10Z enumerated, tier B) enumerate the 16 seats
   in identical order, lags 176-185 s (median 179 s, derived M+B) — 33 s below
   the prior wave's enumerated median of 212 s (`studies/git19-wave28-landing-1212.md:153`,
   2026-12-12; derived M+B then), a cadence change to describe, never pooled
   into a per-row latency. Order agreement corroborates the pairing; identity
   still rests on the row id inside each commit subject.
5. **The 25-git-row wave is a full linear chain, but only 16 of its 25 hub
   seconds are enumerated.** The 9 unenumerated commits (tier M) include the
   chain's first commit (git4, 2026-12-12T04:09:16Z), so the subject is "21st
   of 25 (git) / 12th of 16 enumerated (hub)" — never "21st of 25" on the hub
   clock. The hub window start (2026-12-12T04:12:13Z, tier B) precedes the
   first enumerated second by 8 s (derived B), so the seat flipping at the
   window start is not named by the allocation and is never named here.
   Enumerated-gap statistics (max 9 s) span unenumerated flips and must not
   be read as hub pauses.
6. **Seat landing does not clear a seat's other rows.** git21 and git41 landed
   rows in this wave (tier B+M, 2026-12-12) while their separate HELP-blocked
   rows stayed blocked (brief, tier B). Audits keyed by seat instead of row
   id would merge these; this audit keys by row id throughout. The same
   recursion applies to this study family itself: the subject row landed by
   writing the prior wave's audit, and this audit of that landing is itself
   a row whose landing will be audited only if keyed by its own row id.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a
   git-reachable artefact** — newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, builder head sha — before the burst branch dies. This wave
   is the cost again: for the subject row on 2026-12-12 every gate-leg second
   is NIC forever from clone evidence, and only the squash commit survives.
2. **Enumerate all 25 hub `done_at` seconds for a wave before ranking hub
   positions.** Here 9 of 25 hub seconds are missing (2026-12-12, tier B)
   even though their git commits are in-chain (tier M); until enumerated,
   write "12th of 16 enumerated (hub) / 21st of 25 (git)" and never name a
   window-start seat from the window end/start alone.
3. **Record the builder head sha where the squash can be diffed against it**
   (landed commit body or LANDED note). Here the subject tree is unique in the
   clone (2026-12-12), so equivalence stops at PASS-ID; a recorded head sha
   would have made it a direct tree-diff.
4. **Grade every landing in separate totals** — git identity (M), gate legs
   (B/NIC), strict evidence==LANDED (NIC in clone) — and never merge them into
   one "verified". Subject verdict: PASS-ID (M), flip second tier B, latency
   and first-try NIC. A median lag (179 s here, 2026-12-12, derived M+B; 212 s
   in the prior wave) is a description of the lander cadence, never a per-row
   latency proof.
5. **State clock, tier and freeze per timestamp; pair by row id.** Git stamps
   (M, converted from -05:00) and hub seconds (B) differ by 178 s for the
   subject (2026-12-12T04:10:03Z vs 2026-12-12T04:13:01Z); deriving a lag is
   allowed with tiers labelled, deriving identity from proximity or from
   order-agreement alone is not.
6. **Keep seat and row apart in every fleet count.** A seat landing one row in
   a wave (git21/git41 here, tier B+M, 2026-12-12) leaves its separate blocked
   rows untouched; seat-keyed tallies would silently clear or double-count
   them — and would double-count audit-of-audit rows whose subject is itself
   a landing study.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git19-wave28-landing-1212.md` (subject study landed by commit `fc4cd6f`: tier discipline, two-clock method, writing-time freeze bound, harness-edit precedent) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S3 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S4 | `studies/git19-wave27-landing-1212.md` (precedent wave audit: tier grades, PASS-ID discipline, position wording) | 2026-12-12 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S6 | Brief for row t_261212041840d98f3e (hub tier B: 57 s flip window 2026-12-12T04:12:13Z-04:13:10Z, 16 enumerated `done_at` incl. subject 04:13:01Z, probe 2026-12-12T04:18:25Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S7 | This round's git replay at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27`, freeze 2026-12-12T04:57:02Z (25-commit linear chain from parent `a6574fd07902`, subject parent/tree/blob, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `studies/evidence-sha-discipline-1210.md` (landed / READY / evidence-target SHA definitions; Date line 3) | 2026-12-11 | tool (within 60d) |

8 dated sources; all are within 60 days of 2026-12-12, so the 2-year method
class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone, and no
number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave31-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by checker re-run and re-measured after this line: grep count `93` (exit 0);
`python3 tools/study_freshness_check.py studies/git19-wave31-landing-1212.md` exit 0 (`dated=13 oldest=2026-12-09 reference=2026-12-12`, on this same dated line).
