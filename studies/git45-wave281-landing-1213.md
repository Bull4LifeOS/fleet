# git45 wave281 landing 1213: subject row `t_2612130914411192c4` done 2026-12-13T09:43-09:44Z — READY->LANDED bracket **[144, 1759] s** (no interior second relayed for any of the 16 seats; the READY stanza embeds a sha that *resolves* but names another row's commit), squash `1f8a07b` at 09:40:36Z, position **1 of 16** in the 43 s wave281 sweep, payload freeze 09:14:41Z sits 1555 s / 64 commits before its squash, first-try bounded negative, flip->probe 240-300 s, probe 09:48Z (OPEN=0, open total 26) -> this row filed 09:54:36Z (+396 s, 2.46x the wave279 cycle's 161 s)

Study date: 2026-12-13

Slug: `git45-wave281-landing-1213` · Seat: git45 · This row (fill19e): `t_261213095436702b38` (filed 2026-12-13T09:54:36Z by row-id decode) · Subject row: `t_2612130914411192c4` (SL-GOAL study `git45-wave279-landing-1213` [fill19c], cycle279 replacement; hub `done_at` in the 2026-12-13T09:43-09:44Z landing wave per this row's brief allocation) · Landed sha: `1f8a07ba63455ad832537863454ebf7017a38a53` (git-measured squash; committer 2026-12-13T09:40:36Z; parent `54a9644`; ancestor of HEAD; blob `0ba69ac1` equals HEAD's blob) · Vehicle landed by the subject row: `studies/git45-wave279-landing-1213.md` (+330 lines, blob `0ba69ac145b431b08058c16c0248e02334625598`)

FILES: studies/git45-wave281-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first body line)

