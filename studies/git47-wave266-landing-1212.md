# git47 wave266 landing 1212: own fill25 row t_261213044751b2887c (the wave259 study) — SEEN+READY 2026-12-13T05:16:19Z (B), squash `f2b0732` 05:59:52Z (M), LANDED 06:06:37Z (B) — READY->LANDED 3018 s as a point (2613 s to squash + 405 s squash->done), position 13 of 20 by squash and by flip (squash==done 20/20; READY==done 14/16 exact among valid stamps, one tied READY pair, two refuted stamps and two missing), filed->LANDED 4726 s with 36.1% pre-SEEN+READY and no FIX recorded

Study date: 2026-12-13
Seat: git47 · Audited row: `t_261213044751b2887c` (SL-GOAL study row, fill25, cycle259 replacements; its payload is `studies/git47-wave259-landing-1212.md`) · This (fill20c) row: `t_26121306142698df5d` (SL-GOAL cycle266 replacements)
Slug: `git47-wave266-landing-1212` · File: `studies/git47-wave266-landing-1212.md` (this file only)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git47-wave266-landing-1212.md` -> ABSENT before this row's first write
(brief CHECK red first: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent file ->
`No such file or directory`, exit 2); `git log --all --oneline -- <file>` -> 0 lines;
no `*wave266*` file exists in `studies/`. No other row landed this slug first, so nothing
is stood down and this file is written. This row's brief is readable in full here, so the
brief's "wait for BRIEF-MIRROR" rule for brief-not-readable rows is not triggered.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20c brief (cycle266 replacements); burst_lander
  swept READY rows done_at 2026-12-13T06:05:43Z-06:07:10Z (brief intro window; the
  twenty allocation dones below span exactly the same window, tier B), zeroing the
  twenty allocated seats; leader probes 2026-12-13T06:08:09Z and
  2026-12-13T06:11:06Z each OPEN=0, identical zero-set; scoped landed >=1289
  (cycle266); git47 SEEN+READY 05:16:19Z, done 06:06:37Z in this sweep. This worktree
  branch is `burst/t_26121306142698df5d` at HEAD
  `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (tier M).
- Repo freeze (tier M): HEAD `0a7a21b` (above); the audited squash `f2b0732` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T06:20:31Z (`date -u`, read this session before
  the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored and `notes_of` drops `at`,
`burst/supervisor.py:102-106`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or stdlib-`datetime`
arithmetic from named instants. **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.
**REF** = brief-relayed stamp refuted by D/M ordering on the same row (named, excluded
from every point/band it would corrupt, never silently corrected).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2,
only `study_freshness_check.py` in `tools/`), so this 5-part note ships inside the
row's only file, as in `studies/git47-wave259-landing-1212.md:41-45`.

- ASKS: audit git47's just-landed fill25 row `t_261213044751b2887c` (the wave259 study
  payload; brief: SEEN+READY 2026-12-13T05:16:19Z, done 06:06:37Z): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX rounds, its place in the
  twenty-seat cycle266 drain, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave243 -> wave249 -> wave252 -> wave255 ->
  wave259, the vehicle the audited row landed -> this file) instead of rebuilding it.
  What is new here: (a) git47's own stamps validate (filed 04:47:51Z <= READY 05:16:19Z
  <= squash 05:59:52Z), so READY->LANDED is a clean 3018 s point; (b) two of the
  eighteen relayed cohort READY stamps do not validate at all — git10's READY precedes
  its filing by 1887 s and git18's READY follows its squash by 90 s — so validation,
  not just splitting, must gate which stamps are quotable; (c) the flip leg widened
  sharply: squash->done band 225-525 s, median 412 s (wave259: 212-249 s, median
  234 s), because the 387 s squash span compresses into an 87 s done span;
  (d) the claim second is still not relayed on git47's allocation line — sixth
  consecutive git47 audit generation.
