# git39 wave259 landing 1212: audited row t_26121303572356c79e (fill22b) SEEN+READY 2026-12-13T04:11:32Z -> squash `d1136446` 04:27:23Z -> done 04:30:55Z, READY->done 1163 s as a point (951 s READY->squash + 212 s flip), position 25 of 25 in both squash and done order (orders identical 25/25) with its leg the cohort minimum (n=25), filed->done 2012 s with 42.20% pre-READY, refill 1006 s after its flip with both probes (+668 s, +799 s) already OPEN=0

Slug: `git39-wave259-landing-1212` · Date: 2026-12-13 · Seat: git39 · This row:
t_2612130447412b6257 (SL-GOAL fill25, cycle259) · Audited row:
t_26121303572356c79e (SL-GOAL fill22b, cycle256) · Vehicle landed by the
audited row: `studies/git39-wave256-landing-1212.md` (squash `d1136446`,
1 file +441, lander-rewritten).

FILES: studies/git39-wave259-landing-1212.md (new, this study only).

## STUDY note (5 parts, before any body line, per FIRST-GO)

- **ASKS:** audit my seat's just-landed row t_26121303572356c79e (fill22b,
  brief `done_at` 2026-12-13T04:30:55Z): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED
  note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources + ranked fleet lesson (first = do first). One file only;
  stand down first if the slug landed from another row.
- **BEST:** extend the seat's own audit chain — the audited row's payload
  `studies/git39-wave256-landing-1212.md` (2026-12-13) is the ninth link;
  this brief relays the fused SEEN+READY instant for git39 (04:11:32Z), so
  READY->LANDED is again a B-tier point (1163 s) whose squash intermediate
  (951 s) is git-measurable. New here, measurable nowhere earlier:
  (a) git39 is last-but-shortest — position 25/25 in both squash and done
  order, yet its 1163 s leg is the cohort minimum (n=25, median 1764 s)
  because its READY second is the latest of the wave; the position-not-
  speed lesson arrives in extreme form;
  (b) instant relay reached 25/25 lines (wave256: 21/22), but the READY
  sha is relayed on only 3/25 lines and not for git39 — and the builder
  add-commit the payload quotes (6e86469c) is absent in this clone
  (cat-file exit 128), the wave252 dead-pointer case inverted again;
  (c) the lag ladder is a clean falling line 249 s -> 212 s with no flat
  tail this wave (squash span 110 s, done span 73 s, compression 37 s);
  (d) the refill leg for this seat rose to 1006 s (from 485 s) solely
  because the probe pair landed later (+668 s, +799 s after the flip) —
  the sixth consecutive probe-keyed refill, trigger unchanged.
- **DATA:** (a) brief clocks (B): audited row done 04:30:55Z; SEEN+READY
  04:11:32Z (no sha relayed for git39; shas relayed for git12, git20,
  git47 only); twenty-four sibling done seconds 04:29:42Z-04:30:51Z in
  the allocation lines with SEEN+READY instants 03:55:16Z-04:11:24Z;
  leader probes 04:42:03Z + 04:44:14Z OPEN=0 each, identical zero-set;
  scoped landed >=1229 (cycle259); READY remainder git23,24,25,26,28,30,
  34,43,48 + git37 (SEEN 04:29:14Z) pending at brief scan. (b) measured
  in this clone (M): squash `d1136446` (parent eb18fdcac795, git31's
  squash; author == committer = landing identity, 2026-12-13T04:27:23Z,
  1 file +441, blob `7899b50b` at the squash == at HEAD `aa0879d1`,
  ancestor exit 0, exactly one commit in `--all` names the row); all
  twenty-five allocated squashes resolve with UTC stamps
  04:25:33Z-04:27:23Z; builder add-commit `6e86469c` quoted by the
  payload is NOT present here (cat-file exit 128). (c) code read at
  HEAD (M): `notes_of` drops note `at` (`burst/supervisor.py:102-106`,
  last touch 2026-12-12T18:03:39Z); SEEN-then-READY writers
  (`burst/supervisor.py:537-538`); `tools/` holds
  `study_freshness_check.py` only (no study-door test file).
- **PLAN:** (1) stand-down slug probe; (2) evidence table with a tier per
  cell; (3) READY->LANDED as a B point (1163 s) with its M intermediate
  (951 s to squash, 212 s flip), never blended; (4) first-try as a bounded
  negative (commit count measured for the audited row in this clone);
  (5) wave position and order concordance (25/25 both orders, orders
  identical 25/25) with the three READY clusters read as clock
  positions, not speeds; (6) refill leg for this seat on one clock
  (1006 s after its own flip); (7) findings; (8) >=5 dated sources;
  (9) ranked lessons with every wave256 winner re-checked for adoption;
  (10) brief CHECK, freshness tool and full suite via the checker
  sub-agent on the committed state, output annotated below.
