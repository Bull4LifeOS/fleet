# Wave-25 landing at 02:13:17Z: git18 flip-order row — identity clean, gate legs not in clone

Slug: `git18-wave25-landing-1212` · Date: 2026-12-12 · Seat: git18 · Row: t_2612120224244b9b43 · Subject row: t_2612120128158eb316

FILES: studies/git18-wave25-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit to the allocated file, per FIRST-GO)

- **ASKS:** For the subject row (git18, `lander-flip-order-0126-1212`,
  t_2612120128158eb316, brief-stated done 2026-12-12T02:13:17Z): audit its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, and first-try vs FIX rounds. Deliverable: this one file — evidence
  table with timestamps, >=5 dated sources, ranked conclusion (first = do
  first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/lander-flip-order-0126-1212.md`, 2026-12-12) and its wave analog
  `studies/git37-wave25-landing-1212.md` (2026-12-12) already settle the tier
  discipline and the three-clocks problem; `superleader/land_gate.py`
  (2026-12-09) is the in-tree rule a lander mirrors. This study adds only the
  subject row's own chain: its landed commit replayed against HEAD, its
  position and lag inside the 02:12Z wave the brief enumerates, and an honest
  NIC grade wherever the hub seconds are absent from this clone.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (committer
  2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z). Subject commit
  `b067e24b512fceb8b2faf6864a38e1e9dc025c20` resolves, is an ancestor of HEAD
  and of main, names seat git18 + the subject row id in its subject, has parent
  `c4e817eaac4819ffc38086eaedc091a8e8b241ac`, and adds exactly the subject
  study file (1 file, 240 insertions); that file at HEAD is byte-identical to
  the blob in `b067e24` (md5 `fd89cb998896fcd49149dcf44d554277` both ways,
  `git diff b067e24 HEAD -- <file>` = 0 lines). Brief-stated (tier B, hub):
  a wave of flips 2026-12-12T02:12:49Z-2026-12-12T02:13:47Z;
  the subject's LANDED second 2026-12-12T02:13:17Z; the brief's allocation
  enumerates 24 seats with seconds, and a leader probe at 2026-12-12T02:24:04Z
  reported OPEN=0 per seat. Repo-wide grep for the subject row id hits only
  the subject study itself (`:3`, `:149`). No board DB in clone (`.superleader/`
  gitignored), so per-note claim / READY / SEEN / FIX seconds for the subject
  row are absent unless git verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2, no such file);
  (2) replay the subject commit in git (resolve, ancestor, subject, files,
  parent, committer UTC conversion, HEAD-blob identity = squash-equivalence
  check); (3) read `land_gate.decide()` as the lander-mirror proof set and
  grade each leg M (git/code) vs B (hub brief) vs NIC (not in clone);
  (4) tabulate the subject's position, gaps and git->hub lag among the 24
  brief-enumerated LANDED seconds, pairing commit to hub second by row id in
  the commit subject, never by clock proximity alone; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave25-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp,
  including the READY->LANDED latency verdict (NIC, with the git->hub proxy
  labelled as a proxy, not a substitute); `git status` shows only this studies
  file added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is restored before commit, and is not part of it);
  full suite green via `python3 -m pytest -q`.

## Question

The burst lander flipped a wave of rows done inside one minute on
2026-12-12 (brief-stated window 2026-12-12T02:12:49Z-2026-12-12T02:13:47Z).
For git18's subject row, what can this clone actually prove after the fact:
the note chain claim/SEEN -> READY -> LANDED, the latency from READY to
LANDED, and whether the row landed first-try or after FIX rounds? This study
answers leg by leg from the landed commit, the gate code the lander mirrors,
and the brief's hub seconds — and says plainly which legs no clone evidence
can supply.

Freeze times, stated once: hub flip window 2026-12-12T02:12:49Z-
2026-12-12T02:13:47Z (58 s, brief-stated, tier B); subject git committer
stamp 2026-12-12T02:09:59Z (tier M, converted from 2026-12-11T21:09:59-05:00);
subject row-id digits imply a creation second 2026-12-12T01:28:15Z (inferred,
predecessor method in `studies/lander-flip-order-0126-1212.md:131`, not a hub
measurement); leader probe freeze 2026-12-12T02:24:04Z (brief-stated, tier B);
this replay at HEAD `a6c0856` on 2026-12-12, after that probe.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/lander-flip-order-0126-1212.md` (git18 subject itself, 2026-12-12) | The 01:26Z wave: lander worked git main order at ~2 s/flip, lag ~150 s drifting, seat/cohort/row-age orders disproven; hub seconds NIC in clone | It audits the *previous* wave's flips. The subject row's own landing chain (READY->LANDED 2026-12-12T02:13:17Z, tier B) is not in it |
| `studies/git37-wave25-landing-1212.md` (git37, 2026-12-12) | The tier grading (M/B/NIC) and wave-position method for the 01:27Z wave; real lander proof is gate-shaped, not audit-shaped | Same method, different seat, different wave (02:12Z, 24 enumerated); this study applies it to git18 and adds the HEAD-blob squash check |
| `superleader/land_gate.py` (2026-12-09) | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one (or an earlier same-sha READY that had one, no intervening FIX) | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |
| `studies/wave-landing-order-1210.md` (2026-12-11) and `studies/lander-wave-batching-1210.md` (2026-12-11) | Prior waves: FIFO/queue order inside batches; cluster breaks at gaps >120 s | Neither covers the 02:12Z wave's split into two git subclusters under one hub wave (finding 4) |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed commit exists: `b067e24b512f`, subject names git18 + t_2612120128158eb316 + slug `lander-flip-order-0126-1212 [fill8]`, parent `c4e817eaac48`, 1 file (`studies/lander-flip-order-0126-1212.md`, 240 insertions) | committer 2026-12-12T02:09:59Z | M | The subject work landed as exactly its allocated file; identity PASS-ID; squash-equivalence: the HEAD copy is byte-identical to the `b067e24` blob (md5 match, diff 0 lines) | That any hub note said READY/SEEN — git carries no notes; the READY sha named on the board (a squash rewrites the sha, so `b067e24` is not asserted to be it) |
| 2 | Landed commit is ancestor of HEAD `a6c08562fa2b` and of main | replayed 2026-12-12 | M | The commit survived onto the main line of this clone | The hub LANDED second (row 5) |
| 3 | Claim / creation: row-id digits `261212012815` imply 2026-12-12T01:28:15Z | 2026-12-12T01:28:15Z (inferred) | inferred (method: M, `studies/lander-flip-order-0126-1212.md:131`) | A lower bound on the row's age at landing (derived git->LANDED span 41 min 44 s to the committer stamp) | A claim second or claimer — no claim note is in this clone; the digits are an embedding convention, not a hub record |
| 4 | READY note (`READY <branch> <sha>`) with at/by, and SEEN note between previous READY and it | seconds / author not in clone | NIC (form + rule: M, `superleader/land_gate.py:43-47,51,110-159`) | Nothing alone — required input shapes, not evidence they occurred | Their own occurrence, second, or author; only row 1 corroborates that a matching sha existed |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T02:13:17Z | B | Position 12 of 24 enumerated in the wave (table below); apparent lag vs row 1 is 198 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | FIX rounds: any FIX after the newest READY (K05), and any re-READY after it | no FIX second in clone; row-id grep hits only the subject study (`:3`, `:149`); `git log -S`/`--grep` for the row id returns the single commit `b067e24` | NIC for the hub leg (rule: M, `superleader/land_gate.py:134-137`); M for the git leg | Git-tier first-try: exactly one landed commit names this row, with no second commit, no FIX-carrier study, and no re-land | A per-row hub PASS-FIX: "none in clone" is a tier-B/NIC negative, never printed as PASS. A hub FIX that was answered by a rebase would be visible here only as an extra commit — there is none |

Read strictly: rows 1-2 are PASS-ID for the subject, and row 6 is git-tier
first-try. Rows 3-4 are NIC as occurrences in this clone (row 3 survives only
as an inference). Row 5 is the only landing-second evidence and it is tier B.
**READY->LANDED latency: not computable from this clone** — the READY second
is NIC (row 4), so the honest verdict is NIC, with the derived git->hub proxy
lag of 198 s (row 5) reported as a proxy between two different clocks, never
renamed as READY->LANDED. Any sentence of the form "READY was posted at
HH:MM:SS" for this row would invent a timestamp; this study does not write one.

## Wave position — the 24 LANDED seconds the brief enumerates

All hub seconds tier B (brief allocation, 2026-12-12); all git times tier M
(committer stamps converted to UTC this round, 2026-12-12); order and lags
computed 2026-12-12. The brief's Intent line states 25 flips in the window;
its allocation enumerates 24 seats, so position is stated as 12 of 24
enumerated, never 12 of 25.

| Pos (of 24) | Seat | Row id (in commit subject) | Git commit (UTC) | Hub LANDED (B) | Git->hub lag (s) |
|---|---|---|---|---|---|
| 1 | git42 | t_261212013327a15f12 | `fc96b6a` 2026-12-12T02:09:18Z | 2026-12-12T02:12:49Z | 211 |
| 2 | git14 | t_2612120048395b90af | `22575e3` 2026-12-12T02:09:21Z | 2026-12-12T02:12:51Z | 210 |
| 3 | git47 | t_2612120133339631fc | `8aa3610` 2026-12-12T02:09:26Z | 2026-12-12T02:12:55Z | 209 |
| 4 | git37 | t_261212013323ec7403 | `2c669cc` 2026-12-12T02:09:28Z | 2026-12-12T02:12:58Z | 210 |
| 5 | git35 | t_261212013322d4c9b7 | `f3dae45` 2026-12-12T02:09:30Z | 2026-12-12T02:13:00Z | 210 |
| 6 | git41 | t_26121200484947d669 | `e6120e8` 2026-12-12T02:09:31Z | 2026-12-12T02:13:02Z | 211 |
| 7 | git11 | t_26121201281266665c | `b7d848f` 2026-12-12T02:09:33Z | 2026-12-12T02:13:04Z | 211 |
| 8 | git48 | t_261212013335926c3e | `d9d1d00` 2026-12-12T02:09:35Z | 2026-12-12T02:13:07Z | 212 |
| 9 | git16 | t_261212013311fb12f9 | `2b656b1` 2026-12-12T02:09:38Z | 2026-12-12T02:13:10Z | 212 |
| 10 | git33 | t_261212012819097bfa | `756923c` 2026-12-12T02:09:40Z | 2026-12-12T02:13:12Z | 212 |
| 11 | git44 | t_2612120133301df703 | `c4e817e` 2026-12-12T02:09:42Z | 2026-12-12T02:13:14Z | 212 |
| **12** | **git18 (subject)** | **t_2612120128158eb316** | **`b067e24` 2026-12-12T02:09:59Z** | **2026-12-12T02:13:17Z** | **198** |
| 13 | git45 | t_2612120128241e591c | `9be0535` 2026-12-12T02:10:02Z | 2026-12-12T02:13:20Z | 198 |
| 14 | git17 | t_26121201281402fb03 | `a893564` 2026-12-12T02:10:04Z | 2026-12-12T02:13:22Z | 198 |
| 15 | git43 | t_261212013328f73331 | `23f986f` 2026-12-12T02:10:06Z | 2026-12-12T02:13:24Z | 198 |
| 16 | git36 | t_261212012820a548f9 | `eaa42a5` 2026-12-12T02:10:09Z | 2026-12-12T02:13:26Z | 197 |
| 17 | git46 | t_26121201333145ff32 | `8722803` 2026-12-12T02:10:11Z | 2026-12-12T02:13:29Z | 198 |
| 18 | git49 | t_261212015040e99078 | `9b686e2` 2026-12-12T02:10:13Z | 2026-12-12T02:13:31Z | 198 |
| 19 | git20 | t_2612120133133ac6ba | `9bea0b4` 2026-12-12T02:10:15Z | 2026-12-12T02:13:33Z | 198 |
| 20 | git50 | t_261212015041802af6 | `309d0ba` 2026-12-12T02:10:18Z | 2026-12-12T02:13:35Z | 197 |
| 21 | git7 | t_2612120150154bce6c | `fbebe4d` 2026-12-12T02:10:20Z | 2026-12-12T02:13:38Z | 198 |
| 22 | git34 | t_2612120133200ac05e | `44d01fa` 2026-12-12T02:10:22Z | 2026-12-12T02:13:40Z | 198 |
| 23 | git38 | t_26121201503814bc16 | `7fcf00f` 2026-12-12T02:10:24Z | 2026-12-12T02:13:42Z | 198 |
| 24 | git32 | t_26121201331887afee | `02e686e` 2026-12-12T02:10:27Z | 2026-12-12T02:13:47Z | 200 |

Hub order equals git order for all 24 enumerated seats (0 discordant pairs of
276, computed 2026-12-12) — the same result the subject study measured for
the 01:26Z wave (2026-12-12). Hub span 58 s over 23 gaps
[2,4,3,2,2,2,3,3,2,2,3,3,2,2,2,3,2,2,2,3,2,2,5] (median 2 s, mean 2.52 s);
git span 69 s over gaps [3,5,2,2,1,2,2,3,2,2,**17**,3,2,2,3,2,2,2,3,2,2,2,3]
(median 2 s). The one anomalous git gap, 17 s before the subject (position
12), is where the lag steps down: positions 1-11 lag 209-212 s, positions
12-24 lag 197-200 s. On the hub clock nothing breaks at position 12 (gap
3 s, in family) — the step is a git-side pause absorbed inside one hub wave,
not a hub stall. Boundary checks (tier B seconds, internal consistency only):
git42 is the first enumerated flip (2026-12-12T02:12:49Z) and git32 the last
(2026-12-12T02:13:47Z), matching the brief's stated window endpoints.

## Findings

1. **Git identity for the subject is clean, single-file, and squash-verified.**
   Commit `b067e24b512f` (2026-12-12T02:09:59Z, tier M) resolves, is an
   ancestor of HEAD `a6c0856` and of main, names the subject row id, and adds
   only the subject study; the HEAD copy of that file is byte-identical to
   the landed blob (md5 `fd89cb998896fcd49149dcf44d554277`, diff 0 lines).
   No wrong-SHA or wrong-file land hides in this row. What this does not
   prove is the board's READY sha: a squash mints a new sha, and the brief's
   LANDED-note sha is not stored in this clone, so sha-equivalence to the
   READY note itself stays NIC (row 4).
2. **First-try in git tier; hub FIX leg NIC, unupgradeable from clone.**
   Exactly one commit names the subject row (`git log -S`/`--grep`, 2026-12-12);
   no second commit, rebase residue, or FIX-carrier file exists for it. That
   is consistent with a first-try landing and inconsistent with a FIX-round
   landing that left git-visible residue — but the hub FIX check itself
   (`land_gate.py:134-137`, K05) is a note-chain fact, and notes are not in
   this clone. Verdict: PASS-ID (M) + git-tier first-try (M) + hub legs NIC.
   Contrast git14/git41 in the same wave, whose brief allocations state
   ROUND-2 FIX recovery chains — this row's allocation states no FIX round,
   which is a tier-B negative, graded as such, not a pass.
3. **READY->LANDED latency is NIC; the measurable proxy is a stepping lag.**
   With the READY second absent, no READY->LANDED number can be printed for
   this row. The derived cross-clock lag git->hub is 198 s for the subject
   (2026-12-12, M+B), and it is not constant across the wave: 209-212 s for
   positions 1-11, then 197-200 s for positions 12-24. A leader converting
   git stamps to hub times with one wave-wide constant would mis-time the
   subject by 14 s — the exact size of the step at the 17 s git-side pause.
4. **One hub wave, two git subclusters.** Git commits run
   2026-12-12T02:09:18Z-02:09:42Z (11 enumerated seats), pause 17 s, then
   2026-12-12T02:09:59Z-02:10:27Z (13 enumerated seats, subject first).
   Hub flips run uninterrupted 2026-12-12T02:12:49Z-02:13:47Z at a median
   2 s gap straight across the boundary. So the wave boundary a clone sees
   in git (the 17 s pause) is not a hub pass boundary; the burst is one hub
   pass over two git sub-bursts. (A non-enumerated plan commit and the git5
   stand-down commit `e61e76f` also sit in this git window on 2026-12-12;
   neither is one of the 24 enumerated flips, and neither is folded into
   the table.)
5. **Position is evidence, and the subject sits mid-wave.** 12 of 24
   enumerated, 28 s after the enumerated start (2026-12-12T02:12:49Z ->
   02:13:17Z, tier B), first flip of the second git subcluster (tier M).
   Hub order = git order with 0/276 discordant pairs (2026-12-12) repeats
   the subject study's own 01:26Z result (2026-12-12): the lander works the
   stored queue in git-main order, at ~2 s per flip, on both clocks.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — newest
   READY (branch, sha, at, by), SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost again: for
   the subject row on 2026-12-12 the READY->LANDED latency and the hub FIX
   leg are NIC forever from clone evidence, and only the landed commit
   survives. The one number a leader most wants from this audit is the one
   number the clone no longer contains.
2. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), first-try-in-git (M) — as this study does for the
   subject (PASS-ID + git-tier first-try + hub NIC). Never merge them into
   one "verified", and never print a NIC leg as PASS because its absence
   looks clean.
