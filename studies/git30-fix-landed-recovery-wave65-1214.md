# git30 fix-landed-recovery-wave65 1214: FIX->LANDED recovery on wave-65 — 24/24 rows priced at the squash layer from the 04:43:58-04:44:57Z train, 0/24 own-row FIX markers there and 0/24 on an orig layer (no orig ref survives for any row, 0/24 by both namespaces), ceiling median 4581 s across six filing-cycle batches (range 2789-6999 s), naive bracket prose in 3/24 files (8 lines, all scoped out), `--all` and first-parent naming both 1/row on 24/24 — the verdict is invariant under the slug-name alternative labelling (0/24 on the same commits), so the falsifier stays first-parent `origin/main` with per-row ref presence and priced layer stated, and the wave label is DECIDED by exact seat-set match, never assumed; the brief's "8 git landings" count against a 24-row train is quoted verbatim and left unscanned, not reconciled

Study date: 2026-12-15

Slug: `git30-fix-landed-recovery-wave65-1214` · Seat: git30 · This row: `t_261215045847d52504`
(SL-GOAL fill24 cycle492; row-id decode filed 2026-12-15T04:58:47Z, tier D) · Scope: of the
24 seats git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50 emptied at the
cycle492 probe (tier B brief, 2026-12-15: "8 git landings at 04:47:57-48:14Z, rest
routing-out/lease-expiry; proofs PASS"; probe claimed32/todo0/blocked15; doubles
git1,4,7,8,9,10,19,21,27,34,40,42; zero-open exactly the 24 seats above; blocked15 rows /
14 seats HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42 cited, not edited; scoped
landed >=2100, 8 new since 2026-12-15T04:47:54Z), which landings came back from a FIX, what
the recovery path cost, how much of the FIX->LANDED leg is measurable in-clone while per-row
hub seconds are not, and which single rule a lead should apply at the next wave so a wave
whose brief count and git train count disagree in-clone is not misread either way.

**Wave numbering, DECIDED:** the cycle492 brief names no hub window start-end pair and no
landed row-id list for wave-65 (tier B gives the probe counts, the blocked/doubles lists,
the 24 zero-open seats, the "8 git landings at 04:47:57-48:14Z" clause and scoped landed
>=2100 only), so "wave-65" is matched in-clone by seat set + pass position, stated as a
decision with a falsifier. After the wave-64 train (ends `49630dc`, 2026-12-15T04:30:56Z,
priced in the in-flight predecessor below) and the Feed commit `e4d1030` (04:38:49Z,
309 s before the train start), first-parent ancestry carries one contiguous 24-commit
landing segment 04:43:58-04:44:57Z (59 s span), followed 838 s later by `c30206e`
(SL-PLAN round56, 04:58:55Z, whose seats git1,4,7,8,9,10 are doubles, not zero-open, at
this probe — position only here). The segment's distinct seat set is exactly the brief's
24 zero-open seats, each once (24/24, tier M+B), and this row's filing (04:58:47Z, tier D)
sits 830 s after the segment ends, at the probe that allocated the refill studies to
exactly those seats. Falsifier: per-row hub LANDED notes (NIC in-clone, below) pairing a
different seat set or pass to "wave-65" would break the mapping. Sensitivity is priced,
not waved away: under the slug-name labelling (the same 24 commits under their mixed
filing-cycle subjects 479/480/481/483/484/486) the own-row FIX verdict is unchanged (0/24,
same ceilings), because every marker, naming and ref number below is a measurement of the
commits, not of the label. What the mapping carries that the slug pricing does not is only
the zero-open interpretation and the conditional hub bracket (Method) — and the brief's
"8 git landings" count for the 04:47:57-48:14Z instants does not match this train's 24
rows, a mismatch quoted verbatim in Limits and never reconciled inventively here.

Unlike wave-64 (in-flight predecessor `2c46533`, 2026-12-15: orig refs present 6/25), wave-65
is priced on the squash layer 24/24 with the orig layer priced 0/24: `refs/remotes/origin/burst/<row>`
and `refs/heads/burst/<row>` exist for 0/24 rows by both namespaces (188 `origin/burst/*`
refs exist in this clone for other rows, so the namespaces are live), so filed->orig,
orig->squash and the orig-vs-squash diff are NIC/unscanned for 24/24 rows, stated per row,
never as a wave-wide zero. The middle legs READY-r1 -> FIX -> re-READY-r2 remain NIC 24/24
(`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15).

Sibling overlap, cited not duplicated: git46 `fix-to-landed-wave65`, git50
`fix-to-landed-wave65b` (second cohort) and the other cycle492 allocations (git2 refill
claim latency, git3/git41/git44/git45 seat pace, git5/git6/git11/git12 claimed-to-land,
git13/git16 blocked-seat recovery, git14 help-escape, git15/git18 claim age, git17/git47/
git49 verdict cluster, git20 pulse release, git23 verdict ordering, git24 ready-to-land,
git26 squash share) own their facets on this cohort (all fill24 cycle492, in flight at
filing, none pooled here). The wave-64 predecessor studies (git32/git33 fix-landed-recovery
wave64/64b, git4/git29/git36/git48 fix-to-landed wave64 cohorts, all 2026-12-15) own the
preceding pass. Gap only this file fills: the first FIX-recovery pricing of the
04:43:58-04:44:57Z train under its DECIDED wave-65 label, including the exact 24/24
seat-set match, the ref-absent clone state (0/24) returning after wave-64's partial
presence (6/25), this seat's own wave-58 study landing inside the cohort as a naive-scan
trap, and the brief-count (8) vs train-count (24) mismatch stated beside every hub bracket.

FILES: studies/git30-fix-landed-recovery-wave65-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first action, measured 2026-12-15); it is left untouched by the
analysis and restored before commit, never staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave65-1214.md` answering the
  fill24 cycle492 git30 allocation: FIX->LANDED recovery wave-65. Done-when: question;
  method (row sets + time fields + bands); results table (n + medians/rates); ranked recipe
  with deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green;
  only this file in git status.
- **BEST:** Extend, do not rebuild. The leg model (READY-r1 -> FIX -> re-READY-r2 -> LANDED
  with `filed->LANDED` as the measurable ceiling), tier discipline (M/D/B/Mq/NIC), the
  location-scoped own-row marker scan, the prose-hit exclusion and the first-parent
  falsifier come from this seat's censored predecessor
  (`studies/git30-fix-landed-recovery-wave58-1214.md`, 2026-12-15) and the priced
  predecessors wave-63 (`studies/git36-fix-to-landed-wave63-1214.md`, 2026-12-15) and the
  in-flight wave-64 train (`2c46533` git4 study, 2026-12-15, `--all` orig branch at this
  freeze); the dated leg scales come from `tests/test_git39_fix_to_ready_cycle_time_1214.py`
  and `tests/test_git47_post_fix_ready_quality_1214.py` (both 2026-12-14). Gap this file
  fills: no file had priced the 04:43:58-04:44:57Z train as a recovery cohort, named the
  exact 24/24 seat match to the cycle492 zero-open list, or faced a brief whose stated
  landing count (8) disagrees with its train count (24) — so the mapping, the conditional
  bracket and the mismatch all have to be stated or the wave is either inflated or
  misread as censored.
- **DATA:** Measured 2026-12-15 in this worktree at freeze HEAD `f513fbc` (tier M committer
  2026-12-14T23:08:57-05:00 = 2026-12-15T05:08:57Z = `origin/main`; local `main` stale at
  `ba43b44`, the wave-65 train end itself) with stdlib `datetime`/`statistics` and git
  reads (`%cI` normalised to UTC; HEAD ancestry 2,781 subjects, `--all` 3,357 commits at
  measurement): 0 subjects matching `wave65`/`cycle492` in HEAD ancestry and 0
  `studies/*wave65*` files in the HEAD tree (re-verified 2026-12-15) — wave-65 is the hub
  pass label (tier B). Train `68f3e75..ba43b44` count 24 (git3 `68f3e75`, git6 `29031a0`,
  git23 `333dbb6`, git16 `8614985`, git47 `0305890`, git44 `9514807`, git46 `d28875a`,
  git14 `3a1f630`, git5 `824b8dd`, git2 `7e6a2b5`, git18 `4d25a69`, git26 `c414a2f`,
  git45 `4603e5c`, git50 `238da3b`, git30 `0ce167a`, git20 `2610a9e`, git13 `806bdc7`,
  git49 `9bc9d2f`, git24 `7cf8044`, git11 `d67c860`, git41 `6c8924f`, git17 `aab4168`,
  git12 `e3ac96b`, git15 `ba43b44`), author==committer 24/24, one `studies/*.md` file
  each 24/24; orig refs present 0/24 by both namespaces (188 `origin/burst/*` refs exist
  for other rows); own-row FIX scan (squash message + landed file, location-scoped) 0/24
  (8 bracket lines in 3/24 files, all prose: git46 3, git50 2, git30 3); naming counts
  first-parent `origin/main` = HEAD = `--all` = 1/row 24/24; filings decoded from row-id
  first-12-digits (tier D), ceilings filed->squash recomputed median 4581 s (n=24, range
  2789-6999 s), filing-cycle medians 6998 s (n=3, cycle479), 6418 s (n=1, cycle480),
  5743 s (n=7, cycle481), 4581 s (n=2, cycle483), 3940.5 s (n=8, cycle484), 2797 s (n=3,
  cycle486). Brief facts (tier B): probe claimed32/todo0/blocked15, doubles
  git1,4,7,8,9,10,19,21,27,34,40,42, blocked HELP originals, zero-open 24 seats above,
  "8 git landings at 04:47:57-48:14Z, rest routing-out/lease-expiry; proofs PASS", scoped
  landed >=2100 (8 new since 2026-12-15T04:47:54Z). Per-row hub READY/FIX/LANDED seconds
  NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15).
