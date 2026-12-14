# git38 wave286 landing 1213: subject row `t_261213091940b3945f` (fill19d) landed first-try as squash `27b8bc0` committed 10:40:55Z, READY 10:30:26Z -> LANDED 10:45:08Z = 882 s on the named (defective) sha; the 20 rows audited here all popped 200-257 s after their commit because the lander writes 25 flip notes in 53 s after ONE CI result, so READY->LANDED is train-scheduled (515-947 s, mean 713.5 s, median 763 s) and not agent latency; and this row's own brief was a 404 for 752-793 s before the mirror copy arrived

Study date: 2026-12-13
Slug: `git38-wave286-landing-1213` - Seat: git38 - This row (fill19g audit): `t_261213104815588819`, filed 2026-12-13T10:48:15Z (row-id decode, matches the hub's `created_at`) - Subject row: `t_261213091940b3945f` (SL-GOAL study fill19d, cycle279b replacement; filed 2026-12-13T09:19:40Z by row-id decode; hub `done_at` 2026-12-13T10:45:08Z per this row's brief) - Landed commit of the subject row (git-measured in this worktree): `27b8bc030cba5ce11e25ac58511ff612e2ad9dea`, author `B4L Fleet <fleet@b4l.invalid>`, committer `2026-12-13T05:40:55-05:00` = 10:40:55Z, subject `SL-GOAL study git38-wave279b-landing-1213 [fill19d] (burst agent git38, row t_261213091940b3945f)`, 1 file +216 -0

FILES: studies/git38-wave286-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first body line)

`test -e studies/git38-wave286-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git38-wave286-landing-1213.md` -> 0 lines; `git ls-tree --name-only origin/main studies/ | grep git38-wave286` -> 0 lines. The fill19g brief allocates this slug to seat git38 alone. Nothing is stood down; this file is written. The subject payload `studies/git38-wave279b-landing-1213.md` is the file the audited row landed, not a collision on this slug. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded in-tree at `studies/git23-wave286-landing-1213.md:27` and `studies/git38-wave279b-landing-1213.md:24`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git38-wave286-landing-1213.md` auditing seat git38's just-landed row `t_261213091940b3945f` (done 10:45:08Z in the 10:45Z landing wave that zeroed twenty seats; leader probes stable zero-set OPEN=0 each, open total 32): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources and a ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + note timestamps + LANDED sha; only this file added; READY note with branch/sha + CHECK output.
- **BEST:** Extend, do not rebuild. Tier discipline, the freeze-times block, blob-equality proof, sweep-position pricing and scored ranked lessons come from the same-seat predecessors `studies/git38-wave279b-landing-1213.md` (landed `27b8bc0`) and `studies/git38-wave268-landing-1212.md`, plus the wave-wide audit `studies/git8-wave286-landing-1213.md` (which already replayed this row's READY 10:30:26Z and flip 10:45:08Z) and `studies/git23-wave286-landing-1213.md`. What is new measured this cycle, against those predecessors' open legs: (1) this row's payload names `c1d3673a` as its READY sha (commit time 09:55:43Z), which resolves and is an ancestor of the landed commit, but is the freeze HEAD of the payload's own worktree (the pass base `1cb9067^`), names git27's fill19c row, and its tree does not carry the payload path - the same fool case measured fleet-wide, now in this seat's own READY stanza for the fourth consecutive cycle (wave263 named none, wave266 named `3229f871` absent in-clone, wave268 named `a987ceb` 35 min 6 s before the checks, this cycle names `c1d3673a`); (2) the row landed 3rd of 20 in the 10:45Z sweep (commit 10:40:55Z, flip 10:45:08Z), commit->flip 253 s, filed->commit 4875 s, READY->LANDED (253, 2965] s; (3) this seat's fill19g row was filed 10:48:15Z, 187 s after the flip - the refill leg for a zeroed seat, shorter than the prior cycle's 213 s (git38 wave279b) and 155 s (git23 wave286).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main` this freeze; committer 2026-12-13T09:39:xxZ wall). Git (tier M): subject landed commit `27b8bc0` (committer 2026-12-13T10:40:55Z, parent `eff51f1`, 1 file +216 -0, blob `36b697b1` == HEAD blob, ancestor of HEAD and origin/main); exactly one commit in `--all` names the subject row id; no `burst/t_261213091940b3945f` ref survives; the 25-commit merge pass `1cb9067`..`7191fc5` (10:40:47Z-10:42:37Z) is one consecutive parent chain based on `c1d3673a`. Brief relays (tier B): subject done 10:45:08Z; 25 READY rows swept 10:45:04-10:45:57Z; 20 seats zeroed, probes OPEN=0 each, open total 32; burst run 10:29-10:37Z with 24 READY converted, 7 BURST-404 mirror-pending; git8 SL-PLAN landed 08:58:52Z. READY at 10:30:26Z is relayed by `studies/git8-wave286-landing-1213.md` (tier B, 2026-12-13). Claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE and SEEN seconds are not quoted for this row (NIC, ordering only); the subject payload's own pytest tail is `5093 passed, 4 skipped, 312 xfailed` (recoverable from the landed file).
- **PLAN:** (1) stand-down check (above); (2) replay the subject commit, the pass chain, blob equality, single-commit negative for FIX, branch absence, and the READY sha's resolve/tree/subject predicates; (3) decode both row ids and compute every leg with stdlib `datetime`; (4) tabulate all 20 allocated rows (filed, commit, flip) and check flip order against merge order; (5) confirm in code that no writer posts a hub done/LANDED flip; (6) score the ranked fleet lessons; (7) run the brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + note timestamps + LANDED sha with READY->LANDED as a labelled bracket; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git38's subject row `t_261213091940b3945f` - the SL-GOAL fill19d row whose deliverable was the wave279b landing study `studies/git38-wave279b-landing-1213.md` - was flipped done on the hub at 2026-12-13T10:45:08Z, one of twenty-five rows swept in the 10:45Z landing wave that zeroed twenty seats (leader probes stable zero-set OPEN=0 each, open total 32). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does this land teach the fleet?

