# Wave-28 landing at 03:13:17Z: git18 flip row — identity clean, gate legs not in clone

Slug: `git18-wave28-landing-1212` · Date: 2026-12-12 · Seat: git18 · Row: t_2612120316298fdd4e · Subject row: t_2612120224244b9b43

FILES: studies/git18-wave28-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit to the allocated file, per FIRST-GO)

- **ASKS:** For the subject row (git18, `git18-wave25-landing-1212 [fill24]`,
  t_2612120224244b9b43, brief-stated done 2026-12-12T03:13:32Z): audit its note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, and first-try vs FIX rounds. Deliverable: this one file — evidence
  table with timestamps, >=5 dated sources, ranked conclusion (first = do
  first). Nothing else changes.
- **BEST:** Extend, do not rebuild. The subject study itself
  (`studies/git18-wave25-landing-1212.md`, 2026-12-12) and its wave analogs
  already settle the tier discipline and the three-clocks problem;
  `superleader/land_gate.py` is the in-tree rule a lander mirrors. This study
  adds only the subject row's own chain: its landed commit replayed against
  HEAD, its position and lag inside the 03:13Z wave the brief enumerates, and
  an honest NIC grade wherever the hub seconds are absent from this clone.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (committer
  2026-12-12T03:53:11Z). Subject commit
  `e9545e9c2a6d6d41f0e64223a64a1d55241c1b99` resolves, is an ancestor of HEAD
  and of main, names seat git18 + the subject row id in its subject, has parent
  `7e55cf057d91fbde6178a2d1403fc7ec1af75a3e`, and adds exactly the subject
  study file (1 file, 259 insertions); that file at HEAD is byte-identical to
  the blob in `e9545e9` (md5 `500502cc0b72d16a153d4a8a283eb09a` both ways).
  Brief-stated (tier B, hub): a wave of flips 2026-12-12T03:13:17Z-
  2026-12-12T03:14:30Z stated as 25 flips; the subject's LANDED second
  2026-12-12T03:13:32Z; the fill15 allocation enumerates 15 seats with seconds,
  and a leader probe at 2026-12-12T03:16:09Z reported OPEN=0 for those seats.
  Repo-wide grep for the subject row id hits only the subject study itself
  (`:3`, `:242`). No board DB in clone (`.superleader/` gitignored), so
  per-note claim / READY / SEEN / FIX seconds for the subject row are absent
  unless git verifies them.
