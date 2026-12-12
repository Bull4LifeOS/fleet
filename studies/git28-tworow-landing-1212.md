# Two-row landing audit (fill21): git28 landed row vs blocked sibling, cycle121 cohort

Slug: `git28-tworow-landing-1212` · Seat: git28 · Landed row: t_261212004534edfc3a · This row: t_261212015033fd563a

Study date: 2026-12-12.

Age classes (against the study date above): tool sources after
2026-10-13 (60 days); method sources after 2024-12-12 (2 years);
proven standards any age, flagged and excluded from the >=5 count.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's cycle121 landing from hub/brief evidence:
  row `t_261212004534edfc3a` LANDED sha `5b8b09c47b64` at
  2026-12-12T01:42:36Z, inside the 23-row burst flip
  01:42:24Z-01:43:19Z; verify the squash equivalence myself (do not
  assume it); address the blocked sibling row (a different row) that
  the brief flags; give the note chain SEEN/BURST/mirror -> READY ->
  LANDED with timestamps, READY->LANDED latency where measurable,
  first-try or not, >=5 dated sources, ranked fleet lesson first =
  do first. Cite row ids + note timestamps, state freeze times,
  never invent numbers. One new file, no code changed.
- **BEST:** Reuse the settled predecessor for this exact landed row,
  `studies/own-two-row-update-1210.md` (2026-12-12, the file that
  LANDED sha itself added), and the coded gate
  `superleader/land_gate.py:110-159` (newest READY + SEEN-before +
  no FIX after + sha prefix) plus `superleader/ready_note.py:84-130`
  (parsed kinds READY/LANDED/SEEN/FIX only, HELP is prose) instead
  of re-deriving them. Verify the 2026-12-12 cohort from the local
  git lineage directly: commit order, single-parent shape, blob
  identity at HEAD - all read live in this worktree 2026-12-12.
- **DATA:** Measured 2026-12-12T01:56Z in this worktree at HEAD
  `73d19559f212`: target file absent (no stand-down; `studies/`
  holds 164 files, none with this slug); `tools/` holds only
  `study_freshness_check.py`, so `tools/test_study_door.py` does
  not exist in this clone and this embedded note is the door
  substitute. Live git: commit `5b8b09c47b64` at
  2026-12-11T20:39:36-05:00 (= 2026-12-12T01:39:36Z), single parent
  `159dda8d6eb3`, adds only `studies/own-two-row-update-1210.md`
  (+259), ancestor of HEAD with 18 commits between it and HEAD,
  blob `7d970af634c8` identical at the sha and at HEAD (diff empty).
  Hub note timestamps (LANDED 01:42:36Z, probe 01:49:57Z) are
  brief-supplied - hub notes are not stored in this clone.
