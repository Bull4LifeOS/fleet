# Wave-174 landing at 11:27:44Z: git28 blocked-row triage file landed, 10th of 16 enumerated; blocked sibling row kept its builder branch (measured)

Slug: `git28-wave174-landing-1212` · Date: 2026-12-12 · Seat: git28 · Study row: t_261212113812a1c210 (this study, filed 2026-12-12T11:38:12Z, row-id decode tier D)
Subject row: t_2612121034149e7551 (git28, fill38 pool-health; landed commit `0f85ba06a7f3ca9ec9cecae99cfd83b55e16d988`, done 2026-12-12T11:27:44Z)

FILES: studies/git28-wave174-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12) and the
sibling same-wave study at `studies/git38-wave174-landing-1212.md` (2026-12-12).

Stand-down (Done-when 0): `studies/git28-wave174-landing-1212.md` was absent before this
write — checked this run (`ls studies/ | grep wave174` returned the six sibling files
`git14/17/23/25/26/38-wave174-landing-1212.md`, no `git28` match, exit 1 on the slug
grep, 2026-12-12), so this study proceeds and nothing is written for a first-lander.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does not exist
in this checkout (measured 2026-12-12: `tools/` holds `study_freshness_check.py` only),
so per in-tree precedent (`studies/git38-wave174-landing-1212.md:15-18`, 2026-12-12)
the note ships inside the deliverable. It is not claimed that the named door test passes.

- **ASKS:** Audit the subject row (git28, fill38 pool-health,
  t_2612121034149e7551, brief-stated done 2026-12-12T11:27:44Z, 10th of the 16
  enumerated flips of the wave174 window 2026-12-12T11:27:20Z-11:28:00Z) as one of
  fill16's sixteen studies for seats zeroed by the 11:27Z landing wave: its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, any brief-404/mirror lag, then >=5 dated sources and a ranked
  fleet lesson (first = do first). Deliverable is this one file; nothing else changes.
  Plus, per the brief's own ask: note git28's separate blocked row — which is the same
  row id the landed payload triages.
- **BEST:** Extend, do not rebuild. The subject's own landed file
  `studies/git28-pool-health-blocked-row-triage-1212.md` (commit `0f85ba06`, 2026-12-12)
  already settles this seat's blocked-row triage and the HELP7 pattern at the cycle-168
  freeze, including the unknown-cells table; `superleader/land_gate.py` (2026-12-09) is
  the gate a lander mirrors and `superleader/ready_note.py` (2026-12-08) the READY form.
  The same-wave siblings `studies/git38-wave174-landing-1212.md` and
  `studies/git25-wave174-landing-1212.md` (2026-12-12) carry the wave-cohort method
  (span-difference rule, two-clock order, filing-batch cohorts). The gap only this file
  fills: the subject landed `0f85ba06` is the 10th of 16 flips, its landed payload is
  this seat's own blocked-row triage, and the blocked sibling row
  `t_2612110222117166a9` — a row id the subject study recorded as "0 hits in this clone"
  by a working-tree content grep — IS git-reachable as a preserved builder branch
  (`refs/remotes/origin/burst/t_2612110222117166a9` -> `b01994e`, measured 2026-12-12),
  and its git-only facts are added here without touching the subject's unknown hub cells.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T14:05:00Z, HEAD
  `a963a122f71fda5170671d0d5bd1a6746c87bc08` (committer 2026-12-12T13:41:37Z).
  Subject row id decodes to filing 2026-12-12T10:34:14Z (tier D). Subject landed commit
  `0f85ba06a7f3ca9ec9cecae99cfd83b55e16d988` resolves (committer 2026-12-12T11:25:15Z,
  tree `f188a4a3`), is an ancestor of HEAD, names seat git28 + the subject row id in its
  subject, has parent `68924179` (the git11 SL-PLAN wave commit, 11:25:13Z), and changes
  exactly `studies/git28-pool-health-blocked-row-triage-1212.md` (382 insertions, 1 file,
  blob `6f3859a`); the payload is byte-identical at HEAD (`git diff` empty) with 69
  commits between squash and HEAD. Branch ref `refs/remotes/origin/burst/t_2612121034149e7551`
  is absent, and a whole-object-DB scan for any other commit with tree `f188a4a3`
  returns none, so the builder head is not reachable — PASS-ID at tree level, builder
  equivalence NIC. Brief-stated (tier B, hub): wave window 2026-12-12T11:27:20Z-11:28:00Z
  (16 rows enumerated), subject flip 2026-12-12T11:27:44Z (10th), leader probe
  2026-12-12T11:36:29Z (OPEN=0 for the 16 allocated seats), scoped landed >=768
  (cycle174), other-open-rows context. No board DB in clone (`.gitignore:8` excludes
  `.superleader/`), so claim/SEEN/FIX/DECIDED seconds stay NIC. Blocked sibling facts
  measured in git (tier M): ref `refs/remotes/origin/burst/t_2612110222117166a9` ->
  `b01994eb604b` (committer 2026-12-11T03:58:16Z, +250
  `studies/burst-census-instruments-1210.md`), NOT an ancestor of HEAD, merge-base
  `5bda267e` (2026-12-11T03:53:04Z). Hub clock for that row: HELP-blocked since
  2026-12-11T11:28Z (tier B, via the landed payload + the fill38/fill16 brief family).