- **DONE-10/10:** committed diff lists only this studies file (the
  pre-existing harness `opencode.json` edit, present at freeze, is excluded
  per the seat precedent); evidence table with row id + timestamps and
  stated freezes; >=5 dated sources inside their classes; ranked conclusion
  with a named first step; brief CHECK >=5 with its own output pasted;
  suite green.

## Question

The 2026-12-13T04:29:42Z-04:30:55Z burst landing sweep (brief head) landed
twenty-five allocated rows and zeroed twenty-five seats, git39's among
them, by landing fill22b row t_26121303572356c79e. What does that row's
note chain prove — claim/SEEN, READY at/by/sha, LANDED sha/at — what is
the READY->LANDED latency, was it first-try, where does it sit in the
wave259 drain, and what should the fleet do first for the next wave?

Answer in its own terms: READY->done is 1163 s as a point value (brief
relays the fused SEEN+READY second), split 951 s READY->squash (81.75%,
M-tier intermediate) + 212 s squash->done flip. git39 is position 25 of
25 in both squash and done order (orders identical 25/25) and its 1163 s
leg is the cohort minimum (n=25, median 1764 s) — last flip, shortest
leg, because its READY second (04:11:32Z) is the latest of the wave;
42.20% of filed->done (849 s of 2012 s) is pre-READY wait whose
claim/work split is NIC. There is no FIX round in evidence — one commit
in this clone's `--all` names the row (the squash; the builder objects
the payload quotes are absent here, F4). The one rule that decides what
to do first is **H01**: a READY or blocked row frees its seat, and this
seat was refilled 1006 s after its flip — from a probe pair (04:42:03Z,
04:44:14Z) that sat 668 s and 799 s AFTER that flip — file the next row
from the LANDED event the supervisor already posts, never from the
census probe.

## Freeze times (stated once, each tier used below)

- Brief freeze (tier B): this fill25 brief for row t_2612130447412b6257,
  filed 2026-12-13T04:47:41Z (tier D, row-id decode `261213044741`). It
  relays twenty-five `done_at` seconds 2026-12-13T04:29:42Z-04:30:55Z in
  its allocation lines, frames the sweep in its head as 04:29:42Z-
  04:30:55Z zeroing twenty-five seats (head and allocation range agree
  exactly this wave), and quotes two leader probes 04:42:03Z + 04:44:14Z
  with OPEN=0 each, identical zero-set. The relayed clock times carry no
  date in the allocation lines beyond the `done 04:30:55Z` form; the date
  is forced: the audited row was filed 2026-12-13T03:57:23Z (tier D, its
  id) and its squash is git-stamped 2026-12-13T04:27:23Z, so the
  04:11:32Z/04:30:55Z relayed seconds are 2026-12-13 (B times, D/M date
  frame).
- Repo freeze (tier M): this worktree HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`
  (committer 2026-12-12T23:44:37-05:00 = 2026-12-13T04:44:37Z, git37's
  wave256 squash). Every wave259 commit cited below is an ancestor of
  HEAD. HEAD already carries a second-tranche squash (git37) beyond the
  brief's "READY remainder pending at last scan" list — stated, not
  smoothed: the remainder lines are brief-tier at their scan, the HEAD
  stamp is git-tier at this freeze.
- Wall-clock freeze (tier M): 2026-12-13T05:06:24Z (`date -u`, read this
  session before the first body line).
- Wave259 clocks: cluster = 25 allocated lander squashes
  2026-12-13T04:25:33Z-04:27:23Z (M); relayed flips
  2026-12-13T04:29:42Z-04:30:55Z (B, allocation lines); probes 04:42:03Z +
  04:44:14Z (B).
- Payload freeze (tier P): the audited payload
  `studies/git39-wave256-landing-1212.md` records its add-commit
  `6e86469cdd1671531826929834a9e75f35555962` (`:430-434`), an object NOT
  present in this clone (cat-file exit 128, M-tier negative); this brief
  relays no READY sha for git39, so no second builder object is named
  for this row; the squash carries the file complete at 441 lines
  (`studies/git39-wave256-landing-1212.md` at `d1136446`).

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/
`merge-base`/blob ids/stat). **B** = brief-relayed hub clock (no live board
read claimed: the board is not in this clone). **D** = row-id decode (first
12 digits as YYMMDDHHMMSS UTC; method validated 2026-12-10,
`tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed
payload or sister study. **NIC** = not in clone, named and never filled.

