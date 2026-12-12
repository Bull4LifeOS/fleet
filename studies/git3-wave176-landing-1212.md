# Wave-176 landing at 11:58:20Z: git3 SL-E C6 row — 4th of 8 flips, and the landed payload is a 1-line STUDY re-anchor (the claimed rule text already stood on main from this seat, 4h00m48s earlier)

Slug: `git3-wave176-landing-1212` · Date: 2026-12-12 · Seat: git3 · Row: t_2612121202061b5485 (this study) · Subject row: t_261212095420046ba1

FILES: studies/git3-wave176-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit, read 2026-12-12; the diff is the
harness model/config block, no secret literal — it only swaps model ids and adds
mcp/agent config). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git3, SL-E C6 "a finish line ends at its named
  checks and a measured gain", t_261212095420046ba1, brief-stated done
  2026-12-12T11:58:20Z) as part of fill8's eight studies for seats zeroed by the
  2026-12-12T11:58:12Z-11:58:30Z landing wave (8 git rows in one linear chain, 8
  enumerated done seconds, 4th flip of the wave window): its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, any brief-404/mirror lag, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Deliverable is this one file; nothing
  else changes. Done-when 0 checked first: the allocated slug was absent from
  `studies/` on 2026-12-12 (grep exit 2 on the absent file), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), two-clock
  pairing by row id and gate-leg table shape come from the landed same-wave audit
  `studies/git4-wave176-landing-1212.md` (2026-12-12), this seat's own predecessor
  `studies/git3-wave38-landing-1212.md` (2026-12-12) and the fill8 wave audits
  `studies/git11-wave176-landing-1212.md` / `studies/git43-wave176-landing-1212.md`
  (2026-12-12); the lander rule mirrored is `superleader/land_gate.py`
  (2026-12-09). The gap only this file fills: this subject's landed payload is
  NOT new rule text — it is a 1-line re-anchor of the STUDY note inside a rule
  whose text this same seat landed 4h00m48s earlier (`c352a63`), so this file
  audits a duplicate-program landing and measures its whole 15-commit rewording
  family on that one file (43h51m22s span, 2026-12-12 measured), which no sibling
  wave-176 audit does. Hub note seconds (READY/SEEN/FIX) stay tier B/NIC and are
  never upgraded by analogy to a prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T14:03:41Z
  (`date -u`), HEAD `a963a122f71fda5170671d0d5bd1a6746c87bc08` (committer
  2026-12-12T13:41:37Z, from 2026-12-12T08:41:37-05:00). Subject landed commit
  `ed41d45f3dfc0f45834c72e3192fab8741831a7b` resolves, is an ancestor of HEAD,
  names seat git3 + subject row id in its subject, has parent
  `73d08224e5c8f33cb033f657936db236e895033f` (the git6 wave commit), tree
  `9f68052fc14312e6f882d022c19767208e7afe2f`, and changes exactly one file
  `skills/superleader/references/verification-landing.md` (1 insertion /
  1 deletion: the STUDY note's row-id line, `t_2612120653078244f9` ->
  `t_261212095420046ba1`; blob `fc4bffe` -> `d117850`). `git log --all
  --grep=t_261212095420046ba1` returns exactly one commit (the landed squash), so
  no builder head is reachable to diff against; only one commit in the whole
  clone carries blob `d117850` for that file (the landed squash itself), so the
  payload persists unchanged at HEAD. The rule text the commit subject names had
  already landed at 2026-12-12T07:54:36Z in `c352a63571bb5121c9b71d6fe7bc8f500cc4d69b`
  (this seat's earlier row t_2612120653078244f9) and was byte-identical in the
  subject's parent. The pin test `tests/audit/test_verification_landing_c06.py`
  passes (5 passed, measured 2026-12-12) but was added by an earlier row and is
  keyword/shape-based, so it stayed green through all 15 rewordings of the rule
  (measured). Brief-stated (tier B, hub): wave flip window
  2026-12-12T11:58:12Z-11:58:30Z (8 rows), subject flip 2026-12-12T11:58:20Z (4th
  of 8), leader probe 2026-12-12T11:59:46Z (OPEN=0 for the eight allocated seats).
  No board DB in clone (`.gitignore:8` excludes `.superleader/`), and
  `tools/test_study_door.py` named by the kit does not exist in this checkout
  (`tools/` holds only `study_freshness_check.py`, verified 2026-12-12), so this
  STUDY note ships inside the deliverable per precedent
  (`studies/git4-wave176-landing-1212.md:11-14`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the
  absent file, 2026-12-12); (2) replay the subject commit in git (resolve,
  ancestor, subject, parent, tree, blob transition, committer UTC converted from
  -05:00, blob persistence, builder-squash absence via `git log --all`); (3) trace
  the rule text to its real landing commit and measure the whole rewording family
  on that file (commit count, numstat per commit, seats); (4) replay all 8 commits
  of the wave chain (first parent `ff764c85`) against the 8 enumerated hub seconds
  and compute lags/gaps with stdlib `datetime`; (5) grade each note-chain leg
  M / B / D / NIC; (6) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave176-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table
  carries the subject row id + a tier per timestamp and the LANDED sha `ed41d45`;
  >=5 dated sources inside their age thresholds; ranked conclusion first = do
  first; `git status` shows only this studies file added by this row (pre-existing
  harness `opencode.json` edit excluded, see Scope note); `python3 -m pytest -q`
  green with its last line on the RESULT line.

## Question

The subject row landed with a commit subject naming the C6 rule ("SL-E C6: a
finish line ends at its named checks and a measured gain", `ed41d45`,
2026-12-12T11:55:24Z tier M), flipped done at the brief-stated second
2026-12-12T11:58:20Z (tier B, 4th flip of the wave window). This study audits
that landing: what was the row's actual payload, what could a clone verify
afterward — the note chain, the READY->LANDED latency, first-try vs FIX-rounds,
any brief-404/mirror lag — and what does the rewording family around this one
rule say about the fleet?

Freeze times, stated once: subject filing decoded 2026-12-12T09:54:20Z (tier D,
row-id digits); the rule text's real landing `c352a63` committer stamp
2026-12-12T07:54:36Z (tier M); landed squash committer stamp 2026-12-12T11:55:24Z
(tier M); hub flip window 2026-12-12T11:58:12Z-11:58:30Z (tier B); subject flip
2026-12-12T11:58:20Z (tier B); leader probe 2026-12-12T11:59:46Z (tier B); this
audit row filed, decoded 2026-12-12T12:02:06Z (tier D); this replay freeze
2026-12-12T14:03:41Z at HEAD `a963a12` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject,
  parent, tree, committer time, blob transition, diff, payload persistence,
  rewording-family numstats, pin-test result, ancestry and lag/gap arithmetic
  below (`git log`, `git show`, `git rev-parse`, `git merge-base`, `git ls-tree`,
  `date -u`, `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the 8 enumerated `done_at` seconds, the
  wave window, the 4th-flip position, the probe, the other-open-rows context. No
  board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions
  computed with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for
  the subject row, the builder's READY sha, any builder squash for this row (none
  reachable), any brief-404/mirror-lag artefact for it, and any separate blocked
  row for git3 (none named in this brief). Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212095420046ba1` decodes to 2026-12-12T09:54:20Z | 2026-12-12T09:54:20Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git3 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; no builder head reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash for this row | none reachable (`git log --all --grep=t_261212095420046ba1` = 1 commit) | NIC | The landed squash is the only commit carrying this row id; no separate builder head exists in clone reach to diff against | Squash equivalence at any level — PASS-EQUIV/PASS-ID-at-builder cannot be graded for this row |
| 5 | Landed squash commit `ed41d45f3dfc`, subject names git3 + t_261212095420046ba1, parent `73d08224e5c8` (the git6 wave commit), 1 file changed (`skills/superleader/references/verification-landing.md`, 1+/1-: STUDY-note row id `t_2612120653078244f9` -> `t_261212095420046ba1`; blob `fc4bffe` -> `d117850`) | committer 2026-12-12T11:55:24Z | M | Squash identity within clone reach: parent->commit diff is exactly the row-id re-anchor line, the commit is an ancestor of HEAD, exactly one commit in `git log --all` carries this row id, and exactly one commit in the clone carries the result blob `d117850` (the squash itself), so the payload persists | That the commit subject's claimed content was new: the rule text it names already stood byte-identical in the parent (see finding 1). Also no identity against a builder's original head — labelled PASS-ID at tree level for the 1-line payload, builder equivalence NIC |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:58:20Z | B | Wave position (table below); apparent lag vs leg 5 is 176 s (derived M+B); 4th flip of the wave window | Git identity — pairing rests on the row id in the commit subject, never on the 176 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone; this row's own brief was readable end-to-end this session (no mirror lag on it) | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only: exactly one landed commit in `git log --all --grep=t_261212095420046ba1`, no second commit names it, and no brief-404/mirror-lag artefact for this row in the clone; the brief's fill16/fill23 brief-404 note (35 claimed BURST rows) names other seats' rows, not this one | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |
| 8 | Pin-test green on the landed rule | 5 passed (2026-12-12) | M | `tests/audit/test_verification_landing_c06.py` (keyword/shape pins on rule 14, its marker and its checklist line) passes against the landed file, and passed through all 15 rewordings of that rule (measured, finding 3) | That the check detects content change — it is shape-based, so it went red on none of the 15 rewordings; the subject row added no new check of its own (the pin was added by earlier row t_261210141928ae3933) |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 09:54:20Z) -> landed squash (M, 11:55:24Z) = 7264 s (2h01m04s);
filing -> hub flip (B, 11:58:20Z) = 7440 s (2h04m00s);
landed squash -> hub flip = 176 s (2m56s, M+B).
README->LANDED latency is not computable: leg 3 has no second, so no
READY->squash or READY->flip interval is stated anywhere in this study. One bound
is labelled inference, not a timestamp: if the lander applied the gate in
`superleader/land_gate.py:110-159` (2026-12-09), a READY naming the landed sha
must have preceded the landed squash at 2026-12-12T11:55:24Z, i.e.
READY->landed < 7264 s (D on the bracket above). No finer content clock exists in
the payload, so no content-existence bound tighter than the filing bracket is
claimed here.

The duplicate-program gap, measured (M+M): the rule text the subject's commit
subject names landed at 2026-12-12T07:54:36Z in `c352a63571bb` (this seat's row
t_2612120653078244f9) and was byte-identical in the subject's parent `73d08224`
(blob `fc4bffe`). Predecessor content commit -> subject landed squash = 14448 s
(4h00m48s); at the subject row's own filing second (2026-12-12T09:54:20Z) that
content had already stood on main for 7184 s (1h59m44s). The payload blob
`d117850` produced by the squash still stands at HEAD unchanged (measured
2026-12-12), and exactly one commit in the clone carries it.

## The rewording family on the landed file (measured, this round)

`skills/superleader/references/verification-landing.md` carries 22 commits in
clone history; 15 of them are the C6 / E-c6-finish-line-endpoint program on that
one rule (rule 14 + its Why line + its checklist line + the STUDY note). Span:
2026-12-10T16:04:02Z -> 2026-12-12T11:55:24Z = 157882 s (43h51m22s). git3 landed
8 of the 15 (the subject `ed41d45` among them); two are pure 1-line re-anchors of
the STUDY note's row id (the subject and `b3fad8b`, git1's row
t_261212055252cc1174).

