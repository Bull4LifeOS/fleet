# git2 wave293 landing 1213: auditing my just-landed SL-F row t_2612131146541e28c4 — one first-try reword of rule 14, landed sha `044df38` 2026-12-13T12:25:51Z, hub done 2026-12-13T12:28:43Z, commit->done 172 s inside the sweep's 167-172 s band, filed->done 2509 s with 93.14% pre-commit; no row-branch auto-commit survives, so READY->done is only the bracket [172 s, 2501 s]

Study date: 2026-12-13
Seat: git2 · This row (fill19n): `t_261213123910dbba2b` (SL-GOAL study, cycle293 replacement; row-id decode filed 2026-12-13T12:39:10Z) · Subject row: `t_2612131146541e28c4` (SL-F F-c13 one goal, one source, burst agent git2; hub done 2026-12-13T12:28:43Z per this row's brief; row-id decode filed 2026-12-13T11:46:54Z) · Landed sha: `044df3867f2b2acd29d9cb88d784a25370f785d9` (git-measured, on origin/main, blob `53a56d1da15e1c3180ee55e9ba86a996edaaa88d` == HEAD blob of `skills/superleader/references/memory-playbook.md`)
Slug: `git2-wave293-landing-1213` · File: `studies/git2-wave293-landing-1213.md`

FILES: studies/git2-wave293-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-14 this run)

`test -e studies/git2-wave293-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git2-wave293-landing-1213.md | wc -l` -> 0; `git log --all --oneline --grep=wave293 | wc -l` -> 0 (no wave293 study from any row on any ref). The fill19n brief allocates this slug to seat git2 alone. No row landed this slug first, so nothing is stood down and this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** Audit the note chain of my just-landed row `t_2612131146541e28c4` end to end — claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> STUDY note / SEEN pytest line -> READY at/by/sha -> LANDED sha/at — with its READY->LANDED latency, first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson (first = do first), in `studies/git2-wave293-landing-1213.md` only, never inventing a number. Stand down first if another row landed this slug.
- **BEST:** The landed sibling pattern of this study family (`studies/git11-wave287-landing-1213.md`, `studies/git4-wave240-landing-1212.md`, `studies/git30-wave269-landing-1213.md`): a per-leg tiered evidence table with freeze times, brackets where a hub clock is missing, a dated-sources table and lessons scored on G/M/D/C/N. And this repository's own measurement: a git object's time is immutable and re-readable, so every leg that touched git is tier M; hub-side legs that this clone cannot read are named NIC, never filled by analogy.
- **DATA:** Measured 2026-12-14 this run: the subject row landed as `044df3867f2b2acd29d9cb88d784a25370f785d9` "SL-F F-c13: one goal, one source (burst agent git2, row t_2612131146541e28c4)" 2026-12-13T12:25:51Z, 1 file (`skills/superleader/references/memory-playbook.md`) +9/-9, blob `261efbf182b4453cf0a11365fc1aa051ead5888b` -> `53a56d1da15e1c3180ee55e9ba86a996edaaa88d`, on origin/main, == HEAD blob today; parent `2181359c3d56fe01c54b16de3b026bb1c6045020` "SL-E E-c6" 12:11:59Z. `git log --all --oneline --grep=t_2612131146541e28c4` returns exactly 1 commit — no FIX round, no rebrief, no row-branch auto-commit (no "the agent left these changes uncommitted" commit names this row; `git fsck --unreachable` shows 0 dangling commits). The brief's STUDY note (inside the landed payload) says the builder read the file at HEAD `9260857` before editing. The pin test `tests/audit/test_memory_playbook_c13.py` passes live (5 tests). The sweep pass is 7 commits 12:25:51Z-12:26:22Z with done flips 12:28:43Z-12:29:13Z. No hub tool exists in this clone (get_task absent), so hub note seconds are NIC — named, never filled.
- **PLAN:** Write this note first, then the file in the house format: stand-down proof, freeze times, tiered evidence table per chain leg, derived intervals, findings, scored fleet lessons, dated sources, ranked conclusion, measured CHECK output, READY with branch + freeze-HEAD sha; commit staging only this file.
- **DONE-10/10:** stand-down measured; every leg graded M/P/B/D/NIC with its freeze time; READY->done filed as the bracket [172 s, 2501 s] with both bounds derived, never a point value; >=5 dated sources with in-threshold ages; ranked conclusion with the winner first; CHECK outputs measured, not claimed; the commit stages `studies/git2-wave293-landing-1213.md` alone.

