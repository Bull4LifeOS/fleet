# FIX-wave triage: grounds and recovery across the 39 fill23/fill24 FIXes of 2026-12-11 03:12:28Z-03:34:39Z — evidence and a ranked triage rule

Study date: 2026-12-11
Seat: git48 · Row: t_26121103400957c00a · Slug: `fix-wave-triage-1210`

Scope note (same ground this study is about): this worktree carries a
pre-existing unstaged `opencode.json` harness edit (1 line, `git diff
--numstat` measured 2026-12-11; seat runtime config, not row work).
DECIDED: this row neither commits nor reverts it mid-seat — the precedent is
git24's prior row, which excluded exactly that edit so its committed diff
listed one path (`studies/fix-supersession-patterns-1210.md:6-13`). Only this
study file is committed here. No `GATES.md` or other auxiliary file is
created, for the same outside-FILES reason. Scan time for every clone-side
count below: 2026-12-11T04:55:32Z–04:56:17Z (`date -u`, `git log --all`
window 2026-12-11T03:12:28Z–04:56:00Z); HEAD `a7b087c24aa0` at scan.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: of the 39 fill23/fill24 rows FIXed 2026-12-11 03:12:28Z–03:34:39Z
  (cycle61 checker count, brief-supplied), classify by FIX ground (the
  brief's candidates: outside-FILES own target, secret-scan, adds-nothing,
  evidence) and by next seat-visible event as of my scan (round-2
  SEEN/READY, silence, re-FIX); rank the triage rule: which grounds
  self-clear on re-push vs need a brief/mirror fix first.
- BEST: reuse, do not rebuild. Wave-level triage across the 39 is new; every
  ground category and every clearing move already exists: the lander FIX
  taxonomy G1-G5 (`tests/test_lander_fix_taxonomy.py:185-194`), the census
  reruns (`studies/adds-nothing-detection-1210.md:34`), the supersession
  gate (`superleader/land_gate.py:110-159`), and the four named
  predecessors (Prior work below). Cite them; add only the wave timing.
- DATA: (a) brief-supplied cycle61 anchors, labelled brief everywhere:
  39/47 FIXed (checker), 23/23 READY-any both claimed sets (reader), git23
  FIX 2026-12-11 03:13:34Z → round-2 READY 03:24:14Z, git26 READY-note-but-
  todo since 03:21:51Z, this seat's SL-E row landed 03:20:05Z (evidence
  `15a496743a8f`); (b) measured in this clone at the scan above: `git log
  --all` in the wave+recovery window, per-commit ancestry vs HEAD
  (`git merge-base --is-ancestor`), and the predecessor files cited by
  line. Hub/board notes are not in this clone, so no per-row FIX-ground
  text for the 39 is quoted or invented — that absence is stated, not
  papered over.
- PLAN: (1) confirm the slug is unused (`studies/` listed first: 121
  entries, no `fix-wave*` on 2026-12-11) and no landed commit touches it
  (`git log --all -- studies/fix-wave-triage-1210.md` empty at scan);
  (2) tabulate brief anchors and clone-visible recovery commits with row
  ids + timestamps, derived intervals labelled derived; (3) map the
  brief's four ground candidates onto G1-G5 and the land gate; (4) rank
  triage options on criteria stated before scoring; (5) run the brief
  CHECK, the freshness check and the full suite.
- DONE-10/10: this file exists on the branch; evidence tables with row ids
  + timestamps (brief rows labelled brief, clone rows measured); >= 5
  dated sources inside their age class; ranked conclusion with a named
  first step; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  committed diff vs main lists only this file; full suite green.
  (`tools/test_study_door.py` does not exist in this clone — measured
  2026-12-11 — so FIRST-GO is discharged by this note in the file, as in
  `studies/fix-supersession-patterns-1210.md:15-45`.)

## Question

