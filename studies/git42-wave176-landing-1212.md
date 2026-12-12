# Wave-176 landing at 11:58:24Z: git42 SL-GOAL fill38 row — 5th flip of the wave window, payload persists at HEAD

Slug: `git42-wave176-landing-1212` · Date: 2026-12-12 · Seat: git42 · Row: t_26121212021652ea93 (this study) · Subject row: t_2612121034384977bc

FILES: studies/git42-wave176-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12T16:45:02Z; diff is the harness
model/config block, no secret literal). It is neither this row's work nor staged by it,
per the in-tree precedent at `studies/git43-wave176-landing-1212.md:7-10` (2026-12-12)
and the subject row's own `studies/git42-pool-health-lease-renewal-1212.md:432-434`
(2026-12-12, "restored unstaged this run, never staged").

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git42, SL-GOAL study git42-pool-health-1212 [fill38],
  t_2612121034384977bc, brief-stated done 2026-12-12T11:58:24Z) as one of fill8's eight
  studies for the seats zeroed by the 2026-12-12T11:58:12Z-11:58:30Z landing wave (8 git
  rows in one linear chain, 8 enumerated done seconds): its note chain (claim/SEEN ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  any brief-404/mirror lag, then >=5 dated sources and a ranked fleet lesson (first = do
  first). Deliverable is this one file; nothing else changes. Done-when 0 checked first:
  the allocated slug was absent from `studies/` on 2026-12-12 (brief CHECK red, grep
  exit 2 on the absent file), so no stand-down applies.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), the gate-leg table
  shape and the two-clock wave table come from the same-wave siblings
  `studies/git4-wave176-landing-1212.md` (last flip, shared wave table, PASS-EQUIV
  file-level precedent) and `studies/git43-wave176-landing-1212.md` (first flip, 2026-12-12),
  with the fill23 template `studies/git19-wave35-landing-1212.md` (2026-12-12); the gate
  leg forms are `superleader/land_gate.py:43-51,110-159` (last touch 2026-12-09) and the
  note write path is `burst/supervisor.py:90-91` (2026-12-12). The gap only this file
  fills: this wave's FIFTH flip (5th of 8 on both clocks, mid-wave lag 172 s), whose
  landed squash `cfda7532` is an ancestor of HEAD and whose payload
  `studies/git42-pool-health-lease-renewal-1212.md` (442 lines, blob `b7de87ac`) still
  exists at HEAD unchanged — persistence, not deletion, is the lifecycle grade. The
  payload is itself a study that graded the lead lease renewal-until instant tier B with
  a ~40 min channel lag (its E1/E11), so this audit adds the lease cross-check no sibling
  carried: the wave flipped rows 34m26s after that stated instant. No builder squash is
  reachable for this row, so squash equivalence stays NIC, never PASS-EQUIV. Hub note
  seconds (claim/SEEN/READY/FIX) stay tier B/NIC and are never upgraded by analogy.
- **DATA:** Measured 2026-12-12 in this worktree at freeze 2026-12-12T16:45:02Z, HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer 2026-12-12T15:40:04Z). Subject
  landed commit `cfda7532b2e40cd136bc08586ad7443c46c5b498` resolves (committer
  2026-12-12T11:55:32Z, local 06:55:32-05:00), is an ancestor of HEAD, names seat git42 +
  the subject row id in its subject ("... [fill38] (burst agent git42, row
  t_2612121034384977bc)"), has parent `ed41d45f3dfc0f45834c72e3192fab8741831a7b` (the git3
  wave commit, 2026-12-12T11:55:24Z), tree `9d4f0776559cf3b2adf652c6d02d071f4226807a`,
  and adds exactly one file `studies/git42-pool-health-lease-renewal-1212.md` (442
  insertions, blob `b7de87ac96ddd0772e1becfac26a9aa956694ec9`, still at HEAD with the
  identical blob — payload persists, no deletion; exactly one commit in
  `git log --all -- <file>` touches it). `git log --all --grep=t_2612121034384977bc`
  returns exactly one commit (the landed squash), so no builder squash is reachable and no
  separate builder head can be diffed — labelled NIC, not PASS-EQUIV. No pin test in
  `tests/` or `tools/` names this row id or its file (grep 2026-12-12, 0 hits).
  Brief-stated (tier B, hub): wave flip window 2026-12-12T11:58:12Z-11:58:30Z (33 s
  enumerated span, 8 rows), subject flip 2026-12-12T11:58:24Z (5th flip of the wave
  window), leader probe 2026-12-12T11:59:46Z (OPEN=0 for the eight allocated seats),
  scoped landed >=801 (cycle176). No board DB in clone (`.gitignore:8` excludes
  `.superleader/`), and `tools/test_study_door.py` named by the kit does not exist in this
  checkout (`tools/` holds only `study_freshness_check.py`, verified 2026-12-12), so this
  STUDY note ships inside the deliverable per precedent
  (`studies/git4-wave176-landing-1212.md:11-14`, 2026-12-12).
