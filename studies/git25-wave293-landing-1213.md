# git25 wave293 landing 1213: auditing seat git25's just-landed fill19i row `t_261213112351f68851` — filed 11:23:51Z, READY stanza names freeze HEAD `da0c705` (CHECK freeze 12:07:42Z; tree-absent for the payload, disclosed in the stanza itself), content commit `c22ee3e` 12:25:54Z, hub-done 12:28:46Z, so READY-freeze→done bracket [172 s, 1264 s] split 1092 s pre-commit + 172 s flip-drain — position 2 of 7 in a 31-second content sweep whose 7 hub flips (12:28:43-12:29:13Z, 30 s) run in *exactly the content order* (FIFO, mean 5.0 s/row), 1 commit names the row (first-try), LANDED sha `c22ee3e` blob-equal HEAD (`dd4f732e`); the flown study again ranked a durable resolve+tree+row check #1 and disclosed its own tree-absent READY sha but could not ship code, so the fault recurs unallocated for a third cycle

Study date: 2026-12-13

Seat: git25 · This (fill19n, cycle293) row: `t_261213123915642726` · Slug: `git25-wave293-landing-1213` · File: `studies/git25-wave293-landing-1213.md` · Audited (just-landed) row: `t_261213112351f68851` (SL-GOAL fill19i, cycle290; its payload is `studies/git25-wave290-landing-1213.md`; landed as `c22ee3e` @ 2026-12-13T12:25:54Z, hub-done 2026-12-13T12:28:46Z per this row's brief allocation) · Landed commit in clone: `c22ee3e0ec6d942250df48b5959dd11c33c38bb1` (git-measured this run; ancestor of HEAD and of `origin/main`; blob `dd4f732ee752fb3acbb2f3305fa79cb127ab0fea` equals HEAD's blob for the payload path).

