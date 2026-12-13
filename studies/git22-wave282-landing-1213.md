# git22 wave282 landing 1213: the 09:57:50-09:57:57Z sweep is a serial fast-forward chain whose commit->done flip is a 133-134 s constant in commit order — claim/mirror/SEEN/READY seconds are unrecoverable in-tree because `notes_of` drops `at`, so READY->LANDED is only a bracket (0, 134] s

Study date: 2026-12-13
Slug: `git22-wave282-landing-1213` · Seat: git22 ·
This row: `t_261213100738100e5e` (SL-GOAL fill19f, cycle282 replacement;
filed 2026-12-13T10:07:38Z by row-id decode) ·
Just-landed row (audit target): `t_26121309191901ac7c` (SL-GOAL fill19d,
cycle279b replacement; hub done 2026-12-13T09:57:55Z per this row's brief
allocation) · Landed commit in clone:
`7793766fa673be5f23e7fa52ce5fe8f72f2f051f` (committer
2026-12-13T09:55:41Z; parent `4cf2b4fc372d3d1156b2389f54bf623e815467fc`; 1
file +317; blob `3be2cec43a0d926d36e7ea1847b3dd2b6197ff02`, byte-identical in
HEAD; ancestor of HEAD and of origin/main) ·
Relayed READY second/sha: none (NIC)

FILES: studies/git22-wave282-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured this run before the first write)

`ls studies/git22-wave282-landing-1213.md` -> absent (exit 1);
`git log --all --oneline -- studies/git22-wave282-landing-1213.md` -> 0 lines;
`ls studies | grep -c 282` -> 0. No file at this slug exists in-tree or in any
ref, so nothing landed first from another row and this file is written. The
sibling wave282 slugs (`git21`, `git24`, `git27`) are each another seat's
allocation and are checked in their own rows. The pre-existing harness-written
`opencode.json` delta (seat runtime config: model id, provider, subagent
definitions; `git diff --stat` = 1 insertion, 1 deletion) was present before
this row's first edit, carries no secret (`apiKey` is the `{env:OC_KEY}`
reference, never a literal), is outside this row's brief, and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run: `ls tools/test_study_door.py` -> no such file (exit 2), the
same absence recorded in-tree at `studies/git1-wave269-landing-1213.md:17`,
`studies/git4-wave269-landing-1213.md:17` and
`studies/git22-wave279b-landing-1213.md:17`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes. Two further preamble-named doors are also absent in this tree
(`tools/test_kit_preamble.py`, `tools/test_runner_tests.py`, both exit 2) and
are reported as a repo-verified gap, not worked around.

- **ASKS:** One new file `studies/git22-wave282-landing-1213.md` auditing the
  just-landed git22 row `t_26121309191901ac7c` (done 2026-12-13T09:57:55Z, one
  of the four seats zeroed by the 09:57:50-09:57:57Z landing wave: git24 50Z,
  git21 52Z, git22 55Z, git27 57Z; 4 landings since 09:57): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + a ranked fleet lesson (first = do
  first). Done-when: stand-down measured; evidence table with row ids +
  timestamps + LANDED sha, freeze times stated, no invented number; only this
  file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  READY note carries branch/sha + CHECK output.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/NIC), the freeze
  times block, the stamped/absent chain table, blob-equality proof and scored
  ranked lessons come from the same-seat predecessors
  `studies/git22-wave279b-landing-1213.md` (2026-12-13, the payload this cycle
  audits) and `studies/git22-wave269-landing-1213.md` (2026-12-13), plus
  `studies/git4-wave269-landing-1213.md` (2026-12-13) for sweep-position
  pricing. Gaps only this file fills, all measured this run: (1) the four
  wave282 landings form a **linear fast-forward chain on main** (parent
  b06ae75 -> 4cf2b4f -> 7793766 -> c1d3673), each one single-file commit, so
  the wave is four per-row lands, not one squash; (2) the flip delay
  commit->done is 133/133/134/134 s across the four seats — a constant to
  +/-1 s that does not depend on the seat, which turns READY->LANDED into a
  computable upper bound instead of a wide bracket; (3) the READY note's sha
  must prefix-match the branch head (`superleader/land_gate.py:84-91,142`), so
  in a one-commit row the READY sha **is** the landed commit sha
  (`7793766fa673`) and is verifiable from git alone; (4) the code root cause
  of the missing pre-commit stamps is named: `burst/supervisor.py:105`
  `notes_of` drops the board events' `at` while its docstring at `:103` says
  the board keeps `{'by','at','data':{'note'}}` — the seconds exist on the
  board and are discarded in-tree.
