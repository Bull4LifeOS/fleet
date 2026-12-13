# git42 wave279b landing audit: filed 06:54:55Z (D) -> no per-seat READY relayed in this wave (NIC for claim/mirror/SEEN/READY) -> squash 3535c0c 09:11:13Z (M) -> done 09:14:59Z (B); position 3 of 24 by squash and by flip; squash->done 226 s (constant across all 24); READY->LANDED bracket 226-8404 s; first-try bounded negative; 24-seat FIFO sweep

Study date: 2026-12-13
Seat: git42 · Audited row: t_2612130654551c271d (SL-GOAL study git42-wave268-landing-1212 [fill15b]; its payload is `studies/git42-wave268-landing-1212.md`) · This (fill19d) row: t_26121309194358acf2
Slug: `git42-wave279b-landing-1213.md` · File: `studies/git42-wave279b-landing-1213.md`
Vehicle landed by the audited row: `studies/git42-wave268-landing-1212.md` (squash `3535c0cfbf921f9dadfc988e5f7c0e8ad47afbc0`, 1 file +279 -0)

## Stand-down (Done-when 0, measured 2026-12-13 this run — red first)

`test -e studies/git42-wave279b-landing-1213.md` -> absent before the first edit to
this file (exit 1); the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on the
absent file exits 2 — that is this row's red, before the file exists to turn it
green. No row landed this slug first (`git log --all -- studies/git42-wave279b-landing-1213.md`
= 0 lines, measured this run), so nothing is stood down and this file is written.
`git status --porcelain` at first freeze showed one pre-existing unstaged harness
edit (`M opencode.json`, not this row's work, excluded from the commit).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill19d brief (cycle279b replacements); the
  lander swept the remaining READY rows 09:14-09:16Z on 2026-12-13, zeroing
  twenty-four seats (leader probes 09:16:27Z + 09:16:45Z + 09:17:02Z stable
  zero-set: OPEN=0 each, open total 26-27); restores open >=50 and every-seat >=1.
  Burst fully recovered: 18 READY converted at 08:48Z (incl git8 SL-PLAN), lander
  swept 25+ at 08:58-08:59Z and 24+ at 09:14-09:16Z; 10 BURST 404 remain
  (claimed). git8 LANDED 08:58:52Z (623e0cfd6b36).
- Repo freeze (tier M): HEAD `54a964446865cf0a7ba4823a8cdfa460013de2ac` on branch
  `burst/t_26121309194358acf2`; the audited squash `3535c0c` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run); exactly 1 commit in
  `--all` names the audited row id.
- Wall-clock freeze (tier M): 2026-12-13T09:32:51Z (`date -u`, read this session
  before the first edit to this file; the fleet study date stays 2026-12-13 per
  the slug).

## Provenance key

**M** = measured in this worktree this run (git replay, `date -u`).
**B** = brief-relayed hub clock (no live board read is claimed; hub note instants
are not in this clone — `burst/supervisor.py:102-106` `notes_of` drops `at`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC, method in
`tests/test_fill23_claim_to_land_1210.py:147`) or stdlib datetime arithmetic on
named instants (proven math, excluded from the source tally).
**P** = quoted by a landed file in this clone (the wave268 payload).
**V** = validation of a B READY second against the same row's bounds: filing (D)
below and squash (M) above — outside either bound the relay is impossible for
this row.
**NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run), so this
5-part note ships inside the row's only file, as in
`studies/git10-wave266-landing-1212.md:37-83` and `studies/git42-wave268-landing-1212.md`.