- DATA: (a) brief clocks (B): audited row SEEN+READY 05:16:19Z, done 06:06:37Z, no
  READY sha on the git47 line; the other nineteen allocations' done pairs (done span
  06:05:43Z-06:07:10Z), sixteen further SEEN+READY stamps, git50's BURST-404 04:11:10Z
  relay, READY shas on the git10/git34/git37/git48 lines only; leader probes
  06:08:09Z/06:11:06Z OPEN=0; scoped landed >=1289 cycle266; (b) measured in this clone
  (M): squash `f2b07326994feca613956e39811f23a5126e5abb` (author == committer
  2026-12-13T00:59:52-05:00 = 2026-12-13T05:59:52Z, 1 file +327, subject names the
  audited row), payload blob `8e9040cf...` at the squash == blob at HEAD, ancestor
  exit 0, exactly 1 `--all` commit names the audited row and exactly 1 per cohort row,
  payload READY first-add sha `git cat-file` fatal; all twenty cohort squashes replayed
  the same way; (c) code form (M): `burst/supervisor.py:537-538` SEEN-then-READY writers.
- PLAN: (1) stand-down check + brief CHECK red first (done, above); (2) evidence table
  with a tier per cell, the named shas never merged, refuted stamps flagged REF;
  (3) replay the audited squash (resolve, ancestor, stat, blob equality, single-commit
  negative for FIX); (4) chain arithmetic on disjoint legs only, READY->LANDED split at
  the squash, stamps validated `filed <= READY <= squash` before any leg is quoted;
  (5) twenty-seat cohort table (brief READY/done pairs + git squash instants), FIFO and
  span tests recomputed, the git46/git50 READY tie and the git10/git18 refutations
  named; (6) refill leg priced against the probe pair; (7) >=5 dated sources;
  (8) ranked lessons; (9) CHECK, freshness and suite measured by the checker sub-agent
  and re-run here; (10) commit only this file.
- DONE-10/10: committed diff lists only this studies file; evidence table carries the
  row id, timestamps and the LANDED squash sha with freeze times stated; >=5 dated
  sources inside their classes; ranked conclusion with a named first step; brief
  CHECK >=5 on the committed file; suite green; READY block names branch + sha +
  CHECK output.

## Question

For git47's fill25 row `t_261213044751b2887c` that flipped done at 2026-12-13T06:06:37Z
(squash `f2b0732` at 05:59:52Z, SEEN+READY relayed fused at 05:16:19Z), what does its
note chain prove, what is the READY->LANDED latency as a point or a band, was it
first-try or FIX rounds, where did it sit in the twenty-seat cycle266 drain, and
what should the fleet do first so the next row's largest leg is auditable?

Answer in its own terms: READY->LANDED is a point, **3018 s = 2613 s (READY->squash,
B+M) + 405 s (squash->done, M+B)**, closing exactly — and git47's relayed READY stamp
passes the ordering validation `filed <= READY <= squash` that two cohort stamps fail.
The one rule that decides what matters here is to validate and split every leg at its
own named clock and never pool queue wait into seat speed: 86.6% of this row's
READY->LANDED sat in READY->squash waiting for the 05:56:58Z lander cluster to open,
while the flip leg (405 s) sits in a band that widened again to 225-525 s, median
412 s. And the pre-SEEN+READY leg (1708 s, 36.1% of filed->LANDED) still cannot split
claim-wait from seat work, because this brief — like the wave243, wave249, wave252,
wave255 and wave259 briefs before it — relays no claim second for git47. That missing
relay, now unadopted for a sixth consecutive git47 generation, is rank 2 below; rank 1
is the stamp validation two cohort rows needed this wave and git47 did not.

