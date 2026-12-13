# git30 wave263 landing 2026-12-13: subject row t_261213045502efdf77 lands 20th of 22 (squash c1b461f 05:31:41Z, done 05:37:22Z, lag 341 s) — but the brief's SEEN+READY second for this seat is impossible, so READY->LANDED is a bound (341 s, 1938 s], not the naive 5097 s; 16 of 22 brief READY seconds predate their row's filing decode

Slug: `git30-wave263-landing-1212` · Study date: 2026-12-13 · Seat: git30 ·
Subject row: `t_261213045502efdf77` (SL-GOAL fill10b, cycle259 replacements —
this seat's own just-landed row, hub done 2026-12-13T05:37:22Z, **20th of 22**
relayed flips of the wave263 sweep) · This row:
`t_26121305443165b1e8` (SL-GOAL fill22c, cycle263 replacements, filed
2026-12-13T05:44:31Z decoded).

FILES: studies/git30-wave263-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git30-wave263-landing-1212.md` was absent in this worktree
  (brief CHECK red first, exit 2, 2026-12-13T05:50:22Z, below) and
  `git log --all --oneline -- studies/git30-wave263-landing-1212.md`
  returned 0 lines this run, so no sibling row landed this file first.
  Each of the 22 fill22c seats keeps its own slug, so no collision and
  this seat does not stand down.
- Subject landing is clean in git: exactly one squash subject names
  its row id (`c1b461f`, this run), one file, and this brief names no
  FIX round for this seat. The subject's artefact
  `studies/git30-wave259b-landing-1212.md` is readable in the clone, so
  no brief-not-readable / BRIEF-MIRROR wait applies to git30; the
  fill7e BURST-404 seats (git16/git17/git29/git42) are cohort rows
  below, cited from the brief, not re-measured hub-side.
- The pre-existing unstaged `opencode.json` edit in this worktree is
  harness seat configuration, never staged by this row — the same
  edit recorded by this seat's prior cuts
  (`studies/git30-wave259b-landing-1212.md:30-33`).

Brief CHECK red first (2026-12-13T05:50:22Z, before this write):
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave263-landing-1212.md` exits 2 (no such file). The
measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Wave263 sweep, git clock for the 22 relayed seats (tier M, this
  run): squashes 2026-12-13T05:26:03Z-2026-12-13T05:32:19Z (376 s
  span), sorted order git11 `b25942e` first to git24 `16f4ea0` last;
  subject `c1b461f` at position 20, parent `d933058` (git27, position
  19). Interleaved non-wave263 commits sit between some of these on
  main, so the 22 are an order, not one contiguous segment.
- Wave263 sweep, hub clock (tier B, this brief): hub done
  05:34:45Z-05:37:33Z, twenty-two seats, git11 first at 05:34:45Z and
  git24 last at 05:37:33Z; subject 20th at 05:37:22Z (168 s hub span).
  Git order = hub order over all 22 (M/B agree pairwise, this run).
- Leader recount after the wave (tier B): probes 05:38:20Z and
  05:41:04Z, OPEN=0 each, identical zero-set over the 22 seats. Probe 1
  is 58 s after the subject flip, probe 2 is 222 s after it.
- Clone HEAD freeze: `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`,
  committer 2026-12-13T05:46:54Z (git, tier M). Audit freeze
  2026-12-13T05:50:22Z (`date -u`, this run, at this file's red CHECK;
  the first write follows within minutes).
- My own row filed 2026-12-13T05:44:31Z (row-id decode, tier D) —
  429 s after the subject flip and 207 s after the second probe,
  which is why this study exists. (Subject's in-blob red CHECK was
  2026-12-13T05:05:04Z, `studies/git30-wave259b-landing-1212.md:35`.)
- Everything below is true only at its stated freeze. Brief context
  (READY remainder ~28 claimed READY incl. second rows git1/git4/git5
  flips 05:19:44Z-05:20:33Z era + git37; scoped landed >=1264,
  cycle263; restore target open >=50 / every-seat >=1) is tier B at
  the 05:41:04Z probe, quoted and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's