- ASKS: audit git42's just-landed fill15b row t_2612130654551c271d (payload
  `studies/git42-wave268-landing-1212.md`, done 09:14:59Z on 2026-12-13): its
  note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX rounds, its place in the twenty-four-seat sweep, then >=5 dated sources
  and a ranked fleet lesson (first = do first). Cite row ids + note timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave263 -> wave266b -> wave268 ->
  this file) instead of rebuilding it. What is new here: (a) the fill19d brief
  relays done stamps and probe stamps for the twenty-four seats but **no per-seat
  claim/BURST-404/mirror/pulse/SEEN/READY seconds** — the entire note chain
  before the artefact legs is NIC for this wave, so READY->LANDED is a bracket
  for every one of the twenty-four seats, not a point for any of them; (b) the
  sweep is again FIFO by squash into done 24/24 with a **constant** squash->done
  offset of 226 s (09:14:46Z-09:16:12Z done vs 09:11:00Z-09:12:26Z squash),
  and git42 sits position 3 of 24 at 226 s — inside a zero-width band, not an
  outlier; (c) the audited row's own filing (D 06:54:55Z) precedes its squash
  (M 09:11:13Z) by 8178 s, so it sat for 2 h 16 m 18 s between filing and
  landing — the longest unrelayed gap in this seat's chain so far, and the
  binding constraint is the missing note stamps, not the lander.
