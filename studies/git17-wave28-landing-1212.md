# Wave-28 landing at 03:14:22Z: git17 wave25 study row — squash identity PASS-ID, READY-to-LANDED still NIC, both clocks agree on enumerated order

Slug: `git17-wave28-landing-1212` · Date: 2026-12-12 · Seat: git17 · Row: t_26121203162774fb28 · Subject row: t_261212022422cefcd8
Study date: 2026-12-12

FILES: studies/git17-wave28-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git17, `git17-wave25-landing-1212`,
  t_261212022422cefcd8, brief-stated LANDED 2026-12-12T03:14:22Z): its note
  chain claim/SEEN -> READY (at/by/sha) -> LANDED (sha/at), its
  READY->LANDED latency, and whether it landed first-try or after FIX
  rounds. Deliverable: this one file — evidence table with a tier per
  timestamp, >=5 dated sources, ranked conclusion (first = do first).
  The git15 PAUSED/FIX row named in the brief is evidence only, never
  touched.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git17-wave25-landing-1212.md`, 2026-12-12) already settled the
  tier/NIC discipline for this exact seat one wave earlier, and
  `superleader/land_gate.py` is the in-tree rule a lander mirrors. This
  study adds only the subject row's own landing reconstruction in the
  03:13-03:14Z wave: the landed commit replayed in git, its position in
  both clocks among the 15 enumerated flips, and which note legs a clone
  can never supply. `tools/test_study_door.py` (the FIRST-GO check named
  in the kit) is absent from this clone at HEAD `a6574fd07902`, so per
  house precedent (`studies/git24-wave27-landing-1212.md:37-38`,
  2026-12-12) the note lives in-file, before the edit it governs.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e`. Subject landed commit
  `0c9320ea41ca11138fc1e981475be789aa8e1325` resolves, is an ancestor of
  HEAD, names seat git17 + the subject row id in its subject, and adds
  exactly `studies/git17-wave25-landing-1212.md` (1 file, 232 insertions;
  blob `f686deff3823fc2d0dc2cea110d6b199a3d01651` identical at the landed
  commit and at HEAD, absent at parent `88f474bdf2b2`). Brief-stated
  (tier B, hub): 25-row flip window 03:13:17Z-03:14:30Z (73 s) and the
  subject's LANDED second 03:14:22Z. Board DB is not in clone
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
  D (row-id decode, inference only); (4) compare the 15 enumerated hub
  seconds with the filtered git first-parent order by executed sequence
  comparison; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave28-landing-1212.md`
  >= 5) passes; subject note chain tabulated with tier + freeze per
  timestamp; `git status` shows only this studies file added by this row
  (the pre-existing harness `opencode.json` edit predates this row, is
  untouched, and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

The subject row (`studies/git17-wave25-landing-1212.md`, 2026-12-12)
audited the previous git17 row's landing and refused, correctly, to
fabricate its READY->LANDED wait (its lines 95-96, 170-174). What can now
be said about that row's own landing in the 03:13-03:14Z wave — in
particular its READY->LANDED latency and whether it took FIX rounds —
without repeating the fabrication it warned against? This study answers
leg by leg, one wave deeper in the same recursion.

Freeze times, stated once: hub flip window 2026-12-12T03:13:17Z-
2026-12-12T03:14:30Z (73 s, 25 flips brief-stated, tier B); enumerated
subset in this brief 2026-12-12T03:13:17Z-03:14:28Z (71 s, 15 flips,
tier B); git committer window for the same 15 rows
2026-12-12T03:09:23Z-03:11:05Z (102 s, tier M); subject git committer
stamp 2026-12-12T03:11:01Z (tier M, converted from
2026-12-11T22:11:01-05:00); leader probe 2026-12-12T03:16:09Z with
OPEN=0 for the fifteen allocated seats (tier B); this replay at HEAD
`a6574fd07902` executed 2026-12-12T03:56:31Z. Context stated in the
brief at that freeze (tier B, not re-measured here): ~35 READY rows with
READYs 2026-12-12T03:01Z-03:11Z still await verdicts, git15 pause applied
with FIX row t_261212021054a428f4 claimed by engine_helper2 (evidence
only, do not touch), and 7 HELP-blocked rows still blocked.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git17-wave25-landing-1212.md` (git17 same seat, 2026-12-12) | Tier grading for the predecessor row; squash PASS-ID form; commit->flip lag labelled cross-tier (198 s there); prescribed capturing lander proof at flip time (its lines 188-192) | Applies the same grading to the wave25 study's own row landing one wave later, in the 03:13Z wave |
| `superleader/land_gate.py` (`decide()`, lines 110-159) | Newest READY decides; hold on any FIX after it (line 137); READY sha must prefix-match head (lines 139-143); land only with a SEEN in window (lines 146-147) | The mirror, not the lander: no lander implementation in clone, so application here is reconstruction, labelled as such |
| `studies/lander-wave-batching-1210.md` (2026-12-11) | One sequential lander draining a backlog reads as a burst; hub clock shifted +284 s/+290 s from git clock on the 2026-12-10 wave | Tests the shift on this wave: enumerated lags 201-234 s (executed, below) |
| `studies/git12-wave27-landing-1212.md` (2026-12-12) | Wave27 genre: row-id decode labelled D, commit->hub substitute for READY->LANDED, stand-down + freeze form | Same-wave form for wave28; this row's subject, positions, and commit are new |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone; D = decoded from
the row id's YYMMDDHHMMSS prefix, inference only, never sole support.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Replacement row opened for git17 after its wave25 predecessor flipped: row id `t_261212022422cefcd8` decodes to 2026-12-12T02:24:22Z | claim second/by not in clone | D for the decode; NIC for claim note | A plausible opening window only | The claim second or claimer for this row — no claim note in clone |
| 2 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:146-147`) | Nothing alone in clone | That a checker/leader saw the work before READY |
| 3 | READY note (`READY burst/t_261212022422cefcd8 <sha>`, form per brief DONE-WHEN 3) | second/by/sha not in clone; the subject file contains no READY line naming a sha | NIC (form: B) | The required input shape only | Its occurrence, second, or the sha it named; the landed commit (row 5) corroborates that a matching sha existed, never when |
| 4 | No FIX after the newest READY (K05); first-try vs FIX rounds | no FIX second in clone | NIC (rule: M, `land_gate.py:137`; K05 `burst/KIT_PREAMBLE.txt:23`) | A hold condition that did not fire, if the hub chain is as brief-stated | A per-row FIX-round count: "none stated" is a tier-B negative (this brief flags git41's allocated row as a round-2 recovery, not git17) |
| 5 | Landed commit `0c9320ea41ca`: subject names git17 + t_261212022422cefcd8, 1 file (232 insertions), parent git48 `88f474bdf2b2`, child git47 `5f376c64c8fa` | committer 2026-12-12T03:11:01Z | M | Squash equivalence landed-vs-HEAD: blob `f686deff3823` identical at `0c9320ea` and HEAD `a6574fd07902`, absent at parent, sole commit in the file's log; ancestor of HEAD | Patch equivalence to the original burst tip — that branch ref is absent from this clone, so landed-vs-original-tip stays NIC |
| 6 | Git-visible retry count: exactly 1 commit in `--all` naming the subject row id, and 1 commit introducing the subject file | logged 2026-12-12 | M | First-try in git-visible terms: no re-land, no second landed commit for this row | Hub FIX rounds before that READY — invisible in git (row 4) |
| 7 | Hub LANDED flip for the subject row | 2026-12-12T03:14:22Z | B | Wave position (table below); commit->flip lag vs row 5 is 201 s (derived M+B, executed arithmetic 2026-12-12) | READY->LANDED latency — no READY second exists (row 3); 201 s must never be quoted as that wait |
| 8 | READY->LANDED latency W | unmeasurable from clone | NIC + B | The honest negative: W needs a READY second this clone does not carry | Any numeric wait for this row; the D-decode interval row-open->hub is 3000 s exactly (02:24:22Z decode to 03:14:22Z) but rests on row 1's inference and must not be quoted as a wait either |
| 9 | D-decode cross-check (label D only) | decode 2026-12-12T02:24:22Z -> commit 2799 s -> hub 3000 s | D (arithmetic: M) | Internal consistency of the decode with rows 5 and 7 orderings | Claim/READY seconds; a decode that agrees with two tiered stamps is still a decode |

Read strictly: rows 5-6 are PASS-ID for the subject (git identity plus
single-commit landing). Rows 2-4 are the lander's gate legs
(`land_gate.decide`, `superleader/land_gate.py:110-159`), reconstructable
as a required proof set but NIC as occurrences in this clone. Row 7 is
the only landing-second evidence and it is tier B. A sentence of the form
"the lander saw READY at HH:MM:SS" for this row would invent a timestamp;
this study does not write one.

## Wave position — 15 hub seconds enumerated, 15 git commits filtered from a 24-commit first-parent window

All hub seconds tier B (brief, 2026-12-12); all git stamps tier M
(committer UTC, executed 2026-12-12); gaps computed 2026-12-12. The full
wave is brief-stated as 25 flips in 73 s; this brief's allocation
enumerates 15 LANDED seconds, so position is stated as 14 of 15
enumerated, never 14 of 25.

| Pos (of 15) | Seat | LANDED hub (B) | Gap hub (s) | Landed commit (M, UTC) | Gap git (s) | Commit->hub lag (s) |
|---|---|---|---|---|---|---|
| 1 | git11 | 2026-12-12T03:13:17Z | — | 2026-12-12T03:09:23Z `e056b193b345` | — | 234 |
| 2 | git16 | 2026-12-12T03:13:24Z | 7 | 2026-12-12T03:09:48Z `8a0e05872dd4` | 25 | 216 |
| 3 | git18 | 2026-12-12T03:13:32Z | 8 | 2026-12-12T03:09:55Z `e9545e9c2a6d` | 7 | 217 |
| 4 | git20 | 2026-12-12T03:13:35Z | 3 | 2026-12-12T03:10:09Z `9ff8ba54a736` | 14 | 206 |
| 5 | git41 | 2026-12-12T03:13:38Z | 3 | 2026-12-12T03:10:12Z `d9e6e2137121` | 3 | 206 |
| 6 | git9 | 2026-12-12T03:13:40Z | 2 | 2026-12-12T03:10:15Z `527657cf3ae7` | 3 | 205 |
| 7 | git12 | 2026-12-12T03:13:52Z | 12 | 2026-12-12T03:10:20Z `67fb637df6f9` | 5 | 212 |
| 8 | git44 | 2026-12-12T03:14:00Z | 8 | 2026-12-12T03:10:24Z `a6c9e79cc066` | 4 | 216 |
| 9 | git10 | 2026-12-12T03:14:02Z | 2 | 2026-12-12T03:10:26Z `e9b40fcf2c61` | 2 | 216 |
| 10 | git42 | 2026-12-12T03:14:07Z | 5 | 2026-12-12T03:10:32Z `624ce39a8e57` | 6 | 215 |
| 11 | git45 | 2026-12-12T03:14:11Z | 4 | 2026-12-12T03:10:34Z `14fafebe2435` | 2 | 217 |
| 12 | git19 | 2026-12-12T03:14:17Z | 6 | 2026-12-12T03:10:52Z `60e0769c597d` | 18 | 205 |
| 13 | git48 | 2026-12-12T03:14:20Z | 3 | 2026-12-12T03:10:59Z `88f474bdf2b2` | 7 | 201 |
| 14 | **git17 (subject)** | **2026-12-12T03:14:22Z** | **2** | **2026-12-12T03:11:01Z `0c9320ea41ca`** | **2** | **201** |
| 15 | git47 | 2026-12-12T03:14:28Z | 6 | 2026-12-12T03:11:05Z `5f376c64c8fa` | 4 | 203 |

Enumerated hub span 71 s (gaps 7,8,3,3,2,12,8,2,5,4,6,3,2,6; median
4.5 s); enumerated git span 102 s (gaps 25,7,14,3,3,5,4,2,6,2,18,7,2,4;
median 4.5 s); both computed 2026-12-12. Executed sequence comparison
(2026-12-12): filtering the first-parent chain `e056b193b345^..5f376c64c8fa`
(24 commits) to the 15 allocated row ids yields exactly the hub order
above — same sequence, no reordering — with 9 other first-parent commits
interleaved in the window (five SL-PLAN round-29 rows, one SL-X, one
SL-A, git31-wave27, git2-wave27). Hence the git span is not a run of 15
consecutive allocated landings: it is 15 allocated commits inside a
24-commit window, and the two largest git gaps (25 s before git16, 18 s
before git19) straddle interleaved non-allocated commits. The subject's
own neighbours are contiguous in both clocks despite the interleaving
elsewhere: git48 -> git17 -> git47 (git gaps 2 s, 4 s; hub gaps 2 s,
6 s). Commit->hub lags across the 15 enumerated rows run 201-234 s
(executed): a near-constant ~3.4 minute clock shift, consistent with
the +284 s/+290 s hub-vs-git shift measured on the 2026-12-10 wave
(`studies/lander-wave-batching-1210.md`, 2026-12-11), not with per-row
waits.

## Findings

1. **Squash identity is clean; original-tip equivalence is the NIC leg.**
   Commit `0c9320ea41ca` (2026-12-12T03:11:01Z, tier M) is an ancestor
   of HEAD, names the row id, adds only the subject study, and its blob
   is byte-identical at HEAD — PASS-ID landed-vs-HEAD. The burst branch
   ref for the subject row is absent locally, so patch equivalence
   against the builder's original tip cannot be checked from this
   clone; claiming it would exceed the evidence.
2. **First-try in every visible ledger, unproven on the hub ledger.**
   One commit names the row, one commit introduces the file (tier M),
   and the brief flags round-2 recovery for git41's allocated row but
   not git17 (tier B negative). Hub FIX rounds before the landed READY
   remain NIC; the correct verdict is `git-visible first-try`, never
   `no FIX ever` (definition per `studies/git48-lander-first-try-rate-1210.md`,
   2026-12-10).
3. **READY->LANDED latency for this row does not exist in clone evidence,
   for the second wave in a row on this seat.** The only derivable
   interval is commit->flip: 2026-12-12T03:11:01Z (M) to
   2026-12-12T03:14:22Z (B) = 201 s across tiers, paired by row id in
   the commit subject. Quoting 201 s (or the D-decode 3000 s) as a READY
   wait would repeat exactly the fabrication the subject study's
   censoring method exists to prevent.
4. **The two clocks agree exactly on the enumerated order, and disagree
   only by a near-constant shift.** Executed comparison (2026-12-12):
   filtered git order = hub order for all 15, both medians 4.5 s,
   commit->hub lags 201-234 s. Position claims must carry their
   denominator (14/15 enumerated here); the other 10 flips of the
   brief-stated 25 are unenumerated in this allocation, and the 9
   interleaved first-parent commits explain the git span without
   changing any enumerated position.
5. **The recursion is now two deep, and that is the finding.** The
   subject study prescribed capturing lander proof at flip time
   (`studies/git17-wave25-landing-1212.md:188-192`, 2026-12-12); one
   wave later its own row's gate legs and W are still NIC, and this
   study — auditing it — inherits the same NIC legs. Identity survives
   every wave (blob replay is always possible); latency dies at every
   flip whose READY note is not captured row-keyed. The gap is not
   analytical, it is archival.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY branch/sha/second, SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost twice
   over: for the subject row on 2026-12-12 the gate legs and W are NIC
   forever from clone evidence, and the study that prescribed the
   capture could not capture its own.
2. **Grade every landing in three separate totals** — git identity (M:
   PASS-ID here), hub flip (B: 2026-12-12T03:14:22Z), gate legs/latency
   (NIC) — and never merge them into one "verified". Derived intervals
   across tiers (201 s commit->flip; 201-234 s across the 15) carry
   both tiers in the sentence.
3. **Verify squash equivalence at blob level, and name the unchecked
   leg.** Landed-vs-HEAD blob identity plus single-file log is checkable
   in clone (subject: `f686deff3823`, 1 file, 232 insertions);
   landed-vs-original-tip is not, when the burst ref is gone. State both.
4. **Enumerate the whole wave before ranking positions, with the
   denominator attached, and compare sequences by execution.** Hub
   14/15 enumerated vs the brief-stated 25 flips differ by 10
   unenumerated seconds; executed filtering of the 24-commit first-parent
   window (15 allocated + 9 interleaved) is the check that licenses the
   equal-order claim here.
5. **Keep latency censored until the join exists.** Report W only when a
   READY second is captured; until then publish bounds or the
   cross-tier commit->flip lag labelled as such — the method the subject
   study itself used at its 2026-12-12 freeze, repeated here at the
   2026-12-12T03:56:31Z replay freeze.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git17-wave25-landing-1212.md` (subject study: tier/NIC discipline, prescribed flip-time capture at lines 188-192) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159, read at HEAD `a6574fd07902`) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git12-wave27-landing-1212.md` (wave27 analogue: D-decode labelling, commit->hub substitute) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/ready-verdict-latency-1212.md` (censored-wait method, subject of the subject study) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/ready-to-landed-latency-1210.md` (`W = LANDED - READY` definition, lines 46-57) | 2026-12-10 | tool (within 60d) |
| S6 | `studies/git48-lander-first-try-rate-1210.md` (first-try = READY lands with no later FIX) | 2026-12-10 | tool (within 60d) |
| S7 | `studies/lander-wave-batching-1210.md` (hub-vs-git clock shift +284 s/+290 s on the 2026-12-10 wave) | 2026-12-11 | tool (within 60d) |
| S8 | `burst/KIT_PREAMBLE.txt` K05 line 23 (FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y) |
| S9 | Brief for row t_26121203162774fb28 (hub tier B: 73 s flip window 2026-12-12T03:13:17Z-03:14:30Z, 15 enumerated LANDED seconds incl. subject 03:14:22Z, leader probe 2026-12-12T03:16:09Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S10 | This round's git replay at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (subject commit `0c9320ea41ca` resolve/ancestor/blob/files/log; 15-row order comparison; executed gap/lag arithmetic 2026-12-12) | 2026-12-12 | tool, measured (within 60d) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S10, read at HEAD) | 2026-12-12 | tool (within 60d) |

11 dated sources; tool sources S1-S7, S9-S11 are within 60 days of 2026-12-12,
method source S8 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave28-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
