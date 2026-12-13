# git30 wave266b landing 2026-12-13: subject row t_26121305443165b1e8 lands 6th of 17 in both clocks (squash 44ecf3b 06:11:27Z tier M, hub done 06:15:32Z tier B, lag 245 s) — but this brief states no READY second for this seat, so READY->LANDED is a bound (245 s, 1510 s], not a point; git order = hub order 17/17, git span 41 s vs hub span 90 s

Slug: `git30-wave266b-landing-1212` · Study date: 2026-12-13 · Seat: git30 ·
Subject row: `t_26121305443165b1e8` (SL-GOAL fill22c, cycle263 replacements —
this seat's own just-landed row, hub done 2026-12-13T06:15:32Z, **6th of 17**
flips of the wave266b sweep) · This row: `t_2612130622360690cd`
(SL-GOAL fill17, cycle266 replacements, filed 2026-12-13T06:22:36Z decoded).

FILES: studies/git30-wave266b-landing-1212.md (new — this study only)

## Stand-down (Done-when 0), measured this run before this row's first commit

- `studies/git30-wave266b-landing-1212.md` was absent in this worktree
  (brief CHECK red first, exit 2, 2026-12-13T06:35:12Z, below) and
  `git log --all --oneline -- studies/git30-wave266b-landing-1212.md`
  returned 0 lines this run, so no sibling row landed this file first.
  Each of the 17 fill17 seats keeps its own slug, so no collision and
  this seat does not stand down.
- Subject landing is clean in git: exactly one squash subject names
  its row id (`44ecf3b`, this run), one file, and this brief names no
  FIX round for this seat. The subject's artefact
  `studies/git30-wave263-landing-1212.md` is readable in the clone, so
  no brief-not-readable / BRIEF-MIRROR wait applies to git30; git21's
  BURST-404 -> mirror leg is a cohort row below, cited from the brief.
- The pre-existing unstaged `opencode.json` edit in this worktree is
  harness seat configuration, never staged by this row — the same
  edit recorded by this seat's prior cuts
  (`studies/git30-wave263-landing-1212.md:27-30`).

