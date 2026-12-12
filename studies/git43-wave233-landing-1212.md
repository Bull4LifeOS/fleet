# git43 wave233 landing 1212: row t_2612122044088a3966 — READY in todo 2026-12-12T22:29:05Z (sha 35ae0fd723a2) -> landed squash 84c5360 22:40:30Z -> LANDED note 22:42:53Z: READY->LANDED closed as a POINT value (828 s), the flip tail 143 s, first-try in the FIX sense, and the readiness half survives only in the payload plus the brief relay

Study date: 2026-12-12
Slug: `git43-wave233-landing-1212` · Seat: git43 · This (fill1h) row: t_261212225031b7424f
Audited row: t_2612122044088a3966 (SL-GOAL fill3b, cycle222/233 lineage — the row id decodes to its 2026-12-12T20:44:08Z filing and the same id carried the wave222 study before this cut)
Vehicle landed by the audited row: `studies/git43-wave222-landing-1212.md` (commit
`84c536066dd269e5feb9f8fb5e834cebf7653d57`, 1 file +124 -0, lander-rewritten)

FILES: `studies/git43-wave233-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git43-wave233-landing-1212.md` -> absent; `ls studies/ | grep -c wave233`
-> 0; `git log --all --oneline -- studies/git43-wave233-landing-1212.md | wc -l` -> 0. No
row landed this slug first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill1h brief t_261212225031b7424f — its leader probes
  are 2026-12-12T22:46:11Z and 2026-12-12T22:48:19Z with OPEN=0 for this seat, stable;
  its allocation is the audited row done at 2026-12-12T22:42:53Z with SEEN+READY in todo
  at 2026-12-12T22:29:05Z and sha 35ae0fd723a2 [fill3b]; its other-open-row list is quoted
  at that instant.
- Repo freeze (tier M): this worktree HEAD is `f27405ce0ffab12f67b03ad05c526db8d4cf03e4`
  (`git rev-parse HEAD`, the branch base = origin/main); the audited squash `84c5360` is an
  ancestor of HEAD (`git merge-base --is-ancestor 84c5360 HEAD`, exit 0).
- Wall-clock freezes (tier M, `date -u`): the absence measurements were read at
  2026-12-12T23:31:25Z and re-affirmed at the final freeze before commit; the retention
  bounds below are stated against those named instants, never smoothed.
- Wave-233 clocks: READY 22:29:05Z (tier B, brief); landed squash 22:40:30Z (tier M,
  committer `2026-12-12 17:40:30 -0500` converted); LANDED note 22:42:53Z (tier B);
  probes 22:46:11Z + 22:48:19Z (tier B); this row filed 22:50:31Z (tier D, row-id decode
  `261212225031`) and picked up 23:02:12Z (tier R, this worktree's reflog entry, unix
  1797116532).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`rev-list`/`merge-base`/