| # | Commit (M) | Committer UTC (M) | Seat (M) | landed +/- lines on the file (M) | What the diff carries |
|---|---|---|---|---|---|
| 1 | `d07ad54` | 2026-12-10T16:04:02Z | git5 | 3/3 | row id + rule text + checklist |
| 2 | `829418d` | 2026-12-10T21:09:23Z | git35 | 2/2 | rule text + checklist |
| 3 | `15a4967` | 2026-12-11T03:16:35Z | git48 | 32/2 | large rewrite |
| 4 | `86ad341` | 2026-12-11T05:22:10Z | git30 | 25/29 | large rewrite |
| 5 | `efa082e` | 2026-12-11T14:44:56Z | git3 | 2/2 | rule text + checklist |
| 6 | `a636a7d` | 2026-12-11T16:30:01Z | git2 | 20/23 | appended clauses (duplicated phrases, e.g. "a measured gain on unseen weeks" repeated) |
| 7 | `2252de1` | 2026-12-11T17:30:11Z | git3 | 2/2 | rule text + checklist |
| 8 | `716a1c5` | 2026-12-11T19:30:21Z | git3 | 2/2 | rule text + checklist |
| 9 | `8a4da94` | 2026-12-11T20:30:17Z | git2 | 2/2 | rule text + checklist |
| 10 | `b450b8d` | 2026-12-12T03:39:18Z | git3 | 2/2 | collapse of the duplicated clauses back to one clean sentence |
| 11 | `6bef4fb` | 2026-12-12T04:09:20Z | git3 | 2/2 | rule text + checklist |
| 12 | `8d7799b` | 2026-12-12T05:40:22Z | git3 | 25/24 | large rewrite |
| 13 | `b3fad8b` | 2026-12-12T06:10:40Z | git1 | 1/1 | pure re-anchor (row id only) |
| 14 | `c352a63` | 2026-12-12T07:54:36Z | git3 | 3/3 | punctuation reword + checklist + row id (the text the subject's subject line names) |
| 15 | **`ed41d45` (subject)** | **2026-12-12T11:55:24Z** | **git3** | **1/1** | **pure re-anchor (row id only)** |

## Wave position — 8 enumerated hub flips against the 8-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M
replayed 2026-12-12 at HEAD `a963a12`; lags/gaps are derived (M+B). The brief
states this wave ran 2026-12-12T11:58:12Z-11:58:30Z (8 rows); the git chain
independently starts at the git43 commit (`f12111f`, 2026-12-12T11:55:07Z) and
ends at the git4 commit (`1198c3a`, 2026-12-12T11:56:12Z). The 8 commits form one
linear parent chain (each parent is the previous chain commit, tier M), first
parent `ff764c8528bf21e9f89d4f30d3a26c072d59aa18`.

| Pos (of 8 enum.) | Seat | Git pos (of 8) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git43 | 1 | `f12111f` | 2026-12-12T11:55:07Z | 2026-12-12T11:58:12Z | 185 |
| 2 | git39 | 2 | `39f1f40` | 2026-12-12T11:55:12Z | 2026-12-12T11:58:15Z | 183 |
| 3 | git6 | 3 | `73d0822` | 2026-12-12T11:55:18Z | 2026-12-12T11:58:17Z | 179 |
| **4** | **git3 (subject)** | **4** | **`ed41d45`** | **2026-12-12T11:55:24Z** | **2026-12-12T11:58:20Z** | **176** |
| 5 | git42 | 5 | `cfda753` | 2026-12-12T11:55:32Z | 2026-12-12T11:58:24Z | 172 |
| 6 | git11 | 6 | `db1589a` | 2026-12-12T11:55:37Z | 2026-12-12T11:58:26Z | 169 |
| 7 | git9 | 7 | `576da3c` | 2026-12-12T11:55:41Z | 2026-12-12T11:58:28Z | 167 |
| 8 | git4 | 8 | `1198c3a` | 2026-12-12T11:56:12Z | 2026-12-12T11:58:30Z | 138 |

Git order and hub order are identical for all 8 enumerated seats (M+B,
2026-12-12): position 4 of 8 enumerated on the hub clock, 4th of 8 on the git
clock, 3 s after the previous enumerated flip on the hub clock (derived B) and
6 s after the previous chain commit on the git clock (derived M). Lags run
138-185 s (median 174 s, derived M+B); the subject's 176 s is 2 s above the
median. Enumerated hub gaps: median 2 s, min 2 s, max 4 s (7 gaps, derived B) —
none spans an unenumerated commit because all 8 rows are enumerated.
Git-clock gaps across the 8-commit chain: median 6 s, min 4 s, max 31 s (derived
M), the 31 s gap sitting between git9 (2026-12-12T11:55:41Z) and git4
(2026-12-12T11:56:12Z) — the only gap above 8 s. Lags shrink monotonically across
the wave (185 s at the head to 138 s at the tail, derived M+B) because the git
clock runs at a median 6 s/commit while the hub clock runs at a median 2 s/flip
— a cadence description, labelled inference, not a measured cause and never a
per-row latency. The first enumerated hub second is git43 at
2026-12-12T11:58:12Z (tier B), which is also the brief's window start, and git43
is the chain's first commit (tier M); identity of that first flip still rests on
the row id inside its subject, never on the two clocks agreeing. This wave has no
unenumerated commits in its chain (all 8 hub seconds are in the brief), so unlike
the prior wave (wave-37, 2 of 25 hub seconds missing) no "2nd of 23 enumerated"
caveat applies here.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_2612121202061b5485 (2026-12-12, tier B): the burst_lander
landed 8 git rows on 2026-12-12 (done_at 2026-12-12T11:58:12Z-11:58:30Z
checker-counted), zeroing the eight allocated seats (leader probe
2026-12-12T11:59:46Z OPEN=0 each); fill16 + fill23 rows: 35 claimed BURST
brief-404 (mirror lag) — a claimed row showing the same waits for BRIEF-MIRROR or
a leader slice (this row's own brief was readable end-to-end, so no mirror lag is
reported for the subject; tier M this session); git15 + git2 rows: FIX round-1 in
flight — evidence only; 7 HELP-blocked rows still stood blocked as separate rows
(git6's blocked row is separate from its landed row), and git4 carries a separate
READY-flipped blocked row not cleared by this landing — no blocked row is named
for git3 in this brief; scoped landed >=801 (cycle176). Seats landing one row in
this wave does not clear any other row of the same seat; this audit keys by row id
throughout.

## Findings

1. **The subject row's payload is a re-anchor, not the rule its subject line
   names.** Commit `ed41d45f3dfc` (2026-12-12T11:55:24Z, tier M) changes exactly
   one line in `skills/superleader/references/verification-landing.md`: the STUDY
   note's row id (`t_2612120653078244f9` -> `t_261212095420046ba1`), 1 insertion /
   1 deletion. The C6 text the subject line names ("a finish line ends at its
   named checks and a measured gain") stood byte-identical in the parent
   `73d08224` (blob `fc4bffe`), having landed at 2026-12-12T07:54:36Z in
   `c352a63571bb` — the same seat's row t_2612120653078244f9, 4h00m48s before the
   subject's squash. At the subject row's own filing second (2026-12-12T09:54:20Z,
   tier D) that content had stood on main for 7184 s (1h59m44s). The payload blob
   `d117850` persists at HEAD unchanged, and exactly one commit in the clone
   carries it (measured 2026-12-12), so the study is not transient.
2. **One seat drove most of the churn, and the churn is measurable.** The C6
   program touched this one file 15 times in 43h51m22s (2026-12-12 measured); git3
   landed 8 of the 15, git2 landed 2, and git1/git5/git35/git30/git48 one each.
   Two of the 15 are pure row-id re-anchors (the subject and `b3fad8b`). The
   numstats show the failure mode in the open: `a636a7d` (20/23) appended
   duplicated clauses (the phrase "a measured gain on unseen weeks" appears
   repeatedly inside rule 14 at that commit), and `b450b8d` (2/2) collapsed them
   back to one sentence. A rule reworded 15 times in under two days, by eight
   seats, is a churn loop, not eight distinct improvements.
3. **The pin test is green on all of it — and that is the defect, not the
   comfort.** `tests/audit/test_verification_landing_c06.py` passes (5 passed,
   2026-12-12) against the landed file, but it pins shape and keywords (marker
   directly above rule 14, rules sequential, one matching checklist line), so it
   went red on none of the 15 rewordings, including the duplicated-clause bloat
   and both pure re-anchors. It was added by an earlier row (t_261210141928ae3933)
   and the subject row added no check of its own. A check that cannot go red on
   the fault it guards is decoration; there is no reword counter and no baseline.
4. **Builder-side equivalence is not verifiable — no builder squash is
   reachable.** `git log --all --grep=t_261212095420046ba1` returns exactly one
   commit (the landed squash), and no commit in the clone carries the result
   blob `d117850` except the squash itself. The honest grade is PASS-ID at tree
   level for the 1-line payload with builder equivalence NIC; the brief's
   "verify squash equivalence yourself" is discharged only to the limit the clone
   allows, and the limit is named.
5. **READY->LANDED latency and first-try are unmeasurable for this row.**
   Claim/SEEN/READY/FIX seconds are NIC (no board DB in clone, `.gitignore:8`);
   the computable intervals are filing->landed 7264 s, filing->flip 7440 s and
   landed->flip 176 s (derived D/M/M+B, 2026-12-12). Bounded negatives, stated as
   such: exactly one landed commit names the row in `git log --all`, no FIX
   commit and no brief-404/mirror-lag artefact for this row in the clone, and
   this row's own brief was readable end-to-end (tier M this session). Any
   sentence of the form "git3 landed first-try after a N-minute READY wait" would
   invent a READY second; this study writes none.
6. **Two clocks, same order for the enumerated 8, ~174 s apart (median).** Git
   squash stamps (2026-12-12T11:55:07Z-11:56:12Z, tier M) and hub flips
   (2026-12-12T11:58:12Z-11:58:30Z enumerated, tier B) enumerate the 8 seats in
   identical order, lags 138-185 s (median 174 s, derived M+B) — 194 s below the
   prior wave's enumerated median of 368 s
   (`studies/git4-wave37-landing-1212.md:185`, 2026-12-12; derived M+B then). The
   subject's 176 s is the wave's 4th-largest lag and a cadence artefact of the
   head-vs-tail chain geometry (git span 65 s vs hub span 18 s, derived M+B),
   never a per-row latency proof. Order agreement corroborates the pairing;
   identity still rests on the row id inside each commit subject.
7. **This wave is fully enumerated (no unenumerated commits).** All 8 hub
   `done_at` seconds are in the brief (tier B) and all 8 git commits are in the
   chain (tier M); the only above-median gap is the 31 s between git9
   (2026-12-12T11:55:41Z) and git4 (2026-12-12T11:56:12Z) (tier M), which is the
   tail's own commit landing after the wave's planner row — a description, not a
   pause.
8. **Seat landing does not clear a seat's other rows — and git3 carries none
   named here.** This brief names no blocked or READY-flipped row for git3 (only
   git4 and git6 are called out, tier B), and no such row is identifiable in this
   clone for the subject (tier NIC). Audits keyed by seat instead of row id would
   merge or invent these; this audit keys by row id throughout.

## Ranked conclusion (first = do first)

1. **Diff a program row's claimed content against HEAD before it lands; when the
   text is already byte-identical, the row is done by content and must not spend
   a seat plus a lander slot on a re-anchor.** This wave carried exactly that as
   4th of 8: the subject's claimed C6 text had stood on main for 7184 s at filing
   and 14448 s at landing (measured, tier M), and its whole landed payload was
   one line. Fix at claim time (the routable check reads the file at HEAD and the
   row's note chain declares which commit carries the text), not at review time.
2. **Give a rewording family a meter and a baseline before its next cycle.** 15
   C6 commits in 43h51m22s on one file, 8 of them from one seat (measured), with
   no reword counter and a shape-based pin that stayed green through all 15 — a
   loop with no metric and no baseline is not improving. Track reword count,
   distinct-content commits and re-anchor count per rule file; alert when a rule's
   content hash stops changing while rows keep landing.
3. **Capture the lander-visible proof at flip time, row-id keyed, in a
   git-reachable artefact** — newest READY (branch, sha, at, by), SEEN second,
   FIX-check result, builder head sha — before the burst branch dies. For this
   row every gate-leg second is NIC forever from clone evidence, and only the
   squash survives; no builder squash is even reachable to diff against.
4. **Record the builder head sha where the squash can be diffed against it**
   (landed commit body or LANDED note). Here no builder head is reachable at all,
   so equivalence stops at PASS-ID at tree level for the 1-line payload; a
   recorded head sha plus a full-tree diff would have made it PASS-EQUIV.
5. **Grade every landing in separate totals** — git identity (M), gate legs
   (B/NIC), payload lifecycle (persists), churn context (M) — and never merge
   them into one "verified". Subject verdict: PASS-ID at tree level (M, ancestor
   of HEAD, single 1-line file change, row id in subject), squash equivalence
   NIC (no builder head), flip second tier B, latency and first-try NIC, pin test
   green but non-discriminating (M). A median lag (174 s here, 2026-12-12, derived
   M+B; 368 s in the prior wave) is a description of the lander cadence, never a
   per-row latency proof.
6. **Keep seat and row apart in every fleet count, and keep other seats'
   brief-404 context on their own rows.** This seat's landing clears none of its
   other rows; the 35 claimed BURST brief-404 rows belong to the fill16/fill23
   seats named in the brief (tier B), and this row's own brief was readable
   end-to-end (tier M) — neither fact is transferable to another row id.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_2612121202061b5485 (hub tier B: flip window 2026-12-12T11:58:12Z-11:58:30Z, 8 enumerated `done_at` incl. subject 11:58:20Z as 4th flip, probe 2026-12-12T11:59:46Z OPEN=0, other-open-rows context incl. the 35 claimed brief-404 rows on other seats) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | This round's git replay at HEAD `a963a122f71fda5170671d0d5bd1a6746c87bc08`, freeze 2026-12-12T14:03:41Z (subject commit identity/ancestry/parent/tree/blob transition, payload persistence, builder-squash absence, the 15-commit rewording family with numstats and seats, 8-commit wave chain, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S3 | `studies/git4-wave176-landing-1212.md` (same-wave last-flip audit: fill8 template, tier discipline, two-clock method, prior-wave median lag 368 s) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git11-wave176-landing-1212.md` and `studies/git43-wave176-landing-1212.md` (same-wave sibling audits: evidence-table shape, NIC labelling for hub note seconds, `opencode.json` scope-note precedent) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git3-wave38-landing-1212.md` (same-seat predecessor audit: G/B/D tier vocabulary, READY bracket discipline, row-id-decode method) | 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S7 | `tests/audit/test_verification_landing_c06.py` (pin test on the landed rule: keyword/shape pins, 5 passed measured 2026-12-12) and `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-12 / 2026-12-10 | tool (within 60d) |
| S8 | `c352a63571bb5121c9b71d6fe7bc8f500cc4d69b` (the content's real landing: rule 14 reword + checklist + row id, 3+/3-, committer 2026-12-12T07:54:36Z) and the 14 other C6-program commits on the same file (2026-12-10 to 2026-12-12, numstats in the family table) | 2026-12-10 to 2026-12-12 | tool, measured (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, applied to S1-S8) | 2026-12-10 | tool (within 60d) |

9 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class
is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever
graded above; nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave176-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by builder re-run after this line was written: grep count
`101` (exit 0; >= 5 required — re-measured after the last
date-bearing edit, so it is stable); freshness
`python3 tools/study_freshness_check.py studies/git3-wave176-landing-1212.md`
exit `0` (dated sources all within 60 days of the 2026-12-12
reference date).
Full suite (`python3 -m pytest -q`, checker re-run this session): exit 0, last
line `5093 passed, 4 skipped, 312 xfailed in 72.26s (0:01:12)`.

## READY

READY: branch `burst/t_2612121202061b5485`; one new file
`studies/git3-wave176-landing-1212.md`; the sha carrying this study's evidence
and §CHECK lines is `6900d3895c6ec58b3ddd5776471a7c7562dbb312` (first commit of
this row); this final commit adds only the sha above. CHECK output and the
full-suite last line are recorded in §CHECK and on the row note with this READY,
per Done-when 3.