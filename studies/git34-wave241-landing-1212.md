# git34 wave241 landing 1212: row t_2612122305091004b4 — SEEN+READY 2026-12-13T00:14:46Z -> landed squash 200a47f 00:27:23Z -> LANDED note 00:31:16Z: READY->LANDED 990 s point (757 s queue + 233 s flip), 15th of 20 in READY/squash/done orders, first-try in the FIX sense, and the 233 s flip is mass-sweep note-phase wait, not a per-row flip to pool with pair cuts

Study date: 2026-12-13
Slug: `git34-wave241-landing-1212` · Seat: git34 · This (fill20) row: t_2612130039424a1964
Audited row: t_2612122305091004b4 (SL-GOAL fill2d — the row id decodes to its
2026-12-12T23:05:09Z filing; this seat's wave234 study was landed by that row)
Vehicle landed by the audited row: `studies/git34-wave234-landing-1212.md` (commit
`200a47f31a262ce3bcdb705867998a1b1ee230a0`, 1 file +382 -0)

FILES: `studies/git34-wave241-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git34-wave241-landing-1212.md` -> absent at first read;
`ls studies/git34-wave241*` -> no such file;
`git log --all --oneline -- studies/git34-wave241-landing-1212.md | wc -l` -> 0. No
row landed this slug first, so nothing is stood down and this file is written. The
brief CHECK run before the first edit failed red on the absent file
(`grep: ... No such file or directory`, exit 2) — the red state of Done-when 1.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill20 brief t_2612130039424a1964 — the
  burst_lander swept READY19 + git41 (done_at 2026-12-13T00:29:57Z-00:31:39Z),
  zeroing the twenty allocated seats; leader probes 2026-12-13T00:33:53Z and
  2026-12-13T00:36:34Z identical, OPEN=0 each; its allocation relays the audited
  row's SEEN+READY at 00:14:46Z with done 00:31:16Z [fill2d]; scoped landed >= 1046
  (cycle241); its other-open-row list is quoted at that instant.
- Repo freeze (tier M): this worktree HEAD is `515968e353b54325358e1757e39c21c7df61283f`
  (committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z); the audited squash
  `200a47f` is an ancestor of HEAD (`git merge-base --is-ancestor 200a47f HEAD`, exit 0).
- Wall-clock freeze (tier M, `date -u`): the absence measurements were read at
  2026-12-13T01:18:50Z; the retention bounds below are stated against that named
  instant, never smoothed.
- Wave-241 clocks: audited row filed 2026-12-12T23:05:09Z (tier D), pickup
  2026-12-13T00:02:24Z (tier R, quoted by the landed wave234 payload); READY
  2026-12-13T00:14:46Z (tier B, one relayed second); landed squash 00:27:23Z (tier M,
  committer `2026-12-12 19:27:23 -0500` converted); LANDED note 00:31:16Z (tier B);
  probes 00:33:53Z + 00:36:34Z (tier B); this row filed 00:39:42Z (tier D, row-id
  decode `261213003942`) and branch created 01:17:02Z (tier R, this worktree reflog).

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

- ASKS: audit this seat's just-landed row t_2612122305091004b4 (brief: done_at
  2026-12-13T00:31:16Z, SEEN+READY 00:14:46Z, fill2d cycle241): its note chain
  claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at, the READY->LANDED latency, first-try or FIX
  rounds, then >= 5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The
  audited row's payload is `studies/git34-wave234-landing-1212.md` (2026-12-13),
  which fixed the tier key, the band form for a two-second READY relay, and this
  row's own pickup leg (00:02:24Z, R). This file adds only what is new: (a) this
  cut's relay carries ONE READY second, so READY->LANDED closes as a 990 s point,
  the converse of the predecessor's [508 s, 509 s] band; (b) the flip tail here is
  233 s inside a mass-sweep n=20 band of 231-254 s (squashes in 125 s, LANDED notes
  in 102 s), a different mechanism from the predecessor pair's 148 s, so the two
  are never pooled; (c) READY, squash and done orders are the same order across
  all twenty seats and the subject is 15th in each, so its 990 s is sweep position
  arithmetic (queue compresses along the sweep), not a seat ranking; (d) the
  retention bound is re-stated at a 2026-12-13T01:18:50Z freeze (dead by 2854 s
  after LANDED); (e) the payload was again self-contained before the push and is
  the only surviving copy of its readiness half.
