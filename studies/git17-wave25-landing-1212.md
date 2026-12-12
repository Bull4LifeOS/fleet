# Wave-25 landing at 02:13:22Z: git17 ready-verdict-latency row — squash identity PASS-ID, READY-to-LANDED still NIC

Slug: `git17-wave25-landing-1212` · Date: 2026-12-12 · Seat: git17 · Row: t_261212022422cefcd8 · Subject row: t_26121201281402fb03

FILES: studies/git17-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** Audit the subject row (git17, `ready-verdict-latency-1212`,
  t_26121201281402fb03, brief-stated LANDED 2026-12-12T02:13:22Z): its note
  chain claim/SEEN -> READY (at/by/sha) -> LANDED (sha/at), its
  READY->LANDED latency, and whether it landed first-try or after FIX
  rounds. Deliverable: this one file — evidence table with a tier per
  timestamp, >=5 dated sources, ranked conclusion (first = do first).
  Nothing else changes; the git15 PAUSED/FIX rows named in the brief are
  evidence only, never touched.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/ready-verdict-latency-1212.md`, 2026-12-12) already settled the
  two-clock and censoring discipline, and `superleader/land_gate.py` is the
  in-tree rule a lander mirrors. This study adds only the subject row's own
  landing reconstruction in the 02:12-02:13Z wave: the landed squash commit
  replayed in git, its position in both clocks, and which note legs a clone
  can never supply. No `burst_lander` implementation is in this clone, so
  hub seconds stay tier B and are never upgraded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`. Subject squash commit
  `a8935644e53adb47facabc63cb76f0f2d739837e` resolves, is an ancestor of
  HEAD, names seat git17 + the subject row id in its subject, and adds
  exactly `studies/ready-verdict-latency-1212.md` (1 file, 322 insertions;
  blob `d06c1b11c5dd1b2c5185e7e186d7d48c1dfca4e9` identical at the landed
  commit and at HEAD, absent at base `73d19559f212`). Brief-stated (tier B,
  hub): 25-row flip window 2026-12-12T02:12:49Z-02:13:47Z and the subject's
  LANDED second 2026-12-12T02:13:22Z. Board DB is not in clone
  (`.gitignore` excludes `.superleader/`), so per-note claim/SEEN/READY
  seconds for the subject row are absent unless git verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2); (2) replay the
  subject squash in git (resolve, ancestor, subject, files, blob identity
  landed-vs-HEAD, absence at base, committer UTC converted from -05:00);
  (3) read `land_gate.decide()` as the lander-mirror proof set and grade
  each chain leg M (git/code) vs B (hub brief) vs NIC (not in clone);
  (4) compare the 25-commit git order with the 24 hub seconds the brief
  enumerates, by executed sequence comparison; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave25-landing-1212.md`
  >= 5) passes; subject note chain tabulated with tier + freeze per
  timestamp; `git status` shows only this studies file added by this row
  (the pre-existing harness `opencode.json` edit predates this row, is
  untouched, and is excluded from the commit); full suite green via
  `python3 -m pytest -q`.

## Question

The subject row studied READY-to-verdict latency and refused, correctly, to
fabricate per-row waits at its 2026-12-12T01:27:55Z freeze. What can now be
said about that row's own landing in the next wave — in particular its
READY->LANDED latency and whether it took FIX rounds — without repeating
the fabrication it warned against? This study answers leg by leg.

Freeze times, stated once: hub flip window 2026-12-12T02:12:49Z-
2026-12-12T02:13:47Z (58 s, 25 flips brief-stated, tier B); git squash
window 2026-12-12T02:09:18Z-02:10:27Z (69 s, 25 commits on base
`73d19559f212` at 2026-12-12T01:52:47Z, tier M); subject git committer
stamp 2026-12-12T02:10:04Z (tier M, converted from
2026-12-11T21:10:04-05:00); leader probe 2026-12-12T02:24:04Z with OPEN=0
for the 24 allocated seats (tier B); this replay at HEAD `a6c08562` on
2026-12-12, after that probe. Context stated in the brief at that freeze
(tier B, not re-measured here): 30 READY rows of 02:04-02:14Z still await
verdicts, git15 t_261210102432740d25 PAUSED with FIX row
t_261212021054a428f4 (do not touch), and 7 HELP-blocked rows
(git13/21/28/29/41/5/6).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/ready-verdict-latency-1212.md` (git17 subject, 2026-12-12) | READY->verdict waits are censored at a freeze; pair hub and git clocks by row id only; its own first step is a per-row hub-note join reproducing C in [956 s, 1495 s] at 2026-12-12T01:27:55Z | Applies that discipline to the subject row's own landing one wave later |
| `superleader/land_gate.py` (`decide()`, lines 110-159) | Newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN in window (or an earlier same-sha READY that had one, no intervening FIX) | The mirror, not the lander: no `burst_lander` code in clone, so application here is reconstruction, labelled as such |
| `studies/overnight-wave-accounting-1210.md` (2026-12-12) | Two-clock discipline for wave accounting across hub and git stamps | Reused; this study adds the executed order comparison between the two clocks |
| `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) | Same-wave genre: PASS-ID for git identity, NIC for hub gate legs, enumerate-before-ranking | This row's subject, positions, and the git2-plan denominator difference are new |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Seat zeroed, replacement row opened: subject DATA records 8 flips 2026-12-12T01:26:49Z-01:27:04Z zeroing git17 among others (`ready-verdict-latency-1212.md:33-35`) | 2026-12-12T01:26:49Z-01:27:04Z | M content, B underlying | Why a fill8 replacement row for git17 exists | The claim second/by for t_26121201281402fb03 — no claim note in clone |
| 2 | SEEN note between previous READY and the newest READY | second not in clone | NIC (rule: M, `land_gate.py:145-147`) | Nothing alone in clone | That a checker/leader saw the work before READY |
| 3 | READY note (`READY burst/t_26121201281402fb03 <sha>`, form at `ready-verdict-latency-1212.md:294`) | second/by not in clone; sha placeholder in file | NIC (form: M) | The required input shape only | Its occurrence, second, or the sha it named; the landed commit (row 5) corroborates that a matching sha existed, never when |
| 4 | No FIX after the newest READY (K05); first-try vs FIX rounds | no FIX second in clone | NIC (rule: M, `land_gate.py:134-137`; K05 `burst/KIT_PREAMBLE.txt:23`) | A hold condition that did not fire, if the hub chain is as brief-stated | A per-row FIX-round count: "none stated" is a tier-B negative (this brief flags git14/git41 as ROUND-2 recoveries, not git17) |
| 5 | Landed squash commit `a8935644e53a`: subject names git17 + t_26121201281402fb03, 1 file (322 insertions), parent git45 `9be0535ec56a`, child git43 `23f986fb4e50` | committer 2026-12-12T02:10:04Z | M | Squash equivalence landed-vs-HEAD: blob `d06c1b11c5dd` identical at `a8935644` and HEAD, absent at base `73d19559`, sole commit in the file's log; ancestor of HEAD `a6c08562` | Patch equivalence to the original burst tip — that branch ref is absent from this clone, so landed-vs-original-tip stays NIC |
| 6 | Git-visible retry count: exactly 1 commit in `--all` naming the subject row id, and 1 commit introducing the subject file | logged 2026-12-12 | M | First-try in git-visible terms: no re-land, no second landed commit for this row | Hub FIX rounds before that READY — invisible in git (row 4) |
| 7 | Hub LANDED flip for the subject row | 2026-12-12T02:13:22Z | B | Wave position (table below); apparent commit->flip lag vs row 5 is 198 s (derived M+B, executed arithmetic 2026-12-12) | READY->LANDED latency — no READY second exists (row 3); 198 s must never be quoted as that wait |
| 8 | READY->LANDED latency W | unmeasurable from clone | NIC + B | The honest negative: W needs a READY second this clone does not carry | Any numeric wait for this row; only the subject study's censored-wave bounds ([956 s, 1495 s] at its earlier freeze) exist, for other rows |

Read strictly: rows 5-6 are PASS-ID for the subject (git identity plus
single-commit landing). Rows 2-4 are the lander's gate legs
(`land_gate.decide`, `superleader/land_gate.py:110-159`), reconstructable
as a required proof set but NIC as occurrences in this clone. Row 7 is the
only landing-second evidence and it is tier B. A sentence of the form
"the lander saw READY at HH:MM:SS" for this row would invent a timestamp;
this study does not write one. One brief-context sha is git-verifiable as
a side ref only: git5 `e61e76fe4fd2` (committer 2026-12-12T02:11:31Z,
parent base `73d19559`) exists in `--all` but is not an ancestor of HEAD,
so its brief-stated READY second 2026-12-12T02:14:30Z stays tier B here.

## Wave position — 24 hub seconds enumerated, 25 git commits replayed

All hub seconds tier B (brief, 2026-12-12); gaps computed 2026-12-12.
The full wave is brief-stated as 25 flips in 58 s; the allocation
enumerates 24 LANDED seconds, so position is stated as 14 of 24
enumerated, never 14 of 25.

| Pos (of 24) | Seat | LANDED (B) | Gap from prev (s) |
|---|---|---|---|
| 1 | git42 | 2026-12-12T02:12:49Z | — |
| 2 | git14 | 2026-12-12T02:12:51Z | 2 |
| 3 | git47 | 2026-12-12T02:12:55Z | 4 |
| 4 | git37 | 2026-12-12T02:12:58Z | 3 |
| 5 | git35 | 2026-12-12T02:13:00Z | 2 |
| 6 | git41 | 2026-12-12T02:13:02Z | 2 |
| 7 | git11 | 2026-12-12T02:13:04Z | 2 |
| 8 | git48 | 2026-12-12T02:13:07Z | 3 |
| 9 | git16 | 2026-12-12T02:13:10Z | 3 |
| 10 | git33 | 2026-12-12T02:13:12Z | 2 |
| 11 | git44 | 2026-12-12T02:13:14Z | 2 |
| 12 | git18 | 2026-12-12T02:13:17Z | 3 |
| 13 | git45 | 2026-12-12T02:13:20Z | 3 |
| 14 | **git17 (subject)** | **2026-12-12T02:13:22Z** | **2** |
| 15 | git43 | 2026-12-12T02:13:24Z | 2 |
| 16 | git36 | 2026-12-12T02:13:26Z | 2 |
| 17 | git46 | 2026-12-12T02:13:29Z | 3 |
| 18 | git49 | 2026-12-12T02:13:31Z | 2 |
| 19 | git20 | 2026-12-12T02:13:33Z | 2 |
| 20 | git50 | 2026-12-12T02:13:35Z | 2 |
| 21 | git7 | 2026-12-12T02:13:38Z | 3 |
| 22 | git34 | 2026-12-12T02:13:40Z | 2 |
| 23 | git38 | 2026-12-12T02:13:42Z | 2 |
| 24 | git32 | 2026-12-12T02:13:47Z | 5 |

Span of the enumerated 24: 58 s; the 23 gaps are fourteen 2 s, seven 3 s,
one 4 s (git14 -> git47), and one 5 s final gap (median 2 s, computed
2026-12-12). The git replay (tier M, 2026-12-12) is
the same sequence with exactly one extra member: executed comparison of
the 25-commit git order against this hub order gives equality after
removing git2-plan (`fcef317fe36b`, an SL-PLAN row, git position 3), and
no other reordering. Hence the subject is 15 of 25 in git order but 14 of
24 enumerated on the hub — same neighbours in both clocks
(git45 -> git17 -> git43, gaps 2 s and 2 s in git, 2 s and 2 s on hub).
The git window also carries one 17 s gap (before git18, position 13)
absent from hub seconds; it is a squash-commit pacing artefact, not a
landing delay, and must not be read as one.

## Findings

1. **Squash identity is clean; original-tip equivalence is the NIC leg.**
   Commit `a8935644e53a` (2026-12-12T02:10:04Z, tier M) is an ancestor of
   HEAD, names the row id, adds only the subject study, and its blob is
   byte-identical at HEAD — PASS-ID landed-vs-HEAD. The burst branch ref
   for the subject row is absent locally, so patch-id against the
   builder's original tip cannot be checked from this clone; claiming it
   would exceed the evidence.
2. **First-try in every visible ledger, unproven on the hub ledger.**
   One commit names the row, one commit introduces the file (tier M), and
   the brief flags ROUND-2 FIX recovery for git14/git41 but not git17
   (tier B negative). Hub FIX rounds before the landed READY remain NIC;
   the correct verdict is `git-visible first-try`, never `no FIX ever`.
3. **READY->LANDED latency for this row does not exist in clone evidence.**
   The only derivable interval is commit->flip: 2026-12-12T02:10:04Z (M)
   to 2026-12-12T02:13:22Z (B) = 198 s across tiers, paired by row id in
   the commit subject. Quoting 198 s as a READY wait would repeat exactly
   the fabrication the subject study's censoring method exists to prevent.
4. **The two clocks agree on order, disagree only by enumeration.**
   Executed comparison (2026-12-12): hub order = git order minus git2-plan,
   subject neighbours identical, both medians 2 s. Position claims must
   carry their denominator (15/25 git, 14/24 hub-enumerated); the missing
   hub second is an allocation gap, not a missing landing.
5. **The subject row is its own cautionary example.** It prescribed a
   per-row hub-note join (`ready-verdict-latency-1212.md:313-316`,
   2026-12-12) that would make W measurable; one wave later its own W is
   still NIC from clone evidence. The join fields must be captured at
   flip time, or every wave re-derives identity and loses latency.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** —
   READY branch/sha/second, SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost: for the
   subject row on 2026-12-12 the gate legs and W are NIC forever from
   clone evidence, and only the landed commit survives.
2. **Grade every landing in three separate totals** — git identity (M:
   PASS-ID here), hub flip (B: 2026-12-12T02:13:22Z), gate legs/latency
   (NIC) — and never merge them into one "verified". Derived intervals
   across tiers (198 s commit->flip) carry both tiers in the sentence.
3. **Verify squash equivalence at blob level, and name the unchecked
   leg.** Landed-vs-HEAD blob identity plus single-file log is checkable
   in clone (subject: `d06c1b11c5dd`, 1 file, 322 insertions);
   landed-vs-original-tip is not, when the burst ref is gone. State both.
4. **Enumerate the whole wave before ranking positions, with the
   denominator attached.** Hub 14/24 enumerated vs git 15/25 differ by
   exactly the unenumerated git2-plan second; executed sequence
   comparison (2026-12-12) is the check that licenses either statement.
5. **Keep latency censored until the join exists.** Report W only when a
   READY second is captured; until then publish bounds or the
   cross-tier commit->flip lag labelled as such — the method the subject
   study itself used at its 2026-12-12T01:27:55Z freeze.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/ready-verdict-latency-1212.md` (subject study: censoring method, READY form line 294, prescribed hub-note join lines 313-316) | 2026-12-12 | tool (within 60d) |
