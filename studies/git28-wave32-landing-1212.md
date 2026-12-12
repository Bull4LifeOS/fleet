# Wave32 landing audit (fill22): git28 landed row in the 25-commit flip, cycle138 cohort

Slug: `git28-wave32-landing-1212` · Seat: git28 · Landed row: t_2612120340551d629f (done 2026-12-12T04:26:49Z, brief) · This row: t_261212043055e00a7c

Study date: 2026-12-12.

Age classes (against the study date above): tool sources after
2026-10-13 (60 days); method sources after 2024-12-12 (2 years);
proven standards any age, flagged and excluded from the >=5 count.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's wave32 landing from hub/brief evidence:
  row `t_2612120340551d629f` done 2026-12-12T04:26:49Z inside the
  25-row burst flip 04:26:47Z-04:27:41Z (brief); verify the squash
  equivalence myself (do not assume it); give the note chain
  claim/SEEN/mirror -> READY at/by/sha -> LANDED sha/at with
  timestamps, READY->LANDED latency where measurable, first-try or
  FIX-rounds, brief-404/mirror lag if any; >=5 dated sources; ranked
  fleet lesson, first = do first. Note this seat's separate blocked
  row. Cite row ids + note timestamps, state freeze times, never
  invent numbers. One new file, no code.
- **BEST:** Reuse the settled predecessor for this exact seat and
  landed row, `studies/git28-wave29-landing-1212.md` (2026-12-12,
  the file the landed commit itself added), and the coded gate
  `superleader/land_gate.py:110-159` (newest READY + SEEN-before +
  no FIX after + sha prefix) plus `superleader/ready_note.py:107-130`
  (branch/sha filled only for READY/LANDED) instead of re-deriving
  them. Verify the 2026-12-12 cohort from the local git lineage
  directly: commit order, single-parent shape, blob identity at
  HEAD - all read live in this worktree 2026-12-12.
- **DATA:** Measured 2026-12-12T04:56Z in this worktree at HEAD
  `f4ea304727ec`: target file absent (no stand-down; `studies/`
  holds 302 files, none with this slug, no `wave32` file exists);
  `tools/` holds only `study_freshness_check.py`, so
  `tools/test_study_door.py` does not exist in this clone and this
  embedded note is the door substitute. Live git: commit
  `8e9677b4184f` at 2026-12-11T23:24:20-05:00 (= 2026-12-12T04:24:20Z),
  single parent `eef03fdcb580`, adds only
  `studies/git28-wave29-landing-1212.md` (+316), ancestor of HEAD
  (35 commits between it and HEAD), blob `2a652a84ac8f` identical
  at the sha and at HEAD (diff empty). Hub note timestamps (done
  04:26:49Z, probe 04:30:34Z) are brief-supplied - hub notes are
  not stored in this clone.
