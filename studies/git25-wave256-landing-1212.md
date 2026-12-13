# git25 wave256 landing 1212: audited row t_261213022409251381 — SEEN+READY 03:15:06Z, builder `a634aea` 03:13:35Z, squash `72991bd` 03:46:32Z, done 03:49:41Z — READY->done 2075 s as a point (1886 + 189), 14th of 20 timed by both READY and done, READY span 590 s compressing to a 74 s done span (-516 s, 0 inversions), filing->READY 3057 s (59.6% pre-READY), interior NIC, no FIX in evidence

Study date: 2026-12-13
Seat: git25 · Audited row: t_261213022409251381 (SL-GOAL fill4e study row,
cycle250 replacement; its payload is `studies/git25-wave250-landing-1212.md`) ·
This (fill22b) row: t_2612130357106f483c
Slug: `git25-wave256-landing-1212.md` · File: `studies/git25-wave256-landing-1212.md`
Vehicle landed by the audited row: `studies/git25-wave250-landing-1212.md`
(builder `a634aea75983`, squash `72991bde70de`, 1 file +298 -0 at both)

## Stand-down (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git25-wave256-landing-1212.md` -> ABSENT before this row's
first write; `ls studies/*wave256*` -> no files; `git log --all --oneline --
studies/git25-wave256-landing-1212.md` -> 0 lines. No row landed this slug
first, so nothing is stood down and this file is written. This row's own
audited payload is a different slug (`studies/git25-wave250-landing-1212.md`,
E10), landed at 03:46:32Z in the sweep this brief audits.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22b brief (cycle256 replacements,
  2026-12-13); the burst_lander landed git rows done_at
  2026-12-13T03:48:50Z-03:50:09Z (the 22 allocations below span
  03:48:52Z-03:50:09Z), leader probes 2026-12-13T03:51:09Z and
  2026-12-13T03:54:02Z identical zero-set, OPEN=0 each, scoped landed >=1192
  (cycle256). Other open rows at brief freeze: READY remainder pending lander
  (7 claimed READY incl. git1/git2/git3/git5/git8) + fill23 mirror-only
  claimed awaiting seat runs; BURST rows on the 404-mirror. This brief relays
  no FIX round for git25. This worktree branch is
  `burst/t_2612130357106f483c` at HEAD
  `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`.
- Repo freeze (tier M): HEAD `1d13db1` (above); the audited squash `72991bd`
  and builder `a634aea` are resolvable in this clone (`git cat-file` exit 0),
  the squash is an ancestor of HEAD, the builder commit is not (E6/E8).
- Wall-clock freeze (tier M): 2026-12-13T04:04:24Z (`date -u`, read this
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
row's only file, as in `studies/git25-wave250-landing-1212.md:18-22` and
`studies/git17-wave255-landing-1212.md:47-49`. The operative checks are the
brief CHECK, the freshness tool and the full suite; no claim is made that
the named door test passes.

- ASKS: audit my own just-landed row t_261213022409251381 (brief: done
  03:49:41Z on 2026-12-13, SEEN+READY 03:15:06Z, payload the wave250 study):
  its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest
  line -> READY at/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave256 drain, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids +
  timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave246 -> wave250 -> this
  file) rather than rebuilding the form. What is new here: (a) git25 is the
  audited row this time, so the wave250 payload's own READY line (`fead2d08`
  at its `:288`) is now measurable against the landing commits (E4/E5);
  (b) the timed denominator is 20 of 22 (git4 relays no READY second, git37
  relays SEEN 03:13:18Z with READY "per notes" and no second); (c) done
  order equals READY order exactly on the 20 timed seats, and squash->done
  has a clean position structure: 189 s (git25, the timed minimum) to 422 s
  (git26, first squash of the allocated set).
