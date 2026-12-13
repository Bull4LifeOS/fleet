# git42 wave266b landing audit: filed 05:44:39Z (D) -> squash ab27b9cd 06:11:14Z (M) -> done 06:14:37Z (B); position 1 of 17 by squash and by flip, squash->done 203 s (band 203-252 s, median 247 s); no READY second or sha relayed for git42 while git21's line relays the full chain

Study date: 2026-12-13
Seat: git42
Slug: git42-wave266b-landing-1212
FILES: studies/git42-wave266b-landing-1212.md (this file only)
Audited row: t_2612130544390ea60e [fill22c], payload studies/git42-wave263-landing-1212.md
This row: t_26121306224394c05d [fill17], branch burst/t_26121306224394c05d

## Stand-down check

- Allocated path absent in working tree and in `git log --all` at first freeze
  2026-12-13T06:34:08Z (`ls` exit 2, measured this run, M). No wave266b study
  exists in this clone, so no stand-down.
- `git status --porcelain` at first freeze showed one pre-existing unstaged
  harness edit (`M opencode.json`, not this row's work, excluded from the commit).
  This change set is only the file named above.

## Freeze times (each stated where used, never pooled)

- Brief freeze (B): the fill17 brief (cycle266 replacements) relays the burst_lander
  sweep done_at 06:14:37Z-06:16:07Z on 2026-12-13, leader probes 06:16:59Z and
  06:19:38Z each OPEN=0 with an identical zero-set, and scoped landed >=1306
  (cycle266). Date 2026-12-13 is assigned to clock-only B stamps because the M
  squash committer stamps below bracket them on that date; stated once here.
- Repo freeze (M): HEAD 7b204c92b2fc3cfe3efba6d22895582a66932f81 on branch
  burst/t_26121306224394c05d; the audited squash ab27b9cd is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (M): 2026-12-13T06:34:28Z (`date -u`, before the first edit).

## Provenance key

- B = brief-relayed hub clock (no live board read is claimed; hub note instants
  are not in this clone — `burst/supervisor.py:102-106` `notes_of` drops `at`).
- M = measured in this worktree this run (git replay, `date -u`).
- D = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC, method in
  `tests/test_fill23_claim_to_land_1210.py:147`) or stdlib datetime arithmetic
  on named instants (proven math, excluded from the source tally).
- P = quoted by a landed file in this clone (the wave263 payload).
- NIC = not in evidence available here; never guessed.

## STUDY note (5 parts, before first edit)

- ASKS: audit git42's just-landed fill22c row t_2612130544390ea60e (payload
  studies/git42-wave263-landing-1212.md, done 06:14:37Z on 2026-12-13): its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX
  rounds, its place in the seventeen-seat sweep, then >=5 dated sources and a
  ranked fleet lesson (first = do first).
- BEST: extend this seat's own audit chain (wave257 -> wave263 -> this file)
  instead of rebuilding it. What is new here: (a) git42 is position 1 of 17 by
  both squash and flip with the cohort-minimum 203 s squash->done leg, inside a
  tight 203-252 s band (median 247 s) — not the widened 225-525 s band measured
  in the same-day wave266 (fill20c) sweep; (b) the fill17 brief relays no READY
  second or sha for git42 (nor for fifteen of the other sixteen seats), while
  git21's line relays the complete chain BURST404 05:27:32Z -> mirror 05:31:29Z
  -> SEEN+READY 05:57:42Z sha ed529710291c, proving the relay format exists;
  (c) READY->LANDED for git42 is therefore a band bounded by filing and squash,
  not a point — the honest quote is filed->squash 1595 s + squash->done 203 s.
- DATA: (a) brief clocks (B): git42 done 06:14:37Z, no claim/404/mirror/SEEN/
  READY second or sha on the git42 line; seventeen done stamps spanning
  06:14:37Z-06:16:07Z; git21 BURST404/mirror/SEEN+READY/sha ed529710291c on its
  line; probes 06:16:59Z/06:19:38Z OPEN=0; scoped landed >=1306; (b) measured
  (M): squash ab27b9cd (author == committer 2026-12-13T01:11:14-05:00 =
  2026-12-13T06:11:14Z, 1 file +174), blob at squash == blob at HEAD
  (17dfdea89ac2319979dd033caf23348877b90b7c), ancestor exit 0, exactly 1 commit
  in `--all` names the audited row, all seventeen cohort squashes replayed the
  same way; (c) code form (M): `burst/supervisor.py:537-538` SEEN-then-READY.
