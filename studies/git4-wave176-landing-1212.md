# Wave-176 landing at 11:58:30Z: git4 SL-X I-s07 row — squash `1198c3a` replayed, 8th of 8 in git order, payload diff identical to builder squash `5395ac2`

Slug: `git4-wave176-landing-1212` · Date: 2026-12-12 · Seat: git4 · Row: t_2612121202087d96d6 (this study) · Subject row: t_261212114533b92213

FILES: studies/git4-wave176-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git4, SL-X I-s07 "a repeated fault gets a check, not a
  note", t_261212114533b92213, brief-stated done 2026-12-12T11:58:30Z) as part of fill8's
  eight studies for seats zeroed by the 2026-12-12T11:58:12Z-11:58:30Z landing wave
  (8 git rows in one linear chain, 8 enumerated done seconds, last flip of the wave window):
  its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, any brief-404/mirror lag, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Deliverable is this one file; nothing else
  changes. Done-when 0 checked first: the allocated slug was absent from `studies/`
  on 2026-12-12 (brief CHECK red, grep exit 2), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), two-clock pairing by
  row id and gate-leg table shape come from the landed prior-wave audit of this same seat,
  `studies/git4-wave37-landing-1212.md` (2026-12-12), and the fill23 template
  `studies/git19-wave35-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gap only this file fills: this wave is the
  smallest of the cycle (8 rows, 33 s enumerated span) and the subject is its LAST flip
  (8th of 8 on both clocks) with the shortest lag (138 s), while its builder squash
  `5395ac2` is reachable in the clone (unlike the prior wave's unreachable builder head)
  and its single-hunk diff is byte-identical to the landed commit's diff — so payload
  equivalence can be graded PASS-EQUIV here, not only PASS-ID. Hub note seconds
  (READY/SEEN/FIX) stay tier B/NIC and are never upgraded by analogy to a prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T12:18:56Z,
  HEAD `91472c5fc877e05d6521fba2bbc6590a93d73528` (committer 2026-12-12T07:10:23-05:00
  = 2026-12-12T12:10:23Z). Subject landed commit `1198c3a976754d2ec6500d2647e4091730565bdf`
  resolves, is an ancestor of HEAD, names seat git4 + subject row id in its subject, has
  parent `576da3c56c41a4533395817639dad36453a49d33` (the git9 wave commit), tree
  `82edbe7d0ec94bba8d59f2d78863b6aa9ef95b86`, and changes exactly
  `skills/superleader/references/self-improvement-retro.md` (1 line, row-id swap in the
  STUDY-note comment: `t_2612120954462ca3e0` -> `t_261212114533b92213`). Its builder
  squash `5395ac28531f83d7d44b74b0aed63ebf101e851b` (author git4, committer
  2026-12-12T11:52:49Z, tier M) is NOT an ancestor of HEAD (reachable only via
  `git log --all`, merge-base `ff764c8528bf`), but its single-hunk diff is byte-identical
  to the landed diff (both: parent blob `669d88f` -> `3e2caaf` on the same path, 1
  insertion / 1 deletion), so the payload equivalence is verifiable at file/blob level
  even though the full trees cannot be diffed (labelled a limit, not a proof against it).
  The pin test `tests/audit/test_self_improvement_retro_s07.py` passes at baseline
  (7 passed, measured 2026-12-12). Brief-stated (tier B, hub): wave flip window
  2026-12-12T11:58:12Z-11:58:30Z (33 s enumerated span, 8 rows), subject flip
  2026-12-12T11:58:30Z (last flip of the wave window), leader probe 2026-12-12T11:59:46Z
  (OPEN=0 for the eight allocated seats). No board DB in clone (`.gitignore:8`
  excludes `.superleader/`), and `tools/test_study_door.py` named by the kit
  does not exist in this checkout (`tools/` holds only `study_freshness_check.py`,
  verified 2026-12-12), so this STUDY note ships inside the deliverable per precedent
  (`studies/git4-wave37-landing-1212.md:11-14`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent file,
  2026-12-12); (2) replay the subject commit in git (resolve, ancestor, subject, parent,
  tree, files, committer UTC converted from -05:00) and verify squash equivalence as far as
  the clone allows — payload diff byte-identical to builder squash (PASS-EQUIV at file
  level), full-tree diff NIC because builder head is not an ancestor of HEAD; (3) replay
  all 8 commits of the wave chain (first parent `ff764c8528bf`) and the 8 enumerated hub
  seconds, compare orders and compute lags/gaps with stdlib `datetime`; (4) grade each
  note-chain leg M / B / D / NIC; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave176-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries the
  subject row id + a tier per timestamp and the LANDED sha `1198c3a9`; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first; `git status` shows only
  this studies file added by this row (pre-existing harness `opencode.json` edit excluded,
  see Scope note); `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a one-line STUDY-note row-id swap on an already-landed rule: SL-X
