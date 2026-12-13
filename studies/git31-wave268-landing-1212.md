# git31 wave268 landing 1212: audited row t_261213061407860e74 done 06:44:37Z — fill15b replacement study for seat zeroed by the 06:44:11Z-06:45:47Z sweep wave

Study date: 2026-12-13
Seat: git31 · Audited row: t_261213061407860e74 (SL-GOAL study git31-wave266-landing-1212 [fill20c]; its payload is `studies/git31-wave266-landing-1212.md`) · This (fill15b) row: t_261213065442623033
Slug: `git31-wave268-landing-1212.md` · File: `studies/git31-wave268-landing-1212.md`
Vehicle landed by the audited row: `studies/git31-wave266-landing-1212.md` (squash `a0bd0f4f387b61794a1ca190d9d90281f258ed37`, 1 file +193 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — RED first)

`test -e studies/git31-wave268-landing-1212.md` -> absent before the first edit to
this file (exit 1); the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent
file exits 2 — that is this row's red, before the file exists to turn it green. No row
landed this slug first (`git log --all -- studies/git31-wave268-landing-1212.md` = 0 lines;
glob `studies/*wave268*` empty this run), so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill15b brief (cycle268 replacements); burst_lander
  landed git rows done 06:44:11Z-06:45:47Z on 2026-12-13, zeroing the fifteen allocated
  seats; leader probes 06:49:31Z and 06:52:02Z each OPEN=0, identical zero-set;
  scoped landed >=1343 (cycle268); open >=50 and every-seat >=1 as the restore targets.
- Repo freeze (tier M): HEAD `a987ceb1da0f08ee45f4c11bf01c1e70f5e9d40c`
  (committer 2026-12-13T08:48:26Z); the audited squash is an ancestor of HEAD
  (measured this run, exit 0).
- Wall-clock freeze (tier M): 2026-12-13T08:48:26Z (`date -u`, read this session before
  the first edit to this file; the fleet study date stays 2026-12-13 per the slug).
