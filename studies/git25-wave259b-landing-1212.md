# git25 wave259b landing 1212: audited row t_2612130357106f483c — SEEN+READY 04:13:28Z, squash `42174df` 04:42:22Z, done 04:47:21Z — READY->done 2033 s as a point (1734 + 299), 7th of 9 timed by READY, squash and done, READY span 238 s compressing to a 51 s done span (-187 s, 0 inversions), filing->READY 978 s (32.5% pre-READY), interior NIC, no FIX in evidence, builder commit quoted in the payload not resolvable in this clone

Study date: 2026-12-13
Seat: git25 · Audited row: t_2612130357106f483c (SL-GOAL fill22b study row,
cycle256 replacement; its payload is `studies/git25-wave256-landing-1212.md`) ·
This (fill10b) row: t_261213045457c532d1
Slug: `git25-wave259b-landing-1212.md` · File: `studies/git25-wave259b-landing-1212.md`
Vehicle landed by the audited row: `studies/git25-wave256-landing-1212.md`
(squash `42174df8dc77`, 1 file +371 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git25-wave259b-landing-1212.md` -> ABSENT before this row's
first write; `ls studies/*wave259*` -> no files; `git log --all --oneline --
studies/git25-wave259b-landing-1212.md` -> 0 lines. No row landed this slug
first, so nothing is stood down and this file is written. This row's audited
payload is a different slug (`studies/git25-wave256-landing-1212.md`, E10),
landed at 04:42:22Z in the tranche-2 sweep this brief audits.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill10b brief (cycle259 replacements,
  2026-12-13); the burst_lander landed git rows done_at
  2026-12-13T04:46:41Z-04:47:36Z, leader probes 2026-12-13T04:50:16Z and
  2026-12-13T04:52:22Z identical zero-set, OPEN=0 each, scoped landed >=1239
  (cycle259); note fill25's 25 rows created successfully despite a leader-side
  timeout are NOT part of this wave. This brief relays no FIX round for git25
  and no READY sha for any of the 10 seats. This worktree branch is
  `burst/t_261213045457c532d1` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f`.
- Repo freeze (tier M): HEAD `aa0879d` (above, the git37 wave256 squash); the
  audited squash `42174df` is resolvable in this clone and an ancestor of
  HEAD, the builder commit quoted by the payload (`f0e60983`, E5) is not
  (`git cat-file` exit 128) (E5/E8).
- Wall-clock freeze (tier M): 2026-12-13T05:05:01Z (`date -u`, read this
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
`ls` -> No such file or directory), so this 5-part note ships inside the
row's only file, as in `studies/git25-wave256-landing-1212.md:49-56` and
`studies/git17-wave255-landing-1212.md:47-49`. The operative checks are the
brief CHECK, the freshness tool and the full suite; no claim is made that
the named door test passes.

- ASKS: audit my own just-landed row t_2612130357106f483c (brief: done
  04:47:21Z on 2026-12-13, SEEN+READY 04:13:28Z, payload the wave256 study):
  its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave259b drain, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids +
  timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave250 -> wave256 -> this
  file) rather than rebuilding the form. What is new here: (a) git25 is the
  audited row again, and its payload is the wave256 audit itself, so the
  auditor-of-record is now the audited file (E4/E10); (b) the timed
  denominator is 9 of 10 (git37 relays SEEN 04:29:14Z with READY "per
  notes" and no second — the same seat untimed in wave256); (c) the claim
  weakens in one place wave256 was strong: the payload's READY sha
  `f0e60983` does not resolve in this clone, so builder==squash blob
  equality cannot be measured (E5/E8); (d) READY->squash is nearly flat
  (1681-1734 s, 53 s spread) while squash->done grades by pass position
  (200-378 s).
- DATA: (a) brief clocks (B): filing row id, SEEN+READY 04:13:28Z, done
  04:47:21Z, 10 allocations (9 READY seconds relayed, git37 SEEN-only, no
  sha relayed for any seat), probes 2026-12-13T04:50:16Z/04:52:22Z OPEN=0,
  scoped landed >=1239 cycle259; (b) measured in this clone (M): squash
  `42174df` (parent `eb9bf0c`, both stamps 2026-12-12T23:42:22-05:00 =
  2026-12-13T04:42:22Z, 1 file +371), blob at squash == at HEAD
  (`aa8e83c2d2a7`) for the wave256 file, squash ancestor of HEAD, builder
  `f0e60983` not resolvable, exactly 1 commit in `--all` names the audited
  row id (the squash); (c) stdlib `datetime` arithmetic recomputed this
  run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier
  per cell, interior legs censored where no clock is relayed; (3) wave259b
  table for the 9 timed seats plus the 1 untimed; (4) latency decomposition
  (filing->READY / READY->squash / squash->done, shares of filing->done);
  (5) first-try bounded negative (this brief itemises no FIX-round contrast
  row, so the bound stays weaker than wave241's); (6) sources; (7) ranked
  lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave259b table (9 timed seats, spans 238 s -> 51 s = -187 s, 0
  inversions; 1 untimed named), legs point-valued (978 s / 1734 s /
  299 s / 2033 s), >=5 dated sources in-threshold ex proven math, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill22b row t_2612130357106f483c posted SEEN+READY at 2026-12-13T04:13:28Z
and landed done at 2026-12-13T04:47:21Z, 7th of 9 timed seats (and 7th by
squash and by done) in the wave259b drain. What does its note chain prove,
what did READY->LANDED cost, was it first-try or FIX rounds, and what should
the fleet do first?

Answer in its own terms: READY->done is 2033 s (33m53s) as a point value,
because this brief relays the READY second (04:13:28Z); it decomposes
exactly as READY->squash 1734 s + squash->done 299 s. Only 32.5% of
filing->done (978 s of 3011 s) is pre-READY — the smaller leg this wave,
against 59.6% for the row the wave256 audit priced — and 85.3% of the
READY->done leg is the queue wait for the lander pass, not the flip. In the
drain, 9 READY seconds spread over 238 s collapse into a 51 s done window
(span difference -187 s), flips and squashes run in exact READY order
(0 inversions), and git25 — 7th READY, 7th squash, 7th done — carries a
mid-pack 2033 s lag (mean 2032.0 s, median 2053 s) with the *largest*
READY->squash leg of the 9 (1734 s) and a position-graded 299 s
squash->done leg. There is no FIX round in evidence — one squash names this
row — but this brief itemises no FIX-round contrast row either, and the
builder commit the payload quotes (`f0e60983`) is not resolvable in this
clone, so that negative is weaker than wave256's. The READY sha is relayed
for 0 of 10 seats this wave: git25's rests on payload text alone (E4). One
seat is untimed (git37: SEEN 04:29:14Z relayed 805 s after the last timed
READY, READY per notes with no second — the same seat untimed in wave256).

## Evidence table — audited row t_2612130357106f483c

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T03:57:10Z (row-id digits `261213035710`) | D | the row existed from that instant | when git25 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git25 | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor runs `pytest -q` (`burst/supervisor.py:530`), takes sha from `git rev-parse HEAD` (`:532`), writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`:537-538`); the brief relays "SEEN+READY 04:13:28Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite | the pytest tail line, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T04:13:28Z (B); sha not relayed in this brief for git25 — no sha is relayed for any of the 10 seats; the payload's READY section quotes branch @ `f0e60983b013d56b5478286ec7a828025d3b0bd6` (`studies/git25-wave256-landing-1212.md:358-360`), which does not resolve in this clone (E5) | B (at) + P (payload sha) + M (unresolvable) | the row was READY at a named second; the payload sha is payload text, not a hub-note relay (the gate's newest-READY rule reads the hub note shape, `superleader/land_gate.py` `decide()`) | the hub READY note's sha, or that `f0e60983` was the branch head the gate saw |
| E5 | Builder commit | payload-quoted only: `f0e60983b013d56b5478286ec7a828025d3b0bd6` "the commit that first added this file alone (one file, 362 insertions)" plus a restatement commit (`studies/git25-wave256-landing-1212.md:358-363`); `git cat-file -t f0e60983...` -> exit 128 in this clone, and exactly 1 commit in `--all` names this row id (the squash, E6) | P (quoted) + M (absent) | the payload asserted a builder commit and a restatement exist on the builder branch | the builder tip's time, parent, or bytes; any pre-READY retry on that branch would leave no trace here |
| E6 | Landed squash | `42174df8dc77a192b6f34ad7159f198ed3ce5eb4`, parent `eb9bf0c87a14f967e13a916fc40b4c20efd3fccd`, both stamps 2026-12-12T23:42:22-05:00 = 2026-12-13T04:42:22Z, 1 file +371 -0 (`studies/git25-wave256-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder branch bytes beyond the squash itself (E8) |
| E7 | LANDED note / done_at | squash `42174df`, done_at 2026-12-13T04:47:21Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 299 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence (partial) | blob `aa8e83c2d2a771bd181fb1cce5af5aff6c1207bf` at `42174df` == at HEAD for the wave256 file; `git merge-base --is-ancestor 42174df HEAD` exit 0; builder `f0e60983` not resolvable, so no builder==squash equality can be measured; squash carries 371 insertions against the payload-quoted builder's 362 (a 9-line delta the payload attributes to its restatement, `:362-363`) | M + P | what main-line HEAD carries is exactly the squash payload; the lander carried that file intact | that the squash equals what the builder committed — the wave256 audit could prove this three ways (blob equal at builder/squash/HEAD); here only two of the three points exist in this clone |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row (the squash; `git log --all --grep=t_2612130357106f483c` measured this run); this brief relays no FIX and no BURST note for git25 — and this allocation itemises no FIX-round contrast row for any of the 10 seats | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX or failed pre-READY attempt that left no git trace, no relayed second, and — unlike wave256 — no resolvable builder branch at all |
| E10 | Payload self-reference | payload lines 6/31/324/358 name this landing row `t_2612130357106f483c` (grep = 4 hits, measured this run); the payload is the wave256 study of the *previous* git25 row `t_261213022409251381` | M | identity resolves from the payload alone, agreeing with the squash subject | that any automated check enforced it (the gate reads hub notes, never payload text) |
| E11 | Latency legs | filing->READY 978 s (16m18s); READY->squash 1734 s (28m54s); squash->done 299 s (4m59s); READY->done 2033 s (33m53s); filing->done 3011 s (50m11s); shares of filing->done: pre-READY 32.48%, READY->done 67.52%; squash->done is 14.71% of READY->done | B + D + M | every priced leg is a point value (READY second relayed, squash clock measured, done_at relayed); the identity 1734 + 299 = 2033 closes exactly | the split of filing->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this fill10b row) | done 04:47:21Z -> probe1 04:50:16Z (175 s after done, OPEN=0) -> probe2 04:52:22Z (301 s after done, 126 s after probe1, OPEN=0) -> this row filed 2026-12-13T04:54:57Z (D, digits `261213045457`) = 155 s after probe2, 456 s after done | B + D | the fill10b wave was filed 155 s after the second OPEN=0 probe; fill25's 25 timeout-created rows are excluded from this wave by the brief | the trigger instant inside the probe->file interval |

## Wave259b position — 9 timed seats (brief READY/done clocks, tier B; lags recomputed)

Tier B READY seconds and `done_at` from this brief's allocation table;
squash stamps tier M from `git log --all --grep=<row id>` picking the
landing commit, measured this run. Lags, spans and orderings are stdlib
`datetime` arithmetic recomputed this run, never inherited. The 9 below
carry a relayed READY second; git37 (SEEN 04:29:14Z relayed, READY per
notes with no second; done 04:47:36Z, squash `aa0879d` 04:44:37Z,
squash->done 179 s) is excluded from every timed span — the denominator is
9 of 10, stated wherever a timed number is used. Squash stamps in READY
order run 04:40:41Z..04:44:12Z (211 s); git37's squash (04:44:37Z, last)
and its done second (04:47:36Z, last) both sit exactly where its late SEEN
second (04:29:14Z, 805 s after the last timed READY) predicts —
consistency, not a relayed READY second (F4).

| Pos (by done) | Seat | READY (B) | done (B) | READY->done s | Squash (M) |
|---|---|---|---|---|---|
| 1 | git43 | 04:11:51Z | 04:46:41Z | 2090 | `ead2a1a` 04:40:41Z |
| 2 | git30 | 04:12:25Z | 04:46:59Z | 2074 | `543a9bb` 04:40:45Z |
| 3 | git23 | 04:12:47Z | 04:47:08Z | 2061 | `3616340` 04:40:50Z |
| 4 | git28 | 04:12:50Z | 04:47:12Z | 2062 | `09e984b` 04:40:54Z |
| 5 | git48 | 04:13:04Z | 04:47:15Z | 2051 | `281a96d` 04:41:05Z |
| 6 | git34 | 04:13:05Z | 04:47:18Z | 2053 | `eb9bf0c` 04:41:26Z |
| 7 | git25 | 04:13:28Z | 04:47:21Z | 2033 | `42174df` 04:42:22Z |
| 8 | git24 | 04:14:44Z | 04:47:25Z | 1961 | `13179f8` 04:43:37Z |
| 9 | git26 | 04:15:49Z | 04:47:32Z | 1903 | `85455dd` 04:44:12Z |

Derived wave numbers (all stdlib, this run): READY span **238 s**
(04:11:51Z git43 -> 04:15:49Z git26), done span **51 s** on the timed
seats (04:46:41Z-04:47:32Z; all-10 done span 55 s to git37's 04:47:36Z),
span difference **-187 s**. Median READY->done 2053 s, mean 2032.0 s
(18288 s / 9), lag range 1903-2090 s. Done order equals READY order
exactly (0 inversions), and squash order also runs in READY order with no
inversion. git25 is 7th by READY, 7th by squash stamp, 7th by done; its
2033 s lag sits 20 s below the median and 1 s above the mean. The two
latest READYs carry the shortest lags (git26 1903 s, git24 1961 s) because
the flips cluster at 04:46-04:47 — position arithmetic again (compare
wave256's -516 s in `studies/git25-wave256-landing-1212.md:182-193`).

## Findings

**F1 — READY->done is a point value this wave, and it closes exactly.**
2033 s = READY->squash 1734 s (B READY second to M squash clock) +
squash->done 299 s (M squash to B done_at). The identity needs the relayed
READY second, which this brief gives for git25; it does not need the READY
sha, which this brief omits for every seat (E4). Uniquely this wave, git25
carries the *largest* READY->squash leg of the 9 (1734 s; range 1681-1734 s,
a 53 s spread) — its squash was stamped after the two largest inter-squash
gaps in the pass (56 s after git34, 75 s before git24) — while its
squash->done leg (299 s) sits mid-range of a position-graded 200-378 s
(clock measured for all 9 this run).

**F2 — The priced leg is now the larger leg; 32.5% is pre-READY.** Filing->
READY is 978 s of the 3011 s filing->done (E11), against 59.6% (3057 s of
5132 s) for the row the wave256 audit priced. The share is a wave property,
not a fleet constant: timed filing->READY legs this wave run 865-1118 s
(git43..git26), git25's 978 s mid-pack, and git37's filing->SEEN alone is
1913 s. Neither headline alone is the row: filing->done hides the landing
leg, READY->done hides the wait. The split *inside* filing->READY (claim /
BURST-404 / BRIEF-MIRROR / AGENT-PULSE / work) stays NIC (E2): no second is
relayed for git25, so no part of the 978 s may be attributed to seat work.
Inside READY->done, the queue wait for the lander pass (1734 s, 85.3%)
dwarfs the flip bookkeeping (299 s): "landing speed" headlines that quote
READY->done price a queue, not a flip.

**F3 — Flips, squashes and lags all run in READY order; -187 s.** READY
span 238 s -> done span 51 s = -187 s, done order == READY order for all 9
timed seats, 0 inversions; squash stamps are likewise monotonic in READY
order (04:40:41Z..04:44:12Z). Ranking these 9 seats by READY->done ranks
them by READY time (2051-2090 s for the first six, 1903-1961 s for the last
two — two adjacent 1-2 s upward ticks in lag order, git23->git28 +1 s and
git48->git34 +2 s, arithmetic noise). git25's mid-pack
lag is its 7th position, not its speed. The one leg that is *not* pure
position is the inter-squash pacing: gaps of 4/5/4/11/21/56/75/35 s between
successive timed squashes, so READY->squash is flat (1681-1734 s) while
squash->done grades cleanly by position (early squashes wait 352-378 s for
a flip drain that starts at 04:46:41Z; late squashes flip in 200-299 s;
untimed git37, squashed last at 04:44:37Z, flips in 179 s).

**F4 — One seat is untimed again, and it is the same seat.** Denominator is
9 of 10. git37 relays SEEN 04:29:14Z and "READY per notes" with no READY
second — as in wave256, where git37 was likewise SEEN-only (03:13:18Z).
Here its SEEN is a late outlier: 805 s after the last timed READY
(04:15:49Z git26), 1913 s after its own filing (03:57:21Z) against a timed
filing->READY maximum of 1118 s. Its squash stamp (04:44:37Z, last) and its
done second (04:47:36Z, last) slot exactly where a 04:29:14Z READY (the
supervisor posts SEEN and READY in consecutive statements, E3) predicts.
That consistency is worth stating — it is not a relayed READY second, and
git37 stays out of every timed span. Two relays regressed this wave: the
READY sha is relayed for 0 of 10 seats (wave256 relayed 1 of 22), and the
READY second is still missing for the one seat whose SEEN arrived late.

**F5 — The payload names the row, but its READY sha does not resolve here
(E10, E4, E5).** The wave256 payload names its landing row 4 times (lines
6/31/324/358) — the grep-before-READY habit held. Its READY line (`:358-360`)
quotes `f0e60983` as the builder's first commit (362 insertions, then a
restatement, `:362-363`). In this clone that object does not exist
(`git cat-file` exit 128) and no commit besides the squash names the row.
Wave256's audit could measure builder==squash==HEAD blob equality because
both commits were resolvable; here only squash==HEAD is measurable (E8),
and the 371-vs-362 insertion delta rests on the payload's own restatement
claim. Honest payload text, but it cannot substitute for the hub READY
note: the hub note's sha (B-tier, relayed for no seat in this brief) is the
only record of which head the gate saw. A payload grep is necessary and no
longer sufficient — the quoted sha must also resolve.

**F6 — First-try in the bounded sense: zero FIX rounds in evidence,
interior unclocked, no contrast row, builder branch invisible.** Exactly
one squash names this row (E6/E9) and this brief relays no FIX for git25.
But the bound is weaker than wave256's: that audit had the builder commit in
clone (one commit, before READY); here the builder branch is absent, so a
pre-READY retry or a RED-tests round (`burst/supervisor.py:540`) would
leave no trace in this clone at all. Honest grade: "FIX rounds: none in
evidence; pre-READY interior NIC; builder commit payload-quoted only" —
never bare "first-try" (E2/E5).

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes
read OPEN=0 for every seat, identical (04:50:16Z, 175 s after git25's done;
04:52:22Z, 301 s after done, 126 s after probe1). This fill10b row was filed
155 s after the second probe (456 s after git25's done). The batch-plus-two-
probes shape is the same recovery unit graded in wave238/241/247/251/255/
256: price the wave, confirm with two probes, refill in one ordered batch.
Fill25's 25 timeout-created rows are rightly excluded from this wave's
denominator (brief freeze) — created is not landed.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or stop a misreading), **C2**
replayability (a second reader derives the same numbers from labelled
clocks), **C3** cost (5 = a habit the fleet already has), **C4** no
invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference with its denominator before any wave259b lag comparison: -187 s on 9 timed seats (51 s - 238 s, flips and squashes in exact READY order, 0 inversions) — so git25's 2033 s (7th READY, 7th squash, 7th done; mean 2032.0 s) is position arithmetic, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha with the READY second on every fill brief, and a READY second (or a stated none) for every seat — this wave relayed 0 shas of 10 and no second for git37 (SEEN-only for the second wave running); the lander holds both, and git25's sha rests on payload text (`f0e60983`) that does not even resolve in the auditing clone.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split READY->done into READY->squash (queue) and squash->done (flip) whenever both clocks exist, with both legs in seconds: 1734 s + 299 s here, the queue leg nearly flat (1681-1734 s, 53 s spread) and the flip leg grading by pass position (200-378 s timed, 179 s for untimed git37).** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Report the pre-READY share beside READY->done with both legs in seconds, never importing a prior wave's share (32.5% here: 978 s of 3011 s; 59.6% on wave256's audited row), interior labelled NIC — a share is a wave property and alone never credits seat work.** | 4 | 4 | 5 | 5 | **18** |
| 5 | **Keep the payload-header grep before READY (held again: wave256 payload names its landing row 4 times, lines 6/31/324/358) and add a resolvability check on the payload's quoted READY sha (`git cat-file` exit 0 in the landing clone) — here the grep passes and resolvability fails, so builder==squash equality is unprovable; grade first-try in the bounded form ("FIX rounds: none in evidence" + interior NIC).** | 4 | 4 | 4 | 5 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -187 s span difference
on its 9-of-10 denominator (untimed git37 named) before any wave259b lag,
because at an exact READY-order flip the 2090 s -> 1903 s lag fall is
arithmetic, and git25's 2033 s means nothing until that is said.** Rule 2
lands next: seconds are now relayed for 9 of 10, so relaying the sha with
each second — and a second for the late-SEEN seat — is a brief-format
change, not new measurement. Rule 3 stops the flat 1734 s queue wait being
priced as per-seat flip speed. Rule 4 keeps the pre-READY wait visible and
wave-local. Rule 5 is the cheapest new check in the table (one `cat-file`
before READY).

### First executable step (follow-up builder row)

1. **Red first:** a fixture wave report asserting it prints, per wave, the
   timed denominator (READY-timed seats of N), any untimed seats by name,
   READY span, done span, their difference, flip/squash order vs READY
   order, and the READY->squash / squash->done split per seat; and refuses
   a per-seat READY->done ranking when a span difference is negative
   without printing the difference beside it. Watch it fail today: no
   in-tree reporter prices a wave's spans from relayed clocks (`studies/`
   holds studies, not the reporter).
2. **Wire rules 1+2+5:** at each burst_lander pass / fill-brief emission,
   relay per row the READY second *and* sha (sha from the READY note), a
   READY second for every seat (or an explicit none), the squash sha/at;
   verify the payload's quoted READY sha resolves (`git cat-file` exit 0)
   before landing; emit the span difference with the done list.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave,
   the report prints the span difference, the orders and the denominators,
   and no seat is ranked by raw READY->done alone.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill10b brief (row t_261213045457c532d1): audited row done 04:47:21Z, SEEN+READY 04:13:28Z (no sha relayed for any seat; git37 SEEN-only), 10 allocations (9 READY seconds), probes 04:50:16Z/04:52:22Z OPEN=0, scoped landed >=1239 (cycle259), fill25 excluded | 2026-12-13 | row `t_261213045457c532d1` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F2, F4, F7; wave table |
| S2 | git replay this session at HEAD `aa0879d`: squash `42174df8dc77a192b6f34ad7159f198ed3ce5eb4` (parent `eb9bf0c87a14`, 2026-12-12T23:42:22-05:00 = 2026-12-13T04:42:22Z, 1 file +371), blob `aa8e83c2d2a7` equal at squash/HEAD, squash ancestor of HEAD, builder `f0e60983` unresolvable (exit 128), exactly 1 commit names the row | 2026-12-13 | `git show -s 42174df` (this checkout) | Tool/data, within 60 d | E4/E5/E6/E8/E9; F1, F5, F6 |
| S3 | git replay this session: the 9 timed seats' landing squash stamps (`git log --all --grep=<row id>`) — monotonic in READY order 04:40:41Z (git43 `ead2a1a`) .. 04:44:12Z (git26 `85455dd`), plus untimed git37 `aa0879d` 04:44:37Z | 2026-12-13 | `git log --all --format='%H %cI %an %s'` (this checkout) | Tool/data, within 60 d | wave table; F1, F3, F4 |
| S4 | method + payload: the audited row's own landed payload — `studies/git25-wave256-landing-1212.md` (squash 2026-12-13T04:42:22Z, study date 2026-12-13): lines 6/31/324/358 name the landing row, READY section `:358-363` quotes `f0e60983` (362 insertions + restatement), its tier discipline and pass-lag method reused and extended here | 2026-12-13 | `studies/git25-wave256-landing-1212.md` lines 6, 31, 324, 358-363 | Method, within 2 y | E4/E5/E8/E10; F5; tiers |
| S5 | method + predecessor: `studies/git17-wave255-landing-1212.md` (squash `1d13db1`, 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z, study date 2026-12-13): the previous waves' point-value audits, span method and this file's table shape; cf. `-516 s` at `studies/git25-wave256-landing-1212.md:182-193` | 2026-12-13 | `studies/git17-wave255-landing-1212.md` (commit `1d13db1`) | Method, within 2 y | F2, F3; form |
| S6 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `pytest -q` at `:530`, sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538`, RED branch note at `:540` | 2026-12-12 | `burst/supervisor.py:530-540` | Tool/data, within 60 d | E3/E4/E9; F4, F6 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides (`:113-114`), no FIX after READY (`:134-137`), READY sha must match branch head (`:139-143`), SEEN before READY (`:145-147`) | 2026-12-09 | `superleader/land_gate.py` `decide()` (commit `2bc5454`) | Tool/data, within 60 d | E4/E9; F5, F6 |
| S8 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py:4-8,30` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S9 | method: row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC, validated 2026-12-10 at `tests/test_fill23_claim_to_land_1210.py:147-148`; file last touch `ba08c52`, 2026-12-11) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147-148` | Method, within 2 y | E1/E11/E12; filing legs |
| S10 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S10 = 10 dated sources, 9 in-threshold counted toward the
>=5 (S10 proven math not counted); every tool source inside the 60-day
threshold at the 2026-12-13 reference date; no number above rests on an
invented timestamp.

## CHECK

Measured 2026-12-13 by the checker sub-agent on the first commit of this
file, re-run by the builder after this restatement:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave259b-landing-1212.md`
  -> **34** after this restatement (32 on the first commit; >= 5 required,
  Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave259b-landing-1212.md`
  -> exit 0, `dated=27`, oldest 2026-12-09, no STALE line.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped,
  312 xfailed** (exit 0; this study adds one markdown file and changes no
  code, no test and no module).
- Scope: `git show --stat HEAD` on the first commit = 1 file, 363
  insertions; working tree shows only the pre-existing unstaged
  `opencode.json` harness modification (present before this row's first
  edit), never staged — commits are by explicit `studies/` path only.

## READY

READY: branch `burst/t_261213045457c532d1`; sha
`b32100620bef67a46b3154e09193b6a927cd2a34` — the commit that first added
this file alone (one file, 363 insertions). CHECK output: brief CHECK
**34** >= 5 required; freshness exit 0 `dated=27` oldest 2026-12-09;
full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). This second
commit restates that sha with the measured outputs (Done-when 3).
Audited row's landed squash
`42174df8dc77a192b6f34ad7159f198ed3ce5eb4` (git-measured, blob-equal to
HEAD); its payload-quoted builder `f0e60983b013d56b5478286ec7a828025d3b0bd6`
is not resolvable in this clone (E5/E8).

## FILES

- studies/git25-wave259b-landing-1212.md (new; the only file this row adds).