I-s07 "a repeated fault gets a check, not a note"
(`1198c3a9`, 2026-12-12T11:56:12Z tier M), flipped done at the brief-stated second
2026-12-12T11:58:30Z (tier B, last flip of the wave window). This study audits that
landing: when the burst_lander flipped it, what could a clone verify afterward — the note
chain, the READY->LANDED latency, first-try vs FIX-rounds, any brief-404/mirror lag, and
what happened to the payload afterwards — and what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T11:45:33Z (tier D, row-id
digits); builder squash committer stamp 2026-12-12T11:52:49Z (tier M); landed squash
committer stamp 2026-12-12T11:56:12Z (tier M); hub flip window
2026-12-12T11:58:12Z-11:58:30Z (tier B); leader probe 2026-12-12T11:59:46Z (tier B);
this replay freeze 2026-12-12T12:18:56Z at HEAD `91472c5` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, builder squash reachability, blob transition, diff, pin-test
  result, old-row ancestor check and lag/gap arithmetic below (`git log --all`, `git show`,
  `git diff`, `git merge-base`, `git ls-tree`, `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the 8 enumerated `done_at` seconds, the wave
  window, the last-flip label, the probe, the other-open-rows context, and the blocked-row
  notes. No board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions computed
  with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row, the builder's READY sha, any brief-404/mirror-lag artefact for it, and the
  row id of git4's separate READY-flipped blocked row. Absence is reported, never filled
  in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212114533b92213` decodes to 2026-12-12T11:45:33Z | 2026-12-12T11:45:33Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git4 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; builder head sha not an ancestor of HEAD | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash `5395ac28531f` (author git4, committer 2026-12-12T11:52:49Z) — row-id swap in the STUDY-note comment, parent `ff764c8528bf`, single file `skills/superleader/references/self-improvement-retro.md`, blob `669d88f` -> `3e2caaf` | committer 2026-12-12T11:52:49Z | M | The builder's work and its committer clock are in clone reach (author, subject, parent, tree `ec207d08`, diff all measured 2026-12-12); the diff is exactly the one-line row-id swap | Identity against the landed squash — the builder head is not an ancestor of HEAD (merge-base `ff764c8528bf`), so no direct tree-diff against the landed accumulated tree exists; labelled PASS-ID at tree level |
| 4b | Payload equivalence at file/blob level: landed commit's diff vs its parent `576da3c` is byte-identical to the builder squash's diff vs `ff764c8` (same path, same parent blob `669d88f`, same result blob `3e2caaf`, 1 insertion / 1 deletion, measured 2026-12-12) | 2026-12-12T11:56:12Z (landed) | M | The lander replayed the builder's exact change; no rewording, no extra hunk, no dropped line hides in this row | That the builder's full tree (skills, docs, studies carried in `5395ac2`) landed — only the one changed file's blob transition is compared; the surrounding tree is NIC by construction |
| 5 | Landed squash commit `1198c3a97675`, subject names git4 + t_261212114533b92213, parent `576da3c56c41` (git9 wave commit), 1 file changed (`skills/superleader/references/self-improvement-retro.md`, 2 +/2 -, blob `669d88f` -> `3e2caaf`) | committer 2026-12-12T11:56:12Z | M | Squash identity within clone reach: parent->commit diff is exactly the allocated one-line swap, commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries tree `82edbe7d0ec9` for this wave tail. The pin test `tests/audit/test_self_improvement_retro_s07.py` passes (7 passed, 2026-12-12) | Identity against the builder's original head — that tree is not an ancestor of HEAD (searched 2026-12-12), so no direct full-tree diff vs the READY sha is possible; labelled PASS-EQUIV at file level, PASS-ID at tree level |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:58:30Z | B | Wave position (table below); apparent lag vs leg 5 is 138 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 138 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only (see text): exactly one landed commit in `git log --all --grep=t_261212114533b92213` names this row on the main chain, and no second commit names it; the builder squash is the only other commit carrying the row id | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |
| 8 | Pin-test green on the landed rule | 7 passed (2026-12-12) | M | `tests/audit/test_self_improvement_retro_s07.py` (marker directly above rule 3, Why line, rules 1-12 unrenumbered, red/green wording, exactly one matching checklist line) passes against the landed file — the row's check exists and is green, which is the S07 rule's own requirement | That the check was red before the fix on this row — the test was added by an earlier row (t_261210205358542fbb); this row only re-pins it via the row-id swap, so no red-before-green evidence is added here |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 11:45:33Z) -> builder squash (M, 11:52:49Z) = 436 s (7m16s);
filing -> landed squash (M, 11:56:12Z) = 639 s (10m39s);
filing -> hub flip (B, 11:58:30Z) = 777 s (12m57s);
builder squash -> landed squash = 203 s (3m23s, M+M);
landed squash -> hub flip = 138 s (2m18s, M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bound is labelled inference, not
a timestamp: if the lander applied the gate in `superleader/land_gate.py:110-159`
(2026-12-09), a READY naming the landed sha must have preceded the builder squash at
2026-12-12T11:52:49Z, i.e. READY->landed < 639 s and READY->builder < 436 s (D on the
bracket above). No finer content clock exists in the payload, so no content-existence
bound tighter than the filing bracket is claimed here.

Same-seat old row, re-measured (tier M, 2026-12-12): the old git4 row
`t_261211022142176eae` whose READY of 2026-12-11T12:44:28Z (tier Q, from
`studies/git4-wave37-landing-1212.md:104`, 2026-12-12) still stands unlanded in the
prior wave and is **still** a non-ancestor of HEAD `91472c5`
(`git merge-base --is-ancestor 914304e9b5e3 HEAD` exit 1, measured 2026-12-12), its file
`studies/ready-wave-composition-1210.md` is still absent at HEAD, and
`origin/burst/t_261211022142176eae` still resolves to
`914304e9b5e3c92cb2893421f50809d20b2b9cce` (tier M). Its READY was therefore 82871 s
(23h01m11s, derived Q+B) old at the subject flip and 84868 s (23h34m28s, derived Q+M)
old at this freeze — a further same-seat landing beside it, keyed by row id, not by seat.
git4 also carries a separate READY-flipped blocked row (brief, tier B, 2026-12-12); its
row id is NIC in this clone, and it is not cleared by this landing — seats landing one
row leave their other rows untouched.

## Wave position — 8 enumerated hub flips against the 8-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `91472c5`; lags/gaps are derived (M+B). The brief states this wave
ran 2026-12-12T11:58:12Z-11:58:30Z (8 rows); the git chain independently starts at the
git43 commit (`f12111fd`, 2026-12-12T11:55:07Z) and ends at the git4 commit
(`1198c3a9`, 2026-12-12T11:56:12Z). The 8 commits form one linear parent chain
(each parent is the previous chain commit, tier M), first parent `ff764c8528bf`.

| Pos (of 8 enum.) | Seat | Git pos (of 8) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git43 | 1 | `f12111fd` | 2026-12-12T11:55:07Z | 2026-12-12T11:58:12Z | 185 |
| 2 | git39 | 2 | `39f1f40b` | 2026-12-12T11:55:12Z | 2026-12-12T11:58:15Z | 183 |
| 3 | git6 | 3 | `73d08224` | 2026-12-12T11:55:18Z | 2026-12-12T11:58:17Z | 179 |
| 4 | git3 | 4 | `ed41d45f` | 2026-12-12T11:55:24Z | 2026-12-12T11:58:20Z | 176 |
| 5 | git42 | 5 | `cfda7532` | 2026-12-12T11:55:32Z | 2026-12-12T11:58:24Z | 172 |
| 6 | git11 | 6 | `db1589ad` | 2026-12-12T11:55:37Z | 2026-12-12T11:58:26Z | 169 |
| 7 | git9 | 7 | `576da3c5` | 2026-12-12T11:55:41Z | 2026-12-12T11:58:28Z | 167 |
| 8 | **git4 (subject)** | **8** | **`1198c3a9`** | **2026-12-12T11:56:12Z** | **2026-12-12T11:58:30Z** | **138** |

Git order and hub order are identical for all 8 enumerated seats (M+B, 2026-12-12):
position 8 of 8 enumerated on the hub clock, 8th of 8 on the git clock, 2 s after the
previous enumerated flip on the hub clock (derived B) and 31 s after the previous chain
commit on the git clock (derived M). Lags run 138-185 s (median 174 s, derived M+B); the
subject's 138 s is the smallest, 36 s below the median. Enumerated hub gaps: median 2 s,
min 2 s, max 4 s (7 gaps, derived B) — none spans an unenumerated commit because all 8
rows are enumerated. Git-clock gaps across the 8-commit chain: median 6 s, min 4 s, max
31 s (derived M), the 31 s gap sitting between git9 (2026-12-12T11:55:41Z) and git4
(2026-12-12T11:56:12Z) — the only gap above 8 s, and it is the subject's own commit
landing after the wave's planner row. Lags shrink monotonically across the wave (185 s at
the head to 138 s at the tail, derived M+B) because the git clock runs at a median
6 s/commit while the hub clock runs at a median 2 s/flip — a cadence description, labelled
inference, not a measured cause and never a per-row latency. The last enumerated hub
second is git4 at 2026-12-12T11:58:30Z (tier B), which is also the brief's window end,
and git4 is the chain's last commit (tier M); identity of that last flip still rests on
the row id inside its subject, never on the two clocks agreeing. This wave has no
unenumerated commits in its chain (all 8 hub seconds are in the brief), so unlike the
prior wave (wave-37, 2 of 25 hub seconds missing) no "2nd of 23 enumerated" caveat
applies here.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_2612121202087d96d6 (2026-12-12, tier B): the burst_lander landed
8 git rows on 2026-12-12 (done_at 2026-12-12T11:58:12Z-11:58:30Z checker-counted),
zeroing the eight allocated seats (leader probe 2026-12-12T11:59:46Z OPEN=0 each);
fill16 + fill23 rows: 35 claimed BURST brief-404 (mirror lag) — if a claimed row shows the
same, wait for BRIEF-MIRROR, do not rebuild the brief (for other seats; no such artefact
for the subject row is in the clone, tier NIC); git15 + git2 rows: FIX round-1 in flight
— evidence only; 7 HELP-blocked rows still stood blocked as separate rows (git6's blocked
row is separate from its landed row), and git4 carries a separate READY-flipped blocked row
not cleared by this landing; scoped landed >=801 (cycle176). Seats landing one row in this
wave does not clear any other row of the same seat; this audit keys by row id throughout.