numstat/`for-each-ref`/reflog/`cat-file`/`fsck`/`date -u`). **R** = reflog-measured (a
local worktree reflog entry; folded under M, named where it is the only source of an
instant — this row's pickup). **B** = brief-relayed hub clock (no live board read is
claimed this run; the board is gitignored, so every hub instant below is B or NIC). **D**
= row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill7_cohort_completion_1210.py` method note). **P** = quoted by a landed
payload in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit this seat's just-landed row t_2612122044088a3966 (brief: done_at
  2026-12-12T22:42:53Z, SEEN+READY in todo 22:29:05Z, sha 35ae0fd723a2, fill3b): its note
  chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at, the READY->LANDED latency, first-try or FIX rounds,
  then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite row ids +
  note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The audited
  row's payload is `studies/git43-wave222-landing-1212.md` (2026-12-12), which fixed the
  flush-tail form (squash clock -> LANDED note), the tier key, the decode and the seat's
  chain form; the sibling fill3b audit `studies/git23-wave222-landing-1212.md` (2026-12-12)
  fixed the band form for READY->LANDED and the retention window. This file adds only what
  is new: (a) the READY second is relayed this cut (`SEEN+READY in todo 22:29:05Z`), so
  READY->LANDED closes as a POINT value (828 s) instead of the band the last cuts had to
  publish; (b) the landed payload proves the lander squashed before the row's own
  restating commit — its CHECK output section is empty and its READY note carries no sha
  at blob `64ad7576` — and the pushed sha's object is destroyed (`cat-file` fatal, `fsck`
  empty), so the readiness half outside the payload + relay is gone; (c) the drain group
  around the subject is re-measured at this clone (4 commits in a 22 s window, mixed
  class); (d) the retention window is re-bounded per branch this cut.
- DATA: (a) brief clocks (B): audited row done 22:42:53Z; SEEN+READY in todo 22:29:05Z sha
  35ae0fd723a2; probes 22:46:11Z + 22:48:19Z OPEN=0 stable; scoped landed >= 1006
  (cycle233); "restores open >= 50 and every-seat >= 1"; each study sized 15-60 min;
  studyreq row t_261212223932036a8f claimed BURST-404 pre-mirror (mirror pending); BURST
  rows claimed on 404-mirror (fill10/13/11/3d/fill5d); (b) measured in this clone
  2026-12-12 (M/R): squash `84c5360` (single parent `8573703`, child `fa9db85`, author ==
  committer = the landing bot, committer 22:40:30Z, 1 file +124 -0, blob `64ad7576` ==
  blob at HEAD, ancestor exit 0); exactly 1 squash in `--all` names the row; 0 refs match
  `burst/t_2612122044088a3966` (local and origin); `git cat-file -t 35ae0fd723a2` ->
  `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> empty; the
  row's worktree absent from the 10 active siblings in `burst_work/`; no `burst_out/` on
  this runner; this row's branch created from origin/main@`f27405c` at 23:02:12Z; (c) code
  read 2026-12-12 (M): the push path force-pushes HEAD (`burst/supervisor.py:167-180`) and
  on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then
  `READY <branch> <sha12>` with the sha from `git rev-parse HEAD` (`:530-538`, sha at
  `:532`); the claim call posts by/note (`:93-95`); `notes_of` drops the event `at`
  (`:102-106`); one parser/writer for the note kinds (`superleader/ready_note.py:48,107`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell,
  the chain legs named and the destroyed legs marked NIC; (3) READY->LANDED as the point
  828 s with its two legs split (post-READY queue 685 s, flip 143 s); (4) the drain group
  table with lags recomputed in stdlib `datetime`; (5) first-try as a bounded negative
  sharpened by the payload's own unfinished READY paragraph; (6) findings; (7) >= 5 dated
  sources; (8) ranked lessons with the winner first; (9) brief CHECK, freshness tool and
  full suite run and pasted below; (10) READY note with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at the freeze, carries the apiKey as `{env:OC_KEY}` with no
  secret literal and is left unstaged per the seat precedent
  `studies/git23-wave222-landing-1212.md`); evidence table with row id + timestamps and
  stated freezes; >= 5 dated sources inside their classes; ranked conclusion with a named
  first step; brief CHECK >= 5; suite green. `tools/test_study_door.py` is absent in this
  clone (measured: `tools/` holds `study_freshness_check.py` only), so FIRST-GO is
  discharged by this note in the file, as in the landed predecessors.

## Question

This seat (git43) was zeroed by the 22:42Z landing of its own fill3b row
t_2612122044088a3966. What does the row's note chain prove now — claim, SEEN, READY at/by/sha,
LANDED note sha/at — what is the READY->LANDED latency this cut, was the row first-try, and
what should the fleet do first so the next wave is measured honestly and the zeroed seat is
refilled fast?

Answer in its own terms: the chain closes end-to-end for the first time in this seat's
audit lineage with a POINT READY->LANDED of 828 s (READY 22:29:05Z tier B -> LANDED
22:42:53Z tier B), because the brief's todo-lane relay carries the READY second the last
cuts had to mark NIC; the squash half is git-provable (`84c5360`, blob `64ad7576` intact at
HEAD, ancestor exit 0) while the pushed sha `35ae0fd723a2` is a relayed string whose object
is destroyed; the row was first-try in the FIX sense (exactly one squash names it, no FIX
relayed) with a push count of >= 1 and a NIC upper bound, because the lander squashed
inside the row's own 685 s post-READY queue before the restating commit the payload
promised. The one rule that decides what to do first: make the payload self-contained
before the first push, because the lander can squash between the READY push and any later
commit, and after the squash the readiness half exists only in the payload and the relay.

