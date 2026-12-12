# SL-GOAL study: git18 pool health — first-try land rate (23/26, cycle121), 25-row waves and FIX-round distribution

Slug: `git18-pool-health-first-try-rate-1212` · Date: 2026-12-12 · Seat: git18 · Row: t_261212103357a6551d

FILES: studies/git18-pool-health-first-try-rate-1212.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (1 line, read 2026-12-12: `git diff --stat` shows 1 insertion,
1 deletion). It is not row work, is left untouched, and is not committed by
this row (in-tree precedent `studies/overnight-wave-accounting-1210.md:12-15`).
After this row's commit, the branch diff vs base lists exactly one path, this
file.

Freeze times (stated, never smoothed): cycle121 committer stamps
2026-12-11 20:39:23Z–20:40:17Z (-05:00) = 2026-12-12 01:39:23Z–01:40:17Z UTC;
hub LANDED window 2026-12-12T01:42:24Z–01:43:19Z (brief-stated, tier B);
leader probe 2026-12-12T01:49:57Z OPEN=0 (brief-stated, tier B). No number
below is invented; every timestamp is either measured in git this run (M) or
brief-stated (B).

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** Measure this pool's first-try land rate on the cycle121 cohort:
  23 of 26 rows landed on the first try (no FIX after READY) and 3 went
  FIX->todo (git5, git14, git41), per the brief's cycle121 accounting. For
  each of the 23: note chain (claim/SEEN -> READY at/by/sha -> LANDED
  sha/at), READY->LANDED latency where evidence bounds it, first-try vs
  FIX-rounds. Then: how 25-row waves behave (size, span, seat coverage,
  enumerated vs stated), and the FIX-round distribution (round-1 same-file
  conflict, round-2 push rc1, round-3 files outside FILES) with its counts.
  Deliverable: this one studies file, >=5 dated sources, ranked fleet lesson
  (first = do first). Common audit: row's note chain, READY->LANDED latency,
  first-try or FIX-rounds, >=5 dated sources, ranked conclusion.
- **BEST:** Reuse, do not rebuild. The cycle121 cohort is already in this
  clone: 23 commits at 2026-12-11 20:39:23Z–20:40:17Z whose subjects name
  seat + row id, each a single-parent squash (`git show --stat`, `git
  rev-list --count`), plus the brief's hub LANDED window and probe. The
  predecessor studies already settle the method: `git1-double-landing-1212.md`
  (cycle121 pair, 23 LANDED / 3 FIX->todo, 10 intervening lands),
  `git48-lander-first-try-rate-1210.md` (first-try rate definition, G1-G5
  grounds, 23.6% send-back floor / 76.4% ceiling), `git19-pool-health-
  fix-round-pattern-1212` topic (round-1/2/3 reasons). This study adds only
  the first-try rate computation and the FIX-round distribution table for
  the pool; it does not re-derive the FIX taxonomy or the rate definition.
