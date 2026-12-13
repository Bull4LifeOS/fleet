# git27 wave279 landing 1213: subject row t_261213071751d593ef done 2026-12-13T08:59:33Z — READY->LANDED is a bracket [176, 6102] s (no claim/mirror/SEEN/READY second relayed for this seat in the fill19b allocation; commit->done point leg 176 s), landed commit d7d9527 at 08:56:37Z, position 18 of 19 in the wave279 sweep, first-try bounded negative, and the subject payload's READY stanza is the honest branch-only PENDING form

Study date: 2026-12-13

Slug: `git27-wave279-landing-1213` · Seat: git27 · This row: `t_26121309143391a00c` (SL-GOAL fill19c, cycle279 replacement; filed 2026-12-13T09:14:33Z by row-id decode) · Subject row: `t_261213071751d593ef` (SL-GOAL study `git27-wave269-landing-1213` [fill19b], filed 2026-12-13T07:17:51Z by row-id decode; hub done 2026-12-13T08:59:33Z per this row's fill19c brief allocation) · Landed commit in clone: `d7d9527065445fee3618130befc0c6d93f624248` (git-measured this run; committer 2026-12-13T08:56:37Z; parent `8a75082` = git3 fill19b commit; ancestor of HEAD; blob `32889df` equals HEAD's blob for `studies/git27-wave269-landing-1213.md`) · No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second or sha is relayed for this seat in the fill19b allocation, so those legs are NIC (ordering only); the subject payload's READY stanza (`studies/git27-wave269-landing-1213.md` READY section) is the branch-only PENDING form (no sha, no dead pointer).

