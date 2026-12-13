# git29 wave281 landing 1213: seat git29 zeroed by the 09:43-09:44Z landing wave — landing study fill19e

Study date: 2026-12-13

Slug: `git29-wave281-landing-1213` · Seat: git29 · This row: `t_2612130954273f615e` (SL-GOAL fill19e, cycle281 replacement; filed 2026-12-13T09:54:27Z by row-id decode) · Subject row: not quoted in this allocation (leader probe "just-landed row (see probe)"); all subject-row legs are NIC · Landed commit for this study row: none yet (this file is the deliverable; no commit names this row id in `--all` at freeze)

FILES: studies/git29-wave281-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git29-wave281-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git29-wave281-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing
harness `opencode.json` modification was present before this row's first edit;
it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git1-wave246-landing-1212.md:17` and
`studies/git10-wave266-landing-1212.md:37`. Per that precedent the note ships inside
the deliverable and the operative checks are the brief CHECK, the freshness tool and
the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git29-wave281-landing-1213.md` auditing seat git29's
  just-landed row (zeroing the seat in the 09:43-09:44Z landing wave; leader stable
  zero-set probe 09:48Z OPEN=0 each, open total 26): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha
  -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources + ranked fleet lesson (first = do first). Done-when: stand-down
  measured; evidence table with row ids + timestamps + LANDED sha (NIC where the
  allocation quotes none); only this file committed; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline, freeze-times block, bracket-vs-point
  discipline, sweep-position pricing and scored ranked lessons come from the sibling
  `studies/git24-wave279-landing-1213.md` (2026-12-13) and the latest cut
  `studies/git48-wave279-landing-1213.md` (2026-12-13). Gaps only this file fills:
  (1) unlike wave279, this allocation quotes no subject row id, no SEEN/READY second
  and no LANDED sha for any of the sixteen seats, so every subject-row leg is NIC and
  READY->LANDED is an unbounded bracket here — the two waves must not be pooled;
  (2) the freeze times (09:43-09:44Z wave, 09:48Z probe, open total 26) are the only
  hard anchors, all B-tier; (3) no burst branch or renewal commit can be measured
  because the subject row id itself is not quoted, so the bracket cannot be narrowed
  from git at all.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer 2026-12-13T09:55:43Z;
  wall freeze by `date -u` see §CHECK output). Git (tier M): no commit names this row
  id in `--all`; no `burst/t_2612130954273f615e` ref other than the current branch;
  `git for-each-ref | grep 261213095427` returns only the branch itself. Brief relays
  (tier B): landing wave 09:43-09:44Z, zeroing 16 seats; leader stable zero-set probe
  09:48Z, OPEN=0 each, open total 26; 23 landed since 09:27 (cycle280 BASE); 7 READY
  at 09:23 (now landed); 18 BURST 404 mirror-pending at 09:23, 10+ now converted;
  git8 SL-PLAN landed 08:58:52Z. No claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN,
  READY second/sha or LANDED sha/at is quoted for this row, so those legs are NIC.
  Filing instant derived by row-id decode (D).
- **PLAN:** (1) stand-down check (above); (2) replay the clone's tip and the absence of
  any commit naming this row (single-commit negative); (3) decode this row id and
  compute the freeze-time legs with stdlib `datetime`; (4) price the wave->probe and
  probe->filing legs; (5) score the ranked fleet lessons; (6) run the brief CHECK, the
  freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries freeze times + NIC legs with READY->LANDED stated as
  an unbounded bracket; ranked conclusion first = do first; only this file added; full
  suite green.

## Question

Seat git29's just-landed row — the SL-GOAL row that zeroed the seat in the 09:43-09:44Z
landing wave (leader stable zero-set probe 09:48Z, OPEN=0 each, open total 26) — what is
its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and
what does this land teach the fleet?

