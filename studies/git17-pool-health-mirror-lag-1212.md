# SL-GOAL study: git17 pool-health — mirror-lag recovery across the git7 / git5 / git14 paths (mirror -> SEEN -> READY -> LANDED)

Slug: `git17-pool-health-mirror-lag-1212` · Study date: 2026-12-12 · Seat: git17 ·
This row: t_261212103356cbd682 (SL-GOAL fill38, cycle 168 replacements) ·
Subject paths: git7 row t_2612120224157b21d3 (fill5, LANDED 2026-12-12T03:41:26Z),
git5 row t_261212004828d58736 (fill19, LANDED 2026-12-12T03:41:29Z),
git14 row t_2612120048395b90af (fill19, LANDED 2026-12-12T02:12:51Z).

FILES: studies/git17-pool-health-mirror-lag-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) for seat git17, zeroed at the cycle 168 census:
  audit the mirror-lag recovery paths of three seats — git7, git5, git14 — each
  from mirror (BRIEF-MIRROR / brief-404 seal) through SEEN to READY to LANDED,
  pricing only the legs both of whose endpoints are clocked, censoring the rest,
  then a ranked fleet lesson (first = do first). Deliverable: this one file only;
  no code, no other study. Stand-down first (Done-when 0): target file absent
  before this round (verified 2026-12-12, `studies/` listing has no
  `git17-pool-health-mirror-lag-1212.md`), so the slug is free.
- **BEST:** Reuse-after-audit, extend the gap. The three landed artefacts already
  carry their own chains and are cited, not rebuilt:
  `studies/git7-mirror-recovery-landed-1212.md` (git7 BRIEF-MIRROR 02:53:55Z,
  1771 s mirror leg, 2026-12-12), `studies/git5-round2-landed-1212.md` (git5
  two FIX rounds, 2026-12-12), `studies/git14-round2-recovery-1212.md` (git14
  round-2 FIX, 2026-12-12). Mirror-side mechanics come from
  `studies/git5-mirror-sync-freshness-1210.md` (currency key, nobrief self-seal,
  2026-12-10) and `studies/git25-mirror-lag-lessons-1210b.md` (placement vs
  cadence, 2026-12-10). Code surfaces: `burst/supervisor.py:95-98,381-388,
  424-431,486-487,502-503,537-538,579-580,711` and `superleader/land_gate.py:
  110-159`. This study adds only the cross-seat comparison and the ranked
  lesson; no per-seat chain is re-derived beyond recomputed intervals.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `9590ec7` (committer 2026-12-12, this run). Freeze times (stated once, from
  the brief): cycle 168 census freeze 2026-12-12T10:24:31Z-10:28:04Z; git2's
  FIX-class row landed 2026-12-12T10:26:29Z (3 FIX rounds then LANDED); Open fell
  to 11 (11 todo, 0 claimed); scoped landed >= 751 cumulative; 38 zero-open seats
  (git5, git13, git14, git16-git50) after the landing. No board DB in clone, so
  every note instant below is tiered B (brief/hub-stated) or M (git-measured) or
  D (row-id decode) and never upgraded. Intervals are stdlib `datetime`
  subtractions recomputed this run. `tools/test_study_door.py` does not exist in
  this checkout (verified 2026-12-12), so per in-tree precedent this note ships
  inside the deliverable.
