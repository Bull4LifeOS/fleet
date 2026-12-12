# Penultimate flip of wave31: git36's wave29-landing row `b7871b562f69` — 2026-12-12

Slug: `git36-wave31-landing-1212` · Date: 2026-12-12 · Seat: git36 · This row: `t_261212041850a7dfd2`
Subject row: `t_2612120341050eb580` (`SL-GOAL study git36-wave29-landing-1212 [fill24b]`,
brief-stated done 2026-12-12T04:13:08Z — the penultimate allocated flip of the wave31 window)

FILES: studies/git36-wave31-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git36-wave31-landing-1212.md`
  is absent in this worktree and `git log --all --oneline -- studies/git36-wave31-landing-1212.md`
  is empty, so no other row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git36-wave31-landing-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T04:18:25Z (OPEN=0 for this seat,
  brief tier B, 317 s after the subject LANDED second); clone HEAD freeze =
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` replayed 2026-12-12T04:56:20Z
  (git, tier G). Every count below is true only at its stated freeze; brief context
  at the probe (36 READY rows awaiting verdicts, git15 WORKFLOW-PATCH proof landed
  2026-12-12T04:01:19Z with FIX row `t_261212021054a428f4` DONE on fleet main
  `3adb381` and orchestrator resume pending, 7 HELP-blocked seats) is tier B at
  2026-12-12 and is not re-measured here, except that commit `3adb381` itself
  resolves in this clone (tier G, see Sources S9).
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit git36's just-landed row `t_2612120341050eb580` (brief-stated done
  2026-12-12T04:13:08Z, penultimate of the 16 allocated wave31 flips in the
  25-row window brief-stated 2026-12-12T04:12:13Z-04:13:10Z): reconstruct its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), measure
  READY->LANDED latency and first-try vs FIX-rounds, check brief-404/mirror lag if
  any, and verify the lander's squash sha in-clone instead of assuming equivalence.
  Deliverable: this one file — evidence table with timestamps + LANDED sha, >=5
  dated sources, ranked conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. This seat's own landed study
  `studies/git36-wave29-landing-1212.md` (the very file the subject row landed,
  commit `b7871b562f69`, committer 2026-12-12T04:10:08Z) already fixed the
  blob-level squash-equivalence recipe, the tier grading and the embedded
  STUDY-note shape; `studies/git42-firstflip-1212.md` (2026-12-12) owns the
  first-flip stage-table and wave-order method; `superleader/land_gate.py`
  (last commit 2026-12-09) is the in-tree gate a lander mirrors. This study
  replays only the subject row's own landing chain and its penultimate position,
  and re-tests wave order at n=16 allocated / 25 commits. No new tool. The
  pre-existing harness `opencode.json` edit was reverted before the first edit
  of this row (same trap the subject file itself records at its line 57-58).
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (freeze 2026-12-12T04:56:20Z).
  Subject landed commit `b7871b562f69eb3373fb9bfa0c7c0d3900c7fa5f`: resolves,
  ancestor of HEAD and of `main`, subject names git36 + `t_2612120341050eb580`,
  1 file (`studies/git36-wave29-landing-1212.md`, 320 insertions, 0 deletions),
  parent `0d00abf41c50cbf0276e2c11eaf7b7a79804079e` (git24's wave31 commit);
  git stamp `2026-12-11T23:10:08-05:00` converts to 2026-12-12T04:10:08Z (G);
  `git log --all --grep=t_2612120341050eb580` = exactly one commit (G); blob of
  the landed file at the commit equals the blob at HEAD
  (`f1106692a95aa07ed3d86bb7707b126f5d008ad2`, G); the full wave segment
  `a6574fd07902..ff871c1fc235` counts exactly 25 commits (G). Hub LANDED second
  2026-12-12T04:13:08Z, wave window, probe and the other 15 allocated done
  seconds are brief-stated (B): no board note ledger lives in this clone, so
  claim/SEEN/READY/FIX and any brief-404/mirror seconds stay NIC/n/p — never
  upgraded. `tools/test_study_door.py` is absent in this checkout (`tools/`
  holds only `study_freshness_check.py`, measured 2026-12-12), so this note
  ships inside the deliverable, per the precedent in the subject file itself
  (`studies/git36-wave29-landing-1212.md:59-62`).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count, blob at commit vs HEAD,
  seat-branch ref scan); (3) replay all 16 allocated rows the same way and join
  their brief hub seconds (B) as lags (D), plus the full 25-commit segment
  order; (4) stage table filed -> commit -> hub, with READY left n/p and
  READY->LANDED bounded, not invented; (5) wave-order test git vs hub (n=16
  allocated, plus the 25-commit segment and its 9 non-allocated commits);
  (6) FIX/first-try and brief-404/mirror-lag readings against the brief and a
  grep of the subject file (no FIX leg and no mirror second named for git36);
  (7) ranked conclusion, sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave31-landing-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note
  chain tabulated with a tier per timestamp and LANDED sha `b7871b562f69`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row; full suite green with the count on the READY note.