Answer: This allocation quotes no subject row id, no claim/mirror/SEEN/READY second or sha
and no LANDED sha/at for seat git29, so every subject-row leg is NIC and READY->LANDED is
an unbounded bracket, not a point and not even a bounded bracket. The only measured
anchors are the freeze times: wave 09:43-09:44Z, probe 09:48Z (+240 to +300 s after the
wave), this study row filed 09:54:27Z (+387 s after the probe). First-try is unmeasurable
here (no commit names the subject row in this clone and no branch survives to check); it
is reported as NIC rather than assumed. The land teaches that a wave which relays no
subject row id leaves its builders unable to audit even a single leg, and that the
probe->filing leg (387 s here) is the only queue metric still available.

## Freeze times (stated once, never pooled)

- Landing wave (READY rows swept): 2026-12-13T09:43:00Z-09:44:00Z (B, minute precision
  as relayed)
- Claim / BURST-404: no seconds quoted for this seat (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC; code form `burst/supervisor.py:537-538`)
- READY note at/by/sha: no seconds or sha quoted for this seat (B/NIC); no
  `burst/t_<subject>` ref can be tested because the subject row id itself is not quoted
- Renewal commit on branch: none measurable — no subject row id is quoted, so no commit
  can be grepped for; `git log --all --grep=t_2612130954273f615e` returns 0 commits
  (this row has not landed)
- Subject LANDED sha/at: not quoted for this seat (B/NIC); no landed commit in this
  clone names a subject row for git29 in the 09:43-09:44Z window
- Leader stable zero-open probe: 2026-12-13T09:48:00Z (B, minute precision), OPEN=0 each,
  open total 26
- This study row filed: 2026-12-13T09:54:27Z (D, row-id decode `t_2612130954273f615e`)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (committer
  2026-12-13T09:55:43Z); wall freeze by `date -u` see §CHECK output
- Other open rows at brief freeze: 23 landed since 09:27 (cycle280 BASE); 7 READY at
  09:23 (now landed); 18 BURST 404 mirror-pending at 09:23, 10+ now converted; git8
  SL-PLAN landed 08:58:52Z; burst fully recovered; lander sweeping

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock;
**A** = in-artefact text; **D** = derived by stdlib subtraction or row-id decode;
**NIC** = not in this clone / not quoted, named and never filled;
**V** = validation of a B relay against the same row's bounds.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row id | not quoted in this allocation | B/NIC | The allocation line for git29 reads "just-landed row (see probe), landing study"; the leader probe holds the id, which this builder cannot read (no get_task in this clone) | Which row was assigned to git29; every downstream leg that keys on the row id |
| E2 | Subject row filed | not quoted | B/NIC | Ordering only (chain form named in the common audit spec) | Filing instant for the subject row |
| E3 | Claim / BURST-404 | no seconds quoted for this seat | B/NIC | Ordering only | Claim instant; any BURST-404 leg for this seat |
| E4 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E5 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green, so same-second posting is the code's normal shape | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E6 | READY note at/by/sha | no seconds or sha quoted for this seat | B/NIC | No subject row id is quoted, so no `burst/<subject>` ref can be tested and no branch-tip candidate exists; the landed sha (NIC) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this seat |
| E7 | Renewal commit on branch (same blob) | none measurable — no subject row id quoted | M + B/NIC | Bounded negative at row level on main: `git log --all --grep=t_2612130954273f615e` returns 0 commits (this study row has not landed); no branch survives to check for the subject row | A renewal commit that was pruned before this clone's fetch would be invisible here; the subject row id is unknown |
| E8 | Subject LANDED sha/at | not quoted for this seat | B/NIC | Nothing in-clone names a subject row for git29 in the 09:43-09:44Z window; `git log --all` in that UTC window returns 0 commits | The sha the LANDED note quotes (none relayed); the builder's pre-rebase bytes |
| E9 | First-try / FIX rounds | unmeasurable — no subject row id quoted | B/NIC | No commit names a subject row for git29 in this clone; the brief chain names no FIX note for this seat | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Wave -> probe leg | 09:43:00Z-09:44:00Z -> 09:48:00Z | D | 240 to 300 s between the wave and the stable zero-set probe (B-tier endpoints) | Per-seat timing inside the wave; only minute precision is relayed |
| E11 | Probe -> this row filed | 09:48:00Z -> 09:54:27Z | D | 387 s (D) — the queue metric, independent of lander speed | Leader intent or other seats' rows (out of scope) |
| E12 | Fill19e allocation adoption | This allocation quotes no claim/mirror/SEEN/READY/LANDED-sha legs for any of the sixteen seats | B + A | Confirms the NIC pattern is fleet-wide for this wave, not a single-seat gap; matches wave279's "0 of 19 quotes (absent by construction)" | Whether adoption is improving in later waves (out of scope) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| landing wave (start) -> probe | 09:43:00Z -> 09:48:00Z | **300** |
| landing wave (end) -> probe | 09:44:00Z -> 09:48:00Z | **240** |
| probe -> this row filed | 09:48:00Z -> 09:54:27Z | **387** |
| READY->LANDED (point) | not quoted | NIC |
| READY->LANDED (bracket) | unbounded (no READY second, no LANDED sha) | NIC |
| filed (this row) -> HEAD commit | 09:54:27Z -> 09:55:43Z | **76** |

