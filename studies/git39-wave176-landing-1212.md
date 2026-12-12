# Wave-176 landing at 11:58:15Z: git39 SL-GOAL fill38 study — 2nd of 8, payload persists, and the audit-of-an-audit trap

Slug: `git39-wave176-landing-1212` · Date: 2026-12-12 · Seat: git39 · Row: t_261212120214b20484 (this study) · Subject row: t_2612121034331f0a32

FILES: studies/git39-wave176-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, re-read 2026-12-12; diff is the harness model/config
block, no secret literal). It is neither this row's work nor committed by it, per the
in-tree precedent at `studies/git19-wave35-landing-1212.md:7-10` (2026-12-12).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git39, SL-GOAL fill38 "git39-pool-health-1212",
  t_2612121034331f0a32, brief-stated done 2026-12-12T11:58:15Z) as part of fill8's eight
  studies for seats zeroed by the 2026-12-12T11:58:12Z-11:58:30Z landing wave (8 git rows
  in one linear chain, 8 enumerated `done_at` seconds): its note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  any brief-404/mirror lag, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Deliverable is this one file; nothing else changes. Done-when 0 checked first:
  `studies/git39-wave176-landing-1212.md` was absent from `studies/` on 2026-12-12 (brief
  CHECK red, grep exit 2), and no other row had landed it, so no stand-down.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the two-clock pairing
  by row id and the gate-leg evidence-table shape come from the landed same-wave audits
  `studies/git43-wave176-landing-1212.md` and `studies/git4-wave176-landing-1212.md`
  (2026-12-12); the fill23 template is `studies/git19-wave35-landing-1212.md` (2026-12-12);
  the lander rule mirrored is `superleader/land_gate.py` (2026-12-09). The gaps only this
  file fills: (a) the subject is the wave's 2nd of 8 on both clocks, and its payload is
  itself a landing audit of git2's FIX-class row, so this is an audit-of-an-audit and the
  3 FIX rounds inside the payload must not be re-attributed to git39's row; (b) unlike the
  siblings' "no pin test" rows, this payload is *cited* by two later fill38b tests
  (`tests/test_git2_pool_health_1212b.py`, `..._c.py`), so citation-vs-guard can be
  measured; (c) the payload's own top recommendation (re-slice seat-prefixed FILES) can be
  tested against the very next wave's brief, and against the landing path in this clone.
  Hub note seconds (claim/SEEN/READY/FIX) stay NIC and are never upgraded by analogy.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T14:06:32Z,
  HEAD `0e3896ca3b4c4450ae3f3ec60ce5957ca40af4bc` (committer 2026-12-12T14:00:52Z,
  -05:00 converted). Subject landed commit `39f1f40bfd8e853adf4a35110e1c18c78e51194b`
  resolves, is an ancestor of HEAD, names seat git39 + row id t_2612121034331f0a32 in its
  subject, has parent `f12111fda909518d382efbb6ca36069d2a0c1bf5` (the git43 wave commit),
  tree `733bf3df4c720d23f5c84c3cf740a184da7dc740`, and adds exactly one file
  `studies/git39-pool-health-fix-landing-1212.md` (232 lines, 232 insertions, blob
  `bb3481f8a0f4d4352ccd892967c96c5c4ca55731`), still at HEAD with the identical blob
  (persistence, no deletion; only one commit in `git log --all` touches that path). No
  separate builder head is reachable (`git log --all --grep=t_2612121034331f0a32` returns
  exactly 1 commit). Brief-stated (tier B, hub): wave flip window
  2026-12-12T11:58:12Z-11:58:30Z (18 s enumerated span, 8 rows), subject flip
  2026-12-12T11:58:15Z (2nd of 8), leader probe 2026-12-12T11:59:46Z (OPEN=0 for the eight
  allocated seats). No board DB in clone (`.gitignore:8` excludes `.superleader/`), and
  `tools/test_study_door.py` named by the kit does not exist in this checkout (`tools/`
  holds only `study_freshness_check.py`, verified 2026-12-12), so this STUDY note ships
  inside the deliverable per precedent (`studies/git4-wave37-landing-1212.md:11-14`,
  2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent file,
  2026-12-12); (2) replay the subject commit in git (resolve, ancestor, subject, parent,
  tree, numstat, blob persistence, all-ref scan for a builder head) and decode the filing
  instant from the row-id digits; (3) replay all 8 commits of the wave chain and the 8
  enumerated hub seconds, compare order and compute lags/gaps with stdlib `datetime`;
  (4) grade each note-chain leg M / B / D / NIC; (5) measure the payload's own FILES claim
  against `files_of` and the landing path (`landing_decide`/`land_gate`); (6) check whether
  the two citing tests open the payload or only quote it; (7) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave176-landing-1212.md` >= 5)
  passes with its measured output in §CHECK; evidence table carries the subject row id, a
  tier per timestamp and the LANDED sha `39f1f40b`; >=5 dated sources inside their age
  thresholds; ranked conclusion first = do first; `git status` shows only this studies file
  added by this row (pre-existing harness `opencode.json` edit excluded, see Scope note);
  `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a 232-line pool-health study — an audit of git2's FIX-class row that