3. **Re-anchor the git->hub lag per subcluster, not per wave.** Here the
   lag stepped 212 s -> 198 s at one 17 s git-side pause (2026-12-12,
   M+B) while the hub cadence never broke. Predict the next hub flip from
   git-main order (~2 s per flip) but convert clocks from the nearest
   anchored row in the same subcluster.
4. **Enumerate the whole wave before ranking positions.** The brief states
   25 flips (2026-12-12, tier B) and enumerates 24 seconds; until the 25th
   seat and second are named, write "12 of 24 enumerated" — and flag the
   25-vs-24 gap as its own open item, not a rounding choice.
5. **Treat "no FIX in clone" as a git-tier statement with a falsifier.**
   If a hub FIX note for this row surfaces later, the claim to retire is
   precisely "git-tier first-try (M) with hub leg NIC" — the landed commit
   `b067e24` (2026-12-12) would then need a matching re-READY commit to
   exist, and its absence would indict the capture step (rule 1), not the
   builder.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/lander-flip-order-0126-1212.md` (git18 subject study: 01:26Z wave order test, row-id-digit method at `:131`, hub-NIC discipline) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/git37-wave25-landing-1212.md` (git37 wave analog: M/B/NIC grading, wave-position tables, gate-shaped proof) | 2026-12-12 | tool (within 60d) |
