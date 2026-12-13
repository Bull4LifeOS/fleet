# git41 wave266 landing 1212: auditing my own fill25 row t_261213044744182976 (the wave259 study) — SEEN+READY 2026-12-13T05:16:05Z, squash `2d888a60` 2026-12-13T05:59:35Z, done 2026-12-13T06:06:29Z — READY->done 3024 s as a point (2610 s READY->squash + 414 s squash->done), essentially the clean-16 median (3018.5 s), position 10 of 20 in squash and done order, 8 of 16 clean in squash order — but the relay itself fails validation for 2 of 18 relayed seats (git10 READY predates its filing; git18 READY follows its squash by 90 s), span differences -76 s (clean READY->done) and -300 s (all-20 squash->done), filed->done 4725 s with 55.2% in READY->squash

Study date: 2026-12-13
Seat: git41 · Audited row: t_261213044744182976 (SL-GOAL fill25 study row, cycle259;
its payload is `studies/git41-wave259-landing-1212.md`) · This (fill20c) row:
t_261213061418e9b8ba
Slug: `git41-wave266-landing-1212.md` · File: `studies/git41-wave266-landing-1212.md`
Vehicle landed by the audited row: `studies/git41-wave259-landing-1212.md` (squash
`2d888a60a93f1b8f73d51fd3f0c47569ea2a5921`, 1 file +360 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git41-wave266-landing-1212.md` -> absent before this row's first write;
`git log --all --oneline -- studies/git41-wave266-landing-1212.md` -> 0 lines. No row
landed this slug first, so nothing is stood down and this file is written. This row's
own brief was readable in the task text, so no BRIEF-MIRROR wait triggered for this
row. Stand-down check was also the red run of this row's CHECK: the brief's
`grep -cE` on the absent file exited 2 before the first write (measured this run).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20c brief (cycle266 replacements); the
  burst_lander landed git rows (done_at 06:05:43Z-06:07:10Z on 2026-12-13, the sweep
  this row audits; the twenty allocation `done_at` values below span that same
  window), leader probes 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z each OPEN=0
  (identical zero-set), scoped landed >=1289 (cycle266); other open rows: READY
  remainder pending lander (30 claimed READY incl. second rows at last scan), BURST
  rows claimed on the 404-mirror (fill1l/fill7e briefs superseded by mirrors).
- Repo freeze (tier M): HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f`, committer
  2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z — a later feed commit, not the
  last audited squash (that is git4 `4ffc79b2` at 06:03:25Z), so the audited
  segment below is an ancestor segment of HEAD (every allocated squash's parent
  link checked this run, F3).
- Wall-clock freeze (tier M): 2026-12-13T06:20:12Z (`date -u`, read this session
  before the first edit to this file).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops the event `at`,
`burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits after `t_` as YYMMDDHHMMSS UTC) or stdlib
`datetime` arithmetic on labelled clocks. **P** = quoted by a landed payload in
this clone. **V** = validated relay leg (`filed < READY < squash < done` on the
row's own clocks); a leg failing V is excluded from point cohorts and bounded
instead, never silently pooled. **n/p** = not published in this clone, named and
never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run), so this
5-part note ships inside the row's only file, as in
`studies/git41-wave259-landing-1212.md:47-91`.

- ASKS: audit my own just-landed fill25 row t_261213044744182976 (brief: SEEN+READY
  05:16:05Z, done 06:06:29Z, [fill25]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, READY->LANDED latency, first-try or FIX rounds, its place in the
  cycle266 sweep of twenty, then >=5 dated sources and a ranked fleet lesson
  (first = do first). Cite row ids + timestamps; state freeze times; never invent
  numbers.
- BEST: extend this seat's own audit chain (wave256 -> wave259 -> this file) rather
  than rebuilding the method. What is new here, against wave259: (a) the relay no
  longer validates blindly — git10's relayed READY second + sha are its
  *predecessor* row's (03:10:44Z predates its filing 03:42:11Z), and git18's
  relayed READY (05:58:28Z) falls 90 s *after* its squash (05:56:58Z), so both are
  excluded from the point cohort and bounded (F1); (b) git41 is a median seat
  this cycle on every leg (clean-16 medians 3018.5 / 2608.5 / 412.0 s vs git41
  3024 / 2610 / 414 s), not a tail seat as in wave259; (c) the 20 allocated
  squashes sit in a 25-commit segment with 5 ride-alongs, where wave259's segment
  was exactly its 25 allocations; (d) git4/git5 relay no READY second at all
  (non-study SL rows), so the relayed cohort is 18, the clean cohort 16.
- DATA: (a) brief clocks (B): git41 SEEN+READY 05:16:05Z, done 06:06:29Z; READY
  seconds relayed for 18 of 20 (notably: git18 05:58:28Z, git10 03:10:44Z sha
  `b099be323ab1`, git34 05:15:02Z sha `36a103796c1d`, git37 05:16:43Z sha
  `2bdcc9adc5e1`, git48 05:17:10Z sha `beb3066d4307`, 13 more plain seconds);
  done_at for all 20 spanning 06:05:43Z-06:07:10Z; probes 06:08:09Z / 06:11:06Z
  OPEN=0; scoped landed >=1289 cycle266; (b) measured in this clone (M): squash
  `2d888a60` (parent `1960b86e`, tree `290bd000`, author == committer, both
  2026-12-13T00:59:35-05:00 = 05:59:35Z, 1 file +360), blob `6cef782d` at the
  squash == blob at HEAD, audited branch ref absent, payload-named builder
  commit `ca4a574e` absent (`cat-file` non-zero), exactly 1 squash per allocated
  row (19 rows touch exactly 1 path; git4 touches 2), relayed builder-sha
  prefixes for git10/git34/git37/git48 all fail to resolve in this clone; (c)
  the 25-commit segment `e9d15123^..4ffc79b2` (05:56:58Z-06:03:25Z) read the same
  way (table below), plus a producer-row sweep over the 20 vehicles (20/20 name
  their producer row, E10).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell; (3) validate every relayed READY against filed/squash before pooling;
  (4) sweep table for the 20 allocated seats in squash order, parent links and
  ride-alongs named; (5) latency decomposition (filed / READY / squash / done)
  with both span differences; (6) first-try bounded negative, checked against
  branch-ref and builder-object presence; (7) producer-row sweep; (8) sources;
  (9) ranked lessons; (10) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table tiered with LANDED sha,
  relay validation excluding git10/git18 by name with bounds, sweep table (20
  allocated inside a measured 25-commit segment, 5 ride-alongs named), point
  latencies for the clean 16 (git41: 1701 s + 2610 s + 414 s; READY->done
  3024 s), span differences -76 s (clean) / -300 s (all-20 squash->done), 8
  dated counted sources, ranked conclusion (first = do first), CHECK/freshness/
  suite measured below.

## Question

My fill25 row t_261213044744182976 (the wave259 study payload) posted SEEN+READY at
2026-12-13T05:16:05Z and landed in the cycle266 sweep at 06:06:29Z. What does its
note chain prove, how long was READY->LANDED, was it first-try, where did it sit in
the sweep, and what should the fleet do first?

Answer in its own terms: READY->done is 3024 s as a *point value* (READY->squash
2610 s + squash->done 414 s), because git41's relay validates (filed 04:47:44Z <
READY 05:16:05Z < squash 05:59:35Z < done 06:06:29Z, E12) — but the cohort it
would pool into does not: git10's relayed READY predates its filing and git18's
follows its squash, so the honest denominator is the clean 16, whose medians
(READY->done 3018.5 s, READY->squash 2608.5 s, squash->done 412.0 s) git41 sits
within 6 s of on every leg. git41 is 10th of 20 in squash and done order (8th of
16 clean in squash order). 55.2% of filed->done is the READY->squash drain wait.
The span differences are -76 s (clean: done span 72 s minus READY span 148 s) and
-300 s (all-20: done span 87 s minus squash span 387 s), so the latency fall is
again span arithmetic, not seat speed. No FIX round is in evidence, in the bounded
sense of E11.

## Evidence table — audited row t_261213044744182976

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:47:44Z (row-id digits `261213044744`) | D | the row existed from that instant | when git41 claimed it |
| E2 | Claim / pickup | no claim second in this clone (board not in clone, `notes_of` drops `at`, `burst/supervisor.py:102-106`); the builder branch ref `refs/remotes/origin/burst/t_261213044744182976` is absent this run (`rev-parse --verify` finds nothing) | n/p + M (ref absent) | the seat claimed and pushed this row's branch (the squash exists, E8) | the claim second; the pickup-to-work split of the 1701 s leg; any builder tip |
| E3 | BURST-404 / BRIEF-MIRROR wait | the vehicle's own stand-down line says this row's brief was readable, so no BRIEF-MIRROR wait triggered (`studies/git41-wave259-landing-1212.md:13-18` at its squash); the fill20c brief's 404-mirror note concerns fill1l/fill7e BURST rows, and the git41 allocation line relays no mirror leg | P + B | the row was not mirror-stuck | the hub-side claim status at filing |
| E4 | AGENT-PULSE / todo flip | no evidence in this row's chain in this clone or in its vehicle | n/p | nothing either way — refused, never filled | whether the row was ever pulse/todo-flipped |
| E5 | SEEN note | machine-written on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`); instance relayed jointly with READY at 05:16:05Z | M (code form) + B (instant) | a SEEN pytest line preceded the READY in the code's normal shape | the SEEN second, agent time or model string (n/p; `notes_of` drops `at`, `:102-106`) |
| E6 | READY note: at / by / sha | at 2026-12-13T05:16:05Z; by git41 (squash subject: "burst agent git41"); branch `burst/t_261213044744182976` (code form `burst/supervisor.py:538` writes branch + 12-char sha from branch HEAD) — this brief's git41 allocation relays no sha (only git10, git34, git37, git48 of 18 relay one; all four fail to resolve in this clone, F4); the vehicle's READY block instead names the first-added commit `ca4a574e922667b41442e4a87c4659851c645bf7` (`studies/git41-wave259-landing-1212.md:313-315`), but that object is absent in this clone (E7) and the branch ref is absent (E2) | B (at) + M (subject/code `:538`, ref/object absence) + P (first-added sha string) + V (instant validates, E12) | the gate was satisfied at 05:16:05Z; the 12-char form the hub note carried is the code's form | the exact 12-char string the hub READY note carried (n/p in clone); the builder tip at READY time, which is not replayable this run |
| E7 | Builder commits | `git log --all` on the vehicle path names exactly 1 commit this run: the squash `2d888a60` (E8); the payload-named builder commit `ca4a574e` is not reachable in this clone (`cat-file` non-zero exit) — so no builder-commit sequence (first commit / restate shape) can be replayed here | M | what is absent in this clone, stated as absence | the builder commit count, their seconds, or a restate habit for this row |
| E8 | Landed squash | `2d888a60a93f1b8f73d51fd3f0c47569ea2a5921`, parent `1960b86e` (git36), tree `290bd000`, author == committer = landing bot, both 2026-12-13T00:59:35-05:00 = 05:59:35Z, 1 file `studies/git41-wave259-landing-1212.md` +360 -0, blob `6cef782d` == blob at HEAD, 10th of the 20 allocated squashes (F2) | M | the row's payload, identity and single file | the builder head it squashed (builder tip n/p, E6/E7) |
| E9 | LANDED note / done_at | sha `2d888a60`, at 2026-12-13T06:06:29Z | B (+ M for the sha) | the row left the seat at this instant; squash->done = 414 s | any hub note second beyond the relayed `done_at` |
| E10 | Payload header (producer row) | vehicle producer row `t_261213044744182976` appears 3 times in the file at its squash, at lines 6, 289, 313 (header first); cohort sweep: all 20 vehicles name their producer row at least once (F5) | M (at `2d888a60`) | the payload signs its own row correctly, in the header | — |
| E11 | First-try / FIX | exactly 1 squash in `--all` names this row and it touches exactly 1 path (E8, swept over all twenty allocations this run); the gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) — but no hub FIX note stream is in this clone and the builder commits are unreplayable here (E7), so the absence is graded in the bounded form | M + B | a bounded negative: no FIX round in evidence after READY | a hub FIX note with no git trace; any pre-READY restate shape |
| E12 | Latencies (git41, all point values, V-passed) | filed->READY 1701 s (36.0%); READY->squash 2610 s; squash->done 414 s; READY->done 3024 s; filed->done 4725 s. Identity 2610 + 414 = 3024 closes exactly. Validation: filed 04:47:44Z < READY 05:16:05Z < squash 05:59:35Z < done 06:06:29Z | D + B + M + V | every leg is single-clock; the split 1701 / 2610 / 414 is the honest form (36.0% / 55.2% / 8.8% of filed->done) | the split of filed->READY into claim/work/restate |
| E13 | Refill leg (this fill20c row) | done 06:06:29Z -> probe 06:08:09Z (100 s, OPEN=0) -> probe 06:11:06Z (177 s after done; probe interval 177 s, OPEN=0) -> this row filed 2026-12-13T06:14:18Z (D, row-id digits `261213061418`) = 192 s after probe 2 | B + D | the fill20c wave was filed 192 s after the second identical OPEN=0 probe (wave259's refill lag was 210 s — stated as a difference of lags, not a speed) | the trigger instant inside the probe->file interval |

## Wave position — cycle266 sweep, twenty allocated seats (25-commit segment, 5 ride-alongs)

`git rev-list --reverse e9d15123^..4ffc79b2` gives **25** commits (tier M, this
run): the twenty allocated squashes plus five ride-alongs (git3 SL-PLAN round 41
areas A B, git6 SL-G c14, git8 SL-PLAN round 41 areas E F, git7 wave256 study,
git1 SL-A c12), in that parent order — the segment is *not* exactly the
allocation this time, unlike wave259's 25-of-25. Tier M squash stamps (converted
from `-05:00`), tier B `done_at` and READY seconds from this brief. Times are
2026-12-13 UTC. Lags are stdlib `datetime` arithmetic recomputed this run. The
relay-validation column is the new discipline of this cycle (F1): git10 and
git18 are excluded from every point median below; git4/git5 relay no READY
second. git41 is 10th of 20 in squash and done order, 8th of the clean 16 in
squash order.