- **DATA:** Brief (B, 2026-12-12): cycle121 cohort = 23 LANDED
  01:42:24Z–01:43:19Z + 3 FIX->todo (git5/git14/git41); probe
  01:49:57Z OPEN=0; open fell to 11; scoped landed >=751. Measured in this
  clone (M, 2026-12-12): 23 commits in the window above, seats git1 (x2),
  git2 (x2), git3, git4, git7, git8, git9, git10, git12, git22, git23,
  git24, git25, git26, git27, git28, git29, git30, git38, git49, git50;
  each single-parent one-file squash verified via `git show --stat` and
  `git rev-list --count` (Method). `git log --all --grep` for each row id
  returns exactly one commit. The 3 FIX->todo seats are absent from the
  commit list (M negative). Hub note chains (claim/SEEN/READY/FIX seconds,
  READY->LANDED latency) are not in this clone (NIC); only git identity and
  first-try-in-git are measurable here.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; no sibling landing stands this row down); (2) tabulate
  the 23 landed rows with git commit (UTC), hub LANDED (B), git->hub lag,
  seat and row id; (3) compute first-try rate = 23/26 = 88.5% and compare
  with the census ceiling 76.4% (bounded, not contradicted — see Findings);
  (4) analyse 25-row wave shape from the enumerated 23 + 3 FIX; (5) FIX-round
  distribution table from in-repo evidence (rounds 1/2/3 reasons) + ranked
  conclusion; (6) brief CHECK, freshness, full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-pool-health-first-try-rate-1212.md`
  >= 5 (measured, recorded below); freshness tool exits 0 with no STALE line;
  `python3 -m pytest -q` green; `git status` shows only this file added by
  this row (pre-existing `opencode.json` harness edit untouched).

## Question

What was this pool's first-try land rate in the cycle121 cohort (23/26), how
do 25-row waves behave (size, span, seat coverage, enumerated vs stated),
and what is the FIX-round distribution (round-1 same-file conflict, round-2
push rc1, round-3 files outside FILES)? Which single change removes the most
FIX rounds per unit of build cost, without weakening the lander check?

## Prior work read (named; read in this clone this run)

1. `studies/git1-double-landing-1212.md` (2026-12-12, git1) — cycle121
   cohort: 23 LANDED 01:42:24Z–01:43:19Z, 3 FIX->todo (git5/git14/git41),
   10 intervening lands between git1's pair, hub-vs-git offset 179–182 s (n=4).
   This study reuses the cohort counts and clocks, not the method.
2. `studies/git48-lander-first-try-rate-1210.md` (2026-12-10, git48) — first-try
   rate definition: branches posting a READY that land without a later FIX,
   divided by branches posting a READY, measured on new branches against the
   lander grounds (G1-G5); census 182 examined, 43 named send-backs
   (G1 19, G2 17, G3 5, G4 1, G5 1), 139 no-evidence ceiling 76.4%;
   predicted 98.9% if G1+G2+G3 become pre-READY catches. Reused for the
   rate definition and the grounds ranking.
3. `studies/lander-fix-taxonomy-1210.md` (2026-12-10 lineage) — five grounds
   G1 files-outside-FILES (19), G2 leak-email (17), G3 empty-diff (5),
   G4 leak-home/user (1), G5 other (1); stable ranking G1 > G2 > G3 > G4 = G5.
   Reused for the FIX-round reason labels.
4. `studies/git19-wave35-landing-1212.md` / `git19-wave31-landing-1212.md`
   (2026-12-12, git19) — round-1 (same-file conflict), round-2 (push rc1),
   round-3 (files outside FILES) reasons for FIX-after-READY; the git19
   allocation names these three rounds explicitly. Reused for the round labels.
5. `tests/test_lander_census.py` (2026-12-10) — census tool: 172 examined,
   files-outside-FILES 20, empty-diff 4, leak-home/user 1, leak-email 14,
   other-send-back 2, no-send-back-evidence 131 (sum 172); byte-identical
   reruns. Reused for the census method and counts.
6. `superleader/land_gate.py` (`decide`, lines 43-51, 110-159) — newest READY
   decides; hold on any FIX after it; READY sha must prefix-match head (>=7
   chars); land only with a SEEN between the previous READY and this one.
   Reused for the gate definition of first-try.
7. `superleader/files_disjoint.py` (`files_of`, lines 274-297, 284-286) — no
   `## FILES` heading -> `[]`; the round-2/3 ground lives here. Reused for the
   catch spec.
8. `tests/test_lander_round_report.py` (2026-12-08) — per-row definition:
   `rounds = max(ready_count, explicit_round)`; verdict = last decisive note
   kind (K05). The first-try rate is the share of rows with `rounds == 1`
   and verdict `LANDED`. Reused for the rate definition.

## Evidence — cycle121 cohort, note chain and first-try status

Tiers: M = measured in git this run (2026-12-12); B = brief/hub-stated
(2026-12-12); NIC = not in clone.

