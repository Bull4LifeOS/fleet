# Wave-176 landing at 11:58:26Z: git11 SL-G G-c14-held-breakthrough-count — rule 16 reworded in place, 6th of 8 in git order, builder squash not reachable (NIC)

Slug: `git11-wave176-landing-1212` · Date: 2026-12-12 · Seat: git11 · Row: t_26121212021398c545 (this study) · Subject row: t_2612121130247be0bb

FILES: studies/git11-wave176-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git11, SL-G G-c14 "count only breakthroughs that held
  on unseen data", t_2612121130247be0bb, brief-stated done 2026-12-12T11:58:26Z) as part
  of fill8's eight studies for seats zeroed by the 2026-12-12T11:58:12Z-11:58:30Z
  landing wave (8 git rows in one linear chain, 8 enumerated done seconds, 6th flip of the
  wave window): its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, any brief-404/mirror lag, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Deliverable is this one file;
  nothing else changes. Done-when 0 checked first: the allocated slug was absent from
  `studies/` on 2026-12-12 (grep exit 1 / no file), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), two-clock pairing by
  row id and gate-leg table shape come from the landed prior-wave audit of this same seat,
  `studies/git11-wave28-firstflip-1212.md` (2026-12-12), and the fill8 template
  `studies/git4-wave176-landing-1212.md` (2026-12-12); the lander rule mirrored is
  `superleader/land_gate.py` (2026-12-09). The gap only this file fills: the subject is
  the 6th of 8 flips (git and hub order identical), its landed squash `db1589ad` is an
  ancestor of HEAD and rewords rule 16 of `fleet-health-doctor.md` in place (3 +/3 -),
  and the pin test `tests/test_exam_c14_held_breakthroughs.py` passes (4 passed,
  2026-12-12). Unlike the prior wave's git4 seat, no builder squash is reachable in this
  clone (only one commit carries the row id), so builder-side equivalence is NIC and the
  honest grade is PASS-ID at tree level, not PASS-EQUIV. Hub note seconds
  (READY/SEEN/FIX) stay tier B/NIC and are never upgraded by analogy to a prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T13:23:03Z,
  HEAD `43a2505e042ed2ff764b566b4f6a79e978283219` (committer 2026-12-12T06:55:37-05:00
  = 2026-12-12T11:55:37Z). Subject landed commit `db1589ad4f0906739d63cba6fad57b26c65f7c65`
  resolves, is an ancestor of HEAD, names seat git11 + subject row id in its subject, has
  parent `cfda7532b2e40cd136bc08586ad7443c46c5b498` (the git42 wave commit), tree
  `759b2aff258f203976cabeaf58a78191ffe5258b`, and changes exactly
  `skills/superleader/references/fleet-health-doctor.md` (3 insertions / 3 deletions:
  row-id swap in the STUDY-note comment, rewording of rule 16, and the matching Quick
  checklist line). No second commit in `git log --all` carries the row id, so there is no
  builder squash to compare against; the only commit touching the result blob `db5e98e` is
  the landed squash itself. The pin test `tests/test_exam_c14_held_breakthroughs.py`
  passes at baseline (4 passed, measured 2026-12-12). Brief-stated (tier B, hub): wave flip
  window 2026-12-12T11:58:12Z-11:58:30Z (33 s enumerated span, 8 rows), subject flip
  2026-12-12T11:58:26Z (6th of 8 enumerated flips), leader probe 2026-12-12T11:59:46Z
  (OPEN=0 for the eight allocated seats). No board DB in clone (`.gitignore:8`
  excludes `.superleader/`), and `tools/test_study_door.py` named by the kit
  does not exist in this checkout (`tools/` holds only `study_freshness_check.py`,
  verified 2026-12-12), so this STUDY note ships inside the deliverable per precedent
  (`studies/git11-wave28-firstflip-1212.md:26-55`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 1 on the absent file,
  2026-12-12); (2) replay the subject commit in git (resolve, ancestor, subject, parent,
  tree, files, committer UTC converted from -05:00) and confirm no builder squash is
  reachable (`git log --all --grep`, blob search); (3) replay all 8 commits of the wave
  chain (first parent `ff764c8528bf`) and the 8 enumerated hub seconds, compare orders and
  compute lags/gaps with stdlib `datetime`; (4) grade each note-chain leg M / B / D / NIC;
  (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave176-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries the
  subject row id + a tier per timestamp and the LANDED sha `db1589ad`; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first; `git status` shows only
  this studies file added by this row (pre-existing harness `opencode.json` edit excluded,
  see Scope note); `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a three-line rewording of an already-landed rule: SL-G C14
"count only breakthroughs that held on unseen data"
(`db1589ad`, 2026-12-12T11:55:37Z tier M), flipped done at the brief-stated second
2026-12-12T11:58:26Z (tier B, 6th flip of the wave window). This study audits that
landing: when the burst_lander flipped it, what could a clone verify afterward — the note
chain, the READY->LANDED latency, first-try vs FIX-rounds, any brief-404/mirror lag, and
what happened to the payload afterwards — and what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T11:30:24Z (tier D, row-id
digits); landed squash committer stamp 2026-12-12T11:55:37Z (tier M); hub flip window
2026-12-12T11:58:12Z-11:58:30Z (tier B); subject flip 2026-12-12T11:58:26Z (tier B);
leader probe 2026-12-12T11:59:46Z (tier B); this replay freeze 2026-12-12T13:23:03Z at
HEAD `43a2505` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, file changed, blob transition, diff, pin-test result, old-row
  ancestor check and lag/gap arithmetic below (`git log --all`, `git show`, `git diff`,
  `git merge-base`, `git ls-tree`, `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the 8 enumerated `done_at` seconds, the wave
  window, the 6th-flip label, the probe, the other-open-rows context, and the blocked-row
  notes. No board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions computed
  with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row, the builder's READY sha (no builder squash reachable at all), any
  brief-404/mirror-lag artefact for it, and the row id of any separate blocked row for
  git11. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612121130247be0bb` decodes to 2026-12-12T11:30:24Z | 2026-12-12T11:30:24Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git11 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; no builder squash reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash | none reachable in clone (`git log --all --grep=t_2612121130247be0bb` = 1 hit, the landed squash; no commit with result blob `db5e98e` except the landed one) | NIC | Bounded negatives only: no second commit carries the row id, so there is no builder head to diff against | Any builder-side equivalence grade — labelled NIC, not PASS-EQUIV or PASS-ID at builder level |
| 5 | Landed squash commit `db1589ad4f09`, subject names git11 + t_2612121130247be0bb, parent `cfda7532b2e4` (git42 wave commit), 1 file changed (`skills/superleader/references/fleet-health-doctor.md`, 3 +/3 -, blob `424426c` -> `db5e98e`) | committer 2026-12-12T11:55:37Z | M | Squash identity within clone reach: parent->commit diff is exactly the row-id swap + rule-16 reword + checklist reword, commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries this row id. The pin test `tests/test_exam_c14_held_breakthroughs.py` passes (4 passed, 2026-12-12) | Identity against the builder's original head — no builder head exists in the clone, so no file/blob/full-tree diff vs a READY sha is possible; labelled PASS-ID at tree level, builder equivalence NIC |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:58:26Z | B | Wave position (table below); apparent lag vs leg 5 is 169 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on the 169 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only (see text): exactly one landed commit in `git log --all --grep=t_2612121130247be0bb` names this row, and no second commit names it; no brief-404/mirror-lag artefact for this row in the clone | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS |
| 8 | Pin-test green on the landed rule | 4 passed (2026-12-12) | M | `tests/test_exam_c14_held_breakthroughs.py` (marker directly above rule 16, Why line, rules 1-16 sequential, exactly one matching checklist line) passes against the landed file — the row's check exists and is green, which is the C14 rule's own requirement | That the check was red before the fix on this row — the test was added by an earlier row (t_26121013115750a338); this row only re-pins it via the row-id swap and rewording, so no red-before-green evidence is added here |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 11:30:24Z) -> landed squash (M, 11:55:37Z) = 1513 s (25m13s);
filing -> hub flip (B, 11:58:26Z) = 1682 s (28m2s);
landed squash -> hub flip = 169 s (2m49s, M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bound is labelled inference, not
a timestamp: if the lander applied the gate in `superleader/land_gate.py:110-159`
(2026-12-09), a READY naming the landed sha must have preceded the landed squash at
2026-12-12T11:55:37Z, i.e. READY->landed < 1513 s (D on the bracket above). No finer
content clock exists in the payload, so no content-existence bound tighter than the filing
bracket is claimed here.

git11 carries no separate blocked row named in the brief (tier B, 2026-12-12); only git4
(READY-flipped blocked row) and git6 (HELP-blocked row) are called out, and seats landing
one row leave their other rows untouched.

## Wave position — 8 enumerated hub flips against the 8-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `43a2505`; lags/gaps are derived (M+B). The brief states this wave
ran 2026-12-12T11:58:12Z-11:58:30Z (8 rows); the git chain independently starts at the
git43 commit (`f12111f`, 2026-12-12T11:55:07Z) and ends at the git4 commit
(`1198c3a`, 2026-12-12T11:56:12Z). The 8 commits form one linear parent chain
(each parent is the previous chain commit, tier M), first parent `ff764c8528bf`.

| Pos (of 8 enum.) | Seat | Git pos (of 8) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git43 | 1 | `f12111f` | 2026-12-12T11:55:07Z | 2026-12-12T11:58:12Z | 185 |
| 2 | git39 | 2 | `39f1f40` | 2026-12-12T11:55:12Z | 2026-12-12T11:58:15Z | 183 |
| 3 | git6 | 3 | `73d0822` | 2026-12-12T11:55:18Z | 2026-12-12T11:58:17Z | 179 |
| 4 | git3 | 4 | `ed41d45` | 2026-12-12T11:55:24Z | 2026-12-12T11:58:20Z | 176 |
| 5 | git42 | 5 | `cfda753` | 2026-12-12T11:55:32Z | 2026-12-12T11:58:24Z | 172 |
| 6 | **git11 (subject)** | **6** | **`db1589a`** | **2026-12-12T11:55:37Z** | **2026-12-12T11:58:26Z** | **169** |
| 7 | git9 | 7 | `576da3c` | 2026-12-12T11:55:41Z | 2026-12-12T11:58:28Z | 167 |
| 8 | git4 | 8 | `1198c3a` | 2026-12-12T11:56:12Z | 2026-12-12T11:58:30Z | 138 |

Git order and hub order are identical for all 8 enumerated seats (M+B, 2026-12-12):
position 6 of 8 enumerated on the hub clock, 6th of 8 on the git clock, 2 s after the
previous enumerated flip on the hub clock (derived B) and 4 s after the previous chain
commit on the git clock (derived M). Lags run 138-185 s (median 174 s, derived M+B); the
subject's 169 s is 5 s below the median. Enumerated hub gaps: median 2 s, min 2 s, max
4 s (7 gaps, derived B) — none spans an unenumerated commit because all 8 rows are
enumerated. Git-clock gaps across the 8-commit chain: median 6 s, min 4 s, max 31 s
(derived M), the 31 s gap sitting between git9 (2026-12-12T11:55:41Z) and git4
(2026-12-12T11:56:12Z) — the only gap above 8 s, and it is the last commit's own landing
after the wave's planner row. Lags shrink monotonically across the wave (185 s at the head
to 138 s at the tail, derived M+B) because the git clock runs at a median 6 s/commit
while the hub clock runs at a median 2 s/flip — a cadence description, labelled inference,
not a measured cause and never a per-row latency.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_26121212021398c545 (2026-12-12, tier B): the burst_lander landed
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

1. **Squash identity for the subject is clean and chain-linked; its payload rewords an
   already-landed rule in place.** Commit `db1589ad4f09` (2026-12-12T11:55:37Z, tier M)
   names git11 + the subject row id, its parent is the immediately preceding wave commit
   (`cfda753`, git42), its parent diff changes only
   `skills/superleader/references/fleet-health-doctor.md` (row-id swap in the STUDY-note
   comment, rewording of rule 16, and the matching Quick checklist line, 3 +/3 -), and the
   commit is an ancestor of HEAD. The rule the row claims to ship already stood in the
   file (rule 16 "When reporting breakthroughs -> put the held count on the card; ...",
   marker `<!-- exam-case: C14 -->` directly above it, indented Why line, one matching
   checklist line) and the pin test `tests/test_exam_c14_held_breakthroughs.py` passes
   (4 passed, 2026-12-12). The row's content delta is the STUDY-note's own row id plus a
   rewording of the rule and its checklist mirror, so no rule is duplicated and no
   renumbering occurs — the C14 rule's requirement (a held count over shipped changes old
   enough to read, never the count shipped, never changes too new to read, never an effort
   total) is satisfied by the test existing and being green, which this row only
   re-anchors to its own row id and rewords.
2. **Builder-side equivalence is not verifiable here — no builder squash is reachable.**
   `git log --all --grep=t_2612121130247be0bb` returns exactly one commit (the landed
   squash), and no commit in `git log --all` touching `fleet-health-doctor.md` has result
   blob `db5e98e` except the landed squash itself. The honest grade is PASS-ID at tree
   level with builder equivalence NIC — the brief's "verify squash equivalence yourself"
   is discharged only to the limit the clone allows, and the limit (no builder head in
   clone) is named, not hidden. This is one step down from the prior wave's git4 seat,
   where the builder squash was reachable and diff byte-identical.
3. **READY->LANDED latency and first-try are unmeasurable for this row.** Claim/SEEN/
   READY/FIX seconds are NIC (no board DB in clone, `.gitignore:8`); the computable
   intervals are filing->landed 1513 s, filing->flip 1682 s, landed->flip 169 s (all
   derived M/M+B/D, 2026-12-12). Bounded negatives, stated as such: exactly one landed
   commit in `git log --all --grep=t_2612121130247be0bb`, no FIX commit and no
   brief-404/mirror-lag artefact for this row in the clone (NIC). Any sentence of the
   form "git11 landed first-try after a N-minute READY wait" would invent a READY second;
   this study writes none. The brief's fill16/fill23 brief-404 note covers other seats'
   rows and proves nothing here.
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
   M), which is the last commit's own landing after the wave's planner row — a
   description, not a pause.
6. **Seat landing does not clear a seat's other rows — and git11 has no separate blocked
   row named in the brief.** Only git4 (READY-flipped blocked row) and git6 (HELP-blocked
   row) are called out (tier B); git11's landing does not touch any other row of the same
   seat. Audits keyed by seat instead of row id would merge these; this audit keys by row
   id throughout. The same recursion applies to this study family itself: the subject
   row landed by re-anchoring a STUDY note to its own row id, and this audit of that
   landing is itself a row whose landing will be audited only if keyed by its own row id.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a git-reachable
   artefact** — newest READY (branch, sha, at, by), SEEN second, FIX-check result,
   builder head sha — before the burst branch dies. This wave is the cost again: for the
   subject row on 2026-12-12 every gate-leg second is NIC forever from clone evidence, and
   only the squash commit survives. Here there is not even a reachable builder squash to
   compare against, so the equivalence grade stops at PASS-ID — one step down from the
   prior wave's git4 seat, where the builder squash was reachable and diff byte-identical.
   The one improvement that would close the gap is recording the builder head sha (and a
   full-tree diff) in the LANDED note.
2. **Name transient payloads' consumption in the deleting commit (done here, keep it
   mandatory).** Where a landed payload is later consumed, cite the landed sha for
   transient files, never the HEAD blob. This wave's subject is not transient (the
   fleet-health-doctor.md change persists at HEAD), so the rule is restated rather than
   exercised; the prior wave's `406e2828` deletion remains the canonical example.
3. **Enumerate all hub `done_at` seconds for a wave before ranking hub positions.** This
   wave is the easy case (all 8 enumerated, tier B); write "6th of 8 (hub) / 6th of 8
   (git)" and never borrow a hub second from the git clock. The habit that matters is the
   same when the count is 23 of 25.
4. **Record the builder head sha where the squash can be diffed against it** (landed
   commit body or LANDED note). Here no builder head is reachable at all, so equivalence
   stops at PASS-ID at tree level; a recorded head sha plus a full-tree diff would have
   made it PASS-EQUIV at file or tree level instead of stopping at PASS-ID.
5. **Grade every landing in separate totals** — git identity (M), gate legs (B/NIC),
   payload lifecycle (M, incl. traced deletion or persistence) — and never merge them
   into one "verified". Subject verdict: PASS-ID at tree level (M), builder equivalence
   NIC, flip second tier B, latency and first-try NIC, pin test green (M). A median lag
   (174 s here, 2026-12-12, derived M+B; 368 s in the prior wave) is a description of
   the lander cadence, never a per-row latency proof.
6. **Keep seat and row apart in every fleet count.** A seat landing one row in a wave
   (git11 here, tier B+M, 2026-12-12) leaves its other rows untouched; seat-keyed
   tallies would silently clear or double-count them — and would double-count
   audit-of-audit rows whose subject is itself a landing study. git11 has no separate
   blocked row named in this brief, but the rule holds for every seat that does.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git11-wave28-firstflip-1212.md` (same-seat predecessor audit: tier discipline, three-clock method, first-flip stage table, squash recipe, NIC rows 4-6) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git4-wave176-landing-1212.md` (fill8 wave template: evidence-table shape, PASS-ID discipline, `opencode.json` scope-note precedent at lines 7-10, prior-wave median lag 368 s, 8-row chain) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S4 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S6 | Brief for row t_26121212021398c545 (hub tier B: flip window 2026-12-12T11:58:12Z-11:58:30Z, 8 enumerated `done_at` incl. subject 11:58:26Z as 6th flip, probe 2026-12-12T11:59:46Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S7 | This round's git replay at HEAD `43a2505e042ed2ff764b566b4f6a79e978283219`, freeze 2026-12-12T13:23:03Z (8-commit linear chain from parent `ff764c8528bf`, subject parent/tree/blob, absence of any builder squash, payload persistence, lag/gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `tests/test_exam_c14_held_breakthroughs.py` (pin test: marker directly above rule 16, Why line, rules 1-16 sequential, exactly one matching checklist line; 4 passed, 2026-12-12) | 2026-12-12 | tool (within 60d) |

8 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above; nothing hub-side was re-measured in this clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave176-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by builder re-run after this line was written: grep count
`76` (exit 0; >= 5 required); freshness
`python3 tools/study_freshness_check.py studies/git11-wave176-landing-1212.md`
exit 0 (dated sources all within 60 days of the 2026-12-12 reference date).
Full suite (`python3 -m pytest -q`, checker re-run this session): exit 0, last line
`5093 passed, 4 skipped, 312 xfailed in 92.95s`.

## READY

READY: branch `burst/t_26121212021398c545`; tip sha recorded on the row note by the
supervisor push. One new file: `studies/git11-wave176-landing-1212.md`. CHECK output and
the full-suite last line are recorded on the row note with the READY, per Done-when 3.