- **PLAN:** (1) identify the wave-65 train in HEAD ancestry by exact seat match + position
  (previous commit `e4d1030` Feed 2026-12-15T04:38:49Z, 309 s before; following commit
  `c30206e` 04:58:55Z, 838 s after; wave-64 train end `49630dc` 04:30:56Z before that);
  (2) fix the wave numbering DECIDED above, stating the slug-name sensitivity and the
  brief-count mismatch instead of reconciling either inventively; (3) decode filings,
  price filed->squash ceilings whole and by filing cycle, quote hub brackets only as
  conditional any-pairing off the brief's 04:47:57-48:14Z instants and probe brackets off
  this row's filing instant, no orig leg priced (refs 0/24); (4) own-row FIX-marker scan
  (three definitions + location scope + message) on all 24 squash layers, naming counts
  by scope plus orig-ref presence per row; (5) band by filing cycle, delivery form, scan
  definition, naming scope and priced layer; (6) score the ranked recipe with deciding
  numbers against the dated series (wave-55 through wave-64); (7) state limits/unscanned
  scope; (8) checker sub-agent runs the brief CHECK, the freshness tool and the full
  suite; (9) restore the pre-existing harness `opencode.json` edit, commit only this file
  by explicit path.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results table with n + medians/rates; ranked recipe
  with deciding numbers and a named winner; limits/unscanned scope stated (middle legs
  NIC, orig layer priced 0/24, hub bracket conditional, 8-vs-24 count mismatch unscanned,
  no invented leg); freshness exit 0 at reference 2026-12-15; only this file in git
  status; full suite green with its pass count pasted.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that
path does not exist in this clone (`tools/` holds `study_freshness_check.py` only,
re-verified 2026-12-15). The house substitute used here and by the sibling 1214 studies is
this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is
claimed. No production code is added by this row (one study file), so there is no new
function to test-first; the brief CHECK + freshness tool + full suite are the tests.

## Question

For wave-65 at the cycle492 probe on 2026-12-15 (tier B: 24 seats git2,3,5,6,11,12,13,14,
15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50 zero-open; "8 git landings at
04:47:57-48:14Z, rest routing-out/lease-expiry; proofs PASS"; probe claimed32/todo0/blocked15;
scoped landed >=2100 with 8 new since 2026-12-15T04:47:54Z), matched in-clone to the
24-commit squash train 2026-12-15T04:43:58-04:44:57Z (tier M) whose seat set matches the
zero-open list 24/24 — which landings came back from a FIX, what did the recovery path
cost, how much of the FIX->LANDED leg is measurable in-clone while per-row hub seconds are
not and no orig-branch ref survives for any row, and which single rule should a lead apply
at the next wave so a brief whose stated landing count disagrees with its train is priced
neither as censored nor as clean on the brief's count alone?

One-line answer: **wave-65 priced in-clone on the squash layer 24/24 with the orig layer
0/24 (refs absent 0/24 by both namespaces): 0/24 rows carry an own-row FIX marker at the
squash layer (message or location-scoped landed-file scan), 0/24 messages carry the bracket
marker, 0/24 `## FIX answer` headings at line start. The computable path per row is filed
(D) -> squash (M) with ceilings 2789-6999 s by filing cycle (median 4581 s at n=24, the
cycle483 pair's mean — a batch artefact, stated); hub-side instants in hand are the brief's
04:47:57-48:14Z clause, bracketing squash->hub at [180,256] s any-pairing only under the
DECIDED pairing of that clause to this train, and this row's probe filing bracketing
squash->probe at [830,889] s any-pairing. The naive scans mislead in the usual
self-referential way: the cohort's only bracket-pattern lines (8) sit in three FIX-topic
files quoting the scan (git46, git50, and this seat's own wave-58 study `0ce167a` landing
inside the cohort) — counting rows blindly by raw pattern books a false 3/24 (12.5%) FIX
rate; `--all` naming reads a clean 1/row on 24/24 here only because no orig refs were
fetched (0/24). DECIDED: price a wave's FIX path only from location-scoped own-row markers
+ first-parent `origin/main` naming counts, with ref presence, priced layer, the wave-label
mapping and any brief-vs-train count mismatch stated beside every count; quote the ceiling
as queue age by filing cycle and hub legs as conditional brackets, orig + middle legs NIC
where no orig ref survives (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, D =
row-id decode, B = brief/hub relayed, Mq = quoted inside landed content, NIC = not in clone):

- **Freeze (tier M):** HEAD `f513fbc` (committer 2026-12-14T23:08:57-05:00 =
  2026-12-15T05:08:57Z, a Feed commit above the wave-65 train) = `origin/main`; local
  `main` is stale at `ba43b44` (the wave-65 train end itself), so the first-parent
  falsifier scope is named `origin/main` (= HEAD here; the local-`main` coincidence of
  the wave-63 freeze does not hold and is not assumed). Committer offsets here are -05:00;
  all git times below are converted to UTC. Commit times are never relabelled as hub times.
- **Set W65 — the wave-65 landed cohort (tier M train + tier B seat corroboration +
  DECIDED pass mapping, n=24 rows, 24 distinct seats, 2026-12-15):** the 24-commit train
  04:43:58-04:44:57Z (59 s span), each landing enumerated in Table 1, all 24 ancestors of
  HEAD on first-parent `origin/main`, author==committer 24/24, each exactly one
  `studies/*.md` file (form: study 24/24). Seat identification: distinct seats =
  {git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50} = brief
  zero-open set 24/24, each seat once, so row and seat denominators coincide (stated, not
  assumed). Pass position: the segment follows the wave-64 train end `49630dc`
  (2026-12-15T04:30:56Z) and Feed `e4d1030` (04:38:49Z, 309 s before the first squash);
  the next commit `c30206e` (04:58:55Z) sits 838 s after the train ends on seats that are
  doubles at this probe, not zero-open — position only, never priced here. Context from
  the same probe (tier B): claimed32/todo0/blocked15 = 47 open rows by sum; doubles
  git1,4,7,8,9,10,19,21,27,34,40,42 (12 seats); blocked15 rows / 14 seats HELP originals
  git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (cited, never edited, never counted as wave-65
  landings — several blocked-list seats also land distinct W65 rows; row identity, not
  seat, decides membership); scoped landed >=2100, 8 new since 2026-12-15T04:47:54Z, and
  the clause "8 git landings at 04:47:57-48:14Z, rest routing-out/lease-expiry; proofs
  PASS" (tier B, quoted verbatim; its count 8 against this train's 24 is unscanned —
  Limits). Time fields — `t(filed)` row-id decode (D), `t(squash)` committer clock (M),
  `t(orig)` unavailable (no ref, 0/24), `t(hub LANDED)` available only as the brief's
  04:47:57-48:14Z clause (B, conditional any-pairing brackets; no per-row pairing),
  `t(probe)` = this row's filing decode 04:58:47Z (D, taken as the probe instant the
  brief reports "at probe" — assumption stated, falsifier in Limits), `t(FIX)`,
  `t(re-READY)` unavailable per row (NIC). This row itself, `t_261215045847d52504` filed
  2026-12-15T04:58:47Z (D), is a post-train refill study and is not part of W65.