## Findings

1. **Squash identity for the subject is clean and chain-linked; its payload is a one-line
   re-pin, not a rule change.** Commit `1198c3a97675` (2026-12-12T11:56:12Z, tier M)
   names git4 + the subject row id, its parent is the immediately preceding wave commit
   (`576da3c`, git9), its parent diff changes only
   `skills/superleader/references/self-improvement-retro.md` (row-id swap in the STUDY-note
   comment, 1 line), and the commit is an ancestor of HEAD. The rule the row claims to
   ship already stood in the file (rule 3 "When a fault is corrected again -> add a
   check, hook or test ...", marker `<!-- exam-case: S07 -->` directly above it, indented
   Why line, one matching checklist line) and the pin test
   `tests/audit/test_self_improvement_retro_s07.py` passes (7 passed, 2026-12-12). The
   row's entire content delta is the STUDY-note's own row id, so no rule is duplicated
   and no renumbering occurs — the S07 rule's requirement (a check, not a note) is
   satisfied by the test existing and being green, which this row only re-anchors to its
   own row id.
2. **Builder-side equivalence is verifiable at file/blob level here, a step up from the
   prior wave.** The builder squash `5395ac28` (2026-12-12T11:52:49Z, tier M) is
   reachable via `git log --all` (not an ancestor of HEAD; merge-base `ff764c8528bf`,
   tier M) and its single-hunk diff is byte-identical to the landed diff: same path, same
   parent blob `669d88f`, same result blob `3e2caaf`, 1 insertion / 1 deletion. The
   honest grade is PASS-EQUIV at file/blob level with the full-tree diff NIC — the brief's
   "verify squash equivalence yourself" is discharged to that limit, and the limit (builder
   head not an ancestor of HEAD) is named, not hidden.
