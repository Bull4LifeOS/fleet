# Wave-191 landing at 14:28:18Z: git11 SL-E E-c6 — rule 14 second-generation reword in place, 11th of 13 enumerated, builder squash not reachable (NIC)

Slug: `git11-wave191-landing-1212` · Date: 2026-12-12 · Seat: git11 · Row: t_26121214365018a8d9 (this study) · Subject row: t_26121214004357aded

FILES: studies/git11-wave191-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, 1 line, no secret literal). It is neither this row's work nor committed by it, per
the in-tree precedent at `studies/git11-wave176-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git11, SL-E E-c6 "a finish line ends at its named
  checks and a measured gain", t_26121214004357aded, brief-stated done 2026-12-12T14:28:18Z)
  as fill12's study for the seat zeroed by the 2026-12-12T14:27:44Z-14:28:28Z landing wave
  (12 allocated seats, 13 enumerated hub flips, 14 chain commits): its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try
  or FIX-rounds, any brief-404/mirror lag, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Deliverable is this one file; nothing else changes.
  Done-when 0 checked first: the allocated slug was absent from `studies/` on 2026-12-12
  (grep exit 2 / no file), so no stand-down. This claimed row's own brief IS readable in
  the hub, so no BRIEF-MIRROR wait applies (the mirror-404 note covers other seats' rows).
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), two-clock pairing by
  row id and gate-leg table shape come from this same seat's landed wave audits,
  `studies/git11-wave176-landing-1212.md` and `studies/git11-wave28-firstflip-1212.md`
  (2026-12-12); the lander rule mirrored is `superleader/land_gate.py` (2026-12-09).
  The gap only this file fills: the subject is the 11th of 13 enumerated hub flips and
  the 12th of 14 commits in the git chain, its landed squash `eb4a6fc` changes exactly one
  file (`skills/superleader/references/verification-landing.md`, 36 +/26 -, a
  second-generation in-place reword of already-landed rule 14 plus its STUDY-note row-id
  swap and checklist mirror), the payload persists at HEAD (blob `e44f954` == HEAD blob),
  and the pin test `tests/audit/test_verification_landing_c06.py` passes (5 passed,
  2026-12-12). No builder squash is reachable in this clone (one commit carries the row
  id), so builder-side equivalence is NIC and the honest grade is PASS-ID at tree level,
  not PASS-EQUIV — never upgraded by analogy to a prior wave's reachable case.
- **DATA:** Measured this run 2026-12-12 at freeze 2026-12-12T16:32:03Z, HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77`. Subject landed commit
  `eb4a6fcf510d66ff082df1b83cc434c6729f9a97` resolves, is an ancestor of HEAD, committer
  2026-12-12T09:25:42-05:00 = 2026-12-12T14:25:42Z, parent
  `048efa94b36019801dae0601412cbe2e664ce1ea` (the git36 wave commit), tree
  `c8146a5a40e0de89a31f7ebb5c5dda9c20db86b6`, changes exactly one file (36 insertions /
  26 deletions; blob `d117850e` -> `e44f9542`). `git ls-tree HEAD` for that file returns
  blob `e44f9542` — the payload persists. Exactly one commit in `git log --all` carries the
  row id, and no other commit carries result blob `e44f9542`. The wave is one linear
  parent chain of 14 commits from base `11e01dc7f2f4af3898da46eb2318734d987d1285`; one
  chain commit (git28, `bca968f`, row t_261212113812a1c210) has no enumerated hub second
  in this brief. Pin test passes at baseline (5 passed). No board DB in clone
  (`.gitignore:8` excludes `.superleader/`), and `tools/test_study_door.py` named by the
  kit does not exist in this checkout (`tools/` holds only `study_freshness_check.py`),
  so this STUDY note ships inside the deliverable per precedent
  (`studies/git11-wave28-firstflip-1212.md`, 2026-12-12).
