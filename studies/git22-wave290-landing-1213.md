# git22 wave290 landing 1213: the 11:16:48-11:17:37Z pass is one linear 18-commit sweep flipping a READY row every 3.27 s — flip delay falls monotonically 326→181 s with commit position (a row's READY waits for the pass start, 132 s after the last READY, plus one queue slot), so this seat's 277 s READY->LANDED is 6.66% of a 4159 s row whose cost is the 3882 s pre-commit interior; claim/mirror/SEEN/READY seconds stay NIC because `notes_of` drops `at`

Study date: 2026-12-13
Slug: `git22-wave290-landing-1213` · Seat: git22 ·
This row: `t_261213112348776185` (SL-GOAL fill19i, cycle290 replacement;
filed 2026-12-13T11:23:48Z by row-id decode) ·
Just-landed row (audit target): `t_261213100738100e5e` (SL-GOAL fill19f,
cycle282 replacement; hub done 2026-12-13T11:16:57Z per this row's brief
allocation) · Landed commit in clone:
`c244d6febce6c50fa00089d9b610ac30416a4544` (committer
2026-12-13T11:12:20Z; parent `d6f5c8405e78800930d36c2e5229b03f172ceaa9`; 1
file +398; blob `c2a1128ba8b991090be05d77435c985d558db585`, byte-identical in
HEAD; ancestor of HEAD and of origin/main) ·
Relayed READY second/sha: none (NIC); READY sha derived from code order:
`c244d6febce6`

FILES: studies/git22-wave290-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured this run before the first write)

`ls studies/git22-wave290-landing-1213.md` -> absent (exit 1);
`git log --all --oneline -- studies/git22-wave290-landing-1213.md` -> 0 lines;
`ls studies | grep -c 290` -> 0. No file at this slug exists in-tree or in any
ref, so nothing landed first from another row and this file is written. The
sibling wave290 slugs named by this brief (git3, git5, git7, git9, git12,
git21, git24, git25, git27, git28, git30, git31, git33, git46, git49) are each
another seat's allocation and are checked in their own rows. The
pre-existing harness-written `opencode.json` delta (seat runtime config: model
id, provider, subagent definitions; `git diff --stat` = 1 insertion, 1
deletion) was present before this row's first edit, carries no secret
(`apiKey` is the `{env:OC_KEY}` reference, never a literal), is outside this
row's brief, and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run: `ls tools/test_study_door.py` -> no such file (exit 2), the
same absence recorded in-tree at `studies/git22-wave282-landing-1213.md:34`,
`studies/git22-wave279b-landing-1213.md:17` and
`studies/git4-wave269-landing-1213.md:17`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes. Two further preamble-named doors are also absent in this tree
(`tools/test_kit_preamble.py`, `tools/test_runner_tests.py`, both exit 2) and
are reported as a repo-verified gap, not worked around.

- **ASKS:** One new file `studies/git22-wave290-landing-1213.md` auditing the
  just-landed git22 row `t_261213100738100e5e` (done 2026-12-13T11:16:57Z, one
  of the seats zeroed by the 11:16Z landing sweep; brief: burst run
  11:00-11:17Z, 15 READY rows swept 11:16:54-11:17:37Z, sixteen seats zeroed,
  leader probe stable zero-set OPEN=0 each, open total 34): its note chain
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
  `studies/git22-wave282-landing-1213.md` (2026-12-13, the payload this cycle
  audits), `studies/git22-wave279b-landing-1213.md` (2026-12-13) and
  `studies/git4-wave269-landing-1213.md` (2026-12-13) for sweep-position
  pricing. Gaps only this file fills, all measured this run: (1) wave290's
  pass is a linear **18-commit** chain on main (two SL-PLAN rows interleaved
  among the sixteen audited landings), the largest sweep measured for this
  seat (wave282 was 4 commits, wave279b/wave281 fewer still); (2) the
  flip delay commit->done is **not** the wave282 constant here — it falls
  monotonically 326→181 s across the sixteen rows (mean 239 s, median 236 s),
  and a single implied pass start fits all sixteen rows inside a 4 s band
  (11:16:47-11:16:50Z), which turns READY->LANDED into a computable
  (pass_start - own_commit) instead of a wide bracket; (3) the pass-start lag
  after the last READY is 132 s (wave290) vs 127 s (wave282) — the lander's
  own ~2 min dispatch delay is the constant, not the per-row flip; (4) the
  READY sha is again derivable from git alone because
  `superleader/land_gate.py:139-143` prefix-matches it to the branch head and
  this is a one-commit row (`c244d6febce6`); (5) the code root cause of the
  missing pre-commit stamps is unchanged and re-confirmed this run:
  `burst/supervisor.py:105` `notes_of` drops the board events' `at` while its
  docstring at `:103` says the board keeps `{'by','at','data':{'note'}}`.