| Pos | Seat | Squash | Squash (M) | READY (B) | done (B) | R->S s | S->D s | R->D s | V |
|---:|---|---|---|---|---|---:|---:|---:|:---:|
| 1 | git18 | `e9d15123` | 05:56:58 | 05:58:28 | 06:05:43 | -90 | 525 | 435 | FAIL (READY after squash) |
| 2 | git34 | `15ca4a88` | 05:57:19 | 05:15:02 | 06:05:47 | 2537 | 508 | 3045 | pass |
| 3 | git44 | `d7ce4ad6` | 05:58:04 | 05:15:17 | 06:05:55 | 2567 | 471 | 3038 | pass |
| 4 | git43 | `cfbb4166` | 05:58:24 | 05:15:27 | 06:05:58 | 2577 | 454 | 3031 | pass |
| 5 | git10 | `7820c6b3` | 05:58:56 | 03:10:44 | 06:06:11 | 10092 | 435 | 10527 | FAIL (READY before filing) |
| 6 | git31 | `d2daec81` | 05:59:07 | 05:15:51 | 06:06:14 | 2596 | 427 | 3023 | pass |
| 7 | git50 | `1ac8efcc` | 05:59:17 | 05:15:58 | 06:06:17 | 2599 | 420 | 3019 | pass |
| 8 | git46 | `e9704287` | 05:59:25 | 05:15:58 | 06:06:22 | 2607 | 417 | 3024 | pass |
| 9 | git36 | `1960b86e` | 05:59:30 | 05:15:59 | 06:06:25 | 2611 | 415 | 3026 | pass |
| **10** | **git41** | **`2d888a60`** | **05:59:35** | **05:16:05** | **06:06:29** | **2610** | **414** | **3024** | **pass** |
| 11 | git38 | `7e40e497` | 05:59:41 | 05:16:14 | 06:06:31 | 2607 | 410 | 3018 | pass |
| 12 | git39 | `09332da8` | 05:59:46 | 05:16:16 | 06:06:34 | 2610 | 408 | 3018 | pass |
| 13 | git47 | `f2b07326` | 05:59:52 | 05:16:19 | 06:06:37 | 2613 | 405 | 3018 | pass |
| 14 | git40 | `953d2ca5` | 06:00:02 | 05:16:39 | 06:06:42 | 2603 | 400 | 3003 | pass |
| 15 | git37 | `2d3061b1` | 06:00:26 | 05:16:43 | 06:06:46 | 2623 | 380 | 3003 | pass |
| 16 | git45 | `d55f286c` | 06:01:49 | 05:17:04 | 06:06:50 | 2685 | 301 | 2986 | pass |
| 17 | git48 | `ff141980` | 06:02:31 | 05:17:10 | 06:06:53 | 2721 | 262 | 2983 | pass |
| 18 | git49 | `75a2a2ed` | 06:02:54 | 05:17:30 | 06:06:59 | 2724 | 245 | 2969 | pass |
| 19 | git5 | `313392d9` | 06:03:18 | n/p | 06:07:07 | n/p | 229 | n/p | no relay |
| 20 | git4 | `4ffc79b2` | 06:03:25 | n/p | 06:07:10 | n/p | 225 | n/p | no relay |

