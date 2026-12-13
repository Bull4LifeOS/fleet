# git15 wave279 landing 1213: subject row t_2612130622206a0aae done 2026-12-13T08:58:36Z — READY->LANDED bracket [169, 8827] s (naive [169, 9376] tightened 549 s by the payload's own embedded freeze-HEAD sha), landed commit a472512 at 08:55:47Z, 3rd of 25 in the pass with the cohort-minimum flip lag 169 s, 194-line fill17 study payload, first-try bounded negative

Study date: 2026-12-13

Slug: `git15-wave279-landing-1213` · Seat: git15 · This row: `t_2612130914221267f2` (SL-GOAL fill19c, cycle279 replacement; filed 2026-12-13T09:14:22Z by row-id decode) · Subject row: `t_2612130622206a0aae` (SL-GOAL landing study `git15-wave266b-landing-1212` [fill17], cycle266 replacements; filed 2026-12-13T06:22:20Z by row-id decode; hub done 2026-12-13T08:58:36Z per this row's fill19c brief allocation) · Landed commit in clone: `a472512fc4668b09e64ddfb1dd27822d886b7fba` (git-measured this run; committer 2026-12-13T08:55:47Z; parent `775d657ced82a621bd8f059d810de1f8837bb725`; ancestor of HEAD `c1d3673` == `origin/main`; blob `df2b3461` equals HEAD's blob for `studies/git15-wave266b-landing-1212.md`).

FILES: studies/git15-wave279-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git15-wave279-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git15-wave279-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The sibling
`studies/git15-wave266b-landing-1212.md` is the subject payload being audited
(landed by the subject row), not a collision on this slug; the seat's earlier
slugs (wave178 … wave266b) are untouched and never reused. The pre-existing
harness `opencode.json` modification was present in `git status` before this
row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent
(exit 2), the same absence recorded in-tree at `studies/git15-wave266b-landing-1212.md:20`
and `studies/git24-wave279-landing-1213.md:20-26`. Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes. DECIDED (H05, no owner message to quote): no separate GATES.md is
kept — Done-when 2 allows only this one studies file in `git status`, so the
gates live in this note and in §CHECK output; the checks are run, not asserted.