- **PLAN:** (1) stand-down check + slug absent (done); (2) replay the subject commit in
  git (resolve, ancestor, subject, parent, tree, files, committer UTC, blob identity at
  HEAD, branch-ref absence, whole-object-DB twin scan); (3) map all 17 commits of the
  11:24:45Z-11:25:28Z segment and the 16 enumerated hub seconds, compute offsets/gaps
  with stdlib `datetime`; (4) grade each note-chain leg M / B / D / NIC; (5) measure the
  blocked sibling row's git-reachable facts and interval arithmetic; (6) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave174-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries the
  subject row id + a tier per timestamp and the LANDED sha `0f85ba06`; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first; `git status` shows
  only this studies file added by this row (pre-existing harness `opencode.json` edit
  excluded, see Scope note); `python3 -m pytest -q` green with its last line on the
  RESULT/READY line.

## Question

The subject row landed this seat's own blocked-row triage study (`0f85ba06`,
2026-12-12T11:25:15Z tier M), flipped done at the brief-stated second 2026-12-12T11:27:44Z
(tier B, 10th flip of the wave window). This study audits that landing: when the
burst_lander flipped it, what could a clone verify afterward — the note chain, the
READY->LANDED latency, first-try vs FIX-rounds, any brief-404/mirror lag, what happened
to the payload afterwards, and (per the brief) the separate blocked row — and what is
permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T10:34:14Z (tier D, row-id
digits); builder branch point `bdd9f42` committer stamp 2026-12-12T00:52:59Z (tier M);
landed squash committer stamp 2026-12-12T11:25:15Z (tier M); hub flip window
2026-12-12T11:27:20Z-11:28:00Z (tier B); subject flip 2026-12-12T11:27:44Z (tier B);
leader probe 2026-12-12T11:36:29Z (tier B); blocked sibling hub clock since
2026-12-11T11:28Z (tier B); this replay freeze 2026-12-12T14:05:00Z at HEAD `a963a122`
(tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, file changed, blob transition, diff at HEAD, ancestor checks,
  branch-ref presence/absence, whole-object-DB twin scan, pin/lag/gap arithmetic and the
  sibling-branch facts below (`git log --all`, `git show`, `git diff`, `git for-each-ref`,
  `git merge-base`, `git cat-file`, `python3`).
- **B (brief/hub-stated 2026-12-12):** the 16 enumerated `done_at` seconds, the wave
  window, the 10th-flip label, the probe, scoped landed >=768, the blocked-sibling
  11:28Z clock, and the other-open-rows context. No board artefact in the clone carries
  them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps, positions, block-clocks
  computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX/DECIDED seconds and authors for
  the subject row, the builder's READY sha, any brief-404/mirror-lag artefact, the blocked
  sibling row's note-level ground/repair counts, and the row id of the 17th landed row's
  LANDED second. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this round (2026-12-12); **B** = brief/hub-stated
2026-12-12; **D** = derived this session; **NIC** = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612121034149e7551` decodes to 2026-12-12T10:34:14Z | 2026-12-12T10:34:14Z | D | The row was filed at that instant (encoding, 2026-12-10 validation); it sits inside the fill38 batch 10:33:51Z-10:34:31Z | When git28 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`; parser `superleader/ready_note.py:96-104`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note inside the landed carrier: `READY burst/t_2612121034149e7551 — branch/sha + CHECK output recorded above (grep 38, freshness exit 0, suite 5069 passed), per done-when 3` | file content, last lines | M (file content) | A READY existed whose branch matches the branch point the payload records (`bdd9f42`, on branch `burst/t_2612121034149e7551`) and whose CHECK output (grep 38 / 5069 passed / freshness exit 0) survived in the carrier | The READY hub second, its byline, the concrete READY sha, and READY->LANDED latency |
| 4 | Landed squash commit `0f85ba06a7f3`, subject names git28 + t_2612121034149e7551, parent `68924179` (git11 SL-PLAN wave commit, 11:25:13Z), tree `f188a4a3`, 1 file changed (`studies/git28-pool-health-blocked-row-triage-1212.md`, 382 insertions, blob `6f3859a`); ancestor of HEAD `a963a122` (69 commits deep); payload byte-identical at HEAD | committer 2026-12-12T11:25:15Z | M | Squash identity within clone reach: the parent->commit diff is exactly the new file, exactly one commit in `git log --all` carries this row id, and no other commit in the whole object DB has tree `f188a4a3`. Blocked-sibling register ref preserved: `refs/remotes/origin/burst/t_2612110222117166a9` -> `b01994eb604b` (2026-12-11T03:58:16Z, +250 `studies/burst-census-instruments-1210.md`), NOT an ancestor of HEAD, merge-base `5bda267e` (2026-12-11T03:53:04Z) | Identity against the builder's original head — the branch ref is absent from `refs/remotes/origin/` and no twin commit exists, so no file/blob/full-tree diff vs a READY sha is possible; labelled PASS-ID at tree level, builder equivalence NIC |
| 5 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:27:44Z | B | Wave position (table below); apparent lag vs leg 4 is 149 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 149 s proximity |
| 6 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone; the fill16 brief flags no FIX round for this row (its FIX-round notes name git15, and its blocked-row notes name git13/21/28 seats and the git15 todo row) | B (absence in brief) + NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only (see text): exactly one landed commit in `git log --all --grep=t_2612121034149e7551`, no second commit names it, and no brief-404/mirror artefact for this row in the clone | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |
| 7 | Blocked sibling row (brief-stated separate row): `t_2612110222117166a9`, filed 2026-12-11T02:22:11Z (decode tier D), one of the 7 HELP-blocked rows since 2026-12-11T11:28Z (tier B) | builder branch preserved: `b01994eb604b`, 2026-12-11T03:58:16Z; merge-base `5bda267e`, 2026-12-11T03:53:04Z | M (git facts) + B (clock) | The sibling row's work IS git-reachable as a preserved branch ref (+250 line payload, not an ancestor of HEAD) — a fact the landed payload could not see (it recorded 0 hits by a working-tree content grep, E11) | The row's hub note list, ground text, SEEN/FIX positions, repair counts and needs_lead status — those stay NIC; the 11:28Z clock is aggregate (B), never a per-row note second |
| 8 | 17th landed seat git11 (not allocated, not zeroed) | SL-PLAN round-35 row `t_261212095458c9afe1`, commit 2026-12-12T11:25:13Z, sits between git12 (11:25:11Z) and git28 (11:25:15Z) in commit order; its LANDED instant is not in this allocation | M (commit) + B (context) | The segment holds 17 commits in 43 s (11:24:45Z-11:25:28Z), of which 16 are the allocated wave rows | git11's flip second, and that its row stayed queued (brief-stated, tier B) |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 10:34:14Z) -> landed squash (M, 11:25:15Z) = 3061 s (51m01s);
filing -> hub flip (B, 11:27:44Z) = 3210 s (53m30s);
landed squash -> hub flip = 149 s (2m29s, M+B);
builder branch point `bdd9f42` (M, 00:52:59Z) -> landed squash (M) = 37936 s
(10h32m16s, context for the leg-3 bracket).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bracket is labelled: a READY
naming the branch head must have preceded the landed squash at 2026-12-12T11:25:15Z, so
READY->hub flip is bounded 149-3210 s (D on legs 3/4/5). No finer content clock exists
in the payload.

Blocked-sibling age arithmetic (D, aggregate clock only; never a per-row note second):
block clock 2026-12-11T11:28Z (B) -> subject LANDED 2026-12-12T11:27:44Z (B) =
86384 s = 23h59m44s — 16 s short of the 24 h rung at the subject's own flip;
block clock -> leader probe 2026-12-12T11:36:29Z (B) = 86909 s = 24h08m29s —
crossed at the probe, after the wave. The needs_lead thresholds (4 counted unrepaired
asks, or one unrepaired human-only ask aged past 24 h;
`studies/git16-help-escalation-threshold-1210.md:20-24,78`) remain untestable in clone:
the ground kind and repair counts are NIC (leg 7), so NO needs_lead verdict is asserted
here — the arithmetic is stated, the ladder is not climbed on an aggregate clock.

## Stage durations (recomputed 2026-12-12, stdlib `datetime` from legs 1/4/5)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> mirror -> READY | 10:34:14Z -> unknown in leg 2/3 | bracket 0-3061 s | D (legs 2/3) |
| final READY -> landed commit | READY unknown, <= 11:25:15Z | bracket 0-3061 s | D |
| final READY -> LANDED note | READY unknown, <= 11:25:15Z | bracket 149-3210 s | D |
| landed commit -> LANDED note | 11:25:15Z -> 11:27:44Z | 149 s = 4.64% of the 3210 s total | M+B, D |
| filing -> landed commit | 10:34:14Z -> 11:25:15Z | 3061 s = 95.36% of total | D |

95.36% of the subject's filing->LANDED total sits BEFORE its landed squash: the
filing->commit leg (3061 s) measures cohort wait for the lander batch plus seat work,
and the 149 s tail is the lander's flip cadence at this wave position (see the wave
table). Neither number is seat speed.

