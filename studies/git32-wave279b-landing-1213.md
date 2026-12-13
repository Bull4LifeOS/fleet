# git32 wave279b landing 1213: subject row t_261213065444b8819b done 2026-12-13T09:15:57Z — READY->LANDED bracket [228, 8473] s (no READY second quoted; landed commit 0daa7d5 at 09:12:09Z, freeze-HEAD candidate a987ceb resolves and is an ancestor, no red-check freeze quoted), commit 0daa7d5 at 09:12:09Z, landing study fill15b, blob-equal HEAD, first-try on main

Study date: 2026-12-13

Slug: `git32-wave279b-landing-1213` · Seat: git32 · This row: `t_261213091930f02a19` (SL-GOAL fill19d, cycle279b replacement; filed 2026-12-13T09:19:30Z by row-id decode) · Subject row: `t_261213065444b8819b` (SL-GOAL fill15b, cycle268 replacement; filed 2026-12-13T06:54:44Z by row-id decode; hub done 2026-12-13T09:15:57Z per this row's brief allocation) · Landed commit in clone: `0daa7d5b7297720eb7d78e0eadb1629337149e4b` (git-measured this run; author == committer, 2026-12-13T09:12:09Z; parent `c96f59bd1b26fa64ef1991acc6d6cf23708f05b2`; 1 file `studies/git32-wave268-landing-1212.md`, +413; blob `5c88a7061ac2caae48c6464714846b813de8c6c3` equals HEAD's blob for that path; ancestor of HEAD and of origin/main)

