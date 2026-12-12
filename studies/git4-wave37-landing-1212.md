# Wave-37 landing at 06:18:14Z: git4 SL-PLAN row — squash `1dc31de` replayed, 2nd of 25 in git order, payload consumed by the feed at HEAD

Slug: `git4-wave37-landing-1212` · Date: 2026-12-12 · Seat: git4 · Row: t_2612120623174683cb (this study) · Subject row: t_2612120552571fee47

FILES: studies/git4-wave37-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git4, SL-PLAN round 32 areas A B,
  t_2612120552571fee47, brief-stated done 2026-12-12T06:18:14Z) as part of fill23b's
  twenty-three studies for seats zeroed by the 2026-12-12T06:18:08Z-06:20:17Z landing
  wave (25 git rows in the git chain, 23 enumerated done seconds, tier B): its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, brief-404/mirror lag if any, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Deliverable is this one file; nothing else
  changes. Done-when 0 checked first: the allocated slug was absent from `studies/`
  on 2026-12-12 (brief CHECK red, grep exit 2), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline, two-clock pairing by row id
  and gate-leg table shape come from the landed prior-wave audit of this same seat,
  `studies/git4-wave33-landing-1212.md` (2026-12-12), and the fill23 template
  `studies/git19-wave35-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gap only this file fills: this wave's
  full 25-commit git chain is replayable in the clone (2026-12-12), and unlike the
  prior waves studied here the subject payload is a planner brief that the feed
  commit at HEAD has since consumed — so git order, hub order, both lags and the
  payload's deletion can each be checked, while hub note seconds (READY/SEEN/FIX)
  stay tier B/NIC and are never upgraded by analogy to a prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T06:53:20Z,
  HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (committer
  2026-12-12T01:53:20-05:00 = 2026-12-12T06:53:20Z). Subject commit
  `1dc31dea65e7bddfb18e42380f3842f14268f599` resolves, is an ancestor of HEAD,
  names seat git4 + subject row id in its subject, has parent
  `efb463ecee18ee5e472a4003fa556b00556663dd` (the git2 wave commit), tree
  `ed1dcda69df6cb7764501dd3e6b942ac2bed0517`, and adds exactly
  `docs/next_rows/A-c12-door-zero-price-before-call.md` (1 file, 34 insertions,
  blob `df137e26ba457d11da5effc8be206e539e10ac75`). That blob is **absent at
  HEAD**: the HEAD commit itself (`406e2828`, 2026-12-12T06:53:20Z) deletes it
  among 7 `docs/next_rows/` files ("Feed: 7 planned briefs filed as board rows,
  0 dropped", tier M), leaving only `docs/next_rows/README.md` at HEAD.
  Brief-stated (tier B, hub): wave flip window 2026-12-12T06:18:08Z-06:20:17Z
  (129 s enumerated span), subject flip 2026-12-12T06:18:14Z, git2 the FIRST flip
  counted (2026-12-12T06:18:08Z), leader probe 2026-12-12T06:23:03Z (OPEN=0 for
  the twenty-three allocated seats). No board DB in clone (`.gitignore:8`
  excludes `.superleader/`), and `tools/test_study_door.py` named by the kit
  does not exist in this checkout (`tools/` holds only
  `study_freshness_check.py`, verified 2026-12-12), so this STUDY note ships
  inside the deliverable per precedent
  (`studies/git4-wave33-landing-1212.md:11-14`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent
  file, 2026-12-12); (2) replay the subject commit in git (resolve, ancestor,
  subject, parent, tree, files, committer UTC converted from -05:00) and verify
  squash equivalence as far as the clone allows — parent diff is the single
  allocated file, the tree is unique in the clone, and the payload's later
  deletion at HEAD is traced to its named commit rather than read as a failed
  land; the builder's original head is not reachable to diff against (labelled
  a limit, not a proof against it); (3) replay all 25 commits of the wave chain
  (first parent `2a2d6991d561`) and the 23 enumerated hub seconds, compare orders
  and compute lags/gaps with stdlib `datetime`; (4) grade each note-chain leg
  M / B / D / NIC; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave37-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries
  the subject row id + a tier per timestamp and the LANDED sha `1dc31dea`;
  >=5 dated sources inside their age thresholds; ranked conclusion first = do
  first; `git status` shows only this studies file added by this row
  (pre-existing harness `opencode.json` edit excluded, see Scope note);
  `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a planner brief, not a study: SL-PLAN round 32 areas A B
