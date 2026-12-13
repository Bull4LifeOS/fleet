# git25 wave281 landing 1213: auditing seat git25's own fill19d row `t_2612130919220e2cde` — filed 09:19:22Z, READY sha `54a9644` @ 09:31:32Z (freeze HEAD, tree-absent for the payload, disclosed in the payload's own READY stanza), content-on-main commit `e1eb1a5` 09:41:09Z, hub-done only boundable to the brief's [09:43:00, 09:44:59]Z sweep window (exact second NIC — hub is a remote `/api/v2`, `burst/supervisor.py:85-91`), so READY→hub-done [111, 1537]s and content-commit→hub-done [111, 230]s — position 12 of 16 in a 43-second content-sweep (09:40:36-09:41:19Z), 1 commit names the row (first-try), LANDED sha `e1eb1a5` blob-equal HEAD (`b960b47b`); the flown payload's in-prose sha check PASSES for its subject (`3c74b3f` resolves, tree carries wave269, names the fill19b row) yet there is still no durable resolve+tree+row test and its own READY sha is a tree-absent freeze HEAD

Study date: 2026-12-13

Seat: git25 · This (fill19e, cycle281) row: `t_2612130954228b470c` · Slug: `git25-wave281-landing-1213` · File: `studies/git25-wave281-landing-1213.md` · Audited (just-landed) row: `t_2612130919220e2cde` (SL-GOAL fill19d, cycle279 replacement; filed 2026-12-13T09:19:22Z by row-id decode; its payload is `studies/git25-wave279b-landing-1213.md`; flipped done by the 09:43-09:44Z hub wave that zeroed sixteen seats per this row's brief allocation) · Landed commit in clone: `e1eb1a5c7eee3dd692baf4ab525b95ea1de8e466` (git-measured this run; ancestor of HEAD and of `origin/main`; blob `b960b47be53cb1dd42a90b8eef46b60d7d2db42f` equals HEAD's blob for `studies/git25-wave279b-landing-1213.md`).

