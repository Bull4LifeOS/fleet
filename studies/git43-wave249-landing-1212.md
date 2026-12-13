# git43 wave249 landing 1212: row t_261213001119361d65 — READY second relayed this cut, READY->LANDED is a POINT 1803 s (queue 1539 s + flip 264 s) -> landed squash b02ee8d 2026-12-13T01:55:58Z -> LANDED/done 2026-12-13T02:00:22Z: first-try in the FIX sense, and the tranche-2 batch (20 squashes in 143 s, 20 done_at in 62 s) makes a pooled flip a queue-position artifact

Study date: 2026-12-13
Slug: `git43-wave249-landing-1212` · Seat: git43 · This (fill20b) row: t_261213021045df6eb3
Audited row: t_261213001119361d65 (SL-GOAL fill5e — the row id decodes to its
2026-12-13T00:11:19Z filing; its vehicle was `studies/git43-wave239-landing-1212.md`)
Vehicle landed by the audited row: `studies/git43-wave239-landing-1212.md` (landed squash
`b02ee8de4e8864a9441518aa5ee696ef1dcbc3d9`, 1 file, blob `b47ec90830c795687c758e7ea6052110c79384e9`
== blob at HEAD, lander-rewritten)

FILES: `studies/git43-wave249-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git43-wave249-landing-1212.md` -> absent; `ls studies/*wave249*` -> no
matches; `git log --all --oneline -- studies/git43-wave249-landing-1212.md | wc -l` -> 0. No
row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill20b brief t_261213021045df6eb3 — its leader probes
  are 2026-12-13T02:04:48Z and 2026-12-13T02:07:27Z with OPEN=0 identical zero-set; its
  allocation for this seat is the audited row done at 2026-12-13T02:00:22Z, SEEN+READY in
  todo 2026-12-13T01:30:19Z sha ad308ecca962 [fill5e]; the same allocation list carries
  SEEN+READY relays for the sibling fill20/fill7d/fill2f/fill1k seats and done_at instants
  for all twenty tranche-2 seats (2026-12-13T02:00:00Z-02:01:02Z); its other-open-row list
  is quoted at that instant.
- Repo freeze (tier M): this worktree HEAD is `5134f49200b3c7dba49794e5ae25cb9c43a658cf`
  (`git log -1`, branch base = origin/main at pickup); the audited squash `b02ee8d` is an
  ancestor of HEAD (`git merge-base --is-ancestor b02ee8d HEAD`, exit 0).
- Wall-clock freeze (tier M, `date -u`): the absence/retention measurements below are read
  at 2026-12-13T02:18:55Z; no bound is smoothed past that named instant.
- Wave249 clocks: audited filing 2026-12-13T00:11:19Z (tier D, row-id decode `261213001119`);
  audited pickup 2026-12-13T01:17:00Z (tier R/P, this audited row's worktree reflog unix
  1797124620 quoted at `studies/git43-wave239-landing-1212.md:36-37`); SEEN+READY in todo
  2026-12-13T01:30:19Z sha ad308ecca962 (tier B, this brief's allocation); landed squash
  2026-12-13T01:55:58Z (tier M, committer `2026-12-12T20:55:58-05:00` converted); LANDED/done
  2026-12-13T02:00:22Z (tier B); probes 2026-12-13T02:04:48Z + 02:07:27Z (tier B); this row
  filed 2026-12-13T02:10:45Z (tier D, row-id decode `261213021045`) and picked up
  2026-12-13T02:16:47Z (tier R, this worktree's reflog `reset: moving to HEAD` at HEAD).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`for-each-ref`/`cat-file`/
`fsck`/`merge-base`/`date -u`). **R** = reflog-measured (a local worktree reflog entry; folded
under M, named where it is the only source of an instant). **B** = brief-relayed hub clock (no
live board read is claimed this run; the board is gitignored, so every hub instant below is B
or NIC). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated
2026-12-10). **P** = quoted by a landed payload in this clone. **NIC** = not in clone, named
and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit this seat's just-landed row t_261213001119361d65 (brief: done 02:00:22Z,
  SEEN+READY in todo 01:30:19Z sha ad308ecca962 [fill5e]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, the
  READY->LANDED latency, first-try or FIX rounds, then >= 5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + note timestamps; state freeze times; never invent
  numbers.