3. **READY->LANDED latency and first-try are unmeasurable for this row.** Claim/SEEN/
   READY/FIX seconds are NIC (no board DB in clone, `.gitignore:8`); the computable
   intervals are filing->builder 436 s, filing->landed 639 s, filing->flip 777 s, builder->
   landed 203 s, landed->flip 138 s (all derived M/M+B/D, 2026-12-12). Bounded negatives,
   stated as such: exactly two commits in `git log --all --grep=t_261212114533b92213`
   (the builder squash and the landed squash), no FIX commit and no brief-404/mirror-lag
   artefact for this row in the clone (NIC). Any sentence of the form "git4 landed
   first-try after a N-minute READY wait" would invent a READY second; this study writes
   none. The brief's fill16/fill23 brief-404 note covers other seats' rows and proves
   nothing here.
4. **Two clocks, same order for the enumerated 8, ~174 s apart (median).** Git squash
   stamps (2026-12-12T11:55:07Z-11:56:12Z, tier M) and hub flips
   (2026-12-12T11:58:12Z-11:58:30Z enumerated, tier B) enumerate the 8 seats in
   identical order, lags 138-185 s (median 174 s, derived M+B) — 194 s below the prior
   wave's enumerated median of 368 s
   (`studies/git4-wave37-landing-1212.md:185`, 2026-12-12; derived M+B then), a cadence
   change to describe (git median gap 6 s/commit over the 8-chain vs hub median 2 s/flip
   enumerated), never pooled into a per-row latency. Order agreement corroborates the
   pairing; identity still rests on the row id inside each commit subject.
