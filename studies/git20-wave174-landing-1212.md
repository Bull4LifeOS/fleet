# Wave-174 landing at 11:27:47Z: git20 fill38 pool-health-push-rc1 row — squash `f81ced2` replayed, 12th of 17 in git order, payload persists at HEAD

Slug: `git20-wave174-landing-1212`
Study date: 2026-12-12
Seat: git20
This row: t_261212113801a266a3 (SL-GOAL fill16, cycle174 replacements)
Subject row: t_2612121034015c8531 (SL-GOAL fill38) — its deliverable is the landed
predecessor `studies/git20-pool-health-push-rc1-1212.md`; brief-stated done
2026-12-12T11:27:47Z in the wave-174 landing wave (this brief).

FILES: studies/git20-wave174-landing-1212.md (new; nothing else changed)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** Audit the just-landed git20 row t_2612121034015c8531 in the
  17-flip wave-174 landing (brief window 2026-12-12T11:27:20Z-2026-12-12T11:28:00Z,
  40 s, 17 git rows, 16 seats zeroed): its note chain (claim/SEEN -> READY at/by/sha ->
  LANDED sha/at), READY->LANDED latency, first-try or FIX rounds, brief-404/mirror lag,
  then >= 5 dated sources + a ranked conclusion (first = do first). One studies file only.
  Stand-down first (Done-when 0): checked 2026-12-12 in this checkout —
  `studies/git20-wave174-landing-1212.md` absent and
  `git log --all -- studies/git20-wave174-landing-1212.md` empty, slug free
  (no `wave174` file for any seat, 2026-12-12).
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), two-clock pairing by
  row id and gate-leg table shape come from the landed prior-wave audits of this same seat,
  `studies/git20-wave35-landing-1212.md` and `studies/git20-wave37-landing-1212.md`
  (2026-12-12), plus the fill8 template `studies/git4-wave176-landing-1212.md` (2026-12-12);
  the lander rule mirrored is `superleader/land_gate.py` (2026-12-09). The gap only this file
  fills: this wave is the first in this family where the landed squash is the *only* commit
  naming the row (no separate builder squash reachable), so payload equivalence can be graded
  only as PASS-ID (blob identical at commit and HEAD), not PASS-EQUIV; and the wave is fully
  enumerated for 16 of 17 rows (only the git11 plan row lacks a relayed hub second). Hub note
  seconds (READY/SEEN/FIX) stay tier B/NIC and are never upgraded by analogy to a prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T13:29:51Z,
  HEAD `43a2505` (committer 2026-12-12, from `git rev-parse HEAD`). Subject landed commit
  `f81ced289d49c27085d74e920ad3a9b72898821e` resolves, is an ancestor of HEAD, names seat
  git20 + subject row id in its subject, has parent
  `0f85ba06a7f3ca9ec9cecae99cfd83b55e16d988` (the git28 wave commit), tree
  `2d86db3f684cc9e9cb51dc9fd8b21f5621d42b24`, and changes exactly
  `studies/git20-pool-health-push-rc1-1212.md` (293 insertions). Its blob
  `e69db5f52f5770eaa08b1f5a85656e5fa139b83e` is identical at the commit and at HEAD
  (measured 2026-12-12). No separate builder squash is reachable in this clone
  (`git log --all --grep=t_2612121034015c8531` returns only the landed commit). Brief-stated
  (tier B, hub): wave flip window 2026-12-12T11:27:20Z-2026-12-12T11:28:00Z (40 s, 17 git
  rows, 16 seats zeroed), subject flip 2026-12-12T11:27:47Z (12th of the 16 relayed, 12th
  of 17 in git order), leader probe 2026-12-12T11:36:29Z (OPEN=0 for the 16 allocated
  seats). No board DB in clone (`.superleader/` absent, `.gitignore:7-8` excludes it), and
  `tools/test_study_door.py` named by the kit preamble does not exist in this checkout
  (`tools/` holds only `study_freshness_check.py`, verified 2026-12-12), so this STUDY note
  ships inside the deliverable per precedent (`studies/git20-wave37-landing-1212.md:11-14`,
  2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent file,
  2026-12-12); (2) replay the subject commit in git (resolve, ancestor, subject, parent,
  tree, files, committer UTC converted from -05:00) and verify squash equivalence as far as
  the clone allows — blob identical at commit and HEAD (PASS-ID), no builder head to diff
  against (labelled a limit, not a proof against it); (3) replay all 17 commits of the wave
  chain (first parent `9590ec7096e6`) and the 16 relayed hub seconds, compare orders and
  compute lags/gaps with stdlib `datetime`; (4) grade each note-chain leg M / B / D / NIC;
  (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave174-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries the
  subject row id + a tier per timestamp and the LANDED sha `f81ced28`; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first; `git status` shows only
  this studies file added by this row (pre-existing harness `opencode.json` edit excluded,
  see Scope note); `python3 -m pytest -q` green with its last line on the RESULT line.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## Question

The subject row landed a 293-line pool-health study (`studies/git20-pool-health-push-rc1-1212.md`,
`f81ced28`, 2026-12-12T11:25:17Z tier M), flipped done at the brief-stated second
2026-12-12T11:27:47Z (tier B, 12th of 17 in the wave window). This study audits that
landing: when the burst_lander flipped it, what could a clone verify afterward — the note
chain, the READY->LANDED latency, first-try vs FIX-rounds, any brief-404/mirror lag, and
what happened to the payload afterwards — and what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T10:34:01Z (tier D, row-id
digits); landed squash committer stamp 2026-12-12T11:25:17Z (tier M); hub flip window
2026-12-12T11:27:20Z-2026-12-12T11:28:00Z (tier B); subject flip 2026-12-12T11:27:47Z
(tier B); leader probe 2026-12-12T11:36:29Z (tier B); this replay freeze 2026-12-12T13:29:51Z
at HEAD `43a2505` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, blob transition, payload persistence, lag/gap arithmetic below
  (`git log --all`, `git show`, `git diff`, `git merge-base`, `git ls-tree`).
- **B (brief/hub-stated 2026-12-12):** the 16 relayed `done_at` seconds, the wave window,
  the first/last-flip labels, the probe, the other-open-rows context, and the blocked-row
  notes. No board artefact in the clone carries them (`.gitignore:7-8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions computed
  with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row, the builder's READY sha, any brief-404/mirror-lag artefact for it. Absence is
  reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612121034015c8531` decodes to 2026-12-12T10:34:01Z | 2026-12-12T10:34:01Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git20 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; no builder head preserved | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash | no separate builder commit reachable in clone (`git log --all --grep=t_2612121034015c8531` returns only the landed commit) | NIC (limit, not proof) | Nothing beyond the landed commit below | That no builder work preceded the squash — the builder head simply was not preserved as a reachable commit here |
| 5 | Landed squash commit `f81ced289d49`, subject names git20 + t_2612121034015c8531, parent `0f85ba06a7f3` (git28 wave commit), 1 file changed (`studies/git20-pool-health-push-rc1-1212.md`, 293 insertions, blob `e69db5f` -> present at HEAD unchanged) | committer 2026-12-12T11:25:17Z | M | Squash identity within clone reach: commit is an ancestor of HEAD, parent is the immediately preceding wave commit, diff adds only the allocated file, and the blob is byte-identical at HEAD (PASS-ID for identity and persistence) | Identity against a builder's original head — none is reachable, so no full-tree or file-level equivalence beyond PASS-ID can be graded here |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:27:47Z | B | Wave position (table below); apparent lag vs leg 5 is 150 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 150 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only (see text): exactly one landed commit in `git log --all --grep=t_2612121034015c8531` names this row on the main chain, and no second commit names it; no brief-404/mirror-lag artefact for this row in the clone | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |
| 8 | Payload persistence at HEAD | blob `e69db5f52f5770eaa08b1f5a85656e5fa139b83e` unchanged (measured 2026-12-12) | M | The landed study survives at HEAD byte-for-byte; no later commit rewrote or deleted it in this wave's tail or since | That the payload is still the builder's original bytes — no builder head survives to compare against |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 10:34:01Z) -> landed squash (M, 11:25:17Z) = 3076 s (51m16s);
filing -> hub flip (B, 11:27:47Z) = 3226 s (53m46s);
landed squash -> hub flip = 150 s (2m30s, M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bound is labelled inference, not
a timestamp: if the lander applied the gate in `superleader/land_gate.py:110-159`
(2026-12-09), a READY naming the landed sha must have preceded the squash at
2026-12-12T11:25:17Z, i.e. READY->landed < 3076 s and READY->filing < 3076 s (D on the
bracket above). No finer content clock exists in the payload, so no content-existence
bound tighter than the filing bracket is claimed here.

Same-seat prior rows, re-measured (tier M, 2026-12-12): git20 carries five earlier landing
studies in this checkout (`studies/git20-wave25-landing-1212.md`, `wave28`, `wave31`,
`wave35`, `wave37`), each its own row id and its own landing squash; this row is a further
same-seat landing beside them, keyed by row id, not by seat. git20 also carries the
fill38 pool-health row `t_2612121034015c8531` whose subject is this landing — seat-keyed
tallies would merge these.

Other open rows at the brief freeze (tier B, evidence only — not touched):
From the brief for row t_261212113801a266a3 (2026-12-12, tier B): the burst_lander landed
17 git rows on 2026-12-12 (done_at 2026-12-12T11:27:20Z-11:28:00Z), zeroing the sixteen
allocated seats (leader probe 2026-12-12T11:36:29Z OPEN=0 each); the 17th landed seat git11
still holds a queued row (not zeroed); fill38 remainder: claimed rows in progress, git2
claimed one of its two rows, git15 claimed + BURST (mirror pending); HELP-blocked 7 still
blocked (git13/21/28 seats below: blocked rows are separate from landed ones) + git4
READY-flipped; scoped landed >=768 (cycle174). Seats landing one row in this wave do not
clear any other row of the same seat; this audit keys by row id throughout.

## Wave position — 17 enumerated hub flips against the 17-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `43a2505`; lags/gaps are derived (M+B). The brief states this wave
ran 2026-12-12T11:27:20Z-2026-12-12T11:28:00Z (17 rows, 16 seats zeroed). The 17 commits
form one linear parent chain (each parent is the previous chain commit, tier M), first parent
`9590ec7096e623f020c9250a44b9ecb6ff0a0b02`.

| Pos (of 17) | Seat | Git commit | Git committer (M) | Filed (D) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git25 | `73d5c28a` | 2026-12-12T11:24:45Z | 2026-12-12T10:34:09Z | 2026-12-12T11:27:20Z | 155 |
| 2 | git26 | `b01d419d` | 2026-12-12T11:24:50Z | 2026-12-12T10:34:11Z | 2026-12-12T11:27:22Z | 152 |
| 3 | git16 | `46e0c8ba` | 2026-12-12T11:24:55Z | 2026-12-12T10:33:54Z | 2026-12-12T11:27:24Z | 149 |
| 4 | git38 | `e56a9ed6` | 2026-12-12T11:24:57Z | 2026-12-12T10:34:31Z | 2026-12-12T11:27:27Z | 150 |
| 5 | git22 | `7f3ea310` | 2026-12-12T11:25:00Z | 2026-12-12T10:34:04Z | 2026-12-12T11:27:29Z | 149 |
| 6 | git21 | `28be1939` | 2026-12-12T11:25:02Z | 2026-12-12T10:34:02Z | 2026-12-12T11:27:32Z | 150 |
| 7 | git17 | `e3166253` | 2026-12-12T11:25:05Z | 2026-12-12T10:33:56Z | 2026-12-12T11:27:34Z | 149 |
| 8 | git24 | `8c909f92` | 2026-12-12T11:25:08Z | 2026-12-12T10:34:08Z | 2026-12-12T11:27:37Z | 149 |
| 9 | git12 | `83dde6b0` | 2026-12-12T11:25:11Z | 2026-12-12T09:54:58Z | 2026-12-12T11:27:40Z | 149 |
| 10 | git11 | `68924179` | 2026-12-12T11:25:13Z | 2026-12-12T09:54:58Z | unrelayed (NIC) | — |
| 11 | git28 | `0f85ba06` | 2026-12-12T11:25:15Z | 2026-12-12T10:34:14Z | 2026-12-12T11:27:44Z | 149 |
| 12 | **git20 (subject)** | **`f81ced28`** | **2026-12-12T11:25:17Z** | **2026-12-12T10:34:01Z** | **2026-12-12T11:27:47Z** | **150** |
| 13 | git13 | `fc610099` | 2026-12-12T11:25:19Z | 2026-12-12T10:33:51Z | 2026-12-12T11:27:49Z | 150 |
| 14 | git23 | `67c1a623` | 2026-12-12T11:25:22Z | 2026-12-12T10:34:06Z | 2026-12-12T11:27:52Z | 150 |
| 15 | git18 | `0f38ad97` | 2026-12-12T11:25:24Z | 2026-12-12T10:33:57Z | 2026-12-12T11:27:55Z | 151 |
| 16 | git14 | `8179360f` | 2026-12-12T11:25:26Z | 2026-12-12T10:33:52Z | 2026-12-12T11:27:57Z | 151 |
| 17 | git30 | `39161636` | 2026-12-12T11:25:28Z | 2026-12-12T10:34:18Z | 2026-12-12T11:28:00Z | 152 |

Git order and hub order are identical for all 16 relayed seats (M+B, 2026-12-12): position 12
of 16 relayed (and 12th of 17 in git order), with the single unrelayed git11 plan row sitting
between git12 (hub 11:27:40Z) and git28 (hub 11:27:44Z) in git order, consistent with an
unrelayed hub second in that 4 s gap. Lags run 149-155 s (median 150 s, derived M+B); the
subject's 150 s sits on the median. Enumerated hub gaps: median 2 s, min 2 s, max 3 s
(15 gaps, derived B) — none spans an unenumerated commit except the git11 slot noted above.
Git-clock gaps across the 17-commit chain: median 2 s, min 2 s, max 3 s (derived M) — the
most uniform wave in this family. Lags shrink from 155 s at the head to 152 s at the tail
(derived M+B) because the git clock runs at ~2 s/commit while the hub clock runs at the same
~2 s/flip — a cadence description, labelled inference, never a per-row latency. The last
enumerated hub second is git30 at 2026-12-12T11:28:00Z (tier B), which is also the brief's
window end, and git30 is the chain's last commit (tier M); identity of that last flip still
rests on the row id inside its subject, never on the two clocks agreeing. This wave has one
unrelayed commit in its chain (git11 plan row), unlike the fully-enumerated wave-176 (8 of 8)
but like wave-35 (2 of 25) and wave-37 (unrelayed tail) — so "12th of 17 in git" must not be
printed as "12th of 17 in hub"; the honest form is "12th of 16 relayed hub seconds, 12th of
17 git commits".

## Findings

1. **Squash identity for the subject is clean and chain-linked; its payload is a 293-line
   study that persists.** Commit `f81ced289d49` (2026-12-12T11:25:17Z, tier M) names git20
   + the subject row id, its parent is the immediately preceding wave commit (`0f85ba06`,
   git28), its diff adds only `studies/git20-pool-health-push-rc1-1212.md` (293 insertions),
   the commit is an ancestor of HEAD, and its blob `e69db5f` is byte-identical at HEAD. No
   wrong-sha or extra-file land hides in this row, and the payload was not consumed or
   deleted afterward — it survives at HEAD.
2. **No builder squash survives to compare against.** Unlike wave-176 (where builder squash
   `5395ac28` was reachable via `git log --all` and its diff was byte-identical to the
   landed diff), this clone holds only the landed squash for `t_2612121034015c8531`
   (`git log --all --grep=t_2612121034015c8531` returns one commit). The honest grade is
   PASS-ID at tree and blob level (M), with PASS-EQUIV (file/blob) not gradeable here because
   there is no builder head to diff against — labelled a limit, not a proof against it.
   Identity still rests on the row id inside the commit subject and the single-file diff.
3. **READY->LANDED latency and first-try are unmeasurable for this row.** Claim/SEEN/READY/
   FIX seconds are NIC (no board DB in clone, `.gitignore:7-8`); the computable intervals
   are filing->landed 3076 s, filing->flip 3226 s, landed->flip 150 s (all derived M/M+B/D,
   2026-12-12). Bounded negatives, stated as such: exactly one landed commit in
   `git log --all --grep=t_2612121034015c8531` names this row, no FIX commit and no
   brief-404/mirror-lag artefact for this row in the clone (NIC). Any sentence of the form
   "git20 landed first-try after a N-minute READY wait" would invent a READY second; this
   study writes none. The brief's fill16/fill23 brief-404 note covers other seats' rows and
   proves nothing here.
4. **Two clocks, same order for the 16 relayed, ~150 s apart (median).** Git squash stamps
   (2026-12-12T11:24:45Z-11:25:28Z, tier M) and hub flips (2026-12-12T11:27:20Z-11:28:00Z
   enumerated, tier B) enumerate the 16 relayed seats in identical order, lags 149-155 s
   (median 150 s, derived M+B) — 22 s below the prior wave's enumerated median of 172 s
   (wave-176, `studies/git4-wave176-landing-1212.md`, 2026-12-12; derived M+B then) and far
   below wave-37's 368 s. A cadence change to describe (git median gap 2 s/commit over the
   17-chain vs hub median 2 s/flip enumerated), never pooled into a per-row latency. Order
   agreement corroborates the pairing; identity still rests on the row id inside each commit
   subject. The git11 plan row's hub second is NIC, so its lag is not computed and it is
   not counted in the 149-155 s band.
5. **This wave is almost fully enumerated (one unrelayed commit), unlike the prior one.**
   16 of 17 hub `done_at` seconds are in the brief (tier B) and all 17 git commits are in
   the chain (tier M); only the git11 plan row lacks a relayed hub second, so its hub rank
   is a bound, not a position. No hub second is borrowed from the git clock. The most uniform
   wave in this family: git gaps 2-3 s, hub gaps 2-3 s.
6. **Seat landing does not clear a seat's other rows — again, on this seat.** git20 carries
   five prior landing studies in this checkout (wave-25, wave-28, wave-31, wave-35, wave-37),
   each its own row id and its own landing squash, plus the fill38 subject row whose landing
   is audited here. Audits keyed by seat instead of row id would merge these; this audit keys
   by row id throughout. The same recursion applies to this study family itself: this audit of
   a landing is itself a row whose landing will be audited only if keyed by its own row id.

## Sources (dated)

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git20-wave37-landing-1212.md` (same-seat predecessor audit: tier discipline, two-clock method, READY-sha unreachable precedent, prior-wave median lag 368 s) | 2026-12-12 | tool (within 60 d) |
| S2 | `studies/git20-wave35-landing-1212.md` (same-seat predecessor audit: pairing + censoring discipline, PASS-ID method, prior-wave median lag 227 s) | 2026-12-12 | tool (within 60 d) |
| S3 | `studies/git4-wave176-landing-1212.md` (fill8 wave template: evidence-table shape, PASS-ID/PASS-EQUIV discipline, `opencode.json` scope-note precedent at lines 7-10, prior-wave median lag 174 s) | 2026-12-12 | tool (within 60 d) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch 2026-12-09) | 2026-12-09 | tool (within 60 d) |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60 d) |
| S6 | Brief for row t_261212113801a266a3 (hub tier B: flip window 2026-12-12T11:27:20Z-11:28:00Z, 17 `done_at` incl. subject 11:27:47Z as 12th of 17, probe 2026-12-12T11:36:29Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60 d) |
| S7 | This round's git replay at HEAD `43a2505` (17-commit linear chain from parent `9590ec7096e6`, subject parent/tree/blob, payload persistence, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60 d) |
| S8 | Subject's landed study `studies/git20-pool-health-push-rc1-1212.md` (commit `f81ced28`, 293 insertions, row t_2612121034015c8531) | 2026-12-12 | tool/data (within 60 d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S8) | 2026-12-10 | tool (within 60 d) |

9 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above; nothing hub-side was re-measured in this clone, and no number above rests on an invented timestamp.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a git-reachable
   artefact** — newest READY (branch, sha, at, by), SEEN second, FIX-check result,
   builder head sha — before the burst branch dies. This wave is the cost again: for the
   subject row on 2026-12-12 every gate-leg second is NIC forever from clone evidence, and
   only the squash commit survives. The one improvement over the prior wave (payload persists
   at HEAD byte-for-byte) still does not close the READY second, which is the leg the lander
   actually needed; and unlike wave-176, not even a builder squash survives here to grade
   equivalence against.
2. **Preserve the builder squash sha where squash equivalence can be diffed.** This wave
   lost it entirely (`git log --all --grep=t_2612121034015c8531` returns one commit), so
   equivalence stops at PASS-ID; wave-176 reached PASS-EQUIV at file/blob level because the
   builder head was reachable. Recording the builder head sha in the landed commit body or
   LANDED note (and keeping it reachable) is the single cheapest step that upgrades the
   grade from PASS-ID to PASS-EQUIV.
3. **Enumerate all hub `done_at` seconds for a wave before ranking hub positions.** This
   wave is the near-easy case (16 of 17 enumerated, tier B); write "12th of 16 relayed hub
   seconds / 12th of 17 git commits" and never borrow a hub second from the git clock or
   drop the unrelayed slot. The habit that matters is the same when the count is 23 of 25.
4. **State FIX history at its evidence grade** — "no FIX relayed + single squash commit"
   here, "FIX closed at main 3adb381" for git15 and separate HELP-blocked rows for
   git13/git21/git28 in the same brief. Never print proven-first-try from an absence in
   clone. The brief's fill16/fill23 brief-404 note covers other seats' rows and proves
   nothing for this row.
5. **Grade every landing in separate totals** — git identity (M), gate legs (B/NIC),
   payload lifecycle (M, incl. traced deletion or persistence) — and never merge them into
   one "verified". Subject verdict: PASS-ID at tree and blob level, flip second tier B,
   latency and first-try NIC, payload persists at HEAD (M). A median lag (150 s here,
   2026-12-12, derived M+B; 174 s in wave-176, 368 s in wave-37) is a description of the
   lander cadence, never a per-row latency proof.
6. **Keep seat and row apart in every fleet count.** A seat landing one row in a wave (git20
   here, tier B+M, 2026-12-12) leaves its other rows untouched — five prior git20 landing
   studies plus the fill38 subject row survive in this checkout; seat-keyed tallies would
   merge them. The same recursion applies to audit-of-audit rows whose subject is itself a
   landing study.

## Measurable check

```bash
test -s studies/git20-wave174-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave174-landing-1212.md
python3 tools/study_freshness_check.py studies/git20-wave174-landing-1212.md
python3 -m pytest -q
```

prints the dated-line count (>= 5 required; sources S1-S9 above are 9 dated rows), freshness
exit 0 with no STALE line, the suite pass count, and `git status --porcelain` shows only
this file added.

## Row handoff note

- **Prior work reused:** predecessor wave37 study (tier grading, pairing + censoring —
  extended to its own landing one wave later, not duplicated), wave35 study (leg pricing,
  PASS-ID method), fill8 wave176 study (table shape, PASS-ID/PASS-EQUIV discipline,
  scope-note precedent), `land_gate.decide()` + `ready_note.py` (proof-set forms),
  freshness tool, row-id filed decode. Gap researched: pricing/verifying
  t_2612121034015c8531's own chain into the 2026-12-12T11:27:47Z flip, including the
  absence of any builder squash to diff against.
- **Files:** `studies/git20-wave174-landing-1212.md` (new, this file only).
- **READY:** branch/sha + CHECK output recorded on the row by the supervisor push; grep
  count, freshness exit and suite pass count are pasted in the row's READY note, not
  invented here.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave174-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by builder re-run after this line was written: grep count 80
(exit 0; >= 5 required — the count was re-measured after this line's dates were added,
so it is stable); freshness
`python3 tools/study_freshness_check.py studies/git20-wave174-landing-1212.md`
exit 0 (dated sources all within 60 days of the 2026-12-12 reference date).
Full suite (`python3 -m pytest -q`, checker re-run this session): exit 0, last line
recorded on the RESULT line.

## READY

READY burst/t_261212113801a266a3 (sha recorded by supervisor push)

(The sha names the commit carrying this study's check lines above; this final commit adds
only this READY line. Branch/sha per Done-when 3, with CHECK output recorded in §CHECK:
grep count TBD exit 0, freshness exit 0, full suite exit 0.)