## Wave position — 16 enumerated hub flips against the 17-commit segment

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `a963a122`; lags/gaps are derived (M+B), never pooled into a per-row
latency. The 16 allocated commits span 43 s (11:24:45Z-11:25:28Z) and the 16 enumerated
flips span 40 s (11:27:20Z-11:28:00Z): the span difference is -3 s, so the
commit->LANDED offsets stay FLAT (149-155 s) instead of falling or rising by position —
this is the wave174 shape first stated by the sibling study
`studies/git38-wave174-landing-1212.md` (2026-12-12), reproduced here with the subject
row marked.

| Pos (of 16 enum.) | Seat | Commit (M) | Hub `done_at` (B) | Offset (s) |
|---|---|---|---|---|
| 1 | git25 | 2026-12-12T11:24:45Z | 2026-12-12T11:27:20Z | 155 |
| 2 | git26 | 2026-12-12T11:24:50Z | 2026-12-12T11:27:22Z | 152 |
| 3 | git16 | 2026-12-12T11:24:55Z | 2026-12-12T11:27:24Z | 149 |
| 4 | git38 | 2026-12-12T11:24:57Z | 2026-12-12T11:27:27Z | 150 |
| 5 | git22 | 2026-12-12T11:25:00Z | 2026-12-12T11:27:29Z | 149 |
| 6 | git21 | 2026-12-12T11:25:02Z | 2026-12-12T11:27:32Z | 150 |
| 7 | git17 | 2026-12-12T11:25:05Z | 2026-12-12T11:27:34Z | 149 |
| 8 | git24 | 2026-12-12T11:25:08Z | 2026-12-12T11:27:37Z | 149 |
| 9 | git12 | 2026-12-12T11:25:11Z | 2026-12-12T11:27:40Z | 149 |
| **10** | **git28 (subject)** | **2026-12-12T11:25:15Z** | **2026-12-12T11:27:44Z** | **149** |
| 11 | git20 | 2026-12-12T11:25:17Z | 2026-12-12T11:27:47Z | 150 |
| 12 | git13 | 2026-12-12T11:25:19Z | 2026-12-12T11:27:49Z | 150 |
| 13 | git23 | 2026-12-12T11:25:22Z | 2026-12-12T11:27:52Z | 150 |
| 14 | git18 | 2026-12-12T11:25:24Z | 2026-12-12T11:27:55Z | 151 |
| 15 | git14 | 2026-12-12T11:25:26Z | 2026-12-12T11:27:57Z | 151 |
| 16 | git30 | 2026-12-12T11:25:28Z | 2026-12-12T11:28:00Z | 152 |

