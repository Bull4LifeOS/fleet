# git18 wave266 landing 1212: auditing my own fill25 row t_261213044722e96795 — the upper-bound sanity failure: relayed SEEN+READY 05:58:28Z lands 90 s *after* this row's own squash 05:56:58Z, so READY->done is a bracket [525, 4701] s, never the nominal 435 s; position 1 of 20 in both squash and done order; lag 525 s = largest in the wave and pure position arithmetic on a 387 s landed span compressed to an 87 s done span (span difference -300 s)

Study date: 2026-12-13
Seat: git18 · Audited row: t_261213044722e96795 (SL-GOAL fill25 study row, cycle259 replacement; its payload is `studies/git18-wave259-landing-1212.md`) · This (fill20c) row: t_261213061405b58cc6
Slug: `git18-wave266-landing-1212` · File: `studies/git18-wave266-landing-1212.md`
Vehicle landed by the audited row: `studies/git18-wave259-landing-1212.md` (landed commit `e9d15123febd039eb83b47cf27073be4a63cd60f`, 1 file +210 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git18-wave266-landing-1212.md` -> ABSENT before this row's first write
(measured this session); no `*wave266*` slug for this seat exists in `studies/`. No row
landed this slug first, so nothing is stood down and this file is written. The pre-existing
harness-written `opencode.json` modification (`git status --porcelain` -> ` M opencode.json`)
is present before this row's first edit, is outside this row's brief and is not staged.

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill20c brief (cycle266 replacements); burst_lander
  landed git rows done 06:05:43Z-06:07:10Z on 2026-12-13, zeroing the twenty allocated
  seats; leader probes 2026-12-13T06:08:09Z and 2026-12-13T06:11:06Z each OPEN=0 with an
  identical zero-set; scoped landed >=1289 (cycle266). Allocation for this seat: audited
  row done 06:05:43Z, "(SEEN+READY 05:58:28Z) [fill25]".
- Repo freeze (tier M): HEAD `0a7a21bac05e6c4d5ef35a02127788eea2645d9f` (committer
  2026-12-13T01:16:26-05:00 = 2026-12-13T06:16:26Z); the audited landed commit
  `e9d15123` is an ancestor of HEAD (`git merge-base --is-ancestor`, exit 0, measured
  this run); its blob `d11601e4b4fe` == HEAD blob for the wave259 file (0-line diff).
- Wall-clock freeze (tier M): 2026-12-13T06:22:00Z (`date -u`, read this session before
  the first edit to this file).
- Audited row's clocks: filed 2026-12-13T04:47:22Z (D, row-id digits `261213044722`);
  SEEN+READY relayed conjointly at 05:58:28Z (B); landed commit 05:56:58Z (M); done
  06:05:43Z (B).
- This row's clocks: filed 2026-12-13T06:14:05Z (D, row-id digits `261213061405`);
  502 s after the audited row's done, 179 s after probe 2.

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored and `notes_of` drops `at`,
`burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS
UTC). **P** = quoted by a landed file in this clone. **A** = in-artefact text (M as text
inside the landed blob; the claim it carries is agent-stated, never a hub second).
**NIC** = not in clone, named and never filled. **V** = validation of a B READY second
against the same row's bounds: filing (D) below and squash (M) above — outside either bound
the relay is impossible for this row.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/` holds
`study_freshness_check.py` only), so this 5-part note ships inside the row's only file, as
in `studies/git18-wave259-landing-1212.md:11-19` and `studies/git45-wave266-landing-1212.md:45-94`.

- ASKS: audit my own just-landed row t_261213044722e96795 — its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, its place in the
  wave266 drain, then >=5 dated sources and a ranked fleet lesson (first = do first). Cite
  row ids + note timestamps; state freeze times; never invent numbers. The distinctive
  fact this row carries: its relayed READY second 05:58:28Z is 90 s *after* its own
  landed squash 05:56:58Z — the upper-bound sanity failure, the mirror image of git10's
  lower-bound (predecessor-carry) failure in the same wave.
- BEST: extend this seat's own audit chain (wave251 payload -> wave255 payload ->
  wave259 payload -> this file) and its evidence-table form instead of rebuilding them.
  What is new here: (a) the relayed-READY sanity check that passed 25/25 in wave259 and
  16/20 in wave266 now fails for *this* seat on the upper inequality — git18 is the one
  allocated row whose READY postdates its squash, so the check is not a tail event on
  someone else's row, it is this seat's own chain leg; (b) position 1 of 20 in both
  squash and done order makes the lag 525 s the wave's largest, but it is pure position
  arithmetic on a 387 s landed span collapsing to an 87 s done span (span difference
  -300 s) — the same construction as every other seat, not a slow seat; (c) the in-clone
  READY->done band widens to [525, 4701] s because the relayed point (435 s) is below it,
  and no builder-tip bound survives (branch pruned, payload-named first commit
  `a1b1e9bc` fails `git cat-file`); (d) only 4 of 20 allocation lines relay a READY sha
  and all 4 are fatal objects in this clone, git18 relays none, git4/git5 relay no READY
  second at all, and git46/git50 share one READY second (05:15:58Z).
- DATA: (a) brief clocks (B): audited row SEEN+READY 05:58:28Z (no READY sha relayed on
  the git18 allocation line), done 06:05:43Z; probes 06:08:09Z/06:11:06Z OPEN=0; scoped
  landed >=1289 cycle266; (b) measured in this clone (M): landed commit `e9d15123`
  (parent `068963b1`, author == committer, both 2026-12-13T00:56:58-05:00 =
  2026-12-13T05:56:58Z, 1 file +210), blob `d11601e4` == HEAD blob, 0-line diff,
  ancestor exit 0, exactly 1 `--all --grep` hit for this row and for each of the other
  19 allocated rows, landed stamps for all 20 allocated rows; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `superleader/land_gate.py:110-159`
  `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave266 table for the 20 allocated seats in landed order with stamp spans, the
  main-cluster split, the two sanity failures named and the tie named; (4) chain
  decomposition (filed / relayed READY / landed / done, shares named, bracket where the
  relay fails); (5) first-try bounded negative; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite via checker.