## Stand-down check (done-when 0)

Measured this session before the first body line (wall clock
2026-12-13T05:06:24Z): `studies/git39-wave259-landing-1212.md` did not
exist in this worktree (grep exit 2, RED recorded below), no `*wave259*`
study exists in `studies/`, and `git log --all --grep=t_2612130447412b6257`
names no landed commit for this row, so no row landed this slug first in
any branch of this clone. No stand-down.

## Evidence table — audited row t_26121303572356c79e, git39 (fill22b)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:57:23Z (row-id digits `261213035723`) | D | the row existed from that instant | when git39 claimed it |
| E2 | Claim note | absent in clone; no claim second relayed on the git39 allocation line | NIC | nothing from the clone alone | the claim second; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-106`, M) |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | not relayed for git39 in this brief (allocation line carries SEEN+READY + done only); no instant relayed | NIC (second) | no pre-READY stall is relayed for this row | any second on the mirror/pulse leg, or that no attempt failed unrelayed |
| E4 | SEEN pytest line + READY instant | SEEN+READY 2026-12-13T04:11:32Z, relayed joint instant, git39 named alone on its allocation line; payload CHECK quotes its own suite state on its add-commit (`studies/git39-wave256-landing-1212.md:401-418`, P) | B (instant) + P (pytest line, quoted) + M (code form) | the readiness half is a point; SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`) | the split SEEN vs READY inside the fused second, or by whom; the payload's suite line was measured on the predecessor's own committed state, not re-run here |
| E5 | Payload freeze | add-commit `6e86469c...` quoted by the payload itself (`studies/git39-wave256-landing-1212.md:430-434`); object absent in this clone (cat-file exit 128, M) | P + M (negative) | the payload was built and annotated before landing, per its own record | the builder tip's bytes from this clone — the object is not here to hash |
| E6 | READY note + sha | no READY sha relayed for git39 in this fill25 brief (shas relayed for git12 `1fc2c0d5987f`, git20 `bebf41659158`, git47 `44840c12a075` only — 3/25 lines); predecessor payload defers its tip sha to push time (`studies/git39-wave256-landing-1212.md:428-437`) | B (absence) + P | a READY note existed (the fused instant E4 is its relay) but its sha pointer does not reach this clone's reader for this seat | the READY tip sha's second or content; byte-identity of the READY tip (contrast wave256, E8 there) |
| E7 | Landed squash | `d1136446fb94e45e6afd7ce91c5c5852eed28d2e`, parent `eb18fdcac795` (git31's squash — the queue runs parent-to-child in squash order), author == committer = landing identity, 2026-12-13T04:27:23Z (2026-12-12T23:27:23-05:00), 1 file +441 (`studies/git39-wave256-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head: the commit is lander-rewritten |
| E8 | Squash equivalence | blob `7899b50b` at `d1136446` == blob at HEAD `aa0879d1`; ancestor exit 0; exactly one commit in `--all` names the row | M | nothing was lost after landing; the landed bytes are the bytes at HEAD | READY-tip identity (E5/E6: the tip object is absent here) |
| E9 | LANDED note / done_at | sha `d1136446`, at 2026-12-13T04:30:55Z (`done_at`) | M (sha) + B (at) | the row left the seat at this instant; wave259 flips close at 04:30:55Z (git39 is the last) | hub seconds beyond the relayed `done_at` |
| E10 | First-try | exactly 1 commit in `--all` names the row in this clone (M): the squash `d1136446`; no FIX subject among naming commits (there are none to check beyond the squash); this brief relays no FIX for git39; the payload quotes its own two builder commits (add + annotate, P) whose objects are absent here (E5) | M + B + P | a bounded negative: no send-back stood at flip time in any evidence reachable here, so the K05 hold never armed | a FIX with no new commit, or a retry inside the builder branch — invisible here |
| E11 | Batch position | 25th of 25 squashes and 25th of 25 relayed flips; squash order == done order 25/25 (recomputed this session) | M + B | the drain is FIFO by commit order with zero overtaking this wave; git39 is the tail, not the head | seat effort: positions are queue slots |
| E12 | Flip lag | 212 s (squash 04:27:23Z -> `done_at` 04:30:55Z) | M + B | the flip leg's cost; the cohort minimum lag (median 234 s, n=25) | readiness: it is the tail of the leg, not the latency |
| E13 | READY->LANDED | **1163 s** (04:11:32Z -> 04:30:55Z); M intermediate: 951 s READY->squash + 212 s flip. Comparable legs (n=25, every line relays an instant): min 1163 (git39), max 2066 (git27), mean 1657.76, median 1764 — git39 at 1163 s is 601 s under the median and the minimum | B + M | this row's leg is a point at the cohort's floor, because its READY second is the latest of the wave while its flip is the last | the SEEN/READY split inside the joint relay instant |
| E14 | Row service | filed->READY 849 s; READY->done 1163 s; filed->done 2012 s (33m32s); pre-READY share 42.20%, flip share of READY->done 18.23% | D + B + M | the long pole is the READY->squash queue wait (951 s, 81.75% of the leg), not pre-READY work; in absolute legs this row is far shorter than wave256's audited row (2131 s leg, 3398 s age) | the internal split of the 849 s (claim/dispatch/work/queue are NIC here) |
| E15 | Refill leg | this fill25 row filed 2026-12-13T04:47:41Z (D) = **1006 s** after git39's flip 04:30:55Z (B), 207 s after probe 2 (04:44:14Z, B); probes sat 668 s and 799 s after this flip, both OPEN=0 | D + B | the seat sat idle 1006 s while both probes already read OPEN=0 — up from 485 s in wave256, the sixth consecutive probe-keyed refill for this seat (F6) | the trigger rule inside the leader (probe vs event) — brief-relayed only |
| E16 | Payload chain | ten links measured in-tree: `studies/git39-wave176-landing-1212.md` <- wave191 <- wave206 <- wave216 <- wave230 <- wave241 <- wave249 <- wave252 <- wave256 (the audited payload) <- this file, each link one landing wave apart | M + P | the seat's rows form an audit relay, one wave deep each | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D,
2026-12-13T03:57:23Z) -> SEEN+READY (B, 2026-12-13T04:11:32Z) = **849 s**;
READY -> squash (B+M) = **951 s**; squash -> LANDED note (M+B) = **212 s**;
READY->LANDED (B) = **1163 s (19m23s)**; filing -> LANDED note = **2012 s
(33m32s)**, pre-READY share **42.20%**; LANDED 04:30:55Z -> this fill25 row
filed 04:47:41Z = **1006 s (16m46s)**; probe 1 -> probe 2 = **131 s**, both
after every flip of the wave (last flip 04:30:55Z, probe 1 at +668 s).

