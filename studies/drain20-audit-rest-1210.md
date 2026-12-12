# Drain-20 audit remainder: verify the 6 lands neither checker-named nor predecessor-audited

Slug: `drain20-audit-rest-1210` · Date: 2026-12-12 · Seat: git48 · Row: t_261212004558c9c3ac

FILES: studies/drain20-audit-rest-1210.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** The 2026-12-11T05:18:17Z-05:19:31Z wave landed 20 rows in 74 s on
  the hub clock. The checker proof-named 6 seats (git2, git5, git48-fill1,
  git11, git19, git17); the fill15 predecessor study audited 8 of the other 14
  (git12, git18, git26, git35, git36, git38, git40, git50). This row verifies
  >=6 of the 20 not already proof-named, from notes: evidence==LANDED, later
  FIX, SEEN seconds; evidence table with row ids + timestamps, >=5 dated
  sources, ranked recipe (first = do first). Cite predecessors, do not
  duplicate them. Nothing else changes.
- **BEST:** Extend, do not rebuild. The predecessor proof audit
  (`tests/test_drain20_proof_audit_1210.py`, git48 fill15, 2026-12-11) already
  settled identity + FIX/SEEN verdicts for its 8 rows;
  `tests/test_drain20_composition_1210.py` (2026-12-11) already enumerated all
  20 lands on the git clock (E1) and the 12 rows with known hub seconds (E2).
  The unaccounted cell is exactly 6 rows: git3, git4, git37, git1, git34, git49.
  Add only a fresh git replay of those 6 (plus the full-20 accounting check),
  keep predecessor verdicts by citation, never re-derive them.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `bdd9f42ca994`
  (committer 2026-12-11T19:52:59-05:00). Board notes are hub-side, not in this
  clone (predecessor S1/S8 tiering,
  `tests/test_drain20_proof_audit_1210.py:129-140`), so hub LANDED / SEEN / FIX
  seconds are brief-stated (tier B) unless git verifies them. Git verifies
  identity: all 20 E1 sha7 prefixes resolve to unique commits ancestors of
  HEAD whose subjects name seat + row (recomputed this run, 20/20); the 6
  remainder commits span 2026-12-11T05:09:26Z-05:15:23Z. Freeze: checker END
  2026-12-11T05:20:11Z. `tools/test_study_door.py` is absent in this clone
  (checked 2026-12-12), so this note lives in the file itself, per
  landed-study precedent.
- **PLAN:** (1) partition the 20 by name (6 checker-named + 8 predecessor +
  6 remainder) before verifying any row; (2) replay each remainder SHA in git
  (resolve sha7 -> sha12, ancestor, subject, landed file, committer UTC);
  (3) bound hub lags from the wave window, never assign a hub second;
  (4) FIX check per row in two tiers (clone commits vs hub notes), SEEN kept
  aggregate; (5) tabulate pass rates and state residual unknowns at freeze.
