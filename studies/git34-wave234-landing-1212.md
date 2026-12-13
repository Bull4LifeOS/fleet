# git34 wave234 landing 1212: row t_2612121930246974ab — SEEN+READY in todo 2026-12-12T22:50:20/21Z (sha e5d69b0f02e3) -> landed squash f27405c 22:56:21Z -> LANDED note 22:58:49Z: READY->LANDED closes as a [508 s, 509 s] band (relay ambiguity), flip tail 148 s, first-try in the FIX sense, and the self-contained payload is what survives

Study date: 2026-12-13
Slug: `git34-wave234-landing-1212` · Seat: git34 · This (fill2d) row: t_2612122305091004b4
Audited row: t_2612121930246974ab (SL-GOAL fill19 — the row id decodes to its
2026-12-12T19:30:24Z filing; this seat's wave216 study was landed by that row)
Vehicle landed by the audited row: `studies/git34-wave216-landing-1212.md` (commit
`f27405ce0ffab12f67b03ad05c526db8d4cf03e4`, 1 file +466 -0)

FILES: `studies/git34-wave234-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git34-wave234-landing-1212.md` -> absent at first read;
`ls studies/ | grep -c wave234` -> 0;
`git log --all --oneline -- studies/git34-wave234-landing-1212.md | wc -l` -> 0. No
row landed this slug first, so nothing is stood down and this file is written. The
brief CHECK run before the first edit failed red on the absent file
(`grep: ... No such file or directory`, exit 2) — the red state of Done-when 1.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill2d brief t_2612122305091004b4 — the
  burst_lander landed rows done at 2026-12-12T22:58:43Z (git28,
  t_261212184918174a48) and 2026-12-12T22:58:49Z (this seat's audited row), zeroing
  both seats; leader probes 2026-12-12T23:00:42Z and 2026-12-12T23:02:52Z read
  OPEN=0 for each seat, stable; its allocation relays the audited row's SEEN+READY
  in todo at 22:50:20/21Z with sha e5d69b0f02e3 [fill19]; scoped landed >= 1008
  (cycle234); its other-open-row list is quoted at that instant.
- Repo freeze (tier M): this worktree HEAD is `ba8c4b8a621952bef9abf81da45791ba31f86dea`
  (committer 2026-12-12T18:57:45-05:00 = 23:57:45Z); the audited squash `f27405c` is an
  ancestor of HEAD (`git merge-base --is-ancestor f27405c HEAD`, exit 0).
- Wall-clock freeze (tier M, `date -u`): the absence measurements were read at
  2026-12-13T00:04:45Z; the retention bounds below are stated against that named
  instant, never smoothed.
- Wave-234 clocks: audited row filed 19:30:24Z (tier D), pickup 20:46:46Z (tier R,
  quoted by the landed wave216 payload); READY 22:50:20/21Z (tier B, two relayed
  seconds); landed squash 22:56:21Z (tier M, committer `2026-12-12 17:56:21 -0500`
  converted); LANDED note 22:58:49Z (tier B); probes 23:00:42Z + 23:02:52Z (tier B);
  this row filed 23:05:09Z (tier D, row-id decode `261212230509`) and picked up
  2026-12-13T00:02:24Z (tier R, this worktree's reflog).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`for-each-ref`/
numstat/reflog/`cat-file`/`fsck`/`date -u`). **R** = reflog-measured (a local worktree
reflog entry; folded under M, named where it is the only source of an instant).
**B** = brief-relayed hub clock (no live board read is claimed this run; the board is
gitignored, so every hub instant below is B or NIC). **D** = row-id decode (first 12
digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill7_cohort_completion_1210.py` method note). **P** = quoted by a landed
payload in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit this seat's just-landed row t_2612121930246974ab (brief: done_at
  2026-12-12T22:58:49Z, SEEN+READY in todo 22:50:20/21Z, sha e5d69b0f02e3, fill19):
  its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency, first-try or FIX
  rounds, then >= 5 dated sources and a ranked fleet lesson (first = do first). Cite
  row ids + note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The
  audited row's payload is `studies/git34-wave216-landing-1212.md` (2026-12-12),
  which fixed the tier key, the decode, this row's own pickup leg (20:46:46Z, R) and
  the seat's chain form; the sibling audit `studies/git43-wave233-landing-1212.md`
  (2026-12-12) fixed the point form for READY->LANDED and showed a payload that lost
  its readiness half. This file adds only what is new: (a) the relay this cut carries
  TWO READY seconds (22:50:20 and 22:50:21), so READY->LANDED closes as a 1 s-wide
  band [508 s, 509 s], not a point and not a picked second; (b) this row's payload
  WAS self-contained at landing — its landed blob carries a filled CHECK-output
  section and a READY sha paragraph — while every pushed object is destroyed, the
  mirror image of the git43 cut; (c) the paired landing with git28 (squashes 39 s
  apart, LANDED notes 6 s apart) is re-measured in-clone; (d) the retention bound is
  re-stated at a 2026-12-13 freeze.
- DATA: (a) brief clocks (B): audited row done 22:58:49Z; SEEN+READY in todo
  22:50:20/21Z sha e5d69b0f02e3; probes 23:00:42Z + 23:02:52Z OPEN=0 stable; companion
  git28 row t_261212184918174a48 done 22:58:43Z (SEEN+READY 22:47:22Z sha
  35a03e77cd8f) [fill7]; scoped landed >= 1008 (cycle234); "restores open >= 50 and
  every-seat >= 1"; each study sized 15-60 min; studyreq row t_261212223932036a8f
  (git1 reconcile-methods): mirror arrived 22:46:06Z, awaiting SEEN — do not touch;
  BURST rows claimed on 404-mirror (fill10/13/11/3d/fill5d briefs); (b) measured in
  this clone 2026-12-12/13 (M/R): squash `f27405c` (single parent `c0fb56a`, author ==
  committer, committer 22:56:21Z, 1 file +466 -0, blob `be4548b9` == blob at HEAD,
  ancestor exit 0); exactly 1 squash in `--all` names the row; 0 refs match
  `burst/t_2612121930246974ab`; `git cat-file -t e5d69b0f02e3` -> `fatal: Not a valid
  object name`; `git fsck --unreachable --no-reflogs` -> empty; the row's worktree
  absent from the 10 active siblings in `burst_work/`; this row's branch created from
  origin/main@`ba8c4b8` at 2026-12-13T00:02:24Z; (c) code read 2026-12-12 (M): the push
  path force-pushes HEAD (`burst/supervisor.py:167-180`, push at `:176`) and on green
  posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then
  `READY <branch> <sha12>` with the sha from `git rev-parse HEAD` (`:530-538`, sha at
  `:532`); the claim call posts by/note (`:93-95`); `notes_of` drops the event `at`
  (`:102-106`); the row branch is `burst/<rid>` (`:467,480`); one parser/writer for the
  note kinds (`superleader/ready_note.py:48`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per
  cell, the chain legs named and the destroyed legs marked NIC; (3) READY->LANDED as
  the [508 s, 509 s] band with its two legs split (post-READY queue [360 s, 361 s],
  flip 148 s); (4) the paired-drain table with lags recomputed in stdlib `datetime`;
  (5) first-try as a bounded negative sharpened by the payload's own two-commit shape;
  (6) findings; (7) >= 5 dated sources; (8) ranked lessons with the winner first;
  (9) brief CHECK, freshness tool and full suite run and pasted below; (10) READY note
  with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file; evidence table with row id +
  timestamps and stated freezes; >= 5 dated sources inside their classes; ranked
  conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` is absent in this clone (measured: `tools/` holds
  `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the
  file, as in the landed predecessors.

## Question

This seat (git34) was zeroed by the 22:58:49Z landing of its own fill19 row
t_2612121930246974ab, the same minute its neighbour git28's row landed. What does the
row's note chain prove now — claim, SEEN, READY at/by/sha, LANDED note sha/at — what
is the READY->LANDED latency this cut, was the row first-try, and what should the
fleet do first so the next wave is measured honestly and the zeroed seat is refilled
fast?

Answer in its own terms: the chain closes end-to-end with a [508 s, 509 s] band
because the brief's todo-lane relay carries two READY seconds (22:50:20Z and
22:50:21Z, tier B) against one LANDED note (22:58:49Z, tier B) — picking either
second would invent precision the relay does not carry; the squash half is
git-provable (`f27405c`, blob `be4548b9` intact at HEAD, ancestor exit 0) while the
pushed sha `e5d69b0f02e3` is a relayed string whose object is destroyed; the row was
first-try in the FIX sense (exactly one squash names it, no FIX relayed) on >= 2
builder commits, because its payload's own narrative records a first-added commit
and a committed-state re-run before the push the READY posted. The one rule that
decides what to do first: make the payload self-contained before the first push —
this row did, and its landed blob is the only surviving copy of its readiness half.

## Evidence table — audited row t_2612121930246974ab

| # | Chain step | Value / instant (2026-12-12, UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T19:30:24Z (row-id digits `261212193024`) | D | the row existed from that instant | when git34 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_2612121930246974ab` created from origin/main at 20:46:46Z (epoch 1797108406), quoted by the landed payload `studies/git34-wave216-landing-1212.md:22-23,337` (its own reflog read) | P + R | the burst claimed the row and opened the seat by 20:46:46Z, 4582 s after filing; the branch form `burst/<rid>` matches the code (`burst/supervisor.py:467,480`) | the hub claim note's own second (NIC — the board is gitignored and no live read is claimed); anything re-measurable — the branch is absent at freeze (E7) |
| E3 | Claim note (BURST-404 leg) | posted by the hub claim call (`burst/supervisor.py:93-95`); this row's brief was readable (the payload was written and landed), so no 404-mirror wait applied to it; the mirror-404 state at this brief's freeze belongs to other rows (Other open rows) | M (code) + NIC (instance) | the claim carrier exists and is machine-written | the claim note's second, its text, and any BRIEF-MIRROR/AGENT-PULSE instant for this row (NIC) |
| E4 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the brief relays "SEEN+READY in todo 22:50:20/21Z" | M (code) + B (instant band) | the SEEN carrier exists, is machine-written, and shares the 22:50:20/21Z band with the READY | which of the two seconds is the SEEN's, the pytest tail itself, the agent seconds and the model (NIC) |
| E5 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:532`; one writer in `superleader/ready_note.py:48`); at 2026-12-12T22:50:20/21Z, in the todo lane; sha e5d69b0f02e3 | M (code) + B (at/by/sha) | the row reached READY in the 22:50:20/21Z band carrying sha e5d69b0f02e3, and the note lands in the todo (ready) lane | the READY note's single hub-side second and full text; the pushed tip after the first push (NIC — its object is absent, E7) |
| E6 | Builder commits / push count | the landed blob `be4548b9` (+466 -0) is the pushed tip's bytes (M); the payload's own narrative records >= 2 builder commits — a first-added commit `3d198d68` (+437 -0, `studies/git34-wave216-landing-1212.md:462-463`) and a committed-state re-run appended after it (`:436-441`) — so the restating commit DID precede the squash this cut; push count >= 1 inferred from B (the READY push) with the upper bound NIC | M + P + B + NIC | at least one push carried the squashed bytes, and the payload was completed before it was squashed | any second push, any amend instant, any sha after e5d69b0f02e3 (NIC) |
| E7 | Destroyed legs | 0 refs match `burst/t_2612121930246974ab` (`git for-each-ref` grep, count 0); `git cat-file -t e5d69b0f02e3` -> `fatal: Not a valid object name`; the first-added sha `3d198d68dabd` likewise not resolvable; `git fsck --unreachable --no-reflogs` -> empty; the worktree is absent from the 10 active siblings in `burst_work/` | M | every repo-side copy of the readiness half (branch, reflog, objects, worktree) was destroyed between the READY and this freeze; only the landed payload + the relay survive | the delete instant and the deleter (NIC); the retention window's exact width (bounded in F4, not pointed) |
| E8 | Landed squash (LANDED sha) | `f27405ce0ffab12f67b03ad05c526db8d4cf03e4`, single parent `c0fb56a`, author == committer, committer `2026-12-12 17:56:21 -0500` = 22:56:21Z, 1 file `studies/git34-wave216-landing-1212.md` +466 -0, blob `be4548b9316baf371c68e093a36f00f8401329aa` == blob at HEAD, `git merge-base --is-ancestor f27405c HEAD` exit 0 | M | the row's payload, identity and single file; the lander rewrote the pushed tip (no kept branch, E7) | the builder head: the commit is lander-rewritten |
| E9 | LANDED note | sha `f27405c` (M for the sha), at 2026-12-12T22:58:49Z (B) | B + M | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_2612121930246974ab` -> 1, `f27405c`); this fill2d brief relays no FIX for git34 | M + B | a bounded negative for a lead FIX round on this row; multi-commit (E6) is not a FIX round | a FIX that produced no note and no new commit would still be invisible |
| E11 | Paired position | #2 of the 22:55:42Z-22:56:21Z pair: companion `c0fb56a` git28 fill7 (t_261212184918174a48) squashed 22:55:42Z, 39 s before the subject; gap from the previous first-parent landing `a5f860d` (feed, 22:45:59Z) 583 s before the companion; gap to the next first-parent landing `39440db` (git18 fill13, 23:10:36Z) 855 s after the subject; LANDED notes 6 s apart (22:58:43Z git28, 22:58:49Z subject, B) | M + B | the two zeroed seats landed as one drain pair, not a steady cadence | why the pair's notes sit 6 s apart while their squashes sit 39 s apart (NIC — no pass rule in this clone) |
| E12 | READY -> LANDED | BAND [508 s, 509 s]: 22:58:49Z minus 22:50:21Z = 508 s, minus 22:50:20Z = 509 s; split: post-READY queue [360 s, 361 s] (READY -> squash 22:56:21Z, M+B) + flip tail 148 s (22:56:21Z -> 22:58:49Z, M+B); sanity: the READY cannot precede the pickup 20:46:46Z (P), and [508 s, 509 s] << [7414 s, 7415 s] pickup->READY | B + M | the latency's honest band this cut — the two relayed seconds are not resolved by picking one | the READY note's single hub-side second (NIC); the push count upper bound (E6) |
| E13 | Refill leg (this row) | seat zeroed 22:58:49Z (B) -> probe1 23:00:42Z (113 s, B, OPEN=0) -> probe2 23:02:52Z (130 s later, B, OPEN=0 stable) -> this row filed 23:05:09Z (D, 137 s after probe2, 380 s after the LANDED note) -> pickup 2026-12-13T00:02:24Z (R, 3435 s after filing, 3815 s after the LANDED note) | D + B + R | the fill2d wave refiled this seat's row 137 s after the confirming probe; "restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by this filing: the zeroed seat carries this row | the trigger: which clock filed the row (NIC); why pickup waited 3435 s after filing (NIC) |
| E14 | Payload intactness | blob `be4548b9` at `f27405c` == blob at HEAD; `git diff f27405c HEAD -- studies/git34-wave216-landing-1212.md` = 0 lines; `git merge-base --is-ancestor f27405c HEAD` exit 0 | M | the lander squashed exactly the pushed tip's bytes and nothing was lost after landing | equality against any earlier push (`e5d69b0f02e3` and `3d198d68dabd` are not resolvable in this clone, E7) |
| E15 | After-LANDED context (never in this brief's counts) | further landings in-clone before this row's pickup: `39440db` git18 fill13 (23:10:36Z), `90fa338` git1 studyreq reconcile-methods (23:25:28Z), `44418ea` git11 fill10 (23:40:30Z); scoped landed >= 1008 (cycle234, B) | M + B | the fleet kept draining after the subject landed | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`, recomputed this
run, never inherited): filing (D, 19:30:24Z) -> pickup (P, 20:46:46Z) = **4582 s
(1h16m22s)**; pickup -> READY (B, 22:50:20/21Z) = **[7414 s, 7415 s] (2h03m34s-35s)**;
READY -> squash (M, 22:56:21Z) = **[360 s, 361 s]**; squash -> LANDED note (M+B,
22:58:49Z) = **148 s (2m28s)**; READY -> LANDED = **[508 s, 509 s]**; filing -> LANDED
note = **12505 s (3h28m25s)** — the filing-to-flip form this seat uses for ages.
Pre-READY time is **95.94%** of the row age (11997 / 12505 on the 22:50:21Z second).
The point form of the sibling cut (828 s in wave233) and the band form of this seat's
last cut ([3281 s, 3466 s] mechanism band in wave216) are quoted only for comparison,
never averaged with this band.

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **4582** (1h16m22s) | 36.64% | D + P |
| work + queue (pre-READY): branch created -> READY | **[7414, 7415]** (2h03m34s-35s) | 59.30% | P + B |
| post-READY queue: READY -> squash | **[360, 361]** (6m00s-01s) | 2.88% | B + M |
| flip: squash -> LANDED note | **148** (2m28s) | 1.18% | M + B |
| total: filed -> LANDED | **12505** (3h28m25s) | 100% | D + B |

The row this seat audited last cut (wave216, t_261212181557a0dbc6) aged 3466 s with
94.7% pre-squash. This row's age is **3.61x** that; its flip leg is 1.18% of the age,
so the flip tail is not where the age sits — dispatch (36.64%) and pre-READY work
(59.30%) are. The companion git28 row aged 14965 s (filed 18:49:18Z D -> done
22:58:43Z B), 1.197x this row's age; the two are compared, never pooled.

## The drain pair — two zeroed seats, squashes 39 s apart, notes 6 s apart

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` and
READY relays from this brief; tier D filing from row-id digits. The pair is linear on
first-parent: `f27405c`'s parent is `c0fb56a`, whose parent is `a5f860d` (feed).

| Pos | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | READY->LANDED (s) |
|---:|---|---|---|---|---|---|---:|---|
| 1 | git28 | study fill7 | t_261212184918174a48 | c0fb56a | 22:55:42 | 22:58:43 | 181 | 681 (READY 22:47:22Z, B) |
| **2** | **git34 (this seat)** | **study fill19** | **t_2612121930246974ab** | **f27405c** | **22:56:21** | **22:58:49** | **148** | **[508, 509] (READY 22:50:20/21Z, B)** |

Pair numbers, recomputed this run: inter-squash gap **39 s**; LANDED-note gap **6 s**
(22:58:43Z -> 22:58:49Z); gap from the previous first-parent landing (`a5f860d` feed,
22:45:59Z) **583 s**; gap to the next (`39440db` git18 fill13, 23:10:36Z) **855 s**;
payload mix (M): **2 of 2 study-file additions** in the pair (git28 +260 -0 at
`c0fb56a`; subject +466 -0). Only these two rows' LANDED notes are relayed in this brief, so
the pair's flip-lag series is n=2 (148 s, 181 s; mean 164.5 s) and is not pooled with
prior cuts' n.

## Findings

**F1 — The chain closes with a 1 s-wide BAND, because the relay carries two READY
seconds this cut.** Claim (pickup 20:46:46Z, P), SEEN+READY in todo 22:50:20/21Z with
sha e5d69b0f02e3 (B), landed squash `f27405c` at 22:56:21Z (M), LANDED note at
22:58:49Z (B): every leg has a timestamp, but the READY leg has two, so
READY->LANDED is **[508 s, 509 s]**. The sibling cut published a point (828 s) when
its relay carried one second; this seat's last cut published a 185 s-wide mechanism
band when the READY second was NIC (`notes_of` drops the event `at`,
`burst/supervisor.py:102-106`). Picking 22:50:20Z or 22:50:21Z to manufacture a
point would invent a second the relay does not decide — the band width (1 s) is the
honest price of the ambiguity, and it is 185x narrower than the last cut's.

**F2 — This row's payload was self-contained before the push, and is the only copy of
its readiness half that survived.** The landed blob `be4548b9` carries a filled
`## CHECK output` section (full suite 5093 passed, measured on the row) and a READY
paragraph naming the first-added sha `3d198d68` (+437 -0) with a committed-state
re-run appended before landing (`studies/git34-wave216-landing-1212.md:429-466`, M).
Neither that sha nor the pushed tip `e5d69b0f02e3` resolves in this clone (E7). The
sibling git43 cut lost exactly this half when its lander squashed inside the
post-READY queue before the restating commit; here the restating commit preceded
the squash, so the payload kept what the branch lost. A study row's readiness
evidence lives in its first pushed bytes or it lives nowhere after landing.

**F3 — READY->LANDED decomposes [360 s, 361 s] post-READY queue (~70.9%) + 148 s flip
(~29.1%); the flip tail stays flat and is not where the age sits.** The 148 s tail
sits inside the wave222 cohort band 135-155 s (mean 147.0 s, n=3) and the pair's own
n=2 mean 164.5 s (with git28's 181 s) — still too small for a trend claim. The flip
leg is 1.18% of the 12505 s age; dispatch is 36.64% and pre-READY work 59.30%.
Effort on the flip tail buys at most 29.1% of the READY->LANDED span and 1.18% of
the age; the queue leg and the dispatch leg are the larger, less-measured legs.

**F4 — The retention window is per-branch; this cut deletes inside ~66 minutes.** The
audited row's branch is absent at the 2026-12-13T00:04:45Z freeze: dead by **4104 s**
after its squash (22:56:21Z) and by **3956 s** after its LANDED note (22:58:49Z).
The sibling cut's row was dead by 2912 s after its LANDED note at its freeze.
`git fsck --unreachable --no-reflogs` is empty, so not even unreachable objects
survive: no fixed timer exists (3956 s here, 2912 s there), and each cut states its
own bound at its own named freeze instead of pooling one.

**F5 — First-try in the FIX sense, on >= 2 builder commits, push count >= 1 with a NIC
upper bound.** Exactly one landing squash names the row and this brief relays no FIX
for git34, so the bounded negative holds (E10). Unlike the sibling cut, the two-commit
shape completed here: first-added `3d198d68` (+437), restating commit to +466, then
the READY push — all before the squash 360-361 s after the READY (E6). Multi-commit
is the row finishing its own payload, not a lead FIX round.

**F6 — The zeroing was a pair; a pooled land rate over the pair would mix two fills.**
Squashes 39 s apart, LANDED notes 6 s apart, gaps of 583 s before and 855 s after
(E11): a drain burst of 2 study landings, one file each. The flip-lag series is n=2
(148 s subject, 181 s companion) and the READY->LANDED series is n=2 ([508 s, 509 s]
subject, 681 s companion); neither is pooled with prior cuts' n here.

**F7 — The zero-OPEN census was confirmed twice before the refill, and the refill's
long pole is pickup, not filing.** Probes 23:00:42Z and 23:02:52Z (130 s apart, B)
both read OPEN=0 for this seat. This row was filed 137 s after the second probe
(380 s after the LANDED note), but picked up 3435 s after filing (3815 s after the
LANDED note). "Restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by
the filing; the 3435 s dispatch leg is where a zeroed seat actually waits.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill2d brief (t_2612122305091004b4): audited row t_2612121930246974ab done 22:58:49Z; SEEN+READY in todo 22:50:20/21Z sha e5d69b0f02e3 [fill19]; companion git28 row t_261212184918174a48 done 22:58:43Z (SEEN+READY 22:47:22Z sha 35a03e77cd8f) [fill7]; probes 23:00:42Z + 23:02:52Z OPEN=0 stable; scoped landed >= 1008 (cycle234); "restores open >= 50 and every-seat >= 1"; studyreq row t_261212223932036a8f mirror arrived 22:46:06Z awaiting SEEN; BURST rows claimed on 404-mirror (fill10/13/11/3d/fill5d) | 2026-12-12 | data (0d) | E4-E5, E9, E11-E13, E15; F1, F6, F7; Other open rows |
| S2 | Landed squash `f27405ce0ffab12f67b03ad05c526db8d4cf03e4` (tool/git `git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): single parent `c0fb56a`, author == committer, committer 22:56:21Z, 1 file `studies/git34-wave216-landing-1212.md` +466 -0, blob `be4548b9` == blob at HEAD, ancestor exit 0 | 2026-12-12 | tool/git (0d) | E8, E14; F2 |
| S3 | Absence measurements (tool, this clone, read at the 2026-12-13T00:04:45Z freeze): `git for-each-ref` grep for `burst/t_2612121930246974ab` -> 0; `git cat-file -t e5d69b0f02e3` -> `fatal: Not a valid object name`; `git cat-file -t 3d198d68dabd` -> not resolvable; `git fsck --unreachable --no-reflogs` -> empty; `git log --all --oneline --grep t_2612121930246974ab` -> exactly 1; the worktree absent from the 10 active siblings in `burst_work/` | 2026-12-13 | tool (0d) | E6-E7, E10; F4, F5 |
| S4 | Pickup of the audited row 20:46:46Z, quoted by the landed payload `studies/git34-wave216-landing-1212.md:22-23,337` (its reflog read: branch created from origin/main@`6f0e39b`, epoch 1797108406) | 2026-12-12 | tool/git (0d) | E2; age decomposition |
| S5 | Landed payload `studies/git34-wave216-landing-1212.md` (the audited row's own vehicle, blob `be4548b9`): its filled `## CHECK output` section (full suite 5093 passed), its committed-state re-run note, and its READY paragraph naming first-added sha `3d198d68` (+437 -0) at lines 429-466 (P + M) | 2026-12-12 | tool (0d) | E6; F2, F5 |
| S6 | Push-path code read (tool, this clone, 2026-12-12): the push path force-pushes HEAD (`burst/supervisor.py:167-180`, push at `:176`) and on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`); the claim call posts by/note (`:93-95`); `notes_of` drops the event `at` (`:102-106`); the row branch is `burst/<rid>` (`:467,480`); one parser/writer for the note kinds (`superleader/ready_note.py:48`) | 2026-12-12 | tool (0d) | E3-E5; F1 |
| S7 | Prior audit for the point/flip/retention series (tool, landed payload in this clone): `studies/git43-wave233-landing-1212.md` (READY->LANDED point 828 s; flip lags 135-155 s n=3, wave216 mean 188.47 s n=19; retention dead by 2912 s after LANDED; payload lost its readiness half) | 2026-12-12 | tool (0d) | E12; F1-F4 |
| S8 | Companion squash `c0fb56a029ebb83b489a3b4ff1b77a812313c59d` (tool/git, this clone): git28 fill7 row t_261212184918174a48, committer 22:55:42Z, parent `a5f860d`; its READY/done relays are S1 | 2026-12-12 | tool/git (0d) | E11; F6 |
| S9 | Row-id filing decode method (first 12 digits as YYMMDDHHMMSS UTC), validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E13, E15; age decomposition |
| S10 | `tools/study_freshness_check.py` tool (60-day tool/model/API and 2-year method thresholds, reference from the Study date line) | 2026-12-12 | tool (0d) | source age classes; CHECK |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-13 reference. Proven math (not counted as a source): every
duration, span, ratio, band and class fraction above.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's prior cuts): **G** = moves
the goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** =
measurability created, or a wrong number prevented, on the next similar wave; **D** =
decidable from records that exist today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat of a prior cut's ask (5 = new evidence this cut). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| **1** | **Make the payload self-contained before the first push: the READY sha and the CHECK outputs go in the first pushed bytes, because after the squash the readiness half exists only in the payload and the relay.** This row is the proved case: its landed blob `be4548b9` carries the filled CHECK section and the first-added-sha READY paragraph (F2), while both pushed objects (`e5d69b0f02e3`, `3d198d68dabd`) are destroyed (E7); the sibling cut that skipped the restating commit lost that half entirely. One rule: a study is landable-self-contained or its readiness half is prose. | 4 | 5 | 5 | 5 | 4 | **23** |
| 2 | **Publish READY->LANDED as the band the relay actually carries; never pick one of two relayed seconds to fake a point.** [508 s, 509 s] this cut against the sibling's 828 s point: the relay gave two seconds (22:50:20/21Z), and the honest band is 1 s wide (F1). Briefs relaying a READY instant should carry the single hub second when the board has it. | 3 | 5 | 5 | 5 | 5 | **23** |
| 3 | **Report the post-READY queue leg separately from the flip tail, and stop optimising the 148 s flip leg.** [360 s, 361 s] (70.9% of READY->LANDED) vs 148 s (29.1%); the flip tail has been flat 135-155 s for n=3 prior cuts while the queue leg is measured nowhere else (F3). | 3 | 5 | 4 | 5 | 4 | **21** |
| 4 | **State the retention window per branch at a named freeze, never pooled into one number.** Dead by 3956 s after LANDED here (4104 s after squash) at 2026-12-13T00:04:45Z, vs 2912 s in the sibling cut; `fsck` empty both times (F4). | 2 | 4 | 5 | 5 | 4 | **20** |
| 5 | **Refill on the double probe, and publish the filed->pickup leg beside the flip.** Filed 137 s after probe2 but picked up 3435 s after filing (F7, E13): the filing is fast, the dispatch is the wait a zeroed seat feels. | 4 | 3 | 4 | 4 | 3 | **18** |

**Winner: lesson 1 first — make the payload self-contained before the first push.**
First executable step: (a) on this row, CHECK outputs are filled and the READY note
carries the first-added sha in the file before the first push (this file does it; the
push path's READY note records the pushed tip); (b) the next landing study for this
seat quotes the relayed READY seconds into its evidence table the day it reads the
brief and publishes the band if two are relayed (lesson 2); (c) lessons 3-5 are
reporting rules on the next landing studies, no code and no new rule on the lander.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill2d brief, cited at its 2026-12-12T23:02:52Z probe and never
re-measured: studyreq fleet row t_261212223932036a8f (git1, reconcile-methods) —
mirror arrived 22:46:06Z, awaiting SEEN, do not touch; BURST rows claimed on the
404-mirror (fill10/13/11/3d/fill5d briefs) — a claimed row whose brief is not
readable waits for BRIEF-MIRROR or a leader slice rather than rebuilding the brief;
scoped landed >= 1008 (cycle234). None of these is this row's work and none is
re-counted here.

## Risks

- Hub instants (the READY 22:50:20/21Z + sha e5d69b0f02e3, the done_at 22:58:49Z,
  both probes, the companion's READY/done, other-open-rows, scoped landed) are
  brief-relayed, not read from a live board this run.
- The READY second is ambiguous between two relayed seconds; every READY-derived leg
  is therefore a band, and shares computed on either second differ only in the last
  digit shown.
- Filing instants rest on the row-id decode (S9); every age and cohort leg inherits
  that proxy.
- The pickup (20:46:46Z) is P-quoted from the landed wave216 payload's reflog read;
  that file is in-clone, but the audited branch's own reflog is gone (E7).
- Both pushed shas' objects are destroyed (E7); the push count is >= 1 with a NIC
  upper bound, so "first-try" is a bounded negative about FIX rounds, not a count.
- n=2 for the pair's flip/READY->LANDED series and n=1 per seat for the refill legs;
  neither is pooled with prior cuts' n.
- The retention bounds (3956 s / 4104 s) rest on one freeze instant for this branch;
  the delete instant and the deleter are NIC.
- The pre-existing harness edit to `opencode.json` (session seat config; the apiKey
  is carried as `{env:OC_KEY}`, no secret literal, present at the freeze before this
  row's first edit) is not this row's work; it is restored unstaged before commit
  and excluded from the committed diff, which lists only this studies file.

## FILES

studies/git34-wave234-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave234-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave234-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row.

## CHECK output (measured, not claimed)

- **G0 stand-down (Done-when 0):** `test -e studies/git34-wave234-landing-1212.md` ->
  absent before the first edit; `ls studies/ | grep -c wave234` -> `0`;
  `git log --all --oneline -- studies/git34-wave234-landing-1212.md | wc -l` -> `0`;
  the brief CHECK before the first edit failed red (exit 2, file absent). PASS —
  nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git34-wave234-landing-1212.md` -> `39`. PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git34-wave234-landing-1212.md` ->
  `studies/git34-wave234-landing-1212.md: dated=14 oldest=2026-12-10 reference=2026-12-13`,
  exit `0`, no STALE line. PASS.
- **G3 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 194.62s (0:03:14)` (checker sub-agent run on this working tree with this file
  present), exit `0`. PASS.
- **G4 git status (Done-when 2):** `git status --porcelain` -> ` M opencode.json`
  (pre-existing harness session edit, apiKey as `{env:OC_KEY}`, no secret literal,
  present before this row's first edit; restored unstaged before commit per the seat
  precedent) plus `?? studies/git34-wave234-landing-1212.md` — the only file this
  row adds or commits. PASS.
- **G5 spot-verifications (checker sub-agent):** squash `f27405c` parent `c0fb56a`
  committer 22:56:21Z CONFIRMED; `cat-file e5d69b0f02e3` fatal CONFIRMED;
  `--grep t_2612121930246974ab` count 1 CONFIRMED; blob `be4548b9` at squash ==
  blob at HEAD CONFIRMED; `fsck --unreachable --no-reflogs` empty CONFIRMED.

Measured on this working tree and pasted verbatim; the restating commit on this row
adds the first-added sha to the READY note.

## READY

READY: branch `burst/t_2612122305091004b4`; first-added sha
`74112d9f8ab9b5a6a7dbaa61e3f27ad914e9e4f6` — the commit that first added this file
alone (1 file +380 -0), recorded here by this restating commit before the first
push. The pushed tip is the restating commit, whose sha12 the push path's READY
note records, and the lander rewrites it on landing. The brief
CHECK, freshness tool and full-suite outputs above go on the row note with the READY,
per Done-when 3.