## The twenty-five allocated legs (wave259, for scale)

Relayed by this brief (B); squash stamps measured in this clone (M). Leg =
relayed SEEN+READY instant -> that row's `done_at`; lag = squash -> done.
Rows sorted by squash stamp (== done order, 25/25):

| Seat | Squash (M, 2026-12-13Z) | done_at (B) | Lag (s) | Leg (s) |
|---|---|---|---:|---:|
| git27 | 04:25:33 | 04:29:42 | 249 | 2066 |
| git19 | 04:25:36 | 04:29:45 | 249 | 2051 |
| git47 | 04:25:39 | 04:29:48 | 249 | 2049 |
| git32 | 04:25:45 | 04:29:52 | 247 | 2041 |
| git12 | 04:25:53 | 04:30:00 | 247 | 2036 |
| git20 | 04:26:01 | 04:30:07 | 246 | 2028 |
| git46 | 04:26:05 | 04:30:11 | 246 | 2023 |
| git33 | 04:26:14 | 04:30:14 | 240 | 2022 |
| git38 | 04:26:20 | 04:30:16 | 236 | 2019 |
| git35 | 04:26:22 | 04:30:19 | 237 | 1994 |
| git40 | 04:26:24 | 04:30:21 | 237 | 1952 |
| git15 | 04:26:27 | 04:30:23 | 236 | 1837 |
| git13 | 04:26:31 | 04:30:25 | 234 | 1764 |
| git45 | 04:26:35 | 04:30:28 | 233 | 1718 |
| git14 | 04:26:43 | 04:30:31 | 228 | 1717 |
| git44 | 04:26:52 | 04:30:33 | 221 | 1299 |
| git11 | 04:26:56 | 04:30:35 | 219 | 1262 |
| git36 | 04:27:02 | 04:30:38 | 216 | 1260 |
| git18 | 04:27:06 | 04:30:40 | 214 | 1226 |
| git22 | 04:27:09 | 04:30:42 | 213 | 1193 |
| git49 | 04:27:11 | 04:30:45 | 214 | 1193 |
| git41 | 04:27:13 | 04:30:47 | 214 | 1195 |
| git21 | 04:27:16 | 04:30:49 | 213 | 1169 |
| git31 | 04:27:18 | 04:30:51 | 213 | 1167 |
| **git39** | **04:27:23** | **04:30:55** | **212** | **1163** |