## Question

Was git36's row the penultimate flip of wave31 on both clocks, and what did the
lander have to see before the brief-stated hub flip at 2026-12-12T04:13:08Z?
Three sub-questions decide it: (a) does a git commit naming git36 +
`t_2612120341050eb580` exist, land exactly the allocated file, and sit
penultimate in the wave's commit order? (b) does its committer time, converted
to UTC, sit coherently before the hub LANDED second, and does git order track
hub order for the allocated rows? (c) can claim/SEEN/READY seconds,
READY->LANDED latency, a FIX/first-try verdict, or a brief-404/mirror lag be
read from this clone at all — and if not, what bounds are honest?

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git36-wave29-landing-1212.md` (this seat, commit `b7871b562f69`, 2026-12-12) | The subject file itself: embedded STUDY note (lines 26-77), blob-level squash-equivalence recipe, tier grades, commit->done lag method, its own READY declaration (lines 316-320) | It audits its own subject row (wave25, landed 2026-12-12T03:28:45Z), not its own landing at 2026-12-12T04:13:08Z |
| `studies/git42-firstflip-1212.md` (git42, 2026-12-12) | First-flip stage-table method, row-id decode, commit-order==hub-order test, "-05:00 offset trap" | Different wave (02:12Z window, 2026-12-12) and a head seat; this wave's git36 row sits penultimate, not first |
| `studies/second-journey-landed-1212.md` (git36 subject study, commit `eaa42a5`, 2026-12-12) | Row-id filing encoding (first 12 digits YYMMDDHHMMSS UTC) and the R1 instant test this study reuses | Frozen before either landing existed; cited for the encoding, not re-audited |
| `superleader/land_gate.py` (last commit 2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN between previous READY and it (or earlier same-sha READY with one, no intervening FIX), lines 110-159 | It is the mirror, not the lander: no `burst_lander` code in clone, so its application here is a reconstruction, labelled as such |

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_2612120341050eb580` (row-id decode `261212034105`) | 2026-12-12T03:41:05Z | G (decode; house decode validated in `studies/second-journey-landed-1212.md`, 2026-12-12) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:51,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 26-77 of `studies/git36-wave29-landing-1212.md` | G (content) / NIC (posting second) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) | When it was posted on the row; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | in-file declaration at lines 316-320 of the landed file (branch `burst/t_2612120341050eb580`, "tip sha on the row note"); posting second n/p | G (in-file text) / NIC (hub note second, branch head) | The landed attempt declared itself READY on its own row branch | The hub READY second or the pre-squash sha it named; the squash erased both (row 6) |
| 5 | Pre-land seat branch sha | no branch named `*0341050eb580*` in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 7 for the one-copy proof instead) |
| 6 | Landed commit `b7871b562f69eb3373fb9bfa0c7c0d3900c7fa5f`, subject names git36 + row, 1 file (`studies/git36-wave29-landing-1212.md`, 320 insertions), parent `0d00abf41c50cbf0276e2c11eaf7b7a79804079e` | committer 2026-12-12T04:10:08Z (`2026-12-11T23:10:08-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `f4ea304727ec` and of `main`, single allocated file | Any hub note text — git carries no notes |
| 7 | Squash equivalence (one-copy proof): blob of `studies/git36-wave29-landing-1212.md` at the landed commit equals the blob at HEAD, both `f1106692a95aa07ed3d86bb7707b126f5d008ad2`; commit is ancestor of HEAD and of `main` | replayed 2026-12-12 | G | Whatever sha the lander's LANDED note names, the content on main is byte-identical to the subject row's landed diff (single-file addition, no intervening edit) | The pre-squash branch sha or its READY second — a rewritten committer stamp erases both |
| 8 | Hub LANDED / done flip for the subject row | 2026-12-12T04:13:08Z | B (brief) | Position in the wave (table below); commit->hub apparent lag 180 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row (contrast git15, whose pause + FIX commit `3adb381` the brief names as evidence only, and commit `3adb381` resolves in-clone, G) | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T04:56:20Z freeze | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS |
| 10 | Brief-404 / mirror lag for the subject row | no 404 or mirror second in clone; grep of the subject file for 404/mirror finds no such leg (only mirror-as-lander text, measured 2026-12-12) | NIC / G negative (in-clone grep) | No mirror lag is evidenced for this row at the freeze | That the brief was readable at claim time — the hub mirror clock is not in this clone |
| 11 | Leader OPEN=0 probe for git36 | 2026-12-12T04:18:25Z, 317 s after row 8 | B (brief) | Seat zeroed by the wave, hence this fill16 study exists | Anything about this row's own claim/READY seconds |

Read strictly: rows 6-7 are PASS-ID for the subject, including squash
equivalence at blob level. Rows 2, 4 (hub leg) and the FIX leg of row 9 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Any sentence of
the form "READY was posted at HH:MM:SS, LANDED 180 s later" for this row would
invent a timestamp; this study does not write one. The 180 s is
commit->done, not READY->done.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T03:41:05Z -> 04:10:08Z | 1743 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 04:10:08Z -> 04:13:08Z | 180 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 03:41:05Z -> 04:13:08Z | 1923 s | The 180 s is ~9% of the total |
| READY -> hub LANDED | READY at n/p -> 04:13:08Z | >180 s and <=1923 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 04:13:08Z -> 04:18:25Z | 317 s | B clocks |

The cohort context (D, G+B): the 16 allocated rows fall in three filing batches.
The 2026-12-12T03:16:26Z-03:16:44Z batch (9 wave28 seats: git16/17/18/19/20/41/42/47/48)
has filed->commit legs of 3173-3220 s; git14, filed 2026-12-12T03:23:48Z, has
2737 s; and the 2026-12-12T03:40:43Z-03:41:07Z batch (6 wave29 seats incl. the
subject) has 1712-1758 s. The subject's 1743 s leg sits mid-batch (row 1 of its
batch by filed order is git21 at 03:40:43Z; the subject is 5th of 6). All three
batches land inside the same 44 s git window (04:09:25Z-04:10:09Z, G), so the
short filed->commit leg of the 03:41 batch is a filing-time artefact, not
evidence of faster work or of first-try (row 9 above).

## Wave-order test — does penultimate track on both clocks? (D, n=16 allocated)

Replayed 2026-12-12 at HEAD `f4ea304727ec`: every allocated row below resolves
to exactly one `--all --grep` commit, an ancestor of HEAD, naming its seat +
row and landing exactly one file (G). Hub LANDED seconds are brief tier B;
lags are derived (D). Order below is hub-done order.

| Pos | Seat | Row | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) |
|---|---|---|---|---|---|---|
| 1 | git14 | t_26121203234852174b | c791499fb637 | 2026-12-12T04:09:25Z | 2026-12-12T04:12:21Z | 176 |
| 2 | git20 | t_2612120316324ccca0 | e846c8247b60 | 2026-12-12T04:09:32Z | 2026-12-12T04:12:30Z | 178 |
| 3 | git34 | t_261212034102fb292a | 15d78e21bc66 | 2026-12-12T04:09:34Z | 2026-12-12T04:12:33Z | 179 |
| 4 | git48 | t_2612120316440d40dc | 430e4977917c | 2026-12-12T04:09:37Z | 2026-12-12T04:12:37Z | 180 |
| 5 | git33 | t_2612120341005446b2 | 72e3292738f0 | 2026-12-12T04:09:39Z | 2026-12-12T04:12:39Z | 180 |
| 6 | git37 | t_26121203410792791c | 86de7de745dd | 2026-12-12T04:09:41Z | 2026-12-12T04:12:42Z | 181 |
| 7 | git47 | t_26121203164200e071 | ff037d60a4f9 | 2026-12-12T04:09:44Z | 2026-12-12T04:12:49Z | 185 |
| 8 | git17 | t_26121203162774fb28 | 00167a07e33a | 2026-12-12T04:09:46Z | 2026-12-12T04:12:51Z | 185 |
| 9 | git16 | t_261212031626348346 | 194600737ae4 | 2026-12-12T04:09:57Z | 2026-12-12T04:12:54Z | 177 |
| 10 | git21 | t_26121203404310a391 | 78ee31141c00 | 2026-12-12T04:09:59Z | 2026-12-12T04:12:56Z | 177 |
| 11 | git41 | t_261212031634ee3ff2 | 214a91acf272 | 2026-12-12T04:10:01Z | 2026-12-12T04:12:58Z | 177 |
| 12 | git19 | t_26121203163107c298 | fc4cd6ff7f6b | 2026-12-12T04:10:03Z | 2026-12-12T04:13:01Z | 178 |
| 13 | git42 | t_261212031635f6e19f | e706201a062f | 2026-12-12T04:10:04Z | 2026-12-12T04:13:03Z | 179 |
| 14 | git24 | t_261212034048465dde | 0d00abf41c50 | 2026-12-12T04:10:06Z | 2026-12-12T04:13:05Z | 179 |
| 15 | **git36** | t_2612120341050eb580 | **b7871b562f69** | **2026-12-12T04:10:08Z** | **2026-12-12T04:13:08Z** | **180** |
| 16 | git18 | t_2612120316298fdd4e | ff871c1fc235 | 2026-12-12T04:10:09Z | 2026-12-12T04:13:10Z | 181 |

Readings (D, G order vs B order):

1. **Penultimate on both clocks, qualified by subset.** Git order over the full
   segment `a6574fd07902..ff871c1fc235` (25 commits, 2026-12-12T04:09:16Z-
   04:10:09Z, G) places git36 `b7871b562f69` 24th of 25: its parent is git24's
   allocated commit `0d00abf41c50` (pos 14) and its child is git18's
   `ff871c1fc235`, the segment tip and last allocated hub flip
   (2026-12-12T04:13:10Z, the brief window end, B). Its hub second is 15th of
   the 16 allocated. So the honest claim is "24th of 25 commits (git, G) and
   15th of 16 allocated (hub, B)" — never a bare "penultimate of 25" on the hub
   clock, whose other 9 seconds (window start 2026-12-12T04:12:13Z, B) are n/p
   in this allocation.
2. **Allocated order agrees seat-for-seat.** Sorting the 16 allocated commits
   by committer UTC reproduces the hub-done order exactly (16/16, D on G+B),
   even though 9 non-allocated wave commits interleave in the segment: the
   parent chain breaks at exactly 4 allocated rows (git14's parent
   `6c6a4dfe3d83` git12, git20's `822d67821e74` git5, git48's `eda106d96941`
   git6, git47's `86552c1263bb` git7 — all G subjects measured 2026-12-12) and
   is unbroken elsewhere, including at the subject.
3. **Penultimate is not the slowest lag.** The 16 lags span 176-185 s
   (mean 179.5 s, median 179 s, n=16, D); the subject's 180 s sits 1 s above
   the median, tied with git33 and git48. The two largest lags (185 s) sit at
   positions 7-8 (git47/git17), and the smallest (176 s) at position 1
   (git14). Crediting the tail seat with slowness would invert the evidence.
4. **Hub span vs git span.** Allocated hub span 49 s (04:12:21Z-04:13:10Z,
   gaps 2-9 s, median 3 s, D) vs allocated git span 44 s
   (04:09:25Z-04:10:09Z); the full 25-commit git span is 53 s. Position is
   evidence (16/16 order agreement), not noise — but only with the
   allocated-vs-wave disclaimer of reading 1.
5. **The -05:00 offset trap repeats.** git36's stamp reads
   2026-12-11T23:10:08-05:00 local but converts to 2026-12-12T04:10:08Z UTC.
   Convert before any date join, or the penultimate commit appears to predate
   its own wave by a day.

## Findings

1. **The subject landing is identity-proven and penultimate: PASS-ID,
   PARTIAL-NOTE.** Commit `b7871b562f69` is the only commit in all refs naming
   `t_2612120341050eb580`, is an ancestor of HEAD `f4ea304727ec` and of `main`,
   lands exactly the allocated file, and sits 24th of 25 in the wave segment
   `a6574fd07902..ff871c1fc235` with allocated parent git24 and allocated child
   git18 (all measured 2026-12-12). Its brief hub flip 2026-12-12T04:13:08Z is
   tier B and is paired by row id, never by the 180 s clock proximity.
2. **Squash equivalence is verified at blob level, not assumed.** Landed
   commit `b7871b562f69` (2026-12-12T04:10:08Z, tier G) is a single-file
   addition, and that file's blob at the landed commit
   (`f1106692a95aa07ed3d86bb7707b126f5d008ad2`) is identical at HEAD.
   No wrong-content or wrong-sha land hides in this row, whatever sha the
   lander's note text carries.
3. **READY->LANDED latency is bounded, not measured.** READY/SEEN/claim
   seconds are NIC (no board ledger in clone); the defensible statement is
   READY->hub in (180 s, 1923 s] by the gate shape (READY precedes the lander
   commit, follows filing). The 180 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support. The in-file READY declaration (subject lines 316-320) proves the
   attempt declared READY; it does not supply the hub READY second (row 4).
4. **First-try is not proven; no-FIX is a tier-B negative; no mirror lag is
   evidenced.** The brief names no FIX leg for git36 (it names git15's pause/FIX
   commit `3adb381` as evidence only — that commit resolves in-clone at
   2026-12-12T04:14:26Z, tier G — and the 7 HELP-blocked seats as separate
   rows), and no FIX or brief-404/mirror leg for this row exists in-clone
   (rows 9-10). The honest verdict is "no FIX round and no mirror lag evidenced
   at the 2026-12-12T04:56:20Z freeze", never a printed PASS on the K05 leg.
   Penultimate position and first-try stay separate columns.
5. **Penultimate is filing-batch + drain order, not speed.** The subject filed
   in the 2026-12-12T03:41:05Z batch whose filed->commit legs (1712-1758 s) are
   ~1450 s shorter than the 03:16 batch's (3173-3220 s) purely because all
   batches land in the same 44 s git window; its 180 s lag is 1 s above the
   cohort median. Any "penultimate = slowest work" reading is refuted by this
   wave's own table.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, any FIX exit kind,
   lander-commit sha/time, hub LANDED second, brief-mirror second if any —
   captured at flip time, row-id keyed. Two waves in a row now prove the cost:
   for the wave29 head row on 2026-12-12 (`studies/git36-wave29-landing-1212.md`)
   and again for this wave31 penultimate row, every note leg is NIC forever
   from clone evidence, READY->LANDED is only bounded (180 s, 1923 s], and
   first-try cannot be separated from a retry.
2. **Verify landed shas in-clone before citing them.** Recipe: `git log --all
   --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes, HEAD and
   `main`), `git show --stat` (1 file, 320 insertions), parent check, blob at
   commit vs HEAD. It disposed of the squash question for the penultimate row
   with no hub access.
