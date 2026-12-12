# SL-GOAL study (fill18): git23 wave186 landing audit — subject row t_2612121138067e11d0, landed commit b469c96159dfdda5dce47365ee596ca8e532a025 at 2026-12-12T13:40:22Z, LANDED flip 2026-12-12T13:43:56Z

Slug: `git23-wave186-landing-1212` · Date: 2026-12-12 · Seat: git23 · Row (this
study): t_261212134754430ac3; subject (just-landed) row: t_2612121138067e11d0

Files: studies/git23-wave186-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 before this write —
`ls studies/git23-wave186-landing-1212.md` fails (no such file) and
`git log --all -- studies/git23-wave186-landing-1212.md` is empty. No other row
landed this slug first. The brief is readable this run, so the fill16 BURST
brief-404 / BRIEF-MIRROR condition does not apply.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present in
this worktree. DECIDED: it is not row work — it is reverted before commit, so the
committed diff and final `git status` list only this study file (precedent
`studies/git23-wave174-landing-1212.md:12-16`).

Freeze times, stated once: hub counts are frozen at this row's brief (leader
probe 2026-12-12T13:44:47Z: OPEN=0 for each of the eighteen allocated seats;
landing window 2026-12-12T13:43:50Z–13:44:47Z; scoped landed >= 827 at cycle
186). Git facts are frozen at this clone's HEAD
`a578f34023ba421cca43e5c79c38cc1c837dca77` (authored 2026-12-12T15:40:04Z).
Nothing below uses a post-13:44:47Z hub count. One post-freeze artifact — the
git25 sibling study, commit `484d143`, authored 2026-12-12T16:24:05Z — is cited
as a cross-check and labelled post-freeze wherever used.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this clone (`ls tools/` returns `study_freshness_check.py` only,
measured 2026-12-12), so per in-tree precedent the note ships inside the
deliverable. The door is not claimed to pass.

- **ASKS:** Audit git23's just-landed subject row `t_2612121138067e11d0`
  (the fill16 wave174 landing-study row; brief: LANDED flip
  2026-12-12T13:43:56Z): full note chain claim/SEEN -> READY -> LANDED as far as
  records allow, READY->LANDED latency, first-try or FIX-rounds, squash
  equivalence verified against git objects by me (not assumed from note text),
  >=5 dated sources, ranked fleet lesson (first = do first).