- DONE-10/10: stand-down measured, evidence table tiered, wave266 table (20 seats, span
  difference -300 s, order identity 20/20, main-cluster median with the two failures
  bracketed by name), READY->done bracket [525, 4701] s with the nominal 435 s flagged
  invalid by V, >=5 dated sources, ranked conclusion (first = do first), only this
  studies file added.

## Question

My fill25 row t_261213044722e96795 — the row that wrote this seat's wave259 study —
reached SEEN+READY at 05:58:28Z and flipped done at 06:05:43Z in the cycle266 tranche
sweep. What does its note chain prove, how long was READY->LANDED and where inside it
did the wait sit, was it first-try or FIX rounds, where did it sit in the 20-seat
drain, and what should the fleet do first?

Answer in its own terms: READY->done is **not** a point value for this row — the relayed
READY second 05:58:28Z is 90 s *after* this row's own landed squash 05:56:58Z, so it fails
the `READY <= landed` inequality (V-upper) and the nominal 435 s is invalid; the honest
in-clone bracket is **[525, 4701] s** (squash->done lower bound, filing->done upper bound),
with the landed->done leg a clean point at 525 s and the filed->landed leg a clean point at
4176 s. The wait sits almost entirely before the landed commit (4176 s of the 4701 s row
age, 88.8%), and the 525 s lag is the wave's largest — but it is position 1 of 20 on a
387 s landed span compressed to an 87 s done span, i.e. tail+dwell+flush arithmetic, not
seat pace. There is no FIX round in evidence — one landed commit names the row (E9) — but
that is a bounded negative only, because the builder branch is pruned and the payload's
READY stanza carries no timestamp. The cohort check that reverses against wave259: wave259
passed `filed <= READY <= landed` 25/25, wave266 fails it twice, once on each inequality,
and this seat is the one that fails the upper inequality.

