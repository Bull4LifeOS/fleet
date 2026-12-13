# git43 wave252 landing 1212: row t_261213021045df6eb3 — the fill15 allocation relays the PREDECESSOR's READY (01:30:19Z, sha ad308ecca962, [fill5e]) which predates this row's filing by 2426 s, so READY->LANDED is a BAND [175, 1628) s not a point -> landed squash 01da13f 2026-12-13T02:41:00Z -> LANDED/done 2026-12-13T02:43:55Z (flip point 175 s): first-try in the FIX sense, batch of 15 squashes in 63 s / 15 done_at in 41 s, this seat squash position 5 of 15

Study date: 2026-12-13
Slug: `git43-wave252-landing-1212` · Seat: git43 · This (fill15) row: t_261213025245938eb0
Audited row: t_261213021045df6eb3 (SL-GOAL fill20b — the row id decodes to its
2026-12-13T02:10:45Z filing; its vehicle was `studies/git43-wave249-landing-1212.md`)
Vehicle landed by the audited row: `studies/git43-wave249-landing-1212.md` (landed squash
`01da13f978eb747356c58ceff97c38962e07e876`, 1 file, blob `579c1c9bb445aa586f7bc835117738dd0ff9af89`
== blob at HEAD, lander-rewritten)

FILES: `studies/git43-wave252-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git43-wave252-landing-1212.md` -> absent at the 2026-12-13T03:03:32Z freeze;
`studies/*wave252*` -> no matches; no row landed this slug first, so nothing is stood down
and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill15 brief t_261213025245938eb0 — its leader probes
  are 2026-12-13T02:47:23Z and 2026-12-13T02:49:52Z with OPEN=0 identical zero-set; its
  allocation for this seat is the audited row done at 2026-12-13T02:43:55Z, relayed as
  "SEEN+READY in todo 01:30:19Z sha ad308ecca962 [fill5e]" — shown in E4/E5 and F1 to be
  the predecessor row's relay, not this row's; the same allocation list carries plausible
  SEEN+READY relays for the other fourteen seats (2026-12-13T02:27:17Z-02:32:09Z) and
  done_at instants for all fifteen seats (2026-12-13T02:43:41Z-02:44:22Z); scoped landed
  >= 1140 (cycle252).
- Repo freeze (tier M): this worktree HEAD is `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`
  (`git log -1`, the git34 squash, last commit of the audited row's batch pass); the
  audited squash `01da13f` is an ancestor of HEAD (`git merge-base --is-ancestor
  01da13f HEAD`, exit 0).
- Wall-clock freeze (tier M, `date -u`): the absence/retention measurements below are read
  at 2026-12-13T03:03:32Z; no bound is smoothed past that named instant.
- Wave252 clocks: audited filing 2026-12-13T02:10:45Z (tier D, row-id decode
  `261213021045`); audited pickup 2026-12-13T02:16:47Z (tier R/P, quoted by the audited
  payload at `studies/git43-wave249-landing-1212.md:39-40`); audited READY instant NIC
  (the fill15 relay for this seat is invalid, E4-E5 — bounded, never pointed); landed
  squash 2026-12-13T02:41:00Z (tier M, committer `2026-12-12T21:41:00-05:00` converted);
  LANDED/done 2026-12-13T02:43:55Z (tier B); probes 2026-12-13T02:47:23Z + 02:49:52Z
  (tier B); this row filed 2026-12-13T02:52:45Z (tier D, row-id decode `261213025245`)
  and picked up 2026-12-13T03:02:05Z (tier R, this worktree's reflog unix 1797130925,
  `reset: moving to HEAD` at HEAD).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`for-each-ref`/`cat-file`/
`fsck`/`merge-base`/`date -u`). **R** = reflog-measured (a local worktree reflog entry;
folded under M, named where it is the only source of an instant). **B** = brief-relayed hub
clock (no live board read is claimed this run; the board is gitignored, so every hub instant
below is B or NIC). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method
validated 2026-12-10). **P** = quoted by a landed payload in this clone. **NIC** = not in
clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit this seat's just-landed row t_261213021045df6eb3 (brief: done 02:43:55Z,
  relayed SEEN+READY in todo 01:30:19Z sha ad308ecca962 [fill5e]): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at, the READY->LANDED latency, first-try or FIX rounds, then >= 5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + note timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave233 -> wave239 -> wave249 -> this cut)
  instead of rebuilding the method. The audited row's payload is
  `studies/git43-wave249-landing-1212.md`, whose winner lesson 1 was the queue/flip split
  and whose lesson 2 was "keep relaying the READY at/by/sha for every allocated seat" —
  this cut tests both: the split closes as flip point 175 s with the queue leg only
  banded, and lesson 2 FAILS for this seat this cut, because the fill15 line for git43
  relays the predecessor row's READY (01:30:19Z / ad308ecca962 / [fill5e], the exact relay
  quoted at `studies/git43-wave249-landing-1212.md:21-24`) 2426 s before this row was even
  filed. This file adds only what is new: (a) the stale-relay detection rule (validate a
  relayed READY against the filing decode and the predecessor's sha before quoting any
  point); (b) the wave252 batch re-measured (15 squashes in 63 s, 15 done_at in 41 s,
  flips 195 -> 172 s, this seat position 5); (c) the retention bound re-bounded at the
  03:03:32Z close freeze (dead by <= 1177 s after done).
