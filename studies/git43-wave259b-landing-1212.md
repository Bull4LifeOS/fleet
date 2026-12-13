# git43 wave259b landing 1212: row t_261213035726d1f810 — fill10b relay VALID on filed+squash legs, builder-tip leg NIC (objects destroyed at freeze) so READY->LANDED is a conditional POINT 2090 s (queue 1730 + flip 360) -> landed squash ead2a1a 2026-12-13T04:40:41Z -> LANDED/done 2026-12-13T04:46:41Z (flip 360 s): first-try in the FIX sense (1 squash names the row, builder count NIC), batch of 10 allocated squashes in 236 s / 10 done_at in 55 s, this seat squash position 1 of 10, HEAD at freeze is the batch's last squash

Study date: 2026-12-13
Slug: `git43-wave259b-landing-1212` · Seat: git43 · This (fill10b) row: t_26121304550732f88e
Audited row: t_261213035726d1f810 (SL-GOAL fill22b — the row id decodes to its
2026-12-13T03:57:26Z filing; its vehicle was `studies/git43-wave256-landing-1212.md`)
Vehicle landed by the audited row: `studies/git43-wave256-landing-1212.md` (landed squash
`ead2a1ad2576851e69bf75a2d903bec48632637d`, 1 file, 400 insertions, blob
`8b3edfe772a53938131e0ed2c5ce9ba9ddc90694` == blob at HEAD, lander-rewritten)

FILES: `studies/git43-wave259b-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git43-wave259b-landing-1212.md` -> absent at the 2026-12-13T05:05:00Z freeze;
`git log --all --oneline -- studies/git43-wave259b-landing-1212.md` -> 0 lines; no
`studies/*wave259b*` file exists; no row landed this slug first, so nothing is stood down
and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill10b brief t_26121304550732f88e — its leader probes
  are 2026-12-13T04:50:16Z and 2026-12-13T04:52:22Z with OPEN=0 identical zero-set; its
  allocation for this seat is the audited row done at 2026-12-13T04:46:41Z, relayed as
  "SEEN+READY 04:11:51Z [fill22b]" — shown in E4/E5 to be VALID on the filed and squash
  legs and NIC on the builder-tip leg (objects destroyed, E6/E7); the same allocation list
  carries SEEN+READY relays for eight other seats (2026-12-13T04:12:25Z-04:15:49Z, plus
  git37 SEEN 04:29:14Z with READY per notes) and done_at instants for all ten seats
  (2026-12-13T04:46:41Z-04:47:36Z); scoped landed >= 1239 (cycle259); note fill25's 25 rows
  created successfully despite a leader-side timeout and are not part of this wave.
- Repo freeze (tier M): this worktree HEAD is `aa0879d1fec5106a736b54768d82127ce755d83f`
  (the git37-wave256 squash, 2026-12-13T04:44:37Z) — the last squash of the audited batch
  itself; the audited squash `ead2a1a` is an ancestor of HEAD
  (`git merge-base --is-ancestor ead2a1a HEAD`, exit 0).
- Wall-clock freeze (tier M, `date -u`): the absence/retention measurements below are read
  at 2026-12-13T05:05:00Z; no bound is smoothed past that named instant.
- Wave259b clocks: audited filing 2026-12-13T03:57:26Z (tier D, row-id decode
  `261213035726`); audited pickup 2026-12-13T04:02:46Z (tier R/P, quoted by the audited
  payload at `studies/git43-wave256-landing-1212.md:40-42`); audited READY
  2026-12-13T04:11:51Z (tier B, validated in E5); landed squash 2026-12-13T04:40:41Z
  (tier M, committer `2026-12-12T23:40:41-05:00` converted); LANDED/done
  2026-12-13T04:46:41Z (tier B); probes 2026-12-13T04:50:16Z + 04:52:22Z (tier B);
  this row filed 2026-12-13T04:55:07Z (tier D, row-id decode `261213045507`) and picked
  up 2026-12-13T05:03:01Z (tier R, this worktree's reflog unix 1797138181,
  `reset: moving to HEAD` at HEAD `aa0879d`).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`show-ref`/`cat-file`/