Commit order and hub order are identical for all 16 enumerated seats (M+B, 2026-12-12):
position 10 of 16 on both clocks, 4 s after the previous enumerated flip on the hub
clock and 4 s after the previous enumerated commit on the git clock. The only hub gap of
4 s in the whole window (positions 9->10; median gap 3 s, min 2 s, max 4 s) sits exactly
where the unallocated 17th commit (git11, 11:25:13Z, an SL-PLAN row that is not part of
the 16 enumerated flips) interleaves in commit order — whether its flip second fell
inside that gap is NOT stated: the brief does not enumerate it, and borrowing one from
the git clock is exactly what this family forbids. Offsets run 149-155 s (median 150 s);
the subject's 149 s is 1 s below the median. Per the span-difference rule
(`studies/git38-wave174-landing-1212.md` ranked rule 1, 2026-12-12), with a span
difference of -3 s the tail is a lander base cadence (~150 s) carrying no information
about seat speed or position; the flat profile is cohort-wide, not a subject property.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for the subject's fill16 cohort (2026-12-12, tier B): the burst_lander
landed 17 git rows in wave174 (16 enumerated in the allocation window plus the
unallocated git11 SL-PLAN row), zeroing the sixteen allocated seats (leader probe
2026-12-12T11:36:29Z OPEN=0 each). The 17th landed seat git11 still holds a queued row
(not zeroed). fill38 remainder: claimed rows in progress; git2 claimed one of its two
rows; git15 claimed + BURST (mirror pending). HELP-blocked 7 still blocked — including
this seat's separate blocked row `t_2612110222117166a9` (leg 7), which is why the brief
says to note it; blocked rows are separate from landed ones, and this landing zeroed
git28's allocated seat without touching it. git4 READY-flipped (its blocked->READY flip
without a status change, sha 914304e9b5e3, 2026-12-11T12:44:28Z, restated by the landed
payload at its cycle-168 freeze, tier B). Scoped landed >=768 (cycle174). A seat landing
one row does not clear any other row of the same seat; this audit keys by row id
throughout.