- DATA: (a) brief clocks (B): audited row done 2026-12-13T02:43:55Z; fifteen seats zeroed
  by done_at 02:43:41Z-02:44:22Z (allocation list); probes 02:47:23Z + 02:49:52Z OPEN=0
  identical; scoped landed >= 1140 (cycle252); "restores open >= 50 and every-seat >= 1";
  BURST rows claimed/todo on 404-mirror (fill20b/fill3g/fill22 briefs); (b) measured in
  this clone 2026-12-13 (M/R): squash `01da13f` (single parent `f18e120`, committer
  2026-12-12T21:41:00-05:00 = 02:41:00Z, 1 file, blob `579c1c9b` == blob at HEAD, ancestor
  exit 0); exactly 1 squash in `--all` names the row; 0 refs match
  `burst/t_261213021045df6eb3`; `git cat-file -t ad308ecca962` and `-t 5800042604e5` ->
  `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> 0 lines; this
  row's branch created at HEAD `fead2d0` (reflog 03:02:05Z); (c) code read 2026-12-13 (M):
  the claim call posts by/note (`burst/supervisor.py:90-95`); `notes_of` drops the event
  `at` (`:102-106`); the push path force-pushes HEAD (`:167-180`, push at `:176`) and on
  green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then
  `READY <branch> <sha12>` with the sha from `git rev-parse HEAD` (`:530-538`, sha at
  `:532`, seen at `:537`, ready at `:538`); the row branch is `burst/<rid>` (`:465-480`)
  and a 404 brief returns before any worktree is opened (`:469-476`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell,
  the invalid relay proved against the filing decode and marked NIC, never filled from
  siblings; (3) READY->LANDED as a band [175, 1628) s split at the squash (flip point,
  queue band), never pooled with the wave249 point; (4) the 15-seat batch table with lags
  recomputed in stdlib `datetime`; (5) first-try as a bounded negative sharpened by the
  payload's filled CHECK section; (6) findings; (7) >= 5 dated sources; (8) ranked lessons
  with the winner first; (9) brief CHECK, freshness tool and full suite run and pasted
  below; (10) READY note with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at the freeze, is left unstaged per the seat precedent);
  evidence table with row id + timestamps and stated freezes; >= 5 dated sources inside
  their classes; ranked conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` is absent in this clone (measured 2026-12-13: `tools/` holds
  `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the file, as
  in the landed predecessors.

DECIDED (unlazy gates): no separate GATES.md file is kept — Done-when 2 admits only this one
studies file in the committed diff, so the gates live in this file's STUDY/CHECK sections and
are re-run before the READY note; a gates file that must be deleted to pass would prove
nothing.

## Question

This seat (git43) was zeroed by the 02:43:55Z landing of its own fill20b row
t_261213021045df6eb3, one of fifteen seats zeroed in the 02:43:41Z-02:44:22Z wave252 tranche.
What does the row's note chain prove now — claim, SEEN, READY at/by/sha, LANDED note sha/at —
what is the READY->LANDED latency this cut, was the row first-try, and what should the fleet
do first so the next wave is measured honestly and the zeroed seat is refilled fast?

Answer in its own terms: the chain closes on every leg that is relayed validly or
git-provable, and breaks on exactly this seat's READY relay: the fill15 allocation line for
git43 copies the predecessor row's SEEN+READY (01:30:19Z, sha ad308ecca962, [fill5e]) which
predates this row's filing (02:10:45Z, D) by 2426 s, so it cannot be this row's READY and the
READY instant is NIC. READY->LANDED is therefore a band [175, 1628) s (width 1453 s), of
which the flip (squash 02:41:00Z, M -> LANDED note 02:43:55Z, B) is a point 175 s and the
queue leg is the whole band. The squash half is git-provable (`01da13f`, blob `579c1c9b`
intact at HEAD, ancestor exit 0); the payload at that blob has its CHECK output filled —
the wave233 lesson applied a third cut running — while both builder shas it names or that
this brief relays for the seat (`5800042604e5` P, `ad308ecca962` B-predecessor) are destroyed
in this clone. The row was first-try in the FIX sense (exactly one squash names it, no FIX
relayed). The one rule that decides what to do first: validate every relayed READY against
the row's filing decode before quoting it — a READY instant at or before filing, or a sha
belonging to the seat's predecessor row, is a stale relay and demotes the latency to a band.

## Evidence table — audited row t_261213021045df6eb3

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:10:45Z (row-id digits `261213021045`; the landed payload states the same decode) | D + P | the row existed from that instant, 2426 s after the relayed "READY" instant in E4 | when git43 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_261213021045df6eb3` created at 2026-12-13T02:16:47Z, quoted by the landed payload `studies/git43-wave249-landing-1212.md:39-40`; the branch form `burst/<rid>` matches the code (`burst/supervisor.py:465-480`) | P/R quoted | the burst claimed the row and opened the seat by 02:16:47Z, 362 s after filing | the hub claim note's own second (NIC — the board is gitignored and no live read is claimed) |
| E3 | Claim note (BURST-404 leg) | posted by the hub claim call (`burst/supervisor.py:90-95`); an unreadable brief returns `nobrief` before any worktree opens (`:469-476`); this row's brief was readable, so no 404-mirror wait applied to it; the 404-mirror state at this brief's freeze belongs to other rows (Other open rows) | M (code) + NIC (instance) | the claim carrier exists, is machine-written, and the brief-readable path is the one this row took | the claim note's second and text |
| E4 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the fill15 allocation relays "SEEN+READY in todo 01:30:19Z sha ad308ecca962 [fill5e]" for git43 (B) — but 01:30:19Z is 2426 s BEFORE this row's filing (E1, D) and is verbatim the predecessor row t_261213001119361d65's relay (`studies/git43-wave249-landing-1212.md:21-24,35-36`) | M (code) + B (invalid for this row) | the SEEN carrier exists and is machine-written; the fill15 git43 relay is a stale predecessor copy, proved, not suspected | this row's SEEN instant, tail text, agent seconds and model (NIC) |
| E5 | READY at / by / sha | by = the push path (machine, M code), sha form = `READY <branch> <sha12>` (`burst/supervisor.py:538`, sha from `git rev-parse HEAD` at `:532`); at = NIC for this row (E4 relay invalid); first-added sha = `5800042604e5` (P, the payload's READY paragraph); relayed sha `ad308ecca962` (B) is the predecessor row's restating tip, not this row's; bounded: pickup 02:16:47Z (P) < READY <= squash 02:41:00Z (M) | M (code) + P (first-added sha) + B (predecessor sha, invalid here) | the row reached READY on the path the code names, carrying at least the first-added sha; the READY second is recoverable only as the E12 band | the READY second itself, and the restating tip's sha12 (NIC) |
| E6 | Builder commits / push count | the landed blob `579c1c9b` is the pushed bytes (M); builder commits >= 2 inferred from P (first-added + restating commit per the payload's own READY paragraph) with the upper bound NIC; push count >= 1 inferred from the single push-path push (`burst/supervisor.py:176,530-538`) with the upper bound NIC; the payload's CHECK output section IS filled at the landed blob (M == HEAD blob) | M + P + NIC | at least two builder commits and one push carried the squashed bytes; the readiness half inside the payload survived landing | any push after the first, any amend instant, either builder object's committer second |
| E7 | Destroyed legs | 0 refs match `burst/t_261213021045df6eb3` (`git for-each-ref`, measured 2026-12-13T03:03:32Z); `git cat-file -t ad308ecca962` -> `fatal: Not a valid object name`; `git cat-file -t 5800042604e5` -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> 0 lines | M | every repo-side copy of the predecessor sha, this row's first-added commit and the branch was destroyed between the READY and this freeze | the delete instant and the deleter (NIC); the retention window's exact width (bounded in F4, not pointed) |
| E8 | Landed squash (LANDED sha) | `01da13f978eb747356c58ceff97c38962e07e876`, single parent `f18e120a` (git37), author == committer = the landing bot, committer `2026-12-12T21:41:00-05:00` = 2026-12-13T02:41:00Z, 1 file `studies/git43-wave249-landing-1212.md`, blob `579c1c9bb445aa586f7bc835117738dd0ff9af89` == blob at HEAD, `git merge-base --is-ancestor 01da13f HEAD` exit 0 | M | the row's payload, identity and single file; the lander rewrote the pushed tip (no kept branch, E7) | the builder head: the commit is lander-rewritten |
| E9 | LANDED note | sha `01da13f` (M for the sha), at 2026-12-13T02:43:55Z (B, allocation `done`) | B + M | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_261213021045df6eb3` -> 1, `01da13f`); this fill15 brief relays no FIX for git43; the payload's two builder commits (first-added + restating, P) are pre-push shape, not a FIX round | M + B | a bounded negative for a lead FIX round on this row | a FIX that produced no note and no new commit would still be invisible |
| E11 | Batch position | #5 of 15 wave252 seats by squash and by done_at (squashes 02:40:26Z-02:41:29Z, tier M; done_at 02:43:41Z-02:44:22Z, tier B — same order); the previous first-parent commit before the pass is `50e7c3a` (git50-wave249, 02:27:00Z, M), 806 s before the first batch squash; HEAD at this freeze is the batch's last squash itself (`fead2d0`, git34), so no post-batch commit exists in this clone yet | M + B | the row sat in a 15-seat batch squashed inside 63 s whose LANDED notes all landed inside 41 s | any hub instant for a post-batch row (none in clone) |
| E12 | READY -> LANDED | BAND [175, 1628) s (width 1453 s): flip squash->LANDED is a POINT 175 s (M+B); queue READY->squash is in [0, 1453) s because READY is NIC between pickup 02:16:47Z (P) and squash 02:41:00Z (M). The wave249 point 1803 s and the wave239 band are quoted only for comparison, never pooled with this band. Sibling context (n=14 valid relays, batch table): READY->LANDED 733-984 s, queue 560-789 s — context only, never imputed to this seat | B + M + P | the latency this cut as a band, split at the squash — the flip sub-leg is pointed, the queue sub-leg carries the whole width | the READY second, hence any point value for queue or total |
| E13 | Refill leg (this row) | seat zeroed 2026-12-13T02:43:55Z (B) -> probe1 02:47:23Z (208 s, B) -> probe2 02:49:52Z (149 s later, B, OPEN=0 identical) -> this row filed 02:52:45Z (D, 173 s after probe2, 530 s after the LANDED note) -> pickup 03:02:05Z (R, 560 s after filing, 1090 s after the LANDED note) | D + B + R | the fill15 wave refiled this seat's row 173 s after the confirming probe and picked it up in 560 s; "restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by this filing | the trigger: which clock filed the row (NIC) |
| E14 | Payload intactness | blob `579c1c9b` at `01da13f` == blob at HEAD (M); `git merge-base --is-ancestor 01da13f HEAD` exit 0 | M | the lander squashed exactly the pushed bytes and nothing was lost after landing | equality against either builder commit (`5800042604e5` unresolvable here, E7) |
| E15 | After-LANDED context (never in this brief's counts) | the batch's other 14 done_at instants (B, allocation list); no first-parent commit after the batch exists in this clone at the freeze (HEAD is the batch's last squash, M); scoped landed >= 1140 (cycle252, B) | M + B | the fleet kept filing after the subject landed | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`, recomputed this
run, never inherited): filing (D, 2026-12-13T02:10:45Z) -> pickup (P, 02:16:47Z) = **362 s
(6m02s)**; pickup -> squash (P+M, 02:41:00Z) = **1453 s (24m13s)** (work + queue combined,
unsplittable this cut because READY is NIC); squash -> LANDED note (M+B, 02:43:55Z) =
**175 s (2m55s)**; READY -> LANDED = **band [175, 1628) s**; filing -> LANDED note =
**1990 s (33m10s)** — the filing-to-flip form this seat uses for ages. Pre-squash time is
**91.21%** of the row age (1815 / 1990); dispatch alone is **18.19%**.

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **362** (6m02s) | 18.19% | D + P |
| work + lander queue: branch created -> squash | **1453** (24m13s) | 73.02% | P + M |
| flip: squash -> LANDED note | **175** (2m55s) | 8.79% | M + B |
| total: filed -> LANDED | **1990** (33m10s) | 100% | D + B |

The row this cut audited in wave249 (itself the wave239 payload's row) aged 6543 s with a
60.23% dispatch leg and a 4.03% flip. This audited row's age is **0.30x** that (1990 / 6543);
the shrink sits in dispatch (362 s vs 3941 s, n=1 each, never pooled), not in the flip
(175 s vs 264 s). The work/queue split inside the 1453 s leg is the one leg this cut
cannot point (E12).

## The wave252 batch — 15 squashes in 63 s, 15 done_at in 41 s, flips a queue artifact

Tier M squash stamps read from this clone (`git log --first-parent`) and converted to Z;
tier B `done_at` and SEEN+READY relays from this brief's allocation list. The 15 allocated
seats are linear first-parent inside one squash pass (subject `01da13f` parent `f18e120`
= git37, its predecessor in the pass).

| Pos | Seat | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | READY relay (B) | queue READY->squash (s) |
|---:|---|---|---|---|---:|---|---:|
| 1 | git32 | 358144a | 2026-12-13T02:40:26Z | 2026-12-13T02:43:41Z | 195 | 2026-12-13T02:27:17Z sha 8051b83c575f | 789 |
| 2 | git40 | b628616 | 2026-12-13T02:40:32Z | 2026-12-13T02:43:45Z | 193 | 2026-12-13T02:27:39Z sha c259aaab0c7e | 773 |
| 3 | git39 | cab2a42 | 2026-12-13T02:40:37Z | 2026-12-13T02:43:50Z | 193 | 2026-12-13T02:28:06Z sha d3836a0ec7c1 | 751 |
| 4 | git37 | f18e120 | 2026-12-13T02:40:46Z | 2026-12-13T02:43:53Z | 187 | 2026-12-13T02:29:14Z | 692 |
| **5** | **git43 (this seat)** | **01da13f** | **2026-12-13T02:41:00Z** | **2026-12-13T02:43:55Z** | **175** | **INVALID: 2026-12-13T01:30:19Z sha ad308ecca962 (predecessor's, E4)** | **NIC (band, E12)** |
| 6 | git31 | fc3c9c8 | 2026-12-13T02:41:06Z | 2026-12-13T02:43:58Z | 172 | 2026-12-13T02:29:48Z | 678 |
| 7 | git41 | 00e2b15 | 2026-12-13T02:41:09Z | 2026-12-13T02:44:01Z | 172 | 2026-12-13T02:30:02Z | 667 |
| 8 | git47 | c1b8516 | 2026-12-13T02:41:11Z | 2026-12-13T02:44:04Z | 173 | 2026-12-13T02:30:03Z | 668 |
| 9 | git38 | 9bb3b6e | 2026-12-13T02:41:13Z | 2026-12-13T02:44:06Z | 173 | 2026-12-13T02:30:09Z | 664 |
| 10 | git44 | 1982a01 | 2026-12-13T02:41:17Z | 2026-12-13T02:44:09Z | 172 | 2026-12-13T02:30:30Z | 647 |
| 11 | git45 | a7c4587 | 2026-12-13T02:41:19Z | 2026-12-13T02:44:11Z | 172 | 2026-12-13T02:30:37Z | 642 |
| 12 | git36 | c4e091a | 2026-12-13T02:41:21Z | 2026-12-13T02:44:14Z | 173 | 2026-12-13T02:30:55Z | 626 |
| 13 | git48 | f6a58f5 | 2026-12-13T02:41:23Z | 2026-12-13T02:44:16Z | 173 | 2026-12-13T02:31:08Z | 615 |
| 14 | git46 | fe98e10 | 2026-12-13T02:41:27Z | 2026-12-13T02:44:20Z | 173 | 2026-12-13T02:31:29Z | 598 |
| 15 | git34 | fead2d0 | 2026-12-13T02:41:29Z | 2026-12-13T02:44:22Z | 173 | 2026-12-13T02:32:09Z | 560 |

Group numbers, recomputed this run: squash span **63 s** (02:40:26Z -> 02:41:29Z),
inter-squash gaps 6/5/9/14/6/3/2/2/4/2/2/2/4/2 s; done_at span **41 s**
(02:43:41Z -> 02:44:22Z), inter-done gaps 4/5/3/2/3/3/3/2/3/2/3/2/4/2 s in the same order
as the squashes; flip lags **195 down to 172 s**, mean **177.9 s** (n=15, tier M+B),
descending by queue position then flattening at 172-173 s once the done notes post in a
tight 2-4 s cadence. The subject's 175 s is position #5 of 15, immediately after the
pass's largest inter-squash gap (14 s before it), not a trend point. For the fourteen
seats with valid relays: READY->LANDED 733-984 s (mean 847.4 s, n=14) and queue
560-789 s (mean 669.3 s) — batch context only; this seat's READY is NIC and no sibling
value is imputed to it.

## Findings

**F1 — The fill15 allocation relay for git43 is a stale predecessor copy, and it is provably
invalid: it predates the audited row's filing by 2426 s.** The relay (01:30:19Z, sha
ad308ecca962, label [fill5e]) is verbatim the predecessor row t_261213001119361d65's
SEEN+READY relay quoted in the wave249 study (`studies/git43-wave249-landing-1212.md:21-24`),
whose filing was 2026-12-13T00:11:19Z (D). This audited row was filed 2026-12-13T02:10:45Z
(D) and picked up 02:16:47Z (P/R): a READY at 01:30:19Z is impossible for it. The other
fourteen seats' relays in the same list are all plausible (02:27:17Z-02:32:09Z, after
their filings), so this is a per-seat copy failure, not a clock failure. The wave249
winner lesson 2 ("keep relaying the READY for every seat — now proven, make it a template
invariant") is therefore NOT yet an invariant: it held for fourteen seats and failed for
the one seat whose predecessor relay was available to copy. The mechanism is unchanged in
code (`notes_of` drops `at`, `burst/supervisor.py:102-106`): a relayed second is the only
form in which the clone can ever recover READY, so a stale relay is worse than a missing
one — a missing relay forces a band, a stale one invites a false point.

**F2 — READY->LANDED this cut is a band [175, 1628) s (width 1453 s), and the flip is the
only pointed sub-leg.** Flip (squash 02:41:00Z M -> done 02:43:55Z B) = 175 s point;
queue = READY->squash in [0, 1453) s because READY is NIC between pickup and squash
(E12). The band width is 8.3x the flip itself, so any point READY->LANDED quoted for
this row would be invented. The wave249 point (1803 s: queue 1539 + flip 264) is quoted
for comparison only, never pooled with this band.

**F3 — The wave252 flips (195 -> 172 s, mean 177.9 s, n=15) are a batch artifact: squashes
in 63 s, notes in 41 s, same order, gaps 2-5 s.** Early squashes necessarily wait longer
for their note; once the note cadence starts (02:43:41Z, 132 s after the last squash),
flips flatten at 172-173 s regardless of position. The subject's 175 s at #5 sits right
after the pass's largest squash gap (14 s, git37 -> git43) — queue position, never a
trend point. The valid-relay siblings' READY->LANDED spread (733-984 s) is almost
entirely their READY spread (02:27:17Z-02:32:09Z) compressed into a 41 s done window —
again position, not lander speed.

**F4 — The retention window is per-branch; this cut's branch is already dead by <= 1177 s
after its LANDED note.** At the 2026-12-13T03:03:32Z freeze the audited branch has 0 refs,
both named builder shas are unresolvable, `fsck` is empty (M, E7): dead by **<= 1352 s**
after its squash (02:41:00Z) and by **<= 1177 s** after done (02:43:55Z). Prior cuts bound
the same quantity at <= 1113 s (wave249, from its 02:18:55Z freeze) and <= 4735 s /
<= 2912 s (wave239/wave233, from later freezes); the bound tightens with freeze proximity,
so no fixed timer is ever claimed — each cut states its own.

**F5 — First-try in the FIX sense, with a NIC push-count upper bound and >= 2 builder
commits.** Exactly one landing squash names the row and this brief relays no FIX for
git43, so the bounded negative holds (E10). The payload's own READY paragraph proves the
two-commit pre-push shape (first-added `5800042604e5` + restating, P): builder commits
>= 2, pushes >= 1 by the push path, upper bound NIC (E6). "First-try" here means no FIX
round, not one commit.

**F6 — The audited payload applied the wave233 lesson a third cut running: its CHECK output
is filled at the landed blob.** Blob `579c1c9b` at `01da13f` == blob at HEAD (M) carries
the filled `## CHECK output` section and READY paragraph of
`studies/git43-wave249-landing-1212.md`. What does not survive is either builder object
(E7): self-contained-before-first-push closed the CHECK half for the third consecutive
cut; the shas remain externally held (relayed B/P) — and this cut shows the B half can
itself go stale (F1).

**F7 — The refill filed fast (173 s after the confirming probe) and picked up slower than
the audited row's dispatch (560 s vs 362 s).** LANDED 02:43:55Z -> probes
02:47:23Z/02:49:52Z (149 s apart, OPEN=0 identical, B) -> filed 02:52:45Z (173 s after
probe2, D) -> pickup 03:02:05Z (560 s after filing, R). The audited row's dispatch leg
was 362 s (E13 decomposition) — n=1 each, never pooled. "Restores open >= 50 and
every-seat >= 1" (Intent, B) is discharged at filing; seat idle time is a pickup queue,
measured only if the split is kept.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15 brief (t_261213025245938eb0): fifteen seats zeroed by done_at 2026-12-13T02:43:41Z-02:44:22Z; leader probes 2026-12-13T02:47:23Z + 02:49:52Z OPEN=0 identical; audited row t_261213021045df6eb3 done 02:43:55Z with the relayed line "SEEN+READY in todo 01:30:19Z sha ad308ecca962 [fill5e]"; sibling SEEN+READY/done relays for git31/git32/git34/git36/git37/git38/git39/git40/git41/git44/git45/git46/git47/git48 (READY 02:27:17Z-02:32:09Z); scoped landed >= 1140 (cycle252); BURST rows claimed/todo on 404-mirror (fill20b/fill3g/fill22) | 2026-12-13 | data (0d) | E4-E5, E9, E11-E13, E15; F1, F3, F7 |
| S2 | Landed squash `01da13f978eb747356c58ceff97c38962e07e876` (`git show -s`/`rev-parse`/`merge-base`, this clone): single parent `f18e120a`, author == committer = the landing bot, committer `2026-12-12T21:41:00-05:00`, 1 file `studies/git43-wave249-landing-1212.md`, blob `579c1c9b` == blob at HEAD, ancestor exit 0 | 2026-12-13T02:41:00Z | tool/git (0d) | E8, E14; F6 |
| S3 | Absence measurements (this clone, read at the 2026-12-13T03:03:32Z freeze): `git for-each-ref` grep for `burst/t_261213021045df6eb3` -> 0; `git cat-file -t ad308ecca962` -> `fatal: Not a valid object name`; `git cat-file -t 5800042604e5` -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> 0 lines; `git log --all --oneline --grep t_261213021045df6eb3` -> exactly 1 | 2026-12-13T03:03:32Z | tool (0d) | E6-E7, E10; F4-F5 |
| S4 | Audited payload `studies/git43-wave249-landing-1212.md` (blob `579c1c9b`): its pickup quote (branch created 2026-12-13T02:16:47Z at its lines 39-40), its predecessor-row relay quote (SEEN+READY 2026-12-13T01:30:19Z sha ad308ecca962 [fill5e] at its lines 21-24 and 35-36), its filled `## CHECK output` section and its READY paragraph naming first-added sha `5800042604e5` (P + M) | 2026-12-13 | tool (0d) | E1-E2, E4-E6; F1, F5-F6 |
| S5 | Push-path code read (this clone, 2026-12-13): the hub claim call (`burst/supervisor.py:90-95`); `notes_of` drops the event `at` (`:102-106`); the push path force-pushes HEAD (`:167-180`, push at `:176`) and on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`, seen at `:537`, ready at `:538`); the row branch is `burst/<rid>` (`:465-480`) and a 404 brief returns before any worktree opens (`:469-476`) | 2026-12-13 | tool (0d) | E3-E5; F1 |
| S6 | Wave252 batch squashes (`git log --first-parent`, this clone, -05:00 converted): the 15 allocated squashes 02:40:26Z-02:41:29Z (batch table); previous first-parent commit `50e7c3a` git50-wave249 at 02:27:00Z; HEAD `fead2d0` (git34, batch's last squash) at 02:41:29Z | 2026-12-13 | tool/git (0d) | E11, E15; F3; batch table |
| S7 | Prior audits for the point/band/flip/retention series (landed payloads in this clone): `studies/git43-wave249-landing-1212.md` (READY->LANDED point 1803 s: queue 1539 s + flip 264 s; dispatch of its audited row 3941 s; retention dead by <= 1113 s after LANDED) and `studies/git43-wave239-landing-1212.md` (READY->LANDED band (179 s, 3468 s], flip 179 s; retention dead by <= 4735 s after LANDED) | 2026-12-13 | tool (0d) | E12-E13; F2, F4, F7 |
| S8 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E4, E13; age decomposition |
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
| **1** | **Validate every relayed READY against the row's filing decode and the seat's predecessor shas before quoting it; a relay at or before filing, or carrying the predecessor's sha/label, is stale and demotes the latency to a band.** Proof this cut: the git43 line (01:30:19Z / ad308ecca962 / [fill5e]) predates this row's filing by 2426 s and is verbatim the predecessor's relay (F1); quoting it would have published a READY->LANDED of 4416 s for a row that lived 1990 s. One check, decidable today from the row id alone: `filed < READY < squash` and `sha != predecessor's sha`. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Split every READY->LANDED at the squash into lander-queue + flip, and never rank flips without the split.** This cut's flip is a point (175 s) while its queue is a 1453 s-wide band (F2); the siblings' queues (560-789 s) dwarf every flip (172-195 s). A READY->LANDED value is quoted as its two sub-legs or, when READY is NIC, as a band with the flip pointed — never as a bare point. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report a batch's flips as a batch — squash span, done span, inter-gaps, order — never as a pooled series.** Wave252: squashes in 63 s, notes in 41 s at 2-5 s gaps, flips 195 -> 172 s flattening at 172-173 s (F3). A flip lag is quoted with its batch position or not at all. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **State the retention window per branch with its freeze instant, never pooled into one number.** This branch dead by <= 1177 s after LANDED at the 03:03:32Z freeze; prior cuts bound <= 1113 s / <= 4735 s from their own freezes (F4). Each landing study states its own bound beside its band. | 2 | 4 | 5 | 5 | 4 | **20** |
| 5 | **Split the refill leg at filing AND at pickup: probe->filed fast (173 s), filed->pickup is the variable leg (560 s this refill vs 362 s for the audited row).** n=1 each, never pooled (F7). "Restores every-seat >= 1" is discharged at filing; seat idle time is a pickup queue, measured only if the split is kept. | 4 | 3 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — validate the relayed READY (filed < READY < squash, sha not the
predecessor's) before any latency is quoted, and stamp each allocated seat's relay
VALID or STALE.** First executable step: (a) the next allocation brief for this fleet
checks each seat's relayed READY instant against that row's filing decode and against the
seat's previous row's sha, and prints STALE beside any line that fails — this cut's git43
line fails both tests; (b) a landing study whose READY relay fails validation quotes a
band (this file's E12 shape), never a point, and never imputes a sibling's READY;
(c) lessons 2-5 are reporting rules on the next landing studies, no code and no new rule
on the lander — a request to the allocation owner to pull each seat's READY from its own
row's notes belongs on the next burst code row as a DECIDED line, never as a repeated
note ask.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill15 brief, cited at its 2026-12-13T02:49:52Z probe and never
re-measured: BURST rows claimed/todo on 404-mirror (fill20b/fill3g/fill22 briefs; a
claimed row whose brief shows 404 waits for BRIEF-MIRROR or a leader slice rather than
rebuilding the brief); scoped landed >= 1140 (cycle252). None of these is this row's
work and none is re-counted here.

## Risks

- Hub instants (the done_at 02:43:55Z, both probes, the SEEN+READY relays, other-open-rows,
  scoped landed) are brief-relayed, not read from a live board this run; the git43 relay
  is shown stale (F1), which is itself proof that a relay can be wrong without being
  flagged — every B instant here inherits that risk except where a git clock brackets it.
- Filing instants rest on the row-id decode (S8); every age and cohort leg inherits that
  proxy.
- The audited pickup (2026-12-13T02:16:47Z) is P-quoted from the landed payload's reflog
  note; if that file were not in-clone, the claim leg and the E12 band's upper bound
  would be NIC.
- The READY instant, push-count upper bound and both builder objects' committer seconds
  are NIC/destroyed (E5-E7), so "first-try" is a bounded negative, not a count.
- n=15 for the batch flip mean and n=14 for the valid-relay queue mean; the subject seat
  is excluded from the latter, not imputed. n=1 each for the two dispatch legs; none is
  pooled with prior cuts' n as a trend.
- The retention bound (<= 1177 s) rests on one freeze instant for this branch; the delete
  instant and the deleter are NIC.
- The pre-existing harness edit to `opencode.json` (present at the freeze before this row's
  first edit) is not this row's work and is left unstaged; `git status --porcelain` after
  this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git43-wave252-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave252-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git43-wave252-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- **G0 stand-down (Done-when 0):** `test -e studies/git43-wave252-landing-1212.md` ->
  absent before this file was written; `studies/*wave252*` -> no matches at the
  2026-12-13T03:03:32Z freeze. PASS — nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git43-wave252-landing-1212.md` -> `61`. PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git43-wave252-landing-1212.md` -> `dated=18 oldest=2026-12-10
  reference=2026-12-13`, exit `0`, no STALE line. PASS.
- **G3 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (measured on this working tree with this file present). PASS.
- **G4 git status (Done-when 2):** `git status --porcelain` -> ` M opencode.json` (the
  pre-existing harness session edit, present before this row's first edit and left unstaged
  per the seat precedent) plus `?? studies/git43-wave252-landing-1212.md`, which is the only
  file this row adds or commits. PASS.

Measured on this working tree and pasted verbatim; the restating commit on this row adds
the first-added sha to the READY note.

## READY

READY: branch `burst/t_261213025245938eb0`; first-added sha `d47788fa46dc` (1 file,
recorded by this restating commit before the first push — the pushed tip is the restating
commit, whose sha12 the push path's READY note records, and the lander rewrites it on
landing. The brief
CHECK, freshness tool and full-suite outputs above go on the row note with the READY, per
Done-when 3.
