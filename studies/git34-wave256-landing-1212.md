# git34 wave256 landing 1212: auditing my own fill15 row t_261213025234bef7b2 (the wave252 study) — SEEN+READY 03:16:49Z, builder commit `25c35d2` 03:15:26Z, landed commit `6cdef9b` 03:46:37Z, done 03:49:49Z — READY->done 1980 s as a point (1788 s READY->landed + 192 s landed->done), position 16 of 20 timed in both READY and done order (17 of 22 by done overall), span difference -516 s with done order exactly READY order on all 20 timed seats, filed->done 3435 s with 42.4% pre-READY, 1 builder + 1 landed commit naming the row, no FIX in evidence

Study date: 2026-12-13
Seat: git34 · Audited row: t_261213025234bef7b2 (SL-GOAL fill15 study row,
cycle252 replacement; its payload is `studies/git34-wave252-landing-1212.md`) ·
This (fill22b) row: t_261213035718eff021
Slug: `git34-wave256-landing-1212.md` · File: `studies/git34-wave256-landing-1212.md`
Vehicle landed by the audited row: `studies/git34-wave252-landing-1212.md`
(landed commit `6cdef9bf92e71ea7f5c8a225822c97100eca20f7`, 1 file +302 -0)

## Stand-down (Done-when 0, measured 2026-12-13T04:05:09Z this run)

`test -e studies/git34-wave256-landing-1212.md` -> ABSENT before this row's first
write; `ls studies/*wave256*` -> no files; `git log --all --oneline --
studies/git34-wave256-landing-1212.md | wc -l` -> 0. No row landed this slug
first, so nothing is stood down and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill22b brief (cycle256 replacements); the
  burst_lander landed git rows (brief headline done_at window
  03:48:50Z-03:50:09Z on 2026-12-13; the 22 allocation lines below span
  03:48:52Z-03:50:09Z — the 2 s headline-vs-allocation gap at the start is
  named in F4, never smoothed), leader probes 2026-12-13T03:51:09Z and
  2026-12-13T03:54:02Z identical zero-set, OPEN=0 each; scoped landed >=1192
  (cycle256). This worktree branch is `burst/t_261213035718eff021` at HEAD
  `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889`.
- Repo freeze (tier M): HEAD `1d13db1` (above); the audited landed commit
  `6cdef9b` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0,
  measured this run); the audited builder commit `25c35d2` is in this clone
  but is not an ancestor (exit 1) — replayed onto the mainline by the lander.
- Wall-clock freeze (tier M): 2026-12-13T04:05:09Z (`date -u`, read this
  session before the first edit to this file). The slug keeps the fleet day
  `1212`; every clock below is stated in UTC with its date, never smoothed
  into the slug day.

## Provenance key

