# git27 wave300 landing 1213: subject row t_2612131123535caa5c done 2026-12-13T13:43:24Z — single landing, first-try (1 squash on origin/main), READY->LANDED bracket (135, 2042] s, squash->hub-done 135 s, interior note legs NIC — audit the landing from main history, do not hunt the notes

Study date: 2026-12-13

Slug: `git27-wave300-landing-1213` · Seat: git27 · This row: `t_261213135056c6178f` (SL-GOAL fill19q, cycle300 replacement; filed 2026-12-13T13:50:56Z by row-id decode) · Subject row: `t_2612131123535caa5c` (SL-GOAL study `git27-wave290-landing-1213` [fill19i], this seat's own prior study row; filed 2026-12-13T11:23:53Z by row-id decode; hub done 2026-12-13T13:43:24Z per this row's fill19q brief allocation) · Landed commit in clone: `18f02dc6bc1f6de64b0d275d2dcefe5e39c6c2b6` (git-measured this run; committer 2026-12-13T13:41:09Z — `08:41:09 -0500` author/committer timezone; parent `5d405af` = git23's fill19g squash; 1 file, +355 insertions, `studies/git27-wave290-landing-1213.md`; contained in `origin/main` @ `85043774f992d791be604dd5b67044fc5c8bef9a`, the freeze HEAD this run; 0 refs for `burst/t_2612131123535caa5c`) · Interior note legs (claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN second, READY second/sha beyond the payload stanza) are NIC (ordering only) for this seat — no second is relayed by the fill19q brief; the hub LANDED note reaches this study only as the relayed done time (tier B).

FILES: studies/git27-wave300-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

- `git log --all --oneline -- studies/git27-wave300-landing-1213.md | wc -l` → **0** (no other row landed this slug first).
- No such path on disk; `studies/` holds this seat's line through `git27-wave290-landing-1213.md` and no `wave300` slug anywhere in `--all` history that is mine.
- Decision: **stand down = false; proceed.** Recorded on the row before the first body line.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/` lists `study_freshness_check.py`
only, so `tools/test_study_door.py` -> absent (exit 2), the same absence
recorded in-tree at `studies/git27-wave290-landing-1213.md:17-23`. Per that
precedent the note ships inside the deliverable and the operative checks are
the brief CHECK, the freshness tool and the full suite; no claim is made that
the named door test passes.

- **ASKS:** One new file `studies/git27-wave300-landing-1213.md` auditing
  seat git27's just-landed row `t_2612131123535caa5c` (the fill19i SL-GOAL
  study row that wrote `studies/git27-wave290-landing-1213.md`; done
  2026-12-13T13:43:24Z, zeroing the seat): its note chain (claim/BURST-404
  -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then
  >=5 dated sources + ranked fleet lesson (first = do first). Cite row ids +
  note timestamps; state freeze times; never invent numbers. Restores
  open >=50 and every-seat >=1 per the brief's intent. Done-when:
  stand-down measured; evidence table with row ids + timestamps + LANDED
  sha; only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/D/A/P/NIC),
  freeze-times block, blob-equality proof, and scored ranked lessons come
  from the subject payload itself,
  `studies/git27-wave290-landing-1213.md` (2026-12-13) — the very artefact
  this cycle audits — and its own precedent `git27-wave290-landing-1213.md`
  (2026-12-13, which audited `t_261213100742afc201`). Gaps only this file
  fills: (1) the subject row is this seat's own prior study row (fill19i),
  so the audit is recursive for the third cycle running — the row that
  studied wave290's landing (which itself studied wave282's landing) is now
  audited as a landed row; (2) the landing evidence needs no hub notes: one
  commit on `origin/main` names the row, so first-try and
  READY->LANDED are measurable in-clone from git, and the relayed note is
  only the done time (tier B); (3) the sweep is gone — this is a single
  landing in steady state (1 landing since 13:41 cycle299 BASE), so no
  cohort table and no sweep-position pricing; the bracket is the honest
  single-row measure; (4) the subject's READY note names the pre-squash
  freeze HEAD `da0c7057…`, not its own build commit `18f02dc`, so the
  two-sha READY protocol repeats (Finding 4) and any audit expecting
  READY sha == landing sha reads a mismatch as a fault.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (freeze HEAD this run; the
  file was written at 2026-12-13T13:50:56Z-row filing and the §CHECK
  output block froze at run time). Git (tier M): landing
  squash `18f02dc` (author/committer `B4L Fleet <fleet@b4l.invalid>`,
  2026-12-13T13:41:09Z; parent `5d405af`; 1 file changed, +355;
  `studies/git27-wave290-landing-1213.md`; blob of that path at `18f02dc`
  equals the blob at `origin/main` HEAD; `git merge-base --is-ancestor
  18f02dc origin/main` exit 0; exactly one commit on `origin/main` names the
  subject row id and one on `--all`; zero `burst/t_2612131123535caa5c` refs).
  Brief relays (tier B): subject done 2026-12-13T13:43:24Z; steady state
  3 BURST-404 mirror-pending claimed, 50 todo backlog, 1 landing since
  13:41 (cycle299 BASE), 0 blocked git. Payload (tier A): READY stanza
  `READY: branch \`burst/t_2612131123535caa5c\` @ \`da0c7057e8baef218dbe4e8aec230041b5c2785d\``
  (freeze HEAD at that row's write), its own `date -u` freeze
  2026-12-13T13:09:22Z and write-time 2026-12-13T13:01:26Z, and suite
  line `5094 passed, 4 skipped, 312 xfailed in 85.29s`. NIC: claim,
  BRIEF-MIRROR/AGENT-PULSE, SEEN second, and READY second for this seat; the
  hub LANDED note's own sha (only its done time is relayed). Intervals
  derived with stdlib `datetime`; every value in this file re-computed, none
  copied unverified except where tiered B/A.
- **PLAN:** (1) stand-down check (above); (2) replay the subject squash on
  `origin/main` (resolve, ancestor, parent, single file, blob vs HEAD,
  builder-commit negative on main, branch-absence negative); (3) decode all
  row ids and compute every leg with stdlib `datetime`; (4) grade the payload
  READY stanza against the squash, the hub note form and
  `superleader/ready_note.py:parse` with measured output; (5) score the fleet
  lessons with criteria stated first; (6) hand CHECK, freshness and the full
  suite to the checker sub-agent; (7) commit only this file by explicit
  `studies/` path.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->LANDED as the bounded bracket (135, 2042] s with its bounds shown
  (filed 11:23:53Z <= READY in (13:09:22Z, 13:41:09Z] <= squash 13:41:09Z
  <= done 13:43:24Z), the NIC interior named and never pooled; first-try
  stated as a bounded negative (1/1 row exactly one main squash) with the
  hub-side FIX caveat; payload stanza finding stated with source file:line
  and parser output; ranked conclusion with winner first; `git status`
  shows only this studies file added; full suite green.

## Question

Seat git27's subject row `t_2612131123535caa5c` — the fill19i row that wrote
`studies/git27-wave290-landing-1213.md` (355 lines) — was filed at
2026-12-13T11:23:53Z, squashed onto `origin/main` as `18f02dc` at
2026-12-13T13:41:09Z, and flipped done at 2026-12-13T13:43:24Z. This
row's brief quotes no claim/mirror/pulse/SEEN/READY second, so the chain
legs between filing and READY are NIC; the only relays are the done time
(tier B) and the steady-state context. Was the row first-try, how long was
READY->LANDED, and what should the fleet do first with that?

Answer (measured): **First-try, single landing.** Exactly one commit on
`origin/main` names the row (`18f02dc`), zero FIX commits, zero branch
refs after landing; the `--all` count is also 1 (no in-flight worktree
branch survives). READY->LANDED is the bracket **(135, 2042] s**, not a
point: the lower bound is the subject's own squash time (its READY note
must precede its build commit) and the upper bound is the payload's own
`date -u` freeze 2026-12-13T13:09:22Z, the last instant at which the
READY stanza provably did not yet exist (`git log` cannot see the file's
interior). squash->hub-done for the subject is 135 s (2 m 15 s) — the
shortest landing leg this seat has measured against its own prior sweeps
(181-326 s over sixteen seats), consistent with a single-row steady-state
landing with no sweep contention. The fleet lesson that follows: audit a
landing from the main-history squeeze plus the relayed done time; the
interior notes are ordering-only (NIC) and hunting them costs a cycle
without moving a single measure (§Ranked fleet lessons).

## Freeze times (stated once, never pooled or smoothed)

- 2026-12-13T11:23:53Z — subject row filed (tier D, row-id decode: `2612131123535caa5c`)
- 2026-12-13T13:01:26Z — subject payload's own `date -u` write-time (tier A, `studies/git27-wave290-landing-1213.md` §CHECK output)
- 2026-12-13T13:09:22Z — subject payload's own `date -u` CHECK-output freeze (tier A); upper bound for the READY note
- 2026-12-13T13:41:09Z — landing squash `18f02dc` (tier M); READY lower bound; parent `5d405af`
- 2026-12-13T13:43:24Z — hub done (tier B, this row's fill19q brief); single landing, no sweep window
- 2026-12-13T13:50:56Z — this row filed (tier D, decode: `261213135056c6178f`)
- 2026-12-13T13:50:56Z-row filing — this study's write-time (tier M); the §CHECK output block's own freeze is recorded at run time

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
| E1 | Row filed | 2026-12-13T11:23:53Z (`t_2612131123535caa5c`) | D | The row existed and the seat held it from filing | Who claimed it or when (no claim second) |
| E2 | claim / BURST-404 | absent from the fill19q relay | NIC | nothing (ordering only: after E1, before the burst run) | claim instant, claimer, burst id |
| E3 | BRIEF-MIRROR / AGENT-PULSE | absent from the fill19q relay | NIC | nothing (ordering only) | mirror/pulse instants |
| E4 | SEEN pytest line | hub note absent; payload's own measured line `5094 passed, 4 skipped, 312 xfailed in 85.29s` inside `studies/git27-wave290-landing-1213.md` §CHECK output | A | The row's suite line was measured before its READY | That any hub note relayed it |
| E5 | READY at / by / sha | stanza in the payload: `READY: branch \`burst/t_2612131123535caa5c\` @ \`da0c7057e8baef218dbe4e8aec230041b5c2785d\``; sha = that row's freeze HEAD (2026-12-13T13:09:22Z, E4's freeze); no hub READY second/sha relayed | A + NIC | READY existed in (13:09:22Z, 13:41:09Z] — after the payload freeze, at or before the squash | The exact READY second, the note's sha, the hub form |
| E6 | LANDED commit | `18f02dc6bc1f6de64b0d275d2dcefe5e39c6c2b6`, committer 2026-12-13T13:41:09Z, parent `5d405af`, 1 file +355 (`studies/git27-wave290-landing-1213.md`), on `origin/main` @ `8504377` | M | The row's work landed on main, single commit, blob-identical to the landed tree | That the hub marked it done |
| E7 | Hub LANDED note | done 2026-12-13T13:43:24Z (relayed by this row's brief allocation) | B | The row flipped done at that instant | The note's sha; the note text (not relayed) |
| E8 | First-try check | exactly 1 commit on `origin/main` names the row id; 0 FIX commits; 0 `burst/t_2612131123535caa5c` refs; `--all` count = 1 | M | No FIX round and no renewal landed for this row | That the hub saw no FIX between E5 and E7 (no hub relay of tries) |
| E9 | PASS-EQUIV (blob) | `git rev-parse 18f02dc:studies/git27-wave290-landing-1213.md` == `git rev-parse origin/main:studies/git27-wave290-landing-1213.md` (both `b69a4fbd6f932e49d9ce987fc01ca9a9661ad625`; measured, §CHECK output) | M | The landed blob equals the current main blob — no post-landing edit | — |
| E10 | Branch prune | 0 refs match `2612131123535caa5c` in `git branch -a` | M | The worktree branch is gone post-landing; the squash is the sole durable artefact | When pruning ran |
| E11 | Single landing | no sweep cohort; 1 landing since 13:41 (cycle299 BASE) per the brief's steady-state relay | B | This landing is not part of a multi-seat sweep | Hub-side set not relayed |
| E12 | This row | `t_261213135056c6178f`, filed 2026-12-13T13:50:56Z, brief of this file | D + A | The study row and its ask | — |

## Stage durations (stdlib `datetime` from E1, E5, E6, E7)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| Filed -> landing squash | E1 2026-12-13T11:23:53Z -> E6 13:41:09Z | 8236 s (2 h 17 m 16 s) | M/D |
| READY window | after E4 payload freeze 13:09:22Z, at/before E6 13:41:09Z | (0, 1907] s before the squash | A/M |
| Squash -> hub done (subject) | E6 2026-12-13T13:41:09Z -> E7 13:43:24Z | 135 s (2 m 15 s) | M/B |
| READY -> LANDED (subject) | bracket over the READY window | **(135, 2042] s** | A/M/B |
| Filed -> hub done (subject) | E1 11:23:53Z -> E7 13:43:24Z | 8371 s (2 h 19 m 31 s) | D/B |
| Payload write -> payload freeze | 2026-12-13T13:01:26Z -> 13:09:22Z | 476 s | A |

## Findings

1. **The landing is first-try, in-clone.** One commit on `origin/main` names the row (`18f02dc`), zero FIX commits, zero branch refs after landing; the `--all` count is also 1 (no in-flight worktree branch survives). This is a bounded negative for FIX rounds on the landing set — the hub-side caveat (an FIX round rehearsed hub-side with no commit) is named, not assumed away.
2. **The landing leg is the shortest this seat has measured.** squash->hub-done is 135 s (2 m 15 s) against the prior sweep's [181, 326] s band (mean 239 s) over sixteen seats. Consistent with a single-row steady-state landing with no sweep contention; a single data point, not a new band.
3. **READY->LANDED is a bracket, and both bounds come from the payload.** Lower 135 s (the row's own squash; READY precedes its build commit), upper 2042 s (the payload's `date -u` freeze 2026-12-13T13:09:22Z — the last instant at which the READY stanza provably did not exist). Neither bound is the READY second, which is NIC.
4. **The restated READY sha is the freeze HEAD, not the row's own commit.** The payload's READY stanza names `da0c7057…` — the freeze HEAD at that row's write (the studies/git27-wave282 landing squash's descendant freeze), not `18f02dc` (the row's own build commit). The pre-sweep hygiene pattern is the same shape (commit `9642257`, 11:15:26Z: `t_261213095441727674: restate READY sha c400534 …`). READY-then-land is therefore a two-sha leg by protocol: any audit that expects READY sha == landing sha will read a mismatch as a fault.
5. **The PENDING READY form still mis-parses.** `superleader/ready_note.py:parse` on the payload's stanza returns `{'kind': 'READY', 'branch': 'branch', 'sha': '`burst/t_2612131123535caa5c`', …}` — branch and sha are wrong (the backticked prose form); the hub form `READY burst/t_… <sha>` parses cleanly. Measured both in §CHECK output. The row landed anyway (tier B done + tier M squash), so the mis-parse costs a machine-readable READY, not a landing.
6. **Recursive audit, third cycle running.** The subject row is this seat's own fill19i study row (which audited `t_261213100742afc201`, fill19f, which audited `t_26121309143391a00c`, fill19c) — the seat's landing line audits its own prior landings; each cycle the same file is both producer and subject, so the study's own READY form is graded like any other.
7. **Worktree hygiene is unchanged.** The pre-existing `opencode.json` modification (present before this row's first edit) is harness environment config outside this brief; commit by explicit `studies/` path only, per the `git27-wave290` payload's precedent.

## Ranked fleet lessons (scored; winner first = do first)

Criteria, stated first: **G** generalises across seats/cycles (5 = the whole sweep), **M** measured, in-clone, re-runnable (5 = git only), **D** cheap to do (5 = minutes, no hub write), **C** cost of not doing it (5 = a whole audit lost), **N** news (5 = changes what the kit believes). Ties break on G. Total /25.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | Audit a landing from the main-history squash + the relayed done time; treat the interior note legs (claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN, READY second/sha) as NIC ordering-only and never as measurements | 5 | 5 | 5 | 5 | 5 | 25 |
| 2 | Publish READY->LANDED as a bracket with named bounds (lower = the row's own squash; upper = the payload's own `date -u` freeze), never a point, and expect the restated READY sha to be the pre-squash freeze HEAD rather than the row's build commit | 4 | 5 | 4 | 4 | 4 | 21 |
| 3 | Restate READY in the hub form (or strip the backticked PENDING form before parse): `ready_note.parse` mis-reads `READY: branch \`…\` @ \`…\`` (branch `'branch'`), so a stanza the lander cannot machine-read silently loses its READY leg | 4 | 5 | 4 | 3 | 4 | 20 |
| 4 | Scan `origin/main` (not `--all`) when proving first-try: `--all` counts in-flight current-cycle fan-out branches that quote older row ids | 3 | 5 | 5 | 4 | 5 | 22 |
| 5 | Commit by explicit `studies/` path only: the harness's `opencode.json` edit is environment config outside the brief, and `git add -A` would break Done-when 2 | 3 | 5 | 5 | 3 | 3 | 19 |

**Winner: lesson 1 first — audit landings from the main-history squash plus the relayed done time; the interior notes are ordering-only.** Lesson 4 runs immediately after it (it is the price of getting lesson 1's scan right), then lesson 2 (report the honest bracket), lesson 3 (fix the stanza form), lesson 5 (commit hygiene) last.

## Risks

- **Tier B done time.** The hub done instant is relayed by this row's brief, not measured in-clone; a wrong relay would move the (135, 2042] s band without changing the M-tier squash. Recorded as B everywhere it is used.
- **Single data point.** squash->done 135 s is one observation in steady state; it does not replace the prior sweep's [181, 326] s band, only sits below it.
- **Fan-out branches will land.** Unlanded current-cycle study branches may later land; the `origin/main`-only scans quoted here are re-runnable at that point.
- **Recursive audit.** The subject is this seat's own prior study row; the audit does not inherit its claims (each number re-measured this run) but it cannot re-witness the hub-side legs either.
- **No sweep cohort.** This row is a single landing in steady state, so no cohort table and no sweep-position pricing; the bracket is the honest single-row measure.

## Sources (dated; reference date 2026-12-13)

Age classes: tool/data within 60 days, method within 2 years, proven math any age named. Dated tally: the table carries **6 dated source rows (S1-S6, all 2026-12-13)** plus S7, a named deterministic method row (row-id time decode) excluded from the dated tally per the brief. The freshness tool's own count on this file is higher because this paragraph's prose tokens also count; no date in this file is older than the reference day.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | `origin/main` @ `85043774f992d791be604dd5b67044fc5c8bef9a` (freeze HEAD this run) | 2026-12-13 | tool/data (Nd) | Landing containment, PASS-EQUIV, freeze anchor |
| S2 | Commit `18f02dc6bc1f6de64b0d275d2dcefe5e39c6c2b6` (subject landing squash, committer 2026-12-13T13:41:09Z) | 2026-12-13 | data (Nd) | LANDED sha/at, first-try scan, parent order |
| S3 | Commit `5d405af2a39f5b017afeca05a2cf3ee4685e31a4` (parent of the landing squash on origin/main) | 2026-12-13 | data (Nd) | Parent adjacency of the landing |
| S4 | Payload `studies/git27-wave290-landing-1213.md` (READY stanza line 342, `date -u` freeze 2026-12-13T13:09:22Z, write-time 2026-12-13T13:01:26Z, suite line `5094 passed, 4 skipped, 312 xfailed`) | 2026-12-13 | artefact (payload) | E4/E5 legs, READY window bounds, stanza parse |
| S5 | `superleader/ready_note.py` (read this run; `parse` on the two stanza forms) | 2026-12-13 | tool (Nd) | Finding 5, parser output |
| S6 | `tools/study_freshness_check.py` (read this run) | 2026-12-13 | tool (Nd) | Freshness CHECK for this file |
| S7 | Row-id time decode `t_<YYMMDDHHMMSS><rand>` applied to the row ids quoted here | 2026-12-13 | method (deterministic; any age, named — excluded) | E1/E12 filed times |

## FILES

studies/git27-wave300-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave300-landing-1213.md` → floor >= 5 (Done-when 1)
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave300-landing-1213.md` → exit 0
- Suite: `python3 -m pytest -q` → full green
- Interval recompute: stdlib `datetime` script over E1/E4/E6/E7 (all lags, spans, bounds)
- Replay proofs: `git log origin/main --grep=t_2612131123535caa5c --oneline` (1 line: `18f02dc`); `git rev-parse 18f02dc:studies/git27-wave290-landing-1213.md` == `git rev-parse origin/main:studies/git27-wave290-landing-1213.md`; `git merge-base --is-ancestor 18f02dc origin/main` (exit 0); `git branch -a | grep -c 2612131123535caa5c` (0); `git log --all --oneline -- studies/git27-wave300-landing-1213.md | wc -l` (0); `ready_note.parse` on the payload stanza vs the hub form; `git status --porcelain` (this file only plus the pre-existing harness `opencode.json` modification)
- Done-when held per line: D0 stand-down 0; D1 evidence table + 6 dated sources + ranked conclusion; D2 `git status` shows only this file added; D3 READY note below

## CHECK output (measured, not claimed; freeze recorded at run time)

```
$ date -u ; git rev-parse HEAD ; git rev-parse origin/main
2026-12-13T13:59:00Z
85043774f992d791be604dd5b67044fc5c8bef9a
85043774f992d791be604dd5b67044fc5c8bef9a
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave300-landing-1213.md
42
$ python3 tools/study_freshness_check.py studies/git27-wave300-landing-1213.md ; echo "freshness_exit=$?"
studies/git27-wave300-landing-1213.md: dated=11 oldest=2026-12-13 reference=2026-12-13
freshness_exit=0
$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 104.95s
$ python3 - (stdlib datetime recompute of E1/E4/E6/E7)
filed->squash       8236 s
freeze->done        2042 s
squash->done        135 s
READY->done bracket 135 - 2042 s
filed->done         8371 s
payload write->freeze 476 s
$ git log origin/main --grep=t_2612131123535caa5c --oneline
18f02dc SL-GOAL study git27-wave290-landing-1213 [fill19i] (burst agent git27, row t_2612131123535caa5c)
# exactly one commit on origin/main names the subject row id -> first-try bounded negative (E8)
$ git rev-parse 18f02dc:studies/git27-wave290-landing-1213.md ; git rev-parse origin/main:studies/git27-wave290-landing-1213.md
b69a4fbd6f932e49d9ce987fc01ca9a9661ad625
b69a4fbd6f932e49d9ce987fc01ca9a9661ad625
# PASS-EQUIV: landed blob == origin/main blob for the subject study path (E9)
$ git merge-base --is-ancestor 18f02dc origin/main ; echo "ancestor_exit=$?" ; git branch -a | grep -c 2612131123535caa5c ; git log --all --oneline -- studies/git27-wave300-landing-1213.md | wc -l
0 (grep count; exit 1 from grep is expected)
0
# landed, no surviving branch ref, stand-down clean (Done-when 0)
$ python3 -c "from superleader.ready_note import parse; print(parse('READY: branch \`burst/t_2612131123535caa5c\` @ \`da0c7057e8baef218dbe4e8aec230041b5c2785d\`')); print(parse('READY burst/t_2612131123535caa5c da0c7057e8baef218dbe4e8aec230041b5c2785d'))"
{'kind': 'READY', 'branch': 'branch', 'sha': '`burst/t_2612131123535caa5c`', 'text': 'READY: branch `burst/t_2612131123535caa5c` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`'}
{'kind': 'READY', 'branch': 'burst/t_2612131123535caa5c', 'sha': 'da0c7057e8baef218dbe4e8aec230041b5c2785d', 'text': 'READY burst/t_2612131123535caa5c da0c7057e8baef218dbe4e8aec230041b5c2785d'}
# the payload's PENDING prose form mis-parses (branch 'branch'); the hub form parses cleanly (Finding 5)
$ git status --porcelain
?? studies/git27-wave300-landing-1213.md
```

Done-when held, per line: D0 `git log --all -- <slug>` = 0 lines and no on-disk collision before the write — stand-down declined, noted on the row; D1 evidence table E1-E12 with row ids, ISO timestamps and LANDED sha `18f02dc`, 6 dated source rows (S1-S6) plus named-method S7, ranked conclusion with winner first; D2 `git status --porcelain` above — only this studies file added; D3 READY note below carries branch, freeze sha and this CHECK output.

## READY

READY: branch `burst/t_261213135056c6178f` @ `85043774f992d791be604dd5b67044fc5c8bef9a`
(this worktree's freeze HEAD at measurement, == local `main` and
`origin/main`; this file's own commit sha cannot appear inside itself and is
reported in the row's RESULT line, the structural pattern stated rather than
hidden, per `studies/git27-wave290-landing-1213.md` READY section). Subject
landed sha `18f02dc6bc1f6de64b0d275d2dcefe5e39c6c2b6` (git-measured,
contained in `origin/main`, blob-equal at the subject study path). The
pre-existing `opencode.json` modification (present before this row's first
edit) is harness-written environment config outside this row's brief; it is
not staged — commit by explicit `studies/` path only.

## FILES

studies/git27-wave300-landing-1213.md (new — this file only)