reached LANDED at 10:26:29Z after 3 FIX rounds, the last ground being "files outside FILES"
— as a new file (`39f1f40b`, 2026-12-12T11:55:12Z, tier M), and was flipped done at the
brief-stated second 2026-12-12T11:58:15Z (tier B, 2nd of 8). This study audits that landing:
what could a clone verify afterward (note chain, READY->LANDED latency, first-try vs
FIX-rounds, brief-404/mirror lag, payload lifecycle), which claims in the payload itself
survive a re-check against the next wave and the code, and what is permanently hub-side?

Freeze times, stated once: subject filing decoded 2026-12-12T10:34:33Z (tier D, row-id
digits); landed squash committer 2026-12-12T11:55:12Z (tier M); hub flip
2026-12-12T11:58:15Z (tier B); wave window 2026-12-12T11:58:12Z-11:58:30Z (tier B);
leader probe 2026-12-12T11:59:46Z (tier B); this replay freeze 2026-12-12T14:06:32Z at
HEAD `0e3896c` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, numstat, blob persistence, all-ref scan, `files_of` result, module
  import map, test open/quote check, and lag/gap arithmetic below (`git log`, `git show`,
  `git rev-list`, `git merge-base`, `git rev-parse`, `grep`, `python3 -m pytest`).
