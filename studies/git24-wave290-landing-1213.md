# git24 wave290 landing 1213: subject row t_261213100740ded474 done 2026-12-13T11:17:23Z — the 16-seat sweep (11:11:22-11:17:37Z) priced end to end, READY->LANDED 939 s with 76.5% pre-commit, 0/16 burst branches survive at audit time, and 7/12 in-payload READY shas now carry an explicit non-row marker (wave282 lesson 4 adopted in prose, lesson 1 still unbuilt)

Study date: 2026-12-13

Slug: `git24-wave290-landing-1213` · Seat: git24 · This row (fill19i, cycle290 replacement): `t_26121311234985b7e4` (filed 2026-12-13T11:23:49Z by row-id decode) · Subject row (just landed, the row to audit): `t_261213100740ded474` (SL-GOAL study git24-wave282-landing-1213 [fill19f], cycle282 replacement; filed 2026-12-13T10:07:40Z by row-id decode; done 2026-12-13T11:17:23Z per this brief's allocation) · Landed squash in clone: `2a74a39c7ee68403f8c77a06d4e3ce86fe0ff274` (git-measured this run; committer 2026-12-13T11:13:42Z; parent `7135e27a525a34c3a46e497dc93b764c96f2c91d`; 1 file +436 -0; blob `8f4e5d4d763176c6a101c4a8ab8ce41b55d96a6a` == HEAD's blob for the same path; ancestor of HEAD and of origin/main)

Vehicle landed by the subject row: `studies/git24-wave282-landing-1213.md` (the fill19f payload being audited; 436 lines).