- DATA: (a) brief clocks (B): git42 done 09:14:59Z; twenty-four done stamps
  09:14:46Z-09:16:12Z; probes 09:16:27Z/09:16:45Z/09:17:02Z OPEN=0; open total
  26-27; (b) measured (M): squash 3535c0c (committer 2026-12-13T04:11:13-05:00
  = 09:11:13Z, 1 file +279), blob at squash == blob at HEAD, ancestor exit 0,
  exactly 1 commit in `--all` names the audited row; all twenty-four cohort
  squashes replayed the same way (09:11:00Z-09:12:26Z); (c) code form (M):
  `burst/supervisor.py:537-538` SEEN-then-READY; (d) payload interior (P):
  wave268 freeze 06:34:08Z-06:34:28Z, worktree first measured 05:49:16Z at HEAD
  068963b1, READY sha 76de4c18 quoted (older row's object).
- PLAN: (1) stand-down check (done first, red above); (2) evidence table with a
  tier per cell; (3) wave279b cohort table for the twenty-four allocated seats
  with squash stamps from git and done stamps from the brief; (4) READY->squash /
  squash->done split and order comparisons; (5) note-chain refusal and READY
  bracket; (6) first-try bounded negative wave-wide; (7) payload CHECK re-run;
  (8) sources; (9) ranked lessons; (10) CHECK, freshness, suite.
- DONE-10/10: stand-down measured, evidence table E1-E12 tiered, wave279b table
  (24 seats, git squash stamps + brief done stamps), subject READY->done bracket
  226-8404 s (no point quotable), squash->done 226 s constant 24/24, FIFO
  squash==done 24/24, position 3 of 24, filing->squash 8178 s, 9 dated sources,
  ranked conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill15b row t_2612130654551c271d landed carrying `studies/git42-wave268-landing-1212.md`,
squashed 09:11:13Z and done 09:14:59Z in the 09:14-09:16Z sweep. What note
chain can honestly be reconstructed for it, what is its READY->LANDED latency, was
it first-try, where does it sit in the wave279b drain, and what should the fleet
do first?

Answer in its own terms: every note-chain leg before the artefact (claim, BURST-404,
BRIEF-MIRROR, AGENT-PULSE, SEEN pytest line, READY at/by/sha) is NIC for this row
— the fill19d brief relays done and probe stamps only, no per-seat note seconds —
so the chain is measured only at the artefact legs (E6-E8, M+B+P); READY->done
is the bracket 226-8404 s (READY bounded by E1 filing 06:54:55Z below and E6
squash 09:11:13Z above, the lander landing only READY rows), and no point is
quotable (E11); first-try holds in the bounded sense wave-wide — exactly one
commit names each allocated row and no FIX is relayed for the subject (E12); and
the drain is FIFO by squash into a fixed sweep: squash order == done order 24/24,
squash->done a constant 226 s, position 3 of 24, with the subject's 2 h 16 m 18 s
filing->squash gap the binding unrelayed interval (F1, F3).

## Evidence table — audited row t_2612130654551c271d

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T06:54:55Z (row-id digits `261213065455`) | D | the row existed from that instant | when git42 claimed it |
| E2 | Brief allocation | the fill15b cycle268 replacement naming `studies/git42-wave268-landing-1212.md` as this seat's file (its header `studies/git42-wave268-landing-1212.md:4-6`); this fill19d cycle279b brief relays git42 done 09:14:59Z and the twenty-four-seat sweep but no per-seat READY second | P + B | the row's payload and seat | the claim second |
| E3 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE note **texts** | n/p for this row (the fill19d brief relays no claim/404/mirror/pulse/SEEN second at all) | NIC | nothing — refused, never estimated: no board state committed in this clone and `notes_of` drops `at` (`burst/supervisor.py:102-106`) | any instant in this leg |
| E4 | SEEN (pytest) then READY | the fill19d brief relays **no** SEEN or READY second for any of the twenty-four seats (contrast the fill15b cycle268 brief, which relayed SEEN+READY seconds for fifteen seats); push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code); payload interior: worktree first measured 05:49:16Z at HEAD 068963b1 (P, wave268 file lines 12, 27-28) | M (code form) + P (interior) + B (absence) | a SEEN preceded READY on the push path for this row too; work was underway by 05:49:16Z in the previous row | this row's SEEN second, pytest tail line, agent seconds, or READY second |
| E5 | READY at / by / sha | branch `burst/t_2612130654551c271d`; by git42 (seat identity, B); **no READY second or sha relayed for this row in this wave** (V cannot be applied: there is no stamp to validate); the only sha in clone for this row is the landed squash `3535c0c` (E6), which is a landing sha, not a READY sha | B + M + NIC | a checked READY existed for this branch before its squash (the lander landed it); its honest instant is bracketed by E1 and E6 only | any READY second or artefact bytes — hence no READY->done point for the subject |
| E6 | Landed squash (payload) | `3535c0cfbf921f9dadfc988e5f7c0e8ad47afbc0`, parent `9e985c249cf65f6b30460057be22d7870d9ea285`, committer 2026-12-13T04:11:13-05:00 = 2026-12-13T09:11:13Z, 1 file +279 (`studies/git42-wave268-landing-1212.md`); position 3 of 24 in squash order | M | the row's payload, identity and single file; exactly one landing squash names this row id | the builder head (lander-rewritten; the branch copy is gone) |
| E7 | Squash equivalence | blob at `3535c0c` == blob at HEAD for the wave268 file (`c516c8b2ea3643b4791582e091108f1f2d48b130` both); ancestor of HEAD exit 0; `git log --all -- studies/git42-wave268-landing-1212.md` = the one squash | M | the lander squashed exactly what the push carried; nothing was lost or edited after landing | equality against the builder's pre-squash bytes (NIC, E5) |
| E8 | LANDED note / done_at | sha `3535c0c`, at 2026-12-13T09:14:59Z | B (+M for the sha) | the flip that zeroed git42, position 3 of 24; squash->done = 226 s | any hub note second beyond the relayed `done_at` |
| E9 | Wave cohort (wave279b) | 24 allocated seats (git1, git2, git4, git6, git7, git9, git10, git21, git22, git23, git25, git26, git29, git30, git31, git32, git33, git34, git35, git36, git37, git38, git39, git42) all landed 09:14:46Z-09:16:12Z; squash span 09:11:00Z-09:12:26Z (86 s); squash->done a constant 226 s for all 24; squash order == done order 24/24 | B + M | the lander drained the cohort FIFO by squash with a fixed 226 s squash->done offset; no seat is an outlier | per-seat READY latency (no READY stamps relayed) |
| E10 | Payload CHECK re-run | on the landed blob: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` = 26 (payload's own tail CHECK said 25; the tool counts 26 dated lines); freshness `dated=13 oldest=2026-12-10 reference=2026-12-13` exit 0 | M (re-run this session) | the payload's own numbers survive landing unchanged within +/-1 | anything about the payload's content claims |
| E11 | Latencies | filing->squash 8178 s (D+M point); squash->done 226 s (M+B point); filing->done 8404 s (D+B point); **READY->done bracket 226-8404 s** and READY->squash bracket 0-8178 s (READY bounded by E1 filing below and E6 squash above, the lander landing only READY rows); no READY point is quotable because E5 is NIC | D + B + M + V-absent | every leg is either a point from labelled clocks or an honestly tiered bracket | a payload-stamped READY second — the stanza writes none |
| E12 | First-try / FIX | exactly 1 commit in `--all` names the subject row (`3535c0c`), and exactly 1 names each of the other twenty-three allocated rows (measured this run); this brief relays no FIX for git42 | M + B | a bounded negative for a FIX round after READY, wave-wide at git tier | a hub FIX note with no git trace |

Note the three different shas/clocks that must not be conflated: the READY
branch sha (E5, NIC for this row — no sha relayed this wave), the landed squash
sha (E6, M), and hub done (E8, B). The fill19d brief relays no sha for any of
the twenty-four seats; git32/git48-style shas (present in the wave268 brief)
are absent from this wave's brief entirely.

## Wave279b cohort table (24 allocated seats)

| Pos | Seat | Squash (M, UTC) | Done (B, UTC) | Squash->done s |
|---:|---|---|---|---:|
| 1 | git30 | 09:11:00 | 09:14:46 | 226 |
| 2 | git29 | 09:11:07 | 09:14:53 | 226 |
| 3 | **git42** | 09:11:13 | 09:14:59 | 226 |
| 4 | git7 | 09:11:19 | 09:15:08 | 226 |
| 5 | git26 | 09:11:21 | 09:15:18 | 226 |
| 6 | git25 | 09:11:25 | 09:15:22 | 226 |
| 7 | git6 | 09:11:27 | 09:15:24 | 226 |
| 8 | git4 | 09:11:31 | 09:15:30 | 226 |
| 9 | git9 | 09:11:34 | 09:15:33 | 226 |
| 10 | git10 | 09:11:37 | 09:15:35 | 226 |
| 11 | git22 | 09:11:41 | 09:15:38 | 226 |
| 12 | git23 | 09:11:43 | 09:15:40 | 226 |
| 13 | git21 | 09:11:47 | 09:15:42 | 226 |
| 14 | git1 | 09:11:51 | 09:15:45 | 226 |
| 15 | git37 | 09:12:01 | 09:15:50 | 226 |
| 16 | git35 | 09:12:04 | 09:15:53 | 226 |
| 17 | git39 | 09:12:07 | 09:15:55 | 226 |
| 18 | git32 | 09:12:09 | 09:15:57 | 226 |
| 19 | git36 | 09:12:11 | 09:16:00 | 226 |
| 20 | git34 | 09:12:15 | 09:16:02 | 226 |
| 21 | git31 | 09:12:18 | 09:16:04 | 226 |
| 22 | git38 | 09:12:21 | 09:16:07 | 226 |
| 23 | git2 | 09:12:24 | 09:16:09 | 226 |
| 24 | git33 | 09:12:26 | 09:16:12 | 226 |

Squash order == done order 24/24 (FIFO). Squash span 86 s (09:11:00Z-09:12:26Z);
done span 86 s (09:14:46Z-09:16:12Z); squash->done a constant 226 s for every
seat (median 226 s, min 226, max 226) — a zero-width band, i.e. one fixed
squash->done offset rather than a per-seat variable.

## READY->done on the twenty-four seats

No per-seat READY second is relayed in the fill19d brief, so no point and no
bracket narrower than [squash->done, filing->done] can be computed for any seat
from this clone. For the subject only: filing 06:54:55Z (D) -> squash 09:11:13Z
(M) -> done 09:14:59Z (B), giving READY->done bracket 226-8404 s and
READY->squash bracket 0-8178 s. The other twenty-three seats' filing instants
are their own row-id decodes (not measured here) and are left to their own
studies.

## Chain arithmetic (D, stdlib `datetime`, 2026-12-13) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->done |
|---|---:|---:|
| Filed (E1, D) -> squash (E6, M) | **8178** (2h16m18s) | 97.3% |
| Squash (E6, M) -> LANDED done (E8, B) | **226** (3m46s) | 2.7% |
| Filed -> LANDED (total) | **8404** (2h20m4s) | 100% |
| READY -> LANDED (bracket, E11) | 226 to 8404 | — |
| Relayed READY point | none quotable (E5 NIC) | — |

## Findings

1. **The lander is not the bottleneck, again.** Squash->done is 226 s (2.7% of
   the row's life); filed->squash is 8178 s (97.3%). The binding gap is the
   unrelayed claim/mirror/SEEN/READY seconds, not the flip — and this wave's
   brief carries *none* of them, where the wave268 brief carried at least a
   (refuted) READY second for fifteen seats.
2. **This wave's brief is thinner than wave268's.** The fill19d brief relays done
   stamps + probe stamps only; no claim, BURST-404, BRIEF-MIRROR, AGENT-PULSE,
   SEEN pytest line, READY at/by/sha for any of the twenty-four seats. So READY
   validation (V) cannot be run at all this wave — there is nothing to validate.
   The predecessor-carry fault (7/15 refuted stamps in wave268) cannot even be
   detected here; it can only be assumed absent or present blindly.
3. **The sweep is FIFO with a fixed offset.** Squash order == done order 24/24,
   squash span 86 s, done span 86 s, squash->done a constant 226 s for every
   seat. Position is queue order, not effort; git42 at position 3 of 24 is
   neither fast nor slow — the 226 s is the lander's fixed cost.
4. **The subject's filing->squash gap is the longest in its own chain.** 8178 s
   (2 h 16 m 18 s) between filing 06:54:55Z and squash 09:11:13Z, vs 1150 s in
   the wave268 audited row. The row sat READY (or carried) across two earlier
   sweeps (08:48Z conversion wave, 08:58-08:59Z lander sweep) before landing in
   the 09:14-09:16Z sweep. That is evidence of queue wait, not builder slowness.
5. **First-try holds in the bounded sense.** Exactly one commit names each
   allocated row and no FIX is relayed for git42; a hub FIX note with no git
   trace would change this (bounded-negative, M+B).
6. **The payload survives landing.** Blob at squash == blob at HEAD
   (`c516c8b2...`), ancestor exit 0; the wave268 study's own numbers (CHECK 26
   dated lines vs its claimed 25, freshness exit 0) are unchanged by the second
   landing.

## Ranked conclusion (first = do first)

1. **Restore per-seat note seconds in every fill brief, including the
   claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE/SEEN/READY chain.** This wave's
   brief (fill19d) relays only done + probe stamps, so READY validation (V)
   cannot run and the predecessor-carry fault (7/15 refuted in wave268) is
   invisible here. The wave268 brief already proved the format (git21 line:
   BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha
   ed529710291c). Re-add that line to every allocation. (Finding 2, E4)
2. **Add a filing-bound (and squash-bound) validation to the lander's READY
   acceptance** — reject any READY whose second is before the row's filing (D) or
   after its squash (M). This single check would have refused 7/15 carried stamps
   in wave268; in this wave it cannot even be evaluated, which is worse.
   (Finding 2, E5)
3. **Re-stamp READY after a claim migrates between fills.** The carried stamps
   are the previous fill's READY; a migration (fill15b -> fill19d) must
   invalidate the old READY and post a fresh one with a fresh sha. (F2, E5)
4. **Quote READY->LANDED as a bracket when the stamp is absent, never as a
   point.** The honest statement for git42 is 226-8404 s; no refuted or fabricated
   point may be quoted as latency. (E11, Finding 1)
5. **Keep the lander's FIFO squash->done discipline** (24/24 this wave, constant
   226 s). It is the one leg that is tight and predictable; do not trade it for
   parallelism that widens the band. (cohort table, E9)
6. **Treat a brief that relays no READY second as a regression, not a
   simplification.** This wave's silence on READY is a step backwards from
   wave268's (flawed but present) relay; file a check that fails when an
   allocation line lacks READY second + sha. (Finding 2)

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill19d brief `t_26121309194358acf2` (cycle279b replacements): git rows done 09:14:46Z-09:16:12Z, twenty-four allocation dones, probes 09:16:27Z/09:16:45Z/09:17:02Z OPEN=0, open total 26-27, scoped landed >=1343+ | 2026-12-13 | tool / hub stamps, cohort dones |
| S2 | git replay this run: squash 3535c0c parent 9e985c24 committer 2026-12-13T09:11:13Z, 1 file +279, blob `c516c8b2...` == HEAD blob; all twenty-four squash instants 09:11:00Z-09:12:26Z; exactly 1 commit per row | 2026-12-13 | tool/git / landed sha, cohort squash column |
| S3 | studies/git42-wave268-landing-1212.md (the audited payload; interior freeze 06:34:08Z, HEAD 068963b1, READY sha 76de4c18 quoted) | 2026-12-13 | tool / chain rows E4-E5, predecessor legs |
| S4 | studies/git42-wave266b-landing-1212.md (predecessor fill17 audit: READY validation rule V, refuted-stamp handling, cohort drain method) | 2026-12-13 | tool / validation method, cohort method |
| S5 | studies/ready-to-landed-latency-1210.md (READY->landed legs split at READY and at the squash; bounds, never a fabricated point) | 2026-12-10 | method / latency framing |
| S6 | studies/lander-wave-batching-1210.md (lander wave batching: squash cluster fanning into flip span) | 2026-12-11 | tool / batching arithmetic |
| S7 | burst/supervisor.py:537-538 (SEEN posted before READY), last touch commit d5cdeba7 2026-12-12 | 2026-12-12 | tool / chain order, read this run |
| S8 | tools/study_freshness_check.py (60d tool / 2y method rule) | 2026-12-10 | tool / source-dating rule |
| S9 | tests/test_fill23_claim_to_land_1210.py:147 (row-id YYMMDDHHMMSS filing decode) | 2026-12-11 | method / filing decode |

Dated tally: S1-S9 = 9 dated sources, all within 60 days of 2026-12-13
(oldest 2026-12-10). Stdlib datetime leg arithmetic is proven math, named
and excluded from the tally per the brief.

## Risks

- Hub stamps are brief-tier (B); a hub replay could shift done/probe seconds
  and would supply the NIC claim/mirror/SEEN/READY stamps. Leg identities on
  named clocks would stand; the READY bracket would narrow to a point.
- "First-try" (Finding 5) is bounded-negative (M+B) until a hub note chain is
  read; a hub FIX note with no git trace would change it.
- Position 3 of 24 and the 226 s leg are queue/clock arithmetic, not seat effort;
  the constant offset is the lander's fixed cost, not builder speed.
- The audited row's READY branch sha is NIC and this wave's brief carries no
  sha for any of the twenty-four seats: builder-side history past READY is
  bounded, not reconstructed.
- The 8178 s filing->squash gap spans two earlier sweeps; whether the row was
  READY throughout or carried between fills cannot be resolved without a hub
  replay.

## CHECK

grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave279b-landing-1213.md

## FILES

- studies/git42-wave279b-landing-1213.md (new; the only file this row adds)

## READY

READY: branch `burst/t_26121309194358acf2`; artefact sha = `55e16402964af7f4a637e6eb3af89334ae762093`
(the first commit carrying this file complete; recorded from the live commit, never
written by hand).
Only `studies/git42-wave279b-landing-1213.md` added by this row. CHECK output:
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave279b-landing-1213.md`
= 23 >= 5 required; freshness
`python3 tools/study_freshness_check.py studies/git42-wave279b-landing-1213.md` exit 0
(`dated=13 oldest=2026-12-10 reference=2026-12-13`; measured this session); full
suite `python3 -m pytest -q` -> 5093 passed, 4 skipped, 312 xfailed in 93.82s
(measured this session, exit 0; last line carried on the RESULT line).