## Evidence table (clock and tier named on every time)

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | This file; slug `studies/git47-wave266-landing-1212.md` | ABSENT before writing; `git log --all -- <file>` = 0 lines | M | no stand-down; this row is the first to write this slug | — |
| E2 | Audited row `t_261213044751b2887c` filed | 2026-12-13T04:47:51Z (row-id digits `261213044751`) | D | the filing clock the age legs are measured from | when any seat claimed the row (claim instant NIC) |
| E3 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | no seconds relayed for git47 on this allocation line (brief relays only SEEN+READY + done; cohort contrast: git50's line relays BURST404 04:11:10Z -> mirror) | B (negative) | the chain entered at SEEN+READY in the relay; no mirror leg is opened for this seat | any hub second for these legs (NIC); the claim/work split of E10 |
| E4 | SEEN (pytest) line, then READY | SEEN+READY fused second 2026-12-13T05:16:19Z (B); push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code); payload interior: wall freeze 05:05:17Z `date -u` before its first edit (P, wave259 file line 28) | M (code) + B (second) + P (interior) | a SEEN preceded READY on the push path at this second; seat work was demonstrably underway by 05:05:17Z, 662 s before the fused second; the stamp validates `filed <= READY` (+1708 s) and `READY <= squash` (+2613 s to squash) | the SEEN text, its separate second, or pytest start/end (fused relay) |
| E5 | READY at/by/sha | at 05:16:19Z (B); by git47 (seat identity, B); sha: brief allocation relays no READY sha for git47 (negative; cohort lines git10/git34/git37/git48 do relay one), payload READY stanza names branch `burst/t_261213044751b2887c` and first-add sha `d00726824b65d011959ebb22c42e66e85d6a737a` noting "this restating commit is not that sha's tip" (P, wave259 file lines 325-327); that sha is absent here (`git cat-file -t` fatal, exit 128) | B + P + M | a checked READY existed at that second carrying a resolved builder sha; the named first-add and the landed squash (E6) are different objects at different chain points and are never merged | either builder commit itself in this clone (E6 is a different object); a brief-relayed tip sha for this row (none relayed) |
| E6 | Landed squash | `f2b07326994feca613956e39811f23a5126e5abb`, parent `09332da8`, author == committer 2026-12-13T00:59:52-05:00 = 2026-12-13T05:59:52Z, 1 file +327 (`studies/git47-wave259-landing-1212.md`) | M | the landed vehicle, its identity and its commit-made clock; subject names the audited row | the LANDED-recorded instant (E7 is a different clock) |
| E7 | Squash equivalence | blob `8e9040cfe4827bdbe502b0f8540919dfb927a655` at `f2b0732` == blob at HEAD `0a7a21b`; ancestor exit 0; exactly 1 commit in `--all` names the audited row | M | nothing was lost after landing; the payload persists byte-for-byte to this freeze | equality against the builder's original bytes (E5 object absent) |
| E8 | LANDED note / done_at | sha `f2b0732`, at 2026-12-13T06:06:37Z | M (sha) + B (at) | the flip that zeroed git47 in the cycle266 sweep; squash->done = 405 s | hub seconds beyond the relayed `done_at` |
| E9 | READY->LANDED | READY 05:16:19Z -> LANDED 06:06:37Z = **3018 s** (50m18s) = 2613 s READY->squash (86.6%) + 405 s squash->done (13.4%) | B + M | a point value on two named clocks, closing exactly (2613 + 405 = 3018), with the READY stamp validated at both ends (E4) | the split of the 2613 s into queue wait vs lander pass time (NIC) |
| E10 | Age total | filed -> LANDED = 4726 s (78m46s); filed->SEEN+READY 1708 s = 36.1%; interior P anchor: filing -> payload wall freeze 05:05:17Z = 1046 s | D + B + P | where the row's life went at relay granularity; work underway at least 662 s before SEEN+READY | claim-wait vs seat work inside the 1708 s (NIC, E3) |
| E11 | Cohort position | position 13 of 20 by squash and by flip; 11 of 16 by READY among validated stamps; READY->done 3018 s is the median of the 16 validated stamps (band 2969-3045 s) | B + M + D | git47 sat mid-drain on every order; its latency is cohort arithmetic (F1/F2), not a seat reading | seat effort (position is queue order) |
| E12 | First-try / FIX | exactly 1 squash names the row (M); this brief relays no FIX for git47 | M + B | bounded negative: no FIX recorded after READY stood at flip time | a hub FIX note with no git trace |
| E13 | Zeroing probes + refill | git47 LANDED+92 s (06:08:09Z) and LANDED+269 s (06:11:06Z), OPEN=0 each, 177 s apart (B); this row filed 2026-12-13T06:14:26Z (D, digits `261213061426`) = 469 s after git47's flip, 200 s after probe 2 | B + D | the seat stayed zeroed across the probe pair; the refill (this row) trailed probe 2 by 200 s | the trigger instant inside the probe->filing interval |

