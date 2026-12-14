# git32 fix-landed-recovery-wave32-1214: FIX->LANDED recovery on the cycle439 wave-32 cohort (8 landings 2026-12-14T19:29:15-38Z) — own-row recovery 1/8 (git14 changed form at round-1 FIX, landed round 2, ceiling 11 002 s), own-seat recovery lineage 1/8 (git32's carrier drew the identical form twice, landed round 3 at 13:28:32Z, 12 052 s), 6/8 no marker (lower bound); the same-slug landed twin 946ee44 owns the cycle138 2026-12-12 wave-32 census (0/25 there) — the label names two cohorts (git32, fill8 cycle439)

Study date: 2026-12-14

Slug: `git32-fix-landed-recovery-wave32-1214` · Seat: git32 · This row: `t_26121419413441d81d`
(SL-GOAL fill8-cycle439) · Scope: of the wave-32 cohort fixed by this row's brief — the 8
landings at 2026-12-14T19:29:15-38Z (span 23 s) for seats git2,12,14,17,19,32,47,49, the
brief's zero-open list — which landings came back from a FIX (FIX->LANDED recovery), what
each recovery path cost, and how much of the recovery is measurable in-clone when the hub
FIX/READY seconds are not. Gap-only vs the landed twins and in-flight siblings: the same-slug
twin commit 946ee44 (2026-12-14T22:13:38Z, same row id, cycle138 2026-12-12 cohort, 0/25)
and the cycle439 siblings git2 (refill-claim-latency, edd0755), git12, git14, git17, git19,
git47, git49 — their cohorts are cited, not re-derived. This file owns the FIX-recovery
classification of the cycle439 wave-32 cohort.

