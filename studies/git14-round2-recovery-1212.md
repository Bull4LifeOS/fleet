# Round-2 FIX recovery at git14: main-conflict FIX 2026-12-12T01:39:21Z -> rebase -> READY 2026-12-12T02:00:02Z -> LANDED 2026-12-12T02:12:51Z

Slug: `git14-round2-recovery-1212` · Date: 2026-12-12 · Seat: git14 ·
This row: t_2612120224195ad64b · Subject row: t_2612120048395b90af
(`own-wave18-update-1210` [fill19], landed 2026-12-12T02:12:51Z per brief)

FILES: studies/git14-round2-recovery-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Full recovery-chain audit of my own just-landed row
  t_2612120048395b90af: note chain claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at, READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + ranked fleet lesson. Stand-down if this file
  landed first from another row. Deliverable: this one file only.
- **BEST:** Extend, do not rebuild. The landed subject study itself
  (`studies/own-wave18-update-1210.md`, appendix lines 229-323,
  2026-12-12) already records the add/add conflict and the rebase onto
  origin/main `73d1955`; `superleader/land_gate.py` (2026-12-09) is the
  in-tree lander-mirror rule; `studies/git43-refix-landing-1212.md`
  (2026-12-12) is the closest two-generation FIX-chain template. This
  study adds only the recovery legs the subject could not carry: the
  FIX/READY/LANDED seconds (brief tier), the squash-equivalence check
  of READY sha `fe332e260daa` against the landed commit, and the wave
  position. No new tool; no hub second is upgraded to measured.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`. Landed commit
  `22575e3c6fb194aa9e26e2a7f5b45f1a075a67de` (committer
  2026-12-11T21:09:21-05:00 = 2026-12-12T02:09:21Z) resolves, is an
  ancestor of HEAD, names seat git14 + the subject row id, and changes
  exactly 1 file (+114/-12). Brief-stated (tier B, hub): FIX
  2026-12-12T01:39:21Z (main-conflict), re-READY 2026-12-12T02:00:02Z
  sha `fe332e260daa`, LANDED 2026-12-12T02:12:51Z, leader probe
  2026-12-12T02:24:04Z OPEN=0. No board DB in clone, so claim, SEEN,
  first-READY and FIX-author seconds are absent (NIC) and never invented.
- **PLAN:** (1) stand-down check (file absent, brief CHECK red first:
  grep exit 2, verified 2026-12-12); (2) replay the landed commit
  (resolve, ancestor, parent, stat, hunks, committer UTC) and test
  squash equivalence against the brief READY sha; (3) tabulate the
  chain with a tier per timestamp and recompute every leg;
  (4) place the landing in the brief's 2026-12-12T02:12:49Z-02:13:47Z
  wave; (5) ranked conclusion, first = do first.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-round2-recovery-1212.md`
  >= 5) passes with the measured count recorded in CHECK below;
  evidence table carries row ids + timestamps + LANDED sha with tiers;
  freshness check exit 0; `git status` shows only this studies file
  added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is untouched, and is excluded from the commit);
  full suite green via `python3 -m pytest -q`, last line on the READY note.

Stand-down: `studies/git14-round2-recovery-1212.md` did not exist before
this round (verified 2026-12-12, grep exit 2), so Done-when 0 is not
triggered.

## Question

The subject row needed a round-2 FIX: a main-conflict (add/add on the
same study file) at 2026-12-12T01:39:21Z, a rebase, a fresh READY at
2026-12-12T02:00:02Z naming sha `fe332e260daa`, and a LANDED flip at
2026-12-12T02:12:51Z (all brief tier B, 2026-12-12). Which legs settle
the recovery, does the landed commit actually carry the READY'd work
after two rebases changed its sha twice, and what is the ranked fleet
lesson when the next seat hits an add/add conflict?

Freeze times, stated once: census 2026-12-12T00:47:00Z (19 seats at
zero, git14 included, brief via predecessor); subject row filed
2026-12-12T00:48:39Z (row-id decode, derived); branch base
`73d19559f212` committer 2026-12-12T01:52:47Z (tier M); hub FIX/READY/
LANDED/probe seconds on 2026-12-12 (tier B); wave window
2026-12-12T02:12:49Z-2026-12-12T02:13:47Z (58 s, brief); this replay
at HEAD `a6c0856` on
2026-12-12, after the brief's leader probe at 2026-12-12T02:24:04Z.

## Evidence table — recovery chain, graded per leg

