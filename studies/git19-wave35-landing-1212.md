# Wave-35 landing at 05:43:56Z: git19 fill23 row — squash `7f60ab7` replayed, 12th of 25 in git order

Slug: `git19-wave35-landing-1212` · Date: 2026-12-12 · Seat: git19 · Row: t_26121205491705f2f7 (this study) · Subject row: t_261212041840d98f3e

FILES: studies/git19-wave35-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave31-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git19, SL-GOAL fill16 `git19-wave31-landing-1212`,
  t_261212041840d98f3e, brief-stated done 2026-12-12T05:43:56Z) as part of fill23's
  twenty-three studies for seats zeroed by the 05:43:28Z-05:44:26Z landing wave
  (25 git rows in 58 s enumerated span, tier B): its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, brief-404/mirror lag if any, then >=5 dated sources and
  a ranked fleet lesson (first = do first). Deliverable is this one file; nothing
  else changes. Done-when 0 checked first: the allocated slug was absent from
  `studies/` on 2026-12-12 (brief CHECK red, grep exit 2), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline, two-clock pairing by row id
  and gate-leg table shape come from the subject row's own delivered study,
  `studies/git19-wave31-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gap only this file fills: this wave's
  full 25-commit git chain is replayable in the clone (2026-12-12), so git order, hub
  order and both lags can be checked for all 23 enumerated flips plus the 2
  unenumerated git commits — hub note seconds (READY/SEEN/FIX) stay tier B/NIC and are
  never upgraded by analogy to the prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T05:56:14Z,
  HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer
  2026-12-12T00:52:54-05:00 = 2026-12-12T05:52:54Z). Subject commit
  `7f60ab7a9311e7cac01ee2b859b02c1364fb3e55` resolves, is an ancestor of HEAD,
  names seat git19 + subject row id in its subject, has parent
  `5cdc6a264657b39b8d17c5aaca7ae45720ddd0f5` (the git9 SL-PLAN wave commit), tree
  `0703440fbfc10664568fcf8fe731a2c34eaa9044`, and adds exactly
  `studies/git19-wave31-landing-1212.md` (1 file, 295 insertions); its blob at the
  landed commit equals its blob at HEAD
  (`cfdeca920843e550f9908736ba2760ca90be6286`, empty `git diff` for the path).
  Brief-stated (tier B, hub): wave flip window 2026-12-12T05:43:28Z-05:44:26Z
  (58 s enumerated span), subject flip 2026-12-12T05:43:56Z, leader probe
  2026-12-12T05:48:55Z (OPEN=0 for the twenty-three allocated seats). No board DB in
  clone (`.gitignore:8` excludes `.superleader/`), and `tools/test_study_door.py`
  named by the kit does not exist in this checkout (`tools/` holds only
  `study_freshness_check.py`, verified 2026-12-12), so this STUDY note ships inside
  the deliverable per precedent (`studies/git19-wave31-landing-1212.md:42-46`,
  2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent
  file, 2026-12-12); (2) replay the subject commit in git (resolve, ancestor,
  subject, parent, tree, files, committer UTC converted from -05:00) and verify
  squash equivalence as far as the clone allows — parent diff is the single
  allocated file and the blob is unchanged at HEAD, and exactly one commit in
  `git log --all` carries the subject tree, so the builder's original head is
  not reachable to diff against (labelled a limit, not a proof against it);
  (3) replay all 25 commits of the wave chain (first parent `2ca394da9218`) and
  the 23 enumerated hub seconds, compare orders and compute lags/gaps with
  stdlib `datetime`; (4) grade each note-chain leg M / B / D / NIC;
  (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave35-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries
  the subject row id + a tier per timestamp and the LANDED sha; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first;
  `git status` shows only this studies file added by this row (pre-existing harness
  `opencode.json` edit excluded, see Scope note); `python3 -m pytest -q` green with
  its last line on the RESULT line.

## Question

The subject row's own study answered what a clone could verify about the previous
wave's landing (`studies/git19-wave31-landing-1212.md:1`, 2026-12-12). This study
audits that row's *own* landing in the next wave: when the burst_lander flipped it
at the brief-stated second 2026-12-12T05:43:56Z, what could a clone verify
afterward — the note chain, the READY->LANDED latency, first-try vs FIX-rounds,
any brief-404/mirror lag — and what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T04:18:40Z (tier D,
row-id digits); subject git committer stamp 2026-12-12T05:40:06Z (tier M, from
2026-12-12T00:40:06-05:00); hub flip window 2026-12-12T05:43:28Z-05:44:26Z
(tier B); git wave chain window 2026-12-12T05:39:23Z-05:41:18Z (tier M);
leader probe 2026-12-12T05:48:55Z (tier B); this replay freeze
2026-12-12T05:56:14Z at HEAD `7b37e40` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time and blob below (`git log --all`, `git show`,
  `git diff`, `git merge-base`).
- **B (brief/hub-stated 2026-12-12):** the 23 enumerated `done_at` seconds, the
  wave window, the first-flip/last-flip labels, the probe, and the other-open-rows
  context. No board artefact in the clone carries them (`.gitignore:8`).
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
| 1 | Filing: row id `t_2612...` decodes to 2026-12-12T04:18:40Z | 2026-12-12T04:18:40Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git19 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; builder head sha not reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Landed squash commit `7f60ab7a9311`, subject names git19 + t_261212041840d98f3e, parent `5cdc6a264657` (git9 SL-PLAN wave commit), 1 file (`studies/git19-wave31-landing-1212.md`, 295 insertions) | committer 2026-12-12T05:40:06Z | M | Squash equivalence within clone reach: parent->commit diff is exactly the allocated file (`A` only), blob at landed == blob at HEAD `7b37e40` (empty path diff), commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries tree `0703440fbfc1` | Identity against the builder's original head — that tree is not in this clone (searched 2026-12-12), so no direct tree-diff vs the READY sha is possible; labelled PASS-ID, not PASS-EQUIV |
| 5 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T05:43:56Z | B | Wave position (table below); apparent lag vs row 4 is 230 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 230 s proximity |
| 6 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | A hold condition that did not visibly fire: one landed commit, no FIX artefact | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 04:18:40Z) -> git squash (M, 05:40:06Z) = 4886 s (1h21m26s); filing ->
hub flip (B, 05:43:56Z) = 5116 s (1h25m16s); git squash -> hub flip = 230 s (M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no
READY->squash or READY->flip interval is stated anywhere in this study. One
bound is labelled inference, not a timestamp: if the lander applied the gate in
`superleader/land_gate.py:110-159` (2026-12-09), a READY naming the landed sha
must have preceded the squash at 2026-12-12T05:40:06Z. The subject file's own
writing-time freeze (`2026-12-12T04:57:02Z` at
`studies/git19-wave31-landing-1212.md:30-31`) puts the finished file 2584 s
(43m04s) before its squash stamp — a content-existence bound (M+B-derived),
not the READY second.

## Wave position — 23 enumerated hub flips against the 25-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `7b37e40`; lags/gaps are derived (M+B). The brief
states git34 was the FIRST flip (2026-12-12T05:43:28Z, tier B) and git28 the LAST
flip (2026-12-12T05:44:26Z, tier B); the git chain independently starts at the
git34 commit (`627154fd`, 2026-12-12T05:39:23Z) and ends at the git28 commit
(`e5288750`, 2026-12-12T05:41:18Z). The 25 commits form one linear parent chain
(each parent is the previous chain commit, tier M), first parent `2ca394da9218`.

| Pos (of 23 enum.) | Seat | Git pos (of 25) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git34 | 1 | `627154fd` | 2026-12-12T05:39:23Z | 2026-12-12T05:43:28Z | 245 |
| 2 | git18 | 2 | `d090a739` | 2026-12-12T05:39:27Z | 2026-12-12T05:43:32Z | 245 |
| 3 | git32 | 3 | `75bc166a` | 2026-12-12T05:39:36Z | 2026-12-12T05:43:34Z | 238 |
| 4 | git13 | 4 | `c4052dd5` | 2026-12-12T05:39:39Z | 2026-12-12T05:43:36Z | 237 |
| 5 | git20 | 5 | `de7b0646` | 2026-12-12T05:39:42Z | 2026-12-12T05:43:39Z | 237 |
| 6 | git35 | 7 | `61db0bab` | 2026-12-12T05:39:49Z | 2026-12-12T05:43:43Z | 234 |
| 7 | git39 | 8 | `126f4062` | 2026-12-12T05:39:51Z | 2026-12-12T05:43:46Z | 235 |
| 8 | git26 | 9 | `f2f0a796` | 2026-12-12T05:39:54Z | 2026-12-12T05:43:48Z | 234 |
| 9 | git24 | 10 | `4f2a28dd` | 2026-12-12T05:39:58Z | 2026-12-12T05:43:51Z | 233 |
| 10 | **git19 (subject)** | **12** | **`7f60ab7a`** | **2026-12-12T05:40:06Z** | **2026-12-12T05:43:56Z** | **230** |
| 11 | git31 | 13 | `572c534e` | 2026-12-12T05:40:09Z | 2026-12-12T05:43:58Z | 229 |
| 12 | git12 | 14 | `164373f1` | 2026-12-12T05:40:13Z | 2026-12-12T05:44:00Z | 227 |
| 13 | git40 | 15 | `dd679f09` | 2026-12-12T05:40:18Z | 2026-12-12T05:44:03Z | 225 |
| 14 | git3 | 16 | `8d7799b2` | 2026-12-12T05:40:22Z | 2026-12-12T05:44:06Z | 224 |
| 15 | git17 | 17 | `e84fd845` | 2026-12-12T05:40:26Z | 2026-12-12T05:44:08Z | 222 |
| 16 | git27 | 18 | `55a39e84` | 2026-12-12T05:40:34Z | 2026-12-12T05:44:10Z | 216 |
| 17 | git6 | 19 | `4f75c7b0` | 2026-12-12T05:40:41Z | 2026-12-12T05:44:12Z | 211 |
| 18 | git29 | 20 | `7c414640` | 2026-12-12T05:40:49Z | 2026-12-12T05:44:15Z | 206 |
| 19 | git30 | 21 | `616c8241` | 2026-12-12T05:40:54Z | 2026-12-12T05:44:17Z | 203 |
| 20 | git21 | 22 | `4bc3a2fb` | 2026-12-12T05:41:01Z | 2026-12-12T05:44:19Z | 198 |
| 21 | git22 | 23 | `0dc8334c` | 2026-12-12T05:41:06Z | 2026-12-12T05:44:21Z | 195 |
| 22 | git23 | 24 | `3f18963f` | 2026-12-12T05:41:12Z | 2026-12-12T05:44:24Z | 192 |
| 23 | git28 | 25 | `e5288750` | 2026-12-12T05:41:18Z | 2026-12-12T05:44:26Z | 188 |

Git order and hub order are identical for all 23 enumerated seats (M+B,
2026-12-12): position 10 of 23 enumerated on the hub clock, 12th of 25 on the
git clock, 28 s after the first enumerated flip on the hub clock (derived B)
and 43 s after the first chain commit on the git clock (derived M). Lags run
188-245 s (median 227 s, derived M+B); the subject's 230 s sits inside that
band, 3 s above the median. Enumerated hub gaps: median 2 s, min 2 s, max 5 s
(22 gaps, derived B) — the 5 s gap (git24 2026-12-12T05:43:51Z -> git19
2026-12-12T05:43:56Z) spans the unenumerated git9 SL-PLAN commit
(`5cdc6a26`, 2026-12-12T05:40:02Z, tier M) between them, so it overstates any
true hub pause. The 2 git-chain commits the allocation does not enumerate
(tier M, 2026-12-12; hub seconds not in the brief) are git4 `1ef064a2`
2026-12-12T05:39:45Z (study `git4-wave33-landing-1212`) and git9 `5cdc6a26`
2026-12-12T05:40:02Z (SL-PLAN round 31, areas C D — the subject's own parent).
Git-clock gaps across the 25 chain: median 4 s, min 2 s, max 9 s (derived M),
the 9 s gap sitting between git18 (2026-12-12T05:39:27Z) and git32
(2026-12-12T05:39:36Z). Lags shrink monotonically-ish across the wave
(245 s at the head to 188 s at the tail, derived M+B) because the git clock
runs at a median 4 s/commit while the hub clock runs at a median 2 s/flip —
a cadence description, labelled inference, not a measured cause and never a
per-row latency. The last enumerated hub second is git28 at
2026-12-12T05:44:26Z (tier B), which is also the brief's window end and its
stated last flip (tier B), and git28 is the chain's last commit (tier M);
identity of that last flip still rests on the row id in its subject, never on
the two clocks agreeing.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_26121205491705f2f7 (2026-12-12, tier B): the burst_lander
landed 25 git rows on 2026-12-12 (done_at 05:43:28Z-05:44:26Z), zeroing the
twenty-three allocated seats (leader probe 2026-12-12T05:48:55Z OPEN=0 each);
~10 READY rows still awaited verdicts — cite that state at the brief freeze,
never later; Fill16b rows stood claimed-stuck on a BURST brief-404 (mirror lag)
— for other seats, not this subject row, and its branch is not rebuilt here;
git15's row stood todo re-offered with its FIX closed (main `3adb381`, tier B)
and orchestrator resume pending engine (evidence only — never merged with any
git stamp here); and 7 HELP-blocked rows still stood blocked as separate rows —
for git13, git21, git28 and git29 the brief states explicitly that their blocked
rows are separate from the landed rows audited here (git19 carries no such note).
Seats landing one row in this wave does not clear any other row of the same
seat; this audit keys by row id throughout.

## Findings

1. **Squash identity for the subject is clean, single-file and chain-linked.**
   Commit `7f60ab7a9311` (2026-12-12T05:40:06Z, tier M) names git19 + the
   subject row id, its parent is the immediately preceding wave commit
   (`5cdc6a26`, git9 SL-PLAN), its parent diff adds only
   `studies/git19-wave31-landing-1212.md` (295 insertions), the file blob
   is unchanged at HEAD `7b37e40`, and the commit is an ancestor of HEAD.
   No wrong-sha or extra-file land hides in this row.
2. **Builder-side equivalence is the one leg the clone cannot close.** Exactly
   one commit in `git log --all` (2026-12-12) carries the subject tree
   `0703440fbfc1`, so the builder's original READY head is unreachable here and
   no direct tree-diff against it exists. The honest grade is PASS-ID
   (subject/parent/files/blob) with the READY-sha diff NIC — the brief's
   "verify squash equivalence yourself" is discharged to exactly that limit.
3. **READY->LANDED latency and first-try are unmeasurable for this row.**
   Claim/SEEN/READY/FIX seconds are NIC (no board DB in clone,
   `.gitignore:8`); the computable intervals are filing->squash 4886 s (D+M)
   and filing->flip 5116 s (D+B), with squash->flip 230 s (M+B). Any sentence
   of the form "git19 landed first-try after a N-minute READY wait" would
   invent a READY second; this study writes none. No brief-404/mirror-lag
   artefact for this row is in the clone either (NIC); the brief's Fill16b
   brief-404 note covers other seats' rows and proves nothing here.
4. **Two clocks, same order for the enumerated 23, ~227 s apart (median).**
   Git squash stamps (2026-12-12T05:39:23Z-05:41:18Z, tier M) and hub flips
   (2026-12-12T05:43:28Z-05:44:26Z enumerated, tier B) enumerate the 23 seats
   in identical order, lags 188-245 s (median 227 s, derived M+B) — 48 s above
   the prior wave's enumerated median of 179 s
   (`studies/git19-wave31-landing-1212.md:156`, 2026-12-12; derived M+B then),
   a cadence change to describe, never pooled into a per-row latency. Order
   agreement corroborates the pairing; identity still rests on the row id
   inside each commit subject.
5. **The 25-git-row wave is a full linear chain, but only 23 of its 25 hub
   seconds are enumerated.** The 2 unenumerated commits (tier M) are git4
   (`1ef064a2`, 2026-12-12T05:39:45Z) and git9 SL-PLAN (`5cdc6a26`,
   2026-12-12T05:40:02Z, the subject's parent), so the subject is "12th of 25
   (git) / 10th of 23 enumerated (hub)" — never "12th of 25" on the hub clock.
   Unlike the prior wave, both hub window ends are named (git34 first at
   2026-12-12T05:43:28Z, git28 last at 2026-12-12T05:44:26Z, tier B), so no
   window-start seat needs inference this wave. Enumerated-gap statistics
   (max 5 s) span unenumerated flips and must not be read as hub pauses.
6. **Seat landing does not clear a seat's other rows.** git13, git21, git28
   and git29 landed rows in this wave (tier B+M, 2026-12-12) while their
   separate HELP-blocked rows stayed blocked (brief, tier B). Audits keyed by
   seat instead of row id would merge these; this audit keys by row id
   throughout. The same recursion applies to this study family itself: the
   subject row landed by writing the prior wave's audit, and this audit of
   that landing is itself a row whose landing will be audited only if keyed
   by its own row id.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a
   git-reachable artefact** — newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, builder head sha — before the burst branch dies. This wave
   is the cost again: for the subject row on 2026-12-12 every gate-leg second
   is NIC forever from clone evidence, and only the squash commit survives.
2. **Enumerate all 25 hub `done_at` seconds for a wave before ranking hub
   positions.** Here 2 of 25 hub seconds are missing (2026-12-12, tier B)
   even though their git commits are in-chain (tier M); until enumerated,
   write "10th of 23 enumerated (hub) / 12th of 25 (git)" and never name a
   hub second for git4 `1ef064a2` or git9 `5cdc6a26` from the git clock.
3. **Record the builder head sha where the squash can be diffed against it**
   (landed commit body or LANDED note). Here the subject tree is unique in the
   clone (2026-12-12), so equivalence stops at PASS-ID; a recorded head sha
   would have made it a direct tree-diff.
4. **Grade every landing in separate totals** — git identity (M), gate legs
   (B/NIC), strict evidence==LANDED (NIC in clone) — and never merge them into
   one "verified". Subject verdict: PASS-ID (M), flip second tier B, latency
   and first-try NIC. A median lag (227 s here, 2026-12-12, derived M+B; 179 s
   in the prior wave) is a description of the lander cadence, never a per-row
   latency proof.
5. **State clock, tier and freeze per timestamp; pair by row id.** Git stamps
   (M, converted from -05:00) and hub seconds (B) differ by 230 s for the
   subject (2026-12-12T05:40:06Z vs 2026-12-12T05:43:56Z); deriving a lag is
   allowed with tiers labelled, deriving identity from proximity or from
   order-agreement alone is not.
6. **Keep seat and row apart in every fleet count.** A seat landing one row in
   a wave (git13/git21/git28/git29 here, tier B+M, 2026-12-12) leaves its
   separate blocked rows untouched; seat-keyed tallies would silently clear
   or double-count them — and would double-count audit-of-audit rows whose
   subject is itself a landing study.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git19-wave31-landing-1212.md` (subject study landed by commit `7f60ab7`: tier discipline, two-clock method, writing-time freeze bound, harness-edit precedent) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S3 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S4 | `studies/git19-wave28-landing-1212.md` (precedent wave audit: tier grades, PASS-ID discipline, position wording) | 2026-12-12 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S6 | Brief for row t_26121205491705f2f7 (hub tier B: flip window 2026-12-12T05:43:28Z-05:44:26Z, 23 enumerated `done_at` incl. subject 05:43:56Z, probe 2026-12-12T05:48:55Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S7 | This round's git replay at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43`, freeze 2026-12-12T05:56:14Z (25-commit linear chain from parent `2ca394da9218`, subject parent/tree/blob, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `studies/evidence-sha-discipline-1210.md` (landed / READY / evidence-target SHA definitions; Date line 3) | 2026-12-11 | tool (within 60d) |

8 dated sources; all are within 60 days of 2026-12-12, so the 2-year method
class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone, and no
number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave35-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by checker re-run and re-measured after this line: grep count `102` (exit 0);
`python3 tools/study_freshness_check.py studies/git19-wave35-landing-1212.md` exit 0 (`dated=13 oldest=2026-12-09 reference=2026-12-12`, on this same dated line).