- DATA: (a) brief clocks (B): audited row done 00:31:16Z; SEEN+READY 00:14:46Z
  [fill2d]; the other nineteen allocations' READY/done pairs (wave table below);
  probes 00:33:53Z + 00:36:34Z OPEN=0 identical; scoped landed >= 1046 (cycle241);
  "restores open >= 50 and every-seat >= 1"; each study sized 15-60 min; git15
  (00:28:06Z) and git42 (00:30:20Z) todo-READY pending lander; git23 FIX round-2
  LANDED 00:31:36Z with its full chain relayed; BURST rows claimed on 404-mirror
  (fill5e/fill1i/fill7d briefs, mirrors arriving); (b) measured in this clone
  2026-12-13 (M/R): squash `200a47f` (single parent `e300976`, author == committer,
  committer 00:27:23Z, 1 file +382 -0, blob `75a5f401` == blob at HEAD, ancestor
  exit 0); exactly 1 squash in `--all` names the row; 0 refs match
  `burst/t_2612122305091004b4`; `git cat-file -t 74112d9f8ab9` -> `fatal: could not
  get object info`; `git fsck --unreachable --no-reflogs` -> empty; the row's
  worktree absent from the 10 active siblings in `burst_work/`; this row's branch
  created from origin/main@`515968e` at 2026-12-13T01:17:02Z; the nineteen companion
  squashes read in-clone (squash column of the wave table); (c) code read
  2026-12-13 (M): the push path force-pushes HEAD (`burst/supervisor.py:167-180`,
  push at `:176`) and on green posts `SEEN: pytest on the branch: <tail> (agent
  <n> s, model <m>)` then `READY <branch> <sha12>` with the sha from
  `git rev-parse HEAD` (`:530-538`, sha at `:532`); the claim call posts by/note
  (`:93-95`); `notes_of` drops the event `at` (`:102-106`); the row branch is
  `burst/<rid>` (`:467`); one parser/writer for the note kinds
  (`superleader/ready_note.py:48`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per
  cell, the chain legs named and the destroyed legs marked NIC; (3) READY->LANDED
  as the 990 s point with its two legs split (757 s queue, 233 s flip); (4) the
  wave-241 table with all twenty seats' READY/squash/done and queue/flip/total
  recomputed in stdlib `datetime`, order and ranges checked, never pooled with
  pair cuts; (5) first-try as a bounded negative sharpened by the payload's own
  two-commit shape quoted from the landed wave234 blob; (6) findings; (7) >= 5
  dated sources; (8) ranked lessons with the winner first; (9) brief CHECK,
  freshness tool and full suite run and pasted below; (10) READY note with
  branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file; evidence table with row
  id + timestamps and stated freezes; >= 5 dated sources inside their classes;
  ranked conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` is absent in this clone (measured in the predecessor:
  `tools/` holds `study_freshness_check.py` only), so FIRST-GO is discharged by
  this note in the file, as in the landed predecessors.

## Question

This seat (git34) was zeroed by the 00:31:16Z landing of its own fill2d row
t_2612122305091004b4, in the middle of a 20-seat burst_lander sweep. What does the
row's note chain prove now — claim, SEEN, READY at/by/sha, LANDED note sha/at —
what is the READY->LANDED latency this cut, was the row first-try, and what should
the fleet do first so the next wave is measured honestly and the zeroed seat is
refilled fast?

Answer in its own terms: the chain closes end-to-end as a 990 s POINT because the
brief's relay carries one READY second (00:14:46Z, tier B) against one LANDED note
(00:31:16Z, tier B) — the converse of the predecessor cut, whose two relayed
seconds forced a band; the squash half is git-provable (`200a47f`, blob `75a5f401`
intact at HEAD, ancestor exit 0) while the pushed tip sha is relayed nowhere in
this brief's allocation and its object is destroyed; the row was first-try in the
FIX sense (exactly one squash names it, no FIX relayed for git34) on >= 2 builder
commits, because its payload's own READY paragraph records a first-added commit
and a restating commit before the push. The one rule that decides what to do
first: in a mass sweep, publish the queue leg and the flip leg separately and
never pool the flip across sweep sizes — this cut's 233 s flip sits in a
231-254 s n=20 band that is sweep note-phase wait, while the queue leg
(194-939 s) carries essentially all of the READY->LANDED variance.

## Evidence table — audited row t_2612122305091004b4

| # | Chain step | Value / instant (2026-12-13, UTC unless dated) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T23:05:09Z (row-id digits `261212230509`) | D | the row existed from that instant | when git34 claimed it |
| E2 | Claim / pickup | worktree branch `burst/t_2612122305091004b4` created at 00:02:24Z, quoted by the landed payload `studies/git34-wave234-landing-1212.md:40-41` (its own reflog read); the branch form `burst/<rid>` matches the code (`burst/supervisor.py:467`) | P + R | the burst claimed the row and opened the seat by 00:02:24Z, 3435 s after filing | the hub claim note's own second (NIC — the board is gitignored and no live read is claimed); anything re-measurable — the branch is absent at freeze (E7) |
| E3 | Claim note (BURST-404 leg) | posted by the hub claim call (`burst/supervisor.py:93-95`); this row's brief was readable (the payload was written and landed), so no 404-mirror wait applied to it; the mirror-404 state at this brief's freeze belongs to other rows (Other open rows) | M (code) + NIC (instance) | the claim carrier exists and is machine-written | the claim note's second, its text, and any BRIEF-MIRROR/AGENT-PULSE instant for this row (NIC) |
| E4 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the brief relays "SEEN+READY 00:14:46Z" | M (code) + B (instant) | the SEEN carrier exists, is machine-written, and shares the single 00:14:46Z relayed second with the READY | the pytest tail itself, the agent seconds and the model (NIC) |
| E5 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:532`; one writer in `superleader/ready_note.py:48`); at 2026-12-13T00:14:46Z; sha not relayed in this allocation — the landed payload's READY paragraph names the first-added sha `74112d9f8ab9` and states the pushed tip is the restating commit (`studies/git34-wave234-landing-1212.md:376-381`) | M (code) + B (at) + P (first-added sha) + NIC (pushed tip sha12) | the row reached READY at the single relayed second 00:14:46Z on a pushed tip whose bytes are the landed blob (E8, E14) | the pushed tip's sha12 and the READY note's full text (NIC — relayed nowhere in this brief, object destroyed at E7) |
| E6 | Builder commits / push count | the landed blob `75a5f401` (+382 -0) is the pushed tip's bytes (M); the payload's own narrative records >= 2 builder commits — a first-added commit `74112d9f8ab9` (+380 -0, `studies/git34-wave234-landing-1212.md:376-378`) and a restating commit that recorded that sha before the first push (`:378-381`) — so the restating commit DID precede the squash this cut; push count >= 1 inferred from B (the READY push) with the upper bound NIC | M + P + B + NIC | at least one push carried the squashed bytes, and the payload was completed (CHECK outputs filled, READY paragraph present) before it was squashed | any second push, any amend instant, the pushed tip sha after `74112d9f8ab9` (NIC) |
| E7 | Destroyed legs | 0 refs match `burst/t_2612122305091004b4` (`git for-each-ref` grep, count 0); `git cat-file -t 74112d9f8ab9b5a6a7dbaa61e3f27ad914e9e4f6` -> `fatal: git cat-file: could not get object info`; `git fsck --unreachable --no-reflogs` -> empty; the worktree is absent from the 10 active siblings in `burst_work/` at the 01:18:50Z freeze | M | every repo-side copy of the readiness half (branch, reflog, objects, worktree) was destroyed between the READY and this freeze; only the landed payload + the relay survive | the delete instant and the deleter (NIC); the retention window's exact width (bounded in F4, not pointed) |
| E8 | Landed squash (LANDED sha) | `200a47f31a262ce3bcdb705867998a1b1ee230a0`, single parent `e300976f`, author == committer, committer `2026-12-12 19:27:23 -0500` = 2026-12-13T00:27:23Z, 1 file `studies/git34-wave234-landing-1212.md` +382 -0, blob `75a5f401b6ed2dc96c8e9a97f9a83b85212831b8` == blob at HEAD, `git merge-base --is-ancestor 200a47f HEAD` exit 0 | M | the row's payload, identity and single file; the lander rewrote the pushed tip (no kept branch, E7) | the builder head: the commit is lander-rewritten |
| E9 | LANDED note | sha `200a47f` (M for the sha), at 2026-12-13T00:31:16Z (B, this allocation's done) | B + M | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_2612122305091004b4` -> 1, `200a47f`); this fill20 brief relays no FIX for git34 (the one FIX chain it relays is git23's, E11) | M + B | a bounded negative for a lead FIX round on this row; multi-commit (E6) is not a FIX round | a FIX that produced no note and no new commit would still be invisible |
| E11 | Wave position | #15 of 20 in all three orders: READY order (B, 00:10:04Z-00:24:34Z), squash order (M, 00:25:43Z-00:27:48Z, 125 s spread), done order (B, 00:29:57Z-00:31:39Z, 102 s spread) — the three orders are identical seat-for-seat; neighbours in-clone: previous squash `e300976f` (git6) 7 s before, next `8a046ff5` (git31) 4 s after; READY neighbours git6 32 s before (00:14:14Z, B), git31 21 s after (00:15:07Z, B) | M + B | the twenty zeroed seats landed as one order-preserving sweep, and the subject sits 15th in every clock | why the lander preserves READY order (no pass rule in this clone) |
| E12 | READY -> LANDED | POINT 990 s: 00:31:16Z minus 00:14:46Z; split: post-READY queue 757 s (READY -> squash 00:27:23Z, M+B, 76.5%) + flip 233 s (00:27:23Z -> 00:31:16Z, M+B, 23.5%); sanity: the READY cannot precede the pickup 00:02:24Z (P), and 990 s > 742 s pickup->READY | B + M | the latency's honest point this cut — the relay carries one READY second, so no band is needed | the push count upper bound (E6); any sub-second hub timing (NIC) |
| E13 | Refill leg (this row) | seat zeroed 00:31:16Z (B) -> probe1 00:33:53Z (157 s, B, OPEN=0) -> probe2 00:36:34Z (161 s later, B, OPEN=0 identical) -> this row filed 00:39:42Z (D, 188 s after probe2, 506 s after the LANDED note) -> branch created 01:17:02Z (R, 2240 s after filing, 2746 s after the LANDED note) | D + B + R | the fill20 wave refiled this seat's row 188 s after the confirming probe; "restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by this filing: the zeroed seat carries this row | the trigger: which clock filed the row (NIC); why branch creation waited 2240 s after filing (NIC) |
| E14 | Payload intactness | blob `75a5f401` at `200a47f` == blob at HEAD; `git diff 200a47f HEAD -- studies/git34-wave234-landing-1212.md` = 0 lines; `git merge-base --is-ancestor 200a47f HEAD` exit 0 | M | the lander squashed exactly the pushed tip's bytes and nothing was lost after landing | equality against any earlier push (`74112d9f8ab9` is not resolvable in this clone, E7; the pushed tip sha12 is NIC, E5) |
| E15 | After-LANDED context (never in this brief's counts) | further landings in-clone between the brief probes (00:36:34Z, B) and this freeze: git15 squash `196ca498` at 00:40:15Z and git42 squash `7018b615` at 00:40:20Z (both M, committer `-0500` converted) — the two rows this brief lists as todo-READY pending the lander; HEAD `515968e` (git44) at 01:10:19Z; scoped landed >= 1046 (cycle241, B) | M + B | the fleet kept draining after the subject landed, and the two pending rows landed after the brief freeze | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`, recomputed this
run, never inherited): filing (D, 2026-12-12T23:05:09Z) -> pickup (P, 00:02:24Z) = **3435 s
(57m15s)**; pickup -> READY (B, 00:14:46Z) = **742 s (12m22s)**; READY -> squash (M,
00:27:23Z) = **757 s (12m37s)**; squash -> LANDED note (M+B, 00:31:16Z) = **233 s (3m53s)**;
READY -> LANDED = **990 s (16m30s)**; filing -> LANDED note = **5167 s (1h26m07s)** — the
filing-to-flip form this seat uses for ages. Pre-READY time is **80.84%** of the row age
(4177 / 5167). The band form of the predecessor cut ([508 s, 509 s] in wave234) and the
148 s pair flip are quoted only for comparison, never averaged with this point.

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch: filed -> branch created | **3435** (57m15s) | 66.48% | D + P |
| work (pre-READY): branch created -> READY | **742** (12m22s) | 14.36% | P + B |
| post-READY queue: READY -> squash | **757** (12m37s) | 14.65% | B + M |
| flip: squash -> LANDED note | **233** (3m53s) | 4.51% | M + B |
| total: filed -> LANDED | **5167** (1h26m07s) | 100% | D + B |

