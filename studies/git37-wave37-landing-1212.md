# Wave-37 landing 2026-12-12T06:19:51Z: git37 subject row audit — squash identity clean, READY legs not in clone

Slug: `git37-wave37-landing-1212` · Date: 2026-12-12 · Seat: git37 · This row: t_261212062348709dd5 · Subject row: t_2612120521120fcf3e (done 2026-12-12T06:19:51Z, brief-stated)

FILES: studies/git37-wave37-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git37, t_2612120521120fcf3e, brief-stated
  done 2026-12-12T06:19:51Z): audit its note chain (claim/SEEN/mirror ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try
  or FIX-rounds, brief-404/mirror lag if any; evidence table with
  timestamps, >=5 dated sources, ranked conclusion (first = do first).
  Deliverable: this one file only.
- **BEST:** Extend, do not rebuild. The subject row's own landed work is
  `studies/git37-wave34-landing-1212.md` (2026-12-12), which already graded
  its predecessor wave's legs NIC in clone; `superleader/land_gate.py`
  (2026-12-09) is the in-tree rule a lander mirrors. This study adds only
  the subject row's 06:19-wave reconstruction: git replay of its landed
  commit, its position among the 23 enumerated seconds, and the wave-wide
  order check. No board DB is in this clone, so hub seconds stay tier B
  and are never upgraded. `tools/test_study_door.py` does not exist in
  this clone (verified 2026-12-12); FIRST-GO is discharged by this
  in-file note, following the landed predecessors — the door's passing
  is not claimed.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (committer
  2026-12-12T01:53:20-05:00 = 2026-12-12T06:53:20Z). Subject commit
  `9d9e9262dd78ab07e8f212b21d23540d1b3b27ff` resolves, is an ancestor of
  HEAD, names seat git37 + the subject row id in its subject, and adds
  exactly 1 file (`studies/git37-wave34-landing-1212.md`, 248 insertions).
  Brief-stated (tier B, hub): wave window
  2026-12-12T06:18:08Z-06:20:17Z, subject LANDED second
  2026-12-12T06:19:51Z, leader probe 2026-12-12T06:23:03Z (OPEN=0 for the
  23 allocated seats). Per-note claim/SEEN/READY/FIX seconds are absent
  in clone (`.gitignore` excludes `.superleader/`), so no mirror-lag or
  brief-404 leg is claimable from clone evidence.
- **PLAN:** (1) stand-down check — allocated file absent (verified
  2026-12-12 before writing; brief CHECK red first: file missing, grep
  exit 2); (2) replay the subject commit in git (resolve, ancestor,
  subject, files, committer UTC converted from -05:00); (3) tabulate the
  subject's position among the 23 LANDED seconds the allocation
  enumerates and replay all 23 one-commit-per-row-id matches; (4) grade
  each chain leg M (git/code) vs B (hub brief) vs D (row-id decode) vs
  NIC; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave37-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  `git status`/`git show --stat` scope shows only this studies file in
  this row's commit (the pre-existing harness `opencode.json` edit
  predates this row, is untouched, and is excluded from the commit);
  full suite green via `python3 -m pytest -q`.

## Question

What proof could the lander have seen for the subject row at its
brief-stated landing second 2026-12-12T06:19:51Z, and what can a clone
replay prove after the fact? This study answers from the git identity of
the landed commit plus the gate shape in `superleader/land_gate.py`, and
says plainly which legs no clone evidence can supply.