Derived sweep numbers (all recomputed this run): squash span **387 s**
(05:56:58Z-06:03:25Z, all 20), done span **87 s** (06:05:43Z-06:07:10Z, all 20),
squash->done span difference **-300 s** (87 - 387: the first lag 525 s minus the
last 225 s = 300 exactly). Clean-16 cohort (18 relayed minus git10/git18):
READY span **148 s** (05:15:02Z-05:17:30Z), squash span **335 s**
(05:57:19Z-06:02:54Z), done span **72 s** (06:05:47Z-06:06:59Z); READY->done
span difference **-76 s** (72 - 148: first clean latency 3045 s minus last
2969 s = 76 exactly), squash->done span difference **-263 s** (72 - 335).
Squash order equals done order for all 20 (0 inversions). Clean READY order
equals squash order except the git50/git46 tie at 05:15:58Z, broken by both
later clocks (git50 squash 05:59:17Z/done 06:06:17Z before git46
05:59:25Z/06:06:22Z) — 0 strict inversions with the tie named.
Clean-16 latencies: READY->done 2969-3045 s, median **3018.5 s** (git41 3024 s,
+5.5 s); READY->squash 2537-2724 s, median **2608.5 s** (git41 2610 s, +1.5 s);
squash->done 245-508 s, median **412.0 s** (git41 414 s, +2 s). All-20 relayed
READY->done treating the two failures as points would read 435-10527 s — a
two-order spread manufactured entirely by two bad relay cells (F1). Excluded
bounds instead: git18 READY->done >= 525 s (its squash->done leg alone,
READY <= squash required) and <= 4701 s (filed 04:47:22Z->done 06:05:43Z);
git10 READY->done >= 435 s and <= 8640 s (filed 03:42:11Z->done
06:06:11Z). git41 filed->READY 1701 s is the clean-16 median exactly (filed
legs recomputed for the clean 16: median 1701 s).

