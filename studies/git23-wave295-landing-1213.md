# git23 wave295 landing 1213: seat git23's fill19g row t_261213104804edd9fb done 12:58:31Z — commit 5d405af at 12:56:12Z, commit->flip 139 s in a 2-commit pass (base c7a1501, 12:42:33-12:56:12Z), READY->LANDED bracket (139, 5216] s, first-try, no code landed in the sweep

Study date: 2026-12-13

Slug: `git23-wave295-landing-1213` · Seat: git23 · This row: `t_261213130423e9c5a0` (SL-GOAL fill19p
audit; filed 2026-12-13T13:04:23Z by row-id decode) · Subject row: `t_261213104804edd9fb`
(SL-GOAL study fill19g, cycle286 replacement; filed 2026-12-13T10:48:04Z by row-id decode; hub done
2026-12-13T12:58:31Z per this row's brief) · Landed commit in clone:
`5d405af2a39f5b017afeca05a2cf3ee4685e31a4` (git-measured this run; ancestor of HEAD/origin/main;
blob `700d73b0` equals HEAD's blob for `studies/git23-wave286-landing-1213.md`)

FILES: studies/git23-wave295-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first body line)

`test -e studies/git23-wave295-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git23-wave295-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject payload
`studies/git23-wave286-landing-1213.md` is the file the audited row landed, not a collision on this
slug; no `wave295` file exists in `studies/` at this freeze (measured: `ls studies | grep -c wave295`
-> 0). The pre-existing harness `opencode.json` modification was present before this row's first
edit; it is outside this row's brief and is not staged.

## STUDY note (five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at
`studies/git23-wave286-landing-1213.md:21-26`. Per that precedent the note ships inside the
deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no
claim is made that the named door test passes.

- **ASKS:** One new file `studies/git23-wave295-landing-1213.md` auditing seat git23's just-landed
  row `t_261213104804edd9fb` (done 12:58:31Z in the 12:58Z landing sweep that zeroed two seats;
  flip seconds 12:58:29Z (git30) and 12:58:31Z (git23)): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + note
  timestamps + LANDED sha; only this file added; READY note with branch/sha + CHECK output.
- **BEST:** Extend, do not rebuild. Tier discipline, the freeze-times block, blob-equality proof,
  bracket-not-point when READY is unquoted, sweep-position pricing and scored ranked lessons come
  from the same-seat cuts `studies/git23-wave286-landing-1213.md` (landed `5d405af`) and
  `studies/git23-wave281-landing-1213.md` (landed `447e74c`), plus the two-clock split measured at
  `tests/test_own_ready_to_land_wait_1210.py:278-283` (2026-12-11: commit->LANDED lags [202 s, 473 s],
  median 263 s, n=11). Gaps only this file fills: (1) this sweep is a 2-commit pass with commit->flip
  139-142 s, ~40% under the 20-row sweep's median 232.5 s, so the flip leg is queue-depth dependent,
  not a fixed hub latency, on measured evidence for the first time at n=2; (2) the subject payload's
  READY stanza names freeze head `da0c705` — a feed commit, not this row and not even a study commit —
  which is a cleaner fool case for the resolve-only READY-sha check than `c1d3673a` was; (3) both
  allocated rows are first-try (bounded negative), so the 2-row sweep adds no FIX evidence.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `85043774f992d791be604dd5b67044fc5c8bef9a`
  (committer 2026-12-13T23:09:01Z). Git (tier M): subject landed commit `5d405af` (committer
  2026-12-13T12:56:12Z, parent `ae9a5ea`, 1 file +402 -0, blob `700d73b0` == HEAD blob, ancestor of
  HEAD/origin/main); exactly one commit in `--all` names the subject row id; no
  `burst/t_261213104804edd9fb` ref survives; the 2-commit pass `ae9a5ea`..`5d405af` (12:56:07Z-
  12:56:12Z) is one consecutive parent chain based on `c7a1501`. Brief relays (tier B):
  subject done 12:58:31Z; git30 done 12:58:29Z; lander swept READY rows 12:58:29-12:58:31Z, zeroing
  two seats; open total not relayed for this sweep. Claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN
  and READY seconds are not quoted for this row (NIC, ordering only). Intervals derived with stdlib
  `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit, the pass chain, blob
  equality, single-commit negative for FIX, branch absence, and the READY sha's resolve/tree/subject
  predicates; (3) decode both row ids and compute every leg with stdlib `datetime`; (4) tabulate the
  2 allocated rows (filed, commit, flip) and check flip order against merge order; (5) confirm in
  code that no writer posts a hub done/LANDED flip; (6) score the ranked fleet lessons; (7) run the
  brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence
  table carries row ids + note timestamps + LANDED sha with READY->LANDED as a labelled bracket;
  ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git23's subject row `t_261213104804edd9fb` — the SL-GOAL row that landed the landing study
`studies/git23-wave286-landing-1213.md` (fill19g) — was flipped done on the hub at
2026-12-13T12:58:31Z inside a pass that zeroed two seats. What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: the row is first-try (exactly one commit names it on every ref) and PASS-EQUIV holds (landed
blob == HEAD blob, `5d405af` is an ancestor of HEAD/origin/main). Its READY leg is unquoted, and the
only sha its payload names as the worktree freeze head (`da0c705`) resolves and is an ancestor of
HEAD, yet it is a feed commit whose tree lacks the payload path and whose subject names no row — so
READY->LANDED is the bracket (139, 5216] s, never a point: 7688 s of its 7827 s life is pre-commit
(98.2%) and 139 s is the commit->flip leg, the smallest measured part of the sweep (n=2 rows,
[139, 142] s, flip order identical to merge order). The leg the fleet cannot pin is that flip leg:
no code in this repo writes the hub done flip (measured absence), so the 139-142 s gap is hub-side
and unowned. A 2-row replacement sweep carried 2 studies, no kit code and no tests, and its flip lag
ran ~40% under the 20-row sweep's median.

## Freeze times (stated once, never pooled across rows)

- Subject row filed: 2026-12-13T10:48:04Z (D, row-id decode `t_261213104804edd9fb`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC); this row's own brief was readable to the
  seat, so no mirror-recovery wait is evidenced for it
- SEEN note (pytest line): no second quoted (B/NIC); its content class is recoverable from the
  payload's own CHECK output, `5094 passed, 4 skipped, 312 xfailed in 99.00s`, which matches the
  machine writer form `SEEN: pytest on the branch: <tail> (agent %d s, model %s)`
  (`burst/supervisor.py:537`); note seconds are dropped in-tree by `notes_of`
  (`burst/supervisor.py:102-106`), so the SEEN second is not in this clone
- READY note at/by/sha: no second relayed by the brief (B/NIC); no `burst/t_261213104804edd9fb`
  ref survives, so there is no branch-tip candidate; the payload's READY stanza names
  `da0c7057e8baef218dbe4e8aec230041b5c2785d` (committer 11:31:35Z), which resolves and is an
  ancestor of HEAD, but its subject is a feed commit and its tree lacks the payload path — measured
  below, E5/E6
- Renewal commit on branch: none — `git log --all --grep=t_261213104804edd9fb` returns exactly one
  commit and no burst branch survives for this row
- Landed commit `5d405af`: 2026-12-13T12:56:12Z (M, committer 07:56:12-05:00, parent `ae9a5ea`)
- Hub LANDED flip / `done_at`: 2026-12-13T12:58:31Z (B, second precision relayed by this brief)
- Leader zero-open probe: not relayed for this sweep (B/NIC)
- This study row filed: 2026-12-13T13:04:23Z (D, row-id decode `t_261213130423e9c5a0`)
- Sweep pass: 2 commits, 2026-12-13T12:56:07Z-12:56:12Z (M), one consecutive parent chain based on
  `c7a1501`; the subject row's commit is 2nd of the 2 (the last of the sweep); flip window
  12:58:29Z-12:58:31Z (B)
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-13T23:09:01Z);
  wall freeze by `date -u` = 2026-12-14T04:27:47Z (measured this session before the first write)