Brief CHECK red first (2026-12-13T06:35:12Z, before this write):
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git30-wave266b-landing-1212.md` exits 2 (no such file). The
measured count on the READY note below is the green run.

## Freezes (stated, never smoothed)

- Wave266b sweep, git clock for the 17 relayed seats (tier M, this
  run): squashes 2026-12-13T06:11:14Z-2026-12-13T06:11:55Z (41 s
  span), sorted order git42 `ab27b9c` first to git22 `18ed46c` last;
  subject `44ecf3b` at position 6, parent `9dd54a9` (git33, position 5).
  One non-cohort commit (`0252f00`, git12) interleaves at 06:11:37Z
  between cohort positions 9 and 10, so the 17 are an order, not one
  contiguous segment; table positions below are cohort positions.
- Wave266b sweep, hub clock (tier B, this brief): hub done
  06:14:37Z-06:16:07Z, seventeen seats, git42 first at 06:14:37Z and
  git22 last at 06:16:07Z; subject 6th at 06:15:32Z (90 s hub span).
  Git order = hub order over all 17 (M/B agree pairwise, this run).
- Leader recount after the wave (tier B): probes 06:16:59Z and
  06:19:38Z, OPEN=0 each, identical zero-set over the 17 seats. Probe 1
  is 87 s after the subject flip, probe 2 is 246 s after it.
- Clone HEAD freeze: `7b204c92b2fc3cfe3efba6d22895582a66932f81`,
  committer 2026-12-13T06:31:29Z (git, tier M). Audit freeze
  2026-12-13T06:35:12Z (`date -u`, this run, at this file's red CHECK;
  the first write follows within minutes).
- My own row filed 2026-12-13T06:22:36Z (row-id decode, tier D) —
  424 s after the subject flip and 178 s after the second probe,
  which is why this study exists. (Subject's in-blob red CHECK was
  2026-12-13T05:50:22Z, `studies/git30-wave263-landing-1212.md:54-55`.)
- Everything below is true only at its stated freeze. Brief context
  (scoped landed >=1306, cycle266; restore target open >=50 /
  every-seat >=1; other open rows on 404-mirror) is tier B, quoted
  and not re-measured.

## STUDY note (5 parts, FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's
check; that path does not exist here (only
`tools/study_freshness_check.py` exists, `ls` exit 2 this run), so
per in-tree precedent (`studies/git30-wave263-landing-1212.md:68-73`)
the note ships inside the deliverable. It is not claimed that the
named door test passes.

- **ASKS:** fill17 git30 allocation: audit this seat's own
  just-landed row `t_26121305443165b1e8` (hub done 2026-12-13T06:15:32Z)
  from row/note evidence to dated sources plus one ranked conclusion:
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN
  pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated
  sources and a ranked fleet lesson (first = do first). One new file,
  this slug; stand down if the same file landed first from another row.
- **BEST:** Extend this seat's wave263 form, do not rebuild it: same
  tier labels, evidence table, two clocks, cohort and leg forms
  (`studies/git30-wave263-landing-1212.md`, squash `44ecf3b`).
  What is new and measurable here: (a) the subject is that wave263
  study row itself, landed 6th of 17 in both clocks; (b) this brief
  states **no READY second at all for git30** (and none for 16 of the
  17 seats — only git21 carries a chain), so READY->LANDED is a
  bound, honestly, where wave263's brief fabricated one; (c) builder
  evidence sha `2574ac4` is again unresolvable; (d) git/hub order is
  again perfect and the lag series again changes interior shape.
  No new tool; one stdlib cohort replay.
- **DATA:** Measured this run at HEAD `7b204c9` (committer
  2026-12-13T06:31:29Z). Subject squash
  `44ecf3beb4e852f1398d9357e2ba19ca5685c369` (committer
  2026-12-13T06:11:27Z), parent `9dd54a9` (git33), one file
  `studies/git30-wave263-landing-1212.md` +466/-0, blob
  `42631d71cf9571300c3418afe0aeea1c4005d643` identical at the squash
  and at HEAD, ancestor of HEAD. In-blob evidence sha `2574ac4`
  does NOT resolve (`git cat-file` exit 128 this run) — same
  regression as wave259b/wave263. Row-id decodes (first 12 digits
  YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:147`,
  validated 2026-12-10) computed for all 17 rows this run: 16 filed
  05:44:05Z-05:44:39Z (34 s cluster), git21 filed 05:26:30Z. Hub
  seconds are tier B from this brief only — `notes_of` still drops
  `at` (`burst/supervisor.py:102-106`, read this run) and `RowResult`
  still carries no timestamp (`superleader/landing_process.py:347-360`,
  read this run).
- **PLAN:** (1) stand-down + brief CHECK red (above); (2) replay the
  subject squash identity and the 17-row cohort from one script;
  (3) grade the subject chain per leg, treating the missing READY
  second as NIC and bounding instead of computing; (4) bound
  READY->LANDED from stated clocks only (filed D, in-blob red CHECK
  B-text, squash M, done B); (5) check order concordance and the lag
  endpoint identity on all 17, and grade git21's stated mirror chain
  as the cohort's only point-valued READY leg; (6) findings, ranked
  conclusion re-checking wave263 winners, >=5 dated sources, then
  CHECK + freshness + full suite via reader/checker sub-agents.