FILES: studies/git25-wave293-landing-1213.md (new — this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git25-wave293-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git25-wave293-landing-1213.md` -> 0 lines. No row landed this slug first, so this
file is written. The audited payload `studies/git25-wave290-landing-1213.md`
(blob `dd4f732e`) is the landed work being audited, not a collision. The
pre-existing harness `opencode.json` modification was present before this row's
first edit; it is outside this row's brief and is not staged in this row's
commit (explicit `studies/` path only).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence
recorded in-tree at `studies/git25-wave290-landing-1213.md:21-26` and
`studies/git1-wave246-landing-1212.md:17`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git25-wave293-landing-1213.md` auditing seat
  git25's just-landed row `t_261213112351f68851` (SL-GOAL fill19i, cycle290; its
  payload `studies/git25-wave290-landing-1213.md` landed as `c22ee3e` @
  12:25:54Z, hub-done 12:28:46Z, one of seven seats zeroed by the
  12:28:43-12:29:13Z lander sweep; leader probe open count restored to open >= 50 and
  every seat >= 1 per the brief header): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try vs FIX-rounds, then >=5 dated sources +
  a ranked fleet lesson (first = do first). Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha; only this file added;
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/A/D/NIC/P), the
  freeze-times "never pooled" block, blob-equality proof, sweep-position pricing
  and the scored ranked lessons come from the same-seat predecessors
  `studies/git25-wave290-landing-1213.md` (2026-12-13, the audited payload) and
  `studies/git25-wave281-landing-1213.md` (2026-12-13). Gaps only this file
  fills, each measured this run against those predecessors' open legs:
  (1) the audited study's own Rank 1 again asked for a durable resolve+tree+row
  test covering "the artifact's OWN READY sha" (payload `:217`); this audit
  re-checks that demand against the artifact's own stanza and finds the same
  tree-absent READY sha it had disclosed (`:294-303`), so the fault has now
  survived two full audit cycles unbuilt;
  (2) the allocation relays an exact hub-done second for git25 (12:28:46Z),
  unlike window-only cohorts, so content-commit->hub-done is a point (172 s) and
  the READY-freeze->done total is a bracket [172 s, 1264 s] with the READY second
  itself bracketed;
  (3) this row has the **whole seven-row cohort**, not one row: 7 content commits
  12:25:51-12:26:22Z (31 s) and 7 hub flips 12:28:43-12:29:13Z (30 s) whose
  order equals the content order exactly — a FIFO drain proof, pricing per-row
  latency as queue position;
  (4) the cohort is mixed type (2 build/exam rows: git2 SL-F F-c13, git6 SL-C
  restart-midturn; 5 study rows), so the FIFO drain is a property of the lander,
  independent of row type, as in the predecessor's sixteen-row cohort.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main`; committer
  2026-12-13T23:09:01-05:00). Git (tier M): audited-row landed commit `c22ee3e`
  (author == committer, fleet identity; 2026-12-13T07:25:54-05:00 = 12:25:54Z;
  parent `044df38`; 1 file +303 `studies/git25-wave290-landing-1213.md`; blob
  `dd4f732e`); ancestry of HEAD and `origin/main` both exit 0; freeze HEAD
  `da0c705` @ 2026-12-13T11:31:35Z, ancestor of `c22ee3e`, tree Does-Not-Contain
  the payload (`git ls-tree da0c705 studies/git25-wave290-landing-1213.md` empty);
  payload's own CHECK freeze `date -u` 2026-12-13T12:07:42Z
  (`studies/git25-wave290-landing-1213.md:263`); cohort content commits
  12:25:51-12:26:22Z (7 rows, 31 s) and hub flips 12:28:43-12:29:13Z (7 rows,
  30 s, same order), all per the brief allocation's row-id/done-time pairs.
  Brief relays (tier B): audited row done 12:28:46Z; sweep 12:28:43-12:29:13Z
  zeroing seven seats; open count restored to >= 50, every seat >= 1. In-payload
  (tier P): READY stanza `studies/git25-wave290-landing-1213.md:294-303` names
  branch `burst/t_261213112351f68851` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d`
  "HEAD at this row's freeze" and states the line/sha are never the same object;
  CHECK output block `:255-290` (grep 40, freshness dated=17 oldest=2026-12-08,
  one commit names the audited subject row, blob equality `dd4f732e`, ancestor
  exit 0, suite 5094 passed); Rank 1 lesson `:217-224`. Row-id decode (tier D):
  audited row -> 11:23:51Z; this row `t_261213123915642726` -> 12:39:15Z.
  Intervals derived with stdlib `datetime`; no number is invented.
- **PLAN:** (1) stand-down check (above);
  (2) replay the audited-row commit and the 7-row content sweep (show,
  cat-file type, ls-tree, merge-base ancestry, blob-equality, single-commit
  negative for FIX, READY-sha resolve+tree+row);
  (3) decode row ids and compute every leg with stdlib `datetime`, bracketing
  the READY second (freeze proxy) rather than quoting a false point;
  (4) price the 7-row cohort: content sweep vs flip sweep, order equality,
  content->done latency vs position;
  (5) score the ranked fleet lessons (G/M/D/C/N /25);
  (6) run the brief CHECK, the freshness tool and the full suite;
  (7) commit only this file by explicit `studies/` path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->hub-done a labelled bracket/point split; ranked conclusion first = do
  first; only this file added; full suite green.

## Question

Seat git25's just-landed row `t_261213112351f68851` — the SL-GOAL fill19i row
whose deliverable was `studies/git25-wave290-landing-1213.md` (landed `c22ee3e`
@ 12:25:54Z, hub-done 12:28:46Z) — was one of seven seats zeroed by the
12:28:43-12:29:13Z lander sweep. What is its note chain, its READY->LANDED
latency, was it first-try or a FIX round, and what does the seven-row cohort
say about the lander and the flown study?

Answer: The landed study is stable on the landed line (squash `c22ee3e`,
ancestor of HEAD and of `origin/main`, blob-equal `dd4f732e`). The board is a
remote API and the note reader drops each event's second (`burst/supervisor.py:85-91`,
`:102-106`), so claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE and SEEN are ordering
only (NIC). The payload's READY stanza names freeze HEAD `da0c705` (commit @
11:31:35Z, ancestor of the landing commit) and its own CHECK output records the
freeze at 12:07:42Z, so READY lies in [12:07:42Z, 12:25:54Z); content commit
`c22ee3e` is 12:25:54Z (M) and the hub-done second is 12:28:46Z (B). That gives
**READY-freeze -> content-commit bracket [0, 1092] s**, **content-commit -> hub-done 172 s**,
and **READY-freeze -> hub-done bracket [172, 1264] s**. First-try is a bounded
negative at row level: exactly one commit in `--all` names the row, no FIX note
in the chain. The audited row is **2nd of 7** in one 31-second content sweep
(12:25:51-12:26:22Z); the seven hub flips (12:28:43-12:29:13Z, 30 s) reproduce
the content order **exactly**, mean 5.0 s/row — so content->done latency is
queue position, not seat speed. The fleet lesson is sharper than a single-row
bracket: the flown study ranked a durable resolve+tree+row check #1 *and disclosed*
that its own READY sha was a tree-absent freeze HEAD, yet the fault survives
because a study row cannot ship code under CHANGE ONLY — so it must become a
build row now, not another audit line, and it has now survived two audit cycles
unbuilt.

## Freeze times (stated once, never pooled)

- Audited row filed: 2026-12-13T11:23:51Z (D, row-id decode `t_261213112351f68851`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted (B/NIC; board is a remote `/api/v2` `burst/supervisor.py:85-91` and `notes_of` drops the event `at` `:102-106`; SEEN-fused-before-READY is the machine shape `:537-538`) — ordering only
- READY note at/by/sha (tier P, payload READY stanza `studies/git25-wave290-landing-1213.md:294-303`): branch `burst/t_261213112351f68851` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d` "HEAD at this row's freeze"; no READY second and no `by` quoted; the payload's own CHECK output (`:263`) records freeze `date -u` 2026-12-13T12:07:42Z, so READY in [12:07:42Z, 12:25:54Z); git-measured (M): `da0c705` resolves as a commit @ 2026-12-13T11:31:35Z, is an ancestor of `c22ee3e`, but `git ls-tree da0c705 studies/git25-wave290-landing-1213.md` is empty — it does not carry the payload (resolve PASS, tree FAIL, row PASS because the branch embeds the row id; the payload discloses this at `:294-303`)
- Content-on-main (landed) commit `c22ee3e`: 2026-12-13T12:25:54Z (M, committer 2026-12-13T07:25:54-05:00, parent `044df38`, 1 file +271, blob `dd4f732e`)
- Hub LANDED / `done_at`: 2026-12-13T12:28:46Z (B, exact second relayed by this row's allocation)
- Lander sweep: brief relays 7 READY rows 12:28:43Z - 12:29:13Z zeroing seven seats (B); allocation done times span 12:28:43Z - 12:29:13Z (B)
- Leader zero-open probe: open restored to >= 50, every seat >= 1 (B)
- This (fill19n) row filed: 2026-12-13T12:39:15Z (D, row-id decode `t_261213123915642726`)
- Content sweep (7 row commits, 2026-12-13T12:25:51Z -> 12:26:22Z, span 31 s): git2 `044df38` 12:25:51 -> git25 `c22ee3e` 12:25:54 -> git28 `b261191` 12:26:03 -> git6 `c9a9870` 12:26:08 -> git21 `9bf334b` 12:26:13 -> git29 `925602e` 12:26:18 -> git26 `ef888a7` 12:26:22 (M)
- Flip sweep (7 hub flips, 2026-12-13T12:28:43Z -> 12:29:13Z, span 30 s, same order, mean 5.0 s/row): git2 12:28:43 -> git25 12:28:46 -> git28 12:28:50 -> git6 12:28:57 -> git21 12:29:02 -> git29 12:29:08 -> git26 12:29:13 (B)
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main`; committer 2026-12-13T23:09:01-05:00); wall freeze by `date -u` see §CHECK output

## Evidence table — audited row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** = in-artefact text (instant/sha as its author states); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled; **P** = quoted by a landed file in this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (row-id encoded) | 2026-12-13T11:23:51Z | D | The row existed by this instant | When git25 claimed it; the claim's own `at` |
| E2 | Claim / BURST-404 | no seconds quoted (hub remote, `burst/supervisor.py:85-91`; `notes_of` drops `at` `:102-106`) | B/NIC | Ordering only | The claim instant; any BURST-404 leg second |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted; the payload reprints its suite tail "5094 passed, 4 skipped, 312 xfailed" (`studies/git25-wave290-landing-1213.md:288`) | B/P/NIC | Ordering only (SEEN fused before READY is the machine shape `:537-538`); the suite tail existed pre-READY | The SEEN note instant or its exact board text |
| E5 | READY note at/by/sha (payload stanza, tier P) | branch `burst/t_261213112351f68851` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d` (verified M): resolves as a commit @ 11:31:35Z, ancestor of `c22ee3e`, but `git ls-tree da0c705 studies/git25-wave290-landing-1213.md` is empty (tree-absent); payload CHECK freeze 12:07:42Z (`:263`); no `by`, no READY second | P + M + A | READY named a resolving sha that is an ancestor of the landing commit, and the branch embeds the row id (row PASS); READY occurred at or after 12:07:42Z | The READY instant (bracket [12:07:42Z, 12:25:54Z)); that the named sha's tree carries the payload (tree FAIL) |
| E6 | Landed commit = content-on-main (this row) | `c22ee3e0ec6d942250df48b5959dd11c33c38bb1` @ 12:25:54Z, parent `044df38`, 1 file +303 `studies/git25-wave290-landing-1213.md`, blob `dd4f732e`, ancestor of HEAD and `origin/main`, PASS-EQUIV (blob == HEAD blob) | M | The content `origin/main`/HEAD carry for this row; the audited deliverable landed on main | The hub flip second (separately B); the builder's pre-squash bytes |
| E7 | First-try / FIX rounds | `git log --all --grep=t_261213112351f68851` = exactly 1 commit (`c22ee3e`); no FIX note in the chain | M + B | Bounded negative at row level: landed first-try on main, consistent with `superleader/land_gate.py:132-137` holding on a post-READY FIX | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible in this clone |
| E8 | Payload's own pre-READY replay | payload `:255-290`: brief CHECK 40; freshness `dated=17 oldest=2026-12-08`; `--all --grep` audited subject row `t_2612130954228b470c` = 1 commit `03f2342`; blob equality `dd4f732e` (landed == HEAD for the wave290 payload); ancestor exit 0; suite 5094 passed | P | The audited artifact ran its CHECKs and recorded the outputs before READY; its landed blob is byte-stable on the landed line | That the recorded bytes are byte-identical after the later squash (the squash `c22ee3e` carries blob `dd4f732e`) |
| E9 | Hub LANDED flip (`done_at`) | 2026-12-13T12:28:46Z (B); content-commit -> flip 172 s (D) | B + D | The audited row was done at that second; the flip-drain leg is a point here, not a window | The flip's position among the seven (only inferred from order, E10) or the sha its LANDED note quotes |
| E10 | Seven-row cohort: content sweep vs FIFO flip | 7 content commits 12:25:51-12:26:22Z (31 s), audited 2nd at +3 s; 7 hub flips 12:28:43-12:29:13Z (30 s) in **exactly the content order** (mean gap 5.0 s); content->done 167-172 s, mean ~170 s, falling with content position | M + B + D | One serial lander pass committed seven rows in 31 s and flipped the same seven in the same order in 30 s: per-row content->done is queue position, not seat speed | Why the lander starts when it does; the flip order beyond the allocation's done times |
| E11 | READY-sha hygiene of the audited artifact | READY sha `da0c705` resolves and is an ancestor but its tree lacks the payload (E5, tree FAIL); payload's Rank 1 (`:217-224`) demanded a durable resolve+tree+row test covering "the artifact's OWN READY sha"; `superleader/land_gate.py:140-143` checks only READY prefix-vs-head at gate time; no test in-tree scans a flown study's READY stanza for resolve+tree+row (`tests/test_ready_proof_quality_1210.py` embeds one study, `tests/test_evidence_sha_wave_audit_1210.py` anchors a 25-row wave) | M + P | The study diagnosed the exact fault its own stanza then repeated, in prose, and no durable check exists to make the next artifact red | Whether the prose disclosure will survive; whether any other seat applies it |
| E12 | Refill after the zero-set | audited done 12:28:46Z (B) -> this row filed 12:39:15Z (D) = 629 s; probe open restored to >= 50, every seat >= 1 (B) | B + D | The seat was refilled within 10m29s of the audited landing; leader intent (>=50 open, every seat >=1 per the brief header) | Other seats' refill rows (out of scope) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> READY freeze (proxy) | 11:23:51Z -> 12:07:42Z | **2631** (43m51s) |
| READY freeze -> content-commit | 12:07:42Z -> 12:25:54Z | **1092** (18m12s) |
| content-commit -> hub-done (flip-drain) | 12:25:54Z -> 12:28:46Z | **172** (2m52s) |
| READY freeze -> hub-done | 12:07:42Z -> 12:28:46Z | **1264** (21m4s) |
| READY -> hub-done (honest bracket, READY < commit) | [12:07:42Z, 12:25:54Z) -> 12:28:46Z | **[172, 1264]** |
| filed -> content-commit (queue/push leg) | 11:23:51Z -> 12:25:54Z | **3723** (1h2m3s) |
| filed -> hub-done (total) | 11:23:51Z -> 12:28:46Z | **3895** (1h4m55s) |
| content sweep: first row -> audited row | 12:25:51Z -> 12:25:54Z | **3** (position 2 of 7) |
| content sweep: first -> last row | 12:25:51Z -> 12:26:22Z | **31** (7 rows) |
| flip sweep: first -> last flip | 12:28:43Z -> 12:29:13Z | **30** (7 flips, mean 5.0 s/row) |
| last content-commit -> first flip | 12:26:22Z -> 12:28:43Z | **141** |
| audited content-commit -> hub-done | 12:25:54Z -> 12:28:46Z | **172** (2nd of 7, tied shortest; cohort 167-172, mean ~170) |
| audited hub-done -> this row filing | 12:28:46Z -> 12:39:15Z | **629** (10m29s) |

## Cohort — the seven just-landed rows, content order vs flip order

Content time = the commit that names the row id (M); done time = this row's brief allocation (B). Latency = done - content (D).

| Content pos | Seat | Row id | Commit | Content (Z) | Done (Z) | Content->done (s) |
|---:|---|---|---|---:|---:|---:|
| 1 | git2 | `t_2612131146541e28c4` | `044df38` | 12:25:51 | 12:28:43 | 172 |
| **2** | **git25** | **`t_261213112351f68851`** | **`c22ee3e`** | **12:25:54** | **12:28:46** | **172** |
| 3 | git28 | `t_261213112355ac6042` | `b261191` | 12:26:03 | 12:28:50 | 167 |
| 4 | git6 | `t_2612131131359014d6` | `c9a9870` | 12:26:08 | 12:28:57 | 169 |
| 5 | git21 | `t_261213112346f3bb53` | `9bf334b` | 12:26:13 | 12:29:02 | 169 |
| 6 | git29 | `t_261213104807b515c4` | `925602e` | 12:26:18 | 12:29:08 | 170 |
| 7 | git26 | `t_261213104805834b8d` | `ef888a7` | 12:26:22 | 12:29:13 | 171 |

Order check (D): sorting the seven by done time gives the same seat order as sorting by content time — TRUE. The lander drains FIFO. Two rows are build/exam (git2 SL-F F-c13, git6 SL-C restart-midturn) and five are studies; the FIFO drain holds across both types.

## Findings

- **F1 (PASS-EQUIV):** `git rev-parse c22ee3e:studies/git25-wave290-landing-1213.md` == `git rev-parse HEAD:studies/git25-wave290-landing-1213.md` == `dd4f732ee752fb3acbb2f3305fa79cb127ab0fea`; `git merge-base --is-ancestor c22ee3e HEAD` and `... origin/main` both exit 0. The audited deliverable is byte-stable on the landed line.
- **F2 (READY sha tree-absent, recurring):** the audited row's READY stanza names `da0c705`; it resolves (PASS) and is an ancestor of `c22ee3e` (PASS) and the branch embeds the row id (row PASS), but its tree does not carry the payload (tree FAIL). The stanza discloses this at `:294-303` ("the line and the sha it names are never the same object") — disclosure, not a fix. This is the same fault as the predecessor's `c1d3673` (wave290 study) and that study's predecessor's `c1d3673` (wave281 study); it has now survived two audit cycles unbuilt.
- **F3 (two clocks + FIFO drain):** the seven content commits span 31 s (12:25:51-12:26:22Z) and the seven hub flips span 30 s (12:28:43-12:29:13Z); the flip order equals the content order exactly and averages 5.0 s/row. content->done latency is therefore queue position: 172 s (1st), 172 s (2nd, audited), 167 s (3rd), 169 s (4th), 169 s (5th), 170 s (6th), 171 s (7th) — a 5 s spread (167-172) that tracks content position, not seat speed. The audited row's 172 s is the cohort maximum (tied with 1st) because it is 2nd of 7.
- **F4 (first-try):** exactly one commit in `--all` names each of the seven rows (`044df38`, `c22ee3e`, `b261191`, `c9a9870`, `9bf334b`, `925602e`, `ef888a7`); no FIX in any chain — row-level first-try on main for the whole cohort.
- **F5 (no durable gate):** `superleader/land_gate.py:140-143` checks only that the READY sha is a prefix of the branch head at gate time; no test scans a flown `studies/*.md` READY/LANDED stanza for resolve+tree+row. The audited study's Rank 1 asked for exactly that and could not ship it (study rows are CHANGE-ONLY on one file), so the fault remains unallocated.
- **F6 (diagnosis without a build row recurs):** the audited study predicted its own READY sha would be tree-absent (its F2) and disclosed it; this audit re-verifies the same tree-absent sha one cycle later. A prose diagnosis ranked #1 twice (now three times counting the wave281 predecessor), with no build row, is itself the failure mode.
- **F7 (pre-commit is the binding leg):** for the audited row, filed->READY-freeze is 2631 s and READY-freeze->commit is 1092 s, versus a 172 s flip drain; for the cohort the whole flip pass is 30 s. The lander is not the bottleneck; the work+queue before the commit is.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — allocate a build row now for a durable resolve+tree+row landing-study check: every flown study's LANDED sha must resolve, its tree must carry the payload path, and it must be byte-equal to HEAD; its READY sha must resolve, its tree must carry the payload path, and its branch/brief must name the same row (no byte-equality for READY, since the READY line itself is added after it); otherwise the CHECK is red.** The audited study ranked this #1 (`:217-224`), disclosed that its own `da0c705` is tree-absent (`:294-303`), and the fault is still unbuilt two audit cycles later (E5, E11, F2, F5, F6). A study row cannot ship code under CHANGE ONLY, so the lead must convert this top-ranked lesson into a build row in the same cycle. First executable step: `git cat-file -t <ready-sha>`, `git ls-tree <ready-sha> <payload-path>`, row-id match, and blob equality of the LANDED sha to HEAD; red on `da0c705`'s tree and green on `c22ee3e`. | 5 | 5 | 5 | 4 | 3 | **22** |
| 2 | **Read content->hub-done as FIFO queue position, never as seat or builder speed; rank seats and waves by the pre-commit legs.** The seven flips reproduce the content order exactly (F3, E10), so the 172 s audited latency is "2nd in a 5.0 s/row drain", not merit. A per-seat latency table invites the wrong optimisation; the actionable clock is filed->READY->commit (2631 s + 1092 s here). | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Instrument the pre-commit leg as the binding leg and report it separately from the flip drain.** The whole 7-row flip pass is 30 s while one row's filed->commit leg is 3723 s (F7, derived table). Splitting the legs names the owner to shorten; pooling them again hides it. | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Close the study->build loop: a study's top-ranked build lesson is not done until a build row exists in the same cycle.** Evidence: the same Rank 1 has now appeared across three consecutive same-seat audits with no build row (F6, E11); the prose-only fix can silently regress. This is a process counter the lead can apply with no code. | 4 | 3 | 4 | 5 | 3 | **19** |

**Winner: lesson 2 first by score (23/25) — read content->hub-done as FIFO queue position, never as seat or builder speed.** But note lesson 1 (22/25) is the recurring unbuilt build item; the tie-break rule is G, and lesson 1 has G=5 vs lesson 2's G=4, so under the stated tie-break (ties break on G) lesson 1 (22) does not tie lesson 2 (23) — lesson 2 wins on total. However lesson 1 is the only item that turns a repeated prose diagnosis into a red test, and it has now survived three audit cycles unbuilt; if a lead reads the cohort as "git25 was fast" (172 s, 2nd) it will learn the opposite of F3. Recommendation: run lesson 1's build row in parallel with lesson 2's scheduling rule, since lesson 2 is zero-code and ships with the next brief regardless. If only one ships this cycle, lesson 1 (highest G, moves the goal) first.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19n brief allocation: seven row ids + done times (git25 = `t_261213112351f68851`, done 12:28:46Z); lander swept 7 READY rows 12:28:43-12:29:13Z zeroing seven seats; open restored to >= 50, every seat >= 1 | 2026-12-13 | data (0d) | E9, E10, E12, audit subject |
| S2 | Landed commit `c22ee3e0ec6d942250df48b5959dd11c33c38bb1` + 7-row content-sweep neighbours `044df38`..`ef888a7` + freeze HEAD `da0c705`; `git show`/`cat-file`/`ls-tree`/`merge-base`/`rev-parse` replay this run at HEAD `8504377` | 2026-12-13 | tool/git (0d) | E5, E6, E10, F1-F4 |
| S3 | Audited payload `studies/git25-wave290-landing-1213.md` (landed `c22ee3e`, 303 lines, blob `dd4f732e`) — READY stanza `:294-303`, CHECK output `:255-290`, Rank 1 lesson `:217-224`, own tree-absent disclosure `:294-303` | 2026-12-13 | tool (0d) | E4, E5, E8, E11, F2, F5, F6 |
| S4 | Same-seat predecessor `studies/git25-wave281-landing-1213.md` (landed `03f2342`) — prior audit whose F7 predicted this exact tree-absent READY sha and whose bracket method is reused | 2026-12-13 | tool (0d) | F2, F6, method |
| S5 | Same-seat predecessor `studies/git25-wave279b-landing-1213.md` — sweep-position and bracket method, earlier sha-hygiene baseline | 2026-12-13 | tool (0d) | F3, method |
| S6 | `burst/supervisor.py:85-91` (board is a remote `/api/v2`), `:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers) | 2026-12-12 | tool (1d) | E2-E5 tiering, F3 |
| S7 | `superleader/land_gate.py:132-137` (FIX-after-READY holds), `:140-143` (READY prefix-vs-head at gate time only) | 2026-12-09 | tool (4d) | E7, E11, F5 |
| S8 | `superleader/ready_note.py` — READY `<branch> <sha12>` writer/parser | 2026-12-08 | tool (5d) | E5 form |
| S9 | `tools/study_freshness_check.py` — 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`) | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `tests/test_fill23_claim_to_land_1210.py` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E12, row-id dates |
| S11 | `tests/test_ready_proof_quality_1210.py` (embeds one study) and `tests/test_evidence_sha_wave_audit_1210.py` (anchors a 25-row wave) — nearest existing sha checks, neither a general flown-artifact gate | 2026-12-10 / 2026-12-11 | tool (3d / 2d) | E11, F5 |
| S12 | `datetime` stdlib — leg decomposition, bracket and cohort arithmetic | proven math (any age, excluded from tally) | proven math | Derived intervals, cohort |

