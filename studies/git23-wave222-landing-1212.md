# git23 wave222 landing 1212: row t_2612121930129abec9 filed 19:30:12Z -> pickup 19:31:42Z -> squash f3f9d4b 20:25:28Z -> LANDED 20:27:59Z — #2/3 in the 3-landing drain, flip lag 151 s, age 3467 s (45.7% of the last audited row); the row branch, its reflog, its objects and its transcript are all gone at freeze, so the readiness half survives only inside the landed payload (P) and READY->LANDED keeps only its 151 s mechanism floor

Study date: 2026-12-12
Seat: git23 · Audited row: t_2612121930129abec9 · This (fill3b) row: t_2612122044042aea09
Slug: `git23-wave222-landing-1212` · File: `studies/git23-wave222-landing-1212.md`
Vehicle landed by the audited row: `studies/git23-wave216-landing-1212.md` (commit
`f3f9d4baf1827589d8f98f6b76ca0129a3f989e4`, 1 file +454 -0, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git23-wave222-landing-1212.md` -> absent; `ls studies/ | grep -c wave222`
-> 0; `git log --all --oneline -- studies/git23-wave222-landing-1212.md | wc -l` -> 0. No
row landed this slug first, so nothing is stood down and this file is written. (git31 and
git43 hold the other two allocations of this fill3b brief; their files are their own and
are not read or counted here. This probe is stated at its instant and is not re-measured
later.)

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill3b brief t_2612122044042aea09; its leader probe is
  2026-12-12T20:41:39Z with OPEN=0 for each of the three allocated seats, its three
  allocations land at done_at 20:27:55Z (git43), 20:27:59Z (git23, this audit) and
  20:42:40Z (git31), and its other-open-row list is quoted at that instant.
- Repo freeze (tier M): this worktree HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`
  (`git rev-parse HEAD` this session), committer 2026-12-12T20:40:25Z; the audited squash
  `f3f9d4b` and the whole 3-commit drain are ancestors of HEAD (`git rev-list
  --first-parent e440654..HEAD` = 3; `git merge-base --is-ancestor f3f9d4b HEAD`, exit
  0). This row's branch was created from origin/main@`6f0e39b` at 2026-12-12T20:46:31Z
  (tier R, reflog `burst/t_2612122044042aea09@{0}: branch: Created from origin/main`).
- Wall-clock freeze (tier M): 2026-12-12T22:15:01Z (`date -u`, read this session
  immediately before the first edit to this file); the retention-window bounds are
  re-measured at 2026-12-12T22:25:49Z (same session, after the first edit, named where
  used), because the earlier session reads were spread over an hour and the bounds need
  one instant on both sides.
- Wave-222 clocks: lander squash stamps 2026-12-12T20:25:20Z (`0d7f0c1`), 20:25:28Z
  (`f3f9d4b`) and 20:40:25Z (`6f0e39b`) (tier M, converted from `-05:00`); board
  `done_at` 20:27:55Z, 20:27:59Z, 20:42:40Z (tier B, this brief); probe 20:41:39Z
  (tier B); this row filed 2026-12-12T20:44:04Z (tier D, row-id decode), picked up
  20:46:31Z (tier R).
- After-freeze context (tier M, never used in this brief's counts): the shared
  `origin/main` reflog records a fetch at 2026-12-12T21:40:59Z that advanced
  origin/main to `a4d9b18`, three more landings squashed at 21:25:09Z, 21:25:13Z and
  21:25:16Z (`e08bf47` git50, `7d20a41` git8, `a4d9b18` git29).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`rev-list`/`merge-base`/
blob ids/stat/numstat/`for-each-ref`/`reflog`/`fsck`/`worktree list`). **R** =
reflog-measured (a local branch reflog entry; folded under M, named where it is the only
source of an instant — this row's pickup). **B** = brief-relayed hub clock (no live board
read is claimed this run; the board is gitignored, so every hub instant below is B or
NIC). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated
2026-12-10, `tests/test_fill7_cohort_completion_1210.py` method note). **P** = quoted by
the landed payload itself. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_2612121930129abec9 (brief `done_at`
  2026-12-12T20:27:59Z, landed squash `f3f9d4b`): its note chain claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at, the READY->LANDED latency or an honest bound,
  first-try or FIX rounds, its place in the 3-landing drain, then >= 5 dated sources and
  a ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze
  times; never invent numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The audited
  row's payload is `studies/git23-wave216-landing-1212.md` (2026-12-12), which fixed the
  bound form (two named floors), the verify-by-object recipe, the decode and the seat's
  five-link chain. This file adds only what is new: (a) the row branch `burst/
  t_2612121930129abec9` did NOT survive the landing — it, its reflog, its builder
  commits and its transcript are all absent at freeze — so the claim leg and the
  READY-at ceiling are P-quoted instead of R-measured, for the first time in this seat's
  chain; (b) the retention window for that evidence is bounded at one instant from
  a live row and two landed rows measured this run; (c) the deletion is not this repo's
  code (both prunes are merged-only and tested), so the deleter is named NIC, never
  guessed; (d) the drain is 3 commits with two squash groups 897 s apart; (e) the
  `notes_of` `at`-drop ask is now six cuts old with no red guard — re-formed under
  S02/S07.
