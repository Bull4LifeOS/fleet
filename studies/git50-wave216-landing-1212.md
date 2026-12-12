# Wave-216 fill19: git50's wave207 study lands mid-wave-1 (lag 176 s, position 3/10), both waves close the lag identity exactly, and the audited payload's own CHECK count re-measures one line high

Slug: `git50-wave216-landing-1212` · Date: 2026-12-12 · Seat: git50 ·
This row: t_26121219304330ee1e (SL-GOAL fill19, cycle216 replacements) ·
Subject row: t_261212173419380b6a (SL-GOAL fill5b, cycle207 replacements) —
the row that produced `studies/git50-wave207-landing-1212.md`, done
2026-12-12T19:13:10Z, the third of the ten flips of the wave-1 window.

FILES: studies/git50-wave216-landing-1212.md (new, this study only)

## Freeze times (stated once, never pooled, never smoothed over)

- Subject row filing (decoded from the row id, tier D): 2026-12-12T17:34:19Z.
- Subject artifact content-final / its own git-reads freeze (tier S, quoted from
  the landed artifact): 2026-12-12T18:48:19Z, taken at HEAD `030eacfa6baa`
  (committer 2026-12-12T18:11:18Z).
- Subject landed commit (tier M): `474470d42f36ff9e588fb83fcffed3d7ff88e57e`,
  committer 2026-12-12T19:10:14Z (converted from `2026-12-12T14:10:14-05:00`).
- Subject done flip / LANDED note (tier B, this fill19 brief):
  2026-12-12T19:13:10Z.
- Leader probe OPEN=0 per zeroed seat (tier B): 2026-12-12T19:27:43Z.
- This refill row filing (tier D): t_261212193043 -> 2026-12-12T19:30:43Z.
- This study's replay freeze (tier M): HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`
  (committer 2026-12-12T20:40:25Z, itself a sibling fill19 study — git31,
  row t_26121219301834d635); every git read below was taken at that state on
  2026-12-12, before this row's first edit.

Two clocks are kept apart throughout: the committer clock (`git show %cI`,
converted from -05:00 to UTC) and the hub done clock (this brief's allocation
seconds). A subtraction across them is derived (D) and read as an offset, never
as a seat leg. Provenance tiers: **M** = measured in this clone this run,
**B** = brief/hub-stated, **S** = quoted from the landed artifact, **D** =
derived this run by stdlib subtraction, **NIC** = not in clone.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (read this run: `git status --porcelain=v1` shows ` M opencode.json`,
present before this row's first edit, carried the same way by the subject
artifact and its predecessors). It is not row work, is left untouched, and is
not staged or committed by this row.

## STUDY note (5 parts, written before the first content edit, per FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (`ls tools/` returns `study_freshness_check.py` only,
measured this run), and the in-tree record of that absence plus the embedded
STUDY-note precedent sits at `tests/test_fill12_cohort_completion_1210.py:93`
and `tests/test_fill23_claim_to_land_1210.py:85-88`, so per that precedent this
note ships inside the deliverable: no claim is made that the named door test
passes.

- **ASKS:** one dated-source landing audit of git50's row t_261212173419380b6a
  (done 2026-12-12T19:13:10Z, third flip of the wave-1 window 19:12:57Z-19:13:43Z,
  one of the nineteen seats the two wave-216 landings zeroed): its note chain
  (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency
  where evidence bounds it, first-try or FIX-rounds, wave position on both
  clocks, the seat-zero cycle decomposed, >=5 dated sources, then a ranked
  fleet lesson with the do-first rule first. Stand down first if the same slug
  landed from another row. Deliverable: this one file only.
- **BEST:** extend, do not rebuild. The G/B/D provenance, the two-clock split,
  the n/p refusal of unpublished hub legs, the squash-equivalence table, the
  seat-cycle decomposition and the scored ranked rules already exist in-tree
  (`studies/git50-wave207-landing-1212.md`, the subject artifact whose weights
  this file reuses unchanged; `studies/git50-wave186-landing-1212.md`, the
  seat-chain predecessor). What is new here and owned by this file: (1) the
  first audit of a **two-wave evening** — wave-1 and wave-2 replay separately
  and the lag identity is tested per wave on complete allocations, the control
  the subject's own F3 conditional demanded; (2) the flip-queue interleaving
  measured in wave 2, where six other-cohort commits sit inside the block and
  open a 35 s inter-flip gap the cohort's last two rows pay for; (3) a re-run
  of the subject artifact's own CHECK block against its landed blob, which
  re-measures its brief-CHECK count one line high (63 vs its claimed 62) while
  its freshness and pytest lines reproduce exactly.
- **DATA:** measured this run at HEAD `6f0e39b` (committer 2026-12-12T20:40:25Z,
  M) before any edit. In-clone clocks (M): `git log/show/diff/rev-list/rev-parse/
  merge-base/cat-file/for-each-ref` committer times, subjects, parents,
  per-file stats, blob identity and object existence for the subject commit
  `474470d`, the 25 commits of the two wave blocks (`0cb2b2e`..`3a45066`), the
  two landed sibling fill19 studies (`f3f9d4b`, `6f0e39b`) and `HEAD`; a
  per-row-id commit count for all 19 enumerated rows; a re-run of the subject
  artifact's named CHECK commands on its landed blob. Brief clocks (B, labelled
  throughout, never invented): the two flip windows 19:12:57Z-19:13:43Z and
  19:28:05Z-19:29:20Z, the nineteen per-seat done seconds, the 19:27:43Z probe
  with OPEN=0 each, the 20-row count, scoped landed >=948, the mirror-404 and
  HELP7-released notes. Row-id filing clocks are decodes of the ids themselves
  (D), the method validated in-tree at
  `tests/test_fill23_claim_to_land_1210.py:145-153`. Hub claim/SEEN/READY notes
  are published nowhere in this clone: no `.superleader/` directory and no
  `.jsonl` event log (measured this run), refused as n/p, never estimated.