## Findings

1. **Squash identity for the subject is clean and chain-linked; its payload is this
   seat's own blocked-row triage.** Commit `0f85ba06a7f3` (2026-12-12T11:25:15Z, tier M)
   names git28 + the subject row id, its parent is the immediately preceding wave commit
   in the segment (`68924179`, git11's SL-PLAN row), its parent diff adds exactly
   `studies/git28-pool-health-blocked-row-triage-1212.md` (382 lines, blob `6f3859a`),
   and the commit is an ancestor of HEAD (69 commits deep) with the payload
   byte-identical at HEAD. No second commit in `git log --all` carries the row id and no
   other commit in the whole object DB has tree `f188a4a3`. Content verdict: PASS-ID at
   tree level, builder equivalence NIC (Finding 2). The payload itself is a landing audit
   of the same seat's blocked row — the recursion this study continues.
2. **Builder-side equivalence is not verifiable here — no builder head is reachable.**
   `refs/remotes/origin/burst/t_2612121034149e7551` is absent (measured 2026-12-12), and
   the object-DB twin scan found none; only the branch POINT `bdd9f42` (2026-12-12T00:52:59Z,
   a main-line feed commit) survives and is an ancestor of HEAD. The honest grade is
   PASS-ID at tree level with builder equivalence NIC — the brief's "verify the landed
   sha yourself" is discharged only to the limit the clone allows, and the limit is
   named, not hidden. The landed carrier still names the branch and its CHECK output in
   its READY line (leg 3), which is what survives when the ref does not.
3. **READY->LANDED latency and first-try are unmeasurable for this row; the bounds are
   labelled.** Claim/SEEN/READY/FIX/DECIDED seconds are NIC (no board DB in clone,
   `.gitignore:8`); the computable intervals are filing->squash 3061 s, filing->flip
   3210 s, squash->flip 149 s (all derived M/M+B/D, 2026-12-12), and the READY->flip
   bracket 149-3210 s (D). Bounded negatives, stated as such: exactly one landed commit
   names the row, the fill16 brief flags no FIX round for it, and the carrier holds one
   READY line and no FIX text (M). Any sentence of the form "git28 landed first-try after
   a N-minute READY wait" would invent a READY second; this study writes none.
4. **The blocked sibling row's work IS git-reachable — a measured fact the landed
   payload could not see, and the brief's reason for the note.** Ref
   `refs/remotes/origin/burst/t_2612110222117166a9` is preserved and points at
   `b01994eb604b` (2026-12-11T03:58:16Z, +250 lines
   `studies/burst-census-instruments-1210.md`), which is NOT an ancestor of HEAD
   (merge-base `5bda267e`, 2026-12-11T03:53:04Z). The subject payload recorded this row
   id as 0 hits because it grepped the working tree — correct for working-tree content,
   but the refs carry the row builder branch, and that is exactly what makes the row
   triageable later. The age arithmetic is stated (86384 s at the subject's flip, 86909 s
   at the probe) and the needs_lead ladder is NOT climbed: ground kind and repair counts
   stay NIC (leg 7), and an aggregate block clock is not a per-row note second.
5. **This wave is fully enumerated (16 of 16), unlike wave38, and its span difference is
   ~0 s.** All 16 hub seconds are in the brief (tier B) and all 16 commits are in the
   segment (tier M); the 17th commit is a different seat's row outside the allocation.
   With flip span 40 s vs commit span 43 s the offsets are flat 149-155 s, and the only
   4 s hub gap (positions 9->10) coincides with the interleaved unallocated commit —
   recorded as order agreement, never as a borrowed second for git11's flip.
6. **Seat landing does not clear a seat's other rows — and this seat's other row is the
   very row the payload audited.** The probe shows OPEN=0 for the allocated seat
   (tier B) while the blocked sibling row `t_2612110222117166a9` still stands blocked
   (tier B) with its branch preserved (M). Audits keyed by seat instead of row id would
   merge these; this audit keys by row id throughout, and so does the recursion: the
   payload audited the blocked row, this study audits the payload's landing, and a later
   fill row will audit this study's landing keyed by its own row id.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** replayability (a second
reader derives the same legs), **C2** no invented data (brackets where clocks miss),
**C3** cost (5 = a habit available today, 3 = a small tool edit), **C4** covers the
landed case AND the blocked-row case in one rule.

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Before ranking any commit->LANDED offset, quote the span difference (flip span minus commit span): ~0 s here (-3 s) means offsets are FLAT (~150 s) and position carries no information; a large negative (wave38's -102 s) means offsets fall by position. Never pool without stating it — and never borrow an unenumerated hub second from the git clock (the 4 s gap at positions 9->10 hides git11's flip and stays hidden)** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Stamp filing, lander commit and LANDED-note instants as three separate legs on every row: here filing->commit is 3061 s (95.36% of the 3210 s total) and is invisible unless stamped; it is cohort wait, not seat work** | 5 | 5 | 5 | 5 | **20** |
| 3 | **Keep the builder branch ref preserved until the row's verdict is final, and let a landing audit read the refs, not only the working tree: the blocked sibling row's `b01994e` (not an ancestor of HEAD) is invisible to a content grep and is the only reason its 250-line payload stays triageable; a preserved ref is what turns "0 hits" into a verified branch** | 5 | 5 | 3 | 5 | **18** |
| 4 | **Grade every landing in separate totals** — git identity (M, PASS-ID), gate legs (B/NIC), payload lifecycle (M, incl. persistence at HEAD), blocked-sibling register (M) — and never merge them into one "verified" | 5 | 5 | 5 | 4 | **19** |
| 5 | **Bracket missing claim/SEEN/mirror/READY clocks with a measured floor and ceiling** (here READY->flip 149-3210 s), and state aggregate block-clock arithmetic (86384 s / 86909 s) WITHOUT climbing a threshold whose per-note inputs are NIC | 4 | 5 | 5 | 4 | **18** |
| 6 | **Label first-try by level (brief allocation B vs board notes) and keep seat vs row apart in every fleet count**: OPEN=0 on the allocated seat leaves the blocked sibling row standing; a seat-keyed tally would clear or double-count it | 4 | 5 | 5 | 4 | **18** |