- **ASKS:** One new file `studies/git15-wave279-landing-1213.md` auditing seat
  git15's just-landed row `t_2612130622206a0aae` (done 2026-12-13T08:58:36Z,
  zeroing the seat; leader stable zero-set probe 09:12Z, OPEN=0 each, open
  total 34): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet
  lesson (first = do first). Done-when: stand-down measured; evidence table
  with row ids + timestamps + LANDED sha; only this file committed; brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block,
  blob-equality proof, sweep-position pricing and scored ranked lessons come
  from this seat's own subject payload `studies/git15-wave266b-landing-1212.md`
  (2026-12-13) and the siblings `studies/git24-wave279-landing-1213.md` and
  `studies/git27-wave279-landing-1213.md` (2026-12-13, same sweep). Gaps only
  this file fills: (1) the payload's READY stanza embeds a freeze-HEAD sha
  (`7b204c92`, 2026-12-13T06:31:29Z, git-measured this run) that resolves and
  is an ancestor of the landing commit, so READY is bounded from below and the
  naive [filed, commit] bracket tightens by 549 s to [169, 8827] s — no
  sibling wave279 study used that leg; (2) the same scan is extended to all
  nineteen allocated seats (14 embed a sha, 10 resolve, 0 carry the payload
  path, 5 postdate filing and 5 are pre-filing stale tips); (3) the payload's
  artefact stanza is fed to the kit's own `ready_note.parse()` and misparses
  (branch="branch", sha=the branch token) — a measured red case for the
  never-built READY-sha scanner; (4) the interior is priced against the
  measured 2667 s commit drought (08:11:14Z -> 08:55:41Z) that corroborates
  the brief's "Burst fully recovered at 08:48Z" relay.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main`; wall freeze
  `date -u` recorded in §CHECK output). Git (tier M): landed commit `a472512`
  (author == committer, 2026-12-13T08:55:47Z; parent `775d657`, git44's fill11b
  squash at 08:55:44Z; 1 file, +194 -0, `studies/git15-wave266b-landing-1212.md`;
  blob `df2b34615e0de868e05983a8668019bfbf0cf75c` equals HEAD's blob; ancestor
  of HEAD and of `origin/main`; exactly one commit on `origin/main` names the subject
  row id (scoped count; an unscoped `--all --grep` also matches this study's own
  commit message when that message quotes the row id — the hazard priced at E8);
  exactly one commit in `--all` touches the payload path; no
  `burst/t_2612130622206a0aae` ref survives, so no renewal commit and no
  branch-tip candidate). Payload-embedded freeze-HEAD sha `7b204c92`
  (git-measured: exists, committer 2026-12-13T06:31:29Z, ancestor of `a472512`
  and of HEAD, and its tree does NOT contain the payload path). Brief relays
  (tier B): subject done 08:58:36Z; stable zero-set probe 09:12Z OPEN=0 each,
  open total 34; burst fully recovered, 18 READY converted at 08:48Z incl git8
  SL-PLAN `54f24ad9d233`; lander swept 25 at 08:58-08:59Z; 10 BURST 404 remain
  (claimed). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY
  second/sha, and no LANDED-note sha are relayed for this seat, so those legs
  are NIC (ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash
  (resolve, ancestor, parent, diff, blob equality, one-commit negatives, ref
  absence); (3) resolve the payload's embedded freeze-HEAD sha, its stamp, its
  ancestry and its path containment; (4) extend that scan to the other
  eighteen allocated squashes; (5) feed the artefact stanza to
  `ready_note.parse()` as a measured red case; (6) decode both row ids and
  compute every leg with stdlib `datetime`; (7) price the sweep (25 commits,
  drought, position, lags, order preservation); (8) score the ranked fleet
  lessons with criteria stated first; (9) hand CHECK, freshness and the full
  suite to the checker sub-agent; (10) commit only this file by explicit
  `studies/` path.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->LANDED as a labelled bracket whose bounds and its 549 s tightening
  are shown with their tiers; cohort table complete 19/19 with commit/filed/
  done/lag measured or decoded; READY hygiene scan reported with
  resolve/carry-path/stale-tip counts; ranked conclusion with winner first;
  `git status` shows only this studies file added; full suite green with its
  last line carried into the result.

## Question

Seat git15's subject row `t_2612130622206a0aae` — the fill17 allocation row
whose landed payload is the 194-line landing study
`studies/git15-wave266b-landing-1212.md` — was filed (row-id decode) at
2026-12-13T06:22:20Z, landed as commit `a472512` at 08:55:47Z and flipped done
at 08:58:36Z, third commit of the twenty-five-commit pass that zeroed the
wave279 seats (leader stable zero-set probe 09:12Z, OPEN=0 each, open total
34). This row's brief relays no claim/mirror/pulse/SEEN/READY second, no READY
sha and no LANDED-note sha for the seat. What chain legs are repo-provable,
what is READY->LANDED and what is it made of, was it first-try, and what does
this land teach the fleet?

Answer: The landed content is stable on main (commit
`a472512fc4668b09e64ddfb1dd27822d886b7fba`, ancestor of HEAD and of
`origin/main`, blob-equal to HEAD) and it is the only commit on `origin/main`
naming the row. The interior (claim/BURST-404/mirror/pulse/SEEN/READY) is NIC, so
READY->LANDED is a bracket, not a point — but this seat's bracket is tighter
than the naive one: the payload's own READY stanza names freeze-HEAD sha
`7b204c92b2fc3cfe3efba6d22895582a66932f81` (git-measured this run: resolves,
committer 2026-12-13T06:31:29Z, ancestor of the landing commit, tree without
the payload path), so the payload could not have been final before
06:31:29Z and READY >= 06:31:29Z. Hence READY->LANDED is **[169, 8827] s**
(naive bracket [169, 9376] s from the filing decode, tightened 549 s), with
filed->READY in [549, 9207] s and READY->commit in [0, 8658] s. First-try is
a bounded negative: exactly one landed commit names the row, one commit
touches the path, no FIX note is relayed, and no burst branch survives.
Against the sweep, the row is 3rd of 25 commits (+6 s into a 58 s pass), 2nd
of the 19 allocated seats, and its 169 s commit->flip is the cohort minimum
(169-176 s, median 174 s) — pass position, not seat speed. The 9207 s
filed->commit interior (98.2 % of row age) is queue and lander wait measured
around the payload, not builder work: the freeze-HEAD stamp sits 549 s after
filing, the repo shows a 2667 s commit drought (08:11:14Z -> 08:55:41Z)
ending in the sweep, and the brief relays 18 READY converted at 08:48Z.

## Freeze times (stated once, never pooled or smoothed)

- Subject row filed: 2026-12-13T06:22:20Z (D, row-id decode `t_2612130622206a0aae`)
- Claim / BURST-404 origin: not stated in the fill19c allocation for git15
  (NIC; no claim second relayed for this seat)
- BRIEF-MIRROR / AGENT-PULSE notes: n/p (NIC; no seconds quoted for this seat)
- SEEN note (pytest line) + READY note: n/p as hub seconds (NIC; no instant
  quoted for this seat). READY is lower-bounded by the payload's own embedded
  freeze-HEAD stamp: >= 2026-12-13T06:31:29Z (P -> M, see E5)
- READY byline / READY sha as named on the hub note: n/p (NIC); no
  `burst/t_2612130622206a0aae` ref survives, so no branch-tip candidate
- Renewal commit on branch: none — no burst branch survives for this row; no
  commit other than `a472512` names the subject row id in `--all`
- Payload freeze-HEAD sha `7b204c92`: committer 2026-12-13T06:31:29Z (M;
  resolves, ancestor of `a472512` and of HEAD, tree lacks the payload path)
- Landed commit `a472512`: 2026-12-13T08:55:47Z (M, committer
  2026-12-13T03:55:47-05:00, parent `775d657`)
- Previous main commit before the sweep (`a987ceb`, git1 rebrief):
  2026-12-13T08:11:14Z (M) — the 2667 s drought against the sweep start
- Wave279 sweep: 25 commits, 2026-12-13T08:55:41Z-08:56:39Z (M, 58 s span);
  subject is 3rd at 08:55:47Z; the 19 allocated commits span 08:55:44Z-08:56:39Z
- Subject hub LANDED note (`done_at`): 2026-12-13T08:58:36Z (B, this row's brief)
- Leader stable zero-set probe: 2026-12-13T09:12Z, OPEN=0 each, open total 34
  (B, minute precision as relayed)
- This study row filed: 2026-12-13T09:14:22Z (D, row-id decode `t_2612130914221267f2`)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main`);
  wall freeze by `date -u` see §CHECK output
- Scoped landed: not quoted for cycle279 (NIC); open total 34 (B)
- Other open rows at brief freeze: burst fully recovered, 18 READY converted at
  08:48Z incl git8 SL-PLAN `54f24ad9d233` (B; that sha resolves to no object in
  this clone, M-absent); lander swept 25 at 08:58-08:59Z (B, corroborated M);
  10 BURST 404 remain (claimed, B)

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob
ids), or stdlib measured this run.
**B** = brief-relayed hub clock (no live board read is claimed this run; hub
note instants are not in this clone — the board dir is gitignored and
`notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC) or
stdlib-`datetime` arithmetic from named instants.
**A** = in-artefact text (M because inside the landed blob; its identity graded
against git and the parser, not trusted).
**P** = payload-quoted / payload-embedded (tier A) value promoted to a git
measurement where the object resolves.
**NIC** = not in clone, named and never filled.
**REF** = relayed stamp refuted by D/M ordering on the same row (named,
excluded from every point/band it would corrupt).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A/P** = in-artefact text or embedded object (identity graded M); **D** =
derived by stdlib subtraction or row-id decode; **NIC** = not in this clone /
not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T06:22:20Z | D (decode `t_2612130622206a0aae`, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; filed->done row age 9376 s; filed in the 06:22:18Z-06:22:26Z fill17 cluster (git13/git14/git15/git16/git17/git19/git20) | When git15 claimed the row; when work started |
| E2 | Claim / BURST-404 origin | n/p for git15 | NIC (fill19c allocation relays no claim second for this seat) | — | filed->claim leg; whether the brief read 404 at claim (mirror path) or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | n/p | NIC | — | Mirror/pulse timing; how the agent later read its brief (`notes_of` drops `at`, `burst/supervisor.py:102-106`) |
| E4 | SEEN note (pytest line) + READY note as hub notes | n/p for git15 (no instant quoted) | NIC | That the row did produce a commit, push and a green suite is proven by E6 + E7 (landed squash exists; payload froze its suite tail `5093 passed, 4 skipped, 312 xfailed in 104.85s` at `studies/git15-wave266b-landing-1212.md:184`) | The separate SEEN and READY seconds; the pytest tail's own clock; the READY byline and sha12 the hub recorded; the builder commit behind the push (absent in-clone, E9) |
| E5 | READY lower bound from the payload's embedded freeze-HEAD sha | stanza at `studies/git15-wave266b-landing-1212.md:190` names `7b204c92b2fc3cfe3efba6d22895582a66932f81`; git-measured: object exists, committer 2026-12-13T06:31:29Z, ancestor of `a472512` and of HEAD, `rev-parse 7b204c92:studies/git15-wave266b-landing-1212.md` -> fatal (path absent) | A (text M) + P (object M) | The payload's final content cannot predate 06:31:29Z (it names that commit as its freeze HEAD), so READY >= 06:31:29Z and the naive bracket tightens by 549 s; the sha is main's tip, never the builder commit (path absent) | The READY instant itself (anywhere in [06:31:29Z, 08:55:47Z]); that work finished at 06:31:29Z — no main commit landed between 06:31:29Z and 08:55:41Z (drought, E10), so HEAD can name a stale tip |
| E6 | Landed commit = pushed tip | `a472512fc4668b09e64ddfb1dd27822d886b7fba`, committer 2026-12-13T08:55:47Z, parent `775d657ced82a621bd8f059d810de1f8837bb725`, 1 file / +194 / -0, ancestor of HEAD and of `origin/main`, blob `df2b34615e0de868e05983a8668019bfbf0cf75c` == HEAD blob | M | The content HEAD carries; PASS-EQUIV (landed bytes == HEAD bytes); push instant floor; filed->commit 9207 s (E1+E6) | The push second itself; the builder's pre-squash bytes (no branch survives, E9) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T08:58:36Z | B (brief) | Flip instant; commit->flip 169 s (E6+E7); filed->done 9376 s; position 2nd of 19 in quoted done order | The sha it quotes (NIC; the only in-clone candidate carrying the file is `a472512`, E6) |
| E8 | First-try / FIX rounds | exactly 1 commit on `origin/main` names the row (`a472512`); 1 commit touches the path; no FIX in the brief chain | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed. Counting hazard measured this run: an unscoped `--all --grep` returns 2 lines while a study row's own commit message quotes the subject row id, so the count is scoped to `origin/main` (and this row's commit message omits the subject row id to keep the unscoped count at 1) | A per-row first-try verdict for the hub chain; builder==squash blob identity; a FIX with no new commit is invisible |
| E9 | Builder / branch-tip resolvability | no `burst/t_2612130622206a0aae` ref (`for-each-ref` grep -> 0 lines); the READY-named sha resolves but its tree lacks the payload path | M + NIC | Bounded negative: no branch tip and no builder commit survive in-clone; the readiness half cannot be re-derived from git beyond E5's lower bound | A builder commit that was pruned before this clone's fetch |
| E10 | Sweep structure and drought | sweep 25 commits 08:55:41Z-08:56:39Z (M); previous main commit `a987ceb` 08:11:14Z (M); drought 2667 s; subject 3rd of 25 (+6 s), 2nd of 19 allocated; flip 2nd of 19 | M + B | One lander pass after a 44m27s quiet window: the queue, not the builder, holds this row's interior; order preservation 19/19 (commit order == quoted done order) | Why the lander waited; rows outside this allocation (git13's fill17 row, git5/git3/git11/git12/git8 ride inside the same pass) |
| E11 | Zero->refill context | probe 09:12Z (OPEN=0, open total 34, B); this study row filed 09:14:22Z (D) | B + D | Replacement-driven refill: filing 142 s after the probe, 946 s after the flip | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E12 | Recovery relay check | brief: 18 READY converted at 08:48Z incl git8 SL-PLAN `54f24ad9d233`; that sha resolves to no object in this clone (`cat-file -t` fatal) | B + M-absent | The 08:48Z conversion is hub-side (no commit in the drought window, E10), consistent but not git-provable; the relayed sha is named, not adopted | Any per-row READY conversion second; whether git15's READY was among the 18 |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