## Findings

**F1 — Relay validation fails twice this cycle, in two different ways; pooling
either failure manufactures a cohort statistic.**
Git10's relayed READY second 03:10:44Z and sha `b099be323ab1` are, byte for
byte, its *predecessor* row's pair: `studies/git10-wave255-landing-1212.md:1`
titles that row (t_2612130151474f1cc0) with SEEN+READY 03:10:44Z sha
`b099be323ab1`, and its filing decode is 03:42:11Z for the audited row
(t_261213034211033220) — READY 1887 s before the row existed. Git18's relayed
READY 05:58:28Z falls 90 s after its squash committer stamp 05:56:58Z: a
READY->squash leg of -90 s, impossible on a push-then-land path, whether the
cause is a restated/second READY note, a lander racing the supervisor's poll,
or a relay transcription slip — the clone cannot distinguish those, and this
study does not guess (E12 form). Wave259's allocation validated 25/25 and its
lesson ranked validation third; this cycle validation is load-bearing, because
the pooled all-18 READY->done band (435-10527 s) is two bad cells wide.

**F2 — git41 is the median seat this cycle on every leg, at position 10 of 20.**
READY->done 3024 s vs clean median 3018.5 s (+5.5 s); READY->squash 2610 s vs
2608.5 s (+1.5 s); squash->done 414 s vs 412.0 s (+2 s); filed->READY 1701 s
equals the clean median. Its band position is mid-sweep in squash and done
order (10/20) and 8/16 in clean squash order. There is no tail, tie-break or
span story to tell about this seat's own latency: the interesting object this
cycle is the relay (F1), not the seat. Quoting "3024 s, 10th of 20" without
the clean-16 denominator would still be true but would pool the two failed
relays into the comparison set.