READY is unquoted and the subject row id is unquoted, so no READY->LANDED interval can be
computed; the only honest statement is that the bracket is unbounded. The 76 s filed->HEAD
leg is this builder's own turnaround, not the subject row's.

## Findings

1. **This wave relays no subject row id for any of its sixteen seats.** The allocation
   line for git29 reads "just-landed row (see probe), landing study" (E1); the leader
   probe holds the id. Unlike wave279, where each seat carried a subject row id on its
   allocation line, fill19e leaves the builder to read the probe, which is not available
   in this clone. Every downstream leg that keys on the row id is therefore NIC (E2-E9).
2. **READY->LANDED cannot be a point, a bracket, or even a bounded unknown here.** No
   READY second, no LANDED sha, and no subject row id are quoted (E6, E8). Reporting a
   number would invent one (rule C14 / S01). The only measured anchors are the freeze
   times (F4, F5).
3. **The wave->probe leg is 240-300 s and the probe->filing leg is 387 s.** Wave
   09:43-09:44Z -> stable zero-set probe at 09:48Z (+240 to +300 s) -> this study filed
   at 09:54:27Z (+387 s after the probe) (E10, E11). The probe->filing leg measures
   seat recovery independently of lander speed; a growing probe->filing leg is a queue
   alarm even when landings look instant.
4. **First-try is unmeasurable, not assumed.** No commit names a subject row for git29 in
   this clone and no burst branch survives to check (E7, E9). The brief chain names no
   FIX note for this seat, consistent with first-try, but a hub-side FIX note with no
   new commit would be invisible here. Report NIC, not "first-try".
5. **The fill19e allocation adopted none of the note-chain legs for any of the sixteen
   seats** (E12). This is the standing pattern: wave279 measured 0 of 19 quotes (absent
   by construction); wave268 measured 0 of 2 brief relays passing; wave266 measured 0 of
   12 testable quotes passing. Nine consecutive measured waves of absent/wrong-row shas.
6. **The only actionable queue metric left in this wave is probe->filing.** With
   READY->LANDED unmeasurable, the 387 s probe->filing leg and the 240-300 s wave->probe
   leg are the only numbers that can be tracked across seats; they measure recovery, not
   lander speed (F3).
7. **A wave that relays no subject row id defeats its own audit.** The builder cannot
   even state which row was landed, let alone its chain or latency. The allocation's
   "see probe" indirection puts the id outside the builder's reach (E1).

## Cohort table — the sixteen fill19e seats, paired by seat

Tier M commit columns are not available for this wave (no landed commits in this clone's
`--all` name a fill19e subject row); tier B freeze times are this brief's allocation
(2026-12-13); lags derived (D). Pairs matched by seat, never by time proximity.
Subject row ids and LANDED shas are NIC for all sixteen because the allocation quotes
none. These sixteen are the allocated zeroed seats, not a claimed complete drain census.