check; that path does not exist here (only
`tools/study_freshness_check.py` exists), so per in-tree precedent
(`studies/git30-wave259b-landing-1212.md:74-79`) the note ships
inside the deliverable. It is not claimed that the named door test
passes.

- **ASKS:** fill22c git30 allocation: audit this seat's own
  just-landed row `t_261213045502efdf77` (hub done 2026-12-13T05:37:22Z,
  brief-stated SEEN+READY 04:12:25Z) from row/note evidence to dated
  sources plus one ranked conclusion: its note chain, READY->LANDED
  latency, first-try vs FIX-rounds, then >=5 dated sources and a
  ranked fleet lesson (first = do first). One new file, this slug;
  stand down if the same file landed first from another row.
- **BEST:** Extend this seat's wave259b form, do not rebuild it: same
  tier labels, evidence table, two clocks, cohort and leg forms
  (`studies/git30-wave259b-landing-1212.md`, squash `c1b461f`).
  What is new and measurable here: (a) the subject is that wave259b
  study row itself, landed 20th of 22 in both clocks; (b) its brief
  READY second is **impossible** — it predates the row's filing
  decode by 2557 s and is byte-identical to the *predecessor* row's
  READY second (04:12:25Z for `t_261213035714572102`, cohort table
  `studies/git30-wave259b-landing-1212.md:250`), so the honest
  READY->LANDED is a bound, not 5097 s; (c) the same impossibility
  hits 16 of the 22 brief READY seconds, while the 6 plausible ones
  are READY-FIFO perfect (15/15 pairs); (d) the builder-tip evidence
  sha is again unresolvable. No new tool; one stdlib cohort replay.