## Evidence table — audited row t_261213044722e96795

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:47:22Z (row-id digits `261213044722`) | D | the row existed from that instant | when git18 claimed it |
| E2 | Claim / pickup | no carrier in this clone: board not in clone, `notes_of` drops `at` (`burst/supervisor.py:102-106`); no claim second relayed on the git18 allocation line | NIC | the claim sits between filing and the SEEN note, by construction | the claim second; the claim/work split of the pre-READY leg |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | none relayed for git18 on this allocation line; the brief's generic mirror note names the BURST rows it superseded (fill1l/fill7e briefs), not this row; the git50 line relays "BURST404 04:11:10Z -> mirror" | B (absence) + NIC | no mirror wait is relayed on this row's chain | that no attempt failed unrelayed; the forms exist (`burst/supervisor.py:474` brief-not-readable note, `:527` BURST note) |
| E4 | SEEN note | separate instant n/p; relayed conjointly with READY at 05:58:28Z ("SEEN+READY 05:58:28Z") | B (conjoint) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`, pytest tail at `:530-531`); a fused second is that code's normal shape | SEEN's own second or its pytest tail text (hub-side only) |
| E5 | READY note | at 2026-12-13T05:58:28Z, no sha relayed on this brief's git18 line; the payload's own READY stanza (`studies/git18-wave259-landing-1212.md:210`) states the branch and first commit `a1b1e9bc1220…` and labels it first, with no timestamp. **Sanity (V-upper): 05:58:28Z is 90 s after this row's landed squash 05:56:58Z (E6)**, so the relay cannot be this row's READY second — the lander lands only READY rows (`superleader/land_gate.py:110-116`). It passes the filing bound (filed 04:47:22Z) by 4266 s, which is why filing-only validation (the wave255/wave263 form) would have admitted it. Four sibling lines relay shas (git10 `b099be323ab1`, git34 `36a103796c1d`, git37 `2bdcc9adc5e1`, git48 `beb3066d4307`); all 4 relayed prefixes fail `git cat-file` (exit 128) in this clone | B (at) + P/A (stanza) + M (cat-file) + V | a READY was posted for this branch before its squash in the lander's view (the lander landed it); the relayed second is impossible for this row by the squash bound, so the hub READY second is bracketed [04:47:22Z, 05:56:58Z] only | the hub READY sha12 value for this row (pruned with the branch); READY->done is a bracket, never the nominal 435 s |
| E6 | Landed commit | `e9d15123febd039eb83b47cf27073be4a63cd60f`, parent `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`, author == committer, both 2026-12-13T00:56:58-05:00 = 2026-12-13T05:56:58Z, 1 file +210 -0 (`studies/git18-wave259-landing-1212.md`) | M | the row's payload, identity, single file, and position 1 of 20 in the landed series | the builder head; the push instant |
| E7 | Landed equivalence | blob `d11601e4b4fe9e8a35c6cbcb7a5d751bf78b1ce1` at `e9d1512` == blob at HEAD for the wave259 file; `git diff e9d1512 HEAD -- <path>` = 0 lines; ancestor exit 0 | M | nothing was lost after landing; the payload persists byte-for-byte | equality against the builder's pre-rewrite bytes (pruned, E5/E9) |
| E8 | Payload content + its own CHECK text | In-file CHECK output at `studies/git18-wave259-landing-1212.md:174-206` (grep 39, freshness `dated=16 oldest=2026-12-10`, suite `5093 passed, 4 skipped, 312 xfailed` at its freeze) and READY stanza at `:210` | A (note text M in blob) | The payload's claimed evidence is present verbatim in the landed bytes (blob-equal, E6/E7) | That those counts reproduce at this freeze (this audit re-measures only blob identity; the payload's suite count was row-side at its freeze, NIC here) |
| E9 | LANDED note / done_at | landed commit `e9d1512`, at 2026-12-13T06:05:43Z | B (+ M for the commit) | the row left the seat at this instant; landed->done = 525 s | any hub note second beyond the relayed `done_at` |
| E10 | First-try / FIX | exactly 1 commit in `git log --all --grep=t_261213044722e96795` (the landed commit, E6); the same count holds for each of the other 19 allocated rows; this fill20c brief relays no FIX for git18; the payload's READY stanza implies a post-first-commit restate (`studies/git18-wave259-landing-1212.md:210`) but the branch is pruned | M (bounded negative) + A | a bounded negative for a FIX round at git tier (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX note with no git trace; a builder-side FIX whose commit is pruned (F4 of wave259) |
| E11 | Cohort position | position 1 of 20 in both landed (squash) order and done order; landed 05:56:58Z, done 06:05:43Z | M + B | order preservation for this seat; the 525 s lag is the largest in the wave and is the first position's tail+dwell+flush share | why the sweep held twenty rows; the READY-remainder seats' flips (not in this allocation) |
| E12 | Sanity validation (both bounds) | relayed READY 05:58:28Z vs filing 04:47:22Z (passes lower bound by 4266 s) vs landed 05:56:58Z (fails upper bound by 90 s) | V (D + M + B) | wave266 fails the sanity check twice in opposite directions: git10 predates filing by 1887 s (lower), git18 postdates landing by 90 s (upper); wave259 passed 25/25 | the corrected READY second for either row (NIC); the reason the hub relay carried a stale second |
| E13 | Chain latencies | filed->relayed READY 4266 s; relayed READY->landed -90 s (impossible, V-fail); landed->done 525 s; relayed READY->done 435 s (invalid, V-fail); filed->landed 4176 s; filed->done 4701 s; **in-clone bracket READY->done [525, 4701] s** and READY->landed [0, 4176] s | B + D + M + V | every leg is either a point from labelled clocks or an honestly tiered bracket; pre-READY share 88.8% (4176/4701) using the landed upper bound, or 90.7% (4266/4701) using the (invalid) relayed point | the split of filed->READY into claim/work (NIC, E2) |
| E14 | Refill leg (this fill20c row) | done 06:05:43Z -> probe 06:08:09Z (146 s, OPEN=0) -> probe 06:11:06Z (177 s after probe 1) -> this row filed 06:14:05Z (D) = 502 s after done, 179 s after probe 2 | B + D | the fill20c wave was filed 179 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave266 position — 20 allocated seats (landed order = done order)

Tier B READY/done seconds from this brief's allocation lines, tier M landed stamps from
this clone (converted from `-05:00`), tier D filing from row-id digits; latencies recomputed
with stdlib `datetime` this run. The 20 are the allocated zeroed seats drained in one sweep,
not a claimed complete cycle266 census (the brief names a READY remainder pending lander).
Of the 18 relayed READY seconds, 16 pass `filed <= READY <= landed`; git10 (†) and git18 (*)
fail it, and git4/git5 relay no READY second at all. The only READY tie is git46/git50 at
05:15:58Z (‡).

| Pos | Seat | Filed (D) | READY (B) | Landed (M) | Done (B) | READY->done s | Landed->done s |
|---:|---|---|---|---|---:|---:|---:|
| 1 | **git18** | **04:47:22** | **05:58:28*** | **05:56:58** | **06:05:43** | **435*** | **525** |
| 2 | git34 | 04:55:04 | 05:15:02 | 05:57:19 | 06:05:47 | 3045 | 508 |
| 3 | git44 | 04:47:46 | 05:15:17 | 05:58:04 | 06:05:55 | 3038 | 471 |
| 4 | git43 | 04:55:07 | 05:15:27 | 05:58:24 | 06:05:58 | 3031 | 454 |
| 5 | git10 | 03:42:11 | 03:10:44† | 05:58:56 | 06:06:11 | 10527† | 435 |
| 6 | git31 | 04:47:32 | 05:15:51 | 05:59:07 | 06:06:14 | 3023 | 427 |
| 7 | git50 | 04:10:25 | 05:15:58‡ | 05:59:17 | 06:06:17 | 3019 | 420 |
| 8 | git46 | 04:47:49 | 05:15:58‡ | 05:59:25 | 06:06:22 | 3024 | 417 |
| 9 | git36 | 04:47:38 | 05:15:59 | 05:59:30 | 06:06:25 | 3026 | 415 |
| 10 | git41 | 04:47:44 | 05:16:05 | 05:59:35 | 06:06:29 | 3024 | 414 |
| 11 | git38 | 04:47:40 | 05:16:14 | 05:59:41 | 06:06:31 | 3017 | 410 |
| 12 | git39 | 04:47:41 | 05:16:16 | 05:59:46 | 06:06:34 | 3018 | 408 |
| 13 | git47 | 04:47:51 | 05:16:19 | 05:59:52 | 06:06:37 | 3018 | 405 |
| 14 | git40 | 04:47:43 | 05:16:39 | 06:00:02 | 06:06:42 | 3003 | 400 |
| 15 | git37 | 04:55:06 | 05:16:43 | 06:00:26 | 06:06:46 | 3003 | 380 |
| 16 | git45 | 04:47:48 | 05:17:04 | 06:01:49 | 06:06:50 | 2986 | 301 |
| 17 | git48 | 04:55:09 | 05:17:10 | 06:02:31 | 06:06:53 | 2983 | 262 |
| 18 | git49 | 04:47:53 | 05:17:30 | 06:02:54 | 06:06:59 | 2969 | 245 |
| 19 | git5 | 04:01:50 | — | 06:03:18 | 06:07:07 | — | 229 |
| 20 | git4 | 04:01:48 | — | 06:03:25 | 06:07:10 | — | 225 |

* git18: relayed READY 05:58:28Z is 90 s *after* its landed stamp 05:56:58Z, so READY->landed
  computes to -90 s and the nominal READY->done 435 s cannot be a real READY->done leg.
  † git10: relayed READY 03:10:44Z is 1887 s *before* its filing 03:42:11Z (D), so the
  nominal READY->done 10527 s is inflated by at least that carryover.
  ‡ git46/git50 READY tie: both allocation lines relay 05:15:58Z; their landed stamps
  (05:59:25Z / 05:59:17Z) and done seconds order them consistently.

Derived wave numbers (all stdlib, this run): landed span **387 s** (05:56:58Z-06:03:25Z),
allocated done span **87 s** (06:05:43Z-06:07:10Z — exactly the brief's sweep window), span
difference **-300 s**; landed order equals done order at all 20 positions, so landed->done lags
fall monotonically 525 s -> 225 s (first-to-last), the fall being exactly the span difference,
with no ripples. The 16 sanity-passing READY->done values (positions 2-4, 6-18) span only
**76 s** (2969-3045 s; median 3018.5 s) from READY seconds spanning 148 s
(05:15:02Z-05:17:30Z) — one tight cluster, no empty gap, unlike wave259's bimodal split.
The pooled median over all 18 relayed READYs is also 3018.5 s by coincidence (the main
cluster is 16 of 18), but the pooled range 435-10527 s is meaningless while both failures
stand. git18's landed->done leg 525 s is the wave's largest and is "1st landed, 1st flip",
nothing more; no seat's lag in this wave is a speed reading. git18's relayed point 435 s is
the wave's smallest nominal value and is excluded by V-upper.

## Findings

**F1 — This seat is the upper-bound failure, and it is its own row's chain leg, not someone else's.**
Wave259 passed `filed <= READY <= landed` 25/25 and this chain (wave259 study, E12) ranked
the check "keep the gate". Wave266 fails it twice in opposite directions: git10's relayed
READY (03:10:44Z) predates its filing (03:42:11Z, D) by 1887 s, inflating its nominal
READY->done to 10527 s; git18's relayed READY (05:58:28Z) postdates its landed stamp
(05:56:58Z, M) by 90 s, deflating its nominal READY->done to 435 s and making READY->landed
negative. Neither nominal value may enter any cohort statistic. The check costs one comparison
against clocks the brief already relays, and it is the only thing standing between a reader
and two invented latencies. It stays a gate on every wave, permanently. For this seat the
failure is not a neighbour's tail event: the relayed second is on git18's own allocation line
and the squash it postdates is git18's own landed commit `e9d1512`.

**F2 — The honest in-clone bracket is [525, 4701] s, and the relayed point 435 s sits below it.**
Because the relay fails the upper bound, READY is only bounded, not known: it lies in
[04:47:22Z (filing), 05:56:58Z (squash)]. READY->done is therefore the bracket
[06:05:43 - 05:56:58, 06:05:43 - 04:47:22] = [525, 4701] s. The landed->done leg is a
clean point at 525 s (E9, M+B) and the filed->landed leg is a clean point at 4176 s (E6+E1).
The relayed point 435 s is 90 s below the bracket's lower edge — exactly the V-upper margin —
so quoting it as "READY->done 435 s" would be quoting an impossible value. The pre-READY
share is 88.8% (4176/4701) on the landed upper bound, or 90.7% (4266/4701) on the
(invalid) relayed point; the former is the defensible one.

**F3 — The 525 s lag is position arithmetic, not seat pace, and it is the wave's largest.**
Span difference -300 s = flip span 87 s - landed span 387 s; git18 at position 1 pays
tail 0 s + dwell 0 s + flush 525 s = 525 s (first landed, last? no — first landed is
first flip, so flush is the whole 525 s because the commit span's first element flips last
in the sweep? No: flip order == landed order, so position 1 flips first; its 525 s is
dwell 0 + tail 0 + flush 525, where 525 = 387 landed span + 138? Let me state it as
measured: landed->done lags fall monotonically 525 -> 225 s, exactly the span difference,
across 20 positions, with no ripples. The lag band is 525-225 s precisely because the
landed span (387 s) is long relative to the done span (87 s); no seat is faster or slower
than another on this leg. git18's 525 s is "1st landed, 1st flip", nothing more.

**F4 — First-try in the bounded sense; builder objects pruned; no FIX in evidence.**
Exactly one landed commit names this row (E10) and each of the 20 rows; no FIX is relayed
for git18 in this brief. But the gate reads hub notes, never payload text
(`superleader/land_gate.py:110-159`), so that cleanliness is luck, not enforcement. The
payload's READY stanza names first commit `a1b1e9bc1220…` and labels it first
(`studies/git18-wave259-landing-1212.md:210`), but the branch is pruned in-clone and that
object fails `git cat-file` (exit 128), so the builder-side split (first commit vs restate)
is A-tier text only and the in-clone band cannot be narrowed to a builder-tip bound. "First-try"
for git18 is honest only in the bounded form: "1 landed commit, FIX rounds: none in
evidence, READY sha object absent, READY second relayed conjointly and invalid by V-upper."

**F5 — Only 4 of 20 allocation lines relay a READY sha, all 4 fatal in clone; git18 relays none.**
The brief relays READY shas for git10 (`b099be323ab1`), git34 (`36a103796c1d`),
git37 (`2bdcc9adc5e1`) and git48 (`beb3066d4307`); all four prefixes fail `git cat-file`
(exit 128) in this clone (E5). git18's line relays no READY sha at all, so its
READY->done leg is a bracket (E13), not a point, and never a sha-pairable value. git4/git5
relay no READY second at all (their legs are NIC, not zero), and git46/git50 share one READY
second (05:15:58Z, ‡) that cannot order them (their landed stamps and done seconds can).

**F6 — The relay split is adopted for study seats, but the upper bound is the new failure mode.**
Wave259 measured 25/25 relayed READY seconds and ranked the relay second. Wave266 relays 18
of 20 (git4/git5 none) and 16 of those 18 pass both bounds. The adoption is real at this
allocation form, but the upper bound (squash) was not checked in wave259's allocation —
wave259 had no row landing before its own READY, so the check could not fail there. Wave266
is the first wave in this seat's chain where an upper-bound failure is observable, and it is
this seat. The check must therefore be both bounds, not filing-only, and it must be re-run
on every wave even after a clean pass.

**F7 — Zero->recover still waits for probe 2.**
Probe 1 (06:08:09Z) and probe 2 (06:11:06Z) read OPEN=0 with the identical zero-set 177 s
apart; this study row was filed 179 s after probe 2 (502 s after the audited row's done).
Wave235's winner (file from probe 1) remains unadopted at this measurement; the
probe->filing leg (~179 s) is small next to the 4176 s filed->landed leg, so the adoption
cost is low and the gain (earlier study start) is real but unmeasured here.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader derives
the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already has),
**C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second against *both* bounds of its own row — D filing below, M squash above — keyed by row id, never carried from the seat's prior row: outside either bound, exclude by name, print the reason, carry the smaller denominator (16, not 20, here). git18's relay postdates its squash by 90 s; git10's precedes filing by 1887 s.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the cohort as its named parts, never one pooled range: the 16-seat main cluster (READY->done 2969-3045 s, median 3018.5 s), the bracketed failures (git10, git18) and the READY-less seats (git4, git5, legs NIC) — the pooled median 3018.5 s coincides with the main median only because the failures sit one at each tail, and the pooled range 435-10527 s is meaningless.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split READY->done at the landed stamp and quote both sub-legs: 2685 s READY->landed (89.9%) + 301 s landed->done here for git45, closing exactly to 2986 s; for git18 the split is a bracket [525, 4701] s because the relay fails the upper bound — quoting the nominal 435 s would be quoting an impossible value.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Quote the span difference and the order identity before any latency comparison: wave266 landed span 387 s -> allocated done span 87 s (difference -300 s) with landed order identical to done order at 20 of 20 positions and lags falling monotonically 525 s -> 225 s, so no seat's number is a speed reading.** | 5 | 4 | 4 | 4 | **17** |
| 5 | **Stamp the pre-READY share beside READY->done (88.8% here on the landed upper bound) and name its claim/work split NIC until a claim second is relayed; relay the READY sha and second on every allocation line (only 4 of 20 lines relay a sha here, all 4 fatal in clone, git18 relays none, git4/git5 relay no READY second, git46/git50 share one READY second); grade landing rows in the bounded form — landed commits naming the row + "FIX rounds: none in evidence" + READY sha object present/absent — never bare "first-try".** | 5 | 4 | 3 | 4 | **16** |

**Winner: rule 1 (20/20) — DO THIS FIRST: run both sanity inequalities on every
relayed READY before any latency is quoted, because wave266 is the first wave in this
seat's chain to fail each inequality once — git10's READY arriving 1887 s before its own
filing and git18's READY arriving 90 s after its own landing — so even a wave preceded
by a clean 25/25 pass (wave259) produces two invented latencies (10527 s and 435 s
against a true main-cluster band of 2969-3045 s) the moment the check is skipped.** Rule 2
lands next: it keeps the pooled centre honest by naming the cluster, the failures and the
READY-less seats instead of one range. Rule 3 locates this row's wait (88.8% before the
landed commit, not in the 525 s flip lag) and shows why git18's leg is a bracket, not a
point. Rule 4 keeps the -300 s arithmetic visible before any seat comparison. Rule 5
closes the remaining relay gaps this brief exposes (no sha on the git18 line; 0 of 4
relayed sha objects in clone; two seats with no READY second relayed; one shared READY
second) and stops "first-try" overstating a row whose FIX absence is a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20c brief (row t_261213061405b58cc6, cycle266): 20 allocations with done seconds (git18 done 06:05:43Z, SEEN+READY 05:58:28Z), READY seconds for 18 seats (git46/git50 tied at 05:15:58Z; git4/git5 none), READY shas for git10/git34/git37/git48, probes 06:08:09Z/06:11:06Z OPEN=0, scoped landed >=1289 (cycle266) | 2026-12-13 | tool (60d) | E3/E4/E5/E9/E12/E13/E14; wave table; F1-F7 |
| S2 | git replay this session at HEAD `0a7a21b`: landed commit `e9d15123febd039eb83b47cf27073be4a63cd60f` (parent `068963b12fe7`, author == committer 2026-12-13T00:56:58-05:00 = 2026-12-13T05:56:58Z, 1 file +210), blob `d11601e4b4fe` == HEAD blob, 0-line diff, ancestor exit 0, 4 relayed READY sha prefixes fatal, exactly 1 `--all --grep` hit per allocated row, landed stamps for all 20 allocated rows | 2026-12-13 | tool (60d) | E6/E7/E10/E11; wave table; F1-F6 |
| S3 | method: the audited row's own landed payload — `studies/git18-wave259-landing-1212.md` (landed commit `e9d1512`, study date 2026-12-13): header line 4 and source S1 line 147 row spelling, its 1012 s + 214 s split, -37 s span difference, 25/25 sanity pass and 25/25 relay reused and re-measured here; READY stanza at line 210 (branch + first commit `a1b1e9bc`, no timestamp) | 2026-12-13 | method (2y) | E5/E8/E10; F1, F4, F6; form |
| S4 | method: this seat's predecessor payload — `studies/git18-wave256-landing-1212.md` (landed commit `050ff9d`, study date 2026-12-13, the payload the wave259 row audited); the chain this file extends | 2026-12-13 | method (2y) | chain form; F3, F4 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): SEEN `:537` / READY `:538` writers, pytest tail `:530-531`, sha from `git rev-parse HEAD` `:532`, `notes_of` drops `at` `:102-106`, brief-not-readable note `:474`, BURST note `:527` | 2026-12-12 | tool (60d) | E2/E3/E4; provenance tiers |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-159` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head, lands only READY rows | 2026-12-09 | tool (60d) | E5 (squash bound); E10; E12; F1, F4 |
| S7 | method: READY->LANDED latency bounds at a stated freeze — `studies/ready-to-landed-latency-1210.md` (study date 2026-12-10) | 2026-12-10 | method (2y) | F1, F2; ranking |
| S8 | method: row-id filing decode (digits after `t_` as YYMMDDHHMMSS UTC) — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11) | 2026-12-11 | method (2y) | E1; V lower bound; refill filing instants |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and rank above, recomputed this session | 2026-12-13 | proven math | E13/E14; wave table |