- Suite run this row: `5094 passed, 4 skipped, 312 xfailed in 115.22s` (M, this row's first run,
  2026-12-13), against the subject payload's quoted `5094 passed, 4 skipped, 312 xfailed in 99.00s`

## Derived intervals (stdlib `datetime` from the freeze times above; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> landed commit | 10:48:04Z -> 12:56:12Z | **7688** |
| landed commit -> hub LANDED | 12:56:12Z -> 12:58:31Z | **139** |
| filed -> hub LANDED | 10:48:04Z -> 12:58:31Z | **7827** |
| READY -> LANDED (bracket) | (11:31:35Z, 12:56:12Z] -> 12:58:31Z | **(139, 5216]** |
| hub LANDED -> this row filed | 12:58:31Z -> 13:04:23Z | **352** |
| pass base -> first pass commit | 12:42:33Z -> 12:56:07Z | **814** |
| wave: filed -> commit, 2 rows | 10:48:04Z / 11:23:57Z -> 12:56:07Z-12:56:12Z | **[5535, 7688]** |
| wave: commit -> flip, 2 rows | 12:56:07Z-12:56:12Z -> 12:58:29Z-12:58:31Z | **[139, 142]** |

## Wave table — the 2 allocated rows (measured 2026-12-13; one commit names each row)

