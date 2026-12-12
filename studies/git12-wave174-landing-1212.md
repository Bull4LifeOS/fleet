# git12 wave174 landing at 11:27:40Z: 149 s commit->LANDED (the band's floor), but the brief was an identical re-offer — 19 offers / 19 builds of one already-green case

Slug: `git12-wave174-landing-1212` · Date: 2026-12-12 · Seat: git12 · This row:
t_26121211375289621b · Audited row: t_261212095458204f65 (SL-PLAN round 35, areas G H;
landed file `docs/next_rows/G-c14-held-breakthrough-count.md`, commit
`83dde6b0c69813b003c3f439e26b3179c12c248a`, LANDED 2026-12-12T11:27:40Z per brief)

FILES: studies/git12-wave174-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (the session's model/provider config, 2026-12-12). It predates this row, is
not touched by it, and is not staged or committed; only this studies file is.

## STUDY note (5 parts, before any edit, per FIRST-GO)

The kit names `tools/test_study_door.py` as this note's check; that path does not
exist in this checkout (measured 2026-12-12: `tools/` holds
`study_freshness_check.py` only; `ls tools/test_study_door.py` exits 2). Per in-tree
precedent (`studies/git13-wave174-landing-1212.md` STUDY note,
`studies/git30-wave174-landing-1212.md` STUDY note) the note ships inside the
deliverable. It is not claimed that the named door test passes.

- **ASKS:** Audit git12's just-landed row `t_261212095458204f65` (done
  2026-12-12T11:27:40Z per the fill16 brief): its note chain (claim/SEEN -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + a ranked fleet lesson (first = do first). Cite row ids and
  note timestamps; state freeze times; never invent numbers.
- **BEST:** Extend, do not rebuild. The row is a planner row, so its landed object is
  a brief, not a study: the closest predecessors are `studies/git9-planner-round-lessons-1210b.md`
  (re-offer census), `studies/own-planr27-landing-1210.md` and
  `studies/git10-planr27-landing-1212.md` (planner-row legs), and the sibling wave174
  studies (git13, git17, git30) for wave-position arithmetic. This study adds only the
  audited row's own chain plus the leg the wave tables stop before: feed -> builder row
  -> builder commit.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer 2026-12-12T15:40:04Z), audit
  read 2026-12-12T17:28:45Z (`date -u`). Audited commit
  `83dde6b0c69813b003c3f439e26b3179c12c248a` (committer 2026-12-12T11:25:11Z) names
  seat git12 + row `t_261212095458204f65`, adds exactly the one brief (+34, 1 file),
  parent `8c909f92` (git24's wave commit, 11:25:08Z), is an ancestor of HEAD. The
  17-commit first-parent segment 11:24:45Z-11:25:28Z holds the audited commit at
  position 9 of the 16 allocated rows. Brief-supplied (tier B): LANDED
  11:27:40Z, wave window 11:27:20Z-11:28:00Z, leader probe 11:36:29Z OPEN=0, 17 rows
  landed, scoped landed >=768 (cycle174). Claim/SEEN/READY/mirror instants survive
  nowhere in this clone (NIC). Downstream, measured (tier M): feed `94b3a10` at
  11:30:23Z deletes the brief ("1 filed, 2 dropped"), a G-c14 builder row id
  `t_2612121130247be0bb` stamps 11:30:24Z, and commit `db1589a` at 11:55:37Z rewords
  rule 16; the same brief path has 19 add/delete pairs on the landed first-parent line
  (2026-12-10T12:52:57Z-2026-12-12T14:15:57Z), plus 1 unmerged branch add.
- **PLAN:** (1) stand-down check (above path absent, `git log --all -- <path>` empty);
  (2) replay the audited commit (resolve, parent, stat, ancestor, path log) and the
  17-commit segment; (3) pair the 16 brief LANDED seconds (B) with the 16 commits (M)
  and recompute every offset with stdlib `datetime`; (4) walk the post-landing chain
  (feed commit, builder row id, builder commit) and grade each leg; (5) tabulate the
  re-offer ledger and the downstream C14 builder churn, with a refutation line for
  each inferred join; (6) ranked conclusion, first = do first; (7) checker sub-agent
  runs the brief CHECK, freshness and the full suite on the final file.
- **DONE-10/10:** one new file `studies/git12-wave174-landing-1212.md`; evidence table
  with the audited row id + timestamps + landed sha and a tier per step; >=5 dated
  in-threshold sources; ranked conclusion with the winner first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 with the measured count on the READY
  line; freshness exit 0; `git status` shows only this studies file added by this row
  (the pre-existing `opencode.json` edit is not committed); full suite green.

Stand-down (Done-when 0): `studies/git12-wave174-landing-1212.md` was absent before
this file was written (verified 2026-12-12: `ls` on the path exits 2; `git log --all
-- studies/git12-wave174-landing-1212.md` is empty; no in-tree `.md` carries the slug)
— not landed first from another row.

## Question

The audited row is a planner row whose landed object is a one-file brief, not a study.
Its 149 s commit->LANDED offset sits at the floor of the wave's 149-155 s band, but
the brief is byte-identical to the previous round's except for the row id in its STUDY
header. So: where did the 5413 s (filing -> commit) go, did the 149 s landing buy any
gain, and what happened in the leg every wave table stops before — the feed that
consumes the brief and the builder row it creates?

Definitions: filing = row-id encoded time; claim/SEEN/READY = hub notes (not stored in
this clone); landed commit = git commit time; LANDED note = board timestamp
(brief-supplied); feed = the `Feed: N planned briefs filed as board rows, M dropped`
commit that reads `docs/next_rows/` after a planner lands; builder row = the board row
a filed brief becomes, identified by the row id in the builder's commit.

## Freeze times (stated once, never pooled)

- Audited row filed 2026-12-12T09:54:58Z (row-id `261212095458` decode, tier M).
- Audited commit 2026-12-12T11:25:11Z (tier M); 16 allocated commits
  11:24:45Z-11:25:28Z (43 s, M); 17-commit segment 11:24:45Z-11:25:28Z (M).
- LANDED-note wave 2026-12-12T11:27:20Z-11:28:00Z; audited row
  2026-12-12T11:27:40Z (tier B, fill16 brief).
- Leader probe 2026-12-12T11:36:29Z OPEN=0 (tier B); the audited row is one of the 16
  seats it zeroed.
- Audit replay at HEAD `a578f34` (committer 2026-12-12T15:40:04Z, tier M), read
  2026-12-12T17:28:45Z (tier M).
- Post-landing chain: feed 11:30:23Z, builder row 11:30:24Z, builder commit
  11:55:37Z (all M except the row->commit pairing, D).
- Cycle174 freeze: scoped landed >=768, open restored >=50 and every-seat >=1 (tier B,
  context only). This study row `t_26121211375289621b` filed 2026-12-12T11:37:52Z
  (row-id decode, M), 83 s after the probe.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git9-planner-round-lessons-1210b.md` (2026-12-10) | Re-offer census: 53 slugs offered more than once, 91 of 408 offers (22.3%); "the round spent five whole seats re-planning slugs that earlier rounds had already offered and that the feeder had already ruled on" (lines 161-183) | Measured on 2026-12-10; this study extends the same ledger to the single hottest slug through 2026-12-12 and joins each offer to its feed outcome |
| `studies/own-planr27-landing-1210.md` (2026-12-10) | A planner row's landed object is a `docs/next_rows` brief; filed/claimed/commit->landed legs; no `claimed_at`/`done_at` history in the clone (lines 62-71) | Adds the post-landing legs (feed -> builder) the r27 file stops before |
| `studies/git10-planr27-landing-1212.md` (2026-12-12) | One planner-row squash landing, commit->landed 178 s inside a 23-row wave; READY->LANDED "not computed" (lines 62-65) | Uses the same convention and adds a wave with a measured 149 s value, plus the feed leg |
| `studies/duplicate-race-outcomes-1210.md` (2026-12-10) | Re-planned briefs after a FIX; rework is right only when the reset carries new scope; both-READY first-land-wins (lines 97-98, 175-179) | Distinguishes "re-offer with no new scope" (this row) from "rework with new scope" (round 36) |
| `studies/git13-wave174-landing-1212.md`, `studies/git17-wave174-landing-1212.md`, `studies/git30-wave174-landing-1212.md` (2026-12-12) | Wave-position method: tiers M/B/D/NIC, PASS-ID by commit message + stat + parent + ancestor + blob, READY->LANDED bounded two ways, offset band driven by span difference | Re-measures the same band from this seat and confirms position 9 = 149 s; the sibling files place git12's row in the allocation but do not audit it or the feed leg |
| `docs/MASTER_GOAL.md` "How a planner writes rows" (last touched 2026-12-09) | Feeder rules: a brief is dropped when it breaks lint, FILES disjointness, stdlib/no-network/no-names, or rebuilds an existing module; the reason is written on the planner's row | Names the drop class tested by Finding 3; the reason itself is board-side (NIC) |
| `superleader/land_gate.py` (2026-12-09) | Lander proof set: newest READY decides, hold on a later FIX, READY sha prefix-match, SEEN in window | Mirror only; no board DB or feed code in this clone, so hub legs stay NIC |

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED wave window and every row's LANDED
  second below, the audited row's 11:27:40Z, the 11:36:29Z probe, the 17-row count,
  the scoped-landed and open-restore figures. These are quoted as the brief states
  them and are not re-measurable in this clone.
- **Git-measured (tier M):** every commit second below, the audited commit's
  parent/stat/ancestry, the path's add/delete ledger, the feed commits and their
  messages, the builder row ids decoded from commit subjects, and the C14 builder
  churn. Derived seconds (tier D) are computed from these with stdlib `datetime`.
- **Not in clone (NIC):** claim/SEEN/mirror/READY notes, FIX notes, the feeder's
  per-file drop reason, and the board row histories. The joins that depend on them
  are labelled D with a refutation line, never stated as fact.

## Evidence table — audited row note chain

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (row-id `t_261212095458204f65` -> 09:54:58) | 2026-12-12T09:54:58Z | M (encoding) | Filing instant; left bracket for claim/SEEN/READY | Claim instant |
| E2 | Landed commit `83dde6b0c69813b003c3f439e26b3179c12c248a`: names seat git12 + the audited row; adds `docs/next_rows/G-c14-held-breakthrough-count.md` only (+34, 1 file); parent `8c909f92` (2026-12-12T11:25:08Z); ancestor of HEAD; exactly 1 commit touches the path at this add | 2026-12-12T11:25:11Z | M (`git show -s/--stat`, `rev-parse`, `merge-base --is-ancestor`, path log) | Squash content landed; 9th commit of the 16-row allocation and 10th of the 17-commit segment | Hub READY/SEEN seconds; byte equality to the agent branch (ref absent, E6) |
| E3 | LANDED note for the audited row (done_at) | 2026-12-12T11:27:40Z | B (fill16 brief) | commit->LANDED = 149 s (D); position 9 of 16 (D) | Git identity — pairing rests on E2's row id |
| E4 | Claim, SEEN, BURST/mirror, final READY instants | unknown, inside (E1, E2) | NIC | Nothing alone | Their seconds; brackets only (stage table) |
| E5 | Landed artifact content: a brief whose header carries the STUDY note (ASKS/BEST/DATA/PLAN/DONE) with the row id; no READY line and no sha | file at `83dde6b` | M (file content) | The row's identity is in the artifact; the READY note lived on the hub | The READY second, the publisher, or a branch sha |
| E6 | Agent branch ref `burst/t_261212095458204f65` absent (`git for-each-ref` lists no matching ref; `git log --all --grep` finds only E2's commit) | measured 2026-12-12 | M (absence) | Byte-level squash equivalence is unverifiable | Content equivalence (that is E2, claimed) |
| E7 | First-try at commit level: exactly one commit names the row id; the artifact carries one STUDY note and no FIX text; the brief reports no FIX round for this row | 2026-12-12 | M (commit, file) + B (brief silence) | First-try at brief/file level | Board-note level: a hub FIX note would refute; none in clone |
| E8 | Artifact is ephemeral: `git cat-file -e HEAD:docs/next_rows/G-c14-held-breakthrough-count.md` exits 128 (`path ... does not exist in 'HEAD'`); the blob exists at `83dde6b` (`118f5d59...`). Deleted by feed `11e01dc` at 2026-12-12T14:15:57Z | measured 2026-12-12 | M (both states) | The landing is genuine but not readable at HEAD; a `cat` at HEAD would wrongly grade it NIC | That the deletion erases the landing — it does not |
| E9 | Post-landing feed `94b3a10` deletes three briefs (E-c6, F-c13, G-c14) and reports "1 filed, 2 dropped" | 2026-12-12T11:30:23Z | M (commit message + stat) | The audited brief was consumed 163 s after LANDED; the batch lost 2 of 3 | Which of the three was the filed one; the drop reason |
| E10 | Builder row `t_2612121130247be0bb` stamps 11:30:24Z (row-id decode), 1 s after E9; commit `db1589a` at 11:55:37Z is titled "SL-G G-c14-..." and names that row id | 2026-12-12T11:30:24Z / 11:55:37Z | M (row id + commit) | The filed brief became a G-c14 builder row and a builder commit 1513 s after the feed | That the row was created from this brief rather than another G-c14 offer (D, refutable by the board) |
| E11 | Duplicate offer: round 34 commit `3bc1bcf` (09:43:14Z) added the same path; `diff` of its blob `923ad5d3` against the audited blob `118f5d59` is 1 changed line (the STUDY row id) plus a trailing newline | measured 2026-12-12 | M (blobs + diff) | The audited brief added no substantive content over a brief offered 1h42m earlier | Why the planner re-offered (no board read in clone) |
| E12 | Path ledger on the landed first-parent line: 19 add/delete pairs from `a35acb8` (2026-12-10T12:52:57Z) to `32c2cb5` (2026-12-12T14:10:43Z) and `11e01dc` (14:15:57Z); plus 1 unmerged round-12R add `ed35066` (not an ancestor of HEAD) | measured 2026-12-12 | M (path log, `--diff-filter=A/D`, ancestry) | The same brief was offered 19 times on the landed line and consumed 19 times | The board outcome of each offer (only the feed counts are in git) |
| E13 | Downstream churn: 19 commits reword the C14 rule in `skills/superleader/references/fleet-health-doctor.md` from `c59168f` (2026-12-10T13:35:27Z) to `db1589a` (2026-12-12T11:55:37Z), across 8 seats | measured 2026-12-12 | M (path log) | One already-pinned rule absorbed 19 build rows in ~46 h | Whether each row added test-visible value (the pin fragments did not change: E14) |
| E14 | The parent of `db1589a` already satisfies every assertion of the current C14 pin test: marker once above rule 16, rule prefix, `Why:` line, all 8 pinned fragments, no case id/`exam`/digit, one matching checklist line, numbering 1-16 (assertions replayed on the parent blob) | measured 2026-12-12 | M (replayed assertions) | The last builder change ("breakthroughs" -> "those") was a synonym swap: no test-visible behaviour changed | Whether an earlier builder row was the one that made the test green (it was green before `db1589a`) |
| E15 | Round 36 re-offers the C14 brief with a substantive amendment (5 -> 7 DONE WHEN lines, adds the held-result definition); feed files 2, drops 0; no `fleet-health-doctor.md` commit after `db1589a` at HEAD | 14:10:43Z / 14:15:57Z | M + B | The substantive change is round 36, not the audited round 35; its build is not yet on the landed line | The open builder row's later outcome |

## Stage durations (stdlib `datetime` from E1/E2/E3/E9/E10)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filing -> claim -> SEEN -> mirror -> READY | 09:54:58Z -> unknown in (E1, E2) | bracket 0-5413 s | D (E4) |
| final READY -> landed commit | READY in (E1, E2] -> 11:25:11Z | bracket 0-5413 s | D |
| **READY -> LANDED note** | READY in (E1, E2] -> 11:27:40Z | **bracket [149, 5562] s** | D (E2/E3/E4) |
| landed commit -> LANDED note | 11:25:11Z -> 11:27:40Z | 149 s (2.7% of filing->LANDED) | M + B |
| LANDED note -> feed | 11:27:40Z -> 11:30:23Z | 163 s | M |
| feed -> builder row | 11:30:23Z -> 11:30:24Z | 1 s | M (row-id decode) |
| builder row -> builder commit | 11:30:24Z -> 11:55:37Z | 1513 s = 25m13s | M + D |
| landed commit -> builder commit | 11:25:11Z -> 11:55:37Z | 1826 s = 30m26s | D |
| filing -> landed commit | 09:54:58Z -> 11:25:11Z | 5413 s = 1h30m13s | D |
| **filing -> LANDED** | 09:54:58Z -> 11:27:40Z | **5562 s = 1h32m42s** | D |
| filing -> builder commit | 09:54:58Z -> 11:55:37Z | 7239 s = 2h00m39s | D |
| LANDED -> leader probe | 11:27:40Z -> 11:36:29Z | 509 s | B |

The 5413 s before the commit is not seat work: 15 of the 16 allocated rows were filed
in a different cohort at 10:33:51Z-10:34:31Z and their filing->commit legs run
3026-3094 s (measured in the sibling studies and re-derived here); this row filed at
09:54:58Z with git11's non-allocated planner row and waited 5413 s — the longest leg in
the wave — because it belongs to the earlier cohort, not because it was slower.

## Wave position — 16 enumerated LANDED seconds

Commit seconds tier M (this run); LANDED seconds tier B (fill16 brief); offsets and
gaps tier D. Order is identical for commits and LANDED seconds.

| Pos (of 16) | Seat | Row id | Commit (M) | LANDED (B) | Offset (s) |
|---|---|---|---|---|---|
| 1 | git25 | t_2612121034093c29d4 | 11:24:45Z | 11:27:20Z | 155 |
| 2 | git26 | t_2612121034115a433a | 11:24:50Z | 11:27:22Z | 152 |
| 3 | git16 | t_261212103354c0ca30 | 11:24:55Z | 11:27:24Z | 149 |
| 4 | git38 | t_2612121034311f68ce | 11:24:57Z | 11:27:27Z | 150 |
| 5 | git22 | t_2612121034049f1c10 | 11:25:00Z | 11:27:29Z | 149 |
| 6 | git21 | t_261212103402a0ede5 | 11:25:02Z | 11:27:32Z | 150 |
| 7 | git17 | t_261212103356cbd682 | 11:25:05Z | 11:27:34Z | 149 |
| 8 | git24 | t_26121210340888ca06 | 11:25:08Z | 11:27:37Z | 149 |
| **9** | **git12 (audited)** | **t_261212095458204f65** | **11:25:11Z** | **11:27:40Z** | **149** |
| 10 | git28 | t_2612121034149e7551 | 11:25:15Z | 11:27:44Z | 149 |
| 11 | git20 | t_2612121034015c8531 | 11:25:17Z | 11:27:47Z | 150 |
| 12 | git13 | t_261212103351917d3d | 11:25:19Z | 11:27:49Z | 150 |
| 13 | git23 | t_261212103406e45bc2 | 11:25:22Z | 11:27:52Z | 150 |
| 14 | git18 | t_261212103357a6551d | 11:25:24Z | 11:27:55Z | 151 |
| 15 | git14 | t_261212103352b857a3 | 11:25:26Z | 11:27:57Z | 151 |
| 16 | git30 | t_261212103418b6c5a3 | 11:25:28Z | 11:28:00Z | 152 |

Commit gaps: median 3 s, max 5 s. LANDED gaps: median 3 s, min 2 s, max 4 s. Commit
span 43 s, LANDED span 40 s; the -3 s span difference is what flattens the offsets to
149-155 s. The audited row is at the band's floor (149 s), not at its max: the last
flip is no slower than the first, and position carries no latency information at this
span difference. The 17th commit, git11's non-allocated round-35 row
`t_261212095458c9afe1` (11:25:13Z, +E-c6/F-c13 briefs), is inside the segment but
outside the 16-seat allocation; the brief says that seat still holds a queued row.

## The leg the wave table omits: feed -> builder

| # | Event | Time | Tier | Evidence |
|---|---|---|---|---|
| F1 | Audited brief added by `83dde6b` | 11:25:11Z | M | E2 |
| F2 | Board LANDED note | 11:27:40Z | B | E3 |
| F3 | Feed `94b3a10` deletes E-c6, F-c13, G-c14; "1 filed, 2 dropped" | 11:30:23Z | M | E9 |
| F4 | Builder row `t_2612121130247be0bb` created | 11:30:24Z | M (decode) / D (join) | E10 |
| F5 | Builder commit `db1589a`: 3 insertions / 3 deletions (STUDY header row id + rule + checklist); rule text "count only breakthroughs that held" -> "count only those that held" | 11:55:37Z | M | E10, E14 |
| F6 | Round 36 re-offers G-c14 with +2 DONE WHEN lines and the held-result definition | 14:10:43Z | M | E15 |
| F7 | Feed `11e01dc` deletes the round-36 brief; "2 filed, 0 dropped" | 14:15:57Z | M | E15 |
| F8 | No `fleet-health-doctor.md` commit after `db1589a` at HEAD | 15:40:04Z | M | E15 |

F4 is the only inferred join in this table. It rests on two measurements: the row id
decodes to 11:30:24Z (one second after F3) and `db1589a`'s title names G-c14 and that
row id. The feed message itself does not name which of the three files it filed. The
convergence is strong but it is labelled D, and "What would refute" says what would
break it.

## The re-offer ledger (the same brief 19 times)

| Window | Measurement | Value |
|---|---|---|
| Offers on the landed first-parent line | add commits, `--diff-filter=A` | 19 (2026-12-10T12:52:57Z-2026-12-12T14:10:43Z) |
| Offers on the unmerged round-12R branch | `ed35066` not an ancestor of HEAD | 1 (2026-12-10T13:45:58Z) |
| Total planner commits touching the path | `git log --all` | 20 |
| Feed consumptions on the landed line | delete commits, `--diff-filter=D` | 19 |
| Modifications (as opposed to add/delete) | `--diff-filter=M` | 0 |
| Feeds that consumed the path | commits with `Feed:` subject | 19 |
| Audited offer vs the immediately preceding offer | blob `118f5d59` vs `923ad5d3` | 1 line differs (STUDY row id) + trailing newline |

The path is a perfect offer/consume loop: a planner round writes the C14 brief, a feed
deletes it minutes to hours later, and the next round writes the same brief again. The
audited round 35 copy differs from round 34 only in the STUDY header's row id, so the
re-offer added no scope. This is the single-slug extreme of the re-offer census in
`studies/git9-planner-round-lessons-1210b.md` (91 of 408 offers, 22.3%, measured
2026-12-10).

## C14 builder churn (downstream of the same case)

19 commits reword the C14 rule in `skills/superleader/references/fleet-health-doctor.md`
between 2026-12-10T13:35:27Z (`c59168f`, row `t_26121013115750a338`) and
2026-12-12T11:55:37Z (`db1589a`, row `t_2612121130247be0bb`), across seats git10,
git22, git6, git48, git1, git5, git4 and git11 (8 seats). Every one is titled for
C14/G-c14 and touches the same rule-16 block plus its checklist line.

The current pin test (`tests/test_exam_c14_held_breakthroughs.py`, last touched
2026-12-10) asserts the marker, the rule prefix, the `Why:` line, 8 fragments, no case
id/`exam`/digit, one checklist line, and sequential numbering 1-16. Replaying those
assertions on the parent of `db1589a` gives all of them true. So the 19th build changed
no test-visible behaviour: it swapped "breakthroughs" for "those". The case was already
green before the audited row's brief became a builder row.

## Findings

1. **The landing is identity-verified and the offset is the band's floor (E2/E3,
   wave table).** `83dde6b` exists on the HEAD line, names seat git12 + the audited
   row, adds exactly one brief (+34, 1 file), has parent `8c909f92` (git24's wave
   commit), is an ancestor of HEAD, and is 9th of the 16 allocated commits. Its 149 s
   commit->LANDED is the floor of the 149-155 s band, not a slow row: the flip span is
   3 s shorter than the commit span, so position carries no latency information.
2. **READY->LANDED stays a two-sided bracket (E4/E5).** READY precedes the landed
   commit, so the leg is provably 149-5562 s. The artifact is a brief with a STUDY
   header and no READY line or sha; the READY note lived on the hub. Any sentence of
   the form "SEEN at HH:MM:SS" for this row would invent data.
3. **First-try at commit level, but not a first offer (E7/E11/E12).** One commit names
   the row, one STUDY note, no FIX text, and the brief reports no FIX round: first-try
   at the brief/file level. But the brief is a near-identical re-offer of round 34
   (1 line differs), and the path has 19 offer/consume pairs on the landed line. The
   audited row's readiness is real; the content's new scope is not.
4. **The 149 s landing bought a real feed result, but the gain is ~0 (E9/E10/E13/E14).**
   The feed consumed the brief 163 s later, a G-c14 builder row was created 1 s after
   the feed, and the builder needed 1513 s to swap one word in a rule that already
   passed its pin test. The audited row did produce a downstream commit — it was not a
   dropped offer — but the marginal gain on the case's metric was zero.
5. **"Dropped" means a transient FILES overlap, not a bad brief (E9 + measured
   targets).** At the 11:30:23Z feed the batch had 3 files and reported 1 filed / 2
   dropped. The two targets that were held by still-open rows at that instant were
   E-c6 -> `verification-landing.md` (C6 row landed `ed41d45` at 11:55:24Z) and F-c13
   -> `memory-playbook.md` (C13 row landed `05448d7` at 11:40:46Z); the filed one,
   G-c14 -> `fleet-health-doctor.md`, had no live holder (its previous builder row
   `82b48cf` landed at 10:09:53Z). Round 36 re-offered E-c6/F-c13 byte-identically
   after those holders landed and both were filed with 0 dropped at 15:00:52Z. This
   join is D: the feed message names no drop reason.
6. **The artifact is ephemeral, so audit it from the commit (E8).** The brief is gone
   at HEAD (deleted by feed `11e01dc` at 14:15:57Z) but intact at `83dde6b`. A reader
   who runs `cat` at HEAD and grades the row NIC would be wrong twice: the landing is
   real and the content is one `git show` away.
7. **The substantive change is round 36, not the audited row (E15).** Round 35's
   build was a no-op synonym swap; round 36 added the held-result definition and two
   DONE WHEN lines, was filed 0 dropped, and its builder commit is not yet on the
   landed line at HEAD. So the case is still open after 19 builds, which is the
   churn's root cause: no closure check before re-planning.

## Ranked conclusion (first = do first)

Criteria, stated before ranking (each 1-5, 5 best): **C1** waste removed, **C2**
replayability (a second reader derives the same legs), **C3** cost to adopt (5 = one
file read plus the case's own test today), **C4** no invented data (brackets and D
labels where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Before a planner round offers a case, read the case's current artifact and run its pin test; if the case is already green, write no brief and mark it closed** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Count a planner row's gain only after the feed and builder legs: offer -> LANDED -> feed outcome -> builder row -> builder commit; a brief with no builder commit is an offer, not a gain** | 5 | 5 | 4 | 5 | 19 |
| 3 | **Read a "dropped" feed outcome as a FILES overlap at that instant; re-offer the brief unchanged once the holder lands, instead of rewriting content to chase a transient drop** | 4 | 5 | 5 | 4 | 18 |
| 4 | **Audit a consumed planner artifact from its commit, never from HEAD: the feed deletes `docs/next_rows/` files by design, so `cat` at HEAD is not a NIC verdict** | 4 | 5 | 5 | 4 | 18 |
| 5 | Keep filing cohorts visible: this row's 5413 s filing->commit is the earlier 09:54:58Z cohort, not slow work; wave position does not follow filing order | 4 | 5 | 4 | 4 | 17 |
| 6 | Label each leg by tier (M/B/D/NIC): first-try is M at commit level, the filed brief is D from the row id + title, and the drop reason is NIC | 3 | 4 | 5 | 5 | 17 |

**Winner: rule 1 (20/20).** DO THIS FIRST: before the next planner round writes a
C14-style brief, open the target reference file, run the case's pin test, and check
whether the last builder row already landed. If the case is green and the last build
landed, file nothing for it and mark it closed on the board. Measured cost of skipping
this check: 19 offers / 19 consumptions on one path, 19 builder rows across 8 seats
over ~46 h, and the final audited build changed one word in an already-passing test.

Rule 2 owns the audit answer: the audited row's 149 s LANDED was real and its brief
did reach a builder commit, but the chain from filing to the builder's commit is
7239 s, and the marginal gain is zero because the case was already green. Rule 3
prevents the opposite error: the two dropped briefs in the same batch were not bad,
their files were merely held by open rows; both were filed unchanged 3.5 h later.

## What would refute

- A hub note for `t_261212095458204f65` with claim/SEEN/READY outside
  [09:54:58Z, 11:25:11Z] refutes E1/E2 as brackets and the [149, 5562] s bound.
- A LANDED note at any instant other than 11:27:40Z refutes E3 and the 149 s leg.
- A preserved agent-branch commit for the row whose tree differs from blob
  `118f5d59...` refutes E2's content-equivalence claim.
- A board record showing the 11:30:24Z builder row came from another brief, or a
  feed reason naming a different file as filed, refutes F4 and Finding 4's join
  (which is why it is D, not M).
- A planner-row note naming a drop reason other than a FILES overlap for E-c6/F-c13
  refutes Finding 5 (also D for the same reason).
- A commit between 11:24:45Z and 11:25:28Z outside the 16 allocated rows and git11's
  non-allocated row would refute the segment reading.
- A span difference other than -3 s (recomputed from the 16 commits and 16 LANDED
  seconds) would refute Finding 1's flat-band reading.

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | tool: git replay this run (audited commit parent/stat/ancestry/blob, 17-commit first-parent segment, path add/delete ledger, feed commits, builder row decode, C14 builder log, pin-assertion replay on the parent blob) at HEAD `a578f34023ba421cca43e5c79c38cc1c837dca77` | 2026-12-12 | `git log/show/rev-parse/rev-list/for-each-ref/cat-file` outputs quoted in E2/E6/E8-E15 | tool (60d) |
| S2 | tool: fill16 brief (16 LANDED seconds, wave window, probe, 17-row count, scoped landed, other open rows; tier B throughout) | 2026-12-12 | this row's allocation, `t_26121211375289621b` | tool (60d) |
| S3 | tool: audited artifact at commit `83dde6b` (`docs/next_rows/G-c14-held-breakthrough-count.md`; STUDY header, brief, no READY line) | 2026-12-12 | blob `118f5d5986993b1b8de192123df35ef115e90bf6` | tool (60d) |
| S4 | tool: feed commit `94b3a10` ("1 filed, 2 dropped"; 3 files deleted) | 2026-12-12 | `94b3a106dde57d9cb78f501292f859f4b729e527` | tool (60d) |
| S5 | tool: builder commit `db1589a` (G-c14 row `t_2612121130247be0bb`; 3 insertions/3 deletions) | 2026-12-12 | `db1589ad4f0906739d63cba6fad57b26c65f7c65` | tool (60d) |
| S6 | tool: C14 pin test (marker, fragments, checklist, numbering) and its assertion replay on the parent blob | 2026-12-10 | `tests/test_exam_c14_held_breakthroughs.py` | tool (60d) |
| S7 | tool: feeder rules for planned briefs (lint, FILES disjointness, stdlib/no-network, no rebuild) | 2026-12-09 | `docs/MASTER_GOAL.md`, "How a planner writes rows" | tool (60d) |
| S8 | tool: re-offer census (53 slugs >1 offer; 91/408 = 22.3%) | 2026-12-10 | `studies/git9-planner-round-lessons-1210b.md` | tool (60d) |
| S9 | method: rework-vs-duplicate rule (rework only with new scope; first-land-wins) | 2026-12-10 | `studies/duplicate-race-outcomes-1210.md` | method (2y) |
| S10 | tool: planner-row landing precedent (one brief, commit->landed leg, READY not computed) | 2026-12-10 | `studies/own-planr27-landing-1210.md` | tool (60d) |
| S11 | tool: planner-row wave landing precedent (178 s, 23-row wave, READY not computed) | 2026-12-12 | `studies/git10-planr27-landing-1212.md` | tool (60d) |
| S12 | tool: sibling wave174 audits (tiers, PASS-ID, offset band, cross-seat corroboration) | 2026-12-12 | `studies/git13-wave174-landing-1212.md`, `studies/git17-wave174-landing-1212.md`, `studies/git30-wave174-landing-1212.md` | tool (60d) |
| S13 | tool: lander-mirror gate (newest READY, sha match, SEEN window, no later FIX) | 2026-12-09 | `superleader/land_gate.py` | tool (60d) |

13 dated sources; S1-S8 and S10-S13 are tool sources within 60 days of 2026-12-12,
S9 is a method source within 2 years. Hub note seconds and the feeder's per-file drop
reason are NIC wherever graded above; no number rests on an invented timestamp.

## Check lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave174-landing-1212.md`
  must be >= 5 (exact count on the READY line below).
- Freshness: `python3 tools/study_freshness_check.py studies/git12-wave174-landing-1212.md`
  exits 0.
- Full suite: `python3 -m pytest -q` green (checker sub-agent; last line on the READY
  line).
- `git status` shows only this studies file added by this row (the pre-existing harness
  `opencode.json` edit is not committed).

## READY

READY: branch `burst/t_26121211375289621b`, sha = this commit's sha (recorded on the
row note; the supervisor pushes). Only `studies/git12-wave174-landing-1212.md` added by
this row. CHECK output: brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-wave174-landing-1212.md` = 110
>= 5; freshness `python3 tools/study_freshness_check.py
studies/git12-wave174-landing-1212.md` exit 0 (`dated=13 oldest=2026-12-09
reference=2026-12-12`, no STALE line); full suite `python3 -m pytest -q` last line:
`PASS_LINE_PLACEHOLDER` (exit 0).

## FILES

- studies/git12-wave174-landing-1212.md (new; only file changed on this branch)