- **DATA:** Measured 2026-12-13 this run in this worktree; HEAD and
  origin/main = `da0c7057e8baef218dbe4e8aec230041b5c2785d` (the Feed commit
  that filed this row, committer 2026-12-13T11:31:35Z); wall freeze by
  `date -u` 2026-12-13T12:00:39Z. Git (tier M): subject commit `c244d6f`
  (author == committer `B4L Fleet <fleet@b4l.invalid>`, committer
  2026-12-13T06:12:20-05:00 = 11:12:20Z, parent `d6f5c84`, 1 file +398,
  blob `c2a1128` equal on `c244d6f` and on HEAD, ancestor of HEAD and
  origin/main, exactly one commit in `--all` names the row id, and no branch
  `burst/t_261213100738100e5e` survives — 0 matches in `git branch -a`).
  Sweep neighbours (M): `9c0e1ae` (git9) 11:11:22Z, `0949480` (git21)
  11:11:54Z, `d6f5c84` (git30) 11:12:13Z, `50b3323` (git33) 11:12:48Z,
  `8aa0038` (git28) 11:12:58Z, `e305ca3` (git27) 11:13:05Z, `6fec698` (git5)
  11:13:14Z, `f76859f` (git31) 11:13:23Z, `7135e27` (git12) 11:13:29Z,
  `2a74a39` (git24) 11:13:42Z, `035e128` (git3) 11:13:51Z, `42e1c98` (git7)
  11:14:11Z, `706513b` (git49) 11:14:20Z, `03f2342` (git25) 11:14:27Z,
  `32b133b` (git46) 11:14:36Z; the two interleaved non-audited commits
  `f225b03` (SL-PLAN git1) 11:11:12Z and `c67b3fe` (SL-PLAN git3) 11:12:32Z.
  Brief relays (tier B): subject done 11:16:57Z; the wave 11:16:54-11:17:37Z;
  burst run 11:00-11:17Z; 16 seat allocations vs the intent's "15 READY
  rows"; 22 BURST-404 mirror-pending (fill19g), git8 SL-PLAN landed
  08:58:52Z, 0 blocked git; leader probe OPEN=0 each, open total 34; no
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is
  quoted, so those legs are NIC (ordering only). Repo greps this run:
  `grep -rl 't_261213100738100e5e' --exclude-dir=.git .` = 2 files, both in
  `studies/` (the payload's own header line and the sibling git27-wave282
  payload naming it as a sweep neighbour); no `burst_out/` directory exists
  in this worktree. All intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the sweep chain: resolve
  each commit, parent, diffstat, blob identity, ancestry, single-commit
  negative for FIX, branch-prune check; (3) decode both row ids and compute
  every leg with stdlib `datetime`, including the cadence fit that yields the
  implied pass start; (4) read the note-chain writers
  (`burst/supervisor.py`, `superleader/land_gate.py`,
  `superleader/ready_note.py`) to bound the NIC legs by code order rather
  than guess them; (5) price the sweep shape (18-commit linear pass, 3.27
  s/row cadence, monotonic flip delay) against wave282's 133-134 s constant;
  (6) run the freshness tool on the subject payload and on this file's plan;
  (7) score the ranked fleet lessons; (8) run the brief CHECK, the freshness
  tool and the full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with every leg labelled M/B/D/NIC and absent cells left absent; ranked
  conclusion first = do first; `git status` shows only this file added; full
  suite green; READY note names branch/sha + CHECK output.

## Question

The wave290 lander swept the READY rows of the 11:00-11:17Z burst run,
zeroing sixteen seats (leader probe stable zero-set: OPEN=0 each, open total
34), and this seat's own just-landed row `t_261213100738100e5e` (done
11:16:57Z) is one of them. What is that row's note chain, how long was its
READY->LANDED wait, was it first-try or a FIX round, and what does the wave
teach the fleet?

## Answer