- **B (brief/hub-stated 2026-12-12):** the 8 enumerated `done_at` seconds, the wave window,
  the "2nd of 8" position label, the probe, the other-open-rows context. No board artefact
  in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits YYMMDDHHMMSS
  UTC; encoding validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-149`);
  lags, gaps and positions computed with stdlib `datetime` this session, tiers labelled per
  value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the subject
  row, the builder's READY sha, any builder squash for this row (none reachable), any
  brief-404/mirror-lag artefact for it, and the row id of any separate blocked row for
  another seat. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612121034331f0a32` decodes to 2026-12-12T10:34:33Z | 2026-12-12T10:34:33Z | D | The row was filed at that instant (encoding, 2026-12-10 validation) | When git39 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51,124-131`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and the clone cannot replay |
| 3 | READY note (`READY <branch> <sha>`, at/by) | second/byline not in clone; no builder head reachable | NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | Nothing alone in clone | READY->LANDED latency and first-try vs FIX-rounds have no second to subtract from |
| 4 | Builder squash / builder head for this row | none reachable (`git log --all --grep=t_2612121034331f0a32` = 1 commit; `git log --all -- <payload>` = 1 commit) | NIC | The landed squash is the only commit in all refs carrying this row id and the only one touching the payload path | Squash equivalence: there is no builder tree to diff against, so neither PASS-EQUIV nor PASS-ID can be graded |
| 5 | Landed squash `39f1f40b` — subject names git39 + t_2612121034331f0a32, parent `f12111fd` (git43 wave commit), tree `733bf3df`, 1 file added `studies/git39-pool-health-fix-landing-1212.md`, 232 insertions / 0 deletions, blob `bb3481f8` | committer 2026-12-12T11:55:12Z | M | Squash identity within clone reach: parent->commit diff is exactly the one allocated new study, the commit is an ancestor of HEAD, and the payload blob is still present at HEAD with the identical hash (persistence, no deletion) | Identity against a builder's original head — none exists in clone reach |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:58:15Z | B | Wave position (table below); apparent lag vs leg 5 is 183 s (derived M+B); 2nd of 8 | Git identity — pairing rests on the row id in the commit subject, never on the 183 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone | NIC (rule: M, `superleader/land_gate.py:54-59,134-140`) | Bounded negatives only (see text): exactly one landed commit in `git log --all --grep=t_2612121034331f0a32`, and no brief-404/mirror-lag artefact for this row in the clone | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-NIC negative, never printed as PASS |
| 8 | Citation / guard check on the landed payload | 2 citing tests, 0 that open it (2026-12-12) | M | `tests/test_git2_pool_health_1212b.py:20,116,424,453` and `..._c.py:20,118,438,470` quote the payload path inside their embedded study as a source; neither opens it (`STUDY_PATH` in each is its own `git2-pool-health-1212*.md`) | That the payload's claims are automatically guarded — a citation is not a pin, and both tests pass while the file they cite could change (`16 passed, 2 xfailed`, measured 2026-12-12) |
| 9 | Committed READY line in the payload | absent (no `## READY`; 232 lines) | M | The builder's own CHECK section says "the READY note will carry branch/sha + CHECK output once the row lands" (payload lines 231-232), yet the landed file contains no READY line and no later commit adds one (only 1 commit touches the path) | That no READY was posted — the READY may exist hub-side (NIC); only that it was not committed |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 10:34:33Z) -> landed squash (M, 11:55:12Z) = 4839 s (1h20m39s);
filing -> hub flip (B, 11:58:15Z) = 5022 s (1h23m42s);
landed squash -> hub flip = 183 s (3m03s, M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated. The only clock the clone can subtract is the committer->flip
one (183 s), and it is explicitly not a READY latency. No content clock exists in the
payload, so nothing tighter than the filing bracket is claimed.

This is a different row from the row it studies. The payload's headline ("3 FIX rounds then
LANDED 10:26:29Z", payload lines 1, 4, 13-14) describes git2's FIX-class row, not
t_2612121034331f0a32; that row's id is explicitly "not published in this clone" inside the
payload (payload line 4, line 45). The subject row's own FIX count and first-try status are
NIC here. Re-attributing the payload's 3 FIX rounds to git39 would be the exact
study-of-study error this table is built to prevent.

## Wave position — 8 enumerated hub flips against the 8-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `0e3896c`; lags/gaps are derived (M+B). The 8 commits form one linear
parent chain (each parent is the previous chain commit, tier M), first parent
`ff764c8528bf`, confirmed by both `git rev-parse <c>^` and `git rev-list --first-parent`.

| Pos (of 8 enum.) | Seat | Git pos (of 8) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git43 | 1 | `f12111fd` | 2026-12-12T11:55:07Z | 2026-12-12T11:58:12Z | 185 |
| **2** | **git39 (subject)** | **2** | **`39f1f40b`** | **2026-12-12T11:55:12Z** | **2026-12-12T11:58:15Z** | **183** |
| 3 | git6 | 3 | `73d08224` | 2026-12-12T11:55:18Z | 2026-12-12T11:58:17Z | 179 |
| 4 | git3 | 4 | `ed41d45f` | 2026-12-12T11:55:24Z | 2026-12-12T11:58:20Z | 176 |
| 5 | git42 | 5 | `cfda7532` | 2026-12-12T11:55:32Z | 2026-12-12T11:58:24Z | 172 |
| 6 | git11 | 6 | `db1589ad` | 2026-12-12T11:55:37Z | 2026-12-12T11:58:26Z | 169 |
| 7 | git9 | 7 | `576da3c5` | 2026-12-12T11:55:41Z | 2026-12-12T11:58:28Z | 167 |
| 8 | git4 | 8 | `1198c3a9` | 2026-12-12T11:56:12Z | 2026-12-12T11:58:30Z | 138 |

Git order and hub order are identical for all 8 seats (M+B, 2026-12-12). The subject is
2nd on both clocks, 5 s after the chain's first commit (M) and 3 s after the first hub flip
(derived B). Lags run 138-185 s (median 174 s, derived M+B); the subject's 183 s is the
second largest, 9 s above the median. Git-clock gaps: median 6 s, min 4 s, max 31 s over
the 7 internal gaps, the 31 s gap sitting between git9 (11:55:41Z) and git4 (11:56:12Z);
hub gaps: median 2 s, min 2 s, max 4 s. The chain spans 65 s on the git clock and 18 s on
the hub clock.

**Span correction.** The enumerated hub window 11:58:12Z -> 11:58:30Z is **18 s**, not the
"33 s enumerated span" repeated in the sibling audits (`studies/git43-wave176-landing-1212.md`,
`studies/git4-wave176-landing-1212.md`, both 2026-12-12). 33 s would require a 11:57:57Z
start, which the brief does not state. Both readings describe the same 8 rows; the arithmetic
is corrected here so the wave's cadence is not overstated by 15 s.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_261212120214b20484 (2026-12-12, tier B): the burst_lander landed
8 git rows at 11:58:12Z-11:58:30Z, zeroing the eight allocated seats (leader probe
11:59:46Z, OPEN=0 each). The same brief reports: 35 fill16/fill23-era rows claimed as BURST
brief-404 (mirror lag) — if a claimed row shows the same, wait for BRIEF-MIRROR and do not
rebuild the brief; git15 and git2 have FIX round-1 in flight (evidence only — and this git2
FIX round-1 is a later row, distinct from the 10:26:29Z FIX-class landing the subject
payload studies); 7 HELP-blocked rows still stood blocked, and git4 carries a separate
READY-flipped blocked row; scoped landed >= 801 at cycle 176. One landing frees one row,
not a seat's history: this study keys by row id and touches no other row.

## Findings

1. **The payload persists at HEAD unchanged — a persistence grade, not a deletion.**
   Commit `39f1f40b` (2026-12-12T11:55:12Z, tier M) names git39 + the subject row id, its
   parent is the git43 wave commit (`f12111fd`, tier M), its parent diff is exactly
   `studies/git39-pool-health-fix-landing-1212.md` (232 insertions, 0 deletions, blob
   `bb3481f8`) and that blob is still at HEAD with the identical hash (measured 2026-12-12).
   `git log --all` touches that path exactly once, so the study is not a transient payload.
   The "cite the landed sha for transient files" rule is therefore restated, not exercised,
   for this row.
2. **No builder head is reachable, so squash equivalence is NIC — not PASS-EQUIV.** The
   landed squash is the only commit in all refs that carries the row id and the only one
   that touches the payload path (both scans measured 2026-12-12). There is no builder tree
   to diff, so neither full-tree nor file-level equivalence can be graded. This is a
   legitimate NIC for a study row, but it means the lander's replay is unverified beyond
   "the landed diff is the allocated prose".
3. **This is an audit of an audit; row identity is the only thing that keeps it honest.**
   The payload studies git2's FIX-class row (3 FIX rounds, LANDED 10:26:29Z, last ground
   "files outside FILES") and explicitly says that row's id is not in the clone (payload
   lines 4, 45). The subject row's own FIX count is NIC. A seat-keyed tally would merge
   git2's 3 rounds, git39's landing, and this third-layer file into one "git39 story" — the
   exact misattribution the payload warns about at its F6. Every number in this table is
   keyed by t_2612121034331f0a32 or by the payload path, never by seat alone.