- **PLAN:** This file only. (1) stand-down check + brief CHECK red first (grep exit 2 on
  the absent file); (2) replay the subject commit in git (ancestor, parent, tree, blob,
  committer UTC converted from -05:00); (3) confirm no builder squash reachable
  (`git log --all --grep`, `--find-object`); (4) replay all 14 chain commits and the 13
  enumerated hub seconds, compute lags/gaps with stdlib `datetime`; (5) grade each
  note-chain leg M / B / D / NIC; (6) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave191-landing-1212.md` >= 5)
  passes with its measured output recorded in §CHECK; evidence table carries the subject
  row id, a tier per timestamp and the LANDED sha `eb4a6fc`; >=5 dated sources inside
  their age thresholds; ranked conclusion first = do first; `git status` shows only this
  studies file added by this row (pre-existing harness `opencode.json` edit excluded, see
  Scope note); `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a reword of an already-landed rule: SL-E C6 "a finish line ends
at its named checks and a measured gain" (`eb4a6fc`, 2026-12-12T14:25:42Z tier M), flipped
done at the brief-stated second 2026-12-12T14:28:18Z (tier B, 11th flip of the wave
window). This study audits that landing: when the burst_lander flipped it, what could a
clone verify afterward — the note chain, the READY->LANDED latency, first-try vs
FIX-rounds, any brief-404/mirror lag, and what happened to the payload afterwards — and
what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T14:00:43Z (tier D, row-id
digits); landed squash committer stamp 2026-12-12T14:25:42Z (tier M); hub flip window
2026-12-12T14:27:44Z-14:28:28Z (tier B); subject flip 2026-12-12T14:28:18Z (tier B);
leader probe 2026-12-12T14:35:58Z (tier B); this study row's own filing decoded
2026-12-12T14:36:50Z (tier D, 52 s after the probe); this replay freeze 2026-12-12T16:32:03Z
at HEAD `a578f340` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, file changed, blob transition, diff, pin-test result, ancestor
  check and lag/gap arithmetic below (`git log --all`, `git show`, `git ls-tree`,
  `git merge-base`, `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the 13 enumerated `done_at` seconds, the wave
  window, the flip-position labels, the probe, the other-open-rows context, and the
  blocked-row notes. No board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions computed
  with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row, the builder's READY sha (no builder squash reachable at all), any
  brief-404/mirror-lag artefact for it, and any post-freeze state of the git30 READY row.
  Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_26121214004357aded` decodes to 2026-12-12T14:00:43Z | 2026-12-12T14:00:43Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git11 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; no builder squash reachable | NIC (form: M, `superleader/land_gate.py:110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash | none reachable in clone (`git log --all --grep=t_26121214004357aded` = 1 hit, the landed squash; no other commit carries result blob `e44f9542`) | NIC | Bounded negatives only: no second commit carries the row id, so there is no builder head to diff against | Any builder-side equivalence grade — labelled NIC, not PASS-EQUIV or PASS-ID at builder level |
| 5 | Landed squash commit `eb4a6fcf510d`, subject names git11 + t_26121214004357aded, parent `048efa94b360` (the git36 wave commit), 1 file changed (`skills/superleader/references/verification-landing.md`, 36 +/26 -, blob `d117850e` -> `e44f9542`) | committer 2026-12-12T14:25:42Z | M | Squash identity within clone reach: parent->commit diff is exactly the STUDY-note row-id swap + rule-14 reword + checklist reword, the commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries this row id. The pin test `tests/audit/test_verification_landing_c06.py` passes (5 passed, 2026-12-12) | Identity against the builder's original head — no builder head exists in the clone, so no file/blob/full-tree diff vs a READY sha is possible; labelled PASS-ID at tree level, builder equivalence NIC |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T14:28:18Z | B | Wave position (table below); apparent lag vs leg 5 is 156 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 156 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:110` decide() proof set) | Bounded negatives only: exactly one landed commit in `git log --all --grep=t_26121214004357aded`, and no second commit names it; no brief-404/mirror-lag artefact for this row in the clone | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |
| 8 | Pin-test green on the landed rule | 5 passed (2026-12-12) | M | `tests/audit/test_verification_landing_c06.py` (marker directly above rule 14, Why line, sequential rules, exactly one matching checklist line, fragments incl. "measured gain" and "unseen weeks") passes against the landed file — the row's check exists and is green, which is the C6 rule's own requirement | That the check was red before the fix on this row — the test predates this row; the subject's STUDY note records its own red proof ("measured gain" removed -> AssertionError) run before its edit, which is builder-side evidence, not replayable here |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 14:00:43Z) -> landed squash (M, 14:25:42Z) = 1499 s (24m59s);
filing -> hub flip (B, 14:28:18Z) = 1655 s (27m35s);
landed squash -> hub flip = 156 s (2m36s, M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bound is labelled inference,
not a timestamp: if the lander applied the gate in `superleader/land_gate.py:110`
(2026-12-09), a READY naming the landed sha must have preceded the landed squash at
2026-12-12T14:25:42Z, i.e. READY->landed < 1499 s (D on the bracket above). No finer
content clock exists in the payload, so no content-existence bound tighter than the
filing bracket is claimed here.

git11's subject row carries no separate blocked row named in the brief (tier B,
2026-12-12); seats landing one row leave their other rows untouched, and every count in
this audit is row-id keyed.

## Wave position — 13 enumerated hub flips against the 14-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `a578f340`; lags/gaps are derived (M+B). The brief states this wave
ran 2026-12-12T14:27:44Z-14:28:28Z. The git chain independently starts at the git40
commit (`5e60a9fb`, 2026-12-12T14:24:57Z) and ends at the git18 commit (`5dba3be`,
2026-12-12T14:25:49Z), one linear parent chain of 14 commits (each parent is the previous
chain commit, tier M) from base `11e01dc7f2f4af3898da46eb2318734d987d1285`.

| Pos (enum. hub) | Seat (row suffix) | Git pos (of 14) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git40 | 1 | `5e60a9fb` | 2026-12-12T14:24:57Z | 2026-12-12T14:27:44Z | 167 |
| 2 | git9 | 2 | `196ffa21` | 2026-12-12T14:25:03Z | 2026-12-12T14:27:46Z | 163 |
| 3 | git1 (a) | 3 | `b5d8fbc` | 2026-12-12T14:25:08Z | 2026-12-12T14:27:49Z | 161 |
| 4 | git20 | 4 | `f7c85d5` | 2026-12-12T14:25:12Z | 2026-12-12T14:27:52Z | 160 |
| 5 | git48 | 5 | `d2e16cc` | 2026-12-12T14:25:17Z | 2026-12-12T14:27:54Z | 157 |
| 6 | git37 | 6 | `88740004` | 2026-12-12T14:25:22Z | 2026-12-12T14:27:57Z | 155 |
| 7 | git39 | 7 | `a02998f` | 2026-12-12T14:25:25Z | 2026-12-12T14:28:01Z | 156 |
| 8 | git31 | 8 | `ca906839` | 2026-12-12T14:25:29Z | 2026-12-12T14:28:04Z | 155 |
| 9 | git3 | 9 | `d889597` | 2026-12-12T14:25:33Z | 2026-12-12T14:28:07Z | 154 |
| — | git28 (not allocated) | 10 | `bca968f` | 2026-12-12T14:25:37Z | not enumerated in brief | NIC |
| 10 | git36 | 11 | `048efa9` | 2026-12-12T14:25:40Z | 2026-12-12T14:28:13Z | 153 |
| 11 | **git11 (subject)** | **12** | **`eb4a6fc`** | **2026-12-12T14:25:42Z** | **2026-12-12T14:28:18Z** | **156** |
| 12 | git1 (b) | 13 | `8cce8dc` | 2026-12-12T14:25:45Z | 2026-12-12T14:28:25Z | 160 |
| 13 | git18 | 14 | `5dba3be` | 2026-12-12T14:25:49Z | 2026-12-12T14:28:28Z | 159 |

Git order and hub order are identical for all 13 enumerated rows (M+B, 2026-12-12):
position 11 of 13 enumerated on the hub clock, 12th of 14 commits on the git clock, 7 s
after the previous enumerated flip on the hub clock (derived B) and 2 s after the
previous chain commit on the git clock (derived M). Lags run 153-167 s (median 157 s,
derived M+B); the subject's 156 s is 1 s below the median. Enumerated hub gaps: median
3 s, min 2 s, max 7 s (12 gaps, derived B) — the max spans the 12->13 gap and the 6 s
gap (14:28:07Z -> 14:28:13Z) is the only one above 4 s; it sits across the unenumerated
git28 chain commit. Git-clock gaps across the 14-commit chain: median 4 s, min 2 s, max
6 s (13 gaps, derived M). Lags compress from 167 s at the head to a 153-156 s band at
the tail (derived M+B) because the git clock runs at a median 4 s/commit while the hub
clock runs at a median 3 s/flip — a cadence description, labelled inference, not a
measured cause and never a per-row latency.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_26121214365018a8d9 (2026-12-12, tier B): the burst_lander landed
14 git rows on 2026-12-12 (done_at 2026-12-12T14:27:44Z-14:28:28Z checker-counted, 13
enumerated seconds for 12 allocated seats; git1 landed two rows), zeroing the twelve
allocated seats (leader probe 2026-12-12T14:35:58Z OPEN=0 each); git30: 1 READY row still
awaits verdict — brief-stated at the freeze, not re-measurable in this clone (no board
artefact, `.gitignore:8`), so its status is cited as of the brief only; BURST rows: 18
mirror-404 + 17 claimed-stuck (agent rc125/rc1/rc0) — if a claimed row shows the same,
wait for BRIEF-MIRROR or a retry, never rebuild the brief; HELP7-released rows: 7 todo
unclaimed (pickup pending); git15 fill2 row: claimed+expired, agent rc125+rc1; scoped
landed >=848 (cycle191). Seats landing one row in this wave do not clear any other row of
the same seat; this audit keys by row id throughout.

## Findings

1. **Squash identity for the subject is clean and chain-linked; its payload is a
   second-generation in-place reword of an already-landed rule.** Commit
   `eb4a6fcf510d66ff082df1b83cc434c6729f9a97` (2026-12-12T14:25:42Z, tier M) names git11 +
   the subject row id, its parent is the immediately preceding wave commit (`048efa9`,
   git36), its parent diff changes only `skills/superleader/references/verification-landing.md`
   (36 +/26 -: STUDY-note row-id swap in the comment, rule 14 reworded from "name who the
   line is for and who it serves" to "name who the line is for and, where no users or
   release exist yet, end it at its named checks passing with a measured gain on unseen
   weeks, never at a release or at new users adopting the work", plus the matching Quick
   checklist line; blob `d117850e` -> `e44f9542`), and the commit is an ancestor of HEAD.
   Rule 14 was already landed on this branch by `ed41d45` (row t_261212095420046ba1,
   2026-12-12T11:55:24Z, tier M), so the row ships no new rule, keeps number 14, adds no
   duplicate and renumbers nothing — the reword arm the file itself carries. The pin test
   `tests/audit/test_verification_landing_c06.py` passes (5 passed, 2026-12-12), and the
   payload persists at HEAD (`git ls-tree HEAD` returns `e44f9542`), so this landing's
   result is directly readable in the clone.
2. **Builder-side equivalence is not verifiable here — no builder squash is reachable.**
   `git log --all --grep=t_26121214004357aded` returns exactly one commit (the landed
   squash), and no commit in `git log --all` carries result blob `e44f9542` except the
   landed squash itself. The honest grade is PASS-ID at tree level with builder
   equivalence NIC — the brief's "verify squash equivalence yourself" is discharged only
   to the limit the clone allows, and the limit (no builder head in clone) is named, not
   hidden. As in the prior wave's git11 seat, the equivalence grade stops at PASS-ID.
3. **READY->LANDED latency and first-try are unmeasurable for this row.** Claim/SEEN/
   READY/FIX seconds are NIC (no board DB in clone, `.gitignore:8`); the computable
   intervals are filing->landed 1499 s, filing->flip 1655 s, landed->flip 156 s (all
   derived M/M+B/D, 2026-12-12). Bounded negatives, stated as such: exactly one landed
   commit in `git log --all --grep=t_26121214004357aded`, no FIX commit and no
   brief-404/mirror-lag artefact for this row in the clone (NIC). Any sentence of the
   form "git11 landed first-try after a N-minute READY wait" would invent a READY second;
   this study writes none. The brief's mirror-404 note covers other seats' rows (this
   claimed row's brief was readable, so no BRIEF-MIRROR wait was taken) and proves
   nothing about the subject.
4. **Two clocks, same order for the enumerated 13, ~157 s apart (median).** Git squash
   stamps (2026-12-12T14:24:57Z-14:25:49Z, tier M) and hub flips
   (2026-12-12T14:27:44Z-14:28:28Z enumerated, tier B) enumerate the 13 rows in
   identical order, lags 153-167 s (median 157 s, derived M+B) — 17 s below the prior
   wave's enumerated median of 174 s (`studies/git11-wave176-landing-1212.md:155-160`,
   2026-12-12; derived M+B then) and far below wave37's 368 s
   (`studies/git4-wave176-landing-1212.md:185`, 2026-12-12). Order agreement corroborates
   the pairing; identity still rests on the row id inside each commit subject. A median
   lag is a cadence description, never pooled into a per-row latency.
5. **The wave is not fully enumerated: one chain commit has no hub second in the brief.**
   git28's `bca968f` (row t_261212113812a1c210, 2026-12-12T14:25:37Z, tier M; its own
   fill16 study exists at `studies/git28-wave174-landing-1212.md`) sits in the git chain
   between git3 and git36, but this brief allocates only the twelve seats of fill12 and
   enumerates 13 of the 14 commits' `done_at` seconds. The subject is therefore "11th of
   13 enumerated (hub) / 12th of 14 commits (git)" — and the only above-median hub gap
   (6 s, 14:28:07Z -> 14:28:13Z) is where that unenumerated flip sits. No hub second is
   borrowed from the git clock anywhere in this study.