- **PLAN:** This file only: squash-equivalence verdict first,
  evidence table (row ids + timestamps + source kind + freeze
  times), >=5 dated sources, ranked routing rules with the winner
  first, honest limits (READY timestamp not in clone), and the
  Check section. No code, no other file.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-tworow-landing-1212.md`
  returns >=5; evidence table carries row ids + timestamps with
  freeze times; >=5 dated in-threshold sources; ranked lesson,
  first = do first; freshness exit 0; full suite green; committed
  diff is this file only (the pre-existing harness `opencode.json`
  edit is excluded, never staged).

```
FILES: studies/git28-tworow-landing-1212.md (new)
```

## Question

On 2026-12-12 the burst lander flushed a 23-row READY cohort: brief
LANDED notes 01:42:24Z-01:43:19Z, leader probe at 01:49:57Z found
OPEN=0 on this seat (and 20 others). This seat's landed row is
`t_261212004534edfc3a` at 01:42:36Z (sha `5b8b09c47b64`) - and its
blocked sibling row is a different row, still HELP-blocked. Did the
landed sha really carry this row's tested work onto main (squash
equivalence, verified not assumed), what latency and ordering does
the flip show, and what does the still-blocked sibling mean for
routing the seat?

Answer in one sentence: **squash-equivalent, verified in-tree**:
`5b8b09c47b64` is a single-parent commit, ancestor of HEAD, whose
only change (the 259-line predecessor study) has a byte-identical
blob at HEAD, so the LANDED note's claim survives independent
checking; the flip ran strictly in commit order at 2-3 s intervals
(this seat 6th of 23, commit->LANDED lag 180 s against a cohort
181-182 s), first-try on the evidence in this clone (no FIX for
this row anywhere in tree), and the blocked fill24 sibling stayed
blocked without holding the seat - it took this fill21 row while
blocked, exactly as the predecessor predicted.

## Squash-equivalence verdict (verified, not assumed)

Brief instruction: "LANDED shas below are the lander's own note
text - verify squash equivalence yourself, do not assume it."
Verified 2026-12-12 in this worktree:

- `git show -s --format='%H %P %aI %cI %s' 5b8b09c47b64` ->
  full sha `5b8b09c47b64c41fe970b571419d531e2fe81a4a`, single
  parent `159dda8d6eb3b3dfeadb20a91e7b7fdbab22478c`, author =
  committer 2026-12-11T20:39:36-05:00 (= 2026-12-12T01:39:36Z),
  subject "SL-GOAL study own-two-row-update-1210 [fill27] (burst
  agent git28, row t_261212004534edfc3a)" - the row id is in the
  subject, which is the surviving join key after a squash
  (`studies/evidence-sha-discipline-1210.md:110-117`, 2026-12-11:
  linear single-parent lineage, READY SHA != LANDED SHA always).
- `git show --stat 5b8b09c47b64` -> 1 file,
  `studies/own-two-row-update-1210.md` +259/-0, nothing else.
- `git merge-base --is-ancestor 5b8b09c47b64 HEAD` -> yes;
  `git log 5b8b09c47b64..HEAD | wc -l` -> 18.
- Blob identity: `git rev-parse 5b8b09c47b64:studies/own-two-row-update-1210.md`
  and `HEAD:studies/own-two-row-update-1210.md` both
  `7d970af634c84e214f2580471cad878965338aaf`; `git diff
  5b8b09c47b64 HEAD -- studies/own-two-row-update-1210.md` empty.
  The landed change is on main unchanged today - equivalence holds
  by content, not by trust in the note.

LANDED note time vs commit clock: LANDED 01:42:36Z minus commit
01:39:36Z = 180 s (derived 2026-12-12). Cohort lags: first commit
01:39:23Z -> first note 01:42:24Z = 181 s; last commit 01:40:17Z ->
last note 01:43:19Z = 182 s. One batch-flip lag (~180 s), not 23
independent landings.

## Evidence boundary (freeze times)

- **Brief-supplied (labelled wherever used):** LANDED note
  `5b8b09c47b64` at 2026-12-12T01:42:36Z for row
  `t_261212004534edfc3a`; cohort window 01:42:24Z-01:43:19Z (23
  rows); leader probe 2026-12-12T01:49:57Z OPEN=0 on 21 seats;
  cycle121 freeze context (fill8+fill17 25 rows still todo
  unclaimed; HELP-blocked 7 incl. git28's blocked row; FIX->todo
  git5/git14/git41 cited as cohort context only). Hub board notes
  are not stored in this clone (`.gitignore` excludes
  `.superleader/`, 2026-12-12 read).
- **In-tree, measured 2026-12-12:** commits `5b8b09c`, `159dda8`
  and the 23-commit cohort table (author times read live);
  blob identity above; `superleader/land_gate.py:110-159`;
  `superleader/ready_note.py:84-130`; predecessor study
  `studies/own-two-row-update-1210.md` (259 lines, read whole
  2026-12-12); carrier `tests/test_help_blocked_release_1210.py:133-135`.
- **Freeze times:** cohort commits 2026-12-12T01:39:23Z-01:40:17Z
  (54 s derived); LANDED notes 01:42:24Z-01:43:19Z (55 s derived);
  leader probe 01:49:57Z (441 s after this seat's LANDED note,
  derived); predecessor blocked freezes 2026-12-11T04:12:41Z and
  06:31:01Z; this study's live reads 2026-12-12T01:56Z at HEAD
  `73d19559f212`.

## Evidence table

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git28 landed row `t_261212004534edfc3a` (fill27 study `own-two-row-update-1210`) | commit 2026-12-12T01:39:36Z; LANDED note 01:42:36Z (brief) | Commit `5b8b09c47b64`, single parent `159dda8`, +259/-0 one file, subject carries seat + row id; ancestor of HEAD, blob `7d970af6` identical at sha and HEAD, diff empty (read live 2026-12-12). Commit->LANDED = 180 s (derived) | Commit/blob in-tree; LANDED instant brief-supplied |
| E2 | Cohort flip order (23 rows) | commits 01:39:23Z-01:40:17Z; notes 01:42:24Z-01:43:19Z | LANDED-note order (brief times sorted) == commit order exactly (23/23, recomputed 2026-12-12); inter-note gaps 2-3 s; git28 is 6th in both orders; first/last lags 181 s / 182 s (derived) | Commits in-tree; note times brief-supplied |
| E3 | Note chain for E1 row: SEEN/BURST/mirror -> READY -> LANDED | READY at/by: not in clone; LANDED 01:42:36Z (brief) | `ready_note.parse` (`superleader/ready_note.py:107-130`) fills branch/sha only for READY/LANDED; `land_gate.decide` (`superleader/land_gate.py:110-159`) requires newest READY + SEEN-before + no FIX after + sha prefix. The hub SEEN/READY timestamps for this row are not stored in this clone, so READY->LANDED latency is NOT computable here - 180 s is commit->note lag, a different quantity | Gate/parser in-tree; chain timestamps brief-supplied/absent |
| E4 | First-try? (FIX after READY) | landed 2026-12-12T01:42:36Z | No FIX note or FIX carrier for row `t_261212004534edfc3a` exists in tree (grep 2026-12-12: the row id occurs only in its own landed file); the landed commit subject is preserved unchanged (row-id key intact, E1). First-try on clone evidence; a hub FIX-then-reREADY cycle would be invisible here and is not claimed either way | Absence grep 2026-12-12; commit in-tree |
| E5 | git28 blocked sibling (fill24; row id not in tree - a DIFFERENT row) | blocked at freeze 2026-12-11T04:12:41Z; HELP r13 re-post 06:27:38Z; listed among 7 HELP-blocked at cycle121 freeze (brief, 2026-12-12) | One of x3 blocked HELP rows (git13/git28/git29) at 04:12:41Z while 12 landed 04:10:58Z-04:12:45Z (`tests/test_help_blocked_release_1210.py:133-135`); blocked span to r13 = 8097 s (derived); brief for this study (2026-12-12) still lists git28 among the 7 HELP-blocked. No release event (DECIDED/new READY/`brief_rel` change) in this clone | Carrier in-tree; r13 + cycle121 state brief-supplied |
| E6 | Seat state at probe | 2026-12-12T01:49:57Z | Leader probe OPEN=0 for this seat (brief); seat nevertheless holds this fill21 row `t_261212015033fd563a` - blocked (E5) is not OPEN and does not park the seat (H01 shape, predecessor Finding 6) | Brief-supplied probe; this row in-tree |
| E7 | Cohort controls: git1/git2 double-landings | LANDED pairs 01:42:49Z+01:43:17Z (git1), 01:42:34Z+01:43:19Z (git2) (brief) | Both seats' two shas are in the 23-commit table (E2) at commit ranks 11/22 and 5/23; same-seat double landing is two rows flipped in one batch pass, order preserved - no special same-seat path needed | Commits in-tree; note times brief-supplied |
| E8 | Cohort context rows (not this seat) | FIX->todo 2026-12-12 (brief) | git5 `t_261212004828d58736`, git14 `t_2612120048395b90af`, git41 `t_26121200484947d669` went FIX->todo (main-conflict rebases) and keep their FIX rows; 23 LANDED + 3 FIX->todo = 26-source cohort (brief arithmetic, 2026-12-12) - cited as context only, their commits are absent from E2's table | Brief-supplied |
| E9 | Predecessor verdict being updated | landed 2026-12-12T01:42:36Z (this audit's E1) | `studies/own-two-row-update-1210.md:65-70,203-214` (2026-12-12): route per row, classify fill24 by its own notes first, blocked never counts OPEN. This study's E5/E6 are that prediction's next data point | Landed study in-tree |

## Findings

1. **The LANDED claim verifies without trusting the note.** Single
   parent, row id in subject, ancestor of HEAD, blob-identical to
   HEAD (`7d970af6...`, diff empty). That is the squash-equivalence
   test the brief asked for, and it passes by content. Any future
   cohort audit can run the same three checks (subject row key,
   ancestry, blob/diff) before citing a LANDED sha.
2. **The flip is one batch, not 23 landings.** Commit window 54 s,
   note window 55 s, note order == commit order 23/23, gaps 2-3 s,
   lag 180-182 s throughout (E2, derived 2026-12-12). A "landing
   latency" measured from these note times measures the lander's
   sequential flip cadence, not per-row readiness.
3. **READY->LANDED latency for this row is not measurable from the
   clone, and must not be faked with the 180 s figure.** SEEN and
   READY timestamps live on the hub (E3); the clone holds the
   commit clock and the brief's LANDED instant only. 180 s is
   commit->note lag. Studies that quote READY->LANDED for
   cycle121 rows need the hub event export, or must label the
   number as lag, as here.
4. **First-try, on available evidence.** No FIX for this row in
   tree (E4), subject preserved, one commit landed. The honest
   claim is "no FIX evidence in clone", bounded exactly as E5's
   blocked-state claim is bounded.
5. **Two rows, two verdicts, one seat - again.** The landed row
   (E1) and the blocked fill24 sibling (E5) diverged on
   2026-12-11 and are still divergent at the cycle121 freeze
   (brief lists git28 among 7 HELP-blocked, 2026-12-12): the
   sibling has no release event in tree across two freezes
   (04:12:41Z, 06:31:01Z) plus the 01:49:57Z probe. The seat took
   this fill21 row meanwhile (E6) - per-row routing, not
   seat-level verdicts, is the only reading that fits.
6. **Same-seat doubles (git1/git2, E7) need no special rule.** Two
   READY rows on one seat flip as two independent rows in commit
   order in the same batch; the gate decides per row
   (`land_gate.py:110-159`), so a double landing is unremarkable
   once per-row evidence is the unit.

## Sources

| # | Name | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's fill21 brief (cycle121) - LANDED `5b8b09c47b64` 01:42:36Z, 23-row window, probe 01:49:57Z OPEN=0, blocked sibling flagged | 2026-12-12 | brief for row `t_261212015033fd563a` | Tool, within 60d |
| 2 | tool: predecessor study for this landed row - per-row routing, fill24 HELP r13, blocked span 8097 s | 2026-12-12 | `studies/own-two-row-update-1210.md:65-70,93-110,203-224` (landed by E1 commit) | Tool, within 60d |
| 3 | tool: sha discipline - linear single-parent lineage, READY SHA != LANDED SHA, row-id join key, squash breaks ancestry derivation | 2026-12-11 | `studies/evidence-sha-discipline-1210.md:29-35,107-129` | Tool, within 60d |
| 4 | tool: land gate + note parser - newest READY + SEEN-before + no FIX after + sha prefix; kinds READY/LANDED/SEEN/FIX only | 2026-12-11 (code read 2026-12-12) | `superleader/land_gate.py:110-159`; `superleader/ready_note.py:84-130` | Tool, within 60d |
| 5 | tool: git28 fill24 blocked x3 at 04:12:41Z freeze while 12 landed 04:10:58Z-04:12:45Z | 2026-12-11 | `tests/test_help_blocked_release_1210.py:133-135` | Tool, within 60d |
| 6 | method: HELP rows released by DECIDED + lander re-pass, zero seat re-pushes (00:17Z precedent) | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33,55-60` | Method, within 2y |
| 7 | tool: cohort commit table + blob identity measured live (23 commits 01:39:23Z-01:40:17Z, blob `7d970af6`) | 2026-12-12 | this worktree HEAD `73d19559f212`, `git log/show/rev-parse` read 2026-12-12T01:56Z | Tool, within 60d |