FILES: studies/git27-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git27-wave279-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git27-wave279-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git27-wave269-landing-1213.md` is the subject payload being audited,
not a collision on this slug. The pre-existing harness `opencode.json`
modification was present before this row's first edit; it is outside this
row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent
(exit 2), the same absence recorded in-tree at
`studies/git27-wave269-landing-1213.md:21-27` and
`studies/git47-wave279-landing-1213.md`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git27-wave279-landing-1213.md` auditing
  seat git27's just-landed row `t_261213071751d593ef` (done
  2026-12-13T08:59:33Z, zeroing the seat; leader probe 09:12Z OPEN=0 each,
  open total 34): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, its place in the 19-seat
  wave279 cohort, then >=5 dated sources + ranked fleet lesson (first = do
  first). Done-when: stand-down measured; evidence table with row ids +
  timestamps + LANDED sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  blob-equality proof, sweep-position pricing and scored ranked lessons come
  from this seat's own `studies/git27-wave269-landing-1213.md` (2026-12-13,
  the subject payload) and the sibling `studies/git47-wave279-landing-1213.md`
  (2026-12-13, same wave). Gaps only this file fills: (1) the subject row is
  this seat's own prior study row (fill19b), so the audit is recursive — the
  row that studied wave269's landing now itself lands in wave279, and its
  interior chain (claim/mirror/pulse/SEEN/READY) is NIC in this clone, so
  READY->LANDED is a bracket [176, 6102] s rather than a point; (2) the landed
  commit `d7d9527` is the only commit naming the row in `--all`, 1 file /
  403 insertions, blob `32889df` equal at squash and HEAD — weak-form
  PASS-EQUIV holds; (3) the subject payload's READY stanza is the branch-only
  PENDING form (no sha, no dead pointer) — honest (no wrong commit's sha is
  cited as this row's head) but machine-unparseable, the same honest form the
  fill19b row carried; (4) wave279's 19-seat sweep has commit span 55 s, done
  span 61 s, dwell 115 s, lags 169-176 s — tighter than wave269's fill17
  second segment (24 s / 11 s / 134 s), and git27 sits at position 18/19 with
  lag 176 s.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `3ab064fe872e41e08d0103517c9f25ce1c3247c9` (freeze `date -u` in §CHECK
  output). Git (tier M): landing commit `d7d9527` (author == committer,
  2026-12-13T08:56:37Z; parent `8a75082`; 1 file, +403,
  `studies/git27-wave269-landing-1213.md`; blob `32889df` equals HEAD's blob;
  ancestor of HEAD; exactly one commit in `--all` names the subject row id; no
  `burst/t_261213071751d593ef` ref survives, so no renewal commit and no
  branch-tip candidate). Brief relays (tier B): subject done 08:59:33Z; leader
  stable zero-set probe 09:12Z, OPEN=0 each, open total 34; scoped landed not
  quoted for this wave (NIC). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE,
  SEEN or READY second/sha is quoted for this seat (NIC). Intervals derived
  with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash
  (resolve, ancestor, subject, parent, single file, blob vs HEAD, builder-commit
  negative) and the 18 sibling allocated squashes; (3) decode both row ids and
  compute every leg with stdlib `datetime`; (4) price the wave279 cohort (19
  quoted seats) and the zero->refill cadence; (5) grade the payload's READY
  stanza against squash and against `ready_note.parse`; (6) score the fleet
  lessons with criteria stated first; (7) hand CHECK, freshness and the full
  suite to the checker sub-agent; (8) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5; freshness exit
  0; evidence table carries row ids + timestamps + LANDED sha with
  READY->LANDED as the bounded bracket [176, 6102] s with its M bounds
  (filed <= READY <= commit <= done) shown, the NIC interior named and never
  pooled; first-try stated as a bounded negative with the builder-absence
  caveat; cohort table complete 19/19 with commit/done order measured; payload
  stanza finding stated with source file:line; ranked conclusion with winner
  first; `git status` shows only this studies file staged; full suite green.

## Question

Seat git27's subject row `t_261213071751d593ef` — the fill19b row that wrote
`studies/git27-wave269-landing-1213.md` (403 lines) — was filed at
2026-12-13T07:17:51Z, landed as commit `d7d9527` at 08:56:37Z, and flipped
done at 08:59:33Z, 18th of 19 seats zeroed by the wave279 sweep (done window
08:58:34Z-08:59:35Z; leader probe 09:12Z, OPEN=0 each, open total 34). This
row's brief quotes no claim/mirror/pulse/SEEN/READY second for it. What chain
legs are repo-provable, what is READY->LANDED and what is it made of, was it
first-try, and does the payload stanza now pass?

Answer: The landed content is stable on main (commit
`d7d9527065445fee3618130befc0c6d93f624248`, ancestor of HEAD, blob-equal to
HEAD). The interior chain (claim/BURST-404/mirror/pulse/SEEN/READY) is NIC for
this seat in this clone: the fill19b brief relays no claim, mirror, pulse,
SEEN or READY second, and the board DB is gitignored, so READY->LANDED is not
a point — it is a bracket [176, 6102] s bounded by the measured squash
(08:56:37Z) and the filing (07:17:51Z), because the true READY (if it
occurred) must lie in [filed 07:17:51Z, commit 08:56:37Z]. First-try is a
bounded negative: exactly one landed squash names the row in `--all` and no
builder commit survives in-clone, no FIX stanza addresses it. The payload's
READY stanza (`studies/git27-wave269-landing-1213.md` READY section) is the
branch-only PENDING form — honest (no other commit's sha is cited as this
row's head) but not machine-parseable, the same honest form this seat has
carried since the fill19b cut. Cohort: git27 is 18th in commit order and done
order; commit order == done order 19/19; its 176 s commit->done lag is the
lander's post-commit wait; the 19-seat cohort lags run 169-176 s.

## Freeze times (stated once, never pooled or smoothed)

- Subject row filed: 2026-12-13T07:17:51Z (D, row-id decode
  `t_261213071751d593ef`)
- Claim / BURST-404 origin: not stated in the fill19b allocation for git27
  (NIC; the fill19c brief relays no claim second for this seat)
- BRIEF-MIRROR / AGENT-PULSE notes: n/p (NIC; no seconds quoted for this seat)
- SEEN note (pytest line) + READY note: n/p (NIC; no instant quoted for this
  seat in the fill19b allocation)
- Landed commit `d7d9527`: 2026-12-13T08:56:37Z (M, committer
  2026-12-13T03:56:37-05:00, parent `8a75082`)
- Wave279 flip window: 2026-12-13T08:58:34Z-08:59:35Z (B, 19 quoted
  `done_at` seconds)
- Subject hub LANDED note (`done_at`): 2026-12-13T08:59:33Z (B, this row's
  brief)
- Leader zero-open probe: 2026-12-13T09:12Z, OPEN=0 each, open total 34 (B,
  this row's brief)
- This study row filed: 2026-12-13T09:14:33Z (D, row-id decode
  `t_26121309143391a00c`)
- This worktree HEAD: `3ab064fe872e41e08d0103517c9f25ce1c3247c9`, freeze by
  `date -u` see §CHECK output
- Scoped landed: not quoted for cycle279 (NIC); the fill19b allocation quoted
  >=1364 (cycle269, 21 landed since 06:57:13Z BASE) for the subject's wave

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob
ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub
note instants are not in this clone — the board dir is gitignored and
`notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or
stdlib-`datetime` arithmetic from named instants.
**A** = in-artefact text (M because inside the landed blob; its identity graded
against git and the parser, not trusted).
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
| E1 | Subject row filed (row-id encoded) | 2026-12-13T07:17:51Z | D (decode `t_261213071751d593ef`) | Filing instant; filed->done row age 6102 s; filed in the 07:17:43Z-07:17:51Z fill19b cluster (git3/git27/git28 same minute) | When git27 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git27 | NIC (fill19b allocation relays no claim second for this seat) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-107`) |
| E4 | SEEN note (pytest line) + READY note | n/p for git27 (no instant quoted) | NIC (fill19b allocation relays no SEEN/READY second for this seat) | That the row did produce a commit, push, and pass pytest is proven by E6 (landed squash exists), but its true SEEN/READY seconds are NIC | The separate SEEN and READY seconds (fused in the relay); the pytest tail line; the READY sha12 the hub recorded; the builder commit behind the push (absent in-clone, E8); any READY->LANDED point |
| E5 | READY stanza inside the landed payload | `READY: branch `burst/t_261213071751d593ef` @ (HEAD at this row's freeze; this READY line lands in the follow-up commit ...)` (`studies/git27-wave269-landing-1213.md` READY section) | A (text M; identity + parse graded M) | Branch names this row (correct); no `@` sha at all — sha slot is PENDING, honest about self-reference (a payload cannot contain its own commit sha); no wrong-commit sha is cited as this row's head | That any hub READY note carried this text — the hub note is NIC and its form is `READY <branch> <sha12>` (`burst/supervisor.py:538`); fed to `superleader/ready_note.py:107-130` parse(), a branch-only stanza yields no machine-parseable sha12, so a machine scan of artefact text as if it were a hub note misreads it |
| E6 | Landed commit = pushed tip | `d7d9527065445fee3618130befc0c6d93f624248`, committer 2026-12-13T08:56:37Z, parent `8a75082` (git3's commit), 1 file / 403 insertions, ancestor of HEAD, blob `32889df` == HEAD blob | M | The content HEAD carries; push instant floor; PASS-EQUIV in the weak form (landed bytes == HEAD bytes; builder bytes unreplayable, E8); filed->commit = 5926 s (E1+E6) | The push second itself; the builder's pre-squash bytes (no embedded sha, E5) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T08:59:33Z | B (brief) | Flip instant; commit->done = 176 s (E6+E7); position 18/19 in done order; filed->done = 6102 s (E1+E7) | The sha it quotes (NIC; must equal `d7d9527` prefix — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 landed squash (`d7d9527`) names the row in `--all`; 0 builder commits name the row; no FIX in the brief chain; same shape for all 19 cohort rows (1 squash each, measured) | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed | A per-row first-try verdict for the hub chain; builder==squash blob identity; a FIX with no new commit is invisible |
| E9 | Wave position | 18 of 19 in wave279 (commit and done orders identical, 19/19; 0 inversions) | M + B | Order preservation; cohort denominator for lag composition; git27 lag 176 s = tail ... (decomposed in the cohort table) | Why the sweep held 19 rows; rows outside this allocation (other cycle279 landings are not in this brief) |
| E10 | Zero->refill context | probe 09:12Z (OPEN=0, open total 34, B); this study row filed 09:14:33Z (D) | B + D | Replacement-driven refill: study row filed 153 s after the probe; 898 s after the last flip (08:59:35Z) | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E11 | Predecessor (wave269) stamp context | `studies/git27-wave269-landing-1213.md` (2026-12-13): quoted subject done 06:58:38Z; commit `a631b04` 06:56:15Z; embedded READY sha `6dda2c8…` absent; suite tail `5093 passed, 4 skipped, 312 xfailed` | P (landed file) | The same seat's prior study already carried the refuted-stamp + branch-only-stanza findings; this row inherits that method and re-measures on the new sweep | That the predecessor's stamp is this row's; the wave279 interior is NIC |

## Stage durations (stdlib `datetime` from E1, E6, E7)

READY is NIC, so READY->LANDED is reported as a **bracket**, not a point. The
interior (claim/mirror/pulse/SEEN/READY) is named NIC, not estimated.

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 2026-12-13T07:17:51Z -> 2026-12-13T08:56:37Z | **5926 s = 1h38m46s** | D (E1 + E6 M) |
| commit -> LANDED note | 08:56:37Z -> 08:59:33Z | **176 s = 2m56s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 07:17:51Z -> 08:59:33Z | **6102 s = 1h41m42s** | D (E1 + E7) |
| **READY -> LANDED (honest)** | true READY ∈ [filed 07:17:51Z, commit 08:56:37Z] | **bracket [176, 6102] s** = commit->done floor + filed->done ceiling; READY->commit ∈ [0, 5926] s | D (E1 + E6 + E7), bounds only |
| pre-READY work (if READY occurred) | filed -> READY | ∈ [0, 5926] s (unsplit, NIC) | D (bounds only) |

filed->commit is 5926 / 6102 = 97.1 % of filed->LANDED; commit->flip is
176 / 6102 = 2.9 %. READY is unquoted, so the 6102 s cannot be split into
claim/mirror/SEEN/READY legs; the only honest decomposition is the two
measured halves above, never pooled into one "READY-to-LANDED wait". The
wave279 cohort's tight commit->done band (169-176 s) shows the lander's
post-commit wait is stable; the omission form leaves the seat-attributable
leg (filed->READY) unmeasured.

## Findings

1. **PASS-EQUIV holds for the landed squash: `d7d9527` blob == HEAD blob for
   `studies/git27-wave269-landing-1213.md` (`32889df` both sides) and
   `d7d9527` is an ancestor of HEAD.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E6, E7).

2. **READY->LANDED is a bracket here [176, 6102] s, not a point — and the
   wave269 bracket (143-2164 s) must not be borrowed for it.** This
   allocation quotes no SEEN/READY second for git27; the fill19b allocation
   also quoted none. Quoting one form for both waves, or borrowing wave269's
   bracket for this row, would invent a number. The grade travels with the
   allocation line, not with the wave (E5, E7).

3. **The subject payload's READY stanza is the honest branch-only PENDING
   form, not a dead pointer.** It names branch `burst/t_261213071751d593ef`
   and leaves the sha slot PENDING, so no wrong commit's sha is cited as this
   row's head. `ready_note.parse()` cannot extract a sha12 from it (the form
   is `READY <branch> <sha12>` per `superleader/ready_note.py:49-65`), so a
   machine scan of artefact text as if it were a hub note misreads it. This is
   the same honest form the fill19b row carried; it improves on wave269, where
   the embedded sha `6dda2c8…` was a dead pointer (measured absent). The
   improvement is real but not yet machine-readable (E5, E8).

4. **First-try is a bounded negative at row level on main.** Exactly one
   commit on main/HEAD names `t_261213071751d593ef`; the brief chain names no
   FIX note, consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). A hub-side FIX note with no new
   commit would be invisible here (E8).

5. **97.1 % of row life is pre-commit and still unstamped in its interior.**
   filed->commit 5926 s against commit->flip 176 s. Inside it sit claim (NIC,
   E2), mirror recovery (NIC, E3), SEEN (NIC, E4), build and pytest — none
   separable in this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102-106`) and this allocation relays no
   claim/mirror/SEEN/READY second (E11).

6. **The wave279 lander landed this row 18th in a nineteen-commit sweep.**
   Parent chain `c2621e0` (git41, 08:56:28Z) -> `8a75082` (git3, 08:56:35Z)
   -> `d7d9527` (git27, 08:56:37Z) -> `6ff0f1c` (git28, 08:56:39Z);
   commits span 2 s at the tail. In a sweep, second-level lag differences
   measure pass position, not builder or lander speed (E9). The sweep's
   commit span is 55 s and its done span 61 s, with a 115 s dwell between the
   last commit and the first flip.

7. **Zero->refill measured again.** Flip 08:59:33Z -> probe OPEN=0 at +745 s
   (09:12Z) -> this fill19c row filed at +898 s (09:14:33Z, 153 s after the
   probe). The probe->filing leg is the queue metric, independent of the
   subject row's life (E10).

8. **The subject row is a renewal, not a new rule.** It re-audits the wave269
   landing (`studies/git27-wave269-landing-1213.md`, 403 lines) on an
   already-pinned STUDY-note renewal; the diff is one file, +403, no code.
   The freshness window applies to the study's own dated sources, not to the
   rule it carries (E11).

## Cohort table — wave279 landing subjects with quoted done seconds (this allocation)

Tier M commit columns replayed this run at HEAD `3ab064f`; tier B `done_at`
seconds are this row's fill19c brief allocation (2026-12-13); filed is D
(row-id decode); filed->commit and lag derived (M+B+D). Pairs matched by row
id inside each commit subject. Sorted by landed commit. The wave also
contains git8's SL-PLAN commit `623e0cf` (08:56:01Z, `t_261213064640aa165f`)
and a `kit for 0 slug(s)` commit (08:55:47Z) inside the same 55 s span; those
are not study rows and carry no seat, so they are excluded from the 19-seat
cohort but counted in the commit span.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Filed (D) | Filed->commit s | `done_at` (B) | Lag s |
|---:|---|---|---|---|---|---:|---|---:|
| 1 | git44 | `t_26121306385203f543` | `775d657` | 08:55:44 | 06:38:52 | 8212 | 08:58:34 | 170 |
| 2 | git15 | `t_2612130622206a0aae` | `a472512` | 08:55:47 | 06:22:20 | 9207 | 08:58:36 | 169 |
| 3 | git16 | `t_261213062221503297` | `9bc9bc0` | 08:55:49 | 06:22:21 | 9208 | 08:58:39 | 170 |
| 4 | git24 | `t_261213071747ba6c37` | `849c47d` | 08:55:51 | 07:17:47 | 5884 | 08:58:41 | 170 |
| 5 | git45 | `t_2612130654586c3a1a` | `7a0b0a9` | 08:55:54 | 06:54:58 | 7256 | 08:58:44 | 170 |
| 6 | git18 | `t_261213061405b58cc6` | `3f926ba` | 08:55:56 | 06:14:05 | 9711 | 08:58:47 | 171 |
| 7 | git17 | `t_261213062223f3fcdc` | `2ce7730` | 08:55:58 | 06:22:23 | 9215 | 08:58:49 | 171 |
| 8 | git43 | `t_2612130654566460b4` | `e96cb1c` | 08:56:05 | 06:54:56 | 7269 | 08:58:57 | 172 |
| 9 | git49 | `t_2612130655032f729f` | `3532f35` | 08:56:08 | 06:55:03 | 7265 | 08:59:00 | 172 |
| 10 | git47 | `t_261213063854e6fae4` | `7c4235b` | 08:56:11 | 06:38:54 | 8237 | 08:59:05 | 174 |
| 11 | git50 | `t_261213065504fe9d39` | `79a1c54` | 08:56:13 | 06:55:04 | 7269 | 08:59:08 | 175 |
| 12 | git46 | `t_261213065500de5d80` | `b691bf5` | 08:56:15 | 06:55:00 | 7275 | 08:59:10 | 175 |
| 13 | git19 | `t_261213062225ba9399` | `33f0383` | 08:56:17 | 06:22:25 | 9232 | 08:59:12 | 175 |
| 14 | git14 | `t_2612130622185f65de` | `32822ec` | 08:56:20 | 06:22:18 | 9242 | 08:59:15 | 175 |
| 15 | git48 | `t_2612130655018760b5` | `243700a` | 08:56:22 | 06:55:01 | 7281 | 08:59:18 | 176 |
| 16 | git20 | `t_261213062226d1b7be` | `398af53` | 08:56:26 | 06:22:26 | 9240 | 08:59:21 | 175 |
| 17 | git41 | `t_2612130638500ad4c3` | `c2621e0` | 08:56:28 | 06:38:50 | 8258 | 08:59:23 | 175 |
| 18 | **git27 (this seat)** | **`t_261213071751d593ef`** | **`d7d9527`** | **08:56:37** | **07:17:51** | **5926** | **08:59:33** | **176** |
| 19 | git28 | `t_26121307175349548b` | `6ff0f1c` | 08:56:39 | 07:17:53 | 5926 | 08:59:35 | 176 |

Derived cohort numbers (all stdlib, this run): allocated commit span **55 s**
(08:55:44Z-08:56:39Z); flip span **61 s** (08:58:34Z-08:59:35Z); span
difference **+6 s**; dwell (last allocated commit -> first flip) **115 s**;
lags n=19, min 169 s, max 176 s, band 7 s, median 175 s (git27 176 s, +1 s
from median). Filed->commit for the 19 seats: 5884-9711 s, band 3827 s,
median 8237 s (git27 5926 s, below median — its filing was later). Commit
order == done order 19/19 (0 inversions). All nineteen landed commits: exactly
one per row in `--all`, 1 file each, ancestors of HEAD (measured this run).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the claim/mirror/SEEN/READY second (or an explicit n/p) for every seat in the allocation line, validated `filed < READY < commit < done` before the brief ships.** Three waves of the same seat, three relay forms, one lesson: wave263 shipped 16 invalid seconds of 22, wave266b shipped 1 valid second and 16 omissions, and wave279 (this wave) ships 0 seconds for all 19 seats — the omission form persisted and widened from 17 to 19 seats. The omission form is safer than the invalid form but leaves every seat bracket-only and the cohort READY median unquotable. Git21's wave266b line proved the full chain is relayable even through a 404-mirror. The check is one decode compare per relay line plus a completeness count (relayed + n/p = allocated), falsifiable next wave against the 0/19 baseline, with red fixtures for both failure forms (a predecessor second under a successor row id; a missing second with no n/p marker). S07: a fault corrected twice in prose gets a test, not a fourth note. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Grade every READY latency point-or-bracket at the relay, and never pool absent with invalid or one wave's bracket with another's: absent gives the bracket [commit->done, filed->done], a validating relay gives a point, and any subgroup median carries its n/N denominator split by cohort.** This wave: git27's bracket is 176-6102 s (F2); the wave279 cohort has n=0 READY points; the wave279 filed->commit median 8237 s (n=19) must not pool with wave269's fill17 median 2021 s (n=5) or wave266b's fill22c median 1645 s (n=16) or git21's mirror-waited 2715 s. One validity/completeness flag per allocation line makes the grading mechanical instead of per-study. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Prefer the honest branch-only PENDING form over an embedded sha that does not survive the squash.** This wave measures 0 of 19 checked shas embedded (the branch-only form), an improvement on wave269's 1 of 1 and wave266b's 2 of 2 dead pointers. The branch-only form never cites a wrong commit's sha as this row's head, but it is not machine-parseable (`ready_note.parse()` needs `READY <branch> <sha12>`). The next step is not a better sha to relay but a machine-readable sentinel (e.g. `READY <branch> PENDING`) plus a lander-side sha published in the LANDED note. | 4 | 4 | 5 | 4 | 3 | **20** |
| 4 | **State the segment bound and its ride-alongs before quoting positions.** The wave279 sweep is one 19-seat pass (commit span 55 s, done span 61 s, dwell 115 s) with git8's SL-PLAN commit `623e0cf` (08:56:01Z) and a `kit for 0 slug(s)` commit (08:55:47Z) riding inside the same span; position 18 of 19 is cohort-scoped, not wave-scoped. Wave266b measured the same trap at larger scale (5 ride-alongs in 25, `studies/git41-wave266-landing-1212.md:229-237`); wave263's segment was exactly its allocation. Position claims without the bound silently change denominator between waves. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — complete and validate the relay, do not re-note it.** The
series has now measured the relay fault in three forms across three waves
(invalid, mixed, omitted) and the gate lesson has been ranked first three
times without landing. This wave adds the decisive fact that the omission form
reached all 19 seats: 0 of 19 relayed seconds, against 1 of 17 in wave266b and
6 valid of 22 in wave263. Git21's wave266b line proved the full chain is
relayable even through a 404-mirror, so completeness is achievable with the
data the hub already has — the allocation line simply does not carry it. S02
bars another unchanged note-form retry and S07 requires the check built
red-then-green, so the form is a generator assertion keyed on the exact row id
(validation) plus a completeness count (relayed + explicit n/p = allocated),
falsifiable next wave against the 0/19-omission and 16/22-invalid baselines.
Lesson 2 (23) is the reporting discipline that keeps brackets honest until
lesson 1 lands; lesson 3 (20) is the sha-hygiene follow-on and should land
with the same edit; lesson 4 (21) is a one-line bound statement in every
future cut.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102-106` drops the event
  `at`); the subject's flip second (08:59:33Z), the probes, the cohort's done
  seconds and every cohort `done_at` are brief-relayed (B-tier). If a relayed
  flip second is off, the 176 s point leg and bracket bounds move with it; no
  in-clone clock contradicts them, and commit->flip order is identical 19/19.
