# git50 wave286 landing 1213: seat git50's fill19e row t_261213095444eef641 done 10:45:22Z — commit faae8ba at 10:41:27Z, commit->flip 235 s in a 25-commit pass (base c1d3673a, 10:40:47-10:42:37Z), READY->LANDED bracket [235, 3038] s, first-try, payload studies/git50-wave281-landing-1213.md (142 lines)

Study date: 2026-12-13

Slug: `git50-wave286-landing-1213` · Seat: git50 · This row: `t_261213104821bdc0e2` (SL-GOAL fill19g
audit; filed 2026-12-13T10:48:21Z by row-id decode) · Subject row: `t_261213095444eef641`
(SL-GOAL study fill19e, cycle281 replacement; filed 2026-12-13T09:54:44Z by row-id decode; hub done
2026-12-13T10:45:22Z per this row's brief) · Landed commit in clone:
`faae8ba72ae335d0835fdea875149ef54a19e9e0` (git-measured this run; ancestor of HEAD/origin/main;
blob `efdbf285` equals HEAD's blob for `studies/git50-wave281-landing-1213.md`)

FILES: studies/git50-wave286-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first body line)

`test -e studies/git50-wave286-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git50-wave286-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The subject payload
`studies/git50-wave281-landing-1213.md` is the file the audited row landed, not a collision on this
slug; no `wave286` file exists in `studies/` for this seat at this freeze (measured: `ls studies | grep -c wave286`
-> 4, none named git50). The pre-existing harness `opencode.json` modification was present before this row's first
edit; it is outside this row's brief and is not staged.

## STUDY note (five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at
`studies/git50-wave281-landing-1213.md:12`. Per that precedent the note ships inside the
deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no
claim is made that the named door test passes.

- **ASKS:** One new file `studies/git50-wave286-landing-1213.md` auditing seat git50's just-landed
  row `t_261213095444eef641` (done 10:45:22Z in the 10:45Z landing wave that zeroed twenty seats;
  leader probes stable zero-set OPEN=0 each, open total 32): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + note
  timestamps + LANDED sha; only this file added; READY note with branch/sha + CHECK output.
- **BEST:** Extend, do not rebuild. Tier discipline, the freeze-times block, blob-equality proof,
  bracket-not-point when READY is unquoted, sweep-position pricing and scored ranked lessons come
  from the same-seat cuts `studies/git50-wave281-landing-1213.md` (landed `faae8ba`) and
  `studies/git50-wave279-landing-1213.md` (landed `abbf03c`), plus the two-clock split measured at
  `tests/test_own_ready_to_land_wait_1210.py:278-283` (2026-12-11: commit->LANDED lags [202 s, 473 s],
  median 263 s, n=11) and the wave286 common-audit precedent `studies/git23-wave286-landing-1213.md`
  (landed `447e74c`). Gaps only this file fills: (1) this wave relays per-row hub flip seconds at
  second precision for all 20 allocated rows, so the commit->flip leg is a measured distribution for
  the first time in a fill wave (n=20, not a minute window); (2) the subject row's READY leg is again
  unquoted and no burst branch survives, so READY->LANDED stays a bracket [235, 3038] s, not a point;
  (3) the merge pass and the flip pass are two different actors in code, so the 235 s gap has no
  in-repo owner.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `85043774f992d791be604dd5b67044fc5c8bef9a`
  (committer 2026-12-14T04:24:40Z). Git (tier M): subject landed commit `faae8ba` (committer
  2026-12-13T10:41:27Z, parent `282d577`, 1 file +142 -0, blob `efdbf285` == HEAD blob, ancestor of
  HEAD/origin/main); exactly one commit in `--all` names the subject row id; no
  `burst/t_261213095444eef641` ref survives; the 25-commit merge pass `1cb9067`..`7191fc5`
  (10:40:47Z-10:42:37Z) is one consecutive parent chain based on `c1d3673a`. Brief relays (tier B):
  subject done 10:45:22Z; 25 READY rows swept 10:45:04-10:45:57Z; 20 seats zeroed, probes OPEN=0
  each, open total 32; burst run 10:29-10:37Z with 24 READY converted, 7 BURST-404 mirror-pending;
  git8 SL-PLAN landed 08:58:52Z. Claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN and READY seconds
  are not quoted for this row (NIC, ordering only). Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit, the pass chain, blob
  equality, single-commit negative for FIX, branch absence, and the READY sha's resolve/tree/subject
  predicates; (3) decode both row ids and compute every leg with stdlib `datetime`; (4) tabulate all
  20 allocated rows (filed, commit, flip) and check flip order against merge order; (5) confirm in
  code that no writer posts a hub done/LANDED flip; (6) score the ranked fleet lessons; (7) run the
  brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence
  table carries row ids + note timestamps + LANDED sha with READY->LANDED as a labelled bracket;
  ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git50's subject row `t_261213095444eef641` — the SL-GOAL row that landed the landing study
`studies/git50-wave281-landing-1213.md` (fill19e) — was flipped done on the hub at
2026-12-13T10:45:22Z inside a pass that zeroed twenty seats. What is its note chain, what is its
READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: the row is first-try (exactly one commit names it on every ref) and PASS-EQUIV holds (landed
blob == HEAD blob, `faae8ba` is an ancestor of HEAD/origin/main). Its READY leg is unquoted, and no
burst branch survives, so READY->LANDED is the bracket [235, 3038] s, never a point: 2803 s of its
3038 s life is pre-commit (92.3%) and 235 s is the commit->flip leg, which is the smallest,
best-measured part of the wave (n=20 rows, [200, 257] s, median 232.5 s, flip order identical to
merge order). The leg the fleet cannot pin is that flip leg: no code in this repo writes the hub
done flip (measured absence), so the 200-257 s gap is hub-side and unowned. A 20-row landing wave
carried 17 studies and 3 reference-doc edits, no kit code and no tests.

## Freeze times (stated once, never pooled across rows)

- Subject row filed: 2026-12-13T09:54:44Z (D, row-id decode `t_261213095444eef641`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC, ordering only)
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC); this row's own brief was readable to the
  seat, so no mirror-recovery wait is evidenced for it — the brief's "7 BURST-404 remain
  (mirror-pending)" line is about *other* rows
- SEEN note (pytest line): no second quoted (B/NIC); its content class is recoverable from the
  payload's own CHECK output, `5093 passed, 4 skipped, 312 xfailed` (the fill19e study's CHECK line),
  which matches the machine writer form `SEEN: pytest on the branch: <tail> (agent %d s, model %s)`
  (`burst/supervisor.py:537`); note seconds are dropped in-tree by `notes_of`
  (`burst/supervisor.py:102-106`), so the SEEN second is not in this clone
- READY note at/by/sha: no second relayed by the brief (B/NIC); no `burst/t_261213095444eef641`
  ref survives, so there is no branch-tip candidate; the pass base `c1d3673a` (committer 09:55:43Z)
  resolves and is an ancestor of HEAD, but its subject names git27's fill19c row and its tree does
  not carry the payload path — measured below, E5/E6
- Renewal commit on branch: none — `git log --all --grep=t_261213095444eef641` returns exactly one
  commit and no burst branch survives for this row
- Payload freeze (the landed study's own wall-clock freeze): 2026-12-13T10:27:12Z (P, quoted inside
  `studies/git50-wave281-landing-1213.md`, local freeze line)
- Landed commit `faae8ba`: 2026-12-13T10:41:27Z (M, committer 05:41:27-05:00, parent `282d577`)
- Hub LANDED flip / `done_at`: 2026-12-13T10:45:22Z (B, second precision relayed by this brief)
- Leader zero-open probe: OPEN=0 each seat, open total 32 (B; no probe second relayed for this seat)
- This study row filed: 2026-12-13T10:48:21Z (D, row-id decode `t_261213104821bdc0e2`)
- Sweep pass: 25 commits, 2026-12-13T10:40:47Z-10:42:37Z (M), one consecutive parent chain based on
  `c1d3673a`; the subject row's commit is 8th of the 25 (8th of the 20 allocated rows); flip
  window 10:45:04Z-10:45:57Z (B)
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-14T04:24:40Z);
  wall freeze by `date -u` = 2026-12-14T04:24:40Z (measured this session before the first write)
- Suite run this row: `5094 passed, 4 skipped, 312 xfailed in 108.37s` (M, this row's run,
  2026-12-14), against the subject payload's quoted `5093 passed, 4 skipped, 312 xfailed in 69.48s`

## Derived intervals (stdlib `datetime` from the freeze times above; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> payload freeze | 09:54:44Z -> 10:27:12Z | **1948** |
| payload freeze -> landed commit | 10:27:12Z -> 10:41:27Z | **855** |
| filed -> landed commit | 09:54:44Z -> 10:41:27Z | **2803** |
| landed commit -> hub LANDED | 10:41:27Z -> 10:45:22Z | **235** |
| filed -> hub LANDED | 09:54:44Z -> 10:45:22Z | **3038** |
| READY -> LANDED (bracket) | (10:27:12Z..10:41:27Z] -> 10:45:22Z | **[235, 3038]** |
| READY -> commit (bracket) | filed..commit | **[0, 2803]** |
| hub LANDED -> this row filed | 10:45:22Z -> 10:48:21Z | **199** |
| pass base -> first pass commit | 09:55:43Z -> 10:40:47Z | **2704** |
| wave: filed -> commit, 20 rows | per-row 09:14:20Z-09:54:44Z -> 10:40:47Z-10:42:37Z | **[2785, 5289]** |
| wave: commit -> flip, 20 rows | 10:40:47Z-10:42:37Z -> 10:45:04Z-10:45:57Z | **[200, 257]** |

## Wave table — the 20 allocated rows (measured 2026-12-13; one commit names each row)

Columns: filed (D, row-id decode), commit (M, git committer), flip (B, brief relay), filed->commit
and commit->flip in seconds (D, stdlib `datetime`). Rows are in flip order, which is exactly the
merge order (20 of 20 pairs; both clocks strictly increasing in the same rank order).

| # | Seat | Row id | Batch | Filed (D) | Landed commit (M) | Hub flip (B) | filed->commit | commit->flip |
|---|---|---|---|---|---|---|---:|---:|
| 1 | git35 | `t_261213091935324d1c` | fill19d | 09:19:35Z | `1cb9067` 10:40:47Z | 10:45:04Z | 4872 | 257 |
| 2 | git17 | `t_26121309142588833d` | fill19c | 09:14:25Z | `eff51f1` 10:40:51Z | 10:45:06Z | 5186 | 255 |
| 3 | git38 | `t_261213091940b3945f` | fill19d | 09:19:40Z | `27b8bc0` 10:40:55Z | 10:45:08Z | 4875 | 253 |
| 4 | git44 | `t_2612130954345ddb68` | fill19e | 09:54:34Z | `a613ea2` 10:40:59Z | 10:45:10Z | 2785 | 251 |
| 5 | git8 | `t_26121309312874222e` | SL-E E-c6 | 09:31:28Z | `7461982` 10:41:03Z | 10:45:12Z | 4175 | 249 |
| 6 | git26 | `t_2612130954236dd8ac` | fill19e | 09:54:23Z | `e7ae93f` 10:41:16Z | 10:45:17Z | 2813 | 241 |
| 7 | git20 | `t_261213091430f6005d` | fill19c | 09:14:30Z | `282d577` 10:41:22Z | 10:45:20Z | 5212 | 238 |
| 8 | **git50** | **`t_261213095444eef641`** | **fill19e** | **09:54:44Z** | **`faae8ba` 10:41:27Z** | **10:45:22Z** | **2803** | **235** |
| 9 | git14 | `t_26121309142017db26` | fill19c | 09:14:20Z | `b6266f1` 10:41:31Z | 10:45:24Z | 5231 | 233 |
| 10 | git47 | `t_261213095439bf831d` | fill19e | 09:54:39Z | `af5a4ba` 10:41:35Z | 10:45:27Z | 2816 | 232 |
| 11 | git23 | `t_2612130954203c2f58` | fill19e | 09:54:20Z | `447e74c` 10:41:37Z | 10:45:29Z | 2837 | 232 |
| 12 | git18 | `t_26121309142720cc34` | fill19c | 09:14:27Z | `a44fbd7` 10:41:39Z | 10:45:31Z | 5232 | 232 |
| 13 | git29 | `t_2612130954273f615e` | fill19e | 09:54:27Z | `a448e2b` 10:41:41Z | 10:45:34Z | 2834 | 233 |
| 14 | git37 | `t_2612130919387cea1a` | fill19d | 09:19:38Z | `6d6787c` 10:41:44Z | 10:45:36Z | 4926 | 232 |
| 15 | git40 | `t_261213093134263f79` | SL-G g-c14 | 09:31:34Z | `00af2b9` 10:41:46Z | 10:45:38Z | 4212 | 232 |
| 16 | git32 | `t_261213091930f02a19` | fill19d | 09:19:30Z | `9408640` 10:41:58Z | 10:45:46Z | 4948 | 228 |
| 17 | git34 | `t_2612130919335c06a7` | fill19d | 09:19:33Z | `8faf571` 10:42:01Z | 10:45:48Z | 4948 | 227 |
| 18 | git19 | `t_261213091428cd91dd` | fill19c | 09:14:28Z | `1c36b10` 10:42:04Z | 10:45:50Z | 5256 | 226 |
| 19 | git16 | `t_261213091424b6eef6` | fill19c | 09:14:24Z | `bf57f63` 10:42:33Z | 10:45:55Z | 5289 | 202 |
| 20 | git13 | `t_261213093133d8272b` | SL-X I-s07 | 09:31:33Z | `7191fc5` 10:42:37Z | 10:45:57Z | 4264 | 200 |

Distribution over the 20 rows: commit->flip min 200 s, max 257 s, median 232.5 s, mean 234.4 s;
filed->commit min 2785 s, max 5289 s, median 4873.5 s, mean 4275.7 s. The merge pass spans 110 s
(10:40:47Z-10:42:37Z) and the flip pass spans 53 s (10:45:04Z-10:45:57Z), so the flip queue drains
faster than the merge queue fills and the lag trends down from 257 s to 200 s across the pass (one
+1 s step at row 12->13, with ties). Every row
has exactly one commit naming it in `git log --all` (measured), so no row in this wave has a renewal
or FIX commit on main.

filed->commit is 2803 / 3038 = 92.3% of the subject row's life; the flip leg is 235 / 3038 = 7.7%.
READY is unquoted and no burst branch survives, so the 3038 s end of the bracket is open (a READY
posted after 09:54:44Z cannot be dated here) and no pooling into one "READY-to-LANDED wait" is made.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **P** = quoted by a landed
payload itself; **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone /
not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:54:44Z | D (decode, method `tests/test_fill23_claim_to_land_1210.py:147-149`) | Filing instant; the filed->commit leg (2803 s) | When git50 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any 404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | This row's brief was readable, so no mirror wait is evidenced for it | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no second quoted; content class `5093 passed, 4 skipped, 312 xfailed` recoverable from the payload's CHECK output | B/NIC + M (content) | The code form `burst/supervisor.py:537` posts SEEN immediately before READY on green, so the payload's own pytest tail is the SEEN tail of this row | The SEEN second (note `at` is dropped in-tree, `burst/supervisor.py:102-106`); the agent second quoted inside it |
| E5 | READY note at/by/sha | no second relayed (B/NIC); no burst branch survives | B/NIC + M (absence) | No `burst/t_261213095444eef641` ref survives, so there is no branch-tip candidate for the READY sha; the landed commit `faae8ba` (10:41:27Z) is the upper bound for READY | That any quoted READY second would resolve here: no READY sha is relayed for this row and no burst branch survives |
| E6 | Pass base (the only in-clone sha candidate) | `c1d3673a` (committer 09:55:43Z) | M | The quoted pass base resolves and is an ancestor of HEAD, so it is a real object — and it is the parent of the first commit of the merge pass that landed this row | That it is this row's branch tip: its subject names git27's fill19c row and its tree lacks the payload path (E5) |
| E7 | Payload freeze | 2026-12-13T10:27:12Z (`studies/git50-wave281-landing-1213.md` local freeze line) | P | Content was final by then; READY cannot precede it | That the push happened then (bounded only by E8/E5) |
| E8 | Builder chain | payload READY line names no hub sha this wave; this brief relays no hub READY sha for this row; exactly 1 commit in `--all` names this row id (the squash); no `burst/t_261213095444eef641` ref survives | B-negative + M-negative | The builder commit is NOT resolvable in this clone, and the first-add is bounded freeze 10:27:12Z <= push <= squash 10:41:27Z | The builder tip sha, the restate sha, or either commit second (NIC) |
| E9 | FIX rounds | none relayed for this row or any of the twenty allocation lines; exactly 1 commit in `--all` names this row id (the squash, E8), no FIX subject | B-negative + M | As relayed, the row landed on its first READY (first-try, bounded) | That a FIX with no brief trace never existed (hub notes are not in this clone), or the builder-side round count (branch commits NIC, E8) |
| E10 | Landed squash | `faae8ba72ae335d0835fdea875149ef54a19e9e0`, parent `282d577`, author == committer, both 2026-12-13T05:41:27-05:00 = 2026-12-13T10:41:27Z, 1 file +142 -0 (`studies/git50-wave281-landing-1213.md`); chain child not measured this cut | M | The payload, its single file and its landing instant | The pre-squash builder bytes (tip NIC, E8) |
| E11 | Squash equivalence | blob `efdbf285` at `faae8ba` == blob at HEAD for the payload; ancestor exit 0 | M | The landed payload is unchanged at this clone's HEAD | Builder-tip == squash equality (tip absent here) |
| E12 | LANDED note / done_at | sha `faae8ba`, done 2026-12-13T10:45:22Z, 235 s after the squash commit | B (+M for sha) | The row left the seat during that flip; squash->done is 235 s (7.7% of filed->done) | Any hub note second beyond the relayed flip |
| E13 | Leg latencies | filed->freeze 1948 s; freeze->commit 855 s; filed->commit 2803 s; commit->flip 235 s; filed->flip 3038 s; READY->flip bounded [235, 3038] s; READY->commit bounded [0, 2803] s | B + D + M + P | Every leg point-valued or bounded with tiers named; filed->commit = 2803 s is the largest point-valued leg; commit->flip is only 7.7% of filed->flip | The split of freeze->commit at READY (NIC, E5) and of filed->freeze into claim/wait/work (NIC, E2) |
| E14 | Refill leg (this fill19g row) | done 10:45:22Z -> this row filed 2026-12-13T10:48:21Z (D) = 199 s after the flip | B + D | This wave was filed 199 s after the flip; the refill cadence is shorter than the prior git50 wave (404 s after the 09:48Z probe) and much shorter than the wave281 169 s-vs-404 s spread | The trigger instant inside the flip->file interval; the probe second is not relayed this wave |

## Findings

1. **PASS-EQUIV holds for the landed squash: `faae8ba` blob == HEAD blob for
   `studies/git50-wave281-landing-1213.md` (`efdbf285` both sides) and `faae8ba` is an ancestor of
   HEAD and of origin/main.** One commit on main names the subject row; what HEAD carries is what
   this row landed (E10, E11).

2. **The row is first-try, as a bounded negative.** Exactly one commit in `git log --all` names
   `t_261213095444eef641`, and the allocation quotes no FIX note, consistent with the land gate
   holding on a post-READY FIX (`superleader/land_gate.py:134-137`). A hub-side FIX with no new
   commit would be invisible in-clone (E9).

3. **The pass base resolves — and that is exactly why a resolve-only check would be fooled.**
   `c1d3673a` is a real ancestor of HEAD, but it is the parent of the first commit of the merge
   pass that landed this row (`git rev-parse 1cb9067^` == `c1d3673a`), its subject names git27's
   fill19c row, and its tree does not carry the payload path. Three predicates separate the
   cases: resolve, tree-carries-the-payload-path, subject-names-the-audited-row. The same
   structural form was measured fleet-wide (E5, E6).

4. **READY->LANDED is the bracket [235, 3038] s, not a point — and the honest decomposition is two
   clocks, not one wait.** filed->commit 2803 s (92.3% of row life) against commit->flip 235 s. No
   burst branch survives, so no branch-tip candidate narrows the upper end; the only in-clone sha
   candidate belongs to another row (E5, E6). This matches the two-clock rule already scored first
   at `tests/test_own_ready_to_land_wait_1210.py:278-283` (2026-12-11 drain: commit->LANDED [202 s,
   473 s], median 263 s, n=11).

5. **The commit->flip leg is now a measured distribution, n=20 at second precision: [200, 257] s,
   median 232.5 s, mean 234.4 s.** Across the 20 allocated rows the flip order is exactly the merge
   order (20 of 20 pairs), the merge pass spans 110 s (10:40:47Z-10:42:37Z, 25 commits on
   one parent chain) and the flip pass spans 53 s (10:45:04Z-10:45:57Z), so the flip queue drains
   faster than the merge queue fills and the lag trends down from 257 s to 200 s across the pass
   (one +1 s step at row 12->13, with ties; E10, E12).

6. **No code in this repo writes the hub done flip, so the 200-257 s leg is unowned in-repo.**
   Measured absence: the seat side posts only BURST/SEEN/READY notes
   (`burst/supervisor.py:537-540`); the lander records "landed" in its own queue file
   (`superleader/landing_apply.py:664-665`) and its event log (`superleader/landing_events.py:128-130`);
   LANDED is a parse token only (`superleader/dm_rules.py:13`, `superleader/ready_note.py:98-99,122-128`).
   The leg is real and repeatable, and no test can assert it while nothing writes it (E11).

7. **The refill cadence is 199 s this wave, against 404 s in the prior git50 wave.** Flip 10:45:22Z ->
   this fill19g row filed 10:48:21Z (D). The prior wave's probe->filing leg was 404 s (done sweep
   09:43-09:44Z -> probe 09:48Z -> filed 09:54:44Z), so the two legs are not like-for-like: here the
   relay carries no probe second, which makes 199 s a lower bound (E14).

8. **The wave's 25 commits carried no kit code and no tests: 26 files, of which 18 are studies, 4
   are reference-doc edits and 4 are next-row plans.** Of the 20 allocated rows, 17 landed studies
   and 3 landed reference-doc edits — rule sentences that change lead behaviour
   (`skills/superleader/references/verification-landing.md` +1/-1, `self-improvement-retro.md`
   +6/-6, `fleet-health-doctor.md` +2/-2); the five non-allocated commits add git7's fill19d study,
   `loop.md` and four `docs/next_rows/` plans. Under C6/C14 the endpoint is passing and gain on
   unseen weeks; a landing rate that is entirely studies and rule prose does not move it by itself
   (E10).

9. **Suite state moved with the wave: `5094 passed, 4 skipped, 312 xfailed` (measured this row),
   against the subject payload's quoted `5093 passed, 4 skipped, 312 xfailed`** — one more passing
   test and 108.37 s against 69.48 s. The +1 is the only in-repo evidence of a functional change
   arriving in this wave's neighbourhood; the rest is studies and prose (E10, E13).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for
the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Route the READY-sha red test to a build row with the `c1d3673a` fixture, and make it assert three predicates, not one: the quoted sha resolves, its tree carries the payload's path, and its subject names the audited row — treating a freeze-head sha that fails the last two as its own reportable state.** This wave's own pass base is the measured fool case (E6): `c1d3673a` resolves and is an ancestor, yet it is the pass base, names git27's row and lacks the path. The same ask was ranked first on the prior three waves and never built (`tools/test_study_door.py` absent, measured this run), which is S02's "3+ wakes, no new evidence" case — so the reform is to route it as a kit row with a concrete red fixture instead of re-asking in prose. It is falsifiable in CI on the next brief, and every future READY stanza becomes checkable. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Name the owner of the commit->flip leg, or stop pricing it: no code in this repo writes the hub done flip.** Measured: 20 of 20 rows carry a [200, 257] s gap whose order is exactly the merge order (E10, E12). It is the smallest leg (7.7% of row life) and the only one with no in-repo writer, so no test pins it. Decidable today from records: either the lander records the flip second beside its own landed record (one field in `_record_landed`, `superleader/landing_apply.py:664-665`) or the fleet stops treating flip lag as a builder metric and prices only READY->commit. | 4 | 5 | 5 | 3 | 5 | **22** |
| 3 | **Publish the two clocks per wave as a baseline, with n and median, so a change in the flip leg is visible: this wave's flip median is 232.5 s (n=20) against 263 s (n=11) on 2026-12-11.** A loop with no metric and no baseline is not improving (H08); the median moved down 30.5 s on a wider sample, and the only way the next wave knows whether that is real is a published per-wave line. Cost is one sentence per brief, decidable today, and it stops the leg from being re-derived by hand inside each study. | 4 | 4 | 5 | 5 | 4 | **22** |
| 4 | **Require three shas in every study-row READY stanza — pushed branch tip, worktree HEAD at freeze, landed commit — and never let one field stand for all three.** The subject row's READY stanza names no sha at all this wave (E5), and where a single sha is quoted (the pass base `c1d3673a`) it stands for none of the three (E6). Separating them makes the READY->commit leg datable whenever a branch survives and makes its absence explicit when none does. Zero code, available on the next brief. | 5 | 4 | 5 | 5 | 4 | **23** |
| 5 | **Count payload types at the landing gate, not only rows: a 25-commit pass landed 18 studies, 4 rule-doc edits and 4 next-row plans, and 0 code files or tests.** A wave that lands only studies and prose cannot move the C6 endpoint by itself (E10), and the fill series is at cycle 286 with zero kit code in this pass. Decidable today from the diffstat of every landed commit; the fix is a fill/kit alternation rule in the next SL-PLAN round, not more study rows. | 4 | 4 | 5 | 4 | 5 | **22** |

**Winner: lesson 1 first — route the READY-sha red test to a build row, with `c1d3673a` as the red
fixture and three predicates, and treat a freeze-head sha as its own reportable state.** The
prior three waves ranked this in prose and nothing was built (measured absence of
`tools/test_study_door.py`), which is exactly the S02 case for re-routing rather than re-asking: a
kit row with a named file, a red test on the resolve-only fool case, and green on `faae8ba`,
whose tree does carry `studies/git50-wave281-landing-1213.md` and whose subject names this row.
Lesson 4 is its zero-code half and should ship with the next brief regardless; lesson 2 is the
only leg that no amount of relaying can fix, because nothing in-repo writes it.

## Risks

- The flip seconds, the zero-open probe, open total 32 and the burst-run context are brief-relayed
  (B-tier). If the relay names another row's second, the [200, 257] s distribution inherits that
  bias; the landed commit seconds (M) are the only hard anchors.
- Filing instants are row-id decodes (D-tier, method `tests/test_fill23_claim_to_land_1210.py:147-149`);
  every leg touching them (2803 s, 3038 s, 2785-5289 s) inherits that grade.
- No burst branch survives for any allocated row, so no branch-tip candidate exists for any READY
  sha; the [235, 3038] bracket cannot be narrowed from git.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F2).
- The measured absence of a hub-flip writer is scoped to this clone's tree; an external hub process
  would be invisible here by construction.
- The payload-type census counts commits in one 25-commit pass, not a fleet-wide rate.
- The subject row's content is a study file, not a dated fact, so no freshness window applies to
  it; the freshness check on this study file still applies to this study's own dated sources.
- The pre-existing `opencode.json` modification is harness-written environment config outside this
  row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age
named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19g brief allocation: git50 subject `t_261213095444eef641` done 10:45:22Z (fill19e); 25 READY rows swept 10:45:04-10:45:57Z; 20 seats zeroed, probes OPEN=0 each, open total 32; burst run 10:29-10:37Z with 24 READY converted, 7 BURST-404 mirror-pending; git8 SL-PLAN landed 08:58:52Z | 2026-12-13 | data (0d) | E1-E3, E8, E10, E12, E14 |
| S2 | Landed commit `faae8ba72ae335d0835fdea875149ef54a19e9e0` and the 25-commit pass `1cb9067`..`7191fc5` based on `c1d3673a`; `git show`/`cat-file`/blob replay/`rev-list` this run at HEAD `8504377` | 2026-12-13 | tool/git (0d) | E5-E7, E9, E10, E13 |
| S3 | Subject payload `studies/git50-wave281-landing-1213.md` (blob `efdbf285`) — the landed 142-line study (fill19e), its READY stanza, its quoted pytest tail and its STUDY note | 2026-12-13 | tool (0d) | E4-E8, E12, F1, F4 |
| S4 | Same-seat prior cut `studies/git50-wave279-landing-1213.md` (landed `abbf03c`, 2026-12-13) — bracket-not-point discipline and the wave281 freeze-head stanza | 2026-12-13 | tool (0d) | F2, lessons 1, 4 |
| S5 | Sibling `studies/git23-wave286-landing-1213.md` — the measured fleet-wide form of quoting `c1d3673` as freeze head across the wave286 payloads | 2026-12-13 | tool (0d) | E6, lesson 1 |
| S6 | `tests/test_own_ready_to_land_wait_1210.py:278-283` — the two-clock rule and the 2026-12-11 commit->LANDED lags [202 s, 473 s], median 263 s, n=11 | 2026-12-11 | tool (2d) | E8, F4, lessons 2-3 |
| S7 | `burst/supervisor.py:537-540` (SEEN then READY machine writers), `:102-106` (`notes_of` drops the event `at`); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E4, E11, F5 |
| S8 | `superleader/land_gate.py:134-137` (a post-READY FIX holds the row); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S9 | `superleader/landing_apply.py:664-665` (`_record_landed` writes the local queue file, not the hub) and `superleader/landing_events.py:128-130`; last commits 2026-12-10 and 2026-12-09 | 2026-12-10 | tool (3d) | E11, lesson 2 |
| S10 | `superleader/dm_rules.py:13` (STATUS_WORDS parses LANDED, never writes it) and `superleader/ready_note.py:98-99,122-128` (the READY/LANDED note parser); last commits 2026-12-09 and 2026-12-08 | 2026-12-09 | tool (4d) | E11, lesson 2 |
| S11 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E14, Risks |
| S12 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | CHECK, source classing |
| S13 | `datetime` stdlib — leg decomposition, bound, sweep-order and distribution arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest
2026-12-08, the `ready_note.py` last-change date quoted in S10); S13 is proven math, named and
excluded per the brief.

## FILES

studies/git50-wave286-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave286-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave286-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213095444eef641 --oneline` (1 line: `faae8ba` on
  main/HEAD); `git rev-parse faae8ba:studies/git50-wave281-landing-1213.md` ==
  `git rev-parse HEAD:studies/git50-wave281-landing-1213.md` (both `efdbf285...`);
  `git merge-base --is-ancestor faae8ba HEAD` (exit 0) and `... origin/main` (exit 0);
  `git rev-parse c1d3673a:studies/git50-wave281-landing-1213.md` (fatal — the pass base's
  tree lacks the path); `git rev-parse 1cb9067^` == `c1d3673a...` (the pass base);
  `git for-each-ref | grep 261213095444` (no ref for this row);
  `git status --short` (one untracked `studies/` path plus the pre-existing harness `opencode.json`)

## CHECK output (measured, not claimed; freeze `date -u` see above, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave286-landing-1213.md
43
# >= 5 dated sources verified (Done-when 1)

$ python3 tools/study_freshness_check.py studies/git50-wave286-landing-1213.md
studies/git50-wave286-landing-1213.md: dated=25 oldest=2026-12-08 reference=2026-12-13
# exit 0 (no STALE line: every dated source is 5 days old or newer at 2026-12-13)

$ git log --all --grep=t_261213095444eef641 --oneline
faae8ba SL-GOAL study git50-wave281-landing-1213 [fill19e] (burst agent git50, row t_261213095444eef641)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse faae8ba:studies/git50-wave281-landing-1213.md ; git rev-parse HEAD:studies/git50-wave281-landing-1213.md
efdbf28587543e8ae65d1ab89bd34b665c8e1d54
efdbf28587543e8ae65d1ab89bd34b665c8e1d54
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor faae8ba HEAD ; echo exit=$? ; git merge-base --is-ancestor faae8ba origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git rev-parse c1d3673a:studies/git50-wave281-landing-1213.md 2>&1 | head -1 ; git rev-parse 1cb9067^
fatal: path 'studies/git50-wave281-landing-1213.md' exists on disk, but not in 'c1d3673a'
c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495
# the pass base resolves, carries no payload path, and is the parent of the first pass commit (E5, E6)

$ git for-each-ref | grep -c 261213095444 ; git for-each-ref | grep 261213095444eef641
0
# no burst branch for this row survives

$ git rev-list --count c1d3673a..7191fc5
25
# the pass is 25 consecutive commits on one parent chain

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 108.37s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213104821bdc0e2` @ `85043774f992d791be604dd5b67044fc5c8bef9a`
(worktree HEAD at this row's freeze; this READY line lands in the follow-up commit that carries this
file, so the line and the sha it names are never the same object — the structural pattern stated
rather than hidden, and the reason lesson 4 asks for three shas instead of one field). Subject
landed sha `faae8ba72ae335d0835fdea875149ef54a19e9e0` (git-measured, ancestor of HEAD and of
origin/main, blob-equal to HEAD). CHECK output: brief CHECK **43** >= 5 required; freshness exit 0
`dated=25` no STALE; full suite **5094 passed, 4 skipped, 312 xfailed** (exit 0, 108.37s). The
pre-existing `opencode.json` modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git50-wave286-landing-1213.md (new — this file only)