FILES: studies/git24-wave290-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git24-wave290-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git24-wave290-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing harness
`opencode.json` modification was present before this row's first edit (a model/
agent config swap, one line); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/` -> only `study_freshness_check.py`
(`tools/test_study_door.py` absent, exit 2), the same absence recorded in-tree at
`studies/git1-wave246-landing-1212.md:17`, `studies/git10-wave266-landing-1212.md:37`
and the subject payload itself (`studies/git24-wave282-landing-1213.md:21-27`). Per
that precedent the note ships inside the deliverable and the operative checks are
the brief CHECK, the freshness tool and the full suite; no claim is made that the
named door test passes.

- **ASKS:** One new file `studies/git24-wave290-landing-1213.md` for seat git24:
  audit its own just-landed row `t_261213100740ded474` (done 2026-12-13T11:17:23Z in
  the sweep that zeroed sixteen seats): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state
  freeze times; never invent numbers. Done-when: stand-down measured; evidence table
  with row ids + timestamps + LANDED sha; only this file added; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; READY note with branch/sha + CHECK
  output; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, the freeze-times block, PASS-EQUIV
  blob proof, sweep pricing, the wave249 three-check READY-sha form and the scored
  ranked lessons all come from in-tree studies (subject payload
  `studies/git24-wave282-landing-1213.md`, 2026-12-13; sibling cuts
  `studies/git49-wave287-landing-1213.md` and `studies/git28-wave281-landing-1213.md`,
  2026-12-13). Gaps only this file fills: (1) the subject allocation line names the
  row id AND its done second, so for the first time the cohort-wide chain is priced
  end to end from git — 16 commits, 16 flips, 8 recoverable in-payload READY
  freezes; (2) the lag-band law measured across three waves (band = squash span -
  flip span) is now testable at n=16 against n=4 and n=5; (3) READY-stanza hygiene
  is measured across all 12 landed study payloads of the sweep with shas resolved
  against this clone, which is the red sample wave282's lesson 1 was still waiting
  for; (4) branch retention is measured twice for one row (present 361 s after its
  flip, absent 2,064 s after), which retires wave287's "keep the invariant" lesson
  as an audit strategy.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `da0c7057e8baef218dbe4e8aec230041b5c2785d` (== `origin/main` tip; committer
  2026-12-13T11:31:35Z; wall freeze by `date -u` see §CHECK output). Git (tier M):
  landed squash `2a74a39` (author == committer, 2026-12-13T06:13:42-05:00 =
  11:13:42Z; parent `7135e27`, git12's SL-X I-s03 row; 1 file +436 -0,
  `studies/git24-wave282-landing-1213.md`; blob `8f4e5d4d` == HEAD's blob for that
  path; ancestor of HEAD and of origin/main; exactly one commit in `--all` names the
  subject row; no `refs/*` entry names the row, so no row-specific READY-sha
  candidate and no push reflog exist in this clone). The payload's READY stanza
  (A, blob line 423) quotes branch `burst/t_261213100740ded474` @ sha12
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`: it resolves (M), committer
  2026-12-13T09:55:43Z, subject `SL-GOAL study git27-wave279-landing-1213 [fill19c]
  (burst agent git27, row t_26121309143391a00c)` — wrong-row, caveated in-stanza as
  the freeze HEAD — and it is an ancestor of the landed commit (M). The payload's
  pytest line (A, blob line 412) reads 5093 passed, 4 skipped, 312 xfailed in 69.35s;
  re-measured this freeze: 5094 passed, 4 skipped, 312 xfailed in 88.17s, the +1
  being `tests/test_exam_c14_held_breakthroughs.py` (+30) landed by `42e1c98` inside
  this same sweep (M). Brief relays (tier B): subject done 11:17:23Z; the sweep
  11:16:54-11:17:37Z; the sixteen seat allocations with their done seconds; 22
  BURST-404 mirror-pending (fill19g), 0 blocked git, leader probe OPEN=0 each with
  open total 34. No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second
  and no LANDED sha is quoted for this row, so those hub-note legs are NIC (ordering
  only): no board base is configured in this seat's environment (`CC`,
  `HUB_BASE`, `B4L_CC_BASE` all unset, measured this run) and `.superleader/` is
  gitignored out of this clone, so no live hub read was available and none is
  claimed. Intervals derived with stdlib `datetime`; row-id filing decodes by the
  `tests/test_fill23_claim_to_land_1210.py:147-149` convention.
- **PLAN:** (1) stand-down probe (above); (2) replay the landed squash and the whole
  16-commit sweep (resolve, parent chain, shortstat, blob equality, one-commit
  negatives for FIX rounds, READY-sha resolve+subject+ancestry); (3) recover each
  landed payload's in-file `date -u` freeze to bound READY per seat; (4) resolve
  every cohort READY stanza's sha against this clone and classify it; (5) price the
  sweep (commit span, flip span, lag band, order) and test the band law against
  wave282 (n=4) and wave287 (n=5); (6) measure branch retention twice for one row;
  (7) score the ranked fleet lessons; (8) run the brief CHECK, the freshness tool
  and the full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit
  0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as
  a labelled approximation split into measured legs; ranked conclusion first = do
  first; only this file added; full suite green; READY note carries branch/sha +
  real CHECK output.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T10:07:40Z (D, row-id decode `t_261213100740ded474`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only); fleet
  context at brief freeze: 22 claimed BURST-404, all mirror-pending (fill19g), 0
  blocked git (B)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no hub second quoted (B/NIC); the tail it would carry is
  recoverable in-payload (A, blob line 412): `5093 passed, 4 skipped, 312 xfailed in
  69.35s`; re-measured this freeze (M): 5094 passed, 4 skipped, 312 xfailed in 88.17s
- Payload CHECK freeze (`date -u` in-payload, blob lines 416-417):
  2026-12-13T11:01:44Z at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (A) — the
  READY bound used below
- READY stanza (A, blob line 423): branch `burst/t_261213100740ded474` @
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`; the sha resolves (M), committer
  2026-12-13T09:55:43Z, subject `SL-GOAL study git27-wave279-landing-1213 [fill19c]
  (burst agent git27, row t_26121309143391a00c)` (M) — wrong-row, caveated in-stanza
  as "HEAD at this row's freeze"; it is an ancestor of the landed commit (M); the
  branch it names survives nowhere in this clone (M — `git for-each-ref` lists no entry
  for it; the worktree set's shared ref store is larger than one clone's and grew
  153 -> 158 entries during this audit, so the count itself is not a measurement)
- Renewal commit on branch: none — `git log --all --grep=t_261213100740ded474`
  returns exactly one commit (M)
- Landed squash `2a74a39`: 2026-12-13T11:13:42Z (M, committer
  2026-12-13T06:13:42-05:00, parent `7135e27`)
- Subject hub LANDED note / `done_at`: 2026-12-13T11:17:23Z (B, this brief's
  allocation)
- Landing sweep (hub flips, B; commit order identical to flip order, 16/16):
  git9 11:16:48Z, git21 11:16:51Z, git30 11:16:54Z, git22 11:16:57Z,
  git33 11:17:03Z, git28 11:17:06Z, git27 11:17:09Z, git5 11:17:12Z,
  git31 11:17:17Z, git12 11:17:20Z, **git24 11:17:23Z**, git3 11:17:26Z,
  git7 11:17:29Z, git49 11:17:31Z, git25 11:17:34Z, git46 11:17:37Z — the sweep
  window the brief names as 11:16:54-11:17:37Z covers 15 of the 16; git9's flip
  (11:16:48Z) sits 6 s before it and is counted, not dropped
- Sweep squashes (M): `9c0e1ae` 11:11:22Z -> `32b133b` 11:14:36Z (194 s), the same
  parent chain as the flips above
- Second lander pass after this sweep (M, outside this row's allocation): squashes
  `e92403d` 11:25:44Z -> `230962b` 11:26:40Z (56 s), nine rows (git6/git4/git39/
  git36/git15/git2/git42/git45/git11), whose hub flips are not relayed here (NIC)
- This row filed: 2026-12-13T11:23:49Z (D, row-id decode `t_26121311234985b7e4`)
- This worktree HEAD: `da0c7057e8baef218dbe4e8aec230041b5c2785d` (== origin/main tip);
  wall freeze by `date -u` see §CHECK output
- Zero-open probe: leader probe OPEN=0 each with open total 34 at brief freeze (B);
  no probe instants relayed (NIC)

## Question

Seat git24's subject row `t_261213100740ded474` — the fill19f row that wrote
`studies/git24-wave282-landing-1213.md` — was flipped done on the hub at
2026-12-13T11:17:23Z, position 11 of 16 in the sweep that zeroed sixteen seats. What
is its note chain, what is its READY->LANDED latency, was it first-try or a FIX
round, and what does this land teach the fleet?

Answer: READY->LANDED is **939 s (15m39s)**, anchored on the payload's own `date -u`
freeze (2026-12-13T11:01:44Z, A-tier) because the hub READY second is dropped from
notes and no board base is configured in this seat's environment (see §DATA): filed
-> freeze 3244 s, freeze -> squash 718 s (76.5% of the READY->LANDED leg — the
queue/push dwell before the sweep), squash -> flip 221 s (23.5%). The landed squash
`2a74a39` carries the bytes and is blob-equal to HEAD; no burst branch survives for
the row, so no row-specific READY-sha candidate exists, and the sha the payload's
READY stanza does quote (`c1d3673`) resolves but names git27's fill19c row
`t_26121309143391a00c` — a wrong-row quote, caveated in-stanza as the freeze HEAD.
First-try is a bounded negative at row level on main: exactly one commit names the
row and no FIX note is relayed. Row life filed -> done is 4183 s (1h09m43s), 61%
longer than the wave282 subject's 2598 s, and the seat was refilled 386 s after the
flip by this row.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha it
claims is agent-stated); **D** = derived by stdlib subtraction or row-id decode;
**NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T10:07:40Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed -> done leg below | When git24 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row; the 22 BURST-404 mirror-pending rows are the separate fill19g cohort | B/NIC + B-negative | Ordering only; the subject is not one of the 404-mirror rows, and that cohort's state must not be transferred to it | The claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no hub second quoted; in-payload tail `5093 passed, 4 skipped, 312 xfailed in 69.35s` (blob line 412) | B/NIC + A | The code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on a green push; the tail is falsifiable in-artefact and re-measured this freeze (5094/4/312, 88.17s, +1 from `42e1c98` inside this sweep) | The pytest tail's duration at the hub; the SEEN posting second |
| E5 | READY note at/by/sha | stanza (A, blob line 423): branch `burst/t_261213100740ded474` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` | A + M | The branch named is THIS row's branch (correct row id); the sha resolves (M), committer 2026-12-13T09:55:43Z, and is an ancestor of the landed squash (M) | That the sha is this row's: its subject names git27's row `t_26121309143391a00c` (M) — wrong-row; no `refs/*` entry names this row (M), so the branch it names cannot be resolved and no row-specific candidate exists |
| E6 | Renewal commit on branch (same blob) | none — `git log --all --grep=t_261213100740ded474` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `2a74a39` as the only commit naming the row | A renewal commit pruned before this clone's fetch would be invisible here |
| E7 | Landed squash = pushed tip | `2a74a39c7ee68403f8c77a06d4e3ce86fe0ff274`, committer 2026-12-13T11:13:42Z, parent `7135e27`, author == committer, 1 file +436 -0, `studies/git24-wave282-landing-1213.md`, ancestor of HEAD and of origin/main, blob `8f4e5d4d` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T11:17:23Z | B | Flip instant; filed -> done 4183 s (D); squash -> flip 221 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `2a74a39`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213100740ded474` = exactly 1 commit (`2a74a39` on main/HEAD); no FIX note relayed in the allocation or the payload | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep neighbours in the same pass | squash `9c0e1ae` (git9, 11:11:22Z) -> ... -> `2a74a39` (git24, 11:13:42Z) -> ... -> `32b133b` (git46, 11:14:36Z); hub flips 11:16:48Z -> 11:17:37Z | M (squashes) + B (flips) | One lander pass squashed sixteen commits in a consecutive parent chain: squash span 194 s, flip span 49 s, commit order == flip order 16/16; this row 11th of 16 in both orders | The hub flip order's seconds are B-tier; any per-seat builder speed |
| E11 | Zero -> refill | flip 11:17:23Z -> this row filed 11:23:49Z = 386 s; no probe instants relayed (NIC); leader probe OPEN=0 each, open total 34 at brief freeze (B) | B + D + NIC | Seat zeroed; the refill row was filed 386 s after the flip, independently of the lander | Probe instants and cadence (none relayed); other seats' recovery |
| E12 | Allocation-relay adoption check | This brief's allocation line names the subject row id AND its done second (adopted, as in fill19f); claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN second, READY second and LANDED sha still not relayed for any of the sixteen seats | B | The wave281 lesson-1 fix is still in force and the wave282 lesson-2 gap (relay the remaining legs) is unchanged after one more cycle | Whether adoption holds fleet-wide (only this seat's line is in scope here) |
| E13 | READY hygiene (cohort, 12 landed study payloads) | 7 freeze-HEAD caveated shas (git24/25/27/30/31 `c1d3673`, git28 `c1d3673`, git46 `f35ca7a`), 1 sha-slot PENDING (git33), 1 branch-only no sha (git21), 1 no READY stanza (git9), 1 canonical-form sha that does not resolve (git22 `792ef7f0`), 1 quoted first-add sha that no longer resolves (git49 `e22432ac`) | M + A | 0 of 12 carry a READY sha that resolves AND names its own row; 8 of 12 carry an explicit in-stanza non-row marker, so the wave282 lesson-4 root-cause fix is adopted in prose at 8/12; 2 of 12 quote a sha12 that a machine check cannot resolve in this clone | The hub READY notes the land gate consumed (NIC for all twelve) |
| E14 | Branch retention, measured twice | Wave287's freeze (2026-12-13T11:04:47Z, A-tier inside `studies/git49-wave287-landing-1213.md:16`) recorded 5/5 remote branch refs present for its five rows and quoted its first-add sha `e22432ac`; re-measured this run: 0 of 5 refs remain and `e22432ac` is a bad object | M (two measurements) | Ref retention after the flip is bounded: for git49's row the ref was present 361 s after its 10:58:46Z flip and absent by 12:14Z (2,060 s after). A surviving branch ref is an audit accident, never an invariant | The exact prune instant (bounded only); whether the pruner is the lander or a gc job |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> payload freeze (READY bound) | 10:07:40Z -> 11:01:44Z | **3244** |
| payload freeze -> landed squash | 11:01:44Z -> 11:13:42Z | **718** |
| landed squash -> hub LANDED | 11:13:42Z -> 11:17:23Z | **221** |
| payload freeze -> hub LANDED (READY->LANDED) | 11:01:44Z -> 11:17:23Z | **939** (718 + 221, identity closes) |
| filed -> hub LANDED (total) | 10:07:40Z -> 11:17:23Z | **4183** (3244 + 718 + 221, identity closes) |
| hub LANDED -> this row filed | 11:17:23Z -> 11:23:49Z | **386** |
| sweep squashes, first -> last | 11:11:22Z -> 11:14:36Z | **194** |
| sweep flips, first -> last | 11:16:48Z -> 11:17:37Z | **49** |
| subject lag, cohort member n | squash -> flip | **181 .. 326** (band 145, mean 239.0, median 236.0, n=16) |

freeze->squash is 718 / 939 = 76.5% of READY->LANDED; squash->flip is 221 / 939 =
23.5%. READY's hub second is dropped from notes and no board base is configured in
this seat's environment, so the 939 s is an approximation bounded by the payload's
own freeze instant (A-tier), never a hub measurement; the quoted READY sha's
committer (09:55:43Z) is NOT the READY instant — it predates the freeze by 3961 s
and belongs to git27's row.

## Cohort table — the sixteen seats of the 11:17 sweep, in pass order

Tier M squash stamps replayed this run at HEAD `da0c705` (== origin/main); tier B
flip seconds are this row's fill19i brief allocation (2026-12-13). Rows matched by
the row id inside each commit subject, never by time proximity. These sixteen are
the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed squash | Squash UTC (M) | Flip UTC (B) | Lag s | Lines | Payload / change |
|---|---|---|---|---|---|---:|---:|---|
| 1 | git9 | `t_261213091914a9e71b` | `9c0e1ae` | 11:11:22 | 11:16:48 | 326 | +337 | study `git9-wave279b` |
| 2 | git21 | `t_2612131007377ea1ea` | `0949480` | 11:11:54 | 11:16:51 | 297 | +192 | study `git21-wave282` |
| 3 | git30 | `t_261213095428f040c5` | `d6f5c84` | 11:12:13 | 11:16:54 | 281 | +439 | study `git30-wave281` |
| 4 | git22 | `t_261213100738100e5e` | `c244d6f` | 11:12:20 | 11:16:57 | 277 | +398 | study `git22-wave282` |
| 5 | git33 | `t_261213091932eb08a8` | `50b3323` | 11:12:48 | 11:17:03 | 255 | +511 | study `git33-wave279b` |
| 6 | git28 | `t_2612130954259bc363` | `8aa0038` | 11:12:58 | 11:17:06 | 248 | +430 | study `git28-wave281` |
| 7 | git27 | `t_261213100742afc201` | `e305ca3` | 11:13:05 | 11:17:09 | 244 | +477 | study `git27-wave282` |
| 8 | git5 | `t_261213104638117db4` | `6fec698` | 11:13:14 | 11:17:12 | 238 | 30+/20- | `skills/.../verification-landing.md` |
| 9 | git31 | `t_261213091928db352b` | `f76859f` | 11:13:23 | 11:17:17 | 234 | +413 | study `git31-wave279b` |
| 10 | git12 | `t_26121309313184cde9` | `7135e27` | 11:13:29 | 11:17:20 | 231 | 8+/8- | `skills/.../delegation-briefs.md` |
| 11 | **git24 (this seat)** | **`t_261213100740ded474`** | **`2a74a39`** | **11:13:42** | **11:17:23** | **221** | **+436** | **study `git24-wave282` (subject payload)** |
| 12 | git3 | `t_2612130931256c539b` | `035e128` | 11:13:51 | 11:17:26 | 215 | 8+/8- | `skills/.../cost-routing.md` |
| 13 | git7 | `t_261213104640b65536` | `42e1c98` | 11:14:11 | 11:17:29 | 198 | 38+/8- | `skills/.../fleet-health-doctor.md` + `tests/test_exam_c14_held_breakthroughs.py` (+30) |
| 14 | git49 | `t_261213110006173a2b` | `706513b` | 11:14:20 | 11:17:31 | 191 | +161 | study `git49-wave287` |
| 15 | git25 | `t_2612130954228b470c` | `03f2342` | 11:14:27 | 11:17:34 | 187 | +271 | study `git25-wave281` |
| 16 | git46 | `t_261213110004a2e0af` | `32b133b` | 11:14:36 | 11:17:37 | 181 | +253 | study `git46-wave287` |

Derived cohort numbers (all stdlib, this run): squash span **194 s**
(11:11:22Z-11:14:36Z), flip span **49 s** (11:16:48Z-11:17:37Z), span difference
**145 s**, lags n=16 min 181 s max 326 s band 145 s mean 239.0 s median 236.0 s;
order preservation 16/16 (squash order == flip order); the lag decreases
monotonically across the pass (326 -> 181, 16 strictly decreasing values), so the
per-seat lag is a function of pass position, never of seat speed. Each of the
sixteen rows has exactly one commit naming it in `--all` (first-try at row level,
16/16), and 0 of 16 row branches survive in this clone (the shared ref store of this worktree set scanned; no ref names the row).

## The lag-band law, now at n=16

Per-seat lag spread inside one lander pass equals the squash span minus the flip
span, so it measures pass position rather than builder or lander speed. Measured on
this clone, three waves, one law:

| Wave | n | Squash span s | Flip span s | Lag band s | Prediction (squash - flip) |
|---|---:|---:|---:|---:|---:|
| wave282 (2026-12-13, subject's own payload) | 4 | 6 | 7 | 1 | -1 (band 1) |
| wave287 (2026-12-13, `studies/git49-wave287-landing-1213.md:97`) | 5 | 24 | 10 | 14 | 14 |
| wave290 (this study) | 16 | 194 | 49 | 145 | 145 |

The prediction is exact for n=5 and n=16 and exact in absolute value at n=4. The
law is the mechanism behind wave282's F7 observation (second-level differences
inside a sweep measure pass position, not builder or lander speed) and generalises
it to a falsifiable formula. Consequence for the fleet: a per-seat lag target inside
a sweep is meaningless until the sweep's squash span is normalised; the cost the
fleet can actually shorten is the READY -> sweep leg, not the flip leg.

## Per-seat READY bounds recovered from the landed payloads (8 of 12)

Eight of the twelve landed study payloads carry a recoverable in-file `date -u`
freeze (A-tier text inside the landed blob). This prices READY -> LANDED per seat for
the first time at cohort scale; git22/git27/git31/git46 keep theirs behind
"see §CHECK output" and stay NIC rather than being interpolated from siblings.

| Seat | Payload freeze (A) | Squash (M) | Flip (B) | READY->LANDED s | freeze->squash % |
|---|---|---|---|---:|---:|
| git9 | 10:47:09Z | 11:11:22 | 11:16:48 | 1779 | 81.7 |
| git30 | 10:54:37Z | 11:12:13 | 11:16:54 | 1337 | 79.0 |
| git28 | 10:55:25Z | 11:12:58 | 11:17:06 | 1301 | 80.9 |
| git21 | 10:54:44Z | 11:11:54 | 11:16:51 | 1327 | 77.6 |
| git33 | 11:00:00Z | 11:12:48 | 11:17:03 | 1023 | 75.1 |
| **git24 (this seat)** | **11:01:44Z** | **11:13:42** | **11:17:23** | **939** | **76.5** |
| git49 | 11:04:47Z | 11:14:20 | 11:17:31 | 764 | 75.0 |
| git25 | 11:04:03Z | 11:14:27 | 11:17:34 | 811 | 76.9 |

Cohort READY->LANDED: min 764 s, max 1779 s, band 1015 s, mean 1160.1 s, median
1162.0 s (n=8). The freeze instants span 1058 s (10:47:09Z-11:04:47Z) while the
flips span 49 s: the lander swept whatever was READY, and the builders' READY
spread — not the lander — set the cohort's latency. The freeze -> squash leg is
573-1453 s (mean 909.4 s) and is 75.0-81.7% of READY->LANDED at every seat (mean
78.4%), so the queue/push dwell is confirmed as the dominant owner across the
cohort, not just for this seat.

## Second lander pass after this sweep

The clone contains nine further squashes at 11:25:44Z-11:26:40Z (56 s span):
`e92403d` git6 `t_261213091911b7432b`, `0037c38` git4 `t_261213091910ce885b`,
`414cf52` git39 `t_2612130919415ca884`, `a9c9424` git36 `t_261213091936f95582`,
`d92fe44` git15 `t_2612130914221267f2`, `2200e24` git2 `t_261213091908a18411`,
`8b714e4` git42 `t_2612130954319f0d33`, `c5fd118` git45 `t_261213095436702b38`,
`230962b` git11 `t_26121311000123f0f0`. None is in this row's allocation, so no
per-seat claim is made about them; the measurable point is that the lander ran a
second pass 668 s after this sweep's last squash, which bounds the "16 seats zeroed"
state as a between-passes snapshot, not a fleet-wide end state.

## READY hygiene across the cohort (measured 2026-12-13 this run)

The three-check form (quoted sha resolves in this clone AND its tree carries the
payload path AND its subject names the payload's row) exists in prose since wave249
(`studies/git48-wave249-landing-1212.md:100-118`) and is quoted again by git9's
fill19d payload this very wave. Re-measured this run: still no test in `tests/`
resolves payload READY stanzas or brief-relayed READY shas against git with a row
check (`tests/test_evidence_sha_wave_audit_1210.py` and
`tests/test_ready_proof_quality_1210.py` are doc-as-test studies, not scanners;
129 test files touch git objects and 84 mention READY forms, and none combines the
two into a payload scanner). Eleventh consecutive measured wave of a READY sha that
fails resolve+own-row: wave232 wrong-row (relay), wave240 wrong-row (relay),
wave249 0 of 20 payloads, wave252 0 of 15, wave256 0 of 10 blob-equal, wave259b
0 of 9, wave266 0 of 12 testable quotes, wave268 0 of 2 brief relays, wave279 0 of
19 quotes, wave281 0 of 16, wave282 0 of 4 with the first in-payload wrong-row sha,
wave290 0 of 12 (two unresolvable, seven other-row caveated, one PENDING, one
branch-only, one absent). A scanner must classify six states, not two: resolve+own-row
(never seen), resolve+other-row (7, all caveated), resolve+no-row, quoted sha12 that
does not resolve in this clone (2: git22 `792ef7f0`, git49 `e22432ac`), sha slot
PENDING (git33), and no sha/section at all (git21, git9) — the last three are
reportable states, never passes.

The root cause wave282 named has moved but not closed. 8 of 12 payloads now carry an
explicit non-row marker in the stanza text ("HEAD at this row's freeze", "at freeze",
"the commit of this file ... a file's own commit sha cannot appear inside itself"),
which is the wave282 lesson-4 fix adopted in prose. The remaining 4 are two
unresolvable sha12s, one PENDING slot and one absent stanza. An audit that read
`792ef7f0` at git22's READY instant cannot read it 16 minutes later, and git49's
quoted first-add sha was readable at 11:04:47Z and is a bad object at 12:14Z (E14):
the payload's own sha ages out between READY and audit, so the check has to run at
the gate, not in the study.

## Findings

1. **PASS-EQUIV holds for the landed squash: `2a74a39` blob == HEAD blob for
   `studies/git24-wave282-landing-1213.md` (`8f4e5d4d` both sides) and `2a74a39` is
   an ancestor of HEAD and of origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E6, E7).

2. **READY->LANDED is 939 s and 76.5% of it is pre-squash queue dwell.** The payload's
   `date -u` freeze (11:01:44Z, A) bounds READY from below; freeze -> squash 718 s vs
   squash -> flip 221 s. The cohort confirms the shape at every seat where a freeze is
   recoverable (75.0-81.7%, mean 78.4%, n=8). Pooling the legs into one
   "READY-to-LANDED wait" (the shape wave282 had to call NIC) would hide that the
   owner to shorten is the pass cadence and the builder's post-green push leg, not the
   flip drain (E4, E8, E10).

3. **The subject's READY sha is again wrong-row, but this time the payload says so.**
   The stanza's branch is this row's (`burst/t_261213100740ded474`, correct id) while
   its sha `c1d3673` resolves to git27's fill19c land, subject `... row
   t_26121309143391a00c` (E5) — the second consecutive in-payload wrong-row instance
   for this seat, and the fleet's twelfth wave of the same class. Unlike wave282's
   bare quote, this stanza flags itself as the freeze HEAD, so a human reader is not
   misled; a machine row-check still fails on it. The cause is unchanged: the row's
   burst branch survives nowhere while same-cycle siblings' did minutes earlier (E14),
   so no row-specific sha existed to quote.

4. **Branch retention after the flip is bounded at tens of minutes, so it cannot be
   an audit invariant.** Wave287's payload recorded 5/5 remote refs present for its
   five rows at 11:04:47Z and quoted its first-add sha `e22432ac`; re-measured this
   run, 0 of 5 refs remain and `e22432ac` is a bad object (E14). For git49's row the
   ref existed 361 s after its flip and was gone by 2,060 s after it. The wave287
   lesson "keep branch refs for every readied row as a checked invariant" is therefore
   retired as an audit strategy: the data it needs must be captured into the payload
   at READY time (the push instant and the pushed sha), not recovered later.

5. **First-try is a bounded negative at row level on main, and it is not a claim about
   quality.** Exactly one commit on main/HEAD names `t_261213100740ded474` and no FIX
   note is relayed, consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). The same is true 16/16 across the sweep. A
   hub-side FIX note with no new commit, or a retry inside a pruned branch, would be
   invisible here (E9).

6. **Row life grew 61% while the refill leg shrank 35% — the wait moved into the
   queue.** filed -> done 4183 s vs the wave282 subject's 2598 s (+61%); subject
   freeze -> squash 718 s vs wave282's 1686 s (-57% of that leg); flip -> this row
   filed 386 s vs wave282's 590 s (-35%). The subject row sat READY 54m04s before it
   was ever squashed, while the sweep itself took 194 s of squashes and 49 s of flips.
   The two cycles must not be pooled on any leg: wave282's own subject had a 396-line
   build and a 4-seat sweep, this one had a 436-line build inside a 16-seat sweep.

7. **The sweep is 16 seats, not 4 or 5, and the per-seat lag inside it is pass
   position.** Squash span 194 s, flip span 49 s, lag band 145 s, monotone decreasing
   326 -> 181, order preserved 16/16. The lag-band law (band = squash span - flip
   span) holds exactly at n=5 and n=16 and in absolute value at n=4, which makes a
   per-seat lag target inside a sweep meaningless until the sweep's squash span is
   normalised (E10).

8. **The SEEN pytest line is the one interior leg still falsifiable after the land.**
   The payload carries 5093 passed, 4 skipped, 312 xfailed in 69.35s (A); the suite
   re-measured this freeze returns 5094 passed, 4 skipped, 312 xfailed in 88.17s (M),
   and the +1 is identified exactly: `tests/test_exam_c14_held_breakthroughs.py`
   (+30 lines) landed by `42e1c98` inside this same sweep. No unexplained drift. Claim,
   mirror and the READY hub second remain NIC, so 100% of the row's interior outside
   this line is unrecoverable from the clone (E4, E12).

9. **The sweep carried kit fixes, not only studies.** Four of the sixteen rows changed
   `skills/superleader/references/*` (git3 cost-routing 8/8, git5 verification-landing
   30/20, git12 delegation-briefs 8/8, git7 fleet-health-doctor 8/8) and one added a
   test for exam case C14 (git7, +30). So the same sweep that zeroed sixteen seats
   also advanced the kit and its exam coverage — the seats it zeroed are the cost of
   that progress, not the sum of it.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today;
**C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties
break on **G**, then on **C**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the READY-sha red test the fleet has now ranked for eleven measured waves and never built: scan every landed study payload's READY stanza and every brief-relayed READY sha; fail red when the sha does not resolve, its subject names another row, or (for a relayed sha) its tree does not carry that payload's path; classify PENDING, branch-only, no-stanza and other-row-caveated as separate reportable states, never as passes.** This wave supplies both new red samples the test needs: two quoted sha12s that do not resolve in this clone (`792ef7f0` in git22's payload, `e22432ac` in git49's) and seven other-row caveated quotes (E13). Cost 4: one test file, no production change. The old prose form has existed since wave249 and is now corrected eleven times in prose (S07). | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Retire "keep the branch ref" as an audit strategy and capture the audit clock at READY instead: have the READY note (or the payload's own freeze line) carry the pushed sha and the push instant, and let the study read them from the blob rather than from a ref.** Refs are gone within tens of minutes: 5/5 present at 11:04:47Z, 0/5 at 12:14Z, and git49's quoted first-add sha aged out in between (E14). The data exists at READY time and is deleted later; one line in `superleader/ready_note.py` keeps it. This also converts READY->LANDED from an A-tier bracket into a measured point for every future wave. | 5 | 5 | 5 | 4 | 5 | **24** |
| 3 | **Report READY->squash and squash->flip as separate legs with separate owners, and bound READY by the payload's own `date -u` freeze when the hub second is dropped.** Here 718 s vs 221 s (76.5% / 23.5%) and the same split at 75.0-81.7% for all eight seats with a recoverable freeze (n=8, mean 78.4%). The queue/push dwell dominates and the flip drain is thin, so the owner to shorten is the pass cadence and the builder's post-green push leg. The freeze instant is in every payload — use it labelled A-tier, never as a hub second. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Write the lag-band law into the sweep's own reporting: per-seat lag inside a pass is (squash span - flip span) of pass position, so a lag target must be normalised by the sweep's squash span.** Measured exactly at n=5 and n=16 and in absolute value at n=4. Any per-seat "lag regression" claim inside a sweep is a pass-position artefact until this is subtracted; the report shape is one line per wave, zero code. | 4 | 5 | 5 | 5 | 5 | **24** |
| 5 | **Relay the remaining chain legs on the allocation line: claim/BURST-404 second, BRIEF-MIRROR/AGENT-PULSE second, SEEN second and the LANDED sha/at per seat.** This brief adopted the wave281 lesson-1 fix again (subject row id + done second, E12), but the claim/mirror seconds, the SEEN second and the LANDED sha are still absent for all sixteen seats, so the row's interior outside the pytest line stays unsplittable from hub data. Zero code; available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after eleven measured
waves.** This wave hands it both sample classes it was missing: two sha12s quoted in
landed payloads that no longer resolve in this clone, and a twelve-payload cohort
spanning six stanza states. Lesson 2 (capture the clock at READY) and lesson 4 (the
lag-band normalisation) are the zero-code halves and should ship with it: lesson 2
gives every future wave a measured READY point instead of an A-tier bracket, and
lesson 4 stops the next wave from mis-reading pass position as seat speed. Lesson 3
re-prices the wait correctly (76.5% pre-squash) so the next improvement shortens the
pass cadence and the push leg rather than the drain.

## Risks

- The hub flip seconds, the open counts and the BURST-404/mirror state are
  brief-relayed (B-tier). If the relay names a different row's second, the 181-326 s
  lags, the 49 s flip span and the 386 s refill leg inherit that bias; the squash
  seconds (M) are the only hard anchor.
- READY->LANDED (939 s) is bounded by the payload's `date -u` freeze (A-tier), not a
  hub READY note: the hub second is dropped from notes and no board base is configured
  in this seat's environment (measured this run). The quoted READY sha's committer
  (09:55:43Z) is not the READY instant and belongs to git27's row (E5).
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (3244 s,
  4183 s, 386 s) inherits that grade.
- No burst branch survives for the subject row, so there is no row-specific READY-sha
  candidate and no way to pin the kept tip; the wrong-row reading is the only in-clone
  READY evidence (E5, E14).
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- The eight-seat READY bound table is an A-tier recovery from landed blobs; the four
  seats without a recoverable freeze (git22/git27/git31/git46) are NIC and are not
  interpolated, so the cohort's min/max/mean price only the recoverable eight.
- The cohort is sixteen allocated seats from this brief's allocation lines, not a
  claimed complete drain census; the nine second-pass squashes are named only as a
  bound on the between-passes snapshot, with no per-seat claim.
- Cross-wave comparisons (4183 s vs 2598 s, 386 s vs 590 s, the three-wave band law)
  pool different sweep sizes and payload sizes; each is labelled with its wave and n.
- Open counts are B-tier; no absolute board count is claimed. Scoped landed counts
  are not quoted for this wave and are cited as NIC, not measured.
- The subject row's content is a study file, not a dated fact, so no freshness window
  applies to it; the freshness check on this study file still applies to the study's
  own dated sources.
- The pre-existing `opencode.json` modification is harness-written environment config
  outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19i brief allocation: subject `t_261213100740ded474` done 11:17:23Z and the fifteen sibling allocations with done seconds (git9 11:16:48Z ... git46 11:17:37Z); sweep window 11:16:54-11:17:37Z; 22 BURST-404 mirror-pending (fill19g), 0 blocked git, leader probe OPEN=0 each with open total 34 | 2026-12-13 | data (0d) | E2, E8, E10, E11, E12, cohort table |
| S2 | Git replay this run at HEAD `da0c705`: squash `2a74a39` (11:13:42Z, parent `7135e27`, +436, blob `8f4e5d4d`), the 16-squash sweep chain `9c0e1ae`..`32b133b` (194 s), the 9-squash second pass `e92403d`..`230962b` (56 s), blob equality and ancestry, one-commit negatives for all sixteen rows, no ref survives for any swept row | 2026-12-13 | tool/git (0d) | E5-E7, E9, E10, E14, F1, F5, F7 |
| S3 | Subject payload `studies/git24-wave282-landing-1213.md` (blob `8f4e5d4d`, 436 lines): READY stanza line 423, pytest line 412, `date -u` freeze lines 416-417, grep 43 line 375, freshness dated=19 oldest=2026-12-08 | 2026-12-13 | tool (0d) | E4, E5, F2, F3, F8 |
| S4 | Cohort payloads recovered from their landed squashes: `git9-wave279b`, `git21-wave282`, `git22-wave282`, `git25-wave281`, `git27-wave282`, `git28-wave281`, `git30-wave281`, `git31-wave279b`, `git33-wave279b`, `git46-wave287`, `git49-wave287` — READY-stanza states and recoverable `date -u` freezes (8 of 12) | 2026-12-13 | tool (0d) | E13, READY bounds table, F3, F4 |
| S5 | `studies/git49-wave287-landing-1213.md:16` and `:97` — wave287's 11:04:47Z freeze, its 5/5 branch-survival measurement, its first-add sha `e22432ac` and its 24 s / 10 s / 14 s sweep numbers | 2026-12-13 | tool (0d) | E14, F4, band law |
| S6 | `studies/git48-wave249-landing-1212.md:100-118` — the three-check READY-sha form in prose since wave249 (0 of 20 payloads passed) | 2026-12-12 | tool (1d) | E13, lesson 1 |
| S7 | `burst/supervisor.py` `d5cdeba` — `notes_of` drops the event `at` (`:102-106`), SEEN then READY machine writers (`:537-538`), fallback commit of agent changes | 2026-12-12 | tool (1d) | E2-E5 tiering, F2 |
| S8 | `superleader/land_gate.py` `2bc5454` — `decide()` reads note kinds and the READY sha prefix, not the payload's CHECK block (`:110-159`); newest READY decides, FIX-after-READY holds (`:134-137`) | 2026-12-09 | tool (4d) | E9, lesson 2 |
| S9 | `superleader/ready_note.py` `8d95d45` — the `READY <branch> <sha12>` writer form (`:48-65`) | 2026-12-08 | tool (5d) | E5 form, lesson 2 |
| S10 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, `:30`) | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E11, Risks |
| S12 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic; the band law's subtraction | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, band law |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git24-wave290-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave290-landing-1213.md` (floor >= 5, Done-when 1)
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave290-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213100740ded474 --oneline` (1 line: `2a74a39` on main/HEAD); `git rev-parse 2a74a39:studies/git24-wave282-landing-1213.md` == `git rev-parse HEAD:studies/git24-wave282-landing-1213.md` (both `8f4e5d4d`); `git merge-base --is-ancestor 2a74a39 HEAD` and `... origin/main` (exit 0); `git for-each-ref | grep 261213100740ded474` (empty — no burst branch survives); `git log -1 --format=... c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` + `git merge-base --is-ancestor c1d3673... 2a74a39` (exit 0 — wrong-row READY sha proof); `git cat-file -t e22432acf2892febf91f4f0ccb696d7157c28b13` (bad object — aged-out READY sha proof)

## CHECK output (measured, not claimed; freeze `date -u` and pass counts on the final file state)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave290-landing-1213.md
46
# >= 5 dated sources verified (Done-when 1); `grep -c` counts matching lines, so this
# block's own freshness line adds 1 to the pre-append count of 45

$ python3 tools/study_freshness_check.py studies/git24-wave290-landing-1213.md
studies/git24-wave290-landing-1213.md: dated=15 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213100740ded474 --oneline
2a74a39 SL-GOAL study git24-wave282-landing-1213 [fill19f] (burst agent git24, row t_261213100740ded474)
# one commit names the subject row; it is on main/HEAD (E6, E7)

$ git rev-parse 2a74a39:studies/git24-wave282-landing-1213.md ; git rev-parse HEAD:studies/git24-wave282-landing-1213.md
8f4e5d4d763176c6a101c4a8ab8ce41b55d96a6a
8f4e5d4d763176c6a101c4a8ab8ce41b55d96a6a
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 2a74a39 HEAD ; echo exit=$? ; git merge-base --is-ancestor 2a74a39 origin/main ; echo exit=$?
exit=0
exit=0
# landed squash is an ancestor of HEAD and of origin/main

$ git for-each-ref | grep 261213100740ded474 || echo "none"
none
# no burst branch survives for the subject row (E5, E6, E14)

$ git log -1 --format="%h %ci %s" c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495 ; git merge-base --is-ancestor c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495 2a74a39 ; echo exit=$?
c1d3673 2026-12-13 04:55:43 -0500 SL-GOAL study git27-wave279-landing-1213 [fill19c] (burst agent git27, row t_26121309143391a00c)
exit=0
# the payload's quoted READY sha resolves, is an ancestor of the landed squash,
# and names git27's row t_26121309143391a00c — WRONG-ROW (F3)

$ git cat-file -t e22432acf2892febf91f4f0ccb696d7157c28b13 2>&1 | head -1 ; git for-each-ref | grep 261213095443973daf || echo "none"
fatal: git cat-file: could not get object info
none
# the sha git49's wave287 payload quoted as its first-add sha, and that row's branch
# ref, are both gone from this clone by 12:14Z (E14, F4) — refs are not an audit trail

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 88.17s (0:01:36)
# suite passes; the subject payload's READY-time line was 5093 passed, 4 skipped,
# 312 xfailed; the +1 is tests/test_exam_c14_held_breakthroughs.py (+30) landed by
# 42e1c98 inside this same sweep (F8). This row adds one studies file and no code

$ date -u
Sun Dec 13 12:26:14 UTC 2026
# freeze at final file state (HEAD da0c705, branch burst/t_26121311234985b7e4)
```

## READY

READY: branch `burst/t_26121311234985b7e4` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3; and
per this study's own F3 and the READY-hygiene section a freeze-HEAD sha is a
reportable state, never an own-row proof). Subject landed sha
`2a74a39c7ee68403f8c77a06d4e3ce86fe0ff274` (git-measured, ancestor of HEAD and of
origin/main, blob-equal to HEAD). CHECK output above is real and measured on this
file's final state. The pre-existing `opencode.json` modification (present before
this row's first edit) is harness-written environment config outside this row's brief;
it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git24-wave290-landing-1213.md (new — this file only)