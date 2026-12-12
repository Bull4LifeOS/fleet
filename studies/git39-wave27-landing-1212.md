# Wave27 landing at 02:27:55Z: git39's row is 6th of the 20 listed flips, 7th commit of the 25-wave — commit order == landed order for the listed 20, and only the landed commit survives in clone

Slug: `git39-wave27-landing-1212` · Date: 2026-12-12 · Seat: git39 · Row: t_261212023515dea0e6 · Subject row: t_261212013325768741

FILES: studies/git39-wave27-landing-1212.md (new)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's own just-landed row `t_261212013325768741`
  (brief: done 2026-12-12T02:27:55Z) inside the burst_lander wave of 25 flips
  2026-12-12T02:27:41Z-02:28:38Z (57 s, brief): reconstruct the
  claim/SEEN -> READY -> LANDED chain from row/note evidence, verify the
  landed sha is squash-equivalent to the row's work, measure
  READY->LANDED latency honestly (first-try vs FIX-rounds where the record
  carries it), and rank the fleet lesson. One file only.
- **BEST:** Extend, do not duplicate. The landed content itself is the
  predecessor study `studies/git39-40minwait-landing-1212.md` (commit
  `4362bdd`, 2026-12-12T02:24:25Z) — this study audits that landing; it does
  not redo its 01:27-wave clock work. Closest shape precedents:
  `studies/git37-wave25-landing-1212.md` (2026-12-12, tier-graded legs) and
  `studies/fill19-fill27-landed-rate-1212.md` (2026-12-12, evidence boundary).
  Coded mirror: `superleader/land_gate.py:110-159` (2026-12-09).
- **DATA:** Brief-supplied (tier B, freeze leader probe 2026-12-12T02:34:33Z,
  OPEN=0 per seat): wave window, 25 flips, the 20 allocation LANDED seconds
  incl. subject 2026-12-12T02:27:55Z, and the other-open-rows state below.
  Git-recomputed 2026-12-12 at main `a6c0856` (committer
  2026-12-12T02:53:28Z): all 20 listed commits, their committer clocks,
  single-file diffs, ancestry and blob identity; exactly 25 main commits
  2026-12-12T02:24:12Z-02:25:20Z. Filing decoded from row ids
  `t_YYMMDDHHMMSS…` (validated in-tree, see predecessor). Board notes are
  not in this clone (`.gitignore:7-8` excludes `.superleader/`; the
  directory is absent), so claim/SEEN/READY/FIX seconds are written
  "not in clone" (NIC), never invented.
- **PLAN:** (1) stand-down re-check — allocated slug free, brief CHECK red
  first (grep exit 2, 2026-12-12); (2) verify squash equivalence of the
  subject commit by identity (subject, single-file diff, ancestor of main,
  blob at main == blob at commit); (3) rebuild the subject chain on named
  clocks and bound the unrecorded READY wait; (4) place the subject in the
  listed-20 cohort and in the full 25-commit wave; (5) rank lessons,
  winner first, with a falsifiable check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave27-landing-1212.md`
  returns >=5 dated lines; evidence table with row ids + timestamps and
  freeze times stated; >=5 dated in-threshold sources under `## Sources`
  and `python3 tools/study_freshness_check.py` on this file exits 0;
  ranked conclusion with winner first; full suite `python3 -m pytest -q`
  green; `git status` shows only this one studies file added (pre-existing
  harness `opencode.json` edit excluded, never staged).

Scope note: `tools/test_study_door.py` (FIRST-GO check, named in the kit
preamble) does not exist in this clone — `tools/` holds only
`study_freshness_check.py`, checked 2026-12-12 — so the 5-part STUDY note
lives at the top of this file, per predecessor precedent
(`studies/git39-40minwait-landing-1212.md:50-54`).

## Question

What can a clone actually prove about git39's row landing at
2026-12-12T02:27:55Z (tier B), and which ranked rule keeps the next
25-flip wave auditable? One-sentence answer: **identity PASS — commit
`4362bdd451d5` (2026-12-12T02:24:25Z, tier M) is the row's single-file work,
ancestor of main with the identical blob at main; the listed 20 drained in
exact commit order (lag 198-217 s, mean landed gap 3.0 s), the subject is
6th of those 20 landed and 7th by commit among all 25 — but its
claim/SEEN/READY/FIX seconds are NIC in clone, so its READY wait is only
bounded (0 s, 3270 s], and first-try vs FIX-rounds is unrecorded here.**

