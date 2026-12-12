# Wave37 landing at 06:20:15Z: git39's row is 22nd of the 23 listed flips, 24th commit of the 25-commit segment — commit order == done order for the listed 23, and only the landed commit survives in clone

Slug: `git39-wave37-landing-1212`
Date: 2026-12-12 · Seat: git39 · Row (this study): t_261212062351d1628a · Subject row: t_261212054944d8d2ac

FILES: studies/git39-wave37-landing-1212.md (new)

Stand-down check (done-when 0), measured 2026-12-12T06:57:09Z in this clone:
`studies/git39-wave37-landing-1212.md` does not exist before this write and
`studies/*wave37*` has no file; the brief CHECK is red first (grep exit 2).
No other row landed this slug first. Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present
in this worktree. DECIDED: it is not row work — it stays unstaged and
uncommitted; this row stages only its one studies file by explicit path,
never `git add -A`.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's own just-landed row `t_261212054944d8d2ac`
  (brief: done_at 2026-12-12T06:20:15Z) inside the burst_lander wave of
  25+ flips 2026-12-12T06:18:08Z-06:20:17Z (brief, checker-counted):
  reconstruct the claim/SEEN/mirror -> READY -> LANDED chain from row/note
  evidence, verify the landed sha is squash-equivalent to the row's work,
  measure READY->LANDED latency honestly (first-try vs FIX-rounds where
  the record carries it), check for a brief-404/mirror leg, and rank the
  fleet lesson. One file only.
- **BEST:** Extend, do not duplicate. The landed content itself is the
  predecessor study `studies/git39-wave35-landing-1212.md` (commit
  `3cf525b`, committer 2026-12-12T06:15:35Z) — this study audits that
  landing; it does not redo its 05:43-wave clock work. Closest shape
  precedent: `studies/git39-wave35-landing-1212.md` (2026-12-12, same
  seat, immediate predecessor). Coded mirrors:
  `superleader/land_gate.py:110-159` (2026-12-09) and
  `burst/supervisor.py:429-432,490-491` (2026-12-11, commit `405c3d3`).
- **DATA:** Brief-supplied (tier B, freeze leader probe 2026-12-12T06:23:03Z,
  OPEN=0 per allocation seat): wave window, the 23 allocation done_at
  times incl. subject 2026-12-12T06:20:15Z, and the other-open-rows state
  below. Git-recomputed 2026-12-12 at HEAD `406e2828`
  (2026-12-12T06:53:20Z): all 23 listed commits, their clocks, single-file
  diffs, ancestry and blob identity; a 25-commit segment
  2026-12-12T06:09:55Z-06:15:43Z carrying the 23. Filing decoded from row
  ids `t_YYMMDDHHMMSS…` (validated in-tree, see predecessor). Board notes
  are not in this clone (`.gitignore:7-8` excludes `.superleader/`; the
  directory is absent), so claim/SEEN/READY/FIX seconds are written
  "not in clone" (NIC), never invented.
