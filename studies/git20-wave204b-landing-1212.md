# Wave-204b landing at 16:59:00Z: git20's fill12 study row `t_2612121436534127a1` — squash `00bf1f2` is 9th of 12 git commits, the row's own payload froze at 16:28:49Z and reached the hub 30m11s later, while the lander's own leg took 177s

Slug: `studies/git20-wave204b-landing-1212.md` · Study date: 2026-12-12 · Seat: git20 ·
This row: `t_26121217034934ff8b` (SL-GOAL fill5 / cycle-204b replacement, filed
2026-12-12T17:03:49Z by row-id decode) ·
Subject row: `t_2612121436534127a1` (git20, SL-GOAL study fill12 / cycle-191 replacement;
hub LANDED 2026-12-12T16:59:00Z per this row's brief; landed squash
`00bf1f2e2dd9e7deb5b42a8ac3a1d3fd9d50b0bd`).

FILES: `studies/git20-wave204b-landing-1212.md` (new; the only file this row adds).

Freeze times, each stated on the line that uses it, never smoothed: wave-2 hub window
2026-12-12T16:58:30Z–16:59:10Z (tier B, this row's brief) and the subject's relayed flip
2026-12-12T16:59:00Z (tier B, brief); leader recount at 2026-12-12T17:01Z (tier B, brief,
minute precision only, no seconds); git-measured subject commit 2026-12-12T16:56:03Z and
the 12-commit wave-2 burst 2026-12-12T16:55:00Z–16:56:19Z (tier M, read in this clone,
converted from `-05:00`); the subject payload's self-stated content freeze
2026-12-12T16:28:49Z (tier F, quoted from the landed file, not an independent clock); repo
freeze in this worktree HEAD `1e04f00098d9a48c3425fa082a5c8f1c335973d5` = local `main` =
`origin/main`, 0 ahead / 0 behind (committer 2026-12-12T18:40:28Z, converted from
`-05:00`); wall-clock freeze of this study 2026-12-12T19:07:37Z UTC (`date -u`, measured
this session). The board is not in this clone (`.gitignore:8` excludes `.superleader/`), so
no board clock is recomputed here and no hub-side second is invented.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit: model/MCP/subagent config, no secret literal,
`git diff --stat` = 1 insertion / 1 deletion). It is not this row's work, stays unstaged,
and is never committed by this row; the commit adds this study file by explicit path,
never `git add -A` (in-tree precedent `studies/git27-wave204-landing-1212.md`, 2026-12-12).

Stand-down (Done-when 0), measured 2026-12-12 in this clone before writing:
`test -e studies/git20-wave204b-landing-1212.md` -> absent; `ls studies/ | grep -c
wave204b` -> 0; `git log --all -- studies/git20-wave204b-landing-1212.md` -> 0 commits.
No sibling row landed this slug first, so nothing is stood down.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git20's just-landed row `t_2612121436534127a1` — the fill12 study
  row that flipped in the 2026-12-12T16:58:30Z–16:59:10Z wave — on labelled clocks: its
  note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency as far as evidence bounds it, first-try vs FIX rounds, the 12-commit wave-2
  group and the subject's position in it, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Deliverable: this one studies file only.