The row this seat audited last cut (wave234, t_2612121930246974ab) aged 12505 s with
95.94% pre-READY. This row's age is **0.41x** that (5167 / 12505); its dispatch leg is
66.48% of the age, so the flip tail (4.51%) is not where the age sits — dispatch and
pre-READY work are, and this cut's work leg (742 s) is only 12m22s once claimed.

## Wave 241 — twenty seats, three clocks, one order

Tier B READY/done relays from this brief's allocations (git38's READY relayed as
~00:15:31Z, hence its queue/total carry the `~`); tier M squash stamps read from this
clone and converted to Z (`git log --all --grep <row>` per seat, recomputed this run).
Queue = READY -> squash; flip = squash -> done; total = READY -> done. The subject row
is bold. Nothing here is pooled with the wave234 pair (n=2) or any earlier cut.

| Pos | Seat | Row id | READY (B) | Squash (M) | done (B) | Queue s | Flip s | Total s |
|---:|---|---|---|---|---|---:|---:|---:|
| 1 | git49 | t_261212223321bf019b | 00:10:04 | 00:25:43 | 00:29:57 | 939 | 254 | 1193 |
| 2 | git17 | t_26121222051422c671 | 00:11:35 | 00:25:50 | 00:30:01 | 855 | 251 | 1106 |
| 3 | git33 | t_261212220517ffe501 | 00:11:51 | 00:26:09 | 00:30:06 | 858 | 237 | 1095 |
| 4 | git9 | t_261212214631c50e5b | 00:12:09 | 00:26:16 | 00:30:11 | 847 | 235 | 1082 |
| 5 | git10 | t_26121221463367969d | 00:12:16 | 00:26:25 | 00:30:19 | 849 | 234 | 1083 |
| 6 | git39 | t_26121222051953166e | 00:12:39 | 00:26:31 | 00:30:23 | 832 | 232 | 1064 |
| 7 | git36 | t_261212221940799e09 | 00:12:54 | 00:26:34 | 00:30:28 | 820 | 234 | 1054 |
| 8 | git8 | t_2612122132210cab4a | 00:12:59 | 00:26:39 | 00:30:35 | 820 | 236 | 1056 |
| 9 | git40 | t_261212221943b0053b | 00:13:03 | 00:26:42 | 00:30:41 | 819 | 239 | 1058 |
| 10 | git5 | t_2612122205032c202f | 00:13:14 | 00:26:48 | 00:30:47 | 814 | 239 | 1053 |
| 11 | git35 | t_261212214640dd83fa | 00:13:16 | 00:26:56 | 00:30:49 | 820 | 233 | 1053 |
| 12 | git7 | t_26121222050643146b | 00:13:21 | 00:27:02 | 00:30:54 | 821 | 232 | 1053 |
| 13 | git32 | t_2612122219391ab039 | 00:13:41 | 00:27:09 | 00:31:05 | 808 | 236 | 1044 |
| 14 | git6 | t_261212220504b0c6eb | 00:14:14 | 00:27:16 | 00:31:10 | 782 | 234 | 1016 |
| **15** | **git34 (this seat)** | **t_2612122305091004b4** | **00:14:46** | **00:27:23** | **00:31:16** | **757** | **233** | **990** |
| 16 | git31 | t_2612122219371eecfb | 00:15:07 | 00:27:27 | 00:31:23 | 740 | 236 | 976 |
| 17 | git38 | t_261212235747a0f13b | ~00:15:31 | 00:27:32 | 00:31:28 | ~721 | 236 | ~957 |
| 18 | git37 | t_2612122219425b626d | 00:16:29 | 00:27:37 | 00:31:34 | 668 | 237 | 905 |
| 19 | git23 | t_26121222460092533a | 00:16:36 | 00:27:42 | 00:31:36 | 666 | 234 | 900 |
| 20 | git41 | t_261212220521361a54 | 00:24:34 | 00:27:48 | 00:31:39 | 194 | 231 | 425 |

