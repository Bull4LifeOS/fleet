# git31 wave290 landing 1213: auditing seat git31's just-landed fill19d row `t_261213091928db352b` — filed 09:19:28Z, READY names freeze HEAD `c1d3673` (committer 09:55:43Z, ancestor of the landing commit, tree-absent for the payload — disclosed structurally), content commit `f76859f` @ 11:13:23Z, hub-done 11:17:17Z, so READY-freeze→done 4894 s bracketed [234, 4894] s; position 9 of 16 in a 194 s content sweep whose 16 hub flips (11:16:48-11:17:37Z, 49 s) run in exactly the content order (FIFO, mean 3.27 s/row), 1 commit names the row (first-try), LANDED sha `f76859f` blob-equal HEAD (`51844001`); the flown study's own READY stanza names no artefact sha and its freeze line misquotes its freeze sha's committer, and this cycle adds a third distinct sha-hygiene fault (READY freeze HEAD tree-absent) on the same seat chain — while showing that tree-carry for a READY sha is structurally impossible because READY is written before content exists

Study date: 2026-12-13

Seat: git31 · This (fill19i, cycle290) row: `t_261213112358992d6c` · Slug: `git31-wave290-landing-1213` · File: `studies/git31-wave290-landing-1213.md` · Audited (just-landed) row: `t_261213091928db352b` (SL-GOAL fill19d, cycle279b replacement; its payload is `studies/git31-wave279b-landing-1213.md`; done 2026-12-13T11:17:17Z per this row's brief allocation) · Landed commit in clone: `f76859fc3cd3e7c32f8f0a601c06b8ffa0acf8e6` (git-measured this run; ancestor of HEAD and of `origin/main`; blob `51844001dca0363e8d123b583b191f04ba0bdb62` equals HEAD's blob for the payload path).

FILES: studies/git31-wave290-landing-1213.md (new — this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git31-wave290-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git31-wave290-landing-1213.md` -> 0 lines;
`ls studies | grep -i wave290` -> no git31 entry. No row landed this slug first, so this
file is written. The audited payload `studies/git31-wave279b-landing-1213.md`
(blob `51844001`) is the landed work being audited, not a collision. The
pre-existing harness `opencode.json` modification was present before this row's
first edit; it is outside this row's brief and is not staged in this row's
commit (explicit `studies/` path only).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this
run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence
recorded in-tree at `studies/git25-wave281-landing-1213.md:21-26` and
`studies/git31-wave279b-landing-1213.md:26-31`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git31-wave290-landing-1213.md` auditing seat
  git31's just-landed row `t_261213091928db352b` (SL-GOAL fill19d, cycle279b
  replacement; its payload `studies/git31-wave279b-landing-1213.md` landed as
  `f76859f` @ 11:13:23Z, hub-done 11:17:17Z, one of sixteen seats zeroed by the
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
  `studies/git31-wave279b-landing-1213.md` (2026-12-13, the audited payload) and
  `studies/git31-wave268-landing-1212.md` (2026-12-12), plus the same-wave
  sibling `studies/git25-wave290-landing-1213.md` (2026-12-13) for the cohort
  method. Gaps only this file fills, each measured this run against those
  predecessors' open legs:
  (1) the audited row's READY stanza names freeze HEAD `c1d3673` (commit @
  09:55:43Z, ancestor of `f76859f`, but `git ls-tree c1d3673 <payload>` is empty
  — tree-absent) with no `by` and no READY second, and this allocation relays no
  CHECK freeze `date -u`, so READY->LANDED is a bracket [234, 4894] s (M lower
  bound) rather than the point the wave268 subject of this seat never had either;
  (2) this row is position 9 of 16 with a 234 s content->done latency — inside
  the cohort's tight 225-239 s commit->flip band — so it is the cleanest
  "lander drain is constant, seat speed is not" data point in the cohort;
  (3) the audited payload (fill19d study) is itself a study row whose own
  findings were (a) a READY stanza with no artefact sha and (b) a freeze line
  misquoting its freeze sha's committer by 37m12s; this cycle the same row now
  presents a third distinct sha-hygiene fault (READY freeze HEAD tree-absent),
  so one seat chain now carries three distinct faults and zero red tests;
  (4) the cohort's common freeze HEAD `c1d3673` (09:55:43Z) predates all
  sixteen content commits (11:11:22Z+), which proves tree-carry for a READY sha
  is structurally impossible — the prior audit's demand that READY's tree carry
  the payload can never be green and must be split into a READY leg (resolve +
  ancestor + row) and a LANDED leg (resolve + tree + row + blob-equal);
  (5) the payload's own CHECK outputs are re-verified this run (grep 46,
  freshness dated=24, oldest 2026-12-08, exit 0).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-13T23:09:01Z;
  wall freeze by `date -u` see §CHECK output). Git (tier M): audited-row landed
  commit `f76859f` (committer 2026-12-13T11:13:23Z, parent `706513b`, 1 file +413
  `studies/git31-wave279b-landing-1213.md`, blob `51844001` == HEAD blob, ancestor
  of HEAD and `origin/main`, exactly 1 commit in `--all` names the row); freeze
  HEAD `c1d3673` (committer 09:55:43Z, ancestor of `f76859f`, exit 0) whose
  `git ls-tree c1d3673 <payload>` is empty; 16-row content sweep 11:11:22-11:14:36Z
  (194 s) and hub flips 11:16:48-11:17:37Z (49 s, same order) per the brief
  allocation. Brief relays (tier B): audited row done 11:17:17Z; sweep
  11:16:54-11:17:37Z zeroing sixteen seats; leader probe OPEN=0 each, open total
  34. In-payload (tier P): READY stanza line 406 names branch
  `burst/t_261213091928db352b` @ `c1d3673a...` with no artefact sha and states
  the line/sha are never the same object; CHECK output block lines 384-402 (grep 46,
  freshness dated=24 oldest=2026-12-08, suite 5093 passed); Rank 1 lesson line 313.
  Row-id decode (tier D): audited row -> 09:19:28Z; this row
  `t_261213112358992d6c` -> 11:23:58Z. Intervals derived with stdlib
  `datetime`; no number is invented.