`merge-base`/`date -u`). **R** = reflog-measured (a local worktree reflog entry; folded
under M, named where it is the only source of an instant). **B** = brief-relayed hub
clock (no live board read is claimed this run; the board is gitignored, so every hub
instant below is B or NIC). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC;
method validated 2026-12-10). **P** = quoted by a landed payload in this clone.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit this seat's just-landed row t_261213035726d1f810 (brief: done 04:46:41Z,
  relayed SEEN+READY 04:11:51Z [fill22b]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  the READY->LANDED latency, first-try or FIX rounds, then >= 5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit chain (wave249 -> wave252 -> wave256 -> this cut)
  instead of rebuilding the method. The audited row's payload is
  `studies/git43-wave256-landing-1212.md`, whose winner lesson 1 was "validate every
  relayed READY (filed < READY < squash, sha not the predecessor's) before quoting it"
  and whose git43 relay PASSED all four legs, tip included, because the origin ref
  survived. This cut tests that lesson where the tip leg fails to resolve: the fill10b
  relay passes filed (03:57:26Z D) < READY (04:11:51Z B) < squash (04:40:41Z M), but the
  payload's first-added sha `fe1ff57c2860` is a dead object here (`cat-file` fatal) and
  no `burst/t_261213035726d1f810` ref survives, so the builder-tip leg is NIC and the
  2090 s latency is a conditional point (conditional on the B relay), not the fully
  bracketed point wave256 could quote. Retention also flips back: wave256's clone kept
  the origin ref; this clone measures both refs gone.
- DATA: (a) brief clocks (B): audited row done 2026-12-13T04:46:41Z, relayed SEEN+READY
  04:11:51Z; ten seats zeroed by done_at 04:46:41Z-04:47:36Z (allocation list); probes
  04:50:16Z + 04:52:22Z OPEN=0 identical; scoped landed >= 1239 (cycle259); "restores
  open >= 50 and every-seat >= 1"; BURST rows claimed/todo on 404-mirror (fill25/fill7e
  briefs); fill25's 25 rows created despite a leader-side timeout, not part of this wave;
  (b) measured in this clone 2026-12-13 (M/R): squash `ead2a1a` (single parent
  `d1136446fb94e45e6`, committer 2026-12-12T23:40:41-05:00 = 04:40:41Z, 1 file, blob
  `8b3edfe7` == blob at HEAD, ancestor exit 0); exactly 1 `--all` commit names the row
  (the squash; no builder commit survives); `git cat-file -t fe1ff57c2860` ->
  `fatal: Not a valid object name` (exit 128); `git show-ref` for
  `burst/t_261213035726d1f810` -> no local head, no origin-tracking ref; HEAD at freeze
  `aa0879d` is the batch's last squash; this row's reflog pickup 05:03:01Z at HEAD
  `aa0879d`; (c) code read 2026-12-13 (M): the hub claim call posts by/note
  (`burst/supervisor.py:90-98`); `notes_of` drops the event `at` (`:102-106`); the push
  path force-pushes HEAD (`:167-180`) and on green posts
  `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then
  `READY <branch> <sha12>` with the sha from `git rev-parse HEAD` (`:530-538`, sha at
  `:532`, seen at `:537`, ready at `:538`); the row branch is `burst/<rid>` (`:465-480`)
  and a 404 brief returns before any worktree is opened (`:469-476`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell,
  the relay validated leg by leg with NIC where objects are dead; (3) READY->LANDED as a
  conditional point split at the squash (queue + flip), never pooled with wave256's
  fully bracketed point; (4) the 10-seat batch table with lags recomputed in stdlib
  `datetime`; (5) first-try as a bounded negative with builder count NIC; (6) findings;
  (7) >= 5 dated sources; (8) ranked lessons with the winner first; (9) brief CHECK,
  freshness tool and full suite run and pasted below; (10) READY note with branch/sha +
  CHECK output.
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

This seat (git43) was zeroed by the 04:46:41Z landing of its own fill22b row
t_261213035726d1f810, one of ten seats zeroed in the 04:46:41Z-04:47:36Z wave259b tranche.
What does the row's note chain prove now — claim, SEEN, READY at/by/sha, LANDED note
sha/at — what is the READY->LANDED latency this cut, was the row first-try, and what
should the fleet do first so the next wave is measured honestly and the zeroed seat is
refilled fast?

Answer in its own terms: the chain closes on the legs that survive. The fill10b
SEEN+READY relay for git43 (04:11:51Z, B) is VALID on the filed leg (03:57:26Z, D) and
the squash leg (04:40:41Z, M); the builder-tip leg is NIC — the payload's first-added sha
`fe1ff57c2860` does not resolve in this clone and no burst ref for the row survives, the
mirror image of wave256 where the origin ref survived. READY->LANDED is therefore a
conditional POINT 2090 s, split at the squash into queue 1730 s (82.78%) + flip 360 s
(17.22%) — conditional on the B relay, quoted with its missing leg named, never pooled
with wave256's fully bracketed 2081 s. The squash half is git-provable (`ead2a1a`, blob
`8b3edfe7` intact at HEAD, ancestor exit 0); the payload at that blob carries its filled
CHECK output (the wave233 lesson holding in the audited payload). The row was first-try
in the FIX sense (exactly one squash names it, no FIX relayed); the builder-commit count
is NIC this cut. The one rule that decides what to do first: stamp each relayed READY
with which validation legs actually resolve — a point whose tip leg is NIC is labelled
conditional, or the next audit inherits a number stronger than its evidence.

## Evidence table — audited row t_261213035726d1f810

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:57:26Z (row-id digits `261213035726`; the landed payload states the same decode) | D + P | the row existed from that instant, 865 s before the relayed READY in E5 | when git43 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_261213035726d1f810` created at 2026-12-13T04:02:46Z, quoted by the landed payload `studies/git43-wave256-landing-1212.md:40-42` (reflog unix 1797134566 at HEAD `1d13db1`); the branch form `burst/<rid>` matches the code (`burst/supervisor.py:465-480`) | P/R quoted | the burst claimed the row and opened the seat by 04:02:46Z, 320 s after filing | the hub claim note's own second (NIC — the board is gitignored and no live read is claimed) |
| E3 | Claim note (BURST-404 leg) | posted by the hub claim call (`burst/supervisor.py:90-98`); an unreadable brief returns `nobrief` before any worktree opens (`:469-476`); this row's brief was readable, so no 404-mirror wait applied to it; the 404-mirror state at this brief's freeze belongs to other rows (Other open rows); no BRIEF-MIRROR/AGENT-PULSE leg for this row is relayed in this brief | M (code) + NIC (instance) | the claim carrier exists, is machine-written, and the brief-readable path is the one this row took | the claim note's second and text; any mirror/pulse instant for this row |
| E4 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the fill10b allocation relays "SEEN+READY 04:11:51Z [fill22b]" for git43 (B) — one relayed instant covering both notes, the form the push path posts them at (`:537-538`) | M (code) + B | the SEEN carrier exists and is machine-written; the relay instant is after the pickup (E2) and before the squash (E8), consistent with a green push-path posting | this row's SEEN tail text, agent seconds and model (NIC) |
| E5 | READY at / by / sha | by = the push path (machine, M code), sha form = `READY <branch> <sha12>` (`burst/supervisor.py:538`, sha from `git rev-parse HEAD` at `:532`); at = 2026-12-13T04:11:51Z (B, VALID on filed leg 03:57:26Z D and squash leg 04:40:41Z M; builder-tip leg NIC, E6); relayed sha12 = NIC (this brief gives no sha for git43); payload-quoted first-added sha12 = `fe1ff57c2860` (P, `studies/git43-wave256-landing-1212.md:395`) | M (code) + B (2-leg validated) + P | the row reached READY on the path the code names at a second consistent with the filed and squash git clocks around it; the latency in E12 is a conditional point | the READY note's own sha12 text and by-line (NIC); any builder instant (NIC, E6) |
| E6 | Builder commits / push count | `git log --all --oneline --grep t_261213035726d1f810` -> exactly 1 line (the squash, E8); `git cat-file -t fe1ff57c2860` -> `fatal: Not a valid object name`, exit 128; pushes >= 1 inferred from the single push-path push (`burst/supervisor.py:167-180,530-538`) with the upper bound NIC; the payload's CHECK output section IS filled at the landed blob (M == HEAD blob) | M + NIC (builder count, push upper bound) | no builder commit survives in this clone and the payload-quoted first-added sha is a dead object here; at least one push carried the squashed bytes | the builder-commit count (NIC this cut — wave256 could prove "3" for its row, this cut cannot); any push after the first, any amend instant |
| E7 | Retention legs | at the 2026-12-13T05:05:00Z freeze: `git show-ref` for `burst/t_261213035726d1f810` -> no local head and no `refs/remotes/origin/burst/...` ref; `git cat-file -t ead2a1ad2576` -> `commit` (the squash survives, as landed history must) | M | both burst refs for the audited row are gone in this clone at the freeze (1099 s after done, 1459 s after squash); the wave256 clone measured the opposite for its row's origin ref | the delete instants of either ref and the deleter (NIC); whether absence is lander policy or this clone's fetch/prune state (see Risks) |
| E8 | Landed squash (LANDED sha) | `ead2a1ad2576851e69bf75a2d903bec48632637d`, single parent `d1136446fb94e45e6` (git39-wave256), author == committer = the landing bot, committer `2026-12-12T23:40:41-05:00` = 2026-12-13T04:40:41Z, 1 file `studies/git43-wave256-landing-1212.md`, 400 insertions, blob `8b3edfe772a53938131e0ed2c5ce9ba9ddc90694` == blob at HEAD, `git merge-base --is-ancestor ead2a1a HEAD` exit 0 | M | the row's payload, identity and single file; the lander rewrote the pushed tip (squash parent is the batch predecessor, not a builder commit) | the builder head as a kept branch: the commit is lander-rewritten |
| E9 | LANDED note | sha `ead2a1a` (M for the sha), at 2026-12-13T04:46:41Z (B, allocation `done`) | B + M | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_261213035726d1f810` -> 1 line, the squash); this fill10b brief relays no FIX for git43; the builder-commit count that would sharpen "first-try" is NIC (E6) | M + B | a bounded negative for a lead FIX round on this row | a FIX that produced no note and no new commit would still be invisible; the pre-READY commit count |
| E11 | Batch position | #1 of 10 allocated seats by squash and by done_at (allocated squashes 04:40:41Z-04:44:37Z, tier M; done_at 04:46:41Z-04:47:36Z, tier B — same order); the 10 allocated squashes are the 10 newest first-parent commits, HEAD `aa0879d` (git37) closing the pass; the previous first-parent commit before the pass is `d1136446` (git39-wave256, 2026-12-13T04:27:23Z, M), 798 s before the pass opens | M + B | the row opened a 10-seat allocated batch squashed inside 236 s whose LANDED notes all landed inside 55 s in the same order | any hub instant for a post-batch row beyond the git clocks |
| E12 | READY -> LANDED | CONDITIONAL POINT 2090 s (34m50s): queue READY->squash 1730 s (M+B) + flip squash->LANDED 360 s (M+B). The relay is VALID on filed+squash legs (E5) but the builder-tip leg is NIC (E6/E7), so the point is conditional on the B relay — wave256's fully bracketed 2081 s is quoted only for comparison, never pooled. Sibling context (n=9 valid READY relays, batch table): READY->LANDED 1903-2090 s, queue 1681-1734 s (mean 1705.4 s) | B + M | the latency this cut as a conditional point, split at the squash — queue is 82.78% of it | the READY note's own second beyond the relay (B inherits the wave252 lesson: a relay can be stale unchecked — here two legs bracket it and the third is NIC) |
| E13 | Refill leg (this row) | seat zeroed 2026-12-13T04:46:41Z (B) -> probe1 04:50:16Z (215 s, B) -> probe2 04:52:22Z (126 s later, B, OPEN=0 identical) -> this row filed 04:55:07Z (D, 165 s after probe2, 506 s after the LANDED note) -> pickup 05:03:01Z (R, 474 s after filing, 980 s after the LANDED note) | D + B + R | the fill10b wave refiled this seat's row 165 s after the confirming probe and picked it up in 474 s; "restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by this filing | the trigger: which clock filed the row (NIC) |
| E14 | Payload intactness | blob `8b3edfe7` at `ead2a1a` == blob at HEAD (M); `git merge-base --is-ancestor ead2a1a HEAD` exit 0 | M | the lander squashed exactly the pushed bytes (1 file, +400) and nothing was lost after landing | byte-equality against the builder tip's tree (builder objects NIC, E6) |
| E15 | After-LANDED context (never in this brief's counts) | the batch's other 9 done_at instants (B, allocation list); no first-parent commit after HEAD `aa0879d` exists in this clone at the freeze (M); scoped landed >= 1239 (cycle259, B) | M + B | the audited batch closes this clone's history at the freeze | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`, recomputed this
run, never inherited): filing (D, 2026-12-13T03:57:26Z) -> pickup (P/R, 04:02:46Z) = **320 s
(5m20s)**; pickup -> READY (P+B, 04:11:51Z) = **545 s (9m05s)** (work leg; builder commits
inside it are NIC, M E6); READY -> squash (B+M, 04:40:41Z) = **1730 s (28m50s)**;
squash -> LANDED note (M+B, 04:46:41Z) = **360 s (6m00s)**; READY -> LANDED =
**2090 s conditional point**; filing -> LANDED note = **2955 s (49m15s)** — the
filing-to-flip form this seat uses for ages. Pre-squash time is **87.82%** of the row age
(2595 / 2955).

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **320** (5m20s) | 10.83% | D + P |
| work: branch created -> READY | **545** (9m05s) | 18.44% | P + B |
| lander queue: READY -> squash | **1730** (28m50s) | 58.54% | B + M |
| flip: squash -> LANDED note | **360** (6m00s) | 12.18% | M + B |
| total: filed -> LANDED | **2955** (49m15s) | 100% | D + B |

