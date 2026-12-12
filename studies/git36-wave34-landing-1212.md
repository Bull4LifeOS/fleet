# git36 mid-wave in wave34: row `t_261212041850a7dfd2` landed `fee45e206523` — 2026-12-12

Slug: `git36-wave34-landing-1212` · Date: 2026-12-12 · Seat: git36 · This row: `t_2612120521109b09ae`
Subject row: `t_261212041850a7dfd2` (`SL-GOAL study git36-wave31-landing-1212 [fill16]`,
brief-stated done 2026-12-12T05:14:34Z — 11th of the 16 allocated flips in the
25-row window brief-stated 2026-12-12T05:13:55Z-05:14:52Z)

FILES: studies/git36-wave34-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git36-wave34-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git36-wave34-landing-1212.md`
  is empty (0 hits, measured 2026-12-12), so no other row landed this file first.
  This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave34-landing-1212.md` -> exit 2 (no such file) before the write below.
  Docs-only row: this grep is the red->green test for the deliverable; no code changes.
- Freezes: brief freeze = leader probe 2026-12-12T05:20:55Z (OPEN=0 for this seat,
  brief tier B, 381 s after the subject LANDED second); clone HEAD freeze =
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer 2026-12-12T05:52:54Z,
  `2026-12-12T00:52:54-05:00` converted, tier G), replayed 2026-12-12T05:56:50Z.
  Every count below is true only at its stated freeze; brief context at the probe
  (burst_lander landed 25 git rows on 2026-12-12, done 2026-12-12T05:13:55Z-
  05:14:52Z; 35 READY rows still await verdicts; git15 row `t_261212021054a428f4`
  re-offered todo by site 2026-12-12T05:13:35Z with pause ask standing and FIX
  closed on main `3adb381`; HELP-blocked 7 still blocked, git41's blocked row
  separate) is tier B at 2026-12-12 and is not re-measured here, except that
  commit `3adb381` itself resolves in this clone (tier G, see Sources S9).
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.
- The harness `opencode.json` edit present at worktree start was reverted before
  the first edit of this row (same trap recorded in the subject file at
  `studies/git36-wave31-landing-1212.md:48-49`, measured 2026-12-12).

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit git36's just-landed row `t_261212041850a7dfd2` (brief-stated done
  2026-12-12T05:14:34Z, 11th of the 16 allocated wave34 flips in the 25-row window
  brief-stated 2026-12-12T05:13:55Z-05:14:52Z): reconstruct its note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), measure
  READY->LANDED latency bounds and first-try vs FIX-rounds, check brief-404/mirror
  lag if any, and verify the lander sha `fee45e206523` in-clone instead of assuming
  equivalence. Deliverable: this one file — evidence table with timestamps +
  LANDED sha, >=5 dated sources, ranked conclusion (first = do first). Nothing
  else changes; stand down untouched if the same slug landed first from another row.
