# git5 pool-health: blocked-row triage for own row t_261211022144710a13 (HELP, 3 FIX rounds, files outside FILES) + the 7-row HELP pattern

Study date: 2026-12-12
Seat: git5 (fill38, cycle168 replacements)
Slug: studies/git5-pool-health-blocked-row-triage-1212.md
Subject row: t_261211022144710a13 (git5, blocked HELP; original landing commit bf11b63, 2026-12-11T05:46:31Z)
This row: t_26121210334933ef4a (id decodes to filed 2026-12-12T10:33:49Z, clock D)
Freeze times: cycle168 census freeze 2026-12-12T10:24:31Z-10:28:04Z (brief); git2 LANDED 2026-12-12T10:26:29Z (3 FIX rounds then LANDED, brief); leader probe at freeze OPEN=11 (11 todo, 0 claimed) per brief.
Thresholds: tool/model/API sources after 2026-10-13 (60 d); method sources after 2024-12-12 (2 y); proven math any age, flagged and not counted (tools/study_freshness_check.py:5-6,30).

## STUDY note (FIRST-GO, before the first edit on this row)

ASKS (5 parts, in order):
1. Triage git5's own blocked row t_261211022144710a13 from the only repo evidence
   (commit bf11b63 landing mirror-flip-visibility-1210.md, 2026-12-11T05:46:31Z) plus the
   brief's HELP/3-FIX-rounds/files-outside-FILES description, with every timestamp labelled
   by clock and no invented numbers.
2. Place it inside the 7-row HELP pattern (git5/6/13/21/28/29/41 blocked since
   2026-12-11T11:28Z) and the git4 blocked->READY flip (2026-12-12T12:44:28Z, sha 914304e9b5e3).
3. State which legs are Absent (hub note chain: claim/SEEN/READY/FIX/HELP note texts and timestamps
   are not in this repo) and never fill them.
4. Compare the own-target vs brief-shape split for the "files outside FILES" ground, reusing
   fix-wave-triage-1210 (G1 split) and the HELP escalation ladder (needs_lead at 4 counted asks).
5. End with >=5 dated sources and a ranked fleet lesson (first = do first).

BEST: the two-clock/absent-leg method of studies/git5-wave37-landing-1212.md (G/B/D/Absent labels)
and the triage split of studies/fix-wave-triage-1210.md (F1-F3, own-target vs brief-shape G1).

DATA: brief allocation for git5 (row t_261211022144710a13, HELP, 3 FIX rounds, files outside FILES);
git log --all --grep=t_261211022144710a13 -> exactly 1 commit bf11b63 (G, 2026-12-11T05:46:31Z);
brief other-open-rows block (7 HELP rows, git4 READY flip, git15 todo since 06:25:08Z);
cycle168 freeze 10:24:31Z-10:28:04Z (B).

PLAN: stand-down check first (target slug absent); evidence table with clocks; 7-row HELP table;
absent-leg table; split analysis; sources; ranked conclusion.

DONE-10/10 (finish line, all testable):
- target file absent before edit (done-when 0 not triggered);
- evidence table with row ids + timestamps + LANDED sha where applicable, clocks labelled;
- >=5 dated sources inside thresholds (brief CHECK: grep -cE date pattern >= 5);
- ranked conclusion, first = do first;
- git status shows only this one studies file added;
- full pytest suite passes, reported with its own output line.

## Question

git5's own row t_261211022144710a13 is one of the 8 blocked rows at the cycle168 freeze
(7 HELP + 1 READY-flipped, per brief). Its described ground is HELP after 3 FIX rounds on a
"files outside FILES" lander FIX. Does that ground clear on a seat-side re-push, or does it need
a brief/mirror fix or a lead DECIDED note first - and what does that imply for the 7-row HELP
pattern as a whole?

## Evidence boundary (read before the tables)

- G = git, measured this session: committer dates converted to UTC, full/log shas, ancestry.
- B = board, from the brief only (checker-counted done_at / freeze instants): not in this repo,
  not re-measured.
- D = decoded from a row id's timestamp segment (pattern of predecessor studies).
- Absent = not in the repo and not in the brief: hub note chain (claim/SEEN/mirror/READY/FIX/HELP
  note texts and timestamps), lander start time, brief-404 events. Absent legs are reported as
  Absent, never filled in.