- **Orig-branch leg (tier M, absent this wave):** for each of the 24 rows, both
  `refs/remotes/origin/burst/<row>` and `refs/heads/burst/<row>` were checked this run —
  present for 0/24 rows by both namespaces (188 `origin/burst/*` refs exist in this clone
  for other rows, so the namespaces are live). Filed->orig, orig->squash, orig subjects
  and orig-vs-squash diffs are therefore priced for 0/24 rows and NIC/unscanned wave-wide,
  never zero. Contrast wave-64 (refs 6/25, blobs equal 6/6), wave-60 (2/25), wave-57
  (0/25), wave-63 (0/7).
- **Own-row FIX scan (tier M, three definitions + location scope, squash layer 24/24):**
  for each row at its squash commit, count in the landed file (a) lines containing
  `[burst_lander round`, (b) lines containing the loose substring `burst_lander round`,
  (c) lines containing `## FIX answer`, (d) lines starting with the heading
  `## FIX answer`, and (e) lines carrying the row's own id together with a marker ((a) or
  (c)); plus a scan of each commit message for the bracket marker. A row counts as
  FIX-evidenced only if its own commit message quotes `[burst_lander round N]`, or its
  landed file carries its own round marker / FIX-answer heading for its own row — prose
  citations of another row's marker and generic method quotes do not count (the wave-39
  lesson, `studies/git36-fix-to-landed-wave39-1214.md`, 2026-12-14; K05 form: a FIX note
  after READY is not landable until a new READY answers it, so an evidenced FIX leg must
  show both the marker and a form/message change answering it). Falsifier by scope: a
  second naming commit on first-parent `origin/main` (= HEAD here). `--all` naming counts
  are reported only with the per-row orig-ref presence beside them, never as a standalone
  falsifier in either direction.
- **Set P — dated predecessor cohorts (cited, tier M/Mq, never pooled with W65):**
  wave-64 train (25 rows, squash train 2026-12-15T04:29:44-04:30:56Z; 0/25 squash-layer,
  0/6 orig priced with blobs equal 6/6, ceiling median 3741 s range 1933-6605 s, orig refs
  6/25, hub window 2026-12-15T04:32:45-04:33:46Z tier B and squash->hub bracket [109,242] s;
  in-flight at this freeze as orig-branch commit `2c46533` git4 study, 2026-12-15, not yet
  in the HEAD tree); wave-63 train G3 (7 rows, train 2026-12-15T03:43:52-03:44:05Z; 0/7,
  orig refs 0/7, ceiling median 2127 s range 2116-2134 s, no hub window relayed,
  `studies/git36-fix-to-landed-wave63-1214.md`); wave-61 train (15 rows; 0/15, median
  2768 s, refs 0/15); wave-60 train (25 rows; 0/25 squash, 0/2 orig, median 1854 s, refs
  2/25, bracket [147,204] s); wave-58 censored primary (`studies/git30-fix-landed-recovery-wave58-1214.md`,
  2026-12-15: 0 rows priced on the 7 refill seats, git24 sensitivity 0/1, ceiling 2188 s
  point, lag 124 s point — the direct posture precedent this wave does not repeat, because
  this brief's seats do match a full in-clone train); wave-57 train (25 rows; 0/25, median
  4656 s, refs 0/25); wave-55 train (8 rows; 0/8 two layers, median 1283 s, refs 8/8);
  wave-38 (5 rows; 1/5 evidenced — the most recent priced non-zero wave in this series).
- **Set C — dated leg scales (method, cited, never interpolated onto W65):** FIX->READY
  outside-FILES band 548 s (n=6), P13 median 1274 s (n=13, 308-10262 s)
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14); FIX->re-READY 911 s,
  re-READY->LANDED 732 s, FIX->LANDED 1603 s (n=4 each); identical-form repeats 0/8 PASS
  vs form changes 7/7 PASS (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14).
- **Bands:** filing cycle (cycle479 filed 02:47:49-02:47:57Z n=3; cycle480 filed
  02:57:46Z n=1; cycle481 filed 03:08:38-03:08:51Z n=7; cycle483 filed 03:27:49-03:27:51Z
  n=2; cycle484 filed 03:38:47-03:39:01Z n=8; cycle486 filed 03:57:56-03:58:01Z n=3);
  delivery form (study `.md` n=24, no other form); scan definition (bracket vs loose vs
  substring vs location-scoped); naming scope (`--all` vs first-parent `origin/main` vs
  HEAD) with orig-ref presence per row (0/24 here vs 6/25 wave-64 vs 0/7 wave-63 vs 8/8
  wave-55); priced layer (squash 24/24, orig 0/24); wave label (W65 DECIDED train vs
  slug-name pricing of the identical commits). Every rate states its denominator; a band
  with n < 5 is a count or a point, never a headline median.

## Results table (n + medians/rates)

### Table 1 — Wave-65 rows in train order (this file, tier M/D; seat list tier B)

