# git1 wave292c landing 1213: auditing seat git1's own fill19m-replacement row `t_26121311465227bac7` — SL-E E-c6 finish-line endpoint (verification-landing.md), filed 11:46:52Z, READY sha `9260857` (freeze HEAD, a "Feed: 4 planned briefs filed" commit @ 11:47:02Z, tree-absent for the payload), landed commit `2181359` @ 12:11:59Z, hub done 12:14:33Z — READY->LANDED bracket [154, 1661]s, first-try on main (one commit, no FIX), pin `tests/audit/test_verification_landing_c06.py` 5/5 green, suite 5094 passed / 4 skipped / 312 xfailed

Study date: 2026-12-13

Seat: git1 · This (fill19m, cycle292c) row: `t_26121312162380d177` · Slug: `git1-wave292c-landing-1213` · File: `studies/git1-wave292c-landing-1213.md` · Audited (just-landed) row: `t_26121311465227bac7` (SL-E E-c6, finish-line endpoint rule 14 in `skills/superleader/references/verification-landing.md`; filed 2026-12-13T11:46:52Z by row-id decode; flipped done by the 12:14Z lander sweep that zeroed three seats; leader brief: git1 row done 12:14:33Z) · Landed commit in clone: `2181359c3d56fe01c54b16de3b026bb1c6045020` (git-measured this run; ancestor of HEAD and of `origin/main`; blob `0fa1daa8` equals HEAD's blob for `skills/superleader/references/verification-landing.md`).

FILES: studies/git1-wave292c-landing-1213.md (new — this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git1-wave292c-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git1-wave292c-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The audited payload
`skills/superleader/references/verification-landing.md` (blob `0fa1daa8`, landed
as `2181359`) is the landed work being audited, not a collision. The
pre-existing harness `opencode.json` modification was present before this row's
first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2),
the same absence recorded in-tree at `studies/git25-wave281-landing-1213.md:19-26`
and `studies/git30-wave269-landing-1213.md:21-26`. Per that precedent the note
ships inside the deliverable and the operative checks are the brief CHECK, the
freshness tool and the full suite; no claim is made that the named door test
passes.

- **ASKS:** One new file `studies/git1-wave292c-landing-1213.md` auditing seat
  git1's just-landed row `t_26121311465227bac7` (SL-E E-c6, finish-line
  endpoint rule 14 in `skills/superleader/references/verification-landing.md`;
  landed on main as `2181359` @ 12:11:59Z, flipped done by the 12:14Z lander
  sweep that zeroed three seats): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources
  + a ranked fleet lesson (first = do first). Done-when: stand-down measured;
  evidence table with row ids + timestamps + LANDED sha; only this file added;
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/A/D/NIC/P), the
  freeze-times "never pooled" block, blob-equality proof, sweep-position
  pricing and the scored ranked lessons come from the same-seat/sibling
  predecessors `studies/git25-wave281-landing-1213.md` (2026-12-13, the audited
  payload's in-prose sha check), `studies/git30-wave269-landing-1213.md`
  (2026-12-13, bracket discipline) and `studies/git1-wave269-landing-1213.md`
  (2026-12-13, READY-point vs bracket). Gaps only this file fills, each measured
  this run against those predecessors' open legs:
  (1) this allocation relays **no** interior leg seconds for git1 — no
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second and no exact
  hub-side LANDED sha — because the board is a remote `/api/v2`
  (`burst/supervisor.py:80-91`) and `notes_of` drops the event `at`
  (`:102-106`), so hub-done is a **window** [12:14:22, 12:14:33]Z for the
  three-seat sweep (B) and every interior leg stays NIC (ordering only), never
  invented;
  (2) the READY sha `9260857` is a **Feed** commit ("Feed: 4 planned briefs
  filed as board rows, 2 dropped") 10 s after filing, not a builder tip — a new
  instance of the freeze-HEAD pattern where the freeze HEAD is a feed commit
  whose tree carries the OLD blob `5899fa7`, not the payload blob `0fa1daa`
  (E5, E6);
  (3) the row is **doc-only** — the payload is a STUDY-note renewal in an HTML
  comment plus a rewording of rule 14's command — yet it traverses the same
  build/test/land pipeline and lands 3rd of 3 in a 36 s content-sweep, so the
  lander does not distinguish doc from code (E10);
  (4) the pin test `tests/audit/test_verification_landing_c06.py` (5 tests) is
  the SEEN proof and the landed file's STUDY note records the suite counts
  (5094 passed, 4 skipped, 312 xfailed), because hub note seconds are dropped
  (E7, E8).
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main`; committer
  2026-12-13T23:09:01-0500 = 2026-12-14T04:09:01Z; wall freeze by `date -u` see §CHECK). Git (tier M): audited-row landed commit `2181359` (author == committer B4L Fleet, 2026-12-13T07:11:59-0500 = 12:11:59Z; parent `2d18ef654d0aa3c601f01be95c4c6c7d3f226bcd` = git4's I-s03 row landed 12:11:31Z; 1 file +42/-33, `skills/superleader/references/verification-landing.md`; blob `0fa1daa8` equals HEAD's blob for that path; ancestor of HEAD and of `origin/main`; exactly one commit in `--all` names the subject row id). Freeze HEAD `9260857` (M): commit @ 2026-12-13T06:47:02-0500 = 11:47:02Z, message "Feed: 4 planned briefs filed as board rows, 2 dropped", ancestor of `2181359`, tree carries the OLD blob `5899fa7` for the payload path (tree-absent for the new bytes). Brief relays (tier B): subject done 12:14:33Z; three-seat sweep dones 12:14:22Z (git11), 12:14:28Z (git4), 12:14:33Z (git1); lander swept READY rows 12:14Z zeroing three seats. In-blob (tier A/P, text inside the landed blob `0fa1daa8`): STUDY note records HEAD `9260857`, pin green (5 passed in 0.06 s), full suite green (5094 passed, 4 skipped, 312 xfailed in 94.06 s), red-proof mutations (a)-(e) each 1 red of 5. Row-id decode (tier D): subject `t_26121311465227bac7` -> 11:46:52Z; this row `t_26121312162380d177` -> 12:16:23Z. Intervals derived with stdlib `datetime`.
- **PLAN:** (1) stand-down check (above); (2) replay the audited-row commit and the three-commit sweep (resolve, parent chain, diff, blob equality, single-commit negative for FIX, READY-sha resolve+tree+ancestry); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price sweep position (3 commits in 36 s, 3 flips in 11 s) and the freeze-HEAD-as-feed-commit finding; (5) score the ranked fleet lessons (G/M/D/C/N /25); (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit `studies/` path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED as a labelled bracket split into its two legs; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git1's just-landed row `t_26121311465227bac7` — the SL-E E-c6 row whose deliverable was the renewal of the STUDY note in `skills/superleader/references/verification-landing.md` (rule 14, finish-line endpoint) delivered on main as `2181359` @ 12:11:59Z — was flipped done by the 12:14Z lander sweep, one of three seats it zeroed (dones 12:14:22Z git11 / 12:14:28Z git4 / 12:14:33Z git1). What is its note chain, its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander and the flown study?

Answer: The landed change is stable on the landed line (squash `2181359`, ancestor of HEAD and of `origin/main`, blob `0fa1daa8` equal to HEAD's). READY->hub-done is **not a point value**: the board is remote and `at` is dropped, so the allocation quotes no READY second and no exact hub-done second beyond the 12:14Z sweep window; bound honestly, real READY lies in (11:46:52, 12:11:59] (filed -> content-commit) and hub-done in the [12:14:22, 12:14:33]Z three-seat window, giving READY->hub-done in **[154, 1661]s**, split into a pre-commit/queue leg [0, 1507]s (filed->commit) and a flip-drain leg [154, 234]s (content-commit->hub-done) with different owners. First-try is a bounded negative at row level: exactly one commit in `--all` names the row, no FIX note in the chain — consistent with `superleader/land_gate.py:132-137`. The row landed **3rd of 3** in one 36-second content-sweep (12:11:23-12:11:59Z) and 3rd of 3 in an 11-second hub-flip window (12:14:22-12:14:33Z); its within-sweep offset (36 s from the sweep's first squash) is a lander pass offset, not a seat or builder speed. The cycle's fleet lesson: the flown study's in-prose sha check is *absent* here (this payload is a doc renewal, not a landing study), yet the READY sha `9260857` is itself a new instance of the freeze-HEAD pattern — a Feed commit 10 s after filing carrying the OLD blob — so the durable red test (resolve+tree+row) is still unbuilt after another measured wave.

## Freeze times (stated once, never pooled)

- Subject (audited) row filed: 2026-12-13T11:46:52Z (D, row-id decode `t_26121311465227bac7`)
- Claim / BURST-404: no seconds quoted for this row (B/NIC; the hub is a remote `/api/v2` `burst/supervisor.py:80-91` and `notes_of` drops the event `at` `:102-106`) — ordering only
- BRIEF-MIRROR / AGENT-PULSE: no seconds quoted (B/NIC, ordering only)
- SEEN note (pytest line): no seconds quoted (B/NIC); in-blob evidence (tier A/P) — pin `tests/audit/test_verification_landing_c06.py` 5 passed in 0.06 s and full suite 5094 passed, 4 skipped, 312 xfailed in 94.06 s (landed STUDY note) — proves the SEEN gate was met before READY; code form `burst/supervisor.py:537-538`
- READY note at/by/sha (tier P/A, landed STUDY note "HEAD 9260857"): branch `burst/t_26121311465227bac7` @ `9260857e7cb5186819d757aec254ebc22317f482` (verified M this run): resolves as a commit @ 2026-12-13T11:47:02Z, message "Feed: 4 planned briefs filed as board rows, 2 dropped", ancestor of `2181359`, but `git rev-parse 9260857:skills/superleader/references/verification-landing.md` = `5899fa78` (OLD blob) while the landed blob is `0fa1daa8` — `git ls-tree` carries the path but with the prior bytes, so the payload's tree check FAILS (freeze-HEAD pattern); the landed STUDY note names this sha as the freeze HEAD. No READY second or `by` is quoted, so the content-commit `2181359` (12:11:59Z) is the upper bound for READY.
- In-blob STUDY note of the landed file: freeze HEAD `9260857`, pin 5/5, suite 5094/4/312, red-proof mutations (a)-(e) each 1 red of 5, all restored byte-identical (tier A, text inside blob `0fa1daa8`)
- Landed commit `2181359`: 2026-12-13T12:11:59Z (M, committer 2026-12-13T07:11:59-0500, parent `2d18ef6`)
- Subject hub LANDED / `done_at`: 2026-12-13T12:14:33Z (B)
- Lander sweep (content commits): git11 `a36280c` 12:11:23Z -> git4 `2d18ef6` 12:11:31Z -> git1 `2181359` 12:11:59Z (3 commits, 36 s) (M)
- Lander sweep (hub flips): git11 12:14:22Z -> git4 12:14:28Z -> git1 12:14:33Z (3 flips, 11 s) (B)
- This (fill19m) row filed: 2026-12-13T12:16:23Z (D, row-id decode `t_26121312162380d177`)
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a` (== `origin/main`; committer 2026-12-13T23:09:01-0500); wall freeze by `date -u` see §CHECK output

## Evidence table — audited row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** = in-artefact text (instant/sha as its author states); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled; **P** = quoted by a landed file in this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (row-id encoded) | 2026-12-13T11:46:52Z | D | The row existed by this instant | When git1 claimed it; the claim/`at` itself |
| E2 | Claim / BURST-404 | no seconds quoted for this row (hub remote, `burst/supervisor.py:80-91`; `notes_of` drops `at` `:102-106`) | B/NIC | Ordering only (chain form named in the common-audit spec) | The claim instant; any BURST-404 leg second |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds quoted; in-blob (A) pin 5/5 + suite 5094/4/312 | B/NIC + A | Code form `burst/supervisor.py:537-538` posts SEEN immediately before READY on green; the landed STUDY note proves the SEEN gate was met (pin green, suite green) before READY | The pytest tail text or duration (hub note seconds are dropped in-tree, `burst/supervisor.py:102-106`) |
| E5 | READY note at/by/sha (freeze HEAD) | branch `burst/t_26121311465227bac7` @ `9260857e7cb5186819d757aec254ebc22317f482` (verified M): resolves as a commit @ 11:47:02Z, ancestor of `2181359`, but `git rev-parse 9260857:skills/superleader/references/verification-landing.md` = `5899fa78` (OLD blob) while the landed blob is `0fa1daa8` — tree-absent for the payload; the landed STUDY note names this sha as the freeze HEAD ("HEAD 9260857") | P + A + M | The row was READY naming a sha that resolves and is an ancestor of the landed commit; the freeze HEAD is a Feed commit 10 s after filing; the payload states rather than hides the freeze-HEAD pattern | That `9260857` is the true READY *instant* — it is the freeze HEAD (11:47:02Z), not a READY second; and its tree does not carry the payload bytes, so builder-tip equivalence for THIS artifact stays open (resolve: PASS, tree: FAIL, row: this row PASS because the note names the audited row) |
| E6 | READY sha as a Feed commit | `9260857` message "Feed: 4 planned briefs filed as board rows, 2 dropped", committer 11:47:02Z | M | A new instance of the freeze-HEAD pattern: the freeze HEAD is a feed commit, not a builder tip; the builder froze 10 s after filing on top of a feed commit | Whether the feed commit's content (4 briefs filed) influenced the build; the builder's actual base at push time was `2d18ef6` (12:11:31Z) |
| E7 | In-blob STUDY note (SEEN proof) | landed blob `0fa1daa8`: pin 5 passed in 0.06 s; full suite 5094 passed, 4 skipped, 312 xfailed in 94.06 s; red-proof mutations (a)-(e) each 1 red of 5, restored byte-identical | A | The SEEN gate (pin + suite) was green before READY; the red-proof demonstrates the pin bites on each DONE WHEN guarantee | The exact SEEN second; the mutation proof is in-blob text, not a CI artifact |
| E8 | First-try / FIX rounds | `git log --all --grep=t_26121311465227bac7` = exactly 1 commit (`2181359` on main/HEAD); no FIX note in the chain; in-blob STUDY note names no FIX round | M + B negative + A negative | Bounded negative at row level on main: landed first-try, consistent with `superleader/land_gate.py:132-137` holding on a post-READY FIX | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible in this clone |
| E9 | Landed commit = content-on-main (this row) | `2181359c3d56fe01c54b16de3b026bb1c6045020` @ 12:11:59Z, parent `2d18ef6`, 1 file +42/-33 `skills/superleader/references/verification-landing.md`, blob `0fa1daa8`, ancestor of HEAD and of `origin/main`, PASS-EQUIV (blob == HEAD blob) | M | The content HEAD/`origin/main` carry for this row; the audited deliverable landed on main | The hub flip second; the builder's pre-squash bytes (the pushed READY sha is the freeze HEAD `9260857`, tree-absent, E5) |
| E10 | Content-sweep & clock separation | 3 commits in 36 s (12:11:23Z git11 `a36280c` -> 12:11:31Z git4 `2d18ef6` -> 12:11:59Z git1 `2181359`); hub flips for the three in 11 s (12:14:22Z git11 -> 12:14:28Z git4 -> 12:14:33Z git1) | M + B | One lander pass landed three payloads in 36 s, then a separate hub-flip window 11 s for the same three seats — content and flip are two clocks; within-sweep offset is pass order | The hub-flip order for seats other than the three (only these three are in scope); any per-seat speed (offset is pass order, not merit) |
| E11 | Hub LANDED flip (`done_at`) | boundable to the three-seat window 2026-12-13T12:14:22Z - 12:14:33Z (B); this seat 12:14:33Z; exact second B-tier | B | The flip instant lies in that window; content-commit->flip is [154, 234]s (D) | The flip second's precision; the sha the LANDED note quotes (allocation quotes none for git1) |
| E12 | Doc-only payload | The diff is +42/-33 in `skills/superleader/references/verification-landing.md`: a renewed STUDY note (HTML comment) plus a rewording of rule 14's command and its checklist line; no code, no studies file, no test file | M | The row is a doc-only STUDY-note renewal, yet it traverses the full pipeline (build, pin 5/5, suite 5094/4/312, land) and lands in the same sweep as code rows | Whether the lander or the builder treated it differently (measured: same sweep, same gates) |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> freeze (READY sha) | 11:46:52Z -> 11:47:02Z | **10** |
| freeze (READY sha) -> content-commit | 11:47:02Z -> 12:11:59Z | **1497** (24m57s) |
| filed -> content-commit (queue/push leg) | 11:46:52Z -> 12:11:59Z | **1507** (25m07s) |
| content-sweep: git11 commit -> git1 commit | 12:11:23Z -> 12:11:59Z | **36** (position 3 of 3) |
| content-commit -> hub-done (flip-drain leg) | 12:11:59Z -> 12:14:33Z | **154** (2m34s) |
| freeze (READY sha) -> hub-done (proxy) | 11:47:02Z -> 12:14:33Z | **1651** (27m31s) |
| READY -> hub-done (honest bracket) | READY in (11:46:52, 12:11:59] -> 12:14:33Z | **[154, 1661]** |
| READY -> content-commit (bracket) | READY in (11:46:52, 12:11:59] -> 12:11:59Z | **[0, 1507]** |
| filed -> hub-done (total, honest) | 11:46:52Z -> 12:14:33Z | **1661** (27m41s) |
| content-sweep: git11 flip -> git1 flip | 12:14:22Z -> 12:14:33Z | **11** (position 3 of 3) |
| hub-done -> this row filing | 12:14:33Z -> 12:16:23Z | **110** (1m50s) |
| filed -> this row filing | 11:46:52Z -> 12:16:23Z | **1163** (19m31s) |

filed->commit is 1507 / 1661 = 90.7% of filed->LANDED; commit->flip is 154 / 1661 = 9.3%.
READY is unquoted, so the 1661 s cannot be split into claim/mirror/SEEN/READY legs; the
only honest decomposition is the two measured halves above, never pooled into one
"READY-to-LANDED wait". The freeze HEAD (READY sha `9260857`) sits 10 s after filing
and 1497 s before the landed commit; if it were the READY freeze the bracket would
collapse to 1497 s -> 154 s, but a freeze HEAD is not a READY note and is not
asserted as one.

## Findings

- **F1 (PASS-EQUIV):** `git rev-parse 2181359:skills/superleader/references/verification-landing.md` == `git rev-parse HEAD:skills/superleader/references/verification-landing.md` == `0fa1daa8ba53e9156c6b520b822e1dcea41c785b`; `git merge-base --is-ancestor 2181359 HEAD` and `... origin/main` both exit 0. The audited deliverable is byte-stable on the landed line.
- **F2 (two clocks):** hub-done for the audited row is a **window**, not a second — the board is remote and `at` is dropped (`burst/supervisor.py:80-91`, `:102-106`). Any "READY-to-LANDED" quoted as a point for this row would be invented.
- **F3 (sweep ≠ flip timing):** the three payloads landed as *content* in 36 s (12:11:23-12:11:59Z); their hub flips came in a separate 11 s window (12:14:22-12:14:33Z). Content time and flip time are reported separately and never pooled.
- **F4 (freeze-HEAD as a Feed commit):** the READY sha `9260857` resolves (commit @ 11:47:02Z) and is an ancestor of `2181359`, but its tree carries the OLD blob `5899fa7` for the payload path, not the landed `0fa1daa` (resolve: PASS, tree: FAIL, row: this row PASS because the landed STUDY note names the audited row). The freeze HEAD is a Feed commit ("Feed: 4 planned briefs filed as board rows, 2 dropped"), 10 s after filing — a new instance of the freeze-HEAD pattern where the freeze HEAD is not a builder tip. This is the same shape as prior waves' `54a9644` / `4f2bf92` / `2574ac4`, but on a doc-only row.
- **F5 (first-try):** exactly one commit in `--all` names the audited row (`2181359`); no FIX in the chain — a row-level first-try on main.
- **F6 (no durable gate):** `superleader/land_gate.py:140-143` checks only that the READY sha is a prefix of the branch head at gate time (and the lander does not pin the sha at all — `landing_process.py:741-749`); `ready_note.py:48-65` is the writer/parser; no test scans a flown artifact's READY/LANDED stanza for resolve+tree+row. The freeze-HEAD instance of F4 can silently recur because nothing tests it.
- **F7 (doc-only, same pipeline):** the payload is a STUDY-note renewal (+42/-33 in an HTML comment) plus a rewording of rule 14's command; no code, no studies file, no test file. Yet it traverses build (pin 5/5), suite (5094/4/312), and land in the same sweep as code rows, so the pipeline does not distinguish doc from code (E12).
- **F8 (SEEN proof in-blob):** the landed STUDY note records pin green (5 passed in 0.06 s) and full suite green (5094 passed, 4 skipped, 312 xfailed in 94.06 s) plus red-proof mutations (a)-(e) each 1 red of 5, restored byte-identical — the in-blob evidence substitutes for the dropped hub SEEN note seconds (E7).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — turn the recurring freeze-HEAD READY sha into a durable red test and extend it to every flown artifact's OWN READY sha: the landing-study CHECK must resolve every sha it names (LANDED included) and verify the READY sha's tree carries the payload path and names the same row, byte-equal to HEAD, else the CHECK is red.** This wave adds a new instance — `9260857`, a Feed commit 10 s after filing carrying the OLD blob `5899fa7` on a *doc-only* row (E5, E6, F4) — to the existing list (`54a9644`, `4f2bf92`, `2574ac4`, 0 of 20 honest on wave249). The fault is demonstrated again and still left in prose; a fault demonstrated twice gets a test (S07). First executable step: in this deliverable's CHECK, `git cat-file -t` on the LANDED sha and `git rev-parse <ready-sha>:<payload-path>`; assert resolve+tree+row-match+blob-equal; red on `9260857`'s tree (blob `5899fa7` ≠ `0fa1daa`), green on `2181359`/`0fa1daa`. | 5 | 5 | 5 | 4 | 4 | **23** |
| 2 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY or the flip second is unquoted.** Here queue/push = [0, 1507]s and flip-drain = [154, 234]s with the hub-done only a window (E11, F2); pooling the two hides which owner — queue before the commit, flip drain after — a wave must shorten. The 36 s content-sweep already drains the flip leg well; the wide, unquoted pre-commit leg is where the opaque 25 min sits. | 4 | 5 | 5 | 5 | 3 | **22** |
| 3 | **State content-sweep position and the span difference before any per-seat lag comparison, and keep the two clocks named.** Audited row is 3rd of 3, +36 s in a 36 s sweep (E10); the hub-flip window is a separate 11 s. A seat's seconds-level offset in a sweep is a pass order, not a speed, until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **When a rule's wording is already landed, renew the STUDY note and re-prove the pin bites on mutations rather than re-applying the patch.** This row renewed the in-comment STUDY note and re-proved red on five mutations (drop the trigger clause, blank line between marker and rule, checklist losing "unseen weeks", endpoint wording in the situation, a second rule 15) then restored byte-identical, instead of re-applying a patch that would duplicate the marker/rule (E7, E8, E12). The pin (`tests/audit/test_verification_landing_c06.py`, 5 tests) is the durable artifact; the note is the per-row evidence. | 3 | 4 | 5 | 5 | 5 | **22** |

**Winner: lesson 1 first — make the resolve+tree+row validation durable and cover the artifact's own READY sha.** This wave the freeze-HEAD pattern recurred on a *doc-only* row whose freeze HEAD is a Feed commit (F4), which is exactly the moment to freeze the check as a red test before the next refactor drops it back to an unresolvable/other-row sha. Relaying more shas and splitting the legs (lessons 2-3) cannot make a sha falsifiable in CI; only the test does. Lesson 4 is zero-code and should ship with the next brief regardless.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19m brief allocation: git1's just-landed row is the E-c6 row `t_26121311465227bac7` done 12:14:33Z; lander swept 12:14Z zeroing three seats (dones 12:14:22Z git11 / 12:14:28Z git4 / 12:14:33Z git1); steady state 19 BURST-404 mirror-pending, 25 todo backlog; git8 SL-PLAN landed 08:58:52Z | 2026-12-13 | data (0d) | E9, E10, E11, subject selection |
| S2 | Landed commit `2181359c3d56fe01c54b16de3b026bb1c6045020` + sweep neighbours `a36280c` (git11) and `2d18ef6` (git4) + freeze HEAD `9260857`; `git show`/`cat-file`/`ls-tree`/`merge-base`/`rev-parse` replay this run at HEAD `8504377` | 2026-12-13 | tool/git (0d) | E5, E6, E9, E10, E11, F1, F4, F5 |
| S3 | Audited payload `skills/superleader/references/verification-landing.md` (landed `2181359`, blob `0fa1daa8`, +42/-33) — the E-c6 reference itself, incl. the renewed STUDY note naming freeze HEAD `9260857`, pin 5/5, suite 5094/4/312, and red-proof mutations (a)-(e) | 2026-12-13 | tool (0d) | E5, E7, E8, E12, F4, F7, F8, lessons 1/4 |
| S4 | Sibling `studies/git25-wave281-landing-1213.md` (fill19e, landed `e1eb1a5`) — the in-prose sha-check precedent and bracket/sweep method | 2026-12-13 | tool (0d) | E5, F4, F6, lessons 1-3 |
| S5 | Sibling `studies/git30-wave269-landing-1213.md` (fill19b, landed `5335e88`) — bracket discipline and unresolvable-sha pattern | 2026-12-13 | tool (0d) | F2, F3, lessons 2-3 |
| S6 | Sibling `studies/git1-wave269-landing-1213.md` — same seat, prior wave, READY-point vs bracket discipline | 2026-12-13 | tool (0d) | F2, lesson 2 |
| S7 | `burst/supervisor.py:80-91` (board is a remote `/api/v2`), `:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F2, F6 |
| S8 | `superleader/land_gate.py:84-85`,`:110-143` (`decide`/`_prefix_ok`: FIX-after-READY holds, READY prefix-vs-head); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, F6, lesson 1 |
| S9 | `superleader/ready_note.py:48-65` (READY `<branch> <sha12>` writer + parser); last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form, F6, lesson 1 |
| S10 | `superleader/landing_process.py:736-749` (lander does not pin the READY sha; tests re-check merged content) — last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, F6 |
| S11 | `tests/audit/test_verification_landing_c06.py` (5 tests, pin for rule 14 shape/keyword) + `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id first-12-digits YYMMDDHHMMSS UTC filing decode); last commits 2026-12-10 / 2026-12-11 | 2026-12-11 | method (2d) | E1, E7, E8, E12, derived intervals |
| S12 | `tools/study_freshness_check.py` — 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`, :30); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S13 | `datetime` stdlib — leg decomposition, bracket and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S12 = 12 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08); S13 is proven math, named and excluded per the brief.

## FILES

studies/git1-wave292c-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave292c-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git1-wave292c-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121311465227bac7 --oneline` (1 line: `2181359` on main/HEAD); `git rev-parse 2181359:skills/superleader/references/verification-landing.md` == `git rev-parse HEAD:skills/superleader/references/verification-landing.md` (both `0fa1daa8...`); `git merge-base --is-ancestor 2181359 HEAD` and `... origin/main` (exit 0 each); `git cat-file -t 9260857e7cb5186819d757aec254ebc22317f482` (exit 0) + `git rev-parse 9260857:skills/superleader/references/verification-landing.md` (blob `5899fa78`, OLD — tree-absent for payload); `python3 -m pytest tests/audit/test_verification_landing_c06.py -q` (5 passed)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-14T04:33:04Z, this run in this worktree at HEAD `8504377`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-wave292c-landing-1213.md
32
# >= 5 dated sources verified on the final file state

$ python3 tools/study_freshness_check.py studies/git1-wave292c-landing-1213.md
studies/git1-wave292c-landing-1213.md: dated=22 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_26121311465227bac7 --oneline
2181359 SL-E E-c6: a finish line ends at passing checks and a measured gain (burst agent git1, row t_26121311465227bac7)
# one commit names the audited row, on main/HEAD

$ git rev-parse 2181359:skills/superleader/references/verification-landing.md ; git rev-parse HEAD:skills/superleader/references/verification-landing.md
0fa1daa8ba53e9156c6b520b822e1dcea41c785b
0fa1daa8ba53e9156c6b520b822e1dcea41c785b
# PASS-EQUIV: landed blob == HEAD blob

$ git merge-base --is-ancestor 2181359 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ git cat-file -t 9260857e7cb5186819d757aec254ebc22317f482 ; echo exit=$?
exit=0
# READY sha resolves (commit)

$ git rev-parse 9260857e7cb5186819d757aec254ebc22317f482:skills/superleader/references/verification-landing.md
5899fa787dcb8218a5d05abfbfe4c5ab605e4b12
# READY sha tree carries OLD blob (tree-absent for payload), freeze-HEAD pattern

$ python3 -m pytest tests/audit/test_verification_landing_c06.py -q
.....                                                                    [100%]
5 passed in 0.06s
# pin green

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 175.63s
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121312162380d177` @ `85043774f992d791be604dd5b67044fc5c8bef9a`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git1-wave246-landing-1212.md` F3). Audited landed sha
`2181359c3d56fe01c54b16de3b026bb1c6045020` (git-measured, ancestor of HEAD and
of `origin/main`, blob-equal to HEAD). The pre-existing `opencode.json`
modification (present before this row's first edit) is harness-written
environment config outside this row's brief; it is not staged — commit by
explicit `studies/` path only.

## FILES

studies/git1-wave292c-landing-1213.md (new — this file only)