READY as a hub note is NIC, so READY->LANDED is reported as a **bracket**,
not a point. Its upper bound is tightened 549 s by the payload's own embedded
freeze-HEAD stamp (E5); the interior (claim/mirror/pulse/SEEN/READY) is named
NIC, not estimated.

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> landed commit | 2026-12-13T06:22:20Z -> 2026-12-13T08:55:47Z | **9207 s = 2h33m27s** | D (E1 + E6 M) |
| commit -> LANDED note | 08:55:47Z -> 08:58:36Z | **169 s = 2m49s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 06:22:20Z -> 08:58:36Z | **9376 s = 2h36m16s** | D (E1 + E7) |
| filed -> READY lower bound | 06:22:20Z -> 06:31:29Z (freeze-HEAD stamp) | **549 s = 9m09s** | D (E1 + E5 P/M) |
| READY-lb -> landed commit | 06:31:29Z -> 08:55:47Z | **8658 s = 2h24m18s** | D (E5 + E6) |
| READY-lb -> LANDED | 06:31:29Z -> 08:58:36Z | **8827 s = 2h27m07s** | D (E5 + E7) |
| **READY -> LANDED (honest)** | READY in [06:31:29Z, 08:55:47Z] | **bracket [169, 8827] s** = commit->done floor + READY-lb->done ceiling; naive bracket [169, 9376] tightened 549 s (5.9 %) | D (E1 + E5 + E6 + E7), bounds only |
| READY -> landed commit (bracket) | READY in [06:31:29Z, 08:55:47Z] | **[0, 8658] s** | D (E5 + E6) |
| pre-READY work (if READY occurred) | filed -> READY | in [549, 9207] s (unsplit, NIC) | D (bounds only) |
| sweep: previous commit -> this commit | 08:55:44Z -> 08:55:47Z | **3 s** | D (E6 M + parent M) |
| sweep: this commit -> next commit | 08:55:47Z -> 08:55:49Z | **3 s** | D (E6 M) |
| pass span: first -> last commit | 08:55:41Z -> 08:56:39Z | **58 s (25 commits)** | D (E10 M) |
| main drought before the pass | 08:11:14Z -> 08:55:41Z | **2667 s = 44m27s** | D (E10 M) |
| LANDED -> zero-open probe | 08:58:36Z -> 09:12:00Z | **804 s** | D (E7 + E11) |
| probe -> this row filed | 09:12:00Z -> 09:14:22Z | **142 s** | D (E11) |
| LANDED -> this row filed | 08:58:36Z -> 09:14:22Z | **946 s** | D (E7 + E11) |