FILES: studies/git25-wave281-landing-1213.md (new — this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git25-wave281-landing-1213.md` -> absent before this write (exit 1);
`git log --all --oneline -- studies/git25-wave281-landing-1213.md` -> 0 lines.
No row landed this slug first, so this file is written. The audited payload
`studies/git25-wave279b-landing-1213.md` (blob `b960b47b`) is the landed work
being audited, not a collision. The pre-existing harness `opencode.json`
modification was present before this row's first edit; it is outside this row's
brief and is not staged in this row's commit.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit names `tools/test_study_door.py` as this note's check; measured this run
(2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence
recorded in-tree at `studies/git25-wave279b-landing-1213.md:19-28` and
`studies/git1-wave246-landing-1212.md:17`. Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git25-wave281-landing-1213.md` auditing seat
  git25's just-landed row `t_2612130919220e2cde` (its payload
  `studies/git25-wave279b-landing-1213.md` delivered on main as `e1eb1a5` @
  09:41:09Z, then flipped done by the 09:43-09:44Z wave that zeroed sixteen
  seats; leader probe 09:48Z OPEN=0 each, open total 26): its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs
  FIX-rounds, then >=5 dated sources + a ranked fleet lesson (first = do first).
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha; only this file added; brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/A/D/NIC/P), the
  freeze-times "never pooled" block, blob-equality proof, sweep-position pricing
  and the scored ranked lessons come from the same-seat predecessors
  `studies/git25-wave279b-landing-1213.md` (2026-12-13, the audited payload),
  `studies/git25-wave269-landing-1213.md` (2026-12-13) and
  `studies/git25-wave266b-landing-1212.md`. Gaps only this file fills, each
  measured this run against those predecessors' open legs:
  (1) this allocation relays **no** interior leg seconds for git25 — no
  claim/BURST-404, BRIEF-MIRROR/AGENT-PULSE, SEEN or READY second and no exact
  hub-done second — because the board is a remote `/api/v2`
  (`burst/supervisor.py:85-91`) and `notes_of` drops the event `at`
  (`:102-106`), so hub-done is a **window** [09:43:00, 09:44:59]s (B) and every
  interior leg stays NIC (ordering only), never invented;
  (2) the audited payload **performed** the sha-hygiene check *in prose* for its
  own subject — `3c74b3f` re-resolves and, unlike wave269's `a987ceb`, carries
  the wave269 path and names the fill19b row (E6) — a one-cycle improvement that
  is nonetheless **not** a durable test and does not cover the READY sha the
  artifact itself sits on, which is still the freeze-HEAD `54a9644` whose tree
  lacks the payload (E5);
  (3) the audited row is **position 12 of 16** inside a single 43-second
  content-sweep (09:40:36-09:41:19Z), sixteen squashes, then a separate
  09:43-09:44Z hub-flip window for the same sixteen seats — content and flip are
  two clocks and are never pooled here;
  (4) the shipped artifact is itself a process signal: it independently ranked a
  five-cycle-old READY-sha red-test lesson first, yet flew with its own READY sha
  still a tree-absent freeze HEAD — the highest-order lesson is about that.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main`; committer
  2026-12-13T09:55:43Z). Git (tier M): audited-row landed commit `e1eb1a5`
  (author == committer B4L Fleet, 2026-12-13T04:41:09-05:00 = 09:41:09Z; parent
  `6bbf0f9264342b539b34389eb0a6fbbc3c6e2b02`; 1 file +367,
  `studies/git25-wave279b-landing-1213.md`; blob `b960b47b`); freeze HEAD
  `54a9644` @ 09:31:32Z, ancestor of `e1eb1a5`, tree Does-Not-Contain the payload;
  subject-landed-sha `3c74b3f` @ 09:11:25Z, tree Carries
  `studies/git25-wave269-landing-1213.md` (blob `5521c93f`), ancestor of HEAD and
  of `origin/main`; `git log --all --grep=t_2612130919220e2cde` = exactly 1 commit
  (`e1eb1a5`); content-sweep = 16 contiguous squashes 09:40:36-09:41:19Z (43 s).
  Brief relays (tier B): audited row done by the 09:43-09:44Z hub wave (16 seats);
  leader probe 09:48Z OPEN=0 each, open total 26. In-payload (tier P): READY
  stanza `studies/git25-wave279b-landing-1213.md:352-363` names branch
  `burst/t_2612130919220e2cde` @ `54a964446865cf0a7ba4823a8cdfa460013de2ac`
  "HEAD at this row's freeze" and a subject-landed-sha line naming `3c74b3f`.
  Row-id decode (tier D): this row `t_2612130954228b470c` -> 09:54:22Z.
  Intervals derived with stdlib `datetime`; no number is invented.
- **PLAN:** (1) stand-down check (above);
  (2) replay the audited-row commit and the sixteen-commit sweep (show,
  cat-file type, ls-tree, merge-base ancestry, blob-equality, single-commit
  negative for FIX, READY-sha resolve+tree+ancestry, subject-landed-sha
  resolve+tree+row);
  (3) decode all row ids and compute every leg with stdlib `datetime`, bounding
  READY->hub-done rather than quoting a false point;
  (4) price content-sweep position (16 squashes/43 s, subject 12th) against the
  hub-flip window (16 flips/09:43-09:44Z), keeping the two clocks separate;
  (5) score the ranked fleet lessons (G/M/D/C/N /25);
  (6) run the brief CHECK, the freshness tool and the full suite;
  (7) commit only this file by explicit `studies/` path.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with
  READY->hub-done a labelled two-leg bracket; ranked conclusion first = do first;
  only this file added; full suite green.

## Question

Seat git25's just-landed row `t_2612130919220e2cde` — the SL-GOAL fill19d row
whose deliverable was `studies/git25-wave279b-landing-1213.md` (delivered on main
as `e1eb1a5` @ 09:41:09Z) — was flipped done by the 09:43-09:44Z hub wave, one of
sixteen seats it zeroed (leader probe 09:48Z OPEN=0 each, open total 26). What is
its note chain, its READY->LANDED latency, was it first-try or a FIX round, and
what does the cycle say about the lander and the flown study?

Answer: The landed study is stable on the landed line (squash `e1eb1a5`, ancestor
of HEAD and of `origin/main`, blob-equal `b960b47b`). READY->hub-done is **not a
point value**: the board is remote and `notes_of` drops the `at` second, so the
allocation quotes no READY second and no exact hub-done second; bound honestly,
real READY lies in [09:19:22, 09:41:09) (filed -> content-commit) and hub-done in
the [09:43:00, 09:44:59]Z sweep window, giving READY->hub-done in **[111, 1537]s**,
split into a pre-commit/queue leg [0, 1307]s (filed->commit) and a flip-drain leg
[111, 230]s (content-commit->hub-done) with different owners. First-try is a
bounded negative at row level: exactly one commit in `--all` names the row, no FIX
note in the chain — consistent with `superleader/land_gate.py:132-137`. The row
landed **12th of 16** in one 43-second content-sweep; its within-sweep offset
(33 s from the sweep's first squash) is a lander pass offset, not a seat or
builder speed. The cycle's fleet lesson is sharper than the prior waves': the
flown study *did* perform the resolve+tree+row check in prose for its subject
(`3c74b3f`, E6) — the improvement wave269 wanted — but the check is prose, not a
red test, and its own READY sha is still a tree-absent freeze HEAD, so the
falsification it demonstrates can silently regress.

## Freeze times (stated once, never pooled)

- Subject (audited) row filed: 2026-12-13T09:19:22Z (D, row-id decode `t_2612130919220e2cde`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE -> SEEN pytest line: no seconds quoted for this row (B/NIC; the hub is a remote `/api/v2` `burst/supervisor.py:85-91` and `notes_of` drops the event `at` `:102-106`; SEEN-fused-before-READY is the machine shape `:537-538`) — ordering only
- READY note at/by/sha (tier P, payload READY stanza `studies/git25-wave279b-landing-1213.md:352-358`): branch `burst/t_2612130919220e2cde` @ `54a964446865cf0a7ba4823a8cdfa460013de2ac` "HEAD at this row's freeze"; git-measured (M): `54a9644` resolves as a commit @ 2026-12-13T09:31:32Z, is an ancestor of `e1eb1a5`, but `git ls-tree 54a9644 studies/git25-wave279b-landing-1213.md` is empty — it does not carry the payload; the payload's own text discloses this ("the line and the sha it names are never the same object"). No READY second or `by` is quoted, so the content-commit `e1eb1a5` (09:41:09Z) is the upper bound for READY.
- Payload subject-landed-sha (tier P at `studies/git25-wave279b-landing-1213.md:359-360`, verified tier M this run): `3c74b3f88df675628f251b7bf0deba36d07a06ba` @ 2026-12-13T09:11:25Z, tree Carries `studies/git25-wave269-landing-1213.md` (blob `5521c93f`), ancestor of HEAD and of `origin/main`, subject names row `t_261213071748803d08` — this is the fill19b row's landing commit, i.e. the audited subject's *own* subject, PASSES resolve+tree+row
- Content-on-main (landed) commit `e1eb1a5`: 2026-12-13T09:41:09Z (M, committer 2026-12-13T04:41:09-05:00, parent `6bbf0f9`)
- Subject hub LANDED / `done_at`: boundable only to the brief's sweep window 2026-12-13T09:43:00Z - 09:44:59Z (B); exact second NIC (board remote / `at` dropped)
- Leader zero-open probe: 2026-12-13T09:48:00Z, OPEN=0 each, open total 26 (B)
- This (fill19e) row filed: 2026-12-13T09:54:22Z (D, row-id decode `t_2612130954228b470c`)
- Content-sweep (16 squashes, one lander pass 2026-12-13T09:40:36Z -> 09:41:19Z, span 43 s): `1f8a07b`(git45) 09:40:36 -> `abbf03c`(git50) 09:40:40 -> `62c869f`(git49) 09:40:42 -> `cea11fb`(git47) 09:40:44 -> `7647cf1`(git46) 09:40:47 -> `afafb83`(git48) 09:40:51 -> `450efcd`(git43) 09:40:55 -> `444fb42`(git41) 09:40:57 -> `216b788`(git44) 09:41:00 -> `fd663db`(git26) 09:41:04 -> `6bbf0f9`(git23) 09:41:07 -> `e1eb1a5`(git25, audited) 09:41:09 (position 12, +33 s) -> `0f0ae44`(git42) 09:41:13 -> `fd5af9b`(git28) 09:41:15 -> `7dbb6aa`(git29) 09:41:17 -> `fdf552f`(git30) 09:41:19 (M). Subsequent study squashes (git24 `b06ae75`, git21 `4cf2b4f`, git22 `7793766`, git27 `c1d3673`, all 09:55:37-09:55:43Z) are a separate later pass and are NOT in this sweep; hub flips for the sixteen sweep seats are boundable to the 09:43-09:44Z window (B), order and seconds NIC.
- This worktree HEAD: `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495` (== `origin/main`; committer 2026-12-13T09:55:43Z); wall freeze by `date -u` see §CHECK output

## Evidence table — audited row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **A** = in-artefact text (instant/sha as its author states); **D** = derived by stdlib subtraction or row-id decode; **NIC** = not in this clone / not quoted, named and never filled; **P** = quoted by a landed file in this clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (row-id encoded) | 2026-12-13T09:19:22Z | D | The row existed by this instant | When git25 claimed it; the claim/`at` itself |
| E2 | Claim / BURST-404 | no seconds quoted for this row (hub remote, `burst/supervisor.py:85-91`; `notes_of` drops `at` `:102-106`) | B/NIC | Ordering only (chain form named in the common-audit spec) | The claim instant; any BURST-404 leg second |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN note (pytest line) | no seconds or tail text quoted for this row | B/NIC | Ordering only (SEEN fused before READY is the machine shape `:537-538`) | The SEEN line's text or instant |
| E5 | READY note at/by/sha (payload READY stanza, tier P) | branch `burst/t_2612130919220e2cde` @ `54a964446865cf0a7ba4823a8cdfa460013de2ac` (verified M): resolves as a commit @ 09:31:32Z, ancestor of `e1eb1a5`, but `git ls-tree` empty for the payload path (tree-absent); payload discloses the freeze-HEAD pattern in prose | P + M | The row was READY naming a sha that resolves and is an ancestor of the landed commit; the payload states rather than hides that the READY-line sha and the file-carrying commit are different objects | That `54a9644` is the true READY *instant* — it is the freeze HEAD (09:31:32Z), not a READY second; and its tree does not carry the payload, so builder-tip equivalence for THIS artifact stays open (resolve: PASS, tree: FAIL, row: this row PASS because the stanza names the audited row) |
| E6 | Payload self-check of its OWN subject (resolve+tree+row, in prose) | Payload names subject-landed-sha `3c74b3f88df675628f251b7bf0deba36d07a06ba` (verified M): commit @ 09:11:25Z, tree Carries `studies/git25-wave269-landing-1213.md` (blob `5521c93f`), ancestor of HEAD and of `origin/main`, subject names row `t_261213071748803d08` | P + M | The flown artifact performed the resolve+tree+row check for the *fill19b* subject it audited, in prose, and it PASSES re-verification — the improvement wave269 wanted | That the check is durable: it is prose, not a test, and it does not cover the READY sha the artifact itself sits on (E5) |
| E7 | Landed commit = content-on-main (this row) | `e1eb1a5c7eee3dd692baf4ab525b95ea1de8e466` @ 09:41:09Z, parent `6bbf0f9`, 1 file +367 `studies/git25-wave279b-landing-1213.md`, blob `b960b47b`, ancestor of HEAD and of `origin/main`, PASS-EQUIV (blob == HEAD blob) | M | The content `origin/main`/HEAD carry for this row; the audited deliverable landed on main | The hub flip second; the builder's pre-squash bytes (the pushed READY sha is `54a9644`, the freeze HEAD, E5) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_2612130919220e2cde` = exactly 1 commit (`e1eb1a5`); no FIX note in the chain | M + B | Bounded negative at row level: landed first-try on main, consistent with `superleader/land_gate.py:132-137` holding on a post-READY FIX | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible in this clone |
| E9 | Hub LANDED flip (`done_at`) | boundable only to 2026-12-13T09:43:00Z - 09:44:59Z (B); exact second NIC | B | The flip instant lies in that window; content-commit->flip is [111, 230]s (D) | The flip second, its order among the sixteen, or the sha the LANDED note quotes |
| E10 | Content-sweep position & clock separation | 16 squashes 09:40:36-09:41:19Z (43 s), audited row 12th at +33 s; hub flips for the sixteen boundable to the 09:43-09:44Z window | M + B | One lander pass landed sixteen study payloads in 43 s, then a separate hub-flip window (~2 min later) for the same sixteen seats — content and flip are two clocks; within-sweep offset is pass order | The hub-flip order (only the window is relayed); any per-seat speed (offset is pass order, not merit) |
| E11 | Zero-open probe + refill filing | probe 09:48:00Z OPEN=0 each, open total 26 (B); this row filed 09:54:22Z (D) | B + D | Seat zeroed; probe->filing 382 s; leader intent (>=50 open, each seat >=1 per the brief header) | Other seats' rows (out of scope) |
| E12 | READY-sha hygiene of THIS artifact | READY sha `54a9644` resolves but its tree lacks the audited payload (E5); the audited payload *did* pass resolve+tree+row for its fill19b subject `3c74b3f` (E6); no durable resolve+tree+row test exists in-tree (`land_gate.py:140-143` checks READY prefix-vs-head at gate time only; `tests/test_ready_proof_quality_1210.py` and `tests/test_evidence_sha_wave_audit_1210.py` anchor one embedded study / one 25-row wave, not a general artifact gate) | M + P | The sha-hygiene check improved this cycle *in prose* for the audited subject, but the check is not automated and the artifact's own READY sha remains a tree-absent freeze HEAD | Whether the prose check will survive the next refactor; whether any other seat's artifact does it at all |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> READY sha (freeze HEAD) | 09:19:22Z -> 09:31:32Z | **730** (12m10s) |
| READY sha (freeze HEAD) -> content-commit | 09:31:32Z -> 09:41:09Z | **577** (9m37s) |
| filed -> content-commit (queue/push leg) | 09:19:22Z -> 09:41:09Z | **1307** (21m47s) |
| content-sweep: first squash -> audited row | 09:40:36Z -> 09:41:09Z | **33** (position 12 of 16) |
| content-sweep: first -> last squash | 09:40:36Z -> 09:41:19Z | **43** (16 squashes) |
| content-commit -> hub-done (flip-drain leg) | 09:41:09Z -> [09:43:00, 09:44:59]Z | **[111, 230]** |
| READY sha (freeze HEAD) -> hub-done (proxy) | 09:31:32Z -> [09:43:00, 09:44:59]Z | **[688, 807]** |
| READY -> hub-done (honest bracket) | READY in [09:19:22, 09:41:09) -> [09:43:00, 09:44:59]Z | **[111, 1537]** |
| filed -> hub-done (total, honest) | 09:19:22Z -> [09:43:00, 09:44:59]Z | **[1418, 1537]** |
| content-commit -> zero-open probe | 09:41:09Z -> 09:48:00Z | **411** (6m51s) |
| probe -> this row filing | 09:48:00Z -> 09:54:22Z | **382** (6m22s) |
| filed -> this row filing | 09:19:22Z -> 09:54:22Z | **2100** (35m0s) |