Tiers: M = measured in git/code in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Census: git14 zero open (1 of 19 seats) | 2026-12-12T00:47:00Z | B | The refill gap the subject row was filed to close | Any per-note second |
| E2 | Subject row filed (`t_261212004839...`) | 2026-12-12T00:48:39Z, 99 s after E1 | D (`studies/drain20-order-1210.md:132-133`, 2026-12-12) | Filing followed the census promptly | Claim instant — filing decode is not a claim note |
| E3 | First commit `da90282` (base `bdd9f42`) conflicted add/add with the git17 file on origin/main | 2026-12-12 (date only) | M-text (`studies/own-wave18-update-1210.md:233-236`); object NIC | The conflict class was add/add sequencing, not a code defect | The first commit's own second |
| E4 | FIX note (main-conflict) | 2026-12-12T01:39:21Z; filed->FIX 3042 s (derived B+D) | B | Round-2 recovery starts here; build+first-attempt window is bounded by E2-E4 | FIX author, FIX text beyond "main-conflict", or the pre-FIX first-READY second |
| E5 | Rebase onto origin/main `73d1955`, git17 landed base preserved, collision-note updates only | base committer 2026-12-12T01:52:47Z | M-text (`own-wave18-update-1210.md:234-236,321-323`) | The repair was sequencing, not rework | The rebase commit's own second (see E7) |
| E6 | Intermediate state at HEAD `73d1955`: no git14 commit yet | 2026-12-12T01:52:47Z | M (`studies/fill19-fill27-landed-rate-1212.md:116-120`, 2026-12-12) | The recovery had not landed by the fill19 freeze; consistent with FIX at E4 | Anything after 2026-12-12T01:52:47Z |
| E7 | Branch READY sha `fe332e260daa` (full form brief-side) | commit second not in clone | B (sha); M-negative: object absent locally, branch ref gone from origin (verified 2026-12-12) | The sha the re-READY named | Byte-equality of its patch — re-measurable only via E8 |
| E8 | Re-READY note naming E7 | 2026-12-12T02:00:02Z; FIX->READY 1241 s (derived B) | B (rule form M, `superleader/land_gate.py:110-159`, 2026-12-09) | K05 answered: a new READY after the FIX, so the hold E4 created is discharged at brief tier | SEEN second (NIC) or claim second (NIC) |
| E9 | Landed (squash/replay) commit `22575e3c6fb1`, parent `fc96b6a1cf25`, 1 file `studies/own-wave18-update-1210.md` +114/-12, subject names git14 + t_2612120048395b90af | committer 2026-12-12T02:09:21Z (from -05:00); parent committer 2026-12-12T02:09:18Z | M (`git show` this round) | The READY'd work landed as exactly its allocated file; lander replayed it onto then-current main 3 s before stamping it | That the hub flip second (E10) is this commit's second |
| E10 | Hub LANDED flip for the subject row | 2026-12-12T02:12:51Z; READY->LANDED 769 s, squash->LANDED 210 s, FIX->LANDED 2010 s (derived B+M) | B | Wave position (below); the lander leg is 38.3% of FIX->LANDED | Git identity by clock proximity — pairing is by row id in E9's subject |
| E11 | Leader probe: OPEN=0 for git14 | 2026-12-12T02:24:04Z; 673 s after E10 (derived B) | B | Landing drained the seat, as expected; not a reversal | Current state after 2026-12-12T02:24:04Z |
| E12 | This row filed (`t_261212022419...`) | 2026-12-12T02:24:19Z, 15 s after E11 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |

Missing by name (NIC, never interpolated): claim note, SEEN note,
pre-FIX first-READY instant, FIX author. Without the first-READY
second, filed->FIX (3042 s, E2->E4) cannot be split into build,
check and FIX-writing sub-legs.

## Squash equivalence — READY sha vs LANDED sha (verified, not assumed)

The brief warns LANDED shas are the lander's note text, so equivalence
was checked in git 2026-12-12, not taken from the note:

- READY sha (brief, E7) `fe332e260daa...` != LANDED sha (M, E9)
  `22575e3c6fb1...`. The shas differ because the work was rebased
  twice: builder `da90282` (base `bdd9f42`, E3) -> branch commit on
  `73d1955` (E5/E7) -> lander replay on `fc96b6a` (E9). Sha equality
  is therefore the wrong test for a rebase recovery.
