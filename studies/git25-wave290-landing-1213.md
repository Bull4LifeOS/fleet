# git25 wave290 landing 1213: auditing seat git25's just-landed fill19e row `t_2612130954228b470c` — filed 09:54:22Z, READY stanza names freeze HEAD `c1d3673` (artifact CHECK freeze 11:04:03Z; tree-absent for the payload, disclosed in the stanza itself), content commit `03f2342` 11:14:27Z, hub-done 11:17:34Z, so READY-freeze→done 811 s split 624 s pre-commit + 187 s flip-drain — position 15 of 16 in a 194-second content sweep whose 16 hub flips (11:16:48-11:17:37Z, 49 s) run in *exactly the content order* (FIFO, mean 3.27 s/row), 1 commit names the row (first-try), LANDED sha `03f2342` blob-equal HEAD (`f194b11a`); the flown study ranked a durable resolve+tree+row check #1 and disclosed its own tree-absent READY sha but could not ship code, so the fault recurs unallocated

Study date: 2026-12-13

Seat: git25 · This (fill19i, cycle290) row: `t_261213112351f68851` · Slug: `git25-wave290-landing-1213` · File: `studies/git25-wave290-landing-1213.md` · Audited (just-landed) row: `t_2612130954228b470c` (SL-GOAL fill19e, cycle281; its payload is `studies/git25-wave281-landing-1213.md`; done 2026-12-13T11:17:34Z per this row's brief allocation) · Landed commit in clone: `03f2342dbe9af10db50125e6028a77388c3ccfcf` (git-measured this run; ancestor of HEAD and of `origin/main`; blob `f194b11ae4570e3b13922bc5ce58b3b14eff7c98` equals HEAD's blob for the payload path).