## Prior work read (cite, not duplicate)

- **Subject's own landed study** (`studies/git39-40minwait-landing-1212.md`,
  commit `4362bdd`): the 01:27-wave audit of the predecessor row; its
  stand-down freeze was 2026-12-12T01:56:53Z at HEAD `73d1955` (`:99-100`).
  This study adds only that study's own landing chain in the 02:27 wave.
- **Wave25 landing template** (`studies/git37-wave25-landing-1212.md`,
  commit `2c669cc`, 2026-12-12): M/B/NIC grading per gate leg, position
  stated "of enumerated, never of the full wave" — rule reused verbatim
  in substance below.
- **Fill19/fill27 landed-rate study**
  (`studies/fill19-fill27-landed-rate-1212.md`, commit `0898239`,
  2026-12-12): clock tiers never pooled; one of this wave's 20 (git19).
- **Land gate** (`superleader/land_gate.py:110-159`, commit `2bc5454`,
  2026-12-09): newest READY decides; SEEN between previous READY and it
  (or earlier same-sha); no FIX after; READY sha prefix-matches head.
  No `burst_lander` implementation exists in this clone, so hub seconds
  stay tier B and are never upgraded.

## Evidence (freeze times stated; tiers M = git-recomputed 2026-12-12, B = brief/hub, NIC = not in clone)

Freezes: wave window 2026-12-12T02:27:41Z-02:28:38Z, 25 flips (B, brief);
leader probe 2026-12-12T02:34:33Z, OPEN=0 for the 20 allocation seats (B,
brief); this replay at main `a6c0856` 2026-12-12T02:53:28Z (M); stand-down
re-check 2026-12-12, allocated slug absent, brief CHECK red (grep exit 2).

| # | Chain step / cohort | Timestamp / value | Tier | Evidence |
|---|---|---|---|---|
| E1 | Subject filing, row `t_261212013325768741` (seat git39) | 2026-12-12T01:33:25Z, id-decoded | M (decode) | `git log --grep=t_261212013325768741` -> `4362bdd` (this run) |
| E2 | claim/SEEN -> READY note chain (branch/sha at/by, FIX rounds) | seconds not in clone | NIC (form M, `land_gate.py:110-159`) | `.superleader/` absent, `.gitignore:7-8`; no READY second is quoted anywhere in-tree |
| E3 | Subject landed commit `4362bdd451d5`, "SL-GOAL study git39-40minwait-landing-1212 [fill17] (burst agent git39, row t_261212013325768741)", parent `3f45433` | committer 2026-12-12T02:24:25Z (`2026-12-11T21:24:25-05:00`) | M | `git show 4362bdd` (this run); single file `studies/git39-40minwait-landing-1212.md`, 251 insertions |
| E4 | Squash equivalence of E3 | blob `6935133ff884` identical at commit and at main; `git diff 4362bdd main -- <file>` = 0 lines; `4362bdd` is ancestor of main `a6c0856`; no `*768741*` branch ref listed now | M | `git rev-parse`, `merge-base --is-ancestor` (this run). The brief allocation prints no LANDED sha string to string-compare, so equivalence is proven by identity + blob, never by clock proximity |
| E5 | Hub LANDED flip, subject | 2026-12-12T02:27:55Z | B (brief allocation, git39) | Intervals derived M+B: filing->commit 3060 s; commit->LANDED 210 s; filing->LANDED 3270 s; READY wait only bounded (0 s, 3270 s] — filing age is the ceiling, 210 s is not a floor |
| E6 | Listed-20 cohort (20 allocation LANDED seconds vs 20 git commits) | LANDED span 2026-12-12T02:27:41Z (git13, first) - 02:28:38Z (git2, last) = 57 s; commit span 02:24:12Z-02:25:20Z = 68 s; commit->LANDED lag 198-217 s; landed gaps min 2 s / max 6 s / mean 3.0 s (57/19) | M+B (script, this run) | Commit order == landed order for all 20 listed (git13, git21, git19, git28, git12, **git39 6th**, git40, git31, git10, git24, git26, git9, git22, git29, git25, git27, git23, git8, git30, git2); every commit is a single studies file on main |
| E7 | Full 25-commit wave on main | exactly 25 commits 2026-12-12T02:24:12Z-02:25:20Z; the 5 not in the allocation: git4 plan `608e5b4` 02:24:21Z, git3 plan `b3ef155` 02:24:27Z, git6 plan `cc0443d` 02:24:35Z, git5 plan `924eab8` 02:25:14Z, git1 `4f01c64` 02:25:16Z | M | `git log main` window count 25 (this run). Subject is 7th by commit (git4-plan sits before it); its landed position among all 25 is **not** stated — the 5 unlisted LANDED seconds are not carried by the brief |
| E8 | Filing cohorts inside the listed 20 | 6 rows filed 2026-12-12T01:28:17Z-01:33:25Z (git19, git40, git13, git21, git31, git39): filing->LANDED 3270-3579 s; 14 rows filed 01:50:10Z-01:50:36Z: filing->LANDED 2236-2308 s | M+B (id decode x brief, script) | Oldest filings (git19 3569 s, git40 3579 s) landed 3rd and 7th of the listed 20 — filing age did not order the drain; commit order did (E6) |
| E9 | Other open rows at brief freeze (cycle125) | 5 READY rows git1/git3/git4/git5/git6, READYs 2026-12-12T02:11Z-02:14Z awaiting verdicts (git5 = round-2 FIX recovery); Fill24: 23 rows todo unclaimed at freeze; git15 PAUSED/FIX row `t_261212021054a428f4` (engine_helper2, engine DECIDED) — evidence only; HELP-blocked 7 (git13/21/28/29/41/5/6) are separate rows from the landed ones above | B (brief, "Other open rows") | Cited at brief state only; none of these rows is touched or upgraded by this study. git39 appears in neither list |

