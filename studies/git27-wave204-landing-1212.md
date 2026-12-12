# Wave-204 landing 16:43:02Z–16:59:10Z: git27's round-37 plan flips 2nd of 21 at a 183 s commit→LANDED point, for a rule that was already live — the plan→feed→build chain changed only a STUDY note

Slug: `studies/git27-wave204-landing-1212.md` · Study date: 2026-12-12 · Seat: git27
This row: `t_261212170050cd2663` (SL-GOAL fill10 / cycle-204 replacement, filed
2026-12-12T17:00:50Z by row-id decode).
Subject row: `t_26121215153550ad7f` (SL-PLAN round 37, areas C D; hub LANDED
2026-12-12T16:43:05Z per brief; landed squash `1fabdee3995f`).

FILES: `studies/git27-wave204-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed: wave-1 hub
window 2026-12-12T16:43:02Z–16:43:25Z and wave-2 hub window
2026-12-12T16:58:30Z–16:59:10Z (tier B, brief); the two allocated wave-2 flips
inside that window are git32 at 16:58:37Z and git43 at 16:59:04Z (tier B,
brief); leader probe 2026-12-12T16:57:51Z OPEN=0 for each of the ten allocated
seats (tier B, brief); git-measured commit bursts 2026-12-12T16:39:56Z–
16:40:43Z (9 commits) and 16:55:00Z–16:56:19Z (12 commits), converted from
`-05:00` (tier M, read in this clone); repo freeze in this worktree HEAD
`3f18a1a21f2ff3d91b7b7a5dcad291b741d66a0d` (committer
2026-12-12T18:06:03Z, equal to local `main` and `origin/main`); wall-clock
freeze of this study 2026-12-12T18:24:14Z UTC (`date -u`, measured this
session). The board is not in this clone (`.gitignore:8` excludes
`.superleader/`), so no board clock is recomputed here and no hub-side second
is invented.

The label "wave-204" is brief-supplied (cycle-204 replacements); none of the 21
commit subjects carries the word "wave" (tier M, verified across the group
below), so it names the brief's cycle, never a commit field.

Stand-down (Done-when 0), measured 2026-12-12 in this clone before writing:
`test -e studies/git27-wave204-landing-1212.md` -> absent; `ls studies/ |
grep -c wave204` -> 0; `git log --all -- studies/git27-wave204-landing-1212.md`
-> 0 lines. No sibling row landed this slug first, so nothing is stood down.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit: model/MCP/subagent config, no
secret literal, `git diff --stat` = 1 insertion / 1 deletion). It is not this
row's work, stays unstaged, and is never committed by this row; the commit adds
this study file by explicit path, never `git add -A` (in-tree precedent
`studies/git27-wave175-landing-1212.md`, 2026-12-12).

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git27's row that flipped in the 2026-12-12T16:43:02Z–
  16:59:10Z wave-204 landing pair — `t_26121215153550ad7f` (SL-PLAN round 37,
  areas C D; hub done 16:43:05Z, squash `1fabdee`) — on labelled clocks: its
  note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at),
  READY→LANDED latency as far as evidence bounds it, first-try vs FIX rounds,
  the two-wave batch (21 commits, 10 allocated seats zeroed), then >=5 dated
  sources and a ranked fleet lesson (first = do first). Deliverable: this one
  studies file only.
- **BEST:** extend the same-seat landed precedent instead of rebuilding the
  method: `studies/git27-wave175-landing-1212.md` (2026-12-12; commit→LANDED
  point vs READY→LANDED bound, blob-at-HEAD identity, tier-per-cell evidence
  table) and the wave-191 cohort audit `studies/git1-wave191-landing-1212.md`
  (2026-12-12; row-id pairing, squash equivalence by blob, bound-only
  READY→LANDED). The gap only this file fills: (a) the subject is a PLANNER
  row, not a study row — its landed artifact is a brief doc that the feeder
  deletes, so the landed content is absent at HEAD while the commit is intact;
  (b) the plan's DONE WHEN was already satisfied at plan time by live rule 17,
  and the downstream build (`e86303c`, row `t_261212164545bc773b`) changed only
  the STUDY note — 6 insertions / 6 deletions, rule text untouched; (c) the same
  brief doc slug was re-added **13 times** from round 24 to round 37 over
  80701 s, each add followed by a feeder delete, while rule 17 itself carries
  19 mainline commits over 2 d 03 h 39 m 04 s. No prior file in this seat's
  family measures a plan→feed→build chain or a re-plan loop.
- **DATA:** measured 2026-12-12 in this clone at HEAD `3f18a1a` and wall
  freeze 18:24:14Z. Subject `1fabdee`: parent `df2eadb` (git40, first wave-1
  flip), committer 2026-12-12T16:40:02Z, 1 file +40
  (`docs/next_rows/C-restart-midturn-wait-for-open-turn.md`), blob
  `2b405d1a0703`. That blob is reachable only through the commit: feeder commit
  `762c766` deleted the path at 16:45:45Z (−40), so the path is absent from the
  HEAD tree. Rule 17 at `1fabdee:skills/superleader/references/loop.md:55-57`
  is byte-identical to rule 17 at HEAD (diff of the three lines -> empty;
  `loop.md` blob `7d8d7d3` at `1fabdee` and `8cce8dc`, `4ccb873` at HEAD after
  the note-only commit `e86303c`). Batch: mainline segment `df2eadb^..447b106`
  = 22 commits — 21 git rows (18 SL-GOAL studies + 3 SL-PLAN round-37 rows:
  areas C D = this subject, I = `f494128`, A B = `316dfb1`) plus the one
  intervening feeder commit `762c766`. Brief-relayed (tier B): the two hub
  windows, the ten done seconds, the 16:57:51Z probe, the context rows, scoped
  landed >=882. Board notes are not in the clone (`.gitignore:8`); `notes_of`
  drops `at` (`burst/supervisor.py:102-105`), so claim/SEEN/READY seconds are
  NIC.
- **PLAN:** (1) stand-down check and the brief CHECK red first; (2) evidence
  table with a provenance tier per cell; (3) replay the subject commit, its
  parent/child, its blob, and its feeder deletion in git; (4) chain arithmetic
  on disjoint clocks, READY→LANDED reported only as a bound; (5) the 10-seat
  wave table and the 21-commit composition; (6) trace the plan→feed→build chain
  from `1fabdee` to `e86303c` and prove the rule text did not change; (7)
  measure the re-plan loop (13 adds) and the rule-17 landing count (19
  commits); (8) ranked conclusion, winner first; (9) have the checker
  sub-agent run the brief CHECK, the freshness tool and the full suite, and
  record its output below.
- **DONE-10/10:** evidence table carrying this subject row id, a tier per
  timestamp, and its LANDED sha; commit→LANDED point plus a READY→LANDED bound;
  first-try verdict stated as a bounded negative; the 10-seat wave table and
  the 21-commit composition; the plan→feed→build chain with rule-text equality
  proven; the re-plan loop measured; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion with the winner first; `git status`
  shows only this one studies file added by this row (the pre-existing
  `opencode.json` harness edit excluded); full `python3 -m pytest -q` green
  with its pass count on the RESULT line.

## Question

Seat git27's round-37 planner row `t_26121215153550ad7f` flipped done at
2026-12-12T16:43:05Z (squash `1fabdee`, committer 16:40:02Z), 2nd of the 8
allocated wave-1 flips and 2nd of the 21 commits the brief groups across its
two waves, leaving the seat at OPEN=0 by the 16:57:51Z probe. This audit asks:
which chain legs are repo-provable for that row, how long was its
READY→LANDED leg (and if it is only a bound, what are its endpoints and why),
was it first-try, what did the landed diff actually change, what happened to
the landed file, and what is the one fleet rule this wave supports first?

The stamps force: the commit names the row in its subject and is an ancestor of
HEAD, so pairing is git-provable (F1); no READY second and no builder object
survives for the row, so READY→LANDED is a bound — 183 s ≤ x ≤ 5250 s — never a
point value (F2); the relayed done second does make commit→LANDED a point value,
183 s, and across the ten allocated rows the band is 162–198 s (mean 179 s)
(F3); the row is first-try-in-evidence — one mainline commit names it, no FIX
appears in the brief (F4); the landed doc was removed 343 s after its commit
and 160 s after its flip by a feeder commit, by design
(`docs/next_rows/README.md`), so the landed content is absent at HEAD and
decidable only from the commit (F5); and the plan asked for a rule whose exact
behavior was already live at plan time — rule 17 is byte-identical at
`1fabdee` and HEAD — so the downstream build changed only the STUDY note
(F6). The ranked lesson follows F6: check a plan's DONE WHEN against HEAD
before filing it.

## Prior work read first (cite, do not duplicate)

1. Same-seat precedent — `studies/git27-wave175-landing-1212.md:1-15,120-200`
   (2026-12-12): the tier discipline M/B/D/NIC, the commit→LANDED point vs
   READY→LANDED bound, and the blob-at-HEAD identity check are reused here
   unchanged.
2. Cohort precedent — `studies/git1-wave191-landing-1212.md:1-30,70-110`
   (2026-12-12): row-id pairing to commits, `done_at` seconds as B, and squash
   equivalence by tree/blob rather than by sha.
3. The already-landed taxonomy — `tests/test_reference_conflicts_1210.py:190-192`
   (P4, 2026-12-10): "Already-landed => empty-diff FIX => pin pivot"; a row
   planned for a rule that already landed is expected to pivot to a pin test.
   This file measures how many planning rounds re-file that same situation.
4. Feeder semantics — `docs/next_rows/README.md:1-6` (2026-12-12): the planner
   writes one brief per row; the lead's feeder "reads them after the planner's
   branch lands, files each passing brief as a board row, and removes the
   file." So the deletion of the subject doc is the documented contract, not a
   lost landing.
5. Note grammar and landing gate (code, re-read 2026-12-12) —
   `superleader/ready_note.py:48-65,108-122` (READY = branch + sha12; SEEN/FIX/
   LANDED kinds); `superleader/land_gate.py:110-150` (`decide`: the newest
   READY decides; a FIX after it holds; the READY sha must prefix-match the
   branch head); `burst/supervisor.py:90-94,102-105` (`note` posts `by` +
   `note` only; `notes_of` maps events to `{'by','note'}` and drops `at`).
6. Pin test for the rule the plan targets — `tests/test_exam_restart_midturn_loop.py:30-64`
   (2026-12-12): 5 tests pin the marker, the rule, the no-exam wording, the
   single checklist line and the sequential numbering of rule 17.
7. Freshness rule — `tools/study_freshness_check.py:4-8,73-96,124-155`
   (re-read 2026-12-12): tool/model/API sources stale after 60 d, method
   sources after 2 calendar years, judged from the file's stated study date;
   only dates under a `Sources` section are tallied when one exists.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-
stated 2026-12-12, not re-measurable in clone; **D** = arithmetic on labelled
clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git27-wave204-landing-1212.md`; row `t_261212170050cd2663` | Absent at HEAD `3f18a1a` before writing (measured 2026-12-12): `git log --all -- studies/git27-wave204-landing-1212.md` -> 0 commits; `ls studies/ \| grep -c wave204` -> 0; brief CHECK exits 2 on the missing file — no stand-down for this slug, this file proceeds | M |
| E1 | Subject row `t_26121215153550ad7f`; row-id stamp | Filed 2026-12-12T15:15:35Z (digits `261212151535` as YYMMDDHHMMSS UTC; convention at `tests/test_fill23_claim_to_land_1210.py`) | D |
| E2 | Subject commit `1fabdee3995fef11b1bef655b456374f73d2616e`, committer 2026-12-12T11:40:02-05:00 = 2026-12-12T16:40:02Z; parent `df2eadb` (git40, first wave-1 flip); child `5f65f5e` (git25, third wave-1 flip); 1 file +40 (`docs/next_rows/C-restart-midturn-wait-for-open-turn.md`); subject names seat git27 + subject row id (`git show` this run) | Git-clock landing of the subject work: exactly one allocated planning doc | M |
| E3 | Blob `2b405d1a07033b7c51d4a2ce06b76d52ff767e1c` at E2; feeder commit `762c766` deletes the path at 16:45:45Z (−40) | The landed content is **absent at HEAD** by design: reachable only through `git show 1fabdee:<path>`; a HEAD-path existence check would falsely call the landing missing | M |
| E4 | Claim/SEEN and READY notes for `t_26121215153550ad7f` (at/by/sha seconds) | The required form exists in code (`ready_note.py:48-65`; `land_gate.py:110-150`; `supervisor.py:90-94`), but per-row seconds are not in this clone: `.superleader/` is gitignored (`.gitignore:8`) and `notes_of` drops `at` (`burst/supervisor.py:102-105`). The landed doc carries no READY/SEEN/claim line (`git show 1fabdee:<path> \| grep -ni 'ready\|seen\|claim'` -> none). What survives: the commit subject + the brief's done second | NIC (seconds); M (text) |
| E5 | Hub LANDED (done) 2026-12-12T16:43:05Z for `t_26121215153550ad7f` | Hub LANDED clock as allocated in this fill10 brief; stays B, never upgraded | B |
| E6 | Wave-1 hub window 2026-12-12T16:43:02Z–16:43:25Z, 8 allocated flips (git40 first 16:43:02Z, git46 last 16:43:25Z); wave-2 window 16:58:30Z–16:59:10Z, allocated git32 16:58:37Z and git43 16:59:04Z | Brief-supplied wave frame; E5 sits 3 s after the wave-1 start and 20 s before its end | B + D |
| E7 | Leader probe 2026-12-12T16:57:51Z: OPEN=0 for each of the ten named seats | Probe is 39 s **before** the wave-2 window opens; OPEN counts unclaimed rows, so a claimed in-flight row for git32/git43 is consistent with OPEN=0 and later flips — the probe cannot be credited with causing the wave-2 flips | B + D |
| E8 | FIX rounds for the subject row | No FIX for `t_26121215153550ad7f` in the brief or the clone; exactly one mainline commit names the row. Hub FIX history itself is NIC, so this is a tier-B/M negative, not a per-row PASS | B (negative) |
| E9 | Rule 17 at `1fabdee:skills/superleader/references/loop.md:55-57` vs HEAD `3f18a1a` | Byte-identical (diff of the three lines -> empty); rule 17 already commands exactly what the plan's INTENT asks: check the live turn state, wait while open, restart only after it closes, never cut a working turn. `loop.md` blob `7d8d7d3` at `1fabdee`/`8cce8dc`, `4ccb873` at HEAD | M |
| E10 | Downstream build `e86303c`, row `t_261212164545bc773b`, committer 2026-12-12T17:11:04Z | The one mainline commit on `loop.md` between `1fabdee` and HEAD; 6 insertions / 6 deletions, all inside the STUDY-note comment; rule 17 unchanged. Row id decodes to 16:45:45Z, the exact second of feeder commit `762c766` — the filed-row linkage is D (decode), the build's diff is M | D + M |
| E11 | The brief doc slug `docs/next_rows/C-restart-midturn-wait-for-open-turn.md` | Added 13 times on mainline: round 24 `a98206c` 2026-12-11T18:15:01Z through round 37 `1fabdee` 2026-12-12T16:40:02Z (span 80701 s = 22 h 25 m 01 s), and deleted 13 times by feeder commits (first `e0984df` 2026-12-11T18:52:47Z, last `762c766` 2026-12-12T16:45:45Z) | M |
| E12 | The RESTART-MIDTURN rule case in `loop.md` | 19 mainline commits touch the file for this case, 2026-12-10T13:32:00Z (`cd1fff7`) through 2026-12-12T17:11:04Z (`e86303c`), span 2 d 03 h 39 m 04 s: 18 rule-landing commits (17 SL-C + 1 SL-D) plus 1 planner-brief commit (`4f1f04e`) | M |
| E13 | Brief context rows at freeze | READY rows still could land any cycle; BURST rows mirror-404 claimed-stuck; HELP7-released 7 todo unclaimed (pickup pending ~3 h); scoped landed >=882 (cycle 204). Cited as context only, never touched; their hub state is NIC | B |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed→LANDED |
|---|---|---|
| Filed (E1 row-id stamp) -> git commit (E2) | 5067 s (1 h 24 m 27 s) | 96.51 % |
| Git commit (E2) -> hub LANDED note (E5) | 183 s | 3.49 % |
| Filed -> LANDED note (total) | 5250 s (1 h 27 m 30 s) | 100 % |

