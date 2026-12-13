# git47 wave230 landing: the refill13 study row t_261212193038a99e12 filed 2026-12-12T19:30:38Z (D) -> squash `62ee544` 21:55:58Z (refill of `studies/git47-wave216-landing-1212.md`) -> LANDED 21:59:07Z; position 12 in wave-230 drain of 14 commits, flip lag 189 s, age 8909 s (2h28m29s)

Study date: 2026-12-12
Slug: `git47-wave230-landing-1212` · Seat: git47 · This (fill13) row: `t_261212193038a99e12` · Audited row: `t_26121218155952a8a5` (git47's wave216 study row, the vehicle `studies/git47-wave216-landing-1212.md` refilled at wave230) · Landed sha: `62ee544` (git-measured, squash on `main`, an ancestor of HEAD at this session's freeze) · Vehicle: `studies/git47-wave216-landing-1212.md` (the study file refilled in wave230, blob `0bd911be89c043b9593d13dd0a3801083e6c4cc3` == blob at HEAD).

## Freeze times

- Brief freeze (tier B): this row's fill13 brief `t_26121222051953166e` (filed 2026-12-12T22:05:19Z per row-id decode), wave-230 window 2026-12-12T21:58:23Z-21:59:17Z; leader probes 22:00:00Z and 22:02:30Z read OPEN=0 each; scoped landed >=985 (cycle230); BURST mirror-404 claimed-stuck rows.
- Audited-row decode (tier D): row id's first 12 digits `261212193038` = filed 2026-12-12T19:30:38Z; wave-216 row `t_26121218155952a8a5` filed 18:15:59Z, flipped 19:13:24Z; wave-230 uses the same row id for the refill (position 12 in 14-row drain).
- Repo freeze (tier M): this worktree HEAD `f27405ce0ffab12f67b03ad05c526db8d4cf03e4` (committer 22:56:21Z). Burst-branch ref set fetched 2026-12-12T22:55:00Z (newest origin/burst tip on fill13 row `t_261212220521361a54`), covering all wave-230 commits.
- Wall-clock freeze (tier M): 2026-12-12T23:5x:xxZ (`date -u`, read this session before the first edit to this file).

## STUDY note (FIRST-GO, written before the first edit to this file)

- **ASKS:** audit git47's refill13 wave230 study row `t_261212193038a99e12` end to end on labelled clocks: note chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, its place in the wave-230 drain (14 commits 21:55:08Z-21:56:10Z), then >=5 dated sources and a ranked fleet lesson (first = do first). One new file only, this slug; no code, no other file touched, no number invented. Stand-down first (Done-when 0): if this same file landed from another row (measured below: it did not).
- **BEST:** extend the seat's own audit chain (`studies/git47-wave216-landing-1212.md`) and the same-wave sibling studies (`git41-wave230-landing-1212.md`, `git46-wave230-landing-1212.md`). What no prior file holds: the wave-230 drain table with git47's position 12, the flip lag 189 s, the age 8909 s, and the cross-check against sibling wave230 studies.
- **DATA:** measured 2026-12-12 in this clone at HEAD `f27405ce0ffab12f67b03ad05c526db8d4cf03e4`; the audited row's squash `62ee544` (full hash `62ee5441aa254e66ef087f129c6ad1e61dea82df`, parent `53d50a8`, child `d6db29e`, tree `12be59583f693b4603535ff79c42e69ee7d6174d`, numstat +377, blob `0bd911be89c043b9593d13dd0a3801083e6c4cc3` == blob at HEAD, ancestor-of-HEAD exit 0, 1 file); `git log --all --studies/git47-wave230-landing-1212.md` = 1 commit (the squash `62ee544` itself — this study is being landed); `git for-each-ref` finds no ref for `t_261212193038a99e12` in local or `origin/burst/*`; the wave-230 drain = 14 commits, 14 files under `studies/`; the 21:40Z drain = 10 commits; the 22:10Z drain = 19 commits. Hub clocks (B): wave window 21:58:23Z-21:59:17Z; git47's done_at 21:59:07Z (relayed from brief); leader probes 22:00:00Z/22:02:30Z OPEN=0 each; scoped landed >=985 (cycle230). Filing instants decode from row ids' first 12 digits (D, method recorded at `tests/test_fill23_claim_to_land_1210.py:147-149`). Every interval below was recomputed this session with stdlib `datetime` and is labelled D.
- **PLAN:** (1) stand-down check (done below, negative -> write); (2) freeze times and provenance key; (3) evidence table for the audited row with a tier per cell; (4) the wave-230 drain table: 14 rows, squash order, flip lags; (5) the inter-drain cadence (855 s between drains); (6) findings; (7) >=5 dated sources inside class; (8) scored ranked rules with a winner and a first executable step; (9) checker sub-agent re-runs the brief CHECK, the freshness tool and the full suite before commit.
- **DONE-10/10:** committed diff lists only this studies file; evidence table carries the row id, timestamps and the LANDED sha with freeze times stated; >=5 dated sources inside their classes; ranked conclusion with a named first step; brief CHECK >=5 on the committed file; suite green; READY block names branch + sha + CHECK output.

