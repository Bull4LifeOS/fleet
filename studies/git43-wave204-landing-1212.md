# The last flip of both wave-204 windows: git43's row t_26121213480875c30c — commit 276d5b2 at 2026-12-12T16:56:09Z, hub LANDED 16:59:04Z (175 s leg), the 12th row of a twelve-row seat lineage that self-audits at every link but two, re-shipped after a round-1 FIX over a GATES.md this brief never listed

Study date: 2026-12-12
Slug: `git43-wave204-landing-1212` · Seat: git43 · This row: t_26121217005717e83b (SL-GOAL fill10, cycle204 replacements) · Subject row: t_26121213480875c30c (git43, `SL-GOAL study git43-wave186-landing-1212` `[fill18]`; hub LANDED 2026-12-12T16:59:04Z per this brief; landed commit 276d5b24b98b521b947790717788104b5b5131d3, measured this run)

FILES: `studies/git43-wave204-landing-1212.md` (new; the only file this row adds or touches)

## The lead's FIX (burst_lander round 1), answered first — GATES.md

The lead's word on this row: `FIX: changed files outside the brief's FILES: GATES.md [burst_lander round 1]`.
This row's FILES is one new markdown file, so the FIX names a path the brief does not list. Measured in this
clone before writing (tier M, 2026-12-12):

- `git log --all -- GATES.md` -> 2 commits, the newest `4e8d65ff0c7e54003fc45e3e91c64cba8fe906fb`
  (committer 2026-12-12T18:54:14Z, subject `t_26121217005717e83b: the agent left these changes
  uncommitted`), +44 insertions creating `GATES.md`, parent `030eacfa6baa5e4884bae707c080c9df1c6fc391`.
  It is the tip of `refs/remotes/origin/burst/t_26121217005717e83b` and **not** an ancestor of this
  worktree's HEAD `1e04f00` (`git merge-base --is-ancestor 4e8d65f HEAD` exits 1).
- The content at `4e8d65f:GATES.md` is an unlazy-style gate file for **this same row**: it names the same
  subject row id, the same landed commit `276d5b2`, the same `16:59:04Z` second and the same CHECK
  thresholds this file carries below. So round 1 measured the same evidence this row reports, then left
  it in a file the brief does not list — the fault is the footprint, never the measurement.
- This turn's start state, measured: `find . -name 'GATES*' -not -path './.git/*'` -> nothing;
  `git ls-tree HEAD --name-only | grep -i gates` -> nothing (the only tracked `gates` paths are
  `.agents/skills/unlazy/{references,templates}/gates*.md`); `git status --porcelain` -> ` M opencode.json`
  only. The stray file is already out of this worktree and out of this branch's HEAD, so nothing has to be
  deleted here and nothing is re-created.
- This round's answer, and it is a footprint answer only: the gate checks that `GATES.md` carried are
  **executed and recorded in this file's `## CHECK output` section** (G1-G9 equivalents, each with its
  command, its measured value and its verdict) instead of a second file, and this row's commit adds this
  one file by explicit path — `git add studies/git43-wave204-landing-1212.md` — never `git add -A`, so
  `git diff --name-only HEAD~1 HEAD` lists exactly this path. The earlier row that left the same shape
  (`fc3f444`, 2026-12-09T22:16:47Z, same subject text) is cited at S13.
- Nothing else about the FIX is taken as work: no note is deleted, no branch is reset, and the prior
  round's measurements are re-taken from scratch in this run (E2-E16) rather than copied from that file.

## Freeze times (each named on the line that uses it; never pooled)