- **PLAN:** (1) stand-down re-check — allocated slug free, brief CHECK red
  first (grep exit 2, 2026-12-12T06:57:09Z); (2) verify squash equivalence
  of the subject commit by identity (subject, single-file diff, ancestor
  of HEAD, blob at HEAD == blob at commit); (3) rebuild the subject chain
  on named clocks and bound the unrecorded READY wait (mechanism:
  `burst/supervisor.py:490-491` posts SEEN+READY on the pushed branch
  before any landing); (4) place the subject in the listed-23 cohort, in
  the 25-commit segment, and against the post-probe continuation segment;
  (5) rank lessons, winner first, with a falsifiable check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave37-landing-1212.md`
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
(`studies/git39-wave35-landing-1212.md:66-70`, 2026-12-12).

## Question

What can a clone actually prove about git39's row landing at
2026-12-12T06:20:15Z (tier B), and which ranked rule keeps the next
25-flip wave auditable? One-sentence answer: **identity PASS — commit
`3cf525b` (2026-12-12T06:15:35Z, tier M) is the row's single-file work,
ancestor of HEAD with the identical blob at HEAD; the listed 23 drained
in exact commit order (lag 274-493 s, mean 372.78 s, done span 129 s vs
348 s commit span), the subject is 22nd of those 23 and 24th by commit
of the 25-commit segment — but its claim/SEEN/READY/FIX seconds are NIC
in clone, so its READY wait is only bounded, and first-try vs FIX-rounds
is unrecorded here.**

## Prior work read (cite, not duplicate)

- **Subject's own landed study** (`studies/git39-wave35-landing-1212.md`,
  commit `3cf525b`): the 05:43-wave audit of the predecessor row, landed
  content of the subject row itself. This study adds only that study's
  own landing chain in the 06:18-06:20 wave; its 05:43 numbers are not
  reused below except where a comparison is labelled.
- **Wave32 predecessor** (`studies/git39-wave32-landing-1212.md`,
  commit `126f4062`, 2026-12-12): the 04:26-wave audit the wave35 study
  built on; same NIC verdict on hub legs.
- **Land gate** (`superleader/land_gate.py:110-159`, commit `2bc5454`,
  2026-12-09): newest READY decides; SEEN between previous READY and it
  (or earlier same-sha); no FIX after; READY sha prefix-matches head.
  SEEN+READY post only after the branch is pushed and pytest exits 0
  (`burst/supervisor.py:490-491`, commit `405c3d3`, 2026-12-11); a
  not-readable brief (401/403/404) posts BURST and waits
  (`burst/supervisor.py:429-432`). No `burst_lander` implementation
  exists in this clone, so hub seconds stay tier B and are never upgraded.

## Evidence (freeze times stated; tiers M = git-recomputed 2026-12-12, B = brief/hub, NIC = not in clone)

Freezes: wave done_at window 2026-12-12T06:18:08Z-06:20:17Z, 25+ flips
(B, brief, checker-counted — wave may have continued); leader probe
2026-12-12T06:23:03Z, OPEN=0 for the 23 allocation seats (B, brief);
this replay at HEAD `406e2828` 2026-12-12T06:53:20Z (M); stand-down
re-check 2026-12-12T06:57:09Z, allocated slug absent, brief CHECK red
(grep exit 2). This study's own row id decodes filed 2026-12-12T06:23:51Z.

| # | Chain step / cohort | Timestamp / value | Tier | Evidence |
|---|---|---|---|---|
| E1 | Subject filing, row `t_261212054944d8d2ac` (seat git39) | 2026-12-12T05:49:44Z, id-decoded | M (decode) | `git log --grep=t_261212054944d8d2ac` -> exactly one commit `3cf525b` (this run, 2026-12-12) |
| E2 | claim/SEEN -> READY note chain (branch/sha at/by, FIX rounds); brief-404/mirror leg | seconds not in clone; no brief-404 leg recorded for this row in clone or named in its allocation line, and this row's own brief was readable (the fill23b brief matching it was read end to end) | NIC (form M, `land_gate.py:110-159`, `supervisor.py:429-432,490-491`) | `.superleader/` absent, `.gitignore:7-8`; no READY second is quoted anywhere in-tree. The Fill16b `BURST brief-404` cohort (E9) is other rows, brief-tier B only |
| E3 | Subject landed commit `3cf525ba64d0267646be32bc04c9265bc7f8d735`, "SL-GOAL study git39-wave35-landing-1212 [fill23] (burst agent git39, row t_261212054944d8d2ac)", parent `375a53e8` (git6 plan, 2026-12-12T06:15:23Z), child `1bea9e64` (git40-wave35, 2026-12-12T06:15:43Z) | committer 2026-12-12T06:15:35Z (`2026-12-12T01:15:35-05:00`) | M | `git show 3cf525b` (this run); single file `studies/git39-wave35-landing-1212.md`, 264 insertions |
| E4 | Squash equivalence of E3 | blob `d0c19d6a45bc0d4664e45a578d613e1ee1e3a9e3` identical at commit and at HEAD `406e2828`; `git rev-parse` both = that blob; `3cf525b` is ancestor of HEAD (merge-base exit 0) | M | `git rev-parse`, `merge-base --is-ancestor` (this run, 2026-12-12). The brief allocation prints no LANDED sha string to string-compare, so equivalence is proven by identity + blob, never by clock proximity |
| E5 | Hub LANDED flip, subject | 2026-12-12T06:20:15Z | B (brief allocation, git39) | Intervals derived M+B: filing->commit 1551 s; commit->LANDED 280 s; filing->LANDED 1831 s. Hard ceiling from clone clocks alone: READY->LANDED <= 1831 s; on the gate mechanism (lander lands only READY branches, `supervisor.py:490-491`) READY precedes the landed commit, giving the predecessor-style bound (280 s, 1831 s]. 280 s is commit->LANDED lag, not the wait |
| E6 | Listed-23 cohort (23 allocation LANDED seconds vs their 23 git commits) | LANDED span 2026-12-12T06:18:08Z (git2, first) - 06:20:17Z (git40, last listed) = 129 s; commit span 06:09:55Z-06:15:43Z = 348 s; commit->LANDED lag 274-493 s, mean 372.78 s, non-increasing in drain order; landed gaps 2-17 s (22 gaps summing 129 s) | M+B (script, this run, 2026-12-12) | Commit order == landed order for all 23 listed (git2, git4, git1, git5, git7, git33, git20, git32, git26, git28, git13, git22, git12, git14, git36, git16, git19, git37, git17, git34, git23, **git39 22nd**, git40); every listed commit names exactly one row (script this run) |
| E7 | Full 25-commit segment on main | exactly 25 commits 2026-12-12T06:09:55Z-06:15:43Z (348 s), main positions 1131-1155 of the HEAD `406e2828` chain; the 2 not in the allocation: git3 plan `9a4dd8a1` 06:11:33Z (row `t_2612120552575c3eae`, segment position 5), git6 plan `375a53e8` 06:15:23Z (row `t_261212055258ad8e44`, position 23, the subject's parent) | M | `git rev-list --reverse main` window (this run). Subject is 24th by commit of 25, 22nd of 23 listed on both clocks; its landed position among all 25 is **not** stated — the 2 unlisted LANDED seconds are not carried by the brief, so "22nd of the wave" without "listed" would be wrong |
| E8 | Filing cohorts inside the listed 23 | 5 rows filed 2026-12-12T05:21:05Z-05:21:12Z: filing->LANDED 3462-3519 s; 13 rows filed 05:49:09Z-05:49:45Z (subject cohort): 1759-1843 s; 5 rows filed 05:52:52Z-05:52:58Z: 1514-1544 s | M+B (id decode x brief, script, 2026-12-12) | Filing age did not order the drain at the top: the youngest cohort (05:52) landed positions 1-5, the 05:21 cohort interleaved at positions 6,14,15,16,18, and the subject cohort filled the rest incl. the subject at 22; commit order (E6) ordered all 23 |
| E9 | Other open rows at brief freeze; post-probe continuation | ~26 claimed git rows remain post-wave (B, brief, READY-no-verdict pre-wave snapshot cited at probe 2026-12-12T06:23:03Z); Fill16b/fill5b rows claimed-stuck `BURST brief-404` (mirror lag) — if a brief shows the same, wait for BRIEF-MIRROR, evidence only; git15 row todo re-offered, FIX closed (main `3adb381`), orchestrator resume pending engine — evidence only; HELP-blocked 7 still blocked, incl. separate blocked rows for git13/git28 seats that landed *different* rows in this wave. Continuation segment (M): 21 further main commits 2026-12-12T06:24:38Z-06:27:21Z after a 535 s gap, then HEAD feed commit 06:53:20Z | B (brief) + M (git) | Cited at brief state only; none of these rows is touched or upgraded by this study. git39 appears in neither named list and carries no separate-blocked-row note in this allocation. The `3adb381` fleet-main claim stays tier B, not upgraded from clone. Continuation commits postdate the 06:23:03Z probe, so they are outside the freeze, not evidence against it |

Derived arithmetic (script, 2026-12-12): 1551 = 06:15:35 − 05:49:44;
280 = 06:20:15 − 06:15:35; 1831 = 1551 + 280; subject offset in listed
window 127 s after 06:18:08Z, 2 s before 06:20:17Z; 129 = 06:20:17 −
06:18:08; 348 = 06:15:43 − 06:09:55; listed-23 lag min 274 s / max
493 s / mean 372.78 s (script, 2026-12-12); subject lag 280 s sits
92.78 s below that mean and is the second-smallest of the 23.

Proven math (flagged, any age, not counted in the >=5 dated sources):
commit order == landed order for the listed 23 proves order for those 23
only — the 2 unlisted flips' LANDED seconds could sit anywhere, so
"22nd of 25 landed" would be invented; endpoints bound a range (READY
wait <= 1831 s hard, (280 s, 1831 s] only on the gate mechanism), never
a distribution, and never a READY second.

## Findings

1. **Squash equivalence: PASS-ID, not string-matched.** The allocation
   prints no LANDED sha, so equivalence rests on identity: subject names
   seat + row id, diff is exactly the allocated predecessor file (264
   insertions, 1 file), the commit is an ancestor of HEAD, and the blob
   at HEAD is byte-identical (`d0c19d6a`, E3/E4). No wrong-sha or
   wrong-file land hides in this row.
2. **The wave drained in commit order, compressed harder than last
   wave.** For the listed 23, commit order == landed order exactly, lag
   274-493 s and non-increasing down the drain (493 s first to 274 s
   last) — versus 188-245 s mean 221.91 s in the 05:43 wave
   (predecessor study, 2026-12-12): the flip pass ran later relative to
   its squash sequence this wave, yet compressed the 348 s commit span
   into a 129 s landed span at 2-17 s gaps (E6). A falling lag is the
   arithmetic residue of that compression, not per-row speed: git39's
   280 s (second-smallest) carries no eligibility information, and its
   22nd-of-23 is drain residue (2 s steps at the tail = ~0.1% of its
   1831 s span).
3. **Denominators must travel — three of them now.** git39 is 22nd of
   23 listed landed, 22nd by commit among listed 23, but 24th by commit
   of the 25-commit segment (E7): the git6 plan commit at position 23
   (06:15:23Z, the subject's parent) is in the git window but not in the
   brief allocation, and 21 continuation commits follow after the probe
   (E9). Only the listed-23 claims are brief-supported landing claims;
   the 25-count is a segment claim; the 46-count (25 + 21) is a window
   claim. "22nd of the wave" without "listed" is wrong by the unlisted
   flips.
4. **No READY wait, no FIX-round count — bounded, not pointed.** The
   claim/SEEN/READY/FIX seconds are NIC (E2): first-try vs FIX-rounds
   for this row is unrecorded in clone (single-commit history bounds it:
   no second commit naming this row exists), and READY->LANDED is only
   bounded (E5). No brief-404/mirror leg is recorded for this row
   either; the Fill16b brief-404 cohort in E9 is a separate, brief-tier
   claim about other seats. Gate legs remain reconstructable as a
   required proof set (`land_gate.py:110-159`) but not observable after
   the fact — the same verdict the wave35 predecessor reached 2026-12-12.
5. **Filing age did not order anything — but cohort, not age, is the
   visible grouping.** The 05:21 cohort waited 3462-3519 s
   filing->LANDED vs 1759-1843 s for the 05:49 cohort (subject's own)
   and 1514-1544 s for the 05:52 cohort, yet commit order interleaved
   all three throughout (E8). Any age-based escalation at a fixed minute
   mark would have misordered this wave; any per-seat speed claim from
   position would too.
6. **Other-open-rows state is freeze-bound (E9).** The ~26 READY-no-
   verdict rows, the Fill16b brief-404 rows, the git15 FIX-closed state,
   and the HELP-blocked rows are brief-tier-B at the 2026-12-12T06:23:03Z
   probe; seats git13/git28 landed *different* rows in this wave while
   their blocked rows stay separate. Pooling them would double-count.
   git39 landed its row and carries no blocked-row note.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha), SEEN second, FIX-check result, branch
   head sha — before the burst branch dies. Cost proven again
   2026-12-12: for the subject row every hub leg is NIC forever; only
   commit `3cf525b` survives. Falsifiable check: at the next sweep,
   every landed row's gate legs are readable from the note chain in
   clone, or the capture step is named missing.
2. **State the denominator and the clock pair on every wave claim.**
   "22nd of 23 listed landed, 24th commit of the 25-commit segment,
   filing->LANDED 1831 s, commit->LANDED 280 s, READY wait bounded,
   not pointed" — five numbers, four clocks, no bare ordinal, no filing
   age or commit lag sold as a wait. The two-off between 23 and 25
   (git3/git6, E7) is exactly the trap.
3. **Verify squash by identity + blob, never by sha string or clock.**
   PASS-ID = subject names seat+row, single-file diff matches the
   allocation, commit is ancestor of HEAD, blob at HEAD == blob at
   commit (E4). A lag that "looks right" (280 s here, below the
   372.78 s cohort mean) proves nothing.
4. **Grade landings in three totals, never merged:** git identity (M),
   gate legs (B/NIC), strict evidence==LANDED (NIC in clone). This row:
   PASS-ID / NIC / NIC. One "verified" word would hide exactly that.
5. **Keep other-open-rows claims freeze-stamped.** READY/brief-404/
   HELP/FIX-pending counts are probe-time readings
   (2026-12-12T06:23:03Z, B); seats landing one row while blocked on
   another is normal, not a contradiction, and must be printed as two
   rows, not one seat state. Post-probe continuation commits (E9) belong
   to the next freeze, not this one.

## Sources

Reference date for this study: 2026-12-12. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py:4-8,30`).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief — wave window 06:18:08Z-06:20:17Z, 25+ flips, probe freeze 06:23:03Z, 23 allocation LANDED seconds incl. subject 06:20:15Z, other-open-rows state | 2026-12-12 | row `t_261212062351d1628a` brief, allocation git39 (brief-supplied) | tool (60d) |
| 2 | tool: subject landed commit and squash identity — `3cf525b`, single file, blob `d0c19d6a` at commit and at HEAD, ancestor of `406e2828` | 2026-12-12 | `git show 3cf525b`; `git rev-parse` (this run) | tool (60d) |
| 3 | tool: predecessor study (the landed content itself) — 05:43-wave clocks, M/B/NIC legs, subject lag 235 s | 2026-12-12 | `studies/git39-wave35-landing-1212.md` (commit `3cf525b`) | tool (60d) |
| 4 | tool: wave32 predecessor study — 04:26-wave audit, same seat | 2026-12-12 | `studies/git39-wave32-landing-1212.md` (commit `126f4062`) | tool (60d) |
| 5 | tool: listed-23 + segment-25 + continuation-21 commit replay — order equality, lag 274-493 s mean 372.78 s, segments 06:09:55Z-06:15:43Z and 06:24:38Z-06:27:21Z | 2026-12-12 | `git log --all` x brief table (script, this run) | tool (60d) |
| 6 | tool: land gate decide — newest READY + SEEN-before + no FIX after + sha prefix | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool (60d) |
| 7 | tool: SEEN+READY posting and brief-not-readable BURST mechanism | 2026-12-11 | `burst/supervisor.py:429-432,490-491` (commit `405c3d3`) | tool (60d) |
| 8 | tool: waiting-row reader — newest-note READY older than 30 min default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool (60d) |
| 9 | method: READY-to-LANDED latency distribution from a prior landing wave — wave-quantized waits | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (commit `e5d9399`) | method (2y) |

