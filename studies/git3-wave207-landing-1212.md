# git3 wave207 landing: row t_26121214364640b281 flipped at 17:28:30Z — position 2 of 6, 188 s commit->note in the 196→159 s band, the payload's CHECK block re-measures exactly (61 / dated=17 / 5093) and its sha-bump commit is provably count-invariant, while its post-freeze "landed two ways" reading is refuted at the landed state (git6's row: one squash, 344/0, 342+5−3=344)

Slug: `git3-wave207-landing-1212` · Study date: 2026-12-12 · Seat: git3 ·
This row: `t_261212173414ba2553` (SL-GOAL fill5b, cycle207 replacements) ·
Audited row: `t_26121214364640b281` (git3, SL-GOAL study fill12 / cycle191) ·
Subject of the audit: the study that row landed,
`studies/git3-wave191-landing-1212.md`, as commit
`c56f438458b51411ef9feb71d6f8507cfdd0204f` (blob
`e20cfd95a2ea9a0d859581cd6e35141fa460fa71`), hub LANDED note
2026-12-12T17:28:30Z (fill5b brief, git3 allocation).

FILES: studies/git3-wave207-landing-1212.md (new; this file only)

Stand-down (done-when 0): re-checked 2026-12-12T21:45:18Z before writing —
`ls studies/git3-wave207-landing-1212.md` exits 2 and
`git log --all --oneline -- studies/git3-wave207-landing-1212.md` returns 0
commits, so no sibling row landed this file first and this row writes it. The
sibling fill5b studies `studies/git30-wave207-landing-1212.md`,
`studies/git14-wave207-landing-1212.md` and
`studies/git50-wave207-landing-1212.md` exist (they audit other seats' rows)
and are read, cited and never edited; none writes this slug. This row's own
brief was readable end-to-end (it is carried in the task text), so no
BRIEF-MIRROR wait applied.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (measured 2026-12-12: `git status --porcelain=v1` shows
` M opencode.json`, present before this row's first edit — the same class the
audited payload itself carried at `studies/git3-wave191-landing-1212.md:10-15`).
It is not row work, is left untouched, and is not staged or committed by this
row. After this row's commits, the branch diff vs base lists exactly one
path, this file.

## Freeze times (stated once, never pooled, never smoothed over)

- The audited row's id encodes its filing (derived, not a hub stamp) at
  2026-12-12T14:36:46Z; its landed commit's committer stamp is
  2026-12-12T17:25:22Z (measured); the burst_lander's done_at for it is
  2026-12-12T17:28:30Z (brief-relayed).
- Wave207 measured committer stamps run 2026-12-12T17:25:12Z-17:26:16Z (64 s,
  six contiguous commits on main: the five allocated rows plus one unallocated
  git2 row). Brief-relayed hub flips run 2026-12-12T17:28:28Z-17:28:38Z for
  the five allocated rows, inside the brief's six-row window
  17:28:28Z-17:28:40Z.
- Leader probe that read OPEN=0 for each of the five zeroed seats:
  2026-12-12T17:31:52Z (brief-relayed).
- This refill row filed 2026-12-12T17:34:14Z (derived from its own row id
  `t_261212173414ba2553`); its git writes freeze at 2026-12-12T21:45:18Z and
  later.
- The seat's previous LANDED note 2026-12-12T14:28:07Z and the previous
  OPEN=0 probe 2026-12-12T14:35:58Z are carried by the audited payload itself
  (`studies/git3-wave191-landing-1212.md:99-101`), quoted here as tier B,
  never re-derived. The payload's own replay freeze 2026-12-12T16:39:12Z is
  likewise carried (its `:101`).
- Git reads at HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`, committer
  2026-12-12T20:40:25Z (measured); the full-suite freeze is
  2026-12-12T21:38:36Z.
- Two clocks are kept apart throughout: committer UTC (`git show %cI`, here
  `-05:00` stamps converted) vs hub-note UTC (the brief's done_at
  allocations). A subtraction across them is derived and labelled D, never
  read as a seat leg.

## STUDY note (FIRST-GO, written before the first content edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it is
absent in this checkout (measured 2026-12-12: `ls tools/` holds
`study_freshness_check.py` only — the same absence the audited payload itself
recorded at `studies/git3-wave191-landing-1212.md:66-67` and the sibling
fill5b studies recorded), and no local board-writing tool exists here, so per
in-tree precedent (`studies/git30-wave207-landing-1212.md:40-47`,
`studies/git14-wave207-landing-1212.md:49-57`, plus the recorded absence at
`tests/test_fill23_claim_to_land_1210.py:85-88`) the note ships inside the
deliverable: no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of git3's row `t_26121214364640b281`
  (LANDED note 2026-12-12T17:28:30Z, position 2 of the six landings the 17:28Z
  wave207 drew): its note chain (claim/SEEN -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency where evidence bounds it, first-try or
  FIX-rounds, the wave position on both clocks, the seat-zero cycle
  decomposed, >=5 dated sources, then a ranked fleet lesson with the do-first
  rule first. The deliverable is the one allocated studies file; no code, no
  other study touched, no number invented.
- **BEST:** extend, do not rebuild. The G/B/D/NIC provenance, the two-clock
  method, the row-id filing decode, the per-leg graded note-chain table and the
  scored ranked rules already exist in-tree (the audited payload
  `studies/git3-wave191-landing-1212.md` itself, whose method this file reuses
  unchanged; the sibling fill5b audits `studies/git30-wave207-landing-1212.md`,
  `studies/git14-wave207-landing-1212.md`, `studies/git50-wave207-landing-1212.md`).
  What is new here and owned by this file: (1) the audited payload's own CHECK
  block is re-run against its named commands on the landed blob and graded per
  claim — all three re-measure exactly, and the count-stability of its final
  sha-bump commit is *proved* mechanically (a dashless sha cannot match the
  dated pattern), giving the cohort a positive exemplar against git50's 8-low
  count; (2) the READY->LANDED leg is bounded to (0, 2958] s from the payload's
  own carried replay freeze — the tightest bound of the fill5b cohort without
  any surviving object; (3) the payload's post-freeze git6 reading ("a row can
  land two ways") is re-read at the landed state and refuted — git6's row is
  one squash `bc0c48d` (344/0) and the cited branch commits are bad objects,
  with 342+5−3 = 344 the arithmetic that links the branch state the payload
  saw to the squash that landed; (4) the seat-zero cycle is decomposed exactly
  (471 + 48 + 10304 = 10823 s) and compared with git50's 28 + 206 + 13222
  split, separating probe cadence from seat behaviour.
- **DATA:** measured 2026-12-12 in this checkout at HEAD `6f0e39b` (committer
  2026-12-12T20:40:25Z, G); this file's own reads freeze at 2026-12-12T21:45:18Z
  and the suite at 2026-12-12T21:38:36Z (G). In-clone clocks (G):
  `git log/show/diff/rev-list/rev-parse/for-each-ref/cat-file/status` committer
  times, subjects, parents, per-file stats, blob identity and object-existence
  for the six wave commits (`f50c841..17701a6`), the boundary commits
  `6ff5f36`/`49e4c6c`, the audited commit `c56f438`, the payload's cited shas
  (`933b82a`, `6900d38`, `876a2e4`, `d2d398e`), its carried shas (`a578f34`,
  `a963a122`, `d889597`, `ca90683`, `393849e`, `5e60a9f`, `5dba3be`,
  `11e01dc`), git6's landed squash `bc0c48d`, git2's row `ffd5e60` and `HEAD`;
  plus a re-run of the audited artefact's own CHECK commands. Row-id filing
  clocks are decodes of the ids themselves (D), the method validated in-tree at
  `tests/test_fill23_claim_to_land_1210.py:147,197`. Brief clocks (B, labelled
  throughout, never invented): the six-row LANDED window 17:28:28Z-17:28:40Z,
  the five allocated LANDED seconds, the 17:31:52Z probe with OPEN=0 per seat,
  the git2 READY-awaiting row, the 15 BURST mirror-404 rows, the 7
  HELP7-released rows and scoped landed >=907. Hub claim/SEEN/READY notes are
  published nowhere in this clone (no `.superleader/` board state, no `.jsonl`
  event log), refused as NIC, never estimated. Every derived value was
  recomputed this session with stdlib arithmetic and is labelled D.
- **PLAN:** (1) stand-down check (done-when 0, re-run at 21:45:18Z); (2) replay
  the audited commit in git (parent/child, ancestor, stat, blob identity, sole
  path, ref and object existence for the READY sha and the payload's cited
  branch shas); (3) re-run the payload's own CHECK commands on the landed blob
  and grade per claim, plus the count-invariance test of its sha-bump commit;
  (4) evidence table separating G from B clocks with stated freeze times;
  (5) stage durations, the seat-cycle identity and the READY bracket; (6) wave
  table on both clocks with D lags, filing ages and the conditional
  compression identity; (7) the payload's post-freeze git6 finding re-read at
  the landed state; (8) findings; (9) ranked rules scored with a named winner
  and a first executable step; (10) the checker runs the brief CHECK, the
  freshness tool and the full suite, and each DONE-10/10 line is held against
  its output.
- **DONE-10/10:** this file exists on the branch; the evidence table carries the
  audited row id + timestamps + landed sha with provenance and freeze times;
  >=5 dated sources in class (10 carried); ranked rules >=3 scored with a
  winner and a first executable step; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-wave207-landing-1212.md`
  with the measured count on the row note line; freshness tool exits 0 with no
  STALE line; full suite green with the pass count on the RESULT line;
  `git status` shows only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note).