- **BEST:** extend the same-seat and same-wave landed precedents instead of rebuilding
  the method: `studies/git20-wave191-landing-1212.md` is the subject payload itself (the
  row's own E-table, labelled clocks, bound-only READY->LANDED); `studies/git27-wave204-
  landing-1212.md` (2026-12-12) already enumerates the 21-commit two-wave group and the
  wave-2 commit burst, so its counts are reused as a cross-check; `studies/git15-wave178-
  landing-1212.md` and `studies/git19-wave192-landing-1212.md` (2026-12-12) land in the
  same wave and carry their own content-freeze stamps, giving independent corroboration
  of the finished->commit wait. The gap only this file fills: the subject is a
  **study-of-a-landing** whose landed artifact is a 418-line audit, it sat finished for
  27m14s before the lander's first commit while the lander's own leg was 177s, and the
  reason no READY second exists is measured in code (the board is gitignored and
  `notes_of` drops the event `at`). No prior git20 file measures a finished-artifact wait
  on its own row.
- **DATA:** measured 2026-12-12 in this clone at HEAD `1e04f00` and wall freeze
  19:07:37Z. Subject `00bf1f2e2dd9e7deb5b42a8ac3a1d3fd9d50b0bd`: committer/author
  2026-12-12T16:56:03Z, parent `f4941285494550758fd6805e9d66c75ecb308ebf` (git16's
  SL-PLAN round-37 areas-I row), child `276d5b2` (git43), 1 file +418
  (`studies/git20-wave191-landing-1212.md`), blob
  `1a447813272d5f57876142b03fc65eb1424053c5` identical at the squash and at HEAD, path
  touched once, 0 later commits, ancestor of HEAD. Exactly one commit in the whole clone
  names the subject row. The payload's own line 6 names the same row id and its lines
  12-14 state the content freeze 16:28:49Z; its READY section (lines 414-418) names the
  branch `burst/t_2612121436534127a1` with no sha and no instant; no `burst/t_261212143653*`
  ref survives. Wave-2 is the linear 12-commit segment `625406c^..447b106`
  (`git rev-list --count` = 12), 16:55:00Z–16:56:19Z, 10 studies + 2 planner rows; the
  subject is 9th. Brief-relayed (tier B): the wave window, the five allocated done
  seconds, the 17:01Z recount OPEN=0 for the five seats, scoped landed >=882 (cycle 204),
  and the context rows. Board note instants are NIC; `notes_of` drops `at`
  (`burst/supervisor.py:102-106`).
- **PLAN:** (1) stand-down check and the brief CHECK red first; (2) evidence table with a
  provenance tier per cell; (3) replay the subject commit, parent, child, blob and path
  history; (4) chain arithmetic on disjoint clocks and a bound-only READY->LANDED; (5)
  replay the 12-commit wave-2 group and the 7 relayed hub seconds, testing order and lag;
  (6) classify the payload and the wave (study vs planner, audit vs behavior); (7) trace
  the prior identical recommendation (`keep at in notes_of`) across dated studies and code
  to see whether it shipped; (8) ranked conclusion, winner first; (9) have the reader and
  checker sub-agents run the brief CHECK, the freshness tool and the full suite, and record
  their output below.
- **DONE-10/10:** evidence table carrying the subject row id, a tier per timestamp, the
  LANDED sha and its freeze times; READY->LANDED reported only as a bound with its root
  cause measured in code; first-try verdict stated as a bounded negative; the 12-commit
  wave table with 7 relayed flips and order/lag arithmetic; the payload classed and the
  finished->commit wait measured; >=5 dated sources inside thresholds (freshness exit 0);
  ranked conclusion with the winner first; `git status` shows only this one studies file
  added by this row (the pre-existing `opencode.json` harness edit excluded); full
  `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git20's fill12 study row `t_2612121436534127a1` flipped done at
2026-12-12T16:59:00Z, 9th of the 12 git commits the lander squashed in
16:55:00Z–16:56:19Z and 5th of the 7 wave-2 flips whose hub seconds this cohort
relays, leaving the seat at OPEN=0 by the 17:01Z recount. This audit asks: which
chain legs are repo-provable for that row, what is its READY->LANDED latency (and
if it is only a bound, what are the endpoints and why), was the landing first-try,
what does the landed payload actually contain, and what is the one fleet rule this
row supports first?

The stamps force: the commit names the row in its subject, the payload's own header
names the same row id, and the blob is byte-identical at the squash and at HEAD, so
pairing and persistence are git-provable (F1); no READY instant, no READY sha and no
builder head survive, and the code that reads notes drops their `at`, so
READY->LANDED is a bound only (F2); the row is first-try-in-evidence — one commit,
one file, no FIX relayed (F3); the measured latency is build-and-queue-dominated,
not land-dominated — 78.76% of the filed->LANDED span precedes the content freeze,
19.16% is the finished->commit wait and 2.08% is the lander's leg (F4); the same
finished->commit wait (1198–1634s) repeats on two sibling studies in the same wave
while the lander's lags are 173–200s (F5); the payload is a 418-line study, not a
behavior change, and the wave's five allocated rows are three studies plus two
planner rows in a replacement-of-replacements chain (F6); and the one-line
`notes_of` timestamp fix this row needs has been recommended by dated studies since
2026-12-10 and is still unshipped at HEAD (F7). The ranked lesson follows F2 and F7:
ship the timestamp, then measure the queue.

## Evidence boundary (read before the tables)

- **Git-measured (label M)** — read from commit objects in this clone, 2026-12-12 at
  HEAD `1e04f00` = `main` = `origin/main`: the subject squash's sha, subject, parent,
  child, committer time, stats, blob and ancestry; the 12-commit wave-2 segment; every
  local and remote ref; the landed payload at the squash and at HEAD; the path history.
- **Payload self-stamp (label F)** — the landed file's own lines 12-14 state
  "wall-clock freeze 2026-12-12T16:28:49Z UTC (`date -u`, measured this session)". This
  is a claim inside the deliverable, not an independent clock; it is used only to
  tighten an upper bound and is labelled wherever used.
- **Brief-relayed (label B)** — this row's fill5 brief (row `t_26121217034934ff8b`):
  the wave window 2026-12-12T16:58:30Z–16:59:10Z, the five allocated seats' `done_at`
  seconds (subject 16:59:00Z), the 17:01Z recount OPEN=0 for the five seats, scoped
  landed >=882 (cycle 204), and the other-open-rows context. The two extra relayed
  wave-2 seconds (git32 16:58:37Z, git43 16:59:04Z) are quoted from
  `studies/git27-wave204-landing-1212.md:211-228` (2026-12-12), which relays them from
  its own fill10 brief; they stay tier B. No board file is in this clone.
- **Derived from the row id (label D)** — the first 12 digits as YYMMDDHHMMSS UTC:
  subject filed 2026-12-12T14:36:53Z; this row filed 2026-12-12T17:03:49Z. The encoding
  was validated 2026-12-11 at `tests/test_fill23_claim_to_land_1210.py:147-149`.
  Intervals are recomputed with stdlib `datetime` and labelled per leg.
- **Gate-coded (label C)** — `superleader/land_gate.py:110-159` requires a SEEN note
  before the newest READY, no FIX after it, and the READY naming the branch head. If the
  lander applied this gate, SEEN and READY notes existed before the squash; their
  instants are not in this clone.
- **Absent (named, never filled)** — the claim instant, the SEEN and READY note texts and
  instants, the READY sha, the builder branch head, any FIX note text, and any
  brief-404/mirror leg for this row. Each absence bounds a named claim; none is read as a
  measured zero. Every local `burst/t_261212*` ref in this worktree sits at HEAD
  `1e04f00` (M), and no ref names the subject row.

## Evidence table — subject-row chain (all UTC, 2026-12-12, clocks labelled)

| # | Event (artifact + at-time) | Tier | Delta (derived) | Source |
|---|---|---|---|---|
| E1 | Subject row `t_2612121436534127a1` filed (id-stamped) | D | 0 (origin) | row-id digits `261212143653` |
| E2 | Content freeze claimed by the landed payload ("wall-clock freeze 2026-12-12T16:28:49Z UTC") | F | 6716s after E1 | payload lines 12-14 |
| E3 | Claim / SEEN note instant | NIC | E1 <= claim <= E6; SEEN < READY | board not in clone; `.gitignore:8`; `notes_of` drops `at` (`burst/supervisor.py:102-106`) |
| E4 | READY note: form exists (branch + sha12) and the payload's READY section names `burst/t_2612121436534127a1` with no sha and no instant; the gate requires it to precede the squash and name its head | C + F | E2 <= READY <= E6 (if the self-stamp is trusted as content-frozen) | `superleader/ready_note.py:48-65`; `superleader/land_gate.py:110-159`; payload lines 414-418 |
| E5 | Builder branch head named by that READY | NIC | not reachable: `git for-each-ref \| grep 143653` -> none | M: refs this run |
| E6 | Landed squash `00bf1f2e2dd9e7deb5b42a8ac3a1d3fd9d50b0bd`, subject `SL-GOAL study git20-wave191-landing-1212 [fill12] (burst agent git20, row t_2612121436534127a1)`, author = committer = the lander bot identity (no seat name), parent `f494128`, 1 file +418, ancestor of HEAD | M | 8350s after E1 | `git show` / `git rev-parse` / `git merge-base` this run |
| E7 | Blob `1a447813272d5f57876142b03fc65eb1424053c5` at E6 and at HEAD; path touched once; 0 commits after E6 touch it | M | 0 (stable) | `git ls-tree` at `00bf1f2` and HEAD; `git rev-list --count` |
| E8 | Hub LANDED flip for the subject row (brief `done_at`) | B | 177s after E6; 8527s after E1 | fill5 allocation (git20) |
| E9 | Wave-2 hub window and the subject's position in it | B + D | subject 30s after window start, 10s before end | fill5 brief; `git27` study line 13 |
| E10 | Leader recount at 17:01Z: OPEN=0 for each of the five allocated seats | B | >=120s after E8 (measured against 17:01:00 as a floor; no seconds relayed) | fill5 brief intent |
| E11 | This replacement row `t_26121217034934ff8b` filed | D | >=169s after the 17:01:00 floor | row-id digits `261212170349` |
| E12 | Wave-2 git group: 12 commits, `625406c^..447b106`, 16:55:00Z–16:56:19Z; subject 9th | M | commit span 79s; 10 studies + 2 planner rows | `git rev-list`, `git log` this run |
| E13 | FIX rounds for the subject row | B/M negative | none relayed, none in clone | fill5 brief; one commit names the row |
| E14 | Planner companions `f494128` (git16, areas I) and `316dfb1` (git22, areas A B) | M | their three brief docs deleted by feeder `1fd5ca5` at 2026-12-12T17:00:48Z | `git show --stat`; `docs/next_rows/README.md:1-6` |
| E15 | Repo freeze in this worktree: HEAD `1e04f00` = `main` = `origin/main`, 0 commits ahead / 0 behind | M | committer 2026-12-12T18:40:28Z; wall clock 19:07:37Z | `git log -1`, `git rev-list --left-right`, `date -u` |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E1 row-id stamp) -> content freeze (E2, tier F) | 6716s (1h 51m 56s) | 78.76 % |
| Content freeze (E2) -> git squash (E6, tier M) | 1634s (27m 14s) | 19.16 % |
| Git squash (E6) -> hub LANDED (E8, tier B) | 177s (2m 57s) | 2.08 % |
| Filed -> LANDED (E1 -> E8) | 8527s (2h 22m 07s) | 100 % |