Wave numbers, recomputed this run: squash spread **125 s** (00:25:43Z-00:27:48Z,
20 squashes, mean gap 6.6 s); done spread **102 s** (00:29:57Z-00:31:39Z); READY spread
870 s including git41 (392 s across the first nineteen); flip n=20 **231-254 s, median
235.5 s, mean 236.7 s** (range 23 s); queue n=20 194-939 s, **median 819.5 s** (820 s
excluding git41's late READY); total n=20 425-1193 s, median 1053 s. The subject's
990 s is the 6th smallest total of 20 — by sweep position, not by speed: queue falls
almost monotonically along positions 1-19 (939 s down to 666 s) because squashes run
~6.6 s apart while READYs are relayed ~21-32 s apart, so each later READY waits less
for its squash. Payload mix (M): 19 of 20 are study-file additions plus git23's
single-file SL-F edit (`a7946bcb`, E11/F6) — a sweep of 20 one-file landings.
Only these twenty rows' READY/done pairs are relayed in this brief, so the wave series
is n=20 as tabled and is not pooled with prior cuts' n.

## Findings

**F1 — The chain closes with a 990 s POINT, because the relay carried one READY second
this cut.** Claim (pickup 00:02:24Z, P), SEEN+READY 00:14:46Z (B, no sha relayed),
landed squash `200a47f` at 00:27:23Z (M), LANDED note at 00:31:16Z (B): every leg has
a timestamp and the READY leg has exactly one, so READY->LANDED is **990 s**, split
757 s post-READY queue (76.5%) + 233 s flip (23.5%). The predecessor cut published a
[508 s, 509 s] band because its relay carried two seconds; this cut publishes the
point the relay actually decides — publishing a band here would invent ambiguity the
relay does not carry, and picking a point there invented precision it did not.

**F2 — This row's payload was self-contained before the push, again, and is the only
copy of its readiness half that survived.** The landed blob `75a5f401` carries a filled
`## CHECK output` section (full suite 5093 passed, measured on the row) and a READY
paragraph naming the first-added sha `74112d9f8ab9` (+380 -0) with the restating commit
recorded before landing (`studies/git34-wave234-landing-1212.md:345-382`, M). That sha
does not resolve in this clone (E7) and the pushed tip sha12 is relayed nowhere in
this brief (E5, NIC). The payload kept exactly what the branch lost, for the second
consecutive cut on this seat: a study row's readiness evidence lives in its first
pushed bytes or it lives nowhere after landing.

**F3 — The 233 s flip is mass-sweep note-phase wait; the queue leg carries the
variance.** All twenty flips sit in 231-254 s (median 235.5 s, range 23 s) while the
squashes burst in 125 s and the done notes follow in 102 s: a squash's flip is mostly
"wait for the sweep's note phase to reach my position", shrinking 254 s -> 231 s along
the order as the note spread (102 s) is narrower than the squash spread (125 s). The
predecessor pair's 148 s flip (wave234, n=2 with its companion's 181 s) is a different
sweep size and a different mechanism; pooling 233 s with 148 s into one flip series
would manufacture a regression (or a trend) out of sweep size. The queue leg is where
the span lives: 194-939 s (median 819.5 s), and it compresses along the sweep for
positional reasons (F6), so the subject's 757 s queue — below the median because it is
15th, not because it worked faster — must not be read as seat performance.