Series (recomputed this session from the two tables above): lags n=25,
min 212, max 249, mean 230.52, median 234; legs n=25, min 1163, max 2066,
mean 1657.76, median 1764 (git39 at 1163, the minimum, 601 s under the
median). The lag ladder falls the whole way (249 -> 212, no flat tail
band this wave). Squash span 110 s, done span 73 s: flips compressed the
queue by 37 s across twenty-four steps (~1.54 s/step). READY span over
the 25 legs is 976 s (03:55:16Z-04:11:32Z), so the span difference (done
minus READY) is -903 s: the legs fall in three READY clusters (11 legs
1952-2066 s from READYs 03:55:16Z-03:57:49Z; 4 legs 1717-1837 s from
03:59:46Z-04:01:54Z; 10 legs 1163-1299 s from 04:08:54Z-04:11:32Z) inside
one 73 s flip cluster — clock positions, not seat speeds, in their
clearest form yet.

## Findings

**F1 — Instant relay reached 25/25, with no impossible leg.** Every one
of the twenty-five allocation lines now relays a SEEN+READY second, up
from 21/22 in wave256 (git4 NIC, git37 SEEN-only there; both forms are
gone here). No relayed instant predates its row's filing decode (D:
fill23 rows filed 03:42:12Z-03:42:42Z with READYs from 03:55:16Z; fill22b
rows filed 03:56:59Z-03:57:31Z with READYs from 04:08:54Z) — no
impossible leg this wave. The remaining relay gap moved to the sha: only
3/25 lines carry one (git12, git20, git47), git39's among the 22 without.

**F2 — git39 is last in every order and first in leg order: the
position-not-speed lesson in extreme form.** Position 25/25 in squash
order and 25/25 in done order, leg 1163 s = cohort minimum (median
1764 s, n=25), lag 212 s = cohort minimum (median 234 s). Its READY
second (04:11:32Z) is the latest of the wave and 976 s after the earliest
READY (git27, 03:55:16Z), while its flip is the last by 4 s. A reader
sorting by leg alone would crown the tail seat "fastest"; a reader
sorting by flip crowns it last. Both are the same queue position read
twice — the span difference (-903 s, series paragraph) is the number
that dissolves the paradox.