6. **One seat landed two rows in this wave — seat and row stay apart in every count.**
   git1's two rows (t_26121212224762bcfb done 2026-12-12T14:27:49Z; t_2612121415526e8a49
   done 2026-12-12T14:28:25Z, tier B) are two commits (`b5d8fbc`, `8cce8dc`, tier M) and
   two flips; a seat-keyed tally would count git1 once and silently drop the second row.
   This audit keys by row id throughout, including for its own family: this study row
   (t_26121214365018a8d9) and the same seat's 11:58:26Z-flip audit
   (t_26121212021398c545, `studies/git11-wave176-landing-1212.md`) are separate rows.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a git-reachable
   artefact** — newest READY (branch, sha, at, by), SEEN second, FIX-check result,
   builder head sha plus a full-tree diff — before the burst branch dies. This wave is
   the cost again: for the subject row on 2026-12-12 every gate-leg second is NIC forever
   from clone evidence, only the squash commit survives, and no builder head is reachable
   at all, so the equivalence grade stops at PASS-ID. The one improvement that would
   close the gap is recording the builder head sha (and a full-tree diff) in the LANDED
   note.
2. **Enumerate every chain commit's hub second before ranking hub positions.** This wave
   is the hard case (13 of 14 commits enumerated; git28's `bca968f` sits inside the
   window with no hub second in the brief). Write "11th of 13 enumerated (hub) / 12th of
   14 commits (git)" and never borrow a hub second from the git clock. The habit that
   matters is the same when the count is 23 of 25.
