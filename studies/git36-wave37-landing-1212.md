# git36 mid-wave in wave37: row `t_2612120521109b09ae` landed `3d2b15e83c83` — 2026-12-12

Slug: `git36-wave37-landing-1212` · Date: 2026-12-12 · Seat: git36 · This row: `t_261212062346ba4c5a`
Subject row: `t_2612120521109b09ae` (`SL-GOAL study git36-wave34-landing-1212 [fill16b]`,
brief-stated done 2026-12-12T06:19:36Z — 15th of the 23 allocated flips in the
window brief-stated 2026-12-12T06:18:08Z-06:20:17Z)

FILES: studies/git36-wave37-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git36-wave37-landing-1212.md`
  is absent in this worktree and no `*wave37*` file exists under `studies/`
  (measured 2026-12-12; the seat's prior files are `git36-wave25/29/31/34-landing-1212.md`),
  so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave37-landing-1212.md` -> exit 2 (no such file) before the write below.
  Docs-only row: this grep is the red->green test for the deliverable; no code changes.
- Freezes: brief freeze = leader probe 2026-12-12T06:23:03Z (OPEN=0 for this seat,
  brief tier B, 207 s after the subject LANDED second); clone HEAD freeze =
  `406e28280acdd68a4f510f0145e637b0b03983a1` (committer `2026-12-12T01:53:20-05:00`
  = 2026-12-12T06:53:20Z converted, tier G), replayed 2026-12-12T06:56:32Z.
  Every count below is true only at its stated freeze; brief context at the probe
  (burst_lander landed 25+ git rows on 2026-12-12, done 2026-12-12T06:18:08Z-
  06:20:17Z checker-counted, wave may have continued; ~26 claimed git rows remain
  post-wave on the pre-wave READY-no-verdict snapshot; git15 row todo re-offered,
  FIX closed on main `3adb381`, orchestrator resume pending engine — evidence only;
  HELP-blocked 7 still blocked) is tier B at 2026-12-12 and is not re-measured
  here, except that the wave segment itself replays in-clone (tier G, below).
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.
- The harness `opencode.json` edit present at worktree start was reverted before
  the first edit of this row (same trap recorded in the subject file at
  `studies/git36-wave34-landing-1212.md:33-35`, measured 2026-12-12).

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit git36's just-landed row `t_2612120521109b09ae` (brief-stated done
  2026-12-12T06:19:36Z, 15th of the 23 allocated flips in the 2026-12-12T06:18:08Z-
  06:20:17Z window): reconstruct its note chain (claim/SEEN/mirror -> READY at/by/sha
  -> LANDED note sha/at), measure READY->LANDED latency bounds and first-try vs
  FIX-rounds, check brief-404/mirror lag if any, and verify the landed sha in-clone
  instead of assuming equivalence. Deliverable: this one file — evidence table with
  timestamps + LANDED sha, >=5 dated sources, ranked conclusion (first = do first).
  Nothing else changes; stand down untouched if the same slug landed first.