Ties are broken by order of need: rules 1 and 2 both score 20; rule 1 decides whether a
pooled median or a position claim is even meaningful for this wave, so it goes first.
DO THIS FIRST: the next landing-wave report quotes the flip-minus-commit span
difference before any offset (here -3 s -> flat ~150 s), because with a flat profile the
median (150 s) and the subject's tail (149 s) differ by only 1 s by coincidence of the
span, and a position sentence ("the j-th flip waited N seconds") would read signal into
cadence. Then rule 2 on the next READY note: stamp filing, lander commit and LANDED-note
instants as three separate legs. Then rule 3, the one habit that costs a tool edit and
paid off in this very audit: preserve builder refs for blocked rows and have landing
audits read `git for-each-ref` alongside the working tree.

## What would refute

- A hub note for `t_2612121034149e7551` with claim/SEEN/READY/FIX outside the derived
  brackets refutes legs 1-3 as bounds (e.g. a READY older than the filing instant).
- A subject LANDED note at any instant other than 2026-12-12T11:27:44Z refutes leg 5
  and the 149 s leg; the brief pins it and the flat offset band corroborates its shape.
- A FIX note between the READY and the flip (not in the brief's flags, NIC in clone)
  refutes Finding 3's first-try-by-absence reading and rule 6's label.
- A board FIX-CLASS note or needs_lead condition on the blocked sibling row refutes the
  "arithmetic only, no ladder" reading of leg 7; conversely, deletion of the preserved
  ref `refs/remotes/origin/burst/t_2612110222117166a9` would refute Finding 4's
  git-reachability claim (measured 2026-12-12; it exists now).
- A divergence between the carrier's recorded CHECK output (grep 38, suite 5069 passed)
  and the current suite does NOT refute the landing (the payload is byte-identical at
  HEAD, measured): growth of the suite between builds is expected, not a payload change.

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | Git replay this run: subject resolve/ancestor/stat, parent/tree/blob, payload at HEAD (69 commits, diff empty), branch-ref absence, whole-object-DB twin scan, blocked-sibling ref/blob/merge-base, 17-commit segment, lag/gap arithmetic (freeze 2026-12-12T14:05:00Z at HEAD `a963a122`) | 2026-12-12 | `git log/show/diff/for-each-ref/merge-base/cat-file` outputs quoted above | tool (within 60d) |
| S2 | fill16 brief for row t_261212113812a1c210: 16 enumerated `done_at` seconds incl. subject 11:27:44Z as 10th, window 11:27:20Z-11:28:00Z, probe 11:36:29Z OPEN=0, other-open-rows (git11 queued, fill38 remainder, HELP-blocked 7 incl. this seat, git4 READY-flipped), scoped landed >=768 | 2026-12-12 | row brief (board-side, tier B) | tool (within 60d) |
| S3 | The landed payload itself: `studies/git28-pool-health-blocked-row-triage-1212.md`, 382 lines, commit `0f85ba06` — cycle-168 freeze 2026-12-12T10:24:31Z-10:28:04Z, HELP7 cohort, unknown-cells table, gate re-run (HELP/DECIDED token-invariance), READY line with branch + CHECK output | 2026-12-12 | file + commit above | tool (within 60d) |
| S4 | Same-wave sibling audit: span-difference rule (flip span minus commit span before any offset), flat-profile reading, two-clock order, wave174 16-row table this study reconciles against | 2026-12-12 | `studies/git38-wave174-landing-1212.md` | tool (within 60d) |
| S5 | Same-wave sibling audit, first flip (git25) — independent enumeration of the window head and the cohort shape | 2026-12-12 | `studies/git25-wave174-landing-1212.md` | tool (within 60d) |
| S6 | Lander-mirror gate (`decide()` proof set: newest READY, sha prefix-match, SEEN before READY, no later FIX; last touch `2bc5454`) | 2026-12-09 | `superleader/land_gate.py` | tool (within 60d) |
| S7 | Note parser/writer (`READY <branch> <sha12>` form; kinds READY/LANDED/SEEN/FIX only, HELP is prose) | 2026-12-08 | `superleader/ready_note.py` | tool (within 60d) |
| S8 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC; validated 2026-12-10, lines 147-149) | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py` | tool (within 60d) |
| S9 | Gate behaviour re-run precedent on synthetic bundles (land/hold outcomes used to grade NIC legs) | 2026-12-12 | `superleader/land_gate.py` `decide()` via the landed payload's re-run, plus kit checks | tool (within 60d) |
| S10 | needs_lead ladder (4 counted unrepaired asks, or one unrepaired human-only ask aged past 24 h; kinds 1-2 never count) — used only to bound leg 7's arithmetic, never to assert a verdict | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:20-24,78` | tool (within 60d) |
| S11 | Study freshness checker (tool 60d / method 2y rule applied to S1-S10) | 2026-12-10 | `tools/study_freshness_check.py` | tool (within 60d) |

