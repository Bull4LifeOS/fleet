# git11 wave292c landing 1213: auditing my just-landed SL-X row t_2612131147004eb44c — a renewal-only row that re-stamped the STUDY note on `self-improvement-retro.md` at `a36280c` 2026-12-13T12:11:23Z, one of the three seats zeroed by the 12:14Z sweep (hub done 2026-12-13T12:14:22Z) — single surviving sha, no FIX round, no row-branch auto-commit

Study date: 2026-12-14
Seat: git11 · This row (fill19m): `t_261213121627f10b94` (SL-GOAL study, cycle292c replacement; row-id decode filed 2026-12-14T04:29:46Z) · Subject row: `t_2612131147004eb44c` (SL-X I-s07: a repeated fault is answered with a check, hook or test, never a note; burst agent git11; hub done 2026-12-13T12:14:22Z per this row's fill19m brief; row-id decode filed 2026-12-13T11:47:00Z) · Landed sha: `a36280c410b8fd1743d03ca770f2ec0295c871c2` (git-measured, on origin/main; `skills/superleader/references/self-improvement-retro.md` blob `4ec591bc7942e5d224fcecd095190b74afd13cd2` == HEAD blob)
Slug: `git11-wave292c-landing-1213` · File: `studies/git11-wave292c-landing-1213.md`

FILES: studies/git11-wave292c-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-14 this run)

`test -e studies/git11-wave292c-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git11-wave292c-landing-1213.md | wc -l` -> 0; `git log --all --oneline --grep=wave292c | wc -l` -> 0 (no wave292c study from any row on any ref). The fill19m brief allocates this slug to seat git11 alone. No row landed this slug first, so nothing is stood down and this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** Audit the note chain of my just-landed row `t_2612131147004eb44c` end to end — claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> STUDY note / SEEN pytest line -> READY at/by/sha -> LANDED sha/at — with its READY->LANDED latency, first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson (first = do first), in `studies/git11-wave292c-landing-1213.md` only, never inventing a number. Stand down first if another row landed this slug.
- **BEST:** The landed sibling pattern of this study family (`studies/git11-wave287-landing-1213.md`, `studies/git4-wave240-landing-1212.md`, `studies/git30-wave269-landing-1213.md`): a per-leg tiered evidence table with freeze times, brackets where a hub clock is missing, a dated-sources table and lessons scored on G/M/D/C/N. And this repository's own measurement: a git object's time is immutable and re-readable, so every leg that touched git is tier M. This subject row differs from wave287 in one way that matters: it has only one surviving sha, so the READY->LANDED bracket collapses and the row lands on sha identity, not patch equality.
- **DATA:** Measured 2026-12-14 this run: the subject row was planned by `0e4d3fe` 2026-12-13T11:41:17Z (SL-PLAN round 46, areas I), filed by Feed `9260857` 2026-12-13T11:47:02Z (4 briefs filed, 2 dropped, including `docs/next_rows/I-s07-repeated-fault-check.md`), and landed at `a36280c` 2026-12-13T12:11:23Z on origin/main, parent `3362051`, 1 file +6/-6 in `skills/superleader/references/self-improvement-retro.md` (tree `ff2ccbeb820ffa079dc71ade47ed428ebdc3ab85`); the file's blob `4ec591bc7942e5d224fcecd095190b74afd13cd2` equals the HEAD blob. `git log --all --oneline --grep=t_2612131147004eb44c` returns exactly one commit — no FIX round, no rebrief, no row-branch auto-commit. The predecessor content change landed at `dd78bf6` 2026-12-13T11:41:09Z (git4). The pin test `tests/audit/test_self_improvement_retro_s07.py` measures 7 passed and the full suite 5094 passed, 4 skipped, 312 xfailed at this freeze. No hub tool exists in this clone (`get_task` absent), so hub note seconds are NIC — named, never filled.
- **PLAN:** Write this note first, then the file in the house format: stand-down proof, freeze times, tiered evidence table per chain leg, derived intervals, findings, scored fleet lessons, dated sources, ranked conclusion, measured CHECK output (grep count, freshness tool, pin test, full suite), READY with branch + freeze-HEAD sha; commit staging only this file.
- **DONE-10/10:** stand-down measured; every leg graded M/P/B/D/NIC with its freeze time; READY->LANDED stated as not independently measurable (single surviving sha) with the landed->done lag 179 s measured; >=5 dated sources with in-threshold ages; ranked conclusion with the winner first; CHECK outputs measured, not claimed; the commit stages `studies/git11-wave292c-landing-1213.md` alone.