- **BEST:** Extend, do not rebuild. This seat's own landed study
  `studies/git36-wave34-landing-1212.md` (the very file the subject row landed,
  commit `3d2b15e83c83`, committer 2026-12-12T06:13:38Z) already fixed the
  blob-level squash-equivalence recipe, the tier grading and the embedded
  STUDY-note shape; `studies/git32-wave35-landing-1212.md` (2026-12-12) is the
  freshest wave35 replay of the same drain; `studies/git22-wave33-landing-1212.md`
  (2026-12-12) supplies the fill16 brief-404 cohort this row must be checked
  against; `superleader/land_gate.py` (last commit 2026-12-09) is the in-tree
  gate a lander mirrors. This study replays only the subject row's own landing
  chain and re-tests wave order at n=23 allocated / 25 commits. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (freeze 2026-12-12T06:56:32Z).
  Subject landed commit `3d2b15e83c83f8683858c1118ad155314f888f0c`: resolves,
  ancestor of HEAD, subject names git36 + `t_2612120521109b09ae`, 1 file
  (`studies/git36-wave34-landing-1212.md`, 374 insertions, 0 deletions), parent
  `00f91f0d2f62ab90eaf47a08d44930d29afe8795` (git14, allocated pos 14), child
  `bef123b5d8d6e934596bb6f789ccb0baaea146f7` (git16, allocated pos 16); git stamp
  `2026-12-12T01:13:38-05:00` converts to 2026-12-12T06:13:38Z (G); exactly one
  `--all --grep` hit for the row (G); blob of the landed file at the commit
  equals the blob at HEAD and at `main`
  (`cfd00421a3215392bc26351dd27cfbba0e2f2fcd`, G); the full wave segment on this
  history counts exactly 25 commits, committer 2026-12-12T06:09:55Z-06:15:43Z
  (G, 348 s span): the 23 allocated commits plus git3's SL-PLAN round-32 (areas I,
  `9a4dd8a`) and git6's SL-PLAN round-32 (areas E F, `375a53e`). Hub LANDED second
  2026-12-12T06:19:36Z, wave window, probe and the other 22 allocated done seconds
  are brief-stated (B): no board note ledger lives in this clone, so
  claim/SEEN/READY/FIX and any brief-404/mirror seconds stay NIC/n/p — never
  upgraded. `tools/test_study_door.py` is absent in this checkout (`tools/` holds
  `study_freshness_check.py`, measured 2026-12-12), so this note ships inside
  the deliverable, per the precedent in the subject file itself
  (`studies/git36-wave34-landing-1212.md:74-77`).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent/child,
  committer UTC converted from -05:00, `--all --grep` count, blob at commit vs
  HEAD/`main`); (3) replay all 23 allocated rows the same way and join their
  brief hub seconds (B) as lags (D), plus the full 25-commit segment order and
  its 2 non-allocated commits; (4) stage table filed -> commit -> hub, with
  READY left n/p and READY->LANDED bounded, not invented; (5) wave-order +
  span-compression test git vs hub (n=23 allocated, plus the 25-commit segment);
  (6) FIX/first-try and brief-404/mirror-lag readings against the brief,
  `studies/git22-wave33-landing-1212.md` (2026-12-12) and a grep of the subject
  file (no FIX leg and no mirror second named for git36); (7) ranked conclusion,
  sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave37-landing-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note
  chain tabulated with a tier per timestamp and LANDED sha `3d2b15e83c83`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row; full suite green with the count on the READY note.

## Question