In-threshold dated sources: 7 (rows 1-7), all dated 2026-12-11 or
2026-12-12. Row 1 is brief-supplied hub evidence, labelled wherever
used; rows 2-7 are in-tree and were read 2026-12-11/2026-12-12.

## Ranked routing rules (criteria inherited, stated)

Criteria (from the 2026-12-12 predecessor, judgement 1-5):
gate-correct 0.30, per-row evidence 0.25, matches precedents 0.20,
low risk 0.15, speed 0.10. Scores re-derived 2026-12-12 with the
cycle121 data point (E5/E6) added; winner unchanged.

| Option | Gate-correct .30 | Per-row evidence .25 | Precedents .20 | Low risk .15 | Speed .10 | Weighted |
|---|---|---|---|---|---|---|
| A. Classify per row first, then route by that row's gate class | 5 | 5 | 5 | 4 | 4 | 4.75 |
| B. Seat-level inference (sibling landed => push/release the blocked row the same way) | 1 | 1 | 2 | 2 | 5 | 1.75 |
| C. Cite the LANDED sha as tested-work proof (or commit->note lag as READY->LANDED) | 2 | 2 | 2 | 1 | 4 | 2.05 |
| D. Same-sha re-push the blocked row, or wait for the next wake | 1 | 2 | 1 | 2 | 2 | 1.50 |

