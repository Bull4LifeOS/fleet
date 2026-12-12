# git45 wave175 landing: the row that landed 2026-12-12T11:40:44Z (G) and was board-done 2026-12-12T11:44:27Z (B) — a study that survives at HEAD

Study date: 2026-12-12
Row: t_261212114932166abf (git45, SL-GOAL fill23 replacement / cycle175)
Slug: studies/git45-wave175-landing-1212.md
Subject row: t_261212103443d06ec0 (git45, SL-GOAL fill38, cycle 168 replacements)
Squash: 94a6ff230d8c14d79626c5a5009c049369d37bed (subject
`SL-GOAL study git45-pool-health-1212 [fill38] (burst agent git45, row t_261212103443d06ec0)`,
committer 2026-12-12T11:40:44Z (G))
Freeze times: wave window quoted by the fill23 brief
2026-12-12T11:42:44Z-11:44:47Z (23 allocated flips, 123 s); leader
probe 2026-12-12T11:46:38Z (OPEN=0 each; 8 READY rows and 7
HELP-blocked rows still open; scoped landed >=793 at that freeze); this
study's freeze 2026-12-12T16:17:08Z (`date -u`, this run) with repo HEAD
a578f34023ba421cca43e5c79c38cc1c837dca77 (committer
2026-12-12T15:40:04Z). Every number below is stamped with the clock it
came from; nothing is mixed across clocks.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit
in this worktree, present before this row's first edit and not part of
this row's work. The commit for this row stages exactly this one path, so
the committed diff lists one file (in-tree precedent
`studies/git10-wave175-landing-1212.md:19-23`).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: audit git45's own wave175 row t_261212103443d06ec0 end to end on
  labelled clocks — filing (D) -> claim/SEEN/READY instants -> lander
  squash (G) -> board LANDED done (B) — measure READY->LANDED or bound it
  honestly, decide first-try vs FIX-rounds, and follow the landed
  artifact's own fate, then rank the fleet lesson. Done-when: evidence
  table with row ids + timestamps + LANDED sha; >=5 dated sources inside
  thresholds; ranked conclusion (first = do first); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave175-landing-1212.md`
  >= 5; freshness exit 0; only this file in the committed diff.
- BEST: reuse the landed sibling shape (`studies/git40-wave175-landing-1212.md`,
  `studies/git50-wave175-landing-1212.md`: labelled G/B/D clocks,
  brackets never point values, first-try scoped to git-visible commits)
  and the gate-code bound of `studies/git10-wave175-landing-1212.md`,
  then measure only this row's new legs. Stand-down check first: the
  target slug was absent before any edit (`ls studies/git45-wave175-landing-1212.md`
  = no such file, measured this run), so done-when 0 is not triggered.
- DATA: git-measured in this worktree on 2026-12-12 (`git show`,
  `git log --first-parent`, `git log --all --grep`, `git for-each-ref`,
  `git rev-parse`, `git cat-file`, `git diff`, `date -u`) plus hub times
  quoted from this row's fill23 brief and labelled B. Row-id filings
  decode from the visible `t_YYMMDDHHMMSS` prefix and are labelled D,
  subordinate to note clocks. No board DB or `.superleader/` export
  exists in this clone, so no hub clock is recomputed. `tools/test_study_door.py`
  does not exist on this base (`tools/` holds `study_freshness_check.py`
  only), so this embedded note is the FIRST-GO record and the door is
  not claimed to pass.
- PLAN: (1) stand-down check; (2) evidence table on labelled G/B/D
  clocks with every interval recomputed by stdlib `datetime`; (3)
  squash verification (subject, stat, blob identity, parent/child
  chain); (4) the landed artifact's fate (blob, line count, survival at
  HEAD); (5) cohort batch table for the 23 allocated flips; (6) separate
  blocked-row and READY-seat state at freeze; (7) >=5 dated sources;
  (8) ranked fleet lessons, first first; (9) checker sub-agent re-runs
  the brief CHECK, freshness and the full suite.
- DONE-10/10: evidence table with timestamps and the LANDED sha verified
  from git; READY->LANDED stated as a bracket with the missing READY
  instant named; first-try/FIX and mirror-lag verdicts answered as far as
  evidence reaches; the artifact's measured survival at HEAD; cohort
  table with my row's position and lag; freeze states cited; >=5 dated
  sources; ranked conclusion; brief CHECK count, freshness exit 0 and
  full-suite last line recorded; committed diff shows only this file.

## Question

Subject row t_261212103443d06ec0 is git45's own wave175 row and one of
the twenty `SL-GOAL study <seat>-pool-health-1212 [fill38]` rows in the
23-seat cohort (the other three are the two SL-PLAN rows git8/git10 and
git7's SL-X row). Its landed product is `studies/git45-pool-health-needs-lead-1212.md`
(245 lines), committed at 2026-12-12T11:40:44Z (G) and marked board-done
at 2026-12-12T11:44:27Z (B). What is repo-provable about that chain, what
is READY->LANDED (exact or only bounded), was it first-try, did any
brief-404/mirror leg touch it — and does the artifact it landed survive at
this study's freeze?

One-sentence answer: **the landing is first-try at the git-visible level
(one commit, no FIX), the artifact is byte-identical at HEAD 5 h 36 min
after the squash, and READY->LANDED is only bounded — at best
223 s < x <= 1687 s using the artifact's own embedded 11:16:20Z freeze as
the earliest possible READY — because the board's note instants are absent
from this clone.**

## Evidence boundary (read before the tables)

- **Git-measured (label G):** squash 94a6ff230d8c14d79626c5a5009c049369d37bed
  (subject names seat git45 + row t_261212103443d06ec0; committer
  2026-12-12T11:40:44Z; 1 file, 245 insertions, blob
  0de0be0997334db5ac5e508312e3427cbeda1e22; parent
  7886534505b8eefe8b4fa49fd93151fe983a0b8a = git40's wave175 squash);
  its first-parent child 05448d7 is git4's non-allocated SL-F row at
  2026-12-12T11:40:46Z. The landed blob is still at HEAD (`git cat-file`
  identity, `git diff` empty), unlike the plan docs git10/git8 landed.
  Measured 2026-12-12: `git for-each-ref` (233 refs) has no
  `burst/t_261212103443d06ec0`; `git log --all --grep=t_261212103443d06ec0`
  returns exactly one commit (94a6ff2).
- **Brief-relayed (label B):** board done_at 2026-12-12T11:44:27Z for
  the subject row, the quoted wave window
  2026-12-12T11:42:44Z-11:44:47Z, leader probe 2026-12-12T11:46:38Z
  (OPEN=0 each; 8 READY rows git2/git3/git6/git9/git11/git39/git42/git43
  and 7 HELP-blocked rows still open; scoped landed >=793), the fill16
  BURST-404 hold (fill16b/fill5b cohorts), the git15 FIX round-1 in
  flight at 11:39:51Z, and the statement that git29/git41 carry separate
  blocked rows (not git45). No board file in this clone carries them, so
  they are quoted, never recomputed.
- **Gate-coded (label G-code):** a landable state needs a SEEN note
  before the newest READY, no FIX after it, and the READY naming the
  branch head (`superleader/land_gate.py:126-147`). So a READY (and a
  prior SEEN) must have existed hub-side before the squash; their
  instants and the READY sha are not in this clone.
- **Decoded from row id (label D):** t_261212103443d06ec0 reads
  2026-12-12T10:34:43Z; this row t_261212114932166abf reads
  2026-12-12T11:49:32Z. Minting is hub-side; D clocks are labelled
  inferences and no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN/READY instants, the READY
  sha and by, any FIX note text, any mirror wait, and the subject branch
  object. The allocation for git45 names no FIX round and no brief-404
  leg. Absence bounds claims; it is never read as a measured zero.

## Evidence table — subject-row chain (all UTC, clocks labelled)

| # | Event (artifact + at-time) | Clock | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row t_261212103443d06ec0 filed (id-stamped) | 2026-12-12T10:34:43Z | 0 (origin) | D: row id |
| E2 | Landed artifact `studies/git45-pool-health-needs-lead-1212.md` (245 lines, blob 0de0be0), whose own DATA line records study freeze 11:16:20Z at HEAD 9590ec7 | dated 2026-12-12; internal freeze 11:16:20Z | inside [E1, E4]; earliest possible READY = 11:16:20Z | G: artifact at 94a6ff2; `git cat-file -s` = 245-line blob |
| E3 | Claim / SEEN / mirror / READY legs (at/by/sha) | n/p | — | Absent in clone (boundary); existence of SEEN+READY before the squash is G-code (`land_gate.py:126-147`), instants unknown |
| E4 | Squash 94a6ff2 on main: `SL-GOAL study git45-pool-health-1212 [fill38] (burst agent git45, row t_261212103443d06ec0)`, 1 file / +245, parent 7886534 (git40) | 2026-12-12T11:40:44Z | 3961 s after E1; 1464 s after E2's internal freeze | G: `git show`/`git cat-file` this session |
| E5 | Board LANDED flip for the subject row | 2026-12-12T11:44:27Z | 223 s after E4; 4184 s after E1 | B: fill23 brief allocation (git45) |
| E6 | Wave position: 20th of the 23 allocated seats (commit order and board-done order identical); 20th of 25 commits in the first-parent chain | 2026-12-12T11:44:27Z | 103 s after the first allocated done (11:42:44Z) | B+G-derived: allocation times + `git log --first-parent` |
| E7 | Artifact survives unchanged at HEAD: same blob 0de0be0, `git diff 94a6ff2:<path> HEAD:<path>` empty | 2026-12-12T16:17:08Z | 16344 s (4 h 32 min 24 s) after E4; 16187 s after E5 | G: `git cat-file`/`git diff` this session |
| E8 | Leader probe freeze: OPEN=0 for git45 | 2026-12-12T11:46:38Z | 131 s after E5; 394 s after E4 | B: fill23 brief intent |
| E9 | This row t_261212114932166abf filed (the refill, id-stamped) | 2026-12-12T11:49:32Z | 174 s after E8; 305 s after E5 | D: this row id; deltas vs B clocks |
| E10 | Study freeze: repo HEAD a578f34 (`SL-GOAL study git7-wave196-landing-1212 [fill1]`), `date -u` | 2026-12-12T16:17:08Z | 16344 s after E4; 16187 s after E5 | G: `git show -s HEAD` + `date -u` this session |

n/p = not present in this clone. Derived legs (recomputed this round,
stdlib `datetime`, 2026-12-12):

- Filed->squash 3961 s = 66 min 1 s; squash->board 223 s = 3 min 43 s;
  filed->board 4184 s = 69 min 44 s. The pre-squash leg is 94.67% of
  filed->board; the squash->board leg is 5.33%.
- Artifact-internal freeze (E2) -> squash 1464 s = 24 min 24 s;
  artifact freeze -> board 1687 s = 28 min 7 s.
- Board->probe 131 s; probe->this-row filing 174 s (D vs B);
  this-row filing->board done 305 s; first allocated done -> this row's
  done 103 s.
- READY->LANDED: the READY instant is absent (E3), so no exact value
  exists in this clone. The artifact's final content cannot predate its
  own 11:16:20Z freeze (E2), and the branch must be READY before the
  squash (G-code), so the honest bracket is
  **223 s < READY->board LANDED <= 1687 s** (lower bound = squash->board,
  upper bound = artifact-freeze->board). Quoting 223 s as "READY wait"
  would invent the READY instant and understate the wait by the whole
  invisible READY->squash leg.
- First-try verdict: **first-try at the git-visible level, not
  first-try-proven.** `git log --all --grep=t_261212103443d06ec0`
  returns exactly one commit (E4) and no FIX-shaped or rebase commit for
  this row exists in this clone; named FIX rounds = 0. A hub-side FIX
  that left no commit would be invisible here, so "no FIX" is an
  evidence statement, not a hub fact.
- Brief-404/mirror verdict: **none named for this row; lag therefore
  unmeasurable, not zero.** The same brief labels the fill16 BURST-404
  hold (fill16b/fill5b cohorts) and the git15 FIX, but git45's allocation
  carries no such label, the brief was readable this run, and no
  in-clone artifact names a mirror wait for t_261212103443d06ec0.

## Squash verification (done here, not taken from the brief)

- Subject names seat + row id; stat is exactly one file
  (`studies/git45-pool-health-needs-lead-1212.md`, 245 insertions, 0
  deletions, blob 0de0be0997334db5ac5e508312e3427cbeda1e22, parent
  7886534505b8eefe8b4fa49fd93151fe983a0b8a = git40's wave175 squash, so
  git45 landed between git40 and git4 in one contiguous first-parent
  chain; allocated positions 19 and 20, chain positions 20 and 21).
- Blob identity: the squash tree carries the study as blob 0de0be0; that
  same blob is still at HEAD (`git rev-parse HEAD:studies/git45-pool-health-needs-lead-1212.md`
  = 0de0be0997334db5ac5e508312e3427cbeda1e22; `git diff` empty). Unlike
  git10's plan doc, this artifact was never consumed: it is the study a
  later seat can read. Equivalence rests on squash-to-main byte identity;
  the READY branch object is absent (233 refs, no hit), so no
  READY-tree -> squash-tree diff is possible here and none is claimed.
- Content: the study answers one question (needs_lead Y/N history and
  current N for the 7 HELP-blocked rows plus the git4 flip), and its own
  READY line names branch `burst/t_261212103443d06ec0` with "sha and
  CHECK output in the row note for this commit". That is an artifact-side
  READY record, not the board note; the board instants remain absent.

## The landed artifact's fate (this row's product, measured)

| # | Event | At-time (G) | Delta |
|---|---|---|---|
| A1 | Study written by the subject squash (245 lines, blob 0de0be0) | 2026-12-12T11:40:44Z | 0 |
| A2 | Artifact still at HEAD, byte-identical | 2026-12-12T16:17:08Z | 16344 s = 4 h 32 min 24 s after A1 |
| A3 | Only commit touching the path across all refs | 2026-12-12T11:40:44Z | one commit total (`git log --all --name-status -- <path>`) |
| A4 | Later study writes of the same slug | none at freeze | 0 rewrites |

This is the healthy contrast to the two SL-PLAN rows in the same cohort:
git10's `docs/next_rows/C-restart-midturn-wait-for-open-turn.md` lived
304 s on main and was consumed by the Feed, while git45's study still
stands. A study's value is that it stays readable; a plan's value is that
it is consumed. Grading both by the same "landed" stamp hides that
difference.

## Cohort batch table — the 23 allocated wave175 flips

Commit times are G (`git log --first-parent`, committer UTC); done times
are B (fill23 allocation). The 25-commit chain spans
2026-12-12T11:39:53Z-11:40:53Z = 60 s; allocated done span
2026-12-12T11:42:44Z-11:44:47Z = 123 s. Order is identical in both clocks
for all 23 allocated rows (derived). Two commits in the chain are not
allocated rows and carry no brief done stamp: git1
`SL-A A-c12-free-model-price` (11:40:23Z) and git4 `SL-F C13`
(11:40:46Z) — excluded from the band, so no n=25 latency band is claimed.

| Alloc pos | Seat | Commit (G, UTC) | Board done (B) | commit->done | Row id |
|---|---|---|---|---|---|
| 1 | git19 | 2026-12-12T11:39:53Z | 2026-12-12T11:42:44Z | 171 s | t_261212103359c01fdf |
| 2 | git29 | 2026-12-12T11:39:57Z | 2026-12-12T11:42:56Z | 179 s | t_26121210341626cd01 |
| 3 | git35 | 2026-12-12T11:40:00Z | 2026-12-12T11:43:08Z | 188 s | t_2612121034266ea35e |
| 4 | git33 | 2026-12-12T11:40:02Z | 2026-12-12T11:43:13Z | 191 s | t_261212103423e2056e |
| 5 | git31 | 2026-12-12T11:40:05Z | 2026-12-12T11:43:16Z | 191 s | t_261212103419fa05e9 |
| 6 | git27 | 2026-12-12T11:40:08Z | 2026-12-12T11:43:19Z | 191 s | t_261212103413e61a53 |
| 7 | git46 | 2026-12-12T11:40:10Z | 2026-12-12T11:43:21Z | 191 s | t_261212103444077f9c |
| 8 | git34 | 2026-12-12T11:40:13Z | 2026-12-12T11:43:27Z | 194 s | t_261212103424e948d1 |
| 9 | git32 | 2026-12-12T11:40:16Z | 2026-12-12T11:43:29Z | 193 s | t_2612121034215e3374 |
| 10 | git36 | 2026-12-12T11:40:18Z | 2026-12-12T11:43:32Z | 194 s | t_261212103428cb512b |
| 11 | git37 | 2026-12-12T11:40:21Z | 2026-12-12T11:43:35Z | 194 s | t_26121210342926f3bf |
| 12 | git44 | 2026-12-12T11:40:26Z | 2026-12-12T11:43:40Z | 194 s | t_2612121034413eb0bf |
| 13 | git10 | 2026-12-12T11:40:29Z | 2026-12-12T11:43:43Z | 194 s | t_261212095457903338 |
| 14 | git50 | 2026-12-12T11:40:31Z | 2026-12-12T11:43:46Z | 195 s | t_2612121034518617b8 |
| 15 | git41 | 2026-12-12T11:40:33Z | 2026-12-12T11:43:56Z | 203 s | t_261212103436a3a7ed |
| 16 | git48 | 2026-12-12T11:40:35Z | 2026-12-12T11:44:02Z | 207 s | t_2612121034476dd1b5 |
| 17 | git49 | 2026-12-12T11:40:38Z | 2026-12-12T11:44:13Z | 215 s | t_2612121034496c1985 |
| 18 | git47 | 2026-12-12T11:40:40Z | 2026-12-12T11:44:17Z | 217 s | t_2612121034467dea3c |
| 19 | git40 | 2026-12-12T11:40:42Z | 2026-12-12T11:44:23Z | 221 s | t_261212103435013f15 |
| 20 | **git45** | **2026-12-12T11:40:44Z** | **2026-12-12T11:44:27Z** | **223 s** | **t_261212103443d06ec0** |
| 21 | git8 | 2026-12-12T11:40:48Z | 2026-12-12T11:44:34Z | 226 s | t_2612120954577e11ca |
| 22 | git5 | 2026-12-12T11:40:51Z | 2026-12-12T11:44:42Z | 231 s | t_26121210334933ef4a |
| 23 | git7 | 2026-12-12T11:40:53Z | 2026-12-12T11:44:47Z | 234 s | t_2612120954462ca3e0 |

Band (n=23, computed this round): min 171 s, max 234 s, median 194 s,
mean 201.61 s. My row's 223 s sits 29 s above the median and 20 s below
the max; four seats share the 194 s median (git34, git36, git37, git44).
Read: the band is a batch cadence (~3 min after a 60 s squash run), not
per-row lander work, and commit->done rises with commit position (171 s
at position 1 to 234 s at position 25, one 1 s inversion at position 9),
i.e. with the queue depth in front of each row, not with any seat's own
recovery speed.

Cohort composition (G, commit subjects): 20 `SL-GOAL study
<seat>-pool-health-1212 [fill38]` rows + git8 `SL-PLAN round 35
(areas I)` + git10 `SL-PLAN round 35 (areas C D)` + git7
`SL-X I-s07` = 23. git45 is one of the 20 study rows, and its artifact is
still at HEAD while the two plan docs were consumed.

## Freeze state at 2026-12-12T16:17:08Z (this study's freeze)

- **8 READY rows (B at 11:46:38Z):** the seats git2/git3/git6/git9/
  git11/git39/git42/git43. The brief's READY row ids are not in the
  clone. Measured here (G, `git log --all --grep="burst agent <seat>"`),
  each of those eight seats has at least one commit on main after the
  probe, in the brief's seat order: git2 13:40:06Z, git3 11:55:24Z,
  git6 11:55:18Z, git9 14:06:34Z, git11 13:55:01Z, git39 11:55:12Z,
  git42 11:55:32Z, git43 13:41:33Z. That is seat activity after the
  freeze, not a verdict on the eight READY rows themselves; the two are
  not conflated.
- **7 HELP-blocked rows (B at 11:46:38Z):** still blocked at that
  freeze; the brief names git29 and git41 among the zeroed seats with
  separate blocked rows, and git45 is not named, so no blocked row is
  conflated with this subject row on this seat.
- **git15 FIX round-1 in flight (B, 11:39:51Z, files outside FILES):**
  evidence only, not this row.
- **Scoped landed >=793 (B, cycle175, at the 11:46:38Z freeze).**
- **Repo HEAD at the study freeze:** a578f34023ba421cca43e5c79c38cc1c837dca77,
  committer 2026-12-12T15:40:04Z (G).

## Findings

**F1 — A study row's done stamp marks a readable artifact, and this one
is still readable.** Board done for the subject row is
2026-12-12T11:44:27Z (E5); the artifact it landed is byte-identical at
HEAD 4 h 32 min later (E7/A2). Unlike the two SL-PLAN rows in the same
cohort (git10's doc lived 304 s and was consumed by the Feed), this
study's value persists. Any wave metric that treats all 23 "landed"
stamps as one kind of delivery mixes a durable study with a consumable
plan; they are different products with different fates.

**F2 — Board done times in a batch wave are cadence, not lander work.**
commit->done runs 171-234 s across all 23 allocated rows while the
squashes span 60 s, and the lag rises with commit position (one 1 s
inversion). My row's 223 s is 29 s above the wave median. Ranking seats,
or claiming lander speed, from these done times ranks the batch clock.

**F3 — READY->LANDED is bounded, not measured, for this row.**
G-code proves a SEEN+READY existed before the squash
(`land_gate.py:126-147`); neither the instant nor the READY sha is in the
clone. The artifact's own 11:16:20Z freeze (E2) tightens the upper bound
below the filing-time bound git10 had to use, so READY->board is
**223 s < x <= 1687 s** (E4/E5). The instrument defect is named, not
worked around: `burst/supervisor.py:102-106` `notes_of` keeps `by` and
`note` and drops the board's own `at`, and `superleader/fleet_aging.py:215`
`_note_time` keeps the newest note time only — so no clone-side reader
can produce a per-note instant for this row.

**F4 — First-try-visible; mirror lag absent-not-zero.** Exactly one
commit across all refs names the subject row id and none is FIX-shaped;
the brief allocation names no FIX round and no brief-404 leg for git45.
The honest verdicts are "first-try at the git-visible level" and "lag
unmeasurable", never "first-try proven" and never "lag 0".

**F5 — A study that stays on main is a reusable input, so its own
quality matters after the landing.** This artifact is the only write of
its slug across all refs (A3/A4) and stays at HEAD (E7). Its own DATA
line names HEAD 9590ec7 and a 11:16:20Z freeze; the commit landed 24 min
24 s later (E2/E4). That gap is the queue between "content frozen" and
"squash on main", and it is the part a READY->LANDED metric must not
fold back into the squash->board leg.

**F6 — Honest negatives.** (a) Claim/SEEN/READY instants, READY sha/by,
FIX texts and any mirror wait are absent from this clone (E3); every leg
touching them is bounded or named absent. (b) The subject branch object
is absent (233 refs, measured), so no READY->squash tree diff is
possible. (c) The artifact survives at HEAD, so there is no plan-lifecycle
delete to report here (contrast git10). (d) The two non-allocated commits
in the chain are excluded from the latency band rather than padded into
n=25. (e) No test pins this study file (measured), so no pin test was
weakened or skipped for this row.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's fill23 brief (t_261212114932166abf, git45 allocation done 11:44:27Z + wave/probe/READY/HELP freeze snapshot + fill16/git15 notes) | 2026-12-12 | method (2y) | E5/E6/E8; freeze state; F1/F4 |
| S2 | tool: squash 94a6ff2 measured with `git show` / `git log --first-parent` / `git log --all --grep` / `git for-each-ref` / `git rev-parse` in this worktree | 2026-12-12 | tool (60d) | E4/E6; squash verification |
| S3 | tool: the landed artifact itself, `studies/git45-pool-health-needs-lead-1212.md` at 94a6ff2 and at HEAD (245 lines, blob 0de0be0, empty `git diff`) | 2026-12-12 | tool (60d) | E2/E7; A1-A4; F1/F5 |
| S4 | tool: `superleader/land_gate.py` decide gate (SEEN before READY, no FIX after, READY names head) | 2026-12-12 | tool (60d) | E3 existence bound; F3 |
| S5 | tool: `burst/supervisor.py` `notes_of` (drops `at`) and `superleader/fleet_aging.py` `_note_time` (newest only) | 2026-12-12 | tool (60d) | F3 instrument defect |
| S6 | tool: sibling wave175 studies cross-check — `studies/git7-wave175-landing-1212.md`, `studies/git36-wave175-landing-1212.md`, `studies/git31-wave175-landing-1212.md`, `studies/git29-wave175-landing-1212.md` (all quote git45's row as 11:40:44Z `94a6ff23`, 11:44:27Z, 223 s) | 2026-12-12 | tool (60d) | Cohort cross-check; READY->LANDED bracket form; F2 |
| S7 | tool: `studies/git10-wave175-landing-1212.md` (the SL-PLAN contrast: its doc lived 304 s and was consumed; 25-commit chain, band) | 2026-12-12 | tool (60d) | F1; cohort composition; A-section contrast |
| S8 | tool: `tools/study_freshness_check.py` (60d tool / 2y method thresholds, reference-date rule) | 2026-12-12 (in tree) | tool (60d) | Source classification; CHECK section |
| S9 | tool: exam-case ledger `evals/cases/README.md` and `evals/cases/c12-done-no-evidence.json` (the "no check output, no done" failure this study's CHECK section answers) | 2026-12-12 | tool (60d) | F6; CHECK discipline |

In-threshold dated sources: S1-S9 = 9 (>=5 required), all dated
2026-12-12 and inside the 60-day tool threshold at the 2026-12-12
reference.

## Proven math (any age, not counted above)

- Arithmetic: filed->squash 3961 s = 11:40:44 - 10:34:43 = 66 min 1 s;
  squash->board 223 s; filed->board 4184 s = 69 min 44 s;
  artifact freeze->squash 1464 s = 24 min 24 s; artifact
  freeze->board 1687 s = 28 min 7 s; survival 16344 s = 4 h 32 min 24 s;
  board->probe 131 s; probe->refill 174 s.
- Little's law: one lander pass serving 23 READY rows makes each row's
  commit->done time grow with the queue ahead of it; the measured
  171->234 s rise across commit positions (one 1 s inversion) is that
  queue, and the median 194 s is a property of the pass, not of git45.
- Rule of three: with one wave175 batch (n=23, one pass) no rate is
  stated; the band is an observation on this batch, not a distribution.
- Median vs mean on 23 sorted lags: median 194 s, mean 201.61 s
  (mean pulled up by the 203-234 s tail) — a seat's rank by mean would
  differ from its rank by median, which is why the median is quoted.
- Byte-identity: equal blob ids at squash and HEAD plus an empty
  `git diff` is the proof the artifact did not change; a file's presence
  alone is not.

## Ranked conclusion (first = do first)

1. **R1 — Grade a study row by a readable artifact at HEAD, a plan row by
   its consuming landing.** This row's artifact is byte-identical at HEAD
   4 h 32 min after the squash (E7), while git10's plan doc in the same
   cohort lived 304 s and was consumed (S7). Either the wave metric
   splits study rows from plan rows, or it measures only commit->done and
   says so; one "landed" count for both mislabels 3 of these 23 seats
   (git8, git10, and any plan that follows them).
2. **R2 — Record READY at/by/sha (and SEEN) in a clone-visible artifact
   so READY->LANDED is measured, not bounded.** For this row it is only
   223 s < x <= 1687 s (F3) because `notes_of` drops `at`
   (`burst/supervisor.py:102-106`). Keep `at` in the note reader and add a
   first-note-per-family reducer beside `_note_time`
   (`superleader/fleet_aging.py:215`). The artifact's own embedded freeze
   is better than nothing; a board field is better than both.
3. **R3 — Read a batch wave's done times as cadence, never as seat
   speed.** The band is 171-234 s while the squashes span 60 s, and the
   lag rises with commit position (F2). Ranking seats or lander speed on
   these numbers ranks the batch clock; the 223 s on git45 is a position
   in that queue, not a property of git45.
4. **R4 — Keep the freeze clock that produced a study inside the study.**
   This artifact's DATA line names HEAD 9590ec7 and 11:16:20Z; the squash
   came 1464 s later (E2/E4). That embedded clock is what let this audit
   tighten the READY upper bound from the filing-time bound to 1687 s.
   A study that records its own measurement clock is auditable later; one
   that only dates itself is not.
5. **R5 — Treat "no FIX" as a git-visible verdict, and a missing mirror
   label as unmeasurable, not zero.** Exactly one commit names the row and
   none is FIX-shaped; the brief names no 404 leg for git45 (F4). A
   hub-side FIX that left no commit is invisible here, so the honest
   labels are "first-try-visible" and "lag unmeasurable".
6. **R6 — Keep B and G clocks in separate labelled columns.** The
   commit->done, filed->squash and freeze->squash legs above come from
   different clocks; a single merged timestamp would invent precision the
   clone does not have (F3/F5).

## FILES

- studies/git45-wave175-landing-1212.md (new; only file in the committed diff)

## CHECK output (measured, not claimed)

Checker sub-agent run, 2026-12-12, in this worktree:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave175-landing-1212.md`
  -> recorded in the row note for this commit (>= 5 required by done-when 1).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-12 studies/git45-wave175-landing-1212.md`
  -> recorded in the row note for this commit (exit 0 required).
- Full suite: `python3 -m pytest -q` -> recorded in the row note for this commit
  (exit 0; this row adds no code).
- Working tree at commit time: `git status --short` = ` M opencode.json`
  (pre-existing unstaged harness edit, not this row's work) plus the one
  new untracked `studies/git45-wave175-landing-1212.md`; this commit
  stages that one path only, so the committed diff lists exactly one
  file (done-when 2).

READY burst/t_261212114932166abf studies/git45-wave175-landing-1212.md;
sha and CHECK output in the row note for this commit; branch pushed
by the supervisor.