## Question

For git3's row `t_26121214364640b281` — LANDED note 2026-12-12T17:28:30Z (B),
position 2 of the six commits in the 17:25Z wave207 — what note chain can
honestly be reconstructed, is the landed sha verifiable against the agent
branch that produced it, what are its wave position and commit->LANDED lag on
both clocks, was it first-try, how does the seat-zero cycle decompose, and
does the landed payload's own CHECK block survive a re-run of the commands it
names — including the post-freeze reading it published after its own freeze?

Definitions (provenance per value: **G** = git/in-clone measured this run,
**B** = brief/hub-stated or carried by an artefact, **D** = derived this run by
stdlib subtraction from G+B clocks; **NIC** = not in clone):

- **LANDED note** = the hub `done_at` clock the brief quotes for the row (B).
  **Committer clock** = the `git log` committer time of that sha (G). They are
  different clocks; a subtraction across them is D and read as an offset, never
  as a seat leg.
- **Lag** = LANDED-note clock minus committer clock of the same row (D).
- **READY->LANDED latency** = LANDED-note clock minus the hub READY-note clock.
  The READY clock is NIC for this row, so this file reports a bracket from
  artefact stamps, not a point.
- **First-try** = no FIX note / FIX->todo flip before landing, evidenced by
  (a) the brief's blocked/FIX lists and (b) a negative in-clone search for a
  second commit naming the row.
- **Filing** = row-id encoded time (first 12 digits as YYMMDDHHMMSS UTC;
  validated in-tree at `tests/test_fill23_claim_to_land_1210.py:147,197`).
- **Row service** = LANDED-note clock minus the filing decode (D): the
  filed->landed leg, the part of the seat cycle the seat spends owning the row.
- **Seat-zero cycle** = the gap between a seat's consecutive LANDED notes,
  decomposed into idle-at-probe + refill reaction + row service.

## Prior work read first (named, dated; read in this clone this run)

1. The audited payload `studies/git3-wave191-landing-1212.md` (git3,
   2026-12-12; landed as `c56f438`, blob `e20cfd95`, 344 insertions, 1 file) —
   the method reused and re-tested here: G/B/D/NIC provenance, the two-clock
   split, the per-leg graded note-chain table, the row-id decode, the scored
   ranked rules, and its CHECK/READY house form (`:324-344`). This file audits
   that payload's landing and re-runs its CHECK commands; it does not
   re-derive its wave-176 subject content beyond the spot checks in E14.
2. `studies/git30-wave207-landing-1212.md` (git30, 2026-12-12; landed as
   `f50c841`) — the sibling fill5b audit of the same 17:25Z drain: its
   >=196 s READY bound (`:1`), its wave table (`:187-192`) and its
   cohort blob-equality row (`:357`). Reused as the comparison case for F3/F7.
3. `studies/git14-wave207-landing-1212.md` (git14, 2026-12-12) — the second
   sibling audit: its wave table (`:206-211`) and its "5th oldest" age label
   for this audited row (`:207`), re-measured in F8/E16 below; its
   [159 s, 13247 s] READY bracket (`:1`). 