## Chain arithmetic (D, computed 2026-12-13 with stdlib `datetime`) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E2, D) -> SEEN+READY (E4, B) | **1708** (28m28s) | 36.1% |
| SEEN+READY (E4, B) -> squash (E6, M) | **2613** (43m33s) | 55.3% |
| Squash (E6, M) -> LANDED (E8, B) | **405** (6m45s) | 8.6% |
| READY -> LANDED (total) | **3018** (50m18s) | 63.9% |
| Filed -> LANDED (total) | **4726** (78m46s) | 100% |

The identity closes exactly (2613 + 405 = 3018), so READY->LANDED is a measured point
on two named clocks, not a band. The 1708 s pre-SEEN+READY block is queue-wait + claim
+ work + pytest undifferentiated at relay granularity: the payload's own wall freeze
(P, 1046 s after filing) proves work was underway inside it, but no claim second is
relayed, so that split is NIC and is never guessed here.

## Cohort: the twenty cycle266 seats (done order; READY/done tier B, squash tier M, UTC)

All twenty squashes and flips replayed this run (`git log --all --grep=<row id>`
per row, stdlib `datetime` recompute; squash committer stamps read in UTC, exactly
1 commit per row). Squash order == done order **20/20**. READY->done is computable
for the 16 validated stamps. READY order == done order **14/16** exact among those
16: the only divergence is positions 6/7 of the validated sub-order, where git46 and
git50 share the identical relayed READY second 05:15:58Z (B) — a tie, not a FIFO
break. Two further relayed stamps are REF (refuted, excluded): git10's READY
03:10:44Z precedes its filing 03:42:11Z by 1887 s, and git18's READY 05:58:28Z
follows its squash 05:56:58Z by 90 s. Two rows (git4, git5) relay no READY second
on their allocation lines and are excluded by name. No refuted or missing stamp is
ever counted as an order break.

| Pos (done order) | Seat | SEEN+READY (B) | Squash (M) | Done (B) | READY->squash s | Squash->done s | READY->done s |
|---:|---|---|---|---|---:|---:|---:|
| 1 | git18 | 05:58:28 †REF | 05:56:58 | 06:05:43 | -90 †REF | 525 | 435 †REF |
| 2 | git34 | 05:15:02 | 05:57:19 | 06:05:47 | 2537 | 508 | 3045 |
| 3 | git44 | 05:15:17 | 05:58:04 | 06:05:55 | 2567 | 471 | 3038 |
| 4 | git43 | 05:15:27 | 05:58:24 | 06:05:58 | 2577 | 454 | 3031 |
| 5 | git10 | 03:10:44 †REF | 05:58:56 | 06:06:11 | 10092 †REF | 435 | 10527 †REF |
| 6 | git31 | 05:15:51 | 05:59:07 | 06:06:14 | 2596 | 427 | 3023 |
| 7 | git50 | 05:15:58 ‡tie | 05:59:17 | 06:06:17 | 2599 | 420 | 3019 |
| 8 | git46 | 05:15:58 ‡tie | 05:59:25 | 06:06:22 | 2607 | 417 | 3024 |
| 9 | git36 | 05:15:59 | 05:59:30 | 06:06:25 | 2611 | 415 | 3026 |
| 10 | git41 | 05:16:05 | 05:59:35 | 06:06:29 | 2610 | 414 | 3024 |
| 11 | git38 | 05:16:14 | 05:59:41 | 06:06:31 | 2607 | 410 | 3017 |
| 12 | git39 | 05:16:16 | 05:59:46 | 06:06:34 | 2610 | 408 | 3018 |
| 13 | **git47** | **05:16:19** | **05:59:52** | **06:06:37** | **2613** | **405** | **3018** |
| 14 | git40 | 05:16:39 | 06:00:02 | 06:06:42 | 2603 | 400 | 3003 |
| 15 | git37 | 05:16:43 | 06:00:26 | 06:06:46 | 2623 | 380 | 3003 |
| 16 | git45 | 05:17:04 | 06:01:49 | 06:06:50 | 2685 | 301 | 2986 |
| 17 | git48 | 05:17:10 | 06:02:31 | 06:06:53 | 2721 | 262 | 2983 |
| 18 | git49 | 05:17:30 | 06:02:54 | 06:06:59 | 2724 | 245 | 2969 |
| 19 | git5 | — (none relayed) | 06:03:18 | 06:07:07 | — | 229 | — |
| 20 | git4 | — (none relayed) | 06:03:25 | 06:07:10 | — | 225 | — |