**F3 — Order concordance is exact a fifth wave running, and the lag
ladder fell monotonically.** Squash order == done order 25/25 (table
above, M vs B). The lander's queue is FIFO at the flip boundary again.
Lags fall 249 -> 212 across the drain with no flat tail (contrast
wave256's falling head over a 189-196 s tail): the whole 37 s band is
the ladder. A level alarm at the wave mean (230.52 s) or median (234 s)
again detects the backlog burn-down, not a per-seat fault; the endpoints
(249 s first, 212 s last) are the stable carriers.

**F4 — First-try is a bounded negative, measured for this row in this
clone.** Exactly one `--all` commit names t_26121303572356c79e here (M):
the squash. The payload (P) quotes two builder commits (add `6e86469c`,
+422, and an annotate-CHECK commit to its tip,
`studies/git39-wave256-landing-1212.md:430-434`), but the add-commit
object is absent in this clone (cat-file exit 128) and no remote burst
branch for the row resolves — this clone simply never fetched the
builder objects. No FIX subject exists among naming commits in evidence
and this brief relays no FIX for git39, so the K05 hold never armed. A
FIX with no new commit remains invisible — stated, not rounded up.

**F5 — The queue wait is still the long pole, but the leg shrank because
the READY cluster moved.** READY->squash is 951 s = 81.75% of the 1163 s
leg (wave256 audited row: 1935 s = 90.80% of 2131 s); the flip is 212 s
= 18.23%. Pre-READY is 849 s = 42.20% of filed->done (wave256: 37.29% of
3398 s) — a larger share of a much shorter row (2012 s vs 3398 s). The
work did not get faster; the late READY cluster (04:08:54Z-04:11:32Z)
sat closer to the drain, so the same queue produced a short leg.
Optimising the flip still buys at most 212 s on a 2012 s row.

**F6 — The refill leg rose to 1006 s because the probes landed later,
not because the trigger changed: probes at +668/+799 s, filing 207 s
after probe 2.** This fill25 row filed 1006 s after git39's flip (E15);
both probes already read OPEN=0, identical zero-set. Same-seat history:
362 s (wave230, probes +43/+193) -> 567 s (wave241, +210/+371) -> 607 s
(wave249, +255/+414) -> 530 s (wave252, +213/+362) -> 485 s (wave256,
+111/+284) -> 1006 s here (probes +668/+799). The leg now moves only
with the probe pair's distance from the flips; neither probe pair in
six waves preceded the flip it measured. The leader sees the flip event
(it posts the LANDED note) and the refill does not use it. Recoverable
here: 1006 s of seat-time for this seat alone, zero new tool needed to
key on the event the supervisor already emits. The wave256 sister winner
for this lesson remains unadopted at this freeze (M:
`burst/supervisor.py` unchanged since 2026-12-12T18:03:39Z; no flip-keyed
refill in the tree measured).

**F7 — The READY chain broke the other way this wave: the sha was not
relayed, and the builder object is not here.** Wave256 audited the
inverted case (READY sha resolved, blob-identical, off-mainline). Here
the fill25 brief relays a READY sha for only 3/25 seats and git39 is not
one; the payload's quoted add-commit `6e86469c` returns cat-file exit
128 in this clone (M). What is proven end to end is squash -> HEAD
(blob `7899b50b` identical, E8); READY-tip -> squash identity for this
seat is NIC here. The LANDED note carrying the squash sha remains the
only mainline-resolvable carrier, and it now also has to cover a missing
READY pointer.

**F8 — The audit chain is ten links deep, and the refill meter is not
gain.** Seat git39's chain is wave176 <- wave191 <- wave206 <- wave216
<- wave230 <- wave241 <- wave249 <- wave252 <- wave256 <- this file
(E16). Under C14 a study row is evidence, never a ship that beat live on
unseen weeks; "scoped landed >=1229" (cycle259, +37 over wave256's
>=1192) is a land-rate meter, not gain. The twenty-five-seat wave
restores OPEN>=50 only if the refill files arrive — F6 is that arithmetic
done per seat, and the brief's READY remainder (git23,24,25,26,28,30,34,
43,48 + git37) is already queued behind this wave at brief scan (B);
at repo freeze HEAD is git37's squash (M), so at least part of that
remainder swept before this study was read.

## Ranked conclusion (first = do first)

Weights: truth 0.40, measurability 0.30, cost 0.30; scores 1-5; weighted =
0.4T + 0.3M + 0.3C, recomputed 2026-12-13. Every wave256 sister winner is
re-checked for adoption at this freeze (M): lesson 1 (refill on the flip
event) — **unadopted**, sixth consecutive counter-example for this seat
(F6, leg 485 -> 1006 s, still 207 s after probe 2); lesson 2 (READY
instant on every line, then kept in code) — **adopted in prose for the
instant (25/25, F1), gapped on the sha (3/25 lines)** and `notes_of`
still drops `at` in code; lesson 3 (quote the span difference) —
**applied here**, -903 s over the n=25 legs; lesson 4 (write the squash
sha beside the READY sha in the LANDED note) — **still open and now
harder**: for git39 there is no relayed READY sha to sit beside, and the
builder object is absent here (F7); lesson 5 (lag-ladder and bounded
first-try grading) — **applied here**, ladder now a monotone fall
249 -> 212 s (F3), first-try bounded to this clone's evidence (F4).