READY→LANDED latency, honestly graded: the READY second is NIC (E4), so no
point READY→LANDED duration is computable in this clone — the root cause is
measured in code, not guessed: `notes_of` drops `at`
(`burst/supervisor.py:102-105`) and the board file is gitignored
(`.gitignore:8`). The only verifiable latency leg is commit→LANDED: 183 s
(D on M+B). Bounds: a READY must name the branch head and precede the commit
(`land_gate.py:139-150`), so READY→LANDED ≥ commit→LANDED = 183 s; a READY
cannot precede filing, so READY→LANDED ≤ filed→LANDED = 5250 s. The honest
statement is **183 s ≤ READY→LANDED ≤ 5250 s**. Any sentence quoting a point
READY→LANDED number for this row would invent a hub second; this study does
not write one.

**Landed-artifact lifetime (D on M):** the doc survived on mainline 343 s
after its commit (16:40:02Z -> 16:45:45Z) and 160 s after its hub flip
(16:43:05Z -> 16:45:45Z). This is the feeder contract
(`docs/next_rows/README.md`), not a failed landing — but it means the artifact
a later audit can see at HEAD is the *commit*, never the path.

## Wave position — the ten allocated rows, replayed from git this run

Hub done seconds tier B (this row's brief, 2026-12-12); git committer stamps
tier M (`git log` this run, converted from `-05:00`); row kind read from each
commit subject (M); lags and gaps tier D.

| Pos | Seat | Row (commit subject) | Git commit (M, UTC) | Hub LANDED (B) | commit→LANDED (s, D) | Gap from prev (s, D) |
|---|---|---|---|---|---|---|
| 1 | git40 | SL-GOAL study wave191 | 2026-12-12T16:39:56Z `df2eadb` | 2026-12-12T16:43:02Z | 186 | — |
| 2 | **git27 (subject)** | **SL-PLAN round 37 (areas C D)** | **2026-12-12T16:40:02Z `1fabdee`** | **2026-12-12T16:43:05Z** | **183** | **3** |
| 3 | git25 | SL-GOAL study wave186 | 2026-12-12T16:40:07Z `5f65f5e` | 2026-12-12T16:43:10Z | 183 | 5 |
| 4 | git45 | SL-GOAL study wave175 | 2026-12-12T16:40:11Z `5fd686b` | 2026-12-12T16:43:13Z | 182 | 3 |
| 5 | git36 | SL-GOAL study wave191 | 2026-12-12T16:40:23Z `107fea8` | 2026-12-12T16:43:18Z | 175 | 5 |
| 6 | git49 | SL-GOAL study wave175 | 2026-12-12T16:40:27Z `3d8805f` | 2026-12-12T16:43:21Z | 174 | 3 |
| 7 | git48 | SL-GOAL study wave191 | 2026-12-12T16:40:31Z `dd7d5ec` | 2026-12-12T16:43:23Z | 172 | 2 |
| 8 | git46 | SL-GOAL study wave192 | 2026-12-12T16:40:43Z `d33d7e1` | 2026-12-12T16:43:25Z | 162 | 2 |
| 9 | git32 | SL-GOAL study wave186 | 2026-12-12T16:55:19Z `cee463e` | 2026-12-12T16:58:37Z | 198 | 912 |
| 10 | git43 | SL-GOAL study wave186 | 2026-12-12T16:56:09Z `276d5b2` | 2026-12-12T16:59:04Z | 175 | 27 |

Computed 2026-12-12 (D on B hub seconds, M git stamps): the ten allocated
commit→LANDED lags run 162–198 s, median 178.5 s, mean 179.0 s. Wave 1's eight
lags fall (non-increasingly) from the first flip 186 s to the last 162 s
(186, 183, 183, 182, 175, 174, 172, 162; mean 177.1 s). That is arithmetic on
two clocks: the eight wave-1 commits span 47 s (16:39:56Z–16:40:43Z) while
their eight flips span 23 s (16:43:02Z–16:43:25Z), so the drain compresses the
commit burst and each later commit waits less. Wave 2 repeats the shape at a
larger scale (12 commits over 79 s, 16:55:00Z–16:56:19Z; the brief places the
wave-2 flips inside its 40 s window). The 912 s gap between the last wave-1 flip (16:43:25Z)
and the first allocated wave-2 flip (16:58:37Z) is the inter-wave pause, not a
seat wait.

**Order preservation.** Sorting the ten allocated rows by git committer stamp
gives exactly the hub LANDED order: 10 of 10 matched by row id in the commit
subjects, 0 inversions (measured this run). The subject is 2nd of 10 in both
orders and 2nd of the 21 commits in the brief's two-wave group.

## The 21-commit composition and the plan→feed→build chain

The brief groups 21 git rows into two hub waves. Replayed from mainline
(measured this run):

- **Wave-1 commits (9):** 16:39:56Z–16:40:43Z `df2eadb`, `1fabdee`, `5f65f5e`,
  `5fd686b`, `f6e0620`, `107fea8`, `3d8805f`, `dd7d5ec`, `d33d7e1` — 8 SL-GOAL
  studies + 1 SL-PLAN (this subject).
- **Wave-2 commits (12):** 16:55:00Z–16:56:19Z `625406c`, `c819423`, `cee463e`,
  `6eefd2d`, `a243bd9`, `bc0c48d`, `45bd242`, `f494128`, `00bf1f2`, `276d5b2`,
  `316dfb1`, `447b106` — 10 SL-GOAL studies + 2 SL-PLAN round-37 rows
  (areas I, `f494128`; areas A B, `316dfb1`).
- **Composition:** 18 SL-GOAL study rows + 3 SL-PLAN round-37 rows = 21.
- **Segment completeness:** `git rev-list --count df2eadb^..447b106` = 22. The
  22nd commit is `762c766` (feeder, 16:45:45Z) between the two waves; no other
  commit intrudes. `447b106` is an ancestor of HEAD, so the whole group is in
  this clone.
- **All three round-37 plan docs were removed by the feeder** at HEAD:
  `1fabdee`'s C doc by `762c766` (16:45:45Z); `f494128`'s two I docs and
  `316dfb1`'s A doc by `1fd5ca5` (17:00:48Z).

**The subject's plan→feed→build chain (D + M):**

1. `1fabdee` (row `t_26121215153550ad7f`) adds the C-restart-midturn brief doc
   at **16:40:02Z**. Its INTENT asks to reword rule 17 so a lead checks the
   live turn, waits while it is open, restarts only after it closes, and never
   cuts a working turn.
2. The hub flips the planner row done at **16:43:05Z** (E5).
3. Feeder `762c766` at **16:45:45Z** deletes the doc (E3) and files a builder
   row whose id decodes to that same second, `t_261212164545bc773b` (D; the
   feeder commit does not print the id).
4. `e86303c` at **17:11:04Z**, naming row `t_261212164545bc773b` and the same
   case, lands with 6 insertions / 6 deletions — **all inside the STUDY-note
   comment**; rule 17 is unchanged (E10, E9). So the plan's downstream yield at
   my freeze is 0 rule-content change for one planner row + one feeder action
   + one builder row.

**Why that was predictable at plan time:** rule 17 at `1fabdee` already
contains every clause in the doc's INTENT (E9), and the pin test
`tests/test_exam_restart_midturn_loop.py:30-64` is already green on it. The
plan asked for a state the tree already had. This is the P4 already-landed
situation (`tests/test_reference_conflicts_1210.py:190-192`) recurring a cycle
later; the difference here is that the same slug is re-filed instead of
pivoting once to a pin test.

**The re-plan loop measured (E11/E12):** the doc slug was re-added 13 rounds
in a row (rounds 24, 26–37) over 80701 s, and deleted 13 times by the feeder;
the underlying rule case carries 19 mainline `loop.md` commits over
2 d 03 h 39 m 04 s. The rule text has been stable since `ace45ac` (2026-12-12
07:10:04-05:00); every later restart-case commit either kept it verbatim or
changed only a STUDY note (as `e86303c` did). So the planner is not converging
on new rule content; it is re-planning a solved case.

## Freeze re-check at my freeze (2026-12-12T18:24:14Z, HEAD-bound)

HEAD is `3f18a1a` (committer 2026-12-12T18:06:03Z), equal to `main` and
`origin/main` in this clone, so the bound is tighter than in the same-seat
wave-175 study (there the local `main` lagged HEAD). Measured this run
(`git log main`):

| Observation after the 21-commit group | Measured | Gap |
|---|---|---|
| Feeder removes the three round-37 plan docs | `1fd5ca5` 2026-12-12T17:00:48Z | +4 m 29 s after the last wave-2 commit `447b106` (16:56:19Z) |
| Downstream C-restart-midturn build (note-only) | `e86303c` 2026-12-12T17:11:04Z (row `t_261212164545bc773b`) | +10 m 16 s after the feeder action |
| Later feeder commits | `49e4c6c` 2026-12-12T17:30:41Z; `21c8b6c` 2026-12-12T17:45:33Z | +30 m 41 s / +45 m 33 s after `1fd5ca5` |
| Supervisor workflow commits | `d5cdeba` 2026-12-12T18:03:39Z; `3f18a1a` 2026-12-12T18:06:03Z (HEAD) | last measured commits before my freeze |
| Commits after `447b106` to HEAD | 36 commits (`git rev-list --count 447b106..main`) | the wave was not the end of the drain |

These are mainline observations inside the clone's bound. The brief's hub-only
context rows (READY pending, BURST mirror-404, HELP7 7 todo, scoped landed
>=882) remain NIC here; a landing visible in mainline is consistent with a
READY verdict but is not per-row proof of it.

## Findings

1. **The chain is commit-dominated, on two clocks that keep their names.**
   Filed→commit is 5067 s (96.51 %, D) against commit→LANDED 183 s (3.49 %, D):
   the subject's build turn plus queue, not the landing, is the latency. The
   filing second is a row-id decode (tier D), and filing time is not claim
   time, so the 5067 s leg is a bound on work-plus-queue, never a work-time
   measurement.
2. **READY→LANDED has no point value in this clone; the 183 s proxy must carry
   its label.** The READY second is NIC (E4) for a structural reason:
   `notes_of` drops `at` (`burst/supervisor.py:102-105`) and `.superleader/` is
   gitignored (`.gitignore:8`). The honest statement is the bound
   (183 s ≤ READY→LANDED ≤ 5250 s) plus the measured commit→LANDED point.
3. **The plan was already satisfied at plan time, and the proof is a three-line
   diff that is empty.** Rule 17 at `1fabdee` and at HEAD is byte-identical
   (E9); the one `loop.md` commit between them (`e86303c`) changed only the
   STUDY note (E10). So a planner row + a feeder action + a builder row
   produced 0 rule-content change. This is the strongest, most actionable
   finding of the wave.
4. **A landed planning doc is absent at HEAD by design; audit the commit, not
   the path.** The subject's blob `2b405d1` is reachable only through
   `1fabdee`; the feeder removed the path 343 s after the commit and 160 s
   after the flip (E3). Any audit that checks `test -e <path>` at HEAD would
   falsely report a lost landing. The correct check is
   `git show <sha>:<path>` plus the blob hash.
5. **The same plan slug is re-filed 13 times and the same rule is re-landed 19
   times.** E11/E12 measure a 22 h 25 m re-plan loop and a 2 d 03 h 39 m rule
   churn. The kit already names the shape (P4, already-landed → pin pivot), but
   the loop keeps refilling it. The fix belongs at plan time, not at build
   time: run the rule's own pin test against HEAD before writing the brief; if
   it is green and the DONE WHEN is already satisfied, file a no-op/drop note
   instead of a doc.
6. **Push order == flip order 10/10, and the lag falls within a compressed
   wave.** The ten allocated rows preserve commit order exactly (0 inversions),
   lags 162–198 s, median 178.5 s (D on M+B). Wave 1 falls 186→162 s as 47 s
   of commits compress into 23 s of flips; wave 2 repeats it (12 commits over
   79 s into a 40 s window). The trend is arithmetic, not a causal claim about
   lander scheduling.
7. **The 21-row group is 18 studies + 3 planner rows, and the surplus commit is
   named.** The mainline segment is 22 commits; the one non-row commit is the
   feeder `762c766`, which also removes the subject doc. Naming it converts the
   inter-wave pause into a measured event rather than an unexplained gap.
8. **The 16:57:51Z probe precedes the wave-2 window by 39 s; do not credit it
   with those flips.** OPEN counts unclaimed rows, so a claimed in-flight row
   is consistent with OPEN=0 at the probe and a later flip. The probe is a
   pre-wave snapshot, not the cause of the wave-2 landings.
9. **First-try-in-evidence, with the caveat labelled.** One mainline commit
   names the row and the brief relays no FIX (E8); a FIX round that never
   reached git or the brief would be invisible here for the same reason the
   READY second is. "First-try" therefore means first-try-in-evidence, stated
   as such.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): CLOCK — keeps git and hub clocks