- **BEST:** Extend, do not rebuild. This seat's own landed study
  `studies/git36-wave31-landing-1212.md` (the very file the subject row landed,
  commit `fee45e206523`, committer 2026-12-12T05:11:21Z) already fixed the
  blob-level squash-equivalence recipe, the tier grading and the embedded
  STUDY-note shape; `studies/git42-firstflip-1212.md` (2026-12-12) owns the
  first-flip stage-table and wave-order method; `studies/git22-wave33-landing-1212.md`
  (2026-12-12) supplies the 2026-12-12T04:41:25Z wave's offset band and the
  fill16 brief-404 list this row must be checked against; `superleader/land_gate.py`
  (last commit 2026-12-09) is the in-tree gate a lander mirrors. This study
  replays only the subject row's own landing chain and re-tests wave order at
  n=16 allocated / 25 commits. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (freeze 2026-12-12T05:56:50Z).
  Subject landed commit `fee45e2065239d9f6a42a001b707ba7c1bfcac44`: resolves,
  ancestor of HEAD and of `main`, subject names git36 + `t_261212041850a7dfd2`,
  1 file (`studies/git36-wave31-landing-1212.md`, 338 insertions, 0 deletions),
  parent `61459a3c7d163fce2b7258c510f2cd2aec396d82` (git37's wave34 commit, allocated
  pos 10), child `cb972cfde3cf` (git38, allocated pos 12); git stamp
  `2026-12-12T00:11:21-05:00` converts to 2026-12-12T05:11:21Z (G);
  `git log --all --grep=t_261212041850a7dfd2` = exactly one commit (G); blob of
  the landed file at the commit equals the blob at HEAD and at `main`
  (`d0815ffed3ec0ffafc1576f13190a15942a48dbd`, G); the full wave segment on
  `main` counts exactly 25 commits, committer 2026-12-12T05:09:36Z-05:12:04Z
  (G, 148 s span). Hub LANDED second 2026-12-12T05:14:34Z, wave window, probe
  and the other 15 allocated done seconds are brief-stated (B): no board note
  ledger lives in this clone, so claim/SEEN/READY/FIX and any brief-404/mirror
  seconds stay NIC/n/p — never upgraded. `tools/test_study_door.py` is absent in
  this checkout (`tools/` holds only `study_freshness_check.py`, measured
  2026-12-12), so this note ships inside the deliverable, per the precedent in
  the subject file itself (`studies/git36-wave31-landing-1212.md:64-67`).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent/child,
  committer UTC converted from -05:00, `--all --grep` count, blob at commit vs
  HEAD/`main`, seat-branch ref scan); (3) replay all 16 allocated rows the same
  way and join their brief hub seconds (B) as lags (D), plus the full 25-commit
  segment order and its 9 non-allocated commits; (4) stage table filed -> commit
  -> hub, with READY left n/p and READY->LANDED bounded, not invented;
  (5) wave-order + span-compression test git vs hub (n=16 allocated, plus the
  25-commit segment); (6) FIX/first-try and brief-404/mirror-lag readings against
  the brief, `studies/git22-wave33-landing-1212.md` (2026-12-12) and a grep of
  the subject file (no FIX leg and no mirror second named for git36);
  (7) ranked conclusion, sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave34-landing-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note
  chain tabulated with a tier per timestamp and LANDED sha `fee45e206523`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row; full suite green with the count on the READY note.

## Question

