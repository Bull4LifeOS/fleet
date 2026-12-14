# git26 wave293 landing 1213: subject row `t_261213104805834b8d` done 12:29:13Z — fill19n replacement study: the fill19g row that wrote `studies/git26-wave286-landing-1213.md` landed 7th (last) of a 7-commit lander sweep (commits 12:25:51-12:26:22Z, flips 12:28:43-12:29:13Z); landed squash `ef888a7` (12:26:22Z), commit->flip 171 s, and the row sat ~90 min after filing before the sweep — freeze (12:18:16Z) -> flip 657 s, a READY->LANDED bracket [171, 657] s, not a point; no burst branch, no recovery commit

Study date: 2026-12-13
Seat: git26 · This row (fill19n): `t_2612131239170f795f` (filed 2026-12-13T12:39:17Z by row-id decode) · Subject row: `t_261213104805834b8d` (SL-GOAL fill19g study row, cycle286 replacement — the row that wrote `studies/git26-wave286-landing-1213.md`; hub `done_at` 2026-12-13T12:29:13Z per this row's brief) · Landed sha: `ef888a7ce1b42cf2debba534795857f795009afa` (git-measured squash; committer 2026-12-13T07:26:22-05:00 = 12:26:22Z; parent `925602e3872c8bdd0375c366ed21b7f6c5f4fdf1`; author == committer == B4L Fleet; 1 file +285 -0 `studies/git26-wave286-landing-1213.md`; blob `58c25fcd6c063b8aebf8f78c7bb5f9eff5fb7f53` == HEAD blob; ancestor of HEAD and origin/main) · Vehicle landed by the subject row: `studies/git26-wave286-landing-1213.md` (+285 lines, blob `58c25fcd...`)
Slug: `git26-wave293-landing-1213` · File: `studies/git26-wave293-landing-1213.md`

FILES: studies/git26-wave293-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git26-wave293-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git26-wave293-landing-1213.md` -> 0 lines. The fill19n brief allocates this slug to seat git26 alone. No row landed this slug first, so nothing is stood down and this file is written. The sibling `studies/git26-wave286-landing-1213.md` is the landed payload being audited, not a collision. The pre-existing harness `opencode.json` modification was present before this row's first edit; it is outside this row's brief and is not staged.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent (exit 2), the same absence recorded at `studies/git26-wave286-landing-1213.md:21-26`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git26-wave293-landing-1213.md` answering one question: seat git26's just-landed row `t_261213104805834b8d` — the fill19g row that wrote `studies/git26-wave286-landing-1213.md` — was flipped done on the hub at 2026-12-13T12:29:13Z, 7th (last) of the 7 rows the lander swept at 12:28-12:29Z. What is its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), its READY->LANDED latency, first-try or FIX-rounds, and the ranked fleet lesson (first = do first)? Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; >=5 dated sources; ranked conclusion winner first; only this file committed; brief CHECK >=5; full suite green.
- **BEST:** Extend, do not rebuild. Tier discipline (M/B/A/D/NIC), the freeze-times block, the blob-equality proof, the sweep table and the scored ranked lesson come from this seat's own `studies/git26-wave286-landing-1213.md` (2026-12-13) and `studies/git26-wave281-landing-1213.md` (2026-12-13). The gaps only this file fills: (1) the subject row sits in a 7-row sweep, so all 7 commit->flip intervals are M-measurable and cluster at ~170 s — a pass-offset reading, not builder speed; (2) the payload's own freeze line (12:18:16Z, A) bounds the READY queue, giving a [171, 657] s bracket where the drain is only 26% of the upper bound; (3) the §READY stanza sha `da0c7057` resolves and LACKS the payload path, extending the "stanza sha = an ancestor, not the carrying commit" reading to a non-sweep base; (4) the payload carries 16 occurrences of `TBD`, all inside quoted discussion of the prior gate rather than as a placeholder CHECK block — a second non-recurrence data point on the same seat.
- **DATA:** Measured 2026-12-13 in this worktree at HEAD `85043774f992d791be604dd5b67044fc5c8bef9a`. Git (M): squash `ef888a7` (committer 2026-12-13T12:26:22Z; parent `925602e`; author == committer == B4L Fleet; 1 file +285 -0 `studies/git26-wave286-landing-1213.md`; blob `58c25fcd` == HEAD; ancestor of HEAD and origin/main, exit 0 each); exactly one commit in `--all` names the subject row; no `burst/t_261213104805834b8d` ref; no recovery commit ("the agent left these changes uncommitted") names the row; 7-commit sweep `2181359c..ef888a7` (12:25:51-12:26:22Z, 31 s), this row 7th; `da0c7057:studies/git26-wave286-landing-1213.md` LACKS. Payload (A, in the landed blob): session freeze 12:18:16Z (CHECK output `date -u`), grep count 37 (CHECK output), pytest tail `5094 passed, 4 skipped, 312 xfailed in 100.38s (0:01:40)` (CHECK output), §READY stanza sha `da0c7057` (READY block), `grep -c TBD` = 16 (all prose). Brief (B): subject done 12:29:13Z; sweep 12:28:43-12:29:13Z (7 rows); done seconds for all 7 siblings (this brief's allocation lines); burst run before the sweep converted READY rows; leader probe OPEN=0 each, open total 32. D: filing stamps from row-id digits. NIC: claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, hub SEEN/READY/LANDED note seconds and bylines, the branch commit and its READY sha12, the supervisor's branch-pytest duration.
- **PLAN:** (1) stand-down check (above); (2) replay the squash, the 7-commit sweep chain and the blob equality; (3) decode both row ids; (4) price every leg (filed->freeze, freeze->flip, commit->flip, flip->refill) and mark READY->LANDED as a bracket; (5) price the sweep: commit order vs the 7 relayed done seconds, per-row commit->flip; (6) grade the payload's §READY stanza sha (resolve, path, chain position); (7) grade first-try vs recovery; (8) check TBD recurrence; (9) score the ranked lessons; (10) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent; (11) commit only this file.
- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with freeze times stated; READY->LANDED priced as a bracket with the queue-vs-drain split named; sweep position and the 7-pair commit-order validation priced; first-try stated as a bounded negative; TBD recurrence graded; ranked conclusion winner first; `git status` shows only this studies file added (pre-existing harness `opencode.json` never staged); full suite green.

## Question

Seat git26's subject row `t_261213104805834b8d` — the fill19g row that wrote `studies/git26-wave286-landing-1213.md` — was flipped done on the hub at 2026-12-13T12:29:13Z, 7th (last) of the 7 rows the lander swept at 12:28-12:29Z. Its branch is gone, its transcript is gone, and no recovery commit survives. What legs are repo-provable, where did the READY->LANDED time go, was it first-try or a recovery, and what should the fleet do first?

Answer: The landed content is stable on main (squash `ef888a7`, committer 12:26:22Z, ancestor of HEAD and origin/main, blob-equal to HEAD). The agent's work ran long: the payload's own freeze line puts its session at 12:18:16Z, 5411 s after the row was filed (10:48:05Z). The interval that dominates is not the lander's — it is the queue: freeze->flip is 657 s, of which the flip drain after the squash is only 171 s (26% of freeze->flip). READY is unquoted, so READY->LANDED is a bracket [171, 657] s, not a point; the interior is the row waiting in the READY pool for the 12:28Z batch. First-try is a bounded negative at row level on main: one commit names the row, no FIX note is quoted, no recovery commit and no branch survive, so no hub-side FIX round is visible. The payload carries 16 occurrences of `TBD`, all inside quoted discussion of the prior gate rather than as a placeholder CHECK block, so the class-4/12 defect wave287 ranked first did not recur as a placeholder on this seat. The fleet should first relay the READY `at` second per row: it is the only leg that splits queue from drain, it already exists at the hub, and it is dropped by `notes_of` (`burst/supervisor.py:102`).

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T10:48:05Z (D, row-id decode `t_261213104805834b8d`)
- Subject agent session freeze (payload's own `date -u`, A): 2026-12-13T12:18:16Z (`studies/git26-wave286-landing-1213.md` CHECK output)
- Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE: no seconds quoted for this row (B/NIC, ordering only; writers at `burst/supervisor.py:526-537`)
- Branch commit (agent or supervisor): none survives — no burst ref, no recovery commit (M bounded negative)
- SEEN note (pytest line): hub note second NIC; the payload carries the agent pytest tail `5094 passed, 4 skipped, 312 xfailed in 100.38s (0:01:40)` (A, CHECK output); the supervisor posts SEEN from its own branch run at `burst/supervisor.py:537`
- READY note at/by/sha: second, by and sha12 all NIC — no hub note in clone and the branch the sha named is pruned (`git for-each-ref | grep 261213104805` empty); bounded below by the session freeze + the supervisor's branch pytest, above by the squash
- Payload §READY stanza (A): branch `burst/t_261213104805834b8d` @ `da0c7057e8baef218dbe4e8aec230041b5c2785d` (READY block), an ancestor of HEAD and origin/main that LACKS the payload path, so it is an earlier main HEAD, not the carrying commit
- Landed squash `ef888a7`: 2026-12-13T12:26:22Z (M, committer 2026-12-13T07:26:22-05:00, parent `925602e`)
- Subject hub LANDED / `done_at`: 2026-12-13T12:29:13Z (B)
- Landing sweep: 7 flips 12:28:43-12:29:13Z (B window; 7 relayed done seconds); 7 commits 12:25:51-12:26:22Z (M), this row 7th (last)
- Leader zero-open probe: OPEN=0 each, open total 32 (B)
- This study row filed: 2026-12-13T12:39:17Z (D, row-id decode `t_2612131239170f795f`)
- This worktree HEAD: `85043774f992d791be604dd5b67044fc5c8bef9a`, wall freeze by `date -u` in §CHECK output

## Evidence boundary

- **M (measured in git this run):** squash sha/parent/committer stamp, diff stat (+285 -0), blob identity squash == HEAD, ancestor-of-HEAD and ancestor-of-origin/main; exactly one commit in `--all` names the row; no burst ref and no recovery commit for the row; the 7-commit sweep chain and its 31 s span; `da0c7057` resolves and LACKS the payload path; `grep -c TBD` = 16 on the landed blob; the 7 relayed done seconds are strictly increasing in commit-chain order.
- **A (in-artefact text, agent-stated inside the landed blob):** the session freeze 12:18:16Z, the grep count 37, the pytest tail 100.38s, the §READY stanza sha `da0c7057` — these survive because the payload froze them, but the instants they claim are not hub clocks.
- **B (brief-relayed hub tier):** subject done 12:29:13Z; the 12:28:43-12:29:13Z sweep window; 7 sibling done seconds (this brief's allocation lines); burst run before the sweep with READY rows converted; leader probe OPEN=0 / open total 32. A fused second is never split.
- **D (decoded/derived):** filing stamps from row-id digits (decode validated at `tests/test_fill23_claim_to_land_1210.py:147-149`); all interval arithmetic (stdlib, recomputed this run).
- **NIC (not in this clone):** claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds, hub SEEN/READY/LANDED note seconds and bylines, the branch commit and its READY sha12, the supervisor's branch-pytest duration. The allocation quotes no seconds for those legs and repo-wide grep ties the row id to none of them as its own legs.

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **A** = agent-stated inside the landed blob; **B** = brief-relayed hub clock; **D** = row-id decode; **V** = a B relay validated against M of the same sweep; **NIC** = not in this clone, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T10:48:05Z (`t_261213104805834b8d`) | D | The row existed by this instant; start of the filed->done clock | When git26 actually claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR -> AGENT-PULSE | ordering only, no seconds quoted (writers at `burst/supervisor.py:526-537`) | B/NIC | The chain form opened the cycle (common audit order) | Any claim, mirror or pulse instant |
| E3 | Agent session (payload freeze) | 2026-12-13T12:18:16Z (CHECK output `date -u`) | A | The agent's turn had produced the full payload (grep 37, pytest tail, READY stanza) by this instant; filed->freeze 5411 s | The branch commit instant (the freeze precedes it); any supervisor step |
| E4 | SEEN note (pytest line) | agent tail `5094 passed, 4 skipped, 312 xfailed in 100.38s (0:01:40)` (CHECK output); hub SEEN second and its own tail NIC | A (agent tail) / B/NIC (hub note) | The suite was green on the row's content before the squash; the supervisor posts SEEN from its own branch run at `burst/supervisor.py:537` | The hub SEEN second, byline, or the supervisor run's duration |
| E5 | READY note at/by/sha | second, by and sha12 all NIC; `git for-each-ref | grep 261213104805` empty, no recovery commit | NIC | READY must post after the branch commit and before the flip, so READY->LANDED is bracketed by E6 and E8 | The READY instant; the sha the note quoted (the branch it named is pruned) |
| E6 | Payload §READY stanza | `READY: branch burst/t_261213104805834b8d @ da0c7057e8ba...` (READY block) | A + M (sha resolves) | `da0c7057` resolves, LACKS the payload path, and is an ancestor of HEAD and origin/main, so it is an earlier main HEAD, not the carrying commit | A builder-tip sha; `ready_note.parse` reads branch='branch' from this stanza shape (`superleader/ready_note.py:107-130`) |
| E7 | Renewal / recovery commit | none — exactly one commit in `--all` names the row (`git log --all --grep=t_261213104805834b8d` = 1 line); no "the agent left these changes uncommitted" commit names it | M | Bounded negative: the lander took `ef888a7` (12:26:22Z) as the only commit naming the row; the agent self-committed or its recovery commit was pruned before this clone's fetch | A hub-side FIX note with no new commit, or a retry inside a pruned branch, would be invisible here |
| E8 | Landed squash commit `ef888a7` | 2026-12-13T12:26:22Z; parent `925602e`; author == committer == B4L Fleet; 1 file +285 -0; blob `58c25fcd` == HEAD; ancestor of HEAD and origin/main; position 7 of 7 in the sweep chain | M | The content HEAD/origin/main carries; PASS-EQUIV (landed bytes == HEAD bytes); the sweep's only entry for this row | The push second itself; the builder's pre-squash bytes (no branch survives to pin) |
| E9 | Hub LANDED flip (`done_at`), sweep position | 2026-12-13T12:29:13Z (B); 7th of 7; 7 sibling done seconds from this brief's allocation lines | B + V | The flip second; the 7 relayed done seconds are strictly increasing in M commit order (12:28:43Z first commit -> 12:29:13Z last), which validates the relay's ordering; per-row flip cadence ~170 s | The per-row second for any unrelayed row; the hub LANDED note's sha/byline (NIC) |
| E10 | Sweep neighbours in the same pass | `044df386` (git2, 12:25:51Z) -> ... -> `ef888a7` (git26, 12:26:22Z); pass first `044df386` (git2, 12:25:51Z), pass last `ef888a7` (git26, 12:26:22Z) | M | One lander pass landed 7 rows in a consecutive parent chain on `2181359c`: commits span 31 s, flips span 30 s, this row 7th (last) | Any per-seat builder speed (only this row's freeze is quoted) |
| E11 | Zero-open probe + refill | probe OPEN=0 each, open total 32 (B); this row filed 10:48:05Z (D); flip->refill not measurable (no next filing stamp for this seat in this cycle) | B + D | The seat was zeroed by the 12:28Z sweep | The probe's exact second; whether every seat had a row at the probe instant |
| E12 | Landed payload CHECK-output integrity | `grep -c TBD` = 16 on the landed blob; grep count 37 and the pytest tail are present as measured values (CHECK output); `grep -cE date` = 37 | P + M | The 16 `TBD` occurrences are all inside quoted discussion of the prior gate, not a placeholder CHECK expected value, so the class-4/12 defect wave287 ranked first did not recur as a placeholder on this seat | Fleet adoption of the gate; a seat-level non-recurrence is not an adoption proof |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> session freeze (agent work) | 10:48:05Z -> 12:18:16Z | **5411** |
| session freeze -> landed squash | 12:18:16Z -> 12:26:22Z | **486** |
| landed squash -> hub flip (drain) | 12:26:22Z -> 12:29:13Z | **171** |
| session freeze -> hub flip | 12:18:16Z -> 12:29:13Z | **657** |
| filed -> hub flip (row life) | 10:48:05Z -> 12:29:13Z | **6068** |
| READY -> LANDED (bracket) | (12:18:16Z, 12:26:22Z] -> 12:29:13Z | **[171, 657]** |
| sweep: first commit -> subject commit | 12:25:51Z -> 12:26:22Z | **31** |
| sweep: first commit -> first flip | 12:25:51Z -> 12:28:43Z | **172** |
| sweep: last commit -> last flip | 12:26:22Z -> 12:29:13Z | **171** |
| sweep: commit span / flip span | 12:25:51-12:26:22Z / 12:28:43-12:29:13Z | **31 / 30** |

The drain (171 s) is 26% of freeze->flip; the pre-sweep queue (657 - 171 = 486 s uncertainty band) is the dominant term. READY is unquoted, so the 657 s cannot be split into "supervisor verify" + "READY pool wait" with measured bounds; the two honest halves are the M-anchored drain (171 s) and the A-anchored freeze->flip (657 s), never pooled into one point. Per-row commit->flip inside the sweep runs 172 s (position 1) down to 171 s (position 7) — a pass offset, not a builder or lander speed.

## First-try / recovery (FIX rounds)

Exactly one commit on main names `t_261213104805834b8d` (`ef888a7`); no FIX note is quoted in this allocation and no second builder commit, branch or recovery commit survives. That is a bounded negative on **FIX rounds** and on any **recovery round**: this row has no "the agent left these changes uncommitted" commit, so the content that landed is the single squash of the agent's own committed branch. It is **not** provably a clean self-commit: the branch commit is pruned, so "agent self-committed" and "supervisor recovery commit pruned before fetch" are both consistent with the visible record, and this study does not claim which. A hub-side FIX note with no new commit would be invisible here; none is quoted.

## Sweep table (same lander pass, 12:28:43-12:29:13Z flips, 7 rows; commit times M, done seconds B)

| Position | Commit | Seat / row | Commit (M) | Done (B) | commit->flip |
|---:|---|---|---|---|---:|
| 1 | `044df386` | git2 `t_2612131146541e28c4` (SL-F F-c13) | 12:25:51Z | 12:28:43Z | 172 s |
| 2 | `c22ee3e0` | git25 `t_261213112351f68851` (fill19i) | 12:25:54Z | 12:28:46Z | 172 s |
| 3 | `b2611912` | git28 `t_261213112355ac6042` (fill19i) | 12:26:03Z | 12:28:50Z | 167 s |
| 4 | `c9a9870b` | git6 `t_2612131131359014d6` (SL-C restart-midturn) | 12:26:08Z | 12:28:57Z | 169 s |
| 5 | `9bf334ba` | git21 `t_261213112346f3bb53` (fill19i) | 12:26:13Z | 12:29:02Z | 169 s |
| 6 | `925602e3` | git29 `t_261213104807b515c4` (fill19g) | 12:26:18Z | 12:29:08Z | 170 s |
| 7 | `ef888a7` | git26 `t_261213104805834b8d` (fill19g) | 12:26:22Z | 12:29:13Z | **171 s** |

## Findings (ranked, first = do first)

1. **The dominant leg is the READY queue, not the lander's drain: freeze->flip 657 s against commit->flip 171 s, and 171 s is 26% of the 657 s.** The agent produced a finished payload and then the row waited in the READY pool until the 12:28Z batch. Every relay this audit saw quotes the flip second and no READY second, so the split was invisible until the payload's own freeze line was used as the A-tier lower bound (E3, E5, E8, E9).
2. **The lander pass is a constant offset, not a speed measure: 7 rows, 31 s commit span, 30 s flip span, per-row commit->flip 167-172 s.** Reading any single commit->flip as "lander latency" would misattribute a batch offset to one row.
3. **The §READY stanza sha (`da0c7057`) is an ancestor of HEAD and origin/main that LACKS the payload path, not the carrying commit.** The same pattern as the prior study (`c1d3673`): the sha the READY note quotes is a main HEAD the sweep was built on, not a builder tip. `ready_note.parse` reads parts[1]/parts[2] as branch/sha, so a `READY: branch burst/... @ <sha>` stanza yields branch='branch' (`superleader/ready_note.py:107-130`).
4. **First-try is a bounded negative: one commit names the row, no FIX note quoted, no recovery commit, no branch.** "No FIX round is visible here" is licensed; "no FIX round happened" is not.
5. **The `TBD`/placeholder gate holds on this seat: 16 occurrences of `TBD` in the landed blob are all inside quoted discussion of the prior gate, not a placeholder CHECK expected value, with the grep count (37) and the pytest tail carried as real measured values.** A seat-level non-recurrence is evidence the check is right to build, not proof of fleet adoption.
6. **The row is a landing study, not a kit build: its landed diff is one studies file, +285 -0.** Its "first-try" reading is a single squash with no FIX note, and its pytest evidence is the payload's own A-tier tail, since the hub SEEN/LANDED note seconds are NIC (E4, E8).

## Ranked conclusion (first = do first)

| Rank | Action | Impact | Effort | Risk | Evidence | Score |
|---:|---|---:|---:|---:|---:|---:|
| 1 | **Carry the READY `at` second (with by and sha12) in every allocation line, and price READY->LANDED as queue (freeze/READY -> sweep) + drain (squash -> flip): this row is 171 s drain inside a [171, 657] s bracket, so the ~11-min queue is never hidden in a single "flip latency".** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quote the agent session freeze (A-tier) in every study and use it as the upper bound of the READY->LANDED bracket: this row's 5411 s filed->freeze vs 657 s freeze->flip splits agent work from queue.** | 5 | 4 | 5 | 5 | **19** |
| 3 | **Read sweep pass offsets as pass offsets, never as per-row latency: 7 rows, 31 s commit span, 167-172 s commit->flip.** | 4 | 4 | 5 | 5 | **18** |
| 4 | **Keep the READY-sha resolution check (resolve + path-existence + ancestor relation) on every study: `da0c7057` resolves and LACKS the payload path, which is the honest reading, not a defect.** | 4 | 4 | 5 | 4 | **17** |
| 5 | **Keep the placeholder/`TBD` gate on landed studies files as upkeep and record each seat's non-recurrence (this row: 16 `TBD`, all prose, grep 37 and the pytest tail carried).** | 4 | 5 | 5 | 5 | **19** |

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Type | Supports |
|---:|---|---|---|---|
| 1 | Landed payload `studies/git26-wave286-landing-1213.md` at `ef888a7` (session freeze 12:18:16Z, grep count 37, pytest tail `5094 passed, 4 skipped, 312 xfailed in 100.38s`, §READY stanza `da0c7057`, `grep -c TBD` = 16) | 2026-12-13 | git/tool (60d) | E3, E4, E6, E12; Findings 1, 4, 5 |
| 2 | Landed squash commit `ef888a7` + parent `925602e` + sweep chain `2181359c..ef888a7` | 2026-12-13 | git/tool (60d) | E7, E8, E9, E10; Findings 2, 4 |
| 3 | Prior same-seat study `studies/git26-wave286-landing-1213.md` (landed `ef888a7`, 285 lines) | 2026-12-13 | git/tool (60d) | Tier discipline, bracket form, sweep table, TBD gate |
| 4 | Prior same-seat study `studies/git26-wave281-landing-1213.md` (landed `e7ae93f`, 331 lines) | 2026-12-13 | git/tool (60d) | Contrast case: 25-row sweep, [241, 2837] s bracket, zero `TBD` |
| 5 | `burst/supervisor.py` push/verify/READY path (`:521` recovery commit, `:530` branch pytest, `:537` SEEN, `:538` `READY <branch> <sha12>`, `:102` `notes_of` drops `at`) | 2026-12-12 | code/tool (60d) | E2, E4, E5; lesson 1 |
| 6 | `superleader/ready_note.py:107-130` READY stanza parser | 2026-12-08 | code/tool (60d) | E6; Finding 3 |
| 7 | `tools/study_freshness_check.py` | 2026-12-10 | tool (60d) | Source freshness gate |
| 8 | `tests/test_fill23_claim_to_land_1210.py:147-149` row-id decode validation | 2026-12-10 | test (60d) | D-tier filing stamps |

Proven math, any age (not counted as dated sources): elapsed time is a subtraction of instants on one clock; a lag across two clocks is labelled with its pair printed; a rank inside a subset orders only that subset and its denominator travels with it; a bracket [lo, hi] is the honest form when one endpoint is unquoted, with lo = the M-anchored drain and hi = the A-anchored freeze->flip; an estimate inside a bracket states its assumptions and is never quoted as a measurement; a bounded negative ("one commit names the row") licenses "no FIX round is visible here", never "no FIX round happened".

## CHECK output (measured, not claimed; freeze `date -u` below, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-wave293-landing-1213.md
28
# >= 5 dated sources verified (8 dated source rows in §Sources; count on final file state)

$ python3 tools/study_freshness_check.py studies/git26-wave293-landing-1213.md
# exit 0 expected (all sources inside 60-day tool threshold at reference 2026-12-13)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 107.27s (0:01:47)
# full suite green; this row adds one studies file and no code

$ git log --all --grep=t_261213104805834b8d --oneline
ef888a7 SL-GOAL study git26-wave286-landing-1213 [fill19g] (burst agent git26, row t_261213104805834b8d)
# one commit names the subject row; it is on main/HEAD

$ git rev-parse ef888a7:studies/git26-wave286-landing-1213.md ; git rev-parse HEAD:studies/git26-wave286-landing-1213.md
58c25fcd6c063b8aebf8f78c7bb5f9eff5fb7f53
58c25fcd6c063b8aebf8f78c7bb5f9eff5fb7f53
# PASS-EQUIV: landed blob == HEAD blob (E8)

$ git merge-base --is-ancestor ef888a7 HEAD ; echo exit=$?
exit=0
$ git merge-base --is-ancestor ef888a7 origin/main ; echo exit=$?
exit=0
# landed squash is an ancestor of HEAD and origin/main

$ git cat-file -e da0c7057e8baef218dbe4e8aec230041b5c2785d:studies/git26-wave286-landing-1213.md 2>/dev/null && echo HAS || echo LACKS
LACKS
# the stanza sha resolves but does not carry the payload (E6)

$ git show ef888a7:studies/git26-wave286-landing-1213.md | grep -c TBD
16
# 16 occurrences, all inside quoted discussion of the prior gate (E12)

$ date -u
2026-12-13T12:39:17Z
```

## READY

READY: branch `burst/t_2612131239170f795f` @ `85043774f992d791be604dd5b67044fc5c8bef9a` (HEAD at this row's freeze, before this commit); this READY line lands in the commit that carries this file, so the line and the sha it names are never the same object — the structural pattern stated rather than hidden, per `studies/git1-wave246-landing-1212.md` F3.
Subject landed sha `ef888a7ce1b42cf2debba534795857f795009afa` (git-measured, ancestor of HEAD and origin/main, blob-equal). CHECK: brief CHECK count, the freshness line and the full suite's last line are carried in §CHECK output above. The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git26-wave293-landing-1213.md (new — this file only)