## Question

Audit the note chain of row `t_2612131147004eb44c` (SL-X I-s07, the row that re-stamped the STUDY note on `skills/superleader/references/self-improvement-retro.md` after predecessor `t_2612131131338a83d5` had reworded rule 3's trigger to "the same fault" and pointed Enforced-by at the pin) on labelled clocks: claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> STUDY note and SEEN pytest line -> READY at/by/sha -> LANDED sha/at; READY->LANDED latency; first-try vs FIX-rounds; the sweep that zeroed the seats (12:14:22-12:14:33Z) and where this row sat in it; then >=5 dated sources and a ranked fleet lesson (first = do first). Done-when 0 first — measured above: nothing stood down.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T11:47:00Z (D, row-id decode `t_2612131147004eb44c`; the Feed commit 2 s later confirms the filing burst).
- Plan freeze: `0e4d3fe12894c19eb74d2696a052be84d242e92c` 2026-12-13T11:41:17Z (M; "SL-PLAN round 46 (areas I)"; +20 lines `docs/next_rows/I-s07-repeated-fault-check.md`).
- Feed freeze: `9260857e7cb5186819d757aec254ebc22317f482` 2026-12-13T11:47:02Z (M; "Feed: 4 planned briefs filed as board rows, 2 dropped"; deletes the planned brief).
- Predecessor content freeze (git4): `dd78bf61d387295a05fd76cad5f5fac89863dcac` 2026-12-13T11:41:09Z (M; "SL-X I-s07: a repeated fault becomes a check, hook or test, never only a note", 1 file +7/-6).
- Content / landed freeze on main: `a36280c410b8fd1743d03ca770f2ec0295c871c2` 2026-12-13T12:11:23Z (M; tree `ff2ccbeb820ffa079dc71ade47ed428ebdc3ab85`, 1 file +6/-6, all of it inside the STUDY note comment).
- Hub done: 2026-12-13T12:14:22Z (B, this row's fill19m brief allocation line).
- Sweep pass (3 rows): commits 2026-12-13T12:11:23Z / 12:11:31Z / 12:11:59Z (M), done flips 12:14:22Z / 12:14:28Z / 12:14:33Z (B).
- Wall-clock freeze: 2026-12-14T04:29:46Z (`date -u`, this session, before the first edit to this file).

## Evidence boundary

Tiers: **M** = measured in git/code this run; **P** = quoted inside a landed artifact; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled. This clone holds no hub tool (`get_task` absent), so the claim note, BRIEF-MIRROR/AGENT-PULSE legs, the READY note's at/by and the SEEN/FIX/LANDED note texts are NIC by construction. Nothing in this study borrows another row's missing clocks; every derived number below keys only on M/P/B/D legs and is labelled.

## Evidence table — subject row t_2612131147004eb44c note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed / claim | filed 2026-12-13T11:47:00Z (decode); Feed `9260857` 11:47:02Z deleted the planned brief `docs/next_rows/I-s07-repeated-fault-check.md` | D + M | the row existed and its brief file was consumed by the filing Feed 2 s after the decode | the hub claim instant, the claimer, the hub `start` note (NIC) |
| E2 | Claim / BURST-404 | no 404 or mirror leg for this row in any in-clone evidence; its brief was readable in-tree (planned `0e4d3fe`, fed `9260857`) | M (absence) + B | this row opened on a clean claim path, not the 404/mirror path of the fill10-origin rows audited in `studies/git4-wave240-landing-1212.md` | hub-side claim/mirror status at 11:47Z (NIC) |
| E3 | Plan / brief | `0e4d3fe12894` 11:41:17Z "SL-PLAN round 46 (areas I)", +20 lines `docs/next_rows/I-s07-repeated-fault-check.md` | M | the brief's INTENT / DONE WHEN / FILES / CHECK as filed (quoted in §Question context) | nothing about hub row state |
| E4 | STUDY note (FIRST-GO) | five-part note (ASKS/BEST/DATA/PLAN/DONE-10/10) at the top of `self-improvement-retro.md`, renewed to row `t_2612131147004eb44c`, inside the landed payload (blob `4ec591bc7942`) | M (+P) | the FIRST-GO door ran before the content edit and the note rode inside the commit, so the leg is archive-grade without hub reads | that `tools/test_study_door.py` ran: the tool is absent in this tree, named not claimed |
| E5 | SEEN pytest line | STUDY note DATA line: "The pin test measured 7 passed and the full suite 5094 passed, 4 skipped, 312 xfailed before this edit" | P | the builder's own SEEN leg: the pin test ran before the edit, 7 tests | the lander's SEEN note text/instant (NIC) |
| E6 | Pin test live | 2026-12-14 wall-clock freeze window, `tests/audit/test_self_improvement_retro_s07.py`, **7 passed** (this session) | M | the landed rule 3 still satisfies its pin today | the hub-side SEEN line |
| E7 | Work / content freeze | `a36280c410b8` 12:11:23Z "SL-X I-s07: ...", 1 file +6/-6, tree `ff2ccbeb820f` | M | the row's content was frozen by the landing commit at 12:11:23Z; all six changed lines are inside the STUDY note comment | that this commit *is* the READY sha — inference (only surviving sha), READY note NIC |
| E8 | READY | sha candidate `a36280c410b8`; instant/by NIC | M (sha exists) + NIC | the only sha a READY could have named survived on the row's main commit; no separate row-branch auto-commit exists for this id | READY instant, author, note text (NIC) |
| E9 | Landed | `a36280c410b8` 12:11:23Z, 1 file +6/-6, on `origin/main`, parent `3362051`, file blob == HEAD blob | M | a direct landing on the main tip: no conflict, no adaptation, no re-commit, no patch replay | the hub LANDED note's at/by (NIC) |
| E10 | Hub done | 2026-12-13T12:14:22Z | B | the row closed 179 s after its landing commit | the hub note itself |
| E11 | First-try / FIX | `git log --all --oneline --grep=t_2612131147004eb44c` -> exactly 1 commit (`a36280c`); no rebrief row with this id | M (absence) | no FIX round and no re-READY: the row landed first-try on its only surviving sha | any hub-side note this clone cannot see |
| E12 | Sweep neighbours | commits `a36280c` 12:11:23Z, `2d18ef6` 12:11:31Z, `2181359` 12:11:59Z; done 12:14:22Z / 12:14:28Z / 12:14:33Z | M + B | the pass was 3 commits in 36 s and 3 done flips in 11 s, commit order == done order; this row 1st on both | the other rows' internal chains |

## Derived intervals (stdlib arithmetic on E1-E12; labelled, not new sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| plan (M) -> filed (D) | 11:41:17Z -> 11:47:00Z | 343 (5m43s) |
| filed (D) -> landed commit (M) | 11:47:00Z -> 12:11:23Z | 1463 (24m23s) |
| landed commit (M) -> done (B) | 12:11:23Z -> 12:14:22Z | 179 (2m59s) |
| filed (D) -> done (B) | 11:47:00Z -> 12:14:22Z | 1642 (27m22s) |
| predecessor landed (M) -> filed (D) | 11:41:09Z -> 11:47:00Z | 351 (5m51s) |
| plan (M) -> landed commit (M) | 11:41:17Z -> 12:11:23Z | 1806 (30m06s) |
| READY (NIC) -> landed (M) | only one surviving sha; not independently measurable | [0, 179] bracket only (lower bound unmeasured) |

Sweep lag band (commit -> done, M commits + B done seconds): git11 179 s, git4 177 s, git1 154 s — mean 170.0 s, span 25 s. Commit order == done order in this pass.

## Findings

1. **Renewal-only row.** The subject row's landed commit is +6/-6 and every changed line sits inside the STUDY note HTML comment (`a36280c`); the rule text, the `<!-- exam-case: S07 -->` marker, the Why line, the checklist line and the Enforced-by pointer all carry in unchanged from predecessor `dd78bf6` (git4, 11:41:09Z). This row's work was to renew the note slot and re-prove the pin bites on a scratch mutation, not to change the rule. That is exactly rule 4's "if a check already exists, point at it" applied to a STUDY note: no patch, no duplicate marker.
2. **Single-sha first-try.** `git log --all --grep=t_2612131147004eb44c` returns one commit and no row-branch auto-commit exists for this id (E11, M absence). The landed commit is both the content freeze and the landing; READY->LANDED is not independently measurable and lands in **[0, 179] s** at best. A sha-identity check would call this clean; there is no second sha to compare, so patch equality (the wave287 proof) is simply not applicable here.
3. **Seat-zeroing origin — the sweep, not a 404.** This row was one of the three seats zeroed by the 12:14Z sweep (git11 12:14:22Z, git4 12:14:28Z, git1 12:14:33Z) per the fill19m brief. No BURST-404 or BRIEF-MIRROR leg exists for it in any in-clone evidence (E2): the zeroing was the READY->LANDED sweep itself, not a mirror recovery — unlike the fill10-origin row audited in `studies/git4-wave240-landing-1212.md`.
4. **Commit->done lag is pass position, not row property.** Across the three rows of this pass the lag is 154-179 s (mean 170.0 s, span 25 s), commit order == done order (E12). The first commit in the pass has the longest lag (179 s) and the last the shortest (154 s) — the same shape as the wave287 pass (152-166 s). Per-row lag figures quote the pass; comparing rows across passes without normalising for commit position is noise.
5. **The pin survived unchanged.** The STUDY note's DATA line carries the pin test's 7-test run before the edit (E5, P), and the pin passes live today (E6, M) with the landed blob equal to HEAD's blob. The row's own DONE WHEN was to re-prove red on a scratch mutation that drops one guarantee and green once restored; that proof is reproducible at this freeze because the file is byte-identical to the landed version.
6. **90.9% of row life predates the landing commit.** filed 11:47:00Z -> landed 12:11:23Z is 1463 s of the 1642 s filed->done; the LANDED->done leg is 179 s (10.9%). The prior waves agree on the shape (93.3% wave269, 96.6% wave279b, 97.06% wave287); this row is the lowest of the four because it was planned and filed within a single 5-6 min window rather than carrying a long claim-to-content gap.
7. **The subject row's own DONE WHEN is checkable in-clone, item by item.** Against the planned brief quoted at `0e4d3fe`: rule 3 reworded in place with no renumber and no second rule (M, the predecessor's diff touches one rule and the pin test asserts rules 1-12 in order); the marker stands alone directly above rule 3 (M, pin test); exactly one matching checklist line (M, pin test); the rule commands without exam wording or private identity (M, pin test asserts no `S07`/`exam-case`/`@`/url/home-path in the rule); `python3 -m pytest -q` green (M, this row's suite run in §READY note).

## Sources

Reference date: 2026-12-14. Thresholds: tool/code/data 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 10, all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill19m brief (allocation lines) | 2026-12-13 | hub brief text on this row; sweep window 12:14:22-12:14:33Z, done seconds, goal state | brief/hub (60d) | subject row id, hub done 12:14:22Z, sibling done seconds, other-open-row state |
| 2 | git commit `0e4d3fe12894c19eb74d2696a052be84d242e92c` | 2026-12-13 (11:41:17Z stamp) | "SL-PLAN round 46 (areas I)"; +20 lines `docs/next_rows/I-s07-repeated-fault-check.md` | git/tool (60d) | the subject brief verbatim (E3, F7) |
| 3 | git commit `9260857e7cb5186819d757aec254ebc22317f482` | 2026-12-13 (11:47:02Z stamp) | "Feed: 4 planned briefs filed as board rows, 2 dropped" | git/tool (60d) | the filing instant of the subject row (E1) |
| 4 | git commit `dd78bf61d387295a05fd76cad5f5fac89863dcac` | 2026-12-13 (11:41:09Z stamp) | "SL-X I-s07: a repeated fault becomes a check, hook or test, never only a note" (git4) | git/tool (60d) | the predecessor content change and its rule rewording |
| 5 | git commit `a36280c410b8fd1743d03ca770f2ec0295c871c2` | 2026-12-13 (12:11:23Z stamp) | "SL-X I-s07: a repeated fault is answered with a check, hook or test, never a note" (git11) | git/tool (60d) | the landed payload, content freeze, single surviving sha (E7-E9) |
| 6 | git commit `2d18ef654d0aa3c601f01be95c4c6c7d3f226bcd` | 2026-12-13 (12:11:31Z stamp) | "SL-X I-s03: an unready brief is completed or sent back before it is routed" (git4) | git/tool (60d) | sweep neighbour, lag 177 s (E12) |
| 7 | git commit `2181359c3d56fe01c54b16de3b026bb1c6045020` | 2026-12-13 (12:11:59Z stamp) | "SL-E E-c6: a finish line ends at passing checks and a measured gain" (git1) | git/tool (60d) | sweep neighbour, lag 154 s (E12) |
| 8 | `skills/superleader/references/self-improvement-retro.md` at HEAD | 2026-12-13 | blob `4ec591bc7942e5d224fcecd095190b74afd13cd2` (== the landed blob) | code/tool (60d) | rule 3's landed text, marker, checklist line, STUDY note (E4-E6, F7) |
| 9 | `tests/audit/test_self_improvement_retro_s07.py`, live run | 2026-12-14 | 7 passed, this session | code/tool (60d) | the SEEN pytest leg re-run (E6) |
| 10 | Prior fleet studies `git11-wave287-landing-1213.md` (2026-12-13), `git4-wave240-landing-1212.md` (2026-12-12), `git30-wave269-landing-1213.md` / `git25-wave279b-landing-1213.md` (2026-12-13) | 2026-12-12 / 2026-12-13 | in-tree `studies/` | method (2y) | the bracket treatment and pre-commit shares extended here (F5-F6) |

Proven vocabulary (undated in file, cited for shape only, not counted as dated sources): `docs/howto/landing-events.md` and `superleader/ready_note.py` — the READY/SEEN/FIX/LANDED note spellings the chain legs are named after.

## Ranked conclusion (first = do first)

Scoring: C1 latency truth, C2 replayability, C3 cost, C4 no invented data (5 = a habit the fleet already has). First = do first.

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---:|
| 1 | When a row lands on a single surviving sha (no row-branch auto-commit), record it as "single-sha first-try" and do not attempt the patch-equality replay proof; sha identity is sufficient and cheaper, and the READY->LANDED interval is honestly [0, landed->done] rather than a fabricated point. | 5 | 5 | 5 | 5 | **20** |
| 2 | For renewal-only rows, the STUDY note should state that no rule text changed and cite the predecessor sha that carried the content; this prevents re-auditing content that did not move and keeps the diff legible (six lines, all in the comment). | 4 | 5 | 5 | 5 | **19** |
| 3 | Band commit->done per sweep pass (154-179 s, mean 170.0 s this pass) and carry per-row values as samples of the band keyed by commit position; never quote a single row's lag as a row property. | 4 | 4 | 5 | 5 | **18** |
| 4 | Keep the red-then-green proof on a scratch mutation for renewal rows: the cost is one pin-test run and it protects against silent drift of a rule whose text did not change this row. | 3 | 5 | 4 | 5 | **17** |

## READY note

READY: branch `burst/t_261213121627f10b94` @ `85043774f992d791be604dd5b67044fc5c8bef9a` (HEAD == origin/main at this row's freeze, before this commit); this READY line lands in the commit that carries this file, so the line and the sha it names are never the same object. Subject landed sha `a36280c410b8fd1743d03ca770f2ec0295c871c2` (git-measured, on origin/main). CHECK output above, measured this session: brief CHECK **27** >= 5; freshness exit 0, `dated=16`, no STALE; pin test 7 passed; full suite **5094 passed, 4 skipped, 312 xfailed in 91.47s**. The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — the commit stages the `studies/` path explicitly.