- The filing decode (E1, E10) rests on the row-id convention validated
  in-tree (`tests/test_fill23_claim_to_land_1210.py:147`) and used by every
  predecessor cut; if the convention were wrong for burst rows, the
  filed->commit legs and the cohort ordering fall with it.
- The mechanism behind the omission (relay stopped carrying seconds for the
  fill19b seats) is NIC beyond the allocation text measured (E5): no generator
  commit is named in the brief, so "workers stopped relaying" is a measurement
  of the brief, not a code claim about the generator.
- First-try is a bounded negative; hub-side FIX rounds would be invisible
  in-clone (F4).
- The cohort is the nineteen fill19c seats with quoted done seconds inside a
  twenty-five commit wave (incl. git8 SL-PLAN and a `kit for 0 slug(s)`
  commit), not a complete drain census: any seat flipped by the same lander
  pass outside the allocation would not be named by construction.
- Open counts are B-tier (per-seat OPEN=0 from the 09:12Z probe, identical
  zero-set); no absolute board count is claimed.
- The subject row's content is a landing audit, not a dated fact, so no
  freshness window applies to it; the freshness check on this study file still
  applies to the study's own dated sources.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19c brief allocation: git27 subject `t_261213071751d593ef` done 08:59:33Z; probe 09:12Z OPEN=0, open total 34; other open rows (Burst fully recovered, 18 READY converted at 08:48Z, 10 BURST 404 remain) | 2026-12-13 | tool (0d) | E7, E9, E10, F2, F7, cohort table |
