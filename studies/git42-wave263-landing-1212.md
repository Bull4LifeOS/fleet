# git42 wave263 landing audit: 404 04:10:26Z -> READY 05:12:49Z (3743 s, 72.6%) -> squash 2ebede2d 05:27:23Z (874 s) -> done 05:36:19Z (536 s); mirror leg dominates

Study date: 2026-12-13
Seat: git42
Slug: git42-wave263-landing-1212
FILES: studies/git42-wave263-landing-1212.md (this file only)
Subject row: t_261213041023703e1b [fill7e], payload studies/git42-wave257-landing-1212.md
This row: t_2612130544390ea60e [fill22c], branch burst/t_2612130544390ea60e

## Stand-down check

- Allocated path absent in working tree and in `git log --all` at first freeze
  2026-12-13T05:49:16Z, HEAD 068963b12fe7532eb4bdc3562a96d94d7c5e1f6a (M, this run).
  No earlier wave263 study exists in this clone, so no stand-down.
- `git status --porcelain` at first freeze showed one pre-existing unstaged
  harness edit (`M opencode.json`, not this row's work, excluded from the commit).
  This change set is only the file named above.

## Freeze times (each stated where used, never pooled)

- Brief stamps (B): the fill22c brief gives clock times only (e.g. 05:36:19Z).
  The date 2026-12-13 is assigned because the subject payload squash committer
  stamp on 2026-12-13 brackets them (M, below); stated here once, not re-derived.
- Subject payload squash (M): 2ebede2d8f837ca6dbf1a536f881d999870efbdf,
  committer 2026-12-13T00:27:23-05:00 = 2026-12-13T05:27:23Z, subject
  "SL-GOAL study git42-wave257-landing-1212 [fill7e] (burst agent git42, row t_261213041023703e1b)".
- This worktree (M): branch burst/t_2612130544390ea60e at HEAD
  068963b12fe7532eb4bdc3562a96d94d7c5e1f6a; first measured 2026-12-13T05:49:16Z.

## Provenance key

- B = fill22c brief allocation/intent stamps for this row (hub-tier relay).
- M = measured in this worktree this run (git replay, date -u).
- D = stated inside the subject payload study itself (wave257 file).
- NIC = not in evidence available here (not in clone); never guessed.

## STUDY note (5 parts, before first edit)

- ASKS: audit the git42 row landed in the 05:34-05:37Z sweep (note chain,
  READY->LANDED latency, first-try vs FIX rounds), >=5 dated sources, ranked lesson.
- BEST: mirror/404 wait, not lander time, is the binding leg for fill7e seats;
  the sweep landed a bimodal READY queue in one 168 s window.
- DATA: brief allocation stamps (B), git replay of the payload squash (M),
  wave257 self-restatements (D), 22-row cohort stamps in the same brief (B).
- PLAN: evidence table with tiers, derived legs with shares, cohort split,
  ranked conclusion, dated source tally; one file only.
- DONE-10/10: evidence table + >=5 dated sources + ranked conclusion present,
  stand-down checked, CHECK grep run green, only this file in the commit.

## Question

For git42's fill7e row t_261213041023703e1b, landed in the cycle263 sweep:
where did the time go between BURST-404 and hub done, was it first-try, and
what should the fleet fix first? Dates below are 2026-12-13 unless stated.

## Evidence boundary

Hub notes are not directly readable from this worktree. The chain therefore
rests on the fill22c allocation (B) for hub stamps, git replay (M) for the
landed payload, and the payload's own restatements (D). The exact BRIEF-MIRROR
stamp and any hub-side FIX notes are NIC: the brief gives their order, not
their times, and absence of FIX in the allocation line is not proof of none
on the hub. Every latency below names its two endpoint tiers.

## Evidence table

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Filing (row-id decode) | 2026-12-13T04:10:23Z | D | Row existed 3 s before the 404 | Hub claim by whom |
| 2 | BURST-404 (brief not readable) | 2026-12-13T04:10:26Z | B | Seat blocked on mirror path at claim | Mirror completion time (NIC) |
| 3 | BRIEF-MIRROR / AGENT-PULSE | between 04:10:26Z and 05:12:49Z | B (order only) | Mirror preceded SEEN | Exact stamp; leg split inside 404->READY |
| 4 | SEEN (pytest on branch) | 2026-12-13T05:12:49Z | B | Tests passed before READY (burst/supervisor.py:537 posts SEEN, then READY) | pytest pass count (not in brief) |
| 5 | READY | 2026-12-13T05:12:49Z, branch burst/t_261213041023703e1b, branch sha 76de4c18e40691a15c767ce5d4453f51bcc067ea | B + D (wave257 READY stanza) | Ready to land from 05:12:49Z | Lander pickup time (NIC) |
| 6 | FIX rounds | none named in allocation chain | B (absence) | First-try at brief tier | No FIX on hub (NIC, see boundary) |
| 7 | Landed squash (payload) | 2ebede2d8f837ca6dbf1a536f881d999870efbdf, committer 2026-12-13T05:27:23Z | M | Payload actually landed, at that second, as that sha | Tree-diff review (out of scope) |
| 8 | Hub done | 2026-12-13T05:36:19Z | B | Row closed in the 05:34:45-05:37:33Z sweep | Which lander pass flipped it |
| 9 | Seat probes after sweep | 05:38:20Z and 05:41:04Z, OPEN=0 both | B | Zero-set identical twice; refill justified | Other seats' states after refill |

Note the three different shas/clocks that must not be conflated: READY branch
sha (row 5, D), landed squash sha (row 7, M), and hub done (row 8, B).

## Derived intervals (stdlib datetime arithmetic, proven math)

| Leg | From -> To | Seconds | Share of 404->done (5153 s) |
|---|---|---|---|
| 404 -> READY (mirror + work) | 04:10:26Z -> 05:12:49Z | 3743 | 72.6% |
| READY -> squash | 05:12:49Z -> 05:27:23Z | 874 | 17.0% |
| squash -> hub done | 05:27:23Z -> 05:36:19Z | 536 | 10.4% |
| READY -> done (total) | 05:12:49Z -> 05:36:19Z | 1410 | 27.4% |
| Filing decode -> 404 | 04:10:23Z -> 04:10:26Z | 3 | 0.1% |

The 536 s squash->done leg includes hub flip lag, not lander work alone;
only the 874 s READY->squash leg bounds lander pickup-to-squash time.

## Cohort (all 22 fill22c allocations, B stamps, this run's arithmetic)

READY->done is bimodal, so a single median (5089-5097 s) describes nobody:

| Group | Seats | READY->done | Reading |
|---|---|---|---|
| Late READY cluster | git11, git16, git17, git23, git29, git42 | 1410-1454 s (spread 44 s) | Ready ~05:10-05:12Z, landed in the same sweep ~23 min later |
| Morning READY queue | other 16 seats | 4854-6121 s | Ready 03:55-04:15Z, waited 81-102 min for the sweep |
| 404 cohort subset | git16, git17, git29, git42 | 404->READY 3611-3743 s | Mirror+work leg tight (60-62 min); git42 longest by 61 s over git17 |

All 22 hub-done stamps fall in 05:34:45Z-05:37:33Z (168 s) while READY stamps
span 03:55:16Z-05:12:49Z: landing was batch/sweep-bound, not per-row-bound.
Subject git42 sits in the late cluster; its 1410 s READY->done is the cohort
minimum by 3 s over git23 (1413 s) — a tie for practical purposes, not a win.

## Findings

1. The pre-READY leg dominates: 3743 s (72.6%) from BURST-404 to READY,
   against 1410 s from READY to done. Anything that speeds the mirror path
   moves this row's life more than any lander speedup can.
2. The 404 cohort agrees tightly (3611-3743 s): the wait is systemic to the
   mirror path, not a one-off slow seat. git42 is slowest of the four by
   seconds, inside the same band.
3. First-try at brief tier: no FIX is named between mirror and READY for the
   subject (row 6, B). Hub-wide absence is NIC, so "no FIX rounds" is a
   brief-tier statement only.
4. Landing latency after READY is mostly queue, not work: morning rows
   waited up to 6121 s (git27) for a sweep that then closed 22 rows in 168 s.
5. Clock conflation is the measurement trap in this chain: decode (D),
   404/READY/done (B), and squash committer (M) differ by construction;
   pooling them misstates legs by up to 536 s (squash->done).

## Ranked conclusion (first = do first)

1. **Stamp and shrink the 404->mirror leg.** Make BRIEF-MIRROR automatic on a
   BURST-404 claim and record the mirror stamp on the row, so 404->mirror and
   mirror->READY are separately measurable. Today they are one 3743 s NIC
   blob (72.6% of the subject's life). (2026-12-13, Findings 1-2)
2. **Land on cadence, not sweep.** Drain READY queues on a timer/threshold so
   morning READYs do not wait 81-102 min for a batch window; judge the lander
   by READY->squash age at pickup, not by rows-per-sweep. (2026-12-13, Finding 4)
3. **Cite the three clocks separately in every allocation**: READY branch sha,
   landed squash sha + committer stamp, hub done. One-line allocations that
   merge them make latency audits unprovable. (2026-12-13, Finding 5)
4. **Record FIX rounds explicitly in allocation lines** (count + last stamp),
   so first-try vs FIX-rounds is evidence, not inference from absence.
   (2026-12-13, Finding 3)

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill22c brief (intent + allocation for git42 and 21 cohort seats) | 2026-12-13 | data / hub stamps, cohort |
| S2 | git replay this run: payload squash 2ebede2d, allocated-path absence in --all | 2026-12-13 | tool/git / landed sha, stand-down |
| S3 | studies/git42-wave257-landing-1212.md (subject payload, decode + READY stanza) | 2026-12-13 | tool / chain rows 1, 5 |
| S4 | studies/git42-wave255-landing-1212.md (same-seat predecessor method) | 2026-12-13 | method / audit form |
| S5 | studies/git11-wave259-landing-1212.md (newest wave cohort form) | 2026-12-13 | method / cohort split |
| S6 | studies/ready-to-landed-latency-1210.md (READY->landed leg method) | 2026-12-10 | method / latency framing |
| S7 | burst/supervisor.py lines 537-538 (SEEN posted before READY) | 2026-12-13 | tool / chain order, read this run |
| S8 | tools/study_freshness_check.py lines 4-6, 30 (60d tool / 2y method rule) | 2026-12-13 | tool / source-dating rule |

Dated tally: S1-S8 = 8 dated sources, all within 60 days of 2026-12-13
(oldest 2026-12-10). Stdlib datetime leg arithmetic is proven math, named
and excluded from the tally per the brief.

## Risks

- Hub stamps are brief-tier (B); a hub replay could shift 404/READY/done by
  seconds and would supply the NIC mirror stamp. Leg shares would stand.
- Date assignment for B stamps rests on the M squash stamp bracketing them;
  a cross-midnight chain would need hub dates restated.
- "First-try" (Finding 3) is brief-tier only until a hub note chain is read.

## CHECK

grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-wave263-landing-1212.md

## FILES

studies/git42-wave263-landing-1212.md