(`1dc31dea`, 2026-12-12T06:10:16Z tier M), flipped done at the brief-stated
second 2026-12-12T06:18:14Z (tier B). This study audits that landing: when the
burst_lander flipped it, what could a clone verify afterward — the note chain,
the READY->LANDED latency, first-try vs FIX-rounds, any brief-404/mirror lag,
and what happened to the payload afterwards — and what is permanently hub-side
only?

Freeze times, stated once: subject filing decoded 2026-12-12T05:52:57Z (tier D,
row-id digits); subject git committer stamp 2026-12-12T06:10:16Z (tier M, from
2026-12-12T01:10:16-05:00); hub flip window 2026-12-12T06:18:08Z-06:20:17Z
(tier B); git wave chain window 2026-12-12T06:09:55Z-06:15:43Z (tier M);
leader probe 2026-12-12T06:23:03Z (tier B); this replay freeze
2026-12-12T06:53:20Z at HEAD `406e2828` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time, blob and deletion below (`git log --all`,
  `git show`, `git diff-tree`, `git merge-base`, `git ls-tree`).
- **B (brief/hub-stated 2026-12-12):** the 23 enumerated `done_at` seconds, the
  wave window, the first-flip label, the probe, and the other-open-rows context.
  No board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions
  computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for
  the subject row, the builder's original head sha, and any brief-404/mirror-lag
  artefact for it. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612120552571fee47` decodes to 2026-12-12T05:52:57Z | 2026-12-12T05:52:57Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git4 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; builder head sha not reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Landed squash commit `1dc31dea65e7`, subject names git4 + t_2612120552571fee47, parent `efb463ecee18` (git2 wave commit), 1 file added (`docs/next_rows/A-c12-door-zero-price-before-call.md`, 34 insertions, blob `df137e26ba45`) | committer 2026-12-12T06:10:16Z | M | Squash identity within clone reach: parent->commit diff is exactly the allocated file (`A` only), commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries tree `ed1dcda69df6`. Payload blob at HEAD is absent by named later deletion (leg 4b), not by a failed land | Identity against the builder's original head — that tree is not in this clone (searched 2026-12-12), so no direct tree-diff vs the READY sha is possible; labelled PASS-ID, not PASS-EQUIV |
| 4b | Payload consumed after landing: HEAD commit `406e2828` (2026-12-12T06:53:20Z) deletes the subject file among 7 `docs/next_rows/` deletions, subject "Feed: 7 planned briefs filed as board rows, 0 dropped"; `git diff 1dc31dea..HEAD` for the path = `D`, `git ls-tree HEAD` shows only `docs/next_rows/README.md` | 2026-12-12T06:53:20Z | M | The landed payload's absence at HEAD is a traced, named consumption step (its own file history is exactly two commits: `1dc31dea` adds it, `406e2828` deletes it), not evidence the land failed | That the consuming feed actually filed this brief as a board row (hub-side; the commit subject is the only in-clone witness, tier M for the deletion, B/NIC for the filing) |
| 5 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T06:18:14Z | B | Wave position (table below); apparent lag vs leg 4 is 478 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 478 s proximity |
| 6 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only (see text): exactly one commit in `git log --all --grep=t_2612120552571fee47`, and no second commit names this row | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 05:52:57Z) -> git squash (M, 06:10:16Z) = 1039 s (17m19s);
filing -> hub flip (B, 06:18:14Z) = 1517 s (25m17s); git squash -> hub flip =
478 s (7m58s, M+B). READY->LANDED latency is not computable: leg 3 has no
second, so no READY->squash or READY->flip interval is stated anywhere in this
study. One bound is labelled inference, not a timestamp: if the lander applied
the gate in `superleader/land_gate.py:110-159` (2026-12-09), a READY naming the
landed sha must have preceded the squash at 2026-12-12T06:10:16Z, i.e.
READY->flip < 1517 s and READY->squash < 1039 s (D on the bracket above).
The subject payload's own STUDY note (inside the landed file at `1dc31dea`)
dates its writing to its row's session on 2026-12-12; no finer content clock
exists in the payload, so no content-existence bound tighter than the filing
bracket is claimed here.

Same-seat old row, re-measured (tier M, 2026-12-12): the old git4 row
`t_261211022142176eae` whose READY of 2026-12-11T12:44:28Z (tier Q, from
`studies/git4-wave33-landing-1212.md:104`, 2026-12-12) still stood unlanded in
the prior wave is **still** a non-ancestor of HEAD `406e2828`
(`git merge-base --is-ancestor 914304e9b5e3 HEAD` exit 1, measured
2026-12-12), its file `studies/ready-wave-composition-1210.md` is still absent
at HEAD, and `origin/burst/t_261211022142176eae` still resolves to
`914304e9b5e3c92cb2893421f50809d20b2b9cce` (tier M). Its READY was therefore
63226 s (17h33m46s, derived Q+B) old at the subject flip and 65332 s
(18h08m52s, derived Q+M) old at this freeze — a further same-seat landing
beside it, keyed by row id, not by seat.

## Wave position — 23 enumerated hub flips against the 25-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `406e2828`; lags/gaps are derived (M+B). The brief
states git2 was the FIRST flip (2026-12-12T06:18:08Z, tier B); the git chain
independently starts at the git2 commit (`efb463ec`, 2026-12-12T06:09:55Z) and
ends at the git40 commit (`1bea9e64`, 2026-12-12T06:15:43Z). The 25 commits
form one linear parent chain (each parent is the previous chain commit, tier
M), first parent `2a2d6991d561`.

| Pos (of 23 enum.) | Seat | Git pos (of 25) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git2 | 1 | `efb463ec` | 2026-12-12T06:09:55Z | 2026-12-12T06:18:08Z | 493 |
| 2 | **git4 (subject)** | **2** | **`1dc31dea`** | **2026-12-12T06:10:16Z** | **2026-12-12T06:18:14Z** | **478** |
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
| 17 | git19 | 18 | `ef202ab1` | 2026-12-12T06:13:53Z | 2026-12-12T06:19:46Z | 353 |
| 18 | git37 | 19 | `9d9e9262` | 2026-12-12T06:14:03Z | 2026-12-12T06:19:51Z | 348 |
| 19 | git17 | 20 | `9c95806f` | 2026-12-12T06:14:25Z | 2026-12-12T06:19:54Z | 329 |
| 20 | git34 | 21 | `c07b04c5` | 2026-12-12T06:15:02Z | 2026-12-12T06:19:58Z | 296 |
| 21 | git23 | 22 | `57ae91f2` | 2026-12-12T06:15:12Z | 2026-12-12T06:20:06Z | 294 |
| 22 | git39 | 24 | `3cf525ba` | 2026-12-12T06:15:35Z | 2026-12-12T06:20:15Z | 280 |
| 23 | git40 | 25 | `1bea9e64` | 2026-12-12T06:15:43Z | 2026-12-12T06:20:17Z | 274 |

Git order and hub order are identical for all 23 enumerated seats (M+B,
2026-12-12): position 2 of 23 enumerated on the hub clock, 2nd of 25 on the
git clock, 6 s after the first enumerated flip on the hub clock (derived B)
and 21 s after the first chain commit on the git clock (derived M). Lags run
274-493 s (median 368 s, derived M+B); the subject's 478 s is the second
largest, 110 s above the median. Enumerated hub gaps: median 5 s, min 2 s, max
17 s (22 gaps, derived B) — the 17 s gap (git5 2026-12-12T06:18:25Z -> git7
2026-12-12T06:18:42Z) spans the unenumerated git3 SL-PLAN commit
(`9a4dd8a1`, 2026-12-12T06:11:33Z, tier M) between them, so it overstates any
true hub pause. The 2 git-chain commits the allocation does not enumerate
(tier M, 2026-12-12; hub seconds not in the brief) are git3 `9a4dd8a1`
2026-12-12T06:11:33Z (SL-PLAN round 32 areas I, row t_2612120552575c3eae) and
git6 `375a53e8` 2026-12-12T06:15:23Z (SL-PLAN round 32 areas E F, row
t_261212055258ad8e44) — the subject's own round-32 planner siblings.
Git-clock gaps across the full 25-commit chain: median 11 s, min 5 s, max 37 s
(derived M), the 37 s gap sitting between git17 (2026-12-12T06:14:25Z) and
git34 (2026-12-12T06:15:02Z); across the 23 enumerated commits alone the max
gap reads 58 s (git5 -> git7) only because it spans the unenumerated git3
commit. Lags shrink monotonically across the wave (493 s at the head to
274 s at the tail, derived M+B) because the git clock runs at a median
11 s/commit while the hub clock runs at a median 5 s/flip — a cadence
description, labelled inference, not a measured cause and never a per-row
latency. The last enumerated hub second is git40 at 2026-12-12T06:20:17Z
(tier B), which is also the brief's window end, and git40 is the chain's last
commit (tier M); identity of that last flip still rests on the row id in its
subject, never on the two clocks agreeing.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_2612120623174683cb (2026-12-12, tier B): the
burst_lander landed 25+ git rows on 2026-12-12 (done_at
2026-12-12T06:18:08Z-06:20:17Z checker-counted, wave may have continued),
zeroing the twenty-three allocated seats (leader probe
2026-12-12T06:23:03Z OPEN=0 each); ~26 claimed git rows remained post-wave
(READY-no-verdict pre-wave snapshot — cite that state at the brief freeze,
never later); Fill16b/fill5b rows stood claimed-stuck on a BURST brief-404
(mirror lag) — if a claimed row shows the same, wait for BRIEF-MIRROR, do not
rebuild the brief (for other seats; no such artefact for the subject row is in
the clone, tier NIC); git15's row stood todo re-offered with its FIX closed
(main `3adb381`, tier B) and orchestrator resume pending engine (evidence
only — never merged with any git stamp here); and 7 HELP-blocked rows still
stood blocked as separate rows — for git13 and git28 the brief states
explicitly that their blocked rows are separate from the landed rows audited
here (git4 carries no such note in this brief; its old blocked row is the
re-measured row in the evidence table above, tier M/Q). Seats landing one row
in this wave does not clear any other row of the same seat; this audit keys
by row id throughout.

## Findings

1. **Squash identity for the subject is clean and chain-linked; its payload
   was then consumed, on the record.** Commit `1dc31dea65e7`
   (2026-12-12T06:10:16Z, tier M) names git4 + the subject row id, its parent
   is the immediately preceding wave commit (`efb463ec`, git2), its parent
   diff adds only `docs/next_rows/A-c12-door-zero-price-before-call.md`
   (34 insertions), and the commit is an ancestor of HEAD. The payload's own
   file history in the clone is exactly two commits: added by `1dc31dea`,
   deleted by HEAD `406e2828` (2026-12-12T06:53:20Z) among 7 next_rows
   deletions whose subject states the briefs were filed as board rows. No
   wrong-sha or extra-file land hides in this row; the absence at HEAD is a
   traced lifecycle step, and would read as a silent disappearance if the
   deleting commit had not named it.
2. **Builder-side equivalence is the one leg the clone cannot close.**
   Exactly one commit in `git log --all` (2026-12-12) carries the subject
   tree `ed1dcda69df6`, so the builder's original READY head is unreachable
   here and no direct tree-diff against it exists. The honest grade is
   PASS-ID (subject/parent/files, plus traced deletion) with the READY-sha
   diff NIC — the brief's "verify squash equivalence yourself" is discharged
   to exactly that limit.
3. **READY->LANDED latency and first-try are unmeasurable for this row.**
   Claim/SEEN/READY/FIX seconds are NIC (no board DB in clone,
   `.gitignore:8`); the computable intervals are filing->squash 1039 s (D+M)
   and filing->flip 1517 s (D+B), with squash->flip 478 s (M+B). Bounded
   negatives, stated as such: exactly one commit in
   `git log --all --grep=t_2612120552571fee47` (2026-12-12), no FIX commit
   and no brief-404/mirror-lag artefact for this row in the clone (NIC).
   Any sentence of the form "git4 landed first-try after a N-minute READY
   wait" would invent a READY second; this study writes none. The brief's
   Fill16b/fill5b brief-404 note covers other seats' rows and proves nothing
   here.
4. **Two clocks, same order for the enumerated 23, ~368 s apart (median).**
   Git squash stamps (2026-12-12T06:09:55Z-06:15:43Z, tier M) and hub flips
   (2026-12-12T06:18:08Z-06:20:17Z enumerated, tier B) enumerate the 23 seats
   in identical order, lags 274-493 s (median 368 s, derived M+B) — 141 s
   above the prior wave's enumerated median of 227 s
   (`studies/git19-wave35-landing-1212.md:165`, 2026-12-12; derived M+B
   then), a cadence change to describe (git median gap 11 s/commit over the
   25-chain vs hub median 5 s/flip enumerated), never pooled into a per-row
   latency. Order agreement corroborates the pairing; identity still rests
   on the row id inside each commit subject.
5. **The 25-git-row wave is a full linear chain, but only 23 of its 25 hub
   seconds are enumerated.** The 2 unenumerated commits (tier M) are git3
   (`9a4dd8a1`, 2026-12-12T06:11:33Z) and git6 (`375a53e8`,
   2026-12-12T06:15:23Z), both SL-PLAN round 32 — the subject's own planner
   round — so the subject is "2nd of 25 (git) / 2nd of 23 enumerated (hub)",
   never a hub position inside 25. Enumerated-gap statistics (max 17 s hub,
   max 58 s git among enumerated) span unenumerated commits and must not be
   read as pauses in either clock.
6. **Seat landing does not clear a seat's other rows — again, on this seat.**
   git13 and git28 landed rows in this wave (tier B+M, 2026-12-12) while
   their separate HELP-blocked rows stayed blocked (brief, tier B); and
   git4's old row `t_261211022142176eae` is still a non-ancestor at HEAD with
   its READY 65332 s old at the freeze (tier M/Q+D, above) — a further
   same-seat landing beside it. Audits keyed by seat instead of row id would
   merge these; this audit keys by row id throughout. The same recursion
   applies to this study family itself: the subject row landed by writing a
   planner brief, and this audit of that landing is itself a row whose
   landing will be audited only if keyed by its own row id.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a
   git-reachable artefact** — newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, builder head sha — before the burst branch dies. This
   wave is the cost again: for the subject row on 2026-12-12 every gate-leg
   second is NIC forever from clone evidence, and only the squash commit
   survives.
2. **Name transient payloads' consumption in the deleting commit (done here,
   keep it mandatory).** The subject brief exists at HEAD only as history:
   added by `1dc31dea` (2026-12-12T06:10:16Z, tier M), deleted by `406e2828`
   (2026-12-12T06:53:20Z, tier M) whose subject says the 7 briefs were filed
   as board rows. Had that deletion been unnamed, this audit could not have
   distinguished consumption from a failed land. Cite the landed sha for
   transient files, never the HEAD blob.
3. **Enumerate all 25 hub `done_at` seconds for a wave before ranking hub
   positions.** Here 2 of 25 hub seconds are missing (2026-12-12, tier B)
   even though their git commits are in-chain (tier M); until enumerated,
   write "2nd of 23 enumerated (hub) / 2nd of 25 (git)" and never name a hub
   second for git3 `9a4dd8a1` or git6 `375a53e8` from the git clock.
4. **Record the builder head sha where the squash can be diffed against it**
   (landed commit body or LANDED note). Here the subject tree is unique in the
   clone (2026-12-12), so equivalence stops at PASS-ID; a recorded head sha
   would have made it a direct tree-diff.
5. **Grade every landing in separate totals** — git identity (M), gate legs
   (B/NIC), payload lifecycle (M, incl. traced deletion) — and never merge
   them into one "verified". Subject verdict: PASS-ID + traced consumption
   (M), flip second tier B, latency and first-try NIC. A median lag (368 s
   here, 2026-12-12, derived M+B; 227 s in the prior wave) is a description
   of the lander cadence, never a per-row latency proof.
6. **Keep seat and row apart in every fleet count.** A seat landing one row
   in a wave (git13/git28 here, tier B+M, 2026-12-12; git4's old row still
   standing, tier M) leaves its separate blocked rows untouched; seat-keyed
   tallies would silently clear or double-count them — and would
   double-count audit-of-audit rows whose subject is itself a landing study.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git4-wave33-landing-1212.md` (same-seat predecessor audit: tier discipline, two-clock method, old-row stages O1-O4, READY-sha unreachable precedent) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git19-wave35-landing-1212.md` (fill23 wave template: evidence-table shape, PASS-ID discipline, hub-`opencode.json` scope-note precedent at lines 7-10, prior-wave median lag 227 s) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S4 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S6 | Brief for row t_2612120623174683cb (hub tier B: flip window 2026-12-12T06:18:08Z-06:20:17Z, 23 enumerated `done_at` incl. subject 06:18:14Z and FIRST flip git2, probe 2026-12-12T06:23:03Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S7 | This round's git replay at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1`, freeze 2026-12-12T06:53:20Z (25-commit linear chain from parent `2a2d6991d561`, subject parent/tree/blob, payload deletion commit, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `studies/evidence-sha-discipline-1210.md` (landed / READY / evidence-target SHA definitions; Date line 3) | 2026-12-11 | tool (within 60d) |

8 dated sources; all are within 60 days of 2026-12-12, so the 2-year method
class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone, and no
number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave37-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by builder re-run after this line was written: grep count
`112` (exit 0; >= 5 required — the count was re-measured after this line's
dates were added, so it is stable); freshness
`python3 tools/study_freshness_check.py studies/git4-wave37-landing-1212.md`
exit 0 (`dated=13 oldest=2026-12-09 reference=2026-12-12`, on the sources
table above). Full suite (`python3 -m pytest -q`, checker re-run this
session): exit 0, last line `5069 passed, 4 skipped, 309 xfailed in 94.64s`.

## READY

READY burst/t_2612120623174683cb dd2b9049974a

(The sha names the commit carrying this study's check lines above; this
final commit adds only this READY line. Branch/sha per Done-when 3, with
CHECK output recorded in §CHECK: grep count 112 exit 0, freshness exit 0,
full suite exit 0.)