`test -e studies/git45-wave281-landing-1213.md` -> exit 1 (absent before this write);
`git log --all --oneline -- studies/git45-wave281-landing-1213.md` -> 0 lines. No row landed
this slug first, so nothing is stood down and this file is written. The in-tree
`studies/git45-wave279-landing-1213.md` is the payload the subject row landed (the object
of this audit), not a collision on this slug. Seven sibling fill19e slugs
(`git23`/`git26`/`git29`/`git41`/`git44`/`git47`/`git50`-wave281-landing-1213) already
exist on their own burst branches (commits `6e460f1`, `9d04a80`, `4b3c32e`, `5995f88`,
`6fb373a`, `78579af`, `fb3fcf2`); none is this seat's slug. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is outside this
row's brief and is never staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> exit 2 (absent), the same absence recorded
in-tree at `studies/git45-wave279-landing-1213.md:21-26` and
`studies/git44-wave281-landing-1213.md`. Per that precedent the note ships inside the
deliverable and the operative checks are the brief CHECK, the freshness tool and the full
suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git45-wave281-landing-1213.md` auditing seat git45's
  just-landed row `t_2612130914411192c4` (the fill19c row that wrote
  `studies/git45-wave279-landing-1213.md`, 330 lines), flipped done in the
  2026-12-13T09:43-09:44Z wave that zeroed sixteen seats (leader probe 09:48Z, OPEN=0
  each, open total 26): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency,
  first-try or FIX-rounds, its place in the sixteen-seat sweep, then >=5 dated sources and
  a ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table
  with row ids + timestamps + LANDED sha; >=5 dated sources; ranked conclusion winner
  first; `git status` shows only this file; brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/P/B/D/NIC), freeze-times block,
  blob-equality proof, sweep-position pricing and scored lessons come from this seat's own
  `studies/git45-wave279-landing-1213.md` (2026-12-13, the payload itself) and the sibling
  `studies/git44-wave281-landing-1213.md` (2026-12-13, same wave). Gaps only this file
  fills: (1) the subject row is measured as **position 1 of 16** — the *first* commit of
  the sweep (09:40:36Z), not a tail row as in wave279 (position 7 of 26) — so the 43 s span
  is priced from its start; (2) this subject's payload READY stanza embeds a **resolvable**
  sha `097b4e7…` (git2's SL-F row, 07:26:05Z) instead of wave279's branch-only PENDING form
  or wave268's dead pointer — a third stanza form, and `ready_note.parse()` still reads
  `branch='branch'` from it (measured, §Findings F3); (3) the payload's own recorded freeze
  (09:14:41Z, P) sits **1555 s and 64 commits** before its squash, so the interior window
  is priced, not guessed; (4) the SEEN leg is recoverable in-artefact for the first time in
  this seat's series: the payload's §CHECK output carries the pytest tail verbatim (P);
  (5) the refill metric moved against the fleet: probe->replacement filing 396 s (2.46x
  wave279's 161 s) and probe->first replacement squat 2457 s, with 7 of 16 replacement
  studies landed at this row's freeze.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer 2026-12-13T09:55:43Z; wall freeze
  `date -u` in §CHECK output). Git (tier M): squash `1f8a07b` (author == committer
  2026-12-13T09:40:36Z; parent `54a9644`; 1 file +330 -0,
  `studies/git45-wave279-landing-1213.md`; blob `0ba69ac1` equals HEAD's blob; ancestor of
  HEAD exit 0; exactly one commit in `--all` names the subject row id; builder refs absent —
  `git rev-parse --verify --quiet refs/remotes/origin/burst/t_2612130914411192c4` and the
  local `refs/heads/...` both exit 1 (128 with `--verify`'s `fatal: Needed a single
  revision`; the same call on an existing ref exits 0, measured)). Embedded READY sha `097b4e7afc7ab51c49657ad9ad08011c1405d52b`
  resolves (exit 0), is an ancestor of the squash and of HEAD, carries 0 paths of this
  payload, and is git2's `SL-F F-c13-one-goal-one-source` row (committer 07:26:05Z) — all
  measured. Payload-quoted (tier P): freeze `date -u` 2026-12-13T09:14:41Z at HEAD
  `097b4e7afc7ab51c49657ad9ad08011c1405d52b`; suite tail `5093 passed, 4 skipped, 312
  xfailed in 113.52s (0:01:53)`; §READY stanza text. Brief relays (tier B): subject done in
  the 09:43-09:44Z wave; sixteen seats zeroed; probe 09:48Z OPEN=0 each, open total 26;
  10+ BURST 404 converted. No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY
  *second* is quoted for this subject row, so those instants are NIC (ordering only).
  Intervals derived with stdlib `datetime`; parser and gate behaviour measured by running
  `superleader.ready_note.parse` and `land_gate._prefix_ok` in-tree (no network).
- **PLAN:** (1) stand-down check (above); (2) replay the squash (resolve, parent, ancestor,
  diff stat, blob vs HEAD, builder-absence, one-commit `--all` negative) and all fifteen
  sibling squashes; (3) decode both row ids and price every leg with stdlib `datetime`;
  (4) resolve the payload's embedded READY sha against the clone (exists, ancestry, tree
  contents, row id in its subject) and grade the stanza through `ready_note.parse` and
  `land_gate._prefix_ok`; (5) price the sixteen-seat sweep (chain, span, ride-alongs,
  positions, blob equality); (6) score the fleet lessons with criteria stated first; (7)
  hand the brief CHECK, freshness and full suite to the checker sub-agent; (8) commit only
  this file, then restate the READY sha in a second commit that touches only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 on the final file; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated
  and every leg tiered; READY->LANDED priced as the bracket [144, 1759] s with its bounds
  named and the interior named NIC, never pooled into a point; first-try stated as a bounded
  negative with the builder-absence caveat; sweep priced 1 of 16 with the segment bound;
  refill growth priced; ranked conclusion winner first; only this studies file staged/added;
  full suite green with its last line restated with the real sha.

## Question

Seat git45's just-landed row `t_2612130914411192c4` — the fill19c study row that wrote
`studies/git45-wave279-landing-1213.md` (330 lines) — was flipped done on the hub in the
2026-12-13T09:43-09:44Z landing wave, one of sixteen seats zeroed (leader probe 09:48Z,
OPEN=0 each, open total 26). Its allocation quotes only the done *window*: no claim,
mirror, SEEN or READY second and no READY or LANDED sha. What chain legs are repo-provable,
where did READY->LANDED time go, was it first-try or a FIX round, what does its payload
READY stanza say, and what should the fleet do first?

Answer: The landed content is stable on main (commit
`1f8a07ba63455ad832537863454ebf7017a38a53`, ancestor of HEAD, blob-equal to HEAD;
exactly one commit in `--all` names the row). Only three of the six audit legs are priced
this cycle: filed 09:14:41Z (D, row-id decode) -> payload freeze 09:14:41Z (P, in-artefact,
which is also the only in-clone SEEN-adjacent stamp: the green pytest tail its checker
measured) -> squash 09:40:36Z (M) -> flip 09:43-09:44Z (B window). READY is not
quoted anywhere in this allocation, so READY->LANDED is the honest **bracket [144, 1759] s**
(READY ∈ [freeze 09:14:41Z, squeeze 09:40:36Z]); the two measured halves are freeze->squash
1555 s and squash->flip 144-204 s. First-try is a **bounded negative**: one landed squash,
no builder ref (both refs fail `--verify`: exit 1 quiet, 128 fatal), no FIX quoted. The payload's §READY stanza
(`studies/git45-wave279-landing-1213.md` READY section) is a **third form** in this series:
it embeds a sha that *resolves* — `097b4e7afc7ab51c49657ad9ad08011c1405d52b`, git2's SL-F
row committed 07:26:05Z — which is an ancestor of this row's own squash and carries none of
this payload's paths, so a resolve-only check would pass it while
`land_gate._prefix_ok('1f8a07ba6345', '097b4e7…')` is False and `ready_note.parse()` reads
`branch='branch'`, `sha='`burst/t_2612130914411192c4`'`. The subject row is **position 1 of
16** in the sweep — the first commit of the 43 s pass, in a perfectly consecutive parent
chain with 0 ride-alongs — so its flip position inside the 09:43-09:44Z window is *not*
quotable and none is claimed. The fleet should build the resolve+tree+row READY-sha check
first: this wave supplies its counterexample for free.

## Freeze times (stated once, never pooled or smoothed)

- Subject row filed: 2026-12-13T09:14:41Z (D, row-id decode `t_2612130914411192c4`)
- Claim / BURST-404 origin: no seconds quoted for this row (NIC; writers at
  `burst/supervisor.py:469-476` — the 401/403/404 branch returns `nobrief`)
- BRIEF-MIRROR / AGENT-PULSE notes: no seconds quoted (NIC; `notes_of` keeps only `by` and
  `note`, dropping the event `at` its docstring promises — `burst/supervisor.py:102-106`)
- SEEN note (pytest line): no hub second quoted (NIC second), but the pytest tail itself is
  in-artefact: `5093 passed, 4 skipped, 312 xfailed in 113.52s (0:01:53)` (P, payload
  §CHECK output, measured by that row's checker sub-agent at the freeze below). Code form
  posts SEEN then READY on green at `burst/supervisor.py:530-539`.
- READY note at/by/sha: **at = not quoted (NIC)**; **by = the row's own payload READY
  stanza**; **branch = `burst/t_2612130914411192c4`**; **sha = `097b4e7afc7ab51c…`**, which
  resolves in-clone but is git2's SL-F row, not this row's head (P text, M resolution).
  The hub-side READY note form is `READY <branch> <sha12>` (`burst/supervisor.py:538`).
- Subject payload wall freeze: 2026-12-13T09:14:41Z (P, payload §CHECK output line; HEAD at
  that freeze `097b4e7afc7ab51c49657ad9ad08011c1405d52b`)
- Payload freeze HEAD committer stamp: 2026-12-13T07:26:05Z, subject `SL-F
  F-c13-one-goal-one-source (burst agent git2, row t_261213071653cd48fc)` (M)
- Builder commit for the subject row: none resolved — origin and local refs for
  `burst/t_2612130914411192c4` both fail `--verify` (exit 1 with `--quiet`, 128 fatal; an
  existing ref exits 0, measured this run — M); the release/builder leg is NIC
- Landed squash `1f8a07b`: 2026-12-13T09:40:36Z (M, committer 2026-12-13T04:40:36-05:00,
  parent `54a9644` = "Feed: 7 planned briefs filed as board rows, 0 dropped", 09:31:32Z)
- Subject hub LANDED note (`done_at`): 2026-12-13T09:43-09:44Z (B, window only — no per-row
  second quoted, so no flip point and no flip position is claimed)
- Landing wave: 2026-12-13T09:43-09:44Z, sixteen READY rows zeroed (B); the sixteen squashes
  are measured 09:40:36Z-09:41:19Z (M)
- Leader zero-open probe: 2026-12-13T09:48Z, OPEN=0 each, open total 26 (B, minute
  precision as relayed)
- 10+ BURST 404 converted from the 18 mirror-pending at 09:23Z (B, this row's brief)
- Replacement-row filings (this seat's and six landed siblings): 09:54:20Z-09:54:44Z (D,
  row-id decodes `t_2612130954203c2f58`, `…236dd8ac`, `…273f615e`, `…301c9e59`, `…345ddb68`,
  `…3602b38`, `…39bf831d`, `…44eef641`)
- This study row filed: 2026-12-13T09:54:36Z (D, row-id decode `t_261213095436702b38`)
- First replacement study landed in-clone: 2026-12-13T10:28:57Z (M, `6fb373a`, git44)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`; wall freeze by `date -u`
  see §CHECK output