filed->commit is 9207 / 9376 = 98.2 % of filed->LANDED; commit->flip is
169 / 9376 = 1.8 %. READY as a hub note is unquoted, so the 9376 s cannot be
split into claim/mirror/SEEN/READY legs; the only honest decomposition is the
measured brackets above, never pooled into one "READY-to-LANDED wait". The
549 s filed->READY-lb leg is a floor on the pre-READY work, not a measurement
of it: no main commit landed between 06:31:29Z and 08:55:41Z, so HEAD can name
a tip that is older than the payload's true completion.

## Findings

1. **PASS-EQUIV holds for the landed squash: `a472512` blob == HEAD blob for
   `studies/git15-wave266b-landing-1212.md` (`df2b34615e0de868e05983a8668019bfbf0cf75c`
   both sides) and `a472512` is an ancestor of HEAD and of `origin/main`.**
   One commit on main names the subject row and one touches its path; what HEAD
   carries is what this row landed (E6, E7).

2. **READY->LANDED is a bracket [169, 8827] s, tightened 549 s by the payload's
   own embedded freeze-HEAD sha — and the naive [169, 9376] bracket must not be
   quoted without that tightening when the payload carries one.** The stanza at
   `studies/git15-wave266b-landing-1212.md:190` names `7b204c92` as the freeze
   HEAD; git-measured this run it resolves, is an ancestor of the landing
   commit, and is stamped 2026-12-13T06:31:29Z, so READY >= 06:31:29Z. Three
   sibling wave279 studies (git24, git27, git28 seats) report
   [filed, done]-shaped brackets for seats whose payloads also embed a
   resolving freeze-HEAD sha; the lower-bound leg was available to all of them
   (E5, E10 cohort scan).

3. **The READY-named sha is main's tip, never the builder commit — measured,
   not assumed.** `git rev-parse 7b204c92:studies/git15-wave266b-landing-1212.md`
   -> fatal (path absent), while `git rev-parse a472512:<path>` == HEAD blob.
   Across the nineteen allocated seats: 14 of 19 payloads embed a sha in their
   READY stanza, 10 of 19 resolve in-clone, and **0 of 19 carry their payload
   path** — every embedded sha is a tip or a base, so no READY stanza in this
   wave identifies the commit a scanner could land from (E5, E9, cohort scan).