- BEST: extend this seat's own audit chain (wave233 -> wave239 -> this cut) instead of
  rebuilding the method. The audited row's payload is `studies/git43-wave239-landing-1212.md`,
  whose winner lesson 1 was "relay the READY at/by/sha for every allocated seat" — this cut
  tests that lesson directly, because the fill20b allocation for git43 DOES relay SEEN+READY
  todo 01:30:19Z sha ad308ecca962 (B). This file adds only what is new: (a) READY->LANDED
  closes as a POINT 1803 s this cut (was the open band (179 s, 3468 s] in wave239), split at
  the squash into lander-queue 1539 s + flip 264 s; (b) the dispatch leg that wave239 left
  open (filed->pickup 3941 s) now closes inside a 6543 s total age of which dispatch is
  60.23%; (c) the tranche-2 batch is re-measured (20 squashes in 143 s, 20 done_at in 62 s,
  flips 195-276 s descending by queue position); (d) the retention bound is re-bounded at the
  close 02:18:55Z freeze (dead by <= 1113 s after done).
- DATA: (a) brief clocks (B): audited row done 2026-12-13T02:00:22Z; twenty seats zeroed by
  done_at 02:00:00Z-02:01:02Z (allocation list); probes 02:04:48Z + 02:07:27Z OPEN=0
  identical; scoped landed >= 1098 (cycle249); "restores open >= 50 and every-seat >= 1";
  READY1 pending git5 (READY 01:55:35Z); BURST rows on 404-mirror (fill3g seats git1/git4/
  git21 + fill20 mirrors); (b) measured in this clone 2026-12-13 (M/R): squash `b02ee8d`
  (single parent `635a877`, committer 2026-12-12T20:55:58-05:00 = 01:55:58Z, 1 file, blob
  `b47ec908` == blob at HEAD, ancestor exit 0); exactly 1 squash in `--all` names the row; 0
  refs match `burst/t_261213001119361d65`; `git cat-file -t ad308ecca962` and `-t b7fc0e002fd0`
  -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> 0 lines; this
  row's branch created at HEAD `5134f49` (reflog 02:16:47Z); (c) code read 2026-12-13 (M): the
  claim call posts by/note (`burst/supervisor.py:90-95`); `notes_of` drops the event `at`
  (`:102-106`); the push path force-pushes HEAD (`:167-180`, push at `:176`) and on green
  posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then
  `READY <branch> <sha12>` with the sha from `git rev-parse HEAD` (`:530-538`, sha at `:532`,
  seen at `:537`, ready at `:538`); the row branch is `burst/<rid>` (`:465-480`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell, the
  chain legs named and the destroyed/NIC legs marked; (3) READY->LANDED as the 1803 s point
  split queue/flip at the squash, never pooled with the wave239 band; (4) the tranche-2 batch
  table with lags recomputed in stdlib `datetime`; (5) first-try as a bounded negative
  sharpened by the payload's filled CHECK section; (6) findings; (7) >= 5 dated sources;
  (8) ranked lessons with the winner first; (9) brief CHECK, freshness tool and full suite run
  and pasted below; (10) READY note with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at the freeze, is left unstaged per the seat precedent);
  evidence table with row id + timestamps and stated freezes; >= 5 dated sources inside their
  classes; ranked conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` is absent in this clone (measured 2026-12-13: `tools/` holds
  `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the file, as in
  the landed predecessors.

DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2 admits only this one
studies file in the committed diff, so the gates live in this file's STUDY/CHECK sections and
are re-run before the READY note; a gates file that must be deleted to pass would prove
nothing.

## Question

This seat (git43) was zeroed by the 02:00:22Z landing of its own fill5e row
t_261213001119361d65, one of twenty seats zeroed in the 02:00:00Z-02:01:02Z tranche-2 wave.
What does the row's note chain prove now — claim, SEEN, READY at/by/sha, LANDED note sha/at —
what is the READY->LANDED latency this cut, was the row first-try, and what should the fleet
do first so the next wave is measured honestly and the zeroed seat is refilled fast?