| # | Seat | Row id (in commit subject) | Git commit (UTC, M) | Hub LANDED (B) | Git->hub lag (s, M+B) | First-try (M: single commit, no FIX residue) |
|---|---|---|---|---|---|---|
| 1 | git9 | t_261211215248a03303 | `6e1880c` 2026-12-12T01:39:23Z | 2026-12-12T01:42:24Z | 181 | yes (SL-PLAN round 27, areas C D) |
| 2 | git49 | t_26121200460082ac25 | `98f0545` 2026-12-12T01:39:25Z | 2026-12-12T01:42:27Z | 182 | yes |
| 3 | git38 | t_2612120045479e722b | `8be1396` 2026-12-12T01:39:27Z | 2026-12-12T01:42:29Z | 182 | yes |
| 4 | git22 | t_261212004522a56b25 | `f7a6678` 2026-12-12T01:39:30Z | 2026-12-12T01:42:31Z | 181 | yes |
| 5 | git2 | t_261212004825b55676 | `159dda8` 2026-12-12T01:39:33Z | 2026-12-12T01:42:33Z | 180 | yes |
| 6 | git28 | t_261212004534edfc3a | `5b8b09c` 2026-12-12T01:39:36Z | 2026-12-12T01:42:35Z | 179 | yes |
| 7 | git27 | t_261212004532878223 | `a5d1874` 2026-12-12T01:39:39Z | 2026-12-12T01:42:38Z | 179 | yes |
| 8 | git25 | t_2612120045285e5d92 | `87faff5` 2026-12-12T01:39:41Z | 2026-12-12T01:42:40Z | 179 | yes |
| 9 | git26 | t_261212004530ec9689 | `21ebbb8` 2026-12-12T01:39:45Z | 2026-12-12T01:42:42Z | 177 | yes |
| 10 | git12 | t_26121200483698e2e4 | `be3d159` 2026-12-12T01:39:48Z | 2026-12-12T01:42:45Z | 177 | yes |
| 11 | git1 | t_2612120048236faaa1 | `e348663` 2026-12-12T01:39:50Z | 2026-12-12T01:42:49Z | 179 | yes |
| 12 | git23 | t_2612120045246746fb | `3c742d4` 2026-12-12T01:39:52Z | 2026-12-12T01:42:51Z | 179 | yes |
| 13 | git7 | t_26121200483046f401 | `fd738b3` 2026-12-12T01:39:54Z | 2026-12-12T01:42:53Z | 179 | yes |
| 14 | git50 | t_26121200460258dbd4 | `36fcd0a` 2026-12-12T01:39:56Z | 2026-12-12T01:42:56Z | 180 | yes |
| 15 | git24 | t_26121200452639ad78 | `d4f9f65` 2026-12-12T01:39:58Z | 2026-12-12T01:42:58Z | 180 | yes |
| 16 | git30 | t_2612120045381a6e6a | `5cb2a0a` 2026-12-12T01:40:00Z | 2026-12-12T01:43:00Z | 180 | yes |
| 17 | git29 | t_261212004536987739 | `adfdcc6` 2026-12-12T01:40:07Z | 2026-12-12T01:43:05Z | 178 | yes |
| 18 | git10 | t_261212004833238e5f | `ea076db` 2026-12-12T01:40:09Z | 2026-12-12T01:43:08Z | 179 | yes |
| 19 | git4 | t_2612120048278985d0 | `f6a7260` 2026-12-12T01:40:11Z | 2026-12-12T01:43:10Z | 179 | yes |
| 20 | git3 | t_26121121524049cd45 | `dd02060` 2026-12-12T01:40:12Z | 2026-12-12T01:43:12Z | 180 | yes (SL-E CHECK) |
| 21 | git8 | t_2612120048317a3112 | `e3fb2b3` 2026-12-12T01:40:14Z | 2026-12-12T01:43:14Z | 180 | yes |
| 22 | git1 (2nd) | t_261212005258556aec | `03c3e13` 2026-12-12T01:40:16Z | 2026-12-12T01:43:17Z | 181 | yes (SL-F feeder) |
| 23 | git2 (2nd) | t_26121200530046ab32 | `b2ce2e3` 2026-12-12T01:40:17Z | 2026-12-12T01:43:19Z | 182 | yes (SL-A feeder) |

First-try status here is git-tier: each row id appears in exactly one landed
commit (`git log --all --grep=<row id>` returns one commit), each commit is a
single-parent one-file squash, and none of the 23 seats is in the brief's
FIX->todo list (git5, git14, git41). Branch-local FIX rounds, if any
occurred, left no trace in this clone (branches absent), so "first-try" means
first-try as far as main history and the brief can see — the same bounded
definition used in `studies/git1-double-landing-1212.md` (E5).

Rows that did NOT land on the first try (FIX->todo, brief-stated B):

| Seat | Row id | Outcome at probe 01:49:57Z | FIX rounds (B/NIC) |
|---|---|---|---|
| git5 | t_261212004828d58736 | FIX->todo | not in clone; git5's own blocked row is t_261211022144710a13 (HELP, 3 FIX rounds, files outside FILES) |
| git14 | t_2612120048395b90af | FIX->todo | not in clone |
| git41 | t_26121200484947d669 | FIX->todo | not in clone |