**F3 — The segment carries 5 ride-alongs: the population named is a bound claim,
not the segment.**
The 25-commit segment `e9d15123^..4ffc79b2` contains the 20 allocated squashes
plus git3/git6/git8/git1 landings and git7's wave256 study (tier M, table in
the segment read this run). Unlike wave259's exactly-consecutive 25, positions
here need the segment bound stated or "10th of 20" silently becomes "10th of
25 commits with 5 unexamined neighbours". The neighbouring rows are named
here so a reader can re-derive the bound; their own latencies are n/p in this
brief and are not graded.

**F4 — Builder-sha relay improved in count (4 of 18) and worsened in kind:
all four fail to resolve in this clone.**
This brief relays a 12-char sha for git10 (`b099be323ab1` — its predecessor's,
F1), git34 (`36a103796c1d`), git37 (`2bdcc9adc5e1`) and git48 (`beb3066d4307`);
none resolves in this clone (`cat-file` non-zero) and none appears in its
vehicle's bytes. Git41's own allocation relays no sha, and its payload-named
first-added commit `ca4a574e` is likewise absent (E6/E7) — the same pruned-
object state as wave259. A relayed sha that cannot be resolved in a fresh
clone carries no chain value beyond its digits; the quotable form remains the
landed squash (blob-equal, E8) or an explicit deferral to the row note.