| Seat · row id | Filed (D) | Squash (M) | Ceiling filed->squash | Form | Own-row FIX (squash layer) | Naming fp/HEAD/`--all` |
|---|---|---|---:|---|---|---:|
| git3 · `t_2612150338485e8d3f` | 2026-12-15 03:38:48Z | `68f3e75` 04:43:58Z | 3910 s | study | none | 1 · 1 · 1 |
| git6 · `t_2612150327518a50ba` | 03:27:51Z | `29031a0` 04:44:01Z | 4570 s | study | none | 1 · 1 · 1 |
| git23 · `t_261215024749956edf` | 02:47:49Z | `333dbb6` 04:44:03Z | 6974 s | study | none | 1 · 1 · 1 |
| git16 · `t_26121503390149ad52` | 03:39:01Z | `8614985` 04:44:05Z | 3904 s | study | none | 1 · 1 · 1 |
| git47 · `t_261215030847b31b41` | 03:08:47Z | `0305890` 04:44:07Z | 5720 s | study | none | 1 · 1 · 1 |
| git44 · `t_261215030842ab1e08` | 03:08:42Z | `9514807` 04:44:10Z | 5728 s | study | none | 1 · 1 · 1 |
| git46 · `t_2612150308463c6a32` | 03:08:46Z | `d28875a` 04:44:13Z | 5727 s | study | none (3 bracket lines, scoped out) | 1 · 1 · 1 |
| git14 · `t_261215033858dfba68` | 03:38:58Z | `3a1f630` 04:44:16Z | 3918 s | study | none | 1 · 1 · 1 |
| git5 · `t_2612150327498fbf0d` | 03:27:49Z | `824b8dd` 04:44:21Z | 4592 s | study | none | 1 · 1 · 1 |
| git2 · `t_26121503384747d3c4` | 03:38:47Z | `7e6a2b5` 04:44:24Z | 3937 s | study | none | 1 · 1 · 1 |
| git18 · `t_261215035758d3373c` | 03:57:58Z | `4d25a69` 04:44:27Z | 2789 s | study | none | 1 · 1 · 1 |
| git26 · `t_26121502475283a997` | 02:47:52Z | `c414a2f` 04:44:30Z | 6998 s | study | none | 1 · 1 · 1 |
| git45 · `t_261215030844124889` | 03:08:44Z | `4603e5c` 04:44:32Z | 5748 s | study | none | 1 · 1 · 1 |
| git50 · `t_2612150308515f91fc` | 03:08:51Z | `238da3b` 04:44:34Z | 5743 s | study | none (2 bracket lines, scoped out) | 1 · 1 · 1 |
| git30 · `t_261215024757fa3e2b` | 02:47:57Z | `0ce167a` 04:44:36Z | 6999 s | study | none (3 bracket lines, scoped out — this seat's wave-58 study in cohort) | 1 · 1 · 1 |
| git20 · `t_2612150358011d3f5c` | 03:58:01Z | `2610a9e` 04:44:38Z | 2797 s | study | none | 1 · 1 · 1 |
| git13 · `t_26121503385665da88` | 03:38:56Z | `806bdc7` 04:44:40Z | 3944 s | study | none | 1 · 1 · 1 |
| git49 · `t_26121503084989e397` | 03:08:49Z | `9bc9d2f` 04:44:42Z | 5753 s | study | none | 1 · 1 · 1 |
| git24 · `t_261215025746462ff2` | 02:57:46Z | `7cf8044` 04:44:44Z | 6418 s | study | none | 1 · 1 · 1 |
| git11 · `t_26121503385379d4ae` | 03:38:53Z | `d67c860` 04:44:46Z | 3953 s | study | none | 1 · 1 · 1 |
| git41 · `t_2612150308386c9d3d` | 03:08:38Z | `6c8924f` 04:44:48Z | 5770 s | study | none | 1 · 1 · 1 |
| git17 · `t_261215035756b4514a` | 03:57:56Z | `aab4168` 04:44:51Z | 2815 s | study | none | 1 · 1 · 1 |
| git12 · `t_261215033855bd7c6c` | 03:38:55Z | `e3ac96b` 04:44:53Z | 3958 s | study | none | 1 · 1 · 1 |
| git15 · `t_2612150339003d1a63` | 03:39:00Z | `ba43b44` 04:44:57Z | 3957 s | study | none | 1 · 1 · 1 |

All filings 2026-12-15; train span 59 s (04:43:58-04:44:57Z, 24 commits at ~2-3 s spacing);
orig refs present 0/24 by both namespaces, absent 24/24; orig layer priced 0/24, unscanned
24/24 (no orig commit in clone for any row). Every seat lands exactly once, so n=24 rows =
24 distinct seats.

### Table 2 — Summary bands (n + medians/rates; recomputed 2026-12-15)

| Band | n | Median ceiling filed->squash | Range | Own-row FIX evidenced (squash layer) | Naming (fp origin/main / HEAD / `--all`) |
|---|---:|---:|---|---:|---:|
| Wave-65 cohort (this file, DECIDED label) | 24 rows / 24 seats | **4581 s (76.4 min)** | 2789-6999 s | **0/24 = 0%** (orig layer 0/24 priced) | 1 / 1 / 1 on 24/24 (refs 0/24) |
| Filing cycle479 (02:47:49-02:47:57Z) | 3 | 6998 s (point band, n<5) | 6974-6999 s | 0/3 | 1/1/1, 3/3 |
| Filing cycle480 (02:57:46Z, git24) | 1 | 6418 s (point, never a median) | — | 0/1 | 1/1/1 |
| Filing cycle481 (03:08:38-03:08:51Z) | 7 | 5743 s | 5720-5770 s | 0/7 (naive bracket in 2/7: git46, git50) | 1/1/1, 7/7 |
| Filing cycle483 (03:27:49-03:27:51Z) | 2 | 4581 s (mean of the pair, point band) | 4570-4592 s | 0/2 | 1/1/1, 2/2 |
| Filing cycle484 (03:38:47-03:39:01Z) | 8 | 3940.5 s | 3904-3958 s | 0/8 | 1/1/1, 8/8 |
| Filing cycle486 (03:57:56-03:58:01Z) | 3 | 2797 s (point band, n<5) | 2789-2815 s | 0/3 | 1/1/1, 3/3 |
| Conditional hub bracket (brief 04:47:57-48:14Z clause, any-pairing, DECIDED pairing) | 24 | bracket only | squash->hub [180,256] s; filed->hub [2996,7225] s | — | count mismatch 8 vs 24 unscanned (Limits) |
| Probe bracket (probe = this row's filing 04:58:47Z, any-pairing) | 24 | bracket only | squash->probe [830,889] s; filed->probe [3646,7858] s | — | — |
| Slug-name pricing of the identical 24 commits (sensitivity) | 24 | 4581 s (same ceilings) | 2789-6999 s | 0/24 (same scan) | 1/1/1, 24/24 |
| Probe bands at filing (tier B, no ceiling) | 47 open by sum | — | — | — | claimed 32 (68.1%), todo 0 (0%), blocked 15 (31.9%) |
| Wave-64 train (predecessor, cited in-flight `2c46533`) | 25 | 3741 s filed->squash | 1933-6605 s | 0/25 squash, 0/6 orig | 1/1/1 on 20/25, 1/1/2 on 5/25 (refs 6/25) |
| Wave-63 train (predecessor, cited) | 7 | 2127 s filed->squash | 2116-2134 s | 0/7 squash, orig 0/7 refs | 1 / 1 / 1, 7/7 |
| Wave-61 train (predecessor, cited) | 15 | 2768 s filed->squash | 2172-2783 s | 0/15 squash, orig 0/15 refs | 1 / 1 / 1, 15/15 |
| Wave-60 train (predecessor, cited) | 25 | 1854 s filed->squash | 1157-1921 s | 0/25 squash, 0/2 orig | 1/1/1 on 23/25, 1/1/2 on 2/25 |
| Wave-57 train (predecessor, cited) | 25 | 4656 s filed->squash | 1429-13055 s | 0/25 (squash layer; orig refs 0/25) | 1 / 1 / 1, 25/25 |
| Wave-55 train (predecessor, cited) | 8 | 1283 s filed->squash | 1270-1286 s | 0/8 (two layers) | 1 / 1 / 2 on 6/8, 1/1/1 on 2/8 |

Deciding numbers:

- **Zero evidenced FIX legs in wave-65 at the only priced layer — invariant under the
  label.** 0/24 own-row markers under the location-scoped scan (squash messages and landed
  files), 0/24 second naming commits on first-parent `origin/main` = HEAD, 0/24 messages
  carrying the bracket marker, 0/24 `## FIX answer` headings at line start, 0/24 lines
  carrying the row's own id together with a marker. The naive scans are definition-sensitive
  on this cohort: `[burst_lander round` lines appear in 3/24 landed files (git46 3 lines,
  git50 2, git30 3 — 8 lines, all method/prose quotes in FIX-topic predecessor studies;
  git30's is this seat's wave-58 recovery study landing inside the cohort), loose
  `burst_lander round` reads 9 lines in the same 3 files, `## FIX answer` as a substring
  reads 17 lines in the same 3 files (git46 7, git50 5, git30 5) — counting rows blindly by
  any raw pattern books a false 3/24 (12.5%) FIX rate; location-scoping removes all of them
  (0 own-id-plus-marker lines, 0 heading-start lines). Under the slug-name labelling the
  identical scan reads the same 0/24 on the same commits; only the wave-65 label, the
  zero-open interpretation and the conditional hub bracket are lost (F5).
- **The wave-65 label rests on an exact seat-set match — and the brief's count disagrees
  with the train, stated, not reconciled.** Distinct seats of the 04:43:58-04:44:57Z train
  are exactly the brief's 24 zero-open seats, each once (24/24, tier M+B), in the first
  landing segment after the wave-64 train and its Feed commit (309 s gap), with this row's
  probe filing 830 s after it ends. Against that, the brief relays "8 git landings at
  04:47:57-48:14Z, rest routing-out/lease-expiry" and "8 new since 2026-12-15T04:47:54Z"
  (tier B): 8 is not 24, the scoped floor step from wave-64's >=2089 to >=2100 is +11
  against a stated 8 new, and no per-row seat list for the 8 is given. Either the 8 counts
  a scoped subset (filter unstated in-clone), or only 8 of the 24 hub-stamped in that
  17 s clause while the rest stamped elsewhere unscanned — both readings are left open in
  Limits. What is not done here: subtracting floors into a landing count, pairing rows to
  the 8, or demoting the 24-row train to censored on the brief's count alone when its seat
  set matches 24/24. The falsifier (hub notes pairing a different set/count to wave-65) is
  stated in Limits.
- **Ceiling is six filing batches of queue age draining through one 59 s train, and the
  cohort median is a batch artefact.** Filings cluster in six batches — cycle479 (n=3,
  6974-6999 s), cycle480 (n=1, 6418 s point), cycle481 (n=7, 5720-5770 s), cycle483 (n=2,
  4570-4592 s), cycle484 (n=8, 3904-3958 s), cycle486 (n=3, 2789-2815 s) — so the n=24
  median 4581 s is the cycle483 pair's mean and the whole-cohort range (4210 s) is almost
  entirely the 4212 s filing spread (02:47:49Z to 03:58:01Z). Age classifies nothing: 0
  markers in every band from 2789 s to 6999 s, against wave-64 (median 3741 s, 0/25 over
  1933-6605 s), wave-63 (2127 s, 0/7), wave-61 (2768 s, 0/15), wave-60 (1854 s, 0/25),
  wave-57 (4656 s, 0/25) and wave-55 (1283 s, 0/8) — the same 0 verdict at every age scale
  in the dated series. The 2188 s git24 sensitivity ceiling and 124 s lag of wave-58
  (`studies/git30-fix-landed-recovery-wave58-1214.md`, 2026-12-15) are not pooled: that
  row (`t_261215020717ef3f15`) is not in this train.
- **Hub legs: conditional brackets only, because the brief's clause is a count, not a
  window.** Unlike wave-64 (tier-B hub window 2026-12-15T04:32:45-04:33:46Z over exactly
  its 25 rows, giving [109,242] s), this brief's 04:47:57-48:14Z clause states 8 landings
  against a 24-row train, so squash->hub [180,256] s and filed->hub [2996,7225] s are
  quoted any-pairing **only under** the DECIDED pairing of that clause to this train as its
  hub-side instants — labelled conditional wherever quoted, never per-row. The unconditional
  bracket in hand is off the probe instant: squash->probe [830,889] s, filed->probe
  [3646,7858] s, any-pairing, assuming the probe instant equals this row's filing decode
  2026-12-15T04:58:47Z (tier D); if the hub probe ran earlier, both brackets shrink by the
  offset — stated, not hidden. `notes_of` drops the event `at`
  (`burst/supervisor.py:102-106`, re-read 2026-12-15), so no per-row READY/FIX/re-READY/
  LANDED point exists in-clone. Committer order is never hub order, and squash time is
  never relabelled LANDED time.
- **Rows are seats here, every row is a study, and one trap file is this seat's own.**
  No seat lands twice (24 rows on 24 distinct seats), so row/seat denominators coincide.
  Delivery form is 24/24 single-file `studies/*.md` at 0/24 on the squash layer, with no
  kit/carrier/skills cell — the series claim that evidenced FIX sits on kit/carrier form
  (wave-7 carriers 4/4; wave-31 1/16, cited) is fenced by neither cell here. The cohort's
  naive-marker files are git46's wave-60b FIX study (3 bracket lines), git50's wave-60c
  FIX study (2) and this seat's wave-58 recovery study `0ce167a` (3, loose 4) — the
  false-positive sources are predecessor studies quoting the marker rule, two of them
  landing inside this cohort. K05 cannot trigger at the priced layer (no FIX note after
  READY exists in-clone for any of the 24), and cannot be excluded hub-side (Limit).

## Findings

F1. **Wave-65 is priced on the squash layer 24/24 with the orig layer 0/24: 0/24 own-row
FIX at the squash layer, orig legs NIC 24/24.** The DECIDED train (04:43:58-04:44:57Z,
tier M) matches the brief's zero-open set 24/24 distinct seats (tier B). No orig ref
survives for any row (0/24 by both namespaces; 188 refs exist for other rows), so unlike
wave-64 (6/25 two-layer rows) every W65 bound is single-layer. No layer in hand evidences
a FIX leg opening for any row.
F2. **Both naive signatures mislead, and the brief count is a third naive gauge.** Prose
marker quotes read 3/24 FIX-evidenced by raw string scan (8 bracket lines in the cohort's
three FIX-topic files git46/git50/git30; 0 lines carry the row's own id together with a
marker, 0 are `## FIX answer` headings at line start). `--all` naming reads a clean 1/row
on 24/24 here but 2/row on wave-64's 5 ref-present rows and on 6/8 wave-55 rows — the
count tracks fetched refs (0/24 here, 6/25 wave-64, 0/7 wave-63, 8/8 wave-55), never row
history. And the brief's "8 git landings" count, taken as the cohort size, would price
24 measured commits as 8-or-censored without naming a single seat differently. Location-
scoping plus a named first-parent scope with per-row ref presence, the DECIDED mapping and
the mismatch stated remove all three artifacts: 0/24 squash, orig NIC.
F3. **Leg medians: the computable leg is the ceiling — filing-cycle medians 6998 s (n=3) /
6418 s (n=1 point) / 5743 s (n=7) / 4581 s (n=2 pair) / 3940.5 s (n=8) / 2797 s (n=3);
cohort median 4581 s (n=24) is the cycle483 pair, not a wave speed.** The only
unconditional posting leg quotable is the probe bracket squash->probe [830,889] s; the
[180,256] s hub bracket is conditional on the DECIDED pairing (F2/Limits); filed->orig and
orig->squash do not exist for any row (refs 0/24). Compare ceilings across the series at
the same 0 evidence: wave-55 1283 s / 0/8, wave-60 1854 s / 0/25, wave-63 2127 s / 0/7,
wave-61 2768 s / 0/15, wave-64 3741 s / 0/25, wave-65 4581 s / 0/24, wave-57 4656 s / 0/25.
Age never classifies the path; the batch band must travel with any quoted median.
F4. **"0/24 FIX" is a squash-layer lower bound for 24/24 rows — orig-layer width zero.**
A hub-side FIX that changed form on the orig branch and was then squashed clean, or that
left no marker in the landed file, would leave no evidence at the squash layer; with orig
refs absent 24/24 and hub notes NIC, that censoring cannot be excluded from this clone for
any row — wider than wave-64's bound (6/25 rows two-layer, blob-equal), equal in width to
wave-63's (0/7) and wave-61's (0/15). What is claimed: no row's own squash-layer evidence
opens the leg, and the dated series shows the leg opening visibly (markers + form changes)
whenever it opens on kit/carrier form. The claim is shared with every predecessor.
F5. **The path verdict does not depend on the wave-numbering mapping; only the label, the
zero-open reading and the hub bracket do.** Rejecting the DECIDED mapping reprices the
identical 24 commits under their slug names (filing cycles 479/480/481/483/484/486) at
0/24 with the same ceilings, markers, naming and ref numbers — all mapping-independent
measurements. Under a brief-count-only method (8 landings) the cohort would read 0 priced
in-clone, the censored wave-58 posture repeating on a train this clone plainly contains;
method choice flips the priced denominator, never a marker verdict, so both denominators
are stated wherever the count mismatch matters.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Price a wave's FIX path only from location-scoped own-row markers + first-parent (`origin/main`) naming counts, with ref presence, the priced layer, the wave-label mapping (seat-set match + position, with its slug-name sensitivity), and any brief-vs-train count mismatch stated per row beside every count; quote the ceiling as queue age by filing cycle, hub legs as any-pairing brackets labelled conditional where the brief relays instants without a matching count (unconditional off the probe instant otherwise), and orig + middle legs NIC where no orig ref survives — never count prose marker quotes, `--all` naming commits, the brief's landing count, or the wave label in either direction as FIX evidence.** Deciding numbers: W65 0/24 location-scoped markers vs 3/24 rows with naive bracket-pattern lines (8 lines, all in FIX-topic predecessor files) and `--all` naming 1/row on 24/24 only because refs are absent 0/24 — the clone shape recurring after wave-64 (refs 6/25, `--all` 2/row on 5/25), wave-63 (0/7) and wave-55 (8/8); first-parent `origin/main` naming 1/row on 24/24 under both labellings, while the brief count (8) against the train (24) and the floor step (+11 vs "8 new") would demote a fully priced train to censored if quoted alone. This amends ranked rule 1 a sixth time (`studies/git36-fix-to-landed-wave63-1214.md` amendment 4, 2026-12-15; wave-64 in-flight `2c46533` for the partial-ref shape): the brief-count-mismatch clause is new — a bracket quoted without "brief states 8 landings at instants X-Y against a 24-row DECIDED train, mismatch unscanned" misprices this cohort. Falsifiable next wave: a row priced FIX-evidenced from a prose quote, an `--all`-only count quoted without per-row ref presence, a hub bracket quoted unconditional off a count-mismatched clause, or a priced orig leg with no orig ref refutes the corresponding clause. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | **State the scan definition, the naming scope, the ref presence/priced layer per row, the filing-batch slice, the row-vs-seat denominator and the brief-vs-train counts whenever a marker count, a naming count or a cohort median is quoted.** Deciding numbers: on this cohort the same 24 commits read 0/24 location-scoped vs 3/24 files with bracket-pattern lines (8 lines), the same rows read median 4581 s whole-cohort, 6998/6418/5743/4581/3940.5/2797 s by filing cycle, and the same probe reads 8 stated landings (tier B) against 24 train rows (tier M) — a naked count, median or bracket misprices the cohort by construction. | 3 | 5 | 5 | 5 | 5 | **23** |
| 3 | **File wave briefs with a plain FILES path and the allocated studies form so the FIX->READY leg never opens.** Deciding numbers: W65 study-form reads 0/24 at the squash layer (orig priced 0/24) — the form split is series-level, not this-wave fencing; the priced study-form cohorts in this series read 0/25 (wave-60 study subset 0/20, wave-64 0/24 study rows), 0/15 (wave-61), 0/6 (wave-63 study rows), 0/25 (wave-57) — while every evidenced FIX in the series sits on kit/carrier form (wave-7 carriers 4/4; wave-31 1/16 carrier). | 4 | 5 | 5 | 4 | 4 | **22** |
| 4 | **Ground-check before pricing a recovery: stray-file ground (round 1 added a path FILES did not name) -> delete the stray file and land the allocated file alone, form unchanged; parse-ground (no such path) -> change the delivery form; an identical-form resubmit is rejected (K05: a FIX after READY needs a new READY answering it).** Deciding numbers: wave-38 git1 1/1 stray-file recovery (form unchanged, cited in predecessors); wave-7 4/4 parser-ground carriers with identical-form repeats 0/8 PASS vs form changes 7/7 PASS (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14). No W65 row reaches this rule at a priced layer (0/24 opened the leg) — it prices the next FIXed row, not this cohort. | 4 | 5 | 5 | 4 | 3 | **21** |
| 5 (REJECTED) | **Infer a FIX leg (or a clean round-1) from a `--all` naming count, from prose marker-pattern lines, from a row's ceiling/board age, from the wave label attached to its pass, or from the brief's landing count alone.** Deciding numbers against: W65 `--all` reads 1/row on 24/24 clean rows only because orig refs survive for 0/24, reads 2/row on wave-64's 5 equally clean ref-present rows and on 6/8 wave-55 rows; W65 prose reads 3/24 rows (8 lines, 0 own-id); the brief count reads 8 against a 24-row train whose seat set matches 24/24; ceilings span 2789-6999 s across six filing batches, all at 0 markers, as do wave-64 (1933-6605 s), wave-57 (1429-13055 s) and wave-55 (1270-1286 s). Ref state, prose, subject convention, label, age and brief counts separate nothing on seven consecutive cohorts. | 1 | 2 | 5 | 4 | 1 | **13** |

**Winner: rule 1 (as amended a sixth time).** It is the only rule that survives wave-65's own
records: the train prices filings, squashes, markers and naming counts by scope for 24/24
rows, the probe supplies the only unconditional bracket anchor ([830,889] s), and every
correctly-scoped gauge says round-1 clean at the priced layer while four naive gauges invite
a wrong decomposition — prose strings (3/24 rows), `--all` counts (clean here only from ref
absence, the wave-63 shape recurring after wave-64's partial presence), the wave label
itself, and the brief's landing count (8 against a measured 24-row train). The mismatch clause
is new this wave: wave-64's brief relayed a window over exactly its train's count, so its
mapping needed only a seat-train match; wave-65's brief relays instants with a count that
matches no train in-clone, so the mapping must carry the mismatch and the conditional bracket
beside the DECIDED label or the next reader either prices 8 invented rows or discards a priced
train. Rule 2 keeps scan/scope/ref/batch/count quotes honest; rule 3 keeps the leg from opening
on the study form these cohorts are allocated; rule 4 chooses recovery by ground once a FIX is
on a row; rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub seconds are NIC per row, and this wave's hub instants carry a count mismatch.**
  `burst/supervisor.py:102-106` `notes_of` drops the event `at` (re-read 2026-12-15); no board
  export in this clone carries per-row READY/FIX/LANDED seconds. Middle legs (READY-r1 -> FIX
  -> re-READY-r2) are NIC 24/24 — stated, never zero, never interpolated. The brief's clause
  "8 git landings at 04:47:57-48:14Z, rest routing-out/lease-expiry; proofs PASS" (tier B) is
  quoted verbatim: its count (8) and its "rest routing-out/lease-expiry" remainder do not
  match the 24-row DECIDED train in-clone, no seat list for the 8 is given, and no mechanism
  (scoped subset vs partial stamping vs routing of the remainder) is asserted here — the
  mismatch is unscanned scope, not a reconciliation. Consequently squash->hub [180,256] s is
  conditional on pairing that clause to this train and is labelled so wherever quoted; the
  unconditional brackets are squash->probe [830,889] s and filed->probe [3646,7858] s,
  any-pairing, assuming the probe instant equals this row's filing decode 2026-12-15T04:58:47Z
  (tier D); if the hub probe ran before the filing decode, both shrink by the offset.
- **Orig layer priced 0/24, NIC/unscanned 24/24 — single-layer bound.** `refs/remotes/origin/burst/<row>`
  and `refs/heads/burst/<row>` exist for 0/24 W65 rows by both namespaces; 188
  `origin/burst/*` refs exist for other rows, so the absence is per-row, not a missing
  namespace. Filed->orig, orig->squash, orig subjects and orig-vs-squash diffs are unscanned
  — not empty, not zero — for every row. Any quote of this file's 0/24 must carry "squash
  layer 24/24, orig layer 0/24" or it overclaims by one layer against the wave-64 precedent
  on 6 of its 25 rows and the wave-55 precedent on all 8 of its.
- **Wave-numbering mapping is DECIDED, stated, and sensitivity-checked.** Brief wave-65 (no
  window, no landed row list, count 8) is matched to the 04:43:58-04:44:57Z train by
  distinct-seat set 24/24 vs the zero-open list + first-pass position after wave-64/Feed +
  probe filing 830 s after the train. Rejecting the mapping reprices the identical 24
  commits under slug names at 0/24 with the same ceilings (F5); only the zero-open
  interpretation, the conditional hub bracket and the probe-bracket reading are lost. The
  following segment (`c30206e` onwards, 04:58:55Z, seats git1,4,7,8,9,10) is doubles-seat
  work at this probe, position only, never priced here; its own wave label is next-pass work.
- **Scoped-floor delta unscanned.** The brief's scoped floor is >=2100 (tier B) with "8 new
  since 2026-12-15T04:47:54Z"; wave-64's floor was >=2089 (25 new since
  2026-12-15T04:27:46Z). The floor-to-floor delta (+11) against the stated 8 new — and
  against the 24 git-side rows in the DECIDED train — is not reconciled: different instants,
  filters and an unstated scope, and no row is invented to close it (the wave-57/58/60
  files' caution, 2026-12-15). Floors are quoted as stated snapshots only.
- **Censoring caveat (bound width).** "0/24 FIX" means 0/24 evidenced in-clone at the squash
  layer and 0/24 at the orig layer (none in hand). A hub-side or orig-branch FIX leaving no
  squash-layer evidence cannot be excluded for any row while hub notes are NIC and refs are
  absent; K05 landability (new READY after FIX) is likewise unobservable hub-side from this
  clone. The claim is a lower bound, shared with every predecessor in the series and strictly
  weaker than wave-64's (6/25 two-layer, blob-equal) on every row.
- **Prose-hit exclusion is judgement, stated.** 8 bracket-pattern lines in 3 landed W65
  files are excluded as generic scan-definition quotes (git46 `d28875a` 3 lines, git50
  `238da3b` 2, git30 `0ce167a` 3 — FIX-topic predecessor studies quoting the
  `[burst_lander round` scan and `## FIX answer` definitions). 0 of the 8 lines carry their
  own row's id together with a marker, 0 are `## FIX answer` headings at line start, and the
  same files carry all 9 loose-substring and all 17 `## FIX answer`-substring lines. A reader
  who counts raw hits per row gets 3/24 here — the location-scoped rule in ranked rule 1 is
  exactly the guard, and the exclusion is greppable in those commits.
- **Naming-scope caveat, stated with its ref-absence cause.** `--all` reads 1/row on 24/24
  here solely because 0/24 orig refs exist in this clone (by both namespaces, checked this
  run 2026-12-15), where wave-64's clone held 6/25 and read 2/row on 5 of those 6, wave-55's
  held 8/8 and read 2/row on 6/8, and wave-63's held 0/7 and read 1/row on 7/7. First-parent
  `origin/main` (= HEAD here, 1/row 24/24; local `main` stale at `ba43b44`, stated) is used
  as the falsifier; HEAD and `origin/main` coincide at this freeze — stated, not assumed for
  other clones.
- **Six batches, one pass, rows = seats.** n=24 rows across six filing batches
  (2026-12-15T02:47:49Z to 03:58:01Z) landing in one 59 s pass: 0/24 is a count on one landing
  pass, not a fleet FIX rate; the cohort median 4581 s is a batch artefact (the cycle483
  pair) and is never quoted without its batch bands. Cross-wave form splits are
  form-discipline readings, not causal estimates. Bands with n<5 (cycle479 n=3, cycle480
  n=1, cycle486 n=3) are points, never headline medians.
- **Sibling facets unscanned here.** git46/git50 fix-to-landed wave-65/65b second cohorts,
  git2/git3/git5/git6/git11/git12/git13/git14/git15/git16/git17/git18/git20/git23/git24/
  git26/git41/git44/git45/git47/git49 cycle492 allocations on this cohort: cited as sibling
  allocations (fill24 cycle492), never duplicated, never pooled. Blocked15 HELP originals
  (tier B) are context, not wave-65 rows; seats appearing in both the blocked list and W65
  land distinct rows — row identity decides membership. Fleet repo only; this round one study
  file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-15,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill24 cycle492, allocation git30 fix-landed-recovery-wave65): 24 zero-open seats git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50; "8 git landings at 04:47:57-48:14Z, rest routing-out/lease-expiry; proofs PASS"; probe claimed32/todo0/blocked15; doubles git1,4,7,8,9,10,19,21,27,34,40,42; blocked15 rows / 14 seats HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=2100, 8 new since 2026-12-15T04:47:54Z; own row `t_261215045847d52504` filed 2026-12-15T04:58:47Z (tier D) | 2026-12-15 | tool (row brief) | Cohort seat corroboration, probe bands, scoped floor, brief-count clause, own filing, mapping gap |
| S2 | `git log`/`git show` recomputed this run at freeze HEAD `f513fbc` (committer 2026-12-15T05:08:57Z): HEAD ancestry 2,781 subjects / 0 matching `wave65`/`cycle492`; 0 `studies/*wave65*` files in the HEAD tree; train `68f3e75..ba43b44` 04:43:58-04:44:57Z n=24 (59 s span, seats exactly the S1 zero-open set 24/24, author==committer 24/24, one studies file each), previous commit `e4d1030` Feed 04:38:49Z (309 s before), next `c30206e` 04:58:55Z (838 s after); ceilings filed->squash median 4581 s range 2789-6999 s (n=24), by filing cycle 6998/6418/5743/4581/3940.5/2797 s | 2026-12-15 | tool (git measurement) | Cohort train, seat match, ceilings, train position |
| S3 | Marker + naming/ref scan recomputed this run (three definitions + headings + own-id lines + commit messages, landed files at their squash commits, squash layer 24/24; naming by scope; ref presence both namespaces): bracket lines 8 in 3/24 files (git46 3, git50 2, git30 3), loose 9, `## FIX answer` substring 17, all prose in the same 3 files, 0 own-id-plus-marker lines, 0 headings at line start, 0/24 messages carry the bracket marker; naming first-parent `origin/main` = HEAD = `--all` = 1/row 24/24; orig refs present 0/24 by both namespaces (188 `origin/burst/*` refs exist for other rows) | 2026-12-15 | tool (git measurement) | Scan/ref traps (F2), own-row verdict, `--all` clean-read cause |
| S4 | `studies/git4-fix-to-landed-wave64-1214.md` at in-flight orig-branch commit `2c46533` (2026-12-15, not yet in the HEAD tree at freeze `f513fbc`): predecessor pass 0/25 squash-layer own-row FIX, 0/6 orig priced (blobs equal 6/6, refs 6/25), ceiling median 3741 s range 1933-6605 s (n=25), hub window 2026-12-15T04:32:45-04:33:46Z tier B, squash->hub bracket [109,242] s, scoped >=2089 with 25 new since 2026-12-15T04:27:46Z, probe claimed25/todo0/blocked15 | 2026-12-15 | tool (peer study, in flight) | Immediate predecessor pass, partial-ref shape, conditional-bracket contrast |
| S5 | `studies/git36-fix-to-landed-wave63-1214.md` (2026-12-15): preceding priced train 0/7 own-row FIX on the squash layer (orig refs 0/7), ceiling median 2127 s range 2116-2134 s (n=7), no hub window relayed, `--all` naming 1/row 7/7 from ref absence; DECIDED-mapping-with-sensitivity form | 2026-12-15 | method | Predecessor train, ref-absence shape, mapping form |
| S6 | `studies/git4-fix-to-landed-wave61-1214.md` (2026-12-15): wave-61 train 0/15 own-row FIX, ceiling median 2768 s, orig refs absent 0/15, no hub window relayed | 2026-12-15 | tool (peer study) | Series scale, ref-absence shape |
| S7 | `studies/git36-fix-to-landed-wave60-1214.md` (2026-12-15): wave-60 train 0/25 squash (0/2 orig), ceiling median 1854 s range 1157-1921 s (n=25), hub bracket [147,204] s, orig refs 2/25 | 2026-12-15 | tool (peer study) | Series scale, partial-ref precedent |
| S8 | `studies/git30-fix-landed-recovery-wave58-1214.md` (2026-12-15): this seat's censored wave-58 form — primary 0 rows priced on 7 refill seats (unscanned, never 0/7 clean), git24 sensitivity 0/1 (ceiling 2188 s point, carrier->hub lag 124 s point, naming 1/1/1, orig refs 0/1); the study landing inside W65 at `0ce167a` | 2026-12-15 | method | Censored-posture contrast (not repeated here), in-cohort self-quote source |
| S9 | `studies/git30-fix-landed-recovery-wave55-1214.md` (2026-12-15): two-layer train 0/8 own-row FIX, ceiling median 1283 s range 1270-1286 s (n=8), orig refs present 8/8 diffs empty, `--all` naming 2/row on 6/8 | 2026-12-15 | tool (peer study) | Two-layer bound contrast, `--all` trap shape |
| S10 | `studies/git4-fix-to-landed-wave38-1214.md` (2026-12-14): 1/5 evidenced (kit 1/2, study 0/3), ceiling median 7524 s range 5534-9251 s (n=5), bracket [141,163] s | 2026-12-14 | tool (peer study) | Most recent priced non-zero wave, form split |
| S11 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY median 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4; 1134-2010 s); form changes 7/7 PASS vs identical-form repeats 0/8 PASS (median interval 1622 s, n=5) | 2026-12-14 | method | Form-change split, dated leg scales (cited, not pooled) |
| S12 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): FIX->READY median 1274 s (n=13, 308-10262 s), outside-FILES band 548 s (n=6) | 2026-12-14 | method | Dated leg scale, clock-coincidence refusal (cited, not pooled) |
| S13 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`, re-read this run 2026-12-15); `:93-94` claim POST stamps nothing; `tools/` holds only `study_freshness_check.py` (re-verified 2026-12-15) | 2026-12-15 | tool | NIC boundary for every per-row hub second; FIRST-GO substitute check |
| S14 | Row-id decode method (first 12 digits as YYMMDDHHMMSS UTC), per `tests/test_fill23_claim_to_land_1210.py` (validated 2026-12-10) | 2026-12-10 | method | Tier-D filed and probe instants |

Dated tally: S1-S14 = 14 dated sources, 2026-12-10 to 2026-12-15, inside the 60-day tool
threshold at reference date 2026-12-15. Medians, the [180,256] s / [830,889] s brackets,
the 309 s / 838 s / 830 s position gaps and floor arithmetic are ordinary stdlib
`datetime`/`statistics` computations on the stated rows (proven math, flagged, not counted).

## FILES

studies/git30-fix-landed-recovery-wave65-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git30-fix-landed-recovery-wave65-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave65-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave65-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file as row work (plus the
temporary GATES.md, deleted before commit); the pre-existing harness `opencode.json` edit
(present before this row's first action) is restored before commit and never staged.

CHECK output (filled from this run, checker sub-agent):

- `test -f studies/git30-fix-landed-recovery-wave65-1214.md` → OK (file present, checker run 2026-12-15).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave65-1214.md` → `74` at checker time (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave65-1214.md --today 2026-12-15` → exit 0: `dated=35 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 100.50s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` at checker time → ` M opencode.json` (pre-existing harness edit) plus `?? GATES.md` (temporary, this row) plus `?? studies/git30-fix-landed-recovery-wave65-1214.md` only; GATES.md is deleted and the harness edit restored before commit, never staged.
- DONE WHEN spot-check (checker): question, method, results table, ranked recipe with winner, limits all PASS with line evidence; 14 dated sources S1-S14 (2026-12-10 to 2026-12-15); train numbers (24 seats exact match, median 4581 s, range 2789-6999 s, bracket 8 lines in 3/24 files scoped to 0/24, naming 1/1/1, orig refs 0/24, hub [180,256] s conditional, probe [830,889] s) recomputed exact. Checker-time ref drift (sibling burst refs fetched after the freeze moving `--all`/ref totals) is bound in-text to HEAD ancestry at freeze `f513fbc`.