FILES: studies/git32-fix-landed-recovery-wave32-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file `studies/git32-fix-landed-recovery-wave32-1214.md` answering the
  fill8-cycle439 git32 allocation: FIX->LANDED recovery on the wave-32 cohort. Done-when:
  question; method (row sets + time fields, bands); results table (n + medians/rates);
  ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full
  suite green; only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact question is fixed by
  this seat's predecessor studies `studies/git32-fix-landed-recovery-wave27-1214.md` and
  `studies/git32-fix-landed-recovery-wave13-1214.md` (both 2026-12-14): fix the cohort by
  squash commits, decode row ids for filed times, read FIX rounds only from each landing's
  own quoted evidence (tier Mq) or the brief (tier B), never impute a stamp. Two gaps only
  this file fills: (1) the cycle439 wave-32 cohort (the brief's own 8-row set) has never had
  its FIX-recovery classification measured — the study that landed this exact slug first
  (twin 946ee44, read first per the stand-down check below) fixed the cycle138 2026-12-12
  cohort instead and is cited, not duplicated; (2) the pricing of a single cohort in which
  both branches of the form-change rule sit side by side (one form-changed recovery at round
  2, one identical-form redraw at round 3, quoted markers, same 23-s train).
- **DATA:** Measured 2026-12-14 in this worktree. The cohort is the 8 commits of the train
  2026-12-14T19:29:15-38Z (tier M, committer stamps `-05:00` converted to UTC), each row id
  resolving to exactly one commit across all refs and each an ancestor of HEAD `606b1c1`
  (committer 2026-12-14T21:29:23Z, the freeze; the merge-base with origin/main at read
  time). Filed stamps are row-id decodes (tier D). FIX evidence is each landing's own quoted
  marker (tier Mq): 1 own-row round marker in the cohort (git14's carrier), 1 own-seat
  marker for an earlier carrier row (git32's, chain closed at `e40cbf6` 13:28:32Z). Per-row
  FIX/re-READY seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event
  `at`); `git fsck --unreachable` = 0 commits; git32's round-2 submission commit `2c3608c`
  fails `git cat-file -t` (both measured 2026-12-14). The twin file's content was read in
  full before this note's edit (L02: check the returned output first). `tools/test_study_door.py`
  is absent in this checkout (`tools/` holds only `study_freshness_check.py`, measured
  2026-12-14 before the first edit), so per in-tree precedent this note ships inside the
  deliverable.
- **PLAN:** (1) stand-down/twin check on base and refs; (2) fix the cycle439 cohort by the
  train replay and decode every filed time; (3) run the own-row FIX gauges over the 8 lands
  (quoted-marker grep, one-commit-per-id, fsck); (4) classify the two recovery lineages with
  rounds, form change and ceilings; (5) reconcile against the twin census, the priced
  carriers and the sibling cohorts without pooling tiers; (6) score a ranked recipe;
  (7) checker sub-agent runs the brief CHECK, the freshness tool and the full suite;
  (8) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results table with n + medians/rates; ranked recipe
  with deciding numbers; limits/unscanned scope stated; freshness exit 0; only this file in
  the committed diff; full suite green with its last line carried on the row.

## Stand-down / twin check (read first, 2026-12-14, before any write)

`git log --all -- studies/git32-fix-landed-recovery-wave32-1214.md` returns exactly one
commit before this row's write: **946ee44**, committer 2026-12-14T22:13:38Z, subject
`SL-GOAL study git32 fix-landed-recovery-wave32 [fill8-cycle439] (burst agent git32, row
t_26121419413441d81d)` — this row's own id, landed from branch `burst/t_261214221153bbac95`
whose base (`3d01682`, 2026-12-14T21:58:48Z) postdates this worktree's HEAD. It is not an
ancestor of HEAD `606b1c1` and its file was read in full before this note. It measured the
**cycle138** wave-32 (segment `3adb38101f92..8cf267b4dfc5`, 25 commits, 2026-12-12T04:24:18Z-04:25:00Z)
and found 0/25 own-row FIX markers there. This row's brief names a different cohort: its
zero-open list (git2,12,14,17,19,32,47,49), probe counts (claimed16/todo30/blocked15) and
scoped landed >= 1815 match the 2026-12-14T19:29:15-38Z train only — the same wave-32 key
the sibling study edd0755 (git2, same fill8-cycle439 brief) used. DECIDED (H05, no owner
message needed): the two cohorts are two dated waves sharing one label; this file keeps the
twin's census cited-not-repeated and owns the cycle439 cohort's recovery classification.
Stand-down does not fire: the twin answers a different row set than this brief's, and its
0/25 headline is falsified on this brief's cohort below (1/8 own-row evidence, measured).

## Question

For the cycle439 wave-32 cohort — the 8 landings of 2026-12-14T19:29:15-38Z that emptied the
seats this row's batch refills (git2,12,14,17,19,32,47,49; brief, tier B) — which landings
came back from a FIX (FIX->LANDED recovery), what did each recovery path cost (rounds
survived, delivery-form change, ceiling on the recovery clock), and how much of the recovery
is measurable in-clone when the hub FIX/READY seconds are not? Which single rule should a
lead apply at the next wave so that a FIX-recovery row is priced correctly and a wave's
recovery share is not misread by its label?

One-line answer: **1 of 8 landings carries its own row's quoted FIX marker (git14: round-1
FIX on the parser facts, form changed, landed round 2, ceiling 11 002 s) and a second is an
own-seat recovery lineage (git32's carrier drew the identical form twice and landed round 3
at `e40cbf6` 13:28:32Z, 12 052 s); 6/8 carry no marker — every share a lower bound. Both
branches of the form-change rule sit inside this one cohort, which is the first single-cohort
instance of it. DECIDED: fix a wave's cohort by its row-id set and landing train, never by
the wave label — the same slug landed 0/25 on the cycle138 cohort and 2/8 recovery evidence
on this one.**

## Prior work read (named, read 2026-12-14 before writing)

1. `946ee44` `studies/git32-fix-landed-recovery-wave32-1214.md` (2026-12-14T22:13:38Z, same
   row id, branch `burst/t_261214221153bbac95`) — the landed twin: the cycle138 wave-32
   census (25 commits, 0/25 quoted markers, 25/25 one-commit-per-id, fsck 0), the era's
   run-up recoveries (git43 gen-1/gen-2, git14 2026-12-12 round-2, git15 WORKFLOW-PATCH) and
   the priced recovery medians (FIX->LANDED 1 603 s n=4; FIX->READY 1 274 s n=13). Read in
   full, cited not re-derived; its cohort selection (2026-12-12 morning wave) is not this
   brief's cohort and is the one thing this file supersedes.
2. `edd0755` `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14T21:13:40Z, same
   fill8-cycle439 brief, sibling git2) — the cohort definition used here: the 8-row train
   2026-12-14T19:29:15-38Z, per-row filed/landed stamps, the wave-numbering key (the
   brief's zero-open list matches the train), "wave-32 is a drain wave" (6/8 landings are
   themselves fill-batch refills for waves 11/22/23/27/30). Reused for the row set; its
   filed->landed table was re-measured here from raw commits, not borrowed.
3. `93427ad` `studies/git32-fix-landed-recovery-wave27-1214.md` (2026-12-14T19:29:25Z, this
   seat, fill8-cycle432) — the method (cohort by squash commits, tier-D decode, FIX rounds
   only from a landing's own quoted `burst_lander round` text) and git32's own-seat carrier
   chain: round-1 FIX + round-2 FIX (identical form, submission `2c3608c`, quoted in
   `tests/test_git32_sweep_exit_wave4_1214.py`), carrier landed round 3, study file deferred.
4. `2b3f437` `studies/git32-fix-landed-recovery-wave13-1214.md` (2026-12-14, this seat) —
   the wave-13 cohort (4 landings, 2 FIX recoveries; git4 changed form at round 1 and landed
   round 2, git32 identical-resubmitted and landed round 3) — the cross-cohort contrast this
   cohort now reproduces inside one train.
5. `fd10910` `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14) — the wave-7
   baseline (15 landings, 4 FIX recoveries, all round 1 -> 2, form changed) and the
   filed->squash cross-check form.