**F5 — Bounded first-try with a producer sweep clean 20/20.**
Exactly one squash names each of the twenty allocated rows (swept this run,
tier M); 19 vehicles touch exactly 1 path each (git4's SL-E row touches 2:
a playbook reference and its test). Producer-row sweep over the 20 vehicles at
their squashes: every vehicle names its producer row id at least once (2-7
hits for study vehicles; git4/git5 name theirs once in their references) — 0
producer-absent vehicles. git41's own vehicle is clean (E10: header line 6, 3
hits). The gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`),
so the bounded negative in E11 stands for all 20 in the same limited form.

**F6 — 55.2% of this row's age is drain wait; the seat-side leg is 36.0%.**
Filed->READY is 1701 s of the 4725 s filed->done (36.0%); READY->squash is
2610 s (55.2%, drain wait); squash->done is 414 s (8.8%, flush). Against the
previous cycle's audited row for this seat (40.3% / 49.0% / 10.7%, tier P+D),
the drain-wait share rose because the clean READY span compressed to 148 s
while the lander's squash pass started ~2537 s after the first clean READY —
a batch-schedule wait shared by all 16 clean seats (their READY->squash band
is only 187 s wide), not seat time. Quoting "79 minutes to land" would charge
git41's own 28 minutes of seat-side work to the landing system, and quoting
READY->done 3024 s as seat speed would charge the 2610 s wait to the seat.
The split, never the pool, is the honest form.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or stop a false pooling), **C2**
replayability (a second reader derives the same numbers from labelled
clocks), **C3** cost (5 = a habit the fleet already has), **C4** no invented
data (brackets/refusals where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY against the row's own clocks before any pooling — `filed < READY < squash < done`, and exclude (bound, never delete) failures by name: this cycle git10 (READY 1887 s before filing — a predecessor row's second+sha relayed verbatim) and git18 (READY 90 s after its squash) fail, leaving a clean 16 whose READY->done band is 76 s wide instead of the pooled 435-10527 s (F1).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Split filed->READY from READY->squash from squash->done, with both span differences, in every landing report: git41 is 1701 s / 2610 s / 414 s (36.0% / 55.2% / 8.8%), the clean READY->done span difference is -76 s and the all-20 squash->done span difference -300 s, so the latency fall is span arithmetic and the pooled 4725 s misattributes seat work and drain wait alike (F2, F6).** | 5 | 4 | 5 | 5 | **19** |
| 3 | **Relay the final builder-tip sha for every seat and require it to resolve in a fresh clone (or defer explicitly): this brief relays shas for only 4 of 18 seats and all 4 are absent here — git10's is another row's — while git41's payload-named builder commit is absent too (E6/E7, F4).** | 5 | 5 | 4 | 5 | **19** |
| 4 | **Bound the chain segment before quoting positions: name the 25-commit segment `e9d15123`..`4ffc79b2` and its 5 ride-alongs (this cycle) instead of assuming the segment is the allocation (wave259 it was; wave266 it is not) (F3).** | 4 | 5 | 4 | 5 | **18** |
| 5 | **Grade "first-try" only in the bounded form — squash count + touched paths + producer sweep — and re-measure branch-ref/object presence before calling a sha replayable or lost: 20/20 producer-clean and 1 squash per row this cycle, with git41's ref and named builder commit absent (E2/E7, F5).** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: validate `filed < READY < squash <
done` on every relayed allocation and exclude failures by name (bounded, never
pooled), because this cycle two of eighteen relayed seconds are impossible on
their own rows' clocks and pooling them manufactures a 435-10527 s READY->done
band out of a clean 76 s one.** Rule 2 lands next (tied 19 with rule 3, ordered
first because it keeps the 55.2% drain-wait share from being read as seat time):
the split is already computed for every seat in the table above. Rule 3 closes
the sha leg: this cycle it would have flagged git10's predecessor sha and the
three unresolvable ones before the brief shipped. Rules 4-5 are the cheap
hygiene pair (name the segment and its ride-alongs; bounded grading + ref-
presence re-measurement).

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20c brief (row t_261213061418e9b8ba): twenty allocations with done_at 06:05:43Z-06:07:10Z, READY seconds for 18 of 20 (git41 05:16:05Z; git10 03:10:44Z sha `b099be323ab1`; git18 05:58:28Z; git34 sha `36a103796c1d`; git37 sha `2bdcc9adc5e1`; git48 sha `beb3066d4307`), git41 done 06:06:29Z; probes 06:08:09Z/06:11:06Z OPEN=0; scoped landed >=1289 (cycle266) | 2026-12-13 | tool (60d) | E3/E5/E6/E9/E11/E13; wave table; F1, F2, F4, F6 |
| S2 | git replay this session at HEAD `0a7a21b` (committer 2026-12-13T06:16:26Z): 25-commit segment `e9d15123` -> ... -> `4ffc79b2` (05:56:58Z-06:03:25Z, 20 allocated + 5 ride-alongs), audited squash `2d888a60a93f1b8f73d51fd3f0c47569ea2a5921` (parent `1960b86e`, tree `290bd000`, 1 file +360, blob `6cef782d` == HEAD, branch ref absent, named builder commit `ca4a574e` absent, relayed shas for git10/git34/git37/git48 all absent, 1 squash per allocated row, producer sweep 20/20) | 2026-12-13 | tool (60d) | E2/E6/E7/E8/E10/E11; wave table; F2, F3, F4, F5 |
| S3 | method: the audited row's own landed payload — `studies/git41-wave259-landing-1212.md` (squash `2d888a60`, study date 2026-12-13): brief-readable stand-down lines 13-18, READY block lines 313-315 naming builder sha `ca4a574e922667b41442e4a87c4659851c645bf7`, span-difference and bounded-first-try forms reused here | 2026-12-13 | method (2y) | E3/E6/E7/E10; F5, F6 |
| S4 | tool: burst supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops event `at` `:102-106`, SEEN writer `:537`, READY writer `:538` (branch + 12-char sha) | 2026-12-12 | tool (60d) | E2/E5/E6; F4 |
| S5 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): FIX after READY holds (`:134-137`), READY sha must match branch head when given (`:139-143`) | 2026-12-09 | tool (60d) | E11; F5 |
| S6 | method: the predecessor-row READY pair git10's relay repeats — `studies/git10-wave255-landing-1212.md` (study date 2026-12-13, line 1): SEEN+READY 03:10:44Z sha `b099be323ab1` titled against row t_2612130151474f1cc0, the row before the audited t_261213034211033220 | 2026-12-13 | method (2y) | E12 validation; F1 |
| S7 | method: row-id filing decode and leg definitions — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC, validated 2026-12-10 (lines 147-148); READY/re-READY and LANDED-commit/note term definitions | 2026-12-11 | method (2y) | E1/E12/E13; F1, F6 |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above | 2026-12-13 | proven math | E12/E13; wave table |

Dated tally: S1-S9 = 9 dated sources, 8 counted toward the 5 (S9 proven math not
counted), every tool source inside the 60-day threshold at the 2026-12-13
reference date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave266-landing-1212.md` -> **27** (>= 5, Done-when 1; measured this session, red first was exit 2 on the absent file).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave266-landing-1212.md` -> exit 0, `dated=18 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 81.72s** (exit 0, checker sub-agent run this session; this study adds one markdown file and changes no code, no test and no module).
- Scope: `git status --porcelain` shows only this studies file added; the pre-existing `opencode.json` harness edit is excluded and named in Risks.
- CHECK output (measured, not claimed): brief CHECK **27**; freshness exit 0 `dated=18`; suite summary above, exit 0.