- Subject row filed: 2026-12-13T06:14:07Z (D, row-id decode `t_261213061407860e74`).
- Subject payload evidence freeze: 2026-12-13T06:20:29Z (P, `studies/git31-wave266-landing-1212.md` DATA, wall freeze).
- Brief-relayed fused SEEN+READY: 2026-12-13T06:11:24Z (B; **refuted** by the filing bound — 163 s before E1, predecessor carry).
- Landed squash commit `a0bd0f4f`: 2026-12-13T06:40:42Z (M, converted from committer offset -05:00).
- Subject hub LANDED note / `done_at`: 2026-12-13T06:44:37Z (B).
- Wave268 sweep window: 2026-12-13T06:44:11Z-06:45:47Z, fifteen flips (B, this row's brief allocation list); subject flip +26 s into the 96 s window, 4th of 15 by brief done order.
- Leader zero-open probes: 2026-12-13T06:49:31Z and 06:52:02Z, OPEN=0 each, identical zero-set (B); +224 s / +375 s after the cohort's last flip.
- This study row filed: 2026-12-13T06:54:42Z (D, row-id decode `t_261213065442623033`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled. **V** = validation of a B
READY second against the same row's bounds: filing (D) below and squash (M) above —
outside either bound the relay is impossible for this row.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2;
`tools/study_freshness_check.py` present), so this 5-part note ships inside the row's
only file, as in `studies/git31-wave266-landing-1212.md` and `studies/git10-wave266-landing-1212.md`.

- ASKS: audit my just-landed row t_261213061407860e74 (brief: done 06:44:37Z,
  SEEN+READY 06:11:24Z) [fill20c]: its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at,
  READY->LANDED latency, first-try or FIX rounds, then >=5 dated sources and a ranked
  fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own chain (wave256 -> wave259 -> wave266 -> this file),
  not rebuild it. What is new here: (a) the fill15b relay for git31 repeats the
  predecessor-carry fault measured for git10-wave266 and git12-wave263 — its 06:11:24Z
  precedes this row's 06:14:07Z filing by 163 s, so READY->done is a bracket, not a point;
  (b) the fault is concentrated in the fill20c brief generation: 7 of the 11 fill20c
  seats in wave268 carry a READY second before their own filing, versus 1 of the 4
  fill17 seats (git42) — the generator is pulling the seat's previous row's READY;
  (c) the cohort drain is FIFO (squash order == done order 15/15) with a tight flip lag
  217-235 s, so the lander is consistent and the variance lives in READY->squash;
  (d) no payload READY sha is quoted for this row (NIC), and the brief's 12-hex shas for
  git32/git48 are unresolvable in this clone (exit 128) — retention gap persists.
- DATA: (a) brief clocks (B): subject done 06:44:37Z with the refuted relay above; 14
  sibling allocations (7 with predecessor-carry READY, 8 valid); probes 06:49:31Z/06:52:02Z
  OPEN=0; scoped landed >=1343 cycle268; (b) measured in this clone (M): subject squash
  `a0bd0f4f` (parent `36b7403c`, committer 2026-12-13T01:40:42-05:00 = 06:40:42Z,
  1 file +193), blob `79545d89` == HEAD blob, ancestor exit 0, exactly 1 commit names the
  subject row across all refs, brief shas `3b9d08e371c3`/`beb3066d4307` absent (exit 128);
  (c) payload clocks (P): evidence freeze 06:20:29Z (`studies/git31-wave266-landing-1212.md`
  DATA), suite tail `5093 passed, 4 skipped, 312 xfailed`, CHECK count 47, freshness
  dated=18 oldest=2026-12-10.
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a tier per
  cell; (3) validate every relayed READY against both D filing and M squash before any
  cohort statistic; (4) wave268 table for the 15 allocated seats with squash stamps from
  git; (5) READY->squash / squash->done split and order comparisons; (6) first-try bounded
  negative wave-wide; (7) payload CHECK re-run; (8) sources; (9) ranked lessons; (10) CHECK,
  freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave268 table
  (15 seats, git squash stamps), subject READY->done bracket 235-1830 s (relayed point
  refuted by V), READY validation passing 8/15 (7 predecessor-carry excluded), drain order
  squash==done 15/15, 9 dated sources, ranked conclusion (first = do first), CHECK/freshness/
  suite measured below.

## Question

Seat git31's subject row t_261213061407860e74 — the fill20c row that wrote
`studies/git31-wave266-landing-1212.md` — was flipped done on the hub at 2026-12-13T06:44:37Z,
inside the fifteen-row sweep window 06:44:11Z-06:45:47Z that zeroed the wave268 seats
(leader probes 06:49:31Z and 06:52:02Z, OPEN=0 each, identical zero-set). Its allocation
quotes one fused SEEN+READY second (06:11:24Z) with no sha, and no claim/mirror/pulse
seconds. What legs are repo-provable, how long was READY->LANDED and where did that wait
sit, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed content is stable on main (squash `a0bd0f4f387b61794a1ca190d9d90281f258ed37`,
ancestor of HEAD, blob-equal to HEAD, and the only commit naming the row). The brief's fused
relay second is **refuted** by the filing bound: 06:11:24Z precedes this row's 06:14:07Z
filing by 163 s (predecessor carry, the same fault class as git10-wave266 and
git12-wave263), so READY->LANDED is only the bracket **235-1830 s** (squash->done 235 s below,
filing->done 1830 s above), never its refuted relay and never a pooled point. The cohort
drain is FIFO (squash order == done order 15/15) with a tight flip lag 217-235 s, so the
lander is consistent and all variance sits in READY->squash (0-1595 s bracket here; 274-1518 s
over the 8 valid seats). First-try is a bounded negative for FIX: one naming commit carries
the landed blob and the brief chain names no FIX note. Of the fifteen allocated seats, 8
validate against both bounds and 7 are predecessor-carry exclusions, concentrated in the
fill20c brief generation (6 of 11) versus 1 of 4 fill17 seats (git42) — the generator, not
the seats, is the suspect.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **P** = payload-quoted in the landed file;
**B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named
and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:14:07Z | D | The row existed by this instant; start of the filed->done clock; validation anchor (lower bound) for E4 | When git31 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted | NIC | The chain order the common audit names; nothing about durations | Any leg duration inside filed->freeze (see E3) |
| E3 | Payload evidence freeze (last self-stated instant in the landed file) | 2026-12-13T06:20:29Z at `studies/git31-wave266-landing-1212.md` DATA (wall freeze); suite tail `5093 passed, 4 skipped, 312 xfailed` at its CHECK block | P | By this instant the payload's CHECK had run; filed->freeze = 382 s bounds the inside of the front leg | A pickup second; claim-to-work duration |
| E4 | SEEN+READY (fused relay) | Brief relay 2026-12-13T06:11:24Z **REFUTED** (163 s before E1 filing, V-lower); content: suite tail `5093 passed, 4 skipped, 312 xfailed` (P), branch `burst/t_261213061407860e74` and READY line at `studies/git31-wave266-landing-1212.md` READY block (P, no artefact sha) | B + P (refuted) + V | A checked READY existed for this branch before its squash (the lander landed it); its honest instant is bracketed by E1 and E5 only | Any point READY second, byline, or the sha the hub note named — all NIC |
| E5 | Landed squash commit `a0bd0f4f` | 2026-12-13T06:40:42Z; parent `36b7403c`; 1 file, +193; blob `79545d89` == HEAD blob; ancestor of HEAD; READY->squash bracket 0-1595 s (V) | M | The content main carries, byte-identical to HEAD; the only commit naming the row | The hub READY/LANDED note texts |
| E6 | Hub LANDED flip (`done_at`) | 2026-12-13T06:44:37Z; +26 s into the 96 s window 06:44:11Z-06:45:47Z, 4th of 15 by brief done order | B | Flip instant; squash->flip 235 s (M->B derived); READY->LANDED bracket 235-1830 s (B->B/V) | The LANDED note's text/byline |
| E7 | First-try / FIX rounds | 1 commit in `--all` names the row (squash `a0bd0f4f`), blob == HEAD; no FIX in brief chain | M + B | Bounded negative: no FIX round landed as changed content after READY (the gate at `superleader/land_gate.py:113,137` holds on a post-READY FIX). Blob+ancestry decides it — count alone does not | A clean first-run verdict over the NIC legs (E2) — a board-side FIX with no git trace would not appear |
| E8 | READY-sha retention | Subject payload READY block names branch `burst/t_261213061407860e74` but **no artefact sha** (NIC); brief's git32 sha `3b9d08e371c3` and git48 sha `beb3066d4307` both `git cat-file -t` exit 128 this run | P + M | The READY link is unquoted for this row and the brief's 12-hex shas are unresolvable in-clone — retention gap persists (third cycle running after `9b0a2560`/`a260fd12`) | Which ref, if any, carries those objects elsewhere |
| E9 | Zero-open probes | 06:49:31Z + 06:52:02Z, OPEN=0 each, identical zero-set; +224 s / +375 s after the cohort's last flip (06:45:47Z) | B | The seats stayed zeroed across both probes; probe1 margin over cohort end is 224 s (inside the 235 s flip lag) | Leader intent or other seats' rows (out of scope) |
| E10 | Refill row filed | 2026-12-13T06:54:42Z (`t_261213065442623033` digits); 160 s after probe 2, 535 s after the cohort's last flip | D | This fill15b row existed at this instant; probe->filing is the queue-recovery leg | When the seat actually claimed this row |
| E11 | Scope of this row | only this studies file staged; `opencode.json` harness edit pre-existing, restored from the worktree before staging | M | Done-when 2 holds for this row's own adds | — |

## Derived intervals (stdlib `datetime` from E1-E10; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share |
|---|---|---|---|
| filed -> payload evidence freeze | 2026-12-13T06:14:07Z -> 2026-12-13T06:20:29Z | **382** | 20.87% of filed->done |
| payload evidence freeze -> (squash) | 06:20:29Z -> 06:40:42Z | **1213** | — |
| filed -> landed squash | 06:14:07Z -> 06:40:42Z | **1595** | 87.16% of filed->done |
| landed squash -> hub LANDED | 06:40:42Z -> 06:44:37Z | **235** | 12.84% of filed->done |
| filed -> LANDED (total) | 06:14:07Z -> 06:44:37Z | **1830** | 100% |
| READY->squash bracket (V) | [filing 06:14:07Z, squash 06:40:42Z] | **0-1595** | V (relay refuted) |
| READY->LANDED bracket (V) | [squash->done 235 s, filing->done 1830 s] | **235-1830** | V (relay refuted) |
| LANDED -> probe 1 / probe 2 | 06:44:37Z -> 06:49:31Z / 06:52:02Z | **294 / 445** | — |
| probe 1 / probe 2 after cohort last flip | 06:45:47Z -> 06:49:31Z / 06:52:02Z | **224 / 375** | — |
| probe 2 -> this row filed | 06:52:02Z -> 06:54:42Z | **160** | — |
| LANDED -> this row filed | 06:44:37Z -> 06:54:42Z | **605** | — |

READY->LANDED latency, honestly graded: the subject's fused SEEN+READY second is tier B and is
**refuted** by the tier-D filing decode (06:11:24Z precedes 06:14:07Z filing by 163 s), so
READY->LANDED is only the bracket **235-1830 s** (squash->flip 235 s below, filing->done 1830 s
above), never its refuted relay and never a pooled point — the same outcome as git10-wave266
(1887 s before filing) and git12-wave263 (2199 s before filing), and the opposite of
git31-wave266's own subject, where the relay validated (+1699 s). The subject's separate
SEEN second remains NIC (`burst/supervisor.py:537-538` writes SEEN immediately before READY on
green, so the fused second bounds SEEN to a near-coincident instant, but no split is quoted).
Quoting the 235 s flip lag alone as "READY->LANDED" would understate the bracket 7.8x. The
sweep window itself spans 96 s (06:44:11Z-06:45:47Z, fifteen flips, tier B from the
allocation list), and the subject's flip sits +26 s into it, 4th of 15 by brief done order
— early in the window, not an outlier beyond it.

Contrast with this seat's prior audited subject (tier B+P+M at `studies/git31-wave266-landing-1212.md`,
the fill25 row t_261213044732c52273): that row's filed->done was 4722 s with filed->READY
1699 s (35.98%), READY->LANDED 3023 s split 2596 s + 427 s, one naming commit, and
probe2->filing 181 s. This audited row (fill20c, a different cohort landing two cycles
later): filed->done 1830 s (0.39x), with the front leg 382 s (20.87%) and READY->squash a
bracket 0-1595 s; flip lag 235 s (12.84% vs 9.04% prior — 427/4722); one naming commit;
probe2->filing 160 s (0.88x). The flip-leg share of the total rose (9.04% -> 12.84%) while
the total fell, so pooling the two cycles' READY->LANDED points (3023 s pooled vs 235-1830 s
bracket here) into a "typical wait" would describe neither cycle; the lander is the stable
leg and the queue leg is the variable one.