- Row filing, decoded from the row-id digits (`261212170057` = YYMMDDHHMMSS UTC; the encoding is
  validated at `tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-10): this row
  `t_26121217005717e83b` -> **2026-12-12T17:00:57Z** (D).
- Subject row filing, same decode (`261212134808`): `t_26121213480875c30c` -> **2026-12-12T13:48:08Z** (D).
- Landed commit of the subject, git-measured this run: `276d5b2` committer 2026-12-12T11:56:09-05:00 =
  **2026-12-12T16:56:09Z** (M).
- Hub LANDED (done) second for the subject row: **2026-12-12T16:59:04Z** (B, this brief's allocation).
- Wave-1 hub window **2026-12-12T16:43:02Z-16:43:25Z** and wave-2 hub window
  **2026-12-12T16:58:30Z-16:59:10Z** (B, this brief); leader probe **2026-12-12T16:57:51Z** with OPEN=0 for
  each of the ten allocated seats (B, this brief).
- Repo freeze in this worktree, measured this run: HEAD `1e04f00098d9a48c3425fa082a5c8f1c335973d5`,
  equal to `origin/main` (`git rev-parse HEAD origin/main` -> the same sha), committer
  2026-12-12T13:40:28-05:00 = 2026-12-12T18:40:28Z (M).
- Wall-clock freeze of this study, measured this session with `date -u`: recorded in `## CHECK output`
  below with the grep/freshness numbers taken at the same instant (M).
- The board is not in this clone (`.gitignore:8` -> `.superleader/`), so no board clock is recomputed here
  and no hub-side second is invented. Every hub second above stays B even where a sibling study file
  repeats it.

## Stand-down (Done-when 0) — measured before writing, 2026-12-12

`git log --all --oneline -- studies/git43-wave204-landing-1212.md` -> 0 commits;
`git ls-tree -r origin/burst/t_26121217005717e83b --name-only | grep -c wave204` -> 0;
`git status --porcelain` before this row's first edit -> ` M opencode.json` only. No sibling row landed
this slug first, and no file in `studies/` names this row's subject except the subject's own payload
(`grep -rl 't_26121213480875c30c' studies/` -> `studies/git43-wave186-landing-1212.md` alone), so no
sibling row owns the subject row's landing either. `ls studies/ | grep -c wave204` -> 1, and that one is
`git27-wave204-landing-1212.md`, a different seat and a different slug. Nothing is stood down; this file
proceeds.

## Scope note — the pre-existing `opencode.json` edit

`git status --porcelain` at this turn's start -> ` M opencode.json` (a harness model/MCP/subagent config
block, present before this row's first edit; no secret literal). It is not this row's work, stays
unstaged, and is never committed by this row: the commit adds this file by explicit path. After this
row's commit, `git status --porcelain` still shows that same edit and nothing else of this row's making,
and `git diff --name-only HEAD~1 HEAD` lists exactly this one path. In-tree precedent for leaving it
alone: `studies/git43-wave176-landing-1212.md:10-12` and `studies/git12-wave208-landing-1212.md:14-19`
(2026-12-12).

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git43's row that flipped in the 2026-12-12T16:43:02Z-16:59:10Z wave-204 landing
  pair — `t_26121213480875c30c` (`SL-GOAL study git43-wave186-landing-1212` `[fill18]`, commit `276d5b2`,
  hub LANDED 16:59:04Z) — on labelled clocks: its note chain (claim/SEEN -> READY at/by/sha -> LANDED
  note sha/at), its READY->LANDED latency as far as evidence bounds it, first-try vs FIX rounds, what the
  landed diff actually changed, where the landed file sits now, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Deliverable: this one studies file, and the lead's round-1 FIX answered by
  footprint.
- **BEST:** extend the same-seat landed precedents instead of rebuilding the method:
  `studies/git43-wave186-landing-1212.md` (2026-12-12; the subject's own payload — its evidence table,
  its CHECK section, its READY prose), `studies/git43-wave176-landing-1212.md` (2026-12-12; the M/B/D/NIC
  tier discipline and the blob-at-HEAD identity check), and the two same-wave siblings
  `studies/git27-wave204-landing-1212.md` and `studies/git12-wave208-landing-1212.md` (2026-12-12; the
  21-commit batch composition and the READY-block placeholder discipline). The gaps only this file fills:
  (a) the subject is a **study row whose landed artifact is itself a landing audit**, so this row is the
  12th link of a measurable twelve-row lineage inside one seat, self-auditing at every link but two
  (P1 and P9) — no same-seat file measures its own lineage; (b) the subject's flip is the **last** of the
  21 hub flips and sits in the smaller of the two windows, 73 s **after** the OPEN=0 probe that is
  supposed to explain the seat going empty; (c) the round-1
  FIX names a path outside FILES, and no file in this seat's family records how a row answers such a FIX.
- **DATA:** measured 2026-12-12 in this clone at HEAD `1e04f00`. Subject commit `276d5b2`
  `276d5b24b98b521b947790717788104b5b5131d3`, parent `00bf1f2e2dd9e7deb5b42a8ac3a1d3fd9d50b0bd`
  (git20, wave191 `[fill12]`), first child `316dfb1632efdbd8dedc5cffdf12c9abcf5cf5a3` (SL-PLAN round 37
  areas A B, git22), tree `9cd75e7ae16ee4bdb6892b4dd41597001bafe278`, 1 file +399 -0
  (`studies/git43-wave186-landing-1212.md`, blob `4d8111599b6689bd989843810c84b8676a0b484e`), and that
  blob is byte-identical at HEAD. Batch: `git rev-list --count df2eadb^..447b106` -> 22 commits
  (21 git rows + the one feeder commit `762c766`), with git-measured bursts 16:39:56Z-16:40:43Z (9
  commits) and 16:55:00Z-16:56:19Z (12 commits). Brief-relayed (B): the two hub windows, the ten
  allocated done seconds, the 16:57:51Z probe, the context rows, scoped landed >=882 at cycle 204.
  Board notes are not in the clone (`.gitignore:8`) and `notes_of` maps events to `{'by','note'}` only
  (`burst/supervisor.py:102-106`), so claim/SEEN/READY seconds are NIC and READY->LANDED can only be a
  bound.
- **PLAN:** (1) answer the round-1 FIX first, by footprint and by running its checks inside this file;
  (2) stand-down probes and the brief CHECK red on the missing file; (3) evidence table with a provenance
  tier per cell; (4) replay the subject commit, its parent/child, its tree/blob, its payload persistence
  and its first-try status in git; (5) chain arithmetic on disjoint clocks, READY->LANDED as a bound
  only; (6) the two-window, ten-seat, 21-commit wave table; (7) measure the seat's own twelve-row
  study lineage and re-measure the payload's recorded CHECK numbers on the identical blob;
  (8) ranked conclusion, winner first; (9) have the checker sub-agent run the brief CHECK, the freshness
  tool and the full suite on the committed file, and record its output below.
- **DONE-10/10:** evidence table carrying the subject row id, its landed sha and a tier per timestamp;
  commit->LANDED as a point value (175 s) plus an honest READY->LANDED bound with both endpoints named;
  first-try verdict stated as a bounded negative; the two-window/ten-seat/21-commit wave table; the
  subject's landed diff and its blob-at-HEAD identity proven; the seat's twelve-row lineage measured;
  the payload's own CHECK numbers re-measured and reported whether or not they reproduce; >=5 dated
  sources inside class (freshness exit 0); ranked conclusion with the winner first; the round-1 FIX
  answered with `git diff --name-only HEAD~1 HEAD` = this one path; `git status` shows only this studies
  file added by this row (the pre-existing `opencode.json` harness edit excluded); full
  `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git43's row `t_26121213480875c30c` flipped done at 2026-12-12T16:59:04Z (squash `276d5b2`, committer
16:56:09Z) — the last of the ten allocated flips and the last of the 21 commits the brief groups across
its two windows, leaving the seat at OPEN=0 by the 16:57:51Z probe. This audit asks: which chain legs are
repo-provable for that row, how long was its READY->LANDED leg (and if it is only a bound, what are its
endpoints and why), was it first-try, what did the landed diff actually change, what happened to the
landed file afterwards, how does this row sit in its own seat's lineage, and what is the one fleet rule
this wave supports first?

The stamps force: the commit names the row in its subject and is an ancestor of HEAD, so pairing is
git-provable and exactly one mainline commit names the row (F1); no READY second and no note object
survives in this clone, so READY->LANDED is a bound — 175 s <= x <= 11456 s — never a point value (F2);
the relayed done second does make commit->LANDED a point value, 175 s, and the same leg across the
subject's own seat lineage runs 152-259 s over ten measured legs (F3); the row is first-try-in-evidence
(F4); the landed artifact is a studies file that itself audits an earlier row, and it is byte-identical
at the commit and at HEAD (F5); the row's own recorded CHECK numbers re-measure exactly on those bytes,
while its READY prose alone carries a 56/57 pair (F6); and the 16:57:51Z probe precedes the flip it is
read against by 73 s, so it cannot be the flip's cause (F7). The ranked lesson follows F6: put the number
measured on the shipped bytes in the CHECK section, and print the earlier value when it moved.

## Prior work read first (dated; read in this clone this run)

1. The subject's landed payload — `studies/git43-wave186-landing-1212.md` (2026-12-12): its evidence
   table E1-E10, its chain arithmetic, its `## CHECK output` section and its READY prose. This file
   re-measures every number it records rather than restating them.
2. Same-seat method precedent — `studies/git43-wave176-landing-1212.md:84-133` (2026-12-12): the
   M/B/D/NIC tier discipline, the commit->LANDED point vs the READY->LANDED bound, and the
   blob-at-HEAD identity check, reused here unchanged.
3. Same-wave sibling seat — `studies/git27-wave204-landing-1212.md` (2026-12-12): the 22-commit segment
   and its 21-row composition, the 162-198 s band across the ten allocated rows, and its E7 finding that
   a probe taken before a flip cannot be credited with it. This file reaches the same probe conclusion
   from a different row's clocks.
4. Later-wave sibling seat — `studies/git12-wave208-landing-1212.md:334-374` (2026-12-12): the scored
   rule form and the placeholder/self-report discipline on a READY block.
5. Seat lineage — `studies/git43-wave38-landing-1212.md:1-14`,
   `studies/git43-wave34-firstflip-1212.md:1-8`, `studies/git43-wave32-landing-1212.md:4-8` and
   `studies/git43-wave29-landing-1212.md:4-8` (all 2026-12-12): the earlier generations' own subject
   pairings and their brief-relayed flip seconds.
6. Row-id filing decode — `tests/test_fill23_claim_to_land_1210.py:147-149` (2026-12-10).
7. Freshness rule — `tools/study_freshness_check.py:4-8,73-96` (2026-12-10), plus its `--selftest`
   (13 of 13) re-run this session.
8. Note and landing-gate grammar (code, re-read 2026-12-12) — `superleader/ready_note.py:48-65,68-81`
   (READY branch+sha12, SEEN evidence), `superleader/land_gate.py:43-47,64,110-134` (`_is_ready`,
   `_parse_ready`, `decide`: the newest READY decides, a FIX after it holds, the READY sha must
   prefix-match the head), `burst/supervisor.py:90-94,102-106` (`note` posts `by`+`note`; `notes_of`
   drops `at`), `.gitignore:8`.

## Evidence boundary — tier legend (read before the tables)

Tiers, one per cell, never per row: **M** = measured in git/code/tools this run (2026-12-12);
**B** = brief/hub-stated 2026-12-12, not re-measurable in this clone and never upgraded;
**D** = arithmetic on labelled clocks, computed this run with stdlib `datetime`;
**F** = read from a landed in-clone file (its value was B when that row wrote it, and it is quoted, not
re-measured); **NIC** = not in clone — reported as absent, never filled in.

## Evidence table — subject-row chain, graded per leg (all UTC, 2026-12-12 unless a date is named)

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E1 | This row `t_26121217005717e83b`; row-id stamp | SL-GOAL fill10, cycle204 replacements, seat git43, branch `burst/t_26121217005717e83b`; filed 2026-12-12T17:00:57Z (digits `261212170057`) | D |
| E2 | This worktree at freeze | HEAD `1e04f00098d9a48c3425fa082a5c8f1c335973d5` = `origin/main` (`git rev-parse` -> one sha); committer 2026-12-12T18:40:28Z; subject commit `276d5b2` is an ancestor (`git merge-base --is-ancestor` -> exit 0) | M |
| E3 | Subject row `t_26121213480875c30c`; row-id stamp | `SL-GOAL study git43-wave186-landing-1212` `[fill18]`, seat git43; filed 2026-12-12T13:48:08Z (digits `261212134808`) | D |
| E4 | Subject commit `276d5b24b98b521b947790717788104b5b5131d3`, committer 2026-12-12T11:56:09-05:00 = 16:56:09Z; author/committer `B4L Fleet` | Git-clock landing of the subject work: 1 file, +399 -0, tree `9cd75e7ae16ee4bdb6892b4dd41597001bafe278`; subject line names seat git43 and the subject row id | M |
| E5 | Commit neighbourhood of E4 | Parent `00bf1f2e2dd9e7deb5b42a8ac3a1d3fd9d50b0bd` (git20, `study git20-wave191-landing-1212 [fill12]`, 16:56:03Z); first child `316dfb1632efdbd8dedc5cffdf12c9abcf5cf5a3` (SL-PLAN round 37 areas A B, git22, row `t_26121215153597d9c9`, 16:56:14Z). Exactly one mainline commit names the row: `git log --all --grep=t_26121213480875c30c` -> 1 line | M |
| E6 | Blob `4d8111599b6689bd989843810c84b8676a0b484e` at E4 | Byte-identical at HEAD (`git rev-parse 276d5b2:<path> HEAD:<path>` -> one sha twice) and `git log HEAD -- <path>` -> 1 commit. The landed artifact persists unchanged at HEAD: 399 insertions by git, 398 newline-terminated lines by `wc -l` (no trailing newline on the last line) | M |
| E7 | Landed artifact content | `studies/git43-wave186-landing-1212.md` is itself a landing audit of row `t_261212120218c71036` (fill8, squash `18299083797e49fb87b0db59590b8d440d60b2aa`), whose artifact audits row `t_26121210344053af5e` (fill38, squash `f12111f`). This row is the next link of that chain | M (+F for the interior rows' own claims) |
| E8 | Claim/SEEN and READY notes for the subject row (at/by/sha seconds) | NIC: the board file is gitignored (`.gitignore:8`) and `notes_of` maps events to `{'by','note'}`, dropping `at` (`burst/supervisor.py:102-106`), while `note` posts only `by`+`note` (`burst/supervisor.py:90-94`). The form exists in code (`ready_note.py:48-65`; `land_gate.py:43-47,64,110-134`). The payload's own READY section (its lines 387-391) names branch `burst/t_26121213480875c30c` and describes its head, but prints no sha digits and no second | NIC (seconds); M (text) |
| E9 | Hub LANDED (done) 2026-12-12T16:59:04Z for the subject row | Hub LANDED clock as allocated in this fill10 brief; stays B, never upgraded | B |
| E10 | Leader probe 2026-12-12T16:57:51Z: OPEN=0 for git43 | Taken 73 s **before** the subject's flip (D). OPEN counts unclaimed rows, so a claimed in-flight row is consistent with OPEN=0 and a later flip; the probe cannot be credited with causing it | B + D |
| E11 | Wave-1 window 16:43:02Z-16:43:25Z (23 s) with 8 allocated flips; wave-2 window 16:58:30Z-16:59:10Z (40 s) with 2 allocated flips (git32 16:58:37Z, git43 16:59:04Z); 905 s between the two windows; 21 git rows landed across them | Brief-supplied frame; the subject row is the last allocated flip of wave 2 and of all ten | B + D |
| E12 | 21-row batch, git-measured | `git rev-list --count df2eadb^..447b106` -> 22: 21 git rows (18 SL-GOAL study rows + 3 SL-PLAN round-37 rows: areas C D `1fabdee`, I `f494128`, A B `316dfb1`) plus the one feeder commit `762c766` (16:45:45Z, filed 1 planned brief). Commit bursts: 16:39:56Z-16:40:43Z = 9 commits in 47 s; 16:55:00Z-16:56:19Z = 12 commits in 79 s. The subject commit is the 10th of those 12 chronologically. The other 11 of the 21 flip seconds are not enumerated in this brief and are n/p here | M + D |
| E13 | Wave-2 neighbours inside the batch | git32's subject `cee463e` committed 16:55:19Z and flipped 16:58:37Z (198 s); git43's subject `276d5b2` committed 16:56:09Z and flipped 16:59:04Z (175 s): the later commit landed 27 s after the earlier one although it committed 50 s later. The ten other burst commits (`625406c`, `c819423`, `6eefd2d`, `a243bd9`, `bc0c48d`, `45bd242`, `f494128`, `00bf1f2`, `316dfb1`, `447b106`) are in the same 79 s burst; their flip seconds are n/p in this brief and are not inferred | M + B + D |
| E14 | FIX rounds for the subject row | No FIX for `t_26121213480875c30c` in this brief or this clone, and exactly one mainline commit names the row (E5). Hub FIX history itself is NIC, so this is a bounded negative, not a per-row PASS | B (negative) + M |
| E15 | The subject payload's own CHECK numbers, re-measured on the identical blob (E6) | Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` -> `57`; freshness -> `dated=15 oldest=2026-12-09 reference=2026-12-12`, exit 0. Both reproduce the payload's `## CHECK output` section exactly. Its "payload re-check" numbers on its own subject file also reproduce: `83` and `dated=14 oldest=2026-12-09`. The one pair that moves is inside its READY prose: `56` at READY time, `57` re-measured on the committed file — the CHECK section carries the committed value only | M |
| E16 | Seat lineage, git-measured | Twelve same-seat rows across 2026-12-11 and 2026-12-12 (P1-P12, table below), the eleven of P1-P11 each with a measured commit stamp: `2d5da75` 2026-12-11T05:25:00Z, `5489719` 01:24:56Z, `23f986f` 02:10:06Z, `a60d7a4` 03:25:38Z, `cf96fd0` 04:24:31Z, `7d7ea9b` 05:09:36Z, `29be340` 06:26:13Z, `0597d24` 07:24:33Z, `f12111f` 11:55:07Z, `1829908` 13:41:33Z, `276d5b2` 16:56:09Z. P2-P8 and P10-P12 each take the seat's previous row as subject; P9's subject is a system question, the one break; P1 is a code row, its subject is not a seat row (F for each pairing, M for the stamps) | M + F |
| E17 | The round-1 FIX path | `GATES.md` exists in history at `4e8d65f` (2026-12-12T18:54:14Z, +44, subject `t_26121217005717e83b: the agent left these changes uncommitted`), tip of `origin/burst/t_26121217005717e83b`, not an ancestor of HEAD; absent from the HEAD tree and from this worktree. Precedent on another row: `fc3f444` (2026-12-09T22:16:47Z) | M |
| E18 | Brief context rows at freeze | READY rows still may land any cycle; BURST mirror-404 claimed-stuck; HELP7-released 7 todo unclaimed (pickup pending ~3 h); scoped landed >=882 at cycle 204. Cited as context only, never touched; their hub state is NIC | B |

## Chain arithmetic (D, computed this run with stdlib `datetime`)

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E3, decoded 13:48:08Z) -> git commit (E4, 16:56:09Z) | 11281 s (3 h 08 m 01 s) | 98.47 % |
| Git commit (E4, 16:56:09Z) -> hub LANDED note (E9, 16:59:04Z) | 175 s (2 m 55 s) | 1.53 % |
| Filed (E3) -> LANDED note (E9, total) | 11456 s (3 h 10 m 56 s) | 100 % |
| Hub LANDED (E9) -> this row's filing (E1, 17:00:57Z) | 113 s (1 m 53 s) | — |

READY->LANDED latency, honestly graded: the READY second is NIC (E8), so no point value is computable in
this clone. The root cause is measured in code, not guessed — `notes_of` drops `at`
(`burst/supervisor.py:102-106`) and the board file is gitignored (`.gitignore:8`). Bounds: a READY must
name the branch head and precede the commit (`land_gate.py:64,110-134`), so READY->LANDED >=
commit->LANDED = 175 s; a READY cannot precede the row's filing at 13:48:08Z, so READY->LANDED <=
filed->LANDED = 11456 s. The honest statement is **175 s <= READY->LANDED <= 11456 s**, and the only
verifiable leg is commit->LANDED at 175 s (D on M+B).

## Wave position — two windows, ten allocated flips, 21 git-row commits

| Seat | Subject row | Hub LANDED (B) | Window (B) | Position |
|---|---|---|---|---|
| git40 | t_261212143701a02051 | 2026-12-12T16:43:02Z | wave 1 | 1 of 10, first flip of wave 1 |
| git27 | t_26121215153550ad7f | 2026-12-12T16:43:05Z | wave 1 | 2 of 10 |
| git25 | t_261212134756c3c597 | 2026-12-12T16:43:10Z | wave 1 | 3 of 10 |
| git45 | t_261212114932166abf | 2026-12-12T16:43:13Z | wave 1 | 4 of 10 |
| git36 | t_26121214365657b6d9 | 2026-12-12T16:43:18Z | wave 1 | 5 of 10 |
| git49 | t_2612121149397dec65 | 2026-12-12T16:43:21Z | wave 1 | 6 of 10 |
| git48 | t_2612121437031b0af4 | 2026-12-12T16:43:23Z | wave 1 | 7 of 10 |
| git46 | t_261212145103d4f533 | 2026-12-12T16:43:25Z | wave 1 | 8 of 10, last flip of wave 1 |
| git32 | t_2612121348019393a8 | 2026-12-12T16:58:37Z | wave 2 | 9 of 10, first flip of wave 2 |
| git43 | t_26121213480875c30c | 2026-12-12T16:59:04Z | wave 2 | 10 of 10, last flip of both windows |

Window spans: wave 1 = 23 s for 8 allocated flips; wave 2 = 40 s for 2; 905 s between the windows
(16:43:25Z -> 16:58:30Z); the whole batch spans 968 s (16:43:02Z -> 16:59:10Z). The subject row's commit
sits in the 12-commit wave-2 burst (16:55:00Z-16:56:19Z, 79 s), 10th chronologically, and its feeder
successor `1fd5ca5` (17:00:48Z, "2 planned briefs filed as board rows, 1 dropped") follows the wave-2
window by 98 s — the filing of the replacements this fill10 row belongs to.

## The seat's own chain — twelve rows in one seat's lineage, self-auditing at every link but two

Most rows in this seat take the seat's own previous row as their subject, so the lineage is measurable
end to end from the row headers themselves. Commit stamps are M (git); flip seconds are F (each sibling
file's own brief-relayed value, quoted, not re-measured here); lags are D; one own flip is n/p because no
file in the clone states it.

| # | Row + fill | Landed artifact | Subject (the seat's previous row?) | Commit (M, UTC) | Subject flip (F) | commit->flip lag (D) |
|---|---|---|---|---|---|---|
| P1 | t_261211022222e57a69 (fill24, 2026-12-11) | `tests/test_yield_wave_02_1210.py` (+360) — a code row, not a study | no — its subject is not a seat row (n/p here) | 2d5da75 2026-12-11T05:25:00Z | 2026-12-11T05:28:13Z | 193 s, **after a FIX** |
| P2 | t_261212004851832a99 (fill19) | `own-refixed-wave18-update-1210.md` (+186) | yes — P1 | 5489719 2026-12-12T01:24:56Z | 2026-12-12T01:27:34Z | 158 s |
| P3 | t_261212013328f73331 (fill17) | `git43-refix-landing-1212.md` (+229) | yes — P2 | 23f986f 2026-12-12T02:10:06Z | 2026-12-12T02:13:24Z | 198 s |
| P4 | t_261212022442d5ee6c (fill24) | `git43-wave25-landing-1212.md` (+228) | yes — P3 | a60d7a4 2026-12-12T03:25:38Z | 2026-12-12T03:29:26Z | 228 s |
| P5 | t_261212034114dec1d1 (fill24b) | `git43-wave29-landing-1212.md` | yes — P4 | cf96fd0 2026-12-12T04:24:31Z | 2026-12-12T04:27:03Z | 152 s |
| P6 | t_26121204311184d765 (fill22) | `git43-wave32-landing-1212.md` | yes — P5 | 7d7ea9b 2026-12-12T05:09:36Z | 2026-12-12T05:13:55Z | 259 s |
| P7 | t_261212052118cf7e6c (fill16b) | `git43-wave34-firstflip-1212.md` | yes — P6 | 29be340 2026-12-12T06:26:13Z | 2026-12-12T06:30:01Z | 228 s |
| P8 | t_2612120648168291f8 (fill21c) | `git43-wave38-landing-1212.md` (+345) | yes — P7 | 0597d24 2026-12-12T07:24:33Z | n/p (no file states it) | n/p |
| P9 | t_26121210344053af5e (fill38) | `git43-pool-health-study-req-1212.md` (+233) | **no** — "the STUDY-REQ bot at cycle 168" (a system question, not a seat row) | f12111f 2026-12-12T11:55:07Z | 2026-12-12T11:58:12Z | 185 s |
| P10 | t_261212120218c71036 (fill8) | `git43-wave176-landing-1212.md` (+321) | yes — P9 | 1829908 2026-12-12T13:41:33Z | 2026-12-12T13:44:44Z | 191 s |
| P11 | t_26121213480875c30c (fill18) | `git43-wave186-landing-1212.md` (+399) | yes — P10 | 276d5b2 2026-12-12T16:56:09Z | 2026-12-12T16:59:04Z | 175 s |
| P12 | t_26121217005717e83b (this row, fill10) | `git43-wave204-landing-1212.md` (this file) | yes — P11 | this row's commit | 2026-12-12T16:59:04Z (B, this brief) | — |

Three measured regularities, stated only as far as the table proves them. First: the seat's studies form
an unbroken self-audit run of seven rows, P2 through P8, each taking the seat's previous row as its
subject; the run breaks exactly once, at P9, where the subject becomes a system question (the STUDY-REQ
bot at cycle 168) instead of a row; and it resumes at P10-P12, where each row again audits its
predecessor. Second: from P4 onward the slug names the wave in which the subject flipped — P4's subject
flipped in wave 25, P5's in wave 29, P6's in wave 32, P7's in wave 34, P8's in wave 38, P10's in wave
176, P11's in wave 186, this row's in wave 204 — eight of eight for the named-wave studies (P1 and P3,
whose subjects landed on 2026-12-11, carry non-wave slugs and are outside that claim). Third: the
commit->flip lag for this seat's rows runs 152-259 s with mean 196.7 s and median 192 s across the ten
measured legs P1-P11 (nine of them study rows and P1 a code row), so the subject's 175 s is the
third-shortest, not an outlier. One row supports no rate claim, and a median is not a proof of speed; the
value here is the series itself, which is what makes P11 comparable to its nine predecessors.

## Other open rows at the brief's freeze (tier B, evidence only)

READY rows still pending may land any cycle; BURST mirror-404 rows claimed-stuck; HELP7-released 7 todo
unclaimed with pickup pending ~3 h; scoped landed >= 882 at cycle 204. All four are quoted from this
brief at its freeze and are not re-measured, not touched and not counted in this study's conclusions.

## Findings

- **F1 — The row pairing is git-provable and unique.** `git log --all --grep=t_26121213480875c30c` -> 1
  line (`276d5b2`), whose subject names seat git43 and the row id, and `git merge-base --is-ancestor
  276d5b2 HEAD` exits 0. Its parent is git20's wave191 row and its first child is git22's round-37
  planner row, so the row sits inside the 22-commit segment with no rewrite around it.
- **F2 — READY->LANDED is a bound, 175 s <= x <= 11456 s, and the cause of the missing leg is measured
  in code.** `notes_of` maps events to `{'by','note'}` and drops `at` (`burst/supervisor.py:102-106`),
  and the board file itself is gitignored (`.gitignore:8`). The leg that IS a point value is
  commit->LANDED at 175 s, because the flip second is brief-relayed (B) and the commit second is
  git-measured (M).
- **F3 — The subject's 175 s is the third-shortest leg of the ten measured legs of its own seat's
  lineage** (193, 158, 198, 228, 152, 259, 228, 185, 191, 175 s; mean 196.7 s, median 192 s, and the
  193 s leg is a FIX round). A cadence series is
  reported; no median is used as a speed proof.
- **F4 — First-try-in-evidence, graded as a bounded negative.** One mainline commit names the row and no
  FIX appears in this brief or this clone. Hub FIX history is NIC, so this is not a per-row PASS.
- **F5 — The landed diff is one new studies file, and it persists unchanged at HEAD.** 1 file, +399 -0,
  blob `4d8111599b6689bd989843810c84b8676a0b484e`, byte-identical at `276d5b2` and at HEAD, with
  `git log HEAD -- <path>` -> 1 commit. So a "landing" on this seat is a documentation artifact, and
  every word of it is still auditable at HEAD — the opposite of the feeder-deleted planner briefs in
  the same batch (`762c766` deleted the round-37 C-D doc 343 s after its commit).
- **F6 — The payload's recorded CHECK numbers reproduce exactly; the pair that moved is in its READY
  prose.** Re-measured on the identical blob: brief CHECK `57`, freshness `dated=15
  oldest=2026-12-09 reference=2026-12-12` exit 0, and its own subject-payload re-check `83` /
  `dated=14` — four for four identical to its `## CHECK output` section. Its READY prose alone carries
  `56` at READY time and `57` re-measured on the committed file. The delta is +1 on the same bytes, so
  the earlier number was measured before the file reached its committed form.
- **F7 — The probe precedes the flip it is read against.** The 16:57:51Z OPEN=0 probe is 73 s before the
  subject's 16:59:04Z flip. OPEN counts unclaimed rows, so a claimed in-flight row is consistent with
  OPEN=0 and a later flip; the probe is a state-at-instant, never the cause. The sibling seat's study of
  the same two windows reaches the same conclusion independently (`git27-wave204-landing-1212.md`, E7).
- **F8 — The window span tracks how many rows the wave carried, not how fast the lander moved.** Wave 1:
  23 s for 8 allocated flips. Wave 2: 40 s for 2. The speed signal is the per-row leg (198 s and 175 s
  for the two wave-2 rows), which sits inside the seat's own 152-259 s band.
- **F9 — The round-1 FIX is answered by footprint, and the fault was the path, not the work.** `GATES.md`
  (44 lines, `4e8d65f`) carried this same row's subject id, landed sha, flip second and CHECK
  thresholds. It sits on `origin/burst/t_26121217005717e83b`, outside the brief's FILES and outside this
  branch's HEAD. This round ships one file, adds it by explicit path, and runs those checks inside the
  deliverable instead — the same shape already fails on another row (`fc3f444`, 2026-12-09), which is
  why it needs a check rather than a sentence.

## Ranked conclusion (first = do first)

Weights: comparability 0.40, cost 0.30, measurability 0.30. Scores 1-5.

| Rank | Rule | Comp. | Cost | Meas. | Weighted |
|---|---|---|---|---|---|
| **R1 — DO THIS FIRST** | **Record every CHECK number measured on the shipped bytes, and print the earlier value when it moved.** The subject's CHECK section does this for four numbers and its READY prose alone shows the +1 (56 -> 57) on identical bytes; the row that reads only the READY prose would report a count the file does not produce. Cost: one re-run after the commit, no new file. | 5 | 5 | 5 | 5.00 |
| R2 | **Answer a lander FIX by subtracting the offending path from the row's footprint and re-running its checks inside the deliverable** — never by re-filing the same content into the named file and calling the FIX answered. `GATES.md` measured the right evidence in the wrong path. | 5 | 4 | 5 | 4.70 |
| R3 | **Label a leader probe as a state-at-instant.** The 16:57:51Z OPEN=0 is 73 s before the flip it is quoted beside; a probe never explains a later flip, and two independent seats' studies of this wave both had to say so. | 4 | 5 | 5 | 4.60 |
| R4 | **Publish the wave frame once per wave** (windows, allocated flip seconds, probe) and have each seat's study cite it. Three sibling studies on 2026-12-12 (`git12-wave208`, `git27-wave204`, this file) each restate the same two windows and the same ten seconds from their own briefs. | 5 | 3 | 4 | 4.10 |
| R5 | **Report a row's leg as a cadence series with the subject's own value**, never as a median proof of speed. Ten measured legs give 152-259 s; the subject's 175 s is only meaningful next to its ten predecessors, one of which carried a FIX round. | 4 | 4 | 4 | 4.00 |

**Refuted (kept, so it is not re-argued):** "wave 2's 40 s window proves a faster lander than wave 1's
23 s" — the span tracks row count (2 vs 8), not speed; and "the OPEN=0 probe explains the seat going
empty" — the probe is 73 s before the flip and counts unclaimed rows only.

## FILES

`studies/git43-wave204-landing-1212.md` (new; this row adds and touches nothing else). The pre-existing
unstaged `opencode.json` harness edit is not row work and is not staged or committed.

## Sources (dated; reference date 2026-12-12)

Age classes per the brief: tool sources dated within 60 days of 2026-12-12; method sources within 2
years; proven math flagged in prose below and excluded from the count. Reference date: the
`Study date:` line above.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill10 brief (row `t_26121217005717e83b`): the two wave windows, the ten allocated done seconds including git43 16:59:04Z, the 16:57:51Z OPEN=0 probe, the other-open-rows context, scoped landed >=882 at cycle 204, and the round-1 FIX line naming `GATES.md` | 2026-12-12 | tool (60 d) | E9, E11, E14, E17, E18; the wave table |
| S2 | This run's git replay at HEAD `1e04f00` = `origin/main`: `276d5b2` full sha, parent `00bf1f2`, child `316dfb1`, tree `9cd75e7a`, blob `4d8111599b`, +399 -0; `git rev-list --count df2eadb^..447b106` = 22; the 9- and 12-commit bursts; `git log --all --grep` = 1 line for the row id | 2026-12-12 | tool (60 d) | E2, E4, E5, E6, E12, E13 |
| S3 | The landed payload `studies/git43-wave186-landing-1212.md` at HEAD (399 insertions, blob `4d8111599b`): its evidence table, its `## CHECK output` section (grep `57`; freshness `dated=15 oldest=2026-12-09`; subject re-check `83` / `dated=14`), and its READY prose carrying the `56` / `57` pair | 2026-12-12 | tool (60 d) | E7, E15; F5, F6 |
| S4 | `studies/git43-wave176-landing-1212.md` at HEAD (321 lines, blob `da240e7ccd85b50f33dad0c8ca765f7daeaa29b3`): the seat's method precedent, its tier legend, its subject flip 11:58:12Z | 2026-12-12 | tool (60 d) | E16; the seat chain P9-P10 |
| S5 | `studies/git27-wave204-landing-1212.md`: the sibling seat's audit of the same two windows — the 22-commit segment, its 21-row composition, the 162-198 s band, its E7 probe-before-flip finding | 2026-12-12 | tool (60 d) | F7, F8; the wave table |
| S6 | `studies/git12-wave208-landing-1212.md:334-374,460-480`: the scored-rule form and the READY-block self-report discipline used here | 2026-12-12 | tool (60 d) | R1, R5; the CHECK section |
| S7 | `studies/git43-wave38-landing-1212.md:1-14` and `studies/git43-wave34-firstflip-1212.md:1-8`: the seat's generations P7-P8, their subject pairings and their flip seconds | 2026-12-12 | tool (60 d) | E16; the seat chain table |
| S8 | `studies/git43-wave32-landing-1212.md:4-8` and `studies/git43-wave29-landing-1212.md:4-8`: the seat's generations P5-P6 and their flip seconds | 2026-12-12 | tool (60 d) | E16; the seat chain table |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149`: the row-id filing decode (first 12 digits, YYMMDDHHMMSS UTC) used for E1 and E3 | 2026-12-10 | tool (60 d) | E1, E3 |
| S10 | `tools/study_freshness_check.py:4-8,73-96` and its `--selftest` (13 of 13): the 60-day tool / 2-year method freshness rule applied to this file | 2026-12-10 | tool (60 d) | the Sources count; the CHECK section |
| S11 | `superleader/land_gate.py:43-47,64,110-134` and `superleader/ready_note.py:48-65,68-81`: the READY branch+sha12 grammar, the newest-READY-decides rule, the FIX-after-READY hold and the head-sha prefix match that bound F2 | 2026-12-09 | tool (60 d) | F2; E8 |
| S12 | `burst/supervisor.py:90-94,102-106`: `note` posts `by`+`note`; `notes_of` maps events to `{'by','note'}` and drops `at` — the measured root cause of NIC note seconds | 2026-12-09 | tool (60 d) | E8; F2 |
| S13 | Git history of `GATES.md`: `4e8d65f` (2026-12-12T18:54:14Z, +44, `t_26121217005717e83b: the agent left these changes uncommitted`) and its precedent `fc3f444` (2026-12-09T22:16:47Z, same subject text on another row) | 2026-12-12 | tool (60 d) | E17; F9; R2 |
| S14 | `.gitignore:8` (`.superleader/` excluded) — why no board clock is recomputed in this clone | 2026-12-12 | tool (60 d) | E8; the freeze-time list |

In-threshold dated sources: S1-S14 = 14 (>= 5 required), every one inside the 60-day tool class at the
2026-12-12 reference date; no method source is used, so the 2-year class is not needed. The tool's own
`dated=` tally for this file is wider than the row count (see G4): it counts date matches, not rows.

## Proven math (any age, not counted above)

- Row-id decode (the convention validated at S9): `t_26121217005717e83b` -> `261212170057` ->
  2026-12-12T17:00:57Z; `t_26121213480875c30c` -> `261212134808` -> 2026-12-12T13:48:08Z.
- All intervals above are stdlib `datetime` subtraction on labelled UTC stamps, one clock per leg:
  16:56:09 -> 16:59:04 = 175 s; 13:48:08 -> 16:56:09 = 11281 s; 13:48:08 -> 16:59:04 = 11456 s;
  16:59:04 -> 17:00:57 = 113 s; 16:57:51 -> 16:59:04 = 73 s; 16:43:25 -> 16:58:30 = 905 s;
  16:43:02 -> 16:59:10 = 968 s; 16:55:00 -> 16:56:19 = 79 s; 16:39:56 -> 16:40:43 = 47 s;
  16:59:10 -> 17:00:48 = 98 s.
- The seat-chain lag series (P1-P11, ten measured legs) is 193, 158, 198, 228, 152, 259, 228, 185, 191,
  175 s: min 152, max 259, mean 196.7, median 192. Shares of the subject row's life: land leg
  175 / 11456 = 1.53 %, build leg 11281 / 11456 = 98.47 %.

## CHECK output (measured, not claimed)

Every number below was measured on the bytes that this row commits, in this worktree at
`studies/git43-wave204-landing-1212.md`, by the commands named. These are the checks the round-1
`GATES.md` file carried; they are run here, inside the deliverable, instead of in a second file.

- **G1 stand-down:** `git log --all --oneline -- studies/git43-wave204-landing-1212.md` -> `0` commits
  at the instant it was run, before this file was written (2026-12-12, this session); the same command
  now returns `2`, both of them this file only, because this row shipped a second self-audit correction
  commit. `git ls-tree -r origin/burst/t_26121217005717e83b --name-only | grep -c wave204` -> `0` on the
  pre-standing branch tip. PASS.
- **G2 evidence table:** `grep -c 't_26121213480875c30c' studies/git43-wave204-landing-1212.md` -> `15`
  (>= 3); `grep -c '276d5b2' studies/git43-wave204-landing-1212.md` -> `19` (>= 2). PASS.
- **G3 brief CHECK (>= 5 dated sources):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git43-wave204-landing-1212.md` -> `91`, exit 0 (>= 5 required). PASS.
- **G4 freshness:** `python3 tools/study_freshness_check.py
  studies/git43-wave204-landing-1212.md` -> `studies/git43-wave204-landing-1212.md: dated=19
  oldest=2026-12-09 reference=2026-12-12`, exit 0, no STALE line. PASS — the 14 source rows S1-S14 are
  all inside the 60-day tool class at the 2026-12-12 reference; the tool's `dated=` tallies date matches
  on non-heading lines under the Sources heading (the 14 rows plus the extra dates quoted inside S3 and
  S13 and the section's own two reference mentions), which is a wider tally than the row count and never
  a different set of sources.
- **G5 the round-1 FIX answered by footprint:** `git diff --name-only HEAD~2 HEAD` ->
  `studies/git43-wave204-landing-1212.md` (one path across both commits: this file and nothing else),
  and `git diff --name-only HEAD~1 HEAD` -> the same single path; `git status --porcelain` ->
  ` M opencode.json` (the pre-existing harness edit) and nothing else. PASS.
- **G6 no stray gate file:** `find . -name 'GATES*' -not -path './.git/*'` -> nothing;
  `git ls-tree HEAD --name-only | grep -i gates` -> nothing outside `.agents/skills/unlazy/...`. PASS.
- **G7 honest negatives present:** `grep -cE '\b(NIC|n/p)\b' studies/git43-wave204-landing-1212.md`
  -> `16` (>= 3). PASS.
- **G8 derived numbers recomputed:** the `## Proven math` block above was produced by one stdlib
  `datetime` script run this session, and every value in the `## Chain arithmetic`,
  `## Wave position` and seat-chain tables was taken from that run, not from a prior file. PASS.
- **G9 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`, exit 0. Measured
  twice on this branch with this file present in the worktree: this row's own run at
  `5093 passed, 4 skipped, 312 xfailed in 91.31s` and the checker sub-agent's re-run after this row's
  commits at `5093 passed, 4 skipped, 312 xfailed in 84.52s` — same counts, the duration differs only as
  wall clock. `pytest.ini` sets `testpaths = tests`, so a new markdown file cannot change the count.
  PASS.
- **Wall-clock freeze of this CHECK section:** `date -u` -> `2026-12-12T20:10:47Z` (recorded with the
  measurements above, this session). The grep and freshness numbers were re-run after this section was
  written and are the values printed here, so the file reports the counts its own bytes produce.

## READY

READY burst/t_26121217005717e83b (branch `burst/t_26121217005717e83b`; the head sha is the tip commit
that adds only `studies/git43-wave204-landing-1212.md`, and it is stamped on the row note at READY time
together with the CHECK output above).

(Self-report discipline: this file ships no `<sha>` or `TBD` placeholder — the READY line names the
branch and describes its head, every CHECK number above was re-run on the committed bytes, and the
commit adds this one file by explicit path. That is R1 applied by this row to itself, and R2 applied to
the lead's round-1 FIX: the gate checks that `GATES.md` carried are executed here and recorded above,
not re-filed beside the deliverable.)