# Wave-37 landing at 06:19:54Z: git17 wave35 study row — squash identity PASS-ID, READY-to-LANDED still NIC, both clocks agree on all 23 enumerated

Slug: `git17-wave37-landing-1212` · Date: 2026-12-12 · Seat: git17 · Row: t_261212062329ea6429 (this fill23b study) · Subject row: t_261212054914d6cd21
Study date: 2026-12-12

FILES: studies/git17-wave37-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git17, `git17-wave35-landing-1212`,
  t_261212054914d6cd21, brief-stated LANDED 2026-12-12T06:19:54Z): its note
  chain claim/SEEN/mirror -> READY (at/by/sha) -> LANDED (sha/at), its
  READY->LANDED latency, whether it landed first-try or after FIX rounds,
  and whether any brief-404/mirror lag is named for it. Deliverable: this
  one file — evidence table with a tier per timestamp, >=5 dated sources,
  ranked conclusion (first = do first). The git15 row named in the brief
  is evidence only, never touched.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git17-wave35-landing-1212.md`, 2026-12-12) is this row's own
  predecessor in the same recursion and already settled the tier/NIC
  discipline for the wave35 subject, and `superleader/land_gate.py` is
  the in-tree rule a lander mirrors. This study adds only the subject
  row's own landing reconstruction in the 06:18-06:20Z wave: the landed
  commit replayed in git, its position in both clocks among the 23
  enumerated flips, and which note legs a clone can never supply.
  `tools/test_study_door.py` (the FIRST-GO check named in the kit) is
  absent from this clone at HEAD `406e28280acd` (`tools/` holds only
  `study_freshness_check.py`, measured 2026-12-12), so per house
  precedent (`studies/git17-wave35-landing-1212.md:26-32`, 2026-12-12;
  `studies/git5-wave33-landing-1212.md:51-54`, 2026-12-12) the note
  lives in-file, before the edit it governs, and the door is not
  claimed to pass.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1`, replay freeze
  2026-12-12T06:57:02Z. Subject landed commit
  `9c95806fef0c3ef396e65ec6497beb002a426e3e` resolves, is an ancestor
  of HEAD, names seat git17 + the subject row id in its subject, and
  adds exactly `studies/git17-wave35-landing-1212.md` (1 file, 298
  insertions; blob `1727ab54e2a02f4eee937c118f936c3d15f9c3c0` identical
  at the landed commit and at HEAD, absent at parent
  `9d9e9262dd78`). Brief-stated (tier B, hub): wave window
  2026-12-12T06:18:08Z-06:20:17Z (checker-counted, wave may have
  continued) and the subject's LANDED second 2026-12-12T06:19:54Z.
  Board DB is not in clone (`.gitignore` excludes `.superleader/`), so
  per-note claim/SEEN/READY seconds for the subject row are absent
  unless git verifies them. Stand-down red check first: target absent,
  brief CHECK grep exits 2 (2026-12-12).
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD;
  (2) replay the subject landed commit in git (resolve, ancestor,
  subject, files, blob identity landed-vs-HEAD, absence at parent,
  committer UTC converted from -05:00, parent/child neighbours);
  (3) read `land_gate.decide()` as the lander-mirror proof set and grade
  each chain leg M (git/code) vs B (hub brief) vs NIC (not in clone) vs
  D (row-id decode, inference only); (4) compare the 23 enumerated hub
  seconds with the filtered git first-parent order by executed sequence
  comparison; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave37-landing-1212.md`
  >= 5) passes; subject note chain tabulated with tier + freeze per
  timestamp; `git status` shows only this studies file added by this row
  (the pre-existing harness `opencode.json` edit predates this row, is
  untouched, and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

The subject row (`studies/git17-wave35-landing-1212.md`, 2026-12-12)
audited the previous git17 wave31 study row's landing and noted, as its
finding 5, that the study which prescribed capturing lander proof at
flip time still could not capture its own gate legs
(`studies/git17-wave35-landing-1212.md:231-238`, 2026-12-12). What can
now be said about that row's own landing in the 06:18-06:20Z wave — in
particular its READY->LANDED latency, whether it took FIX rounds, and
whether any brief-404/mirror lag touched it — without repeating the
fabrication it warned against? This study answers leg by leg, one wave
deeper in the same recursion.

Freeze times, stated once: hub enumerated window 2026-12-12T06:18:08Z-
2026-12-12T06:20:17Z (129 s, 23 flips brief-stated tier B, inside a
brief-stated 25+ row wave whose done_at span is checker-counted as
06:18:08Z-06:20:17Z and which may have continued — the enumerated span
is what position claims use); git committer window for the same 23 rows
2026-12-12T06:09:55Z-06:15:43Z (348 s, tier M); subject git committer
stamp 2026-12-12T06:14:25Z (tier M, converted from
2026-12-12T01:14:25-05:00); leader probe 2026-12-12T06:23:03Z with
OPEN=0 for the twenty-three allocated seats (tier B); this row filed
2026-12-12T06:23:29Z (tier D decode of t_261212062329ea6429, 215 s
after the subject's hub LANDED second and 26 s after the probe, tiers
B vs D); this replay at HEAD `406e28280acd` executed
2026-12-12T06:57:02Z. Context stated in the brief at that freeze
(tier B, not re-measured here): ~26 claimed git rows remain post-wave
(READY-no-verdict pre-wave snapshot), Fill16b/fill5b rows claimed-stuck
BURST brief-404 (mirror lag) — a row showing the same waits for
BRIEF-MIRROR, the git15 row todo re-offered with FIX closed (main
`3adb381`) and orchestrator resume pending engine (evidence only, do
not touch), and 7 HELP-blocked rows still blocked, with separate
blocked rows flagged for the git13/git28 seats in this allocation —
not git17.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git17-wave35-landing-1212.md` (subject study, 2026-12-12) | Tier grading for the wave31 row; prescribed capturing lander proof at flip time (its lines 242-247); both clocks agree on all 23 enumerated, lags 188-245 s on the 05:44Z wave | Applies the same grading to the wave35 study's own row landing one wave-set later, in the 06:19Z wave |
| `superleader/land_gate.py` (`decide()`, lines 110-159) | Newest READY decides; hold on any FIX after it (line 137); READY sha must prefix-match head (lines 139-143); land only with a SEEN in window (lines 146-147) | The mirror, not the lander: no lander implementation in clone, so application here is reconstruction, labelled as such |
| `studies/lander-wave-batching-1210.md` (2026-12-11) | One sequential lander draining a backlog reads as a burst; hub clock shifted +284 s/+290 s from git clock on the 2026-12-10 wave | Tests the shift on this wave: enumerated lags 274-493 s falling across the wave (executed, below) |
| `studies/git5-wave33-landing-1212.md` (2026-12-12) | Latest cohort form: labelled G/B/D legs, cohort batch table, squash-equivalence section, separate-blocked-row section | The form this study follows for the 23-row cohort table |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = decoded from
the row id's YYMMDDHHMMSS prefix, inference only, never sole support.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Replacement row opened for git17 after its wave35 predecessor work: row id `t_261212054914d6cd21` decodes to 2026-12-12T05:49:14Z | claim second/by not in clone | D for the decode; NIC for claim note | A plausible opening window only | The claim second or claimer for this row — no claim note in clone |
| 2 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:146-147`) | Nothing alone in clone | That a checker/leader saw the work before READY |
| 3 | READY note (`READY burst/t_261212054914d6cd21 <sha>`, form per brief DONE-WHEN 3) | second/by/sha not in clone; the subject file contains no READY line naming a sha | NIC (form: B) | The required input shape only | Its occurrence, second, or the sha it named; the landed commit (row 5) corroborates that a matching sha existed, never when |
| 4 | No FIX after the newest READY (K05); first-try vs FIX rounds | no FIX second in clone | NIC (rule: M, `land_gate.py:137`; K05 `burst/KIT_PREAMBLE.txt:28`) | A hold condition that did not fire, if the hub chain is as brief-stated | A per-row FIX-round count: "none stated" is a tier-B negative (this brief flags separate blocked rows for git13/git28 seats, not git17, 2026-12-12) |
| 5 | Landed commit `9c95806fef0c`: subject names git17 + t_261212054914d6cd21, 1 file (298 insertions), parent git37 `9d9e9262dd78`, child git34 `c07b04c5f41e`; commit subject labels the row `[fill23]` | committer 2026-12-12T06:14:25Z | M | Squash equivalence landed-vs-HEAD: blob `1727ab54e2a0` identical at `9c95806f` and HEAD `406e28280acd`, absent at parent, sole commit in the file's log; ancestor of HEAD | Patch equivalence to the original burst tip — that branch ref is absent from this clone, so landed-vs-original-tip stays NIC |
| 6 | Git-visible retry count: exactly 1 commit in `--all` naming the subject row id, and 1 commit introducing the subject file | logged 2026-12-12 | M | First-try in git-visible terms: no re-land, no second landed commit for this row | Hub FIX rounds before that READY — invisible in git (row 4) |
| 7 | Hub LANDED flip for the subject row | 2026-12-12T06:19:54Z | B | Wave position (table below); commit->flip lag vs row 5 is 329 s (derived M+B, executed arithmetic 2026-12-12) | READY->LANDED latency — no READY second exists (row 3); 329 s must never be quoted as that wait |
| 8 | READY->LANDED latency W | unmeasurable from clone; bounded in Findings | NIC + B | The honest negative: W needs a READY second this clone does not carry | Any numeric wait for this row; the D-decode interval row-open->hub is 1840 s exactly (05:49:14Z decode to 06:19:54Z) but rests on row 1's inference and must not be quoted as a wait either |
| 9 | Brief-404 / mirror lag for this row | no mirror leg named for git17 in this allocation; commit subject is `[fill23]`, not the brief's fill16b/fill5b claimed-stuck BURST brief-404 set | B negative; NIC for any lag | That this allocation labels other seats/rows with mirror trouble, not git17 | A mirror lag value — absence here is unmeasurable, never 0 |
| 10 | D-decode cross-check (label D only) | decode 2026-12-12T05:49:14Z -> commit 1511 s -> hub 1840 s | D (arithmetic: M) | Internal consistency of the decode with rows 5 and 7 orderings | Claim/READY seconds; a decode that agrees with two tiered stamps is still a decode |

Read strictly: rows 5-6 are PASS-ID for the subject (git identity plus
single-commit landing). Rows 2-4 are the lander's gate legs
(`land_gate.decide`, `superleader/land_gate.py:110-159`), reconstructable
as a required proof set but NIC as occurrences in this clone. Row 7 is
the only landing-second evidence and it is tier B. A sentence of the form
"the lander saw READY at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Wave position — 23 hub seconds enumerated, 23 git commits filtered from a 25-commit first-parent window

All hub seconds tier B (brief, 2026-12-12); all git stamps tier M
(committer UTC, executed 2026-12-12); gaps computed 2026-12-12. The full
wave is brief-stated as 25+ flips; this brief's allocation enumerates
23 LANDED seconds, so position is stated as 19 of 23 enumerated, never
19 of 25+.

| Pos (of 23) | Seat | LANDED hub (B) | Gap hub (s) | Landed commit (M, UTC) | Gap git (s) | Commit->hub lag (s) |
|---|---|---|---|---|---|---|
| 1 | git2 | 2026-12-12T06:18:08Z | — | 2026-12-12T06:09:55Z `efb463ecee18` | — | 493 |
| 2 | git4 | 2026-12-12T06:18:14Z | 6 | 2026-12-12T06:10:16Z `1dc31dea65e7` | 21 | 478 |
| 3 | git1 | 2026-12-12T06:18:21Z | 7 | 2026-12-12T06:10:40Z `b3fad8bf223a` | 24 | 461 |
| 4 | git5 | 2026-12-12T06:18:25Z | 4 | 2026-12-12T06:11:06Z `3b9cfcc74769` | 26 | 439 |
| 5 | git7 | 2026-12-12T06:18:42Z | 17 | 2026-12-12T06:12:04Z `204c0454b029` | 58 | 398 |
| 6 | git33 | 2026-12-12T06:18:50Z | 8 | 2026-12-12T06:12:15Z `6d693c9f2bb1` | 11 | 395 |
| 7 | git20 | 2026-12-12T06:18:55Z | 5 | 2026-12-12T06:12:21Z `308959879395` | 6 | 394 |
| 8 | git32 | 2026-12-12T06:18:58Z | 3 | 2026-12-12T06:12:26Z `b3bd1a62d644` | 5 | 392 |
| 9 | git26 | 2026-12-12T06:19:02Z | 4 | 2026-12-12T06:12:39Z `ef4e6254a438` | 13 | 383 |
| 10 | git28 | 2026-12-12T06:19:08Z | 6 | 2026-12-12T06:12:45Z `b0fa3ec22148` | 6 | 383 |
| 11 | git13 | 2026-12-12T06:19:13Z | 5 | 2026-12-12T06:12:55Z `8c4b27b815de` | 10 | 378 |
| 12 | git22 | 2026-12-12T06:19:19Z | 6 | 2026-12-12T06:13:11Z `18fd2f15791c` | 16 | 368 |
| 13 | git12 | 2026-12-12T06:19:27Z | 8 | 2026-12-12T06:13:24Z `eea772fd2bc4` | 13 | 363 |
| 14 | git14 | 2026-12-12T06:19:31Z | 4 | 2026-12-12T06:13:31Z `00f91f0d2f62` | 7 | 360 |
| 15 | git36 | 2026-12-12T06:19:36Z | 5 | 2026-12-12T06:13:38Z `3d2b15e83c83` | 7 | 358 |
| 16 | git16 | 2026-12-12T06:19:42Z | 6 | 2026-12-12T06:13:45Z `bef123b5d8d6` | 7 | 357 |
| 17 | git19 | 2026-12-12T06:19:46Z | 4 | 2026-12-12T06:13:53Z `ef202ab14162` | 8 | 353 |
| 18 | git37 | 2026-12-12T06:19:51Z | 5 | 2026-12-12T06:14:03Z `9d9e9262dd78` | 10 | 348 |
| 19 | **git17 (subject)** | **2026-12-12T06:19:54Z** | **3** | **2026-12-12T06:14:25Z `9c95806fef0c`** | **22** | **329** |
| 20 | git34 | 2026-12-12T06:19:58Z | 4 | 2026-12-12T06:15:02Z `c07b04c5f41e` | 37 | 296 |
| 21 | git23 | 2026-12-12T06:20:06Z | 8 | 2026-12-12T06:15:12Z `57ae91f210c3` | 10 | 294 |
| 22 | git39 | 2026-12-12T06:20:15Z | 9 | 2026-12-12T06:15:35Z `3cf525ba64d0` | 23 | 280 |
| 23 | git40 | 2026-12-12T06:20:17Z | 2 | 2026-12-12T06:15:43Z `1bea9e646745` | 8 | 274 |

Enumerated hub span 129 s (gaps 6,7,4,17,8,5,3,4,6,5,6,8,4,5,6,4,5,3,4,8,9,2;
median 5 s); enumerated git span 348 s (gaps 21,24,26,58,11,6,5,13,6,10,16,13,7,
7,7,8,10,22,37,10,23,8; median 10.5 s); both computed 2026-12-12. Executed
sequence comparison (2026-12-12): filtering the first-parent chain
`efb463ecee18..1bea9e646745` (25 commits, 2026-12-12T06:09:55Z-
2026-12-12T06:15:43Z) to the 23 allocated row ids yields exactly the hub
order above — same sequence, no reordering — with 2 other first-parent
commits interleaved in the window (git3 SL-PLAN round 32 areas I
`9a4dd8a103e9` 2026-12-12T06:11:33Z, git6 SL-PLAN round 32 areas E F
`375a53e85349` 2026-12-12T06:15:23Z). Hence the git span is 23 allocated
commits inside a 25-commit window, inside the brief-stated 25+ flips
without supplying hub seconds for the 2 interleaved rows. The subject's
own neighbours are its allocation neighbours in both clocks: git37 ->
git17 -> git34 (git gaps 22 s, 37 s; hub gaps 3 s, 4 s). Commit->hub
lags across the 23 enumerated rows run 274-493 s (executed, median
368 s, 219 s spread): a falling trend — 493 s at the head of the wave
to 274 s at the tail — because the hub flips compress the wave into
129 s while the git squashes span 348 s (348 - 129 = 219, exactly the
lag spread). The lag trend is batch compression, not per-row lander
speed.

## Findings

1. **Squash identity is clean; original-tip equivalence is the NIC leg.**
   Commit `9c95806fef0c` (2026-12-12T06:14:25Z, tier M) is an ancestor
   of HEAD, names the row id, adds only the subject study, and its blob
   is byte-identical at HEAD — PASS-ID landed-vs-HEAD. The burst branch
   ref for the subject row is absent locally (`git branch -a` count 0
   for `burst/t_261212054914d6cd21`, measured 2026-12-12), and the only
   tracked-tree hits for the full row id are the subject study itself
   (`studies/git17-wave35-landing-1212.md:3,86,284`), so patch equivalence
   against the builder's original tip cannot be checked from this
   clone; claiming it would exceed the evidence.
2. **First-try-visible, mirror-unlabelled; neither is proven hub-side.**
   One commit names the row, one commit introduces the file (tier M),
   the brief flags separate blocked rows for git13/git28 seats but not
   git17 (tier B negative, 2026-12-12), and the commit subject labels
   the row `[fill23]` — not the brief's fill16b/fill5b claimed-stuck
   BURST brief-404 set (tier B/M, 2026-12-12). Hub FIX rounds before
   the landed READY, and any mirror wait, remain NIC; the correct
   verdicts are `git-visible first-try` and `mirror lag unmeasurable
   (never 0 by default)`, never `no FIX ever` / `lag 0` (definition per
   `studies/git48-lander-first-try-rate-1210.md`, 2026-12-10).
3. **READY->LANDED latency for this row is bounded, not measured —
   fifth wave in a row on this seat.** G-code
   (`superleader/land_gate.py:110-159`, 2026-12-12) proves a SEEN+READY
   existed before the squash; neither instant nor the READY sha is in
   the clone, so conditional on READY falling after filing (D) and
   at/before the squash (G-code): 329 s < READY->LANDED <= 1840 s. The
   only exact derivable interval is commit->flip: file decode
   2026-12-12T05:49:14Z (D) -> git 2026-12-12T06:14:25Z (M), 1511 s ->
   hub 2026-12-12T06:19:54Z (B), 1840 s from filing, 329 s git->hub
   across tiers. Quoting 329 s (or the D-decode 1840 s) as a READY wait
   would repeat exactly the fabrication the subject study's censoring
   method exists to prevent.
4. **The two clocks agree exactly on the enumerated order, and disagree
   by a falling lag that is pure span compression.** Executed comparison
   (2026-12-12): filtered git order = hub order for all 23, medians
   5 s (hub) and 10.5 s (git), lags 274-493 s falling 493 -> 274 across
   the wave. Position claims must carry their denominator (19/23
   enumerated here); the other flips of the brief-stated 25+ are present
   in git as interleaved commits (git3, git6 in the 25-commit window
   above) with no hub seconds in this brief, and no finding uses them.
5. **The recursion is now five deep, and that is still the finding.**
   The wave35 subject prescribed capturing lander proof at flip time
   (`studies/git17-wave35-landing-1212.md:242-247`, 2026-12-12); its own
   row's gate legs and W are still NIC one wave-set later, and this
   study — auditing it — inherits the same NIC legs. Identity survives
   every wave (blob replay is always possible); latency dies at every
   flip whose READY note is not captured row-keyed. The gap is not
   analytical, it is archival.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY branch/sha/second, SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost five
   times over: for the subject row on 2026-12-12 the gate legs and W are
   NIC forever from clone evidence, and the study that prescribed the
   capture could not capture its own.
2. **Grade every landing in three separate totals** — git identity (M:
   PASS-ID here), hub flip (B: 2026-12-12T06:19:54Z), gate legs/latency
   (NIC) — and never merge them into one "verified". Derived intervals
   across tiers (329 s commit->flip; 274-493 s across the 23) carry
   both tiers in the sentence.
3. **Verify squash equivalence at blob level, and name the unchecked
   leg.** Landed-vs-HEAD blob identity plus single-file log is checkable
   in clone (subject: `1727ab54e2a0`, 1 file, 298 insertions);
   landed-vs-original-tip is not, when the burst ref is gone. State both.
4. **Enumerate the whole wave before ranking positions, with the
   denominator attached, and compare sequences by execution.** Hub
   19/23 enumerated vs the brief-stated 25+ flips differ by unenumerated
   seconds; executed filtering of the 25-commit first-parent window
   (23 allocated + 2 interleaved) is the check that licenses the
   equal-order claim here. Read falling lags as span compression
   (348 s git vs 129 s hub), never as accelerating lander work.
5. **Keep latency censored until the join exists, and label absence as
   absence.** Report W only when a READY second is captured; until then
   publish the labelled bound (here 329 s < W <= 1840 s, conditional on
   D filing + G-code), the cross-tier commit->flip lag labelled as such,
   `first-try-visible` never `first-try proven`, and mirror lag
   `unmeasurable` never `0` — the method the subject study itself used
   at its 2026-12-12T05:56:21Z replay freeze, repeated here at the
   2026-12-12T06:57:02Z replay freeze.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git17-wave35-landing-1212.md` (subject study: tier/NIC discipline, prescribed flip-time capture at lines 242-247) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159, read at HEAD `406e28280acd`) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git17-wave31-landing-1212.md` (same-seat predecessor: tier grading, squash PASS-ID form) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/ready-to-landed-latency-1210.md` (censored-wait method, `W = LANDED - READY`) | 2026-12-10 | tool (within 60d) |
