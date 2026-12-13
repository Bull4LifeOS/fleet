# git29 wave-243 landing: the seat zeroed between census and probe — last done 2026-12-12T21:27:37Z, two identical OPEN=0 probes 129 s apart, cause uncounted by design

Slug: `git29-wave243-landing-1212` · Study date: 2026-12-13 · Seat: git29 ·
This (fill2f / cycle243 replacement) row: `t_261213010327def102` ·
Audited last-done row: `t_2612121849213f7154` (fill7; LANDED
2026-12-12T21:27:37Z, squash `a4d9b181521a32978fb527a0e66b7a5a84b8b6ce`) ·
Allocated file: `studies/git29-wave243-landing-1212.md` (new; this file only).
Sibling allocation (same brief, other seat): git47 ->
`studies/git47-wave243-landing-1212.md`, row `t_261212220525439595` LANDED
2026-12-13T00:58:36Z (brief).

FILES: studies/git29-wave243-landing-1212.md (new, this study only)

## Freeze times (stated, never smoothed over)

- Last git29 done row (hub LANDED clock, brief + carriers): 2026-12-12T21:27:37Z.
- git47 landed (hub, brief): 2026-12-13T00:58:36Z, sha `dac9459c34b9` (prefix,
  brief; SEEN+READY in todo at 2026-12-13T00:45:29Z/00:45:30Z per brief).
- Leader probe 1 (hub, brief): 2026-12-13T00:58:55Z — OPEN=0 for git29.
- Leader probe 2 (hub, brief): 2026-12-13T01:01:04Z — OPEN=0 for git29, identical.
- This row filed (derived from row-id digits): 2026-12-13T01:03:27Z.
- This audit's clone freeze: measured 2026-12-13T01:19:01Z this session, HEAD
  `515968e353b54325358e1757e39c21c7df61283f` (committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z). Nothing after that HEAD
  is evidence here.
- Scoped landed ≥1049 (cycle243, brief — census state, no transition claimed).

## Stand-down (Done-when 0, measured 2026-12-13 this session)

`studies/git29-wave243-landing-1212.md` is absent in this worktree
(`ls` -> no such file, 2026-12-13T01:19:01Z), `git log --all --oneline --
studies/git29-wave243-landing-1212.md` -> 0 lines, and the sibling slug
`studies/git47-wave243-landing-1212.md` is likewise absent, so no sibling row
landed either slug first. The git29-only stand-down (a git29 open row
reappearing before start) does not fire: the two leader probes at
2026-12-13T00:58:55Z and 01:01:04Z both read OPEN=0 for git29 (assignee counts
todo/claimed/running/blocked all 0, brief), and the only git29 row visible at
clone start is this fill2f study row itself (filed 2026-12-13T01:03:27Z by
decode). DECIDED: proceed with the audit — a *different* git29 work row
reappearing in todo/claimed would stand this study down, but none is visible
in-tree: `.superleader/` is absent (gitignored local board), measured
2026-12-13T01:19:55Z.

## STUDY note (FIRST-GO, 5 parts, written before the first content edit on this row)