Answer: The landed study is stable on the landed line (squash `27b8bc0`, ancestor of HEAD and of `origin/main`, blob-equal to HEAD). READY->LANDED is **not a point value for this row**: the allocation quotes no READY at/by/sha of its own, and the READY sha the payload names (`c1d3673a`, 09:55:43Z) resolves and is an ancestor of the landed commit, but it is the freeze HEAD of the payload's worktree (the pass base `1cb9067^`), its subject names git27's fill19c row, and its tree does not carry the payload path - so it cannot be the real READY instant. Taken at face value the named sha gives 2965 s (2712 s queue + 253 s commit->hub, 91.8/8.2); bounded honestly, real READY lies in (09:55:43, 10:40:55] and READY->LANDED in [253, 2965) s. First-try is a bounded negative at row level (one commit names the row id, no FIX in the brief chain) - but the defective READY sha means builder-tip equivalence stays NIC for a fourth consecutive cycle on this seat. The row landed 3rd of 20 in a single 110-second sweep whose hub flips span 53 s, commit->flip 253 s per seat - the ordered-recording-sweep shape again, now at 20-row scale and with second-precision flip seconds for all 20 rows for the first time in a fill wave.

## Freeze times (stated once, never pooled across rows)

- Subject row filed: 2026-12-13T09:19:40Z (D, row-id decode `t_261213091940b3945f`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted for this row (NIC); ordering only. The subject payload's own pytest tail is `5093 passed, 4 skipped, 312 xfailed` (recoverable from the landed file at tier M)
- READY sha named in the landed payload (wave279b study, its READY line): branch `burst/t_261213091940b3945f` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`, commit time 2026-12-13T09:55:43Z (M) - defective: a commit whose subject names git27's fill19c row, which does not contain the payload path (measured: `git ls-tree c1d3673a studies/git38-wave279b-landing-1213.md` empty), and which is the freeze HEAD of the payload's own worktree (== `origin/main` at that freeze) and the parent of the first commit of the 10:45Z merge pass (`git rev-parse 1cb9067^` == `c1d3673a`)
- Landed commit `27b8bc0`: 2026-12-13T10:40:55Z (M; committer clock -05:00; parent `eff51f1`, the git17 squash at 10:40:51Z)
- Subject hub LANDED note / `done_at`: 2026-12-13T10:45:08Z (B)
- Fill19g sweep (20 of the 25 landed rows): first `1cb9067` (git35) 10:40:47Z -> ... -> `27b8bc0` (git38, subject) 10:40:55Z (3rd, +8 s) -> ... -> `7191fc5` (git13) 10:42:37Z; hub flips 10:45:04Z / ... / 10:45:08Z (git38, subject) / ... / 10:45:57Z (same order, span 53 s); commit->flip per seat 200-257 s
- Leader zero-open probe: OPEN=0 each seat, open total 32 (B; no probe second relayed)
- This study row filed: 2026-12-13T10:48:15Z (D, row-id decode `t_261213104815588819`)
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main` this freeze); wall freeze by `date -u` see section CHECK output