- DATA: (a) brief clocks (B): filing row id, SEEN+READY 03:15:06Z, done
  03:49:41Z, 22 allocations (20 READY seconds relayed, git39 sha
  `0e8d22e7f1be` relayed — the only sha in this allocation), probes
  2026-12-13T03:51:09Z/03:54:02Z OPEN=0, scoped landed >=1192 cycle256;
  (b) measured in this clone (M): builder `a634aea` (parent `fead2d08`,
  both stamps 2026-12-13T03:13:35Z, 1 file +298), squash `72991bd` (parent
  `aaabd3f4`, both stamps 2026-12-12T22:46:32-05:00 =
  2026-12-13T03:46:32Z, 1 file +298), blob at `a634aea` == at `72991bd` ==
  at HEAD (`e334c31359a4`) for the wave250 file, squash ancestor of HEAD,
  builder not an ancestor, exactly 2 commits in `--all` name the audited
  row id (1 builder + 1 squash); (c) stdlib `datetime` arithmetic
  recomputed this run (D/C).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier
  per cell, interior legs censored where no clock is relayed; (3) wave256
  table for the 20 timed seats plus the 2 untimed; (4) latency
  decomposition (filing->READY / READY->squash / squash->done, shares of
  filing->done); (5) first-try bounded negative (this brief itemises no
  FIX-round contrast row, so the bound stays weaker than wave241's);
  (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave256 table (20 timed seats, spans 590 s -> 74 s = -516 s, 0
  inversions; 2 untimed named), legs point-valued (3057 s / 1886 s /
  189 s / 2075 s), >=5 dated sources in-threshold ex proven math, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill4e row t_261213022409251381 posted SEEN+READY at 2026-12-13T03:15:06Z
and landed done at 2026-12-13T03:49:41Z, 14th of 20 timed seats (and 14th by
READY) in the wave256 drain. What does its note chain prove, what did
READY->LANDED cost, was it first-try or FIX rounds, and what should the
fleet do first?

Answer in its own terms: READY->done is 2075 s (34m35s) as a point value,
because this brief relays the READY second (03:15:06Z); it decomposes
exactly as READY->squash 1886 s + squash->done 189 s. But 59.6% of
filing->done (3057 s of 5132 s) is pre-READY, and 90.9% of the READY->done
leg is the queue wait for the lander pass, not the flip. In the drain, 20
READY seconds spread over 590 s collapse into a 74 s done window (span
difference -516 s), flips run in exact READY order (0 inversions), and
git25 — 14th READY, 14th done, squash stamped 14th in that same order —
carries a mid-pack 2075 s lag (median 2129.5 s) with the timed-minimum
189 s squash->done leg, because its squash landed late in the pass
(03:46:32Z) 189 s before its flip. There is no FIX round in evidence — one
builder commit, one squash — but this brief itemises no FIX-round contrast
row either, so that negative is weaker than wave241's. The READY sha is
still not relayed for git25: this brief relays a sha for only 1 of 22 seats
(git39), and the payload's own READY line names `fead2d08` (E4), the
builder commit's parent — payload text, not a hub-note relay. Two seats
are untimed (git4: no READY second relayed; git37: SEEN second relayed,
READY per notes with no second).

## Evidence table — audited row t_261213022409251381

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:24:09Z (row-id digits `261213022409`) | D | the row existed from that instant | when git25 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone and no second relayed in this brief for git25 | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second |
| E3 | SEEN pytest line | form only: the supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY in the next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); the brief relays "SEEN+READY 03:15:06Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite | the pytest tail line, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T03:15:06Z (B); sha not relayed in this brief for git25 (only git39 `0e8d22e7f1be` carries a sha); the payload's READY section quotes branch @ `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (`studies/git25-wave250-landing-1212.md:288`), which is git-measured as the builder commit's parent (E5) | B (at) + P (payload sha) + M (parent) | the row was READY at a named second; the payload sha is its freeze-time branch HEAD, not the builder tip; the gate's newest-READY rule reads exactly this note shape (`superleader/land_gate.py` `decide()`) | the hub READY note's sha (no hub note in clone; brief relays none for git25) |
| E5 | Builder commit | `a634aea7598311b7aaf378cfb93497da4def5cf1`, parent `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, author == committer = git25, both stamps 2026-12-13T03:13:35Z, 1 file +298 -0 (`studies/git25-wave250-landing-1212.md`); 91 s before the relayed READY second | M | the seat committed once, before READY; the relayed READY second postdates the builder tip by 91 s | the second-by-second build/checker interior before that commit |
| E6 | Landed squash | `72991bde70de49f7b52c1b1facc1946d178077f6`, parent `aaabd3f4be727804ff10c857057f34899cf5f2bf`, author == committer = landing bot, both stamps 2026-12-12T22:46:32-05:00 = 2026-12-13T03:46:32Z, 1 file +298 -0 (`studies/git25-wave250-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash in `--all` names this row id | the builder branch bytes beyond blob equality (E8) |
| E7 | LANDED note / done_at | squash `72991bd`, done_at 2026-12-13T03:49:41Z | B (done_at) + M (sha) | the row left the seat at this instant; squash->done = 189 s | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `e334c31359a490086c0f46c0191f912f6abc8f00` at `a634aea` == at `72991bd` == at HEAD for the wave250 file; `git merge-base --is-ancestor 72991bd HEAD` exit 0; `a634aea` not an ancestor of HEAD; empty diff `a634aea..72991bd` on the payload path | M | the lander squashed exactly what the builder committed; what `main`-line HEAD carries is what this row landed | equality against any pre-commit working-tree bytes (not in clone) |
| E9 | First-try / FIX | exactly 2 commits in `--all` name the row (`a634aea` builder + `72991bd` squash; `git log --all --grep=261213022409251381` measured this run); this brief relays no FIX and no BURST note for git25 — and this allocation itemises no FIX-round contrast row for any of the 22 seats | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX or failed pre-READY attempt that left no git trace and no relayed second; the bound is weaker than wave241's because no contrast chain is itemised here |
| E10 | Payload self-reference | payload lines 5/92/288 name the landing row `t_261213022409251381` (grep = 3 hits, measured this run); the payload is the wave250 study of the *previous* git25 row `t_26121302010230ddd5` | M | identity resolves from the payload alone, agreeing with both commit subjects | that any automated check enforced it (the gate reads hub notes, never payload text) |
| E11 | Latency legs | filing->READY 3057 s (50m57s); READY->squash 1886 s (31m26s); squash->done 189 s (3m09s); READY->done 2075 s (34m35s); filing->done 5132 s (1h25m32s); shares of filing->done: pre-READY 59.57%, READY->done 40.43%; squash->done is 9.11% of READY->done | B + D + M | every priced leg is a point value (READY second relayed, squash clock measured, done_at relayed); the identity 1886 + 189 = 2075 closes exactly | the split of filing->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this fill22b row) | done 03:49:41Z -> probe1 03:51:09Z (88 s, OPEN=0) -> probe2 03:54:02Z (261 s after done, 173 s after probe1, OPEN=0) -> this row filed 2026-12-13T03:57:10Z (D, digits `261213035710`) = 449 s after done, 188 s after probe2 | B + D | the fill22b wave was filed 188 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave256 position — 20 timed seats (brief READY/done clocks, tier B; lags recomputed)