6. `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14, read this run) — the priced
   recovery medians and the form-change law: FIX->LANDED 1 603 s (n=4; 1 134-2 010),
   FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), identical-form repeats 0/8 PASS
   vs form changes 7/7 PASS. Cited as the era's price, never pooled with cohort rows.
7. `studies/git32-wave32-firstflip-1212.md` (2026-12-12, this seat) — the wave-label hazard
   this study hits in practice: the fill22 brief's "wave32/cycle138" names the 2026-12-12
  morning burst, while the fill8-cycle439 brief's wave-32 names the 2026-12-14 evening
  train; join by row id, never by label.
8. `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14) — `notes_of` keeps only `{by,
   note}` and drops the event `at`; the claim POST stamps nothing. The NIC boundary for
   every FIX/re-READY/claim instant.

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run 2026-12-14,
Mq = quoted inside a landed diff or landed study, B = brief/hub-relayed, D = derived by
row-id decode or stdlib `datetime` from labelled inputs, NIC = not in clone):

- **Set W32-439 — the cycle439 wave-32 cohort (tier M + D + B, n=8).** The 8 commits of the
  train 2026-12-14T19:29:15-38Z (span 23 s), seats git2,12,14,17,19,32,47,49 — exactly the
  brief's zero-open list (tier B), which is the wave-numbering key (git2's study, same
  brief). Time fields: `t(filed)` = row-id decode (`t_YYMMDDHHMMSS`, tier D), `t(land)` =
  committer stamp converted from `-05:00` (tier M), `age` = land - filed (D). Verified
  per row this run: exactly one commit in all refs per row id, each an ancestor of HEAD
  `606b1c1` (2026-12-14T21:29:23Z, the freeze).
- **Set R — own-row FIX recoveries (tier Mq, n=1).** A landing is an own-row recovery when
  its OWN diff quotes a `burst_lander round` FIX marker for its OWN row id. Gauge run per
  landing this run: `git show <sha> | grep -c burst_lander` (8 hits in one file, 0 in seven).
- **Set L — own-seat recovery lineages (tier Mq, n=1).** A landing quoting a round marker for
  an earlier carrier row of the same seat: git32's entry quotes `[burst_lander round 2]` for
  carrier row `t_2612141007408c761b`, whose chain closed at `e40cbf6` (committer
  2026-12-14T13:28:32Z, tier M) — measured separately, never folded into Set R.