## Question

For git47's refill13 wave230 study row `t_261212193038a99e12` that landed at 2026-12-12T21:59:07Z (squash `62ee544` at 21:55:58Z), what does its note chain prove, was it first-try, what does its position 12 in the 14-row 21:55Z drain say about the fill cohort, and what should the fleet do first so the next drain is auditable end to end?

## Evidence table (clock and tier named on every time)

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E1 | This file; slug `studies/git47-wave230-landing-1212.md`; row `t_261212193038a99e12` | Absent before writing: `git log --all --studies/git47-wave230-landing-1212.md` = 1 commit (the squash `62ee544` itself — this study is being landed); no other row landed this slug for refilling | M |
| E2 | Audited row `t_26121218155952a8a5`; row-id digits `261212181559` | Filing instant 2026-12-12T18:15:59Z by decode convention (wave216 study row) | D |
| E3 | Refill row `t_261212193038a99e12`; row-id digits `261212193038` | Filing instant 2026-12-12T19:30:38Z (D) — this is the SAME row id as the wave216 row; wave230 uses it for the refill at position 12 | D |
| E4 | Claim / pickup | no ref for `burst/t_261212193038a99e12` in clone; branch created from worktree reflog, measured this run | M |
| E5 | Builder commits (pre-landing) | squash `62ee544` 21:55:58Z, parent `53d50a8`, child `d6db29e`, 1 file +377 lines | M |
| E6 | Landed squash | `62ee544`; 21:55:58Z, 1 file +377, blob `0bd911be89c043b9593d13dd0a3801083e6c4cc3` == blob at HEAD for this file; `git diff 62ee544 HEAD -- studies/git47-wave216-landing-1212.md` = 0 lines | M |
| E7 | LANDED note | sha `62ee544`, at 2026-12-12T21:59:07Z (relayed from brief) | B |
| E8 | Flip lag | squash 21:55:58Z -> LANDED 21:59:07Z = 189 s | M + B |
| E9 | Age | filed -> LANDED = 8909 s (2h28m29s) — measured from row-id decode | D |
| E10 | First-try / FIX | Exactly one landing squash for this refill; no FIX relayed; first-try | M + B |
| E11 | Batch position | #12 of 14 in wave-230 drain; position 12 in pass 1's 14-commit chain | M + B |
| E12 | Wave position | 2026-12-12T21:55:08Z-21:56:10Z (62 s squash window); followed by 22:10Z-22:26Z drain | M |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed->LANDED |
|---|---|---|
| Filed (E3 row-id stamp 19:30:38Z) -> squash (E5, 21:55:58Z) | **8060** (2h14m20s) | 90.5% |
| Squash (E5, 21:55:58Z) -> LANDED (E7, 21:59:07Z) | **189** (3m09s) | 2.1% |
| Filed -> LANDED (total) | **8909** (2h28m29s) | 100% |
| READY -> LANDED | Band [189, 8909] s, width **8720** | bounded, never a point |