3. **State subset vs wave and both clocks on every position claim.**
   "24th of 25 commits (git, G) and 15th of 16 allocated (hub, B)" is citable;
   "penultimate of 25" on the hub clock is not, until the other 9 hub seconds
   of the 04:12:13Z-04:13:10Z window are named. Print committer UTC (converted
   from -05:00) beside any "last/second-last" claim.
4. **Read position as drain order, never as speed or first-try.** At n=16
   allocated the hub order equals git order seat-for-seat, the penultimate lag
   (180 s) is 1 s above the median (179 s), and the filed->commit spread
   (1712-3220 s) is explained by filing batch, not work speed. Keep position,
   lag and first-try in three separate columns.
5. **Name the filing batch in every lag claim.** A filed->commit leg without
   its batch (03:16 / 03:23 / 03:41 on 2026-12-12) reads as a work-time claim
   this clone cannot support; the batch is derivable from the row id (G) and
   costs one phrase.

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 3-5 become
one-line readouts instead of replays.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill16 brief `t_261212041850a7dfd2` (git36 allocation: done 2026-12-12T04:13:08Z penultimate allocated, 25-row window 04:12:13Z-04:13:10Z, 16 allocated done seconds, probe 04:18:25Z, 36 READY awaiting verdicts, git15 FIX `3adb381` evidence-only leg, 7 HELP-blocked seats) | 2026-12-12 | tool (hub ledger relay, tier B) |
| S2 | Git replay this run at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (25-commit wave `a6574fd07902..ff871c1fc235`; 16 allocated SHAs resolve/ancestor/subject/file; blob equality; UTC conversions; order/lag/gap/batch arithmetic; parent-chain breaks at git14/git20/git48/git47) | 2026-12-12 | tool, measured (within 60 d) |
| S3 | Landed commit `b7871b562f69eb3373fb9bfa0c7c0d3900c7fa5f` (`studies/git36-wave29-landing-1212.md`, 320 insertions, embedded STUDY note lines 26-77, in-file READY lines 316-320) | 2026-12-12 | tool (within 60 d) |
| S4 | `studies/git36-wave29-landing-1212.md` (subject file itself: squash-equivalence recipe, tier grades, lag method) | 2026-12-12 | tool (within 60 d) |
| S5 | `studies/git42-firstflip-1212.md` (git42 first-flip method, row-id decode, -05:00 trap, n=24 order test precedent) | 2026-12-12 | tool (within 60 d) |
| S6 | `studies/second-journey-landed-1212.md` (row-id filing encoding, R1 instant test; subject commit `eaa42a5`) | 2026-12-12 | tool (within 60 d) |
| S7 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN forms lines 45-51; last commit `2bc5454`) | 2026-12-09 | tool (within 60 d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA; last commit `1a4a4c6`) | 2026-12-10 | tool (within 60 d) |
| S9 | Contrast commit `3adb38101f925b8d5d70d241877b344a4ad45d96` (git15 FIX row `t_261212021054a428f4` fleet-main landing named in the brief; resolves in-clone at 2026-12-12T04:14:26Z) | 2026-12-12 | tool (within 60 d) |