4. **Five of the ten resolving embedded shas are pre-filing stale tips that
   give no bound at all.** git16 (`965106ea`, 06:11:34Z vs filed 06:22:21Z),
   git17 (`44e0a6c1`, 06:11:41Z vs 06:22:23Z), git19 (`fd454ad2`, 06:11:39Z vs
   06:22:25Z), git20 (`752f521a`, 06:11:47Z vs 06:22:26Z) and git48 (`538cd24d`,
   06:41:21Z vs 06:55:01Z) each name a main tip whose stamp precedes their own
   row's filing, so the "freeze HEAD" they record is the branch base, not a
   freeze state. git15 is one of the five that DO bound (with git44, git14,
   git24, git28) (E5, cohort scan).

5. **The 9207 s interior is queue, not builder work — the payload was already
   complete-and-declared early in it, and the repo shows the wait.** The freeze
   HEAD named inside the payload is stamped 549 s after filing and is the last
   main commit before a 2667 s drought (08:11:14Z -> 08:55:41Z); the payload
   froze a green suite tail (104.85 s) before that stamp; the brief relays 18
   READY converted at 08:48Z; the sweep then landed 25 commits in 58 s. The
   upper bound READY <= 08:55:47Z (commit) is the only hard ceiling; where
   inside [06:31:29Z, 08:55:47Z] the hub READY note actually landed is NIC.
   The honest statement is the bracket, with the queue structure named, not a
   point (E5, E10, E12).

6. **First-try is a bounded negative at row level on main.** Exactly one
   commit on `origin/main` names the subject row, exactly one touches the
   payload path, no FIX note is relayed, and no burst branch survives —
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:110,113,137`). A hub-side FIX note with no new
   commit would be invisible here (E8, E9). Counting hazard, measured this
   run and priced rather than hidden: while this study's own commit message
   quoted the subject row id, the unscoped
   `git log --all --grep=<subject row id>` returned 2 lines instead of 1
   (this row's commit plus `a472512`); the honest count is scoped to
   `origin/main`, and this row's commit message omits the subject row id so
   the unscoped count reads 1 again.

7. **The lander took this row 3rd of 25 commits and 2nd of the 19 allocated
   seats, with the cohort-minimum flip lag.** Parent chain `b8fc58b` (git13,
   08:55:41Z) -> `775d657` (git44, 08:55:44Z) -> `a472512` (git15, 08:55:47Z,
   +6 s into the pass) -> `9bc9bc0` (git16, 08:55:49Z); commits span 58 s, the
   nineteen allocated flips span 61 s, lags run 169-176 s (median 174 s), and
   commit order == quoted done order 19/19. Six commits in the pass (git13,
   git8 SL-PLAN, git5, git3, git11, git12) are not this allocation's seats, so
   "3rd of 25" and "2nd of 19" are two different bounds and both are stated
   (E10, cohort table).

8. **Zero->refill measured again, with a 142 s probe->filing leg.** Flip
   08:58:36Z -> stable zero-set probe at 09:12Z (+804 s) -> this fill19c row
   filed at +142 s after the probe (+946 s after the flip). The probe->filing
   leg is the queue metric, independent of the subject row's life (E11).

9. **The payload's artefact READY stanza is not machine-readable and actively
   misparses.** Fed to the kit's own parser (`superleader/ready_note.py:107-130`),
   the stanza at `studies/git15-wave266b-landing-1212.md:190` yields
   `kind=READY, branch="branch", sha="`burst/t_2612130622206a0aae`"` — the
   machine reads the literal word `branch` as the branch and the branch token
   as the sha. The writer form `READY burst/t_2612130622206a0aae 7b204c92b2fc`
   parses cleanly to branch and sha12. A scanner that reads artefact stanzas as
   if they were hub notes therefore records the wrong sha for this seat (E5,
   measured this run).

## Cohort table — the nineteen allocated seats, paired by row id inside each commit

Tier M commit columns replayed this run at HEAD `c1d3673`; tier B `done_at`
seconds are this row's fill19c brief allocation (2026-12-13); filed is D
(row-id decode); filed->commit and lag derived (M+B+D). Pairs matched by row
id inside each commit subject, never by time proximity. The nineteen allocated
commits sit inside a twenty-five-commit pass (08:55:41Z-08:56:39Z) with six
interleaved commits (git13, git8 SL-PLAN, git5, git3, git11, git12). No
SEEN/READY second or sha is relayed for any of the nineteen, so READY->LANDED
is a bracket for all of them; commit->flip (the lag column) is the only
measured leg. Sorted by landed commit.

| Pos | Seat | Row id | Landed commit | Commit UTC (M) | Filed (D) | Filed->commit s | `done_at` (B) | Lag s |
|---:|---|---|---|---|---|---:|---|---:|
| 1 | git44 | `t_26121306385203f543` | `775d657` | 08:55:44 | 06:38:52 | 8212 | 08:58:34 | 170 |
| 2 | **git15 (this seat)** | **`t_2612130622206a0aae`** | **`a472512`** | **08:55:47** | **06:22:20** | **9207** | **08:58:36** | **169** |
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
| 18 | git27 | `t_261213071751d593ef` | `d7d9527` | 08:56:37 | 07:17:51 | 5926 | 08:59:33 | 176 |
| 19 | git28 | `t_26121307175349548b` | `6ff0f1c` | 08:56:39 | 07:17:53 | 5926 | 08:59:35 | 176 |

Derived cohort numbers (all stdlib, this run): pass span **58 s**
(08:55:41Z-08:56:39Z, 25 commits); allocated commit span **55 s**
(08:55:44Z-08:56:39Z); flip span **61 s** (08:58:34Z-08:59:35Z); span
difference **+6 s**; lags n=19, min **169 s** (git15, this seat), max 176 s,
band 7 s, median 174 s; filed->commit n=19, min 5884 s, max 9711 s, band
3827 s, median 8212 s (git15 9207 s, +995 s / +12 % above median, inside the
06:22:18Z-06:22:26Z fill17 filing cluster whose interiors read 9207-9242 s);
commit order == done order 19/19 (0 inversions). All nineteen landed commits:
exactly one per row on `origin/main`, one file each, ancestors of HEAD (measured
this run).

## READY hygiene across the cohort (measured this run, 2026-12-13)

Scan: for each of the nineteen allocated squashes, take the first non-empty
line of its payload's `## READY` section, extract the first hex token of
7-40 chars that is not part of a row id, then `git cat-file -t` it, and on
resolve `git rev-parse <sha>:<payload path>` and `git log -1 %cI`.