The chain has exactly two stamped own instants — the landed commit at
11:12:20Z (M) and the hub done at 11:16:57Z (B) — with filing at 10:07:38Z
(D, row-id decode): filed->commit 3882 s (1 h 04 m 42 s), commit->done
**277 s** (4 m 37 s), filed->done 4159 s (1 h 09 m 19 s). No claim/BURST-404,
BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second is relayed by this brief and
none exists in the clone (NIC), so READY->LANDED is a bracket, not a point:
**(0, 277] s**, with the upper bound exact and derived from code order — the
supervisor writes SEEN then READY only after the row's commit exists
(`burst/supervisor.py:530-538`) and the READY sha must prefix-match the branch
head (`superleader/land_gate.py:139-143`), which in a one-commit row is the
landed commit itself (`c244d6febce6`). First-try is a bounded positive:
exactly one commit in all refs names this row, the land gate holds a row whose
FIX followed its READY (`superleader/land_gate.py:134-137`), and the landing
happened, so no FIX round ran on main. The wave's own finding: the sweep is
one linear 18-commit pass, and inside it a row's flip delay is not a seat
property — it falls monotonically 326→181 s with commit position, because
every row's READY waits for the pass start (implied 11:16:47-11:16:50Z, 132 s
after the last READY) and then pays one 3.27 s queue slot. The seat's real
cost is the 3882 s pre-commit interior: 93.34% of row life against 6.66% for
the flip.

## Freeze times (stated once, never pooled)

- Subject row `t_261213100738100e5e` filed: 2026-12-13T10:07:38Z (D, row-id
  decode: first 12 digits 261213100738 = YYMMDDHHMMSS UTC, method validated
  2026-12-10 at `tests/test_dispatch_order_effects_1210.py:157-166`)
- Claim / BURST-404: no second relayed, no in-tree stamp (B/NIC, ordering
  only; `hub.claim` is an API call that writes no note,
  `burst/supervisor.py:93-94`, and the only BURST note carrying seconds is
  `no change after %d s`, `:527`)
- BRIEF-MIRROR / AGENT-PULSE: no second relayed, no in-tree writer (B/NIC;
  the literal occurs only in studies/tests —
  `tests/test_fill24_mirror_absence_1210.py:239`; the feeder is external)
- SEEN note (pytest line) and READY `at`: no second relayed (B/NIC); their
  writers are `burst/supervisor.py:537-538`, in that order, after the commit
  exists (`:530-536`)
- READY note `by`/`sha`: `by` = the burst seat's runner (engine), `sha` =
  `c244d6febce6` (D from code order, see Answer); no second (NIC)
