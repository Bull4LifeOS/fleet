# Wave32 landing at 04:26:59Z: git39's row is 6th of the 22 listed flips, 6th commit of the 25-wave — commit order == landed order for the listed 22, and only the landed commit survives in clone

Slug: `git39-wave32-landing-1212`
Date: 2026-12-12 · Seat: git39 · Row: t_261212043107b24334 · Subject row: t_261212034110b27b45

FILES: studies/git39-wave32-landing-1212.md (new)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's own just-landed row `t_261212034110b27b45`
  (brief: done 2026-12-12T04:26:59Z) inside the burst_lander wave of 25 flips
  2026-12-12T04:26:47Z-04:27:41Z (brief): reconstruct the
  claim/SEEN -> READY -> LANDED chain from row/note evidence, verify the
  landed sha is squash-equivalent to the row's work, measure
  READY->LANDED latency honestly (first-try vs FIX-rounds where the record
  carries it), check for a brief-404/mirror leg, and rank the fleet lesson.
  One file only.
- **BEST:** Extend, do not duplicate. The landed content itself is the
  predecessor study `studies/git39-wave29-landing-1212.md` (commit
  `95fc788`, 2026-12-12T04:24:28Z) — this study audits that landing; it does
  not redo its 03:28-wave clock work. Closest shape precedent:
  `studies/git39-wave29-landing-1212.md` (2026-12-12, same seat, immediate
  predecessor) and `studies/git37-wave25-landing-1212.md` (2026-12-12,
  tier-graded legs). Coded mirror: `superleader/land_gate.py:110-159`
  (2026-12-09).
- **DATA:** Brief-supplied (tier B, freeze leader probe 2026-12-12T04:30:34Z,
  OPEN=0 per allocation seat): wave window, 25 flips, the 22 allocation
  LANDED seconds incl. subject 2026-12-12T04:26:59Z, and the other-open-rows
  state below. Git-recomputed 2026-12-12 at HEAD `f4ea304` (committer
  2026-12-12T04:53:05Z): all 22 listed commits, their committer clocks,
  single-file diffs, ancestry and blob identity; exactly 25 main commits
  2026-12-12T04:24:18Z-04:25:00Z. Filing decoded from row ids
  `t_YYMMDDHHMMSS…` (validated in-tree, see predecessor). Board notes are
  not in this clone (`.gitignore:7-8` excludes `.superleader/`; the
  directory is absent), so claim/SEEN/READY/FIX seconds are written
  "not in clone" (NIC), never invented.
