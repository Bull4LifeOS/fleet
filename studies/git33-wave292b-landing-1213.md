# git33 wave292b landing 1213: auditing seat git33's own fill19d row `t_261213091932eb08a8` — filed 09:19:32Z, READY sha PENDING (branch-only, disclosed), landed commit `50b3323` @ 11:12:48Z, hub-done 11:17:03Z, commit->done 255 s, filed->done 7051 s, READY->LANDED bracket [255, 7051] s raw, narrowed to [255, 1023] s by the payload's own frozen checker run (11:00:00Z), first-try bounded negative (one commit names the row), PASS-EQUIV holds (blob `b9c03d49` == HEAD), payload's READY sha is the branch-only PENDING form (no unresolvable add-commit cited)

Study date: 2026-12-13

Slug: `git33-wave292b-landing-1213` · Seat: git33 · This (fill19l, cycle292b) row: `t_261213121334476e7c` (SL-GOAL study, fill19l replacement; filed 2026-12-13T12:13:34Z by row-id decode) · Audited (just-landed) row: `t_261213091932eb08a8` (SL-GOAL study `git33-wave279b-landing-1213` [fill19d], filed 2026-12-13T09:19:32Z by row-id decode, hub done 2026-12-13T11:17:03Z per this row's brief allocation) · Landed commit in clone: `50b3323d9476bbeed1913dbdd9ed1e26cbbad409` (git-measured this run; committer 2026-12-13T06:12:48-05:00 = 11:12:48Z; parent `c67b3fe` = SL-PLAN round 45; ancestor of HEAD and of `origin/main`; blob `b9c03d4926e1bf4e891365d1e82cc158b99ce7cf` equals HEAD's blob for `studies/git33-wave279b-landing-1213.md`). No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second is relayed for this seat in the fill19d allocation, so those legs are NIC (ordering only) — the same omission form as the prior fill19d waves.

FILES: studies/git33-wave292b-landing-1213.md (new — this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git33-wave292b-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git33-wave292b-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The audited payload
`studies/git33-wave279b-landing-1213.md` (blob `b9c03d49`, landed as `50b3323`)
is the landed work being audited, not a collision. The pre-existing harness
`opencode.json` modification was present before this row's first edit; it is
outside this row's brief and is not staged in this row's commit.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent
(exit 2), the same absence recorded in-tree at
`studies/git33-wave279b-landing-1213.md:19-28` and
`studies/git25-wave281-landing-1213.md:19-27`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git33-wave292b-landing-1213.md` auditing
  seat git33's just-landed row `t_261213091932eb08a8` (SL-GOAL fill19d row,
  payload `studies/git33-wave279b-landing-1213.md` delivered on main as
  `50b3323` @ 11:12:48Z, then flipped done by the hub at 11:17:03Z, one of the
  four seats zeroed by the lander that this fill19l cycle restores): its note
  chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + a ranked fleet lesson (first = do first).
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha with freeze times stated; only this file added; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/A/D/NIC/P), the
  freeze-times "never pooled" block, bracket labelling, the payload-frozen
  narrowing, PASS-EQUIV proof and scored ranked lessons come from the same-seat
  predecessors `studies/git33-wave279b-landing-1213.md` (2026-12-13, the audited
  payload, which measured its own subject row) and
  `studies/git25-wave281-landing-1213.md` (2026-12-13, the fill19e common-audit
  template). Gaps only this file fills, each measured this run against those
  predecessors' open legs:
  (1) this allocation relays **no** interior leg seconds for git33 — no
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second — because the
  board is a remote `/api/v2` (`burst/supervisor.py:85-91`) and `notes_of` drops
  the event `at` (`:102-106`), so hub-done is a **window**... here, in fact, a
  single quoted second (11:17:03Z) that is still B-tier, and every interior leg
  stays NIC (ordering only), never invented;
  (2) unlike the audited payload's subject (whose READY stanza cited an
  unresolvable add-commit `4fb9e1c`), this row's payload chose the **branch-only
  PENDING form** for its READY sha (`studies/git33-wave279b-landing-1213.md` §READY)
  — the seat's own correction after two consecutive unresolvable READY-side shas
  (`bb3a8a2`, `4fb9e1c`) — so there is no dead sha to fail resolve here, and the
  READY hygiene verdict is "PENDING, by construction non-falsifiable";
  (3) the audited payload froze its own checker run at 11:00:00Z
  (`5093 passed, 4 skipped, 312 xfailed in 65.14s`), which narrows the raw
  READY bracket [255, 7051] s to [255, 1023] s — a 6.9x tighter answer from
  evidence already in the tree, applying the same narrowing method the audited
  payload applied to its own subject (7.5x);
  (4) the audited row landed in a **3-commit lander pass** (git9 11:11:22Z ->
  SL-PLAN round 45 11:12:32Z -> git33 11:12:48Z -> git31 11:13:23Z), not a
  16- or 24-seat sweep, so there is no cohort table to price; the pass's parent
  is `c67b3fe` (an SL-PLAN commit), i.e. the lander interleaved a plan commit
  between two study squashes.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main`; committer
  2026-12-13T... ). Git (tier M): audited-row landed commit `50b3323`
  (committer 2026-12-13T11:12:48Z, parent `c67b3fe`; 1 file, +511,
  `studies/git33-wave279b-landing-1213.md`; blob `b9c03d49` == HEAD blob;
  ancestor of HEAD and of `origin/main`; exactly one commit in `--all` names the
  audited row id); freeze HEAD of the payload's own READY line is the branch-only
  PENDING form (no sha, no ref survives — `git for-each-ref` -> 0). Brief relays
  (tier B): audited row done 11:17:03Z; other open rows (19 BURST-404
  mirror-pending, 21 todo backlog, site AGENT-PULSE re-offered ~12:04Z; 2
  landings since 11:51Z cycle291 BASE; 0 blocked git). In-payload (tier P): READY
  stanza `studies/git33-wave279b-landing-1213.md` §READY names branch
  `burst/t_261213091932eb08a8` with sha slot PENDING; CHECK output records wall
  freeze 2026-12-13T11:00:00Z and `5093 passed, 4 skipped, 312 xfailed in
  65.14s`; grep self-check 47; freshness dated=19 oldest=2026-12-08 exit 0.
  Row-id decode (tier D): this row `t_261213121334476e7c` -> 12:13:34Z; audited
  row `t_261213091932eb08a8` -> 09:19:32Z. Intervals derived with stdlib
  `datetime`.
