# Wave29 landing audit (fill24b): git28 landed row in the 25-commit flip, cycle133 cohort

Slug: `git28-wave29-landing-1212` · Seat: git28 · Landed row: t_26121202350842c215 (done 2026-12-12T03:29:32Z, brief) · This row: t_2612120340551d629f

Study date: 2026-12-12.

Age classes (against the study date above): tool sources after
2026-10-13 (60 days); method sources after 2024-12-12 (2 years);
proven standards any age, flagged and excluded from the >=5 count.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's wave29 landing from hub/brief evidence:
  row `t_26121202350842c215` done 2026-12-12T03:29:32Z inside the
  25-row burst flip 03:28:45Z-03:29:55Z (brief); verify the squash
  equivalence myself (do not assume it); give the note chain
  claim/SEEN -> READY at/by/sha -> LANDED sha/at with timestamps,
  READY->LANDED latency where measurable, first-try or FIX-rounds;
  >=5 dated sources; ranked fleet lesson, first = do first. Note
  this seat's separate blocked row. Cite row ids + note timestamps,
  state freeze times, never invent numbers. One new file, no code.
- **BEST:** Reuse the settled predecessor for this exact seat and
  landed row, `studies/git28-wave27-landing-1212.md` (2026-12-12,
  the file the landed commit itself added), and the coded gate
  `superleader/land_gate.py:110-159` (newest READY + SEEN-before +
  no FIX after + sha prefix) plus `superleader/ready_note.py:107-130`
  (branch/sha filled only for READY/LANDED) instead of re-deriving
  them. Verify the 2026-12-12 cohort from the local git lineage
  directly: commit order, single-parent shape, blob identity at
  HEAD - all read live in this worktree 2026-12-12.
- **DATA:** Measured 2026-12-12T03:56Z in this worktree at HEAD
  `a6574fd07902`: target file absent (no stand-down; `studies/`
  holds 253 files, none with this slug, no `wave29` file exists);
  `tools/` holds only `study_freshness_check.py`, so
  `tools/test_study_door.py` does not exist in this clone and this
  embedded note is the door substitute. Live git: commit
  `8658839faede` at 2026-12-11T22:25:45-05:00 (= 2026-12-12T03:25:45Z),
  single parent `e746074c75f1`, adds only
  `studies/git28-wave27-landing-1212.md` (+311), ancestor of HEAD
  (17 commits between it and HEAD), blob `e976a4df2800` identical
  at the sha and at HEAD (diff empty). Hub note timestamps (done
  03:29:32Z, probe 03:40:27Z) are brief-supplied - hub notes are
  not stored in this clone.
