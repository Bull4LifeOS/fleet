# git25 wave250 landing 1212: audited row t_26121302010230ddd5 done 02:12:41Z — commit->hub 128 s, READY->LANDED bounded [128, 699] s (SL-E E-c6)

Study date: 2026-12-13

Slug: `git25-wave250-landing-1212` · Seat: git25 · Allocation row: `t_261213022409251381` (SL-GOAL fill4e, cycle250 replacement; filed 2026-12-13T02:24:09Z by row-id decode) · Subject row: `t_26121302010230ddd5` (SL-E E-c6 finish-line-endpoint; filed 2026-12-13T02:01:02Z by row-id decode; hub done 2026-12-13T02:12:41Z per this row's brief allocation) · Landed sha: `cf4b68bb44289766fe243eec02c1ec161a0928ae` (git-measured this run; ancestor of HEAD and of `main` at this freeze)

FILES: studies/git25-wave250-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git25-wave250-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git25-wave250-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. The same lander pass landed the other three
fill4e subjects (`caa9d065` git35, `8bd62269` git27, `f529df76` git33) under separate slugs (E9).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/` -> only `study_freshness_check.py`, so `tools/test_study_door.py` is
absent, the same absence recorded in-tree at `studies/git21-wave246-landing-1212.md:17`.
Per that precedent the note ships inside the deliverable and the operative checks are the brief
CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git25-wave250-landing-1212.md` auditing seat git25's just-landed
  row `t_26121302010230ddd5` (done 02:12:41Z, zeroing the seat; leader probes 02:19:39Z +
  02:21:51Z OPEN=0): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down
  measured; evidence table with row ids + timestamps + LANDED sha; only this file committed;
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/NIC), freeze-times block, blob-equality
  proof and scored ranked lessons come from the same-file predecessor
  `studies/git21-wave246-landing-1212.md` (2026-12-13 in this tree). The gaps only this file
  fills: (1) this allocation quotes SEEN+READY seconds for the git33/git35 neighbours
  (01:27:46Z / 01:27:22Z) but none for git25/git27, so READY->LANDED here is a labelled bound,
  not a measurement — borrowing a neighbour's READY would invent a number; (2) the subject landed
  as the second commit of a four-commit lander pass (commit stamps span 12 s, hub lags 124–128 s
  each), a pass-level leg no per-row split may absorb; (3) unlike the four rewordings before it,
  this C6 row changed zero rule words — its payload is the STUDY-note renewal plus pin-test
  fragments, with a mutation-red proof I re-ran outside the worktree this run.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z). Git: landed commit
  `cf4b68bb44289766fe243eec02c1ec161a0928ae` (author == committer, 2026-12-13T02:10:33Z; parent
  `caa9d065dd78f84b8e23e11a65837ca05246be3e`; 2 files +30/-34; both blobs equal at cf4/HEAD/main,
  no later commit touches either path; ancestor of HEAD and `main`, 40 commits behind HEAD;
  exactly one commit in `--all` names the subject row id). Pin test green in-tree this run
  (5 passed); mutated copy outside the worktree (`, an install` removed from rule 14 and its
  checklist line only): 2 failed, 3 passed. Brief relays (tier B): hub done 02:12:41Z; leader
  zero-open probes 02:19:39Z + 02:21:51Z, OPEN=0 each; scoped landed >=1103 (cycle250). No
  claim/BURST-404, BRIEF-MIRROR, AGENT-PULSE, SEEN or READY seconds/sha are quoted for this row
  in the allocation, so those legs are NIC (ordering only).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, parent chain,
  diff hunks, blob equality, single-commit negative for FIX); (3) decode both row ids and compute
  every leg with stdlib `datetime`, bounding READY->LANDED instead of inventing it; (4) price the
  four-commit pass position and the C6 recurrence on the same file; (5) re-run the builder's
  mutation-red proof on a copy outside the worktree; (6) score the ranked fleet lessons;
  (7) run the brief CHECK, the freshness tool and the full suite; (8) commit only this file by
  explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence
  table carries row ids + timestamps + LANDED sha with READY->LANDED latency bounded and
  labelled; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git25's subject row `t_26121302010230ddd5` — the SL-E E-c6 row that closed the pin-test gap