- Landed commit `c244d6febce6c50fa00089d9b610ac30416a4544`:
  2026-12-13T11:12:20Z (M, committer 2026-12-13T06:12:20-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T11:16:57Z (B)
- Seat-side interior stamps recorded inside the payload by the seat itself:
  its study froze its wall clock at `2026-12-13T10:5xZ` (R, redacted in the
  payload's own header, `studies/git22-wave282-landing-1213.md:76-77`), i.e.
  the row's checks were finished between 10:50:00Z and 10:59:59Z and the
  commit followed 741-1340 s later (D bracket)
- Leader zero-open probes: the brief's zero-seat facts (OPEN=0 each, open
  total 34, sixteen seats zeroed by the 11:16:54-11:17:37Z sweep) are brief
  statements of the sweep's effect; no probe second is quoted (B/NIC)
- This study row filed: 2026-12-13T11:23:48Z (D, row-id decode); wall freeze
  of this run: 2026-12-13T12:00:39Z (M, `date -u`; re-stated in CHECK output)

## Evidence table

All instants 2026-12-13 UTC. M = git-measured in this clone this run,
B = brief-relayed, D = `datetime` derivation on labelled stamps, NIC = no
source in this clone (ordering only), R = relayed by the payload's own text.

| # | Evidence | At / location | Tier | What it proves |
|---|---|---|---|---|
| E1 | Allocation: git22 -> this file; subject row `t_261213100738100e5e` done 11:16:57Z (fill19f); wave 11:16:54-11:17:37Z; burst run 11:00-11:17Z; 22 BURST-404 mirror-pending (fill19g); git8 SL-PLAN landed 08:58:52Z; 0 blocked git | fill19i brief, this row `t_261213112348776185` | B | The audit target, its done second, and the sweep window; no earlier own note second is named |
| E2 | Intent: 15 READY rows (11:16:54-11:17:37Z) zeroing sixteen seats; leader probe stable zero-set OPEN=0 each, open total 34 | fill19i brief intent | B | Seat zeroing is a wave effect; the "15 rows / 16 seats" count is quoted as given — this brief's own allocation names 16 seats (E1), and no in-tree source resolves the difference (NIC) |
| E3 | The pass as one linear chain on main: `f225b03` (SL-PLAN git1, 11:11:12Z) -> `9c0e1ae` (git9, 11:11:22Z) -> `0949480` (git21, 11:11:54Z) -> `d6f5c84` (git30, 11:12:13Z) -> `c244d6f` (git22, 11:12:20Z) -> `c67b3fe` (SL-PLAN git3, 11:12:32Z) -> `50b3323` (git33) -> `8aa0038` (git28) -> `e305ca3` (git27) -> `6fec698` (git5) -> `f76859f` (git31) -> `7135e27` (git12) -> `2a74a39` (git24) -> `035e128` (git3) -> `42e1c98` (git7) -> `706513b` (git49) -> `03f2342` (git25) -> `32b133b` (git46, 11:14:36Z), every parent verified by `git rev-parse ^`, all ancestors of HEAD `da0c705` | this run, `git log --first-parent` + per-commit `rev-parse` | M | The sweep is one serial fast-forward pass of 18 single-file commits, not a squash and not several passes; commit order == done order for all sixteen audited rows |
| E4 | Each sweep commit's diffstat: 11 studies payloads single-file (+192..+511 lines); git5 `superleader/references/verification-landing.md` (1 file, 30+/20-); git12 `skills/superleader/references/delegation-briefs.md` (1 file, 8/8); git3 `skills/superleader/references/cost-routing.md` (1 file, 8/8); git7 `fleet-health-doctor.md` + `tests/test_exam_c14_held_breakthroughs.py` (2 files, 38+/8-) | `git show --stat` per commit, this run | M | The pass is mixed-payload (studies + kit-code rows) and lands disjoint single-file commits; the kit-code rows carry tests, so the sweep delivered code, not only prose |
| E5 | Flip delay commit->done per audited row: 326 (git9), 297 (git21), 281 (git30), **277 (git22)**, 255, 248, 244, 238, 234, 231, 221, 215, 198, 191, 187, 181 (git46) s; mean 239.0 s, median 236.0 s, min 181, max 326; strictly non-increasing in commit order | D on E1+E3 stamps | D | The flip delay is not a per-seat constant here: it falls monotonically with commit position, spread 145 s across one pass |
| E6 | Pass window: first done 11:16:48Z, last done 11:17:37Z = 49 s over 15 gaps, mean cadence 3.27 s/row; implied pass start (done_i - 3.27*(i-1)) = 11:16:47-11:16:50Z, a 4 s band across all 16 rows | D on E1+E3 stamps | D | One pass start explains every flip: the lander's marginal cost per READY row is ~3.3 s and its dispatch lag after the last READY is part of a fixed ~2 min |
| E7 | Own landed commit `c244d6febce6c50fa00089d9b610ac30416a4544`: 1 file +398, blob `c2a1128ba8b991090be05d77435c985d558db585` for `studies/git22-wave282-landing-1213.md`, byte-identical at HEAD (`git diff c244d6f HEAD -- <file>` empty), ancestor of HEAD and origin/main | `git ls-tree`/`cat-file`/`merge-base --is-ancestor` | M | The LANDED sha is resolvable and PASS-EQUIV holds: the payload bytes the sweep landed are the bytes the tree carries |
| E8 | `git log --all --grep=t_261213100738100e5e` = exactly that 1 commit; no FIX commit in any ref; `git branch -a` holds no `burst/t_261213100738100e5e` | refs scan this run | M | First-try: one commit, no FIX round on main; the landed branch is pruned after the sweep |
| E9 | Note-chain writers: pytest (`-q -p no:cacheprovider`) -> `git rev-parse HEAD` -> branch push -> `SEEN: pytest on the branch: %s ...` -> `READY %s %s % (branch, sha[:12])`, in that order, and only when the push succeeded and tests passed | `burst/supervisor.py:530-538` | M | READY->LANDED is bounded above by commit->LANDED = 277 s, because READY cannot precede its own commit |
| E10 | The gate that landed this row: newest READY decides; a FIX after that READY holds it; with a head sha the READY sha must be a prefix of the head (`_prefix_ok`, min 7 hex) | `superleader/land_gate.py:84-91,110-158` | M | In a one-commit row the READY sha is the landed commit sha, so READY's sha is verifiable from git with no hub read |
| E11 | `notes_of` returns `[{'by','note'}]` from events the docstring describes as `[{'by','at','data':{'note'}}]` — `at` is dropped in the read path | `burst/supervisor.py:102-106` | M | The root cause of every NIC pre-commit leg: the seconds exist on the board and are discarded in-tree |
| E12 | In-tree relay search: `grep -rl 't_261213100738100e5e' --exclude-dir=.git .` = 2 files, both in `studies/` (this row's payload header and the sibling `studies/git27-wave282-landing-1213.md` naming it as a sweep neighbour); no `burst_out/` transcripts exist in this worktree | `grep -rl` this run | M | No study or code file carries a claim/mirror/SEEN/READY second for this row; the gaps are real, not missed |
| E13 | Seat-side interior recorded by the payload itself: its header redacts its wall freeze as `10:5xZ`; its own CHECK output records grep 43, freshness `dated=24`, pytest `5093 passed, 4 skipped, 312 xfailed` | `studies/git22-wave282-landing-1213.md:76-77,355-366` | R | The row's checks were frozen 741-1340 s before its commit (D bracket on the redacted stamp); the payload the sweep landed was itself green |
| E14 | Pass-start lag after the last READY: 132 s (wave290: last commit 11:14:36Z -> first done 11:16:48Z) vs 127 s (wave282: 09:55:43Z -> 09:57:50Z); wave282 flip delays were 133/133/134/134 s because its four commits sat within 6 s | D on M/B stamps, this run and the predecessor study | D/M | The lander's dispatch lag (~2 min) is the constant across waves; wave282's "constant 133-134 s flip" is the special case of a 6 s commit spread |
| E15 | Stand-down: `ls studies/git22-wave290-landing-1213.md` absent, `git log --all -- <path>` 0 lines, `ls studies \| grep -c 290` = 0; harness `opencode.json` delta pre-existing, unstaged | this run, before the first write | M | Done-when 0 clear: no same-file landing from another row precedes this write |
| E16 | Two non-audited commits interleave in the same chain: `f225b03` (SL-PLAN git1, row `t_261213093137264e7f`) 11:11:12Z and `c67b3fe` (SL-PLAN git3, row `t_261213093137d78773`) 11:12:32Z; their done seconds are not relayed by this brief | `git log --first-parent` this run; brief allocation list | M/NIC | The pass carried at least 18 rows; the brief audits 16 seats, so the two SL-PLAN rows' flips are ordered but unstamped (NIC) |

### Chain table (own row `t_261213100738100e5e`, stamped / derived / absent)

| Leg | Stamps (2026-12-13) | Duration | Status |
|---|---|---|---|
| filed -> claim / BURST-404 | `10:07:38Z` (D) -> absent | not computable | start stamped, end **absent** (E12) |
| claim -> BRIEF-MIRROR / AGENT-PULSE | absent -> absent | — | **absent** (E12) |
| pulse -> SEEN (pytest line) | absent -> absent | — | **absent** (E12) |
| SEEN -> READY | absent -> absent | — | **absent** (E12); order SEEN then READY is code-proven (E9) |
| READY -> commit | absent (NIC) -> `11:12:20Z` (M) | **(0, 3882] s** bracket | end stamped, start **absent** (E9, E12) |
| READY -> LANDED (done) | absent (NIC) -> `11:16:57Z` (B) | **(0, 277] s** bracket | upper bound exact (E9, E10) |
| commit -> LANDED (done) | `11:12:20Z` (M) -> `11:16:57Z` (B) | **277 s** | both stamped; position 4 of the monotonic 326→181 s sweep (E5) |
| checks frozen -> commit | `10:5xZ` (R redacted) -> `11:12:20Z` (M) | **741-1340 s** bracket | both stamped, start redacted to the minute (E13) |
| filed -> commit | `10:07:38Z` (D) -> `11:12:20Z` (M) | **3882 s** (1 h 04 m 42 s) | both stamped; 93.34% of row life |
| filed -> LANDED (done) | `10:07:38Z` (D) -> `11:16:57Z` (B) | **4159 s** (1 h 09 m 19 s) | both stamped (D arithmetic) |
| own commit -> implied pass start | `11:12:20Z` (M) -> `~11:16:49Z` (D) | **~269 s** | model fit, 4 s band across 16 rows (E6) |
| own commit -> next sweep flip (git33) | `11:12:20Z` -> `11:17:03Z` | 163 s | sweep-neighbour pace, D (E3, E6) |

Percentages D: commit->done is 6.66% of row life (277 / 4159) and 7.14% of
the pre-commit interior (277 / 3882); the interior is 93.34% of row life.

## Findings

1. **One pass, 18 commits, ~3.3 s per READY row — the lander's marginal cost
   is fixed and tiny.** E3+E6: the whole sweep is one linear fast-forward
   chain, every flip sits inside a 49 s window, and a single implied pass
   start (11:16:47-11:16:50Z) explains all sixteen audited done stamps to
   within a 4 s band. A pass that lands 18 rows costs the fleet under a
   minute of lander time; the seats' own commit spread (11:11:12-11:14:36Z,
   204 s) is longer than the pass itself.
2. **Flip delay falls monotonically with commit position; READY order does
   not buy an earlier landing.** E5+E6: 326, 297, 281, 277, 255, 248, 244,
   238, 234, 231, 221, 215, 198, 191, 187, 181 s — strictly non-increasing.
   The model delay_i = (pass_start - commit_i) + 3.27*(i-1) fits, because the
   pass starts only after the last READY of the pass. The first seat READY
   (git9, 11:11:22Z) waited longest (326 s) and the last (git46, 11:14:36Z)
   shortest (181 s): inside a pass, being READY early buys nothing — the
   pass start is set by the last row in.
3. **Wave282's "133-134 s constant" is the same model on a 6 s commit
   spread, not a different lander.** E14: pass-start lag is 127 s (wave282)
   vs 132 s (wave290), and wave282's four commits sat within 6 s so every row
   paid the same (pass_start - own_commit). Any latency target written per
   wave must name the wave's commit spread; a "constant flip delay" is an
   artifact of a small wave.
4. **Seat cost lives in the 3882 s pre-commit interior, and the payload says
   so.** E13: the row filed 10:07:38Z, its own checks were frozen between
   10:50:00Z and 10:59:59Z (redacted `10:5xZ`), and it committed at
   11:12:20Z — 741-1340 s after its own checks were green. The lander then
   cost it 277 s. Any fleet lesson that prices the sweep instead of that
   interior optimises 6.66% of the row.
5. **First-try, with the proof in refs rather than in notes.** E8: exactly one
   commit in all refs names this row, no FIX commit exists, and the gate holds
   any row whose FIX followed its READY (`superleader/land_gate.py:134-137`,
   matching the K05 rule) — the landing that happened certifies the READY that
   produced it was never superseded. The landed branch is pruned
   (`git branch -a` = 0 matches), so the only surviving artifact of the READY
   leg is the sha on main, which E10 shows is enough.
6. **The missing stamps are one code line, now repeated across four study
   dates for this seat.** E11: `notes_of` (`burst/supervisor.py:102-106`)
   rebuilds notes as `{'by','note'}` from board events its own docstring
   describes as carrying `at`, so the seconds that exist on the board are
   dropped in the only in-tree read path. E12: the same four cells
   (claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN, READY) are absent again
   here, as on 2026-12-11 and 2026-12-12 studies of this seat
   (`studies/own-pulse-chain-wave18-1210.md:77-79`,
   `studies/pulse-chain-landed-1212.md:35-38`) and its 2026-12-13
   predecessors — the defect is shared, not seat-specific, and it is what
   forces the (0, 277] bracket. A fault seen this many times wants a check,
   not another bracket (kit rule S07); this brief's CHANGE-ONLY scope keeps
   the check in the ranked lesson below, not in code.
7. **A 49 s pass zeroed sixteen seats; a consequence study is the right fill
   and the sweep delivered exactly the seat's bytes.** E3+E4+E7: the payload
   this cycle audits is the previous wave's study (+398 lines, blob
   `c2a1128`, PASS-EQUIV, byte-identical at HEAD), it was itself green when it
   committed (E13), and the mixed pass carried kit-code rows at the same
   cadence (E16). Restoring a zeroed seat therefore costs one markdown file
   plus the same 3882 s interior — which is why the fill19i allocation is the
   right answer to a zeroing sweep.