Was git36's row mid-wave in wave37 on both clocks, and what did the lander have
to see before the brief-stated hub flip at 2026-12-12T06:19:36Z? Three
sub-questions decide it: (a) does a git commit naming git36 +
`t_2612120521109b09ae` exist, land exactly the allocated file, and sit where
the hub order says it sits? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows — and what does the commit->hub lag band look like read
per wave, not carried across waves? (c) can claim/SEEN/READY seconds,
READY->LANDED latency, a FIX/first-try verdict, or a brief-404/mirror lag be
read from this clone at all — and if not, what bounds are honest?

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git36-wave34-landing-1212.md` (this seat, commit `3d2b15e83c83`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 37-95), blob-level squash-equivalence recipe, tier grades, commit->done lag method, its own READY declaration (lines 370-374) | It audits its own subject row (wave31, landed 2026-12-12T05:14:34Z), not its own landing at 2026-12-12T06:19:36Z |
| `studies/git36-wave31-landing-1212.md` (this seat, commit `fee45e206523`, committer 2026-12-12T05:11:21Z) | The wave31 landing this seat's chain started from; blob recipe and 176-185 s lag band | Different wave; its band is a check input here, not a verdict |
| `studies/git32-wave35-landing-1212.md` (git32, 2026-12-12) | Freshest prior replay of this same drain family (wave35, hub window 2026-12-12T05:43:28Z-05:44:26Z), freeze at HEAD `7b37e40f` 2026-12-12T05:52:54Z | Frozen before the 06:18Z wave existed; its 23-row allocation is a different seat set |
| `studies/git22-wave33-landing-1212.md` (git22, 2026-12-12) | The 16 fill16 claimed-stuck brief-404 cohort named as a count (lines 177-185 in the subject file's citation), wave33 lag band 124-130 s | Cohort membership for this row is not named there; checked, not assumed |
| `superleader/land_gate.py` (last commit 2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN between previous READY and it (or earlier same-sha READY with one, no intervening FIX) | It is the mirror, not the lander: no `burst_lander` code in clone, so its application here is a reconstruction, labelled as such |

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612120521109b09ae` (row-id decode `261212052110`) | 2026-12-12T05:21:10Z | G (decode; house decode validated in `studies/second-journey-landed-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py` gate proof set) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 37-95 of `studies/git36-wave34-landing-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | in-file declaration at lines 370-374 of the landed file (branch `burst/t_2612120521109b09ae`, "tip sha on the row note, supervisor pushes"); posting second n/p | G (in-file text) / NIC (hub note second, branch head) | The landed attempt declared itself READY on its own row branch | The hub READY second or the pre-squash sha it named; the squash erased both (row 6) |
| 5 | Pre-land seat branch sha | no branch named `*0521109b09ae*` consulted in refs this run (measured 2026-12-12) | NIC | Squash equivalence cannot be diffed against a seat branch here | Byte-equivalence with the seat's original commit (see row 7 for the one-copy proof instead) |
| 6 | Landed commit `3d2b15e83c83f8683858c1118ad155314f888f0c`, subject names git36 + row, 1 file (`studies/git36-wave34-landing-1212.md`, 374 insertions), parent `00f91f0d2f62ab90eaf47a08d44930d29afe8795` (git14, allocated), child `bef123b5d8d6e934596bb6f789ccb0baaea146f7` (git16, allocated) | committer 2026-12-12T06:13:38Z (`2026-12-12T01:13:38-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `406e28280acd`, single allocated file, unbroken allocated parent chain at the subject | Any hub note text — git carries no notes |
| 7 | Squash equivalence (one-copy proof): blob of `studies/git36-wave34-landing-1212.md` at the landed commit equals the blob at HEAD and at `main`, all `cfd00421a3215392bc26351dd27cfbba0e2f2fcd`; commit is ancestor of HEAD | replayed 2026-12-12 | G | Whatever sha the lander's LANDED note names, the content on main is byte-identical to the subject row's landed diff (single-file addition, no intervening edit) | The pre-squash branch sha or its READY second — a rewritten committer stamp erases both |
| 8 | Hub LANDED / done flip for the subject row | 2026-12-12T06:19:36Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 358 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row (contrast git15, whose FIX `3adb381` the brief names as evidence only) | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T06:56:32Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 10 | Brief-404 / mirror lag for the subject row | `studies/git22-wave33-landing-1212.md` (2026-12-12) lists 16 fill16 rows claimed-stuck on BURST brief-404 (mirror lag) without naming them in this clone; the subject is a fill16b row (filed 2026-12-12T05:21:10Z, G decode) and its own file names no mirror second | NIC / G negative (in-clone grep) | No mirror lag is evidenced for this row at the freeze, and no measured interval in this study needs one | That the subject was readable at claim time, or that it was never on the 404 list — the hub mirror clock and the list membership are not in this clone |
| 11 | Leader OPEN=0 probe for git36 | 2026-12-12T06:23:03Z, 207 s after row 8; this row filed 2026-12-12T06:23:46Z (row-id decode of `t_261212062346ba4c5a`), 43 s after the probe | B (probe) / G-decode (this row) | Seat zeroed by the wave, hence this fill23b study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject, including squash
equivalence at blob level. Rows 2, 4 (hub leg) and the FIX leg of row 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py`), reconstructable
as a required proof set but NIC as occurrences in this clone. Row 8 is the only
landing-second evidence and it is tier B. Any sentence of the form "READY was
posted at HH:MM:SS, LANDED 358 s later" for this row would invent a timestamp;
this study does not write one. The 358 s is commit->done, not READY->done.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T05:21:10Z -> 06:13:38Z | 3148 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 06:13:38Z -> 06:19:36Z | 358 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 05:21:10Z -> 06:19:36Z | 3506 s | The 358 s is ~10% of the total |
| READY -> hub LANDED | READY at n/p -> 06:19:36Z | >358 s and <=3506 s (bounds only) | READY must precede the lander commit (gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 06:19:36Z -> 06:23:03Z | 207 s | B clocks |
| Probe -> this row filed | 06:23:03Z -> 06:23:46Z | 43 s | B + G-decode derived |

The cohort context (D, G+B): the 23 allocated rows fall in three filing batches.
The 2026-12-12T05:21:05Z-05:21:12Z batch (5 fill16b seats: git14/16/33/36/37)
has filed->commit legs of 3067-3171 s; the 2026-12-12T05:49:09Z-05:49:45Z batch
(13 fill23 seats) has 1367-1558 s; the 2026-12-12T05:52:52Z-05:52:58Z batch
(5 seats: git1/2/4/5/7) has 1021-1146 s. The subject's 3148 s leg sits inside
its batch band. All twenty-three batches land inside the same 348 s git window
(06:09:55Z-06:15:43Z, G), so the ~2000 s filed->commit gaps between batches are
filing-time artefacts, not evidence of faster work or of first-try (row 9
above) — the same artefact the subject file measured for wave34 at
`studies/git36-wave34-landing-1212.md:159-167` (2026-12-12).

## Wave-order test — does mid-wave track on both clocks? (D, n=23 allocated)

Replayed 2026-12-12 at HEAD `406e28280acd`: every allocated row below resolves
to exactly one `--all --grep` commit, an ancestor of HEAD, naming its seat +
row and landing exactly one file (G). Hub LANDED seconds are brief tier B;
lags are derived (D). Order below is hub-done order.

| Pos | Seat | Row | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|---|
| 1 | git2 | t_261212055254c35898 | efb463ecee18 | 2026-12-12T06:09:55Z | 2026-12-12T06:18:08Z | 493 |
| 2 | git4 | t_2612120552571fee47 | 1dc31dea65e7 | 2026-12-12T06:10:16Z | 2026-12-12T06:18:14Z | 478 |
| 3 | git1 | t_261212055252cc1174 | b3fad8bf223a | 2026-12-12T06:10:40Z | 2026-12-12T06:18:21Z | 461 |
| 4 | git5 | t_2612120552587b3b06 | 3b9cfcc74769 | 2026-12-12T06:11:06Z | 2026-12-12T06:18:25Z | 439 |
| 5 | git7 | t_26121205525817a642 | 204c0454b029 | 2026-12-12T06:12:04Z | 2026-12-12T06:18:42Z | 398 |
| 6 | git33 | t_2612120521088ab0cf | 6d693c9f2bb1 | 2026-12-12T06:12:15Z | 2026-12-12T06:18:50Z | 395 |
| 7 | git20 | t_261212054918219503 | 308959879395 | 2026-12-12T06:12:21Z | 2026-12-12T06:18:55Z | 394 |
| 8 | git32 | t_261212054939b740ef | b3bd1a62d644 | 2026-12-12T06:12:26Z | 2026-12-12T06:18:58Z | 392 |
| 9 | git26 | t_261212054928b6bca4 | ef4e6254a438 | 2026-12-12T06:12:39Z | 2026-12-12T06:19:02Z | 383 |
| 10 | git28 | t_26121205493256da33 | b0fa3ec22148 | 2026-12-12T06:12:45Z | 2026-12-12T06:19:08Z | 383 |
| 11 | git13 | t_2612120549104a1927 | 8c4b27b815de | 2026-12-12T06:12:55Z | 2026-12-12T06:19:13Z | 378 |
| 12 | git22 | t_261212054922e71b3d | 18fd2f15791c | 2026-12-12T06:13:11Z | 2026-12-12T06:19:19Z | 368 |
| 13 | git12 | t_261212054909f49213 | eea772fd2bc4 | 2026-12-12T06:13:24Z | 2026-12-12T06:19:27Z | 363 |
| 14 | git14 | t_261212052105b54ca9 | 00f91f0d2f62 | 2026-12-12T06:13:31Z | 2026-12-12T06:19:31Z | 360 |
| 15 | **git36** | t_2612120521109b09ae | **3d2b15e83c83** | **2026-12-12T06:13:38Z** | **2026-12-12T06:19:36Z** | **358** |
| 16 | git16 | t_26121205210787591d | bef123b5d8d6 | 2026-12-12T06:13:45Z | 2026-12-12T06:19:42Z | 357 |
| 17 | git19 | t_26121205491705f2f7 | ef202ab14162 | 2026-12-12T06:13:53Z | 2026-12-12T06:19:46Z | 353 |
| 18 | git37 | t_2612120521120fcf3e | 9d9e9262dd78 | 2026-12-12T06:14:03Z | 2026-12-12T06:19:51Z | 348 |
| 19 | git17 | t_261212054914d6cd21 | 9c95806fef0c | 2026-12-12T06:14:25Z | 2026-12-12T06:19:54Z | 329 |
| 20 | git34 | t_261212054940772b9b | c07b04c5f41e | 2026-12-12T06:15:02Z | 2026-12-12T06:19:58Z | 296 |
| 21 | git23 | t_26121205492324d83e | 57ae91f210c3 | 2026-12-12T06:15:12Z | 2026-12-12T06:20:06Z | 294 |
| 22 | git39 | t_261212054944d8d2ac | 3cf525ba64d0 | 2026-12-12T06:15:35Z | 2026-12-12T06:20:15Z | 280 |
| 23 | git40 | t_261212054945386477 | 1bea9e646745 | 2026-12-12T06:15:43Z | 2026-12-12T06:20:17Z | 274 |

Readings (D, G order vs B order):

1. **Mid-wave on both clocks, qualified by subset.** Git order over the full
   segment (25 commits, 2026-12-12T06:09:55Z-06:15:43Z, G) places git36
   `3d2b15e83c83` 16th of 25: its parent is git14's allocated commit
   `00f91f0d2f62` (allocated pos 14) and its child is git16's `bef123b5d8d6`
   (allocated pos 16), so the allocated parent chain is unbroken at the subject
   (the one non-allocated commit before it in the segment, git3's `9a4dd8a`,
   sits between allocated pos 4 and 5). Its hub second is 15th of the 23
   allocated. The honest claim is "16th of 25 commits (git, G) and 15th of 23
   allocated (hub, B)" — never a bare "15th of 25" on the hub clock, whose
   other 2 seconds inside the 2026-12-12T06:18:08Z-06:20:17Z window are n/p in
   this allocation (the 2 non-allocated segment commits, G subjects).
2. **Allocated order agrees seat-for-seat, again.** Sorting the 23 allocated
   commits by committer UTC reproduces the hub-done order exactly (23/23, D
   on G+B), even though 2 non-allocated wave commits interleave in the segment
   (git3 SL-PLAN areas I and git6 SL-PLAN areas E F, both G subjects measured
   2026-12-12). This repeats wave34's 16/16 agreement
   (`studies/git36-wave34-landing-1212.md:207-214`, 2026-12-12): two
   consecutive git36 seats on 2026-12-12, one application order.
3. **The lag band is per-wave and falls across the wave.** The 23 lags span
   274-493 s (mean 372.8 s, median 368 s, n=23, D); the subject's 358 s sits
   10 s below the median, 9th smallest of 23. The fall is span compression,
   not per-row lander speed: allocated git span 348 s
   (06:09:55Z-06:15:43Z) against hub span 129 s (06:18:08Z-06:20:17Z), so
   earlier positions mechanically carry larger lags.
4. **Bands do not carry across waves.** Same-day predecessors: wave34 lags
   168-259 s, median 207 s (`studies/git36-wave34-landing-1212.md:215-230`,
   2026-12-12); wave31 lags 176-185 s, median 179 s (same citation). Wave37's
   band (274-493 s, median 368 s) is roughly 160 s wider at the median than
   wave34's. Quoting any one wave's band for this wave would invent lag this
   wave does not have, in both directions.
5. **The -05:00 offset trap repeats.** git36's stamp reads
   2026-12-12T01:13:38-05:00 local but converts to 2026-12-12T06:13:38Z UTC.
   Convert before any date join, or the mid-wave commit appears to predate
   its own wave by five hours.

## Findings

1. **The subject landing is identity-proven and mid-wave: PASS-ID,
   PARTIAL-NOTE.** Commit `3d2b15e83c83` is the only commit in all refs naming
   `t_2612120521109b09ae`, is an ancestor of HEAD `406e28280acd`, lands exactly
   the allocated file, and sits 16th of 25 in the wave segment with allocated
   parent git14 and allocated child git16 (all measured 2026-12-12). Its brief
   hub flip 2026-12-12T06:19:36Z is tier B and is paired by row id, never by
   the 358 s clock proximity.
2. **Squash equivalence is verified at blob level, not assumed.** Landed
   commit `3d2b15e83c83` (2026-12-12T06:13:38Z, tier G) is a single-file
   addition, and that file's blob at the landed commit
   (`cfd00421a3215392bc26351dd27cfbba0e2f2fcd`) is identical at HEAD and at
   `main`. No wrong-content or wrong-sha land hides in this row, whatever sha
   the lander's note text carries.
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (358 s, 3506 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 358 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support. The in-file READY declaration (subject lines 370-374) proves the
   attempt declared READY; it does not supply the hub READY second (row 4).
4. **First-try is not proven; no-FIX is a tier-B negative; no mirror lag is
   evidenced.** The brief names no FIX leg for git36 (it names git15's FIX
   commit `3adb381` as evidence only and the 7 HELP-blocked seats), and no FIX
   or brief-404/mirror leg for this row exists in-clone (rows 9-10). The
   subject is a fill16b row, and the fill16 brief-404 cohort is named only as
   a count (16) in `studies/git22-wave33-landing-1212.md` (2026-12-12);
   membership for this row is NIC, so neither "never stuck" nor "stuck then
   mirrored" is printable. The honest verdict is "no FIX round and no mirror
   lag evidenced at the 2026-12-12T06:56:32Z freeze", never a printed PASS on
   the K05 leg. Mid-wave position and first-try stay separate columns.
5. **Mid-wave is filing batch + drain order with span compression, not speed.**
   The subject filed in the 2026-12-12T05:21:10Z batch whose filed->commit legs
   (3067-3171 s) are ~1500-2000 s longer than the later batches' (1367-1558 s
   and 1021-1146 s) purely because all batches land in the same 348 s git
   window; its 358 s lag is 10 s below the cohort median because the hub span
   (129 s) compresses the git span (348 s). Any "mid-wave = middling work"
   reading is refuted by this wave's own table.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX exit kind,
   lander-commit sha/time, hub LANDED second, brief-mirror second if any —
   captured at flip time, row-id keyed. This is now the fourth consecutive
   git36 wave on 2026-12-12 where every note leg is NIC forever from clone
   evidence (wave29, wave31, wave34 in their own studies, and this wave37
   mid-wave row): READY->LANDED is only bounded (358 s, 3506 s], first-try
   cannot be separated from a retry, and fill16b brief-404 membership cannot
   be settled for a row the cohort list would otherwise cover.
2. **Publish the per-wave lag band with both spans at the freeze.** Print, per
   wave: git span, hub span, compression or expansion, commit->hub lag range
   and median in wave order. Never carry a band across waves: on 2026-12-12
   alone the bands are 176-185 s median 179 s (wave31), 168-259 s median 207 s
   (wave34) and 274-493 s median 368 s (wave37) — a carried band is wrong by
   up to 161 s at the median.
3. **Verify landed shas in-clone before citing them.** Recipe: `git log --all
   --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes, HEAD),
   `git show --stat` (1 file, 374 insertions), parent/child check, blob at
   commit vs HEAD/`main`. It disposed of the squash question for the mid-wave
   row with no hub access.