on rule 14 of `skills/superleader/references/verification-landing.md` — was flipped done on the
hub at 2026-12-13T02:12:41Z, zeroing the seat (leader probes 02:19:39Z and 02:21:51Z, OPEN=0
each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX
round, and what does the cycle say about the lander?

Answer: The landed content is stable on `main` (commit `cf4b68bb44289766fe243eec02c1ec161a0928ae`,
ancestor of HEAD and of `main`, both payload blobs equal at all three refs). READY->LANDED is
**not directly measurable for this row**: the allocation quotes no READY at/by/sha for git25, so
it is bounded to [128, 699] s (assumption-labelled, E5/E7) with the git-anchored commit->hub leg
at 128 s. First-try is a bounded negative for FIX at row level (one commit names the row, no FIX
in the brief chain) — but at lesson level this is the 20th C6-subject commit on the same file in
`--all`, and the two must not be pooled. The row landed second in a four-commit lander pass:
commit stamps span 12 s (02:10:31Z–02:10:43Z), hub flips span 9 s, and every row's commit->hub
lag sits in 124–128 s — pass cadence, not per-row work.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:01:02Z (D, row-id decode `t_26121302010230ddd5`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line -> READY at/by/sha: no seconds or sha quoted for this row in the allocation (B ordering only, NIC seconds)
- Landed commit `cf4b68bb`: 2026-12-13T02:10:33Z (M; committer stamp `2026-12-12T21:10:33-05:00` converted to UTC)
- Subject hub LANDED note / `done_at`: 2026-12-13T02:12:41Z (B)
- Leader zero-open probes: 2026-12-13T02:19:39Z and 2026-12-13T02:21:51Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T02:24:09Z (D, row-id decode `t_261213022409251381`)
- This worktree HEAD: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z); wall freeze in §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode;
**P** = text present in a landed file in this clone; **NIC** = not in this clone / not quoted,
named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:01:02Z | D | The row existed by this instant | When git25 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN pytest line | no seconds quoted for this row | B/NIC | Ordering only | The SEEN line's text or instant (the git33/git35 SEEN+READY instants quoted beside it in the same allocation belong to those rows, not this one) |
| E5 | READY at/by/sha | no at/by/sha quoted for this row | B/NIC | READY->LANDED latency cannot be quoted as a measurement for this row; labelled bound only (E7) | READY instant, author, or sha; blob equivalence of any READY sha |
| E6 | Landed commit `cf4b68bb` | 2026-12-13T02:10:33Z; parent `caa9d065`; 2 files +30/-34; blobs `3da331f8…` (reference) and `aa280978…` (pin test) equal at cf4 == HEAD == `main` | M | The content `main` carries; ancestor of HEAD and of `main`; 40 commits behind HEAD; no later commit touches either payload path | The hub READY note's text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T02:12:41Z | B | Flip instant; commit->flip 128 s (derived M+B); READY->LANDED in [128, 699] s under the ordering assumption READY <= landed commit (the gate acts on the newest READY, `superleader/land_gate.py:134-137`) | READY->LANDED as a point value |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121302010230ddd5` = exactly 1 commit; no FIX in brief chain | M + B | Bounded negative: landed with no FIX round after READY at row level | Lesson-level novelty — see E12 recurrence |
| E9 | Pass neighbours in the same lander pass | git35 `caa9d065` 02:10:31Z, **git25 `cf4b68bb` 02:10:33Z**, git27 `8bd62269` 02:10:36Z, git33 `f529df76` 02:10:43Z (parent chain in that order); hub dones 02:12:38Z / 02:12:41Z / 02:12:44Z / 02:12:47Z | M + B | One pass landed four rows: commit stamps span 12 s, flips span 9 s, commit->hub lags 127/128/128/124 s; this row second (+2 s vs first commit) | Any of the four rows' individual READY->LANDED latencies (only git33/git35 READY instants are quoted, in their own allocation lines) |
| E10 | Zero-open probes + refill | probes 02:19:39Z + 02:21:51Z OPEN=0; this row filed 02:24:09Z | B + D | Seat zeroed; probes at +418 s / +550 s after the flip; refill filed +688 s after the flip, 138 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E11 | Payload shape + pin bite | reference diff = 1 hunk (STUDY note lines 1–38 -> 1–33 only; rule 14 text unchanged at `verification-landing.md:72-74`, checklist `:125`); pin test adds `"an install"` (`:112`) and `"install"` (`:130`); in-tree pin suite 5 passed this run; mutated copy (fragment removed from rule + checklist only) 2 failed, 3 passed | M + P | This row strengthened the pin and renewed the note; it did not reword the rule. The pin now goes red without the fragment (re-measured this run, mutation outside the worktree) | The builder's original red run as-run (its file was restored before the edit, per its note at `:17-19`) |
| E12 | C6 recurrence on the same file | 20 C6-subject commits touch `verification-landing.md` in `--all`; latest five: `ed41d45f` 2026-12-12T11:55:24Z, `eb4a6fcf` 14:25:42Z, `b517aa86` 18:40:13Z, `d70e0c04` 2026-12-13T01:25:22Z, `cf4b68bb` 02:10:33Z | M | Fifth C6 landing in 51309 s; `d70e0c04`->`cf4b68bb` gap 2711 s | Why the case kept being re-rowed (no FAIL/FIX note for the prior wordings is in this clone) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> landed commit | 02:01:02Z -> 02:10:33Z (2026-12-13) | **571** |
| landed commit -> hub LANDED | 02:10:33Z -> 02:12:41Z | **128** |
| filed -> LANDED (total) | 02:01:02Z -> 02:12:41Z | **699** |
| READY->LANDED (bounded, E5/E7) | READY in [filed, commit] -> hub LANDED | **[128, 699]** |
| pass: git35 commit -> this commit | 02:10:31Z -> 02:10:33Z | **2** |
| pass: first commit -> last commit (git33) | 02:10:31Z -> 02:10:43Z | **12** |
| pass: first hub done -> this hub done | 02:12:38Z -> 02:12:41Z | **3** |
| pass: commit->hub lags (git35/git25/git27/git33) | per row | **127 / 128 / 128 / 124** |
| neighbours only: READY -> hub LANDED (B) | git35 01:27:22Z -> 02:12:38Z; git33 01:27:46Z -> 02:12:47Z | **2716 / 2701** |
| prev C6 `d70e0c04` -> this commit | 01:25:22Z -> 02:10:33Z (2026-12-13) | **2711** |
| LANDED -> probe 1 / probe 2 | 02:12:41Z -> 02:19:39Z / 02:21:51Z | **418 / 550** |
| probe 2 -> this row filed | 02:21:51Z -> 02:24:09Z | **138** |
| LANDED -> this row filed | 02:12:41Z -> 02:24:09Z | **688** |

commit->hub is 128 / 699 = 18.3% of filed->LANDED, and its near-equality across the pass
(124–128 s, cf. 130 s for the wave246 pass's `d70e0c04` leg in `studies/git21-wave246-landing-1212.md:57`)
marks it as pass bookkeeping cadence. The rest of the row's life (claim, build, READY,
queue-for-pass) has NIC interior seconds (E2–E5) — the honest statement is the bound, not a
split invented from the neighbours. Note the neighbours' quoted READY->LANDED legs (2701/2716 s)
are ~4x this row's whole filed->LANDED span (699 s), which is exactly why borrowing them would
fabricate a number larger than the row's entire life.

## Findings

1. **PASS-EQUIV holds for both payload files: cf4 blob == HEAD blob == `main` blob** for
   `skills/superleader/references/verification-landing.md`
   (`3da331f85a46f19fa33c556dbc82ffe86bdf1124`) and for
   `tests/audit/test_verification_landing_c06.py` (`aa28097835b6e320898fe0b79f7da36984d16dcd`);
   `cf4b68bb` is an ancestor of HEAD and `main`, and no commit in `cf4b68bb..HEAD` touches either
   path, so what `main` carries is what this row landed (E6).

2. **The landed change renews the STUDY note and strengthens the pin; it rewords nothing.**
   The reference diff is a single hunk (the FIRST-GO note, lines 1–38 -> 1–33); rule 14 and its
   checklist line are byte-identical before and after (`verification-landing.md:72-74,125`).
   The test diff adds exactly the `"an install"` fragment to the rule assertion (`:112`) and
   `"install"` to the checklist matcher (`:130`). This is a different payload kind from the
   preceding `d70e0c04` (a one-line rule reword, E12) — the first C6 row in this run whose
   closure is a stronger check, not new wording (E11).

3. **The pin now bites, re-measured this run.** In-tree: `python3 -m pytest -q
   tests/audit/test_verification_landing_c06.py` -> 5 passed. On a copy outside the worktree with
   `, an install` removed from rule 14 and the checklist line only: 2 failed, 3 passed
   (`test_c06_rule_14_commands_finish_line_endpoint`,
   `test_c06_exactly_one_matching_quick_checklist_line`). The builder's note claims the same red
   shape pre-fix as a no-op (5 passed without the fragment); the post-fix red is now
   independently reproduced, so the DONE-10/10 line "failing without install and passing with
   it" (`verification-landing.md:26-30`) is verified, not relayed (E11).

4. **READY->LANDED latency is NIC for this row — the bound is the finding.** The allocation
   quotes SEEN+READY instants for git33 (01:27:46Z) and git35 (01:27:22Z) but nothing for
   git25/git27, and hub note seconds do not enter this clone (`burst/supervisor.py:102-106`
   drops `at`). Quoting 128 s (commit->hub) as READY->LANDED understates it by construction;
   borrowing a neighbour's READY would overshoot this row's entire 699 s life (2716 s legs).
   Labelled honestly: READY->LANDED in [128, 699] s, point value NIC (E5, E7).

5. **The lander landed this row in a batch pass, second of four, with a uniform hub lag.**
   Parent chain `caa9d065` (git35) -> `cf4b68bb` (git25) -> `8bd62269` (git27) -> `f529df76`
   (git33); commit stamps span 12 s, hub flips span 9 s, and commit->hub lags are
   127/128/128/124 s (wave246's pass showed 130 s). Within a pass, per-row differences of a few
   seconds measure pass position and bookkeeping cadence, not builder or lander speed (E9).

6. **First-try is a bounded negative at row level, recurrence at lesson level.** Exactly one
   commit in `--all` names `t_26121302010230ddd5` and the brief chain names no FIX note, so no
   FIX round after READY (consistent with `superleader/land_gate.py:134-137` holding on a
   post-READY FIX). But 20 C6-subject commits touch the same file in `--all`, five of them in
   51309 s up to this one — "first-try" for the row must not be pooled into "the C6 rule landed
   first-try" (E8, E12). What separates this row from pure reword churn is F2/F3: a mutation-red
   proof, not a new sentence.

7. **Zero->refill is fast and measurable.** LANDED 02:12:41Z -> probe OPEN=0 at +418 s and
   +550 s -> this fill4e row filed at +688 s (138 s after probe 2). The probe->filing leg is the
   queue metric, independent of how long the subject row lived (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable
for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — quote READY at/by/sha for every seat an allocation names, or label it NIC; quote READY->LANDED only from that row's own READY.** This allocation quoted git33/git35 READY instants and none for git25/git27 in the same breath, so the honest git25 form is commit->hub 128 s (M+B) plus READY->LANDED in [128, 699] s (B, assumption-labelled). Borrowing a neighbour's READY would fabricate 2716 s for a row that lived 699 s filed->done (F4). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Price the pass-level commit->hub lag separately from row life.** Four rows: lags 127/128/128/124 s on 12 s of commit stamps; the wave246 pass: 130 s. Report pass lag and each row's offset in its pass (here +2 s) alongside any latency, or sweep waves will manufacture fake speed rankings from bookkeeping cadence (F5). | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **For a same-case recurrence row, require a mutation-red proof as DONE-WHEN.** This row's payload is the model: zero rule words changed, one fragment pinned, and removing it now fails 2 of 5 pin tests (re-measured, F3). A re-rowed rule whose DONE-WHEN names only new wording is reword churn priced as progress (F2, F6). | 5 | 4 | 5 | 4 | 5 | **23** |
| 4 | **Track probe->refill-filing as the zero-open queue metric.** Probes at +418 s/+550 s, refill filed 138 s after probe 2 (+688 s after LANDED) measure seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant (F7). | 3 | 5 | 5 | 4 | 3 | **20** |
| 5 | **Carry `at` through the note export when sub-minute latency matters.** `notes_of` (`burst/supervisor.py:102-106`) drops `at`, which is exactly why this row's hub-note seconds are NIC in the clone. One field kept would make READY->LANDED measurable in-clone for every future wave (F4). | 3 | 5 | 5 | 3 | 2 | **18** |

**Winner: lesson 1 first — quote READY at/by/sha per seat in the allocation (or label NIC);
READY->LANDED only from that row's own READY, else the anchored leg plus labelled bound.**
Lesson 2 ties on total (24) but loses the G tie-break. Lesson 1 costs nothing (the allocation
either quotes the READY or it doesn't), is decidable today from E5/E7, and kills the one
invented number this cycle was set up to produce. First executable step: the allocation template
carries a READY at/by/sha slot per seat; a study with an empty slot reports the bound, never a
borrowed instant.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age
named. Per `tools/study_freshness_check.py:30,73-77` the tool limit is 60 days from the
reference date; only dates under this heading are counted by that tool.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill4e brief allocation: git25 subject `t_26121302010230ddd5` done 02:12:41Z (SL-E E-c6 row); git33/git35 SEEN+READY 01:27:46Z / 01:27:22Z quoted for those rows only; probes 02:19:39Z + 02:21:51Z OPEN=0; scoped landed >=1103 (cycle250) | 2026-12-13 | data (0d) | E4, E5, E7, E9, E10 |
| S2 | Landed commit `cf4b68bb44289766fe243eec02c1ec161a0928ae` (`git show -s --format=fuller`, diff hunks, blob ids, `merge-base --is-ancestor`, single-commit grep this clone) | 2026-12-13 | tool/git (0d) | E6, E8, E11, F1, F2 |
| S3 | Pass neighbours `caa9d065dd78f84b8e23e11a65837ca05246be3e` (git35-wave247), `8bd62269b60953fddf46e06272d57655ab34189b` (git27 F-c13), `f529df768607d9a55d1edaf3ec3a93e12362cdba` (git33-wave247), same lander pass, parent chain | 2026-12-13 | tool/git (0d) | E9, F5 |
| S4 | Prior C6 landings on the same file: `d70e0c04` (git21), `b517aa86` (git2), `eb4a6fcf` (git11), `ed41d45f` (git3), `git log --all -- <path>` this run (20 C6-subject commits) | 2026-12-13 | tool/git (0d) | E12, F6 |
| S5 | Landed rule text and builder STUDY note, `skills/superleader/references/verification-landing.md:2-30,72-74,125` (exam-case C6, rule 14) | 2026-12-13 | tool (0d) | E11, F2, F3 |
| S6 | Pin test `tests/audit/test_verification_landing_c06.py:112,130` plus this run's replays: in-tree 5 passed; mutated copy (fragment removed from rule + checklist) 2 failed, 3 passed | 2026-12-13 | tool (0d) | E11, F2, F3 |
| S7 | `superleader/land_gate.py:134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E5, E7, E8 |
| S8 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering, lesson 5 |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S10 | `studies/git21-wave246-landing-1212.md` — same-file predecessor audit (tier discipline, blob proof, 130 s pass lag) (last commit 2026-12-13) | 2026-12-13 | tool (0d) | Method template, E12 context |
| S11 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and pass-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-09); S12 is proven math, named and excluded per the brief.

## FILES

studies/git25-wave250-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave250-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave250-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121302010230ddd5 --oneline` (1 line);
  `git rev-parse cf4b68bb:skills/superleader/references/verification-landing.md` ==
  `git rev-parse HEAD:skills/superleader/references/verification-landing.md` ==
  `git rev-parse main:skills/superleader/references/verification-landing.md` (and the same for
  `tests/audit/test_verification_landing_c06.py`); `git merge-base --is-ancestor cf4b68bb HEAD`
  and `--is-ancestor cf4b68bb main` (exit 0); scope via `git status --porcelain` and, after
  commit, `git show --stat --format='' HEAD` (1 file).

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:05:29Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave250-landing-1212.md
38
# >= 5 dated sources verified (count on the final file state)

$ python3 tools/study_freshness_check.py studies/git25-wave250-landing-1212.md
studies/git25-wave250-landing-1212.md: dated=23 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_26121302010230ddd5 --oneline
cf4b68b SL-E E-c6-finish-line-endpoint (burst agent git25, row t_26121302010230ddd5)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse cf4b68bb:skills/superleader/references/verification-landing.md ; git rev-parse HEAD:skills/superleader/references/verification-landing.md ; git rev-parse main:skills/superleader/references/verification-landing.md
3da331f85a46f19fa33c556dbc82ffe86bdf1124
3da331f85a46f19fa33c556dbc82ffe86bdf1124
3da331f85a46f19fa33c556dbc82ffe86bdf1124
# PASS-EQUIV on the reference file (F1); the pin-test blob aa28097835b6e320898fe0b79f7da36984d16dcd
# is likewise equal at cf4b68bb / HEAD / main; merge-base --is-ancestor HEAD and main both exit 0

$ python3 -m pytest -q tests/audit/test_verification_landing_c06.py
5 passed in 0.16s

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 215.79s (0:03:35)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213022409251381` @ `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (HEAD at
this row's freeze; this file is the only path committed for this row). Subject landed sha
`cf4b68bb44289766fe243eec02c1ec161a0928ae` (git-measured, ancestor of HEAD and of `main`,
both payload blobs equal). The pre-existing `opencode.json` modification (present before this
row's first edit, measured by `git status --porcelain` at freeze) is harness-written
environment config outside this row's brief; it is not staged — commit by explicit `studies/`
path only, so the committed scope is this one file.

## FILES

studies/git25-wave250-landing-1212.md (new — this file only)