**READY->LANDED latency, honestly graded.** The READY second is NIC (E4), and the
reason is measured in code, not guessed: the hub keeps events as
`{'by', 'at', 'data': {'note'}}` but `notes_of` maps them to `{'by', 'note'}` and drops
`at` (`burst/supervisor.py:102-106`), while the board itself is gitignored
(`.gitignore:8`). The gate requires READY to name the branch head and precede the squash
(`land_gate.py:139-159`), so the strict bound is **177s <= READY->LANDED <= 8527s**.
If the payload's own content freeze is read as READY-or-earlier (E2 is <= the final
content and READY follows the branch commit), the upper bound tightens to **1811s**. No
point READY->LANDED number is printed for this row; any such sentence would invent a hub
second. The measured proxies are content-freeze->LANDED = 1811s and commit->LANDED =
177s, each labelled.

**Finished-artifact wait (E2 -> E6):** 1634s = 27m14s. This is the wait between the
payload's own stated finish and the lander's first commit of it. It cannot be split into
"READY posted late" vs "the lander drained late" from this clone; both are inside it and
their split is NIC. That unsplit wait is the subject of the ranked lesson.

## Wave position — 12 wave-2 commits against 7 relayed hub flips

Hub seconds are tier B (five from this row's fill5 brief; git32 and git43 from
`studies/git27-wave204-landing-1212.md:227-228`); git committer stamps are tier M
(`git log` this run, converted from `-05:00`); lags and gaps are tier D. The chain is
linear: `git rev-list --count 625406c^..447b106` = 12, each parent the previous commit,
and `625406c`'s parent is the feeder `762c766`.