†REF git18 READY->squash is -90 s and git10 filed->READY is -1887 s: both relayed
READY stamps fail `filed <= READY <= squash` and are rejected as latencies (F2).
‡ git46 and git50 share the identical relayed READY second 05:15:58Z (B); quoted
exactly as relayed for both, order between them undefined at relay granularity.
Derived cohort numbers (all recomputed this run): squash span **387 s**
(05:56:58Z-06:03:25Z); done span **87 s** (06:05:43Z-06:07:10Z, identical to the brief
intro window); validated READY span **148 s** (05:15:02Z-05:17:30Z) collapsing to a
72 s done span within the validated subset (**-76 s**); squash->done band **225-525 s**,
median **412 s**, mean 387.6 s (git47: 405 s — the band widened from wave259's
212-249 s / median 234 s, so it must be re-measured every wave, never carried
forward); READY->squash (16 validated): band 2537-2724 s, median 2608.5 s, mean
2618.1 s (that leg is the wait for the 05:56:58Z lander cluster opening, measured per
row, not seat work); READY->done (16 validated): min 2969 s (git49), median
**3018.5 s**, mean 3014.2 s, max 3045 s (git34) — a tight 76 s band because the flips
batch; filed->READY (16 validated): min 1198 s (git34), median 1701 s, mean 1738.5 s,
max 3933 s (git50, whose line relays a BURST-404 wait); git47's 1708 s sits 7 s off
the median.

## Findings

**F1 — READY->LANDED reads 3018 s, and 86.6% of it is lander-cluster wait, not seat
speed.** The split is exact: 2613 s READY->squash (the cluster opened 05:56:58Z,
2499 s after git47's READY; git47's squash followed 114 s later) + 405 s flip. The
16 validated READY->squash legs span only 2537-2724 s: that near-constancy is queue
arithmetic (every validated READY landed within a 148 s window, every squash inside
the 387 s cluster), so quoting 3018 s — or any cohort READY->done — as landing or
seat speed would misread cluster timing as a seat property; quote the split legs
(S5, S6).

**F2 — Two of eighteen relayed READY stamps are refuted by ordering, and none of them
is git47's (new).** Validation `filed <= READY <= squash` fails for git10 (READY
03:10:44Z is 1887 s before its filing 03:42:11Z, D) and for git18 (READY 05:58:28Z
is 90 s after its squash 05:56:58Z, M). Their arithmetic legs (git10 READY->done
10527 s; git18 READY->done 435 s) are therefore rejected, not quoted: a relayed
second that cannot have happened on that row prices nothing. The remaining 16 stamps
validate, git47's among them, and only those 16 enter E11 and the cohort bands. This
is the same failure shape the wave263 audits priced; this wave it is 2 of 18 relayed
stamps in one brief, so the check belongs in brief generation, not in each audit.

