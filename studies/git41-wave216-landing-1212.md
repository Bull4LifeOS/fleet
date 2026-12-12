# git41 wave216 landing: the HELP7-released row t_26121102222091a7de filed 2026-12-11T02:22:20Z (D) -> round-3 commit `e71b1ae` 04:10:59Z (+263, outside-FILES) -> HELP-blocked 04:36:33Z -> no release at the 2026-12-12T17:26:36Z freeze -> squash `e5aae85` 19:10:32Z (+145, the allocated file) -> LANDED 19:13:39Z; the drain's oldest row at 147079 s (40h51m19s), 94.5% of it HELP-blocked, flip lag 187 s (the drain median), batch #9/10 in pass 1 — the only wave216 row whose branch head no clone can read and whose READY sha is nowhere resolvable

Slug: `git41-wave216-landing-1212` · Study date: 2026-12-12 · Seat: git41 · Audited row: `t_26121102222091a7de` (SL-GOAL study evidence URL forms census [fill24]; LANDED note 2026-12-12T19:13:39Z per this row's brief) · This (fill19) row: `t_261212193031939929` · Landed sha: `e5aae85312dd9f833725ba25b02a52fca228915e` (git-measured, squash on `main`, an ancestor of HEAD) · Vehicle landed by the audited row: `studies/evidence-url-forms-1210.md` (commit `e5aae85`, 1 file +145, blob `5734aa1d` == blob at HEAD).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19 brief t_261212193031939929; its leader probe is 2026-12-12T19:27:43Z with OPEN=0 for each of the nineteen allocated seats; it names git41's allocation as "t_26121102222091a7de done 19:13:39Z (HELP7-released row)" and the two waves 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z, scoped landed >=948 (cycle216), BURST mirror-404 claimed-stuck (mirrors arriving), HELP7-released rows with git13 still todo/claimed-silent.
- Audited-row decode (tier D): row-id first 12 digits `261211022220` = filed 2026-12-11T02:22:20Z (method validated 2026-12-10; the same instant is stated independently in `studies/git23-wave216-landing-1212.md` F5).
- Repo freeze (tier M): this worktree HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`, committer 2026-12-12T15:40:25-05:00 = 20:40:25Z (a sibling fill19 row, git31's, that landed after this row was filed). The burst-branch ref set in this clone was last fetched 2026-12-12 ~11:31Z-11:40Z (measured: newest `origin/burst/*` tip committer date is 2026-12-12T11:31:42Z on `t_26121210371575954c`, newest landing-squash ref-tip instant 11:40:18Z; no burst tip postdates 11:40:18Z), while `main` was fetched at worktree creation 2026-12-12T20:46:44Z (reflog `branch: Created from ...` / reset to HEAD). That asymmetry is measured, not assumed, and it bounds every branch-side cell below.
- Wall-clock freeze (tier M): 2026-12-12T21:24:50Z (`date -u`, read this session, before the first edit to this file).
- Wave-216 clocks: pass-1 squash stamps 2026-12-12T19:10:08Z-19:10:38Z and pass-2 19:25:07Z-19:25:39Z (tier M, `-05:00` converted once); board `done_at` pass 1 19:12:57Z-19:13:43Z and pass 2 19:28:05Z-19:29:20Z (tier B, this brief); audited-row squash 19:10:32Z and LANDED 19:13:39Z.

## Provenance key

**M** = git-measured this session in this clone (`show`/`rev-parse`/`log`/`rev-list`/`merge-base`/numstat/blob ids/`cat-file`/`for-each-ref`). **S** = sibling-worktree measurement, cited by file:line (another clone measured the object this clone's ref set predates). **B** = brief-relayed hub clock (no live board read is claimed this run; the board is gitignored and every hub instant is B). **D** = row-id decode (YYMMDDHHMMSS UTC). **P** = quoted by the landed payload itself. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- **ASKS:** audit git41's own HELP7-released row `t_26121102222091a7de` end to end on labelled clocks: note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency or an honest bound, first-try vs FIX-rounds, its place in the wave-216 drain, the blocked-row history that explains its 40h51m19s age, then >=5 dated sources and a ranked fleet lesson (first = do first). One new file only, this slug; no code, no other file touched, no number invented. Stand-down first (Done-when 0): if this same file landed first from another row, write nothing.
- **BEST:** extend, do not rebuild. The seat's own audit chain already fixes the method: `studies/git41-wave186-landing-1212.md` (labelled G/B/D clocks, tree/blob equivalence instead of sha equality, the separate-blocked-row section that measured `e71b1ae` +263), `studies/git41-wave175-landing-1212.md`, `studies/git41-round2-recovery-1212.md`, and the seat's cycle-168 triage of this very row (`studies/git41-pool-health-blocked-row-triage-1212.md`). What no prior file holds: the row's LANDING — squash `e5aae85` measured this run, the +263-to-+145 content change no clone can attribute, the READY leg absent from every clone's ref set, the READY->LANDED band [187 s, 6423 s] both of whose ceilings are named, and the drain-position cross-check against two sibling seats' wave-216 cuts.
- **DATA:** measured 2026-12-12 this session (M): squash `e5aae85312dd9f833725ba25b02a52fca228915e`, parent `2509cec`, child `029d793`, tree `c4a98bb0`, author == committer = landing bot, both 2026-12-12T14:10:32-05:00 = 19:10:32Z, 1 file `studies/evidence-url-forms-1210.md` +145 -0, blob `5734aa1d` == blob at HEAD, `git diff e5aae85 HEAD` on the file = 0 lines, ancestor-of-HEAD exit 0; position #28 of 36 in `git rev-list --first-parent 1e04f00..HEAD` at this freeze (25 at git23's 19:58:34Z freeze); no ref for `burst/t_26121102222091a7de` anywhere (`for-each-ref` 0 hits; `git cat-file -t e71b1ae` = not a valid object name); burst-ref fetch state bounded as in Freeze times; `git log --all -- studies/git41-wave216-landing-1212.md` = 0 lines and the path absent (stand-down negative). Brief (B): done 19:13:39Z, HELP7-released, probe 19:27:43Z OPEN=0, waves as above. In-tree/S: HELP 2026-12-11T04:36:33Z post-mirror READY wave (`tests/test_own_help_grounds_1210.py:52,86`), round-3 `e71b1ae` 04:10:59Z ground unnamed (`studies/fix-wave-triage-1210.md:172`), blocked at 02:24:04Z / 10:24:31Z / 17:26:36Z probes (round2-recovery, cycle-168, wave186), HELP7 blocked since 2026-12-11T11:28Z (git5/git50 cohort tables), `e71b1ae` +263 measured in two sibling worktrees (wave186 S11: `1 file +263`; git31 table: `1` commit off main, head `e71b1ae` 04:10:59Z, no follow-up). Every interval below is recomputed with stdlib `datetime` this run. Reference date for age classes is the study date 2026-12-12 (tool = 60 days, method = 2 years). The pre-existing harness `opencode.json` edit (present before this row's first edit, seat config only, no secret literal) is left unstaged per the seat precedent and named in Risks.
- **PLAN:** (1) stand-down check (absent -> write); (2) evidence table with a provenance tier per cell, S rows marked; (3) age decomposition into filed/round-3/HELP/release-window/squash/flip legs with the release window bounded by the last no-release reading; (4) READY->LANDED as a band with both floors named; (5) drain-position cross-check in pass 1; (6) first-try verdict as a bounded positive (three independent FIX/HELP/rework signals); (7) findings; (8) >=5 dated sources inside classes; (9) ranked lessons with the winner first; (10) checker sub-agent runs the brief CHECK, the freshness tool and the full suite; output pasted below; (11) READY note with branch/sha + CHECK output.
- **DONE-10/10:** committed diff lists only this studies file (the pre-existing `opencode.json` edit excluded); evidence table carries the row id, timestamps and the LANDED sha with freeze times stated; >=5 dated sources inside their classes; ranked conclusion with a named first step; brief CHECK >=5; suite green. `tools/test_study_door.py` is absent in this clone (measured: `tools/` holds `study_freshness_check.py` only; same absence recorded in-tree at `tests/test_fill23_claim_to_land_1210.py:85` and `tests/test_help_expansion_grounds_1210.py:112-113`), so FIRST-GO is discharged by this note in the file, as in the landed predecessors.

## Question

Seat git41's fill24 row `t_26121102222091a7de` flipped done at 2026-12-12T19:13:39Z, 187 s after its squash `e5aae85`, as #9/10 of wave-216 pass 1 — the drain's oldest row at 40h51m19s from filing and 38h37m06s from its first HELP, released by the fleet's HELP7 release rather than by any seat work this clone can see. What does its note chain prove, how long was READY->LANDED, was it first-try, what changed between its round-3 branch head and the bytes the lander squashed, and what should the fleet do first so the next released row lands auditable?

Answer the stamps force: this row's readiness half does not exist in any clone. Every burst ref both fill19 worktrees measured at ~19:31Z still carries the round-3 head `e71b1ae` (+263 lines, the outside-FILES content the HELP followed), while the lander squashed `e5aae85` carrying `studies/evidence-url-forms-1210.md` at +145 lines — a different blob, so the content that landed was re-created inside the release window (2026-12-12T17:26:36Z, 19:10:32Z] and its commit, READY sha and READY instant are NIC in every in-tree measurement. The row was therefore not first-try: round-3 FIX (2026-12-11T04:10:59Z), HELP-blocked 25m34s later, and a release-window rework that changed the payload are three independent signals, and the landed vehicle still carries git45's row id in its header. READY->LANDED is the band [187 s, 6423 s] — floor the squash-to-flip lag (mechanism: the READY precedes the squash the lander rewrites, `burst/supervisor.py:535-538`), ceiling the last in-clone no-release reading (2026-12-12T17:26:36Z, `studies/git41-wave186-landing-1212.md`); the release instant, the READY instant and the READY sha are all hub-side. The one rule that decides what to do first: a HELP7 release must republish a fetchable sha and a fresh READY note on the row, because the release push postdates every clone's ref set and the row branch is the only copy of the readiness half that exists once the hub note drops the `at` (`burst/supervisor.py:102-106`).

## Evidence table — audited row t_26121102222091a7de

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Class / fill | study [fill24] (squash subject) | M | the row's class tag, parsed from the lander subject | the seat's claim note instant |
| E2 | Filing | 2026-12-11T02:22:20Z (row-id digits `261211022220`) | D (+B in git23 F5) | the row existed from that instant | when git41 claimed it |
| E3 | Claim / pickup | no ref, no reflog for `burst/t_26121102222091a7de` in this clone; the branch existed on origin at sibling freezes 2026-12-12T13:44Z-20:40Z (S) | S + M (absence) | the burst claimed the row and opened a branch that survived the block for two days | the claim note's own second (NIC); this clone's ref set predates the last fetchable branch state |
| E4 | Builder commits (pre-block) | `e71b1ae` 2026-12-11T04:10:59Z, 1 file `studies/evidence-url-forms-1210.md` +263, ground unnamed in subject ("round 3"), not an ancestor of HEAD | S (`studies/fix-wave-triage-1210.md:172`; `studies/git41-wave186-landing-1212.md:255-260,S11`; `studies/git31-wave216-landing-1212.md:275`) + M (object absent here) | a round-3 commit preceded the HELP by 25m34s, carried the vehicle at 263 lines, and never landed as those bytes | the earlier rounds 1-2; why 6519 s (1h48m39s) passed between filing and the round-3 commit |
| E5 | HELP-blocked | 2026-12-11T04:36:33Z, after the post-mirror READY wave; 5 s before git21's HELP repeat; one sweep-pass cluster | S (`tests/test_own_help_grounds_1210.py:52,86-90`; `studies/git21-pool-health-blocked-row-triage-1212.md:118`) | the row left the landable population at this instant; the wave that landed git16/git14/git23 at 04:24:27Z-04:24:33Z did not hold it | the HELP note's text (not in any clone — measured, grep = 0); the ground kind |
| E6 | READY at / by / sha | no READY note, instant or sha resolvable in this clone; the only candidate sha anywhere (`e71b1ae`) is disproven as the landed head by E8's blob | NIC + M (bounded negative) | the gate passed the row on a READY whose sha no clone holds | the READY's instant, author and sha; whether one or several READYs were posted (the release window allows >1) |
| E7 | SEEN note | machine-written by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` | M (code, `burst/supervisor.py:537`) + NIC (instance) | the SEEN carrier exists and is machine-written | the SEEN second on this row; whether a SEEN preceded the release-window READY |
| E8 | Landed squash | `e5aae85312dd9f833725ba25b02a52fca228915e`, parent `2509cec` (git32, row t_261212170052410218), child `029d793` (git34, row t_261212181557a0dbc6), tree `c4a98bb0`, author == committer = landing bot, both 19:10:32Z, 1 file +145, blob `5734aa1d` == blob at HEAD, `git diff e5aae85 HEAD` on the file = 0 lines | M | exactly what landed, its identity, and that the vehicle persists byte-for-byte after landing | the builder head it squashed (lander-rewritten; the pushed commit is invisible in every clone) |
| E9 | Content change in the release window | round-3 head +263 lines (S, two worktrees) vs landed blob +145 lines (M, blob `5734aa1d`): different line counts, so not the same bytes; the commit that introduced `5734aa1d` is `e5aae85` itself in-clone and unresolvable before it | M + S | the payload was re-created between the last no-release reading (2026-12-12T17:26:36Z) and the squash — the +263 content the HELP followed never landed | who wrote the +145 version, when, from which commit; whether the change was the seat's repair or a lead re-pass (both fit: the vehicle's own FIX-style self-corrections are absent) |
| E10 | LANDED note | sha `e5aae85`, at 2026-12-12T19:13:39Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E11 | Flip lag | squash 19:10:32Z -> LANDED 19:13:39Z = 187 s (3m07s), equals the wave-216 relayed median (git23: n=19, median 187 s, mean 188.47 s) | M + B | the row's flip leg sat exactly at the drain median once released | the READY second the lag is usually measured from |
| E12 | READY -> LANDED | band [187 s, 6423 s] (1h47m03s wide): floor = squash->flip (mechanism floor); ceiling = last no-release reading 2026-12-12T17:26:36Z -> flip | M + B + S | a hard floor and a defensible ceiling, both named | any point value: the release instant, READY instant and READY sha are all hub-side |
| E13 | First-try / FIX | NOT first-try, bounded positive on three independent signals: round-3 FIX commit (E4), HELP-blocked 25m34s after it (E5), release-window rework changing the payload (E9) | M + S + B | the row carries at least a round-3-FIX history plus a rework; the land gate's send-back shape explains the block, one push does not | the exact FIX count (rounds 1-2 and any post-HELP FIX are NIC); whether the release was a DECIDED+re-pass (git36 shape) or a seat repair+fresh READY (git4 shape) |
| E14 | Age | filed -> LANDED = 147079 s = 40h51m19s; the drain's oldest (git23: max 147079 s, spread 42.7x, median 7586 s) | D + B | the row's total age and its rank in the drain | the seat effort inside it: 94.5% of the age is the blocked clock, not work |
| E15 | Blocked span | HELP 2026-12-11T04:36:33Z -> LANDED = 139026 s = 38h37m06s = 94.5% of the age; last no-release reading 132603 s (36h50m03s) after the HELP | S + B | how much of the age was the block, bounded at both ends | the ground kind (E5) and the release trigger |
| E16 | Batch position | #9/10 in pass-1 commit order (`1e04f00..029d793` = 10, this run); #9/25 in the wave at git23's freeze; #28/36 in this clone's drain at this freeze (later landings appended) | M + D + B | both clocks agree on the pass-1 rank | pass membership rule (not in this clone's landing code — NIC) |
| E17 | Cohort release | brief: HELP7-released rows landed except git13 (still todo/claimed-silent); this row is the fill24 row of the 7-row HELP cohort blocked since 2026-12-11T11:28Z (git5 table: git5/6/13/21/28/29/41) | B + S | the release was a population event, not a per-seat repair | which cohort row triggered it; the per-row ground reads |
| E18 | Stand-down | `studies/git41-wave216-landing-1212.md` absent before this edit; `git log --all -- <path>` = 0 lines | M | no row landed this slug first, so nothing is stood down | — |

Derived intervals (all recomputed this run with stdlib `datetime`; tiers as above):
filing -> round-3 commit = 6519 s (1h48m39s); filing -> first HELP = 8053 s (2h14m13s, 5.5%
of the age); HELP -> last no-release reading 2026-12-12T17:26:36Z = 132603 s (36h50m03s);
release+queue window = 6236 s (1h43m56s); squash -> LANDED = 187 s (3m07s); cohort
blocked-since 2026-12-11T11:28Z -> LANDED = 114339 s (31h45m39s).

### Age decomposition (legs measured or bounded, tier per leg)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| pre-round-3 work: filed -> `e71b1ae` 04:10:59Z | **6519** (1h48m39s) | 4.4% | D + S |
| block onset: `e71b1ae` -> first HELP 04:36:33Z | **1534** (25m34s) | 1.0% | S |
| HELP-blocked: first HELP -> last no-release reading 17:26:36Z | **132603** (36h50m03s) | 90.2% | S |
| release + queue: last no-release reading -> squash 19:10:32Z | **6236** (1h43m56s) | 4.2% | M + B (window bounded by E12's ceiling) |
| flip: squash -> LANDED note 19:13:39Z | **187** (3m07s) | 0.1% | M + B |
| total: filed -> LANDED | **147079** (40h51m19s) | 100% | D + B |

The queue leg contains the release decision, the rework, the re-push and the READY; no
in-tree measurement separates them, so the decomposition states the window, not points.

## The wave-216 drain, pass 1 (this row's batch, cross-checked)

`git rev-list --first-parent 1e04f00..029d793` = **10** commits (M, this run), one file each,
all lander squashes with parent linkage unbroken from the feed `1e04f00` (18:40:28Z); pass 2's
first commit `8794594` has parent `029d793`, pass 1's last landing (M), so no feed commit sits
between the passes. This row sits 9th of the 10; the relayed pass-1 flip lags run 169-190 s
(min git35 169, max git34 190; this row 187 s).

| Pos | Seat | Row id | Squash | Squash (M, Z) | done_at (B, Z) | Flip lag (s) | Row age (s) |
|---:|---|---|---|---|---|---:|---:|
| 1 | git35 | t_261212172216075499 | 0cb2b2e | 19:10:08 | 19:12:57 | 169 | 6641 (1h50m41s) |
| 2 | git25 | t_2612121700482cb4f1 | 22f5a1d | 19:10:12 | 19:13:06 | 174 | 7938 (2h12m18s) |
| 3 | git50 | t_261212173419380b6a | 474470d | 19:10:14 | 19:13:10 | 176 | 5931 (1h38m51s) |
| 4 | git47 | t_26121218155952a8a5 | cca7aaf | 19:10:16 | 19:13:24 | 188 | 3445 (57m25s) |
| 5 | git46 | t_261212170100a9f786 | 29fded9 | 19:10:18 | 19:13:28 | 190 | 7948 (2h12m28s) |
| 6 | git33 | t_2612121722153b1941 | 06e42b8 | 19:10:25 | 19:13:30 | 185 | 6675 (1h51m15s) |
| 7 | git22 | t_2612121703512fd3b9 | 463ffa0 | 19:10:27 | 19:13:33 | 186 | 7782 (2h09m42s) |
| 8 | git32 | t_261212170052410218 | 2509cec | 19:10:29 | 19:13:36 | 187 | 7964 (2h12m44s) |
| **9** | **git41 (this seat)** | **t_26121102222091a7de** | **e5aae85** | **19:10:32** | **19:13:39** | **187** | **147079 (40h51m19s)** |
| 10 | git34 | t_261212181557a0dbc6 | 029d793 | 19:10:38 | 19:13:43 | 185 | 3466 (57m46s) |

Squash stamps and flip lags re-measured this run (M+B); ages are tier D filing to tier B flip.
The pass-1 study-class ages run 5931-7964 s except this row's 147079 s — a 18.5x outlier inside
one 46 s flip window, entirely blocked-clock (E15), while the two rule rows (git47, git34) age
3445-3466 s. Cross-check: git23's drain table (`studies/git23-wave216-landing-1212.md:191`)
carries the identical row (`e5aae85` 19:10:32, 19:13:39, 187, 147079) from an independent
worktree; both cuts agree with zero arithmetic difference.

## Blocked-row history (the frozen readings this row's landing closes)

Each reading below is an in-tree study of this seat at its own freeze; durations recomputed
this run from the first HELP 2026-12-11T04:36:33Z.

| Reading (file:line) | Freeze instant | Duration from first HELP | Status at that freeze |
|---|---|---:|---|
| `tests/test_own_help_grounds_1210.py:86-90` | 2026-12-11T04:44:50Z (cycle-64 recount, S) | 497 s (8m17s) | HELP-blocked, 5 of 47 rows; ground text never committed |
| `studies/git41-round2-recovery-1212.md:143-155` | 2026-12-12T02:24:04Z probe (S) | 78451 s (21.79 h) | still blocked, one of the 7 HELP rows |
| `studies/git41-pool-health-blocked-row-triage-1212.md:34-35` | 2026-12-12T10:24:31Z (cycle 168, S) | 107278 s (29h47m58s) | still blocked, seat zero-open, open fell to 11 |
| `studies/git41-wave175-landing-1212.md:168-187` | 2026-12-12T11:46:38Z probe (S) | 112205 s (31.17 h) | still blocked, 7-row cohort intact |
| `studies/git41-wave186-landing-1212.md:30-33,253-272` | 2026-12-12T17:26:36Z (S) | 132451 s (36h47m31s) | last no-release reading; branch head `e71b1ae` +263 measured, not an ancestor of HEAD |

Between the 17:26:36Z reading and the 19:10:32Z squash the row was released, reworked
(+263 -> +145) and re-pushed; the 24 h clock half of the needs_lead ladder (2026-12-12T04:36:33Z)
passed while the ground kind stayed unknown, and no in-tree evidence shows it firing — the
ladder counts only kinds 3-5 (`studies/git16-help-escalation-threshold-1210.md:16,24`).

## Findings

**F1 — The readiness half of this row's chain does not exist in any clone, and that is the
finding.** The lander rewrites the pushed head into the squash (E8), and the row branch is the
only other copy of the readiness half. For this row that copy is unreadable everywhere: this
clone holds no ref and not even the object (`git cat-file -t e71b1ae` fails; its burst ref set
was last fetched ~11:31Z-11:40Z on 2026-12-12, bounded by the newest burst tip 11:31:42Z), and
the two sibling worktrees that did measure the branch (wave186 at 17:26:36Z; git31 at its
freeze after 20:40:25Z) both show the same stale round-3 head `e71b1ae` +263 lines — never the
+145 bytes that landed. The release-window push therefore postdates every clone's ref set, so
the READY sha, the READY instant and the release trigger are NIC in every in-tree measurement
(E6, E9, E12). Contrast F1 of `studies/git23-wave216-landing-1212.md`: git23's row branch
survived because the prune deletes only merged branches while a lander-rewritten row branch is
never merged; for this row no clone ever held the post-release tip, so the survival rule never
had anything to keep.

**F2 — The payload was re-created inside the release window: +263 lines at the round-3 head,
+145 at the squash, and no commit between them resolves anywhere.** Two independent sibling
worktrees measured `e71b1ae` adding `studies/evidence-url-forms-1210.md` at 263 lines
(`studies/git41-wave186-landing-1212.md:255-260`; `studies/git31-wave216-landing-1212.md:275`
"1 commit off main", head 04:10:59Z, no follow-up). The squash carries the same path at 145
lines (M, numstat, blob `5734aa1d`). Different line counts on the same path prove different
bytes; the blob's only in-clone parent is the squash itself. The seat's standard
content-equivalence test (squash blob == branch-head blob, `studies/git41-wave186-landing-1212.md`
PLAN step 5) therefore fails against every available measurement — not because content was lost,
but because the true source commit was never fetchable to any clone that measured.

**F3 — The row was not first-try, and the bounded positive is sharper than the usual absence
negative.** Three signals, each on its own tier: the round-3 FIX commit (E4, S, ground unnamed
in subject, "outside-FILES" shape per the seat's cycle-168 reading), the HELP-block 25m34s
later (E5), and the release-window rework (E9). Exactly one landing squash names the row (M,
`--all` history of the vehicle = 1 commit) and the brief relays no post-landing FIX. So the
landing itself was first-try-in-the-FIX-sense while the row's history was not: the FIX work all
predates the landing, inside the block.

**F4 — The gate's shape explains the block exactly, and the release window is where the gate
was satisfied.** The coded gate holds a row unless the newest READY has a SEEN before it, no
FIX after it, and its sha matches the head (`superleader/land_gate.py:110-159`; note kinds
READY/LANDED/SEEN/FIX only, `superleader/ready_note.py:96-104`; HELP is an ask, never a gate
state). The round-3 FIX at 04:10:59Z invalidated the pre-FIX READY (K05), so the row needed a
fresh READY answering the FIX before it was landable again; the 36h50m03s between the HELP and
the last no-release reading is consistent with no such READY standing, and the 1h43m56s release
window is the only place a fresh READY could have been posted. Both release shapes fit the
measurement (DECIDED + re-pass as git36 in `studies/help-release-outcomes-1210.md:22-33`, or a
seat repair + fresh READY as git4), so neither is asserted.

**F5 — The landed vehicle carries two attribution defects, and the coded gate passed it
anyway.** The vehicle's header line 3 reads `Row: t_261211002451950901` — which in-tree is
git45's row (`studies/done-taxonomy-1210.md:3`; `tests/test_drain_evidence_forms_1210.py:181`,
squash `5c57765` 02:30:12Z) — and its E7 repeats it as "(this row)". The squash subject and
this brief name `t_26121102222091a7de`. No test in-tree asserts a vehicle's header row id
against the landing subject's row id (measured this run: `grep -rl` for such an assertion over
`tests/` = 0; tests embed study headers as fixtures, never as landing checks). The
vehicle's CHECK section also carries an unfilled suite line (`-> [baseline before edit,
recorded by row's checker]`, its line 138). The gate reads note kinds and shas, not vehicle
prose, so both defects shipped. Exam class 4 is the honest label: a study that cites another
row's id as its own is a citation fault, and nothing in the pipeline catches it.

**F6 — Once released, the row flowed at the drain median; the entire anomaly was the blocked
clock.** Flip lag 187 s equals the pass-1 median band (169-190 s) and the wave median (187 s,
n=19); batch position #9/10 matches both clocks; the age outlier (147079 s vs the pass-1
study-class 5931-7964 s) is 94.5% blocked span (E15). A pooled land-rate report would read this
row as a 40h51m19s seat failure when the seat-side legs (pre-round-3 work + flip) total 6706 s
(4.6% of the age).

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19 brief (t_261212193031939929): git41 allocation done 19:13:39Z "HELP7-released row"; waves 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z; leader probe 2026-12-12T19:27:43Z OPEN=0 each of the 19 allocated seats; "restores open >=50 and every-seat >=1"; scoped landed >=948 (cycle216); BURST mirror-404 claimed-stuck; HELP7-released git13 still todo/claimed-silent; per-study sizing 15-60 min | 2026-12-12 | data (0d) | E10, E16, E17; other-open-rows |
| S2 | Landed squash `e5aae85312dd9f833725ba25b02a52fca228915e` (`git show -s`/`--stat`/`--numstat`/`rev-parse`/`merge-base`/`diff`, this session): parent `2509cec`, child `029d793`, tree `c4a98bb0`, author == committer = landing bot 19:10:32Z, 1 file `studies/evidence-url-forms-1210.md` +145, blob `5734aa1d` == HEAD blob | 2026-12-12T19:10:32Z | tool/git (0d) | E8-E9; F2 |
| S3 | Branch-state measurement, this session: `for-each-ref` 0 hits for the row's branch (local and origin); `git cat-file -t e71b1ae` = not a valid object; newest burst ref tip 2026-12-12T11:31:42Z (`t_26121210371575954c`); worktree reflog created/reset 2026-12-12T20:46:44Z; HEAD `6f0e39b` committer 20:40:25Z | 2026-12-12 | tool/git (0d) | E3, E6; F1 |
| S4 | Sibling-worktree measurement of the row branch: `e71b1ae` 2026-12-11T04:10:59Z on `origin/burst/t_26121102222091a7de`, 1 file +263, not an ancestor of HEAD at the 17:26:36Z freeze | 2026-12-12T17:26:36Z | tool (0d, in-tree) | E4, E9; F1, F2 (`studies/git41-wave186-landing-1212.md:255-260,336`) |
| S5 | Sibling-worktree branch table: git41 row branch head `e71b1ae` 04:10:59Z, 1 commit off main, no follow-up after the READY-sha commit; 8 of 19 wave-216 branches still had refs in that clone | 2026-12-12 | tool (0d, in-tree) | E4, E9; F1 (`studies/git31-wave216-landing-1212.md:275`) |
| S6 | Own-row HELP evidence: first HELP 2026-12-11T04:36:33Z after the post-mirror READY wave; git21 READY 04:16:32Z -> HELP 04:22:32Z -> repeat 04:36:38Z (5 s apart); cycle-64 recount 04:44:50Z (5 of 47 HELP-blocked); wave lands 04:24:27Z-04:24:33Z did not hold the row | 2026-12-11 | tool (60d) | E5; F4 (`tests/test_own_help_grounds_1210.py:52,58,86-90,236-249`) |
| S7 | Round-3 commit carrier: git41 `t_26121102222091a7de` round-3 `e71b1ae` 04:10:59Z, ground unnamed in subject, not in HEAD at that scan | 2026-12-11 | tool (60d) | E4; F3 (`studies/fix-wave-triage-1210.md:172`) |
| S8 | Release order for this row: first read the newest notes and quote the ground + gate triple, then the `files_of` recompute, then DECIDED + re-pass or seat repair + fresh READY; a same-sha re-push is not release evidence | 2026-12-11 | tool (60d) | F4 (`studies/own-help-blocked-update-1210.md:373,395-411`) |
| S9 | Blocked-row frozen readings and durations: 21.79 h at 2026-12-12T02:24:04Z, 29h47m58s at 10:24:31Z, 31.17 h at 11:46:38Z, 33.12/33.14 h at the 13:44Z probe, 36h47m31s at 17:26:36Z; `files_of` prose -> `['One']`, seat-prefixed -> `['git41']` | 2026-12-12 | tool (60d) | E15, history table (`studies/git41-round2-recovery-1212.md:143-155`; `studies/git41-pool-health-blocked-row-triage-1212.md:34-35,39`; `studies/git41-wave175-landing-1212.md:168-187`; `studies/git41-wave186-landing-1212.md:30-33`) |
| S10 | HELP7 cohort tables: 7 rows (git5/6/13/21/28/29/41) blocked since 2026-12-11T11:28Z, git41's row among them by row id | 2026-12-12 | tool (60d) | E17 (`studies/git5-pool-health-blocked-row-triage-1212.md:92-98`; `studies/git50-pool-health-report-chain-1212.md:119-127`) |
| S11 | Independent wave-216 drain cut: identical row for git41 (`e5aae85` 19:10:32Z, done 19:13:39Z, lag 187, age 147079 s = 40h51m19s, filed 2026-12-11T02:22:20Z); relayed lag n=19 median 187 s; ages 3445-147079 s, spread 42.7x; pass-1 span 30 s, flips 46 s | 2026-12-12 | tool (0d, in-tree) | E2, E11, E14, E16; batch table (`studies/git23-wave216-landing-1212.md:191,209-224`) |
| S12 | Push-path and gate code read: `notes_of` drops the event `at` (`burst/supervisor.py:102-106`); `SEEN:` + `READY <branch> <sha12>` posted by the push path, sha from `git rev-parse HEAD` (`:535-538`); gate decides on newest READY + SEEN-before + no-FIX-after + sha prefix (`superleader/land_gate.py:110-159`); note kinds READY/LANDED/SEEN/FIX only (`superleader/ready_note.py:96-104`) | 2026-12-12 (read this run) | tool (0d) | E6-E7; F4 |
| S13 | Drain replay this session: `git rev-list --first-parent 1e04f00..029d793` = 10 (pass 1); `1e04f00..HEAD` = 36 at this freeze (25 at git23's 19:58:34Z freeze); pass-2 first commit `8794594`'s parent is pass 1's last landing; vehicle history in `--all` = 1 commit | 2026-12-12 | tool/git (0d) | E16; F3 |
| S14 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | E2, E14; every age |
| S15 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds, reference from the study date) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |

Dated tally: S1-S15 = 15 dated sources, all inside their 60-day tool/data or 2-year method
class at the 2026-12-12 reference. Proven math (not counted as sources): duration arithmetic,
shares, the 18.5x in-pass outlier ratio, the 94.5% blocked share, medians.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's wave-186 cut): **G** = moves the
goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** = measurability
created, or a wrong number prevented, on the next similar wave; **D** = decidable from records
that exist today; **C** = cost (5 = smallest); **N** = not an unchanged repeat of a prior cut's
ask (S02: an ask that failed 3+ wakes with no new evidence is re-formed, 5 = re-formed).
Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **A HELP7 release must republish a fetchable sha and a fresh READY note on the row, and the audit clone must re-fetch the row branch at freeze.** The release push postdates every clone's ref set (F1: two fill19 worktrees fetched ~19:31Z both hold the stale round-3 head; the +145 bytes are unreadable everywhere), and the hub note drops the `at` (`burst/supervisor.py:102-106`), so the readiness half survives only if the release writes it somewhere a fetch reaches: a re-pushed branch tip plus the READY note's sha, with the audit side running `git fetch origin 'refs/burst/*:refs/remotes/origin/burst/*'` before declaring any READY leg NIC. | 4 | 5 | 5 | 4 | 5 | **23** |
| 2 | **Assert the vehicle's own row id against the landing subject's row id — red first.** The landed vehicle names git45's row id as its own in the header and in E7 (F5), and no test in-tree checks that pairing, so the citation fault shipped. Red test: synthesise a vehicle whose header row id differs from the squash subject's row id and fail it through the existing parse path (`superleader/ready_note.py` spellings; `tests/test_own_help_grounds_1210.py` embeds headers as fixtures, never checks them); then green. One gate leg, no new module. | 4 | 5 | 4 | 4 | 5 | **22** |
| 3 | **Report released-row ages split from cohort ages; a blocked row's age is the block, not the seat.** 94.5% of this row's 40h51m19s is the HELP clock (F6) while its seat-side legs total 6706 s; a pooled land rate reads this as a seat failure and the drain's 42.7x age spread as seat variance. Split the age report at the block boundary (first HELP -> last no-release reading) in every landing study that audits a released row. | 3 | 4 | 5 | 5 | 4 | **21** |
| 4 | **Keep the branch survival rule universal, and say what happens when it has nothing to keep.** git23's lesson 1 keeps unmerged row branches because the prune deletes merged-only; this row shows the complementary case — the branch exists but every clone's ref set predates the last push, so the rule alone does not make the leg measurable. Pair the guard with lesson 1's re-fetch step and name the fetch-window bound in the study, as this file does in Freeze times. | 3 | 4 | 4 | 5 | 4 | **20** |
| 5 | **Treat the 24 h clock half of the needs_lead ladder as a stock measure, not a per-seat-claim measure.** The 24 h point (2026-12-12T04:36:33Z) passed with the ground kind unknown and no in-tree evidence of the ladder firing; the seven-frozen-readings table is what eventually surfaced the row. Publish the blocked stock's oldest age per cycle so a 36h50m03s HELP row is visible without waiting for a seat census. | 3 | 3 | 3 | 4 | 4 | **17** |

**Winner: lesson 1 first — a HELP7 release republishes a fetchable sha and a fresh READY note
on the row, and the audit clone re-fetches the row branch at freeze.**
First executable step: (a) on the release path (lead-side prose, no code): when a HELP7 row is
released, re-push the row branch (or post the row_sha on the row note) and post a fresh READY
naming the new head, so the readiness half lands in a fetchable place instead of only on the
hub; (b) in every landing study's Freeze-times block, run
`git fetch origin 'refs/burst/*:refs/remotes/origin/burst/*'` and record the fetch instant and
the newest burst tip, so "NIC" is a measured bound and not a guess (this file's S3 is the
template); (c) lesson 2's red test belongs to the next burst code row — the header row-id
assertion is the durable fix for the citation fault F5 measured here, and it is small enough
to land beside the next gate change.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill19 brief, cited at the 2026-12-12T19:27:43Z probe and never re-measured:
BURST rows are mirror-404 claimed-stuck with mirrors arriving (this row's brief was readable,
so the BRIEF-MIRROR wait never triggered); HELP7-released rows have git13 still
todo/claimed-silent with pickup pending, the others landed (this row is one of the landed
ones); scoped landed >=948 (cycle216); the fill19 wave restores open >=50 and every-seat >=1.
None of these is this row's work and none is re-counted here.

## Risks

- Hub instants (the LANDED `done_at` 19:13:39Z, the probe, the waves, other-open-rows, the
  "HELP7-released" label) are brief-relayed, not read from a live board this run; the LANDED
  sha is the only git-side instant of the note pair.
- The audited row's readiness half (claim instant, SEEN instant, READY at/by/sha, release
  trigger, FIX count beyond round 3) is NIC in every in-tree measurement; E6/E12 state bounds,
  never points, and no ground or HELP text is quoted because none is committed (grep = 0).
- The release-window ceiling (6423 s) rests on the last no-release reading
  (2026-12-12T17:26:36Z, sibling worktree); a release before that instant would widen the
  band, so the band is a bound, not a distribution.
- The +263 line count for `e71b1ae` is a sibling-worktree measurement (S4/S5); this clone
  holds neither the object nor the ref, so the content comparison in F2 rests on two
  independent siblings plus this run's numstat.
- The drain-position cross-check (S11) is another seat's study of the same commits; where it
  and this file agree (row 9/10, 187 s, 147079 s) the agreement is stated, not hidden.
- Branch-state conclusions are bounded by this clone's fetch window (~11:31Z-11:40Z for burst
  refs, 20:46:44Z for main); "absent in this clone" is never asserted as "absent on origin".
- The pre-existing harness edit to `opencode.json` (seat config only, present before this
  row's first edit and identical at every read this session) is not this row's work and is
  left unstaged; `git status --porcelain` after this row's commit shows it unstaged plus
  nothing of mine.

## FILES

studies/git41-wave216-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave216-landing-1212.md` (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave216-landing-1212.md` (expected exit 0, no STALE line).
- Full suite: `python3 -m pytest -q` (this study adds no code; expected baseline green).
- Scope: `git status --porcelain` shows only this studies file added (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave216-landing-1212.md`
  -> **54**, exit 0 (>= 5 satisfied, Done-when 1; measured on the committed file
  2026-12-12T21:42:25Z and re-measured after the committed-state re-run bullet was added,
  2026-12-12T21:46Z this session — the count was 49 before the READY and CHECK-output
  sections were appended, and the value pasted here is the final file's).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave216-landing-1212.md`
  -> exit 0, no STALE line, verbatim: `studies/git41-wave216-landing-1212.md: dated=25
  oldest=2026-12-10 reference=2026-12-12` (measured 2026-12-12T21:39:14Z, this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 68.85s
  (0:01:08)**, exit 0 (checker sub-agent run 2026-12-12T21:40:12Z-21:41:22Z, verbatim last line;
  this study adds no code, so the result is the baseline suite).
- Full suite re-run on the committed state (HEAD `fdba7db` + the restated-READY edit):
  `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 64.80s (0:01:04)**, exit
  0 (checker sub-agent run 2026-12-12T21:42:58Z-21:44:04Z, verbatim; this study adds no code,
  so both runs report the baseline suite).
- `git status --porcelain` read beside the suite run (verbatim): ` M opencode.json` (the
  pre-existing harness seat-config edit, left unstaged per the seat precedent and named in
  Risks) plus `?? studies/git41-wave216-landing-1212.md` (this row's only added file).

## READY

READY: branch `burst/t_261212193031939929`; sha `fdba7db` — the commit that first added this
file alone (1 file +300; this later commit on the same row restates that sha here, so this one
is not its tip). The audited row's own READY leg is the one this study could not measure
(E6/E12): no clone holds the release-window push, which is why lesson 1 ranks first.