**Winner: Option A (4.75). First = do first: read the blocked
sibling's own newest notes and classify it by
`superleader/land_gate.py:110-159` before any mechanism is chosen
for it.** Then, in order: (2) verify any LANDED sha by content
(subject row key + ancestry + blob/diff, E1) before citing it, and
never cite commit->note lag as READY->LANDED (E3); (3) refill the
seat in parallel - blocked never counts as OPEN (E6); (4) read
cohort order/latency from commit order, not note cadence (E2).
B transfers a verdict the gate forbids transferring; C cites the
wrong sha for the wrong claim (source 3); D adds no gate evidence.

### Falsifiable prediction

For the release of git28's blocked fill24 sibling after
2026-12-12, record: HELP round + ground quote, gate class, any
DECIDED/repair timestamp, release timestamp. Option A predicts a
row-local event (DECIDED on a landable READY, a new READY answering
a FIX, or a `brief_rel` change) strictly before release, with no
evidence inherited from the fill27 row's 01:42:36Z landing. A
release with none of those events, or a seat refill delayed until
fill24 releases, refutes A.

## Limits

- SEEN/READY timestamps and the READY sha/by for row
  `t_261212004534edfc3a` are hub data, absent from this clone
  (2026-12-12 grep: row id occurs only in its landed file). E3/E4
  state exactly what that absence does and does not allow.