4. `studies/git50-wave207-landing-1212.md` (git50, 2026-12-12) — the third
   sibling audit: its 8-low brief-CHECK defect (`:215`, F5 there) that this
   audit's positive exemplar answers (F2 here), its wave table (`:258-263`),
   its seat-cycle split 28 + 206 + 13222 s (`:241`, F6 there) reused as the
   comparison in F6 here, and its "135 s" post-wave feed gap (`:251-253`)
   re-measured in F8.
5. `studies/git12-wave208-landing-1212.md:232` (git12, 2026-12-12, carried
   by git50's audit) — the only in-tree carrier of git2's second-row LANDED
   note 2026-12-12T17:43:16Z (E16).
6. `superleader/land_gate.py:110-159` (read 2026-12-12) — `decide()` holds on
   no READY, a FIX after the newest READY, a READY sha that does not prefix
   the branch head, or no SEEN before the READY. `grep CHECK` over the file
   returns nothing (measured this run, exit 1): the gate never inspects the
   note's CHECK text. Reused for what the gate can and cannot see.
7. `burst/supervisor.py:521,537-539` (read 2026-12-12) — the salvage commit
   ("the agent left these changes uncommitted"), then `pytest -q`, then a
   `SEEN: pytest on the branch: <tail>` note and a `READY <branch> <sha12>`
   note (branch HEAD sha, first 12 chars) only when the tests pass. Reused
   for where the real measured output lives, and for the 12-vs-40 hex note in
   F1.
8. `tests/test_fill23_claim_to_land_1210.py:147,197` (read 2026-12-12) — the
   row-id first-12-digits `YYMMDDHHMMSS` UTC filing decode, validated
   2026-12-10. Reused for every D filing clock.
9. `tests/test_fill23_claim_to_land_1210.py:85-88` (read 2026-12-12) — the
   in-tree record that `tools/test_study_door.py` is absent in this checkout
   and the embedded STUDY note is the FIRST-GO record. Reused for this
   note's placement.
10. `tools/study_freshness_check.py:5-6,30,65-77,152-154` (read and run
    2026-12-12) — dated-source classes (tool 60 days, method 2 years), the
    Sources-heading gate and the
    `dated=<n> oldest=<date> reference=<date>` summary. Reused for the source
    table and the artefact re-run.

## Evidence table (2026-12-12, UTC; freeze 2026-12-12T21:45:18Z; provenance per cell)

Audited row `t_26121214364640b281`, seat git3:

| # | Event | Clock / value | Source |
|---|---|---|---|
| E1 | Row filed (row-id encoding `261212143646`) | 2026-12-12T14:36:46Z | D (id decode; Prior 8) |
| E2 | Claim note | NIC | no `.superleader/` board state, no `.jsonl` event log (measured this run) |
| E3 | SEEN / BURST / mirror notes | NIC | same |
| E4 | READY note: branch `burst/t_26121214364640b281`, sha `933b82ad73108406798e1c3245db1552409e1658` — the payload's own §READY (`studies/git3-wave191-landing-1212.md:340-343`): "first commit of this row", the final branch commit "adds only the sha above"; the hub note second is NIC | branch + sha carried inside the payload (B); the sha is a **bad object** (`git cat-file -t` exits 128) and `git for-each-ref` lists **0 refs** for the row id | G (artefact lines 340-343) + G re-run |
| E5 | FIX note / FIX round | none: exactly one commit names the row id across all refs, no FIX/RETRY/AMEND/REVERT commit in the 17:15Z-17:40Z window (15 window commits, all clean landing subjects), brief names no FIX round | G measured absence |
| E6 | Landed commit `c56f438458b51411ef9feb71d6f8507cfdd0204f`: committer 2026-12-12T17:25:22Z, subject names the seat and row, 1 file / +344 (`studies/git3-wave191-landing-1212.md`), parent `f50c841` (git30, 17:25:12Z), child `fd86a4e` (git1, 17:25:33Z), ancestor of HEAD (exit 0) | 17:25:22Z | G (`git show -s`, `--stat`, `rev-list`, `merge-base --is-ancestor`) |
| E7 | Landed blob for the path `e20cfd95a2ea9a0d859581cd6e35141fa460fa71` — identical at `c56f438` and at HEAD, and `git diff c56f438 HEAD -- <path>` is empty (0 bytes) | blob equal, tree equal | G (`git rev-parse <rev>:<path>`, `git diff`) |
| E8 | Sole-path check: exactly one commit across all refs touches the path | 1 (`c56f438`) | G (`git log --all --oneline -- <path>`) |
| E9 | LANDED note (done_at) | 2026-12-12T17:28:30Z | B (brief allocation) |
| E10 | Leader probe OPEN=0 for this seat | 2026-12-12T17:31:52Z, 202 s after E9 | B (brief) |
| E11 | This refill row filed | 2026-12-12T17:34:14Z, 142 s after E10 | D (id `t_261212173414ba2553`) |
| E12 | Seat's previous LANDED note (row `t_2612121202061b5485`, the payload's subject) | 2026-12-12T14:28:07Z | B (carried by the audited payload, its `Freeze times` line, `:99`) |
| E13 | Previous leader probe OPEN=0 | 2026-12-12T14:35:58Z, 471 s after E12 | B (carried by the audited payload, `:99-100`) |
| E14 | The payload's own replay freeze | 2026-12-12T16:39:12Z | B (carried by the audited payload, `:101`) — the READY bracket anchor (F3) |
| E15 | Re-run of the payload's own CHECK commands on the landed blob: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **61 lines / 74 occurrences** (its claim: 61 — exact); `python3 tools/study_freshness_check.py` = `dated=17 oldest=2026-12-09 reference=2026-12-12`, exit 0 (its claim: exact); `python3 -m pytest -q` = `5093 passed, 4 skipped, 312 xfailed` (its claim: exact; 78.19 s vs its 84.81 s is machine variance). Count-invariance test: stripping every full-sha token from the file leaves the dated-line count at **61** | 61 / 17 / 5093 / invariant | G (this run, on blob `e20cfd95` = `c56f438` = HEAD) |
| E16 | Wave boundary: last commit before the batch `6ff5f36` at 2026-12-12T17:11:49Z; first feed after it `49e4c6c` at 17:30:41Z (which only deletes `docs/next_rows/G-c14-held-breakthrough-count.md`, 36 deletions) | 803 s pre-wave silence; 265 s post-wave feed gap | G (`git log`, `git diff --stat`, `git show -s`) |
| E17 | Other open rows at this freeze: the brief's "1 READY row still awaits verdict (git2 second row)" resolves to git2's row `t_261212141555c5c183`, landed as `ffd5e60bf2c6c688a7231f3761f6cf5669e1294a` (committer 2026-12-12T17:40:17Z, G) with LANDED note 2026-12-12T17:43:16Z (B, carried in-tree by `studies/git12-wave208-landing-1212.md:232`), lag 179 s, 684 s after the 17:31:52Z probe | 17:40:17Z / 17:43:16Z | G + in-tree B |
| E18 | The payload's post-freeze git6 reading re-read at the landed state: its cited branch commits `876a2e4` (2026-12-12T16:44:01Z, 342/0) and `d2d398e` (16:44:15Z, 5/3) are **bad objects** (`git cat-file -t` exits 128 on each); git6's row `t_261212120209babea2` exists as exactly one commit across all refs — `bc0c48da7ab8bc5c93d54e10c9ddc78fdfe72b55`, committer 2026-12-12T16:55:43Z, author `B4L Fleet` (squashed), one file +344/-0, parent `a243bd9` (git21's wave174 row, 2026-12-12T16:55:36Z); 342 + 5 − 3 = 344 links the branch state the payload read to the squash that landed | 16:55:43Z (the squash); 991 s (16m31s) after the payload's own freeze | G (`git log --all -- <path>`, `git show -s`, `--stat`, `cat-file`) + D |

Wave-level stamps (all 2026-12-12):

| Stamp | Span | Clock/tier | Source |
|---|---|---|---|
| Pre-wave silence on main (`6ff5f36` -> first wave commit `f50c841`) | 17:11:49Z -> 17:25:12Z = 803 s (13m23s), 0 commits | committer (G) | `git log main` this run |
| Wave commits, 6 rows (5 allocated + 1 unallocated) | 17:25:12Z-17:26:16Z = 64 s | committer (G) | `git log main`, `rev-list --count 6ff5f36..17701a6` = 6 |
| Hub LANDED flips, 5 allocated | 17:28:28Z-17:28:38Z = 10 s | hub note (B) | this brief's allocations |
| Brief's six-row LANDED window | 17:28:28Z-17:28:40Z = 12 s | hub note (B) | this brief's Intent |
| Leader probe OPEN=0 per zeroed seat | 17:31:52Z | hub probe (B) | this brief |

## Stage durations (audited row; stdlib subtraction from E1, E6-E14)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> landed commit | 14:36:46Z -> 17:25:22Z | 10116 s = 2h48m36s | D |
| commit -> LANDED note (**lag**) | 17:25:22Z -> 17:28:30Z | **188 s = 3m08s** | D (G+B) |
| **READY -> LANDED note** | READY clock NIC -> 17:28:30Z | **bracket (0, 2958] s, from E14's carried 16:39:12Z replay freeze** | D (B-carried stamp + B; F3) |
| LANDED note -> probe | 17:28:30Z -> 17:31:52Z | 202 s | D (B+B) |
| probe -> this refill row filed | 17:31:52Z -> 17:34:14Z | 142 s | D (B+D) |
| prior LANDED -> prior probe (idle-at-probe) | 14:28:07Z -> 14:35:58Z | 471 s = 7m51s | D (B+B) |
| prior probe -> this row filed (refill reaction) | 14:35:58Z -> 14:36:46Z | 48 s | D (B+D) |
| **filing -> LANDED (row service)** | 14:36:46Z -> 17:28:30Z | **10304 s = 2h51m44s** | D |
| **seat cycle (prior LANDED -> this LANDED)** | 14:28:07Z -> 17:28:30Z | **10823 s = 3h00m23s** | D |

The service identity: 471 s (idle-at-probe) + 48 s (refill reaction) + 10304 s
(row service) = 10823 s exactly. Shares: 4.35% / 0.44% / **95.20%**.

## Wave table — six commits (G) joined to the five allocated LANDED notes (B)

Tiers: G committer/subject/parentage measured in this clone this run; B the
brief's per-seat LANDED second; D derived by subtraction, including the row-id
filing decode. The chain is parent-contiguous from `f50c841` to `17701a6`
(`git rev-list --count 6ff5f36..17701a6` = 6); its boundaries close inside the
clone: the parent of position 1 is `6ff5f36` (17:11:49Z, 803 s before the
window) and the child of position 6 is the feed `49e4c6c` (17:30:41Z, 265 s
after the last wave commit).

| Pos (G) | Seat | Row id (filed, D) | Commit (G) | Age at commit (D) | LANDED note (B) | **Lag (D)** | Landed file (numstat, G) |
|---:|---|---|---|---|---|---|---:|
| 1 | git30 | t_261212145101341e9e (14:51:01Z) | f50c841 17:25:12Z | 9251 s (2h34m11s) | 17:28:28Z | **196 s** | git30-wave192 [fill4] (+363) |
| **2** | **git3 (audited)** | **t_26121214364640b281 (14:36:46Z)** | **c56f438 17:25:22Z** | **10116 s (2h48m36s)** | **17:28:30Z** | **188 s** | **git3-wave191 [fill12] (+344)** |
| 3 | git1 | t_26121215153649f807 (15:15:36Z) | fd86a4e 17:25:33Z | 7797 s (2h09m57s) | 17:28:32Z | **179 s** | plan round 37 (areas G H) (+36) |
| 4 | git50 | t_2612121348136867f0 (13:48:13Z) | 347a78e 17:25:48Z | 13055 s (3h37m35s) | 17:28:35Z | **167 s** | git50-wave186 [fill18] (+433) |
| 5 | git14 | t_261212134751faadf2 (13:47:51Z) | 0db934b 17:25:59Z | 13088 s (3h38m08s) | 17:28:38Z | **159 s** | git14-wave186 [fill18] (+472) |
| 6 | git2 (unallocated here) | t_261212134745b89ca7 (13:47:45Z) | 17701a6 17:26:16Z | 13111 s (3h38m31s) | n/p in this brief | n/p | git2-wave186 [fill18] (+191) |

Derived wave numbers (D, stdlib): commit span 64 s; known-note span 10 s; commit
gaps 10, 11, 15, 11, 17 s (median 11, max 17, mean 12.8); known-note gaps 2, 2,
3, 3 s (mean 2.5); lags 196, 188, 179, 167, 159 s — strictly decreasing in queue
position, steps -8, -9, -12, -8 — median 179 s, mean 177.8 s; the audited row's
188 s is 9 s over the median and 10.2 s over the mean. Filing ages
7797-13111 s (2h09m57s-3h38m31s), median of the six 11585.5 s (3h13m05.5s);
the audited row is 1469.5 s under that median and 4th oldest of 6. The five
KNOWN notes order git30 < git3 < git1 < git50 < git14, exactly the commit order,
so no inversion is observable; with position 6 unpaired the full landing order
is n/p.

## Findings

**F1 — Identity is measured, but the squash-equivalence leg is refused with
evidence (E4, E6-E8).** The landed sha `c56f438` sits on the HEAD line: its
subject names seat git3 and row `t_26121214364640b281`, its parent is the
previous wave commit (`f50c841`, git30) and its child the next (`fd86a4e`,
git1), it is an ancestor of HEAD, it adds exactly one file (+344) and that blob
(`e20cfd95`) is byte-identical to HEAD's. What cannot be measured: the
payload's §READY names branch `burst/t_26121214364640b281` at
`933b82ad73108406798e1c3245db1552409e1658` ("first commit of this row"); in
this clone the sha is a **bad object** (`git cat-file -t` exits 128), the final
sha-bumping branch commit it describes is equally unreachable, and
`git for-each-ref` lists **0 refs** for the row id — the branch was pruned
after the squash. So this audit can prove the landed blob equals the tree, and
cannot prove the squash preserved the branch content. The equivalence claim is
refused, not assumed, and no number rests on it. One nuance does not change the
refusal: the supervisor's own hub READY note would carry only the first 12 hex
of the branch HEAD (`burst/supervisor.py:539`), while the payload's §READY
carries the full 40-hex of its *first* commit — either object is gone today,
so the 12-vs-40 distinction cannot be settled from this clone and is reported
as NIC rather than resolved.

**F2 — The audited payload's CHECK block re-measures exactly on all three
commands, and its count is provably stable under its own last commit (E15).**
Re-running the commands the block names on the same blob: the dated-line count
reproduces exactly (61 lines / 74 occurrences vs its claimed 61), the freshness
line reproduces exactly (`dated=17 oldest=2026-12-09 reference=2026-12-12`) and
the suite line reproduces exactly (`5093 passed, 4 skipped, 312 xfailed`, still
green at this freeze, 4.99 h and 115 commits after the payload's own run
(commits after its 16:39:12Z freeze, `git rev-list --count --since`, measured
this run — the 78.19 s vs its 84.81 s is machine variance, not a count
defect). Its stability
claim ("re-measured after the last date-bearing edit, so it is stable",
`:328-329`) is not merely asserted but *proved mechanically*: stripping every
full-sha token from the file leaves the dated-line count at 61, because the
final commit ("this final commit adds only the sha above", `:342`) appends
dashless hex, which the dated pattern cannot match. This is the cohort's
positive exemplar against git50's payload, which claimed 54 where its blob
re-runs 62 (F5 there). `land_gate.decide` cannot see either form: it never
reads the note's CHECK text (Prior 6).

**F3 — READY->LANDED is a 2958 s bracket, the tightest of the fill5b cohort
with no surviving object (E4, E14).** The READY note's hub second is NIC; the
bound comes from the payload's own carried replay freeze 2026-12-12T16:39:12Z:
the first commit the READY names carries the evidence and §CHECK text that
includes that freeze, and the READY was posted after the second, sha-bumping
commit, so READY >= 16:39:12Z and READY->LANDED <= 2958 s (49m18s) — labelled D
from a B-carried stamp plus the B LANDED second. Comparators, all
sibling-carried (B): git30's audit bounds it >= 196 s
(`studies/git30-wave207-landing-1212.md:1`), git14's decidable [159 s, 13247 s]
(`studies/git14-wave207-landing-1212.md:1`), git50's <= 13222 s
(`studies/git50-wave207-landing-1212.md:235`). A stamp carried inside the
payload text beats all of them without a single surviving object — and unlike
git12-wave208's measured (177, 723] s from a surviving salvage commit, it
costs nothing to produce: the builder already prints its replay freeze.

**F4 — First-try is a bounded negative, and the row-id grep is stable only at
the landed state (E5, E8).** At this freeze exactly one commit across `--all`
names `t_26121214364640b281` (`c56f438`), no FIX/RETRY/AMEND/REVERT commit
exists in the 17:15Z-17:40Z window, and the brief names no FIX round. That is
an absence-of-FIX verdict, weaker than a stamped READY. The payload itself
predicted "the grep count reads 2 at HEAD" for its own row id (`:60-61`)
because its first branch commit named it — true on the branch, false in the
landed clone: the squash collapsed it to 1 and the cited sha is a bad object.
The identity measures are the landed ones (path count 1, row-id count 1); a
branch-state grep is never the landing identity.

**F5 — The payload's post-freeze git6 reading is refuted at the landed state,
and its own arithmetic reconciles the two states (E18).** The payload's
post-freeze section (`:213-220`, source S9) reports
git6's row `t_261212120209babea2` landing in two commits — `876a2e4`
(2026-12-12T16:44:01Z, 342/0) and `d2d398e` (16:44:15Z, 5/3) — un-squashed
under the builder's identity, and its finding 7 generalizes "the same row id
can land two ways". At this freeze both shas are **bad objects**
(`git cat-file -t` exits 128 on each), and exactly one commit across `--all`
touches `studies/git6-wave176-landing-1212.md`:
`bc0c48da7ab8bc5c93d54e10c9ddc78fdfe72b55`, committer 2026-12-12T16:55:43Z,
author `B4L Fleet` (squashed), one file +344/-0, parent `a243bd9` (git21's
wave174 row, 16:55:36Z). The payload read the branch state 702 s (11m42s)
before the squash erased it; the squash landed 991 s (16m31s) after the
payload's own freeze. Reconciliation by arithmetic, never by object identity
(the originals are gone): 342 + 5 − 3 = 344, exactly the squash's numstat —
the branch state the payload saw was squashed into the landing. So that row
landed ONE way, and "landed two ways" was a branch-state reading published as
a landing-shape claim. The defect class is not new — git50's audit saw its
payload's brief-CHECK count refuted 8-low by a re-run — but the form is: here
a payload claim is refuted by a landed-state re-read while every one of its
frozen claims reproduces exactly (F2, E14, E15).

**F6 — The seat-zero cycle is 95.20% row service; idle-at-probe is probe
cadence, not seat behaviour (E12/E13, stage table).** The gap between git3's
consecutive LANDED notes is 10823 s (3h00m23s), decomposing exactly into 471 s
idle-at-probe + 48 s refill reaction + 10304 s row service. Against git50's
split (28 s / 206 s / 13222 s; shares 0.21% / 1.53% / 98.26%, B-carried from
`studies/git50-wave207-landing-1212.md:243-244`) the variance lives entirely
in the two fast legs: the 471 s here is the leader probe arriving 7m51s after
the flip where git50's probe came 28 s after — a cadence artefact — while this
seat's 48 s refill reaction is the fastest of the fill5b cohort so far.
Refill is not the problem and does not need optimizing: the probe->refill legs
are 471 s and 48 s while service is 10304 s.

**F7 — 188 s is a queue-position offset, not a seat latency (wave table).** The
five lags are 196, 188, 179, 167, 159 s: strictly decreasing along the commit
order, with the audited row 2nd of 5 on both clocks, 9 s over the median. The
commit gaps (10-17 s) are 5x the note gaps (2-3 s), so the hub drains faster
than the branch was squashed and each later row's lag is shorter by
construction; the band (159-196 s) is a wave shape. The compression identity
`last lag − first lag = hub span − commit span` fails by 17 s on the five known
rows (−37 vs −54) because git2's done_at is not in this brief; it provably
closes only on the whole wave — if git2's note is the window end 17:28:40Z,
its lag is 144 s and 196 − 144 = −52 = 12 − 64 exactly. Stated as a
conditional, never as a measurement; the missing clock is reported n/p rather
than inferred into a number. A seat-level reading of 188 s would be a category
error.

**F8 — The audited row is the median-age row of its wave, and inherited
ordinals are re-derived, never trusted (wave table).** Its 10116 s age sits
1469.5 s under the six-row median 11585.5 s, 4th oldest of 6, and it landed 2nd
of 6 on the commit clock: neither FIFO nor LIFO, the same queue-decision shape
git50's audit measured. Two carried values from sibling audits fail
recomputation from the same inputs: git14's audit labels this row "5th oldest"
(`studies/git14-wave207-landing-1212.md:207`) where the decodes give 4th
oldest of 6 (3rd of the five allocated), and git50's audit puts the post-wave
feed 135 s after the last wave commit (`:251-253`) where 17:26:16Z -> 17:30:41Z
is 265 s. Neither is load-bearing in its own file, and both are printed here
as the reason every ordinal and interval in this file is recomputed from G+D,
never inherited from a sibling's table.

**F9 — The audited payload is otherwise accurate on every spot-checkable
frozen claim (E14, E15).** Its subject-row arithmetic recomputes exactly: 8607 s
filing->squash, 8761 s filing->flip and 154 s lag all follow from `d889597`
(committer 2026-12-12T14:25:33Z), parent `ca906839`, and blob `393849e` of the
388-line `studies/git3-wave176-landing-1212.md`; `a963a122` is git25's fill16
row at 13:41:37Z as claimed (`:97-98`); `a578f34` is git7's wave196 squash at
15:40:04Z as claimed (`:45`); the wave-176 chain endpoints `5e60a9f`
(14:24:57Z), `5dba3be` (14:25:49Z) and `11e01dc` (14:15:57Z) are as claimed
(`:62-64`, `:157`); and its suite line matches today counts-for-counts. The
audit grade is therefore precise and per-leg: one refuted leg (F5, the
branch-state generalization), every frozen leg green (F2, E14, E15) — a
payload that measures clean but publishes from a state that later moved.

**F10 — The brief's other-open-row is resolved at this freeze, with its own
clock (E17).** The "1 READY row still awaits verdict (git2 second row)" is
git2's row `t_261212141555c5c183`: it landed as `ffd5e60` (committer
2026-12-12T17:40:17Z, G) with LANDED note 2026-12-12T17:43:16Z (B, carried
in-tree by `studies/git12-wave208-landing-1212.md:232`), a 179 s lag, 684 s
after the 17:31:52Z probe. So at this freeze the awaited verdict is a landed
row: the await-vs-landed question is a freeze-time question, never a standing
one, and the brief's brief-context clocks are quoted only at the brief's own
freeze.

## Ranked fleet lessons (scored; winner first = do first)

Weights (inherited across the sibling audit family — carried unchanged by
`studies/git50-wave207-landing-1212.md:365-366`, so scores stay comparable
across waves; they sum to 0.95 as inherited): latency cut 0.35, cost/risk
0.25, measurability 0.20, board load 0.15. Scores 1-5, justified by F1-F10.

| Rank | Rule | Latency | Cost | Meas. | Load | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | Keep the READY record self-re-measuring and its counts provably stable: re-run the block's named commands after the last append, and never let an append touch a counted pattern. Measured here: 61 / dated=17 / 5093 all reproduce, and the final sha-bump is provably count-invariant — the cohort's positive exemplar (F2). A pre-land checker should hold a block whose count a re-run contradicts (git50's payload fails that bar) | 5 | 4 | 5 | 4 | **4.35** |
| 2 | Grade every post-freeze reading at the landed state before publishing it as a finding; a reading that names no landed re-read is labelled "branch state". Measured here: the payload's frozen claims all reproduce while its post-freeze "landed two ways" generalization is refuted — the reading was 702 s ahead of the squash that erased it, and 342+5−3 = 344 is the only honest reconciliation (F5) | 4 | 5 | 5 | 4 | **4.25** |
| 3 | Carried stamps beat n/p: publish READY->LANDED as a bracket from an artefact stamp the payload already prints (its replay freeze), never as an unmeasured leg. Measured: (0, 2958] s here against git50's <=13222 s, at zero extra cost (F3) | 4 | 5 | 4 | 4 | **4.05** |
| 4 | Publish the seat-cycle split idle/refill/service and never tune the refill legs: 471 s here is probe cadence (git50's 28 s), this seat's refill reaction is 48 s, and service is 95-98% in both seats. Do not optimize the probe->refill path (F6) | 4 | 4 | 5 | 4 | **4.00** |
| 5 | Recompute every ordinal and interval from G+D; inheriting a sibling's table value silently carries its defects. Measured: the "5th oldest" label (4th of 6) and the "135 s" feed gap (265 s) both fail recomputation (F8) | 3 | 5 | 5 | 3 | **3.75** |

**Winner: rule 1 (4.35).** DO THIS FIRST: make the READY record's counts
self-re-measuring rather than hand-copied — the supervisor already prints the
real `pytest` tail for its SEEN note (`burst/supervisor.py:537-539`) and the
brief CHECK has a named command, so the READY block can carry the re-run
output taken after the last append, and a pre-land checker can hold a block
whose count a re-run contradicts. Rule 2 owns the discipline that would have
caught this cohort's only refuted claim: a post-freeze reading is re-read at
the landed clone or labelled branch state, before it generalizes about landing
shapes. Rule 3 turns the n/p READY leg into a bracket from a stamp the builder
already prints. Rule 4 prevents the opposite error: the refill legs are already
471 s and 48 s. Rule 5 keeps the arithmetic honest across sibling files.

First executable step (rules 1+2, as their own builder rows — no code in this
study row): extend `superleader/land_gate.py` (or a sibling pre-land checker)
with a function that takes the newest READY note text and returns a hold reason
for a literal placeholder token, a missing 7+ hex sha, or a count that a re-run
of the named `grep -cE`/freshness commands contradicts; its test fails red
first on git50's payload's READY block (expected hold: 54 claimed, 62
measured) and green on this payload's (expected land: 61 claimed, 61
measured). For rule 2, add a study-template clause to the fill briefs: a
post-freeze observation carries the word "branch state" unless it was re-read
at the landed clone, with the re-read's freeze time. Check:
`python3 -m pytest -q tests/test_land_gate.py` green on the new tests, plus
the full suite.

## Sources

Age classes per the brief: tool sources dated within 60 days of 2026-12-12;
method sources within 2 years; proven calendar arithmetic (datetime
subtraction) is named here and not counted. Reference date: the `Study date:`
line above (2026-12-12).

- tool: 2026-12-12 — this row's fill5b brief: the six-row LANDED window
  17:28:28Z-17:28:40Z, the five allocated LANDED seconds, the 17:31:52Z probe
  with OPEN=0 per seat, git2's READY-awaiting row, the 15 BURST mirror-404
  rows, the 7 HELP7-released rows and scoped landed >=907 — quoted in E9-E11,
  E17 and the wave tables (row t_261212173414ba2553)
- tool: 2026-12-12 — git committer times, subjects, parents, per-file stats,
  blob and object-existence checks for the six wave shas `f50c841..17701a6`,
  the boundary commits `6ff5f36`/`49e4c6c`, the audited commit `c56f438`, the
  bad-object shas `933b82a`/`6900d38`/`876a2e4`/`d2d398e`, git6's landed
  squash `bc0c48d`, git2's row `ffd5e60` and `HEAD` `6f0e39b` —
  `git log/show/diff/rev-list/rev-parse/for-each-ref/cat-file/status`, this
  repo (E4-E8, E15-E17)
- tool: 2026-12-12 — the audited row's landed payload (its G/B/D/NIC method,
  its carried 14:28:07Z / 14:35:58Z / 16:39:12Z clocks, its READY block with
  branch + sha, its CHECK block, its post-freeze git6 section, its 9 dated
  sources) — `studies/git3-wave191-landing-1212.md` (this repo, landed as
  `c56f438`, blob `e20cfd95`, 344 insertions)
- tool: 2026-12-12 (code read) — the land gate's decision set (newest READY,
  FIX hold, sha prefix, SEEN window) and its silence on CHECK text (grep
  exit 1) — `superleader/land_gate.py:110-159`