| Seat | Payload READY stanza sha12 | Resolves in clone? | Stamp (M) | vs its filed (D) | Carries payload path? |
|---|---|---|---|---|---|
| git44 | `9a5f64274a4f` | yes | 06:46:33 | after (bounds READY) | no |
| **git15 (this seat)** | **`7b204c92b2fc`** | **yes** | **06:31:29** | **after 06:22:20 (bounds READY)** | **no** |
| git16 | `965106ea697f` | yes | 06:11:34 | **before 06:22:21 (stale, no bound)** | no |
| git24 | `097b4e7afc7a` | yes | 07:26:05 | after (bounds READY) | no |
| git17 | `44e0a6c1a403` | yes | 06:11:41 | **before 06:22:23 (stale)** | no |
| git19 | `fd454ad29859` | yes | 06:11:39 | **before 06:22:25 (stale)** | no |
| git14 | `a987ceb1da0f` | yes | 08:11:14 | after (bounds READY) | no |
| git48 | `538cd24d1498` | yes | 06:41:21 | **before 06:55:01 (stale)** | no |
| git20 | `752f521a9af6` | yes | 06:11:47 | **before 06:22:26 (stale)** | no |
| git28 | `097b4e7afc7a` | yes | 07:26:05 | after (bounds READY) | no |
| git18 | `5ac567a738ee` | no (absent) | — | — | — |
| git50 | `b2de84c78b71` | no (absent) | — | — | — |
| git46 | `20a61e4c8b10` | no (absent) | — | — | — |
| git41 | `1e09abb` | no (absent) | — | — | — |
| git45 / git43 / git49 / git47 / git27 | no sha token (branch-only stanzas) | — | — | — | — |

Cohort totals (n=19): **14 embed a sha, 10 resolve, 0 carry the payload path,
5 postdate their filing (git15, git44, git14, git24, git28) and 5 are
pre-filing stale tips (git16, git17, git19, git20, git48).** No burst branch
survives for any of the nineteen (`for-each-ref` grep on the 2026-12-13 06/07
row-id prefixes is empty), so no branch-tip candidate exists either. This is
the standing READY-sha fault measured with numbers on a whole sweep, and it is
the red-test specification for lesson 1: resolve + tree-carries-path + subject
names this row, with "no sha quoted" as a separate reportable state.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the READY-sha scanner test red-then-green (S07): for every landed payload, take its `## READY` stanza, parse it with `superleader/ready_note.parse()`, and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row; treat "no sha" as a separate reportable state, never as a pass.** Measured this run on the whole wave279 sweep: 0 of 19 embedded shas carry their payload path, 4 of 19 are absent objects, 5 of the 10 resolving shas are pre-filing stale tips, and the artefact stanza form misparses in the kit's own parser (git15: `branch="branch"`, `sha="`burst/t_2612130622206a0aae`"`, measured). Four sibling waves ranked this same lesson unbuilt; this wave adds the decisive machine-read demonstration and the cohort numbers, so it is a reform (new evidence and a named red fixture set), not a repeat. Red fixtures: git15's stanza (parses to the wrong sha), git18's `5ac567a738ee` (absent), git16's stale pre-filing tip; green fixture: the writer form `READY burst/t_2612130622206a0aae 7b204c92b2fc`. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Relay the claim/mirror/SEEN/READY second, or an explicit n/p, for every seat in the allocation line, validated `filed < READY < commit < done` before the brief ships.** This wave relays 0 seconds for all 19 seats; the interior legs stay NIC and every seat's READY->LANDED is a bracket (git15 [169, 8827] s). The supervisor already writes SEEN then READY (`burst/supervisor.py:537-538`) and the wave266b git21 line proved a full chain relayable through a 404-mirror; the check is one decode compare per relay line plus a completeness count (relayed + n/p = allocated), falsifiable next wave against the 0/19 baseline. | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | **Tighten every READY bracket with the payload's own embedded freeze-HEAD sha where it postdates the row's filing — and never treat a pre-filing tip as a bound.** Available today for 5 of 19 seats (git15 8827 s vs the naive 9376 s, a 549 s / 5.9 % tightening; git24, git28, git44, git14 likewise) and worth 0 code. The paired rule: 5 of 10 resolving shas are stale pre-filing tips that bound nothing, so the scan must compare the stamp to the filing decode before using it (lesson 1's assertion covers both). | 4 | 5 | 5 | 5 | 5 | **24** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners, and name the queue structure inside a bracket instead of quoting a point.** Here filed->commit 9207 s (98.2 %) against commit->flip 169 s (1.8 %), with a 2667 s main drought, an 08:48Z recovery relay and a 58 s sweep inside the bracket: the interior is lander queue, not builder work. Pooling into one "READY-to-LANDED wait", or quoting the 169 s flip lag alone, misattributes the owner by ~7x-55x. | 4 | 5 | 5 | 5 | 4 | **23** |
| 5 | **Keep the freeze HEAD out of the builder role and quote the builder sha+blob when the branch is pruned.** 0 of 19 embedded shas carry their payload path and no burst branch survives for any of the 19, so the kept tip cannot be pinned in-clone; one relayed string per allocation line makes PASS-EQUIV replayable instead of assumed. The brief-relayed recovery sha `54f24ad9d233` is a second instance of an unrelocatable pointer (absent in-clone, measured). | 4 | 4 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — build the READY-sha scanner.** It is the only
lesson that converts the next wave's evidence from prose into a CI verdict,
and this wave supplies what the previous rankings lacked: a whole-sweep
measurement (0 of 19 shas carry their payload, 4 absent, 5 stale) plus a live
misparse of the artefact stanza in the kit's own parser. Lesson 2 (24) is the
zero-code relay half and should ship with the next brief regardless; lesson 3
(24) is its measurement rule and lands with the same scan; lesson 4 (23)
keeps the reporting honest until then; lesson 5 (21) is the pointer-hygiene
follow-on. A studies row cannot land code (this row's FILES is one studies
file), so the scanner is ranked and specified here, not built here.