Columns: filed (D, row-id decode), commit (M, git committer), flip (B, brief relay), filed->commit
and commit->flip in seconds (D, stdlib `datetime`). Rows are in flip order, which is exactly the
merge order (2 of 2 pairs; both clocks strictly increasing in the same rank order).

| # | Seat | Row id | Batch | Filed (D) | Landed commit (M) | Hub flip (B) | filed->commit | commit->flip |
|---|---|---|---|---|---|---:|---:|---:|
| 1 | git30 | `t_2612131123571b2b3c` | fill19i | 11:23:57Z | `ae9a5ea` 12:56:07Z | 12:58:29Z | 5530 | 142 |
| 2 | **git23** | **`t_261213104804edd9fb`** | **fill19g** | **10:48:04Z** | **`5d405af` 12:56:12Z** | **12:58:31Z** | **7688** | **139** |

Distribution over the 2 rows: commit->flip min 139 s, max 142 s, median 140.5 s, mean 140.5 s;
filed->commit min 5530 s, max 7688 s, median 6609 s, mean 6609 s. The merge pass spans 5 s
(12:56:07Z-12:56:12Z, 2 commits on one parent chain) and the flip pass spans 2 s
(12:58:29Z-12:58:31Z), so the flip queue drains faster than the merge queue fills and the lag
trends down from 142 s to 139 s across the pass. Every row
has exactly one commit naming it in `git log --all` (measured), so no row in this sweep has a renewal
or FIX commit on main.