The 2026-12-11 post-mirror wave reached READY on both claimed sets (reader
cycle61: READY-any 23/23 each, brief-supplied) and the lander then FIXed
39 of 47 fill rows between 03:12:28Z and 03:34:39Z (checker cycle61,
brief-supplied). Which of those FIX grounds clear by themselves on a
re-push, and which need a brief or mirror fix before any re-push can land?
This study is the wave-level triage across the 39; the four predecessor
studies answer their single rows (Prior work below) and are cited, not
duplicated.

## Prior work read

- `studies/fix-supersession-patterns-1210.md` (git24 fill2, landed
  `5317a3d` 2026-12-10): the FIX→retry→SEEN→READY→landed sequence of one
  outside-FILES row (`t_261210204728fb3bd1`, FIX 2026-12-10 23:47:14Z,
  READY 2026-12-11 00:37:35Z, landed 00:44:12Z, `:98-108`) and why a
  same-sha re-post cannot clear a FILES ground (`:120-128`).
- git20 fill23 `round2-acceptance-criteria-1210` — not in `studies/` on
  this HEAD; READY-PATCH carrier
  `tests/test_round2_acceptance_criteria_1210.py:1,53-73` (row
  `t_26121102455236bde1`; round-1 commit `5369e3715a57` 2026-12-11
  03:02:18Z, round-2 commit `32946725254216f1` 2026-12-11 03:22:23Z). Its
  in-HEAD landed form is `138b6527771a` 2026-12-11T04:07:13Z (clone scan).
- git44 fill23 `round2-pending-profile-1210` — READY-PATCH carrier
  `tests/test_round2_pending_profile_1210.py:1,76-89` (row
  `t_261211024619cbae12`; round-1 commit `c2aaf35`). In-HEAD form:
  `a8439f45e339` 2026-12-11T04:06:22Z (clone scan).
- git16 fill24 `files-ground-round2-1210` — READY-PATCH carrier
  `tests/test_files_ground_round2_1210.py:1,25-26,50-61` (row
  `t_2612110221584b50a9`; round-2 commit `98216b0` 2026-12-11T03:52:05Z).
  In-HEAD form: `5e91b2c79cf6` 2026-12-11T04:22:00Z (clone scan).
- `studies/ready-proof-taxonomy-1210.md:25-37` (2026-12-10): 22 sampled
  READY-then-FIXed rows, all 22 ground G1 (outside-FILES); census reused
  there: 182 examined, 43 named (G1 19, G2 leak-email 17, G3 empty-diff 5,
  G4 leak-home/user 1, G5 other 1).
- `studies/adds-nothing-detection-1210.md:34` (2026-12-10): census rerun,
  195 refs, 41 named (21 outside-FILES, 4 empty-diff, 1 leak-home/user,
  14 leak-email, 1 other); empty-diff causes split three ways (`:48`),
  one of which is base movement, not seat fault.
- `studies/files-section-acceptance-1210.md:35-48` (2026-12-11): measured
  live that seat-prefixed allocation entries make `files_of` return seat
  tokens, never a path, and a no-heading brief returns `[]` — the
  brief-shape cause of G1, distinct from the own-target (dirty-tree)
  cause carrying identical FIX wording.
- `superleader/land_gate.py:110-159`: newest READY decides; no FIX after
  it; SEEN between the previous READY and it; same-sha SEEN survives only
  with no intervening FIX (`:149-157`). K05 (`burst/KIT_PREAMBLE.txt:23`):
  a FIX after READY holds the branch until a new READY answers it.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Kit preamble K05 (FIX after READY holds until a new READY answers it) | 2026-12-10 | `burst/KIT_PREAMBLE.txt:23`, commit fa806a7 | tool (60d) | the supersession rule |