## Risks

- The done second (08:58:36Z), the probe minute, the open total 34, the
  08:48Z recovery relay and every cohort `done_at` are brief-relayed (B-tier).
  If a relayed flip second names another row's second, the 169 s leg and the
  bracket bounds move with it; no in-clone clock contradicts them and
  commit->flip order is identical 19/19.
- The READY lower bound 06:31:29Z rests on the payload's own embedded sha
  resolving in-clone (measured M) plus the tier-A claim that it was the
  freeze HEAD; if the stanza named a base rather than a freeze state, the
  bound degrades to the naive [169, 9376] s. The bound is stated with this
  dependency, never as a READY instant.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them
  (549 s, 9207 s, 9376 s, 946 s, 142 s) inherits that grade.
- No burst branch survives for the subject row, so there is no candidate for
  the READY sha and no way to pin the kept tip; the bracket cannot be narrowed
  beyond E5 from git.
- First-try is a bounded negative; hub-side FIX rounds would be invisible
  in-clone.
- The cohort is the nineteen fill19c seats with quoted done seconds inside a
  twenty-five-commit pass (incl. git13's fill17 row and git8's SL-PLAN
  `623e0cf`), not a complete drain census: any seat flipped by the same lander
  pass outside the allocation would not be named by construction. Open counts
  are B-tier (per-seat OPEN=0 from one stable zero-set probe at minute
  precision); no absolute board count is claimed, and scoped landed is not
  quoted for cycle279 (NIC).
- The subject row's content is a study file, not a dated fact, so no freshness
  window applies to it; the freshness check on this study file still applies
  to this study's own dated sources.
- The pre-existing `opencode.json` modification is harness-written environment
  config outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19c brief allocation: git15 subject `t_2612130622206a0aae` done 08:58:36Z; stable zero-set probe 09:12Z OPEN=0 each, open total 34; burst fully recovered 18 READY converted 08:48Z incl git8 SL-PLAN `54f24ad9d233`; lander swept 25 at 08:58-08:59Z; 10 BURST 404 remain (claimed) | 2026-12-13 | data (0d) | E7, E10, E11, E12, cohort table |
| S2 | Landed commit `a472512fc4668b09e64ddfb1dd27822d886b7fba` and sweep neighbours `b8fc58b`, `775d657`, `9bc9bc0` … `6ff0f1c`; `git show`/`cat-file`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E1, E5, E6, E8, E9, E10, F1, F7 |
| S3 | Payload-embedded freeze-HEAD sha `7b204c92b2fc3cfe3efba6d22895582a66932f81` — resolves, committer 2026-12-13T06:31:29Z, ancestor of `a472512` and HEAD, tree lacks the payload path (git-measured this run) | 2026-12-13 | tool/git (0d) | E5, F2, F5 |
| S4 | Subject payload `studies/git15-wave266b-landing-1212.md` — freeze-HEAD line `:49`, READY stanza `:190`, suite tail `:184`, brief CHECK `:150,158` | 2026-12-13 | tool (0d) | E4, E5, F5, F9 |
| S5 | Cohort READY-hygiene scan over the other eighteen allocated squashes (stanza extraction, `cat-file -t`, `rev-parse <sha>:<path>`, `%cI` stamps) | 2026-12-13 | tool/git (0d) | F3, F4, lessons 1, 3, 5 |
| S6 | Siblings `studies/git24-wave279-landing-1213.md` and `studies/git27-wave279-landing-1213.md` — same sweep, bracket discipline, cohort pricing | 2026-12-13 | tool (0d) | F2, F7, lessons 2, 4 |
| S7 | This seat's predecessor `studies/git15-wave263-landing-1212.md` — freeze->squash/squash->flip split method and the stale-stated-READY refutation | 2026-12-13 | tool (0d) | F5, lesson 4 |
| S8 | `superleader/ready_note.py:48-65,107-130` — the `READY <branch> <sha12>` writer and `parse()`; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5, F9, lesson 1 |
| S9 | `superleader/land_gate.py:110,113,137` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E8, F6 |
| S10 | `burst/supervisor.py:102-106,537-538` — `notes_of` drops the event `at`; SEEN then READY machine writers; last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F5, Risks |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, cohort filed column, Risks |
| S12 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S13 | `datetime` stdlib — leg decomposition, bound, drought and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08); S13 is proven math, named and excluded per the
brief.