| S5 | `studies/git48-lander-first-try-rate-1210.md` (first-try = READY lands with no later FIX) | 2026-12-10 | tool (within 60d) |
| S6 | `studies/lander-wave-batching-1210.md` (hub-vs-git clock shift +284 s/+290 s on the 2026-12-10 wave) | 2026-12-11 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` K05 line 28 (FIX after READY voids landability until a new READY answers it) | 2026-12-12 | method (within 2y) |
| S8 | Brief for this row t_261212062329ea6429 (hub tier B: enumerated window 2026-12-12T06:18:08Z-06:20:17Z, 23 LANDED seconds incl. subject 06:19:54Z, leader probe 2026-12-12T06:23:03Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S9 | Brief for subject row t_261212054914d6cd21 via S1 (hub tier B: wave35 flip window 2026-12-12T05:43:28Z-05:44:26Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S10 | This round's git replay at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (subject commit `9c95806fef0c` resolve/ancestor/blob/files/log/branch-absence; 23-row order comparison; executed gap/lag arithmetic 2026-12-12) | 2026-12-12 | tool, measured (within 60d) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S10, read at HEAD) | 2026-12-12 | tool (within 60d) |
| S12 | `studies/git5-wave33-landing-1212.md` (latest cohort form: labelled clocks, cohort table, squash-equivalence and blocked-row sections) | 2026-12-12 | tool (within 60d) |

12 dated sources; tool sources S1-S6, S8-S12 are within 60 days of 2026-12-12,
method source S7 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave37-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