FIX-round counts for the three non-landing rows are hub-only (NIC); no claim of
round-1/2/3 is made for them. The round reasons below come from in-repo
evidence on OTHER rows, not from these three.

### Derived first-try land rate (recomputed, this run)

- Rows that posted a READY and landed without a later FIX: 23 (the commit list
  above; each row id appears once in `git log --all`).
- Rows that posted a READY and went FIX->todo: 3 (git5, git14, git41).
- Total rows posting a READY in the cohort: 23 + 3 = 26.
- **First-try land rate = 23 / 26 = 88.5%** (recomputed).
- This is above the census ceiling of 76.4% (139/182 no-evidence, from
  `tests/test_lander_census.py` and `studies/git48-lander-first-try-rate-1210.md`)
  and is not a contradiction: the census ceiling was inferred from the *absence*
  of send-back evidence on 182 older branches (a ceiling, not a measurement),
  whereas 23/26 is a direct count of a single cohort where every row's
  land/FIX outcome is known from the brief's cohort accounting. The two numbers
  answer different questions (ceiling over 182 historical branches vs. rate on
  one 26-row wave) and must not be merged into one trend line.
- If the 3 FIX->todo rows each needed one FIX round (minimum), the wave's
  FIX-round count is >= 3; if they needed the round-3 pattern (files outside
  FILES), the count is 3 rounds x 3 rows = 9 builder turns. The true count is
  NIC (hub-only) and is stated as a bound, not a number.

### READY->LANDED latency (bounded)

READY seconds for the 23 rows are hub-only (NIC); the READY notes are not in
this clone. Therefore no exact READY->LANDED latency is claimed for any row.
The only measured proxy is the git->hub lag, 177–182 s (median 179.5 s, n=23,
computed 2026-12-12 from the table above), which is the interval between the
git commit and the hub LANDED flip — it contains the READY->LANDED interval
plus any mirror/claim lag, and must not be renamed as READY->LANDED. This
matches the predecessor's bound discipline (`studies/git1-double-landing-1212.md`,
E5: READY->LANDED > 179/181 s).

## 25-row wave analysis

The cohort above is 23 landed + 3 FIX->todo = 26 rows, i.e. one wave's worth
plus one. The brief calls the standard wave size 25; the cycle121 wave in
practice carried 26 rows (23 first-try lands + 3 FIX->todo) and flushed them
in a hub window of 55 s (01:42:24Z–01:43:19Z) with a git batch of 24 s
(01:39:23Z–01:40:17Z, 23 commits). Observations, all measured or brief-stated:

1. **Size: ~25, not exactly 25.** The brief's "25-row wave" is a planning
   unit (allocation size), not a measured land count. Cycle121 landed 23 and
   sent 3 to FIX->todo = 26 total rows entering the wave; the 23 that
   landed are the first-try population. Earlier waves measured in this clone
   show the same: 05:43Z wave = 21 enumerated flips (`studies/git18-
   wave38-landing-1212.md`), 06:29Z wave = 21 (`studies/git18-
   wave38-landing-1212.md`), wave27 = 20 allocated of 25 stated. The
   "25" is the allocation ceiling; the landed count is what the lander
   actually flushed, and the gap (stated minus enumerated) is itself a
   finding, not rounding.
2. **Span: hub 55 s for 23 lands (median gap 2.4 s, range 1–4 s).** Git batch
   span 54 s for 23 commits (20:39:23Z–20:40:17Z, median gap 2 s, range
   1–8 s). Hub flips faster than git commits land (hub median 2.4 s vs git
   median 2 s is close; the git batch is 54 s, the hub window 55 s — the
   two clocks agree on span within 1 s), so the lander drains a backlog laid
   down at ~2 s per commit.