## Findings

- **F1 (PASS-EQUIV):** `git rev-parse e1eb1a5:studies/git25-wave279b-landing-1213.md` == `git rev-parse HEAD:studies/git25-wave279b-landing-1213.md` == `b960b47be53cb1dd42a90b8eef46b60d7d2db42f`; `git merge-base --is-ancestor e1eb1a5 HEAD` and `... origin/main` both exit 0. The audited deliverable is byte-stable on the landed line.
- **F2 (two clocks):** hub-done for the audited row is a **window**, not a second — the board is remote and `at` is dropped (`burst/supervisor.py:85-91`,`:102-106`). Any "READY-to-LANDED" quoted as a point for this row would be invented.
- **F3 (sweep ≠ flip timing):** the sixteen payloads landed as *content* in 43 s (09:40:36-09:41:19Z); their hub flips came in a separate ~2-min window (09:43-09:44Z). Content time and flip time are reported separately and never pooled.
- **F4 (resolve+tree+row, in prose, PASS):** the flown payload's subject-landed-sha `3c74b3f` re-resolves, its tree carries `studies/git25-wave269-landing-1213.md`, and its subject names the fill19b row — all three checks pass on re-verification. This is the improvement wave269 wanted; it exists, it is real, and it is not durable.
- **F5 (first-try):** exactly one commit in `--all` names the audited row (`e1eb1a5`); no FIX in the chain — a row-level first-try on main.
- **F6 (no durable gate):** `superleader/land_gate.py:140-143` checks only that the READY sha is a prefix of the branch head at gate time; `ready_note.py:48-65` is the writer/parser; no test scans a flown `studies/*.md` READY/LANDED stanza for resolve+tree+row. The prose improvement of F4 can silently regress because nothing tests it.
- **F7 (own READY sha still open):** the audited artifact's own READY sha `54a9644` is the freeze HEAD; its tree lacks the audited payload (tree: FAIL for this artifact), disclosed as a structural pattern rather than hidden. The resolve+tree+row demand is met for the audited subject (F4) but not for the artifact's own READY tip.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — turn the flown artifact's in-prose sha check into a durable red test and extend it to the artifact's OWN READY sha: the landing-study CHECK must resolve every sha it names (LANDED included) and verify the READY sha's tree carries the payload path and names the same row, byte-equal to HEAD, else the CHECK is red.** This cycle moved the needle *in prose* — `3c74b3f` passes resolve+tree+row (E6, F4) where wave269's `a987ceb` did not — but the check is not a test (F6) and the artifact's own READY sha `54a9644` is still a tree-absent freeze HEAD (E5, F7), so the one-cycle improvement can silently regress. A fault demonstrated then left in prose gets a test (S07). First executable step: in this deliverable's CHECK, `git cat-file -t` on the LANDED sha and `git ls-tree <ready-sha> <payload-path>`; assert resolve+tree+row-match+blob-equal; red on `54a9644`'s tree, green on `3c74b3f`/`e1eb1a5`. | 5 | 5 | 5 | 4 | 3 | **22** |
| 2 | **Report READY->commit and commit->flip as separate legs with separate owners, and label a bracket when READY or the flip second is unquoted.** Here queue/push = [0, 1307]s and flip-drain = [111, 230]s with the hub-done only a window (E9, F2); pooling the two hides which owner — queue before the commit, flip drain after — a wave must shorten. The 09:40:36-09:41:19Z content-sweep (16 in 43 s) already drains the flip leg well; the wide, unquoted pre-commit leg is where the opaque 27 min sits. | 4 | 5 | 5 | 5 | 3 | **22** |
| 3 | **State content-sweep position and the span difference before any per-seat lag comparison, and keep the two clocks named.** Audited row is 12th of 16, +33 s in a 43 s sweep (E10); the later 09:55:37-09:55:43Z squashes (git24/21/22/27) are a separate pass. A seat's seconds-level offset in a 43 s sweep is a pass order, not a speed, until proven otherwise. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Instrument the flown-study pipeline itself: a seat that ranks "build the red test" first across five cycles yet flies with the fault uncorrected in its own chain is the strongest agent softness signal in this sample** — the audited payload independently ranked a five-cycle-old READY-sha red test first (Rank 1, 24/25) and still shipped a tree-absent READY sha. A per-cycle counter of "fault first-ranked in prose" vs "fault corrected by a test/sha retained" is worth the next lead's build; not present in this clone (measured: no such tool). | 4 | 2 | 3 | 4 | 5 | **18** |