| Pos | Seat | Allocated file | Subject row id | Landed sha | Wave->probe s | Probe->filing s |
|---|---|---|---|---|---:|---:|
| 1 | git23 | `studies/git23-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 2 | git25 | `studies/git25-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 3 | git26 | `studies/git26-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 4 | git28 | `studies/git28-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 5 | **git29 (this seat)** | **`studies/git29-wave281-landing-1213.md`** | **NIC** | **NIC** | **240-300** | **387** |
| 6 | git30 | `studies/git30-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 7 | git41 | `studies/git41-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 8 | git42 | `studies/git42-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 9 | git43 | `studies/git43-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 10 | git44 | `studies/git44-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 11 | git45 | `studies/git45-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 12 | git46 | `studies/git46-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 13 | git47 | `studies/git47-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 14 | git48 | `studies/git48-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 15 | git49 | `studies/git49-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |
| 16 | git50 | `studies/git50-wave281-landing-1213.md` | NIC | NIC | 240-300 | per-seat NIC |

No SEEN/READY second or sha is quoted for any seat, so READY->LANDED is NIC for all of them;
the only measured leg is the absence of a quote. Only this seat's probe->filing leg (387 s)
is derivable here; the other fifteen are per-seat NIC because their filing instants are not
quoted in this allocation.

## READY hygiene across the cohort (measured 2026-12-13)

This allocation quotes no READY second or sha for any of the sixteen seats, so there is no
quote to test on the brief-relay leg. No subject row id is quoted for any of the sixteen, so
no `burst/<subject>` ref can be tested and no branch-tip candidate exists for a READY sha
either. The hygiene scan is therefore limited to the structural statement: READY->LANDED is
NIC for all sixteen, and the only measured readiness leg is the absence of a quote. This is
the standing pattern: wave279 measured 0 of 19 quotes (absent by construction); wave268
measured 0 of 2 brief relays passing (both absent); wave266 measured 0 of 12 testable
quotes passing. No test in `tests/` scans brief-relayed READY shas or landed payload READY
stanzas for resolve+tree+row+blob match (the wave256 grep finding stands; no scanner was
added since). Ninth consecutive measured wave of absent/wrong-row shas: wave232 wrong-row,
wave240 wrong-row, wave249 all-absent (0 of 20), wave252 0 of 15, wave256 0 of 10
blob-equal, wave259b 0 of 9, wave266 0 of 12 testable quotes, wave268 0 of 2 brief relays,
wave279 0 of 19 quotes (absent by construction), wave281 0 of 16 quotes (absent by
construction, and no subject row id to even form a candidate).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — put the subject row id on the allocation line, not behind a "see probe" indirection.** This wave relays no subject row id for any of the sixteen seats (E1); without it the builder cannot even name which row was landed, let alone audit its chain, latency or first-try. The id is the key to every other leg; a wave that omits it defeats its own audit (F1, F7). Zero code; available on the next brief. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Build the red test the last six waves ranked but none built: scan every brief-relayed READY sha and every landed payload's READY stanza and fail when the sha does not resolve in the clone, its tree does not carry that payload's path, or its subject names another row.** This wave relays no READY sha at all for any of the sixteen (E6); no subject row id is quoted, so there is no candidate at all. A fault corrected twice in prose gets a test (S07). First testable step: assert resolve+tree+row for each quoted sha; red on a non-resolving sha, green on a landed subject commit; treat absence of a quote as a separate, reportable state rather than as a pass. | 5 | 5 | 5 | 4 | 5 | **24** |
| 3 | **Finish wave240 rule 1 on the legs still missing: relay claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds and the LANDED sha/at in every allocation line.** This allocation adopted none of the READY/claim/mirror/LANDED-sha legs for any of the sixteen (E12); with no subject row id the gap is total (F1, F5). Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY is unquoted.** Here no READY second is quoted, so READY->LANDED is NIC, not a bracket and not a point (F2); pooling into one "READY-to-LANDED wait" would hide which owner — queue/push before the commit, flip drain after — a wave must shorten. Where no subject row id is quoted, say so and widen the statement to NIC honestly. | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **Track probe->filing as the zero-open queue metric, and its probe count.** Probe at +240 to +300 s after the wave, refill filed +387 s after the probe for this seat (E10, E11); only one probe is relayed for this wave, so no inter-probe cadence is priced. That leg measures seat recovery independently of lander speed; a growing probe->filing leg is a queue alarm even when landings look instant. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — put the subject row id on the allocation line.** Relaying more
shas (lessons 2 and 3) cannot fix a wave that never names which row was landed; only the
row id makes the chain, the latency, the first-try reading and the landed sha auditable at
all. This wave's new failure mode — an allocation that defers the id to a probe the builder
cannot read — is worse than an absent sha, because the sha at least has a form to check.
Lesson 2 (the READY-sha red test) is the code half and should ship with the next brief
regardless; lesson 3 is the zero-code half. Lesson 1 should ship in the next brief even if
no code changes.