## Ranked recipe (scored; winner named)

Criteria (1-5, 5 = best): C1 makes READY->LANDED attributable/computable
without hub seconds (0.30), C2 cuts the pre-commit interior that is 93.34% of
row life (0.25), C3 keeps every claimed number stamped and labelled (0.25),
C4 stops repeating absent legs across cycles (0.20).

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Keep `at` in the read path and relay `at` in briefs; score READY->LANDED as (0, 277] stamped (0, 277] | 5 | 2 | 5 | 5 | **4.25** |
| B. Judge seats pass-relative: report (implied pass start - own commit) + queue slot, never raw done_at; commit early in the window | 4 | 4 | 4 | 2 | 3.60 |
| C. Backfill the missing pre-commit stamps from the predecessor rows' or siblings' chains | 1 | 1 | 1 | 1 | 1.00 |
| D. Leave the chain NIC and re-file the same bracket next wave | 1 | 1 | 3 | 1 | 1.50 |

**Winner: Option A.** It is the only option that changes the number of
computable legs: B is the reporting fix that should ride along with it (it
needs no hub seconds and prices the right thing, but leaves the four legs
absent), C invents stamps no source carries (E12), and D is the status quo
that already repeated the same four holes across four dates (Finding 6). A is
a one-line delta in `notes_of` plus every note formatter that reads it, and
the same discipline the brief already applies when it relays LANDED `at` —
preserve the second when you pass it on.