- The landed commit is an ancestor of HEAD `a6c0856` and both
  `16ffac0` (git17's landed same-file commit, 2026-12-12T01:24:19Z)
  and `73d1955` are ancestors of `22575e3` (M, `git merge-base
  --is-ancestor`, 2026-12-12). The add/add conflict is resolved by
  sequencing: the landed tree carries git17's study and git14's
  appendix in the one file, no file lost.
- Landed diff hunks (M, `git show 22575e3`): four small collision-note
  hunks at the head of the file plus the appendix hunk
  (`@@ -219,3 +223,101 @@`, lines 229-323 of the landed file). That
  shape matches the appendix's own record (E5: git17 base preserved
  except collision-note updates recording landing order).
- Honest limit: byte-equality against the pre-squash branch patch
  is NIC — the `fe332e26` object is absent from this clone and its
  branch ref is gone (E7, M-negative 2026-12-12). Verdict: PASS-ID
  (row-id + single-file + hunk shape + ancestry), not byte-proven.

## Wave position

All seconds tier B (brief, 2026-12-12); order/gaps computed 2026-12-12.
The brief states 25 flips in 2026-12-12T02:12:49Z-2026-12-12T02:13:47Z
(58 s) and enumerates 24 allocated seats. The subject at
2026-12-12T02:12:51Z is 2 s into the window (3.4%), 2nd of the 24
enumerated (after git42 at 2026-12-12T02:12:49Z, the brief-stated first
flip); the 25th flip's seat is not enumerated in this brief, so the
ordinal is "2nd of 24 enumerated", never "2nd of 25". Recovery rows
landed at the front of this wave, not the tail (contrast
`studies/git43-refix-landing-1212.md` 2026-12-12: 45 s into its 53 s
2026-12-12T01:26:49Z wave). Position is batching evidence only.

Other-rows context at freeze (brief, 2026-12-12, decays immediately):
30 READY rows awaited verdicts (READYs 2026-12-12T02:04Z-02:14Z) and 7
HELP-blocked rows stayed blocked; git15 t_261210102432740d25 stays
PAUSED/untouched. Cited as state at the 2026-12-12T02:24:04Z probe
freeze only, never as current state.

## Findings

1. **Round-2, not first-try — and the FIX was sequencing, not rework.**
   The chain filed->FIX->re-READY->LANDED carries one FIX round
   (E4->E8). The conflict class was add/add on one file (E3): git17
   landed first, so the repair preserved the landed base and appended
   (E5, E9 hunks). Nothing in the landed diff reworks git17's content.
2. **The builder leg dominates recovery.** FIX->READY 1241 s is 61.7%
   of FIX->LANDED 2010 s (E4/E8/E10, derived); READY->LANDED is 769 s
   (38.3%), of which the lander's own replay-to-stamp leg is 210 s
   (E9->E10). Any "recovery speed" claim for this row is mostly a
   builder-rebase measurement, not a lander measurement.
3. **Two rebases, two sha changes; pair by row id + stat + hunks.**
   `da90282` -> `fe332e260daa` -> `22575e3` (E3/E7/E9). In a rebase
   recovery the READY sha never equals the LANDED sha, so land_gate's
   sha-prefix leg (`superleader/land_gate.py:139-143`, 2026-12-09)
   applies to the branch head at gate time, and post-hoc pairing must
   use the row id in the landed subject plus single-file stat and
   hunk shape (E9), never clock proximity (E9->E10 is 210 s).
4. **K05 is satisfied by construction at brief tier.** A FIX after a
   READY voids landability until a new READY answers it
   (`burst/KIT_PREAMBLE.txt` K05; `land_gate.py:134-137`). Here the
   FIX (E4) precedes the deciding READY (E8), so no post-READY FIX
   was needed for the lander to proceed — but the SEEN and per-note
   FIX-check seconds remain NIC in clone (E8).
5. **Front-of-wave position is consistent with an early READY.**
   READY at 2026-12-12T02:00:02Z predates the wave by 769 s; the
   subject landed 2 s into a 58 s wave with 30 READYs still queued at
   census (brief, 2026-12-12). Batch order followed, it does not prove
   queue discipline — one row cannot rank a lander.
6. **Zero-at-probe closes the loop in 673 s.** LANDED
   2026-12-12T02:12:51Z -> probe OPEN=0 at 2026-12-12T02:24:04Z ->
   this row filed 2026-12-12T02:24:19Z (E10/E11/E12). A landing
   predictably drains its seat; the refill trigger fired on the zero
   reading, 15 s later by row-id decode.