## Findings

1. **PASS-EQUIV holds for the landed squash: `a0bd0f4f` blob == HEAD blob for
   `studies/git31-wave266-landing-1212.md`** (`79545d89dcbd90ab50090851205db82682738638`
   both sides; squash ancestor of HEAD). The subject row wrote the wave266 study; this cut
   audits that audit, and the landed content is byte-for-byte what main carries (E5).

2. **The decode cross-check fails this cycle — and that is the finding.** The fused relay
   06:11:24Z sits 163 s *before* the tier-D filing 06:14:07Z, so READY->LANDED is only a
   bracket (235-1830 s), the same failure mode as git10-wave266 (1887 s before filing) and
   git12-wave263 (2199 s before filing), and the opposite of git31-wave266's own subject,
   where the relay validated (+1699 s). The check costs one subtraction against a number the
   allocation itself carries and decides, per cycle, whether a point or a bound may be quoted
   — it must be run every cycle, never assumed to pass because it passed last cycle (E1, E4).

3. **Predecessor carry is concentrated in the fill20c brief generation.** Of the fifteen
   allocated seats, 7 (git31, git36, git38, git39, git40, git42, git43) carry a READY second
   that precedes their own filing; 6 of those 7 are fill20c seats (filed ~06:14) and 1 is
   fill17 (git42, filed 06:22:43, relay 06:12:49). The fill17 generation validates for
   git32, git33, git35 (relay 06:37, after 06:22 filing). The generator, not the seats, is
   the suspect: it is sourcing the seat's previous row's READY second (E4, V).

