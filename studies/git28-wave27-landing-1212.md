# Wave27 landing audit (fill20): git28 landed row in the 25-commit flip, cycle125 cohort

Slug: `git28-wave27-landing-1212` · Seat: git28 · Landed row: t_261212015033fd563a (done 2026-12-12T02:27:49Z, brief) · This row: t_26121202350842c215

Study date: 2026-12-12.

Age classes (against the study date above): tool sources after
2026-10-13 (60 days); method sources after 2024-12-12 (2 years);
proven standards any age, flagged and excluded from the >=5 count.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's wave27 landing from hub/brief evidence:
  row `t_261212015033fd563a` done 2026-12-12T02:27:49Z inside the
  25-row burst flip 02:27:41Z-02:28:38Z; verify the squash
  equivalence myself (do not assume it); give the note chain
  claim/SEEN -> READY at/by/sha -> LANDED sha/at with timestamps,
  READY->LANDED latency where measurable, first-try or FIX-rounds;
  >=5 dated sources; ranked fleet lesson, first = do first. Note
  this seat's separate blocked row. Cite row ids + note timestamps,
  state freeze times, never invent numbers. One new file, no code.
- **BEST:** Reuse the settled predecessor for this exact seat and
  landed row, `studies/git28-tworow-landing-1212.md` (2026-12-12,
  the file the landed commit itself added), and the coded gate
  `superleader/land_gate.py:110-159` (newest READY + SEEN-before +
  no FIX after + sha prefix) plus `superleader/ready_note.py:107-130`
  (branch/sha filled only for READY/LANDED) instead of re-deriving
  them. Verify the 2026-12-12 cohort from the local git lineage
  directly: commit order, single-parent shape, blob identity at
  HEAD - all read live in this worktree 2026-12-12.
- **DATA:** Measured 2026-12-12T02:57Z in this worktree at HEAD
  `a6c08562fa2b`: target file absent (no stand-down; `studies/`
  holds 210 files, none with this slug, no `wave27` file exists);
  `tools/` holds only `study_freshness_check.py`, so
  `tools/test_study_door.py` does not exist in this clone and this
  embedded note is the door substitute. Live git: commit
  `c3cace14ccc5` at 2026-12-11T21:24:19-05:00 (= 2026-12-12T02:24:19Z),
  single parent `0898239b9f52`, adds only
  `studies/git28-tworow-landing-1212.md` (+276), ancestor of HEAD
  (26 commits between it and HEAD), blob `bb3882d7eccc` identical
  at the sha and at HEAD (diff empty). Hub note timestamps (done
  02:27:49Z, probe 02:34:33Z) are brief-supplied - hub notes are
  not stored in this clone.
