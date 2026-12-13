# git43 wave256 landing 1212: row t_261213025245938eb0 — fill22b relay VALID (filed 02:52:45Z < READY 03:14:57Z < squash 03:46:27Z, builder tip 03:11:39Z < READY) so READY->LANDED is a POINT 2081 s (queue 1890 + flip 191) -> landed squash aaabd3f 2026-12-13T03:46:27Z -> LANDED/done 2026-12-13T03:49:38Z (flip 191 s): first-try in the FIX sense (3 builder commits, all pre-READY, objects survive via origin ref), batch of 22 allocated squashes in 306 s / 22 done_at in 77 s, this seat squash position 14 of 22

Study date: 2026-12-13
Slug: `git43-wave256-landing-1212` · Seat: git43 · This (fill22b) row: t_261213035726d1f810
Audited row: t_261213025245938eb0 (SL-GOAL fill15 — the row id decodes to its
2026-12-13T02:52:45Z filing; its vehicle was `studies/git43-wave252-landing-1212.md`)
Vehicle landed by the audited row: `studies/git43-wave252-landing-1212.md` (landed squash
`aaabd3f4be727804ff10c857057f34899cf5f2bf`, 1 file, blob `505e18617654d0d626b32f1b750b457640b77db0`
== blob at HEAD, lander-rewritten)

FILES: `studies/git43-wave256-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git43-wave256-landing-1212.md` -> absent at the 2026-12-13T04:04:58Z freeze;
`studies/*wave256*` -> no matches; no row landed this slug first, so nothing is stood down
and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill22b brief t_261213035726d1f810 — its leader probes
  are 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z with OPEN=0 identical zero-set; its
  allocation for this seat is the audited row done at 2026-12-13T03:49:38Z, relayed as
  "SEEN+READY 03:14:57Z [fill15]" — shown in E4/E5 to be VALID against the filing decode,
  the builder-tip commits and the squash (the wave252 stale relay is not repeated); the
  same allocation list carries SEEN+READY relays for twenty other seats
  (2026-12-13T03:12:59Z-03:22:49Z) and done_at instants for all twenty-two seats
  (2026-12-13T03:48:52Z-03:50:09Z); scoped landed >= 1192 (cycle256).
- Repo freeze (tier M): this worktree HEAD is `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`
  (`git log -1`, the git17-wave255 squash, 2026-12-13T03:59:20Z); the audited squash
  `aaabd3f` is an ancestor of HEAD (`git merge-base --is-ancestor aaabd3f HEAD`, exit 0).
- Wall-clock freeze (tier M, `date -u`): the absence/retention measurements below are read
  at 2026-12-13T04:04:58Z; no bound is smoothed past that named instant.
- Wave256 clocks: audited filing 2026-12-13T02:52:45Z (tier D, row-id decode
  `261213025245`); audited pickup 2026-12-13T03:02:05Z (tier R/P, quoted by the audited
  payload at `studies/git43-wave252-landing-1212.md:41-43`); audited READY
  2026-12-13T03:14:57Z (tier B, validated in E5); landed squash 2026-12-13T03:46:27Z
  (tier M, committer `2026-12-12T22:46:27-05:00` converted); LANDED/done
  2026-12-13T03:49:38Z (tier B); probes 2026-12-13T03:51:09Z + 03:54:02Z (tier B);
  this row filed 2026-12-13T03:57:26Z (tier D, row-id decode `261213035726`) and picked
  up 2026-12-13T04:02:46Z (tier R, this worktree's reflog unix 1797134566,
  `reset: moving to HEAD` at HEAD `1d13db1`).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`for-each-ref`/`cat-file`/