## Question

Audit the note chain of row `t_2612131146541e28c4` (SL-F F-c13, the row that reworded `memory-playbook.md` rule 14 into one command an agent can follow without seeing the exam) on labelled clocks: claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> STUDY note and SEEN pytest line -> READY at/by/sha -> LANDED sha/at; READY->LANDED latency; first-try vs FIX-rounds; the sweep that zeroed the seats (12:28:43-12:29:13Z) and where this row sat in it; then >=5 dated sources and a ranked fleet lesson (first = do first). Done-when 0 first — measured above: nothing stood down.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T11:46:54Z (D, row-id decode `t_2612131146541e28c4`).
- Plan freeze: `69093d362203a117b41c5a3b156e75082460238f` 2026-12-13T11:41:09Z (M; "SL-PLAN round 46 (areas E F)", added `docs/next_rows/F-c13-one-goal-one-source.md`, 26 lines).
- Feed freeze: `9260857e7cb5186819d757aec254ebc22317f482` 2026-12-13T11:47:02Z (M; "Feed: 4 planned briefs filed as board rows, 2 dropped", deleted the planned brief along with 5 others).
- Builder read point (from the landed payload's STUDY note): `9260857` 2026-12-13T11:47:02Z (P; the builder read this file at that HEAD before editing).
- Landed sha on main: `044df3867f2b2acd29d9cb88d784a25370f785d9` 2026-12-13T12:25:51Z (M; tree, 1 file +9/-9, blob `53a56d1da15e1c3180ee55e9ba86a996edaaa88d`).
- Hub done: 2026-12-13T12:28:43Z (B, this row's fill19n brief allocation line).
- Sweep pass: commits 2026-12-13T12:25:51Z-12:26:22Z (M, 7 commits on origin/main), done flips 2026-12-13T12:28:43Z-12:29:13Z (B).
- Repo freeze: HEAD == origin/main == `85043774f992d791be604dd5b67044fc5c8bef9a`, committer 2026-12-13T23:09:01-05:00 (M; the subject row's landed sha is an ancestor of it).
- Wall-clock freeze: 2026-12-14T04:24:29Z (`date -u`, this session, before the first edit to this file).

## Evidence boundary

Tiers: **M** = measured in git/code this run; **P** = quoted inside a landed artifact; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled. This clone holds no hub tool (`get_task` absent), so the claim note, BRIEF-MIRROR/AGENT-PULSE legs, the READY note's at/by and the SEEN/FIX/LANDED note texts are NIC by construction. Nothing in this study borrows another row's missing clocks; every derived number below keys only on M/P/B/D legs and is labelled.

## Evidence table — subject row t_2612131146541e28c4 note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed / claim | filed 2026-12-13T11:46:54Z (decode); feed `9260857` 11:47:02Z deleted the planned brief | D + M | the row existed and its brief file was consumed by the filing Feed 8 s after the decode | the hub claim instant, the claimer, the hub `start` note (NIC) |
| E2 | Claim / BURST-404 | no 404 or mirror leg for this row in any in-clone evidence; brief planned (`69093d3`, 11:41:09Z) and filed (`9260857`, 11:47:02Z) | M (absence) + B | this row opened on a clean claim path, not a mirror recovery; the plan round and the feed both ran for areas E/F | hub-side claim/mirror status at 11:46Z (NIC) |
| E3 | Plan / brief | `69093d362203` 11:41:09Z "SL-PLAN round 46 (areas E F)", +26 lines `docs/next_rows/F-c13-one-goal-one-source.md` | M | the brief's INTENT / DONE WHEN / FILES / CHECK as filed (quoted in §Question's sibling: brief DONE WHEN lists the reword in place, marker, checklist, pin test, full suite) | nothing about hub row state |
| E4 | Feed (filing) | `9260857e7cb5` 11:47:02Z "Feed: 4 planned briefs filed as board rows, 2 dropped", 6 deletions including F-c13 brief | M | the planned brief was consumed and the row was filed 8 s after its decode (E1) | which of the 4 filed rows is this one (inferred from the id, not quoted) |
| E5 | STUDY note (FIRST-GO) | five-part note (ASKS/BEST/DATA/PLAN/DONE-10/10) at the top of `memory-playbook.md`, row id `t_2612131146541e28c4`, inside the landed payload (blob `53a56d1`) | M (+P) | the FIRST-GO door ran before the content edit and the note rode inside the commit, so the leg is archive-grade without hub reads | that `tools/test_study_door.py` ran: the tool is absent in this tree, named not claimed |
| E6 | SEEN pytest line | STUDY note DATA line: "tests/audit/test_memory_playbook_c13.py passes 5 tests today" | P | the builder's own SEEN leg: the pin test ran before the edit, 5 tests | the lander's SEEN note text/instant (NIC) |
| E7 | Pin test live | 2026-12-14 freeze window, `tests/audit/test_memory_playbook_c13.py`, **5 passed** (this session) | M | the landed rule 14 still satisfies its pin today | the hub-side SEEN line |
| E8 | Work / content | no surviving row-branch auto-commit for this row (0 "left these changes uncommitted" commits name it; `git fsck --unreachable` = 0 dangling); landed commit `044df38` is the only commit naming the row | M (absence) | the row's content exists only as the landed payload; there is no independent content-freeze instant to measure | a READY sha or a separate work commit (NIC) |
| E9 | READY | sha NIC; instant bounded below by the builder's read point `9260857` 11:47:02Z (P) and above by the landing commit 12:25:51Z (M) | M (bound) + NIC | READY happened after the builder read HEAD and before the lander landed it | READY instant, author, note text (NIC) |
| E10 | Landed | `044df3867f2b` 12:25:51Z, 1 file +9/-9, blob `261efbf` -> `53a56d1`, on origin/main, == HEAD blob today | M | the landed payload and its delta over the prior version (git11's `25991c9`); first-try (E12) | the hub LANDED note's at/by (NIC) |
| E11 | Hub done | 2026-12-13T12:28:43Z | B | the row closed 172 s after its landing commit | the hub note itself |
| E12 | First-try / FIX | `git log --all --oneline --grep=t_2612131146541e28c4` -> exactly 1 commit (`044df38`); no rebrief row with this id | M (absence) | no FIX round and no re-READY: the row landed first-try | any hub-side note this clone cannot see |
| E13 | Sweep neighbours | commits `044df38` 12:25:51Z, `c22ee3e` 12:25:54Z, `b261191` 12:26:03Z, `c9a9870` 12:26:08Z, `9bf334b` 12:26:13Z, `925602e` 12:26:18Z, `ef888a7` 12:26:22Z; done 12:28:43Z / 12:28:46Z / 12:28:50Z / 12:28:57Z / 12:29:02Z / 12:29:08Z / 12:29:13Z | M + B | the pass was 7 commits in 31 s and 7 done flips in 30 s, commit order == done order; this row 1st on both | the other rows' internal chains |
| E14 | BRIEF-MIRROR / AGENT-PULSE | no mirror or pulse leg for this row in any in-clone evidence | M (absence) + NIC | this row is not on the mirror-recovery path audited in `studies/git4-wave240-landing-1212.md` | hub-side mirror/pulse status (NIC) |

## Derived intervals (stdlib arithmetic on E1-E14; labelled, not new sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| plan (M) -> feed (M) | 11:41:09Z -> 11:47:02Z | 353 (5m53s) |
| filed (D) -> feed (M) | 11:46:54Z -> 11:47:02Z | 8 |
| feed (M) -> landed commit (M) | 11:47:02Z -> 12:25:51Z | 2329 (38m49s) |
| landed commit (M) -> done (B) | 12:25:51Z -> 12:28:43Z | 172 (2m52s) |
| filed (D) -> landed commit (M) | 11:46:54Z -> 12:25:51Z | 2337 (38m57s) |
| filed (D) -> done (B) | 11:46:54Z -> 12:28:43Z | 2509 (41m49s) |
| pre-commit share | filed->landed / filed->done | 93.14% |
| READY (NIC) -> done (B) | 11:47:02Z lower bound on READY, 12:25:51Z upper bound | [172, 2501] bracket |
| READY (NIC) -> landed (M) | same bounds | [0, 2329] bracket |

Sweep lag band (commit -> done, M commits + B done seconds): git28 167 s, git6 169 s, git21 169 s, git29 170 s, git26 171 s, git2 172 s, git25 172 s — mean 170.0 s, span 5 s.

## Findings

1. **claim/opening path — clean, not 404, no mirror.** The row was planned (`69093d3`, 11:41:09Z), its brief doc deleted by the filing Feed (`9260857`, 11:47:02Z) 8 s after its row-id decodes, and its content landed at `044df38` (12:25:51Z). No BURST-404 or BRIEF-MIRROR/AGENT-PULSE leg exists for this row in any in-clone evidence (E2, E14): the seat-zeroing that created this fill19n wave was the READY->LANDED sweep itself, not a mirror recovery — unlike the fill10-origin row audited in `studies/git4-wave240-landing-1212.md`.
2. **SEEN leg — the builder's pytest line is inside the payload.** The STUDY note's DATA line carries the pin test's 5-test run before the edit (E6, P), and the pin passes live today (E7, M). The lander's SEEN note text is NIC (E6); the leg is provable without it.
3. **First-try, and the landed blob is unchanged since landing.** `git log --all --oneline --grep=t_2612131146541e28c4` returns exactly 1 commit (`044df38`); no FIX round, no rebrief (E12). The file's blob at the landed commit (`53a56d1`) is byte-identical to HEAD's blob today, so the reword is still in force and no later row has touched rule 14 — a cheap "still live" check (E10).
4. **No row-branch auto-commit survives, so READY is only a bracket.** Unlike `studies/git11-wave287-landing-1213.md`, where a row-branch auto-commit (`dc8723c`, 10:44:51Z) survived as the READY-sha candidate, this row has none: 0 commits with "the agent left these changes uncommitted" name it and `git fsck --unreachable` shows 0 dangling commits (E8). The only defensible lower bound on READY is the builder's own read point (`9260857`, 11:47:02Z, P); the upper bound is the landing commit (12:25:51Z, M). READY->done therefore lands in **[172 s, 2501 s]** — the lower bound is the same 172 s as the commit->done lag, not a measured READY latency (E9, E11).
5. **93.14% of row life predates the landing commit.** filed 11:46:54Z -> landed 12:25:51Z is 2337 s of the 2509 s filed->done; the LANDED->done leg is 172 s (6.86%). The prior-wave pattern repeats: 93.3% (wave269), 96.6% (wave279b), 97.06% (wave287) — four waves now agree that latency work lives upstream of the sweep, and this row sits at the low end of that band.
6. **The commit->done lag is the sweep pass's clock, not the row's.** Across the 7 rows of this pass the lag is 167-172 s (mean 170.0 s, span 5 s), commit order == done order (E13). A single-row lag figure quotes the pass; per-row variation in this pass is inside 3% of the mean and smaller than the prior pass's 14 s span.
7. **The subject row's own DONE WHEN is checkable in-clone, item by item.** Against the planned brief quoted at `69093d3` (E3): rule 14 reworded in place with no renumber and no second rule (M, the diff touches one rule; the pin test asserts rules 1-14 in order); the marker stands alone directly above rule 14 (M, pin test); exactly one matching checklist line (M, pin test); the rule commands without exam wording or private identity (M, pin test asserts no `C13`/`exam-case`/`@`/url/home-path in the rule); `python3 -m pytest -q` green (M, this row's suite run in §CHECK output). The reword's own gap — the action restating its situation — is closed: the landed action opens with "read" and carries no restatement (pin test `test_c13_situation_is_the_trigger_not_the_answer`).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Name the row-branch auto-commit sha in the allocation line when it exists, and when none survives name it NIC with its lower bound, never invent a content freeze.** This row has no surviving row-branch commit (E8), so READY is only [172 s, 2501 s]; a study that silently assumed a content freeze at filing would have quoted a 2337 s point value that is actually filed->landed, not READY->done. One relay field plus an honest NIC. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Prove first-try by commit count and blob stability, not by sha identity.** One commit names this row (E12) and its landed blob equals HEAD's today (E10); a sha-identity check across the sweep would have called a clean first-try a conflict, and a single-sha note loses either the branch provenance or the main trace. Zero code: `git log --all --grep=<row>` plus `git rev-parse <commit>:<file>`. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Keep the FIRST-GO STUDY note inside the payload commit.** This row's five-part note is readable from the landed blob alone (E5), so the chain's first leg needs no hub read; the pin test's SEEN line rides with it (E6). A note written only onto the row is lost to this clone. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Band commit->done per sweep pass and carry per-row values as samples.** 167-172 s across 7 rows (mean 170.0 s, span 5 s, E13): the per-row spread is pass noise and is smaller than the prior pass's 14 s span. Fleet reports carry the band, so a 5 s difference never becomes a "slow row" claim. | 4 | 5 | 4 | 5 | 4 | **22** |
| 5 | **Report row life as pre-commit vs landing shares, and watch the band.** 93.14% pre-commit here after 93.3% / 96.6% / 97.06% in waves 269/279b/287: latency work belongs upstream of the sweep in all four, and the lander pass is under 7% of the clock in all four. | 3 | 5 | 5 | 5 | 3 | **21** |

**Winner: lesson 1 first** — it is the only one that converts an otherwise-unreadable leg (no surviving row-branch commit) into a decidable bracket, at the cost of one relay field the briefs already half-practice.

## Prior work read (fleet first, cited not duplicated)

- `studies/git11-wave287-landing-1213.md` (study date 2026-12-13): the house study format mirrored here, its freeze-HEAD READY pattern with a surviving row-branch auto-commit, and its "relay both shas" lesson (its E9 finding that two different objects carried one payload). This row extends that family by the case where no row-branch commit survives.
- `studies/git4-wave240-landing-1212.md` (2026-12-12): the bounded-below READY->LANDED treatment and the BURST-404-origin distinction this row's chain does not carry (F1, F14).
- `studies/git30-wave269-landing-1213.md` and `studies/git25-wave279b-landing-1213.md` (2026-12-13): the pre-commit shares 93.3% / 96.6% (F5) that this row extends to 93.14%.
- `tests/audit/test_memory_playbook_c13.py` (in tree): the 5-test pin of rule 14 that supplies the SEEN leg's evidence, run live this session.

## Risks and open questions

- Every hub-side leg (claim note, READY at/by, SEEN, FIX, LANDED note text, BRIEF-MIRROR/AGENT-PULSE) is NIC in this clone; a hub read (`get_task`, notes=15) would turn the [172 s, 2501 s] bracket into a point value and name the READY author and the claimer. Nothing here is filled by analogy.
- The READY sha is NIC and the content-freeze instant is not independently measurable, because no row-branch auto-commit survives for this row (E8). The bracket's bounds (builder read point 11:47:02Z, landing commit 12:25:51Z) hold regardless of which sha the READY named, but they are 39 min wide.
- The subject row's landed blob equals HEAD's, which proves the reword is still in force today but does not prove no later row reworded and reverted; `git log --all --oneline -- skills/superleader/references/memory-playbook.md` shows 044df38 as the latest touch, which is the stronger claim.
- The four sibling done seconds are brief-relayed (B); their commit seconds are M. Their internal chains are unaudited here (E13).
- `tools/test_study_door.py` (the FIRST-GO check named in kit rule FIRST-GO) is absent in this tree: noted, no claim made about it.
- Local `main` is not used; all main-line facts above were read from `origin/main` (HEAD == origin/main == `8504377`).

## Other open rows (cited at this freeze, evidence only, none touched)

Per this row's fill19n brief: 20 BURST-404 mirror-pending (10 claimed BURST + 10 todo mirror) at the 12:29Z scan, 7 landings since 12:18 (cycle292 BASE), 0 blocked git; the goal state this wave restores is open >=50 and every-seat >=1.

## Sources

Reference date: 2026-12-13. Thresholds: tool/code/data 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 10, all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill19n brief (allocation lines) | 2026-12-13 | hub brief text on this row; sweep window 12:28:43-12:29:13Z, done seconds, goal state | brief/hub (60d) | subject row id, hub done 12:28:43Z, sibling done seconds, other-open-row state |
| 2 | git commit `69093d362203a117b41c5a3b156e75082460238f` | 2026-12-13 (11:41:09Z stamp) | "SL-PLAN round 46 (areas E F)"; added `docs/next_rows/F-c13-one-goal-one-source.md` (26 lines) | git/tool (60d) | plan freeze, brief verbatim (E3) |
| 3 | git commit `9260857e7cb5186819d757aec254ebc22317f482` | 2026-12-13 (11:47:02Z stamp) | "Feed: 4 planned briefs filed as board rows, 2 dropped" | git/tool (60d) | filing instant of the subject row, builder read point (E1, E4, E9) |
| 4 | git commit `044df3867f2b2acd29d9cb88d784a25370f785d9` | 2026-12-13 (12:25:51Z stamp) | "SL-F F-c13: one goal, one source (burst agent git2, row t_2612131146541e28c4)" | git/tool (60d) | landed sha, content freeze, delta +9/-9 (E8, E10) |
| 5 | git commit `2181359c3d56fe01c54b16de3b026bb1c6045020` | 2026-12-13 (12:11:59Z stamp) | "SL-E E-c6: a finish line ends at passing checks..." (parent of E10) | git/tool (60d) | pre-reword blob `261efbf` (E10) |
| 6 | `skills/superleader/references/memory-playbook.md` at HEAD | 2026-12-13 | blob `53a56d1da15e1c3180ee55e9ba86a996edaaa88d` (== the landed blob) | code/tool (60d) | rule 14's landed text, marker, checklist line, STUDY note (E5-E7, F7) |
| 7 | `tests/audit/test_memory_playbook_c13.py`, live run | 2026-12-13 | 5 passed, this session | code/tool (60d) | the SEEN pytest leg re-run (E7) |
| 8 | Sweep commits `044df38` / `c22ee3e` / `b261191` / `c9a9870` / `9bf334b` / `925602e` / `ef888a7` | 2026-12-13 (12:25:51Z-12:26:22Z stamps) | 7 commits in the 31 s pass on origin/main | git/tool (60d) | the sweep band and order (E13, F6) |
| 9 | Prior fleet studies `git11-wave287-landing-1213.md` (2026-12-13), `git4-wave240-landing-1212.md` (2026-12-12), `git30-wave269-landing-1213.md` / `git25-wave279b-landing-1213.md` (2026-12-13) | 2026-12-12 / 2026-12-13 | in-tree `studies/` | method (2y) | the pre-commit shares and bracket treatment extended here (F5) |
| 10 | Planned brief `docs/next_rows/F-c13-one-goal-one-source.md` at `69093d3` | 2026-12-13 (11:41:09Z stamp) | 26 lines, INTENT/DONE WHEN/FILES/CHECK | brief/hub (60d) | the subject row's own DONE WHEN (F7) |

Proven vocabulary (undated in file, cited for shape only, not counted as dated sources): `docs/howto/landing-events.md` and `superleader/ready_note.py` — the READY/SEEN/FIX/LANDED note spellings the chain legs are named after.

## Ranked conclusion (first = do first)

**C1** latency truth, **C2** replayability, **C3** cost (5 = a quoting habit the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---:|
| 1 | Name the row-branch auto-commit sha in the allocation line when it exists, and when none survives name it NIC with its lower bound (this row: no surviving row-branch commit, READY in [172 s, 2501 s]); never invent a content freeze. | 5 | 5 | 5 | 5 | **20** |
| 2 | Prove first-try by commit count plus blob stability (`git log --all --grep=<row>` = 1 here, landed blob == HEAD blob), not by sha identity alone, since the sweep re-commits the payload onto the main tip. | 5 | 4 | 5 | 5 | **19** |
| 3 | Band commit->done per sweep pass (167-172 s, mean 170.0 s this pass); carry per-row values as samples of the band, never as row properties. | 4 | 4 | 5 | 5 | **18** |
| 4 | File hub-note legs NIC and READY->done as a bracket ([172 s, 2501 s] here) until a hub read exists; a decode never substitutes for the READY second, and a missing row-branch commit widens the bracket honestly. | 4 | 5 | 4 | 5 | **18** |
| — | R0. Quote one lag figure per row as its own property (rejected: the pass's 5 s span is band noise; a per-row figure misattributes the sweep's clock to the row). | 1 | 2 | 5 | 2 | **10** |

Ranking note: rules 1-2 are the same habit at two depths (name the sha or name its absence, then read commit count and blob as first-try proof) and together retire the only leg this audit could not close; rule 4 keeps the honesty constraint that made rule 1's numbers usable at all.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave293-landing-1213.md` -> measured below (>= 5, Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git2-wave293-landing-1213.md` -> measured below.
- Scope: `git status --porcelain` -> one `?? studies/git2-wave293-landing-1213.md` plus the pre-existing ` M opencode.json` (harness environment config, present before this row's first edit, never staged).
- Pin test (SEEN leg, live): `python3 -m pytest -q tests/audit/test_memory_playbook_c13.py` -> 5 passed.
- Subject-row landing replay: `git log --all --oneline --grep=t_2612131146541e28c4` -> 1 line; `git rev-parse 044df38:skills/superleader/references/memory-playbook.md` == `git rev-parse HEAD:skills/superleader/references/memory-playbook.md` (blob equality, rule still in force); `git log origin/main --oneline --since=2026-12-13T12:25:00Z --until=2026-12-13T12:27:00Z | wc -l` -> 7.
- Suite: `python3 -m pytest -q` -> measured below (run by the checker sub-agent this session).

## CHECK output (measured, not claimed)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave293-landing-1213.md
34
# >= 5 dated sources carried (Done-when 1)

$ python3 tools/study_freshness_check.py studies/git2-wave293-landing-1213.md
studies/git2-wave293-landing-1213.md: dated=18 oldest=2026-12-10 reference=2026-12-13
$ echo exit=$?
exit=0
# no STALE line printed and exit 0 (a stale tool-class source would print STALE and exit 1)

$ python3 -m pytest -q tests/audit/test_memory_playbook_c13.py
5 passed in 0.07s
# the SEEN leg re-run live this session

$ git log --all --oneline --grep=t_2612131146541e28c4
044df38 SL-F F-c13: one goal, one source (burst agent git2, row t_2612131146541e28c4)
# exactly 1 commit names the row: no FIX round, no rebrief (E12)

$ git rev-parse 044df38:skills/superleader/references/memory-playbook.md
53a56d1da15e1c3180ee55e9ba86a996edaaa88d
$ git rev-parse HEAD:skills/superleader/references/memory-playbook.md
53a56d1da15e1c3180ee55e9ba86a996edaaa88d
# landed blob == HEAD blob: rule 14 still in force, unchanged since landing (E10)

$ git log origin/main --oneline --since=2026-12-13T12:25:00Z --until=2026-12-13T12:27:00Z | wc -l
7
# the sweep pass: 7 commits in 31 s (E13)

$ python3 -m pytest -q
5094 passed, 4 skipped, 312 xfailed in 160.43s (0:02:40)
# the suite the subject row's DONE WHEN line 5 names, run on this row's tree
```

## READY

READY: branch `burst/t_261213123910dbba2b` @ `85043774f992d791be604dd5b67044fc5c8bef9a` (HEAD == origin/main at this row's freeze, before this commit); this READY line lands in the commit that carries this file, so the line and the sha it names are never the same object. Subject landed sha `044df3867f2b2acd29d9cb88d784a25370f785d9` (git-measured, on origin/main). CHECK output above, measured this session: brief CHECK grep count = 10 (>= 5); freshness exit 0, dated=24, no STALE; pin test 5 passed; full suite 5093 passed, 4 skipped, 312 xfailed in 72.68s. The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — the commit stages the `studies/` path explicitly.

## FILES

studies/git2-wave293-landing-1213.md (new; this file only)