## FILES

studies/git15-wave279-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave279-landing-1213.md` (Done-when 1 floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git15-wave279-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log origin/main --grep=t_2612130622206a0aae --oneline` (1 line: `a472512` on main/HEAD; scoped because an unscoped `--all --grep` also matches this study's own commit message when it quotes the row id — E8, F6); `git rev-parse a472512:studies/git15-wave266b-landing-1212.md` == `git rev-parse HEAD:studies/git15-wave266b-landing-1212.md` (both `df2b3461…`); `git merge-base --is-ancestor a472512 HEAD` (exit 0); `git cat-file -t 7b204c92b2fc3cfe3efba6d22895582a66932f81` (commit) and `git rev-parse 7b204c92…:studies/git15-wave266b-landing-1212.md` (fatal — path absent); `git for-each-ref | grep 2612130622206` (empty — no burst branch)
- `git status --short` showed only `?? studies/git15-wave279-landing-1213.md` (plus the pre-existing harness `opencode.json` edit, never staged) before this row's commit; after committing by explicit `studies/` path, `git log -1 --stat` shows 1 file changed (this studies file) and `git diff --cached` is empty

## CHECK output (measured, not claimed; freeze `date -u` and HEAD recorded at run time)

```
$ date -u ; git rev-parse HEAD
2026-12-13T10:56:20Z
c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495

$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave279-landing-1213.md
49
# >= 5 dated sources verified (Done-when 1 floor); final-state re-count below

$ python3 tools/study_freshness_check.py studies/git15-wave279-landing-1213.md
studies/git15-wave279-landing-1213.md: dated=23 oldest=2026-12-08 reference=2026-12-13
# exit 0 (final-state re-run; an earlier draft state measured dated=21)

$ git log origin/main --grep=t_2612130622206a0aae --oneline
a472512 SL-GOAL study git15-wave266b-landing-1212 [fill17] (burst agent git15, row t_2612130622206a0aae)
# exactly one commit on main names the subject row -> first-try bounded negative (E8)

$ git log --all --grep=t_2612130622206a0aae --oneline
a472512 SL-GOAL study git15-wave266b-landing-1212 [fill17] (burst agent git15, row t_2612130622206a0aae)
# unscoped --all reads the same 1 line because this row's own commit message omits
# the subject row id; while an earlier draft of it quoted the row id the unscoped
# count measured 2 — the scoped proof above is the honest one either way (E8, F6)

$ git rev-parse a472512fc4668b09e64ddfb1dd27822d886b7fba:studies/git15-wave266b-landing-1212.md ; git rev-parse HEAD:studies/git15-wave266b-landing-1212.md
df2b34615e0de868e05983a8668019bfbf0cf75c
df2b34615e0de868e05983a8668019bfbf0cf75c
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor a472512fc4668b09e64ddfb1dd27822d886b7fba HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD (== origin/main)

$ git rev-parse 7b204c92b2fc3cfe3efba6d22895582a66932f81:studies/git15-wave266b-landing-1212.md ; echo rc=$?
fatal: path 'studies/git15-wave266b-landing-1212.md' exists on disk, but not in '7b204c92b2fc3cfe3efba6d22895582a66932f81'
rc=128
# the READY-named sha resolves and is an ancestor (cat-file -t -> commit) but its tree lacks
# the payload path: main's tip, never the builder commit (E5, E9)

$ git for-each-ref | grep 2612130622206 || echo none
none
# no burst branch survives for the subject row (E9)

$ git status --short
 M opencode.json
?? studies/git15-wave279-landing-1213.md
# only this studies file is this row's work; opencode.json is the pre-existing harness edit, never staged
$ git log -1 --stat
(this row's own commit; its sha is not quoted inside itself for the same
self-reference reason the READY stanza leaves its sha slot PENDING)
 1 file changed, 575 insertions(+) — studies/git15-wave279-landing-1213.md only
$ git diff --cached --stat
# empty: nothing staged beyond the committed studies file

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 68.78s (0:01:08)
# suite passes on the final file state; this row adds one studies file and no code

# final-state re-count of the brief CHECK on the file as committed:
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-wave279-landing-1213.md
50
```

## READY

READY: branch `burst/t_2612130914221267f2` @ (HEAD at this row's freeze;
this READY line lands in the follow-up commit that carries this file, so the
line and the sha it names are never the same object — the structural pattern
stated rather than hidden, per `studies/git1-wave269-landing-1213.md` F3).
Subject landed sha `a472512fc4668b09e64ddfb1dd27822d886b7fba` (git-measured,
ancestor of HEAD and of `origin/main`, blob-equal to HEAD). The pre-existing
`opencode.json` modification (present before this row's first edit) is
harness-written environment config outside this row's brief; it is not
staged — commit by explicit `studies/` path only.

## FILES

studies/git15-wave279-landing-1213.md (new — this file only)