| Rank | Lesson | Truth | Meas. | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **File each zeroed seat's next row from the LANDED flip event the supervisor already posts, not from the probe pair.** F6: this seat sat idle 1006 s while probes at +668 s and +799 s already read OPEN=0; refill came 207 s after probe 2. Recoverable per wave: minutes x seats, zero new tool. | 5 | 5 | 5 | **5.00** |
| 2 | **Relay the READY sha on EVERY allocation line (3/25 this wave; git39's absent) now that the instant relay is complete (25/25), AND stamp its cycle: a relayed instant that predates the row's filing decode is quarantined, never averaged (no case this wave); then write `READY <branch> <sha12> at <iso-z>` into the LANDED note at flip time (and stop dropping `at` in `notes_of`).** F1/F7: prose adoption of the instant is done; the sha pointer and the code path still discard what the board already stores. | 5 | 5 | 4 | **4.70** |
| 3 | **Quote the span difference (done span minus READY span) before any latency comparison: -903 s this wave, done span 73 s vs READY span 976 s, three READY clusters inside one flip cluster, so git39's minimum 1163 s leg at the last flip is a position, not a speed reading.** F2. | 5 | 5 | 4 | **4.70** |
| 4 | **At flip time, write the squash sha beside the READY sha in the LANDED note — and where no READY sha was relayed, the squash sha alone (this wave's git39 case: builder object absent here, cat-file exit 128).** The lander already posts the squash sha at the flip, so the mainline-resolvable chain costs one line. | 4 | 5 | 5 | **4.60** |
| 5 | **Publish the per-pass lag/leg ladder and alarm on its endpoints, never on the wave mean; grade first-try in the bounded form (commits naming the row in this clone + "FIX rounds: none in evidence").** F3/F4: lag ladder falls 249 -> 212 s this wave (mean 230.52 s describes only the middle of the drain) — a mean-level alarm detects the drain, not a fault. | 4 | 5 | 4 | **4.30** |

Winner, the first executable step: in `burst/supervisor.py`'s flip
handling — the same code path that posts the LANDED note — file the seat's
next row on that event; until it ships, the leader's refill follows the
flip directly: this wave's git39 seat sat zero for 1006 s behind a probe
pair that postdated every flip, and the leg now rises only because the
probes themselves land later. It is the only lesson that returns measured
seconds on the very next wave; lessons 2-4 make the readiness leg, the
span arithmetic and the READY chain mechanical at the flip that already
happens; lesson 5 keeps the reporting honest about the ladder shape and
the bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill25 brief (t_2612130447412b6257): twenty-five `done_at` seconds 04:29:42Z-04:30:55Z with git39 SEEN+READY 04:11:32Z (no sha) and done 04:30:55Z, sibling SEEN+READY instants 03:55:16Z-04:11:24Z, shas relayed for git12/git20/git47 only, two probes 04:42:03Z + 04:44:14Z OPEN=0 each identical, READY remainder git23,24,25,26,28,30,34,43,48 + git37, scoped landed >=1229 (cycle259) | 2026-12-13 | B (0d) brief tool | E4/E6/E9-E15, legs table, F1/F2/F4/F6/F8 |
| S2 | Git replay in this clone (this session): squash `d1136446` (parent `eb18fdcac795`, author == committer = landing identity, 2026-12-13T04:27:23Z, 1 file +441, blob `7899b50b` at squash == at HEAD `aa0879d1`, ancestor exit 0, `--all` row-id grep 1 hit); builder add-commit `6e86469c` absent (cat-file exit 128); HEAD `aa0879d1` 2026-12-13T04:44:37Z; all twenty-five allocated squash stamps 04:25:33Z-04:27:23Z | 2026-12-13 | M (0d) | E5-E13/E16, legs table, F2-F5/F7/F8 |
| S3 | Landed payload `studies/git39-wave256-landing-1212.md` (quoted): READY section (`:428-441`) naming add-commit `6e86469c...` and deferring the tip sha to push time, CHECK section (`:401-426`), its own READY->done point 2131 s, refill 485 s with probe offsets +111/+284 s (`:268-281`), cohort series (`:207-211`) and the wave256 winner set for its audited row | 2026-12-13 | P (0d) | E5/E6/E10/E14/E15, F4/F5/F6; wave256 adoption baseline |
| S4 | Sister wave256 study `studies/git11-wave256-landing-1212.md` (same fill22b cohort, landed 2026-12-13): squash-form first-try filter and queue+flip latency split in the form this study extends | 2026-12-13 | P (0d) | E10 method, F4; template corroboration |
| S5 | Code read at HEAD (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-106`, last touch 2026-12-12T18:03:39Z); SEEN-then-READY writers (`burst/supervisor.py:537-538`) | 2026-12-13 | M (0d) tool | E2/E4/E10, F1/F6; adoption checks |
| S6 | `burst/KIT_PREAMBLE.txt` FIRST-GO rule (`:17`), last touch 2026-12-12T20:18:01Z at HEAD commit `e4406540` | 2026-12-12 | M (1d) tool | STUDY note placement; check-file absence record |
| S7 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` (last touch 2026-12-11T05:41:34Z, read this session) | 2026-12-10 | method (3d, 2y class) | E1/E14/E15 filing instants, F1 zero-impossible check, brief-freeze date frame |
| S8 | `tools/study_freshness_check.py` (60-day tool/data, 2-year method classes, reference from the study date; last touch 2026-12-10T19:27:49Z, read this session) | 2026-12-10 | tool (3d) | source classes; CHECK |

Dated tally: S1-S8 = 8 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-13 reference (>= 5 required). Proven
math (not counted as sources): interval, span, lag, leg, mean, median,
ratio and percentage arithmetic, all with inputs shown above.

## Risks and what would refute this study

- All `done_at`, SEEN+READY and probe seconds are brief-relayed (B) from
  a single seat's copy of this fill25 brief; the relayed clock times carry
  no date on the allocation lines, and the 2026-12-13 date frame is forced
  by the D/M filing and squash stamps (stated in Freeze times). A relay
  slip moves the 212 s lag, the 1163 s leg and the 1006 s refill by the
  same delta, never a squash stamp.
- READY->LANDED (1163 s) rests on one joint SEEN+READY relay instant: it
  cannot separate the SEEN second from the READY second, and if the relay
  instant were the SEEN note rather than the READY note, the true READY
  leg would be shorter by the SEEN->READY gap. The M-tier squash
  intermediate (951 s) is unaffected.
- The READY sha for git39 is NIC doubly over: not relayed in this brief
  (E6) and the payload-quoted builder object is absent in this clone
  (E5, cat-file exit 128). If the hub READY note carries a sha whose
  object exists on the hub but was never fetched here, E6/E7's
  content-identity caveat flips without touching any M-tier leg —
  squash -> HEAD identity (E8) stands regardless.
- First-try is a bounded negative scoped to this clone's `--all` plus
  the payload's own builder record (F4); a FIX with no new commit is
  invisible to git. If a hub FIX note existed for git39, E10 flips
  without touching any M-tier leg.
- Filing instants rest on the row-id decode (S7); a board `created_at`
  differing by minutes would move the 2012 s age and the 1006 s refill
  leg, not any squash stamp.
- Freeze 2026-12-13T05:06:24Z at HEAD `aa0879d1`: a post-freeze commit
  touching `studies/git39-wave256-landing-1212.md` would break the
  blob-identity leg (E8) and must be re-measured before reusing it.
- `git status` carries one pre-existing harness edit (` M opencode.json`)
  that predates this row, is never staged by it, and is excluded from
  FILES below.

## FILES

- studies/git39-wave259-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- Brief CHECK, RED first (before this file existed, measured this
  session): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave259-landing-1212.md` -> `No such file or directory`,
  exit 2 (the file is the thing being built).
- Brief CHECK on the committed add-commit state `5889f30` (checker
  sub-agent run, 2026-12-13, verbatim):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git39-wave259-landing-1212.md` -> `39`, exit 0 (>= 5,
  Done-when 1).
- Freshness on the same committed state (verbatim):
  `python3 tools/study_freshness_check.py
  studies/git39-wave259-landing-1212.md` ->
  `studies/git39-wave259-landing-1212.md: dated=17 oldest=2026-12-10
  reference=2026-12-13`, exit 0, no STALE line.
- Full suite on the same committed state (verbatim last line):
  `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  186.64s (0:03:06)`, exit 0. This row adds one markdown file and changes
  no code, no test and no module, so the suite is the baseline suite.
- `git show --stat HEAD` on `5889f30` -> `1 file changed, 435
  insertions(+)`; `git status --porcelain=v1` on that state ->
  ` M opencode.json` and nothing else (the pre-existing harness edit,
  excluded per FILES). This annotation commit touches only this studies
  file — no code, no tests, no module — adds date-bearing lines and
  removes none, so the grep count on this final state is >= 39 and the
  suite line still holds. The pushed tip sha is read live from
  `git rev-parse HEAD` after push, exactly like every other number in
  this row.

## READY note (for row t_2612130447412b6257; post with the pushed tip sha from `git rev-parse HEAD`)

Branch: `burst/t_2612130447412b6257`. Add-commit sha (immutable, the commit
that first added this file):
`5889f30028e6e3431ea038b6c2e701ab58db59e7` (1 file, 435 insertions); this
final annotation commit records the measured CHECK outputs above, so it is
the row's tip, not the add-commit. The pushed tip sha is read live from
`git rev-parse HEAD` after push, exactly like every other number in this
row. Note text to post on the hub after push:
`READY burst/t_2612130447412b6257 <sha from git rev-parse HEAD>` — the
study file `studies/git39-wave259-landing-1212.md` added on this branch
(one file; the harness `opencode.json` edit excluded, see FILES).
Brief CHECK, freshness tool and full-suite outputs go on the row note
with the READY, per Done-when 3. Stand-down check (done-when 0): the slug
was absent on this base (grep exit 2, measured this session before the
first body line), so no sibling row's landing stands this row down.