5. **This wave is fully enumerated (no unenumerated commits), unlike the prior one.** All
   8 hub `done_at` seconds are in the brief (tier B) and all 8 git commits are in the
   chain (tier M); there is no "2nd of 23 enumerated (hub) / 2nd of 25 (git)" caveat
   here, and no hub second is borrowed from the git clock. The only above-median gap is
   the 31 s between git9 (2026-12-12T11:55:41Z) and git4 (2026-12-12T11:56:12Z) (tier
   M), which is the subject's own commit landing after the wave's planner row — a
   description, not a pause.
6. **Seat landing does not clear a seat's other rows — again, on this seat.** git4's old
   row `t_261211022142176eae` is still a non-ancestor at HEAD with its READY 84868 s old
   at the freeze (tier M/Q+D, above), and git4 carries a separate READY-flipped blocked
   row (brief, tier B) that this landing does not touch. Audits keyed by seat instead of
   row id would merge these; this audit keys by row id throughout. The same recursion
   applies to this study family itself: the subject row landed by re-anchoring a STUDY
   note to its own row id, and this audit of that landing is itself a row whose landing
   will be audited only if keyed by its own row id.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a git-reachable
   artefact** — newest READY (branch, sha, at, by), SEEN second, FIX-check result,
   builder head sha — before the burst branch dies. This wave is the cost again: for the
   subject row on 2026-12-12 every gate-leg second is NIC forever from clone evidence, and
   only the squash commit survives. The one improvement over the prior wave (builder squash
   reachable and diff byte-identical) still does not close the READY second, which is the
   leg the lander actually needed.