3. **Keep seat and row apart in every fleet count.** git1 landed two rows in this one
   wave (two commits, two flips 2026-12-12T14:27:49Z and 14:28:25Z, tier B+M); a
   seat-keyed tally drops the second. Studies of landings are rows too: this audit row
   and the same seat's prior-wave audit are separate rows, and slugs are never reused
   (done-when 0 checked this run before any edit).
4. **Record the builder head sha where reachable; label NIC where it is not.** Here no
   builder head is reachable at all, so equivalence stops at PASS-ID at tree level; a
   recorded head sha plus a full-tree diff would have made it PASS-EQUIV at file or tree
   level instead. Never upgrade a NIC grade by analogy to a prior wave's reachable case.
5. **Grade every landing in separate totals** — git identity (M), gate legs (B/NIC),
   payload lifecycle (M, incl. traced persistence here) — and never merge them into one
   "verified". Subject verdict: PASS-ID at tree level (M), builder equivalence NIC, flip
   second tier B, latency and first-try NIC, pin test green (5 passed, M). A median lag
   (157 s here, 2026-12-12, derived M+B; 174 s in the prior wave) is a description of the
   lander cadence, never a per-row latency proof. Transient payloads keep their own rule:
   this wave's payload persists at HEAD (`e44f9542`), so the prior wave's deletion
   (`406e2828`) remains the canonical example and the rule is restated, not exercised.