9 dated sources (S1-S8 tool within 60d, S9 method within 2y), satisfying
the >=5 requirement; proven math flagged above is not counted.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave37-landing-1212.md`
  — exact count quoted in the CHECK output below; must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/git39-wave37-landing-1212.md`
  — exits 0, no STALE line (9 dated sources, 2026-12-08 to 2026-12-12).
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in the
  CHECK output below and on the final report line.
- Intervals and cohort order recomputed by script 2026-12-12:
  1551 / 280 / 1831 s; listed-23 lag 274-493 s mean 372.78 s; 25 main
  commits in segment 2026-12-12T06:09:55Z-06:15:43Z, 21 continuation
  commits 2026-12-12T06:24:38Z-06:27:21Z.
- Diff vs base lists only `studies/git39-wave37-landing-1212.md` (harness
  `opencode.json` edit excluded, never staged).

## CHECK output (measured, not claimed)

Filled from the checker run before commit; numbers only.

Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave37-landing-1212.md` -> 57, exit 0
(checker run 2026-12-12; >=5 dated lines satisfied; file re-measures 60 after this section was filled).
Freshness: `python3 tools/study_freshness_check.py studies/git39-wave37-landing-1212.md`
-> exit 0: `dated=10 oldest=2026-12-08 reference=2026-12-12` (checker run).
Full suite: `python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed in 142.95s`, exit 0
(checker run 2026-12-12; this row adds no code).

## READY note (for row t_261212062351d1628a; post with the pushed tip sha from `git rev-parse HEAD` after commit)

`READY burst/t_261212062351d1628a <sha>` — the study file
`studies/git39-wave37-landing-1212.md` added on this branch (one file
changed; harness `opencode.json` edit excluded, see Scope note). The
brief CHECK, freshness tool and full-suite outputs are pasted in the
CHECK output section above. Stand-down check (done-when 0): the file
did not exist on this base (2026-12-12T06:57:09Z), so no sibling row's
landing stands this row down.

## FILES

studies/git39-wave37-landing-1212.md (new)