| Pos (of 12) | Seat | Commit | Git committer (M) | Row | Hub LANDED (B) | commit->LANDED (s, D) | Payload (M) |
|---|---|---|---|---|---|---|---|
| 1 | git11 | `625406c` | 16:55:00Z | `t_26121214365018a8d9` | NIC | NIC | study git11-wave191 |
| 2 | git15 | `c819423` | 16:55:13Z | `t_261212122248f710d1` | 16:58:33Z | 200 | study git15-wave178 |
| 3 | git32 | `cee463e` | 16:55:19Z | `t_2612121348019393a8` | 16:58:37Z | 198 | study git32-wave186 |
| 4 | git19 | `6eefd2d` | 16:55:24Z | `t_261212145100a08b5d` | 16:58:40Z | 196 | study git19-wave192 |
| 5 | git21 | `a243bd9` | 16:55:36Z | `t_261212113803e0c9ae` | NIC | NIC | study git21-wave174 |
| 6 | git6 | `bc0c48d` | 16:55:43Z | `t_261212120209babea2` | NIC | NIC | study git6-wave176 |
| 7 | git1 | `45bd242` | 16:55:49Z | `t_261212143645f4eadb` | NIC | NIC | study git1-wave191 |
| 8 | git16 | `f494128` | 16:55:56Z | `t_261212151535750a40` | 16:58:55Z | 179 | SL-PLAN round 37 areas I |
| 9 | **git20 (subject)** | **`00bf1f2`** | **16:56:03Z** | **`t_2612121436534127a1`** | **16:59:00Z** | **177** | **study git20-wave191** |
| 10 | git43 | `276d5b2` | 16:56:09Z | `t_26121213480875c30c` | 16:59:04Z | 175 | study git43-wave186 |
| 11 | git22 | `316dfb1` | 16:56:14Z | `t_26121215153597d9c9` | 16:59:07Z | 173 | SL-PLAN round 37 areas A B |
| 12 | git9 | `447b106` | 16:56:19Z | `t_261212143648fe4513` | NIC | NIC | study git9-wave191 |

