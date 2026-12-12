# git6 wave27b landing (2026-12-12): fill17 study landed third in the 4-row 02:41Z wave — commit→landed 145 s

Study date: 2026-12-12
Seat: git6 · Audited row: `t_261212013308434f58` (SL-GOAL study git6-wave-landing-1212 [fill17]) · This fill3 row: `t_261212025315ffa5d5`
Freeze: four-row wave board flips 2026-12-12T02:41:47Z..02:41:58Z (B); git6 done 2026-12-12T02:41:54Z (B); leader probe 2026-12-12T02:53:02Z OPEN=1 with git1 re-covered, git6 OPEN=0 (B); measured this run 2026-12-12T04:04:00Z at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (committer 2026-12-12T03:53:11Z, G)
Thresholds applied: tool sources after 2026-10-13 (60 days before the study date); method sources after 2024-12-12 (2 years); proven math flagged any age and not counted (`tools/study_freshness_check.py:5,30`).

FILES: studies/git6-wave27b-landing-1212.md (new; nothing else changed by this row)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(model/config, read 2026-12-12). It is not row work and is not committed by this row
(precedent `studies/git6-wave-landing-1212.md:15-18`). After this row's commits the
branch diff vs base lists exactly one path, this file.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git6-wave27b-landing-1212.md` auditing my own
  just-landed row `t_261212013308434f58` (done 2026-12-12T02:41:54Z, B): its note
  chain (claim/SEEN → READY at/by/sha → LANDED sha/at), READY→LANDED latency or
  its named absence, first-try or FIX-rounds, squash equivalence verified myself
  (never taken from a lander note alone), >=5 dated sources, and a ranked fleet
  lesson (first = do first). Done-when: brief CHECK `grep -cE
  '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >=5 on this file; `git status`/branch diff shows
  only this file added by this row; READY note with branch/sha + CHECK output.
  Stand-down if the same file landed first from another row (checked before the
  first edit on 2026-12-12: slug absent from `studies/`, no `*wave27b*` file in
  this clone, repo grep for the slug = 0 matches at read time).
- BEST: reuse-after-audit. The audited file `studies/git6-wave-landing-1212.md`
  (the deliverable of `t_261212013308434f58` itself) already built the two-clock
  wave method: git committer-time clusters kept apart from hub flip times, hub
  stamps labelled (B), never converted. `studies/git10-wave27-landing-1212.md`
  and `studies/git12-wave27-landing-1212.md` (2026-12-12) already measured the
  preceding 25-row wave27 band (commit→landed 198–217 s, n=20). The gap this
  file owns: the post-freeze 4-row landing those studies deliberately excluded
  (`studies/git30-wave27-landing-1212.md:145-147`), and whether git6's chain
  travelled with its separate blocked row.
- DATA: measured this run, 2026-12-12, at HEAD `a6574fd`. Board done stamps,
  the 02:41:47Z..02:41:58Z span, the 02:53:02Z probe and the blocked-row state
  are brief-supplied (B); commit times, parents, file sets, blob identity and
  cohort order are git-read (G); row-id-encoded times are decoded-from-id (D,
  the `t_`+YYMMDDHHMMSS pattern is hub-side, cross-checked, never the sole
  support for a finding); every duration is computed (C). No board-history
  file exists in this clone (`.superleader/` gitignored and absent).
  `tools/test_study_door.py` does not exist in this clone (`tools/` holds only
  `study_freshness_check.py`, verified 2026-12-12), so this in-file note is the
  FIRST-GO record, per the audited file's own precedent
  (`studies/git6-wave-landing-1212.md:22-24`).
- PLAN: (1) verify the landed commit myself (subject, stat, parent chain,
  blob identity at squash vs HEAD, single-commit history); (2) place the row
  in the 4-commit git cluster and the brief's 11 s board span on two clocks
  kept apart; (3) state READY→LANDED as a point only if a READY stamp is
  readable, otherwise as a named bound; (4) separate every other git6 row in
  the same hours (CHECK subject, SL-PLAN, blocked, this refill row) by row id;
  (5) rank fleet lessons on stated criteria with a named winner; (6) checker
  sub-agent re-runs the brief CHECK, the freshness tool and the full suite,
  and each DONE-10/10 line is held against the file before close.