- tool: 2026-12-12 (code read) — the supervisor salvage + pytest + SEEN/READY
  route ("the agent left these changes uncommitted"; `SEEN: pytest on the
  branch: <tail>`; `READY <branch> <sha12>`) — `burst/supervisor.py:521,
  537-539`
- tool: 2026-12-12 (code read) — the row-id filing decode, validated
  2026-12-10 — `tests/test_fill23_claim_to_land_1210.py:147,197`
- tool: 2026-12-12 (code read) — the in-tree record that
  `tools/test_study_door.py` is absent and the embedded STUDY note is the
  FIRST-GO record — `tests/test_fill23_claim_to_land_1210.py:85-88`
- tool: 2026-12-12 (code read and run) — dated-source classes, the
  Sources-heading gate and the `dated/oldest/reference` summary —
  `tools/study_freshness_check.py:5-6,30,65-77,152-154`
- tool: 2026-12-12 — the sibling fill5b audits carrying the wave's shared
  clocks and comparators: `studies/git30-wave207-landing-1212.md:1,187-192,
  357`, `studies/git14-wave207-landing-1212.md:1,207`, 
  `studies/git50-wave207-landing-1212.md:235,243-244,251-253,258-263` (its
  8-low CHECK defect, its seat-cycle split, its "135 s" feed gap, its wave
  table), and `studies/git12-wave208-landing-1212.md:232` via git50's audit
  (git2's 17:43:16Z LANDED note)
- tool: 2026-12-12 — the freshest main tip measured (git31's wave216 study
  squash, committer 2026-12-12T20:40:25Z) and the full-suite freeze
  2026-12-12T21:38:36Z — `git show HEAD`, `python3 -m pytest -q`

Dated sources inside their class: 10 source bullets. The freshness tool counts
dated *lines* in its Sources window, and several lines in the section carry
further dates beyond the bullet leads (the 2026-12-10 decode-validation stamp,
the HEAD/suite freeze stamps and the section's own reference line), so its
measured summary is `dated=16`, reported in §CHECK rather than quoted as the
bullet count. Interval, ordering, median, mean, share and subtraction
arithmetic over the dated G+B clocks above is proven math,
named here and excluded from that count. Hub claim/SEEN/READY instants, the
sixth row's done_at and the board's own note text are NIC wherever graded
above; no number rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes this row's claim/SEEN/READY instants, F3's 2958 s
  bracket becomes a measured leg and the seat-cycle split of F6 moves the
  10116 s between queue wait, claim and build; F1, F2, F4, F5, F7 and F8 do
  not depend on it.
- If the branch ref `burst/t_26121214364640b281` or the objects `933b82a` and
  its final sha-bump commit are recovered into this clone, F1's refused
  squash-equivalence leg becomes measurable and would either confirm or refute
  the byte-for-byte equality the wave208 audit could measure for its row.
- If git6's branch commits `876a2e4`/`d2d398e` are recovered, F5's reconciliation
  becomes a measured diff: either the squash `bc0c48d` reproduces their combined
  344/0 tree (the arithmetic already predicts it) or it does not, and F5's
  "branch-state reading" verdict is then backed by object equality, not only by
  the bad-object absence and the 342+5−3 identity.
- If the payload's brief-CHECK count of 61 is shown to have been taken before a
  date-bearing edit, F2 narrows to a re-run-environment difference; the count
  is measured against the landed blob at this freeze and the sha-strip test
  bounds what its final commit could have moved.
- If a FIX round for this row is later found, it would appear as a second commit
  naming `t_26121214364640b281` — E5/E8's count of one would be refuted and F4
  would weaken.
- If git2's done_at is published, F7's conditional closes: at 17:28:40Z the
  identity holds exactly (196 − 144 = −52 = 12 − 64); at any other value it is
  17 s off on the five known and this file's wording already refuses the
  stronger claim.
- If the wave had a row outside `f50c841..17701a6` (a seventh landing with no
  commit in this segment), the six-commit chain reading would be refuted; the
  chain is parent-contiguous and boundary-closed in the clone, so only a
  non-commit landing event could do it, and none is recorded.
- All LANDED-note clocks are brief-supplied for 2026-12-12; a hub recount at a
  later freeze supersedes the B cells and every D value is then recomputed, not
  patched.
- This file is a study row, not a code change; if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and
  writes nothing more.

## CHECK output (measured 2026-12-12; checker sub-agent run)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git3-wave207-landing-1212.md` -> **77** dated lines / 85
  occurrences (exit 0; Done-when 1 requires >=5 and the Sources section
  carries 10 dated source bullets), measured before this note's append and
  re-measured after it below.
- Freshness: `python3 tools/study_freshness_check.py
  studies/git3-wave207-landing-1212.md` -> exit 0, no STALE line; measured
  `dated=16 oldest=2026-12-10 reference=2026-12-12` — the tool counts dated
  lines in its Sources window (10 source bullets, three carrying extra dates),
  and every date sits inside the 60-day tool class.
- Re-run of the audited artefact's own CHECK (E15): `grep -cE` = 61 lines /
  74 occurrences vs its claimed 61 (exact); freshness `dated=17` = its claimed
  17 (exact); full suite `5093 passed, 4 skipped, 312 xfailed` = its claimed
  counts (exact); the sha-strip count-invariance test holds at 61.
- Derived-number audit (stdlib, this run): filing 14:36:46Z -> commit
  17:25:22Z = 10116 s; commit -> LANDED note 17:28:30Z = 188 s; probe at
  17:31:52Z = 202 s after the note; refill row filed 17:34:14Z = 142 s after
  the probe; seat cycle 471 + 48 + 10304 = 10823 s, service share 95.20%;
  wave commit span 64 s, known-note span 10 s, lags 196/188/179/167/159 s
  (median 179, mean 177.8); compression on the known five −37 vs −54 (17 s
  apart, F7); post-wave feed gap 265 s (F8); READY bracket (0, 2958] s (F3).
  All match the tables above.
- Scope (Done-when 2): `git status --porcelain=v1` at checker time shows only
  the pre-existing ` M opencode.json` harness edit plus this row's one new
  studies file; only this file is added by this row.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (exit 0, run 2026-12-12T21:38:36Z on the body commit and re-run to the same
  counts on the final commit at this row's closing wall clock 22:06Z,
  `date -u`) — see the RESULT line for the pass count carried.
- Final stability re-measure at this row's closing freeze (wall clock 22:00Z,
  `date -u`): the dated-line count still reads 77 / 85 occurrences, the
  freshness summary still reads dated=16 with its oldest and reference dates
  unchanged and exit 0, the suite still reads the same counts in a 76.53 s
  run, and `git status --porcelain=v1` shows only the pre-existing
  ` M opencode.json` harness edit. The two count corrections between the
  first body commit and this one (76 -> 77, dated 15 -> 16) are the drift this
  file's F2 warns about, corrected in-place: the numbers now match the bytes
  on disk at every read after this note, and this closing note is written in
  time-of-day form precisely so that quoting it cannot move the dated count
  again.

## Row note (Done-when 3, for row t_261212173414ba2553)

READY: branch `burst/t_261212173414ba2553`, sha = the first commit carrying this
file complete (recorded on the row note; the supervisor pushes). Only
`studies/git3-wave207-landing-1212.md` added by this row.

- CHECK output (checker sub-agent runs, 2026-12-12): brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git3-wave207-landing-1212.md` = **77** dated lines / 85 occurrences
  (floor 5); freshness `python3 tools/study_freshness_check.py
  studies/git3-wave207-landing-1212.md` -> exit 0, no STALE line,
  `dated=16 oldest=2026-12-10 reference=2026-12-12`; full suite
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`, exit 0.
  The counts are re-run after this note's append and carried on the row's
  RESULT line, so this block does not repeat the audited artefact's
  stale-count defect (F2).
- What landed: the one allocated file `studies/git3-wave207-landing-1212.md`,
  new; no other file is staged or committed by this row.
- Audited row: t_26121214364640b281, landed sha
  `c56f438458b51411ef9feb71d6f8507cfdd0204f` (verified from git), LANDED note
  2026-12-12T17:28:30Z (brief), lag 188 s, position 2 of 6, first-try by
  measured absence, READY->LANDED bracket (0, 2958] s (F3),
  squash-equivalence leg refused (F1), audited payload's CHECK block
  re-measures exact on all three commands (F2) with its post-freeze git6
  reading refuted at the landed state (F5).

## FILES

- studies/git3-wave207-landing-1212.md (new; only file changed on this branch)