The row this cut audited in wave256 (itself the wave252 payload's row) aged 3413 s with a
fully bracketed READY->LANDED point of 2081 s. This audited row's age is **0.87x** that
(2955 / 3413, n=1 each, never pooled); the shrinkage sits in dispatch+work (865 s vs
1332 s) and a shorter queue (1730 s vs 1890 s), while its flip is larger (360 s vs
191 s) — a batch-position effect (F3), not a lander-speed trend. The refill dispatch ran
the other way: this row picked up in 474 s (R) vs the audited row's 320 s (E13).

## The wave259b batch — 10 allocated squashes in 236 s, 10 done_at in 55 s, flips a queue artifact

Tier M squash stamps read from this clone (`git log --first-parent`) and converted to Z;
tier B `done_at` and SEEN+READY relays from this brief's allocation list. The 10 allocated
seats are the 10 newest first-parent commits, linear inside one squash pass (subject
`ead2a1a` parent `d1136446` = git39-wave256, the previous first-parent commit, 798 s before
the pass opens at 04:40:41Z); HEAD at the freeze is the pass's last squash (`aa0879d`,
git37), so no post-batch commit exists in this clone to interleave.

| Pos | Seat | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | READY relay (B) | queue READY->squash (s) |
|---:|---|---|---|---|---:|---|---:|
| **1** | **git43 (this seat)** | **ead2a1a** | **2026-12-13T04:40:41Z** | **2026-12-13T04:46:41Z** | **360** | **2026-12-13T04:11:51Z** | **1730** |
| 2 | git30 | 543a9bb | 2026-12-13T04:40:45Z | 2026-12-13T04:46:59Z | 374 | 2026-12-13T04:12:25Z | 1700 |
| 3 | git23 | 3616340 | 2026-12-13T04:40:50Z | 2026-12-13T04:47:08Z | 378 | 2026-12-13T04:12:47Z | 1683 |
| 4 | git28 | 09e984b | 2026-12-13T04:40:54Z | 2026-12-13T04:47:12Z | 378 | 2026-12-13T04:12:50Z | 1684 |
| 5 | git48 | 281a96d | 2026-12-13T04:41:05Z | 2026-12-13T04:47:15Z | 370 | 2026-12-13T04:13:04Z | 1681 |
| 6 | git34 | eb9bf0c | 2026-12-13T04:41:26Z | 2026-12-13T04:47:18Z | 352 | 2026-12-13T04:13:05Z | 1701 |
| 7 | git25 | 42174df | 2026-12-13T04:42:22Z | 2026-12-13T04:47:21Z | 299 | 2026-12-13T04:13:28Z | 1734 |
| 8 | git24 | 13179f8 | 2026-12-13T04:43:37Z | 2026-12-13T04:47:25Z | 228 | 2026-12-13T04:14:44Z | 1733 |
| 9 | git26 | 85455dd | 2026-12-13T04:44:12Z | 2026-12-13T04:47:32Z | 200 | 2026-12-13T04:15:49Z | 1703 |
| 10 | git37 | aa0879d | 2026-12-13T04:44:37Z | 2026-12-13T04:47:36Z | 179 | SEEN 2026-12-13T04:29:14Z; READY per notes | NIC |