| S2 | `superleader/land_gate.py` (`decide()` proof set, lines 110-159, read at HEAD `a6c08562`) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/overnight-wave-accounting-1210.md` (two-clock wave accounting discipline) | 2026-12-12 | tool (within 60d) |
| S4 | `studies/git37-wave25-landing-1212.md` (same-wave PASS-ID/NIC grading precedent) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/evidence-sha-discipline-1210.md` (READY vs LANDED sha definitions) | 2026-12-11 | tool (within 60d) |
| S6 | `burst/KIT_PREAMBLE.txt` K05 line 23 (FIX after READY voids landability until a new READY answers it) | 2026-12-10 | method (within 2y) |
| S7 | Brief for row t_261212022422cefcd8 (hub tier B: 58 s flip window 2026-12-12T02:12:49Z-02:13:47Z, 24 enumerated LANDED seconds incl. subject 02:13:22Z, leader probe 2026-12-12T02:24:04Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S8 | This round's git replay at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (subject squash `a8935644e53a` resolve/ancestor/blob/files/log; 25-commit order comparison; executed gap/lag arithmetic 2026-12-12) | 2026-12-12 | tool, measured (within 60d) |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S8, read at HEAD) | 2026-12-12 | tool (within 60d) |

9 dated sources; tool sources S1-S5, S7-S9 are within 60 days of 2026-12-12,
method source S6 within 2 years. Hub note seconds (claim/SEEN/READY/FIX) are
absent (NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-wave25-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
