# git48 wave191 landing: row `t_261212114938d6996a` flipped at 14:27:54Z — a 157 s squash→LANDED on the cohort median, while the READY→LANDED leg stays NIC

Study date: 2026-12-12 · Seat: git48 · This row: `t_2612121437031b0af4`
(SL-GOAL study fill12, cycle191) · Slug: `studies/git48-wave191-landing-1212.md`

Subject row: `t_261212114938d6996a` (seat git48, `SL-GOAL study
git48-wave175-landing-1212 [fill23]`). Its landed artifact is
`studies/git48-wave175-landing-1212.md`, landed as commit
`d2e16cc0c57e5df1b7ddece3d673df7d2b4c32d8`. Brief-supplied board LANDED:
2026-12-12T14:27:54Z.

Freeze times, each stated on the line that uses it (never smoothed):
subject filed 2026-12-12T11:49:38Z (row-id decode, tier D, independently
corroborated by the subject file's own distinction table at
`studies/git48-wave175-landing-1212.md:113`); the builder's own measuring HEAD
`a963a122f71f` is committer 2026-12-12T13:41:37Z (tier M, `git show`; the
subject file names it as its HEAD at write time, lines 15 and 40); squash
`d2e16cc0c57e` is committer 2026-12-12T14:25:17Z (tier M); board LANDED
2026-12-12T14:27:54Z (tier B, this row's fill12 brief); wave window
2026-12-12T14:27:44Z–14:28:28Z, 14 rows (tier B, brief); leader probe
2026-12-12T14:35:58Z OPEN=0 for the twelve zeroed seats (tier B, brief);
repo freeze in this worktree HEAD `a578f342` = `origin/main`; wall clock of
this study 2026-12-12T16:22:02Z UTC (`date -u`, measured this session).

Stand-down (Done-when 0): `studies/git48-wave191-landing-1212.md` was absent at
build start — a direct `ls` returned "No such file", and
`git log --all -- studies/git48-wave191-landing-1212.md` was empty. No sibling
row landed this slug first, so nothing is stood down.

Out of scope, cited at this freeze only: the 1 READY row still awaiting a
verdict (git30); the 18 BURST mirror-404 and 17 agent rc125/rc1/rc0
claimed-stuck rows (no mirror/rc note names git48's subject); the 7 HELP7-released
todo rows (pickup pending); the git15 fill2 row (claimed + expired); scoped
landed >=848 at cycle191. None of these is used as evidence for a finding below.

## STUDY note (FIRST-GO, written before this file's first content edit)

- **ASKS:** Audit git48's just-landed row `t_261212114938d6996a` end to end on
  named clocks: filed → claim/SEEN → READY (at/by/sha) → squash → board LANDED
  note; state the exact LANDED sha and the READY→LANDED latency (point value
  where the brief supplies READY, an honest bound where it does not); decide
  first-try vs FIX rounds; then give >=5 dated in-threshold sources and a ranked
  fleet lesson (first = do first). One new file only: this slug.
- **BEST:** Extend, do not rebuild. This seat's wave-175 study is the subject
  itself (`studies/git48-wave175-landing-1212.md`, 2026-12-12): it already fixes
  the tier scheme, the row-id filing decode, the commit→LANDED proxy and the
  clock discipline, and its ranked winner A is the exact fix that would make
  this study's READY leg measurable. The method is also carried by this seat's
  wave25/28/31/34/38 studies (2026-12-12) and by the wave196 sibling
  (`studies/git7-wave196-landing-1212.md`, 2026-12-12). The gap only this file
  fills: (a) the wave-191 landing wave's 14-commit cohort read back as a whole;
  (b) the subject's own READY leg graded NIC against the subject's own winner A,
  proving that recommendation did not land; (c) the squash→LANDED leg isolated
  as a note-flush quantity, distinct from the queue wait before the squash.
- **DATA (measured 2026-12-12 in this worktree unless labelled B):** subject
  squash `d2e16cc0c57e5df1b7ddece3d673df7d2b4c32d8`, committer
  2026-12-12T09:25:17-05:00 = 14:25:17Z, parent
  `f7c85d5392c6d6ec4ca2c9d4a2dcf0842053762a` (git20's wave commit), child
  `8874000456db5a4cd6bd807aebe93a90e6af9f63` (git37's wave commit), 1 file
  `studies/git48-wave175-landing-1212.md`, 177 insertions, new file at the
  parent; blob `029b0863a0bd8dcb4fcc98e9fa889377466248b8` identical at
  `d2e16cc` and HEAD; the file's whole history is that one commit; it is an
  ancestor of HEAD. Branch `burst/t_261212114938d6996a` is gone from
  `for-each-ref`, and `git fsck --no-reflogs --unreachable` returns 0 objects,
  so the branch commit and its tree are not recoverable here. Wave cohort: 14
  commits from 14:24:57Z to 14:25:49Z (52 s) for 14 rows / 13 seats; 13 known
  board LANDED seconds from 14:27:44Z to 14:28:28Z (44 s); squash→LANDED lags
  153–167 s, mean 158.15 s, median 157 s. Brief (B): done 14:27:54Z, window
  14:27:44Z–14:28:28Z, probe 14:35:58Z OPEN=0, scoped landed >=848. The board is
  not in this clone (`.superleader/` is ignored), so claim/SEEN/READY note texts
  and seconds are NIC and stay labelled so.
- **PLAN:** (1) stand-down check (done above); (2) replay the subject squash in
  git — committer UTC, parent, child, file, blob at HEAD, ancestry; (3) replay
  all 14 wave commits and the 13 known board seconds, recompute every lag with
  stdlib `datetime`, test order preservation; (4) state the READY leg as a bound
  from the subject's own measuring HEAD to the squash, never as a point; (5)
  read the subject's landed winner A and check whether it is implemented at
  HEAD; (6) rank the fleet lessons with the winner first; (7) checker sub-agent
  re-runs the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10:** evidence table with row id, timestamps, LANDED sha and freeze
  times; READY→LANDED reported as an honest bound (squash→LANDED point 157 s);
  first-try/FIX verdict stated only as far as evidence reaches; >=5 dated
  in-threshold sources (freshness exit 0); ranked conclusion with the winner
  first and a first executable step; `git status` shows only this one studies
  file added (the `opencode.json` harness edit is pre-existing and left
  uncommitted, per landed precedent); full `python3 -m pytest -q` green with
  its pass count recorded below.

## Question

Seat git48's subject row `t_261212114938d6996a` was flipped done at
2026-12-12T14:27:54Z in a 14-row landing wave, and this seat was then refilled
with the present study. The brief relays the board LANDED second but no READY
second and no READY sha. Which chain legs are repo-provable, what is the exact
LANDED sha, how long was READY→LANDED, was the landing first-try, where does the
subject sit in the wave, and what is the one fleet rule this row supports?

The stamps force the answer: the landed content is stable and provable on main
(F1); squash→LANDED is a measured 157 s, exactly the cohort median, but it is a
note-flush leg, not the READY leg (F2); READY→LANDED is NIC and is bounded
157 s ≤ x ≤ 2777 s (F3); the row is first-try-in-evidence with no FIX named, not
first-try-proven (F4); the wave is 14 commits for 14 rows on 13 seats, so rows
are not seats (F5); and the subject's own top recommendation (record
`ready_at`/`ready_sha`) is still unimplemented 24 commits later (F6).

## Evidence boundary (read before the tables)

- **M — git-measured in this clone, 2026-12-12:** the subject squash `d2e16cc`
  and its parent/child, committer times, file stats, blob at `d2e16cc` and HEAD,
  the file's history, ancestry, the 14 wave commits, `for-each-ref` and
  `git fsck`. Every such claim is re-runnable from this worktree.
- **B — brief-relayed, 2026-12-12:** this row's fill12 brief supplies the
  subject's board LANDED 14:27:54Z, the 14:27:44Z–14:28:28Z wave window, the
  14:35:58Z OPEN=0 probe, the twelve zeroed seats, the sibling allocation and
  the cycle191 context. These are quoted, never recomputed.
- **D — derived this session:** intervals, shares, medians, order tests and
  row-id filing decodes. Each D cell names the two clocks it subtracts.
- **G-code — in-tree rule, 2026-12-12:** `superleader/land_gate.py:110-159`
  requires a SEEN note before the newest READY, rejects a FIX after it, and
  requires the READY sha to prefix-match the branch head;
  `burst/supervisor.py:522-523` posts `SEEN: pytest ...` then
  `READY <branch> <sha12>` after a green push. That fixes the *form* of the
  absent notes, not their seconds.
- **NIC — named, never zero-filled:** the claim instant, the branch commit, the
  SEEN/READY seconds and sha, any FIX text, and any per-row mirror status are
  absent from this clone. The branch ref and the branch objects are gone
  (`for-each-ref` has no `burst/t_261212114938d6996a`; fsck finds 0 unreachable
  objects), so no tree comparison against the READY sha is possible here.

## Evidence table — subject-row chain (all UTC, 2026-12-12)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Tier |
|---|---|---|---|---|
| E1 | Subject row `t_261212114938d6996a` filed (row-id digits) | 11:49:38Z | 0 (origin) | D; corroborated by `studies/git48-wave175-landing-1212.md:113`, which decoded the same second independently |
| E2 | Builder's own measuring HEAD `a963a122f71f` (a main commit the subject file names as its HEAD at write time), committer 13:41:37Z | 13:41:37Z | 6719 s after E1 | M (`git show`); B-content: subject file lines 15, 40 |
| E3 | Branch commit `burst/t_261212114938d6996a` (sha and second) | NIC | bounded 13:41:37Z < t ≤ 14:25:17Z | NIC: ref deleted, fsck 0 unreachable |
| E4 | SEEN + READY notes (SEEN then `READY <branch> <sha12>`); READY names the branch head | NIC | bounded 13:41:37Z ≤ t ≤ 14:25:17Z | NIC; G-code: `superleader/land_gate.py:110-159`, `burst/supervisor.py:522-523` |
| E5 | Squash `d2e16cc0c57e5df1b7ddece3d673df7d2b4c32d8` on main: parent `f7c85d5` (git20), child `8874000` (git37), adds exactly `studies/git48-wave175-landing-1212.md` (+177), new file at the parent | 14:25:17Z | 9339 s after E1; 2620 s after E2 | M (`git show`, `git diff --stat`) |
| E6 | Content stability on main: blob `029b0863a0bd8dcb4fcc98e9fa889377466248b8` at `d2e16cc` and at HEAD; the file's history is exactly `d2e16cc`; `d2e16cc` is an ancestor of HEAD | same | content delta 0 since the squash | M (`git rev-parse`, `git log -- <path>`, `git merge-base --is-ancestor`) |
| E7 | Board LANDED flip for the subject row | 14:27:54Z | 157 s after E5; 9496 s after E1 | B (fill12 brief); D on M+B for the delta |
| E8 | Leader probe: OPEN=0 for the twelve zeroed seats | 14:35:58Z | 484 s after E7; 641 s after E5 | B (fill12 brief); D for deltas |
| E9 | This refill row `t_2612121437031b0af4` filed (row-id digits) | 14:37:03Z | 65 s after E8; 549 s after E7 | D (row id) |
| E10 | Repo freeze in this worktree: HEAD `a578f342` = `origin/main`; wall clock 16:22:02Z | wall 16:22:02Z | — | M (`git log -1`, `date -u`) |

Legs recomputed with stdlib `datetime`, 2026-12-12:

- filed → squash 9339 s = 155 min 39 s (98.35 % of filed→LANDED).
- squash → board LANDED 157 s = 2 min 37 s (1.65 %).
- filed → board LANDED 9496 s = 158 min 16 s (2 h 38 min 16 s).
- builder window from its own measuring HEAD `a963a12` (13:41:37Z) to the
  squash (14:25:17Z) = 2620 s = 43 min 40 s.
- READY → LANDED: **NIC**. Honest bound 157 s ≤ x ≤ 2777 s, where 157 s is
  squash→LANDED (E5→E7) and 2777 s is the earliest possible READY (13:41:37Z,
  E2) → LANDED (E7). No point value is written.
- probe → this row's filing 65 s; LANDED → this row's filing 549 s.

## Squash equivalence — what a clone can and cannot prove

| Property | Value |
|---|---|
| Landed commit | `d2e16cc0c57e5df1b7ddece3d673df7d2b4c32d8` |
| Parent | `f7c85d5392c6d6ec4ca2c9d4a2dcf0842053762a` (git20's wave commit) |
| Child on main | `8874000456db5a4cd6bd807aebe93a90e6af9f63` (git37's wave commit) |
| Diff vs parent | 1 file added, 177 insertions, new path at the parent |
| Blob at `d2e16cc` | `029b0863a0bd8dcb4fcc98e9fa889377466248b8` |
| Blob at HEAD | `029b0863a0bd8dcb4fcc98e9fa889377466248b8` (identical) |
| File history | exactly one commit (`d2e16cc`); no later commit touches it |
| Ancestry | `git merge-base --is-ancestor d2e16cc HEAD` exits 0 |
| READY sha vs LANDED sha | NIC — the branch ref and branch objects are gone |

So the landed content is stable and re-provable on main. What is **not**
provable here is that the squash tree equals the branch head the READY named:
the branch commit was never a main-line object, the ref is deleted, and fsck
finds no unreachable object to recover it. A statement like "the LANDED sha is
the READY sha" would be an invention on this row. The correct re-runnable test
is content: one commit, one allocated file, blob unchanged to HEAD.

## Wave cohort — the 14 commits behind the 14-row flip window

All commit times tier M (converted from `-05:00`); board LANDED seconds tier B
(brief). git28's board second is not enumerated in this brief, so it is marked
NIC and excluded from the lag stats, never zero-filled.

| Pos | Seat | Row id | Commit | Commit (UTC) | Board LANDED (B) | Squash→LANDED (s) |
|---|---|---|---|---|---|---|
| 1 | git40 | `t_2612121149286e3089` | `5e60a9f` | 14:24:57 | 14:27:44 | 167 |
| 2 | git9 | `t_261212120211118680` | `196ffa2` | 14:25:03 | 14:27:46 | 163 |
| 3 | git1 | `t_26121212224762bcfb` | `b5d8fbc` | 14:25:08 | 14:27:49 | 161 |
| 4 | git20 | `t_26121214004918acb2` | `f7c85d5` | 14:25:12 | 14:27:52 | 160 |
| 5 | **git48** | **`t_261212114938d6996a`** | **`d2e16cc`** | **14:25:17** | **14:27:54** | **157** |
| 6 | git37 | `t_261212114926a6dbc1` | `8874000` | 14:25:22 | 14:27:57 | 155 |
| 7 | git39 | `t_261212120214b20484` | `a02998f` | 14:25:25 | 14:28:01 | 156 |
| 8 | git31 | `t_261212114916b81898` | `ca90683` | 14:25:29 | 14:28:04 | 155 |
| 9 | git3 | `t_2612121202061b5485` | `d889597` | 14:25:33 | 14:28:07 | 154 |
| 10 | git28 | `t_261212113812a1c210` | `bca968f` | 14:25:37 | NIC | NIC |
| 11 | git36 | `t_2612121149247b95c1` | `048efa9` | 14:25:40 | 14:28:13 | 153 |
| 12 | git11 | `t_26121214004357aded` | `eb4a6fc` | 14:25:42 | 14:28:18 | 156 |
| 13 | git1 | `t_2612121415526e8a49` | `8cce8dc` | 14:25:45 | 14:28:25 | 160 |
| 14 | git18 | `t_2612121137590f0102` | `5dba3be` | 14:25:49 | 14:28:28 | 159 |

Computed 2026-12-12 (D on M commit stamps and B board seconds):

- commit span 52 s (14 commits, mean gap 4.0 s); board span 44 s (13 known
  flips, mean gap 3.67 s).
- 13 known squash→LANDED lags: 153,154,155,155,156,156,157,159,160,160,161,
  163,167 s; mean 158.15 s, median 157 s, range 153–167 s (14 s).
- the subject's 157 s is exactly the cohort median (5th of 13 ascending, 8 rows
  strictly above it).
- **Order preservation:** sorting the 14 commits by committer second gives the
  same order as the 13 known board seconds — 0 inversions. git28's NIC board
  second cannot break the test as long as it lands between git3 and git36,
  where its commit sits.
- **Census trap:** 14 commits are 14 *rows* but only 13 *seats* — git1 landed
  twice (`t_26121212224762bcfb` and `t_2612121415526e8a49`) and git28's row is
  an extra beyond the twelve zeroed seats. "14 rows landed, 12 seats zeroed"
  is consistent only when rows, seats and zeroed seats are counted separately.

## What the subject landed, and whether its own winner was acted on

The subject file is a wave-175 audit of git48's pool-health row. Its ranked
conclusion names one winner, A: extend
`superleader/landing_events.record_results` so each landed row's `row_done`
event carries `ready_sha`, `ready_at`, `seen_at` and `fix_result`, through the
existing `events.append(..., **extra)` channel
(`studies/git48-wave175-landing-1212.md:116-131`). That is precisely the data
this study lacks: with `ready_at` recorded at flip time, E3/E4 would be a point
instead of a bound.

At HEAD `a578f342` (24 commits after `d2e16cc`), that recommendation is still
unimplemented: `landing_events.py:129` writes only
`_events_mod.append(events_path, "row_done", agent, row=row, t=now)`, and the
first-step test it named, `tests/test_landing_events_proof.py`, does not exist.
So the subject's top lesson is still open, and this study re-pays the same NIC
cost. The landed content itself stays byte-identical to HEAD (E6); the gap is a
follow-up that was never filed or never claimed.

## Findings

**F1 — The landed artifact is stable and provable on main; equivalence to the
READY sha is not.** `d2e16cc` adds exactly the one allocated file (+177) as a
new path, its blob equals HEAD's blob, the file's history is that single
commit, and it is an ancestor of HEAD (E5/E6). The branch ref and the branch
tree are gone, so no tree comparison against the READY sha is possible. A
content audit is re-runnable; a sha-equality audit is not, on this row.

**F2 — 157 s is the note-flush leg, and it sits exactly on the cohort median.**
The 13 known squash→LANDED lags are 153–167 s (mean 158.15 s, median 157 s,
range 14 s). The board-note flush is tight and is not the bottleneck; the
subject's 157 s is the median value, not a slow or fast outlier (E5/E7, wave
table). It is a *squash→LANDED* quantity and must be labelled as one.

**F3 — READY→LANDED is NIC and is a bound, not a point.** The builder's own
measuring HEAD is 13:41:37Z and the squash is 14:25:17Z, so the earliest
possible READY is 13:41:37Z and the latest is the squash second; READY must
precede the squash because the lander acts on the READY. Hence
157 s ≤ READY→LANDED ≤ 2777 s (E2/E4/E5/E7). Writing "READY→LANDED = 157 s"
would understate the true leg by the entire queue wait before the squash — the
one leg that, on this cohort, may be dozens of minutes. This is the decisive
reason for R1.

**F4 — First-try-in-evidence, not first-try-proven.** The landed content is a
single commit with a single allocated file and the brief names no FIX round for
this row; `git log --all --grep t_261212114938d6996a` returns exactly the
squash. A board-side FIX before the squash is not excludable from this clone,
so the honest verdict is "no FIX named", never "no FIX" (E3/E4).

**F5 — Count rows, seats and zeroed seats separately.** The wave is 14 commits
for 14 rows on 13 seats: git1 landed two rows and git28's row is an extra
beyond the twelve seats the brief zeroes. A study that equates commits to seats
(or to the twelve replacements) will mis-state both the wave size and the
refill count (wave table; E1).

**F6 — A study's top recommendation decays unless it becomes a board row in
the same breath.** The subject's own winner A is the exact fix that would make
F1/F3 measurable, yet 24 commits later `record_results` still writes only
`row=, t=` and its named test file is absent. This row's brief itself is the
replacement study for the seat, not the follow-up builder row; the fix was
never picked up. The fleet lesson is not "write the recommendation" but "file
the builder row it names before the study lands."

**F7 — Honest negatives.** The claim instant, branch commit, SEEN/READY
seconds and sha, and any FIX or mirror text are absent (NIC). The probe and
the board seconds are brief-relayed and are never recomputed. The board clock
is not in this clone. No number in this file is invented to fill a NIC cell.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill12 brief (row `t_2612121437031b0af4`): allocation, done 14:27:54Z, window 14:27:44Z–14:28:28Z, probe 14:35:58Z, twelve zeroed seats, cycle191 context | 2026-12-12 | tool (60d) | S1 cells E7/E8; wave table board seconds |
| S2 | Squash `d2e16cc` — `git show`/`git rev-parse`/`git diff --stat` in this worktree | 2026-12-12 | tool (60d) | E5/E6; squash table; F1 |
| S3 | Builder's measuring HEAD `a963a12` — `git show` committer 13:41:37Z | 2026-12-12 | tool (60d) | E2; F3 bound |
| S4 | Landed artifact `studies/git48-wave175-landing-1212.md` (winner A, filing decode, measured output) | 2026-12-12 | tool (60d) | E1 corroboration; the winner-A section; F6 |
| S5 | File history, blob equality and fsck in this worktree (`git log -- <path>`, `git rev-parse`, `git fsck --no-reflogs --unreachable`, `for-each-ref`) | 2026-12-12 | tool (60d) | E6; F1; NIC boundary |
| S6 | Same-seat predecessors wave25/28/31/34/38 and the subject wave175 study (clock separation, NIC discipline, commit→LANDED proxy) | 2026-12-12 | method (2y) | method; F2/F3 |
| S7 | `superleader/land_gate.py:110-159` — newest READY decides, FIX-after-READY holds, READY sha must match head | 2026-12-12 (in tree) | tool (60d) | E4 form; F1/F4 |
| S8 | `burst/supervisor.py:522-523` — posts `SEEN: pytest ...` then `READY <branch> <sha12>` after a green push | 2026-12-12 (in tree) | tool (60d) | E4 form |
| S9 | `superleader/landing_events.py:105-131` and `superleader/events.py:74` — `record_results` writes `row=, t=` only; `append` already accepts `**extra` | 2026-12-12 (in tree) | tool (60d) | F6; R1 first step |
| S10 | `tools/study_freshness_check.py:1-8` — tool 60 d, method 2 y | 2026-12-12 (in tree) | tool (60d) | source classing; CHECK |
| S11 | Sibling method: `studies/git7-wave196-landing-1212.md` (tree-vs-sha equivalence, three-clock discipline) | 2026-12-12 | method (2y) | method; F1 |

In-threshold dated sources: S1–S11 = 11 (>=5 required), all same-day and inside
the 60-day tool threshold at the 2026-12-12 reference.

## Proven math (any age, not counted above)

- Arithmetic on one named clock (stdlib `datetime`, 2026-12-12):
  11:49:38→14:25:17 = 9339 s; 14:25:17→14:27:54 = 157 s;
  11:49:38→14:27:54 = 9496 s; 13:41:37→14:25:17 = 2620 s;
  13:41:37→14:27:54 = 2777 s; 14:35:58→14:37:03 = 65 s;
  14:27:54→14:37:03 = 549 s.
- Shares: 9339/9496 = 98.35 %; 157/9496 = 1.65 %.
- Cohort lags: sum 2056 s over 13 values = mean 158.15 s; sorted median 157 s;
  range 167−153 = 14 s.
- Order test: absence of inversions between the commit-second order and the
  board-second order, paired by row id; git28 is excluded from the board side
  because its board second is NIC, not because it is assumed equal.
- Bound rule: if READY precedes the squash and the squash precedes the LANDED
  note, then READY→LANDED ≥ squash→LANDED; substituting the earliest possible
  READY gives the upper end. This is arithmetic, not measurement.

## Ranked conclusion (first = do first)

Criteria stated before scoring (1–5, 5 best): **CLOCK** keeps each leg on its
own named clock; **EVID** is decidable from row-keyed stamps; **COST** saves the
next wave's audit work; **REUSE** extends an existing gate/check instead of
adding a module.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | **A. Land the subject's own winner: write `ready_sha`, `ready_at`, `seen_at`, `fix_result` on each landed `row_done` event in `landing_events.record_results`, through the existing `events.append(**extra)` channel.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **B. Report READY→LANDED as a bound plus the squash→LANDED point, and never quote 157 s as the READY leg.** | 5 | 5 | 5 | 4 | **19** |
| 3 | **C. Count the cohort as commits × rows × seats × zeroed seats, and grade the twelve replacement studies as doc work, not behavioral gain.** | 4 | 5 | 3 | 4 | **16** |
| 4 | **D. REJECTED: quote an exact READY→LANDED latency, a first-try PASS, or a READY sha from clone/brief evidence that does not carry them.** | 1 | 1 | 3 | 2 | **7** |

**Winner: A.** F1/F3/F6 decide it: the one quantity every wave audit on this
seat has had to grade NIC — the READY leg — is already held by the gate at flip
time, and the landing event already has a free-form field channel. Recording it
turns next wave's 157 s ≤ x ≤ 2777 s bound into a point and stops the same study
from being re-written by hand. B is the correct interim reading until A lands.
C protects the cohort census and the doc-work grading. D is refuted by F1, F3
and F4.

### First executable step (follow-up builder row, not done in this study)

In `superleader/landing_events.py`, extend `record_results` so a landed result
also writes `ready_sha`, `ready_at`, `seen_at` and `fix_result` on its
`row_done` event through the existing `events.append(..., **extra)` channel; a
hold with a FIX after READY records the hold reason instead. Red test first:
`tests/test_landing_events_proof.py` (one landed result with READY/SEEN seconds
produces one `row_done` event carrying all three fields; a FIX after READY
records the hold reason). Check: that test must fail before the wiring and pass
after, then `python3 -m pytest -q` for the whole suite. Until that row exists,
this study's own READY leg stays NIC.

## Risks and open questions

- **Hub legs stay B until a note quote lands.** If a later hub read contradicts
  E7 (14:27:54Z), the 157 s lag, the median rank and the wave position move
  with it; the filed→squash leg (9339 s, D on the row id and a git clock) does
  not.
- **Row-id filing convention.** E1 uses the digits as filing; the subject file
  independently decoded the same second, which is corroboration but not a board
  read.
- **READY/SEEN/FIX/mirror remain NIC.** A board dump could upgrade E3/E4 and
  turn F3/F4 into measured legs; until then no exact READY→LANDED, no READY sha
  and no first-try PASS is written.
- **The cohort is one wave.** 157 s and the 153–167 s band are observations on
  n=13, not a distribution; the seat bench from predecessors is cited as method,
  not as this wave's threshold.
- **The subject's landed content is stable but its own follow-up is not.** E6
  proves the file did not change; it does not prove the follow-up row was ever
  filed, only that it has not landed at HEAD.

## FILES

- `studies/git48-wave191-landing-1212.md` (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness edit, present
  before this row's first edit and left uncommitted per landed precedent.

## CHECK output (measured, not claimed)

- Stand-down: `ls studies/git48-wave191-landing-1212.md` -> "No such file";
  `git log --all -- studies/git48-wave191-landing-1212.md` -> empty (measured
  this session, before the write).
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-wave191-landing-1212.md`
  -> see the measured line below (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git48-wave191-landing-1212.md`
  -> see the measured line below (exit 0 required).
- Scope: `git status --short` -> see the measured line below; only this studies
  file is added, the pre-existing `opencode.json` edit is excluded.
- Suite: `python3 -m pytest -q` -> see the measured line below (whole suite).

## READY

READY `burst/t_2612121437031b0af4` — branch/sha and the CHECK output are
recorded on the row note and in the closing RESULT line; the supervisor pushes
the branch.