- Scoped landed count: not quoted for this wave (NIC); open total 26 (B)

## Provenance key and evidence boundary

**M** = measured in git or by running repo code this run (`show`/`rev-parse`/`log`/
`cat-file`/`ls-tree`/blob ids, plus `superleader.ready_note.parse` and
`superleader.land_gate._prefix_ok` executed in-tree). **P** = payload-quoted: text the
subject row froze into its landed artefact. **B** = brief-relayed hub clock (no live board
read is claimed; the board dir is gitignored, `.gitignore`, and `notes_of` drops the event
`at`, `burst/supervisor.py:102-106`). **D** = row-id decode (digits after `t_` as
YYMMDDHHMMSS UTC, convention validated in-tree at `tests/test_fill23_claim_to_land_1210.py:147-148`)
or stdlib-`datetime` arithmetic from named instants. **NIC** = not in clone and not quoted,
named and never filled. A minute-precision relay (`09:48Z`) is never upgraded to a second.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured this run; **P** = payload-quoted in the landed blob; **B** =
brief-relayed hub clock; **D** = decode/derived; **NIC** = not in clone, named and never
filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:14:41Z | D (decode `t_2612130914411192c4`) | Filing instant; the filed->flip and READY-bracket bounds below; the 09:14:41Z instant agrees to the second with the payload's own recorded freeze (P, E5) | When git45 claimed the row; whether claim preceded filing |
| E2 | Claim / BURST-404 origin | not quoted for this row | NIC (writers named, `burst/supervisor.py:469-476`) | Ordering only | The claim instant; whether this row ever took a 404-mirror wait |
| E3 | BRIEF-MIRROR / AGENT-PULSE notes | not quoted | NIC (`notes_of` drops `at`, `burst/supervisor.py:102-106`) | Ordering only | Mirror/pulse instants; how the row read its brief |
| E4 | SEEN note (pytest line) | second not quoted; tail quoted in-artefact as `5093 passed, 4 skipped, 312 xfailed in 113.52s (0:01:53)` | NIC second + P tail (`burst/supervisor.py:530-539` posts SEEN then READY on green) | The suite result the row shipped with, and that its green run is frozen into the landed artefact | The hub SEEN second; whether the hub note carried the same tail; agent wall-time and model behind it |
| E5 | Subject payload wall freeze + HEAD | 2026-12-13T09:14:41Z at HEAD `097b4e7afc7ab51c49657ad9ad08011c1405d52b` | P (text M inside the landed blob; HEAD resolve M) | The last in-clone instant before the squash; the freeze equals the decode in E1 to the second, so the freeze->squash leg (1555 s) uses the artefact's own stamp, not an assumption | That the freeze is the true last write; the payload's §CHECK output is agent-stated text |
| E6 | READY note at / by / branch / sha | at = not quoted (NIC); by = row's own §READY stanza; branch `burst/t_2612130914411192c4`; sha `097b4e7afc7ab51c…` | NIC at + P value (resolution M) | That a READY-shaped artefact exists with a *resolvable* sha and that the hub requires a READY before landing (`superleader/land_gate.py:110-159`) | The READY second; that the hub note carried this sha; that the sha names this row's head — it does not (F3) |
| E7 | Landed commit = pushed tip | `1f8a07ba63455ad832537863454ebf7017a38a53`, committer 2026-12-13T09:40:36Z, parent `54a9644`, author == committer, 1 file +330 -0, ancestor of HEAD (exit 0), blob `0ba69ac1` | M | The bytes HEAD carries for the payload path; PASS-EQUIV in the weak form (landed bytes == HEAD bytes; builder bytes unreplayable); position 1 of 16 input for E10 | The push second; the builder's pre-squash bytes; the READY second |
| E8 | Hub LANDED note (`done_at`) | 2026-12-13T09:43-09:44Z (window) | B (brief) | That the flip happened inside that two-minute window; committed->flipped 144-204 s (D, E7+E8) | The exact flip second; the flip order inside the window; the sha the LANDED note quotes (NIC; the only commit carrying the payload is E7) |
| E9 | First-try / FIX rounds | exactly 1 commit in `--all` names the row (`1f8a07b`); 0 builder commits; origin and local refs for `burst/t_2612130914411192c4` both fail `--verify` (exit 1 quiet, 128 fatal, against 0 for an existing ref); no FIX quoted in the brief chain | M (bounded negative) | First-try consistency at squash granularity; no restate or send-back squash landed for this row | A hub-side FIX note with no new commit; a FIX inside a pruned builder branch; readiness inside the pruned branch |
| E10 | Wave position and sweep shape | position 1 of 16; sixteen squashes in one consecutive parent chain (`54a9644` -> `1f8a07b` -> `abbf03c` -> … -> `fdf552f`), span 43 s, 0 ride-alongs in 09:40:36Z-09:41:19Z; next commit `abbf03c` (git50) +4 s | M | That this seat's row led the sweep's commit order; that commit order is a lander-pass ordering, so second-level lag is pass offset, not builder speed; that the sixteen-seat wave is fully identified in-clone (10 fill19c + 6 fill19d subject rows) | The flip order (window only, E8); any seat's builder speed; rows this allocation does not name |
| E11 | Zero->refill context | probe 09:48Z (OPEN=0 each, open total 26, B); this row filed 09:54:36Z (D); first replacement squat 10:28:57Z (M, git44) | B + D + M | Seat zeroed; probe->my filing 396 s; probe->first replacement squat 2457 s; 7 of 16 replacement studies landed by this freeze | Leader intent; other seats' rows; whether the open total returns to >=50; absolute board counts |
| E12 | Refill cohort rework | first study commits 10:28:57Z-10:36:03Z on 7 sibling rows, then 6 restate commits 10:40:59Z-10:41:41Z (e.g. `a613ea2`, `663b1b4`) | M | That the replacement rows took restate rounds in-clone — rework is real this cycle even though the audit cannot see its reason | Why the restates happened (hub FIX text NIC); whether each restate was a K05 FIX-after-READY hold being answered |