**F4 — The retention window is per-branch; this cut deletes inside ~48 minutes.** The
audited row's branch is absent at the 2026-12-13T01:18:50Z freeze: dead by **3087 s**
after its squash (00:27:23Z) and by **2854 s** after its LANDED note (00:31:16Z).
The predecessor cut's row was dead by 3956 s after its LANDED note at its freeze.
`git fsck --unreachable --no-reflogs` is empty, so not even unreachable objects
survive: no fixed timer exists (2854 s here, 3956 s there), and each cut states its
own bound at its own named freeze instead of pooling one.

**F5 — First-try in the FIX sense, on >= 2 builder commits, push count >= 1 with a NIC
upper bound.** Exactly one landing squash names the row and this brief relays no FIX
for git34, so the bounded negative holds (E10). The two-commit shape completed here as
in the predecessor: first-added `74112d9f8ab9` (+380), restating commit to the landed
+382 bytes carrying the filled CHECK section, then the READY push — all before the
squash 757 s after the READY (E6). Multi-commit is the row finishing its own payload,
not a lead FIX round; the one genuine FIX chain in this wave is git23's (F6).

**F6 — The zeroing was one 20-seat order-preserving sweep; a pooled rate over it would
mix three different rows.** READY, squash and done orders are identical seat-for-seat
(E11, wave table): positions are sweep arithmetic, so total READY->LANDED falls from
1193 s at position 1 to 900 s at position 19 (git41's late READY, 00:24:34Z, truncates
its queue to 194 s and its total to 425 s) largely because the queue leg compresses
along the order. git23 (position 19, total 900 s) is the wave's one FIX-round row
(RED-push 22:56:15Z -> pulse -> SEEN+READY 00:04:06Z -> FIX 00:11:28Z -> re-READY
00:16:36Z -> LANDED `a7946bcb`, brief B + M squash): its 900 s measures only the
re-READY leg, not a first-try latency. Reporting one wave mean (1008.1 s, n=20) without
naming the positional compression, the FIX leg and the git41 truncation would be
three mechanisms wearing one number.