filed->commit is 7688 / 7827 = 98.2% of the subject row's life; the flip leg is 139 / 7827 = 1.8%.
READY is unquoted and its only in-clone sha candidate is a feed commit, so the 5216 s end of
the bracket is open (a READY posted after 11:31:35Z cannot be dated here) and no pooling into one
"READY-to-LANDED wait" is made.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = derived by stdlib
subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T10:48:04Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->commit leg (7688 s) | When git23 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any 404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | This row's brief was readable, so no mirror wait is evidenced for it | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no second quoted; content class `5094 passed, 4 skipped, 312 xfailed in 99.00s` recoverable from the payload's CHECK output | B/NIC + M (content) | The code form `burst/supervisor.py:537` posts SEEN immediately before READY on green, so the payload's own pytest tail is the SEEN tail of this row | The SEEN second (note `at` is dropped in-tree, `burst/supervisor.py:102-106`); the agent second quoted inside it |
| E5 | READY note at/by/sha | no second relayed (B/NIC); payload stanza names `da0c705` (committer 11:31:35Z) | B/NIC + M (the sha resolves) | The quoted sha is an ancestor of HEAD, so it is a real object — and it is a feed commit from 2026-12-13T11:31:35Z | That it is this row's branch tip: its subject names a feed commit and its tree lacks the payload path (E6), and no burst branch survives to supply the tip |
| E6 | READY sha predicates (resolve / tree / subject) | `git rev-parse da0c705` ok; `git rev-parse da0c705:studies/git23-wave286-landing-1213.md` -> fatal; `git log -1 da0c705 --format=%s` -> feed commit | M | A resolve-only READY-sha check passes on a sha that says nothing about this row: same shape measured fleet-wide at `studies/git30-wave281-landing-1213.md:295-300` (three sibling payloads each quoting `c1d3673` as freeze head) and at `studies/git23-wave286-landing-1213.md:E6` | The pruned branch tip itself, which no ref in this clone carries |
| E7 | Landed commit = pushed tip | `5d405af2a39f5b017afeca05a2cf3ee4685e31a4`, committer 12:56:12Z, parent `ae9a5ea`, 1 file +402 -0, `studies/git23-wave286-landing-1213.md`, ancestor of HEAD and origin/main, blob `700d73b0` == HEAD blob | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes); position input for E10 | The push second; the builder's pre-rebase bytes (no branch survives) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T12:58:31Z (B, second precision) | B | Flip second; filed->flip 7827 s and commit->flip 139 s (D) | The sha the hub note quotes (none relayed; the only in-clone candidate carrying the file is `5d405af`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213104804edd9fb` = exactly 1 commit; no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep neighbours in the same pass | parent `ae9a5ea` (git30, 12:56:07Z) -> `5d405af` (git23, 12:56:12Z); pass first `ae9a5ea` (git30, 12:56:07Z), pass last `5d405af` (git23, 12:56:12Z); base `c7a1501` (git24, 12:42:33Z) | M | One lander pass landed 2 rows in a consecutive parent chain spanning 5 s; this row is 2nd of the 2 pass commits and 2nd of the 2 allocated rows; the pass base is `c7a1501` | The hub flip order for any non-allocated rows (none in this sweep) |
| E11 | Hub flip owner | no writer in this repo posts a hub done/LANDED flip: `burst/supervisor.py` notes only BURST/SEEN/READY (`:537-540`); `superleader/landing_apply.py:_record_landed` writes the local queue file (`:664-665`); LANDED appears only as a parser token (`superleader/dm_rules.py:13`, `superleader/ready_note.py:98-99,122-128`) | M (absence) | The commit->flip leg (E8) is hub-side; no in-repo test can pin it because no in-repo code writes it | That the hub itself is slow — the 139-142 s could be any downstream of the merge; the owner cannot be named from this clone |
| E12 | Zero->refill | this study row filed 13:04:23Z (D) | D | flip->refill 352 s (D), a lower bound on the probe->filing leg because no probe second is relayed | Leader intent; the exact probe second; other seats' rows |
| E13 | Wave payload mix | 2 commits, 2 files: 2 `studies/` files (both allocated); 0 code files, 0 tests | M | The pass was evidence-only: the audited row's own payload is a 402-line study | That a study payload has no value — it is the audit instrument the next wave reads |
| E14 | Rule-1 adoption check | per-row flip seconds and the landed sha appear in this allocation; claim/mirror/SEEN/READY legs still absent | B + A | Partial adoption: the sweep relays second-precision flips for 2 of 2 allocated rows and the landed sha is recoverable in-clone (E7) | Whether the missing legs can be recovered later — no burst branch survives for any allocated row (measured), so their interiors stay NIC |

## Findings

1. **PASS-EQUIV holds for the landed squash: `5d405af` blob == HEAD blob for
   `studies/git23-wave286-landing-1213.md` (`700d73b0` both sides) and `5d405af` is an ancestor of
   HEAD and of origin/main.** One commit on main names the subject row; what HEAD carries is what
   this row landed (E7, E8).

2. **The row is first-try, as a bounded negative.** Exactly one commit in `git log --all` names
   `t_261213104804edd9fb`, and the allocation quotes no FIX note, consistent with the land gate
   holding on a post-READY FIX (`superleader/land_gate.py:134-137`). A hub-side FIX with no new
   commit would be invisible in-clone (E9).

3. **The READY sha quoted in the payload resolves — and that is exactly why a resolve-only check
   would be fooled, more cleanly than before.** `da0c705` is a real ancestor of HEAD, but it is a
   feed commit (`Feed: 3 planned briefs filed as board rows`), its subject names no row, and its
   tree does not carry the payload path. Three predicates separate the cases: resolve,
   tree-carries-the-payload-path, subject-names-the-audited-row. The same structural form was
   measured at `studies/git30-wave281-landing-1213.md:295-300` for the three sibling payloads that
   quoted `c1d3673` as their freeze head, and at `studies/git23-wave286-landing-1213.md:E6` (E5, E6).

