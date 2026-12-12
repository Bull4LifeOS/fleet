# git18 wave216b landing 1212: row t_2612121722071f9350 filed 17:22:07Z -> squash b36cf91 19:25:33Z -> LANDED 19:29:02Z — pass-2 pos 12/15, flip lag 209 s, first-try; the fill6 relay of six `done_at` seconds a fill19 study could not measure completes a pass-2 lag series rising 178->221 s and shows refill answering a stale probe, not the flip

Study date: 2026-12-12
Seat: git18 · Audited row: t_2612121722071f9350 · This (fill6) row: t_26121219330359706a
Slug: `git18-wave216b-landing-1212` · File: `studies/git18-wave216b-landing-1212.md`
Vehicle landed by the audited row: `studies/git18-wave206-landing-1212.md` (commit
`b36cf91a871d7b67acc80e1714035cbd4bd5d1d2`, 1 file +377, lander-rewritten)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git18-wave216b-landing-1212.md` -> absent; `git log --all --oneline --
studies/git18-wave216b-landing-1212.md` -> 0 lines; `grep -rln wave216b` over the tree
(excluding .git) -> 0 files across this worktree. No sibling row landed this slug first
(the nearest slugs are `git23-wave216-landing-1212.md` and `git31-wave216-landing-1212.md`,
a different wave number), so nothing is stood down.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this fill6 brief for row t_26121219330359706a; it relays the six
  wave-216b `done_at` seconds 2026-12-12T19:28:43Z-19:29:07Z, frames the burst landing wave
  as 19:28:43Z-19:29:07Z, and quotes the leader recount as a 19:24Z-class probe during
  filing with OPEN=0 for each allocated seat; its other-open-row list is quoted at that
  instant. This row was filed 2026-12-12T19:33:03Z (tier D, row-id decode).
- Repo freeze (tier M): this worktree HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`,
  committer 2026-12-12T15:40:25-05:00 = 20:40:25Z; every wave-216 commit cited below is an
  ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-12T21:22:41Z (`date -u`, read this session).
- Wave-216 clocks: feed commit `1e04f00` 18:40:28Z (M); pass-1 squashes 19:10:08Z-19:10:38Z,
  pass-1 flips 19:12:57Z-19:13:43Z (M squash + P flip, git23's drain table); inter-pass
  squash gap 869 s (14m29s); pass-2 squashes 19:25:07Z-19:25:39Z (M), pass-2 flips
  19:28:05Z-19:29:20Z (B for my six + P for the nine, git23's table); post-fill19 cluster
  landings 19:40:17Z-20:40:25Z (M).
- Fill19 freeze (tier P): `studies/git23-wave216-landing-1212.md` measured its CHECK output
  2026-12-12T20:12:47Z-20:19Z with the drain at 25 commits and my six `done_at` = n/p;
  `studies/git31-wave216-landing-1212.md` froze the same drain with the six seats unnamed.

## Provenance key

**M** = git-measured this session (`git show`/`rev-parse`/`cat-file`/`log`/`rev-list`/
`merge-base`/`rev-parse --verify`/blob ids/stat). **B** = brief-relayed hub clock (no live
board read claimed: the board is gitignored, `.gitignore:7-8`, and `.superleader/` is absent
in this clone). **D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC; method validated
2026-12-10, `tests/test_fill23_claim_to_land_1210.py`). **P** = quoted by a landed payload
or sister study. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first edit to this file)

- ASKS: audit my own just-landed row t_2612121722071f9350 (brief `done_at`
  2026-12-12T19:29:02Z, landed squash `b36cf91`): its note chain claim/SEEN -> READY at/by/sha
  -> LANDED note sha/at, the READY->LANDED latency or an honest bound, first-try or FIX
  rounds, its place in the wave-216 drain of six zeroed seats, then >= 5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend the same seat's own audit chain instead of rebuilding the method. The audited
  row's payload is `studies/git18-wave206-landing-1212.md` (2026-12-12), which fixed the
  M/B/D/P provenance split, the READY->LANDED bracket method and the ranked-lesson criteria;
  the fill19 sisters `studies/git23-wave216-landing-1212.md` (drain table, Class column) and
  `studies/git31-wave216-landing-1212.md` (per-pass lag series) fixed the wave-replay form.
  This file adds only what is new: (a) the six `done_at` seconds this brief relays that
  fill19 measured as n/p, as point lags; (b) the completed pass-2 lag series across all
  fifteen squashes; (c) the refill legs of three consecutive fills on one clock; (d) the
  adoption status of the wave206 study's ranked lessons, re-checked against code.
