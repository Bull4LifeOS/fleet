# Wave31 landing audit: git42's wave28 row `e706201a062f` — 2026-12-12

Slug: `git42-wave31-landing-1212` · Date: 2026-12-12 · Seat: git42 · This row: `t_261212041856c03ab1`
Subject row: `t_261212031635f6e19f` (`SL-GOAL study git42-wave28-landing-1212 [fill15]`,
brief-stated done 2026-12-12T04:13:03Z, in the 25-flip wave brief-stated
2026-12-12T04:12:13Z-04:13:10Z)

FILES: studies/git42-wave31-landing-1212.md (new, this study only)

- Stand-down check (Done-when 0), this run 2026-12-12: `studies/git42-wave31-landing-1212.md`
  is absent in this worktree, `ls studies/ | grep wave31` is empty, and no other
  row landed this file first. This seat does not stand down.
- Brief CHECK red first, this run 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git42-wave31-landing-1212.md` -> exit 2 (no such file) before the write below.
- Freezes: brief freeze = leader probe 2026-12-12T04:18:25Z (OPEN=0 for this seat,
  brief tier B, 322 s after the subject hub second); clone HEAD freeze =
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` at 2026-12-12T04:53:05Z (git, tier G).
  Every count below is true only at its stated freeze; brief context at the probe
  (36 READY rows still awaiting verdicts, 7 HELP-blocked with git21/git41 blocked
  rows separate from their landed ones, git15 WORKFLOW-PATCH context) is tier B at
  2026-12-12T04:18:25Z and is not re-measured here — and, for the git15/sha pairing,
  it does not survive the in-clone check below (evidence row 10).
- Provenance key: **B** = brief-supplied hub clock (no live board read is claimed);
  **G** = measured in this clone this run (`git show` / `git log` / row-id decode);
  **D** = stdlib arithmetic on the labelled inputs, recomputed this run;
  **NIC** = not in this clone (no board DB/export lives in-tree). Missing clocks
  are written n/p (not published), never borrowed from a sibling row.

## STUDY note (5 parts, FIRST-GO, before the first edit)

