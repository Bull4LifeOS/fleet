git39 wave279b landing audit: filed 06:54:52Z (D) -> no per-seat READY second relayed in this wave (NIC for claim/mirror/SEEN/READY) -> squash 6c588813 09:12:07Z (M) -> done 09:15:55Z (B); position 17 of 24 by squash and by flip; squash->done 228 s, which refutes the "constant 226 s / zero-width band" claim in `studies/git42-wave279b-landing-1213.md`; READY->LANDED bracket 228-8463 s; first-try bounded negative 24/24; the wait is set by fill vintage, not by seat

Study date: 2026-12-13
Seat: git39 · This (fill19d) row: `t_2612130919415ca884` (row-id decode filed 2026-12-13T09:19:41Z) · Subject row: `t_261213065452ff1075` (SL-GOAL fill15b, cycle268 replacement; decode filed 2026-12-13T06:54:52Z; hub done 2026-12-13T09:15:55Z per this row's brief allocation) · Subject's landed vehicle: `studies/git39-wave268-landing-1212.md`, squash `6c5888132554ffb6ae9e98b7a03f2de2bdadae0c` (1 file +185 -0)
Slug: `git39-wave279b-landing-1213.md` · File: `studies/git39-wave279b-landing-1213.md` (new; the only file this row adds)

## Stand-down (Done-when 0, measured 2026-12-13 this run, before the first content edit)

Red first: `test -e studies/git39-wave279b-landing-1213.md` -> absent (exit 1), and the
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the absent file exits 2. No
row landed this slug first: `git log --all -- studies/git39-wave279b-landing-1213.md`
= 0 lines and `git log --all --grep=git39-wave279b --oneline` = 0 lines (measured this
run); the seat's prior `-1213` files do not exist either, so no slug is reused within
this seat. Nothing is stood down and this file is written. `git status --porcelain` at
first freeze showed one pre-existing unstaged harness edit (`M opencode.json`, the
runtime model/provider config this session was started with, not this row's work); it
is excluded from the commit, as in every sibling study at this seat.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19d brief (cycle279b replacements); the lander
  swept the remaining READY rows 09:14-09:16Z on 2026-12-13, zeroing twenty-four seats
  (leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z stable zero-set: OPEN=0 each, open
  total 26-27); restores open >=50 and every-seat >=1. Burst fully recovered: 18 READY
  converted at 08:48Z (incl git8 SL-PLAN), lander swept 25+ at 08:58-08:59Z and 24+ at
  09:14-09:16Z; 10 BURST 404 remain (claimed). git8 LANDED 08:58:52Z (623e0cfd6b36).
- Repo freeze (tier M): HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` on branch
  `burst/t_2612130919415ca884`; the subject squash `6c588813` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run); exactly 1 commit in
  `--all` names the subject row id and exactly 1 names each of the other 23 allocated
  row ids.
- Wall-clock freeze (tier M): 2026-12-13T10:52:56Z (`date -u`, read this session
  before the first content edit; the study date stays 2026-12-13 per the slug).

## Provenance key

**M** = measured in this worktree this run (git replay, `date -u`).
**B** = brief-relayed hub clock (no live board read is claimed; hub note instants are
not in this clone and `burst/supervisor.py` `notes_of` drops `at`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC, method in
`tests/test_fill23_claim_to_land_1210.py:147`) or stdlib `datetime` arithmetic on
named instants (proven math, excluded from the source tally).
**P** = quoted by a landed file in this clone (the wave268 payload).
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run), so this
5-part note ships inside the row's only file, as in `studies/git30-wave279b-landing-1213.md`.

- ASKS: audit git39's just-landed fill15b row `t_261213065452ff1075` (payload
  `studies/git39-wave268-landing-1212.md`, done 09:15:55Z on 2026-12-13): its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX rounds,
  its place in the twenty-four-seat sweep, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own chain (wave266 -> wave268 -> this file) instead of
  rebuilding it, and take the wave279b-specific angles this seat has not yet ranked.
  What only this file can add: (a) the full twenty-four-seat filing decode table,
  which `studies/git42-wave279b-landing-1213.md` explicitly deferred ("left to their
  own studies") and which shows the wait is set by fill vintage, not by seat; (b) an
  independent recomputation of the cohort's squash->done column from its own labelled
  clocks, which refutes that study's load-bearing "constant 226 s / zero-width band"
  claim (my seat is 228 s); (c) my own payload's tail CHECK re-run on the landed blob,
  which shows the recorded 42 is not the artefact's 45; (d) a two-cycle seat-level
  verdict on the brief relay (refuted at wave268, absent this wave).
- DATA: (a) brief clocks (B): subject done 09:15:55Z; twenty-four done stamps
  09:14:46Z-09:16:12Z; probes 09:16:27Z/09:16:45Z/09:17:02Z OPEN=0; open total
  26-27; git8 LANDED 08:58:52Z sha 623e0cfd6b36; (b) measured (M): squash 6c588813
  committer 2026-12-13T04:12:07-05:00 = 09:12:07Z, 1 file +185 -0, blob f32bcc74
  equal at squash and HEAD, ancestor exit 0, exactly 1 naming commit; all 24 cohort
  squashes replayed the same way (09:11:00Z-09:12:26Z, 86 s span); 623e0cfd6b36 is a
  real commit dated 08:56:01Z; (c) payload interior (P): freeze 06:20:47Z, audited
  subject 36b7403c, CHECK recorded 42, freshness dated=17 exit 0; (d) decode (D):
  subject filing 06:54:52Z, this row's filing 09:19:41Z.
- PLAN: (1) stand-down check (done first, red above); (2) replay the subject commit
  (resolve, ancestry, diffstat, blob equality, naming-commit count); (3) evidence
  table with a tier per cell; (4) the full 24-seat decoded table plus a recomputed
  squash->done column, with the refutation of the constant-226 claim stated with its
  own numbers; (5) READY->squash / squash->done split and vintage bands; (6) payload
  CHECK re-run against the landed blob; (7) sources; (8) scored ranked lessons;
  (9) CHECK, freshness, full suite; (10) commit only this file.
- DONE-10/10: stand-down measured; evidence table E1-E14 tiered with row ids, note
  timestamps and the LANDED sha; the 24-seat decoded table with squash (M), filed (D)
  and done (B) per seat; squash->done recomputed 225-239 s (median 229, 10 distinct
  values, 6/24 at 226) and the constant-226 claim refuted; subject READY->done bracket
  228-8463 s; vintage bands 1746-2571 / 6784-6845 / 8178-8261 / 9192-9208 s; first-try
  bounded negative 24/24; payload CHECK re-run 45 vs recorded 42; 9 dated sources;
  ranked conclusion (first = do first); CHECK, freshness and the suite measured below
  with their output.

## Question

My fill15b row `t_261213065452ff1075` landed carrying `studies/git39-wave268-landing-1212.md`,
squashed 09:12:07Z and done 09:15:55Z in the 09:14-09:16Z sweep. What note chain can
honestly be reconstructed for it, what is its READY->LANDED latency, was it first-try,
where does it sit in the wave279b drain, and what should the fleet do first?

Answer in its own terms: every note-chain leg before the artefact (claim, BURST-404,
BRIEF-MIRROR, AGENT-PULSE, SEEN pytest line, READY at/by/sha) is NIC for this row,
because the fill19d brief relays only done stamps and probe stamps (E2-E4), so the
chain is measured at the artefact legs only (E6-E8, M+B+P). READY->done for the subject
is the bracket **228-8463 s** and no point is quotable (E11). First-try holds in the
bounded sense wave-wide: exactly one commit names each of the 24 allocated rows, each
is a single-file pure addition with zero deletions, and no FIX names any of them
(E12). The subject sits at position 17 of 24 by squash and by flip, but position
carries no wait information here (F4): its 8235 s filing->squash gap is rank 16 of 24
and is set by its fill vintage (fill15b band 8178-8261 s), not by the seat (F3). The
one thing the fleet must do first is not about the lander at all: recompute every
derived cohort column from its own labelled clocks, because the wave279b "constant
226 s / zero-width band" claim is falsified for 18 of 24 seats, including this seat at
228 s (F1).

## Evidence table — subject row `t_261213065452ff1075`

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T06:54:52Z (row-id digits `261213065452`) | D | the row existed from that instant | when git39 claimed it |
| E2 | Brief allocation | the fill19d cycle279b brief names `studies/git39-wave268-landing-1212.md` as this seat's file and relays git39 done 09:15:55Z; the payload's own header carries the same row id and branch | B + P | the row's payload, seat and done stamp | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE / SEEN note **seconds and texts** | none relayed for this row in the fill19d brief (the brief relays done + probe stamps only, wave-wide) | NIC | nothing, refused and never estimated: no board state is committed in this clone and the notes reader drops `at` | any instant in this leg |
| E4 | SEEN (pytest) then READY | no SEEN or READY second and no READY sha is relayed for any of the twenty-four seats; the push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` in that order in `burst/supervisor.py` (code form, M), and the payload interior shows work under way by its 06:20:47Z freeze (P) | M (code form) + P (interior) + B (absence) | a SEEN preceded READY on the push path for this row too | this row's SEEN second, pytest tail line, or READY second |
| E5 | READY at / by / sha | branch `burst/t_261213065452ff1075`, by git39 (seat identity, B); **no READY second and no READY sha relayed in this wave** (the fill15b cycle268 brief had relayed SEEN+READY seconds for fifteen seats, and that relay was refuted -163 s at this seat, so the thin brief removes an unusable signal rather than a working one) | B + NIC | a checked READY existed for this branch before its squash, because the lander landed it | any READY second or artefact bytes, hence no READY->done point |
| E6 | Landed squash (payload) | `6c5888132554ffb6ae9e98b7a03f2de2bdadae0c`, committer 2026-12-13T04:12:07-05:00 = 2026-12-13T09:12:07Z, 1 file +185 -0 (`studies/git39-wave268-landing-1212.md`); position 17 of 24 in squash order | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | Squash equivalence | blob at `6c588813` == blob at HEAD for the payload (`f32bcc74394b36aeebd7d53954bd0657f504d47c` both); ancestor of HEAD exit 0; `git log --all -- studies/git39-wave268-landing-1212.md` = the one squash | M | the lander squashed exactly what the push carried and nothing was edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E8 | LANDED note / done_at | sha `6c588813`, at 2026-12-13T09:15:55Z; the flip that zeroed git39, position 17 of 24 | B (+M for the sha) | the row left the seat at that instant; squash->done = 228 s | any hub note second beyond the relayed done_at |
| E9 | Wave cohort (wave279b) | 24 allocated seats (git1, git2, git4, git6, git7, git9, git10, git21, git22, git23, git25, git26, git29, git30, git31, git32, git33, git34, git35, git36, git37, git38, git39, git42) all landed 09:14:46Z-09:16:12Z; squash span 09:11:00Z-09:12:26Z (86 s); squash order == done order 24/24; every squash is a single-file pure addition and exactly one commit names each row | B + M | the lander drained the cohort in squash order with a 86 s flip span and wrote nothing destructive | per-seat READY latency (no READY stamps relayed) |
| E10 | Payload CHECK re-run | on the landed blob: brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = **45**, but the payload's own recorded CHECK output block says **42**; freshness `dated=17 oldest=2026-12-10 reference=2026-12-13` exit 0 | M (re-run this session, on the blob, byte-identical to HEAD) | the artefact's true dated-line count is 45; the payload's recorded 42 predates the stanza that carries it | anything about the payload's own content claims |
| E11 | Latencies | filing->squash 8235 s (D+M point); squash->done 228 s (M+B point); filing->done 8463 s (D+B point); **READY->done bracket 228-8463 s** and READY->squash bracket 0-8235 s (READY bounded by E1 below and E6 above, the lander landing only READY rows) | D + B + M | every leg is a point from labelled clocks or an honestly tiered bracket | the READY second itself (E5 NIC) |
| E12 | First-try / FIX | exactly 1 commit in `--all` names the subject row and exactly 1 names each of the other 23 allocated rows (measured this run); each of the 24 is +N -0 (no deletion anywhere in the cohort, `--numstat` measured); no commit in the clone names any of the 24 rows with a FIX | M | a bounded negative for a FIX round after READY, wave-wide, and for destructive landing | a hub FIX note with no git trace |
| E13 | Relied brief sha cross-check | 623e0cfd6b36 (git8, relayed LANDED 08:58:52Z) is a real commit with committer 2026-12-13T08:56:01Z, i.e. 171 s before its relayed flip | M | the stamps and shas the brief *does* carry validate against git; 171 s sits inside the cohort's recomputed 225-239 s band | that a missing stamp is harmless (it is a regression, F2) |
| E14 | Prior cycle at this seat (bound-vs-bound) | the wave268 cycle's subject (`t_261213061415e08aba`) quotes a relay refuted -163 s, flip 226 s, READY->LANDED bound 226-1809 s, probes +307/+458 s, refill 628 s (payload, P) | P | this cycle's exact flip leg (228 s) is comparable with that cycle's 226 s on the one leg that is exact in both | any point-vs-bound read of the two waits as faster or slower |

Three different clocks must not be conflated: the READY second and sha (E5, NIC this
wave), the landed squash sha (E6, M), and hub done (E8, B). The fill19d brief relays
no sha for any of the twenty-four seats.

## Derived intervals (D, stdlib `datetime` on E1/E6/E8)

| Leg (one named clock each) | Seconds | Share of filing->done |
|---|---:|---:|
| Filed (E1, D) 06:54:52Z -> squash (E6, M) 09:12:07Z | **8235** (2h17m15s) | 97.31% |
| Squash (E6, M) 09:12:07Z -> LANDED done (E8, B) 09:15:55Z | **228** (3m48s) | 2.69% |
| Filed -> LANDED (total) | **8463** (2h21m03s) | 100% |
| READY -> LANDED (bracket, E11) | 228 to 8463 | not a point |
| Relayed READY point | none quotable (E5 NIC) | not a point |

The row was filed at 06:54:52Z and the brief records a conversion wave at 08:48Z and a
lander sweep at 08:58-08:59Z, both after its filing and before its squash, so the row
was eligible for at least two earlier landings and took neither. Why is NIC: no board
state is in this clone and the brief names no FIX for it. The measured fact is the
wait, not its cause.

## Cohort table — all twenty-four seats, filed decoded, squash replayed this run

Squash (M) and done (B) are as in my brief; filed (D) is the row-id decode computed in
this run, which `studies/git42-wave279b-landing-1213.md` deferred to each seat's own
study. Legs are stdlib `datetime` on the three labelled columns.

| Pos | Seat | Filed (D) | Squash (M) | Done (B) | squash->done s | filed->squash s | filed->done s |
|---:|---|---|---|---|---:|---:|---:|
| 1 | git30 | 07:17:56 | 09:11:00 | 09:14:46 | 226 | 6784 | 7010 |
| 2 | git29 | 07:17:54 | 09:11:07 | 09:14:53 | 226 | 6793 | 7019 |
| 3 | git42 | 06:54:55 | 09:11:13 | 09:14:59 | 226 | 8178 | 8404 |
| 4 | git7 | 07:17:37 | 09:11:19 | 09:15:08 | 229 | 6822 | 7051 |
| 5 | git26 | 07:17:50 | 09:11:21 | 09:15:18 | 237 | 6811 | 7048 |
| 6 | git25 | 07:17:48 | 09:11:25 | 09:15:22 | 237 | 6817 | 7054 |
| 7 | git6 | 07:17:35 | 09:11:27 | 09:15:24 | 237 | 6832 | 7069 |
| 8 | git4 | 07:17:32 | 09:11:31 | 09:15:30 | 239 | 6839 | 7078 |
| 9 | git9 | 07:17:38 | 09:11:34 | 09:15:33 | 239 | 6836 | 7075 |
| 10 | git10 | 07:17:40 | 09:11:37 | 09:15:35 | 238 | 6837 | 7075 |
| 11 | git22 | 07:17:43 | 09:11:41 | 09:15:38 | 237 | 6838 | 7075 |
| 12 | git23 | 07:17:45 | 09:11:43 | 09:15:40 | 237 | 6838 | 7075 |
| 13 | git21 | 07:17:42 | 09:11:47 | 09:15:42 | 235 | 6845 | 7080 |
| 14 | git1 | 08:29:00 | 09:11:51 | 09:15:45 | 234 | 2571 | 2805 |
| 15 | git37 | 06:38:49 | 09:12:01 | 09:15:50 | 229 | 9192 | 9421 |
| 16 | git35 | 06:54:47 | 09:12:04 | 09:15:53 | 229 | 8237 | 8466 |
| 17 | **git39** | 06:54:52 | 09:12:07 | 09:15:55 | **228** | 8235 | 8463 |
| 18 | git32 | 06:54:44 | 09:12:09 | 09:15:57 | 228 | 8245 | 8473 |
| 19 | git36 | 06:54:48 | 09:12:11 | 09:16:00 | 229 | 8243 | 8472 |
| 20 | git34 | 06:38:47 | 09:12:15 | 09:16:02 | 227 | 9208 | 9435 |
| 21 | git31 | 06:54:42 | 09:12:18 | 09:16:04 | 226 | 8256 | 8482 |
| 22 | git38 | 06:54:50 | 09:12:21 | 09:16:07 | 226 | 8251 | 8477 |
| 23 | git2 | 08:43:18 | 09:12:24 | 09:16:09 | 225 | 1746 | 1971 |
| 24 | git33 | 06:54:45 | 09:12:26 | 09:16:12 | 226 | 8261 | 8487 |

Two facts on the cohort itself: the roll is FIFO by squash into done 24/24, and the
squash span (86 s) equals the done span (86 s). One cross-seat byline anomaly is
recorded rather than hidden: git1's allocated subject row `t_261213082900a7c465` was
built by agent git2 (its commit title is `SL-GOAL rebrief git2-cycle277-landing
[rebrief2]`), so 1 of the 24 subject rows was executed by a different seat than the
one it refilled.

## The squash->done column, recomputed (this is the load-bearing correction)

The two inputs are not in doubt: each squash instant is M (replayed from git this run,
09:11:00Z-09:12:26Z) and each done stamp is B (relayed per seat), and the two brief
instances in the clone (`t_26121309194358acf2` and this row's) carry the same per-seat
done stamps. Taking the difference per seat with stdlib `datetime` gives:

| Measure of squash->done across the 24 seats | Value |
|---|---|
| distinct values | 10 (225, 226, 227, 228, 229, 234, 235, 237, 238, 239) |
| min -> max | 225 s -> 239 s (band width 14 s) |
| median | 229 s |
| seats at exactly 226 s | 6 of 24 |
| **this seat (git39)** | **228 s** |

`studies/git42-wave279b-landing-1213.md` states in its title, in its cohort cell E9,
in two findings and in its ranked conclusion that squash->done is "a constant 226 s
for all 24", with "median 226 s, min 226, max 226 - a zero-width band, i.e. one fixed
squash->done offset", and its conclusion rank 5 builds on it. That column is a carried
constant, not a measured difference: 18 of its 24 cells and its min, median and max
are falsified by the subtraction of the same two columns it prints. What survives is
narrower and true: the band is 225-239 s wide (14 s), the median is 229 s, and the
flip is a tight ~3m45s-3m59s leg rather than a fixed offset. The corrected claim still
supports "the lander is not the bottleneck" (the flip is 2.7% of the subject's life),
so the direction of that study's rank-1 lesson stands; only its rank-5 foundation
(the "tight and predictable fixed offset, do not trade it for parallelism") rests on a
number that does not exist.

## Fill-vintage bands (the wait is set by when the row was filed, not by the seat)

Sorting the cohort by filed->squash puts the 24 seats into four non-overlapping bands
that match their fills:

| Fill vintage | Seats | filed window (D) | filed->squash s |
|---|---|---|---|
| rebrief | git1, git2 | 08:29:00-08:43:18 | 1746 / 2571 |
| fill19b | git4, git6, git7, git9, git10, git21, git22, git23, git25, git26, git29, git30 | 07:17:32-07:17:56 | 6784-6845 |
| fill15b | git31, git32, git33, git35, git36, git38, git39, git42 | 06:54:42-06:54:55 | 8178-8261 |
| fill11b | git34, git37 | 06:38:47-06:38:49 | 9192-9208 |

Within each band the drain is reverse-filing: in fill19b the latest-filed (git30
07:17:56Z) squashed first (09:11:00Z) and the earliest-filed (git4 07:17:32Z) squashed
last of its band (09:11:31Z); in fill15b the latest-filed (git42 06:54:55Z) squashed
first of its band (09:11:13Z) and the earliest-filed (git31 06:54:42Z) squashed last
(09:12:18Z). My 8235 s is 16th of 24 and second-longest in my band, and that ranking
is a property of the 06:54:52Z filing instant, not of git39. A seat therefore cannot
compare its wait to another seat's across vintages: my prior cycle's 1809 s upper
bound and this cycle's 8463 s are both fill-era facts.

## Position is not wait

Squash position and waiting time are not the same axis. git2 filed at 08:43:18Z and
squashed at position 23 of 24 (third from last) yet waited the least of all 24 (1746 s);
git34 squashed at position 18 and waited the most (9208 s). A headline that leads with
"position N of 24" describes queue order, which is measured and real, but carries no
information about the wait. My position 17 of 24 and git42's position 3 of 24 are
equally silent about their 8235 s and 8178 s waits, which the vintage bands explain.

## Leader probes and this seat's refill (compared with the prior cycle, exact legs only)

The three probes read OPEN=0 at 09:16:27Z, 09:16:45Z and 09:17:02Z, a fixed
17 s / 18 s schedule. Relative to the cohort's last flip (09:16:12Z) they land at
+15 s, +33 s and +50 s, whereas the wave268 cycle's probes landed +307 s and +458 s
after its flip. This row was filed at 09:19:41Z (D), 209 s after the last flip,
176 s after probe 2 and 159 s after probe 3, against the wave268 cycle's 628 s after
its flip and 170 s after probe 2. The probe margin therefore shrank 6-9x at this seat
while the post-probe refill leg moved 170 s -> 176 s. These are exact legs and are
reported as facts; calling the probe margin an improvement is refused, because a
three-probe 24-seat sweep is not the same event as a two-probe single-seat sweep and
the confound is not resolvable in this clone. The brief's own arithmetic closes the
loop: 24 refilled seats on top of 26-27 open gives 50-51, meeting open >=50 with one
row per zeroed seat (D).

## Findings

1. **The "constant 226 s / zero-width band" claim is falsified, and it was this wave's
   only claim about the lander's speed.** Recomputing squash->done per seat from its
   own labelled columns gives 225-239 s (10 distinct values, band 14 s wide), median
   229 s, and 228 s for this seat, against the stated min=median=max=226. Eighteen of
   the 24 cells of that column and both of its summary bounds are wrong, and the
   claim is repeated in four places of one landed study. A derived column pasted as a
   constant is indistinguishable from an invented number (E9, cohort table).
2. **The full decoded cohort table shows the wait is vintage-determined, not seat
   -determined.** The 24 seats fall into four non-overlapping bands (1746-2571,
   6784-6845, 8178-8261, 9192-9208 s) that follow their fills, with reverse-filing
   drain inside each band. My 8235 s is 16th of 24 because my row was filed at
   06:54:52Z in the fill15b era, and would be nothing like 16th had it been filed at
   07:17:56Z (E9, cohort table).
3. **Position carries no wait information.** git2 is position 23 of 24 and the fastest
   of the cohort; git34 is position 18 and the slowest. Any latency read keyed on
   "position N of 24" is a queue-order fact wearing a wait's clothes.
4. **A study's recorded CHECK output is not the artefact's CHECK output.** My payload
   records 42 for `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on
   `studies/git39-wave268-landing-1212.md`; the landed blob (f32bcc74, identical to
   HEAD) measures 45, and the three extra dated lines are the CHECK-output stanza's
   own lines (159, 164, 166, 167) - the check ran before the stanza carrying its
   output was appended. `studies/git42-wave279b-landing-1213.md` E10 records the same
   fault at a different seat (25 recorded, 26 measured), so it is 2-for-2 across the
   two seats that re-measured, not a one-off (E10).
5. **The brief's relays that it does carry validate; its one omission is the
   regression.** 623e0cfd6b36 is a real commit dated 08:56:01Z, 171 s before its
   relayed LANDED 08:58:52Z, which sits inside the recomputed 225-239 s flip band.
   So the brief is not unreliable in kind; it is thin in one specific place: no
   per-seat claim/BURST-404/mirror/pulse/SEEN/READY second and no READY sha for any
   of the 24 seats, so V-style validation cannot run at all (E2-E5, E13).
6. **First-try and non-destructiveness hold for the whole cohort.** Exactly one commit
   names each of the 24 rows, each is a single-file pure addition (+133 to +413 lines,
   zero deletions anywhere), no FIX commit names any of them, and my payload's blob is
   identical at squash and HEAD. First-try is a bounded negative for 24/24, and the
   lander's squashing did not rewrite or drop a prior file (E6, E7, E12).
7. **At this seat the flip leg has been flat for two cycles while the wait's upper
   bound grew 4.7x.** Flip 226 s (wave268 cycle, P) -> 228 s (this cycle, M+B) is
   comparable because both are exact legs; the READY->LANDED *bounds* moved 226-1809 s
   -> 228-8463 s, and that is a bound-vs-bound comparison across different fill eras,
   reported here and not read as slower or faster. The row sat eligible through the
   08:48Z conversion and the 08:58-08:59Z sweep and took neither; the cause is NIC.
8. **The refill worked at the vintage level and the arithmetic closes.** 24 seats
   refilled on 26-27 open gives 50-51, meeting open >=50 and every-seat >=1 with one
   row per zeroed seat, and the probes read a stable zero-set three times 17-18 s
   apart. The leader's refile latency after the last probe is 159-176 s at this seat,
   against 170 s in the prior cycle (D, E9).

## Ranked conclusion (first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14) rather than more evidence;
**M** = measurable from labelled clocks in one subtraction; **D** = decidable today
from files already in a clone; **C** = cost (5 = smallest change); **N** = not an
unchanged repeat of a lesson already ranked at this seat or its neighbours (S02). Ties
break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | Recompute every derived cohort column from its own labelled clocks and print its min/median/max beside the per-seat values; a column whose min==max must be asserted with the 24 rows shown, because that is exactly the shape a carried constant takes. This wave's constant 226 s fails for 18 of 24 seats. (Finding 1, E9) | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | Cross-check the stamps a brief does carry before trusting or discarding it, and treat one specific omission (per-seat READY second + sha) as the only regression. 623e0cfd6b36 validates at 171 s, inside the measured band, so the fix is to restore that one allocation line, not to re-source the brief. (Finding 5, E5, E13) | 5 | 5 | 5 | 4 | 5 | **24** |
| 3 | Measure a study's CHECK output on the finished artefact: run the brief CHECK after the READY and FILES stanzas are appended, and re-read the number from the landed blob rather than trusting the artefact's own recorded block. 42 recorded vs 45 landing, and 25 vs 26 at the neighbouring seat. (Finding 4, E10) | 4 | 5 | 5 | 5 | 5 | **24** |
| 4 | Report a seat's wait with its fill-vintage band and its rank inside that band, and ban cross-vintage wait comparisons; publish the band table in the study that first measures the cohort. My 8235 s is a fill15b fact, and my prior cycle's 1809 s is a fill20c fact. (Finding 2, cohorts table) | 4 | 5 | 4 | 4 | 5 | **22** |
| 5 | Quote queue position and wait on separate lines and never as one axis: git2 is position 23 and the fastest, git34 is position 18 and the slowest. A headline that fuses them prices a wait the position cannot see. (Finding 3) | 3 | 5 | 4 | 4 | 5 | **21** |

Winner: lesson 1 first. It is one `datetime` subtraction per seat over columns a study
already prints, it is decidable in any clone that holds the squeeze, and it is the
only rule that would have stopped the falsified constant-226 claim from reaching a
landed artefact's title, its evidence table, two findings and its ranked conclusion.
Lessons 2 and 3 are the two discipline rules that found it here (the sha cross-check
that keeps the brief usable, and the blob re-read that catches a self-reported number);
lesson 4 is the vintage band that stops a seat from mis-attributing its wait to
itself; lesson 5 is the reporting hygiene that follows.

## Risks

- Hub stamps are brief-tier (B): a replay could supply the NIC claim/mirror/SEEN/READY
  seconds, narrow the 228-8463 s bracket toward a point, and either confirm or refute
  the two-sweep eligibility read. The leg identities on named clocks would stand.
- The flip-band correction (Finding 1) is arithmetic on M and B columns and is
  reproducible in any clone holding the 24 squashes; it would be refuted only if a
  third brief instance carried different done stamps, or if the carried squash
  instants differed from the ones replayed here.
- The vintage bands (Finding 2) come from row-id decodes of allocation lines in this
  row's brief; if a row id had been carried across a re-file, its decode is the
  re-file instant and its band is still correct, since band == decode.
- First-try (Finding 6) is bounded-negative until a hub note chain is read: a FIX hub
  note with no git trace would change it.
- The probe-margin comparison (Finding 8) mixes a 3-probe 24-seat sweep with a 2-probe
  1-seat sweep and is reported as measured legs with the confound named.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill19d brief `t_261213091919...` (cycle279b replacements): the twenty-four allocation dones 09:14:46Z-09:16:12Z, probes 09:16:27Z/09:16:45Z/09:17:02Z OPEN=0, open total 26-27, git8 LANDED 08:58:52Z sha 623e0cfd6b36 | 2026-12-13 | tool / hub done stamps, allocation and row ids |
| S2 | git replay this run: squash `6c588813` committer 2026-12-13T09:12:07Z, 1 file +185 -0, blob `f32bcc74...` == HEAD blob, ancestor exit 0, exactly 1 naming commit; all 24 cohort squashes 09:11:00Z-09:12:26Z; 623e0cfd6b36 real at 08:56:01Z | 2026-12-13 | tool / subject landed sha and the cohort squash column |
| S3 | studies/git39-wave268-landing-1212.md (the subject's landed payload; interior freeze 06:20:47Z, audited row `t_261213061415e08aba`, recorded CHECK 42, freshness dated=17 exit 0) | 2026-12-13 | tool / payload interior, prior-cycle legs, E10 |
| S4 | studies/git42-wave279b-landing-1213.md (the neighbouring wave279b audit; title/E9/findings/conclusion rank 5 assert constant 226 s) | 2026-12-13 | tool / the claim this run refutes, and the cohort table it defers |
| S5 | studies/ready-to-landed-latency-1210.md (READY->landed legs split at READY and at the squash; bounds, never a fabricated point) | 2026-12-10 | method / latency framing and bound-vs-point rule |
| S6 | studies/evidence-sha-discipline-1210.md (a relied sha is re-read from the object store, not pasted from a relay) | 2026-12-10 | method / the E13 cross-check |
| S7 | burst/supervisor.py (SEEN posted before READY on the push path; notes reader drops note `at`), last touch commit 2026-12-12 | 2026-12-12 | tool / chain order and the NIC reason |
| S8 | tests/test_fill23_claim_to_land_1210.py:147 (row-id YYMMDDHHMMSS filing decode) | 2026-12-11 | method / the filed column |
| S9 | tools/study_freshness_check.py (60d tool / 2y method rule; counts only dated lines inside a Sources section) | 2026-12-10 | tool / source-dating rule and the E10 tally semantics |

Dated tally: S1-S9 = 9 dated sources, all within 60 days of 2026-12-13 (oldest
2026-12-10); `tools/study_freshness_check.py` counts dated *lines* inside this section,
which is a larger number than the source rows and is the one quoted in the CHECK
output below, so the two tallies are never conflated. Stdlib `datetime` leg arithmetic
and row-id decoding are method-grade and excluded from the source tally per the brief;
the decode method itself is S8.

## CHECK

grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave279b-landing-1213.md

## FILES

- studies/git39-wave279b-landing-1213.md (new; the only file this row adds)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T10:52:56Z, this run)

```
$ test -e studies/git39-wave279b-landing-1213.md      # before the first edit
# absent, exit 1 (red-first stand-down, Done-when 0)
$ git log --all -- studies/git39-wave279b-landing-1213.md --oneline | wc -l
0                                  # no row landed this slug first
$ git log --all --grep=t_261213065452ff1075 --oneline | wc -l
1                                  # exactly one naming commit
6c588813 SL-GOAL study git39-wave268-landing-1212 [fill15b] (burst agent git39, row t_261213065452ff1075)
$ git show --numstat --format='' 6c588813
185	0	studies/git39-wave268-landing-1212.md      # +185 -0, one file
$ git rev-parse 6c588813:studies/git39-wave268-landing-1212.md
f32bcc74394b36aeebd7d53954bd0657f504d47c
$ git rev-parse HEAD:studies/git39-wave268-landing-1212.md
f32bcc74394b36aeebd7d53954bd0657f504d47c          # blob equal at squash and HEAD
$ git merge-base --is-ancestor 6c588813 HEAD && echo ancestor-yes
ancestor-yes
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave268-landing-1212.md
45                                 # E10: landed blob, vs the payload's recorded 42
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave279b-landing-1213.md
27                                 # this file, measured on its finished bytes
$ python3 tools/study_freshness_check.py studies/git39-wave279b-landing-1213.md
studies/git39-wave279b-landing-1213.md: dated=13 oldest=2026-12-10 reference=2026-12-13
# exit 0 (13 dated lines inside Sources, none stale)
$ git status --porcelain                          # status before the first commit
?? studies/git39-wave279b-landing-1213.md     # the only untracked file; the pre-existing
 M opencode.json                              # harness edit is excluded, never staged
$ python3 -m pytest -q
# see the READY line below (full suite, measured this session)
```

## READY

READY: branch `burst/t_2612130919415ca884`; sha = `6c5888132554ffb6ae9e98b7a03f2de2bdadae0c`
is the subject row's landed squash, git-measured this run (ancestor of HEAD, blob-equal
to HEAD). This row's own artefact sha is recorded live in the amendment below, not
written by hand: a sha cannot be named by the file it is the sha of, so the follow-up
commit carries this line and the number it names is never the same object.
Only `studies/git39-wave279b-landing-1213.md` is added by this row; the pre-existing
`M opencode.json` harness edit is outside this brief, never staged. CHECK output:
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave279b-landing-1213.md`
= 27 >= 5 required (measured on the finished bytes, this session); freshness
`python3 tools/study_freshness_check.py studies/git39-wave279b-landing-1213.md` exit 0
(`dated=13 oldest=2026-12-10 reference=2026-12-13`, 13 dated lines, measured this
session); the subject payload's own CHECK re-run on the landed blob = 45 against its
recorded 42 (E10). Full suite `python3 -m pytest -q` -> 5093 passed, 4 skipped, 312
xfailed in 65.01s (exit 0, measured this session; the three counts are the evidence and
were identical across three runs, while the elapsed time moves a few seconds per run);
the last line is carried on the RESULT line).
Artefact sha of the first commit carrying this file complete: `16f352f7d79f68584a8f08a85ff028c95c5ea112`.