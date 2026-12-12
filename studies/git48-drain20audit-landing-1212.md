# git48 drain20-audit landing: what proof an audit-rest landing must carry

Slug: `git48-drain20audit-landing-1212` · Date: 2026-12-12 · Seat: git48 · Row: t_261212013335926c3e

FILES: studies/git48-drain20audit-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** The burst_lander flipped 25 git rows on 2026-12-12 (wave
  2026-12-12T01:26:49Z-01:27:42Z, brief-stated). git48's allocated row
  `t_261212004558c9c3ac` (drain20-audit-rest) landed at
  2026-12-12T01:27:27Z (brief-stated). This study audits that landing:
  one evidence table for the row's note chain with timestamps, >=5 dated
  sources, ranked conclusion (first = do first), freeze times stated,
  no invented numbers. Nothing else changes.
- **BEST:** Extend, do not rebuild. The landed row itself,
  `studies/drain20-audit-rest-1210.md` (seat git48, row
  `t_261212004558c9c3ac`, landed commit `771202bbb101`), already set the
  audit-rest tiers (PASS-ID / PARTIAL-NOTE) and its own CHECK. The coded
  land gate, `superleader/land_gate.py` `decide()` (in tree at HEAD
  `73d19559f212` on 2026-12-12), already defines note-order proof.
  Add only a fresh git replay of the 17 allocated fill17 rows against
  their brief LANDED seconds, plus a retrospective replay of the landed
  file's own CHECK. Keep predecessor verdicts by citation.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `73d19559f212`.
  Board notes are hub-side, not in this clone (predecessor tiering,
  `studies/drain20-audit-rest-1210.md:26-29`;
  `tests/test_drain20_proof_audit_1210.py:129-140`), so hub LANDED /
  SEEN / FIX seconds are brief-stated (tier B) unless git verifies them.
  Git verifies identity: all 17 allocated rows resolve to exactly one
  commit each, ancestors of HEAD, subjects naming seat + row, committer
  UTC 2026-12-12T01:24:32Z-01:25:02Z (recomputed this run, 17/17).
  `tools/test_study_door.py` is absent in this clone (checked
  2026-12-12), so this note lives in the file itself, per landed-study
  precedent (`studies/drain20-audit-rest-1210.md:33-35`).
- **PLAN:** (1) stand-down check for this slug; (2) replay identity in
  git for the allocated row and its 16 cohort neighbours (resolve,
  ancestor, subject, landed file, committer UTC); (3) join brief hub
  LANDED seconds on a separate clock, derive lags and order, never
  assign a hub second to a git event; (4) tier FIX/SEEN as tier-B
  negatives (notes absent); (5) replay the landed file's own CHECK
  retrospectively; (6) ranked proof standard, first = do first.