- **ASKS:** Audit git42's just-landed row `t_261212031635f6e19f` (brief-stated done
  2026-12-12T04:13:03Z, one of the 25 flips brief-stated
  2026-12-12T04:12:13Z-04:13:10Z that zeroed this seat): reconstruct its note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), measure READY->LANDED
  latency and first-try vs FIX-rounds, check brief-404/mirror lag, and verify the
  lander squash sha in-clone instead of assuming equivalence. Deliverable: this one
  file — evidence table with timestamps + LANDED sha, >=5 dated sources, ranked
  conclusion (first = do first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject file itself,
  `studies/git42-wave28-landing-1212.md` (commit `e706201a062f`, 2026-12-12), already
  fixed this seat's PASS-ID/PARTIAL-NOTE tiers, three-clock warning and embedded
  STUDY-note shape while auditing the *previous* row's landing; this study replays
  only the subject row's git identity and its wave31 position, and re-tests
  order/lag at n=16 allocated of the 25-flip wave. No new tool.
- **DATA:** Replay measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (2026-12-12T04:53:05Z). Subject
  landed commit `e706201a062f4b514eb86a59eec74c2729d7a255`: resolves, ancestor
  of HEAD, subject names git42 + `t_261212031635f6e19f`, 1 file
  (`studies/git42-wave28-landing-1212.md`, 318 insertions), parent
  `fc4cd6ff7f6b` (git19 commit, 2026-12-12T04:10:03Z, allocated position 12);
  git stamp `2026-12-11T23:10:04-05:00` converts to 2026-12-12T04:10:04Z (G);
  `git log --all --grep=t_261212031635f6e19f` = exactly one commit (G).
  All 16 allocated rows resolve the same way (G); hub LANDED seconds, the wave
  window, the probe and the 36-READY context are brief-stated (B): no board
  note ledger lives in this clone, so claim/SEEN/mirror/READY/FIX seconds stay
  NIC/n/p — never upgraded. One brief context pairing fails in-clone and is
  flagged, not smoothed over: the brief's git15/FIX-row claim names fleet main
  `3adb381`, but `--grep` for the FIX row resolves to `405c3d3cb493`
  (2026-12-12T03:33:12Z) and `3adb38101f92` (2026-12-12T04:14:26Z) names a
  different row (evidence row 10, G). `tools/test_study_door.py` is absent in
  this checkout (`tools/` holds only `study_freshness_check.py`), so this note
  ships inside the deliverable, per the precedent in the subject file itself
  (`studies/git42-wave28-landing-1212.md:54-57`).
- **PLAN:** (1) stand-down check + brief CHECK red (above); (2) replay the
  subject commit in git (resolve, ancestor, subject, files, parent, committer
  UTC converted from -05:00, `--all --grep` count, surviving-ref check);
  (3) replay all 16 allocated rows the same way and join their brief hub seconds
  (B) as lags (D); (4) stage table filed -> commit -> hub, with READY left n/p
  and READY->LANDED bounded, not invented; (5) wave-order test git vs hub (n=16,
  with the 25-flip subset disclaimer); (6) FIX/first-try, mirror-lag and
  brief-context pairing checks against the brief (no FIX leg named for this
  row; git21/git41 blocked rows are separate rows, not legs of their landed
  ones); (7) ranked conclusion, sources, CHECK + freshness + full suite.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave31-landing-1212.md`
  carries >=5 dated lines (measured count on the READY note); subject note chain
  tabulated with a tier per timestamp and LANDED sha `e706201a062f`;
  >=5 dated sources; ranked conclusion; `git status` shows only this studies
  file added by this row (the pre-existing harness `opencode.json` edit
  predates this row and is not part of this commit); full suite green with the
  count on the READY note.

## Question

Where did git42's row sit in the 25-flip wave on both clocks, what did the
lander have to see before the brief-stated hub flip at 2026-12-12T04:13:03Z,
and what cannot be read from this clone at all? Three sub-questions decide it:
(a) does a git commit naming git42 + `t_261212031635f6e19f` exist, land exactly
the subject file, and sit where in the allocated commit order? (b) does its
committer time, converted to UTC, sit coherently before the hub LANDED second,
and does git order track hub order for the allocated rows? (c) can
claim/SEEN/mirror/READY seconds, READY->LANDED latency, a FIX/first-try verdict,
or the brief's git15 context pairing be read from this clone — and if not, what
bounds and corrections are honest?

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git42-wave28-landing-1212.md` (this seat, commit `e706201a062f`, 2026-12-12) | The subject file itself: audits the previous row `t_261212022440f2a8fe` landing 10th of 15 allocated in the 2026-12-12T03:13:17Z wave; embedded STUDY note lines 27-75, PASS-ID/PARTIAL-NOTE tiers, -05:00 trap at its lines 226-230 | It audits its own subject row's landing, not its own landing at 2026-12-12T04:13:03Z (tier B) |
| `studies/git42-firstflip-1212.md` (this seat, commit `624ce39a8e57`, 2026-12-12) | The row before that: PASS-ID/PARTIAL-NOTE tiers and two-clock warning this seat already applies | Subject-history only; cited, not re-audited |
| `studies/git42-wave18proof-landing-1212.md` (this seat, commit `fc96b6a1cf25`, 2026-12-12) | The row before that: same tiers and warning, second independent drain | Subject-history only; cited, not re-audited |
| `superleader/land_gate.py` (last commit 2026-12-09, lines 110-159) | The lander's proof set: newest READY, no FIX after it, SEEN before it, READY sha prefix | Grades the required proof shape; occurrences on the hub stay NIC in this clone |

## Evidence table — subject row note chain, graded per leg

Tiers: G = measured in git/code this run (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = derived.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261212031635f6e19f` (row-id decode `261212031635`) | 2026-12-12T03:16:35Z | G (decode; house decode validated in `studies/git42-wave28-landing-1212.md:105`) | Filing clock of the subject row | Claim time or claimant |
| 2 | Claim / SEEN note | second n/p | NIC (rule form: G, `superleader/land_gate.py:50,79,145-147`) | Nothing alone — a required input shape, not evidence it occurred | That a checker/leader saw the work, or when |
| 3 | Embedded STUDY note in the landed file | present, lines 27-75 of `studies/git42-wave28-landing-1212.md`; its `## READY` (lines 314-318) names branch `burst/t_261212031635f6e19f`, tip sha deferred to the row note | G (content) / NIC (posting second, tip sha) | The landed attempt carried a 5-part FIRST-GO note (ASKS/BEST/DATA/PLAN/DONE-10/10) and a READY-form line | When it was posted on the row, or the tip sha it named; `tools/test_study_door.py` is absent in this checkout |
| 4 | READY note (`READY <branch> <sha>`) naming the landed commit | second, branch head and sha as posted n/p | NIC (form: G, `superleader/land_gate.py:43-47,62-67,132-143`) | Nothing alone in clone | Its own occurrence/second; only row 6 corroborates that a landable sha existed |
| 5 | Brief-404 / mirror lag | no mirror or 404 occurrence for this row anywhere in this clone (row-id grep hits only the subject file; subject file contains no mirror/404 leg) | NIC/n/p | Nothing measurable — the leg cannot be graded from clone evidence | That mirror lag was zero; absence of a complaint in-tree is not a lag measurement |
| 6 | Pre-land seat branch sha | no ref named `*031635f6e19f*` survives in local refs this run | NIC | Squash equivalence cannot be diffed against a seat branch — none survives in refs | Byte-equivalence with the seat's original commit (see row 7 for the one-copy proof instead) |
| 7 | Landed commit `e706201a062f4b514eb86a59eec74c2729d7a255`, subject names git42 + row, 1 file (`studies/git42-wave28-landing-1212.md`, 318 insertions), parent `fc4cd6ff7f6b4c3053ca9f6b534cffcaa86acb57` (git19 commit, 2026-12-12T04:10:03Z) | committer 2026-12-12T04:10:04Z (`2026-12-11T23:10:04-05:00` converted) | G | Identity PASS-ID: exactly one `--all --grep` hit for the row, ancestor of HEAD `f4ea304727ec`, single allocated file | Any hub note text — git carries no notes |
| 8 | Hub LANDED flip for the subject row | 2026-12-12T04:13:03Z | B (brief) | Position in the allocated wave (table below); commit->hub apparent lag 179 s (derived D on G+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 9 | No FIX after READY (K05); first-try vs FIX-rounds | no FIX second in clone; brief names no FIX leg for this row, and its git21/git41 HELP-blocked context is explicitly about *separate* blocked rows, not legs of their landed rows | NIC / B negative | A hold condition with no evidence of firing at the 2026-12-12T04:53:05Z freeze; seat-blocked and row-landed are different axes | A first-try PASS: "none stated" is a tier-B negative, never printed as PASS (predecessor rule, 2026-12-12) |
| 10 | Brief context pairing (git15 WORKFLOW-PATCH / FIX row / main sha) | brief claims a WORKFLOW-PATCH proof at 2026-12-12T04:01:19Z and `t_261212021054a428f4` DONE at fleet main `3adb381`; in-clone: zero commits in 2026-12-12T04:00Z-04:05Z, `--grep=t_261212021054a428f4` resolves to `405c3d3cb493` at 2026-12-12T03:33:12Z (subject names the FIX row), and `3adb38101f92` at 2026-12-12T04:14:26Z names a different row (`t_261210102432740d25`, hygiene sweep whose body mentions a WORKFLOW-PATCH note on *its* row) | G contradicts the pairing; B instant NIC | The brief's topic-level pairing (same workflow topic) does not survive row-id pairing — identity by row id, never by topic or clock proximity | What the 04:01:19Z hub instant was (a note? a proof post?) — no git object carries it, so it stays NIC |
| 11 | Leader OPEN=0 probe for git42; this row filed | probe 2026-12-12T04:18:25Z, 322 s after row 8; this row `t_261212041856c03ab1` decodes to filed 2026-12-12T04:18:56Z, 31 s after the probe | B (probe) / G (decode) | Seat zeroed by the wave, hence this fill16 study exists 31 s after the freeze it cites | Anything about this row's own claim/READY seconds |

Read strictly: row 7 is PASS-ID for the subject. Rows 2, 4, 9 are the lander's
gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this clone.
Row 8 is the only landing-second evidence and it is tier B. Row 10 is the one
place this wave where a brief context claim could be tested in-clone — and the
pairing fails while the underlying commits exist under their own row ids.
Any sentence of the form "READY was posted at HH:MM:SS" for this row would
invent a timestamp; this study does not write one.

## Stage table — subject row, computed this run (D)

| Stage | From -> to | Duration | Note |
|---|---|---|---|
| Filed -> lander commit | 2026-12-12T03:16:35Z -> 04:10:04Z | 3209 s | G clocks; contains claim, work, READY and lander squash — unsplittable in clone |
| Lander commit -> hub LANDED | 04:10:04Z -> 04:13:03Z | 179 s | G-B derived; a sweep-mark lag, not a READY->LANDED latency |
| Filed -> hub LANDED (total) | 03:16:35Z -> 04:13:03Z | 3388 s | 179 s is ~5.3% of the total |
| READY -> hub LANDED | READY at n/p -> 04:13:03Z | >179 s and <=3388 s (bounds only) | READY must precede the lander commit (`land_gate.py:110-159` gate shape) and follow filing; no point estimate is claimable |
| Hub LANDED -> leader probe | 04:13:03Z -> 04:18:25Z | 322 s | B clocks |
| Probe -> this row filed | 04:18:25Z -> 04:18:56Z | 31 s | B+G; the study row was minted inside the minute after its own freeze |

## Wave-order test — does position track on both clocks? (D, n=16 allocated)

Replayed 2026-12-12 at HEAD `f4ea304727ec`: every allocated row below resolves
to exactly one `--all --grep` commit, an ancestor of HEAD, naming its seat +
row and landing exactly one studies file (G). Hub LANDED seconds are brief
tier B; lags are derived (D). Rows are listed in hub order.

| Pos | Seat | Row | Landed sha12 (G) | Git commit UTC (G) | Hub LANDED (B) | Lag s (D) | Filed->commit s (D) |
|---|---|---|---|---|---|---|---|
| 1 | git14 | t_26121203234852174b | c791499fb637 | 2026-12-12T04:09:25Z | 2026-12-12T04:12:21Z | 176 | 2737 |
| 2 | git20 | t_2612120316324ccca0 | e846c8247b60 | 2026-12-12T04:09:32Z | 2026-12-12T04:12:30Z | 178 | 3180 |
| 3 | git34 | t_261212034102fb292a | 15d78e21bc66 | 2026-12-12T04:09:34Z | 2026-12-12T04:12:33Z | 179 | 1712 |
| 4 | git48 | t_2612120316440d40dc | 430e4977917c | 2026-12-12T04:09:37Z | 2026-12-12T04:12:37Z | 180 | 3173 |
| 5 | git33 | t_2612120341005446b2 | 72e3292738f0 | 2026-12-12T04:09:39Z | 2026-12-12T04:12:39Z | 180 | 1719 |
| 6 | git37 | t_26121203410792791c | 86de7de745dd | 2026-12-12T04:09:41Z | 2026-12-12T04:12:42Z | 181 | 1714 |
| 7 | git47 | t_26121203164200e071 | ff037d60a4f9 | 2026-12-12T04:09:44Z | 2026-12-12T04:12:49Z | 185 | 3182 |
| 8 | git17 | t_26121203162774fb28 | 00167a07e33a | 2026-12-12T04:09:46Z | 2026-12-12T04:12:51Z | 185 | 3199 |
| 9 | git16 | t_261212031626348346 | 194600737ae4 | 2026-12-12T04:09:57Z | 2026-12-12T04:12:54Z | 177 | 3211 |
| 10 | git21 | t_26121203404310a391 | 78ee31141c00 | 2026-12-12T04:09:59Z | 2026-12-12T04:12:56Z | 177 | 1756 |
| 11 | git41 | t_261212031634ee3ff2 | 214a91acf272 | 2026-12-12T04:10:01Z | 2026-12-12T04:12:58Z | 177 | 3207 |
| 12 | git19 | t_26121203163107c298 | fc4cd6ff7f6b | 2026-12-12T04:10:03Z | 2026-12-12T04:13:01Z | 178 | 3212 |
| 13 | **git42** | t_261212031635f6e19f | **e706201a062f** | **2026-12-12T04:10:04Z** | **2026-12-12T04:13:03Z** | **179** | **3209** |
| 14 | git24 | t_261212034048465dde | 0d00abf41c50 | 2026-12-12T04:10:06Z | 2026-12-12T04:13:05Z | 179 | 1758 |
| 15 | git36 | t_2612120341050eb580 | b7871b562f69 | 2026-12-12T04:10:08Z | 2026-12-12T04:13:08Z | 180 | 1743 |
| 16 | git18 | t_2612120316298fdd4e | ff871c1fc235 | 2026-12-12T04:10:09Z | 2026-12-12T04:13:10Z | 181 | 3220 |

Readings (D, G order vs B order):

1. **Position 13 on both clocks, order agreement 16/16, zero inversions.**
   Git commit order and hub order give the identical seat sequence above
   (0 discordant pairs of 120, D). Git42 `e706201a062f` is 13th of 16
   allocated on both clocks — never a bare "13th of 25", because the brief
   names no hub seconds for the other 9 flips (see reading 4).
2. **Tight lag band; the subject sits on the median.** Allocated lags run
   176-185 s (range 9 s), mean 179.5 s, median 179 s (n=16, D). The subject
   lag 179 s equals the median at position 13; the two 185 s maxima (git47,
   git17, positions 7-8) precede the largest git gap (11 s, git17->git16,
   where the hub gap is only 3 s and the lag steps down 185->177 s). Unlike
   the predecessor wave (201-234 s, range 33 s), this wave's sweep lag is
   compressed enough that a single mean hides little — quote the range
   anyway, because the 185->177 step is real in the data.
3. **A three-cohort filing split dominates filed->commit.** Nine rows filed
   2026-12-12T03:16:26Z-03:16:44Z (filed->commit 3173-3220 s, mean 3199.2 s,
   D), git14 alone filed 2026-12-12T03:23:48Z (2737 s), and six filed
   2026-12-12T03:40:43Z-03:41:07Z (1712-1758 s, mean 1733.7 s). The early-vs-late
   mean gap is 1465.5 s against a filing-mean gap of 1464.2 s: both cohorts
   landed inside the same 44 s allocated git window
   (2026-12-12T04:09:25Z-04:10:09Z), so filed->commit mostly measures drain
   wait since filing, not work time. The subject (3209 s, early cohort) must
   never be ranked against the late cohort on this leg.
4. **Subset vs wave, and interleaving.** Allocated hub span is 49 s
   (04:12:21Z-04:13:10Z) inside the brief's 57 s 25-flip window
   (04:12:13Z-04:13:10Z); the seat that flipped at 04:12:13Z is n/p in this
   allocation. In git, the full 25-commit drain runs 2026-12-12T04:09:16Z-
   04:10:09Z (53 s, G) after a 965 s commit gap from `a6574fd07902`
   (2026-12-12T03:53:11Z, the predecessor study's HEAD freeze), and the 9
   unallocated commits interleave the allocated chain (e.g. git7 at
   04:09:42Z between allocated git37 and git47). The subject's parent is
   git19's allocated commit `fc4cd6ff7f6b` 1 s earlier (G) — adjacent in
   both the allocated and the full-drain order.
5. **Git gaps vs hub gaps mostly track, with one exception.** Git gaps are
   1-7 s except the 11 s git17->git16 pause; hub gaps are 2-9 s. The 11 s
   git pause maps to a 3 s hub gap (lag step in reading 2); the 7 s opening
   git gap (git14->git20) maps to the largest hub gap, 9 s. Position is a
   drain-order fact on both clocks; neither gap shape licenses a speed claim
   for any seat.

## Findings

1. **The subject landing is identity-proven: PASS-ID, PARTIAL-NOTE.**
   Commit `e706201a062f` is the only commit in all refs naming
   `t_261212031635f6e19f`, is an ancestor of HEAD `f4ea304727ec`, lands exactly
   the subject file (318 insertions), and its parent is git19's allocated
   wave commit 1 s earlier (all measured 2026-12-12). Its brief hub flip
   2026-12-12T04:13:03Z is tier B and is paired by row id, never by the 179 s
   clock proximity.
2. **Position 13/16 on both clocks; order agreement is exact at n=16.**
   Git order and hub order agree seat-for-seat with zero inversions (D).
   This re-confirms the predecessor wave's order result on a third drain —
   but only as an allocated-subset claim (readings 1 and 4).
3. **READY->LANDED latency is bounded, not measured.** Claim/SEEN/mirror/
   READY seconds are NIC (no board ledger in clone); the defensible statement
   is READY->hub in (179 s, 3388 s] by the gate shape (READY precedes the
   lander commit, follows filing). The 179 s figure is commit->hub sweep lag —
   quoting it as READY->LANDED would manufacture a latency this clone cannot
   support, exactly the error both predecessor studies refused.
4. **First-try is not proven, and a blocked *seat* is not a FIX round on the
   landed *row*.** The brief names no FIX leg for git42 and explicitly keeps
   git21's and git41's HELP-blocked rows separate from their landed rows;
   git41's filed->commit here (3207 s) sits inside the early-cohort range, so
   even the cohort leg cannot separate recovery from single-attempt rows in a
   batch drain. The honest verdict is "no FIX round evidenced at the
   2026-12-12T04:53:05Z freeze" — position, first-try and seat-block state
   stay separate axes.
5. **Filed->commit comparisons across filing cohorts are invalid in a drain.**
   The 9-row early cohort (mean 3199.2 s), git14 alone (2737 s) and the 6-row
   late cohort (mean 1733.7 s) landed in the same 44 s git window; the
   early-vs-late difference (1465.5 s) is the filing gap (1464.2 s), not
   effort. Any per-seat speed ranking from filed->commit in this wave would
   rank filing order, not work.
6. **The brief's git15 context pairing fails the row-id test (new this wave).**
   The brief pairs a 2026-12-12T04:01:19Z WORKFLOW-PATCH proof and FIX-row
   completion with fleet main `3adb381`; in-clone, no commit exists in
   04:00Z-04:05Z, the FIX row resolves by `--grep` to `405c3d3cb493`
   (2026-12-12T03:33:12Z, subject names the FIX row), and `3adb38101f92`
   (2026-12-12T04:14:26Z) is a hygiene commit naming row `t_261210102432740d25`.
   The topic matches (both are workflow-file rows); the identity does not.
   The 16 allocated done seconds in the same brief *do* survive the order
   test (16/16, reading 1) — so the correction is surgical: re-pair context
   claims by row id, do not discard the brief wholesale.
7. **The -05:00 offset trap repeats.** The subject stamp reads
   2026-12-11T23:10:04-05:00 local but converts to 2026-12-12T04:10:04Z UTC —
   the same trap flagged in the subject file (`studies/git42-wave28-landing-1212.md:226-230`).
   Convert before any date join, or the commit appears to predate its own
   filing by hours and its own wave by a day.

## Ranked conclusion (first = do first)

1. **Export the gate legs with the wave readout.** One line per row — filed
   (row id), claim/SEEN second, READY second + branch/sha, mirror/brief-404
   state, any FIX exit kind, lander-commit sha/time, hub LANDED second, plus
   allocation membership — captured at flip time, row-id keyed. This wave
   re-proves the cost at n=16: for the subject row on 2026-12-12 every note
   leg is NIC forever from clone evidence, READY->LANDED is only bounded
   (179 s, 3388 s], mirror lag is n/p (evidence row 5), and subset-vs-wave
   position cannot be computed for the other 9 flips.
2. **Pair every brief context claim by row id in-clone before citing it.**
   Recipe: `git log --all --grep=<row>` (exactly one hit, subject names the
   row) before attaching a sha or an instant to a named row. This wave's
   git15 pairing (finding 6) attached `3adb381` to the FIX row by topic
   proximity; the row-id test re-pairs it to `405c3d3cb493` and leaves the
   04:01:19Z instant NIC. Topic match is not identity.
3. **Cohort-normalize filed->commit before any seat comparison.** In a batch
   drain, filed->commit = filing-gap + drain wait (here: cohorts at means
   3199.2 s / 2737 s / 1733.7 s landing in one 44 s git window). Either
   normalize by filing cohort or drop the leg; raw filed->commit ranks
   filing order.
4. **Verify landed shas in-clone before citing them.** Recipe: `git log --all
   --grep=<row>` (exactly one hit), `merge-base --is-ancestor` (yes),
   `git show --stat` (1 file), parent check. It disposed of the squash
   question for the subject row (1 hit, ancestor, 318 insertions, parent =
   git19 wave commit 1 s earlier) with no hub access.
5. **Read position as drain order, never as speed or first-try.** At n=16 the
   hub order equals git order seat-for-seat, the subject lag (179 s) is the
   median of 176-185 s, and the two maxima (185 s) sit at positions 7-8, not
   at the tail. Print both clocks beside any position claim, and keep a
   seat's separate blocked row on its own axis (finding 4).

**Winner: rule 1, executed first** — every other rule in this study is a
workaround for the missing note-leg export; with it, rules 2-5 become
one-line readouts instead of replays. Rule 2 is the new addition this wave
forces: without the export, row-id pairing in-clone is the only honest use of
brief context, and this wave shows a context pairing that fails it.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill16 brief `t_261212041856c03ab1` (git42 allocation: subject done 2026-12-12T04:13:03Z, 25-flip window 04:12:13Z-04:13:10Z, 16 allocated done seconds, probe 04:18:25Z, 36 READY context, git15 context, git21/git41 separate blocked rows) | 2026-12-12 | tool (hub ledger relay, tier B; git15 pairing tested at S8/S9) |
| S2 | Git replay this run at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (16 allocated SHAs resolve/ancestor/subject/file; UTC conversions; order/lag/gap/cohort arithmetic; 25-commit drain window and 965 s pre-gap; subject parent `fc4cd6ff7f6b`) | 2026-12-12 | tool, measured (within 60 d) |
| S3 | Landed subject commit `e706201a062f4b514eb86a59eec74c2729d7a255` (`studies/git42-wave28-landing-1212.md`, 318 insertions, embedded STUDY note lines 27-75, READY form lines 314-318) | 2026-12-12 | tool (within 60 d) |
| S4 | `studies/git42-firstflip-1212.md` (commit `624ce39a8e57`; predecessor tiers, two-clock warning, row-id decode validated at its line 106 per S3) | 2026-12-12 | tool (within 60 d) |
| S5 | `studies/git42-wave18proof-landing-1212.md` (commit `fc96b6a1cf25`; predecessor tiers on the earlier drain) | 2026-12-12 | tool (within 60 d) |
| S6 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159; READY/SEEN/FIX forms lines 43-67; last commit to file `2bc5454`, 2026-12-09) | 2026-12-09 | tool (within 60 d) |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule; absent `tools/test_study_door.py` noted in DATA; last commit to file `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (within 60 d) |
| S8 | `burst/supervisor.py` WORKFLOW-PATCH guard (lines 129, 132-136, 818; FIX row named in-tree) and its landing commit `405c3d3cb493250514b722adb7bdcc75c7a4c0f5` (2026-12-12T03:33:12Z) | 2026-12-12 | tool (within 60 d; used for the finding-6 pairing test) |
| S9 | Commit `3adb38101f925b8d5d70d241877b344a4ad45d96` (hygiene sweep naming row `t_261210102432740d25`, 2026-12-12T04:14:26Z; body mentions a WORKFLOW-PATCH note on its own row) | 2026-12-12 | tool (within 60 d; used for the finding-6 pairing test) |

9 dated sources; tool sources S1-S9 are within 60 days of 2026-12-12. Hub
note seconds (claim/SEEN/mirror/READY/FIX) are absent (NIC/n/p) wherever
graded above; nothing hub-side was re-measured in this clone, and no number
above rests on an invented timestamp.

## Risks

- Hub clocks (LANDED seconds, probe freeze, wave window, READY context) are
  brief-supplied; only filing/commit/parent clocks were re-measured in this
  clone. If a hub export contradicts a brief instant, the wave table and every
  D lag using it must be re-issued, not patched silently.
- The filed->commit leg (3209 s for the subject) mixes claim, work, possible
  retries, filing-cohort wait and drain wait; no work-time or first-try claim
  is made from it. READY->LANDED stays a bound until a note export supplies
  the READY second (lesson 1).
- Single wave, n=16 allocated order tests but n=1 subject chain: the order/lag
  readings rest on n=16 (D), the chain grading on this row alone (n=1);
  re-check on the next drain window before treating either as settled.
- The other 9 flips of the 25-wave (git-proven commits in the
  2026-12-12T04:09:16Z-04:10:09Z drain, including the four before the first
  allocated commit) have no hub seconds in this allocation; if any flipped
  in an order different from git order on the hub clock, only the
  allocated-subset disclaimer (reading 1) protects the claim — the git-clock
  position among allocated rows (13/16, G order) still stands.
- Finding 6 grades the brief's git15 pairing against this clone at the
  2026-12-12T04:53:05Z freeze. If the hub later produces a note/export that
  re-pairs the 04:01:19Z instant to a row id, the finding narrows to "the
  pairing was not clone-verifiable at freeze", not "the instant did not
  happen" — the study asserts only the former.

## FILES

studies/git42-wave31-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave31-landing-1212.md`
  (floor >= 5; measured count recorded with the READY note on the row).
- Freshness: `python3 tools/study_freshness_check.py studies/git42-wave31-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row (pre-existing harness `opencode.json` edit excluded).

## READY

READY: branch `burst/t_261212041856c03ab1`; tip sha on the row note (supervisor pushes).
One new file: `studies/git42-wave31-landing-1212.md`. CHECK output and the full-suite
last line are recorded on the row note with the READY, per Done-when 3.