4. **State subset vs wave and both clocks on every position claim.**
   "16th of 25 commits (git, G) and 15th of 23 allocated (hub, B)" is citable;
   "15th of 25" on the hub clock is not, until the other 2 hub seconds of the
   06:18:08Z-06:20:17Z window (2026-12-12) are named. Print committer UTC
   (converted from -05:00) beside any position claim.
5. **Name the filing batch in every lag claim, and keep position, lag and
   first-try in three separate columns.** A filed->commit leg without its
   batch (05:21 / 05:49 / 05:52 on 2026-12-12) reads as a work-time claim this
   clone cannot support; the batch is derivable from the row id (G) and costs
   one phrase. At n=23 allocated, hub order equals git order seat-for-seat —
   position is drain order, never speed or first-try.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-5 become
one-line readouts instead of replays, and rule 2's band gets its READY edge.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill23b brief `t_261212062346ba4c5a` (git36 allocation: done 2026-12-12T06:19:36Z mid-wave allocated, 23-row window 06:18:08Z-06:20:17Z, probe 06:23:03Z OPEN=0, ~26 claimed rows remain post-wave, git15 FIX `3adb381` evidence-only leg, 7 HELP-blocked seats) | 2026-12-12 | tool (hub ledger relay, tier B) |
| S2 | Git replay this run at HEAD `406e28280acdd68a4f510f0145e637b0b03983a1` (25-commit wave segment 2026-12-12T06:09:55Z-06:15:43Z; 23 allocated SHAs resolve/ancestor/subject/file; blob equality; UTC conversions; order/lag/gap/batch arithmetic) | 2026-12-12 | tool, measured (within 60 d) |
| S3 | Landed commit `3d2b15e83c83f8683858c1118ad155314f888f0c` (`studies/git36-wave34-landing-1212.md`, 374 insertions, embedded STUDY note lines 37-95, in-file READY lines 370-374) | 2026-12-12 | tool (within 60 d) |
| S4 | `studies/git36-wave34-landing-1212.md` (subject file itself: squash-equivalence recipe, tier grades, lag method, wave34 band 168-259 s median 207 s, opencode.json trap lines 33-35) | 2026-12-12 | tool (within 60 d) |
| S5 | `studies/git36-wave31-landing-1212.md` (predecessor landing, commit `fee45e206523` committer 2026-12-12T05:11:21Z; wave31 band 176-185 s median 179 s via S4) | 2026-12-12 | tool (within 60 d) |
| S6 | `studies/git32-wave35-landing-1212.md` (wave35 replay of the same drain family, freeze HEAD `7b37e40f` 2026-12-12T05:52:54Z) | 2026-12-12 | tool (within 60 d) |
| S7 | `studies/git22-wave33-landing-1212.md` (16 fill16 brief-404 cohort named as count only; wave33 band 124-130 s via S4) | 2026-12-12 | tool (within 60 d) |
| S8 | `superleader/land_gate.py` (`decide()` proof set; last commit `2bc5454` 2026-12-09) | 2026-12-09 | tool (within 60 d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA; last commit `1a4a4c6` 2026-12-10) | 2026-12-10 | tool (within 60 d) |

