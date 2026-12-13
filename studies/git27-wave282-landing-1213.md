# git27 wave282 landing 1213: subject row t_26121309143391a00c done 2026-12-13T09:57:57Z — READY->LANDED is a bracket [134, 2604] s (no claim/mirror/SEEN/READY second relayed in the fill19f allocation; commit->done 134 s), landed commit c1d3673 at 09:55:43Z, position 4 of 4 in the 09:57:50Z-09:57:57Z wave282 sweep, first-try on main, PASS-EQUIV holds (squash == HEAD == local main == origin/main, blob 11f3c6c), and the payload's READY stanza is the branch-only PENDING form

Study date: 2026-12-13

Slug: `git27-wave282-landing-1213` · Seat: git27 · This row: `t_261213100742afc201` (SL-GOAL fill19f, cycle282 replacement; filed 2026-12-13T10:07:42Z by row-id decode) · Subject row: `t_26121309143391a00c` (SL-GOAL study `git27-wave279-landing-1213` [fill19c], filed 2026-12-13T09:14:33Z by row-id decode; hub done 2026-12-13T09:57:57Z per this row's fill19f brief allocation) · Landed commit in clone: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (git-measured this run; committer 2026-12-13T09:55:43Z; parent `7793766` = git22's fill19d squash; == HEAD == local `main` == `origin/main` at this freeze; blob `11f3c6c642833d3984eb9ee19c93592b6af9bfcf` equals HEAD's blob for `studies/git27-wave279-landing-1213.md`) · No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second or sha is relayed for this seat in the fill19f allocation, so those legs are NIC (ordering only); the subject payload's READY stanza (`studies/git27-wave279-landing-1213.md` READY section) is the branch-only PENDING form that mis-parses as a machine note (measured, §Findings 3).

FILES: studies/git27-wave282-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git27-wave282-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git27-wave282-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The in-tree siblings
`studies/git24-wave279-landing-1213.md` (git24, fill19c),
`studies/git21-wave279b-landing-1213.md` (git21, fill19d) and
`studies/git22-wave279b-landing-1213.md` (git22, fill19d) are the wave282
sweep's other three subject payloads — cohort evidence, not slug collisions.
The pre-existing harness `opencode.json` modification was present before this
row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/` lists `study_freshness_check.py`
only, so `tools/test_study_door.py` -> absent (exit 2), the same absence
recorded in-tree at `studies/git27-wave279-landing-1213.md:21-28` and
`studies/git27-wave269-landing-1213.md:21-27`. Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes.

- **ASKS:** One new file `studies/git27-wave282-landing-1213.md` auditing
  seat git27's just-landed row `t_26121309143391a00c` (done
  2026-12-13T09:57:57Z, zeroing the seat in the 09:57:50Z-09:57:57Z sweep
  with git21/22/24): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  ranked fleet lesson (first = do first). Cite row ids + note timestamps;
  state freeze times; never invent numbers. Restores open >=50 and
  every-seat >=1 per the brief's intent. Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha; only this file
  committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full
  suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/A/P/NIC),
  freeze-times block, blob-equality proof, sweep-position pricing and scored
  ranked lessons come from the subject payload itself,
  `studies/git27-wave279-landing-1213.md` (2026-12-13) — the very artefact
  this cycle audits — and the sibling `studies/git24-wave279-landing-1213.md`
  (2026-12-13, same sweep). Gaps only this file fills: (1) the subject row is
  this seat's own prior study row (fill19c), so the audit is again recursive
  — the row that studied wave279's landing now lands in the wave282 sweep,
  and its interior chain (claim/mirror/pulse/SEEN/READY) is NIC, so
  READY->LANDED is the bracket [134, 2604] s rather than a point; (2) the
  landed commit `c1d3673` is simultaneously HEAD, local `main` and
  `origin/main` at this freeze (measured), the strongest PASS-EQUIV form
  seen on this seat's line; (3) the sweep is four seats in six commit
  seconds (09:55:37Z-09:55:43Z) with zero in-window ride-alongs, the
  tightest commit span measured on this seat, against wave279's nineteen
  seats in 55 s with two ride-alongs; (4) the three sibling payloads carry
  three further READY-stanza forms (two embedded freeze-HEAD shas that
  resolve to off-row commits, one hygiene table with no stanza), so the
  hub-form READY note is 0 of 4 this wave.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (freeze `date -u` recorded in
  §CHECK output, 2026-12-13T10:55:59Z + this file's commit). Git (tier M):
  landing commit `c1d3673` (author == committer B4L Fleet,
  2026-12-13T09:55:43Z; parent `7793766`; 1 file, +427 insertions,
  `studies/git27-wave279-landing-1213.md`; blob `11f3c6c` equals HEAD's
  blob; `origin/main` and local `main` both == `c1d3673`; exactly one commit
  in `--all` names the subject row id; no `burst/t_26121309143391a00c` ref in
  any remote or local branch list, so no renewal commit and no branch-tip
  candidate). Brief relays (tier B): subject done 09:57:57Z; sweep window
  09:57:50Z-09:57:57Z with sibling dones 09:57:52Z (git21), 09:57:55Z
  (git22), 09:57:50Z (git24); steady state at this filing (20 claimed
  BURST-404 all mirror-pending with 0 conversions this cycle, 31 todo
  backlog, 0 blocked git, 0 zero before this filing, 4 landings since 09:57
  by git21/22/24/27). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or
  READY second/sha is quoted for this seat (NIC). Intervals derived with
  stdlib `datetime`; every value in this file re-computed, none copied
  unverified except where tiered P/A.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash
  (resolve, ancestor, subject, parent, single file, blob vs HEAD vs main vs
  origin/main, builder-commit negative, branch-absence negative) and the
  three sibling squashes of the same sweep; (2b) verify no ride-along
  commits inside the window; (3) decode all row ids and compute every leg
  with stdlib `datetime`; (4) price the four-seat cohort (commit/done order,
  lags, spans, dwell) and the zero->refill cadence against the wave279
  comparator; (5) grade the four payload READY stanzas against squash, the
  hub note form and `superleader/ready_note.py:parse` with measured output;
  (6) score the fleet lessons with criteria stated first; (7) hand CHECK,
  freshness and the full suite to the checker sub-agent; (8) commit only
  this file by explicit `studies/` path.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->LANDED as the bounded bracket [134, 2604] s with its M bounds
  (filed <= READY <= commit <= done) shown, the NIC interior named and never
  pooled; first-try stated as a bounded negative with the hub-side FIX
  caveat; cohort table complete 4/4 with commit/done order measured;
  payload stanza finding stated with source file:line and parser output;
  ranked conclusion with winner first; `git status` shows only this studies
  file staged; full suite green.

## Question

Seat git27's subject row `t_26121309143391a00c` — the fill19c row that wrote
`studies/git27-wave279-landing-1213.md` (427 lines) — was filed at
2026-12-13T09:14:33Z, landed as commit `c1d3673` at 09:55:43Z, and flipped
done at 09:57:57Z, 4th of 4 seats zeroed by the wave282 sweep (done window
09:57:50Z-09:57:57Z, alongside git21/22/24; this replacement row was filed
10:07:42Z). This row's brief quotes no claim/mirror/pulse/SEEN/READY second
for it. What chain legs are repo-provable, what is READY->LANDED and what is
it made of, was it first-try, and do the four payload READY stanzas now pass
a machine read?

Answer: The landed content is stable everywhere measured (commit
`c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, simultaneously HEAD, local
`main` and `origin/main` at freeze, blob-equal to HEAD). The interior chain
(claim/BURST-404/mirror/pulse/SEEN/READY) is NIC for this seat in this
clone: the fill19f brief relays no claim, mirror, pulse, SEEN or READY
second, and the board DB is gitignored, so READY->LANDED is not a point —
it is the bracket [134, 2604] s bounded by the measured squash (09:55:43Z)
and the filing (09:14:33Z). First-try is a bounded negative: exactly one
landed squash names the row in `--all`, no builder commit and no renewal
branch survive in-clone, and no FIX note is relayed. The payload's READY
stanza is the branch-only PENDING form — honest (no other commit's sha is
cited as this row's head) but machine-unreadable: `ready_note.parse` on the
stanza text returns branch `branch` and sha = the row's branch id, a
mis-read measured this run (§Findings 3). The same sweep's other three
payloads split three further ways (two resolving freeze-HEAD shas, one no
stanza at all), so the hub form `READY <branch> <sha12>` holds across 0 of
4 payloads. Cohort: git27 is 4th in commit order and done order (identical
4/4, 0 inversions); its 134 s commit->done lag is the lander's post-commit
wait, +0.5 s over the 4-seat median of 133.5 s.

## Freeze times (stated once, never pooled or smoothed)

- Subject row filed: 2026-12-13T09:14:33Z (D, row-id decode
  `t_26121309143391a00c`)
- Claim / BURST-404 origin: not stated in the fill19f allocation for git27
  (NIC; the brief's steady-state line's 20 claimed BURST-404 rows are other
  rows, all mirror-pending — not this subject)
- BRIEF-MIRROR / AGENT-PULSE notes: n/p (NIC; no seconds quoted for this seat)
- SEEN note (pytest line) + READY note: n/p (NIC; no instant quoted for this
  seat in the fill19f allocation; the payload's own pytest tail is in-artefact,
  E4, not a hub second)
- Landed commit `c1d3673`: 2026-12-13T09:55:43Z (M, committer
  2026-12-13T04:55:43-05:00, parent `7793766`)
- Wave282 flip window: 2026-12-13T09:57:50Z-09:57:57Z (B, four quoted
  `done_at` seconds: git24 09:57:50Z, git21 09:57:52Z, git22 09:57:55Z,
  git27 09:57:57Z)
- Subject hub LANDED note (`done_at`): 2026-12-13T09:57:57Z (B, this row's
  brief)
- This study row filed: 2026-12-13T10:07:42Z (D, row-id decode
  `t_261213100742afc201`); sibling fill19f worktree branches
  `burst/t_2612131007377ea1ea`, `burst/t_261213100738100e5e`,
  `burst/t_261213100740ded474` exist at this freeze (M, `git branch -a`),
  all sitting at `c1d3673` with no commits of their own (M), decoding to
  filings 10:07:37Z / 10:07:38Z / 10:07:40Z (D) — per-seat pairing with
  git21/22/24 is not provable in-clone (NIC)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, freeze by
  `date -u` see §CHECK output; local `main` and `origin/main` the same sha
  (M)
- Off-main tail at freeze: six further study commits dated
  2026-12-13T10:28:40Z-10:33:56Z from the 09:14/09:19 filing waves
  (fill19c git17 `be0614c` 10:28:40Z; wave279b git38 `1be020f` 10:29:18Z;
  fill19e git44 `6fb373a` 10:28:57Z, git23 `6e460f1` 10:33:22Z, git26
  `9d04a80` 10:30:12Z, git29 `4b3c32e` 10:33:56Z) are reachable only via
  `--all`, none an ancestor of HEAD (M) — outside the wave282 window,
  named for the denominator bound (E13)
- Scoped landed: not quoted for cycle282 (NIC); the subject payload quoted
  >=1364 for cycle269 and the fill19c brief's steady state at 09:14Z (20
  claimed 404s / 31 todo / 0 blocked git / 0 zero before this filing) is
  relayed as written (B)

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/
`branch -a`/blob ids, plus a parser run in this clone).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub
note instants are not in this clone — the board dir is gitignored and
`notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or
stdlib-`datetime` arithmetic from named instants.
**A** = in-artefact text (M because inside the landed blob; its identity
graded against git and the parser, not trusted).
**P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.
**REF** = brief-relayed stamp refuted by D/M ordering on the same row (named,
excluded from every point/band it would corrupt, never silently corrected).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha
it claims is agent-stated); **D** = derived by stdlib subtraction or row-id
decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:14:33Z | D (decode `t_26121309143391a00c`) | Filing instant; filed->done row age 2604 s; filed 55 s after the wave279 probe-driven fill19c cluster minute (git24 filed 09:14:32Z, same fill19c cut) | When git27 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git27 | NIC (fill19f allocation relays no claim second for this seat) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-106`) |
| E4 | SEEN note (pytest line) | hub note n/p; payload's own tail `5093 passed, 4 skipped, 312 xfailed in 71.55s (0:01:11)` (`studies/git27-wave279-landing-1213.md:410`, in the landed blob) | NIC (hub second) + A (tail) | The row's branch passed the suite at its freeze — the same string class the hub SEEN note carries (`SEEN: pytest on the branch: %s`, `burst/supervisor.py:537`); the suite state at READY time | The SEEN second itself; the agent-second and model the SEEN note would carry (hub-side) |
| E5 | READY note at/by/sha | relayed second/sha: none; payload stanza `READY: branch `burst/t_26121309143391a00c` @ (HEAD at this row's freeze; this READY line lands in the follow-up commit ...)` (`studies/git27-wave279-landing-1213.md` READY section) | B/NIC (relay) + A (text, identity graded M) | Branch names this row (correct); no sha at all — the sha slot is PENDING, honest about self-reference (a payload cannot contain its own commit sha); `ready_note.parse` mis-reads it (branch `branch`, sha = the branch id), so it is not a machine note | That any hub READY note carried this text — the hub note is NIC and its form is `READY <branch> <sha12>` (`burst/supervisor.py:538`, `superleader/ready_note.py:49-65`); any READY->LANDED point |
| E6 | Landed commit = pushed tip | `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, committer 2026-12-13T09:55:43Z, parent `7793766` (git22's squash), 1 file / 427 insertions, ancestor of HEAD, blob `11f3c6c` == HEAD blob, == local `main`, == `origin/main` | M | The content every measured ref carries; push instant floor; PASS-EQUIV in the strong form (landed bytes == main bytes; builder bytes unreplayable); filed->commit = 2470 s (E1+E6) | The push second itself; the builder's pre-squash bytes (no embedded sha, E5) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T09:57:57Z | B (brief) | Flip instant; commit->done = 134 s (E6+E7); position 4/4 in done order; filed->done = 2604 s (E1+E7) | The sha it quotes (NIC; must be `c1d3673` — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 landed squash (`c1d3673`) names the row in `--all`; 0 builder commits name the row; no `burst/t_26121309143391a00c` ref in `git branch -a` (local or remote); no FIX in the relay; same shape for all 4 cohort rows (1 squash each, measured) | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed | A per-row first-try verdict for the hub chain; builder==squash blob identity; a hub-side FIX note with no new commit is invisible |
| E9 | Wave position | 4 of 4 in wave282 (commit and done orders identical, 4/4; 0 inversions); parent chain `b06ae75` (git24, 09:55:37Z) -> `4cf2b4f` (git21, 09:55:39Z) -> `7793766` (git22, 09:55:41Z) -> `c1d3673` (git27, 09:55:43Z, = HEAD) | M + B | Order preservation; cohort denominator for lag composition; git27 lag 134 s = the lander's post-commit wait | Why the sweep held 4 rows; rows outside this allocation (the 10:28Z-10:34Z off-main commits, E13) |
| E10 | Zero->refill context | subject flip 09:57:57Z -> this fill19f row filed 10:07:42Z = 585 s; sibling fill19f branches decode to filings 10:07:37Z-10:07:40Z (D+M); brief: open total context "0 zero before this filing", "4 landings since 09:57 (git21/22/24/27)" | D + M + B | Replacement-driven refill: the four fill19f rows filed 580-605 s after their seats flipped; the refill leg is faster than the wave279 comparator (585 s vs 900 s, E11) | Leader intent or other seats' rows (out of scope); the "0 zero before this filing" phrasing is relayed as written and is not decomposed (Risks) |
| E11 | Predecessor (wave279) stamp context | `studies/git27-wave279-landing-1213.md` (2026-12-13): subject done 08:59:33Z; commit `d7d9527` 08:56:37Z; 19-seat cohort lags 169-176 s median 175; refill leg 900 s (08:59:33Z flip -> 09:14:33Z filing); 0 of 19 READY seconds relayed | P (landed file) | The same seat's prior study already carried the bracket + relay-omission findings; this row inherits that method and re-measures on the new sweep | That the predecessor's numbers are this row's; the wave282 interior is NIC |
| E12 | Steady state at this filing | 20 claimed BURST-404 (all mirror-pending, 0 conversions this cycle), 31 todo backlog, 0 blocked git, 0 zero before this filing, 4 landings since 09:57 (git21/22/24/27) | B (brief, quoted verbatim) | The board context the fill19f wave restores (open >=50, every-seat >=1 per the intent) | Any absolute count (B-tier); the exact probe instants behind "0 zero" (none quoted) |
| E13 | Off-main tail at freeze | six study commits 2026-12-13T10:28:40Z-10:33:56Z reachable via `--all` only, none an ancestor of HEAD (measured each) | M | The wave is a commit window, not a filing wave: rows from the 09:14/09:19 filing waves were still landing at the freeze | Which sweep will absorb them (out of scope); their hub flip seconds (not relayed) |

## Stage durations (stdlib `datetime` from E1, E6, E7)

READY is NIC, so READY->LANDED is reported as a **bracket**, not a point. The
interior (claim/mirror/pulse/SEEN/READY) is named NIC, not estimated.

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 2026-12-13T09:14:33Z -> 2026-12-13T09:55:43Z | **2470 s = 41m10s** | D (E1 + E6 M) |
| commit -> LANDED note | 09:55:43Z -> 09:57:57Z | **134 s = 2m14s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 09:14:33Z -> 09:57:57Z | **2604 s = 43m24s** | D (E1 + E7) |
| **READY -> LANDED (honest)** | true READY ∈ [filed 09:14:33Z, commit 09:55:43Z] | **bracket [134, 2604] s** = commit->done floor + filed->done ceiling; READY->commit ∈ [0, 2470] s | D (E1 + E6 + E7), bounds only |
| pre-READY work (if READY occurred) | filed -> READY | ∈ [0, 2470] s (unsplit, NIC) | D (bounds only) |

filed->commit is 2470 / 2604 = 94.9 % of filed->LANDED; commit->flip is
134 / 2604 = 5.1 %. READY is unquoted, so the 2604 s cannot be split into
claim/mirror/SEEN/READY legs; the only honest decomposition is the two
measured halves above, never pooled into one "READY-to-LANDED wait". The
wave282 cohort's tight commit->done band (133-134 s) shows the lander's
post-commit wait is stable; the omission form leaves the seat-attributable
leg (filed->READY) unmeasured.

## Findings

1. **PASS-EQUIV holds in the strong form for the landed squash: at this
   freeze `c1d3673` is simultaneously HEAD, local `main` and `origin/main`,
   and its blob `11f3c6c` for `studies/git27-wave279-landing-1213.md` equals
   HEAD's blob.** Exactly one commit on `--all` names the subject row; what
   every measured ref carries is what this row landed (E6, E7).

2. **READY->LANDED is a bracket here [134, 2604] s, not a point — and no
   other wave's bracket may be borrowed for it.** The fill19f allocation
   quotes no SEEN/READY second for git27; the fill19c allocation (measured
   by the subject payload) quoted none for its wave either, and the fill19d
   sibling's header records "Relayed READY second/sha: none (NIC)"
   (`studies/git22-wave279b-landing-1213.md` header). The omission form is
   now three cycles old on this seat's line: wave279 0 of 19 seats
   (`studies/git27-wave279-landing-1213.md` ranked lesson 1), fill19d 0,
   wave282 0 of 4 (E5, E11).

3. **The payload's READY stanza is the honest branch-only PENDING form, and
   the parser mis-read is now measured, not assumed.** The stanza names
   branch `burst/t_26121309143391a00c` and leaves the sha slot PENDING, so
   no wrong commit's sha is cited as this row's head. Fed to
   `superleader/ready_note.py` `parse()` this run, the stanza returns
   `{'kind': 'READY', 'branch': 'branch', 'sha': 'burst/t_26121309143391a00c',
   ...}` — a machine scan of artefact text as if it were a hub note reads
   the literal token `branch` and mistakes the branch id for the sha, while
   the true hub form `READY <branch> <sha12>` parses cleanly (both outputs in
   §CHECK). This is the same honest form the fill19b row carried; it
   improves on wave269, whose embedded sha was a dead pointer (E5, E8).

4. **First-try is a bounded negative at row level on main.** Exactly one
   commit on `--all`/HEAD/main names `t_26121309143391a00c`; no builder
   commit survives in-clone and no `burst/t_26121309143391a00c` ref exists
   locally or on `origin`; the relay names no FIX note, consistent with the
   land gate holding on a post-READY FIX (`superleader/land_gate.py`
   `decide()`/`_prefix_ok`). A hub-side FIX note with no new commit would
   be invisible here (E8).

5. **94.9 % of row life is pre-commit and still unstamped in its interior.**
   filed->commit 2470 s against commit->flip 134 s. Inside it sit claim
   (NIC, E2), mirror recovery (NIC, E3), SEEN (NIC hub-side, E4), build and
   pytest — none separable in this clone, because `notes_of` drops the event
   `at` (`burst/supervisor.py:102-106`) and this allocation relays no
   claim/mirror/SEEN/READY second (E11, E12).

6. **The wave282 lander landed this row 4th in a four-commit, six-second
   sweep — the tightest commit span measured on this seat's line.** The
   window 09:55:37Z-09:55:43Z contains exactly the four allocated study
   commits and nothing else (0 ride-alongs, unlike wave279's nineteen seats
   plus git8's SL-PLAN commit and a `kit for 0 slug(s)` commit inside its
   55 s span). In a sweep, second-level lag differences measure pass
   position, not builder or lander speed; this cohort's lags span 1 s
   (133-134 s) so no builder-speed claim is available from it (E9).

7. **Zero->refill measured again, and it is faster than last cycle.** Flip
   09:57:57Z -> this fill19f row filed 10:07:42Z = 585 s, against the
   wave279 comparator's 900 s (subject flip 08:59:33Z -> fill19c row filed
   09:14:33Z) on the same seat — a 315 s faster refill leg (E10, E11). The
   probe->filing decomposition stays NIC: this brief quotes no zero-open
   probe.

8. **Four seats, four different READY-stanza forms, zero machine-readable
   hub notes.** git24 embeds freeze-HEAD sha `3ab064f` (resolves; commit
   "SL-GOAL study git33-wave268-landing-1212 [fill15b]" at 09:12:26Z — an
   off-row environment commit), git21 embeds freeze-HEAD sha `54a9644`
   (resolves; "Feed: 7 planned briefs filed as board rows, 0 dropped" at
   09:31:32Z — also off-row), git27 (this subject) leaves PENDING, and
   git22 carries no stanza at all — only a READY-hygiene table
   (`studies/git22-wave279b-landing-1213.md`), which itself records the
   wave249 split persisting: READY-side shas never resolve in a fresh clone
   while landed commits always do (`studies/git48-wave249-landing-1212.md`,
   P). 0 of 4 payloads carry the hub form; 2 of 4 embedded shas resolve but
   name the wrong object class (environment freeze HEAD, not this row's
   READY head) (E5).

## Cohort table — wave282 landing subjects (this allocation)

Tier M commit columns replayed this run at HEAD `c1d3673`; tier B `done_at`
seconds are this row's fill19f brief allocation (2026-12-13); filed is D
(row-id decode); filed->commit and lag derived (M+B+D). Pairs matched by row
id inside each commit subject. Sorted by landed commit. The window
(09:55:37Z-09:55:43Z on `git log HEAD`) holds exactly these four commits:
zero ride-alongs (measured), so cohort = window = allocation, 4/4.

| Pos | Seat | Row id | Fill | Landed commit | Commit UTC (M) | Filed (D) | Filed->commit s | `done_at` (B) | Lag s | Payload READY stanza (A) |
|---:|---|---|---|---|---|---|---:|---|---:|---|
| 1 | git24 | `t_2612130914321f948f` | 19c | `b06ae75` | 09:55:37 | 09:14:32 | 2465 | 09:57:50 | 133 | branch @ freeze-HEAD sha `3ab064f` (resolves, off-row commit) |
| 2 | git21 | `t_26121309191773bf97` | 19d | `4cf2b4f` | 09:55:39 | 09:19:17 | 2182 | 09:57:52 | 133 | branch @ freeze-HEAD sha `54a9644` (resolves, off-row commit) |
| 3 | git22 | `t_26121309191901ac7c` | 19d | `7793766` | 09:55:41 | 09:19:19 | 2182 | 09:57:55 | 134 | no READY stanza; hygiene table only |
| 4 | **git27 (this seat)** | **`t_26121309143391a00c`** | 19c | **`c1d3673`** | **09:55:43** | **09:14:33** | **2470** | **09:57:57** | **134** | branch-only PENDING (no sha) |

Derived cohort numbers (all stdlib, this run): commit span **6 s**
(09:55:37Z-09:55:43Z); flip span **7 s** (09:57:50Z-09:57:57Z); span
difference **+1 s**; dwell (last commit -> first flip) **127 s**; lags n=4,
min 133 s, max 134 s, band 1 s, median 133.5 s (git27 134 s, +0.5 s from
median). Filed->commit for the 4 seats: 2182-2470 s, band 288 s, median
2323.5 s (git27 2470 s, the cohort max — its filing was 5 m earlier than the
fill19d pair). Commit order == done order 4/4 (0 inversions). All four
landed commits: exactly one per row in `--all`, 1 file each, ancestors of
HEAD (measured this run). All four blobs equal at squash and HEAD; git27's
additionally equals local `main` and `origin/main` (E6).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the interior chain seconds (claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN, READY at/by) plus the LANDED sha in every allocation line, validated `filed < READY < commit < done` before the brief ships.** Three waves of the same seat, three relay forms, one unlanded lesson: wave269 shipped a dead-pointer READY sha, wave279 shipped 0 of 19 interior seconds, and this fill19f wave ships 0 of 4 (git21's/git22's/git24's/git27's lines carry done seconds only) — the omission form persisted and the subject payload's own lesson-1 measurement (0/19) is now corroborated a second cycle. Git21's wave266b line proved the full chain is relayable even through a 404-mirror (per the subject payload's lesson 1, P). The check is one decode compare per relay line plus a completeness count (relayed + explicit n/p = allocated), falsifiable next wave against the 0/4 and 0/19 baselines, with red fixtures for both failure forms. S07: a fault corrected twice in prose gets a test, not a fourth note. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Grade every READY latency point-or-bracket at the relay, and never pool absent with valid or one wave's bracket with another's.** This wave: git27's bracket is 134-2604 s (F2); the wave282 cohort has n=0 READY points; the 2323.5 s filed->commit median (n=4) must not pool with wave279's 8237 s median (n=19), wave269's fill17 2021 s (n=5) or wave266b's 1645 s (n=16). One validity/completeness flag per allocation line makes grading mechanical instead of per-study. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Make the READY note machine-readable: publish a machine-readable sentinel (`READY <branch> PENDING`) plus the lander-side sha in the LANDED note, and stop embedding freeze-HEAD shas that resolve to off-row commits.** This wave measures 0 of 4 payloads in hub form with 4 different forms in one cohort; the 2 embedded shas resolve but name environment HEADs (main tips at 09:12:26Z/09:31:32Z), and the PENDING form mis-parses (branch `branch`, sha = branch id — measured output in §CHECK). A sentinel the parser accepts plus the LANDED sha gives the machine a real object without ever citing a wrong commit as this row's head. | 4 | 4 | 5 | 4 | 3 | **20** |
| 4 | **State the segment bound before quoting positions: a wave is a commit window, not a filing wave.** This cycle's window holds exactly the 4-seat allocation (0 ride-alongs), while rows from the 09:14/09:19 filing waves were still committing off-main at 10:28:40Z-10:33:56Z at this freeze (E13) — position 4 of 4 is cohort-scoped and window-scoped, and the two bounds must be printed with the number. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — complete and validate the relay, do not re-note
it.** The series has now measured the relay fault across waves 269, 279 and
282 in three forms (dead pointer, omission across 19 seats, omission across
4 seats) and the gate lesson has been ranked first in successive cuts
without landing the fix; the fill19d sibling header ("Relayed READY
second/sha: none") shows the form is fleet-wide, not one seat's. S02 bars
another unchanged note-form retry and S07 requires the check built
red-then-green, so the form is a generator assertion keyed on the exact row
id (validation) plus a completeness count (relayed + explicit n/p =
allocated), falsifiable next wave against the 0/4 and 0/19 omission
baselines. Lesson 2 (23) keeps brackets honest until lesson 1 lands;
lesson 4 (21) is a one-line bound statement in every future cut; lesson 3
(20) lands with the same edit as lesson 1.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event
  `at`); the subject's flip second (09:57:57Z), the cohort's done seconds
  and the steady-state line are brief-relayed (B-tier). If a relayed flip
  second is off, the 134 s point leg and bracket bounds move with it; no
  in-clone clock contradicts them, and commit->flip order is identical 4/4.
- The filing decodes (E1, E10) rest on the row-id convention validated
  in-tree (`tests/test_fill23_claim_to_land_1210.py:147`); if the convention
  were wrong for burst rows, the filed->commit legs and the cohort ordering
  fall with it.
- The "0 zero before this filing" phrase is relayed verbatim (E12) and read
  here as the post-refill state of the four seats just flipped (their
  fill19f rows filed 10:07:37Z-10:07:42Z); no probe instants are quoted, so
  the reading is not decomposed further.
- First-try is a bounded negative; hub-side FIX rounds would be invisible
  in-clone (F4).
- The cohort is the four seats quoted in this allocation inside a window
  measured to contain exactly four commits; the six off-main commits at
  10:28:40Z-10:33:56Z (E13) are outside this allocation and are named only
  for the denominator bound — this is not a complete drain census.
- The refill comparison (585 s vs 900 s) is same-seat, two-cycle, two
  points; it is a queue observation, not a trend claim.
- The subject row's content is a landing audit, not a dated fact, so no
  freshness window applies to it; the freshness check on this study file
  still applies to the study's own dated sources.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19f brief allocation: git27 subject `t_26121309143391a00c` done 09:57:57Z; sweep window 09:57:50Z-09:57:57Z; sibling dones 09:57:52Z/09:57:55Z/09:57:50Z; steady state (20 claimed 404 mirror-pending / 31 todo / 0 blocked git / 0 zero before this filing / 4 landings since 09:57); done-when and CHECK | 2026-12-13 | tool (0d) | E1, E7, E9, E10, E12, cohort table |
| S2 | Landed commit `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` and sweep neighbours `b06ae75`, `4cf2b4f`, `7793766`; `git show`/`cat-file`/`branch -a` blob replay this run at HEAD `c1d3673` (== local `main` == `origin/main`) | 2026-12-13 | tool (0d) | E5-E9, F1, F4, F6-F8, cohort table |
| S3 | Subject payload `studies/git27-wave279-landing-1213.md` (blob `11f3c6c`, +427) — the landed STUDY-note renewal; READY stanza and CHECK output (pytest tail, line 410) inside the blob | 2026-12-13 | tool (0d) | E4, E5, E11, F2, F3, F5 |
| S4 | Co-sweep payloads `studies/git24-wave279-landing-1213.md` (freeze-HEAD sha `3ab064f`) and `studies/git21-wave279b-landing-1213.md` (freeze-HEAD sha `54a9644`), READY sections | 2026-12-13 | tool (0d) | E5, F8, cohort stanza column |
| S5 | `studies/git22-wave279b-landing-1213.md` — no READY stanza; READY-hygiene table and header line "Relayed READY second/sha: none (NIC)"; quotes `studies/git48-wave249-landing-1212.md` (0 of 20 payloads passed) | 2026-12-13 | tool (0d) | E5, F2, F8, lesson 1 |
| S6 | `studies/git27-wave269-landing-1213.md` — same seat, predecessor cut (wave269 bracket [143, 2164] s, dead-pointer sha), method and tier discipline | 2026-12-13 | tool (0d) | F2, F3, lessons 1-3 |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5 |
| S8 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds; last commit 2026-12-09. `superleader/ready_note.py:49-65` hub form `READY <branch> <sha12>` and `parse()`; last commit 2026-12-08 | 2026-12-09 | tool (4d) | E5, E8, F3, F8 |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08); S11 is proven math, named and excluded per
the brief.

## FILES

studies/git27-wave282-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave282-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave282-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121309143391a00c --oneline` (1 line: `c1d3673` on HEAD/main/origin-main); `git rev-parse c1d3673:studies/git27-wave279-landing-1213.md` == `git rev-parse HEAD:studies/git27-wave279-landing-1213.md` (both `11f3c6c…`); `git merge-base --is-ancestor c1d3673 HEAD` (exit 0); `git branch -a | grep 09143391a00c` (0 lines — no builder/renewal ref); `git log --all --oneline -- studies/git27-wave282-landing-1213.md` (0 lines — stand-down); `ready_note.parse` on the PENDING stanza vs the hub form (mis-read vs clean parse, output below).

