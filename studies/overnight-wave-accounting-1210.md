# Overnight wave accounting 2026-12-11 12:30Z–2026-12-12 00:47Z — 96 lands: 85 feeder, 11 SL-GOAL fills

Study date: 2026-12-12
Seat: git1 · Row: t_2612120048236faaa1 (SL-GOAL fill19, cycle114 replacements) · Slug: `overnight-wave-accounting-1210`

Topic, in the brief's own words: "Reconstruct overnight landings 2026-12-11T12:30Z..12-12T00:47Z from done
lists: count by source wave (SL-next feeder vs SL-GOAL fills) with done_at evidence; your SL-A row landed
22:02:32Z as one case." Freeze: the 2026-12-12T00:47Z census in the brief. No number below is invented:
git-side numbers are measured from this clone's log; hub `done_at` times are quoted from the brief's
sibling allocations and labelled (B), never derived from git times.

Scope note: `opencode.json` carries an unstaged harness edit in this worktree (seat model/mcp/agent config,
read 2026-12-12). It is not row work and is not committed by this row (in-tree precedent
`studies/filing-claim-latency-1210.md:11-14`). After this row's commit, the branch diff vs base lists
exactly one path, this file.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; that file does not exist in this
checkout (verified 2026-12-12: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent
(`studies/filing-claim-latency-1210.md:18-20`, `studies/lander-wave-batching-1210.md:12`) the note ships
inside the deliverable:

- ASKS: reconstruct the landings between 2026-12-11T12:30Z and the 2026-12-12T00:47Z census, counted by
  source wave (SL-next feeder vs SL-GOAL fills), with `done_at` evidence; this seat's SL-A landing at
  22:02:32Z is the worked case. Deliverable is one new file, `studies/overnight-wave-accounting-1210.md`;
  no code, no other study touched.
- BEST: reuse the house method, not a new one. `studies/lander-wave-batching-1210.md` already measures
  waves from git committer-time clusters and keeps the hub clock apart (`:93-123`); the feeder/non-fill
  split is already defined in-tree (`tests/test_wave18_feeder_rows_1210.py:80-87`: in wave18, 9 of 18 are
  non-fill feeder rows, this seat's SL-A among them). The gap this file owns is the overnight window
  itself: no predecessor counts it.
- DATA: measured 2026-12-12 in this checkout at HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff`
  (`git log --all --format='%H|%cI|%s'`, committer times converted to UTC; replay in Method). Window
  commits: 107 = 96 lands + 11 Feed filings. Brief-supplied hub times (B): this seat's SL-A done_at
  2026-12-11T22:02:32Z; git8's SL-PLAN r27 done 2026-12-12T00:02:07Z; git10's r27 done
  2026-12-12T00:17:05Z; git11's r27 done 2026-12-11T23:32:19Z; git4's sha `914304e9b5e3` READY
  2026-12-11T12:44:28Z; the overnight sub-window "SL-PLAN r27 + SL-A/C/F rows landed 22:02-00:17Z
  (8 shown in done300 window)". Hub board notes are not in this clone (`.gitignore` excludes
  `.superleader/`), so no per-row `done_at` is computed from git.
- PLAN: (1) stand-down check: slug absent from `studies/` on this base (done-when 0); (2) replay the
  window from git committer times and classify every commit by subject rule stated in Method;
  (3) reconcile the four brief-quoted `done_at` cases against their commits and state the offset range;
  (4) check the window edges are robust to that offset; (5) rank accounting rules, winner first;
  (6) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists on branch, exactly one file changed; evidence tables carry row ids + timestamps
  (or artifact + at-time) with n and clock labelled per row; >=5 dated sources in class (brief CHECK count
  pasted under CHECK output); ranked recipe scored, winner named, first executable step names file +
  check; `python3 -m pytest -q` green with pass count pasted; READY note naming branch/sha.

## Question

Between 2026-12-11T12:30Z and the 2026-12-12T00:47Z census, how many rows landed, from which source wave
— the SL-next feeder (SL-PLAN rounds and SL-letter rule/CHECK rows) or the SL-GOAL fills — and what does
"landed at time t" mean when the git commit clock and the hub `done_at` clock disagree by minutes?

## Prior work read (named, read 2026-12-12 before writing)

1. `studies/lander-wave-batching-1210.md` (2026-12-11) — owns the method: waves from git committer-time
   clusters with a >120 s break, hub clock kept apart and never subtracted (`:93-123`), and the census
   that feeder/fill composition is read from the commit subject prefix (`:111-112`). This file reuses
   that method for a later window; it does not re-derive the 2026-12-10 waves.
2. `studies/filing-claim-latency-1210.md` (2026-12-11) — owns filing-to-claim latency and the discipline
   that every count carries its snapshot clock (`:171-174`); same discipline applied here to land counts.
3. `tests/test_wave18_feeder_rows_1210.py` (2026-12-11 wave18, embedded study) — defines the feeder wave:
   "9 of the 18 are non-fill (feeder) rows: this seat's SL-A row (landed 05:27:55Z …) and the
   git2/git6/git3/git30 SL-X/SL-PLAN siblings" (`:80-87`). Feeder vs fill below follows that definition.
4. `studies/git9-planner-round-lessons-1210b.md` (2026-12-10) — planner rounds write briefs that become
   feeder rows; boundary: it owns why planner briefs drop, this file only counts their lands.
5. `docs/next_rows/README.md` — planner rows write briefs into `docs/next_rows/`, "the lead's feeder"
   (`:3`); a SL-PLAN land is therefore a feeder *input* commit (briefs filed), counted separately
   from SL-letter rows that *execute* a filed brief.
6. Brief-named siblings (this row's brief, 2026-12-12, census 2026-12-12T00:47Z): git7 owns the
   22:02-00:17Z feeder sub-window (8 shown), git8/git10/git11 own their r27 lands, git4 owns the
   `914304e9b5e3` HELP->READY flip; their stated times are quoted here as (B) evidence, not duplicated
   as findings. Predecessor fill studies named in the brief (fill17/fill15/fill12/fill7) are cited by
   their landed rows in the window (E4), not re-summarised.

## Method

Replay (run 2026-12-12, this clone, HEAD `bdd9f42…`):

```
git log --all --format='%H|%cI|%s'   # committer times converted to UTC in counting code
window: 2026-12-11T12:30:00Z <= commit_time <= 2026-12-12T00:47:00Z (inclusive)
```

Classification by commit subject, applied in this order (stated so the count is reproducible):

1. `Feed: …` — a supervisor filing commit, **not a land** (it files board rows; counted as feed
   filings, E6).
2. contains `SL-GOAL` — an SL-GOAL fill study land.
3. subject is `t_261211022142176eae: study …` (sha `914304e9b5e3`, adds
   `studies/ready-wave-composition-1210.md`, verified by `git show --stat` 2026-12-12) — a study land
   with an untagged subject, counted with the fills and flagged (E4).
4. `SL-PLAN round N` or `SL-PLAN brief` — feeder land (planner output).
5. `SL-<letter>` (A/C/E/F/G/X) — feeder land executing a filed brief.

Clusters use the lander predecessor's break rule: a maximal run of land commits whose successive
committer gaps are all <=120 s (`studies/lander-wave-batching-1210.md:104-108`).

Two clocks, kept apart: git committer time is the only clock in this clone. Hub `done_at` exists only
as brief-quoted values (B). The offset between them is measured on the four rows where the brief quotes
both a sha and a `done_at` (E2); no other `done_at` is estimated anywhere below.

## Evidence

### E1 — Window composition by source wave (git committer clock, 2026-12-11T12:30Z–2026-12-12T00:47Z)

| Bucket | n | Share of lands |
|---|---|---|
| Feeder lands — SL-PLAN rounds 20–27 | 39 | — |
| Feeder lands — SL-PLAN brief (git1, `4f1f04e7…`, RESTART-MIDTURN areas C D) | 1 | — |
| Feeder lands — SL-letter rule/CHECK rows (SL-X 9, SL-G 8, SL-F 8, SL-A 7, SL-E 7, SL-C 6) | 45 | — |
| **Feeder subtotal** | **85** | **88.5%** |
| SL-GOAL fill lands — `[fill17]` 5, `[fill15]` 3, `[fill5]` 2 | 10 | — |
| SL-GOAL study land, untagged subject (`914304e9…`, E4) | 1 | — |
| **SL-GOAL fills subtotal** | **11** | **11.5%** |
| **Lands total** | **96** | 100% |
| Feed filing commits (non-lands, E6) | 11 | — |
| **Window commits total** | **107** | — |

### E2 — The two clocks: git committer time vs brief-quoted hub `done_at` (B)

| Case (seat, row) | Commit (git UTC) | done_at (B, UTC) | Offset |
|---|---|---|---|
| git1 SL-A `cafcb95669cd`, row `t_26121120523977414c` | 2026-12-11T22:00:11Z | 2026-12-11T22:02:32Z | 141 s |
| git11 SL-PLAN r27 (G H) `4a23bca41dbc`, row `t_261211215249ead9b5` | 2026-12-11T23:30:15Z | 2026-12-11T23:32:19Z | 124 s |
| git8 SL-PLAN r27 (A B) `a4a92bbea3cf`, row `t_261211215248f3545b` | 2026-12-12T00:00:19Z | 2026-12-12T00:02:07Z | 108 s |
| git10 SL-PLAN r27 (E F) `ee4642a53272`, row `t_2612112152480e489f` | 2026-12-12T00:15:18Z | 2026-12-12T00:17:05Z | 107 s |

n=4: offset min 107 s, median 116 s, mean 120 s, max 141 s. A fifth brief case is a *READY* clock, not
a `done_at`, and is not pooled: git4's `914304e9b5e3` committed 2026-12-11T12:43:00Z, brief READY
2026-12-11T12:44:28Z, offset 88 s (B).

Edge robustness: the last pre-window commit is 2026-12-11T12:00:10Z (gap 1194 s to the first in-window
commit 12:30:04Z) and the first post-census commit is 2026-12-12T00:52:58Z (358 s after the census).
Both gaps exceed the measured offset range (107–141 s), so no land crosses either window edge when the
clock is swapped — the E1 count is the same on either clock.

### E3 — This seat's SL-A case (git1), commit `cafcb95669cd`

Row `t_26121120523977414c`, subject "SL-A A-c12-free-model-price-check (burst agent git1)", touching
`skills/superleader/references/cost-routing.md` (3 insertions, 3 deletions; `git show --stat`,
2026-12-12). Committer time 2026-12-11T22:00:11Z (written `17:00:11-05:00`); brief `done_at`
2026-12-11T22:02:32Z; offset 141 s, the largest of the four E2 cases — so this row is the conservative
case for the offset range, not an outlier to drop. This seat landed 8 times in the window: 1 fill study
(12:45:11Z, E4) and 7 feeder rows (SL-A at 13:14:56Z, 14:30:11Z, 17:45:02Z, 19:45:17Z, 20:45:06Z and
22:00:11Z, plus the SL-PLAN brief at 16:44:59Z).

### E4 — The 11 SL-GOAL fill lands: all in the first 16 minutes of the window

| Commit time (UTC) | Sha | Seat | Row | Tag |
|---|---|---|---|---|
| 2026-12-11T12:30:27Z | `21935510fc02` | git35 | `t_2612110522518097be` | fill15 |
| 2026-12-11T12:30:32Z | `a2fd8b49cb1d` | git13 | `t_261211063153bd01ea` | fill5 |
| 2026-12-11T12:30:43Z | `d14ad3f18c3c` | git41 | `t_2612110632001fdebc` | fill5 |
| 2026-12-11T12:30:45Z | `c229422d8f42` | git12 | `t_261211052227bdcb37` | fill15 |
| 2026-12-11T12:30:58Z | `4316ad0a51b8` | git43 | `t_261211053238224c2f` | fill17 |
| 2026-12-11T12:31:04Z | `4db478dc8d8b` | git16 | `t_261211053233a72bcd` | fill17 |
| 2026-12-11T12:43:00Z | `914304e9b5e3` | git4 (B) | `t_261211022142176eae` | untagged study |
| 2026-12-11T12:44:53Z | `a095fa50ac2d` | git46 | `t_26121105324122fcc2` | fill17 |
| 2026-12-11T12:45:11Z | `74c11ed97577` | git1 | `t_26121105323093ab8d` | fill17 |
| 2026-12-11T12:45:18Z | `9d74afae64d0` | git9 | `t_2612110532360340aa` | fill17 |
| 2026-12-11T12:45:26Z | `7f9906c5e812` | git37 | `t_26121105225406ade5` | fill15 |

Last fill land 12:45:26Z; the remaining 12 h 01 m 34 s to the census contain zero SL-GOAL lands. These
11 rows are the tail of the morning fill waves (their row ids are all `t_26121105…`/`t_26121106…`,
filed before the window), landed at the window's open — not a fill wave filed inside the window.

### E5 — Feeder rounds inside the window

SL-PLAN rounds 20–26 each landed complete inside the window (5 area commits each: A B, C D, E F, G H, I);
round 27 landed 4 of 5 before the census — I at 22:00:13Z (git7 `e5fb7b87…`), G H at 23:30:15Z (git11),
A B at 2026-12-12T00:00:19Z (git8), E F at 00:15:18Z (git10) — with areas C D not landed by the census
(the next commits after the census, 00:52:58Z, are a kit commit and a Feed filing, not the C D land).
At the census, round 27 is therefore 4/5 landed, not landed and not absent.

### E6 — Cluster shape and Feed filings

Lands form 22 clusters (>120 s break): spans are seconds (largest cluster spans are the two opening
clusters, 60 s and 146 s), inter-cluster gaps run 716 s–4510 s (median 1766 s). By quarter-hour of the
committer minute, 63 of 96 lands (65.6%) fall in :30–:44 batches, 17 at :45–:59, 9 at :15–:29, 7 at
:00–:14. Feed filings arrive hourly at :52 (11 commits, 2026-12-11T12:52:55Z–23:52:40Z, no 15:52 filing)
and file 49 planned briefs with 3 dropped in total (sum of the subjects' counts) — future feeder work,
not overnight lands.

### E7 — Overnight sub-window cross-check against the brief (git7 allocation, B)

The brief states 8 feeder rows landed 22:02–00:17Z in this span. On the git clock they are exactly:
`cafcb95669cd` SL-A git1 22:00:11Z, `e5fb7b8707fa` SL-PLAN r27 I git7 22:00:13Z, `86abdff0b475` SL-F
git4 22:15:10Z, `4a23bca41dbc` r27 G H git11 23:30:15Z, `38e65a14bbc1` SL-C git2 23:30:17Z,
`012e694fae00` SL-G git5 2026-12-12T00:00:15Z, `a4a92bbea3cf` r27 A B git8 00:00:19Z,
`ee4642a53272` r27 E F git10 00:15:18Z — 8 feeder lands, no fill lands, endpoints matching the brief's
done_at window (22:02:32Z first, 00:17:05Z last, both B). Interior `done_at` values are not quoted in
the brief and are not estimated here.

## Findings

- F1. **The overnight window is a feeder window.** 85 of 96 lands (88.5%) are SL-next feeder rows
  (SL-PLAN rounds 20–27 plus SL-letter executions); SL-GOAL fills are 11 (11.5%), and all 11 landed in
  the window's first 16 minutes (E4). Any "overnight throughput" number pooled across sources hides
  this: after 12:45:26Z the fill share is 0/85 remaining lands.
- F2. **Counting Feed filings as lands inflates the window by 11 (11.5% of lands).** The 11 `Feed:`
  commits file 49 future briefs (3 dropped); they land nothing (E6). A done-list count and a
  commit-list count differ by exactly these non-lands unless the bucket is named.
- F3. **Git commit time is not `done_at`, by a measured 107–141 s (n=4, median 116 s).** The offset is
  small against the window (12 h 17 m) and against both edge gaps (1194 s before, 358 s after, E2), so
  window membership is clock-robust here — but per-row ordering inside a seconds-wide cluster is not:
  inter-land gaps inside clusters are 0–26 s, far below the offset.
- F4. **An untagged subject hides a fill-class land.** `914304e9b5e3` carries no `SL-GOAL` prefix; only
  its diff (`studies/ready-wave-composition-1210.md`) and the brief's git4 allocation place it.
  Subject-prefix counting alone undercounts fills by 1 of 11 (9%).
- F5. **Freeze cuts a round, not just a clock.** Round 27 is 4/5 landed at the census (C D missing, E5).
  A census that reports "r27 landed" overstates by the missing fifth; "r27 not landed" buries four
  landed area rows.
- F6. **Lands arrive in supervisor batches, not steadily.** 22 clusters, median inter-cluster gap
  1766 s (≈29 min), 65.6% of lands in :30 quarter batches, Feed filings hourly at :52 (E6). Hourly
  land counts (23, 5, 9, 1, 8, 11, 1, 10, 10, 10, 3, 2, 3 by UTC hour from 12:00Z) measure batch
  scheduling, not seat speed.

## Ranked accounting rules (scored; winner first)

Weights: count accuracy 0.35, clock discipline 0.25, cost/risk 0.25, measurability 0.15. Scores 1–5
(5 best; cost 5 = cheapest).

| Rank | Rule | Accuracy | Clock | Cost | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | Count every wave in three named buckets — SL-GOAL fill lands, feeder lands (SL-PLAN split from SL-letter), Feed non-land filings — each bucket with its clock named; state the untagged-subject trap (F4) as a diff check, not a guess | 5 | 4 | 5 | 5 | **4.75** |
| 2 | Keep two clocks apart and bound the offset: quote `done_at` only where the board gives it; for git-only reconstruction state the measured offset range (here 107–141 s, n=4) and verify both window edges against it (E2) | 4 | 5 | 4 | 4 | 4.25 |
| 3 | Slice windows at landless gaps and name partial rounds at the freeze (r27 = 4/5, areas named) instead of binary landed/not (F5) | 4 | 4 | 5 | 3 | 4.10 |
| 4 | Report batch shape with counts: clusters, inter-cluster gap median, Feed filed/dropped sums (F6, E6) — filed briefs are tomorrow's feeder lands, never today's | 3 | 3 | 5 | 4 | 3.65 |
| 5 (REJECTED) | Count all window commits as lands and read commit time as `done_at`: inflates lands by 11 Feed filings (11.5%) and misstates every per-row time by 107–141 s (F2, F3) | 1 | 1 | 5 | 2 | 2.15 |

Winner: rule 1. It is the only rule that fixes the two largest errors at once — the feed/fill confusion
(F1: 85 vs 11) and the non-land inflation (F2: 11) — and it costs one classification pass over subjects
already in the done list. Rule 2 ranks second because without it rule 1's per-row times silently mix
clocks (F3); rule 3 prevents the freeze from inventing a completed round (F5); rule 4 is context that
stops batch cadence being read as seat performance (F6). Rule 5 is rejected despite being free: it is
wrong by a measured 11 commits and a measured 107–141 s per row.

First executable step (rule 1+2, as its own builder row, no code in this study row): add
`tools/wave_accounting.py` (stdlib only; replays `git log --all --format='%H|%cI|%s'`, classifies by the
Method rules above, takes `--since/--until` in UTC) and `tests/test_wave_accounting_1210.py` written red
first — its fixture subjects include a `Feed:` filing, a kit commit, and an untagged study subject like
`914304e9b5e3`, and must fail today (no such tool) and pass after. Check: that test green plus the tool
reproducing E1's 96 = 85 + 11 (and 11 Feed excluded) for the window above, with the E2 offset table
accepted as an explicit `--done-cases` input, never computed.

## Sources

Age classes per the brief: tool/api sources within 60 days, method sources within 2 years of the study
date (2026-12-12); all sources below are dated 2026-12-10 to 2026-12-12, inside their class.

- tool: git land history of this clone — committer times, subjects, diffs for `cafcb95669cd`,
  `914304e9b5e3`, `ee4642a53272` — 2026-12-11 — `git log --all` at HEAD `bdd9f42…` (replayed 2026-12-12)
- tool: this row's brief allocations — census freeze 2026-12-12T00:47Z, done_at for git1 SL-A
  2026-12-11T22:02:32Z, git8 r27 2026-12-12T00:02:07Z, git10 r27 2026-12-12T00:17:05Z, git11 r27
  2026-12-11T23:32:19Z, git4 READY 2026-12-11T12:44:28Z, git7 sub-window 22:02-00:17Z (8 shown) —
  2026-12-12 — row `t_2612120048236faaa1` brief (hub, quoted in E2/E3/E7)
- method: lander wave batching — cluster definition, two-clock discipline, subject-prefix composition —
  2026-12-11 — `studies/lander-wave-batching-1210.md:93-123,154-188`
- method: filing-to-claim latency — snapshot-clock discipline for counts — 2026-12-11 —
  `studies/filing-claim-latency-1210.md:171-174`
- method: wave18 feeder (non-fill) rows definition and this seat's SL-A case shape — 2026-12-11 —
  `tests/test_wave18_feeder_rows_1210.py:80-87`
- method: planner-round lessons — rounds as feeder-input producers — 2026-12-10 —
  `studies/git9-planner-round-lessons-1210b.md:1-4`
- tool: next-rows feeder intake — planner briefs land in `docs/next_rows/` — 2026-12-11 —
  `docs/next_rows/README.md:3`

Dated sources inside their class: 7.

## CHECK output (measured, not claimed; filled from the checker run — numbers only, no new dates)

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/overnight-wave-accounting-1210.md` -> 60, exit 0
(checker run; >=5 dated lines satisfied).
Freshness: `python3 tools/study_freshness_check.py studies/overnight-wave-accounting-1210.md`
-> exit 0, no STALE line (dated=17 counted).
Full suite: `python3 -m pytest -q` -> 5060 passed, 4 skipped, 309 xfailed, exit 0 (checker run;
this row adds no code).

## READY note (for row t_2612120048236faaa1; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_2612120048236faaa1 <sha>` — the study file `studies/overnight-wave-accounting-1210.md`
added on this branch (one file changed; harness `opencode.json` edit excluded, see Scope note). The
brief CHECK, freshness tool and full-suite outputs are pasted in the CHECK output section above.
Stand-down check (done-when 0): the file did not exist on this base (`studies/` listing 2026-12-12: no
`*overnight*` or `*accounting*` slug), so no sibling row's landing stands this row down.

## Row handoff note (for row t_2612120048236faaa1)

- STUDY (FIRST-GO): ASKS overnight landings 2026-12-11T12:30Z..2026-12-12T00:47Z counted by source wave
  with done_at evidence, SL-A 22:02:32Z as the worked case. BEST reuse-after-audit (lander
  cluster/two-clock method, wave18 feeder definition); gap owned here is the overnight window count.
  DATA: 107 window commits = 96 lands (85 feeder, 11 SL-GOAL fills, all fills by 12:45:26Z) + 11 Feed
  filings (49 filed, 3 dropped); clock offset n=4, 107-141 s, median 116 s; window edges robust
  (1194 s / 358 s gaps). PLAN: replay git log -> classify -> reconcile (B) done_at cases -> check edges
  -> ranked rules -> checker. DONE-10/10: this file only, >=5 dated in-class sources, scored ranking
  with winner, first executable step, stand-down checked on base.
- First executable step: `tools/wave_accounting.py` + red-first `tests/test_wave_accounting_1210.py`
  fixture (Feed/kit/untagged subjects), reproducing 96 = 85 + 11 for this window.
- CHECK outputs: see CHECK output section (filled from the checker sub-agent run before commit).
- Only file changed: `studies/overnight-wave-accounting-1210.md` (new).

## FILES

studies/overnight-wave-accounting-1210.md (new, this file only)
