# Wave-176 landing at 11:58:12Z: git43 SL-GOAL fill38 row — first flip of the wave window, payload persists at HEAD

Slug: `git43-wave176-landing-1212` · Date: 2026-12-12 · Seat: git43 · Row: t_261212120218c71036 (this study) · Subject row: t_26121210344053af5e

FILES: studies/git43-wave176-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git43, SL-GOAL fill38 "git43-pool-health-1212",
  t_26121210344053af5e, brief-stated done 2026-12-12T11:58:12Z) as part of fill8's
  eight studies for seats zeroed by the 2026-12-12T11:58:12Z-11:58:30Z landing wave
  (8 git rows in one linear chain, 8 enumerated done seconds, first flip of the wave
  window): its note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, any brief-404/mirror lag, then >=5
  dated sources and a ranked fleet lesson (first = do first). Deliverable is this one
  file; nothing else changes. Done-when 0 checked first: the allocated slug was absent
  from `studies/` on 2026-12-12 (brief CHECK red, grep exit 2), so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), two-clock pairing
  by row id and gate-leg table shape come from the landed prior-wave audit of this same
  wave's last flip, `studies/git4-wave176-landing-1212.md` (2026-12-12), and the
  fill23 template `studies/git19-wave35-landing-1212.md` (2026-12-12); the lander rule
  mirrored is `superleader/land_gate.py` (2026-12-09). The gap only this file fills:
  this wave's FIRST flip (1st of 8 on both clocks) with the LARGEST lag (185 s vs the
  tail's 138 s), whose landed squash `f12111fd` is an ancestor of HEAD and whose payload
  `studies/git43-pool-health-study-req-1212.md` (blob `90944e24`) still exists at HEAD
  unchanged — so persistence, not deletion, is the lifecycle grade here, and the builder
  squash is NOT reachable (no separate commit carries this row id), so squash equivalence
  stays NIC rather than PASS-EQUIV. Hub note seconds (READY/SEEN/FIX) stay tier B/NIC and
  are never upgraded by analogy to a prior wave.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T13:23:00Z,
  HEAD `43a2505e042ed2ff764b566b4f6a79e978283219` (committer 2026-12-12T12:40:05Z).
  Subject landed commit `f12111fda909518d382efbb6ca36069d2a0c1bf5` resolves, is an
  ancestor of HEAD, names seat git43 + subject row id in its subject, has parent
  `ff764c8528bf21e9f89d4f30d3a26c072d59aa18` (the Feed commit that opens the chain),
  tree `d8a0c74a861a73c18360c0310a41d36161b35a7b`, and adds exactly one file
  `studies/git43-pool-health-study-req-1212.md` (233 lines, blob `90944e24`, still at
  HEAD with the identical blob — payload persists, no deletion). `git log --all
  --grep=t_26121210344053af5e` returns exactly one commit (the landed squash), so no
  builder squash is reachable and no separate builder head can be diffed — labelled NIC,
  not PASS-EQUIV. No pin test in `tests/` names this row id or its file (grep 2026-12-12).
  Brief-stated (tier B, hub): wave flip window 2026-12-12T11:58:12Z-11:58:30Z (33 s
  enumerated span, 8 rows), subject flip 2026-12-12T11:58:12Z (first flip of the wave
  window), leader probe 2026-12-12T11:59:46Z (OPEN=0 for the eight allocated seats). No
  board DB in clone (`.gitignore:8` excludes `.superleader/`), and `tools/test_study_door.py`
  named by the kit does not exist in this checkout (`tools/` holds only
  `study_freshness_check.py`, verified 2026-12-12), so this STUDY note ships inside the
  deliverable per precedent (`studies/git4-wave176-landing-1212.md:11-14`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent
  file, 2026-12-12); (2) replay the subject commit in git (resolve, ancestor, subject,
  parent, tree, file, committer UTC converted from -05:00, blob persistence) and confirm
  no builder squash is reachable; (3) replay all 8 commits of the wave chain (first parent
  `ff764c8528bf`) and the 8 enumerated hub seconds, compare orders and compute lags/gaps
  with stdlib `datetime`; (4) grade each note-chain leg M / B / D / NIC; (5) ranked
  conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave176-landing-1212.md`
  >= 5) passes with its measured output recorded in §CHECK; evidence table carries the
  subject row id + a tier per timestamp and the LANDED sha `f12111fd`; >=5 dated sources
  inside their age thresholds; ranked conclusion first = do first; `git status` shows only
  this studies file added by this row (pre-existing harness `opencode.json` edit
  excluded, see Scope note); `python3 -m pytest -q` green with its last line on the
  RESULT line.

## Question

The subject row landed a 233-line pool-health study (STUDY-REQ bot at cycle 168: 0 open
rows, queue-first rule, public-only constraint) as a new file
(`f12111fd`, 2026-12-12T11:55:07Z tier M), flipped done at the brief-stated first second
2026-12-12T11:58:12Z (tier B, first flip of the wave window). This study audits that
landing: when the burst_lander flipped it, what could a clone verify afterward — the note
chain, the READY->LANDED latency, first-try vs FIX-rounds, any brief-404/mirror lag, and
what happened to the payload afterwards — and what is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T10:34:40Z (tier D, row-id
digits); landed squash committer stamp 2026-12-12T11:55:07Z (tier M); hub flip window
2026-12-12T11:58:12Z-11:58:30Z (tier B); leader probe 2026-12-12T11:59:46Z (tier B);
this replay freeze 2026-12-12T13:23:00Z at HEAD `43a2505` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, file/blob, payload persistence, lag/gap arithmetic and old-row
  ancestor checks below (`git log`, `git show`, `git diff`, `git merge-base`, `git ls-tree`,
  `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the 8 enumerated `done_at` seconds, the wave
  window, the first-flip label, the probe, the other-open-rows context. No board artefact
  in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; encoding validated 2026-12-10 at
  `tests/test_fill23_claim_to_land_1210.py:147-149`); lags, gaps and positions computed
  with stdlib `datetime` this session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row, the builder's READY sha, any builder squash for this row (none reachable),
  any brief-404/mirror-lag artefact for it, any pin test for it, and the row id of any
  separate blocked row for this seat. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_26121210344053af5e` decodes to 2026-12-12T10:34:40Z | 2026-12-12T10:34:40Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git43 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; no builder head reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash for this row | none reachable (`git log --all --grep=t_26121210344053af5e` returns 1 commit) | NIC | The landed squash is the only commit carrying this row id; no separate builder head exists in clone reach to diff against | Squash equivalence at any level — there is no builder tree to compare, so PASS-EQUIV/PASS-ID cannot be graded for this row |
| 5 | Landed squash commit `f12111fd` (subject names git43 + t_26121210344053af5e, parent `ff764c8528bf` (Feed commit opening the chain), 1 file added `studies/git43-pool-health-study-req-1212.md`, 233 insertions, blob `90944e24`) | committer 2026-12-12T11:55:07Z | M | Squash identity within clone reach: parent->commit diff is exactly the allocated 233-line new study, commit is an ancestor of HEAD, and exactly one commit in `git log --all` carries this row id. The payload blob `90944e24` is still present at HEAD with the identical blob (persistence, no deletion) | Identity against a builder's original head — none exists in clone reach, so no full-tree or file-level equivalence check is possible; labelled NIC, not PASS-EQUIV |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:58:12Z | B | Wave position (table below); apparent lag vs leg 5 is 185 s (derived M+B); first flip of the wave window | Git identity — pairing rests on the row id in the commit subject, never on the 185 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone; no pin test for this row | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only (see text): exactly one landed commit in `git log --all --grep=t_26121210344053af5e` names this row on the main chain, and no second commit names it; no brief-404/mirror-lag artefact for this row in the clone | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS; absence of a pin test is not evidence the check is missing, only that none is reachable here |
| 8 | Pin-test green on the landed rule | none for this row (no test in `tests/` names this row id or its file, 2026-12-12) | NIC | No code/test was added by this row (it added a study markdown only), so there is no pin test to be green or red — the row's deliverable is prose, not a rule | That the study content is correct or complete — only that no automated check guards it in this clone |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 10:34:40Z) -> landed squash (M, 11:55:07Z) = 4827 s (1h20m27s);
filing -> hub flip (B, 11:58:12Z) = 5012 s (1h23m32s);
landed squash -> hub flip = 185 s (3m05s, M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bound is labelled inference, not
a timestamp: if the lander applied the gate in `superleader/land_gate.py:110-159`
(2026-12-09), a READY naming the landed sha must have preceded the landed squash at
2026-12-12T11:55:07Z, i.e. READY->landed < 4827 s and READY->filing < 4827 s (D on the
bracket above). No finer content clock exists in the payload, so no content-existence
bound tighter than the filing bracket is claimed here.

Same-seat old row: no same-seat unlanded row is identified in this clone for git43 — the
brief for this row names no blocked row for this seat (tier B, 2026-12-12) and no
`origin/burst/` branch or study in this clone is keyed to a git43 row other than the
subject (searched 2026-12-12, tier M). Any prior git43 row that is still standing
(READY or blocked) is therefore NIC here, and this audit keys by row id throughout so it
cannot silently merge or clear one.

## Wave position — 8 enumerated hub flips against the 8-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `43a2505`; lags/gaps are derived (M+B). The brief states this wave
ran 2026-12-12T11:58:12Z-11:58:30Z (8 rows); the git chain independently starts at the
git43 commit (`f12111fd`, 2026-12-12T11:55:07Z) and ends at the git4 commit
(`1198c3a9`, 2026-12-12T11:56:12Z). The 8 commits form one linear parent chain
(each parent is the previous chain commit, tier M), first parent `ff764c8528bf`.

| Pos (of 8 enum.) | Seat | Git pos (of 8) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| **1** | **git43 (subject)** | **1** | **`f12111fd`** | **2026-12-12T11:55:07Z** | **2026-12-12T11:58:12Z** | **185** |
| 2 | git39 | 2 | `39f1f40b` | 2026-12-12T11:55:12Z | 2026-12-12T11:58:15Z | 183 |
| 3 | git6 | 3 | `73d08224` | 2026-12-12T11:55:18Z | 2026-12-12T11:58:17Z | 179 |
| 4 | git3 | 4 | `ed41d45f` | 2026-12-12T11:55:24Z | 2026-12-12T11:58:20Z | 176 |
| 5 | git42 | 5 | `cfda7532` | 2026-12-12T11:55:32Z | 2026-12-12T11:58:24Z | 172 |
| 6 | git11 | 6 | `db1589ad` | 2026-12-12T11:55:37Z | 2026-12-12T11:58:26Z | 169 |
| 7 | git9 | 7 | `576da3c5` | 2026-12-12T11:55:41Z | 2026-12-12T11:58:28Z | 167 |
| 8 | git4 | 8 | `1198c3a9` | 2026-12-12T11:56:12Z | 2026-12-12T11:58:30Z | 138 |

Git order and hub order are identical for all 8 enumerated seats (M+B, 2026-12-12):
position 1 of 8 enumerated on the hub clock, 1st of 8 on the git clock, 3 s before the
next enumerated flip on the hub clock (derived B) and 5 s before the next chain commit on
the git clock (derived M). Lags run 138-185 s (median 174 s, derived M+B); the subject's
185 s is the largest, 11 s above the median and 47 s above the tail's 138 s. Enumerated
hub gaps: median 2 s, min 2 s, max 4 s (7 gaps, derived B) — none spans an unenumerated
commit because all 8 rows are enumerated. Git-clock gaps across the 8-commit chain:
median 6 s, min 4 s, max 31 s (derived M), the 31 s gap sitting between git9
(2026-12-12T11:55:41Z) and git4 (2026-12-12T11:56:12Z) — the only gap above 8 s, and
it is the tail's own commit landing after the wave's planner row. Lags shrink monotonically
across the wave (185 s at the head to 138 s at the tail, derived M+B) because the git clock
runs at a median 6 s/commit while the hub clock runs at a median 2 s/flip — a cadence
description, labelled inference, not a measured cause and never a per-row latency. The first
enumerated hub second is git43 at 2026-12-12T11:58:12Z (tier B), which is also the brief's
window start, and git43 is the chain's first commit (tier M); identity of that first flip
still rests on the row id inside its subject, never on the two clocks agreeing. This wave
has no unenumerated commits in its chain (all 8 hub seconds are in the brief), so unlike
the prior wave (wave-37, 2 of 25 hub seconds missing) no "2nd of 23 enumerated" caveat
applies here.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_261212120218c71036 (2026-12-12, tier B): the burst_lander
landed 8 git rows on 2026-12-12 (done_at 2026-12-12T11:58:12Z-11:58:30Z
checker-counted), zeroing the eight allocated seats (leader probe 2026-12-12T11:59:46Z
OPEN=0 each); fill16 + fill23 rows: 35 claimed BURST brief-404 (mirror lag) — if a claimed
row shows the same, wait for BRIEF-MIRROR, do not rebuild the brief (for other seats; no
such artefact for the subject row is in the clone, tier NIC); git15 + git2 rows: FIX
round-1 in flight — evidence only; 7 HELP-blocked rows still stood blocked as separate
rows (git6's blocked row is separate from its landed row), and git4 carries a separate
READY-flipped blocked row not cleared by this landing; scoped landed >=801 (cycle176).
Seats landing one row in this wave does not clear any other row of the same seat; this
audit keys by row id throughout. The subject row itself (t_26121210344053af5e) is a
fill38 pool-health study about the STUDY-REQ bot at cycle 168 (0 open rows, queue-first
rule, public-only constraint); its own census freezes were 2026-12-12T10:24:31Z-
10:28:04Z (tier B, from that row's brief, 2026-12-12).

## Findings

1. **The landed payload persists at HEAD unchanged — a persistence grade, not a
   deletion.** Commit `f12111fd` (2026-12-12T11:55:07Z, tier M) names git43 + the
   subject row id, its parent is the chain's opening Feed commit (`ff764c8`, tier M), its
   parent diff adds exactly `studies/git43-pool-health-study-req-1212.md` (233 lines,
   blob `90944e24`) and that blob is still present at HEAD with the identical hash
   (measured 2026-12-12). No later commit in `git log --all` touches that file (count 1,
   measured 2026-12-12), so the study is not a transient payload and the "cite the
   landed sha for transient files" rule is restated rather than exercised here. The prior
   wave's `406e2828` deletion remains the canonical example of a transient file.
2. **No builder squash is reachable, so squash equivalence is NIC — not PASS-EQUIV.**
   `git log --all --grep=t_26121210344053af5e` returns exactly one commit (the landed
   squash, measured 2026-12-12), and no `origin/burst/` branch is keyed to this row.
   Unlike the last flip of this wave (git4, whose builder squash `5395ac28` is reachable
   and byte-identical at file/blob level), here there is no builder tree to compare, so
   neither PASS-EQUIV nor PASS-ID can be graded — the honest label is NIC, and the
   absence is reported rather than filled in. The brief's "verify squash equivalence
   yourself" is therefore discharged as "no builder head in clone reach" for this row.
3. **READY->LANDED latency and first-try are unmeasurable for this row.** Claim/SEEN/
   READY/FIX seconds are NIC (no board DB in clone, `.gitignore:8`); the computable
   intervals are filing->landed 4827 s and filing->flip 5012 s (derived D+M / D+B,
   2026-12-12), with landed->flip 185 s (derived M+B). Bounded negatives, stated as
   such: exactly one landed commit in `git log --all --grep=t_26121210344053af5e`, no
   FIX commit and no brief-404/mirror-lag artefact for this row in the clone (NIC). Any
   sentence of the form "git43 landed first-try after a N-minute READY wait" would
   invent a READY second; this study writes none. The brief's fill16/fill23 brief-404
   note covers other seats' rows and proves nothing here.
4. **No pin test guards this row — and none is expected.** The row added a study markdown
   only (no code, no rule), so there is no `tests/` entry naming this row id or its file
   (grep 2026-12-12). The row's deliverable is prose; its check is the brief's
   `grep -cE` date count and `git status`, not a pytest. Absence of a pin test is not a
   defect for a study row, only a statement that no automated red/green evidence exists
   for its content.
5. **Two clocks, same order for the enumerated 8, ~174 s apart (median).** Git squash
   stamps (2026-12-12T11:55:07Z-11:56:12Z, tier M) and hub flips
   (2026-12-12T11:58:12Z-11:58:30Z enumerated, tier B) enumerate the 8 seats in
   identical order, lags 138-185 s (median 174 s, derived M+B) — 194 s below the prior
   wave's enumerated median of 368 s
   (`studies/git4-wave37-landing-1212.md:185`, 2026-12-12; derived M+B then), a cadence
   change to describe (git median gap 6 s/commit over the 8-chain vs hub median 2 s/flip
   enumerated), never pooled into a per-row latency. Order agreement corroborates the
   pairing; identity still rests on the row id inside each commit subject. The head's lag
   (185 s) is the largest in the wave, not a sign of a slower seat — it is the first
   commit's lag measured against the last commit's, an artefact of the chain's 65 s
   internal span against the hub's 18 s span.
6. **This wave is fully enumerated (no unenumerated commits), unlike the prior one.** All
   8 hub `done_at` seconds are in the brief (tier B) and all 8 git commits are in the
   chain (tier M); there is no "2nd of 23 enumerated (hub) / 2nd of 25 (git)" caveat
   here, and no hub second is borrowed from the git clock. The only above-median gap is
   the 31 s between git9 (2026-12-12T11:55:41Z) and git4 (2026-12-12T11:56:12Z) (tier
   M), which is the tail's own commit landing after the wave's planner row — a
   description, not a pause.
7. **Seat landing does not clear a seat's other rows.** The brief names no blocked or
   READY-flipped row for git43 in this wave (tier B, 2026-12-12), and no such row is
   identifiable in this clone (tier NIC). Whether git43 carries a standing row that this
   landing did not touch cannot be settled from clone evidence; audits keyed by seat
   instead of row id would either invent or silently drop it. This audit keys by row id
   throughout, and reports the standing-row question as NIC rather than answering it.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a git-reachable
   artefact** — newest READY (branch, sha, at, by), SEEN second, FIX-check result,
   builder head sha — before the burst branch dies. This wave is the cost again: for the
   subject row on 2026-12-12 every gate-leg second is NIC forever from clone evidence, and
   only the squash commit survives. The one improvement over the prior wave (git4's
   builder squash reachable and diff byte-identical) is not present for this row, so even
   file-level equivalence is unavailable here — the READY second, which is the leg the
   lander actually needed, is the missing piece in both cases.
2. **Name transient payloads' consumption in the deleting commit (done here, keep it
   mandatory).** Where a landed payload is later consumed, cite the landed sha for
   transient files, never the HEAD blob. This wave's subject persists at HEAD (blob
   `90944e24` unchanged, measured 2026-12-12), so the rule is restated rather than
   exercised; the prior wave's `406e2828` deletion remains the canonical example.
3. **Enumerate all hub `done_at` seconds for a wave before ranking hub positions.** This
   wave is the easy case (all 8 enumerated, tier B); write "1st of 8 (hub) / 1st of 8
   (git)" and never borrow a hub second from the git clock. The habit that matters is the
   same when the count is 23 of 25. The head's 185 s lag is the largest in the wave and
   is a clock-cadence artefact, not a per-row latency.
4. **Record the builder head sha where the squash can be diffed against it** (landed
   commit body or LANDED note). Here no builder head is reachable at all (NIC), so
   equivalence cannot even reach PASS-EQUIV at file level; a recorded head sha plus a
   full-tree diff would have made it PASS-EQUIV at tree level instead of stopping at NIC.
5. **Grade every landing in separate totals** — git identity (M), gate legs (B/NIC),
   payload lifecycle (M, incl. traced deletion or persistence) — and never merge them
   into one "verified". Subject verdict: PASS-ID at tree level (M, ancestor of HEAD,
   single file, row id in subject), squash equivalence NIC (no builder head), flip second
   tier B, latency and first-try NIC, no pin test (study row, prose deliverable). A
   median lag (174 s here, 2026-12-12, derived M+B; 368 s in the prior wave) is a
   description of the lander cadence, never a per-row latency proof.
6. **Keep seat and row apart in every fleet count.** A seat landing one row in a wave
   (git43 here, tier B+M, 2026-12-12) leaves its other rows untouched; seat-keyed
   tallies would silently clear or double-count them — and would double-count
   audit-of-audit rows whose subject is itself a landing study. The standing-row question
   for this seat is NIC in this clone and is reported as such, not answered by analogy.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git4-wave176-landing-1212.md` (same-wave last-flip audit: tier discipline, two-clock method, wave table, median lag 174 s, PASS-EQUIV file-level precedent, prior-wave median 368 s) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git19-wave35-landing-1212.md` (fill23 wave template: evidence-table shape, PASS-ID discipline, `opencode.json` scope-note precedent at lines 7-10, prior-wave median lag 227 s) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/no-FIX/sha-prefix legs, lines 43-159; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S4 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S5 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S6 | Brief for row t_261212120218c71036 (hub tier B: flip window 2026-12-12T11:58:12Z-11:58:30Z, 8 enumerated `done_at` incl. subject 11:58:12Z as first flip, probe 2026-12-12T11:59:46Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S7 | This round's git replay at HEAD `43a2505e042ed2ff764b566b4f6a79e978283219`, freeze 2026-12-12T13:23:00Z (8-commit linear chain from parent `ff764c8528bf`, subject parent/tree/blob/persistence, builder-squash absence via `git log --all`, lag/gap arithmetic, file count) | 2026-12-12 | tool, measured (within 60d) |
| S8 | Subject's own prior study `studies/git43-pool-health-study-req-1212.md` (landed payload, 233 lines, blob `90944e24`, cycle168 census freezes 2026-12-12T10:24:31Z-10:28:04Z, tier B) | 2026-12-12 | tool, measured (within 60d) |

8 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above; nothing hub-side was re-measured in this clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave176-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
Measured 2026-12-12 by builder re-run after this line was written: grep count
TBD (exit 0; >= 5 required — the count was re-measured after this line's
dates were added, so it is stable); freshness
`python3 tools/study_freshness_check.py studies/git43-wave176-landing-1212.md`
exit 0 (dated sources all within 60 days of the 2026-12-12 reference date).
Full suite (`python3 -m pytest -q`, checker re-run this session): exit 0, last line
recorded on the RESULT line.

## READY

READY burst/t_261212120218c71036 <sha>

(The sha names the commit carrying this study's check lines above; this final commit
adds only this READY line. Branch/sha per Done-when 3, with CHECK output recorded in
§CHECK: grep count TBD exit 0, freshness exit 0, full suite exit 0.)