`fsck`/`merge-base`/`date -u`). **R** = reflog-measured (a local worktree reflog entry;
folded under M, named where it is the only source of an instant). **B** = brief-relayed hub
clock (no live board read is claimed this run; the board is gitignored, so every hub instant
below is B or NIC). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method
validated 2026-12-10). **P** = quoted by a landed payload in this clone. **NIC** = not in
clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit this seat's just-landed row t_261213025245938eb0 (brief: done 03:49:38Z,
  relayed SEEN+READY 03:14:57Z [fill15]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  the READY->LANDED latency, first-try or FIX rounds, then >= 5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit chain (wave233 -> wave239 -> wave249 -> wave252 ->
  this cut) instead of rebuilding the method. The audited row's payload is
  `studies/git43-wave252-landing-1212.md`, whose winner lesson 1 was "validate every
  relayed READY (filed < READY < squash, sha not the predecessor's) before quoting it" and
  whose git43 relay FAILED that test (stale predecessor copy, latency a band). This cut
  tests that lesson on the next row: the fill22b relay PASSES on its face (02:52:45Z filed
  < 03:14:57Z READY < 03:46:27Z squash), and a second, stronger leg this cut adds —
  the surviving builder commits `d47788f` 03:07:52Z, `fe3aaa8` 03:08:00Z, `d1f4deb`
  03:11:39Z (M, via `refs/remotes/origin/burst/t_261213025245938eb0`) all precede the
  relayed READY second by 198 s at the tip. So READY->LANDED is quotable as a POINT
  (2081 s) this cut, where wave252 had to quote a band. Retention also changes shape:
  the local branch head is gone but the origin-tracking ref still points at the builder
  tip at the freeze (>= 920 s after done), unlike wave252's fully destroyed legs.
- DATA: (a) brief clocks (B): audited row done 2026-12-13T03:49:38Z, relayed SEEN+READY
  03:14:57Z; twenty-two seats zeroed by done_at 03:48:52Z-03:50:09Z (allocation list;
  Intent span 03:48:50Z-03:50:09Z); probes 03:51:09Z + 03:54:02Z OPEN=0 identical;
  scoped landed >= 1192 (cycle256); "restores open >= 50 and every-seat >= 1";
  READY remainder 7 claimed READY (git1/git2x3/git3/git5/git8) + fill23 mirror-only
  claimed awaiting seat runs; BURST rows claimed/todo on 404-mirror (fill23/fill2);
  (b) measured in this clone 2026-12-13 (M/R): squash `aaabd3f` (single parent `3c6f9f4`,
  committer 2026-12-12T22:46:27-05:00 = 03:46:27Z, 1 file, blob `505e1861` == blob at HEAD,
  ancestor exit 0); exactly 4 `--all` commits name the row (the squash + 3 builder commits
  `d47788f`/`fe3aaa8`/`d1f4deb`, 03:07:52Z/03:08:00Z/03:11:39Z); `refs/remotes/origin/burst/
  t_261213025245938eb0` -> `d1f4deb`, local `refs/heads/` for the row -> none;
  `git cat-file -t 5800042604e5` and `-t ad308ecca962` -> `fatal: Not a valid object name`
  (predecessor shas, rechecked); this row's branch created at HEAD `1d13db1` (reflog
  04:02:46Z); (c) code read 2026-12-13 (M): the hub claim call posts by/note
  (`burst/supervisor.py:90-98`); `notes_of` drops the event `at` (`:102-106`); the push
  path force-pushes HEAD (`:167-180`) and on green posts
  `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then
  `READY <branch> <sha12>` with the sha from `git rev-parse HEAD` (`:530-538`, sha at
  `:532`, seen at `:537`, ready at `:538`); the row branch is `burst/<rid>` (`:465-480`)
  and a 404 brief returns before any worktree is opened (`:469-476`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell,
  the relay validated against filing decode, builder-tip commits and squash;
  (3) READY->LANDED as a point split at the squash (queue + flip), never pooled with the
  wave252 band; (4) the 22-seat batch table with lags recomputed in stdlib `datetime`;
  (5) first-try as a bounded negative sharpened by the surviving builder objects;
  (6) findings; (7) >= 5 dated sources; (8) ranked lessons with the winner first;
  (9) brief CHECK, freshness tool and full suite run and pasted below;
  (10) READY note with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at the freeze, is left unstaged per the seat precedent);
  evidence table with row id + timestamps and stated freezes; >= 5 dated sources inside
  their classes; ranked conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` is absent in this clone (measured 2026-12-13: `tools/` holds
  `study_freshness_check.py`), so FIRST-GO is discharged by this note in the file, as in
  the landed predecessors.

DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2 admits only this one
studies file in the committed diff, so the gates live in this file's STUDY/CHECK sections and
are re-run before the READY note; a gates file that must be deleted to pass would prove
nothing.

## Question

This seat (git43) was zeroed by the 03:49:38Z landing of its own fill15 row
t_261213025245938eb0, one of twenty-two seats zeroed in the 03:48:52Z-03:50:09Z wave256
tranche. What does the row's note chain prove now — claim, SEEN, READY at/by/sha, LANDED
note sha/at — what is the READY->LANDED latency this cut, was the row first-try, and what
should the fleet do first so the next wave is measured honestly and the zeroed seat is
refilled fast?

Answer in its own terms: the chain closes on every leg. The fill22b SEEN+READY relay for
git43 (03:14:57Z, B) is VALID this cut: it sits after the filing decode (02:52:45Z, D),
after all three surviving builder commits (03:07:52Z-03:11:39Z, M, tip 198 s before it),
and before the landed squash (03:46:27Z, M). READY->LANDED is therefore a POINT 2081 s,
split at the squash into queue 1890 s (90.82%) + flip 191 s (9.18%) — the wave252 band
for the predecessor row is closed by contrast, not pooled. The squash half is
git-provable (`aaabd3f`, blob `505e1861` intact at HEAD, ancestor exit 0); the payload at
that blob has its CHECK output filled (the wave233 lesson holding in the audited payload);
and unlike wave252 both builder commits and the pushed tip survive in this clone via the
origin-tracking ref, so the builder-commit count is proven (exactly 3), not inferred.
The row was first-try in the FIX sense (exactly one squash names it, no FIX relayed).
The one rule that decides what to do first: validate every relayed READY before quoting
it — filed < builder tip < READY < squash — and stamp the allocation line VALID or STALE;
this cut's git43 line is VALID on all four legs.

