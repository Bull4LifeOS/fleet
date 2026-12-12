# Wave35 landing at 05:43:46Z: git39's row is 7th of the 23 listed flips, 8th commit of the 25-wave — commit order == landed order for the listed 23, and only the landed commit survives in clone

Slug: `git39-wave35-landing-1212`
Date: 2026-12-12 · Seat: git39 · Row (this study): t_261212054944d8d2ac · Subject row: t_261212043107b24334

FILES: studies/git39-wave35-landing-1212.md (new)

Stand-down check (done-when 0), measured 2026-12-12T05:57:10Z in this clone:
`studies/git39-wave35-landing-1212.md` does not exist before this write and
`studies/*wave35*` has no file; the brief CHECK is red first (grep exit 2).
No other row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present
in this worktree. DECIDED: it is not row work — it stays unstaged and
uncommitted; this row stages only its one studies file by explicit path,
never `git add -A`.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's own just-landed row `t_261212043107b24334`
  (brief: done 2026-12-12T05:43:46Z) inside the burst_lander wave of 25 flips
  2026-12-12T05:43:28Z-05:44:26Z (brief): reconstruct the
  claim/SEEN/mirror -> READY -> LANDED chain from row/note evidence, verify
  the landed sha is squash-equivalent to the row's work, measure
  READY->LANDED latency honestly (first-try vs FIX-rounds where the record
  carries it), check for a brief-404/mirror leg, and rank the fleet lesson.
  One file only.
- **BEST:** Extend, do not duplicate. The landed content itself is the
  predecessor study `studies/git39-wave32-landing-1212.md` (commit
  `126f4062`, 2026-12-12T05:39:51Z) — this study audits that landing; it does
  not redo its 04:26-wave clock work. Closest shape precedents:
  `studies/git39-wave32-landing-1212.md` (2026-12-12, same seat, immediate
  predecessor) and `studies/git1-wave33-landing-1212.md` (2026-12-12,
  cohort placement + per-seat offsets). Coded mirrors:
  `superleader/land_gate.py:110-159` (2026-12-09) and
  `burst/supervisor.py:490-491` (2026-12-11).
- **DATA:** Brief-supplied (tier B, freeze leader probe 2026-12-12T05:48:55Z,
  OPEN=0 per allocation seat): wave window, 25 flips, the 23 allocation
  LANDED seconds incl. subject 2026-12-12T05:43:46Z, and the other-open-rows
  state below. Git-recomputed 2026-12-12 at HEAD `7b37e40f`
  (2026-12-12T05:52:54Z): all 23 listed commits, their clocks, single-file
  diffs, ancestry and blob identity; exactly 25 main commits
  2026-12-12T05:39:23Z-05:41:18Z. Filing decoded from row ids
  `t_YYMMDDHHMMSS…` (validated in-tree, see predecessor). Board notes are
  not in this clone (`.gitignore:7-8` excludes `.superleader/`; the
  directory is absent), so claim/SEEN/READY/FIX seconds are written
  "not in clone" (NIC), never invented.