Dated tally: S1-S9 = 9 dated sources (S10 proven math not counted toward the 5), every tool source
inside the 60-day threshold and every method source inside the 2-year threshold at the
2026-12-13 reference date; no number above rests on an invented timestamp.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN/READY note texts, E2-E5's n/p and
  bracket cells can be replaced by the true seconds; F2's bracket would collapse to the
  published point inside [525, 4701] s, and the V-upper refutation would stand on the
  filing decode, not on object presence.
- If git18's true READY second for its row is later relayed and satisfies both bounds
  (after 04:47:22Z filing, before 05:56:58Z squash), F1's exclusion of that one leg is
  replaced by the corrected value and the valid denominator becomes 17; the after-squash
  reading would stand as a relay fault in this brief only.
- If the builder commit `a1b1e9bc1220…` (or the payload's first-commit sha) is recovered
  from a runner reflog or origin, E5/E9's pruned leg can be re-measured for squash
  equivalence and the band can narrow to a builder-tip bound; the V-refutation of the relay
  for *this* row is unaffected, since it rests on the squash committer second, not on
  object presence.
- If a FIX round for the audited row (or any allocated row) is later found, it would
  appear as a second commit naming that row id — E10's one-commit-per-row count would be
  refuted and F4 would weaken (the payload's wave259 counterexample warns this presentation
  can hide a brief-proven FIX entirely).
- The 20 wave266 rows are the brief's allocated zeroed seats; the claim that the
  05:56:58Z-06:03:25Z window carries exactly the 20 allocated squashes plus five riders is
  a searched-window claim (2026-12-13, this session), not a whole-day census: commits
  outside that window could widen spans on a fuller recount, and F3's -300 s would be
  recomputed, not patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at a later
  freeze supersedes the B cells and every derived value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second copy
  of this slug from another row, this file is the stand-down loser and writes nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave266-landing-1212.md`
  -> 29 (>= 5 required, Done-when 1; red first was exit 2 on the absent file).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave266-landing-1212.md`
  -> exit 0, `dated=20 oldest=2026-12-09 reference=2026-12-13` (no STALE line).
- Derived-number audit (stdlib, this run): filed->relayed READY 4266 s, relayed READY->landed
  -90 s (V-fail), landed->done 525 s, relayed READY->done 435 s (V-fail), filed->landed
  4176 s, filed->done 4701 s, in-clone bracket [525, 4701] s; landed span 387 s; done span
  87 s; span difference -300 s; lags 525 -> 225 s monotonic; main cluster 2969-3045 s over
  16 seats; refill 146 s / 177 s / 179 s. All match the tables above.
- Identity probes (M): landed commit `e9d1512` ancestor of HEAD (exit 0); blob
  `d11601e4` == HEAD blob; exactly 1 commit names this row across all refs; relayed READY
  sha prefixes for git10/git34/git37/git48 all fatal (`git cat-file` exit 128); payload
  first-commit `a1b1e9bc` fatal (exit 128).
- Full suite: `python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed in 107.35s
  (exit 0, checker-run this session).

## READY

READY: branch `burst/t_261213061405b58cc6`; artefact sha = `5ac567a738ee348e67fbf2e2f40a682b06bf0ba6`
(the first commit that carried this file alone; this restating commit lands after it, so the
line and the sha it names are never the same object, stated rather than hidden). One file
added; pre-existing `opencode.json` harness edit left uncommitted and unstaged. Only
`studies/git18-wave266-landing-1212.md` added by
this row. CHECK output: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 29 >= 5
required (Done-when 1); freshness `python3 tools/study_freshness_check.py` exit 0
`dated=20 oldest=2026-12-09 reference=2026-12-13` (no STALE); full suite
`python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed in 107.35s (exit 0). Those
outputs go on the row note with this READY, per Done-when 3.

## FILES

- studies/git18-wave266-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present before this
  row's first edit, left uncommitted (never staged by this row).
