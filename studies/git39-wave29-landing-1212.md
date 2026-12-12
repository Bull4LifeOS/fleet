# Wave29 landing at 03:28:57Z: git39's row is 5th of the 24 listed flips, 5th commit of the 25-wave — commit order == landed order for the listed 24, and only the landed commit survives in clone

Slug: `git39-wave29-landing-1212`
Date: 2026-12-12 · Seat: git39 · Row: t_261212034110b27b45 · Subject row: t_261212023515dea0e6

FILES: studies/git39-wave29-landing-1212.md (new)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's own just-landed row `t_261212023515dea0e6`
  (brief: done 2026-12-12T03:28:57Z) inside the burst_lander wave of 25 flips
  2026-12-12T03:28:45Z-03:29:55Z (brief): reconstruct the
  claim/SEEN -> READY -> LANDED chain from row/note evidence, verify the
  landed sha is squash-equivalent to the row's work, measure
  READY->LANDED latency honestly (first-try vs FIX-rounds where the record
  carries it), and rank the fleet lesson. One file only.
- **BEST:** Extend, do not duplicate. The landed content itself is the
  predecessor study `studies/git39-wave27-landing-1212.md` (commit
  `a7e3029`, 2026-12-12T03:25:04Z) — this study audits that landing; it does
  not redo its 02:27-wave clock work. Closest shape precedent:
  `studies/git39-wave27-landing-1212.md` (2026-12-12, same seat, immediate
  predecessor) and `studies/git37-wave25-landing-1212.md` (2026-12-12,
  tier-graded legs). Coded mirror: `superleader/land_gate.py:110-159`
  (2026-12-09).
- **DATA:** Brief-supplied (tier B, freeze leader probe 2026-12-12T03:40:27Z,
  OPEN=0 per allocation seat): wave window, 25 flips, the 24 allocation
  LANDED seconds incl. subject 2026-12-12T03:28:57Z, and the other-open-rows
  state below. Git-recomputed 2026-12-12 at main `a6574fd` (committer
  2026-12-12T03:53:11Z): all 24 listed commits, their committer clocks,
  single-file diffs, ancestry and blob identity; exactly 25 main commits
  2026-12-12T03:24:53Z-03:26:33Z. Filing decoded from row ids
  `t_YYMMDDHHMMSS…` (validated in-tree, see predecessor). Board notes are
  not in this clone (`.gitignore:7-8` excludes `.superleader/`; the
  directory is absent), so claim/SEEN/READY/FIX seconds are written
  "not in clone" (NIC), never invented.
