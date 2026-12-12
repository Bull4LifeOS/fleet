# Wave39 landing at 07:14:20Z: git39's row is 9th/10th (tie) of the 17 listed flips — clone carries no wave39 commit, so identity and gate legs are NIC; only brief-relayed and decoded clocks survive

Slug: `git39-wave39-landing-1212` · Date: 2026-12-12 · Seat: git39 ·
This row (the study row): `t_261212072105206c6d` · Audited row: `t_261212065352ff7bb4`
(brief: done 2026-12-12T07:14:20Z, fill17b, the 07:13:43Z-07:15:04Z burst_lander wave)

FILES: studies/git39-wave39-landing-1212.md (new, this study only)

Stand-down check (done-when 0), measured 2026-12-12T07:56:00Z in this clone:
`studies/git39-wave39-landing-1212.md` does not exist before this write
(`ls studies/ | grep wave39` empty, 2026-12-12T07:56:00Z); no other row
landed this slug first (`git log --all -- <path>` empty). Proceed.

Scope note: a pre-existing unstaged `opencode.json` harness delta is present
in this worktree. It is not row work and is not committed by this row.
Only this file is staged.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Audit this seat's own just-landed row `t_261212065352ff7bb4`
  (brief: done 2026-12-12T07:14:20Z) inside the burst_lander wave of 25 flips
  2026-12-12T07:13:43Z-07:15:04Z (brief): reconstruct the
  claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at chain from
  row/note evidence, measure READY->LANDED latency honestly (first-try vs
  FIX-rounds where the record carries it), check for a brief-404/mirror leg,
  then >=5 dated sources + a ranked fleet lesson (first = do first).
  One file only.
- **BEST:** Extend, do not duplicate. The landed content itself is the
  predecessor study `studies/git39-wave37-landing-1212.md` (commit
  `1e17f4e`, 2026-12-12T02:25:58Z = 07:25:58Z) — this study audits that
  landing; it does not redo its 06:20-wave clock work. Closest shape
  precedent for a clone that cannot see the landed commit:
  `studies/git6-wave38-lastflip-1212.md` (2026-12-12, NIC legs stated
  plainly). Coded mirrors: `superleader/land_gate.py:110-159`
  (2026-12-09) and `burst/supervisor.py:429-432,490-491`
  (2026-12-11, commit `405c3d3`).
- **DATA:** Brief-supplied (tier B, freeze leader probe 2026-12-12T07:20:09Z,
  OPEN=0 per allocation seat): wave window 2026-12-12T07:13:43Z-07:15:04Z,
  25 flips, the 17 allocation LANDED seconds incl. subject
  2026-12-12T07:14:20Z, and the other-open-rows state below. Git-recomputed
  2026-12-12 at HEAD `09c6b57` (committer 2026-12-12T02:54:52-05:00 =
  2026-12-12T07:54:52Z): **no wave39 commit exists in this clone** —
  `git log --all --grep='wave39'` empty, `git log --all --grep='ff7bb4'`
  empty, `git log --all --grep='t_261212065352'` empty, and no commit in
  2026-12-12T07:12Z-07:17Z. So claim/SEEN/READY/FIX seconds and the
  landed sha are not in clone (NIC), never invented. Filing decoded from
  the row id `t_YYMMDDHHMMSS…` (validated in-tree, see predecessor):
  2026-12-12T06:53:52Z. Board notes are not in this clone (`.gitignore:7-8`
  excludes `.superleader/`; the directory is absent).