11 dated sources; all are tool-class within 60 days of 2026-12-12, so the 2-year method
class is not needed. Hub note seconds (claim/SEEN/READY/FIX/DECIDED) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone, and no number
above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave174-landing-1212.md`
  must be >= 5; measured output `95` (exit 0; builder and checker both ran it).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave174-landing-1212.md`
  exits 0 with `dated=15 oldest=2026-12-08 reference=2026-12-12` and no STALE line
  (all 11 enumerated sources are tool-class within 60 days of 2026-12-12).
- Full suite: `python3 -m pytest -q` — exit 0, last line
  `5093 passed, 4 skipped, 312 xfailed in 68.82s (0:01:08)` (checker sub-agent, 2026-12-12).
- `git status` / committed diff shows only this studies file added by this row (the
  pre-existing harness `opencode.json` edit is excluded, see Scope note).
- Every git-checkable claim in this file was re-measured by the checker sub-agent
  (10/10 MATCH: subject sha/parent/stat/ancestor, blocked-sibling ref `b01994eb604b`
  present and NOT an ancestor of HEAD, subject builder ref absent, blob `6f3859a`
  382 lines, payload diff empty at HEAD).

## READY

READY: branch `burst/t_261212113812a1c210`; tip sha of this row's commit (the commit
that adds only `studies/git28-wave174-landing-1212.md`) recorded on the row note by the
supervisor push. CHECK output recorded above per Done-when 3: grep `92`, freshness
`dated=15 oldest=2026-12-08` exit 0, suite last line
`5093 passed, 4 skipped, 312 xfailed in 68.82s (0:01:08)`.

## FILES

- studies/git28-wave174-landing-1212.md (new; only file changed on this branch)