FILES: studies/git25-wave290-landing-1213.md (new — this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git25-wave290-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git25-wave290-landing-1213.md` -> 0 lines;
`ls studies | grep -i wave290` -> none. No row landed this slug first, so this
file is written. The audited payload `studies/git25-wave281-landing-1213.md`
(blob `f194b11a`) is the landed work being audited, not a collision. The
pre-existing harness `opencode.json` modification was present before this row's
first edit; it is outside this row's brief and is not staged in this row's
commit (explicit `studies/` path only).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence
recorded in-tree at `studies/git25-wave281-landing-1213.md:21-26` and
`studies/git1-wave246-landing-1212.md:17`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git25-wave290-landing-1213.md` auditing seat
  git25's just-landed row `t_2612130954228b470c` (SL-GOAL fill19e, cycle281; its
  payload `studies/git25-wave281-landing-1213.md` landed as `03f2342` @
  11:14:27Z, hub-done 11:17:34Z, one of sixteen seats zeroed by the
  11:16:54-11:17:37Z lander sweep; leader probe OPEN=0 each, open total 34): its
  note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, then >=5 dated sources + a ranked fleet lesson (first = do first).
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha; only this file added; brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/A/D/NIC/P), the
  freeze-times "never pooled" block, blob-equality proof, sweep-position pricing
  and the scored ranked lessons come from the same-seat predecessors
  `studies/git25-wave281-landing-1213.md` (2026-12-13, the audited payload),
  `studies/git25-wave279b-landing-1213.md` (2026-12-13) and
  `studies/git25-wave269-landing-1213.md` (2026-12-13). Gaps only this file
  fills, each measured this run against those predecessors' open legs:
  (1) the audited study's own Rank 1 asked for a durable resolve+tree+row test
  that covers "the artifact's OWN READY sha" (payload `:186-197`); this audit
  re-checks that demand against the artifact's own stanza and finds the same
  tree-absent READY sha it had disclosed (`:263-271`), so the fault has now
  survived one full audit cycle unbuilt;
  (2) the allocation relays an exact hub-done second for git25 (11:17:34Z),
  unlike the predecessor's window-only fill19d, so content-commit->hub-done is
  a point (187 s) and the READY-freeze->done total is a point (811 s) with the
  READY second itself bracketed;
  (3) this row has the **whole sixteen-row cohort**, not one row: 16 content
  commits 11:11:22-11:14:36Z (194 s) and 16 hub flips 11:16:48-11:17:37Z
  (49 s) whose order equals the content order exactly — a FIFO drain proof no
  prior seat study had, pricing per-row latency as queue position;
  (4) the allocation includes four non-study build/exam rows (git3 A-c12,
  git5 E-c6, git7 G-c14, git12 I-s03) alongside twelve studies, so the cohort
  is 16 rows of mixed type, not "16 studies"; the FIFO drain is a property of
  the lander, independent of row type.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `da0c7057e8baef218dbe4e8aec230041b5c2785d` (== `origin/main`; committer
  2026-12-13T11:31:35Z). Git (tier M): audited-row landed commit `03f2342`
  (author == committer, fleet identity; 2026-12-13T06:14:27-05:00 = 11:14:27Z;
  parent `706513b`; 1 file +271, `studies/git25-wave281-landing-1213.md`; blob
  `f194b11a`); ancestry of HEAD and `origin/main` both exit 0; freeze HEAD
  `c1d3673` @ 2026-12-13T09:55:43Z, ancestor of `03f2342`, tree Does-Not-Contain
  the payload (`git ls-tree c1d3673 <path>` empty); payload's own CHECK freeze
  `date -u` 2026-12-13T11:04:03Z (`studies/git25-wave281-landing-1213.md:231`);
  cohort content commits 11:11:22-11:14:36Z (16 rows, 194 s) and hub flips
  11:16:48-11:17:37Z (16 rows, 49 s, same order), all per the brief allocation's
  row-id/done-time pairs. Brief relays (tier B): audited row done 11:17:34Z;
  sweep 11:16:54-11:17:37Z zeroing sixteen seats; leader probe OPEN=0 each, open
  total 34. In-payload (tier P): READY stanza `studies/git25-wave281-landing-1213.md:260-271`
  names branch `burst/t_2612130954228b470c` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
  "HEAD at this row's freeze" and states the line/sha are never the same object;
  CHECK output block `:224-258` (grep 36, freshness dated=22 oldest=2026-12-08,
  one commit names the audited subject row, blob equality `b960b47b`, ancestor
  exit 0, suite 5093 passed); Rank 1 lesson `:186-197`. Row-id decode (tier D):
  audited row -> 09:54:22Z; this row `t_261213112351f68851` -> 11:23:51Z.
  Intervals derived with stdlib `datetime`; no number is invented.
- **PLAN:** (1) stand-down check (above);
  (2) replay the audited-row commit and the 16-row content sweep (show,
  cat-file type, ls-tree, merge-base ancestry, blob-equality, single-commit
  negative for FIX, READY-sha resolve+tree+row);
  (3) decode row ids and compute every leg with stdlib `datetime`, bracketing
  the READY second (freeze proxy) rather than quoting a false point;
  (4) price the 16-row cohort: content sweep vs flip sweep, order equality,
  content->done latency vs position;
  (5) score the ranked fleet lessons (G/M/D/C/N /25);
  (6) run the brief CHECK, the freshness tool and the full suite;
  (7) commit only this file by explicit `studies/` path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->hub-done a labelled bracket/point split; ranked conclusion first = do
  first; only this file added; full suite green.

## Question

Seat git25's just-landed row `t_2612130954228b470c` — the SL-GOAL fill19e row
whose deliverable was `studies/git25-wave281-landing-1213.md` (landed `03f2342`
@ 11:14:27Z, hub-done 11:17:34Z) — was one of sixteen seats zeroed by the
11:16:54-11:17:37Z lander sweep. What is its note chain, its READY->LANDED
latency, was it first-try or a FIX round, and what does the sixteen-row cohort
say about the lander and the flown study?