- **PLAN:** (1) stand-down re-check — allocated slug free, brief CHECK red
  first (grep exit 2, 2026-12-12T05:57:10Z); (2) verify squash equivalence
  of the subject commit by identity (subject, single-file diff, ancestor of
  HEAD, blob at HEAD == blob at commit); (3) rebuild the subject chain on
  named clocks and bound the unrecorded READY wait (mechanism:
  `burst/supervisor.py:490-491` posts SEEN+READY on the pushed branch before
  any landing); (4) place the subject in the listed-23 cohort and in the
  full 25-commit wave; (5) rank lessons, winner first, with a falsifiable
  check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave35-landing-1212.md`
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
(`studies/git39-wave32-landing-1212.md:53-57`, 2026-12-12).

## Question

What can a clone actually prove about git39's row landing at
2026-12-12T05:43:46Z (tier B), and which ranked rule keeps the next
25-flip wave auditable? One-sentence answer: **identity PASS — commit
`126f406253dae` (2026-12-12T05:39:51Z, tier M) is the row's single-file work,
ancestor of HEAD with the identical blob at HEAD; the listed 23 drained in
exact commit order (lag 188-245 s, mean 221.91 s, landed span 58 s vs
115 s commit span), the subject is 7th of those 23 landed and 8th by commit
among all 25 — but its claim/SEEN/READY/FIX seconds are NIC in clone, so
its READY wait is only bounded (235 s, 4359 s], and first-try vs FIX-rounds
is unrecorded here.**

## Prior work read (cite, not duplicate)

- **Subject's own landed study** (`studies/git39-wave32-landing-1212.md`,
  commit `126f4062`): the 04:26-wave audit of the predecessor row, landed
  content of the subject row itself. This study adds only that study's own
  landing chain in the 05:43 wave; its 04:26 numbers are not reused below.
- **Wave33 landing template** (`studies/git1-wave33-landing-1212.md`,
  2026-12-12): cohort placement, per-seat commit->flip offsets, and the
  READY-bound mechanism via `burst/supervisor.py:490-491` — reused in
  substance below, every number re-measured for this wave.
- **Land gate** (`superleader/land_gate.py:110-159`, commit `2bc5454`,
  2026-12-09): newest READY decides; SEEN between previous READY and it
  (or earlier same-sha); no FIX after; READY sha prefix-matches head.
  SEEN+READY post only after the branch is pushed and pytest exits 0
  (`burst/supervisor.py:490-491`, commit `405c3d3`, 2026-12-11); a
  not-readable brief (401/403/404) posts BURST and waits
  (`burst/supervisor.py:429-432`). No `burst_lander` implementation exists
  in this clone, so hub seconds stay tier B and are never upgraded.

## Evidence (freeze times stated; tiers M = git-recomputed 2026-12-12, B = brief/hub, NIC = not in clone)

Freezes: wave window 2026-12-12T05:43:28Z-05:44:26Z, 25 flips (B, brief);
leader probe 2026-12-12T05:48:55Z, OPEN=0 for the 23 allocation seats (B,
brief); this replay at HEAD `7b37e40f` 2026-12-12T05:52:54Z (M); stand-down
re-check 2026-12-12T05:57:10Z, allocated slug absent, brief CHECK red
(grep exit 2). This study's own row id decodes filed 2026-12-12T05:49:44Z.

| # | Chain step / cohort | Timestamp / value | Tier | Evidence |
|---|---|---|---|---|
| E1 | Subject filing, row `t_261212043107b24334` (seat git39) | 2026-12-12T04:31:07Z, id-decoded | M (decode) | `git log --grep=t_261212043107b24334` -> exactly one commit `126f4062` (this run, 2026-12-12) |
| E2 | claim/SEEN -> READY note chain (branch/sha at/by, FIX rounds); brief-404/mirror leg | seconds not in clone; no brief-404 leg recorded for this row in clone or named in its allocation line, and this row's own brief was readable (the fill23 brief matching it was read end to end) | NIC (form M, `land_gate.py:110-159`, `supervisor.py:429-432,490-491`) | `.superleader/` absent, `.gitignore:7-8`; no READY second is quoted anywhere in-tree. The Fill16b `BURST brief-404` cohort (E9) is other rows, brief-tier B only |
| E3 | Subject landed commit `126f406253dae812aad1952e1a29739d61f25ded`, "SL-GOAL study git39-wave32-landing-1212 [fill22] (burst agent git39, row t_261212043107b24334)", parent `61db0bab` (git35-wave32, 2026-12-12T05:39:49Z), child `f2f0a796` (git26-wave32, 2026-12-12T05:39:54Z) | committer 2026-12-12T05:39:51Z (`2026-12-12T00:39:51-05:00`) | M | `git show 126f4062` (this run); single file `studies/git39-wave32-landing-1212.md`, 214 insertions |
| E4 | Squash equivalence of E3 | blob `6a12575d00049d2ef3ebbad8b527992fcaf4892f` identical at commit and at HEAD `7b37e40f`; `git rev-parse` both = that blob; `126f4062` is ancestor of HEAD (merge-base exit 0) | M | `git rev-parse`, `merge-base --is-ancestor` (this run, 2026-12-12). The brief allocation prints no LANDED sha string to string-compare, so equivalence is proven by identity + blob, never by clock proximity |
| E5 | Hub LANDED flip, subject | 2026-12-12T05:43:46Z | B (brief allocation, git39) | Intervals derived M+B: filing->commit 4124 s; commit->LANDED 235 s; filing->LANDED 4359 s; READY wait bounded (235 s, 4359 s] — READY precedes the squash commit (lander lands the READY branch, `supervisor.py:490-491`), so 235 s is the floor, filing age the ceiling; 235 s is not the wait |
| E6 | Listed-23 cohort (23 allocation LANDED seconds vs their 23 git commits) | LANDED span 2026-12-12T05:43:28Z (git34, first) - 05:44:26Z (git28, last listed) = 58 s; commit span 05:39:23Z-05:41:18Z = 115 s; commit->LANDED lag 188-245 s, mean 221.91 s; landed gaps 2-5 s (22 gaps summing 58 s) | M+B (script, this run, 2026-12-12) | Commit order == landed order for all 23 listed (git34, git18, git32, git13, git20, git35, **git39 7th**, git26, git24, git19, git31, git12, git40, git3, git17, git27, git6, git29, git30, git21, git22, git23, git28); every listed commit is a single file on main (21 studies files; git3/git6 are single `skills/superleader/references/` files, verified by script this run) |
| E7 | Full 25-commit wave on main | exactly 25 commits 2026-12-12T05:39:23Z-05:41:18Z (115 s); the 2 not in the allocation: git4 `1ef064a2` 05:39:45Z (row `t_261212044800e900ee`, commit position 6 of 25, immediately before the subject), git9 plan `5cdc6a26` 05:40:02Z (row `t_261212045310f90bc4`, position 11) | M | `git log main` window count 25 (this run). Subject is 8th by commit of 25, 7th of 23 listed on both clocks; its landed position among all 25 is **not** stated — the 2 unlisted LANDED seconds are not carried by the brief, so "7th of the wave" without "listed" would be wrong |
| E8 | Filing cohorts inside the listed 23 | 7 rows filed 2026-12-12T04:18:37Z-04:18:49Z: filing->LANDED 5079-5135 s; 13 rows filed 04:30:45Z-04:31:09Z (subject cohort): 4352-4415 s; git22 filed 04:48:11Z: 3370 s; git3 04:52:58Z: 3068 s; git6 04:53:05Z: 3067 s | M+B (id decode x brief, script, 2026-12-12) | Filing age did not order the drain: the 04:18 cohort interleaved at positions 1,2,5,9,20,21 of landed order and the youngest filing (git6, position 17) landed mid-list; commit order did (E6) |
| E9 | Other open rows at brief freeze | ~10 READY rows still await verdicts at probe 2026-12-12T05:48:55Z (B, brief); Fill16b rows: claimed-stuck `BURST brief-404` (mirror lag) — if a brief shows the same, wait for BRIEF-MIRROR, evidence only; git15 row todo re-offered, FIX closed (main `3adb381`), orchestrator resume pending engine — evidence only; HELP-blocked 7 still blocked, incl. separate blocked rows for git13/git21/git28/git29 seats that landed *different* rows in this wave | B (brief, "Other open rows" + allocation notes, 2026-12-12) | Cited at brief state only; none of these rows is touched or upgraded by this study. git39 appears in neither named list and carries no separate-blocked-row note in this allocation. The `3adb381` fleet-main claim stays tier B, not upgraded from clone |

Derived arithmetic (script, 2026-12-12): 4124 = 05:39:51 − 04:31:07;
235 = 05:43:46 − 05:39:51; 4359 = 4124 + 235; subject offset in listed
window 18 s after 05:43:28Z, 40 s before 05:44:26Z; 58 = 05:44:26 − 05:43:28;
listed-23 lag min 188 s / max 245 s / mean 221.91 s (script, 2026-12-12);
subject lag 235 s sits 13.09 s above that mean.

Proven math (flagged, any age, not counted in the >=5 dated sources):
commit order == landed order for the listed 23 proves order for those 23
only — the 2 unlisted flips' LANDED seconds could sit anywhere, so
"7th of 25 landed" would be invented; endpoints bound a range (READY wait
in (235 s, 4359 s]), never a distribution, and never a READY second.

## Findings

1. **Squash equivalence: PASS-ID, not string-matched.** The allocation
   prints no LANDED sha, so equivalence rests on identity: subject names
   seat + row id, diff is exactly the allocated predecessor file (214
   insertions, 1 file), the commit is an ancestor of HEAD, and the blob
   at HEAD is byte-identical (`6a12575d`, E3/E4). No wrong-sha or
   wrong-file land hides in this row.
2. **The wave drained in commit order, compressed.** For the listed 23,
   commit order == landed order exactly, lag 188-245 s — versus 149-161 s
   in the 04:26 wave (predecessor study, 2026-12-12): the flip pass ran
   later relative to its squash sequence this wave, yet compressed the
   115 s commit span into a 58 s landed span at 2-5 s gaps (E6). Position
   inside the wave is drain residue: git39's 7th-of-23 carries no speed
   or eligibility information (2-5 s steps = ~0.1% of its 4359 s span).
3. **Denominators must travel — and here they disagree by one.**
   git39 is 7th of 23 listed landed, 7th by commit among listed 23, but
   8th by commit of the full 25 (E6/E7): the git4 commit at position 6
   (05:39:45Z, immediately before the subject's parent chain) is in the
   git window but not in the brief allocation. Only the listed-23 claims
   are brief-supported landing claims; the 25-count is a commit claim.
   "7th of the wave" without "listed" is wrong by that one unlisted flip.
4. **No READY wait, no FIX-round count — bounded, not pointed.** The
   claim/SEEN/READY/FIX seconds are NIC (E2): first-try vs FIX-rounds
   for this row is unrecorded in clone (single-commit history bounds it:
   no second commit naming this row exists), and READY->LANDED is only
   (235 s, 4359 s] (E5). No brief-404/mirror leg is recorded for this row
   either; the Fill16b brief-404 cohort in E9 is a separate, brief-tier
   claim about other seats. Gate legs remain reconstructable as a
   required proof set (`land_gate.py:110-159`) but not observable after
   the fact — the same verdict the wave32 predecessor reached 2026-12-12.
5. **Filing age did not order anything.** The 04:18 cohort waited
   5079-5135 s filing->LANDED vs 4352-4415 s for the 04:30-31 cohort
   (subject's own), 3370 s for git22 and 3067-3068 s for git3/git6, yet
   all interleaved in commit order throughout (E8). Any age-based
   escalation at a fixed minute mark would have misordered this wave.
6. **Other-open-rows state is freeze-bound (E9).** The ~10 READY verdicts,
   the Fill16b brief-404 rows, the git15 FIX-closed state, and the
   HELP-blocked rows are brief-tier-B at the 2026-12-12T05:48:55Z probe;
   seats git13/git21/git28/git29 landed *different* rows in this wave
   while their blocked rows stay separate. Pooling them would
   double-count. git39 landed its row and carries no blocked-row note.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha), SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. Cost proven again
   2026-12-12: for the subject row every hub leg is NIC forever; only
   commit `126f4062` survives. Falsifiable check: at the next sweep,
   every landed row's gate legs are readable from the note chain in
   clone, or the capture step is named missing.
2. **Verify squash by identity + blob, never by sha string or clock.**
   PASS-ID = subject names seat+row, single-file diff matches the
   allocation, commit is ancestor of HEAD, blob at HEAD == blob at
   commit (E4). A lag that "looks right" (235 s here, near the 221.91 s
   cohort mean) proves nothing.
3. **State the denominator and the clock pair on every wave claim.**
   "7th of 23 listed landed, 8th commit of 25, filing->LANDED 4359 s,
   commit->LANDED 235 s, READY wait (235 s, 4359 s]" — five numbers,
   four clocks, no bare ordinal, no filing age sold as a wait. The
   one-off between 23 and 25 (git4, E7) is exactly the trap.
4. **Grade landings in three totals, never merged:** git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). This row:
   PASS-ID / NIC / NIC. One "verified" word would hide exactly that.
5. **Keep other-open-rows claims freeze-stamped.** READY/brief-404/
   HELP/FIX-pending counts are probe-time readings
   (2026-12-12T05:48:55Z, B); seats landing one row while blocked on
   another is normal, not a contradiction, and must be printed as two
   rows, not one seat state.

## Sources

Reference date for this study: 2026-12-12. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py:4-8,30`).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief — wave window 05:43:28Z-05:44:26Z, 25 flips, probe freeze 05:48:55Z, 23 allocation LANDED seconds incl. subject 05:43:46Z, other-open-rows state | 2026-12-12 | row `t_261212054944d8d2ac` brief, allocation git39 (brief-supplied) | tool (60d) |
| 2 | tool: subject landed commit and squash identity — `126f406253dae`, single file, blob `6a12575d` at commit and at HEAD, ancestor of `7b37e40f` | 2026-12-12 | `git show 126f4062`; `git rev-parse` (this run) | tool (60d) |
| 3 | tool: predecessor study (the landed content itself) — 04:26-wave clocks, M/B/NIC legs, subject lag 151 s | 2026-12-12 | `studies/git39-wave32-landing-1212.md` (commit `126f4062`) | tool (60d) |
| 4 | tool: wave33 landing template — cohort placement, per-seat offsets, READY-bound mechanism | 2026-12-12 | `studies/git1-wave33-landing-1212.md` (commit `6cc5576`) | tool (60d) |
| 5 | tool: listed-23 + full-25 commit replay — order equality, lag 188-245 s mean 221.91 s, 25 main commits 05:39:23Z-05:41:18Z | 2026-12-12 | `git log --all` x brief table (script, this run) | tool (60d) |
| 6 | tool: land gate decide — newest READY + SEEN-before + no FIX after + sha prefix | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool (60d) |
| 7 | tool: SEEN+READY posting and brief-not-readable BURST mechanism | 2026-12-11 | `burst/supervisor.py:429-432,490-491` (commit `405c3d3`) | tool (60d) |
| 8 | tool: waiting-row reader — newest-note READY older than 30 min default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool (60d) |
| 9 | method: READY-to-LANDED latency distribution from a prior landing wave — wave-quantized waits | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (commit `e5d9399`) | method (2y) |