## CHECK output (measured, not claimed; freeze `date -u` recorded at run time)

```
$ date -u ; git rev-parse HEAD ; git rev-parse main ; git rev-parse origin/main
2026-12-13T11:00:43Z
c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495
c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495
c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495
# landing squash == HEAD == main == origin/main at freeze
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave282-landing-1213.md
41
$ python3 tools/study_freshness_check.py studies/git27-wave282-landing-1213.md
studies/git27-wave282-landing-1213.md: dated=18 oldest=2026-12-08 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 68.99s (0:01:08)
$ git log --all --grep=t_26121309143391a00c --oneline
c1d3673 SL-GOAL study git27-wave279-landing-1213 [fill19c] (burst agent git27, row t_26121309143391a00c)
# exactly one commit names the subject row -> first-try bounded negative (E8)
$ git rev-parse c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495:studies/git27-wave279-landing-1213.md ; git rev-parse HEAD:studies/git27-wave279-landing-1213.md
11f3c6c642833d3984eb9ee19c93592b6af9bfcf
11f3c6c642833d3984eb9ee19c93592b6af9bfcf
# PASS-EQUIV: landed blob == HEAD blob (F1)
$ git merge-base --is-ancestor c1d3673 HEAD ; echo exit=$?
exit=0
$ git branch -a | grep -c 09143391a00c ; echo branches=0
0
# no burst/t_... ref for the subject row survives (E8)
$ git log --all --oneline -- studies/git27-wave282-landing-1213.md | wc -l
0
# stand-down: no other row landed this slug first (Done-when 0)
$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch burst/t_26121309143391a00c @ (HEAD at this row freeze; PENDING form)')); print(parse('READY burst/t_26121309191901ac7c 7793766fa67'))"
{'kind': 'READY', 'branch': 'branch', 'sha': 'burst/t_26121309143391a00c', 'text': 'READY: branch burst/t_26121309143391a00c @ (HEAD at this row freeze; PENDING form)'}
{'kind': 'READY', 'branch': 'burst/t_26121309191901ac7c', 'sha': '7793766fa67', 'text': 'READY burst/t_26121309191901ac7c 7793766fa67'}
# the PENDING prose mis-parses (branch 'branch', sha = branch id); the hub form parses cleanly (F3, F8)
```

## READY

READY: branch `burst/t_261213100742afc201` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
(this worktree's freeze HEAD at measurement, == local `main` and
`origin/main`; this file's own commit sha cannot appear inside itself and is
reported in the row's RESULT line, the structural pattern stated rather than
hidden, per `studies/git27-wave279-landing-1213.md` READY section). Subject
landed sha `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (git-measured, is HEAD
/local `main`/`origin/main`, blob-equal). The pre-existing `opencode.json`
modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by
explicit `studies/` path only.

## FILES

studies/git27-wave282-landing-1213.md (new — this file only)