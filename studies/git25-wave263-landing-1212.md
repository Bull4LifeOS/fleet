# git25 wave263 landing 1212: audited row t_261213045457c532d1 — brief-relayed SEEN+READY 04:13:28Z is the predecessor row's clock (2489 s before this row's filing), squash `56bdbbc` 05:30:15Z, done 05:37:00Z — filing->squash 2118 s + squash->done 405 s = filing->done 2523 s, own READY second NIC (bounded), 17th of 22 by squash and by done, done span 168 s vs squash span 376 s (0 inversions), 16 of 22 brief READY relays predate filing and cannot be their rows' own READY, builder commit quoted in the payload not resolvable in this clone

Study date: 2026-12-13
Seat: git25 · Audited row: t_261213045457c532d1 (SL-GOAL fill10b study row,
cycle259b replacement; its payload is `studies/git25-wave259b-landing-1212.md`) ·
This (fill22c) row: t_26121305442352469d
Slug: `git25-wave263-landing-1212.md` · File: `studies/git25-wave263-landing-1212.md`
Vehicle landed by the audited row: `studies/git25-wave259b-landing-1212.md`
(squash `56bdbbc84ad9`, 1 file +370 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git25-wave263-landing-1212.md` -> ABSENT before this row's
first write; `ls studies/*wave263*` -> no files; `git log --all --oneline --
studies/git25-wave263-landing-1212.md` -> 0 lines. No row landed this slug
first, so nothing is stood down and this file is written. This row's audited
payload is a different slug (`studies/git25-wave259b-landing-1212.md`, E10),
landed at 05:30:15Z in the 05:26-05:32Z sweep this brief audits.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22c brief (cycle263 replacements,
  2026-12-13); the burst_lander landed git rows done_at
  2026-12-13T05:34:45Z-05:37:33Z, leader probes 2026-12-13T05:38:20Z and
  2026-12-13T05:41:04Z identical zero-set, OPEN=0 each, scoped landed >=1264
  (cycle263); ~28 claimed READY remainder pending lander at last scan per
  the same brief. This brief relays no FIX round for git25 and no own READY
  sha for git25. This worktree branch is
  `burst/t_26121305442352469d` at HEAD
  `068963b12fe7532eb4bdc3562a96d94d7c5e1f6a`.
- Repo freeze (tier M): HEAD `068963b` (above); the audited squash
  `56bdbbc` is resolvable in this clone and an ancestor of HEAD, the builder
  commit quoted by the payload (`b3210062`, E5) is not (`git cat-file`
  exit 128) (E5/E8).
- Wall-clock freeze (tier M): 2026-12-13T05:50:17Z (`date -u`, read this
  session before the first edit to this file). The slug keeps the fleet day
  `1212`; every clock below is stated in UTC with its date, never smoothed
  into the slug day.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/`cat-file`/
blob ids, `grep`). **B** = brief-relayed hub clock (no live board read is
claimed this run; hub note instants are not in this clone). **D** = row-id
decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run:
`ls tools/` -> only `study_freshness_check.py`), so this 5-part note ships
inside the row's only file, as in `studies/git25-wave259b-landing-1212.md:48-55`.
The operative checks are the brief CHECK, the freshness tool and the full
suite; no claim is made that the named door test passes.

- ASKS: audit my own just-landed row t_261213045457c532d1 (brief: done
  05:37:00Z on 2026-12-13, SEEN+READY 04:13:28Z, payload the wave259b study):
  its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave263 drain, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids +
  timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave256 -> wave259b -> this
  file) rather than rebuilding the form. What is new here: (a) the brief's
  git25 READY second is demonstrably the *predecessor* row's clock, not this
  row's (F1) — so READY->done cannot be point-priced and must be bounded;
  (b) the same defect hits 16 of 22 relays this wave (READY before filing),
  so the naive wave table is mostly subject clocks, not own clocks;
  (c) git25 is the audited row again and its payload is the wave259b audit
  itself (E4/E10); (d) the payload's quoted builder sha again does not
  resolve in the auditing clone (E5/E8).
- DATA: (a) brief clocks (B): filing row id, relayed SEEN+READY 04:13:28Z,
  done 05:37:00Z, 22 allocations (READY seconds relayed for all 22, shas for
  git11/git12/git16/git20/git23 only), probes 2026-12-13T05:38:20Z/
  2026-12-13T05:41:04Z OPEN=0, scoped landed >=1264 cycle263; (b) measured
  in this clone (M): squash `56bdbbc` (parent `da576c3`, both stamps
  2026-12-13T00:30:15-05:00 = 2026-12-13T05:30:15Z, 1 file +370), blob at
  squash == at HEAD (`a51e715b`) for the wave259b file, squash ancestor of
  HEAD, builder `b3210062` not resolvable, exactly 1 commit in `--all`
  names the audited row id (the squash), and all 22 squash stamps replayed
  `git log --all --grep=<row id>`; (c) stdlib `datetime` arithmetic
  recomputed this run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier
  per cell, interior legs censored where no valid clock is relayed;
  (3) wave263 table for all 22 seats flagging relay validity per seat;
  (4) latency decomposition (filing->squash / squash->done point-valued;
  filing->READY / READY->done bounded, never point-valued off the bad
  relay); (5) first-try bounded negative; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave263 table (22 seats, 6 relays valid / 16 invalid named), legs
  point-valued where clocks are measured (2118 s / 405 s / 2523 s) and
  bounded where the relay failed, >=5 dated sources in-threshold ex proven
  math, ranked conclusion (first = do first), CHECK/freshness/suite
  measured below.

## Question

My fill10b row t_261213045457c532d1 was filed 2026-12-13T04:54:57Z (D) and
landed done at 2026-12-13T05:37:00Z (B), 17th of 22 seats by squash stamp
and by done in the wave263 drain. The brief pairs it with SEEN+READY
04:13:28Z. Is that this row's READY, what did READY->LANDED cost, was it
first-try or FIX rounds, and what should the fleet do first?

Answer in its own terms: 04:13:28Z is **not** this row's READY. It is the
SEEN+READY second of the predecessor row this row audited
(t_2612130357106f483c, `studies/git25-wave259b-landing-1212.md:4-6,100-101,165`),
2489 s *before* this row was filed — a READY cannot precede its own filing.
This row's own READY second is therefore NIC: not relayed correctly in the
brief and not in this clone. What is point-valued is filing->squash 2118 s
(D filing to M squash clock 05:30:15Z) + squash->done 405 s (M squash to B
done_at) = filing->done 2523 s. READY->done is bounded between 405 s and
2523 s, never the naive 5012 s the brief pairing yields. The defect is not
git25's alone: 16 of the 22 READY seconds relayed in this brief predate
their rows' filings (wave table), so only 6 relays are internally
consistent as own READYs — and on those 6, READY spans 138 s compress to a
94 s done span (-44 s, 0 inversions), exactly the wave259b shape on a
smaller denominator. In the full drain, squash stamps spread 376 s and
collapse to a 168 s done span (-208 s, 0 inversions); git25 sits 17th by
both clocks with a mid-low 2523 s filing->done (median 2890.5 s). There is
no FIX round in evidence — one squash names this row — but the payload's
builder commit (`b3210062`) is not resolvable in this clone, so that
negative stays weaker than a resolvable-branch audit. The READY sha is
relayed for 5 of 22 seats this wave, git25 not among them (E4).

## Evidence table — audited row t_261213045457c532d1

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T04:54:57Z (row-id digits `261213045457`) | D | the row existed from that instant | when git25 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git25; this allocation carries no BURST-404 leg (unlike the four fill7e seats git16/git17/git29/git42) | NIC | the seat took the row between filing and the squash, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor runs `pytest -q` (`burst/supervisor.py:530`), takes sha from `git rev-parse HEAD` (`:532`), writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`:537-538`); the brief relays "SEEN+READY 04:13:28Z" for this row — a second that precedes filing (E4) | B (relay, invalid) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite | the pytest tail line, pass count, agent seconds or model of the original SEEN note, or that 04:13:28Z was this row's SEEN |
| E4 | READY at / sha | own at: NIC. Brief-relayed 2026-12-13T04:13:28Z (B) is 2489 s before filing (E1) and is the predecessor row t_2612130357106f483c's SEEN+READY second, quoted at `studies/git25-wave259b-landing-1212.md:100-101` and tabled at `:165`; brief relays no sha for git25 (shas relayed only for git11 `0cbf4469448c`, git12 `1fc2c0d5987f`, git16 `10e01287ecf8`, git20 `bebbf41659158`, git23 `a90de686449d`); the payload's READY section quotes branch @ `b32100620bef67a46b3154e09193b6a927cd2a34` (`studies/git25-wave259b-landing-1212.md:357-359`), which does not resolve in this clone (E5) | B (invalid relay) + P (payload sha) + M (unresolvable) | the relayed second cannot be this row's READY; the payload sha is payload text, not a hub-note relay (the gate's newest-READY rule reads the hub note shape, `superleader/land_gate.py` `decide()` `:110-119`) | this row's READY second or sha, or that `b3210062` was the branch head the gate saw |
| E5 | Builder commit | payload-quoted only: `b32100620bef67a46b3154e09193b6a927cd2a34` "the commit that first added this file alone (one file, 363 insertions)" plus a restatement commit (`studies/git25-wave259b-landing-1212.md:357-362`); `git cat-file -t b3210062...` -> exit 128 in this clone, and exactly 1 commit in `--all` names this row id (the squash, E6) | P (quoted) + M (absent) | the payload asserted a builder commit and a restatement exist on the builder branch | the builder tip's time, parent, or bytes; any pre-READY retry on that branch would leave no trace here |
| E6 | Landed squash | `56bdbbc84ad9cb1318d93cadbbc0bf37fc74439d`, parent `da576c3411f9f3087afcdee86febbee5c401a482`, both stamps 2026-12-13T00:30:15-05:00 = 2026-12-13T05:30:15Z, 1 file +370 -0 (`studies/git25-wave259b-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder branch bytes beyond the squash itself (E8) |
| E7 | LANDED note / done_at | squash `56bdbbc`, done_at 2026-12-13T05:37:00Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 405 s | any hub note second beyond the relayed `done_at`, or an own READY second to pair with it |
| E8 | Squash equivalence (partial) | blob `a51e715b8140670daa9afef590a691822faac872` at `56bdbbc` == at HEAD for the wave259b file; `git merge-base --is-ancestor 56bdbbc HEAD` exit 0; builder `b3210062` not resolvable, so no builder==squash equality can be measured; squash carries 370 insertions against the payload-quoted builder's 363 (the delta the payload attributes to its restatement, `studies/git25-wave259b-landing-1212.md:351-362`) | M + P | what main-line HEAD carries is exactly the squash payload; the lander carried that file intact | that the squash equals what the builder committed — the wave256 audit could prove this three ways (blob equal at builder/squash/HEAD); here only two of the three points exist in this clone |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (the squash; `git log --all --grep=t_261213045457c532d1` measured this run = 1 line); this brief relays no FIX and no BURST note for git25 | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX or failed pre-READY attempt that left no git trace — the builder branch is absent, so a RED-tests round (`burst/supervisor.py:540`) would leave no trace here either |
| E10 | Payload self-reference | payload lines 6/29/321/357 name this landing row `t_261213045457c532d1` (grep = 4 hits, measured this run); the payload is the wave259b study of the *previous* git25 row `t_2612130357106f483c` | M | identity resolves from the payload alone, agreeing with the squash subject | that any automated check enforced it (the gate reads hub notes, never payload text), or that the brief relayed this row's own READY (E4 refutes it) |
| E11 | Latency legs | filing->squash 2118 s (35m18s); squash->done 405 s (6m45s); filing->done 2523 s (42m03s); filing->READY in [0, 2118] s and READY->done in [405, 2523] s (bounded by filing/squash/done clocks); naive brief pairing READY->done 5012 s is **invalid** (E4). The identity 2118 + 405 = 2523 closes exactly | D + M + B | every measured leg is a point value; the unmeasured legs are bounded, never point-valued off an invalid relay | the split of filing->READY into claim/mirror/pulse/work (NIC, E2) and this row's own READY->squash queue leg |
| E12 | Refill leg (this fill22c row) | done 05:37:00Z -> probe1 05:38:20Z (80 s after done, OPEN=0) -> probe2 05:41:04Z (244 s after done, 164 s after probe1, OPEN=0) -> this row filed 2026-12-13T05:44:23Z (D, digits `261213054423`) = 199 s after probe2, 443 s after done | B + D | the fill22c wave was filed 199 s after the second OPEN=0 probe; the ~28 claimed READY remainder is excluded from this wave's denominator by the brief | the trigger instant inside the probe->file interval |

## Wave263 position — 22 seats (brief done clocks B; squash stamps M; READY relays flagged)

Tier B `done_at` and relayed READY seconds from this brief's allocation
table; filing (D) from row-id decode; squash stamps tier M from
`git log --all --grep=<row id>` picking the landing commit, measured this
run. Lags and spans are stdlib `datetime` arithmetic recomputed this run,
never inherited. A relayed READY is **valid** only if
filing <= READY < squash; 16 of 22 relays fail that test (READY precedes
filing) and are excluded from every READY-based span — the READY-timed
denominator is 6 of 22, stated wherever a READY number is used. For git25
the invalid relay is proven to be the *predecessor* row's clock (E4); for
the other 15 invalid relays the same substitution is consistent with the
pattern but is not proven seat-by-seat in this clone — what is proven is
only that each relayed second cannot be its own row's READY.

| Pos (by done) | Seat | Filing (D) | Brief READY (B) | Relay | done (B) | Squash (M) | filing->done s | squash->done s |
|---|---|---|---|---|---|---|---|---|
| 1 | git11 | 04:47:12Z | 05:10:31Z | valid | 05:34:45Z | `b25942e` 05:26:03Z | 2853 | 522 |
| 2 | git29 | 04:10:22Z | 05:10:47Z | valid | 05:34:56Z | `5a0a422` 05:26:14Z | 5074 | 522 |
| 3 | git16 | 04:10:18Z | 05:10:58Z | valid | 05:35:02Z | `1adf4f9` 05:26:21Z | 5084 | 521 |
| 4 | git15 | 04:47:20Z | 03:59:46Z | invalid | 05:35:09Z | `c255ac3` 05:26:26Z | 2869 | 523 |
| 5 | git12 | 04:47:14Z | 03:56:04Z | invalid | 05:35:14Z | `82e44d6` 05:26:38Z | 2880 | 516 |
| 6 | git20 | 04:47:25Z | 03:56:19Z | invalid | 05:35:19Z | `6176dfe` 05:26:45Z | 2874 | 514 |
| 7 | git23 | 04:54:54Z | 05:11:51Z | valid | 05:35:24Z | `34b338c` 05:26:48Z | 2430 | 516 |
| 8 | git17 | 04:10:20Z | 05:11:56Z | valid | 05:35:32Z | `73d5dae` 05:26:54Z | 5112 | 518 |
| 9 | git22 | 04:47:28Z | 04:10:49Z | invalid | 05:35:38Z | `9034843` 05:27:03Z | 2890 | 515 |
| 10 | git32 | 04:47:33Z | 03:55:51Z | invalid | 05:35:44Z | `7cad736` 05:27:05Z | 2891 | 519 |
| 11 | git35 | 04:47:37Z | 03:57:05Z | invalid | 05:36:14Z | `ba6181b` 05:27:18Z | 2917 | 536 |
| 12 | git42 | 04:10:23Z | 05:12:49Z | valid | 05:36:19Z | `2ebede2` 05:27:23Z | 5156 | 536 |
| 13 | git14 | 04:47:17Z | 04:01:54Z | invalid | 05:36:24Z | `aaf15d8` 05:27:28Z | 2947 | 536 |
| 14 | git13 | 04:47:16Z | 04:01:01Z | invalid | 05:36:36Z | `bbc1443` 05:28:54Z | 2960 | 462 |
| 15 | git26 | 04:54:59Z | 04:15:49Z | invalid | 05:36:43Z | `d504b47` 05:29:30Z | 2504 | 433 |
| 16 | git28 | 04:55:01Z | 04:12:50Z | invalid | 05:36:52Z | `da576c3` 05:29:54Z | 2511 | 418 |
| 17 | git25 | 04:54:57Z | 04:13:28Z | invalid | 05:37:00Z | `56bdbbc` 05:30:15Z | 2523 | 405 |
| 18 | git19 | 04:47:24Z | 03:55:34Z | invalid | 05:37:11Z | `50e6bff` 05:31:01Z | 2987 | 370 |
| 19 | git27 | 04:47:30Z | 03:55:16Z | invalid | 05:37:17Z | `d933058` 05:31:25Z | 2987 | 352 |
| 20 | git30 | 04:55:02Z | 04:12:25Z | invalid | 05:37:22Z | `c1b461f` 05:31:41Z | 2540 | 341 |
| 21 | git33 | 04:47:35Z | 03:56:32Z | invalid | 05:37:29Z | `10c1512` 05:32:06Z | 2994 | 323 |
| 22 | git24 | 04:54:56Z | 04:14:44Z | invalid | 05:37:33Z | `16f4ea0` 05:32:19Z | 2557 | 314 |

Derived wave numbers (all stdlib, this run): on all 22 seats, squash span
**376 s** (05:26:03Z git11 -> 05:32:19Z git24), done span **168 s**
(05:34:45Z-05:37:33Z), span difference **-208 s**; squash order equals done
order exactly (0 inversions); filing->done median 2890.5 s, mean 3206.4 s,
range 2430-5156 s (the four fill7e BURST-404 seats filed 04:10 carry the
5074-5156 s tail; every other seat files 04:47-04:55 and lands in
2430-2994 s). Squash->done runs 314-536 s (median 515.5 s): the first 13
squashes flip in a near-flat 514-536 s band, the last 9 in 314-462 s —
position grading again. On the 6 valid-relay seats only:
READY span **138 s** (05:10:31Z git11 -> 05:12:49Z git42), done span
**94 s**, difference **-44 s**, READY->squash 874-932 s (58 s spread),
READY->done 1410-1454 s, 0 inversions in both READY->done and
READY->squash order. git25 is 17th by squash and 17th by done; its 405 s
squash->done sits in the late-pass band, not the early 514-536 s band.

## Findings

**F1 — The brief's git25 READY second is the predecessor's clock; READY->done
is a bound, not the naive 5012 s.** Filing (D) 04:54:57Z precedes any work
on t_261213045457c532d1; 04:13:28Z is 2489 s earlier and is quoted in the
payload as the SEEN+READY of t_2612130357106f483c, the row the payload
audited (`studies/git25-wave259b-landing-1212.md:100-101,165`), whose own
filing was 03:57:10Z. Pairing it with this row's done gives 5012 s of
"READY->done" of which 2489 s elapsed before the row existed. The honest
legs are filing->squash 2118 s and squash->done 405 s (both measured),
with filing->READY in [0, 2118] s and READY->done in [405, 2523] s (E11).
Any wave263 table that ranks git25 (or 15 other seats) by brief-paired
READY->done ranks them by their predecessors' clocks.

**F2 — 16 of 22 relays fail filing <= READY < squash; only 6 seats are
READY-timed.** The valid relays are git11, git16, git17, git23, git29,
git42 — the four fill7e BURST-404 seats (filed 04:10, READY 05:10-05:12
after mirror/pulse legs) plus git11 and git23 (the two seats whose brief
lines also relay a READY sha). The 16 invalid relays are exactly the
fill25/fill23/fill10b cohorts whose payloads are audits of predecessor
rows — the substitution pattern is proven for git25 (F1) and consistent
for the rest, but only the invalidity (READY before filing) is proven
seat-by-seat here. On the valid 6, the wave259b shape repeats at smaller
scale: READY span 138 s -> done span 94 s (-44 s, 0 inversions),
READY->squash nearly flat (874-932 s), squash->done flat (516-536 s),
READY->done 1410-1454 s — position arithmetic, not per-seat speed. The
denominator (6 of 22) must travel with every READY-based number this wave.

**F3 — Measured clocks still close the drain: squash order == done order,
-208 s on 22.** Squash stamps (M) run 05:26:03Z-05:32:19Z (376 s) and done
stamps (B) 05:34:45Z-05:37:33Z (168 s), in identical order with 0
inversions — the lander pass processed the queue in squash order and the
flip drain compressed the span by 208 s. git25 (17th, 17th) carries a
405 s squash->done in the late band (314-462 s for positions 14-22 by
done) against the early-pass flat 514-536 s: the flip leg grades by pass
position while the queue leg (READY->squash, on valid relays 874-932 s)
stays flat. "Landing speed" quoted from done stamps alone prices pass
position, not seat work — the same lesson as wave259b F3, now measurable
without any READY clock at all.

**F4 — Two filing cohorts explain the filing->done tail; git25 is
low-median.** Filing->done over 22 seats: median 2890.5 s, mean 3206.4 s,
range 2430-5156 s. The four fill7e seats (filed 04:10:18-04:10:23Z, after
BURST-404 -> mirror legs) occupy 5074-5156 s; the eighteen fill25/fill23/
fill10b seats (filed 04:47:12-04:55:02Z) occupy 2430-2994 s. git25's
2523 s sits below the median, 4th smallest of 22 by filing->done — its
wave263 lateness is pass position (17th squash), not a slow interior,
which stays NIC inside filing->READY anyway (E2/E11). Cohort and pass
position must both be named before any filing->done comparison.

**F5 — The payload names the row, but its READY sha still does not resolve
here (E10, E4, E5).** The wave259b payload names its landing row 4 times
(lines 6/29/321/357) — the grep-before-READY habit held again. Its READY
line (`:357-359`) quotes `b3210062` as the builder's first commit (363
insertions, then a restatement, `:358-362`). In this clone that object
does not exist (`git cat-file` exit 128) — the same failure wave259b
reported for `f0e60983`. Only squash==HEAD blob equality is measurable
(E8), and the 370-vs-363 insertion delta rests on the payload's own
restatement claim. Two waves running, a payload grep is necessary and
insufficient: the quoted sha must also resolve in the landing clone.

**F6 — First-try in the bounded sense: zero FIX rounds in evidence,
interior unclocked, builder branch invisible.** Exactly one squash names
this row (E6/E9) and this brief relays no FIX for git25. But the bound is
weak: the builder branch is absent from this clone, so a pre-READY retry
or a RED-tests round (`burst/supervisor.py:540`) would leave no trace
here at all. Honest grade: "FIX rounds: none in evidence; pre-READY
interior NIC; builder commit payload-quoted only" — never bare
"first-try" (E2/E5).

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes
read OPEN=0 for every seat, identical (05:38:20Z, 80 s after git25's done;
05:41:04Z, 244 s after done, 164 s after probe1). This fill22c row was
filed 199 s after the second probe (443 s after git25's done). The
batch-plus-two-probes shape is the same recovery unit graded in
wave238/241/247/251/255/256/259b: price the wave, confirm with two probes,
refill in one ordered batch. The ~28 claimed READY remainder at last scan
is rightly outside this wave's landed denominator.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or stop a misreading), **C2**
replayability (a second reader derives the same numbers from labelled
clocks), **C3** cost (5 = a habit the fleet already has), **C4** no
invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Validate every relayed READY second against filing <= READY < squash before it is briefed or quoted — this wave 16 of 22 relays fail (READY before filing) and pair each row with its predecessor's clock (git25: naive 5012 s vs bounded [405, 2523] s); a relay that fails is marked NIC, never silently paired.** | 5 | 5 | 4 | 5 | **19** |
| 2 | **Quote the squash/done span pair with its denominator before any wave263 lag comparison: -208 s on 22 seats (168 s - 376 s, squash order == done order, 0 inversions), and -44 s on the 6 READY-valid seats (94 s - 138 s) — so git25's 17th/17th position and 405 s flip leg are pass position, not speed.** | 5 | 5 | 5 | 4 | **19** |
| 3 | **When the READY relay is invalid, report the measured legs and bound the rest: filing->squash 2118 s + squash->done 405 s = filing->done 2523 s here, filing->READY in [0, 2118] s, READY->done in [405, 2523] s — never import the predecessor's READY second to force a point value.** | 5 | 4 | 5 | 5 | **19** |
| 4 | **Split squash->done by pass position whenever quoting flip speed: early squashes flip in a flat 514-536 s band, late squashes in 314-462 s (git25 405 s at 17th) — the flip leg grades by position while READY->squash (valid seats) stays flat at 874-932 s.** | 4 | 5 | 5 | 4 | **18** |
| 5 | **Keep the payload-header grep before READY (held again: wave259b payload names its landing row 4 times, lines 6/29/321/357) and add a resolvability check on the payload's quoted READY sha (`git cat-file` exit 0 in the landing clone) — here the grep passes and resolvability fails for the second wave running (`b3210062`, as `f0e60983` before it), so builder==squash equality is unprovable; grade first-try in the bounded form ("FIX rounds: none in evidence" + interior NIC).** | 4 | 4 | 4 | 5 | **17** |

**Winner: rule 1 (19/20, wins the tie on C1+C4: it is the only rule that
stops a fabricated point value) — DO THIS FIRST: no READY second is
briefed or quoted until filing <= READY < squash checks, because at 16 of
22 relays this wave the pairing prices a predecessor row's wait as this
row's.** Rules 2 and 3 land with it: the squash/done spans are measurable
today without any READY clock, and bounding replaces the invalid point
value with the measured legs. Rule 4 stops the position-graded flip leg
being read as per-seat speed. Rule 5 is the cheapest new check in the
table (one `cat-file` before READY).

### First executable step (follow-up builder row)

1. **Red first:** a fixture wave report fed the wave263 allocation
   (22 seats, relayed READY/done, row-id filing) asserting it (a) flags
   every seat whose relayed READY precedes its filing (16 today) and
   prints the READY-timed denominator (6 of 22), (b) refuses a per-seat
   READY->done ranking for invalid relays and prints the measured
   filing->squash / squash->done legs with the READY->done bound instead,
   (c) prints squash span, done span and their difference with the
   squash->done order check. Watch it fail today: no in-tree reporter
   validates relayed clocks against filing (`studies/` holds studies, not
   the reporter; the brief generator that emitted these pairings is not
   in this clone).
2. **Wire rules 1+2+3+5:** at each burst_lander pass / fill-brief
   emission, relay per row the *own* READY second and sha from the hub
   READY note (never the payload's audited-row clock), validate
   filing <= READY < squash <= done before emitting (invalid -> NIC +
   bound), verify the payload's quoted READY sha resolves
   (`git cat-file` exit 0) before landing, and emit the squash/done span
   pair with the done list.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave,
   the report prints 0 invalid relays (or names each NIC), the span
   pairs with denominators, and no seat is ranked by a READY->done value
   whose READY predates its filing.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill22c brief (row t_26121305442352469d): audited row done 05:37:00Z, relayed SEEN+READY 04:13:28Z (no sha for git25; shas for git11/git12/git16/git20/git23), 22 allocations, probes 05:38:20Z/05:41:04Z OPEN=0, scoped landed >=1264 (cycle263), ~28 READY remainder | 2026-12-13 | row `t_26121305442352469d` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F1, F2, F7; wave table |
| S2 | git replay this session at HEAD `068963b`: squash `56bdbbc84ad9cb1318d93cadbbc0bf37fc74439d` (parent `da576c34`, 2026-12-13T00:30:15-05:00 = 2026-12-13T05:30:15Z, 1 file +370), blob `a51e715b` equal at squash/HEAD, squash ancestor of HEAD, builder `b3210062` unresolvable (exit 128), exactly 1 commit names the row | 2026-12-13 | `git show -s 56bdbbc` (this checkout) | Tool/data, within 60 d | E4/E5/E6/E8/E9; F1, F3, F5, F6 |
| S3 | git replay this session: all 22 seats' landing squash stamps (`git log --all --grep=<row id>`) — 05:26:03Z (git11 `b25942e`) .. 05:32:19Z (git24 `16f4ea0`), order identical to done order, 0 inversions | 2026-12-13 | `git log --all --format='%H %cI %an %s'` (this checkout) | Tool/data, within 60 d | wave table; F2, F3, F4 |
| S4 | method + payload: the audited row's own landed payload — `studies/git25-wave259b-landing-1212.md` (squash 2026-12-13T05:30:15Z, study date 2026-12-13): lines 6/29/321/357 name the landing row, READY section `:357-362` quotes `b3210062` (363 insertions + restatement), its tier discipline and pass-lag method reused and extended here; its `:100-101,165` prove 04:13:28Z is the predecessor row's READY | 2026-12-13 | `studies/git25-wave259b-landing-1212.md` lines 6, 29, 100-101, 165, 321, 357-362 | Method, within 2 y | E4/E5/E8/E10/E11; F1, F5; tiers |
| S5 | method + predecessor: `studies/git25-wave256-landing-1212.md` (squash `42174df`, 2026-12-12T23:42:22-05:00 = 2026-12-13T04:42:22Z, study date 2026-12-13): the seat chain's earlier point-value audit (builder resolvable there) and this file's table shape; cf. the wave259b audit at `studies/git25-wave259b-landing-1212.md:181-265` | 2026-12-13 | `studies/git25-wave256-landing-1212.md` (commit `42174df`) | Method, within 2 y | F2, F3; form |
| S6 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `pytest -q` at `:530`, sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538`, RED branch note at `:540` | 2026-12-12 | `burst/supervisor.py:530-540` | Tool/data, within 60 d | E3/E4/E9; F6 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides (`:110-119`), no FIX after READY (`:134-137`), READY sha must match branch head (`:139-143`), SEEN before READY (`:145-147`) | 2026-12-09 | `superleader/land_gate.py` `decide()` (commit `2bc5454`) | Tool/data, within 60 d | E4/E9; F5, F6 |
| S8 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py:2-8` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S9 | method: row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC, validated 2026-12-10; file last touch `ba08c52`, 2026-12-11) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py` Prior-work definitions (commit `ba08c52`) | Method, within 2 y | E1/E11/E12; filing legs |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share, bound and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S10 = 10 dated sources, 9 in-threshold counted toward the
>=5 (S10 proven math not counted); every tool source inside the 60-day
threshold at the 2026-12-13 reference date; no number above rests on an
invented timestamp.

## CHECK

Measured 2026-12-13 by the checker sub-agent on the first commit of this
file, re-run by the builder after this restatement:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave263-landing-1212.md`
  -> **34** after this restatement (32 on the first commit; >= 5 required,
  Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave263-landing-1212.md`
  -> exit 0, `dated=27`, oldest 2026-12-09, no STALE line.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped,
  312 xfailed** (exit 0; this study adds one markdown file and changes no
  code, no test and no module).
- Scope: `git show --stat HEAD` on the first commit = 1 file, 380
  insertions; working tree shows only the pre-existing unstaged
  `opencode.json` harness modification (present before this row's first
  edit), never staged — commits are by explicit `studies/` path only.

## READY

READY: branch `burst/t_26121305442352469d`; sha
`5c416856c5015ffec21c42adca1c07cea1a38f0e` — the commit that first added
this file alone (one file, 380 insertions). CHECK output: brief CHECK
**34** >= 5 required; freshness exit 0 `dated=27` oldest 2026-12-09;
full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). This second
commit restates that sha with the measured outputs (Done-when 3).
Audited row's landed squash
`56bdbbc84ad9cb1318d93cadbbc0bf37fc74439d` (git-measured, blob-equal to
HEAD); its payload-quoted builder `b32100620bef67a46b3154e09193b6a927cd2a34`
is not resolvable in this clone (E5/E8), and its own READY second is NIC —
the brief-relayed 04:13:28Z is the predecessor row's clock (E4/F1).

## FILES

- studies/git25-wave263-landing-1212.md (new; the only file this row adds).