4. **READY->LANDED is the bracket (139, 5216] s, not a point — and the honest decomposition is two
   clocks, not one wait.** filed->commit 7688 s (98.2% of row life) against commit->flip 139 s. No
   burst branch survives, so no branch-tip candidate narrows the upper end; the only in-clone sha
   candidate is a feed commit (E5, E6). This matches the two-clock rule already scored first at
   `tests/test_own_ready_to_land_wait_1210.py:278-283` (2026-12-11 drain: commit->LANDED [202 s,
   473 s], median 263 s, n=11).

5. **The commit->flip leg is now a measured distribution at n=2: [139, 142] s, median 140.5 s —
   ~40% under the 20-row sweep's median 232.5 s.** Across the 2 allocated rows the flip order is
   exactly the merge order (2 of 2 pairs), the merge pass spans 5 s (12:56:07Z-12:56:12Z, 2 commits
   on one parent chain) and the flip pass spans 2 s (12:58:29Z-12:58:31Z), so the flip queue drains
   faster than the merge queue fills and the lag trends down from 142 s to 139 s across the pass
   (E8, E10). The flip lag scales with queue depth, which is new evidence against a fixed hub
   latency.

6. **No code in this repo writes the hub done flip, so the 139-142 s leg is unowned in-repo.**
   Measured absence: the seat side posts only BURST/SEEN/READY notes
   (`burst/supervisor.py:537-540`); the lander records "landed" in its own queue file
   (`superleader/landing_apply.py:664-665`) and its event log (`superleader/landing_events.py:128-130`);
   LANDED is a parse token only (`superleader/dm_rules.py:13`, `superleader/ready_note.py:98-99,122-128`).
   The leg is real and repeatable, and no test can assert it while nothing writes it (E11).

7. **Zero->refill is 352 s on this seat.** Flip 12:58:31Z -> this fill19p row filed 13:04:23Z (D).
   No probe second is relayed for this sweep, so 352 s is a lower bound on the probe->filing leg (E12).

8. **The sweep's 2 commits carried no kit code and no tests: 2 files, both studies.** Under C6/C14
   the endpoint is passing and gain on unseen weeks; a landing rate that is entirely studies does not
   move it by itself (E13), though the flip-lag scaling in finding 5 is a measurable gain.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for
the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Route the READY-sha red test to a build row with the `da0c705` fixture added to the `c1d3673a` fixture, and make it assert three predicates, not one: the quoted sha resolves, its tree carries the payload's path, and its subject names the audited row — treating a freeze-head sha that fails the last two as its own reportable state.** This sweep's own subject payload is an even cleaner fool case than the prior waves (E6): `da0c705` resolves and is an ancestor, yet it is a feed commit, names no row and lacks the path. The same ask was ranked first on the prior four waves and never built (`tools/test_study_door.py` absent, measured this run), which is S02's "3+ wakes, no new evidence" case — so the reform is to route it as a kit row with a concrete red fixture instead of re-asking in prose. It is falsifiable in CI on the next brief, and every future READY stanza becomes checkable. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Publish per-sweep commit->flip lag as a queue-depth series, not a single median: this sweep's 140.5 s (n=2) against the 20-row sweep's 232.5 s (n=20) is the first evidence that the flip leg scales with queue depth.** A loop with no metric and no baseline is not improving (H08); pricing the flip leg without its queue depth hides a real, repeatable signal (finding 5). Cost is one line per brief carrying n and median alongside the merge-pass commit count, decidable today, and it stops the leg from being re-derived by hand inside each study. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Name the owner of the commit->flip leg, or stop pricing it: no code in this repo writes the hub done flip.** Measured: 2 of 2 rows in this sweep and 20 of 20 in the prior sweep carry a gap whose order is exactly the merge order (E8, E10, E11). It is the smallest leg (1.8% of row life here, 7.6% there) and the only one with no in-repo writer, so no test pins it. Decidable today from records: either the lander records the flip second beside its own landed record (one field in `_record_landed`, `superleader/landing_apply.py:664-665`) or the fleet stops treating flip lag as a builder metric and prices only READY->commit. | 4 | 5 | 5 | 3 | 5 | **22** |
| 4 | **Require three shas in every study-row READY stanza — pushed branch tip, worktree HEAD at freeze, landed commit — and never let one field stand for all three.** The subject payload's stanza names the freeze head only, which is a feed commit (`da0c705`), not the tip and not the landed commit (E5, E6). One field carrying three different objects is the root cause behind lesson 1; separating them makes the READY->commit leg datable whenever a branch survives and makes its absence explicit when none does. Zero code, available on the next brief. | 5 | 4 | 5 | 5 | 4 | **23** |
| 5 | **Count payload types at the landing gate, not only rows: a 2-commit sweep landed 2 studies, 0 code files and 0 tests.** A sweep that lands only studies cannot move the C6 endpoint by itself (E13), and the fill series is at cycle 295 with zero kit code in this pass. Decidable today from the diffstat of every landed commit; the fix is a fill/kit alternation rule in the next SL-PLAN round, not more study rows. | 4 | 4 | 5 | 4 | 5 | **22** |

