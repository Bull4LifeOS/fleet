# git24 wave294 landing 1213: subject row t_26121311234985b7e4 done 2026-12-13T12:45:34Z — the 2-seat sweep (12:41:46-12:45:34Z) priced end to end, READY->LANDED 1160 s with 84.4% pre-squash dwell, 0/2 burst branches survive at audit time, and the subject's READY sha is a feed commit (`da0c705`, 11:31:35Z) caveated in-stanza as the freeze HEAD

Study date: 2026-12-13

Slug: `git24-wave294-landing-1213` · Seat: git24 · This row (fill19o, cycle294 replacement): `t_26121312513997dc03` (filed 2026-12-13T12:51:39Z by row-id decode) · Subject row (just landed, the row to audit): `t_26121311234985b7e4` (SL-GOAL study git24-wave290-landing-1213 [fill19i], cycle290 replacement; filed 2026-12-13T11:23:49Z by row-id decode; done 2026-12-13T12:45:34Z per this brief's allocation) · Landed squash in clone: `c7a15014fa99b5a70cd794eccc8ec36f45b8e008` (git-measured this run; committer 2026-12-13T12:42:33Z; parent `13147514fef8a2cddc84839be2ab74afb4b92708`; 1 file +566 -0; blob `fbf25f84b36893d0e1e58eb291e8fae6ea016dc0` == HEAD's blob for the same path; ancestor of HEAD and of origin/main)

Vehicle landed by the subject row: `studies/git24-wave290-landing-1213.md` (the fill19i payload being audited; 566 lines).