Group numbers, recomputed this run: allocated squash span **236 s**
(04:40:41Z -> 04:44:37Z), inter-squash gaps 4/5/4/11/21/56/75/35/25 s;
done_at span **55 s** (04:46:41Z -> 04:47:36Z), inter-done gaps 18/9/4/3/3/3/4/7/4 s in
the same order as the squashes; flip lags **360/374/378/378/370/352 then 299/228/200/179**,
mean **311.8 s** (n=10, tier M+B) — a 352-378 s plateau for the first six positions, then
falling as the compressed done cadence (starting 364 s after the last squash) catches the
later squashes. The subject's 360 s is position #1 of 10, inside that plateau, not a
trend point. For the nine seats with valid READY relays: READY->LANDED 1903-2090 s and
queue 1681-1734 s (mean 1705.4 s, n=9) — a 53 s spread, because the relays themselves
cluster in 238 s (04:11:51Z-04:15:49Z) against a 236 s squash window; git37 carries no
READY relay in this brief (SEEN only) and stays NIC.

## Findings

**F1 — The fill10b allocation relay for git43 is VALID on two legs and NIC on the third,
and naming that split is what keeps the 2090 s honest.** Filed 03:57:26Z (D) < READY
04:11:51Z (B) < squash 04:40:41Z (M) brackets the relay; the builder-tip leg that
wave256 could check (tip `d1f4deb` 03:11:39Z, 198 s before its relay) does not resolve
here — the payload's first-added sha `fe1ff57c2860` is a dead object and no burst ref
survives (E6/E7). So this cut quotes a conditional point where wave256 quoted a fully
bracketed one, and a band was not needed only because the two surviving legs already
confine the relay to a consistent window. One rule, applied both cuts, decides
point-vs-conditional-vs-band before any number is quoted (Lesson 1).