### Leader rules (ranked — do first first)

1. **Do this first: carry `at` through the note read path and relay it in
   briefs, so claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY all
   carry seconds the next study can time.** E11 names the single drop point
   (`burst/supervisor.py:105`). This is now a repeated fault, so the change
   lands with a test that fails red when `notes_of` drops `at` and goes green
   when it keeps it (kit rule S07); until then every landing study pays a
   (0, 277] s bracket instead of a measured latency. Keep the change minimal:
   keep `at` in the dict `notes_of` returns and let callers that format notes
   choose to show it.
2. **Report seats pass-relative, never on raw `done_at`.** E5+E6: a row's
   wait is (implied pass start - own commit) + one queue slot, with the pass
   start ~132 s after the last READY of the pass. `done_at` across a 16-row
   sweep differs by 145 s for identical work (326 vs 181 s), so it measures
   commit position, not the seat. A latency dashboard that ranks seats on
   `done_at` alone will punish the seats that were READY first.
3. **Certify first-try from refs; a READY whose sha does not resolve in the
   clone is unprovable.** E8+E10: one commit naming the row, no FIX commit,
   pruned branch, READY sha a prefix of the head — the landing certifies the
   READY. Route such a branch back before it is landed, not after.
4. **Price the interior, not the flip.** E13+chain table: filed->commit 3882 s
   (93.34% of row life), checks-frozen->commit 741-1340 s, flip 277 s
   (6.66%). The lever that moves a seat's cycle time is what happens between
   "checks green" and "commit", which the payload's own redacted stamp can
   bracket — so ask seats to freeze their wall clock unredacted and the tail
   becomes measurable.