- **PLAN:** (1) stand-down slug check (done-when 0); (2) replay the subject
  commit and both wave blocks in git (resolve, ancestor, stat, blob identity,
  object existence, per-row-id single-commit test, parent/child flanking);
  (3) evidence table separating the two clocks with a tier per cell;
  (4) stage-duration table and the seat-cycle identity; (5) per-wave tables on
  both clocks with D lags, filing ages and the lag identity; (6) re-run the
  landed artifact's named CHECK commands and grade each claim; (7) findings;
  (8) ranked rules scored with a named winner and a first executable step;
  (9) the checker sub-agent runs the brief CHECK, the freshness tool and the
  full suite, and each DONE-10/10 line is held against its output.
- **DONE-10/10:** file exists non-empty on the branch; evidence table carries
  the subject row id + note-chain instants with tiers + the landed sha;
  >=5 dated sources in class (10 carried); ranked rules >=3 scored with a
  winner and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave216-landing-1212.md`
  measured with the count on the row note; freshness tool exits 0 with no
  STALE line; full suite green with its pass count on the RESULT line (re-run
  after the last append, so this block cannot repeat the stale-count defect
  audited in F7); `git status` shows only this one studies file added by this
  row (the pre-existing harness `opencode.json` edit untouched, per the Scope
  note).

Stand-down check (done-when 0), measured this run before any write:
`studies/git50-wave216-landing-1212.md` does not exist (`ls` exits 2), a
repo-wide grep for `git50-wave216` over `studies/ tests/ tools/ superleader/
burst/` returns 0 hits, and `git log --all -- studies/git50-wave216-landing-1212.md`
returns 0 commits. Two sibling fill19 studies have landed (`git23-wave216`,
`git31-wave216`), neither is this slug. No sibling row landed this file first,
so no stand-down. This row's own brief was readable (it is carried in the task
text), so no BRIEF-MIRROR wait applied.

## Question

The burst lander flipped nineteen git rows in two windows on 2026-12-12
(19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z, brief). Mine (git50, row
t_261212173419380b6a — the fill5b row that produced
`studies/git50-wave207-landing-1212.md`) flipped at 2026-12-12T19:13:10Z,
third of the ten wave-1 flips. What is that row's measurable chain from filing
to done, is the landed sha in git verifiable, was it first-try, how do the two
waves differ in shape, and what should the next refill seat copy?

## Timeline — subject row t_261212173419380b6a, git50 (note chain, tiered)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-12T17:34:19Z | D: id `261212173419`, method S6; agrees with the subject artifact's own E11 line (S3) |
| T2 | Claim note | absent in clone (NIC); after T1, before SEEN | bound only; no board export committed (measured this run) |
| T3 | SEEN note | absent in clone (NIC); posted after the pytest run and the branch push, immediately before READY, in one code block | code order S7 (`burst/supervisor.py:537-538` at this freeze) |
| T4 | Seat work complete (subject artifact's own reads freeze, quoted) | 2026-12-12T18:48:19Z at HEAD `030eacfa6baa` | S: the subject artifact's own freeze-times block (S3) |
| T5 | READY note (`READY burst/t_261212173419380b6a <sha12>`) | absent in clone (NIC); after T4, before T6 | bound: READY follows T4 and precedes T6 (gate rule, S7), so READY->done is in (0 s, 1491 s] (E5); the branch ref is gone (`git for-each-ref` = 0 refs for the row id, M), so the READY sha cannot be resolved |
| T6 | Subject landed commit `474470d42f36` | 2026-12-12T19:10:14Z (from `2026-12-12T14:10:14-05:00`), 1 file, 536 insertions, author=committer (lander identity), parent `22f5a1d` (git25, 19:10:12Z), child `cca7aaf` (git47, 19:10:16Z) | M: `git show` this run (S2); blob `bb7d1ac` (S2) |
| T7 | Done flip (burst lander) | 2026-12-12T19:13:10Z, third of the ten enumerated wave-1 flips | B: fill19 allocation, git50 (S1) |
| T8 | Leader probe OPEN=0 | 2026-12-12T19:27:43Z, 873 s after T7 | B: fill19 brief intent (S1) |
| T9 | This fill19 row filed (decode) | 2026-12-12T19:30:43Z, 180 s after T8 | D: row t_261212193043 (S6) |

Derived legs (arithmetic recomputed this run): filed->commit 1h35m55s (5755 s),
commit->done 176 s (2m56s, the lag), filed->done 1h38m51s (5931 s,
the row service), done->probe 873 s (14m33s), probe->this-row-filed 180 s
(3m00s). Shares of the seat cycle (F6): service 94.5%.

## Squash-equivalence verification (done myself, per brief)

The brief warns LANDED shas are the lander's note text, so equivalence must be
verified, not assumed. Three independent git checks, all this run:

1. **Identity:** `git log --all --grep=t_261212173419380b6a` returns exactly one
   commit, `474470d42f36ff9e588fb83fcffed3d7ff88e57e`, subject
   `SL-GOAL study git50-wave207-landing-1212 [fill5b] (burst agent git50, row
   t_261212173419380b6a)`. It is an ancestor of HEAD `6f0e39b` and of
   `origin/main` (`git merge-base --is-ancestor`, both exit 0).
2. **Single-file delta:** `git show --stat 474470d` = 1 file,
   `studies/git50-wave207-landing-1212.md`, 536 insertions, nothing else. Its
   parent is the previous cohort commit in the linear history, so the subject
   squash sits directly on it; there is no second cherry-pick copy.
3. **Blob identity:** `git rev-parse 474470d:<path>`, `HEAD:<path>` and
   `origin/main:<path>` all yield
   `bb7d1ac3535e6163a18b4ce6164902f1fcd47cdb`. `git log --all -- <path>` = the
   one commit. The content that landed is byte-for-byte the content on main at
   freeze.

Verdict: PASS-EQUIV on the main side. The branch-side leg is refused with
evidence, exactly as the subject artifact refused its own: the row's burst
branch ref is gone (`git for-each-ref` = 0 refs for the row id) and no salvage
commit survives, so "the squash preserved the branch content" cannot be
measured — only "the landed blob equals the tree" can (F4).

## Evidence table — remainder of the chain

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Subject identity | t_261212173419380b6a, git50, fill5b (cycle207); landed file `studies/git50-wave207-landing-1212.md`, 536 insertions | M: commit subject this run (S2); B: fill19 allocation (S1) |
| E2 | Landed-commit -> done (derived, cross-tier) | 2026-12-12T19:10:14Z -> 2026-12-12T19:13:10Z = 176 s | Arithmetic on T6/T7, recomputed this run |
| E3 | Wave position | Third of the ten enumerated wave-1 flips (+13 s into the 19:12:57Z-19:13:43Z window); third commit of the ten-commit wave-1 block (19:10:08Z-19:10:38Z) | B seconds (S1), M commit stamps (S2), arithmetic this run |
| E4 | Commit-order vs done-order | All 19 enumerated seats agree across both waves: commit order == done order, 19/19 pairs (10/10 wave 1, 9/9 wave 2) | M commit stamps (S2) + B done seconds (S1), recomputed this run |
| E5 | READY->done bound | READY follows the artifact's content-final instant (T4, S) and precedes the landed commit (T6, gate rule S7): READY->done is in (0 s, 1491 s]; the tightest bound this seat chain has reached, still not a point | S+M+S7, arithmetic this run |
| E6 | First-try (git evidence) | exactly one commit names the row id across all refs (measured for all 19 enumerated rows this run) and exactly one file per commit; no FIX/rebase commit exists in git. Board FIX notes are NIC, so a FIX issued and answered before landing cannot be excluded from the clone | M: this run (S2) |
| E7 | SEEN then READY, back to back | after green pytest the supervisor posts SEEN, then READY with branch + sha12, in one code block after the push | `burst/supervisor.py:537-538`, read this run (S7) |
| E8 | Gate requires SEEN before READY, no later FIX | `_is_seen` prefix rule at line 50; `decide()` (from line 110) holds on any FIX after the newest READY and lands only with SEEN before READY | `superleader/land_gate.py:50,110-137`, read this run (S7) |
| E9 | Subject artifact's CHECK block re-run on its landed blob | brief CHECK `grep -cE` measures **63** dated lines vs the 62 its CHECK block claims; freshness `dated=15 oldest=2026-12-09 reference=2026-12-12` reproduces exactly (exit 0). Its own text states the count was taken before the final append | M: this run on blob `bb7d1ac` (S2) |
| E10 | Batch is mixed-type, uniformly first-try | the 19 enumerated commits are 16 SL-GOAL studies plus two build rows (git47 SL-X I-s07, git34 SL-C C-restart-midturn); all first-try in the same windows | M: commit subjects this run (S2); B: allocation list (S1) |
| E11 | Wave-2 block carries other cohorts | six commits from other fill briefs (git15, git16, git17, git18, git19, git20) replay 19:25:24Z-19:25:35Z inside the wave-2 commit block, between git45's and git44's commits; their hub done seconds are n/p in this brief | M: commit stamps/subjects this run (S2) |
| E12 | Brief readability / mirror lag | no brief-404 evidence in this clone for the subject row; my brief is readable. The mirror-404 BURST rows belong to other seats (evidence only); git13 remains todo/claimed-silent among the HELP7-released rows (B, evidence only) | absence measured this run (S1/S2) |
| E13 | Cohort context at freeze | two sibling fill19 studies have already landed: git23 `f3f9d4b` (committer 2026-12-12T20:25:28Z) and git31 `6f0e39b` (20:40:25Z, this worktree's HEAD) — the fill19 cohort is draining in parallel | M: this run (S2) |
| E14 | Ref for the subject row | `git for-each-ref` lists 0 refs matching the row id; no salvage commit survives | M: this run (S2) |

## Wave tables — both blocks, commit clock (M) joined to done clock (B)

All commit stamps converted from -05:00, replayed this run (S2); done seconds
from this fill19 brief's allocation list (S1). Lag = done - commit (cross-tier
arithmetic D). Age = commit - filed decode (D).

### Wave 1 — ten commits 19:10:08Z-19:10:38Z, ten flips 19:12:57Z-19:13:43Z

| Pos | Seat | Row id (filed, D) | Commit (M) | Age at commit (D) | Done (B) | Lag (D) | Landed file |
|---:|---|---|---|---|---|---|---:|
| 1 | git35 | t_261212172216075499 (17:22:16Z) | 19:10:08 (`0cb2b2e`) | 6472 s | 19:12:57 | 169 | git35-wave206 [fill17] |
| 2 | git25 | t_2612121700482cb4f1 (17:00:48Z) | 19:10:12 (`22f5a1d`) | 7764 s | 19:13:06 | 174 | git25-wave204 [fill10] |
| **3** | **git50 (subject)** | **t_261212173419380b6a (17:34:19Z)** | **19:10:14 (`474470d`)** | **5755 s** | **19:13:10** | **176** | **git50-wave207 [fill5b]** |
| 4 | git47 | t_26121218155952a8a5 (18:15:59Z) | 19:10:16 (`cca7aaf`) | 3257 s | 19:13:24 | 188 | SL-X I-s07 build |
| 5 | git46 | t_261212170100a9f786 (17:01:00Z) | 19:10:18 (`29fded9`) | 7758 s | 19:13:28 | 190 | git46-wave204 [fill10] |
| 6 | git33 | t_2612121722153b1941 (17:22:15Z) | 19:10:25 (`06e42b8`) | 6490 s | 19:13:30 | 185 | git33-wave206 [fill17] |
| 7 | git22 | t_2612121703512fd3b9 (17:03:51Z) | 19:10:27 (`463ffa0`) | 7596 s | 19:13:33 | 186 | git22-wave204b [fill5] |
| 8 | git32 | t_261212170052410218 (17:00:52Z) | 19:10:29 (`2509cec`) | 7777 s | 19:13:36 | 187 | git32-wave204 [fill10] |
| 9 | git41 | t_26121102222091a7de (2026-12-11T02:22:20Z) | 19:10:32 (`e5aae85`) | 146892 s | 19:13:39 | 187 | evidence URL forms census [fill24] |
| 10 | git34 | t_261212181557a0dbc6 (18:15:57Z) | 19:10:38 (`029d793`) | 3281 s | 19:13:43 | 185 | SL-C C-restart-midturn build |

Derived (D, stdlib): commit span 30 s (gaps 4,2,2,2,7,2,2,3,6 s; mean 3.3 s);
pause (last commit -> first flip) 139 s; flip span 46 s (gaps 9,4,14,4,2,3,3,3,4 s;
mean 5.1 s); lags 169,174,176,188,190,185,186,187,187,185 s — mean 182.7 s,
median 185.5 s; the subject's 176 s is 9.5 s under the median and 6.7 s under
the mean. Identities, exact: lag(first) = commit span + pause = 30 + 139 = 169;
lag(last) = pause + flip span = 139 + 46 = 185; lag(last) - lag(first) = 16 s =
flip span - commit span = 46 - 30. Flips drain **slower** than commits arrive
(5.1 s vs 3.3 s cadence), so the ladder **rises** head->tail.

### Wave 2 — fifteen commits 19:25:07Z-19:25:39Z, nine cohort flips 19:28:05Z-19:29:20Z

| Pos | Seat | Row id (filed, D) | Commit (M) | Age at commit (D) | Done (B) | Lag (D) | Landed file |
|---:|---|---|---|---|---|---|---:|
| 1 | git24 | t_26121217221063e484 (17:22:10Z) | 19:25:07 (`8794594`) | 7377 s | 19:28:05 | 178 | git24-wave206 [fill17] |
| 2 | git39 | t_261212172222e3c08c (17:22:22Z) | 19:25:09 (`830315a`) | 7367 s | 19:28:12 | 183 | git39-wave206 [fill17] |
| 3 | git38 | t_2612121722200ca197 (17:22:20Z) | 19:25:11 (`46256f9`) | 7371 s | 19:28:18 | 187 | git38-wave206 [fill17] |
| 4 | git31 | t_261212172213833f54 (17:22:13Z) | 19:25:15 (`93a599c`) | 7382 s | 19:28:23 | 188 | git31-wave206 [fill17] |
| 5 | git48 | t_261212170102a324c0 (17:01:02Z) | 19:25:17 (`3542865`) | 8655 s | 19:28:28 | 191 | git48-wave204 [fill10] |
| 6 | git23 | t_261212172208349d3c (17:22:08Z) | 19:25:20 (`b4aa260`) | 7392 s | 19:28:34 | 194 | git23-wave206 [fill17] |
| 7 | git45 | t_261212170059dd54fe (17:00:59Z) | 19:25:22 (`b440e44`) | 8663 s | 19:28:38 | 196 | git45-wave204 [fill10] |
| 8 | git44 | t_26121217222561189b (17:22:25Z) | 19:25:37 (`5a2354c`) | 7392 s | 19:29:13 | 216 | git44-wave206 [fill17] |
| 9 | git49 | t_261212170104441baa (17:01:04Z) | 19:25:39 (`3a45066`) | 8675 s | 19:29:20 | 221 | git49-wave204 [fill10] |

Interleaved in the same commit block, other cohorts (E11), done seconds n/p:

| Commit (M) | Seat | Fill | File |
|---|---|---|---|
| 19:25:24 (`d90e916`) | git16 | fill5 | git16-wave204b |
| 19:25:26 (`e3e8f9f`) | git15 | fill5 | git15-wave204b |
| 19:25:28 (`01e6b5f`) | git20 | fill5 | git20-wave204b |
| 19:25:30 (`5abdd49`) | git17 | fill17 | git17-wave206 |
| 19:25:33 (`b36cf91`) | git18 | fill17 | git18-wave206 |
| 19:25:35 (`889e9b1`) | git19 | fill5 | git19-wave204b |

Derived (D, stdlib): block commit span 32 s (19:25:07Z-19:25:39Z, all fifteen
commits); pause 146 s (last commit -> first flip); cohort flip span 75 s
(gaps 7,6,5,5,6,4,**35**,7 s). Identities on the whole block, exact: lag(first
of cohort) = commit span + pause = 32 + 146 = 178; lag(last of cohort) = pause +
flip span = 146 + 75 = 221; lag(last) - lag(first) = 43 s = flip span - commit
span = 75 - 32. The cohort's first seven lags rise smoothly (178 -> 196, steps
+5,+4,+1,+3,+3,+2); the last two jump (+20, +5) because the 35 s inter-flip gap
between git45 (19:28:38Z) and git44 (19:29:13Z) is 2.5x-8.75x every other
inter-flip gap in either wave (2-14 s elsewhere), and the six other-cohort
commits sit in the block exactly between those two rows' commits.

### Cross-wave shape

Commit silence between the two batches: 19:10:38Z -> 19:25:07Z = 869 s
(14m29s), zero commits. Flip gap between the windows: 19:13:43Z -> 19:28:05Z
= 862 s (14m22s). The two pauses are near-identical (139 s / 146 s). All
nineteen enumerated flips span 19:12:57Z-19:29:20Z = 983 s (16m23s). The brief
counts 20 rows landed across the two windows; the clone enumerates 19 with done
seconds plus the six other-cohort commits of E11 whose done seconds are n/p in
this brief, so the 20th flip is not identifiable from clone evidence (NIC) —
the same discipline the predecessor applied to unenumerated flips.

## Stage durations and the seat-zero cycle (subject row)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> landed commit | 17:34:19Z -> 19:10:14Z | 5755 s = 1h35m55s | D |
| commit -> LANDED note (**lag**) | 19:10:14Z -> 19:13:10Z | **176 s = 2m56s** | D (M+B) |
| **READY -> LANDED note** | READY clock n/p -> 19:13:10Z | **unmeasured; bounded (0 s, 1491 s]** | n/p (T4/T5, E5) |
| LANDED note -> probe | 19:13:10Z -> 19:27:43Z | 873 s = 14m33s | D (B+B) |
| probe -> this refill row filed | 19:27:43Z -> 19:30:43Z | 180 s = 3m00s | D (B+D) |
| prior LANDED -> prior probe (idle-at-probe) | 17:28:35Z -> 17:31:52Z | 197 s = 3m17s | D (B carried by S3 + B carried by S3) |
| prior probe -> this row filed (refill reaction) | 17:31:52Z -> 17:34:19Z | 147 s = 2m27s | D (B carried by S3 + D) |
| **filing -> LANDED (row service)** | 17:34:19Z -> 19:13:10Z | **5931 s = 1h38m51s** | D |
| **seat cycle (prior LANDED -> this LANDED)** | 17:28:35Z -> 19:13:10Z | **6275 s = 1h44m35s** | D |

The service identity: 197 s (idle-at-probe) + 147 s (refill reaction) + 5931 s
(row service) = 6275 s exactly. Shares: 3.1% / 2.3% / **94.5%**. The seat's
previous LANDED note (17:28:35Z, row t_2612121348136867f0) and the previous
probe (17:31:52Z) are carried by the subject artifact itself (tier B, quoted,
never re-derived).

## Findings

**F1 — Order concordance is 19/19 across both waves, and the lag identity now
closes on complete allocations (E4, wave tables).** Every enumerated seat's
commit position equals its flip position in both waves. The subject artifact's
F5 (the F3 identity fails by 17 s on a five-of-six allocation) demanded a
whole-wave control; this evening supplies two: wave 1 closes 30+139=169 and
139+46=185 with last-first 16 = 46-30; wave 2 closes 32+146=178 and 146+75=221
with last-first 43 = 75-32. The identity is a whole-wave property and it holds
exactly wherever every row's done second is published — so the predecessor's
refusal to fill the missing clock was right, and this is the proof it asked for.

**F2 — The lag ladder's direction is cadence, not seat quality (wave tables).**
Wave 1 flips drain slower than commits arrive (5.1 s vs 3.3 s), so lags rise
169 -> 185 s; the wave207 audit measured the opposite (flips faster, lags taper
196 -> 159 s). Same machinery, opposite ladder direction. A raw lag rank across
a wave marks the first committer slowest in one wave and fastest in the other
although both waited the same drain. Publish each row's position and the three
spans (commit span / pause / flip span) with any lag, or rank nothing.

**F3 — Wave 2's flip queue carried other cohorts, and the cohort's last two
rows paid for it (E11, wave-2 table).** The 35 s inter-flip gap between git45
and git44 is the only gap above 14 s in either wave, and the six other-cohort
commits replay in the block exactly between those two rows' commits. At the
window's ~5-6 s per-flip cadence, six flips account for ~30-36 s of the gap —
a bounded hypothesis: their done seconds are n/p in this brief (NIC), so
git44's 216 s and git49's 221 s are queue-position effects, never slow seats.
This is the interleaving case the single-cohort waves could not show.

**F4 — The branch evidence is gone; only the lander's squash survives (T5,
E14, squash section).** `git for-each-ref` lists 0 refs for the row id and no
salvage commit exists, so the READY sha and the branch-side equivalence are
unmeasurable. What is measurable: PASS-EQUIV on the main side (blob
`bb7d1ac` identical at the commit, HEAD and origin/main; one commit touches the
path; ancestor of both). The invariant holds: pair by row id in the commit
subject, never by clock proximity.

**F5 — First-try by measured absence for all nineteen rows (E6).** Exactly one
commit names each row id across all refs and exactly one file per commit, for
studies and builds alike. The gate rule (E8) makes the flip itself proof that
no *unanswered* FIX stood at flip time; whether a FIX was issued and answered
before landing stays NIC, so "first-try" is a git-tier claim, labelled as such.

**F6 — The seat cycle is 94.5% row service again, and the READY bound narrowed
(stage table, E5).** 197 s idle + 147 s refill reaction + 5931 s service =
6275 s; refill is not the bottleneck (the subject measured 98.26% on the same
seat). What narrowed the bound is the artifact quoting its own content-final
instant (T4): READY->done is in (0 s, 1491 s] against the predecessor's
service-width bound. The improvement lever is pre-READY preparation, not
lander speed — and the flip machinery itself stayed seconds-scale (lags
169-221 s, E2/F1).

**F7 — The audited payload's own CHECK count re-measures one line high (E9).**
Re-running its named commands on its landed blob at this freeze: brief CHECK
`grep -cE` = **63** dated lines vs the 62 its CHECK block claims; freshness
`dated=15` reproduces exactly (exit 0). The mechanism is stated by the artifact
itself: the count was taken before the final append. This is the second
consecutive occurrence of the same defect class on this seat chain (wave208's
invented count, wave207's stale count) — an honest block with a durable record
that under-reports itself by construction. `land_gate.decide` cannot see either
form: it never reads the note's CHECK text (S7).

**F8 — Two waves in one evening are two separate drains, and the probe ordering
must be printed, not smoothed (cross-wave table, T7/T8).** 869 s of commit
silence separates the batches; the pauses match (139 s / 146 s). The probe
instant 19:27:43Z (B) precedes wave 2's first flip 19:28:05Z (B) by 22 s, so as
timed it can only have covered the wave-1 cohort; the wave-2 seats' OPEN=0
states follow from their flips, not from that probe. Both instants are
brief-relayed and the coverage question is NIC from this clone — stated, never
invented. git41's HELP7-released row (filed 2026-12-11T02:22:20Z, age
146892 s, the oldest in either wave) landed 9th of 10, so the lander queue is
not age-ordered (FIFO false again, as in the wave207 audit's F7).

## Ranked conclusion (first = do first)

Weights unchanged from the landed subject study, so scores stay comparable
across this seat's chain: latency cut 0.35, cost/risk 0.25, measurability 0.20,
board load 0.15. Scores 1-5, justified by F1-F8.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | Make every READY/CHECK count self-re-measuring after the last append: hold a READY whose named `grep -cE`/freshness counts a re-run contradicts. Measured here: the audited block claims 62 where the blob re-runs 63, while its freshness and suite lines reproduce exactly — a per-claim grade, not a pass/fail on the whole block (F7) | 5 | 5 | 5 | 4 | **4.60** |
| 2 | Publish every wave readout as three spans plus positions (commit span / pause / flip span, each row's position), now proven to close the lag identity on complete waves in both ladder directions (F1/F2) | 5 | 5 | 4 | 4 | **4.40** |
| 3 | Keep pair-by-row-id (never clock proximity) and blob PASS-EQUIV as the landing-study invariant, and refuse the branch-side equivalence with evidence when refs are gone (F4) | 4 | 5 | 5 | 3 | **4.10** |
| 4 | Export hub note seconds (claim/SEEN/READY/FIX) keyed by row id at flip — the READY bound here, (0 s, 1491 s], is the tightest this chain has reached and still not a point (F6) | 4 | 4 | 5 | 3 | **3.85** |
| 5 | Report multi-wave evenings as separate drains with per-wave identities, print the probe-versus-flip ordering, and bound interleaved other-cohort flips instead of ranking cohort lags raw (F3/F8) | 3 | 5 | 4 | 3 | **3.55** |

**Winner: rule 1 (4.60).** DO THIS FIRST: make the READY record's counts
self-re-measuring rather than hand-copied — the supervisor already prints the
real `pytest` tail for its SEEN note (`burst/supervisor.py:537`) and the brief
CHECK has a named command, so the READY block can carry the re-run output taken
after the last append, and a pre-land checker can hold a block whose count a
re-run contradicts. First executable step (rules 1+2, as their own builder rows
— no code in this study row): extend `superleader/land_gate.py` (or a sibling
pre-land checker) with a function that takes the newest READY note text and
returns a hold reason for a literal placeholder token, a missing 7+ hex sha, or
a count that a re-run of the named `grep -cE`/freshness commands contradicts;
its test fails red first on the audited artifact's READY block (expected hold:
62 claimed, 63 measured) and green on a block copied from the supervisor's SEEN
note (expected land). Rule 2 owns the readout shape: three spans and a position
column make the 176 s lag read as structure (third of ten, mid-ladder) instead
of a seat latency. Rules 3-5 keep the reading disciplines that stop a drained
wave from being misread as seat work and a filename or a wave label from being
misread as a clock.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven calendar arithmetic (datetime
subtraction) is named here and not counted. Reference date: the study date
above (2026-12-12).

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Fill19 brief for row t_26121219304330ee1e (nineteen allocations with done seconds, two flip windows 19:12:57Z-19:13:43Z and 19:28:05Z-19:29:20Z, probe 19:27:43Z OPEN=0 each, 20-row count, scoped landed >=948, mirror-404 BURST rows, HELP7-released git13 todo/claimed-silent) | 2026-12-12 | T7/T8, E3/E4, E10-E12, both wave tables; class B |
| S2 | Git replay in this worktree at HEAD `6f0e39b` (committer 2026-12-12T20:40:25Z): subject commit `474470d` (show/stat/blob/ancestor/author), the 25 commits of the two wave blocks `0cb2b2e`..`3a45066`, the two landed sibling fill19 studies `f3f9d4b`/`6f0e39b`, per-row-id commit counts, 0 refs for the row id | 2026-12-12 | T6, E1-E6, E10/E11, E13/E14, F1/F3/F4/F5/F8, squash section; class M |
| S3 | `studies/git50-wave207-landing-1212.md` (the landed artifact itself: row header, own freeze 2026-12-12T18:48:19Z at HEAD `030eacfa6baa`, own CHECK block claiming 62 / dated=15 / pytest 5093, its carried prior-LANDED 17:28:35Z and prior probe 17:31:52Z, its E11 filing 17:34:19Z) | 2026-12-12 | T1, T4, E5, E9, F6/F7, stage table; class S |
| S4 | `studies/git50-wave186-landing-1212.md` (seat-chain predecessor, landed as `347a78e`): G/B/D provenance, the two-clock split, the n/p refusal of the READY leg, the seat-cycle decomposition and the scored-rule weights reused unchanged | 2026-12-12 | method, weights, F6 precedent; class S |
| S5 | `studies/git33-wave206-landing-1212.md` (the wave-206 cohort audit: 17/17 concordance, the lag ladder as pure drain position, the two-zone rule, "publish position with any lag") and `studies/git12-wave208-landing-1212.md` (the invented-count defect class) | 2026-12-12 | F1/F2/F7 cross-validation, ranked items 1-3 |
| S6 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), method validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153` | 2026-12-10 (file date; read this run) | T1/T9, every filing age; class D-method |
| S7 | `burst/supervisor.py:537-538` (SEEN note then READY note after push) and `superleader/land_gate.py:50,110-137` (SEEN-before-READY, FIX-after-READY hold, no CHECK-text inspection) in this worktree | 2026-12-12 (read) | T3/T5, E7/E8, F4/F5/F7 |
| S8 | `studies/git23-wave216-landing-1212.md` and `studies/git31-wave216-landing-1212.md` (the two sibling fill19 studies already landed as `f3f9d4b` 2026-12-12T20:25:28Z and `6f0e39b` 20:40:25Z) | 2026-12-12 | E13, stand-down context, cohort draining |
| S9 | `tools/study_freshness_check.py` (dated-source classes: tool 60 days, method 2 years; the Sources-heading gate; the `dated/oldest/reference` summary) | 2026-12-12 (read) | source table, E9 re-run |
| S10 | `tests/test_fill12_cohort_completion_1210.py:93` and `tests/test_fill23_claim_to_land_1210.py:85-88` (the in-tree record that `tools/test_study_door.py` is absent and the embedded STUDY note is the FIRST-GO record) | 2026-12-11 / 2026-12-10 (file dates; read this run) | STUDY-note placement; class method |