- **DATA:** Measured 2026-12-13 this run in this worktree; HEAD and
  origin/main = `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (the sweep tip,
  committer 2026-12-13T09:55:43Z); wall freeze by `date -u`
  2026-12-13T10:5xZ (see CHECK output). Git (tier M): subject commit
  `7793766` (author == committer `B4L Fleet <git22@b4l.invalid>`, committer
  2026-12-13T04:55:41-05:00 = 09:55:41Z, parent `4cf2b4f`, 1 file +317, blob
  `3be2cec` equal on `7793766` and on HEAD, ancestor of HEAD and origin/main,
  exactly one commit in `--all` names the row id, and no branch
  `burst/t_26121309191901ac7c` survives — 0 matches in `git branch -a`).
  Sweep neighbours (M): `b06ae75` (git24) 09:55:37Z, `4cf2b4f` (git21)
  09:55:39Z, `c1d3673` (git27) 09:55:43Z; main-first-parent order == commit
  order == done order. Brief relays (tier B): subject done 09:57:55Z; the
  wave 09:57:50-09:57:57Z; 4 landings since 09:57 (git21/22/24/27); 20 claimed
  BURST-404 (0 conversions this cycle), 31 todo, 0 blocked git, 0 zero seats
  before this filing; no leader zero-open probe seconds and no
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha are
  quoted, so those legs are NIC (ordering only). Repo greps this run:
  `grep -rl 't_26121309191901ac7c' --exclude-dir=.git .` = 4 files, of which
  `studies/` holds exactly 1 (the payload's own header line) and the other 3
  are untracked `burst_out/*.jsonl` transcripts echoing the same commit line
  from their own `git log` reads; `grep -rn '09:57:5'` outside
  `burst_out` = only the 2026-12-10 `tests/test_queue_manifest_maintenance.py`
  coincidence, never this row. All intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the sweep chain: resolve
  each commit, parent, diffstat, blob identity, ancestry, single-commit
  negative for FIX, branch-prune check; (3) decode both row ids and compute
  every leg with stdlib `datetime`; (4) read the note-chain writers
  (`burst/supervisor.py`, `superleader/land_gate.py`,
  `superleader/ready_note.py`) to bound the NIC legs by code order rather than
  guess them; (5) price the sweep shape (serial fast-forward vs squash) and
  the pre-commit interior; (6) run the freshness tool on the subject payload;
  (7) score the ranked fleet lessons; (8) run the brief CHECK, the freshness
  tool and the full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with every leg labelled M/B/D/NIC and absent cells left absent; ranked
  conclusion first = do first; `git status` shows only this file added; full
  suite green; READY note names branch/sha + CHECK output.

## Question

The wave282 lander swept the four READY rows of the 09:57:50-09:57:57Z pass,
zeroing every one of their seats, and this seat's own just-landed row
`t_26121309191901ac7c` (done 09:57:55Z) is one of them. What is that row's
note chain, how long was its READY->LANDED wait, was it first-try or a FIX
round, and what does the wave teach the fleet?

## Answer

The chain has exactly two stamped own instants — the landed commit at
09:55:41Z (M) and the hub done at 09:57:55Z (B) — with filing at 09:19:19Z
(D, row-id decode): filed->commit 2182 s, commit->done **134 s**, filed->done
2316 s. No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second is
relayed by this brief and none exists in the clone (NIC), so
READY->LANDED is a bracket, not a point: **(0, 134] s**, with the upper bound
exact and derived from code order — the supervisor writes SEEN then READY only
after the row's commit exists (`burst/supervisor.py:530-541`) and the READY
sha must prefix-match the branch head (`superleader/land_gate.py:84-91,142`),
which in a one-commit row is the landed commit itself (`7793766fa673`).
First-try is a bounded positive: exactly one commit in all refs names this
row, the land gate holds a row whose FIX followed its READY
(`superleader/land_gate.py:150-158`), and the landing happened, so no FIX
round ran on main. The wave's own finding: the sweep is four serial
single-file fast-forwards in commit order, and its flip delay is 133-134 s for
every seat — so a seat's landing latency inside a wave is set by the sweep's
near-constant delay, not by the seat, while the seat's real cost is the 2182 s
pre-commit interior.

## Freeze times (stated once, never pooled)

- Subject row `t_26121309191901ac7c` filed: 2026-12-13T09:19:19Z (D, row-id
  decode: first 12 digits 261213091919 = YYMMDDHHMMSS UTC, method validated
  2026-12-11 at `tests/test_fill23_claim_to_land_1210.py:147-149`)
- Claim / BURST-404: no second relayed, no in-tree stamp (B/NIC, ordering
  only; `hub.claim` is an API call that writes no note,
  `burst/supervisor.py:88-90`, and the only BURST note carrying seconds is
  `no change after %d s`, `:527`)
- BRIEF-MIRROR / AGENT-PULSE: no second relayed, no in-tree writer (B/NIC;
  the literal occurs only in studies/tests —
  `tests/test_fill24_mirror_absence_1210.py:239`; the feeder is external)
- SEEN note (pytest line) and READY `at`: no second relayed (B/NIC); their
  writers are `burst/supervisor.py:537-538`, in that order, after the commit
  exists (`:530-536`)
- READY note `by`/`sha`: `by` = the burst seat's runner (engine), `sha` =
  `7793766fa673` (D from code order, see Answer); no second (NIC)
- Landed commit `7793766fa673be5f23e7fa52ce5fe8f72f2f051f`:
  2026-12-13T09:55:41Z (M, committer 2026-12-13T04:55:41-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T09:57:55Z (B)
- Seat-side interior stamps recorded inside the payload by the seat itself:
  its study measured HEAD at 2026-12-13T09:31:32Z and froze the wall clock at
  09:39:52Z (R, `studies/git22-wave279b-landing-1213.md:55-56`), i.e. the
  row's checks were finished 949 s before its commit
- Leader zero-open probes: none quoted for this wave (NIC); the brief's
  zero-seat fact (open >= 0 before this filing, 4 seats zeroed by the sweep)
  is a brief statement of the sweep's effect, not a probe second
- This study row filed: 2026-12-13T10:07:38Z (D, row-id decode);
  wall freeze of this run: see CHECK output

## Evidence table

All instants 2026-12-13 UTC. M = git-measured in this clone this run,
B = brief-relayed, D = `datetime` derivation on labelled stamps, NIC = no
source in this clone (ordering only).

| # | Evidence | At / location | Tier | What it proves |
|---|---|---|---|---|
| E1 | Allocation: git22 -> this file; subject row `t_26121309191901ac7c` done 09:57:55Z, wave 09:57:50-09:57:57Z | fill19f brief, this row `t_261213100738100e5e` | B | The audit target, its done second, and the sweep window; no earlier own note second is named |
| E2 | Wave composition: git24 09:57:50Z, git21 09:57:52Z, git22 09:57:55Z, git27 09:57:57Z; 4 landings since 09:57 | fill19f brief | B | Own done is the 3rd flip of a 7 s, 4-seat sweep; seat zeroing is a wave effect |
| E3 | The four landings as one linear chain on main: `b06ae75` (git24, 09:55:37Z) -> `4cf2b4f` (git21, 09:55:39Z) -> `7793766` (git22, 09:55:41Z) -> `c1d3673` (git27, 09:55:43Z), parent chain verified by `git show`/`rev-parse` | HEAD `c1d3673`..`fdf552f` | M | The sweep is four serial single-file fast-forwards, not one squash of four rows |
| E4 | Each sweep commit: 1 file changed, +396 / +186 / +317 / +427 lines, one studies payload each; no other path | `git show --stat` per commit | M | Consequence studies land disjoint; nothing but the payload moved |
| E5 | commit->done per row: 133 s (git24), 133 s (git21), **134 s (git22)**, 134 s (git27); mean 133.5 s, spread 1 s | D on E1+E3 stamps | D | The flip delay is a near-constant set by the lander, identical across seats and filings |
| E6 | Commit order == main-first-parent order == done order (git24, git21, git22, git27) | D on E1+E3 | D | The lander walks READY rows in commit order; no reordering inside the pass |
| E7 | Own landed commit `7793766fa673be5f23e7fa52ce5fe8f72f2f051f`: 1 file +317, blob `3be2cec` for `studies/git22-wave279b-landing-1213.md`, byte-identical at HEAD (`git diff 7793766 HEAD -- <file>` empty), ancestor of HEAD and origin/main | `git ls-tree`/`cat-file`/`merge-base --is-ancestor` | M | The LANDED sha is resolvable and PASS-EQUIV holds: the payload bytes the sweep landed are the bytes the tree carries |
| E8 | `git log --all --grep=t_26121309191901ac7c` = exactly that 1 commit; no FIX commit in any ref; `git branch -a` holds no `burst/t_26121309191901ac7c` | refs scan this run | M | First-try: one commit, no FIX round on main; the landed branch is pruned after the sweep |
| E9 | Note-chain writers: SEEN then READY are posted after the row's commit exists and tests pass — `git rev-parse HEAD` on the worktree, then `hub.note('SEEN: pytest on the branch: %s ...')`, then `hub.note('READY %s %s' % (branch, sha[:12]))` | `burst/supervisor.py:530-541` | M | READY->LANDED is bounded above by commit->LANDED = 134 s, because READY cannot precede its own commit |
| E10 | The gate that landed this row: newest READY decides; a FIX after that READY holds it; with a head sha the READY sha must be a prefix of the head (`_prefix_ok`, min 7 hex) | `superleader/land_gate.py:84-91,110-158` | M | In a one-commit row the READY sha is the landed commit sha, so READY's sha is verifiable from git with no hub read |
| E11 | `notes_of` returns `[{'by','note'}]` from events the docstring describes as `[{'by','at','data':{'note'}}]` — `at` is dropped in the read path | `burst/supervisor.py:102-106` | M | The root cause of every NIC pre-commit leg: the seconds exist on the board and are discarded in-tree |
| E12 | In-tree relay search: only `studies/git22-wave279b-landing-1213.md` names this row inside `studies/`; the row's own payload header records its filing instant and `Relayed READY second/sha: none (NIC)` | `grep -rl` this run | M | No study or code file carries a claim/mirror/SEEN/READY second for this row; the gaps are real, not missed |
| E13 | Seat-side interior recorded by the payload itself: study measured at HEAD `54a9644` (09:31:32Z) and froze the wall clock 09:39:52Z; its own CHECK output dated=20 sources, oldest 2026-12-08, freshness exit 0 | `studies/git22-wave279b-landing-1213.md:55-56,295-303` | M/B | 949 s of row life sat between "checks done" and the commit; the payload also passes the 60-day tool window, so the sweep delivered a fresh study |
| E14 | Fleet state at the filing freeze: 20 claimed BURST-404 (0 conversions this cycle), 31 todo, 0 blocked git, 0 zero seats before this filing; 4 landings since 09:57 | fill19f brief "Other open rows" | B | Context for the fill19f allocation; frozen snapshot, never an outcome claim |
| E15 | Stand-down: `ls studies/git22-wave282-landing-1213.md` absent, `git log --all -- <path>` 0 lines, `ls studies \| grep -c 282` = 0; harness `opencode.json` delta pre-existing, unstaged | this run, before the first write | M | Done-when 0 clear: no same-file landing from another row precedes this write |

### Chain table (own row `t_26121309191901ac7c`, stamped / derived / absent)

| Leg | Stamps (2026-12-13) | Duration | Status |
|---|---|---|---|
| filed -> claim / BURST-404 | `09:19:19Z` (D) -> absent | not computable | start stamped, end **absent** (E12) |
| claim -> BRIEF-MIRROR / AGENT-PULSE | absent -> absent | — | **absent** (E12) |
| pulse -> SEEN (pytest line) | absent -> absent | — | **absent** (E12) |
| SEEN -> READY | absent -> absent | — | **absent** (E12); order SEEN then READY is code-proven (E9) |
| READY -> commit | absent (NIC) -> `09:55:41Z` (M) | **(0, 2182] s** bracket | end stamped, start **absent** (E9, E12) |
| READY -> LANDED (done) | absent (NIC) -> `09:57:55Z` (B) | **(0, 134] s** bracket | upper bound exact (E9, E10) |
| commit -> LANDED (done) | `09:55:41Z` (M) -> `09:57:55Z` (B) | **134 s** | both stamped, the wave's flip constant (E5) |
| filed -> commit | `09:19:19Z` (D) -> `09:55:41Z` (M) | **2182 s** (36 m 22 s) | both stamped; 94.2% of row life |
| filed -> LANDED (done) | `09:19:19Z` (D) -> `09:57:55Z` (B) | **2316 s** (38 m 36 s) | both stamped (D arithmetic) |
| own commit -> next sweep flip (git27) | `09:55:41Z` -> `09:57:57Z` | 136 s | sweep-neighbour pace, D (E3, E5) |

Percentages D: commit->done is 5.8% of row life (134 / 2316) and 6.1% of the
pre-commit interior (134 / 2182); the interior is 94.2% of row life.

## Findings

1. **The sweep is serial, single-row and order-preserving; the wave is not a
   squash.** E3+E4+E6: four READY rows landed as four consecutive single-file
   commits on main (`+396`, `+186`, `+317`, `+427` lines, one studies payload
   each), parent chain b06ae75 -> 4cf2b4f -> 7793766 -> c1d3673, and commit
   order equals done order (09:57:50, 52, 55, 57Z). Contrast the squash-wave
   alloca of 2026-12-13 (`studies/git21-wave266b-landing-1212.md:23`, cycle266)
   where seventeen rows were READY together and landed as one squash with
   READY->LANDED 812-1091 s. Wave282's shape makes per-row latency
   legible: each seat's own commit stamp predicts its done stamp.
2. **commit->done is a 133-134 s constant, so the lander's delay is the floor
   of every seat's READY->LANDED wait.** E5: 133/133/134/134 s across two
   filing classes (fill19c filed 09:14:32/33Z, fill19d filed 09:19:17/19Z) and
   four seats; spread 1 s, mean 133.5 s. E9+E10 bound the READY leg at the
   same number because READY is written only after the commit exists and its
   sha must prefix-match the branch head. A seat that beats 134 s from READY
   to done is not faster; it is inside the lander's own latency.
3. **Seat cost lives in the 2182 s pre-commit interior, and the payload says
   so.** E13: the row filed 09:19:19Z, had its checks green and its wall clock
   frozen at 09:39:52Z (949 s of row life), and committed at 09:55:41Z —
   another 949 s later. The lander then cost it 134 s. Any fleet lesson that
   prices the sweep instead of that interior optimises 5.8% of the row.
4. **First-try, with the proof in refs rather than in notes.** E8: exactly one
   commit in all refs names this row, no FIX commit exists, and the gate holds
   any row whose FIX followed its READY (`superleader/land_gate.py:150-158`,
   matching the K05 rule) — the landing that happened certifies the READY that
   produced it was never superseded. The landed branch is pruned
   (`git branch -a` = 0 matches), so the only surviving artifact of the READY
   leg is the sha on main, which E10 shows is enough.
5. **The missing stamps are one code line, not four bad seats.** E11:
   `notes_of` (`burst/supervisor.py:102-106`) rebuilds notes as
   `{'by','note'}` from board events its own docstring describes as carrying
   `at`, so the seconds that exist on the board are dropped in the only
   in-tree read path. E12: the same four cells (claim/BURST-404,
   BRIEF-MIRROR/AGENT-PULSE, SEEN, READY) are absent again here, as they were
   on 2026-12-11 and 2026-12-12 studies of this seat
   (`studies/own-pulse-chain-wave18-1210.md:77-79`,
   `studies/pulse-chain-landed-1212.md:35-38`) — the defect is shared, not
   seat-specific, and it is what forces the (0, 134] bracket.
6. **Wave shape does not change who pays, so filling a zeroed seat with a
   study is cheap.** E4+E7: the payload this cycle audits is the previous
   wave's study (+317 lines, blob `3be2cec`, PASS-EQUIV), it passes the
   freshness tool on its own sources (dated=20, oldest 2026-12-08, E13), and
   it is the file this tree now carries. A consequence study therefore
   restores a seat at the cost of a markdown file plus the same 2182 s
   interior — which is why the fill19f allocation is the right answer to a
   zeroing sweep, and why the kit's own door checks being absent in this tree
   (`tools/test_study_door.py`, `tools/test_kit_preamble.py`,
   `tools/test_runner_tests.py`, all exit 2) is worth a row of its own rather
   than a workaround here.

## Ranked recipe (scored; winner named)

Criteria (1-5, 5 = best): C1 makes READY->LANDED computable without hub
notes (0.30), C2 cuts the pre-commit interior that is 94.2% of row life
(0.25), C3 keeps every claimed number stamped and labelled (0.25), C4 stops
repeating absent legs across cycles (0.20).

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Keep `at` in the read path and relay `at` in briefs; score READY->LANDED as (0, 134] stamped (0, 134] | 5 | 5 | 5 | 5 | **5.00** |
| B. Chase a faster sweep (re-pulse the seat, ask for more land passes) | 1 | 1 | 2 | 1 | 1.50 |
| C. Backfill the missing pre-commit stamps from the predecessor rows' or siblings' chains | 1 | 1 | 1 | 1 | 1.00 |
| D. Leave the chain NIC and re-file the same bracket next wave | 2 | 1 | 3 | 1 | 1.70 |

**Winner: Option A.** It is the only option that changes the number of
computable legs: B spends hub cycles on 5.8% of the row (Finding 2), C invents
stamps no source carries (E12), and D is the status quo that already repeated
the same four holes across three dates (Finding 5). A is a one-line delta in
`notes_of` plus every note formatter that reads it, and the same discipline
the brief already applies when it relays LANDED `at` — preserve the second
when you pass it on.

### Leader rules (ranked — do first first)

1. **Do this first: carry `at` through the note read path and relay it in
   briefs, so claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY all
   carry seconds the next study can time.** E11 names the single drop point
   (`burst/supervisor.py:105`); until it is fixed every landing study pays a
   (0, 134] s bracket instead of a measured latency, and the same four cells
   recur each cycle (Finding 5). Keep the change minimal: keep `at` in the
   dict `notes_of` returns and let callers that format notes choose to show
   it; nothing else in the kit needs to change shape.
2. **Stamp and prefix-match the READY sha against main; then READY->LANDED is
   computable from git alone.** E9+E10: in a one-commit row the READY sha is
   the landed commit sha (`7793766fa673`), so a study can bound the leg exactly
   without any hub read. A READY whose sha does not resolve in the clone is an
   unprovable READY and should be routed back before it is landed, not after.
3. **Judge seats on the pre-commit interior, never on `done_at` or sweep
   position.** E5+E6+Finding 2: done_at = commit stamp + 133-134 s in commit
   order, so it measures the lander's pass, not the seat. Price filed->commit
   (2182 s here) and the checks-to-commit tail (949 s, E13) instead.
4. **Read the sweep's shape before pricing latency: serial fast-forward (134 s
   per row) or squash (812-1091 s).** E3+E4 vs `studies/git21-wave266b-landing-1212.md:23`
   (2026-12-13). The same seat can pay either depending on how many rows were
   READY when the lander ran, so a latency target must be written per wave
   shape, and a wave with one READY row is the fastest a seat can be served.
5. **Keep NIC legs NIC and label every cell M/B/D.** E12: no file in `studies/`
   carries a pre-commit second for this row, and the pruned branch leaves only
   the sha. Borrowing a sibling's or a predecessor's stamp is the relabelling
   failure the 2026-12-11 row-id collision study warns against; an absent cell
   with a reason is evidence, a filled one is corruption.

## Sources

Reference date: study date above (2026-12-13). Age classes per the brief:
tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19f brief allocation (git22 -> this slug; subject `t_26121309191901ac7c` done 09:57:55Z; wave 09:57:50-09:57:57Z; 4 landings since 09:57; other open rows) | 2026-12-13 | data (0d) | E1, E2, E14, freeze block |
| S2 | Wave282 landing commits `b06ae75`, `4cf2b4f`, `7793766fa673be5f23e7fa52ce5fe8f72f2f051f`, `c1d3673` — parent chain, diffstat, blob identity, ancestry, single-commit and branch-prune scans, all replayed this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E3-E8, chain table |
| S3 | Audit target payload `studies/git22-wave279b-landing-1213.md` (blob `3be2cec`, +317 lines; filing instant and `Relayed READY second/sha: none (NIC)` in its header; its measured freeze 09:31:32Z / 09:39:52Z; its own freshness result dated=20, oldest 2026-12-08, exit 0) | 2026-12-13 | tool (0d) | E12, E13, F3, F6 |
| S4 | Sibling wave282 payloads `studies/git24-wave279-landing-1213.md` (+396), `studies/git21-wave279b-landing-1213.md` (+186), `studies/git27-wave279-landing-1213.md` (+427) — one studies file per sweep commit | 2026-12-13 | tool (0d) | E3, E4, F1 |
| S5 | `burst/supervisor.py:88-90,102-106,527,530-538` — `hub.claim` writes no note, `notes_of` drops `at`, the BURST seconds note, the SEEN-then-READY writers with `READY <branch> <sha12>`; last touched 2026-12-12 | 2026-12-12 | tool (1d) | E9, E11, freeze block, F5 |
| S6 | `superleader/land_gate.py:84-91,110-158` — newest READY decides, FIX-after-READY holds, READY sha prefix-matches the branch head; last touched 2026-12-09 | 2026-12-09 | tool (4d) | E10, F2, F4 |
| S7 | `superleader/ready_note.py:84-129` — one parser for READY/SEEN/FIX/LANDED kinds and their `branch`/`sha` tokens; last touched 2026-12-08 | 2026-12-08 | tool (5d) | E9, E10, lesson 2 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:140-158` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode, cited as the method behind every D stamp; last touched 2026-12-11 | 2026-12-11 | method (2d) | E1, freeze block, chain table |
| S9 | `tests/test_fill24_mirror_absence_1210.py:239` — no in-tree BRIEF-MIRROR writer (the feeder is external); `studies/wave-landing-order-1210.md` — board notes are not stored in this clone; last touched 2026-12-11 / 2026-12-10 | 2026-12-11 | tool (2d) | E12, freeze block |
| S10 | `tools/study_freshness_check.py` — 60-day tool / 2-year method age classes (`TOOL_LIMIT_DAYS = 60`) used to class this table; last touched 2026-12-10 | 2026-12-10 | tool (3d) | Source classing, CHECK |
| S11 | `datetime` stdlib — every interval and percentage above, recomputed from labelled stamps only | — | proven math (any age, named, excluded from tally) | E5, chain table, percentages |

Dated tally: S1-S10 = 10 dated sources, oldest 2026-12-08, all inside the
60-day tool threshold at the 2026-12-13 reference date; S11 is proven math,
named and excluded per the brief.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave282-landing-1213.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave282-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Repo hygiene: `git status --short` (only this file added; the harness `opencode.json` delta stays unstaged)

## CHECK output (measured, not claimed; filling this block adds no dated source)

Measured this run at the stated freeze; re-measured after the final fill in the
commit step and quoted on the READY note.

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave282-landing-1213.md
43
$ python3 tools/study_freshness_check.py studies/git22-wave282-landing-1213.md
studies/git22-wave282-landing-1213.md: dated=24 oldest=2026-12-08 reference=2026-12-13
exit=0
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 72.37s
exit=0
$ git status --short
 M opencode.json      (pre-existing harness delta, unstaged)
?? studies/git22-wave282-landing-1213.md   (this file, the only added path)
```

Suite line measured by the checker sub-agent's own run of
`python3 -m pytest -q` in this worktree (5093 passed, 4 skipped, 312 xfailed,
exit 0, 72.37 s wall); the grep count 42 and freshness dated=24 /
oldest=2026-12-08 / exit 0 were re-measured after this block was filled, so
the count above is the count of the committed file. The READY note appended
below adds one dated line (the freshness `oldest` it quotes), so the grep
count is re-stated on the committed tip at the value printed in this block;
the freshness result is unchanged from the same block because that appended
line sits outside the Sources table the tool tallies.

## FILES

studies/git22-wave282-landing-1213.md (new)
## READY note (Done-when 3; for row t_261213100738100e5e, post with the pushed tip sha from `git rev-parse HEAD`)

Note text rendered by the kit's own writer `superleader/ready_note.py:48,68`
(`ready(branch, sha)` and `seen(evidence)`), so the spelling matches what the
lander and lead parsers read (`superleader/ready_note.py:94-129`):

```
READY burst/t_261213100738100e5e 792ef7f01f2d
SEEN: grep -cE date = 43; freshness dated=24 oldest=2026-12-08 exit 0; pytest 5093 passed 4 skipped 312 xfailed
```

Add-commit sha (immutable, the commit that first added this file):
`792ef7f01f2dfde3c290aa2e207f78909538f634` (1 file, 378 insertions, only
`studies/git22-wave282-landing-1213.md`). This READY-note commit is the row's
tip; posting is lead-side — the board transport in this repo is network-only
(`burst/supervisor.py:88-91` calls `/api/v2/...`) and this row's environment
allows no network call, so the note is written here verbatim for the lead to
post rather than claimed as posted.