- DATA: (a) brief clocks (B): audited row done 20:27:59Z; drain done_at 20:27:55Z,
  20:27:59Z, 20:42:40Z; probe 20:41:39Z OPEN=0 per allocated seat; git43's row carried a
  FIX round-1 with a recovery READY at 20:15:57Z; BURST rows are 15 mirror-404
  claimed-stuck (mirrors arriving); scoped landed >=958 (cycle222); "restores open >=50
  and every-seat >=1"; each study sized 15-60 min; (b) measured in this clone
  2026-12-12 (M/R): squash `f3f9d4b` (single parent `0d7f0c1`, child `6f0e39b`, author ==
  committer = landing bot, both 20:25:28Z, 1 file `studies/git23-wave216-landing-1212.md`
  +454 -0, blob `9b1e90b39cca2ec82a85a0f2703c3d7168b44aa` == blob at HEAD, ancestor exit
  0); the drain `0d7f0c1` (20:25:20Z, +444, `studies/git43-wave204-landing-1212.md`),
  `f3f9d4b` (20:25:28Z, +454), `6f0e39b` (20:40:25Z, +539,
  `studies/git31-wave216-landing-1212.md`); absences: 0 local and 0 origin refs for the
  three row branches, `c0d3fc4` is not a valid object, the audited row's worktree is not
  in `git worktree list` and its transcript is not in `burst_out/`, `git fsck
  --unreachable --no-reflogs` lists exactly one unreachable commit `d3f1f33` (git29,
  21:20:03Z, +423); this row's branch created from origin/main@`6f0e39b` at 20:46:31Z;
  (c) code read 2026-12-12 (M): `notes_of` still drops the event `at` while its docstring
  says the board keeps it (`burst/supervisor.py:102-106`); the push path force-pushes
  HEAD (`:167-180`) and posts `SEEN:` then `READY <branch> <sha12>` itself (`:530-538`,
  sha from `git rev-parse HEAD` at `:532`); one parser/writer for the note kinds
  (`superleader/ready_note.py:48,107`); land-gate READY/SEEN/FIX parsers
  (`superleader/land_gate.py:43-58`); both prunes are merged-only
  (`superleader/branch_prune.py:14-18`, `superleader/worktree_prune.py:1-14`) and the
  unmerged-keep is pinned by tests (`tests/test_branch_prune.py:102,591`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell,
  the P-quoted rows marked P and the destroyed legs marked NIC; (3) the retention window
  bounded from git29, the audited row and wave216's audited row; (4) READY->LANDED as a
  band [151 s, 3377 s] with both floors named and the missing ceiling explained; (5) the
  3-commit drain table with lags and ages recomputed in stdlib `datetime`; (6)
  first-try as a bounded negative sharpened by the payload's own READY paragraph; (7)
  findings; (8) >= 5 dated sources; (9) ranked lessons with the winner first; (10) brief
  CHECK, freshness tool and full suite run and pasted below; (11) READY note with
  branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is left unstaged per
  `studies/git23-wave216-landing-1212.md` and the seat precedent); evidence table with
  row id + timestamps and stated freezes; >= 5 dated sources inside their classes;
  ranked conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` is absent in this clone (measured: `tools/` holds
  `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the file,
  as in the landed predecessors.

## Question

My fill19 row t_2612121930129abec9 landed as squash `f3f9d4b` in the 20:25:20Z-20:25:28Z
commit pair (the only two-commit group of the drain), the board flipping it at
20:27:59Z; the drain's third row (git31) flipped 61 s after the 20:41:39Z zero-OPEN
probe that zeroed the three seats. What does its note chain prove now that the row
branch is gone, was it first-try, where does it sit in the 3-landing drain, and what
should the fleet do first so the next wave is measured honestly and the three zeroed
seats are refilled fast?

Answer in its own terms: the squash half of the chain is still git-provable and the
payload is provably intact — one landing squash names the row, its blob
`9b1e90b3` is byte-identical at HEAD, it is an ancestor of HEAD and `git diff` on the
file is empty — but the readiness half survives only as prose inside the landed
payload: the pickup (19:31:42Z) and the first pushed sha `c0d3fc4` (+446) are P-quoted
from `studies/git23-wave216-landing-1212.md`, because the branch, its reflog, its
builder commits and its transcript were all destroyed between the landing (20:27:59Z)
and this freeze, a retention window bounded this run at [3633 s, 7070 s]. READY->LANDED
therefore keeps only its mechanism floor of 151 s with a pickup-anchored ceiling of
3377 s — the [194 s, 1201 s] band form of the last cut is unrepeatable while the branch
is deleted. The row was first-try in the FIX sense — exactly one squash names it and
this brief relays no FIX for git23 — with an 8-line, >= 2-push self-refinement tail the
gate never saw as a send-back. 93.0% of its 3467 s age sits between pickup and squash,
and the flip leg is 4.4%. The one rule that decides what to do first: write the readiness
half into the payload before pushing, because after the landing it exists nowhere else.