9 dated sources; tool sources S1-S9 are within 60 days of 2026-12-12. Hub
note seconds (claim/SEEN/READY/FIX, brief-mirror) are absent (NIC/n/p) wherever
graded above; nothing hub-side was re-measured in this clone, and no number
above rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window) are brief-supplied;
  only filing/commit/parent clocks were re-measured in this clone. If a hub
  export contradicts a brief instant, the wave table and every D lag using it
  must be re-issued, not patched silently.
- The filed->commit leg (1743 s) mixes claim, work, possible retries and drain
  wait, and is dominated by filing batch; no work-time or first-try claim is
  made from it. READY->LANDED and any mirror lag stay NIC/bounded until a note
  export supplies those seconds (lesson 1).
- Single wave, n=16 allocated order tests but n=1 penultimate row: the
  order/lag readings rest on n=16 (D), the chain grading on this row alone
  (n=1); re-check on the next drain window before treating either as settled.
- The other 9 hub seconds of the 25-row window are n/p in this allocation; if
  one were in fact flipped after git36 on the hub clock, reading 1's
  disclaimer is the only protection — the git-clock position (24th of 25, G)
  would still stand.

## FILES

studies/git36-wave31-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave31-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git36-wave31-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_261212041850a7dfd2`; tip sha on the row note (supervisor pushes).
One new file: `studies/git36-wave31-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