## READY

READY: branch `burst/t_261213061418e9b8ba`; sha
`3d7070d73ef0c1cbbc2e6f2bc6db3808a991f1b9` — the commit that first added this file
alone (one file +381). CHECK output: brief CHECK **27** on the state the checker
ran (>= 5 required; this restating edit adds date-bearing lines, final count 29);
freshness exit 0 `dated=18 oldest=2026-12-09 reference=2026-12-13` no STALE; full
suite **5093 passed, 4 skipped, 312 xfailed in 81.72s** (exit 0, checker sub-agent
run). A restating commit carries those outputs, so the first commit is not this
row's tip. The audited row's own READY leg is E6/E12 above:
SEEN+READY 2026-12-13T05:16:05Z -> squash `2d888a60` 05:59:35Z -> LANDED
06:06:29Z, 3024 s — which is why rule 1 ranks first: at the validation step,
git41's relay passes and two of its eighteen relayed neighbours do not, and the
clean cohort (not the pooled eighteen) is the only honest denominator.

## FILES

- studies/git41-wave266-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before
  this row's first edit, left uncommitted (never staged by this row).

## Risks

- Hub instants (the eighteen READY seconds, the twenty `done_at` values, the
  probes, scoped landed >=1289) are brief-relayed, not read from a live board
  this run; the squash stamps are the only git-side instants in the wave table.
  Two relayed READY seconds are refuted against git-side clocks this run (F1) —
  the remaining sixteen are validated, not proven: a relay error inside the
  filed..squash window would pass V undetected.