- **PLAN:** (1) stand-down check — allocated file absent on this HEAD
  (verified 2026-12-12; brief CHECK red first: grep exit 2, no such file);
  (2) replay the subject commit in git (resolve, ancestor, subject, files,
  parent, committer UTC conversion, HEAD-blob identity = squash-equivalence
  check); (3) read `land_gate.decide()` as the lander-mirror proof set and
  grade each leg M (git/code) vs B (hub brief) vs NIC (not in clone);
  (4) tabulate the subject's position, gaps and git->hub lag among the 15
  brief-enumerated LANDED seconds, pairing commit to hub second by row id in
  the commit subject, never by clock proximity alone; (5) ranked conclusion.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave28-landing-1212.md`
  >= 5) passes; subject note chain tabulated with a tier per timestamp,
  including the READY->LANDED latency verdict (NIC, with the git->hub proxy
  labelled as a proxy, not a substitute); `git status` shows only this studies
  file added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is restored before commit, and is not part of it);
  full suite green via `python3 -m pytest -q`.

## Question

The burst lander flipped a wave of rows done inside one minute on
2026-12-12 (brief-stated window 2026-12-12T03:13:17Z-2026-12-12T03:14:30Z).
For git18's subject row, what can this clone actually prove after the fact:
the note chain claim/SEEN -> READY -> LANDED, the latency from READY to
LANDED, and whether the row landed first-try or after FIX rounds? This study
answers leg by leg from the landed commit, the gate code the lander mirrors,
and the brief's hub seconds — and says plainly which legs no clone evidence
can supply. Note the recursion: the subject row is itself a landing-audit
study (of the 02:13Z wave); this study audits its landing.

Freeze times, stated once: hub flip window 2026-12-12T03:13:17Z-
2026-12-12T03:14:30Z (73 s, brief-stated, tier B); git batch
2026-12-12T03:09:23Z-2026-12-12T03:11:07Z (104 s, tier M, committer stamps
converted to UTC); subject git committer stamp 2026-12-12T03:09:55Z (tier M,
converted from 2026-12-11T22:09:55-05:00); subject row-id digits imply a
creation second 2026-12-12T02:24:24Z (inferred, predecessor method in
`studies/git18-wave25-landing-1212.md:71-72`, not a hub measurement); leader
probe freeze 2026-12-12T03:16:09Z (brief-stated, tier B); this replay at HEAD
`a6574fd` on 2026-12-12, after that probe.

## Prior work read (named)

| Fleet source | What it already settles | Gap this study fills |
|---|---|---|
| `studies/git18-wave25-landing-1212.md` (git18 subject itself, 2026-12-12) | The 02:13Z wave audit for this seat: commit identity, squash check, NIC grading, 24-position table and stepping lag | It audits the *previous* wave's flips. The subject row's own landing chain (READY->LANDED 2026-12-12T03:13:32Z, tier B) is not in it |
| `studies/lander-flip-order-0126-1212.md` (2026-12-12) | The 01:26Z wave: lander worked git main order at ~2 s/flip, hub seconds NIC in clone | Neither covers the 03:13Z wave, whose git batch mixes fill24/fill20 audits with SL-PLAN/SL-A/SL-X rows (finding 4) |
| `studies/git10-wave27-landing-1212.md` (2026-12-12) | Same tier method applied to a different seat of an earlier wave | Same method, different seat, different wave (03:13Z); this study applies it to git18 |
| `superleader/land_gate.py` | `decide(notes, head_sha)`: newest READY decides; hold on any FIX after it; READY sha must prefix-match head (>=7 chars); land only with a SEEN between the previous READY and this one (or an earlier same-sha READY that had one, no intervening FIX) | It is the mirror, not the lander: no `burst_lander` code is in this clone, so its application to the subject row is a reconstruction, labelled as such |

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Landed commit exists: `e9545e9c2a6d`, subject names git18 + t_2612120224244b9b43 + slug `git18-wave25-landing-1212 [fill24]`, parent `7e55cf057d91`, 1 file (`studies/git18-wave25-landing-1212.md`, 259 insertions) | committer 2026-12-12T03:09:55Z | M | The subject work landed as exactly its allocated file; identity PASS-ID; squash-equivalence: the HEAD copy is byte-identical to the `e9545e9` blob (md5 match) | That any hub note said READY/SEEN — git carries no notes; the READY sha named on the board (a squash rewrites the sha, so `e9545e9` is not asserted to be it) |
| 2 | Landed commit is ancestor of HEAD `a6574fd07902` and of main | replayed 2026-12-12 | M | The commit survived onto the main line of this clone | The hub LANDED second (row 5) |
| 3 | Claim / creation: row-id digits `261212022424` imply 2026-12-12T02:24:24Z | 2026-12-12T02:24:24Z (inferred) | inferred (method: M, `studies/git18-wave25-landing-1212.md:71-72`) | A lower bound on the row's age at landing (derived creation->git span 45 min 31 s; creation->hub span 49 min 8 s) | A claim second or claimer — no claim note is in this clone; the digits are an embedding convention, not a hub record |
| 4 | READY note (`READY <branch> <sha>`) with at/by, and SEEN note between previous READY and it | seconds / author not in clone | NIC (form + rule: M, `superleader/land_gate.py:43-51,110-159`) | Nothing alone — required input shapes, not evidence they occurred | Their own occurrence, second, or author; only row 1 corroborates that a matching sha existed |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T03:13:32Z | B | Position 3 of 15 enumerated in the wave (table below); apparent lag vs row 1 is 217 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | FIX rounds: any FIX after the newest READY (K05), and any re-READY after it | no FIX second in clone; row-id grep hits only the subject study (`:3`, `:242`); `git log --grep`/`-S` for the row id returns the single commit `e9545e9` | NIC for the hub leg (rule: M, `superleader/land_gate.py:134-137`); M for the git leg | Git-tier first-try: exactly one landed commit names this row, with no second commit, no FIX-carrier study, and no re-land | A per-row hub PASS-FIX: "none in clone" is a tier-B/NIC negative, never printed as PASS. A hub FIX answered by a rebase would be visible here only as an extra commit — there is none |

Read strictly: rows 1-2 are PASS-ID for the subject, and row 6 is git-tier
first-try. Rows 3-4 are NIC as occurrences in this clone (row 3 survives only
as an inference). Row 5 is the only landing-second evidence and it is tier B.
**READY->LANDED latency: not computable from this clone** — the READY second
is NIC (row 4), so the honest verdict is NIC, with the derived git->hub proxy
lag of 217 s (row 5) reported as a proxy between two different clocks, never
renamed as READY->LANDED. Any sentence of the form "READY was posted at
HH:MM:SS" for this row would invent a timestamp; this study does not write one.

## Wave position — the 15 LANDED seconds the brief enumerates

All hub seconds tier B (brief allocation, 2026-12-12); all git times tier M
(committer stamps converted to UTC this round, 2026-12-12); order and lags
computed 2026-12-12. The brief's Intent line states 25 flips in the window;
its fill15 allocation enumerates 15 seats, so position is stated as 3 of 15
enumerated, never 3 of 25.

| Pos (of 15) | Seat | Row id (in commit subject) | Git commit (UTC) | Hub LANDED (B) | Git->hub lag (s) |
|---|---|---|---|---|---|
| 1 | git11 | t_2612120224160f85e2 | `e056b193b345` 2026-12-12T03:09:23Z | 2026-12-12T03:13:17Z | 234 |
| 2 | git16 | t_2612120224217cc2f8 | `8a0e05872dd4` 2026-12-12T03:09:48Z | 2026-12-12T03:13:24Z | 216 |
| **3** | **git18 (subject)** | **t_2612120224244b9b43** | **`e9545e9c2a6d` 2026-12-12T03:09:55Z** | **2026-12-12T03:13:32Z** | **217** |
| 4 | git20 | t_261212022425b803cc | `9ff8ba54a736` 2026-12-12T03:10:09Z | 2026-12-12T03:13:35Z | 206 |
| 5 | git41 | t_261212022438ed1223 | `d9e6e2137121` 2026-12-12T03:10:12Z | 2026-12-12T03:13:38Z | 206 |
| 6 | git9 | t_2612120234488a3edf | `527657cf3ae7` 2026-12-12T03:10:15Z | 2026-12-12T03:13:40Z | 205 |
| 7 | git12 | t_261212023451022c87 | `67fb637df6f9` 2026-12-12T03:10:20Z | 2026-12-12T03:13:52Z | 212 |
| 8 | git44 | t_261212022443c31075 | `a6c9e79cc066` 2026-12-12T03:10:24Z | 2026-12-12T03:14:00Z | 216 |
| 9 | git10 | t_2612120234508c2765 | `e9b40fcf2c61` 2026-12-12T03:10:26Z | 2026-12-12T03:14:02Z | 216 |
| 10 | git42 | t_261212022440f2a8fe | `624ce39a8e57` 2026-12-12T03:10:32Z | 2026-12-12T03:14:07Z | 215 |
| 11 | git45 | t_261212022445aec881 | `14fafebe2435` 2026-12-12T03:10:34Z | 2026-12-12T03:14:11Z | 217 |
| 12 | git19 | t_261212023455e7c33a | `60e0769c597d` 2026-12-12T03:10:52Z | 2026-12-12T03:14:17Z | 205 |
| 13 | git48 | t_2612120224504bbed9 | `88f474bdf2b2` 2026-12-12T03:10:59Z | 2026-12-12T03:14:20Z | 201 |
| 14 | git17 | t_261212022422cefcd8 | `0c9320ea41ca` 2026-12-12T03:11:01Z | 2026-12-12T03:14:22Z | 201 |
| 15 | git47 | t_261212022448f0ee3d | `5f376c64c8fa` 2026-12-12T03:11:05Z | 2026-12-12T03:14:28Z | 203 |

Hub order equals git order for all 15 enumerated seats (0 discordant pairs
of 105, computed 2026-12-12) — the same result the subject study measured
for the 02:13Z wave (2026-12-12). Hub span over the enumerated subset is
71 s (03:13:17Z-03:14:28Z) over gaps [7,8,3,3,2,12,8,2,5,4,6,3,2,6]
(median 4.5 s); these gaps are *subset* gaps — 10 further flips stated in
the brief sit between them, so they overstate the full-wave cadence. Git
batch span is 104 s over 25 commits (gaps [10,2,13,2,3,2,14,3,3,2,2,1,2,2,
2,3,3,2,9,9,7,2,4,2], median 2.5 s), subject 7th (+32 s after batch start;
the 14 s gap before git20 is the largest in the batch but, unlike the
predecessor wave's 17 s pause, it carries no lag step: lags before it are
216-234 s and after it 201-217 s, with the first-flip lag 234 s the only
outlier). Boundary checks (tier B seconds, internal consistency only):
git11 is the first enumerated flip (2026-12-12T03:13:17Z, also stated FIRST
flip of the wave) and git47 the last enumerated (2026-12-12T03:14:28Z);
the brief's stated window end 03:14:30Z is 2 s later, consistent with one
further unenumerated flip — no seat is invented for it here.

## Findings

1. **Git identity for the subject is clean, single-file, and squash-verified.**
   Commit `e9545e9c2a6d` (2026-12-12T03:09:55Z, tier M) resolves, is an
   ancestor of HEAD `a6574fd` and of main, names the subject row id, and adds
   only the subject study; the HEAD copy of that file is byte-identical to
   the landed blob (md5 `500502cc0b72d16a153d4a8a283eb09a`). No wrong-SHA or
   wrong-file land hides in this row. What this does not prove is the board's
   READY sha: a squash mints a new sha, and the brief's LANDED-note sha is
   not stored in this clone, so sha-equivalence to the READY note itself
   stays NIC (row 4).
2. **First-try in git tier; hub FIX leg NIC, unupgradeable from clone.**
   Exactly one commit names the subject row (`git log --grep`/`-S`,
   2026-12-12); no second commit, rebase residue, or FIX-carrier file exists
   for it. That is consistent with a first-try landing and inconsistent
   with a FIX-round landing that left git-visible residue — but the hub FIX
   check itself (`land_gate.py:134-137`, K05) is a note-chain fact, and
   notes are not in this clone. Verdict: PASS-ID (M) + git-tier first-try
   (M) + hub legs NIC. Contrast git41 in the same wave, whose landed row
   was a round-2 recovery audit (2026-12-12, tier M commit `d9e6e21`) —
   this row's allocation states no FIX round, which is a tier-B negative,
   graded as such, not a pass.
3. **READY->LANDED latency is NIC; the measurable proxy has no single
   constant.** With the READY second absent, no READY->LANDED number can be
   printed for this row. The derived cross-clock lag git->hub is 217 s for
   the subject (2026-12-12, M+B), median 212 s over the 15 enumerated,
   range 201-234 s. A leader converting git stamps to hub times with one
   wave-wide constant would mis-time the first flip by 33 s — the spread
   is real, and it is not a step (finding 4), so per-row anchoring by row
   id, not a constant, is the only honest conversion.
4. **One hub wave, one mixed git batch of 25.** Git commits run
   2026-12-12T03:09:23Z-03:11:07Z (25 commits, tier M): the 15 fill15 seats
   plus 10 interleaved rows (git14, git2, git31 studies; 5 SL-PLAN r29 rows;
   SL-A and SL-X rows — all 2026-12-12, tier M by commit subject). Hub flips
   run 2026-12-12T03:13:17Z-03:14:30Z at a brief-stated 25 flips in 73 s.
   So the git batch and the hub wave agree on the count 25 (tier M count,
   tier B count) while only 15 hub seconds are enumerated for audit; the
   other 10 hub seconds are the enumeration gap, not missing flips.
5. **Position is evidence, and the subject sits early.** 3 of 15
   enumerated, 15 s after the enumerated start (2026-12-12T03:13:17Z ->
   03:13:32Z, tier B), 7th of the 25 git commits (tier M). Hub order = git
   order with 0/105 discordant pairs (2026-12-12) repeats the subject
   study's own 02:13Z result (2026-12-12): the lander works the stored
   queue in git-main order on both clocks.

## Ranked conclusion (first = do first)

1. **Capture the lander-visible proof at flip time, row-id keyed** — newest
   READY (branch, sha, at, by), SEEN second, FIX-check result, branch head
   sha — before the burst branch dies. This wave proves the cost a third
   time: for the subject row on 2026-12-12 the READY->LANDED latency and
   the hub FIX leg are NIC forever from clone evidence, and only the landed
   commit survives. The one number a leader most wants from this audit is
   the one number the clone no longer contains.
2. **Grade every landing in three separate totals** — git identity (M),
   gate legs (B/NIC), first-try-in-git (M) — as this study does for the
   subject (PASS-ID + git-tier first-try + hub NIC). Never merge them into
   one "verified", and never print a NIC leg as PASS because its absence
   looks clean.
3. **Enumerate the whole wave before ranking positions.** The brief states
   25 flips (2026-12-12, tier B) and enumerates 15 seconds; until the other
   10 seats and seconds are named, write "3 of 15 enumerated" — and flag
   the 25-vs-15 gap as its own open item, not a rounding choice.
4. **Pair by row id and anchor lags per row, never by one constant.** The
   git->hub lag here spreads 201-234 s (2026-12-12, M+B) with no step to
   re-anchor at; predict the next hub flip from git-main order (~2.5 s per
   git commit in this batch, tier M) but convert clocks from the anchored
   row itself.
5. **Treat "no FIX in clone" as a git-tier statement with a falsifier.**
   If a hub FIX note for this row surfaces later, the claim to retire is
   precisely "git-tier first-try (M) with hub leg NIC" — the landed commit
   `e9545e9` (2026-12-12) would then need a matching re-READY commit to
   exist, and its absence would indict the capture step (rule 1), not the
   builder.

## Sources

| # | Source | Date | Age class / used for |
|---|---|---|---|
| S1 | `studies/git18-wave25-landing-1212.md` (git18 subject study: 02:13Z wave audit, tier method, row-id-digit inference at `:71-72`) | 2026-12-12 | tool (within 60d) |
| S2 | `studies/lander-flip-order-0126-1212.md` (01:26Z wave: lander worked git-main order, hub seconds NIC in clone) | 2026-12-12 | tool (within 60d) |
| S3 | `studies/git10-wave27-landing-1212.md` (same method applied to another seat of an earlier wave) | 2026-12-12 | tool (within 60d) |
| S4 | `superleader/land_gate.py` (`decide()` proof set: READY/SEEN/FIX/sha-prefix legs, lines 43-51 and 110-159; first commit 2026-12-06) | 2026-12-06 | tool (within 60d) |
| S5 | `studies/wave-landing-order-1210.md` (prior wave: landing order inside batches) | 2026-12-11 | method (within 2y) |
| S6 | `studies/lander-wave-batching-1210.md` (prior wave: cluster gaps and pass boundaries) | 2026-12-11 | method (within 2y) |
| S7 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule applied to S1-S10) | 2026-12-10 | tool (within 60d) |
| S8 | This round's git replay at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e` (subject commit `e9545e9c2a6d` resolve/ancestor/parent/files/blob-md5; 25-commit batch and 15-row position, gap and lag arithmetic; row-id greps) | 2026-12-12 | tool, measured (within 60d) |
| S9 | Brief for fill15 row t_2612120316298fdd4e (hub tier B: flip window 2026-12-12T03:13:17Z-2026-12-12T03:14:30Z stated as 25 flips, 15 enumerated LANDED seconds incl. subject 2026-12-12T03:13:32Z, leader probe 2026-12-12T03:16:09Z OPEN=0) | 2026-12-12 | tool, brief-stated (within 60d) |
| S10 | `studies/evidence-sha-discipline-1210.md` (three-SHA definitions reused for the squash-equivalence grading) | 2026-12-11 | method (within 2y) |

10 dated sources; tool sources S1-S4, S7-S9 are within 60 days of 2026-12-12,
method sources S5, S6, S10 within 2 years. Hub note seconds (claim/READY/SEEN/
FIX) are absent (NIC) wherever graded above; nothing hub-side was
re-measured in this clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-wave28-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git18-wave28-landing-1212.md` must exit 0 with no STALE line;
`git status` shows only this file added by this row.

## FILES

- studies/git18-wave28-landing-1212.md (new; this file — the only file changed)