## Evidence table — audited row t_2612122044088a3966

| # | Chain step | Value / instant (2026-12-12, UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T20:44:08Z (row-id digits `261212204408`; the landed payload states the same decode) | D + P | the row existed from that instant | when git43 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_2612122044088a3966` created from origin/main at 20:46:54Z; quoted by the landed payload `studies/git45-wave216-landing-1212.md` (its reflog note listing this row's worktree at 20:46:54Z among ten siblings inside 20:46:44Z-20:47:29Z) | P | the burst claimed the row and opened the seat by 20:46:54Z, 166 s after filing; the branch form `burst/<rid>` matches the code (`burst/supervisor.py:467,480`) | the hub claim note's own second (NIC — the board is gitignored and no live read is claimed); anything re-measurable — the branch is absent at freeze (E7) |
| E3 | Claim note (BURST-404 leg) | posted by the hub claim call (`burst/supervisor.py:93-95`); this row's brief was readable, so no 404-mirror wait applied to it; the mirror-404 state at this brief's freeze belongs to other rows (Other open rows) | M (code) + NIC (instance) | the claim carrier exists and is machine-written | the claim note's second and text |
| E4 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the brief relays "SEEN+READY in todo 22:29:05Z" | M (code) + B (instant) | the SEEN carrier exists, is machine-written, and shares the 22:29:05Z instant with the READY | the pytest tail itself, the agent seconds and the model (NIC) |
| E5 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:532`; one writer in `superleader/ready_note.py:48,107`); at 2026-12-12T22:29:05Z, in the todo lane; sha 35ae0fd723a2 | M (code) + B (at/by/sha) | the row reached READY at 22:29:05Z carrying sha 35ae0fd723a2, and the note lands in the todo (ready) lane | the READY note's hub-side full text; the pushed tip after the first push (NIC — its object is absent, E7) |
| E6 | Builder commits / push count | the landed blob `64ad7576` (+124 -0) is the pushed tip's bytes (M); push count >= 1 inferred from B (the READY push) with the upper bound NIC; the payload's own READY paragraph promised a restating commit that never came (M — the landed file has no sha there) | M + B + NIC | at least one push carried the squashed bytes; the row ended at its first push | any second push, any amend instant, any sha after 35ae0fd723a2 (NIC) |
| E7 | Destroyed legs | 0 refs match `burst/t_2612122044088a3966` in `refs/heads` and `refs/remotes/origin` (`git for-each-ref` grep, exit 1 on both); `git cat-file -t 35ae0fd723a2` -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> empty; the worktree is absent from the 10 active siblings in `burst_work/`; no `burst_out/` on this runner | M | every repo-side copy of the readiness half (branch, reflog, objects, worktree, transcript) was destroyed between the READY and this freeze | the delete instant and the deleter (NIC); the retention window's exact width (bounded in F4, not pointed) |
| E8 | Landed squash (LANDED sha) | `84c536066dd269e5feb9f8fb5e834cebf7653d57`, single parent `8573703`, child `fa9db85`, author == committer = the landing bot, committer `2026-12-12 17:40:30 -0500` = 22:40:30Z, 1 file `studies/git43-wave222-landing-1212.md` +124 -0, blob `64ad7576f7589aaef8990df365c1daa2b00f6a61` == blob at HEAD, `git merge-base --is-ancestor 84c5360 HEAD` exit 0 | M | the row's payload, identity and single file; the lander rewrote the pushed tip (no kept branch, E7) | the builder head: the commit is lander-rewritten |
| E9 | LANDED note | sha `84c5360` (M for the sha), at 2026-12-12T22:42:53Z (B) | B + M | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_2612122044088a3966` -> 1); this fill1h brief relays no FIX for git43; the FIX round-1 with recovery READY 20:15:57Z relayed in the wave222 audit belonged to row t_26121217005717e83b and is not attributed here | M + B | a bounded negative for a lead FIX round on this row | a FIX that produced no note and no new commit would still be invisible |
| E11 | Batch position | #2 of 4 in the 22:40:23Z-22:40:45Z squash group (`8573703` git21 fill7 22:40:23Z, subject 22:40:30Z, `fa9db85` SL-PLAN round 38 22:40:36Z, `a4ac50a` git23 fill3b 22:40:45Z); #1 of 2 fill3b studies in the group; group span 22 s; gap from the previous landing `d419ab7` (22:26:07Z) 856 s; gap to the feed `a5f860d` (22:45:59Z) 314 s | M + B | the row sat in a mixed-class 4-commit group squashed inside 22 s | why the group mixed classes (NIC — no pass rule in this clone) |
| E12 | READY -> LANDED | POINT 828 s (13m48s): 22:42:53Z - 22:29:05Z = 685 s post-READY queue (22:29:05Z -> 22:40:30Z squash, M+B) + 143 s flip tail (22:40:30Z -> 22:42:53Z, M+B); sanity: the READY cannot precede the pickup 20:46:54Z (P), and 828 s << 6131 s pickup->READY | B + M | the latency's point value this cut — the band form the last cuts needed is not required | the READY note's hub-side text (NIC); the push count upper bound (E6) |
| E13 | Refill leg (this row) | seat zeroed 22:42:53Z (B) -> probe1 22:46:11Z (198 s, B) -> probe2 22:48:19Z (128 s, B, OPEN=0 stable) -> this row filed 22:50:31Z (D, 132 s after probe2, 458 s after the LANDED note) -> pickup 23:02:12Z (R, 701 s after filing, 1159 s after the LANDED note) | D + B + R | the fill1h wave refiled this seat's row 132 s after the confirming probe; "restores open >= 50 and every-seat >= 1" (Intent, B) | the trigger: which clock filed the row (NIC) |
| E14 | Payload intactness | blob `64ad7576` at `84c5360` == blob at HEAD; `git diff 84c5360 HEAD -- studies/git43-wave222-landing-1212.md` = 0 lines; `git merge-base --is-ancestor 84c5360 HEAD` exit 0 | M | the lander squashed exactly the pushed tip's bytes and nothing was lost after landing | equality against any earlier push (`35ae0fd723a2` is not resolvable in this clone, E7) |
| E15 | After-LANDED context (never in this brief's counts) | three more landings in-clone before this row's pickup: `fa9db85` SL-PLAN round 38 (22:40:36Z), `a5f860d` feed (22:45:59Z), `c0fb56a` git28 fill7 (22:55:42Z), `f27405c` git34 fill19 (22:56:21Z, this row's branch base); scoped landed >= 1006 (cycle233, B) | M + B | the fleet kept draining after the subject landed | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`, recomputed this
run, never inherited): filing (D, 20:44:08Z) -> pickup (P, 20:46:54Z) = **166 s
(2m46s)**; pickup -> READY (B, 22:29:05Z) = **6131 s (1h42m11s)**; READY -> squash (M,
22:40:30Z) = **685 s (11m25s)**; squash -> LANDED note (M+B, 22:42:53Z) = **143 s
(2m23s)**; READY -> LANDED = **828 s (13m48s)**; filing -> LANDED note = **7125 s
(1h58m45s)** — the filing-to-flip form this seat uses for ages. Pre-READY time is
**88.38%** of the row age (6297 / 7125). The published band form of the last cuts
([151 s, 3377 s] in wave222; [194 s, 1201 s] in wave216) is not needed this cut and is
quoted only for comparison, never averaged with the point.

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **166** (2m46s) | 2.33% | D + P |
| work + queue (pre-READY): branch created -> READY | **6131** (1h42m11s) | 86.05% | P + B |
| post-READY queue: READY -> squash | **685** (11m25s) | 9.61% | B + M |
| flip: squash -> LANDED note | **143** (2m23s) | 2.01% | M + B |
| total: filed -> LANDED | **7125** (1h58m45s) | 100% | D + B |

The last audited row (wave222, t_2612122044042aea09) aged 3467 s with 93.0% work+queue
and a 4.4% flip. This row's age is **2.05x** that; its flip leg is 2.01% of the age, so
the flip tail is not where the age sits — the pre-READY leg is 86.05% and the post-READY
queue 9.61%.

## The drain group — 4 commits in 22 s, mixed class, one file each

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` from this
brief; tier D filing from row-id digits. The group is linear:
`git rev-list --first-parent 8573703^..HEAD` walks the whole post-group history; the group
itself is the 4 commits `8573703` .. `a4ac50a`, each exactly one file, all ancestors of
HEAD; the parent of `8573703` is `d419ab7` (git44-wave216, 22:26:07Z), so no feed commit
sits inside the group.

| Pos | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | row age (s) |
|---:|---|---|---|---|---|---|---:|---|
| 1 | git21 | study fill7 | t_261212184913188425 | 8573703 | 22:40:23 | not relayed | n/p | n/p |
| **2** | **git43 (this seat)** | **study fill3b** | **t_2612122044088a3966** | **84c5360** | **22:40:30** | **22:42:53** | **143** | **7125 (1h58m45s)** |
| 3 | git1 | plan round 38 | t_261212174538e8ca19 | fa9db85 | 22:40:36 | not relayed | n/p | n/p |
| 4 | git23 | study fill3b | t_2612122044042aea09 | a4ac50a | 22:40:45 | not relayed | n/p | n/p |

Group numbers, recomputed this run: group span **22 s** (22:40:23Z -> 22:40:45Z),
inter-squash gaps 7 / 6 / 9 s; gap from the previous landing (`d419ab7`, 22:26:07Z)
**856 s**; gap to the feed `a5f860d` (22:45:59Z) **314 s**; payload mix (M): **3 study-file
additions** (+124, the subject; +241, git21; +416, git23) and **1 plan row** — **3 of 4 =
75.0% study-class** in the group. Only the subject's `done_at` is relayed in this brief, so
the group's flip-lag series is n=1 and no pooled lag is reported here.

## Findings

**F1 — The note chain closes with a POINT READY->LANDED, because the relay carries the
READY second this cut.** Claim (pickup 20:46:54Z, P), SEEN+READY in todo 22:29:05Z with sha
35ae0fd723a2 (B), landed squash 84c5360 at 22:40:30Z (M), LANDED note at 22:42:53Z (B):
every leg has a timestamp, so READY->LANDED is **828 s**, not a band. The last two cuts
had to publish bands ([151 s, 3377 s]; [194 s, 1201 s]) with the READY second NIC,
because `notes_of` drops the event `at` (`burst/supervisor.py:102-106`). The point is a
relay, not a board read — but it is a number, and it sits above the wave222 band's 151 s
mechanism floor and inside its 3377 s pickup ceiling.

**F2 — The lander squashed inside the row's own 685 s post-READY queue, before the
restating commit the payload promised.** The landed payload's READY paragraph reads "sha —
first-added sha recorded here by the restating commit" and its `## CHECK output` section is
empty at blob `64ad7576` (M, == the blob at HEAD); the restating commit never came. The
pushed sha 35ae0fd723a2 survives only as the brief's relayed string; its object is
destroyed (`cat-file` fatal, `fsck` empty, E7). So a row that plans to record its
readiness half in a later commit loses it whenever the lander's queue is shorter than the
row's next edit.

**F3 — READY->LANDED decomposes 685 s post-READY queue (82.7%) + 143 s flip (17.3%); the
flip tail stays flat and is not where the age sits.** The 143 s tail sits inside the
wave222 cohort band 135-155 s (mean 147.0 s, n=3) and below the wave216 mean 188.47 s
(n=19), cumulative n=4 — still too small for a trend claim. The flip leg is 2.01% of the
7125 s age; the pre-READY leg is 86.05%. Effort on the flip tail buys at most 17.3% of the
READY->LANDED span; the post-READY queue is the larger, unmeasured-anywhere-else leg.

**F4 — The retention window is per-branch, not a timer; this cut deletes inside ~49
minutes.** The audited row's branch is absent at the 23:31:25Z freeze: dead by **3055 s**
after its squash (22:40:30Z) and by **2912 s** after its LANDED note (22:42:53Z). The
prior cut's live counter-example (git29's branch, alive 3633 s after its 21:25:16Z squash,
measured 22:25:49Z) is itself absent at this freeze — dead by **8169 s** after its squash.
`git fsck --unreachable --no-reflogs` is empty, so not even unreachable objects survive:
the prior cut's window [3633 s, 7070 s] holds as a floor+ceiling across branches, and no
fixed timer exists (one branch dead by 2912 s, another alive at 3633 s).