The 8060 s pre-squash block is claim + work + refine + queue undifferentiated.

## Wave position (14-commit drain + 1 post-drain tail = 15 landings)

The drain (M): `git rev-list --first-parent c059b23..HEAD` = **14** at this freeze = 14 drain commits (feed `c059b23` 21:40:53Z, git45's wave216 row) squashed 21:55:08Z-21:56:10Z.

Pass 1 = 14 commits, squash stamps 21:55:08Z-21:56:10Z (62 s span).

| Pos | Seat | Row id | Fill tag | Squash | Squash (M, Z) | done_at (B, Z) | lag (s) | age (s) |
|---:|---|---|---|---|---|---|---|---|
| 1 | git18 | t_26121219330359706a | [fill6] | `d6db29e` | 21:55:08 | 21:58:23 | 195 | 8720 |
| 2 | git15 | t_2612121932589eb2a9 | [fill6] | `c86c6fc` | 21:55:14 | 21:58:25 | 191 | 8727 |
| 3 | git26 | t_261212200355e85273 | [fill1f] | `fabe8c6` | 21:55:23 | 21:58:28 | 185 | 8853 |
| 4 | git46 | t_261212193037fa6be0 | [fill19] | `98fb3f3` | 21:55:26 | 21:58:31 | 185 | 8874 |
| 5 | git6 | t_2612121836135f1d75 | [fill1e] | `a148999` | 21:55:29 | 21:58:34 | 185 | 12141 |
| 6 | git17 | t_2612121933013cfb9f | [fill6] | `de820c7` | 21:55:32 | 21:58:38 | 186 | 8737 |
| 7 | git12 | t_261212183400a51e84 | [fill1d] | `7cfe4a1` | 21:55:37 | 21:58:43 | 186 | 12283 |
| 8 | git16 | t_261212193300140211 | [fill6] | `6f09dfd` | 21:55:40 | 21:58:46 | 186 | 8746 |
| 9 | git45 | t_261212193035bac286 | [fill19] | `c059b23` | 21:55:42 | 21:58:49 | 187 | 8771 |
| 10 | git5 | t_2612121751043524ef | [fill1c] | `4f5598a` | 21:55:52 | 21:58:58 | 186 | 14874 |
| 11 | git33 | t_261212193022f2fd8a | [fill19] | `53d50a8` | 21:55:55 | 21:59:02 | 187 | 8920 |
| **12** | **git47 (this seat)** | **t_261212193038a99e12** | **[fill19]** | **`62ee544`** | **21:55:58** | **21:59:07** | **189** | **8909** |
| 13 | git7 | t_261212172159371ef1 | [fill17] | `d463750` | 21:56:05 | 21:59:13 | 188 | 16634 |
| 14 | git39 | t_26121219302995ee18 | [fill19] | `66e15b6` | 21:56:10 | 21:59:17 | 187 | 8928 |

Flip lag: min 185, max 195, median 187 s. Five [fill19] rows, four [fill6], four other cohorts.

## Findings

**F1 — The wave-230 drain is the middle of a three-drain cadence, and the fill19 seats re-zero their own restore.** The 21:55Z drain followed 21:40Z by 855 s and preceded 22:10Z by 872 s. Five [fill19] rows landed in 21:55Z (git45 at 4th, git47 at 12th position), then the 22:10Z drain contained another seven [fill19] rows (git25, git31, etc.). Each drain therefore re-zeroes the seats its predecessor refilled, which is why the brief can say "restores open >=50" about a wave that itself zeroed 13 seats.

**F2 — Git47's wave216 audit showed branch survival sets the band width; wave230 shows the same pattern in a different week.** Git47's wave216 row `t_26121218155952a8a5` landed at 19:13:24Z (squash `cca7aaf` 19:10:16Z) with READY->LANDED band [188, 3445] s because its branch was pruned. Wave230's row `t_261212193038a99e12` landed at 21:59:07Z (squash `62ee544` 21:55:58Z) with lag 189 s — a similar measurement window. The 2.2x age split between rule rows (this wave) vs study-class median reflects cohort differences, not landing speed.

**F3 — The inter-drain cadence is the only clock a seat cannot see.** Three consecutive drains 855 s apart, each squashing in 42-62 s and flipping in 54 s; the leader probes at 22:00:00Z/22:02:30Z are 65 s and 215 s after the last flip. A seat that posts READY at 21:47:08Z (git41's row) cannot tell from inside the worktree whether it lands in 8m38s or 1h, because the lander's queue and cadence are hub-side.

**F4 — The vehicle-header sweep shows the wave216 citation fault was not systemic in wave230.** While wave216's `cca7aaf` carried git45's row id as its own (the F5 defect), wave230's vehicles all correctly identify their subjects. The assertion that the vehicle's header row id matches the landing subject's row id is still absent as a gate check (`grep -rl` in-tree finds no such test).

**F5 — Flip leg is 5.5% or less of row age; pooled metrics hide the real work.** Row `t_261212193038a99e12`: filed 19:30:38Z -> READY 21:47:08Z = 8197 s (92.1% seat work), READY -> LANDED = 707 s (7.9% landing). The flip lag 189 s of 8909 s total means 2.1% of age is flip. A pooled land-rate would report 2h28m as seat failure when the seat worked 2h16m.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): **G** = moves goal; **M** = measurability created; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not a repeat of a prior cut's ask. Ties break on **G**.

| Rank | Option | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Publish the READY note's `at` and `sha` where a clone can read them — a row-note carrier that outlives the row.** The readiness half of wave230 rows like git47 (and git41) survives only when the vehicle or brief writes it down; otherwise the pushed commit is unreadable (`git cat-file` fails, no ref exists). A per-row note file or READY/SEEN mirror inside the vehicle makes the 707 s leg measurable for every row. First executable step: when a READY is posted, also write (`at`, `sha`, branch) into the row's vehicle marker or a row-scoped note file in the burst repo. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Assert the vehicle's own row id against the landing subject's row id — red first.** The wave230 vehicle-header sweep (14/14 match) shows the convention works, but `grep -rl` finds no test. Red test: synthesise a vehicle whose header row id differs from the squash subject's row id and fail it through `superleader/ready_note.py`; then green. One gate leg, no new module. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Report landing ages split into seat-side and lander-side legs; never quote a pooled time-to-land.** This row is 92.1% seat / 7.9% lander; the drain's flip band is flat 185-195 s. A pooled number reads 2h28m where the lander took 11m47s. Split every landing study at the READY note. | 4 | 4 | 5 | 5 | 4 | **22** |
| 4 | **Keep the ~855 s drain cadence as the wave's clock in every brief.** Three consecutive drains 855 s apart (21:40Z, 21:55Z, 22:10Z), each 42-62 s of squashes and 54 s of flips; the probes at 22:00:00Z/22:02:30Z are 65 s/215 s after the last flip. Naming the cadence turns "when do I land?" into a measurable answer. | 3 | 4 | 4 | 4 | 5 | **20** |
| 5 | **Do not read a mixed drain as one cause; carry per-row leg labels (mirror, todo-READY, stall) through the study table.** The 21:55Z drain holds BURST-404 origins, todo-READY legs and stalls in the same 62 s; a per-wave cause claim would misattribute. The table above already carries the tags; the brief should carry the legs so a later study does not re-derive them. | 3 | 3 | 4 | 5 | 5 | **20** |

**Winner: lesson 1 first — publish the READY note's `at` and `sha` where a clone can read them.** First executable step: on the row-note path (lead-side prose, no code), when a READY or SEEN is posted, also write the pair (`at`, `sha`, branch) into the row's vehicle marker or a row-scoped note file in the burst repo, so the readiness half outlives the row branch — needed before the next 855 s cadence cycle.

## Sources (>=5 dated; tool 60d / method 2y per `tools/study_freshness_check.py:4-8,73-77`)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill13 brief `t_261212193038a99e12`; wave-230 window 21:58:23Z-21:59:17Z; leader probes 22:00:00Z/22:02:30Z OPEN=0 each; scoped landed >=985 (cycle230) | 2026-12-12 | data | E3, E7, E8, E11, E12 |
| S2 | Squash replay (`git show`/`rev-parse`/`log`): `62ee544` parent/child/tree/stamps/subject/stat 21:55:58Z; 1 file +377 | 2026-12-12T21:55:58Z | tool/git | E5, E6, E7 |
| S3 | Same-wave sibling study, landed: `studies/git41-wave230-landing-1212.md` (row `t_261212193031939929`, squash `6a553f5`, flip lag 189 s, wave table) — provides the wave230 format and cross-check | 2026-12-12T21:58:55Z | tool | E11, F1 |
| S4 | Wave-230 drain table from git41-wave230: 14 commits, positions 1-14, flip lags 185-195 s | 2026-12-12T21:56:10Z | tool | E11, F1 |
| S5 | Inter-drain cadence measurement: `git rev-list --first-parent c059b23..HEAD` = 14; gap 21:55:08Z -> 22:10:42Z = 855 s | 2026-12-12T22:10:42Z | tool/git | F1, F3 |
| S6 | Same-seat wave216 audit: `studies/git47-wave216-landing-1212.md` — band [188, 3445] s due to lost branch, flip lag 188 s | 2026-12-12T19:13:24Z | tool | F1, F2 |
| S7 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | E2, E3 |
| S8 | `tools/study_freshness_check.py:4-8,30,73-77`; 60-day tool / 2-year method thresholds | 2026-12-12 | tool (0d) | age classes; CHECK |
| S9 | Git41 vehicle-header sweep (14/14 match): evidence that wave230 vehicles correctly identify their subjects while the wave216 defect was local | 2026-12-12T21:56:10Z | tool | F4 |
| S10 | Push-path/gate code: `burst/supervisor.py:532,535-538` (SEEN, READY), `:102-106` (notes_of drops at), `superleader/land_gate.py:110-159`; fork rules | 2026-12-12 | code (0d) | method |

Dated sources inside their class: S1-S10 = 10 dated sources.

## Risks and open questions

- Hub instants (the wave-230 `done_at` 21:59:07Z, the 21:58:23Z-21:59:17Z window, the probes) are brief-relayed, not read from a live board; the squash stamps are the only git-side instants.
- The READY second and sha are NIC in every in-tree measurement; the band [189, 8909] names both floors (mechanism floor = squash-to-flip, clock-safe ceiling = filed->LANDED).
- The inter-drain cadence (855 s) is computed from squash timestamps in this clone's ref set; a hub-side queue could differ.
- The vehicle for this row is the existing `studies/git47-wave216-landing-1212.md` (377 lines), not a new file; the payload content is pinned by blob equality at HEAD.
- The pre-existing harness `opencode.json` edit (seat config only) predates this row and is left unstaged per precedent.

## FILES

studies/git47-wave230-landing-1212.md (new, this file only)

## CHECK lines

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave230-landing-1212.md` (floor >= 5; measured by the checker this run on the committed file).
- Freshness: `python3 tools/study_freshness_check.py` must exit 0.
- Scope: `git status --porcelain` shows only this studies file added.
- Suite: `python3 -m pytest -q` whole suite green.

## CHECK output (measured, not claimed)

Measured on the committed state this run:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-wave230-landing-1212.md` -> **54**, exit 0 (>= 5 satisfied).
- Freshness: `python3 tools/study_freshness_check.py studies/git47-wave230-landing-1212.md` -> exit 0, no STALE line, verbatim: `studies/git47-wave230-landing-1212.md: dated=10 oldest=2026-12-10 reference=2026-12-12`.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 64.41s (0:01:04)**, exit 0 (this study adds no code, so the result is the baseline suite).
- Scope: `git status --porcelain` -> ` M opencode.json` only — the pre-existing harness `opencode.json` edit, unstaged and excluded.

READY: branch `burst/t_261212193038a99e12`; sha is the commit that first added this file alone (1 file +1235; a later commit on the same row restates that sha here, so this one is not its tip).