- **DATA:** Measured this run at HEAD `068963b` (committer
  2026-12-13T05:46:54Z). Subject squash
  `c1b461fbd9c1070541b0722467f37f2d61e913c8` (committer
  2026-12-13T05:31:41Z), parent `d933058` (git27), one file
  `studies/git30-wave259b-landing-1212.md` +520/-0, blob
  `185e1ac7157545a403aaef2a802da357a61b7bf0` identical at the squash
  and at HEAD, ancestor of HEAD. In-blob evidence sha `75f767e`
  does NOT resolve (`git cat-file` exit 128 this run) — same
  regression as wave259b F2. Row-id decodes (first 12 digits
  YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py`,
  validated 2026-12-10) computed for all 22 rows this run: brief
  READY minus filed is negative for 16 seats, plausible (1017 s to
  3746 s) for 6. Hub seconds are tier B from this brief only —
  `notes_of` still drops `at` (`burst/supervisor.py:102-106`, read
  this run) and `RowResult` still carries no timestamp
  (`superleader/landing_process.py:347`, read this run).
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the
  subject squash identity and the 22-row cohort from one script;
  (3) grade the subject chain per leg, flagging the impossible
  READY second instead of computing on it; (4) bound READY->LANDED
  from stated clocks only (filed D, in-blob red CHECK B-text,
  squash M, done B); (5) check FIFO on the 6 valid READY seconds
  and endpoint lag identity on all 22; (6) findings, ranked
  conclusion re-checking wave259b winners, >=5 dated sources, then
  CHECK + freshness + full suite via reader/checker sub-agents.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave263-landing-1212.md`
  carries >=5 dated lines (count on READY note); subject chain
  tabulated with tier per cell, LANDED second 05:37:22Z (B) with
  squash `c1b461f` identified (M); READY->LANDED stated as a bound
  (341 s, 1938 s] with the naive 5097 s explicitly rejected and
  why; cohort table 22 rows with both spans and lag series;
  >=5 dated sources inside thresholds (freshness exit 0); ranked
  conclusion winner first; every commit touches this one file;
  `git status --porcelain` before commit shows only this file added
  plus the pre-existing harness `opencode.json` edit; full suite
  green with its count on the READY note.

## Question

The subject row is this seat's own fill10b row — the wave259b study
itself — brief-stated SEEN+READY 2026-12-13T04:12:25Z and flipped
done 2026-12-13T05:37:22Z as the 20th of 22 relayed flips of a sweep
whose git clock ran 05:26:03Z-05:32:19Z and whose hub clock ran
05:34:45Z-05:37:33Z. What is its true note chain, was it first-try,
and what is its honest READY->LANDED — given that the brief's READY
second predates the row's filing?

Answer, up front: the landing is on main and verified (F1); the
chain is pinned filed (D) -> squash (M) -> LANDED (B) but its READY
second is **not stated validly anywhere** — the brief's 04:12:25Z
belongs to the predecessor row (F2); READY->LANDED is therefore a
**bound (341 s, 1938 s]**, and the naive 5097 s arithmetic on the
brief pair must not be quoted (F3); the row is **first-try** on the
bounded git evidence (F4); 16 of 22 brief READY seconds are
impossible in the same way, while the 6 valid ones are READY-FIFO
15/15 and git order = hub order over all 22 (F5); and the refill
leg is again minutes behind the flip — this study's row filed
429 s after it (F6). The first lesson is to export and validate
per-row READY seconds in code (filed < READY < squash < LANDED),
because a recycled brief shorthand silently manufactures ~5000 s
latencies for three quarters of a wave.

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD
`068963b`, freeze 2026-12-13T05:46:54Z), **B** (brief-relayed: this
row's fill22c brief), **D** (derived: row-id decode or stdlib
`datetime` subtraction on labelled inputs), **B-text** (quoted by a
file inside this clone) or **NIC** (searched for, not found; never
interpolated). `commit_at` (committer UTC, M) and `note_at` (hub
note, B) are kept apart. A READY second is only used arithmetically
if it passes the validity window filed <= READY <= squash; seconds
failing it are reported as stated-but-invalid (tier B, flagged),
never silently dropped or silently used.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_261213045502efdf77` (id digits `261213045502`) | 2026-12-13T04:55:02Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py`) | Filing clock; any READY before this is impossible | Claim time or claimant |
| 2 | Claim / pulse / mirror leg | no second stated for this seat in this brief; brief allocates git30 no BURST-404 leg (unlike fill7e seats git16/17/29/42) | NIC (brief) / B negative | Filed->READY cannot be split into claim wait vs seat work | Whether the row waited on delivery before work |
| 3 | SEEN note | brief states combined `SEEN+READY 04:12:25Z` — **before row 1 by 2557 s, therefore not this row's SEEN**; identical to predecessor `t_261213035714572102` READY (`studies/git30-wave259b-landing-1212.md:250`) | B (stated, invalid for this row) | The brief shorthand was recycled across generations for this seat | This row's SEEN second or its pytest line |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git30-wave259b-landing-1212.md:72-150`) | B-text (in blob) | The landed attempt carried the required note | That the named door test ran — `tools/test_study_door.py` absent |
| 5 | READY note (at/by/sha) | **no valid READY second stated in this brief for this row**; in-blob READY section (`studies/git30-wave259b-landing-1212.md:497-520`) records branch `burst/t_261213045502efdf77` and evidence sha `75f767e`, which does NOT resolve here (exit 128) and no such branch ref exists locally | B-text (document) / M negative (sha) / NIC (second) | The row self-flagged READY between its in-blob red CHECK 05:05:04Z and its squash 05:31:41Z | The exact READY second, or builder==squash identity |
| 6 | FIX round(s) after READY | none named in this brief for this row; exactly one commit subject names this row id in the clone | B negative / M negative | No hold condition fired at the audit freeze | First-try PASS alone — see F4 full set |
| 7 | Landed squash naming seat git30 + row id | **`c1b461fbd9c1070541b0722467f37f2d61e913c8`**, exactly one, committer 2026-12-13T05:31:41Z, parent `d933058` (git27, position 19), position 20 of 22, one file `studies/git30-wave259b-landing-1212.md` +520/-0 | M | This sweep's landing commit exists in the clone | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `185e1ac7157545a403aaef2a802da357a61b7bf0` identical at `c1b461f:studies/git30-wave259b-landing-1212.md` and at HEAD; ancestor of HEAD; builder tip unresolvable (row 5) | M / M negative | The study at HEAD is byte-for-byte the landed squash | Builder==squash identity |
| 9 | Pre-land seat branch | `burst/t_261213045502efdf77` absent as local/remote-tracking ref this run; only this row's own `burst/t_26121305443165b1e8` exists locally | M negative | Branch evidence is perishable; squash is the durable record | Branch fate hub-side |
| 10 | Hub LANDED flip | 2026-12-13T05:37:22Z — **20th of 22** (git11 first 05:34:45Z) | B (brief) | Position on hub clock; squash->LANDED 341 s (D) | Git identity (rests on row id in subject, not clocks) |
| 11 | LANDED note sha | hub-side note not in clone; identified landing squash is `c1b461f` | NIC (note) / M (squash) | The sha a LANDED note must have recorded is pinned | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed in 138.25s` (exit 0), in-blob (`studies/git30-wave259b-landing-1212.md:515-517`) | B-text (in blob) | The row landed green | A count at a later HEAD (re-measured on this row's READY) |
| 13 | Leader OPEN=0 probes | 05:38:20Z (+58 s after subject flip) and 05:41:04Z (+222 s), identical zero-set over 22 seats | B | Seat zeroed by this wave; hence this fill22c study exists | Any second beyond row 10 |
| 14 | Audit freeze for this study | HEAD `068963b` committer 2026-12-13T05:46:54Z; audit freeze 2026-12-13T05:50:22Z | M | The state every M cell was read at | Hub state after 05:37:22Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's READY
second is NIC-valid; the brief's stated second (row 3) fails the
filed <= READY window and is used nowhere arithmetically. Hub note
text is NIC throughout.

## Legs — both clocks kept apart (derived on labelled inputs, this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed (D) -> in-blob red CHECK (B-text) | 602 s | decode -> in-file freeze 05:05:04Z | D; seat work had begun by then, READY still ahead |
| READY -> landed squash | NIC (point); in (0 s, 1597 s] | NIC -> committer (M) | bound only: READY in (05:05:04Z, 05:31:41Z] |
| landed squash -> LANDED note | **341 s (5m41s)** | committer (M) -> hub note (B) | D; position-20 sweep lag, series below |
| **READY -> LANDED (total)** | **bound (341 s, 1938 s]** | NIC -> hub note (B) | **not a point value** — naive brief-pair 5097 s rejected (F3): READY 04:12:25Z < filed 04:55:02Z by 2557 s |
| filed -> LANDED note | 2540 s (42m20s) | D -> hub note (B) | D; a total pooling pre-READY work with landing wait |
| filed -> landed squash | 2199 s (36m39s) | D -> committer (M) | D |

## Cohort — all 22 relayed seats (git order = hub order)

Squash/done are M/B; filed is D (decode, this run); brief READY is B
with a validity flag vs the filed <= READY <= squash window. Lag =
done - squash (D). Positions identical in both clocks, 22/22.

| Pos | Seat | Filed (D) | Brief SEEN+READY (B) | Squash (M, UTC) | Done (B) | Lag | READY valid? |
|---|---|---|---|---|---|---|---|
| 1 | git11 | 04:47:12 | 05:10:31 | `b25942e` 05:26:03 | 05:34:45 | 522 s | yes |
| 2 | git29 | 04:10:22 | 05:10:47 | `5a0a422` 05:26:14 | 05:34:56 | 522 s | yes (fill7e mirror) |
| 3 | git16 | 04:10:18 | 05:10:58 | `1adf4f9` 05:26:21 | 05:35:02 | 521 s | yes (fill7e mirror) |
| 4 | git15 | 04:47:20 | 03:59:46 | `c255ac3` 05:26:26 | 05:35:09 | 523 s | **no (-2854 s vs filed)** |
| 5 | git12 | 04:47:14 | 03:56:04 | `82e44d6` 05:26:38 | 05:35:14 | 516 s | **no (-3070 s)** |
| 6 | git20 | 04:47:25 | 03:56:19 | `6176dfe` 05:26:45 | 05:35:19 | 514 s | **no (-3066 s)** |
| 7 | git23 | 04:54:54 | 05:11:51 | `34b338c` 05:26:48 | 05:35:24 | 516 s | yes |
| 8 | git17 | 04:10:20 | 05:11:56 | `73d5dae` 05:26:54 | 05:35:32 | 518 s | yes (fill7e mirror) |
| 9 | git22 | 04:47:28 | 04:10:49 | `9034843` 05:27:03 | 05:35:38 | 515 s | **no (-2199 s)** |
| 10 | git32 | 04:47:33 | 03:55:51 | `7cad736` 05:27:05 | 05:35:44 | 519 s | **no (-3102 s)** |
| 11 | git35 | 04:47:37 | 03:57:05 | `ba6181b` 05:27:18 | 05:36:14 | 536 s | **no (-3032 s)** |
| 12 | git42 | 04:10:23 | 05:12:49 | `2ebede2` 05:27:23 | 05:36:19 | 536 s | yes (fill7e mirror) |
| 13 | git14 | 04:47:17 | 04:01:54 | `aaf15d8` 05:27:28 | 05:36:24 | 536 s | **no (-2723 s)** |
| 14 | git13 | 04:47:16 | 04:01:01 | `bbc1443` 05:28:54 | 05:36:36 | 462 s | **no (-2775 s)** |
| 15 | git26 | 04:54:59 | 04:15:49 | `d504b47` 05:29:30 | 05:36:43 | 433 s | **no (-2350 s)** |
| 16 | git28 | 04:55:01 | 04:12:50 | `da576c3` 05:29:54 | 05:36:52 | 418 s | **no (-2531 s)** |
| 17 | git25 | 04:54:57 | 04:13:28 | `56bdbbc` 05:30:15 | 05:37:00 | 405 s | **no (-2489 s)** |
| 18 | git19 | 04:47:24 | 03:55:34 | `50e6bff` 05:31:01 | 05:37:11 | 370 s | **no (-3110 s)** |
| 19 | git27 | 04:47:30 | 03:55:16 | `d933058` 05:31:25 | 05:37:17 | 352 s | **no (-3134 s)** |
| 20 | **git30** | **04:55:02** | **04:12:25** | **`c1b461f` 05:31:41** | **05:37:22** | **341 s** | **no (-2557 s)** |
| 21 | git33 | 04:47:35 | 03:56:32 | `10c1512` 05:32:06 | 05:37:29 | 323 s | **no (-3063 s)** |
| 22 | git24 | 04:54:56 | 04:14:44 | `16f4ea0` 05:32:19 | 05:37:33 | 314 s | **no (-2412 s)** |

All times 2026-12-13 UTC. Cohort statistics (computed this run,
stdlib `datetime` on the labelled inputs above):

- Validity: 6 of 22 brief READY seconds are plausible
  (git11, git16, git17, git23, git29, git42; filed->READY 1017 s to
  3746 s); 16 predate filing by 2199 s to 3134 s. The 16 are not
  random errors: their values coincide with the predecessor wave's
  READY column (two in-clone spot checks exact: git30 04:12:25Z at
  `studies/git30-wave259b-landing-1212.md:250`, git24 04:14:44Z at
  `:256`). Naive READY->LANDED on the brief pairs would read
  4854 s-6121 s for those 16 seats — manufactured latency.
- Valid-6 FIFO: READY order git11 05:10:31, git29 05:10:47,
  git16 05:10:58, git23 05:11:51, git17 05:11:56, git42 05:12:49;
  landing order among the same six identical — **15/15 pairs
  concordant, 0 discordant**. Their valid READY->LANDED values:
  1454 s, 1449 s, 1444 s, 1413 s, 1416 s, 1410 s (range 1410-1454 s).
- Spans and lag: git 376 s, hub 168 s; lag series by position
  522, 522, 521, 523, 516, 514, 516, 518, 515, 519, 536, 536, 536,
  462, 433, 418, 405, 370, 352, **341 (subject)**, 323, 314 s.
  Endpoint identity holds exactly: 522-314 = 208 = 376-168. The
  lag is flat (~515-536 s) for the first 13 positions, then falls
  — a plateau then a fall, not a monotone ladder (cf. wave259b's
  bump-then-fall; series must be published, never assumed).

## Findings

- **F1 (landing verified, M).** One squash (`c1b461f`), one file
  +520/-0, parent `d933058` (git27, position 19), blob `185e1ac7`
  identical at squash and HEAD, ancestor of HEAD. Position 20 of
  22 in both clocks; git order = hub order over all 22.
- **F2 (READY second invalid in the brief; builder identity lost
  again).** Filed (D) -> squash (M) -> LANDED (B) is pinned. The
  brief's SEEN+READY 04:12:25Z predates filing by 2557 s and
  equals the predecessor row's READY second — recycled shorthand,
  not this row's note. Unpinned: claim/pulse second, SEEN second,
  true READY second (bounded in Legs), hub note texts, and the
  builder tip (in-blob evidence sha `75f767e` unresolvable, no
  branch ref — rows 5/9). Wave259b recorded the ref as perishable;
  one wave later, perishable again.
- **F3 (READY->LANDED is a bound; 5097 s must not be quoted).**
  Naive subtraction on the brief pair gives 5097 s, longer than
  the row's entire filed->LANDED span (2540 s) — a self-refuting
  number. Honest statement: READY in (05:05:04Z, 05:31:41Z], so
  READY->LANDED in (341 s, 1938 s], with 341 s of it the measured
  squash->LANDED lag and the rest lander queue. Any ranking that
  consumed the brief pair would rank git30's wait above every
  valid seat's (1410-1454 s) on an artefact.
- **F4 (first-try, bounded negative).** One squash, one file, no
  FIX leg named for this seat, no FIX-subject commit naming the
  row id, in-blob suite green (`5093 passed`, row 12). Caveat as
  wave259b: with the builder tip gone, a commit-less FIX would be
  git-invisible, so first-try rests on the brief negative plus
  the green in-blob suite, not on commit count alone.
- **F5 (brief READY export is generation-mixed; valid subset is
  FIFO-perfect).** 16/22 brief READY seconds impossible
  (prefiled by 2199-3134 s, coinciding with the predecessor wave's
  READY column); the 6 valid seconds are READY-FIFO 15/15 with
  READY->LANDED 1410-1454 s. Conclusion is narrow: where the
  export is valid the queue reads by READY; the export itself —
  not the lander — is this wave's defect. Git/hub order agreement
  (22/22) and the lag endpoint identity (522-314 = 376-168)
  hold regardless, because they use no READY second.
- **F6 (refill cadence persists, slightly shorter).** Subject flip
  05:37:22Z; probes OPEN=0 at +58 s and +222 s; this refill row
  filed 2026-12-13T05:44:31Z, **429 s after the flip** (207 s
  after probe 2). This seat's refill leg now reads 440 s
  (wave251), 483 s (wave256), 483 s (wave259b), 429 s (wave263):
  filing from the LANDED event remains unadopted in effect.
- **F7 (lag shape changed again).** Wave259b: bump 360->378 then
  fall to 179 s. Wave263: plateau 514-536 s for 13 positions,
  then fall 462->314 s. Two consecutive waves, two different
  interior shapes, same endpoint identity. Monotonicity is not a
  property of the sweep; the published series is the only honest
  form.

## Ranked conclusion (first = do first)

Prior winners re-checked at this freeze (M/B): wave259b rule 1
(file from the LANDED flip) — **still unadopted**: refill filed
429 s after the flip, 207 s after a probe pair that already knew
(F6); wave259b rule 2 (export READY/LANDED seconds per row in
code) — **adopted in the brief, but corruptly this wave**: seconds
are exported, yet 16 of 22 are the predecessor generation's values
(F5), and `notes_of` still drops `at`
(`burst/supervisor.py:102-106`) with `RowResult` still carrying no
timestamp (`superleader/landing_process.py:347`); wave259b rule 3
(order by READY, publish spans + lag series) — **confirmed on the
valid subset** (15/15, F5) with F7's shape caveat; rule 4 (split
at READY) — **confirmed and extended**: an invalid READY must
bound, not pool (F3); rule 5 (verify the squash, distrust branch
tips) — **done and regressed again** (F1/F2): evidence sha
`75f767e` unresolvable one wave on.

