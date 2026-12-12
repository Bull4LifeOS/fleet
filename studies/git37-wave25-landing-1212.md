# Wave-25 landing at 01:27:19Z: git37 audit-complete row — what proof the lander could have seen

Slug: `git37-wave25-landing-1212` · Date: 2026-12-12 · Seat: git37 · Row: t_261212013323ec7403 · Subject row: t_261212004848a8f008

FILES: studies/git37-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git37, `wave25-audit-complete`,
  t_261212004848a8f008, brief-stated landed 2026-12-12T01:27:19Z): what proof
  could the lander have seen at landing time? Deliverable: this one file —
  evidence table of the subject row's note chain with timestamps, >=5 dated
  sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The predecessor study
  `studies/wave25-audit-complete-1210.md` (git37, 2026-12-12) tabulated the
  earlier 02:16 wave 25/25 and settled which legs a clone can verify at all;
  `superleader/land_gate.py` (2026-12-09) is the in-tree rule a lander mirrors.
  This study adds only the subject row's landing-time reconstruction: the gate
  legs the lander could see, the git identity of the landed commit replayed
  this round, and the subject's position in the brief-stated 01:27 wave.
  No `burst_lander` implementation exists in this clone, so hub seconds stay
  tier B and are never upgraded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `73d19559f212892c985e7a4aca96bf4cb9c04d9e` (committer
  2026-12-11T20:52:47-05:00 = 2026-12-12T01:52:47Z). Subject commit
  `293b3fce8e296569d3718474b5ce2a3d77f8356b` resolves, is an ancestor of HEAD,
  names seat git37 + the subject row id in its subject, and adds exactly the
  predecessor study file (1 file, 263 insertions). Brief-stated (tier B, hub):
  25-row flip window 2026-12-12T01:26:49Z-01:27:42Z (53 s) and the subject's
  LANDED second 2026-12-12T01:27:19Z. No board DB in clone (`.gitignore`
  excludes `.superleader/`), so per-note READY / SEEN / FIX seconds for the
  subject row are absent unless git verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, committer UTC
  converted from -05:00); (3) read `land_gate.decide()` as the lander-mirror
  proof set and grade each leg M (git/code) vs B (hub brief) vs NOT-IN-CLONE;
  (4) tabulate the subject's position among the 17 LANDED seconds the brief
  enumerates; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave25-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  `git status` shows only this studies file added by this row (the
  pre-existing harness `opencode.json` edit predates this row, is untouched,
  and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

"Audit-complete" is the subject study's title, not a landing criterion: the
word `audit` does not occur in `superleader/land_gate.py` (grep, 2026-12-12,
exit 1). So what did the lander actually have to see before flipping the
subject row at the brief-stated second 2026-12-12T01:27:19Z? This study
answers from the gate the lander mirrors plus the landed commit itself, and
says plainly which legs no clone evidence can supply after the fact.

Freeze times, stated once: git wave window for the predecessor's earlier
02:16 wave 2026-12-11T02:11:44Z-2026-12-11T02:14:28Z (replayed 2026-12-12 in
the predecessor study); hub flip window for this wave
2026-12-12T01:26:49Z-2026-12-12T01:27:42Z (53 s, brief-stated, tier B);
subject git committer stamp 2026-12-12T01:24:43Z (tier M, converted from
2026-12-11T20:24:43-05:00); this replay at HEAD `73d1955` on 2026-12-12,
after the brief's leader probe at 2026-12-12T01:32:52Z.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/wave25-audit-complete-1210.md` (git37, 2026-12-12) | Earlier wave tabulated 25/25; strict evidence==LANDED 0/25 verifiable from clone; later-FIX and exact SEEN seconds absent per row; pair by row id, never by wall clock | It grades the audit's legs, not the lander's proof at the subject's own landing second (2026-12-12T01:27:19Z, tier B) |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one (or an earlier same-sha READY that had one, no intervening FIX) | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |
| `tests/test_wave25_proof_completion_1210.py` (git37, 2026-12-11) | Names the earlier wave's 8 unsampled rows and replays their identity | Identity only; no landing-time proof set |
| `studies/evidence-sha-discipline-1210.md` (2026-12-11) | Three-SHA definitions (landed / READY / evidence target) | Definitions reused here; this study applies them to one named landing |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed commit exists: `293b3fce8e29`, subject names git37 + t_261212004848a8f008, 1 file (`studies/wave25-audit-complete-1210.md`, 263 insertions) | committer 2026-12-12T01:24:43Z | M | The subject work landed as exactly its allocated file; identity PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 2 | Landed commit is ancestor of HEAD `73d19559f212` | replayed 2026-12-12 | M | The commit survived onto main-line HEAD of this clone | The hub LANDED second (row 5) |
| 3 | READY note (`READY <branch> <sha>`) naming this commit | second not in clone | NIC (form: M, `land_gate.py:43-47,62-67`) | Nothing alone — it is a required input shape, not evidence it occurred | Its own occurrence/second; only the landed commit (row 1) corroborates that shas matched |
| 4 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:145-147`) | Nothing alone in clone | That a checker/leader actually saw the work — the exact leg the predecessor found absent per row (2026-12-12) |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T01:27:19Z | B | Position in the wave (table below); apparent lag vs row 1 is 156 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | No FIX after the newest READY (K05) | no FIX second in clone | NIC (rule: M, `land_gate.py:134-137`; K05 in kit) | A hold condition that did not fire, if the hub chain is as brief-stated | A per-row pass: "none stated" is a tier-B negative (predecessor, 2026-12-12), never printed as PASS |

Read strictly: rows 1-2 are PASS-ID for the subject. Rows 3, 4, 6 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 5 is the only landing-second evidence and it is tier B. Any sentence of
the form "the lander saw SEEN at HH:MM:SS" for this row would invent a
timestamp; this study does not write one.

## Wave position — the 17 LANDED seconds the brief enumerates

All seconds tier B (brief, 2026-12-12); order and gaps computed 2026-12-12.
The full wave is brief-stated as 25 flips in 53 s
(2026-12-12T01:26:49Z-2026-12-12T01:27:42Z); the 8 flips before
2026-12-12T01:27:06Z are not enumerated in the allocation, so position is
stated as 7 of 17 enumerated, never 7 of 25.

| Pos (of 17) | Seat | LANDED (B) | Gap from prev (s) |
|---|---|---|---|
| 1 | git35 | 2026-12-12T01:27:06Z | — |
| 2 | git6 | 2026-12-12T01:27:08Z | 2 |
| 3 | git39 | 2026-12-12T01:27:10Z | 2 |
| 4 | git31 | 2026-12-12T01:27:12Z | 2 |
| 5 | git32 | 2026-12-12T01:27:14Z | 2 |
| 6 | git13 | 2026-12-12T01:27:17Z | 3 |
| 7 | **git37 (subject)** | **2026-12-12T01:27:19Z** | **2** |
| 8 | git34 | 2026-12-12T01:27:21Z | 2 |
| 9 | git16 | 2026-12-12T01:27:23Z | 2 |
| 10 | git47 | 2026-12-12T01:27:25Z | 2 |
| 11 | git48 | 2026-12-12T01:27:27Z | 2 |
| 12 | git42 | 2026-12-12T01:27:29Z | 2 |
| 13 | git20 | 2026-12-12T01:27:32Z | 3 |
| 14 | git43 | 2026-12-12T01:27:34Z | 2 |
| 15 | git46 | 2026-12-12T01:27:38Z | 4 |
| 16 | git44 | 2026-12-12T01:27:40Z | 2 |
| 17 | git21 | 2026-12-12T01:27:42Z | 2 |

Span of the enumerated 17: 36 s (2026-12-12T01:27:06Z-01:27:42Z); gaps
2 s except three gaps of 3 s and one of 4 s (median 2 s, min 2, max 4;
computed 2026-12-12). The brief's boundary claims for this subset check out
as stated: git35 is the first enumerated flip and git21 the last flip of the
25-wave (tier B) — an internal-consistency check only, not a re-measurement.

## Findings

1. **The lander's proof was gate-shaped, not audit-shaped.** Landing required
   the four `decide()` legs — newest READY, sha prefix-matching head, SEEN in
   window, no later FIX (`superleader/land_gate.py:110-159`, 2026-12-09).
   The subject's "audit-complete" tabulation (25/25, three honest totals) is
   study content the READY carried, evidenced to a SEEN author by the study's
   own CHECK line — it is not itself a gate input (no `audit` term in the
   gate, grep 2026-12-12).
2. **Git identity for the subject is clean and single-file.** Commit
   `293b3fce8e29` (2026-12-12T01:24:43Z, tier M) resolves, is an ancestor of
   HEAD `73d1955` (2026-12-12), names the subject row id, and adds only the
   predecessor study. No wrong-SHA land hides in this row.
3. **The three hub legs remain NIC and unupgradeable from the clone.** READY
   second, SEEN second, and per-row FIX check are absent in clone — the same
   verdict the predecessor reached for the earlier wave on 2026-12-12
   (strict evidence leg 0/25 verifiable, later-FIX/SEEN unstated per row).
   The honest subject verdict is therefore PASS-ID for identity plus
   tier-B for the flip second, with gate legs reconstructed, not observed.
4. **Two clocks, paired by row id only.** Git committer stamp
   2026-12-12T01:24:43Z (M) vs hub LANDED second 2026-12-12T01:27:19Z (B):
   apparent 156 s lag, derived across tiers. Pairing is licensed by the row
   id inside the commit subject, not by the 156 s proximity; the predecessor's
   rule (2026-12-12) applies unchanged.
5. **Wave cadence is uniform enough that position is evidence, not noise.**
   Median gap 2 s across 16 gaps (2026-12-12, tier B seconds): the subject at
   position 7 of 17 sits mid-stream, 13 s after the enumerated start
   (01:27:06Z -> 01:27:19Z). A claimed position far outside this cadence
   would need hub-side proof; none is needed here.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — newest
   READY (branch, sha), SEEN second, FIX-check result, branch head sha —
   before the burst branch dies. This wave proves the cost again: for the
   subject row on 2026-12-12 the gate legs are NIC forever from clone
   evidence, and only the landed commit survives.
2. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone) — as the
   predecessor did for the earlier wave (2026-12-12: 25/25 identity, 17/25
   independent, 0/25 strict verifiable). Never merge them into one "verified".
3. **State tier and freeze per timestamp, pair by row id.** Git stamps
   (M, converted from -05:00) and hub seconds (B) are different clocks
   (subject: 2026-12-12T01:24:43Z vs 2026-12-12T01:27:19Z); deriving a lag is
   allowed with tiers labelled, deriving identity from proximity is not.
4. **Enumerate the whole wave before ranking positions.** The allocation
   names 17 of 25 LANDED seconds (2026-12-12, tier B); the 8 flips at
   2026-12-12T01:26:49Z-01:27:05Z need seconds before any "7th of 25" claim.
   Until then write "7 of 17 enumerated".
5. **Keep "audit-complete" as a study claim with its own CHECK, not a gate
   word.** The lander lands on READY+SEEN+no-FIX+sha-match
   (`superleader/land_gate.py`, 2026-12-09); audit completeness is proven by
   the study's dated-source CHECK and 25/25 tabulation (predecessor,
   2026-12-12), which is what a SEEN author can actually eyeball.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/wave25-audit-complete-1210.md` (git37 predecessor study of the subject row: 25/25 tabulation, NIC legs, pair-by-row-id rule) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 110-159) | 2026-12-09 | tool (within 60d) |
| S3 | `tests/test_wave25_proof_completion_1210.py` (git37: names the earlier wave's unsampled 8, identity replay) | 2026-12-11 | tool (within 60d) |
| S4 | `studies/evidence-sha-discipline-1210.md` (three-SHA definitions) | 2026-12-11 | tool (within 60d) |
| S5 | `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y) |
| S6 | This round's git replay at HEAD `73d19559f212892c985e7a4aca96bf4cb9c04d9e` (subject commit `293b3fce8e29` resolve/ancestor/subject/files; UTC conversions; gap/median/position arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S7 | Brief for row t_261212013323ec7403 (hub tier B: 53 s flip window 2026-12-12T01:26:49Z-01:27:42Z, 17 enumerated LANDED seconds incl. subject 01:27:19Z, leader probe 2026-12-12T01:32:52Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S4, S6-S8 are within 60 days of 2026-12-12,
method source S5 within 2 years. Hub note seconds (READY/SEEN/FIX) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this clone,
and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave25-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