**Winner: lesson 1 first — route the READY-sha red test to a build row, with `da0c705` added to the
`c1d3673a` fixture and three predicates, and treat a freeze-head sha as its own reportable state.**
The prior four waves ranked this in prose and nothing was built (measured absence of
`tools/test_study_door.py`), which is exactly the S02 case for re-routing rather than re-asking: a
kit row with a named file, a red test on the resolve-only fool case, and green on `5d405af`, whose
tree does carry `studies/git23-wave286-landing-1213.md` and whose subject names this row. Lesson 4
is its zero-code half and should ship with the next brief regardless; lesson 2 is the only new
evidence this sweep adds to the series.

## Risks

- The flip seconds, the zero-open probe (none relayed), and the burst-run context are brief-relayed
  (B-tier). If the relay names another row's second, the [139, 142] s distribution inherits that
  bias; the landed commit seconds (M) are the only hard anchors.
- Filing instants are row-id decodes (D-tier, method `tests/test_fill23_claim_to_land_1210.py:147-149`);
  every leg touching them (7688 s, 7827 s, 5530-7688 s) inherits that grade.
- No burst branch survives for any allocated row, so no branch-tip candidate exists for any READY
  sha; the (139, 5216] bracket cannot be narrowed from git.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F2).
- The measured absence of a hub-flip writer is scoped to this clone's tree; an external hub process
  would be invisible here by construction.
- The payload-type census counts commits in one 2-commit pass, not a fleet-wide rate.
- The subject row's content is a study file, not a dated fact, so no freshness window applies to
  it; the freshness check on this study file still applies to this study's own dated sources.
- The pre-existing `opencode.json` modification is harness-written environment config outside this
  row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age
named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19p brief allocation: git23 subject `t_261213104804edd9fb` done 12:58:31Z (fill19g); git30 subject `t_2612131123571b2b3c` done 12:58:29Z (fill19i); lander swept READY rows 12:58:29-12:58:31Z, zeroing two seats; 10 BURST-404 mirror-pending, 42 todo backlog; 2 landings since 12:53 (cycle294 BASE) | 2026-12-13 | data (0d) | E1-E3, E8, E10, E12, E14 |
| S2 | Landed commit `5d405af2a39f5b017afeca05a2cf3ee4685e31a4` and the 2-commit pass `ae9a5ea`..`5d405af` based on `c7a1501`; `git show`/`cat-file`/blob replay/`rev-list` this run at HEAD `8504377` | 2026-12-13 | tool/git (0d) | E5-E7, E9, E10, E13 |
| S3 | Subject payload `studies/git23-wave286-landing-1213.md` (blob `700d73b0`) — the landed 402-line study (fill19g), its READY stanza, its quoted pytest tail and its STUDY note | 2026-12-13 | tool (0d) | E4-E7, E12, F1, F2, F6 |
| S4 | Same-seat prior cut `studies/git23-wave286-landing-1213.md` (landed `5d405af`, 2026-12-13) — bracket-not-point discipline and the wave286 freeze-head stanza | 2026-12-13 | tool (0d) | F2, lessons 1, 4 |
| S5 | Sibling `studies/git30-wave281-landing-1213.md:295-300` — the measured fleet-wide form of quoting a freeze head across three wave281 payloads | 2026-12-13 | tool (0d) | E6, lesson 1 |
| S6 | `tests/test_own_ready_to_land_wait_1210.py:278-283` — the two-clock rule and the 2026-12-11 commit->LANDED lags [202 s, 473 s], median 263 s, n=11 | 2026-12-11 | tool (2d) | E8, F4, lessons 2-3 |
| S7 | `burst/supervisor.py:537-540` (SEEN then READY machine writers), `:102-106` (`notes_of` drops the event `at`); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E4, E11, F5 |
| S8 | `superleader/land_gate.py:134-137` (a post-READY FIX holds the row); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S9 | `superleader/landing_apply.py:664-665` (`_record_landed` writes the local queue file, not the hub) and `superleader/landing_events.py:128-130`; last commits 2026-12-10 and 2026-12-09 | 2026-12-10 | tool (3d) | E11, lesson 3 |
| S10 | `superleader/dm_rules.py:13` (STATUS_WORDS parses LANDED, never writes it) and `superleader/ready_note.py:98-99,122-128` (the READY/LANDED note parser); last commits 2026-12-09 and 2026-12-08 | 2026-12-09 | tool (4d) | E11, lesson 3 |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S12 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | CHECK, source classing |
| S13 | `datetime` stdlib — leg decomposition, bound, sweep-order and distribution arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest
2026-12-08, the `ready_note.py` last-change date quoted in S10); S13 is proven math, named and
excluded per the brief.