- **BEST:** Re-measure the landed commit, its neighbours and the whole 19-commit
  wave186 block in this clone; recompute every interval with stdlib datetime;
  label every clock git/brief. Reuse the subject row's own landed study
  (`studies/git23-wave174-landing-1212.md` — the subject row's deliverable) for
  its facts, re-measured not copied on trust. Read the seat's wave27 predecessor
  study for the row-id decode and the READY-before-commit pattern. Cross-check
  the block against the independently landed git25 sibling study (post-freeze,
  labelled).
- **DATA:** Measured 2026-12-12 in this clone: commit
  `b469c96159dfdda5dce47365ee596ca8e532a025` authored 2026-12-12T13:40:22Z,
  1 file `studies/git23-wave174-landing-1212.md` +262/-0, parent
  `2f2cec373129` (git11), child `207a33eb659a` (git32); blob
  `1f60de609092` at that commit = blob at HEAD; exactly 1 commit in this clone
  names the row. Cohort: 19 commits 2026-12-12T13:40:06Z–13:41:37Z, 18/18
  parent links contiguous, base parent `43a2505e042e`. Hub note times
  (SEEN/BURST/READY) and the hub LANDED note sha are absent from this clone —
  refused, not estimated. Filed instant decoded from the row id:
  2026-12-12T11:38:06Z.
- **PLAN:** (1) stand-down + scope checks; (2) evidence table with provenance
  per cell (G git-measured / B brief-hub / D derived); (3) the 19-commit block:
  both clocks per row, order equality, lag structure; (4) stage durations for
  this row; (5) findings incl. first-try bound and READY-latency limit;
  (6) ranked recipe with named criteria, first = do first; (7) checker runs the
  brief CHECK, the freshness tool and the full suite; hold each done-when
  against the file.
- **DONE-10/10:** this file is the only committed addition; the evidence table
  carries the subject row id, landed commit sha and 13:43:56Z flip with
  provenance; READY->LANDED stated only as far as records allow (clock-safe
  bound, never a borrowed point); >=5 dated in-threshold sources; every duration
  computed; ranked recipe with a named winner; brief CHECK `grep -cE` measured
  >=5; freshness tool exit 0; full suite green, last line on the READY note.

## Question

Did git23's wave186-landed fill16 study row land first-try as a clean squash,
how long was each leg (READY->LANDED included, as far as records allow), and
what should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **G** = measured in this clone 2026-12-12 (git objects);
**B** = stated in this row's fill18 brief (hub-sourced, not in this repo);
**D** = derived this session by stdlib datetime subtraction from G+B clocks;
**n/p** = not published in the brief or this clone — refused, not estimated.
The brief's done_at times are the lander's note text; the squash equivalence
below was verified against git objects, not assumed.

### This row — t_2612121138067e11d0, slug `git23-wave174-landing-1212`, seat git23

| # | Event / artifact | Clock (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant) | 2026-12-12T11:38:06Z | G (id `t_2612121138067e11d0`); decode pattern `studies/git23-wave27-landing-1212.md:84`, `tests/test_fill7_cohort_completion_1210.py:152` |
| 2 | Claim / SEEN note, BURST note | n/p | hub notes absent from this clone — refused |
| 3 | READY posted (at/by/sha) | n/p | hub note absent; the brief quotes no READY window for git23; no READY ref remains either (`git for-each-ref` sweep, 2026-12-12) — bound only, see durations |
| 4 | Landed squash commit `b469c96159dfdda5dce47365ee596ca8e532a025`: 1 file `studies/git23-wave174-landing-1212.md` +262/-0, message names row t_2612121138067e11d0 | 2026-12-12T13:40:22Z | G: `git show --stat b469c96`, `git show -s --format=%aI`, re-measured 2026-12-12 |
| 5 | Parent = git11 landed commit `2f2cec373129` (row t_26121212021398c545, 13:40:13Z); child = git32 `207a33eb659a` (row t_261212114918db4f1a, 13:40:28Z, parent = #4) | 2026-12-12 | G: `git show -s --format=%P` on both neighbours, 2026-12-12 |
| 6 | LANDED flip (brief allocation, git23) | 2026-12-12T13:43:56Z | B (brief allocation list, this row) |
| 7 | Squash equivalence check: single-file diff at #4 is exactly the subject row's FILES (`studies/git23-wave174-landing-1212.md`, +262); blob at #4 `1f60de609092` = blob at HEAD; `git log --all -- studies/git23-wave174-landing-1212.md` = 1 commit (#4); `git log --all --grep=t_2612121138067e11d0` = 1 commit (#4) | 2026-12-12 | G, executed 2026-12-12 |
| 8 | FIX on this row | none named | B names no FIX round for git23; #7 single-commit history — searched negative evidence, not board proof |

### Cohort placement — the wave186 block and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Squash cohort in author window | 19 commits, 2026-12-12T13:40:06Z–13:41:37Z (91 s span), base parent `43a2505e042e` | G: `git log` author-time sweep (window 13:35:00Z–13:50:00Z), 2026-12-12 |
| C2 | Parent chain | 18/18 links: each commit's parent is the previous cohort commit — one contiguous mainline chain, no branching | G: `%H %P` sweep executed 2026-12-12 |
| C3 | Brief LANDED flips (allocated 18 seats) | 18 flips, 2026-12-12T13:43:50Z (git2, first) – 13:44:47Z (git25, last), 57 s span | B (this row's allocation list) |
| C4 | Flip order == squash order for the allocated 18 | identical seat sequence — executed comparison, 2026-12-12; git11 (position 2 on G) has no B flip in this brief | G + B |
| C5 | 1 commit with no allocated flip | git11 plan row (t_26121212021398c545) at 13:40:13Z — the brief lists git11-plan among READY rows that may still be landing | G (C1) + B (freeze note) |
| C6 | Flip pass tighter than the commit pass | mean allocated G gap 5.35 s vs mean B gap 3.35 s; lag declines 224 s -> 190 s across the 18, a 34 s drop equal to the span difference (91 s G − 57 s B) | D, computed 2026-12-12 |
| C7 | git23 position | 3rd of 19 commits; 2nd of 18 allocated flips; 2nd-highest lag (214 s, after git2's 224 s) | D, computed 2026-12-12 |

### Per-seat commit -> flip offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); flip times are brief allocation times
(C3). The 19th commit (git11, 13:40:13Z) has no B clock in this brief — no lag
is computed for it and none is interpolated.

| Pos (G) | Seat | Commit (G) | LANDED flip (B) | Lag (D, s) |
|---|---|---|---|---|
| 1 | git2 | 13:40:06 | 13:43:50 | 224 |
| — | git11 (unallocated) | 13:40:13 | n/p | — |
| 3 | **git23 (subject)** | **13:40:22** | **13:43:56** | **214** |
| 4 | git32 | 13:40:28 | 13:43:59 | 211 |
| 5 | git41 | 13:40:33 | 13:44:02 | 209 |
| 6 | git8 | 13:40:36 | 13:44:05 | 209 |
| 7 | git17 | 13:40:39 | 13:44:07 | 208 |
| 8 | git26 | 13:40:43 | 13:44:11 | 208 |
| 9 | git5 | 13:40:47 | 13:44:13 | 206 |
| 10 | git44 | 13:40:52 | 13:44:17 | 205 |
| 11 | git50 | 13:40:59 | 13:44:19 | 200 |
| 12 | git14 | 13:41:05 | 13:44:22 | 197 |
| 13 | git38 | 13:41:11 | 13:44:26 | 195 |
| 14 | git29 | 13:41:16 | 13:44:30 | 194 |
| 15 | git35 | 13:41:20 | 13:44:33 | 193 |
| 16 | git47 | 13:41:24 | 13:44:37 | 193 |
| 17 | git4 | 13:41:28 | 13:44:42 | 194 |
| 18 | git43 | 13:41:33 | 13:44:44 | 191 |
| 19 | git25 | 13:41:37 | 13:44:47 | 190 |

Lag over the allocated 18: range 190–224 s, mean 202.3 s, median 202.5 s. The
single +1 s uptick is at git4 (193->194 s): git47->git4 is 4 s on G but 5 s on
B, the only allocated gap where B exceeds G.

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Basis |
|---|---|---|
| Filed (#1) -> squash commit authored (#4) | 7336 s (2h02m16s) | G id decode + G author time |
| Squash commit authored (#4) -> LANDED flip (#6) | 214 s (3m34s) | B flip instant |
| Filed -> LANDED total | 7550 s (2h05m50s) | — |
| Builder-side share (filed->commit) | 7336/7550 = 97.2% | conditional on #1, #6 |
| READY -> LANDED | not computable as a point | clock-safe bound [0 s, 7550 s]: the READY instant is n/p (#3). The documented lander pattern (the lander squashes the READY branch, Source #4) would tighten the floor to >= 214 s, but that is a mechanism citation, not clone-proven; the predecessor studies' strict ">150 s" / ">216 s" forms borrowed a commit->flip frame as the READY floor and are not reused here |

Comparison legs from the subject row's own predecessor chain (cited not
duplicated): commit->LANDED was 216 s on the seat's wave27 row
(02:24:52Z->02:28:28Z, Source #4), 150 s on the wave174 row
(11:25:22Z->11:27:52Z, the subject's own study), and 214 s here — minutes-scale
on every wave. The builder leg is again ~97% of filed->flip. Author times in
this cohort are the lander's squash sequence (19 commits, 3–7 s apart, C1/C2),
not 19 builder commits — #4 is not the builder's finish time.

## Findings

1. **Squash equivalence verified by object, not by note text.** No sha is
   quoted in the allocation for this seat, so the verification runs the other
   way: exactly 1 commit names the row (#4), its parent and child are the
   neighbouring cohort commits (#5, C2), its single-file diff is exactly the
   subject row's FILES (+262, #7), and its blob is byte-identical to HEAD's.
   The brief's flip (13:43:56Z) and the git object agree on every check
   available in-clone.
2. **The flip pass replays commit order, compressed.** C4: the 18 allocated
   flips follow squash order seat-for-seat. The pass ran ~2.5 minutes behind
   the squash sequence on average (mean lag 202.3 s) and did not replay the
   commit pass's pauses: 91 s of commits compressed to 57 s of flips (C6). Any
   "seat jumped the queue" claim for wave186 is refuted by C4.
3. **Lag is a wave-shape structure, not a seat property.** The 34 s head-to-tail
   decline (224->190 s) is exactly the span difference (91 s G − 57 s B): the
   lander flipped at a tighter cadence (3.35 s/note) than it squashed
   (5.35 s/commit), so every later commit waits less. git23's 214 s is
   2nd-highest only because it is the 3rd commit of 19 with the unallocated
   git11 commit inside its G gap (16 s on G vs 6 s on B at the first allocated
   gap). Ranking seats by this lag is refuted.
4. **Commit on main != row done — 1 of 19 here.** C5: one commit (git11 plan
   row, t_26121212021398c545) sat on main from 13:40:13Z while its row is
   listed among READY rows that may still be landing and has no allocated flip.
   Counting mainline commits as done rows overcounts this wave by 1/19 (5.3%) —
   the same 1-of-N shape as wave174 (1/17, the subject's own study).
5. **First-try, as far as records bound it.** No FIX is named for git23 (#8);
   the row has exactly 1 commit naming it and its file has not been touched
   since (#7). Hub notes are absent from the clone, so "first-try" is searched
   negative evidence, not board-proven — a hub FIX that produced no new commit
   would be invisible here.
6. **READY->LANDED is again unrecorded for this seat — a recurring record gap,
   not a zero.** Three git23 waves running it is bound-only: >216 s (wave27,
   strict form), >150 s (wave174, strict form), [0 s, 7550 s] clock-safe (this
   study). Both strict forms borrowed a commit->flip frame as the READY floor;
   the safe interval keeps 0 s as the floor and 7550 s as the ceiling until a
   hub note or a visible READY stamp exists. The one latency a leader watches
   (READY age at landing) is still not computable from the clone.
7. **The flip leg is noise; the builder leg is the wait.** 214 s commit->flip
   of 7550 s filed->flip (2.8%); cohort-wide the squash sequence took 91 s and
   flips 57 s (C1, C3). Throughput is set before the lander runs. Optimising
   flip order saves seconds.
8. **Cross-check landed, one wave later.** The git25 sibling study of this same
   block (post-freeze, Source #9) independently measured the identical 19
   commits, the identical lag series (190–224 s, mean 202.3 s, median 202.5 s),
   the identical spans (91 s / 57 s) and the same git11 unallocated position —
   two sessions, one set of git objects, no divergence. The wave numbers are
   settled; what stays open is only the hub-side record (SEEN/READY notes, the
   LANDED note sha).

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort · **C2 record
support** (mechanism in git/brief) · **C3 cost** (5 = smallest) · **C4
decidability** from records alone · **C5 verdict safety** (5 = cannot change
any land/hold outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: the row id is the only join key — verify the landed commit by object (exactly 1 commit names the row, neighbours contiguous, single-file diff = the row's FILES, blob unchanged vs HEAD), then join every hub clock to git clocks by that id, never by wave label, seat or clock proximity** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: state every position and span on both clocks with both denominators (3rd of 19 on G vs 2nd of 18 on B; 91 s G span vs 57 s B span) before reading any rank or share | 5 | 4 | 5 | 4 | 5 | 23 |
| 3 | R3: read the lag as wave shape (declining-wide, drop = span difference), never as a seat latency — reject seat-lag ranking | 5 | 4 | 5 | 4 | 5 | 23 |
| 4 | R5: refuse an unrecorded leg as a point; bound it clock-safe and stamp the missing clock (READY-at) in a clone-visible carrier so the leg is computable next wave | 5 | 3 | 5 | 5 | 5 | 23 |
| 5 | R4: count done rows by flips, never by mainline commits — this wave's mainline count overstates done rows by 1/19 (C5) | 5 | 4 | 5 | 4 | 4 | 22 |
| 6 | R6 (refuted): save time in the lander/flip leg or reorder seats — flip leg 214 s of 7550 s (2.8%), order preserved exactly on the shared 18, 3 s compression not replayed as seat advantage | 1 | 2 | 2 | 2 | 1 | 8 |

R2, R3 and R5 tie at 23; R2 ranks first because it is decidable from records
that exist today, R3 second as the reading of those records, R5 last because
its remedy (a READY stamp) needs a future note-format change. **Do R1 first**:
three git commands (`log --grep=<row id>`, `show -s --format=%P`,
`show --stat`) settle whether the brief's landed claim is the real git object,
before any latency, order, or lesson is built on it.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2 years.
In-threshold dated sources: 9, plus 1 method row. All dates below are git author
dates or stated brief dates, re-measured 2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill18 brief (cycle186 replacements; git23 allocation flip 13:43:56Z, 13:44:47Z probe OPEN=0 x18, window 13:43:50Z–13:44:47Z, scoped landed >=827, git11-plan note) | 2026-12-12 | row t_261212134754430ac3 | LANDED flip instant, cohort context, freeze |
| 2 | tool: wave186 squash log (19 commits 13:40:06Z–13:41:37Z, 18/18 parent links, base `43a2505e042e`) | 2026-12-12 | `git log` author-time sweep + `%H %P`, executed 2026-12-12 | C1, C2, C5, C6; commit column of the offset table |
| 3 | tool: the subject row's own landed study (the deliverable of #4, blob-checked at #7) | 2026-12-12 | `studies/git23-wave174-landing-1212.md`, commit `b469c96` | subject deliverable; its 150 s lag; its own freeze/limits |
| 4 | tool: seat predecessor study (wave27 row: filed-id decode, READY-before-commit pattern, commit->LANDED 216 s, first-try bound form) | 2026-12-12 | `studies/git23-wave27-landing-1212.md:84,128,138,141,171-175`, commit `e3dd4d08` | decode pattern, READY pattern, leg comparison, strict-bound frame |
| 5 | tool: row-id filed-instant encoding statement | 2026-12-10 | `tests/test_fill7_cohort_completion_1210.py:152` | the `t_2612<MMDDHHMM><ss>` decode used for #1 |
| 6 | tool: READY-to-LANDED latency study (READY age is a look, not an alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (Date line) | context for the [0 s, 7550 s] bound |
| 7 | tool: last-wave landing audit (an allocated-subset rank must name its own denominator) | 2026-12-12 | `studies/git46-lastwave-landing-1212.md` (Date line) | both-denominators rule R2 |
| 8 | tool: freshness thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8,30` | 60 d / 2 y classes for this table |
| 9 | tool: sibling wave186 study, independent session, post-freeze (same 19 commits, same lag series 190–224 s / mean 202.3 s / median 202.5 s, same git11 position) | 2026-12-12 (authored 16:24:05Z, after the 13:44:47Z freeze — labelled) | `studies/git25-wave186-landing-1212.md`, commit `484d143` | cross-check of C1–C6; the hub record gap independently refused |

Method (dated 2026-12-12): verify-by-object before analysis — resolve the cited
row's commit by id, check neighbours/diff/blob, align the two cohort sequences,
then compute legs; anchored in the evidence table above (<= 2 y class).
Interval, order, span and median arithmetic over the dated clocks is proven
math and is excluded from the dated count.

## Limits

- SEEN/BURST/READY hub instants and the hub LANDED note sha for this row are
  absent from this clone; READY->LANDED is the clock-safe bound [0 s, 7550 s],
  and "first-try" rests on the brief's FIX naming plus single-commit git
  history, not a board export.
- Filed instant (#1) is decoded from the row id using the documented encoding
  (Sources #4, #5); if the encoding differed for this row, filed-based
  durations shift, commit->flip (214 s) does not.
- Flip instants (C3, offset table) are brief-sourced; commit times, parents
  and blobs (C1, C2, #7) are git-measured. Order equality (C4) is conditional
  on the brief's allocation list.
- The brief says 19 git rows landed; in-clone, the 19-commit block contains
  1 commit (git11) whose row is listed as READY/still-landing with no
  allocated flip (C5). This study reports both counts under their own names
  and does not reconcile the brief's "19" beyond that.
- `tools/test_study_door.py` (the FIRST-GO check named in the kit preamble)
  does not exist in this clone; door compliance is via the in-file STUDY note
  only, per the seat predecessor's recorded substitute. Not claimed to pass a
  door that is absent.
- n=1 row, n=19/18 cohort, one wave: leg comparisons are consistency evidence,
  not thresholds. Ranked scores are judgement.
- The post-freeze sibling study (Source #9) shares my git objects; agreement on
  G clocks is expected. Its B clocks come from its own brief's allocation —
  agreement there is a real cross-check of the flip list, not of the hub.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave186-landing-1212.md`
  — 44 (>= 5), measured 2026-12-12.
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave186-landing-1212.md`
  — exit 0, verbatim: `studies/git23-wave186-landing-1212.md: dated=13 oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` — `5093 passed, 4 skipped, 312 xfailed in
  79.67s (0:01:19)` (run 2026-12-12; this study adds no code).
- Scope: committed diff lists only `studies/git23-wave186-landing-1212.md`
  (harness delta reverted before commit, per Scope note).

## FILES

studies/git23-wave186-landing-1212.md (new)

## READY (row note, after commit)

Branch `burst/t_261212134754430ac3`, commit <sha> (2026-12-12). CHECK output as
measured in the Check section above; final `git status` shows only this file
before commit and a clean tree after it.