**F5 — First-try in the FIX sense, with a NIC push-count upper bound.** Exactly one
landing squash names the row and this brief relays no FIX for git43, so the bounded
negative holds; the push count is >= 1 (the READY push) with the upper bound NIC (E6). The
two-push shape the sibling cut described (first sha + restating push) did not complete
here: the lander squashed between the pushes (F2).

**F6 — The drain group is mixed-class; a pooled land rate over it would mix a plan row
with three studies.** 3 of 4 = 75.0% study-class in a 22 s window, one file per commit;
the subject is the only row of the group whose LANDED note time is relayed, so the group's
flip-lag series is n=1 and is not pooled with the wave222 cohort's n=3.

**F7 — The zero-OPEN census was confirmed twice before the refill landed, and the refill
triggered on the probe, not the flip.** Probes 22:46:11Z and 22:48:19Z (128 s apart, B)
both read OPEN=0 for this seat — a claims census inside a drain, as in the sibling cut.
This row was filed 132 s after the second probe and 458 s after the LANDED note, and its
dispatch leg (701 s, R) is 4.8x the sibling cut's 147 s on n=1 each. "Restores open >= 50
and every-seat >= 1" (Intent, B) is discharged by this filing: the zeroed seat carries
this row.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill1h brief (t_261212225031b7424f): audited row t_2612122044088a3966 done 2026-12-12T22:42:53Z; SEEN+READY in todo 22:29:05Z sha 35ae0fd723a2 [fill3b]; probes 22:46:11Z + 22:48:19Z OPEN=0 stable; scoped landed >= 1006 (cycle233); "restores open >= 50 and every-seat >= 1"; each study sized 15-60 min; studyreq row t_261212223932036a8f claimed BURST-404 pre-mirror (mirror pending); BURST rows claimed on 404-mirror (fill10/13/11/3d/fill5d) | 2026-12-12 | data (0d) | E3-E5, E9, E12-E13, E15; F1, F7; Other open rows |
| S2 | Landed squash `84c536066dd269e5feb9f8fb5e834cebf7653d57` (`git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): single parent `8573703`, child `fa9db85`, author == committer = the landing bot, committer 22:40:30Z, 1 file `studies/git43-wave222-landing-1212.md` +124 -0, blob `64ad7576` == blob at HEAD, ancestor exit 0 | 2026-12-12T22:40:30Z | tool/git (0d) | E8, E14; F2 |
| S3 | Absence measurements (this clone, read at the 2026-12-12T23:31:25Z freeze): `git for-each-ref` over `refs/heads` and `refs/remotes/origin` grep for `burst/t_2612122044088a3966` -> 0 hits each; `git cat-file -t 35ae0fd723a2` -> `fatal: Not a valid object name`; `git fsck --unreachable --no-reflogs` -> empty; `git log --all --oneline --grep t_2612122044088a3966` -> exactly 1; the worktree absent from the 10 active siblings in `burst_work/`; no `burst_out/` on this runner | 2026-12-12T23:31:25Z | tool (0d) | E6-E7, E10; F2, F4, F5 |
| S4 | This row's pickup (reflog, this worktree): `.git/worktrees/t_261212225031b7424f/logs/HEAD` — branch created from origin/main@`f27405c` at unix 1797116532 = 2026-12-12T23:02:12Z | 2026-12-12T23:02:12Z | tool/git (0d) | E13; freeze times |
| S5 | Landed payload `studies/git43-wave222-landing-1212.md` (the audited row's own vehicle, blob `64ad7576`): its empty `## CHECK output` section and its sha-less READY paragraph at the landed blob (P + M); its row-id decode line naming the 20:44:08Z filing (P); its flush-tail precedent (155/151/135 s, mean 147.0 s) | 2026-12-12 | tool (0d) | E1, E6; F2, F3 |
| S6 | Pickup of the audited row 20:46:54Z, quoted by the landed payload `studies/git45-wave216-landing-1212.md` (its reflog note: this machine's worktree logs read 2026-12-12T20:47Z, siblings 20:46:44Z-20:47:29Z) | 2026-12-12T20:47Z | tool/git (0d) | E2; age decomposition |
| S7 | Push-path code read (this clone, 2026-12-12): the push path force-pushes HEAD (`burst/supervisor.py:167-180`) and on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`); the claim call posts by/note (`:93-95`); `notes_of` drops the event `at` (`:102-106`); the row branch is `burst/<rid>` (`:467,480`); one parser/writer for the note kinds (`superleader/ready_note.py:48,107`) | 2026-12-12 | tool (0d) | E3-E5; F1 |
| S8 | Prior audits for the band/flip/retention series (landed payloads in this clone): `studies/git23-wave222-landing-1212.md` (READY->LANDED band [151 s, 3377 s]; flip lags 135-155 s n=3; wave216 mean 188.47 s n=19; retention [3633 s, 7070 s]; refill 84 s + 147 s dispatch) and `studies/git43-wave222-landing-1212.md` (tails 155/151/135 s, mean 147.0 s; the seat-label discrepancy note) | 2026-12-12 | tool (0d) | E11-E12; F1, F3, F4, F7 |
| S9 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E13, E15; age decomposition |
| S10 | `tools/study_freshness_check.py` (60-day tool/model/API and 2-year method thresholds, reference from the Study date line) | 2026-12-12 (in tree) | tool (0d) | source age classes; CHECK |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-12 reference. Proven math (not counted as a source): every
duration, span, ratio, cadence, mean, median and class fraction above.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's prior cuts): **G** = moves the
goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** = measurability
created, or a wrong number prevented, on the next similar wave; **D** = decidable from
records that exist today; **C** = cost (5 = smallest); **N** = not an unchanged repeat of
a prior cut's ask (5 = new evidence this cut). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| **1** | **Make the payload self-contained before the first push: the READY sha and the CHECK outputs go in the first pushed bytes, because the lander can squash inside the post-READY queue.** The audited row lost exactly that — its landed blob `64ad7576` has an empty CHECK section and a sha-less READY paragraph, its restating commit never came, and sha 35ae0fd723a2's object is destroyed (F2, E5-E7). One rule: a study is landable-self-contained or its readiness half is prose. Check that keeps it: a landing study's CHECK outputs are filled and its sha carried in the file at the first push — a line that fails red the day a row is squashed before its own restating commit. | 4 | 5 | 5 | 4 | 5 | **23** |
| 2 | **Cite the READY->LANDED point while the brief relays it; fall back to the band form only when the branch is gone.** 828 s point this cut against last cut's [151 s, 3377 s] band: the relay bought the point and the branch's death took the sha (F1, F4, E12). Study rows should quote the relayed READY second into their evidence table the day they read it. | 4 | 5 | 5 | 4 | 4 | **22** |
| 3 | **Report the post-READY queue leg separately from the flip tail, and stop optimising the 143 s flip leg.** 685 s (82.7% of READY->LANDED) vs 143 s (17.3%); the flip tail has been flat 135-155 s for n=4 while the queue leg is measured nowhere else (F3). | 3 | 5 | 4 | 5 | 5 | **22** |
| 4 | **State the retention window per branch, never pooled into one number.** Two branches this cut: dead by 2912 s (LANDED) / 3055 s (squash) vs alive at 3633 s then dead by 8169 s; `fsck` empty (F4). Each landing study states its own bound beside its band, as this one does. | 2 | 4 | 5 | 5 | 5 | **21** |
| 5 | **Refill on the last flip, and read a zero-OPEN probe inside a drain as a claims census.** Probes 128 s apart confirmed OPEN=0 stable; the refile came 132 s after probe2 with a 701 s dispatch against the sibling cut's 147 s (F7, E13). The supervisor already sees the flip, so the next filing can be computed from it. | 4 | 3 | 4 | 4 | 4 | **19** |

**Winner: lesson 1 first — make the payload self-contained before the first push.**
First executable step: (a) on this row, the CHECK outputs and the READY note are written
into the file before the first push (this file does it; the sha is named by the restating
commit and the push path's READY note records the pushed tip); (b) the next landing study
for this seat quotes the relayed READY second + sha12 into its evidence table the day it
reads the brief (lesson 2); (c) lessons 3-5 are reporting rules on the next landing
studies, no code and no new rule on the lander — a request to the lander owner belongs on
the next burst code row as a DECIDED line, never as a repeated note ask.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill1h brief, cited at its 2026-12-12T22:48:19Z probe and never
re-measured: studyreq fleet row t_261212223932036a8f (git1, reconcile-methods) claimed
BURST-404 pre-mirror — mirror pending, not touched; BURST rows claimed on the 404-mirror
(fill10/13/11/3d/fill5d briefs) — a claimed row whose brief is not readable waits for
BRIEF-MIRROR or a leader slice rather than rebuilding the brief; scoped landed >= 1006
(cycle233). None of these is this row's work and none is re-counted here.

## Risks

- Hub instants (the READY 22:29:05Z + sha 35ae0fd723a2, the done_at 22:42:53Z, both probes,
  other-open-rows, scoped landed) are brief-relayed, not read from a live board this run.
- Filing instants rest on the row-id decode (S9); every age and cohort leg inherits that
  proxy.
- The pickup (20:46:54Z) is P-quoted from a landed payload's reflog note; if that file were
  not in-clone, the claim leg would be NIC.
- The READY sha's object is destroyed (E7); the push count is >= 1 with a NIC upper bound,
  so "first-try" is a bounded negative, not a count.
- n=1 for the group's flip-lag series and n=1 for this row's dispatch leg; neither is
  pooled with prior cuts' n.
- The retention bounds (2912 / 3055 / 8169 s) rest on one freeze instant per branch; the
  delete instant and the deleter are NIC.
- The pre-existing harness edit to `opencode.json` (session seat config; the apiKey is
  carried as `{env:OC_KEY}`, no secret literal, present at the freeze before this row's
  first edit) is not this row's work and is left unstaged; `git status --porcelain` after
  this row's commit shows it unstaged plus nothing of mine.

## FILES

studies/git43-wave233-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-wave233-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git43-wave233-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added
  by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- **G0 stand-down (Done-when 0):** `test -e studies/git43-wave233-landing-1212.md` ->
  absent; `ls studies/ | grep -c wave233` -> `0`; `git log --all --oneline --
  studies/git43-wave233-landing-1212.md | wc -l` -> `0`. PASS — nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git43-wave233-landing-1212.md` -> `33`. PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git43-wave233-landing-1212.md` -> `studies/git43-wave233-landing-1212.md:
  dated=17 oldest=2026-12-10 reference=2026-12-12`, exit `0`, no STALE line. PASS.
- **G3 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (measured on this working tree with this file present). PASS.
- **G4 git status (Done-when 2):** `git status --porcelain` -> ` M opencode.json` only (the
  pre-existing harness session edit, apiKey as `{env:OC_KEY}`, no secret literal, present
  before this row's first edit and left unstaged per the seat precedent) plus this studies
  file, which is the only file this row adds or commits. PASS.

Measured on this working tree and pasted verbatim; the restating commit on this row adds
the first-added sha to the READY note.

## READY

READY: branch `burst/t_261212225031b7424f`; first-added sha `79766c6bc3f4` (1 file,
recorded by this restating commit before the first push — the pushed tip is the restating
commit, whose sha12 the push path's READY note records, and the lander rewrites it on
landing). The brief CHECK, freshness tool and full-suite outputs above go on the row note
with the READY, per Done-when 3.