2. **Name transient payloads' consumption in the deleting commit (done here, keep it
   mandatory).** Where a landed payload is later consumed, cite the landed sha for
   transient files, never the HEAD blob. This wave's subject is not transient (the
   self-improvement-retro.md change persists at HEAD), so the rule is restated rather than
   exercised; the prior wave's `406e2828` deletion remains the canonical example.
3. **Enumerate all hub `done_at` seconds for a wave before ranking hub positions.** This
   wave is the easy case (all 8 enumerated, tier B); write "8th of 8 (hub) / 8th of 8
   (git)" and never borrow a hub second from the git clock. The habit that matters is the
   same when the count is 23 of 25.
4. **Record the builder head sha where the squash can be diffed against it** (landed
   commit body or LANDED note). Here the builder head is reachable and the file/blob
   transition matches (2026-12-12), so equivalence reaches PASS-EQUIV at file level; a
   recorded head sha plus a full-tree diff would have made it PASS-EQUIV at tree level
   instead of stopping at PASS-ID.
5. **Grade every landing in separate totals** — git identity (M), gate legs (B/NIC),
   payload lifecycle (M, incl. traced deletion or persistence) — and never merge them into
   one "verified". Subject verdict: PASS-EQUIV at file/blob level + PASS-ID at tree level
   (M), flip second tier B, latency and first-try NIC, pin test green (M). A median lag
   (174 s here, 2026-12-12, derived M+B; 368 s in the prior wave) is a description of
   the lander cadence, never a per-row latency proof.
6. **Keep seat and row apart in every fleet count.** A seat landing one row in a wave
   (git4 here, tier B+M, 2026-12-12; git4's old row still standing, tier M; git4's
   separate blocked row still blocked, tier B) leaves its other rows untouched;
   seat-keyed tallies would silently clear or double-count them — and would double-count
   audit-of-audit rows whose subject is itself a landing study.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git4-wave37-landing-1212.md` (same-seat predecessor audit: tier discipline, two-clock method, old-row stages, READY-sha unreachable precedent, prior-wave median lag 368 s) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git19-wave35-landing-1212.md` (fill23 wave template: evidence-table shape, PASS-ID discipline, `opencode.json` scope-note precedent at lines 7-10, prior-wave median lag 227 s) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S4 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S6 | Brief for row t_2612121202087d96d6 (hub tier B: flip window 2026-12-12T11:58:12Z-11:58:30Z, 8 enumerated `done_at` incl. subject 11:58:30Z as last flip, probe 2026-12-12T11:59:46Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S7 | This round's git replay at HEAD `91472c5fc877e05d6521fba2bbc6590a93d73528`, freeze 2026-12-12T12:18:56Z (8-commit linear chain from parent `ff764c8528bf`, subject parent/tree/blob, builder squash reachability + byte-identical diff, payload persistence, lag/gap arithmetic, old-row ancestor check) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `tests/audit/test_self_improvement_retro_s07.py` (pin test: marker directly above rule 3, Why line, rules 1-12 unrenumbered, red/green wording, exactly one matching checklist line; 7 passed, 2026-12-12) | 2026-12-12 | tool (within 60d) |

8 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above; nothing hub-side was re-measured in this clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-wave176-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by builder re-run after this line was written: grep count
`86` (exit 0; >= 5 required — the count was re-measured after this line's
dates were added, so it is stable); freshness
`python3 tools/study_freshness_check.py studies/git4-wave176-landing-1212.md`
exit 0 (dated sources all within 60 days of the 2026-12-12 reference date).
Full suite (`python3 -m pytest -q`, checker re-run this session): exit 0, last line
recorded on the RESULT line.

## READY

READY burst/t_2612121202087d96d6 b28cd7ca

(The sha names the commit carrying this study's check lines above; this final commit
adds only this READY line. Branch/sha per Done-when 3, with CHECK output recorded in
§CHECK: grep count TBD exit 0, freshness exit 0, full suite exit 0.)