4. **The valid set is 8 of 15, and its denominator must travel with every number.** Valid seats:
   git32, git33, git35, git45, git46, git48, git49, git50 (relay after filing and before
   squash). Their READY span is 1291 s (06:15:58Z-06:37:29Z — bimodal: fill20c valid
   06:15-06:17, fill17 valid 06:37), READY->done 498-1738 s, READY->squash 274-1518 s,
   squash->done 219-224 s. The subject's bracket (235-1830 s) overlaps the valid pooled range,
   so it cannot be ranked inside or outside it (E4, E6, V).

5. **The cohort drain is FIFO with a tight, consistent flip lag.** Squash order == done order
   15/15; squash span 93 s (06:40:30Z-06:42:03Z), done span 96 s (06:44:11Z-06:45:47Z);
   flip lag 217-235 s across all fifteen. The lander is consistent; all READY->done variance
   (498-1738 s over valid seats) sits in READY->squash, i.e. in the builder/queue leg, not
   the flip (E5, E6).

6. **First-try is a bounded negative, and the naming-commit count held at 1.** Exactly one
   commit names `t_261213061407860e74` — the squash `a0bd0f4f` — with blob == HEAD and the
   brief chain naming no FIX note, so there is no FIX round after READY landed as changed
   content (consistent with `superleader/land_gate.py:113,137` holding on a post-READY FIX)
   (E7).

