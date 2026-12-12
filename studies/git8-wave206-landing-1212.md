# git8 wave206 landing (2026-12-12): fill17 seat audit — the rule-class row t_261212164545bc773b -> e86303c 17:11:04Z -> LANDED 17:14:34Z — 12/19 apply, 10/17 flip, 210 s commit->done; age 1,729 s, 2nd-youngest of 17 against the study median 12,366 s; the landed delta is the row's own STUDY note (rule 17 pinned bytes unchanged)

Study date: 2026-12-12
Seat: git8 · Audited row: `t_261212164545bc773b` · This (fill17) row: `t_261212172200e425d0`
Slug: `git8-wave206-landing-1212` · File: `studies/git8-wave206-landing-1212.md`
Landed by the audited row: commit `e86303ccbc78cc1ab3338ac7dfc77c3d91c2aa46` (subject
`SL-C C-restart-midturn: wait for an open turn to close before restarting a seat (burst agent
git8, row t_261212164545bc773b)`), 1 file `+6/-6` (`skills/superleader/references/loop.md`,
all six changed lines inside that file's own STUDY-note comment).

Freeze times: audited row filed 2026-12-12T16:45:45Z (D, row-id decode); landed commit
2026-12-12T17:11:04Z (M, git committer `2026-12-12T12:11:04-05:00`); done/LANDED
2026-12-12T17:14:34Z (B, this brief's git8 allocation line); wave apply window
2026-12-12T17:09:59Z-17:11:49Z, 19 commits (M); flip window 2026-12-12T17:14:03Z-17:14:53Z,
17 allocated seats (B); leader probe 2026-12-12T17:21:00Z, OPEN=0 each (B); this row filed
2026-12-12T17:22:00Z (D, decode of `t_261212172200e425d0`); this file's measurement freeze
2026-12-12T21:03:13Z (`date -u`, this run) at HEAD `6f0e39b2f01fd88e70151e5482db515a58e287a1`
(committed 2026-12-12T20:40:25Z). Nothing after that HEAD is evidence here.
Provenance tiers: **M** measured in git/code this run (2026-12-12) · **B** brief-supplied /
hub-stated 2026-12-12, not re-measurable in this clone · **D** derived by stdlib `datetime`
from quoted clocks · **C** computed from M values · **NIC** not in clone. No number below
rests on an invented timestamp; every derived value names its two inputs.

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git8-wave206-landing-1212.md` -> absent; `git log --all --
studies/git8-wave206-landing-1212.md` -> 0 commits; `ls studies/ | grep -c
'git8-wave206'` -> 0. No other row has landed this file, so this row writes it rather than
standing down.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit this seat's just-landed row `t_261212164545bc773b` — the **rule-class**
  landing of the wave (`SL-C C-restart-midturn`, `skills/superleader/references/loop.md`): its
  note chain claim/SEEN -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, and the class question the wave raises; verify the landed commit
  myself, never from note text alone. Done-when: evidence table with row ids, timestamps and
  the LANDED sha, >= 5 dated sources, a ranked conclusion (first = do first), only this one
  file added, brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5, READY with branch/sha
  and CHECK output.
- **BEST**: Every identity leg is measurable in git: `e86303c` names the row in its subject,
  is an ancestor of HEAD, and its diff (+6/-6) is entirely inside the loop.md STUDY-note
  comment — the rule's pinned bytes are provably untouched, and the row's own pin test
  (`tests/test_exam_restart_midturn_loop.py`) re-runs green at freeze. The wave is a clean
  19-commit linear chain, so apply order, spans and per-row lags recompute exactly. Hub
  instants (claim/SEEN/READY/FIX) stay board-only, so READY->LANDED is a labelled bracket
  whose width equals the row's age — narrow (1,519 s) here, unlike the study rows' 12,000 s
  brackets. The audited row is the only one of the 17 allocated landings that changed a kit
  file rather than adding a study, which is the angle no sibling study in this wave holds.
- **DATA**: Brief clocks (B): audited row done 2026-12-12T17:14:34Z; flip window
  2026-12-12T17:14:03Z-17:14:53Z (19 rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped
  landed >= 901 cycle206); 1 git1 READY row; 7 BURST mirror-404; 7 HELP7-released todo. Git
  clocks (M, this run): `e86303c` at 17:11:04Z, parent `a751192` (17:11:02Z), 1 file +6/-6,
  blob `4ccb87371f49ee147a7c2cce691563869e578119`, ancestry OK, 0 deletion commits for the
  path; the wave replay `1fd5ca5..6ff5f36` = 19 commits 17:09:59Z-17:11:49Z; HEAD blob
  `28b89a36690bb278a917c726670313b7a4d8fc1b` equals `029d793`'s blob. Code (M):
  `notes_of` keeps `by`+`note` and drops the event `at` (`burst/supervisor.py:102-106`);
  `land_gate.decide` holds the READY/SEEN/FIX rules (`superleader/land_gate.py:108-159`); the
  board DB is gitignored and absent (`.gitignore:8`); `tools/` holds only
  `study_freshness_check.py`. Row ages (C): decode every allocated row id, subtract from its
  brief done stamp — 850-20,203 s, study median 12,366 s, this row 1,729 s.
- **PLAN**: (1) stand-down check; (2) pin filing from row-id digits, apply order from git
  parents, done from the brief; (3) verify ancestry, the +6/-6 shape, blob identity
  landed-vs-HEAD and the no-deletion check; (4) sequence-compare apply order against the 17
  brief flip stamps and recompute the lag band/median with stdlib; (5) compute every leg and
  bracket READY->LANDED; (6) first-try by `git log --all --grep` over all refs; (7) measure
  the RESTART-MIDTURN reference-file chain that this row continues; (8) rank fleet lessons.
- **DONE-10/10**: evidence table (note chain with timestamps + LANDED sha); READY->LANDED an
  explicit bracket with both bounds named; first-try verdict with its search stated and
  scoped; the rule-class angle measured (diff shape, pin test, chain); >= 5 dated sources;
  ranked conclusion; CHECK grep measured; one file only in git status (the pre-existing
  harness-owned `opencode.json` edit is not mine, untouched and unstaged).

`tools/test_study_door.py` (the kit's named FIRST-GO check) is absent in this checkout
(`tools/` holds `study_freshness_check.py` only, measured 2026-12-12 this run), so per house
precedent on this seat (`studies/git8-wave186-landing-1212.md`, 2026-12-12) the STUDY note
lives in this, the row's only file, before the edit it governs — the door is not claimed to
pass.

## Question

The burst_lander flipped 19 git rows on 2026-12-12 (done_at 17:14:03Z-17:14:53Z, B), zeroing
the seventeen seats this fill17 brief lists, and the leader probed OPEN=0 on each at
17:21:00Z (B). The common audit for this seat: reconstruct row `t_261212164545bc773b`'s chain
from filing to LANDED, measure READY->LANDED, and say whether it landed first-try. One
adaption this row alone needs: the audited row is **not a study**. It is the wave's single
rule-class landing (`SL-C`), and its landed diff is the row's own STUDY note — so this audit
also asks what a kit-rule row proves that a study row does not, and whether the wave's wait
lived in the study cohort rather than in the rule leg.

## Evidence table

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed; row-id digits `261212164545` parsed YYMMDDHHMMSS (house encoding) | `t_261212164545bc773b` | 2026-12-12T16:45:45Z | D | filing instant; left bracket for claim, READY, mirror leg |
| E2 | Landed commit `e86303ccbc78cc1ab3338ac7dfc77c3d91c2aa46`: subject as quoted above, committer `2026-12-12T12:11:04-05:00`, single parent `a751192a371370465ca49dcaf933935f272a13b9`, author == committer, 1 file +6/-6 (`skills/superleader/references/loop.md`) | audited row | 2026-12-12T17:11:04Z | M (`git show -s --stat` this run) | commit instant; squash shape keeps seat + row id in the subject |
| E3 | Diff shape: all six changed lines sit inside the file's leading `<!-- STUDY note ... -->` comment (the `git show` hunks touch no rule line); rule 17 (line 56), its marker (line 55), its Why line (line 57) and its checklist line (line 109) are byte-identical across the parent and the landed commit | `skills/superleader/references/loop.md` | measured 2026-12-12 | M (this run) | the landed delta is the row's own note; the pinned rule content did not move |
| E4 | Blob identity: blob of `skills/superleader/references/loop.md` is `4ccb87371f49ee147a7c2cce691563869e578119` at `e86303c` and `28b89a36690bb278a917c726670313b7a4d8fc1b` at HEAD, and `git rev-parse 029d793:<path>` == HEAD's blob; `git log --all --diff-filter=D -- <path>` = 0 commits | main chain | measured 2026-12-12 | M (this run) | the landed bytes were replaced by a later note rewrite (`029d793`, row `t_261212181557a0dbc6`), never removed; the git8 wave175 Feed-removal failure mode did not repeat |
| E5 | Ancestry: `git merge-base --is-ancestor e86303c HEAD` exits 0 | main chain | measured 2026-12-12 | M (this run) | the landed sha is on main, an ancestor of HEAD `6f0e39b` |
| E6 | Git-visible attempt count: `git log --all --oneline --grep=t_261212164545bc773b` = 1 commit (E2); `git log --all --oneline -- skills/superleader/references/loop.md` in the window = the chain below, no FIX-shaped subject for this row | all refs | measured 2026-12-12 | M (this run) | first-try at the git-visible level: no re-land, no second landed commit |
| E7 | Branch ref for the audited row: `git for-each-ref` matching `164545bc773b` = 0 (148 `refs/heads/burst/*` refs exist) | all refs | measured 2026-12-12 | M (this run) | patch equivalence against the builder's original tip is NIC, not claimed; the squash drops the branch sha |
| E8 | Claim/SEEN/mirror/READY/FIX instants: absent — the board DB is gitignored and absent (`.gitignore:8`, `.superleader/` nonexistent), and `notes_of` keeps `by`+`note` while dropping each event's `at` epoch (`burst/supervisor.py:102-106`, read 2026-12-12) | `t_261212164545bc773b` | code read 2026-12-12 | M/C | hub legs cannot be point values here; bracket only (below). No brief-404 is named for this row |
| E9 | The audited row's own CHECK claim re-run at freeze: `python3 -m pytest -q tests/test_exam_restart_midturn_loop.py` -> **5 passed in 0.04s** (its STUDY note claimed "5 passed, run 2026-12-12 before this edit"); the pinned fragments it asserts are present at HEAD (marker line 55; `17. When you are about to restart a seat -> check its live turn state first, ...` line 56; indented Why line 57 carrying "mid-turn"; checklist line 109 `- [ ] Before restarting a seat, ... so that no turn is still open?`) | audited row's payload | measured 2026-12-12 | M/C | the audited row's pin-test claim is true at freeze; the rule it pinned is still live at HEAD |
| E10 | P4 precedent cited by the audited row: `tests/test_reference_conflicts_1210.py` pattern P4 — "Rule landed before the row's branch starts ... the honest diff is a pin test, reference untouched", with the RESTART-MIDTURN landing `cd1fff7` named at 2026-12-10T08:32:00-05:00 | 2026-12-12 | tool (0d) | M (read this run) | the note-only shape of E3 is the documented house pattern, not an improvisation |
| E11 | Done/LANDED for the audited row | `t_261212164545bc773b` | 2026-12-12T17:14:34Z | B (this brief's git8 allocation line) | commit -> done = 210 s (D, E2/E11); 12th of 19 commits, 10th of the 17 allocated flips |
| E12 | Apply window: 19 first-parent commits 2026-12-12T17:09:59Z-17:11:49Z (110 s span), 18/18 parent links verified linear behind feed commit `1fd5ca5` (17:00:48Z); payload mix 15 studies + 1 rule (this audited row) + 1 code (git9) | main chain | 2026-12-12T17:09:59Z-17:11:49Z | M (`git rev-list` + parent check, this run) | the apply order is the sequencing clock; this row is the only kit-file change among the 17 |
| E13 | Allocation cross-check: the 17 seat -> row-id pairs in this brief match 17 subject commits exactly; the two other window commits are git5 `d5a2a32` (17:10:24Z, row `t_261212134748fec553`) and git29 `19572f1` (17:10:43Z, row `t_26121213475988846a`), rows outside this brief's 17-seat allocation | 19 rows | 2026-12-12 | M (commits) + B (brief) | no transcription drift; the denominator is 19 commits = 17 allocated + 2 interleaved |
| E14 | Row ages (C): decode each allocated row id to its filing instant and subtract from its brief done stamp -> 850 s (git9) .. 20,203 s (git24), a 23.8x spread; study-class ages 5,203-20,203 s with median **12,366 s** (n=15); the two non-study rows are the two youngest — git9 code 850 s, this audited rule row **1,729 s** | 17 allocated rows | 2026-12-12 | C (from B + D) | the wave's wait lived in the study cohort; the rule leg was born at 16:45:45Z and landed 29 minutes later |
| E15 | Refill legs: leader probe 2026-12-12T17:21:00Z OPEN=0 on each zeroed seat (B); this row filed 2026-12-12T17:22:00Z (D, decode of `t_261212172200e425d0`) | git8 seat / this row | 2026-12-12T17:21:00Z / 17:22:00Z | B + D | LANDED -> probe 386 s; probe -> replacement 60 s; LANDED -> replacement 446 s |
| E16 | HEAD at freeze: `6f0e39b2f01fd88e70151e5482db515a58e287a1`, committed 2026-12-12T20:40:25Z; 69 commits landed in the post-wave window 17:14:53Z-21:03:13Z (13,700 s = 3.8 h), all enumerated this run; working tree carries one pre-existing harness `opencode.json` edit, not this row's | this checkout | 2026-12-12T21:03:13Z | M (this run) | every M cell above is read at this HEAD, before this file existed; the window census behind F9 |
| E17 | RESTART-MIDTURN reference-file chain: 14 commits touched `skills/superleader/references/loop.md` for this one exam case, 2026-12-11T17:30:13Z (`a16fd4b`) through 2026-12-12T19:10:38Z (`029d793`, row `t_261212181557a0dbc6`, after this freeze's target but before it), gaps 0.8-3.2 h; the last *content* change to the four pinned lines is `ace45ac` (row `t_261212114529714a8d`, 2026-12-12T12:10:04Z); the three landings after it (`8cce8dc` 14:25:45Z, `e86303c` 17:11:04Z, `029d793` 19:10:38Z) each changed only their own STUDY note — `git diff 8cce8dc 029d793 -- <path>` = 12 changed lines, all comment lines | `skills/superleader/references/loop.md` | 2026-12-11T17:30:13Z..2026-12-12T19:10:38Z | M (git) + C (gaps) | this audited row is the 13th landing of a closed case; rows keep arriving after the case's content was settled at 12:10:04Z |

## Wave position — 19 git commits in a 110-second window, 17 allocated flips in a 50-second window

All git stamps tier M (committer UTC, executed this run); all hub stamps tier B (this brief);
gaps and lags tier D (executed arithmetic, stdlib `datetime`, 2026-12-12). Positions marked
n/19 (full window) and n/17 (allocated).

| Pos /19 | Pos /17 | Class | Seat | Landed commit (M, UTC) | Gap git (s) | LANDED hub (B) | Gap hub (s) | Commit->flip lag (s) |
|---:|---:|---|---|---|---:|---|---:|---:|
| 1 | 1 | fill23 | git33 | 2026-12-12T17:09:59Z `110cb07` | — | 2026-12-12T17:14:03Z | — | 244 |
| 2 | — | fill18 | git5 | 2026-12-12T17:10:24Z `d5a2a32` | 25 | n/p (outside brief) | — | n/p |
| 3 | 2 | fill18 | git35 | 2026-12-12T17:10:29Z `e773421` | 5 | 2026-12-12T17:14:09Z | 6 | 220 |
| 4 | 3 | fill18 | git44 | 2026-12-12T17:10:35Z `e52b0c2` | 6 | 2026-12-12T17:14:11Z | 2 | 216 |
| 5 | 4 | fill18 | git23 | 2026-12-12T17:10:39Z `5003bf2` | 4 | 2026-12-12T17:14:14Z | 3 | 215 |
| 6 | — | fill18 | git29 | 2026-12-12T17:10:43Z `19572f1` | 4 | n/p (outside brief) | — | n/p |
| 7 | 5 | fill12 | git39 | 2026-12-12T17:10:46Z `5666ee5` | 3 | 2026-12-12T17:14:22Z | 8 | 216 |
| 8 | 6 | fill18 | git17 | 2026-12-12T17:10:49Z `42a2d59` | 3 | 2026-12-12T17:14:24Z | 2 | 215 |
| 9 | 7 | fill12 | git31 | 2026-12-12T17:10:53Z `334e33a` | 4 | 2026-12-12T17:14:26Z | 2 | 213 |
| 10 | 8 | fill8 | git42 | 2026-12-12T17:10:58Z `16303ce` | 5 | 2026-12-12T17:14:29Z | 3 | 211 |
| 11 | 9 | fill12 | git37 | 2026-12-12T17:11:02Z `a751192` | 4 | 2026-12-12T17:14:31Z | 2 | 209 |
| **12** | **10** | **rule (SL-C)** | **git8 (audited)** | **2026-12-12T17:11:04Z `e86303c`** | **2** | **2026-12-12T17:14:34Z** | **3** | **210** |
| 13 | 11 | fill18 | git38 | 2026-12-12T17:11:13Z `7fc2774` | 9 | 2026-12-12T17:14:37Z | 3 | 204 |
| 14 | 12 | fill18 | git26 | 2026-12-12T17:11:21Z `e98ef91` | 8 | 2026-12-12T17:14:40Z | 3 | 199 |
| 15 | 13 | fill12 | git18 | 2026-12-12T17:11:25Z `a95762c` | 4 | 2026-12-12T17:14:42Z | 2 | 197 |
| 16 | 14 | fill1b | git7 | 2026-12-12T17:11:31Z `70dbbeb` | 6 | 2026-12-12T17:14:45Z | 3 | 194 |
| 17 | 15 | fill4 | git10 | 2026-12-12T17:11:39Z `610f1eb` | 8 | 2026-12-12T17:14:48Z | 3 | 189 |
| 18 | 16 | fill16 | git24 | 2026-12-12T17:11:44Z `a487ff9` | 5 | 2026-12-12T17:14:50Z | 2 | 186 |
| 19 | 17 | code (SL-A) | git9 | 2026-12-12T17:11:49Z `6ff5f36` | 5 | 2026-12-12T17:14:53Z | 3 | 184 |

Executed this run: git span 110 s, gaps median 4 s, range 2-25 s; hub span 50 s, gaps median
3 s; allocated commit->flip lags n=17, min 184 s, max 244 s, mean **207.18 s**, median
**210 s**, spread **60 s** = 110 - 50 (D). The audited row is 12th of 19 commits and 10th of
the 17 allocated flips, at exactly the wave median (210 s), with neighbours git37 (209 s) and
git38 (204 s).

## Stage durations (audited row; stdlib `datetime` from E1/E2/E11/E15)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T16:45:45Z -> unknown, inside [filed, commit] | bracket inside 1,519 s | D (E1/E2/E8) |
| claim -> READY | unknown -> unknown, inside [filed, commit] | bracket, shares the 1,519 s above | D (E1/E2/E8) |
| READY -> commit (apply) | unknown (<= commit, gate order, `superleader/land_gate.py:108-159`) -> 17:11:04Z | inside [0, 1,519] s | D (E2/E8) |
| **READY -> LANDED W** | unknown (>= filed, <= commit) -> 17:14:34Z | **bracket 210-1,729 s** (210 s iff READY sat at squash time; 1,729 s iff READY at filing) | D (E1/E2/E11) |
| filed -> commit | 2026-12-12T16:45:45Z -> 17:11:04Z | **1,519 s = 25m19s** | D (E1/E2) |
| commit -> done | 2026-12-12T17:11:04Z -> 17:14:34Z | **210 s = 3m30s** | D (E2/E11) |
| filed -> done (total) | 2026-12-12T16:45:45Z -> 17:14:34Z | **1,729 s = 28m49s** | D (E1/E11) |
| LANDED -> probe | 2026-12-12T17:14:34Z -> 17:21:00Z | **386 s = 6m26s** | D (E11/E15) |
| probe -> this row filed | 2026-12-12T17:21:00Z -> 17:22:00Z | **60 s = 1m00s** | D (E15) |
| LANDED -> this row filed | 2026-12-12T17:14:34Z -> 17:22:00Z | **446 s = 7m26s** | D (E11/E15) |

Note chain as far as this checkout proves it: filed 2026-12-12T16:45:45Z (E1, decoded) ->
[claim / SEEN / READY / FIX instants not in checkout, E8; all inside the 1,519 s
filed->commit bracket] -> lander squash applied 2026-12-12T17:11:04Z as `e86303c` (E2) ->
done / LANDED 2026-12-12T17:14:34Z (E11). Commit -> done is 210 s = **12.15%** of this row's
life, so **87.85%** is pre-commit.

## Findings

**F1 — The rule-class row is the second-youngest of the wave; the study cohort holds the
wait.** Decoded filed instants against brief done stamps (E14): the 15 study rows ran
5,203-20,203 s with median 12,366 s; the two non-study rows — git9 code at 850 s and this
audited rule row at 1,729 s — are the two youngest of the 17, and both are younger than
*every* study row. This row's 28m49s file-to-flip is 1/7.2 of the study median. The wave's
latency is not spread across the cohort; it sits in the study rows.

**F2 — 87.85% of this row's life is pre-commit, but that share is itself the finding.** Filed
-> commit is 1,519 s of the 1,729 s total (D). Compare the study cohort: at the 12,366 s
median age with the same 210 s commit->done leg, a study row is ~98.3% pre-commit. The rule
row moved at roughly 7.6x the study cohort's commit share (12.15% vs 1.7%) — a row born at
16:45:45Z was flipped 29 minutes later, while study rows born around 13:47Z-14:37Z sat for
3-5 hours. Class, not seat pace, separates them.

**F3 — The landed delta is the row's own STUDY note; the pinned rule never moved.** The diff
is +6/-6, entirely inside `skills/superleader/references/loop.md`'s leading HTML comment
(E3): rule 17, its marker, its Why line and its checklist line are byte-identical across the
parent and the landed commit, and the row's pin test re-runs green at freeze (5 passed,
E9). This is the documented P4 pattern — "already-landed => the honest diff is a pin test,
reference untouched" (E10) — and it is the 13th landing of one exam case: 14 commits touched
this file for RESTART-MIDTURN across 25.7 h (2026-12-11T17:30:13Z-2026-12-12T19:10:38Z), the
content settled at `ace45ac` (12:10:04Z), and the three landings since (`8cce8dc`,
`e86303c`, `029d793`) each changed only their own note (E17). The case is closed; rows keep
arriving.

**F4 — READY->LANDED is a bracket whose width equals the row's age.** W = **210 s <= W <=
1,729 s** (D), conditioned on READY falling after filing and at/before the squash (gate
order, M code). The 1,519 s width is exactly the filed->commit span — a young rule row is
cheap to bound, while the sibling study rows carry 12,176-12,391 s-wide brackets for the
same case (E8; `studies/git17-wave206-landing-1212.md`, 2026-12-12). Quoting 210 s as the
READY wait would repeat the fabrication prior audits on this seat censored. The fill17 brief
that replaced the wave186 winner still carries no READY at/sha, so the point value is still
not recorded anywhere.

**F5 — First-try at the git-visible level; attempt count beyond git is NIC.** Exactly one
commit in all refs ever named this row id (E6), and no FIX-shaped or second-landing commit
exists for the file in the window. "First-try" is scoped: the lander squashes
(author == committer, single commit, empty body) and no `burst/t_261212164545bc773b` ref
survives among 148 burst refs (E7), so a branch-level FIX round cannot be counted from main;
a board-only FIX would be invisible here and is not claimed absent. Kit K05 has no evidenced
FIX to answer for this row.

**F6 — The landed content survived; the wave175 failure mode did not repeat.** The landed
blob `4ccb873` was later replaced by `28b89a3` — which equals `029d793`'s blob and HEAD's
(E4) — when row `t_261212181557a0dbc6` renewed the same note 4h56m after this landing. That
is a rewrite by a later landing, not a removal: zero deletion commits exist for the path, and
the pinned fragments plus their pin test are present and green at freeze (E9). The git8
wave175 Feed-removal failure (`studies/git8-wave175-landing-1212.md`, 2026-12-12) is on
record but did not bite this wave.

**F7 — The refill's volatile leg is still the census.** This seat's series: wave175
LANDED->probe 124 s + probe->filed 150 s (274 s total), wave186 42 s + 183 s (225 s), this
wave **386 s + 60 s (446 s)** (E15; seat predecessors). The census leg is again the volatile
one — 6.4x the probe->filed leg here — and the 446 s total is the slowest of the three waves
on this seat. Single observation per wave (n=1 each), stated as a trend to meter, not a fleet
rate. No brief-404/mirror leg is named for this row and its brief was readable at freeze, so
none is priced.

**F8 — The lag band recomputes to median 210 s, and the spread identity holds.** Sorted lags
[184, 186, 189, 194, 197, 199, 204, 209, 210, 211, 213, 215, 215, 216, 216, 220, 244], mean
207.18 s, median **210 s**, n=17 (C, this run); apply span 110 s vs flip span 50 s gives the
measured spread 60 s = 110 - 50 exactly (D). The audited row sits at the median. The sibling
`studies/git38-wave206-landing-1212.md` prints the same pooled median (210 s);
`studies/git26-wave206-landing-1212.md` printed 215 s, corrected by
`studies/git17-wave206-landing-1212.md` (F9 there) and left standing here as the reason
lesson 4 exists.

**F9 — At this row's freeze the other-open-rows picture moved, measurably.** Of the 69
commits landed between 17:14:53Z and the 21:03:13Z freeze (E16): the brief's one git1 READY
row resolved — `fd86a4e` (row `t_26121215153649f807`, SL-PLAN round 37) landed 2026-12-12T
17:25:33Z, **273 s after the probe**, and is an ancestor of HEAD (M). The 7 BURST mirror-404
rows show **no recovery landing** in the window: all 69 commits were enumerated this run and
none names a BRIEF-MIRROR or a burst recovery. The HELP7/PICKUP-RELEASE case did get code:
`d5cdeba` (18:03:39Z) and `3f18a1a` (18:06:03Z), both ancestors of HEAD (M), while the 7
released rows' pickup state is board-only, NIC. Thirteen sibling wave206 studies
(git17, git18, git23, git24, git26, git31, git33, git35, git37, git38, git39, git42, git44)
had landed at freeze; git7, git9 and git10 remain (M, `ls studies/` + `git log --all`).

## Ranked fleet lessons (first = do first)

Criteria, stated before scoring: (1) recoverable seconds on the next similar wave, weight
0.30; (2) measurability of the claim, 0.25; (3) no added landing latency, 0.15; (4)
false-block safety, 0.15; (5) cost, 0.10; (6) coverage of the measured gaps (E8, E14, E17,
F1, F4, F9), 0.05. A lesson this evidence cannot support scores last. Every prior winner is
re-checked for adoption; a rule that failed 3+ cuts unchanged is re-formed rather than
repeated (S02).

| Rank | Lesson | Rec. | Meas. | Lat. | Safe | Cost | Cov. | Weighted |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Write `ready_at` + `ready_sha` into the LANDED note at flip time (lander change).** The landing gate already holds the row's notes when it decides — `land_gate.decide` reads the newest READY note and its sha (`superleader/land_gate.py:108-159`, M this run) — so appending the READY event's `at` and the pushed builder sha to the LANDED note turns every future W from an age-wide bracket into a point value. This was the wave186 winner on this seat and the wave206 winner on git17; re-checked against this fill17 brief it is **still unadopted** (no READY at/sha anywhere in the brief or the landed commit), so it is re-formed here as "do it in the lander, not the brief" — the brief route has now failed two cycles (F4) | 5 | 5 | 5 | 5 | 4 | 5 | **4.90** |
| 2 | **Emit the row class (study / rule / code) and the row age in the brief's per-seat allocation line, and report ages per class.** Measured: the two non-study rows of this wave are its two youngest (850 s, 1,729 s) while the 15 study rows run 5,203-20,203 s, median 12,366 s (F1, E14). One generated field per allocated seat stops a pooled cohort age from hiding that the wait lives in the study rows, and it costs the generator one column | 4 | 5 | 5 | 5 | 5 | 4 | **4.65** |
| 3 | **Mark the expected delta class for an already-landed reference-file rule (note-only) in the brief, and keep its pin test mandatory.** Three consecutive landings of `skills/superleader/references/loop.md` changed only their own STUDY note (+6/-6 each), 25.7 h after the case's content settled (F3, E17). A generated `delta: note-only` marker answers "did content move?" before the seat starts, so the archaeology is not paid again by a later study; it never replaces the pin test, which stayed green (E9) | 4 | 5 | 5 | 5 | 5 | 3 | **4.60** |
| 4 | **Recompute relayed statistics before quoting them.** This run recomputes the lag band 184-244 s, mean 207.18 s, median 210 s (n=17); git38 agrees (210 s) and git26's printed 215 s stays corrected per git17's F9 (F8). Action: any brief or study quoting a band re-derives it from the raw per-row table, and a mismatch is a finding, not smoothing | 3 | 5 | 5 | 5 | 5 | 3 | **4.30** |
| 5 | **Meter the refill census leg (LANDED -> probe) as its own series.** This seat: 124 s, 42 s, now 386 s against probe->filed 150 s, 183 s, 60 s — the census leg is the volatile one and the 446 s total is this seat's slowest refill yet (F7). Action: compute both legs from the probe and the replacement row's id at each freeze; alert on the census leg | 4 | 4 | 4 | 4 | 4 | 4 | **4.00** |
| 6 | **Enumerate the whole git window and attach the denominator.** 19 commits = 17 allocated + 2 interleaved (git5 `d5a2a32`, git29 `19572f1`; E13). Position claims without the interleaved count mislead a later audit; the audited row is 12/19 and 10/17, never "12/17" | 3 | 5 | 3 | 5 | 5 | 3 | **4.00** |
| 7 | **Keep pointer-before-removal for landed bytes.** It did not bite this wave (F6), but the failure mode is on record for this seat (wave175), so the rule stays until removal stops happening without an index pointer | 2 | 3 | 4 | 3 | 4 | 3 | **2.95** |
| 8 | **Never invent the READY second.** The only evidence class that failed on prior waves on this seat: quoting commit->done (210 s) as the READY wait (F4, E8). It is the practice every lesson above replaces | 1 | 2 | 2 | 2 | 5 | 1 | **1.95** |

**Winner: lesson 1 first — write `ready_at` + `ready_sha` into the LANDED note at flip time.**
First executable step: in the landing path, after `land_gate.decide` returns `land` for a
row, append the newest READY note's `at` epoch and the READY sha to the LANDED note the
lander writes; the gate already parses both (`superleader/land_gate.py:108-159`). Baseline
this wave (band 184-244 s, mean 207.18 s, median 210 s, n=17; the audited rule row's bracket
210-1,729 s, all measured 2026-12-12) and compare the next wave's recorded point values
against the same numbers. Lesson 2 is the brief-side companion: one generated column carries
what lesson 1 now writes. Lessons 3-8 keep the gain visible and the numbers honest.

## Risks

- Hub instants (`done_at`, probe, other-open-rows, scoped landed) are brief-relayed board
  facts, not in this clone; if the hub clock moves, the 210 s flip and the 446 s refill move
  together, while filed->squash (git + decode) is unaffected.
- Filing instants rest on the row-id decode (E1); every age and cohort leg (F1, F2, E14)
  inherits that proxy.
- Claim/SEEN/READY-at are NIC; READY->LANDED is the bound 210-1,729 s, and any point value
  would be invented. The audited row's READY sha is not in the clone and not claimed; the
  squash drops it (E7).
- The F9 identification of the brief's git1 READY row as `t_26121215153649f807` is an
  inference from the post-window census (the only git1 row landing after the probe in the
  69-commit window, M); the board's READY state itself is NIC.
- The RESTART-MIDTURN chain census counts commits that touched
  `skills/superleader/references/loop.md` in all refs (E17); a branch-level FIX round that
  never landed would be invisible and is not claimed absent.
- The pin test re-run (E9) proves the rule is live and asserted at freeze; it does not prove
  the audited row's full-suite output, which its note claims (5093 passed, 4 skipped, 312
  xfailed) and which is relayed, not re-run on that tree.
- The pre-existing harness edit to `opencode.json` (model/MCP config, no secret literal,
  present at freeze) is not this row's work and is excluded from the commit.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill17 brief (`t_261212172200e425d0`): git8 allocation `t_261212164545bc773b` done 17:14:34Z; wave 17:14:03Z-17:14:53Z (19 rows, 17 seats zeroed, probe 17:21:00Z OPEN=0, scoped landed >= 901 cycle206); one git1 READY row; 7 BURST mirror-404; 7 HELP7-released todo | 2026-12-12 | data (0d) | E11, E14, E15; F1, F4, F9; other-open-rows section |
| S2 | Squash `e86303ccbc78cc1ab3338ac7dfc77c3d91c2aa46` (`git show -s`/`--stat`/`rev-parse`/`merge-base`/`diff-filter=D`, this clone): parent `a751192`, 1 file +6/-6, blob `4ccb873` landed vs `28b89a3` at HEAD == `029d793`'s blob, 0 deletions, ancestry exit 0 | 2026-12-12T17:11:04Z | tool/git (0d) | E2-E7; F5, F6 |
| S3 | Wave-206 batch replay: `git rev-list 1fd5ca5..6ff5f36` = 19, committers 17:09:59Z-17:11:49Z, 110 s span, one file each, 18/18 linear parent links; payload mix 15 studies + 1 rule (git8) + 1 code (git9) | 2026-12-12 | tool/git (0d) | wave table; F1, F8 |
| S4 | `skills/superleader/references/loop.md` at freeze: marker (line 55), rule 17 (line 56), Why line (57), checklist line (109); `tests/test_exam_restart_midturn_loop.py` -> 5 passed in 0.04s (this run); chain census 14 commits 2026-12-11T17:30:13Z..2026-12-12T19:10:38Z, `git diff 8cce8dc 029d793` = 12 comment-only lines | 2026-12-12 | tool/test (0d) | E3, E9, E17; F3, F6 |
| S5 | Same-seat predecessor studies: `studies/git8-wave186-landing-1212.md` (squash drops the READY evidence, E9 there; refill 42 s + 183 s), `studies/git8-wave175-landing-1212.md` (Feed-removal failure mode; refill 124 s + 150 s) | 2026-12-12 | tool (0d) | F6, F7; ranked criteria |
| S6 | Cross-seat siblings, same wave: `studies/git17-wave206-landing-1212.md` (recomputed median 210 s, mean 207.18 s; the READY-at winner; F4 bracket practice), `studies/git38-wave206-landing-1212.md` (pooled median 210 s agrees), `studies/git26-wave206-landing-1212.md` (median 215 s, corrected) | 2026-12-12 | tool (0d) | F8; ranked rules 1, 4 |
| S7 | Code reads: `notes_of` drops note `at` (`burst/supervisor.py:102-106`); `land_gate.decide` READY/SEEN/FIX rules (`superleader/land_gate.py:108-159`); board DB gitignored (`.gitignore:8`, `.superleader/` absent); `tools/` holds `study_freshness_check.py` only | 2026-12-09 (last touch) | tool (0d) | E8; F4 |
| S8 | P4 precedent: `tests/test_reference_conflicts_1210.py` — "already-landed => the honest diff is a pin test, reference untouched", RESTART-MIDTURN landing `cd1fff7` named at 2026-12-10T08:32:00-05:00 | 2026-12-10 | tool (0d) | E10; F3 |
| S9 | Post-wave window census at freeze: 69 commits 17:14:53Z-21:03:13Z, all enumerated; git1 row `t_26121215153649f807` -> `fd86a4e` 17:25:33Z (ancestor of HEAD); PICKUP-RELEASE code rows `d5cdeba` 18:03:39Z and `3f18a1a` 18:06:03Z (ancestors of HEAD); no BRIEF-MIRROR or burst-recovery commit | 2026-12-12 | tool/git (0d) | E16; F9 |
| S10 | Row-id filing decode (first 12 digits as YYMMDDHHMMSS UTC), method validated 2026-12-10 | 2026-12-10 | method (2y) | every filed instant; F1, F7 |

Dated tally: S1-S10 = 10 dated sources, all inside their 60-day tool/data or 2-year method
class at the 2026-12-12 reference. Proven math (not counted as a source): duration
arithmetic, spans, ratios, medians, means.

## Other open rows at the brief freeze and at this row's freeze

From this row's fill17 brief, cited at the 2026-12-12T17:21:00Z probe and never re-measured
at the hub (tier B): one READY row still awaits a lander verdict (git1); 7 BURST rows are
mirror-404 claimed (mirrors arrived 17:15:29-33Z, recovery pending); 7 HELP7-released rows
are todo-unclaimed with pickup pending ~3 h — evidence only; scoped landed >= 901 (cycle206).
Measured at this row's freeze (tier M, 2026-12-12T21:03:13Z): the git1 READY row resolved as
`fd86a4e` at 17:25:33Z (273 s after the probe, E16/F9 — the identification is an inference,
stated in Risks); the BURST mirror-404 rows show no recovery landing among the 69 post-wave
commits; the HELP7 case got its two code landings at 18:03:39Z and 18:06:03Z while the seven
released rows' pickup stays board-only. None of these is this row's work and none is
re-counted here.

## FILES

studies/git8-wave206-landing-1212.md (new — this row's only changed file)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave206-landing-1212.md`
  (floor >= 5 for Done-when 1).
- Freshness: `python3 tools/study_freshness_check.py studies/git8-wave206-landing-1212.md
  --today 2026-12-12`.
- Full suite: `python3 -m pytest -q`; `git status --porcelain` shows only this file added by
  this row (the pre-existing `opencode.json` edit excluded).

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-wave206-landing-1212.md`
  -> **86**, exit 0 (>= 5 satisfied; 85 before this section's own dated lines were added).
- Freshness: `python3 tools/study_freshness_check.py studies/git8-wave206-landing-1212.md
  --today 2026-12-12` -> `dated=15 oldest=2026-12-09 reference=2026-12-12`, exit 0.
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 78.93s
  (0:01:18)**, exit 0.
- `git status --porcelain`: ` M opencode.json` (pre-existing harness edit, left unstaged)
  and `?? studies/git8-wave206-landing-1212.md` (this row's only added file).

## READY

READY: branch `burst/t_261212172200e425d0`; the tip sha of the commit that adds only
`studies/git8-wave206-landing-1212.md` is the commit that carries this file (the supervisor
push records it; the lander rewrites it on landing). The brief CHECK, freshness tool and
full-suite outputs above go on the row note with the READY, per Done-when 3.

## FILES

studies/git8-wave206-landing-1212.md (new — this file only)