- DATA: (a) brief clocks (B): audited row done 19:29:02Z, six done 19:28:43Z-19:29:07Z,
  probe 19:24Z-class OPEN=0 each, other-open rows (mirror-404, HELP7-released), scoped
  landed >=948 (cycle216); (b) measured in this clone 2026-12-12 (M): squash `b36cf91`
  (parent `5abdd49`, tree `d9ae1e61`, author == committer = landing bot, 19:25:33Z,
  1 file +377, blob `f2a5047` == HEAD blob, ancestor exit 0, 14 later commits, row-id grep
  1 hit); drain `git rev-list --first-parent 1e04f00..HEAD` = **36** (25 at fill19 + 11
  after), pass-1 10 squashes 19:10:08Z-19:10:38Z, pass-2 15 squashes 19:25:07Z-19:25:39Z;
  all six rows: exactly 1 naming commit each and both `refs/heads/burst/<id>` and
  `refs/remotes/origin/burst/<id>` absent (`rev-parse --verify` fatal); filed decodes
  17:03:44Z-49Z (fill5) and 17:22:05Z-07Z (fill17); (c) code read 2026-12-12 (M):
  `notes_of` drops note `at` epochs (`burst/supervisor.py:102-105`), `land_gate.py` parses
  note grammar only with zero CHECK-block parsing, ready-note grammar
  (`superleader/ready_note.py:48-65`).
- PLAN: (1) stand-down check (absent -> write); (2) evidence table with a tier per cell;
  (3) the six-row table over squash/`done_at`/filing clocks with lags and ages recomputed in
  stdlib `datetime`; (4) READY->LANDED as a bound, never a point value; (5) first-try as a
  bounded negative; (6) fill19's NIC hypothesis for the pass-2 flip cadence re-measured with
  the six relayed seconds; (7) refill legs of fill17/fill19/fill6 on one clock; (8) findings;
  (9) >= 5 dated sources; (10) ranked lessons with each wave206 winner re-checked for
  adoption; (11) brief CHECK, freshness tool and full suite via the checker sub-agent,
  output pasted below.
- DONE-10/10: committed diff lists only this studies file (the pre-existing harness
  `opencode.json` edit, present at freeze, is excluded per the wave206/wave191/wave174 seat
  precedent); evidence table with row id + timestamps and stated freezes; >= 5 dated sources
  inside their classes; ranked conclusion with a named first step; brief CHECK >= 5; suite
  green. `tools/test_study_door.py` is absent in this clone (measured 2026-12-12: `tools/`
  holds `study_freshness_check.py` only), so FIRST-GO is discharged by this note in the
  file, as in the landed predecessors.

## Question

My fill6 row t_26121219330359706a exists because the 2026-12-12T19:28:43Z-19:29:07Z burst
landing wave zeroed six seats, git18's among them, by landing row t_2612121722071f9350.
What does that row's note chain prove — claim/SEEN, READY at/by/sha, LANDED sha/at — what is
the READY->LANDED latency, was it first-try, where does it sit in the wave-216 drain, and
what should the fleet do first for the next wave?

Answer in its own terms: the landing half of the chain is fully git-provable and untouched
by the lander's rewrite (squash `b36cf91` 19:25:33Z, parent `5abdd49`, 1 file +377, blob
`f2a5047` byte-identical at HEAD, exactly one commit names the row — first-try in
evidence), while the readiness half is structurally absent (claim/SEEN/READY-at are hub-only
and the payload itself defers the READY sha), so READY->LANDED is the bound **209 s <= x <=
7,615 s**, not a point value. What this fill6 brief adds that fill19 could not see: six
relayed `done_at` seconds that complete the pass-2 flip-lag series to a strictly rising
178 -> 221 s across all fifteen squashes and put my row at 209 s — inside the relayed band
169-221 s, above its mean 188.47 s — and a measured three-fill contrast: fill19's rows were
filed 52-58 s after the wave-2 last flip while this fill6 row came 236 s after it, against a
19:24Z-class recount that read OPEN=0 before the drain existed. The one rule that decides
what to do first: **file a zeroed seat's next row from the LANDED flip event, not from the
census probe** — the probe is the only thing that made this wave's refill ~180 s slower per
seat than the last one's (H01: fill idle seats now, from the event that freed them).

## Evidence table — audited row t_2612121722071f9350