| S2 | Land gate `decide` (newest READY; SEEN; FIX-after-READY hold; same-sha clause) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit 2bc5454 | tool (60d) | which note facts a recovery must re-earn |
| S3 | Lander FIX taxonomy G1-G5 (outside-FILES / leak-email / empty-diff / leak-home / other) | 2026-12-10 | `tests/test_lander_fix_taxonomy.py:185-194` | tool (60d) | ground categories for the brief's four candidates |
| S4 | FILES-section acceptance (seat-prefixed `files_of` tokens; no-heading `[]`; own-target dirty-tree cause) | 2026-12-11 | `studies/files-section-acceptance-1210.md:35-48`, commit caf53db | tool (60d) | the G1 split: own target vs brief shape |
| S5 | READY-proof taxonomy (22/22 G1; census 182/43: G1 19, G2 17, G3 5, G4 1, G5 1) | 2026-12-10 | `studies/ready-proof-taxonomy-1210.md:25-37`, commit c177554 | tool (60d) | ground prevalence before this wave |
| S6 | Adds-nothing census rerun (195 refs, 41 named: G1 21, G3 4, G4 1, G2 14, G5 1) | 2026-12-10 | `studies/adds-nothing-detection-1210.md:34`, commit 120b836 lineage | tool (60d) | adds-nothing sub-causes incl. base movement |
| S7 | FIX supersession patterns (landed sequence + same-sha failure across a FIX) | 2026-12-10 | `studies/fix-supersession-patterns-1210.md:98-128`, commit 5317a3d | tool (60d) | the clearing sequence exemplar |
| S8 | This seat's clone scan (52 commits, window below; ancestry vs HEAD) | 2026-12-11 | `git log --all` 2026-12-11T03:12:28Z–04:56:00Z, scanned 2026-12-11T04:55:32Z | tool (60d) | next seat-visible event per row |

## Evidence

### A. Brief-supplied wave anchors (cycle61; not in this clone — labelled brief)

| Row | Fact (brief) | Instant (Z, 2026-12-11) |
|---|---|---|
| 39 fill rows | lander FIX wave, checker count (39/47) | 03:12:28–03:34:39 |
| git23 | FIX → round-2 READY (derived gap 640 s) | 03:13:34 → 03:24:14 |
| git26 | READY note but row status todo | since 03:21:51 |
| git48 (this seat) | SL-E row landed, evidence `15a496743a8f` (commit `15a4967` in HEAD) | 03:20:05 |
| both claimed sets | READY-any 23/23 each (reader cycle61) | pre-wave |

### B. Clone scan: next seat-visible event per row (measured 2026-12-11T04:55:32Z)

Method, stated before numbers: `git log --all` committer window
2026-12-11T03:12:28Z–04:56:00Z = 52 commits; 35 carry a fill23/fill24
subject tag; 17 of those subjects explicitly say round-2/round-3/FIX —
those 17 commits are the next seat-visible recovery event for their rows
(their re-push commits, on burst refs; `in HEAD` below is
`git merge-base --is-ancestor <sha> HEAD` at scan, HEAD `a7b087c`).
9 landed inside the FIX window itself (03:21:54–03:26:08Z, a 254 s
cluster starting 566 s after wave start, derived); 8 more at
03:56:36–04:22:18Z, the first 1,317 s after wave end (derived) — 4 of
them explicitly round-3 (git29, queue-drain row `t_26121102215729bced`,
git41, git21), i.e. one extra loop past round 2. Only 4 of the 17 are in
HEAD at scan (git44, git10, git20, git16 predecessors); 13 are visible on
burst refs only. git26 is the named untagged exception: its round-2 commit
`6c6625b` (2026-12-11T03:16:58Z, answers burst_lander round-1 FIX) is
never in HEAD and its subject carries no fill tag, yet the brief records
READY-note-but-todo from 03:21:51Z — a recovery commit and a stuck status
coexisting (Table A). git23's fill24 commit `870f7aee756d` is in HEAD with
committer time 2026-12-11T04:22:18Z against its brief round-2 READY at
03:24:14Z (derived gap 3,484 s READY→that commit; sources differ, so no
land-time claim is made from it).

