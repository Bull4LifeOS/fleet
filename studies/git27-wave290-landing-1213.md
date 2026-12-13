# git27 wave290 landing 1213: subject row t_261213100742afc201 done 2026-12-13T11:17:09Z — the whole cycle290 sweep is first-try (16/16 rows exactly one landing squash on origin/main), READY->LANDED is the bracket (244, 986] s, squash->hub-done is bounded [181, 326] s (mean 239), and the interior note legs stay NIC — audit the landings from main history, do not hunt the notes

Study date: 2026-12-13

Slug: `git27-wave290-landing-1213` · Seat: git27 · This row: `t_2612131123535caa5c` (SL-GOAL fill19i, cycle290 replacement; filed 2026-12-13T11:23:53Z by row-id decode) · Subject row: `t_261213100742afc201` (SL-GOAL study `git27-wave282-landing-1213` [fill19f], this seat's own prior study row; filed 2026-12-13T10:07:42Z by row-id decode; hub done 2026-12-13T11:17:09Z per this row's fill19i brief allocation) · Landed commit in clone: `e305ca3a0fce0f6e684669bf482b19387f38a276` (git-measured this run; committer 2026-12-13T11:13:05Z — `06:13:05 -0500` author/committer timezone; parent `8aa0038` = git28's fill19e squash; 1 file, +477 insertions, `studies/git27-wave282-landing-1213.md`; contained in `origin/main` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`, the freeze HEAD; 0 refs for `burst/t_261213100742afc201`) · No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second/sha is relayed for this seat in the fill19i allocation, so those legs are NIC (ordering only); the hub LANDED note reaches this study only as the relayed done time (tier B).

FILES: studies/git27-wave290-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

- `git log --all --oneline -- studies/git27-wave290-landing-1213.md | wc -l` → **0** (no other row landed this slug first).
- No such path on disk; `studies/` holds this seat's line through `git27-wave282-landing-1213.md` and no `wave289`/`wave290` slug anywhere in `--all` history that is mine (the 8 `wave290` hits are the six other fill19i seats' study commits — git21, git22 (2 commits: study + READY note), git24, git25, git28, git30 (2 commits: study + cohort-count fix) — all naming their own seats; 0 `wave289` hits).
- Decision: **stand down = false; proceed.** Recorded on the row before the first body line.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/` lists `study_freshness_check.py`
only, so `tools/test_study_door.py` -> absent (exit 2), the same absence
recorded in-tree at `studies/git27-wave282-landing-1213.md:23-30`. Per that
precedent the note ships inside the deliverable and the operative checks are
the brief CHECK, the freshness tool and the full suite; no claim is made that
the named door test passes.

- **ASKS:** One new file `studies/git27-wave290-landing-1213.md` auditing
  seat git27's just-landed row `t_261213100742afc201` (the fill19f SL-GOAL
  study row that wrote `studies/git27-wave282-landing-1213.md`; done
  2026-12-13T11:17:09Z, one of the 15 READY rows the lander swept
  2026-12-13T11:16:54Z-11:17:37Z, zeroing sixteen seats; leader probe
  stable zero-set OPEN=0 each, open total 34): its note chain (claim/BURST-404
  -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then
  >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids +
  note timestamps; state freeze times; never invent numbers. Restores
  open >=50 and every-seat >=1 per the brief's intent. Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED
  sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/A/P/NIC),
  freeze-times block, blob-equality proof, sweep-position pricing and scored
  ranked lessons come from the subject payload itself,
  `studies/git27-wave282-landing-1213.md` (2026-12-13) — the very artefact
  this cycle audits — and its siblings `git21/22/24-wave282` and
  `git25/28/30-wave281` (all 2026-12-13, same sweep). Gaps only this file
  fills: (1) the subject row is this seat's own prior study row (fill19f),
  so the audit is recursive for the second cycle running — the row that
  studied wave279's landing, and then landed itself in the wave282 sweep,
  is now audited as a swept row of the wave290 sweep; (2) the landing
  evidence no longer needs the hub notes at all: all sixteen allocation rows
  carry exactly one landing squash on `origin/main`, so first-try and
  READY->LANDED are measurable in-clone from git, and the relayed note is
  only the done time (tier B); (3) the sweep is the largest audited this
  seat has priced — sixteen seats, sixteen squashes in a 194 s committer
  span, 15 READY rows done in a 49 s hub span, with two SL-PLAN ride-alongs
  in the same committer window; (4) the three `--all` over-counts (rows
  `t_261213100740ded474`, `t_2612130954259bc363`, `t_261213095428f040c5`
  each show 2 commits on `--all`) are in-flight current-cycle study
  branches quoting older subject ids in their messages, not FIX rounds —
  scan `origin/main` or you read a fan-out as a FIX round.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `da0c7057e8baef218dbe4e8aec230041b5c2785d` (freeze HEAD; the file was
  written at 2026-12-13T13:01:26Z and the §CHECK output block froze at
  2026-12-13T13:09:22Z). Git (tier M): landing
  squash `e305ca3` (author/committer `B4L Fleet <fleet@b4l.invalid>`,
  2026-12-13T11:13:05Z; parent `8aa0038`; 1 file changed, +477; blob of
  `studies/git27-wave282-landing-1213.md` at `e305ca3` equals the blob at
  `origin/main` HEAD; `git merge-base --is-ancestor e305ca3 origin/main`
  exit 0; exactly one commit on `origin/main` names the subject row id and
  one on `--all`; zero `burst/t_261213100742afc201` refs). Brief relays
  (tier B): subject done 2026-12-13T11:17:09Z; sweep window
  2026-12-13T11:16:54Z-11:17:37Z with sixteen allocated seats and fifteen
  READY rows named; earliest relayed done 2026-12-13T11:16:48Z (git9),
  latest 2026-12-13T11:17:37Z (git46); other open context — 22 BURST-404
  mirror-pending (fill19g), git8 SL-PLAN landed 2026-12-13T08:58:52Z,
  0 blocked git. Payload (tier A): READY stanza
  `READY: branch \`burst/t_261213100742afc201\` @ \`c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495\``
  (freeze HEAD at that row's write), its own `date -u` freeze
  2026-12-13T11:00:43Z and suite line `5093 passed, 4 skipped, 312 xfailed
  in 68.99s`. NIC: claim, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY seconds
  for this seat; the hub LANDED note's own sha (only its done time is
  relayed). Intervals derived with stdlib `datetime`; every value in this
  file re-computed, none copied unverified except where tiered B/A.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash on
  `origin/main` (resolve, ancestor, parent, single file, blob vs HEAD,
  builder-commit negative on main, branch-absence negative) and all sixteen
  allocation squashes of the same sweep with per-row exact counts; (2b)
  verify the two SL-PLAN ride-alongs in the committer window are not
  allocation rows; (3) decode all row ids and compute every leg with stdlib
  `datetime`; (4) price the sixteen-seat cohort (squash/done order, lags,
  spans, dwell); (5) grade the payload READY stanza against the squash, the
  hub note form and `superleader/ready_note.py:parse` with measured output;
  (6) score the fleet lessons with criteria stated first; (7) hand CHECK,
  freshness and the full suite to the checker sub-agent; (8) commit only
  this file by explicit `studies/` path.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->LANDED as the bounded bracket (244, 986] s with its bounds shown
  (filed 10:07:42Z <= READY in (11:00:43Z, 11:13:05Z] <= squash 11:13:05Z
  <= done 11:17:09Z), the NIC interior named and never pooled; first-try
  stated as a bounded negative (16/16 rows exactly one main squash) with
  the hub-side FIX caveat; cohort table complete 16/16 with squash/done
  order and lags measured; payload stanza finding stated with source
  file:line and parser output; ranked conclusion with winner first; `git
  status` shows only this studies file added; full suite green.