- DONE-10/10: file exists non-empty; brief CHECK exits 0 with count >=5;
  freshness check exits 0 at reference date 2026-12-12; squash equivalence
  proved for `80b5d251` (subject names the row, 1 file / 201 insertions, blob
  identical at squash and HEAD, ancestor of HEAD); cohort spans and git6's
  145 s commit→landed computed from the 4 git commits + the brief's board
  span/stamps, with non-git6 board stamps given only as a span, never
  invented per row; READY/FIX gaps labelled, not filled; the separate blocked
  row addressed by id-status, not merged into the audited chain; ranked
  lessons scored with a named winner and a measurable next-wave check;
  committed diff shows only `studies/git6-wave27b-landing-1212.md` (the
  pre-existing harness `opencode.json` edit is not mine and not staged);
  full suite green; READY note carries branch + sha + CHECK tail.

## Question

My fill17 study row `t_261212013308434f58` — itself an audit of my earlier
SL-X CHECK landing — is brief-recorded as done at 2026-12-12T02:41:54Z,
inside a four-row flip span 2026-12-12T02:41:47Z..02:41:58Z that zeroed
git1/git3/git4/git6 a second time, hours after the 25-row wave27 landing.
**By what chain did it land in that 4-row wave, what is its READY→LANDED
latency on each clock, was it first-try, and how is it kept apart from my
separate blocked row?**

## Evidence boundary

- **Git-readable (G):** squash commit `80b5d251b0770fae559f60a6298fd58268542a8b`
  (1 file, 201 insertions); its committer time 2026-12-12T02:39:29Z (stored
  2026-12-11T21:39:29-05:00); parent chain through the three cohort commits;
  blob md5 `c9fc6d0d54843cfbf12e05b19728310f` for
  `studies/git6-wave-landing-1212.md` identical at the squash and at HEAD;
  `git log --all` for that path and for the row id returns exactly the one
  squash commit.
- **Brief-relayed (B):** git6 board done 2026-12-12T02:41:54Z; the four-row
  board span 2026-12-12T02:41:47Z..02:41:58Z; the 2026-12-12T02:53:02Z leader
  probe (git1 re-covered before it, OPEN=1; the three seats in this fill
  probe OPEN=0); HELP-blocked 7 still blocked, git6 among them, as a row
  separate from the landed one. A repo grep on 2026-12-12 for `02:41:54`
  returns no hits: no hub stamp is derived from a git time here.
- **Decoded from row id (D):** `t_261212013308434f58` reads
  2026-12-12T01:33:08Z and this row `t_261212025315ffa5d5` reads
  2026-12-12T02:53:15Z under the visible YYMMDDHHMMSS pattern. D clocks are
  labelled inferences; no finding rests on a D clock alone.