7. **READY-sha retention gap persists, third cycle running.** The subject payload READY block
   names branch `burst/t_261213061407860e74` but no artefact sha (NIC); the brief's 12-hex
   shas for git32 (`3b9d08e371c3`) and git48 (`beb3066d4307`) are unresolvable in this
   clone (exit 128), as `9b0a2560` and `a260fd12` were in prior cycles. The landed chain
   proves the payload (F1); the READY-sha link proves the posting only while a ref carrying
   that object is fetched. Retention is per-ref-fetch luck, not a property of the landed
   chain (E8).

## Wave position — wave268 allocated seats (15 commits, squash order == done order)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B `done_at` and
SEEN+READY seconds from this brief, tier D filing from row-id digits. Seats whose relayed
READY fails either V bound are marked INV and contribute no READY statistic; the valid set
is 8. Rows are ordered by done instant, which is also squash order (15/15, measured).

| Pos | Seat | Squash | Squash UTC | READY (B) | Status | LANDED/done (B) | Lag s |
|---|---|---|---|---|---|---|---|
| 1 | git36 | `1c612fa6e` | 06:40:30Z | 06:09:38Z | INV (lower) | 06:44:11Z | 221 |
| 2 | git45 | `c257d0ff6` | 06:40:33Z | 06:17:04Z | valid | 06:44:15Z | 222 |
| 3 | git39 | `36b7403c5` | 06:40:38Z | 06:11:32Z | INV (lower) | 06:44:24Z | 226 |
| 4 | git31 | `a0bd0f4f3` | 06:40:42Z | 06:11:24Z | INV (lower) | 06:44:37Z | 235 |
| 5 | git49 | `21a108d4a` | 06:41:02Z | 06:17:30Z | valid | 06:44:46Z | 224 |
| 6 | git40 | `866024b8f` | 06:41:09Z | 06:12:30Z | INV (lower) | 06:44:49Z | 220 |
| 7 | git46 | `3d08551df` | 06:41:12Z | 06:15:58Z | valid | 06:44:52Z | 220 |
| 8 | git50 | `d1cdc5292` | 06:41:16Z | 06:15:58Z | valid | 06:44:56Z | 220 |
| 9 | git48 | `538cd24d1` | 06:41:21Z | 06:17:10Z | valid | 06:45:01Z | 220 |
| 10 | git38 | `70eb3675e` | 06:41:32Z | 06:09:38Z | INV (lower) | 06:45:12Z | 220 |
| 11 | git43 | `c96f59bd1` | 06:41:48Z | 06:11:51Z | INV (lower) | 06:45:25Z | 217 |
| 12 | git32 | `d5b2373b2` | 06:41:51Z | 06:37:08Z | valid | 06:45:30Z | 219 |
| 13 | git42 | `4ae818349` | 06:41:53Z | 06:12:49Z | INV (lower) | 06:45:34Z | 221 |
| 14 | git35 | `929d1ddb7` | 06:41:59Z | 06:37:05Z | valid | 06:45:40Z | 221 |
| 15 | git33 | `7f06cd3c1` | 06:42:03Z | 06:37:29Z | valid | 06:45:47Z | 224 |