- **DONE-10/10:** file exists; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain20-audit-rest-1210.md`
  >= 5) passes; >=6 remainder rows tabulated with evidence==LANDED, later-FIX
  and SEEN columns; `git status` shows only this file; full suite green.

## Question

When a checker proof-names 6 of 20 lands and a predecessor audits 8 more, who
audits the last 6 — and what can a clone-side audit honestly claim for rows
whose brief carried no per-row hub second? Three questions decide each row:
(a) is the cited evidence SHA the commit that landed? (b) did a FIX note land
after the READY it voided, with no new READY answering it (K05)? (c) is there
a measured SEEN second, or only a wave aggregate?

Freeze times, stated once: wave hub 2026-12-11T05:18:17Z-2026-12-11T05:19:31Z
(20 lands, 74 s); checker END 2026-12-11T05:20:11Z; git span of the same 20
2026-12-11T05:08:48Z-05:16:09Z (441 s, gaps 4-64 s, median 18 s, recomputed
2026-12-12); this replay at HEAD `bdd9f42ca994` on 2026-12-12.

## Accounting: 20 = 6 named + 8 predecessor + 6 remainder

Partition by name, checked against the E1 20-list
(`tests/test_drain20_composition_1210.py:239-260`) before any row is audited:

- **Checker-named (6, excluded):** git2, git5, git48-fill1 (hub LANDED
  2026-12-11T05:18:56Z), git11 (`5a939735048a`, 2026-12-11T05:18:23Z), git19
  (`4d1942ad2958`, 2026-12-11T05:18:30Z), git17 (`263c8a5e2728`,
  2026-12-11T05:18:39Z) — per predecessor
  (`tests/test_drain20_proof_audit_1210.py:166-172`).
- **Predecessor-audited (8, cited not duplicated):** git12 `3101a4c19992`,
  git18 `fbf731b4308d`, git26 `a624103bb085`, git35 `668e705d37ae`,
  git36 `1bf7c051e997`, git38 `a32a3180c5d7`, git40 `d226d8555eb5`,
  git50 `b45d214a8b96` — verdicts PASS-ID with per-row FIX/SEEN detail in the
  predecessor table (`tests/test_drain20_proof_audit_1210.py:174-183`).
- **Remainder audited here (6):** git3, git4, git37, git1, git34, git49 —
  E1 positions #2, #6, #9, #10, #15, #17.

Cross-check by subject tag (composition E4, 2026-12-11): 14 `[fillN]`-tagged
= predecessor 8 + named fill (git11, git19, git17, git48) + remainder fill23
(git34, git49); 6 SL-tagged = named (git2 SL-X, git5 SL-PLAN) + remainder
(git3 SL-X, git4 SL-C, git37 SL-F, git1 SL-G). 14 + 6 = 20; the remainder is
SL-heavy (4 of 6), which is why the brief's per-row hub seconds — enumerated
mostly for fill seats — never reached these rows.

## Evidence table (6 remainder rows, this audit)

| Seat | Row id | Evidence sha12 (sha7 in E1) | Commit UTC (git, replay 2026-12-12) | Hub LANDED | Hub lag bound | evidence==LANDED | Later FIX | SEEN s | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| git3 | t_261211035259e486b1 | 1cc8fec58220 (`1cc8fec`) | 2026-12-11T05:09:26Z | unknown (wave window only) | 531-605 s | yes: resolves, ancestor of HEAD, subject names seat+row, file `skills/superleader/references/self-improvement-retro.md` | none in clone: 1 commit names this row (`git log --all --grep`); hub notes absent, tier-B negative | none per-row (aggregate only) | PASS-ID, PARTIAL-NOTE |
| git4 | t_261211035303b5c7b1 | ac7be074086e (`ac7be07`) | 2026-12-11T05:11:56Z | unknown | 381-455 s | yes: ancestor, `skills/superleader/references/loop.md` | none in clone (1 commit); tier-B negative | none per-row | PASS-ID, PARTIAL-NOTE |
| git37 | t_2612110352497fcbbe | aae494279798 (`aae4942`) | 2026-12-11T05:12:41Z | unknown | 336-410 s | yes: ancestor, `skills/superleader/references/memory-playbook.md` | none in clone (1 commit); tier-B negative | none per-row | PASS-ID, PARTIAL-NOTE |
| git1 | t_2612110352510d06ef | fdbd66d9782f (`fdbd66d`) | 2026-12-11T05:12:46Z | unknown | 331-405 s | yes: ancestor, `skills/superleader/references/fleet-health-doctor.md` | none in clone (1 commit); tier-B negative | none per-row | PASS-ID, PARTIAL-NOTE |
| git34 | t_2612110246055ee73a | a3b76e8eb1bf (`a3b76e8`) | 2026-12-11T05:15:05Z | unknown | 192-266 s | yes: ancestor, `tests/test_lander_pause_signals_1210.py` (this seat's fill23 predecessor row, composition `:192-194`) | none in clone (1 commit); tier-B negative | none per-row | PASS-ID, PARTIAL-NOTE |
| git49 | t_261211024626ce0497 | bc7d40f459c5 (`bc7d40f`) | 2026-12-11T05:15:23Z | unknown | 174-248 s | yes: ancestor, `tests/test_lander_throughput_ceiling_1210.py` | pre-land only: round-2 commit `d479588` 2026-12-11T03:22:19Z (`studies/fix-wave-triage-1210.md:160`, ground: `opencode.json` reverted, own-target) precedes this final commit; no READY second available to close K05 order | none per-row | PASS-ID, PARTIAL-NOTE |

Hub lag bounds are computed (wave window 2026-12-11T05:18:17Z-05:19:31Z minus
git committer second), not point lags: no per-row hub second exists for these
6 in the brief (composition E2 `:286` lists exactly git1, git2, git3, git4,
git5, git34, git37, git49 as unknown hub times — remainder 6 plus named
git2/git5). SEEN evidence for the wave is the checker aggregate "SEEN
05:01-05:11Z mostly" plus the 19-flip cohort window 2026-12-11T05:01:45Z-
05:06:33Z (composition `:212-220`); assigning either to a single remainder row
would invent data. Identity replay method: `git rev-parse <sha7>`, then
`git merge-base --is-ancestor <full> HEAD`, subject + `git show` file list —
all 6 resolve, all 6 ancestors, at HEAD `bdd9f42ca994`, 2026-12-12.

## Findings (pass rates, computed not estimated)

1. **Accounting closes 20/20.** 6 checker-named + 8 predecessor-audited + 6
   remainder = 20, no seat double-counted, no seat missing (E1 positions
   account for every row). Categorized is not the same as note-complete —
   see finding 4.
2. **Identity is 6/6 here and 20/20 wave-wide.** Every remainder evidence SHA
   resolves to a landed commit naming the same seat + row, ancestor of HEAD.
   Replaying all 20 E1 prefixes this run gives 20/20, including named git2
   (`bdc8aaa09f10`) and git5 (`9e490476f5b2`), whose sha12 the predecessor
   never enumerated. No wrong-SHA proof anywhere in the wave.
3. **Remainder rows are the note-poor tail.** Hub LANDED seconds known:
   12/20 wave-wide, 0/6 remainder. Exact per-row SEEN/READY point values
   (composition E3): 7 rows, 0/6 remainder. The brief enumerated seconds for
   fill seats; the 4 SL-kit remainder rows (git3, git4, git37, git1) landed
   at E1 #2/#6/#9/#10 with skill-doc files, not test carriers, and carry no
   per-row seconds at all.
4. **Later-FIX is a tier-B negative for 5 rows, PARTIAL for git49.** Clone
   side: exactly one commit in `--all` names each remainder row — its landing
   commit — so no post-land FIX commit exists in this clone for any of the 6.
   That is weaker than a hub-note replay (notes are absent here). git49 did
   have a pre-land round-2 FIX commit (`d479588`, 2026-12-11T03:22:19Z,
   ground own-target `opencode.json` reverted —
   `studies/fix-wave-triage-1210.md:160`); it precedes the final commit
   `bc7d40f459c5`, but without its READY second the K05 order cannot be
   closed from clone evidence — PARTIAL, same treatment as predecessor git12.
5. **Hub lag bounds shrink along the wave.** Remainder commit->hub-wave lags
   bound at 531-605 s (git3, E1 #2) down to 174-248 s (git49, E1 #17): the
   git clock spanned 441 s while the hub recorded 74 s, so early commits
   necessarily show the widest bounds. Bounds are the honest unit here; a
   point lag would be fabricated precision.

## Ranked recipe (first = do first)

1. **Partition by name before auditing any row.** Exclude checker-named and
   predecessor-audited seats explicitly (here 6 + 8), then audit only the
   unaccounted cell (here 6). Never re-prove a named row, never silently
   expand a predecessor sample.
2. **Replay identity in git for the remainder.** Resolve sha7 -> sha12,
   ancestry, seat+row in subject, landed file (6/6 here; 20/20 wave-wide).
   Machine-cheap and catches the false-proof class outright.
3. **Bound hub seconds; never invent them.** A row with no per-row hub
   second gets a wave-window lag bound (174-605 s here), labelled unknown —
   not a copied neighbour second.
4. **Tier the FIX check.** Clone commit grep (1 commit per remainder row)
   proves "no FIX commit in this clone", a tier-B negative. Pre-land FIX
   rounds (git49 `d479588` 2026-12-11T03:22:19Z) stay PARTIAL-NOTE until a
   READY second closes K05 order; never upgrade either to FIX-PASS.
5. **Keep SEEN aggregate for remainder rows.** "SEEN 05:01-05:11Z mostly"
   and the 19-flip window 05:01:45-05:06:33Z stay ranges; exclude remainder
   rows from point-value latency tables built downstream.
6. **State the residual at freeze.** After this audit: 20/20 categorized,
   20/20 identity-proven, but 8/20 hub seconds and 13/20 exact SEEN/READY
   seconds still unknown at checker END 2026-12-11T05:20:11Z. Say both
   numbers; rounding categorized up to note-complete is the false-proof
   this audit exists to stop.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Row brief t_261212004558c9c3ac, git48 allocation (checker-named set git2/git5/git48-fill1/git11/git19/git17, >=6 remainder required, freeze context) | 2026-12-11 | tool (hub ledger relay) |
| S2 | `tests/test_drain20_proof_audit_1210.py` (git48 fill15 predecessor: 8 unnamed verdicts, named set, tiering) | 2026-12-11 | tool |
| S3 | `tests/test_drain20_composition_1210.py` (E1 20-list, E2 hub-known 12/20, E3 SEEN/READY points, E4 composition) | 2026-12-11 | tool/data |
| S4 | `studies/fix-wave-triage-1210.md` (git49 round-2 commit `d479588` 2026-12-11T03:22:19Z, own-target ground) | 2026-12-11 | tool |
| S5 | `studies/evidence-sha-discipline-1210.md` (which SHA proves what) | 2026-12-11 | tool |
| S6 | `studies/verify-gate-evidence-1210.md` (close bar: independent CHECK, no later FIX) | 2026-12-10 | tool |
| S7 | `studies/ready-proof-taxonomy-1210.md` (proof shape, board-absent note tiering) | 2026-12-10 | tool |
| S8 | `git` replay at HEAD `bdd9f42ca994` (resolve/ancestor/subject/files/committer UTC for all 20 E1 prefixes; per-row `--grep` FIX scan) | 2026-12-12 | tool (measured) |

8 dated sources; S1-S8 are tool-class within 60 days of 2026-12-12. Hub note
seconds are S1-tier (brief-stated); nothing hub-side was re-measured in this
clone, and no per-row hub second was invented for the 6 remainder rows.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain20-audit-rest-1210.md`
must be >= 5; `git status` shows only this file added.

Files: studies/drain20-audit-rest-1210.md