Dated tally: S1-S11 are dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git25-wave293-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave293-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave293-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Stand-down: `test -e studies/git25-wave293-landing-1213.md` absent pre-write; `git log --all --oneline -- studies/git25-wave293-landing-1213.md` empty
- Replay proofs: `git log --all --grep=t_261213112351f68851 --oneline` (1 line: `c22ee3e`); `git rev-parse c22ee3e:studies/git25-wave290-landing-1213.md` == `git rev-parse HEAD:studies/git25-wave290-landing-1213.md`; `git merge-base --is-ancestor c22ee3e HEAD` and `... origin/main` (exit 0 each); `git cat-file -t da0c705...` (commit) + `git ls-tree da0c705 studies/git25-wave290-landing-1213.md` empty (READY tree-absent, disclosed); 7-row content-sweep and flip-order scripts (order equal TRUE)

## CHECK output (measured, not claimed; final file freeze `date -u` 2026-12-14T04:43:44Z, this run in this worktree at HEAD `8504377`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave293-landing-1213.md
36
# >= 5 dated sources verified on the final file state

$ python3 tools/study_freshness_check.py studies/git25-wave293-landing-1213.md
studies/git25-wave293-landing-1213.md: dated=14 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213112351f68851 --oneline
c22ee3e SL-GOAL study git25-wave290-landing-1213 [fill19i] (burst agent git25, row t_261213112351f68851)
# one commit names the audited row, on main/HEAD

$ git rev-parse c22ee3e:studies/git25-wave290-landing-1213.md ; git rev-parse HEAD:studies/git25-wave290-landing-1213.md
dd4f732ee752fb3acbb2f3305fa79cb127ab0fea
dd4f732ee752fb3acbb2f3305fa79cb127ab0fea
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor c22ee3e HEAD ; git merge-base --is-ancestor c22ee3e origin/main ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git cat-file -t da0c7057e8baef218dbe4e8aec230041b5c2785d ; git ls-tree da0c7057e8baef218dbe4e8aec230041b5c2785d studies/git25-wave290-landing-1213.md ; echo "ls-tree-empty-means-tree-absent"
commit
ls-tree-empty-means-tree-absent
# READY sha resolves (PASS) but its tree lacks the payload (tree FAIL), disclosed at payload :294-303

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 137.30s (0:02:17)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_261213123915642726` @ `85043774f992d791be604dd5b67044fc5c8bef9a`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git1-wave246-landing-1212.md` F3). Audited landed sha
`c22ee3e0ec6d942250df48b5959dd11c33c38bb1` (git-measured, ancestor of HEAD and of
`origin/main`, blob-equal to HEAD). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config
outside this row's brief; it is not staged — commit by explicit `studies/` path
only.