separate and named; EVID — decidable from row-id keyed stamps and files already
in the repo; COST — cycles/rows saved on the next planner round; REUSE — uses
existing pin tests and gates, builds no new module.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. **Plan-time DONE WHEN dedupe:** before writing a brief, run the target rule's existing pin test / read the live rule at HEAD; if the DONE WHEN is already green, file a no-op or drop note instead of a doc (winner) | 5 | 5 | 5 | 5 | **20** |
| 2 | B. Pair commits to flips by row id only; report commit→LANDED as a point (183 s here) and READY→LANDED only as a bound (183–5250 s); audit landed content with `git show <sha>:<path>`, never `test -e` at HEAD | 5 | 5 | 4 | 4 | **18** |
| 3 | C. Count the two-wave segment (`first^..last`) and split it into 18 studies + 3 planner rows + 1 named feeder commit before explaining any hub gap; trace every planner doc to its feeder delete and builder row | 4 | 5 | 4 | 4 | **17** |
| 4 | D. REJECTED: quote a point READY→LANDED number, call an absent-at-HEAD planning doc a failed landing, or credit the 39 s-earlier probe with the wave-2 flips | 1 | 1 | 3 | 2 | **7** |

**Winner: A.** Findings 3, 5 and 9 decide it: at 16:40:02Z the subject plan asked
for rule text that already stood at `loop.md:55-57`, and the downstream build
demonstrably changed only a STUDY note (6+/6−, rule untouched). The kit already
has the oracle — `tests/test_exam_restart_midturn_loop.py:30-64` — so a planner
can decide "already satisfied" with one test run, before a doc, a feeder action
and a builder row are spent. A costs one test run per plan and breaks a 13-round
re-plan loop (E11); it builds nothing new (K12), and it is the same
"already-landed → don't re-file" discipline the P4 taxonomy already names. B
follows because the pairing and bound tests are decidable today from stamps both
sides already post (Finding 6: 10/10, 0 inversions) and they are what this study
runs while A does not exist. C is the completeness check that gates B's gap
explanations and this wave names its one surplus commit. D is refuted by
Findings 2, 4 and 8.