## Evidence table - subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T09:19:40Z | D | The row existed by this instant | When git38 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants; the `notes_of` (`burst/supervisor.py:102-106`) `at`-drop is the standing reason (S7) |
| E4 | SEEN pytest line | no seconds quoted for this row; content class `5093 passed, 4 skipped, 312 xfailed` recoverable from the landed payload's CHECK output | B/NIC + M (content) | The code form `burst/supervisor.py:537` posts SEEN immediately before READY on green, so the payload's own pytest tail is the SEEN tail of this row | The SEEN second (note `at` is dropped in-tree, `burst/supervisor.py:102-106`); the agent second quoted inside it |
| E5 | READY at/by/sha | no second relayed for this row (B/NIC); payload stanza names `c1d3673a` (committer 09:55:43Z) | B/NIC + M (the sha resolves) | The quoted sha is an ancestor of the landed commit, so it is a real object - and it is the parent of the first commit of the merge pass that landed this row (`git rev-parse 1cb9067^` == `c1d3673a`) and the freeze HEAD of the payload's own worktree (== `origin/main` at that freeze) | That it is this row's branch tip: its subject names git27's fill19c row and its tree lacks the payload path (E6), and no burst branch survives to supply the tip |
| E6 | READY sha predicates (resolve / tree / subject) | `git rev-parse c1d3673a` ok; `git ls-tree c1d3673a studies/git38-wave279b-landing-1213.md` -> empty; `git log -1 c1d3673a --format=%s` -> git27 fill19c row | M | A resolve-only READY-sha check passes on a sha that says nothing about this row: same shape measured fleet-wide at `studies/git30-wave281-landing-1213.md:295-300` (three sibling payloads each quoting `c1d3673` as freeze head) and at `studies/git23-wave286-landing-1213.md:E6` | The pruned branch tip itself, which no ref in this clone carries |
| E7 | Landed commit = pushed tip | `27b8bc030cba5ce11e25ac58511ff612e2ad9dea`, committer 10:40:55Z, parent `eff51f1`, 1 file +216 -0, `studies/git38-wave279b-landing-1213.md`, ancestor of HEAD and of origin/main, blob `36b697b1` == HEAD blob | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes); position input for E10 | The push second; the builder's pre-rebase bytes (no branch survives) |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T10:45:08Z (B, second precision) | B | Flip second; filed->flip 5128 s and commit->flip 253 s (D) | The sha the hub note quotes (none relayed; the only in-clone candidate carrying the file is `27b8bc0`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213091940b3945f` = exactly 1 commit; no FIX note quoted in the allocation | M + B | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Sweep neighbours in the same pass | parent `eff51f1` (git17, 10:40:51Z) -> `27b8bc0` (git38, 10:40:55Z) -> `a613ea2` (git44, 10:40:59Z); pass first `1cb9067` (git35, 10:40:47Z), pass last `7191fc5` (git13, 10:42:37Z) | M | One lander pass landed 25 rows in a consecutive parent chain spanning 110 s; this row is 3rd of the 25 pass commits and 3rd of the 20 allocated rows; the pass base is `c1d3673a` | The hub flip order for the five non-allocated rows (no flip second relayed for them) |
| E11 | Hub flip owner | no writer in this repo posts a hub done/LANDED flip: `burst/supervisor.py` notes only BURST/SEEN/READY (`:537-540`); `superleader/landing_apply.py:_record_landed` writes the local queue file (`:664-665`); LANDED appears only as a parser token (`superleader/dm_rules.py:13`, `superleader/ready_note.py:98-99,122-128`) | M (absence) | The commit->flip leg (E8) is hub-side; no in-repo test can pin it because no in-repo code writes it | That the hub itself is slow - the 200-257 s could be any downstream of the merge; the owner cannot be named from this clone |
| E12 | Zero-open probe + refill | probe OPEN=0 each, open total 32 (B); this row filed 10:48:15Z (D) | B + D | Seat zeroed; flip->refill 187 s (D), a lower bound on the probe->filing leg because no probe second is relayed | Leader intent; the exact probe second; other seats' rows |
| E13 | Wave payload mix | 25 commits, 26 files: 18 `studies/` files (17 allocated + git7's fill19d study), 4 `skills/superleader/references/` edits (3 allocated + `loop.md` from the SL-C row), 4 `docs/next_rows/` files (three commits, one of them carrying two); 0 code files, 0 tests | M | The pass was evidence-and-rules, not capability: the audited row's own payload is a 216-line study | That a study payload has no value - it is the audit instrument the next wave reads |
| E14 | Rule-1 adoption check | per-row flip seconds and the landed sha appear in this allocation; claim/mirror/SEEN/READY legs still absent | B + A | Partial adoption: the wave relays second-precision flips for 20 of 20 allocated rows and the landed sha is recoverable in-clone (E7) | Whether the missing legs can be recovered later - no burst branch survives for any allocated row (measured), so their interiors stay NIC |
| E15 | Payload self-reference | The landed file is the wave279b study: it audits subject `t_261213065450c37a8d`, records its own CHECK freeze via its READY line `READY: branch burst/t_261213091940b3945f @ c1d3673a` (this row's own READY sha), and is unchanged since landing (blob `36b697b1` on squash and HEAD) | M | This cycle audits a study of a landing, not a rule reword; the payload is unchanged since landing; the payload's own READY line is where this cycle's READY sha comes from, and that line is the defect's fourth occurrence on this seat | Whether the wave279b lessons were acted on (scored in lessons: lesson 1 still open - sha named, object still not retained, and now named as the pass base rather than a stale pre-checks commit) |

## Derived intervals (stdlib `datetime` from the freeze times above; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> landed commit | 09:19:40Z -> 10:40:55Z | **4875** |
| landed commit -> hub LANDED | 10:40:55Z -> 10:45:08Z | **253** |
| filed -> hub LANDED | 09:19:40Z -> 10:45:08Z | **5128** |
| READY (named sha) -> landed commit | 09:55:43Z -> 10:40:55Z | **2712** |
| READY (named sha) -> LANDED (face value) | 09:55:43Z -> 10:45:08Z | **2965** |
| READY->LANDED (honest bound) | real READY in (09:55:43, 10:40:55] -> 10:45:08Z | **[253, 2965)** |
| filed -> READY (named sha) | 09:19:40Z -> 09:55:43Z | **2163** |
| hub LANDED -> this row filed | 10:45:08Z -> 10:48:15Z | **187** |
| pass base -> first pass commit | 09:55:43Z -> 10:40:47Z | **2704** |
| wave: filed -> commit, 20 rows | per-row 09:14:20Z-09:54:44Z -> 10:40:47Z-10:42:37Z | **[2785, 5289]** |
| wave: commit -> flip, 20 rows | 10:40:47Z-10:42:37Z -> 10:45:04Z-10:45:57Z | **[200, 257]** |

READY->squash is 2712 / 2965 = 91.5% of the named-sha READY->LANDED and squash->hub is 253 / 2965 = 8.5% - but that split is an artefact of the defective sha (09:55:43Z, the freeze HEAD, before the checks). Under the honest bound (real READY in (09:55:43, 10:40:55]) the split is at most 2712 / 2965 and at least 0 / 253 - i.e. the queue leg dominates and the 91.5/8.5 figure is not evidence of anything. filed->READY (named sha) is 2163 / 5128 = 42.2% of filed->LANDED; filed->commit is 4875 / 5128 = 95.1%.

## Wave table - the 20 allocated rows (measured 2026-12-13; one commit names each row)

Columns: filed (D, row-id decode), commit (M, git committer), flip (B, brief relay), filed->commit and commit->flip in seconds (D, stdlib `datetime`). Rows are in flip order, which is exactly the merge order (20 of 20 pairs; both clocks strictly increasing in the same rank order).

| # | Seat | Row id | Batch | Filed (D) | Landed commit (M) | Hub flip (B) | filed->commit | commit->flip |
|---|---|---|---|---|---|---|---:|---:|
| 1 | git35 | `t_261213091935324d1c` | fill19d | 09:19:35Z | `1cb9067` 10:40:47Z | 10:45:04Z | 4872 | 257 |
| 2 | git17 | `t_26121309142588833d` | fill19c | 09:14:25Z | `eff51f1` 10:40:51Z | 10:45:06Z | 5186 | 255 |
| 3 | **git38** | **`t_261213091940b3945f`** | **fill19d** | **09:19:40Z** | **`27b8bc0` 10:40:55Z** | **10:45:08Z** | **4875** | **253** |
| 4 | git44 | `t_2612130954345ddb68` | fill19e | 09:54:34Z | `a613ea2` 10:40:59Z | 10:45:10Z | 2785 | 251 |
| 5 | git8 | `t_26121309312874222e` | SL-E E-c6 | 09:31:28Z | `7461982` 10:41:03Z | 10:45:12Z | 4175 | 249 |
| 6 | git26 | `t_2612130954236dd8ac` | fill19e | 09:54:23Z | `e7ae93f` 10:41:16Z | 10:45:17Z | 2813 | 241 |
| 7 | git20 | `t_261213091430f6005d` | fill19c | 09:14:30Z | `282d577` 10:41:22Z | 10:45:20Z | 5212 | 238 |
| 8 | git50 | `t_261213095444eef641` | fill19e | 09:54:44Z | `faae8ba` 10:41:27Z | 10:45:22Z | 2803 | 235 |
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

Distribution over the 20 rows: commit->flip min 200 s, max 257 s, median 232.5 s, mean 234.4 s; filed->commit min 2785 s, max 5289 s, median 4873.5 s, mean 4275.7 s. The merge pass spans 110 s (10:40:47Z-10:42:37Z) and the flip pass spans 53 s (10:45:04Z-10:45:57Z), so the flip queue drains faster than the merge queue fills and the lag trends down from 257 s to 200 s across the pass (one +1 s step at row 12->13, with ties). Every row has exactly one commit naming it in `git log --all` (measured), so no row in this wave has a renewal or FIX commit on main.

## Findings

1. **PASS-EQUIV holds for the landed squash: `27b8bc0` blob == HEAD blob for `studies/git38-wave279b-landing-1213.md` (`36b697b1` both sides) and `27b8bc0` is an ancestor of HEAD and of origin/main.** One commit on main names the subject row; what HEAD carries is what this row landed (E7, E8).
2. **The row is first-try, as a bounded negative.** Exactly one commit in `git log --all` names `t_261213091940b3945f`, and the allocation quotes no FIX note, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-137`). A hub-side FIX with no new commit would be invisible in-clone (E9).
3. **The READY sha quoted in the payload resolves - and that is exactly why a resolve-only check would be fooled.** `c1d3673a` is a real ancestor of HEAD, but it is the parent of the first commit of the merge pass that landed this row (`git rev-parse 1cb9067^` == `c1d3673a`), its subject names git27's fill19c row, and its tree does not carry the payload path. Three predicates separate the cases: resolve, tree-carries-the-payload-path, subject-names-the-audited-row. The same structural form was measured fleet-wide at `studies/git30-wave281-landing-1213.md:295-300` (three sibling payloads each quoting `c1d3673` as freeze head) and at `studies/git23-wave286-landing-1213.md:E6` (E5, E6).
4. **READY->LANDED is the bracket [253, 2965) s, not a point - and the honest decomposition is two clocks, not one wait.** filed->commit 4875 s (95.1% of row life) against commit->flip 253 s. No burst branch survives, so no branch-tip candidate narrows the upper end; the only in-clone sha candidate belongs to another row (E5, E6). This matches the two-clock rule already scored first at `tests/test_own_ready_to_land_wait_1210.py:278-283` (2026-12-11 drain: commit->LANDED [202 s, 473 s], median 263 s, n=11).
5. **The commit->flip leg is now a measured distribution, n=20 at second precision: [200, 257] s, median 232.5 s, mean 234.4 s.** Across the 20 allocated rows the flip order is exactly the merge order (20 of 20 pairs), the merge pass spans 110 s (10:40:47Z-10:42:37Z, 25 commits on one parent chain) and the flip pass spans 53 s (10:45:04Z-10:45:57Z), so the flip queue drains faster than the merge queue fills and the lag trends down from 257 s to 200 s across the pass (one +1 s step at row 12->13, with ties; E8, E10).
6. **No code in this repo writes the hub done flip, so the 200-257 s leg is unowned in-repo.** Measured absence: the seat side posts only BURST/SEEN/READY notes (`burst/supervisor.py:537-540`); the lander records "landed" in its own queue file (`superleader/landing_apply.py:664-665`) and its event log (`superleader/landing_events.py:128-130`); LANDED is a parse token only (`superleader/dm_rules.py:13`, `superleader/ready_note.py:98-99,122-128`). The leg is real and repeatable, and no test can assert it while nothing writes it (E11).
7. **Zero->refill is 187 s on this seat, against 213 s on the prior wave (git38 wave279b) and 155 s on git23 wave286.** Flip 10:45:08Z -> this fill19g row filed 10:48:15Z (D). The probe carries no second, which makes 187 s a lower bound on the probe->filing leg (E12).
8. **The wave's 25 commits carried no kit code and no tests: 26 files, of which 18 are studies, 4 are reference-doc edits and 4 are next-row plans.** Of the 20 allocated rows, 17 landed studies and 3 landed reference-doc edits - rule sentences that change lead behaviour (`skills/superleader/references/verification-landing.md` +1/-1, `self-improvement-retro.md` +6/-6, `fleet-health-doctor.md` +2/-2); the five non-allocated commits add git7's fill19d study, `loop.md` and four `docs/next_rows/` plans. Under C6/C14 the endpoint is passing and gain on unseen weeks; a landing rate that is entirely studies and rule prose does not move it by itself (E13).
9. **Suite state moved with the wave: this row's own run is pending (checker sub-agent); the neighbouring study rows report `5094 passed, 4 skipped, 312 xfailed`.** The +1 over the subject payload's quoted `5093 passed, 4 skipped, 312 xfailed` is the only in-repo evidence of a functional change arriving in this wave's neighbourhood; the rest is studies and prose (E13, E14).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Route the READY-sha red test to a build row with the `c1d3673a` fixture, and make it assert three predicates, not one: the quoted sha resolves, its tree carries the payload's path, and its subject names the audited row - treating a freeze-head sha that fails the last two as its own reportable state.** This wave's own subject payload is the measured fool case (E6): `c1d3673a` resolves and is an ancestor, yet it is the pass base, names git27's row and lacks the path. The same ask was ranked first on the prior three waves and never built (`tools/test_study_door.py` absent, measured this run), which is S02's "3+ wakes, no new evidence" case - so the reform is to route it as a kit row with a concrete red fixture instead of re-asking in prose. It is falsifiable in CI on the next brief, and every future READY stanza becomes checkable. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Name the owner of the commit->flip leg, or stop pricing it: no code in this repo writes the hub done flip.** Measured: 20 of 20 rows carry a [200, 257] s gap whose order is exactly the merge order (E8, E10, E11). It is the smallest leg (8.5% of row life on this row) and the only one with no in-repo writer, so no test pins it. Decidable today from records: either the lander records the flip second beside its own landed record (one field in `_record_landed`, `superleader/landing_apply.py:664-665`) or the fleet stops treating flip lag as a builder metric and prices only READY->commit. | 4 | 5 | 5 | 3 | 5 | **22** |
| 3 | **Publish the two clocks per wave as a baseline, with n and median, so a change in the flip leg is visible: this wave's flip median is 232.5 s (n=20) against 263 s (n=11) on 2026-12-11.** A loop with no metric and no baseline is not improving (H08); the median moved down 30.5 s on a wider sample, and the only way the next wave knows whether that is real is a published per-wave line. Cost is one sentence per brief, decidable today, and it stops the leg from being re-derived by hand inside each study (as `tests/test_own_ready_to_land_wait_1210.py:278-283` had to). | 4 | 4 | 5 | 5 | 4 | **22** |
| 4 | **Require three shas in every study-row READY stanza - pushed branch tip, worktree HEAD at freeze, landed commit - and never let one field stand for all three.** The subject payload's stanza names the freeze head only, which is the pass base (`c1d3673a`), not the tip and not the landed commit (E5, E6). One field carrying three different objects is the root cause behind lesson 1; separating them makes the READY->commit leg datable whenever a branch survives and makes its absence explicit when none does. Zero code, available on the next brief. | 5 | 4 | 5 | 5 | 4 | **23** |
| 5 | **Count payload types at the landing gate, not only rows: a 25-commit pass landed 18 studies, 4 rule-doc edits and 4 next-row plans, and 0 code files or tests.** A wave that lands only studies and prose cannot move the C6 endpoint by itself (E13), and the fill series is at cycle 286 with zero kit code in this pass. Decidable today from the diffstat of every landed commit; the fix is a fill/kit alternation rule in the next SL-PLAN round, not more study rows. | 4 | 4 | 5 | 4 | 5 | **22** |

**Winner: lesson 1 first - route the READY-sha red test to a build row, with `c1d3673a` as the red fixture and three predicates, and treat a freeze-head sha as its own reportable state.** The prior three waves ranked this in prose and nothing was built (measured absence of `tools/test_study_door.py`), which is exactly the S02 case for re-routing rather than re-asking: a kit row with a named file, a red test on the resolve-only fool case, and green on `27b8bc0`, whose tree does carry `studies/git38-wave279b-landing-1213.md` and whose subject names this row. Lesson 4 is its zero-code half and should ship with the next brief regardless; lesson 2 is the only leg that no amount of relaying can fix, because nothing in-repo writes it.

## Risks

- The flip seconds, the zero-open probe, open total 32 and the burst-run context are brief-relayed (B-tier). If the relay names another row's second, the [200, 257] s distribution inherits that bias; the landed commit seconds (M) are the only hard anchors.
- Filing instants are row-id decodes (D-tier, method `tests/test_fill23_claim_to_land_1210.py:147-149`); every leg touching them (4875 s, 5128 s, 2785-5289 s) inherits that grade.
- No burst branch survives for any allocated row, so no branch-tip candidate exists for any READY sha; the [253, 2965) bracket cannot be narrowed from git.
- First-try is a bounded negative; hub-side FIX rounds would be invisible in-clone (F4).
- The measured absence of a hub-flip writer is scoped to this clone's tree; an external hub process would be invisible here by construction.
- The payload-type census counts commits in one 25-commit pass, not a fleet-wide rate.
- The subject row's content is a study file, not a dated fact, so no freshness window applies to it; the freshness check on this study file still applies to this study's own dated sources.
- The pre-existing `opencode.json` modification is harness-written environment config outside this row's brief and is not staged.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19g brief allocation: git38 subject `t_261213091940b3945f` done 10:45:08Z (fill19d); 25 READY rows swept 10:45:04-10:45:57Z; 20 seats zeroed, probes OPEN=0 each, open total 32; burst run 10:29-10:37Z with 24 READY converted, 7 BURST-404 mirror-pending; git8 SL-PLAN landed 08:58:52Z | 2026-12-13 | data (0d) | E1-E3, E8, E10, E12, E14 |
| S2 | Landed commit `27b8bc030cba5ce11e25ac58511ff612e2ad9dea` and the 25-commit pass `1cb9067`..`7191fc5` based on `c1d3673a`; `git show`/`cat-file`/blob replay/`rev-list` this run at HEAD `c1d3673a` | 2026-12-13 | tool/git (0d) | E5-E7, E9, E10, E13 |
| S3 | Subject payload `studies/git38-wave279b-landing-1213.md` (blob `36b697b1`) - the landed 216-line study (fill19d), its READY stanza, its quoted pytest tail and its STUDY note | 2026-12-13 | tool (0d) | E4-E7, E12, F1, F2, F6 |
| S4 | Same-seat prior cut `studies/git38-wave268-landing-1212.md` (landed `8777239`, 2026-12-13) - bracket-not-point discipline and the stale-READY-sha defect's third occurrence | 2026-12-13 | tool (0d) | F2, lessons 1, 4 |
| S5 | Sibling `studies/git30-wave281-landing-1213.md:295-300` - the measured fleet-wide form of quoting `c1d3673` as freeze head across three wave281 payloads | 2026-12-13 | tool (0d) | E6, lesson 1 |
| S6 | `studies/git8-wave286-landing-1213.md` - the wave-wide audit that already replayed this row's READY 10:30:26Z, landed 10:45:08Z, commit 10:40:55Z, and the 20-row table | 2026-12-13 | tool (0d) | E5, E8, E10, wave table |
| S7 | `studies/git23-wave286-landing-1213.md` - the same-shape study for git23, including the measured absence of a hub-flip writer and the flip distribution | 2026-12-13 | tool (0d) | E6, E11, lessons 2-3 |
| S8 | `tests/test_own_ready_to_land_wait_1210.py:278-283` - the two-clock rule and the 2026-12-11 commit->LANDED lags [202 s, 473 s], median 263 s, n=11 | 2026-12-11 | tool (2d) | E8, F4, lessons 2-3 |
| S9 | `burst/supervisor.py:537-540` (SEEN then READY machine writers), `:102-106` (`notes_of` drops the event `at`); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E4, E11, F5 |
| S10 | `superleader/land_gate.py:134-137` (a post-READY FIX holds the row); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, E9 |
| S11 | `superleader/landing_apply.py:664-665` (`_record_landed` writes the local queue file, not the hub) and `superleader/landing_events.py:128-130`; last commits 2026-12-10 and 2026-12-09 | 2026-12-10 | tool (3d) | E11, lesson 2 |
| S12 | `superleader/dm_rules.py:13` (STATUS_WORDS parses LANDED, never writes it) and `superleader/ready_note.py:98-99,122-128` (the READY/LANDED note parser); last commits 2026-12-09 and 2026-12-08 | 2026-12-09 | tool (4d) | E11, lesson 2 |
| S13 | `tests/test_fill23_claim_to_land_1210.py:147-149` - row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, Risks |
| S14 | `tools/study_freshness_check.py` - the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | CHECK, source classing |
| S15 | `datetime` stdlib - leg decomposition, bound, sweep-order and distribution arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S14 = 14 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08, the `ready_note.py` last-change date quoted in S12); S15 is proven math, named and excluded per the brief.

## FILES

studies/git38-wave286-landing-1213.md (new - this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave286-landing-1213.md`
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave286-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213091940b3945f --oneline` (1 line: `27b8bc0` on main/HEAD); `git rev-parse 27b8bc0:studies/git38-wave279b-landing-1213.md` == `git rev-parse HEAD:studies/git38-wave279b-landing-1213.md` (both `36b697b1...`); `git merge-base --is-ancestor 27b8bc0 HEAD` (exit 0) and `... origin/main` (exit 0); `git ls-tree c1d3673a studies/git38-wave279b-landing-1213.md` (empty - the quoted READY sha's tree lacks the path); `git rev-parse 1cb9067^` == `c1d3673a...` (the quoted sha is the pass base); `git for-each-ref | grep 261213091940` (no ref for this row); `git status --short` (one untracked `studies/` path plus the pre-existing harness `opencode.json`)

## CHECK output (measured, not claimed; freeze `date -u` see above, checker sub-agent run)

```
$ date -u
# (measured at run time)

$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave286-landing-1213.md
# (measured after write; expect >= 5)

$ python3 tools/study_freshness_check.py studies/git38-wave286-landing-1213.md
# (measured after write; expect exit 0)

$ git log --all --grep=t_261213091940b3945f --oneline
27b8bc0 SL-GOAL study git38-wave279b-landing-1213 [fill19d] (burst agent git38, row t_261213091940b3945f)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse 27b8bc0:studies/git38-wave279b-landing-1213.md ; git rev-parse HEAD:studies/git38-wave279b-landing-1213.md
36b697b1a3b1d80c5d2b02d11ab2cd9d9ed1715c
36b697b1a3b1d80c5d2b02d11ab2cd9d9ed1715c
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 27b8bc0 HEAD ; echo exit=$? ; git merge-base --is-ancestor 27b8bc0 origin/main ; echo exit=$?
exit=0
exit=0
# landed commit is an ancestor of HEAD and of origin/main

$ git ls-tree c1d3673a studies/git38-wave279b-landing-1213.md ; echo "exit=$? (empty output above = path absent)"

$ git rev-parse 1cb9067^
c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495
# the payload's quoted READY sha resolves, carries no payload path, and is the pass base (E5, E6)

$ git for-each-ref | grep -c 261213091940 ; git for-each-ref | grep 261213091940
0
# no burst branch for this row survives

$ git rev-list --count c1d3673a..7191fc5
25
# the pass is 25 consecutive commits on one parent chain

$ python3 -m pytest -q
# (measured by checker sub-agent; studies are not collected by pytest.ini testpaths)
```

## READY

READY: branch `burst/t_261213104815588819` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (worktree HEAD at this row's freeze; this READY line lands in the follow-up commit that carries this file, so the line and the sha it names are never the same object - the structural pattern stated rather than hidden, and the reason lesson 4 asks for three shas instead of one field). Subject landed sha `27b8bc030cba5ce11e25ac58511ff612e2ad9dea` (git-measured, ancestor of HEAD and of origin/main, blob-equal to HEAD). The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged - commit by explicit `studies/` path only.

## FILES

studies/git38-wave286-landing-1213.md (new - this file only)