## FILES

studies/git23-wave295-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave295-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git23-wave295-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213104804edd9fb --oneline` (1 line: `5d405af` on
  main/HEAD); `git rev-parse 5d405af:studies/git23-wave286-landing-1213.md` ==
  `git rev-parse HEAD:studies/git23-wave286-landing-1213.md` (both `700d73b0...`);
  `git merge-base --is-ancestor 5d405af HEAD` (exit 0) and `... origin/main` (exit 0);
  `git rev-parse da0c705:studies/git23-wave286-landing-1213.md` (fatal — the quoted READY sha's
  tree lacks the path); `git rev-parse da0c705^0` resolves; `git for-each-ref | grep 2612131048` (no
  ref for this row); `git status --short` (one untracked `studies/` path plus the pre-existing
  harness `opencode.json`)

## CHECK output (measured, not claimed; freeze `date -u` see above, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-wave295-landing-1213.md
39
# >= 5 dated sources verified (Done-when 1)

$ python3 tools/study_freshness_check.py studies/git23-wave295-landing-1213.md
studies/git23-wave295-landing-1213.md: dated=25 oldest=2026-12-08 reference=2026-12-13
# exit 0 (no STALE line)

$ git log --all --grep=t_261213104804edd9fb --oneline
5d405af SL-GOAL study git23-wave286-landing-1213 [fill19g] (burst agent git23, row t_261213104804edd9fb)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse 5d405af:studies/git23-wave286-landing-1213.md ; git rev-parse HEAD:studies/git23-wave286-landing-1213.md
700d73b0c18e1807770d3149ef9ae20f44a87125
700d73b0c18e1807770d3149ef9ae20f44a87125
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor 5d405af HEAD ; echo exit=$? ; git merge-base --is-ancestor 5d405af origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git rev-parse da0c705:studies/git23-wave286-landing-1213.md 2>&1 | head -1
fatal: path 'studies/git23-wave286-landing-1213.md' exists on disk, but not in 'da0c705'
# the payload's quoted READY sha resolves, carries no payload path (E5, E6)

$ git for-each-ref | grep -c 2612131048 ; git for-each-ref | grep 261213104804edd9fb
0
# no burst branch for this row survives

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 115.22s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213130423e9c5a0` @ `85043774f992d791be604dd5b67044fc5c8bef9a`
(worktree HEAD at this row's freeze; this READY line lands in the follow-up commit that carries this
file, so the line and the sha it names are never the same object — the structural pattern stated
rather than hidden, and the reason lesson 4 asks for three shas instead of one field). Subject
landed sha `5d405af2a39f5b017afeca05a2cf3ee4685e31a4` (git-measured, ancestor of HEAD and of
origin/main, blob-equal to HEAD). The pre-existing `opencode.json` modification (present before this
row's first edit) is harness-written environment config outside this row's brief; it is not staged
— commit by explicit `studies/` path only.

## FILES

studies/git23-wave295-landing-1213.md (new — this file only)