- **ASKS:** seat git29 shows zero open rows at the wave-243 probes although
  its last done row landed at 2026-12-12T21:27:37Z and the brief records the
  row state changed between census and probe. Audit (1) exactly what hub
  reads show, with timestamps and tiers; (2) the last done row
  `t_2612121849213f7154` note chain (claim/mirror -> SEEN+READY -> LANDED)
  with READY->LANDED latency and first-try vs FIX-rounds verdict; then ≥5
  dated sources and a ranked fleet lesson (first = do first). Done-when:
  evidence table (row ids + timestamps + LANDED sha) with freeze times, ≥5
  dated sources, ranked conclusion, `git status` shows only this one studies
  file added, READY note carrying branch/sha + CHECK output. Brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave243-landing-1212.md`
  must be ≥5 (red pre-write: file absent, grep exits 2, measured this session).
- **BEST:** reuse-after-audit, research only the gap. Every piece already
  exists in-tree: the last-done row's own landed study
  (`studies/git29-wave212-landing-1212.md`, blob-verified below), its
  landing legs measured by the wave-227 carriers
  (`studies/git50-wave227-landing-1212.md:212,224-228`,
  `studies/git8-wave227-landing-1212.md:87-95`), the post-landing branch
  retention measurement (`studies/git23-wave222-landing-1212.md:241,310-311`),
  and the note reader that drops `at` (`burst/supervisor.py:102-106`). The gap
  this file owns is the seat-zero interval itself: census said ≥1, two probes
  said 0, and no in-clone instant exists for whatever changed in between.
- **DATA:** (G, measured this session) squash `a4d9b18` parent/stat/committer
  clock, ancestor-of-HEAD exit 0, blob `3b7c63cb89c7` identical at the squash
  and at HEAD, exactly 1 commit naming the last-done row id across `--all`,
  HEAD/branch/clone freeze above, slug absences, `.superleader/` absent.
  (B, this row's fill2f brief) git47 LANDED 2026-12-13T00:58:36Z sha
  `dac9459c34b9`, SEEN/READY 00:45:29Z/00:45:30Z, probes 00:58:55Z + 01:01:04Z
  OPEN=0 identical, git29 assignee counts all 0, last done 2026-12-12T21:27:37Z,
  scoped landed ≥1049 cycle243, disappearance cause not counted. (D) stdlib
  `datetime` arithmetic on the labelled clocks, recomputed this session.
- **PLAN:** (1) stand-down slug + open-row check (done above); (2) tabulate
  current-state hub reads with a provenance tier per cell, never pooling
  clocks; (3) tabulate the last-done chain and price its legs that have two
  clocks, bound the rest; (4) test disappearance hypotheses against the
  last-done stamp and mark each refuted/uncounted, inventing no instant;
  (5) rank the fleet lessons; (6) checker sub-agent runs the brief CHECK, the
  freshness tool and the full suite, output recorded in Check.
- **DONE-10/10:** evidence tables with row ids + timestamps + LANDED sha and
  freeze times; ≥5 dated sources inside age classes (`tools/
  study_freshness_check.py` exit 0, no STALE); ranked conclusion with a named
  winner (first = do first) and a measurable falsifier; `git status` shows
  only this one studies file added (the pre-existing `opencode.json` harness
  seat-config edit stays unstaged and uncommitted, per the in-tree precedent
  at `studies/git29-wave212-landing-1212.md:90-95`); full `python3 -m pytest -q`
  green with its last line recorded in Check. `tools/test_study_door.py`
  (the kit's FIRST-GO check) does not exist in this checkout — `tools/` holds
  only `study_freshness_check.py` — so this note ships inside the deliverable,
  the form every landed study in this tree uses
  (`studies/git29-wave212-landing-1212.md:96-99`).

## Question

Seat git29's last done row landed at 2026-12-12T21:27:37Z. By the leader
probes at 2026-12-13T00:58:55Z and 01:01:04Z the seat reads OPEN=0 (every
assignee count 0), yet the cycle-243 census expected every seat ≥1 and the
brief records the row state changed between census and probe. **What do the
hub reads actually prove about when the seat zeroed, what does the last done
row's priced chain (mirror-only, SEEN+READY 21:24:49Z, LANDED 21:27:37Z) say
about where its 2 h 38 m went, and what should the fleet do first so a
seat-zero is bounded by evidence instead of explained by invention?**

One-sentence answer: **the zero is confirmed only between the two identical
probes (129 s apart, first at 2026-12-13T00:58:55Z) — its start instant is
censored, because the last-done stamp (21:27:37Z) excludes an intervening
landed row while no in-clone instant exists for any intervening row at all;
the last done row itself was mirror-only and first-try as recorded (one
commit, no FIX in either carrier), with 98.2 % of its filed->LANDED life
(9 328 s of 9 496 s) spent before its same-second SEEN+READY at 21:24:49Z and
only 168 s from READY to LANDED — so neither the disappearance nor the long
pre-READY leg is seat work, and both must be priced as board-side censored
legs, never filled in.**

## Evidence boundary (read before the tables)

- **In this clone (G):** the last-done squash `a4d9b18` (parent, stat,
  committer clock, ancestor + blob identity vs HEAD); exactly one commit
  naming the row id across `--all`; HEAD/branch freeze reads; slug absences;
  `.superleader/` absent; the note reader at `burst/supervisor.py:102-106`.
- **From this row's brief only (B):** git47's LANDED stamp/sha and
  SEEN/READY seconds; both probe stamps and OPEN=0 counts; git29's last-done
  stamp; scoped landed ≥1049; "row state changed between census and probe";
  "disappearance cause not counted". The hub is not readable from this
  worktree (no board file, no board export committed — `.superleader/` is
  gitignored), so these cells are quoted, never re-derived.
- **Absent, never interpolated (n/p):** the census instant and its git29
  contents; any intervening git29 row's filing/claim/removal instant; the
  last-done row's own claim instant and its SEEN/READY split (carriers give
  one combined SEEN+READY second); the verbatim hub notes. `notes_of`
  builds `{by, note}` and drops `at` (`burst/supervisor.py:102-106`), so even
  a board consumer using that reader cannot recover hub seconds in-clone.

## Evidence table — current state (what the hub reads show, tier per cell)

| # | Read | Time (UTC) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | git47 row LANDED (sibling seat zeros in the same probe window) | 2026-12-13T00:58:36Z | hub note / brief (B); sha `dac9459c34b9` prefix (B) | this row's brief, Other open rows |
| 2 | Leader probe 1: git29 OPEN=0; assignee todo/claimed/running/blocked all 0 | 2026-12-13T00:58:55Z | hub probe / brief (B) | this row's brief, Intent + Allocation |
| 3 | Leader probe 2: identical OPEN=0 | 2026-12-13T01:01:04Z | hub probe / brief (B) | this row's brief, Intent |
| 4 | git29 last done row (row `t_2612121849213f7154`) | 2026-12-12T21:27:37Z | hub note / brief (B), corroborated in-tree (G carriers below) | brief Allocation; `studies/git50-wave227-landing-1212.md:228` |
| 5 | Census expectation (every-seat ≥1; open ≥50 restored by fill rows) | instant n/p | brief (B), content n/p in clone | brief Intent |
| 6 | This fill2f row filed | 2026-12-13T01:03:27Z | derived (row-id first 12 digits, `tests/test_fill23_claim_to_land_1210.py:147-149` per wave-212 carrier) | this row's own id `t_261213010327def102` |
| 7 | Clone reads this session: branch `burst/t_261213010327def102`, HEAD `515968e3`, both wave-243 slugs absent, `.superleader/` absent | 2026-12-13T01:19:01Z / 01:19:55Z | git-measured (G) | `git status`/`ls` this session |

## Evidence table — last done row chain `t_2612121849213f7154` (fill7)

| # | Stamp / event | Time (UTC) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_2612121849213f7154` (fill7 replacement, filed 156 s after its own wave's 18:46:45Z probe) | 2026-12-12T18:49:21Z | derived (row-id) | `studies/git29-wave212-landing-1212.md:164,277-280` |
| 2 | Claim / mirror path: mirror-only — no BURST-404 note second in either carrier; contrast sibling git8 (BURST-404 17:22:45Z) | claim instant n/p | quoted (B via carriers) | `studies/git8-wave227-landing-1212.md:87-92`; `studies/git50-wave227-landing-1212.md:212` |
| 3 | SEEN+READY (same carrier second; split n/p) | 2026-12-12T21:24:49Z | hub note / brief-relayed by fill3d carriers (B) | `studies/git50-wave227-landing-1212.md:212,224-228`; `studies/git8-wave227-landing-1212.md:254` |
| 4 | Landed squash `a4d9b181521a32978fb527a0e66b7a5a84b8b6ce` (parent `7d20a4138b6a`, 1 file `studies/git29-wave212-landing-1212.md` +424/-0) | 2026-12-12T21:25:16Z (committer 16:25:16-05:00) | git-measured (G) | `git show a4d9b18` this session |
| 5 | LANDED (hub note, done) | 2026-12-12T21:27:37Z | hub note / brief (B) | this row's brief; `studies/git50-wave227-landing-1212.md:228` |
| 6 | Probe after landing: OPEN=0 for git29/git8/git50 | 2026-12-12T21:30:02Z | hub probe / brief-relayed (B) | `studies/git8-wave227-landing-1212.md:254` |
| 7 | Seat row branch `burst/t_2612121849213f7154` still at `6035e95` after its squash | measured 2026-12-12T22:25:49Z (≥3 633 s post-squash) | clone-measured at earlier HEAD (G quoted) | `studies/git23-wave222-landing-1212.md:241,310-311` |
| 8 | Squash equivalence at this HEAD: ancestor of HEAD; blob `3b7c63cb89c7d5b185c2faa24e45059f4cf3b9cc` identical at `a4d9b18` and HEAD | measured 2026-12-13 this session | git-measured (G) | `git merge-base --is-ancestor` exit 0; `git rev-parse` both blobs, this session |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> SEEN+READY (1->3) | 9 328 s (2 h 35 m 28 s) | derived -> hub note (B) | measured on quoted inputs; mirror/claim leg, claim instant n/p |
| READY -> landed commit (3->4) | 27 s | hub note (B) -> committer (G) | measured, mixed clocks labelled |
| landed commit -> LANDED note (4->5) | 141 s | committer (G) -> hub note (B) | measured; sweep lag |
| READY -> LANDED (3->5) | **168 s** | hub note -> hub note (both B) | **measured on brief inputs** |
| filed -> LANDED (1->5) | 9 496 s (2 h 38 m 16 s) | derived -> hub note | measured; row age at land |
| LANDED -> probe (5->6) | 145 s | hub note -> hub probe | measured on carrier inputs |
| squash -> branch-retention freeze (4->7) | ≥3 633 s | committer -> clone-measured | lower bound only (branch still there at freeze) |
| last done -> probe 1 (5->probe1) | 12 678 s (3 h 31 m 18 s) | hub note -> hub probe (B) | gap, **not** zero duration (see F2) |
| last done -> probe 2 | 12 807 s (3 h 33 m 27 s) | hub -> hub (B) | gap, not zero duration |
| probe 1 -> probe 2 | 129 s | hub -> hub (B) | the two-probe confirmation cost |
| git47 LANDED -> probe 1 | 19 s | hub -> hub (B) | sibling landed 19 s before probe 1 |
| probe 2 -> this row filed | 143 s | hub (B) -> derived (G) | refill cadence (wave-212 precedent: 156 s) |
| last done -> this row filed | 12 950 s (3 h 35 m 50 s) | hub (B) -> derived | refill gap; zero-start inside it is censored |

Share arithmetic (D, recomputed this session): of the 9 496 s filed->LANDED
life, filed->SEEN+READY is 9 328 s (98.2 %) and READY->LANDED is 168 s
(1.8 %); READY->commit (27 s) + commit->note (141 s) = 168 s exactly. The
wave-227 cohort legs (D there, `studies/git50-wave227-landing-1212.md:224-240`):
READY->done 232/223/**168** s for git50/git8/git29 — git29's is the shortest
of the three and its commit->note lag (141 s) ties git8's, so nothing in its
post-READY legs marks it slow or round-carrying.

## Findings

F1. **The last done row was first-try as recorded, and mirror-only.** Exactly
one commit names `t_2612121849213f7154` across all refs (measured this
session, `git log --all --grep` -> 1 line: the squash itself), and neither
carrier records a FIX round: git8's wave-227 study classifies git29 (with
git50) as mirror-only reaching SEEN+READY directly, against git8's own
BURST-404 path (`studies/git8-wave227-landing-1212.md:87-92`), and git50's
table gives the same combined SEEN+READY second, 21:24:49Z
(`studies/git50-wave227-landing-1212.md:212,228`). Honest bound: board FIX
notes are not in this clone, so a FIX issued and answered before landing
cannot be excluded from git evidence alone (the same caveat git50 records
for its subject, `studies/git50-wave227-landing-1212.md:206`) — verdict is
first-try *as recorded*, not proven first-try on the board.

F2. **The seat-zero start is censored; the probes bound the end, the
last-done stamp bounds nothing about the start.** Two identical OPEN=0 reads
129 s apart (00:58:55Z, 01:01:04Z) confirm zero at probe time, and the brief
records the assignee counts todo/claimed/running/blocked all 0 — but the
12 678 s from last-done (21:27:37Z) to probe 1 is a *gap*, not a zero
duration: F3 shows an intervening row may have existed part of that window.
Reporting "git29 was zero for 3 h 31 m" would invent the start instant. The
honest statement is: zero confirmed at 00:58:55Z and 01:01:04Z; zero-start ∈
(census instant, 00:58:55Z], census instant n/p; refill filed 143 s after
probe 2 — the same probe->refill cadence as the wave-212 precedent (156 s,
`studies/git29-wave212-landing-1212.md:277-280`).

F3. **Disappearance hypotheses, tested:** (a) *an intervening git29 row
landed* — **refuted**: a landed row would carry a later done_at, and the
brief's last-done stamp stays 2026-12-12T21:27:37Z (`t_2612121849213f7154`).
(b) *an intervening row existed at census and left open state without
landing* (removed/expired/reassigned before probe) — **consistent** with the
brief's "row state changed between census and probe" and with no in-clone
instant for it, but its cause has no measurable leg; the brief explicitly
does not count it, and neither does this study. (c) *no intervening row ever
existed; the census expectation was itself stale* — also consistent with the
clone evidence (no carrier, no ref, no board file). (b) and (c) cannot be
separated from this worktree; both stay UNCOUNTED. Inventing a cause (a
deletion, an expiry, a supervisor bug) would poison the cycle-243 counts,
which is why the brief excludes it.

F4. **98.2 % of the last done row's life was pre-READY, and the pre-READY leg
is a mirror/claim leg, not builder legs.** Filed 18:49:21Z -> SEEN+READY
21:24:49Z = 9 328 s of its 9 496 s filed->LANDED age, yet the claim instant
is n/p and the path was mirror-only (F1): the row waited for its brief mirror
and seat pickup, not for a builder edit — its commit lands 27 s after READY.
Any per-seat "responsiveness" metric built on filed->READY without splitting
the mirror leg attributes board-side mirror latency to the seat (the same
mis-attribution shape wave-212 flagged for drain lag,
`studies/git29-wave212-landing-1212.md:267-275`).

F5. **Landed ≠ cleaned: the seat branch outlived its squash by ≥3 633 s.**
At 2026-12-12T22:25:49Z the row branch still sat at `6035e95`, ≥60 min after
squash `a4d9b18` (`studies/git23-wave222-landing-1212.md:241,311`). At this
HEAD the squash is an ancestor and its blob is byte-identical to HEAD's copy
(measured this session, stamp 8) — so content is landed while the branch ref
lingers. A branch-head reading taken post-landing therefore proves nothing
about landed content; ancestor + blob identity is the test (wave-212 F2,
same rule).

F6. **The refill is the measured recovery, and it is fast once probed.**
Probe 2 (01:01:04Z) -> this row filed (01:03:27Z decode) = 143 s; probe 1 ->
filed = 272 s. The wave-212 seat zeroed 252 s after its LANDED note and
refilled 156 s after its probe. Across both cycles the probe->refill leg is
143–156 s while the zero-confirmation leg costs one extra probe (129 s here)
— cheap insurance that a single OPEN=0 read (a mid-flip snapshot) never
provides. Scoped landed ≥1049 (cycle243, brief) is census state; no
transition into it is claimed here.

## Ranked fleet lessons (winner first = do first)

Weights, stated before scoring: holds the ground (0.30), measurable next
sweep (0.25), kills recurring rounds (0.20), cost/cheapness (0.15),
falsifiable (0.10). Scores 1–5, justified by F1–F6.

| Rank | Lesson | Ground | Meas. | Kills | Cost | Falsif. | Weighted | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Bound a seat-zero with last-done stamp + two identical probes, never census alone.** Print per seat: last_done stamp, probe1/probe2 OPEN, probe gap; verdict ZERO-CONFIRMED only on two identical reads, cause UNCOUNTED until a hub instant for an intervening row exists (F2/F3/F6). Costs 129 s here. | 5 | 5 | 4 | 5 | 5 | **4.80** | Do first; one readout rule at the census |
| 2 | **Price the mirror leg separately: filed->READY splits mirror-wait vs builder leg.** Mirror-only rows spent 98.2 % of life pre-READY with claim instant n/p (F1/F4); report mirror-class (BURST-404 / mirror-only) beside every filed->READY. | 4 | 5 | 3 | 5 | 5 | **4.30** | Two columns on the row readout |
| 3 | **Stamp `at` through `notes_of`.** `burst/supervisor.py:102-106` drops the event `at`; this audit's SEEN/READY split and claim instant are n/p for that reason (F1, Evidence boundary). | 5 | 4 | 3 | 4 | 5 | **4.20** | One-field change at the named site |
| 4 | **Verify a landed sha (ancestor + blob identity) before quoting it; never read a lingering seat branch head as content** (F5). | 3 | 5 | 1 | 5 | 5 | **3.60** | Cheap check on every landing audit |
| 5 (REJECTED) | **Infer the disappearance cause from the last-done stamp** (deletion/expiry/landing). Refuted in part (F3a) and unmeasurable in the rest: inventing a cause poisons cycle counts the brief explicitly keeps uncounted. | 1 | 1 | 0 | 5 | 2 | **1.50** | Do not publish; UNCOUNTED + censored bounds only |

Arithmetic (weights Ground 0.30, Meas. 0.25, Kills 0.20, Cost 0.15,
Falsif. 0.10): L1 = 1.50+1.25+0.80+0.75+0.50 = 4.80. L2 = 1.20+1.25+0.60+0.75+
0.50 = 4.30. L3 = 1.50+1.00+0.60+0.60+0.50 = 4.20. L4 = 0.90+1.25+0.20+0.75+
0.50 = 3.60. L5 = 0.30+0.25+0.00+0.75+0.20 = 1.50. L1 stands alone.

## First executable builder step (lesson rank 1, as its own row)

- Add a pure readout `seat_zero_report(last_done_at, probes)` returning
  `ZERO-CONFIRMED(cause=UNCOUNTED, zero_start<=probe1)` on two identical
  OPEN=0 reads, `ZERO-SINGLE-READ` on one, and `OPEN` otherwise — never a
  cause, never a zero-start point.
- Red first, then green: a test replaying this row's measured inputs
  (last_done 2026-12-12T21:27:37Z; probes (2026-12-13T00:58:55Z, 0),
  (2026-12-13T01:01:04Z, 0)) expecting CONFIRMED + UNCOUNTED + censored start
  (red: no such readout exists today); then the readout so the census prints
  it per seat (green).
- Falsifier: a hub instant for an intervening git29 row between census and
  probe 1 would replace UNCOUNTED with a measured leg — the readout must
  accept that instant and price it, not defend the guess.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q`.

## Risks and open questions

- **Hub reads are brief-tier (B) in this clone.** Both probes, the assignee
  counts, git47's stamp/sha and the last-done stamp are quoted from the
  fill2f brief; the hub is not readable from this worktree. A fresh live
  probe at study time would supersede stamp 2–3 here — none was taken, and
  none is claimed.
- **Census instant and contents are n/p.** F2/F3 bounds use "census instant"
  as an unknown; if a census export lands in-tree later, the zero-start
  interval tightens from below but the cause (F3b vs F3c) still needs a hub
  instant for the intervening row.
- **SEEN/READY split and claim instant for the last done row are n/p**
  (combined carrier second; `notes_of` drops `at`). READY->LANDED = 168 s is
  measured on the combined second: if READY posted after SEEN within that
  second, the leg is exact to the second as quoted; the builder leg
  (filed->READY) is not separable further.
- **First-try is as-recorded (F1).** A board FIX answered before landing
  would leave no git trace; the verdict inherits that ceiling.
- **Two clocks throughout.** Commits are git committer times (G); LANDED and
  probe seconds are hub/brief (B). Same-zone subtraction is guarded by
  stating both; the 141 s commit->note lag inherits any uniform skew.
- **This study changes no code and no provider/model rule** (C10/C12
  unaffected): it orders existing commits, carriers and probe reads only.

## Sources

Reference date is the study date at the top of this file (2026-12-13). Age
classes per `tools/study_freshness_check.py`: tool sources within 60 days,
method sources within 2 years; proven arithmetic is flagged in prose and not
counted.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill2f brief — probes 2026-12-13T00:58:55Z + 01:01:04Z OPEN=0 identical, git29 assignee counts all 0, last done 2026-12-12T21:27:37Z, git47 LANDED 2026-12-13T00:58:36Z sha `dac9459c34b9` (SEEN+READY 00:45:29Z/00:45:30Z), state changed between census and probe, cause not counted, scoped landed ≥1049 cycle243 | 2026-12-13 | row `t_261213010327def102` brief (git29 allocation) | tool (60d) | Current-state table stamps 1–5; F2, F3, F6 |
| 2 | Wave-227 landing legs — git29 filed 18:49:21Z, mirror-only then SEEN+READY 21:24:49Z, commit `a4d9b18` 21:25:16Z, done 21:27:37Z; legs 27/141/168 s; git8 sibling BURST-404 17:22:45Z | 2026-12-12 | `studies/git50-wave227-landing-1212.md:206-212,224-240` | tool (60d) | Chain stamps 1–5; F1, F4 |
| 3 | Wave-227 sibling carrier — mirror-only classification for git29/git50 vs git8 BURST-404; probe 2026-12-12T21:30:02Z OPEN=0 all three seats; scoped landed ≥961 cycle227 | 2026-12-12 | `studies/git8-wave227-landing-1212.md:87-95,254` | tool (60d) | Chain stamps 2, 6; F1 |
| 4 | Branch-retention measurement — `burst/t_2612121849213f7154` still at `6035e95` at 2026-12-12T22:25:49Z, ≥3 633 s after squash `a4d9b18` | 2026-12-12 | `studies/git23-wave222-landing-1212.md:241,310-311` | tool (60d) | Chain stamp 7; F5 |
| 5 | Last done row's own landed study — this fill7 row's identity, filed stamp 2026-12-12T18:49:21Z, probe->refill 156 s precedent, READY block | 2026-12-12 | `studies/git29-wave212-landing-1212.md:3-11,164,277-280,420-424` | tool (60d) | Chain stamp 1; F2, F4, F6 |
| 6 | Git measurement this session — `a4d9b18` parent `7d20a41`, 1 file +424/-0, committer 2026-12-12T21:25:16Z; ancestor of HEAD; blob `3b7c63cb89c7` identical at squash and HEAD; exactly 1 commit `--all` naming the row id; HEAD `515968e3` freeze reads 2026-12-13 | 2026-12-13 | `git show`/`git merge-base --is-ancestor`/`git rev-parse`/`git log --all --grep`, this session | tool (60d) | Chain stamps 4, 8; F1, F5; Stand-down |
| 7 | Note reader — `notes_of` returns `{by, note}` and drops the event `at` (last change 2026-12-12) | 2026-12-12 | `burst/supervisor.py:102-106`; `git log -1 -- burst/supervisor.py` | tool (60d) | Evidence boundary; F1; ranked lesson 3 |
| 8 | Clone absence measurements this session — both wave-243 slugs absent, `git log --all` on the slug 0 lines, `.superleader/` absent (gitignored local board) | 2026-12-13 | `ls`/`git log` this session; `.gitignore:7-8` | tool (60d) | Stand-down; Evidence boundary |

Eight dated sources, 2026-12-12 to 2026-12-13, inside the 60-day tool class
at the 2026-12-13 study date. Interval arithmetic (9 328 s, 27 s, 141 s,
168 s, 9 496 s, 145 s, 3 633 s, 12 678 s, 12 807 s, 129 s, 19 s, 143 s,
12 950 s, the 98.2/1.8 % shares, weighted scores 4.80/4.30/4.20/3.60/1.50)
was recomputed 2026-12-13 with stdlib `datetime`; it is proven arithmetic on
the labelled clocks above and is not counted.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git29-wave243-landing-1212.md` -> `53` (exit 0; ≥5 required;
  checker sub-agent run this session, re-run on the committed file).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git29-wave243-landing-1212.md` -> `studies/git29-wave243-landing-1212.md:
  dated=22 oldest=2026-12-12 reference=2026-12-13` (exit 0, no STALE line;
  checker sub-agent run this session).
- Stand-down (Done-when 0): slug absent and `git log --all` empty for it at
  build start (measured this session, above); both probes pre-filing OPEN=0.
- Squash spot-check (measured this session): `a4d9b181521a` is an ancestor of
  HEAD; blob `3b7c63cb89c7` identical at `a4d9b18` and HEAD.
- Arithmetic spot-check (stdlib `datetime`, recomputed this session and by
  the checker): filed 18:49:21Z -> SEEN+READY 21:24:49Z = 9 328 s;
  READY -> commit 21:25:16Z = 27 s; commit -> LANDED note 21:27:37Z = 141 s;
  READY -> LANDED = 168 s; probe 1 -> probe 2 = 129 s; probe 2 -> this row
  filed = 143 s; shares 9 328/9 496 = 98.2 %.
- Scope: `git status --short` shows this new studies file (untracked) plus
  the pre-existing `opencode.json` harness seat-config edit, which stays
  unstaged and out of the commit (in-tree precedent,
  `studies/fix-wave-triage-1210.md:6-13` via wave-212 carrier).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed
  in 272.44s (0:04:32)` (exit 0; checker sub-agent run this session; this row
  adds no code).

## FILES

studies/git29-wave243-landing-1212.md (new; this row's only file)

## READY

READY: branch `burst/t_261213010327def102`; the pushed head sha is the commit
carrying this file (`git log -1 --oneline` after committing), recorded on the
row note together with the CHECK and suite outputs above.
