# git18 wave251 landing 1212: SL-A subject row t_26121302010015c850 done 2026-12-13T02:29:22Z — READY->LANDED is a bracket [178, 1702] s, not a point, because the fill22 allocation relays no SEEN+READY second for the three SL code seats (git5/git18/git28) while relaying one for all 19 study seats; position 8 of 22 in both orders on span difference -41 s

Study date: 2026-12-13
Slug: `git18-wave251-landing-1212` · Seat: git18 · This row: `t_261213023624d07444` (fill22, cycle251 replacement, filed 2026-12-13T02:36:24Z by row-id decode) · Subject row: `t_26121302010015c850` (SL-A A-c12 code row; hub done 2026-12-13T02:29:22Z per this row's fill22 brief) · Landed commit in clone: `a8822c4da4381b843ae5d0a747bf251c60fb02ef` (git-measured, on `main`, ancestor of HEAD at this freeze)
FILES: studies/git18-wave251-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`studies/git18-wave251-landing-1212.md` is absent from this worktree before this row's first write and absent from every commit (`git log --all --oneline -- studies/git18-wave251-landing-1212.md | wc -l` -> 0). The brief CHECK run before the first edit failed red on the absent file (`grep: ... No such file or directory`, exit 2) — the red state of Done-when 1. Sibling wave251 slugs landed concurrently on other branches during this run (measured: git12's branch tip `f496f7a` at 2026-12-13T03:04:14Z mentions the git12 subject row in its body); those are separate slugs and separate files, and they make body-grep row pairing unsafe (see cohort method below). No row landed this slug first, so this file is written. The pre-existing harness-written `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run: `ls tools/` holds `study_freshness_check.py` only (the named door test is absent, as recorded at `studies/git48-wave249-landing-1212.md:14`). The note is therefore written in-file ahead of the body, the pattern this seat's last cuts followed (`studies/git18-wave235-landing-1212.md:12-20`).

- **ASKS:** One new file `studies/git18-wave251-landing-1212.md` answering one question: seat git18's just-landed SL-A row `t_26121302010015c850` flipped done at 2026-12-13T02:29:22Z inside the burst_lander drain (commit window 2026-12-13T02:25:34Z-02:27:00Z, flip window 02:29:07Z-02:29:52Z) that zeroed twenty-two seats (leader probes 02:30:39Z + 02:33:20Z, OPEN=0 each). What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try vs FIX-rounds, its place in the cohort, and the ranked fleet lesson (first = do first)? Done-when: evidence table with row ids + timestamps + LANDED sha, >=5 dated sources, ranked conclusion, only this file committed, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green. Freeze times stated; never invent numbers.
- **BEST:** Extend, do not rebuild. Wave249's tail+dwell+flush decomposition and tier discipline (`studies/git48-wave249-landing-1212.md`, 2026-12-13) and this seat's point/bracket forms (`studies/git18-wave235-landing-1212.md`, 2026-12-13) carry the method. New here, measurable nowhere earlier: (a) the subject is an SL code row, not a study — its payload is the rule reword in `skills/superleader/references/cost-routing.md`, which carries a renewed STUDY note but no READY stanza and no CHECK-output section, so the audit re-runs the payload's pin test on the landed blob instead of re-reading a stanza; (b) the allocation-line split by row class — a SEEN+READY second relayed for 19 of 19 study seats and for 0 of 3 SL code seats — is what turns this cut's READY->LANDED into a bracket while its study siblings are points; (c) the twenty-two landed commits are one consecutive parent segment with no interleave, unlike wave249's 24-commit segment.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z), wall freeze `date -u` 2026-12-13T03:04:16Z. Subject landed commit `a8822c4` resolves, is an ancestor of HEAD, author == committer = B4L Fleet, parent `c3e952e` (git30), 1 file +8 -8, diff exactly `skills/superleader/references/cost-routing.md`, blob `55671d81` equal to HEAD's blob for that path. Body-grep for the subject row in `--all` returns exactly that one commit. The twenty-two allocated commits form the consecutive segment `13540f5..50e7c3a` (2026-12-13T02:25:34Z-02:27:00Z), each parent the previous commit, no interleaved commit. The pin test the payload names re-runs green on the landed blob this run (5 passed). Brief tier: subject done 02:29:22Z with no SEEN+READY second relayed; probes 02:30:39Z + 02:33:20Z OPEN=0 each; scoped landed >=1125 (cycle251).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and the twenty-two-commit parent segment (resolve, ancestor, subject, parent, diff, blob equality, single-commit negative for FIX), pairing by the segment's parent chain and the `(burst agent <seat>, row <id>)` subject form — never by body grep, which a concurrent sibling branch already falsifies this run; (3) decode filing and compute legs, spans, tail/dwell/flush and the READY bracket with stdlib `datetime`; (4) re-run the payload's pin test on the landed blob and grade the payload's STUDY note as A-tier text; (5) score the fleet lesson with criteria stated first, re-checking wave249's winner for adoption; (6) hand CHECK, freshness and the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK output (>= 5 dated sources, in class); evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED graded as a bracket with its bounds named, never pooled into a point; first-try stated as a bounded negative; cohort table complete 22/22 with the consecutive segment named; ranked conclusion with winner first; `git status` shows only this studies file added by this row (the pre-existing harness `opencode.json` modification is not staged); full suite green.

## Question

Seat git18's subject row `t_26121302010015c850` — the SL-A row that reworded rule 14 of `skills/superleader/references/cost-routing.md` ("a seat label is not proof that a model is free") — was flipped done on the hub at 2026-12-13T02:29:22Z, 8th of the twenty-two seats zeroed in this drain. What chain legs are repo-provable, what is READY->LANDED, was it first-try, where does it sit in the cohort, and what does the relay split by row class say the fleet should do first?

Answer: READY->LANDED is a **bracket [178, 1702] s**, not a point, because this brief relays no SEEN+READY second for git18 (nor for the other two SL code seats, git5 and git28) while relaying one for every study seat. The lower bound is the measured commit->done leg (178 s, lander commit 02:26:24Z -> flip 02:29:22Z); the upper bound is filed->done (1702 s). The landed commit (`a8822c4`) carries the bytes, blob-equal to HEAD, and the payload's pin test re-runs green on that blob this run. Position is 8 of 22 in both commit and flip order; the commit->done lag band 172-213 s is the -41 s span difference (flip span 45 s minus commit span 86 s) plus the constant 127 s dwell — construction, not seat speed. First-try is a bounded negative.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T02:01:00Z (D, row-id decode `t_26121302010015c850`)
- Hub SEEN+READY: not relayed for git18 (B-absent, this row's fill22 brief; relayed seconds exist for all 19 study seats, §cohort)
- Landed commit `a8822c4`: 2026-12-13T02:26:24Z (M, committer 2026-12-12T21:26:24-05:00)
- Drain allocated commit window: 2026-12-13T02:25:34Z-02:27:00Z (M, twenty-two consecutive commits `13540f5..50e7c3a`)
- Drain flip window: 2026-12-13T02:29:07Z-02:29:52Z (B, twenty-two quoted `done_at` seconds)
- Subject hub done: 2026-12-13T02:29:22Z (B, this row's fill22 brief)
- Leader zero-open probes: 2026-12-13T02:30:39Z and 02:33:20Z, OPEN=0 each, identical zero-set (B, this row's fill22 brief)
- This study row filed: 2026-12-13T02:36:24Z (D, row-id decode `t_261213023624d07444`)
- This worktree HEAD: `fead2d08` (committer 2026-12-13T02:41:29Z), freeze by `date -u` 2026-12-13T03:04:16Z (M)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief/hub-stated; **A** = in-artefact text (M as text inside the landed blob; the claim it carries is agent-stated, never a hub second); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T02:01:00Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing instant; the upper bound of the READY bracket below | When git18 claimed it |
| E2 | Claim / BURST-404 origin | n/p | NIC | — | The claim second; this brief relays no claim/BURST-404 second for git18; the subject branch `burst/t_26121302010015c850` has no local ref in this clone (0 matches, measured; sibling wave251 branches exist but none names this row) |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | The recovery path's timing; how the agent later read its brief |
| E4 | SEEN note (pytest line) | no second relayed for git18 | NIC (instant) + M (code form) | The SEEN carrier exists and precedes READY on the push path: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>`, sha from `git rev-parse HEAD` (`burst/supervisor.py:532`, `:537-538`) | The SEEN second, its pytest tail, agent seconds, or model for this row (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note (at/by/sha) | at: n/p in brief; by: n/p; sha: n/p (no sha relayed for any of the 22 seats this wave); in-artefact: no READY stanza exists in the code payload (grep `READY` over `cost-routing.md` hits only the STUDY note's PLAN line) | NIC (all three) + M (absence) | READY existence is implied by the landing under `decide()` (`superleader/land_gate.py:110-145`: newest READY decides, SEEN before it, READY sha prefix-matched walker-side) | The READY second, author, or sha; therefore READY->LANDED has no point value this cut (bracket, §stages) |
| E6 | Landed commit = pushed tip | `a8822c4da4381b843ae5d0a747bf251c60fb02ef`, committer 2026-12-13T02:26:24Z, parent `c3e952e` (git30), author == committer = B4L Fleet, 1 file +8 -8, ancestor of HEAD, blob `55671d81` == HEAD blob | M | The content main carries (PASS-EQUIV: landed bytes == HEAD bytes); position input for E9 | The push second itself; the builder's pre-rebase bytes or commit split (the branch tip is absent, E5) |
| E7 | Payload content + CHECK re-run | STUDY note renewed in place at `cost-routing.md:2-7`; rule 14 at `:50`; mirrored checklist line at `:100`; pin test `tests/test_exam_c12_free_model_price.py` re-run on the landed blob this run: 5 passed | A (note text M in blob) + M (re-run) | The payload's own claimed evidence (its DATA line: pin test 5 passed before the edit) reproduces on the landed bytes; the one-sentence delta it was filed for is present verbatim at :50 and :100 | The row's full-suite count at its own freeze (its DONE-10/10 requires green; the count was row-side, NIC here) |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T02:29:22Z | B (brief) | Flip instant; commit->flip = 178 s; position 8/22 | The sha it quotes (brief quotes none for the LANDED note; the only in-clone candidate carrying the file in this segment is `a8822c4`, E6) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the subject row in its subject (`a8822c4`); brief relays no FIX for git18; the brief's "READY remainder pending lander: git32/git39/git40 + BURST404 claimed remainder" names other seats | M (bounded negative) | First-try CONSISTENCY in clone; no send-back commit landed | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the branch, is invisible here |
| E10 | Cohort position | 8 of 22 in this drain (commit order and flip order agree, 22/22) | M + B | Order preservation; the cohort denominator for lag composition | Why the sweep held twenty-two rows; rows outside this brief's allocation (the next segment starts 2026-12-13T02:40:26Z, git32, outside the allocation) |
| E11 | Zero->recover context | probes 02:30:39Z + 02:33:20Z (OPEN=0 each, B-tier, identical zero-set); this study row filed 02:36:24Z (D), 184 s after probe 2, 422 s after the subject's own flip | B + D | Replacement-driven refill: one study per seat filed after the confirming probe | The board's absolute open count (OPEN=0 is per-seat, B-tier; the board DB is not in this clone) |

## Stage durations (stdlib `datetime` from E1, E6, E8; bracket where the relay is absent)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 02:01:00Z -> 02:26:24Z | **1524 s = 25m24s** (89.5% of filed->done) | D (E1 + E6) |
| landed commit -> hub done | 02:26:24Z -> 02:29:22Z | **178 s = 2m58s** | D (E6 + E8) |
| READY -> LANDED (done) | **[178, 1702] s, a bracket** | lower: commit->done (READY precedes the landed commit on the push-then-land path, `burst/supervisor.py:532-538`); upper: filed->done (READY cannot precede filing). No point is computed. | D (E1 + E6 + E8, ordering E4/E5) |
| filed -> LANDED (row age) | 02:01:00Z -> 02:29:22Z | **1702 s = 28m22s** | D (E1 + E8) |

The bracket is honest arithmetic, not a missing measurement trick: with no relayed READY second, filed->READY and READY->commit are each in [0, 1524] s and only their sum is known. Any single "READY->LANDED wait" quoted for this row would invent the split. The commit->flip leg (178 s) is the only READY->LANDED sub-leg this clone can price, and the cohort agrees it is the small leg (§cohort: dwell 127 s + flush 15 s for this seat).

## Cohort table — this drain's twenty-two allocated seats, paired by parent segment

Tier M commit columns replayed this run at HEAD `fead2d08`; tier B READY seconds (19 of 22) and flip seconds (22 of 22) are this row's fill22 brief allocation (2026-12-13); lags/tails/dwell/flush derived (M+B). Pairs are matched by the consecutive parent segment `13540f5..50e7c3a` (22 commits, each parent the previous, `git rev-list --reverse 5134f49..50e7c3a` -> 22 lines) joined to the brief row in each subject's `(burst agent <seat>, row <id>)` form — never by body grep: a concurrent sibling branch tip (`f496f7a`, 2026-12-13T03:04:14Z) already mentions git12's subject row in its body, so a `--grep` pairing returns the wrong commit for git12 this run (measured). These twenty-two are the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Hub READY (B) | `done_at` (B) | Lag s | tail + dwell + flush | READY->done / READY->commit s |
|---:|---|---|---|---|---|---|---:|---|---|
| 1 | git42 | `t_2612130152146991d6` | `13540f5` | 02:25:34 | 02:10:16 | 02:29:07 | 213 | 86 + 127 + 0 | 1131 / 918 |
| 2 | git49 | `t_2612130152164b9cb9` | `fce19d0` | 02:25:42 | 02:10:25 | 02:29:09 | 207 | 78 + 127 + 2 | 1124 / 917 |
| 3 | git23 | `t_261213015205048f74` | `41a098b` | 02:25:53 | 02:10:46 | 02:29:11 | 198 | 67 + 127 + 4 | 1105 / 907 |
| 4 | git24 | `t_2612130152060a681e` | `f31ebdc` | 02:26:01 | 02:10:55 | 02:29:14 | 193 | 59 + 127 + 7 | 1099 / 906 |
| 5 | git21 | `t_261213013645f3ea8f` | `391268f` | 02:26:07 | 02:11:51 | 02:29:16 | 189 | 53 + 127 + 9 | 1045 / 856 |
| 6 | git22 | `t_26121301520399a330` | `f50927d` | 02:26:19 | 02:12:16 | 02:29:18 | 179 | 41 + 127 + 11 | 1022 / 843 |
| 7 | git30 | `t_261213015210923074` | `c3e952e` | 02:26:22 | 02:12:16 | 02:29:20 | 178 | 38 + 127 + 13 | 1024 / 846 |
| 8 | **git18 (this seat)** | **`t_26121302010015c850`** | **`a8822c4`** | **02:26:24** | **n/p** | **02:29:22** | **178** | **36 + 127 + 15** | **n/p** |
| 9 | git28 | `t_261213020106435711` | `2c1ba68` | 02:26:26 | n/p | 02:29:24 | 178 | 34 + 127 + 17 | n/p |
| 10 | git26 | `t_261213015208be0670` | `aabe60d` | 02:26:29 | 02:13:09 | 02:29:27 | 178 | 31 + 127 + 20 | 978 / 800 |
| 11 | git16 | `t_26121301515606cbfc` | `4b4c063` | 02:26:31 | 02:13:58 | 02:29:29 | 178 | 29 + 127 + 22 | 931 / 753 |
| 12 | git12 | `t_2612130151503aa8ea` | `8e5d3f8` | 02:26:34 | 02:14:03 | 02:29:31 | 177 | 26 + 127 + 24 | 928 / 751 |
| 13 | git15 | `t_26121301515569d7c1` | `593f961` | 02:26:36 | 02:14:10 | 02:29:33 | 177 | 24 + 127 + 26 | 923 / 746 |
| 14 | git20 | `t_26121301520178c0f5` | `f547624` | 02:26:40 | 02:14:33 | 02:29:35 | 175 | 20 + 127 + 28 | 902 / 727 |
| 15 | git14 | `t_2612130151534ebb4f` | `73a16af` | 02:26:43 | 02:16:01 | 02:29:37 | 174 | 17 + 127 + 30 | 816 / 642 |
| 16 | git17 | `t_26121301515821bb65` | `2c82c76` | 02:26:45 | 02:16:44 | 02:29:39 | 174 | 15 + 127 + 32 | 775 / 601 |
| 17 | git19 | `t_26121301520055bc3e` | `8f35816` | 02:26:48 | 02:16:47 | 02:29:42 | 174 | 12 + 127 + 35 | 775 / 601 |
| 18 | git11 | `t_261213015148afed05` | `9b32b85` | 02:26:50 | 02:17:12 | 02:29:44 | 174 | 10 + 127 + 37 | 752 / 578 |
| 19 | git13 | `t_261213015152640e84` | `20f07ba` | 02:26:52 | 02:17:15 | 02:29:46 | 174 | 8 + 127 + 39 | 751 / 577 |
| 20 | git5 | `t_261213021606e5c389` | `4b5d5ae` | 02:26:54 | n/p | 02:29:48 | 174 | 6 + 127 + 41 | n/p |
| 21 | git29 | `t_261213021028b2a450` | `55b3ee0` | 02:26:57 | 02:23:14 | 02:29:50 | 173 | 3 + 127 + 43 | 396 / 223 |
| 22 | git50 | `t_2612130210553c04f3` | `50e7c3a` | 02:27:00 | 02:25:04 | 02:29:52 | 172 | 0 + 127 + 45 | 288 / 116 |

Derived cohort numbers (all stdlib, this run): allocated commit span **86 s**, flip span **45 s**, span difference **-41 s**, dwell (last allocated commit -> first allocated flip) **127 s**; lags (commit->done) n=22, min 172 s, max 213 s, band 41 s (= the span difference exactly), mean 181.2 s, median 177.5 s; order preservation 22/22; tail+dwell+flush sums verified 22/22. Relayed READY->done (n=19 study seats): 288-1131 s, mean 882.4 s, median 928 s; excluding the two late-READY seats (git29 02:23:14Z, git50 02:25:04Z) the remaining seventeen span 751-1131 s (mean 945.9 s, median 931 s). READY span (19 relayed) is 888 s (02:10:16Z-02:25:04Z) against a 45 s flip span: the lander's queue compresses ready-time spread into flip-time spread, which is why READY->done falls monotonically-ish along the segment while commit->done barely moves. All twenty-two landed commits: author == committer = B4L Fleet, ancestors of HEAD (measured this run); the three SL payloads (git5 `loop.md`, git18 `cost-routing.md`, git28 `fleet-health-doctor.md`) are code/reference edits, the nineteen study payloads are `studies/*-landing-1212.md` additions.

Cross-wave comparison (same decomposition): this drain — commit span 86 s, flip span 45 s, dwell 127 s, lags 172-213 s on span difference -41 s, segment consecutive (22/22, no interleave); wave249 (`studies/git48-wave249-landing-1212.md:96-98`) — commit span 143 s, flip span 62 s, dwell 133 s, lags 195-276 s on -81 s, segment 24 commits with 4 interleaved; wave247 (`studies/git13-wave247-landing-1212.md:103`) — READY span 198 s -> done span 61 s, dwell not priced there. Dwell stays in a 121-147 s band across waves (127 s here): the lander's post-commit wait is the stable pacing number; the lag band is the span difference, never a seat-speed order.

## Findings

**F1 — The relay split by row class is this cut's load-bearing fact.** The fill22 allocation relays a SEEN+READY second for all 19 study seats (02:10:16Z-02:25:04Z) and for none of the 3 SL code seats (git5 SL-C, git18 SL-A, git28 SL-G), whose lines instead say "(SL-x row; audit note chain in full)". Wave249 measured the same habit completing for studies (17 of 20 seconds relayed, `studies/git48-wave249-landing-1212.md:134`) and ranked relay-completeness second; this wave shows the remaining gap is not random missingness but row class: the code rows whose latency the fleet most needs priced (they carry gain payloads, not evidence payloads) are exactly the rows left as brackets. Git18's READY->LANDED is [178, 1702] s (§stages) while every study sibling is a point.

**F2 — The 178 s lag is position arithmetic on a consecutive segment.** Span difference -41 s = flip span 45 s - commit span 86 s, and the lag band is exactly 41 s (213 - 172). Git18 at position 8 pays tail 36 s + dwell 127 s + flush 15 s = 178 s, tied with positions 7, 9, 10, 11 — a plateau, not a pace reading. Unlike wave249 there is no interleave to bump the ladder: the segment is 22 consecutive parent-linked commits, so the monotonic fall is pure construction.

**F3 — A code payload audits differently from a study payload, and this one passes its own re-run.** The subject payload carries no READY stanza and no CHECK-output section; its evidence is the renewed STUDY note (`cost-routing.md:2-7`, A-tier) claiming the pin test passed 5 before the edit, plus the rule and checklist lines at :50/:100. Re-running that pin test on the landed blob this run gives 5 passed (M, E7) — the wave247/wave249 habit of re-running the audited payload's CHECK (their lesson 5) applied to a code row: the reproduced number is evidence about the blob, and the row's full-suite count at its own freeze stays NIC. Under C14 this landing is one reference-file reword, not a ship that beat live on unseen weeks.

**F4 — First-try is a bounded negative; the concurrent-branch traffic is other rows'.** Exactly one landed commit names the subject row in its subject (E9) and the brief relays no FIX for git18. The live clone during this run picked up sibling wave251 branch tips (git12 `f496f7a` at 03:04:14Z and others) that mention subject rows in their bodies — pairing by body grep would misattribute git12's landing to its audit branch. The parent-segment pairing used here is immune to that; the FIX-side invisible case (a hub FIX with no new commit) stays NIC, stated, not smoothed.

**F5 — Filed->READY is the unpriced majority again, now bracketed.** 1524 s (89.5%) elapsed between filing and the landed commit for this row; inside it sit claim (NIC, E2), mirror recovery (NIC, E3), build, pytest, push and the lander's pre-commit queue — none separable here because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and the allocation relays no claim or READY second for SL seats. The study siblings price their filed->READY legs exactly (brief seconds); the code row cannot. Same fleet, same drain: the difference is relayed lines, not the work.

**F6 — Zero->recover measured again, filed after probe 2.** Probe 1 (02:30:39Z) read 77 s after the subject flip and 47 s after the last flip (02:29:52Z); probe 2 (02:33:20Z) confirmed OPEN=0 with the identical zero-set; this study row was filed 184 s after probe 2 (422 s after the subject flip). Wave235's winner (file from probe 1) and wave249's refill legs (206 s after probe 2) bracket this cut: filing still waits for the second probe, and the wait is now the same order as probe->filing legs fleet-wide (~150-210 s) — stable, measured, and still not the bottleneck next to the 1524 s pre-commit leg.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**. Prior winners re-checked at this freeze (M): wave249 lesson 1 (READY-stanza red-test scanner) — **still unbuilt**: no test in `tests/` executes `cat-file` over landed payload READY stanzas this run (grep `cat-file` over `tests/*.py` hits docstring prose only, measured; and this cut's subject payload carries no stanza at all, so the scanner would not have covered it); wave235 lesson 1 (file refill from probe 1) — **unadopted**: filed 184 s after probe 2 again (F6); wave249 lesson 2 (relay the second) — **adopted for studies (19/19), unadopted for SL code seats (0/3)** (F1) — that split is new evidence this cut and drives rank 1.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the SEEN+READY second (and sha12) on the allocation line for SL code seats too, not only for study seats.** This wave measures the split exactly: 19 of 19 study seats relayed, 0 of 3 SL seats (git5/git18/git28, "(audit note chain in full)" instead) (F1). The relay is what makes READY->LANDED a point (1707 s at wave249, [178, 1702] s bracket here) and filed->READY priceable; zero code, one line in the next fill brief template, decidable today. First testable step: the next fill allocation prints `SEEN+READY <second> sha <sha12>` for every seat regardless of class; the audit then verifies git18-class rows close as points. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Quote the span difference and price tail+dwell+flush before any lag or seat comparison.** This drain: -41 s (45 - 86), dwell 127 s, git18 = 36 + 127 + 15 = 178 s at position 8 of 22, tied with four neighbours (F2). One subtraction plus the segment shape (consecutive 22/22 here, interleaved 24 at wave249) kills the per-seat speed reading before it starts. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Pair cohort commits by parent segment + subject form, never by body grep.** A concurrent sibling branch falsified body-grep pairing for git12 during this run (`f496f7a` body mentions git12's row; its landing is `8e5d3f8` in the segment) (F4). The segment join (`5134f49..50e7c3a`, parent == previous) is immune and costs one `rev-list`. | 3 | 5 | 5 | 5 | 5 | **23** |
| 4 | **Build the READY-stanza red test wave249 ranked first — still unbuilt at the fourth measurement, and extend its scope to code payloads.** Wave249 measured 0 of 20 honest stanzas; this run confirms no scanner exists in `tests/` (F3 re-check). This cut adds the scope limit: SL code payloads carry no stanza to scan, so the test must also grade code payloads by landed-squash + pin-test-file:line re-run (E7: 5 passed reproduced) or the scanner certifies only studies. | 5 | 5 | 5 | 4 | 3 | **22** |
| 5 | **Grade rows in bounded form — squash count naming the row, FIX in evidence, attempt class — never bare "first-try" beside a bracket.** Here: 1 squash, FIX none in evidence, code payload with STUDY note but no stanza (E7/E9, F3/F4). | 4 | 5 | 5 | 5 | 3 | **22** |

**Winner: lesson 1 first — relay the READY second for SL code seats.** It costs nothing (the leader already relays it for study seats in the same allocation), it is decidable today from the 19/0 split measured above, and it is the only lesson that converts this wave's code-row brackets into points on the next drain. Lesson 3 (23, below lesson 2 on the G tie-break) ships with the same brief template change; lesson 4 stays the standing scanner ask, now with its code-payload scope named.

## Risks

- Hub instants for SL seats (READY second/sha) are NIC; the [178, 1702] s bracket rests on the push-then-land ordering (`burst/supervisor.py:532-538`) and on READY following filing. If a re-READY after FIX existed hub-side with no landed trace, the bracket's lower leg still holds (it needs only READY <= landed commit) but first-try would not (E9 states the bounded form).
- The 1524 s filed->commit leg bundles claim wait, build, pytest, push, rebase-by-lander and queue; the split among those is not observable in-clone and is not guessed.
- The payload's STUDY note is A-tier agent text; only its pin-test claim was re-proven this run (E7). Its full-suite DONE-10/10 line is not re-proven by this audit.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- Open counts are B-tier (per-seat OPEN=0 from two probes 161 s apart, identical zero-set); no absolute board count is claimed.
- The twenty-two-seat cohort is this brief's allocation inside one consecutive segment; the next segment (from 2026-12-13T02:40:26Z, git32) and the brief's READY-remainder seats (git32/git39/git40 pending lander, B-tier) carry no quoted flips here and are not folded into the wave statistics. Scoped landed >=1125 (cycle251) is brief-tier and is cited, not measured.
- Concurrent sibling branches landed during this run (git12 tip 2026-12-13T03:04:14Z); this freeze reads HEAD `fead2d08` on `main` only, and segment pairing (F4) keeps those tips out of every number above.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22 brief: twenty-two-seat allocation with `done_at` seconds (git42 2026-12-13T02:29:07Z … git50 02:29:52Z; git18 02:29:22Z, SL-A, no SEEN+READY second relayed); SEEN+READY relays for the 19 study seats (git42 02:10:16Z … git50 02:25:04Z); probes 02:30:39Z + 02:33:20Z OPEN=0 each; scoped landed >=1125 (cycle251); READY remainder git32/git39/git40 pending lander | 2026-12-13 | tool (60d) | E4, E5, E8, E10, E11, cohort table, F1, F6 |
| S2 | Landed segment replayed this run at HEAD `fead2d08`: subject `a8822c4` (git18, parent `c3e952e`, commit 2026-12-13T02:26:24Z, +8 -8) inside the consecutive 22-commit segment `13540f5..50e7c3a` (02:25:34Z-02:27:00Z), author == committer = B4L Fleet, all ancestors of HEAD; subject blob == HEAD blob | 2026-12-13 | tool (60d) | E6, E10, cohort table, F2, F4 |
| S3 | Subject payload as landed: `skills/superleader/references/cost-routing.md:2-7` (renewed STUDY note, row `t_26121302010015c850`), `:50` (rule 14 with "a seat label is not proof"), `:100` (matching checklist line); pin test re-run this run: 5 passed | 2026-12-13 | tool (60d) | E5, E7, F3 |
| S4 | tool `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then READY machine writers) | 2026-12-13 | tool (60d) | E2-E5 tiering, Risks |
| S5 | tool `superleader/land_gate.py:84-145` — `_prefix_ok` (:84) and `decide()` (:110): newest READY decides, SEEN before it, no FIX after it, READY sha prefix-match | 2026-12-09 | tool (60d) | E5, E9, F4 |
| S6 | tool `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form | 2026-12-13 | tool (60d) | E5 form |
| S7 | method `tests/test_fill23_claim_to_land_1210.py:147` (first 12 digits YYMMDDHHMMSS UTC) — subject -> 2026-12-13T02:01:00Z; this row -> 2026-12-13T02:36:24Z | 2026-12-10 | method (2y) | E1, E11 |
| S8 | `studies/git48-wave249-landing-1212.md` (git48, 2026-12-13) — predecessor cut: tail+dwell+flush decomposition, 24-commit segment with interleave, READY-second relay habit (17 of 20), first READY-stanza-test ranking | 2026-12-13 | method (2y) | F1, F2, F6, lessons |
| S9 | `studies/git18-wave235-landing-1212.md` (git18, 2026-12-13) — this seat's point/bracket forms, self-containment grading, probe-1 refill winner | 2026-12-13 | method (2y) | F5, F6, lesson re-checks |
| S10 | `studies/git13-wave247-landing-1212.md` (git13, 2026-12-13) — span-difference precedent on 21 seats, bounded first-try grading, payload CHECK re-run habit | 2026-12-13 | method (2y) | F2, F3, F4 |
| S11 | tool `tests/test_exam_c12_free_model_price.py` (landed 2026-12-10) — the payload's pin test, re-run green this run (5 passed) | 2026-12-10 | tool (60d) | E7, F3 |
| S12 | tool `tools/study_freshness_check.py:30` — 60-day tool / 2-year method thresholds for the dated-source CHECK (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (60d) | §CHECK, source classing |

Dated tally: S1-S12 = 12 dated sources, all inside the 60-day tool threshold at the 2026-12-13 reference (oldest 2026-12-09). Proven math: every duration, span, lag, tail/dwell/flush sum, mean, median, share, bracket bound and position (stdlib `datetime` subtraction, computed this run).

## FILES

studies/git18-wave251-landing-1212.md (new — this row's only changed file; the pre-existing harness `opencode.json` edit is left unstaged)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave251-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave251-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121302010015c850 --oneline` (subject-form pairing; body grep is unsafe this wave, F4); `git rev-parse a8822c4:skills/superleader/references/cost-routing.md` == `git rev-parse HEAD:skills/superleader/references/cost-routing.md`; `git rev-list --reverse 5134f49..50e7c3a | wc -l` (22); `python3 -m pytest -q tests/test_exam_c12_free_model_price.py` (5 passed, E7)

## CHECK output (measured, not claimed; checker sub-agent run at first commit `c8d8173`, restated here)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave251-landing-1212.md
38
# >=5 dated sources verified (12 sources S1-S12 above, all in class at the 2026-12-13 reference)
$ python3 tools/study_freshness_check.py studies/git18-wave251-landing-1212.md
studies/git18-wave251-landing-1212.md: dated=22 oldest=2026-12-09 reference=2026-12-13
# exit 0; passes: 22 dated lines (60-day tool threshold), oldest 2026-12-09
$ python3 -m pytest -q tests/test_exam_c12_free_model_price.py
5 passed in 0.18s
# exit 0; the subject payload's pin test reproduces on the landed blob (E7)
$ git rev-parse a8822c4:skills/superleader/references/cost-routing.md ; git rev-parse HEAD:skills/superleader/references/cost-routing.md
55671d81065d281786029cab15214a674029d7b1
55671d81065d281786029cab15214a674029d7b1
# PASS-EQUIV: landed blob == HEAD blob (E6); merge-base --is-ancestor exit 0
$ git rev-list --reverse 5134f49..50e7c3a | wc -l
22
# consecutive parent segment, no interleave (cohort method, F4)
$ git log --all --oneline --grep=t_26121302010015c850
a8822c4 SL-A A-c12: a seat label is not proof that a model is free (burst agent git18, row t_26121302010015c850)
# exactly one landed commit names the subject row in its subject -> first-try bounded negative (E9, F4)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 177.43s (0:02:57)
# exit 0 on the first-commit state (checker sub-agent run); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213023624d07444` @ first commit `c8d8173aee96809a8d11c50524192554b7ce8d52` — the first commit that carried this file alone (1 file, 175 insertions); this restating commit lands after it, so the line and the sha it names are never the same object (stated rather than hidden). CHECK output for the row note: brief CHECK grep count **38** >= 5 (this restating edit adds date-bearing lines, so the final count is >= 38); freshness exit 0 `dated=22 oldest=2026-12-09 reference=2026-12-13`; pin test 5 passed (E7 re-run); full suite `5093 passed, 4 skipped, 312 xfailed in 177.43s (0:02:57)` (checker sub-agent run, exit 0). Subject landed commit `a8822c4da4381b843ae5d0a747bf251c60fb02ef` (git-measured, ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification is harness-written environment config present before this row's first edit; it is outside this row's brief and is not staged.