- PLAN: evidence table with a tier per cell and the three shas/clocks never
  merged; split chain arithmetic at the squash; seventeen-seat cohort table
  (brief dones + git squash instants) with FIFO and span tests; git21 contrast
  leg; ranked conclusion; dated source tally; CHECK, freshness and suite run by
  the checker sub-agent and re-run here; commit only this file.
- DONE-10/10: evidence table + >=5 dated sources + ranked conclusion present,
  stand-down checked, CHECK grep >=5, freshness exit 0, suite green, only this
  file in the commit, READY block names branch + sha + CHECK output.

## Question

For git42's fill22c row t_2612130544390ea60e, flipped done at 06:14:37Z on
2026-12-13 (squash ab27b9cd at 06:11:14Z): what does its note chain prove,
what is the READY->LANDED latency as a point or a band, was it first-try or
FIX rounds, where did it sit in the seventeen-seat sweep, and what should the
fleet do first so the next row's largest leg is auditable?

Answer in its own terms: READY->LANDED is **not a point** on the relayed
evidence — no READY second is relayed for git42 — so the quotable split is
filed->squash 1595 s (D+M) + squash->done 203 s (M+B) = filed->done 1798 s,
closing exactly. The one rule that decides what matters here is to quote each
leg on its own named clock and never pool a missing READY stamp into an
invented latency: the only READY->LANDED statement the evidence supports is
the band 203 s (READY at squash) to 1798 s (READY at filing), and the binding
gap is the unrelayed READY/mirror seconds, not the lander, whose flip leg this
wave is tight (203-252 s, median 247 s) with git42 first at 203 s.

## Evidence boundary

Hub notes are not directly readable from this worktree. The chain rests on the
fill17 allocation (B) for hub stamps, git replay (M) for the landed payload,
and the payload's own restatements (P). Claim, BURST-404, BRIEF-MIRROR,
AGENT-PULSE, SEEN, READY-at/by/sha and any FIX stamps for git42 are NIC: the
brief relays only done for this seat, and absence of FIX in the allocation
line is not proof of none on the hub. Every latency names its endpoint tiers.

## Evidence table

| # | Chain step | Value / instant (UTC) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | This file; slug `studies/git42-wave266b-landing-1212.md` | ABSENT before writing; `git log --all -- <file>` = 0 lines | M | no stand-down; first writer of this slug | — |
| E2 | Audited row `t_2612130544390ea60e` filed | 2026-12-13T05:44:39Z (row-id digits `261213054439`) | D | the filing clock the age legs are measured from | when any seat claimed the row (claim instant NIC) |
| E3 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | no seconds relayed for git42 (contrast git21: BURST404 05:27:32Z -> mirror 05:31:29Z, B) | B (negative) | the chain entered the relay at done for this seat | any hub second for these legs (NIC) |
| E4 | SEEN (pytest) then READY | no SEEN or READY second relayed for git42; push path posts `SEEN: pytest on the branch: ...` then `READY <branch> <sha[:12]>` (`burst/supervisor.py:537-538`, M code); payload interior: worktree first measured 05:49:16Z at HEAD 068963b1 (P, wave263 file lines 12, 27-28) | M (code) + P (interior) + B (negative) | a SEEN preceded READY on the push path; work was underway by 05:49:16Z, 277 s after filing | the READY second, its sha, or pytest start/end (NIC) |
| E5 | READY at/by/sha | by git42 (seat identity, B); at and sha NIC — brief relays no READY sha for git42 (contrast git21 sha ed529710291c, B); the wave257 READY sha 76de4c18 quoted inside the payload (P) is that older row's object, absent here (`git cat-file -t` fatal, exit 128, M) | B + P + M | a checked READY existed before the squash; the three shas (E5 interior, squash E6) are different objects and are never merged | either builder commit in this clone; a relayed tip sha for this row |
| E6 | Landed squash (payload) | `ab27b9cd3ac2696f8b6ec006fc5f35585c04a5e0`, parent `6d15f914`, author == committer 2026-12-13T01:11:14-05:00 = 2026-12-13T06:11:14Z, 1 file +174 (`studies/git42-wave263-landing-1212.md`) | M | the landed vehicle, its identity and commit-made clock; subject names the audited row | the LANDED-recorded instant (E7 is a different clock) |
| E7 | Squash equivalence | blob `17dfdea89ac2319979dd033caf23348877b90b7c` at `ab27b9cd` == blob at HEAD `7b204c92`; ancestor exit 0; exactly 1 commit in `--all` names the audited row | M | nothing was lost after landing; payload persists byte-for-byte to this freeze | equality against the builder's original bytes (E5 object absent) |
| E8 | LANDED note / done_at | sha `ab27b9cd`, at 2026-12-13T06:14:37Z | M (sha) + B (at) | the flip that zeroed git42, first of the seventeen; squash->done = 203 s | hub seconds beyond the relayed `done_at` |
| E9 | READY->LANDED | band only: 203 s (READY at squash) to 1798 s (READY at filing); no point exists on relayed evidence | B + M + D | the honest bounds; the 203 s floor is the measured flip leg | a point latency or a seat-speed reading (NIC READY second) |
| E10 | Age total | filed -> LANDED = 1798 s (29m58s) = filed->squash 1595 s (88.7%) + squash->done 203 s (11.3%); interior P anchor: filing -> first measured 05:49:16Z = 277 s | D + B + P + M | where the row's life went at relay granularity; the identity closes exactly | claim-wait vs seat work inside the 1595 s (NIC, E3/E4) |
| E11 | Cohort position | position 1 of 17 by squash and by flip; squash->done 203 s is the cohort minimum (band 203-252 s, median 247 s) | B + M | git42 led the drain on both git-side and hub-side orders, which agree 17/17 | seat effort (position is queue order) |
| E12 | First-try / FIX | exactly 1 squash names the row (M); this brief relays no FIX for git42 | M + B | bounded negative: no FIX recorded after READY stood at flip time | a hub FIX note with no git trace |
| E13 | Zeroing probes + refill | git42 done+142 s (06:16:59Z) and done+301 s (06:19:38Z), OPEN=0 each, 159 s apart (B); this row filed 2026-12-13T06:22:43Z (D, digits `261213062243`) = 486 s after git42's flip, 185 s after probe 2 | B + D | the seat stayed zeroed across the probe pair; the refill trailed probe 2 by 185 s | the trigger instant inside the probe->filing interval |