| Row | Round-2/3 commit (committer Z 2026-12-11) | In HEAD? | Ground the subject names |
|---|---|---|---|
| git22 `t_2612110245541a8597` | `4eb3b0b` 03:21:54 round 2, answers FIX | no | FIX (unnamed) |
| `t_26121102220086f3cb` | `5fd1149` 03:22:02 round2 FIX | no | FIX (unnamed) |
| git49 `t_261211024626ce0497` | `d479588` 03:22:19 round2 | no | scope note; `opencode.json` reverted (own-target G1) |
| `t_2612110222166a1850` | `8baf726` 03:23:41 FIX round2 scope note | no | scope (FILES shape) |
| `t_261211024607e80793` | `4c400c2` 03:24:20 round-2 FIX response | no | allocated-file confinement |
| git50 `t_261211022225797996` | `380c230` 03:25:00 FIX response | no | sole altered file = allocated file |
| git11 `t_261211022153551b3e` | `7b1ad7d` 03:25:20 round 2 | no | DECIDED closed-empty contrast |
| git12 `t_26121102215599551b` | `3deda2f` 03:25:53 answers round-1 FIX | no | burst_lander FIX (unnamed) |
| git45 `t_26121102462067bbfa` | `b470db0` 03:26:08 round 2 | no | outside-FILES; parser defect measured |
| git29 `t_261211022213ee3517` | `fe25a60` 03:56:36 round-3 resubmit | no | READY-but-todo anomaly (evidence class) |
| `t_26121102215729bced` | `3e49d18` 03:57:07 FIX round3 scope note | no | scope (FILES shape) |
| git44 `t_261211024619cbae12` | `a8439f4` 04:06:22 round-2 pending | **yes** | predecessor carrier (git44 fill23) |
| git10 `t_261211022151caabe0` | `9f9b356` 04:06:33 round-2 verdict | **yes** | lander verdict forms |
| git20 `t_26121102455236bde1` | `138b652` 04:07:13 round-2 criteria | **yes** | predecessor carrier (git20 fill23) |
| git41 `t_26121102222091a7de` | `e71b1ae` 04:10:59 round 3 | no | round-3 (ground unnamed in subject) |
| git21 `t_261211022205d0d2a7` | `b54e5df` 04:14:00 answers round-3 FILES FIX | no | FILES (round 3) |
| git16 `t_2612110221584b50a9` | `5e91b2c` 04:22:00 round-2 FILES grounds | **yes** | predecessor carrier (git16 fill24) |

Derived remainder (labelled derived): 39 brief-FIXed − 17 fill-tagged
subject-explicit recoveries = 22 rows with no such commit visible in this
clone at scan — clone silence, not board silence (hub notes absent), and
an undercount because untagged recoveries like git26's `6c6625b` are
excluded by the fill-tag filter. In-repo exemplars from earlier cycles
(verified, not brief): git24 `t_261210204728fb3bd1` FIX 2026-12-10
23:47:14Z outside-FILES → landed 2026-12-11 00:44:12Z (S7 `:98-108`);
git36 FIX 2026-12-10T23:15:39Z `opencode.json` outside-FILES → READY
2026-12-11T02:06:41Z → landed 02:37:59Z (git44/git20 carriers above).

## Findings

**F1 — The brief's four candidate grounds map onto G1-G5 with one split
that decides everything.** Outside-FILES own target = G1 with a dirty
diff (harness `opencode.json`, a stray `GATES.md`): seat-caused, visible
in `git diff --name-only`, clearable by confinement (S7 F2, S4).
Outside-FILES brief-shape = same G1 wording, different cause: `files_of`
returns seat tokens or `[]`, so no diff the seat can produce passes until
the brief/mirror gains a plain-path `## FILES` (S4, git45's subject
above). Secret-scan = G2/G4 leak-email/home literals in added lines
(S3, S5: 17+1 of 43 named on 2026-12-10). Adds-nothing = G3 empty-diff
(S6: 4 of 41 named; three sub-causes, only stranded-sha self-clears).
Evidence = no G-number: the gate's own grounds — FIX after READY
(S2 `:134-137`), no SEEN before READY (`:159`), sha mismatch (`:143`) —
plus board-status mismatch (git26, Table A; git29's round-3
READY-but-todo subject, Table B).