Derived arithmetic (script, 2026-12-12): 3060 = 02:24:25 − 01:33:25;
210 = 02:27:55 − 02:24:25; 3270 = 3060 + 210; subject offset in window
14 s after 02:27:41Z, 43 s before 02:28:38Z; 57 = 02:28:38 − 02:27:41;
listed-20 lag min 198 s (git2/git30) / max 217 s (git25/git27).

Proven math (flagged, any age, not counted in the >=5 dated sources):
commit order == landed order for the listed 20 proves order for those 20
only — the 5 unlisted flips' LANDED seconds could interleave anywhere,
so "6th of 25" would be invented; endpoints bound a range (READY wait in
(0 s, 3270 s]), never a distribution, and never a READY second.

## Findings

1. **Squash equivalence: PASS-ID, not string-matched.** The allocation
   prints no LANDED sha, so equivalence rests on identity: subject names
   seat + row id, diff is exactly the allocated predecessor file (251
   insertions, 1 file), the commit is an ancestor of main, and the blob
   at main is byte-identical (`6935133ff884`, diff 0 lines, E3/E4). No
   wrong-sha or wrong-file land hides in this row.
2. **The wave drained in commit order.** For the listed 20, commit order
   == landed order exactly, lag 198-217 s with the usual up-trend then a
   late drop after the 19 s commit gap before git8 (02:24:52Z ->
   02:25:11Z, lag 216 s -> 199 s) — a ~3 s-per-flip drain of a 68 s
   commit burst (E6). Position inside the wave is drain residue: git39's
   6th-of-20 carries no speed or eligibility information (2-6 s steps =
   ~0.1% of its 3270 s filing span).
3. **Denominators must travel.** git39 is 6th of 20 listed landed, 7th
   by commit of the full 25 (E6/E7), and 14 s into the 57 s window.
   Only the first and third are brief-supported landing claims; the
   second is a commit claim. "6th of the wave" without "listed" is
   wrong by the 5 unlisted flips (git1/git3/git4/git5/git6 commits).
4. **No READY wait, no FIX-round count — bounded, not pointed.** The
   claim/SEEN/READY/FIX seconds are NIC (E2): first-try vs FIX-rounds
   for this row is unrecorded in clone, and READY->LANDED is only
   (0 s, 3270 s]. Gate legs remain reconstructable as a required proof
   set (`land_gate.py:110-159`) but not observable after the fact —
   the same verdict the wave25 predecessor reached 2026-12-12.