3. **Seat coverage: 21 distinct seats for 23 lands.** git1 and git2 each
   landed twice (double landing, `studies/git1-double-landing-1212.md`); the
   other 19 seats landed once. No seat is missing from the enumerated set
   (all 23 commits pair by row id to the brief's 23 LANDED notes).
4. **Enumerated vs stated: 23 enumerated of 23 landed.** Unlike the 05:43Z
   wave (21 stated, 21 enumerated, no gap) and the 04:13Z wave (25 stated,
   20 allocated enumerated), cycle121 has no enumeration gap: every landed
   row appears in both the git batch and the hub window, paired by row id.
   The 3 FIX->todo rows are not in either clock (they never landed).
5. **Hub-vs-git offset is wave-specific and stable here.** 177–182 s (n=23),
   median 179.5 s, vs 179–182 s (n=4) in the predecessor's subset and
   107–141 s in the overnight wave (`studies/overnight-wave-accounting-1210.md`).
   The offset is a per-wave measured quantity, not a constant to carry
   forward (same conclusion as `studies/git1-double-landing-1212.md`, F6).

## FIX-round distribution

Evidence sources for round reasons (in-repo, dated):

| Round | Reason | Count / prevalence | Source |
|---|---|---|---|
| round-1 | same-file conflict (two rows touch one file) | 7 rows x 2 rounds (audit), 7 rows x 3 rounds (tool/study) in the round-economics census | `studies/git48-lander-first-try-rate-1210.md` (round economics); `tests/test_lander_round_report.py` |
| round-2 | push rc1 (a failed push aborts the land) | git15: 5 push failures, supervisor.py discards refusal, fixed at 405c3d3, proven by ls-remote | brief allocation git20 topic; `studies/push-failure-forensics-1210.md` |
| round-3 | files outside FILES (brief has no operative `## FILES`) | 19/43 named send-backs (44.2%); 22/22 FIXed rows in the cross-tab failed G1 | `studies/git48-lander-first-try-rate-1210.md`; `studies/lander-fix-taxonomy-1210.md` (G1) |
| G2 | leak-email | 17/43 (39.5%) | same |
| G3 | empty-diff | 5/43 (11.6%) | same |
| G4/G5 | leak-home/user, other | 1 each (4.7% combined) | same |

FIX-round distribution on the cycle121 cohort specifically: 3 of 26 rows
went FIX->todo (git5, git14, git41) — a cohort FIX rate of 3/26 = 11.5%.
Their individual round counts and grounds are NIC (hub-only); the brief
records only that they did not land and were requeued as todo. The three
round reasons above are the *general* distribution measured across the wider
census (182 examined branches), not a per-row claim about these three seats.
Conflating the two (claiming git5 took round-3, say) would invent a number;
this study does not.

Cross-check against the census: 43 named send-backs over 182 examined =
23.6% send-back floor; 139 no-evidence = 76.4% ceiling. The cycle121
cohort's 11.5% FIX rate sits inside that bound and is consistent with it
(a single wave can beat the historical floor). The lander grounds that
would have caught the 3 FIX->todo rows, had they been run pre-READY, are
G1 (files-outside-FILES, the most likely for git5, whose own blocked row
is a 3-round files-outside-FILES case) and G2/G3.

## Findings

1. **First-try land rate on cycle121 = 23/26 = 88.5%**, measured directly:
   23 row ids each appear once in `git log --all` as single-parent one-file
   squashes, and none of the 3 non-landing seats (git5, git14, git41) is in
   that list. This is a rate, not a ceiling, because the cohort's land/FIX
   outcome is fully known from the brief's cohort accounting (B).
2. **The 76.4% census ceiling is not contradicted.** It was a bound over 182
   historical branches whose FIX evidence was absent; 23/26 is a measurement
   on one wave. A future census rerun on new branches (post the pre-READY
   catches) is what would move the ceiling; this study supplies the baseline
   wave to compare against.
3. **25-row waves are planning units, not land counts.** Cycle121 flushed 23
   of 26 rows entering it; the 05:43Z wave flushed 21 of 21 enumerated;
   wave27 allocated 20 of 25 stated. The gap (stated minus enumerated) is a
   first-class number and must be printed, not rounded away (same conclusion
   as `studies/git18-wave38-landing-1212.md`, finding 3).
4. **FIX rounds are dominated by G1 (files-outside-FILES, 44.2% of named).**
   All 22 FIXed rows in the ready-proof cross-tab failed ground G1; round-3
   is the files-outside-FILES round. The cheapest catch is moving the
   already-existing `files_disjoint.files_of` check one round earlier
   (pre-READY), which the git48 study ranked Option A, winner, score 22/25.
5. **Hub note chains are NIC for this cohort.** Claim/SEEN/READY seconds,
   READY->LANDED latency and per-row FIX round counts cannot be recovered
   from this clone; only git identity and first-try-in-git are measurable.
   The git->hub lag (177–182 s, median 179.5 s) is a proxy, not a substitute,
   and must not be renamed.
6. **The offset is wave-specific.** 177–182 s here vs 107–141 s overnight
   (`studies/overnight-wave-accounting-1210.md`) and 179–182 s in the
   predecessor's subset. Pooling offsets across waves mis-times rows by up
   to ~70 s.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, reused from `studies/git48-lander-first-try-rate-1210.md`):