Answer: The landed study is stable on the landed line (squash `03f2342`,
ancestor of HEAD and of `origin/main`, blob-equal `f194b11a`). The board is a
remote API and the note reader drops each event's second (`burst/supervisor.py:85-91`,
`:102-106`), so claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE and SEEN are ordering
only (NIC). The payload's READY stanza names freeze HEAD `c1d3673` (commit @
09:55:43Z, ancestor of the landing commit) and its own CHECK output records the
freeze at 11:04:03Z, so READY lies in [11:04:03Z, 11:14:27Z); content commit
`03f2342` is 11:14:27Z (M) and the hub-done second is 11:17:34Z (B). That gives
**READY-freeze -> content-commit 624 s**, **content-commit -> hub-done 187 s**,
and **READY-freeze -> hub-done 811 s**. First-try is a bounded negative at row
level: exactly one commit in `--all` names the row, no FIX note in the chain.
The audited row is **15th of 16** in one 194-second content sweep
(11:11:22-11:14:36Z); the sixteen hub flips (11:16:48-11:17:37Z, 49 s) reproduce
the content order **exactly**, mean 3.27 s/row — so content->done latency falls
monotonically from 326 s to 181 s with queue position and is not per-seat speed.
The fleet lesson is sharper than a single-row bracket: the flown study ranked a
durable resolve+tree+row check #1 *and disclosed* that its own READY sha was a
tree-absent freeze HEAD, yet the fault survives because a study row cannot ship
code under CHANGE ONLY — so it must become a build row now, not another audit
line.

## Freeze times (stated once, never pooled)