## Evidence table — audited row t_261213025245938eb0

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:52:45Z (row-id digits `261213025245`; the landed payload states the same decode) | D + P | the row existed from that instant, 1332 s before the relayed READY in E5 | when git43 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_261213025245938eb0` created at 2026-12-13T03:02:05Z, quoted by the landed payload `studies/git43-wave252-landing-1212.md:41-43` (reflog unix 1797130925 at HEAD `fead2d0`); the branch form `burst/<rid>` matches the code (`burst/supervisor.py:465-480`) | P/R quoted | the burst claimed the row and opened the seat by 03:02:05Z, 560 s after filing | the hub claim note's own second (NIC — the board is gitignored and no live read is claimed) |
| E3 | Claim note (BURST-404 leg) | posted by the hub claim call (`burst/supervisor.py:90-98`); an unreadable brief returns `nobrief` before any worktree opens (`:469-476`); this row's brief was readable, so no 404-mirror wait applied to it; the 404-mirror state at this brief's freeze belongs to other rows (Other open rows); no BRIEF-MIRROR/AGENT-PULSE leg for this row is relayed in this brief | M (code) + NIC (instance) | the claim carrier exists, is machine-written, and the brief-readable path is the one this row took | the claim note's second and text; any mirror/pulse instant for this row |
| E4 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the fill22b allocation relays "SEEN+READY 03:14:57Z [fill15]" for git43 (B) — one relayed instant covering both notes, the form the push path posts them at (`:537-538`) | M (code) + B | the SEEN carrier exists and is machine-written; the relay instant is after the builder tip (E6) and before the squash (E8), consistent with a green push-path posting | this row's SEEN tail text, agent seconds and model (NIC) |
| E5 | READY at / by / sha | by = the push path (machine, M code), sha form = `READY <branch> <sha12>` (`burst/supervisor.py:538`, sha from `git rev-parse HEAD` at `:532`); at = 2026-12-13T03:14:57Z (B, VALID: filed 02:52:45Z D < tip 03:11:39Z M < READY < squash 03:46:27Z M); relayed sha12 = NIC (this brief gives no sha for git43 — git39's line carries one, git43's does not); pushed tip recoverable M as `d1f4deb80eaa` (E6/E7) | M (code) + B (validated) + M (tip) | the row reached READY on the path the code names at a second consistent with every git clock around it; the latency in E12 is a point | the READY note's own sha12 text and by-line (NIC) |
| E6 | Builder commits / push count | exactly 3 builder commits survive (M): `d47788fa46dc` 2026-12-13T03:07:52Z (parent `fead2d0`), `fe3aaa8ed926` 03:08:00Z (+8 s), `d1f4deb80eaa` 03:11:39Z (+219 s, tip); all three precede the relayed READY (03:14:57Z) by >= 198 s; pushes >= 1 inferred from the single push-path push (`burst/supervisor.py:167-180,530-538`) with the upper bound NIC; the payload's CHECK output section IS filled at the landed blob (M == HEAD blob) | M + NIC (push upper bound) | exactly three builder commits, made before READY — the pre-push shape is proven, not inferred; at least one push carried the squashed bytes | any push after the first, any amend instant |
| E7 | Retention legs | at the 2026-12-13T04:04:58Z freeze: `refs/heads/burst/t_261213025245938eb0` -> none locally; `refs/remotes/origin/burst/t_261213025245938eb0` -> `d1f4deb80eaa` (present); `git cat-file -t d47788fa46dc`/`-t d1f4deb80eaa` -> `commit`; predecessor legs rechecked: `-t 5800042604e5` and `-t ad308ecca962` -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> 3 lines (shared object DB, concurrent seats; identities unused) | M | the pushed tip and both earlier builder commits survive in this clone via the origin-tracking ref; the local head does not; the predecessor row's legs stay destroyed | the delete instant of the local head and the deleter (NIC); whether the origin ref's survival is lander policy or this clone's fetch state (see Risks) |
| E8 | Landed squash (LANDED sha) | `aaabd3f4be727804ff10c857057f34899cf5f2bf`, single parent `3c6f9f4b` (git48-wave252), author == committer = the landing bot, committer `2026-12-12T22:46:27-05:00` = 2026-12-13T03:46:27Z, 1 file `studies/git43-wave252-landing-1212.md`, blob `505e18617654d0d626b32f1b750b457640b77db0` == blob at HEAD, `git merge-base --is-ancestor aaabd3f HEAD` exit 0 | M | the row's payload, identity and single file; the lander rewrote the pushed tip (squash parent is the batch predecessor, not `d1f4deb`) | the builder head as a kept branch: the commit is lander-rewritten |
| E9 | LANDED note | sha `aaabd3f` (M for the sha), at 2026-12-13T03:49:38Z (B, allocation `done`) | B + M | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_261213025245938eb0` -> 4 lines: the squash + the 3 builder commits of E6, all pre-READY); this fill22b brief relays no FIX for git43; the builder messages (first-added, restate-READY, band-endpoint) are pre-push shape, not a FIX round | M + B | a bounded negative for a lead FIX round on this row, with the pre-READY commit count now proven | a FIX that produced no note and no new commit would still be invisible |
| E11 | Batch position | #14 of 22 allocated seats by squash and by done_at (allocated squashes 03:41:50Z-03:46:56Z, tier M; done_at 03:48:52Z-03:50:09Z, tier B — same order); in the wider 25-squash pass (03:40:35Z-03:46:56Z incl. git4-fill3g, git3, git8 interleaved) it is #16; the previous first-parent commit before the pass is `d55de4eb` (git5-wave251, 03:29:21Z, M), 674 s before the pass opens; HEAD at this freeze is `1d13db1` (git17-wave255, 03:59:20Z) | M + B | the row sat in a 22-seat allocated batch squashed inside 306 s whose LANDED notes all landed inside 77 s | any hub instant for a post-batch row beyond the git clocks |
| E12 | READY -> LANDED | POINT 2081 s (34m41s): queue READY->squash 1890 s (M+B) + flip squash->LANDED 191 s (M+B). The relay is VALID (E5), so no band is needed; the wave252 predecessor band [175, 1628) s is quoted only for comparison, never pooled with this point. Sibling context (n=20 valid READY relays, batch table): READY->LANDED 1637-2153 s, queue 1443-1941 s (mean 1810 s) | B + M | the latency this cut as a point, split at the squash — queue is 90.82% of it | the READY note's own second beyond the relay (B inherits the wave252 lesson: a relay can be stale unchecked — here it passes every git clock) |
| E13 | Refill leg (this row) | seat zeroed 2026-12-13T03:49:38Z (B) -> probe1 03:51:09Z (91 s, B) -> probe2 03:54:02Z (173 s later, B, OPEN=0 identical) -> this row filed 03:57:26Z (D, 204 s after probe2, 468 s after the LANDED note) -> pickup 04:02:46Z (R, 320 s after filing, 788 s after the LANDED note) | D + B + R | the fill22b wave refiled this seat's row 204 s after the confirming probe and picked it up in 320 s; "restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by this filing | the trigger: which clock filed the row (NIC) |
| E14 | Payload intactness | blob `505e1861` at `aaabd3f` == blob at HEAD (M); `git merge-base --is-ancestor aaabd3f HEAD` exit 0; builder tip `d1f4deb` tree carries the same file (M, E6) | M | the lander squashed exactly the pushed bytes and nothing was lost after landing | byte-equality against the builder tip's tree is implied by the squash stat (1 file, +394), not re-hashed here beyond the blob |
| E15 | After-LANDED context (never in this brief's counts) | the batch's other 21 done_at instants (B, allocation list); post-batch first-parent commits exist in this clone at the freeze (HEAD `1d13db1` git17-wave255 at 03:59:20Z, M); scoped landed >= 1192 (cycle256, B) | M + B | the fleet kept filing after the subject landed | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`, recomputed this
run, never inherited): filing (D, 2026-12-13T02:52:45Z) -> pickup (P/R, 03:02:05Z) = **560 s
(9m20s)**; pickup -> READY (P+B, 03:14:57Z) = **772 s (12m52s)** (work leg; the three builder
commits 03:07:52Z-03:11:39Z sit inside it, M); READY -> squash (B+M, 03:46:27Z) = **1890 s
(31m30s)**; squash -> LANDED note (M+B, 03:49:38Z) = **191 s (3m11s)**; READY -> LANDED =
**2081 s point**; filing -> LANDED note = **3413 s (56m53s)** — the filing-to-flip form this
seat uses for ages. Pre-squash time is **94.40%** of the row age (3222 / 3413).

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **560** (9m20s) | 16.41% | D + P |
| work: branch created -> READY | **772** (12m52s) | 22.62% | P + B + M |
| lander queue: READY -> squash | **1890** (31m30s) | 55.38% | B + M |
| flip: squash -> LANDED note | **191** (3m11s) | 5.60% | M + B |
| total: filed -> LANDED | **3413** (56m53s) | 100% | D + B |

The row this cut audited in wave252 (itself the wave249 payload's row) aged 1990 s with the
split unpointable (band [175, 1628) s). This audited row's age is **1.71x** that (3413 / 1990,
n=1 each, never pooled); the growth sits in the now-pointed queue+work legs, not the flip
(191 s vs 175 s). The dispatch leg grew the other way on refill: this row picked up in 320 s
vs the audited row's 560 s dispatch (E13).

## The wave256 batch — 22 allocated squashes in 306 s, 22 done_at in 77 s, flips a queue artifact

Tier M squash stamps read from this clone (`git log --first-parent`) and converted to Z;
tier B `done_at` and SEEN+READY relays from this brief's allocation list. The 22 allocated
seats are linear first-parent inside one squash pass (subject `aaabd3f` parent `3c6f9f4`
= git48, its predecessor in the pass); three non-allocated squashes (git4-fill3g 03:40:35Z
`12f8e099`, git3 03:44:59Z `8d0f0f38`, git8 SL-X 03:46:50Z `40c812b3`) interleave the pass,
which opens 674 s after the previous first-parent commit `d55de4eb` (03:29:21Z).

| Pos | Seat | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | READY relay (B) | queue READY->squash (s) |
|---:|---|---|---|---|---:|---|---:|
| 1 | git26 | 6d0fb38f | 2026-12-13T03:41:50Z | 2026-12-13T03:48:52Z | 422 | 2026-12-13T03:12:59Z | 1731 |
| 2 | git21 | e0b56c20 | 2026-12-13T03:42:18Z | 2026-12-13T03:48:54Z | 396 | 2026-12-13T03:13:07Z | 1751 |
| 3 | git23 | 104e79cb | 2026-12-13T03:42:40Z | 2026-12-13T03:48:57Z | 377 | 2026-12-13T03:13:11Z | 1769 |
| 4 | git37 | fc758033 | 2026-12-13T03:43:03Z | 2026-12-13T03:49:00Z | 357 | SEEN 2026-12-13T03:13:18Z, READY per notes | NIC |
| 5 | git18 | ffa2d2e0 | 2026-12-13T03:44:11Z | 2026-12-13T03:49:02Z | 291 | 2026-12-13T03:13:21Z | 1850 |
| 6 | git36 | d5f850c7 | 2026-12-13T03:44:35Z | 2026-12-13T03:49:04Z | 269 | 2026-12-13T03:13:29Z | 1866 |
| 7 | git49 | 42f10443 | 2026-12-13T03:45:20Z | 2026-12-13T03:49:09Z | 229 | 2026-12-13T03:13:29Z | 1911 |
| 8 | git30 | 3a6e73d0 | 2026-12-13T03:45:39Z | 2026-12-13T03:49:11Z | 212 | 2026-12-13T03:13:31Z | 1928 |
| 9 | git31 | 86cff6c1 | 2026-12-13T03:45:53Z | 2026-12-13T03:49:13Z | 200 | 2026-12-13T03:13:44Z | 1929 |
| 10 | git39 | ab082925 | 2026-12-13T03:46:02Z | 2026-12-13T03:49:18Z | 196 | 2026-12-13T03:13:47Z sha 0e8d22e7f1be | 1935 |
| 11 | git41 | 47a08d8f | 2026-12-13T03:46:10Z | 2026-12-13T03:49:23Z | 193 | 2026-12-13T03:13:49Z | 1941 |
| 12 | git24 | 7728e491 | 2026-12-13T03:46:18Z | 2026-12-13T03:49:30Z | 192 | 2026-12-13T03:14:04Z | 1934 |
| 13 | git48 | 3c6f9f4b | 2026-12-13T03:46:23Z | 2026-12-13T03:49:35Z | 192 | 2026-12-13T03:14:05Z | 1938 |
| **14** | **git43 (this seat)** | **aaabd3f** | **2026-12-13T03:46:27Z** | **2026-12-13T03:49:38Z** | **191** | **2026-12-13T03:14:57Z** | **1890** |
| 15 | git25 | 72991bde | 2026-12-13T03:46:32Z | 2026-12-13T03:49:41Z | 189 | 2026-12-13T03:15:06Z | 1886 |
| 16 | git28 | 21480f4b | 2026-12-13T03:46:35Z | 2026-12-13T03:49:46Z | 191 | 2026-12-13T03:15:25Z | 1870 |
| 17 | git34 | 6cdef9bf | 2026-12-13T03:46:37Z | 2026-12-13T03:49:49Z | 192 | 2026-12-13T03:16:49Z | 1788 |
| 18 | git44 | f1fac98c | 2026-12-13T03:46:40Z | 2026-12-13T03:49:51Z | 191 | 2026-12-13T03:19:02Z | 1658 |
| 19 | git22 | d0a3d959 | 2026-12-13T03:46:42Z | 2026-12-13T03:49:54Z | 192 | 2026-12-13T03:19:35Z | 1627 |
| 20 | git7 | 8a83fa54 | 2026-12-13T03:46:47Z | 2026-12-13T03:49:58Z | 191 | 2026-12-13T03:20:59Z | 1548 |
| 21 | git11 | 4697ed75 | 2026-12-13T03:46:52Z | 2026-12-13T03:50:06Z | 194 | 2026-12-13T03:22:49Z | 1443 |
| 22 | git4 | c4dedcc0 | 2026-12-13T03:46:56Z | 2026-12-13T03:50:09Z | 193 | — (SL-PLAN row, no relay in brief) | NIC |

Group numbers, recomputed this run: allocated squash span **306 s**
(03:41:50Z -> 03:46:56Z), inter-squash gaps 28/22/23/68/24/45/19/14/9/8/8/5/4/5/3/2/3/2/5/5/4 s;
done_at span **77 s** (03:48:52Z -> 03:50:09Z; the Intent's 03:48:50Z start, B, is 2 s
earlier), inter-done gaps 2/3/3/2/2/5/2/2/5/5/7/5/3/3/5/3/2/3/4/8/3 s in the same order as
the squashes; flip lags **422 down to a 189-196 s floor**, mean **238.6 s** (n=22, tier
M+B), descending with queue position until position 10, then flat at 189-196 s once the done
notes post in a tight 2-8 s cadence. The subject's 191 s is position #14 of 22, inside that
floor, not a trend point. For the twenty seats with valid READY relays: READY->LANDED
1637-2153 s and queue 1443-1941 s (mean 1810 s, n=20) — batch context only; git37 and git4
carry no READY relay in this brief and stay NIC.

## Findings

**F1 — The fill22b allocation relay for git43 is VALID, and this cut proves the wave252
validation rule pays: the latency is a point, not a band.** Filed 02:52:45Z (D) < builder
tip 03:11:39Z (M) < READY 03:14:57Z (B) < squash 03:46:27Z (M): every git clock brackets
the relayed second consistently, and the relayed sha12 absence (NIC, E5) does not matter
because the pushed tip is recoverable from the surviving origin ref. Contrast wave252,
where the same seat's relay predated filing by 2426 s and forced the band [175, 1628) s.
One rule, applied both cuts, decides point-vs-band before any number is quoted (Lesson 1).

**F2 — READY->LANDED this cut is the point 2081 s, and the queue is 90.82% of it.** Queue
1890 s + flip 191 s (E12). The flip is the smallest leg of the row's life (5.60% of age);
the lander queue (55.38%) is larger than dispatch and work combined (39.03%). Any
"landing speed" claim that quotes the flip alone, or the bare 2081 s without the split,
misstates where the time went.

**F3 — The wave256 flips (422 -> 189-196 s floor, mean 238.6 s, n=22) are a batch artifact:
squashes in 306 s, notes in 77 s, same order, gaps 2-8 s.** Early squashes necessarily wait
longer for their note; once the note cadence starts (03:48:52Z, 416 s after the last
allocated squash), flips flatten at 189-196 s regardless of position. The subject's 191 s
at #14 sits inside that floor. The twenty valid-relay queues (1443-1941 s) are a READY
spread (03:12:59Z-03:22:49Z) compressed against a 306 s squash window — again position,
not lander speed. The subject's queue (1890 s) ranks 8th largest of the 20 valid relays.

**F4 — Retention is per-ref, not per-branch: the local head is gone, the origin-tracking
ref is still alive at the freeze (>= 920 s after done, >= 1111 s after squash).** At
2026-12-13T04:04:58Z (M, E7): no local `refs/heads/burst/t_261213025245938eb0`, but
`refs/remotes/origin/burst/t_261213025245938eb0` still points at the builder tip
`d1f4deb` and all three builder objects resolve. Wave252's clone measured 0 refs and
unresolvable builder shas for its row; this clone measures the opposite for the origin
ref. The measured difference may be lander deletion policy or this clone's fetch/prune
state (NIC which, E7) — either way, no fixed retention timer is claimable from either cut,
and each cut states its own per-ref presence beside its freeze instant.

**F5 — First-try in the FIX sense, with the builder-commit count now proven at exactly 3.**
Exactly one landing squash names the row, this brief relays no FIX for git43, and the three
surviving builder commits (03:07:52Z, +8 s, +219 s) all precede the relayed READY (E6/E10).
"First-try" means no FIX round, not one commit — and this cut can say "3" where wave252
could only infer ">= 2", because the objects survive (F4).

**F6 — The audited payload applied the wave233 lesson: its CHECK output is filled at the
landed blob.** Blob `505e1861` at `aaabd3f` == blob at HEAD (M) carries the filled
`## CHECK output` section and READY paragraph of `studies/git43-wave252-landing-1212.md`.
What survives beyond the payload this cut is the builder chain itself (F4/F5): the
self-contained-before-first-push half closed the CHECK leg, and the shas this time are
held in-clone, not only relayed.

**F7 — The refill filed in 204 s after the confirming probe and picked up in 320 s.**
LANDED 03:49:38Z -> probes 03:51:09Z/03:54:02Z (173 s apart, OPEN=0 identical, B) -> filed
03:57:26Z (204 s after probe2, D) -> pickup 04:02:46Z (320 s after filing, R). The audited
row's own dispatch leg was 560 s (E2) — n=1 each, never pooled; the wave252 refill filed in
173 s and picked up in 560 s. "Restores open >= 50 and every-seat >= 1" (Intent, B) is
discharged at filing; seat idle time is a pickup queue, measured only if the split is kept.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22b brief (t_261213035726d1f810): twenty-two seats zeroed by done_at 2026-12-13T03:48:52Z-03:50:09Z (Intent span 03:48:50Z-03:50:09Z); leader probes 2026-12-13T03:51:09Z + 03:54:02Z OPEN=0 identical; audited row t_261213025245938eb0 done 03:49:38Z with the relayed line "SEEN+READY 03:14:57Z [fill15]"; sibling SEEN+READY/done relays for git4/git7/git11/git18/git21/git22/git23/git24/git25/git26/git28/git30/git31/git34/git36/git37/git39/git41/git44/git48/git49 (READY 03:12:59Z-03:22:49Z where relayed); scoped landed >= 1192 (cycle256); READY remainder 7 claimed READY + fill23 mirror-only claimed; BURST rows claimed/todo on 404-mirror (fill23/fill2) | 2026-12-13 | data (0d) | E4-E5, E9, E11-E13, E15; F1, F3, F7 |
| S2 | Landed squash `aaabd3f4be727804ff10c857057f34899cf5f2bf` (`git show -s`/`rev-parse`/`merge-base`, this clone): single parent `3c6f9f4b`, author == committer = the landing bot, committer `2026-12-12T22:46:27-05:00`, 1 file `studies/git43-wave252-landing-1212.md`, blob `505e1861` == blob at HEAD, ancestor exit 0 | 2026-12-13T03:46:27Z | tool/git (0d) | E8, E14; F6 |
| S3 | Presence/absence measurements (this clone, read at the 2026-12-13T04:04:58Z freeze): `git show-ref` for `burst/t_261213025245938eb0` -> `refs/remotes/origin/burst/...` = `d1f4deb`, no local head; `git cat-file -t d47788fa46dc`/`-t d1f4deb80eaa` -> `commit`; `-t 5800042604e5`/`-t ad308ecca962` -> `fatal: Not a valid object name`; `git log --all --oneline --grep t_261213025245938eb0` -> exactly 4 (squash + 3 builder commits); `git fsck --unreachable --no-reflogs` -> 3 lines (shared DB, unused) | 2026-12-13T04:04:58Z | tool (0d) | E5-E7, E10; F4-F5 |
| S4 | Audited payload `studies/git43-wave252-landing-1212.md` (blob `505e1861`): its pickup quote (branch created 2026-12-13T03:02:05Z at its lines 41-43), its filled `## CHECK output` section and its READY paragraph naming first-added sha `d47788fa46dc` (P + M) | 2026-12-13 | tool (0d) | E1-E2, E6; F5-F6 |
| S5 | Push-path code read (this clone, 2026-12-13): the hub claim call (`burst/supervisor.py:90-98`); `notes_of` drops the event `at` (`:102-106`); the push path force-pushes HEAD (`:167-180`) and on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`, seen at `:537`, ready at `:538`); the row branch is `burst/<rid>` (`:465-480`) and a 404 brief returns before any worktree opens (`:469-476`) | 2026-12-13 | tool (0d) | E3-E5; F1 |
| S6 | Wave256 batch squashes (`git log --first-parent`, this clone, -05:00 converted): the 22 allocated squashes 03:41:50Z-03:46:56Z (batch table); interleaved git4-fill3g `12f8e099` 03:40:35Z, git3 `8d0f0f38` 03:44:59Z, git8 `40c812b3` 03:46:50Z; previous first-parent commit `d55de4eb` git5-wave251 at 03:29:21Z; HEAD `1d13db1` (git17-wave255) at 03:59:20Z | 2026-12-13 | tool/git (0d) | E11, E15; F3; batch table |
| S7 | Prior audits for the point/band/flip/retention series (landed payloads in this clone): `studies/git43-wave252-landing-1212.md` (READY->LANDED band [175, 1628) s on a stale relay; builder shas destroyed; retention dead by <= 1177 s after LANDED) and `studies/git43-wave249-landing-1212.md` (READY->LANDED point 1803 s: queue 1539 s + flip 264 s; retention dead by <= 1113 s after LANDED) | 2026-12-13 | tool (0d) | E7, E12-E13; F1, F4, F7 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E5, E13; age decomposition |
| S9 | `tools/study_freshness_check.py` (60-day tool/model/API and 2-year method thresholds, reference from the Study date line) | 2026-12-13 (in tree) | tool (0d) | source age classes; CHECK |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or 2-year method
class at the 2026-12-13 reference. Proven math (not counted as a source): every duration,
span, ratio, mean and class fraction above.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's prior cuts): **G** = moves the
goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** = measurability
created, or a wrong number prevented, on the next similar wave; **D** = decidable from
records that exist today; **C** = cost (5 = smallest); **N** = not an unchanged repeat of a
prior cut's ask (5 = new evidence this cut). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| **1** | **Validate every relayed READY before quoting it — filed < builder tip < READY < squash, sha not the predecessor's — and stamp each allocated seat's relay VALID or STALE in the brief.** Proof this cut: git43's relay passes all four legs (02:52:45Z < 03:11:39Z < 03:14:57Z < 03:46:27Z, F1), so 2081 s is a point; wave252's identical seat failed legs 1-2 and is a band. The builder-tip leg is new this cut: the surviving origin ref (`d1f4deb`, 03:11:39Z) brackets the relay from below in git, not just in hub clocks. One check, decidable today from the row id plus `git log --all --grep`. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Split every READY->LANDED at the squash into lander-queue + flip, and never rank flips without the split.** This cut's queue (1890 s, 90.82%) dwarfs its flip (191 s); the batch's queues (1443-1941 s) dwarf every flip (189-422 s). A READY->LANDED value is quoted as its two sub-legs or, when READY is NIC/STALE, as a band with the flip pointed — never as a bare point. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report a batch's flips as a batch — squash span, done span, inter-gaps, order — never as a pooled series.** Wave256: allocated squashes in 306 s, notes in 77 s at 2-8 s gaps, flips 422 -> 189-196 s floor (F3). A flip lag is quoted with its batch position or not at all. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **State retention per ref (local head vs origin-tracking) with its freeze instant, never as one pooled timer.** This cut: local head gone, origin ref alive >= 920 s after done at the 04:04:58Z freeze; wave252's clone measured both gone (F4). Each landing study states which refs it measured, beside its band/point. | 2 | 4 | 5 | 5 | 4 | **20** |
| 5 | **Split the refill leg at filing AND at pickup: probe->filed (204 s this refill) and filed->pickup (320 s this refill vs 560 s audited-row dispatch).** n=1 each, never pooled (F7). "Restores every-seat >= 1" is discharged at filing; seat idle time is a pickup queue, measured only if the split is kept. | 4 | 3 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — validate the relayed READY (filed < builder tip < READY <
squash, sha not the predecessor's) before any latency is quoted, and stamp each allocated
seat's relay VALID or STALE.** First executable step: (a) the next allocation brief for
this fleet checks each seat's relayed READY instant against that row's filing decode and
against the surviving builder tip (`git log --all --grep <row>`), and prints STALE beside
any line that fails — this cut's git43 line passes all four legs, wave252's failed two;
(b) a landing study whose READY relay fails validation quotes a band (wave252's E12
shape), never a point, and never imputes a sibling's READY; (c) lessons 2-5 are reporting
rules on the next landing studies, no code and no new rule on the lander — a request to
the allocation owner to pull each seat's READY from its own row's notes belongs on the
next burst code row as a DECIDED line, never as a repeated note ask.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill22b brief, cited at its 2026-12-13T03:54:02Z probe and never
re-measured: READY remainder pending lander at last scan — 7 claimed READY
(git1, git2x3, git3, git5, git8) + fill23 mirror-only claimed awaiting seat runs; BURST
rows claimed/todo on 404-mirror (fill23/fill2 briefs; a claimed row whose brief shows 404
waits for BRIEF-MIRROR or a leader slice rather than rebuilding the brief); scoped landed
>= 1192 (cycle256). None of these is this row's work and none is re-counted here.

## Risks

- Hub instants (the done_at 03:49:38Z, both probes, the SEEN+READY relays, other-open-rows,
  scoped landed) are brief-relayed, not read from a live board this run; wave252 proved a
  relay can be wrong without being flagged — every B instant here inherits that risk except
  where a git clock brackets it (this cut's READY is so bracketed, F1; the done_at and
  probes are not).
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits that
  proxy.
- The audited pickup (2026-12-13T03:02:05Z) is P-quoted from the landed payload's reflog
  note; if that file were not in-clone, the claim leg and the dispatch leg would be NIC.
- The READY note's own sha12/by-line and the push-count upper bound are NIC (E5/E6), so
  "first-try" is a bounded negative, not a count of pushes.
- The retention split (F4) rests on one freeze instant and one clone's ref state; the
  origin ref's survival may be fetch state, not lander policy — the deleter and the
  mechanism are NIC, and no timer is claimed from either cut.
- n=22 for the batch flip mean and n=20 for the valid-relay queue mean; git37 and git4 are
  excluded from the latter (no READY relay in this brief), not imputed. n=1 each for the
  dispatch/refill legs; none is pooled with prior cuts' n as a trend.
- The pre-existing harness edit to `opencode.json` (present at the freeze before this row's
  first edit) is not this row's work and is left unstaged; `git status --porcelain` after
  this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git43-wave256-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave256-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git43-wave256-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- **G0 stand-down (Done-when 0):** `test -e studies/git43-wave256-landing-1212.md` ->
  absent before this file was written; `studies/*wave256*` -> no matches at the
  2026-12-13T04:04:58Z freeze. PASS — nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git43-wave256-landing-1212.md` -> `71`. PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git43-wave256-landing-1212.md` -> `dated=17 oldest=2026-12-10
  reference=2026-12-13`, exit `0`, no STALE line. PASS.
- **G3 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (measured on this working tree with this file present). PASS.
- **G4 git status (Done-when 2):** `git status --porcelain` at the freeze -> ` M opencode.json`
  (the pre-existing harness session edit, present before this row's first edit and left
  unstaged per the seat precedent) plus this file once written, which is the only file this
  row adds or commits. PASS.

Measured on this working tree and pasted verbatim below; the restating commit on this row adds
the first-added sha to the READY note.

## READY

READY: branch `burst/t_261213035726d1f810`; first-added sha `fe1ff57c2860` (1 file,
recorded by this restating commit before the first push — the pushed tip is the restating
commit, whose sha12 the push path's READY note records, and the lander rewrites it on
landing. The brief
CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per
Done-when 3.