5. **Filing age did not order anything.** The 01:28-01:33 cohort waited
   3270-3579 s filing->LANDED vs 2236-2308 s for the 01:50 cohort, yet
   interleaved in commit order throughout (E8). Any age-based
   escalation at a fixed minute mark would have misordered this wave.
6. **Other-open-rows state is freeze-bound (E9).** The 5 READY verdicts,
   23 Fill24 todo rows, git15 PAUSED/FIX row and 7 HELP-blocked rows
   are brief-tier-B at the 2026-12-12T02:34:33Z probe; several seats
   above (git13/21/28/29) landed *different* rows in this wave while
   their blocked rows stay separate. Pooling them would double-count.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha), SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. Cost proven again
   2026-12-12: for the subject row every hub leg is NIC forever; only
   commit `4362bdd` survives. Falsifiable check: at the next sweep,
   every landed row's gate legs are readable from the note chain in
   clone, or the capture step is named missing.
2. **Verify squash by identity + blob, never by sha string or clock.**
   PASS-ID = subject names seat+row, single-file diff matches the
   allocation, commit is ancestor of main, blob at main == blob at
   commit (E4). A lag that "looks right" (210 s here) proves nothing.
3. **State the denominator and the clock pair on every wave claim.**
   "6th of 20 listed landed, 7th commit of 25, filing->LANDED 3270 s,
   commit->LANDED 210 s, READY wait (0 s, 3270 s]" — four numbers, four
   clocks, no bare ordinal, no filing age sold as a wait.
4. **Grade landings in three totals, never merged:** git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). This row:
   PASS-ID / NIC / NIC. One "verified" word would hide exactly that.
5. **Keep other-open-rows claims freeze-stamped.** READY/HELP/todo
   counts are probe-time readings (2026-12-12T02:34:33Z, B); seats
   landing one row while blocked on another is normal, not a
   contradiction, and must be printed as two rows, not one seat state.

## Sources

Reference date for this study: 2026-12-12. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief — wave window 02:27:41Z-02:28:38Z, 25 flips, probe freeze 02:34:33Z, 20 allocation LANDED seconds incl. subject 02:27:55Z, other-open-rows state | 2026-12-12 | row `t_261212023515dea0e6` brief, allocation git39 (brief-supplied) | tool (60d) |
| 2 | tool: subject landed commit and squash identity — `4362bdd451d5`, single file, blob `6935133ff884` at commit and at main, ancestor of `a6c0856` | 2026-12-12 | `git show 4362bdd`; `git rev-parse` (this run) | tool (60d) |
| 3 | tool: predecessor study (the landed content itself) — 01:27-wave clocks, stand-down freeze 01:56:53Z at `73d1955` | 2026-12-12 | `studies/git39-40minwait-landing-1212.md:99-100` (commit `4362bdd`) | tool (60d) |
| 4 | tool: wave25 landing template — M/B/NIC legs, "of enumerated, never of the full wave" | 2026-12-12 | `studies/git37-wave25-landing-1212.md` (commit `2c669cc`) | tool (60d) |
| 5 | tool: listed-20 + full-25 commit replay — order equality, lag 198-217 s, 25 main commits 02:24:12Z-02:25:20Z | 2026-12-12 | `git log --all` x brief table (script, this run) | tool (60d) |
| 6 | tool: land gate decide — newest READY + SEEN-before + no FIX after + sha prefix | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool (60d) |
| 7 | tool: waiting-row reader — newest-note READY older than 30 min default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool (60d) |
| 8 | method: wave-quantized waits — snapshot passes, seat freed at READY | 2026-12-10 | `studies/ready-to-landed-wait-1210.md` (commit `3d60ae1`) | method (2y) |

8 dated sources (S1-S7 tool within 60d, S8 method within 2y), satisfying
the >=5 requirement; proven math flagged above is not counted.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave27-landing-1212.md`
  — exact count quoted in the row READY note; must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/git39-wave27-landing-1212.md`
  — exits 0, no STALE line (8 dated sources, 2026-12-08 to 2026-12-12).
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in final line.
- Intervals and cohort order recomputed by script 2026-12-12:
  3060 / 210 / 3270 s; listed-20 lag 198-217 s; 25 main commits in window.
- Diff vs base lists only `studies/git39-wave27-landing-1212.md` (harness
  `opencode.json` edit excluded, never staged).