**F2 — Which grounds self-clear on re-push (seat-side, in-clone evidence).**
Own-target G1 (confine the diff, revert/exclude the stray, new sha +
SEEN + READY): git49's `opencode.json` reverted round-2 at 03:22:19Z and
git50's sole-allocated-file FIX response at 03:25:00Z are the wave's own
examples, both inside the wave window. Secret-scan G2/G4 where the
literals are the seat's own fixtures: scrub + runtime-built fixtures
clears (S3 G2 catch); it does not clear if the scan flags pre-existing
landed text — then it is a lander-side carve-out, not a re-push.
Adds-nothing G3 stranded-sha: push the sha (S6 Finding 4 in
`studies/adds-nothing-detection-1210.md:51`); the diff-vs-current-main
non-empty check belongs pre-READY.

**F3 — Which grounds need a brief/mirror fix first (re-push reproduces
the FIX).** Brief-shape G1: re-pushing the identical correct diff draws
the identical FIX, because the parser reads seat tokens (S4 measured;
git20/git16 carriers both had to travel as test-only READY-PATCHs for
exactly this). The fix is upstream of the seat: operative plain-path
`## FILES` in the brief, or the BRIEF-MIRROR landing the deliverable —
the brief for this row says wait for BRIEF-MIRROR rather than rebuild it,
and the same order applies here. Base-moved G3 (slice already landed by
another row, S6 `:52`): re-push is adds-nothing by construction; the
recovery is a proof/DECIDED record, not a new commit. Round-3 FILES
subjects (git21 04:14:00Z, queue-drain 03:57:07Z) are the wave's visible
cases of a ground surviving round 2 — consistent with a brief-shape
cause left in place through round 2 (labelled consistency, not proof:
their FIX texts are not in this clone).

**F4 — Timing: recovery, when it is seat-side, is minutes, and it
clusters inside the wave.** First subject-explicit round-2 commit
03:21:54Z is 566 s (derived) after wave start; all 9 in-window recoveries
land in a 254 s cluster 03:21:54–03:26:08Z; git23's brief round-2 READY
is 640 s (derived) after its FIX. The post-wave tail is round-3-shaped:
nothing subject-explicit between 03:26:08Z and 03:56:36Z (derived gap
1,828 s), then 4 round-3 commits. Read: grounds the seat can clear alone
clear fast and during the wave; grounds surviving to round 3 reappear
after a gap — the signature F3 predicts for brief/shape causes. This is
subject-timing evidence from burst refs, not board-note timing; the
board-side SEEN/READY instants for the 39 are not in this clone.

**F5 — Evidence/status grounds do not move on re-push.** git26 has a
round-2 answering commit visible at 03:16:58Z (`6c6625b`, not in HEAD)
and is still recorded READY-note-but-todo at 03:21:51Z (brief); git29
needed a round-3 resubmit under the subject READY-but-todo anomaly
(03:56:36Z). A commit changes the branch; the row's status and the note
chain are board facts the land gate reads (S2) — recovery there is a
board read + SEEN-before-READY sequence, and a same-sha re-post loses
its old SEEN across the intervening FIX (`land_gate.py:149-157`).

## Ranked triage rule (criteria stated before scoring)

Criteria: C1 clears the actual ground, not just the note shape (0.35);
C2 evidenced in Tables A/B or S1-S8 (0.25); C3 self-clear vs upstream-fix
correctly split (0.20); C4 measurable at the next sweep in-clone (0.10);
C5 no new cap/quota of its own (0.10). 5 = best.

