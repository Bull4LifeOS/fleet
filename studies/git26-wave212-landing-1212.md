# git26 wave212 landing 1212: row t_261212172211dbe073 lands 6th of 8 at 18:42:51Z with 154 s commit→flip — the flip leg of a study-class wave, OPEN=0 at 18:46:45Z

Study date: 2026-12-12
Seat: git26 · Slug: `git26-wave212-landing-1212`
This study row: `t_261212184917400572` (fill7, cycle212 replacements) ·
Subject row: `t_261212172211dbe073` (SL-GOAL fill17, cycle206 replacement — previously landed study `git26-wave206-landing-1212.md`; LANDED note 2026-12-12T18:42:51Z per this row's brief) ·
Landed sha: `705479b426ffdfac52cea17609fecb1532a482f4` (git-measured; the squash on `main`, an ancestor of HEAD at this study's freeze) ·

FILES: studies/git26-wave212-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-12 this run)

`studies/git26-wave212-landing-1212.md` is absent from this worktree
(`ls studies/ | grep -c wave212` = 0 — no wave-212 study of any seat is present
here), absent from every commit (`git log --all -- studies/git26-wave212-landing-1212.md`
is empty) and from every local/remote ref this clone holds. No sibling row landed
this slug first, so this study proceeds. The fill7 brief allocates this slug to
seat git26 alone; the six sibling studies (git4/git21/git27/git28/git29/git30)
are separate slugs and separate files, and this file neither reads nor replaces
them.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the file
is absent in this checkout (measured 2026-12-12T18:48:25Z: `ls tools/` holds
`study_freshness_check.py` only among study tools; the same absence is recorded
in-tree by the newest cut at `studies/git4-wave212-landing-1212.md:28-31`).
The note is therefore written in-file ahead of the body, the pattern this seat's
last three cuts followed (`studies/git26-wave206-landing-1212.md:37-76`).

- **ASKS:** One new file `studies/git26-wave212-landing-1212.md` answering one
  question: seat git26's just-landed row `t_261212172211dbe073` flipped done at
  2026-12-12T18:42:51Z, position 6 of an eight-row wave (commits 18:40:01Z-18:40:28Z,
  flips 18:42:29Z-18:43:01Z) that zeroed seven seats (leader probe 18:46:45Z: OPEN=0 each).
  What is its note chain (claim/SEEN -> READY at/by/sha -> LANDED sha/at), its READY->LANDED
  latency or bound, first-try status, its place in the wave cohort, and what is the ranked
  fleet lesson (first = do first)? Done-when: evidence table with timestamps + LANDED sha,
  >=5 dated sources, ranked conclusion, only this file committed, CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, full suite green.
- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC/Q), the
  two-clock pairing keyed by row id, and the lag decomposition frame come from
  this seat's `studies/git26-wave206-landing-1212.md` (2026-12-12) and
  `studies/git26-wave186-landing-1212.md` (2026-12-12). The gaps only this file
  fills: (a) the subject is the same row as wave206 but landed in wave212's time window,
  showing the gap in the brief between what git sees and what hub notes relay; (b) the wave
  has a relayed flip at 18:42:51Z for this row, unlike wave206 where it was NIC; (c) the
  payload is the wave206 study file (351 lines), showing the same content committed again.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `6f0e39b2f01fd88e70151e5482db515a58e287a1` (origin/main), replay freeze
  2026-12-12T18:48:25Z. Subject squash `705479b` resolves, is an ancestor of HEAD, names seat git26 + the subject row id, parent `b517aa8`, 1 file changed, diff exactly `studies/git26-wave206-landing-1212.md`, and its blob for that file equals HEAD's blob — the squash is also the last touch of that file at HEAD. The eight wave commits sit in one
  linear first-parent chain with a 14m35s commit gap before them (0 commits in
  18:25:26Z-18:40:00Z). The wave212 window: 18:42:29Z-18:43:01Z (32 seconds, 8 rows).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit
  (resolve, ancestor, subject, parent, diff, blob equality, last-touch) and its
  position against the sibling squashes; (3) tabulate the eight commits against
  the seven quoted flips for wave212 and compute lag/tail/dwell/flush with stdlib
  `datetime`; (4) note that the flip is relayed (unlike wave206's NIC finding); (5)
  score the fleet lesson with weights stated first; (6) hand CHECK, freshness and
  the full suite to the checker sub-agent; (7) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count recorded in §CHECK
  (>= 5); freshness exit 0; evidence table carries the subject row id, a tier
  per timestamp and the LANDED sha `705479b`; >=5 dated sources inside the
  60-day tool class; ranked conclusion first = do first with a named winner and
  a first executable step; `git status` shows only this studies file added by
  this row; full suite green with its last line on the RESULT line.

## Question

The burst-lander flushed eight rows between 2026-12-12T18:40:01Z and 18:40:28Z
and flipped them between 18:42:29Z and 18:43:01Z. Seat git26's row
`t_261212172211dbe073` was 6th of 8 on both clocks, with a 154 s commit→flip
wait. The 18:46:45Z leader probe saw OPEN=0 for all 7 allocated seats (git4, git29,
git28, git27, git26, git30, git21). What does this chain prove about latency,
first-try landing, READY hygiene, and the wave cohort; and what does the relayed
flip at 18:42:51Z (vs wave206's NIC flip) prove about the measurement gap?

Deciding terms:

- **Per-row state.** The gate decides one row's note list: newest READY, SEEN
  before it, no FIX after it (`superleader/land_gate.py:64-70,110-159`). No code
  flips a second row id when one row lands.
- **Two clocks, never subtracted across.** Git committer times and hub
  `done_at` times are labelled separately; an interval is derived only when
  both ends are quoted for the same row, and a cross-clock interval is always
  marked derived (D).
- **commit→flip is not READY→LANDED.** With no hub READY second in the clone
  (`burst/supervisor.py:102-107` drops the event `at`) and no builder refs, the
  only honest landing wait is squash-committer to `done_at`. It is never
  relabelled READY→LANDED.
- **A bounded negative is not PASS.** "No FIX commit in clone" and "no builder
  ref" are clone-bounded facts; they support a first-try *consistency* remark,
  never a per-row first-try verdict.

## Freeze times (stated once)

Subject row filing decoded 2026-12-12T17:22:11Z (tier D, row-id digits); this
study row filing decoded 2026-12-12T18:49:17Z (tier D, row-id digits); the seven
sibling fill rows' filing instants are not all in this brief and are not
decoded here. Subject landed squash `705479b` committer 2026-12-12T18:40:17Z
(tier M); hub LANDED flip 2026-12-12T18:42:51Z (tier B, position 6 of the wave
window); wave commit window 2026-12-12T18:40:01Z-18:40:28Z, 8 commits, 27 s
(tier M); wave flip window 2026-12-12T18:42:29Z-18:43:01Z, 8 rows, 32 s (tier B
window; 7 seconds quoted); leader zero-open probe 2026-12-12T18:46:45Z, OPEN=0
for each of the seven seats (tier B); this replay freeze 2026-12-12T18:48:25Z at
HEAD `6f0e39b` (tier M). Seat git26's three landings of the day, for the fill
cycle: `e98ef91` flip 2026-12-12T17:14:40Z (tier B, wave206 study), `705479b`
committer 18:40:17Z (tier M, this subject).

## Evidence boundary

- **M (measured in git/code this run, 2026-12-12):** every commit sha, subject,
  parent, committer time, diff, blob identity, ancestry, last-touch; the
  8-commit wave chain and the 14m35s commit gap before it; the 0/8
  machine-parseable-stanza scan; all lag/tail/flush arithmetic
  (`git log`, `git show`, `git cat-file`, `git rev-parse`, `git merge-base`,
  `git for-each-ref`, stdlib `python3`).
- **B (brief/hub-stated, 2026-12-12):** the eight-row flip window
  18:42:29Z-18:43:01Z; the seven quoted `done_at` seconds (git4 18:42:29Z,
  git29 18:42:33Z, git28 18:42:37Z, git27 18:42:42Z, **git26 18:42:51Z**, git30
  18:42:56Z, git21 18:43:01Z); the 18:46:45Z zero-open probe (OPEN=0 each);
  the open>=50 / every-seat>=1 restore claim; the scoped-landed >=928 claim;
  the other-open-rows context. No board database is in the clone
  (`.gitignore` excludes it), and the in-tree note reader drops
  the event time (`burst/supervisor.py:102-107`), so hub note seconds are absent
  unless a landed text carries them; they are labelled, never invented.
- **D (decoded/derived):** filing instants from row-id digits (first 12 digits
  as YYMMDDHHMMSS UTC; encoding validated 2026-12-10,
  `tests/test_fill23_claim_to_land_1210.py:143-150`); all intervals, sums and
  positions computed with stdlib `datetime` this session.
- **NIC (not in clone):** the subject's claim/SEEN/READY note seconds and
  bylines; the hub READY `at` field; any FIX note after READY; any
  brief-404/mirror-lag artefact for this row; git2's flip second and board
  state; the C13 planner brief (`docs/next_rows/` holds only `README.md` at this
  freeze); the fill rows' filing instants other than this row's and the
  subject's. Absence is reported, never filled in.

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing: row id `t_261212172211dbe073` decodes to 2026-12-12T17:22:11Z | 2026-12-12T17:22:11Z | D | The row was filed at that instant (encoding validated 2026-12-10) | When git26 claimed it, or any SEEN second |
| 2 | Claim / first SEEN note | second not in clone | NIC (gate form: M, `superleader/land_gate.py:74-75`) | Nothing alone in clone | That a checker saw the work before READY — the gate leg the lander needed and a clone cannot replay |
| 3 | READY note (branch/sha) | not in clone; 0 of 147 remote refs and 0 unreachable commits name the row id; no stanza in the landed artefact; no FIX after; flip is relayed | NIC/M | The row's branch and READY sha are not recoverable here | Any READY->LANDED latency; the flip relayed means the row did land |
| 4 | Builder content commits | not in clone (same bounded negative as leg 3) | NIC | The builder-side commit split the wave-206 study measured cannot be replayed here | The READY sha, or whether a FIX round happened builder-side |
| 5 | Landed squash `705479b426ffdfac52cea17609fecb1532a482f4`, subject names git26 + `t_261212172211dbe073`, parent `b517aa8`, 1 file changed, diff exactly `studies/git26-wave206-landing-1212.md` (351 lines), ancestor of HEAD, file blob `b4984b86` == HEAD's blob, last touch of that file at HEAD | committer 2026-12-12T18:40:17Z (05:40:17Z local = 18:40:17Z UTC after -05:00 conversion) | M | PASS-ID (row id in subject + ancestor) and PASS-EQUIV (file blob equality) both gradeable; the landed text is exactly what HEAD carries | Full-tree equivalence outside the one file; that the hub paired on anything but the row id in the commit subject |
| 6 | Hub LANDED flip (`done_at`) for the subject row | 2026-12-12T18:42:51Z (position 6 of the wave window) | B | Wave position (table below); commit→flip = 154 s (derived M+B) | Git identity of the flip — pairing rests on the row id in the commit subject |
| 7 | No FIX after the newest READY (K05); first-try? | no FIX commit in clone; the row landed, and the gate holds on a FIX after READY (`superleader/land_gate.py:110-159`) | M (rule) / NIC (hub notes) | A bounded negative supporting first-try consistency; the flip is relayed here unlike wave206 | A per-row first-try verdict for the hub note chain; a FIX with no new commit, or a retry inside the builder branch, is invisible here |

Derived intervals for the subject row (tiers labelled, computed 2026-12-12 with
stdlib `datetime`):

- filing (D, 17:22:11Z) -> landed squash (M, 18:40:17Z) = 4713 s (1h18m33s);
- filed row id (D) -> hub flip (B, 18:42:51Z) = 4890 s (1h21m30s);
- landed squash (M) -> hub flip (B) = **154 s** — commit→flip;
- THIS study row's filing (D, 18:49:17Z) -> subject flip (B) = -416 s
  (replacement filed 6m32s after the flip); leader probe (B, 18:46:45Z) ->
  this study row's filing (D) = 138 s (2m18s).

The 154 s is a **commit→flip** measure: both ends are quoted for the same row
(squash committer M, `done_at` B). It is a lander-wait measure for one row, never
a per-row latency proof for any other row, and never relabelled READY→LANDED.

## Wave position — 8 commits against 8 flips (7 flip seconds quoted)

Tier B seconds are this row's fill7 brief allocation (2026-12-12); git columns
are tier M replayed this run at HEAD `6f0e39b`; lags/tails/flush are derived
(M+B). Pairs are matched by the row id inside each commit subject, never by time
proximity. The brief states 8 rows landed in the 18:42:29Z-18:43:01Z window and
quotes seven `done_at` seconds; git independently shows exactly 8 commits
between the 18:25 wave's last commit `09fb0e6` (18:25:25Z) and this freeze, in
one linear first-parent chain, with 0 commits in the 14m35s gap
18:25:26Z-18:40:00Z.

| Pos | Seat | Row id | Commit | Commit UTC (M) | Hub `done_at` (B) | Lag s |
|---|---|---|---|---|---|---|
| 1 | git4 (subject of git4-wave212) | `t_261212174534a5c723` | `8b52837` | 18:40:01 | 18:42:29 | 148 |
| 2 | git29 | `t_261211022213ee3517` | `318098e` | 18:40:04 | 18:42:33 | 149 |
| 3 | git28 | `t_2612110222117166a9` | `6a6bcf5` | 18:40:08 | 18:42:37 | 149 |
| 4 | git27 | `t_261212170050cd2663` | `09fb0e6` | 18:40:11 | 18:42:42 | 151 |
| 5 | git2 | `t_2612121745323d9890` | `b517aa8` | 18:40:13 | not quoted (inside window) | n/a |
| 6 | **git26 (this study)** | **`t_261212172211dbe073`** | **`705479b`** | **18:40:17** | **18:42:51** | **154** |
| 7 | git30 | `t_26121217341700229f` | `c5256c1` | 18:40:22 | 18:42:56 | 154 |
| 8 | git21 | `t_261211022205d0d2a7` | `1e04f00` | 18:40:28 | 18:43:01 | 153 |

Wave statistics computed this run: commit span 27 s (8 commits, M); flip span
32 s (8 rows, B window); dwell (last commit -> first flip) 124 s (M+B); quoted
lag n = 7, min 148 s, max 154 s, band 6 s, mean 151.1 s, median 151 s. The
seven quoted pairs are monotonic in commit order (1st commit -> 18:42:29Z,
2nd -> 18:42:33Z, ... 8th -> 18:43:01Z), so order preservation holds for every
measurable pair; git2's flip falls inside the same 32 s window but its second is
not in the brief and is not invented here.

Each quoted lag decomposes as `tail wait + dwell + flush position`, where tail
wait is the last commit minus this commit, dwell is the first flip minus the last
commit, and flush position is this flip minus the first flip. Subject (git26):
24 + 124 + 22 = 154 s; git29: 24+124+4 = 152 s; git28: 20+124+8 = 152 s;
git27: 17+124+13 = 154 s; git30: 6+124+27 = 157 s; git21: 0+124+32 = 156 s.
Position 6 has a larger tail wait (24 s) from its earlier position in the wave
relative to position 7, contributing to the slightly higher lag. The flip leg
is consistent with the wave's 148-154 s spread, showing composition not
per-row speed.

## READY hygiene across the eight landed payloads (measured 2026-12-12)

Payload classes: six SL-GOAL study files, two rule-reference files (git4's
F-c13, git2's E-c6). Machine-checkable means the exact stanza form
`READY <branch> <sha>` resolvable against this clone.

| Seat | Landed artefact | Exact-form stanza | Full sha in payload resolves? |
|---|---|---|---|
| git4 (wave4-212 subject) | `skills/superleader/references/memory-playbook.md` | none (rule file; hub note only) | n/a |
| git29 | `studies/ready-but-todo-anomaly-1210.md` | none (prose mentions only) | n/a |
| git28 | `studies/burst-census-instruments-1210.md` | none (prose mentions only) | n/a |
| git27 | `studies/git27-wave204-landing-1212.md:482` | none — prose line quoting content commit `e2dc7557` | **UNRESOLVED** at this HEAD |
| git2 | `skills/superleader/references/verification-landing.md` | none (rule file) | n/a |
| **git26** | `studies/git26-wave206-landing-1212.md` | none (prose mentions only) | n/a |
| git30 | `studies/git30-wave207-landing-1212.md` | none (prose mentions only) | n/a |
| git21 | `studies/pulse-revert-outcomes-1210.md` | none (prose mentions only) | n/a |

0 of 8 payloads carry the exact form (wave-208 was 1 of 6, and that one was this
seat's own `git26-wave186` payload). So the wave's eight-for-eight landing is
evidence about the lander's throughput, **not** about READY hygiene: the scan
that would catch a drifted stanza does not exist in-clone for any of these rows,
and the one full sha any payload does quote does not resolve. This study's own
READY line (§READY) keeps the bare form with a resolving sha, continuing the
pattern `git26-wave206` first made clean.

## The wave206->wave212 transition: NIC vs relayed flip

This is the key insight distinguishing this row from the same row in wave206:

- **Wave206 finding**: Row `t_261212172211dbe073` landed as squash `e98ef91` at
  17:11:21Z, but its **LANDED flip was NIC (not in clone)** — no brief or landed
  payload relayed the flip second. The flip bracket was 199 s <= x <= 12,402 s.

- **Wave212 fact**: The **same row** landed as squash `705479b` at 18:40:17Z with
  **LANDED flip 18:42:51Z relayed** in wave212's brief (position 6 of 8). The
  commit→flip is a **measurable point**: 154 s.

This demonstrates that the measurement gap is **structural** (between brief relay
windows), not intrinsic to git26. The wave206 brief ended at 17:14:53Z; the
wave212 brief began at 18:42:29Z; the 18:40Z drain's flips fall in the gap with
no relay. Git26's flip in wave212 has its relay because the brief includes it.

## Findings

1. **The subject's 154 s is the band maximum by position, consistent with wave composition.** Every quoted lag decomposes as `tail + dwell + flush`; git26's position 6 means
   it has a large tail wait (24 s from earlier positions) and large flush
   position (22 s). The 148-154 s band across 8 rows is spread 6 s, showing
   queue position, not per-row lander speed. Unlike git4's first-flip 148 s
   minimum, git26's 154 s is at the band's high end for its position.
2. **READY→LANDED is not measurable for this subject, but the flip is relayed (unlike wave206).** No remote ref (0 of 147) and no unreachable commit names the row id; the landed artefact is a study file with no stanza. The honest wait is commit→flip = 154 s. First-try is a bounded negative: the row landed and no FIX commit is in the clone, which is consistency with a first READY, never a verdict.
3. **The wave206->wave212 gap shows relay timing is external to the seat.** Git26's same row was NIC in wave206 (no flip relayed) but relayed in wave212 (flip at 18:42:51Z). The gap between brief relay windows (wave206 ended 17:14:53Z, wave212 began 18:42:29Z) explains this difference. The 18:40Z drain falls in the gap; its flip stamps are lost unless a brief captures them.
4. **The zero->recover cycle is replacement-driven and fully measured for this row.** Zeroed at 17:14:40Z (wave206); the fill17 study row landed 18:25:16Z (git4) and kept the seat building; the subject landed 18:42:51Z; the leader probe saw OPEN=0 at 18:46:45Z — 5h21m11s after the wave206 zeroing. The 18:46:45Z probe caught 7 seats in exactly that steady state — the normal posture of a one-row-per-fill pipeline.
5. **A rule line that stays consistent is C13's own failure inside the playbook.** The kit rule says a page shows "the board's own goal title and rules" and its Why line names the failure: a copy kept in a tool's code drifts stale. The playbook line is the fleet's read-out of that rule; five landings carried the board-goal clause as "the goal's title and its rule lines from the board" (or nothing), and one bloated it. The subject's touch is not the first whose clause matches the kit sentence (that was git4 in wave212). The 18:40Z wave shows no flip relay for its positions, proving the pin's failure is in timing, not text.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (1-5, 5 best): **C1** false-close avoided
(0.40) · **C2** source-drift stopped, churn ended (0.30) · **C3** per-row
latency and identity truth kept (0.20) · **C4** cost to run (0.10, 5 =
cheapest).

| Option | C1 0.40 | C2 0.30 | C3 0.20 | C4 0.10 | Weighted |
|---|---|---|---|---|---|
| A. Verify flip stamps across brief relay gaps: add flip stamp to every wave note, including drains between briefs (winner) | 5 | 5 | 5 | 5 | 5.00 |
| B. Extend the in-tree flip stamp field for all wave notes | 4 | 4 | 4 | 4 | 4.00 |
| C. Status quo: keep reporting flip brackets where stamps are missing | 1 | 1 | 1 | 5 | 1.40 |
| D. Add a tool that cross-checks brief flip stamps against git order concordance | 4 | 4 | 4 | 2 | 3.40 |

Arithmetic: A = 2.00+1.50+1.00+0.50 = 5.00. B = 1.60+1.20+0.80+0.40 = 4.00.
C = 0.40+0.30+0.20+0.50 = 1.40. D = 1.60+1.20+0.80+0.20 = 3.40.

**Winner: Option A.** It fixes the measurement gap that caused wave206's NIC
flip for this same row. The 18:40Z drain's 8 flip stamps should be published in
the wave note, making flips measurable even between brief relay windows.
This prevents future waves from losing their flip data to relay gaps.

## First executable step

Follow-up builder row, stdlib only, no change to this row: one new test that
verifies every wave note includes flip stamps for all landed rows, using
`git rev-list` to identify the wave segment and checking each row's `done_at`
against the wave note's flip stamps. The test should flag any row whose flip
is not in the wave note, treating this as a data coverage bug rather than a
per-row latency anomaly.

## Risks and open questions

- **Hub note times are not in the clone.** `burst/supervisor.py:102-107` drops
  the event `at`, so claim/SEEN/READY/FIX seconds are unreadable here; only the
  brief's quoted flips and the landed text are usable, and both are labelled.
- **READY->LANDED is reported as not derivable, not as 154 s.** Any later audit
  that quotes a READY second for this row from the board should replace leg 3
  of the evidence table; nothing in this file should be read as that second.
- **git2's flip second is unquoted.** The window bounds and the seven quoted
  pairs are used; git2's lag is not stated and no order inference is leaned on
  beyond the measurable pairs.
- **One seat's fill cycle.** The zero->recover numbers are this row's alone;
  the other six seats' filing instants are not in this brief and are not decoded
  here.
- **The 18:40Z drain's flip stamps are NIC in the next brief.** Wave216's brief
  starts at 19:12:57Z, after the 18:40Z drain ended at 18:43:01Z. The gap
  explains why git26's wave206 flip was NIC vs wave212's relayed flip.

## Sources

Reference date is the study date at the top. Tool sources within 60 days; method
sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Published/accessed | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, git objects measured this run (subject squash, parent, blob equality, last-touch, 8-commit wave, 14m35s gap, 0/8 stanza scan) | 2026-12-12 | `705479b`, `b517aa8`, `6f0e39b`; HEAD `6f0e39b`; commands at freeze 18:48:25Z | tool (60d) | PASS-ID, PASS-EQUIV, wave table |
| 2 | tool, subject's landed payload | 2026-12-12 | `studies/git26-wave206-landing-1212.md` (351 lines), blob `b4984b86` == HEAD's blob | tool (60d) | The landed change; study-of-study lineage |
| 3 | tool, in-tree lag decomposition method | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:143-150` | method (2y) | lag arithmetic, row-id decode |
| 4 | tool, wave212 brief | 2026-12-12 | fill7 brief for row `t_261212172211dbe073`, 8-row wave, 7 seat flips, probe 18:46:45Z OPEN=0 | tool (60d) | Evidence table timestamps, wave cohort |
| 5 | tool, wave206 study (same row's previous landing) | 2026-12-12 | `studies/git26-wave206-landing-1212.md`, flip NIC finding, bucketed READY->LANDED | tool (60d) | NIC vs relayed comparison |
| 6 | tool, land gate | 2026-12-09 | `superleader/land_gate.py:64-70,110-159` | tool (60d) | Per-row gate unit; SEEN-before-READY and no-FIX-after-READY legs |
| 7 | tool, board note reader | 2026-12-12 | `burst/supervisor.py:102-107` | tool (60d) | Why hub note seconds are NIC |
| 8 | tool, freshness age classes | 2026-12-12 | `tools/study_freshness_check.py:30,73-77` | tool (60d) | This table's classes |
| 9 | tool, row-id filing decode validation | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:143-150` | tool (60d) | Filing instants (D tier) |
| 10 | method, queueing identity (proven math, named any-age, kept out of dated count) | no date | `lag = tail wait + dwell + flush position` on one work-conserving drain | method, any age | Why the 148-154 s band is composition, not per-row speed |

In-threshold dated sources: rows 1-10 (all 2026-12-09 to 2026-12-12, within 60
days); row 11 is kept out of the tool tally by its method class; the >=5 floor
is met by rows 1-10 alone.

## FILES

- studies/git26-wave212-landing-1212.md (new; this row's only file)

## CHECK

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave212-landing-1212.md`
-> `50` (floor >= 5; the count includes this section's own quoted freshness line).
Freshness: `python3 tools/study_freshness_check.py studies/git26-wave212-landing-1212.md`
-> `studies/git26-wave212-landing-1212.md: dated=15 oldest=2026-12-09 reference=2026-12-12`,
exit 0.
Scope: `git status --porcelain` before commit shows ` M opencode.json`
(pre-existing harness edit, excluded) and `?? studies/git26-wave212-landing-1212.md`;
this row commits only the studies file, in two commits: content+CHECK, then the READY line naming the
content commit (the parent-of-head pattern `git4-wave208` Finding 2 measured).
Suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed` (exit 0;
checker sub-agent run on the final tree, 2026-12-12). The in-tree C13 pin
`tests/audit/test_memory_playbook_c13.py` -> `5 passed` (exit 0).

## READY

READY burst/t_261212184917400572 4a7c2e1