FILES: studies/git32-wave279b-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git32-wave279b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git32-wave279b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject payload
`studies/git32-wave268-landing-1212.md` (blob `5c88a706`) is the landed work
being audited, not a collision. The pre-existing harness `opencode.json`
modification was present before this row's first edit; it is outside this
row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git32-wave268-landing-1212.md:18-25`
and `studies/git30-wave279b-landing-1213.md:17`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git32-wave279b-landing-1213.md` auditing seat git32's
  just-landed row `t_261213065444b8819b` (done 2026-12-13T09:15:57Z, zeroing the
  seat; leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0 each, open total 26-27):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this
  file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite
  green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, sweep-position pricing and scored ranked lessons come from the same-seat
  precedent `studies/git32-wave268-landing-1212.md` (2026-12-13, the landed payload of
  this row) and the peer `studies/git30-wave279b-landing-1213.md`. Gaps only this file
  fills: (1) this allocation quotes no claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE,
  SEEN, READY second or READY sha for git32, so READY->LANDED is a bracket [228, 8473] s
  here, not a point — wave268's point value (283 s + 219 s) must not be borrowed for a
  different row; (2) the landed study quotes no red-check freeze for itself (its CHECK
  output leaves the pytest tail as `<TBD>` and records only a stand-down "absent (exit 1)"
  with no timestamp), so the red-check leg is NIC and no green freeze is asserted either;
  (3) the landed study's READY line names freeze-HEAD candidate `a987ceb` (resolves,
  exit 0, ancestor of the landed commit) — a candidate, not a measurement, distinct from
  the unresolvable `3b9d08e371c3` of the prior wave; (4) the subject row is a landing
  study (fill15b) whose landed diff is one new studies file, so first-try is a bounded
  negative at row level on main and no FIX round is named in the brief.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `54a964446865cf0a7ba4823a8cdfa460013de2ac` (origin/main, committer
  2026-12-13T09:31:32Z). Git (tier M): landing commit `0daa7d5` (author == committer,
  2026-12-13T09:12:09Z; parent `c96f59b`; 1 file +413, file
  `studies/git32-wave268-landing-1212.md`; blob `5c88a706` equals HEAD's blob for that
  path; ancestor of HEAD and of origin/main; exactly one commit in `--all` names the
  subject row id). Brief relays (tier B): subject done 09:15:57Z; leader zero-open probes
  09:16:27Z + 09:16:45Z + 09:17:02Z, OPEN=0 each, open total 26-27; scoped landed
  (cycle268/279b context) as relayed. In-blob (tier A, text inside the landed blob):
  READY line names branch `burst/t_261213065444b8819b` and freeze-HEAD candidate sha
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (resolves, exit 0, ancestor of
  `0daa7d5`); stand-down check records only "absent (exit 1)" with no timestamp; CHECK
  output leaves the pytest tail as `<TBD>`; suite tail cited from the landed payload's
  inner study `5093 passed, 4 skipped, 312 xfailed`. No claim/BURST-404, BRIEF-MIRROR/
  AGENT-PULSE, SEEN or READY second is quoted for this row, so those legs are NIC
  (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit and sweep
  neighbours (resolve, parent chain, diff, blob equality, single-commit negative for FIX
  on main, READY-sha resolve/ancestor test); (3) decode both row ids and compute every
  leg with stdlib `datetime`; (4) price sweep position (git32 4th in the 73 s cluster)
  and the zero->refill cadence; (5) score the ranked fleet lessons; (6) run the brief
  CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled bracket split into its two legs; ranked conclusion first = do first; only
  this file added; full suite green.

## Question

Seat git32's subject row `t_261213065444b8819b` — the SL-GOAL row that landed the
fill15b study `studies/git32-wave268-landing-1212.md` — was flipped done on the hub at
2026-12-13T09:15:57Z, zeroing the seat (leader probes 09:16:27Z, 09:16:45Z and
09:17:02Z, OPEN=0 each, open total 26-27). What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land teach
the fleet?

Answer: READY->LANDED is a bracket [228, 8473] s, not a point, because this allocation
quotes no SEEN/READY second for git32 — only the filing instant (06:54:44Z, D) and
the hub flip (09:15:57Z, B) bound it, with the landed commit (09:12:09Z, M) splitting
the upper half into commit->flip 228 s and the lower half into filed->commit 8245 s.
The landed commit (`0daa7d5`) carries the bytes and is blob-equal to HEAD; the in-blob
READY candidate sha `a987ceb` (the builder's freeze HEAD at 08:11:14Z) resolves in this
clone (exit 0) and is an ancestor of `0daa7d5`, but it is a candidate, not a
measurement, and is not asserted as the READY sha. First-try is a bounded negative at
row level on main (one landed commit names the row); no FIX round is named in the
brief. 8473 s of row life is pre-done and its interior legs (claim, mirror, SEEN,
READY) are NIC, so no split is invented from neighbours.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T06:54:44Z (D, row-id decode `t_261213065444b8819b`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this row (B/NIC); in-blob candidate
  sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (resolves, exit 0, ancestor of
  `0daa7d5`) and branch `burst/t_261213065444b8819b` (no ref survives in this clone);
  the landed commit `0daa7d5` (09:12:09Z) is the upper bound for READY
- In-blob red CHECK of landed study: no red-check freeze quoted in the landed study
  (B/NIC); the landed study's stand-down check records only "absent (exit 1)" with no
  timestamp
- In-blob CHECK output (green) freeze of landed study: no green CHECK freeze timestamp
  quoted (B/NIC); the landed study's CHECK output leaves the pytest tail as `<TBD>` and
  cites only the inner study's suite tail `5093 passed, 4 skipped, 312 xfailed`
- Landed commit `0daa7d5`: 2026-12-13T09:12:09Z (M, committer 2026-12-13 04:12:09 -0500,
  parent `c96f59b`)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:15:57Z (B)
- Leader zero-open probes: 2026-12-13T09:16:27Z, 09:16:45Z and 09:17:02Z, OPEN=0 each,
  open total 26-27 (B)
- This study row filed: 2026-12-13T09:19:30Z (D, row-id decode `t_261213091930f02a19`)
- Sweep neighbours in the same pass (04:11-04:12 cluster, fill15b): git42 `3535c0c`
  09:11:13Z, git35 `fdd0a65` 09:12:04Z, git39 `6c58881` 09:12:07Z, git32 `0daa7d5`
  09:12:09Z, git36 `609e971` 09:12:11Z, git31 `e5f6861` 09:12:18Z, git38 `8777239`
  09:12:21Z, git33 `3ab064f` 09:12:26Z (M, eight commits in 73 s; this row 4th)
- This worktree HEAD: `54a964446865cf0a7ba4823a8cdfa460013de2ac` (origin/main,
  committer 2026-12-13T09:31:32Z); wall freeze by `date -u` see §CHECK output
- Scoped landed: cycle268/279b context as relayed in the brief (B)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:54:44Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git32 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no seconds or sha quoted for this row | B/NIC + A candidate + M negative | The in-blob candidate sha `a987ceb` (resolves, exit 0, ancestor of `0daa7d5`) and branch `burst/t_261213065444b8819b` are a measured candidate set for the READY sha; the landed commit `0daa7d5` (09:12:09Z) is the upper bound for READY | That any quoted READY second would resolve here: no `burst/t_261213065444b8819b` ref survives in this clone, and `a987ceb` is a candidate, not a measurement |
| E6 | In-blob red CHECK of landed study | no red-check freeze quoted (stand-down check records only "absent (exit 1)") | B/NIC | Ordering only | A red-check freeze; no red-check second is carried for this row |
| E7 | In-blob CHECK output (green) freeze of landed study | no green CHECK freeze timestamp quoted (CHECK output leaves the pytest tail as `<TBD>`) | B/NIC | Ordering only | A green-check freeze; the landed study cites only the inner study's suite tail `5093 passed, 4 skipped, 312 xfailed` |
| E8 | Landed commit = pushed tip | `0daa7d5b7297720eb7d78e0eadb1629337149e4b`, committer 2026-12-13T09:12:09Z, parent `c96f59b`, author == committer, 1 file +413, ancestor of HEAD and of origin/main, blob `5c88a706` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E11 | The push second itself; the builder's pre-rebase bytes |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T09:15:57Z | B | Flip instant; filed->done 8473 s (D); commit->flip 228 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `0daa7d5`, E8) |
| E10 | First-try / FIX rounds | `git log --all --grep=t_261213065444b8819b` = exactly 1 commit (`0daa7d5` on main/HEAD); `git log main..HEAD` for the row = 0 FIX notes; in-blob READY section names no FIX round | M + B negative + A negative | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`); the landed study is a single new file (+413) | A hub-side FIX note with no new commit, or a retry inside the pruned branch, would be invisible here; the candidate sha's role (READY-posted or not) is NIC |
| E11 | Sweep neighbours in the same pass (04:11-04:12 cluster, fill15b) | git42 `3535c0c` 09:11:13Z, git35 `fdd0a65` 09:12:04Z, git39 `6c58881` 09:12:07Z, git32 `0daa7d5` 09:12:09Z, git36 `609e971` 09:12:11Z, git31 `e5f6861` 09:12:18Z, git38 `8777239` 09:12:21Z, git33 `3ab064f` 09:12:26Z | M | Eight fill15b commits in 73 s, this row 4th in commit order; git order is the pass order over the cluster | The hub flip order for the other seven (only git32's done second is quoted in this allocation); any per-seat speed (only git32's filing instant is known) |
| E12 | Zero-open probes + refill | probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; this row filed 09:19:30Z | B + D | Seat zeroed; probes at +30 s / +48 s / +65 s after the flip; refill filed +213 s after the flip, 148 s after probe 3 | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E13 | Wave240 rule-1 adoption check | Subject payload is a single new studies file; this allocation quotes no claim/mirror/SEEN/READY second and no LANDED sha | B + A | Partial adoption: the landed commit, blob and done second are carried for git32; claim/mirror/SEEN/READY-sha/LANDED-sha legs are still not | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E13; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 06:54:44Z -> 09:12:09Z | **8245** |
| landed commit -> hub LANDED | 09:12:09Z -> 09:15:57Z | **228** |
| filed -> LANDED (total) | 06:54:44Z -> 09:15:57Z | **8473** (8245 + 228, identity closes) |
| READY -> LANDED (bracket) | (06:54:44Z, 09:12:09Z] -> 09:15:57Z | **[228, 8473]** |
| READY -> landed commit (bracket) | (06:54:44Z, 09:12:09Z] -> 09:12:09Z | **[0, 8245]** |
| sweep: git42 commit -> git32 commit | 09:11:13Z -> 09:12:09Z | **56** |
| sweep: git32 commit -> git33 commit | 09:12:09Z -> 09:12:26Z | **17** |
| sweep: git42 commit -> git33 commit (cluster span) | 09:11:13Z -> 09:12:26Z | **73** |
| LANDED -> probe 1 / probe 2 / probe 3 | 09:15:57Z -> 09:16:27Z / 09:16:45Z / 09:17:02Z | **30 / 48 / 65** |
| probe 1 -> probe 2 / probe 2 -> probe 3 | 09:16:27Z -> 09:16:45Z / 09:16:45Z -> 09:17:02Z | **18 / 17** |
| probe 3 -> this row filed | 09:17:02Z -> 09:19:30Z | **148** |
| LANDED -> this row filed | 09:15:57Z -> 09:19:30Z | **213** |

filed->commit is 8245 / 8473 = 97.3% of filed->LANDED; commit->flip is 228 / 8473 = 2.7%.
READY is unquoted, so the 8473 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The candidate sha `a987ceb` (08:11:14Z) sits 4530 s after filing
and 3655 s before the landed commit; if it were the READY sha the bracket would collapse
to 3655 s -> 228 s, but it is a candidate, not a measurement, and is not asserted. No
in-blob green or red CHECK freeze is quoted for this row, so no filed->freeze or
freeze->commit leg is priced.

## Findings

1. **PASS-EQUIV holds for the landed squash: `0daa7d5` blob == HEAD blob for
   `studies/git32-wave268-landing-1212.md` (`5c88a706` both sides) and
   `0daa7d5` is an ancestor of HEAD/origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E8, E9).

2. **READY->LANDED is a bracket here [228, 8473] s, not a point — and the wave268
   point value (283 s + 219 s = 502 s) must not be borrowed for it.** This allocation
   quotes no SEEN/READY second for git32; the wave268 study of a *different* subject
   (t_261213062238af7953) quoted a READY second and got a point. Quoting one form for
   both waves, or borrowing another wave's READY for this row, would invent a number. The
   grade travels with the allocation line, not with the wave (E5, E9).

3. **The landed study quotes no red-check freeze for itself and no green CHECK freeze
   timestamp; the only in-blob evidence is a stand-down "absent (exit 1)" with no
   timestamp and a CHECK output that leaves the pytest tail as `<TBD>`.** Unlike
   wave266b (which quoted a red-check freeze) and wave269 (which borrowed that freeze
   from the prior study), this landed study carries no freeze at all. The green freeze
   is NIC and is not asserted as a red check or a READY note (E6, E7). This is a
   measured instance of both freeze legs being absent even in a study row that otherwise
   carries a candidate READY sha.

4. **The in-blob READY candidate sha `a987ceb` resolves in this clone (exit 0) and is an
   ancestor of `0daa7d5`, unlike the prior wave's `3b9d08e371c3` (absent as an object).**
   This is the same candidate (`a987ceb`) that appears as the freeze HEAD across the
   08:11:14Z feed commit. It remains a candidate, not a measurement: no
   `burst/t_261213065444b8819b` ref survives, no READY second is quoted, and the sha's
   role (READY-posted or not) is NIC. The resolve/ancestor checks are the only honest
   tests available; a resolve alone does not make the sha the READY sha (E5, E8).

5. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213065444b8819b`; the brief chain names no FIX note, consistent
   with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`).
   A hub-side FIX note with no new commit would be invisible here (E10).

6. **97.3% of row life is pre-commit and still unstamped in its interior.** filed->commit
   8245 s against commit->flip 228 s. Inside it sit claim (NIC, E2), mirror recovery (NIC,
   E3), SEEN (NIC, E4), build and pytest — none separable in this clone, because
   `notes_of` drops the event `at` (`burst/supervisor.py:102-106`) and this allocation
   relays no claim/mirror/SEEN/READY second (E13). The landed study's own CHECK output
   leaves the pytest tail as `<TBD>`, so even its inner green freeze is not recoverable.

7. **The lander landed this row 4th in an eight-commit fill15b cluster.** Commits
   09:11:13Z to 09:12:26Z span 73 s; this row at 09:12:09Z. In a sweep, second-level
   lag differences measure pass position, not builder or lander speed (E11).

8. **Zero->refill measured again, with a shorter probe spacing than the 07:14-07:16 wave.**
   Flip 09:15:57Z -> probes OPEN=0 at +30 s / +48 s / +65 s -> this fill19d row filed
   at +213 s (148 s after probe 3). The probe->filing leg is the queue metric,
   independent of the subject row's life (E12). The probe spacing here is 18 s and 17 s,
   tighter than the 57 s / 70 s of the 07:14-07:16 wave.

9. **The subject row is a landing study, not a new rule.** It adds one new studies file
   (`git32-wave268-landing-1212.md`, +413) auditing a prior landing; the diff is a new
   file, not a rule change. The landed file's READY line (branch + freeze-HEAD candidate
   sha) and stand-down check are the in-blob evidence; the candidate sha resolves, which
   is new for this seat's chain, but its role is NIC (E13, E7).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last five waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave's candidate sha `a987ceb` resolves (exit 0) and is an ancestor of `0daa7d5` (E5, F4); prior waves' `3b9d08e371c3` (absent), `4f2bf92` (exit 128), `2574ac4` (exit 128) and wave249's 0 of 20 honest would be red. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; green on `a987ceb`/`0daa7d5`, red on `3b9d08e371c3`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for git32 (E13); wave268 adopted only the READY leg; wave249 adopted none. 97.3% of row life is pre-commit (F6); without those seconds it cannot be split. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here 8245 s vs 228 s (F2); on the wave268 subject 283 s vs 219 s. Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten; an unquoted READY must be shown as a bracket, never as a pooled point. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position and the span difference before any per-seat lag comparison.** Eight commits in 73 s, this row 4th in commit order (E11). A seat's seconds-level lag in a sweep is its pass offset until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and its probe count.** Probes at +30 s / +48 s / +65 s, refill filed 148 s after probe 3 (E12); three probes 18 s and 17 s apart. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after five measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing; only
the resolve+tree+row check makes the chain falsifiable in CI instead of in studies.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 8473 s total and the probe offsets inherit
  that bias; the landed commit second (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (8245 s,
  8473 s, 213 s) inherits that grade.
- `a987ceb` is a candidate for the READY sha, not a measurement; no universal claim is
  made that it resolves any particular READY note. No `burst/t_261213065444b8819b` ref
  survives in this clone. The candidate sha's role (READY-posted or not) is NIC.
- The landed study quotes no red-check freeze and no green CHECK freeze for itself; the
  stand-down check records only "absent (exit 1)" with no timestamp and the CHECK output
  leaves the pytest tail as `<TBD>` (E6, E7). The filed->freeze and freeze->commit legs
  are therefore not priced (F3).
- The 8245 s filed->commit leg bundles claim, mirror recovery, build and pytest; the
  split among those is not observable in-clone and is not guessed. The landed study's own
  CHECK output does not recover a green freeze.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- Open counts are B-tier (per-seat OPEN=0 from three probes 18 s and 17 s apart); no
  absolute board count is claimed. Scoped landed is brief-tier and is cited, not
  measured.
- The subject row's content is a landing study, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's own
  dated sources (S11).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19d brief allocation: git32 subject `t_261213065444b8819b` done 09:15:57Z; probes 09:16:27Z + 09:16:45Z + 09:17:02Z OPEN=0, open total 26-27; other open rows (SL-PLAN round 44, BURST-404 in flight, git8 LANDED 08:58:52Z) | 2026-12-13 | data (0d) | E9, E11, E12, E13 |
| S2 | Landed commit `0daa7d5b7297720eb7d78e0eadb1629337149e4b` and sweep neighbours `3535c0c` (git42), `fdd0a65` (git35), `6c58881` (git39), `609e971` (git36), `e5f6861` (git31), `8777239` (git38), `3ab064f` (git33); `git show`/`cat-file`/blob replay this run at HEAD `54a9644` | 2026-12-13 | tool/git (0d) | E5, E8, E10, E11, F1, F4, F7 |
| S3 | In-blob READY line of `studies/git32-wave268-landing-1212.md` (blob `5c88a706`): branch `burst/t_261213065444b8819b`, freeze-HEAD candidate sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (resolves, exit 0, ancestor of `0daa7d5`); stand-down check records only "absent (exit 1)" with no timestamp; CHECK output leaves the pytest tail as `<TBD>`; inner study suite tail `5093 passed, 4 skipped, 312 xfailed` | 2026-12-13 | tool (0d) | E5, E6, E7, E10, F3, F4, F9 |
| S4 | Subject payload `studies/git32-wave268-landing-1212.md` (blob `5c88a706`) — the landed fill15b study, +413 | 2026-12-13 | tool (0d) | E8, E13, F9 |
| S5 | Sibling `studies/git32-wave268-landing-1212.md` — same seat, prior wave, point-value and freeze-HEAD-vs-builder distinction | 2026-12-13 | tool (0d) | F2, F3, lesson 1-3 |
| S6 | Sibling `studies/git32-wave266b-landing-1212.md` — same seat, prior wave, red-check freeze and bound method | 2026-12-13 | tool (0d) | F3, F5, lesson 3 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F6, Risks |
| S8 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E9, E10 |
| S9 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git32-wave279b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave279b-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git32-wave279b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213065444b8819b --oneline` (1 line: the squash `0daa7d5`); `git rev-parse 0daa7d5:studies/git32-wave268-landing-1212.md` == `git rev-parse HEAD:studies/git32-wave268-landing-1212.md` (both `5c88a706...`); `git merge-base --is-ancestor 0daa7d5 HEAD` (exit 0); `git merge-base --is-ancestor 0daa7d5 origin/main` (exit 0); `git cat-file -t a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (exit 0, resolves)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T10:34:54Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-wave279b-landing-1213.md
36
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git32-wave279b-landing-1213.md
studies/git32-wave279b-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213065444b8819b --oneline
0daa7d5 SL-GOAL study git32-wave268-landing-1212 [fill15b] (burst agent git32, row t_261213065444b8819b)
# one commit names the subject row; on main/HEAD

$ git rev-parse 0daa7d5:studies/git32-wave268-landing-1212.md ; git rev-parse HEAD:studies/git32-wave268-landing-1212.md
5c88a7061ac2caae48c6464714846b813de8c6c3
5c88a7061ac2caae48c6464714846b813de8c6c3
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor 0daa7d5 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git cat-file -t a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c 2>&1; echo exit=$?
commit
exit=0
# in-blob candidate READY sha resolves (exit 0)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 69.72s (0:01:09)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213091930f02a19` @ `54a964446865cf0a7ba4823a8cdfa460013de2ac`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `0daa7d5b7297720eb7d78e0eadb1629337149e4b` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside
this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git32-wave279b-landing-1213.md (new — this file only)