- **Absent (named, not filled):** claim/SEEN stamps and the READY note
  (at/by/sha) for `t_261212013308434f58`. The audited file carries no READY
  line naming its own row (its READY mentions describe the predecessor CHECK
  row's world, `studies/git6-wave-landing-1212.md:49,89-92,132-133`). At the
  2026-12-12T02:34:33Z probe (B), five READY rows for git1/git3/git4/git5/git6
  awaited verdicts with READYs in 2026-12-12T02:11Z..02:14Z
  (`studies/git9-wave27-landing-1212.md:78`); whether the git6 entry there is
  this row id is **not proven in this clone**, so it is used below only as a
  conditional bound, never as this row's READY stamp.

## Evidence table (B = brief, G = git, D = decoded-from-id, C = computed)

| # | Row / artifact | At-time (UTC) | Fact | Prov. |
|---|---|---|---|---|
| E0 | Audited row `t_261212013308434f58` filed | 2026-12-12T01:33:08Z | Id-encoded filing time; filed 360 s after the predecessor CHECK row's board flip 2026-12-12T01:27:08Z (B in the audited file, `:81`) | D + B |
| E1 | Audited file's own freeze | 2026-12-12T02:07:24Z | `studies/git6-wave-landing-1212.md:7` states this freeze for its measurements; the file then waited 1925 s to its squash commit (E3) | G + C |
| E2 | READY / claim / SEEN for the audited row | not supplied | No READY line naming this row in the audited file; no board-history file in the clone. READY→LANDED is therefore **not computed as a point**; conditional bound only (Findings F1) | G (absence) |
| E3 | Squash commit `80b5d251b0770fae559f60a6298fd58268542a8b` | 2026-12-12T02:39:29Z (author = committer, `-05:00` 2026-12-11T21:39:29) | Subject `SL-GOAL study git6-wave-landing-1212 [fill17] (burst agent git6, row t_261212013308434f58)`; 1 file, 201 insertions: `studies/git6-wave-landing-1212.md`; parent `951422b1` (git3); ancestor of HEAD `a6574fd`; blob md5 identical at squash and HEAD | G |
| E4 | Board LANDED (done) for the audited row | 2026-12-12T02:41:54Z | Brief allocation: `git6 -> studies/git6-wave27b-landing-1212.md — t_261212013308434f58 done 02:41:54Z`. No LANDED sha is quoted in the allocation, so the sha in E3 is the one verified here, not copied | B + G |
| E5 | Commit→landed latency, this row | 02:39:29Z → 02:41:54Z | **145 s** (C). Filed(D)→squash = 3981 s; filed(D)→landed = 4126 s (C, D-clock endpoints labelled) | B + G + C |
| E6 | Cohort of four, git clock | 2026-12-12T02:39:20Z..02:39:33Z | `9b73fa4d` git1 `t_2612120152486d8142` 02:39:20Z → `951422b1` git3 `t_2612120150128d10b9` 02:39:25Z → `80b5d251` git6 (this row) 02:39:29Z → `f218ccf4` git4 `t_261212015014535077` 02:39:33Z; parent chain continuous; span **13 s**; git6 is 3rd of 4 in git order | G |
| E7 | Cohort of four, board clock | 2026-12-12T02:41:47Z..02:41:58Z | Span **11 s** (B); only git6's exact stamp (02:41:54Z) is allocated in this brief, so the other three board stamps are reported as this span only — any per-row lag for them lies in [134 s, 158 s] by the two spans (C), and no exact per-row board order is claimed. `studies/git30-wave27-landing-1212.md:145-147,169` recorded these same four commits at its HEAD as post-freeze landings, not folded into wave27 lags | B + G + C |
| E8 | First-try (git-visible) | measured 2026-12-12 | `git log --all -- studies/git6-wave-landing-1212.md` = only `80b5d251`; subject grep for the row id = only `80b5d251`; no FIX-shaped commit for this row in the clone. Board FIX notes, if any, are not in this repo (scoped absence) | G |
| E9 | Refill leg | board 02:41:54Z → probe 02:53:02Z → this row filed 02:53:15Z | Board→probe **668 s** (C, B/B); git1 was re-covered by another filing before that probe (OPEN=1) while git6 probed OPEN=0 (B). This refill row's id reads 02:53:15Z (D), 681 s after git6's flip and 13 s after the probe stamp (D-vs-B delta, labelled). Squash→this-row-filed = 826 s (C on G/D clocks) | B + D + C |

## The git6 rows that must not be merged

One seat, one morning, at least five distinct rows. Keying any summary on
seat+date instead of row id merges them all:

| Row id | What it is | Clock evidence |
|---|---|---|
| `t_26121121524521ea6a` | SL-X CHECK subject of the audited file; commit `6ac1ded0` 2026-12-12T01:24:34Z (G), board flip 2026-12-12T01:27:08Z (B, audited file `:81`), lag 154 s | G + B |
| `t_261212013308434f58` | **Audited row here**: fill17 study of the row above; squash `80b5d251` 2026-12-12T02:39:29Z (G), done 2026-12-12T02:41:54Z (B) | G + B |
| `t_261212015252eca9f8` | SL-PLAN round-28 row; commit `cc0443df6399` 2026-12-12T02:24:35Z, position 12 of the wave27 git window (`studies/git25-wave27-landing-1212.md:152`) — landed in the wave27 git cluster, not in this 4-row wave | G |
| (id not in this clone) | **Separate HELP-blocked git6 row**: git6 is one of HELP-blocked 7 (git13/21/28/29/41/5/6) at the 2026-12-12T02:34:33Z probe (`studies/git9-wave27-landing-1212.md:78`) and still blocked per this brief (B). Its id is not guessed; it is not the audited row, whose squash is in-clone (E3) while blocked rows by definition have no landing | B |
| `t_261212025315ffa5d5` | This fill3 refill row (cycle128 replacements), filed after the 02:53:02Z probe (D 02:53:15Z) | D |
| (id not in this clone) | A git6 READY awaiting verdict at the 02:34:33Z probe, READYs 02:11Z..02:14Z (B). It may or may not be `t_261212013308434f58`; the clone cannot prove the linkage, so F1 uses it only conditionally | B |

## Findings

1. **READY→LANDED is a named bound, not a number, for this row.** No READY
   stamp for `t_261212013308434f58` is readable in this clone (E2), so the
   exact stage pair the common audit asks for cannot be pointed. What is
   supported: READY precedes the squash (E3) and follows filing, so
   READY→landed lies in (0, 4126 s] on the D/B clocks. Conditionally — *if*
   the git6 READY awaiting verdict at the 02:34:33Z probe (READY in
   02:11Z..02:14Z, B) is this row — then READY→landed lies in
   [1674 s, 1854 s] and READY→squash in [1529 s, 1709 s] (C). The condition
   is stated wherever the bound is used; the audited file's own freeze at
   02:07:24Z (E1) is consistent with, but does not prove, that linkage.
2. **The squash→board leg shrank with the wave: 145 s here vs 198–217 s in
   wave27.** This row's commit→landed is 145 s (E5, C): 53 s below the
   wave27 band minimum of 198 s (n=20, mean 210.6 s, median 212.0 s,
   `studies/git10-wave27-landing-1212.md:68`) and 67 s below its median.
   The other three rows' lags are bounded to [134 s, 158 s] by the two
   spans (E7) — all four below the wave27 minimum. Cause is not claimed:
   a 4-row lander pass plausibly drains faster than a 25-row pass, but
   the spans alone (13 s git, 11 s board) cannot prove mechanism.
3. **First-try, on the only evidence available.** One commit ever touched
   the delivered file and no FIX-shaped commit names the row (E8). Scoped
   to git-visible history: "a READY lands with no later FIX" holds here;
   a board-only FIX leaving no commit would be invisible and is not
   claimed absent.
4. **Squash equivalence verified myself, because the allocation quotes no
   sha.** Subject names row+seat, stat is 1 file / 201 insertions, blob
   is md5-identical between `80b5d251` and HEAD, ancestry is linear
   through the cohort parent chain (E3/E6). These four post-freeze commits
   were already inventoried by `studies/git30-wave27-landing-1212.md`
   (S5 at its HEAD `a6c08562`, committer 2026-12-12T02:53:28Z) — recorded
   there as *not* wave27, which is exactly why they form their own wave
   here and must not be folded into the 198–217 s band.
5. **The refill leg is now the dominant measured loss, as in wave27.**
   Squash→board cost git6 145 s; board→probe cost a further 668 s before
   any refill row existed (E9). Total squash→refill-row-filed: 826 s
   (G/D, C), of which the probe cadence is 668 s — four-fifths. This is
   the same recursion `studies/git12-wave27-landing-1212.md` measured for
   git12 (flip→refill 418 s there), here on a longer probe leg.
6. **My blocked row is a different row, and the study does not touch it.**
   The audited row landed (E3/E4); the HELP-blocked git6 row stayed
   blocked at both freezes (B, table above). Any seat-level statement
   like "git6 landed at 02:41:54Z" is true of `t_261212013308434f58`
   only and false of the blocked row — row ids, not seats, carry landings.

## Sources

Reference date 2026-12-12 (study date above). Tool-class unless marked
method; threshold 60 days for tool, 2 years for method
(`tools/study_freshness_check.py:5,30`). Dates are the measurement/study
dates in this clone, 2026-12-12 unless stated.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill3 brief — wave span, git6 allocation, probe, blocked state | 2026-12-12 | row `t_261212025315ffa5d5` brief (hub): four flips 02:41:47Z..02:41:58Z, git6 done 02:41:54Z, probe 02:53:02Z, HELP-blocked 7 still blocked | tool (60d) | E4/E7/E9, blocked-row row (B) |
| 2 | Audited row's landed commit (this seat, git6) | 2026-12-12 | `80b5d251b0770fae559f60a6298fd58268542a8b`, committer 2026-12-12T02:39:29Z, 1 file / 201 insertions, blob md5 `c9fc6d0d54843cfbf12e05b19728310f` | tool (60d) | E3/E5/E6/E8: subject, stat, parent, equivalence |
| 3 | Audited file itself (deliverable of the audited row) | 2026-12-12 | `studies/git6-wave-landing-1212.md:4,7,81,89-92` at `80b5d251` | tool (60d) | E0/E1/E2: row identity, own freeze 02:07:24Z, predecessor flip, absent-notes statement |
| 4 | Cohort commits git1/git3/git4 + parent chain | 2026-12-12 | `9b73fa4d83af` (02:39:20Z), `951422b11953` (02:39:25Z), `f218ccf47ac8` (02:39:33Z), `git log`/`git show` this run | tool (60d) | E6/E7: 13 s git span, git6 position 3 of 4 |
| 5 | Post-freeze note in the git30 wave27 study | 2026-12-12 | `studies/git30-wave27-landing-1212.md:145-147,169` (HEAD `a6c08562`, 02:53:28Z) | tool (60d) | E7: four commits inventoried as post-freeze, excluded from wave27 lags |
| 6 | Wave27 lag band (preceding 25-row wave) | 2026-12-12 | `studies/git10-wave27-landing-1212.md:68` (n=20, min 198 s, median 212.0 s, mean 210.6 s, max 217 s) | tool (60d) | F2: 145 s vs prior band |
| 7 | Probe-freeze context: READY-awaiting five + HELP-blocked seven | 2026-12-12 | `studies/git9-wave27-landing-1212.md:78` (probe 02:34:33Z, READYs 02:11Z..02:14Z, blocked git13/21/28/29/41/5/6) | tool (60d) | E2/F1 conditional bound; blocked-row separation |
| 8 | Wave27 refill-recursion measurement (git12) | 2026-12-12 | `studies/git12-wave27-landing-1212.md:225-234` (flip→refill 418 s this wave, 455 s previous) | tool (60d) | F5: probe-leg precedent |
| 9 | Study freshness checker (dating thresholds) | 2026-12-12 | `tools/study_freshness_check.py:5,30` (read this run) | tool (60d) | Age classes this file passes; no `tools/test_study_door.py` in clone |

Foundational (not counted): subtracting two UTC instants is proven math,
any age (E5/E7/E9 deltas, computed by stdlib `datetime` this run) — a
definition of the measurement, not a dated claim.

## Ranked fleet lessons (first = do first)

Criteria (1–5, 5 best, weighted; this row's judgement on the evidence
above): latency removed 0.30 · stage-chain recoverability 0.25 ·
false-block safety 0.20 · coverage of the measured gaps (E2, E9) 0.15 ·
cost 0.10.

| Rank | Lesson | Lat. | Rec. | Safe | Cov. | Cost | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | **A. Trigger refill filing on the squash commit, in the lander pass itself** — the squash is in-clone verifiable at 02:39:29Z (E3) and precedes the board flip by 145 s (E5); filing then removes both remaining legs measured here: the 145 s flip lag and the 668 s board→probe leg (E9) — 813 s of the 826 s squash→refill span | 5 | 4 | 4 | 5 | 3 | **4.35** |
| 2 | B. Quote the LANDED sha in the allocation/lander note (this allocation quoted only a done time, E4) — the sha had to be recovered by subject grep + the git30 post-freeze inventory (E7); with it quoted, squash verification is one command | 3 | 4 | 5 | 3 | 5 | **3.85** |
| 3 | C. Stamp READY (and filed/claimed/SEEN) on the row in UTC, and make the READY object reachable — the only change that converts F1's conditional bound into a point READY→LANDED latency next wave | 2 | 5 | 5 | 4 | 3 | **3.75** |
| 4 | D. Key every seat audit, probe and refill by row id, never by seat+date — five distinct git6 rows share this morning (table above); seat-keyed summaries merge a landed row with a still-blocked one | 2 | 4 | 5 | 4 | 4 | **3.60** |
| 5 | E. Probe-cadence refill (status quo) — it produced the 668 s board→probe leg here (E9) and 400–455 s legs in wave27 (F5); keep only as the safety net under A | 1 | 3 | 4 | 2 | 5 | **2.65** |

Winner: A. First executable step: the lander emits the refill filing at
squash time for the flipped seat (same pass that writes the squash), so
the next wave's squash→refill-row-filed drops from the measured 826 s
toward one filing pass. Measurable check: for the next burst wave, report
squash→refill per seat on the G clock; if it is still >= 600 s, or a seat
probes OPEN=0 after its flip, the trigger did not land (H08: baseline
first — baseline here is 826 s, flip lag 145 s, probe leg 668 s).

## Risks and open questions

- Board stamps are brief-supplied (B); git corroborates commit times,
  order and ancestry, not the landed minutes. If the board record
  differs, B cells move and C latencies with them — G cells do not.
- F1's READY range is conditional on an unproven linkage (READY-awaiting
  git6 row = audited row). If the linkage is false, READY→LANDED for
  `t_261212013308434f58` is bounded only by (0, 4126 s] (D/B), and the
  [1674 s, 1854 s] figure must not be quoted without its condition.