- **DONE-10/10:** file exists; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-drain20audit-landing-1212.md`
  >= 5) passes; evidence table carries row ids + timestamps for the
  allocated row plus the 17-row cohort; `git status` shows only this
  file added; full suite green.

Stand-down (done-when 0): checked 2026-12-12 before writing — no file
at slug `git48-drain20audit-landing-1212` in `studies/` and no hit in
`git log --all`, so no sibling row landed it first.

## Question

When an audit-rest row lands in a 25-flip wave, what may a clone-side
audit honestly claim was proven? Three questions decide each row:
(a) is the cited evidence SHA the commit that landed (seat + row in
subject, landed file inside the brief's FILES)?
(b) does the note chain pass the coded land gate — newest READY decides,
a SEEN before it (or before an earlier same-sha READY), no FIX after
that READY (K05, `burst/KIT_PREAMBLE.txt:23`), READY sha matching the
branch head (`superleader/land_gate.py:110-159`)?
(c) is the hub LANDED second a measured note time on its own clock, or
a bridge built from the git committer clock?

Freeze times, stated once and used everywhere below: wave hub
2026-12-12T01:26:49Z-01:27:42Z (25 flips, 53 s, brief-stated, tier B);
leader probe 2026-12-12T01:32:52Z (OPEN=0 for the 17 seats, brief,
tier B); git committer span of the 17 allocated rows
2026-12-12T01:24:32Z-01:25:02Z (30 s, measured 2026-12-12, tier G);
this replay at HEAD `73d19559f212` on 2026-12-12.

Provenance tiers, defined once: **G** = git/in-clone measured this run;
**B** = brief/hub-supplied, not re-measurable in this clone;
**D** = derived here from G+B (lags, order, positions).
**PASS-ID, PARTIAL-NOTE** = identity replayed in git while FIX/SEEN
remain tier-B negatives; a tier-B "none found" is never upgraded to
PASS (same definitions as `studies/wave18-proof-rest-1210.md:68-72`).

## Evidence table 1 — the allocated row's chain (git48)

| Link | Value | Tier / source |
|---|---|---|
| Row id | `t_261212004558c9c3ac` (drain20-audit-rest) | B brief allocation; G in landed subject |
| Landed commit | `771202bbb101eb50c368780c4f823f257423c010` (`771202bbb101`) | G `git show`, 2026-12-12 |
| Committer UTC | 2026-12-12T01:24:50Z (authored `2026-12-11T20:24:50-05:00`) | G |
| Subject | `SL-GOAL study drain20-audit-rest-1210 [fill27] (burst agent git48, row t_261212004558c9c3ac)` | G |
| Ancestor of HEAD `73d19559f212` | yes (`git merge-base --is-ancestor`) | G |
| Landed file (only file) | `studies/drain20-audit-rest-1210.md` — exactly its own FILES line (`studies/drain20-audit-rest-1210.md:5`) | G |
| Hub LANDED | 2026-12-12T01:27:27Z | B brief allocation |
| Committer -> hub lag | 157 s (01:24:50Z -> 01:27:27Z) | D |
| Wave position | +38 s after wave start, 15 s before wave end; 11th of the 17 allocated LANDED seconds (01:27:06Z-01:27:42Z) | D from B |
| Position among all 25 flips | unknown — 8 flip seconds are not enumerated in the brief | residual |
| SEEN before READY | no hub note text in this clone; per-row second not stated | B negative |
| FIX after READY | no hub note text in this clone; no FIX commit naming this row in `--all` besides the landing commit (1 commit total) | G for clone grep, B for notes |
| Verdict | **PASS-ID, PARTIAL-NOTE** | G identity, B notes |

The coded gate is the standard a lander verdict must satisfy, not proof
the external lander ran it: `decide()` lands only when the newest READY
had a SEEN between the previous READY and it (or an earlier same-sha
READY had one and no FIX intervened), no FIX came after the newest
READY, and the READY sha prefix-matches the branch head
(`superleader/land_gate.py:110-119`, FIX hold `:134-137`, sha check
`:139-143`, SEEN `:145-159`). Replayed on synthetic notes at
`771202bbb101` (measured 2026-12-12, labelled synthetic — not this
row's hub notes): SEEN then `READY burst/x 771202bbb101` ->
`('land', 'SEEN before READY 771202bbb101')`; READY then FIX ->
`('hold', 'FIX after READY')`; READY alone -> `('hold', 'no SEEN before
READY ...')`; wrong sha -> hold. The burst_lander flip itself is
observed only as the brief's tier-B LANDED second; its internal gate
verdict does not live in this clone.

## Evidence table 2 — the 17 allocated rows (cohort replay)

Replayed 2026-12-12 at HEAD `73d19559f212`: every row has exactly one
commit in `--all` naming it, an ancestor of HEAD, subject naming seat +
row, one landed file (G). Hub LANDED seconds are brief tier B; lag and
order are derived (D).

| # | Seat | Row id | Evidence sha12 | Commit UTC (G) | Hub LANDED (B) | Lag s (D) | Landed file (G) |
|---|---|---|---|---|---|---|---|
| 1 | git35 | t_261212004846a5a99e | 41db765e3c91 | 2026-12-12T01:24:32Z | 2026-12-12T01:27:06Z | 154 | studies/own-drain-fill-update-1210.md |
| 2 | git6 | t_26121121524521ea6a | 6ac1ded02c6a | 2026-12-12T01:24:34Z | 2026-12-12T01:27:08Z | 154 | skills/superleader/references/delegation-briefs.md |
| 3 | git39 | t_261212004549cf078a | fc25496fb384 | 2026-12-12T01:24:36Z | 2026-12-12T01:27:10Z | 154 | studies/own-40min-wait-update-1210.md |
| 4 | git31 | t_261212004539ea6ef2 | 6f9253f114b | 2026-12-12T01:24:37Z | 2026-12-12T01:27:12Z | 155 | studies/own-seen-wave18-1210.md |
| 5 | git32 | t_261212004541282886 | 6ba8b74e1a29 | 2026-12-12T01:24:39Z | 2026-12-12T01:27:14Z | 155 | studies/drain18-order-recompute-1210.md |
| 6 | git13 | t_2612120048385ea68d | 8bb554918769 | 2026-12-12T01:24:41Z | 2026-12-12T01:27:17Z | 156 | studies/own-help-blocked-update-1210.md |
| 7 | git37 | t_261212004848a8f008 | 293b3fce8e29 | 2026-12-12T01:24:43Z | 2026-12-12T01:27:19Z | 156 | studies/wave25-audit-complete-1210.md |
| 8 | git34 | t_2612120045443406d3 | 176e4e37860c | 2026-12-12T01:24:44Z | 2026-12-12T01:27:21Z | 157 | studies/drain20-order-1210.md |
| 9 | git16 | t_261212004841fa3315 | 2551481b1607 | 2026-12-12T01:24:46Z | 2026-12-12T01:27:23Z | 157 | studies/own-fill7-landed-update-1210.md |
| 10 | git47 | t_26121200455749ec04 | 9f25d892bed1 | 2026-12-12T01:24:49Z | 2026-12-12T01:27:25Z | 156 | studies/own-fill12-wave18-1210.md |
| 11 | git48 | t_261212004558c9c3ac | 771202bbb101 | 2026-12-12T01:24:50Z | 2026-12-12T01:27:27Z | 157 | studies/drain20-audit-rest-1210.md |
| 12 | git42 | t_26121200455208fc78 | e00a22b69fec | 2026-12-12T01:24:52Z | 2026-12-12T01:27:29Z | 157 | studies/wave18-proof-rest-1210.md |
| 13 | git20 | t_261212004519d7cb35 | 1cd0c6c91f87 | 2026-12-12T01:24:54Z | 2026-12-12T01:27:32Z | 158 | studies/postmirror-chain-times-1210.md |
| 14 | git43 | t_261212004851832a99 | 54897199bf1f | 2026-12-12T01:24:56Z | 2026-12-12T01:27:34Z | 158 | studies/own-refixed-wave18-update-1210.md |
| 15 | git46 | t_2612120048533b5001 | 80781df55c04 | 2026-12-12T01:24:58Z | 2026-12-12T01:27:38Z | 160 | studies/own-last-wave-update-1210.md |
| 16 | git44 | t_261212004554938d9e | 8e318fc6ba29 | 2026-12-12T01:25:00Z | 2026-12-12T01:27:40Z | 160 | studies/fill12-cohort-rest-1210.md |
| 17 | git21 | t_26121200452052bd22 | 6987594614b6 | 2026-12-12T01:25:02Z | 2026-12-12T01:27:42Z | 160 | studies/own-help-r-path-1210.md |

## Findings (computed, not estimated)

1. **Identity is 17/17.** Every allocated row's single landing commit
   is an ancestor of HEAD `73d19559f212`, names seat + row in its
   subject, and touches exactly one file (16 `studies/*.md`, plus git6's
   SL-X CHECK row landing `skills/superleader/references/delegation-briefs.md`).
   No wrong-sha or files-outside-brief landing in the allocated set.
2. **Order is preserved 17/17.** Committer order (01:24:32Z-01:25:02Z)
   and brief hub order (01:27:06Z-01:27:42Z) rank identically. The two
   clocks are offset, not permuted — so flip order is evidence about
   the queue, never a substitute for a per-row gate verdict.
3. **Lag is tight and drifts slowly.** Committer -> hub lags: min 154 s,
   median 157 s, max 160 s (n=17, 2026-12-12). git48's 157 s is exactly
   the cohort median. The drift (154 s at #1/#2/#3 to 160 s at
   #15-#17) comes from hub seconds spacing (mostly 2 s, 3 s at git13,
   4 s at git46) running slightly wider than committer spacing
   (1-2 s). A point lag copied from a neighbour would err by up to 6 s
   here — small, but still invented data.
4. **The 25-wave is only partly enumerated.** 25 flips in 53 s
   (2026-12-12T01:26:49Z-01:27:42Z, tier B); 17 seconds (01:27:06Z-
   01:27:42Z) belong to the allocated seats. The other 8 flips and
   their seconds are not in this brief: git48 is 11th of the allocated
   17, and its rank among 25 is unknown at this freeze. The 17 s before
   the first allocated second is consistent with earlier flips at the
   same ~2 s cadence, but consistency is not identification.
5. **Note-chain proof stays tier B.** Clone side proves exactly one
   commit per row (no post-land FIX commit in this clone). Hub-side
   SEEN-before-READY and FIX-after-READY order — the `decide()` verdict
   — is not in this clone for any of the 17. Every row is therefore
   PASS-ID, PARTIAL-NOTE at this freeze, the same cap the landed
   predecessor applied to its 6 remainder rows
   (`studies/drain20-audit-rest-1210.md:90-95,152-155`). The external
   lander's flip is tier-B observed fact; upgrading it to a replayed
   gate verdict would be fabrication.
6. **The landed file passes its own CHECK retrospectively.** At HEAD
   `73d19559f212` on 2026-12-12: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`
   on `studies/drain20-audit-rest-1210.md` -> 39 (>=5 required);
   freshness checker -> `dated=10 oldest=2026-12-10 reference=2026-12-12`,
   exit 0. Suite-green-at-landing (its DONE-10/10) is a historical
   claim HEAD has since moved past; it is not re-provable here and is
   labelled residual, not passed.

## Ranked recipe — the audit-rest landing proof standard (first = do first)

1. **Partition, then replay identity in git.** Exclude checker-named
   rows by name; for the remainder resolve sha -> sha12, ancestry,
   seat+row in subject, landed file(s) vs the brief's FILES (17/17
   here). Cheapest check, kills the false-proof class outright.
2. **Replay the coded land gate on the hub note list.** Newest READY
   decides; SEEN between previous READY and it (or same-sha earlier
   SEEN with no intervening FIX); no FIX after the newest READY (K05);
   READY sha prefix-matches branch head (`superleader/land_gate.py:110-159`).
   Without the hub notes the verdict is capped at PASS-ID /
   PARTIAL-NOTE — say so, never upgrade a tier-B negative.
3. **Join the two clocks separately.** Report git committer UTC and
   hub LANDED as distinct clocks with a derived lag (cohort here:
   154-160 s, median 157 s); cross-check order preservation across the
   cohort (17/17) as queue evidence only; never copy a neighbour's
   second or lag onto a row.
4. **Tier every negative.** "No FIX commit in this clone" (1 commit
   per row here) proves the clone half only. Pre-land FIX rounds stay
   PARTIAL until a READY second closes K05 order
   (`studies/drain20-audit-rest-1210.md:152-155`).
5. **Replay the landed file's own CHECK at audit HEAD.** Record the
   numbers (here: grep 39, freshness exit 0 with `dated=10`,
   2026-12-12). Historical suite-green claims that HEAD has moved past
   are residuals, not passes.
6. **State the residual at freeze.** Here: 8 of 25 flip seconds
   unenumerated, git48's rank among 25 unknown, 17/17 note chains
   tier-B, and (brief, tier B, at leader probe 2026-12-12T01:32:52Z)
   26 READY rows still awaiting lander verdicts. Categorized is not
   note-complete — say both numbers.

**Winner: rule 1, executed first** — identity replay is the only step
that can falsify a landing from evidence in this clone; rules 2-6
bound what the remaining evidence can honestly claim.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | fill17 brief (wave 2026-12-12T01:26:49Z-01:27:42Z, 25 flips; git48 allocation `t_261212004558c9c3ac` landed 2026-12-12T01:27:27Z; leader probe 2026-12-12T01:32:52Z OPEN=0; 26 READY pending) | 2026-12-12 | tool (hub ledger relay) |
| S2 | `studies/drain20-audit-rest-1210.md` (the landed git48 row: tiers, lag-bound method, own CHECK at `:42-45,184-185`) | 2026-12-12 | tool |
| S3 | `superleader/land_gate.py` `decide()` (newest READY, SEEN, FIX hold, sha prefix; `:110-159`) at HEAD `73d19559f212` | 2026-12-12 | tool |
| S4 | `studies/wave18-proof-rest-1210.md` (audit-rest analogue: PASS-ID/PARTIAL-NOTE and tier-B definitions `:68-72`) | 2026-12-12 | tool |
| S5 | `tests/test_drain20_proof_audit_1210.py` (tiering precedent: hub notes absent, seconds brief-stated `:129-140`) | 2026-12-11 | tool |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method rule `:4-6,30,73-77`) | 2026-12-12 | tool |
| S7 | `burst/KIT_PREAMBLE.txt` (FIRST-GO `:12`, K05 `:23`) | 2026-12-12 | tool |
| S8 | `git` replay at HEAD `73d19559f212` (17 commits: resolve/ancestor/subject/files/committer UTC; predecessor CHECK replay: grep 39, freshness exit 0) | 2026-12-12 | tool (measured) |

8 dated sources; S1-S8 are tool-class within 60 days of 2026-12-12.
Hub note seconds are S1-tier (brief-stated); nothing hub-side was
re-measured in this clone, and no per-row hub second, lag or rank was
invented — unenumerated items are labelled unknown above.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-drain20audit-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py studies/git48-drain20audit-landing-1212.md`
must exit 0; `git status` shows only this file added.

Files: studies/git48-drain20audit-landing-1212.md