1. **Export each row's READY second from its own hub note in code,
   and validate filed < READY < squash < LANDED before any latency
   is quoted; an invalid second bounds the leg, never computes
   it.** This wave the brief shorthand recycled the predecessor
   wave's READY column for 16 of 22 seats, manufacturing
   4854 s-6121 s latencies (F5) and a self-refuting 5097 s for
   this row (F3). Keep `at` in `notes_of`
   (`burst/supervisor.py:102-106`), carry ready/landed stamps on
   `RowResult` (`superleader/landing_process.py:347`) keyed by
   row id, and add a test asserting the window per row (red
   first, then green). Until then every READY->LANDED ranking
   from a brief must pass the validity window or be published
   as a bound.
2. **File each zeroed seat's next row from the LANDED flip event,
   not the probe pair.** Seat's leg: 429 s this wave (440/483/483 s
   before) behind probes that already read OPEN=0 at +58 s/+222 s
   (F6). The supervisor already posts the LANDED note on that
   event; keying the refill to it recovers the measured minutes
   at zero new tool and zero new data (H01 on the refill leg).
3. **Order and read a drain by the READY note where valid, and
   publish position, both spans, and the full lag series.**
   Valid-6 FIFO 15/15 here; lag plateau-then-fall (522...536...
   314 s) with endpoint identity 522-314 = 376-168 = 208 s (F5/F7).
   Never assume the last wave's interior shape recurs.