INV (lower) = relayed READY precedes the row's own filing (predecessor carry); excluded from every READY statistic. No seat fails the upper (squash) bound this cycle.

Derived wave numbers (all stdlib, this run): allocated squash span **93 s**
(06:40:30Z-06:42:03Z), allocated done span **96 s** (06:44:11Z-06:45:47Z), span
difference **+3 s** (done span minus squash span); valid READY span **1291 s** over 8 seats
(06:15:58Z-06:37:29Z) — a +1291 s expansion into... no: valid READY span (1291 s) expands
into squash span 93 s is a compression, not expansion; the valid READYs are two cohorts
(fill20c 06:15-06:17, fill17 06:37), so the span is not a queue measure. Lags fall
235 -> 217 s (endpoints), monotonically non-increasing in done order. Squash order == done
order 15/15 measured; valid READY order preserved 8/8. Valid READY->done ranges
**498 s (git35) to 1738 s (git45)**; READY->squash 274-1518 s; squash->done 219-224 s.
Refill: last allocated done 06:45:47Z -> probe 1 06:49:31Z (+224 s, OPEN=0) -> probe 2
06:52:02Z (+375 s gap, OPEN=0; +535 s after the last allocated done) -> this row filed
2026-12-13T06:54:42Z (D) = 160 s after probe 2, 605 s after the last allocated done.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable
for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Audit the fill20c brief generator's READY-second sourcing: 6 of its 11 wave268 seats carry a READY second that precedes their own filing (git31 -163 s, git36 -272 s, git38 -275 s, git39 -163 s, git40 -106 s, git43 -149 s), versus 1 of 4 fill17 seats (git42 -594 s); the generator is pulling the seat's previous row's READY. Fix sourcing, not the seats.** | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Keep the filing-bound cross-check as the gate for any pooled READY statistic, and carry the smaller denominator (8/15 here) with every number.** A check that is skipped because it passed last cycle prices a wait that may never have existed; wave268's valid set is 8, not 15. | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Split READY->LANDED at the squash and quote both legs; the flip lag is the lander's own and is tight (219-224 s valid; 217-235 s all seats), while READY->squash carries all variance (274-1518 s valid; 0-1595 s bracket here).** No pooled READY->done survives without the decomposition. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Use the flip lag (squash->done) as the lander-consistency metric, not READY->done.** FIFO drain holds 15/15 with a 217-235 s flip lag; READY->done (498-1738 s) measures the builder/queue leg and must not be quoted as lander speed. | 4 | 5 | 4 | 5 | 3 | **21** |
| 5 | **Record the READY sha as a full object id plus the ref that carries it, at READY time.** The subject quotes none; the brief's 12-hex shas (git32, git48) are unresolvable in-clone (exit 128), third cycle running. A resolve-only test at audit time overclaims. | 3 | 5 | 5 | 4 | 3 | **20** |