Freeze times, stated once: hub flip window 2026-12-12T06:18:08Z-06:20:17Z
(129 s span, 25+ rows brief-stated checker-counted 2026-12-12, wave may
have continued; 23 enumerated below); subject git committer stamp
2026-12-12T06:14:03Z (tier M, converted from 2026-12-12T01:14:03-05:00);
leader probe 2026-12-12T06:23:03Z (tier B, OPEN=0 for the 23 allocated
seats); this replay at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1`
(2026-12-12T06:53:20Z, tier M), measured 2026-12-12T06:56Z, after the
probe. At this freeze the brief also states ~26 claimed git rows remain
post-wave (tier B, 2026-12-12) — cited, not re-measured. The brief
distinguishes landed rows from separate HELP-blocked rows for seats
git13/git28 where applicable (tier B, 2026-12-12; 7 HELP-blocked rows
still blocked) and states no such separate blocked row for git37: a
blocked row for a seat is not a landed row, and none is claimed here.
The brief's git15 note (row todo re-offered, FIX closed on main
`3adb381`, orchestrator resume pending engine) is likewise tier-B freeze
context only (2026-12-12); it carries no evidence about the subject row.

## Evidence table — subject row t_2612120521120fcf3e note chain, graded per leg

Tiers: M = measured in git/code 2026-12-12; B = brief/hub-stated 2026-12-12,
not re-measurable in clone; D = row-id decode (filing leg only); NIC = not
in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed (squash) commit exists: `9d9e9262dd78`, subject names git37 + t_2612120521120fcf3e + `[fill16b]`, exactly 1 file (`studies/git37-wave34-landing-1212.md`, 248 insertions) | committer 2026-12-12T06:14:03Z (from 2026-12-12T01:14:03-05:00) | M | Squash identity PASS-ID: the subject work landed as exactly its allocated file; this is the landed sha, never the READY sha | That any hub note said READY/SEEN — git carries no notes |
| 2 | Landed commit is ancestor of HEAD `406e28280acd`; exactly one commit in `git log --all` matches the subject row id | replayed 2026-12-12 | M | The commit survived onto this clone's main-line HEAD as a single one-commit-per-row landing | The hub LANDED second (row 6) |
| 3 | Filing leg: row id `t_2612120521120fcf3e` decodes to 2026-12-12T05:21:12Z | decode only | D | A filing-time floor, by the fleet row-id convention (predecessors); filed->hub-LANDED = 3519 s, filed->git-committer = 3171 s (derived 2026-12-12) | Any claim/SEEN/READY second — a decode is not a hub note |
| 4 | Claim / SEEN / mirror notes for the subject row; brief-404 or mirror lag | seconds not in clone | NIC (rule: M, `superleader/land_gate.py:50-52,145-147`, `decide()` 2026-12-09) | Nothing alone in clone | That a checker/leader saw the work before READY, or whether a mirror lagged — no leg claimed either way. The brief's generic fill16b/fill5b brief-404 tier-B note (2026-12-12) names no per-row second for this row |
| 5 | READY note (`READY <branch> <sha>`) for the subject row | agent-branch sha + second not in clone | NIC (form: M, `superleader/land_gate.py:43-47,62-67`, 2026-12-09) | Nothing alone — a required input shape, not evidence it occurred | Its own occurrence/second/sha; the squash sha in row 1 must never be presented as the READY sha |
| 6 | Hub LANDED / done flip for the subject row | 2026-12-12T06:19:51Z | B | Wave position (table below); apparent lag vs row 1 = 348 s (derived M+B, computed 2026-12-12) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | FIX-rounds for the subject row | no FIX stated in the allocation for git37 | B-negative / NIC (rule: M, `superleader/land_gate.py:54-60,134-137`; K05 in kit, 2026-12-12) | Only that the brief records no FIX round for this row | A per-row first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 8 | READY->LANDED latency for the subject row | not computable: READY second is NIC (row 5) | NIC | Nothing — stated plainly as an honest negative | Any latency number. Row 6's 348 s is hub-LANDED minus git-committer, a cross-clock lag, and must never be relabelled READY->LANDED |

Read strictly: rows 1-2 are PASS-ID (squash). Rows 4-5 and the per-row
FIX check (row 7) are gate legs reconstructable as a required proof set
(`superleader/land_gate.py:110-159`, 2026-12-12 reading) but NIC as
occurrences in this clone. Row 6 is the only landing-second evidence and
it is tier B. Row 3 is a decode, not a claim note. Row 8 refuses a
number.

Note the recursion, one level deeper than the predecessor: the subject
row is itself the wave34 study row for seat git37
(`studies/git37-wave34-landing-1212.md`, 2026-12-12), and this wave37
study audits that row's landing the same way it audited its own
predecessor. A study-of-a-study-of-a-study row still needed the full
lander proof set to land; its landed form (row 1, 248 insertions) is the
study itself, not a competing study.

## Wave position and squash equivalence — all 23 enumerated rows

Hub seconds tier B (brief, 2026-12-12); git committer stamps tier M
(replayed 2026-12-12, converted from -05:00). The brief states 25+
landings in the window 2026-12-12T06:18:08Z-06:20:17Z (checker-counted,
wave may have continued); the allocation enumerates 23 seconds, so
position is stated as **18th of 23 enumerated**, never 18th of 25+.
Squash check this round: exactly one commit in `git log --all` matches
each allocated row id (23/23), each adds exactly its one allocated file,
and git-committer order equals hub LANDED order for all 23 — pairing by
row id, order preserved. Hub-minus-git lags: min 274 s, median 368 s,
max 493 s (computed 2026-12-12); the subject row's lag is 348 s, and the
lag sequence is non-increasing across the enumerated wave (one 383 s
tie, git26/git28). Hub gaps: median 5 s, min 2 s, max 17 s, span 129 s
across the enumerated 23. The widest hub gap (17 s before git7, tier B)
lines up with the widest git-committer gap (58 s between git5
2026-12-12T06:11:06Z and git7 2026-12-12T06:12:04Z, tier M), so the
irregularity sits in both clocks and order survives it.

| Pos (of 23) | Seat | Hub LANDED (B) | Gap from prev (s) | Git committer (M) | Lag (s) |
|---|---|---|---|---|---|
| 1 | git2 | 2026-12-12T06:18:08Z | — | 2026-12-12T06:09:55Z | 493 |
| 2 | git4 | 2026-12-12T06:18:14Z | 6 | 2026-12-12T06:10:16Z | 478 |
| 3 | git1 | 2026-12-12T06:18:21Z | 7 | 2026-12-12T06:10:40Z | 461 |
| 4 | git5 | 2026-12-12T06:18:25Z | 4 | 2026-12-12T06:11:06Z | 439 |
| 5 | git7 | 2026-12-12T06:18:42Z | 17 | 2026-12-12T06:12:04Z | 398 |
| 6 | git33 | 2026-12-12T06:18:50Z | 8 | 2026-12-12T06:12:15Z | 395 |
| 7 | git20 | 2026-12-12T06:18:55Z | 5 | 2026-12-12T06:12:21Z | 394 |
| 8 | git32 | 2026-12-12T06:18:58Z | 3 | 2026-12-12T06:12:26Z | 392 |
| 9 | git26 | 2026-12-12T06:19:02Z | 4 | 2026-12-12T06:12:39Z | 383 |
| 10 | git28 | 2026-12-12T06:19:08Z | 6 | 2026-12-12T06:12:45Z | 383 |
| 11 | git13 | 2026-12-12T06:19:13Z | 5 | 2026-12-12T06:12:55Z | 378 |
| 12 | git22 | 2026-12-12T06:19:19Z | 6 | 2026-12-12T06:13:11Z | 368 |
| 13 | git12 | 2026-12-12T06:19:27Z | 8 | 2026-12-12T06:13:24Z | 363 |
| 14 | git14 | 2026-12-12T06:19:31Z | 4 | 2026-12-12T06:13:31Z | 360 |
| 15 | git36 | 2026-12-12T06:19:36Z | 5 | 2026-12-12T06:13:38Z | 358 |
| 16 | git16 | 2026-12-12T06:19:42Z | 6 | 2026-12-12T06:13:45Z | 357 |
| 17 | git19 | 2026-12-12T06:19:46Z | 4 | 2026-12-12T06:13:53Z | 353 |
| 18 | **git37 (subject)** | **2026-12-12T06:19:51Z** | **5** | **2026-12-12T06:14:03Z** | **348** |
| 19 | git17 | 2026-12-12T06:19:54Z | 3 | 2026-12-12T06:14:25Z | 329 |
| 20 | git34 | 2026-12-12T06:19:58Z | 4 | 2026-12-12T06:15:02Z | 296 |
| 21 | git23 | 2026-12-12T06:20:06Z | 8 | 2026-12-12T06:15:12Z | 294 |
| 22 | git39 | 2026-12-12T06:20:15Z | 9 | 2026-12-12T06:15:35Z | 280 |
| 23 | git40 | 2026-12-12T06:20:17Z | 2 | 2026-12-12T06:15:43Z | 274 |

Git-committer span for the enumerated 23 is 348 s
(2026-12-12T06:09:55Z-06:15:43Z, tier M) against the 129 s hub span
(tier B): the hub flips ran at a steady 2-9 s cadence (one 17 s gap)
while the committer stamps spread wider, so the derived lag compresses
monotonically (one tie) across the wave from 493 s to 274 s (tier M+B,
computed 2026-12-12; cause of the spacing pattern not claimed). The
subject row's lag step from git19's 353 s to 348 s pairs a 10 s
git-committer gap (06:13:53Z -> 06:14:03Z, tier M) with a 5 s hub gap
(tier B). Boundary claims check internally: git2 first enumerated (the
allocation calls it the FIRST flip counted, tier B) and git40 last
enumerated, as enumerated. The unenumerated landings beyond the 23
(window stated 25+, tier B; wave may have continued) have no seconds in
this allocation, so no position beyond the enumerated 23 is claimed.

Payload mix, measured 2026-12-12 (tier M subjects + tier D filing
decodes): the 23 enumerated commits are not one study wave. Five are
non-study rows filed 2026-12-12T05:52:52Z-05:52:58Z (git1, git2, git4,
git5, git7 — positions 1-5), five are wave34 `[fill16b]` studies filed
2026-12-12T05:21:05Z-05:21:12Z (git14, git16, git33, git36, git37), and
thirteen are wave35 `[fill23]` studies filed
2026-12-12T05:49:09Z-05:49:45Z (the remainder). Wave37 is a hub flip
wave over three filing clusters, not a single filing wave — order by
hub second interleaves all three, so any "wave N position" claim must
name which clock and which denominator it uses.

## Findings

1. **Squash identity for the subject row is clean and single-file.**
   Commit `9d9e9262dd78` (2026-12-12T06:14:03Z, tier M) resolves, is an
   ancestor of HEAD `406e28280acd`, names seat git37 + subject row id +
   `[fill16b]` in its subject, and adds exactly 248 lines — the wave34
   study for this seat. No wrong-sha land hides in this row.
2. **READY->LANDED latency is NIC and must stay unnumbered.** The READY
   branch sha and second are absent from this clone (row 5); the only
   derivable interval, 348 s, is hub-second minus git-committer stamp
   across two clocks (tier M+B). Printing it as READY->LANDED would
   invent a READY second.
3. **Squash equivalence holds across the whole enumerated wave, by row
   id.** 23/23 allocated rows match exactly one commit each by row-id
   grep, git order == hub order (23/23), lags 274-493 s (all computed
   2026-12-12). Paired strictly by row id; the two cadences differ in
   spread (git 348 s vs hub 129 s, tier M+B) yet the order check passes
   23/23, so the tier-B seconds stay internally consistent, never
   upgraded to measured.
4. **The subject row is a study row auditing the previous wave, and
   that changes nothing about the gate — twice over.** Its landed
   payload is the wave34 study (`studies/git37-wave34-landing-1212.md`,
   2026-12-12), itself an audit of the wave31 study row. It still landed
   only via READY+SEEN+no-FIX as reconstructed in
   `superleader/land_gate.py:110-159` (2026-12-09); a study outcome is
   not a landing exemption at any recursion depth.
5. **First-try verdict is tier-B-negative only.** The allocation states
   no FIX round for git37 (tier B, 2026-12-12) and no FIX note for the
   subject row exists in this clone. Honest grade: no FIX round stated —
   not a clone-verified first-try PASS.
6. **Position is 18th of 23 enumerated, 103 s after the enumerated
   window start, 5 s after git19 and 3 s before git17** (tier B seconds,
   computed 2026-12-12). The landings beyond the enumerated 23 (window
   2026-12-12T06:18:08Z-06:20:17Z, 25+ checker-counted, tier B) are not
   enumerated in the allocation, so no "18th of 25+" claim is licensed.
7. **The flip wave mixes three filing clusters.** Positions 1-5 are the
   05:52 non-study cluster, position 18 (subject) is in the 05:21
   wave34 cluster, and the rest are the 05:49 wave35 cluster (tier D+M,
   2026-12-12). Filed->hub-LANDED spans therefore differ by cluster
   (~1514-1544 s for the 05:52 cluster, ~3462-3519 s for the 05:21
   cluster including the subject's 3519 s, ~1759-1843 s for the 05:49
   cluster; derived 2026-12-12) — a single filed->landed "wave latency"
   over all 23 would average unlike things.

## Ranked conclusion (first = do first)

1. **Capture READY sha+second and SEEN second at flip time, row-id
   keyed.** Until then READY->LANDED latency stays NIC for every row in
   this wave (2026-12-12, row 8 above) and every audit must refuse the
   number instead of laundering a cross-clock lag into one.
2. **Keep three totals separate: git identity (M), hub legs (B), strict
   evidence==LANDED (NIC in clone).** This wave: 23/23 squash identity
   and order verified (M, 2026-12-12), hub seconds tier B, READY/SEEN/
   FIX legs NIC. Never merge into one "verified".
3. **Pair landings by row id, never by clock proximity.** The hub
   cadence (129 s span) compressed against the git-committer spread
   (348 s span) across this wave, dragging derived lags from 493 s to
   274 s (2026-12-12, tier M+B); proximity pairing would drift fastest
   exactly where the wave is densest. Row-id-in-subject pairing held
   the order 23/23.
4. **Name the enumerated denominator and the filing cluster before any
   position or latency claim.** "18th of 23 enumerated" (2026-12-12,
   tier B) is licensed; "18th of 25+" is not. Filed->LANDED must be
   stated per cluster (05:21 / 05:49 / 05:52, tier D+M) or not at all.
5. **Scan slug uniqueness at filing, before allocation.** The subject
   seat has now produced wave25/wave29/wave31/wave34 studies
   (2026-12-12); one `git log -- <path>` read per candidate row would
   catch reuse before claim, and stand-down rows still land only
   through the full gate (`studies/duplicate-race-outcomes-1210.md`,
   2026-12-10).

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Subject landed work `studies/git37-wave34-landing-1212.md` (wave34 audit form: STUDY note, tiered evidence table, enumerated-denominator discipline) | 2026-12-12 | tool (within 60d) |
| S2 | Subject commit `9d9e9262dd78ab07e8f212b21d23540d1b3b27ff` replayed this round (resolve/ancestor/subject/files/committer, converted from -05:00) | 2026-12-12 | tool, measured (within 60d) |
| S3 | Brief for this row t_261212062348709dd5 (hub tier B: 25+ window 2026-12-12T06:18:08Z-06:20:17Z, 23 enumerated LANDED seconds incl. subject 06:19:51Z, leader probe 2026-12-12T06:23:03Z OPEN=0, ~26 claimed rows remain) | 2026-12-12 | tool, brief-stated (within 60d) |
| S4 | `superleader/land_gate.py` `decide()` proof set, lines 43-67 and 110-159 | 2026-12-09 | tool (within 60d) |
| S5 | `burst/KIT_PREAMBLE.txt` FIRST-GO (:16) and K05 (:28), as read at HEAD this round | 2026-12-12 | method (within 2y) |
| S6 | `studies/git37-wave31-landing-1212.md` (wave31 audit form for this seat: tiered evidence, latency refusal, ranked recipe) | 2026-12-12 | tool (within 60d) |
| S7 | `studies/duplicate-race-outcomes-1210.md` (slug-collision stand-down triggers, guard form, never an empty commit) | 2026-12-10 | method (within 2y) |
| S8 | This round's all-23 squash replay at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (one commit per row id; git-vs-hub order 23/23; lag min/median/max; gap arithmetic; filing-cluster split) | 2026-12-12 | tool, measured (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule applied to S1-S8) | 2026-12-10 | tool (within 60d) |
| S10 | `studies/git26-wave35-landing-1212.md` (wave35 sibling form for this flip cohort: freeze times, cohort table, stage durations) | 2026-12-12 | tool (within 60d) |

10 dated sources; tool sources S1-S4, S6, S8-S10 are within 60 days of
2026-12-12, method sources S5, S7 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY/FIX) are NIC wherever graded above; nothing
hub-side was re-measured in this clone, and no number above rests on an
invented timestamp. The landed squash sha is never presented as a READY
sha.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-wave37-landing-1212.md`
  must be >= 5 (output quoted on the row note).
- Freshness: `python3 tools/study_freshness_check.py studies/git37-wave37-landing-1212.md`
  exits 0 at reference 2026-12-12, no STALE line.
- Full suite: `python3 -m pytest -q` (last line quoted on the row note;
  this row adds no code).
- `git status` shows only this file added by this row (pre-existing
  harness `opencode.json` edit predates this row and is excluded).
- READY (row note, on commit): branch `burst/t_261212062348709dd5`,
  this commit's sha, CHECK output above.