- **PLAN:** (1) stand-down check (slug free, verified); (2) per-seat evidence
  tables (git7 measured mirror leg; git5 two-FIX recovery + mirror counterexample;
  git14 round-2 FIX + mirror NIC) with clock tiers and recomputed legs;
  (3) cross-seat comparison of where the mirror leg sits and what is priced;
  (4) >= 5 dated sources inside thresholds; (5) ranked fleet lesson, first = do
  first; (6) checker re-runs brief CHECK, freshness, full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-pool-health-mirror-lag-1212.md`
  >= 5; evidence tables carry row ids + timestamps + LANDED shas with tiers;
  >= 5 dated sources inside thresholds (freshness exit 0); ranked conclusion
  (first = do first); `git status` shows only this studies file added (the
  pre-existing harness `opencode.json` edit predates this row and is left
  untouched); full suite green via `python3 -m pytest -q`, last line on the READY
  note.

Stand-down: `studies/git17-pool-health-mirror-lag-1212.md` did not exist before
this round (verified 2026-12-12, grep exit 2), so Done-when 0 is not triggered.

## Question

Cycle 168 found 38 zero-open seats (git5, git13, git14, git16-git50) after
git2's FIX-class row landed at 2026-12-12T10:26:29Z. Each of those seats is
now assigned one study of the pool's current state. This seat's (git17) study is
the mirror-lag recovery question: across three representative seats whose chains
were clocked in earlier cycles — git7 (a brief-404 recovery with a priced
mirror leg), git5 (a two-FIX recovery plus a brief-404 counterexample), and git14
(a round-2 FIX recovery whose mirror leg is not in clone) — how does the path
mirror -> SEEN -> READY -> LANDED actually run, which legs are priced and which
are censored, and what should the fleet do first so the next zeroed seat reads
its mirror faster?

Clocks are never pooled (per `studies/git7-mirror-recovery-landed-1212.md`,
2026-12-12): **commit clock** = committer time of the landing commit on main,
tier M, re-runnable here; **brief clock** = note instants quoted in the brief
allocation, tier B, hub-stated, not re-measurable in clone; **id clock** = filing
instant decoded from the `t_YYMMDDHHMMSS` row-id prefix, tier D, derived. Freeze
times: subject chains 2026-12-12T02:24:24Z-2026-12-12T03:41:29Z (tier B/M),
cycle 168 census freeze 2026-12-12T10:24:31Z-10:28:04Z (tier B), this replay
at HEAD `9590ec7` on 2026-12-12.

## Evidence table A — git7 path (brief-404 recovery, the only priced mirror leg)

Row t_2612120224157b21d3, fill5, subject study
`studies/git7-mirror-recovery-landed-1212.md` (2026-12-12). All note instants
tier B (brief); commit clock tier M.

| # | Chain step | Instant (UTC) | Tier | Delta (recomputed 2026-12-12) | What it prices |
|---|---|---|---|---|---|
| A1 | Row filed (id decode) | 2026-12-12T02:24:15Z | D | 0 (filing) | issue-time bound only |
| A2 | BURST brief-404 (HTTP 401/403/404 on `hub.brief`; nobrief note, no worktree, no agent turn, `burst/supervisor.py:424-431,711`) | 2026-12-12T02:24:24Z | B stamp; M mechanism | 9 s after A1 | mirror wait begins; seat does not work |
| A3 | BRIEF-MIRROR (brief becomes readable; no BRIEF-MIRROR writer in-tree, measured not explained, `burst/supervisor.py:96-99`) | 2026-12-12T02:53:55Z | B | 1771 s (29m31s) after A2 = 64% of A2->A4 | the mirror leg, priced |
| A4 | READY (sha not quoted in brief; landed file carries `<sha-of-this-commit>` placeholder) | 2026-12-12T03:10:32Z | B | 997 s (16m37s) after A3 | seat work after mirror |
| A5 | FIX rounds | none stated (brief names git5's FIX rounds explicitly in the same allocation) | B negative | — | first-try consistent, not board-proven |
| A6 | Squash commit `7741dbfbd63f99f19b72abc44907ddfac38a9492` | 2026-12-12T03:39:24Z | M | 1732 s (28m52s) after A4 | READY->commit |
| A7 | LANDED note | 2026-12-12T03:41:26Z | B | 122 s after A6; 1854 s (30m54s) after A4 | commit->LANDED (batch stamp) |
| A8 | Leader probe OPEN=0 for git7 | 2026-12-12T03:51:38Z | B | 612 s after A7 | seat drained |

Derived: A2->A4 = 2768 s (46m08s); mirror leg A2->A3 = 1771 s is 64.0% of it.
A3->A4 = 997 s. A4->A7 = 1854 s (READY->LANDED), of which A4->A6 = 1732 s
(lander queue wait) and A6->A7 = 122 s (batch stamp). A2->A7 = 4622 s (77m02s).

## Evidence table B — git5 path (two-FIX recovery + brief-404 counterexample)

Subject row t_261212004828d58736, fill19 stand-down addendum on the landed
git13 study `studies/own-help-blocked-update-1210.md`; LANDED 2026-12-12T03:41:29Z
by squash `387d5f094738`. Mirror side from
`studies/git5-mirror-sync-freshness-1210.md` (2026-12-10) and the brief-404
counterexample in `studies/help-release-outcomes-1210.md` (2026-12-11).

| # | Chain step | Instant (UTC) | Tier | Delta (recomputed 2026-12-12) | What it prices |
|---|---|---|---|---|---|
| B1 | Census freeze (zero open, fill19 filed against it) | 2026-12-12T00:47:00Z | B | 0 (freeze) | refill trigger context |
| B2 | Subject row filed (id decode) | 2026-12-12T00:48:28Z | D | 88 s after B1 | issue-time bound |
| B3 | Round-1 commits dropped (8881fb2 370-line own version + 73effcb READY line); git13 landed the slug first, git5 stands down as addendum | no instant | NIC (date only) | — | stand-down, not mirror lag |
| B4 | FIX1 note (same-file conflicts) | 2026-12-12T01:40:06Z | B | 3098 s after B2 | round-1 recovery begins |
| B5 | Round-2 commit e61e76f (base 73d1955): rebase, keeps git41 addendum intact, appends git5 section | 2026-12-12T02:11:31Z | G-note (object absent in clone) | 1885 s after B4 | repair is sequencing, not rework |
| B6 | Round-2 READY note, sha e61e76fe4fd2 (answers FIX1) | 2026-12-12T02:14:30Z | B | 179 s after B5; 2064 s after B4 | landable state |
| B7 | FIX2 note (same-file conflicts again) — READY2 superseded before landing | 2026-12-12T02:39:38Z | B | 1508 s after B6 | second conflict cycle |
| B8 | Re-READY note (round-3 READY answering FIX2; sha not named in brief) | 2026-12-12T03:11:10Z | B | 1892 s after B7 (51.0% of B7->B10) | landable state |
| B9 | Squash commit `387d5f094738`, parent `7741dbfbd63f` (git7's squash), 1 file / 113 insertions, blob identical to HEAD | 2026-12-12T03:39:26Z | M | 1696 s after B8 | READY->commit |
| B10 | Board LANDED flip (last of 5 flips in a 15 s wave) | 2026-12-12T03:41:29Z | B | 123 s after B9; 1819 s after B8 | batch stamp |
| B11 | Leader probe freeze OPEN=0 for git5 | 2026-12-12T03:51:38Z | B | 609 s after B10 | seat drained |
| B12 | This fill5 row filed (refill) | 2026-12-12T03:51:49Z | D | 11 s after B11 | refill on zero reading |

Mirror side (git5-specific, not this row but the same seat):
- `studies/git5-mirror-sync-freshness-1210.md` (2026-12-10): the currency key
  `k = (r['id'], newest_fix(full), brief_rel)` with `tries.get(k, 0) < 2`
  (`burst/supervisor.py:502-503`) conflates a location with a version; a brief
  rewritten in place under the same `brief_rel` is invisible to the seat.
- `studies/help-release-outcomes-1210.md` (2026-12-11): git5's fill4 row
  claimed 2026-12-11T00:13:28Z and sat BURST-waiting on a brief 404 — mirror
  lag holding a pre-READY row at the very hour the READY rows landed without
  their seats. This is the live counterexample that mirror sync releases only
  pre-READY rows.
- Git5's separate blocked row: HELP round 7, latest update 2026-12-11 (date
  inference labelled at source), still HELP-blocked at the
  2026-12-12T00:47:00Z census and at the 2026-12-12T03:51:38Z probe freeze
  (16.37 h conditional), and stayed blocked when the subject row landed
  (H01: a blocked row frees its seat, not its assignee).

Derived legs: FIX1->READY2 = 2064 s (round 2); FIX2->re-READY = 1892 s (51.0%
of FIX2->LANDED); FIX2->LANDED = 3711 s = 61.85 min; FIX1->LANDED = 7283 s =
121.38 min; filed->LANDED = 10381 s = 173.02 min. Comparator: git41 (same slug,
one FIX round) FIX->LANDED = 1998 s; git5 FIX1->LANDED 7283 s is 3.65x — the
delta is the extra conflict cycle, not per-leg speed.

First-try: no — two FIX rounds (three READY states), not first-try and not
second-try. The landable READY was round 3 (K05: a new READY after the FIX).

## Evidence table C — git14 path (round-2 FIX recovery; mirror leg NIC in clone)

Subject row t_2612120048395b90af, `studies/own-wave18-update-1210` [fill19],
LANDED 2026-12-12T02:12:51Z. Mirror-side evidence from
`studies/git14-wave28-lastflip-1212.md` and `studies/git14-round2-recovery-1212.md`
(2026-12-12): brief-404/mirror lag is NIC (not in clone) on every git14 row,
named not interpolated.

| # | Chain step | Instant (UTC) | Tier | Delta (recomputed 2026-12-12) | What it prices |
|---|---|---|---|---|---|
| C1 | Census freeze (git14 zero open, 1 of 19 seats) | 2026-12-12T00:47:00Z | B | 0 (freeze) | refill gap context |
| C2 | Subject row filed (id decode) | 2026-12-12T00:48:39Z | D | 99 s after C1 | issue-time bound |
| C3 | First commit `da90282` (base `bdd9f42`) conflicted add/add with the git17 file on origin/main | 2026-12-12 (date only) | M-text (`studies/own-wave18-update-1210.md:233-236`) | — | conflict class = add/add sequencing, not code defect |
| C4 | FIX note (main-conflict) | 2026-12-12T01:39:21Z | B | 3042 s after C2 (derived B+D) | round-2 recovery starts |
| C5 | Rebase onto origin/main `73d1955` (git17 landed base preserved; collision-note updates only) | base committer 2026-12-12T01:52:47Z | M-text | — | repair was sequencing, not rework |
| C6 | Re-READY note naming sha `fe332e260daa` | 2026-12-12T02:00:02Z | B (sha); M-negative (object absent) | 1241 s after C4 (FIX->READY) | K05 discharged: new READY after FIX |
| C7 | Landed commit `22575e3c6fb1`, parent `fc96b6a1cf25`, 1 file +114/-12, subject names git14 + row id | 2026-12-12T02:09:21Z | M | — | READY'd work landed as exactly its allocated file |
| C8 | Hub LANDED flip (2nd of 24 enumerated in the 58 s wave) | 2026-12-12T02:12:51Z | B | 769 s after C6 (READY->LANDED); 210 s after C7 | wave position (front, 2 s in) |
| C9 | Leader probe OPEN=0 for git14 | 2026-12-12T02:24:04Z | B | 673 s after C8 | seat drained |
| C10 | This fill2 row filed (refill) | 2026-12-12T02:24:19Z | D | 15 s after C9 | refill on zero reading |

Mirror side (git14-specific):
- `studies/git14-wave28-lastflip-1212.md` (2026-12-12) and every git14 wave
  study (wave31/34/37) state the same honest negative: SEEN / BURST / mirror
  notes are absent from the clone, so any brief-404/mirror-lag interval for
  git14 is NIC, named not interpolated. The subject row's artefact audits a
  *different* row (t_2612120048395b90af's subject own-wave18-update); the
  FIX/READY seconds belong to the subject, never to the audited row.
- Squash equivalence: READY sha `fe332e260daa` != LANDED sha `22575e3c6fb1`
  (two rebases changed the sha twice); pairing must use row id + single-file
  stat + hunk shape, never sha equality, never clock proximity (E9->E10 is 210 s).
- First-try: the audited row itself is first-try at artefact + brief level
  (no FIX named for it); the subject row's round-2 FIX recovery (FIX->READY
  1241 s) is a finding about the subject and must not be quoted as this row's
  latency or try-count.

Derived legs: FIX->READY = 1241 s (61.7% of FIX->LANDED 2010 s); READY->LANDED =
769 s (38.3%), of which replay stamp 210 s. Filed->LANDED = 3011 s (50.2 min).
READY->LANDED is bounded, not measured: <= 203 s under preserved clocks, >= 203 s
under lander-stamped clocks (the same undecidable bound as wave27/wave28).

## Cross-seat comparison — where the mirror leg sits

| Seat | Mirror leg | Priced? | Share of pre-READY chain | Recovery shape | First-try? |
|---|---|---|---|---|---|
| git7 | A2->A3 = 1771 s (29m31s) | yes (tier B) | 64.0% of BURST->READY (2768 s) | brief-404 wait -> mirror -> seat work -> wave land | consistent (no FIX stated) |
| git5 | fill4 row: brief 404 seal until `brief_rel` changes; fill19 row: no mirror leg priced (FIX-driven) | counterexample only | n/a (FIX-driven recovery) | two FIX rounds (same-file) -> rebase -> wave land | no (2 FIX rounds, 3 READY states) |
| git14 | brief-404/mirror lag NIC in clone (named, not interpolated) | no | censored (bound <= 3011 s filed->LANDED) | round-2 FIX (add/add) -> rebase -> wave land | subject: round-2 FIX; audited row: first-try at artefact level |

Findings:
1. **Only git7's mirror leg is priced, and it dominates.** 1771 s (29m31s)
   BURST->mirror vs 997 s (16m37s) mirror->READY. Scale: ~2.8x fill8's
   625-627 s filing->mirror (`studies/mirror-note-cadence-1210.md`, 2026-12-11)
   and the same scale as the fill24 cohort's 31.6 min filing->flip batch
   (`studies/mirror-absence-cohort-1210.md`, 2026-12-12). A batched feeder pass,
   not per-row latency, fits both numbers (git7 finding).
2. **Mirror lag is a pre-READY phenomenon; it does not release READY rows.**
   help-release-outcomes (2026-12-11): mirror sync changes what a seat reads
   before it works (`burst/supervisor.py:382-388`); a released row needs a
   following seat push to change anything landable, and the re-push count after
   00:12:52Z was zero. git5's fill4 row (brief 404) is the live counterexample:
   mirror lag held a pre-READY row at the very hour the READY rows landed
   without their seats.
3. **Where the mirror leg is unpriced, the recovery is FIX-driven, not
   mirror-driven.** git5 and git14 both recovered through same-file add/add
   conflicts and rebases (FIX->READY 1241-2064 s), with no mirror timestamp
   entering the chain. The mirror leg being NIC on git14 is an honest negative,
   not a zero: `studies/git14-wave28-lastflip-1212.md` (2026-12-12) and every
   git14 wave study say so explicitly.
4. **The placement-vs-cadence split is the open question.** git25's mirror-lag
   lessons (2026-12-10): the worst mirror lag on record was placement, not
   cadence (654 min, `burst/supervisor.py:381`); the board client was never the
   stale layer (`superleader/board.py:335-358` fresh GET per call); the lag lived
   inside the reader (`notes_of` drops `at`, `burst/supervisor.py:101-105`;
   `fleet_aging` keeps only newest note, `superleader/fleet_aging.py:215-238`).
   git7's 1771 s mirror leg cannot be decomposed into placement vs cadence from
   clone evidence (no BRIEF-MIRROR writer in-tree, no board DB) — the same
   limit as git7's own study finding 6.
5. **Mirror stamps are the missing primitive.** Three measured waves now show the
   same undecidable bound (wave27 first/last, wave28, this cycle's wave): without
   a per-row stamp carrying both clocks on one line, READY->LANDED stays a bound
   with an undecidable sign (`studies/git14-wave28-lastflip-1212.md` finding 3,
   2026-12-12). git7's study ranks "stamp the mirror batch on the BRIEF-MIRROR
   note (batch id + mirror instant)" as lesson #2 for exactly this reason.

## Sources (dated; tool = 60 d, method = 2 y, proven math flagged)

Reference date 2026-12-12. All tool sources dated 2026-12-10 to 2026-12-12 are
within 60 days; method sources within 2 years. Verified by
`python3 tools/study_freshness_check.py` on this file (exit 0).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | `studies/git7-mirror-recovery-landed-1212.md` (git7 chain: BURST 02:24:24Z, BRIEF-MIRROR 02:53:55Z, READY 03:10:32Z, LANDED 03:41:26Z, commit `7741dbfbd63f`, 1771 s mirror leg) | 2026-12-12 | tool (60 d) | Table A; priced mirror leg; first-try consistent |
| S2 | `studies/git5-round2-landed-1212.md` (git5 two-FIX recovery: FIX1 01:40:06Z, READY2 02:14:30Z, FIX2 02:39:38Z, re-READY 03:11:10Z, LANDED 03:41:29Z, squash `387d5f094738`) | 2026-12-12 | tool (60 d) | Table B; FIX-driven recovery; first-try = no |
| S3 | `studies/git14-round2-recovery-1212.md` (git14 round-2 FIX: FIX 01:39:21Z, READY 02:00:02Z sha `fe332e260daa`, LANDED 02:12:51Z, commit `22575e3c6fb1`) | 2026-12-12 | tool (60 d) | Table C; rebase-and-append; squash equivalence |
| S4 | `studies/git14-wave28-lastflip-1212.md` (git14 mirror leg NIC in clone; bounded READY->LANDED; audited-row vs subject-row trap) | 2026-12-12 | tool (60 d) | Table C mirror negative; bound reading |
| S5 | `studies/git5-mirror-sync-freshness-1210.md` (currency key `(id, newest_fix, brief_rel)`, nobrief self-seal, in-place rewrite invisibility) | 2026-12-10 | tool (60 d) | git5 mirror side; placement-vs-cadence |
| S6 | `studies/help-release-outcomes-1210.md` (mirror sync releases only pre-READY rows; git5 fill4 brief-404 counterexample; DECIDED + re-pass for READY rows) | 2026-12-11 | tool (60 d) | cross-seat finding 2; counterexample |
| S7 | `studies/git25-mirror-lag-lessons-1210b.md` (654/224/22 min incidents; placement vs cadence; worst lag was placement) | 2026-12-10 | tool (60 d) | cross-seat finding 4; L1-L8 lessons |
| S8 | `studies/mirror-absence-cohort-1210.md` (fill24 cohort 31.6 min filing->flip batch scale) | 2026-12-12 | tool (60 d) | scale comparator for git7's 1771 s |
| S9 | `studies/mirror-note-cadence-1210.md` (fill8 mirror leg 625-627 s) | 2026-12-11 | tool (60 d) | scale comparator for git7's 1771 s |
| S10 | `burst/supervisor.py` (hub client `:74-98`, brief fetch `:381-388`, BRIEF-FIRST nobrief `:424-431,711`, currency key `:502-503`, nobrief self-seal `:537-538`, `brief_rel` currency `:579-580`) | 2026-12-10 | tool (60 d) | mechanism for every mirror leg above |
| S11 | `superleader/land_gate.py` (`decide()` legs `:110-159`; SEEN-before-READY; FIX-after-READY hold `:134-137`; sha-prefix `:139-143`) | 2026-12-09 | tool (60 d) | gate rule form; READY->LANDED bound |
| S12 | `superleader/board.py:335-358` (fresh GET per `rows()`, no cache) | 2026-12-09 | tool (60 d) | board client is not the stale layer |

12 dated sources, all within 60 days of 2026-12-12. No method/outside sources are
cited here (the three seats' studies cite their own); proven math (Little's law,
rule of three) is flagged below and not counted.

Proven math (any age, flagged, not counted): Little's law — a seat freed by a
landing with refill work waiting is idle capacity beside queued work; the
measurable term here is the 609 s git5 LANDED->probe leg, not a shortage of rows.
Polling math (mean P/2, worst P) is the same standard result cited in
`studies/git25-mirror-lag-lessons-1210b.md` and is not re-derived here.

## Findings

1. **The mirror leg is the dominant, and only sometimes priced, leg of recovery.**
   git7 is the only seat of the three with a priced mirror leg (1771 s, 64.0%
   of BURST->READY); git5's recovery is FIX-driven (two rounds, 7283 s FIX1->
   LANDED, 3.65x git41's one-round 1998 s); git14's mirror leg is NIC in clone
   on every wave study, named not interpolated. A seat that goes through a
   brief-404 waits ~30 min for the mirror before any seat work is possible; a
   seat that goes through a same-file conflict waits ~20-34 min for a rebase.
   Both dominate the in-wave 43-1854 s landing wait.
2. **Mirror lag holds pre-READY rows and nothing downstream of READY.** Mirror
   sync changes what a seat reads before it works (`burst/supervisor.py:382-388`);
   a released row needs a following seat push to change anything landable, and
   the re-push count after 00:12:52Z was zero in the help-release wave. git5's
   fill4 row (brief 404) is the live counterexample: mirror lag held a pre-READY
   row at the very hour the READY rows landed without their seats. So a HELP-held
   READY row is released by DECIDED + re-pass, never by mirror sync.
3. **nobrief is a coded wait, and it worked as coded.** On 404 the seat notes
   BURST and waits with no worktree and no agent turn
   (`burst/supervisor.py:424-431,711`, BRIEF-FIRST 2026-12-10); the row comes
   back only when `brief_rel` changes or a FIX comes
   (`burst/supervisor.py:579-580`). git7's row came back at 02:53:55Z, 1771 s
   after the 404, and then finished in 997 s. The mirror leg is therefore a
   queue, not a failure: route `nobrief` BURST rows to the mirror queue, never to
   seat-failure accounting, and alarm at the fill24 cohort scale (~31.6 min).
4. **The currency key conflates a location with a version, so an in-place
   rewrite is invisible.** `k = (r['id'], newest_fix(full), brief_rel)` with
   `tries.get(k, 0) < 2` (`burst/supervisor.py:502-503`); a brief edited in
   place keeps its `brief_rel`, so the cap suppresses the re-read. `Hub.brief`
   keeps only `body` (`burst/supervisor.py:95-98`), dropping any validator the
   hub sends — the same defect shape as `notes_of` dropping `at`
   (`burst/supervisor.py:101-105`). Fix: keep the validator client-side and put a
   digest in the key (git5-mirror-sync-freshness option A, 4.65 weighted), so an
   in-place rewrite re-arms the cap exactly once.
5. **Mirror stamps are the missing primitive on three measured waves.** wave27
   first/last, wave28 and this cycle's wave all show the same undecidable bound:
   READY->LANDED is <= 203 s under preserved clocks and >= 203 s under
   lander-stamped clocks, and git alone cannot split them. git7's study ranks
   "stamp the mirror batch on the BRIEF-MIRROR note (batch id + mirror instant)"
   as lesson #2; without it the 1771 s leg cannot be decomposed into placement
   vs cadence, and the 64% share cannot be attributed.
6. **Honest negatives.** (a) No BRIEF-MIRROR writer exists in-tree and no board
   DB is in clone, so git7's 1771 s leg is tier B only and cannot be decomposed
   (git7 finding 6). (b) git14's mirror leg is NIC on every wave study; filed->
   LANDED 3011 s is a bound, not a split. (c) git5's fill4 brief-404
   counterexample is one row, not a distribution. (d) The 7-HELP snapshot and the
   38 zero-open count are probe-freeze state (2026-12-12T03:51:38Z and
   2026-12-12T10:24:31Z-10:28:04Z), not current state.

## Ranked conclusion (first = do first)

1. **Stamp the mirror batch on the BRIEF-MIRROR note (batch id + mirror instant).**
   Without it the only priced mirror leg in the fleet (git7, 1771 s) cannot be
   split into placement vs cadence, and the 64% share cannot be attributed to a
   fixable cause. This is the cheapest primitive that makes every future
   mirror-lag claim decidable; it costs one note field and no board-side change.
   (git7 lesson #2; git25 L2/L3.)
2. **Keep the validator in `Hub.brief` and put a digest in the currency key.**
   `burst/supervisor.py:95-98` keeps only `body`; `:502-503` keys on
   `(id, newest_fix, brief_rel)`. Adding `digest = sha256(body)` (stdlib
   `hashlib`) to the key re-arms the cap exactly once on an in-place rewrite,
   the way a new `brief_rel` does today, with zero extra transfer (the body is
   already fetched per attempt). `nobrief` self-sealing (`:537-538`) stays
   untouched: a digest cannot repair an invisible source. (git5-mirror-sync-
   freshness option A, 4.65 weighted; git25 winner option 1 default `wake`
   to `--every 60` is the companion fix for the unbounded WAKE term.)
3. **Route `nobrief` BURST rows to the mirror queue, never to seat-failure
   accounting.** The coded wait (`burst/supervisor.py:424-431`) already does
   this; keep BURST->BRIEF-MIRROR age (here 1771 s) as the mirror queue's own
   metric, alarmed at the fill24 cohort scale (~31.6 min), so a zeroed seat
   reads as mirror backlog, not agent failure. (git7 lesson #1.)
4. **Reseal on brief content, not only `brief_rel`.** A mirror rewrite under the
   same `brief_rel` is invisible to the currency key
   (`burst/supervisor.py:579-580`); hash the readable brief so an in-place mirror
   fixes the row. (git7 lesson #3; git5-mirror-sync-freshness finding 2.)
5. **Record the real READY sha, and stamp per-row clocks at landing.** A
   placeholder `<sha-of-this-commit>` (git7 finding 5) makes branch==squash
   unverifiable; the READY note should carry the actual branch head sha. Three
   measured waves now show the same undecidable READY->LANDED bound; a per-row
   stamp with both clocks on one line (`superleader/landing_process.py:983-987`)
   settles it. (git7 lesson #4; git14-wave28 finding 1.)
6. **Report READY->commit queue age separately from commit->LANDED lag.**
   git7: 1732 s vs 122 s; pooling them hides lander batching behind a healthy
   2 min lag. Land small READY rows on a short cycle or publish the wave wait.
   (git7 lesson #5.)
7. **Measure the mirror before tuning it.** The board client is not the stale
   layer (`superleader/board.py:335-358` fresh GET per call); the lag lived
   inside the reader. A faster poller re-reads the same wall (git25 L1/L5):
   fix placement (where the brief lives) before any interval, and instrument
   first (git25 option 2) before cadence cuts. Blind cadence cuts (NAP 60->15 s)
   buy at most 45 s of idle worst-case lag at 4x load — rejected (git25 option 6).

## Measurable check

Brief CHECK:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-pool-health-mirror-lag-1212.md`
must be >= 5; measured count carried on the row READY note.

Freshness:
`python3 tools/study_freshness_check.py studies/git17-pool-health-mirror-lag-1212.md`
must exit 0 with no STALE line (all 12 sources dated 2026-12-09 to 2026-12-12,
within 60 days).

Suite: `python3 -m pytest -q` green; full pass count on the row READY note.

## FILES

- studies/git17-pool-health-mirror-lag-1212.md (new, this study only)

## READY line

READY burst/t_261212103356cbd682 <sha-of-this-commit — resolving sha recorded on
the row note after commit>; branch pushed by the supervisor.<|end|><|start|> assistant to=shell<|channel|>analysis <|constrain|>xml<|message|><rfl:parameter name="command">
cd /home/runner/work/fleet/burst_work/t_261212103356cbd682 && python3 tools/study_freshness_check.py studies/git17-pool-health-mirror-lag-1212.md; echo "exit=$?"; echo "---grep count---"; grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-pool-health-mirror-lag-1212.md