Computed 2026-12-12 (D on B hub seconds, M git stamps): the 7 relayed commit->LANDED
lags are {200, 198, 196, 179, 177, 175, 173}, median 179s, mean 185.4s, min 173s,
max 200s. Sorting the 7 by git committer gives exactly the hub LANDED order (positions
2, 3, 4, 8, 9, 10, 11), 7 of 7 matched by row id in the commit subjects, 0 inversions.
The 7 commits span 61s (16:55:13Z–16:56:14Z) while their 7 flips span 34s
(16:58:33Z–16:59:07Z), so the drain compresses the commit burst; the first relayed
flip is 3s after the window opens and the last is 3s before it closes. The subject's
177s sits 2s below the 7-row median and is the 5th of 7 relayed.

**Cross-check against the independently landed git27 study:** its wave-2 rows git32 and
git43 give 198s and 175s, identical to this table's arithmetic on the same commit and
hub stamps (S5). That agreement is arithmetic on shared stamps, not a second
measurement of the hub.

### Wave composition — 10 studies + 2 planner rows

Classed from commit subjects and stats (M, 2026-12-12):

- 10 of 12 are SL-GOAL study rows: git11, git15, git32, git19, git21, git6, git1, the
  subject git20, git43 and git9.
- 2 of 12 are SL-PLAN round-37 rows: `f494128` (git16, areas I, two brief docs) and
  `316dfb1` (git22, areas A B, one brief doc). Both docs were removed by feeder
  `1fd5ca5` at 17:00:48Z, so their landed content is absent from the HEAD tree by
  design (`docs/next_rows/README.md:1-6`, E14).
- The five rows this fill5 brief allocates are three studies (git15, git19, subject
  git20) and two planner rows (git16, git22). So "five studies for zeroed seats" names
  the deliverable of the five replacement rows, not the type of the five subject rows.

## What the landed payload contains

The subject squash changes exactly one file, `studies/git20-wave191-landing-1212.md`,
418 insertions (M, `git show --stat 00bf1f2`):

1. **A complete landing audit of an earlier row** — the wave-191 subject
   `t_26121214004918acb2` (a rule-14 reword squash `f7c85d5` at 14:25:12Z that flipped
   at 14:27:52Z), with its own evidence table, findings, 11 dated sources, proven math
   and ranked conclusion.
2. **Its own READY section** — branch `burst/t_2612121436534127a1`, no sha, no instant
   (payload lines 414-418, E4).
3. **No executable content** — no test, no code, no rule text. The landed change is
   documentation: a study. At HEAD it is byte-identical to the squash (E7) and no later
   commit touches the path, so it is stable, but its yield is a written lesson, not a
   behavior.

The payload's header line 6 names the subject row id `t_2612121436534127a1` and its line
2 declares the study date 2026-12-12, so row identity rests on two independent fields in
the artifact (commit subject + payload header), never on clock proximity.

## Findings