- **DONE-10/10:** stand-down clean; file exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave266b-landing-1212.md`
  carries >=5 dated lines (count on READY note); subject chain
  tabulated with tier per cell, LANDED second 06:15:32Z (B) with
  squash `44ecf3b` identified (M); READY->LANDED stated as a bound
  (245 s, 1510 s] — never a point, because no READY second is stated;
  cohort table 17 rows with both spans and lag series; >=5 dated
  sources inside thresholds (freshness exit 0); ranked conclusion
  winner first; every commit touches this one file; `git status
  --porcelain` before commit shows only this file added plus the
  pre-existing harness `opencode.json` edit; full suite green with
  its count on the READY note.

## Question

The subject row is this seat's own fill22c row — the wave263 study
itself — flipped done 2026-12-13T06:15:32Z as the 6th of 17 relayed
flips of a sweep whose git clock ran 06:11:14Z-06:11:55Z and whose
hub clock ran 06:14:37Z-06:16:07Z. What is its true note chain, was
it first-try, and what is its honest READY->LANDED — given that
this brief states no READY second for this seat?

Answer, up front: the landing is on main and verified (F1); the
chain is pinned filed (D) -> squash (M) -> LANDED (B) but its READY
second is **not stated anywhere in this brief** (F2); READY->LANDED
is therefore a **bound (245 s, 1510 s]** (F3); the row is
**first-try** on the bounded git evidence (F4); git order = hub
order over all 17 with the lag endpoint identity exact (F5); and
the refill leg is again minutes behind the flip — this study's row
filed 424 s after it (F6). The first lesson is unchanged from
wave263: export and validate per-row READY seconds in code —
this wave the brief at least fabricated none.

## Method (provenance tiers; two clocks kept apart)

Every cell is labelled **M** (git-measured this run at HEAD
`7b204c9`, freeze 2026-12-13T06:31:29Z), **B** (brief-relayed: this
row's fill17 brief), **D** (derived: row-id decode or stdlib
`datetime` subtraction on labelled inputs), **B-text** (quoted by a
file inside this clone) or **NIC** (searched for, not found; never
interpolated). `commit_at` (committer UTC, M) and `note_at` (hub
note, B) are kept apart. A READY second is only used arithmetically
if this brief states one for that seat; a missing second bounds
the leg, never computes it.

## Evidence table — subject row chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed: `t_26121305443165b1e8` (id digits `261213054431`) | 2026-12-13T05:44:31Z | D (decode; method `tests/test_fill23_claim_to_land_1210.py:147`) | Filing clock; any READY before this is impossible | Claim time or claimant |
| 2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | no second stated for this seat in this brief; brief allocates git30 no 404 leg (unlike git21, below) | NIC (brief) / B negative | Filed->READY cannot be split into claim wait vs seat work | Whether the row waited on delivery before work |
| 3 | SEEN note (pytest line) | no SEEN second or text stated for this seat; in-blob red CHECK 2026-12-13T05:50:22Z (`studies/git30-wave263-landing-1212.md:54-55`) proves work had begun | NIC (second/text) / B-text (red CHECK) | Seat work began before READY, at/after 05:50:22Z | This row's SEEN second or its pytest line |
| 4 | STUDY note (FIRST-GO) inside the landed artefact | present (5-part note at `studies/git30-wave263-landing-1212.md:66-131`) | B-text (in blob) | The landed attempt carried the required note | That the named door test ran — `tools/test_study_door.py` absent |
| 5 | READY note (at/by/sha) | **no READY second stated in this brief for this row**; in-blob READY section (`studies/git30-wave263-landing-1212.md:443-466`) records branch `burst/t_26121305443165b1e8` and evidence sha `2574ac4e67cb7918b0e01a9cf7aac7e9e3449858`, which does NOT resolve here (exit 128) and no such branch ref exists locally | B-text (document) / M negative (sha) / NIC (second) | The row self-flagged READY between its in-blob red CHECK 05:50:22Z and its squash 06:11:27Z | The exact READY second, or builder==squash identity |
| 6 | FIX round(s) after READY | none named in this brief for this row; exactly one commit subject names this row id in the clone | B negative / M negative | No hold condition fired at the audit freeze | First-try PASS alone — see F4 full set |
| 7 | Landed squash naming seat git30 + row id | **`44ecf3beb4e852f1398d9357e2ba19ca5685c369`**, exactly one, committer 2026-12-13T06:11:27Z, parent `9dd54a9` (git33, position 5), position 6 of 17, one file `studies/git30-wave263-landing-1212.md` +466/-0 | M | This sweep's landing commit exists in the clone | Any note-leg second |
| 8 | Squash equivalence of the landed sha | blob `42631d71cf9571300c3418afe0aeea1c4005d643` identical at `44ecf3b:studies/git30-wave263-landing-1212.md` and at HEAD; ancestor of HEAD; builder tip unresolvable (row 5) | M / M negative | The study at HEAD is byte-for-byte the landed squash | Builder==squash identity |
| 9 | Pre-land seat branch | `burst/t_26121305443165b1e8` absent as local/remote-tracking ref this run | M negative | Branch evidence is perishable; squash is the durable record | Branch fate hub-side |
| 10 | Hub LANDED flip | 2026-12-13T06:15:32Z — **6th of 17** (git42 first 06:14:37Z) | B (brief) | Position on hub clock; squash->LANDED 245 s (D) | Git identity (rests on row id in subject, not clocks) |
| 11 | LANDED note sha | hub-side note not in clone; identified landing squash is `44ecf3b` | NIC (note) / M (squash) | The sha a LANDED note must have recorded is pinned | The note's own text |
| 12 | Landing-time suite for the subject | `5093 passed, 4 skipped, 312 xfailed in 136.13s` (exit 0), in-blob (`studies/git30-wave263-landing-1212.md:454-466`) | B-text (in blob) | The row landed green | A count at a later HEAD (re-measured on this row's READY) |
| 13 | Leader OPEN=0 probes | 06:16:59Z (+87 s after subject flip) and 06:19:38Z (+246 s), identical zero-set over 17 seats | B | Seat zeroed by this wave; hence this fill17 study exists | Any second beyond row 10 |
| 14 | Audit freeze for this study | HEAD `7b204c9` committer 2026-12-13T06:31:29Z; audit freeze 2026-12-13T06:35:12Z | M | The state every M cell was read at | Hub state after 06:15:32Z |

Read strictly: rows 7-8 are the strongest facts (M). Row 5's READY
second is NIC; no second is stated in this brief for this seat, so
none is used arithmetically anywhere below. Hub note text is NIC
throughout.

## Legs — both clocks kept apart (derived on labelled inputs, this run)

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed (D) -> in-blob red CHECK (B-text) | 351 s | decode -> in-file freeze 05:50:22Z | D; seat work had begun by then, READY still ahead |
| READY -> landed squash | NIC (point); in (0 s, 1265 s] | NIC -> committer (M) | bound only: READY in (05:50:22Z, 06:11:27Z] |
| landed squash -> LANDED note | **245 s (4m05s)** | committer (M) -> hub note (B) | D; position-6 sweep lag, series below |
| **READY -> LANDED (total)** | **bound (245 s, 1510 s]** | NIC -> hub note (B) | **not a point value** — no READY second is stated for this seat (F3) |
| filed -> LANDED note | 1861 s (31m01s) | D -> hub note (B) | D; a total pooling pre-READY work with landing wait |
| filed -> landed squash | 1616 s (26m56s) | D -> committer (M) | D |

git21 contrast (the cohort's only stated chain, tier B, this
brief): filed 05:26:30Z (D) -> BURST-404 05:27:32Z (62 s) -> mirror
05:31:29Z (237 s) -> SEEN+READY 05:57:42Z, sha `ed529710291c`
(1573 s after mirror; sha does not resolve in this clone, M
negative this run) -> squash `b7ca6f4` 06:11:45Z (843 s after
READY) -> done 06:15:53Z. Its READY->LANDED is the cohort's only
computable point value: **1091 s** (843 s to squash + 248 s flip lag).
git21 filed 18 minutes before the 16-seat filing cluster yet landed
12th of 17 — early filing bought no early landing in this sweep.

## Cohort — all 17 relayed seats (git order = hub order)

Squash/done are M/B; filed is D (decode, this run); this brief
states a READY second for git21 only (flagged in the table). Lag =
done - squash (D). Positions identical in both clocks, 17/17.

| Pos | Seat | Filed (D) | Squash (M, UTC) | Done (B) | Lag | Files |
|---|---|---|---|---|---|---|
| 1 | git42 | 05:44:39 | `ab27b9c` 06:11:14Z | 06:14:37Z | 203 s | 1 file, +174 |
| 2 | git32 | 05:44:34 | `06e132d` 06:11:16Z | 06:14:42Z | 206 s | 1 file, +408 |
| 3 | git15 | 05:44:08 | `be097ae` 06:11:18Z | 06:14:47Z | 209 s | 1 file, +324 |
| 4 | git23 | 05:44:19 | `eb5e510` 06:11:21Z | 06:15:20Z | 239 s | 1 file, +283 |
| 5 | git33 | 05:44:35 | `9dd54a9` 06:11:25Z | 06:15:29Z | 244 s | 1 file, +128 |
| 6 | **git30** | **05:44:31** | **`44ecf3b` 06:11:27Z** | **06:15:32Z** | **245 s** | **1 file, +466** |
| 7 | git35 | 05:44:37 | `4b95a73` 06:11:29Z | 06:15:36Z | 247 s | 1 file, +322 |
| 8 | git14 | 05:44:06 | `70fb049` 06:11:32Z | 06:15:39Z | 247 s | 1 file, +416 |
| 9 | git16 | 05:44:09 | `965106e` 06:11:34Z | 06:15:41Z | 247 s | 1 file, +347 |
| 10 | git19 | 05:44:14 | `fd454ad` 06:11:39Z | 06:15:48Z | 249 s | 1 file, +393 |
| 11 | git17 | 05:44:11 | `44e0a6c` 06:11:41Z | 06:15:50Z | 249 s | 1 file, +404 |
| 12 | git21 | 05:26:30 | `b7ca6f4` 06:11:45Z | 06:15:53Z | 248 s | 1 file, +184 |
| 13 | git20 | 05:44:16 | `752f521` 06:11:47Z | 06:15:55Z | 248 s | 1 file, +406 |
| 14 | git13 | 05:44:05 | `d9b4414` 06:11:49Z | 06:15:58Z | 249 s | 1 file, +202 |
| 15 | git27 | 05:44:26 | `f97f4b4` 06:11:51Z | 06:16:01Z | 250 s | 1 file, +196 |
| 16 | git25 | 05:44:23 | `8ac2eb1` 06:11:53Z | 06:16:04Z | 251 s | 1 file, +386 |
| 17 | git22 | 05:44:18 | `18ed46c` 06:11:55Z | 06:16:07Z | 252 s | 1 file, +184 |

All times 2026-12-13 UTC. Cohort statistics (computed this run,
stdlib `datetime` on the labelled inputs above):

- Order: git order = hub order at all 17 positions (136/136 pairs
  concordant). Spans: git 41 s, hub 90 s. Endpoint identity holds
  exactly: 203-252 = -49 = 41-90.
- Lag series by position: 203, 206, 209, **239**, 244, **245
  (subject)**, 247, 247, 247, 249, 249, 248, 248, 249, 250, 251,
  252 s. Three near-even steps (~203-209 s), a 30 s jump at
  position 4, then a plateau at 239-252 s. The squashes span 41 s
  first-to-last (~2.6 s apart) while the hub flips spread
  over 90 s (~5.6 s apart): the relay, not the squash order,
  sets the hub clock's spacing.
- Filing: the 16 fill22c seats were filed inside 34 s
  (05:44:05Z-05:44:39Z, D) — batch filing is real on the filing
  side this wave. git21 (fill1l) filed 05:26:30Z, 1079 s before the
  cluster's first filing, and still landed 12th.

## Findings

- **F1 (landing verified, M).** One squash (`44ecf3b`), one file
  +466/-0, parent `9dd54a9` (git33, position 5), blob `42631d71`
  identical at squash and HEAD, ancestor of HEAD. Position 6 of 17
  in both clocks; git order = hub order over all 17.
- **F2 (READY second unstated; builder identity lost again).**
  Filed (D) -> squash (M) -> LANDED (B) is pinned. This brief
  states no SEEN or READY second for git30 — unlike wave263's
  brief, which stated an impossible one, this brief states none.
  Unpinned: claim/pulse/mirror second, SEEN second and text, true
  READY second (bounded in Legs), hub note texts, and the builder
  tip (in-blob evidence sha `2574ac4` unresolvable, no branch ref —
  rows 5/9). Third consecutive git30 wave with the builder tip gone.
- **F3 (READY->LANDED is a bound; no point value exists yet).**
  Honest statement: READY in (05:50:22Z, 06:11:27Z], so
  READY->LANDED in (245 s, 1510 s], with 245 s of it the measured
  squash->LANDED lag. The cohort's only point value is git21's
  1091 s (843 s + 248 s) — inside this row's bound, but one seat's
  value is not this seat's. Any ranking consuming a point
  READY->LANDED for git30 this wave would be inventing the READY
  second.
- **F4 (first-try, bounded negative).** One squash, one file, no
  FIX leg named for this seat, no FIX-subject commit naming the
  row id, in-blob suite green (`5093 passed`, row 12). Caveat as
  wave263: with the builder tip gone, a commit-less FIX would be
  git-invisible, so first-try rests on the brief negative plus
  the green in-blob suite, not on commit count alone.
- **F5 (order-perfect sweep; lag interior changed again).** Git
  span 41 s vs hub span 90 s with identical order (17/17, endpoint
  identity -49 = -49). Wave263 lag shape was a 13-position plateau
  then a fall; wave266b is three low steps, a 30 s jump at
  position 4, then a plateau. Monotonicity and interior shape are
  not sweep properties; the published series is the only honest form.
- **F6 (refill cadence persists).** Subject flip 06:15:32Z; probes
  OPEN=0 at +87 s and +246 s; this refill row filed
  2026-12-13T06:22:36Z, **424 s after the flip** (178 s after
  probe 2). This seat's refill leg now reads 440 s (wave251),
  483 s (wave256), 483 s (wave259b), 429 s (wave263), 424 s
  (wave266b): filing from the LANDED event remains unadopted in
  effect, even though the *filing* of a refill batch is now
  batch-shaped (16 seats in 34 s, cohort above).

## Ranked conclusion (first = do first)

Prior winners re-checked at this freeze (M/B): wave263 rule 1
(export READY seconds per row in code, validate the window) —
**still unadopted in code**: `notes_of` still drops `at`
(`burst/supervisor.py:102-106`, read this run) and `RowResult`
still carries no timestamp
(`superleader/landing_process.py:347-360`, read this run); this
brief at least states no impossible second, so the failure mode
moved from fabrication (wave263) to absence (wave266b) — honest,
but still no point latency for 16 of 17 seats; wave263 rule 2
(file from the LANDED flip) — **still unadopted**: refill filed
424 s after the flip, 178 s after a probe pair that already knew
(F6); rule 3 (order by READY, publish spans + lag series) —
**order confirmed, READY-order untestable here**: git=hub order
17/17 (F5), but with one stated READY second (git21) no FIFO
claim survives; rule 4 (split at READY, bound invalid legs) —
**confirmed and extended**: a missing READY must bound, not pool
(F3); rule 5 (verify the squash, distrust branch tips) — **done
and regressed again** (F1/F2): evidence sha `2574ac4` unresolvable
a third wave on.

1. **Export each row's READY second from its own hub note in code,
   and validate filed < READY < squash < LANDED before any latency
   is quoted; a missing or invalid second bounds the leg, never
   computes it.** Wave263's brief recycled a predecessor's column;
   wave266b's brief states no READY second for 16 of 17 seats
   (F2/F3). Keep `at` in `notes_of`
   (`burst/supervisor.py:102-106`), carry ready/landed stamps on
   `RowResult` (`superleader/landing_process.py:347-360`) keyed by
   row id, and add a test asserting the window per row (red first,
   then green). Until then every READY->LANDED ranking from a
   brief must pass the validity window or be published as a bound.
2. **File each zeroed seat's next row from the LANDED flip event,
   not the probe pair.** Seat's leg: 424 s this wave (440/483/483/
   429 s before) behind probes that already read OPEN=0 at
   +87 s/+246 s (F6). The supervisor already posts the LANDED note
   on that event; keying the refill to it recovers the measured
   minutes at zero new tool and zero new data (H01 on the refill
   leg). Batch-shape the filing (this wave's 16-in-34 s cluster
   proves the batch side works) but trigger it on the flip.
3. **Publish both spans and the full lag series for every sweep;
   never assume the last wave's interior shape recurs.** Git 41 s
   vs hub 90 s, endpoint identity -49 = -49, series 203...209,
   jump to 239, plateau to 252 s (F5). Order claims may use both
   clocks; latency claims must name which clock they read.
4. **Split every wait ranking at READY, and bound — never pool —
   legs whose READY second is missing.** Filed->LANDED 1861 s
   pools 351 s+ of pre-READY work with the landing leg;
   READY->LANDED (245 s, 1510 s] is the honest form for this row
   (F3). Report filed->READY and READY->LANDED separately
   (taxonomy in `tests/test_fill23_claim_to_land_1210.py:147`).
5. **Verify the landed squash before any chain cell is written,
   and treat the squash — not the builder branch — as the durable
   record.** Done here for `44ecf3b` (F1); the in-blob evidence
   sha `2574ac4` is again unresolvable (F2), a third consecutive
   wave for this seat. Audit against the squash at freeze time;
   never quote a branch tip as permanently resolvable.

**Winner: rule 1, executed first** — per-row READY export with the
validity window. It is the only lesson whose absence blocks the
measurement itself: wave263 fabricated READY latencies, wave266b
cannot state them at all for 16 of 17 seats, and the code causes
(`notes_of` dropping `at`, timestamp-less `RowResult`) are
unchanged at this freeze. Rule 2 returns measured minutes on the
next wave; rules 3-5 keep the reading honest once the seconds
can be trusted.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | This row's fill17 brief `t_2612130622360690cd` (git30 allocation: subject `t_26121305443165b1e8` done 2026-12-13T06:15:32Z; 17-seat allocation with done seconds; git21 chain BURST-404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha `ed529710291c`; probes 06:16:59Z/06:19:38Z OPEN=0; scoped landed >=1306, cycle266; restore target open >=50) | 2026-12-13 | brief-stated (within 60d) |
| S2 | Git replay this run at HEAD `7b204c9` (committer 2026-12-13T06:31:29Z), audit freeze 2026-12-13T06:35:12Z: identity of `44ecf3b`, blob equality `42631d71`, parent `9dd54a9`, 17-commit cohort table, one squash per relayed row id (17/17), row-id decodes 17/17, `2574ac4` and `ed529710291c` unresolvable (exit 128), UTC arithmetic | 2026-12-13 | measured (within 60d) |
| S3 | Subject's landed file `studies/git30-wave263-landing-1212.md` (squash `44ecf3b`, committer 2026-12-13T06:11:27Z, +466/-0): STUDY note (lines 66-131), red CHECK freeze 05:50:22Z (lines 54-55), READY section with branch/evidence sha/suite (lines 443-466), refill series F6 (lines 299-304) | 2026-12-13 | tool (within 60d) |
| S4 | This seat's prior cuts `studies/git30-wave259b-landing-1212.md`, `studies/git30-wave256-landing-1212.md`, `studies/git30-wave251-landing-1212.md` (as cited inside S3): tier/leg house forms and the refill-cadence series re-checked in F6 | 2026-12-13 | tool (within 60d) |
| S5 | Sister payloads landed in the same wave266b sweep (M, this run): the 16 other relayed payloads in the cohort table with squash shas/stamps (git42 `ab27b9c` through git22 `18ed46c`) | 2026-12-13 | tool (within 60d) |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147` (read at HEAD this run): row-id first-12-digits YYMMDDHHMMSS UTC filing-decode method (validated 2026-12-10) and claim->READY->commit->LANDED leg taxonomy | 2026-12-12 | method (within 2y) |
| S7 | `burst/supervisor.py:102-106` (read at HEAD this run): `notes_of` drops note `at`, so hub note seconds are tier B via the brief | 2026-12-13 | tool (within 60d) |
| S8 | `superleader/landing_process.py:347-360` (read at HEAD this run): `RowResult` carries row/branch/sha fields but no timestamp, which rule 1 extends | 2026-12-13 | tool (within 60d) |
| S9 | `tools/study_freshness_check.py:1-8` (read at HEAD this run): 60-day tool / 2-year method freshness rule used for the age classes above | 2026-12-13 | tool (within 60d) |
| S10 | This worktree's pre-existing unstaged `opencode.json` harness edit (observed at claim time): never staged by this row | 2026-12-13 | tool (within 60d) |