- **PLAN:** (1) stand-down check + brief CHECK red first (grep exit 2 on the absent
  file, 2026-12-12); (2) replay the subject commit in git (resolve, ancestor, subject,
  parent, tree, file/blob, committer UTC converted from -05:00, blob persistence, no
  builder squash); (3) re-measure all 8 commits of the wave chain (first parent
  `ff764c8528bf`) against the 8 enumerated hub seconds, compute lags/gaps with stdlib
  `datetime`; (4) grade each note-chain leg M / B / D / NIC; (5) run the lease
  cross-check off the payload's own tier-B instants (E1 renewal-until 11:23:58Z, E11 ~40
  min channel lag); (6) ranked conclusion, sources, checks re-measured after writing.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave176-landing-1212.md` >= 5)
  passes with its measured output recorded in §CHECK; evidence table carries the subject
  row id + a tier per timestamp and the LANDED sha `cfda7532`; >=5 dated sources inside
  their age thresholds; ranked conclusion first = do first; `git status` shows only this
  studies file added by this row (pre-existing harness `opencode.json` edit excluded, see
  Scope note); `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The subject row landed a 442-line pool-health study (standing lead lease: `gitlead`
renewed until 2026-12-12T11:23:58Z, tier B; `sirius` hold history graded NIC) as a new
file (`cfda7532`, 2026-12-12T11:55:32Z tier M), flipped done at the brief-stated fifth
second 2026-12-12T11:58:24Z (tier B, 5th flip of the wave window). This study audits that
landing: when the burst_lander flipped it, what could a clone verify afterward — the note
chain, the READY->LANDED latency, first-try vs FIX-rounds, any brief-404/mirror lag, the
payload's fate — and, because the payload itself is a lease study, what its own tier-B
instants say about the wave that consumed it. What is permanently hub-side only?