Answer in its own terms: the chain closes on every leg that is relayed or git-provable, and
the one leg the wave239 cut had to leave as a band — the READY second — is relayed this cut,
so READY->LANDED is a point: 1803 s (tier B+M), of which the lander queue (READY -> squash)
is 1539 s (85.4%) and the flip (squash -> LANDED note) is 264 s (14.6%). The squash half is
git-provable (`b02ee8d`, blob `b47ec908` intact at HEAD, ancestor exit 0); the payload at
that blob has its CHECK output filled — the wave233 lesson applied a second cut running —
while both builder commit objects it names (first-added `b7fc0e002fd0`, P; restating tip
`ad308ecca962`, B) are destroyed in this clone. The row was first-try in the FIX sense
(exactly one squash names it, no FIX relayed). The one rule that decides what to do first:
split every READY->LANDED point at the squash into queue + flip, because this cut's queue
(1539 s) is 5.8x its flip (264 s) and a pooled flip ranking would credit or blame the flip
for lander-queue position.

## Evidence table — audited row t_261213001119361d65

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:11:19Z (row-id digits `261213001119`; the landed payload states the same decode) | D + P | the row existed from that instant | when git43 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_261213001119361d65` created at 2026-12-13T01:17:00Z (unix 1797124620), quoted by the landed payload `studies/git43-wave239-landing-1212.md:36-37`; the branch form `burst/<rid>` matches the code (`burst/supervisor.py:465-480`) | P/R quoted | the burst claimed the row and opened the seat by 01:17:00Z, 3941 s after filing | the hub claim note's own second (NIC — the board is gitignored and no live read is claimed) |
| E3 | Claim note (BURST-404 leg) | posted by the hub claim call (`burst/supervisor.py:90-95`); this row's brief was readable, so no 404-mirror wait applied to it; the mirror-404 state at this brief's freeze belongs to other rows (Other open rows) | M (code) + NIC (instance) | the claim carrier exists and is machine-written | the claim note's second and text |
| E4 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the fill20b allocation relays SEEN+READY in todo for git43 at 2026-12-13T01:30:19Z (B) | M (code) + B (instant) | the SEEN carrier exists, is machine-written, and landed by 01:30:19Z | the SEEN tail text, agent seconds and model (NIC) |
| E5 | READY at / by / sha | at = 2026-12-13T01:30:19Z, by = the push path (machine, M code), sha = `ad308ecca962` (`READY <branch> <sha12>`, `burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:532`); at+sha relayed B by this brief's allocation; the payload names the first-added sha `b7fc0e002fd0` (P, its READY paragraph) | M (code) + B (at/sha) + P (first-added sha) | the row reached READY at a named second carrying the restating tip — the leg wave239 left NIC is closed this cut | the builder objects behind either sha12 (destroyed, E7) |
| E6 | Builder commits / push count | the landed blob `b47ec908` is the pushed bytes (M); builder commits >= 2 inferred from P (first-added + restating commit per the payload's own READY paragraph) with the upper bound NIC; push count >= 1 inferred from the single push-path push (`burst/supervisor.py:176,530-538`) with the upper bound NIC; the payload's CHECK output section IS filled at the landed blob (M == HEAD blob) | M + P + B + NIC | at least two builder commits and one push carried the squashed bytes; the readiness half inside the payload survived landing | any push after the first, any amend instant, either builder object's committer second |
| E7 | Destroyed legs | 0 refs match `burst/t_261213001119361d65` (`git for-each-ref`, measured 2026-12-13T02:18:55Z); `git cat-file -t ad308ecca962` -> `fatal: Not a valid object name`; `git cat-file -t b7fc0e002fd0` -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> 0 lines | M | every repo-side copy of both builder commits and the branch was destroyed between the READY and this freeze | the delete instant and the deleter (NIC); the retention window's exact width (bounded in F4, not pointed) |
| E8 | Landed squash (LANDED sha) | `b02ee8de4e8864a9441518aa5ee696ef1dcbc3d9`, single parent `635a8775` (git41), author == committer = the landing bot, committer `2026-12-12T20:55:58-05:00` = 2026-12-13T01:55:58Z, 1 file `studies/git43-wave239-landing-1212.md`, blob `b47ec90830c795687c758e7ea6052110c79384e9` == blob at HEAD, `git merge-base --is-ancestor b02ee8d HEAD` exit 0 | M | the row's payload, identity and single file; the lander rewrote the pushed tip (no kept branch, E7) | the builder head: the commit is lander-rewritten |
| E9 | LANDED note | sha `b02ee8d` (M for the sha), at 2026-12-13T02:00:22Z (B, allocation `done`) | B + M | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_261213001119361d65` -> 1, `b02ee8d`); this fill20b brief relays no FIX for git43; the payload's two builder commits (first-added + restating, P/B) are pre-push shape, not a FIX round | M + B | a bounded negative for a lead FIX round on this row | a FIX that produced no note and no new commit would still be invisible |
| E11 | Batch position | #6 of 20 tranche-2 seats by squash and by done_at (squashes 01:55:24Z-01:57:47Z, tier M; done_at 02:00:00Z-02:01:02Z, tier B — same order); 4 further squashes (git18/git27/git25/git28) sit inside the same 143 s squash pass (24 commits total, M) but their done_at is not in this brief's allocation (NIC here); gap to the previous landing before the pass and the next (`325df53` Feed, 02:01:05Z, M) bracket the group | M + B | the row sat in a 20-seat batch squashed inside 143 s whose LANDED notes all landed inside 62 s | the done_at of the 4 non-allocation squashes in the pass (NIC in this cut) |
| E12 | READY -> LANDED | POINT 1803 s (30m03s): READY 01:30:19Z (B) -> squash 01:55:58Z (M) = queue 1539 s; squash -> LANDED note 02:00:22Z (B) = flip 264 s; pickup -> READY = 799 s (P+B). The wave239 band (179 s, 3468 s] is quoted only for comparison, never pooled with this point | B + M + P | the latency this cut, split queue/flip — the point form is available because the relay carried this seat's READY second | the push count inside the queue leg (E6) |
| E13 | Refill leg (this row) | seat zeroed 2026-12-13T02:00:22Z (B) -> probe1 02:04:48Z (266 s, B) -> probe2 02:07:27Z (159 s later, B, OPEN=0 identical) -> this row filed 02:10:45Z (D, 198 s after probe2, 623 s after the LANDED note) -> pickup 02:16:47Z (R, 362 s after filing, 985 s after the LANDED note) | D + B + R | the fill20b wave refiled this seat's row 198 s after the confirming probe and picked it up in 362 s; "restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by this filing | the trigger: which clock filed the row (NIC) |
| E14 | Payload intactness | blob `b47ec908` at `b02ee8d` == blob at HEAD (M); `git merge-base --is-ancestor b02ee8d HEAD` exit 0 | M | the lander squashed exactly the pushed bytes and nothing was lost after landing | equality against either builder commit (`ad308ecca962`/`b7fc0e002fd0` unresolvable here, E7) |
| E15 | After-LANDED context (never in this brief's counts) | the batch's other 19 done_at instants (B, allocation list); the next first-parent commit after the batch is the Feed commit `325df53` at 2026-12-13T02:01:05Z (M); HEAD at pickup is `5134f49` (M, 2026-12-13T02:16:05Z committer); scoped landed >= 1098 (cycle249, B) | M + B | the fleet kept filing after the subject landed | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`, recomputed this
run, never inherited): filing (D, 2026-12-13T00:11:19Z) -> pickup (P, 01:17:00Z) = **3941 s
(1h05m41s)**; pickup -> READY (P+B, 01:30:19Z) = **799 s (13m19s)**; READY -> squash (B+M,
01:55:58Z) = **1539 s (25m39s)**; squash -> LANDED note (M+B, 02:00:22Z) = **264 s (4m24s)**;
READY -> LANDED = **1803 s (30m03s)**; filing -> LANDED note = **6543 s (1h49m03s)** — the
filing-to-flip form this seat uses for ages. Pre-squash time is **95.97%** of the row age
(6279 / 6543); dispatch alone is **60.23%**.

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **3941** (1h05m41s) | 60.23% | D + P |
| work: branch created -> READY | **799** (13m19s) | 12.21% | P + B |
| lander queue: READY -> squash | **1539** (25m39s) | 23.52% | B + M |
| flip: squash -> LANDED note | **264** (4m24s) | 4.03% | M + B |
| total: filed -> LANDED | **6543** (1h49m03s) | 100% | D + B |

The row this cut audited in wave239 (itself the wave233 payload's row) aged 4169 s with a
78.89% pre-squash leg and a 4.29% flip. This row's age is **1.57x** that (6543 / 4169); the
growth sits in dispatch (3941 s vs 701 s, n=1 each, never pooled), not in the flip.

## The tranche-2 batch — 20 squashes in 143 s, 20 done_at in 62 s, flips a queue artifact

Tier M squash stamps read from this clone (`git log --first-parent`) and converted to Z;
tier B `done_at` from this brief's allocation list. The 20 allocated seats are linear
first-parent inside one squash pass (subject `b02ee8d` parent `635a877` = git41, its
predecessor in the pass); 4 further study squashes (git18 `f6cdec5` 01:55:31Z, git27
`7e2b584` 01:55:38Z, git25 `ac9ac38` 01:56:01Z, git28 `78284ee` 01:56:22Z) interleave the
same pass — 24 commits in 143 s total — but their done_at instants are not relayed in this
brief and are never counted here.

| Pos | Seat | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) |
|---:|---|---|---|---|---:|
| 1 | git29 | ec7c516 | 2026-12-13T01:55:24Z | 2026-12-13T02:00:00Z | 276 |
| 2 | git40 | 65a9146 | 2026-12-13T01:55:27Z | 2026-12-13T02:00:02Z | 275 |
| 3 | git32 | b983563 | 2026-12-13T01:55:46Z | 2026-12-13T02:00:11Z | 265 |
| 4 | git47 | bf48b38 | 2026-12-13T01:55:50Z | 2026-12-13T02:00:13Z | 263 |
| 5 | git41 | 635a877 | 2026-12-13T01:55:54Z | 2026-12-13T02:00:19Z | 265 |
| **6** | **git43 (this seat)** | **b02ee8d** | **2026-12-13T01:55:58Z** | **2026-12-13T02:00:22Z** | **264** |
| 7 | git50 | 9d0f569 | 2026-12-13T01:56:13Z | 2026-12-13T02:00:27Z | 254 |
| 8 | git39 | 9ed04fc | 2026-12-13T01:56:30Z | 2026-12-13T02:00:33Z | 243 |
| 9 | git31 | a9bff7d | 2026-12-13T01:56:34Z | 2026-12-13T02:00:35Z | 241 |
| 10 | git36 | d699012 | 2026-12-13T01:56:49Z | 2026-12-13T02:00:38Z | 229 |
| 11 | git45 | e5cc6b3 | 2026-12-13T01:57:06Z | 2026-12-13T02:00:40Z | 214 |
| 12 | git46 | def99f1 | 2026-12-13T01:57:11Z | 2026-12-13T02:00:43Z | 212 |
| 13 | git34 | 0812e98 | 2026-12-13T01:57:16Z | 2026-12-13T02:00:45Z | 209 |
| 14 | git37 | 8833b6d | 2026-12-13T01:57:21Z | 2026-12-13T02:00:48Z | 207 |
| 15 | git48 | 1bf5814 | 2026-12-13T01:57:24Z | 2026-12-13T02:00:51Z | 207 |
| 16 | git38 | 95b3f32 | 2026-12-13T01:57:28Z | 2026-12-13T02:00:53Z | 205 |
| 17 | git44 | 828c859 | 2026-12-13T01:57:32Z | 2026-12-13T02:00:55Z | 203 |
| 18 | git6 | e3047f9 | 2026-12-13T01:57:36Z | 2026-12-13T02:00:58Z | 202 |
| 19 | git7 | 7f81077 | 2026-12-13T01:57:43Z | 2026-12-13T02:01:00Z | 197 |
| 20 | git3 | 2f0206f | 2026-12-13T01:57:47Z | 2026-12-13T02:01:02Z | 195 |

Group numbers, recomputed this run: squash span **143 s** (01:55:24Z -> 01:57:47Z),
inter-squash gaps 3/19/4/4/4/15/17/4/15/17/5/5/5/3/4/4/4/7/4 s; done_at span **62 s**
(02:00:00Z -> 02:01:02Z), inter-done gaps 2/9/2/6/3/5/6/2/3/2/3/2/3/3/2/2/3/2/2 s in the
same order as the squashes; flip lags **276 down to 195 s**, mean **231.3 s** (n=20, tier
M+B), descending purely by queue position. The subject's 264 s is position #6 of 20, not a
trend point.

## Findings

**F1 — READY->LANDED is a point this cut because the fill20b allocation relays the READY
second + sha for git43 — the wave239 winner lesson applied.** Wave239's allocation carried
no READY second for this seat, forcing the band (179 s, 3468 s]; this brief's line
"SEEN+READY in todo 01:30:19Z sha ad308ecca962" (B) closes E5, and the point 1803 s splits
queue 1539 s / flip 264 s (E12). The mechanism is unchanged in code (`notes_of` drops `at`,
`burst/supervisor.py:102-106`): a relayed second is the only form in which the clone can
ever recover it, so the relay is load-bearing, not decoration.

**F2 — The queue leg dominates the point: READY->squash 1539 s is 85.4% of READY->LANDED.**
The flip (264 s) is the smallest leg after work. Any READY->LANDED comparison that does not
split at the squash credits the lander's batch queue (F3) to the row or the flip; this
cut's split is the first for this seat where both sub-legs are pointed (B+M) rather than
banded around a NIC READY.

**F3 — The tranche-2 flips (276 -> 195 s, mean 231.3 s, n=20) are a batch artifact, not a
lander-speed series — the wave239 pattern at 4x scale.** Twenty squashes inside 143 s and
twenty done_at inside 62 s, in identical order, with inter-done gaps of 2-9 s — sequential
note posting after a batched squash pass. Early squashes necessarily wait longer for their
note. The subject's 264 s at position #6 is queue position, never a trend point; the
wave239 flips (249/244/204/179/142 s) are quoted for comparison, never pooled.

**F4 — The retention window is per-branch; this cut's branch is already dead by <= 1113 s
after its LANDED note.** At the close 2026-12-13T02:18:55Z freeze the audited branch has 0
refs, both builder objects are unresolvable, `fsck` is empty (M, E7): dead by **<= 1377 s**
after its squash (01:55:58Z) and by **<= 1113 s** after done (02:00:22Z). Prior cuts bound
the same quantity at <= 4735 s / <= 2912 s after LANDED from later freezes; the bound
tightens with freeze proximity, so no fixed timer is ever claimed — each cut states its own.

**F5 — First-try in the FIX sense, with a NIC push-count upper bound and >= 2 builder
commits.** Exactly one landing squash names the row and this brief relays no FIX for git43,
so the bounded negative holds (E10). The payload's own READY paragraph proves the
two-commit pre-push shape (first-added + restating, P/B): builder commits >= 2, pushes >= 1
by the push path, upper bound NIC (E6). "First-try" here means no FIX round, not one commit.

**F6 — The audited payload applied the wave233 lesson again: its CHECK output is filled at
the landed blob.** Blob `b47ec908` at `b02ee8d` == blob at HEAD (M) carries the filled
`## CHECK output` section and READY paragraph of `studies/git43-wave239-landing-1212.md`.
What does not survive is either builder object (E7): self-contained-before-first-push closed
the CHECK half for the second consecutive cut; the shas remain externally held (relayed B/P).

**F7 — The refill filed fast and picked up fast this cut; the slow leg was the audited
row's own dispatch.** LANDED 02:00:22Z -> probes 02:04:48Z/02:07:27Z (159 s apart, OPEN=0
identical, B) -> filed 02:10:45Z (198 s after probe2, D) -> pickup 02:16:47Z (362 s after
filing, R). The audited row's dispatch leg was 3941 s (60.23% of its age, E13 decomposition)
while this refill's is 362 s — n=1 each, never pooled. "Restores open >= 50 and every-seat
>= 1" (Intent, B) is discharged at filing; seat idle time is a pickup queue, measured only
if the split is kept.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20b brief (t_261213021045df6eb3): twenty seats zeroed by done_at 2026-12-13T02:00:00Z-02:01:02Z; leader probes 2026-12-13T02:04:48Z + 02:07:27Z OPEN=0 identical; audited row t_261213001119361d65 done 02:00:22Z SEEN+READY in todo 01:30:19Z sha ad308ecca962 [fill5e]; sibling SEEN+READY/done relays for git29/git31/git32/git34/git36/git37/git38/git39/git40/git41/git44/git45/git46/git47/git48/git50 and SL-PLAN39 git3/git6/git7; scoped landed >= 1098 (cycle249); READY1 pending git5 (READY 01:55:35Z); BURST rows on 404-mirror (fill3g git1/git4/git21) | 2026-12-13 | data (0d) | E4-E5, E9, E11-E13, E15; F1, F7 |
| S2 | Landed squash `b02ee8de4e8864a9441518aa5ee696ef1dcbc3d9` (`git show -s`/`rev-parse`/`merge-base`, this clone): single parent `635a8775`, author == committer = the landing bot, committer `2026-12-12T20:55:58-05:00`, 1 file `studies/git43-wave239-landing-1212.md`, blob `b47ec908` == blob at HEAD, ancestor exit 0 | 2026-12-13T01:55:58Z | tool/git (0d) | E8, E14; F6 |
| S3 | Absence measurements (this clone, read at the 2026-12-13T02:18:55Z freeze): `git for-each-ref` grep for `burst/t_261213001119361d65` -> 0; `git cat-file -t ad308ecca962` -> `fatal: Not a valid object name`; `git cat-file -t b7fc0e002fd0` -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> 0 lines; `git log --all --oneline --grep t_261213001119361d65` -> exactly 1 | 2026-12-13T02:18:55Z | tool (0d) | E6-E7, E10; F4-F5 |
| S4 | Audited payload `studies/git43-wave239-landing-1212.md` (blob `b47ec908`): its pickup quote (branch created 2026-12-13T01:17:00Z, unix 1797124620, at its lines 36-37), its filled `## CHECK output` section and its READY paragraph naming first-added sha `b7fc0e002fd0` (P + M); its wave239 band/flip (flip 179 s, band (179 s, 3468 s]) | 2026-12-13 | tool (0d) | E1-E2, E5-E6, E12; F1, F5-F6 |
| S5 | Push-path code read (this clone, 2026-12-13): the hub claim call (`burst/supervisor.py:90-95`); `notes_of` drops the event `at` (`:102-106`); the push path force-pushes HEAD (`:167-180`, push at `:176`) and on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`, seen at `:537`, ready at `:538`); the row branch is `burst/<rid>` (`:465-480`) | 2026-12-13 | tool (0d) | E3-E5; F1 |
| S6 | Tranche-2 + pass squashes (`git log --first-parent`, this clone, -05:00 converted): the 20 allocated squashes 01:55:24Z-01:57:47Z (batch table) plus interleaved `f6cdec5` git18 01:55:31Z, `7e2b584` git27 01:55:38Z, `ac9ac38` git25 01:56:01Z, `78284ee` git28 01:56:22Z; next commit `325df53` Feed 02:01:05Z; HEAD `5134f49` 02:16:05Z | 2026-12-13 | tool/git (0d) | E11, E15; F3; batch table |
| S7 | Prior audits for the point/band/flip/retention series (landed payloads in this clone): `studies/git43-wave239-landing-1212.md` (READY->LANDED band (179 s, 3468 s], flip 179 s, dispatch of the audited row 3941 s, retention dead by 4735 s after LANDED) and `studies/git43-wave233-landing-1212.md` (READY->LANDED point 828 s; flip 143 s; retention dead by 2912 s after LANDED) | 2026-12-12 | tool (0d) | E12-E13; F1, F4, F7 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E13; age decomposition |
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
| **1** | **Split every READY->LANDED point at the squash into lander-queue + flip, and never rank flips without the split.** This cut's point 1803 s is queue 1539 s (85.4%) + flip 264 s (F2); the batch flips descend 276->195 s purely by queue position (F3). One rule: a READY->LANDED value is quoted as its two sub-legs or not at all. Check that keeps it: a landing study whose latency table lacks the squash split fails its own evidence table the day it is read. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Keep relaying the READY at/by/sha for every allocated seat — it is now proven, so make it a template invariant, not a favour.** Wave239's missing relay forced a 3289 s-wide band; this brief's relay (01:30:19Z, sha ad308ecca962) recovered the point (F1). The carrier drops `at` (`burst/supervisor.py:102-106`), so the relay is the only recovery path. | 4 | 5 | 5 | 4 | 3 | **21** |
| 3 | **Report a batch's flips as a batch — squash span, done span, inter-gaps, order — never as a pooled series.** Tranche-2: squashes in 143 s, notes in 62 s at 2-9 s gaps, flips descending 276->195 s by position (F3). A flip lag is quoted with its batch position or not at all. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Split the refill leg at filing AND at pickup: probe->filed fast (198 s), filed->pickup is the variable leg (362 s this refill vs 3941 s for the audited row).** n=1 each, never pooled (F7). "Restores every-seat >= 1" is discharged at filing; seat idle time is a pickup queue, measured only if the split is kept. | 4 | 3 | 4 | 4 | 4 | **19** |
| 5 | **State the retention window per branch with its freeze instant, never pooled into one number.** This branch dead by <= 1113 s after LANDED at the close 02:18:55Z freeze; prior cuts bound 4735 s / 2912 s from later freezes (F4). Each landing study states its own bound beside its point. | 2 | 4 | 5 | 5 | 4 | **20** |

**Winner: lesson 1 first — split READY->LANDED at the squash (queue + flip) on every landing
study.** First executable step: (a) the next landing study for this seat quotes READY, squash
and LANDED instants as three separate columns (this file's E12 is the shape); (b) a pooled
flip mean over a batch is published only beside its squash span, done span and position
table (this file's batch table); (c) lessons 2-5 are reporting rules on the next landing
studies, no code and no new rule on the lander — a request to the lander owner belongs on the
next burst code row as a DECIDED line, never as a repeated note ask.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill20b brief, cited at its 2026-12-13T02:07:27Z probe and never
re-measured: READY1 pending — git5 (READY 01:55:35Z, sole tranche-2 remainder at checker
close); BURST rows claimed on 404-mirror (fill3g seats git1/git4/git21 + fill20 mirrors
arriving; a claimed row whose brief shows 404 waits for BRIEF-MIRROR) rather than rebuilding
the brief; scoped landed >= 1098 (cycle249). None of these is this row's work and none is
re-counted here.

## Risks

- Hub instants (the done_at 02:00:22Z, both probes, the SEEN+READY relay, other-open-rows,
  scoped landed) are brief-relayed, not read from a live board this run.
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits that
  proxy.
- The audited pickup (2026-12-13T01:17:00Z) is P-quoted from the landed payload's reflog
  note; if that file were not in-clone, the claim leg would be NIC.
- The push-count upper bound and both builder objects' committer seconds are NIC/destroyed
  (E6-E7), so "first-try" is a bounded negative, not a count.
- n=20 for the batch flip mean and n=1 each for the two dispatch legs; none is pooled with
  prior cuts' n as a trend.
- The retention bound (<= 1113 s) rests on one freeze instant for this branch; the delete
  instant and the deleter are NIC.
- The pre-existing harness edit to `opencode.json` (present at the freeze before this row's
  first edit) is not this row's work and is left unstaged; `git status --porcelain` after
  this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git43-wave249-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave249-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git43-wave249-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- **G0 stand-down (Done-when 0):** `test -e studies/git43-wave249-landing-1212.md` ->
  absent before this file was written; `ls studies/*wave249*` -> no matches;
  `git log --all --oneline -- studies/git43-wave249-landing-1212.md | wc -l` -> `0`. PASS —
  nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git43-wave249-landing-1212.md` -> `66`. PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git43-wave249-landing-1212.md` -> `studies/git43-wave249-landing-1212.md:
  dated=17 oldest=2026-12-10 reference=2026-12-13`, exit `0`, no STALE line. PASS.
- **G3 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (measured on this working tree with this file present). PASS.
- **G4 git status (Done-when 2):** `git status --porcelain` -> ` M opencode.json` (the
  pre-existing harness session edit, present before this row's first edit and left unstaged
  per the seat precedent) plus `?? studies/git43-wave249-landing-1212.md`, which is the only
  file this row adds or commits. PASS.

Measured on this working tree and pasted verbatim; the restating commit on this row adds
the first-added sha to the READY note.

## READY

READY: branch `burst/t_261213021045df6eb3`; first-added sha `5800042604e5` (1 file,
recorded by this restating commit before the first push — the pushed tip is the restating
commit, whose sha12 the push path's READY note records, and the lander rewrites it on
landing). The brief CHECK,
freshness tool and full-suite outputs above go on the row note with the READY, per
Done-when 3.