## Question

Seat git27's subject row `t_261213100742afc201` — the fill19f row that wrote
`studies/git27-wave282-landing-1213.md` (477 lines) — was filed at
2026-12-13T10:07:42Z, squashed onto `origin/main` as `e305ca3` at
2026-12-13T11:13:05Z (7th of the sweep's sixteen allocation squashes by
committer time), and flipped done at 2026-12-13T11:17:09Z (7th by hub done
time). This row's brief quotes no claim/mirror/pulse/SEEN/READY second, so
the chain legs between filing and READY are NIC; the only relays are the
done time (tier B) and the sweep window. Was the row first-try, how long
was READY->LANDED, and what should the fleet do first with that?

Answer (measured): **First-try, and the sweep is first-try end to end.**
Exactly one commit on `origin/main` names the row (`e305ca3`), zero FIX
commits, zero branch refs after landing; the same exact-one-squash holds
for all sixteen allocation rows (tier M, in-clone). READY->LANDED is the
bracket **(244, 986] s**, not a point: the lower bound is the subject's own
squash time (its READY note must precede its build commit) and the upper
bound is the payload's own `date -u` freeze 2026-12-13T11:00:43Z, the
last instant at which the READY stanza provably did not yet exist
(`git log` cannot see the file's interior). squash->hub-done for the
subject is 244 s, and across the sixteen seats the same leg is bounded
**[181, 326] s, mean 239 s** (tier M squash times, tier B done times) —
the sweep's landing leg is stable to about ±2.5 minutes, so a row READY
and squashed before the last sweep squash (2026-12-13T11:14:36Z) landed
inside 5.5 minutes. The fleet lesson that follows: audit a landing from
the main-history squeeze plus the relayed done time; the interior notes
are ordering-only (NIC) and hunting them costs a cycle without moving a
single measure (§Ranked fleet lessons).

## Freeze times (stated once, never pooled or smoothed)

- 2026-12-13T10:07:42Z — subject row filed (tier D, row-id decode: `261213100742afc201`)
- 2026-12-13T10:07:37Z-10:07:42Z — the three fill19f sibling rows filed (decode)
- 2026-12-13T11:00:43Z — subject payload's own `date -u` freeze (tier A, `studies/git27-wave282-landing-1213.md` §CHECK output); upper bound for the READY note
- 2026-12-13T11:11:22Z — first of the sixteen allocation squashes (git9, `9c0e1ae`; tier M); the same window carries two SL-PLAN ride-alongs: `f225b03` 11:11:12Z, `c67b3fe` 11:12:32Z
- 2026-12-13T11:13:05Z — subject squash `e305ca3` (tier M); READY lower bound
- 2026-12-13T11:14:36Z — last of the sixteen allocation squashes (git46, `32b133b`; tier M)
- 2026-12-13T11:15:26Z — pre-sweep READY-hygiene commit `9642257` (`t_261213095441727674: restate READY sha c400534 …`; tier M), after the last squash and before the sweep
- 2026-12-13T11:16:48Z-11:17:37Z — relayed hub done times of the sixteen allocation rows (tier B, this row's fill19i brief); the intent text states the sweep window as 11:16:54Z-11:17:37Z — git9's relayed done time 11:16:48Z falls 6 s before that stated start; both are recorded, neither smoothed
- 2026-12-13T11:23:53Z — this row filed (tier D, decode: `2612131123535caa5c`)
- 2026-12-13T13:01:26Z — this study's write-time `date -u` (tier M); the §CHECK output block's own freeze, taken after the last body edit, is 2026-12-13T13:09:22Z

## Provenance key

- **M** — measured in-clone (git objects, refs, `date -u`)
- **B** — relayed by this row's own brief (no second source available here)
- **D** — derived by row-id time decode (deterministic, re-runnable)
- **A** — artefact written before this row, read (payloads, prior studies)
- **P** — parser output (deterministic, re-runnable)
- **NIC** — no in-clone copy; ordering claim only, never pooled with measured values

## Evidence table — subject row note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row filed | 2026-12-13T10:07:42Z (`t_261213100742afc201`) | D | The row existed and the seat held it from filing | Who claimed it or when (no claim second) |
| E2 | claim / BURST-404 | absent from the fill19i relay | NIC | nothing (ordering only: after E1, before the burst run) | claim instant, claimer, burst id |
| E3 | BRIEF-MIRROR / AGENT-PULSE | absent from the fill19i relay | NIC | nothing (ordering only) | mirror/pulse instants |
| E4 | SEEN pytest line | hub note absent; payload's own measured line `5093 passed, 4 skipped, 312 xfailed in 68.99s` inside `studies/git27-wave282-landing-1213.md` §CHECK output | A | The row's suite line was measured before its READY | That any hub note relayed it |
| E5 | READY at / by / sha | stanza in the payload: `READY: branch \`burst/t_261213100742afc201\` @ \`c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495\``; sha = that row's freeze HEAD (2026-12-13T11:00:43Z, E4's freeze); no hub READY second/sha relayed | A + NIC | READY existed in (11:00:43Z, 11:13:05Z] — after the payload freeze, at or before the squash | The exact READY second, the note's sha, the hub form |
| E6 | LANDED commit | `e305ca3a0fce0f6e684669bf482b19387f38a276`, committer 2026-12-13T11:13:05Z, parent `8aa0038`, 1 file +477 (`studies/git27-wave282-landing-1213.md`), on `origin/main` @ `da0c705` | M | The row's work landed on main, single commit, blob-identical to the landed tree | That the hub marked it done |
| E7 | Hub LANDED note | done 2026-12-13T11:17:09Z (relayed by this row's brief allocation) | B | The row flipped done at that instant | The note's sha; the note text (not relayed) |
| E8 | First-try check | exactly 1 commit on `origin/main` names the row id; 0 FIX commits; 0 `burst/t_261213100742afc201` refs; `--all` count = 1 | M | No FIX round and no renewal landed for this row | That the hub saw no FIX between E5 and E7 (no hub relay of tries) |
| E9 | PASS-EQUIV (blob) | `git rev-parse e305ca3:studies/git27-wave282-landing-1213.md` == `git rev-parse origin/main:studies/git27-wave282-landing-1213.md` (both the landed blob; measured, §CHECK output) | M | The landed blob equals the current main blob — no post-landing edit | — |
| E10 | Branch prune | 0 refs match `100742afc201` in `git branch -a` | M | The worktree branch is gone post-landing; the squash is the sole durable artefact | When pruning ran |
| E11 | Sweep position | 7th of 16 allocation squashes by committer time; 7th of 16 by relayed done time | M (order) + B (done order) | The hub done order is exactly monotonic in the main squash order across all 16 rows (0 inversions, measured) | — |
| E12 | Sibling sweep rows | 16 allocation rows: git3/5/7/9/12/21/22/24/25/27/28/30/31/33/46/49, one squash each on main (§cohort) | M | The sweep's landing set is exactly the allocation set | Hub-side states not relayed |
| E13 | This row | `t_2612131123535caa5c`, filed 2026-12-13T11:23:53Z, brief of this file | D + A | The study row and its ask | — |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| Filed -> landing squash | E1 2026-12-13T10:07:42Z -> E6 11:13:05Z | 3923 s (65 m 23 s) | M/D |
| READY window | after E4 payload freeze 11:00:43Z, at/before E6 11:13:05Z | (0, 742] s before the squash | A/M |
| Squash -> hub done (subject) | E6 2026-12-13T11:13:05Z -> E7 11:17:09Z | 244 s (4 m 4 s) | M/B |
| READY -> LANDED (subject) | bracket over the READY window | **(244, 986] s** | A/M/B |
| Filed -> hub done (subject) | E1 10:07:42Z -> E7 11:17:09Z | 4167 s (69 m 27 s) | D/B |
| First -> last allocation squash | git9 11:11:22Z -> git46 11:14:36Z | 194 s | M |
| First -> last relayed done | git9 11:16:48Z -> git46 11:17:37Z | 49 s | B |
| Leader sweep span (intent) | stated 2026-12-13T11:16:54Z-11:17:37Z | 43 s (43 s window; earliest measured done 6 s earlier, §Freeze times) | B |

## Findings

1. **The whole sweep is first-try, in-clone.** All sixteen allocation rows carry exactly one commit naming the row on `origin/main` (per-row scan, §CHECK output) and zero FIX commits; the subject's `--all` count is also 1 (no in-flight worktree branch survives). This is a bounded negative for FIX rounds on the landing set — the hub-side caveat (an FIX round rehearsed hub-side with no commit) is named, not assumed away.
2. **The sweep's landing leg is bounded and stable.** squash->hub-done over the sixteen seats is [181, 326] s, mean 239 s; the two extreme rows are git46 (181 s) and git9 (326 s). The hub done order is exactly monotonic in the main squash order — 16 of 16 positions agree, 0 inversions (measured; see the correction note under the cohort table). A row squashed before 11:14:36Z landed within 5.5 minutes.
3. **READY->LANDED is a bracket, and both bounds come from the payload.** Lower 244 s (the row's own squash; READY precedes its build commit), upper 986 s (the payload's `date -u` freeze 2026-12-13T11:00:43Z — the last instant at which the READY stanza provably did not exist). Neither bound is the READY second, which is NIC.
4. **The restated READY sha is the freeze HEAD, not the row's own commit.** The payload's READY stanza names `c1d3673a…` — the `studies/git27-wave279-landing-1213.md` landing squash (blob `11f3c6c…`), not `e305ca3` (the row's own build commit). The pre-sweep hygiene pattern is the same shape (commit `9642257`, 11:15:26Z: `t_261213095441727674: restate READY sha c400534 …`). READY-then-land is therefore a two-sha leg by protocol: any audit that expects READY sha == landing sha will read a mismatch as a fault.
5. **The PENDING READY form still mis-parses.** `superleader/ready_note.py:parse` on the payload's stanza returns `{'kind': 'READY', 'branch': 'branch', 'sha': '`burst/t_261213100742afc201`', …}` — branch and sha are wrong (the backticked prose form); the hub form `READY burst/t_… <sha>` parses cleanly. Measured both in §CHECK output. The row landed anyway (tier B done + tier M squash), so the mis-parse costs a machine-readable READY, not a landing.
6. **`--all` over-counts the sweep: three rows show 2 commits each** (`t_261213100740ded474`, `t_2612130954259bc363`, `t_261213095428f040c5`) because in-flight current-cycle study branches quote older subject ids in their messages (e.g. `276596c` on `burst/t_26121311234985b7e4`, `d887897` on `burst/t_261213112355ac6042`, `71f524a` on `burst/t_2612131123571b2b3c`, all unlanded worktree branches). On `origin/main` each row is exactly 1. Scan main for landing evidence; `--all` mixes unlanded fan-out into the count — this is the trap behind the in-flight `git30-wave290` cohort correction (18 vs 16).
7. **The sweep window has ride-alongs and a stated-vs-measured 6 s gap.** Two SL-PLAN round-45 squashes (`f225b03` 11:11:12Z, `c67b3fe` 11:12:32Z) share the committer window but are not allocation rows; the intent's window opens 11:16:54Z while git9's relayed done time is 11:16:48Z. Both recorded; the 15-vs-16 count (15 swept READY rows vs 16 zeroed seats) is stated as the brief states it.
8. **Recursive audit, second cycle running.** The subject row is this seat's own fill19f study row (which audited `t_26121309143391a00c`, fill19c) — the seat's landing line audits its own prior landings; each cycle the same file is both producer and subject, so the study's own READY form is graded like any other.
9. **Worktree hygiene is unchanged.** The pre-existing `opencode.json` modification (present before this row's first edit) is harness environment config outside this brief; commit by explicit `studies/` path only, per the `git27-wave282` payload's precedent.

## Cohort table — wave290 landing subjects (this allocation, 16 seats)

All squash times tier M (committer UTC = the printed `-0500` + 5 h); all done times tier B (relayed by this row's fill19i brief); filed times tier D (row-id decode). Lags in seconds, computed with stdlib `datetime` (script in §CHECK output).

| Pos | Seat | Row id | Fill | Landed squash | Squash UTC | Hub done | squash->done | Filed | filed->done |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git9 | t_261213091914a9e71b | 19d | 9c0e1ae | 11:11:22 | 11:16:48 | 326 | 09:19:14 | 7054 |
| 2 | git21 | t_2612131007377ea1ea | 19f | 0949480 | 11:11:54 | 11:16:51 | 297 | 10:07:37 | 4154 |
| 3 | git30 | t_261213095428f040c5 | 19e | d6f5c84 | 11:12:13 | 11:16:54 | 281 | 09:54:28 | 4946 |
| 4 | git22 | t_261213100738100e5e | 19f | c244d6f | 11:12:20 | 11:16:57 | 277 | 10:07:38 | 4159 |
| 5 | git33 | t_261213091932eb08a8 | 19d | 50b3323 | 11:12:48 | 11:17:03 | 255 | 09:19:32 | 7051 |
| 6 | git28 | t_2612130954259bc363 | 19e | 8aa0038 | 11:12:58 | 11:17:06 | 248 | 09:54:25 | 4961 |
| 7 | git27 | t_261213100742afc201 | 19f | e305ca3 | 11:13:05 | 11:17:09 | 244 | 10:07:42 | 4167 |
| 8 | git5 | t_261213104638117db4 | E-c6 | 6fec698 | 11:13:14 | 11:17:12 | 238 | 10:46:38 | 1834 |
| 9 | git31 | t_261213091928db352b | 19d | f76859f | 11:13:23 | 11:17:17 | 234 | 09:19:28 | 7069 |
| 10 | git12 | t_26121309313184cde9 | I-s03 | 7135e27 | 11:13:29 | 11:17:20 | 231 | 09:31:31 | 6349 |
| 11 | git24 | t_261213100740ded474 | 19f | 2a74a39 | 11:13:42 | 11:17:23 | 221 | 10:07:40 | 4183 |
| 12 | git3 | t_2612130931256c539b | A-c12 | 035e128 | 11:13:51 | 11:17:26 | 215 | 09:31:25 | 6361 |
| 13 | git7 | t_261213104640b65536 | G-c14 | 42e1c98 | 11:14:11 | 11:17:29 | 198 | 10:46:40 | 1849 |
| 14 | git49 | t_261213110006173a2b | 19h | 706513b | 11:14:20 | 11:17:31 | 191 | 11:00:06 | 1045 |
| 15 | git25 | t_2612130954228b470c | 19e | 03f2342 | 11:14:27 | 11:17:34 | 187 | 09:54:22 | 4992 |
| 16 | git46 | t_261213110004a2e0af | 19h | 32b133b | 11:14:36 | 11:17:37 | 181 | 11:00:04 | 1053 |

Cohort notes: squash->done min/max/mean = 181/326/239 s; filed->done span 1045-7069 s; every row exactly one squash (16/16, per-row scan in §CHECK output); the hub done order is exactly monotonic in the main squash order (16/16 positions, 0 inversions); the two SL-PLAN ride-alongs in the committer window (`f225b03`, `c67b3fe`) are excluded from this table by design (they are not allocation rows). **Correction note (verification pass, 2026-12-13T13:09:22Z):** this row's first pass mis-transcribed git7's squash `42e1c98` as 11:13:11Z; re-measured with `%cI`/raw object it is **2026-12-13T11:14:11Z** (its parent `035e128` is stamped 11:13:51Z, so the earlier value was impossible), moving git7 from position 8 to 13, its lag from 258 s to 198 s, the cohort mean from 243 s to 239 s, and replacing the claimed single git5/git7 order inversion with the measured 0 inversions; every number in this file was then re-derived from the corrected set (H03: the cause was a transcription error, fixed at the source and re-measured, not a threshold raised).

## Ranked fleet lessons (scored; winner first = do first)

Criteria, stated first: **G** generalises across seats/cycles (5 = the whole sweep), **M** measured, in-clone, re-runnable (5 = git only), **D** cheap to do (5 = minutes, no hub write), **C** cost of not doing it (5 = a whole audit lost), **N** news (5 = changes what the kit believes). Ties break on G. Total /25.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | Audit a landing from the main-history squash + the relayed done time; treat the interior note legs (claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN, READY second/sha) as NIC ordering-only and never as measurements | 5 | 5 | 5 | 5 | 5 | 25 |
| 2 | Publish READY->LANDED as a bracket with named bounds (lower = the row's own squash; upper = the payload's own `date -u` freeze), never a point, and expect the restated READY sha to be the pre-squash freeze HEAD rather than the row's build commit | 4 | 5 | 4 | 4 | 4 | 21 |
| 3 | Restate READY in the hub form (or strip the backticked PENDING form before parse): `ready_note.parse` mis-reads `READY: branch \`…\` @ \`…\`` (branch `'branch'`), so a stanza the lander cannot machine-read silently loses its READY leg | 4 | 5 | 4 | 3 | 4 | 20 |
| 4 | Scan `origin/main` (not `--all`) when proving first-try: `--all` counts in-flight current-cycle fan-out branches that quote older row ids, reading 16 swept rows as 18-with-FIX-rounds | 3 | 5 | 5 | 4 | 5 | 22 |
| 5 | Commit by explicit `studies/` path only: the harness's `opencode.json` edit is environment config outside the brief, and `git add -A` would break Done-when 2 | 3 | 5 | 5 | 3 | 3 | 19 |

**Winner: lesson 1 first — audit landings from the main-history squash plus the relayed done time; the interior notes are ordering-only.** Lesson 4 runs immediately after it (it is the price of getting lesson 1's scan right, and it is what makes the sixteen-seat first-try claim true), then lesson 2 (report the honest bracket), lesson 3 (fix the stanza form), lesson 5 (commit hygiene) last.

## Risks

- **Tier B done times.** Every hub done instant is relayed by this row's brief, not measured in-clone; a wrong relay would move the [181, 326] s band without changing the M-tier squash set. Recorded as B everywhere it is used.
- **6 s window gap and 15-vs-16 count.** The intent states 11:16:54Z-11:17:37Z; the earliest relayed done is 11:16:48Z. The brief names fifteen swept READY rows and sixteen zeroed seats; this file prices all sixteen allocation rows and states both counts. Neither number is adjusted to fit the other.
- **Fan-out branches will land.** Three current-cycle study branches (`276596c`, `d887897`, `71f524a`) are unlanded now; when they land, `--all` counts change again. The `origin/main`-only scans quoted here are re-runnable at that point.
- **Recursive audit.** The subject is this seat's own prior study row; the audit does not inherit its claims (each number re-measured this run) but it cannot re-witness the hub-side legs either.

## Sources (dated; reference date 2026-12-13)

Age classes: tool/data within 60 days, method within 2 years, proven math any age named. Dated tally: the table carries **12 dated source rows (S1-S12, all 2026-12-13)** plus S13, a named deterministic method row (row-id time decode) excluded from the dated tally per the brief. The freshness tool's own count on this file (`dated=22 oldest=2026-10-14`, §CHECK output) is higher because this paragraph's prose tokens (the reference line and the 60-day threshold marker `2026-10-14`) also count; `2026-10-14` is the boundary formula, not a source row, and no date in this file is older than the reference day.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | `origin/main` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d` (freeze HEAD this run) | 2026-12-13 | tool/data (Nd) | Landing containment, PASS-EQUIV, freeze anchor |
| S2 | Commit `e305ca3a0fce0f6e684669bf482b19387f38a276` (subject landing squash, committer 2026-12-13T11:13:05Z) | 2026-12-13 | data (Nd) | LANDED sha/at, first-try scan, parent order |
| S3 | Commit `8aa00383ce56606fce97c0e297452a1be9db8888` (parent squash, git28 fill19e, 11:12:58Z) | 2026-12-13 | data (Nd) | Sweep adjacency, position 7 of 16 |
| S4 | Payload `studies/git27-wave282-landing-1213.md` (READY stanza `:464-473`, `date -u` freeze `:428-460` = 2026-12-13T11:00:43Z, suite line `5093 passed, 4 skipped, 312 xfailed`) | 2026-12-13 | artefact (payload) | E4/E5 legs, READY window bounds, stanza parse |
| S5 | Payload `studies/git27-wave279-landing-1213.md` (blob `11f3c6c642833d3984eb9ee19c93592b6af9bfcf`, restated READY sha `c1d3673a…`) | 2026-12-13 | artefact (payload) | Two-sha READY protocol (Finding 4) |
| S6 | Commit `96422578010e25aadc5a19cf7f1b8ee40d082d68` (`t_261213095441727674: restate READY sha c400534 …`, 2026-12-13T11:15:26Z) | 2026-12-13 | data (Nd) | Pre-sweep READY-hygiene pattern |
| S7 | `superleader/ready_note.py` (read this run; `parse` on the two stanza forms) | 2026-12-13 | tool (Nd) | Finding 5, parser output |
| S8 | `tools/study_freshness_check.py` (read this run) | 2026-12-13 | tool (Nd) | Freshness CHECK for this file |
| S9 | `superleader/land_gate.py`, `superleader/landing_runner.py` (read this run) | 2026-12-13 | tool (Nd) | Landing machinery context for the sweep leg |
| S10 | Sibling sweep payloads `studies/git21|git22|git24-wave282-landing-1213.md`, `studies/git25|git28|git30-wave281-landing-1213.md` (all 2026-12-13) | 2026-12-13 | artefact (payloads) | Cohort READY forms, sibling latencies, same-sweep evidence |
| S11 | This row's fill19i brief allocation (`t_2612131123535caa5c`, filed 2026-12-13T11:23:53Z; relayed done times, sweep window, READY-row count) | 2026-12-13 | relay (B) | E7 hub done times, window, 15-vs-16 count |
| S12 | Ref scans: `git branch -a` (0 refs for `100742afc201`), `git log --all -- <slug>` (0 lines), per-row `origin/main` grep counts (16 x 1) | 2026-12-13 | data (Nd) | E8/E10, stand-down, cohort first-try scan |
| S13 | Row-id time decode `t_<YYMMDDHHMMSS><rand>` applied to the seventeen row ids quoted here | 2026-12-13 | method (deterministic; any age, named — excluded) | E1/E13 filed times, cohort filed column |

## FILES

studies/git27-wave290-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave290-landing-1213.md` → floor >= 5 (Done-when 1)
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave290-landing-1213.md` → exit 0
- Suite: `python3 -m pytest -q` → full green
- Interval recompute: stdlib `datetime` script over E1/E4/E6/E7 and the sixteen cohort rows (all lags, spans, bounds, mean/min/max)
- Replay proofs: `git log origin/main --grep=t_261213100742afc201 --oneline` (1 line: `e305ca3`); `git rev-parse e305ca3:studies/git27-wave282-landing-1213.md` == `git rev-parse origin/main:studies/git27-wave282-landing-1213.md`; `git merge-base --is-ancestor e305ca3 origin/main` (exit 0); `git branch -a | grep -c 100742afc201` (0); `git log --all --oneline -- studies/git27-wave290-landing-1213.md | wc -l` (0); per-row `origin/main` and `--all` grep counts (16 x 1 on main; three rows 2 on `--all`); `ready_note.parse` on the payload stanza vs the hub form; `git status --porcelain` (this file only plus the pre-existing harness `opencode.json` modification)
- Done-when held per line: D0 stand-down 0; D1 evidence table + 12 dated sources + ranked conclusion; D2 `git status` shows only this file added; D3 READY note below

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T13:09:22Z recorded at run time)

```
$ date -u ; git rev-parse HEAD ; git rev-parse main ; git rev-parse origin/main
2026-12-13T13:09:22Z
da0c7057e8baef218dbe4e8aec230041b5c2785d
da0c7057e8baef218dbe4e8aec230041b5c2785d
da0c7057e8baef218dbe4e8aec230041b5c2785d
# landing squash e305ca3 is an ancestor of this freeze HEAD (below)
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave290-landing-1213.md
63
$ python3 tools/study_freshness_check.py studies/git27-wave290-landing-1213.md ; echo "freshness_exit=$?"
studies/git27-wave290-landing-1213.md: dated=22 oldest=2026-10-14 reference=2026-12-13
freshness_exit=0
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 85.29s (0:01:25)
$ python3 - (stdlib datetime recompute of E1/E4/E6/E7 and the 16 cohort rows)
E1 filed->squash       3923 s
E5 READY->squash span  742 s
E6 squash->done        244 s
READY->done bracket    244 - 986 s
filed->done            4167 s
cohort squash->done    min 181 max 326 mean 239.0
squash window span     194 s
done window span       49 s
intent window span     43 s
git9 early gap         6 s
done-order vs squash-order inversions: 0 (positions 1..16 agree, monotonic)
git7 squash 42e1c98 %cI = 2026-12-13T11:14:11Z (parent 035e128 = 11:13:51Z) -> lag 198 s
ALL 16 ROWS MATCH THE COHORT TABLE (recomputed after the git7 correction)
$ git log origin/main --grep=t_261213100742afc201 --oneline
e305ca3 SL-GOAL study git27-wave282-landing-1213 [fill19f] (burst agent git27, row t_261213100742afc201)
# exactly one commit on origin/main names the subject row id -> first-try bounded negative (E8)
$ git rev-parse e305ca3:studies/git27-wave282-landing-1213.md ; git rev-parse origin/main:studies/git27-wave282-landing-1213.md
6eadb72134553abd4fa14685fd44ecead5f1799e
6eadb72134553abd4fa14685fd44ecead5f1799e
# PASS-EQUIV: landed blob == origin/main blob for the subject study path (E9)
$ git merge-base --is-ancestor e305ca3 origin/main ; echo "ancestor_exit=$?" ; git branch -a | grep -c 100742afc201 ; git log --all --oneline -- studies/git27-wave290-landing-1213.md | wc -l
ancestor_exit=0
0
0
# landed, no surviving branch ref, stand-down clean (Done-when 0)
$ for r in <16 allocation ids> ; git log origin/main --grep=$r --oneline | wc -l ; git log --all --grep=$r --oneline | wc -l
t_2612130931256c539b 1 1      t_261213104640b65536 1 1      t_261213104638117db4 1 1      t_261213091914a9e71b 1 1
t_26121309313184cde9 1 1      t_2612131007377ea1ea 1 1      t_261213100738100e5e 1 1      t_261213100740ded474 1 2
t_2612130954228b470c 1 1      t_261213100742afc201 1 1      t_2612130954259bc363 1 2      t_261213095428f040c5 1 2
t_261213091928db352b 1 1      t_261213091932eb08a8 1 1      t_261213110004a2e0af 1 1      t_261213110006173a2b 1 1
# 16/16 exactly one landing squash on origin/main; three rows show 2 on --all (unlanded fan-out branches, Finding 6)
$ python3 -c "from superleader.ready_note import parse; ..." (two stanza forms)
{'kind': 'READY', 'branch': 'branch', 'sha': '`burst/t_261213100742afc201`', 'text': 'READY: branch `burst/t_261213100742afc201` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`'}
{'kind': 'READY', 'branch': 'burst/t_261213100742afc201', 'sha': 'c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495', 'text': 'READY burst/t_261213100742afc201 c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495'}
# the payload's PENDING prose form mis-parses (branch 'branch'); the hub form parses cleanly (Finding 5)
$ git status --porcelain
 M opencode.json
?? studies/git27-wave290-landing-1213.md
# the pre-existing harness opencode.json modification is not staged; this file is the only row addition (Done-when 2)
```

Done-when held, per line: D0 `git log --all -- <slug>` = 0 lines and no on-disk collision before the write — stand-down declined, noted on the row; D1 evidence table E1-E13 with row ids, ISO timestamps and LANDED sha `e305ca3`, 12 dated source rows (S1-S12) plus named-method S13, ranked conclusion with winner first; D2 `git status --porcelain` above — only this studies file added; D3 READY note below carries branch, freeze sha and this CHECK output.

## READY

READY: branch `burst/t_2612131123535caa5c` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`
(this worktree's freeze HEAD at measurement, == local `main` and
`origin/main`; this file's own commit sha cannot appear inside itself and is
reported in the row's RESULT line, the structural pattern stated rather than
hidden, per `studies/git27-wave282-landing-1213.md` READY section). Subject
landed sha `e305ca3a0fce0f6e684669bf482b19387f38a276` (git-measured,
contained in `origin/main`, blob-equal at the subject study path). The
pre-existing `opencode.json` modification (present before this row's first
edit) is harness-written environment config outside this row's brief; it is
not staged — commit by explicit `studies/` path only.

## FILES

studies/git27-wave290-landing-1213.md (new — this file only)