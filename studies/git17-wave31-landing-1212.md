# Wave-31 landing at 04:12:51Z: git17 wave28 study row — squash identity PASS-ID, READY-to-LANDED still NIC, both clocks agree on all 16 enumerated

Slug: `git17-wave31-landing-1212` · Date: 2026-12-12 · Seat: git17 · Row: t_2612120418372ef9cd · Subject row: t_26121203162774fb28
Study date: 2026-12-12

FILES: studies/git17-wave31-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git17, `git17-wave28-landing-1212`,
  t_26121203162774fb28, brief-stated LANDED 2026-12-12T04:12:51Z): its note
  chain claim/SEEN -> READY (at/by/sha) -> LANDED (sha/at), its
  READY->LANDED latency, and whether it landed first-try or after FIX
  rounds. Deliverable: this one file — evidence table with a tier per
  timestamp, >=5 dated sources, ranked conclusion (first = do first).
  The git15 row named in the brief is evidence only, never touched.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git17-wave28-landing-1212.md`, 2026-12-12) already settled the
  tier/NIC discipline for this exact seat one wave earlier, and
  `superleader/land_gate.py` is the in-tree rule a lander mirrors. This
  study adds only the subject row's own landing reconstruction in the
  04:12-04:13Z wave: the landed commit replayed in git, its position in
  both clocks among the 16 enumerated flips, and which note legs a clone
  can never supply. `tools/test_study_door.py` (the FIRST-GO check named
  in the kit) is absent from this clone at HEAD `f4ea304727ec`, so per
  house precedent (`studies/git17-wave28-landing-1212.md:25-28`,
  2026-12-12) the note lives in-file, before the edit it governs.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27`. Subject landed commit
  `00167a07e33a4ff83c19a5d00ccd52b4afb9a6a3` resolves, is an ancestor of
  HEAD, names seat git17 + the subject row id in its subject, and adds
  exactly `studies/git17-wave28-landing-1212.md` (1 file, 256 insertions;
  blob `c5a0ab99c9d75061e2b142990f0ed9883b663eb8` identical at the landed
  commit and at HEAD, absent at parent `ff037d60a4f9`). Brief-stated
  (tier B, hub): 25-row flip window 04:12:13Z-04:13:10Z (57 s) and the
  subject's LANDED second 04:12:51Z. Board DB is not in clone
  (`.gitignore:8` excludes `.superleader/`), so per-note
  claim/SEEN/READY seconds for the subject row are absent unless git
  verifies them. Stand-down red check first: target absent, brief CHECK
  grep exits 2 (2026-12-12).
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD;
  (2) replay the subject landed commit in git (resolve, ancestor,
  subject, files, blob identity landed-vs-HEAD, absence at parent,
  committer UTC converted from -05:00, parent/child neighbours);
  (3) read `land_gate.decide()` as the lander-mirror proof set and grade
  each chain leg M (git/code) vs B (hub brief) vs NIC (not in clone) vs
  D (row-id decode, inference only); (4) compare the 16 enumerated hub
  seconds with the filtered git first-parent order by executed sequence
  comparison; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave31-landing-1212.md`
  >= 5) passes; subject note chain tabulated with tier + freeze per
  timestamp; `git status` shows only this studies file added by this row
  (the pre-existing harness `opencode.json` edit predates this row, is
  untouched, and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

The subject row (`studies/git17-wave28-landing-1212.md`, 2026-12-12)
audited the previous git17 wave25 study row's landing and refused,
correctly, to fabricate its READY->LANDED wait (its lines 179-185). What
can now be said about that row's own landing in the 04:12-04:13Z wave —
in particular its READY->LANDED latency and whether it took FIX rounds —
without repeating the fabrication it warned against? This study answers
leg by leg, one wave deeper in the same recursion.

Freeze times, stated once: hub flip window 2026-12-12T04:12:13Z-
2026-12-12T04:13:10Z (57 s, 25 flips brief-stated, tier B); enumerated
subset in this brief 2026-12-12T04:12:21Z-04:13:10Z (49 s, 16 flips,
tier B); git committer window for the same 16 rows
2026-12-12T04:09:25Z-04:10:09Z (44 s, tier M); subject git committer
stamp 2026-12-12T04:09:46Z (tier M, converted from
2026-12-11T23:09:46-05:00); leader probe 2026-12-12T04:18:25Z with
OPEN=0 for the sixteen allocated seats (tier B); this replay at HEAD
`f4ea304727ec` executed 2026-12-12T04:57:14Z. Context stated in the
brief at that freeze (tier B, not re-measured here): 36 READY rows
still await verdicts, git15 WORKFLOW-PATCH proof landed
2026-12-12T04:01:19Z with FIX row t_261212021054a428f4 DONE (evidence
only, do not touch), and 7 HELP-blocked rows still blocked.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git17-wave28-landing-1212.md` (git17 same seat, 2026-12-12) | Tier grading for the wave25 row; prescribed capturing lander proof at flip time (its lines 205-210); commit->hub lags 201-234 s on the 03:13Z wave | Applies the same grading to the wave28 study's own row landing one wave later, in the 04:12Z wave |
| `superleader/land_gate.py` (`decide()`, lines 110-159) | Newest READY decides; hold on any FIX after it (line 137); READY sha must prefix-match head (lines 139-143); land only with a SEEN in window (lines 146-147) | The mirror, not the lander: no lander implementation in clone, so application here is reconstruction, labelled as such |
| `studies/lander-wave-batching-1210.md` (2026-12-11) | One sequential lander draining a backlog reads as a burst; hub clock shifted +284 s/+290 s from git clock on the 2026-12-10 wave | Tests the shift on this wave: enumerated lags 176-185 s (executed, below) |
| `studies/git17-wave25-landing-1212.md` (2026-12-12) | Same-seat tier discipline two waves earlier; squash PASS-ID form | The recursion chain this study closes for one more wave: wave25 row -> wave28 study -> wave31 study |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = decoded from
the row id's YYMMDDHHMMSS prefix, inference only, never sole support.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Replacement row opened for git17 after its wave28 predecessor flipped: row id `t_26121203162774fb28` decodes to 2026-12-12T03:16:27Z | claim second/by not in clone | D for the decode; NIC for claim note | A plausible opening window only | The claim second or claimer for this row — no claim note in clone |
| 2 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:146-147`) | Nothing alone in clone | That a checker/leader saw the work before READY |
| 3 | READY note (`READY burst/t_26121203162774fb28 <sha>`, form per brief DONE-WHEN 3) | second/by/sha not in clone; the subject file contains no READY line naming a sha | NIC (form: B) | The required input shape only | Its occurrence, second, or the sha it named; the landed commit (row 5) corroborates that a matching sha existed, never when |
| 4 | No FIX after the newest READY (K05); first-try vs FIX rounds | no FIX second in clone | NIC (rule: M, `land_gate.py:137`; K05 `burst/KIT_PREAMBLE.txt:23`) | A hold condition that did not fire, if the hub chain is as brief-stated | A per-row FIX-round count: "none stated" is a tier-B negative (this brief flags separate blocked rows for git21/git41 seats, not git17, 2026-12-12) |
| 5 | Landed commit `00167a07e33a`: subject names git17 + t_26121203162774fb28, 1 file (256 insertions), parent git47 `ff037d60a4f9`, child git16 `194600737ae4` | committer 2026-12-12T04:09:46Z | M | Squash equivalence landed-vs-HEAD: blob `c5a0ab99c9d7` identical at `00167a07` and HEAD `f4ea304727ec`, absent at parent, sole commit in the file's log; ancestor of HEAD | Patch equivalence to the original burst tip — that branch ref is absent from this clone, so landed-vs-original-tip stays NIC |
| 6 | Git-visible retry count: exactly 1 commit in `--all` naming the subject row id, and 1 commit introducing the subject file | logged 2026-12-12 | M | First-try in git-visible terms: no re-land, no second landed commit for this row | Hub FIX rounds before that READY — invisible in git (row 4) |
| 7 | Hub LANDED flip for the subject row | 2026-12-12T04:12:51Z | B | Wave position (table below); commit->flip lag vs row 5 is 185 s (derived M+B, executed arithmetic 2026-12-12) | READY->LANDED latency — no READY second exists (row 3); 185 s must never be quoted as that wait |
| 8 | READY->LANDED latency W | unmeasurable from clone | NIC + B | The honest negative: W needs a READY second this clone does not carry | Any numeric wait for this row; the D-decode interval row-open->hub is 3384 s exactly (03:16:27Z decode to 04:12:51Z) but rests on row 1's inference and must not be quoted as a wait either |
| 9 | D-decode cross-check (label D only) | decode 2026-12-12T03:16:27Z -> commit 3199 s -> hub 3384 s | D (arithmetic: M) | Internal consistency of the decode with rows 5 and 7 orderings | Claim/READY seconds; a decode that agrees with two tiered stamps is still a decode |

Read strictly: rows 5-6 are PASS-ID for the subject (git identity plus
single-commit landing). Rows 2-4 are the lander's gate legs
(`land_gate.decide`, `superleader/land_gate.py:110-159`), reconstructable
as a required proof set but NIC as occurrences in this clone. Row 7 is
the only landing-second evidence and it is tier B. A sentence of the form
"the lander saw READY at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Wave position — 16 hub seconds enumerated, 16 git commits filtered from a 21-commit first-parent window

All hub seconds tier B (brief, 2026-12-12); all git stamps tier M
(committer UTC, executed 2026-12-12); gaps computed 2026-12-12. The full
wave is brief-stated as 25 flips in 57 s; this brief's allocation
enumerates 16 LANDED seconds, so position is stated as 8 of 16
enumerated, never 8 of 25.

| Pos (of 16) | Seat | LANDED hub (B) | Gap hub (s) | Landed commit (M, UTC) | Gap git (s) | Commit->hub lag (s) |
|---|---|---|---|---|---|---|
| 1 | git14 | 2026-12-12T04:12:21Z | — | 2026-12-12T04:09:25Z `c791499fb637` | — | 176 |
| 2 | git20 | 2026-12-12T04:12:30Z | 9 | 2026-12-12T04:09:32Z `e846c8247b60` | 7 | 178 |
| 3 | git34 | 2026-12-12T04:12:33Z | 3 | 2026-12-12T04:09:34Z `15d78e21bc66` | 2 | 179 |
| 4 | git48 | 2026-12-12T04:12:37Z | 4 | 2026-12-12T04:09:37Z `430e4977917c` | 3 | 180 |
| 5 | git33 | 2026-12-12T04:12:39Z | 2 | 2026-12-12T04:09:39Z `72e3292738f0` | 2 | 180 |
| 6 | git37 | 2026-12-12T04:12:42Z | 3 | 2026-12-12T04:09:41Z `86de7de745dd` | 2 | 181 |
| 7 | git47 | 2026-12-12T04:12:49Z | 7 | 2026-12-12T04:09:44Z `ff037d60a4f9` | 3 | 185 |
| 8 | **git17 (subject)** | **2026-12-12T04:12:51Z** | **2** | **2026-12-12T04:09:46Z `00167a07e33a`** | **2** | **185** |
| 9 | git16 | 2026-12-12T04:12:54Z | 3 | 2026-12-12T04:09:57Z `194600737ae4` | 11 | 177 |
| 10 | git21 | 2026-12-12T04:12:56Z | 2 | 2026-12-12T04:09:59Z `78ee31141c00` | 2 | 177 |
| 11 | git41 | 2026-12-12T04:12:58Z | 2 | 2026-12-12T04:10:01Z `214a91acf272` | 2 | 177 |
| 12 | git19 | 2026-12-12T04:13:01Z | 3 | 2026-12-12T04:10:03Z `fc4cd6ff7f6b` | 2 | 178 |
| 13 | git42 | 2026-12-12T04:13:03Z | 2 | 2026-12-12T04:10:04Z `e706201a062f` | 1 | 179 |
| 14 | git24 | 2026-12-12T04:13:05Z | 2 | 2026-12-12T04:10:06Z `0d00abf41c50` | 2 | 179 |
| 15 | git36 | 2026-12-12T04:13:08Z | 3 | 2026-12-12T04:10:08Z `b7871b562f69` | 2 | 180 |
| 16 | git18 | 2026-12-12T04:13:10Z | 2 | 2026-12-12T04:10:09Z `ff871c1fc235` | 1 | 181 |

Enumerated hub span 49 s (gaps 9,3,4,2,3,7,2,3,2,2,3,2,2,3,2; median
3 s); enumerated git span 44 s (gaps 7,2,3,2,2,3,2,11,2,2,2,1,2,2,1;
median 2 s); both computed 2026-12-12. Executed sequence comparison
(2026-12-12): filtering the first-parent chain `c791499fb637^..ff871c1fc235`
(21 commits) to the 16 allocated row ids yields exactly the hub order
above — same sequence, no reordering — with 5 other first-parent commits
interleaved in the window (git10 SL-PLAN round 30, git1-wave29, git5
round2, git6 SL-X, git7 mirror-recovery). Hence the git span is not a run
of 16 consecutive allocated landings: it is 16 allocated commits inside a
21-commit window. The subject's own neighbours are contiguous in both
clocks despite the interleaving elsewhere: git47 -> git17 -> git16 (git
gaps 2 s, 11 s; hub gaps 2 s, 3 s) — the 11 s git gap before git16 has no
interleaved commit in it, yet the hub gap there is only 3 s, which is
why git16's lag drops back to 177 s. Commit->hub lags across the 16
enumerated rows run 176-185 s (executed, median 179 s): a near-constant
~3 minute clock shift with a 9 s spread, tighter than the 201-234 s
(33 s spread) on the 2026-12-12T03:13Z wave
(`studies/git17-wave28-landing-1212.md:157-161`) and consistent with the
+284 s/+290 s hub-vs-git shift measured on the 2026-12-10 wave
(`studies/lander-wave-batching-1210.md`, 2026-12-11), not with per-row
waits.

## Findings

1. **Squash identity is clean; original-tip equivalence is the NIC leg.**
   Commit `00167a07e33a` (2026-12-12T04:09:46Z, tier M) is an ancestor
   of HEAD, names the row id, adds only the subject study, and its blob
   is byte-identical at HEAD — PASS-ID landed-vs-HEAD. The burst branch
   ref for the subject row is absent locally, so patch equivalence
   against the builder's original tip cannot be checked from this
   clone; claiming it would exceed the evidence.
2. **First-try in every visible ledger, unproven on the hub ledger.**
   One commit names the row, one commit introduces the file (tier M),
   and the brief flags separate blocked rows for git21/git41 seats but
   not git17 (tier B negative, 2026-12-12). Hub FIX rounds before the
   landed READY remain NIC; the correct verdict is `git-visible
   first-try`, never `no FIX ever` (definition per
   `studies/git48-lander-first-try-rate-1210.md`, 2026-12-10).
3. **READY->LANDED latency for this row does not exist in clone evidence,
   for the third wave in a row on this seat.** The only derivable
   interval is commit->flip: 2026-12-12T04:09:46Z (M) to
   2026-12-12T04:12:51Z (B) = 185 s across tiers, paired by row id in
   the commit subject. Quoting 185 s (or the D-decode 3384 s) as a READY
   wait would repeat exactly the fabrication the subject study's
   censoring method exists to prevent.
4. **The two clocks agree exactly on the enumerated order, and disagree
   only by a near-constant shift.** Executed comparison (2026-12-12):
   filtered git order = hub order for all 16, medians 3 s (hub) and 2 s
   (git), commit->hub lags 176-185 s. Position claims must carry their
   denominator (8/16 enumerated here); the other 9 flips of the
   brief-stated 25 are unenumerated in this allocation, and the 5
   interleaved first-parent commits explain the git window without
   changing any enumerated position.
5. **The recursion is now three deep, and that is the finding.** The
   subject study prescribed capturing lander proof at flip time
   (`studies/git17-wave28-landing-1212.md:205-210`, 2026-12-12); one
   wave later its own row's gate legs and W are still NIC, and this
   study — auditing it — inherits the same NIC legs. Identity survives
   every wave (blob replay is always possible); latency dies at every
   flip whose READY note is not captured row-keyed. The gap is not
   analytical, it is archival.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY branch/sha/second, SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost three
   times over: for the subject row on 2026-12-12 the gate legs and W are
   NIC forever from clone evidence, and the study that prescribed the
   capture could not capture its own.
2. **Grade every landing in three separate totals** — git identity (M:
   PASS-ID here), hub flip (B: 2026-12-12T04:12:51Z), gate legs/latency
   (NIC) — and never merge them into one "verified". Derived intervals
   across tiers (185 s commit->flip; 176-185 s across the 16) carry
   both tiers in the sentence.
3. **Verify squash equivalence at blob level, and name the unchecked
   leg.** Landed-vs-HEAD blob identity plus single-file log is checkable
   in clone (subject: `c5a0ab99c9d7`, 1 file, 256 insertions);
   landed-vs-original-tip is not, when the burst ref is gone. State both.
4. **Enumerate the whole wave before ranking positions, with the
   denominator attached, and compare sequences by execution.** Hub
   8/16 enumerated vs the brief-stated 25 flips differ by 9
   unenumerated seconds; executed filtering of the 21-commit first-parent
   window (16 allocated + 5 interleaved) is the check that licenses the
   equal-order claim here.
5. **Keep latency censored until the join exists.** Report W only when a
   READY second is captured; until then publish bounds or the
   cross-tier commit->flip lag labelled as such — the method the subject
   study itself used at its 2026-12-12T03:56:31Z replay freeze, repeated
   here at the 2026-12-12T04:57:14Z replay freeze.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git17-wave28-landing-1212.md` (subject study: tier/NIC discipline, prescribed flip-time capture at lines 205-210) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159, read at HEAD `f4ea304727ec`) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git17-wave25-landing-1212.md` (same-seat predecessor: tier grading, squash PASS-ID form) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/ready-to-landed-latency-1210.md` (censored-wait method, `W = LANDED - READY` at line 46) | 2026-12-10 | tool (within 60d) |