- **PLAN:** This file only: squash-equivalence verdict first,
  evidence table (row ids + timestamps + source kind + freeze
  times), >=5 dated sources, ranked routing rules with the winner
  first, honest limits (READY timestamp not in clone), and the
  Check section. No code, no other file.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave32-landing-1212.md`
  returns >=5; evidence table carries row ids + timestamps with
  freeze times; >=5 dated in-threshold sources; ranked lesson,
  first = do first; freshness exit 0; full suite green; committed
  diff is this file only (the pre-existing harness `opencode.json`
  edit is excluded, never staged).

```
FILES: studies/git28-wave32-landing-1212.md (new)
```

## Question

On 2026-12-12 the burst lander flipped a 25-row cohort: brief
done-times 04:26:47Z-04:27:41Z (54 s derived); leader probe at
04:30:34Z found OPEN=0 on each of the twenty-two allocated seats.
This seat's landed row is `t_2612120340551d629f` at 04:26:49Z -
the row that authored the wave29 study - and, separately, this
seat still holds a HELP-blocked row (a different row, brief
cycle138 freeze: HELP-blocked 7 still blocked incl. git28/13/21/29
where applicable). Did the landed sha really carry this row's
tested work onto main (squash equivalence, verified not assumed),
what latency and ordering does the flip show, first-try or
FIX-rounds, any brief-404/mirror lag, and what does the
still-blocked sibling mean for routing the seat?

## Answer (one sentence)

**Squash-equivalent, verified in-tree**: `8e9677b4184f` is a
single-parent commit, ancestor of HEAD, whose only change (the
316-line wave29 study) has a byte-identical blob at HEAD, and
the flip ran strictly in commit order - this seat 2nd of the
25-commit segment (2nd of the 22 allocated rows), commit->done
lag 149 s at the cohort minimum (range 149-161 s over the 22
allocated rows), first-try on the evidence in this clone (no FIX
for this row anywhere in tree, this brief readable so no
BRIEF-MIRROR wait) - while the seat's separate blocked row stayed
blocked without holding the seat, for the fourth consecutive
freeze listing, exactly the two-row shape the predecessor predicted.

## Squash-equivalence verdict (verified, not assumed)

Brief instruction in the allocation line: the landed row is
supplied with its done instant (04:26:49Z), not a sha string;
the sha below is self-derived from the lineage by the row-id
join key (row id in the subject), which is the surviving key
after a squash (`studies/evidence-sha-discipline-1210.md:107-117`,
2026-12-11: linear single-parent lineage, READY SHA != LANDED
SHA always). Verified 2026-12-12 in this worktree:

- `git show -s --format='%H %P %aI %cI %s' 8e9677b4` ->
  full sha `8e9677b4184f0a301c49c14f62af192179c109ad`, single
  parent `eef03fdcb5804476e064b82ec24074829a95aee4`, author =
  committer 2026-12-11T23:24:20-05:00 (= 2026-12-12T04:24:20Z),
  subject "SL-GOAL study git28-wave29-landing-1212 [fill24b]
  (burst agent git28, row t_2612120340551d629f)".
- `git show --stat 8e9677b4` -> 1 file,
  `studies/git28-wave29-landing-1212.md` +316/-0, nothing else.
- `git merge-base --is-ancestor 8e9677b4 HEAD` -> yes;
  `git rev-list --count 8e9677b4..HEAD` -> 35.
- Blob identity: `git rev-parse
  8e9677b4:studies/git28-wave29-landing-1212.md` and
  `HEAD:studies/git28-wave29-landing-1212.md` both
  `2a652a84ac8ff4f06f378790717b42a170e3f09b`;
  `git diff 8e9677b4 HEAD -- studies/git28-wave29-landing-1212.md`
  empty (0 lines). The landed change is on main unchanged today -
  equivalence holds by content, not by trust in the note.
- Limit, stated: the landed row's branch ref is absent in this
  clone (no `burst/t_2612120340551d629f` local or remote ref,
  2026-12-12 read), so a branch-tip-vs-squash tree-diff cannot
  be run here; what is proven is subject + single-parent +
  ancestry + blob identity on main, the same three-check test
  the predecessor used (2026-12-12).

LANDED (done) time vs commit clock: done 04:26:49Z minus commit
04:24:20Z = 149 s (derived 2026-12-12). Cohort lags (22 allocated
rows, recomputed 2026-12-12): 149-161 s, non-decreasing along the
segment; first allocated commit 04:24:18Z -> first done 04:26:47Z
= 149 s; the lag drifts up to 161 s for the last allocated row
(git23) - one batch-flip pass whose flip cadence (done gaps
2-6 s) runs slightly behind the commit cadence (gaps 1-3 s),
the mirror image of the predecessor wave's compressing tail.

## Evidence boundary (freeze times)

- **Brief-supplied (labelled wherever used):** done note for
  `t_2612120340551d629f` at 2026-12-12T04:26:49Z; cohort window
  04:26:47Z-04:27:41Z (25 rows landed in 54 s derived); leader
  probe 2026-12-12T04:30:34Z OPEN=0 on the allocated seats;
  cycle138 freeze context (11 READY rows still await verdicts;
  fill16: 16 claimed-stuck BURST brief-404 rows, mirror lag -
  this brief was readable, so no BRIEF-MIRROR wait applied here;
  git15 row: WORKFLOW-PATCH proof landed, FIX closed, fleet main
  `3adb381` - evidence only, do not touch; HELP-blocked 7 still
  blocked incl. git28's separate blocked row). Hub board notes
  are not stored in this clone (`.gitignore` excludes
  `.superleader/`, 2026-12-12 read).
- **In-tree, measured 2026-12-12:** commit `8e9677b4`,
  `eef03fdc` and the 25-commit segment table (committer times
  read live); blob identity above; `superleader/land_gate.py:110-159`;
  `superleader/ready_note.py:107-130`; predecessor study
  `studies/git28-wave29-landing-1212.md` (316 lines, read whole
  2026-12-12); carrier `tests/test_help_blocked_release_1210.py:133-135`;
  `tools/study_freshness_check.py:5-6,30`.
- **Freeze times:** segment commits 2026-12-12T04:24:18Z-
  04:25:00Z (42 s derived, immediately after `3adb381` at
  04:14:26Z, a 592 s quiet gap); allocated done-times
  04:26:47Z-04:27:41Z (54 s derived, the full brief window);
  leader probe 04:30:34Z (225 s after this seat's done note,
  derived); row filing decoded from the row id
  `t_2612120340551d629f` = 2026-12-12T03:40:55Z (derived,
  YYMMDDHHMMSS decode per predecessor convention); this row
  `t_261212043055e00a7c` filed 2026-12-12T04:30:55Z (same decode,
  21 s after the probe); this study's live reads
  2026-12-12T04:56Z at HEAD `f4ea304727ec`
  (commit time 2026-12-12T04:53:05Z).

## Evidence table

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git28 landed row `t_2612120340551d629f` (fill24b study `git28-wave29-landing-1212`) | filed 2026-12-12T03:40:55Z (id decode, derived); commit 2026-12-12T04:24:20Z; done 04:26:49Z (brief) | Commit `8e9677b4184f`, single parent `eef03fdcb580`, +316/-0 one file, subject carries seat + row id; ancestor of HEAD (35 commits ahead), blob `2a652a84ac8f` identical at sha and HEAD, diff empty (read live 2026-12-12). Filed->commit = 2605 s, commit->done = 149 s, filed->done = 2754 s (derived) | Commit/blob in-tree; done instant brief-supplied |
| E2 | Cohort flip order (25-commit segment `3adb381^..8cf267b4` following `3adb381`) | commits 04:24:18Z-04:25:00Z; allocated done-notes 04:26:47Z-04:27:41Z | Segment = exactly 25 single-parent commits in one linked chain (`git rev-list --count eef03fdc^..8cf267b4` = 25, each 1 parent, counted 2026-12-12): the 22 allocated rows + git8 `f3920975` (plan30, segment 11th), git2 `cf2d5640` (wave30, 13th), git9 `ab61862c` (plan30, 14th). Done-time order (brief) == commit order for the 22 allocated rows, 22/22 recomputed 2026-12-12; git28 is 2nd in both orders; inter-done gaps 2-6 s; allocated lags 149-161 s non-decreasing; window endpoints are allocated seats (git32 first 04:26:47Z, git23 last 04:27:41Z), so the 3 non-allocated flips sit inside the window by segment position - their individual done-times are not in the brief and are not asserted | Commits in-tree; done times brief-supplied |
| E3 | Note chain for E1 row: claim/SEEN/mirror -> READY at/by/sha -> LANDED sha/at | READY at/by: not in clone; LANDED (done) 04:26:49Z (brief) | `ready_note.parse` (`superleader/ready_note.py:107-130`) fills branch/sha only for READY/LANDED; `land_gate.decide` (`superleader/land_gate.py:110-159`) requires newest READY + SEEN-before + no FIX after + sha prefix. The landed file's own READY tail (`studies/git28-wave29-landing-1212.md:312-316`) names branch/sha as held in the row note, but hub SEEN/READY timestamps for this row are not stored in this clone, so READY->LANDED latency is NOT directly computable from this clone; the 149 s figure is commit->done lag (squash clock to done note), a different quantity, and is not presented as READY->LANDED | Gate/parser in-tree; chain timestamps brief-supplied/absent |
| E4 | First-try? (FIX after READY) and mirror lag | landed/done 2026-12-12T04:26:49Z | No FIX note or FIX carrier for row `t_2612120340551d629f` exists in tree (grep 2026-12-12: the row id occurs only in its own landed file, 6 hits, all in `studies/git28-wave29-landing-1212.md`); the landed commit subject is preserved unchanged (row-id key intact, E1). This row's brief was readable at claim, so no BRIEF-MIRROR wait applied here; the fill16 brief-404 population (16 rows, brief) is a different cohort and no mirror-lag evidence for E1's own brief is in this clone either way. First-try on clone evidence; a hub FIX-then-reREADY cycle would be invisible here and is not claimed either way | Absence grep 2026-12-12; commit in-tree; brief readability direct |
| E5 | git28 blocked sibling (HELP-blocked 7 at cycle138 freeze; a DIFFERENT row) | still blocked at cycle138 freeze 2026-12-12 (brief); blocked already at freeze 2026-12-11T04:12:41Z, at the cycle125 freeze 2026-12-12T02:34:33Z and at the cycle133 probe 2026-12-12T03:40:27Z (predecessor) | Brief (2026-12-12) lists git28 among 7 HELP-blocked and states blocked rows are separate from the landed ones. The blocked sibling was held at the 2026-12-11T04:12:41Z freeze (`tests/test_help_blocked_release_1210.py:133-135`, 2026-12-11), still blocked at cycle125 and cycle133 probes, and still blocked at the cycle138 probe 04:30:34Z - 87473 s (24h17m53s derived) after the 2026-12-11 freeze - across three landed git28 rows meanwhile (the fill20 and fill21 rows of the predecessor, and E1 itself). Its row id is not in this clone and is not guessed | Carrier in-tree; cycle138 state brief-supplied |
| E6 | Seat state at probe | 2026-12-12T04:30:34Z | Leader probe OPEN=0 for this seat (brief); the seat nevertheless holds this fill22 row `t_261212043055e00a7c` (filed 04:30:55Z decode, 21 s after the probe) and its blocked sibling (E5) - blocked is not OPEN and does not park the seat (H01 shape; predecessor Finding 5, third wave running) | Brief-supplied probe; this row in-tree |
| E7 | Cohort context rows cited at freeze | READYs awaiting verdicts at cycle138 freeze (brief) | 11 READY rows still await verdicts at cycle138 freeze (brief) - separate newer rows, not the segment commits of E2 (their ids are not in this clone). git15 `3adb381` on fleet main is the segment's immediate predecessor in-tree (commit 04:14:26Z measured; its WORKFLOW-PATCH/FIX-closed meaning is brief-supplied, evidence only, untouched here). fill16 16 claimed-stuck brief-404 rows did not apply to this brief (readable, E4) | Brief-supplied; `3adb381` position in-tree |

## Findings

1. **The LANDED claim verifies without trusting the note.** Single
   parent, row id in subject, ancestor of HEAD, blob-identical to
   HEAD (`2a652a84...`, diff empty). That is the squash-equivalence
   test the brief asked for, and it passes by content. Any future
   cohort audit can run the same three checks (subject row key,
   ancestry, blob/diff) before citing a LANDED sha.
2. **The flip is one batch pass over a 25-commit segment, not 25
   landings.** Segment commits span 42 s, allocated done-notes
   54 s, order preserved 22/22 (E2, derived 2026-12-12), done
   gaps 2-6 s against commit gaps 1-3 s, lags 149-161 s drifting
   +12 s to the tail. A "landing latency" measured from these
   done-times measures the lander's sequential flip cadence plus
   that drift, not per-row readiness. The drift direction flips
   wave to wave (wave29 compressed 233->200 s; here it expands
   149->161 s), so neither tail shape is a per-row signal.
3. **READY->LANDED latency for this row is not measurable from
   this clone, and must not be faked with the 149 s figure.**
   SEEN and READY timestamps live on the hub (E3); the clone holds
   the squash commit clock and the brief's done instant only.
   Studies that quote READY->LANDED for cycle138 rows need the
   hub event export, or must label the number as what it is
   (commit->done lag), as here.
4. **First-try, on available evidence.** No FIX for this row in
   tree (E4), subject preserved, one commit landed, and this
   row's brief was readable so no mirror wait was needed here.
   The honest claim is "no FIX evidence in clone", bounded exactly
   as E5's blocked-state claim is bounded.
5. **Two rows, two verdicts, one seat - fourth confirmation.**
   The landed row (E1) and the blocked sibling (E5) diverged on
   2026-12-11, were still divergent at the cycle125 and cycle133
   freezes, and are still divergent at the cycle138 freeze (brief
   lists git28 among 7 HELP-blocked, 2026-12-12) while the seat
   took this fill22 row meanwhile (E6, filed 21 s after the probe).
   Per-row routing, not seat-level verdicts, is the only reading
   that fits - the predecessor's falsifiable prediction (its lines
   260-271) remains open on the release side and confirmed on the
   no-release/parallel-refill side for a third wave.
6. **The 25-segment interleaves three non-allocated rows.** The
   segment's 11th, 13th and 14th commits are git8-plan30,
   git2-wave30 and git9-plan30, not allocated fill22 rows; the
   allocated 22 are a proper subsequence with order preserved
   22/22, and both window endpoints belong to allocated rows
   (git32 first, git23 last). Cohort audits that count only the
   allocation will misplace those three flips inside the window
   gaps (done gaps up to 6 s cover them, E2) but cannot misread
   the window's bounds.

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's fill22 brief (cycle138) - done `t_2612120340551d629f` 04:26:49Z, 25-row window 04:26:47Z-04:27:41Z, probe 04:30:34Z OPEN=0, blocked sibling flagged | 2026-12-12 | brief for row `t_261212043055e00a7c` | Tool, within 60d |
| 2 | tool: predecessor study for this landed row - squash test, lag discipline, two-row prediction for the blocked sibling | 2026-12-12 | `studies/git28-wave29-landing-1212.md:88-127,162-172,260-271` (landed by E1 commit) | Tool, within 60d |
| 3 | tool: sha discipline - linear single-parent lineage, READY SHA != LANDED SHA, row-id join key after squash | 2026-12-11 | `studies/evidence-sha-discipline-1210.md:107-117` | Tool, within 60d |
| 4 | tool: land gate + note parser - newest READY + SEEN-before + no FIX after + sha prefix; branch/sha only for READY/LANDED | 2026-12-09 (code read 2026-12-12) | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:107-130` | Tool, within 60d |
| 5 | tool: git28 fill24 blocked at 04:12:41Z freeze while peers landed; per-row path, no peer re-push | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | Tool, within 60d |
| 6 | method: HELP rows released by DECIDED + lander re-pass, zero seat re-pushes (2026-12-11 precedent) | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33` | Method, within 2y |
| 7 | tool: cohort segment + blob identity measured live (25 commits 04:24:18Z-04:25:00Z, blob `2a652a84ac8f`, order/lags recomputed) | 2026-12-12 | this worktree HEAD `f4ea304727ec`, `git log/show/rev-parse` read 2026-12-12T04:56Z | Tool, within 60d |
| 8 | tool: freshness rule - tool sources <=60d, method <=2y, else STALE | 2026-12-10 (code read 2026-12-12) | `tools/study_freshness_check.py:5-6,30` | Tool, within 60d |

In-threshold dated sources: 8 (rows 1-8), all dated 2026-12-09 or
later. Row 1 is brief-supplied hub evidence, labelled wherever
used; rows 2-8 are in-tree and were read 2026-12-11/2026-12-12.

## Ranked routing rules (criteria inherited, stated)

Criteria (from the 2026-12-12 predecessor, judgement 1-5):
gate-correct 0.30, per-row evidence 0.25, matches precedents 0.20,
low risk 0.15, speed 0.10. Scores re-derived 2026-12-12 with the
cycle138 data point (E5/E6) added; winner unchanged.

| Option | Gate-correct .30 | Per-row evidence .25 | Precedents .20 | Low risk .15 | Speed .10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify per row first, then route by that row's gate class | 5 | 5 | 5 | 4 | 4 | 4.75 |
| B. Seat-level inference (sibling landed => push/release the blocked row the same way) | 1 | 1 | 2 | 2 | 5 | 1.75 |
| C. Cite the LANDED sha as tested-work proof (or commit->done lag 149 s as READY->LANDED) | 2 | 2 | 2 | 1 | 4 | 2.05 |
| D. Same-sha re-push the blocked row, or wait for the next wake | 1 | 2 | 1 | 2 | 2 | 1.50 |

**Winner: Option A (4.75). First = do first: read the blocked
sibling's own newest notes and classify it by
`superleader/land_gate.py:110-159` before any mechanism is chosen
for it.** Then, in order: (2) verify any LANDED sha by content
(subject row key + ancestry + blob/diff, E1) before citing it, and
never cite commit->done lag as READY->LANDED (E3 says it is not
computable from this clone); (3) refill the seat in parallel -
blocked never counts as OPEN (E6, filed 21 s after the probe);
(4) read cohort order/latency from the full segment (E2), not
from the allocated subset's done cadence.

### Falsifiable prediction

For the release of git28's blocked sibling after 2026-12-12,
record: HELP round + ground quote, gate class, any DECIDED/repair
timestamp, release timestamp. Option A predicts a row-local event
(DECIDED on a landable READY, a new READY answering a FIX, or a
`brief_rel` change) strictly before release, with no evidence
inherited from the fill24b row's 04:26:49Z landing. A release with
none of those events, or a seat refill delayed until the blocked
row releases, refutes A. (Same prediction as the predecessor;
still open at the cycle138 freeze, E5 - and the refill happened
in parallel again, E6.)

## Limits

- SEEN/READY timestamps and the READY sha/by for row
  `t_2612120340551d629f` are hub data, absent from this clone
  (2026-12-12 grep: row id occurs only in its landed file). E3/E4
  state exactly what that absence does and does not allow; no
  READY->LANDED number is claimed.
- All done-note instants (04:26:47Z-04:27:41Z, probe 04:30:34Z)
  are brief-supplied. If they shifted, the derived lags (149 s,
  149-161 s, 225 s, 87473 s) shift with them; the commit-order
  finding (E2) and the equivalence verdict (E1) stand on in-tree
  git data.
- The branch ref for the landed row is absent locally
  (2026-12-12; no local or remote `burst/t_2612120340551d629f`
  ref), so branch-tip tree-diff equivalence is not claimed;
  equivalence is content-on-main only (subject + ancestry +
  blob), stated in E1.
- The blocked sibling's row id, HELP ground text, and round are
  not in this clone; gate class is left to rule 1, not guessed
  (as in the predecessor). Cohort context (E7: 11 READY awaiting
  verdicts, git15 `3adb381` evidence-only) is brief-supplied
  cycle138 state; the only in-tree corroboration for `3adb381`
  is its position and commit time as the segment's predecessor.
- The three non-allocated segment rows (E2/Finding 6) have no
  done-times in the brief; their flips inside the 54 s window
  are inferred from segment position and the 25-row window
  count, and are not asserted as individual instants.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave32-landing-1212.md`
  -> recorded in the row READY note and commit (this run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave32-landing-1212.md`
  -> exit 0, no STALE (this run, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> see READY/RESULT line this run.
- Diff hygiene: committed diff lists only
  `studies/git28-wave32-landing-1212.md`; the harness `opencode.json`
  edit present at session start is excluded, never staged.

## READY (row t_261212043055e00a7c)

READY burst/t_261212043055e00a7c - `studies/git28-wave32-landing-1212.md`;
branch/sha and CHECK output in the row note for this commit; branch
pushed by the supervisor.
