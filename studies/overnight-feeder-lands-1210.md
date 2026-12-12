# SL-GOAL study: overnight feeder lands (git7, fill19 cycle114) — SL-PLAN r27 + SL-A/C/F landed 22:02-00:17Z as clustered trickle, filed later by Feed

Study date: 2026-12-12
Seat: git7 · Row: t_26121200483046f401 · Slug: `overnight-feeder-lands-1210`

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/overnight-feeder-lands-1210.md` answering one question: reconstruct the overnight feeder lands in the window ending at the 2026-12-12T00:47Z census — which SL-PLAN round-27 and SL-A/SL-C/SL-F rows landed between 22:02Z on 2026-12-11 and 00:17Z on 2026-12-12 (brief: 8 shown in the done300 window), who filed/sourced each one from its title and brief shape, and which ranked attribution rules reproduce that count without inventing clocks the evidence does not carry. Done-when: evidence table (row ids + timestamps / artifact + at-time), >=5 dated sources inside their age thresholds, ranked conclusion with first = do first, brief CHECK passes, `git status` shows only this one studies file added, READY note carries branch/sha + CHECK output.
- BEST: reuse-after-audit, git-first. The fleet already holds the wave-18 feeder study (non-fill rows inside a 52 s burst), the drain-20 composition study (git-log replay shape), and the freshness dating spec. What no prior row holds: the overnight r27 window at all — its clocks postdate every predecessor. The gap is therefore not a new method; it is the window reconstruction itself, measured from `git log --all` committer clocks (Tier A, in this clone) separated from board LANDED clocks (Tier B, supplied by the fill19 brief allocations), with Feed filing commits read as a third, distinct clock.
- DATA: measured this run at HEAD `bdd9f42` (2026-12-12T00:52:59Z committer clock, one post-census commit used only as a boundary check). Stand-down check first: `studies/overnight-feeder-lands-1210.md` absent and no `*overnight*`/`*feeder*` slug in `studies/` — slug free, no same file landed first. Window commits read live: 10 commits on main in 2026-12-11T22:00:11Z..2026-12-12T00:15:18Z committer span — 8 agent lands (7 in the named SL-PLAN r27 / SL-A / SL-C / SL-F families + 1 SL-G sibling) + 2 Feed commits. LANDED clocks quoted for 4 rows in the fill19 allocations for seats git1/git8/git10/git11 (22:02:32Z, 00:02:07Z, 00:17:05Z on the two dates 2026-12-11/2026-12-12, and 23:32:19Z); intervals are stdlib `datetime` subtractions run this session. No board DB and no done300 list exist in this clone, so every LANDED clock is labelled brief-supplied and never pooled with a commit clock. Reference date for age classes is the study date above; thresholds: tool/model/api = 60 days, method = 2 years (`tools/study_freshness_check.py:4-8`, commit `1a4a4c6`, 2026-12-10).
- PLAN: (1) read predecessors (wave-18 feeder, drain-20 composition, freshness spec) with file:line evidence; (2) replay the window from git committer clocks + files-touched per commit; (3) separate the three clocks (commit / LANDED / Feed) and reconcile the brief's "8 shown" against the git-verifiable count; (4) attribute filer/source from subject prefix + seat + row id + touched paths; (5) rank attribution rules scored on stated criteria; (6) checker re-runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists and is non-empty; evidence table carries row ids + commit and LANDED timestamps with clock quality per row; >=5 dated sources inside thresholds (freshness tool exits 0 at --today 2026-12-12); `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` passes the brief CHECK; ranked recipe first item = do first; `git status` shows only `studies/overnight-feeder-lands-1210.md` added by this row; READY line carries branch + a sha resolving to a commit listing this file; full suite green.

## Question

Between the overnight landing wave that began at 22:02:32Z on 2026-12-11 (git1's SL-A row) and the brief's last quoted LANDED clock at 00:17:05Z on 2026-12-12 (git10's SL-PLAN round-27 row), which feeder rows landed, in which clusters, sourced by whom — and which single attribution recipe recounts the brief's "8 shown in done300 window" from evidence a later seat can re-run?

Definitions used throughout (three clocks, never pooled):

- **Commit clock** = committer time of the landing commit on main, read in UTC from git (`%ct`). Tier A: re-runnable in this clone.
- **LANDED clock** = board timestamp of the row's LANDED note, as quoted in the fill19 brief allocations. Tier B: brief-supplied; the done300 list itself is not in this clone.
- **Feed clock** = committer time of a `Feed: N planned briefs filed as board rows, M dropped` commit, which deletes `docs/next_rows/*.md` brief files after filing them as board rows. Filing, not landing.
- **Feeder row** = a row titled with a source-family prefix (SL-PLAN, SL-A, SL-C, SL-F, SL-G), as opposed to a leader-fill row tagged fillN.
- **Census freeze** = 2026-12-12T00:47Z (fill19 brief). Commits after the freeze are boundary checks only, never window counts.
- **Cluster** = agent commits sharing a wall-clock boundary (intra-cluster gaps of seconds), as opposed to the wave-18 burst where 18 lands share 52 s.

## Prior work read (fleet first, before any external fetch)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `tests/test_wave18_feeder_rows_1210.py:81-99` (2026-12-11, git1 fill17, commit `74c11ed`) | Wave-18: 18 lands in 52 s on 2026-12-11 05:27:27-05:28:19Z, 9 of 18 non-fill (SL-A/SL-X/SL-PLAN/SL-C/SL-F); SEEN durations quoted per row; feeder subset defined by subject tag | The feeder-vs-fill definition and the burst baseline this overnight window is contrasted against | Wave-18 clocks end 2026-12-11 morning; the overnight r27 window is 17 hours later and unmeasured |
| `tests/test_wave18_feeder_rows_1210.py:120-130` (2026-12-11) | Clock discipline: brief-supplied hub clocks labelled Tier B, predecessor clocks kept in a separate table, intervals as stdlib subtractions | The three-clock separation and labelling used in the evidence table below | — (method adopted, not re-derived) |
| `tests/test_drain20_composition_1210.py:1-25` (2026-12-11, git34 fill15) | Drain-20: 20 lands 2026-12-11 05:18:17-05:19:31Z replayed from git-log committer clocks on HEAD `f47f84c` (span 441 s, median gap 18 s); 13 fill + 7 SL-next/other | The git-log replay shape: committer-clock span + gap list + subject-tag split | Drain-20 is a morning wave; no overnight/Feed-clock leg |
| `studies/git33-fill-13-outcome-lessons-1210.md:36-48` (2026-12-10, git33) | Absence measurement shape: scope every tally to the measured ref set, state the two grep commands, never invent a rate over an unrecorded denominator | The honest-negative rows in the table below (LANDED clocks not quoted = unknown, stated) | — |
| `tools/study_freshness_check.py:4-8,80-106` (commit `1a4a4c6`, 2026-12-10) | Dating spec: valid `YYYY-MM-DD` on a non-heading line; tool/model/api stale after 60 days, method after 2 years; reference date from the `Study date:` line | The freshness check in the Check line below | — |
| r26 Feed predecessor, commit `89197d8` (2026-12-11T21:52:45Z) | `Feed: 6 planned briefs filed as board rows, 1 dropped` deleting 7 `docs/next_rows/*.md` files — the round-26 filing step immediately before this window | The Feed-commit shape (filed + dropped = deleted files) verified against F1/F2 below | Round-27 filings after the census are unrecorded in any predecessor |

## Evidence table — overnight window, three clocks kept separate

Freeze: census 2026-12-12T00:47Z (fill19 brief). Commit clocks are UTC conversions of git committer times (source commits carry a -05:00 offset; UTC = local + 5 h), measured this run at HEAD `bdd9f42`. LANDED clocks are quoted only where a fill19 allocation names one; "not quoted" means the allocation set and this clone carry no LANDED instant for that row — it is never derived by adding an average lag.

| # | Commit (UTC) | Row id (from subject) | Seat · source family · filer shape | Files touched (artifact) | LANDED clock (board) | Clock quality |
|---|---|---|---|---|---|---|
| E1 | `cafcb95` 2026-12-11T22:00:11Z | t_26121120523977414c | git1 · SL-A · title prefix + seat in subject | `skills/superleader/references/cost-routing.md` (3 ins / 3 del) | 2026-12-11T22:02:32Z (git1 allocation) | commit Tier A; LANDED Tier B; lag 141 s |
| E2 | `e5fb7b8` 2026-12-11T22:00:13Z | t_2612112152486a05ca | git7 · SL-PLAN round 27 (areas I) · planner seat | adds `docs/next_rows/I-s03-unready-brief.md`, `I-s07-repeated-fault-check.md` (36 ins) | not quoted | commit Tier A only; LANDED unknown |
| E3 | `86abdff` 2026-12-11T22:15:10Z | t_2612112152422be84b | git4 · SL-F CHECK · title prefix + seat | `skills/superleader/references/memory-playbook.md` (3 ins / 3 del) | not quoted | commit Tier A only; LANDED unknown |
| F1 | `9c2b280` 2026-12-11T22:52:39Z | — (Feed commit, no row id) | feeder step · filed 2, dropped 0 | deletes the 2 E2 briefs (36 del) | — | Feed clock Tier A; lag after E2 = 3146 s |
| E4 | `4a23bca` 2026-12-11T23:30:15Z | t_261211215249ead9b5 | git11 · SL-PLAN round 27 (areas G H) | adds `docs/next_rows/G-c14-held-breakthrough-count.md` (25 ins) | 2026-12-11T23:32:19Z (git11 allocation) | commit Tier A; LANDED Tier B; lag 124 s |
| E5 | `38e65a1` 2026-12-11T23:30:17Z | t_2612112152398c43d1 | git2 · SL-C CHECK | `skills/superleader/references/loop.md` (2 ins / 2 del) | not quoted | commit Tier A only; LANDED unknown |
| F2 | `b379da2` 2026-12-11T23:52:40Z | — (Feed commit, no row id) | feeder step · filed 1, dropped 0 | deletes the E4 brief (25 del) | — | Feed clock Tier A; lag after E4 = 1345 s |
| E6 | `012e694` 2026-12-12T00:00:15Z | t_261211215243c3b796 | git5 · SL-G · sibling family, outside the brief's named set | `skills/superleader/references/fleet-health-doctor.md` (11 ins / 2 del) | not quoted | commit Tier A only; LANDED unknown |
| E7 | `a4a92bb` 2026-12-12T00:00:19Z | t_261211215248f3545b | git8 · SL-PLAN round 27 (areas A B) | adds `docs/next_rows/a-c12-free-model-zero-price.md` (34 ins) | 2026-12-12T00:02:07Z (git8 allocation) | commit Tier A; LANDED Tier B; lag 108 s |
| E8 | `ee4642a` 2026-12-12T00:15:18Z | t_2612112152480e489f | git10 · SL-PLAN round 27 (areas E F) | adds `docs/next_rows/E-c6-finish-line-endpoint.md`, `F-c13-one-goal-one-source.md` (50 ins) | 2026-12-12T00:17:05Z (git10 allocation) | commit Tier A; LANDED Tier B; lag 107 s |
| B1 (boundary, excluded) | `bdd9f42` 2026-12-12T00:52:59Z | — (Feed commit) | feeder step · filed 2, dropped 1 | deletes the E7 + E8 briefs (84 del) | — | post-census (00:47Z freeze); boundary check only |

Reconciliation of the brief's count, stated plainly: the brief says "SL-PLAN r27 + SL-A/C/F rows landed 22:02-00:17Z (8 shown in done300 window)". Git-verifiable agent lands in the commit window are exactly 8 — E1..E8 — of which 7 sit in the named families (4 SL-PLAN r27: E2/E4/E7/E8; 3 CHECK edits: E1 SL-A, E3 SL-F, E5 SL-C) and the 8th is the SL-G sibling E6. The "8" therefore reads as the done300 window's full agent-land count, with the named families as its feeder-relevant subset; this study counts neither number by faith — both fall out of the table. The 2 Feed commits (F1/F2) bring the window's total main commits to 10.

Cluster arithmetic (stdlib datetime, run this session): commit span E1->E8 = 8107 s (22:00:11Z -> 00:15:18Z); brief LANDED span E1->E8 = 8073 s (22:02:32Z -> 00:17:05Z). Agent-commit gaps in order: 2, 897, 4505, 2, 1798, 4, 899 s — five clusters at wall boundaries (22:00 pair E1+E2, 22:15 singleton E3, 23:30 pair E4+E5, 00:00 pair E6+E7, 00:15 singleton E8), intra-cluster gaps 2-4 s, inter-cluster gaps 897-4505 s. LANDED lag on the 4 quoted rows: 141, 124, 108, 107 s (mean 120.0 s, range 107-141 s). PLAN->Feed lags: E2->F1 = 3146 s, E4->F2 = 1345 s; E7/E8 briefs were still unfiled at the census (2801 s and 1902 s old) and were filed only by boundary commit B1.

## Findings

1. **The overnight window is a clustered trickle, not a wave.** 8 agent lands spread over 8073 s (brief LANDED span) in 5 clusters with 2-4 s intra-cluster gaps and 897-4505 s between clusters (evidence table). Against the wave-18 baseline of 18 lands in 52 s (`tests/test_wave18_feeder_rows_1210.py:83-89`, 2026-12-11) and the drain-20 span of 441 s (`tests/test_drain20_composition_1210.py:14-25`, 2026-12-11), the overnight feeder lands at roughly 1 land per 17 minutes on average with all of the action inside paired commits at :00/:15/:30 boundaries. Any rule that reads this window as a burst (or waits for one) misreads its shape.
2. **LANDED lags the commit clock by a tight, consistent ~2 minutes on quoted rows.** 107-141 s across 4 rows spanning both dates (2026-12-11 22:02:32Z and 23:32:19Z; 2026-12-12 00:02:07Z and 00:17:05Z), mean 120.0 s. The lag is small against inter-cluster gaps but decisive at window edges: E1's commit (22:00:11Z) precedes the brief's 22:02 window open, and only its LANDED clock (22:02:32Z) puts it inside. Pooling the two clocks would start the window 141 s early and misplace every edge row.
3. **A SL-PLAN landing is not a filing.** PLAN commits only add `docs/next_rows/*.md` briefs (E2: 2 files, E4: 1, E7: 1, E8: 2 — 6 briefs from 4 planner seats). The Feed step files them as board rows later and deletes the files: F1 filed E2's pair 3146 s after E2, F2 filed E4's brief 1345 s after E4, matching deleted-file counts exactly (2 files = filed 2 + dropped 0; 1 file = filed 1 + dropped 0). At the 2026-12-12T00:47Z census, 3 of the 6 r27 briefs (E7's + E8's 2) were still unfiled on disk; boundary commit B1 (00:52:59Z, post-census) then filed 2 and dropped 1 of those 3. Counting PLAN commits as filed rows overstates filed briefs at census by 3 of 6.
4. **Filer/source attribution is decidable from the subject alone — but only with the row id.** Every agent commit subject carries family prefix + area/tag + `(burst agent gitN, row t_...)`: SL-PLAN round 27 planner seats git7 (I), git11 (G H), git8 (A B), git10 (E F); CHECK-edit seats git1 SL-A, git4 SL-F, git2 SL-C (and git5 SL-G sibling). The touched paths corroborate the family: CHECK commits edit one `skills/superleader/references/*.md` file each (E1 cost-routing, E3 memory-playbook, E5 loop, E6 fleet-health-doctor); PLAN commits only add `docs/next_rows/` briefs. Feed commits carry no seat and no row id — their filer is the feeder step itself, attributable only by subject counts vs deleted files.
5. **Filenames are reused across rounds and cannot attribute a brief.** r26's Feed (`89197d8`, 2026-12-11T21:52:45Z, filed 6 dropped 1) deleted 7 briefs including `I-s03-unready-brief.md`, `I-s07-repeated-fault-check.md`, `E-c6-finish-line-endpoint.md`, `F-c13-one-goal-one-source.md` and `G-c14-held-breakthrough-count.md` — the same names E2/E4/E8 re-add minutes-to-hours later for round 27. Attribution by filename would file round-27 briefs under round-26 rows. Only commit + row id separates the rounds.
6. **Honest negative: 4 of 8 LANDED clocks are not in evidence.** E2, E3, E5, E6 carry no LANDED instant in any fill19 allocation or in this clone (repo grep for the window clocks: 0 hits, checked this run). Their LANDED times are unknown — not estimated from the 120.0 s mean lag. The window's LANDED span (8073 s) is therefore a quoted-endpoint span (first and last quoted LANDED rows), labelled as such, not a measured all-rows span.

## Sources

Reference date for age classes: the study date at the top of this file (2026-12-12). Thresholds: tool/model/api = 60 days; method = 2 years; exactly-at-threshold fresh (`tools/study_freshness_check.py:4-8`). All rows below are in-repo artifacts with their own commit dates or brief-supplied instants dated in the window; none is older than its threshold at the reference date.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | Overnight window commits on main (git log replay, files-touched read per commit) | 2026-12-11 | commits `cafcb95`, `e5fb7b8`, `86abdff`, `9c2b280`, `4a23bca`, `38e65a1`, `b379da2` (2026-12-11 committer clocks) + `012e694`, `a4a92bb`, `ee4642a`, boundary `bdd9f42` (2026-12-12) | tool (60d) | commit clock, cluster gaps, files touched, Feed filed/dropped counts (evidence table) |
| 2 | Fill19 brief allocations naming LANDED clocks (git1, git8, git10, git11 seats) | 2026-12-11 | row t_26121200483046f401 brief: git1 SL-A LANDED 22:02:32Z; git11 SL-PLAN r27 LANDED 23:32:19Z (both 2026-12-11) | tool (60d) | Tier B LANDED clocks for E1/E4; lags 141 s / 124 s |
| 3 | Fill19 brief allocations naming LANDED clocks after midnight (git8, git10 seats) | 2026-12-12 | same brief: git8 SL-PLAN r27 LANDED 00:02:07Z; git10 SL-PLAN r27 LANDED 00:17:05Z (both 2026-12-12) | tool (60d) | Tier B LANDED clocks for E7/E8; lags 108 s / 107 s; window close |
| 4 | Wave-18 feeder predecessor study (git1, fill17) | 2026-12-11 | commit `74c11ed`, `tests/test_wave18_feeder_rows_1210.py:81-99,120-130` | tool (60d) | 52 s / 18-land burst baseline; feeder definition; Tier B labelling discipline |
| 5 | Drain-20 composition predecessor study (git34, fill15) | 2026-12-11 | `tests/test_drain20_composition_1210.py:1-25` (git-log replay on HEAD `f47f84c`, span 441 s) | tool (60d) | git-log replay shape this study reuses for the overnight window |
| 6 | Round-26 Feed predecessor commit | 2026-12-11 | commit `89197d8` 2026-12-11T21:52:45Z, filed 6 dropped 1, 7 briefs deleted | tool (60d) | filename-reuse finding (Finding 5); Feed subject-count shape |
| 7 | Dating spec + absence-measurement shape | 2026-12-10 | commit `1a4a4c6` `tools/study_freshness_check.py:4-8`; `studies/git33-fill-13-outcome-lessons-1210.md:36-48` (2026-12-10) | tool (60d) | freshness thresholds; scoped-tally / honest-negative discipline |

## Foundational methods (not counted in the dated tally above)

- Interval arithmetic over instants (stdlib `datetime` subtraction): a gap or lag is a difference of two named clocks of the same tier; mixing tiers (commit minus LANDED) is meaningful only as a labelled lag, never as a duration of work. This is a definition, not a dated empirical claim.
- Proven math, any age: a span quoted from its first and last observed endpoints bounds, but does not measure, the span of unobserved interior points — the formal form of Finding 6's honest negative.

## Ranked recipe — feeder attribution rules for overnight windows

### Criteria (stated before scoring)

Each option scored 1-5 per criterion (5 = best here), weighted as shown. The setting: recounting a landed window from a git clone plus brief-supplied board clocks, at a stated census freeze.

| Criterion | Weight | What 5 means |
|---|---|---|
| R1 Attribution correctness | 0.30 | Every row attributed to family + seat + row id from evidence that separates rounds and siblings |
| R2 Clock honesty | 0.25 | Commit / LANDED / Feed clocks never pooled; unknown instants stay unknown |
| R3 Freeze discipline | 0.20 | Census freeze applied before counting; post-freeze commits are boundary checks only |
| R4 Re-runnability from clone | 0.15 | A later seat replays the count from git alone plus labelled brief clocks |
| R5 Cost | 0.10 | One replay + one table; no new service, no invented data |

### Options scored

| Option | R1 (0.30) | R2 (0.25) | R3 (0.20) | R4 (0.15) | R5 (0.10) | Weighted total |
|---|---|---|---|---|---|---|
| A. Three-clock git replay: attribute by subject prefix + seat + row id corroborated by touched paths; commit, LANDED and Feed clocks in separate columns; freeze applied first; unquoted LANDED = unknown | 5 | 5 | 5 | 5 | 4 | **4.90** |
| B. Board-list only: count LANDED rows from done lists quoted in briefs, attribute from titles as relayed | 3 | 3 | 4 | 1 | 5 | **3.10** |
| C. Filename/next_rows presence: a brief counts when its `docs/next_rows/` file appears/disappears | 1 | 2 | 2 | 4 | 4 | **2.20** |
| D. PLAN-commit-as-filed: a SL-PLAN landing counts as its briefs filed | 2 | 1 | 2 | 4 | 5 | **2.35** |

Score rationale, tied to findings: A earns R1=5 because subject prefix + seat + row id is the only attribution key that survives filename reuse across rounds (Finding 5) and corroboration by touched paths separates CHECK edits from PLAN brief-adds (Finding 4). A earns R2=5 by keeping the three clocks in separate columns, which is what makes the 107-141 s LANDED lag visible instead of silently shifting window edges (Finding 2), and R3=5 because the freeze is applied before counting, excluding boundary commit B1 (00:52:59Z) from the census tally while still using it to prove the 3 unfiled briefs (Finding 3). B is honest about LANDED clocks but its done300 list is not in the clone (R4=1) and relayed titles cannot separate r26/r27 same-name briefs (R1=3). C fails outright on Finding 5: presence of `I-s03-unready-brief.md` is true in both rounds. D is the cheapest wrong answer: Finding 3 shows 3 of 6 r27 briefs unfiled at census, so D overstates filed briefs by half the round.

### Winner — first executable step first

**Option A — three-clock git replay — do first.** Executable steps for the next overnight-window study:

1. Freeze first: state the census instant (here 2026-12-12T00:47Z) before any counting; list post-freeze commits as boundary rows only.
2. Replay: `git log --all` over the window in UTC committer clocks; per commit read subject (prefix + seat + row id) and files touched; classify agent land vs Feed commit by subject shape.
3. Join LANDED clocks only where a brief/done list quotes them, in their own column, labelled Tier B; compute lags as labelled differences; leave unquoted rows unknown (never lag-averaged).
4. Reconcile Feed subjects against deleted files (filed + dropped = files deleted) and against the PLAN commits that added those files; carry still-unfiled briefs as an explicit remainder at freeze.
5. Attribute by commit + row id, never by filename; flag any filename that appears in two rounds as reuse.

### Measurable check (recipe-level)

1. Recount: agent lands in window = 8 (E1-E8) with 7 in named families + 1 SL-G sibling; Feed commits = 2; total main commits in commit span = 10. A recount that pools clocks or includes B1 fails this check.
2. Lags: quoted LANDED lags within 107-141 s (n=4, mean 120.0 s); any new quoted row landing outside 60-180 s reopens Finding 2 rather than being averaged in.
3. Feed reconciliation: F1 (2 deleted = 2 filed + 0 dropped), F2 (1 = 1 + 0), B1 (3 = 2 + 1) — counts balance per commit.
4. Remainder at freeze: 3 of 6 r27 PLAN briefs unfiled at 2026-12-12T00:47Z, named by file.
5. This file passes its own Check line below and the full suite stays green.

## Risks and open questions

- Tier B dependence: the 4 LANDED clocks, the census freeze instant, and the "8 shown in done300" phrasing are brief-supplied; the done300 list itself is not in this clone (no board DB; `.superleader/` state is not fetched here). If a done list later contradicts an allocation clock, the Tier A commit replay above stands and only the lag column changes.
- Window-edge sensitivity: E1 sits 141 s inside the LANDED window but outside it on the commit clock; a recount by commit clock alone would open the window at E2 (22:00:13Z) and still count 8 — the count is robust, the edge instant is not. Studies quoting an edge instant must name its clock tier.
- Rounding: brief LANDED clocks are second-precision board instants; commit clocks are second-precision git instants. Lags are exact differences of quoted seconds, not measurements of work duration.
- Scope: this study reconstructs attribution and timing only. It does not judge whether the r27 briefs filed after the census (B1: filed 2, dropped 1) were filed well — that is the filed rows' own evidence, per LANE-READ read back with verdicts.

## Row handoff note

- Prior work reused: wave-18 feeder study (`tests/test_wave18_feeder_rows_1210.py`), drain-20 composition (`tests/test_drain20_composition_1210.py`), absence/scope discipline (`studies/git33-fill-13-outcome-lessons-1210.md`), dating spec (`tools/study_freshness_check.py`).
- Gap researched: the overnight r27 window itself — 10 window commits replayed live this run (8 agent lands, 2 Feed), 4 brief-quoted LANDED clocks joined as a separate tier, 3 briefs unfiled at census carried as an explicit remainder.
- First executable step (follow-up row): none required for this study; the ranked recipe above is the follow-up for the next overnight window (freeze first, three-clock replay).
- Only file changed: `studies/overnight-feeder-lands-1210.md` (new).

## FILES

studies/overnight-feeder-lands-1210.md (new, this file only)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/overnight-feeder-lands-1210.md` (must print >= 5)
CHECK (dating): `python3 tools/study_freshness_check.py studies/overnight-feeder-lands-1210.md --today 2026-12-12` (must exit 0)
CHECK (replay): `git log --all --since=2026-12-11T22:00:00Z --until=2026-12-12T00:47:59Z --format='%h %s'` (8 agent subjects + 2 Feed subjects)
CHECK (suite): `python3 -m pytest -q`

## READY line

READY burst/t_26121200483046f401 7c8577948d25