- E7's other-three lags are span bounds [134 s, 158 s]; the sibling
  fill3 studies for git3/git4 own their exact allocation stamps. Quoting
  an exact per-row board time for git1/git3/git4 from this file would
  invent numbers this brief does not contain.
- E8's first-try is scoped to git-visible commits; board-only FIX/SEEN
  notes for this row are not in the repo and are named as a gap (E2),
  not reconstructed.
- `tools/test_study_door.py` (the kit's named FIRST-GO check) is absent
  in this clone; the runnable dating check used here is
  `tools/study_freshness_check.py` (source 9).

## FILES

studies/git6-wave27b-landing-1212.md (new, this file only)

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave27b-landing-1212.md` (must be >=5; exit 2 red before this file existed, slug absent verified 2026-12-12)
- Dating: `python3 tools/study_freshness_check.py studies/git6-wave27b-landing-1212.md --today 2026-12-12` (exit 0)
- Squash re-verify: `git show 80b5d251b0770fae559f60a6298fd58268542a8b` + blob md5 of `80b5d251:studies/git6-wave-landing-1212.md` vs tree (identical, E3)
- Full gate: `python3 -m pytest -q`

CHECK outputs (checker sub-agent run, on the pre-READY text of this file,
2026-12-12): brief CHECK -> 47 at that run (49 after this READY block was
pasted, >=5 either way), exit 0; freshness ->
`dated=12 oldest=2026-12-12 reference=2026-12-12`, exit 0;
`python3 -m pytest -q` -> `5069 passed, 4 skipped, 309 xfailed
in 115.20s (0:01:55)`, exit 0; squash spot-checks (stat, parent, blob
md5, ancestry, single-commit history) all match E3/E8.

## READY

READY burst/t_261212025315ffa5d5 cc339c187704754b28166e649789a3214b5cddbc
(The sha above is this study's first commit on the branch; this READY line
lands in the follow-up commit, the git12-wave27 precedent.)
