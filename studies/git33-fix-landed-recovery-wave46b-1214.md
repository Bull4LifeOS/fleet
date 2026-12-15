# git33 fix-landed-recovery-wave46b 1214: FIX->LANDED recovery on the wave-46 second cohort (n=9 zero-open slice of n=11, hub 2026-12-14T23:31:55-23:32:20Z) — 0/9 own-row FIX evidenced in the re-measured land cluster 23:28:52-23:29:23Z, no FIX->LANDED leg computable, commit->LANDED bracket [152,208] s

Study date: 2026-12-15

Slug: `git33-fix-landed-recovery-wave46b-1214` · Seat: git33 · This row: `t_261214233702a798a0`
(SL-GOAL fill9 cycle462; filed 2026-12-14T23:37:02Z by row-id decode, tier D) · Scope: the
second-cohort (wave46b) slice of the wave-46 landings — the 9 zero-open seats git5, git7, git17,
git28, git31, git32, git33, git34, git44 emptied when 11 rows landed git at hub
2026-12-14T23:31:55-23:32:20Z (seats git1,5,7,10,17,28,31,32,33,34,44; proofs PASS; git1, git10
still covered and excluded from the slice, cited as full-cohort context). Scoped landed >=1892
(11 new since 2026-12-14T23:27:22Z, tier B). Question: which of these landings came back from a
FIX, what did any recovery cost leg by leg, and which single rule prices a wave's FIX load without
inventing a leg for a clean wave?