Was git36's row mid-wave in wave34 on both clocks, and what did the lander have
to see before the brief-stated hub flip at 2026-12-12T05:14:34Z? Three
sub-questions decide it: (a) does a git commit naming git36 +
`t_261212041850a7dfd2` exist, land exactly the allocated file, and sit where
the hub order says it sits? (b) does its committer time, converted to UTC, sit
coherently before the hub LANDED second, and does git order track hub order
for the allocated rows — and what does the commit->hub lag band look like read
per wave, not carried across waves? (c) can claim/SEEN/READY seconds,
READY->LANDED latency, a FIX/first-try verdict, or a brief-404/mirror lag be
read from this clone at all — and if not, what bounds are honest?

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git36-wave31-landing-1212.md` (this seat, commit `fee45e206523`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 29-84), blob-level squash-equivalence recipe, tier grades, commit->done lag method, its own READY declaration (lines 334-338) | It audits its own subject row (wave29, landed 2026-12-12T04:13:08Z), not its own landing at 2026-12-12T05:14:34Z |
| `studies/git22-wave33-landing-1212.md` (git22, 2026-12-12) | The 2026-12-12T04:41:25Z wave's commit->hub band 124-130 s (lines 216-233), the 16 fill16 claimed-stuck brief-404 list (lines 177-185, 200-202), and the read-only-carriers first-try form | Different wave and seat; its band and its 404 list are inputs to check this row against, not verdicts about it |
| `studies/git42-firstflip-1212.md` (git42, 2026-12-12) | First-flip stage-table method, row-id decode, commit-order==hub-order test, "-05:00 offset trap" | Different wave (02:12Z window, 2026-12-12) and a head seat; this wave's git36 row sits mid-wave, not first |
| `studies/second-journey-landed-1212.md` (git36 subject study, commit `eaa42a5`, 2026-12-12) | Row-id filing encoding (first 12 digits YYMMDDHHMMSS UTC) and the R1 instant test this study reuses | Frozen before either landing existed; cited for the encoding, not re-audited |
| `superleader/land_gate.py` (last commit 2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN between previous READY and it (or earlier same-sha READY with one, no intervening FIX), lines 110-159 | It is the mirror, not the lander: no `burst_lander` code in clone, so its application here is a reconstruction, labelled as such |

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212041850a7dfd2` (row-id decode `261212041850`) | 2026-12-12T04:18:50Z | G (decode; house decode validated in `studies/second-journey-landed-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:50-51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 29-84 of `studies/git36-wave31-landing-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | in-file declaration at lines 334-338 of the landed file (branch `burst/t_261212041850a7dfd2`, "tip sha on the row note"); posting second n/p | G (in-file text) / NIC (hub note second, branch head) | The landed attempt declared itself READY on its own row branch | The hub READY second or the pre-squash sha it named; the squash erased both (row 6) |
| 5 | Pre-land seat branch sha | no branch named `*041850a7dfd2*` in local refs this run (measured 2026-12-12) | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 7 for the one-copy proof instead) |
| 6 | Landed commit `fee45e2065239d9f6a42a001b707ba7c1bfcac44`, subject names git36 + row, 1 file (`studies/git36-wave31-landing-1212.md`, 338 insertions), parent `61459a3c7d163fce2b7258c510f2cd2aec396d82` (git37, allocated), child `cb972cfde3cf` (git38, allocated) | committer 2026-12-12T05:11:21Z (`2026-12-12T00:11:21-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `7b37e40f2c6d` and of `main`, single allocated file, unbroken allocated parent chain at the subject | Any hub note text — git carries no notes |
| 7 | Squash equivalence (one-copy proof): blob of `studies/git36-wave31-landing-1212.md` at the landed commit equals the blob at HEAD and at `main`, all `d0815ffed3ec0ffafc1576f13190a15942a48dbd`; commit is ancestor of HEAD and of `main` | replayed 2026-12-12 | G | Whatever sha the lander's LANDED note names, the content on main is byte-identical to the subject row's landed diff (single-file addition, no intervening edit) | The pre-squash branch sha or its READY second — a rewritten committer stamp erases both |
| 8 | Hub LANDED / done flip for the subject row | 2026-12-12T05:14:34Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 193 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row (contrast git15, whose pause stands and FIX `3adb381` the brief names as evidence only, and commit `3adb381` resolves in-clone at 2026-12-12T04:14:26Z, G) | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T05:56:50Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 10 | Brief-404 / mirror lag for the subject row | `studies/git22-wave33-landing-1212.md:177-185` (2026-12-12) lists 16 fill16 rows claimed-stuck on BURST brief-404 (mirror lag) without naming them in this clone; the subject is a fill16 row (filed 2026-12-12T04:18:50Z, G decode) and its own file names no mirror second | NIC / G negative (in-clone grep) | No mirror lag is evidenced for this row at the freeze, and no measured interval in this study needs one | That the subject was readable at claim time, or that it was never on the 404 list — the hub mirror clock and the list membership are not in this clone |
| 11 | Leader OPEN=0 probe for git36 | 2026-12-12T05:20:55Z, 381 s after row 8; this row filed 2026-12-12T05:21:10Z (row-id decode of `t_2612120521109b09ae`), 15 s after the probe | B (probe) / G-decode (this row) | Seat zeroed by the wave, hence this fill16b study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject, including squash
equivalence at blob level. Rows 2, 4 (hub leg) and the FIX leg of row 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS, LANDED 193 s later" for this row would
invent a timestamp; this study does not write one. The 193 s is
commit->done, not READY->done.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T04:18:50Z -> 05:11:21Z | 3151 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 05:11:21Z -> 05:14:34Z | 193 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 04:18:50Z -> 05:14:34Z | 3344 s | The 193 s is ~6% of the total |
| READY -> hub LANDED | READY at n/p -> 05:14:34Z | >193 s and <=3344 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 05:14:34Z -> 05:20:55Z | 381 s | B clocks |
| Probe -> this row filed | 05:20:55Z -> 05:21:10Z | 15 s | B + G-decode derived |

The cohort context (D, G+B): the 16 allocated rows fall in two filing batches.
The 2026-12-12T04:18:34Z-04:19:00Z batch (9 wave31 seats: git14/16/33/36/37/41/42/47/48)
has filed->commit legs of 3103-3184 s; the 2026-12-12T04:31:06Z-04:31:20Z batch
(7 wave32 seats: git38/43/44/45/46/49/50) has 2305-2445 s. The subject's 3151 s
leg sits inside its batch band. All sixteen batches land inside the same 148 s
git window (05:09:36Z-05:12:04Z, G), so the ~800 s filed->commit gap between
batches is a filing-time artefact, not evidence of faster work or of first-try
(row 9 above) — the same artefact the subject file measured for wave31 at
`studies/git36-wave31-landing-1212.md:145-153` (2026-12-12).

## Wave-order test — does mid-wave track on both clocks? (D, n=16 allocated)

Replayed 2026-12-12 at HEAD `7b37e40f2c6d`: every allocated row below resolves
to exactly one `--all --grep` commit, an ancestor of HEAD, naming its seat +
row and landing exactly one file (G). Hub LANDED seconds are brief tier B;
lags are derived (D). Order below is hub-done order.

| Pos | Seat | Row | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|---|
| 1 | git43 | t_26121204311184d765 | 7d7ea9b3ccab | 2026-12-12T05:09:36Z | 2026-12-12T05:13:55Z | 259 |
| 2 | git44 | t_261212043114204955 | 263e872a08df | 2026-12-12T05:10:36Z | 2026-12-12T05:14:06Z | 210 |
| 3 | git14 | t_261212041834c381c7 | c51e579aaf9f | 2026-12-12T05:10:41Z | 2026-12-12T05:14:09Z | 208 |
| 4 | git48 | t_26121204190032d3ab | 34d25e5f732e | 2026-12-12T05:10:43Z | 2026-12-12T05:14:11Z | 208 |
| 5 | git42 | t_261212041856c03ab1 | 18b72065c127 | 2026-12-12T05:10:45Z | 2026-12-12T05:14:13Z | 208 |
| 6 | git16 | t_261212041836c3f391 | 11a0f534c10b | 2026-12-12T05:10:50Z | 2026-12-12T05:14:18Z | 208 |
| 7 | git46 | t_26121204311792bb7e | a12b573f281b | 2026-12-12T05:10:53Z | 2026-12-12T05:14:20Z | 207 |
| 8 | git47 | t_261212041858982978 | 378c0a9e5a27 | 2026-12-12T05:10:58Z | 2026-12-12T05:14:25Z | 207 |
| 9 | git50 | t_26121204312070bcf0 | 6c04e9eb249d | 2026-12-12T05:11:01Z | 2026-12-12T05:14:28Z | 207 |
| 10 | git37 | t_261212041852acc350 | 61459a3c7d16 | 2026-12-12T05:11:18Z | 2026-12-12T05:14:32Z | 194 |
| 11 | **git36** | t_261212041850a7dfd2 | **fee45e206523** | **2026-12-12T05:11:21Z** | **2026-12-12T05:14:34Z** | **193** |
| 12 | git38 | t_26121204310683ef02 | cb972cfde3cf | 2026-12-12T05:11:23Z | 2026-12-12T05:14:37Z | 194 |
| 13 | git45 | t_261212043115cc8cb9 | f9b5843a3620 | 2026-12-12T05:11:43Z | 2026-12-12T05:14:41Z | 178 |
| 14 | git33 | t_261212041847c1e742 | 060ee118768b | 2026-12-12T05:11:51Z | 2026-12-12T05:14:46Z | 175 |
| 15 | git41 | t_261212041854775730 | 1c48d82adb93 | 2026-12-12T05:11:54Z | 2026-12-12T05:14:48Z | 174 |
| 16 | git49 | t_26121204311917fb7d | 4f6b3fa42f82 | 2026-12-12T05:12:04Z | 2026-12-12T05:14:52Z | 168 |

Readings (D, G order vs B order):

1. **Mid-wave on both clocks, qualified by subset.** Git order over the full
   segment (25 commits, 2026-12-12T05:09:36Z-05:12:04Z, G) places git36
   `fee45e206523` 17th of 25: its parent is git37's allocated commit
   `61459a3c7d16` (pos 10) and its child is git38's `cb972cfde3cf` (pos 12),
   so the allocated parent chain is unbroken at the subject. Its hub second
   is 11th of the 16 allocated. The honest claim is "17th of 25 commits
   (git, G) and 11th of 16 allocated (hub, B)" — never a bare "11th of 25"
   on the hub clock, whose other 9 seconds inside the
   2026-12-12T05:13:55Z-05:14:52Z window are n/p in this allocation. The
   allocated seats do hold both window edges (git43 first, git49 last, B).
2. **Allocated order agrees seat-for-seat, again.** Sorting the 16 allocated
   commits by committer UTC reproduces the hub-done order exactly (16/16, D
   on G+B), even though 9 non-allocated wave commits interleave in the
   segment (git3/git6/git1/git2/git5 wave33 studies and four SL-PLAN round-31
   commits, all G subjects measured 2026-12-12). This repeats wave31's 16/16
   agreement (`studies/git36-wave31-landing-1212.md:193-199`, 2026-12-12) and
   wave33's 11/11 (`studies/git22-wave33-landing-1212.md:221-226`, 2026-12-12):
   three waves on 2026-12-12, one application order.
3. **The lag band is per-wave and falls across the wave.** The 16 lags span
   168-259 s (mean 199.9 s, median 207 s, n=16, D); the subject's 193 s sits
   14 s below the median, 5th smallest of 16. The fall is span compression,
   not per-row lander speed: allocated git span 148 s
   (05:09:36Z-05:12:04Z) against hub span 57 s (05:13:55Z-05:14:52Z), so
   earlier positions mechanically carry larger lags. The head lag (git43,
   259 s) is a start artefact — its commit precedes the next segment commit
   by 47 s (05:09:36Z -> 05:10:23Z, G), against 2-20 s for the other gaps.
4. **Bands do not carry across waves.** Same-day predecessors: wave31 lags
   176-185 s, median 179 s (`studies/git36-wave31-landing-1212.md:200-204`,
   window 2026-12-12T04:12:13Z-04:13:10Z); wave33 lags 124-130 s
   (`studies/git22-wave33-landing-1212.md:227-233`, hub span 22 s wider than
   its 17 s git span — expansion, the opposite compression); wave34 lags
   168-259 s, median 207 s (this table). Quoting any one wave's band — or the
   subject file's 180 s (2026-12-12T04:13:08Z row) — for this wave would
   invent lag this wave does not have, in both directions.
5. **The -05:00 offset trap repeats.** git36's stamp reads
   2026-12-12T00:11:21-05:00 local but converts to 2026-12-12T05:11:21Z UTC.
   Convert before any date join, or the mid-wave commit appears to predate
   its own wave by five hours.

## Findings

1. **The subject landing is identity-proven and mid-wave: PASS-ID,
   PARTIAL-NOTE.** Commit `fee45e206523` is the only commit in all refs naming
   `t_261212041850a7dfd2`, is an ancestor of HEAD `7b37e40f2c6d` and of `main`,
   lands exactly the allocated file, and sits 17th of 25 in the wave segment
   with allocated parent git37 and allocated child git38 (all measured
   2026-12-12). Its brief hub flip 2026-12-12T05:14:34Z is tier B and is
   paired by row id, never by the 193 s clock proximity.
2. **Squash equivalence is verified at blob level, not assumed.** Landed
   commit `fee45e206523` (2026-12-12T05:11:21Z, tier G) is a single-file
   addition, and that file's blob at the landed commit
   (`d0815ffed3ec0ffafc1576f13190a15942a48dbd`) is identical at HEAD and at
   `main`. No wrong-content or wrong-sha land hides in this row, whatever sha
   the lander's note text carries.
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (193 s, 3344 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 193 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support. The in-file READY declaration (subject lines 334-338) proves the
   attempt declared READY; it does not supply the hub READY second (row 4).
4. **First-try is not proven; no-FIX is a tier-B negative; no mirror lag is
   evidenced.** The brief names no FIX leg for git36 (it names git15's pause
   and FIX commit `3adb381` as evidence only — that commit resolves in-clone
   at 2026-12-12T04:14:26Z, tier G — and the 7 HELP-blocked seats, git41's
   blocked row separate), and no FIX or brief-404/mirror leg for this row
   exists in-clone (rows 9-10). The subject is a fill16 row, and the fill16
   brief-404 cohort is named only as a count (16) in
   `studies/git22-wave33-landing-1212.md` (2026-12-12); membership for this
   row is NIC, so neither "never stuck" nor "stuck then mirrored" is printable.
   The honest verdict is "no FIX round and no mirror lag evidenced at the
   2026-12-12T05:56:50Z freeze", never a printed PASS on the K05 leg.
   Mid-wave position and first-try stay separate columns.
5. **Mid-wave is filing batch + drain order with span compression, not speed.**
   The subject filed in the 2026-12-12T04:18:50Z batch whose filed->commit legs
   (3103-3184 s) are ~800 s longer than the 04:31 batch's (2305-2445 s) purely
   because all batches land in the same 148 s git window; its 193 s lag is
   14 s below the cohort median because the hub span (57 s) compresses the
   git span (148 s). Any "mid-wave = middling work" reading is refuted by this
   wave's own table.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX exit kind,
   lander-commit sha/time, hub LANDED second, brief-mirror second if any —
   captured at flip time, row-id keyed. This is now the third consecutive
   git36 wave on 2026-12-12 where every note leg is NIC forever from clone
   evidence (wave29 head row in `studies/git36-wave29-landing-1212.md`,
   wave31 penultimate row in `studies/git36-wave31-landing-1212.md`, and this
   wave34 mid-wave row): READY->LANDED is only bounded (193 s, 3344 s],
   first-try cannot be separated from a retry, and fill16 brief-404
   membership cannot be settled for a row the cohort list would otherwise cover.
2. **Publish the per-wave lag band with both spans at the freeze.** Print, per
   wave: git span, hub span, compression or expansion, commit->hub lag range
   and median in wave order, and flag head-position artefacts (here git43's
   259 s after a 47 s pre-wave gap). Never carry a band across waves: on
   2026-12-12 alone the bands are 124-130 s (wave33), 176-185 s (wave31) and
   168-259 s (wave34) — a carried band is wrong by up to 80 s at the median.
3. **Verify landed shas in-clone before citing them.** Recipe: `git log --all
   --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes, HEAD and
   `main`), `git show --stat` (1 file, 338 insertions), parent/child check,
   blob at commit vs HEAD/`main`. It disposed of the squash question for the
   mid-wave row with no hub access.