Tier B READY seconds and `done_at` from this brief's allocation table;
squash stamps tier M from `git log --all --grep=<row id>` picking the
landing-bot commit, measured this run. Lags, spans and orderings are
stdlib `datetime` arithmetic recomputed this run, never inherited. The 20
below carry a relayed READY second; git4 (done 03:50:09Z, squash `c4dedcc`
03:46:56Z, squash->done 193 s) relays no READY second and git37 (SEEN
03:13:18Z relayed, READY per notes with no second; done 03:49:00Z, squash
`fc75803` 03:43:03Z, squash->done 357 s) is likewise excluded from every
timed span — the denominator is 20 of 22, stated wherever a timed number
is used. Squash stamps in READY order run 03:41:50Z..03:46:52Z (302 s);
git37's squash (03:43:03Z) and its done second (03:49:00Z) both sit
exactly where its SEEN second (03:13:18Z, between git23 03:13:11Z and
git18 03:13:21Z) predicts — consistency, not a relayed READY second (F4).

| Pos (by done) | Seat | READY (B) | done (B) | READY->done s | Squash (M) |
|---|---|---|---|---|---|
| 1 | git26 | 03:12:59Z | 03:48:52Z | 2153 | `6d0fb38` 03:41:50Z |
| 2 | git21 | 03:13:07Z | 03:48:54Z | 2147 | `e0b56c2` 03:42:18Z |
| 3 | git23 | 03:13:11Z | 03:48:57Z | 2146 | `104e79c` 03:42:40Z |
| 4 | git18 | 03:13:21Z | 03:49:02Z | 2141 | `ffa2d2e` 03:44:11Z |
| 5 | git36 | 03:13:29Z | 03:49:04Z | 2135 | `d5f850c` 03:44:35Z |
| 6 | git49 | 03:13:29Z | 03:49:09Z | 2140 | `42f1044` 03:45:20Z |
| 7 | git30 | 03:13:31Z | 03:49:11Z | 2140 | `3a6e73d` 03:45:39Z |
| 8 | git31 | 03:13:44Z | 03:49:13Z | 2129 | `86cff6c` 03:45:53Z |
| 9 | git39 | 03:13:47Z | 03:49:18Z | 2131 | `ab08292` 03:46:02Z |
| 10 | git41 | 03:13:49Z | 03:49:23Z | 2134 | `47a08d8` 03:46:10Z |
| 11 | git24 | 03:14:04Z | 03:49:30Z | 2126 | `7728e49` 03:46:18Z |
| 12 | git48 | 03:14:05Z | 03:49:35Z | 2130 | `3c6f9f4` 03:46:23Z |
| 13 | git43 | 03:14:57Z | 03:49:38Z | 2081 | `aaabd3f` 03:46:27Z |
| 14 | git25 | 03:15:06Z | 03:49:41Z | 2075 | `72991bd` 03:46:32Z |
| 15 | git28 | 03:15:25Z | 03:49:46Z | 2061 | `21480f4` 03:46:35Z |
| 16 | git34 | 03:16:49Z | 03:49:49Z | 1980 | `6cdef9b` 03:46:37Z |
| 17 | git44 | 03:19:02Z | 03:49:51Z | 1849 | `f1fac98` 03:46:40Z |
| 18 | git22 | 03:19:35Z | 03:49:54Z | 1819 | `d0a3d95` 03:46:42Z |
| 19 | git7 | 03:20:59Z | 03:49:58Z | 1739 | `8a83fa5` 03:46:47Z |
| 20 | git11 | 03:22:49Z | 03:50:06Z | 1637 | `4697ed7` 03:46:52Z |