## Evidence table - git5 own blocked row (all UTC, clocks labelled)

| # | Event | Clock | At | Source |
|---|-------|-------|----|--------|
| E1 | Row filed (id segment 022144) | D | 2026-12-11T02:21:44Z | row id t_261211022144710a13 |
| E2 | Squash landed in git: bf11b638ddebcddf54aa29acf9bc5a8f50f45296 "t_261211022144710a13: brief_rel flip as mirror-landed signal study (fill24 git5), restored on current main as only allocated file" (1 file, +283) | G | 2026-12-11T05:46:31Z (committer 2026-12-11T05:46:31+00:00) | git show bf11b63 |
| E3 | Squash is an ancestor of current HEAD (verified by git merge-base --is-ancestor at scan) | G | measured 2026-12-12 (this session) | git merge-base --is-ancestor bf11b63 HEAD |
| E4 | Commits in --all naming the row | G | exactly 1 | git log --all --grep=t_261211022144710a13 |
| E5 | Derived lag E1->E2 (filed to landed) | derived | 12287 s (3 h 24 m 47 s) | 05:46:31Z - 02:21:44Z |
| E6 | HELP-blocked state (3 FIX rounds, files outside FILES) per brief | B | blocked since 2026-12-11T11:28Z (as one of the 7 HELP rows) | brief other-open-rows block |
| E7 | Derived lag E2->E6 (landed to HELP block) | derived | 20489 s (5 h 41 m 29 s) | 11:28:00Z - 05:46:31Z |
| E8 | Hub note chain claim/SEEN/mirror -> READY -> FIX (x3) -> HELP note times; READY->LANDED latency for the blocked version; brief-404/mirror lag | Absent | - | no hub notes in repo; none quoted in brief for this row |
| E9 | Cycle168 freeze (this study's reference) | B | 2026-12-12T10:24:31Z-10:28:04Z | brief Intent |
| E10 | git2 LANDED (3 FIX rounds then LANDED) in the same freeze window | B | 2026-12-12T10:26:29Z | brief Intent |

Derived legs:
- READY->LANDED latency for the blocked version cannot be bounded: the HELP-blocked row has no LANDED
  commit after E2 (E4 = exactly 1 commit names the row), so any READY->LANDED leg for the FIX rounds
  is Absent. The only measurable landing is E2 at 2026-12-11T05:46:31Z (fill24 cycle55).
- First-try in git: exactly one commit names the row (E4). The 3 FIX rounds are note-chain events not
  visible in git; if they re-squashed, git would show >1 commit (it does not), so they are either
  note-only FIX asks or lander-side holds. Stated, not assumed.
- Mirror lag: no brief-404 evidence for this row in repo or brief (E8). The original squash was
  already an ancestor of HEAD at the cycle168 freeze (E3), so no mirror lag is observable at freeze time.

## The 7-row HELP pattern at the cycle168 freeze (brief, all UTC)

| Seat | Row id (where known) | Blocked since | HELP kind (brief) | Notes |
|------|---------------------|---------------|-------------------|-------|
| git5 | t_261211022144710a13 (this row) | 2026-12-11T11:28Z | HELP, 3 FIX rounds, files outside FILES | original landing bf11b63 2026-12-11T05:46:31Z (G) |
| git6 | (not named in brief) | 2026-12-11T11:28Z | HELP | part of the 7-row set |
| git13 | t_26121102215729bced (per fix-wave-triage Table B) | 2026-12-11T11:28Z | HELP | fix-wave subject (round-3 scope note, 03:57:07Z) |
| git21 | t_261211022205d0d2a7 (per own-help-blocked-path) | 2026-12-11T11:28Z | HELP | READY 04:16:32Z -> HELP 04:22:32Z -> repeat 04:36:38Z |
| git28 | t_2612110222117166a9 | 2026-12-11T11:28Z | HELP | (allocated its own triage study this cycle) |
| git29 | t_261211022213ee3517 | 2026-12-11T11:28Z | HELP | round-3 resubmit 03:56:36Z (READY-but-todo anomaly) |
| git41 | t_26121102222091a7de | 2026-12-11T11:28Z | HELP | HELP 04:36:33Z after post-mirror READY wave |

Standing-row / flip contrasts at the same freeze (brief):
- git4: blocked -> READY flip at 2026-12-12T12:44:28Z on sha 914304e9b5e3 (READY-flipped, not HELP-cleared) - a status flip without a HELP clear.
- git15: todo/unclaimed since 2026-12-12T06:25:08Z (resume confirmed, no pickup; runner cadence watch) - open, not blocked.
- Open goals at freeze: 11 (11 todo, 0 claimed); blocked rows are excluded from OPEN by definition (engine_helper2 ORDER 14:32Z, per brief git22 study).

## Split analysis - "files outside FILES" on this row

Per studies/fix-wave-triage-1210.md F1-F3, the lander FIX wording "changed files outside the
brief's FILES" covers two different causes with opposite clearing moves:

- Own-target G1 (seat-side stray: harness opencode.json, a stray GATES.md, dirty tree): visible in
  `git diff --name-only`, clears by confinement - revert/exclude the stray, new sha + SEEN + READY.
  Clears in minutes inside the wave (fix-wave F2: git49 reverted opencode.json at 03:22:19Z,
  git50 sole-allocated-file at 03:25:00Z).
- Brief-shape G1 (same wording, different cause): `files_of` returns seat tokens or `[]`, so no
  diff the seat produces passes until the brief/mirror gains a plain-path `## FILES`
  (studies/files-section-acceptance-1210.md:35-48). Re-pushing the identical correct diff draws the
  identical FIX. Clears only after the upstream brief/mirror fix (fix-wave F3).

Applied to t_261211022144710a13:
- git evidence: exactly 1 commit names the row (E4) and it is an ancestor of HEAD (E3); the commit's
  single file is studies/mirror-flip-visibility-1210.md (+283 lines), an allocated path. No stray
  file is visible in that commit's diff. So the original landing was clean on the own-target axis.
- The 3 FIX rounds are note-chain events (Absent). They arrived after the landing (E6, 5 h 41 m
  later) and ended in HELP. If they were own-target strays, they would have cleared inside the wave
  (minutes, fix-wave F2) and would not have reached HELP. Reaching HELP after 3 rounds with a
  "files outside FILES" wording is the signature fix-wave F3 predicts for a brief-shape cause left
  in place through round 2 - or for an evidence/status ground (fix-wave F5: git26 had a round-2
  answering commit visible and still read READY-note-but-todo).
- HELP escalation ladder (studies/git16-help-escalation-threshold-1210.md:16-24): HELP-blocked is
  an open ask; needs_lead only at 4 counted unrepaired asks or 24 h unrepaired human-only; kinds 1-2
  (authority/outside-repo grounds) never count. A "files outside FILES" FIX is a seat-side ground
  (kind 3-5 territory), so 3 rounds alone do not reach needs_lead unless a human-only ask is involved.
  The row is therefore still in the repair path, not yet needs_lead - consistent with brief
  git45 (needs_lead currently N, no new condition).

## Sources

| # | Source | Date | Class | Used for |
|---|--------|------|-------|----------|
| S1 | Brief for t_26121210334933ef4a: allocation git5 t_261211022144710a13 (HELP 3 FIX rounds, files outside FILES); 7 HELP rows since 2026-12-11T11:28Z; git4 READY flip 2026-12-12T12:44:28Z sha 914304e9b5e3; git15 todo since 06:25:08Z; cycle168 freeze 10:24:31Z-10:28:04Z; git2 LANDED 10:26:29Z; open 11; scoped landed >=751 | 2026-12-12 | B (board, brief) | E6, E9, E10, 7-row table, contrasts |
| S2 | git show bf11b638ddebcddf54aa29acf9bc5a8f50f45296: committer 2026-12-11T05:46:31Z, 1 file +283 (studies/mirror-flip-visibility-1210.md) | 2026-12-11 | G (git) | E2, E3, E4, E5, E7, split analysis |
| S3 | git log --all --grep=t_261211022144710a13 (exactly 1 commit) + merge-base --is-ancestor check at scan | 2026-12-12 | G (git) | E3, E4, first-try claim |
| S4 | studies/fix-wave-triage-1210.md:1-308 (G1 split own-target vs brief-shape; F1-F5; Table B round-3 subjects) | 2026-12-11 | prior study, 60 d | split analysis, 7-row context |
| S5 | studies/files-section-acceptance-1210.md:35-48 (seat-prefixed files_of tokens, no-heading []) | 2026-12-11 | prior study, 60 d | brief-shape G1 cause |
| S6 | studies/git16-help-escalation-threshold-1210.md:16-24 (HELP-blocked open ask; needs_lead at 4 counted asks or 24 h; kinds 1-2 never count) | 2026-12-10 | prior study, 60 d | ladder, needs_lead reading |
| S7 | studies/git5-wave37-landing-1212.md:54-60,122-149 (absent-leg method, G/B/D/Absent labels) | 2026-12-12 | prior study, 60 d | evidence-boundary method |
| S8 | tools/study_freshness_check.py:5-6,30 (60 d tool / 2 y method thresholds) | 2026-12-12 (in tree) | tool rule | header thresholds, check |

In-threshold dated sources: S1-S8 = 8 (>= 5 required), dated 2026-12-10 to 2026-12-12, inside the
60-day tool threshold at the 2026-12-12 reference.

## Proven math (any age, not counted above)

- Derived lag E1->E2 = 12287 s: 05:46:31 - 02:21:44 = 3 h 24 m 47 s (arithmetic).
- Derived lag E2->E6 = 20489 s: 11:28:00 - 05:46:31 = 5 h 41 m 29 s (arithmetic).
- HELP escalation ladder rung: needs_lead at 4 counted unrepaired asks or 24 h unrepaired human-only;
  kinds 1-2 never count (studies/git16-help-escalation-threshold-1210.md:24). 3 FIX rounds on a
  seat-side ground do not reach that rung unless a human-only ask is involved.

## Ranked conclusion (first = do first)

R1. Read the FIX ground verbatim before choosing the clearing move: this row's evidence (single
    clean allocated-file commit bf11b63, no stray in its diff) leans toward a brief-shape or
    evidence/status ground rather than an own-target stray, but the 3 FIX texts are Absent and must
    be read from the hub notes before R2/R3 are picked. First step: fetch the 3 FIX note texts for
    t_261211022144710a13 and classify each as own-target / brief-shape / secret-scan / adds-nothing /
    evidence, per fix-wave-triage R1.