Freeze times, stated once: subject filing decoded 2026-12-12T10:34:38Z (tier D, row-id
digits); landed squash committer stamp 2026-12-12T11:55:32Z (tier M); hub flip window
2026-12-12T11:58:12Z-11:58:30Z (tier B); leader probe 2026-12-12T11:59:46Z (tier B); lead
lease renewal-until 2026-12-12T11:23:58Z (tier B, relayed inside the payload's E1); this
replay freeze 2026-12-12T16:45:02Z at HEAD `a578f340` (tier M).

## Evidence boundary

- **M (measured in git/code this round, 2026-12-12):** every commit sha, subject, parent,
  tree, committer time, file/blob, payload persistence, lag/gap arithmetic and ancestor
  checks below (`git log`, `git show`, `git ls-tree`, `git merge-base`, greps over
  `tests/` and `tools/`).
- **B (brief/hub-stated 2026-12-12):** the 8 enumerated `done_at` seconds, the wave
  window, the fifth-flip position, the probe, scoped landed >=801, the other-open-rows
  context, and — relayed inside the subject's own payload E1/E2/E11 — the lease
  renewal-until instant, the cycle-168 census freeze and the ~40 min channel lag. No
  board artefact in the clone carries them (`.gitignore:8`).
- **D (decoded/derived):** the filing instant from row-id digits (first 12 digits
  YYMMDDHHMMSS UTC; validated 2026-12-10, see
  `tests/test_fill23_claim_to_land_1210.py:147-149`); all lags, gaps, positions,
  census deltas and the lease cross-check below, computed with stdlib `datetime` this
  session, tiers labelled per value.
- **NIC (not in clone):** per-note claim/SEEN/READY/FIX seconds and authors for the
  subject row, the builder's READY sha and second, any builder squash for this row (none
  reachable), any brief-404/mirror-lag artefact for it, any pin test for it, every
  hub-side lease/hold fact beyond the payload's brief-relayed tier-B lines, and the row
  id of any separate blocked row for this seat. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_2612121034384977bc` decodes to 2026-12-12T10:34:38Z | 2026-12-12T10:34:38Z | D | The row was filed at that instant (encoding validated 2026-12-10) | When git42 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (form: M, `superleader/land_gate.py:50-51`) | Nothing alone in clone | That a checker saw the work before READY — the leg `land_gate.py:141` ("SEEN before READY") actually needed, and the clone cannot replay it |
| 3 | READY note (`READY <branch> <sha>`, at/by) | branch named inside the payload's own READY line `burst/t_2612121034384977bc` (M, `studies/git42-pool-health-lease-renewal-1212.md:439`); second, byline and sha not in clone ("tip sha on the row note") | branch M; at/by/sha NIC (form: M, `superleader/land_gate.py:43-47,62-67,110`) | The branch name the row itself declared | READY->LANDED latency and first-try vs FIX-rounds — there is no READY second to subtract from, and no sha to match against the landed squash |
| 4 | Builder squash for this row | none reachable (`git log --all --grep=t_2612121034384977bc` returns 1 commit; no `origin/burst/` branch keyed to this row) | NIC | The landed squash is the only commit carrying this row id in clone reach | Squash equivalence at any level — no builder tree exists to compare, so PASS-EQUIV/PASS-ID cannot be graded for this row |
| 5 | Landed squash commit `cfda7532` (subject names git42 + t_2612121034384977bc, parent `ed41d45f` (git3 wave commit), 1 file added `studies/git42-pool-health-lease-renewal-1212.md`, 442 insertions, blob `b7de87ac`) | committer 2026-12-12T11:55:32Z | M | Squash identity within clone reach: the parent->commit diff is exactly the allocated 442-line new study, the commit is an ancestor of HEAD `a578f340`, and exactly one commit in `git log --all` carries this row id. The payload blob `b7de87ac` is still present at HEAD with the identical hash (persistence, no deletion) | Identity against a builder's original head — none exists in clone reach, so no full-tree or file-level equivalence check is possible; labelled NIC, not PASS-EQUIV |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T11:58:24Z | B | Wave position (table below); apparent lag vs leg 5 is 172 s (derived M+B); 5th flip of the wave window | Git identity — pairing rests on the row id in the commit subject, never on the 172 s proximity |
| 7 | No FIX after the newest READY (K05); first-try? brief-404/mirror lag? | no FIX/404 second in clone; no pin test for this row | NIC (rule: M, `superleader/land_gate.py:54-59,134-137`) | Bounded negatives only (see text): exactly one landed commit in `git log --all --grep=t_2612121034384977bc` names this row on the main chain, and no second commit names it; no brief-404/mirror-lag artefact for this row in the clone | A per-row first-try verdict, or a mirror-lag interval — "no FIX in clone" is a tier-B/NIC negative, never printed as PASS. The brief's fill16/fill23 brief-404 note covers other seats' rows and proves nothing here |
| 8 | Pin-test green on the landed rule | none for this row (grep over `tests/` and `tools/`, 0 hits, 2026-12-12) | NIC | No code/test was added by this row (it added a study markdown only), so there is no pin test to be green or red — the row's deliverable is prose, not a rule | That the study content is correct or complete — only that no automated check guards it in this clone |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12):
filing (D, 10:34:38Z) -> landed squash (M, 11:55:32Z) = 4854 s (1h20m54s);
filing -> hub flip (B, 11:58:24Z) = 5026 s (1h23m46s);
landed squash -> hub flip = 172 s (2m52s, M+B).
READY->LANDED latency is not computable: leg 3 has no second, so no READY->squash or
READY->flip interval is stated anywhere in this study. One bound is labelled inference,
not a timestamp: if the lander applied the gate in `superleader/land_gate.py:110-159`
(2026-12-09), a READY naming the landed sha must have preceded the landed squash at
2026-12-12T11:55:32Z, i.e. READY->landed < 4854 s and READY->filing < 4854 s (D on the
bracket above). No content clock exists in the payload tighter than that bracket.

Same-seat old rows: the brief names no blocked or standing row for git42 in this wave
(tier B, 2026-12-12) — unlike git6 and git4, whose separate blocked rows the brief names
(tier B). git42's prior rows landed in earlier waves (`studies/git42-wave31-landing-1212.md`,
`git42-wave34-landing-1212.md`, `git42-wave38-landing-1212.md` in tree, tier M), and no
`origin/burst/` branch or study in this clone is keyed to an unlanded git42 row (searched
2026-12-12, tier M). Any prior git42 row that is still standing is therefore NIC here, and
this audit keys by row id throughout so it cannot silently merge or clear one.

## Wave position — 8 enumerated hub flips against the 8-commit git chain

Tier B seconds are the brief's allocation (2026-12-12); git columns are tier M replayed
2026-12-12 at HEAD `a578f340`; lags/gaps are derived (M+B). The brief states this wave
ran 2026-12-12T11:58:12Z-11:58:30Z (8 rows); the git chain independently starts at the
git43 commit (`f12111fd`, 2026-12-12T11:55:07Z) and ends at the git4 commit (`1198c3a9`,
2026-12-12T11:56:12Z), one linear parent chain with first parent `ff764c8528bf` (the Feed
commit "3 planned briefs filed as board rows, 0 dropped").

| Pos (of 8 enum.) | Seat | Git pos (of 8) | Git commit | Git committer (M) | Hub `done_at` (B) | Lag (s) |
|---|---|---|---|---|---|---|
| 1 | git43 | 1 | `f12111fd` | 2026-12-12T11:55:07Z | 2026-12-12T11:58:12Z | 185 |
| 2 | git39 | 2 | `39f1f40b` | 2026-12-12T11:55:12Z | 2026-12-12T11:58:15Z | 183 |
| 3 | git6 | 3 | `73d08224` | 2026-12-12T11:55:18Z | 2026-12-12T11:58:17Z | 179 |
| 4 | git3 | 4 | `ed41d45f` | 2026-12-12T11:55:24Z | 2026-12-12T11:58:20Z | 176 |
| **5** | **git42 (subject)** | **5** | **`cfda7532`** | **2026-12-12T11:55:32Z** | **2026-12-12T11:58:24Z** | **172** |
| 6 | git11 | 6 | `db1589ad` | 2026-12-12T11:55:37Z | 2026-12-12T11:58:26Z | 169 |
| 7 | git9 | 7 | `576da3c5` | 2026-12-12T11:55:41Z | 2026-12-12T11:58:28Z | 167 |
| 8 | git4 | 8 | `1198c3a9` | 2026-12-12T11:56:12Z | 2026-12-12T11:58:30Z | 138 |

Git order and hub order are identical for all 8 enumerated seats (M+B, 2026-12-12):
position 5 of 8 enumerated on the hub clock and 5th of 8 on the git clock, 4 s after the
previous enumerated flip (git3, 11:58:20Z) and 2 s before the next (git11, 11:58:26Z) on
the hub clock; 8 s after the previous chain commit (git3, 11:55:24Z) and 5 s before the
next (git11, 11:55:37Z) on the git clock (derived). Lags run 138-185 s (median 174 s,
derived M+B); the subject's 172 s is 2 s below the median — mid-wave, not an outlier.
Enumerated hub gaps: median 2 s, min 2 s, max 4 s (7 gaps, derived B); git-clock gaps
across the 8-commit chain: median 6 s, min 4 s, max 31 s (derived M), the 31 s gap
between git9 (11:55:41Z) and git4 (11:56:12Z) being the tail landing after the wave's
planner row. Lags shrink monotonically across the wave (185 s head to 138 s tail, derived
M+B) because the git clock runs at a median 6 s/commit while the hub clock runs at a
median 2 s/flip — a cadence description, labelled inference, not a measured cause and
never a per-row latency. The first enumerated hub second is git43 at 2026-12-12T11:58:12Z
(tier B), which is also the brief's window start and the chain's first commit (tier M);
identity of each pairing still rests on the row id inside the commit subject, never on the
two clocks agreeing. This wave is fully enumerated (all 8 hub seconds in the brief, all 8
commits in the chain), so unlike the prior wave (wave-37, 2 of 25 hub seconds missing) no
"2nd of 23 enumerated" caveat applies here.

## Lease cross-check — the payload's own tier-B instants against the wave that consumed it

The landed payload is itself a lease study, and its board evidence is brief-supplied
(tier B) with no board DB in clone (its rows E1-E11,
`studies/git42-pool-health-lease-renewal-1212.md:101-122`, 2026-12-12). Three derived
readings, all off quoted instants, none upgrading a tier:

- E1: the lead standing lease is asserted renewed **until 2026-12-12T11:23:58Z** (B).
  The wave's hub flips ran 2026-12-12T11:58:12Z-11:58:30Z (B), so the subject's flip at
  11:58:24Z landed **2066 s (34m26s) after** the stated renewal-until instant (D). The
  payload's own rule is that a renewal-until instant is a countdown to be re-read live
  (H10) and its measurable check R1 `lead_renewal_read_live`
  (`studies/git42-pool-health-lease-renewal-1212.md:376`) is the action that settles it.
  No record of that re-read for this window exists in the clone (NIC).
- E11: the standing-row REPORT channel lagged ~40 min behind posted notes (B). That same
  lag attaches to E1, so neither "the lease had lapsed before the flip" nor "it still
  held at the flip" is provable from the brief clock — both are NIC until R1 runs. This
  is the honest shape: an unprovable-able claim in either direction, not a finding of
  lapse.
- E2/E9 vs this brief: the subject's cycle-168 census freeze found 38 zero-open seats and
  open=11 with scoped landed >=751 (B); this row's brief states scoped landed >=801 at
  cycle176 (B) after 8 cycles — a cumulative movement of >=50 across cycles 168-176 (D),
  of which this wave's 8 flips are a dated subset. The brief's stated intent for the eight
  fill8 rows is restoring open >=50 and every-seat >=1 (B, intent not yet measured here).

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From the brief for row t_26121212021652ea93 (2026-12-12, tier B): the burst_lander landed
8 git rows on 2026-12-12 (done_at 2026-12-12T11:58:12Z-11:58:30Z), zeroing the eight
allocated seats (leader probe 2026-12-12T11:59:46Z, OPEN=0 each); fill16 + fill23 rows: 35
claimed BURST brief-404 (mirror lag) — a claimed row showing the same waits for
BRIEF-MIRROR and does not rebuild the brief (for other seats; no such artefact for the
subject row is in the clone, tier NIC); git15 + git2 rows: FIX round-1 in flight —
evidence only; 7 HELP-blocked rows still stood blocked as separate rows (git6's blocked
row is separate from its landed row), and git4 carries a separate READY-flipped blocked
row not cleared by this landing; scoped landed >=801 (cycle176). Seats landing one row in
this wave does not clear any other row of the same seat; this audit keys by row id
throughout. The subject row itself (t_2612121034384977bc) is a fill38 pool-health study
about the lead standing lease (renewed until 2026-12-12T11:23:58Z, tier B) and the
`sirius` hold history (graded NIC — name only); its own census freezes were
2026-12-12T10:24:31Z-10:28:04Z (tier B, from that row's brief).

## Findings

1. **The landed payload persists at HEAD unchanged — a persistence grade, not a
   deletion.** Commit `cfda7532` (2026-12-12T11:55:32Z, tier M) names git42 + the subject
   row id, its parent is the git3 wave commit (`ed41d45f`, tier M), its parent diff adds
   exactly `studies/git42-pool-health-lease-renewal-1212.md` (442 lines, blob `b7de87ac`),
   and that blob is still present at HEAD with the identical hash (measured 2026-12-12).
   Exactly one commit in `git log --all -- <file>` touches that file (count 1, measured
   2026-12-12), so the study is not a transient payload and the "cite the landed sha for
   transient files" rule is restated rather than exercised here. The prior wave's
   `406e2828` deletion remains the canonical example of a transient file.
2. **No builder squash is reachable, so squash equivalence is NIC — not PASS-EQUIV.**
   `git log --all --grep=t_2612121034384977bc` returns exactly one commit (the landed
   squash, measured 2026-12-12), and no `origin/burst/` branch is keyed to this row.
   Unlike the last flip of this wave (git4, whose builder squash `5395ac28` is reachable
   and byte-identical at file/blob level), here there is no builder tree to compare, so
   neither PASS-EQUIV nor PASS-ID can be graded — the honest label is NIC. The brief's
   "verify squash equivalence yourself" is discharged as "no builder head in clone reach"
   for this row, which is 1 of the 8 in this wave needing that discharge (git43's subject
   is the other one I can confirm).
3. **READY->LANDED latency and first-try are unmeasurable for this row.** Claim/SEEN/
   READY/FIX seconds are NIC (no board DB in clone, `.gitignore:8`); the payload's own
   READY line gives the branch and defers the sha to the row note, so even the sha match
   is unavailable. The computable intervals are filing->landed 4854 s and
   filing->flip 5026 s (derived D+M / D+B, 2026-12-12), with landed->flip 172 s (derived
   M+B). Bounded negatives, stated as such: exactly one landed commit in
   `git log --all --grep=t_2612121034384977bc`, no FIX commit and no brief-404/mirror-lag
   artefact for this row in the clone (NIC). Any sentence of the form "git42 landed
   first-try after a N-minute READY wait" would invent a READY second; this study writes
   none.
4. **Two clocks, same order for the enumerated 8; the subject sits mid-wave.** The
   subject is 5th of 8 on both clocks with a 172 s lag — 2 s below the wave median of
   174 s (derived M+B), against the head's 185 s and the tail's 138 s. Lags shrink
   monotonically along the chain, a cadence artefact of the lander's 2 s/flip hub cadence
   against the squash's 6 s/commit git cadence, never a per-row latency. The subject's
   172 s is 196 s below the prior wave's enumerated median of 368 s
   (`studies/git4-wave37-landing-1212.md:185`, 2026-12-12), a cadence change to describe.
5. **The wave flipped rows 34m26s past the payload's stated lease renewal-until instant
   — and that is a re-read trigger, not a lapse finding.** E1 (tier B) says renewed until
   2026-12-12T11:23:58Z; the flips ran 11:58:12Z-11:58:30Z (tier B); 2066 s derived (D).
   E11 (tier B) puts ~40 min of channel lag on E1 itself, so lapse and survival are both
   unprovable from the brief clock — NIC until R1 `lead_renewal_read_live` runs. The
   fleet action is owned (C7-SELF-BLOCK/H10): the lead re-reads the renewal instant off
   the board after every landing wave, and a wave that flips past a renewal-until second
   without that re-read has no citable hold at all. The payload's R1 is precisely that
   row, still unrun in clone reach (NIC).
6. **No pin test guards this row — and none is expected.** The row added a study markdown
   only (no code, no rule), so there is no `tests/` or `tools/` entry naming this row id
   or its file (grep 2026-12-12, 0 hits). Its check is the brief's `grep -cE` date count
   and `git status`, not a pytest. Absence of a pin test is not a defect for a study row,
   only a statement that no automated red/green evidence exists for its content.
7. **This wave is fully enumerated (no unenumerated commits), unlike the prior one.** All
   8 hub `done_at` seconds are in the brief (tier B) and all 8 git commits are in the
   chain (tier M); no hub second is borrowed from the git clock. The only above-median gap
   is the 31 s between git9 (11:55:41Z) and git4 (11:56:12Z) (tier M), the tail landing
   after the wave's planner row — a description, not a pause.
8. **Seat landing does not clear a seat's other rows, and an audit of an audit keys by
   row id.** The brief names no blocked row for git42 (tier B), unlike git6 and git4
   (tier B); none is identifiable in this clone (tier NIC). The payload is itself a
   study, and this audit row will itself be audited only if keyed by its own row id
   (the audit-of-an-audit trap flagged at `studies/git39-wave176-landing-1212.md:1` and
   `studies/git4-wave176-landing-1212.md:256-259`, 2026-12-12); this audit keys by
   t_2612121034384977bc throughout and reports the standing-row question as NIC rather
   than answering it.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed, in a git-reachable
   artefact** — newest READY (branch, sha, at, by), SEEN second, FIX-check result, builder
   head sha — before the burst branch dies. This wave is the cost again: for the subject
   row on 2026-12-12 every gate-leg second is NIC forever from clone evidence (the payload
   even deferred its READY sha to the row note), and only the squash commit survives. The
   READY leg is the one `land_gate.py:141` needed ("SEEN before READY"), and it is exactly
   the one the clone never keeps.
2. **Run R1 `lead_renewal_read_live` after every landing wave and record the re-read on
   the wave note.** This wave flipped 8 rows 34m26s past the stated renewal-until instant
   (11:23:58Z, tier B) with a channel known ~40 min stale (E11); both lapse and survival
   are unprovable until the instant is re-read live. That re-read is a step the lead takes
   itself (C7-SELF-BLOCK), and until it runs, no fleet count keyed to lease authority is
   citable — the payload shipped the measurable check; the follow-up is the run.
3. **Record the builder head sha where the squash can be diffed against it** (landed
   commit body or LANDED note). Here no builder head is reachable at all (NIC), so
   equivalence cannot even reach PASS-EQUIV at file level; git4's subject in this same
   wave shows the alternative — a recorded head made PASS-EQUIV at blob level possible.
4. **Enumerate all hub `done_at` seconds for a wave before ranking hub positions.** This
   wave is the easy case (all 8 enumerated, tier B); write "5th of 8 (hub) / 5th of 8
   (git)" and never borrow a hub second from the git clock. The habit matters when the
   count is 23 of 25. A 172 s lag is a cadence artefact, not a per-row latency.
5. **Grade every landing in separate totals** — git identity (M, PASS-ID at tree level),
   gate legs (B/NIC), payload lifecycle (M, persists at blob `b7de87ac`), lease/pool
   health (B/NIC) — and never merge them into one "verified". Subject verdict: PASS-ID at
   tree level (M, ancestor of HEAD, single file, row id in subject), squash equivalence
   NIC (no builder head), flip second tier B, latency and first-try NIC, no pin test
   (study row, prose deliverable).
6. **Keep seat and row apart in every fleet count.** A seat landing one row in a wave
   (git42 here, tier B+M, 2026-12-12) leaves its other rows untouched, and the brief's
   blocked rows for git6/git4 are separate rows from their landed ones; seat-keyed
   tallies would silently clear or double-count them — and would double-count
   audit-of-audit rows whose subject is itself a landing study.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_26121212021652ea93 (hub tier B: flip window 2026-12-12T11:58:12Z-11:58:30Z, 8 enumerated `done_at` incl. subject 11:58:24Z as 5th flip, probe 2026-12-12T11:59:46Z OPEN=0, scoped landed >=801, fill16/fill23 brief-404, git15/git2 FIX round-1, 7 HELP-blocked + git4 READY-flipped blocked) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | Subject's landed payload `studies/git42-pool-health-lease-renewal-1212.md` (442 lines, blob `b7de87ac`; board evidence E1-E11 tier B: renewal-until 2026-12-12T11:23:58Z, census freeze 2026-12-12T10:24:31Z-10:28:04Z, ~40 min channel lag, R1 `lead_renewal_read_live`; READY line 439 naming branch `burst/t_2612121034384977bc`) | 2026-12-12 | tool, measured (within 60d) |
| S3 | This round's git replay at HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77`, freeze 2026-12-12T16:45:02Z (subject commit `cfda7532` parent `ed41d45f` tree `9d4f0776` blob `b7de87ac` persistence, ancestor check, builder-squash absence via `git log --all`, 8-commit chain from `ff764c8528bf`, lag/gap arithmetic, pin-test grep, file count) | 2026-12-12 | tool, measured (within 60d) |
| S4 | `studies/git4-wave176-landing-1212.md` (same-wave last-flip audit: shared wave table incl. the git42 row 11:55:32Z -> 11:58:24Z lag 172, wave median lag 174 s, prior-wave median 368 s, PASS-EQUIV file-level precedent for the row WITH a reachable builder squash, audit-of-an-audit caveat at 256-259) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/git43-wave176-landing-1212.md` (same-wave first-flip audit: tier discipline M/B/D/NIC, gate-leg table shape, `opencode.json` scope-note precedent 7-10, first flip 11:58:12Z lag 185 s) | 2026-12-12 | tool (within 60d) |
| S6 | `superleader/land_gate.py` (note-chain leg forms READY/SEEN/FIX at 43-59 and the `decide()` proof set at 110-159, "SEEN before READY" at 141; last touch `2bc5454`) | 2026-12-09 | tool (within 60d) |
| S7 | `burst/supervisor.py` (note write path `/api/v2/tasks/%s/update` at 90-91, claim at 93-94, hub base at 29; last touch `e7b1c4a`) | 2026-12-12 | tool (within 60d) |
| S8 | `tests/test_fill23_claim_to_land_1210.py` (row-id filing decode as YYMMDDHHMMSS UTC, lines 145-149; last touch `ba08c52`) | 2026-12-11 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule, lines 5-6 and 30, applied to S1-S8; last touch `1a4a4c6`) | 2026-12-10 | tool (within 60d) |

9 dated sources; all are within 60 days of 2026-12-12, so the 2-year method class is not
needed. Hub note seconds (claim/SEEN/READY/FIX) are absent (NIC) wherever graded above;
nothing hub-side was re-measured in this clone, and no number above rests on an invented
timestamp. The lease readings in the cross-check section are arithmetic on tier-B
instants relayed inside the payload (S2), labelled D, and are never upgraded to M.

## Risks

- The brief's hub seconds are tier B: if the brief misstates the subject `done_at`, the
  172 s lag and the "5th of 8" position shift with it; both are re-derivable from the
  same enumeration, and the git identity (M) does not depend on them.
- E1's ~40 min channel lag (E11, tier B) cuts both ways: it is why the lease cross-check
  proves neither lapse nor survival, and it is why any future study citing the instant
  without a live re-read repeats the payload's own R1 debt.
- If a builder squash for this row later becomes reachable (a pruned `origin/burst/`
  branch restored), the NIC squash-equivalence grade should be re-run to PASS-EQUIV; the
  commit `cfda7532` and blob `b7de87ac` are the anchors for that re-check.
- This audit is itself a row whose landing will be audited only if keyed by
  t_26121212021652ea93; nothing here should be re-attributed to the subject's row id.

## FILES

One file: `studies/git42-wave176-landing-1212.md` (this study only).

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave176-landing-1212.md` must be
>= 5; `git status` shows only this file added by this row (the pre-existing unstaged
harness `opencode.json` edit excluded, see Scope note — never staged).
Measured 2026-12-12 by the builder and re-checked by the checker sub-agent after this
line was final: grep count `90` (exit 0; >= 5 required); freshness
`python3 tools/study_freshness_check.py studies/git42-wave176-landing-1212.md`
exit `0` (tool output: `dated=15 oldest=2026-12-09 reference=2026-12-12`); `git status
--porcelain` shows 2 lines — the `??` line for this study plus the pre-existing ` M
opencode.json` harness edit (never staged, see Scope note); full suite `python3 -m pytest
-q` recorded below after the checker re-run.

Full suite (`python3 -m pytest -q`, checker sub-agent re-run this session, 2026-12-12):
exit `0`, last line `5093 passed, 4 skipped, 312 xfailed in 82.00s (0:01:22)` — also
carried on this row's RESULT line.

## READY

READY: branch `burst/t_26121212021652ea93`; tip sha on the row note (supervisor pushes).
One new file: `studies/git42-wave176-landing-1212.md`. CHECK output and the full-suite
last line are recorded above in §CHECK with their measured values, per Done-when 3.
Date: 2026-12-12