- **PLAN:** (1) stand-down re-check — allocated slug free, brief CHECK red
  first (grep exit 2, 2026-12-12T04:57:04Z); (2) verify squash equivalence
  of the subject commit by identity (subject, single-file diff, ancestor of
  HEAD, blob at HEAD == blob at commit); (3) rebuild the subject chain on
  named clocks and bound the unrecorded READY wait; (4) place the subject
  in the listed-22 cohort and in the full 25-commit wave; (5) rank lessons,
  winner first, with a falsifiable check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave32-landing-1212.md`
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
(`studies/git39-wave29-landing-1212.md:52-56`).

## Question

What can a clone actually prove about git39's row landing at
2026-12-12T04:26:59Z (tier B), and which ranked rule keeps the next
25-flip wave auditable? One-sentence answer: **identity PASS — commit
`95fc788ee170` (2026-12-12T04:24:28Z, tier M) is the row's single-file work,
ancestor of HEAD with the identical blob at HEAD; the listed 22 drained in
exact commit order (lag 149-161 s, mean landed gap 2.57 s), the subject is
6th of those 22 landed and 6th by commit among all 25 — but its
claim/SEEN/READY/FIX seconds are NIC in clone, so its READY wait is only
bounded (0 s, 2749 s], and first-try vs FIX-rounds is unrecorded here.**

## Prior work read (cite, not duplicate)

- **Subject's own landed study** (`studies/git39-wave29-landing-1212.md`,
  commit `95fc788`): the 03:28-wave audit of the predecessor row, landed
  content of the subject row itself. This study adds only that study's own
  landing chain in the 04:26 wave; its 03:28 numbers are not reused below.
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

Freezes: wave window 2026-12-12T04:26:47Z-04:27:41Z, 25 flips (B, brief);
leader probe 2026-12-12T04:30:34Z, OPEN=0 for the 22 allocation seats (B,
brief); this replay at HEAD `f4ea304` 2026-12-12T04:53:05Z (M); stand-down
re-check 2026-12-12T04:57:04Z, allocated slug absent, brief CHECK red
(grep exit 2).

| # | Chain step / cohort | Timestamp / value | Tier | Evidence |
|---|---|---|---|---|
| E1 | Subject filing, row `t_261212034110b27b45` (seat git39) | 2026-12-12T03:41:10Z, id-decoded | M (decode) | `git log --grep=t_261212034110b27b45` -> exactly one commit `95fc788` (this run) |
| E2 | claim/SEEN -> READY note chain (branch/sha at/by, FIX rounds); brief-404/mirror leg | seconds not in clone; no brief-404 leg recorded for this row in clone, and this row's own brief was readable from the start | NIC (form M, `land_gate.py:110-159`) | `.superleader/` absent, `.gitignore:7-8`; no READY second is quoted anywhere in-tree. The Fill16 `BURST brief-404` cohort (E9) is other rows, brief-tier B only |
| E3 | Subject landed commit `95fc788ee170`, "SL-GOAL study git39-wave29-landing-1212 [fill24b] (burst agent git39, row t_261212034110b27b45)", parent `10432f7` | committer 2026-12-12T04:24:28Z (`2026-12-11T23:24:28-05:00`) | M | `git show 95fc788` (this run); single file `studies/git39-wave29-landing-1212.md`, 206 insertions |
| E4 | Squash equivalence of E3 | blob `844445f5aa74` identical at commit and at HEAD `f4ea304`; `git diff 95fc788 HEAD -- <file>` = 0 lines; `95fc788` is ancestor of HEAD | M | `git rev-parse`, `merge-base --is-ancestor` (this run). The brief allocation prints no LANDED sha string to string-compare, so equivalence is proven by identity + blob, never by clock proximity |
| E5 | Hub LANDED flip, subject | 2026-12-12T04:26:59Z | B (brief allocation, git39) | Intervals derived M+B: filing->commit 2598 s; commit->LANDED 151 s; filing->LANDED 2749 s; READY wait only bounded (0 s, 2749 s] — filing age is the ceiling, 151 s is not a floor |
| E6 | Listed-22 cohort (22 allocation LANDED seconds vs 22 git commits) | LANDED span 2026-12-12T04:26:47Z (git32, first) - 04:27:41Z (git23, last listed) = 54 s; commit span 04:24:18Z-04:25:00Z = 42 s; commit->LANDED lag 149-161 s; landed gaps min 2 s / max 6 s / mean 2.57 s (54/21) | M+B (script, this run) | Commit order == landed order for all 22 listed (git32, git28, git45, git38, git31, **git39 6th**, git13, git43, git49, git50, git44, git26, git11, git40, git30, git27, git46, git25, git35, git29, git12, git23); every listed commit is a single studies file on main |
| E7 | Full 25-commit wave on main | exactly 25 commits 2026-12-12T04:24:18Z-04:25:00Z (42 s); the 3 not in the allocation: git8 plan `f392097` 04:24:37Z (2 docs files), git2 `cf2d564` 04:24:40Z, git9 plan `ab61862` 04:24:41Z | M | `git log main` window count 25 (this run). Subject is 6th by commit; its landed position among all 25 is **not** stated — the 3 unlisted LANDED seconds are not carried by the brief (wave end 04:27:41Z is B for the wave, not assigned to a seat) |
| E8 | Filing cohorts inside the listed 22 | 4 rows filed 2026-12-12T03:16:22Z-03:16:39Z: filing->LANDED 4213-4275 s; git31 alone filed 03:23:50Z: 3787 s; 16 rows filed 03:40:42Z-03:41:19Z: filing->LANDED 2745-2815 s; git29 alone filed 03:51:55Z: 2142 s | M+B (id decode x brief, script) | Filing age did not order the drain: the 03:16 cohort (e.g. git45 4213 s) landed 3rd of the listed 22, git29 (youngest filing) 20th, subject cohort interleaved throughout; commit order did (E6) |
| E9 | Other open rows at brief freeze | 11 READY rows still await verdicts at probe 2026-12-12T04:30:34Z (B, brief); Fill16: 16 claimed-stuck `BURST brief-404` (mirror lag) rows — evidence only; git15 WORKFLOW-PATCH proof landed, FIX closed (fleet main `3adb381`), orchestrator resume pending engine — evidence only; HELP-blocked 7 still blocked, incl. separate blocked rows for git13/git28/git29 seats that landed *different* rows in this wave | B (brief, "Other open rows") | Cited at brief state only; none of these rows is touched or upgraded by this study. git39 appears in neither named list. Note: in this clone `3adb381` is a hygiene commit at 2026-12-12T04:14:26Z, the parent base of the wave — the fleet-main claim stays tier B, not upgraded |

Derived arithmetic (script, 2026-12-12): 2598 = 04:24:28 − 03:41:10;
151 = 04:26:59 − 04:24:28; 2749 = 2598 + 151; subject offset in listed
window 12 s after 04:26:47Z, 42 s before 04:27:41Z; 54 = 04:27:41 − 04:26:47;
listed-22 lag min 149 s (git32/git28/git45/git38) / max 161 s (git12/git23).

Proven math (flagged, any age, not counted in the >=5 dated sources):
commit order == landed order for the listed 22 proves order for those 22
only — the 3 unlisted flips' LANDED seconds could sit anywhere after
position 10 by commit, so "6th of 25 landed" would be invented; endpoints
bound a range (READY wait in (0 s, 2749 s]), never a distribution, and
never a READY second.

## Findings

1. **Squash equivalence: PASS-ID, not string-matched.** The allocation
   prints no LANDED sha, so equivalence rests on identity: subject names
   seat + row id, diff is exactly the allocated predecessor file (206
   insertions, 1 file), the commit is an ancestor of HEAD, and the blob
   at HEAD is byte-identical (`844445f5aa74`, diff 0 lines, E3/E4). No
   wrong-sha or wrong-file land hides in this row.
2. **The wave drained in commit order.** For the listed 22, commit order
   == landed order exactly, lag 149-161 s — a ~2.6 s-per-flip drain of a
   42 s listed commit burst (E6). Position inside the wave is drain
   residue: git39's 6th-of-22 carries no speed or eligibility information
   (2-6 s steps = ~0.1% of its 2749 s filing span). The lag band is
   tighter than the 03:28 wave's 200-233 s, but it is a lander-clock
   interval, not a builder-speed measure.
3. **Denominators must travel.** git39 is 6th of 22 listed landed, 6th
   by commit of the full 25 (E6/E7), and 12 s into the 54 s listed
   window. Only the first and third are brief-supported landing claims;
   the second is a commit claim. "6th of the wave" without "listed" is
   wrong by the 3 unlisted flips (git8/git2/git9 commits, which sit at
   commit positions 11/13/14, after the subject).
4. **No READY wait, no FIX-round count — bounded, not pointed.** The
   claim/SEEN/READY/FIX seconds are NIC (E2): first-try vs FIX-rounds
   for this row is unrecorded in clone, and READY->LANDED is only
   (0 s, 2749 s]. No brief-404/mirror leg is recorded for this row
   either; the Fill16 brief-404 cohort in E9 is a separate, brief-tier
   claim about other seats. Gate legs remain reconstructable as a
   required proof set (`land_gate.py:110-159`) but not observable after
   the fact — the same verdict the wave29 predecessor reached 2026-12-12.
5. **Filing age did not order anything.** The 03:16 cohort waited
   4213-4275 s filing->LANDED vs 2745-2815 s for the 03:40-41 cohort,
   3787 s for git31 and 2142 s for git29, yet all interleaved in commit
   order throughout (E8). Any age-based escalation at a fixed minute
   mark would have misordered this wave.
6. **Other-open-rows state is freeze-bound (E9).** The 11 READY verdicts,
   the 16 Fill16 brief-404 rows, the git15 FIX-closed state, and the
   HELP-blocked rows are brief-tier-B at the 2026-12-12T04:30:34Z probe;
   seats git13/git28/git29 landed *different* rows in this wave while
   their blocked rows stay separate. Pooling them would double-count.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha), SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. Cost proven again
   2026-12-12: for the subject row every hub leg is NIC forever; only
   commit `95fc788` survives. Falsifiable check: at the next sweep,
   every landed row's gate legs are readable from the note chain in
   clone, or the capture step is named missing.
2. **Verify squash by identity + blob, never by sha string or clock.**
   PASS-ID = subject names seat+row, single-file diff matches the
   allocation, commit is ancestor of HEAD, blob at HEAD == blob at
   commit (E4). A lag that "looks right" (151 s here) proves nothing.
3. **State the denominator and the clock pair on every wave claim.**
   "6th of 22 listed landed, 6th commit of 25, filing->LANDED 2749 s,
   commit->LANDED 151 s, READY wait (0 s, 2749 s]" — five numbers, four
   clocks, no bare ordinal, no filing age sold as a wait.
4. **Grade landings in three totals, never merged:** git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). This row:
   PASS-ID / NIC / NIC. One "verified" word would hide exactly that.
5. **Keep other-open-rows claims freeze-stamped.** READY/brief-404/
   HELP/FIX-pending counts are probe-time readings
   (2026-12-12T04:30:34Z, B); seats landing one row while blocked on
   another is normal, not a contradiction, and must be printed as two
   rows, not one seat state.

## Sources

Reference date for this study: 2026-12-12. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py:30,65-77`).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief — wave window 04:26:47Z-04:27:41Z, 25 flips, probe freeze 04:30:34Z, 22 allocation LANDED seconds incl. subject 04:26:59Z, other-open-rows state | 2026-12-12 | row `t_261212043107b24334` brief, allocation git39 (brief-supplied) | tool (60d) |
| 2 | tool: subject landed commit and squash identity — `95fc788ee170`, single file, blob `844445f5aa74` at commit and at HEAD, ancestor of `f4ea304` | 2026-12-12 | `git show 95fc788`; `git rev-parse` (this run) | tool (60d) |
| 3 | tool: predecessor study (the landed content itself) — 03:28-wave clocks, M/B/NIC legs | 2026-12-12 | `studies/git39-wave29-landing-1212.md` (commit `95fc788`) | tool (60d) |
| 4 | tool: wave25 landing template — M/B/NIC legs, "of enumerated, never of the full wave" | 2026-12-12 | `studies/git37-wave25-landing-1212.md` | tool (60d) |
| 5 | tool: listed-22 + full-25 commit replay — order equality, lag 149-161 s, 25 main commits 04:24:18Z-04:25:00Z | 2026-12-12 | `git log --all` x brief table (script, this run) | tool (60d) |
| 6 | tool: land gate decide — newest READY + SEEN-before + no FIX after + sha prefix | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool (60d) |
| 7 | tool: waiting-row reader — newest-note READY older than 30 min default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool (60d) |
| 8 | method: READY-to-LANDED latency distribution from a prior landing wave — wave-quantized waits | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (commit `e5d9399`) | method (2y) |

8 dated sources (S1-S7 tool within 60d, S8 method within 2y), satisfying
the >=5 requirement; proven math flagged above is not counted.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave32-landing-1212.md`
  — exact count quoted in the row READY note; must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/git39-wave32-landing-1212.md`
  — exits 0, no STALE line (8 dated sources, 2026-12-08 to 2026-12-12).
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in final line.
- Intervals and cohort order recomputed by script 2026-12-12:
  2598 / 151 / 2749 s; listed-22 lag 149-161 s; 25 main commits in window.
- Diff vs base lists only `studies/git39-wave32-landing-1212.md` (harness
  `opencode.json` edit excluded, never staged).