R2. If any FIX is brief-shape G1: stop re-pushing; wait for the plain-path `## FILES` brief or
    BRIEF-MIRROR to land, then re-push with SEEN + new READY naming the new sha (fix-wave F3).
    Re-pushing the identical diff reproduces the FIX.

R3. If a FIX is evidence/status (git26 pattern): board read, repair the status-vs-note mismatch,
    SEEN before the new READY; verify the K05 sequence; a same-sha re-post loses its old SEEN
    across the intervening FIX (land_gate.py:149-157).

R4. For the 7-row HELP pattern as a whole: treat them as open asks, not as open goals. They free
    seats (H01) but stay held until a DECIDED/repair note answers the ask (git16 ladder). The
    git4 blocked->READY flip (12:44:28Z, 914304e9b5e3) shows a status flip is possible without
    clearing HELP - do not read a flip as a clear.

R5. Keep needs_lead at N (brief git45): 3 rounds on a seat-side ground do not reach the 4-ask or
    24 h human-only rung, and kinds 1-2 (authority/outside-repo) never count. Escalate only if a
    4th unrepaired ask or a 24 h human-only condition appears.

R6. Re-measure per sweep: record ground verbatim, t(FIX), t(SEEN), t(READY), in-HEAD y/n for each
    of the 7 rows. The four fields whose absence caps this study (hub notes not in clone) are what
    would make the next triage a lookup instead of a reconstruction.

## FILES

One new file: studies/git5-pool-health-blocked-row-triage-1212.md (this study). No other file changed.

## CHECK output (measured, not claimed)

Filled after the checker run: brief grep line count, freshness check, and the full
pytest last line are appended to the row's READY note and repeated in the commit message.