Ten dated sources; tool sources S1-S5, S7-S10 are within 60 days of
2026-12-13, method source S6 within 2 years. Hub note seconds
(LANDED, probes, and git21's chain) are tier B (S1); this seat's
READY second exists in no stated source and is used in no latency
arithmetic — the READY->LANDED bound rests on the red CHECK
(B-text, S3), the squash (M, S2) and the flip (B, S1) only. Nothing
hub-side was re-measured in this clone and no number rests on an
invented timestamp.

## Risks

- Every hub second is brief tier B. If a hub export names a READY
  second for `t_26121305443165b1e8`, F3's bound becomes a point
  value and must be re-issued, not patched — the bound logic
  (filed, red CHECK, squash, done) is unaffected.
- The decode method (S6) is validated 2026-12-10 against earlier
  rows; if row-id semantics changed for cycle266 rows, the
  filing-cluster and refill figures would need re-issue. The
  subject's decode is corroborated: filed 05:44:31Z precedes its
  own in-blob red CHECK (05:50:22Z, S3) by exactly the 351 s the
  wave263 study recorded.
- FIFO by READY is untestable this wave (one stated READY second,
  git21). No FIFO claim is made anywhere above; git21 landing 12th
  despite the earliest stated READY is reported as a fact (M/B),
  not as a FIFO verdict.
- The lag endpoint identity is arithmetic under order-preserving
  clocks; interior shapes are measured per wave (F5) and must not
  be extrapolated.
- Builder-tip evidence is unresolvable at this freeze (F2):
  first-try (F4) rests on the brief negative and in-blob suite
  line alone.
- Other-open-row states (scoped landed >=1306) are brief tier B;
  the git-visible sweep is the only later work this audit read.

## FILES

studies/git30-wave266b-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-wave266b-landing-1212.md`
  — red first (exit 2, no file, measured 2026-12-13T06:35:12Z), green
  count carried on the READY note below (floor >= 5); re-measured
  after every restatement of that note.
- Freshness: `python3 tools/study_freshness_check.py studies/git30-wave266b-landing-1212.md`
  — exit 0, summary carried on the READY note.
- Full suite: `python3 -m pytest -q` — last line carried on the
  READY note. This row adds no code; measured on the committed
  state by the checker sub-agent.
- `git status --porcelain` — before commit shows only this studies
  file added plus the pre-existing unstaged harness `opencode.json`
  edit, never staged by this row; every commit touches this one
  studies file only (`git show --stat`, per commit).

## READY

READY: branch `burst/t_2612130622360690cd`; evidence commit:
`4f2bf9231297a6e3f9dcd49b51e71fb05b0964d6` (first commit adding this
file; the final commit re-states this READY line only). One new
file: `studies/git30-wave266b-landing-1212.md`.

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git30-wave266b-landing-1212.md` = 38 (exit 0, floor >= 5);
  freshness `python3 tools/study_freshness_check.py
  studies/git30-wave266b-landing-1212.md` = exit 0, `dated=16
  oldest=2026-12-10 reference=2026-12-13`; full suite
  `python3 -m pytest -q` last line: `5093 passed, 4 skipped, 312
  xfailed in 122.35s (0:02:02)` (exit 0, checker sub-agent run on
  the committed state at evidence commit `4f2bf92`).
  `git status --porcelain` before commit showed only this studies
  file added plus the pre-existing unstaged harness `opencode.json`
  edit, never staged by this row; every commit this row made
  touches this one studies file only.