4. **State subset vs wave and both clocks on every position claim.**
   "17th of 25 commits (git, G) and 11th of 16 allocated (hub, B)" is citable;
   "11th of 25" on the hub clock is not, until the other 9 hub seconds of the
   05:13:55Z-05:14:52Z window (2026-12-12) are named. Print committer UTC
   (converted from -05:00) beside any position claim.
5. **Name the filing batch in every lag claim, and keep position, lag and
   first-try in three separate columns.** A filed->commit leg without its
   batch (04:18 / 04:31 on 2026-12-12) reads as a work-time claim this clone
   cannot support; the batch is derivable from the row id (G) and costs one
   phrase. At n=16 allocated, hub order equals git order seat-for-seat three
   waves running — position is drain order, never speed or first-try.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-5 become
one-line readouts instead of replays, and rule 2's band gets its READY edge.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill16b brief `t_2612120521109b09ae` (git36 allocation: done 2026-12-12T05:14:34Z mid-wave allocated, 25-row window 05:13:55Z-05:14:52Z, 16 allocated done seconds, probe 05:20:55Z OPEN=0, 35 READY awaiting verdicts, git15 FIX `3adb381` evidence-only leg, 7 HELP-blocked seats with git41 separate) | 2026-12-12 | tool (hub ledger relay, tier B) |
| S2 | Git replay this run at HEAD `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (25-commit wave segment 2026-12-12T05:09:36Z-05:12:04Z; 16 allocated SHAs resolve/ancestor/subject/file; blob equality; UTC conversions; order/lag/gap/batch arithmetic; unbroken allocated parent chain at the subject) | 2026-12-12 | tool, measured (within 60 d) |
| S3 | Landed commit `fee45e2065239d9f6a42a001b707ba7c1bfcac44` (`studies/git36-wave31-landing-1212.md`, 338 insertions, embedded STUDY note lines 29-84, in-file READY lines 334-338) | 2026-12-12 | tool (within 60 d) |
| S4 | `studies/git36-wave31-landing-1212.md` (subject file itself: squash-equivalence recipe, tier grades, lag method, wave31 band 176-185 s median 179 s) | 2026-12-12 | tool (within 60 d) |
| S5 | `studies/git22-wave33-landing-1212.md` (wave33 band 124-130 s, 11/11 order agreement, 16 fill16 brief-404 cohort named as count only) | 2026-12-12 | tool (within 60 d) |
| S6 | `studies/git42-firstflip-1212.md` (git42 first-flip method, row-id decode, -05:00 trap, order-test precedent) | 2026-12-12 | tool (within 60 d) |
| S7 | `studies/second-journey-landed-1212.md` (row-id filing encoding, R1 instant test; subject commit `eaa42a5`) | 2026-12-12 | tool (within 60 d) |
| S8 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 43-51; last commit `2bc5454`) | 2026-12-09 | tool (within 60 d) |
| S9 | Contrast commit `3adb38101f925b8d5d70d241877b344a4ad45d96` (git15 FIX row `t_261212021054a428f4` fleet-main landing named in the brief; resolves in-clone at 2026-12-12T04:14:26Z) | 2026-12-12 | tool (within 60 d) |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA; last commit `1a4a4c6`) | 2026-12-10 | tool (within 60 d) |
| S11 | `studies/ready-to-landed-latency-1210.md` (READY->LANDED distribution method and per-wave band warning from the 2026-12-10 wave) | 2026-12-10 | tool (within 60 d) |

11 dated sources; tool sources S1-S11 are within 60 days of 2026-12-12. Hub
note seconds (claim/SEEN/READY/FIX, brief-mirror) are absent (NIC/n/p) wherever
graded above; nothing hub-side was re-measured in this clone, and no number
above rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window) are brief-supplied;
  only filing/commit/parent clocks were re-measured in this clone. If a hub
  export contradicts a brief instant, the wave table and every D lag using it
  must be re-issued, not patched silently.
- The filed->commit leg (3151 s) mixes claim, work, possible retries and drain
  wait, and is dominated by filing batch; no work-time or first-try claim is
  made from it. READY->LANDED and any mirror lag stay NIC/bounded until a note
  export supplies those seconds (lesson 1). The lag-band comparison across
  waves (finding 4 in the wave test) rests on n=11/n=16/n=16 allocated sets
  from three different studies on 2026-12-12; re-check on the next drain
  window before treating the per-wave-band rule as settled beyond one day.
- Single wave, n=16 allocated order tests but n=1 mid-wave row: the
  order/lag readings rest on n=16 (D), the chain grading on this row alone
  (n=1); re-check on the next drain window before treating either as settled.
- The other 9 hub seconds of the 25-row window are n/p in this allocation; if
  one were in fact flipped before git36 on the hub clock, reading 1's
  disclaimer is the only protection — the git-clock position (17th of 25, G)
  would still stand.

## FILES

studies/git36-wave34-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave34-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave34-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_2612120521109b09ae`; tip sha on the row note (supervisor pushes).
One new file: `studies/git36-wave34-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