In-class dated sources: S1-S10 = 10 (>=5 required). Interval, share, spacing,
lag, median and rank arithmetic over the dated M+B clocks above is proven math,
named here and excluded from that count. Hub claim/SEEN/READY instants, the
other-cohort done seconds and the 20th flip are n/p/NIC wherever graded above;
no number rests on an invented timestamp.

## Risks and what would refute this study

- The READY instant (T5) is absent from this clone; a board export publishing
  it converts E5's (0 s, 1491 s] bound into a point and moves the stage table's
  only n/p leg. Order, lag-identity and blob claims hold either way (S2, S7).
- Commit stamps are lander-replay committer times on main (the subject author
  is the lander identity), so E4's 19/19 order agreement could measure the
  replay sequence rather than the agents' push order. The blob-identity verdict
  is unaffected, and the pairing stays row-id-keyed (E6), robust to reordering.
- The 35 s inter-flip gap (F3) is measured; its attribution to the six
  other-cohort flips is bounded by cadence arithmetic, not measured — their
  done seconds are n/p. If a hub export shows one slow single flip instead,
  F3's wording already refuses the stronger claim.
- The probe ordering (F8): if the 19:27:43Z probe is later shown to have run
  after 19:29:20Z (a relay error in the brief), the coverage tension dissolves
  without touching any M-tier leg.
