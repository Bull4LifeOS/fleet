# Wave-36 landing of git9's wave33 study: `2a2d6991d561` committed 2026-12-12 05:54:36Z, LANDED 2026-12-12 05:57:00Z (brief) — seat git9 audit, with a refuted brief pairing

Study date: 2026-12-12
Seat: git9 · Rows studied: brief-named `t_261212045310f90bc4` (SL-PLAN
round 31) and fill15 row `t_2612120316197bf26f` (SL-GOAL fill15, cycle130);
corrected first-flip row `t_261212044808bd5163` (SL-GOAL fill11, cycle140
replacements, author of `studies/git9-wave33-landing-1212.md`) · Slug:
`git9-wave36-landing-1212` · This row: `t_2612120602032e4c11` (SL-GOAL
fill5b, cycle147 replacements)
Question: common audit for this seat's just-landed rows — note chains
(claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet
lesson (first = do first). Two-row audit including the mirror-lag chain.

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git9-wave36-landing-1212.md`
  is absent in this worktree and no `*wave36*` study exists in `studies/`
  (measured 2026-12-12 07:28:44Z), so no other row landed this file first.
  This seat does not stand down.
- Freezes: brief freeze = leader probe 2026-12-12 06:01:51Z (OPEN=0 for
  git8/git9/git10/git11/git25, pool OPEN=47, B); clone HEAD freeze =
  `406e28280acd` at 2026-12-12 06:53:20Z (G, `2026-12-12T01:53:20-05:00`);
  audit freeze = 2026-12-12 07:28:44Z (G, `date -u` this run). Counts below
  are true only at their stated freeze.
- Provenance key: **B** = brief-supplied hub clock (no live board read is
  claimed); **G** = measured in this clone this run (`git show` / `git log` /
  row-id decode); **D** = stdlib `datetime` arithmetic on the labelled
  inputs, recomputed this run. Missing hub clocks are written n/p
  (not published), never borrowed.
- **Brief pairing refuted in-clone (the headline finding).** The fill5b brief
  pairs row `t_261212045310f90bc4` with LANDED sha `2a2d6991d561` at
  2026-12-12 05:57:00Z (B). In this clone `2a2d6991d561` is the commit whose
  message names row `t_261212044808bd5163` (G, E4 below), and
  `t_261212045310f90bc4`'s only commit is `5cdc6a264657` at 2026-12-12
  05:40:02Z (G, E2). The corrected pairing (sha `2a2d6991d561` <->
  `t_261212044808bd5163`) gives a commit->LANDED offset of 144s, inside the
  five-seat brief band 142-144s (D, E8); the brief pairing would give 1018s
  (D) — seven times the band width's centre. This audit therefore audits
  three rows, kept separate: A = brief-named `t_261212045310f90bc4`,
  B = corrected first-flip row `t_261212044808bd5163`, C = fill15
  `t_2612120316197bf26f`. Merging A and B would audit the wrong landing.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: reconstruct this seat's rows as stage tables (filed -> BURST/mirror
  -> READY -> lander commit -> LANDED), verify each landed sha in-clone
  instead of trusting the brief pairing, read the fill15 row's done_at from
  its row evidence rather than assuming the 2026-12-12 06:01:51Z probe
  flipped it, bound READY->LANDED latency and first-try/FIX status from what
  the clone and brief can actually see, place git9 inside the 05:54Z drain
  window, and end with ranked fleet lessons (first = do first).
- BEST: keep the three clocks apart (row-id filing, git commit, hub LANDED)
  and the three rows apart (A/B/C above); prove pairing with
  `git show` + `--grep` over all refs + `merge-base` + byte-identity at
  HEAD; treat READY instant, seat-branch sha, BURST subtype and A's LANDED
  instant as n/p where the clone cannot see them; use this wave's clean
  feature — five brief flips whose corrected offsets span only 2s — as the
  test that the corrected pairing, not the brief pairing, is the drain.
- DATA: A filed 2026-12-12 04:53:10Z, commit 2026-12-12 05:40:02Z (G);
  B filed 2026-12-12 04:48:08Z, commit 2026-12-12 05:54:36Z, LANDED
  2026-12-12 05:57:00Z (B, sha cross-checked G); C filed 2026-12-12
  03:16:19Z, commit 2026-12-12 04:39:35Z, LANDED 2026-12-12 04:41:45Z (B via
  predecessor study, read from that row's evidence — not the probe);
  probe 2026-12-12 06:01:51Z OPEN=0 per seat, pool OPEN=47 (B, this brief);
  this row filed 2026-12-12 06:02:03Z, 12s after the probe (G decode, D).
  `tools/test_study_door.py` is absent in this checkout (measured 2026-12-12;
  `tools/` holds only `study_freshness_check.py`, last change 2026-12-10), so
  this note ships inside the deliverable, per the precedent in the landed
  files themselves (`studies/git9-wave33-landing-1212.md:60-64`, 2026-12-12).
- PLAN: (1) evidence table with row ids + at-times; (2) verify pairing and
  squash equivalence in-clone; (3) stage tables with READY bounds,
  recomputed; (4) first-try/FIX verdicts per row; (5) drain-window order +
  offset test; (6) ranked lessons; (7) CHECK grep + freshness + full suite.
- DONE-10/10: stand-down clean; >=5 dated sources under Sources; every number
  labelled B, G or D with n stated; brief pairing refuted with both offsets
  shown (144s corrected, 1018s as-paired); C's done_at read as 2026-12-12
  04:41:45Z, never assumed from the probe; READY instants and BURST subtypes
  stay n/p (bounded, never invented); `git status` shows only this one
  studies file (temp `GATES.md` removed and harness `opencode.json` dirt
  restored before commit, as predecessors recorded); READY note carries
  branch/sha + CHECK output.

## Prior work read first (cite, do not duplicate)

- `studies/git9-wave33-landing-1212.md` (2026-12-12) — this seat's fill11
  study of fill15 row C; owns C's stage bounds, its n=11 wave-order test and
  the BURST -> mirror -> READY chain at brief level. Not re-audited here;
  only C's filed/commit/LANDED clocks and its clock-separation method carry
  over. Its `:4-7` author/subject split is what exposes the A/B pairing error:
  the file `2a2d6991d561` landed names its own author row
  `t_261212044808bd5163` on line 6.
- `studies/git9-wave28-landing-1212.md` (2026-12-12) — the landed artifact
  authored by row C; preserves C's READY line (branch
  `burst/t_2612120316197bf26f`, tip sha on the row note) at its `:264`.
- `studies/git9-wave27-landing-1212.md` (2026-12-12) — cited only for the
  seat's audit chain depth (fourth consecutive READY-instant n/p audit
  before this one, predecessor `:103-104`).

## Evidence table

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E1 | Row A `t_261212045310f90bc4` filed | 2026-12-12 04:53:10Z | Row-id decode `261212045310`, the house decode validated in predecessor studies. | G |
| E2 | Row A lander commit `5cdc6a264657b39b8d17c5aaca7ae45720ddd0f5` | 2026-12-12 05:40:02Z | Message "SL-PLAN round 31 (areas C D): plan the next 20 rows (burst agent git9, row t_261212045310f90bc4)"; 1 file, +34 (`docs/next_rows/C-restart-midturn-wait-for-open-turn.md`); git clock `2026-12-12T00:40:02-05:00`. `git log --all --grep=t_261212045310f90bc4` = exactly this one commit. A's hub LANDED instant is n/p in this clone and no separate done_at for A appears in the fill5b brief (its 05:57:00Z is attached to sha `2a2d6991d561`, row B). | G |
| E3 | Row B `t_261212044808bd5163` filed | 2026-12-12 04:48:08Z | Row-id decode `261212044808`. This row is "This row" in the landed wave33 study (`studies/git9-wave33-landing-1212.md:6-7`, 2026-12-12). | G |
| E4 | Row B lander commit `2a2d6991d56150c67ccd4ce434e43d6cbd9d9483` | 2026-12-12 05:54:36Z | Message "SL-GOAL study git9-wave33-landing-1212 [fill11] (burst agent git9, row t_261212044808bd5163)"; 1 file, +314 (`studies/git9-wave33-landing-1212.md`); git clock `2026-12-12T00:54:36-05:00`. `git log --all --grep=t_261212044808bd5163` = exactly this one commit; byte-identical at HEAD `406e28280acd` (empty diff, this run); `merge-base --is-ancestor` = yes for A, B and C commits. | G |
| E5 | Row B LANDED | 2026-12-12 05:57:00Z | Brief (B): "t_261212045310f90bc4 LANDED 2a2d6991d561 05:57:00Z" (2026-12-12). Time and sha agree with E4 in-clone; the row id in that sentence does not (E2/E4). Corrected offset 144s (D). The hub LANDED note itself is not in this clone (`.gitignore:7-8` excludes `.superleader/`). | B/G |
| E6 | Row C fill15 `t_2612120316197bf26f` | filed 2026-12-12 03:16:19Z; commit 2026-12-12 04:39:35Z; LANDED 2026-12-12 04:41:45Z | Commit `04e1ca78de24c9b04c0f02e974739a59f60e8314`, 1 file +266 (G; predecessor `studies/git9-wave33-landing-1212.md:96-99`). Done_at read from that row's evidence is 2026-12-12 04:41:45Z — 4806s (80m06s) *before* the 06:01:51Z probe (D). The fill5b brief's "flipped by probe (read done_at)" therefore cannot mean a new flip at the probe for C; its done_at was already read and published two waves earlier. | G/B/D |
| E7 | Note chains for A, B, C (claim/SEEN/mirror -> READY -> LANDED) | n/p in this clone | No hub export exists in-tree (`.superleader/` gitignored, `.gitignore:7-8`, 2026-12-12), so no claim/SEEN/mirror/READY instant for any of the three rows is visible here. Mechanism (S4): a not-readable brief posts BURST and waits (`burst/supervisor.py:429-431`, 2026-12-12); SEEN + READY are posted only after the branch is pushed and pytest exits 0 (`:490-491`); every other exit posts a BURST note (`:468,480,493`). For C the predecessor brief relayed the stage names BURST -> mirror -> READY -> LANDED with no instants and no BURST subtype (`studies/git9-wave33-landing-1212.md:97`, 2026-12-12) — the mirror-lag chain. For A and B the fill5b brief names no BURST/mirror stage at all. C's own READY line survives in its landed file (`studies/git9-wave28-landing-1212.md:264`, 2026-12-12). | G/B |
| E8 | Drain window 2026-12-12 05:54Z (git) / 05:56Z-05:57Z (hub, brief subset) | git 2026-12-12 05:54:17Z-05:54:36Z; hub flips 2026-12-12 05:56:39Z-05:57:00Z | Git (G, this run): 10 commits in one continuous slice, span 19s, gaps 2,2,2,2,2,2,3,2,2s (mean 1.9s), order git25 -> git11 -> git1 -> git10 -> git4 -> git5 -> git2 -> git7 -> git8 -> git9; prior commit `7b37e40` at 2026-12-12 05:52:54Z, gap 83s before the slice. Hub (B, fill5b brief): git25 05:56:39Z (`1894a2f85a0e`), git11 05:56:42Z (`cc3b447d150c`), git10 05:56:46Z (`f82917c6575a`), git8 05:56:58Z (`247dec465037`), git9 05:57:00Z (`2a2d6991d561`). Corrected offsets (D): 142, 143, 143, 144, 144s (n=5, median 143s, mean 143.2s, band 2s). The other five slice seats' hub flips are n/p in this brief. | G/B/D |
| E9 | Probe + other open rows at brief freeze | 2026-12-12 06:01:51Z | Brief (B): full-pool probe OPEN=0 for each of git8/git9/git10/git11/git25, pool OPEN=47; ~35 READY rows await verdicts at the cycle147 census (cited at this freeze, not re-measured); fill16b rows claimed-stuck BURST brief-404 (mirror lag) — this row's brief is readable, so that state is not applied to git9 and nothing here touches those rows; git15 row todo re-offered, FIX closed (main `3adb381` quoted by the brief), orchestrator resume pending engine — evidence only. This row `t_2612120602032e4c11` filed 2026-12-12 06:02:03Z (G decode), 12s after the probe (D) — a replacement row created after the zeroing, as the brief intends. | B/G/D |
| E10 | READY instants, BURST subtypes, FIX notes for A/B/C | n/p | No READY instant, BURST note text/subtype or FIX note for any of the three rows exists in this clone (repo grep hits are landed files citing the rows, not hub notes). True first-try therefore cannot be asserted for any row from the clone; only bounds are possible (stage tables). This is the fifth consecutive git9 audit in the seat chain (`studies/git9-wave33-landing-1212.md:103-104` counted four) in which the READY instant is n/p in-clone. | — |

## Stage tables — computed this run (D, stdlib `datetime`)

Row B (corrected first flip, `t_261212044808bd5163`):

| Stage | From -> to | Duration | Share of filed->LANDED |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12 04:48:08Z -> 05:54:36Z | 3988s | 96.5% |
| Lander commit -> hub LANDED | 05:54:36Z -> 05:57:00Z | 144s | 3.5% |
| Filed -> LANDED (total) | 04:48:08Z -> 05:57:00Z | 4132s | 100% |
| READY -> LANDED (bounds only) | READY precedes the lander commit (S4) and follows filing | 144s < latency < 4132s | — |

Row C (fill15, `t_2612120316197bf26f`; legs recomputed, agreeing with the
predecessor at `studies/git9-wave33-landing-1212.md:110-114`):

| Stage | From -> to | Duration | Share of filed->LANDED |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12 03:16:19Z -> 04:39:35Z | 4996s | 97.5% |
| Lander commit -> hub LANDED | 04:39:35Z -> 04:41:45Z | 130s | 2.5% |
| Filed -> LANDED (total) | 03:16:19Z -> 04:41:45Z | 5126s | 100% |
| READY -> LANDED (bounds only) | READY precedes the lander commit (S4) and follows filing | 130s < latency < 5126s | — |

Row A (brief-named, `t_261212045310f90bc4`): filed 2026-12-12 04:53:10Z ->
commit 2026-12-12 05:40:02Z = 2812s (G/D); LANDED instant n/p (E2), so
filed->LANDED > 2812s and no commit->LANDED offset exists to compute. Under
the brief's refuted pairing the offset would be 1018s (05:40:02Z ->
05:57:00Z, D) — still computed here so the error's size is on record, then
discarded.

The filed->commit legs are clock time, not measured work time: they contain
each seat run, any BURST/mirror recovery wait (named for C, E7), door
cooling, and the wait for the drain window (83s quiet before the 05:54Z
slice, G). They cannot be split further from this clone.

## First-try or FIX-rounds — what the clone and brief prove and what they do not

- **Proven (G):** exactly one landed commit exists for each of A, B and C
  (`--grep` on commit messages over all refs, E2/E4/E6), each adding exactly
  one file, and none of the three landed files contains a FIX round — B's
  file is a clean study with a READY section
  (`studies/git9-wave33-landing-1212.md:310-314`, 2026-12-12), C's READY line
  is a clean branch/tip-sha line (E7), A's file is a one-file plan doc (E2).
  Each successful attempt passed the full gate, because the supervisor posts
  READY only on pushed + green pytest (S4).
- **Proven (B, brief level):** C was not a pristine first try — its chain is
  named BURST -> mirror -> READY -> LANDED (E7), a recovered landing. No FIX
  is named for A, B or C in either brief, so kit rule K05 (new READY after a
  FIX) has no evidenced FIX to answer for any of the three; the only
  evidenced recovery in this audit is C's BURST/mirror round.
- **Not proven:** BURST subtypes and instants, mirror/READY instants, and
  therefore true first-try status for A and B, and FIX status for all three.
  Absence of a second commit proves at most one *landing*, not one *attempt*
  (C positively had an earlier BURST attempt, E7).
- **Refuted:** (i) "READY->LANDED = commit->LANDED" for B (144s) or C (130s)
  — READY precedes the lander squash commit, so both numbers are lower
  bounds, and the tight 142-144s band (E8) does not promote the proxy.
  (ii) The brief's A<->`2a2d6991d561` pairing (E5): refuted by both commit
  messages and by the offset band. (iii) "C flipped at the 06:01:51Z probe":
  refuted by C's own done_at, 4806s before the probe (E6).

## Drain-window test — does hub order track git order? (D, n=5 brief flips of a 10-commit git slice)

For the five seats the brief names, hub flip order (git25 -> git11 -> git10
-> git8 -> git9) equals their git-commit order in the 05:54:17Z-05:54:36Z
slice (E8) seat for seat, zero inversions. Git9 is last of the five on both
clocks — in the full 10-commit slice it is also last (10 of 10). Corrected
offsets span 142-144s (band 2s, n=5): the drain signature seen in waves 28,
30 and 33 (predecessor studies), here tighter still. Readings:

1. **Position is drain order, not seat speed.** Git9 last here; git9 was
   last (11 of 11) in wave33 and 6 of 15 in wave28 (predecessor). The seat
   that is last changes per wave; order-equals-commit-order does not.
2. **The band is the pairing test.** Corrected offsets 142-144s versus the
   brief pairing's 1018s for git9: a single wrong row id manufactures a
   7x outlier that looks like a slow seat. Any per-seat latency table built
   from brief pairings without an in-clone sha check will blame the wrong
   seat — here it would have blamed git9 for A's 2812s filed->commit leg
   plus a phantom wait.
3. **Subset honesty.** Only 5 of the 10 slice flips are named in this brief;
   the other five hub instants are n/p here, so the full-slice hub test
   (n=10) remains unrun. The n=5 result is stated as n=5.

## Other open rows at freeze (brief-supplied, B — E9)

Cited here so this audit's freeze is complete, not re-analysed: ~35 READY
rows await verdicts at the cycle147 census; the fill16b rows claimed-stuck
on BURST brief-404 (mirror lag) are not touched — this row's brief is
readable, so per the brief it waits for BRIEF-MIRROR/a leader slice rather
than rebuilding anything; git15's row (todo re-offered, FIX closed with main
`3adb381` quoted, orchestrator resume pending engine) is evidence only. For
git9 the operative freeze fact is OPEN=0 at 2026-12-12 06:01:51Z with this
replacement row filed 12s later (E9).

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's fill5b brief (git9 allocation + leader probe OPEN=0, pool OPEN=47, 2026-12-12 06:01:51Z; five flips 05:56:39Z-05:57:00Z; cycle147 census ~35 READY) | 2026-12-12 | E5/E8/E9 hub clocks, allocation, other open rows |
| S2 | Lander commits in this clone: `2a2d6991d561` (row B, 2026-12-12 05:54:36Z), `5cdc6a264657` (row A, 2026-12-12 05:40:02Z), `04e1ca78de24` (row C, 2026-12-12 04:39:35Z) via `git show` / `git log --grep` / `merge-base` / byte-identity this run | 2026-12-12 | E2/E4/E6 commit facts, pairing refutation, squash equivalence |
| S3 | `studies/git9-wave33-landing-1212.md` (landed 2026-12-12 05:54:36Z, commit `2a2d6991d561`, +314 lines) | 2026-12-12 | C's clocks and BURST->mirror chain (E6/E7), author/subject split exposing the pairing error, predecessor n/p method |
| S4 | `burst/supervisor.py:429-431,468,480,489-493` (BURST exits incl. not-readable brief; SEEN/READY only on pushed + green pytest); last commit to the file 2026-12-12 03:33:12Z | 2026-12-12 | E7/E10 mechanism, READY->LANDED bounds |
| S5 | `studies/git9-wave28-landing-1212.md` (landed 2026-12-12 04:39:35Z, commit `04e1ca78de24`) | 2026-12-12 | C's preserved READY line at `:264` (E7) |
| S6 | 05:54Z cohort slice `1894a2f85a0e..2a2d6991d561` measured via `git log` this run (10 commits, continuous, 83s pre-slice quiet, git25 first to git9 last) | 2026-12-12 | E8 git span/order/gaps, corrected offset band |
| S7 | `studies/git9-wave27-landing-1212.md` (landed 2026-12-12 03:10:15Z, commit `527657c`) | 2026-12-12 | Audit-chain depth count behind E10's fifth-consecutive n/p |
| S8 | `tools/study_freshness_check.py` (60d / 2y staleness rule; last change 2026-12-10) + absence of `tools/test_study_door.py` in `tools/` measured this run | 2026-12-10 | FIRST-GO note placement, dated-source thresholds for this file |

Dated sources inside thresholds: S1-S8 = 8 (latest-change dates 2026-12-12 /
2026-12-10, inside 60 days of the 2026-12-12 study date per
`tools/study_freshness_check.py:2-9`, 2026-12-10; same-zone subtractions
above are proven math, any age, and are not counted as sources).

## Ranked lessons (first = do first)

1. **Verify every brief row-id<->sha pairing in-clone before auditing it —
   this wave's brief pairing for git9 is wrong and auditable as refuted.**
   The fill5b allocation attaches sha `2a2d6991d561` (2026-12-12 05:57:00Z)
   to row `t_261212045310f90bc4`; both commit messages refute it (E2/E4) and
   the corrected pairing lands inside the 142-144s drain band while the
   brief pairing sits at 1018s (E8). The recipe is three commands already
   in every predecessor: `git show <sha>` (message names its row),
   `git log --all --grep=<row>` (exactly one hit), and the offset band
   check. Any wave-brief generator must emit the sha from the commit
   message, not from a neighbouring row — an off-by-one here does not just
   mislabel a table, it audits the wrong landing and invents a slow seat.
2. **Export the READY instant (and BURST/mirror attempt instants) with every
   wave readout — fifth consecutive git9 audit with the same hole.**
   A, B and C all bound READY->LANDED only (144s < latency < 4132s for B;
   130s < latency < 5126s for C; n/p for A, E10/stage tables) because the
   hub notes the supervisor already composes
   (`burst/supervisor.py:429-431,468,480,489-493`, 2026-12-12) never reach
   the clone. One line per row — filed, BURST/mirror instants + subtype,
   READY instant, lander-commit time, LANDED time — closes it with no new
   instrumentation. Raised as lesson 1 in wave28 and wave33 (S3/S5);
   still unbuilt in-tree.
3. **Read a second row's done_at from its row evidence, never from the probe
   that noticed it closed.** C's done_at is 2026-12-12 04:41:45Z (E6), read
   from its own landing evidence two waves earlier; the 06:01:51Z probe
   merely found OPEN=0. Treating "flipped by probe" as a flip *at* the probe
   would misdate C by 4806s and fabricate a second 06:01 flip that never
   happened. Probe time is a freeze, not a done_at.
4. **Print git-clock and hub-clock times in separate columns, with the
   pairing check of lesson 1 applied before any offset is quoted.**
   This wave: git slice 19s (05:54:17Z-05:54:36Z, G), brief hub subset 21s
   (05:56:39Z-05:57:00Z, B), corrected offsets 142-144s (n=5, D). Merging
   the clocks — or trusting the brief's row id — manufactures the 1018s
   phantom. The four un-named slice flips stay n/p rather than being
   interpolated into a full n=10 table.
5. **Filter content searches by landing window; message `--grep` stays 1
   per row only until audits cite it.** Message `--grep` returns exactly 1
   hit for each of A, B and C this run (G), but content grep for C already
   returns 13 hits across `studies/git9-wave28-landing-1212.md` (3) and
   `studies/git9-wave33-landing-1212.md` (10, both 2026-12-12) — and this
   file adds more. Any counting script must select the hit inside the
   wave's git window (B: 2026-12-12 05:54:36Z; C: 2026-12-12 04:39:35Z),
   then confirm `merge-base` + `git show --stat` (1 file) + byte-identity,
   or every audit commit will be miscounted as a second landing.

## First executable step

On the next wave brief this seat observes: run the lesson-1 pairing check
(`git show` + `--grep` + offset band) on every allocation line before
quoting it, then write one readout line per row — filed, BURST/mirror
instants + subtype, READY instant, lander-commit time, LANDED time — and
apply lesson 3 (done_at from the row, probe as freeze only). Check: the
readout reproduces this file's tables from hub notes + `git log` alone
(B: 4132s = 3988s + 144s; C: 5126s = 4996s + 130s; A: filed->commit 2812s,
LANDED n/p; subset order match n=5; offsets 142-144s).

## Risks

- Hub clocks (LANDED instants/order, probe freeze, other-open-rows lists)
  are brief-supplied (B); only filed/commit/cohort clocks were re-measured
  in this clone. The pairing refutation rests on git commit messages (G),
  which are in-clone facts, but the hub LANDED *note* for sha `2a2d6991d561`
  itself is n/p here — if a hub export showed the note attached to row A,
  E5 and the stage tables must be re-issued, not patched silently.
- A's LANDED instant is n/p entirely: no offset, share or first-try verdict
  is claimed for A beyond filed->commit 2812s and single-commit landing.
  Its flip may sit anywhere after 2026-12-12 05:40:02Z.
- The filed->commit legs (3988s B, 4996s C, 2812s A) mix seat runs, any
  BURST/mirror recovery wait (named only for C), possible door cooling and
  drain-window waits; no work-time claim is made from them.
- Subset test: hub-order agreement is n=5 of a 10-commit git slice; the
  five un-named hub instants could in principle invert (they would have to
  move git9's last-place git position only if their flips interleaved —
  git9 would still be last on the git clock). Re-check on the next readout
  that names all ten.

## FILES

studies/git9-wave36-landing-1212.md (new — this row's only changed file)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git9-wave36-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git9-wave36-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file.

## READY

READY: branch `burst/t_2612120602032e4c11`; tip sha on the row note (supervisor pushes).
One new file: `studies/git9-wave36-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