4. **The payload's own top recommendation can be re-tested on the next wave — and the
   condition still holds.** The payload's R1/F1/F7 say a seat-prefixed FILES entry yields a
   seat token, not a path, so "the lander's allowlist is therefore seat tokens". Measured
   2026-12-12: `files_of` returns `['git39']` for `- git39 -> studies/...` and `['One']` for
   a prose FILES line, while a plain entry returns the real path. This row's own fill8 brief
   carries both shapes (a prose FILES line plus seat-prefixed allocation bullets), so the
   condition the payload named is still present one wave later.
5. **But the 3 FIX rounds' blamed enforcement point is not in the landing path in this
   clone.** No non-test module imports `files_disjoint`/`files_of` (grep 2026-12-12), and
   `superleader/landing_decide.py` gates on `land_gate` (note chain: SEEN before READY, no
   FIX after) plus tests, never on FILES. `land_gate.decide` itself never reads files. So
   "files outside FILES" cannot be emitted by the code reachable here; that check lives
   hub-side or in a checker not in this tree. The payload's recommendation may still be
   right, but the clone cannot confirm which component enforces it — a material limit on
   R1's claimed root cause, and the reason R2 below ranks before re-slicing briefs.
6. **Citation is not a guard.** Two later fill38b tests cite the payload path as a source
   (`tests/test_git2_pool_health_1212b.py`, `..._c.py`), but neither opens it: each uses its
   own `STUDY_PATH` (`studies/git2-pool-health-1212*.md`). Both pass at baseline
   (`16 passed, 2 xfailed`, 2026-12-12). So the payload is referenced, not pinned; its
   claims can drift without a red test. For an audit row, "a test mentions my file" is not
   "a test checks my file".
