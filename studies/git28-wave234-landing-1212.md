# git28 wave234 landing 1212: row t_261212184918174a48 — SEEN+READY in todo 2026-12-12T22:47:22Z (sha 35a03e77cd8f, poolside model) -> landed squash c0fb56a 22:55:42Z -> LANDED note 22:58:43Z: READY->LANDED closes as a 681 s point (500 s queue + 181 s flip), first-try in the FIX sense, and a payload whose CHECK numbers and row-id placeholder did not survive landing intact

Study date: 2026-12-13
Slug: `git28-wave234-landing-1212` · Seat: git28 · This (fill2d) row: t_26121223050795e3d0
Audited row: t_261212184918174a48 (SL-GOAL fill7 — the row id decodes to its
2026-12-12T18:49:18Z filing; this seat's wave212 study was landed by that row)
Vehicle landed by the audited row: `studies/git28-wave212-landing-1212.md` (commit
`c0fb56a029ebb83b489a3b4df1b77a812313c59d`, 1 file +260 -0)

FILES: `studies/git28-wave234-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured this run)

`test -e studies/git28-wave234-landing-1212.md` -> absent at first read;
`git log --all --oneline -- studies/git28-wave234-landing-1212.md | wc -l` -> 0. (`ls
studies/ | grep -c wave234` -> 1, the companion git34 file, expected for the pair.)
No row landed this slug first, so nothing is stood down and this file is written. The
brief CHECK run before the first edit failed red on the absent file
(`grep: ... No such file or directory`, exit 2) — the red state of Done-when 1.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill2d brief t_26121223050795e3d0 — the
  burst_lander landed rows done at 2026-12-12T22:58:43Z (this audited row) and
  2026-12-12T22:58:49Z (git34, t_2612121930246974ab), zeroing both seats; leader
  probes 2026-12-12T23:00:42Z and 2026-12-12T23:02:52Z read OPEN=0 for each seat,
  stable; its allocation relays the audited row's SEEN+READY in todo at 22:47:22Z
  with sha 35a03e77cd8f, poolside model [fill7]; scoped landed >= 1008 (cycle234);
  its other-open-row list is quoted at that instant.
- Repo freeze (tier M): this worktree HEAD is `515968e353b54325358e1757e39c21c7df61283f`
  (committer 2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z); the audited squash
  `c0fb56a` is an ancestor of HEAD (`git merge-base --is-ancestor c0fb56a HEAD`, exit 0).
- Wall-clock freeze (tier M, `date -u`): the absence measurements were read at
  2026-12-13T01:19:33Z; the retention bounds below are stated against that named
  instant, never smoothed.
- Wave-234 clocks: audited row filed 18:49:18Z (tier D), pickup NIC (E2); READY
  22:47:22Z (tier B, one relayed second); landed squash 22:55:42Z (tier M, committer
  `2026-12-12 17:55:42 -0500` converted); LANDED note 22:58:43Z (tier B); probes
  23:00:42Z + 23:02:52Z (tier B); this row filed 23:05:07Z (tier D, row-id decode
  `261212230507`) and picked up 2026-12-13T01:17:23Z (tier R, this worktree's reflog,
  epoch 1797124643).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`log`/`for-each-ref`/
numstat/reflog/`cat-file`/`fsck`/`date -u`). **R** = reflog-measured (a local worktree
reflog entry; folded under M, named where it is the only source of an instant).
**B** = brief-relayed hub clock (no live board read is claimed this run; the board is
gitignored, so every hub instant below is B or NIC). **D** = row-id decode (first 12
digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py` method note). **P** = quoted by a landed
payload in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit this seat's just-landed row t_261212184918174a48 (brief: done_at
  2026-12-12T22:58:43Z, SEEN+READY in todo 22:47:22Z, sha 35a03e77cd8f, poolside
  model, fill7): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN
  pytest line -> READY at/by/sha -> LANDED note sha/at, the READY->LANDED latency,
  first-try or FIX rounds, then >= 5 dated sources and a ranked fleet lesson (first
  = do first). Cite row ids + note timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain instead of rebuilding the method. The
  audited row's payload is `studies/git28-wave212-landing-1212.md` (2026-12-12),
  which fixed the tier key and this seat's chain form; the paired audit
  `studies/git34-wave234-landing-1212.md` (2026-12-12) fixed the pair table and the
  band form for a two-second relay. This file adds only what is new: (a) this cut
  relays ONE READY second, so READY->LANDED closes as a 681 s point, not a band;
  (b) this row's payload was only PARTLY self-contained at landing — its CHECK
  section is filled but its quoted counts do not match the landed blob measured
  now, its READY stanza names a truncated `t_261212184914xxx` branch and no sha,
  and the full row id appears 0 times in the payload; (c) the claim/pickup leg is
  NIC here (the payload quotes no reflog pickup, unlike the companion's), so the
  age decomposition cannot split dispatch from pre-READY work; (d) the retention
  bound is restated at a 2026-12-13 freeze.
- DATA: (a) brief clocks (B): audited row done 22:58:43Z; SEEN+READY in todo
  22:47:22Z sha 35a03e77cd8f (poolside model); probes 23:00:42Z + 23:02:52Z OPEN=0
  stable; companion git34 row t_2612121930246974ab done 22:58:49Z (SEEN+READY
  22:50:20/21Z sha e5d69b0f02e3) [fill19]; scoped landed >= 1008 (cycle234);
  "restores open >= 50 and every-seat >= 1"; each study sized 15-60 min; studyreq
  row t_261212223932036a8f (git1 reconcile-methods): mirror arrived 22:46:06Z,
  awaiting SEEN — do not touch; BURST rows claimed on 404-mirror
  (fill10/13/11/3d/fill5d briefs); (b) measured in this clone 2026-12-12/13 (M/R):
  squash `c0fb56a` (single parent `a5f860d`, author == committer, committer
  22:55:42Z, 1 file +260 -0, blob `54d8410e` == blob at HEAD, ancestor exit 0);
  exactly 1 squash in `--all` names the row; 0 refs match
  `burst/t_261212184918174a48`; `git cat-file -t 35a03e77cd8f` -> `fatal: Not a valid
  object name` (exit 128); `git fsck --unreachable --no-reflogs` -> empty (0 lines);
  the row's worktree absent from the 10 active siblings in `burst_work/`; the
  payload's quoted CHECK counts re-measured on the landed blob (grep 42 lines,
  freshness dated=11, vs the payload's own 51 / dated=13 at its lines 239-243);
  this row's branch created from origin/main@`515968e` at 2026-12-13T01:17:23Z
  (R, epoch 1797124643); (c) code read 2026-12-12 (M): the push path force-pushes
  HEAD (`burst/supervisor.py:167-180`, push at `:176`) and on green posts `SEEN:
  pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch>
  <sha12>` with the sha from `git rev-parse HEAD` (`:530-538`, sha at `:532`); the
  claim call posts by/note (`:93-95`); `notes_of` drops the event `at`
  (`:102-106`); the row branch is `burst/<rid>` (`:467`); one parser/writer for the
  note kinds (`superleader/ready_note.py:48`, `ready()`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per
  cell, the chain legs named and the destroyed/NIC legs marked; (3) READY->LANDED
  as the 681 s point with its two legs split (500 s queue, 181 s flip); (4) the
  paired-drain table with lags recomputed in stdlib `datetime`; (5) first-try as a
  bounded negative; (6) payload-intactness audited against the landed blob, not
  the payload's own claims; (7) findings; (8) >= 5 dated sources; (9) ranked
  lessons with the winner first; (10) brief CHECK, freshness tool and full suite
  run and pasted below; (11) READY note with branch/sha + CHECK output.
- DONE-10/10: committed diff lists only this studies file; evidence table with row
  id + timestamps and stated freezes; >= 5 dated sources inside their classes;
  ranked conclusion with a named first step; brief CHECK >= 5; suite green.
  `tools/test_study_door.py` is absent in this clone (measured: `tools/` holds
  `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the
  file, as in the landed predecessors.

## Question

This seat (git28) was zeroed by the 22:58:43Z landing of its own fill7 row
t_261212184918174a48, the same minute its neighbour git34's row landed. What does
the row's note chain prove now — claim, SEEN, READY at/by/sha, LANDED note sha/at —
what is the READY->LANDED latency this cut, was the row first-try, and what should
the fleet do first so the next wave is measured honestly and the zeroed seat is
refilled fast?

Answer in its own terms: the chain closes end-to-end with a 681 s POINT because
the brief's todo-lane relay carries exactly one READY second (22:47:22Z, tier B)
against one LANDED note (22:58:43Z, tier B) — the companion cut needed a band
because its relay carried two seconds; the squash half is git-provable
(`c0fb56a`, blob `54d8410e` intact at HEAD, ancestor exit 0) while the pushed sha
`35a03e77cd8f` is a relayed string whose object is destroyed; the row was
first-try in the FIX sense (exactly one squash names it, no FIX relayed), with
the builder-commit count NIC because the payload records no first-added sha. The
one rule that decides what to do first: a payload is not self-contained because
its CHECK section is filled — the numbers in it must match the landed blob, the
full row id must appear in it, and the READY stanza must name the pushed sha;
this row's payload did none of the three completely, and the landing preserved
the defects exactly.

## Evidence table — audited row t_261212184918174a48

| # | Chain step | Value / instant (2026-12-12, UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T18:49:18Z (row-id digits `261212184918`) | D | the row existed from that instant | when git28 claimed it |
| E2 | Claim / pickup | NIC: the landed payload `studies/git28-wave212-landing-1212.md` quotes no reflog/branch-created pickup for this row (grep for reflog/pickup/branch-created -> no hit), and the audited branch/worktree are destroyed (E7); the branch form `burst/<rid>` matches the code (`burst/supervisor.py:467`) | M (code) + NIC (instant) | the claim carrier exists and is machine-written | the pickup instant, the hub claim note's second, and any split of the 14284 s filed->READY leg into dispatch vs work |
| E3 | Claim note (BURST-404 leg) | posted by the hub claim call (`burst/supervisor.py:93-95`); this row's brief was readable (the payload was written and landed), so no 404-mirror wait applied to it; the mirror-404 state at this brief's freeze belongs to other rows (Other open rows) | M (code) + NIC (instance) | the claim carrier exists and is machine-written | the claim note's second, its text, and any BRIEF-MIRROR/AGENT-PULSE instant for this row (NIC) |
| E4 | SEEN pytest line | `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` posted by the push path on green (`burst/supervisor.py:537`); the brief relays "SEEN+READY in todo 22:47:22Z" and the allocation relays model `poolside` | M (code) + B (instant/model) | the SEEN carrier exists, is machine-written, and shares the 22:47:22Z instant relay with the READY | the pytest tail itself, the agent seconds, and whether `poolside` is the SEEN's model string verbatim (both B-only) |
| E5 | READY at / by / sha | `READY <branch> <sha12>` (`burst/supervisor.py:538`; sha from `git rev-parse HEAD` at `:532`; one writer in `superleader/ready_note.py:48`); at 2026-12-12T22:47:22Z, in the todo lane; sha 35a03e77cd8f | M (code) + B (at/by/sha) | the row reached READY at 22:47:22Z carrying sha 35a03e77cd8f, and the note lands in the todo (ready) lane | the READY note's full hub-side text; the pushed tip after the first push (NIC — its object is absent, E7) |
| E6 | Builder commits / push count | the landed blob `54d8410e` (+260 -0) is the pushed tip's bytes (M); the payload's READY stanza (`studies/git28-wave212-landing-1212.md:252-256`) names branch `burst/t_261212184914xxx` and NO sha ("tip sha ... recorded on the row note by the supervisor push"), and records no first-added commit — unlike the companion payload, which names a first-added sha; push count >= 1 inferred from B (the READY push) with the upper bound NIC | M + P + B + NIC | at least one push carried the squashed bytes | the builder-commit count, any second push, any amend instant, any sha after 35a03e77cd8f (all NIC) |
| E7 | Destroyed legs | 0 refs match `burst/t_261212184918174a48` (`git for-each-ref` grep, count 0); `git cat-file -t 35a03e77cd8f` -> `fatal: Not a valid object name`, exit 128; `git fsck --unreachable --no-reflogs` -> empty (0 lines); the worktree is absent from the 10 active siblings in `burst_work/` | M | every repo-side copy of the readiness half (branch, reflog, objects, worktree) was destroyed between the READY and this freeze; only the landed payload + the relay survive | the delete instant and the deleter (NIC); the retention window's exact width (bounded in F4, not pointed) |
| E8 | Landed squash (LANDED sha) | `c0fb56a029ebb83b489a3b4df1b77a812313c59d`, single parent `a5f860d`, author == committer, committer `2026-12-12 17:55:42 -0500` = 22:55:42Z, 1 file `studies/git28-wave212-landing-1212.md` +260 -0, blob `54d8410e282f4ffd85a603da31a7c234b46563c3` == blob at HEAD, `git merge-base --is-ancestor c0fb56a HEAD` exit 0 | M | the row's payload, identity and single file; the squash subject names seat git28 + the full audited row id; the lander rewrote the pushed tip (no kept branch, E7) | the builder head: the commit is lander-rewritten |
| E9 | LANDED note | sha `c0fb56a` (M for the sha), at 2026-12-12T22:58:43Z (B) | B + M | the row left the seat at this instant and the note names the squash | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 landing squash in `--all` names the row (`git log --all --oneline --grep t_261212184918174a48` -> 1, `c0fb56a`); this fill2d brief relays no FIX for git28 | M + B | a bounded negative for a lead FIX round on this row | a FIX that produced no note and no new commit, and the builder-commit count (E6) |
| E11 | Paired position | #1 of the 22:55:42Z-22:56:21Z pair: companion `f27405c` git34 fill19 (t_2612121930246974ab) squashed 22:56:21Z, 39 s after the subject; gap from the previous first-parent landing `a5f860d` (feed, 22:45:59Z) 583 s before the subject; gap to the next first-parent landing `39440db` (git18 fill13, 23:10:36Z) 894 s after the subject squash; LANDED notes 6 s apart (22:58:43Z subject, 22:58:49Z companion, B) | M + B | the two zeroed seats landed as one drain pair, not a steady cadence | why the pair's notes sit 6 s apart while their squashes sit 39 s apart (NIC — no pass rule in this clone) |
| E12 | READY -> LANDED | POINT 681 s: 22:58:43Z minus 22:47:22Z; split: post-READY queue 500 s (READY -> squash 22:55:42Z, M+B) + flip tail 181 s (22:55:42Z -> 22:58:43Z, M+B) | B + M | the latency's honest point this cut — one relayed READY second, so no band is needed and none is manufactured | the push count upper bound (E6); which hub-side second the relay rounded (NIC) |
| E13 | Refill leg (this row) | seat zeroed 22:58:43Z (B) -> probe1 23:00:42Z (119 s, B, OPEN=0) -> probe2 23:02:52Z (130 s later, B, OPEN=0 stable) -> this row filed 23:05:07Z (D, 135 s after probe2, 384 s after the LANDED note) -> pickup 2026-12-13T01:17:23Z (R, 7936 s after filing, 8320 s after the LANDED note) | D + B + R | the fill2d wave refiled this seat's row 135 s after the confirming probe; "restores open >= 50 and every-seat >= 1" (Intent, B) is discharged by this filing: the zeroed seat carries this row | the trigger: which clock filed the row (NIC); why pickup waited 7936 s after filing (NIC) |
| E14 | Payload intactness | blob `54d8410e` at `c0fb56a` == blob at HEAD; `git diff c0fb56a HEAD -- studies/git28-wave212-landing-1212.md` = 0 lines; `git merge-base --is-ancestor c0fb56a HEAD` exit 0; BUT the payload's own CHECK claims (grep `51`, freshness `dated=13`, its lines 239-243) do not match the landed blob re-measured now (grep 42 dated lines, freshness `dated=11 oldest=2026-12-09`, exit 0), and the full audited row id occurs 0 times in the payload (its header/READY branch carry the truncated `t_261212184914xxx`, lines 4 and 252) | M | the lander squashed exactly the pushed tip's bytes and nothing was lost after landing; the blob's defects are the builder's, preserved verbatim | equality against any earlier push (`35a03e77cd8f` is not resolvable in this clone, E7); why the quoted counts differ (NIC — earlier draft or counting method) |
| E15 | After-LANDED context (never in this brief's counts) | further landings in-clone before this row's pickup: `39440db` git18 fill13 (23:10:36Z), `90fa338` git1 studyreq reconcile-methods (23:25:28Z), `44418ea` git11 fill10 (23:40:30Z); scoped landed >= 1008 (cycle234, B) | M + B | the fleet kept draining after the subject landed | any hub instant for those rows beyond the git clocks |

Derived intervals for the audited row (tiers labelled; stdlib `datetime`, recomputed this
run, never inherited): filing (D, 18:49:18Z) -> READY (B, 22:47:22Z) = **14284 s
(3h58m04s)**; READY -> squash (M, 22:55:42Z) = **500 s (8m20s)**; squash -> LANDED
note (M+B, 22:58:49Z companion excluded; subject 22:58:43Z) = **181 s (3m01s)**;
READY -> LANDED = **681 s (11m21s)**; filing -> LANDED note = **14965 s (4h09m25s)**
— the filing-to-flip form this seat uses for ages. The dispatch leg cannot be
split: pickup is NIC (E2), so filed->READY is reported whole, never apportioned
by assumption. Pre-READY time is **95.45%** of the row age (14284 / 14965). The
point form of this cut and the band form of the companion cut ([508 s, 509 s])
are quoted only for comparison, never averaged.

### Age decomposition (legs measured this run, tiers per cell)

| Leg | Seconds | Share of age | Tier |
|---|---:|---:|---|
| dispatch + work (pre-READY): filed -> READY | **14284** (3h58m04s) | 95.45% | D + B |
| post-READY queue: READY -> squash | **500** (8m20s) | 3.34% | B + M |
| flip: squash -> LANDED note | **181** (3m01s) | 1.21% | M + B |
| total: filed -> LANDED | **14965** (4h09m25s) | 100% | D + B |

The companion git34 row aged 12505 s (filed 19:30:24Z D -> done 22:58:49Z B); this
row's age is **1.197x** that. Its flip leg is 1.21% of the age, so the flip tail
is not where the age sits — the pre-READY leg (95.45%, dispatch split NIC) is.
The two are compared, never pooled.

## The drain pair — two zeroed seats, squashes 39 s apart, notes 6 s apart

Tier M squash stamps read from this clone and converted to Z; tier B `done_at` and
READY relays from this brief; tier D filing from row-id digits. The pair is linear
on first-parent: `f27405c`'s parent is `c0fb56a`, whose parent is `a5f860d` (feed).

| Pos | Seat | Class / fill | Row id | Squash | Squash (M, Z) | done_at (B, Z) | flip lag (s) | READY->LANDED (s) |
|---:|---|---|---|---|---|---|---:|---|
| **1** | **git28 (this seat)** | **study fill7** | **t_261212184918174a48** | **c0fb56a** | **22:55:42** | **22:58:43** | **181** | **681 (READY 22:47:22Z, B)** |
| 2 | git34 | study fill19 | t_2612121930246974ab | f27405c | 22:56:21 | 22:58:49 | 148 | [508, 509] (READY 22:50:20/21Z, B) |

Pair numbers, recomputed this run: inter-squash gap **39 s**; LANDED-note gap **6 s**
(22:58:43Z -> 22:58:49Z); gap from the previous first-parent landing (`a5f860d` feed,
22:45:59Z) **583 s**; gap to the next (`39440db` git18 fill13, 23:10:36Z) **894 s**
from the subject squash; payload mix (M): **2 of 2 study-file additions** in the
pair (subject +260 -0 at `c0fb56a`; companion +466 -0). Only these two rows'
LANDED notes are relayed in this brief, so the pair's flip-lag series is n=2
(181 s, 148 s; mean 164.5 s) and is not pooled with prior cuts' n.

## Findings

**F1 — The chain closes with a 681 s POINT, because the relay carries one READY
second this cut.** SEEN+READY in todo 22:47:22Z with sha 35a03e77cd8f (B), landed
squash `c0fb56a` at 22:55:42Z (M), LANDED note at 22:58:43Z (B): every timed leg
has a single value, so READY->LANDED is **681 s**. The companion cut published a
band ([508 s, 509 s]) because its relay carried two READY seconds; this seat's
wave212 subject published no point at all because its READY second was NIC
(`notes_of` drops the event `at`, `burst/supervisor.py:102-106`). The form —
point, band, or bound — is decided by what the relay carries, never by preference.

**F2 — This row's payload was filled but NOT intact: its CHECK numbers and its
row-id join key did not survive as written.** The landed blob `54d8410e` carries
a filled `## CHECK` section claiming grep `51` and freshness `dated=13`
(`studies/git28-wave212-landing-1212.md:239-243`), but the same blob re-measured
now gives grep 42 dated lines and `dated=11 oldest=2026-12-09` (E14); its READY
stanza names branch `burst/t_261212184914xxx` and no sha (`:252-256`), and the
full audited row id `t_261212184918174a48` occurs **0 times** in the payload
(grep count 0) — the truncated placeholder at `:4` and `:252` decodes 4 s before
the row's filing (18:49:14Z vs 18:49:18Z, D). The companion cut's payload named
its first-added sha and kept its CHECK numbers; the git43 sibling cut lost its
readiness half entirely. This cut is the middle case: present, filled, and
quietly wrong in exactly the fields a later audit joins on. A landed payload is
evidence only for the bytes it carries, re-measured — never for the numbers it
asserts about itself.

**F3 — READY->LANDED decomposes 500 s post-READY queue (73.42%) + 181 s flip
(26.58%); the flip tail is not where the age sits.** The 181 s tail sits above
the wave216 cohort band 135-155 s quoted by the companion audit and beside the
pair's own n=2 mean 164.5 s — still too small for a trend claim. The flip leg is
1.21% of the 14965 s age; the pre-READY leg is 95.45% with its dispatch split
NIC (E2). Effort on the flip tail buys at most 26.58% of the READY->LANDED span
and 1.21% of the age; the queue leg (500 s, measured nowhere else this wave) and
the pre-READY leg are the larger, less-measured legs.

**F4 — The retention window is per-branch; this cut deletes inside ~2.3 hours.**
The audited row's branch is absent at the 2026-12-13T01:19:33Z freeze: dead by
**8631 s** after its squash (22:55:42Z) and by **8450 s** after its LANDED note
(22:58:43Z). The companion cut's row was dead by 3956 s after its LANDED note at
its earlier freeze; the git43 sibling by 2912 s. `git fsck --unreachable
--no-reflogs` is empty, so not even unreachable objects survive: no fixed timer
exists (8450 s here, 3956 s there, 2912 s in the sibling), and each cut states
its own bound at its own named freeze instead of pooling one.

**F5 — First-try in the FIX sense, builder-commit count NIC.** Exactly one
landing squash names the row and this brief relays no FIX for git28, so the
bounded negative holds (E10). Unlike the companion cut — whose payload records
a first-added commit and a restating commit before the push — this payload
records no builder commits at all (E6), so "multi-commit" is neither proved nor
refuted here; push count is >= 1 with a NIC upper bound. First-try is a bounded
negative about lead FIX rounds, not a commit count.

**F6 — The zeroing was a pair; a pooled land rate over the pair would mix two
fills.** Squashes 39 s apart, LANDED notes 6 s apart, gaps of 583 s before and
894 s after (E11): a drain burst of 2 study landings, one file each. The
flip-lag series is n=2 (181 s subject, 148 s companion) and the READY->LANDED
series is n=2 (681 s subject point, [508 s, 509 s] companion band); neither is
pooled with prior cuts' n here.

**F7 — The zero-OPEN census was confirmed twice before the refill, and the
refill's long pole is pickup, not filing.** Probes 23:00:42Z and 23:02:52Z
(130 s apart, B) both read OPEN=0 for this seat. This row was filed 135 s after
the second probe (384 s after the LANDED note), but picked up 7936 s after
filing (8320 s after the LANDED note). "Restores open >= 50 and every-seat >= 1"
(Intent, B) is discharged by the filing; the 7936 s dispatch leg is where a
zeroed seat actually waits — and, unlike the companion's filing->pickup leg
(3435 s), this refill row's leg is reflog-measured this run (R), not quoted.

**F8 — The claim/pickup leg is NIC this cut, so the largest leg cannot be
split.** 95.45% of the age sits filed->READY (E12 decomposition), but the
payload quotes no pickup instant (E2) and the branch that held the reflog is
destroyed (E7). The companion cut split its age 36.64% dispatch / 59.30% work
from a payload-quoted pickup; this cut cannot, and any dispatch share printed
for it would be invented. The leg that dominates the age is exactly the leg the
landed bytes do not carry.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill2d brief (t_26121223050795e3d0): audited row t_261212184918174a48 done 22:58:43Z; SEEN+READY in todo 22:47:22Z sha 35a03e77cd8f, poolside model [fill7]; companion git34 row t_2612121930246974ab done 22:58:49Z (SEEN+READY 22:50:20/21Z sha e5d69b0f02e3) [fill19]; probes 23:00:42Z + 23:02:52Z OPEN=0 stable; scoped landed >= 1008 (cycle234); "restores open >= 50 and every-seat >= 1"; studyreq row t_261212223932036a8f mirror arrived 22:46:06Z awaiting SEEN; BURST rows claimed on 404-mirror (fill10/13/11/3d/fill5d) | 2026-12-12 | data (0d) | E4-E5, E9, E11-E13, E15; F1, F6, F7; Other open rows |
| S2 | Landed squash `c0fb56a029ebb83b489a3b4df1b77a812313c59d` (tool/git `git show -s`/`--stat`/`--numstat`/`rev-parse`, this clone): single parent `a5f860d`, author == committer, committer 22:55:42Z, 1 file `studies/git28-wave212-landing-1212.md` +260 -0, blob `54d8410e` == blob at HEAD, ancestor exit 0 | 2026-12-12 | tool/git (0d) | E8, E14; F2 |
| S3 | Absence measurements (tool, this clone, read at the 2026-12-13T01:19:33Z freeze): `git for-each-ref` grep for `burst/t_261212184918174a48` -> 0; `git cat-file -t 35a03e77cd8f` -> `fatal: Not a valid object name` (exit 128); `git fsck --unreachable --no-reflogs` -> empty; `git log --all --oneline --grep t_261212184918174a48` -> exactly 1; the worktree absent from the 10 active siblings in `burst_work/` | 2026-12-13 | tool (0d) | E6-E7, E10; F4, F5 |
| S4 | Landed payload `studies/git28-wave212-landing-1212.md` (the audited row's own vehicle, blob `54d8410e`): its header `t_261212184914xxx` at line 4, its CHECK claims (grep 51, freshness dated=13) at lines 239-243, its READY stanza at lines 252-256, and the absence of any reflog/pickup quote or full-row-id occurrence (P + M, re-measured this run) | 2026-12-12 | tool (0d) | E2, E6, E14; F2, F5, F8 |
| S5 | Companion paired audit `studies/git34-wave234-landing-1212.md` (landed payload in this clone): the pair table, the [508 s, 509 s] band form, the wave216-cohort flip band 135-155 s, and its payload-quoted pickup method (P + M) | 2026-12-12 | tool (0d) | E11-E12; F1, F3, F6, F8 |
| S6 | Push-path code read (tool, this clone, 2026-12-12): the push path force-pushes HEAD (`burst/supervisor.py:167-180`, push at `:176`) and on green posts `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` then `READY <branch> <sha12>` (`:530-538`, sha from `git rev-parse HEAD` at `:532`); the claim call posts by/note (`:93-95`); `notes_of` drops the event `at` (`:102-106`); the row branch is `burst/<rid>` (`:467`); one parser/writer for the note kinds (`superleader/ready_note.py:48`) | 2026-12-12 | tool (0d) | E2-E5; F1 |
| S7 | Prior audit for the point/flip/retention series (tool, landed payload in this clone): `studies/git43-wave233-landing-1212.md` (READY->LANDED point 828 s; flip lags 135-155 s n=3; retention dead by 2912 s after LANDED; payload lost its readiness half), as quoted by S5 | 2026-12-12 | tool (0d) | E12; F1, F3, F4 |
| S8 | Refill pickup of this row (tool/git, this clone): worktree reflog `branch: Created from origin/main` at epoch 1797124643 = 2026-12-13T01:17:23Z for branch `burst/t_26121223050795e3d0` (R) | 2026-12-13 | tool/git (0d) | E13; F7 |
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
| **1** | **Make the payload provably self-contained before the first push, and re-measure it after: the CHECK numbers quoted in the file must match the file's own landed blob, the full row id must appear in it, and the READY stanza must name the pushed sha.** This row is the proved counter-case: filled CHECK section, yet grep quoted 51 vs 42 measured and dated 13 vs 11 (F2), row id truncated to `t_261212184914xxx` with 0 full-id occurrences, READY stanza sha-less. One rule: filled is not intact — a payload is self-contained only when a later reader re-measuring the blob gets the same numbers and the same join key. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Publish READY->LANDED in the form the relay carries — point for one second, band for two, bound for none — and never manufacture precision.** 681 s point here (one second relayed) against the companion's [508 s, 509 s] band (two relayed) and wave212's NIC bound (F1). Briefs relaying a READY instant should carry the hub's single second when the board has it. | 3 | 5 | 5 | 5 | 4 | **22** |
| 3 | **Report the post-READY queue leg separately from the flip tail, and stop optimising the flip leg.** 500 s (73.42% of READY->LANDED) vs 181 s flip (26.58%); the flip is 1.21% of the age while the queue leg is measured nowhere else in the wave (F3). | 3 | 5 | 4 | 5 | 4 | **21** |
| 4 | **Quote a pickup instant into the payload on every study row, or state the dispatch split as NIC.** This cut's dominant leg (95.45% pre-READY) cannot be split because the payload quotes no reflog pickup and the branch is destroyed (F8, E2); the companion cut could split only because its payload quoted one. | 3 | 4 | 4 | 5 | 5 | **21** |
| 5 | **State the retention window per branch at a named freeze, never pooled into one number.** Dead by 8450 s after LANDED here (8631 s after squash) at 2026-12-13T01:19:33Z, vs 3956 s companion and 2912 s sibling; `fsck` empty every time (F4). | 2 | 4 | 5 | 5 | 4 | **20** |
| 6 | **Refill on the double probe, and publish the filed->pickup leg beside the flip.** Filed 135 s after probe2 but picked up 7936 s after filing (F7, E13): the filing is fast, the dispatch is the wait a zeroed seat feels. | 4 | 3 | 4 | 4 | 3 | **18** |

**Winner: lesson 1 first — make the payload provably self-contained, re-measured against its own blob.**
First executable step: (a) on this row, the CHECK outputs below are measured on
this working tree with this file present, the full audited row id appears in this
file verbatim, and the READY note carries the first-added sha in the file before
the first push (this file does it; the push path's READY note records the pushed
tip); (b) the next landing audit for this seat re-runs the brief CHECK and the
freshness tool on the landed blob and prints any mismatch beside the payload's
own claims (lesson 1), quotes its pickup reflog into the payload (lesson 4), and
publishes the band if two READY seconds are relayed (lesson 2); (c) lessons 3, 5
and 6 are reporting rules on the next landing studies, no code and no new rule
on the lander.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill2d brief, cited at its 2026-12-12T23:02:52Z probe and never
re-measured: studyreq fleet row t_261212223932036a8f (git1, reconcile-methods) —
mirror arrived 22:46:06Z, awaiting SEEN, do not touch; BURST rows claimed on the
404-mirror (fill10/13/11/3d/fill5d briefs) — a claimed row whose brief is not
readable waits for BRIEF-MIRROR or a leader slice rather than rebuilding the brief;
scoped landed >= 1008 (cycle234). None of these is this row's work and none is
re-counted here.

## Risks

- Hub instants (the READY 22:47:22Z + sha 35a03e77cd8f + poolside model, the
  done_at 22:58:43Z, both probes, the companion's READY/done, other-open-rows,
  scoped landed) are brief-relayed, not read from a live board this run.
- The pickup instant is NIC (E2): the 14284 s pre-READY leg cannot be split into
  dispatch vs work, and every share citing it inherits that coarseness.
- Filing instants rest on the row-id decode (S9); every age and cohort leg
  inherits that proxy. The payload's truncated `t_261212184914xxx` decodes 4 s
  earlier and is a placeholder, never used as a filing instant here.
- The pushed sha's object is destroyed (E7); the push count is >= 1 with a NIC
  upper bound and the builder-commit count is NIC, so "first-try" is a bounded
  negative about FIX rounds, not a count.
- The reason the payload's quoted CHECK counts (51 / dated=13) differ from the
  blob re-measured now (42 / dated=11) is NIC; the mismatch is reported, not
  explained.
- n=2 for the pair's flip/READY->LANDED series and n=1 per seat for the refill
  legs; neither is pooled with prior cuts' n.
- The retention bounds (8450 s / 8631 s) rest on one freeze instant for this
  branch; the delete instant and the deleter are NIC.
- The pre-existing harness edit to `opencode.json` (session seat config, 1 line,
  present before this row's first edit) is not this row's work; it is restored
  unstaged before commit and excluded from the committed diff, which lists only
  this studies file.

## FILES

studies/git28-wave234-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-wave234-landing-1212.md`
  (Done-when 1 carries >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git28-wave234-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file
  added by this row.

## CHECK output (measured, not claimed)

Measured on this working tree with this file present (checker sub-agent run),
pasted verbatim; this restating commit adds only the first-added sha to the
READY paragraph below and no new dated line beyond the freshness output quoted
here, whose dates already occur in this file.

- **G0 stand-down (Done-when 0):** `test -e studies/git28-wave234-landing-1212.md`
  -> absent before the first edit; `git log --all` on the slug -> `0`; the brief
  CHECK before the first edit failed red (exit 2, file absent). PASS — nothing
  stood down.
- **G1 brief CHECK (Done-when 1 carries >= 5):** `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git28-wave234-landing-1212.md` -> `42` on the committed file. PASS.
- **G2 freshness:** `python3 tools/study_freshness_check.py
  studies/git28-wave234-landing-1212.md` ->
  `studies/git28-wave234-landing-1212.md: dated=15 oldest=2026-12-10 reference=2026-12-13`,
  exit `0`, no STALE line. PASS.
- **G3 full suite:** `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 186.42s (0:03:06)` (checker sub-agent run on this working tree with this
  file present), exit `0`. PASS.
- **G4 git status (Done-when 2):** `git status --porcelain` -> clean apart from
  this file added by this row (the pre-existing harness `opencode.json` edit was
  restored unstaged before the first commit; first commit lists only this
  studies file). PASS.
- **G5 spot-verifications (checker sub-agent):** squash `c0fb56a` parent
  `a5f860d` committer 22:55:42Z CONFIRMED; `cat-file 35a03e77cd8f` fatal
  CONFIRMED; `--grep t_261212184918174a48` count 1 CONFIRMED; blob `54d8410e`
  at squash == blob at HEAD CONFIRMED; `fsck --unreachable --no-reflogs` empty
  CONFIRMED; wave212 payload re-measured grep 42 (its own claim 51 NOT
  confirmed) and full-row-id occurrences 0 CONFIRMED — the F2 mismatch
  reproduced independently.

## READY

READY: branch `burst/t_26121223050795e3d0`; first-added sha
`37f0f4ef7d47d7ef6bcb96a6acdeee95ed6f2670` — the commit that first added this
file alone (1 file +385 -0), recorded here by this restating commit before the
first push. The pushed tip is the restating commit, whose sha12
the push path's READY note records, and the lander rewrites it on landing. The
brief CHECK, freshness tool and full-suite outputs above go on the row note with
the READY, per Done-when 3.