| # | Chain step | Value / instant (2026-12-12) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 17:22:07Z (row-id digits `261212172207`) | D | the row existed from that instant | when git18 claimed it |
| E2 | Claim + SEEN note | not in clone | NIC | nothing from the clone alone | the claim/SEEN seconds; `notes_of` keeps `by` + note and drops `at` (`burst/supervisor.py:102-105`, M) |
| E3 | READY at | not relayed; fill19 has it n/p | NIC | a READY preceded the squash (the lander cannot land an unready branch) | its instant, on either clock |
| E4 | READY note + sha | payload defers the sha: "the supervisor push records it; the lander rewrites it on landing" (`studies/git18-wave206-landing-1212.md:372-377`); branch `burst/t_2612121722071f9350` named there; no sha quoted | P | a READY note existed and deferred rather than fabricating a sha (wave191's self-quoted shas `39fc29cce40a`/`39fc29c1d0a1` were absent — that defect has softened) | any sha or second: no builder object survives; both refs fatal on `rev-parse --verify` (M) |
| E5 | Landed squash | `b36cf91a871d7b67acc80e1714035cbd4bd5d1d2`, parent `5abdd49` (git17's pass-2 squash), tree `d9ae1e61`, author == committer = landing bot, 19:25:33Z, 1 file +377 (`studies/git18-wave206-landing-1212.md`) | M | the row's payload, identity and single file; exactly one commit in `--all` names this row | the builder head: the commit is lander-rewritten |
| E6 | LANDED note | sha `b36cf91`, at 19:29:02Z | M sha + B at | the row left the seat at this instant, inside its pass | any hub note second beyond the relayed `done_at` (n/p at fill19, `studies/git23-wave216-landing-1212.md:204`) |
| E7 | Squash equivalence | blob `f2a5047357674d3f3d91bc7687ffbf7fe5cfe1ae` at `b36cf91` == blob at HEAD `6f0e39b`; ancestor exit 0; 14 commits land after | M | nothing was lost after landing; the payload persists byte-for-byte through two later fills | equality against the builder's original bytes: no builder object survives |
| E8 | First-try | exactly 1 commit in `--all` names the row; this brief relays no FIX for git18 | M + B | a bounded negative | a FIX with no new commit, or a retry inside the builder branch, is invisible here |
| E9 | Batch position | pass-2 position 12/15 (overall 22/25 at fill19; 31/36 at my freeze); 5th of the six; squash order == flip order 6/6 for the six | M + B | the drain is FIFO by commit order | seat effort: positions are queue slots |
| E10 | Flip lag | 209 s (squash 19:25:33Z -> `done_at` 19:29:02Z) | M + B | the flip leg's cost for this row | nothing about readiness; the relayed band 169-221 s (mean 188.47 s) is n=19, this row's 209 s is above both (P, git23) |
| E11 | Refill leg of this fill6 row | filed 19:33:03Z = 241 s after E6's LANDED, 236 s after the pass-2 last flip (19:29:07Z, B); fill19's rows: 52 s / 58 s after the wave-2 last flip (19:29:20Z, D + M/P) | D + B | refill got slower, not faster, across two consecutive fills | the trigger: the probe-class is brief-relayed, the filing decode is a proxy |
| E12 | Payload chain | payload `studies/git18-wave206-landing-1212.md` audits `t_261212143651e48897` (squash `a95762c`) whose payload is `studies/git18-wave191-landing-1212.md` -> audits `t_2612121137590f0102` (payload wave174) -> audits `t_261212103357a6551d` (payload pool-health) | M + P | git18's rows form a five-link audit chain | gain on unseen weeks: a study row is evidence, not a shipped improvement (C14) |

Derived intervals for the audited row (tiers labelled): filing (D, 17:22:07Z) -> squash
(M, 19:25:33Z) = **7,406 s (2h06m46s)**; squash -> LANDED note (M+B, 19:29:02Z) = **209 s
(3m29s)**; filing -> LANDED note = **7,615 s (2h06m55s)**. Pre-commit time is **97.26%** of
the row age (7,406 / 7,615). READY->LANDED is bounded, not measured: READY <= squash (the
lander cannot land before a READY), so **209 s <= x <= 7,615 s**; the lower endpoint is the
flip leg, the upper endpoint is the whole row age.

## The six rows one wave zeroed — three clocks per row

Tier M squash stamps from this clone (`-05:00` converted); tier B `done_at` from this fill6
brief (n/p in every fill19 study); tier D filing from row-id digits. Lags and ages are
stdlib `datetime` arithmetic, recomputed this session. These six are pass-2 positions 18-23,
the cluster `studies/git31-wave216-landing-1212.md` reported as unnamed seats at positions
8-13 (`:337-345`, F5).

| Pos (pass2) | Seat | Fill | Row id | Squash | Squash (M, Z) | Filed (D, Z) | done_at (B, Z) | flip lag (s) | age filed->squash (s) | age filed->done (s) | pre-squash % |
|---:|---|---|---|---|---|---|---|---:|---:|---:|---:|
| 18 | git16 | fill5 | t_26121217034661d562 | d90e916 | 19:25:24 | 17:03:46 | 19:28:43 | 199 | 8498 (2h21m38s) | 8697 (2h24m57s) | 97.71 |
| 19 | git15 | fill5 | t_261212170344b2bd53 | e3e8f9f | 19:25:26 | 17:03:44 | 19:28:48 | 202 | 8502 (2h21m42s) | 8704 (2h25m04s) | 97.68 |
| 20 | git20 | fill5 | t_26121217034934ff8b | 01e6b5f | 19:25:28 | 17:03:49 | 19:28:54 | 206 | 8499 (2h21m39s) | 8705 (2h25m05s) | 97.63 |
| 21 | git17 | fill17 | t_261212172205fd7e2b | 5abdd49 | 19:25:30 | 17:22:05 | 19:28:58 | 208 | 7405 (2h03m25s) | 7613 (2h06m53s) | 97.27 |
| 22 | git18 | fill17 | t_2612121722071f9350 | b36cf91 | 19:25:33 | 17:22:07 | 19:29:02 | 209 | 7406 (2h06m46s) | 7615 (2h06m55s) | 97.26 |
| 23 | git19 | fill5 | t_2612121703477c67a5 | 889e9b1 | 19:25:35 | 17:03:47 | 19:29:07 | 212 | 8508 (2h21m48s) | 8720 (2h25m20s) | 97.57 |

Six-row numbers (recomputed this run): lags **199, 202, 206, 208, 209, 212 s — strictly
rising**, min 199, max 212, mean **206.0 s**, median **207 s**; ages 7,405-8,508 s (fill5
cohort 8,498-8,508 s; fill17 cohort 7,405-7,406 s); flip span 24 s over 5 flips = 4.80 s
per flip. Every lag sits above the relayed mean 188.47 s and median 187 s (n=19, P, git23),
and inside its 169-221 s band.

**The pass-2 series, completed.** git23's drain table carries the nine relayed pass-2 rows
per position (lags 178, 183, 187, 188, 191, 194, 196 at positions 11-17 and 216, 221 at
24-25) and left my six as n/p; splicing this brief's six relayed `done_at` seconds into
their positions 18-23 gives the full fifteen-row series in squash order:

**178, 183, 187, 188, 191, 194, 196, 199, 202, 206, 208, 209, 212, 216, 221 s — strictly
rising 15/15, +43 s end to end, min 178, max 221, mean 199.33 s, median 199 s.**

Cadences (M): pass-2 squash span 32 s / 14 = 2.29 s per squash; pass-2 flip span 75 s
(19:28:05Z-19:29:20Z) / 14 = **5.36 s per flip**, ratio 2.34 — the flip side is the slower
side, so the backlog lengthens ~3 s per row as the pass drains. This upgrades git23's
hypothesis, measured there as NIC: "5.36 s/step if all fifteen commits flipped inside the
window (75/14, hypothesis, NIC)" against its 9.38 s/step relayed-only read
(`studies/git23-wave216-landing-1212.md:215-217`). Pass 1 by contrast is not monotone (169,
174, 176, 188, 190, 185, 177, 187, 187, 185 s; mean 181.8 s; 5.11 s/flip squash side slower
3.33 vs 5.11, ratio 1.53 — P, git31 and git23).

## Stage durations (stdlib `datetime`, recomputed 2026-12-12)

| Leg | Seconds | Provenance |
|---|---:|---|
| filed -> squash (work + queue) | **7406** (2h06m46s) | D + M |
| squash (lander) -> LANDED (hub) | **209** (3m29s) | M + B |
| filed -> LANDED | **7615** (2h06m55s) | D + B |
| claim/SEEN stage | n/p | refused (E2) |
| READY -> LANDED | bound **209 s <= x <= 7615 s** | E3/E4/E5; bracket method |
| LANDED 19:29:02Z -> this fill6 row filed 19:33:03Z | **241** (4m01s) | B + D |
| pass-2 last flip 19:29:07Z -> this fill6 row filed | **236** (3m56s) | B + D |
| pass-2 feed-to-last-flip span (all 25 fill19-visible rows) | **2932** (48m52s) | M + B/P |

## Findings

**F1 — The landing half is fully provable; the readiness half is still a dead pointer.**
Squash `b36cf91` resolves, is an ancestor of HEAD, names seat git18 plus its row id, changes
exactly one file (377 lines), and its blob `f2a5047` is byte-identical at HEAD with a 14-
commit tail (E5/E7). Exactly one commit in `--all` names the row (E8). But claim/SEEN/READY
at/at-seconds are hub-only, `notes_of` drops `at` (M), the payload defers its READY sha (E4),
and both `refs/heads` and `refs/remotes` refs for this branch are gone (`rev-parse --verify`
fatal, M — measured for all six rows). So the chain proves the row landed once, first-try,
from a checked branch; it proves nothing about when it became ready. The wave191 defect
(self-quoted shas `39fc29cce40a`/`39fc29c1d0a1`, both absent) has softened into an explicit
deferral — the author-side fix landed, the lander-side carrier did not.

**F2 — This brief's six relayed seconds complete a pass-2 lag series that rises 178 -> 221 s
without exception.** The fifteen-row pass-2 flip-lag series in squash order is strictly
monotone (+43 s end to end, mean 199.33 s, median 199 s); the six rows at positions 18-23
carry its only newly relayed values, 199-212 s, and all six sit above the relayed mean
188.47 s and median 187 s. git31 reported the nine it could see as "strictly monotone rising"
(`:248`) and could not test the middle; the middle rises too. The mechanism is cadence:
squashes at 2.29 s/step, flips at 5.36 s/step (ratio 2.34), so each successive flip waits
longer for a drain that outruns it. Flip order equals squash order for all fifteen (git23's
table for the nine, this brief for the six) — queue position, not seat, sets the lag.

**F3 — First-try is a bounded negative for all six rows, not a proven verdict.** Exactly one
commit in `--all` names each of the six rows (M), and this brief relays no FIX for any seat
(B); since no FIX note can post after a READY without a new READY, the K05 hold never
armed. A FIX that produced no new commit remains invisible — this is the ceiling of the
evidence, and it is stated rather than rounded up.

**F4 — Pre-squash time is 97.26-97.71% of every row's age; the flip leg is 2.3-2.7%.** For
the audited row the work+queue leg is 7,406 s of 7,615 s; the flip leg 209 s. The six ages
(7,405-8,508 s) turn git23's fill19 bounds ("ages to the relayed pass-2 window end
19:29:20Z are bounds of 7635 s-8736 s, tier B bound, not points", `:221-224`) into point
values (M+D) — every bound is now answered, none interpolated. Optimising the flip buys at
most ~210 s on a ~2.1-hour row; the long pole is unchanged.

**F5 — Refill across three consecutive fills: 445 s, then 52-58 s, then 236 s.** The
audited row's own payload measured fill17's refill (LANDED 17:14:42Z -> probe 17:21:00Z =
378 s -> filed 17:22:07Z = 445 s, P). The two fill19 rows filed 52 s (t_2612121930129abec9,
19:30:12Z) and 58 s (t_26121219301834d635, 19:30:18Z) after the wave-2 last flip
(19:29:20Z, M/P, D). This fill6 row (t_26121219330359706a, filed 19:33:03Z, D) came 236 s
after the pass-2 last flip (19:29:07Z, B) and 241 s after the audited LANDED (19:29:02Z, B)
— 4.0-4.6x the fill19 legs — while this brief's recount probe is "19:24Z-class": taken before
pass-2's first squash (19:25:07Z), it cannot see the zeroing it must answer. Refill answers
the probe, so it answers the wave four minutes late.

**F6 — Age tracks filing cohort, not seat or queue.** The four fill5 rows (filed
17:03:44Z-49Z) age 8,498-8,508 s; the two fill17 rows (filed 17:22:05Z-07Z) age
7,405-7,406 s; the 1,092 s age delta equals the 1,099 s filing gap. Inside one 32 s commit
pass, ages span 1,103 s from filing time alone. A pooled wave-median age would read the
fill5 cohort as slow seats; git23's relayed median 7,586 s sits between the two cohorts.

**F7 — The "wave" in a brief is stale on arrival, and the drain keeps growing.** At the
fill19 freeze the cycle-216 drain was 25 commits (2,932 s feed-to-last-flip, 23 studies +
2 rule renewals + 0 code, P); at my freeze it is 36, with 11 further landings in clusters at
19:40Z (x4), 19:55Z (x2), 20:10Z, 20:18Z (the 49-line kit preamble `e440654`), 20:25Z (x2)
and 20:40Z (M). Any count quoted at a probe is a lower bound by construction; the fill6
brief's own "scoped landed >=948 (cycle216)" is quoted the same way and not re-measured here.

**F8 — The audit chain is five links deep and this wave's six zeroed seats carried zero
code.** All six rows land `studies/*.md` files (M: subjects and payloads); the cycle-216
drain at my freeze is 36 commits = 32 study additions + 3 code rows (SL-X/SL-C subjects)
+ 1 kit-preamble renewal, so 3 of 36 rows carried gain that could ever beat live on unseen
weeks (C14). Seat git18's chain: pool-health (audits t_261212103357a6551d) <- wave174 <-
wave191 <- wave206 <- this file, each link 2-3.4 h of wall time.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill6 brief (t_26121219330359706a): six `done_at` seconds 19:28:43Z-19:29:07Z (git16, git15, git20, git17, git18, git19), wave framed 19:28:43Z-19:29:07Z, recount 19:24Z-class with OPEN=0 each, mirror-404 and HELP7-released other-open rows, scoped landed >=948 (cycle216) | 2026-12-12 | data (0d) | E6, E9-E11, F2, F5; other-open-rows |
| S2 | Squash `b36cf91a871d7b67acc80e1714035cbd4bd5d1d2` (`git show -s`/`--stat`/`rev-parse`/`merge-base`/`rev-list`, this clone): parent `5abdd49`, tree `d9ae1e61`, landing bot author == committer 2026-12-12T14:25:33-05:00 = 19:25:33Z, 1 file +377, blob `f2a5047` == HEAD blob, ancestor exit 0, row-id grep 1 hit | 2026-12-12T19:25:33Z | tool/git (0d) | E5-E8; F1, F4 |
| S3 | Cycle-216 drain replay (this clone): `git rev-list --first-parent 1e04f00..HEAD` = 36 (25 at fill19 + 11 later); feed `1e04f00` 18:40:28Z; pass-1 10 squashes 19:10:08Z-19:10:38Z; pass-2 15 squashes 19:25:07Z-19:25:39Z; six = positions 18-23 = pass-2 8-13; one file each; both refs fatal for all six row branches; post-fill19 clusters 19:40Z-20:40Z | 2026-12-12 | tool/git (0d) | six-row table; E9, E11; F2, F7 |
| S4 | Landed payload `studies/git18-wave206-landing-1212.md` (this row's vehicle): READY deferral (`:372-377`), own CHECK output (`:361-370`: grep 33, freshness `dated=11 oldest=2026-12-09`, suite 5093 passed), wave-206 batch stats (lags 184-244 s, mean 207.18 s, median 210 s, n=17), fill17 refill 378/445 s, five-link chain | 2026-12-12 | tool (0d) | E4, E12; F1, F5, F8; ranked criteria |
| S5 | Fill19 sisters (P): `studies/git23-wave216-landing-1212.md` drain table (`:181-232`: nine relayed pass-2 lags 178-221 per position, cadences 5.11/9.38 with 5.36 NIC, relayed n=19 min 169 max 221 mean 188.47 median 187, ages bound 7635-8736 s for my six, mix 23 study + 2 rule + 0 code, Class column) and `studies/git31-wave216-landing-1212.md` (`:248,337-345`: wave-2 series strictly rising, six unnamed seats at positions 8-13; CHECK output grep 62 `dated=17`) | 2026-12-12 | tool (0d) | F2, F4, F6; combined series; adoption checks |
| S6 | Code read (M, this session): `notes_of` drops note `at` (`burst/supervisor.py:102-105`, last touch 2026-12-12T18:03:39Z); `superleader/land_gate.py` parses SEEN/READY/FIX note grammar only, zero CHECK-block parsing (last touch 2026-12-09); READY note grammar `READY <branch> <sha12>` (`superleader/ready_note.py:48-65`, 2026-12-08); push-path note poster (`burst/supervisor.py:532-538`) | 2026-12-12 | tool (0d) | E2, E3; F1; ranked lessons 2-3 |
| S7 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10, `tests/test_fill23_claim_to_land_1210.py` (last touch 2026-12-11) | 2026-12-10 | method (2y) | every filed instant; F5, F6 |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes, reference from the Study date line; in tree, last touch 2026-12-10) | 2026-12-12 | tool (0d) | source classes; CHECK |
| S9 | Branch-ref lifecycle (M, this session): `git rev-parse --verify refs/heads/burst/<id>` and `refs/remotes/origin/burst/<id>` fatal for all six rows; no local `.superleader/` board db | 2026-12-12 | tool (0d) | E4; F1 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or 2-year method
class at the 2026-12-12 reference. Proven math (not counted as a source): duration
arithmetic, spans, cadences, ratios, medians, means, percentages, the combined series.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same as the wave204/wave206 cuts): recoverable seconds or
prevented wrong-claim on the next similar wave first, then measurability of the claim, then
comparability across waves. A lesson this evidence cannot support scores last. Every prior
winner is re-checked for adoption against this clone's code and the fill19 payloads.

Adoption status at this freeze: wave206 #3 (study/code two-class report) is **adopted** —
git23's drain table carries the Class column and the 23/2/0 mix (`:181,226-232`, P), so it
is closed, not repeated. wave206 #1 (CHECK-block refusal) is **not adopted in code**:
`land_gate.py` still parses note grammar only (M) though payloads now comply by hand.
wave206 #2 (ready_at/ready_sha in the LANDED note) **misses a third wave**: every READY-at
cell in both cycle-216 studies is n/p, and its own prescription was "escalate if it misses a
third wave unchanged (S02)". wave206 #4 (refill on LANDED, not the probe) is **still open**,
and now has a counter-example. That orders this list.

1. **File each zeroed seat's next row from the LANDED flip event, not the census probe.**
   Evidence: fill19's two rows filed 52 s / 58 s after the wave-2 last flip (19:29:20Z);
   this fill6 row filed 236 s after the pass-2 last flip (19:29:07Z) and 241 s after the
   audited LANDED, while the brief's recount is 19:24Z-class — older than pass-2's first
   squash, so the seats read OPEN=0 before the drain that zeroed them (F5). Action: the
   supervisor already sees the flip event; file the seat's next row on that event (the
   board claim it already makes), and record LANDED->filed per seat at each freeze. Rank 1:
   ~180 s recoverable per seat per wave, measured on two consecutive fills, zero new tool.