Note the three different shas/clocks that must not be conflated: the READY
branch sha (E5, NIC for this row), the landed squash sha (E6, M), and hub
done (E8, B). The wave257 sha 76de4c18 inside the payload is a fourth, older
object quoted by the payload for its own subject row.

## Chain arithmetic (D, stdlib `datetime`, 2026-12-13) — disjoint legs only

| Leg (one named clock each) | Seconds | Share of filed->done |
|---|---:|---:|
| Filed (E2, D) -> squash (E6, M) | **1595** (26m35s) | 88.7% |
| Squash (E6, M) -> LANDED done (E8, B) | **203** (3m23s) | 11.3% |
| Filed -> LANDED (total) | **1798** (29m58s) | 100% |
| READY -> LANDED (band, E9) | 203 to 1798 | — |

The identity closes exactly (1595 + 203 = 1798). The 203 s flip leg sits at
the cohort minimum of a tight 203-252 s band (median 247 s) — compare the
same-day wave266 (fill20c) sweep where the flip band widened to 225-525 s
(median 412 s, studies/git47-wave266-landing-1212.md): the flip band must be
re-measured every wave, never carried forward (S4, S5).

Git21 contrast leg (the one fully relayed chain in this brief, all B+M):
BURST404 05:27:32Z -> BRIEF-MIRROR 05:31:29Z = 237 s; mirror -> SEEN+READY
05:57:42Z = 1573 s; READY (sha ed529710291c) -> squash b7ca6f4c 06:11:45Z
(M) = 843 s; squash -> done 06:15:53Z = 248 s; READY->done = 1091 s. Git21
proves the relay can carry every second this audit needs; git42's line simply
does not.

## Cohort: the seventeen fill17 seats (done order; done tier B, squash tier M)

All seventeen squashes replayed this run (`git log --all --grep=<row id>` per
row, exactly 1 commit each). Squash order == done order **17/17**. Squash span
**41 s** (06:11:14Z-06:11:55Z) compresses into the done span **90 s**
(06:14:37Z-06:16:07Z, identical to the brief intro window); squash->done falls
203 s -> 252 s across done order because the flips batch after the cluster.
No READY second is relayed for any of the seventeen except git21, so no
READY-order or READY->done cohort statistic exists this wave — named, not
smoothed over.