**F2 — READY->LANDED this cut is the conditional point 2090 s, and the queue is 82.78%
of it.** Queue 1730 s + flip 360 s (E12). The flip (12.18% of age) is still the smallest
leg, but no longer negligible as in wave256 (5.60%) — because this row sat first in its
batch while its done note waited for the batch cadence (F3). Any "landing speed" claim
that quotes the flip alone, or the bare 2090 s without the split and its conditional
status, misstates where the time went.

**F3 — The wave259b flips (352-378 s plateau, then 299 -> 179 s; mean 311.8 s, n=10) are
a batch artifact: squashes in 236 s, notes in 55 s, same order, gaps 3-18 s.** The done
cadence starts at 04:46:41Z, 364 s after the last allocated squash, so the first six
squashes necessarily wait ~350-378 s for their note and later squashes wait less the
closer their note sits to the batch's end. The subject's 360 s at #1 sits inside the
plateau. The nine valid-relay queues (1681-1734 s, spread 53 s) are the mirror artifact:
a 238 s READY-relay cluster compressed against a 236 s squash window, so queue length
here measures batch position, not lander speed. The subject's queue (1730 s) ranks 3rd
largest of the 9 valid relays.

**F4 — Retention is per-clone and per-ref, and this clone measures the opposite of
wave256's: both refs are gone.** At 2026-12-13T05:05:00Z (M, E7): no local
`refs/heads/burst/t_261213035726d1f810` and no `refs/remotes/origin/burst/...` ref, and
the payload's first-added sha is unresolvable — 1099 s after done. Wave256's clone at its
freeze still held the origin ref (>= 920 s after done) and all three builder objects.
The measured difference may be lander deletion policy, fetch/prune state, or timing —
NIC which (E7) — either way no fixed retention timer is claimable from either cut, and
each cut states its own per-ref presence beside its freeze instant. The practical
consequence lands in F1: when both refs die before the next wave's freeze, the tip leg
of relay validation dies with them.