**M** = git/code-measured this session (`show`/`rev-parse`/`log`/blob ids,
`grep`). **B** = brief-relayed hub clock (no live board read is claimed this
run; hub note instants are not in this clone — the board dir `.superleader/`
is gitignored and `notes_of` drops `at`, `burst/supervisor.py:102-105`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by
a landed file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/`
holds only `study_freshness_check.py`), so this 5-part note ships inside the
row's only file, as in `studies/git34-wave252-landing-1212.md:47-49`.

- ASKS: audit my own just-landed fill15 row t_261213025234bef7b2 (brief:
  SEEN+READY 03:16:49Z, done 03:49:49Z; its payload is the wave252 study): its
  note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at, READY->LANDED latency, first-try or
  FIX-rounds, its place in the wave256 drain, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + note timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave241 payload -> wave249 payload
  -> wave252 payload -> this file) and the span-difference method instead of
  rebuilding them. What is new here: (a) no outlier and no carryover this
  wave — done order equals READY order at 20 of 20 timed positions and the
  -516 s span difference (590 s -> 74 s) is cohort compression, not one seat;
  (b) the pre-READY share flips to 42.4% from 63.9% in the last two audits of
  this seat, while both legs grew in seconds against the wave252 audit
  (1455 s vs 1295 s pre-READY, 1980 s vs 733 s READY->done) — the share fell
  because the landing leg grew faster, not because the wait shrank; (c) the
  brief relays a READY sha for only 1 of 22 seats (git39) and a READY second
  for only 20 of 22 (git4 none, git37 SEEN-only), yet git34's builder commit
  survives in this clone (object present, blob-equal to the landed commit),
  so its E4 rests on git objects rather than payload text alone; (d) the
  brief headline window starts 2 s before its earliest allocation line.
- DATA: (a) brief clocks (B): audited row SEEN+READY 03:16:49Z (no sha on the
  git34 line), done 03:49:49Z; 22 allocations, 20 with READY seconds, 1 with a
  sha (git39 `0e8d22e7f1be`); headline window 03:48:50Z-03:50:09Z vs
  allocation span 03:48:52Z-03:50:09Z; probes 03:51:09Z/03:54:02Z OPEN=0;
  scoped landed >=1192 cycle256; (b) measured in this clone (M): builder
  commit `25c35d2fc413` (parent `fead2d08ae95`, author == committer
  git34, 2026-12-13T03:15:26Z, 1 file +302), landed commit `6cdef9bf92e7`
  (parent `21480f4b04c1`, author == committer landing bot,
  2026-12-12T22:46:37-05:00 = 2026-12-13T03:46:37Z, 1 file +302), blob
  `a7e4385dcc59` identical at builder, landed and HEAD, landed ancestor exit
  0, builder ancestor exit 1, exactly 2 `--all` commits name the row (1 builder
  + 1 landed); (c) code form: `burst/supervisor.py:532` sha from `git
  rev-parse HEAD`, `:537-538` SEEN-then-READY writers,
  `superleader/land_gate.py:110` `decide()` with the FIX hold at `:137`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per
  cell; (3) wave256 table for the 20 timed seats plus the 2 untimed seats
  named (READY span, done span, span difference, flip order, lag band);
  (4) chain decomposition (filed / builder / READY / landed / done, shares
  named); (5) first-try bounded negative; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave256 table (20 timed seats, spans 590 s -> 74 s = -516 s, exact READY
  order, lags 1637-2153 s), chain legs point-valued (1455 s / 1788 s / 192 s;
  READY->done 1980 s; filed->done 3435 s), untimed seats and the 2 s headline
  gap named, FIX verdict bounded, >=5 dated sources in-threshold, ranked
  conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill15 row t_261213025234bef7b2 (the wave252 study payload) reached
SEEN+READY at 03:16:49Z and flipped done at 03:49:49Z in the cycle256 sweep
landing. What does its note chain prove, how long was READY->LANDED and where
inside it did the wait sit, was it first-try or FIX rounds, where did it sit
in the 22-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is 1980 s (33m00s) as a *point value*
(the brief relays the fused SEEN+READY second), split 1788 s READY->landed
(90.3%) + 192 s landed->done; 42.4% of filed->done (1455 s of 3435 s) is
pre-READY wait whose claim/work split is NIC. This wave needs no outlier
split: the 20 timed READY seconds spread over 590 s collapse into a 74 s done
window (span difference -516 s) and flips run in exact READY order at 20 of
20 positions, so every timed lag falls from 2153 s to 1637 s by position —
git34, 16th READY and 16th done of the timed seats, carries 1980 s by
position, not by speed. Two seats are untimed (git4 relays no READY second;
git37 relays a SEEN second only), one sha is relayed in the whole brief
(git39), and the headline window opens 2 s before the earliest allocation
line. There is no FIX round in evidence: exactly one builder commit and one
landed commit name this row.

## Evidence table — audited row t_261213025234bef7b2

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:52:34Z (row-id digits `261213025234`) | D | the row existed from that instant | when git34 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone (board not in clone, `.superleader/` gitignored) and no second relayed for git34 in this brief; `notes_of` drops `at` (`burst/supervisor.py:102-105`) | NIC | the seat took the row between filing and the SEEN note, by construction | any claim, mirror, pulse or pickup-work split second inside the 1455 s pre-READY leg |
| E3 | SEEN pytest line | form only: the supervisor takes the sha from `git rev-parse HEAD`, pushes, then writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` and READY in the next statement (`burst/supervisor.py:532`, `:537-538`); the brief relays "SEEN+READY 03:16:49Z" | B (relay) + M (form) | SEEN-then-READY same-second posting is the code's normal shape on a green suite, so a fused second makes READY->done a point value | the pytest tail, pass count, agent seconds or model of the original SEEN note |
| E4 | READY at / sha | at 2026-12-13T03:16:49Z (B); no sha relayed for git34 in this brief (only git39 `0e8d22e7f1be` carries a sha, 1 of 22) and the payload defers the sha to the row note (`studies/git34-wave252-landing-1212.md:295-298`); the builder object named in E5 is present in this clone (M) | B (at) + M (builder object) + NIC (hub note text) | the row was READY at a named second; one builder commit naming this row sits 83 s before it and is blob-equal to the landed commit, exactly the head the supervisor's READY writer would name (`burst/supervisor.py:538`) | that the hub READY note named `25c35d2fc413` (the note itself is not in this clone) |
| E5 | Builder commits | exactly 1 builder commit: `25c35d2fc413e73209788e14715bb74e7d7c0e5a`, parent `fead2d08ae95` (the wave249 landed commit, this payload's own checkout base at `studies/git34-wave252-landing-1212.md:26-28`), author == committer git34, both 2026-12-13T03:15:26Z, 1 file +302 -0 | M | the seat committed once, 83 s before the READY second and 1372 s after filing | any pre-commit work seconds (NIC, E2) |
| E6 | Landed commit | `6cdef9bf92e71ea7f5c8a225822c97100eca20f7`, parent `21480f4b04c1ab9b78cc864040aed21f46ea5b99`, author == committer landing bot, both 2026-12-12T22:46:37-05:00 = 2026-12-13T03:46:37Z, 1 file +302 -0 (`studies/git34-wave252-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed commit names this row id | the builder head as pushed (lander-replayed onto a different parent) |
| E7 | LANDED note / done_at | landed commit `6cdef9b`, done_at 2026-12-13T03:49:49Z; no LANDED-note second relayed beyond `done_at` | B (done_at) + M (sha) | the row left the seat at this instant; landed->done = 192 s | any hub LANDED-note second separate from `done_at` |
| E8 | Landed equivalence | blob `a7e4385dcc59ff2a53580c72f6e88eedf1edc42d` at builder `25c35d2` == blob at landed `6cdef9b` == blob at HEAD for the wave252 file; `git diff 25c35d2 6cdef9b` on the file is empty; landed ancestor of HEAD exit 0, builder ancestor exit 1 | M | the lander replayed exactly the bytes the builder committed; nothing was lost or added in landing, and the +302 count matches on both commits | equality against any earlier uncommitted builder bytes (NIC) |
| E9 | First-try / FIX | exactly 2 commits in `--all` name the row (`git log --all --grep=261213025234bef7b2` = 2 lines: 1 builder + 1 landed); this brief relays no FIX for git34 and itemises no FIX-round contrast chain for any of the 22 seats; the gate holds on FIX-after-READY (`superleader/land_gate.py:137`) | M + B | a bounded negative for a FIX round after READY, and a single builder commit before READY (E5) | a hub FIX note with no git trace; the bound is weaker than a brief that itemises a FIX chain when one exists |
| E10 | Payload row-id spelling | wave252 payload lines 7, 26, 260 and 295 all spell this row `t_261213025234bef7b2`, matching both commit subjects and this brief | M + B | no header/branch mismatch on this row | which spelling the builder's brief carried |
| E11 | Chain latencies | filed->READY 1455 s (24m15s); READY->landed 1788 s (29m48s); landed->done 192 s (3m12s); READY->done 1980 s (33m00s); filed->done 3435 s (57m15s); filed->builder 1372 s, builder->READY 83 s | B + D + M | every priced leg is a point value (READY second relayed, builder and landed clocks measured, done_at relayed); pre-READY share 42.4%, READY->landed share of READY->done 90.3% | the split of filed->READY into claim/mirror/pulse/work (NIC, E2) |
| E12 | Refill leg (this fill22b row) | done 03:49:49Z -> probe 1 03:51:09Z (80 s, OPEN=0) -> probe 2 03:54:02Z (253 s after done, 173 s after probe 1) -> this row filed 2026-12-13T03:57:18Z (D, digits `261213035718`) = 449 s after done, 196 s after probe 2 | B + D | the fill22b wave (22 seats) was filed 196 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave256 allocated seats (22 allocated, 20 timed, brief clocks)

Tier B READY seconds and `done_at` from this brief's allocation lines;
latencies are stdlib `datetime` arithmetic recomputed this run, never
inherited. The 20 timed seats are tabulated below in done order; done order
equals READY order at all 20 positions (0 inversions). Two seats are untimed
and excluded from every timed span: git4 (done 03:50:09Z, no READY second
relayed; last done of the 22) and git37 (done 03:49:00Z, SEEN 03:13:18Z relayed
with "READY per notes" but no READY second — its READY->done is at most the
2142 s SEEN->done bound, never a point value). The timed denominator is 20
of 22, stated wherever a timed number is used. This is the allocated zeroed
set in the brief, not a claimed complete wave census.

| Pos (done order) | Seat | READY (B) | done (B) | READY->done s |
|---|---|---|---|---|
| 1 | git26 | 03:12:59 | 03:48:52 | 2153 |
| 2 | git21 | 03:13:07 | 03:48:54 | 2147 |
| 3 | git23 | 03:13:11 | 03:48:57 | 2146 |
| 4 | git18 | 03:13:21 | 03:49:02 | 2141 |
| 5 | git36 | 03:13:29 | 03:49:04 | 2135 |
| 6 | git49 | 03:13:29 | 03:49:09 | 2140 |
| 7 | git30 | 03:13:31 | 03:49:11 | 2140 |
| 8 | git31 | 03:13:44 | 03:49:13 | 2129 |
| 9 | git39 | 03:13:47 | 03:49:18 | 2131 |
| 10 | git41 | 03:13:49 | 03:49:23 | 2134 |
| 11 | git24 | 03:14:04 | 03:49:30 | 2126 |
| 12 | git48 | 03:14:05 | 03:49:35 | 2130 |
| 13 | git43 | 03:14:57 | 03:49:38 | 2081 |
| 14 | git25 | 03:15:06 | 03:49:41 | 2075 |
| 15 | git28 | 03:15:25 | 03:49:46 | 2061 |
| 16 | git34 | 03:16:49 | 03:49:49 | 1980 |
| 17 | git44 | 03:19:02 | 03:49:51 | 1849 |
| 18 | git22 | 03:19:35 | 03:49:54 | 1819 |
| 19 | git7 | 03:20:59 | 03:49:58 | 1739 |
| 20 | git11 | 03:22:49 | 03:50:06 | 1637 |

Untimed seats (done order within the 22): git37 done 03:49:00Z sits 4th of
22 by done (between git23 and git18); git4 done 03:50:09Z is last of 22.
Neither carries a READY->done lag anywhere in this file.

Derived wave numbers (all stdlib, this run): timed READY span **590 s**
(03:12:59Z git26 -> 03:22:49Z git11), timed done span **74 s**
(03:48:52Z-03:50:06Z), span difference **-516 s**; the all-22 done span is
77 s (to git4 at 03:50:09Z). Median timed lag 2129.5 s, mean 2044.7 s, lag
range 1637-2153 s — exactly 516 s wide, the span difference itself, because
the first READY is the first done and the last READY is the last done. Lags
in done order fall with only four micro-bumps (+5 s at git49, whose READY
ties git36 at 03:13:29Z; +2 s at git39; +3 s at git41; +4 s at git48), each
where a local done gap beats the local READY gap. No READY gap exceeds
133 s (git34 -> git44) and none is a carryover gap: unlike wave252
(-3669 s headline, git43 contributing 3418 s) and wave255 (-2653 s
full-timed, git32 contributing 2587 s), this wave has no outlier to split
out — the cohort form and the timed form are the same 20 seats. git34's
1980 s is position 16 of 20 in both READY and done order, and 17 of 22 by
done overall (git37's untimed flip sits ahead of it). The mean inter-done
gap on the timed seats is 74/19 = 3.9 s.

## Findings

**F1 — READY->done is a point value here, and 90.3% of it sits before the
landed commit.** READY second (03:16:49Z, B), builder clock (03:15:26Z, M),
landed clock (03:46:37Z, M) and done second (03:49:49Z, B) are all relayed or
measured, so READY->done = 1980 s = READY->landed 1788 s (90.3%) +
landed->done 192 s (9.7%), closing exactly. Quoting the 192 s landed leg as
"the landing wait" would understate the leg 9.3x. The 83 s builder->READY
gap (E5/E11) is the supervisor's push + pytest + SEEN/READY sequence in its
code form (`burst/supervisor.py:532-538`) — the one sub-leg inside
READY->done's start that git clocks can see.

**F2 — No outlier this wave: the -516 s span difference is cohort
compression, and git34's lag is position arithmetic.** With 0 inversions in
20 timed seats, ranking timed seats by READY->done ranks them by READY time
reversed: the lag fall 2153 s -> 1637 s is the READY span (590 s) minus the
done span (74 s), identically. git34 (READY 16th, done 16th of the timed
seats) sits at 1980 s because 15 seats READY'd before it into a drain that
flipped in READY order starting 03:48:52Z. Any per-seat speed reading inside
this wave is noise under its own arithmetic — the spread to explain is the
516 s band, and the band is the span difference.

**F3 — The priced leg is now the larger leg (42.4% pre-READY), and the share
alone would misread the wave.** Filed->READY is 1455 s of the 3435 s
filing->done (E11), against 63.9% in both prior audits of this seat
(wave249's audited row: 3108 s of 4863 s; wave252's audited row: 1295 s of
2028 s, both as recorded in the wave252 payload at
`studies/git34-wave252-landing-1212.md:132`). But both legs grew against the
wave252 audit (pre-READY 1295 s -> 1455 s, READY->done 733 s -> 1980 s): the
share fell because the landing leg grew faster, not because the wait shrank.
Quoting either headline alone hides the other leg; the split *inside*
filed->READY (claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE / work) stays
NIC (E2).

**F4 — The denominator regressed (20 of 22 timed, 1 of 22 shas) and the
headline window disagrees with its own allocation lines by 2 s.** git4
relays a done second and no READY second; git37 relays a SEEN second
(03:13:18Z) with READY "per notes" — a bound (READY->done <= 2142 s), not a
lag. Only git39 relays a sha (`0e8d22e7f1be`); git34's sha chain instead
rests on the in-clone builder object (E4/E5, M) against a hub note this
clone cannot see. And the brief headline window (03:48:50Z-03:50:09Z, 79 s)
opens 2 s before the earliest allocation line (git26, 03:48:52Z): the timed
done span quoted here (74 s) and the all-22 done span (77 s) both come from
the allocation lines, so a reader recomputing from the headline alone gets
a span no allocation supports. Name the denominator and the window source,
or the arithmetic carries both defects silently.

**F5 — First-try in the bounded sense, with the strongest git form this seat
has had: 1 builder commit + 1 landed commit.** Exactly two `--all` commits
name this row (E9), the builder commit precedes READY by 83 s (E5), the
landed commit is blob-identical to it (E8), and the gate's newest-READY rule
means the landed READY is the 03:16:49Z one with SEEN fused before it and no
FIX after it in any relayed evidence (`superleader/land_gate.py:110`,
`:137`). The contrast with this seat's predecessors is form, not verdict:
wave241 needed a FIX round (`studies/git34-wave241-landing-1212.md`
chain), waves 249/252/255 relayed no FIX either. Honest grade: "builder
commits: 1, landed commits: 1, FIX rounds: none in evidence; pre-READY
interior NIC" — never bare "first-try".

**F6 — Payload spelling is clean; the gate still cannot see it (E10).** The
wave252 payload spells `t_261213025234bef7b2` at its header (line 7), branch
freeze (line 26), source table (line 260) and READY stanza (line 295),
matching both commit subjects. The gate reads hub notes, never payload text
(`superleader/land_gate.py:110` `decide()`), so this cleanliness remains seat
discipline, not a checked invariant. One grep of payload header against
branch name before READY closes it — the same habit graded in F4 of the
wave252 audit, still the cheapest hygiene in this table.

**F7 — Zero was confirmed twice, then refilled fast (E12).** Both probes read
OPEN=0 for every seat, identical (03:51:09Z, 80 s after git34's done;
03:54:02Z, 253 s after done). This fill22b row was filed 196 s after the
second probe (449 s after git34's done). The batch-plus-two-probes shape is
the same recovery unit graded in wave238, wave241, wave247, wave251 and
wave252: land the wave, confirm with two probes, refill in one ordered
batch.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or stop a misreading), **C2** replayability
(a second reader derives the same numbers from labelled clocks), **C3** cost
(5 = a habit the fleet already has), **C4** no invented data (brackets/NIC
where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference with its denominator before any wave256 lag comparison: timed -516 s on 20 of 22 seats (74 s - 590 s, flips in exact READY order, lags 1637-2153 s) and the all-22 done span 77 s — so git34's 1980 s (16th READY, 16th done of the timed seats) is position arithmetic, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY sha with the READY second on every fill brief: this wave relays a sha for 1 of 22 seats (git39) and a READY second for 20 of 22 (git4 none, git37 SEEN-only bound 2142 s) — git34's chain is saved only by its in-clone builder object, a luck the brief format should not need.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Report both legs in seconds beside any share: pre-READY fell to 42.4% (1455 s of 3435 s) from 63.9% in the last two audits of this seat while both legs grew (1295 s -> 1455 s and 733 s -> 1980 s) — a share quoted alone reads as a wait improvement that never happened.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Stamp READY->landed and landed->done as separate legs: 1788 s vs 192 s here (90.3% / 9.7% of READY->done), so the 192 s flip leg is never quoted as the whole landing wait.** | 5 | 4 | 5 | 4 | **18** |
| 5 | **Grade landing rows in the bounded form — builder commits + landed commits naming the row, "FIX rounds: none in evidence", interior NIC — and grep the payload header against the branch name before READY (clean here at 4 sites; the gate reads hub notes, never payload text).** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -516 s timed span
difference with the 20-of-22 denominator (all-22 done span 77 s, untimed
git4/git37 named) before any wave256 lag, because at an exact READY-order
flip the 2153 s -> 1637 s lag fall is arithmetic, and git34's 1980 s means
nothing until that is said.** Rule 2 lands next: the lander demonstrably
holds both seconds and shas (20 seconds and 1 sha relayed this wave, and
git34's builder object in-clone), so relaying both for all 22 is a
brief-format change, not new measurement. Rule 3 keeps the pre-READY wait
visible beside the landing headline — in seconds, because this wave's share
fell while both legs grew. Rule 4 stops the 192 s landed leg understating a
1980 s READY->done by 9.3x. Rule 5 is the cheapest hygiene in the table (one
grep before READY, four waves proven on this seat's payloads).

## Sources (dated; reference date 2026-12-13)

Age classes per brief: tool/data within 60 d of 2026-12-13, methods within
2 y, proven math any age flagged and not counted. All dated sources below
are fleet artifacts dated 2026-12-09 to 2026-12-13, in-threshold.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | this row's fill22b brief (row t_261213035718eff021, cycle256): audited row SEEN+READY 03:16:49Z, done 03:49:49Z (no sha relayed for git34; sha relayed for git39 only), 22 allocations (20 READY seconds, git4 none, git37 SEEN-only), headline window 03:48:50Z-03:50:09Z, probes 03:51:09Z/03:54:02Z OPEN=0, scoped landed >=1192 (cycle256) | 2026-12-13 | row `t_261213035718eff021` brief (hub) | Tool/data, within 60 d | E3/E4/E7/E9/E11/E12; F3, F4, F7; wave table |
| S2 | git replay this session at HEAD `1d13db1`: builder `25c35d2fc413` (parent `fead2d08ae95`, both stamps 2026-12-13T03:15:26Z, 1 file +302), landed `6cdef9bf92e7` (parent `21480f4b04c1`, both stamps 2026-12-12T22:46:37-05:00 = 2026-12-13T03:46:37Z, 1 file +302), blob `a7e4385dcc59` identical at builder/landed/HEAD, landed ancestor exit 0, builder ancestor exit 1, exactly 2 `--all` commits name the row | 2026-12-13 | `git show`/`git log --all` (this checkout) | Tool/data, within 60 d | E4/E5/E6/E8/E9/E11; F1, F5 |
| S3 | method + payload: the audited row's own landed payload — `studies/git34-wave252-landing-1212.md` (landed commit `6cdef9b`, study date 2026-12-12): header line 7, branch freeze line 26, READY stanza lines 295-298 deferring the sha to the row note, its E11 prior-wave legs quoted in F3 | 2026-12-12 | `studies/git34-wave252-landing-1212.md` lines 7, 26, 295 | Method, within 2 y | E4/E5/E10; F3, F6; form |
| S4 | method + predecessor payload: `studies/git34-wave249-landing-1212.md` (landed commit `fead2d08`, 2026-12-12): the payload the wave252 row audited, with the 63.9% pre-READY share form reused here | 2026-12-12 | `studies/git34-wave249-landing-1212.md` (commit `fead2d08`) | Method, within 2 y | E11 chain; F3 |
| S5 | method + predecessor payload: `studies/git34-wave241-landing-1212.md` (landed commit `0812e98` = 2026-12-13T01:57:16Z, study date 2026-12-13): this seat's chain two points back, FIX-round contrast form | 2026-12-13 | `studies/git34-wave241-landing-1212.md` (commit `0812e98`) | Method, within 2 y | F5 contrast; chain form |
| S6 | method: newest-cycle audit — `studies/git17-wave255-landing-1212.md` (landed commit `1d13db1`, study date 2026-12-13): carryover-split span method (-66 s cohort / -2653 s full-timed) that this wave's no-outlier reading contrasts against | 2026-12-13 | `studies/git17-wave255-landing-1212.md` | Method, within 2 y | F2; wave table denominators |
| S7 | tool: supervisor SEEN/READY writers — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): sha from `git rev-parse HEAD` at `:532`, `SEEN: pytest on the branch: ...` at `:537`, `READY ...` at `:538`, `notes_of` drops `at` `:102-105`, `STALL_S = 7*60` `:36` | 2026-12-12 | `burst/supervisor.py:36,102-105,532,537-538` | Tool/data, within 60 d | E2/E3/E4; F1 |
| S8 | tool: lander decision gate — `superleader/land_gate.py` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds at `:137`, READY sha must match branch head | 2026-12-09 | `superleader/land_gate.py:110,137` (commit `2bc5454`) | Tool/data, within 60 d | E9; F5, F6 |
| S9 | tool: study freshness checker (60 d tool / 2 y method thresholds; reference date from the file's Study date line) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | Tool/data, within 60 d | source classing; CHECK |
| S10 | method: READY-to-LANDED latency distribution study — `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10, seat git50, row t_261210235736fb4ced) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | Method, within 2 y | F1 band; two-leg form |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and ordering above, recomputed 2026-12-13 | 2026-12-13 | stdlib `datetime` (this session) | Proven math | E11/E12; wave table |

Dated tally: S1-S11 = 11 dated sources, 10 in-threshold counted toward the
>=5 (S11 proven math not counted); every tool source inside the 60-day
threshold at the 2026-12-13 reference date; no number above rests on an
invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave256-landing-1212.md`
  -> measured below on the file as committed (see CHECK output).
- Freshness: `python3 tools/study_freshness_check.py studies/git34-wave256-landing-1212.md`
  -> measured below.
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## CHECK output (filled after the run, before commit)

Measured this run on this tree (2026-12-13T04:05:09Z wall-clock freeze):

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-wave256-landing-1212.md` -> `32`
  on the committed file (>=5, Done-when 1; restated after this section was filled).
- `python3 tools/study_freshness_check.py studies/git34-wave256-landing-1212.md`
  -> `studies/git34-wave256-landing-1212.md: dated=28 oldest=2026-12-09 reference=2026-12-13`, exit 0.
- `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 119.39s (0:01:59)`, exit 0.

## READY

READY: branch `burst/t_261213035718eff021`; sha
`94bdb5b87f83997ce7ee77071456e5130bb690bc` — the commit that first added this
file alone (one file added; pre-existing `opencode.json` harness edit left
uncommitted and unstaged). CHECK output: brief CHECK **32** (>= 5 required);
freshness exit 0, dated=28, no STALE line; full suite **5093 passed,
4 skipped, 312 xfailed** (exit 0) — full text in the CHECK output section
above, per Done-when 3. This second commit restates that sha with the
measured outputs. Audited row's builder commit `25c35d2fc413` and landed
commit `6cdef9bf92e71ea7f5c8a225822c97100eca20f7` (git-measured, blob-equal).

## FILES

- studies/git34-wave256-landing-1212.md (new; the only file this row adds).
  The `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit (`git diff --stat` measured 2026-12-13:
  1 file, 1 insertion, 1 deletion), left uncommitted and never staged.