### First executable step (follow-up builder row)

On the next planner-round study: for each allocated planner row, take its landed
brief doc from `git show <sha>:<path>` (not HEAD), extract each DONE WHEN line,
and run the target rule's existing pin test against the planner commit
(`git stash`-free: check out the commit's tree or run the pin test at the
current HEAD and compare the rule lines). Mark each DONE WHEN line ALREADY-GREEN
or OPEN on the planner commit; if all are ALREADY-GREEN, the row's only honest
deliverable is a no-op/drop record, not a builder row. Record the chain legs as
row-id | filed stamp | commit sha + committer clock | hub LANDED clock |
commit→LANDED point | READY→LANDED bound (or NIC) | verdict tier per cell. Run
the order-preservation check (commit order vs hub order, inversion count, lag
min/max/median/trend, and whether the excursion sits at the first flip or
mid-wave). Checks: no point READY→LANDED number appears; every duration sums
filed→LANDED on disjoint legs; the brief CHECK and the freshness checker pass on
the file; the full suite is green.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8,73-96`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill10 brief — allocation, the ten done seconds, two wave windows, 16:57:51Z probe, context rows | 2026-12-12 | row `t_261212170050cd2663` brief | tool (60 d) | E5/E6/E7/E13; wave-table hub column; always labelled B |
| S2 | Subject commit replay in-clone (committer clock, parent, child, file, blob, subject row id) | 2026-12-12 | `1fabdee3995fef11b1bef655b456374f73d2616e` (`git show`/`git rev-parse` this run) | tool (60 d) | E1/E2/E3; Findings 1, 4 |
| S3 | Feeder deletion replay and path history (13 adds, 13 deletes) | 2026-12-12 | `762c766416bc`; `git log --diff-filter=AD -- docs/next_rows/C-restart-midturn-wait-for-open-turn.md` | tool (60 d) | E3/E11; Findings 4, 5 |
| S4 | Live rule 17 and its pin test (three-line equality proof) | 2026-12-12 | `skills/superleader/references/loop.md:55-57` at `1fabdee` and HEAD; `tests/test_exam_restart_midturn_loop.py:30-64` | tool (60 d) | E9; Finding 3; winner A's oracle |
| S5 | Downstream build replay (row id, diff scope) | 2026-12-12 | `e86303c` (`git show --stat`/`git diff 1fabdee e86303c -- .../loop.md`) | tool (60 d) | E10; Findings 3, 5 |
| S6 | Rule-case landing history (19 mainline `loop.md` commits) | 2026-12-12 | `git log main -- skills/superleader/references/loop.md` filtered to RESTART-MIDTURN | tool (60 d) | E12; Finding 5 |
| S7 | Same-seat landing-study precedent (tiering, bound discipline, blob identity) | 2026-12-12 | `studies/git27-wave175-landing-1212.md:1-15,120-200` | method (2 y) | method; Finding 2 |
| S8 | Cohort wave audit precedent (row-id pairing, squash equivalence) | 2026-12-12 | `studies/git1-wave191-landing-1212.md:1-30,70-110` | method (2 y) | wave-table cross-check; Finding 6 |
| S9 | Already-landed taxonomy and feeder contract (P4; doc removal is by design) | 2026-12-10 / 2026-12-12 | `tests/test_reference_conflicts_1210.py:190-192`; `docs/next_rows/README.md:1-6` | method (2 y) | Findings 3, 4; winner A |
| S10 | Note/gate code and freshness rule (re-read this run) | 2026-12-12 | `superleader/ready_note.py:48-65`; `superleader/land_gate.py:110-150`; `burst/supervisor.py:90-94,102-105`; `tools/study_freshness_check.py:4-8,73-96` | tool (60 d) | E4; Finding 2; source-age rule |

Dated sources inside their class: S1–S10 = 10. Proven math (flagged, any age,
not counted): interval subtraction on one clock; leg-share = leg / sum of
disjoint clock legs on the same row; mean gap = span / (n−1) on one clock;
order test = absence of inversions between two total orders paired by row id.

## Risks and open questions

- **Hub legs stay B until a note quote lands.** If a later hub read contradicts
  E5 (2026-12-12T16:43:05Z), the 183 s point, the wave position and the lag
  band move with it; the filed→commit leg (5067 s, D on M) does not.
- **Row-id filing convention.** E1 uses the validated row-id stamp reading; if
  filing is instead the hub-created instant and it differs, filed→commit shifts
  and the 96.51 % share must be recomputed. Filing time is not claim time
  either way.
- **The feeder→row linkage is a decode, not a printed pair.** E10 links
  `762c766` to row `t_261212164545bc773b` because the row-id second equals the
  feeder commit second and the later build names that row with the same case.
  A hub dump could confirm or refute it; the diff scope of `e86303c` is M
  regardless.
- **READY/SEEN/FIX/probe seconds are NIC.** A hub-side dump could upgrade E4/E8
  and turn the B-negatives into measured legs; until then no point
  READY→LANDED, no first-try PASS and no per-row probe claim is made.
- **Segment completeness is mainline only.** The 22-commit segment proves no
  other mainline commit sits between `df2eadb` and `447b106`; it does not prove
  the lander flipped no other row outside the brief's allocation in the same
  window.
- **The lag trend is arithmetic on two labelled clocks** (47 s commits into
  23 s flips, 79 s into 40 s), not evidence about lander scheduling; FIFO-paced
  drain vs batch-paced drain is left as a measured trend, not an explanation.
- **`opencode.json` is pre-existing harness state.** It is modified in the
  worktree before this row, stays unstaged, and is not part of this row's
  commit; the diff scope check excludes it explicitly.

## FILES

studies/git27-wave204-landing-1212.md (new, this file only)

## Check lines

Filled after the checks run on this branch (checker sub-agent re-runs them); each
recorded number is the command's own output, 2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave204-landing-1212.md` -> `68` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave204-landing-1212.md --today 2026-12-12` -> `studies/git27-wave204-landing-1212.md: dated=11 oldest=2026-12-10 reference=2026-12-12` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git27-wave204-landing-1212.md` -> 0 commits before this write (E0).
- Commit scope: `git show --stat e2dc755` -> 1 file changed, 484 insertions (`studies/git27-wave204-landing-1212.md`); the pre-existing unstaged `opencode.json` harness edit is excluded and was never added.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 78.86s` (exit 0).

## READY line

READY burst/t_261212170050cd2663 — content commit `e2dc75573e3301614d6642d2743e4d0378b038f1` carries this study; the branch tip at push adds this READY/check record on top of it. CHECK output recorded above per done-when 3.