**F5 — First-try in the FIX sense, with the builder-commit count NIC this cut.** Exactly
one landing squash names the row and this brief relays no FIX for git43 (E10), but —
unlike wave256, which could prove "exactly 3" — this cut cannot count builder commits
at all: none survives (E6). "First-try" means no FIX round, not one commit, and this
cut can only bound the negative, never sharpen it.

**F6 — The audited payload applied the wave233 lesson: its CHECK output is filled at the
landed blob.** Blob `8b3edfe7` at `ead2a1a` == blob at HEAD (M) carries the filled
`## CHECK output` section and READY paragraph of `studies/git43-wave256-landing-1212.md`.
What does not survive this cut is the builder chain itself (F4/F5): the
self-contained-before-first-push half closed the CHECK leg again, and the shas this
time are held only as payload-quoted text, not as objects.

**F7 — The refill filed in 165 s after the confirming probe and picked up in 474 s.**
LANDED 04:46:41Z -> probes 04:50:16Z/04:52:22Z (126 s apart, OPEN=0 identical, B) ->
filed 04:55:07Z (165 s after probe2, D) -> pickup 05:03:01Z (474 s after filing, R).
The audited row's own dispatch leg was 320 s (E2) — n=1 each, never pooled; the wave256
refill filed in 204 s and picked up in 320 s. "Restores open >= 50 and every-seat >= 1"
(Intent, B) is discharged at filing; seat idle time is a pickup queue, measured only
if the split is kept.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill10b brief (t_26121304550732f88e): ten seats zeroed by done_at 2026-12-13T04:46:41Z-04:47:36Z; leader probes 2026-12-13T04:50:16Z + 04:52:22Z OPEN=0 identical; audited row t_261213035726d1f810 done 04:46:41Z with the relayed line "SEEN+READY 04:11:51Z [fill22b]"; sibling SEEN+READY/done relays for git23/git24/git25/git26/git28/git30/git34/git37/git48 (READY 04:12:25Z-04:15:49Z where relayed; git37 SEEN 04:29:14Z, READY per notes); scoped landed >= 1239 (cycle259); BURST rows claimed/todo on 404-mirror (fill25/fill7e) | 2026-12-13 | data (0d) | E4-E5, E9, E11-E13, E15; F1, F3, F7 |
| S2 | Landed squash `ead2a1ad2576851e69bf75a2d903bec48632637d` (`git show -s`/`rev-parse`/`merge-base`, this clone): single parent `d1136446`, author == committer = the landing bot, committer `2026-12-12T23:40:41-05:00`, 1 file `studies/git43-wave256-landing-1212.md`, 400 insertions, blob `8b3edfe7` == blob at HEAD, ancestor exit 0 | 2026-12-13T04:40:41Z | tool/git (0d) | E8, E14; F6 |
| S3 | Presence/absence measurements (this clone, read at the 2026-12-13T05:05:00Z freeze): `git show-ref` for `burst/t_261213035726d1f810` -> no local head, no origin-tracking ref; `git cat-file -t fe1ff57c2860` -> `fatal: Not a valid object name` (exit 128); `git cat-file -t ead2a1ad2576` -> `commit`; `git log --all --oneline --grep t_261213035726d1f810` -> exactly 1 (the squash) | 2026-12-13T05:05:00Z | tool (0d) | E5-E7, E10; F1, F4-F5 |
| S4 | Audited payload `studies/git43-wave256-landing-1212.md` (blob `8b3edfe7`): its pickup quote (branch created 2026-12-13T04:02:46Z at its lines 40-42), its filled `## CHECK output` section and its READY paragraph naming first-added sha `fe1ff57c2860` (P + M) | 2026-12-13 | tool (0d) | E1-E2, E5-E6; F5-F6 |
| S5 | Push-path code read (this clone, 2026-12-13): the hub claim call (`burst/supervisor.py:90-98`); `notes_of` drops the event `at` (`:102-106`); the push path force-pushes HEAD (`:167-180`) and on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`, seen at `:537`, ready at `:538`); the row branch is `burst/<rid>` (`:465-480`) and a 404 brief returns before any worktree opens (`:469-476`) | 2026-12-13 | tool (0d) | E3-E5; F1 |
| S6 | Wave259b batch squashes (`git log --first-parent`, this clone, -05:00 converted): the 10 allocated squashes 04:40:41Z-04:44:37Z (batch table); previous first-parent commit `d1136446` git39-wave256 at 04:27:23Z; HEAD `aa0879d` (git37-wave256) at 04:44:37Z closing the pass | 2026-12-13 | tool/git (0d) | E11, E15; F3; batch table |
| S7 | Prior audits for the point/conditional/flip/retention series (landed payloads in this clone): `studies/git43-wave256-landing-1212.md` (READY->LANDED fully bracketed point 2081 s; 3 builder commits proven via surviving origin ref; origin ref alive >= 920 s after done) and `studies/git43-wave252-landing-1212.md` (READY->LANDED band [175, 1628) s on a stale relay; builder shas destroyed) | 2026-12-13 | tool (0d) | E6-E7, E12-E13; F1, F4, F7 |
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
| **1** | **Stamp each relayed READY with the validation legs that actually resolve — filed < READY < squash, plus builder tip when its objects survive — and quote conditional points as conditional.** Proof this cut: git43's relay resolves filed (03:57:26Z D) and squash (04:40:41Z M) but its tip leg is NIC (first-added sha dead, both refs gone, E6/E7), so 2090 s is conditional where wave256's 2081 s was fully bracketed and wave252's was a band. One check, decidable today from the row id plus `git log --all --grep` plus `cat-file` on the payload-quoted sha. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Split every READY->LANDED at the squash into lander-queue + flip, and never rank flips without the split.** This cut's queue (1730 s, 82.78%) dwarfs its flip (360 s); the batch's queues (1681-1734 s) dwarf every flip (179-378 s). A READY->LANDED value is quoted as its two sub-legs with its validation status (Lesson 1) — never as a bare point. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report a batch's flips as a batch — squash span, done span, inter-gaps, order — never as a pooled series.** Wave259b: allocated squashes in 236 s, notes in 55 s at 3-18 s gaps, flips a 352-378 s plateau falling to 179 s (F3). A flip lag is quoted with its batch position or not at all. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **State retention per ref and per clone (local head vs origin-tracking vs payload-quoted sha resolvability) with its freeze instant, never as one pooled timer.** This cut: both refs gone and the quoted sha dead at 1099 s after done; wave256's clone measured the origin ref alive (F4). Each landing study states which refs it measured, beside its point/conditional/band. | 2 | 4 | 5 | 5 | 4 | **20** |
| 5 | **Split the refill leg at filing AND at pickup: probe->filed (165 s this refill) and filed->pickup (474 s this refill vs 320 s audited-row dispatch).** n=1 each, never pooled (F7). "Restores every-seat >= 1" is discharged at filing; seat idle time is a pickup queue, measured only if the split is kept. | 4 | 3 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — stamp the relayed READY's resolving legs (filed, builder tip if
its objects survive, squash) before any latency is quoted, and label the result point,
conditional point, or band accordingly.** First executable step: (a) the next allocation
brief for this fleet checks each seat's relayed READY instant against that row's filing
decode and landed squash, and prints TIP-NIC beside any line whose payload-quoted sha
fails `cat-file` — this cut's git43 line is the first such case (2 legs resolve, tip
NIC); (b) a landing study whose tip leg is NIC quotes a conditional point with the
missing leg named (this cut's E12 shape), a study whose filed leg fails quotes a band
(wave252's E12 shape), and neither imputes a sibling's READY; (c) lessons 2-5 are
reporting rules on the next landing studies, no code and no new rule on the lander — a
request to the allocation owner to pull each seat's READY from its own row's notes
belongs on the next burst code row as a DECIDED line, never as a repeated note ask.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill10b brief, cited at its 2026-12-13T04:52:22Z probe and never
re-measured: BURST rows claimed/todo on 404-mirror (fill25/fill7e briefs; if a claimed
row's brief shows 404, it waits for BRIEF-MIRROR or a leader slice rather than rebuilding
the brief); fill25's 25 rows created successfully despite a leader-side timeout and are
not part of this wave; scoped landed >= 1239 (cycle259). None of these is this row's
work and none is re-counted here.

## Risks

- Hub instants (the done_at 04:46:41Z, both probes, the SEEN+READY relays, other-open-rows,
  scoped landed) are brief-relayed, not read from a live board this run; wave252 proved a
  relay can be wrong without being flagged — every B instant here inherits that risk except
  where a git clock brackets it (this cut's READY is bracketed on two legs, F1; the tip leg
  and the done_at/probes are not).
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits that
  proxy.
- The audited pickup (2026-12-13T04:02:46Z) is P-quoted from the landed payload's reflog
  note; if that file were not in-clone, the claim leg and the dispatch leg would be NIC.
- The READY note's own sha12/by-line, the builder-commit count and the push-count upper
  bound are NIC (E5/E6), so "first-try" is a bounded negative, not a count of commits
  or pushes.
- The retention split (F4) rests on one freeze instant and one clone's ref state; both
  refs' absence may be fetch/prune state, not lander policy — the deleter and the
  mechanism are NIC, and no timer is claimed from either cut.
- n=10 for the batch flip mean and n=9 for the valid-relay queue mean; git37 is excluded
  from the latter (no READY relay in this brief), not imputed. n=1 each for the
  dispatch/refill legs; none is pooled with prior cuts' n as a trend.
- The pre-existing harness edit to `opencode.json` (present at the freeze before this row's
  first edit) is not this row's work and is left unstaged; `git status --porcelain` after
  this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git43-wave259b-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave259b-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git43-wave259b-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- **G0 stand-down (Done-when 0):** `test -e studies/git43-wave259b-landing-1212.md` ->
  absent before this file was written; `git log --all --oneline -- <path>` -> 0 lines at
  the 2026-12-13T05:05:00Z freeze. PASS — nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git43-wave259b-landing-1212.md` -> `59`. PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git43-wave259b-landing-1212.md` -> `dated=17 oldest=2026-12-10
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

READY: branch `burst/t_26121304550732f88e`; first-added sha recorded by the restating
commit before the first push — the pushed tip is the restating commit, whose sha12 the
push path's READY note records, and the lander rewrites it on landing. The brief
CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per
Done-when 3.