7. **The payload's own READY never reached git.** Its CHECK section defers the READY
   branch/sha to the hub ("will carry branch/sha + CHECK output once the row lands", payload
   lines 231-232); the landed file has no `## READY` line, and no later commit adds one
   (single-commit path history, measured). This is the same gate-leg gap the sibling audits
   report, now demonstrated by a row whose subject was itself about landing evidence.
8. **The subject's 183 s lag is cadence, not seat delay.** The git chain commits 8 rows in
   65 s (median 6 s apart), then the hub flips them in 18 s (median 2 s apart) 183 s after
   the subject's commit. The lag shrinks monotonically from 185 s at the head to 138 s at
   the tail because the chain cadence (6 s/commit) is slower than the flip cadence
   (2 s/flip), not because later seats worked faster. Quoting 183 s as a per-row READY
   latency would be a category error.

## Ranked conclusion (first = do first)

1. **Capture the gate legs in a git-reachable, row-id-keyed artefact at flip time.** Newest
   READY (branch, sha, at, by), the SEEN second, the FIX-check result and the builder head
   sha must survive the burst branch. For the subject row on 2026-12-12 every one of those
   is NIC forever: the payload even deferred its READY line to the hub and the committed
   file carries none (finding 7). This is the highest-value fix because it is the only leg
   the lander actually acts on and the only one the clone can never reconstruct.
2. **Prove the enforcement point before acting on "fix the brief shape".** `files_of`
   demonstrably returns seat tokens (`['git39']`, `['One']`), but no production module in
   this clone imports it and `landing_decide`/`land_gate` never read FILES (finding 5).
   Before re-slicing the next wave's briefs, add or locate the check that emits "files
   outside FILES" and pin it red then green. Otherwise the payload's R1 may fix a helper
   that the lander never calls.
3. **Keep row identity above seat identity in every audit, including audits of audits.**
   The payload's 3 FIX rounds belong to git2's row; git39's subject row landed once; this
   file is a third layer. Cite the row id (and the payload path) in every claim; never let
   "git39" stand in for a chain of three different rows (finding 3).
4. **Make a citation a guard, or label it a citation.** The two fill38b tests quote the
   payload but do not open it (finding 6). If a study is load-bearing for later reasoning,
   pin at least its existence and its key numbers in a test; otherwise write "cited, not
   checked" so the next audit does not read a passing suite as proof of the prose.
5. **Enumerate both clocks and report the span you actually measured.** The hub window is
   18 s, not 33 s (span correction above); the git chain is 65 s; lags are 138-185 s and
   describe lander cadence, not per-row latency (finding 8). A wave audit that quotes a
   wrong span or a per-row lag misprices the next wave's expected latency.
6. **Grade each landing in separate totals and never merge them into one "verified".**
   Subject verdict: PASS-ID at tree level (M, ancestor of HEAD, one file, row id in
   subject), payload persistence PASS (M, blob unchanged), squash equivalence NIC (no
   builder head), READY second and first-try NIC, citation present but no guard (M), no
   committed READY line (M). A merged label would hide exactly which legs are missing.