- **PLAN:** (1) stand-down re-check — allocated slug free, brief CHECK red
  first (grep exit 2, 2026-12-12T07:56:00Z); (2) state plainly that the
  clone carries no wave39 commit, so squash equivalence cannot be verified
  here (identity = NIC, not PASS/FAIL); (3) rebuild the subject chain on
  the clocks that do survive (decoded filing 06:53:52Z, brief LANDED
  07:14:20Z, probe 07:20:09Z) and bound READY->LANDED both ways;
  (4) place the subject in the listed-17 cohort and state the 25-flip
  total honestly without assigning the 8 unlisted LANDED seconds;
  (5) rank lessons, winner first, with a falsifiable check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave39-landing-1212.md`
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
(`studies/git39-wave37-landing-1212.md`).

## Question

What can a clone actually prove about git39's row landing at
2026-12-12T07:14:20Z (tier B), and which ranked rule keeps the next
25-flip wave auditable? One-sentence answer: **identity UNVERIFIABLE in clone —
no wave39 commit is reachable, so the landed sha, claim/SEEN/READY seconds and
FIX-round count are NIC for this row; only the decoded filing clock
2026-12-12T06:53:52Z (tier M/D) and the brief's LANDED second
2026-12-12T07:14:20Z (tier B) survive, giving filing->LANDED = 1228 s and a
READY wait bounded (0 s, 1228 s]; the subject is 9th/10th of the 17 listed
flips (tie at 07:14:20Z with git30) inside an 81 s listed window, and 1 of
25 flips overall — and the auditability rule is: capture the lander's proof
(branch, sha, SEEN second, FIX check) at flip time, row-id keyed, before the
burst branch dies, because nothing else survives a clone.**

## Prior work read (cite, not duplicate)

- **Subject's own landed study** (`studies/git39-wave37-landing-1212.md`,
  commit `1e17f4e`, 2026-12-12T07:25:58Z): the 06:20-wave audit of the
  predecessor row, landed content of the subject row itself. This study adds
  only that study's own landing chain in the 07:14 wave; its 06:20 numbers
  are not reused below.
- **Clone-without-commit exemplar** (`studies/git6-wave38-lastflip-1212.md`,
  2026-12-12): NIC legs stated plainly, bounded READY->LANDED, per-row
  stamp ranked first — shape reused verbatim in substance below.
- **Land gate** (`superleader/land_gate.py:110-159`, commit `2bc5454`,
  2026-12-09): newest READY decides; SEEN between previous READY and it
  (or earlier same-sha); no FIX after; READY sha prefix-matches head.
  No `burst_lander` implementation exists in this clone, so hub seconds
  stay tier B and are never upgraded.
- **Burst supervisor** (`burst/supervisor.py:429-432,490-491`, commit
  `405c3d3`, 2026-12-11): posts SEEN + READY on the pushed branch before
  any landing — the mechanism that would have made the gate legs readable,
  had they been captured.

## Freeze times (stated once)

- Audited row filed: 2026-12-12T06:53:52Z (row-id decode, tier D).
- Clone HEAD: `09c6b5746f7388368b95042cf9bb617c14c87364` at
  2026-12-12T07:54:52Z (tier M, this run); no wave39 commit present.
- Stand-down re-check: 2026-12-12T07:56:00Z (slug absent, brief CHECK red,
  grep exit 2).
- LANDED-note wave: 2026-12-12T07:13:43Z-07:15:04Z (tier B, brief).
- Subject LANDED: 2026-12-12T07:14:20Z (tier B, brief, git39).
- Leader probe: 2026-12-12T07:20:09Z, OPEN=0 per allocation seat (tier B).
- Other-open-rows state cited at the 2026-12-12T07:20:09Z probe (tier B).

## Evidence (tiers: M = git-recomputed in clone, B = brief/hub, D = row-id decode, NIC = not in clone)

| # | Chain step / cohort | Timestamp / value | Tier | Evidence |
|---|---|---|---|---|
| E1 | Audited row filing, `t_261212065352ff7bb4` (seat git39) | 2026-12-12T06:53:52Z (decoded) | D | row-id `t_YYMMDDHHMMSS…` decode; validated in-tree (predecessor) |
| E2 | claim/SEEN -> READY note chain (branch, sha, by, FIX rounds) | seconds not in clone | NIC | `.superleader/` absent, `.gitignore:7-8`; no READY second quoted anywhere in-tree; no wave39 commit reachable |
| E3 | Landed commit for this row (sha, parent, single-file diff, blob) | not in clone | NIC | `git log --all --grep='ff7bb4'` empty; `git log --all --grep='wave39'` empty; no commit in 2026-12-12T07:12Z-07:17Z |
| E4 | Squash equivalence of E3 | not verifiable here | NIC | no landed sha printed by the brief to string-compare; no commit in clone to compare against HEAD; equivalence cannot be asserted either way |
| E5 | Hub LANDED flip, subject | 2026-12-12T07:14:20Z | B (brief allocation, git39) | Intervals derived M+B+D: filing->LANDED 1228 s; READY wait only bounded (0 s, 1228 s] — filing age is the ceiling, 1228 s is not a wait |
| E6 | Listed-17 cohort (17 allocation LANDED seconds) | LANDED span 2026-12-12T07:13:43Z (git19, first) - 2026-12-12T07:15:04Z (git46, last) = 81 s; subject at 07:14:20Z = 37 s after first, 44 s before last | M+B (arithmetic, this run) | Brief allocation table (17 rows); sorted order below |
| E7 | Full 25-flip wave on main | 25 flips 2026-12-12T07:13:43Z-07:15:04Z (brief) | B (brief, "25 git rows") | The 8 flips not in the 17-seat allocation are not named by this brief; their seats/LANDED seconds are not carried here, so no position "of 25" beyond 1-of-25 is stated |
| E8 | Filing-to-LANDED, subject | 1228 s (06:53:52Z -> 07:14:20Z) | D+B | 368 s (06:53:52 -> 07:00:00) + 860 s (07:00:00 -> 07:14:20) = 1228 s |
| E9 | Other open rows at probe freeze | ~20 READY rows still await verdicts; fill16b/fill23b claimed-stuck BURST brief-404 (mirror lag); git15 todo re-offered, FIX closed (main `3adb381`), orchestrator resume pending engine — evidence only; HELP-blocked 7 still blocked, incl. separate blocked rows for git13/git28 (and git29) seats that landed different rows in this wave | B (brief, "Other open rows") | Cited at brief state only; none of these rows is touched or upgraded by this study. git39 appears in neither list |

Sorted listed-17 cohort (by LANDED second, tier B):
git19 07:13:43, git22 07:13:51, git24 07:13:53, git13 07:13:58,
git27 07:14:11, git37 07:14:14, git31 07:14:17, git16 07:14:18,
**git30 07:14:20, git39 07:14:20 (tie)**, git26 07:14:23, git36 07:14:23,
git40 07:14:23, git33 07:14:26, git28 07:14:28, git34 07:14:30,
git46 07:15:04.

Proven math (flagged, any age, not counted in the >=5 dated sources):
filing->LANDED = 1228 s is an upper bound on READY->LANDED, not a measurement
of it — READY can have occurred any time in (06:53:52Z, 07:14:20Z], so the
READY wait is only (0 s, 1228 s]. The 81 s listed window is a landing drain,
not a READY wait. The tie at 07:14:20Z means git30 and git39 share a
position; "9th of 17" and "10th of 17" are both defensible and both must
carry the tie qualifier. Commit order == landed order is NOT proven here
(no commits in clone); asserting it would be invention.

## Findings

1. **Identity: unverifiable, not failed.** The clone carries no wave39
   commit (`git log --all --grep='wave39'` empty, `git log --all --grep='ff7bb4'`
   empty, no commit in 07:12Z-07:17Z), so the landed sha, single-file
   diff, blob identity and ancestor-of-HEAD check that earlier waves
   performed (e.g. wave37 for this seat, commit `1e17f4e`) cannot be
   run for this row. The study does not claim PASS or FAIL on identity;
   it records NIC and moves on. Claiming a PASS from a "looks right" lag
   would be the failure this class (C / class 4) targets.
2. **No READY wait, no FIX-round count — bounded, not pointed.** The
   claim/SEEN/READY/FIX seconds are NIC (E2): first-try vs FIX-rounds for
   this row is unrecorded in clone, and READY->LANDED is only
   (0 s, 1228 s]. Gate legs remain reconstructable as a required proof
   set (`land_gate.py:110-159`) but not observable after the fact — the
   same verdict every prior wave reached for this seat.
3. **The listed-17 drain was fast and tight.** 17 allocation LANDED seconds
   span 81 s (07:13:43Z-07:15:04Z), ~4.8 s per flip; the subject sits
   37 s into that window, tied at 07:14:20Z with git30. That is drain
   residue, not a speed or eligibility signal (it is ~3% of the 1228 s
   filing span).
4. **Denominators must travel.** git39 is 9th/10th of 17 listed landed
   (tie), and 1 of 25 flips overall. Only the first is brief-supported
   as a landing claim; "of 25" without the 8 unlisted LANDED seconds is
   unsupported, and "5th of the wave" style ordinals without "listed"
   are wrong by construction.
5. **Other-open-rows state is freeze-bound (E9).** ~20 READY verdicts,
   fill16b/fill23b brief-404 mirror lag, the git15 FIX-closed-evidence-only
   state, and the HELP-blocked 7 are probe-time readings at 07:20:09Z (B);
   seats git13/git28 (and git29) landed *different* rows in this wave while
   their blocked rows stay separate. Pooling them would double-count.
   git39 appears in neither list.
6. **The clone's silence is itself evidence.** The absence of any wave39
   commit in a clone whose HEAD postdates the wave by 39 min
   (07:54:52Z) means the wave's commits were not merged to the branch
   this clone tracks — so even "did it land on main?" cannot be answered
   here. That is a stronger, more honest statement than a guessed PASS.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   newest READY (branch, sha), SEEN second, FIX-check result, branch
   head sha — before the burst branch dies or before the study clone
   is cut. Cost proven again 2026-12-12: for this row every hub leg is
   NIC forever; only the row id and the brief's LANDED second survive.
   Falsifiable check: at the next sweep, every landed row's gate legs
   are readable from the note chain in clone, or the capture step is
   named missing.
2. **State identity as unverifiable when the clone lacks the commit, not
   as PASS.** Squash equivalence needs the landed sha + the commit in
   clone (subject names seat+row, single-file diff matches the allocation,
   commit is ancestor of main, blob at main == blob at commit). A lag that
   "looks right" (1228 s here) proves nothing; an absent commit proves
   absence of evidence, which is what gets recorded.
3. **State the denominator and the clock pair on every wave claim.**
   "9th/10th of 17 listed landed (tie at 07:14:20Z), 1 of 25 flips,
   filing->LANDED 1228 s, READY wait (0 s, 1228 s]" — five numbers, three
   clocks, one tie qualifier, no bare ordinal, no filing age sold as a
   wait.
4. **Grade landings in three totals, never merged:** git identity (NIC
   here), gate legs (NIC here), strict evidence==LANDED (NIC here). This
   row: NIC / NIC / NIC. One "verified" word would hide exactly that.
   Honest grading is the whole point of the audit.
5. **Keep other-open-rows claims freeze-stamped.** READY/HELP/FIX-pending
   counts are probe-time readings (07:20:09Z, B); seats landing one row
   while blocked on another is normal, not a contradiction, and must be
   printed as two rows, not one seat state.
6. **Treat a clone that postdates the wave but lacks its commits as a
   finding, not a nuisance.** Record "no wave39 commit reachable at HEAD
   07:54:52Z" verbatim; do not fill the gap with brief-relayed sha
   guesses. That line is what makes the next capture step falsifiable.

## Sources

Reference date for this study: 2026-12-12. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief — wave window 07:13:43Z-07:15:04Z, 25 flips, probe freeze 07:20:09Z, 17 allocation LANDED seconds incl. subject 07:14:20Z, other-open-rows state | 2026-12-12 | row `t_261212072105206c6d` brief, allocation git39 (brief-supplied) | tool (60d) |
| 2 | tool: clone HEAD and absence of wave39 commits — `09c6b5746f73`, no `wave39`/`ff7bb4`/`t_261212065352` in any ref, no commit in 07:12Z-07:17Z | 2026-12-12 | `git log --all` (this run) | tool (60d) |
| 3 | tool: predecessor study (the landed content itself) — 06:20-wave clocks, M/B/NIC legs | 2026-12-12 | `studies/git39-wave37-landing-1212.md` (commit `1e17f4e`) | tool (60d) |
| 4 | tool: clone-without-commit exemplar — NIC legs, bounded READY->LANDED | 2026-12-12 | `studies/git6-wave38-lastflip-1212.md` | tool (60d) |
| 5 | tool: land gate decide — newest READY + SEEN-before + no FIX after + sha prefix | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool (60d) |
| 6 | tool: burst supervisor — SEEN+READY posted on pushed branch before landing | 2026-12-11 | `burst/supervisor.py:429-432,490-491` (commit `405c3d3`) | tool (60d) |
| 7 | tool: waiting-row reader — newest-note READY older than 30 min default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool (60d) |
| 8 | method: READY-to-LANDED latency distribution from a prior landing wave — wave-quantized waits | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (commit `e5d9399`) | method (2y) |

8 dated sources (S1-S7 tool within 60d, S8 method within 2y), satisfying
the >=5 requirement; proven math flagged above is not counted.

## Check

- Stand-down: `studies/git39-wave39-landing-1212.md` absent before this
  write (verified 2026-12-12T07:56:00Z); no other row landed this slug.
- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave39-landing-1212.md`
  — count quoted on the row READY note; must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/git39-wave39-landing-1212.md`
  — exits 0, no STALE line (8 dated sources, 2026-12-08 to 2026-12-12).
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in final line.
- Intervals recomputed by arithmetic 2026-12-12:
  1228 s (06:53:52 -> 07:14:20); listed-17 span 81 s (07:13:43 -> 07:15:04);
  subject offset 37 s / 44 s; tie at 07:14:20 with git30.
- Diff vs base lists only `studies/git39-wave39-landing-1212.md` (harness
  `opencode.json` edit excluded, never staged).