| Option | C1 | C2 | C3 | C4 | C5 | Weighted /5 |
|---|---|---|---|---|---|---|
| R1. Read the FIX ground verbatim, split it (own-target / brief-shape / secret-scan / adds-nothing / evidence), then run its clearing move: own-target→confine diff; secret→scrub own lines; stranded→push sha; each ends SEEN + new READY naming new sha | 5 | 4 | 5 | 4 | 5 | 4.65 |
| R2. Brief-shape or mirror-absence ground: stop re-pushing; fix/wait for the plain-path `## FILES` brief or BRIEF-MIRROR first, then R1 | 5 | 4 | 5 | 3 | 5 | 4.40 |
| R3. Evidence/status ground: board read, repair status-vs-note mismatch, SEEN before the new READY; verify K05 sequence at next sweep | 4 | 3 | 4 | 4 | 5 | 3.85 |
| R4. Adds-nothing with base moved / slice already landed: proof bundle or DECIDED record naming the landing row, not a re-push | 4 | 3 | 3 | 4 | 5 | 3.65 |
| R5. Re-push unchanged / same sha / wait for a wave (disqualified) | 1 | 1 | 1 | 1 | 5 | 1.40 |

**Winner: R1 first, with R2 as its upstream branch** — the split is the
rule: the same FIX wording ("changed files outside the brief's FILES")
covers a seat-side stray that clears in minutes inside the wave (F2,
git49/git50 subjects) and a brief-shape defect that survives round 2
(F3, round-3 subjects) — re-pushing before splitting wastes the round
either way. R3/R4 are the non-diff grounds (F5, S6 base movement).
Executable first step for any FIXed row: `git diff --name-only
origin/main...HEAD` tried against `files_of(brief)` read both raw and
as plain paths (the S4 measurement), plus the FIX text verbatim; then
the branch above. Record per row at the next sweep: ground verbatim,
t(FIX), t(SEEN), t(READY), in-HEAD y/n — the four fields whose absence
for the 39 (hub notes not in clone) caps what this study can classify
per-row (F4/F5 limits), and whose presence would make the next wave's
triage a lookup instead of a reconstruction.

## Risks and open questions

- Per-row FIX-ground text for the 39 is not in this clone (hub notes
  gitignored/absent; grep for the wave instants in-tree: no matches,
  measured 2026-12-11). Table B classifies by commit subjects only;
  F3's round-3 reading is labelled consistency, not proof.
- The 39 and 23/23 anchors are brief-supplied cycle61 counts (checker/
  reader), accepted and labelled as such; the clone-side 52/35/17/4
  counts are measured at the stated scan and will move as burst refs
  land — re-run the Table B command before quoting them as state.
- Subjects understate recovery: git26's untagged `6c6625b` and git23's
  untagged-by-round `870f7ae` show the fill-tag/round-word filter misses
  real recoveries, so 22 (derived remainder) is an upper bound on
  clone-silent rows, not a board-silence count.
- Whether the round-3 subjects' grounds are brief-shape (F3) or
  seat-side misses is decidable only from their FIX texts; R1's
  verbatim-ground step exists to settle that at the next sweep.

## FILES

- studies/fix-wave-triage-1210.md

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fix-wave-triage-1210.md` -> `43`, exit 0 (>= 5 required; count includes the two dates in the freshness line below).
- Freshness: `python3 tools/study_freshness_check.py studies/fix-wave-triage-1210.md` -> `dated=10 oldest=2026-12-09 reference=2026-12-11`, exit 0, no STALE lines.
- Suite: `python3 -m pytest -q` -> `4344 passed, 4 skipped, 223 xfailed in 136.92s`, exit 0.
- Scope: `git status --short` shows this new study file plus the pre-existing `opencode.json` harness edit (excluded from the commit per the scope note); the committed diff vs main lists only `studies/fix-wave-triage-1210.md`.