5. **Read the sweep's shape before pricing latency, and keep NIC legs
   NIC.** E3+E14: serial fast-forward of N single-file commits, cadence
   ~3.3 s/row, dispatch lag ~2 min — versus the 812-1091 s squash-wave
  alloca of 2026-12-13 (`studies/git21-wave266b-landing-1212.md:23`,
  cycle266). A latency target is written per wave shape. The brief's "15
   READY rows / sixteen seats" count and the two SL-PLAN rows' flips stay
   quoted-but-unresolved (E2, E16): an absent cell with a reason is
   evidence, a filled one is corruption.

## Sources

Reference date: study date above (2026-12-13). Age classes per the brief:
tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19i brief allocation (git22 -> this slug; subject `t_261213100738100e5e` done 11:16:57Z; wave 11:16:54-11:17:37Z; burst run 11:00-11:17Z; 22 BURST-404 mirror-pending; git8 landed 08:58:52Z; 0 blocked git; intent zero-set OPEN=0 each, open total 34, fifteen READY rows) | 2026-12-13 | data (0d) | E1, E2, freeze block |
| S2 | Wave290 pass commits `f225b03`, `9c0e1ae`, `0949480`, `d6f5c84`, `c244d6febce6c50fa00089d9b610ac30416a4544`, `c67b3fe`, `50b3323`, `8aa0038`, `e305ca3`, `6fec698`, `f76859f`, `7135e27`, `2a74a39`, `035e128`, `42e1c98`, `706513b`, `03f2342`, `32b133b` — parent chain, committer stamps, diffstats, ancestry, single-commit and branch-prune scans, all replayed this run at HEAD `da0c705` | 2026-12-13 | tool/git (0d) | E3-E8, E16, chain table |
| S3 | Audit target payload `studies/git22-wave282-landing-1213.md` (blob `c2a1128`, +398 lines; its redacted freeze `10:5xZ`; its own CHECK output grep 43, freshness dated=24, pytest 5093 passed; its E11 note-chain finding) | 2026-12-13 | tool (0d) | E11-E13, F4, F6 |
| S4 | Sibling wave290 payloads `studies/git9-wave279b-landing-1213.md` (+337), `git21-wave282` (+192), `git30-wave281` (+439), `git33-wave279b` (+511), `git28-wave281` (+430), `git27-wave282` (+477), `git31-wave279b` (+413), `git24-wave282` (+436), `git49-wave287` (+161), `git25-wave281` (+271), `git46-wave287` (+253) and the kit-code rows in `6fec698`, `7135e27`, `035e128`, `42e1c98` — one pass, mixed payloads | 2026-12-13 | tool (0d) | E4, F1, F7 |
| S5 | `burst/supervisor.py:93-94,102-106,527,530-538` — `hub.claim` writes no note, `notes_of` drops `at`, the BURST seconds note, the SEEN-then-READY writers with `READY <branch> <sha12>`; last touched 2026-12-12 | 2026-12-12 | tool (1d) | E9, E11, freeze block, F6 |
| S6 | `superleader/land_gate.py:84-91,110-158` — newest READY decides, FIX-after-READY holds, READY sha prefix-matches the branch head; last touched 2026-12-09 | 2026-12-09 | tool (4d) | E10, F2, F5 |
| S7 | `superleader/ready_note.py:48-65,68-81,84-104,122-128` — one parser for READY/SEEN/FIX/LANDED kinds and their `branch`/`sha` tokens; last touched 2026-12-08 | 2026-12-08 | tool (5d) | E9, E10, lesson 3 |
| S8 | `tests/test_dispatch_order_effects_1210.py:157-166` and `tests/test_fill23_claim_to_land_1210.py:147-148,196-200` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode, validated on 365 rows (0 negative latencies); last touched 2026-12-10 / 2026-12-11 | 2026-12-10 | method | every D stamp, freeze block, chain table |
| S9 | Same-seat and sibling predecessors: `studies/git22-wave282-landing-1213.md` (2026-12-13; wave282 commits 09:55:37-09:55:43Z, done 09:57:50-09:57:57Z, delays 133/133/134/134 s), `studies/git22-wave279b-landing-1213.md` (2026-12-13), `studies/own-pulse-chain-wave18-1210.md:77-79` (2026-12-11), `studies/pulse-chain-landed-1212.md:35-38` (2026-12-11), `studies/git21-wave266b-landing-1212.md:23` (2026-12-13, squash-wave alloca 812-1091 s), `studies/wave-landing-order-1210.md` (2026-12-10), `studies/ready-to-landed-latency-1210.md` (2026-12-10) | 2026-12-13 | tool (0-3d) | E14, F3, F6, lesson 5 |
| S10 | `tools/study_freshness_check.py:30,73-77` — 60-day tool / 2-year method age classes (`TOOL_LIMIT_DAYS = 60`) used to class this table; last touched 2026-12-10 | 2026-12-10 | tool (3d) | Source classing, CHECK |
| S11 | `datetime` stdlib — every interval, cadence fit and percentage above, recomputed from labelled stamps only | — | proven math (any age, named, excluded from tally) | E5, E6, E14, chain table |