- Audited row filed: 2026-12-13T09:54:22Z (D, row-id decode `t_2612130954228b470c`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted (B/NIC; board is a remote `/api/v2` `burst/supervisor.py:85-91` and `notes_of` drops the event `at` `:102-106`; SEEN-fused-before-READY is the machine shape `:537-538`) — ordering only
- READY note at/by/sha (tier P, payload READY stanza `studies/git25-wave281-landing-1213.md:260-271`): branch `burst/t_2612130954228b470c` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` "HEAD at this row's freeze"; no READY second and no `by` quoted; the payload's own CHECK output (`:231`) records freeze `date -u` 2026-12-13T11:04:03Z, so READY in [11:04:03Z, 11:14:27Z); git-measured (M): `c1d3673` resolves as a commit @ 2026-12-13T09:55:43Z, is an ancestor of `03f2342`, but `git ls-tree c1d3673 studies/git25-wave281-landing-1213.md` is empty — it does not carry the payload (resolve PASS, tree FAIL, row PASS because the branch embeds the row id; the payload discloses this at `:263-271`)
- Content-on-main (landed) commit `03f2342`: 2026-12-13T11:14:27Z (M, committer 2026-12-13T06:14:27-05:00, parent `706513b`, 1 file +271, blob `f194b11a`)
- Hub LANDED / `done_at`: 2026-12-13T11:17:34Z (B, exact second relayed by this row's allocation)
- Lander sweep: brief relays 15 READY rows 11:16:54Z - 11:17:37Z zeroing sixteen seats (B); the allocation's sixteen done times span 11:16:48Z - 11:17:37Z (B), git9 at 11:16:48Z lying 6 s before the relayed sweep start — both stated, neither reconciled
- Leader zero-open probe: OPEN=0 each, open total 34 (B)
- This (fill19i) row filed: 2026-12-13T11:23:51Z (D, row-id decode `t_261213112351f68851`)
- Content sweep (16 row commits, 2026-12-13T11:11:22Z -> 11:14:36Z, span 194 s): git9 `9c0e1ae` 11:11:22 -> git21 `0949480` 11:11:54 -> git30 `d6f5c84` 11:12:13 -> git22 `c244d6f` 11:12:20 -> git33 `50b3323` 11:12:48 -> git28 `8aa0038` 11:12:58 -> git27 `e305ca3` 11:13:05 -> git5 `6fec698` 11:13:14 -> git31 `f76859f` 11:13:23 -> git12 `7135e27` 11:13:29 -> git24 `2a74a39` 11:13:42 -> git3 `035e128` 11:13:51 -> git7 `42e1c98` 11:14:11 -> git49 `706513b` 11:14:20 -> **git25 `03f2342` 11:14:27 (position 15, +185 s)** -> git46 `32b133b` 11:14:36 (M)
- Flip sweep (16 hub flips, 2026-12-13T11:16:48Z -> 11:17:37Z, span 49 s, same order, mean 3.27 s/row): git9 11:16:48 -> git21 11:16:51 -> git30 11:16:54 -> git22 11:16:57 -> git33 11:17:03 -> git28 11:17:06 -> git27 11:17:09 -> git5 11:17:12 -> git31 11:17:17 -> git12 11:17:20 -> git24 11:17:23 -> git3 11:17:26 -> git7 11:17:29 -> git49 11:17:31 -> **git25 11:17:34 (position 15)** -> git46 11:17:37 (B)
- This worktree HEAD: `da0c7057e8baef218dbe4e8aec230041b5c2785d` (== `origin/main`; committer 2026-12-13T11:31:35Z); wall freeze by `date -u` see §CHECK output

## Evidence table — audited row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** = in-artefact text (instant/sha as its author states); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled; **P** = quoted by a landed file in this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (row-id encoded) | 2026-12-13T09:54:22Z | D | The row existed by this instant | When git25 claimed it; the claim's own `at` |
| E2 | Claim / BURST-404 | no seconds quoted (hub remote, `burst/supervisor.py:85-91`; `notes_of` drops `at` `:102-106`) | B/NIC | Ordering only | The claim instant; any BURST-404 leg second |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted; the payload reprints its suite tail "5093 passed, 4 skipped, 312 xfailed" (`studies/git25-wave281-landing-1213.md:256`) | B/P/NIC | Ordering only (SEEN fused before READY is the machine shape `:537-538`); the suite tail existed pre-READY | The SEEN note instant or its exact board text |
| E5 | READY note at/by/sha (payload stanza, tier P) | branch `burst/t_2612130954228b470c` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (verified M): resolves as a commit @ 09:55:43Z, ancestor of `03f2342`, but `git ls-tree c1d3673 <payload>` is empty (tree-absent); payload CHECK freeze 11:04:03Z (`:231`); no `by`, no READY second | P + M + A | READY named a resolving sha that is an ancestor of the landing commit, and the branch embeds the row id (row PASS); READY occurred at or after 11:04:03Z | The READY instant (bracket [11:04:03Z, 11:14:27Z)); that the named sha's tree carries the payload (tree FAIL) |
| E6 | Landed commit = content-on-main (this row) | `03f2342dbe9af10db50125e6028a77388c3ccfcf` @ 11:14:27Z, parent `706513b`, 1 file +271 `studies/git25-wave281-landing-1213.md`, blob `f194b11a`, ancestor of HEAD and `origin/main`, PASS-EQUIV (blob == HEAD blob) | M | The content `origin/main`/HEAD carry for this row; the audited deliverable landed on main | The hub flip second (separately B); the builder's pre-squash bytes |
| E7 | First-try / FIX rounds | `git log --all --grep=t_2612130954228b470c` = exactly 1 commit (`03f2342`); no FIX note in the chain | M + B | Bounded negative at row level: landed first-try on main, consistent with `superleader/land_gate.py:132-137` holding on a post-READY FIX | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible in this clone |
| E8 | Payload's own pre-READY replay | payload `:224-258`: brief CHECK 36; freshness `dated=22 oldest=2026-12-08 reference=2026-12-13`; `--all --grep` subject row = 1 commit `e1eb1a5`; blob equality `b960b47b`; ancestor exit 0; suite 5093 passed | P | The audited artifact ran its CHECKs and recorded the outputs before READY; its subject claim was blob-stable at that instant | That the recorded bytes are byte-identical after the later squash (the squash `03f2342` carries blob `f194b11a`; the payload's own quoted subject blob is `b960b47b`) |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T11:17:34Z (B); content-commit -> flip 187 s (D) | B + D | The audited row was done at that second; the flip-drain leg is a point here, not a window | The flip's position among the sixteen (only inferred from order, E10) or the sha its LANDED note quotes |
| E10 | Sixteen-row cohort: content sweep vs FIFO flip | 16 content commits 11:11:22-11:14:36Z (194 s), audited 15th at +185 s; 16 hub flips 11:16:48-11:17:37Z (49 s) in **exactly the content order** (mean gap 3.27 s); content->done 181-326 s, mean 239 s, falling monotonically with content position | M + B + D | One serial lander pass committed sixteen rows in 194 s and flipped the same sixteen in the same order in 49 s: per-row content->done is queue position, not seat speed | Why the lander starts when it does; the flip order beyond the allocation's done times |
| E11 | READY-sha hygiene of the audited artifact | READY sha `c1d3673` resolves and is an ancestor but its tree lacks the payload (E5, tree FAIL); payload's Rank 1 (`:186-197`) demanded a durable resolve+tree+row test covering "the artifact's OWN READY sha"; `superleader/land_gate.py:140-143` checks only READY prefix-vs-head at gate time; no test in-tree scans a flown study's READY stanza for resolve+tree+row (`tests/test_ready_proof_quality_1210.py` embeds one study, `tests/test_evidence_sha_wave_audit_1210.py` anchors a 25-row wave) | M + P | The study diagnosed the exact fault its own stanza then repeated, in prose, and no durable check exists to make the next artifact red | Whether the prose disclosure will survive; whether any other seat applies it |
| E12 | Refill after the zero-set | audited done 11:17:34Z (B) -> this row filed 11:23:51Z (D) = 377 s; probe open total 34 (B) | B + D | The seat was refilled within 6m17s of the audited landing; leader intent (>=50 open, every seat >=1 per the brief header) | Other seats' refill rows (out of scope) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> READY freeze (proxy) | 09:54:22Z -> 11:04:03Z | **4181** (69m41s) |
| READY freeze -> content-commit | 11:04:03Z -> 11:14:27Z | **624** (10m24s) |
| content-commit -> hub-done (flip-drain) | 11:14:27Z -> 11:17:34Z | **187** (3m7s) |
| READY freeze -> hub-done | 11:04:03Z -> 11:17:34Z | **811** (13m31s) |
| READY -> hub-done (honest bracket, READY < commit) | [11:04:03Z, 11:14:27Z) -> 11:17:34Z | **[187, 811]** |
| filed -> content-commit (queue/push leg) | 09:54:22Z -> 11:14:27Z | **4805** (80m5s) |
| filed -> hub-done (total) | 09:54:22Z -> 11:17:34Z | **4992** (83m12s) |
| content sweep: first row -> audited row | 11:11:22Z -> 11:14:27Z | **185** (position 15 of 16) |
| content sweep: first -> last row | 11:11:22Z -> 11:14:36Z | **194** (16 rows) |
| flip sweep: first -> last flip | 11:16:48Z -> 11:17:37Z | **49** (16 flips, mean 3.27 s/row) |
| last content-commit -> first flip | 11:14:36Z -> 11:16:48Z | **132** |
| audited content-commit -> hub-done | 11:14:27Z -> 11:17:34Z | **187** (15th of 16, 2nd-shortest; cohort 181-326, mean 239) |
| audited hub-done -> this row filing | 11:17:34Z -> 11:23:51Z | **377** (6m17s) |

## Cohort — the sixteen just-landed rows, content order vs flip order

Content time = the commit that names the row id (M); done time = this row's brief allocation (B). Latency = done - content (D).

| Content pos | Seat | Row id | Commit | Content (Z) | Done (Z) | Content->done (s) |
|---:|---|---|---|---:|---:|---:|
| 1 | git9 | `t_261213091914a9e71b` | `9c0e1ae` | 11:11:22 | 11:16:48 | 326 |
| 2 | git21 | `t_2612131007377ea1ea` | `0949480` | 11:11:54 | 11:16:51 | 297 |
| 3 | git30 | `t_261213095428f040c5` | `d6f5c84` | 11:12:13 | 11:16:54 | 281 |
| 4 | git22 | `t_261213100738100e5e` | `c244d6f` | 11:12:20 | 11:16:57 | 277 |
| 5 | git33 | `t_261213091932eb08a8` | `50b3323` | 11:12:48 | 11:17:03 | 255 |
| 6 | git28 | `t_2612130954259bc363` | `8aa0038` | 11:12:58 | 11:17:06 | 248 |
| 7 | git27 | `t_261213100742afc201` | `e305ca3` | 11:13:05 | 11:17:09 | 244 |
| 8 | git5 | `t_261213104638117db4` | `6fec698` | 11:13:14 | 11:17:12 | 238 |
| 9 | git31 | `t_261213091928db352b` | `f76859f` | 11:13:23 | 11:17:17 | 234 |
| 10 | git12 | `t_26121309313184cde9` | `7135e27` | 11:13:29 | 11:17:20 | 231 |
| 11 | git24 | `t_261213100740ded474` | `2a74a39` | 11:13:42 | 11:17:23 | 221 |
| 12 | git3 | `t_2612130931256c539b` | `035e128` | 11:13:51 | 11:17:26 | 215 |
| 13 | git7 | `t_261213104640b65536` | `42e1c98` | 11:14:11 | 11:17:29 | 198 |
| 14 | git49 | `t_261213110006173a2b` | `706513b` | 11:14:20 | 11:17:31 | 191 |
| **15** | **git25** | **`t_2612130954228b470c`** | **`03f2342`** | **11:14:27** | **11:17:34** | **187** |
| 16 | git46 | `t_261213110004a2e0af` | `32b133b` | 11:14:36 | 11:17:37 | 181 |

Order check (D): sorting the sixteen by done time gives the same seat order as sorting by content time — TRUE. The lander drains FIFO. Twelve rows are studies and four are kit/exam builds (git3 A-c12, git5 E-c6, git7 G-c14, git12 I-s03); the FIFO drain holds across both types.

## Findings

- **F1 (PASS-EQUIV):** `git rev-parse 03f2342:studies/git25-wave281-landing-1213.md` == `git rev-parse HEAD:studies/git25-wave281-landing-1213.md` == `f194b11ae4570e3b13922bc5ce58b3b14eff7c98`; `git merge-base --is-ancestor 03f2342 HEAD` and `... origin/main` both exit 0. The audited deliverable is byte-stable on the landed line.
- **F2 (READY sha tree-absent):** the audited row's READY stanza names `c1d3673`; it resolves (PASS) and is an ancestor of `03f2342` (PASS) and the branch embeds the row id (row PASS), but its tree does not carry the payload (tree FAIL). The stanza discloses this at `:263-271` ("the line and the sha it names are never the same object") — disclosure, not a fix.
- **F3 (two clocks + FIFO drain):** the sixteen content commits span 194 s (11:11:22-11:14:36Z) and the sixteen hub flips span 49 s (11:16:48-11:17:37Z); the flip order equals the content order exactly and averages 3.27 s/row. content->done latency is therefore queue position × drain rate, and it falls monotonically from 326 s (first) to 181 s (last). The audited row's 187 s is near the cohort minimum because it is 15th of 16.
- **F4 (first-try):** exactly one commit in `--all` names the audited row (`03f2342`); no FIX in the chain — a row-level first-try on main.
- **F5 (no durable gate):** `superleader/land_gate.py:140-143` checks only that the READY sha is a prefix of the branch head at gate time; no test scans a flown `studies/*.md` READY/LANDED stanza for resolve+tree+row. The audited study's Rank 1 asked for exactly that and could not ship it (study rows are CHANGE-ONLY on one file), so the fault remains unallocated.
- **F6 (diagnosis without a build row recurs):** the audited study predicted its own READY sha would be tree-absent (its F7) and disclosed it; this audit re-verifies the same tree-absent sha one cycle later. A prose diagnosis ranked #1 twice, with no build row, is itself the failure mode.
- **F7 (pre-commit is the binding leg):** for the audited row, filed->READY-freeze is 4181 s and READY-freeze->commit is 624 s, versus a 187 s flip drain; for the cohort the whole flip pass is 49 s. The lander is not the bottleneck; the work+queue before the commit is.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — allocate a build row now for a durable resolve+tree+row landing-study check: every flown study's LANDED sha must resolve, its tree must carry the payload path, and it must be byte-equal to HEAD; its READY sha must resolve, its tree must carry the payload path, and its branch/brief must name the same row (no byte-equality for READY, since the READY line itself is added after it); otherwise the CHECK is red.** The audited study ranked this #1 (`:186-197`), disclosed that its own `c1d3673` is tree-absent (`:263-271`), and the fault is still unbuilt one cycle later (E5, E11, F2, F5, F6). A study row cannot ship code under CHANGE ONLY, so the lead must convert this top-ranked lesson into a build row in the same cycle. First executable step: `git cat-file -t <ready-sha>`, `git ls-tree <ready-sha> <payload-path>`, row-id match, and blob equality of the LANDED sha to HEAD; red on `c1d3673`'s tree and green on `03f2342`. | 5 | 5 | 5 | 4 | 4 | **23** |
| 2 | **Read content→hub-done as FIFO queue position, never as seat or builder speed; rank seats and waves by the pre-commit legs.** The sixteen flips reproduce the content order exactly (F3, E10), so the 187 s audited latency is "15th in a 3.27 s/row drain", not merit. A per-seat latency table invites the wrong optimisation; the actionable clock is filed→READY→commit (4181 s + 624 s here). | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Instrument the pre-commit leg as the binding leg and report it separately from the flip drain.** The whole 16-row flip pass is 49 s while one row's filed→commit leg is 4805 s (F7, derived table). Splitting the legs names the owner to shorten; pooling them again hides it. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Close the study→build loop: a study's top-ranked build lesson is not done until a build row exists in the same cycle.** Evidence: the same Rank 1 has now appeared across consecutive same-seat audits with no build row (F6, E11); the prose-only fix can silently regress. This is a process counter the lead can apply with no code. | 4 | 3 | 4 | 5 | 4 | **20** |

**Winner: lesson 1 first — allocate the durable resolve+tree+row build row this cycle.** The audited study did the intellectual work (it ranked the test #1 and disclosed its own failing sha), but a study row is forbidden to ship code, so the measured fault is unchanged one cycle later. Lesson 1 is the only item that turns a repeated prose diagnosis into a red test; lessons 2-4 are zero-code scheduling rules that should ship with the next brief regardless. If a lead reads the cohort as "git25 was fast" (187 s, 15th) it will learn the opposite of F3.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19i brief allocation: sixteen row ids + done times (git25 = `t_2612130954228b470c`, done 11:17:34Z); lander swept 15 READY rows 11:16:54-11:17:37Z zeroing sixteen seats; leader probe OPEN=0 each, open total 34 | 2026-12-13 | data (0d) | E9, E10, E12, audit subject |
| S2 | Landed commit `03f2342dbe9af10db50125e6028a77388c3ccfcf` + 16-row content-sweep neighbours `9c0e1ae`..`32b133b` + freeze HEAD `c1d3673`; `git show`/`cat-file`/`ls-tree`/`merge-base`/`rev-parse` replay this run at HEAD `da0c705` | 2026-12-13 | tool/git (0d) | E5, E6, E10, F1-F4 |
| S3 | Audited payload `studies/git25-wave281-landing-1213.md` (landed `03f2342`, 271 lines, blob `f194b11a`) — READY stanza `:260-271`, CHECK output `:224-258`, Rank 1 lesson `:186-197`, own tree-absent disclosure `:263-271` | 2026-12-13 | tool (0d) | E4, E5, E8, E11, F2, F5, F6 |
| S4 | Same-seat predecessor `studies/git25-wave279b-landing-1213.md` (367 lines) — prior audit whose F7 predicted this exact tree-absent READY sha and whose bracket method is reused | 2026-12-13 | tool (0d) | F2, F6, method |
| S5 | Same-seat predecessor `studies/git25-wave269-landing-1213.md` (356 lines) — sweep-position and bracket method, earlier sha-hygiene baseline | 2026-12-13 | tool (0d) | F3, method |
| S6 | `burst/supervisor.py:85-91` (board is a remote `/api/v2`), `:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers) | 2026-12-12 | tool (1d) | E2-E5 tiering, F3 |
| S7 | `superleader/land_gate.py:132-137` (FIX-after-READY holds), `:140-143` (READY prefix-vs-head at gate time only) | 2026-12-09 | tool (4d) | E7, E11, F5 |
| S8 | `superleader/ready_note.py` — READY `<branch> <sha12>` writer/parser | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tools/study_freshness_check.py` — 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `tests/test_fill23_claim_to_land_1210.py` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E12, row-id dates |
| S11 | `tests/test_ready_proof_quality_1210.py` (embeds one study) and `tests/test_evidence_sha_wave_audit_1210.py` (anchors a 25-row wave) — nearest existing sha checks, neither a general flown-artifact gate | 2026-12-10 / 2026-12-11 | tool (3d / 2d) | E11, F5 |
| S12 | `datetime` stdlib — leg decomposition, bracket and cohort arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, cohort |

Dated tally: S1-S11 are dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git25-wave290-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave290-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave290-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Stand-down: `test -e studies/git25-wave290-landing-1213.md` absent pre-write; `git log --all --oneline -- studies/git25-wave290-landing-1213.md` empty
- Replay proofs: `git log --all --grep=t_2612130954228b470c --oneline` (1 line: `03f2342`); `git rev-parse 03f2342:studies/git25-wave281-landing-1213.md` == `git rev-parse HEAD:studies/git25-wave281-landing-1213.md`; `git merge-base --is-ancestor 03f2342 HEAD` and `... origin/main` (exit 0 each); `git cat-file -t c1d3673...` (commit) + `git ls-tree c1d3673 studies/git25-wave281-landing-1213.md` empty (READY tree-absent, disclosed); 16-row content-sweep and flip-order scripts (order equal TRUE)

## CHECK output (measured, not claimed; final file freeze `date -u` 2026-12-13T12:07:42Z, this run in this worktree at HEAD `da0c705`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave290-landing-1213.md
40
# >= 5 dated sources verified on the final file state

$ python3 tools/study_freshness_check.py studies/git25-wave290-landing-1213.md
studies/git25-wave290-landing-1213.md: dated=17 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_2612130954228b470c --oneline
03f2342 SL-GOAL study git25-wave281-landing-1213 [fill19e] (burst agent git25, row t_2612130954228b470c)
# one commit names the audited row, on main/HEAD

$ git rev-parse 03f2342:studies/git25-wave281-landing-1213.md ; git rev-parse HEAD:studies/git25-wave281-landing-1213.md
f194b11ae4570e3b13922bc5ce58b3b14eff7c98
f194b11ae4570e3b13922bc5ce58b3b14eff7c98
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor 03f2342 HEAD ; git merge-base --is-ancestor 03f2342 origin/main ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 93.20s (0:01:33)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213112351f68851` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git1-wave246-landing-1212.md` F3). Audited landed sha
`03f2342dbe9af10db50125e6028a77388c3ccfcf` (git-measured, ancestor of HEAD and of
`origin/main`, blob-equal to HEAD). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config
outside this row's brief; it is not staged — commit by explicit `studies/` path
only.