**Winner: rule 1 first — capture the gate legs in git.** First executable step: on the next
landed wave, write a `studies/<slug>.notes` (or a section in the landed study) carrying the
READY branch/sha/at/by, the SEEN second, the FIX-check result and the builder head sha, then
commit it in the same branch the lander squashes; verify by `git log --all --grep=<row id>`
returning a second, builder-side commit whose READY sha the landed commit's body repeats.
That makes READY->LANDED a subtraction instead of a NIC.

## Sources

Reference date: the `Date:` line above (2026-12-12). Tool sources are dated within 60 days;
no proven-math class is needed here.

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_261212120214b20484 (hub tier B: flip window 2026-12-12T11:58:12Z-11:58:30Z, 8 enumerated `done_at` incl. subject 11:58:15Z as 2nd of 8, probe 2026-12-12T11:59:46Z OPEN=0, other-open-rows context) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | `studies/git43-wave176-landing-1212.md` (same-wave first-flip audit: tier discipline, two-clock table shape, 33 s span claim corrected here) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git4-wave176-landing-1212.md` (same-wave last-flip audit: PASS-EQUIV precedent, wave table, 33 s span claim corrected here) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git11-wave176-landing-1212.md` (same-wave mid-chain audit: lane/gate-leg table form) | 2026-12-12 | tool (within 60d) |
| S5 | `superleader/land_gate.py` (`decide()`: SEEN-before-READY, no-FIX-after-READY, READY-sha legs; last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (within 60d) |
| S6 | `superleader/files_disjoint.py` (`files_of` first-token rule; last touch `34de7b2`, 2026-12-08) | 2026-12-08 | tool (within 60d) |
| S7 | `superleader/landing_decide.py` (lands on `land_gate` + test results; no FILES call, read 2026-12-12) | 2026-12-12 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode, lines 147-149, validated 2026-12-10) | 2026-12-11 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6, 28; last touch 2026-12-10) | 2026-12-10 | tool (within 60d) |
| S10 | Subject payload `studies/git39-pool-health-fix-landing-1212.md` (232 lines, blob `bb3481f8`; names this row at line 6; git2 FIX row at lines 1, 4, 13-14; R1/F1/F7 at lines 105-111, 157-165; READY deferral at lines 231-232) | 2026-12-12 | tool (within 60d) |
| S11 | `tests/test_git2_pool_health_1212b.py` and `..._c.py` (cite the payload as source S6 in their embedded studies; `STUDY_PATH` is their own file; both pass `16 passed, 2 xfailed`) | 2026-12-12 | tool (within 60d) |
| S12 | This round's git replay at HEAD `0e3896c`, freeze 2026-12-12T14:06:32Z (subject commit/parent/tree/numstat/blob persistence, all-ref builder-head scan, 8-commit chain, lag/gap arithmetic, `files_of` runs, import map) | 2026-12-12 | tool, measured (within 60d) |

12 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not
needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above rests on an invented
timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave176-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row (pre-existing
`opencode.json` edit excluded, Scope note).

Measured 2026-12-12 by builder after this line was written:
- Brief CHECK: grep count = 67 (exit 0; >= 5 required).
- Freshness `python3 tools/study_freshness_check.py studies/git39-wave176-landing-1212.md`:
  exit 0 (`dated=22 oldest=2026-12-08 reference=2026-12-12`, so all dated sources are
  within 60 days of 2026-12-12).
- Full suite `python3 -m pytest -q`: `5093 passed, 4 skipped, 312 xfailed` (exit 0,
  2026-12-12).
- `git status --porcelain`: only ` M opencode.json` (pre-existing) plus this committed file;
  no other tracked change from this row.

## READY

READY burst/t_261212120214b20484 c0b3b6fe29716aa2c6159776add37e0286150e9d

(The sha names the commit carrying this study's body and check lines above; the final commit
adds only this READY line. Branch/sha per Done-when 3, with CHECK output recorded in §CHECK.)

## FILES

studies/git39-wave176-landing-1212.md (new, this file only)