| S3 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 43-51 and 110-159) | 2026-12-09 | tool (within 60d) |
| S4 | `studies/wave-landing-order-1210.md` (prior wave: landing order inside batches) | 2026-12-11 | method (within 2y) |
| S5 | `studies/lander-wave-batching-1210.md` (prior wave: cluster gaps and pass boundaries) | 2026-12-11 | method (within 2y) |
| S6 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S9) | 2026-12-10 | tool (within 60d) |
| S7 | This round's git replay at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5` (subject commit `b067e24b512f` resolve/ancestor/parent/files/blob-md5; 24-row position, gap and lag arithmetic; row-id greps) | 2026-12-12 | tool, measured (within 60d) |
| S8 | Brief for row t_2612120224244b9b43 (hub tier B: flip window 2026-12-12T02:12:49Z-2026-12-12T02:13:47Z stated as 25 flips, 24 enumerated LANDED seconds incl. subject 2026-12-12T02:13:17Z, leader probe 2026-12-12T02:24:04Z OPEN=0) | 2026-12-12 | tool, brief-stated (within 60d) |
| S9 | `studies/evidence-sha-discipline-1210.md` (three-SHA definitions reused for the squash-equivalence grading) | 2026-12-11 | method (within 2y) |

9 dated sources; tool sources S1-S3, S6-S8 are within 60 days of 2026-12-12,
method sources S4, S5, S9 within 2 years. Hub note seconds (claim/READY/SEEN/
FIX) are absent (NIC) wherever graded above; nothing hub-side was
re-measured in this clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave25-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git18-wave25-landing-1212.md` must exit 0 with no STALE line;
`git status` shows only this file added by this row.

## FILES

- studies/git18-wave25-landing-1212.md (new; this file — the only file changed)