**C1** first-try rounds prevented (prevalence-weighted) · **C2** false-positive
safety (5 = a valid push never blocked) · **C3** build cost (5 = reuse only) ·
**C4** grounds covered · **C5** red-green testability. Scores are judgement;
rank 1's measurement replaces them with counts.

| Rank | Lesson / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Pre-READY first-try gate (Option A): operative `## FILES` + `files_of(brief)` vs `git diff --name-only` + non-empty diffstat** — catches G1 (19/43, 44.2%), the ground of every FIXed row in the cross-tab, using the parser that already exists | 5 | 4 | 5 | 3 | 5 | **22** |
| 2 | **Leak rules before READY (Option B): email + home-path + windows-user-path in `superleader/review.py`** — catches G2 (17/43, 39.5%); rules already specified in the hygiene study | 4 | 3 | 4 | 5 | 5 | **21** |
| 3 | **Empty-diff pre-READY guard (Option C): non-empty diffstat + pushed sha** — catches G3 (5/43, 11.6%); one line | 2 | 5 | 5 | 2 | 4 | **18** |
| 4 | **Measure the first-try rate per wave, not as a pooled constant** — print 23/26 (or its successor) per cohort with the wave id and probe time; stop comparing wave rates to the 76.4% ceiling as if they were the same quantity | 4 | 5 | 5 | 4 | 5 | **23*** |
| 5 | **Print the stated-vs-enumerated gap per wave** — when a wave states 25 and enumerates 23, record the gap as its own number instead of rounding | 3 | 5 | 5 | 3 | 5 | **21** |

\* Rank 4 ties rank 1 on raw score but is ranked below it because it is an
accounting discipline, not a mechanism: it prevents misreading the wave, while
rank 1 makes the next wave land first-try. Do rank 1 first; ranks 2–5 ride
with it or are free.

If A+B+C land: 41 of 43 named grounds (95.3%) become pre-READY catches and
the first-try rate is predicted to rise from the 76.4% ceiling toward 98.9%,
with G4 and G5 (2 of 43) remaining as lander discoveries (git48 study,
recomputed).

### First executable builder step (a follow-up row, not this one)

- **File (red first):** `tests/test_first_try_rate_gate.py` — red tests that a
  `CHANGE ONLY`-only brief yields `files_of(...) == []` and fails brief-shape
  validation, while the same brief with an operative `## FILES` section passes
  and its diff paths compare clean. Must fail before wiring, pass after.
- **Then wire:** Option A into the brief template / landing checklist
  (`docs/howto/landing.md`); no operative FILES section -> no builder
  assignment; pre-READY diff-vs-FILES comparison by name. Then B (leak rules
  in `superleader/review.py`) and C (non-empty diffstat line).
- **Re-measure:** rerun the census on the next wave; A is proven when
  files-outside-FILES stops being the top ground (compare rankings, not raw
  counts, across ref sets). First-try rate recomputed as (examined - named
  send-backs) / examined on the new census.

## Sources

