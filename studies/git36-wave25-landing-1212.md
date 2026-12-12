# Wave-25 landing at 02:13:26Z: git36 fill8 row — squash-equivalence audit of its just-landed commit

Slug: `git36-wave25-landing-1212` · Date: 2026-12-12 · Seat: git36 · Row (this study): t_26121202243396932d · Subject row (just landed): t_261212012820a548f9

FILES: studies/git36-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** For the subject row (git36, fill8 `second-journey-landed-1212`,
  t_261212012820a548f9, brief-stated done 2026-12-12T02:13:26Z): audit its
  note chain — claim/SEEN -> READY at/by/sha -> LANDED note sha/at — verify
  squash equivalence of the landed commit yourself, give READY->LANDED
  latency or state plainly that it cannot be computed from the clone, and
  say first-try or FIX-rounds. Deliverable: this one file — evidence table
  with timestamps, >=5 dated sources, ranked conclusion (first = do first).
  Stand-down first: if this slug had landed from another row, write nothing.
- **BEST:** Extend, do not rebuild. The subject's own landed study
  `studies/second-journey-landed-1212.md` (git36, 2026-12-12) already
  settled the R1 instant test (check every brief instant against its evid
  commit by subject row id + lag) and the filed-from-row-id encoding;
  `superleader/land_gate.py` (2026-12-06) is the in-tree gate a lander
  mirrors; `studies/git37-wave25-landing-1212.md` (2026-12-12) is the
  sibling wave audit to mirror in form. This study adds only the subject
  row's own landing chain: git identity of its landed commit, blob-level
  squash equivalence, its position among the 24 enumerated LANDED seconds,
  and the sibling lag cluster. No `burst_lander` implementation exists in
  this clone, so hub seconds stay tier B and are never upgraded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`, freeze 2026-12-12T02:57:12Z
  (`date -u`; brief leader probe 2026-12-12T02:24:04Z, OPEN=0 per seat).
  Subject commit `eaa42a5802a50ad4c5015766097c2e79aa0051dd` (committer
  2026-12-11T21:10:09-05:00 = 2026-12-12T02:10:09Z) resolves, is an ancestor
  of HEAD and of `main`, names seat git36 + row t_261212012820a548f9 in its
  subject, and adds exactly one file (`studies/second-journey-landed-1212.md`,
  283 insertions). Brief-stated (tier B, hub): 25-row wave
  2026-12-12T02:12:49Z-02:13:47Z, subject LANDED second 2026-12-12T02:13:26Z.
  No board DB in clone (`.gitignore` excludes `.superleader/`), so per-note
  SEEN / READY / FIX seconds for the subject row are absent unless git
  verifies them. `tools/test_study_door.py` does not exist in this clone
  (measured 2026-12-12), so FIRST-GO is discharged by this note in the file,
  as in the predecessors.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD and in
  `git log --all` for the slug (verified 2026-12-12); (2) replay the subject
  commit in git (resolve, ancestor, subject, files, parent, committer UTC
  converted from -05:00); (3) squash equivalence: blob of the landed file at
  the landed commit vs at HEAD must be identical; (4) grade each chain leg
  M (git/code) vs B (hub brief) vs NIC (not in clone) against
  `land_gate.decide()`; (5) tabulate the subject among the 24 LANDED seconds
  the brief enumerates and compute sibling commit->done lags from main;
  (6) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave25-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp;
  squash equivalence shown by blob identity; `git status` shows only this
  studies file added by this row (the pre-existing harness `opencode.json`
  edit was reverted before the first edit, as the subject study recorded
  for its own row on 2026-12-12); full suite green via
  `python3 -m pytest -q`.

## Question

The fill24 brief (2026-12-12) states that the `burst_lander` landed 25 rows
in one minute (2026-12-12T02:12:49Z-02:13:47Z) and that git36's row
t_261212012820a548f9 was done at 2026-12-12T02:13:26Z. LANDED shas are the
lander's note text, so squash equivalence must be verified, not assumed:
does a commit on main carry exactly the subject row's work, and what can a
clone honestly say about the claim/SEEN -> READY -> LANDED chain and its
latencies? Freeze times, stated once: hub wave 2026-12-12T02:12:49Z-
2026-12-12T02:13:47Z (brief, tier B); subject git committer stamp
2026-12-12T02:10:09Z (tier M, converted from 2026-12-11T21:10:09-05:00);
brief leader probe 2026-12-12T02:24:04Z (tier B); this replay at HEAD
`a6c0856` frozen 2026-12-12T02:57:12Z (tier M).

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/second-journey-landed-1212.md` (git36 subject study itself, commit `eaa42a5`, 2026-12-12) | Row-id filing encoding (first 12 digits YYMMDDHHMMSS UTC, `:55-58`); the R1 instant test; subject row filed 2026-12-12T01:28:20Z (derived, `:42,209`); hub legs NIC in clone (`:183-190`) | It was frozen 2026-12-12T01:57:21Z, before its own landing existed; it cannot audit its own READY->LANDED leg. This study does that leg |
| `superleader/land_gate.py` (2026-12-06) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head; land only with a SEEN between previous READY and it (or earlier same-sha READY with one, no intervening FIX), lines 110-159 | It is the mirror, not the lander: no `burst_lander` code in clone, so its application here is a reconstruction, labelled as such |
| `studies/git37-wave25-landing-1212.md` (git37 sibling, commit `2c669cc`, 2026-12-12) | The sibling wave's evidence-table form; two-clocks-paired-by-row-id rule; gate legs NIC forever from clone evidence | Form reused; subject, wave window (02:12Z not 01:27Z) and lags are this row's own |
| `studies/evidence-sha-discipline-1210.md` (2026-12-11) | Three-SHA definitions (landed / READY / evidence target) | Definitions reused; this study applies them to one named squash landing |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; D = derived by recomputation from
quoted instants; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed (row-id encoding, first 12 digits YYMMDDHHMMSS UTC) | 2026-12-12T01:28:20Z | D | Earliest bound for claim; 76 s after its subject Row C done note (predecessor, 2026-12-12) | Claim/pickup second — no SEEN-equivalent in clone |
| 2 | Claim / SEEN note | second not in clone | NIC (rule: M, `land_gate.py:110-159`) | Nothing alone — required gate input shape only | That a checker/leader saw the work, or when |
| 3 | READY note (branch + sha, at/by) | second, author and branch name not in clone | NIC (form: M, `land_gate.py:110-136`) | Nothing alone in clone | Its own occurrence; READY->LANDED latency (row 8) |
| 4 | Landed commit: `eaa42a5802a5`, subject "SL-GOAL study second-journey-landed-1212 [fill8] (burst agent git36, row t_261212012820a548f9)", parent `23f986fb4e50`, 1 file / 283 insertions | committer 2026-12-12T02:10:09Z | M | The subject work landed as exactly its allocated file; identity PASS-ID | That any hub note said READY/SEEN — git carries no notes |
| 5 | Squash equivalence: blob `d5f32f388192` of `studies/second-journey-landed-1212.md` at the landed commit equals the blob at HEAD `a6c08562fa2b`; commit is ancestor of HEAD and of `main` | replayed 2026-12-12 | M | Whatever sha the lander's LANDED note names, the content on main is byte-identical to the subject row's landed diff (single-file addition, no intervening edit) | The pre-squash branch sha or its READY second — a rewritten committer stamp (2026-12-12T02:10:09Z, in the 2 s-cadence lander sequence) erases both |
| 6 | Hub LANDED / done flip for the subject row | 2026-12-12T02:13:26Z | B | Position in wave (table below); commit->done lag 197 s (row 8) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 7 | FIX rounds | no FIX commit or second in clone; brief names git36 neither as round-2 recovery (git14/git41) nor as HELP-blocked | B-negative + M diff | Landed diff is clean single-file (no stray path of the kind that grounded Row A's FIX in the predecessor, 2026-12-12) | A per-row "no FIX occurred" pass — absence of a record is not proof none occurred (K05 leg stays NIC) |
| 8 | Latencies (derived) | filing->landed commit 2509 s; commit->done 197 s; filing->done 2706 s | D (M+B) | The two measurable legs of the chain | READY->LANDED: READY second is NIC (row 3), so this latency is **not computable** from the clone; only bounded inside filing->commit 2509 s |

Read strictly: rows 4-5 are PASS-ID for the subject, including squash
equivalence at blob level. Rows 2, 3 and the FIX leg of row 7 are the
lander's gate legs (`land_gate.decide`, `superleader/land_gate.py:110-159`),
reconstructable as a required proof set but NIC as occurrences in this
clone. Row 6 is the only landing-second evidence and it is tier B. Any
sentence of the form "READY posted at HH:MM:SS, LANDED 197 s later" for
this row would invent a timestamp; this study does not write one. The
197 s is commit->done, not READY->done.

## Instant test (predecessor's R1, applied to this row)

Commit `eaa42a5` (M) names seat git36 + row t_261212012820a548f9; its
committer stamp 2026-12-12T02:10:09Z precedes the brief's done second
2026-12-12T02:13:26Z (B) by 197 s (D). All 24 enumerated siblings pass the
same shape (M commits on main vs B done seconds, computed 2026-12-12):
commit->done lags fall in 197-212 s (min 197, shared by git36 and git50;
max 212), and the main-commit order of the 24 enumerated rows is identical
to their done-note order. Verdict: **pass** — 2026-12-12T02:13:26Z is
git36's, paired by row id in the commit subject, with the lag cluster as
corroboration, never as the pairing licence.

## Wave position — the 24 LANDED seconds the brief enumerates

All seconds tier B (brief, 2026-12-12); order and gaps computed 2026-12-12.
The full wave is brief-stated as 25 flips in 58 s
(2026-12-12T02:12:49Z-02:13:47Z); the 25th flip is not allocated in the
brief, so position is stated as 16 of 24 enumerated, never 16 of 25.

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
| 14 | git17 | 2026-12-12T02:13:22Z | 2 |
| 15 | git43 | 2026-12-12T02:13:24Z | 2 |
| 16 | **git36 (subject)** | **2026-12-12T02:13:26Z** | **2** |
| 17 | git46 | 2026-12-12T02:13:29Z | 3 |
| 18 | git49 | 2026-12-12T02:13:31Z | 2 |
| 19 | git20 | 2026-12-12T02:13:33Z | 2 |
| 20 | git50 | 2026-12-12T02:13:35Z | 2 |
| 21 | git7 | 2026-12-12T02:13:38Z | 3 |
| 22 | git34 | 2026-12-12T02:13:40Z | 2 |
| 23 | git38 | 2026-12-12T02:13:42Z | 2 |
| 24 | git32 | 2026-12-12T02:13:47Z | 5 |

Span of the enumerated 24: 58 s (2026-12-12T02:12:49Z-02:13:47Z), matching
the brief's 25-wave span because the brief names git42 first and git32
last; gaps: median 2 s, min 2, max 5 over 23 gaps (computed 2026-12-12).
The unallocated 25th flip sits somewhere inside this span; any claim
needing its exact seat needs hub seconds this clone does not carry.

## Findings

1. **Squash equivalence is verified at blob level, not assumed.** Landed
   commit `eaa42a5` (2026-12-12T02:10:09Z, tier M) is a single-parent-chain
   commit on main whose diff adds exactly the subject's allocated file,
   and that file's blob at the landed commit (`d5f32f388192`) is identical
   at HEAD `a6c0856` (2026-12-12). No wrong-content or wrong-sha land hides
   in this row, whatever sha the lander's note text carries.
2. **READY->LANDED latency is not computable from this clone — and the
   honest substitute is a bound, not a number.** READY second/by/branch are
   NIC (evidence row 3); a squash/rebase rewrite also replaces the branch
   commit's stamp with the lander-sequence stamp 2026-12-12T02:10:09Z.
   What is computable (D): filing->commit 2509 s, commit->done 197 s,
   filing->done 2706 s. Printing "READY->LANDED = 197 s" would conflate
   the git clock with the hub clock.
3. **First-try in git evidence; hub FIX leg NIC.** One landed commit, one
   allocated file, no stray path in the diff (M). The brief (2026-12-12)
   explicitly marks git14 and git41 as round-2 FIX recoveries and does not
   mark git36; that is a tier-B negative, so the verdict is "no FIX round
   visible in git; none stated in brief" — never a printed PASS on the K05
   leg (`burst/KIT_PREAMBLE.txt:23`, 2026-12-09).
4. **The instant passes the R1 cluster test with the tightest lag in the
   wave.** git36's 197 s commit->done lag is the joint minimum of the 24
   enumerated lags (197-212 s, M+B computed 2026-12-12), and commit order
   on main equals done-note order for all 24. Pairing still rests on the
   row id in the commit subject; the cluster corroborates, it does not
   pair. (Same rule the predecessor applied to 2026-12-12T01:27:04Z.)
5. **Wave cadence makes position evidence, within the enumerated set.**
   Median gap 2 s over 23 gaps (2026-12-12, tier B); the subject at
   position 16 of 24 enumerated sits 37 s after the enumerated start
   (02:12:49Z -> 02:13:26Z, D). The unnamed 25th flip forbids any
   "16 of 25" phrasing.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — newest
   READY (branch, sha, second, author), SEEN second, FIX-check result,
   pre-squash branch sha and landed squash sha — before the burst branch
   dies. This wave proves the cost again: for the subject row on
   2026-12-12 the READY->LANDED latency is NIC forever from clone evidence,
   and only the landed commit + blob survive.
2. **Verify every brief instant by subject + lag before tabulating** (R1):
   `git show` the evid commit, compare subject row id and seat, convert the
   stamp to UTC, and check the lag against the sibling cluster (here
   197-212 s over 24 rows, 2026-12-12). Match -> accept as tier B with lag
   stated; mismatch -> treat as a control row's instant.
3. **Grade every landing in three separate totals** — git identity and
   squash equivalence (M), gate legs (B/NIC), strict evidence==LANDED
   (NIC in clone) — never merged into one "verified". Here: PASS-ID +
   blob-equal, gate legs reconstructed, latency bounded not computed.
4. **State tier and freeze per timestamp, pair by row id.** Git stamps
   (M, converted from -05:00) and hub seconds (B) are different clocks
   (subject: 2026-12-12T02:10:09Z vs 2026-12-12T02:13:26Z); a derived lag
   across tiers is allowed with tiers labelled, identity from proximity
   is not.
5. **Enumerate the whole wave before ranking positions.** The brief names
   24 of 25 LANDED seconds (2026-12-12, tier B); until the 25th flip's seat
   and second are known, write "16 of 24 enumerated".

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | Brief for row t_26121202243396932d (fill24: 25-row wave 2026-12-12T02:12:49Z-02:13:47Z, 24 enumerated LANDED seconds incl. subject 02:13:26Z, leader probe 2026-12-12T02:24:04Z) | 2026-12-12 | tool, brief-stated (within 60d) |
| S2 | `studies/second-journey-landed-1212.md` (subject row's own landed study: filing encoding, R1 test, NIC hub legs; landed commit `eaa42a5`) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 110-159) | 2026-12-06 | tool (within 60d) |
| S4 | `studies/git37-wave25-landing-1212.md` (sibling wave audit: evidence-table form, two-clocks rule; commit `2c669cc`) | 2026-12-12 | tool (within 60d) |
| S5 | `studies/evidence-sha-discipline-1210.md` (three-SHA definitions) | 2026-12-11 | tool (within 60d) |
| S6 | `burst/KIT_PREAMBLE.txt` K05 (a FIX after READY voids landability until a new READY answers it, line 23) | 2026-12-09 | method (within 2y) |
| S7 | This round's git replay at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (subject commit resolve/ancestor/subject/files/parent/blob; 24 sibling lags and order; UTC conversions; gap/median/position arithmetic) | 2026-12-12 | tool, measured (within 60d) |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S7) | 2026-12-10 | tool (within 60d) |

8 dated sources; tool sources S1-S5, S7-S8 are within 60 days of 2026-12-12,
method source S6 within 2 years. Hub note seconds (SEEN/READY/FIX) are
absent (NIC) wherever graded above; nothing hub-side was re-measured in
this clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git36-wave25-landing-1212.md`
must be >= 5; `git status` shows only this file added by this row.