**Winner: lesson 1 first — make the resolve+tree+row validation durable and cover the artifact's own READY sha.** This cycle the check appeared *in prose* and passed for the audited subject (F4), which is exactly the moment to freeze it as a red test before the next refactor drops it back to an unresolvable/other-row sha like wave269's `a987ceb`. Relaying more shas and splitting the legs (lessons 2-3) cannot make a sha falsifiable in CI; only the test does. Lessons 2-3 are zero-code and should ship with the next brief regardless.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill19e brief allocation: git25's just-landed row is the fill19d row `t_2612130919220e2cde`; lander swept 09:43-09:44Z zeroing sixteen seats; leader probe 09:48Z OPEN=0 each, open total 26; open rows band (SL-PLAN round 44, git8 LANDED 08:58:52Z, BURST-404 mirror in flight) | 2026-12-13 | data (0d) | E9, E10, E11, subject selection |
| S2 | Landed commit `e1eb1a5c7eee3dd692baf4ab525b95ea1de8e466` + content-sweep neighbours (16 contiguous squashes 09:40:36-09:41:19Z) + freeze HEAD `54a9644` + subject sha `3c74b3f`; `git show`/`cat-file`/`ls-tree`/`merge-base`/`rev-parse` blob replay this run at HEAD `c1d3673` | 2026-12-13 | tool/git (0d) | E5-E12, F1, F4, F5, F7 |
| S3 | Audited payload `studies/git25-wave279b-landing-1213.md` (landed `e1eb1a5`, 367 lines, blob `b960b47b`) — the fill19d study itself, incl. READY stanza `:352-363` naming `54a9644` and subject-landed sha `3c74b3f`, and its own ranked-lesson section | 2026-12-13 | tool (0d) | E5, E6, E10, F4, F7, lesson 1/4 |
| S4 | Sibling `studies/git25-wave269-landing-1213.md` (fill19b, landed `3c74b3f`, blob `5521c93f`) — the subject payload the audited study checks, prior sha-hygiene baseline | 2026-12-13 | tool (0d) | E6, F4, lesson 1 |
| S5 | Sibling `studies/git25-wave266b-landing-1212.md` — this seat's prior audit; bracket + sweep-position method | 2026-12-13 | tool (0d) | F2, F3, lessons 2-3 |
| S6 | `burst/supervisor.py:85-91` (board is a remote `/api/v2`), `:102-106` (`notes_of` drops event `at`), `:537-538` (SEEN then READY machine writers); last commit 2026-12-12 | 2026-12-12 | tool (1d) | E2-E5 tiering, F2 |
| S7 | `superleader/land_gate.py:84-85`,`:110-143` (`decide`/`_prefix_ok`: FIX-after-READY holds, READY prefix-vs-head); last commit 2026-12-09 | 2026-12-09 | tool (4d) | E5, E8, F6, lesson 1 |
| S8 | `superleader/ready_note.py:48-65` (READY `<branch> <sha12>` writer + parser); last commit 2026-12-08 | 2026-12-08 | tool (5d) | E5 form, F6, lesson 1 |
| S9 | `tools/study_freshness_check.py` — 60-day / 2-year age classes (`TOOL_LIMIT_DAYS = 60`); last commit 2026-12-10 | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S10 | `tests/test_fill23_claim_to_land_1210.py:147-149` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; last commit 2026-12-11 | 2026-12-11 | method (2d) | E1, E12, derived intervals |
| S11 | `tests/test_exam_c14_held_breakthroughs.py` — rule 16 fragments / numbering pin (context for the kit trip-stall lesson); last commit 2026-12-10 | 2026-12-10 | tool (3d) | lesson framing |
| S12 | `datetime` stdlib — leg decomposition, bracket and sweep-offset arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-08); S12 is proven math, named and excluded per the brief.