| Pos | Seat | Squash (M) | Done (B) | Squash->done s |
|---:|---|---|---|---:|
| 1 | **git42** | **06:11:14** | **06:14:37** | **203** |
| 2 | git32 | 06:11:16 | 06:14:42 | 206 |
| 3 | git15 | 06:11:18 | 06:14:47 | 209 |
| 4 | git23 | 06:11:21 | 06:15:20 | 239 |
| 5 | git33 | 06:11:25 | 06:15:29 | 244 |
| 6 | git30 | 06:11:27 | 06:15:32 | 245 |
| 7 | git35 | 06:11:29 | 06:15:36 | 247 |
| 8 | git14 | 06:11:32 | 06:15:39 | 247 |
| 9 | git16 | 06:11:34 | 06:15:41 | 247 |
| 10 | git19 | 06:11:39 | 06:15:48 | 249 |
| 11 | git17 | 06:11:41 | 06:15:50 | 249 |
| 12 | git21 | 06:11:45 | 06:15:53 | 248 |
| 13 | git20 | 06:11:47 | 06:15:55 | 248 |
| 14 | git13 | 06:11:49 | 06:15:58 | 249 |
| 15 | git27 | 06:11:51 | 06:16:01 | 250 |
| 16 | git25 | 06:11:53 | 06:16:04 | 251 |
| 17 | git22 | 06:11:55 | 06:16:07 | 252 |

Derived cohort numbers (recomputed this run): squash span 41 s; done span
90 s; squash->done band 203-252 s, median 247 s, mean 240.2 s (git42: 203 s,
the minimum, by 3 s over git32 at 206 s — a first-position reading, not a
seat-speed win). Filing decode for the cohort (D): sixteen rows filed
05:44:02Z-05:44:39Z, git21 earlier at 05:26:30Z after its 404 wait.

## Findings

1. **READY->LANDED is a band, not a point, for 16 of 17 seats this wave.**
   Only git21's line relays a READY second (05:57:42Z, sha ed529710291c, B),
   giving its 1091 s READY->done point. For git42 the evidence supports only
   203-1798 s (E9). Any audit that quotes a point latency for the other
   sixteen invents the READY stamp.
2. **The flip leg is tight again and git42 leads it.** Squash->done spans
   203-252 s (median 247 s) with squash order == done order 17/17 — the
   opposite shape from the fill20c sweep hours earlier (225-525 s, median
   412 s). The 41 s squash cluster fanning into a 90 s flip span is lander
   batching arithmetic (S5, S6), so the band is a per-wave measurement, not a
   constant to carry forward.
3. **The unsplit head block dominates the row's life and stays unsplit.**
   Filed->squash is 1595 s (88.7% of filed->done); inside it, claim, mirror,
   work and pytest cannot be separated for git42 because no second is relayed
   (E3/E4), while git21's line splits its mirror leg at 237 s. The wave263
   audit of this seat's predecessor found the same NIC block (3743 s
   404->READY); two waves later the relay still does not carry it for git42.
4. **First-try in the bounded sense.** Exactly one squash names the row (M)
   and the brief relays no FIX step for git42 (B). Per the house definition
   (no FIX after READY = first-try land; S5) the honest claim is "no FIX
   recorded", tiers M+B — not proof that no hub FIX note exists.
5. **Clock conflation remains the measurement trap.** Decode (D), squash
   committer (M) and hub done (B) differ by construction; the payload's
   interior wave257 sha (76de4c18, P, absent in clone) is a fourth object.
   Pooling any two misstates legs by up to the full 203 s flip.

## Ranked conclusion (first = do first)

1. **Relay a READY second and sha on every fill allocation line, as git21's
   line already does (SEEN+READY 05:57:42Z, sha ed529710291c).** This wave
   16 of 17 seats have no quotable READY->LANDED point at all; one relayed
   second per row converts the dominant 1595 s head block (88.7% of git42's
   life) from NIC into split legs. First executable step: add `READY <at>
   <sha12>` from the hub READY note to the fill-brief template before the next
   replacement cycle. (2026-12-13, Findings 1 and 3)
2. **Validate relayed stamps at brief generation (`filed <= READY <= squash`)
   and flag failures REF by name.** The fill20c sweep hours earlier carried
   two refuted READY stamps (git10, git18); this wave's single relayed READY
   (git21) validates, but the check belongs in the builder, not each audit.
   (2026-12-13, Finding 1; studies/git47-wave266-landing-1212.md)