Derived wave numbers (all stdlib, this run): READY span **590 s**
(03:12:59Z git26 -> 03:22:49Z git11), done span **74 s** on the timed
seats (03:48:52Z-03:50:06Z; all-22 done span 77 s to git4's 03:50:09Z),
span difference **-516 s**. Median READY->done 2129.5 s, mean 2044.7 s,
lag range 1637-2153 s. Done order equals READY order exactly (0
inversions), and squash order (row above, third clock) also runs in
READY order with no inversion. git25 is 14th by READY, 14th by squash
stamp, 14th by done; its 2075 s lag sits 54.5 s below the median. The two
latest READYs carry the shortest lags (git11 1637 s, git7 1739 s) because
the flips cluster at 03:49-03:50 — position arithmetic again (compare
wave255's -66 s main-cohort compression in
`studies/git17-wave255-landing-1212.md:167-182`).

## Findings

**F1 — READY->done is a point value this wave, and it closes exactly.**
2075 s = READY->squash 1886 s (B READY second to M squash clock) +
squash->done 189 s (M squash to B done_at). The identity needs the
relayed READY second, which this brief gives for git25; it does not need
the READY sha, which this brief omits for git25 (E4). The squash->done leg
(189 s) is the timed minimum of the 20 (range 189-422 s) and far below
wave255's audited row (368 s, `studies/git17-wave255-landing-1212.md:186-192`):
the flip lag tracked pass position this wave, not per-row work (F3).

**F2 — The priced leg is still the smaller leg; 59.6% of the row's life
is pre-READY.** Filing->READY is 3057 s of the 5132 s filing->done (E11).
READY->done at 2075 s is 40.43%. Neither headline alone is the row:
filing->done hides the landing leg, READY->done hides the wait. The split
*inside* filing->READY (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE /
work) stays NIC (E2): no second is relayed for git25, so no part of the
3057 s may be attributed to seat work. Inside READY->done, the queue wait
for the lander pass (1886 s, 90.9%) dwarfs the flip bookkeeping (189 s):
"landing speed" headlines that quote READY->done price a queue, not a
flip.

**F3 — Flips, squashes and lags all run in READY order; -516 s.** READY
span 590 s -> done span 74 s = -516 s, done order == READY order for all
20 timed seats, 0 inversions; squash stamps are likewise monotonic in
READY order (03:41:50Z..03:46:52Z). Ranking these 20 seats by
READY->done ranks them by READY time (2131-2153 s for the first nine,
1637-1980 s for the last five). git25's mid-pack lag is its 14th position,
not its speed. The one number that is *not* pure position is
squash->done: early squashes wait 422/396/377 s (git26/git21/git23) while
the late-pass cluster (03:46:02Z onwards) flips in 189-196 s — the hub
flip drain starts at 03:48:52Z and clears in READY order, so a late
squash (git25, +189 s) is measured against a drain already running.

**F4 — Two seats are untimed, and one of them is predictable but not
timed.** Denominator is 20 of 22. git4 relays a done second only (03:50:09Z,
the last flip). git37 relays SEEN 03:13:18Z and "READY per notes" with no
READY second; its squash stamp (03:43:03Z, between git23's 03:42:40Z and
git18's 03:44:11Z in the monotonic squash order) and its done second
(03:49:00Z, between git23 03:48:57Z and git18 03:49:02Z) both slot exactly
where a 03:13:18Z READY predicts. That consistency is worth stating — it
is not a relayed READY second, and git37 stays out of every timed span.
This wave relays a sha for exactly 1 seat (git39 `0e8d22e7f1be`) — fewer
than wave255's 2 of 23. The sha relay regressed while the second relay is
nearly complete (20 of 22).

**F5 — Payload self-reference is correct, and this wave it is checkable
against git (E10, E4).** The wave250 payload names its landing row 3 times
(lines 5/92/288). Its READY line (`:288`) quotes `fead2d08` — git-measured
this run as the builder commit `a634aea`'s parent (E5), i.e. the branch
HEAD at the payload's own freeze, written before the builder commit
existed. That is honest payload text (its freeze says so), but it means
the payload cannot substitute for the hub READY note: the hub note's sha
(B-tier, relayed for no git25 seat in this brief) is the only record of
which head the gate saw. Blob equality (`a634aea` == `72991bd` == HEAD,
E8) proves the lander carried the payload intact; it cannot retro-prove
the READY sha.

**F6 — First-try in the bounded sense: zero FIX rounds in evidence,
interior unclocked, no contrast row.** Exactly one builder commit and one
squash name this row (E5/E6/E9), and this brief relays no FIX for git25.
But the bound stays weaker than wave241's: that brief itemised a FIX ->
re-READY chain in the same table, proving the brief names FIX rounds when
they exist; this brief itemises no such chain for any seat, so silence
here proves less. Honest grade: "FIX rounds: none in evidence; pre-READY
interior NIC" — never bare "first-try" (E2). Note the builder commit
(03:13:35Z) precedes the relayed SEEN+READY second (03:15:06Z) by 91 s:
the commit-then-note order is the supervisor's shape (E3), not evidence
of a second attempt.

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes
read OPEN=0 for every seat, identical (03:51:09Z, 88 s after git25's done;
03:54:02Z, 261 s after done). This fill22b row was filed 188 s after the
second probe (449 s after git25's done). The batch-plus-two-probes shape
is the same recovery unit graded in wave238/241/247/251/255: price the
wave, confirm with two probes, refill in one ordered batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth
(does the rule make a leg a point value or stop a misreading), **C2**
replayability (a second reader derives the same numbers from labelled
clocks), **C3** cost (5 = a habit the fleet already has), **C4** no
invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference with its denominator before any wave256 lag comparison: -516 s on 20 timed seats (74 s - 590 s, flips and squashes in exact READY order, 0 inversions) — so git25's 2075 s (14th READY, 14th done) is position arithmetic, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha with the READY second on every fill brief — this wave regressed to 1 sha of 22 (git39 only) while relaying seconds for 20 of 22; the lander demonstrably holds both, and git25's sha still rests on payload text (`fead2d08`, the parent commit) alone. Relay a READY second (or a stated none, as git4/git37 here) for every seat.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Split READY->done into READY->squash (queue) and squash->done (flip) whenever both clocks exist, with both legs in seconds: 1886 s + 189 s here, squash->done ranging 189-422 s by pass position (timed minimum git25 because its squash landed late in the pass).** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Report the pre-READY share beside READY->done with both legs in seconds (59.6% here: 3057 s of 5132 s), interior labelled NIC — a falling share can hide both legs growing (wave255 F2), and a share alone never credits seat work.** | 4 | 4 | 5 | 5 | **18** |
| 5 | **Keep the payload-header grep before READY (held again: wave250 payload names its landing row 3 times, lines 5/92/288) and grade first-try in the bounded form ("FIX rounds: none in evidence" + interior NIC) — the gate reads hub notes, never payload text, and this brief itemises no FIX contrast.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -516 s span difference
on its 20-of-22 denominator (untimed git4/git37 named) before any wave256
lag, because at an exact READY-order flip the 2153 s -> 1637 s lag fall is
arithmetic, and git25's 2075 s means nothing until that is said.** Rule 2
lands next: the seconds relay is now proven at 20 of 22, so relaying the
sha with each second is a brief-format change, not new measurement.
Rule 3 stops the queue wait (1886 s) being priced as flip speed.
Rule 4 keeps the pre-READY wait visible beside the landing headline.
Rule 5 is the cheapest hygiene in the table (one grep before READY).

### First executable step (follow-up builder row)

1. **Red first:** a fixture wave report asserting it prints, per wave, the
   timed denominator (READY-timed seats of N), any untimed seats by name,
   READY span, done span, their difference, flip/squash order vs READY
   order, and the READY->squash / squash->done split per seat; and refuses
   a per-seat READY->done ranking when a span difference is negative
   without printing the difference beside it. Watch it fail today: no
   in-tree reporter prices a wave's spans from relayed clocks (`studies/`
   holds studies, not the reporter).
2. **Wire rules 1+2:** at each burst_lander pass / fill-brief emission,
   relay per row the READY second *and* sha (sha from the READY note), a
   READY second for every seat (or an explicit none), the squash sha/at;
   emit the span difference with the done list.
3. **Verify:** `python3 -m pytest -q` green; at the next multi-seat wave,
   the report prints the span difference, the orders and the
   denominators, and no seat is ranked by raw READY->done alone.

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill22b brief (row t_2612130357106f483c): audited row done 03:49:41Z, SEEN+READY 03:15:06Z (no sha relayed for git25; sha relayed for git39 only), 22 allocations (20 READY seconds; git4 done-only, git37 SEEN-only), probes 03:51:09Z/03:54:02Z OPEN=0, scoped landed >=1192 (cycle256) | 2026-12-13 | row `t_2612130357106f483c` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F4, F6, F7; wave table |
| S2 | git replay this session at HEAD `1d13db1`: builder `a634aea7598311b7aaf378cfb93497da4def5cf1` (parent `fead2d08ae95`, 2026-12-13T03:13:35Z, 1 file +298), squash `72991bde70de49f7b52c1b1facc1946d178077f6` (parent `aaabd3f4be72`, 2026-12-12T22:46:32-05:00 = 2026-12-13T03:46:32Z, 1 file +298), blob `e334c31359a4` equal at builder/squash/HEAD, squash ancestor of HEAD, builder not, exactly 2 commits name the row | 2026-12-13 | `git show -s a634aea 72991bd` (this checkout) | Tool/data, within 60 d | E4/E5/E6/E8/E9/E10; F1, F5, F6 |
| S3 | git replay this session: the 20 timed seats' landing-bot squash stamps (`git log --all --grep=<row id>`, author B4L Fleet) — monotonic in READY order 03:41:50Z (git26 `6d0fb38`) .. 03:46:52Z (git11 `4697ed7`), plus untimed git37 `fc75803` 03:43:03Z and git4 `c4dedcc` 03:46:56Z | 2026-12-13 | `git log --all --format='%H %cI %an %s'` (this checkout) | Tool/data, within 60 d | wave table; F3, F4 |
| S4 | method + payload: the audited row's own landed payload — `studies/git25-wave250-landing-1212.md` (builder 2026-12-13T03:13:35Z, squash 2026-12-13T03:46:32Z, study date 2026-12-13): lines 5/92/288 name the landing row, READY section `:288` quotes `fead2d08`, its tier discipline and pass-lag method reused and extended here | 2026-12-13 | `studies/git25-wave250-landing-1212.md` lines 5, 92, 288 | Method, within 2 y | E4/E10; F5; tiers |
| S5 | method + predecessor: `studies/git17-wave255-landing-1212.md` (squash `1d13db1`, 2026-12-12T22:59:20-05:00 = 2026-12-13T03:59:20Z, study date 2026-12-13): the previous wave's point-value audit, span method and this file's table shape | 2026-12-13 | `studies/git17-wave255-landing-1212.md` (commit `1d13db1`) | Method, within 2 y | F1, F3; form |
| S6 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538` | 2026-12-12 | `burst/supervisor.py:532,537-538` | Tool/data, within 60 d | E3/E4; F6 |
| S7 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py` `decide()` (commit `2bc5454`) | Tool/data, within 60 d | E4/E9; F5, F6 |
| S8 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S9 = 9 dated sources, 8 in-threshold counted toward the
>=5 (S9 proven math not counted); every tool source inside the 60-day
threshold at the 2026-12-13 reference date; no number above rests on an
invented timestamp.

## CHECK

Measured 2026-12-13 by the checker sub-agent on the first commit of this
file, re-run by the builder after this restatement:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave256-landing-1212.md`
  -> **36** (>= 5 required, Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave256-landing-1212.md`
  -> exit 0, `dated=26`, oldest 2026-12-09, no STALE line.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped,
  312 xfailed** (exit 0; this study adds one markdown file and changes no
  code, no test and no module).
- Scope: `git show --stat HEAD` on the first commit = 1 file, 362
  insertions; working tree shows only the pre-existing unstaged
  `opencode.json` harness modification (present before this row's first
  edit), never staged — commits are by explicit `studies/` path only.

## READY

READY: branch `burst/t_2612130357106f483c`; sha
`f0e60983b013d56b5478286ec7a828025d3b0bd6` — the commit that first added
this file alone (one file, 362 insertions). CHECK output: brief CHECK
**36** >= 5 required; freshness exit 0 `dated=26` oldest 2026-12-09;
full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). This second
commit restates that sha with the measured outputs (Done-when 3).
Audited row's landed squash
`72991bde70de49f7b52c1b1facc1946d178077f6` and builder
`a634aea7598311b7aaf378cfb93497da4def5cf1` (git-measured, blob-equal,
squash ancestor of HEAD).

## FILES

- studies/git25-wave256-landing-1212.md (new; the only file this row adds).
