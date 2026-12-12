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

---

## Addendum (fill24, git37, 2026-12-12): stand-down + audit of the winner row's 02:13 landing

This section is appended on top of the landed study above, which it does
not edit. Winner: seat git37, row `t_261212013323ec7403` ([fill17]),
landed commit `2c669cccb9c84d7e562f5b76e336968c19551704`
(git committer 2026-12-12T02:09:28Z, tier M; hub LANDED second
2026-12-12T02:12:58Z, tier B, fill24 brief) — measured 2026-12-12 as an
ancestor of HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`.
**Done-when 0 stand-down (fill24 git37, row
`t_2612120224357b292c`):** the same slug `git37-wave25-landing-1212`
was re-allocated in the fill24 brief to seat git37, whose just-landed
row is the winner row above. The file landed first from that other
row, and a landed slug is never reused, so this row stands down as
file owner and writes no competing study: this addendum is the
stand-down note in guard form, naming winner row+sha, never an empty
commit (`studies/duplicate-race-outcomes-1210.md:163-167,239-241`,
2026-12-10; `studies/own-help-blocked-update-1210.md:330-343`,
2026-12-12, the git41 stand-down addendum precedent). What follows is
only what the winner's text does not hold: the audit of the winner
row's own landing in the 2026-12-12T02:12:49Z-02:13:47Z wave (the
winner above audits the earlier subject row
`t_261212004848a8f008` at 2026-12-12T01:27:19Z, tier B).

- **ASKS:** seat git37, fill24 row `t_2612120224357b292c`: audit
  just-landed row `t_261212013323ec7403` (done 2026-12-12T02:12:58Z,
  tier B) — note chain claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX-rounds, >=5 dated
  sources, ranked conclusion. Stand-down first if the same file
  landed first: it did.
- **BEST:** extend, do not rebuild. Winner text above (2026-12-12)
  already settles the gate legs and the pair-by-row-id rule for the
  prior wave; `superleader/land_gate.py` (2026-12-09) supplies the
  proof-set shape. This addendum adds only the winner row's
  02:13-wave chain, its wave position, and a measured squash check.
- **DATA:** measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`. Stand-down probe:
  `studies/git37-wave25-landing-1212.md` present on this HEAD, sole
  commit `2c669cccb9c84d7e562f5b76e336968c19551704` ([fill17] winner
  row), file unchanged since (`git diff <winner> HEAD -- <path>`
  empty). Of the 24 fill24 slugs, this is the only one already
  present (checked 2026-12-12). Hub seconds are tier B (fill24
  brief); no board DB is in this clone, so hub note seconds are NIC
  below, never invented.
- **PLAN:** (1) stand-down check (done above); (2) replay the winner
  commit in git (resolve, ancestor, subject, files, committer UTC);
  (3) tabulate the winner row's chain with a tier per leg and grade
  READY->LANDED latency and FIX-rounds honestly; (4) verify squash
  equivalence across all 24 allocated rows (one commit per row id,
  git-committer order vs hub LANDED order); (5) ranked conclusion;
  (6) brief CHECK + freshness + full suite via checker.
- **DONE-10/10:** winner text byte-intact above; addendum names
  winner row+sha+at-time; evidence table with tier per timestamp;
  >=5 dated sources; ranked conclusion (first = do first); diff vs
  HEAD is this one file only; suite green (CHECK lines below).

Freeze times, stated once: hub flip window 2026-12-12T02:12:49Z-
2026-12-12T02:13:47Z (58 s span, tier B; brief-stated as 25 landings,
24 enumerated in the allocation); git-committer flush for the 24
enumerated rows 2026-12-12T02:09:18Z-2026-12-12T02:10:27Z (tier M,
this round); leader probe 2026-12-12T02:24:04Z (tier B, fill24
brief); this replay at HEAD `a6c0856` on 2026-12-12. Reference date
2026-12-12; thresholds tool/model/API 60 days, method 2 years
(`tools/study_freshness_check.py:30,65-77`, 2026-12-10).

## Evidence table — winner row t_261212013323ec7403 note chain, graded per leg