| S2 | Landed commit `d7d9527065445fee3618130befc0c6d93f624248` and sweep neighbours `c2621e0` (git41), `8a75082` (git3), `6ff0f1c` (git28), plus the 18 other allocated commits; `git show`/`cat-file`/blob replay this run at HEAD `3ab064f` | 2026-12-13 | tool (0d) | E5, E6, E8, E9, F1, F3, F6 |
| S3 | Subject payload `studies/git27-wave269-landing-1213.md` (blob `32889df`) — the landed STUDY-note renewal, READY stanza in its READY section (branch-only PENDING), CHECK legs, freeze | 2026-12-13 | tool (0d) | E5, E11, F3, F8 |
| S4 | Sibling `studies/git47-wave279-landing-1213.md` — same wave, bracket discipline and sha-hygiene scan | 2026-12-13 | tool (0d) | F2, lessons 1-4 |
| S5 | Sibling `studies/git27-wave269-landing-1213.md` — same seat, predecessor cut, bracket/segment discipline | 2026-12-13 | tool (0d) | F2, F5, F6, lesson 3 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S7 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8 |
| S8 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08); S11 is proven math, named and excluded per
the brief.

## FILES

studies/git27-wave279-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave279-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213071751d593ef --oneline` (1 line:
  `d7d9527` on main/HEAD); `git rev-parse d7d9527:studies/git27-wave269-landing-1213.md`
  == `git rev-parse HEAD:studies/git27-wave269-landing-1213.md` (both
  `32889df…`); `git merge-base --is-ancestor d7d9527 HEAD` (exit 0);
  `git cat-file -t` on the subject payload's branch-only READY stanza yields no
  sha (PENDING), so no embedded sha to resolve.

## CHECK output (measured, not claimed; freeze `date -u` recorded at run time)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave279-landing-1213.md
37
$ python3 tools/study_freshness_check.py studies/git27-wave279-landing-1213.md
studies/git27-wave279-landing-1213.md: dated=18 oldest=2026-12-08 reference=2026-12-13
$ git log --all --grep=t_261213071751d593ef --oneline
d7d9527 SL-GOAL study git27-wave269-landing-1213 [fill19b] (burst agent git27, row t_261213071751d593ef)
# exactly one commit names the subject row -> first-try bounded negative (E8)
$ git rev-parse d7d9527065445fee3618130befc0c6d93f624248:studies/git27-wave269-landing-1213.md ; git rev-parse HEAD:studies/git27-wave269-landing-1213.md
32889df62ec3a66a8aaa4b20420dcea3f2b79f8f
32889df62ec3a66a8aaa4b20420dcea3f2b79f8f
# PASS-EQUIV: landed blob == HEAD blob (F1)
$ git merge-base --is-ancestor d7d9527 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 71.55s (0:01:11)
```

## READY

READY: branch `burst/t_26121309143391a00c` @ (HEAD at this row's freeze;
this READY line lands in the follow-up commit that carries this file, so the
line and the sha it names are never the same object — the structural pattern
stated rather than hidden, per `studies/git1-wave269-landing-1213.md` F3).
Subject landed sha `d7d9527065445fee3618130befc0c6d93f624248` (git-measured,
ancestor of HEAD, blob-equal). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config
outside this row's brief; it is not staged — commit by explicit `studies/`
path only.

## FILES

studies/git27-wave279-landing-1213.md (new — this file only)