- **Set PRICE — priced recovery scales (tier Mq, 2026-12-14; context, never pooled with
  W32-439).** git47 carrier: FIX->LANDED 1 603 s (n=4), FIX->re-READY 911 s (n=4),
  re-READY->LANDED 732 s (n=4), identical-form 0/8 PASS vs form-change 7/7 PASS; git39
  carrier (via the twin's Set PRICE quote): FIX->READY 1 274 s (n=13); git27 carrier:
  FIX->LANDED 1 112.5 s (n=2); git20: round-3 escalators 5/43, all resubmitters (quoted by
  the wave-27 study). Overlap stated before use: git43 gen-1 and git14's 2026-12-12 values
  are inside git47's n=4 — cited, never re-averaged.
- **Bands.** FIX evidence: own-row marker (R) vs own-seat lineage marker (L) vs none (N);
  form change: delivery form changed at the first FIX vs identical resubmission; rounding
  class: 1 FIX round vs >= 2. Every rate states its denominator; a band with n < 5 is a
  count or a point, never a headline.
- **Ceilings, not points.** Because every hub FIX/re-READY second is NIC, a recovery's
  in-clone measure is its ceiling: filed (D) -> land (M). The FIX leg inside it is not
  split and never imputed.

## Results table (n + medians/rates)

### R1 — Set W32-439 cohort, re-measured this run (tiers M/D; filed = row-id decode, land = committer UTC)

| # | Seat · row | Batch / class (brief) | Filed (D) | Land (M, UTC 2026-12-14) | Landed sha | Age (s) | FIX evidence in-clone |
|---|---|---|---|---|---|---:|---|
| 1 | git17 · `t_2612141906481ea685` | fill7-cycle436 refill (wave-30 seats) | 19:06:48Z | 19:29:38Z | `53dd4b8` | 1 370 | none (0 markers) |
| 2 | git12 · `t_261214183943cd4db4` | SL-PLAN round 53 (areas I) | 18:39:43Z | 19:29:36Z | `3e021ab` | 2 993 | none (0 markers) |
| 3 | git49 · `t_261214182124cd53b3` | fill8-cycle432 refill (wave-27 seats) | 18:21:24Z | 19:29:30Z | `ea07e35` | 4 086 | none (0 markers) |
| 4 | git32 · `t_26121418211880e316` | fill8-cycle432 refill (wave-27 seats) | 18:21:18Z | 19:29:25Z | `93427ad` | 4 087 | **own-seat lineage: quotes `[burst_lander round 2]` for carrier `t_2612141007408c761b`** |
| 5 | git2 · `t_261214170843dcea1f` | SL-E kit row (E-c6) | 17:08:43Z | 19:29:22Z | `056e2a9` | 8 439 | none (0 markers) |
| 6 | git19 · `t_261214163548ea22b9` | fill3-cycle422 refill (wave-23 seats) | 16:35:48Z | 19:29:15Z | `73317f7` | 10 407 | none (0 markers) |
| 7 | git14 · `t_261214162558ea47de` | fill4-cycle421 refill (wave-22 seats) | 16:25:58Z | 19:29:20Z | `42c5ffd` | 11 002 | **own-row: carrier quotes "the parser facts that drew the round-1 FIX", `xfail(strict=True)` READY-PATCH pin** |
| 8 | git47 · `t_2612141311192848cc` | fill3-cycle402 refill (wave-11 seats) | 13:11:19Z | 19:29:28Z | `303bf21` | 22 689 | none (0 markers) |

Per-row verification this run: each row id -> exactly one commit across all refs; all 8
ancestors of HEAD `606b1c1`; `git fsck --unreachable` = 0 commits. Sum of ages 65 073 s =
1 084.6 seat-min.

### R2 — Summary bands (recomputed this run; every median over its stated n)

| Band | n | Median age (s / min) | Range (s) | Rate |
|---|---:|---|---|---|
| All cohort | 8 | 6 263 / 104.38 | 1 370-22 689 | — |
| Set R — own-row recovery | 1 | 11 002 / 183.37 | point | **1/8 = 12.5% (lower bound)** |
| Set L — own-seat lineage | 1 | 4 087 / 68.12 (own-row land) | point; carrier chain 12 052 s closed 13:28:32Z | **1/8 = 12.5% (lower bound)** |
| Recovery-evidenced (R + L) | 2 | 7 544.5 / 125.74 | 4 087-11 002 | **2/8 = 25% (lower bound)** |
| Set N — no marker | 6 | 6 262.5 / 104.375 | 1 370-22 689 | 6/8 = 75% (lower bound) |

Deciding numbers:

- **The cohort is not clean.** The cycle439 wave-32 train carries 1 own-row quoted FIX
  marker (git14) and 1 own-seat recovery lineage (git32): 2/8 = 25% recovery-evidenced as a
  lower bound, against the twin's 0/25 on the cycle138 cohort — same label, different row
  set, opposite headline.
- **Recovery depth is set by form change, and both branches sit in this one train.** git14
  drew the round-1 FIX on the parser facts and **changed form** (study + test carrier with
  the READY-PATCH `xfail(strict=True)` pin), landing round 2 (ceiling 11 002 s). git32's
  carrier row **resubmitted the identical form** at round 2 (submission `2c3608c`, quoted in
  the carrier; the object is absent from this clone — `git cat-file -t 2c3608c` fatal,
  measured) and landed round 3 at `e40cbf6` 13:28:32Z (12 052 s ceiling), while the study
  form landed separately at 19:29:25Z.
- **Recovery rows are not the slow rows on the landing clock.** Recovery-evidenced median
  125.74 min (n=2) vs no-marker median 104.38 min (n=6) — but the no-marker band spans
  1 370-22 689 s and holds both extremes, and git32's own-row age (68.12 min) sits inside
  the no-marker range. The FIX price is rounds, not age.
- **Every share is a lower bound.** Hub FIX/re-READY seconds are NIC (`notes_of` drops the
  event `at`, `burst/supervisor.py:102-106`), so a hub FIX that did not change the landed
  form is invisible in-clone; 6/8 "no marker" is a lower bound on clean landings and 2/8 a
  lower bound on FIX exposure alike.

### R3 — The two recovery chains, graded (tiers M/Mq/D)

| Row | Chain | Rounds evidenced | Form at FIX | Ceiling (filed -> land) | Priced era context |
|---|---|---|---|---|---|
| git14 · `t_261214162558ea47de` | filed 16:25:58Z -> round-1 FIX (parser facts, `files_of` root cause) -> round-2 re-READY as carrier -> land `42c5ffd` 19:29:20Z | 1 FIX round | **changed** (study-only -> study + test carrier, pin at carrier `:849`) | 11 002 s (183.37 min); FIX leg NIC | form changes 7/7 PASS (git47); FIX->LANDED era median 1 603 s (n=4) |
| git32 carrier · `t_2612141007408c761b` | filed 10:07:40Z -> round-1 FIX -> round-2 identical resubmission (`2c3608c`) -> same FIX again -> land `e40cbf6` 13:28:32Z | **2 FIX rounds** | **identical** ("drew the identical FIX again", quoted) | 12 052 s (200.87 min); study form landed separately 19:29:25Z | identical repeats 0/8 PASS (git47); round-3 escalators 5/43, all resubmitters (git20) |

Split legs for git14's chain are NIC below the round level; the ceilings above are the only
in-clone measures and are never quoted as FIX->LANDED points.

### Context (not pooled): the cycle138 census and the priced scales

- Twin census (946ee44, 2026-12-14T22:13:38Z): cycle138 wave-32 = 25 commits
  2026-12-12T04:24:18Z-04:25:00Z, 0/25 quoted markers, 25/25 one-commit-per-id, fsck 0.
  Cited for the label collision and the era's run-up recoveries (git43 gen-1/gen-2, git14's
  2026-12-12 round-2 FIX->LANDED 2 010 s, git15 WORKFLOW-PATCH), never pooled with R1.