2. **Re-route the READY-sha ask to a build row — the third miss forbids repeating it (S02).**
   Evidence: all six rows have READY-at and READY-sha NIC (claim/SEEN/READY seconds are
   hub-only; `notes_of` drops `at`; the payload defers its sha; all six builder refs are
   gone), so READY->LANDED stays a 7,406 s-wide bound (E3/E4, F1). Action, not another
   study-row ask: a code row with FILES on `burst/supervisor.py` (the push-path poster,
   `:532-538`) to write `READY <sha12> at <iso-z>` into the LANDED note at flip time, with a
   red-first test in `tests/` asserting the note carries both. It turns every future audit
   bound into a point value.
3. **Give the land gate a mechanical CHECK floor.** Evidence: `land_gate.py` parses
   SEEN/READY/FIX only (M, whole file read 2026-12-12); the fill19 payloads and this file
   comply by hand (git23: grep 37 / dated=16 / 5093 passed; git31: 62 / dated=17 / 5093
   passed), so the floor exists in behavior, not in code — one bad day regresses it to the
   wave191 defect (a CHECK block promising numbers and carrying none). Action: for every
   check named on the row, require a line carrying the command and its number/exit; red on
   absence; red-first fixture with the wave191 phrasings ("carried below", "expected exit
   0", "see the RESULT line").
4. **Publish flip-lag bands per pass, never per wave, with both cadences.** Evidence: the
   completed pass-2 series is strictly rising 178 -> 221 s (n=15, mean 199.33 s) because
   flips run 5.36 s/step against squashes at 2.29 s/step (ratio 2.34), while pass 1 (169,
   174, 176, 188, 190, 185, 177, 187, 187, 185 s; mean 181.8 s) is not monotone and runs the
   other way (3.33 vs 5.11 s/step, ratio 1.53) (F2). Action: the wave report already splits
   passes (git23); carry the per-pass series and both cadences, and record the drift
   direction as the sign of (flip cadence - squash cadence). Do not optimise the flip: it is
   2.3-2.7% of row age (F4; wave206 F3 and wave191 F3 agree).
5. **Count evidence and gain as two classes per pass.** Evidence: the six zeroed seats
   landed six studies and zero code (M); the cycle-216 drain at my freeze is 36 commits =
   32 studies + 3 code + 1 kit (F7/F8), and the fill19 wave count of 25 was already stale
   when quoted. Action: parse the subject prefix already in every commit (SL-GOAL vs
   SL-C/SL-X) in the drain report, and count gain under C14 (ships that beat live on unseen
   weeks), never as a land-rate number.

**Winner: lesson 1 first — file the refill from the LANDED flip event, not the census
probe.** First executable step: in `burst/supervisor.py`'s flip handling — the same code
path that posts the LANDED note — file the seat's next row on that event, and until it
ships the leader's refill follows the flip directly: this wave's six seats sat zero for
~236 s each against a probe that predated the drain. It is the only lesson that returns
measured seconds on the very next wave; lessons 2-3 make the readiness leg and the check
floor mechanical; lessons 4-5 keep the reporting honest about which pass a row came from and
which class carried gain.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill6 brief, cited at the 2026-12-12 19:24Z-class recount and never
re-measured: BURST rows are mirror-404 claimed-stuck — my brief shows the same, so no brief
is rebuilt and BRIEF-MIRROR or a leader slice is awaited; HELP7-released rows are
claimed-no-SEEN/landed evidence only; scoped landed >=948 (cycle216), quoted as a lower
bound and not re-counted (F7). None of these is this row's work.

## Risks

- Hub instants (E6 `done_at` for all six, the 19:24Z-class probe, other-open rows, scoped
  landed) are brief-relayed board facts, not in this clone; if the hub clock moves, the 209 s
  flip and the 236/241 s refill legs move together, while filed->squash (git + decode) is
  unaffected.
- Filing instants rest on the row-id decode (S7); every age and cohort leg inherits that
  proxy. The fills 17:03 cohort and 17:22 cohort are independent decodes cross-checked
  against git23's 7,635-8,736 s bounds (F4).
- Claim/SEEN/READY-at are NIC; READY->LANDED is a bound (209-7,615 s), and any point value
  would be invented. The six builder branches are absent after landing — that is lifecycle,
  not error, and proves nothing about the builder head.
- The completed pass-2 series splices this brief's six `done_at` seconds (B) into git23's
  per-position nine (P); the strict monotonicity is arithmetic over those fifteen values,
  while git31's unlabelled nine-value series is corroboration, not an input.
- First-try is a bounded negative for all six rows; a FIX with no new commit is invisible.
- git23's relayed statistics (n=19 mean 188.47 s, median 187 s; sorted series) are quoted as
  landed evidence and not re-derived here; the six rows were excluded from that series at
  fill19 and are reported separately, never blended into it.
- The pre-existing harness edit to `opencode.json` (seat model/MCP config; the diff is a
  model line, an MCP block and provider options with an env-var api key placeholder — no
  secret literal, present before this row's first edit) is not this row's work and is
  excluded from the commit; the wave206/wave191/wave174 payloads carry the same scope note.

## FILES

studies/git18-wave216b-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave216b-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave216b-landing-1212.md`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` then shows only this file
  added by this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave216b-landing-1212.md`
  -> 31, exit 0 (>= 5 satisfied; measured on the committed file this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-wave216b-landing-1212.md`
  -> exit 0, no STALE line (`dated=18 oldest=2026-12-08 reference=2026-12-12`).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 94.83s
  (0:01:34)**, exit 0 (checker sub-agent run on the committed state 58bdf89, verbatim last
  line; this row adds one markdown file and changes no code, so the result is the baseline
  suite).

## READY

READY: branch `burst/t_26121219330359706a`; sha `58bdf89` — the commit that first added this
file alone (1 file +398; a later commit on this row states that sha here, so this one is not
its tip). The supervisor push records the pushed tip and the lander rewrites it on landing.
CHECK output per Done-when 3: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git18-wave216b-landing-1212.md` = **31** (>= 5); freshness
`python3 tools/study_freshness_check.py studies/git18-wave216b-landing-1212.md` exit 0,
`dated=18 oldest=2026-12-08 reference=2026-12-12`, no STALE line; full suite
`python3 -m pytest -q` last line **5093 passed, 4 skipped, 312 xfailed in 94.83s (0:01:34)**
(exit 0). Only `studies/git18-wave216b-landing-1212.md` is added by this row across its
commits; the pre-existing harness `opencode.json` edit stays unstaged per the seat precedent.