## Stage durations (stdlib `datetime` from E1, E5, E7, E8; bounds stated, never pooled)

READY is not quoted, so READY->LANDED is reported as a **bracket**, and the interior
(claim/mirror/SEEN/READY instants) is named NIC, not estimated.

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> payload freeze | 09:14:41Z -> 09:14:41Z | **0 s** (decode and the artefact's own stamp agree to the second) | D (E1 + E5) |
| freeze -> landed squat | 09:14:41Z -> 09:40:36Z | **1555 s = 25m55s** (64 commits of repo drift in the window) | D + M (E5 + E7) |
| landed squat -> flip | 09:40:36Z -> 09:43:00Z / 09:44:00Z | **144-204 s = 2m24s-3m24s** | D (E7 M + E8 B) |
| filed -> flip (row age) | 09:14:41Z -> 09:43:00Z / 09:44:00Z | **1699-1759 s** | D (E1 + E8) |
| **READY -> LANDED (honest)** | READY ∈ [freeze 09:14:41Z, squat 09:40:36Z] -> flip 09:43-09:44Z | **bracket [144, 1759] s** = squat->flip floor + freeze->flip ceiling | D (E5 + E7 + E8), bounds only |
| READY -> landed squat | READY ∈ [freeze, squat] | bracket **[0, 1555] s** | D (E5 + E7), bounds only |
| sweep: this squat -> next squat | 09:40:36Z -> 09:40:40Z | **4 s** | M (E10) |
| sweep span (16 squats) | 09:40:36Z -> 09:41:19Z | **43 s** | M (E10) |
| flip -> zero-open probe | 09:43:00Z / 09:44:00Z -> 09:48:00Z | **240-300 s** | D (E8 + E11) |
| probe -> this row filed | 09:48:00Z -> 09:54:36Z | **396 s = 6m36s** | D (E11) |
| probe -> first replacement squat | 09:48:00Z -> 10:28:57Z | **2457 s = 40m57s** | D (E11) |

freeze->squat is 1555 / 1699-1759 = 88.4-91.5 % of the row's measured life, and the squat->
flip tail is 144-204 / 1699-1759 = 8.5-11.6 %. Because READY is unquoted, the 1699-1759 s
cannot be split into
claim/mirror/SEEN/READY legs; the only honest decomposition is the two measured halves plus
the bracket's bounds, never a single pooled "READY-to-LANDED wait". The wave279 cycle priced
the same seat's predecessor at squat->flip 170 s (position 7 of 26), so the lander's
post-commit wait is stable at 144-204 s across both waves (B-tier window both times).

## Findings

1. **PASS-EQUIV holds for the landed squash: `1f8a07b`'s blob for
   `studies/git45-wave279-landing-1213.md` is `0ba69ac145b431b08058c16c0248e02334625598`,
   equal to HEAD's blob for the same path, and `1f8a07b` is an ancestor of HEAD (exit 0).**
   Exactly one commit in `--all` names the subject row id, and both the origin and local
   refs for `burst/t_2612130914411192c4` fail `--verify` (exit 1 quiet, 128 fatal, against
   exit 0 for an existing ref — measured), so what HEAD carries is what this row
   landed (E7, E9).

2. **READY->LANDED is the bracket [144, 1759] s here, not a point — and the fill19e
   allocation quotes no interior second for *any* of the sixteen seats, measured.** The
   wave279 cycle for the same seat was also a bracket ([170, 7426] s); borrowing a point, or
   another wave's bracket, would invent a number. The flip is relayed as a two-minute
   window, so even the squat->flip leg is a band (144-204 s), and no flip position inside
   the window is quotable (E6, E8, E10).

3. **The payload's READY stanza is a third form, and it beats a dead pointer while still
   failing the machine gate.** `studies/git45-wave279-landing-1213.md` READY section:
   ``READY: branch `burst/t_2612130914411192c4` @ `097b4e7afc7ab51c49657ad9ad08011c1405d52b` ``,
   which resolves in-clone (exit 0), is an ancestor of this row's squat and of HEAD — but its
   tree carries **0** paths of this payload and its subject is git2's `SL-F
   F-c13-one-goal-one-source` row (committer 07:26:05Z). Measured in-tree:
   `ready_note.parse()` returns `{'kind': 'READY', 'branch': 'branch', 'sha':
   '`burst/t_2612130914411192c4`', ...}` (the word "branch" is read as the branch token, so
   the stanza carries no machine-readable sha at all), and
   `land_gate._prefix_ok('097b4e7afc7a', '097b4e7afc7ab51c…')` is True while
   `_prefix_ok('1f8a07ba6345', '097b4e7afc7ab51c…')` is False. A resolve-only check would
   pass the exact sha this row emitted; a tree+row check would not. The same honest
   "this sha is not my commit" caveat is printed in the stanza's following lines, so the
   form is honest but not machine-grade (E6, P resolution; parser measured this run).

4. **First-try is a bounded negative at row level on main.** One landed squat names the row;
   no builder ref survives; no FIX note is quoted. This is consistent with the land gate
   holding a post-READY FIX (`superleader/land_gate.py:134-137`) and with a builder branch
   pruned or never persisted — the second case is indistinguishable in-clone (E9).

5. **1555 s of the row's life sit between its own recorded freeze and its squat, with 64
   commits of repo drift inside.** The payload froze at 09:14:41Z on HEAD `097b4e7`
   (committer 07:26:05Z); the squat landed 09:40:36Z on parent `54a9644`
   ("Feed: 7 planned briefs filed as board rows, 0 dropped", 09:31:32Z), with
   `git rev-list --count 097b4e7..1f8a07b` = **64**. Whatever the row did in that window
   (restate, push, wait for the sweep), no in-clone stamp records it, and the hub legs are
   dropped by `notes_of` in-tree (`burst/supervisor.py:102-106`). The odd coincidence worth
   naming: the payload's freeze second equals its filing decode second exactly, so the
   freeze is P-tier artefact text that agrees with D, not a third measurement (E1, E5).

6. **The wave281 sweep is a single lander pass, fully identified in-clone.** Sixteen squashes
   at 09:40:36Z-09:41:19Z form one consecutive parent chain (`54a9644` -> `1f8a07b` ->
   `abbf03c` -> `62c869f` -> `cea11fb` -> `7647cf1` -> `afafb83` -> `450efcd` -> `444fb42` ->
   `216b788` -> `fd663db` -> `6bbf0f9` -> `e1eb1a5` -> `0f0ae44` -> `fd5af9b` -> `7dbb6aa` ->
   `fdf552f`); span 43 s, no ride-along commit inside the window; all sixteen are ancestors
   of HEAD; all sixteen blobs equal HEAD's blob for their path (16/16); each is exactly one
   studies file (+169 to +394 lines). Composition: ten fill19c subject rows (git45, git50,
   git49, git47, git46, git48, git43, git41, git44, git28) and six fill19d (git26, git23,
   git25, git42, git29, git30). This seat's squat is the **first** commit of the pass, 4 s
   ahead of git50 (E7, E10).

7. **The refill leg grew and is this cut's queue alarm.** flip->probe 240-300 s; probe
   09:48Z -> this row filed 09:54:36Z = **396 s** (2.46x the wave279 cycle's 161 s); probe
   -> first replacement squat 10:28:57Z = 2457 s; and at this row's freeze only **7 of the
   16** replacement studies are landed in-clone (git23, git26, git29, git41, git44, git47,
   git50), nine seats still empty. Landing speed (43 s for sixteen rows) and seat recovery
    (40+ min to the first replacement squat) are separate metrics; quoting only the first
   hides the second (E11).

8. **The SEEN leg is recoverable without a hub relay — from the artefact itself.** The
   subject payload's §CHECK output carries its checker's pytest tail verbatim (`5093 passed,
   4 skipped, 312 xfailed in 113.52s (0:01:53)`) at freeze 09:14:41Z. This is the only
   interior leg this cycle can fill with in-clone evidence, and it is enough to prove the
   row shipped on a green suite — the second is still NIC, but the *result* is priced (E4).

9. **Replacement rows took restate rounds in-clone this cycle.** Seven sibling fill19e rows
   landed their study at 10:28:57Z-10:36:03Z and six restate commits followed at
   10:40:59Z-10:41:41Z (e.g. `a613ea2` for git44, `663b1b4` "restate READY sha fb3fcf2c with
   CHECK outputs" for git50, then `faae8ba`). Under K05 a branch whose FIX note came after
   its READY is not landable until a new READY answers the FIX; the reason text is not in
   this clone, so the rework is measured, not explained (E12).

10. **The subject payload is a study file, not a dated fact.** One file, +330 -0; the
    freshness window applies to this study's own dated sources, not to the audited row's
    content. This row adds one studies file and no code, so no kit behaviour changes and no
    trading import runs (E4, E7).

## Cohort table — the 16-seat wave281 landing wave (all columns measured this run at HEAD `c1d3673`)

Tier M: squat sha, committer second, parent chain link, diffstat, blob-vs-HEAD equality,
ancestor exit. Tier B: the 09:43-09:44Z done window (no per-row second quoted). Tier D:
filing from row-id decode; squat->filing derived. Sorted by squat. The pass also contains no
ride-along commit inside the span (checked `09:41:19Z-09:43:30Z`), so position here is
cohort-scoped and equals the whole pass.

| Pos | Seat | Subject row id (D) | Squat (M) | Squat UTC (M) | Payload file / +lines (M) | Filed (D) | Filed->squats | Blob==HEAD (M) |
|---:|---|---|---|---|---|---|---:|---|
| 1 | **git45 (this seat)** | `t_2612130914411192c4` | `1f8a07b` | 09:40:36 | `git45-wave279-landing-1213.md` +330 | 09:14:41 | 1555 | SAME |
| 2 | git50 | `t_2612130914493dbb35` | `abbf03c` | 09:40:40 | `git50-wave279-landing-1213.md` +330 | 09:14:49 | 1551 | SAME |
| 3 | git49 | `t_261213091448791b1e` | `62c869f` | 09:40:42 | `git49-wave279-landing-1213.md` +207 | 09:14:48 | 1554 | SAME |
| 4 | git47 | `t_26121309144579b624` | `cea11fb` | 09:40:44 | `git47-wave279-landing-1213.md` +196 | 09:14:45 | 1559 | SAME |
| 5 | git46 | `t_26121309144389ea6f` | `7647cf1` | 09:40:47 | `git46-wave279-landing-1213.md` +225 | 09:14:43 | 1564 | SAME |
| 6 | git48 | `t_261213091446125cfa` | `afafb83` | 09:40:51 | `git48-wave279-landing-1213.md` +394 | 09:14:46 | 1565 | SAME |
| 7 | git43 | `t_26121309143865a4de` | `450efcd` | 09:40:55 | `git43-wave279-landing-1213.md` +330 | 09:14:38 | 1577 | SAME |
| 8 | git41 | `t_261213091437a45c12` | `444fb42` | 09:40:57 | `git41-wave279-landing-1213.md` +345 | 09:14:37 | 1580 | SAME |
| 9 | git44 | `t_26121309144044ff64` | `216b788` | 09:41:00 | `git44-wave279-landing-1213.md` +193 | 09:14:40 | 1580 | SAME |
| 10 | git26 | `t_261213091924da6d14` | `fd663db` | 09:41:04 | `git26-wave279b-landing-1213.md` +341 | 09:19:24 | 1300 | SAME |
| 11 | git23 | `t_26121309192125bbbf` | `6bbf0f9` | 09:41:07 | `git23-wave279b-landing-1213.md` +169 | 09:19:21 | 1306 | SAME |
| 12 | git25 | `t_2612130919220e2cde` | `e1eb1a5` | 09:41:09 | `git25-wave279b-landing-1213.md` +367 | 09:19:22 | 1307 | SAME |
| 13 | git42 | `t_26121309194358acf2` | `0f0ae44` | 09:41:13 | `git42-wave279b-landing-1213.md` +304 | 09:19:43 | 1290 | SAME |
| 14 | git28 | `t_261213091435014d8e` | `fd5af9b` | 09:41:15 | `git28-wave279-landing-1213.md` +352 | 09:14:35 | 1600 | SAME |
| 15 | git29 | `t_26121309192501bb09` | `7dbb6aa` | 09:41:17 | `git29-wave279b-landing-1213.md` +380 | 09:19:25 | 1312 | SAME |
| 16 | git30 | `t_2612130919279e93b6` | `fdf552f` | 09:41:19 | `git30-wave279b-landing-1213.md` +370 | 09:19:27 | 1312 | SAME |

Derived cohort numbers (stdlib, this run): squat span **43 s** (09:40:36Z-09:41:19Z);
flip window 09:43-09:44Z (B), so dwell squat->flip is 144-204 s for every seat and the flip
span is not quotable; filed->squat n=16, min **1290 s** (git42), max **1600 s**
(git28), band **310 s**, median **1554.5 s** (stdlib, recomputed this run on the corrected
legs); payload sizes 169-394 lines; blob equality 16/16; ancestry 16/16; one commit per row
in `--all` for all sixteen (measured by row-id grep per commit subject — one line each).
Commit order is **not** the filing order inside either fill: within fill19c, git28 filed
earliest (09:14:35Z) yet squashed 10th (09:41:15Z) while git45 filed 5th of 10 (09:14:41Z)
and squashed 1st; within fill19d, git23 filed earliest (09:19:21Z) and squashed 2nd while
git42 filed last (09:19:43Z) and squashed 4th of 6. The pass order is the lander's, not the
queue's — consistent with E10's lesson.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal — passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 bars re-noting the same fault).
Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the READY-sha red test with all three assertions, resolve + tree + row, because this wave proves a resolve-only check passes the exact sha git45 emitted.** Assert for every quoted or embedded sha: it resolves in-clone; its tree carries this row's payload path; and its commit subject names this row's id. Measured counterexample: `097b4e7afc7ab51c…` resolves, is an ancestor of the squat — and is git2's `SL-F F-c13-one-goal-one-source` row carrying **0** of this payload's paths (F3). Red fixtures: a sha that resolves but names another row (this one); a sha absent from all refs (wave268's `6dda2c8…`); absence of a quote reported as its own state, not as a pass. Five waves of the same seat ranked a sha check and none landed it — S07 requires the test, not a sixth note. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Fill the SEEN leg from the payload's own §CHECK output while the hub relay stays empty; make the relay complete (claim/mirror/SEEN/READY second, or an explicit n/p) for every allocated seat, keyed on the row id.** This cycle the allocation quotes 0 of 16 seats' interior seconds, but 16 of 16 payloads carry their pytest tail in-artefact (P) — the SEEN *result* is recoverable today, at zero cost, without a hub change (F8). The relay completeness counter (relayed + n/p = allocated) is falsifiable next wave against the 0/16 baseline; git21's wave266b line proved the full chain is relayable even through a 404-mirror (F2, E2, E4). | 5 | 5 | 5 | 4 | 4 | **23** |
| 3 | **Price squat->flip as a band and the READY end as a bracket, and never quote a flip position or point the relay did not give.** This wave: squat->flip 144-204 s for all sixteen seats because the flip is relayed as a window, and git45's READY->LANDED is [144, 1759] s. Squat order is 16/16 consecutive parents in a 43 s pass, so commit order is a lander-pass ordering — second-level lag differences are pass offsets, never builder speed (F2, F6). | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Track the zero-open queue (probe->refill filing, probe->first replacement squat, seats-landed fraction) as its own metric beside landing speed, because this cycle the split is 396 s / 2457 s / 7-of-16 against a 43 s sweep.** The wave279 cycle priced 161 s for the same leg; a 2.46x growth with 9 seats still empty at freeze is the alarm the landing rate hides (F7). | 4 | 4 | 5 | 5 | 4 | **22** |
| 5 | **Relay the restate reason with the restate sha so a K05 hold is priced, not guessed.** Six restate commits at 10:40:59Z-10:41:41Z after seven first squats at 10:28:57Z-10:36:03Z; the reason text is not in-clone, so the audit can measure rework but not its cause (F9). | 3 | 4 | 5 | 4 | 5 | **21** |

**Winner: lesson 1 first — the resolve+tree+row READY-sha test, with this wave's own
counterexample already in hand.** Lessons 1 and 2 together close the two halves of the same
gap: 1 makes an emitted sha falsifiable in CI, 2 makes the legs that carry it complete.
Lesson 2's SEEN-from-artefact half ships with zero code and should land on the next brief
regardless. Lesson 3 is the reporting discipline that keeps the bands honest until then;
lesson 4 is the queue metric that says what open>=50 costs in seat-minutes; lesson 5 is the
note-text change for the next restate.

## Risks

- The flip second, the probe minute, the open total and the 10+ BURST 404 conversion are
  brief-relayed (B-tier). Every leg touching the flip (squat->flip 144-204 s, READY bracket
  bounds, row age) inherits that band; the squat second (M) is the only hard anchor and it
  contradicts nothing in-clone.
- The payload's freeze stamp is P-tier artefact text that happens to equal the filing decode
  to the second; if the stamp were carried from the decode rather than measured, the 1555 s
  freeze->squat leg and the READY bracket floor move with it. The bracket's other bound
  (squat 09:40:36Z) is M-tier, so the bracket cannot widen beyond 1759 s.
- No builder ref survives for the subject row (origin and local refs both fail `--verify`,
  exit 1 quiet / 128 fatal), so the
  READY second, the builder bytes and any in-branch FIX are NIC; first-try stays a bounded
  negative, never a positive claim.
- The flip window is two minutes for all sixteen seats, so nothing in this file claims a
  flip order or a flip point; any per-seat "landing rank" reads would be invented.
- The cohort is the sixteen allocated seats identified in-clone by consecutive-parent
  squashes, not a drain census: rows flipped by the same lander pass outside this allocation
  would not be named by construction. Scoped landed counts are NIC for this wave.
- Open counts are B-tier (per-seat OPEN=0 at one probe, minute precision); no absolute
  board count is claimed, and the open>=50 target is not re-measured here.
- The replacement-cohort numbers (7 of 16 studies landed, restate commits) are measured at
  this row's freeze and will move; they are queue evidence for this cycle, not a steady
  state.
- The pre-existing `opencode.json` modification is harness-written environment config
  present before this row's first edit; it is outside this row's brief and is never staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any
age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19e brief allocation: git45 just-landed subject row in the 09:43-09:44Z wave; sixteen seats zeroed; probe 09:48Z OPEN=0 each, open total 26; 10+ BURST 404 converted; other open rows (lander sweeping, 23 landed since 09:27Z cycle280 BASE, git8 SL-PLAN 08:58:52Z) | 2026-12-13 | data (0d) | E8, E10, E11, F2, F7 |
| S2 | Landed squat `1f8a07ba63455ad832537863454ebf7017a38a53` and the fifteen sibling squashes (`abbf03c` … `fdf552f`) plus parent `54a9644`; `git show`/`cat-file`/`rev-parse`/`ls-tree`/blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E7, E9, E10, F1, F6, cohort table |
| S3 | Subject payload `studies/git45-wave279-landing-1213.md` (blob `0ba69ac1`, +330) — its freeze line at 2026-12-13T09:14:41Z, its suite tail, and its READY stanza | 2026-12-13 | tool (0d) | E4, E5, E6, F3, F5, F8 |
| S4 | Embedded READY sha `097b4e7afc7ab51c49657ad9ad08011c1405d52b` = commit of `SL-F F-c13-one-goal-one-source (burst agent git2, row t_261213071653cd48fc)`, committer 2026-12-13T07:26:05Z; resolved, ancestry and tree contents measured this run | 2026-12-13 | tool (0d) | E6, F3, lesson 1 |
| S5 | Sibling fill19e payloads on other burst branches: `studies/git44-wave281-landing-1213.md` (`6fb373a`, restated `a613ea2`), `studies/git50-wave281-landing-1213.md` (`fb3fcf2`, restate `663b1b4`, then `faae8ba`), `git47-wave281-landing-1213.md` (`78579af`), `git26-` (`9d04a80`), `git23-` (`6e460f1`), `git29-` (`4b3c32e`), `git41-` (`5995f88`) | 2026-12-13 | tool (0d) | E11, E12, F7, F9, lessons 4-5 |
| S6 | Predecessor payload `studies/git45-wave268-landing-1212.md` and its audit `studies/git45-wave279-landing-1213.md` — same seat, prior waves' bracket/segment discipline and the unbuilt sha-check lesson | 2026-12-13 | tool (0d) | F2, F5, lessons 1-3 |
| S7 | `burst/supervisor.py` — `notes_of` drops the event `at` (`:102-106`); BURST 401/403/404 brief-not-readable writer (`:469-476`); SEEN then READY machine writers (`:530-539`, READY form `READY <branch> <sha12>`); last commit `d5cdeba` 2026-12-12 | 2026-12-12 | tool (1d) | E2, E3, E4, E6, F5 |
| S8 | `superleader/land_gate.py` — `decide()` newest-READY-decides (`:110-132`), FIX-after-READY hold (`:134-137`), READY-vs-branch-head prefix hold (`:139-143`), `_prefix_ok` (`:84-91`); last commit `2bc5454` 2026-12-09 | 2026-12-09 | tool (4d) | E6, E9, F3, lesson 1 |
| S9 | `superleader/ready_note.py` — writer `READY <branch> <sha12>` (`:48-65`), `parse()` (`:107-130`, no regex, `str.split`, so a prose stanza yields `branch='branch'`); last commit `8d95d45` 2026-12-08 | 2026-12-08 | tool (5d) | E6, F3, lesson 1 |
| S10 | `tools/study_freshness_check.py` — 60-day tool limit (`TOOL_LIMIT_DAYS = 60`, `:30`), 2-year method limit (`:65-77`, `:151` STALE line, `:222` summary, `:226` exit); last commit `1a4a4c6` 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-148` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode (validated on 365 rows); last commit `ba08c52` 2026-12-11 | 2026-12-11 | method (2d) | E1, E11, cohort filed column, Risks |
| S12 | `.gitignore` (`burst/` board dir and `.superleader/` never committed) and `superleader/board.py` (board/notes shape; last commit `eefdfaa` 2026-12-09) | 2026-12-09 | tool (4d) | Evidence boundary, NIC grading |
| S13 | `datetime` stdlib — leg decomposition, bracket bounds and sweep arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Stage durations, cohort derived numbers |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S13 is proven math, named and excluded per the brief.

## FILES

studies/git45-wave281-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave281-landing-1213.md` — floor >= 5 (Done-when 1 carries >=5 dated sources)
- Freshness: `python3 tools/study_freshness_check.py studies/git45-wave281-landing-1213.md` — exit 0, no STALE line
- Suite: `python3 -m pytest -q` — this row adds one studies file and no code
- Replay proofs: `git log --all --grep=t_2612130914411192c4 --oneline` (exactly 1 line: `1f8a07b` on main/HEAD); `git rev-parse 1f8a07b:studies/git45-wave279-landing-1213.md` == `git rev-parse HEAD:studies/git45-wave279-landing-1213.md` (both `0ba69ac1…`); `git merge-base --is-ancestor 1f8a07b HEAD` (exit 0); `git rev-parse --verify --quiet refs/remotes/origin/burst/t_2612130914411192c4` and the local ref (both exit 1; 128 with `--verify`'s fatal message; an existing ref exits 0); `git rev-list --count 097b4e7..1f8a07b` = 64
- Freshly measured for this study (tier M, in-tree run, no network): `ready_note.parse` on the payload stanza; `land_gate._prefix_ok` on the embedded sha against itself and against the squat

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T11:03:59Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-wave281-landing-1213.md
44
# >= 5 dated sources verified (count on final file state)
$ python3 tools/study_freshness_check.py studies/git45-wave281-landing-1213.md
studies/git45-wave281-landing-1213.md: dated=25 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE line
$ git log --all --grep=t_2612130914411192c4 --oneline
1f8a07b SL-GOAL study git45-wave279-landing-1213 [fill19c] (burst agent git45, row t_2612130914411192c4)
# exactly one commit names the subject row -> first-try bounded negative (E9)
$ git rev-parse 1f8a07b:studies/git45-wave279-landing-1213.md ; git rev-parse HEAD:studies/git45-wave279-landing-1213.md
0ba69ac145b431b08058c16c0248e02334625598
0ba69ac145b431b08058c16c0248e02334625598
# PASS-EQUIV: landed blob == HEAD blob (F1)
$ git merge-base --is-ancestor 1f8a07b HEAD ; echo exit=$?
exit=0
# landed squat is an ancestor of HEAD
$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch \`burst/t_2612130914411192c4\` @ \`097b4e7afc7ab51c49657ad9ad08011c1405d52b\`'))"
{'kind': 'READY', 'branch': 'branch', 'sha': '`burst/t_2612130914411192c4`', 'text': 'READY: branch `burst/t_2612130914411192c4` @ `097b4e7afc7ab51c49657ad9ad08011c1405d52b`'}
# the payload stanza parses to branch='branch' and carries no machine-readable sha (F3)
$ python3 -c "from superleader.land_gate import _prefix_ok; print(_prefix_ok('097b4e7afc7a','097b4e7afc7ab51c49657ad9ad08011c1405d52b'), _prefix_ok('1f8a07ba6345','097b4e7afc7ab51c49657ad9ad08011c1405d52b'))"
True False
# the embedded sha prefix-matches itself and NOT this row's squat -> resolve-only checks pass it (F3)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 98.53s (0:01:38)
# exit 0; this row adds one studies file and no code
# re-run on the final committed state, after the READY-restate commit (wall clock
# 11:13:41Z-11:15:06Z; counts identical, exit 0):
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 84.74s (0:01:24)
```

## READY

READY: branch `burst/t_261213095436702b38`; sha `b7455d87e7f869d84f91e0491628aba70a3cf891`
— the commit that first added this file (one file, +474 lines), restated by the second commit
on this row and corrected in a third (cohort filed->squat legs only). This READY line lands
inside the commit that carries this file, so the
line and the sha it names are the same object only after that commit — the structural pattern
stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3 — and the CHECK
outputs above were measured on the final file state (grep 44, freshness `dated=25` exit 0,
suite `5093 passed, 4 skipped, 312 xfailed in 98.53s (0:01:38)`, exit 0). Subject landed sha
`1f8a07ba63455ad832537863454ebf7017a38a53` (git-measured, ancestor of HEAD, blob-equal;
builder refs absent — origin and local refs both fail `--verify`, exit 1 quiet / 128 fatal). The pre-existing `opencode.json`
modification (present before this row's first edit) is harness-written environment config
outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git45-wave281-landing-1213.md (new — this file only)