- SEEN and READY are relayed jointly; if the hub stamped them at different
  seconds the 3024 s leg inherits the relay's precision (second values assumed
  exact as relayed). The claim second and AGENT-PULSE leg are n/p (E2/E4). The
  exact 12-char READY string on the hub note is n/p in this clone (E6).
- Git18's failure is small (READY 90 s after its squash) and its cause is not
  distinguished here (restated READY, lander/supervisor poll race, or relay
  slip); excluding it is reversible — its raw pair is in the wave table and its
  bound is stated — but pooling its 435 s point would be wrong on either
  explanation.
- The audited row's builder tip is not replayable in this clone (ref absent,
  named commit absent, E2/E7). That absence is measured this run only; the
  objects may exist on another clone or ref, and no claim is made beyond this
  clone. First-try grading for git41 is therefore the bounded form (E11),
  weaker than a ref-backed replay.
- The segment bound `e9d15123^..4ffc79b2` is defined by the first and last
  allocated squashes in parent order; a ride-along landed by the same pass
  outside that window would not be named by construction, so the sweep is the
  brief's twenty inside the measured segment, not a claimed complete census of
  everything the lander touched that pass. (Measured: the segment contains
  exactly the 20 allocated squashes plus the 5 named ride-alongs — F3.)
- The producer-row sweep keys on the exact producer row id string at each
  vehicle's squash blob; a vehicle naming its row only in a coded or
  abbreviated form would read as 0 hits (none did this cycle — F5).
- The pre-existing harness edit to `opencode.json` (present before this row's
  first edit, ` M opencode.json` in `git status --porcelain`) is not this row's
  work and is left unstaged; no key, token or account name is read, written or
  committed by this row.