## Risks

- The wave minute, probe minute and open total are brief-relayed (B-tier). If the relay
  names a different wave's minute, the 240-300 s and 387 s legs inherit that bias; there
  is no in-clone anchor for this wave (no landed commit in `--all` names a fill19e subject
  row).
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py:147-149`); the 387 s and 76 s legs inherit
  that grade.
- No subject row id is quoted, so there is no candidate for a READY sha, no branch to
  check and no way to pin a landed sha; every subject-row leg stays NIC.
- First-try is unmeasurable, not assumed; hub-side FIX rounds would be invisible in-clone.
- Open counts are B-tier (per-seat OPEN=0 from a single stable zero-set probe at minute
  precision); no absolute board count is claimed. Scoped landed is not quoted for this
  wave and is cited as NIC, not measured.
- The pre-existing `opencode.json` modification is harness-written environment config
  outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19e brief allocation: landing wave 09:43-09:44Z zeroing 16 seats; leader stable zero-set probe 09:48Z OPEN=0 each, open total 26; 23 landed since 09:27 (cycle280 BASE); 7 READY at 09:23 (now landed); 18 BURST 404 mirror-pending at 09:23, 10+ now converted; git8 SL-PLAN landed 08:58:52Z; burst fully recovered; lander sweeping | 2026-12-13 | data (0d) | E1, E10, E11, E12, F1-F7 |
| S2 | Clone tip `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` and full ref list at HEAD (committer 2026-12-13T09:55:43Z); `git log --all --grep=t_2612130954273f615e` (0 commits); `git for-each-ref | grep 261213095427` (branch only) | 2026-12-13 | tool/git (0d) | E7, E8, E9, F1, F2 |
| S3 | Sibling `studies/git24-wave279-landing-1213.md` — bracket-vs-point discipline, tier system and sweep method | 2026-12-13 | tool (0d) | F2, lessons 2-4 |
| S4 | Sibling `studies/git48-wave279-landing-1213.md` — renewal-commit candidate and cohort method | 2026-12-13 | tool (0d) | E7, cohort table |
| S5 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E5 tiering, F5 |
| S6 | `superleader/land_gate.py` `decide()`/`_prefix_ok` — newest READY decides, FIX-after-READY holds, READY sha prefix-match; last commit 2026-12-09 | 2026-12-09 | tool (4d) | E6, E9 |
| S7 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form; last commit 2026-12-08 | 2026-12-08 | tool (5d) | E6 form |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E2, E11, Risks |
| S9 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `datetime` stdlib — leg decomposition and freeze-time arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S10 is proven math, named and excluded per the brief.

## FILES

studies/git29-wave281-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave281-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git29-wave281-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130954273f615e --oneline` (0 lines — this study row has not landed);
  `git for-each-ref | grep 261213095427` (branch only, no burst branch for a subject row)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T10:33:41Z at HEAD `c1d3673`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-wave281-landing-1213.md
27
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git29-wave281-landing-1213.md
studies/git29-wave281-landing-1213.md: dated=18 oldest=2026-12-08 reference=2026-12-13

$ git log --all --grep=t_2612130954273f615e --oneline
# (empty — this study row has not landed)

$ git for-each-ref | grep 261213095427 || echo "branch only"
branch only

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 69.89s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130954273f615e` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Subject landed sha: NIC (not quoted in this allocation; no subject row id quoted, so no
in-clone landed commit can be named). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside
this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git29-wave281-landing-1213.md (new — this file only)