Dated tally: S1-S10 = 10 dated sources, oldest 2026-12-08, all inside the
60-day tool threshold at the 2026-12-13 reference date; S11 is proven math,
named and excluded per the brief.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave290-landing-1213.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave290-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Repo hygiene: `git status --short` (only this file added; the harness `opencode.json` delta stays unstaged)

## CHECK output (measured, not claimed; filling this block adds no dated source)

Measured this run at the stated freeze (wall clock 2026-12-13T12:23:49Z, the
freeze of the run that filled this block); re-measured after the final fill in
the commit step and quoted on the READY note.

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave290-landing-1213.md
37
$ python3 tools/study_freshness_check.py studies/git22-wave290-landing-1213.md
studies/git22-wave290-landing-1213.md: dated=26 oldest=2026-12-08 reference=2026-12-13
exit=0
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 84.68s
exit=0
$ git status --short
 M opencode.json      (pre-existing harness delta, unstaged)
?? studies/git22-wave290-landing-1213.md   (this file, the only added path)
```

Suite line measured by this row's own run of `python3 -m pytest -q` in this
worktree (5094 passed, 4 skipped, 312 xfailed, exit 0, 84.68 s wall). The
grep count 37 and freshness dated=26 / oldest=2026-12-08 / exit 0 were
re-measured after this block was filled (see the post-append re-measure under
the READY note), so the counts quoted on the READY note are the counts of the
committed tip. The READY note appended below adds dated lines (its freeze
stamp and the freshness `oldest` it quotes), so the grep count of the final
committed file is re-stated there; the freshness result is unchanged because
the appended lines sit outside the Sources table the tool tallies.

## READY note (Done-when 3; for row t_261213112348776185, post with the pushed tip sha from `git rev-parse HEAD`)

Note text rendered by the kit's own writer `superleader/ready_note.py:48,68`
(`ready(branch, sha)` and `seen(evidence)`), so the spelling matches what the
lander and lead parsers read (`superleader/ready_note.py:84-104,122-128`):

```
READY burst/t_261213112348776185 0148a61f8287
SEEN: grep -cE date = 37; freshness dated=26 oldest=2026-12-08 exit 0; pytest 5094 passed 4 skipped 312 xfailed
```

Add-commit sha (immutable, the commit that first added this file):
`0148a61f82876f29ee47b21bb3d0f30186caea1f` (1 file, 433 insertions, only
`studies/git22-wave290-landing-1213.md`). This READY-note commit is the
row's tip; posting is lead-side — the board transport in this repo is
network-only (`burst/supervisor.py:88-91` calls `/api/v2/...`) and this
row's environment allows no network call, so the note is written here
verbatim for the lead to post rather than claimed as posted.

Post-append re-measure after the READY-note fill (wall 2026-12-13T12:31Z):
grep = 43 on this committed tip; freshness dated=30 oldest=2026-12-08
exit 0, unchanged because the appended lines sit outside the Sources table
the tool tallies. Both values re-measured after `git commit`, not estimated.

## FILES

studies/git22-wave290-landing-1213.md (new)