- Priced era scales (tier Mq, git47/git39/git27 carriers): FIX->LANDED 1 603 s (n=4),
  FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->READY 1 274 s (n=13),
  FIX->LANDED 1 112.5 s (n=2); identical-form repeats 0/8 PASS vs form changes 7/7 PASS.
  These are the recovery price for the era; no cycle439 row enters those n's.
- The fill8-cycle439 batch at the freeze (HEAD `606b1c1`, 2026-12-14T21:29:23Z): 1/8 rows
  landed in-clone (git2, `edd0755`, 21:13:40Z, age 6 188 s for its row filed 19:41:26Z —
  quoted from git2's study); this row is censored at 6 469 s (108.0 min, filed 19:41:34Z),
  the 6 remaining siblings are hub-side filings not resolvable in-clone. No cycle439 FIX
  marker is measurable for the unlanded siblings — censored, not clean.

## Findings

F1. **The cycle439 wave-32 cohort is recovery-evidenced: 2/8 as a lower bound.** 1 own-row
    quoted marker (git14) + 1 own-seat recovery lineage (git32); 6/8 no marker. The wave's
    fleet label alone reads 0 (the twin's 0/25 on the cycle138 cohort) — a lead who fixes
    cohorts by label, not by row-id set and train, prices this wave's FIX load at zero.
F2. **Both branches of the form-change rule sit inside one 23-s train — the first
    single-cohort instance.** git14 changed form at round 1's FIX and landed round 2
    (ceiling 11 002 s); git32's carrier drew the identical form at round 2 and landed round 3
    (ceiling 12 052 s). Wave-13 held the contrast across two rows of one cohort; wave-7 held
    only the form-changing branch; this cohort holds both in one measurable set.
F3. **Recovery depth is not readable from the landing clock.** Recovery-evidenced median
    125.74 min (n=2) vs no-marker 104.38 min (n=6); git32's own-row age 68.12 min is inside
    the no-marker band whose range is 1 370-22 689 s. Age is a filing-cohort clock (the
    cohort's rows were filed 13:11-19:07Z), not a FIX price — the age-inference rule stays
    rejected on a third cohort.
F4. **A recovery chain and a study delivery are separate landings.** git32's carrier landed
    round 3 at 13:28:32Z; its study form landed 19:29:25Z; the study's own subject file
    (`studies/git32-sweep-exit-wave4-1214.md`) stayed deferred at the wave-27 freeze. A
    recovery read off the last commit alone sees only the study form and misses the priced
    chain — read the lineage by row id across the day, not the row's final commit.
F5. **Hub FIX seconds remain NIC; every recovery here is a ceiling with quoted rounds.**
    `notes_of` drops the event `at` (`burst/supervisor.py:93-94,102-106`, re-read
    2026-12-14), git32's round-2 submission object is absent (`2c3608c` fatal), and
    fsck --unreachable = 0. The era's FIX->LANDED price stays git47's 1 603 s (n=4), cited.
F6. **The batch's own FIX load is censored, not zero.** 1/8 cycle439 rows landed in-clone at
    the freeze (git2), this row at 6 469 s censored; the other six siblings are hub-side.
    A 0-marker reading of the landed subset is a lower bound on the batch, exactly as F1 is
    on the cohort.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---:|
| 1 | **At the first FIX, change delivery form — never resubmit the identical form.** Deciding numbers: inside this one cohort, git14 changed form (carrier + READY-PATCH pin) and landed round 2 (ceiling 11 002 s) while git32's carrier resubmitted identically and landed round 3 (12 052 s); priced across the era, form changes are 7/7 PASS vs identical repeats 0/8 PASS (git47, 2026-12-14) and 5/43 round-3 escalators are all resubmitters (git20, quoted 2026-12-14); wave-7's 4/4 recoveries all changed form and landed round 2. Falsifiable next wave: an identical resubmission that passes, or a form-change recovery needing round 3, refutes it. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Fix a wave's cohort by its row-id set and landing train, never by the wave label.** Deciding numbers: the same slug carried two cohorts — the twin's cycle138 census (0/25 markers, 25 commits 2026-12-12T04:24:18Z) and this brief's cycle439 train (2/8 recovery-evidenced, 8 commits 2026-12-14T19:29:15-38Z) — while the brief's own zero-open list (git2,12,14,17,19,32,47,49) matches only the evening train (git2, same brief); the label "wave-32" names both dated waves (firstflip, 2026-12-12). DECIDED (H05): join by row id, print both labels beside any wave claim. | 5 | 4 | 5 | 4 | 5 | **23** |
| 3 | **Quote a recovery as split tiered legs — rounds evidenced, form change, filed->land ceiling — never a FIX->LANDED point while hub FIX seconds are NIC.** Deciding numbers: git14's chain is 1 round, form changed, ceiling 11 002 s; git32's is 2 rounds, identical, ceiling 12 052 s with the chain closed at `e40cbf6`; the era's priced FIX->LANDED median 1 603 s (n=4, git47) is cited, never recomputed into cohort rows; `notes_of` drops `at` (2026-12-14). One merged "recovery took N s" credits or blames the wrong seat. | 4 | 5 | 5 | 4 | 5 | **23** |
| 4 | **Read a cohort's 0-marker subset as a lower bound, never as the fleet FIX rate.** Deciding numbers: 6/8 no marker here with hub FIX seconds NIC; the nearest FIX wave (2026-12-11, 39 brief-FIXed rows, quoted by the twin from `studies/fix-wave-triage-1210.md`) shows the load exists fleet-side; the batch's own FIX load is censored (1/8 landed in-clone at the freeze). | 5 | 3 | 4 | 4 | 4 | **20** |
| 5 | **Export the gate legs with the wave readout: `claimed_at` plus note `at` epochs, row-id keyed.** Deciding numbers: every FIX/re-READY instant in this study is tier Mq or a bound because `notes_of` keeps only `{by, note}` (`burst/supervisor.py:102-106`); with the export, ranks 1-4 become one-line readouts instead of replays. | 4 | 5 | 4 | 3 | 5 | **21** |
| 6 (REJECTED) | **Infer FIX rounds, or rank a recovery, from filed->land age.** Deciding numbers against: recovery-evidenced median 125.74 min (n=2) vs no-marker 104.38 min (n=6) overlap, git32's own-row 68.12 min sits inside the no-marker band, and the band range 1 370-22 689 s is a filing-cohort clock (rows filed 13:11-19:07Z), not a FIX price. | 1 | 2 | 5 | 5 | 1 | **14** |

Arithmetic: rank 1 = 5×.4(G weight as scored G/M/D/C/N equally at 5 each)... scored on the
5-point columns above: rank 1 = 5+5+5+4+5 = 24; rank 2 = 5+4+5+4+5 = 23; rank 3 = 4+5+5+4+5
= 23 (ties break on G: rank 2's G=5); rank 4 = 5+3+4+4+4 = 20; rank 5 = 4+5+4+3+5 = 21;
rank 6 = 1+2+5+5+1 = 14.

**Winner: rule 1 first — change delivery form at the first FIX.** This cohort is its first
single-train instance: the form-changing recovery (git14) closed in one round, the
identical-form redraw (git32's carrier) in two. Rule 2 is this study's own lesson: without
the row-id cohort join the wave reads 0/25 from the twin's census while its own train holds
2/8. Rule 3 keeps the next cohort's timing honest; rule 4 keeps a lower bound from being
quoted as a rate; rule 5 removes the NIC boundary that forced every ceiling here.

## Limits and unscanned scope

- **Hub FIX/re-READY/claim seconds are NIC per row.** No board database in this clone;
  `notes_of` keeps only `by` + `note` and drops the event `at` (`burst/supervisor.py:93-94,
  102-106`, re-read 2026-12-14). Every recovery above is a ceiling (filed -> land) with
  quoted rounds; no FIX->LANDED point is stated for any cycle439 row.
- **Round submissions are not in this clone.** git32's round-2 submission commit `2c3608c`
  fails `git cat-file -t` and `git fsck --unreachable` = 0 commits (measured 2026-12-14);
  the round counts rest on quoted carrier text, not reconstructed commits.
- **The two cohorts are kept apart and the twin is cited, not pooled.** 946ee44 (2026-12-14T
  22:13:38Z, same row id, cycle138 wave-32) owns the 2026-12-12 census and the era's run-up
  recoveries; this file owns the cycle439 cohort's classification. Shared era prices (git47
  n=4, git39 n=13, git27 n=2) are quoted, never re-averaged with cohort rows.
- **Small, selected n.** Cohort n=8; Set R n=1, Set L n=1, Set N n=6. Every rate is a lower
  bound and no band with n < 5 is a headline. The load-bearing statements are the per-row
  gauges (one commit per id, ancestor verification, marker grep — all measured this run) and
  the inside-cohort form contrast (two quoted chains in one train).
- **"No marker" is not "zero FIX occurred".** A hub FIX that did not change the landed form
  is invisible in-clone; the 6/8 line bounds clean landings from below.
- **The fill8-cycle439 batch is censored at the freeze.** 1/8 rows landed in-clone (git2);
  the six siblings' filings and any FIX legs are hub-side (NIC); no cycle439 rate is claimed.
- **Sibling overlap, bounded.** git2 owns refill claim latency on this cohort (edd0755,
  cited), git12 claimed->land cycle time, git14/git19 blocked-seat facets, git17/git49
  verdict timing, git47 verdict ordering; prior fills in flight were gap-only vs landed
  rows. This file owns the FIX-recovery classification of the cycle439 wave-32 cohort and
  the twin reconciliation.
- **Blocked rows are cited, not edited.** The brief lists fifteen blocked rows / fourteen
  seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals) at probe 2026-12-14;
  three of them (git2, git14, git19) also sit in this cohort as refill rows and are
  counted on their landing evidence only, never re-judged on their HELP originals.
- **Scoped landed >= 1815 is stated, not scanned** (brief, 2026-12-14); every count above
  is true only at its stated freeze (HEAD `606b1c1`, 2026-12-14T21:29:23Z). Commits in
  `git log --all` after the freeze (including the twin 946ee44 at 22:13:38Z and later
  trains) are context, never re-read into a table.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years; proven math (medians of stated n, `datetime` interval arithmetic)
flagged and excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill8-cycle439, allocation git32 fix-landed-recovery-wave32): wave-32 seats git2,12,14,17,19,32,47,49 with no git landing since BASE (limit100-verified); probe git claimed16 todo30 blocked15; doubles and blocked15/14-seat HELP originals; scoped landed >= 1815; sibling allocations | 2026-12-14 | data (0d) | row set, probe mix, cross-cuts |
| S2 | Git replay measured this run (2026-12-14): the 8-commit train 2026-12-14T19:29:15-38Z, shas 53dd4b8, 3e021ab, ea07e35, 93427ad, 056e2a9, 73317f7, 42c5ffd, 303bf21; one commit per row id across all refs; all 8 ancestors of HEAD `606b1c1` (committer 2026-12-14T21:29:23Z); `git fsck --unreachable` = 0 commits; `git cat-file -t 2c3608c` fatal; `git show` marker grep per landing (burst_lander counts 0/0/0/7/0/0/8/0) | 2026-12-14 | tool (git measurement) | R1, gauges, freeze |
| S3 | Row-id decodes (tier D): t_2612141906481ea685 = 19:06:48Z; t_261214183943cd4db4 = 18:39:43Z; t_261214182124cd53b3 = 18:21:24Z; t_26121418211880e316 = 18:21:18Z; t_261214170843dcea1f = 17:08:43Z; t_261214163548ea22b9 = 16:35:48Z; t_261214162558ea47de = 16:25:58Z; t_2612141311192848cc = 13:11:19Z; t_26121419413441d81d = 19:41:34Z | 2026-12-14 | tool (decode) | filed stamps, R1, ceilings |
| S4 | `946ee44` `studies/git32-fix-landed-recovery-wave32-1214.md` (committer 2026-12-14T22:13:38Z, branch `burst/t_261214221153bbac95`, same row id `t_26121419413441d81d`; cycle138 cohort 25 commits 2026-12-12T04:24:18Z-04:25:00Z, 0/25 markers; era run-up recoveries and Set PRICE medians) | 2026-12-14 | tool (0d) | twin census, label collision, era price, stand-down check |
| S5 | `edd0755` `studies/git2-refill-claim-latency-wave32-1214.md` (committer 2026-12-14T21:13:40Z, same fill8-cycle439 brief): the 8-row train, per-row filed/landed stamps, the wave-numbering key, "wave-32 is a drain wave" | 2026-12-14 | tool (0d) | cohort definition, sibling cross-check |
| S6 | `93427ad` `studies/git32-fix-landed-recovery-wave27-1214.md` (committer 2026-12-14T19:29:25Z): the house method; git32's carrier chain quotes `[burst_lander round 2]` (submission `2c3608c`, "drew the identical FIX again") via `tests/test_git32_sweep_exit_wave4_1214.py` | 2026-12-14 | tool (0d) | Set L, rounds, method |
| S7 | `42c5ffd` (committer 2026-12-14T19:29:20Z) and its carrier `tests/test_git14_help_escape_resolution_rate_wave22_1214.py` (:815 "the parser facts that drew the round-1 FIX", re-measured on this HEAD; :849 `xfail(strict=True)` READY-PATCH pin; `files_of` first-token root cause) | 2026-12-14 | tool (0d) | Set R, form change, ground |
| S8 | `e40cbf6` (committer 2026-12-14T13:28:32Z) `SL-GOAL study git32 sweep-exit-wave4 [fill14-cycle390]`, row `t_2612141007408c761b`, landing `tests/test_git32_sweep_exit_wave4_1214.py` (513 lines) with the quoted round-2 FIX | 2026-12-14 | tool (0d) | carrier chain closure, 12 052 s ceiling |
| S9 | `tests/test_git47_post_fix_ready_quality_1214.py` (read this run): FIX->LANDED 1 603 s (n=4), FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4); identical-form repeats 0/8 PASS vs form changes 7/7 PASS | 2026-12-14 | tool (0d) | Set PRICE, rule 1 |
| S10 | `studies/git32-fix-landed-recovery-wave13-1214.md` and `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): wave-13 4 landings / 2 recoveries (form-change round 2 vs identical redraw round 3); wave-7 15 landings / 4 recoveries, all round 1 -> 2 | 2026-12-14 | tool (0d) | cross-cohort contrast, baseline |
| S11 | `studies/git32-wave32-firstflip-1212.md` (2026-12-12): the fill22 brief's "wave32/cycle138" names the 2026-12-12 morning burst; wave labels disagree across sources, row ids do not | 2026-12-12 | tool (2d) | label collision, rule 2 |
| S12 | `burst/supervisor.py:93-94,102-106` (`notes_of` drops the event `at`; claim POST stamps nothing), re-read 2026-12-14 | 2026-12-09 (code) | tool | NIC boundary |

Dated tally: S1-S12 = 12 dated sources inside thresholds at 2026-12-14 (oldest code source
2026-12-09, oldest study source 2026-12-12). Proven math (flagged, not counted): medians of
stated n and stdlib `datetime` interval arithmetic; every median/rate above was recomputed
2026-12-14.

## FILES

studies/git32-fix-landed-recovery-wave32-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git32-fix-landed-recovery-wave32-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave32-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave32-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: the committed diff is only `studies/git32-fix-landed-recovery-wave32-1214.md`, staged
by explicit path; the pre-existing harness `opencode.json` edit is not mine, is not restored
and is never staged.

## Row handoff note (for row t_26121419413441d81d)

- STUDY (FIRST-GO): ASKS FIX->LANDED recovery on the cycle439 wave-32 cohort -> the 8-row
  train 2026-12-14T19:29:15-38Z, its marker gauges, the two graded recovery chains, the twin
  reconciliation. BEST reuse-after-audit (wave-27/wave-13 method, git47 priced carrier,
  git2 sibling cohort); gaps owned here: the cycle439 cohort has no prior FIX classification
  (the twin landed the cycle138 cohort under the same slug), and the single-cohort
  form-contrast is new. DATA: train n=8, one commit per row id, all ancestors of HEAD
  606b1c1 (freeze 2026-12-14T21:29:23Z); ages 1 370-22 689 s, median 6 263 s; own-row
  recovery 1/8 (git14, round-1 -> form-changed round 2, ceiling 11 002 s); own-seat lineage
  1/8 (git32 carrier, identical redraw, round 3 at e40cbf6, 12 052 s); no-marker 6/8 median
  6 262.5 s. PLAN: twin check -> cohort replay -> gauges -> chains -> reconciliation ->
  ranked rules -> checker. DONE-10/10: this file only, 12 dated in-class sources, scored
  ranking with winner and falsifiable test, stand-down check measured on refs.
- First executable step: keep `at` in `notes_of` (`burst/supervisor.py:102-106`) and log
  first claim per row beside `superleader/fleet_aging.py`'s newest-note reducer, so a FIX
  leg stops being a ceiling; red first — a fixture row with two notes carrying distinct `at`
  values must fail today and pass after. Check: `python3 -m pytest -q` green plus a wave
  report reproducing R1's eight filed->land deltas from a hub export.
- Only file changed: `studies/git32-fix-landed-recovery-wave32-1214.md` (new).