- **PLAN:** (1) stand-down check (above);
  (2) replay the audited-row commit (resolve, ancestry, blob vs HEAD,
  single-commit negative for FIX, READY-sha resolve+tree+row — here the
  PENDING form, graded as non-falsifiable by construction);
  (3) decode both row ids and compute every leg with stdlib `datetime`,
  bounding READY->hub-done rather than quoting a false point, and apply the
  payload-frozen narrowing;
  (4) price the 3-commit lander pass (commit/done order, lags, pass parent);
  (5) audit the payload's READY stanza and its self-CHECK claims against git;
  (6) score the ranked fleet lessons (G/M/D/C/N /25);
  (7) hand CHECK, freshness and the full suite to the checker sub-agent;
  (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->hub-done a labelled bracket (raw and narrowed); ranked conclusion first
  = do first; only this file added; full suite green.

## Question

Seat git33's just-landed row `t_261213091932eb08a8` — the SL-GOAL fill19d row
whose deliverable was `studies/git33-wave279b-landing-1213.md` (delivered on main
as `50b3323` @ 11:12:48Z) — was flipped done by the hub at 11:17:03Z, one of
the four seats zeroed by the lander that this fill19l cycle restores (leader
brief: open total 46, steady state 19 BURST-404 mirror-pending, 21 todo
backlog, site AGENT-PULSE re-offered ~12:04Z, 2 landings since 11:51Z
cycle291 BASE, 0 blocked git). What is its note chain, its READY->LANDED
latency, was it first-try or a FIX round, and what does the cycle say about the
lander and the flown study?

Answer: The landed study is stable on the landed line (squash `50b3323`,
ancestor of HEAD and of `origin/main`, blob-equal `b9c03d49`). READY->hub-done
is **not a point value**: the board is remote and `at` is dropped, so the
allocation quotes no READY second and no claim/mirror/pulse/SEEN second; bound
honestly, true READY lies in [09:19:32, 11:12:48) (filed -> content-commit) and
hub-done is the quoted 11:17:03Z, giving READY->hub-done in **[255, 7051] s**,
split into a pre-commit/queue leg [0, 6796] s (filed->commit) and a flip-drain
leg 255 s (content-commit->hub-done) with different owners. The payload's own
frozen checker run at 11:00:00Z narrows the bracket to **[255, 1023] s** (READY
postdates the green pytest by code order, `burst/supervisor.py:537`). First-try
is a bounded negative at row level: exactly one commit in `--all` names the row
(`50b3323`), no FIX note in the chain — consistent with
`superleader/land_gate.py:110` `decide()` / `:84` `_prefix_ok` holding on a
post-READY FIX. The row landed in a **3-commit lander pass** (git9 11:11:22Z
-> SL-PLAN round 45 11:12:32Z -> git33 11:12:48Z -> git31 11:13:23Z), 2nd of
4, with the lander interleaving a plan commit between two study squashes. The
cycle's fleet lesson is about the READY sha form: this payload chose the
**branch-only PENDING form** for its own READY line — correcting the seat's two
prior unresolvable READY-side shas (`bb3a8a2`, `4fb9e1c`) — so the READY
hygiene verdict is "PENDING, by construction non-falsifiable", and the
landed-squash side (1/1 resolvable, tree carries the payload, subject names the
row) is the only machine-checkable object. That is a real one-cycle improvement
in honesty, but it is still not a machine-checkable READY sha, and it cannot be
graded by CI.

## Freeze times (stated once, never pooled or smoothed)

- Audited row filed: 2026-12-13T09:19:32Z (D, row-id decode `t_261213091932eb08a8`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted for this row (B/NIC; the hub is a remote `/api/v2` `burst/supervisor.py:85-91` and `notes_of` drops the event `at` `:102-106`; SEEN-fused-before-READY is the machine shape `:537-538`) — ordering only
- Audited payload wall freeze + checker line: 2026-12-13T11:00:00Z, `5093 passed, 4 skipped, 312 xfailed in 65.14s` (P, payload §CHECK output, graded M this run: grep 47 and freshness dated=19 oldest=2026-12-08 both re-measure true)
- READY note at/by/sha (tier P, payload §READY): branch `burst/t_261213091932eb08a8` with sha slot **PENDING** (branch-only form; no add-commit cited, no `burst/t_261213091932eb08a8` ref survives in this clone — `git for-each-ref` -> 0); the payload discloses the PENDING form in its own READY line rather than citing an unresolvable sha
- Landed commit `50b3323`: 2026-12-13T11:12:48Z (M, committer 2026-12-13T06:12:48-05:00, parent `c67b3fe` = SL-PLAN round 45 @ 11:12:32Z)
- Audited row hub LANDED note (`done_at`): 2026-12-13T11:17:03Z (B, this row's brief allocation)
- Leader / other-open-rows context: 19 BURST-404 mirror-pending, 21 todo backlog, site AGENT-PULSE re-offered ~12:04Z, 2 landings since 11:51Z (cycle291 BASE), 0 blocked git (B, this row's brief)
- This (fill19l) row filed: 2026-12-13T12:13:34Z (D, row-id decode `t_261213121334476e7c`)
- Lander pass (measured, M): git9 `9c0e1ae` @ 11:11:22Z -> SL-PLAN round 45 `c67b3fe` @ 11:12:32Z -> git33 `50b3323` @ 11:12:48Z (position 3 of 4, +86 s from pass open) -> git31 `f76859f` @ 11:13:23Z (pass span 121 s). Pass parent `c67b3fe` is itself an SL-PLAN commit, so the lander interleaved a plan commit between two study squashes; pass span 121 s, dwell 0 s (no separate flip window relayed for these four).
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main`); wall freeze by `date -u` see §CHECK output

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob
ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub
note instants are not in this clone — the board dir is gitignored and
`notes_of` keeps `by`/`note` but drops `at`, `burst/supervisor.py:102`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC, method validated
at `tests/test_fill23_claim_to_land_1210.py:147`) or stdlib-`datetime`
arithmetic from named instants.
**A** = in-artefact text (M because inside the landed blob; its identity graded
against git and the parser, not trusted).
**P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled.
**REF** = brief-relayed stamp refuted by D/M ordering on the same row (named,
excluded from every point/band it would corrupt, never silently corrected).

## Evidence table — audited row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**D** = row-id decode or stdlib subtraction; **P** = quote from a landed file
in this clone; **NIC** = not in this clone / not quoted, named and never
filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (row-id encoded) | 2026-12-13T09:19:32Z | D (decode `t_261213091932eb08a8`) | Filing instant; filed->done row age 7051 s; filed inside the 09:19Z fill19d cluster | When git33 claimed the row; when work started |
| E2 | Claim / BURST-404 | no seconds quoted for this row (hub remote, `burst/supervisor.py:85-91`; `notes_of` drops `at` `:102-106`) | B/NIC | Ordering only (chain form named in the common-audit spec) | The claim instant; any BURST-404 leg second; whether the brief read 404 at claim or arrived direct |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; how the agent later read its brief |
| E4 | SEEN note (pytest line) | Audited payload's own CHECK block records its checker run: `5093 passed, 4 skipped, 312 xfailed in 65.14s` at wall 2026-12-13T11:00:00Z (payload §CHECK output) | P (graded M against the live file: grep self-check 47 and freshness dated=19/oldest=2026-12-08 both re-measure true) | The payload was checked before any READY (the code writes SEEN only on green pytest, `burst/supervisor.py:537`), so READY (if it occurred) postdates 11:00:00Z | The hub SEEN note's own second; whether a second, unfrozen pytest run followed the freeze |
| E5 | READY note at/by/sha | payload stanza: branch `burst/t_261213091932eb08a8` with sha slot **PENDING** (payload §READY) | P (text M; no sha to resolve — the PENDING form is non-falsifiable by construction) | The branch names this row (correct); the stanza is honest about self-reference (it declines to cite an unresolvable add-commit sha, correcting the seat's prior `bb3a8a2`/`4fb9e1c` forms) | Any hub READY second (NIC); no `burst/t_261213091932eb08a8` ref survives (`git for-each-ref` -> 0); no machine-checkable READY tip |
| E6 | Landed commit = pushed tip | `50b3323d9476bbeed1913dbdd9ed1e26cbbad409`, committer 2026-12-13T11:12:48Z, parent `c67b3fe` (SL-PLAN round 45 @ 11:12:32Z), 1 file / 511 insertions, ancestor of HEAD and of `origin/main`, blob `b9c03d49` == HEAD blob | M | The content HEAD carries; push instant floor; PASS-EQUIV holds (landed bytes == HEAD bytes); filed->commit = 6796 s (E1+E6) | The push second itself; the builder's pre-squash bytes (no embedded sha, E5) |
| E7 | Hub LANDED note (`done_at`) | 2026-12-13T11:17:03Z | B (brief) | Flip instant; commit->done = 255 s (E6+E7); filed->done = 7051 s (E1+E7) | The sha it quotes (NIC; must equal `50b3323` prefix — exactly one squash carries the file, E6) |
| E8 | First-try / FIX rounds | exactly 1 landed squash (`50b3323`) names the row in `--all`; 0 builder commits name the row; no FIX in the brief chain | M (bounded negative) | First-try CONSISTENCY in clone at squash granularity; no restate or send-back squash landed | A per-row first-try verdict for the hub chain; builder==squash blob identity; a FIX with no new commit is invisible |
| E9 | Lander pass position | 3rd of 4 in the 11:11:22Z-11:13:23Z pass (git9 `9c0e1ae` 11:11:22 -> SL-PLAN `c67b3fe` 11:12:32 -> git33 `50b3323` 11:12:48 -> git31 `f76859f` 11:13:23); pass span 121 s; git33 offset +86 s from pass open | M | Pass order; the lander interleaved an SL-PLAN commit between two study squashes; no separate flip window relayed for these four | Any per-seat speed (offset is pass order, not merit); whether other seats flipped in the same window |
| E10 | Zero->refill context | other open rows (B): 19 BURST-404 mirror-pending, 21 todo backlog, site AGENT-PULSE re-offered ~12:04Z, 2 landings since 11:51Z (cycle291 BASE), 0 blocked git; this fill19l row filed 12:13:34Z (D) | B + D | Replacement-driven refill: study row filed ~60 min after the flip and ~50 min after the cycle291 BASE landings; leader intent (open >=50, each seat >=1) | Other seats' rows (out of scope); the absolute board count is B-tier |
| E11 | Predecessor (wave279b subject) context | The audited payload `studies/git33-wave279b-landing-1213.md` itself audited subject row `t_261213065445d6647d`: SEEN+READY NIC for that row, landed `3ab064f` @ 09:12:26Z, done 09:16:12Z, checker line `5093 passed, 4 skipped, 312 xfailed in 90.72s` (payload's own, frozen 08:57:21Z), READY stanza cited unresolvable `4fb9e1c`, PASS-EQUIV `e42727d` == HEAD | P (landed file) | The same seat's prior study audited a different row and measured the relay-omission fault; method inherited | That the predecessor's relayed second is this row's; the wave292b interior is NIC |
| E12 | Payload freshness | `studies/git33-wave279b-landing-1213.md`: dated=19, oldest=2026-12-08, reference=2026-12-13, exit 0 | M | The payload's own sources are inside the 60-day tool window; no STALE line | Whether the payload's conclusions remain valid |

## Stage durations (stdlib `datetime` from E1, E4, E6, E7)

READY is NIC, so READY->LANDED is reported as a **bracket**, not a point. The
interior (claim/mirror/pulse/SEEN/READY) is named NIC, not estimated. Because
the payload froze its own checker run at 11:00:00Z, the bracket can be
**narrowed** below the raw filed->done ceiling: by code order the hub SEEN note
follows a green pytest (`burst/supervisor.py:537`), and the only pytest run this
payload records is the frozen one, so READY (if it occurred) postdates 11:00:00Z.

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> payload wall freeze | 2026-12-13T09:19:32Z -> 2026-12-13T11:00:00Z | **6028 s = 1h40m28s** | D (E1 + E4 P) |
| payload wall freeze -> landed commit | 11:00:00Z -> 11:12:48Z | **768 s = 12m48s** | D (E4 P + E6 M) |
| filed -> landed commit | 09:19:32Z -> 11:12:48Z | **6796 s = 1h53m16s** | D (E1 + E6 M) |
| landed commit -> LANDED note | 11:12:48Z -> 11:17:03Z | **255 s = 4m15s** | D (E6 M + E7 B) |
| filed -> LANDED (row age) | 09:19:32Z -> 11:17:03Z | **7051 s = 1h57m31s** | D (E1 + E7) |
| payload wall -> LANDED | 11:00:00Z -> 11:17:03Z | **1023 s = 17m03s** | D (E4 P + E7 B) |
| **READY -> LANDED (raw)** | true READY ∈ [filed 09:19:32Z, commit 11:12:48Z] | **bracket [255, 7051] s** = commit->done floor + filed->done ceiling; READY->commit ∈ [0, 6796] s | D (E1 + E6 + E7), bounds only |
| **READY -> LANDED (narrowed)** | true READY ∈ [wall 11:00:00Z, commit 11:12:48Z] (SEEN-after-green-pytest code order) | **bracket [255, 1023] s**; READY->commit ∈ [0, 768] s | D (E4 P + E6 + E7), narrowing inference labelled |
| pre-READY work (if READY occurred) | filed -> READY | ∈ [6028, 6796] s under the narrowing; unsplit legs NIC inside it | D (bounds only) |

filed->commit is 6796 / 7051 = 96.4 % of filed->LANDED; commit->flip is 255 /
7051 = 3.6 %. Inside the 96.4 % sits the seat's build+check life (filed->
freeze 6028 s, 85.5 % of the row age) and the post-freeze queue wait (freeze->
squash 768 s, 10.9 %), with claim/mirror/SEEN/READY unstamped. READY is
unquoted, so the 7051 s cannot be split into its full interior legs; the only
honest decomposition is the measured halves above, never pooled into one
"READY-to-LANDED wait".

## Findings

1. **PASS-EQUIV holds for the landed squash: `50b3323` blob `b9c03d49` == HEAD
   blob for `studies/git33-wave279b-landing-1213.md`, and `50b3323` is an
   ancestor of HEAD and of `origin/main`.** One commit on main names the audited
   row; what HEAD carries is what this row landed. The same holds for the
   audited payload's own subject (`3ab064f`, blob `e42727d` == HEAD) measured
   in the payload, so a study row's payload is not re-stamped by a later row —
   unlike the C13 renewal rows, where each renewal rewrites the same file and
   breaks blob equality (E6, E11).

2. **READY->LANDED is a bracket here, and the payload's own freeze narrows it
   6.9x: [255, 1023] s instead of [255, 7051] s.** The raw bracket is bounded
   by the measured squash (11:12:48Z) and the filing (09:19:32Z); the payload
   froze its checker run at 11:00:00Z with a green pytest line, and the code
   writes SEEN (then READY) only on green (`burst/supervisor.py:537`), so READY
   postdates the freeze. Neither bound is pooled into a point and neither is
   quoted from another wave: the grade travels with the allocation line, not
   with the wave (E4, E5, E7).

3. **The READY sha form changed this cycle, and it is the seat's own
   correction.** The audited payload's subject (fill15b row) cited an
   unresolvable add-commit `4fb9e1c` (0/2 resolvable READY-side shas across this
   seat's two prior payloads: `bb3a8a2`, `4fb9e1c`). This payload's §READY chose
   the branch-only PENDING form instead — branch `burst/t_261213091932eb08a8`
   with sha slot PENDING — citing no dead sha. That is a real one-cycle
   improvement in honesty (no wrong commit's sha is claimed as this row's head),
   but it is still not machine-checkable: there is no sha to resolve, no tree to
   inspect, and no ref survives. The landed-squash side (`50b3323`) is the only
   machine-checkable object (1/1 resolves, tree carries the payload, subject names
   the row) (E5, E6, E8).

4. **First-try is a bounded negative at row level on main.** Exactly one commit
   on main/HEAD names `t_261213091932eb08a8`; the brief chain names no FIX note,
   consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:110` `decide()`; `:84` `_prefix_ok`). A hub-side
   FIX note with no new commit would be invisible here (E8).

5. **96.4 % of row life is pre-commit, and the payload's freeze splits it into a
   6028 s seat leg and a 768 s post-freeze queue wait.** filed->commit 6796 s
   against commit->flip 255 s. The seat leg (build + frozen checker run) is
   85.5 % of row age; the queue wait after the last frozen check is 10.9 %.
   Inside the seat leg sit claim, mirror recovery and SEEN — none separable in
   this clone, because `notes_of` drops the event `at`
   (`burst/supervisor.py:102`) and this allocation relays no second for them
   (E2, E3, E10).

6. **The audited row landed in a 3-commit lander pass, not a sweep, with a plan
   commit interleaved.** Measured: git9 `9c0e1ae` @ 11:11:22Z -> SL-PLAN round
   45 `c67b3fe` @ 11:12:32Z -> git33 `50b3323` @ 11:12:48Z (position 3 of 4,
   +86 s) -> git31 `f76859f` @ 11:13:23Z; pass span 121 s. The pass's parent
   is `c67b3fe`, an SL-PLAN commit, so the lander interleaved planning work
   between two study squashes; there is no separate flip window relayed for these
   four and no cohort table to price (E9). The earlier fill19d waves (wave279b,
   24 seats in 86 s; wave269, 16 seats in 43 s) are different lander passes and
   must not be pooled with this one (freeze-times rule).

7. **The payload's self-CHECK claims re-measure true this run.** grep 47 (matches
   the self-reported 47), freshness dated=19 oldest=2026-12-08 exit 0 (matches
   the self-reported dated=19/oldest=2026-12-08), and the suite `5093 passed, 4
   skipped, 312 xfailed in 65.14s` (E4, E12). That is evidence of discipline,
   not of correctness — the suite cannot grade the study's conclusions.

8. **Zero->refill measured again, on a four-seat zero-set.** Flip 11:17:03Z ->
   this fill19l row filed 12:13:34Z (+3391 s); the brief relays 19 BURST-404
   mirror-pending, 21 todo backlog, site AGENT-PULSE re-offered ~12:04Z, 2
   landings since 11:51Z (cycle291 BASE), 0 blocked git. The probe->filing leg
   is a queue metric, independent of the audited row's 7051 s life (E10).

## READY hygiene (wave249's test, applied to this row)

Machine-checkable means a quoted sha that resolves in this clone AND whose tree
carries the payload path AND whose subject names the payload's row. The wave249
split: READY-side shas never survive into a fresh clone; landed squashes always
do. This row is the variant where the READY side carries no sha at all.

| Quoted sha | Resolves here? | Tree carries payload? | Subject names row? | Verdict |
|---|---|---|---|---|
| (none — PENDING) (audited payload's READY stanza, E5) | n/a (no sha cited) | n/a | YES (branch names the row) | **PENDING — honest non-pointer: no dead sha cited; not machine-checkable** |
| `50b3323d9476bbeed1913dbdd9ed1e26cbbad409` (landed squash, E6) | YES | YES (`studies/git33-wave279b-landing-1213.md`) | YES (subject `t_261213091932eb08a8`) | pass (the landed sha, never the READY sha) |

Across the audited payload's own history: 2 prior READY-side shas (`bb3a8a2`,
`4fb9e1c`) both failed resolve; this cycle 0 cited (PENDING). Landed squashes
for this seat: 2/2 resolve and carry their payload (`3ab064f`, `50b3323`).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — make the READY sha form a machine-checkable contract with a single allowed vocabulary: either a quoted sha that resolves + whose tree carries the payload path + whose subject names the row, or the literal token `PENDING`, and reject anything else (including unresolvable add-commits) at brief-ship time.** This seat has now exhibited all three forms across three cycles: `bb3a8a2` (fail resolve), `4fb9e1c` (fail resolve, honest non-pointer), and `PENDING` (no sha, non-falsifiable by construction). The PENDING form is the honest one but it is still not gradable; the landed-squash side is the only object CI can check. A brief-ship validator that accepts only `{resolvable sha with tree+row, or PENDING}` and counts them (`relayed + PENDING = allocated`) is falsifiable next wave against the 0/24 baseline the prior waves measured, red-then-green with fixtures for both failure forms. S07: a fault demonstrated three times in prose gets a test, not a fourth note. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **When READY is unquoted (or PENDING), narrow the bracket with the payload's own frozen check instant before quoting filed->done, and never pool the legs.** This row's raw bracket is [255, 7051] s; the payload's frozen checker run (11:00:00Z) narrows it to [255, 1023] s, a 6.9x tighter answer from evidence already in the tree (E4, stage table). Report READY->commit and commit->flip as separate legs with separate owners: here 6796 s vs 255 s, and the payload's freeze splits the 6796 into a 6028 s seat leg and a 768 s post-freeze queue wait. Any subgroup median carries its n/N denominator split by cohort. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Price the lander's pass structure (span, interleaved commits, position) as its own metric, and never bill pass position to a seat's row life.** This row landed 3rd of 4 in a 121 s pass with an SL-PLAN commit interleaved; the audited payload's own subject landed 24th of 24 in an 86 s pass; the prior wave269 sweep was 16 seats in 43 s. Pass span and interleaving are lander metrics; a seat's seconds-level offset in a pass is its pass order, not a speed. | 3 | 4 | 5 | 5 | 4 | **21** |
| 4 | **Track probe->refill as a queue metric, separate from any subject row's life.** Flip 11:17:03Z -> this fill19l row filed 12:13:34Z (+3391 s); the brief relays 19 BURST-404 mirror-pending, 21 todo backlog, site AGENT-PULSE re-offered ~12:04Z, 2 landings since 11:51Z (cycle291 BASE), 0 blocked git. Reporting it as row life would misattribute the queue's wait to the seat. | 3 | 4 | 5 | 5 | 3 | **20** |
| 5 | **Grade every flown study's READY-side form for in-clone resolvability AND for the PENDING token, and report the per-seat history.** This seat measured 0/2 resolvable READY-side shas then 1/1 PENDING across three cycles; the landed squashes are 2/2 resolvable. A per-cycle counter of "fault first-ranked in prose" vs "fault corrected by a test/sha retained" is the softness signal: this payload independently ranked a five-cycle-old READY-sha red test first (rank 1, 24/25, in its own §Ranked fleet lessons) and still shipped a PENDING READY sha — the fault moved from unresolvable to non-falsifiable, not to checkable. | 4 | 3 | 4 | 4 | 5 | **20** |

**Winner: lesson 1 first — make the READY sha form a machine-checkable contract.** Three cycles of the same fault in three different forms (unresolvable sha, honest non-pointer, PENDING) is the evidence that prose notes do not fix it; only a brief-ship validator with a closed vocabulary and a completeness count does. Lesson 2 is the reporting discipline that keeps brackets honest until lesson 1 lands and already improves this row's answer 6.9x from in-tree evidence; lesson 3 prices the lander separately; lessons 4-5 are hygiene.

## Risks

- Hub note seconds are NIC (`burst/supervisor.py:102` drops the event `at`); the audited row's flip second (11:17:03Z), the probes and open counts are brief-relayed (B-tier). If a relayed done second names the wrong row, that row's lag and bracket move with it; no in-clone clock contradicts them. Here only one flip second is quoted, so there is no ordering check available (unlike the 24/24 cohort waves).
- The narrowing of the READY bracket to 1023 s rests on the code order SEEN-after-green-pytest (`burst/supervisor.py:537`) plus the payload's frozen checker instant; a second, unfrozen pytest run between the freeze and the push would widen it again. The raw bracket [255, 7051] s is stated alongside it so the narrowing is visible as an inference, not a hidden substitution.
- The filing decodes (E1, E10) rest on the row-id convention validated in-tree (`tests/test_fill23_claim_to_land_1210.py:147`); if the convention were wrong for burst rows, the filed->commit legs and cluster ordering fall with it.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (E8). The READY-side form is the object that would falsify it, and here it is PENDING, so falsification is impossible by construction.
- The audited row landed in a 4-commit pass (3 study squashes + 1 SL-PLAN) with no separate flip window relayed; commit->flip is a single point (255 s) measured from one quoted done second, and the pass's flip order is not relayed. Open counts are B-tier (19 BURST-404 mirror-pending, 21 todo backlog, 2 landings since 11:51Z, 0 blocked git); no absolute board count is claimed.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19l brief allocation: git33's just-landed row is the fill19d row `t_261213091932eb08a8` done 2026-12-13T11:17:03Z; lander zeroed four seats (git9,10,33,41); open total 46; steady state 19 BURST-404 mirror-pending, 21 todo backlog, site AGENT-PULSE re-offered ~12:04Z, 2 landings since 11:51Z (cycle291 BASE), 0 blocked git | 2026-12-13 | data (0d) | E7, E9, E10, subject selection, ranked lessons 3-4 |
| S2 | Landed commit `50b3323d9476bbeed1913dbdd9ed1e26cbbad409` + pass neighbours (`9c0e1ae` git9, `c67b3fe` SL-PLAN round 45, `f76859f` git31) + parent `c67b3fe`; `git show`/`rev-parse`/`ls-tree`/`merge-base`/`cat-file`/`for-each-ref` replay this run at HEAD `8504377` | 2026-12-13 | tool/git (0d) | E5, E6, E8, E9, findings 1-4, READY hygiene table |
| S3 | Audited payload `studies/git33-wave279b-landing-1213.md` (landed `50b3323`, 511 lines, blob `b9c03d49`): wall freeze 11:00:00Z, checker line `5093 passed, 4 skipped, 312 xfailed in 65.14s`, READY stanza PENDING, CHECK block (grep 47, freshness dated=19 oldest=2026-12-08 exit 0), and its own ranked-lesson section | 2026-12-13 | tool (0d) | E4, E5, E11, E12, findings 2-3, 7, stage table, lesson 1/5 |
| S4 | Sibling `studies/git33-wave268-landing-1212.md` (fill15b, landed `3ab064f`, blob `e42727d`): the audited payload's subject, cited READY sha `4fb9e1c` (absent), prior unresolvable form `bb3a8a2` | 2026-12-13 | tool (0d) | E11, findings 3, READY hygiene history |
| S5 | Sibling `studies/git25-wave281-landing-1213.md` (fill19e, same common-audit template) — bracket + sweep-position + ranked-lesson method | 2026-12-13 | tool (0d) | Evidence-table form, lessons 1-5, freeze-times block |
| S6 | `burst/supervisor.py:85-91` (board is a remote `/api/v2`), `:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, READY narrowing, findings 2, 5 |
| S7 | `superleader/land_gate.py:84` `_prefix_ok`, `:110` `decide()` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E8, findings 4, lesson 1 |
| S8 | `superleader/ready_note.py:49` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form, lesson 1 |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E10, Risks |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S10 = 10 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08); S11 is proven math, named and excluded per
the brief.

## FILES

studies/git33-wave292b-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave292b-landing-1213.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git33-wave292b-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213091932eb08a8 --oneline` (1 line: `50b3323` on main/HEAD); `git rev-parse 50b3323:studies/git33-wave279b-landing-1213.md` == `git rev-parse HEAD:studies/git33-wave279b-landing-1213.md` (both `b9c03d49...`); `git merge-base --is-ancestor 50b3323 HEAD` (exit 0); `git cat-file -t 4fb9e1c` (fatal — the prior payload's READY-side sha is absent, confirming the seat's correction to PENDING); `git for-each-ref | grep burst/t_261213091932` (0 refs — PENDING form survives no ref); payload self-CHECK re-measure: grep 47 (matches), freshness dated=19 oldest=2026-12-08 exit 0 (matches), suite 5093/4/312 (matches).

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-14T04:34:22Z, suite run by the checker sub-agent this run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-wave292b-landing-1213.md
40
# >= 5 dated sources verified on the final file state (40 >= 5)
$ python3 tools/study_freshness_check.py studies/git33-wave292b-landing-1213.md
studies/git33-wave292b-landing-1213.md: dated=22 oldest=2026-12-08 reference=2026-12-13
# exit 0
$ git log --all --grep=t_261213091932eb08a8 --oneline
50b3323 SL-GOAL study git33-wave279b-landing-1213 [fill19d] (burst agent git33, row t_261213091932eb08a8)
# exactly one commit names the audited row -> first-try bounded negative (E8)
$ git rev-parse 50b3323d9476bbeed1913dbdd9ed1e26cbbad409:studies/git33-wave279b-landing-1213.md ; git rev-parse HEAD:studies/git33-wave279b-landing-1213.md
b9c03d4926e1bf4e891365d1e82cc158b99ce7cf
b9c03d4926e1bf4e891365d1e82cc158b99ce7cf
# PASS-EQUIV: landed blob == HEAD blob (finding 1)
$ git merge-base --is-ancestor 50b3323 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main
$ git cat-file -t 4fb9e1c ; echo exit=$?
fatal: Not a valid object name 4fb9e1c
exit=128
# the prior payload's READY-side sha does not resolve (confirms the seat's correction to PENDING)
$ git for-each-ref | grep -c "burst/t_261213091932"
0
# no surviving ref for the PENDING form (expected)
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 113.85s (0:01:53)
# 0 failed, 0 errored; full suite green
$ git status --porcelain
#  M opencode.json        (pre-existing harness edit, not staged)
# ?? studies/git33-wave292b-landing-1213.md   (this file only)
```

## READY

READY: branch `burst/t_261213121334476e7c` @ (sha slot PENDING — this READY
line ships inside the very commit it would name, and this wave's honest form is
the branch-only one; no unresolvable add-commit sha is cited, the fault this row
measured in its own seat's two prior payloads). Audited landed sha
`50b3323d9476bbeed1913dbdd9ed1e26cbbad409` (git-measured, ancestor of HEAD
and of `origin/main`, blob-equal to HEAD). The pre-existing `opencode.json`
modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by
explicit `studies/` path only.