- **PLAN:** This file only: squash-equivalence verdict first,
  evidence table (row ids + timestamps + source kind + freeze
  times), >=5 dated sources, ranked routing rules with the winner
  first, honest limits (READY timestamp not in clone), and the
  Check section. No code, no other file.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave27-landing-1212.md`
  returns >=5; evidence table carries row ids + timestamps with
  freeze times; >=5 dated in-threshold sources; ranked lesson,
  first = do first; freshness exit 0; full suite green; committed
  diff is this file only (the pre-existing harness `opencode.json`
  edit is excluded, never staged).

```
FILES: studies/git28-wave27-landing-1212.md (new)
```

## Question

On 2026-12-12 the burst lander flipped a 25-row cohort: brief
done-times 02:27:41Z-02:28:38Z (57 s derived), leader probe at
02:34:33Z found OPEN=0 on this seat (and the other allocated
seats). This seat's landed row is `t_261212015033fd563a` at
02:27:49Z - and, separately, this seat still holds a HELP-blocked
row (a different row, brief cycle125 freeze). Did the landed sha
really carry this row's tested work onto main (squash
equivalence, verified not assumed), what latency and ordering
does the flip show, first-try or FIX-rounds, and what does the
still-blocked sibling mean for routing the seat?

## Answer (one sentence)

**Squash-equivalent, verified in-tree**: `c3cace14ccc5` is a
single-parent commit, ancestor of HEAD, whose only change (the
276-line predecessor study) has a byte-identical blob at HEAD, and
the flip ran strictly in commit order - this seat 4th of the
20 allocated rows (4th of the 25-commit segment), commit->done
lag 210 s against a cohort range of 198-217 s, first-try on the
evidence in this clone (no FIX for this row anywhere in tree) -
while the seat's separate blocked row stayed blocked without
holding the seat, exactly the two-row shape the predecessor
predicted.

## Squash-equivalence verdict (verified, not assumed)

Brief instruction: "LANDED shas are the lander's note text - verify
squash equivalence yourself." The brief allocation for git28
supplies the done instant (02:27:49Z), not a sha string; the sha
below is self-derived from the lineage by the row-id join key
(row id in the subject), which is the surviving key after a
squash (`studies/evidence-sha-discipline-1210.md:107-117`,
2026-12-11: linear single-parent lineage, READY SHA != LANDED
SHA always). Verified 2026-12-12 in this worktree:

- `git show -s --format='%H %P %aI %cI %s' c3cace14ccc5` ->
  full sha `c3cace14ccc5cb05f62dea1e45a02e98d3009691`, single
  parent `0898239b9f526c42134eeaa0c34afbf3a4d55be2`, author =
  committer 2026-12-11T21:24:19-05:00 (= 2026-12-12T02:24:19Z),
  subject "SL-GOAL study git28-tworow-landing-1212 [fill21]
  (burst agent git28, row t_261212015033fd563a)".
- `git show --stat c3cace14ccc5` -> 1 file,
  `studies/git28-tworow-landing-1212.md` +276/-0, nothing else.
- `git merge-base --is-ancestor c3cace1 HEAD` -> yes;
  `git log c3cace1..HEAD | wc -l` -> 26.
- Blob identity: `git rev-parse
  c3cace1:studies/git28-tworow-landing-1212.md` and
  `HEAD:studies/git28-tworow-landing-1212.md` both
  `bb3882d7eccca589908084bed0e08f096373f51c`;
  `git diff c3cace1 HEAD -- studies/git28-tworow-landing-1212.md`
  empty. The landed change is on main unchanged today -
  equivalence holds by content, not by trust in the note.
- Limit, stated: the landed row's branch ref is absent in this
  clone (no `burst/t_261212015033fd563a` local or remote ref,
  2026-12-12 read), so a branch-tip-vs-squash tree-diff cannot
  be run here; what is proven is subject + single-parent +
  ancestry + blob identity on main, the same three-check test
  the predecessor used (2026-12-12).

LANDED (done) time vs commit clock: done 02:27:49Z minus commit
02:24:19Z = 210 s (derived 2026-12-12). Cohort lags (20 allocated
rows, recomputed 2026-12-12): 198-217 s; first allocated commit
02:24:12Z -> first done 02:27:41Z = 209 s; the lag drifts down
to 198 s for the last three rows (git8/git30/git2), whose commits
landed 19-68 s after the main pack - one batch-flip pass with a
catch-up tail, not 20 independent landings.

## Evidence boundary (freeze times)

- **Brief-supplied (labelled wherever used):** done note for
  `t_261212015033fd563a` at 2026-12-12T02:27:49Z; cohort window
  02:27:41Z-02:28:38Z (25 rows landed in 57 s); leader probe
  2026-12-12T02:34:33Z OPEN=0 on the allocated seats; cycle125
  freeze context (5 READY rows git1/git3/git4/git5/git6 awaiting
  verdicts, READYs 02:11-02:14Z; fill24: 23 rows still todo
  unclaimed; HELP-blocked 7 still blocked incl. git28's separate
  blocked row; git4 old row READY stands still blocked; git15
  PAUSED-note/FIX-row `t_261212021054a428f4` - evidence only, do
  not touch). Hub board notes are not stored in this clone
  (`.gitignore` excludes `.superleader/`, 2026-12-12 read).
- **In-tree, measured 2026-12-12:** commits `c3cace1`,
  `0898239` and the 25-commit segment table (committer times read
  live); blob identity above; `superleader/land_gate.py:110-159`;
  `superleader/ready_note.py:107-130`; predecessor study
  `studies/git28-tworow-landing-1212.md` (276 lines, read whole
  2026-12-12); carrier `tests/test_help_blocked_release_1210.py:133-135`;
  `tools/study_freshness_check.py:5-6,30`.
- **Freeze times:** segment commits 2026-12-12T02:24:12Z-
  02:25:20Z (68 s derived); allocated done-times
  02:27:41Z-02:28:38Z (57 s derived); leader probe 02:34:33Z
  (404 s after this seat's done note, 355 s after the last
  allocated done note, derived); row filing decoded from the row
  id `t_261212015033fd563a` = 2026-12-12T01:50:33Z (derived,
  YYMMDDHHMMSS decode per predecessor convention); this study's
  live reads 2026-12-12T02:57Z at HEAD `a6c08562fa2b`
  (commit time 2026-12-12T02:53:28Z).

## Evidence table

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git28 landed row `t_261212015033fd563a` (fill21 study `git28-tworow-landing-1212`) | filed 2026-12-12T01:50:33Z (id decode, derived); commit 2026-12-12T02:24:19Z; done 02:27:49Z (brief) | Commit `c3cace14ccc5`, single parent `0898239b9f52`, +276/-0 one file, subject carries seat + row id; ancestor of HEAD, blob `bb3882d7eccc` identical at sha and HEAD, diff empty (read live 2026-12-12). Filed->commit = 2026 s, commit->done = 210 s (derived) | Commit/blob in-tree; done instant brief-supplied |
| E2 | Cohort flip order (25-commit segment `dc13aad..e89b71a`) | commits 02:24:12Z-02:25:20Z; allocated done-notes 02:27:41Z-02:28:38Z | Segment = exactly 25 single-parent commits (`git log dc13aad^..e89b71a`, counted 2026-12-12): the 20 allocated study rows + git1 `4f01c64` + 4 SL-PLAN round-28 rows (git4 `608e5b4`, git3 `b3ef155`, git6 `cc0443d`, git5 `924eab8`). Done-time order (brief) == commit order for the 20 allocated rows, 20/20 recomputed 2026-12-12; git28 is 4th in both orders and 4th in the 25-segment; inter-done gaps 2-6 s; lags 198-217 s. The 5 non-allocated segment commits sit exactly at the larger allocated gaps (6 s at git39->git40 and git30->git2 plateaus) - inferred interleaving, labelled as inference, not a measured done-time | Commits in-tree; done times brief-supplied |
| E3 | Note chain for E1 row: claim/SEEN -> READY at/by/sha -> LANDED sha/at | READY at/by: not in clone; LANDED (done) 02:27:49Z (brief) | `ready_note.parse` (`superleader/ready_note.py:107-130`) fills branch/sha only for READY/LANDED; `land_gate.decide` (`superleader/land_gate.py:110-159`) requires newest READY + SEEN-before + no FIX after + sha prefix (`land_gate.py:137,147-159`). Hub SEEN/READY timestamps for this row are not stored in this clone, so READY->LANDED latency is NOT directly computable. Bound (proven, derived): a READY naming sha `c3cace1` cannot precede that commit (02:24:19Z), so 0 s <= READY->LANDED <= 210 s. 210 s is commit->done lag, a different quantity | Gate/parser in-tree; chain timestamps brief-supplied/absent |
| E4 | First-try? (FIX after READY) | landed/done 2026-12-12T02:27:49Z | No FIX note or FIX carrier for row `t_261212015033fd563a` exists in tree (grep 2026-12-12: the row id occurs only in its own landed file, 5 hits, all in `studies/git28-tworow-landing-1212.md`); the landed commit subject is preserved unchanged (row-id key intact, E1). First-try on clone evidence; a hub FIX-then-reREADY cycle would be invisible here and is not claimed either way | Absence grep 2026-12-12; commit in-tree |
| E5 | git28 blocked sibling (HELP-blocked 7 at cycle125 freeze; a DIFFERENT row) | still blocked at cycle125 freeze 2026-12-12 (brief); predecessor freezes 2026-12-11T04:12:41Z and 06:31:01Z | Brief (2026-12-12) lists git28 among 7 HELP-blocked (git13/21/28/29/41/5/6) and states several seats below landed DIFFERENT rows - blocked rows are separate. The blocked sibling was x3 at freeze 04:12:41Z while 12 landed (`tests/test_help_blocked_release_1210.py:133-135`, 2026-12-11) and has no release event (DECIDED/new READY/`brief_rel` change) in this clone across the predecessor, this wave, and the 02:34:33Z probe. Its row id is not in this clone and is not guessed | Carrier in-tree; cycle125 state brief-supplied |
| E6 | Seat state at probe | 2026-12-12T02:34:33Z | Leader probe OPEN=0 for this seat (brief); the seat nevertheless holds this fill20 row `t_26121202350842c215` and its blocked sibling (E5) - blocked is not OPEN and does not park the seat (H01 shape; predecessor Finding 5) | Brief-supplied probe; this row in-tree |
| E7 | Cohort context rows cited at freeze | READYs 02:11-02:14Z (brief) | 5 READY rows (git1/git3/git4/git5/git6) still await verdicts at cycle125 freeze - separate newer rows, not the segment commits of E2 (their ids are not in this clone); git5 is the round-2 FIX recovery. git15 row `t_261212021054a428f4` PAUSED-note/FIX-row with engine DECIDED - evidence only, untouched here. fill24: 23 rows todo unclaimed at freeze (runner pickup lag) - not duplicated by this allocation | Brief-supplied |

## Findings

1. **The LANDED claim verifies without trusting the note.** Single
   parent, row id in subject, ancestor of HEAD, blob-identical to
   HEAD (`bb3882d7...`, diff empty). That is the squash-equivalence
   test the brief asked for, and it passes by content. Any future
   cohort audit can run the same three checks (subject row key,
   ancestry, blob/diff) before citing a LANDED sha.
2. **The flip is one batch pass over a 25-commit segment, not 25
   landings.** Segment commits span 68 s, allocated done-notes
   57 s, order preserved 20/20 (E2, derived 2026-12-12), gaps
   2-6 s, lag 198-217 s. A "landing latency" measured from these
   done-times measures the lander's sequential flip cadence plus
   a short catch-up tail (last three lags 198-199 s), not per-row
   readiness.
3. **READY->LANDED latency for this row is bounded, not measured,
   and must not be faked with the 210 s figure.** SEEN and READY
   timestamps live on the hub (E3); the clone holds the commit
   clock and the brief's done instant only. The honest statement
   is the proven bound 0-210 s (READY naming `c3cace1` cannot
   precede 02:24:19Z). Studies that quote READY->LANDED for
   cycle125 rows need the hub event export, or must label the
   number as a bound/lag, as here.
4. **First-try, on available evidence.** No FIX for this row in
   tree (E4), subject preserved, one commit landed. The honest
   claim is "no FIX evidence in clone", bounded exactly as E5's
   blocked-state claim is bounded.
5. **Two rows, two verdicts, one seat - third confirmation.**
   The landed row (E1) and the blocked sibling (E5) diverged on
   2026-12-11, were still divergent at the predecessor's freezes,
   and are still divergent at the cycle125 freeze (brief lists
   git28 among 7 HELP-blocked, 2026-12-12) while the seat took
   this fill20 row meanwhile (E6). Per-row routing, not
   seat-level verdicts, is the only reading that fits - the
   predecessor's falsifiable prediction (its lines 233-242) is
   so far confirmed on the "no release" side.
6. **The 25-segment interleaves plan/double rows (E2).** The five
   non-allocated segment commits (4 SL-PLAN + git1 double) sit
   between allocated commits, and the allocated done-gaps widen
   exactly there. Cohort audits that count only study rows will
   misread the cadence; the segment, not the allocation, is the
   unit the lander flipped.

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's fill20 brief (cycle125) - done `t_261212015033fd563a` 02:27:49Z, 25-row window 02:27:41Z-02:28:38Z, probe 02:34:33Z OPEN=0, blocked sibling flagged | 2026-12-12 | brief for row `t_26121202350842c215` | Tool, within 60d |
| 2 | tool: predecessor study for this landed row - squash test, 180 s lag discipline, two-row prediction for the blocked sibling | 2026-12-12 | `studies/git28-tworow-landing-1212.md:84-138,192-206,233-242` (landed by E1 commit) | Tool, within 60d |
| 3 | tool: sha discipline - linear single-parent lineage, READY SHA != LANDED SHA, row-id join key after squash | 2026-12-11 | `studies/evidence-sha-discipline-1210.md:107-117` | Tool, within 60d |
| 4 | tool: land gate + note parser - newest READY + SEEN-before + no FIX after + sha prefix; branch/sha only for READY/LANDED | 2026-12-11 (code read 2026-12-12) | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:107-130` | Tool, within 60d |
| 5 | tool: git28 fill24 blocked x3 at 04:12:41Z freeze while peers landed; per-row path, no peer re-push | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | Tool, within 60d |
| 6 | method: HELP rows released by DECIDED + lander re-pass, zero seat re-pushes (2026-12-11 precedent) | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33` | Method, within 2y |
| 7 | tool: cohort segment + blob identity measured live (25 commits 02:24:12Z-02:25:20Z, blob `bb3882d7eccc`, order/lags recomputed) | 2026-12-12 | this worktree HEAD `a6c08562fa2b`, `git log/show/rev-parse` read 2026-12-12T02:57Z | Tool, within 60d |
| 8 | tool: freshness rule - tool sources <=60d, method <=2y, else STALE | 2026-12-12 (code read 2026-12-12) | `tools/study_freshness_check.py:5-6,30` | Tool, within 60d |

In-threshold dated sources: 8 (rows 1-8), all dated 2026-12-11 or
2026-12-12. Row 1 is brief-supplied hub evidence, labelled wherever
used; rows 2-8 are in-tree and were read 2026-12-11/2026-12-12.

## Ranked routing rules (criteria inherited, stated)

Criteria (from the 2026-12-12 predecessor, judgement 1-5):
gate-correct 0.30, per-row evidence 0.25, matches precedents 0.20,
low risk 0.15, speed 0.10. Scores re-derived 2026-12-12 with the
cycle125 data point (E5/E6) added; winner unchanged.

| Option | Gate-correct .30 | Per-row evidence .25 | Precedents .20 | Low risk .15 | Speed .10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify per row first, then route by that row's gate class | 5 | 5 | 5 | 4 | 4 | 4.75 |
| B. Seat-level inference (sibling landed => push/release the blocked row the same way) | 1 | 1 | 2 | 2 | 5 | 1.75 |
| C. Cite the LANDED sha as tested-work proof (or commit->done lag 210 s as READY->LANDED) | 2 | 2 | 2 | 1 | 4 | 2.05 |
| D. Same-sha re-push the blocked row, or wait for the next wake | 1 | 2 | 1 | 2 | 2 | 1.50 |

**Winner: Option A (4.75). First = do first: read the blocked
sibling's own newest notes and classify it by
`superleader/land_gate.py:110-159` before any mechanism is chosen
for it.** Then, in order: (2) verify any LANDED sha by content
(subject row key + ancestry + blob/diff, E1) before citing it, and
never cite commit->done lag as READY->LANDED (E3 gives the bound
instead); (3) refill the seat in parallel - blocked never counts
as OPEN (E6); (4) read cohort order/latency from the full segment
(E2), not from the allocated subset's done cadence.

### Falsifiable prediction

For the release of git28's blocked sibling after 2026-12-12,
record: HELP round + ground quote, gate class, any DECIDED/repair
timestamp, release timestamp. Option A predicts a row-local event
(DECIDED on a landable READY, a new READY answering a FIX, or a
`brief_rel` change) strictly before release, with no evidence
inherited from the fill21 row's 02:27:49Z landing. A release with
none of those events, or a seat refill delayed until the blocked
row releases, refutes A. (Same prediction as the predecessor,
still open at the cycle125 freeze, E5.)

## Limits

- SEEN/READY timestamps and the READY sha/by for row
  `t_261212015033fd563a` are hub data, absent from this clone
  (2026-12-12 grep: row id occurs only in its landed file). E3/E4
  state exactly what that absence does and does not allow; the
  0-210 s bound is proven from the commit clock, not measured
  from hub notes.
- All done-note instants (02:27:41Z-02:28:38Z, probe 02:34:33Z)
  are brief-supplied. If they shifted, the derived lags (210 s,
  198-217 s, 404 s, 355 s) shift with them; the commit-order
  finding (E2) and the equivalence verdict (E1) stand on in-tree
  git data.
- The branch ref for the landed row is absent locally
  (2026-12-12), so branch-tip tree-diff equivalence is not
  claimed; equivalence is content-on-main only (subject +
  ancestry + blob), stated in E1.
- The blocked sibling's row id, HELP ground text, and round are
  not in this clone; gate class is left to rule 1, not guessed
  (as in the predecessor). Cohort context (E7: 5 READY awaiting
  verdicts, fill24 23 todo, git15 evidence-only) is
  brief-supplied cycle125 state; no in-tree corroboration was
  found 2026-12-12 and none is claimed.
- The interleaving explanation for the wider done-gaps (E2,
  Finding 6) is labelled inference from segment order; the five
  non-allocated rows' done-times are not in the brief, so their
  flips inside the window are not asserted as fact.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave27-landing-1212.md`
  -> recorded in the row READY note and commit (this run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave27-landing-1212.md`
  -> exit 0, no STALE (this run, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> see READY/RESULT line this run.
- Diff hygiene: committed diff lists only
  `studies/git28-wave27-landing-1212.md`; the harness `opencode.json`
  edit present at session start is excluded, never staged.

## READY (row t_26121202350842c215)

READY burst/t_26121202350842c215 - `studies/git28-wave27-landing-1212.md`;
branch/sha and CHECK output in the row note for this commit; branch
pushed by the supervisor.
