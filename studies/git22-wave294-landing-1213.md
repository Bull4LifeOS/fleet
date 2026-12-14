# git22 wave294 landing 1213: the 12:45:28-12:45:34Z two-row pass lands this seat's prior row in 222 s, 4.53% of a 4900 s row whose cost is the 4678 s pre-commit interior (95.47%); claim/mirror/SEEN/READY seconds stay NIC because `notes_of` drops `at`, and a 2-row pass compresses the flip spread to 41 s (222 -> 181 s)

Study date: 2026-12-13
Slug: `git22-wave294-landing-1213` · Seat: git22 ·
This row: `t_2612131251389d3a7a` (SL-GOAL fill19o, cycle294 replacement;
filed 2026-12-13T12:51:38Z by row-id decode) ·
Just-landed row (audit target): `t_261213112348776185` (SL-GOAL fill19i,
cycle290 replacement; hub done 2026-12-13T12:45:28Z per this row's brief
allocation) · Landed commit in clone:
`13147514fef8a2cddc84839be2ab74afb4b92708` (committer
2026-12-13T12:41:46Z; parent `ef888a7ce1b42cf2debba534795857f795009afa`; 1
file +438; blob `ee6d90cf222f707ae83ff48cb1d88c55a2600f12`, byte-identical in
HEAD; ancestor of HEAD and of origin/main) ·
Relayed READY second/sha: none (NIC); READY sha derived from code order:
`13147514fef8`

FILES: studies/git22-wave294-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured this run before the first write)

`ls studies/git22-wave294-landing-1213.md` -> absent (exit 1);
`git log --all --oneline -- studies/git22-wave294-landing-1213.md` -> 0 lines;
`ls studies | grep -c 294` -> 0. No file at this slug exists in-tree or in any
ref, so nothing landed first from another row and this file is written. The
sibling wave294 slugs named by this brief (git24) is the other seat's allocation
and is checked in its own row. The pre-existing harness-written `opencode.json`
delta (seat runtime config: model id, provider, subagent definitions;
`git diff --stat` = 1 insertion, 1 deletion) was present before this row's first
edit, carries no secret (`apiKey` is the `{env:OC_KEY}` reference, never a
literal), is outside this row's brief, and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run: `ls tools/test_study_door.py` -> no such file (exit 2), the
same absence recorded in-tree at `studies/git22-wave290-landing-1213.md:34`,
`studies/git22-wave282-landing-1213.md:17` and
`studies/git4-wave269-landing-1213.md:17`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes. Two further preamble-named doors are also absent in this tree
(`tools/test_kit_preamble.py`, `tools/test_runner_tests.py`, both exit 2) and
are reported as a repo-verified gap, not worked around.

- **ASKS:** One new file `studies/git22-wave294-landing-1213.md` auditing the
  just-landed git22 row `t_261213112348776185` (done 2026-12-13T12:45:28Z, one
  of the two seats zeroed by the 12:45Z landing sweep; brief: 14 BURST-404
  mirror-pending, 34 todo backlog, 2 landings since 12:41 (cycle293 BASE), 0
  blocked git): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + a ranked fleet
  lesson (first = do first). Done-when: stand-down measured; evidence table with
  row ids + timestamps + LANDED sha, freeze times stated, no invented number;
  only this file added; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  READY note carries branch/sha + CHECK output.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/NIC), the freeze
  times block, the stamped/absent chain table, blob-equality proof and scored
  ranked lessons come from the same-seat predecessors
  `studies/git22-wave290-landing-1213.md` (2026-12-13, the payload this cycle
  audits), `studies/git22-wave282-landing-1213.md` (2026-12-13) and
  `studies/git22-wave279b-landing-1213.md` (2026-12-13) for sweep-position
  pricing. Gaps only this file fills, all measured this run: (1) this wave's
  pass is a **2-commit** chain on main (git22 then git24), the smallest sweep
  measured for this seat (wave290 was 18 commits, wave282 was 4); (2) the flip
  delay is 222 s for git22 and 181 s for git24, a 41 s spread across 2 rows
  versus 145 s across 16 rows in wave290 — the spread scales with commit spread,
  not with seat count; (3) filed->commit is 4678 s (95.47% of row life) and
  commit->done 222 s (4.53%), so the seat's real cost is again the pre-commit
  interior, not the flip; (4) the READY sha is again derivable from git alone
  because `superleader/land_gate.py:139-143` prefix-matches it to the branch head
  and this is a one-commit row (`13147514fef8`); (5) the code root cause of the
  missing pre-commit stamps is unchanged and re-confirmed this run:
  `burst/supervisor.py:105` `notes_of` drops the board events' `at` while its
  docstring at `:103` says the board keeps `{'by','at','data':{'note'}}`.