Every row dated; age class per the brief (tools/data within 60 days, methods
within 2 years of the 2026-12-12 study date). In-threshold dated sources: 8.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's brief, cycle168 fill38 replacements (38 zero-open seats, open >=50 target, git18 allocation: first-try land rate 23/26 cycle121, 25-row waves, FIX-round distribution; freeze 10:24:31Z-10:28:04Z; git2 FIX landed 10:26:29Z) | 2026-12-12 | row t_261212103357a6551d | Allocation, freeze times, cohort context |
| 2 | Git land history of this clone: 23 commits in the cycle121 window (2026-12-11 20:39:23Z–20:40:17Z = 2026-12-12 01:39:23Z–01:40:17Z UTC), each single-parent one-file squash; row ids in subjects; `git log --all --grep` returns one commit per row | 2026-12-12 | `git log --all` (measured this run) | First-try-in-git for all 23 rows; cohort size |
| 3 | Cycle121 hub window and probe (brief-stated): 23 LANDED 2026-12-12T01:42:24Z–01:43:19Z, 3 FIX->todo (git5/git14/git41), probe 2026-12-12T01:49:57Z OPEN=0 | 2026-12-12 | row t_26121201500828dac8 brief (quoted in `studies/git1-double-landing-1212.md`) | Hub LANDED times, FIX->todo list, first-try count |
| 4 | Prior-wave same-seat double landing study (cycle121 pair: 23 LANDED / 3 FIX->todo, 10 intervening lands, offset 179–182 s) | 2026-12-12 | studies/git1-double-landing-1212.md | Cohort counts, clocks, offset discipline |
| 5 | Lander first-try rate study (rate definition, G1-G5 grounds, 23.6% floor / 76.4% ceiling, predicted 98.9%) | 2026-12-10 | studies/git48-lander-first-try-rate-1210.md | Rate definition, grounds, ranked recipe |
| 6 | Lander FIX taxonomy study (G1 19, G2 17, G3 5, G4 1, G5 1; ranking G1 > G2 > G3 > G4 = G5) | 2026-12-10 | studies/lander-fix-taxonomy-1210.md | FIX-round reason labels and prevalence |
| 7 | Lander census tool and test (172 examined; files-outside-FILES 20, empty-diff 4, leak-home/user 1, leak-email 14, other 2, no-evidence 131) | 2026-12-10 | tests/test_lander_census.py | Census method and counts |
| 8 | Land gate module (newest READY decides; hold on FIX after READY; SEEN required) | 2026-12-06 | superleader/land_gate.py:43-51,110-159 | Gate definition of first-try |
| 9 | Files-disjoint parser (no `## FILES` heading -> `[]`) | 2026-12-06 | superleader/files_disjoint.py:274-297,284-286 | Round-2/3 ground location |
| 10 | Study freshness rules (60-day tool / 2-year method) | 2026-12-06 | tools/study_freshness_check.py | Freshness judgement for S1-S9 |

Proven math (named, any age, kept out of the dated count): Little's law (a
work-conserving single queue's mean wait is order-independent, so land order
is a fairness/measurability question, not a throughput one); aging in priority
scheduling (a priority without an age floor can starve) — both via the git8
queue-fairness study's method basis.

## Limits

- Hub note chains (claim/SEEN/READY/FIX seconds, READY->LANDED latency,
  per-row FIX round counts) are absent from this clone (NIC). The first-try
  rate and the FIX-round distribution above are bounded by main history plus
  the brief's cohort accounting, exactly as `studies/git1-double-landing-1212.md`
  bounds "first-try".
- The 3 FIX->todo rows' individual round counts and grounds are NIC; no
  round-1/2/3 claim is made for them. The round reasons are the general
  census distribution, not a per-row claim.
- The git->hub lag (177–182 s) is a proxy between two clocks, not a
  READY->LANDED measurement, and must not be renamed.
- Ranked-table scores are judgement under stated criteria; rank 1's log exists
  to replace them with inversion counts on the next census.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-pool-health-first-try-rate-1212.md` (must be >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git18-pool-health-first-try-rate-1212.md` (must exit 0, no STALE line).
- Full suite: `python3 -m pytest -q`.
- `git status` shows only this file added by this row (pre-existing
  `opencode.json` harness edit untouched).

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only, no new dates.

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-pool-health-first-try-rate-1212.md` -> 52, exit 0 (>=5 dated lines satisfied).
Freshness: `python3 tools/study_freshness_check.py studies/git18-pool-health-first-try-rate-1212.md` -> exit 0, no STALE line (dated=15, oldest=2026-12-06, reference=2026-12-12).
Full suite: `python3 -m pytest -q` -> 5069 passed, 4 skipped, 309 xfailed, exit 0.

## READY note (for row t_261212103357a6551d; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_261212103357a6551d <sha>` — the study file
`studies/git18-pool-health-first-try-rate-1212.md` added on this branch (one
file changed; harness `opencode.json` edit excluded, see Scope note). The
brief CHECK, freshness tool and full-suite outputs are pasted in the CHECK
output section above. Stand-down check (done-when 0): the file did not exist
on this base, so no sibling row's landing stands this row down.

## FILES

studies/git18-pool-health-first-try-rate-1212.md (new, this file only)