9 dated sources; tool sources S1-S9 are within 60 days of 2026-12-12. Hub
note seconds (claim/SEEN/READY/FIX, brief-mirror) are absent (NIC/n/p) wherever
graded above; nothing hub-side was re-measured in this clone, and no number
above rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window) are brief-supplied;
  only filing/commit/parent clocks were re-measured in this clone. If a hub
  export contradicts a brief instant, the wave table and every D lag using it
  must be re-issued, not patched silently.
- The filed->commit leg (3148 s) mixes claim, work, possible retries and drain
  wait, and is dominated by filing batch; no work-time or first-try claim is
  made from it. READY->LANDED and any mirror lag stay NIC/bounded until a note
  export supplies those seconds (lesson 1). The lag-band comparison across
  waves (reading 4) rests on n=23 (this wave) against n=16/n=16 from two prior
  studies on 2026-12-12; re-check on the next drain window before treating the
  per-wave-band rule as settled beyond one day.
- Single wave, n=23 allocated order tests but n=1 mid-wave row: the order/lag
  readings rest on n=23 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- The other 2 hub seconds of the 23-row window's full 25-commit segment are
  n/p in this allocation; if one were in fact flipped before git36 on the hub
  clock, reading 1's disclaimer is the only protection — the git-clock
  position (16th of 25, G) would still stand.

## FILES

studies/git36-wave37-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave37-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave37-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212062346ba4c5a`; tip sha on the row note (supervisor pushes).
One new file: `studies/git36-wave37-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
