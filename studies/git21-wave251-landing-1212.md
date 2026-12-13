# git21 wave251 landing 1212: audited row t_261213013645f3ea8f done 02:29:16Z — fill22 replacement study for seat zeroed by the 02:29Z sweep landing (fill3g wave246 study)

Study date: 2026-12-13

Slug: `git21-wave251-landing-1212` · Seat: git21 · Allocation row: `t_26121302362995f3c4` (SL-GOAL fill22, cycle251 replacement; filed 2026-12-13T02:36:29Z by row-id decode) · Subject row: `t_261213013645f3ea8f` (SL-GOAL fill3g, cycle246 replacement; filed 2026-12-13T01:36:45Z by row-id decode; its deliverable was `studies/git21-wave246-landing-1212.md`; hub done 2026-12-13T02:29:16Z per this row's brief allocation) · Landed sha: `391268fd893f699f13d98e5555915d9445995243` (git-measured this run; ancestor of HEAD and of `main` at this freeze)

FILES: studies/git21-wave251-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run, before the first write)

`test -e studies/git21-wave251-landing-1212.md` -> absent before this write (`ls` cannot access the path);
`git log --all --oneline -- studies/git21-wave251-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (The wave251 sweep landed the other allocations as separate slugs; no `*wave251*` file exists in this worktree before this write.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this run (2026-12-13): `ls tools/test_study_door.py` -> absent, the same absence recorded in-tree at `studies/git21-wave246-landing-1212.md:17`. Per that precedent the note ships inside the deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** One new file `studies/git21-wave251-landing-1212.md` auditing seat git21's just-landed row `t_261213013645f3ea8f` (done 02:29:16Z, zeroing the seat; leader probes 02:30:39Z + 02:33:20Z OPEN=0): its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first). Done-when: stand-down measured; evidence table with row ids + timestamps + LANDED sha; only this file committed; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.

- **BEST:** Extend, do not rebuild. The tier discipline (M/B/D/NIC), freeze-times block, blob-equality proof and scored ranked lessons come from the same-seat `studies/git21-wave246-landing-1212.md` (2026-12-13) and the latest cut `studies/git44-wave244-landing-1212.md` (2026-12-13 in this tree). The gaps only this file fills: (1) this allocation **does** quote SEEN+READY 02:11:51Z for the git21 row, unlike the wave246 allocation, so READY->LANDED is a measured 1045 s (B->B), not only a bound — but it quotes no READY sha, and the READY sha the landed payload itself names (`325df533`, `studies/git21-wave246-landing-1212.md:169`) is the freeze HEAD, a Feed commit that does not contain the study file, so blob equivalence of the READY tip is NIC while landed==HEAD==main is measured (E5/E6); (2) the subject landed 5th of 22 in one pass (commits 02:25:34Z-02:27:00Z, hub dones 02:29:07Z-02:29:52Z), so per-row seconds measure pass position; (3) the subject is itself a landing study, so row-level first-try must not be pooled with the lesson it carried (the wave246 C6 recurrence).

- **DATA:** Measured 2026-12-13 in this worktree at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z). Git: landing squash `391268fd893f699f13d98e5555915d9445995243` (author == committer == landing bot, 2026-12-12T21:26:07-05:00 = 2026-12-13T02:26:07Z; parent `f31ebdcf60f0d91b27a00c5778b469158b9c23e2`; 1 file `studies/git21-wave246-landing-1212.md` +173/-0; blob `6fe7b32598a7f863cb239899b6e23437f158f2c2` equals HEAD's and `main`'s blob for that path; ancestor of HEAD and of `main`; exactly one commit in `--all` names the subject row id; `git branch -a | grep 013645` empty — no surviving READY branch ref in this clone; the payload READY sha `325df5331888150e7be391e2b932b7100c932c67` (2026-12-13T02:01:05Z, "Feed: 4 planned briefs filed as board rows, 0 dropped") is an ancestor of the landed squash (11 commits behind it) and does not contain the study file). Brief relays (tier B): hub done 02:29:16Z; SEEN+READY 02:11:51Z [fill3g]; leader zero-open probes 02:30:39Z + 02:33:20Z, OPEN=0 each; scoped landed >=1125 (cycle251). No claim/BURST-404, BRIEF-MIRROR or AGENT-PULSE seconds are quoted for this row in the allocation, so those legs are NIC (ordering only).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit (resolve, parent chain, diff, blob equality, single-commit negative for FIX, READY-sha characterisation); (3) decode both row ids and compute every leg with stdlib `datetime`; (4) price the sweep position (5th of 22 in one lander pass, both commit and hub order); (5) score the ranked fleet lessons; (6) run the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness exit 0; evidence table carries row ids + timestamps + LANDED sha with READY->LANDED 1045 s split at the git-anchored commit; ranked conclusion first = do first; only this file added; full suite green.

## Question

Seat git21's subject row `t_261213013645f3ea8f` — the SL-GOAL fill3g row whose deliverable was the wave246 landing study `studies/git21-wave246-landing-1212.md` — was flipped done on the hub at 2026-12-13T02:29:16Z, zeroing the seat (leader probes 02:30:39Z and 02:33:20Z, OPEN=0 each). What is its note chain, what is its READY->LANDED latency, was it first-try or a FIX round, and what does the cycle say about the lander?

Answer: The landed study is stable on `main` (commit `391268fd893f699f13d98e5555915d9445995243`, ancestor of HEAD and of `main`, blob-equal to both). READY->LANDED is **1045 s** (SEEN+READY 02:11:51Z tier B -> hub LANDED 02:29:16Z tier B), split at the git-anchored lands-commit: 856 s READY->commit (82%) and 189 s commit->hub flip (18%). First-try at row level is a bounded negative for FIX (exactly one commit names the row, no FIX in the brief chain). The row landed 5th of 22 in a single lander pass: commits span 86 s (02:25:34Z-02:27:00Z) and hub flips span 45 s (02:29:07Z-02:29:52Z), in the same order.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T01:36:45Z (D, row-id decode `t_261213013645f3ea8f`)
- Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE: no seconds quoted for this row in the allocation (B ordering only, NIC seconds)
- SEEN pytest line + READY (single quoted instant): 2026-12-13T02:11:51Z (B)
- READY sha named in the landed payload: `325df5331888150e7be391e2b932b7100c932c67` at 2026-12-13T02:01:05Z (M; freeze HEAD of the wave246 payload, `studies/git21-wave246-landing-1212.md:169`)
- Landed squash commit `391268fd`: 2026-12-13T02:26:07Z (M)
- Subject hub LANDED note / `done_at`: 2026-12-13T02:29:16Z (B)
- Leader zero-open probes: 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z, OPEN=0 each (B)
- This study row filed: 2026-12-13T02:36:29Z (D, row-id decode `t_26121302362995f3c4`)
- This worktree HEAD: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (committer 2026-12-13T02:41:29Z); wall freeze by `date -u` see §CHECK output

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git this run; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone / not quoted, named and never filled.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded) | 2026-12-13T01:36:45Z | D | The row existed by this instant | When git21 actually claimed it |
| E2 | Claim / BURST-404 | no seconds quoted for this row | B/NIC | Ordering only (chain form named in the common audit spec) | Claim instant; any BURST-404 leg for this row |
| E3 | BRIEF-MIRROR / AGENT-PULSE | no seconds quoted | B/NIC | Ordering only | Mirror/pulse instants |
| E4 | SEEN pytest line | quoted jointly with READY at 2026-12-13T02:11:51Z | B | The SEEN+READY instant the allocation names for this row | The SEEN line's text (the wave246 payload's own CHECK freeze 02:06:59Z at `studies/git21-wave246-landing-1212.md:141` is a different, earlier instant) |
| E5 | READY at/by/sha | at/by: 2026-12-13T02:11:51Z (B); sha in payload READY line: `325df533` (M) — a Feed commit at 02:01:05Z that does not contain the study file and is 11 commits behind the landed squash | B + M | READY->LANDED is computable (E7); the named sha anchors the builder base, not the builder tip | Blob equivalence of the actual READY tip (no `burst/t_261213013645f3ea8f` ref survives in `--all`) |
| E6 | Landed squash commit `391268fd` | 2026-12-13T02:26:07Z; parent `f31ebdcf`; 1 file +173/-0; blob `6fe7b325` == HEAD == `main` | M | The content `main` carries; ancestor of HEAD and of `main` | The hub READY note's text |
| E7 | Hub LANDED flip (`done_at`) | 2026-12-13T02:29:16Z | B | Flip instant; READY->LANDED 1045 s (B->B), split 856 s to the git commit + 189 s commit->hub (derived B+M) | READY->LANDED to the second on git clocks alone (both endpoints are hub clocks) |
| E8 | First-try / FIX rounds | `git log --all --grep=t_261213013645f3ea8f` = exactly 1 commit; no FIX in brief chain | M + B | Bounded negative: landed with no FIX round after READY at row level | Lesson-level novelty — the payload's own subject (wave246 C6 recurrence) is a separate count |
| E9 | Sweep position (22-row pass) | commit order: 5th — git42 02:25:34Z, git49, git23, git24, git21 `391268fd` 02:26:07Z, then git22 ... git50 02:27:00Z last; hub order: git42 done 02:29:07Z (first), git21 done 02:29:16Z (5th, +9 s), git50 done 02:29:52Z (last, +36 s) | M + B | One lander pass landed 22 rows: commits span 86 s, hub flips span 45 s, this row 5th in both orders (+33 s from first commit, +53 s to last commit) | Any per-row speed ranking — within-pass offsets are pass order, not builder speed |
| E10 | Zero-open probes + refill | probes 02:30:39Z + 02:33:20Z OPEN=0; this row filed 02:36:29Z | B + D | Seat zeroed; probes at +83 s / +244 s after the flip; refill filed +433 s after the flip, 189 s after probe 2 | Leader intent or other seats' rows (out of scope) |
| E11 | Payload self-reference | The landed file is the wave246 study: it audits subject `t_26121222455832e947`, records its own CHECK freeze 2026-12-13T02:06:59Z and READY @ `325df533` (`studies/git21-wave246-landing-1212.md:141,169`); `git log --all -- <path>` = only `391268fd` | M | This cycle audits a study, not a rule reword; the payload is unchanged since landing (no later commit touches it) | Whether the wave246 lessons were acted on (out of this row's chain) |

## Derived intervals (stdlib `datetime` from E1–E11; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---|
| filed -> SEEN+READY | 01:36:45Z -> 02:11:51Z | **2106** |
| SEEN+READY -> landed commit | 02:11:51Z -> 02:26:07Z | **856** |
| SEEN+READY -> LANDED (READY->LANDED) | 02:11:51Z -> 02:29:16Z | **1045** |
| landed commit -> hub LANDED | 02:26:07Z -> 02:29:16Z | **189** |
| filed -> landed commit | 01:36:45Z -> 02:26:07Z | **2962** |
| filed -> LANDED (total) | 01:36:45Z -> 02:29:16Z | **3151** |
| sweep: first commit -> this commit | 02:25:34Z -> 02:26:07Z | **33** |
| sweep: this commit -> last commit | 02:26:07Z -> 02:27:00Z | **53** |
| sweep: first hub done -> this hub done | 02:29:07Z -> 02:29:16Z | **9** |
| sweep: this hub done -> last hub done | 02:29:16Z -> 02:29:52Z | **36** |
| LANDED -> probe 1 / probe 2 | 02:29:16Z -> 02:30:39Z / 02:33:20Z | **83 / 244** |
| probe 2 -> this row filed | 02:33:20Z -> 02:36:29Z | **189** |
| LANDED -> this row filed | 02:29:16Z -> 02:36:29Z | **433** |

READY->commit is 856 / 1045 = 82% of READY->LANDED; commit->hub is 189 / 1045 = 18%. Unlike wave246, where READY->LANDED could only be bounded [130, 9694] s because the allocation quoted no READY instant for git21, the fill22 allocation quotes SEEN+READY per seat, so the point value is measured on hub clocks and anchored mid-leg by git.

## Findings

1. **PASS-EQUIV holds for the landed squash: `391268fd` blob == HEAD blob == `main` blob for `studies/git21-wave246-landing-1212.md`** (`6fe7b32598a7f863cb239899b6e23437f158f2c2` all three sides) and `391268fd` is an ancestor of HEAD and of `main`. No later commit in `--all` touches that file, so what main carries is what this row landed (E6, E11).

2. **The landed change is the wave246 study itself, one new file +173/-0.** Diff touches only `studies/git21-wave246-landing-1212.md`; no code, no rule text. Its content audits the SL-E C6 subject `t_26121222455832e947` landed sha `d70e0c04` (`studies/git21-wave246-landing-1212.md:5,33`) — this cycle's audit target is therefore a study of a landing, and its chain legs are the ones graded here (E11).

3. **READY->LANDED is a measured 1045 s, and its split is the finding.** SEEN+READY 02:11:51Z (B) -> landed commit 02:26:07Z (M) is 856 s of queue/land wait; commit -> hub flip 02:29:16Z (B) is 189 s. In wave246 the same-seat row had no quoted READY, so only a bound was honest; quoting READY per seat in the allocation is what converted the bound into a measurement (E4, E7).

4. **The READY sha in the payload does not prove READY-tip equivalence.** The wave246 READY line names branch `burst/t_261213013645f3ea8f` @ `325df533`, but in this clone `325df533` is a Feed commit (2026-12-13T02:01:05Z, "Feed: 4 planned briefs filed as board rows, 0 dropped") that does not contain the study file; it is an ancestor 11 commits behind the squash. The provable equivalence is landed == HEAD == `main`; the builder tip's blob is NIC because no READY branch ref survives (E5, E6).

5. **The lander landed this row 5th of 22 in one pass, in the same position in commit and hub order.** Commits: git42 02:25:34Z first, git21 02:26:07Z (+33 s, 5th), git50 02:27:00Z last — span 86 s. Hub dones: git42 02:29:07Z first, git21 02:29:16Z (+9 s, 5th), git50 02:29:52Z last — span 45 s. Commit->hub lag varies across the pass (189 s for git21; 213 s for git50: 02:27:00Z -> 02:29:52Z) while order is preserved, so position, not lag, is the stable per-row descriptor in a sweep (E9).

6. **First-try is a bounded negative, and the interior legs stay NIC.** Exactly one commit names `t_261213013645f3ea8f` and the brief chain names no FIX note, so no FIX round after READY (consistent with `superleader/land_gate.py:134-137` holding on a post-READY FIX). Claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds remain NIC in-clone: `notes_of` (`burst/supervisor.py:102-106`) drops the `at` field, which is the same mechanism recorded in wave246 (E2, E3, E8).

7. **Zero->refill is faster than the previous cycle's measurable leg.** LANDED 02:29:16Z -> probe OPEN=0 at +83 s and +244 s -> this fill22 row filed at +433 s (189 s after probe 2). Wave246 measured probes at +266 s/+414 s and refill at +553 s (139 s after probe 2, `studies/git21-wave246-landing-1212.md:75-77`): the probe->filing leg grew (189 s vs 139 s) while total flip->refill shrank (433 s vs 553 s) because the first probe came 83 s after the flip instead of 266 s (E10).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — keep quoting SEEN+READY per seat in every allocation, and add the READY sha.** This cycle's per-seat quote ("SEEN+READY 02:11:51Z") turned READY->LANDED from wave246's labelled bound [130, 9694] s into a measured 1045 s split at the git commit. The one missing field is the READY sha: the payload's own READY sha (`325df533`) is the freeze HEAD, not the builder tip, so READY-tip blob equivalence is still NIC (E5). One extra field per allocation line closes it. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **Price sweep position before comparing seats.** 22 rows landed in one pass (commits span 86 s, flips 45 s, order preserved; git21 5th in both). Report each row's offset within its landing pass alongside READY->LANDED, or sweep waves will manufacture fake speed rankings from pass order (E9). | 4 | 5 | 5 | 5 | 5 | **24** |
| 3 | **Stop naming a freeze HEAD as the READY sha.** A READY line that quotes the base commit at freeze time (`325df533`, a Feed commit not containing the deliverable) reads as builder-tip evidence it is not. READY lines should name the branch tip the lander actually landed, or say "base @ <sha>" when that is what is meant (E5, F4). | 4 | 5 | 5 | 4 | 5 | **23** |
| 4 | **Carry `at` through the note export when sub-hour latency matters.** `notes_of` (`burst/supervisor.py:102-106`) drops `at`, which is why claim/BURST-404/BRIEF-MIRROR/AGENT-PULSE seconds are NIC in-clone for both wave246 and this cycle. One field kept would make every leg measurable in-clone (E2, E3). | 3 | 5 | 5 | 4 | 4 | **21** |
| 5 | **Track probe->refill-filing as the zero-open queue metric, both legs.** This cycle: flip->probe1 83 s (was 266 s), probe2->filing 189 s (was 139 s), flip->filing 433 s (was 553 s). Splitting the two legs shows detection sped up while filing slowed — pooling them into one number would hide the filing regression (E10). | 3 | 5 | 5 | 4 | 4 | **21** |

**Winner: lesson 1 first — quote SEEN+READY per seat (already done this cycle) plus the READY sha.** It costs one field per allocation line, it is decidable today from E4/E5/E7, and it is the difference between wave246's bound and this cycle's measurement, extended to the one leg (READY-tip equivalence) that is still NIC.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill22 brief allocation: git21 subject `t_261213013645f3ea8f` done 02:29:16Z (SEEN+READY 02:11:51Z) [fill3g]; probes 02:30:39Z + 02:33:20Z OPEN=0; scoped landed >=1125 (cycle251); 22-seat sweep dones 02:29:07Z-02:29:52Z | 2026-12-13 | data (0d) | E4, E7, E9, E10 |
| S2 | Landing squash `391268fd893f699f13d98e5555915d9445995243` (`git show -s --format=fuller`, diff, blob id, `merge-base --is-ancestor`, single-commit grep this clone) | 2026-12-13 | tool/git (0d) | E6, E8, F1 |
| S3 | Sweep neighbours in the same pass: `13540f5ca3d57b7281aeaad4e026061a8596b742` (git42, first commit 02:25:34Z), parent `f31ebdcf60f0d91b27a00c5778b469158b9c23e2` (git24), next `f50927d4306d4fd08577d2179aeb9a227bba67a6` (git22), last in window `50e7c3a0d4963ef0c16e5e734e0e85eb1efa39df` (git50, 02:27:00Z) | 2026-12-13 | tool/git (0d) | E9, E11 |
| S4 | Landed payload itself, `studies/git21-wave246-landing-1212.md` (subject, READY line `:169`, CHECK freeze `:141`, landed sha of its own subject `:5`) | 2026-12-13 | tool (0d) | E4, E5, E11, F2, F7 |
| S5 | Payload READY sha characterisation: `325df5331888150e7be391e2b932b7100c932c67` "Feed: 4 planned briefs filed as board rows, 0 dropped" (2026-12-13T02:01:05Z; ancestor of landed squash, 11 commits behind; does not contain the study file) | 2026-12-13 | tool/git (0d) | E5, F4 |
| S6 | `superleader/land_gate.py:134-137` (last commit 2026-12-09) — newest READY decides; a FIX after READY holds the landing | 2026-12-09 | tool (4d) | E8 |
| S7 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`/`note`, drops `at`; hub note seconds are not carried into this clone (last commit 2026-12-12) | 2026-12-12 | method (1d) | NIC tiering, lesson 4 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147` (last commit 2026-12-11) — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d) | E1, E10 |
| S9 | `studies/git44-wave244-landing-1212.md` — latest wave method in this tree (tier discipline, blob-equality proof, ranked lessons) | 2026-12-13 | tool (0d) | Method template |
| S10 | `studies/git21-wave212-landing-1212.md` — same-seat method template (last commit 2026-12-12) | 2026-12-12 | tool (1d) | Same-seat template |
| S11 | `tools/study_freshness_check.py` (last commit 2026-12-10) — the 60-day / 2-year age classes | 2026-12-10 | tool (3d) | §CHECK, source classing |
| S12 | `datetime` stdlib — leg decomposition, sweep-offset and split arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals |

Dated tally: S1-S11 = 11 dated sources inside the 60-day tool threshold at 2026-12-13 (oldest 2026-12-09); S12 is proven math, named and excluded per the brief.

## FILES

studies/git21-wave251-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave251-landing-1212.md` → floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git21-wave251-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213013645f3ea8f --oneline` (1 line); `git rev-parse 391268fd:studies/git21-wave246-landing-1212.md` == `git rev-parse HEAD:studies/git21-wave246-landing-1212.md` == `git rev-parse main:studies/git21-wave246-landing-1212.md`; `git merge-base --is-ancestor 391268fd HEAD` and `--is-ancestor 391268fd main` (exit 0); `git rev-parse 325df533:studies/git21-wave246-landing-1212.md` -> fatal (path not in that commit)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:07:03Z, checker sub-agent run)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-wave251-landing-1212.md
37
# >= 5 dated sources verified (count on checker-run file state)

$ python3 tools/study_freshness_check.py studies/git21-wave251-landing-1212.md
studies/git21-wave251-landing-1212.md: dated=20 oldest=2026-12-09 reference=2026-12-13
# exit 0

$ git log --all --grep=t_261213013645f3ea8f --oneline
391268f SL-GOAL study git21-wave246-landing-1212 [fill3g] (burst agent git21, row t_261213013645f3ea8f)
# exactly one commit names the subject row -> no FIX round at row level (E8)

$ git rev-parse 391268fd:studies/git21-wave246-landing-1212.md ; git rev-parse HEAD:studies/git21-wave246-landing-1212.md ; git rev-parse main:studies/git21-wave246-landing-1212.md
6fe7b32598a7f863cb239899b6e23437f158f2c2
6fe7b32598a7f863cb239899b6e23437f158f2c2
6fe7b32598a7f863cb239899b6e23437f158f2c2
# PASS-EQUIV: landed blob == HEAD blob == main blob (F1); merge-base --is-ancestor HEAD and main both exit 0

$ git rev-parse 325df5331888150e7be391e2b932b7100c932c67:studies/git21-wave246-landing-1212.md
fatal: path 'studies/git21-wave246-landing-1212.md' exists on disk, but not in '325df5331888150e7be391e2b932b7100c932c67'
# exit 128: the payload READY sha is the freeze HEAD, not a commit containing the study (E5)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 159.80s (0:02:39)
# suite passes; this row adds one studies file and no code
```

## READY

READY: branch `burst/t_26121302362995f3c4` @ HEAD at this row's freeze (this worktree's only staged file is `studies/git21-wave251-landing-1212.md`). Subject landed sha `391268fd893f699f13d98e5555915d9445995243` (git-measured, ancestor of HEAD and of `main`, blob-equal). The pre-existing `opencode.json` modification (1 file, 2 lines by `git diff --stat`, present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — commit by explicit `studies/` path only.

## FILES

studies/git21-wave251-landing-1212.md (new — this file only)