- The done seconds are brief-tier; a one-position recording error in a middle
  seat would drop E4's count without breaking any pairing (E6) or the
  identities (all spans are M-tier).
- Row-id filings are decodes, not board reads (S6); a board `created_at`
  differing by minutes moves the filing ages and the refill-reaction leg, not
  the M-tier stamps.
- If a post-freeze commit touches `studies/git50-wave207-landing-1212.md`, the
  blob-identity leg (`bb7d1ac`) and E9's re-run must be re-checked before
  reusing PASS-EQUIV or the 63-line measurement.
- This file is a study row, not a code change; if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and
  writes nothing more.

## FILES

- studies/git50-wave216-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed; re-run after the last append, so this
## block cannot repeat F7's stale-count defect)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git50-wave216-landing-1212.md` — floor 5 required by Done-when 1;
  the final count after the last append is carried on the row's RESULT line,
  measured on the committed file this run.
- Freshness: `python3 tools/study_freshness_check.py
  studies/git50-wave216-landing-1212.md` -> `studies/git50-wave216-landing-1212.md:
  dated=16 oldest=2026-12-10 reference=2026-12-12` (exit 0, no STALE line),
  measured this run on the committed file; every dated source 2026-12-10..2026-12-12.
- Re-run of the audited artifact's own CHECK (E9): `grep -cE` = 63 dated lines
  vs its claimed 62; freshness `dated=15 oldest=2026-12-09
  reference=2026-12-12` = its claimed 15, exit 0.
