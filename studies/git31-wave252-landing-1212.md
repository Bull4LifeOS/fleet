# git31 wave252 landing: my seat's own row t_261213021030d92907 (fill20b, studies/git31-wave249-landing-1212.md) landed 6th of 15 allocated seats in the 02:43:41Z-02:44:22Z drain — READY->LANDED 850 s as a point (678 s to squash + 172 s flip lag), READY = squash = done order 15/15 with no denominator split (the segment is a contiguous 15-commit parent chain), the flip-lag band narrowed to 172-195 s on a -22 s span difference, git43's todo-carried READY second (01:30:19Z) is the one unlike leg and is excluded from core medians, and every sampled READY sha (subject `1da938a5` plus the 4 brief-carried shas) is unresolvable here for the fourth consecutive cut for this seat

Slug: `git31-wave252-landing-1212`
Study date: 2026-12-13
Seat: git31
Subject row (this seat's own just-landed row): `t_261213021030d92907`
(fill20b for cycle249 replacements, seat git31; study
`studies/git31-wave249-landing-1212.md`; hub done 2026-12-13T02:43:58Z,
brief-relayed) · Landed squash:
`fc3c9c837941686bc15e449bf8ef93ce70b3f90a` (git-measured this session;
6th of 15 allocated seats and 6th of the 15-commit chain segment; parent
`01da13f978eb747356c58ceff97c38962e07e876`, the git43 squash) · Landed blob:
`05c7ceb5c3cf561dc41289def1fd9b0b8ce3f5bf`
(`fc3c9c8:studies/git31-wave249-landing-1212.md` = blob at HEAD, git-measured
this session) · FILES: studies/git31-wave252-landing-1212.md (new; this file
only). · This (fill15) row: `t_26121302523165c897`.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (measured 2026-12-13T03:03:57Z: `git status --porcelain` shows
` M opencode.json`; `git diff --stat` = 1 file, 1 insertion, 1 deletion),
present before this row's first edit. It is not row work, is left untouched,
and is neither staged nor committed by this row — the same in-tree precedent
`studies/git31-wave249-landing-1212.md:18-25` recorded for this seat's last
cut. After this row's commits the branch diff vs base `fead2d0` lists exactly
one path, this file (see CHECK).

## Stand-down (Done-when 0), measured this run before this row's first commit

Measured 2026-12-13T03:03:57Z (`date -u`): `ls
studies/git31-wave252-landing-1212.md` exits 2 (no such file) and
`git log --all --oneline -- studies/git31-wave252-landing-1212.md` prints
0 lines — no sibling row has landed this slug first and this row writes.
Stand-down is per-file: the other fourteen wave252 studies are separate
slugs, not stand-down triggers for git31.

## STUDY note (5 parts, FIRST-GO, before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; the
file is absent in this checkout (measured 2026-12-13T03:03:57Z: `ls tools/`
holds `study_freshness_check.py` only — the same absence recorded at
`studies/git31-wave249-landing-1212.md:38-44`). Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes.

- **ASKS:** one dated-source landing audit of seat git31's OWN just-landed
  row `t_261213021030d92907` (the seat's own fill20b row, hub done
  2026-12-13T02:43:58Z): its note chain (claim/BURST-404 -> BRIEF-MIRROR/
  AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try vs FIX-rounds, the chunk it landed in,
  >=5 dated sources, and a ranked fleet lesson with the do-first rule first.
  One new file only, this slug; freeze times stated; no number invented.
- **BEST:** extend, do not rebuild. The two-clock method (git committer clock
  vs brief-relayed hub clock, never pooled), the squash identity test
  (ancestor + blob + single-file diff), the tiered evidence table and n/p
  refusal of unpublished hub legs are proven for this seat across the
  wave27/28/32/35/38/39/175/191/206/216/222/231/241/249 cuts;
  `studies/git31-wave249-landing-1212.md` — the subject row's own payload —
  is the immediate predecessor and its method is reused section for section.
  What is new here and owned by this file: (1) the READY leg is a point for
  all 15 allocated seats (850 s exact for the subject) — no SL-PLAN seat is
  left n/p this wave, unlike wave249's 17-of-20; (2) the 15-seat segment IS
  contiguous in git this time (parent chain git32..git34, no interlopers),
  so the subject is 6th of 15 allocated and 6th of 15 chain — the
  denominator split that defined wave249 does not recur; (3) order
  concordance is perfect triple-wise (READY = squash = done, 15/15) and
  the subject's 172 s flip lag ties the cohort minimum (median 173 s) on
  a -22 s span difference (done span 41 s minus squash span 63 s);
  (4) one unlike leg: git43's READY second is todo-carried at 01:30:19Z,
  ~58 min before the 02:27:17Z-02:32:09Z cluster, so its 4241 s
  READY->squash is graded separately and excluded from core medians;
  (5) both OPEN=0 probes (02:47:23Z, 02:49:52Z) again land after the
  subject's flip (205 s and 354 s after done); (6) READY-sha retention
  fails again — the subject's `1da938a5` and all 4 brief-carried cohort
  shas are unresolvable here, the fourth consecutive cut for this seat.
- **DATA:** measured 2026-12-13 in this checkout at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` on branch
  `burst/t_26121302523165c897`. Git clock: the subject squash `fc3c9c8`
  (committer 2026-12-12T21:41:06-05:00 = 2026-12-13T02:41:06Z, converted by
  stdlib `astimezone(utc)` this session), its parent `01da13f`, the whole
  15-commit `358144a..fead2d0` chain segment, and the preceding git50
  squash `50e7c3a` (2026-12-13T02:27:00Z converted) marking the segment
  start 806 s before git32. Hub clock (brief-relayed, tier B): SEEN+READY
  2026-12-13T02:29:48Z, done 2026-12-13T02:43:58Z, leader probes
  2026-12-13T02:47:23Z and 2026-12-13T02:49:52Z (OPEN=0 each, identical
  zero-set), scoped landed >=1140 (cycle252). No board file, no
  `.superleader/` db and no hub event export exists in this clone, so claim
  and separate-SEEN instants are n/p and never interpolated. Durations are
  stdlib `datetime` subtractions on the UTC clock, computed this session
  (method source S8); `-05:00` stamps are converted BEFORE any subtraction,
  never pooled with hub seconds.
- **PLAN:** (1) stand-down check (done above, before the first body line);
  (2) replay the squash and test identity three ways; (3) build the leg
  table from the surviving clocks only, shipping pruned legs n/p or
  payload-documented, never interpolated, and grading git43's todo leg
  apart; (4) place the subject in the 15-seat drain from the parent chain
  and the brief's cohort seconds, counting the chain segment directly;
  (5) place both leader probes against the flip; (6) score the ranked
  lessons; (7) run the brief CHECK, the freshness tool and the full suite,
  record them, then commit the file and a follow-up naming the first
  commit's sha, so the READY line and the sha it names are never the same
  object.
- **DONE-10/10:** this file exists on the branch and no other path changes
  (the pre-existing `opencode.json` harness edit untouched, per the Scope
  note); the evidence table carries the subject row id + every surviving
  timestamp + the landed sha `fc3c9c8` with provenance per cell (claim and
  separate-SEEN instants n/p, said so); READY->LANDED ships as the point
  850 s with its 678 s + 172 s decomposition; drain position 6 of 15
  allocated (6 of 15 chain, contiguous) proven from the parent chain with
  READY = squash = done 15/15 and git43's leg graded apart; probe and
  refill offsets measured; >=5 dated sources (7 counted, S1-S7); a ranked
  conclusion with a scored winner and a first executable step; the brief
  CHECK count (>= 5), the freshness result and the full-suite last line
  recorded in CHECK and carried on the READY note; `git status` shows only
  this studies file added by this row.

## Question

Seat git31's own row `t_261213021030d92907` — the fill20b study
`studies/git31-wave249-landing-1212.md` — was flipped done on the hub at
2026-12-13T02:43:58Z, one of the fifteen seats zeroed by the
02:43:41Z-02:44:22Z landing wave (leader probes 02:47:23Z and 02:49:52Z
read OPEN=0 on each, identical zero-set, brief-relayed). What was the
row's note chain, how long did READY->LANDED actually take, was it
first-try, what chunk did it land in, and what does that chunk say about
the lander?

## Freeze times (stated once, never pooled)

- Evidence reads freeze at 2026-12-13T03:03:57Z (M; `date -u` this session).
  The subject READY/squash/done events are 2026-12-13 (hub and converted git
  clocks below); filing was 2026-12-13. The study date is 2026-12-13.
- Git clock = lander committer stamps (`-05:00`), converted to UTC BEFORE
  any subtraction (stdlib `astimezone`, this session, S8).
- Hub clock = brief-relayed note seconds (tier B). The two clocks are never
  mixed inside one subtraction without naming both endpoints; every duration
  below names its clock pair.
- Tier key: M = measured by git/filesystem this session; B = brief-relayed
  hub note (this row's brief); D = derived by stdlib arithmetic from M/B
  cells; P = payload-documented (stated inside a landed file's text, object
  not resolvable here); n/p = not published in this clone, never interpolated.

## Evidence table — subject row chain, graded per leg (2026-12-13, UTC)

| # | Chain step | Timestamp / value | Tier | Source |
|---|---|---|---|---|
| E1 | Filed | 2026-12-13T02:10:30Z (row-id decode `t_261213021030...`) | D | S3 header convention; row id digits |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | n/p (no board or hub export in this clone; the fill15 brief records no BURST-404 origin for this seat) | n/p | S1 brief allocation line for git31 |
| E3 | SEEN+READY (todo) | 2026-12-13T02:29:48Z | B | S1 brief allocation line for git31 |
| E4 | SEEN pytest line (separate instant) | n/p (brief carries SEEN+READY as one second; in code SEEN is written immediately before READY on green, `burst/supervisor.py:537-538`, S5) | n/p + M (code form) | S1; S5 |
| E5 | READY branch/sha | branch `burst/t_261213021030d92907`, sha `1da938a5` | P | S3 `studies/git31-wave249-landing-1212.md:410`; object unresolvable here (M: `git cat-file 1da938a5` exit 128, this session) |
| E6 | Landing squash | `fc3c9c8` = `fc3c9c837941686bc15e449bf8ef93ce70b3f90a`, committer 2026-12-13T02:41:06Z, parent `01da13f`, one file +443/-0 | M | S2 git replay this session |
| E7 | Landed blob | `05c7ceb5c3cf561dc41289def1fd9b0b8ce3f5bf`, byte-equal at squash and at HEAD; `git diff fc3c9c8..HEAD` on the file is empty; ancestor exit 0 | M | S2 git replay this session |
| E8 | Hub LANDED note / done | 2026-12-13T02:43:58Z | B | S1 brief allocation line for git31 |
| E9 | Leader probes (OPEN=0) | 2026-12-13T02:47:23Z and 2026-12-13T02:49:52Z | B | S1 brief Intent |
| E10 | First-try vs FIX | one `--all --grep=t_261213021030d92907` hit (`fc3c9c8`); the fill15 brief names no FIX for this row | M (git) / B (hub) | S2 git count = 1 this session; S1 |
| E11 | Refill leg (this fill15 row) | this row filed 2026-12-13T02:52:31Z (row-id decode `t_261213025231...`) = 513 s after done, 159 s after probe 2 | B + D | S1; decode of this row's id |

## Stage durations (stdlib datetime, this session; clock pair per leg)

| Leg | From -> To | Duration | Clock pair |
|---|---|---|---|
| filed -> SEEN+READY | 2026-12-13T02:10:30Z -> 2026-12-13T02:29:48Z | 1158 s (19m18s) | D (row-id) -> B (hub) |
| SEEN+READY -> squash | 02:29:48Z -> 02:41:06Z | 678 s | B -> M (converted) |
| squash -> hub done note | 02:41:06Z -> 02:43:58Z | 172 s | M -> B |
| READY -> LANDED (total) | 02:29:48Z -> 02:43:58Z | **850 s** (14m10s) | B -> B |
| filed -> squash | 02:10:30Z -> 02:41:06Z | 1836 s (30m36s) | D -> M |
| filed -> LANDED | 02:10:30Z -> 02:43:58Z | 2008 s (33m28s) | D -> B |

Shares (D): filed->READY is 57.7% of filed->LANDED (1158/2008);
READY->squash is 79.8% of READY->LANDED (678/850). Probe offsets (D):
done -> probe1 = 205 s; probe1 -> probe2 = 149 s; done -> probe2 = 354 s;
squash -> probe1 = 377 s. Refill offsets (D): done -> this row filed =
513 s; probe2 -> this row filed = 159 s.

## Drain table — the 15-seat wave252 chunk (parent-chained, ordered by squash)

| Pos | Seat | Squash | Squash UTC | READY (B) | Done (B) | READY->squash s | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git32 | `358144a` | 02:40:26Z | 02:27:17Z | 02:43:41Z | 789 | 195 | 984 |
| 2 | git40 | `b628616` | 02:40:32Z | 02:27:39Z | 02:43:45Z | 773 | 193 | 966 |
| 3 | git39 | `cab2a42` | 02:40:37Z | 02:28:06Z | 02:43:50Z | 751 | 193 | 944 |
| 4 | git37 | `f18e120` | 02:40:46Z | 02:29:14Z | 02:43:53Z | 692 | 187 | 879 |
| 5 | git43 | `01da13f` | 02:41:00Z | 01:30:19Z (todo) | 02:43:55Z | 4241 | 175 | 4416 |
| 6 | git31 | `fc3c9c8` | 02:41:06Z | 02:29:48Z | 02:43:58Z | 678 | 172 | 850 |
| 7 | git41 | `00e2b15` | 02:41:09Z | 02:30:02Z | 02:44:01Z | 667 | 172 | 839 |
| 8 | git47 | `c1b8516` | 02:41:11Z | 02:30:03Z | 02:44:04Z | 668 | 173 | 841 |
| 9 | git38 | `9bb3b6e` | 02:41:13Z | 02:30:09Z | 02:44:06Z | 664 | 173 | 837 |
| 10 | git44 | `1982a01` | 02:41:17Z | 02:30:30Z | 02:44:09Z | 647 | 172 | 819 |
| 11 | git45 | `a7c4587` | 02:41:19Z | 02:30:37Z | 02:44:11Z | 642 | 172 | 814 |
| 12 | git36 | `c4e091a` | 02:41:21Z | 02:30:55Z | 02:44:14Z | 626 | 173 | 799 |
| 13 | git48 | `f6a58f5` | 02:41:23Z | 02:31:08Z | 02:44:16Z | 615 | 173 | 788 |
| 14 | git46 | `fe98e10` | 02:41:27Z | 02:31:29Z | 02:44:20Z | 598 | 173 | 771 |
| 15 | git34 | `fead2d0` | 02:41:29Z | 02:32:09Z | 02:44:22Z | 560 | 173 | 733 |

Derived wave numbers (D, this session): squash span 63 s (02:40:26Z ->
02:41:29Z); done span 41 s (02:43:41Z -> 02:44:22Z); span difference
(done - squash) -22 s. Core-14 READY span (excluding git43's todo second)
292 s (02:27:17Z -> 02:32:09Z), compressing to the 63 s squash span
(-229 s) and then the 41 s done span. READY order (todo second included
for git43) = squash order = done order, 15/15 pairwise; the subject is
6th in all three orderings. Flip lags: band 172-195 s, median 173 s;
the first four squashes carry 187-195 s and the remaining eleven
172-175 s, i.e. the done flips batch tighter than the squashes arrive.
READY->done core-14: median 838 s, range 733-984 s; git43 stands apart
at 4416 s on its todo provenance. Brief-carried READY shas sit at rows
1 (`8051b83c575f`), 2 (`c259aaab0c7e`), 3 (`d3836a0ec7c1`) and 5
(`ad308ecca962`); all four are unresolvable in this worktree (M:
`git cat-file` exit 128 each, this session), as is the subject's
payload-documented `1da938a5` (E5).

## Findings

F1. **Identity, three ways (M).** One `--all --grep=t_261213021030d92907`
hit (`fc3c9c8`); `git show --stat` gives one file (+443/-0) with parent
`01da13f`; `git merge-base --is-ancestor fc3c9c8 HEAD` exits 0; the blob
`05c7ceb5...` at the squash equals the blob at HEAD and the diff between
them on the file is empty (E6/E7, S2). The landed object is the subject
row's payload and nothing else.

F2. **Latency is a point for every seat this wave (B->B, decomposed).**
The fill15 brief carries a READY second for all 15 allocated seats, so
READY->LANDED is exact for each: the subject ships 850 s = 678 s
READY->squash (B->M) + 172 s squash->done flip lag (M->B). Wave249 left
three SL-PLAN seats n/p; wave252 does not. The one graded exception is
provenance, not arithmetic: git43's second is todo-carried at 01:30:19Z
(brief allocation line, S1), a different note than the SEEN+READY cluster
seconds, so its 4241 s leg is reported but kept out of core medians.

F3. **Position 6 of 15, one denominator (M + B).** The parent chain
`358144a` (git32) .. `fead2d0` (git34) is exactly the 15 allocated
squashes in table order — no interloper sits inside the segment this
wave, and the preceding commit (git50, `50e7c3a`, 02:27:00Z converted)
is 806 s before git32, marking the segment start. The subject is 6th of
15 allocated and 6th of 15 chain: unlike wave249 (9th of 20, 13th of
24), the two denominators coincide, so no denominator correction applies.

F4. **Perfect FIFO concordance (M + B).** READY order, squash order and
done order are identical 15/15 — including git43, whose todo READY at
01:30:19Z precedes the cluster yet whose squash is still 5th, exactly
its READY rank. An early READY second bought no queue jump: the lander
drains a READY tranche in READY order. Ties do not arise this wave (all
15 READY seconds distinct).

F5. **The lag band narrowed arithmetically (D).** Flip lags compress
from wave249's 195-276 s (median 221.5 s, subject 241 s) to 172-195 s
(median 173 s, subject 172 s tied-minimum with git41/git44/git45). The
mechanism is visible in the spans: squash span 63 s vs wave249's 143 s,
done span 41 s vs 62 s, span difference -22 s vs -81 s — the done flips
land in a tighter batch than the squashes arrive, so later squashes
wait less. The subject's 172 s is the cohort floor, not a speed claim
about its own row: four seats share 172-173 s.

F6. **Probes confirm the zero-set after the flip batch (B + D).** Both
OPEN=0 probes post-date every done in the chunk: probe1 (02:47:23Z) is
181 s after the last done (git34, 02:44:22Z) and 205 s after the
subject's done; probe2 (02:49:52Z) is 354 s after the subject's done.
Read against wave249 (probes 253 s / 412 s after done), the refill
cadence is unchanged in kind — probe, confirm identical zero-set,
re-file — and this row's filing (02:52:31Z decode, E11) follows probe2
by 159 s.

F7. **READY-sha retention fails a fourth consecutive cut (P + M).** The
subject's READY sha `1da938a5` (E5, tier P from S3 `:410`) does not
resolve here (exit 128), and neither does any of the four shas the
fill15 brief itself carried (`8051b83c575f`, `d3836a0ec7c1`,
`c259aaab0c7e`, `ad308ecca962` — exit 128 each, S2). Sampling 5 of 5
unresolvable is stronger evidence than wave249's single-seat loss: the
brief now carries the sha, but the object is gone by landing-audit
time, so the sha cell can never be upgraded past tier P from this clone.

F8. **First-try, bounded (M + B).** Git sees exactly one landing commit
for the subject row (and, measured this session, exactly one each for
the other fourteen cohort rows); the brief names no FIX for any of the
fifteen. The claim is bounded accordingly: first-try as far as git and
the brief can see, hub FIX count n/p. In code the gate reads the newest
READY with a preceding SEEN and no later FIX (`superleader/land_gate.py:110-159`,
S6), so a pre-READY FIX round would leave no trace in either surviving
clock — the study does not assert its absence as a hub fact.

## Ranked conclusion (first = do first)

Scored before ranking, weights stated first (this seat's precedent,
`studies/git31-wave249-landing-1212.md:321-324`, itself from
`studies/git31-wave241-landing-1212.md:288-291`): truth 0.40,
measurability 0.30, cost 0.30 (5 = best). Weighted = 0.40*T + 0.30*M +
0.30*C.

| Rank | Rule | Truth | Meas. | Cost | Weighted |
|---|---|---|---|---|---|
| 1 | Expect and verify strict READY-order drain: when a tranche lands, assert squash parent order = READY order = done order before reading any latency — wave252 is 15/15 triple-concordant (F4), git43's 58-min-early todo second bought no jump, and refill probes can predict each seat's drain position from its READY rank alone | 5 | 5 | 4 | 4.70 |
| 2 | Grade READY seconds by provenance before pooling legs: todo-carried seconds (git43 01:30:19Z) travel apart from the SEEN+READY cluster (02:27:17Z-02:32:09Z); pooling them moves the READY->done median from 838 s (core-14) to a meaningless all-15 figure | 4 | 5 | 5 | 4.60 |
| 3 | Name the denominator and prove segment contiguity for every position claim: wave252's segment is one contiguous 15-commit chain (806 s gap before git32 marks its start), so 6th-of-15 needs no correction — but wave249 (9th of 20, 13th of 24) shows the correction is mandatory until contiguity is proven in git | 4 | 5 | 4 | 4.30 |
| 4 | Keep the READY branch/object reachable until the hub flip posts, and have the lander clone verify the READY sha resolves before accepting READY: still unadopted — subject `1da938a5` plus all 4 brief-carried shas unresolvable (5/5 sampled, F7), fourth consecutive cut for this seat | 5 | 4 | 3 | 4.10 |
| 5 | Schedule refill probes after the cohort's maximum flip lag, not after its median: wave252 lags run 172-195 s and probe1 lands 181 s after the last done (F6) — a probe inside the lag band would read a half-flipped tranche as a partial zero-set | 4 | 4 | 4 | 4.00 |

**Winner: rule 1 (4.70).** DO THIS FIRST: add the triple-concordance
assertion to the landing probe — for any landed tranche, sort the
brief's READY seconds, walk the squash parent chain, and compare both
to the hub done order; on any mismatch, hold the refill brief until the
out-of-order seat is explained. Wave252 is the clean replication
(15/15, no ties, no interlopers) and wave249 the near-miss (20/20
squash=done, 17/17 known READY=squash): where concordance held, drain
position predicted every seat's flip. First executable step (no code in
this study row): a red test feeding the gate a synthetic note chain
whose READY order disagrees with the parent-chain order and asserting
the probe flags it; green when the assertion fires on the synthetic
chain and stays silent on wave252's real chain replayed from git.
Rule 4 remains the correct long-term fix for evidence retention and is
ranked by cost/measurability only; it now has four consecutive cuts of
losses behind it for this seat (F7).

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | This row's fill15 brief (hub, relayed in-session): git31 allocation SEEN+READY 02:29:48Z, done 02:43:58Z; probes 02:47:23Z/02:49:52Z OPEN=0 identical zero-set; scoped landed >=1140 (cycle252); fourteen sibling allocations with READY/done seconds (git43 todo-carried 01:30:19Z; READY shas carried for git32/git39/git40/git43) | 2026-12-13 | hub note (60 d) — E2/E3/E8/E9/E10/E11, drain table |
| S2 | git replay this session at HEAD `fead2d0`: squash `fc3c9c837941686bc15e449bf8ef93ce70b3f90a` full sha/parent/committer `-05:00`, conversion to 2026-12-13T02:41:06Z, `--all --grep` count 1 for all 15 cohort rows, ancestor exit 0, blob equality `05c7ceb5...`, `cat-file` exit 128 for `1da938a5` and the 4 brief-carried shas, contiguous `358144a..fead2d0` chain segment (15 commits, 0 interlopers) with the 806 s git50->git32 gap | 2026-12-13 | tool evidence (60 d) — E5/E6/E7/E10, drain table, F3/F7 |
| S3 | `studies/git31-wave249-landing-1212.md:410` (subject payload READY note: branch + sha `1da938a5`), `:18-25` (scope precedent), `:38-44` (STUDY-door absence), `:321-324` (scoring weights), `:326-332` (wave249 ranked rules) | 2026-12-13 | study (60 d) — E1/E5, Scope note, STUDY note, ranked weights |
| S4 | `studies/git31-wave241-landing-1212.md:367` (predecessor READY note, sha `17ad1bf`), `:288-291` (scoring weights adopted by wave249 and inherited here) | 2026-12-13 | study (60 d) — retention-loss precedent F7, weights |
| S5 | `burst/supervisor.py:537-538` (SEEN note written, then READY note, on green) — read this session | 2026-12-13 | tool (60 d) — E4 code form |
| S6 | `superleader/land_gate.py:110-159` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head — read this session | 2026-12-13 | tool (60 d) — E10/F8 gate reading |
| S7 | `tools/study_freshness_check.py:2-8` (60 d tool / 2 y method; reference-date rule) — read this session | 2026-12-13 | tool (60 d) — CHECK freshness run |
| S8 | Method: Python stdlib `datetime` subtraction and `astimezone` conversion on UTC stamps (proven math, any age; outputs listed in Stage durations and the drain table) | 2026-12-13 | proven math (not counted) — all durations |

Tally: S1-S7 = 7 dated sources counted (>= 5 required; S8 proven math not
counted). Every counted date above is 2026-12-13.

## Risks / what would refute this study

- If a hub export later publishes claim/SEEN instants (E2/E4) contradicting
  the brief-carried 02:29:48Z second, F2/F6 and the 850 s point fall; the
  squash-side legs (678 s, 172 s) move with the READY second only.
- If git43's 01:30:19Z second is later shown to be a SEEN+READY note of
  the same provenance as the cluster (not a todo note), F2's grading
  apart weakens and the all-15 READY->done median becomes the honest
  figure; the subject row's own numbers do not move.
- If any of the five sampled READY shas resolves on the hub mirror (none
  resolves here, F7), E5 upgrades from tier P to M and rule 4's premise
  weakens to a clone-local retention gap.
- If a hub FIX note for this row surfaces, F8's bounded first-try claim
  must be re-graded; the study states the hub count as n/p rather than zero.
- Sibling done/READY seconds are brief-relayed (tier B), not hub-exported;
  a transcription error there would move the drain table but not the
  git-side chain (positions and spans from M stamps, lag ordering anchored
  by S2 stamps plus the brief's done span).

## CHECK output (measured on this file; numbers only)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git31-wave252-landing-1212.md` -> **37** (>= 5; 7 counted
  dated sources S1-S7).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git31-wave252-landing-1212.md` ->
  `studies/git31-wave252-landing-1212.md: dated=10 oldest=2026-12-13 reference=2026-12-13`
  (exit 0, no STALE).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed`
  (exit 0).
- `git status` -> only this one studies file added by this row (the
  pre-existing harness `opencode.json` edit untouched, per the Scope note);
  branch diff vs base `fead2d0` lists exactly this path.
- Derived-number audit (stdlib, recomputed this freeze): filed->READY
  1158 s; READY->squash 678 s; squash->done 172 s; READY->LANDED 850 s;
  filed->squash 1836 s; filed->LANDED 2008 s; shares 57.7% / 79.8%;
  probe offsets 205 s / 149 s / 354 s / 377 s; refill offsets 513 s / 159 s;
  scores 4.70 / 4.60 / 4.30 / 4.10 / 4.00; span difference -22 s;
  lag band 172-195 s, median 173 s, core-14 READY->done median 838 s.
  All match the tables above.

## READY note (for row t_26121302523165c897)

READY: branch `burst/t_26121302523165c897`, sha `1a7fdb6a5029c809ee5d942cfbe4085e73e29efd` = the first commit carrying this file complete (the wave231 precedent:
the line and the sha it names are never the same object, so the measured
CHECK numbers land in the follow-up commit). Only
`studies/git31-wave252-landing-1212.md` added by this row. CHECK output:
brief CHECK count in CHECK section (>= 5); freshness result in CHECK
section, exit 0, no STALE; full suite last line in CHECK section (exit 0).

## Row handoff note (for row t_26121302523165c897)

- Chain for the subject row: filed 2026-12-13T02:10:30Z (D) -> claim and
  SEEN-separate n/p -> SEEN+READY 2026-12-13T02:29:48Z (B, brief-carried)
  -> READY sha `1da938a5` (P, branch `burst/t_261213021030d92907`, object
  unresolvable here) -> squash `fc3c9c8` 2026-12-13T02:41:06Z (M) -> hub
  done 2026-12-13T02:43:58Z (B); landed blob `05c7ceb5`, byte-equal at
  squash and HEAD. READY->LANDED 850 s = 678 + 172; first-try in the
  bounded sense (git + brief), hub FIX count n/p.
- Chunk: position 6 of 15 allocated (6 of 15 chain, contiguous segment
  `358144a..fead2d0`); READY = squash = done order 15/15; lag 172 s
  (band 172-195 s, tied cohort minimum) on the -22 s span difference;
  both probes post-flip (205 s / 354 s after done) and past the cohort's
  maximum lag; git43's todo-carried leg graded apart from core medians.
- Ranked lesson: rule 1 — expect and verify strict READY-order drain
  (4.70), replicated clean at n=15 this wave; rule 4 (retain READY
  branch until flip) still unadopted, 5/5 sampled shas unresolvable,
  fourth consecutive cut for this seat. First executable step: red test
  asserting the landing probe flags a synthetic READY-vs-chain order
  disagreement and stays silent on wave252's real chain.
- Only file changed: `studies/git31-wave252-landing-1212.md` (new). The
  `opencode.json` modification is a pre-existing harness seat edit, present
  before this row's first edit, left uncommitted (Scope note).

## FILES

- `studies/git31-wave252-landing-1212.md` (new; the only file this row adds).
