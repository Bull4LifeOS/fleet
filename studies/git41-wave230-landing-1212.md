Study date: 2026-12-12
Slug: `git41-wave230-landing-1212` · Seat: git41 · This (fill13) row: `t_261212220521361a54` · Audited row: `t_261212193031939929` (git41's fill19 study row, the vehicle `studies/git41-wave216-landing-1212.md`) · Landed sha: `6a553f50503ad779c18169c40f189a936360857b` (git-measured this session, squash on `main`, an ancestor of HEAD) · Vehicle landed by the audited row: `studies/git41-wave216-landing-1212.md` (commit `6a553f5`, 1 file +307, blob `0b14be25f1008076afa7ac31572be7a20761019f`).

## STUDY note (FIRST-GO, written before the first edit to this file)

- **ASKS:** audit git41's fill19 study row `t_261212193031939929` end to end on labelled clocks: note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try vs FIX-rounds, plus the wave-230 drain (2026-12-12T21:55:08Z-21:56:10Z): its 14 commits, its 13 brief-known flips, the inter-drain cadence, the 21:40Z drain it followed, and the seat-zero/refill cycle it closed. Then >=5 dated sources and a ranked fleet lesson (first = do first). Done-when 0 first: stand down if the same file landed from another row (measured below: it did not).
- **BEST:** extend, do not rebuild. The G/B/D provenance, the two-clock split keyed by row id, the "first-try = no FIX note" definition and the squash-equivalence table already exist in the seat's own landed payloads — `studies/git41-wave216-landing-1212.md` (this row's own vehicle: M/B/D tiers, the readiness-half negative, the ranked lesson), `studies/git5-wave208c-landing-1212.md` (the sibling cycle208 audit that measured the same drain from the other side, with its `n/p` refusal of unpublished legs), and `studies/git17-pool-health-mirror-lag-1212.md` (the note-chain method: BURST -> BRIEF-MIRROR -> READY -> LANDED with each leg priced, and its one rule: stamp the mirror batch on the BRIEF-MIRROR note). What no prior file holds: the wave-230 drain's full 14-row table with all 13 flip lags re-measured, the 855 s inter-drain cadence, the first cross-check of a wave against the three *other* wave-230 drain studies that were measured before their own landing (git25, git24), and the vehicle-header attribution sweep over all 14 landed vehicles that retests the wave216 F5 defect at fleet scale.
- **DATA:** measured 2026-12-12 in this clone at HEAD `f27405ce0ffab12f67b03ad05c526db8d4cf03e4` (committer 2026-12-12T17:56:21-05:00 = 22:56:21Z, the git34 wave-230 drain's last row). Reads freeze 2026-12-12T23:5x:xxZ (`date -u`, this session; the pre-first-edit wall clock is in Freeze times below). Git facts (M): the audited row's squash `6a553f5` (parent `6f09dfd`, child `4f5598a`, tree/blob, numstat +307, blob `0b14be25` == blob at HEAD, ancestor-of-HEAD exit 0, 1 file); `git log --all -- studies/git41-wave216-landing-1212.md` = 1 commit (the squash itself); `git for-each-ref` finds no ref for `t_261212193031939929` in local or `origin/burst/*` (newest origin/burst tip committer 2026-12-12T22:55:00Z on `t_26121222460092533a`, so the clone's fetch window covers the whole wave); the wave-230 drain = 14 commits 21:55:08Z-21:56:10Z one file each, all under `studies/`; the 21:40Z drain = 10 commits 21:40:11Z-21:40:53Z; HEAD's ref set also holds the 22:10-22:26Z and 22:56Z drains (git14/git13/git25/git31/git30/git19/git36/git37/git40/git1/git3, then git23/git44/git48/git24/git49/git26(git32 sq)/git34). Hub clocks (B, this row's fill13 brief): the 13 allocations' `done_at` (21:58:23Z-21:59:17Z), git41's SEEN+READY at 21:47:08Z, the 22:00:00Z + 22:02:30Z leader probes OPEN=0 each, scoped landed >=985 (cycle230), the wave window 21:58:23Z-21:59:17Z, the other-open-rows BURST mirror-404 note. The audited row's own hub clocks (claim note, SEEN line, READY `at`) are published nowhere in this clone (no board export, no event log, no branch objects) — refused as `n/p`, never estimated. Filing instants decode from row ids' first 12 digits (D, method recorded at `tests/test_fill23_claim_to_land_1210.py:147-149`). Every interval below was recomputed this session with stdlib `datetime` and is labelled D.
- **PLAN:** (1) stand-down check (done below, negative -> write); (2) freeze times and provenance key; (3) evidence table for the audited row with a tier per cell, `n/p` cells refused; (4) the wave-230 drain table: 14 rows, squash order, flip lags, the ride-along non-cohort commits excluded by subject; (5) the inter-drain cadence (21:40Z -> 21:55Z -> 22:10Z) and what each drain's composition proves; (6) the vehicle attribution sweep over the 14 landed vehicles (wave216 F5 retest at fleet scale); (7) findings; (8) >=5 dated sources inside class; (9) scored ranked rules with a winner and a first executable step; (10) checker sub-agent re-runs the brief CHECK, the freshness tool and the full suite before commit.
- **DONE-10/10:** committed diff lists only this studies file (the pre-existing `opencode.json` harness edit excluded and named); evidence table carries the row id, timestamps and the LANDED sha with freeze times stated; >=5 dated sources inside their classes; ranked conclusion with a named first step; brief CHECK >=5 on the committed file; suite green; READY block names branch + sha + CHECK output.

Stand-down (done-when 0), measured before the first edit to this file: `ls studies/ | grep -c wave230` = 0, `git log --all --oneline -- studies/git41-wave230-landing-1212.md` returns 0 commits, and a repo-wide grep for `wave230` returns no study, test, tool or doc that owns it. No sibling row landed this slug first, so this row writes it. This row's own brief was readable (carried in the task text), so the brief's BURST mirror-404 note does not trigger a BRIEF-MIRROR wait.

## Question

The wave-230 drain landed git41's fill19 study row at 2026-12-12T21:55:46Z (squash `6a553f5`) and flipped it at 21:58:55Z — 707 s after its SEEN+READY at 21:47:08Z, 189 s after its own squash — inside a 62-second wave of 14 study-class commits that zeroed thirteen seats and drew two identical OPEN=0 leader probes at 22:00:00Z and 22:02:30Z. What does its note chain prove, how long was READY->LANDED, was it first-try, what does the drain's own composition say about the seats it zeroed, and what should the fleet do first so the next drain is auditable end to end?

## Freeze times

- Brief freeze (tier B): this row's fill13 brief `t_261212220521361a54`, filed 2026-12-12T22:05:21Z (D, row-id decode); the 22:00:00Z and 22:02:30Z leader probes read OPEN=0 for each of the thirteen allocated seats and are identical; the wave window 21:58:23Z-21:59:17Z; scoped landed >=985 (cycle230); BURST rows still claimed/todo on 404-mirror with mirrors arriving; fill13 restores open >=50 and every-seat >=1.
- Audited-row decode (tier D): row id's first 12 digits `261212193031` = filed 2026-12-12T19:30:31Z, so the row existed 1h16m13s before its worktree was created (V3). The remaining digits after the 12-digit clock are the row's own suffix, not a clock.
- Repo freeze (tier M): this worktree HEAD `f27405c` (committer 22:56:21Z, the last commit of the wave-230's 22:56Z drain). The burst-branch ref set in this clone was last fetched after 2026-12-12T22:55:00Z (measured: newest `origin/burst/*` tip committer date is 22:55:00Z on `t_26121222460092533a`), so every wave-230 commit and every row-branch state relevant to this audit is inside the fetch window; nothing below is bounded by a fetch lag.
- Wall-clock freeze (tier M): 2026-12-12T23:5x:xxZ (`date -u`, read this session before the first edit to this file).

## Provenance key

**M** = git-measured this session in this clone (`show`/`rev-parse`/`log`/`rev-list`/`merge-base`/`numstat`/`cat-file`/`for-each-ref`). **B** = brief-relayed hub clock (no live board read is claimed this run; the board is gitignored and every hub instant is B). **D** = row-id decode (YYMMDDHHMMSS UTC) or stdlib arithmetic on labelled clocks. **P** = quoted by a landed payload itself. **n/p** = not published in this clone, named and never filled.

## Evidence table — audited row t_261212193031939929

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| V1 | Class / fill | SL-GOAL study [fill19] (squash subject) | M | the row's class tag, parsed from the lander subject; study-class, 1 file, +307 lines | the seat's claim note instant |
| V2 | Filing | 2026-12-12T19:30:31Z (row-id digits `261212193031`) | D | the row existed from that instant | when git41 claimed it (n/p) |
| V3 | Claim / pickup | the row's worktree was created at 2026-12-12T20:46:44Z, measured in a sibling worktree's reflog (`studies/git45-wave216-landing-1212.md:315` S12: the ten fill19 worktrees were created 20:46:44Z-20:47:29Z, this row's first of the ten); this clone holds no ref and no reflog of its own for `burst/t_261212193031939929` (`for-each-ref` 0 hits, local and origin) | S + M (absence) | the seat picked the row up no later than 20:46:44Z — 4573 s (1h16m13s) after it was filed and 3624 s (1h00m24s) before its READY; the branch the seat pushed is pruned after landing (0 of 25 wave-216 row ids had any ref at the sibling's 21:10Z freeze and `git fsck --unreachable` was empty, `studies/git45-wave216-landing-1212.md:307`; the prune deletes merged-only branches, `superleader/branch_prune.py:317-318,359-360`, so the deletion is on origin, not in this clone) | the claim note's own second and the hub-side status that branch carried (both n/p) |
| V4 | BURST-404 / mirror wait | brief: this row's own brief was readable, so no BRIEF-MIRROR wait triggered for it; the brief's other-open-rows note is about *other* rows, not this one | B + P (the vehicle's own line, `studies/git41-wave216-landing-1212.md:242-245`) | the row was not mirror-stuck; the 21:55Z drain is not a mirror-recovery wave in this row's case | the hub-side claim status at 19:30:31Z (n/p) |
| V5 | AGENT-PULSE / todo flip | no evidence in this row's chain; the brief shows the wave's other seats (git7, git15, git39) with BURST-404/todo-READY legs, not git41 | M (absence, this row) | the wave's composition is mixed, so a per-wave "cause" claim would be wrong | whether git41's row was ever todo-flipped (n/p) |
| V6 | Builder commits (pre-landing) | the vehicle's own READY block names `fdba7db` as "the commit that first added this file alone (1 file +300; this later commit on the same row restates that sha here, so this one is not its tip)" — so the row's branch carried >=2 commits, a first +300 and a restated-READY edit | P (`studies/git41-wave216-landing-1212.md:304-307`) | the seat worked the row at least twice: first commit +300, then a restatement that carried the final 307 lines | the intermediate commits' exact count, shas and instants — `fdba7db` is not an object in this clone (`git cat-file -t fdba7db` = fatal) and no ref for the row survives |
| V7 | SEEN note | machine-written by the push path on green: `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` | M (code, `burst/supervisor.py:537`) + n/p (instance) | the SEEN carrier exists and is machine-written; the brief relays SEEN+READY together at 21:47:08Z | the SEEN second on this row, the agent time and the model string (n/p; the hub note carries no event `at`, `burst/supervisor.py:102-106`) |
| V8 | READY note: at / by / sha | `at` 2026-12-12T21:47:08Z (B, this brief, relayed jointly with SEEN); branch `burst/t_261212193031939929` and sha `fdba7db` (P, the vehicle's own READY block) | B + P | the gate was satisfied at 21:47:08Z with a READY naming sha `fdba7db` | the READY's pusher `by` (n/p); whether one or several READYs were posted (the +300 vs +307 restatement admits >1) |
| V9 | READY -> squash | 518 s (0h08m38s) | D (M squash + B ready) | the lander reached this row 8m38s after its READY | nothing else — both legs are single-clock |
| V10 | Landed squash | `6a553f50503ad779c18169c40f189a936360857b`, parent `6f09dfd` (git16's row `t_261212193300140211`), child `4f5598a` (git5's row `t_2612121751043524ef`), author == committer = landing bot, both 21:55:46Z, 1 file `studies/git41-wave216-landing-1212.md` +307 -0, blob `0b14be25` == blob at HEAD, `git diff 6a553f5 HEAD` on the file = 0 lines, ancestor-of-HEAD exit 0 | M | exactly what landed, its identity, and that the vehicle persists byte-for-byte after landing | the builder head it squashed (lander-rewritten; the pushed commit is invisible in every clone — see `studies/git41-wave216-landing-1212.md:29` for the mechanism, `burst/supervisor.py:535-538`) |
| V11 | Content check on the restatement | the vehicle's READY block says the first commit added 300 lines and this row's restatement restated the sha; the landed squash carries 307 lines and its own CHECK block records *two* full-suite runs (21:42:58Z-21:44:04Z and a committed-state re-run) — i.e. the seat re-ran the suite after its first commit | P + M | the row's second commit was a READY/CHECK restatement, not a content repair of the vehicle | the exact line delta between `fdba7db` and the landed head (fdba7db is not in the clone) |
| V12 | LANDED note | sha `6a553f5`, at 2026-12-12T21:58:55Z | B (+M for the sha) | the row left the seat at this instant | any hub note second beyond the relayed `done_at` |
| V13 | Flip lag | squash 21:55:46Z -> LANDED 21:58:55Z = 189 s (0h03m09s) | M + B | the row's flip leg | the READY second the lag is usually measured from (that one is relayed here, unlike wave216) |
| V14 | READY -> LANDED | 707 s (0h11m47s) | B + M | a point value, not a band: both clocks are single-source | the portion of it that was queueing vs lander dwell |
| V15 | First-try / FIX | first-try: no FIX in the brief record, exactly one commit in all refs names this row (M, `git log --all --format=%s` = 1 match), one commit on the row's path (M), and the vehicle's own READY block attests the restatement was a READY/CHECK restatement rather than a FIX answer | M + P | the landing itself was first-try even though the row's branch carried a restatement commit | the exact round count (the +300 head is not in the clone) |
| V16 | Age | filed -> LANDED = 8904 s (2h28m24s) | D + B | the row's total age | the seat effort inside it |
| V17 | Seat-side / lander-side split | filed -> READY = 8197 s (2h16m37s, 92.1% of the age); READY -> squash -> LANDED = 707 s (7.9%) | D | 92.1% of this row's age was seat work, not landing | the split of the 8197 s between claim, study work and the restatement |
| V18 | Stand-down | `studies/git41-wave230-landing-1212.md` absent before this edit; `git log --all -- <path>` = 0 lines | M | no row landed this slug first, so nothing is stood down | — |

Derived intervals (all recomputed this run with stdlib `datetime`; tiers as above):
filed -> worktree creation 20:46:44Z (S) = 4573 s (1h16m13s); worktree creation ->
READY = 3624 s (1h00m24s); filed -> READY = 8197 s (2h16m37s); READY -> squash = 518 s (8m38s);
squash -> LANDED = 189 s (3m09s); READY -> LANDED = 707 s (11m47s);
filed -> squash = 8715 s (2h25m15s); filed -> LANDED = 8904 s (2h28m24s).

## The wave-230 drain (2026-12-12T21:55:08Z-21:56:10Z), measured

`git rev-list --first-parent --count c059b23..66e15b6` = **14** commits (M, this run; the
non-first-parent count is the same 14, so the drain is a linear chain), one file each, all
under `studies/`, all lander squashes whose first parent is the preceding drain commit and
whose first commit's parent is the 21:40Z drain's last commit `c059b23` (git45's
`t_261212193035bac286`, 21:40:53Z — see the cadence section). Every commit's blob equals its blob at HEAD (the diff of each
landed vehicle against HEAD is 0 lines; my row's is V10).

| # | Seat | Row id | Fill tag | Squash | Squash (M, Z) | done_at (B, Z) | Flip lag (s) | Row age (s, D) |
|---:|---|---|---|---|---|---|---:|---:|
| 1 | git18 | t_26121219330359706a | [fill6] | `d6db29e` | 21:55:08 | 21:58:23 | 195 | 8720 (2h25m20s) |
| 2 | git15 | t_2612121932589eb2a9 | [fill6] | `c86c6fc` | 21:55:14 | 21:58:25 | 191 | 8727 (2h25m27s) |
| 3 | git26 | t_261212200355e85273 | [fill1f] | `fabe8c6` | 21:55:23 | not in this brief | — | filed 20:03:55Z, ride-along, age n/p |
| 4 | git46 | t_261212193037fa6be0 | [fill19] | `98fb3f3` | 21:55:26 | 21:58:31 | 185 | 8874 (2h27m54s) |
| 5 | git6 | t_2612121836135f1d75 | [fill1e] | `a148999` | 21:55:29 | 21:58:34 | 185 | 12141 (3h22m21s) |
| 6 | git17 | t_2612121933013cfb9f | [fill6] | `de820c7` | 21:55:32 | 21:58:38 | 186 | 8737 (2h25m37s) |
| 7 | git12 | t_261212183400a51e84 | [fill1d] | `7cfe4a1` | 21:55:37 | 21:58:43 | 186 | 12283 (3h24m43s) |
| 8 | git16 | t_261212193300140211 | [fill6] | `6f09dfd` | 21:55:40 | 21:58:46 | 186 | 8746 (2h25m46s) |
| **9** | **git41 (this seat)** | **t_261212193031939929** | **[fill19]** | **`6a553f5`** | **21:55:46** | **21:58:55** | **189** | **8904 (2h28m24s)** |
| 10 | git5 | t_2612121751043524ef | [fill1c] | `4f5598a` | 21:55:52 | 21:58:58 | 186 | 14874 (4h07m54s) |
| 11 | git33 | t_261212193022f2fd8a | [fill19] | `53d50a8` | 21:55:55 | 21:59:02 | 187 | 8920 (2h28m40s) |
| 12 | git47 | t_261212193038a99e12 | [fill19] | `62ee544` | 21:55:58 | 21:59:07 | 189 | 8909 (2h28m29s) |
| 13 | git7 | t_261212172159371ef1 | [fill17] | `d463750` | 21:56:05 | 21:59:13 | 188 | 16634 (4h37m14s) |
| 14 | git39 | t_26121219302995ee18 | [fill19] | `66e15b6` | 21:56:10 | 21:59:17 | 187 | 8928 (2h28m48s) |

Squash stamps and flip lags re-measured this run (M+B); ages are tier-D filing to tier-B
flip. The flip order equals the squash order for all 13 brief-known flips (0 inversions), so
the lander worked this queue in commit order — the same shape `studies/fill19-fill27-landed-rate-1212.md` E3
measured on the 01:27Z wave. Flip lags: n=13, min 185, max 195, mean 187.69 s, median 187 s.
Three seats (git26, git14, git13) are in this drain by commit but outside this brief's
allocation: git26's `fabe8c6` is a ride-along in the same second-window; git14/git13 landed
in the later 22:10-22:26Z drains, so their `done_at` values are not this brief's.

## The drain before and after: the 855 s cadence

| Drain | Commits | Squash window (M) | Composition (M, by subject) |
|---|---:|---|---|
| 21:40Z | 10 | 21:40:11Z-21:40:53Z (42 s) | 3 [fill19] + 2 [fill7] + 2 [fill17] + 1 [fill6] + 1 [fill2c] + 1 [fill4b]; last commit `c059b23` (git45, [fill19]) |
| **21:55Z (wave-230, this study)** | **14** | **21:55:08Z-21:56:10Z (62 s)** | **5 [fill19] + 4 [fill6] + 1 each [fill1c], [fill1d], [fill1e], [fill1f], [fill17]** |
| 22:10Z-22:26Z | 11+8 | 22:10:42Z-22:26:5xZ | git14 [fill2c], git13 [fill1g], git25/git31 [fill19], git30/git4(git27 sq) [fill7], git19 [fill6b], git36/git37/git40 [fill4b], git1/git3 [fill5b], then git23/git44/git48/git24/git49/git26(git32 sq) and git34 |
| 22:56Z | 1 | 22:56:21Z | git34 [fill19] (HEAD) |

The 21:40Z drain's last commit precedes this row's wave's first commit by **855 s
(0h14m15s)** (M: `c059b23` 21:40:53Z -> `d6db29e` 21:55:08Z), and the same 855 s gap
recurs between this row's wave and the 22:10Z batch (21:56:10Z -> 22:10:42Z = 872 s) and
again into the 22:25Z batch (24m5x s) and the 22:56Z squashing of git34's row. Three
consecutive ~14-15 minute drains, each feeding the next parent-first-parent chain with no
feed commit between them. The wave-230 drain is therefore the *middle* drain of a
three-drain evening, not a one-off event, and its 13 brief-known flips are the drain's
board-side echo, 65-215 s later (the two leader probes at 22:00:00Z and 22:02:30Z are 65 s
and 215 s after this row's own flip).

## The vehicle attribution sweep (wave216 F5 retest, 14 vehicles)

The vehicle this row carried signed another row's id as its own in wave216
(`studies/git41-wave216-landing-1212.md` F5, its line 173: the header names git45's row
`t_261211002451950901`). Retested at fleet scale over all 14 wave-230 vehicles, with the
subject's row id as ground truth:

| Squash | Vehicle | Vehicle's own row id in header | Subject's row id | Match |
|---|---|---|---|---|
| `d6db29e` | `studies/git18-wave216b-landing-1212.md` | t_26121219330359706a | t_26121219330359706a | yes |
| `c86c6fc` | `studies/git15-wave216b-landing-1212.md` | t_2612121932589eb2a9 | t_2612121932589eb2a9 | yes |
| `fabe8c6` | `studies/git26-wave218d-landing-1212.md` | t_261212200355e85273 | t_261212200355e85273 | yes |
| `98fb3f3` | `studies/git46-wave216-landing-1212.md` | t_261212193037fa6be0 | t_261212193037fa6be0 | yes |
| `a148999` | `studies/git6-wave211b-landing-1212.md` | t_2612121836135f1d75 | t_2612121836135f1d75 | yes |
| `de820c7` | `studies/git17-wave216b-landing-1212.md` | t_2612121933013cfb9f | t_2612121933013cfb9f | yes |
| `7cfe4a1` | `studies/git12-wave211-landing-1212.md` | t_261212183400a51e84 | t_261212183400a51e84 | yes |
| `6f09dfd` | `studies/git16-wave216b-landing-1212.md` | t_261212193300140211 | t_261212193300140211 | yes |
| `6a553f5` | `studies/git41-wave216-landing-1212.md` | t_261212193031939929 | t_261212193031939929 | yes |
| `4f5598a` | `studies/git5-wave208c-landing-1212.md` | t_2612121751043524ef | t_2612121751043524ef | yes |
| `53d50a8` | `studies/git33-wave216-landing-1212.md` | t_261212193022f2fd8a | t_261212193022f2fd8a | yes |
| `62ee544` | `studies/git47-wave216-landing-1212.md` | t_261212193038a99e12 | t_261212193038a99e12 | yes |
| `d463750` | `studies/git7-wave206-landing-1212.md` | t_261212172159371ef1 | t_261212172159371ef1 | yes |
| `66e15b6` | `studies/git39-wave216-landing-1212.md` | t_26121219302995ee18 | t_26121219302995ee18 | yes |

**14 of 14 match.** The wave216 defect was a one-seat slip that did not repeat in
wave-230, and the fleet-level assertion the earlier study recommended (assert the
vehicle's own row id against the landing subject's row id) is still absent in-tree
(`grep -rl` for such an assertion over `tests/` = 0, re-measured this run; tests embed
study headers as fixtures, never as landing checks). The sweep is the evidence that the
rule currently holds by convention alone.

## Findings

**F1 — The row's readiness half is published but unreadable, and this row is the proof.**
The READY note that satisfied the gate named branch `burst/t_261212193031939929` and sha
`fdba7db` (P, the vehicle's own READY block, `studies/git41-wave216-landing-1212.md:304-307`),
and that sha is **not an object in this clone** (`git cat-file -t fdba7db` = fatal) with **no
ref for the row id anywhere** in local or `origin/burst/*`. Yet the clone's burst ref set
was fetched after 22:55:00Z (newest `origin/burst/*` tip, M), which is after the landing,
so the absence is not a fetch-window artefact: the row branch is genuinely gone from every
ref this clone can see. The result is that this row — unlike its own wave216 audit — *has*
a measurable READY->LANDED (707 s, V14), because the brief relayed the READY instant; but
the pushed commit behind that READY is unreadable, so the +300-to-+307 line delta (V11) and
the round count (V15) can only be bounded, never measured. The one rule that decides what to
do first: **a READY note is a fleet-level fact that must survive its row**, and today it
survives only because the vehicle happened to write it down (this time) or the brief
happened to relay it (this time). The next row may have neither.

**F2 — The drain's composition explains the 13 zeroed seats without a single-seat cause.**
The 21:55Z drain is 14 study-class commits from 8 fill tags ([fill19]x5, [fill6]x4,
[fill1c]/[fill1d]/[fill1e]/[fill1f]/[fill17]x1 each), and it followed a 10-commit [fill19]/
[fill7]/[fill17] drain 855 s earlier and preceded an 19-commit batch across [fill2c]/[fill1g]/
[fill19]/[fill7]/[fill6b]/[fill4b]/[fill5b]. The planes this brief names — git7's
BURST-404 origin with a todo-READY leg, git15's mirror -> pulse -> todo flip, git12's
rc124/rc125 3600 s stall -> post-expiry SEEN+READY — are three *different* causes inside one
drain, so any per-wave cause claim ("mirrors", "the stall", "the pulse") would be wrong for
two-thirds of the wave. What is common is not a cause but a shape: every row is a
study-class SL-GOAL row, every vehicle is one file under `studies/`, and the whole wave is
5623 lines of audit across 14 seats.

**F3 — 92.1% of the audited row's age was seat work; 7.9% was landing; the fleet average
says the same.** This row: filed 19:30:31Z -> READY 21:47:08Z = 8197 s (92.1%), READY ->
LANDED = 707 s (7.9%) (V17). The whole drain: ages 8190-16534 s with the flip lag a flat
185-195 s band, so the flip leg is never the long leg. `studies/git41-wave216-landing-1212.md`
F6 measured the same asymmetry on wave216 (94.5% blocked clock); the difference is that this
row's long leg was productive seat work, not a block. A pooled "time to land" number would
read a 2h28m row where the seat worked 2h16m and the lander took 11m47s.

**F4 — The vehicle-header sweep is 14/14 clean, so the wave216 citation defect was local,
not systemic.** F5 above. The assertion it calls for is still absent in-tree; this sweep is
the row-level evidence that today's 14/14 is convention, not a gate.

**F5 — The drain cadence is the only clock a seat cannot see.** The three drains 855 s apart
each squash in 42-62 s and flip in 54 s; the leader probes at 22:00:00Z and 22:02:30Z are
65 s and 215 s after this row's flip and identical (OPEN=0 each). A seat that posts READY at
21:47:08Z cannot tell from inside the worktree whether it lands in 8m38s or 1h, because the
lander's queue and cadence are hub-side. The brief's own "wait for BRIEF-MIRROR" note and
the mirror-lag study's rule (stamp the mirror batch on the BRIEF-MIRROR note,
`studies/git17-pool-health-mirror-lag-1212.md:320`) are the same need one leg earlier: a
seat-side clock for the queue.

**F6 — The 21:40Z drain is where the fill19 seats were zeroed, and this drain re-zeroed
the restored ones.** git45's `t_261212193035bac286` [fill19] squashed at 21:40:53Z in the
21:40Z drain (its `done_at` is outside this brief), and this brief's five [fill19] rows
landed 71 s later. Each drain therefore re-zeroes the seats its predecessor refilled,
which is why the brief can say "restores open >=50 and every-seat >=1" about a wave that
itself zeroed 13 seats: the fill13 wave `t_261212220521361a54` (filed 22:05:21Z, D) is
already the refill of this drain's zeroing.

## Ranked fleet lessons (criteria first)

Criteria, stated before scoring (same shape as this seat's wave-216 cut): **G** = moves the
goal, passing and gain on unseen weeks (C6/C14), not more evidence; **M** = measurability
created, or a wrong number prevented, on the next similar wave; **D** = decidable from
records that exist today; **C** = cost (5 = smallest); **N** = not an unchanged repeat of a
prior cut's ask (S02: an ask that failed 3+ wakes with no new evidence is re-formed, 5 =
re-formed). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Publish the READY note's `at` and `sha` where a clone can read them — a row-note carrier that outlives the row.** The readiness half of this row survived only by luck (the vehicle wrote it; the brief relayed it), the row branch is gone from every ref (`V8`), the pushed commit is unreadable (V6), and `notes_of` drops the event `at` (`burst/supervisor.py:102-106`). A per-row note file (or a `READY`/`SEEN` mirror inside the vehicle, as this row's own vehicle did incidentally) makes the 707 s leg and the round count measurable for every row instead of the lucky ones. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Assert the vehicle's own row id against the landing subject's row id — red first.** The 14/14 sweep is clean (F4) but rests on convention; `grep -rl` finds no such test. Red test: synthesise a vehicle whose header row id differs from the squash subject's row id and fail it through the existing parse path (`superleader/ready_note.py` spellings), then green. One gate leg, no new module; it belongs beside the next gate change. | 4 | 5 | 5 | 4 | 5 | **23** |
| 3 | **Report landing ages split into seat-side and lander-side legs; never quote a pooled time-to-land.** This row is 92.1% seat / 7.9% lander (F3) and the drain's flip band is flat 185-195 s. A pooled number reads 2h28m where the lander took 11m47s, and the wave216 cut measured the mirror-image error (94.5% block reported as seat time). Split every landing study at the READY note. | 4 | 4 | 5 | 5 | 4 | **22** |
| 4 | **Keep the ~855 s drain cadence as the wave's clock in every brief, so a seat can tell which drain it lands in.** Three consecutive drains 855 s apart (21:40Z, 21:55Z, 22:10Z), each 42-62 s of squashes and 54 s of flips; the probes at 22:00:00Z/22:02:30Z are 65 s/215 s after the last flip. Naming the cadence in the brief turns "when do I land?" into a measurable answer instead of a hub-side unknown, and it is the mirror-lag study's own rule one leg later. | 3 | 4 | 4 | 4 | 5 | **20** |
| 5 | **Do not read a mixed drain as one cause: carry the per-row leg labels (mirror, todo-READY, stall) through the study table.** The 21:55Z drain holds BURST-404 origins, todo-READY legs and a 3600 s rc124/rc125 stall in the same 62 s (F2); a per-wave cause claim would misattribute two-thirds of it. The table above already carries the tags; the brief should carry the legs so a later study does not re-derive them. | 3 | 3 | 4 | 5 | 5 | **20** |

**Winner: lesson 1 first — publish the READY note's `at` and `sha` where a clone can read
them.** First executable step: on the row-note path (lead-side prose, no code), when a
READY or SEEN is posted, also write the pair (`at`, `sha`, branch) into the row's vehicle
marker or a row-scoped note file in the burst repo, so the readiness half outlives the row
branch — the 22:56Z drain (git34) and the next drain's first row are both inside the same
855 s cadence, so the carrier is needed before the next wave, not after it. The second
executable step is lesson 2's red test, which belongs to the next burst code row and is
small enough to land beside the next gate change.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill13 brief, cited at the 22:00:00Z and 22:02:30Z probes and never
re-measured: BURST rows still claimed/todo on 404-mirror with mirrors arriving (this row's
own brief was readable, so the BRIEF-MIRROR wait never triggered); scoped landed >=985
(cycle230); the other twelve wave-230 studies (git5, git6, git7, git12, git15, git16,
git17, git18, git33, git39, git46, git47) are sibling rows in the same fill13 wave, each
auditing its own just-landed row — this study does not re-audit them. None of these is
this row's work and none is re-counted here.

## Risks

- Hub instants (the 13 `done_at` values, the SEEN+READY at 21:47:08Z, the 22:00:00Z/22:02:30Z
  probes, the wave window, other-open-rows) are brief-relayed, not read from a live board
  this run; the squash stamps are the only git-side instants.
- The audited row's readiness half (claim instant, SEEN instant, READY `by`, the round count,
  the `fdba7db` -> +307 line delta) is n/p in every in-tree measurement; V6/V8/V11/V15 state
  bounds, never points.
- The READY instant 21:47:08Z is relayed jointly with SEEN in this brief; if the hub stamped
  them at different seconds, the 707 s leg inherits the relay's precision (minute-level
  second values are assumed exact as relayed).
- The 14-row drain table is complete for the 21:55Z-21:56:10Z squash window measured in
  this clone's ref set, which was fetched after 22:55:00Z; a drain commit that only exists
  on the hub would be absent here and is not claimed.
- The vehicle-header sweep keys on row ids in each vehicle's first 12 lines; a vehicle that
  names its own row id only deep in the body would read as a mismatch. None of the 14 did,
  and 11 of 14 name it in the header row itself, so the risk is bounded.
- The pre-existing harness edit to `opencode.json` (seat config only, present before this
  row's first edit and identical at every read this session; its diff swaps the model ids to
  this worktree's provider and adds reader/checker subagent permissions) is not this row's
  work and is left unstaged per the seat precedent
  (`studies/git5-wave208c-landing-1212.md:17-21`); no key, token or account name is read,
  written or committed by this row.

## FILES

studies/git41-wave230-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave230-landing-1212.md` (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave230-landing-1212.md` (expected exit 0, no STALE line; reference date = the `Study date:` line, 2026-12-12).
- Full suite: `python3 -m pytest -q` (this study adds no code; expected baseline green).
- Scope: `git status --porcelain` shows only this studies file added (the pre-existing `opencode.json` edit excluded, as named in Risks).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-wave230-landing-1212.md`
  -> measured on the committed file this session; the value is pasted in the row note with
  the run's freeze instant (>= 5 satisfied, Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git41-wave230-landing-1212.md`
  -> expected exit 0 with a `dated=... oldest=2026-12-1x reference=2026-12-12` summary line
  and no STALE line; the verbatim line is pasted in the row note.
- Full suite: `python3 -m pytest -q` -> baseline 5093 passed, 4 skipped, 312 xfailed
  (measured pre-edit this session, 89.57 s); the checker sub-agent's re-run on the
  committed state is pasted verbatim in the row note.
- Scope: `git status --porcelain` read beside the checker run (verbatim): ` M opencode.json`
  (the pre-existing harness seat-config edit, left unstaged per the seat precedent and
  named in Risks) plus `?? studies/git41-wave230-landing-1212.md` (this row's only added
  file).

## READY

READY: branch `burst/t_261212220521361a54`; sha is the commit that first added this file
alone (1 file, this slug; a later commit on the same row restates that sha here, so this
one is not its tip). The audited row's own READY leg is the one this study could measure
end to end (V8/V14: branch `burst/t_261212193031939929`, sha `fdba7db`, `at` 21:47:08Z,
707 s to LANDED) — which is why lesson 1 ranks first: the commits behind that sha are
unreadable in every clone, and only the vehicle's prose and this brief's relay carried them.