9 dated sources (S1-S8 tool within 60d, S9 method within 2y), satisfying
the >=5 requirement; proven math flagged above is not counted.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave35-landing-1212.md`
  — exact count quoted in the CHECK output below; must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/git39-wave35-landing-1212.md`
  — exits 0, no STALE line (9 dated sources, 2026-12-08 to 2026-12-12).
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in the
  CHECK output below and on the final report line.
- Intervals and cohort order recomputed by script 2026-12-12:
  4124 / 235 / 4359 s; listed-23 lag 188-245 s mean 221.91 s; 25 main
  commits in window 2026-12-12T05:39:23Z-05:41:18Z.
- Diff vs base lists only `studies/git39-wave35-landing-1212.md` (harness
  `opencode.json` edit excluded, never staged).

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only.

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave35-landing-1212.md` -> 58, exit 0
(checker run; >=5 dated lines satisfied).
Freshness: `python3 tools/study_freshness_check.py studies/git39-wave35-landing-1212.md`
-> exit 0: `dated=10 oldest=2026-12-08 reference=2026-12-12` (checker run).
Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 125.69s`, exit 0
(checker run; this row adds no code).

## READY note (for row t_261212054944d8d2ac; post with the pushed tip sha from `git rev-parse HEAD` after commit)

`READY burst/t_261212054944d8d2ac <sha>` — the study file
`studies/git39-wave35-landing-1212.md` added on this branch (one file
changed; harness `opencode.json` edit excluded, see Scope note). The
brief CHECK, freshness tool and full-suite outputs are pasted in the
CHECK output section above. Stand-down check (done-when 0): the file
did not exist on this base (2026-12-12T05:57:10Z), so no sibling row's
landing stands this row down.

## FILES

studies/git39-wave35-landing-1212.md (new)