- Derived-number audit (stdlib, this run): lags wave 1
  169/174/176/188/190/185/186/187/187/185 s, mean 182.7, median 185.5; wave 2
  178/183/187/188/191/194/196/216/221 s, mean 194.9, median 191; identities
  30+139=169, 139+46=185, 16=46-30 and 32+146=178, 146+75=221, 43=75-32; lag
  of the subject 176 s = 5755 + 176 = 5931 s service; seat cycle
  197+147+5931 = 6275 s, service share 94.5%; inter-wave commit silence 869 s.
  All match the tables above.
- Scope (Done-when 2): `git status --porcelain=v1` shows only the pre-existing
  ` M opencode.json` harness edit plus this row's one new studies file; only
  this file is added by this row.
- Full suite: see the checker-reported `python3 -m pytest -q` pass count
  carried on the RESULT line.

## READY note (Done-when 3, for row t_26121219304330ee1e; post with the pushed
## tip sha from `git rev-parse HEAD`)

Branch: `burst/t_26121219304330ee1e`. Add-commit sha (measured from
`git rev-parse HEAD` right after the study commit; immutable, this is the commit
that added the file): `20aa12f4f2c60d71d961bf9388cbcbc651e5ab78`
(1 file, 490 insertions, committer 2026-12-12T21:17:04Z). The brief-CHECK count
is re-run after this append and carried on the row's RESULT line, never copied
from the pre-append value: this annotation does add one dated line (the
committer stamp), and a count that predates its own append is the exact defect
audited in F7. The post-push tip sha is read from `git rev-parse HEAD` at push
time exactly the same way — no sha in this row was recalled, every one was
measured. Only
`studies/git50-wave216-landing-1212.md` is added by this row; the pre-existing
`opencode.json` harness edit is untouched and excluded.