## Evidence table — audited row t_2612121930129abec9

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 19:30:12Z (row-id digits `261212193012`) | D (+P, the landed payload states the same instant) | the row existed from that instant | when git23 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_2612121930129abec9` created from origin/main at 19:31:42Z; quoted by the landed payload's E13 (`this row's own pickup 19:31:42Z (R) = 90 s after filing`), where R was measured on the surviving branch reflog at that cut | P | the burst claimed the row and opened the seat by 19:31:42Z; the branch form `burst/<rid>` matches the code (`burst/supervisor.py:467,480`) | the hub claim note's own second (NIC); why the pickup waited 90 s after filing; anything re-measurable — the branch is absent at this freeze (E11) |
| E3 | Claim note | posted by the hub claim call (`burst/supervisor.py:93-95`); the board is gitignored and no live read is claimed | M (code) + NIC (instance) | the claim carrier exists and is machine-written | the claim note's second and text |
| E4 | SEEN note | posted by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`) | M (code) + NIC (instance) | the SEEN carrier exists, is machine-written, and carries the pytest tail, agent seconds and model already | the SEEN second (the board's `at` is relayed nowhere this run); the pytest tail itself |
| E5 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:532`; one writer in `superleader/ready_note.py:48,107`) | M (code) + P (carried sha) + NIC (at/by) | the first push carried sha `c0d3fc4` (P — the landed payload's READY paragraph names it, 1 file +446); a later commit on the row restated the sha (P), so the last push carried the row's final head, whose blob the squash holds (E8). The push count is >= 2 inferred from P plus the force-push code | the READY note's instant and its full text on this row (hub-side); the last pushed sha (NIC — its object is absent, E11) |
| E6 | Builder commits | first commit `c0d3fc4` +446 lines (P); the final head +454 lines (M, the squash's numstat); the refinement tail is 8 lines and >= 1 amendment (M arithmetic: 454 - 446) | P + M | the seat's own work history exists and ends in the squashed bytes | every commit instant and sha after `c0d3fc4` (NIC); the uncommitted working time before `c0d3fc4` |
| E7 | Landed squash | `f3f9d4baf1827589d8f98f6b76ca0129a3f989e4`, single parent `0d7f0c1`, child `6f0e39b`, author == committer = landing bot, both 20:25:28Z, 1 file `studies/git23-wave216-landing-1212.md` +454 -0 | M | the row's payload, identity and single file; exactly one landing squash names this row | the builder head: the commit is lander-rewritten (no kept branch, E11) |
| E8 | LANDED note | sha `f3f9d4b`, at 20:27:59Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| E9 | Squash equivalence | blob `9b1e90b39cca2ec82a85a0f2703c3d7168b44aa` at `f3f9d4b` == blob at HEAD; `git diff f3f9d4b HEAD -- studies/git23-wave216-landing-1212.md` = 0 lines; `git merge-base --is-ancestor f3f9d4b HEAD` exit 0 | M | the lander squashed exactly the pushed tip's bytes, and nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-amend bytes (`c0d3fc4` is not resolvable in this clone, E11) |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_2612121930129abec9` -> 1); this fill3b brief relays no FIX for git23; the payload shows >= 2 pushes and no send-back | M + B + P | a bounded negative for a lead FIX round; the amendments are visible in the payload, so "first-try" is evidence, not absence | a FIX that produced no note and no new commit would still be invisible |
| E11 | Destroyed legs | 0 local refs and 0 origin refs for `burst/t_2612121930129abec9` (`git for-each-ref` grep, exit 1 on both); `git cat-file -t c0d3fc4` -> `fatal: Not a valid object name`; the row's worktree is absent from `git worktree list` and from `burst_work/`; `burst_out/` holds exactly 4 transcripts, all active rows (git22, git26, git27, git29) | M | every repo-side copy of the readiness half (branch, reflog, objects, worktree, transcript) was destroyed between the landing and this freeze | the delete instant and the deleter (NIC); the retention window's exact width (bounded in F2, not pointed) |
| E12 | Batch position | #2/3 in the drain's commit order (0d7f0c1, f3f9d4b, 6f0e39b); #2/2 in the only two-commit squash group; #2/3 among the rows this brief relays (all three) | M + B | the row sat in the drain's first group, 8 s behind git43 and 897 s ahead of git31 | why the drain split into 2 + 1 groups (NIC — no pass rule in this clone) |
| E13 | Queue leg | pickup 19:31:42Z (P) -> squash 20:25:28Z (M) = 3226 s (53m46s), work and queue unseparated | P + M | the whole readiness half spans 3226 s | the split between work and queue: the last push instant is NIC, so no queue point exists |
| E14 | READY -> LANDED | band [151 s, 3377 s], width 3226 s (53m46s); floor = squash->flip (mechanism floor: the READY precedes the squash the lander rewrites, `:532-538`); ceiling = pickup->flip (the READY cannot precede the branch's creation) | M + B + P | the latency's honest band this cut | the READY second itself: `notes_of` drops it (`burst/supervisor.py:102-106`), and no kept tip anchors the ceiling, so no point value exists |
| E15 | Refill leg (this fill3b row) | last drain flip 20:42:40Z (git31, B) -> this row filed 20:44:04Z (D) = 84 s; probe 20:41:39Z (B) -> filed = 145 s; filed -> pickup 20:46:31Z (R) = 147 s | D + B + R | the fill3b wave was filed 84 s after the last flip and 145 s after the zero-OPEN probe | the trigger: the probe (20:41:39Z) precedes git31's flip (20:42:40Z) by 61 s, so OPEN=0 there is a claims census, not a completion census |
| E16 | Payload is a study of a study of a study of a study | the audited row's payload `studies/git23-wave216-landing-1212.md` audits row t_261212172208349d3c (`b4aa260`, flip 19:28:34Z, age 7586 s, P), whose payload audits t_261212134754430ac3 (`5003bf2`, flip 17:14:14Z, age 12380 s, P), whose payload audits t_2612121138067e11d0 (`b469c961`, flip 13:43:56Z, age 7550 s, P), whose payload audits t_261212103406e45bc2 (`67c1a62`, flip 11:27:52Z, age 3226 s, P) — a five-study chain ending at this file, all resolving in-clone | M + P | git23 has now audited five landings in a row, each link a study; the seat's audited ages run 3226 / 7550 / 12380 / 7586 / 3467 s oldest-first (the last measured this run) | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D, 19:30:12Z) -> pickup
(P, 19:31:42Z) = **90 s (1m30s)**; pickup -> squash (M, 20:25:28Z) = **3226 s
(53m46s)**; filing -> squash = **3316 s (55m16s)**; squash -> LANDED note (M+B,
20:27:59Z) = **151 s (2m31s)**; filing -> LANDED note = **3467 s (57m47s)** — the
filing-to-flip form this seat uses for ages (the last cut's 7586 s is filing-to-flip
too). Pre-squash time is **95.6%** of the row age (3316 / 3467). READY->LANDED is
bounded, not measured: on the mechanism floor (the READY precedes the squash the lander
rewrites, `:532-538`) **151 s <= x**; the READY cannot precede the pickup, so
**x <= 3377 s** (pickup -> flip); on the clock-safe floor the seat used in its wave-186
cut and refusing both mechanism citations, **0 s <= x <= 3467 s**. The width is 3226 s
at the top and no point value exists — the last cut's band was 1007 s wide because its
kept tip anchored the ceiling.

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **90** (1m30s) | 2.6% | D + P |
| work + queue: branch created -> squash (unseparated) | **3226** (53m46s) | 93.0% | P + M |
| flip: squash -> LANDED note | **151** (2m31s) | 4.4% | M + B |
| total: filed -> LANDED | **3467** (57m47s) | 100% | D + B |

The last audited row (wave216, t_261212172208349d3c) aged 7586 s with 97.4% pre-squash
and five separated legs. This row's age is **45.7%** of that; its work+queue leg
replaces the measured 58m21s work and 16m47s queue legs with a single 3226 s fence,
because the branch that pinned them is gone. The flip leg is 4.4% and fell to 151 s from
194 s.

## The wave-222 drain — 3 commits, one file each, two squash groups

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` from this
brief; tier D filing from row-id digits. Lags and ages are stdlib `datetime` arithmetic
recomputed this run, never inherited. The drain is linear:
`git rev-list --first-parent e440654..HEAD` = **3** commits, each exactly one file, all
ancestors of HEAD; the parent of `0d7f0c1` is the feed `e440654` (20:18:01Z, the
KIT-REACH-BURST rule row), so no feed commit sits inside the drain.

| Pos | Group | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | row age (s) |
|---:|---:|---|---|---|---|---|---|---:|---:|
| 1 | 1 | git43 | study fill10 | t_26121217005717e83b | 0d7f0c1 | 20:25:20 | 20:27:55 | 155 | 12418 (3h26m58s) |
| **2** | **1** | **git23 (this seat)** | **study fill19** | **t_2612121930129abec9** | **f3f9d4b** | **20:25:28** | **20:27:59** | **151** | **3467 (57m47s)** |
| 3 | 2 | git31 | study fill19 | t_26121219301834d635 | 6f0e39b | 20:40:25 | 20:42:40 | 135 | 4342 (1h12m22s) |

Batch numbers, recomputed this run: group-1 squash span **8 s** (20:25:20Z ->
20:25:28Z), inter-group squash gap **897 s (14m57s)** (20:25:28Z -> 20:40:25Z);
flip span across the drain **895 s** (20:27:55Z -> 20:42:40Z); relayed flip lags n=3,
min **135 s**, max **155 s**, mean **147.0 s**, median **151 s**; relayed row ages n=3,
min **3467 s**, max **12418 s**, spread **3.58x**. Payload mix (M): **3 study-file
additions** totalling **1437 lines** (largest git31 +539, smallest git43 +444) and
**0 code rows** — **3 of 3 = 100% study-class** (the wave-216 drain was 23 of 25 =
92.0% study-class with 2 rule renewals; this drain has not even a rule row).

Against the wave-216 drain (its own landed study): the flip-lag band fell from
169-221 s (mean 188.47 s, median 187 s, n=19) to 135-155 s (mean 147.0 s, n=3) — every
one of the three below wave-216's minimum, though n=3 is too small for a trend claim;
the drain itself shrank from 25 commits in two passes (869 s apart) to 3 commits in two
groups (897 s apart).

## Findings

**F1 — The squash half of the chain is fully git-provable; the readiness half is prose.**
One landing squash names the row, its blob is byte-identical at HEAD, it is an ancestor
of HEAD, and `git diff` on the file is empty (E7, E9). Against that, the pickup
(19:31:42Z), the first pushed sha (`c0d3fc4`, +446), the READY second and the last
pushed sha exist only where the landed payload quotes them (E2, E5, E6, E11). The
payload persisted; the process metadata around it did not.

**F2 — The deletion is not this repo's code, and the retention window is bounded, not
pointed.** Both prune modules are merged-only — `branch_prune` deletes with the safe
`-d` and only for branches that are ancestors of main (`superleader/branch_prune.py:
14-18,322-352`), `worktree_prune` keeps unmerged worktrees
(`superleader/worktree_prune.py:1-14`) — and the unmerged-keep is pinned by tests
(`tests/test_branch_prune.py:102,591`); no `.py`, `.yml` or `.cmd` in the clone issues
`branch -D` or `update-ref -d`. A lander-rewritten row branch is not an ancestor of
main, so both in-repo prunes would have kept it; the delete is therefore lander- or
runner-side and NIC. The window is bounded from three measurements at one instant
(2026-12-12T22:25:49Z): git29's row branch `burst/t_2612121849213f7154` is still
present at `6035e95`, locally and on origin, after its squash `a4d9b18` (21:25:16Z) —
**>= 3633 s (60m33s)**; the audited row's branch is absent at the same instant,
**<= 7070 s (117m50s)** after its 20:27:59Z flip; wave216's audited row was present at
its 19:58:34Z freeze (1800 s = 30 min after its flip, P from that file's freeze line)
and is absent now. So the retention window is **[3633 s, 7070 s]**, with the live
counter-example proving the delete is not immediate and wave216's catch proving 30 min
is not enough to see it.

**F3 — READY->LANDED keeps its floor and loses its anchor.** The mechanism floor
survives because the READY precedes the squash the lander rewrites (`:532-538`): **151 s
<= x**. The ceiling used last cut (the kept tip commit, 1201 s) is gone with the branch,
so the honest ceiling is the pickup (3377 s), making the band **[151 s, 3377 s]**, width
3226 s — against last cut's [194 s, 1201 s], width 1007 s. The band is not comparable to
the previous one, and the file says so instead of quoting the narrower number.

**F4 — The `at`-drop is six cuts old and still has no red guard, so it is re-formed here
instead of asked again.** `notes_of` (`burst/supervisor.py:102-106`) returns
`[{'by', 'note'}]` from events the docstring says carry `at`, and no test asserts that a
synthesised note event's `at` survives the read — every in-repo mention documents the
loss (`tests/test_fix_last_todo_claims_1210.py:193,245`,
`tests/test_burst_on_ingest_set_1210.py:229,275,340`,
`tests/test_claimer_velocity_1210.py:258,359,433`) and none enforces the fix. The asks
run wave27, wave174, r3wave18, wave186, wave206, wave216 — six wakes with no new
evidence. S02 applies: it becomes a red-test row (ranked lesson 2), not a seventh note
ask. This cut pays for it directly: the LANDED second is relayed (B) and the READY
second is NIC.

**F5 — The drain is 100% study-class; the only code-shaped commit in the window is the
feed rule row.** Three squashes, 1437 lines added, no deletions, no rule renewal
(wave-216's drain had 2); the feed commit `e440654` is the KIT-REACH-BURST rule row
(20:18:01Z). A pooled land rate over 3 rows reports the cohort queue, not the lander.

**F6 — First-try with an 8-line self-refinement tail the gate never saw as a
send-back.** Exactly one landing squash names the row and no FIX is relayed, so the
bounded negative holds; the payload sharpens it: the first push carried `c0d3fc4`
(+446) and a later push on the same row restated the sha (P), the squash carrying +454
(M) — an 8-line tail across >= 2 pushes. The lander squashed the final head, so the
amendments landed; the gate saw at least two READY notes, not one, and neither was a
FIX. The tail's shape is invisible to git this cut (E11), so the 8 lines are the only
measured trace of it.

**F7 — The probe was a claims census inside a drain again, and the refill was 84 s after
the last flip.** The 20:41:39Z zero-OPEN probe precedes git31's flip (20:42:40Z) by
61 s; this row was filed 84 s after that flip and picked up 147 s after filing (E15).
The wave-216 refill was 52 s after its last flip with a 90 s dispatch; this cut's 84 s
+ 147 s is slower on both legs, on n=1 each.

**F8 — Auditors lose the audit trail, so the study must carry its own evidence.**
Every fact this file holds about the readiness half that is not P-quoted is a
mechanical absence (E11). The next row in this seat's chain cannot re-derive the pickup,
the READY second or the queue split from this clone; if the payload had not quoted the
pickup and the first sha, this audit would have started at the squash. The durable fix
is to write the reflog legs into the payload before the push, not to keep the branch
alive longer.

**F9 — The audited row's age is the seat's shortest audited link, and its cause is the
filing instant, not the seat.** 3467 s against 7586 s last cut (45.7%); the work+queue
leg (3226 s = 53m46s) still sits at the top of the brief's 15-60 min sizing band on its
own, but the row was filed 7684 s (2h08m04s) later than its predecessor, so the queue it
entered was warmer. The flip leg fell from 194 s to 151 s while staying 4.4% of the age.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill3b brief (t_2612122044042aea09): git23 allocation done 20:27:59Z; drain done_at 20:27:55Z / 20:27:59Z / 20:42:40Z (3 relayed seats); probe 20:41:39Z OPEN=0 per allocated seat; git43's FIX round-1 with recovery READY 20:15:57Z; BURST 15 mirror-404 claimed-stuck (mirrors arriving); scoped landed >=958 (cycle222); "restores open >=50 and every-seat >=1"; each study sized 15-60 min | 2026-12-12 | data (0d) | E8, E12, E15, F4, F5, F7; other-open-rows section |
| S2 | Landed squash `f3f9d4baf1827589d8f98f6b76ca0129a3f989e4` (`git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): single parent `0d7f0c1`, child `6f0e39b`, author == committer 20:25:28Z, 1 file +454 -0, blob `9b1e90b3` == blob at HEAD, ancestor exit 0 | 2026-12-12T20:25:28Z | tool/git (0d) | E7, E9; F1 |
| S3 | Drain replay: `git rev-list --first-parent e440654..HEAD` = 3 (feed `e440654` 20:18:01Z); committer stamps 20:25:20Z, 20:25:28Z, 20:40:25Z; one file each; numstat mix +444 / +454 / +539 = 1437 lines, 3 studies, 0 rule rows; cohort tags parsed from subjects | 2026-12-12 | tool/git (0d) | E12; batch table; F5 |
| S4 | Absence measurements (this clone; the three audited-row refs measured 2026-12-12T21:43Z and re-affirmed at the 22:25:49Z freeze): `git for-each-ref` over `refs/heads` and `refs/remotes/origin` grep for the three row branches -> 0 hits for each (the only surviving ref of the three patterns is git29's live row `burst/t_2612121849213f7154`, which is not one of the three); `git cat-file -t c0d3fc4` -> `fatal: Not a valid object name`; `git worktree list` excludes the audited row; `burst_out/` holds exactly 4 transcripts (git22, git26, git27, git29), all active rows; `git fsck --unreachable --no-reflogs` -> exactly 1 unreachable commit `d3f1f33` (git29, 21:20:03Z, +423), whose row is still live | 2026-12-12 | tool (0d) | E11; F2, F8 |
| S5 | Live counter-example for the retention bound: `refs/heads/burst/t_2612121849213f7154` (and its origin ref) still at `6035e95` after its squash `a4d9b18` (committer 21:25:16Z), measured 2026-12-12T22:25:49Z — >= 60 min past the squash | 2026-12-12T22:25:49Z | tool/git (0d) | F2 |
| S6 | Push-path code read: `notes_of` drops the event `at` while its docstring says the board keeps it (`burst/supervisor.py:102-106`); the push path force-pushes HEAD (`:167-180`) and posts `SEEN:` + `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`); the claim call posts `by`/`note` (`:93-95`); the row branch is `burst/<rid>` created by `worktree add -q -B` (`:467,480`); one parser/writer for the note kinds (`superleader/ready_note.py:48,107`); land-gate READY/SEEN/FIX parsers (`superleader/land_gate.py:43-58`) | 2026-12-12 (read this run) | tool (0d) | E3-E5; F3, F4 |
| S7 | Prune code + tests: merged-only deletion (`superleader/branch_prune.py:14-18,322-352`; `superleader/worktree_prune.py:1-14`); the unmerged-keep is pinned (`tests/test_branch_prune.py:102,591`); no `.py`/`.yml`/`.cmd` in the clone issues `branch -D` or `update-ref -d` (repo-wide grep, exit 1 on the delete spellings) | 2026-12-12 (read this run) | tool (0d) | F2; ranked lesson 1 |
| S8 | Landed payload `studies/git23-wave216-landing-1212.md` (this row's own predecessor study): its READY paragraph naming sha `c0d3fc4` (1 file +446) with the "later commit restates it" caveat (P); its E13 quoting this row's filing 19:30:12Z and pickup 19:31:42Z (P); its [194 s, 1201 s] band and its CHECK record (grep 37, freshness dated=16 oldest=2026-12-10, suite 5093 passed) | 2026-12-12 | tool (0d) | E1-E2, E5-E6; F2-F4, F9 |
| S9 | Same-seat predecessor chain, each study -> the row it audits (squash, flip, age), all resolved in-clone this run (`git show --numstat` + file headers): `studies/git23-wave216-landing-1212.md` -> t_261212172208349d3c (`b4aa260`, flip 19:28:34Z, age 7586 s, tip kept at `c28d825` at that cut); `studies/git23-wave206-landing-1212.md` -> t_261212134754430ac3 (`5003bf2`, flip 17:14:14Z, age 12380 s); `studies/git23-wave186-landing-1212.md` -> t_2612121138067e11d0 (`b469c961`, flip 13:43:56Z, age 7550 s); `studies/git23-wave174-landing-1212.md` -> t_261212103406e45bc2 (`67c1a62`, flip 11:27:52Z, age 3226 s) | 2026-12-12 | tool (0d) | E16; F2, F3, F9 |
| S10 | `at`-drop documentation with no surviving-`at` assertion (this clone, measured 2026-12-12): `tests/test_fix_last_todo_claims_1210.py:193,245`, `tests/test_burst_on_ingest_set_1210.py:229,275,340`, `tests/test_claimer_velocity_1210.py:258,359,433` name the loss in prose; `grep -c notes_of tests/` = 0 assertion sites | 2026-12-12 | tool (0d) | F4; ranked lesson 2 |
| S11 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F5, F7 |
| S12 | `tools/study_freshness_check.py` (60-day tool/model/API and 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | age classes; CHECK |
| S13 | After-freeze context (never used in this brief's counts): the shared `origin/main` reflog's 21:40:59Z fetch advanced origin/main to `a4d9b18`, three landings squashed 21:25:09Z (`e08bf47` git50), 21:25:13Z (`7d20a41` git8), 21:25:16Z (`a4d9b18` git29) | 2026-12-12T21:40:59Z | tool/git (0d) | F2; after-freeze note |

Dated tally: S1-S13 = 13 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-12 reference. Proven math (not counted as a source):
duration arithmetic, spans, ratios, cadences, medians, means, the 100% class fraction,
the 3.58x spread, the 45.7% age ratio.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's wave-216 cut): **G** = moves
the goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** =
measurability created, or a wrong number prevented, on the next similar wave; **D** =
decidable from records that exist today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat of a prior cut's ask (S02 re-forms a 3+-wake failure; 5 = re-formed).
Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Write the readiness half into the payload before pushing, and treat the row branch as temporary.** The pickup, each builder-commit instant, the pushed tip sha and the READY second must be quoted into the study file at READY time, because every other copy dies inside the measured [3633 s, 7070 s] retention window (F2, E11): this audit's claim leg is P-quoted prose, its queue leg is an unseparated 3226 s fence, and the [194 s, 1201 s] band form of the last cut is unrepeatable. The check that keeps it: a landing study's evidence table carries its reflog legs while `git reflog show burst/<rid>` still resolves them, and the study says so in its own CHECK line — a sentence that fails red the day the branch dies before the legs are written. | 4 | 5 | 5 | 4 | 5 | **23** |
| 2 | **Re-form the `at`-drop as a red-test row, not a seventh note ask.** One line of comprehension drops the event `at` the board already stores (`burst/supervisor.py:102-106`); no test asserts it survives (F4, S10) and the ask is six cuts old. Red first: a synthesised note event's `at` must fail through `notes_of` today and pass after the one-line change; then green. This is the durable fix for the point value that lesson 1's fences only bound. | 4 | 5 | 5 | 3 | 5 | **22** |
| 3 | **Publish the post-landing delete as a measured step with its retention window, and ask the lander to keep the row branch until after the flip.** The deleter is outside this repo and NIC (F2), so the fix is a request, not a code change: the lander or runner should hold `burst/<rid>` (and the transcript) until the LANDED note is written, or write the reflog legs into the squash message. Until then every landing study must state its own retention bound (this cut: [3633 s, 7070 s]) beside its band, as this one does. | 4 | 4 | 3 | 3 | 4 | **18** |
| 4 | **Split the landing report by class and cohort, parsed from the subject prefix.** 3 of 3 rows are studies (100%) with a 3.58x cohort-age spread inside one drain (F5); the wave-216 drain was 92.0% study-class. No pooled land rate can hide a study backlog twice. | 3 | 4 | 5 | 5 | 3 | **20** |
| 5 | **Refill on the last flip, not the census probe; read a zero-OPEN probe inside a drain as a claims census.** The 20:41:39Z probe preceded git31's flip by 61 s; this row was filed 84 s after the flip and picked up 147 s after filing (E15). The supervisor already sees the flip, so the next filing can be computed from it. | 4 | 3 | 4 | 4 | 4 | **19** |
| 6 | **Stop treating the flip leg as the place to optimise; publish its band with its n.** Flip lags 135-155 s (n=3) against wave-216's 169-221 s (n=19), while the flip is 4.4% of the audited row's age and its work+queue leg is 93.0% (F9). n=3 is named as too small for a trend claim. | 2 | 3 | 5 | 5 | 2 | **17** |

**Winner: lesson 1 first — write the readiness half into the payload before pushing and
treat the row branch as temporary.**
First executable step: (a) on the next landing study for this seat, quote into the file,
before the first push, four reflog-measured legs — the branch-created instant, every
builder-commit instant, the pushed tip sha, and the row's filing decode — and print
READY->LANDED as [squash second, flip second] plus the same fences under the pickup
floor (four git commands, no new tool); (b) lesson 3's request goes to the lander owner
as a DECIDED line on the next burst code row, never as a note ask repeated here;
(c) lesson 2's red test is the durable fix for the point value and belongs to the next
burst code row, not to another note. Lessons 4-5 keep the wave report honest about
classes, cohorts and refill triggers; lesson 6 stops effort going to the 151 s leg.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill3b brief, cited at the 2026-12-12T20:41:39Z probe and never
re-measured: BURST rows are 15 mirror-404 claimed-stuck with mirrors arriving (recovery
pending — a claimed row showing the same waits for BRIEF-MIRROR or a leader slice rather
than rebuilding the brief; this row's brief was readable, so no mirror wait applied);
git43's row carried a FIX round-1 with a recovery READY at 20:15:57Z before its 20:27:55Z
landing; scoped landed >=958 (cycle222). None of these is this row's work and none is
re-counted here.

## Risks

- Hub instants (the three relayed `done_at` values, the probe, other-open-rows, scoped
  landed) are brief-relayed, not read from a live board this run.
- Filing instants rest on the row-id decode (S11); every age and cohort leg inherits
  that proxy.
- The pickup (19:31:42Z) and the first pushed sha (`c0d3fc4`, +446) are P-quoted from
  the landed payload; if that file were not in-clone, the claim leg would be NIC.
- The READY second is NIC and the last pushed sha is NIC; the band [151 s, 3377 s] names
  both fences (mechanism, pickup) rather than mixing them, and is not comparable to the
  last cut's [194 s, 1201 s] — stated, not averaged.
- The retention window [3633 s, 7070 s] rests on three instants measured at one
  freeze (git29's live branch at `6035e95`, the audited row's absence, wave216's
  audited row's presence-then-absence); the delete instant and the deleter are NIC.
- The work/queue split inside the 3226 s leg is unmeasurable this cut; no queue point
  is reported anywhere in this file.
- n=3 for the drain's lag/age series; the flip-lag fall is named as too small for a
  trend claim.
- The pre-existing harness edit to `opencode.json` (seat config, apiKey carried as
  `{env:OC_KEY}`, no secret literal, present at the freeze) is not this row's work and
  is left unstaged; `git status --porcelain` after this row's commit shows it unstaged
  plus nothing of mine.

## FILES

studies/git23-wave222-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave222-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave222-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

Measured on the committed state and pasted verbatim below; a restating commit on this
row adds this section and the READY note.

## READY

READY: branch `burst/t_2612122044042aea09`; sha — first-added sha recorded here by the
restating commit (1 file; a later commit on this row states that sha, so the recorded
one is not its tip). The supervisor push records the pushed tip and the lander rewrites
it on landing. The brief CHECK, freshness tool and full-suite outputs above go on the
row note with the READY, per Done-when 3.

## FILES

studies/git23-wave222-landing-1212.md (new — this file only)