**F3 — The drain is exact FIFO on git clocks, with the READY tie handled by name.**
Squash order == done order at 20/20 positions (M+B). Among the 16 validated stamps,
READY order == done order at 14/16 exact positions; positions 6/7 of the validated
sub-order (git50/git46) share the identical relayed READY second 05:15:58Z, so their
relative READY order is undefined in the relay and their swap is a tie, never a
break. The 387 s squash span compresses to the 87 s done span (-300 s) because the
flips batch after the cluster — which is also why squash->done falls almost
monotonically from 525 s to 225 s across done order. Git47 is position 13 by squash
and flip, 11 of 16 by validated READY. Position is queue arithmetic, never an
effort signal.

**F4 — The largest unsplit leg on this row is still the head block, and the rank-2
ask is unadopted for a sixth consecutive git47 generation.** Filed->SEEN+READY is
1708 s (36.1% of the row's life, near the validated cohort median of 1701 s); the
payload proves work was underway by 05:05:17Z (1046 s after filing, P), yet no
claim/BURST second is relayed for git47 in the wave243 brief, the wave249/fill20b
brief, the wave252/fill15 allocation, the wave255/fill23 allocation, the wave259/
fill25 allocation, or this fill20c allocation line. Six generations, same NIC block
at the head — while git50's line this wave does relay its BURST404 04:11:10Z second,
proving the relay format exists. One relayed second per row would split it.

**F5 — SEEN+READY fused at one second is a relay shape, not a work duration (again).**
The brief relays a single fused second (05:16:19Z) for both notes, and the push path
writes SEEN then READY back-to-back on green (`burst/supervisor.py:537-538`, M). The
payload's wall freeze 662 s earlier proves the verdict was already known when SEEN was
posted. "0 s from SEEN to READY" would be a category error, exactly as in the
wave237/wave243/wave249/wave252/wave255/wave259 audits.

**F6 — First-try in the bounded sense, and the builder shas stay distinct (named,
never merged).** Exactly one squash (`f2b0732`, M) names the audited row, exactly one
squash names each cohort row, the brief relays SEEN+READY -> LANDED with no FIX step,
and no FIX is named for git47 in cycle266. Per the house definition (no FIX after
READY = first-try land; S5), the honest claim is "no FIX recorded", tier B. For shas:
the brief relays no READY sha for git47 (negative, B); the payload READY stanza (P)
names first-add sha `d0072682...` and warns its restating commit is not that sha's
tip; that sha fails `git cat-file -t` in this clone (M, exit 128). The landed squash
`f2b0732` is a second, distinct object (M). Treating either pair as the same object
would fabricate a chain link.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **G** = moves goal (auditable landings);
**M** = measurability created; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not a repeat of a prior cut's ask. Totals descend in rank
order; no tie needs the largest-leg break this wave.

| Rank | Option | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Validate every brief READY stamp against `filed <= READY <= squash` at brief generation and flag failures REF by name instead of relaying them bare: this wave 2 of 18 relayed stamps fail (git10 READY 1887 s before filing; git18 READY 90 s after squash) and their legs (10527 s, 435 s) price nothing.** First executable step: in the fill-brief builder, decode the row-id filing instant and compare the hub READY note instant against it (and, once the squash exists, against the squash committer stamp) before the stamp is written into an allocation line; a failing stamp is relayed as `REFUTED (<reason>)`, never as a bare second. | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Relay the claim second (claim/BURST, as git50's line does this wave with BURST404 04:11:10Z) on every fill brief, alongside SEEN+READY: it splits the dominant unsplit head block (git47: 1708 s pre-SEEN here, 36.1% of filed->LANDED; cohort validated median 1701 s) into queue-wait vs seat work.** Still absent on the git47 line — sixth consecutive git47 generation. First executable step: add one field to the fill-brief template — `claim at <HH:MM:SSZ>` from the hub claim note — before the next replacement cycle is briefed. | 5 | 5 | 5 | 5 | 2 | **22** |
| 3 | **Quote READY->LANDED only split at the squash, and re-measure the flip-leg band every wave.** This wave: 2613 + 405 = 3018 s closes exactly; flip band 225-525 s (median 412 s; git47 405 s) widened from wave259's 212-249 s (median 234 s) as the 387 s squash span compressed into the 87 s done span. A carried-forward band would misstate every flip. | 5 | 5 | 5 | 3 | 3 | **21** |
| 4 | **Grade FIFO with refutations and ties named: exact-position count on validated stamps only (14/16), plus the tied pair quoted (git46/git50 both READY 05:15:58Z) and the two REF stamps (git10, git18) excluded by name.** Squash==done held 20/20 this wave. Counting a relay tie as a break, or a refuted stamp as an order, would invent disorder the relay cannot express. | 4 | 5 | 5 | 3 | 3 | **20** |
| 5 | **Name first-add and squash shas as two distinct objects (git47: `d0072682...` P, absent in clone; `f2b0732` M); never merge or substitute one for another in a chain table, and never invent a relayed tip sha where the brief relays none.** | 3 | 4 | 5 | 5 | 2 | **19** |
| 6 | **Grade first-try only in the bounded form — "no FIX recorded (tier B)" + one-squash-per-row count (M) — and keep the identical probe pair after every zeroing flip (here LANDED+92 s and +269 s, OPEN=0 each, refill filed +200 s after probe 2).** It is the only evidence a seat stayed zeroed — the premise of every fill allocation — and it costs two hub reads. | 4 | 4 | 5 | 3 | 2 | **18** |

**Winner: lesson 1 — validate READY stamps at brief generation.** First executable
step: when the next replacement-cycle brief is built, check each row's READY instant
against its row-id filing decode (READY >= filed) and, for rows already squashed,
against the squash committer stamp (READY <= squash); relay failures as named
refutations. Git47's own stamp passes both ends this wave (+1708 s, +2613 s), so its
3018 s point stands — but the two cohort failures (git10, git18) show the bare relay
cannot be trusted at face value, and an unvalidated stamp silently corrupts every
latency, band and FIFO grade built on it. Lessons 3-5 are the same discipline applied
to legs, orders and shas: quote validated, split, distinct objects instead of
smoothing them into a single invented number.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:5,30`)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | tool: this row's fill20c brief `t_26121306142698df5d` (cycle266): git47 SEEN+READY 05:16:19Z, done 06:06:37Z, no READY sha on the git47 line, twenty allocation lines (git10/git34/git37/git48 READY shas relayed; git46/git50 both READY 05:15:58Z; git50 BURST404 04:11:10Z), probes 06:08:09Z/06:11:06Z OPEN=0, scoped landed >=1289, on 2026-12-13 | 2026-12-13 | tool (0d) | E3-E5, E8-E11, E13; cohort brief clocks; F2-F4; freezes |
| S2 | tool: squash replay (`git show`/`rev-parse`/`log --grep` per row, measured this run): `f2b0732` parent `09332da8`, stamps 2026-12-13T05:59:52Z, 1 file +327, blob == HEAD blob; all twenty squash instants 05:56:58Z-06:03:25Z; payload first-add sha `cat-file` fatal exit 128 | 2026-12-13 | tool (0d) | E5-E9, E11, E12; cohort squash column; F2 validation |
| S3 | tool: predecessor vehicle `studies/git47-wave259-landing-1212.md` (the file the audited row landed, squash `f2b0732`) — payload interior wall freeze 05:05:17Z, READY stanza first-add sha `d0072682...`, and its own audited-row legs (2049 s point = 1800 + 249, 777 s pre-SEEN block, flip band 212-249 s median 234 s) | 2026-12-13 | tool (0d) | E4, E5, E10; F1, F4-F6; structure |
| S4 | tool: `studies/git47-wave255-landing-1212.md` (the file the wave259 row landed, squash `25ec8af`) — 1248 s point = 927 + 321, 1095 s pre-SEEN block, flip band 231-368 s median 268 s | 2026-12-13 | tool (0d) | F1, F4; flip-band series |
| S5 | method: READY-to-LANDED latency discipline — `studies/ready-to-landed-latency-1210.md` (bounds, never a fabricated median; legs split at READY and at the squash) | 2026-12-10 | method (2y) | F1, F6; ranked lesson 3 |
| S6 | tool: `studies/lander-wave-batching-1210.md` — lander wave batching/cluster form (cluster-open instant, drain spans) | 2026-12-11 | tool (2d) | F1, F3; cluster arithmetic |
| S7 | tool: `tools/study_freshness_check.py:5,30` (last touch commit `1a4a4c6`, 2026-12-10) — 60-day tool limit (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (3d) | age classes; CHECK |
| S8 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC), method recorded in `tests/test_fill23_claim_to_land_1210.py:147` (last touch commit `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E2, E10, E13; filing decode; F2 validation |

Dated sources inside their class: S1-S8 = 8 dated sources (>= 5 required).

## Risks and open questions

- Hub instants (SEEN+READY fused second, LANDED `done_at`, the +92 s/+269 s probes,
  `>=1289`) are brief-relayed (B), not read from a live board in this run; the squash
  stamp is the only git-side instant. READY->squash (2613 s) therefore crosses B and M
  clocks — named, tiered, validated, and it closes the 3018 s identity exactly.
- The claim instant for the audited row is NIC: filed->SEEN+READY (1708 s) cannot split
  unclaimed-wait from seat work, and no interior stamp (claim, pytest start/end) is
  relayed. The payload wall freeze (P) bounds work-underway, it does not supply the
  claim second.
- Two cohort READY stamps are REF (git10: READY 1887 s before filing; git18: READY
  90 s after squash). Their cause is NIC — borrowed stamp, relay error or hub clock
  shape cannot be separated from this clone — so both rows' READY legs are excluded,
  while their squash->done legs (435 s, 525 s, M+B) remain quotable.
- The flip-band widening (median 234 s wave259 -> 412 s wave266) is measured, its
  cause is NIC: lander cadence, cluster size (25 -> 20 rows) and the batch-flip timing
  all moved together, and no table here separates them.
- The payload first-add sha (`d0072682...`, P) is not in this clone (`cat-file`
  fatal, M) and the brief relays no tip sha for git47: whether either survives on a
  pruned burst branch is unproven here, so builder-side history past READY is
  bounded, not reconstructed.
- "No FIX recorded" is a bounded negative over the brief's chain + one squash per row
  (M+B); a hub FIX note outside that chain would change F6.

## FILES

studies/git47-wave266-landing-1212.md (new, this file only)

## CHECK lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave266-landing-1212.md` (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave266-landing-1212.md` must exit 0.
- Scope: `git status --porcelain` shows only this studies file added (plus the pre-existing
  unstaged `opencode.json` edit, excluded and never committed).
- Suite: `python3 -m pytest -q` whole suite green.

## CHECK output (measured, not claimed)

Measured by the checker sub-agent this run, and re-run here before commit:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave266-landing-1212.md` -> **25** at final measurement (24 at the checker sub-agent's measurement; the freshness verbatim line below adds one more date-bearing line), exit 0 (>= 5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave266-landing-1212.md` -> exit 0, no STALE line, verbatim: `studies/git47-wave266-landing-1212.md: dated=12 oldest=2026-12-10 reference=2026-12-13`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 86.98s (0:01:26)**, exit 0 (this study adds no code, so the result is the baseline suite).
- Scope: `git status --porcelain` -> ` M opencode.json` (pre-existing harness edit, unstaged, excluded) + `?? studies/git47-wave266-landing-1212.md` (this file, the only addition committed).

READY: branch `burst/t_26121306142698df5d`; first-add sha PENDING (this restating
commit is not that sha's tip).