3. **Quote READY->LANDED only split at the squash, and re-measure the flip
   band every wave.** This wave: filed->squash 1595 s + squash->done 203 s;
   flip band 203-252 s (median 247 s) vs 225-525 s (median 412 s) in the
   fill20c sweep the same day. A carried-forward band misstates every flip.
   (2026-12-13, Finding 2)
4. **Stamp the mirror leg on the row (claim/BURST-404 second + BRIEF-MIRROR
   second).** Git21's 237 s 404->mirror leg is measurable only because its
   line relays both seconds; git42's predecessor wave263 audit found a
   3743 s unsplit 404->READY block for this seat. (2026-12-13, Finding 3)
5. **Keep the identical probe pair after every zeroing flip and record FIX
   rounds explicitly in allocation lines.** Here: probes at done+142 s and
   done+301 s, OPEN=0 each, refill filed +185 s after probe 2 — the only
   evidence a seat stayed zeroed. "No FIX recorded" (tier B) plus the
   one-squash count (tier M) is the honest first-try grade. (2026-12-13,
   Findings 4-5)

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill17 brief `t_26121306224394c05d` (cycle266 replacements): git42 done 06:14:37Z, seventeen allocation dones, git21 BURST404 05:27:32Z -> mirror 05:31:29Z -> SEEN+READY 05:57:42Z sha ed529710291c, probes 06:16:59Z/06:19:38Z OPEN=0, scoped landed >=1306 | 2026-12-13 | tool / hub stamps, cohort dones |
| S2 | git replay this run: squash ab27b9cd parent 6d15f914 committer 2026-12-13T06:11:14Z, 1 file +174, blob == HEAD blob; all seventeen squash instants 06:11:14Z-06:11:55Z; exactly 1 commit per row | 2026-12-13 | tool/git / landed sha, cohort squash column |
| S3 | studies/git42-wave263-landing-1212.md (the audited payload; interior freeze 05:49:16Z, HEAD 068963b1, wave257 READY sha 76de4c18 quoted) | 2026-12-13 | tool / chain rows E4-E5, predecessor legs |
| S4 | studies/git47-wave266-landing-1212.md (same-day fill20c sweep audit: flip band 225-525 s median 412 s, two REF READY stamps git10/git18, READY validation rule) | 2026-12-13 | tool / peer method, flip-band contrast |
| S5 | studies/ready-to-landed-latency-1210.md (READY->landed legs split at READY and at the squash; bounds, never a fabricated point) | 2026-12-10 | method / latency framing, Findings 1-2 |
| S6 | studies/lander-wave-batching-1210.md (lander wave batching: squash cluster fanning into flip span) | 2026-12-11 | tool / batching arithmetic |
| S7 | burst/supervisor.py:537-538 (SEEN posted before READY), last touch commit d5cdeba7 2026-12-12 | 2026-12-12 | tool / chain order, read this run |
| S8 | tools/study_freshness_check.py:5,30 (60d tool / 2y method rule), last touch commit 1a4a4c6 2026-12-10 | 2026-12-10 | tool / source-dating rule |
| S9 | tests/test_fill23_claim_to_land_1210.py:147 (row-id YYMMDDHHMMSS filing decode), last touch commit ba08c52 2026-12-11 | 2026-12-11 | method / filing decode |

Dated tally: S1-S9 = 9 dated sources, all within 60 days of 2026-12-13
(oldest 2026-12-10). Stdlib datetime leg arithmetic is proven math, named
and excluded from the tally per the brief.

## Risks

- Hub stamps are brief-tier (B); a hub replay could shift done/probe seconds
  and would supply the NIC claim/mirror/SEEN/READY stamps. Leg identities on
  named clocks would stand; the READY band would narrow to a point.
- "First-try" (Finding 4) is bounded-negative (M+B) until a hub note chain is
  read; a hub FIX note with no git trace would change it.
- Position 1 of 17 and the 203 s minimum are queue/clock arithmetic, not seat
  effort; the 3 s margin over git32 is inside relay rounding.
- The payload builder sha for this row (E5) is NIC and the wave257 interior
  sha is absent in clone (`cat-file` fatal, M): builder-side history past
  READY is bounded, not reconstructed.

## CHECK

grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave266b-landing-1212.md

## FILES

studies/git42-wave266b-landing-1212.md