FILES: studies/git33-fix-landed-recovery-wave46b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): this file was absent; exact-slug search found
no `git33-fix-landed-recovery-wave46b` file. The pre-existing harness `opencode.json` modification
(present before this row's first edit, session configuration) is outside this brief, is left
untouched, and is never staged or committed by this row (same handling as the wave-46 siblings,
e.g. `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md`).

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file answering the fill9 cycle462 git33 allocation: FIX->LANDED recovery on
  the wave-46 second cohort. Done-when: question; method (row sets + time fields + bands);
  results table (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned
  scope; >=5 dated citations; full suite green; only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The marker criterion, tier discipline and ranked-recipe form
  are fixed by this seat's priors `studies/git33-fix-landed-recovery-wave33-1214.md` and
  `studies/git33-fix-landed-recovery-wave40-1214.md` (both 2026-12-14) and by the first-cohort
  sibling `studies/git32-fix-landed-recovery-wave46-1214.md` (2026-12-14). Gap owned here
  (wave46b, second cohort): that first-cohort freeze searched for commits only *inside* the hub
  window and could not see the land cluster; this later clone (HEAD `9f8ddf0`, 2026-12-15T00:29:08Z)
  carries the 11 land squashes 152-208 s *before* the hub window, so the actual landed diffs can
  be re-scanned line by line, the strict own-row marker test applied, and the commit->LANDED
  bracket priced per row. Cite the first cohort, do not duplicate its conclusion process.
- **DATA:** Measured 2026-12-15 in this worktree, stdlib only, no network. Tier M: `git log
  --first-parent HEAD` (contiguous chain), `git log --all`, `git merge-base --is-ancestor`,
  `git show` diff scans, `git fsck`. Tier B: hub window, seat list, probe state from this row's
  brief. Tier D: filed stamps decoded from subject row ids (chars 2-14, YYMMDDHHMMSS UTC).
  Tier NIC: per-row hub FIX/READY/LANDED seconds (`burst/supervisor.py:102-106` `notes_of`
  drops the event `at`).
- **PLAN:** (1) stand-down; (2) fix the land set by the contiguous first-parent cluster before
  the hub window and prove no commit sits inside the hub window; (3) decode filed stamps and
  compute filed->land per row; (4) scan every landed diff for strict own-row FIX markers and
  count naive `fix` hits separately; (5) bound rounds by naming-commit counts, `burst/<row>`
  refs and unreachable objects; (6) price the commit->LANDED brackets and state that no
  FIX->LANDED leg exists (0 evidenced origins); (7) ranked recipe; (8) checker sub-agent runs
  the brief CHECK, freshness and the full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers; limits/unscanned scope stated; freshness exit 0; only this file in the
  committed diff; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path
does not exist in this clone (measured 2026-12-15: `tools/` holds only
`study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief
CHECK and the freshness tool are the operative checks; no door pass is claimed.

## Question

For the wave-46b slice — the 9 zero-open seats (git5, git7, git17, git28, git31, git32, git33,
git34, git44) refilled by this cycle, whose predecessor rows landed in the 11-row hub pass at
2026-12-14T23:31:55-23:32:20Z (full cohort adds git1, git10, still covered) — which landings came
back from a FIX, what would the recovery path have cost (rounds evidenced, delivery form, the
FIX->LANDED leg), how much of that leg is measurable in-clone, and which single rule should a
lead apply at the next wave so a clean wave is priced as clean and a real recovery is priced by
its evidenced legs?

One-line answer: **0 of the 9 slice landings (0 of the 11 full-cohort landings) carry any strict
own-row FIX marker in their actual landed diffs — every landing is round-1 on the git gauge
(1 first-parent naming commit and 1 `--all` naming commit each, 0 `burst/<row>` refs, 0
unreachable objects) — so no FIX->LANDED leg exists for wave46b at this freeze; the only
computable land leg is commit->LANDED, bracketed [152,208] s for the full cohort (median of
per-row bracket midpoints 180.5 s, derived). DECIDED: classify recoveries only from strict
own-row markers read line by line plus naming-commit counts, search for the land cluster before
the hub window (never only inside it), and quote commit->LANDED as a bracket — never screen by
filed age or by counting the word "fix" (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run,
Mq = quoted inside a landed diff, B = brief/hub relayed, D = row-id decode, NIC = not in clone):

- **Set W46 — full wave-46 cohort (tier B+M, n=11 rows / 11 seats, 2026-12-14).** The 11 seats
  git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44 named in the brief,
  hub LANDED window 2026-12-14T23:31:55Z-23:32:20Z (25 s span, tier B; the window carries no
  per-row seconds, tier NIC). Their land squashes are the 11 contiguous first-parent commits
  23:28:52Z-23:29:23Z on HEAD (tier M, measured 2026-12-15): each commit's parent is the previous
  cluster commit (10/10 edges), subject names the seat and row id (11/11), author==committer
  in time and name (11/11), and every commit is an ancestor of HEAD (11/11).
- **Set W46b — this study's slice (tier B+M, n=9).** The zero-open seats git5, git7, git17,
  git28, git31, git32, git33, git34, git44 (brief). git1 and git10 landed in the same pass but
  are still covered (brief), so they are context in Set W46, excluded from slice rates.
- **Set F — evidenced FIX recoveries (tier Mq, n=0).** A landing counts only if its own landed
  diff carries a strict own-row marker: an added `## FIX answer` heading at line start, or
  `burst_lander round <digit>` naming its own round (house criterion, priors above). Back-ticked
  criterion discussion counts as prose, decided line by line, never by substring. Naive
  case-insensitive `fix` word hits are counted separately and never used as evidence.
- **Set N — round-1 clean landings (tier M, n=9 slice / n=11 full).** No strict own-row marker,
  exactly 1 `--all` naming commit and 1 first-parent naming commit per row id, 0 `burst/<row>`
  refs for the predecessor rows, 0 unreachable objects (`git fsck --unreachable --no-reflogs`).
- **Set C — context, never pooled (2026-12-14/15).** Wave-7 FIX recoveries filed->squash median
  10616.5 s (n=4, range 9518-12872 s); FIX->LANDED post-FIX passers median 1603 s (n=4);
  FIX->READY median 1274 s (n=13); wave-33 commit->LANDED bracket 126-142 s (n=4); wave-47
  two-cluster posting leg [143,167] s. All cited, none pooled into wave46b.

Bands, fixed before results: age bands <3000 s / 3000-9999 s / >=10000 s (the top band brackets
the wave-7 FIX-recovery range); delivery form (single studies `.md` / other); land-cluster gap
band <=120 s (house cluster rule); posting leg = [last land -> first verdict, first land -> last
verdict]. Every rate states its denominator; n=9 slice and n=11 full are points, never fleet rates.

## Results table (n + medians/rates)

### The 11 land squashes in land-clock order (tier M, measured 2026-12-15; hub window tier B)

| Pos | Seat · row id (subject) | Filed (D) | Land squash (M) | Filed->land | commit->LANDED bracket | Files | Own-row FIX (Mq) | fp / `--all` |
|---|---|---|---|---:|---|---|---|---|
| 1 | git10 · `t_261214225327635b39` | 22:53:27Z | `b193708` 23:28:52Z | 2125 s | [183,208] s | 2 docs | none | 1 / 1 |
| 2 | git17 · `t_26121419413127e7bd` | 19:41:31Z | `8d000a0` 23:28:55Z | 13644 s | [180,205] s | 1 study | none | 1 / 1 |
| 3 | git33 · `t_261214221152beeea4` | 22:11:52Z | `7185cc9` 23:28:59Z | 4627 s | [176,201] s | 1 study | none | 1 / 1 |
| 4 | git31 · `t_261214215145b33570` | 21:51:45Z | `e7692c2` 23:29:02Z | 5837 s | [173,198] s | 1 study | none | 1 / 1 |
| 5 | git1 · `t_2612142253208039d1` | 22:53:20Z | `a154a7b` 23:29:05Z | 2145 s | [170,195] s | 1 skill ref | none | 1 / 1 |
| 6 | git7 · `t_2612141933280fdadb` | 19:33:28Z | `be11f83` 23:29:07Z | 14139 s | [168,193] s | 1 study | none | 1 / 1 |
| 7 | git34 · `t_26121422214607d5c5` | 22:21:46Z | `a0053e5` 23:29:14Z | 4048 s | [161,186] s | 1 study | none | 1 / 1 |
| 8 | git32 · `t_261214222145b02f86` | 22:21:45Z | `3986081` 23:29:17Z | 4052 s | [158,183] s | 1 study | none (see below) | 1 / 1 |
| 9 | git28 · `t_261214193333708768` | 19:33:33Z | `41f0c52` 23:29:19Z | 14146 s | [156,181] s | 1 study | none | 1 / 1 |
| 10 | git44 · `t_2612141856366a4a90` | 18:56:36Z | `f996f5a` 23:29:21Z | 16365 s | [154,179] s | 1 study | none | 1 / 1 |
| 11 | git5 · `t_2612142023132b70b8` | 20:23:13Z | `2c155f2` 23:29:23Z | 11170 s | [152,177] s | 1 study | none | 1 / 1 |

All filed/land times 2026-12-14 UTC. Brackets are [hub window start - land, hub window end -
land]; per-row hub seconds are NIC, so no bracket is narrowed to a point.

### Marker scan detail (the false positives a substring scan would book)

Strict own-row markers (added `## FIX answer` heading, or `burst_lander round <digit>`):
**0/11 full, 0/9 slice.** The naive case-insensitive `fix` word appears on 182 diff lines across
the 11 `git show` outputs — git32 96, git33 65, git31 10, git17 7, git44 2, git34 1, git28 1,
git10/git1/git7/git5 0. Read line by line, every hit is the files' own subject matter (they are
FIX-recovery studies) or citations of other waves. The trap case is git32's predecessor diff:
it contains the substrings `[burst_lander round N]` and `## FIX answer` only inside back-ticked
criterion prose (and explicitly notes its two `burst_lander round` strings cite its wave-32
study, not its own row) — a substring scan would book 1/11 false FIX recoveries; the strict
test books 0/11.

### Summary bands (n + medians/rates; recomputed 2026-12-15 with stdlib datetime)

| Set / band | n | Filed->land median (range) | Own-row FIX | Land span / gaps | commit->LANDED |
|---|---|---|---|---|---|
| W46b slice (primary) | 9 | 11170 s (4048-16365 s) | **0/9 = 0% (lower bound)** | 28 s; gaps 4,3,5,7,3,2,2,2 median 3 s, max 7 s | bracket [152,205] s; median midpoint 173.5 s (derived) |
| W46 full cohort | 11 | 5837 s (2125-16365 s) | **0/11 = 0% (lower bound)** | 31 s; gaps 3,4,3,3,2,7,3,2,2,2 median 3 s, max 7 s | bracket [152,208] s; median midpoint 180.5 s (derived) |
| Age <3000 s (git10, git1) | 2 | 2135 s (2125-2145 s) | 0/2 | — | — |
| Age 3000-9999 s (git34, git32, git33, git31) | 4 | 4339.5 s (4048-5837 s) | 0/4 | — | — |
| Age >=10000 s (git5, git17, git7, git28, git44) | 5 | 14139 s (11170-16365 s) | 0/5 | — | — |
| Delivery: single studies `.md` | 9/9 slice; 9/11 full | — | 0/9 slice | single-file 10/11 full | — |

Deciding numbers:

- **0/9 slice (0/11 full) strict own-row FIX markers**, with 9/9 (11/11) at fp = 1 and
  `--all` = 1 naming commits, 0 `burst/<predecessor row>` refs, 0 unreachable objects. The
  wave46b recovery share is 0 as a lower bound; no round-2 naming commit exists in this clone.
- **The land cluster precedes the hub window; it is not inside it.** `git rev-list --all`
  over 23:31:55Z-23:32:20Z counts 0 commits, while the 11 contiguous land squashes run
  23:28:52Z-23:29:23Z. The posting leg is [152,208] s for any pairing (152 = last land ->
  hub start; 208 = first land -> hub end); its 56 s width is exactly land span 31 s + hub
  span 25 s. Searching only inside the hub window would (and in the first-cohort freeze did)
  read an empty window as a quiet git clock.
- **Filed age does not price recovery here.** All three age bands are 0-FIX. The slice median
  filed->land age, 11170 s, sits inside the wave-7 FIX-recovery band (9518-12872 s, median
  10616.5 s) yet carries no marker; the longest age (git44, 16365 s, 7.7x the shortest) is
  equally clean. Excluding the two youngest rows (git1, git10) to form the slice moves the
  median from 5837 s to 11170 s (1.91x) with no change in FIX evidence — age tracks queue
  dwell, not rounds.
- **No FIX->LANDED leg is computable.** With 0 evidenced FIX origins and per-row hub seconds
  NIC (`burst/supervisor.py:102-106`), FIX->re-READY, re-READY->LANDED and FIX->LANDED points
  are NIC for all 9 slice rows. The priced leg is commit->LANDED as a bracket (table above);
  its full-cohort extremes [152,208] s sit just above the wave-33 bracket [126,142] s and
  beside wave-47's [143,167] s — wider because n=11 spans 31 s of land clock.
- **Corrections to the first-cohort freeze (gap owned here).** At HEAD `9f8ddf0` in this clone:
  the hub span is 25 s (23:31:55-23:32:20Z), not 30 s; per-row hub seconds are NIC, never a
  sequential 1 s ladder; `--all` naming commits are 1 per row, not 2; predecessor rows were
  filed 18:56:36Z-22:53:27Z (subject row ids), not in a 23:27Z batch; and the next
  first-parent commit after the cluster is `383f28d` at 23:38:17Z. The first cohort's
  conclusion (0 FIX) survives the re-scan; its freeze-specific clock claims do not.

## Findings

F1. **Wave46b landed 9/9 slice rows (11/11 full) round-1 with zero evidenced FIX recoveries.**
Each predecessor row delivered in exactly one naming commit (fp = 1, `--all` = 1), 0 branch refs,
0 unreachable objects, 0 strict own-row markers. Recovery share 0/9 slice = 0% as a lower bound
(hub FIX seconds NIC), one clean wave on one day — a point, never a fleet FIX rate.

F2. **The word "fix" is the subject matter, not the evidence.** 182 naive `fix` lines are
concentrated in the two FIX-recovery studies themselves (git32 96, git33 65 = 88.5% of hits);
git32's diff even contains the marker substrings as back-ticked criterion prose about other
rows. Only a strict heading/round test read line by line separates evidence (0) from topic (182).

F3. **Two clocks, one posting leg.** Land squashes 23:28:52-23:29:23Z (n=11, 31 s, gaps median
3 s, max 7 s, one <=120 s cluster) precede hub verdicts 23:31:55-23:32:20Z (n=11, 25 s) by
[152,208] s. An empty hub window on the git clock is the posting leg, not absent landings —
the same two-stage structure replicated on wave-47 ([143,167] s, 2026-12-15).

F4. **Age is queue dwell, not recovery depth.** Filed->land spans 2125-16365 s (7.7x) across a
31 s land cluster, all bands 0-FIX; the slice median 11170 s falls inside wave-7's historical
FIX-recovery band. Any age-band screen books clean long-dwell rows as recoveries.

F5. **Delivery form is the zero-FIX shape.** Slice rows are 9/9 single allocated studies `.md`
files; full cohort 10/11 single-file (git10's pair of docs files is the exception, still
1 naming commit, 0 markers). Form never had to change because no round 2 exists.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **Classify a wave's recoveries from strict own-row markers (added `## FIX answer` heading or `burst_lander round <digit>` in the row's own diff, read line by line) plus `--all` and first-parent naming-commit counts — never from the word "fix", never from age.** Deciding numbers: slice strict 0/9 vs naive word hits 182 lines (git32 96 + git33 65 topic prose); git32's back-ticked substrings would false-book 1/11 on a substring scan; 9/9 slice at fp = 1 / `--all` = 1, 0 refs, 0 unreachable. Falsifier next wave: a strict own-row marker with fp = `--all` = 1, or fp > 1 with no marker, refutes the joint test. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Search for the land cluster at least 4 min before the hub window and read every wave as two stages (land squashes, then hub verdicts) with the posting-leg bracket between.** Deciding numbers: 0 commits inside the hub window vs 11 contiguous squashes 23:28:52-23:29:23Z, leg [152,208] s (2026-12-14 cohort, measured 2026-12-15); wave-47 replicate [143,167] s; wave-33/39 brackets [126,142] / [158,174] s. | 5 | 5 | 5 | 5 | 4 | 24 |
| 3 | **Quote commit->LANDED only as the bracket [hub start - land, hub end - land] per row (median of midpoints labelled derived); require `merge-base --is-ancestor` on HEAD before booking any point.** Deciding numbers: per-row brackets [152,177]-[183,208] s, full median midpoint 180.5 s, slice 173.5 s (derived); per-row hub seconds NIC because `notes_of` drops `at`, so any single paired point is unfalsifiable. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Price FIX->LANDED only from evidenced legs, cited per seat/cohort, never pooled into a clean wave.** Deciding numbers: wave46b has 0 evidenced origins, so no leg is quoted; dated scales stay in their cohorts — wave-7 filed->squash median 10616.5 s (n=4), FIX->LANDED 1603 s (n=4), FIX->READY 1274 s (n=13). Pooling them here would invent a recovery leg for 9 round-1 rows. | 4 | 5 | 5 | 4 | 4 | 22 |
| 5 (REJECTED) | **Screen recoveries by filed-age band or by counting `fix` occurrences.** Deciding numbers against: age bands 0/2, 0/4, 0/5 FIX regardless of age; slice median 11170 s sits inside wave-7's FIX band (9518-12872 s) with zero markers; `fix` word count 182 lines vs strict evidence 0, concentrated in the FIX-topic studies themselves (161/182 in git32+git33). | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 first — strict markers plus naming counts, read line by line.** Wave46b is
0/9 on that rule; rules 2-3 keep the two clocks and the bracket honest (an inside-window-only
search misreads the land cluster as absent); rule 4 keeps FIX legs in their own cohorts.
Rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Per-row hub FIX/READY/LANDED seconds are NIC.** No board export in this clone; `notes_of`
  returns only `{by, note}` and drops the event `at` (`burst/supervisor.py:102-106`, re-read
  2026-12-15). FIX-origin legs are NIC for all 9 slice rows; nothing is interpolated.
- **0 evidenced is not 0 occurred.** A hub FIX note that changed no landed form and left no
  second naming commit is invisible in-clone. Set N is "no FIX evidenced"; 0/9 bounds FIX
  exposure from below, conditional on the measured rows.
- **Land-set pairing is labelled inference.** "The 11 contiguous first-parent squashes before
  the hub window, one per brief-named seat" is not named row-by-row in the brief. It is
  preferred because the chain is parent-contiguous (10/10), subject-matched (11/11),
  author==committer (11/11) and sits [152,208] s before the window; an earlier squash per seat
  carrying a verdict is not fully excluded and is unscanned here beyond contiguity.
- **Naming counts are in-clone only.** Deleted/never-fetched carrier branches could hide a
  round-2 commit; in this clone there are 0 `burst/<predecessor row>` refs and 0 unreachable
  objects (`git fsck`, measured 2026-12-15). A fetched carrier would reopen rule 1's count.
- **One wave, one day, n=9 slice / n=11 full.** No rate here is fleet prevalence; git1/git10
  are covered elsewhere (brief) and enter only the full-cohort context rows. The probe state
  (claimed23/todo21/blocked15, scoped >=1892) is tier B from the brief, never recomputed from
  a board export; the blocked-15 rows are cited, never edited.
- **Freeze differences are stated, not smoothed.** First-cohort clock claims
  (`studies/git32-fix-landed-recovery-wave46-1214.md`, 2026-12-14) were measured in an earlier
  freeze; this file's numbers are at HEAD `9f8ddf0` on 2026-12-15 in this worktree.
- **External lander unscanned.** The burst lander implementation is not in this repo; the
  [152,208] s leg is measured, its mechanism is not claimed.
- **Fleet repo only; this round one study file, no engine/bot code, keys or account ids.**

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief `t_261214233702a798a0` (fill9 cycle462, allocation git33 fix-landed-recovery-wave46b): 11 rows landed git at hub 2026-12-14T23:31:55-23:32:20Z, seats git1,5,7,10,17,28,31,32,33,34,44, proofs PASS, git1/git10 still covered, zero-open git5,7,17,28,31,32,33,34,44, scoped landed >=1892 (11 new since 23:27:22Z), probe claimed23/todo21/blocked15 | 2026-12-14 | data (1d) | Cohort + slice definitions, hub window (tier B) |
| S2 | `git log --first-parent HEAD` + `git merge-base --is-ancestor` at HEAD `9f8ddf0`, measured 2026-12-15: 11 contiguous squashes 23:28:52-23:29:23Z, parents chained 10/10, author==committer 11/11, ancestors of HEAD 11/11; `git rev-list --all` over the hub window = 0 commits | 2026-12-15 | tool (git measurement) | Land cluster, gaps, brackets, two-stage read |
| S3 | Row-id decode (stdlib `datetime`, chars 2-14 YYMMDDHHMMSS UTC) on the 11 subject row ids, measured 2026-12-15 | 2026-12-15 | tool (tier D) | Filed stamps, filed->land ages |
| S4 | Verbatim diff scan of the 11 landed commits (`git show`), measured 2026-12-15: strict own-row markers 0/11; naive `fix` word 182 lines (git32 96, git33 65, git31 10, git17 7, git44 2, git34 1, git28 1, others 0), every hit read line by line | 2026-12-15 | tool (tier Mq) | FIX evidence set F = empty; false-positive trap |
| S5 | Naming bounds measured 2026-12-15: `git log --all --grep=<row>` = 1 and first-parent HEAD = 1 per row (11/11); 0 `burst/<predecessor row>` refs; `git fsck --unreachable --no-reflogs` = 0 objects | 2026-12-15 | tool (git measurement) | Round-1 gauge, set N |
| S6 | `studies/git32-fix-landed-recovery-wave46-1214.md` (first cohort, 0/9 conclusion; freeze-specific clock claims at its lines 36, 122-133, 163-167, 257-267 corrected here) | 2026-12-14 | method (1d) | Sibling cited, gap owned here |
| S7 | `studies/git31-verdict-cluster-timing-wave47-1214.md` (two-cluster structure; wave-46 replicate leg [152,208] s at its lines 71, 111-113) | 2026-12-15 | method (0d) | Posting-leg replicate |
| S8 | `studies/git33-fix-landed-recovery-wave40-1214.md` — predecessor row of this seat's own land squash `7185cc9` | 2026-12-14 | method (1d) | Seat lineage, delivery form |
| S9 | `studies/git33-fix-landed-recovery-wave33-1214.md` (0/4 FIX, commit->LANDED [126,142] s; wave-7/FIX-leg scales at its lines 110-112, 148-154) | 2026-12-14 | method (1d) | Context scales, never pooled |
| S10 | `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md` (seat-context commit table at its lines 107-119, cross-checked against S2) | 2026-12-14 | method (1d) | Hash/time cross-check |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) and `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds), re-read 2026-12-15 | 2026-12-15 | tool (code) | NIC boundary for hub seconds |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; `tools/test_study_door.py` absent, `ls tools/` not needed — only this file present), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline |

Dated tally: S1-S12 = 12 dated sources, 2026-12-14 to 2026-12-15, all inside the 60-day tool
class and 2-year method class at reference date 2026-12-15. Proven math (flagged, not counted):
ordinary medians/means of stated lists, bracket subtraction, the 56 s width identity
(31 s land span + 25 s hub span), the 7.7x and 1.91x age ratios, and percentage conversions.

## CHECK

Brief CHECK: `test -f studies/git33-fix-landed-recovery-wave46b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-fix-landed-recovery-wave46b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git33-fix-landed-recovery-wave46b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows this one new study file plus the pre-existing harness
`opencode.json` modification (present before this row, left untouched, never staged); the
committed diff contains only `studies/git33-fix-landed-recovery-wave46b-1214.md`, added by
explicit path.

## FILES

studies/git33-fix-landed-recovery-wave46b-1214.md (new, this file only)