## FILES

studies/git25-wave281-landing-1213.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave281-landing-1213.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git25-wave281-landing-1213.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130919220e2cde --oneline` (1 line: `e1eb1a5` on main/HEAD); `git rev-parse e1eb1a5:studies/git25-wave279b-landing-1213.md` == `git rev-parse HEAD:studies/git25-wave279b-landing-1213.md` (both `b960b47b...`); `git merge-base --is-ancestor e1eb1a5 HEAD` and `... origin/main` (exit 0 each); `git cat-file -t 3c74b3f88df675628f251b7bf0deba36d07a06ba` (exit 0) + `git ls-tree 3c74b3f studies/git25-wave269-landing-1213.md` (blob `5521c93f` present) + subject names row `t_261213071748803d08`; `git ls-tree 54a9644... studies/git25-wave279b-landing-1213.md` empty (READY sha tree-absent, disclosed)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T11:04:03Z, this run in this worktree at HEAD `c1d3673`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-wave281-landing-1213.md
36
# >= 5 dated sources verified on the final file state

$ python3 tools/study_freshness_check.py studies/git25-wave281-landing-1213.md
studies/git25-wave281-landing-1213.md: dated=22 oldest=2026-12-08 reference=2026-12-13
# exit 0

$ git log --all --grep=t_2612130919220e2cde --oneline
e1eb1a5 SL-GOAL study git25-wave279b-landing-1213 [fill19d] (burst agent git25, row t_2612130919220e2cde)
# one commit names the audited row, on main/HEAD

$ git rev-parse e1eb1a5:studies/git25-wave279b-landing-1213.md ; git rev-parse HEAD:studies/git25-wave279b-landing-1213.md
b960b47be53cb1dd42a90b8eef46b60d7d2db42f
b960b47be53cb1dd42a90b8eef46b60d7d2db42f
# PASS-EQUIV: landed blob == HEAD blob (F1)

$ git merge-base --is-ancestor e1eb1a5 HEAD ; echo exit=$?
exit=0
# landed commit is an ancestor of HEAD/origin/main

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 68.53s (0:01:08)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_2612130954228b470c` @ `c1d3673a838d0cc9548fd4c6b32a9ef0ee8d1495`
(HEAD at this row's freeze; this READY line lands in the follow-up commit that
carries this file, so the line and the sha it names are never the same object —
the structural pattern stated rather than hidden, per
`studies/git1-wave246-landing-1212.md` F3). Audited landed sha
`e1eb1a5c7eee3dd692baf4ab525b95ea1de8e466` (git-measured, ancestor of HEAD and of
`origin/main`, blob-equal to HEAD). The pre-existing `opencode.json` modification
(present before this row's first edit) is harness-written environment config
outside this row's brief; it is not staged — commit by explicit `studies/` path
only.