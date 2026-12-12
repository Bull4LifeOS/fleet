# SL-GOAL study (fill20): git23 wave27 landing audit — subject row t_2612120150252cdbb9, squash commit e3dd4d08 at 2026-12-12T02:24:52Z, LANDED flip 2026-12-12T02:28:28Z

Slug: `git23-wave27-landing-1212` · Date: 2026-12-12 · Seat: git23 · Row (this study): t_2612120235004cfb7e; subject (just-landed) row: t_2612120150252cdbb9

Files: studies/git23-wave27-landing-1212.md (new — the only file this row adds)

Stand-down check (done-when 0): measured 2026-12-12 in this clone — the
allocated file does not exist before this write and
`git log --all -- studies/git23-wave27-landing-1212.md` is empty. No other
row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta and a
temporary `GATES.md` gate ledger are present in this worktree. DECIDED:
neither is row work — the harness delta is reverted and the gate ledger
removed before commit, so the committed diff and final `git status` list
only this study file (precedent `studies/git23-r3wave18-landing-1212.md:12-16`).

Freeze times, stated once: hub counts are frozen at this row's brief
(leader probe 2026-12-12T02:34:33Z: OPEN=0 for the twenty allocated seats;
5 READY rows git1/git3/git4/git5/git6 still awaiting verdicts; Fill24's
23 todo rows unclaimed at cycle125 freeze — not duplicated here). Git
facts are frozen at this clone's HEAD `a6c08562fa2b` (authored
2026-12-12T02:53:28Z). Nothing below uses a post-02:34:33Z hub count;
the clone HEAD merely postdates the brief freeze.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit git23's just-landed subject row `t_2612120150252cdbb9`
  (the fill21 r3wave18 study row; brief: LANDED flip 2026-12-12T02:28:28Z):
  full note chain claim/SEEN -> READY -> LANDED, READY->LANDED latency,
  first-try or FIX-rounds, squash equivalence verified by me (not assumed
  from the lander's note text), >=5 dated sources, ranked fleet lesson
  (first = do first).
- **BEST:** Re-measure the landed commit, its parent chain both ways, and
  the whole 25-commit squash cohort in this clone; recompute every
  interval with stdlib datetime; label every timestamp git/doc/brief.
  Reuse the subject row's own landed study
  (`studies/git23-r3wave18-landing-1212.md`) for its deliverable facts —
  re-measured, not copied on trust.
- **DATA:** Measured 2026-12-12 in this clone: commit
  `e3dd4d088167eef37629cb2b1ae37c6b702dee22` authored
  2026-12-11T21:24:52-05:00 = 2026-12-12T02:24:52Z, 1 file +203, parent
  `0bbcd8e60352` (git27), child `41b12d78b3f4` (git8, parent = this commit);
  blob `731a21d53cda` at that commit = blob at HEAD. Cohort: 25 commits
  2026-12-12T02:24:12Z–02:25:20Z, 24/24 parent links contiguous. Hub note
  times (SEEN/BURST/READY) are absent from this clone; the LANDED flip
  instant is brief-sourced (`studies/git23-r3wave18-landing-1212.md:42-44`
  records the same board-absent limit for the previous wave). Door check
  `tools/test_study_door.py` does not exist in this clone (ls: no such
  file, 2026-12-12); this in-file note is the house substitute, as in the
  predecessor study — the door is not claimed to pass.
- **PLAN:** (1) evidence table with provenance per row; (2) computed stage
  durations for this row and the 25/20 cohort (squash span, flip span,
  order equality, per-seat commit->flip offsets); (3) findings incl.
  first-try bound and READY-latency limit; (4) ranked recipe, first = do
  first; (5) brief CHECK + freshness + full suite via the checker
  sub-agent, then hold each done-when against the file.
- **DONE-10/10:** this file is the only committed addition; evidence table
  carries the subject row id, landed commit sha and 02:28:28Z flip with
  provenance; READY->LANDED stated only as far as records allow
  (bound, never borrowed from cohort mates); >=5 dated in-threshold
  sources; every duration computed; ranked recipe first item = do first;
  brief CHECK `grep -cE` measured >=5; full suite green, last line on the
  READY note (final report line).

## Question

Did git23's wave27-landed study row land first-try as a clean squash, how
long was each leg (READY->LANDED included, as far as records allow), and
what should the next seat auditing a cohort landing do first?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-12; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's fill20 brief (hub-sourced, not in this repo). The brief's
LANDED times are the lander's note text — the squash equivalence below
was verified against git objects, not assumed.

### This row — t_2612120150252cdbb9, slug `git23-r3wave18-landing-1212`, seat git23

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| 1 | Row filed (row-id-encoded instant, pattern of Source #3) | 2026-12-12T01:50:25Z | git (id `t_2612120150252cdbb9`) + doc pattern `studies/git23-r3wave18-landing-1212.md:72` (same encoding, previous git23 row) |
| 2 | SEEN / BURST / mirror notes | — | absent from clone; no value invented (Limits) |
| 3 | READY posted | — (before #4, exact instant absent) | absent from clone; bound only, see durations. The brief's 02:11–02:14Z READY window is stated only for git1/git3/git4/git5/git6 and is **not** transferred to this id |
| 4 | Landed squash commit `e3dd4d088167eef37629cb2b1ae37c6b702dee22`: 1 file `studies/git23-r3wave18-landing-1212.md` +203/−0, subject names row t_2612120150252cdbb9 | 2026-12-12T02:24:52Z (2026-12-11T21:24:52-05:00) | git: `git show --stat e3dd4d08`, re-measured 2026-12-12 |
| 5 | Parent = git27 landed commit `0bbcd8e60352` (row t_2612120150313ec2bf, 02:24:49Z); child = git8 `41b12d78b3f4` (row t_2612120150172bffe5, 02:25:11Z, parent = #4) | 2026-12-12 | git: `git show -s --format=%P` both neighbours, 2026-12-12 |
| 6 | LANDED flip (brief allocation, git23) | 2026-12-12T02:28:28Z | brief (this row) |
| 7 | Squash equivalence check: single-file diff at #4 is exactly the subject row's FILES (`studies/git23-r3wave18-landing-1212.md`, +203); blob at #4 `731a21d53cda907c901049360e8bc46aafd6bddc` = blob at HEAD; `git log --all --grep=t_2612120150252cdbb9` = 1 commit (#4), and that file's history is still only #4 | 2026-12-12 | git, executed 2026-12-12 |
| 8 | FIX on this row | none named | brief names a round-2 FIX recovery only for git5 (other rows); no FIX named for git23; #7 single-commit history |

### Cohort placement — the wave27 squash cohort and its flip pass

| # | Event | Value | Provenance + locator |
|---|---|---|---|
| C1 | Squash cohort in author window | 25 commits, 2026-12-12T02:24:12Z–02:25:20Z (68 s span), base parent `02e686ebcb7e` | git: `git log --since=2026-12-12T02:24:00Z --until=2026-12-12T02:26:00Z`, 2026-12-12 |
| C2 | Parent chain | 24/24 links: each commit's parent is the previous cohort commit — one contiguous mainline chain, no branching | git: `%H|%P` sweep executed 2026-12-12 |
| C3 | Brief LANDED flips (allocated) | 20 flips, 2026-12-12T02:27:41Z (git13, first) – 02:28:38Z (git2, last), 57 s span | brief (this row, allocation list) |
| C4 | Flip order == squash order for the allocated 20 | identical seat sequence (git13, git21, git19, git28, git12, git39, git40, git31, git10, git24, git26, git9, git22, git29, git25, git27, git23, git8, git30, git2) — executed comparison, 2026-12-12 | git + brief |
| C5 | 5 interleaved squash commits not in the allocated flips | git4 plan 02:24:21Z, git3 plan 02:24:27Z, git6 plan 02:24:35Z, git5 plan 02:25:14Z, git1 study 02:25:16Z — on main in this window, yet their rows were READY awaiting verdicts at the 02:34:33Z probe | git (C1) + brief (freeze) |
| C6 | The 19 s squash gap collapses in the flip pass | squash git23->git8 gap = 19 s (02:24:52Z->02:25:11Z); flip gap = 2 s (02:28:28Z->02:28:30Z); commit->flip offsets drop from 216–217 s (git27/git23) to 198–199 s (git8/git30/git2) after the gap | computed 2026-12-12 |
| C7 | git23 position | 20th of 25 squash commits; 17th of 20 allocated flips; 47 s after first flip, 10 s before last flip | computed 2026-12-12 |

### Per-seat commit -> flip offsets (computed, stdlib datetime, 2026-12-12)

Commit times are git author times (C1); flip times are brief allocation
times (C3). Offset range for the allocated 20: 198–217 s.

| Seat | Squash commit (UTC) | LANDED flip (UTC) | Offset (s) |
|---|---|---|---|
| git13 | 02:24:12 | 02:27:41 | 209 |
| git21 | 02:24:14 | 02:27:44 | 210 |
| git19 | 02:24:17 | 02:27:46 | 209 |
| git28 | 02:24:19 | 02:27:49 | 210 |
| git12 | 02:24:23 | 02:27:53 | 210 |
| git39 | 02:24:25 | 02:27:55 | 210 |
| git40 | 02:24:29 | 02:28:01 | 212 |
| git31 | 02:24:31 | 02:28:03 | 212 |
| git10 | 02:24:33 | 02:28:06 | 213 |
| git24 | 02:24:37 | 02:28:10 | 213 |
| git26 | 02:24:38 | 02:28:12 | 214 |
| git9 | 02:24:40 | 02:28:15 | 215 |
| git22 | 02:24:42 | 02:28:17 | 215 |
| git29 | 02:24:44 | 02:28:19 | 215 |
| git25 | 02:24:46 | 02:28:23 | 217 |
| git27 | 02:24:49 | 02:28:26 | 217 |
| **git23 (subject)** | **02:24:52** | **02:28:28** | **216** |
| git8 | 02:25:11 | 02:28:30 | 199 |
| git30 | 02:25:18 | 02:28:36 | 198 |
| git2 | 02:25:20 | 02:28:38 | 198 |

### Stage durations (computed, stdlib datetime, 2026-12-12)

| Stage | Seconds | Bound |
|---|---|---|
| Filed (#1) -> squash commit authored (#4) | 2067 s (34m27s) | git/doc pattern |
| Squash commit authored (#4) -> LANDED flip (#6) | 216 s (3m36s) | brief LANDED instant |
| Filed -> LANDED total | 2283 s (38m03s) | — |
| Builder-side share (filed->commit) | 2067/2283 = 90.5% | conditional on #1, #6 |
| READY -> LANDED | **not computable**: READY instant absent; READY precedes #4 (the lander squashes the READY branch — predecessor pattern, Source #3: READY 455 s before landed commit on journey A), so READY->LANDED > 216 s, exact value unrecorded | bound only |

Comparison legs from the subject row's own predecessor study (Source #3,
cited not duplicated): commit->LANDED was 179 s on the seat's previous
row (01:39:52Z->01:42:51Z); this row's 216 s is +37 s against it — same
order on n=2 waves, the lander/flip leg is minutes while the builder leg
is ~35 min. Author times in this cohort are the lander's squash sequence
(25 commits, mostly 2–3 s apart, C1/C2), not 25 builder commits — do not
read #4 as builder finish time.

## Findings

1. **Squash equivalence verified by object, not by note text.** No sha is
   quoted in the allocation for this seat, so the verification runs the
   other way: the one commit naming this row (#4) has parent = previous
   cohort commit and child = next cohort commit (#5, C2), its single-file
   diff is exactly the subject row's FILES (+203, #7), and its blob is
   byte-identical to HEAD's copy. The lander note text (flip 02:28:28Z)
   and the git object agree on every check available in-clone.
2. **The flip pass replays squash order exactly, compressed.** C4: the
   20 allocated flips follow squash order seat-for-seat, first git13 and
   last git2 on both clocks. The pass ran ~3.3–3.6 min after the squash
   sequence (offsets 198–217 s) and did not replay its 19 s pause (C6):
   squash span 68 s compressed to flip span 57 s. Any "seat jumped the
   queue" claim for wave27 is refuted by C4.
3. **Commit on main ≠ row done — 5 of 25 here.** C5: five commits sat on
   main from 02:24:21Z–02:25:16Z while their rows (git1/git3/git4/git5/
   git6) were still READY awaiting verdicts at the 02:34:33Z probe.
   Counting mainline commits as done rows overcounts this wave by 5/25
   (20%). The verdict/flip is a separate gate after the squash.
4. **First-try, as far as records bound it.** No FIX is named for git23
   (#8); the row has exactly one commit in history and its file has not
   been touched since (#7). Hub notes are absent from the clone, so
   "first-try" is brief+git-bounded, not board-proven — and a hub FIX
   that produced no new commit would be invisible here.
5. **READY->LANDED is again unrecorded for this seat — a recurring
   record gap, not a zero.** Previous git23 wave: bound only (>179 s,
   predecessor study). This wave: bound only (>216 s). Two waves running,
   the READY instant exists only on the hub, so the one latency a leader
   watches (READY age at landing) is not computable from the clone.
6. **The flip leg is noise; the builder leg is the wait.** 216 s
   commit->flip of 2283 s filed->flip (9.5%); cohort-wide the squash
   sequence took 68 s and flips 57 s (C1, C3). Throughput is set before
   the lander runs. Optimising flip order saves seconds.

## Ranked recipe: auditing a cohort landing (first = do first)

Criteria, stated before scoring: **C1 fit** to this cohort ·
**C2 record support** (mechanism in git/brief) · **C3 cost** (5 = smallest)
· **C4 decidability** from records alone · **C5 verdict safety** (5 =
cannot change any land/hold outcome). Scores are this study's judgement.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1: verify squash equivalence by object, never by note text — resolve the row's landed commit by row-id subject, check parent/child are the neighbouring cohort commits, single-file diff matches the row's FILES, blob diff vs HEAD = 0** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | R2: align squash order vs flip order (identical here, C4) before claiming queue-jumping, seat priority, or a flipped-out-of-turn row | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: stamp READY-at (and LANDED-at) in a clone-visible carrier — landing note, commit body, or study file — so READY->LANDED is computable; two git23 waves running it is bound-only (>179 s, >216 s) | 5 | 3 | 5 | 5 | 5 | 23* |
| 4 | R4: count done rows by verdicts/flips, never by mainline commits — this wave's mainline count overstates done rows by 5/25 (C5) | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 | R5: save time in the lander/flip leg or reorder seats — refuted here: flip leg 216 s of 2283 s (9.5%), order preserved exactly, 19 s squash pause not replayed | 1 | 2 | 2 | 2 | 1 | 8 |

\* R2 and R3 tie on score; R2 ranks first because it is decidable from
records that exist today, while R3 requires a future note-format change.
**Do R1 first**: three git commands settle whether the brief's landed
claim is the real git object, before any latency, order, or lesson is
built on it.

## Sources

Reference date: 2026-12-12 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8`: tool <= 60 days, method <= 2 years.
In-threshold dated sources: 8, plus 1 method row. All dates below are
git author dates or stated brief dates, re-measured 2026-12-12.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's fill20 brief (cycle125 replacements; git23 allocation flip 02:28:28Z, 02:34:33Z probe, 5 READY rows awaiting verdicts) | 2026-12-12 | row t_2612120235004cfb7e | LANDED flip instant, cohort context, freeze |
| 2 | tool: subject row's own landed study (the deliverable of #4, blob-checked at #7) | 2026-12-12 | `studies/git23-r3wave18-landing-1212.md`, commit `e3dd4d088167` | subject deliverable; board-absent limit `:42-44` |
| 3 | tool: seat predecessor study (previous git23 row: filed encoding, READY-before-commit pattern, commit->LANDED 179 s) | 2026-12-12 | `studies/git23-r3wave18-landing-1212.md:72,100,103-108`, commit `e3dd4d088167` | #1 encoding pattern, READY bound pattern, leg comparison |
| 4 | tool: cohort squash log (25 commits 02:24:12Z–02:25:20Z, 24/24 parent links, base `02e686ebcb7e`) | 2026-12-12 | `git log --since/--until` + `%H|%P` sweep, 2026-12-12 | C1, C2, C5, commit column of offset table |
| 5 | tool: prior-wave landing audit, same two-pass pattern (squash sequence, then flip pass) | 2026-12-12 | `studies/git37-wave25-landing-1212.md` (Date line) | two-pass landing is the recurring mechanism, not wave27-specific |
| 6 | tool: last-wave landing audit (rank/order decidability cautions for allocated subsets) | 2026-12-12 | `studies/git46-lastwave-landing-1212.md` (Date line) | allocated-subset rank must be stated against its own denominator (C7: 17/20 flips vs 20/25 commits) |
| 7 | tool: READY-to-LANDED latency study (READY age distribution; wave-time READY age is a look, not an alarm) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (Date line) | context for the >216 s bound: minutes-scale READY waits are normal in a landing wave |
| 8 | tool: freshness thresholds | 2026-12-10 | `tools/study_freshness_check.py:4-8,30`, commit `1a4a4c6` | 60 d / 2 y classes for this table |

Method (dated 2026-12-12): verify-by-object before analysing — resolve
the cited row's landed commit, check parent/child/diff/blob, align the
two cohort sequences, then compute legs; anchored in the evidence table
above (<= 2 y class).

Proven math (named, any age, kept out of the dated count): Little's law
(mean queue wait is order-independent on one work-conserving worker —
consistent with C4: order preservation changed no total; cited via
Source #3's identical use).

## Limits

- SEEN/BURST/mirror/READY hub instants for this row are absent from this
  clone; READY->LANDED is a >216 s bound, and "first-try" rests on the
  brief's FIX naming plus single-commit git history, not a board export.
- Filed instant (#1) is decoded from the row id using the seat
  predecessor's documented encoding (Source #3); if the encoding differed
  for this row, filed-based durations shift, commit->flip (216 s) does not.
- Flip instants (C3, offset table) are brief-sourced; commit times,
  parents and blobs (C1, C2, C4, #7) are git-measured. Order equality
  (C4) is conditional on the brief's allocation list.
- The brief calls wave27 "25 git rows landed"; in-clone, the 25-commit
  squash cohort (C1) contains 5 commits whose rows had not flipped at
  freeze (C5), and only 20 flips are allocated in this brief. This study
  reports both counts under their own names and does not reconcile the
  brief's "25" beyond that.
- `tools/test_study_door.py` (FIRST-GO check named in the kit preamble)
  does not exist in this clone; door compliance is via the in-file STUDY
  note only, per the seat predecessor's recorded substitute. Not claimed
  to pass a door that is absent.
- n=1 row, n=25/20 cohort, one wave: leg comparisons are consistency
  evidence, not thresholds. Ranked scores are judgement.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave27-landing-1212.md` — 38 (>= 5), measured 2026-12-12 by checker sub-agent.
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave27-landing-1212.md` — exit 0: `dated=12 oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` — `5069 passed, 4 skipped, 309 xfailed in 247.55s` (checker sub-agent run 2026-12-12; this study adds no code).
- Scope: committed diff lists only `studies/git23-wave27-landing-1212.md` (harness delta reverted, `GATES.md` removed before commit, per Scope note).

## FILES

studies/git23-wave27-landing-1212.md (new)