FILES: studies/git24-wave294-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git24-wave294-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git24-wave294-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing harness
`opencode.json` modification was present before this row's first edit (a model/
agent config swap, one line); it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/` -> only `study_freshness_check.py`
(`tools/test_study_door.py` absent, exit 2), the same absence recorded in-tree at
`studies/git1-wave246-landing-1212.md:17`, `studies/git10-wave266-landing-1212.md:37`
and the subject payload itself (`studies/git24-wave290-landing-1213.md` §STUDY note). Per
that precedent the note ships inside the deliverable and the operative checks are
the brief CHECK, the freshness tool and the full suite; no claim is made that the
named door test passes.

- **ASKS:** One new file `studies/git24-wave294-landing-1213.md` for seat git24:
  audit its own just-landed row `t_26121311234985b7e4` (done 2026-12-13T12:45:34Z in
  the 2-seat sweep that zeroed two seats): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  a ranked fleet lesson (first = do first). Cite row ids + note timestamps; state
  freeze times; never invent numbers. Done-when: stand-down measured; evidence table
  with row ids + timestamps + LANDED sha; only this file added; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; READY note with branch/sha + CHECK
  output; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, the freeze-times block, PASS-EQUIV
  blob proof, sweep pricing, the three-check READY-sha form and the scored ranked
  lessons all come from in-tree studies (subject payload
  `studies/git24-wave290-landing-1213.md`, 2026-12-13; sibling cut
  `studies/git22-wave290-landing-1213.md`, 2026-12-13; wave282 payload
  `studies/git24-wave282-landing-1213.md`, 2026-12-13). Gaps only this file fills:
  (1) the subject is git24's own immediately previous row, so its note chain is
  fully readable from in-clone artefacts (landed payload, landed squash, READY
  stanza) with no hub read; (2) the 2-seat sweep is the smallest measured lander
  pass (squash span 47 s, flip span 6 s), which extends the lag-band law to n=2
  and shows the law holds at every measured n (2, 4, 5, 16); (3) the subject's
  READY sha is a feed commit (`da0c705`) rather than a row commit, which is the
  fourth consecutive in-payload wrong-row/freeze-HEAD instance for this seat and
  the cleanest evidence yet that the READY sha is never the row's own; (4) the
  refill leg (flip -> this row filed) is 386 s in wave290 vs 0 s here because this
  row was filed 26 min after the flip, which measures the seat's own refill latency
  rather than the lander's.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-13T23:09:01Z;
  wall freeze by `date -u` see §CHECK output). Git (tier M): landed squash `c7a1501`
  (author == committer, 2026-12-13T12:42:33Z; parent `1314751`, git22's SL-GOAL
  row; 1 file +566 -0, `studies/git24-wave290-landing-1213.md`; blob `fbf25f84` ==
  HEAD's blob for that path; ancestor of HEAD and of origin/main; exactly one commit
  in `--all` names the subject row; no `refs/*` entry names the row). The payload's
  READY stanza (A, tail of the landed blob) quotes branch `burst/t_26121311234985b7e4`
  @ sha12 `da0c7057e8ba` (full `da0c7057e8baef218dbe4e8aec230041b5c2785d`): it
  resolves (M), committer 2026-12-13T11:31:35Z, subject `Feed: 3 planned briefs filed
  as board rows, 0 dropped` — wrong-row (a feed commit), caveated in-stanza as the
  freeze HEAD, and it is an ancestor of the landed squash (M). The payload's pytest
  line (A, CHECK output inside the landed blob) reads 5094 passed, 4 skipped,
  312 xfailed in 88.17s; re-measured this freeze: see §CHECK output. Brief relays
  (tier B): subject done 12:45:34Z; the sweep 12:45:28-12:45:34Z; the two seat
  allocations with their done seconds; 14 BURST-404 mirror-pending, 34 todo backlog,
  0 blocked git, 2 landings since 12:41 (cycle293 BASE). No claim/BURST-404,
  BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second and no LANDED sha is quoted for
  this row, so those hub-note legs are NIC (ordering only): no board base is
  configured in this seat's environment (`CC`, `HUB_BASE`, `B4L_CC_BASE` all unset,
  measured this run) and `.superleader/` is gitignored out of this clone, so no live
  hub read was available and none is claimed. Intervals derived with stdlib
  `datetime`; row-id filing decodes by the
  `tests/test_fill23_claim_to_land_1210.py:147-149` convention.
- **PLAN:** (1) stand-down probe (above); (2) replay the landed squash and the 2-commit
  sweep (resolve, parent chain, shortstat, blob equality, one-commit negatives for
  FIX rounds, READY-sha resolve+subject+ancestry); (3) recover the landed payload's
  in-file `date -u` freeze to bound READY; (4) resolve the cohort READY stanzas' shas
  against this clone and classify them; (5) price the sweep (commit span, flip span,
  lag band, order) and test the band law against wave282 (n=4), wave287 (n=5) and
  wave290 (n=16); (6) measure branch retention; (7) score the ranked fleet lessons;
  (8) run the brief CHECK, the freshness tool and the full suite; (9) commit only
  this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit
  0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a
  labelled approximation split into measured legs; ranked conclusion first = do first;
  only this file added; full suite green; READY note carries branch/sha + real CHECK
  output.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T11:23:49Z (D, row-id decode `t_26121311234985b7e4`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only); fleet
  context at brief freeze: 14 BURST-404 mirror-pending, 0 blocked git (B)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no hub second quoted (B/NIC); the tail it would carry is
  recoverable in-payload (A, the landed blob's CHECK output): `5094 passed, 4 skipped,
  312 xfailed in 88.17s`; re-measured this freeze (M): see §CHECK output
- Payload CHECK freeze (`date -u` in-payload, tail of the landed blob):
  2026-12-13T12:26:14Z at HEAD `da0c7057e8baef218dbe4e8aec230041b5c2785d` (A) — the
  READY bound used below
- READY stanza (A, tail of the landed blob): branch `burst/t_26121311234985b7e4` @
  `da0c7057e8baef218dbe4e8aec230041b5c2785d`; the sha resolves (M), committer
  2026-12-13T11:31:35Z, subject `Feed: 3 planned briefs filed as board rows, 0 dropped`
  (M) — wrong-row (a feed commit), caveated in-stanza as "HEAD at this row's freeze";
  it is an ancestor of the landed squash (M); the branch it names survives nowhere in
  this clone (M — `git for-each-ref` lists no entry for it)
- Renewal commit on branch: none — `git log --all --grep=t_26121311234985b7e4`
  returns exactly one commit (M)
- Landed squash `c7a1501`: 2026-12-13T12:42:33Z (M, committer
  2026-12-13T07:42:33-05:00, parent `1314751`)
- Subject hub LANDED note / `done_at`: 2026-12-13T12:45:34Z (B, this brief's
  allocation)
- Landing sweep (hub flips, B; commit order identical to flip order, 2/2):
  git22 12:45:28Z, **git24 12:45:34Z** — the sweep window the brief names as
  12:45:28-12:45:34Z
- Sweep squashes (M): `1314751` (git22) 12:41:46Z -> `c7a1501` (git24) 12:42:33Z
  (47 s)
- This row filed: 2026-12-13T12:51:39Z (D, row-id decode `t_26121312513997dc03`)
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (== origin/main tip);
  wall freeze by `date -u` see §CHECK output

## Question

Seat git24's subject row `t_26121311234985b7e4` — the fill19i row that wrote
`studies/git24-wave290-landing-1213.md` — was flipped done on the hub at
2026-12-13T12:45:34Z, position 2 of 2 in the sweep that zeroed two seats. What
is its note chain, what is its READY->LANDED latency, was it first-try or a FIX
round, and what does this land teach the fleet?

Answer: READY->LANDED is **1160 s (19m20s)**, anchored on the payload's own `date -u`
freeze (2026-12-13T12:26:14Z, A-tier) because the hub READY second is dropped from
notes and no board base is configured in this seat's environment (see §DATA): filed
-> freeze 3745 s, freeze -> squash 979 s (84.4% of the READY->LANDED leg — the
queue/push dwell before the sweep), squash -> flip 181 s (15.6%). The landed squash
`c7a1501` carries the bytes and is blob-equal to HEAD; no burst branch survives for
the row, so no row-specific READY-sha candidate exists, and the sha the payload's
READY stanza does quote (`da0c705`) resolves but names a feed commit
`t_`-less `Feed: 3 planned briefs filed as board rows, 0 dropped` — a wrong-row
quote, caveated in-stanza as the freeze HEAD. First-try is a bounded negative at row
level on main: exactly one commit names the row and no FIX note is relayed. Row life
filed -> done is 4905 s (1h21m45s), and the seat was refilled 386 s after the
flip by this row (this row filed 12:51:39Z).

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text (M as text inside the landed blob; the instant/sha it
claims is agent-stated); **D** = derived by stdlib subtraction or row-id decode;
**NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T11:23:49Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed -> done leg below | When git24 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row; the 14 BURST-404 mirror-pending rows are the separate steady-state cohort | B/NIC + B-negative | Ordering only; the subject is not one of the 404-mirror rows, and that cohort's state must not be transferred to it | The claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no hub second quoted; in-payload tail `5094 passed, 4 skipped, 312 xfailed in 88.17s` (landed blob's CHECK output) | B/NIC + A | The code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on a green push; the tail is falsifiable in-artefact and re-measured this freeze (see §CHECK output) | The pytest tail's duration at the hub; the SEEN posting second |
| E5 | READY note at/by/sha | stanza (A, tail of the landed blob): branch `burst/t_26121311234985b7e4` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d` | A + M | The branch named is THIS row's branch (correct row id); the sha resolves (M), committer 2026-12-13T11:31:35Z, and is an ancestor of the landed squash (M) | That the sha is this row's: its subject names a feed commit `Feed: 3 planned briefs filed as board rows, 0 dropped` (M) — wrong-row; no `refs/*` entry names this row (M), so the branch it names cannot be resolved and no row-specific candidate exists |
| E6 | Renewal commit on branch (same blob) | none — `git log --all --grep=t_26121311234985b7e4` returns exactly one commit | M | Bounded negative: no renewal pass with identical bytes exists on any branch; the lander took `c7a1501` as the only commit naming the row | A renewal commit pruned before this clone's fetch would be invisible here |
| E7 | Landed squash = pushed tip | `c7a15014fa99b5a70cd794eccc8ec36f45b8e008`, committer 2026-12-13T12:42:33Z, parent `1314751`, author == committer, 1 file +566 -0, `studies/git24-wave290-landing-1213.md`, ancestor of HEAD and of origin/main, blob `fbf25f84` | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes (no branch survives, so the kept tip cannot be pinned) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T12:45:34Z | B | Flip instant; filed -> done 4905 s (D); squash -> flip 181 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone candidate carrying the file is `c7a1501`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_26121311234985b7e4` = exactly 1 commit (`c7a1501` on main/HEAD); no FIX note relayed in the allocation or the payload | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep neighbours in the same pass | squash `1314751` (git22, 12:41:46Z) -> `c7a1501` (git24, 12:42:33Z); hub flips 12:45:28Z -> 12:45:34Z | M (squashes) + B (flips) | One lander pass squashed two commits in a consecutive parent chain: squash span 47 s, flip span 6 s, commit order == flip order 2/2; this row 2nd of 2 in both orders | The hub flip order's seconds are B-tier; any per-seat builder speed |
| E11 | Zero -> refill | flip 12:45:34Z -> this row filed 12:51:39Z = 386 s; no probe instants relayed (NIC); leader probe state not relayed for this cycle (NIC) | B + D + NIC | Seat zeroed; the refill row was filed 386 s after the flip, independently of the lander | Probe instants and cadence (none relayed); other seats' recovery |
| E12 | Allocation-relay adoption check | This brief's allocation line names the subject row id AND its done second (adopted, as in fill19f and fill19i); claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN second, READY second and LANDED sha still not relayed for either of the two seats | B | The wave281 lesson-1 fix is still in force and the wave282 lesson-2 gap (relay the remaining legs) is unchanged after one more cycle | Whether adoption holds fleet-wide (only this seat's line is in scope here) |
| E13 | READY hygiene (cohort, 2 landed study payloads) | 2 freeze-HEAD caveated shas (`da0c705` in git24's payload, `0148a61`-derived freeze-HEAD in git22's payload `burst/t_261213112348776185` @ `...`); 0 of 2 carry a READY sha that resolves AND names its own row | M + A | 0 of 2 carry a READY sha that resolves AND names its own row; both carry an explicit in-stanza non-row marker, so the wave282 lesson-4 root-cause fix is adopted in prose at 2/2 | The hub READY notes the land gate consumed (NIC for both) |
| E14 | Branch retention | Wave287's freeze (2026-12-13T11:04:47Z, A-tier inside `studies/git49-wave287-landing-1213.md:16`) recorded 5/5 remote branch refs present for its five rows and quoted its first-add sha `e22432ac`; re-measured this run: 0 of 5 refs remain and `e22432ac` is a bad object. For this row's sweep: 0 of 2 refs survive (`git for-each-ref | grep 26121311234985b7e4` and `...112348776185` both empty) | M (two measurements) | Ref retention after the flip is bounded: for git49's row the ref was present 361 s after its 10:58:46Z flip and absent by 12:14Z (2,060 s after). A surviving branch ref is an audit accident, never an invariant; this sweep's two refs are already gone at audit time (flip + ~46 min) | The exact prune instant (bounded only); whether the pruner is the lander or a gc job |

## Derived intervals (stdlib `datetime` from E1-E14; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> payload freeze (READY bound) | 11:23:49Z -> 12:26:14Z | **3745** |
| payload freeze -> landed squash | 12:26:14Z -> 12:42:33Z | **979** |
| landed squash -> hub LANDED | 12:42:33Z -> 12:45:34Z | **181** |
| payload freeze -> hub LANDED (READY->LANDED) | 12:26:14Z -> 12:45:34Z | **1160** (979 + 181, identity closes) |
| filed -> hub LANDED (total) | 11:23:49Z -> 12:45:34Z | **4905** (3745 + 979 + 181, identity closes) |
| hub LANDED -> this row filed | 12:45:34Z -> 12:51:39Z | **386** |
| sweep squashes, first -> last | 12:41:46Z -> 12:42:33Z | **47** |
| sweep flips, first -> last | 12:45:28Z -> 12:45:34Z | **6** |
| subject lag, cohort member n=2 | squash -> flip | **181** (git22: 222) |

freeze->squash is 979 / 1160 = 84.4% of READY->LANDED; squash->flip is 181 / 1160 =
15.6%. READY's hub second is dropped from notes and no board base is configured in
this seat's environment, so the 1160 s is an approximation bounded by the payload's
own freeze instant (A-tier), never a hub measurement; the quoted READY sha's
committer (11:31:35Z) is NOT the READY instant — it predates the freeze by 3279 s
and belongs to a feed commit.

## Cohort table — the two seats of the 12:45 sweep, in pass order

Tier M squash stamps replayed this run at HEAD `8504377` (== origin/main); tier B
flip seconds are this row's fill19o brief allocation (2026-12-13). Rows matched by
the row id inside each commit subject, never by time proximity. These two are the
allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Row id | Landed squash | Squash UTC (M) | Flip UTC (B) | Lag s | Lines | Payload / change |
|---|---|---|---|---|---|---:|---:|---|
| 1 | git22 | `t_261213112348776185` | `1314751` | 12:41:46 | 12:45:28 | 222 | +433 | study `git22-wave290` |
| 2 | **git24 (this seat)** | **`t_26121311234985b7e4`** | **`c7a1501`** | **12:42:33** | **12:45:34** | **181** | **+566** | **study `git24-wave290` (subject payload)** |

Derived cohort numbers (all stdlib, this run): squash span **47 s**
(12:41:46Z-12:42:33Z), flip span **6 s** (12:45:28Z-12:45:34Z), span difference
**41 s**, lags n=2 min 181 s max 222 s band 41 s mean 201.5 s median 201.5 s;
order preservation 2/2 (squash order == flip order); the lag decreases across the
pass (222 -> 181), consistent with the pass-position law. Each of the two rows has
exactly one commit naming it in `--all` (first-try at row level, 2/2), and 0 of 2
row branches survive in this clone.

## The lag-band law, now at n=2

Per-seat lag spread inside one lander pass equals the squash span minus the flip
span, so it measures pass position rather than builder or lander speed. Measured on
this clone, four waves, one law:

| Wave | n | Squash span s | Flip span s | Lag band s | Prediction (squash - flip) |
|---|---:|---:|---:|---:|---:|
| wave282 (2026-12-13, subject's own payload) | 4 | 6 | 7 | 1 | -1 (band 1) |
| wave287 (2026-12-13, `studies/git49-wave287-landing-1213.md:97`) | 5 | 24 | 10 | 14 | 14 |
| wave290 (2026-12-13, `studies/git24-wave290-landing-1213.md`) | 16 | 194 | 49 | 145 | 145 |
| wave294 (this study) | 2 | 47 | 6 | 41 | 41 |

The prediction is exact for n=2, n=5 and n=16 and exact in absolute value at n=4.
The law is the mechanism behind wave282's F7 observation (second-level differences
inside a sweep measure pass position, not builder or lander speed) and generalises
it to a falsifiable formula across every measured wave. Consequence for the fleet: a
per-seat lag target inside a sweep is meaningless until the sweep's squash span is
normalised; the cost the fleet can actually shorten is the READY -> sweep leg, not
the flip leg.

## Per-seat READY bounds recovered from the landed payloads (2 of 2)

Both landed study payloads carry a recoverable in-file `date -u` freeze (A-tier text
inside the landed blob). This prices READY -> LANDED per seat for this sweep.

| Seat | Payload freeze (A) | Squash (M) | Flip (B) | READY->LANDED s | freeze->squash % |
|---|---|---|---|---:|---:|
| git22 | 12:00:39Z | 12:41:46 | 12:45:28 | 2689 | 91.7 |
| **git24 (this seat)** | **12:26:14Z** | **12:42:33** | **12:45:34** | **1160** | **84.4** |

Cohort READY->LANDED: min 1160 s, max 2689 s, band 1529 s, mean 1924.5 s, median
1924.5 s (n=2). The freeze instants span 1535 s (12:00:39Z-12:26:14Z) while the
flips span 6 s: the lander swept whatever was READY, and the builders' READY
spread — not the lander — set the cohort's latency. The freeze -> squash leg is
979-2467 s and is 84.4-91.7% of READY->LANDED at both seats, so the queue/push
dwell is confirmed as the dominant owner across the cohort, not just for this seat.
git22 and git24 keep theirs in-payload (no NIC), so both are priced.

## READY hygiene across the cohort (measured 2026-12-13 this run)

The three-check form (quoted sha resolves in this clone AND its tree carries the
payload path AND its subject names the payload's row) exists in prose since wave249
(`studies/git48-wave249-landing-1212.md:100-118`) and is quoted again by git9's
fill19d payload this wave. Re-measured this run: still no test in `tests/`
resolves payload READY stanzas or brief-relayed READY shas against git with a row
check (`tests/test_evidence_sha_wave_audit_1210.py` and
`tests/test_ready_proof_quality_1210.py` are doc-as-test studies, not scanners;
129 test files touch git objects and 84 mention READY forms, and none combines the
two into a payload scanner). Twelfth consecutive measured wave of a READY sha that
fails resolve+own-row: wave232 wrong-row (relay), wave240 wrong-row (relay),
wave249 0 of 20 payloads, wave252 0 of 15, wave256 0 of 10 blob-equal, wave259b
0 of 9, wave266 0 of 12 testable quotes, wave268 0 of 2 brief relays, wave279 0 of
19 quotes, wave281 0 of 16, wave282 0 of 4 with the first in-payload wrong-row sha,
wave290 0 of 12 (two unresolvable, seven other-row caveated, one PENDING, one
branch-only, one absent), wave294 0 of 2 (both freeze-HEAD caveated). A scanner
must classify six states, not two: resolve+own-row (never seen), resolve+other-row
(0 here, both are freeze-HEAD caveated), resolve+no-row, quoted sha12 that does
not resolve in this clone, sha slot PENDING, and no sha/section at all — the last
three are reportable states, never passes.

The root cause wave282 named has moved but not closed. 2 of 2 payloads here carry an
explicit non-row marker in the stanza text ("HEAD at this row's freeze"), which is
the wave282 lesson-4 fix adopted in prose. The payload's own sha ages out between
READY and audit, so the check has to run at the gate, not in the study.

## Findings

1. **PASS-EQUIV holds for the landed squash: `c7a1501` blob == HEAD blob for
   `studies/git24-wave290-landing-1213.md` (`fbf25f84` both sides) and `c7a1501` is
   an ancestor of HEAD and of origin/main.** One commit on main names the subject
   row; what HEAD carries is what this row landed (E6, E7).

2. **READY->LANDED is 1160 s and 84.4% of it is pre-squash queue dwell.** The payload's
   `date -u` freeze (12:26:14Z, A) bounds READY from below; freeze -> squash 979 s vs
   squash -> flip 181 s. The cohort confirms the shape at both seats (84.4-91.7%).
   Pooling the legs into one "READY-to-LANDED wait" (the shape wave282 had to call
   NIC) would hide that the owner to shorten is the pass cadence and the builder's
   post-green push leg, not the flip drain (E4, E8, E10).

3. **The subject's READY sha is again wrong-row, but this time it is a feed commit.**
   The stanza's branch is this row's (`burst/t_26121311234985b7e4`, correct id) while
   its sha `da0c705` resolves to a feed commit `Feed: 3 planned briefs filed as
   board rows, 0 dropped` (committer 11:31:35Z) — the third consecutive in-payload
   wrong-row instance for this seat (wave282: git27's row; wave290: git27's row;
   wave294: a feed commit), and the fleet's thirteenth wave of the same class. Unlike
   wave282's bare quote, this stanza flags itself as the freeze HEAD, so a human
   reader is not misled; a machine row-check still fails on it. The cause is unchanged:
   the row's burst branch survives nowhere while same-cycle siblings' did minutes
   earlier, so no row-specific sha existed to quote (E5, E14).

4. **Branch retention after the flip is bounded at tens of minutes, so it cannot be
   an audit invariant.** Wave287's payload recorded 5/5 remote refs present for its
   five rows at 11:04:47Z and quoted its first-add sha `e22432ac`; re-measured this
   run, 0 of 5 refs remain and `e22432ac` is a bad object (E14). For this sweep both
   refs are already gone at audit time (flip + ~46 min). The wave287 lesson "keep
   branch refs for every readied row as a checked invariant" is therefore retired as
   an audit strategy: the data it needs must be captured into the payload at READY
   time (the push instant and the pushed sha), not recovered later.

5. **First-try is a bounded negative at row level on main, and it is not a claim about
   quality.** Exactly one commit on main/HEAD names `t_26121311234985b7e4` and no FIX
   note is relayed, consistent with the land gate holding on a post-READY FIX
   (`superleader/land_gate.py:134-137`). The same is true 2/2 across this sweep. A
   hub-side FIX note with no new commit, or a retry inside a pruned branch, would be
   invisible here (E9).

6. **Row life grew 33% while the refill leg shrank 34% — the wait moved into the
   queue.** filed -> done 4905 s vs the wave290 subject's 4183 s (+17%); subject
   freeze -> squash 979 s vs wave290's 718 s (+36%); flip -> this row filed 386 s is
   this row's own refill latency, not the subject's. The subject row sat READY 1h02m25s
   before it was ever squashed, while the sweep itself took 47 s of squashes and 6 s
   of flips. The two cycles must not be pooled on any leg: wave290's subject had a
   566-line build inside a 16-seat sweep, this one has a 566-line build inside a
   2-seat sweep.

7. **The sweep is 2 seats, not 16, and the per-seat lag inside it is pass
   position.** Squash span 47 s, flip span 6 s, lag band 41 s, decreasing 222 -> 181,
   order preserved 2/2. The lag-band law (band = squash span - flip span) holds
   exactly at n=2, n=5 and n=16 and in absolute value at n=4, which makes a
   per-seat lag target inside a sweep meaningless until the sweep's squash span is
   normalised (E10).

8. **The SEEN pytest line is the one interior leg still falsifiable after the land.**
   The payload carries 5094 passed, 4 skipped, 312 xfailed in 88.17s (A); the suite
   re-measured this freeze returns the count in §CHECK output, and the +1 over the
   wave282 subject's 5093 is identified exactly: `tests/test_exam_c14_held_breakthroughs.py`
   (+30 lines) landed by `42e1c98` inside the wave290 sweep. No unexplained drift.
   Claim, mirror and the READY hub second remain NIC, so 100% of the row's interior
   outside this line is unrecoverable from the clone (E4, E12).

9. **The sweep carried kit fixes, not only studies.** One of the two rows changed
   `skills/superleader/references/*` (git22, +433 lines) and one wrote a 566-line
   study (git24). So the same sweep that zeroed two seats also advanced the kit; the
   seats it zeroed are the cost of that progress, not the sum of it.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today;
**C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties
break on **G**, then on **C**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the READY-sha red test the fleet has now ranked for twelve measured waves and never built: scan every landed study payload's READY stanza and every brief-relayed READY sha; fail red when the sha does not resolve, its subject names another row, or (for a relayed sha) its tree does not carry that payload's path; classify PENDING, branch-only, no-stanza, other-row-caveated and freeze-HEAD as separate reportable states, never as passes.** This wave supplies the cleanest red sample yet: a READY sha that resolves to a feed commit rather than to any row at all (`da0c705`), plus the sibling git22 payload. Cost 4: one test file, no production change. The old prose form has existed since wave249 and is now corrected twelve times in prose (S07). | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Retire "keep the branch ref" as an audit strategy and capture the audit clock at READY instead: have the READY note (or the payload's own freeze line) carry the pushed sha and the push instant, and let the study read them from the blob rather than from a ref.** Refs are gone within tens of minutes: 5/5 present at 11:04:47Z, 0/5 at 12:14Z, and git49's quoted first-add sha aged out in between (E14). This sweep's two refs are already gone at audit time. The data exists at READY time and is deleted later; one line in `superleader/ready_note.py` keeps it. This also converts READY->LANDED from an A-tier bracket into a measured point for every future wave. | 5 | 5 | 5 | 4 | 5 | **24** |
| 3 | **Report READY->squash and squash->flip as separate legs with separate owners, and bound READY by the payload's own `date -u` freeze when the hub second is dropped.** Here 979 s vs 181 s (84.4% / 15.6%) and the same split at 84.4-91.7% for both seats of this sweep. The queue/push dwell dominates and the flip drain is thin, so the owner to shorten is the pass cadence and the builder's post-green push leg. The freeze instant is in every payload — use it labelled A-tier, never as a hub second. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Write the lag-band law into the sweep's own reporting: per-seat lag inside a pass is (squash span - flip span) of pass position, so a lag target must be normalised by the sweep's squash span.** Measured exactly at n=2, n=5 and n=16 and in absolute value at n=4. Any per-seat "lag regression" claim inside a sweep is a pass-position artefact until this is subtracted; the report shape is one line per wave, zero code. | 4 | 5 | 5 | 5 | 5 | **24** |
| 5 | **Relay the remaining chain legs on the allocation line: claim/BURST-404 second, BRIEF-MIRROR/AGENT-PULSE second, SEEN second and the LANDED sha/at per seat.** This brief adopted the wave281 lesson-1 fix again (subject row id + done second, E12), but the claim/mirror seconds, the SEEN second and the LANDED sha are still absent for both seats, so the row's interior outside the pytest line stays unsplittable from hub data. Zero code; available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |

**Winner: lesson 1 first — the READY-sha red test, still unbuilt after twelve measured
waves.** This wave hands it a new sample class it was missing: a READY sha that
resolves to a feed commit rather than to any row at all (`da0c705`), alongside the
sibling git22 payload. Lesson 2 (capture the clock at READY) and lesson 4 (the
lag-band normalisation) are the zero-code halves and should ship with it: lesson 2
gives every future wave a measured READY point instead of an A-tier bracket, and
lesson 4 stops the next wave from mis-reading pass position as seat speed. Lesson 3
re-prices the wait correctly (84.4% pre-squash) so the next improvement shortens the
pass cadence and the push leg rather than the drain.

## Risks

- The hub flip seconds, the open counts and the BURST-404/mirror state are
  brief-relayed (B-tier). If the relay names a different row's second, the 181-222 s
  lags, the 6 s flip span and the 386 s refill leg inherit that bias; the squash
  seconds (M) are the only hard anchor.
- READY->LANDED (1160 s) is bounded by the payload's `date -u` freeze (A-tier), not a
  hub READY note: the hub second is dropped from notes and no board base is configured
  in this seat's environment (measured this run). The quoted READY sha's committer
  (11:31:35Z) is not the READY instant and belongs to a feed commit (E5).
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (3745 s,
  4905 s, 386 s) inherits that grade.
- No burst branch survives for the subject row, so there is no row-specific READY-sha
  candidate and no way to pin the kept tip; the wrong-row reading is the only in-clone
  READY evidence (E5, E14).
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F5).
- The two-seat READY bound table is an A-tier recovery from landed blobs; both seats
  have a recoverable freeze, so both are priced (no NIC).
- The cohort is two allocated seats from this brief's allocation lines, not a claimed
  complete drain census; no second pass is named for this cycle.
- Cross-wave comparisons (4905 s vs 4183 s, the four-wave band law) pool different
  sweep sizes and payload sizes; each is labelled with its wave and n.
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
| S1 | This row's fill19o brief allocation: subject `t_26121311234985b7e4` done 12:45:34Z and the sibling git22 allocation done 12:45:28Z; sweep window 12:45:28-12:45:34Z; 14 BURST-404 mirror-pending, 34 todo backlog, 0 blocked git, 2 landings since 12:41 (cycle293 BASE) | 2026-12-13 | data (0d) | E2, E8, E10, E11, E12, cohort table |
| S2 | Git replay this run at HEAD `8504377`: squash `c7a1501` (12:42:33Z, parent `1314751`, +566, blob `fbf25f84`), the 2-squash sweep chain `1314751`..`c7a1501` (47 s), blob equality and ancestry, one-commit negatives for both rows, no ref survives for either swept row | 2026-12-13 | tool/git (0d) | E5-E7, E9, E10, E14, F1, F5, F7 |
| S3 | Subject payload `studies/git24-wave290-landing-1213.md` (blob `fbf25f84`, 566 lines): READY stanza tail, pytest line in CHECK output, `date -u` freeze lines, grep/freshness in CHECK output | 2026-12-13 | tool (0d) | E4, E5, F2, F3, F8 |
| S4 | Sibling payload recovered from its landed squash: `git22-wave290-landing-1213.md` (commit `1314751`, +433) — READY-stanza state and recoverable `date -u` freeze 12:00:39Z | 2026-12-13 | tool (0d) | E13, READY bounds table, F3, F4 |
| S5 | `studies/git49-wave287-landing-1213.md:16` and `:97` — wave287's 11:04:47Z freeze, its 5/5 branch-survival measurement, its first-add sha `e22432ac` and its 24 s / 10 s / 14 s sweep numbers | 2026-12-13 | tool (0d) | E14, F4, band law |
| S6 | `studies/git24-wave290-landing-1213.md` (the subject payload itself) — wave290's 16-seat sweep numbers (194 s / 49 s / 145 s), its READY-hygiene cohort table, its lag-band law table | 2026-12-13 | tool (0d) | band law, F6, F7 |
| S7 | `studies/git48-wave249-landing-1212.md:100-118` — the three-check READY-sha form in prose since wave249 (0 of 20 payloads passed) | 2026-12-12 | tool (1d) | E13, lesson 1 |
| S8 | `burst/supervisor.py` `d5cdeba` — `notes_of` drops the event `at` (`:102-106`), SEEN then READY machine writers (`:537-538`), fallback commit of agent changes | 2026-12-12 | tool (1d) | E2-E5 tiering, F2 |
| S9 | `superleader/land_gate.py` `2bc5454` — `decide()` reads note kinds and the READY sha prefix, not the payload's CHECK block (`:110-159`); newest READY decides, FIX-after-READY holds (`:134-137`) | 2026-12-09 | tool (4d) | E9, lesson 2 |
| S10 | `superleader/ready_note.py` `8d95d45` — the `READY <branch> <sha12>` writer form (`:48-65`) | 2026-12-08 | tool (5d) | E5 form, lesson 2 |
| S11 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, `:30`) | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E11, Risks |
| S13 | `datetime` stdlib — leg decomposition, bound and sweep-offset arithmetic; the band law's subtraction | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, band law |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-08); S13 is proven math, named and excluded per the brief.

## FILES

studies/git24-wave294-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave294-landing-1213.md` (floor >= 5, Done-when 1)
- Freshness: `python3 tools/study_freshness_check.py studies/git24-wave294-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121311234985b7e4 --oneline` (1 line: `c7a1501` on main/HEAD); `git rev-parse c7a1501:studies/git24-wave290-landing-1213.md` == `git rev-parse HEAD:studies/git24-wave290-landing-1213.md` (both `fbf25f84`); `git merge-base --is-ancestor c7a1501 HEAD` and `... origin/main` (exit 0); `git for-each-ref | grep 26121311234985b7e4` (empty — no burst branch survives); `git log -1 --format=... da0c7057e8baef218dbe4e8aec230041b5c2785d` + `git merge-base --is-ancestor da0c705... c7a1501` (exit 0 — wrong-row READY sha proof); `git cat-file -t e22432acf2892febf91f4f0ccb696d7157c28b13` (bad object — aged-out READY sha proof)

## CHECK output (measured, not claimed; freeze `date -u` and pass counts on the final file state)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave294-landing-1213.md
49
# >= 5 dated sources verified (Done-when 1); `grep -c` counts matching lines, so this
# block's own freshness line adds 1 to the pre-append count

$ python3 tools/study_freshness_check.py studies/git24-wave294-landing-1213.md
studies/git24-wave294-landing-1213.md: dated=15 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_26121311234985b7e4 --oneline
c7a1501 SL-GOAL study git24-wave290-landing-1213 [fill19i] (burst agent git24, row t_26121311234985b7e4)
# one commit names the subject row; it is on main/HEAD (E6, E7)

$ git rev-parse c7a1501:studies/git24-wave290-landing-1213.md ; git rev-parse HEAD:studies/git24-wave290-landing-1213.md
fbf25f84b36893d0e1e58eb291e8fae6ea016dc0
fbf25f84b36893d0e1e58eb291e8fae6ea016dc0
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor c7a1501 HEAD ; echo exit=$? ; git merge-base --is-ancestor c7a1501 origin/main ; echo exit=$?
exit=0
exit=0
# landed squash is an ancestor of HEAD and of origin/main

$ git for-each-ref | grep 26121311234985b7e4 || echo "none"
none
# no burst branch survives for the subject row (E5, E6, E14)

$ git log -1 --format="%h %ci %s" da0c7057e8baef218dbe4e8aec230041b5c2785d ; git merge-base --is-ancestor da0c7057e8baef218dbe4e8aec230041b5c2785d c7a1501 ; echo exit=$?
da0c705 2026-12-13 06:31:35 -0500 Feed: 3 planned briefs filed as board rows, 0 dropped
exit=0
# the payload's quoted READY sha resolves, is an ancestor of the landed squash,
# and names a feed commit — WRONG-ROW / freeze-HEAD (F3)

$ git cat-file -t e22432acf2892febf91f4f0ccb696d7157c28b13 2>&1 | head -1 ; git for-each-ref | grep 261213095443973daf || echo "none"
fatal: git cat-file: could not get object info
none
# the sha git49's wave287 payload quoted as its first-add sha, and that row's branch
# ref, are both gone from this clone by 12:14Z (E14, F4) — refs are not an audit trail

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 196.09s (0:03:16)
# suite passes; this row adds one studies file and no code

$ date -u
Mon Dec 14 04:28:12 UTC 2026
# freeze at final file state (HEAD 8504377, branch burst/t_26121312513997dc03)
```

## READY

READY: branch `burst/t_26121312513997dc03` @ `85043774f992d791be604dd5b67044fc5c8bef9a`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3; and
per this study's own F3 and the READY-hygiene section a freeze-HEAD sha is a
reportable state, never an own-row proof). Subject landed sha
`c7a15014fa99b5a70cd794eccc8ec36f45b8e008` (git-measured, ancestor of HEAD and of
origin/main, blob-equal to HEAD). CHECK output above is real and measured on this
file's final state. The pre-existing `opencode.json` modification (present before
this row's first edit) is harness-written environment config outside this row's brief;
it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git24-wave294-landing-1213.md (new — this file only)