**F7 — The zero-OPEN census was confirmed twice before the refill, and the refill's
long pole is branch creation, not filing.** Probes 00:33:53Z and 00:36:34Z (161 s
apart, B) both read OPEN=0 for this seat. This row was filed 188 s after the second
probe (506 s after the LANDED note), but its branch was created 2240 s after filing
(2746 s after the LANDED note, R). "Restores open >= 50 and every-seat >= 1"
(Intent, B) is discharged by the filing; the 2240 s filed->branch leg is where a
zeroed seat actually waits — the same shape as the audited row's own 3435 s dispatch
leg (E2), which is 66.48% of its age.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill20 brief (t_2612130039424a1964): audited row t_2612122305091004b4 done 00:31:16Z; SEEN+READY 00:14:46Z [fill2d]; the other nineteen allocations' READY/done pairs [fill13/fill11/fill10/fill3d/fill4d/fill5d/SL-F]; burst_lander swept READY19 + git41 done 00:29:57Z-00:31:39Z; probes 00:33:53Z + 00:36:34Z OPEN=0 identical; scoped landed >= 1046 (cycle241); git15/git42 todo-READY pending; git23 full FIX chain; BURST rows on 404-mirror (fill5e/fill1i/fill7d) | 2026-12-13 | data (0d) | E4-E5, E9, E11-E13, E15; F1, F3, F6, F7; wave table READY/done columns; Other open rows |
| S2 | Landed squash `200a47f31a262ce3bcdb705867998a1b1ee230a0` (tool/git `git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): single parent `e300976f`, author == committer, committer 2026-12-13T00:27:23Z (converted from -0500), 1 file `studies/git34-wave234-landing-1212.md` +382 -0, blob `75a5f401` == blob at HEAD, ancestor exit 0 | 2026-12-13 | tool/git (0d) | E8, E12, E14; F1-F2 |
| S3 | Absence measurements (tool, this clone, read at the 2026-12-13T01:18:50Z freeze): `git for-each-ref` grep for `burst/t_2612122305091004b4` -> 0; `git cat-file -t 74112d9f8ab9b5a6a7dbaa61e3f27ad914e9e4f6` -> `fatal: git cat-file: could not get object info`; `git fsck --unreachable --no-reflogs` -> empty; `git log --all --oneline --grep t_2612122305091004b4` -> exactly 1; the worktree absent from the 10 active siblings in `burst_work/` | 2026-12-13 | tool (0d) | E6-E7, E10; F4, F5 |
| S4 | Pickup of the audited row 00:02:24Z, quoted by the landed payload `studies/git34-wave234-landing-1212.md:40-41` (its reflog read: branch created at 2026-12-13T00:02:24Z) | 2026-12-13 | tool/git (0d) | E2; age decomposition |
| S5 | Landed payload `studies/git34-wave234-landing-1212.md` (the audited row's own vehicle, blob `75a5f401`): its filled `## CHECK output` section (full suite 5093 passed) and its READY paragraph naming first-added sha `74112d9f8ab9` (+380 -0) and the restating commit at lines 345-382 (P + M) | 2026-12-13 | tool (0d) | E5-E6; F2, F5 |
| S6 | Push-path code read (tool, this clone, 2026-12-13): the push path force-pushes HEAD (`burst/supervisor.py:167-180`, push at `:176`) and on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`); the claim call posts by/note (`:93-95`); `notes_of` drops the event `at` (`:102-106`); the row branch is `burst/<rid>` (`:467`); one parser/writer for the note kinds (`superleader/ready_note.py:48`) | 2026-12-13 | tool (0d) | E3-E5; F1 |
| S7 | Wave-241 squash sequence (tool/git, this clone, 2026-12-13): the nineteen companion squashes read by `git log --all --grep <row>` per allocated row (first-parent neighbours of `200a47f` included), committer stamps 00:25:43Z-00:27:48Z converted from -0500; their READY/done relays are S1 | 2026-12-13 | tool/git (0d) | E11; F3, F6; wave table squash column |
| S8 | git23 companion chain (data + tool/git, 2026-12-13): this brief relays `t_26121222460092533a` RED-push 2026-12-12T22:56:15Z -> pulse 00:02:36Z -> SEEN+READY 00:04:06Z -> FIX 00:11:28Z (`opencode.json` outside FILES) -> re-READY 00:16:36Z sha `11d5ce2b7de5` -> LANDED `a7946bcb412f` 00:31:36Z; squash `a7946bcb` read in-clone (committer 00:27:42Z) | 2026-12-13 | data (0d) | E10-E11; F6; wave table pos. 19 |
| S9 | Row-id filing decode method (first 12 digits as YYMMDDHHMMSS UTC), validated 2026-12-10 | 2026-12-10 | method (2y) | E1, E13, E15; age decomposition |
| S10 | `tools/study_freshness_check.py` tool (60-day tool/model/API and 2-year method thresholds, reference from the Study date line; last commit in this clone 2026-12-10) | 2026-12-10 | tool (3d) | source age classes; CHECK |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-13 reference. Proven math (not counted as a source): every
duration, span, ratio, position and class fraction above.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's prior cuts): **G** = moves
the goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** =
measurability created, or a wrong number prevented, on the next similar wave; **D** =
decidable from records that exist today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat of a prior cut's ask (5 = new evidence this cut). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| **1** | **In a mass sweep, publish the queue leg and the flip leg separately and never pool the flip across sweep sizes.** This cut proves the split is load-bearing: queue 194-939 s (median 819.5 s) carries the READY->LANDED variance (425-1193 s, range 768 s) while flip holds 231-254 s (range 23 s) because it is sweep note-phase wait after a 125 s squash burst (F3). Pooling this 233 s flip with the predecessor pair's 148 s into one series manufactures a trend out of sweep size; publishing queue/flip separately per wave, with sweep n named, prevents the next wrong optimisation. | 3 | 5 | 5 | 5 | 5 | **23** |
| 2 | **Publish READY->LANDED in the form the relay carries: a point when one READY second is relayed, a band when two are.** This cut is the point case (990 s, one second at 00:14:46Z); the predecessor was the band case ([508 s, 509 s], two seconds). Briefs relaying a READY instant should carry every relayed second, and the study publishes exactly that form (F1). | 3 | 5 | 5 | 5 | 4 | **22** |
| 3 | **Keep the payload self-contained before the first push: the READY sha and the CHECK outputs go in the first pushed bytes, because after the squash the readiness half exists only in the payload and the relay.** Proved a second consecutive cut on this seat: blob `75a5f401` carries the filled CHECK section and the first-added-sha READY paragraph (F2) while the pushed objects are destroyed (E7) and the tip sha12 is relayed nowhere (E5). Ranked below the new lessons only because wave234 already asked it. | 4 | 5 | 5 | 5 | 1 | **20** |
| 4 | **State the retention window per branch at a named freeze, never pooled into one number.** Dead by 2854 s after LANDED here (3087 s after squash) at 2026-12-13T01:18:50Z, vs 3956 s in the predecessor cut; `fsck` empty both times (F4). | 2 | 4 | 5 | 5 | 3 | **19** |
| 5 | **Refill on the double probe, and publish the filed->branch leg beside the flip.** Probes 157 s/161 s apart both OPEN=0; filed 188 s after probe2 but branch created 2240 s after filing (F7, E13): the filing is fast, the dispatch is the wait a zeroed seat feels. | 4 | 3 | 4 | 4 | 3 | **18** |

**Winner: lesson 1 first — publish queue and flip separately per sweep, never pool flip
across sweep sizes.**
First executable step: (a) this file's wave table is the template — the next mass-wave
study for any seat publishes per-seat queue/flip/total with sweep n and named
mechanisms (positional queue compression, FIX legs, late-READY truncations) before
any pooled number; (b) briefs relaying READY instants carry the single hub second when
the board has it, or both seconds when it relays two (lesson 2); (c) lessons 3-5 are
reporting rules on the next landing studies (this file follows them: self-contained
payload via the restating commit below, retention at a named freeze, refill legs
published), no code and no new rule on the lander.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill20 brief, cited at its 2026-12-13T00:36:34Z probe and never
re-measured: todo-READY pending lander — git15 (00:28:06Z), git42 (00:30:20Z); BURST
rows claimed on the 404-mirror (fill5e/fill1i/fill7d briefs, mirrors arriving) — a
claimed row whose brief is not readable waits for BRIEF-MIRROR or a leader slice
rather than rebuilding the brief; git23's FIX round-2 LANDED 00:31:36Z completing its
chain (S8); scoped landed >= 1046 (cycle241). None of these is this row's work and
none is re-counted here. After-freeze context measured in-clone (E15, tier M): git15
and git42 squashed at 00:40:15Z/00:40:20Z, after the brief freeze — evidence the
pending rows landed, never part of the wave-241 n=20 above.

## Risks

- Hub instants (the READY 00:14:46Z, the done_at 00:31:16Z, both probes, the nineteen
  companions' READY/done relays, the git23 chain, other-open-rows, scoped landed) are
  brief-relayed, not read from a live board this run.
- The pushed tip sha12 is relayed nowhere in this brief (NIC, E5); "first-try" is a
  bounded negative about FIX rounds, not a push count, and the push count's upper
  bound is NIC (E6).
- Filing instants rest on the row-id decode (S9); every age and cohort leg inherits
  that proxy.
- The pickup (00:02:24Z) is P-quoted from the landed wave234 payload's reflog read;
  that file is in-clone, but the audited branch's own reflog is gone (E7).
- git38's READY is relayed as ~00:15:31Z, so its queue/total in the wave table carry
  the `~`; the wave medians/ranges move by at most that relay's slack if the exact
  second differed.
- The wave-241 series (n=20) mixes one FIX-round leg (git23, re-READY only) and one
  late-READY truncation (git41); F6 names both and no pooled mean is used as evidence
  for a per-seat claim.
- The retention bounds (2854 s / 3087 s) rest on one freeze instant for this branch;
  the delete instant and the deleter are NIC.
- The pre-existing harness edit to `opencode.json` (session seat config, present at
  the freeze before this row's first edit) is not this row's work; it stays unstaged
  and excluded from the committed diff, which lists only this studies file.

## FILES

studies/git34-wave241-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave241-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave241-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row.

## CHECK output (measured, not claimed)

- **G0 stand-down (Done-when 0):** `test -e studies/git34-wave241-landing-1212.md` ->
  absent before the first edit; `git log --all --oneline --
  studies/git34-wave241-landing-1212.md | wc -l` -> `0`; the brief CHECK before the
  first edit failed red (exit 2, file absent). PASS — nothing stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git34-wave241-landing-1212.md` -> `41`. PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py studies/git34-wave241-landing-1212.md` -> `studies/git34-wave241-landing-1212.md: dated=20 oldest=2026-12-10 reference=2026-12-13`, exit `0`, no STALE line. PASS.
- **G3 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 239.88s (0:03:59)` (checker sub-agent run on this working tree with this file
  present at the first-added commit), exit `0`. PASS.
- **G4 git status (Done-when 2):** committed diff at the first-added commit lists
  only `studies/git34-wave241-landing-1212.md` (1 file +395 -0); `git status
  --porcelain` -> ` M opencode.json` (pre-existing harness session edit, present
  before this row's first edit, unstaged and excluded from the committed diff).
  PASS.
- **G5 spot-verifications (checker sub-agent + builder freeze run):** squash
  `200a47f` parent `e300976f` CONFIRMED; `cat-file 74112d9f8ab9` fatal CONFIRMED;
  `--grep t_2612122305091004b4` count 1 CONFIRMED; blob `75a5f401` at squash ==
  blob at HEAD CONFIRMED; `fsck --unreachable --no-reflogs` empty at the freeze
  run CONFIRMED.

Measured on this working tree and pasted verbatim; the restating commit on this row
adds the first-added sha to the READY note.

## READY

READY: branch `burst/t_2612130039424a1964`; first-added sha
`3dce49e6728f45578e687364758849d53f2ee81e` — the commit that first added this file
alone (1 file +395 -0), recorded here by this restating commit before the first
push. The pushed tip is the restating commit, whose sha12 the push path's READY
note records, and the lander rewrites it on landing. The brief
CHECK, freshness tool and full-suite outputs above go on the row note with the READY,
per Done-when 3.