4. **Split every wait ranking at READY, and bound — never pool —
   legs whose READY second is missing or invalid.** Filed->LANDED
   2540 s pools 602 s+ of pre-READY work with the landing leg;
   READY->LANDED (341 s, 1938 s] is the honest form for this row
   (F3). Report filed->READY and READY->LANDED separately
   (taxonomy in `tests/test_fill23_claim_to_land_1210.py`).
5. **Verify the landed squash before any chain cell is written,
   and treat the squash — not the builder branch — as the durable
   record.** Done here for `c1b461f` (F1); the in-blob evidence
   sha `75f767e` is again unresolvable (F2). Audit against the
   squash at freeze time; never quote a branch tip as permanently
   resolvable.

**Winner: rule 1, executed first** — per-row READY export with the
validity window. It is the only lesson whose absence actively
fabricates numbers: three quarters of this wave's brief READY
seconds would have ranked seats by a predecessor wave's queue
position. Rule 2 returns measured minutes on the next wave; rules
3-5 keep the reading honest once the seconds can be trusted.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill22c brief `t_26121305443165b1e8` (git30 allocation: subject `t_261213045502efdf77` done 2026-12-13T05:37:22Z, brief SEEN+READY 04:12:25Z; sweep window 05:34:45Z-05:37:33Z over 22 seats with done seconds and READY seconds; probes 05:38:20Z/05:41:04Z OPEN=0; scoped landed >=1264, cycle263; restore target open >=50) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `068963b` (committer 2026-12-13T05:46:54Z), audit freeze 2026-12-13T05:50:22Z: identity of `c1b461f`, blob equality `185e1ac7`, parent `d933058`, 22-commit cohort table, one squash per relayed row id (22/22), row-id decodes 22/22, READY-validity flags, `75f767e` unresolvable (exit 128), UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed file `studies/git30-wave259b-landing-1212.md` (squash `c1b461f`, committer 2026-12-13T05:31:41Z, +520/-0): FIRST-GO note (lines 72-150), predecessor READY 04:12:25Z (line 250), READY section with branch/evidence sha/suite (lines 497-520), red CHECK freeze 05:05:04Z (line 35) | 2026-12-13 | tool (within 60d) |
| S4 | This seat's prior cuts `studies/git30-wave256-landing-1212.md` and `studies/git30-wave251-landing-1212.md` (as cited inside S3): tier/leg house forms and the refill-cadence series re-checked in F6 | 2026-12-13 | tool (within 60d) |
| S5 | Sister payloads landed in the same wave263 sweep (M, this run): the 21 other relayed payloads in the cohort table with squash shas/stamps (git11 `b25942e` through git24 `16f4ea0`) | 2026-12-13 | tool (within 60d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py` (read at HEAD this run): row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method (validated 2026-12-10) and claim->READY->commit->LANDED leg taxonomy | 2026-12-12 | method (within 2y) |
| S7 | `burst/supervisor.py:102-106` (read at HEAD this run): `notes_of` drops note `at`, so hub note seconds are tier B via the brief | 2026-12-13 | tool (within 60d) |
| S8 | `superleader/landing_process.py:347` (read at HEAD this run): `RowResult` carries row/branch/sha fields but no timestamp, which rule 1 extends | 2026-12-13 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py:1-8` (read at HEAD this run): 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-13 | tool (within 60d) |
| S10 | This worktree's pre-existing unstaged `opencode.json` harness edit (observed at claim time): never staged by this row | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S1-S5, S7-S10 are within 60 days of
2026-12-13, method source S6 within 2 years. Hub note seconds
(LANDED, probes, and every brief READY) are tier B (S1); the 16
invalid READY seconds are reported as stated-but-invalid and used
in no latency arithmetic. The claim/pulse second and this row's
true READY second are NIC and never interpolated. Nothing hub-side
was re-measured in this clone and no number rests on an invented
timestamp.

## Risks

- Every hub second is brief tier B. If a hub export names a
  different READY second for `t_261213045502efdf77`, F3's bound
  becomes a point value and must be re-issued, not patched — the
  bound logic (filed, red CHECK, squash, done) is unaffected.
- The decode method (S6) is validated 2026-12-10 against earlier
  rows; if row-id semantics changed for cycle263 rows, the
  validity flags (F5) would need re-issue. The git30 flag is
  corroborated independently: the brief second equals the
  predecessor row's in-clone READY second exactly (S3 line 250),
  which no decode change explains.
- Valid-6 FIFO rests on 6 READY seconds from one brief; the
  15/15 reading is reported as a subset result, never extended
  to the 16 invalid seats.
- The lag endpoint identity is arithmetic under order-preserving
  clocks; interior shapes are measured per wave (F7) and must
  not be extrapolated.
- Builder-tip evidence is unresolvable at this freeze (F2):
  first-try (F4) rests on the brief negative and in-blob suite
  line alone.
- Other-open-row states (scoped landed >=1264, ~28 READY remainder)
  are brief tier B at the 05:41:04Z probe; the git-visible sweep
  is the only later work this audit read.

## FILES

studies/git30-wave263-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave263-landing-1212.md`
  — red first (exit 2, no file, measured 2026-12-13T05:50:22Z), green
  count carried on the READY note below (floor >= 5); re-measured
  after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave263-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Full suite: `python3 -m pytest -q` — last line carried on the
  READY note. This row adds no code; measured on the committed
  state by the checker sub-agent.
- `git status --porcelain` — before commit shows only this studies
  file added plus the pre-existing unstaged harness `opencode.json`
  edit, never staged by this row; every commit touches this one
  studies file only (`git show --stat`, per commit).

## READY

READY: branch `burst/t_26121305443165b1e8`; evidence commit: the
first commit that adds this file — its sha is recorded below after
the commit, and on the row note (the supervisor pushes). One new
file: `studies/git30-wave263-landing-1212.md`.

- Evidence commit:
  `2574ac4e67cb7918b0e01a9cf7aac7e9e3449858` (first commit adding this
  file; the final commit re-states this READY line only)

CHECK output (measured 2026-12-13, re-run after this restatement):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave263-landing-1212.md` = 39 (exit 0, floor >= 5,
re-measured after this restatement); freshness
`python3 tools/study_freshness_check.py
studies/git30-wave263-landing-1212.md` = exit 0, `dated=16
oldest=2026-12-10 reference=2026-12-13`; full suite
`python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312 xfailed
in 136.13s (0:02:16)` (exit 0, checker sub-agent run on the committed
state at evidence commit `2574ac4`). `git status --porcelain` before
commit showed only this studies file added plus the pre-existing
unstaged harness `opencode.json` edit, never staged by this row;
every commit this row made touches this one studies file only.