| S5 | `studies/git48-lander-first-try-rate-1210.md` (first-try = READY lands with no later FIX) | 2026-12-10 | tool (within 60d) |
| S6 | `studies/lander-wave-batching-1210.md` (hub-vs-git clock shift +284 s/+290 s on the 2026-12-10 wave) | 2026-12-11 | tool (within 60d) |
| S7 | `burst/KIT_PREAMBLE.txt` K05 line 23 (FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y) |
| S8 | Brief for row t_2612120418372ef9cd (hub tier B: 57 s flip window 2026-12-12T04:12:13Z-04:13:10Z, 16 enumerated LANDED seconds incl. subject 04:12:51Z, leader probe 2026-12-12T04:18:25Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S9 | Brief for subject row t_26121203162774fb28 via S1 (hub tier B: wave28 flip window 2026-12-12T03:13:17Z-03:14:30Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S10 | This round's git replay at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (subject commit `00167a07e33a` resolve/ancestor/blob/files/log; 16-row order comparison; executed gap/lag arithmetic 2026-12-12) | 2026-12-12 | tool, measured (within 60d) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S10, read at HEAD) | 2026-12-12 | tool (within 60d) |

11 dated sources; tool sources S1-S6, S8-S11 are within 60 days of 2026-12-12,
method source S7 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave31-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