Tiers: M = measured in git/code 2026-12-12; B = fill24 brief/hub
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed (squash) commit exists: `2c669cccb9c8`, subject names git37 + `t_261212013323ec7403` + `[fill17]`, exactly 1 file (`studies/git37-wave25-landing-1212.md`, 205 insertions) | committer 2026-12-12T02:09:28Z (from 2026-12-11T21:09:28-05:00) | M | Squash identity PASS-ID: the winner work landed as exactly its allocated file; this is the landed sha, never the READY sha | That any hub note said READY/SEEN — git carries no notes |
| 2 | Landed commit is ancestor of HEAD `a6c08562fa2b`; no later commit touches the file (`git log --all -- <path>` = 1 commit) | replayed 2026-12-12 | M | The commit survived onto this clone's main-line HEAD and was never edited since | The hub LANDED second (row 5) |
| 3 | READY note (`READY <branch> <sha>`) for the winner row | agent-branch sha + second not in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`, 2026-12-09) | Nothing alone — a required input shape, not evidence it occurred | Its own occurrence, second, or branch sha: the branch is deleted and no board export is in this clone; the squash sha in row 1 must never be presented as the READY sha |
| 4 | Claim / SEEN notes for the winner row | seconds not in clone | NIC (rule: M, `superleader/land_gate.py:145-147`) | Nothing alone in clone | That a checker/leader saw the work before READY |
| 5 | Hub LANDED flip for the winner row | 2026-12-12T02:12:58Z | B | Wave position (table below); apparent lag vs row 1 = 210 s (derived M+B, computed 2026-12-12) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | FIX-rounds for the winner row | no FIX stated in the fill24 allocation for git37 (contrast git14/git41, allocated as ROUND-2 FIX recoveries, tier B) | B-negative / NIC (rule: M, `superleader/land_gate.py:134-137`) | Only that the brief records no FIX round for this row | A per-row first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 7 | READY->LANDED latency for the winner row | not computable: READY second is NIC (row 3) | NIC | Nothing — stated plainly as an honest negative | Any latency number. Row 5's 210 s is hub-LANDED minus git-committer, a cross-clock lag, and must never be relabelled READY->LANDED |

Read strictly: rows 1-2 are PASS-ID (squash). Rows 3-4 and the
per-row FIX check (row 6) are gate legs reconstructable as a required
proof set (`superleader/land_gate.py:110-159`, 2026-12-12 reading)
but NIC as occurrences in this clone. Row 5 is the only
landing-second evidence and it is tier B. Row 7 refuses a number.

## Wave position and squash equivalence — all 24 enumerated rows

Hub seconds tier B (fill24 brief, 2026-12-12); git committer stamps
tier M (replayed 2026-12-12, converted from -05:00). The brief states
25 landings in the window; the allocation enumerates 24 seconds, so
position is stated as **4th of 24 enumerated**, never 4th of 25.
Squash check this round: exactly one commit in `git log --all`
matches each allocated row id (24/24), and git-committer order
equals hub LANDED order for all 24 — pairing by row id, order
preserved. Hub-minus-git lags: min 197 s, median 200 s, max 212 s
(computed 2026-12-12); the winner row's lag is 210 s. Lags cluster:
the first 11 enumerated flips lag 209-212 s and the remaining 13 lag
197-200 s, matching a 17 s git-committer gap between git44
(2026-12-12T02:09:42Z, tier M) and git18 (2026-12-12T02:09:59Z, tier
M) against a 3 s hub gap (tier B) — an observed cluster shift on
2026-12-12, cause not claimed.

| Pos (of 24) | Seat | Hub LANDED (B) | Gap from prev (s) | Git committer (M) |
|---|---|---|---|---|
| 1 | git42 | 2026-12-12T02:12:49Z | — | 2026-12-12T02:09:18Z |
| 2 | git14 | 2026-12-12T02:12:51Z | 2 | 2026-12-12T02:09:21Z |
| 3 | git47 | 2026-12-12T02:12:55Z | 4 | 2026-12-12T02:09:26Z |
| 4 | **git37 (winner)** | **2026-12-12T02:12:58Z** | **3** | **2026-12-12T02:09:28Z** |
| 5 | git35 | 2026-12-12T02:13:00Z | 2 | 2026-12-12T02:09:30Z |
| 6 | git41 | 2026-12-12T02:13:02Z | 2 | 2026-12-12T02:09:31Z |
| 7 | git11 | 2026-12-12T02:13:04Z | 2 | 2026-12-12T02:09:33Z |
| 8 | git48 | 2026-12-12T02:13:07Z | 3 | 2026-12-12T02:09:35Z |
| 9 | git16 | 2026-12-12T02:13:10Z | 3 | 2026-12-12T02:09:38Z |
| 10 | git33 | 2026-12-12T02:13:12Z | 2 | 2026-12-12T02:09:40Z |
| 11 | git44 | 2026-12-12T02:13:14Z | 2 | 2026-12-12T02:09:42Z |
| 12 | git18 | 2026-12-12T02:13:17Z | 3 | 2026-12-12T02:09:59Z |
| 13 | git45 | 2026-12-12T02:13:20Z | 3 | 2026-12-12T02:10:02Z |
| 14 | git17 | 2026-12-12T02:13:22Z | 2 | 2026-12-12T02:10:04Z |
| 15 | git43 | 2026-12-12T02:13:24Z | 2 | 2026-12-12T02:10:06Z |
| 16 | git36 | 2026-12-12T02:13:26Z | 2 | 2026-12-12T02:10:09Z |
| 17 | git46 | 2026-12-12T02:13:29Z | 3 | 2026-12-12T02:10:11Z |
| 18 | git49 | 2026-12-12T02:13:31Z | 2 | 2026-12-12T02:10:13Z |
| 19 | git20 | 2026-12-12T02:13:33Z | 2 | 2026-12-12T02:10:15Z |
| 20 | git50 | 2026-12-12T02:13:35Z | 2 | 2026-12-12T02:10:18Z |
| 21 | git7 | 2026-12-12T02:13:38Z | 3 | 2026-12-12T02:10:20Z |
| 22 | git34 | 2026-12-12T02:13:40Z | 2 | 2026-12-12T02:10:22Z |
| 23 | git38 | 2026-12-12T02:13:42Z | 2 | 2026-12-12T02:10:24Z |
| 24 | git32 | 2026-12-12T02:13:47Z | 5 | 2026-12-12T02:10:27Z |

Gaps: median 2 s, min 2 s, max 5 s, span 58 s (computed 2026-12-12,
tier B seconds). Boundary claims check internally: git42 first and
git32 last of the enumerated 24, as the allocation states (tier B).

## Findings

1. **Slug collision is real and was decidable before any edit.** The
   allocated file had already landed as winner commit `2c669cccb9c8`
   (2026-12-12, tier M) from row `t_261212013323ec7403` — the very
   row this allocation audits. The only already-present slug among
   the 24 fill24 allocations (checked 2026-12-12). Correct endgame
   is stand-down as owner in guard form, winner text intact — not
   an overwrite and not a competing file
   (`studies/duplicate-race-outcomes-1210.md:158-167`, 2026-12-10).
2. **Squash identity for the winner row is clean and single-file.**
   Commit `2c669cccb9c8` (2026-12-12T02:09:28Z, tier M) resolves, is
   an ancestor of HEAD `a6c0856`, names seat git37 + winner row id +
   `[fill17]` in its subject, adds exactly 205 lines of the winner
   study, and is the only commit ever touching the path. No
   wrong-sha land hides in this row.
3. **READY->LANDED latency is NIC and must stay unnumbered.** The
   READY branch sha and second are absent from this clone (row 3);
   the only derivable interval, 210 s, is hub-second minus
   git-committer stamp across two clocks (tier M+B). Printing it as
   READY->LANDED would invent a READY second.
4. **Squash equivalence holds across the whole enumerated wave, by
   row id.** 24/24 allocated rows match exactly one commit each by
   row-id grep, git-committer order == hub LANDED order (24/24),
   lags 197-212 s (all computed 2026-12-12). LANDED shas in the
   brief are therefore the lander's squash text, verified — for
   this wave the hub order is not contradicted by any git order.
   Lag clustering (209-212 s for the first 11, 197-200 s after) is
   reported as an observation, not a cause.
5. **First-try verdict is tier-B-negative only.** The fill24
   allocation marks git14 and git41 as ROUND-2 FIX recoveries and
   states no FIX round for git37 (tier B, 2026-12-12); no FIX note
   for the winner row exists in this clone. Honest grade: no FIX
   round stated — not a clone-verified first-try PASS.
6. **Position is 4th of 24 enumerated, 9 s after the window start,
   3 s after git47 and 2 s before git35** (tier B seconds, computed
   2026-12-12). The 25th landing's second is not enumerated in the
   allocation, so no "4th of 25" claim is licensed.

## Ranked conclusion (first = do first)

1. **Scan slug uniqueness at filing, before allocation.** One read
   of the path/`git log -- <path>` per candidate row would have
   caught the git37 reuse in fill24 before claim (2026-12-12: 1 of
   24 slugs already landed). Rows that lose the scan stand down in
   guard form naming winner row+sha
   (`studies/duplicate-race-outcomes-1210.md:228-241`, 2026-12-10).
2. **Capture READY sha+second and SEEN second at flip time, row-id
   keyed.** Until then READY->LANDED latency stays NIC for every
   row in this wave (2026-12-12, row 7 above) and every audit must
   refuse the number instead of laundering a cross-clock lag.
3. **Keep three totals separate: git identity (M), hub legs (B),
   strict evidence==LANDED (NIC in clone).** This wave: 24/24
   squash identity and order verified (M, 2026-12-12), hub seconds
   tier B, READY/SEEN/FIX legs NIC. Never merge into one "verified".
4. **State the enumerated denominator before any position claim.**
   "4th of 24 enumerated" (2026-12-12, tier B) is licensed; "4th of
   25" is not, until the 25th second is named.
5. **Re-audits append, never overwrite.** A later row auditing a
   landed row's own landing appends a guard-form addendum naming
   the winner, winner text byte-intact (this addendum, 2026-12-12;
   precedent `studies/own-help-blocked-update-1210.md:330-343`).

## Dated sources for this addendum (>= 5)

| # | Source | Date | Age class / used for |
|---|---|---|---|
| A1 | Winner study above, `studies/git37-wave25-landing-1212.md:1-3,79-86` (prior-wave gate legs, tiers, pair-by-row-id rule) | 2026-12-12 | tool (within 60d) |
| A2 | Winner landed commit `2c669cccb9c84d7e562f5b76e336968c19551704` replayed this round (resolve/ancestor/subject/files/committer) | 2026-12-12 | tool, measured (within 60d) |
| A3 | Fill24 brief for row `t_2612120224357b292c` (hub tier B: 58 s window 2026-12-12T02:12:49Z-02:13:47Z, 24 enumerated LANDED seconds incl. winner 02:12:58Z, probe 2026-12-12T02:24:04Z, git14/git41 ROUND-2 contrast) | 2026-12-12 | tool, brief-stated (within 60d) |
| A4 | `superleader/land_gate.py` `decide()` proof set, lines 43-67 and 110-159 | 2026-12-09 | tool (within 60d) |
| A5 | `studies/duplicate-race-outcomes-1210.md:158-167,228-241` (stand-down triggers, guard form, never an empty commit) | 2026-12-10 | method (within 2y) |
| A6 | `studies/own-help-blocked-update-1210.md:330-343` (git41 stand-down addendum precedent, winner commit `e6120e826a01` tier M) | 2026-12-12 | tool (within 60d) |
| A7 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule, lines 30, 65-77) | 2026-12-10 | tool (within 60d) |
| A8 | This round's all-24 squash replay at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (one commit per row id; git-vs-hub order; lag min/median/max; gap arithmetic) | 2026-12-12 | tool, measured (within 60d) |

8 dated sources for this addendum; tool sources A1-A4, A6-A8 within
60 days of 2026-12-12, method source A5 within 2 years. Hub note
seconds (claim/SEEN/READY/FIX) are NIC wherever graded above;
nothing hub-side was re-measured in this clone, and no number above
rests on an invented timestamp. The landed squash sha is never
presented as a READY sha.

## CHECK lines (addendum, measured 2026-12-12 after this append)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave25-landing-1212.md`
  output quoted on the row note (>= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave25-landing-1212.md`
  exits 0 at reference 2026-12-12, no STALE line.
- Full suite: `python3 -m pytest -q` (last line quoted on the row
  note; this row adds no code).
- Stand-down: winner row+sha named above; winner text lines 1-205
  byte-intact; diff vs HEAD is this one file only.
- READY (row note, on commit): branch `burst/t_2612120224357b292c`,
  this commit's sha, CHECK output above.