- **PLAN:** This file only: squash-equivalence verdict first,
  evidence table (row ids + timestamps + source kind + freeze
  times), >=5 dated sources, ranked routing rules with the winner
  first, honest limits (READY timestamp not in clone), and the
  Check section. No code, no other file.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave29-landing-1212.md`
  returns >=5; evidence table carries row ids + timestamps with
  freeze times; >=5 dated in-threshold sources; ranked lesson,
  first = do first; freshness exit 0; full suite green; committed
  diff is this file only (the pre-existing harness `opencode.json`
  edit is excluded, never staged).

```
FILES: studies/git28-wave29-landing-1212.md (new)
```

## Question

On 2026-12-12 the burst lander flipped a 25-row cohort: brief
done-times 03:28:45Z-03:29:55Z (70 s derived); leader probe at
03:40:27Z found OPEN=0 on this seat (and the other allocated
seats). This seat's landed row is `t_26121202350842c215` at
03:29:32Z - the row that authored the wave27 study - and,
separately, this seat still holds a HELP-blocked row (a different
row, brief cycle133 freeze: HELP-blocked 7 still blocked incl.
git28). Did the landed sha really carry this row's tested work
onto main (squash equivalence, verified not assumed), what
latency and ordering does the flip show, first-try or FIX-rounds,
and what does the still-blocked sibling mean for routing the seat?

## Answer (one sentence)

**Squash-equivalent, verified in-tree**: `8658839faede` is a
single-parent commit, ancestor of HEAD, whose only change (the
311-line wave27 study) has a byte-identical blob at HEAD, and
the flip ran strictly in commit order - this seat 17th of the
25-commit segment (17th of the 24 allocated rows), commit->done
lag 227 s against an allocated cohort range of 200-233 s,
first-try on the evidence in this clone (no FIX for this row
anywhere in tree) - while the seat's separate blocked row stayed
blocked without holding the seat, for the third consecutive
freeze, exactly the two-row shape the predecessor predicted.

## Squash-equivalence verdict (verified, not assumed)

Brief instruction in the allocation line: the landed row is
supplied with its done instant (03:29:32Z), not a sha string;
the sha below is self-derived from the lineage by the row-id
join key (row id in the subject), which is the surviving key
after a squash (`studies/evidence-sha-discipline-1210.md:107-117`,
2026-12-11: linear single-parent lineage, READY SHA != LANDED
SHA always). Verified 2026-12-12 in this worktree:

- `git show -s --format='%H %P %aI %cI %s' 8658839` ->
  full sha `8658839faedef90e3208cd38da98413d1bfdbe2e`, single
  parent `e746074c75f1b04fc88ab44ac344aa45d826fc48`, author =
  committer 2026-12-11T22:25:45-05:00 (= 2026-12-12T03:25:45Z),
  subject "SL-GOAL study git28-wave27-landing-1212 [fill20]
  (burst agent git28, row t_26121202350842c215)".
- `git show --stat 8658839` -> 1 file,
  `studies/git28-wave27-landing-1212.md` +311/-0, nothing else.
- `git merge-base --is-ancestor 8658839 HEAD` -> yes;
  `git rev-list --count 8658839..HEAD` -> 17.
- Blob identity: `git rev-parse
  8658839:studies/git28-wave27-landing-1212.md` and
  `HEAD:studies/git28-wave27-landing-1212.md` both
  `e976a4df2800bf5a757d327a1662ac44088be0ec`;
  `git diff 8658839 HEAD -- studies/git28-wave27-landing-1212.md`
  empty (0 lines). The landed change is on main unchanged today -
  equivalence holds by content, not by trust in the note.
- Limit, stated: the landed row's branch ref is absent in this
  clone (no `burst/t_26121202350842c215` local or remote ref,
  2026-12-12 read), so a branch-tip-vs-squash tree-diff cannot
  be run here; what is proven is subject + single-parent +
  ancestry + blob identity on main, the same three-check test
  the predecessor used (2026-12-12).

LANDED (done) time vs commit clock: done 03:29:32Z minus commit
03:25:45Z = 227 s (derived 2026-12-12). Cohort lags (24 allocated
rows, recomputed 2026-12-12): 200-233 s; first allocated commit
03:24:53Z -> first done 03:28:45Z = 232 s; the lag compresses to
200 s for the last allocated row (git24) - one batch-flip pass
with a catch-up tail, not 24 independent landings.

## Evidence boundary (freeze times)

- **Brief-supplied (labelled wherever used):** done note for
  `t_26121202350842c215` at 2026-12-12T03:29:32Z; cohort window
  03:28:45Z-03:29:55Z (25 rows landed in 70 s derived); leader probe
  2026-12-12T03:40:27Z OPEN=0 on the allocated seats; cycle133
  freeze context (7 READY rows git2/git3/git4/git5/git7/git8/git29
  awaiting verdicts; fill15/fill3/fill2: 20 claimed-stuck BURST
  brief-404 rows - this brief was readable, so no BRIEF-MIRROR
  wait applied here; git15 row pause/FIX landed on fleet main
  `405c3d3` - evidence only, do not touch; HELP-blocked 7 still
  blocked incl. git28's separate blocked row). Hub board notes are
  not stored in this clone (`.gitignore` excludes `.superleader/`,
  2026-12-12 read).
- **In-tree, measured 2026-12-12:** commit `8658839`,
  `e746074` and the 25-commit segment table (committer times read
  live); blob identity above; `superleader/land_gate.py:110-159`;
  `superleader/ready_note.py:107-130`; predecessor study
  `studies/git28-wave27-landing-1212.md` (311 lines, read whole
  2026-12-12); carrier `tests/test_help_blocked_release_1210.py:133-135`;
  `tools/study_freshness_check.py:5-6,30`.
- **Freeze times:** segment commits 2026-12-12T03:24:53Z-
  03:26:33Z (100 s derived); allocated done-times
  03:28:45Z-03:29:51Z (66 s derived, the 25th window row closes
  at 03:29:55Z per brief); leader probe 03:40:27Z
  (655 s after this seat's done note, derived); row filing decoded
  from the row id `t_26121202350842c215` = 2026-12-12T02:35:08Z
  (derived, YYMMDDHHMMSS decode per predecessor convention);
  this row `t_2612120340551d629f` filed 2026-12-12T03:40:55Z
  (same decode, 28 s after the probe); this study's live reads
  2026-12-12T03:56Z at HEAD `a6574fd07902`
  (commit time 2026-12-12T03:53:11Z).

## Evidence table

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git28 landed row `t_26121202350842c215` (fill20 study `git28-wave27-landing-1212`) | filed 2026-12-12T02:35:08Z (id decode, derived); commit 2026-12-12T03:25:45Z; done 03:29:32Z (brief) | Commit `8658839faede`, single parent `e746074c75f1`, +311/-0 one file, subject carries seat + row id; ancestor of HEAD (17 commits ahead), blob `e976a4df2800` identical at sha and HEAD, diff empty (read live 2026-12-12). Filed->commit = 3037 s, commit->done = 227 s (derived) | Commit/blob in-tree; done instant brief-supplied |
| E2 | Cohort flip order (25-commit segment `6fcf5e0^..8818f13`) | commits 03:24:53Z-03:26:33Z; allocated done-notes 03:28:45Z-03:29:51Z | Segment = exactly 25 single-parent commits (`git rev-list --count 6fcf5e0^..8818f13` = 25, each 1 parent, counted 2026-12-12): the 24 allocated rows + git6 `8818f13` (SL-G c14 study, segment-last). Done-time order (brief) == commit order for the 24 allocated rows, 24/24 recomputed 2026-12-12; git28 is 17th in both orders and 17th in the 25-segment; inter-done gaps 2-3 s; allocated lags 200-233 s. The 25th window close (03:29:55Z) sits 4 s after the last allocated done (git24 03:29:51Z) - consistent with git6 flipping last, labelled inference, its done-time is not in the brief | Commits in-tree; done times brief-supplied |
| E3 | Note chain for E1 row: claim/SEEN -> READY at/by/sha -> LANDED sha/at | READY at/by: not in clone; LANDED (done) 03:29:32Z (brief) | `ready_note.parse` (`superleader/ready_note.py:107-130`) fills branch/sha only for READY/LANDED; `land_gate.decide` (`superleader/land_gate.py:110-159`) requires newest READY + SEEN-before + no FIX after + sha prefix (`land_gate.py:137,147-159`). Hub SEEN/READY timestamps for this row are not stored in this clone, so READY->LANDED latency is NOT directly computable from this clone; the 227 s figure is commit->done lag (squash clock to done note), a different quantity, and is not presented as READY->LANDED | Gate/parser in-tree; chain timestamps brief-supplied/absent |
| E4 | First-try? (FIX after READY) | landed/done 2026-12-12T03:29:32Z | No FIX note or FIX carrier for row `t_26121202350842c215` exists in tree (grep 2026-12-12: the row id occurs only in its own landed file, 5 hits, all in `studies/git28-wave27-landing-1212.md`, plus this study's brief allocation); the landed commit subject is preserved unchanged (row-id key intact, E1). First-try on clone evidence; a hub FIX-then-reREADY cycle would be invisible here and is not claimed either way | Absence grep 2026-12-12; commit in-tree |
| E5 | git28 blocked sibling (HELP-blocked 7 at cycle133 freeze; a DIFFERENT row) | still blocked at cycle133 freeze 2026-12-12 (brief); blocked already at freeze 2026-12-11T04:12:41Z and at the wave27/cycle125 freeze 2026-12-12T02:34:33Z (predecessor) | Brief (2026-12-12) lists git28 among 7 HELP-blocked and states blocked rows are separate from the landed ones. The blocked sibling was x3 at freeze 04:12:41Z on 2026-12-11 while 12 landed (`tests/test_help_blocked_release_1210.py:133-135`, 2026-12-11), still blocked at the cycle125 probe, and still blocked at the cycle133 probe 03:40:27Z - 84466 s (23h27m46s derived) after the 2026-12-11 freeze - across two landed git28 rows (fill21, fill20) meanwhile. Its row id is not in this clone and is not guessed | Carrier in-tree; cycle133 state brief-supplied |
| E6 | Seat state at probe | 2026-12-12T03:40:27Z | Leader probe OPEN=0 for this seat (brief); the seat nevertheless holds this fill24b row `t_2612120340551d629f` (filed 03:40:55Z decode, 28 s after the probe) and its blocked sibling (E5) - blocked is not OPEN and does not park the seat (H01 shape; predecessor Finding 5, second wave running) | Brief-supplied probe; this row in-tree |
| E7 | Cohort context rows cited at freeze | READYs awaiting verdicts at cycle133 freeze (brief) | 7 READY rows (git2/git3/git4/git5/git7/git8/git29) still await verdicts at cycle133 freeze - separate newer rows, not the segment commits of E2 (their ids are not in this clone). git15 pause/FIX `405c3d3` on fleet main - evidence only, untouched here. fill15/fill3/fill2 20 claimed-stuck brief-404 rows did not apply to this brief (readable) | Brief-supplied |

## Findings

1. **The LANDED claim verifies without trusting the note.** Single
   parent, row id in subject, ancestor of HEAD, blob-identical to
   HEAD (`e976a4df...`, diff empty). That is the squash-equivalence
   test the brief asked for, and it passes by content. Any future
   cohort audit can run the same three checks (subject row key,
   ancestry, blob/diff) before citing a LANDED sha.
2. **The flip is one batch pass over a 25-commit segment, not 25
   landings.** Segment commits span 100 s, allocated done-notes
   66 s, order preserved 24/24 (E2, derived 2026-12-12), gaps
   2-3 s, lags 200-233 s. A "landing latency" measured from these
   done-times measures the lander's sequential flip cadence plus
   a short catch-up tail (last allocated lag 200 s, commits
   bunching wider gaps 11-12 s near the tail while done-gaps stay
   2-3 s), not per-row readiness.
3. **READY->LANDED latency for this row is not measurable from
   this clone, and must not be faked with the 227 s figure.**
   SEEN and READY timestamps live on the hub (E3); the clone holds
   the squash commit clock and the brief's done instant only.
   Studies that quote READY->LANDED for cycle133 rows need the
   hub event export, or must label the number as what it is
   (commit->done lag), as here.
4. **First-try, on available evidence.** No FIX for this row in
   tree (E4), subject preserved, one commit landed. The honest
   claim is "no FIX evidence in clone", bounded exactly as E5's
   blocked-state claim is bounded.
5. **Two rows, two verdicts, one seat - third confirmation.**
   The landed row (E1) and the blocked sibling (E5) diverged on
   2026-12-11, were still divergent at the predecessor's freezes,
   and are still divergent at the cycle133 freeze (brief lists
   git28 among 7 HELP-blocked, 2026-12-12) while the seat took
   this fill24b row meanwhile (E6, filed 28 s after the probe).
   Per-row routing, not seat-level verdicts, is the only reading
   that fits - the predecessor's falsifiable prediction (its lines
   256-266) remains open on the release side and confirmed on
   the no-release/parallel-refill side for a second wave.
6. **The 25-segment interleaves one non-study row.** The segment's
   last commit is a coded SL-G row (git6 `8818f13`), not an
   allocated study; the allocated 24 are a proper subsequence with
   order preserved 24/24. Cohort audits that count only the
   allocation will misread the window's closing instant (03:29:55Z
   belongs, by labelled inference, to the segment-last row).

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's fill24b brief (cycle133) - done `t_26121202350842c215` 03:29:32Z, 25-row window 03:28:45Z-03:29:55Z, probe 03:40:27Z OPEN=0, blocked sibling flagged | 2026-12-12 | brief for row `t_2612120340551d629f` | Tool, within 60d |
| 2 | tool: predecessor study for this landed row - squash test, 210 s lag discipline, two-row prediction for the blocked sibling | 2026-12-12 | `studies/git28-wave27-landing-1212.md:87-128,160-170,256-266` (landed by E1 commit) | Tool, within 60d |
| 3 | tool: sha discipline - linear single-parent lineage, READY SHA != LANDED SHA, row-id join key after squash | 2026-12-11 | `studies/evidence-sha-discipline-1210.md:107-117` | Tool, within 60d |
| 4 | tool: land gate + note parser - newest READY + SEEN-before + no FIX after + sha prefix; branch/sha only for READY/LANDED | 2026-12-09 (code read 2026-12-12) | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:107-130` | Tool, within 60d |
| 5 | tool: git28 fill24 blocked at 04:12:41Z freeze while peers landed; per-row path, no peer re-push | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | Tool, within 60d |
| 6 | method: HELP rows released by DECIDED + lander re-pass, zero seat re-pushes (2026-12-11 precedent) | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33` | Method, within 2y |
| 7 | tool: cohort segment + blob identity measured live (25 commits 03:24:53Z-03:26:33Z, blob `e976a4df2800`, order/lags recomputed) | 2026-12-12 | this worktree HEAD `a6574fd07902`, `git log/show/rev-parse` read 2026-12-12T03:56Z | Tool, within 60d |
| 8 | tool: freshness rule - tool sources <=60d, method <=2y, else STALE | 2026-12-10 (code read 2026-12-12) | `tools/study_freshness_check.py:5-6,30` | Tool, within 60d |

In-threshold dated sources: 8 (rows 1-8), all dated 2026-12-09 or
later. Row 1 is brief-supplied hub evidence, labelled wherever
used; rows 2-8 are in-tree and were read 2026-12-11/2026-12-12.

## Ranked routing rules (criteria inherited, stated)

Criteria (from the 2026-12-12 predecessor, judgement 1-5):
gate-correct 0.30, per-row evidence 0.25, matches precedents 0.20,
low risk 0.15, speed 0.10. Scores re-derived 2026-12-12 with the
cycle133 data point (E5/E6) added; winner unchanged.

| Option | Gate-correct .30 | Per-row evidence .25 | Precedents .20 | Low risk .15 | Speed .10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify per row first, then route by that row's gate class | 5 | 5 | 5 | 4 | 4 | 4.75 |
| B. Seat-level inference (sibling landed => push/release the blocked row the same way) | 1 | 1 | 2 | 2 | 5 | 1.75 |
| C. Cite the LANDED sha as tested-work proof (or commit->done lag 227 s as READY->LANDED) | 2 | 2 | 2 | 1 | 4 | 2.05 |
| D. Same-sha re-push the blocked row, or wait for the next wake | 1 | 2 | 1 | 2 | 2 | 1.50 |

**Winner: Option A (4.75). First = do first: read the blocked
sibling's own newest notes and classify it by
`superleader/land_gate.py:110-159` before any mechanism is chosen
for it.** Then, in order: (2) verify any LANDED sha by content
(subject row key + ancestry + blob/diff, E1) before citing it, and
never cite commit->done lag as READY->LANDED (E3 says it is not
computable from this clone); (3) refill the seat in parallel -
blocked never counts as OPEN (E6, filed 28 s after the probe);
(4) read cohort order/latency from the full segment (E2), not
from the allocated subset's done cadence.

### Falsifiable prediction

For the release of git28's blocked sibling after 2026-12-12,
record: HELP round + ground quote, gate class, any DECIDED/repair
timestamp, release timestamp. Option A predicts a row-local event
(DECIDED on a landable READY, a new READY answering a FIX, or a
`brief_rel` change) strictly before release, with no evidence
inherited from the fill20 row's 03:29:32Z landing. A release with
none of those events, or a seat refill delayed until the blocked
row releases, refutes A. (Same prediction as the predecessor;
still open at the cycle133 freeze, E5 - and the refill happened
in parallel again, E6.)

## Limits

- SEEN/READY timestamps and the READY sha/by for row
  `t_26121202350842c215` are hub data, absent from this clone
  (2026-12-12 grep: row id occurs only in its landed file). E3/E4
  state exactly what that absence does and does not allow; no
  READY->LANDED number is claimed.
- All done-note instants (03:28:45Z-03:29:55Z, probe 03:40:27Z)
  are brief-supplied. If they shifted, the derived lags (227 s,
  200-233 s, 655 s, 84466 s) shift with them; the commit-order
  finding (E2) and the equivalence verdict (E1) stand on in-tree
  git data.
- The branch ref for the landed row is absent locally
  (2026-12-12; no local or remote `burst/t_26121202350842c215`
  ref), so branch-tip tree-diff equivalence is not claimed;
  equivalence is content-on-main only (subject + ancestry +
  blob), stated in E1.
- The blocked sibling's row id, HELP ground text, and round are
  not in this clone; gate class is left to rule 1, not guessed
  (as in the predecessor). Cohort context (E7: 7 READY awaiting
  verdicts, git15 evidence-only) is brief-supplied cycle133
  state; no in-tree corroboration was found 2026-12-12 and none
  is claimed.
- The git6-last attribution for the 03:29:55Z window close (E2,
  Finding 6) is labelled inference from segment order; git6's
  done-time is not in the brief, so its flip inside the window
  is not asserted as fact.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave29-landing-1212.md`
  -> recorded in the row READY note and commit (this run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave29-landing-1212.md`
  -> exit 0, no STALE (this run, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> see READY/RESULT line this run.
- Diff hygiene: committed diff lists only
  `studies/git28-wave29-landing-1212.md`; the harness `opencode.json`
  edit present at session start is excluded, never staged.

## READY (row t_2612120340551d629f)

READY burst/t_2612120340551d629f - `studies/git28-wave29-landing-1212.md`;
branch/sha and CHECK output in the row note for this commit; branch
pushed by the supervisor.