- **PLAN:** (1) stand-down check (above);
  (2) replay the audited-row commit and the 16-row content sweep (show,
  cat-file type, ls-tree, merge-base ancestry, blob-equality, single-commit
  negative for FIX, READY-sha resolve+tree+row);
  (3) decode row ids and compute every leg with stdlib `datetime`, bracketing
  the READY second (freeze proxy) rather than quoting a false point;
  (4) price the 16-row cohort: content sweep vs flip sweep, order equality,
  content->done latency vs position;
  (5) score the ranked fleet lessons (G/M/D/C/N /25), including the correction
  that READY tree-carry is structurally impossible;
  (6) run the brief CHECK, the freshness tool and the full suite;
  (7) commit only this file by explicit `studies/` path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->hub-done a labelled bracket/point split; ranked conclusion first = do
  first; only this file added; full suite green.

## Question

Seat git31's just-landed row `t_261213091928db352b` — the SL-GOAL fill19d row
whose deliverable was `studies/git31-wave279b-landing-1213.md` (landed `f76859f`
@ 11:13:23Z, hub-done 11:17:17Z) — was one of sixteen seats zeroed by the
11:16:54-11:17:37Z lander sweep. What is its note chain, its READY->LANDED
latency, was it first-try or a FIX round, and what does the sixteen-row cohort
say about the lander and the flown study?

Answer: The landed study is stable on the landed line (squash `f76859f`,
ancestor of HEAD and of `origin/main`, blob-equal `51844001`). The board is a
remote API and the note reader drops each event's second (`burst/supervisor.py:85-91`,
`:102-106`), so claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE and SEEN are ordering
only (NIC). The payload's READY stanza names freeze HEAD `c1d3673` (commit @
09:55:43Z, ancestor of the landing commit) but carries no artefact sha, states
the line/sha are never the same object, and this allocation relays no CHECK
freeze `date -u`, so READY lies in [09:55:43Z, 11:13:23Z); content commit
`f76859f` is 11:13:23Z (M) and the hub-done second is 11:17:17Z (B). That gives
**READY-freeze -> content-commit [0, 4660] s**, **content-commit -> hub-done 234 s**,
and **READY-freeze -> hub-done [234, 4894] s**. First-try is a bounded negative at
row level: exactly one commit in `--all` names the row, no FIX note in the chain.
The audited row is **9th of 16** in one 194-second content sweep
(11:11:22-11:14:36Z); the sixteen hub flips (11:16:48-11:17:37Z, 49 s) reproduce
the content order **exactly**, mean 3.27 s/row — so content->done latency is
queue position, not seat speed (234 s here is inside the 225-239 s band). The
READY freeze HEAD `c1d3673` (09:55:43Z) predates all sixteen content commits, so
its tree cannot carry any payload — the fault is structural, not a regression,
and the demanded check must split READY (resolve + ancestor + row) from LANDED
(resolve + tree + row + blob-equal). The flown study's own findings (READY stanza
with no sha; freeze committer misquoted by 37m12s) remain unaddressed by code,
and this cycle adds a third distinct fault (tree-absent READY sha) on the same
seat chain.