Honest negatives: no hub recompute was possible offline (no board DB
in this clone), so E4/E8/E10/E11 stay tier B forever from clone
evidence. The branch commit behind E7 was not byte-compared (object
absent, E7); equivalence rests on E9's identity, stat, hunks and
ancestry. The 3042 s filed->FIX window (E2->E4) is a bound, not a
split.

## Ranked conclusion (first = do first)

1. **On an add/add main-conflict FIX, rebase-and-append before any
   rework:** preserve the landed base verbatim, update only the
   collision notes, append after it. Measured here 2026-12-12:
   FIX->READY 1241 s (E4->E8) with git17 content intact in the landed
   tree (E9 ancestry).
2. **Pair READY to LANDED by row id + single-file stat + hunk shape
   when rebases changed the sha** (E9 vs E7); never demand sha
   equality and never pair by clock proximity. State PASS-ID as
   PASS-ID, with byte-equality labelled NIC when the branch object
   is gone.
3. **Capture gate legs at flip time, row-id keyed** — claim, SEEN,
   first READY, FIX text/author, branch head sha — before the burst
   branch dies. This row lost four instants to NIC (E4/E7/E8); the
   next recovery audit should not have to bound filed->FIX at 3042 s.
4. **Quote recovery legs with their tiers and splits:** builder leg
   FIX->READY 1241 s (61.7%) vs lander leg READY->LANDED 769 s
   (38.3%) vs replay stamp 210 s — never one merged "recovery took
   2010 s" that blames or credits the wrong seat.
5. **Treat wave position as batching evidence only.** Front-of-wave
   (2 s in, E10) is consistent with an early READY; it proves nothing
   about queue fairness while 30 READYs awaited verdicts at freeze
   (brief, 2026-12-12).
6. **Refill on the zero reading, not on a timer:** probe
   2026-12-12T02:24:04Z -> this row filed 15 s later (E11->E12,
   derived). Landing drains the seat; that is the trigger working.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | `studies/own-wave18-update-1210.md` landed by commit `22575e3c6fb1` (git14 appendix lines 229-323: conflict, rebase base, collision notes) | 2026-12-12 | tool (60d) — E3, E5, E9 hunks |
| S2 | This row's brief t_2612120224195ad64b (hub tier B: FIX 2026-12-12T01:39:21Z, READY sha `fe332e260daa` 2026-12-12T02:00:02Z, LANDED 2026-12-12T02:12:51Z, wave, probe, 30 READY / 7 HELP-blocked context) | 2026-12-12 | method (2y) — E4, E7, E8, E10, E11 |
| S3 | This round's git replay at HEAD `a6c08562fa2b` (`git show 22575e3`, ancestry of `16ffac0`/`73d1955`, `fe332e26` object absent, branch ref gone) | 2026-12-12 | tool (60d) — E7-negative, E9, equivalence |
| S4 | `studies/fill19-fill27-landed-rate-1212.md` (state at HEAD `73d1955`: git14 commit absent) | 2026-12-12 | tool (60d) — E6 |
| S5 | `studies/git12-zero-recovery-landing-1212.md` (FIX trio cohort: git5/git14/git41 main-conflict rebases) | 2026-12-12 | tool (60d) — E4 cohort context |
| S6 | `superleader/land_gate.py` (`decide()` legs lines 110-159; sha-prefix 139-143; FIX-after-READY hold 134-137) | 2026-12-09 | tool (60d) — E8 rule form, Finding 3/4 |
| S7 | `burst/KIT_PREAMBLE.txt` K05 (FIX after READY voids landability until a new READY) | 2026-12-10 | method (2y) — Finding 4 |
| S8 | `studies/conflicts-rebase-patterns-1210.md` (rebase / union / rework options for same-file conflicts) | 2026-12-11 | tool (60d) — Finding 1 options |
| S9 | `tools/study_freshness_check.py` (60d tool / 2y method freshness rule) | 2026-12-10 | tool (60d) — source classes above |

9 dated sources; tool sources S1, S3-S6, S8, S9 are within 60 days of
2026-12-12, method sources S2, S7 within 2 years. Hub note seconds
(claim/SEEN/first-READY/FIX-author) are absent (NIC) wherever graded
above; nothing hub-side was re-measured in this clone, and no number
above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-round2-recovery-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git14-round2-recovery-1212.md` exit 0; `git status` shows only
this file added by this row. Measured counts are carried on the row
READY note with the suite last line (pasting the freshness summary
here would add dated lines and inflate the brief grep count).