**F1 — Pairing and persistence are repo-provable; the squash is clean, but the grade
stops at PASS-ID.** `00bf1f2` is an ancestor of HEAD, names seat + row id in its subject,
adds only the allocated file, and its blob `1a447813` is identical at the squash and at
HEAD with zero later commits on the path (E6, E7). There is exactly one commit naming the
row, authored and committed by the lander identity, so no builder head is reachable
(E5) and PASS-EQUIV (equivalence against the builder's head) is not gradeable. Identity
rests on the row id in the subject and the payload header, not on clock proximity.

**F2 — READY->LANDED has no computable second, and the root cause is in code, not in the
row.** The board is gitignored (`.gitignore:8`) and the reader that turns board events
into notes drops the event `at` (`burst/supervisor.py:102-106`), so even a board present
on disk would lose the note instant when read through this code. The gate proves SEEN
and READY existed before the squash (E4, C), but their instants and the READY sha are
NIC. The honest statement is **177s <= READY->LANDED <= 8527s**, tightened to 1811s only
if the payload's self-stamp is trusted (E2). This is the same bound-not-point discipline
the subject payload itself applied to its own audited row (`git20-wave191` F2), one
replacement generation later.

**F3 — First-try-in-evidence, not first-try-proven.** Exactly one commit in the whole
clone names the row, it is one single-file add over the wave's linear base, and the brief
relays no FIX for it (E6, E13). A board-side FIX between READY and the squash is not
excludable from this clone, so the verdict is "no FIX relayed and one squash", never "no
FIX". The brief-404/mirror question has the same grade: no such leg is relayed for this
row, so a lag is unmeasurable, never zero.

**F4 — The measured latency is build-and-queue-dominated, not land-dominated.** Of the
8527s filed->LANDED, 6716s (78.76%) precede the payload's own content freeze, 1634s
(19.16%) sit between that freeze and the lander's first commit, and only 177s (2.08%)
are the lander's commit->flip leg (D on E1/E2/E6/E8). The lander itself is fair and fast
on the 7 relayed rows: commit order equals flip order 7/7 with 0 inversions, lags
173–200s, and a 61s commit burst drains into a 34s flip burst (E12, wave table). If the
fleet wants rows to land sooner, the lever named by this row is upstream of the squash,
not the squash.

**F5 — The finished->commit wait repeats across the wave, but its split is NIC.** Three
study rows in this same wave carry their own content-freeze stamps and were committed
only much later: git15 froze at 16:34Z and committed at 16:55:13Z (<=1273s at minute
precision), git19 froze at 16:35:26Z and committed at 16:55:24Z (1198s), and the subject
froze at 16:28:49Z and committed at 16:56:03Z (1634s) (S6, S7, E2/E6). So a 20–27 minute
finished->commit wait is not specific to this row. But the subject finished earliest and
committed last of the three, so commit order is not finish order; the wait could be
READY-post/push delay, drain selection, or both, and this clone cannot split them. That
unsplit wait is why the first fix below is instrumentation, not a claim that the lander
idles.

**F6 — This is a replacement-of-replacements audit wave, and its payload is
documentation.** The subject is itself a fill12 replacement study of a wave-191 landing;
this row is a fill5 cycle-204b replacement study of that study's landing; wave-2 is 10
studies + 2 planner rows; and the subject's landed diff is one 418-line study file with
nothing executable (E12, payload section). Per GOAL-FIRST and C14, the landed count
(OPEN restored, every-seat >=1) is not gain by itself; the gain has to be a behavior or a
check that beats live. The subject's own ranked #1 was "put the FIRST-GO note inside the
deliverable" — a documentation habit, not a measured improvement. The recursion is the
finding: a wave of landing audits produces replacement landing audits, which a later wave
audits by row id again.

**F7 — The one-line fix this row needs is already recommended, dated, and still open.**
`studies/filing-claim-latency-1210.md` (2026-12-10) ranks "keep `at` in `notes_of`" at
2; three study pins dated 2026-12-11 carry the same first executable step
(`tests/test_own_mirror_chain_complete_1210.py:247,322`;
`tests/test_mirror_chain_durations_1210.py:265,330`;
`tests/test_fill23_claim_to_land_1210.py:338,354,447`); and a 2026-12-12 pool-health study
still records `notes_of` dropping `at` as a live defect
(`tests/test_git15_pool_health_runner_recovery_1212.py:91,141`). At HEAD
`burst/supervisor.py:102-106` still drops it (M, file last touched 2026-12-12). So the
bound in F2 is not a new discovery; it is a recurring cost of not shipping a one-line
change. Every replacement study in this family re-derives the same bound.

**F8 — Honest negatives.** (a) Claim/SEEN/READY/FIX instants and texts, the READY sha,
the builder head and any mirror leg are NIC (E3, E4, E5, E13); each bounds a named claim
and none is read as zero. (b) 5 of the 12 wave-2 hub seconds are unrelayed and are marked
NIC, never borrowed from the git clock. (c) The 17:01Z recount is minute precision; only
a >=120s floor is computed against 17:01:00, never a second. (d) The content freeze is a
payload self-stamp (F), used only for a tighter upper bound. (e) The cohort context —
scoped landed >=882, BURST mirror-404 claimed-stuck, HELP7-released 7 todo unclaimed — is
brief-relayed only and is quoted as context, not as this row's chain.

## Sources (dated; reference date 2026-12-12)

Tiers and age classes per `tools/study_freshness_check.py:4-8,73-96` (tool/model 60 d;
method 2 calendar years). All sources below are dated inside the 60-day tool window at
the 2026-12-12 reference.

| # | Source | Date | Identifier | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill5 brief (row `t_26121217034934ff8b`): wave window 16:58:30Z–16:59:10Z, five done seconds incl. subject 16:59:00Z, 17:01Z recount OPEN=0, scoped landed >=882, context rows | 2026-12-12 | fill5 allocation | tool (60 d) | E8, E9, E10; F2, F3, F8 |
| S2 | Subject commit replay: sha, subject, parent, child, committer, stats, blob, ancestry, refs | 2026-12-12 | `00bf1f2e2dd9e7deb5b42a8ac3a1d3fd9d50b0bd` (`git show`/`rev-parse`/`ls-tree`/`merge-base`) | tool (60 d) | E5, E6, E7, E15; F1 |
| S3 | Landed payload: header row id, self-stamped content freeze 16:28:49Z, READY section, 418 lines | 2026-12-12 | `studies/git20-wave191-landing-1212.md:6,12-14,414-418` | tool (60 d) | E2, E4; F2, F4, F6 |
| S4 | Wave-2 git segment replay: 12 linear commits, subjects, row ids, payloads | 2026-12-12 | `625406c^..447b106` (`git rev-list --count`, `git log`) | tool (60 d) | E12; wave table; F3, F6 |
| S5 | Prior wave-204 audit: two relayed wave-2 hub seconds (git32 16:58:37Z, git43 16:59:04Z) and the wave-2 window | 2026-12-12 | `studies/git27-wave204-landing-1212.md:13,211-228` | tool (60 d) | wave table cross-check; F4 |
| S6 | Same-wave study with its own content freeze 16:34Z | 2026-12-12 | `studies/git15-wave178-landing-1212.md:32-39,68` | tool (60 d) | F5 |
| S7 | Same-wave study with its own content freeze 16:35:26Z | 2026-12-12 | `studies/git19-wave192-landing-1212.md:28,47` | tool (60 d) | F5 |
| S8 | Landing gate: SEEN before READY, no FIX after, READY names the branch head | 2026-12-09 | `superleader/land_gate.py:110-159` | tool (60 d) | E3, E4; F2, F3 |
| S9 | READY note format: branch + sha12, malformed sha rejected | 2026-12-08 | `superleader/ready_note.py:48-65` | tool (60 d) | E4; F2 |
| S10 | Note reader drops the event `at`; board events carry it | 2026-12-12 | `burst/supervisor.py:102-106` | tool (60 d) | E3, E4; F2, F7 |
| S11 | Row-id filing decode YYMMDDHHMMSS UTC (validated) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-149` | tool (60 d) | E1, E11 |
| S12 | Prior study ranking "keep `at` in `notes_of`" (rank 2) | 2026-12-10 | `studies/filing-claim-latency-1210.md:34,158,183,196,258` | tool (60 d) | F7 |
| S13 | Prior study pin with the same first executable step (rank 1 winner) | 2026-12-11 | `tests/test_own_mirror_chain_complete_1210.py:247,322` | tool (60 d) | F7 |
| S14 | Prior study pin with the same first executable step | 2026-12-11 | `tests/test_mirror_chain_durations_1210.py:265,330` | tool (60 d) | F7 |
| S15 | Feeder contract: planner briefs are removed after the branch lands | 2026-12-06 | `docs/next_rows/README.md:1-6` | tool (60 d) | E14; wave composition |
| S16 | Freshness rule: tool 60 d, method 2 y, reference from the Study date line | 2026-12-10 | `tools/study_freshness_check.py:4-8,73-96` | tool (60 d) | source classing; CHECK |

In-threshold dated sources: S1–S16 = 16 (>= 5 required), all dated inside the 60-day
tool threshold at the 2026-12-12 reference. The earlier pool-health pin that records the
same defect (`tests/test_git15_pool_health_runner_recovery_1212.py:91,141`, 2026-12-12)
is cited in F7 under S14's family and adds no separate claim.

## Proven math (any age, not counted above)

- Arithmetic (stdlib `datetime`, 2026-12-12): 14:36:53 -> 16:28:49 = 6716s;
  16:28:49 -> 16:56:03 = 1634s; 16:56:03 -> 16:59:00 = 177s; 14:36:53 -> 16:59:00 =
  8527s; 16:59:00 -> 17:01:00 = 120s; 17:01:00 -> 17:03:49 = 169s;
  16:34:00 -> 16:55:13 = 1273s; 16:35:26 -> 16:55:24 = 1198s.
- Leg shares: 6716/8527 = 78.76%; 1634/8527 = 19.16%; 177/8527 = 2.08% (sum 100%).
  The finished->commit wait is 1634/177 = 9.2x the lander's leg.
- Wave lags: {200, 198, 196, 179, 177, 175, 173}; median 179; mean 1298/7 = 185.43;
  min 173; max 200 (7 relayed rows).
- Wave spans: 7 relayed commits span 61s (16:55:13Z–16:56:14Z); their 7 flips span 34s
  (16:58:33Z–16:59:07Z). All 12 commits span 79s (16:55:00Z–16:56:19Z).
- Order test: sorting the 7 paired rows by git committer gives the hub order with 0
  inversions; equality of two total orders paired by row id.
- Rule of three: one row (n=1) supports no rate claim. The 177s and the 7-row median are
  observations on this wave, corroborated in method (not in value) by S5–S7.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (1–5, 5 best): **CLOCK** keeps git, hub and self-stamp
clocks separate and named; **EVID** is decidable from row-id keyed stamps and files
already in the repo; **COST** is rows/cycles saved on the next replacement study;
**REUSE** uses existing code, events and tests and builds no new module.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. **Ship the timestamped note reader:** keep `at` in `notes_of` (`burst/supervisor.py:102-106`) plus a test; then report READY->commit and READY->LANDED as point values and split the 1634s finished->commit wait into READY-post vs drain (winner) | 5 | 5 | 5 | 5 | **20** |
| 2 | B. **Keep the audit method:** pair commits to flips by row id; report commit->LANDED as a point and READY->LANDED only as a bound; verify the payload by blob at the squash and at HEAD; mark unrelayed flips NIC | 5 | 5 | 4 | 4 | **18** |
| 3 | C. **Route the next replacement row to a measured leg, not another audit:** make each replacement study's winner an executable row (or apply it) before filing the next study of the same family; count the behavior/check it changes, never the landed count | 4 | 4 | 4 | 4 | **16** |
| 4 | D. REJECTED: quote a point READY->LANDED number, call the landing first-try-proven, treat the 17:01Z minute recount as second-precise, or name the lander as the bottleneck (its leg is 2.08% of the span) | 1 | 1 | 2 | 1 | **5** |

**Winner: A.** F2, F4 and F7 decide it. This row cannot compute the metric the brief
asks for (READY->LANDED) for a one-line reason that is in the tree: the board events
already carry `at`, and `notes_of` throws it away. The same fix has been ranked or named
by dated studies since 2026-12-10 (S12–S14) and is still open at HEAD (S10); meanwhile
the finished->commit wait (1634s) is 9.2x the lander's leg (177s), so the next
improvement belongs in that wait, and it cannot be split until the timestamp survives.
A costs one line and one test, uses data already on the board, and turns every future
replacement study from a bound into a point. B is the method this study just ran and
should stay the default while A does not exist. C is the gain discipline that stops the
replacement-of-replacements loop from counting ships instead of behavior (F6), but it
needs A's measurement to show which leg it should target. D is refuted by F1–F4.

### First executable step (follow-up builder row)

In `burst/supervisor.py`, change `notes_of` to carry the event `at` it documents —
`{'by': e.get('by'), 'at': e.get('at'), 'note': ...}` — leaving the
`or list(row.get('notes'))` fallback intact, and add one test: a row whose event has
`at` comes back with that `at`, and `land_gate.decide` returns the same verdict on the
note list as before. Then, for each wave row, compute READY->commit and READY->LANDED as
point values, and print the finished->commit wait split into READY-post/push and drain.
Checks: the note test and the gate test pass; no point READY->LANDED is printed on rows
whose note lacks `at` (they stay bounds); the full suite stays green.

## FILES

- `studies/git20-wave204b-landing-1212.md` (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit, present before this
  row's first edit and left uncommitted per landed precedent
  `studies/git27-wave204-landing-1212.md` and `studies/git20-wave191-landing-1212.md`.

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave204b-landing-1212.md`
  -> `60` (exit 0; >= 5 required; grep counts matching lines, not occurrences).
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave204b-landing-1212.md --today 2026-12-12`
  -> `studies/git20-wave204b-landing-1212.md: dated=19 oldest=2026-12-06 reference=2026-12-12`
  (exit 0; no STALE line).
- Stand-down: `git log --all -- studies/git20-wave204b-landing-1212.md` -> 0 commits
  before this write (Done-when 0).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 135.59s`
  (exit 0; last line quoted verbatim, measured this session).
- `git status --porcelain`: ` M opencode.json` (pre-existing harness edit, not this
  row's work) and `?? studies/git20-wave204b-landing-1212.md` (this row's only added
  file).

## READY

READY burst/t_26121217034934ff8b — branch `burst/t_26121217034934ff8b`; the head sha is
the tip commit that adds only `studies/git20-wave204b-landing-1212.md`; CHECK output is
recorded above and repeated on the row note.