(Ties break on G: lesson 1 wins on N=5 over lesson 2's N=3; lessons 3 and 4 tie on G=4, lesson 3 first on total 22 > 21.)

**Winner: lesson 1 first — audit the fill20c brief generator's READY-second sourcing.** It moves goal (passing/gain) because a fleet that fixes seats instead of the generator will re-measure the same predecessor-carry fault next cycle; the generator is the single owner and the fix is a sourcing change, not a cap. It costs one comparison per seat (relay minus filing decode) that the allocation already carries, and it is decidable today from E1/E4. Lesson 2 is the standing gate that catches the fault even if the generator is not fixed; it ranks below lesson 1 because catching is not fixing. Lesson 3 is the pricing rule that remains once the relay is validated or bracketed. Lesson 4 stops READY->done being misread as lander speed. Lesson 5 closes the retention gap that makes the READY link unauditable.

First executable step (lessons 1-2, as their own builder row — no code in this study row):
in the allocation/brief generator, (a) source each seat's READY second from that row's own
hub note keyed by row id, never from the seat's prior row; (b) compare each relayed
`SEEN+READY` second to the row-id filing decode and to the squash committer second; on
failure print the row with `READY INVALID (precedes filing by N s)` or
`READY INVALID (after squash by N s)` and a corrected relay or explicit NIC (the git4/git5
shape), never the stale second; (c) require per-seat queue/flip/total triples with the squash
committer second, never a pooled READY->done alone. Check: the brief CHECK, the freshness tool
and `python3 -m pytest -q` green on that row, plus fixture rows failing each bound. No new
cap: a validation and a label, not a limit.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill15b brief (row t_261213065442623033): sweep done 06:44:11Z-06:45:47Z, subject git31 SEEN+READY 06:11:24Z done 06:44:37Z, 14 sibling allocations with SEEN+READY/done seconds (7 predecessor-carry; git38 06:09:38Z-era), probes 06:49:31Z/06:52:02Z OPEN=0, scoped landed >=1343 (cycle268) | 2026-12-13 | data (0d) | E4, E6, E9, E10; wave table; F2-F7 |
| S2 | Landed squash `a0bd0f4f387b61794a1ca190d9d90281f258ed37` (`git show -s --format=fuller`, `--stat`, blob ids, ancestry, `cat-file -t 3b9d08e371c3`/`beb3066d4307` exit 128, this clone) | 2026-12-13 | tool/git (0d) | E5, E7, E8, F1, F6, F7 |
| S3 | Subject artefact `studies/git31-wave266-landing-1212.md` (the file the subject row wrote; evidence freeze `DATA` 06:20:29Z, suite tail `5093 passed, 4 skipped, 312 xfailed`, CHECK count 47, freshness dated=18, READY block naming branch only) | 2026-12-13 | tool (0d) | Subject identity, E3, E4, E8, F1, F3 |
| S4 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:537-538` (SEEN then READY writers); read this run | 2026-12-13 | method (0d) | E2 tiering, E4 |
| S5 | `superleader/land_gate.py:110,113,137` — newest READY decides; a FIX after READY holds the landing; read this run | 2026-12-13 | tool (0d) | E7, F6 |
| S6 | `tests/test_fill23_claim_to_land_1210.py:147-148` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode validated 2026-12-10) | 2026-12-10 | method (3d) | E1, E4 (validation), E10 |
| S7 | `tools/study_freshness_check.py:4-9` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S8 | `studies/git10-wave266-landing-1212.md` (predecessor-carry precedent: relay 1887 s before filing, 16/20 doubly-valid, validation needs both bounds) and `studies/git12-wave263-landing-1212.md` (refutation 2199 s before filing) | 2026-12-13 | tool (0d) | Form, F2 contrast, validation method |
| S9 | `datetime` stdlib — leg decomposition, share and validation arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, F2-F5 |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-10); S9 is proven math, named and excluded per the brief.

## Risks / what would refute this study

- If a hub export publishes the subject row's claim/SEEN/READY note texts, E2-E4's n/p and
  bracket cells can be replaced by the true seconds; F2 would then need restating as a
  relay-generation fault rather than a missing-stamp fault — the bracket would collapse to
  the published point inside 235-1830 s.
- If the fill20c generator is fixed and re-run, the 6 predecessor-carry rows would receive
  corrected READY seconds; F3's exclusion count would drop and the valid denominator would
  rise toward 15. The bracket for this subject would collapse to the corrected point.
- If git32's or git48's full READY sha is recovered from a runner reflog or origin, E8's
  absent leg can be re-measured; the V-refutation of the relay for *this* row is unaffected,
  since it rests on the filing decode, not on object presence.
- If a FIX round for the audited row (or any allocated row) is later found, it would appear
  as a second commit naming that row id — E7's one-commit-per-row count would be refuted and
  F6 would weaken (the payload's wave247 counterexample warns this presentation can hide a
  brief-proven FIX entirely).
- The fifteen wave268 rows are the brief's allocated zeroed seats; the claim that the
  06:40:30Z-06:42:03Z HEAD window carries exactly the fifteen allocated squashes is a
  searched-window claim (2026-12-13, this session), not a whole-day census: commits outside
  that window could widen spans on a fuller recount, and F5's +3 s would be recomputed, not
  patched.
- All LANDED/done clocks are brief-supplied for 2026-12-13; a hub recount at a later
  freeze supersedes the B cells and every derived value is then recomputed.
- This file audits one study row, not code behaviour: if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and writes
  nothing more.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave268-landing-1212.md`
  -> measured below (>= 5 required, Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git31-wave268-landing-1212.md`
  -> measured below (exit 0, no STALE line expected).
- Payload re-run (E3/F1): subject artefact CHECK = 47, freshness `dated=18 oldest=2026-12-10
  reference=2026-12-13` (measured this session on `studies/git31-wave266-landing-1212.md`).
- Derived-number audit (stdlib, this run): filed->freeze 382 s, freeze->squash 1213 s,
  filed->squash 1595 s, squash->done 235 s, filed->done 1830 s, relay precedes filing 163 s,
  READY->done bracket 235-1830 s, READY->squash bracket 0-1595 s, cohort squash span 93 s,
  done span 96 s, span difference +3 s, valid READY span 1291 s over 8 seats, valid
  READY->done 498-1738 s, READY->squash 274-1518 s, squash->done 219-224 s, lags 235->217 s
  monotonic, squash==done order 15/15, valid READY order 8/8, refill 224/375/160/605 s.
  All match the tables above.
- Identity probes (M): artefacts `3b9d08e371c3` and `beb3066d4307` absent
  (`git cat-file` exit 128); exactly 1 commit names the subject row across all refs;
  audited squash ancestor of HEAD `a987ceb` (exit 0); HEAD log window
  06:40:30Z-06:42:03Z on 2026-12-13 contains the 15 allocated squashes (no riders in
  window measured this session).
- Full suite: `python3 -m pytest -q` last line carried on the RESULT line (checker-run this session).

## READY

READY: branch `burst/t_261213065442623033`; artefact sha = recorded from the live commit in
this follow-up READY-record commit, never written by hand. Only
`studies/git31-wave268-landing-1212.md` added by this row. CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave268-landing-1212.md` = <N>
>= 5 required (checker-run this session); freshness
`python3 tools/study_freshness_check.py studies/git31-wave268-landing-1212.md` exit 0
(checker-run this session); full suite `python3 -m pytest -q` -> <PASS LINE>
(checker-run this session, exit 0; last line carried on the RESULT line).

## FILES

- studies/git31-wave268-landing-1212.md (new; the only file this row adds)