6. **Renew in place, never duplicate.** The subject re-anchored an already-landed rule's
   STUDY note to its own row id and reworded the rule once, keeping its number, marker,
   Why line and single checklist mirror; the pin test stayed green with no edit to it.
   That is the shape every exam-case row lands in — and the same discipline this audit
   applies to its own file: one new studies file, no other change, no second rule for
   this situation.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git11-wave176-landing-1212.md` (same-seat predecessor audit: tier discipline, two-clock method, gate-leg table shape, NIC rows 2-4, prior-wave median lag 174 s, `opencode.json` scope-note precedent at lines 7-10) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git4-wave176-landing-1212.md` (fill8 wave template: evidence-table shape, PASS-ID discipline, wave37 median lag 368 s) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git11-wave28-firstflip-1212.md` (first-flip stage table, three-clock method, STUDY-note-in-deliverable precedent) | 2026-12-12 | tool (within 60d) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-202; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S5 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S10) | 2026-12-10 | tool (within 60d) |
| S7 | Brief for row t_26121214365018a8d9 (hub tier B: flip window 2026-12-12T14:27:44Z-14:28:28Z, 13 enumerated `done_at` incl. subject 14:28:18Z as 11th flip, probe 2026-12-12T14:35:58Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S8 | This round's git replay at HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`, freeze 2026-12-12T16:32:03Z (14-commit linear chain from base `11e01dc7`, subject parent/tree/blob, absence of any builder squash, payload persistence at HEAD, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S9 | `tests/audit/test_verification_landing_c06.py` (pin test: marker directly above rule 14, Why line, sequential rules, exactly one matching checklist line; 5 passed, 2026-12-12) | 2026-12-12 | tool (within 60d) |
| S10 | `ed41d45f3dfc0f45834c72e3192fab8741831a7b` (rule 14's first landing on this branch, row t_261212095420046ba1, 2026-12-12T11:55:24Z) | 2026-12-12 | tool (within 60d) |
| S11 | `studies/git28-wave174-landing-1212.md` (the unenumerated chain commit's own study, row t_261212113812a1c210) | 2026-12-12 | tool (within 60d) |

11 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not
needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above rests on an invented
timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave191-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by builder re-run after this line was written: grep count
`80` (exit 0; >= 5 required; red first at grep exit 2 on the absent file before
this row's edit); freshness
`python3 tools/study_freshness_check.py studies/git11-wave191-landing-1212.md`
exit 0 (dated=18, oldest 2026-12-09, reference 2026-12-12 — all within 60 days).
Full suite (`python3 -m pytest -q`, checker re-run this session): exit 0, last line
`5093 passed, 4 skipped, 312 xfailed in 68.30s (0:01:08)`.

## READY

READY: branch `burst/t_26121214365018a8d9`; tip sha recorded on the row note by the
supervisor push. One new file: `studies/git11-wave191-landing-1212.md`. CHECK output and
the full-suite last line are recorded on the row note with the READY, per Done-when 3.