- **PLAN:** (1) stand-down re-check — allocated slug free, brief CHECK red
  first (grep exit 2, 2026-12-12T03:56:44Z); (2) verify squash equivalence
  of the subject commit by identity (subject, single-file diff, ancestor of
  main, blob at main == blob at commit); (3) rebuild the subject chain on
  named clocks and bound the unrecorded READY wait; (4) place the subject
  in the listed-24 cohort and in the full 25-commit wave; (5) rank lessons,
  winner first, with a falsifiable check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave29-landing-1212.md`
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
(`studies/git39-wave27-landing-1212.md:50-54`).

## Question

What can a clone actually prove about git39's row landing at
2026-12-12T03:28:57Z (tier B), and which ranked rule keeps the next
25-flip wave auditable? One-sentence answer: **identity PASS — commit
`a7e3029178fb` (2026-12-12T03:25:04Z, tier M) is the row's single-file work,
ancestor of main with the identical blob at main; the listed 24 drained in
exact commit order (lag 200-233 s, mean landed gap 2.87 s), the subject is
5th of those 24 landed and 5th by commit among all 25 — but its
claim/SEEN/READY/FIX seconds are NIC in clone, so its READY wait is only
bounded (0 s, 3222 s], and first-try vs FIX-rounds is unrecorded here.**

## Prior work read (cite, not duplicate)

- **Subject's own landed study** (`studies/git39-wave27-landing-1212.md`,
  commit `a7e3029`): the 02:27-wave audit of the predecessor row, landed
  content of the subject row itself. This study adds only that study's own
  landing chain in the 03:28 wave; its 02:27 numbers are not reused below.
- **Wave25 landing template** (`studies/git37-wave25-landing-1212.md`,
  2026-12-12): M/B/NIC grading per gate leg, position stated
  "of enumerated, never of the full wave" — rule reused verbatim in
  substance below.
- **Land gate** (`superleader/land_gate.py:110-159`, commit `2bc5454`,
  2026-12-09): newest READY decides; SEEN between previous READY and it
  (or earlier same-sha); no FIX after; READY sha prefix-matches head.
  No `burst_lander` implementation exists in this clone, so hub seconds
  stay tier B and are never upgraded.

## Evidence (freeze times stated; tiers M = git-recomputed 2026-12-12, B = brief/hub, NIC = not in clone)

Freezes: wave window 2026-12-12T03:28:45Z-03:29:55Z, 25 flips (B, brief);
leader probe 2026-12-12T03:40:27Z, OPEN=0 for the 24 allocation seats (B,
brief); this replay at main `a6574fd` 2026-12-12T03:53:11Z (M); stand-down
re-check 2026-12-12T03:56:44Z, allocated slug absent, brief CHECK red
(grep exit 2).

| # | Chain step / cohort | Timestamp / value | Tier | Evidence |
|---|---|---|---|---|
| E1 | Subject filing, row `t_261212023515dea0e6` (seat git39) | 2026-12-12T02:35:15Z, id-decoded | M (decode) | `git log --grep=t_261212023515dea0e6` -> exactly one commit `a7e3029` (this run) |
| E2 | claim/SEEN -> READY note chain (branch/sha at/by, FIX rounds) | seconds not in clone | NIC (form M, `land_gate.py:110-159`) | `.superleader/` absent, `.gitignore:7-8`; no READY second is quoted anywhere in-tree |
| E3 | Subject landed commit `a7e3029178fb`, "SL-GOAL study git39-wave27-landing-1212 [fill20] (burst agent git39, row t_261212023515dea0e6)", parent `dbba457` | committer 2026-12-12T03:25:04Z (`2026-12-11T22:25:04-05:00`) | M | `git show a7e3029` (this run); single file `studies/git39-wave27-landing-1212.md`, 207 insertions |
| E4 | Squash equivalence of E3 | blob `4210f13641de` identical at commit and at main `a6574fd`; `git diff a7e3029 main -- <file>` = 0 lines; `a7e3029` is ancestor of main | M | `git rev-parse`, `merge-base --is-ancestor` (this run). The brief allocation prints no LANDED sha string to string-compare, so equivalence is proven by identity + blob, never by clock proximity |
| E5 | Hub LANDED flip, subject | 2026-12-12T03:28:57Z | B (brief allocation, git39) | Intervals derived M+B: filing->commit 2989 s; commit->LANDED 233 s; filing->LANDED 3222 s; READY wait only bounded (0 s, 3222 s] — filing age is the ceiling, 233 s is not a floor |
| E6 | Listed-24 cohort (24 allocation LANDED seconds vs 24 git commits) | LANDED span 2026-12-12T03:28:45Z (git36, first) - 03:29:51Z (git24, last listed) = 66 s; commit span 03:24:53Z-03:26:31Z = 98 s; commit->LANDED lag 200-233 s; landed gaps min 2 s / max 3 s / mean 2.87 s (66/23) | M+B (script, this run) | Commit order == landed order for all 24 listed (git36, git13, git26, git49, **git39 5th**, git23, git1, git37, git35, git38, git34, git46, git33, git32, git43, git27, git28, git21, git30, git40, git50, git25, git22, git24); every commit is a single file on main |
| E7 | Full 25-commit wave on main | exactly 25 commits 2026-12-12T03:24:53Z-03:26:33Z (100 s); the 1 not in the allocation: git6 `8818f13` 03:26:33Z, row `t_2612120253140d8cbe`, single file `skills/superleader/references/fleet-health-doctor.md` | M | `git log main` window count 25 (this run); next main commit is `405c3d3` at 03:33:12Z. Subject is 5th by commit; its landed position among all 25 is **not** stated — the unlisted LANDED second is not carried by the brief (wave end 03:29:55Z is B for the wave, not assigned to a seat) |
| E8 | Filing cohorts inside the listed 24 | 11 rows filed 2026-12-12T02:24:27Z-02:24:53Z: filing->LANDED 3842-3896 s; 12 rows filed 02:34:53Z-02:35:17Z: filing->LANDED 3222-3291 s; git1 alone filed 02:52:50Z: filing->LANDED 2172 s | M+B (id decode x brief, script) | Filing age did not order the drain: the 02:24 cohort (oldest filings, e.g. git49 3842 s, git32 3896 s) is interleaved with the 02:35 cohort from 1st to 21st landed; commit order did (E6) |
| E9 | Other open rows at brief freeze | 7 READY rows still await verdicts (git2/git3/git4/git5/git7/git8/git29) at probe 2026-12-12T03:40:27Z (B, brief); git15 pause applied, FIX landed on fleet main `405c3d3`, proof pending next burst run — evidence only; HELP-blocked 7 still blocked, incl. separate blocked rows for git13/git21/git28 seats that landed *different* rows in this wave | B (brief, "Other open rows") | Cited at brief state only; none of these rows is touched or upgraded by this study. git39 appears in neither list |

Derived arithmetic (script, 2026-12-12): 2989 = 03:25:04 − 02:35:15;
233 = 03:28:57 − 03:25:04; 3222 = 2989 + 233; subject offset in listed
window 12 s after 03:28:45Z, 54 s before 03:29:51Z; 66 = 03:29:51 − 03:28:45;
listed-24 lag min 200 s (git24) / max 233 s (8 rows at 233 s incl. subject).

Proven math (flagged, any age, not counted in the >=5 dated sources):
commit order == landed order for the listed 24 proves order for those 24
only — the unlisted flip's LANDED second could sit anywhere, so "5th of
25 landed" would be invented; endpoints bound a range (READY wait in
(0 s, 3222 s]), never a distribution, and never a READY second.

## Findings

1. **Squash equivalence: PASS-ID, not string-matched.** The allocation
   prints no LANDED sha, so equivalence rests on identity: subject names
   seat + row id, diff is exactly the allocated predecessor file (207
   insertions, 1 file), the commit is an ancestor of main, and the blob
   at main is byte-identical (`4210f13641de`, diff 0 lines, E3/E4). No
   wrong-sha or wrong-file land hides in this row.
2. **The wave drained in commit order.** For the listed 24, commit order
   == landed order exactly, lag 200-233 s — a ~2.9 s-per-flip drain of a
   98 s listed commit burst (E6). Position inside the wave is drain
   residue: git39's 5th-of-24 carries no speed or eligibility information
   (2-3 s steps = ~0.1% of its 3222 s filing span).
3. **Denominators must travel.** git39 is 5th of 24 listed landed, 5th
   by commit of the full 25 (E6/E7), and 12 s into the 66 s listed
   window. Only the first and third are brief-supported landing claims;
   the second is a commit claim. "5th of the wave" without "listed" is
   wrong by the 1 unlisted flip (git6 commit `8818f13`).
4. **No READY wait, no FIX-round count — bounded, not pointed.** The
   claim/SEEN/READY/FIX seconds are NIC (E2): first-try vs FIX-rounds
   for this row is unrecorded in clone, and READY->LANDED is only
   (0 s, 3222 s]. Gate legs remain reconstructable as a required proof
   set (`land_gate.py:110-159`) but not observable after the fact —
   the same verdict the wave27 predecessor reached 2026-12-12.
5. **Filing age did not order anything.** The 02:24 cohort waited
   3842-3896 s filing->LANDED vs 3222-3291 s for the 02:35 cohort and
   2172 s for git1, yet all three interleaved in commit order throughout
   (E8). Any age-based escalation at a fixed minute mark would have
   misordered this wave.
6. **Other-open-rows state is freeze-bound (E9).** The 7 READY verdicts,
   the git15 FIX proof-pending state, and the HELP-blocked rows are
   brief-tier-B at the 2026-12-12T03:40:27Z probe; seats git13/git21/git28
   landed *different* rows in this wave while their blocked rows stay
   separate. Pooling them would double-count.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha), SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. Cost proven again
   2026-12-12: for the subject row every hub leg is NIC forever; only
   commit `a7e3029` survives. Falsifiable check: at the next sweep,
   every landed row's gate legs are readable from the note chain in
   clone, or the capture step is named missing.
2. **Verify squash by identity + blob, never by sha string or clock.**
   PASS-ID = subject names seat+row, single-file diff matches the
   allocation, commit is ancestor of main, blob at main == blob at
   commit (E4). A lag that "looks right" (233 s here) proves nothing.
3. **State the denominator and the clock pair on every wave claim.**
   "5th of 24 listed landed, 5th commit of 25, filing->LANDED 3222 s,
   commit->LANDED 233 s, READY wait (0 s, 3222 s]" — five numbers, four
   clocks, no bare ordinal, no filing age sold as a wait.
4. **Grade landings in three totals, never merged:** git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). This row:
   PASS-ID / NIC / NIC. One "verified" word would hide exactly that.
5. **Keep other-open-rows claims freeze-stamped.** READY/HELP/FIX-pending
   counts are probe-time readings (2026-12-12T03:40:27Z, B); seats
   landing one row while blocked on another is normal, not a
   contradiction, and must be printed as two rows, not one seat state.

## Sources

Reference date for this study: 2026-12-12. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief — wave window 03:28:45Z-03:29:55Z, 25 flips, probe freeze 03:40:27Z, 24 allocation LANDED seconds incl. subject 03:28:57Z, other-open-rows state | 2026-12-12 | row `t_261212034110b27b45` brief, allocation git39 (brief-supplied) | tool (60d) |
| 2 | tool: subject landed commit and squash identity — `a7e3029178fb`, single file, blob `4210f13641de` at commit and at main, ancestor of `a6574fd` | 2026-12-12 | `git show a7e3029`; `git rev-parse` (this run) | tool (60d) |
| 3 | tool: predecessor study (the landed content itself) — 02:27-wave clocks, M/B/NIC legs | 2026-12-12 | `studies/git39-wave27-landing-1212.md` (commit `a7e3029`) | tool (60d) |
| 4 | tool: wave25 landing template — M/B/NIC legs, "of enumerated, never of the full wave" | 2026-12-12 | `studies/git37-wave25-landing-1212.md` | tool (60d) |
| 5 | tool: listed-24 + full-25 commit replay — order equality, lag 200-233 s, 25 main commits 03:24:53Z-03:26:33Z | 2026-12-12 | `git log --all` x brief table (script, this run) | tool (60d) |
| 6 | tool: land gate decide — newest READY + SEEN-before + no FIX after + sha prefix | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool (60d) |
| 7 | tool: waiting-row reader — newest-note READY older than 30 min default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool (60d) |
| 8 | method: READY-to-LANDED latency distribution from a prior landing wave — wave-quantized waits | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (commit `e5d9399`) | method (2y) |

8 dated sources (S1-S7 tool within 60d, S8 method within 2y), satisfying
the >=5 requirement; proven math flagged above is not counted.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave29-landing-1212.md`
  — exact count quoted in the row READY note; must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/git39-wave29-landing-1212.md`
  — exits 0, no STALE line (8 dated sources, 2026-12-08 to 2026-12-12).
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in final line.
- Intervals and cohort order recomputed by script 2026-12-12:
  2989 / 233 / 3222 s; listed-24 lag 200-233 s; 25 main commits in window.
- Diff vs base lists only `studies/git39-wave29-landing-1212.md` (harness
  `opencode.json` edit excluded, never staged).