- All LANDED-note instants (01:42:24Z-01:43:19Z, probe 01:49:57Z)
  are brief-supplied. If they shifted, the derived lags (180 s,
  181 s, 182 s, 441 s) shift with them; the commit-order finding
  (E2) and the equivalence verdict (E1) stand on in-tree git data.
- The blocked sibling's row id, HELP ground text, and round beyond
  r13 are not in this clone; gate class is left to rule 1, not
  guessed (as in the predecessor, Source 2).
- Cohort context (E8: git5/git14/git41 FIX->todo, fill8+fill17
  25 todo, HELP-blocked 7) is brief-supplied cycle121 state; no
  in-tree corroboration was found 2026-12-12 and none is claimed.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-tworow-landing-1212.md`
  -> recorded in the row READY note and commit (this run, 2026-12-12).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-tworow-landing-1212.md`
  -> exit 0, no STALE (this run, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> see READY/RESULT line this run.
- Diff hygiene: committed diff lists only
  `studies/git28-tworow-landing-1212.md`; the harness `opencode.json`
  edit present at session start is excluded, never staged.

## READY (row t_261212015033fd563a)

READY burst/t_261212015033fd563a - `studies/git28-tworow-landing-1212.md`;
branch/sha and CHECK output in the row note for this commit; branch
pushed by the supervisor.
