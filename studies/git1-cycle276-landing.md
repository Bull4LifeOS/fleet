# git1 cycle276 landing 1213: subject row t_261213074928218180 done 2026-12-13T08:13:36Z — READY->LANDED 296 s (READY quoted at 08:08:40Z sha 3d0baec925ad, not resolvable), commit a987ceb at 08:11:14Z, single commit, SEEN->READY 1 s, rebrief row build

Study date: 2026-12-13

Slug: `git1-cycle276-landing` · Seat: git1 · This row: `t_261213082900a7c465` (SL-GOAL fill1b, cycle276; filed 2026-12-13T08:29:00Z by row-id decode) · Subject row: `t_261213074928218180` (SL-GOAL rebrief git1-cycle272-landing-1213 [rebrief1]; hub done 2026-12-13T08:13:36Z) · Landed commit in clone: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (git-measured this run; ancestor of HEAD/origin/main; blob `a81bcaba` equals HEAD's blob for `studies/git1-rebrief-cycle272.md`)

FILES: studies/git1-cycle276-landing.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git1-cycle276-landing.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git1-cycle276-landing.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git1-cycle276-landing.md` auditing seat git1's
  just-landed row `t_261213074928218180` (done 2026-12-13T08:13:36Z, zeroing the
  seat): its note chain (BURST 404 -> BRIEF-MIRROR 08:01:51Z -> AGENT-PULSE ->
  SEEN 08:08:39Z pytest 5093 passed/4 skipped/312 xfailed -> READY 08:08:40Z sha
  3d0baec925ad -> LANDED 08:13:36Z), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson (first = do first). Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED sha; only
  this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, blob-equality
  proof, interval decomposition and scored ranked lessons come from the sibling
  `studies/git1-rebrief-cycle272.md` (2026-12-13) and `studies/git1-wave269-landing-1213.md`
  (2026-12-13); same-seat precedent is the subject payload itself,
  `studies/git1-rebrief-cycle272.md` (blob `a81bcaba`). Gaps only this file fills:
  (1) unlike the rebrief study (which had no quoted READY second for git1), this row's
  allocation quotes READY at 08:08:40Z with sha 3d0baec925ad, so READY->LANDED is a
  point (296 s) here, not a bracket — the two waves must not be pooled; (2) the READY
  sha 3d0baec925ad does not resolve in this clone (pruned on landing), so the
  sha-hygiene fault (lesson 1, four waves running) is measured again, not assumed;
  (3) SEEN->READY is 1 s, validating `burst/supervisor.py:537-538`'s same-second
  SEEN-then-READY posting on green.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main, committer
  2026-12-13T08:11:14Z). Git (tier M): landing commit `a987ceb` (author == committer,
  2026-12-13T08:11:14Z; parent `f05f43aec`; 1 file, +347 -0,
  `studies/git1-rebrief-cycle272.md`; blob `a81bcaba` equals HEAD's blob for that path;
  ancestor of HEAD/origin/main; exactly one commit in `--all` names the subject row id).
  READY sha `3d0baec925ad` -> `git cat-file -t` exit 128 (not a valid object). Brief
  relays (tier B): subject done 08:13:36Z; BRIEF-MIRROR 08:01:51Z; SEEN 08:08:39Z
  pytest 5093 passed/4 skipped/312 xfailed; READY 08:08:40Z sha 3d0baec925ad; BURST
  404 and AGENT-PULSE named but untimestamped. Row-id decodes (tier D): subject filed
  07:49:28Z; this row filed 08:29:00Z. Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve,
  parent, diff, blob equality, single-commit negative for FIX, READY-sha resolve test);
  (3) decode both row ids and compute every leg with stdlib `datetime`; (4) score the
  ranked fleet lessons; (5) run the brief CHECK, the freshness tool and the full suite;
  (6) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0;
  evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled point (296 s) split into READY->commit (154 s) and commit->flip (142 s);
  ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git1's rebrief row `t_261213074928218180` — the SL-GOAL row that landed the
rebrief study `studies/git1-rebrief-cycle272.md` (a987ceb) — was flipped done on the
hub at 2026-12-13T08:13:36Z, zeroing the seat. Its allocation now quotes a READY
second and sha (08:08:40Z, 3d0baec925ad) and a BRIEF-MIRROR second (08:01:51Z) and a
SEEN pytest line (08:08:39Z). What is its note chain, what is its READY->LANDED
latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: READY->LANDED is a point 296 s here (READY 08:08:40Z -> LANDED 08:13:36Z),
split into READY->commit 154 s and commit->flip 142 s, because this allocation quotes a
READY second (unlike the prior rebrief study, where READY was NIC and the result was a
bracket [144, 722] s). The READY sha 3d0baec925ad does not resolve in this clone
(pruned on landing), so the sha-hygiene fault is measured, not assumed. First-try is
a bounded negative at row level on main (one landed commit names the row); no FIX
commit is visible, and no sibling renewal commit exists for this row (unlike the prior
subject, which had `805e340`). SEEN->READY is 1 s, validating the code's
SEEN-then-READY posting. The land teaches that quoting the READY second is the single
change that turns a bracket into a point — and that the sha still does not survive
landing, so the red test (lesson 1) remains the top action.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T07:49:28Z (D, row-id decode `t_261213074928218180`)
- Claim / BURST-404: before 08:01:51Z, no second quoted (B/NIC, ordering only; named in the chain)
- BRIEF-MIRROR: 2026-12-13T08:01:51Z (B)
- AGENT-PULSE: between 08:01:51Z and 08:08:39Z, no second quoted (B/NIC, ordering only)
- SEEN note (pytest line): 2026-12-13T08:08:39Z, 5093 passed / 4 skipped / 312 xfailed (B)
- READY note at/by/sha: 2026-12-13T08:08:40Z, sha `3d0baec925ad` (B); `git cat-file -t 3d0baec925ad` -> exit 128 (not a valid object, M)
- Landed commit `a987ceb`: 2026-12-13T08:11:14Z (M, committer 2026-12-13T03:11:14-05:00, parent `f05f43aec`)
- Subject hub LANDED note / `done_at`: 2026-12-13T08:13:36Z (B)
- This study row filed: 2026-12-13T08:29:00Z (D, row-id decode `t_261213082900a7c465`)
- This worktree HEAD at freeze: `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (origin/main, committer 2026-12-13T08:11:14Z); wall freeze by `date -u` see §CHECK output
- Other open rows relayed (B): 2 claimed 404 (git2 fresh mirrored 08:16:24Z, git5 mirror active); 4 expired-lease 404s todo (git32/33/35/42, AGENT-PULSE); git8 silent (todo).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:49:28Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->done leg below | When git1 actually claimed it |
| E2 | Claim / BURST-404 | before 08:01:51Z, no second quoted | B/NIC | Ordering only (chain form named in the brief) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR | 2026-12-13T08:01:51Z | B | Mirror instant; filed->mirror 743 s (D) | The mirror's content or the claim it mirrors |
| E4 | AGENT-PULSE | between 08:01:51Z and 08:08:39Z, no second quoted | B/NIC | Ordering only | Pulse instant |
| E5 | SEEN note (pytest line) | 2026-12-13T08:08:39Z, 5093 passed / 4 skipped / 312 xfailed | B | Test result tail; mirror->SEEN 408 s (D); SEEN->READY 1 s (D) | Whether the pytest run is the one that gated READY (code form `burst/supervisor.py:537-538`) |
| E6 | READY note at/by/sha | 2026-12-13T08:08:40Z, sha `3d0baec925ad` | B + M (resolve test) | READY second (point latency possible); sha fails `cat-file` (exit 128) | That the sha resolves, carries the path, or names this row — it does none |
| E7 | Landed commit = pushed tip | `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`, committer 2026-12-13T08:11:14Z, parent `f05f43aec`, author == committer, 1 file +347 -0, ancestor of HEAD and of origin/main, blob `a81bcaba` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E9 | The push second itself; the builder's pre-rebase bytes |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T08:13:36Z | B | Flip instant; filed->done 1448 s (D); commit->flip 142 s (D); READY->done 296 s (D) | The sha the LANDED note quotes (the allocation quotes none beyond E6's READY sha; the only in-clone candidate carrying the file is `a987ceb`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213074928218180` = exactly 1 commit (`a987ceb` on main/HEAD); no sibling renewal commit; no FIX note quoted | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep / pass position | single commit `a987ceb` at 08:11:14Z, parent `f05f43aec` at 07:56:44Z (14.5 min gap) | M | This landing was a single commit, not a multi-seat sweep (contrast 07:11 pass: three commits in 5 s) | Any per-seat speed comparison across passes |
| E11 | Zero-open probes + refill | no probe seconds quoted for this landing in the allocation | B/NIC | Ordering only | Probe->refill leg for this cycle is not measurable from this row's records |
| E12 | Wave240 rule-1 adoption check | BRIEF-MIRROR (08:01:51Z), SEEN (08:08:39Z), READY second+sha (08:08:40Z, 3d0baec925ad) now relayed; claim/BURST-404 second and LANDED sha/at still not | B + A | Partial adoption: three legs added vs the prior rebrief study (which had none of READY/claim/mirror/LANDED-sha) | Whether adoption is fleet-wide (only this seat's line is in scope here) |

## Derived intervals (stdlib `datetime` from E1–E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> BRIEF-MIRROR | 07:49:28Z -> 08:01:51Z | **743** |
| BRIEF-MIRROR -> SEEN | 08:01:51Z -> 08:08:39Z | **408** |
| SEEN -> READY | 08:08:39Z -> 08:08:40Z | **1** |
| READY -> landed commit | 08:08:40Z -> 08:11:14Z | **154** |
| landed commit -> hub LANDED | 08:11:14Z -> 08:13:36Z | **142** |
| READY -> LANDED (point) | 08:08:40Z -> 08:13:36Z | **296** (154 + 142, identity closes) |
| filed -> LANDED (total) | 07:49:28Z -> 08:13:36Z | **1448** |
| LANDED -> this row filed | 08:13:36Z -> 08:29:00Z | **924** |

filed->BRIEF-MIRROR is 743 / 1448 = 51.3% of filed->LANDED; BRIEF-MIRROR->SEEN is 408 / 1448 = 28.2%; READY->commit 154 / 296 = 52.0%; commit->flip 142 / 296 = 48.0%. READY is now quoted, so the 296 s is a point, not a bracket — but the sha does not resolve, so the chain is still not falsifiable end to end. The SEEN->READY leg of 1 s validates `burst/supervisor.py:537-538` (SEEN posted immediately before READY on green); a larger gap would imply the build/test was still running or the note is stale.

## Findings

1. **PASS-EQUIV holds for the landed squash: `a987ceb` blob == HEAD blob for
   `studies/git1-rebrief-cycle272.md` (`a81bcaba` both sides) and `a987ceb` is an
   ancestor of HEAD/origin/main.** One commit on main names the subject row; what
   HEAD carries is what this row landed (E7, E8).

2. **READY->LANDED is a point here (296 s), not a bracket — because this allocation
   quotes a READY second.** Prior rebrief study had no quoted READY second for git1 and
   reported a bracket [144, 722] s. Quoting one form for both waves, or borrowing the
   prior bracket's bounds for this row, would invent a number. The grade travels with
   the allocation line, not with the wave (E6, E8). Split: READY->commit 154 s,
   commit->flip 142 s.

3. **The READY sha 3d0baec925ad does not resolve in this clone (exit 128).** Same
   fault as wave246's relayed sha `37e6340d9a5d`. A relayed sha that is pruned on
   landing cannot be verified, re-checked, or attributed; the red test (lesson 1) is
   still unbuilt after four measured waves (E6).

4. **First-try is a bounded negative at row level on main.** Exactly one commit on
   main/HEAD names `t_261213074928218180`; no sibling renewal commit exists for this
   row (contrast prior subject, which had `805e340` with identical bytes); the brief
   chain names no FIX note, consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new commit would
   be invisible here (E9).

5. **SEEN->READY is 1 s, validating the code's posting order.** `burst/supervisor.py:537-538`
   posts SEEN immediately before READY on green; the 1 s gap here is the code's normal
   shape. A larger gap would imply the build/test was still running or the note is stale
   (E5, E6).

6. **Build/test duration is now separable: filed->BRIEF-MIRROR 743 s, then
   BRIEF-MIRROR->SEEN 408 s.** The prior rebrief study could not split these (no
   BRIEF-MIRROR second). The 743 s covers claim, mirror and build; the 408 s covers the
   pytest run and READY posting (E3, E5).

7. **This landing was a single commit, not a sweep.** `a987ceb` at 08:11:14Z, parent
   `f05f43aec` at 07:56:44Z (14.5 min gap). Contrast the 07:11 pass (three commits in
   5 s). Per-seat lag in a single-commit pass measures build duration, not pass position
   (E10).

8. **Wave240 rule 1 partially adopted for this row.** BRIEF-MIRROR (08:01:51Z), SEEN
   (08:08:39Z) and READY second+sha (08:08:40Z, 3d0baec925ad) are now relayed — three
   legs that the prior rebrief study lacked. Claim/BURST-404 second and LANDED sha/at
   are still not relayed (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the red test the last four waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This row's READY sha 3d0baec925ad fails `cat-file` (exit 128) (E6); wave246's relayed sha `37e6340d9a5d` also fails; wave249 measured 0 of 20 honest. A fault corrected four times in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on `3d0baec925ad`, green on `a987ceb`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Finish wave240 rule 1 on the legs still missing: relay the claim/BURST-404 second and the LANDED sha/at in every allocation line.** This row adopted BRIEF-MIRROR/SEEN/READY-second (E12); claim and LANDED-sha are still absent. 743 s + 408 s of row life are now separable; the remaining gap is the claim side. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a point when READY is quoted, a bracket when it is not.** Here 154 s vs 142 s (F2); on the prior rebrief subject 578 s vs 144 s (bracket). Pooling into one "READY-to-LANDED wait" hides which owner — queue/push before the commit, flip drain after — a wave must shorten. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Use SEEN->READY gap (1 s here) as the green-light proof that SEEN posted immediately before READY.** A gap larger than a few seconds implies the build/test was still running or the note is stale. Code form `burst/supervisor.py:537-538` (E5, E6). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Split filed->LANDED into filed->BRIEF-MIRROR and BRIEF-MIRROR->SEEN as the build/test duration metric.** Here 743 s + 408 s (F6); prior rebrief study could not split. A growing BRIEF-MIRROR->SEEN leg is a test-duration alarm independent of lander speed. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after four measured
waves.** Relaying more shas (lesson 2) cannot fix a sha that is pruned on landing; only
the resolve+tree+row check makes the chain falsifiable in CI instead of in studies.
Lesson 2 is the zero-code half and should ship with the next brief regardless.

## Risks

- The done second, BRIEF-MIRROR second, SEEN pytest line, READY second/sha and open
  counts are brief-relayed (B-tier). If the relay names a different row's second, the
  296 s total and the 743/408 s splits inherit that bias; the landed commit second
  (M) is the only hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (743 s, 1448 s, 924 s) inherits that grade.
- `3d0baec925ad` does not resolve; no claim is made that it carries any path or names
  this row. The only in-clone candidate carrying the file is `a987ceb`.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- No probe seconds are quoted for this landing, so the zero-open queue metric (probe->
  refill) is not measurable for this cycle (E11).
- The subject row's content is a study file, not a dated fact source for the freshness
  tool; the freshness check on this study file still applies to this study's own dated
  sources (S11).
- Rebrief-specific: this row studies the rebrief row's landing; it does not claim to
  have revived the superseded fill19b row `t_261213071727a136be` (released and
  re-routed, S06).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill1b brief allocation: git1 subject `t_261213074928218180` done 08:13:36Z; BRIEF-MIRROR 08:01:51Z; SEEN 08:08:39Z pytest 5093 passed/4 skipped/312 xfailed; READY 08:08:40Z sha 3d0baec925ad; LANDED 08:13:36Z; other open rows (2 claimed 404, 4 expired-lease 404s, git8 silent) | 2026-12-13 | data (0d) | E2-E6, E8, E11, E12, freeze times |
| S2 | Landed commit `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` and parent `f05f43aecf1655dad34d6411a8c3536ee44e1723`; `git show`/`cat-file`/blob replay this run at HEAD `a987ceb` | 2026-12-13 | tool/git (0d) | E6, E7, E9, E10, F1, F3, F7 |
| S3 | Subject payload `studies/git1-rebrief-cycle272.md` (blob `a81bcaba`) — the landed rebrief study, +347 -0 | 2026-12-13 | tool (0d) | E7, F1 |
| S4 | Sibling `studies/git1-rebrief-cycle272.md` — same seat, prior rebrief study, bracket vs point discipline and sha-hygiene scan | 2026-12-13 | tool (0d) | F2, lesson 1-3 |
| S5 | Sibling `studies/git1-wave269-landing-1213.md` — same seat, prior wave, READY-point vs bracket discipline | 2026-12-13 | tool (0d) | F2, lesson 1-3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E6 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E6, E8, E9 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E6 form |
| S9 | `tests/test_exam_c14_held_breakthroughs.py` — the pin for rule 16 fragments and numbering 1-16 | 2026-12-13 | tool (0d) | context |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E8, Risks |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git1-cycle276-landing.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-cycle276-landing.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git1-cycle276-landing.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213074928218180 --oneline` (1 line: `a987ceb` on main/HEAD); `git rev-parse a987ceb:studies/git1-rebrief-cycle272.md` == `git rev-parse HEAD:studies/git1-rebrief-cycle272.md` (both `a81bcaba...`); `git merge-base --is-ancestor a987ceb HEAD` (exit 0); `git merge-base --is-ancestor a987ceb origin/main` (exit 0); `git cat-file -t 3d0baec925ad` (exit 128, not a valid object)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T08:54:02Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-cycle276-landing.md
41
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git1-cycle276-landing.md
studies/git1-cycle276-landing.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213074928218180 --oneline
a987ceb SL-GOAL rebrief git1-cycle272-landing-1213 [rebrief1] (burst agent git1, row t_261213074928218180)
# one commit names the subject row; on main/HEAD

$ git rev-parse a987ceb:studies/git1-rebrief-cycle272.md ; git rev-parse HEAD:studies/git1-rebrief-cycle272.md
a81bcaba4d2d360a0269b3a2f5c86c5543921113
a81bcaba4d2d360a0269b3a2f5c86c5543921113
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor a987ceb HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git cat-file -t 3d0baec925ad ; echo exit=$?
exit=128
# READY sha does not resolve (pruned on landing)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 100.01s (0:01:40)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213082900a7c465` @ `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c` (git-measured, ancestor of
HEAD and of origin/main, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git1-cycle276-landing.md (new — this file only)