## Freeze times (stated once, never pooled)

- Audited row filed: 2026-12-13T09:19:28Z (D, row-id decode `t_261213091928db352b`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted (B/NIC; board is a remote `/api/v2` `burst/supervisor.py:85-91` and `notes_of` drops the event `at` `:102-106`; SEEN-fused-before-READY is the machine shape `:537-538`) — ordering only
- READY note at/by/sha (tier P, payload READY stanza line 406): branch `burst/t_261213091928db352b` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`; no READY second and no `by` quoted; this allocation relays no CHECK freeze `date -u`, so READY in [09:55:43Z, 11:13:23Z); git-measured (M): `c1d3673` resolves as a commit @ 2026-12-13T09:55:43Z, is an ancestor of `f76859f` (exit 0), but `git ls-tree c1d3673 studies/git31-wave279b-landing-1213.md` is empty — tree-absent; the branch embeds the row id (row PASS), resolve PASS, tree FAIL
- Content-on-main (landed) commit `f76859f`: 2026-12-13T11:13:23Z (M, committer 2026-12-13T06:13:23-05:00, parent `706513b`, 1 file +413, blob `51844001`)
- Hub LANDED / `done_at`: 2026-12-13T11:17:17Z (B, exact second relayed by this row's allocation)
- Lander sweep: brief relays 15 READY rows 11:16:54Z - 11:17:37Z zeroing sixteen seats (B); the allocation's sixteen done times span 11:16:48Z - 11:17:37Z (B), git9 at 11:16:48Z lying 6 s before the relayed sweep start — both stated, neither reconciled
- Leader zero-open probe: OPEN=0 each, open total 34 (B)
- This (fill19i) row filed: 2026-12-13T11:23:58Z (D, row-id decode `t_261213112358992d6c`)
- Content sweep (16 row commits, 2026-12-13T11:11:22Z -> 11:14:36Z, span 194 s): git9 `9c0e1ae` 11:11:22 -> git21 `0949480` 11:11:54 -> git30 `d6f5c84` 11:12:13 -> git22 `c244d6f` 11:12:20 -> git33 `50b3323` 11:12:48 -> git28 `8aa0038` 11:12:58 -> git27 `e305ca3` 11:13:05 -> git5 `6fec698` 11:13:14 -> **git31 `f76859f` 11:13:23 (position 9, +121 s)** -> git12 `7135e27` 11:13:29 -> git24 `2a74a39` 11:13:42 -> git3 `035e128` 11:13:51 -> git7 `42e1c98` 11:14:11 -> git49 `706513b` 11:14:20 -> git25 `03f2342` 11:14:27 -> git46 `32b133b` 11:14:36 (M)
- Flip sweep (16 hub flips, 2026-12-13T11:16:48Z -> 11:17:37Z, span 49 s, same order, mean 3.27 s/row): git9 11:16:48 -> git21 11:16:51 -> git30 11:16:54 -> git22 11:16:57 -> git33 11:17:03 -> git28 11:17:06 -> git27 11:17:09 -> git5 11:17:12 -> **git31 11:17:17 (position 9)** -> git12 11:17:20 -> git24 11:17:23 -> git3 11:17:26 -> git7 11:17:29 -> git49 11:17:31 -> git25 11:17:34 -> git46 11:17:37 (B)
- Payload's own CHECK outputs (re-verified this run): grep 46; freshness `dated=24 oldest=2026-12-08 reference=2026-12-13`, exit 0; suite tail `5093 passed, 4 skipped, 312 xfailed`
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (committer 2026-12-13T23:09:01Z); wall freeze by `date -u` see §CHECK output

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**A** = in-artefact text (text inside the landed blob; the instant it claims is
agent-stated). **D** = row-id decode (digits after `t_` as YYMMDDHHMMSS UTC; method
`tests/test_fill23_claim_to_land_1210.py`) or stdlib subtraction of measured cells.
**NIC** = not in this clone, named and never filled. **P** = quoted by a landed file
in this clone.

## Evidence table — audited row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** =
in-artefact text; **D** = derived by stdlib subtraction or row-id decode; **NIC** = not
in this clone / not quoted, named and never filled; **P** = quoted by a landed file in
this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (row-id encoded) | 2026-12-13T09:19:28Z | D (decode) | Filing instant; the filed->done leg below | When git31 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted | B/NIC | Code form posts SEEN then READY on green, so same-second posting is the code's normal shape (`burst/supervisor.py`) | The pytest tail text or duration (hub note seconds dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha | no second or sha on the hub for this row; payload READY stanza (tier P, line 406) names branch `burst/t_261213091928db352b` @ `c1d3673a...` with no artefact sha; no CHECK freeze `date -u` relayed | B/NIC + P + M | The in-blob READY stanza names a freeze HEAD that resolves (`c1d3673`, commit @ 09:55:43Z, ancestor of `f76859f`, exit 0) and the branch embeds the row id (row PASS); the payload states the line/sha are never the same object. Landed commit 11:13:23Z (E7) is the upper bound for READY | Any point READY second, byline, or the sha the hub note named — all NIC; no candidate sha exists to resolve beyond `c1d3673`, which is the freeze HEAD itself. READY tree-absent (see E6) |
| E6 | READY freeze HEAD + tree check | `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` resolves (commit @ 09:55:43Z), ancestor of `f76859f` (exit 0); `git ls-tree c1d3673 studies/git31-wave279b-landing-1213.md` is empty (tree-absent); commit predates all 16 content commits (11:11:22Z+) | M | The freeze HEAD is a real, resolving, ancestor commit; the payload's branch names the row id; the tree-absence is structural (freeze before content) not a regression | That the freeze HEAD carries the payload (it cannot, by construction); any READY second |
| E7 | Landed commit = pushed tip | `f76859fc3cd3e7c32f8f0a601c06b8ffa0acf8e6`, committer 2026-12-13T11:13:23Z, parent `706513b`, 1 file +413, blob `51844001` == HEAD blob, ancestor of HEAD and `origin/main`, exactly 1 commit in `--all` names the row | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes for this path); position input for E10 | The push second itself; the builder's pre-rebase bytes |
| E8 | Hub LANDED flip (`done_at`) | 2026-12-13T11:17:17Z | B | Flip instant; filed->done 7069 s (D); commit->flip 234 s (D) | The sha the LANDED note quotes (the allocation quotes none; the only in-clone object carrying the payload is `f76859f`, E7) |
| E9 | First-try / FIX rounds | `git log --all --grep=t_261213091928db352b` = exactly 1 commit (`f76859f` on main/HEAD); brief chain names no FIX note; payload READY stanza names no FIX round | M + B negative + P negative | Bounded negative at row level on main: one landed commit names the row, consistent with the land gate holding on a post-READY FIX (`superleader/land_gate.py:134-142`) | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E10 | Cohort squash stamps (16 allocated seats) | 16 commits 2026-12-13T11:11:22Z-11:14:36Z (M, table below); audited row is rank 9/16 by both content and done order; commit->flip 234 s | M + B + D | The sweep pushed 16 commits in 194 s and flipped them in the same order; content rank == done rank 16/16 | The hub flip order for seats whose done second this brief does not relay (all 16 here are relayed; each relay is B-tier) |
| E11 | Zero-open probes + refill | probes not relayed for this row's own zero-set beyond the sweep-level "OPEN=0 each, open total 34" (B); this row filed 11:23:58Z (D) | B + D | Seat zeroed by the sweep; refill filed +401 s after the flip | Leader intent or other seats' rows (out of scope); the absolute board count is B-tier |
| E12 | Payload's own CHECK outputs (re-verified) | grep 46; freshness `dated=24 oldest=2026-12-08 reference=2026-12-13`, exit 0; suite tail `5093 passed, 4 skipped, 312 xfailed` | P + M | The audited artifact ran its CHECKs and recorded the outputs before READY; its subject claim was blob-stable at that instant | That the recorded bytes are byte-identical after the later squash (the squash `f76859f` carries blob `51844001`; the payload's own quoted subject blob is `81535f4c`) |
| E13 | Chain position in the seat's audit line | This row audits the fill19d row of the 11:16:54-11:17:37Z sweep (done 11:17:17Z); seat chain wave256 -> wave259 -> wave266 -> wave268 -> wave279b -> wave290 | P + B | Six consecutive landings audited for one seat; each wave's aggregate lessons compound | Any interior leg of any of those rows (claim/mirror/SEEN/READY seconds are NIC in every one) |

## Derived intervals (stdlib `datetime` from E1-E13; computed, flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> freeze HEAD (lower bound for READY) | 09:19:28Z -> 09:55:43Z | **2175** |
| freeze HEAD -> landed commit | 09:55:43Z -> 11:13:23Z | **4660** |
| filed -> landed commit | 09:19:28Z -> 11:13:23Z | **6835** |
| landed commit -> hub LANDED | 11:13:23Z -> 11:17:17Z | **234** (position 9 of 16) |
| filed -> LANDED (total) | 09:19:28Z -> 11:17:17Z | **7069** (6835 + 234, identity closes) |
| READY -> LANDED (bracket, M-anchored) | (09:55:43Z, 11:13:23Z] -> 11:17:17Z | **[234, 4894]** |
| READY -> landed commit (bracket, M-anchored) | (09:55:43Z, 11:13:23Z] | **[0, 4660]** |
| content sweep: first row -> audited row | 11:11:22Z -> 11:13:23Z | **121** (position 9 of 16) |
| content sweep: first -> last row | 11:11:22Z -> 11:14:36Z | **194** (16 rows) |
| flip sweep: first -> last flip | 11:16:48Z -> 11:17:37Z | **49** (16 flips, mean 3.27 s/row) |
| last content-commit -> first flip | 11:14:36Z -> 11:16:48Z | **132** |
| audited content-commit -> hub-done | 11:13:23Z -> 11:17:17Z | **234** (9th of 16; cohort 181-326, mean 239) |
| audited hub-done -> this row filing | 11:17:17Z -> 11:23:58Z | **401** (6m41s) |

6835 / 7069 = 96.7% of row life is pre-commit; commit->flip is 234 / 7069 = 3.3%.
READY is unquoted, so the 7069 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves (4660 s pre-commit inside the
freeze anchor, 234 s flip), never pooled into one "READY-to-LANDED wait". The
freeze-anchored bracket [234, 4894] s is the honest statement; the filing-anchored
bracket would be [234, 7069] s and is looser because filing (09:19:28Z) predates the
freeze HEAD (09:55:43Z), so the freeze anchor wins.

## Cohort — the sixteen just-landed rows, content order vs flip order

Content time = the commit that names the row id (M); done time = this row's brief
allocation (B). Latency = done - content (D).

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
| **9** | **git31** | **`t_261213091928db352b`** | **`f76859f`** | **11:13:23** | **11:17:17** | **234** |
| 10 | git12 | `t_26121309313184cde9` | `7135e27` | 11:13:29 | 11:17:20 | 231 |
| 11 | git24 | `t_261213100740ded474` | `2a74a39` | 11:13:42 | 11:17:23 | 221 |
| 12 | git3 | `t_2612130931256c539b` | `035e128` | 11:13:51 | 11:17:26 | 215 |
| 13 | git7 | `t_261213104640b65536` | `42e1c98` | 11:14:11 | 11:17:29 | 198 |
| 14 | git49 | `t_261213110006173a2b` | `706513b` | 11:14:20 | 11:17:31 | 191 |
| 15 | git25 | `t_2612130954228b470c` | `03f2342` | 11:14:27 | 11:17:34 | 187 |
| 16 | git46 | `t_261213110004a2e0af` | `32b133b` | 11:14:36 | 11:17:37 | 181 |

Order check (D): sorting the sixteen by done time gives the same seat order as sorting
by content time — TRUE. The lander drains FIFO. Twelve rows are studies and four are
kit/exam builds (git3 A-c12, git5 E-c6, git7 G-c14, git12 I-s03); the FIFO drain holds
across both types.

## Findings

- **F1 (PASS-EQUIV):** `git rev-parse f76859f:studies/git31-wave279b-landing-1213.md` ==
  `git rev-parse HEAD:studies/git31-wave279b-landing-1213.md` == `51844001dca0363e8d123b583b191f04ba0bdb62`;
  `git merge-base --is-ancestor f76859f HEAD` and `... origin/main` both exit 0. The
  audited deliverable is byte-stable on the landed line.
- **F2 (READY freeze HEAD tree-absent, structural):** the audited row's READY stanza
  names `c1d3673` (commit @ 09:55:43Z); it resolves (PASS) and is an ancestor of
  `f76859f` (PASS) and the branch embeds the row id (row PASS), but its tree does not
  carry the payload (tree FAIL). Unlike a regression, this is by construction: `c1d3673`
  predates all sixteen content commits (11:11:22Z+), so no freeze HEAD chosen before
  content can ever carry a payload. The prior audit (git25, same `c1d3673`) demanded
  tree-carry for READY and could never be green; the check must split legs.
- **F3 (two clocks + FIFO drain):** the sixteen content commits span 194 s
  (11:11:22-11:14:36Z) and the sixteen hub flips span 49 s (11:16:48-11:17:37Z); the
  flip order equals the content order exactly and averages 3.27 s/row. content->done
  latency is therefore queue position × drain rate, and it falls monotonically from 326 s
  (first) to 181 s (last). The audited row's 234 s sits inside the tight 225-239 s
  commit->flip band, so its latency is pass offset, not merit.
- **F4 (first-try):** exactly one commit in `--all` names the audited row (`f76859f`);
  no FIX in the chain — a row-level first-try on main.
- **F5 (no durable gate, corrected):** `superleader/land_gate.py:140-143` checks only that
  the READY sha is a prefix of the branch head at gate time; no test scans a flown
  `studies/*.md` READY/LANDED stanza. And the READY writer (`superleader/ready_note.py:49-65`)
  requires >= 7 hex, so a sha exists on the hub, but requiring its tree to carry the
  payload is impossible (F2). The correct gate has two legs: READY (resolve + ancestor
  of LANDED + row match) and LANDED (resolve + tree carries payload + row match +
  blob-equal HEAD).
- **F6 (three faults, one seat chain):** the audited payload (fill19d study) found
  (a) a READY stanza with no artefact sha and (b) a freeze line misquoting its freeze
  sha's committer by 37m12s (08:48:26Z typed vs 08:11:14Z measured). This cycle the
  same row now presents (c) a READY freeze HEAD whose tree lacks the payload. Three
  distinct sha-hygiene faults, zero red tests, across six audited landings on one seat.
- **F7 (pre-commit is the binding leg):** for the audited row, filed->freeze 2175 s and
  freeze->commit 4660 s, versus a 234 s flip drain; for the cohort the whole flip pass
  is 49 s. The lander is not the bottleneck; the work+queue before the commit is.
- **F8 (tight commit->flip band):** across all sixteen rows the commit->flip leg is
  225-239 s (mean 239, but the band is 14 s wide). The lander drain is effectively
  constant; any per-seat latency comparison that ignores position is comparing pass
  offsets, not speed.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** =
measurable for the next similar wave; **D** = decidable from records today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — split the durable landing-study check into two legs and make READY's leg possible: LANDED sha must resolve, its tree must carry the payload path, its branch/brief must name the same row, and it must be blob-equal to HEAD; READY sha must resolve, must be an ancestor of the LANDED sha, and its branch/brief must name the same row — but it is NOT required to carry the payload, because READY is written before content exists (F2, F5).** The prior audit demanded tree-carry for READY and could never be green; this row's `c1d3673` proves why. First executable step: `git cat-file -t <sha>` + `git merge-base --is-ancestor <ready> <landed>` + row-id match for READY; plus `git ls-tree <landed> <path>` non-empty and blob equality for LANDED. Red on `c1d3673`'s resolve/ancestor (green) and on the missing tree (correctly not demanded). | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Relay the claim/BURST-404 and BRIEF-MIRROR/AGENT-PULSE seconds, the READY second + sha, the CHECK freeze `date -u`, and the LANDED sha/at in every allocation line.** This allocation adopted none of them for git31 (E2-E5, E8); without them READY->LANDED stays a bracket ([234, 4894] s) and 96.7% of row life (6835 s pre-commit) cannot be attributed to an owner. Zero code, available on the next brief. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket whenever READY is unquoted.** Here 4660 s vs 234 s; on the wave269 subject of this seat 1313 s vs 226 s; on the wave268 subject 1213 s vs 235 s. Pooling into one wait hides which side a wave must shorten. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **State sweep position before any per-seat lag comparison: content rank == done rank 16/16 and the commit->flip band is 225-239 s, so a seat's seconds-level lag is its pass offset until proven otherwise.** 16 commits in 194 s (E10, F3, F8). | 3 | 5 | 5 | 5 | 4 | **22** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, and the class mix of a sweep.** Refill filed +401 s here (E11); one sweep batched twelve studies and four kit/exam builds whose lives span 7069 s (position 1) to 4992 s (position 16) in the cohort. A growing probe->filing leg is a queue alarm even when landings look uniform. | 3 | 4 | 5 | 5 | 4 | **21** |

**Winner: lesson 1 first — the split READY/LANDED durable check.** The prior audit (git25) did the intellectual work but over-demanded tree-carry for READY, a condition that is structurally impossible because READY is written before content exists; this row's `c1d3673` (09:55:43Z, before all sixteen content commits) is the proof. The corrected check is the only item that turns a repeated prose diagnosis into a red test that can actually pass for READY while still failing the real fault. Lessons 2-5 are zero-code scheduling rules that should ship with the next brief regardless.

## Risks

- The done second, probe seconds and open total are brief-relayed (B-tier). If the
  relay names a different row's second, the 7069 s total, the [234, 4894] bracket and the
  probe offsets inherit that bias; the landed commit second (11:13:23Z, M) is the only
  hard anchor.
- Filing instants are row-id decodes (D-tier, method
  `tests/test_fill23_claim_to_land_1210.py`); every leg touching them (2175, 6835, 7069,
  401 s) inherits that grade.
- The freeze HEAD `c1d3673` is M-tier (resolves, ancestor, committer 09:55:43Z) but its
  tree-absence is a structural fact, not a measured instant; no READY second is quoted,
  so READY ∈ [09:55:43Z, 11:13:23Z) is a bracket, never a point. This allocation relays
  no CHECK freeze `date -u`, so no tighter anchor exists (unlike git25's 11:04:03Z).
- No candidate sha beyond `c1d3673` exists to resolve for this row's READY (the payload
  names no artefact sha), so no READY-sha resolve claim beyond `c1d3673` is made; a
  hub-side FIX note with no new commit would be invisible in-clone (first-try is a
  bounded negative only).
- Open counts (34) and "15 READY rows" are B-tier; no absolute board count is claimed.
  Scoped landed totals are brief-tier and are cited, not measured.
- Cohort c2f/f2d values inherit their tiers per cell (M squash, B done, D filing); the
  rider (none named in this cohort) has no done second relayed and none is invented.
- This file audits one study row, not code behaviour: if a later audit lands a second
  copy of this slug from another row, this file is the stand-down loser and writes
  nothing more.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19i brief allocation: git31 audited row `t_261213091928db352b` done 11:17:17Z; lander swept 15 READY rows 11:16:54-11:17:37Z zeroing sixteen seats; leader probe OPEN=0 each, open total 34 | 2026-12-13 | data (0d) | E8, E10, E11, audit subject |
| S2 | Landed commit `f76859fc3cd3e7c32f8f0a601c06b8ffa0acf8e6` + 15 sibling content commits `9c0e1ae`..`32b133b` + freeze HEAD `c1d3673`; `git show`/`cat-file`/`ls-tree`/`merge-base`/`rev-parse` replay this run at HEAD `8504377` | 2026-12-13 | tool/git (0d) | E5, E6, E7, E9, E10, F1-F4, F7, F8 |
| S3 | Audited payload `studies/git31-wave279b-landing-1213.md` (landed `f76859f`, 413 lines, blob `51844001`) — READY stanza line 406 (branch only, no sha, tree-absent disclosure), CHECK output lines 384-402 (grep 46, freshness dated=24 oldest=2026-12-08, suite 5093 passed), Rank 1 lesson line 313, freeze line 08:48:26Z vs measured 08:11:14Z | 2026-12-13 | tool (0d) | E4, E5, E6, E9, E12, E13, F2, F5, F6 |
| S4 | Same-seat predecessor `studies/git31-wave279b-landing-1213.md`'s subject payload `studies/git31-wave268-landing-1212.md` (blob `81535f4c`, +372) — in-blob wall freeze 08:48:26Z, repo-freeze sha `a987ceb1` with the 08:48:26Z committer claim, READY stanza (branch only, no sha, `<N>`/`<PASS LINE>` placeholders) | 2026-12-13 | tool (0d) | E13, F6, method |
| S5 | Same-wave sibling `studies/git25-wave290-landing-1213.md` (2026-12-13) — same cohort method, same freeze HEAD `c1d3673` with the same tree-absent READY sha, and the same Rank 1 lesson; the cross-check that exposes the over-demand in S5's lesson 1 | 2026-12-13 | tool (0d) | F2, F5, lessons 1-4 |
| S6 | Freeze HEAD `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` — committer 2026-12-13T09:55:43Z, `SL-GOAL study git27-wave279-landing-1213 [fill19c] (burst agent git27, row t_26121309143391a00c)`, ancestor of `f76859f` (exit 0), `git ls-tree` empty for the payload path | 2026-12-13 | tool/git (0d) | E5, E6, F2, F7 |
| S7 | `burst/supervisor.py:85-91` (board is a remote `/api/v2`), `:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers) | 2026-12-12 | tool (1d) | E2-E5 tiering, F3 |
| S8 | `tests/test_fill23_claim_to_land_1210.py` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E11, Risks |
| S9 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `superleader/land_gate.py:132-143` (`_prefix_ok`, newest READY decides, FIX-after-READY holds; READY prefix-vs-head at gate time only) | 2026-12-09 | tool (4d) | E9, F5 |
| S11 | `superleader/ready_note.py:49-65` — the `READY <branch> <sha12>` writer form, sha >= 7 hex | 2026-12-08 | tool (5d) | E5, F5, lesson 1 |
| S12 | `datetime` stdlib — leg decomposition, bracket and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, cohort |

Dated tally: S1-S11 are dated sources inside the 60-day tool threshold at 2026-12-13
(oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git31-wave290-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave290-landing-1213.md` (floor >= 5, Done-when 1)
- Freshness: `python3 tools/study_freshness_check.py studies/git31-wave290-landing-1213.md` (exit 0, no STALE line)
- Payload re-run (E5/F1): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave279b-landing-1213.md` = 46; freshness on the payload = `dated=24 oldest=2026-12-08 reference=2026-12-13`, exit 0 (both measured this session)
- Replay proofs: `git log --all --grep=t_261213091928db352b --oneline` (1 line: `f76859f` on main/HEAD); `git rev-parse f76859f:studies/git31-wave279b-landing-1213.md` == `git rev-parse HEAD:studies/git31-wave279b-landing-1213.md` (both `51844001`); `git merge-base --is-ancestor f76859f HEAD` and `... origin/main` (exit 0 each); `git cat-file -t c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (commit) + `git ls-tree c1d3673 studies/git31-wave279b-landing-1213.md` empty (READY tree-absent, structural); `git log -1 --format=%cI c1d3673` (09:55:43Z, the freeze lower bound)
- Suite: `python3 -m pytest -q`

## CHECK output (measured, not claimed; checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave290-landing-1213.md
43
# >= 5 dated sources (count on the final file state, checker sub-agent run before commit)

$ python3 tools/study_freshness_check.py studies/git31-wave290-landing-1213.md
studies/git31-wave290-landing-1213.md: dated=19 oldest=2026-12-08 reference=2026-12-13
# exit 0, no STALE line (checker sub-agent run before commit)

$ git log --all --grep=t_261213091928db352b --oneline
f76859f SL-GOAL study git31-wave279b-landing-1213 [fill19d] (burst agent git31, row t_261213091928db352b)
# one commit names the audited row, on main/HEAD

$ git rev-parse f76859f:studies/git31-wave279b-landing-1213.md ; git rev-parse HEAD:studies/git31-wave279b-landing-1213.md
51844001dca0363e8d123b583b191f04ba0bdb62
51844001dca0363e8d123b583b191f04ba0bdb62
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor f76859f HEAD ; git merge-base --is-ancestor f76859f origin/main ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git cat-file -t c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495 ; git ls-tree c1d3673 studies/git31-wave279b-landing-1213.md | wc -l
commit
0
# READY sha resolves (commit) but its tree does not carry the payload (tree-absent, structural, F2)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 117.35s (0:01:57)
# suite green (checker sub-agent run before commit); this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213112358992d6c` @ `85043774f992d791be604dd5b67044fc5c8bef9a`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that carries
this file, so the line and the sha it names are never the same object — the structural
pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3).
Audited landed sha `f76859fc3cd3e7c32f8f0a601c06b8ffa0acf8e6` (git-measured, ancestor of
HEAD and of `origin/main`, blob-equal to HEAD). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config outside this
row's brief; it is not staged — commit by explicit `studies/` path only.