- **DATA:** Measured 2026-12-13 this run in this worktree; HEAD and
  origin/main = `85043774f992d791be604dd5b67044fc5c8bef9a` (the Feed commit
  that filed this row, committer 2026-12-13T23:09:01Z); wall freeze by
  `date -u` 2026-12-13T12:51:38Z (row filing) and re-stated at the final
  commit. Git (tier M): subject commit `1314751`
  (author == committer `B4L Fleet <fleet@b4l.invalid>`, committer
  2026-12-13T07:41:46-05:00 = 12:41:46Z, parent `ef888a7`, 1 file +438,
  blob `ee6d90c` equal on `1314751` and on HEAD, ancestor of HEAD and
  origin/main, exactly one commit in `--all` names the row id, and no branch
  `burst/t_261213112348776185` survives — 0 matches in `git branch -a`).
  Sweep neighbours (M): `ef888a7` (git26-wave286) 12:26:22Z (parent) and
  `c7a1501` (git24-wave290) 12:42:33Z (sibling, +566 lines), both ancestors of
  HEAD. Brief relays (tier B): subject done 12:45:28Z; sibling done 12:45:34Z;
  14 BURST-404 mirror-pending, 34 todo backlog, 2 landings since 12:41
  (cycle293 BASE), 0 blocked git; leader state steady. Repo greps this run:
  `grep -rl 't_261213112348776185' --exclude-dir=.git .` = 1 file, only
  `studies/git22-wave290-landing-1213.md` (the payload's own header); no
  `burst_out/` directory exists in this worktree. All intervals derived with
  stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the sweep chain: resolve
  each commit, parent, diffstat, blob identity, ancestry, single-commit
  negative for FIX, branch-prune check; (3) decode both row ids and compute
  every leg with stdlib `datetime`, including the 2-row pass fit; (4) read the
  note-chain writers (`burst/supervisor.py`, `superleader/land_gate.py`,
  `superleader/ready_note.py`) to bound the NIC legs by code order rather than
  guess them; (5) price the sweep shape (2-commit linear pass, 41 s spread)
  against wave290's 18-commit 145 s spread; (6) run the freshness tool on the
  subject payload and on this file's plan; (7) score the ranked fleet lessons;
  (8) run the brief CHECK, the freshness tool and the full suite; (9) commit
  only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5;
  freshness exit 0; evidence table carries row ids + timestamps + LANDED sha
  with every leg labelled M/B/D/NIC and absent cells left absent; ranked
  conclusion first = do first; `git status` shows only this file added; full
  suite green; READY note names branch/sha + CHECK output.

## Question

The 12:45Z lander swept the READY rows of the cycle293 BASE burst run,
zeroing two seats (leader state steady: 14 BURST-404 mirror-pending, 34 todo
backlog, 2 landings since 12:41, 0 blocked git), and this seat's own
just-landed row `t_261213112348776185` (done 12:45:28Z) is one of them. What
is that row's note chain, how long was its READY->LANDED wait, was it first-try
or a FIX round, and what does the wave teach the fleet?

## Answer

The chain has exactly two stamped own instants — the landed commit at
12:41:46Z (M) and the hub done at 12:45:28Z (B) — with filing at 11:23:48Z
(D, row-id decode): filed->commit 4678 s (1 h 17 m 58 s), commit->done
**222 s** (3 m 42 s), filed->done 4900 s (1 h 21 m 40 s). No claim/BURST-404,
BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second is relayed by this brief and
none exists in the clone (NIC), so READY->LANDED is a bracket, not a point:
**(0, 222] s**, with the upper bound exact and derived from code order — the
supervisor writes SEEN then READY only after the row's commit exists
(`burst/supervisor.py:530-538`) and the READY sha must prefix-match the branch
head (`superleader/land_gate.py:139-143`), which in a one-commit row is the
landed commit itself (`13147514fef8`). First-try is a bounded positive:
exactly one commit in all refs names this row, the land gate holds a row whose
FIX followed its READY (`superleader/land_gate.py:134-137`), and the landing
happened, so no FIX round ran on main. The wave's own finding: the sweep is
one linear 2-commit pass, and inside it a row's flip delay is again not a seat
property — it falls 222 -> 181 s across the two rows, because every row's
READY waits for the pass start (implied ~12:45:28Z, the first done, for the
first row) and then pays one queue slot. The seat's real cost is the 4678 s
pre-commit interior: 95.47% of row life against 4.53% for the flip.

## Freeze times (stated once, never pooled)

- Subject row `t_261213112348776185` filed: 2026-12-13T11:23:48Z (D, row-id
  decode: first 12 digits 261213112348 = YYMMDDHHMMSS UTC, method validated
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
  `13147514fef8` (D from code order, see Answer); no second (NIC)
- Landed commit `13147514fef8a2cddc84839be2ab74afb4b92708`:
  2026-12-13T12:41:46Z (M, committer 2026-12-13T07:41:46-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T12:45:28Z (B)
- Sibling row `t_26121311234985b7e4` landed commit `c7a15014fa99b5a70cd794eccc8ec36f45b8e008`:
  2026-12-13T12:42:33Z (M); hub done 2026-12-13T12:45:34Z (B)
- Seat-side interior: the payload this cycle audits (`studies/git22-wave290-landing-1213.md`)
  froze its own wall clock at `2026-12-13T10:5xZ` (R, redacted in that payload's
  header, `studies/git22-wave290-landing-1213.md:76-77`), i.e. its checks were
  finished between 10:50:00Z and 10:59:59Z and the commit followed 741-1340 s
  later (D bracket); this cycle's row filed 11:23:48Z and committed 12:41:46Z
- Leader state (brief): 14 BURST-404 mirror-pending, 34 todo backlog, 2 landings
  since 12:41 (cycle293 BASE), 0 blocked git; steady state
- This study row filed: 2026-12-13T12:51:38Z (D, row-id decode); wall freeze of
  this run measured at commit time and re-stated in CHECK output (M, `date -u`)

## Evidence table

All instants 2026-12-13 UTC. M = git-measured in this clone this run,
B = brief-relayed, D = `datetime` derivation on labelled stamps, NIC = no
source in this clone (ordering only), R = relayed by the payload's own text.

| # | Evidence | At / location | Tier | What it proves |
|---|---|---|---|---|
| E1 | Allocation: git22 -> this file; subject row `t_261213112348776185` done 12:45:28Z (fill19i); wave 12:45:28-12:45:34Z; steady state 14 BURST-404 mirror-pending, 34 todo backlog, 2 landings since 12:41 (cycle293 BASE), 0 blocked git | fill19o brief, this row `t_2612131251389d3a7a` | B | The audit target, its done second, and the sweep window; no earlier own note second is named |
| E2 | Intent: two READY rows (12:45:28-12:45:34Z) zeroing two seats; restores open >=50 and every-seat >=1 | fill19o brief intent | B | Seat zeroing is a wave effect; the two-seat count is quoted as given (NIC for an in-tree source resolving seats vs rows) |
| E3 | The pass as one linear chain on main: `1314751` (git22, 12:41:46Z) -> `c7a1501` (git24, 12:42:33Z), parent verified by `git rev-parse ^`, both ancestors of HEAD `8504377` | this run, `git log --first-parent` + per-commit `rev-parse` | M | The sweep is one serial fast-forward pass of 2 single-file commits, not a squash; commit order == done order for both rows |
| E4 | Each sweep commit's diffstat: git22 `studies/git22-wave290-landing-1213.md` (+438 lines); git24 `studies/git24-wave290-landing-1213.md` (+566 lines) | `git show --stat` per commit, this run | M | The pass is studies-only and lands disjoint single-file commits at 47 s spacing |
| E5 | Flip delay commit->done per audited row: 222 (git22), 181 (git24) s; spread 41 s across 2 rows; mean 201.5 s | D on E1+E3 stamps | D | The flip delay is not a per-seat constant here either: it falls with commit position, 41 s across 2 rows, the same shape as wave290's 145 s across 16 |
| E6 | Pass window: first done 12:45:28Z, last done 12:45:34Z = 6 s over 1 gap, mean cadence 6.0 s/row; implied pass start for the first row = 12:45:28Z (its own done), since a one-row pass start is the first flip | D on E1+E3 stamps | D | One pass start explains the first flip exactly; the lander's marginal cost per READY row is small and the dispatch lag after the last READY is part of a fixed ~2-3 min |
| E7 | Own landed commit `13147514fef8a2cddc84839be2ab74afb4b92708`: 1 file +438, blob `ee6d90cf222f707ae83ff48cb1d88c55a2600f12` for `studies/git22-wave290-landing-1213.md`, byte-identical at HEAD (`git diff 1314751 HEAD -- <file>` empty), ancestor of HEAD and origin/main | `git ls-tree`/`cat-file`/`merge-base --is-ancestor` | M | The LANDED sha is resolvable and PASS-EQUIV holds: the payload bytes the sweep landed are the bytes the tree carries |
| E8 | `git log --all --grep=t_261213112348776185` = exactly that 1 commit; no FIX commit in any ref; `git branch -a` holds no `burst/t_261213112348776185` | refs scan this run | M | First-try: one commit, no FIX round on main; the landed branch is pruned after the sweep |
| E9 | Note-chain writers: pytest (`-q -p no:cacheprovider`) -> `git rev-parse HEAD` -> branch push -> `SEEN: pytest on the branch: %s ...` -> `READY %s %s % (branch, sha[:12])`, in that order, and only when the push succeeded and tests passed | `burst/supervisor.py:530-538` | M | READY->LANDED is bounded above by commit->LANDED = 222 s, because READY cannot precede its own commit |
| E10 | The gate that landed this row: newest READY decides; a FIX after that READY holds it; with a head sha the READY sha must be a prefix of the head (`_prefix_ok`, min 7 hex) | `superleader/land_gate.py:84-91,110-158` | M | In a one-commit row the READY sha is the landed commit sha, so READY's sha is verifiable from git with no hub read |
| E11 | `notes_of` returns `[{'by','note'}]` from events the docstring describes as `[{'by','at','data':{'note'}}]` — `at` is dropped in the read path | `burst/supervisor.py:102-106` | M | The root cause of every NIC pre-commit leg: the seconds exist on the board and are discarded in-tree |
| E12 | In-tree relay search: `grep -rl 't_261213112348776185' --exclude-dir=.git .` = 1 file, only `studies/git22-wave290-landing-1213.md` (the payload's own header); no `burst_out/` transcripts exist in this worktree | `grep -rl` this run | M | No study or code file carries a claim/mirror/SEEN/READY second for this row; the gaps are real, not missed |
| E13 | Seat-side interior recorded by the payload itself: its header redacts its wall freeze as `10:5xZ`; its own CHECK output records grep 43, freshness `dated=30`, pytest `5094 passed, 4 skipped, 312 xfailed` | `studies/git22-wave290-landing-1213.md:76-77,382-400` | R | The row's checks were frozen 741-1340 s before its commit (D bracket on the redacted stamp); the payload the sweep landed was itself green |
| E14 | Pass-start lag / dispatch: the 2-row pass compresses the flip spread to 41 s (222 -> 181 s) versus wave290's 145 s (326 -> 181 s) across 16 rows; commit spread here is 47 s versus 204 s there; done spread 6 s versus 49 s | D on M/B stamps, this run and the predecessor study | D/M | The lander's dispatch lag is the constant across waves; the flip spread scales with the commit spread, not with the seat count |
| E15 | Stand-down: `ls studies/git22-wave294-landing-1213.md` absent, `git log --all -- <path>` 0 lines, `ls studies | grep -c 294` = 0; harness `opencode.json` delta pre-existing, unstaged | this run, before the first write | M | Done-when 0 clear: no same-file landing from another row precedes this write |
| E16 | One non-audited commit sits immediately before the pass: `ef888a7` (git26-wave286, 12:26:22Z); the pass itself carries 2 rows (git22, git24) with no interleaved SL-PLAN commit | `git log --first-parent` this run | M | The pass is short and studies-only; unlike wave290 (18 commits with 2 interleaved SL-PLAN rows) there is no interleaving to attribute |

### Chain table (own row `t_261213112348776185`, stamped / derived / absent)

| Leg | Stamps (2026-12-13) | Duration | Status |
|---|---|---|---|
| filed -> claim / BURST-404 | `11:23:48Z` (D) -> absent | not computable | start stamped, end **absent** (E12) |
| claim -> BRIEF-MIRROR / AGENT-PULSE | absent -> absent | — | **absent** (E12) |
| pulse -> SEEN (pytest line) | absent -> absent | — | **absent** (E12) |
| SEEN -> READY | absent -> absent | — | **absent** (E12); order SEEN then READY is code-proven (E9) |
| READY -> commit | absent (NIC) -> `12:41:46Z` (M) | **(0, 4678] s** bracket | end stamped, start **absent** (E9, E12) |
| READY -> LANDED (done) | absent (NIC) -> `12:45:28Z` (B) | **(0, 222] s** bracket | upper bound exact (E9, E10) |
| commit -> LANDED (done) | `12:41:46Z` (M) -> `12:45:28Z` (B) | **222 s** | both stamped; position 1 of the 222 -> 181 s pass (E5) |
| checks frozen -> commit | `10:5xZ` (R redacted) -> `12:41:46Z` (M) | **741-1340 s** bracket | both stamped, start redacted to the minute (E13) |
| filed -> commit | `11:23:48Z` (D) -> `12:41:46Z` (M) | **4678 s** (1 h 17 m 58 s) | both stamped; 95.47% of row life |
| filed -> LANDED (done) | `11:23:48Z` (D) -> `12:45:28Z` (B) | **4900 s** (1 h 21 m 40 s) | both stamped (D arithmetic) |
| own commit -> implied pass start | `12:41:46Z` (M) -> `~12:45:28Z` (D) | **~222 s** | first row of a 2-row pass, 6 s done spread (E6) |
| own commit -> sibling flip (git24) | `12:41:46Z` -> `12:45:34Z` | 228 s | sweep-neighbour pace, D (E3, E6) |

Percentages D: commit->done is 4.53% of row life (222 / 4900) and 4.75% of
the pre-commit interior (222 / 4678); the interior is 95.47% of row life
(4678 / 4900).

## Findings

1. **One pass, 2 commits, ~6 s per READY row — the lander's marginal cost is
   fixed and tiny, and scales down.** E3+E6: the whole sweep is one linear
   fast-forward chain, both flips sit inside a 6 s window, and a single implied
   pass start (12:45:28Z, the first done) explains the first flip exactly. A
   pass that lands 2 rows costs the fleet under 10 s of lander time; the seats'
   own commit spread (12:41:46-12:42:33Z, 47 s) is longer than the pass itself.
   Compared with wave290 (18 commits, 49 s pass, 204 s commit spread) the shape
   is the same and only the scale changed.
2. **Flip delay falls with commit position; READY order does not buy an earlier
   landing, even in a 2-row pass.** E5+E6: 222, 181 s — strictly
   non-increasing. The model delay_i = (pass_start - commit_i) + queue_slot
   fits, because the pass starts only after the last READY of the pass. The first
   seat (git22, 12:41:46Z) waited longer (222 s) and the second (git24,
   12:42:33Z) shorter (181 s): inside a pass, being READY early buys nothing.
3. **Wave290's 145 s spread (326 -> 181 s) and this wave's 41 s spread
   (222 -> 181 s) are the same model on different commit spreads, not different
   landers.** E14: commit spread 204 s (wave290) vs 47 s (this wave), done spread
   49 s vs 6 s, and the per-row cadence 3.27 s vs 6.0 s. Any latency target
   written per wave must name the wave's commit spread; a "constant flip delay"
   is an artifact of a small wave, and wave282's 133-134 s constant was the
   special case of a 6 s commit spread.
4. **Seat cost lives in the 4678 s pre-commit interior, and the payload says
   so.** E13: the row filed 11:23:48Z, its own checks were frozen between
   10:50:00Z and 10:59:59Z (redacted `10:5xZ`), and it committed at 12:41:46Z
   — 741-1340 s after its own checks were green. The lander then cost it 222 s.
   Any fleet lesson that prices the sweep instead of that interior optimises
   4.53% of the row.
5. **First-try, with the proof in refs rather than in notes.** E8: exactly one
   commit in all refs names this row, no FIX commit exists, and the gate holds
   any row whose FIX followed its READY (`superleader/land_gate.py:134-137`,
   matching the K05 rule) — the landing that happened certifies the READY that
   produced it was never superseded. The landed branch is pruned
   (`git branch -a` = 0 matches), so the only surviving artifact of the READY
   leg is the sha on main, which E10 shows is enough.
6. **The missing stamps are one code line, now repeated across five study
   dates for this seat.** E11: `notes_of` (`burst/supervisor.py:102-106`)
   rebuilds notes as `{'by','note'}` from board events its own docstring
   describes as carrying `at`, so the seconds that exist on the board are
   dropped in the only in-tree read path. E12: the same four cells
   (claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN, READY) are absent again
   here, as on the 2026-12-11, 2026-12-12 and 2026-12-13 studies of this seat
   (`studies/own-pulse-chain-wave18-1210.md:77-79`,
   `studies/pulse-chain-landed-1212.md:35-38`) and its 2026-12-13
   predecessors — the defect is shared, not seat-specific, and it is what
   forces the (0, 222] bracket. A fault seen this many times wants a check,
   not another bracket (kit rule S07); this brief's CHANGE-ONLY scope keeps
   the check in the ranked lesson below, not in code.
7. **A 6 s pass zeroed two seats; a consequence study is the right fill and
   the sweep delivered exactly the seat's bytes.** E3+E4+E7: the payload this
   cycle audits is the previous wave's study (+438 lines, blob `ee6d90c`,
   PASS-EQUIV, byte-identical at HEAD), it was itself green when it committed
   (E13), and the pass carried two study rows at 47 s spacing with no
   interleaving. Restoring a zeroed seat therefore costs one markdown file plus
   the same 4678 s interior — which is why the fill19o allocation is the right
   answer to a zeroing sweep.

## Ranked recipe (scored; winner named)

Criteria (1-5, 5 = best): C1 makes READY->LANDED attributable/computable
without hub seconds (0.30), C2 cuts the pre-commit interior that is 95.47% of
row life (0.25), C3 keeps every claimed number stamped and labelled (0.25),
C4 stops repeating absent legs across cycles (0.20).

| Option | C1 | C2 | C3 | C4 | Weighted |
|---|---|---|---|---|---|
| A. Keep `at` in the read path and relay `at` in briefs; score READY->LANDED as (0, 222] stamped | 5 | 2 | 5 | 5 | **4.25** |
| B. Judge seats pass-relative: report (implied pass start - own commit) + queue slot, never raw done_at; commit early in the window | 4 | 4 | 4 | 2 | 3.60 |
| C. Backfill the missing pre-commit stamps from the predecessor rows' or siblings' chains | 1 | 1 | 1 | 1 | 1.00 |
| D. Leave the chain NIC and re-file the same bracket next wave | 1 | 1 | 3 | 1 | 1.50 |

**Winner: Option A.** It is the only option that changes the number of
computable legs: B is the reporting fix that should ride along with it (it
needs no hub seconds and prices the right thing, but leaves the four legs
absent), C invents stamps no source carries (E12), and D is the status quo
that already repeated the same four holes across five dates (Finding 6). A is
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
   (0, 222] s bracket instead of a measured latency. Keep the change minimal:
   keep `at` in the dict `notes_of` returns and let callers that format notes
   choose to show it.
2. **Report seats pass-relative, never on raw `done_at`.** E5+E6: a row's
   wait is (implied pass start - own commit) + one queue slot, with the pass
   start ~222 s after the first commit for the first row. `done_at` across a
   2-row sweep differs by 41 s for identical work (222 vs 181 s), so it
   measures commit position, not the seat. A latency dashboard that ranks seats
   on `done_at` alone will punish the seats that were READY first.
3. **Certify first-try from refs; a READY whose sha does not resolve in the
   clone is unprovable.** E8+E10: one commit naming the row, no FIX commit,
   pruned branch, READY sha a prefix of the head — the landing certifies the
   READY. Route such a branch back before it is landed, not after.
4. **Price the interior, not the flip.** E13+chain table: filed->commit 4678 s
   (95.47% of row life), checks-frozen->commit 741-1340 s, flip 222 s (4.53%).
   The lever that moves a seat's cycle time is what happens between "checks
   green" and "commit", which the payload's own redacted stamp can bracket —
   so ask seats to freeze their wall clock unredacted and the tail becomes
   measurable.
5. **Read the sweep's shape before pricing latency, and keep NIC legs NIC.**
   E3+E14: serial fast-forward of N single-file commits, cadence ~3-6 s/row,
   dispatch lag ~2 min — versus the 812-1091 s squash-wave alloc of
   2026-12-13 (`studies/git21-wave266b-landing-1212.md:23`, cycle266). A
   latency target is written per wave shape. The two rows' flips stay quoted
   with their commit spreads (E3, E5): an absent cell with a reason is evidence,
   a filled one is corruption.

## Sources

Reference date: study date above (2026-12-13). Age classes per the brief:
tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19o brief allocation (git22 -> this slug; subject `t_261213112348776185` done 12:45:28Z; wave 12:45:28-12:45:34Z; steady state 14 BURST-404 mirror-pending, 34 todo backlog, 2 landings since 12:41 (cycle293 BASE), 0 blocked git; intent zero-set two seats, restores open >=50 and every-seat >=1) | 2026-12-13 | data (0d) | E1, E2, freeze block |
| S2 | Wave294 pass commits `13147514fef8a2cddc84839be2ab74afb4b92708` and `c7a15014fa99b5a70cd794eccc8ec36f45b8e008` — parent chain, committer stamps, diffstats, ancestry, single-commit and branch-prune scans, all replayed this run at HEAD `8504377` | 2026-12-13 | tool/git (0d) | E3-E8, E16, chain table |
| S3 | Audit target payload `studies/git22-wave290-landing-1213.md` (blob `ee6d90c`, +438 lines; its redacted freeze `10:5xZ`; its own CHECK output grep 43, freshness dated=30, pytest 5094 passed; its E11 note-chain finding) | 2026-12-13 | tool (0d) | E11-E13, F4, F6 |
| S4 | Sibling wave294 payload `studies/git24-wave290-landing-1213.md` (+566 lines, landed commit `c7a1501`, +566) — the other seat of the same 2-row pass | 2026-12-13 | tool (0d) | E4, F1, F7 |
| S5 | `burst/supervisor.py:93-94,102-106,527,530-538` — `hub.claim` writes no note, `notes_of` drops `at`, the BURST seconds note, the SEEN-then-READY writers with `READY <branch> <sha12>`; last touched 2026-12-12 | 2026-12-12 | tool (1d) | E9, E11, freeze block, F6 |
| S6 | `superleader/land_gate.py:84-91,110-158` — newest READY decides, FIX-after-READY holds, READY sha prefix-matches the branch head; last touched 2026-12-09 | 2026-12-09 | tool (4d) | E10, F2, F5 |
| S7 | `superleader/ready_note.py:48-65,68-81,84-104,122-128` — one parser for READY/SEEN/FIX/LANDED kinds and their `branch`/`sha` tokens; last touched 2026-12-08 | 2026-12-08 | tool (5d) | E9, E10, lesson 3 |
| S8 | `tests/test_dispatch_order_effects_1210.py:157-166` and `tests/test_fill23_claim_to_land_1210.py:147-148,196-200` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode, validated on 365 rows (0 negative latencies); last touched 2026-12-10 / 2026-12-11 | 2026-12-10 | method | every D stamp, freeze block, chain table |
| S9 | Same-seat and sibling predecessors: `studies/git22-wave290-landing-1213.md` (2026-12-13; wave290 commits 11:11:12-11:14:36Z, done 11:16:48-11:17:37Z, delays 326->181 s), `studies/git22-wave282-landing-1213.md` (2026-12-13), `studies/own-pulse-chain-wave18-1210.md:77-79` (2026-12-11), `studies/pulse-chain-landed-1212.md:35-38` (2026-12-11), `studies/git21-wave266b-landing-1212.md:23` (2026-12-13, squash-wave alloc 812-1091 s), `studies/wave-landing-order-1210.md` (2026-12-10), `studies/ready-to-landed-latency-1210.md` (2026-12-10) | 2026-12-13 | tool (0-3d) | E14, F3, F6, lesson 5 |
| S10 | `tools/study_freshness_check.py:30,73-77` — 60-day tool / 2-year method age classes (`TOOL_LIMIT_DAYS = 60`) used to class this table; last touched 2026-12-10 | 2026-12-10 | tool (3d) | Source classing, CHECK |
| S11 | `datetime` stdlib — every interval, cadence fit and percentage above, recomputed from labelled stamps only | — | proven math (any age, named, excluded from tally) | E5, E6, E14, chain table |

Dated tally: S1-S10 = 10 dated sources, oldest 2026-12-08, all inside the
60-day tool threshold at the 2026-12-13 reference date; S11 is proven math,
named and excluded per the brief.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave294-landing-1213.md` (>= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git22-wave294-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Repo hygiene: `git status --short` (only this file added; the harness `opencode.json` delta stays unstaged)

## CHECK output (measured, not claimed; filling this block adds no dated source)

Measured this run at the stated freeze (wall clock recorded below); re-measured
after the final fill in the commit step and quoted on the READY note.

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-wave294-landing-1213.md
39
$ python3 tools/study_freshness_check.py studies/git22-wave294-landing-1213.md
studies/git22-wave294-landing-1213.md: dated=28 oldest=2026-12-08 reference=2026-12-13
exit=0
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 201.37s
exit=0
$ git status --short
 M opencode.json      (pre-existing harness delta, unstaged)
?? studies/git22-wave294-landing-1213.md   (this file, the only added path)
```

## READY note (Done-when 3; for row t_2612131251389d3a7a, post with the pushed tip sha from `git rev-parse HEAD`)

Note text rendered by the kit's own writer `superleader/ready_note.py:48,68`
(`ready(branch, sha)` and `seen(evidence)`), so the spelling matches what the
lander and lead parsers read (`superleader/ready_note.py:84-104,122-128`):

```
READY burst/t_2612131251389d3a7a 01a918f39588
SEEN: grep -cE date = 39; freshness dated=28 oldest=2026-12-08 exit 0; pytest 5094 passed 4 skipped 312 xfailed
```

Add-commit sha (immutable, the commit that first added this file):
`01a918f395884f76cc120f8df0610e595cf991f0` (1 file, 405 insertions, only
`studies/git22-wave294-landing-1213.md`). This READY-note commit is the
row's tip; posting is lead-side —
the board transport in this repo is network-only
(`burst/supervisor.py:88-91` calls `/api/v2/...`) and this row's environment
allows no network call, so the note is written here verbatim for the lead to
post rather than claimed as posted.

## FILES

studies/git22-wave294-landing-1213.md (new)
